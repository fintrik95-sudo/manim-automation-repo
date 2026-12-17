"""Universal Gemini API Client with Strict Top-Down Model Fallback, Multi-Key Rotation & Daily Usage Meter.

Locked Priority Chain (Strict Top-Down — highest available model ALWAYS runs first):
  Tier 1:   gemini-4-hydrogen      (thinking_level="xhigh")
  Tier 1.5: Optional via GEMINI_TIER_1_5_MODEL env (e.g. gemini-3.1-pro-preview, thinking_level="high")
  Tier 2:   gemini-3.8-flash       (thinking_level="high")
  Tier 3:   gemini-3.6-flash       (thinking_level="high")
  Tier 4:   gemini-3.5-flash-lite  (thinking_level="high")

Behavior:
  - Rotates across all API keys in GEMINI_API_KEYS (or GEMINI_API_KEY) for the current tier
    BEFORE cascading to the next lower tier.
  - Transient RPM (per-minute) 429 -> waits 65s and retries up to 2 times; if still throttled,
    rotates for THIS call WITHOUT blocking the model for the whole day.
  - Server/transient 503/500/502/504 -> short backoff retry once, then cascades cleanly without day-blocking.
  - 404 / model not found -> skips cleanly to next tier without crashing.
  - Daily RPD / Quota exhaustion 429 -> atomically marks (model, key_index) exhausted for the UTC day
    and auto-switches with ZERO Antigravity calls.
  - Tracks exact daily request counts per model/key in QuotaTracker (Daily Request Meter).
  - Voice API TTS uses gemini-3.8-flash-tts directly with optional emotion/pacing direction,
    empty-response guards, transient retry, and key rotation.
"""

from __future__ import annotations

import base64
import datetime as dt
import json
import os
import re
import time
import wave
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Optional, Sequence


@dataclass(frozen=True)
class ModelTier:
    model: str
    thinking_level: str


def build_priority_chain() -> list[ModelTier]:
    """Return the locked strict top-down priority chain for heavy reasoning (Research, Plan, Codegen)."""
    chain: list[ModelTier] = [
        ModelTier("gemini-4-hydrogen", "xhigh"),
    ]
    tier_1_5 = os.environ.get("GEMINI_TIER_1_5_MODEL", "").strip()
    if tier_1_5:
        chain.append(ModelTier(tier_1_5, "high"))

    chain.extend([
        ModelTier("antigravity-preview-09-2026", "high"),
        ModelTier("gemini-3.8-flash", "high"),
        ModelTier("gemini-3.6-flash", "high"),
        ModelTier("gemini-3.1-flash-lite", "high"),
    ])
    return chain


def build_light_priority_chain() -> list[ModelTier]:
    """High-RPD/RPM chain for small, vision, audit, and rescue tasks (Antigravity 100 RPD -> 3.1 Flash Lite 500 RPD)."""
    return [
        ModelTier("antigravity-preview-09-2026", "medium"),
        ModelTier("gemini-3.1-flash-lite", "medium"),
        ModelTier("gemini-3.8-flash", "medium"),
        ModelTier("gemini-3.6-flash", "medium"),
        ModelTier("gemini-3.5-flash-lite", "medium"),
    ]


def load_api_keys() -> list[str]:
    """Read one or more Gemini API keys strictly from environment / GitHub Secrets."""
    raw = os.environ.get("GEMINI_API_KEYS", "").strip()
    if not raw:
        raw = os.environ.get("GEMINI_API_KEY", "").strip()
    keys = [k.strip() for k in re.split(r"[\n,]+", raw) if k.strip()]
    if not keys:
        raise RuntimeError(
            "No Gemini API key found. Set GEMINI_API_KEYS or GEMINI_API_KEY in GitHub Secrets."
        )
    return keys


def _error_code(exc: Exception) -> Optional[int]:
    code = getattr(exc, "code", None) or getattr(exc, "status_code", None)
    try:
        return int(code) if code is not None else None
    except Exception:
        return None


def is_quota_or_rate_error(exc: Exception) -> bool:
    """Detect 429 / quota exhaustion / rate-limit errors reliably."""
    msg = str(exc).upper()
    if _error_code(exc) == 429:
        return True
    markers = ("429", "RESOURCE_EXHAUSTED", "QUOTA", "RATE LIMIT", "TOO MANY REQUESTS")
    return any(m in msg for m in markers)


def is_transient_rpm_error(exc: Exception) -> bool:
    """Distinguish temporary per-minute RPM throttling from daily quota exhaustion."""
    msg = str(exc).upper()
    if any(m in msg for m in ("PER_DAY", "PERDAY", "PER DAY", "DAILY", "RPD", "DAY_QUOTA")):
        return False
    if re.search(r"RETRY IN \d+\s*H", msg):
        return False
    return any(
        m in msg
        for m in ("PER_MINUTE", "PERMINUTE", "REQUESTSPERMINUTE", "RPM", "RETRY IN", "RATE_LIMIT_EXCEEDED", "PER MINUTE")
    )


def is_model_not_found_error(exc: Exception) -> bool:
    """Detect 404 / unsupported / unavailable model errors so we cascade cleanly."""
    msg = str(exc).upper()
    if _error_code(exc) == 404:
        return True
    markers = ("404", "NOT_FOUND", "NOT FOUND", "MODEL IS NOT SUPPORTED", "NO LONGER AVAILABLE")
    return any(m in msg for m in markers)


def is_transient_server_error(exc: Exception) -> bool:
    """Detect temporary 500/502/503/504/overloaded/timeout/connection errors."""
    msg = str(exc).upper()
    if _error_code(exc) in {500, 502, 503, 504}:
        return True
    markers = (
        "503", "500", "502", "504",
        "UNAVAILABLE", "OVERLOADED", "DEADLINE_EXCEEDED", "INTERNAL ERROR", "TIMED OUT",
        "CONNECTION", "DISCONNECTED", "REMOTEDISCONNECTED", "RESET", "BAD GATEWAY", "EOF",
    )
    return any(m in msg for m in markers)


def is_key_or_arg_rejected_error(exc: Exception) -> bool:
    """Detect 400 INVALID_ARGUMENT or 403 PERMISSION_DENIED so we can rotate key/tier cleanly."""
    if _error_code(exc) in {400, 403}:
        return True
    msg = str(exc).upper()
    return any(m in msg for m in ("INVALID_ARGUMENT", "PERMISSION_DENIED", "API_KEY_INVALID"))


def list_available_models(api_key: Optional[str] = None) -> list[str]:
    """Zero-generation-quota check returning available Gemini model IDs for this API key."""
    from google import genai
    from google.genai import types

    key = api_key or load_api_keys()[0]
    client = genai.Client(api_key=key, http_options=types.HttpOptions(api_version="v1beta"))
    models: list[str] = []
    for m in client.models.list():
        name = getattr(m, "name", "")
        if name:
            models.append(name.replace("models/", ""))
    return sorted(set(models))


class QuotaTracker:
    """Atomically persists exhausted (model, key_idx) pairs AND daily request counts per UTC day."""

    def __init__(self, state_path: Optional[Path] = None):
        self.state_path = state_path
        self.today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
        self.exhausted: set[str] = set()
        self.model_counts: dict[str, int] = {}
        self.key_counts: dict[str, int] = {}
        self.model_status: dict[str, str] = {}
        self._load()

    def _key(self, model: str, key_idx: int) -> str:
        return f"{model}::key_{key_idx}"

    def _load(self) -> None:
        if not self.state_path or not self.state_path.exists():
            return
        try:
            data = json.loads(self.state_path.read_text(encoding="utf-8"))
            if data.get("utc_date") == self.today:
                self.exhausted = set(data.get("exhausted", []))
                self.model_counts = dict(data.get("model_counts", {}))
                self.key_counts = dict(data.get("key_counts", {}))
                self.model_status = dict(data.get("model_status", {}))
        except Exception:
            self.exhausted = set()

    def _save(self) -> None:
        if not self.state_path:
            return
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "utc_date": self.today,
            "exhausted": sorted(self.exhausted),
            "model_counts": self.model_counts,
            "key_counts": self.key_counts,
            "model_status": self.model_status,
        }
        tmp_path = self.state_path.with_suffix(".tmp")
        tmp_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        os.replace(tmp_path, self.state_path)

    def is_exhausted(self, model: str, key_idx: int) -> bool:
        if self.model_status.get(model) == "unavailable_404":
            return True
        return self._key(model, key_idx) in self.exhausted

    def record_call(self, model: str, key_idx: int, status: str = "ok") -> None:
        self.model_counts[model] = self.model_counts.get(model, 0) + 1
        k = self._key(model, key_idx)
        self.key_counts[k] = self.key_counts.get(k, 0) + 1
        self.model_status[model] = status
        self._save()

    def mark_exhausted(self, model: str, key_idx: int) -> None:
        self.exhausted.add(self._key(model, key_idx))
        self.model_status[model] = "daily_quota_exhausted"
        self._save()

    def format_usage_summary(self) -> str:
        lines = [f"Daily API Usage Meter ({self.today} UTC):"]
        if not self.model_counts:
            lines.append("  (No API calls recorded yet today)")
        else:
            for model, count in sorted(self.model_counts.items()):
                status = self.model_status.get(model, "ok")
                lines.append(f"  - {model}: {count} requests sent (status: {status})")
        return "\n".join(lines)


def extract_json_payload(raw: str) -> Any:
    """Parse strict JSON even if wrapped in markdown fences or extra prose."""
    cleaned = raw.strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", cleaned, flags=re.S)
    if fence:
        cleaned = fence.group(1).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        for open_c, close_c in (("{", "}"), ("[", "]")):
            start = cleaned.find(open_c)
            end = cleaned.rfind(close_c)
            if start != -1 and end > start:
                try:
                    return json.loads(cleaned[start : end + 1])
                except json.JSONDecodeError:
                    continue
        raise


class GeminiFallbackClient:
    """Executes Gemini text/vision/TTS calls with strict top-down priority & multi-key rotation."""

    def __init__(
        self,
        api_keys: Optional[Sequence[str]] = None,
        tiers: Optional[Sequence[ModelTier]] = None,
        quota_state_path: Optional[Path] = None,
        rpm_backoff_seconds: int = 65,
        server_backoff_seconds: int = 5,
        min_request_gap_seconds: float = 5.0,
        max_rpm_per_key: int = 5,
        caller_fn: Optional[Callable[[str, ModelTier, str, Optional[list[Path]], Optional[str]], str]] = None,
    ):
        self.api_keys = list(api_keys) if api_keys is not None else load_api_keys()
        self.tiers = list(tiers) if tiers is not None else build_priority_chain()
        self.quota = QuotaTracker(quota_state_path)
        self.rpm_backoff_seconds = rpm_backoff_seconds
        self.server_backoff_seconds = server_backoff_seconds
        self.min_request_gap_seconds = max(0.0, float(min_request_gap_seconds))
        self.max_rpm_per_key = max(0, int(max_rpm_per_key))
        self._key_request_times: dict[int, list[float]] = {}
        self._caller_fn = caller_fn or self._default_genai_call
        self.last_used_model: Optional[str] = None
        self.last_used_key_index: Optional[int] = None

    def _wait_for_key_slot(self, key_idx: int) -> None:
        """Proactively pace requests (>=5s gap and <=5 RPM per key) so RPM limits never trip."""
        history = [t for t in self._key_request_times.get(key_idx, []) if (time.monotonic() - t) < 60.0]
        now = time.monotonic()
        wait_needed = 0.0
        if history and self.min_request_gap_seconds > 0:
            gap_wait = self.min_request_gap_seconds - (now - history[-1])
            if gap_wait > wait_needed:
                wait_needed = gap_wait
        if self.max_rpm_per_key > 0 and len(history) >= self.max_rpm_per_key:
            oldest_in_window = history[-self.max_rpm_per_key]
            window_wait = 60.2 - (now - oldest_in_window)
            if window_wait > wait_needed:
                wait_needed = window_wait
        if wait_needed > 0:
            print(f"[llm_client] RPM pace guard (key #{key_idx + 1}): waiting {wait_needed:.1f}s before next request.")
            time.sleep(wait_needed)
            now = time.monotonic()
            history = [t for t in history if (now - t) < 60.0]
        history.append(now)
        self._key_request_times[key_idx] = history

    @staticmethod
    def _default_genai_call(
        api_key: str,
        tier: ModelTier,
        prompt: str,
        image_paths: Optional[list[Path]] = None,
        system_instruction: Optional[str] = None,
    ) -> str:
        from google import genai
        from google.genai import types
        from PIL import Image

        client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(api_version="v1beta", timeout=300_000),
        )
        contents: list[Any] = [prompt]
        if image_paths:
            for img_path in image_paths:
                with Image.open(img_path) as im:
                    contents.append(im.copy())

        config_kwargs: dict[str, Any] = {
            "thinking_config": types.ThinkingConfig(thinking_level=tier.thinking_level),
        }
        if system_instruction:
            config_kwargs["system_instruction"] = system_instruction

        try:
            response = client.models.generate_content(
                model=tier.model,
                contents=contents,
                config=types.GenerateContentConfig(**config_kwargs),
            )
        except Exception as cfg_exc:
            if "THINKING" in str(cfg_exc).upper() or "INVALID_ARGUMENT" in str(cfg_exc).upper():
                config_kwargs.pop("thinking_config", None)
                response = client.models.generate_content(
                    model=tier.model,
                    contents=contents,
                    config=types.GenerateContentConfig(**config_kwargs) if config_kwargs else None,
                )
            else:
                raise
        text = getattr(response, "text", None)
        if not text:
            raise RuntimeError(f"Empty response from {tier.model}")
        return text

    def generate_text(
        self,
        prompt: str,
        image_paths: Optional[list[Path]] = None,
        system_instruction: Optional[str] = None,
    ) -> str:
        """Try highest-priority tier across all keys first; auto-cascade on 429, 503, or 404."""
        last_error: Optional[Exception] = None

        for tier in self.tiers:
            for key_idx, api_key in enumerate(self.api_keys):
                if self.quota.is_exhausted(tier.model, key_idx):
                    continue
                rpm_retries = 0
                server_retries = 0
                while True:
                    try:
                        self._wait_for_key_slot(key_idx)
                        result = self._caller_fn(api_key, tier, prompt, image_paths, system_instruction)
                        self.last_used_model = tier.model
                        self.last_used_key_index = key_idx
                        self.quota.record_call(tier.model, key_idx, status="ok")
                        return result
                    except Exception as exc:
                        last_error = exc
                        # 1. Model not found (404) -> skip cleanly to next tier
                        if is_model_not_found_error(exc):
                            print(f"[llm_client] Model {tier.model} unavailable (404). Cascading to next tier.")
                            self.quota.model_status[tier.model] = "unavailable_404"
                            self.quota._save()
                            break

                        # 2. Temporary server error (503/500/502/504) -> short retry once, then cascade (never day-block!)
                        if is_transient_server_error(exc):
                            if server_retries < 1:
                                server_retries += 1
                                print(f"[llm_client] Transient server error on {tier.model} (key #{key_idx + 1}). Retrying in {self.server_backoff_seconds}s...")
                                if self.server_backoff_seconds > 0:
                                    time.sleep(self.server_backoff_seconds)
                                continue
                            print(f"[llm_client] Server error persists on {tier.model} (key #{key_idx + 1}). Switching key/tier without day-blocking.")
                            break

                        # 3. Quota / Rate limit (429)
                        if is_quota_or_rate_error(exc):
                            if is_transient_rpm_error(exc):
                                if rpm_retries < 2:
                                    rpm_retries += 1
                                    print(
                                        f"[llm_client] Transient RPM limit on {tier.model} (key #{key_idx + 1}) "
                                        f"(retry {rpm_retries}/2). Waiting {self.rpm_backoff_seconds}s..."
                                    )
                                    if self.rpm_backoff_seconds > 0:
                                        time.sleep(self.rpm_backoff_seconds)
                                    continue
                                # Still RPM throttled -> move to next key/tier for THIS call ONLY (never day-block!)
                                print(
                                    f"[llm_client] RPM throttle persists on {tier.model} (key #{key_idx + 1}). "
                                    "Rotating for this call without blocking the model for the day."
                                )
                                break
                            # True daily RPD exhaustion
                            print(
                                f"[llm_client] Daily quota/429 exhausted on {tier.model} (key #{key_idx + 1}). "
                                "Auto-switching to next key/tier (0 Antigravity calls)."
                            )
                            self.quota.mark_exhausted(tier.model, key_idx)
                            break

                        # 4. Rejected key (403) or unsupported feature/argument (400) -> cascade cleanly
                        if is_key_or_arg_rejected_error(exc):
                            print(f"[llm_client] Tier {tier.model} (key #{key_idx + 1}) rejected request ({_error_code(exc) or 'err'}). Switching key/tier.")
                            break

                        # 5. Non-quota/non-server real error -> raise immediately for caller/rescue
                        raise

                # If 404 hit on this tier, no point retrying same missing model on other keys
                if last_error and is_model_not_found_error(last_error):
                    break

        raise RuntimeError(
            f"All Gemini tiers and API keys unavailable/exhausted. Last error: {last_error}"
        )

    def generate_json(
        self,
        prompt: str,
        image_paths: Optional[list[Path]] = None,
        system_instruction: Optional[str] = None,
    ) -> Any:
        """Generate and parse strict JSON output safely (with 1 automatic repair retry on malformed JSON)."""
        raw = self.generate_text(prompt, image_paths=image_paths, system_instruction=system_instruction)
        try:
            return extract_json_payload(raw)
        except json.JSONDecodeError:
            repair_prompt = (
                "The previous response was not valid JSON. Return ONLY valid, strictly formatted JSON "
                "matching the exact schema requested, with no markdown prose outside the JSON.\n\n"
                f"Previous output:\n{raw[:12000]}"
            )
            repaired = self.generate_text(repair_prompt, system_instruction=system_instruction)
            return extract_json_payload(repaired)

    def synthesize_voice(
        self,
        narration_text: str,
        output_wav_path: Path,
        voice_name: str = "Orus",
        tts_model: str = "gemini-3.8-flash-tts",
        style_instruction: Optional[str] = None,
    ) -> Path:
        """Direct Voice API TTS (v1beta) with model fallback, style direction, retry & key rotation."""
        from google import genai
        from google.genai import types

        voice_name = (voice_name or "").strip() or "Orus"
        output_wav_path.parent.mkdir(parents=True, exist_ok=True)
        last_error: Optional[Exception] = None

        raw_text = narration_text.strip()
        styled_payload = raw_text
        if style_instruction and style_instruction.strip():
            styled_payload = (
                f"Read the narration below with this delivery style, emotion, and natural pacing "
                f"(do NOT speak these instructions aloud — only speak the narration text):\n"
                f"Style: {style_instruction.strip()}\n\n"
                f"{raw_text}"
            )

        tts_models: list[str] = []
        for candidate in (
            tts_model,
            "gemini-3.8-flash-lite-tts",
            "gemini-3.1-flash-tts",
            "gemini-2.5-flash-preview-tts",
        ):
            if candidate and candidate not in tts_models:
                tts_models.append(candidate)

        # TTS models enforce 3 RPM (20s spacing) per key
        tts_min_gap = 21.0 if self.min_request_gap_seconds > 0 else 0.0

        for cur_model in tts_models:
            model_unsupported = False
            for key_idx, api_key in enumerate(self.api_keys):
                if self.quota.is_exhausted(cur_model, key_idx):
                    continue
                payload = styled_payload
                for attempt in range(2):
                    try:
                        prev_gap, prev_rpm = self.min_request_gap_seconds, self.max_rpm_per_key
                        try:
                            self.min_request_gap_seconds = max(prev_gap, tts_min_gap)
                            self.max_rpm_per_key = min(prev_rpm, 3) if prev_rpm > 0 else 3
                            self._wait_for_key_slot(key_idx)
                        finally:
                            self.min_request_gap_seconds = prev_gap
                            self.max_rpm_per_key = prev_rpm
                        # speech_config is only supported on v1beta in Gemini API
                        client = genai.Client(
                            api_key=api_key,
                            http_options=types.HttpOptions(api_version="v1beta", timeout=120_000),
                        )
                        response = client.models.generate_content(
                            model=cur_model,
                            contents=payload,
                            config=types.GenerateContentConfig(
                                response_modalities=["AUDIO"],
                                speech_config=types.SpeechConfig(
                                    voice_config=types.VoiceConfig(
                                        prebuilt_voice_config=types.PrebuiltVoiceConfig(
                                            voice_name=voice_name
                                        )
                                    )
                                ),
                            ),
                        )
                        raw_audio = None
                        candidates = getattr(response, "candidates", None) or []
                        if candidates:
                            content = getattr(candidates[0], "content", None)
                            parts = getattr(content, "parts", None) or []
                            for part in parts:
                                inline = getattr(part, "inline_data", None)
                                if inline and getattr(inline, "data", None):
                                    raw_audio = inline.data
                                    break
                        if raw_audio is None:
                            raise RuntimeError(f"503 Empty audio payload returned by {cur_model}")

                        audio_bytes = base64.b64decode(raw_audio) if isinstance(raw_audio, str) else bytes(raw_audio)
                        if len(audio_bytes) < 200:
                            raise RuntimeError(f"503 Too-small audio payload ({len(audio_bytes)} bytes) returned by {cur_model}")

                        tmp_wav = output_wav_path.with_suffix(".tmp.wav")
                        if audio_bytes[:4] == b"RIFF":
                            tmp_wav.write_bytes(audio_bytes)
                        else:
                            with wave.open(str(tmp_wav), "wb") as wf:
                                wf.setnchannels(1)
                                wf.setsampwidth(2)
                                wf.setframerate(24000)
                                wf.writeframes(audio_bytes)
                        os.replace(tmp_wav, output_wav_path)
                        self.quota.record_call(cur_model, key_idx, status="ok")
                        return output_wav_path
                    except Exception as exc:
                        last_error = exc
                        err_upper = str(exc).upper()
                        if is_model_not_found_error(exc) or is_key_or_arg_rejected_error(exc) or "SPEECHCONFIG" in err_upper:
                            if payload != raw_text and attempt == 0 and "INVALID_ARGUMENT" in err_upper:
                                payload = raw_text
                                continue
                            print(f"[llm_client] TTS model {cur_model} unsupported/rejected ({_error_code(exc) or 'err'}). Switching TTS model...")
                            model_unsupported = _error_code(exc) != 403
                            break
                        if is_transient_server_error(exc) and attempt == 0:
                            payload = raw_text
                            if self.server_backoff_seconds > 0:
                                time.sleep(self.server_backoff_seconds)
                            continue
                        if is_quota_or_rate_error(exc):
                            if is_transient_rpm_error(exc) and attempt == 0:
                                if self.rpm_backoff_seconds > 0:
                                    time.sleep(self.rpm_backoff_seconds)
                                continue
                            if not is_transient_rpm_error(exc):
                                self.quota.mark_exhausted(cur_model, key_idx)
                            break
                        if is_transient_server_error(exc):
                            break
                        raise
                if model_unsupported:
                    break

        raise RuntimeError(f"Voice API TTS exhausted/failed across all models & keys: {last_error}")


def validate_manim_scene_source(code: str, scene_id: str, expected_class: Optional[str] = None) -> None:
    """Validate ManimCE 0.22 AST, block ManimGL APIs, block Devanagari strings, and verify class name."""
    import ast

    tree = ast.parse(code)
    if "manimlib" in code:
        raise ValueError(f"Scene {scene_id} references ManimGL (manimlib); only ManimCE (`from manim import *`) is allowed.")
    for legacy in ("ShowCreation(", "TextMobject(", "TexMobject("):
        if legacy in code:
            raise ValueError(f"Scene {scene_id} uses removed ManimGL API `{legacy[:-1]}`; use ManimCE 0.22 (`Create` / `Text` / `Tex` / `MathTex`).")
    if "self.camera.frame" in code and "MovingCameraScene" not in code:
        raise ValueError(f"Scene {scene_id} uses `self.camera.frame` without inheriting `MovingCameraScene`.")
    if expected_class:
        classes = {node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)}
        if expected_class not in classes:
            raise ValueError(f"Scene {scene_id} is missing required class `{expected_class}` (found: {sorted(classes)}).")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if re.search(r"[\u0900-\u097F]", node.value):
                raise ValueError(f"Scene {scene_id} contains Devanagari on-screen string (violates Step 9 guardrail).")


def _parse_active_rule_lines(path: Path) -> list[str]:
    if not path.exists():
        return []
    lines: list[str] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#") or s.startswith("<!--"):
            continue
        lines.append(s)
    return lines


def load_user_rules_block(repo_root: Optional[Path] = None) -> str:
    """Load permanent user Mandatory & Optional rules from repo root (0 extra API calls)."""
    root = repo_root if repo_root is not None else Path(__file__).resolve().parent.parent
    mandatory = _parse_active_rule_lines(root / "MY_MANDATORY_RULES.md")
    optional = _parse_active_rule_lines(root / "MY_OPTIONAL_RULES.md")
    blocks: list[str] = []
    if mandatory:
        blocks.append(
            "=== USER MANDATORY RULES (MUST STRICTLY OBEY — NEVER VIOLATE) ===\n"
            + "\n".join(mandatory)
        )
    if optional:
        blocks.append(
            "=== USER OPTIONAL RULES (PREFERENCES — APPLY WHERE HELPFUL) ===\n"
            + "\n".join(optional)
        )
    return ("\n\n" + "\n\n".join(blocks) + "\n\n") if blocks else ""
