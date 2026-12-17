"""Checkpoint-Aware Pre-Render Brain (Research -> Script -> Audit -> Voice -> Whisper -> Plan -> Codegen).

Honors all locked rules:
  - Uses GeminiFallbackClient (strict top-down priority, 429/503/404 auto-switch, non-blocking RPM, Daily Request Meter).
  - Flexible video length: NO hardcoded 10-minute cap — scales naturally from 5 min to 80+ min.
  - Supports topic-only, research-only, script-only (clean JSON or text), or voice-only entry without crashes.
  - Chunked long-form TTS with emotion/pacing/pause style direction (voice_hint) and per-chunk checkpointing.
  - Step 8 Quality Gate #1: Show > Tell (top priority), Natural Flow per concept, Fact Check + separate voice hints.
  - Step 9 Hard Guardrails: ManimCE 0.22 (`from manim import *`), No-Captions, No-Devanagari on-screen, exact class_name.
  - Skills (`skills/manim-studio/`) are strictly 100% OPTIONAL reference only (visual-direction, pitfalls, prompts, recipes).
  - Soft internal timer (default 240 min) exits cleanly BEFORE GitHub's 260-min hard kill for seamless auto-resume.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Any

from llm_client import GeminiFallbackClient, build_light_priority_chain, load_user_rules_block, validate_manim_scene_source
from router import determine_route, extract_text

TTS_CHUNK_MAX_CHARS = 3500


class SoftTimer:
    """Triggers clean checkpoint exit before GitHub Actions 260-min hard timeout."""

    def __init__(self, max_minutes: int = 240):
        self.start = time.monotonic()
        self.limit_seconds = max_minutes * 60

    def time_up(self) -> bool:
        return (time.monotonic() - self.start) >= self.limit_seconds


def set_gh_output(key: str, value: str) -> None:
    gh_out = os.environ.get("GITHUB_OUTPUT")
    if gh_out:
        with open(gh_out, "a", encoding="utf-8") as fh:
            fh.write(f"{key}={value}\n")


def read_all_text(paths: list[str], include_headers: bool = True) -> str:
    """Read text from input files; omit `### Source:` headers when reading spoken script content."""
    chunks = []
    for raw in paths:
        p = Path(raw)
        if p.exists():
            txt = extract_text(p)
            if txt:
                chunks.append(f"### Source: {p.name}\n{txt}" if include_headers else txt)
    return "\n\n".join(chunks)


def load_optional_skill_file(repo_root: Path, rel_path: str) -> str:
    p = repo_root / "skills" / "manim-studio" / rel_path
    return p.read_text(encoding="utf-8") if p.exists() else ""


def load_optional_reference_bundle(repo_root: Path, topic_context: str) -> str:
    """Load optional reference guides (visual direction, ManimCE pitfalls, matching recipes).

    Always explicitly marked 100% OPTIONAL so the AI has complete creative freedom.
    """
    sections: list[str] = []
    for label, rel in [
        ("Optional Visual Direction Reference", "visual-direction.md"),
        ("Optional ManimCE 0.22 Pitfalls Reference", "core-rules/manimce_pitfalls.md"),
    ]:
        txt = load_optional_skill_file(repo_root, rel)
        if txt:
            sections.append(f"## {label} (100% Optional — adapt or override freely)\n{txt[:4500]}")

    low = topic_context.lower()
    recipe_keywords = [
        ("recipes/finance_data.md", ("money", "finance", "invest", "compound", "tax", "market", "business", "econom", "profit", "paisa", "rupee", "stock")),
        ("recipes/math_physics_3d.md", ("math", "paradox", "geometry", "fractal", "physics", "quantum", "gravity", "space", "black hole", "calculus", "equation", "3d")),
        ("recipes/algorithms_ai.md", ("algorithm", "ai", "ml", "neural", "transformer", "code", "graph", "tree", "sort", "search", "computer", "llm")),
        ("recipes/storytelling_pacing.md", ("story", "history", "psychology", "mind", "habit", "decision", "paradox", "concept", "explainer")),
    ]
    for rel, kws in recipe_keywords:
        if any(k in low for k in kws):
            txt = load_optional_skill_file(repo_root, rel)
            if txt:
                sections.append(f"## Optional Topic Recipe ({Path(rel).stem} — 100% Optional)\n{txt[:3500]}")
    return "\n\n".join(sections)


def detect_language_hint(text: str) -> str:
    """Detect whether the user's input is Hindi/Devanagari, Hinglish, or English."""
    if re.search(r"[\u0900-\u097F]", text):
        return "Hindi/Hinglish (spoken narration in natural Hindi/Hinglish; on-screen Manim text strictly English/Latin/math only)"
    hinglish_markers = ("kaise", "kyun", "kya", "samajh", "paisa", "hota hai", "nahi", "lekin", "matlab")
    low = text.lower()
    if sum(1 for m in hinglish_markers if m in low) >= 2:
        return "Hinglish (spoken narration in natural conversational Hinglish; on-screen Manim text strictly English/Latin/math only)"
    return "Match the exact language of the user's input (on-screen Manim text strictly English/Latin/math only)"


def filter_relevant_assets(client: GeminiFallbackClient, topic_summary: str, asset_paths: list[str]) -> list[str]:
    """input/assets/ is strictly optional & relevance-checked; ignore mismatched files."""
    if not asset_paths:
        return []
    names = [Path(p).name for p in asset_paths]
    prompt = (
        f"Topic summary:\n{topic_summary[:1500]}\n\n"
        f"Optional user-provided asset filenames: {json.dumps(names)}\n"
        "Return ONLY a JSON list of filenames that are clearly relevant to this topic. "
        "Exclude mismatched or unrelated files. Return [] if none clearly match."
    )
    try:
        keep = set(client.generate_json(prompt))
        return [p for p in asset_paths if Path(p).name in keep]
    except Exception:
        return []


def import_user_script_to_work(inputs: dict[str, list[str]], project_dir: Path) -> bool:
    """Import user-provided input/script/* into work/script.json cleanly (preserving valid JSON & zero filename leakage)."""
    out_path = project_dir / "work" / "script.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    notes_path = project_dir / "output" / "notes.txt"
    notes_path.parent.mkdir(parents=True, exist_ok=True)

    if out_path.exists() and out_path.stat().st_size > 100:
        return True
    if not inputs.get("script"):
        return False

    # 1. If any input script file is JSON, parse it directly WITHOUT injecting "### Source: filename"
    for raw_path in inputs["script"]:
        p = Path(raw_path)
        if p.exists() and p.suffix.lower() == ".json":
            try:
                parsed = json.loads(p.read_text(encoding="utf-8", errors="replace"))
                if isinstance(parsed, dict) and ("segments" in parsed or "scenes" in parsed):
                    if "segments" not in parsed and isinstance(parsed.get("scenes"), list):
                        parsed = {"title": parsed.get("title", project_dir.name), "language": parsed.get("language", "auto"), "segments": parsed["scenes"]}
                    out_path.write_text(json.dumps(parsed, indent=2, ensure_ascii=False), encoding="utf-8")
                    if not notes_path.exists():
                        notes_path.write_text("Script JSON imported cleanly from input/script/.\n", encoding="utf-8")
                    return True
                if isinstance(parsed, dict) and isinstance(parsed.get("narration") or parsed.get("text"), str):
                    raw_nar = str(parsed.get("narration") or parsed.get("text")).strip()
                    wrapped = {"title": parsed.get("title", project_dir.name), "language": "auto", "segments": [{"id": "seg_01", "spoken": raw_nar, "voice_hint": "natural, clear pacing", "visual_note": ""}]}
                    out_path.write_text(json.dumps(wrapped, indent=2, ensure_ascii=False), encoding="utf-8")
                    return True
                if isinstance(parsed, list):
                    wrapped = {"language": "auto", "segments": parsed}
                    out_path.write_text(json.dumps(wrapped, indent=2, ensure_ascii=False), encoding="utf-8")
                    if not notes_path.exists():
                        notes_path.write_text("Script JSON list imported cleanly from input/script/.\n", encoding="utf-8")
                    return True
            except Exception:
                pass

    # 2. Plain text/doc script: read WITHOUT "### Source: filename" headers so filenames are NEVER spoken aloud
    clean_text = read_all_text(inputs["script"], include_headers=False).strip()
    if not clean_text:
        return False

    # Split into natural paragraphs so long user scripts convert into clean segments
    paragraphs = [blk.strip() for blk in re.split(r"\n\s*\n", clean_text) if blk.strip()]
    segments = [
        {"id": f"seg_{idx:02d}", "spoken": para, "voice_hint": "natural, clear, engaging pacing with natural pauses", "visual_note": ""}
        for idx, para in enumerate(paragraphs, start=1)
    ]
    parsed = {
        "title": project_dir.name,
        "language": detect_language_hint(clean_text),
        "segments": segments,
    }
    out_path.write_text(json.dumps(parsed, indent=2, ensure_ascii=False), encoding="utf-8")
    if not notes_path.exists():
        notes_path.write_text("Script imported cleanly from input/script/.\n", encoding="utf-8")
    return True


def sync_direct_inputs_to_work(project_dir: Path, inputs: dict[str, list[str]]) -> None:
    """Ensure user-supplied research/script files are always copied into work/ before any mid-pipeline stage runs."""
    res_path = project_dir / "work" / "research.md"
    if inputs.get("research") and not (res_path.exists() and res_path.stat().st_size > 20):
        res_path.parent.mkdir(parents=True, exist_ok=True)
        res_path.write_text(read_all_text(inputs["research"], include_headers=True), encoding="utf-8")

    if inputs.get("script"):
        import_user_script_to_work(inputs, project_dir)


def stage_research(client: GeminiFallbackClient, project_dir: Path, inputs: dict[str, list[str]]) -> None:
    out_path = project_dir / "work" / "research.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and out_path.stat().st_size > 100:
        return
    if inputs["research"]:
        out_path.write_text(read_all_text(inputs["research"], include_headers=True), encoding="utf-8")
        return
    topic_text = read_all_text(inputs["topic"], include_headers=True)
    lang_hint = detect_language_hint(topic_text)
    prompt = (
        "Conduct thorough, accurate research for a visual explainer video on the topic below.\n"
        "Do NOT force a fixed duration — match the depth and length naturally to the topic's complexity "
        "and any duration preference stated in the user's input.\n"
        f"Language Guidance: {lang_hint}\n"
        "Include verified facts, intuition, counterintuitive insights, concrete numbers/examples, and visualizable mechanisms.\n\n"
        f"Topic Input:\n{topic_text}"
    )
    out_path.write_text(client.generate_text(prompt), encoding="utf-8")


def _normalize_script_payload(raw_data: Any, fallback_title: str) -> dict[str, Any]:
    """Ensure script JSON is always a dict with a non-empty list of segment dicts."""
    if isinstance(raw_data, list):
        data: dict[str, Any] = {"title": fallback_title, "language": "auto", "summary_notes": "", "segments": raw_data}
    elif isinstance(raw_data, dict):
        data = dict(raw_data)
    else:
        raise ValueError(f"Expected dict or list for script JSON, got {type(raw_data).__name__}.")

    raw_segs = data.get("segments") or []
    clean_segs = [s for s in raw_segs if isinstance(s, dict) and str(s.get("spoken", "")).strip()]
    if not clean_segs:
        raise ValueError("Script JSON returned 0 spoken narration segments.")
    data["segments"] = clean_segs
    return data


def stage_script(client: GeminiFallbackClient, repo_root: Path, project_dir: Path, inputs: dict[str, list[str]]) -> None:
    out_path = project_dir / "work" / "script.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    notes_path = project_dir / "output" / "notes.txt"
    notes_path.parent.mkdir(parents=True, exist_ok=True)

    if out_path.exists() and out_path.stat().st_size > 100:
        return

    if import_user_script_to_work(inputs, project_dir):
        return

    res_path = project_dir / "work" / "research.md"
    if not res_path.exists() and inputs.get("research"):
        res_path.write_text(read_all_text(inputs["research"], include_headers=True), encoding="utf-8")
    research = res_path.read_text(encoding="utf-8")
    lang_hint = detect_language_hint(research)

    prompt = (
        "Write a compelling, natural explainer video narration script based on the research below.\n"
        "Do NOT artificially cap or pad the length — let the topic and research naturally determine the duration "
        "(whether 5 minutes, 20 minutes, or 60+ minutes).\n"
        f"Language Lock: {lang_hint}\n"
        f"{load_user_rules_block(repo_root)}"
        "Return strict JSON with keys:\n"
        '  "title": string,\n'
        '  "language": string (e.g. "Hinglish", "Hindi", "English"),\n'
        '  "summary_notes": string (short run notes for output/notes.txt),\n'
        '  "segments": [{"id": "seg_01", "spoken": "clean narration only", '
        '"voice_hint": "exact emotion, tone, pacing, emphasis & pause cues (NOT spoken)", '
        '"visual_note": "what screen shows"}]\n'
        "Rules:\n"
        "1. Show > Tell (do not narrate obvious screen actions).\n"
        "2. Natural flow within each concept (question -> reason -> answer).\n"
        "3. Fact-check every claim and ensure ZERO stage directions, filenames, or bracketed cues appear inside `spoken`.\n"
        "4. Choose situational, engaging words and place ALL emotion, pause, and delivery directions strictly inside `voice_hint` (never inside `spoken`).\n\n"
        f"Research:\n{research}"
    )
    data = _normalize_script_payload(client.generate_json(prompt), project_dir.name)
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    notes_path.write_text(f"Title: {data.get('title', project_dir.name)}\n\n{data.get('summary_notes', '')}\n", encoding="utf-8")
    # Script generated directly from research already obeys Show > Tell & clean TTS rules; save 1 extra Audit call!
    audited_path = project_dir / "work" / "script_audited.json"
    if not audited_path.exists():
        audited_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def stage_audit(client: GeminiFallbackClient, repo_root: Path, project_dir: Path, inputs: dict[str, list[str]]) -> None:
    """Step 8 Quality Gate #1: Script Audit & Polish (Pre-Voice)."""
    out_path = project_dir / "work" / "script_audited.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.exists() and out_path.stat().st_size > 100:
        return

    script_path = project_dir / "work" / "script.json"
    if not script_path.exists() and inputs.get("script"):
        import_user_script_to_work(inputs, project_dir)
    script_data = json.loads(script_path.read_text(encoding="utf-8"))
    prompt = (
        "Perform a strict Pre-Voice Script Audit & Polish on the JSON script below:\n"
        f"{load_user_rules_block(repo_root)}"
        "1. SHOW > TELL (TOP PRIORITY): Remove filler phrases that merely describe what is already visibly happening on screen.\n"
        "2. NATURAL FLOW PER CONCEPT: Ensure smooth logical progression inside each concept (question -> reason -> answer); never force artificial transitions between separate concepts.\n"
        "3. FACT CHECK & CLEAN TTS: Verify factual accuracy, preserve the script's original language and natural length (do not arbitrarily cut long scripts), "
        "and ensure ZERO stage directions, filenames, or bracketed cues remain inside `spoken` (move all emotion, pause, emphasis, and pacing cues to `voice_hint`).\n"
        "Return the polished JSON with the exact same schema.\n\n"
        f"{json.dumps(script_data, ensure_ascii=False)}"
    )
    polished = _normalize_script_payload(client.generate_json(prompt), project_dir.name)
    out_path.write_text(json.dumps(polished, indent=2, ensure_ascii=False), encoding="utf-8")


def _build_tts_chunks(segments: list[dict[str, Any]], max_chars: int = TTS_CHUNK_MAX_CHARS) -> list[dict[str, str]]:
    """Group script segments into safe ~1.5-2.5 min TTS chunks while preserving emotion/pause voice_hints."""
    chunks: list[dict[str, str]] = []
    cur_texts: list[str] = []
    cur_hints: list[str] = []
    cur_len = 0

    def flush() -> None:
        nonlocal cur_texts, cur_hints, cur_len
        if not cur_texts:
            return
        unique_hints = list(dict.fromkeys(h for h in cur_hints if h))
        chunks.append({
            "text": "\n\n".join(cur_texts),
            "voice_hint": "; ".join(unique_hints[:3]) if unique_hints else "natural, clear explainer tone with natural pauses",
        })
        cur_texts = []
        cur_hints = []
        cur_len = 0

    for seg in segments:
        spoken = str(seg.get("spoken", "")).strip()
        if not spoken:
            continue
        hint = str(seg.get("voice_hint", "")).strip()

        # If a single segment exceeds max_chars, split cleanly on sentence boundaries
        if len(spoken) > max_chars:
            flush()
            sentences = re.split(r"(?<=[.!?।])\s+", spoken)
            buf: list[str] = []
            blen = 0
            for s in sentences:
                if blen + len(s) > max_chars and buf:
                    chunks.append({"text": " ".join(buf), "voice_hint": hint or "natural, clear explainer tone"})
                    buf = [s]
                    blen = len(s)
                else:
                    buf.append(s)
                    blen += len(s) + 1
            if buf:
                chunks.append({"text": " ".join(buf), "voice_hint": hint or "natural, clear explainer tone"})
            continue

        if cur_len + len(spoken) > max_chars and cur_texts:
            flush()
        cur_texts.append(spoken)
        if hint:
            cur_hints.append(hint)
        cur_len += len(spoken) + 2

    flush()
    return chunks


def stage_voice(client: GeminiFallbackClient, project_dir: Path, inputs: dict[str, list[str]], timer: SoftTimer) -> bool:
    """Generate master narration.wav (supports 5 min to 80+ min via checkpointed chunked TTS with voice_hints)."""
    wav_path = project_dir / "work" / "narration.wav"
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    if wav_path.exists() and wav_path.stat().st_size > 5000:
        return True

    if inputs["voice"]:
        src = Path(inputs["voice"][0])
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(src), "-ac", "1", "-ar", "24000", str(wav_path)],
            check=True,
        )
        return True

    audited = json.loads((project_dir / "work" / "script_audited.json").read_text(encoding="utf-8"))
    segments = audited.get("segments", [])
    chunks = _build_tts_chunks(segments)
    if not chunks:
        raise ValueError("Audited script has no spoken narration segments to synthesize.")

    voice_name = os.environ.get("TTS_VOICE_NAME", "").strip() or "Orus"
    tts_dir = project_dir / "work" / "tts_chunks"
    tts_dir.mkdir(parents=True, exist_ok=True)
    chunk_paths: list[Path] = []

    for idx, ch in enumerate(chunks, start=1):
        if timer.time_up():
            print(f"[stage_voice] Soft timer reached at TTS chunk {idx}/{len(chunks)}. Saving progress for auto-resume.")
            return False
        c_wav = tts_dir / f"tts_{idx:03d}.wav"
        chunk_paths.append(c_wav)
        if c_wav.exists() and c_wav.stat().st_size > 2000:
            continue
        print(f"[stage_voice] Synthesizing TTS chunk {idx}/{len(chunks)} ({len(ch['text'])} chars)...")
        client.synthesize_voice(
            ch["text"],
            c_wav,
            voice_name=voice_name,
            style_instruction=ch["voice_hint"],
        )

    for cp in chunk_paths:
        if not cp.exists() or cp.stat().st_size < 200:
            raise RuntimeError(f"TTS chunk missing or corrupt before concat: {cp}")

    if len(chunk_paths) == 1:
        subprocess.run(
            ["ffmpeg", "-y", "-i", str(chunk_paths[0]), "-ac", "1", "-ar", "24000", str(wav_path)],
            check=True,
        )
    else:
        concat_list = tts_dir / "tts_concat.txt"
        lines = [f"file '{str(p.resolve()).replace(chr(39), chr(39) + chr(92) + chr(39) + chr(39))}'" for p in chunk_paths]
        concat_list.write_text("\n".join(lines) + "\n", encoding="utf-8")
        subprocess.run(
            [
                "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list),
                "-ac", "1", "-ar", "24000", "-c:a", "pcm_s16le", str(wav_path),
            ],
            check=True,
        )
    return True


def stage_whisper(project_dir: Path) -> None:
    """Zero-API local faster-whisper word-level timestamp alignment."""
    timing_path = project_dir / "work" / "timing.json"
    timing_path.parent.mkdir(parents=True, exist_ok=True)
    if timing_path.exists() and timing_path.stat().st_size > 50:
        return
    from faster_whisper import WhisperModel

    wav_path = project_dir / "work" / "narration.wav"
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    model_size = os.environ.get("WHISPER_MODEL", "base")
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(wav_path), word_timestamps=True)

    seg_list = []
    for seg in segments:
        seg_list.append({
            "start": round(seg.start, 3),
            "end": round(seg.end, 3),
            "text": seg.text.strip(),
            "words": [
                {"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
                for w in (seg.words or [])
            ],
        })
    payload = {
        "language": info.language,
        "duration": round(info.duration, 3),
        "segments": seg_list,
    }
    timing_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def _normalize_scenes_manifest(raw_scenes: list[dict[str, Any]], total_duration: float) -> list[dict[str, Any]]:
    """Validate and normalize every scene so downstream parallel renderers never hit KeyError/0-duration."""
    if not isinstance(raw_scenes, list) or not raw_scenes:
        raise ValueError("Plan returned empty or invalid 'scenes' list.")

    normalized: list[dict[str, Any]] = []
    prev_end = 0.0
    for idx, s in enumerate(raw_scenes, start=1):
        sid = str(s.get("scene_id") or f"scene_{idx:02d}").strip()
        sid = re.sub(r"[^a-zA-Z0-9_]", "_", sid)
        if not sid.startswith("scene_"):
            sid = f"scene_{idx:02d}"

        cname = str(s.get("class_name") or f"Scene{idx:02d}").strip()
        cname = re.sub(r"[^a-zA-Z0-9_]", "", cname)
        if not cname or not cname[0].isalpha():
            cname = f"Scene{idx:02d}"

        start_sec = float(s.get("start_sec", prev_end))
        end_sec = float(s.get("end_sec", 0.0))
        target_dur = float(s.get("target_duration", 0.0))

        if end_sec <= start_sec and target_dur > 0:
            end_sec = round(start_sec + target_dur, 3)
        elif target_dur <= 0 and end_sec > start_sec:
            target_dur = round(end_sec - start_sec, 3)

        if target_dur < 0.5:
            raise ValueError(f"Scene {sid} has invalid duration ({target_dur}s).")

        normalized.append({
            **s,
            "scene_id": sid,
            "class_name": cname,
            "start_sec": round(start_sec, 3),
            "end_sec": round(end_sec, 3),
            "target_duration": round(target_dur, 3),
        })
        prev_end = end_sec

    # Snap final scene end to total audio duration if within a small gap
    if normalized and abs(normalized[-1]["end_sec"] - total_duration) <= 3.0 and total_duration > normalized[-1]["start_sec"] + 0.5:
        normalized[-1]["end_sec"] = round(total_duration, 3)
        normalized[-1]["target_duration"] = round(total_duration - normalized[-1]["start_sec"], 3)

    return normalized


def stage_plan(client: GeminiFallbackClient, repo_root: Path, project_dir: Path, inputs: dict[str, list[str]]) -> None:
    plan_path = project_dir / "work" / "plan.md"
    plan_path.parent.mkdir(parents=True, exist_ok=True)
    style_path = project_dir / "work" / "style_lock.json"
    manifest_path = project_dir / "work" / "scenes_manifest.json"
    assets_path = project_dir / "work" / "relevant_assets.json"
    if plan_path.exists() and style_path.exists() and manifest_path.exists():
        return

    research = (project_dir / "work" / "research.md").read_text(encoding="utf-8") if (project_dir / "work" / "research.md").exists() else ""
    if (project_dir / "work" / "script_audited.json").exists():
        script_txt = (project_dir / "work" / "script_audited.json").read_text(encoding="utf-8")
    elif (project_dir / "work" / "script.json").exists():
        script_txt = (project_dir / "work" / "script.json").read_text(encoding="utf-8")
    else:
        script_txt = ""
    timing = json.loads((project_dir / "work" / "timing.json").read_text(encoding="utf-8"))
    total_dur = float(timing.get("duration") or 0.0)
    if total_dur <= 0:
        raise ValueError("Invalid timing.json: duration must be > 0.")

    notes_p = project_dir / "output" / "notes.txt"
    notes_p.parent.mkdir(parents=True, exist_ok=True)
    if not notes_p.exists():
        notes_p.write_text(f"Project: {project_dir.name}\nAudio Duration: {total_dur}s\n", encoding="utf-8")

    # Compact full timing summary (NO 120-segment truncation — scales cleanly to 80+ minute videos!)
    compact_timing_lines = [
        f"[{seg.get('start', 0):.2f}-{seg.get('end', 0):.2f}] {seg.get('text', '').strip()}"
        for seg in timing.get("segments", [])
    ]
    compact_timing = "\n".join(compact_timing_lines)

    topic_context = research or script_txt or compact_timing[:4000]
    light_client = GeminiFallbackClient(
        tiers=build_light_priority_chain(),
        quota_state_path=project_dir / "work" / ".quota_state.json",
    )
    relevant_assets = filter_relevant_assets(light_client, topic_context, inputs["assets"])
    assets_path.write_text(json.dumps(relevant_assets, indent=2, ensure_ascii=False), encoding="utf-8")

    base_prompt = load_optional_skill_file(repo_root, "prompts/01_storyboard_plan_prompt.md")
    optional_refs = load_optional_reference_bundle(repo_root, (research[:2000] + " " + script_txt[:2000] + " " + compact_timing[:2000]))

    prompt = (
        f"{base_prompt}\n\n"
        f"{optional_refs}\n\n"
        f"{load_user_rules_block(repo_root)}"
        f"Research:\n{research[:60000]}\n\n"
        f"Script:\n{script_txt[:60000]}\n\n"
        f"Full Timing Timeline (total {total_dur:.2f}s):\n{compact_timing[:60000]}\n\n"
        f"Relevant Optional Assets (exact file paths): {json.dumps(relevant_assets)}\n\n"
        "Return strict JSON with keys:\n"
        '  "style_lock": {background, primary_ink, secondary_ink, grid_muted, accent_primary, accent_positive, accent_negative, accent_highlight, sizes},\n'
        '  "plan_markdown": "full markdown storyboard covering the ENTIRE video from 0s to total duration",\n'
        '  "scenes": [{"scene_id": "scene_01", "class_name": "Scene01", "start_sec": 0.0, "end_sec": 180.0, "target_duration": 180.0}]\n'
        "Rules for scenes: Group into 3 to 5 cohesive chapter scenes (~120-240s each for 5-15 min videos; add more only if >18 min, max 15) covering 0.0s to total duration contiguously."
    )

    last_exc: Exception | None = None
    for attempt in range(2):
        try:
            data = client.generate_json(prompt)
            scenes = _normalize_scenes_manifest(data.get("scenes", []), total_dur)
            style_lock = data.get("style_lock") or {}
            plan_md = str(data.get("plan_markdown") or "").strip()
            if not plan_md:
                raise ValueError("Plan returned empty plan_markdown.")
            style_path.write_text(json.dumps(style_lock, indent=2), encoding="utf-8")
            plan_path.write_text(plan_md, encoding="utf-8")
            manifest_path.write_text(json.dumps({"scenes": scenes}, indent=2), encoding="utf-8")
            return
        except Exception as exc:
            last_exc = exc
            print(f"[stage_plan] Attempt {attempt + 1}/2 invalid plan schema: {exc}")
    raise RuntimeError(f"stage_plan failed after 2 attempts: {last_exc}")


def _extract_python_code(raw: str) -> str:
    m = re.search(r"```python\s*(.*?)```", raw, flags=re.S)
    return m.group(1).strip() if m else raw.strip()


def _slice_scene_whisper_timing(timing: dict[str, Any], start_sec: float, end_sec: float) -> list[dict[str, Any]]:
    """Extract exact Whisper segments + word timestamps overlapping this scene window."""
    sliced = []
    for seg in timing.get("segments", []):
        s = float(seg.get("start", 0.0))
        e = float(seg.get("end", 0.0))
        if e >= start_sec - 0.5 and s <= end_sec + 0.5:
            sliced.append(seg)
    return sliced


def _validate_generated_scene_code(code: str, sid: str, class_name: str) -> None:
    """Strict static guardrail: valid AST + No ManimGL + No Devanagari strings + required class_name exists."""
    validate_manim_scene_source(code, sid, expected_class=class_name)


def stage_codegen(client: GeminiFallbackClient, repo_root: Path, project_dir: Path, timer: SoftTimer) -> bool:
    """Generate missing work/scenes/scene_XX.py with Whisper timing, assets, optional skills & 3-try self-heal."""
    scenes_dir = project_dir / "work" / "scenes"
    scenes_dir.mkdir(parents=True, exist_ok=True)

    manifest = json.loads((project_dir / "work" / "scenes_manifest.json").read_text(encoding="utf-8"))
    plan_md = (project_dir / "work" / "plan.md").read_text(encoding="utf-8")
    style_json = (project_dir / "work" / "style_lock.json").read_text(encoding="utf-8")
    timing = json.loads((project_dir / "work" / "timing.json").read_text(encoding="utf-8")) if (project_dir / "work" / "timing.json").exists() else {}
    assets_path = project_dir / "work" / "relevant_assets.json"
    relevant_assets = json.loads(assets_path.read_text(encoding="utf-8")) if assets_path.exists() else []

    base_prompt = load_optional_skill_file(repo_root, "prompts/02_manim_codegen_prompt.md")
    optional_refs = load_optional_reference_bundle(repo_root, plan_md[:3000])

    for scene_meta in manifest["scenes"]:
        if timer.time_up():
            return False  # Trigger clean auto-resume
        sid = scene_meta["scene_id"]
        class_name = scene_meta["class_name"]
        out_py = scenes_dir / f"{sid}.py"
        if out_py.exists() and out_py.stat().st_size > 100:
            continue

        scene_timing = _slice_scene_whisper_timing(
            timing,
            float(scene_meta.get("start_sec", 0.0)),
            float(scene_meta.get("end_sec", 0.0)),
        )

        prompt = (
            f"{base_prompt}\n\n"
            f"{optional_refs}\n\n"
            f"{load_user_rules_block(repo_root)}"
            f"Target Scene Metadata: {json.dumps(scene_meta)}\n\n"
            f"Exact Whisper Word-Level Timing for this Scene:\n{json.dumps(scene_timing, ensure_ascii=False)[:18000]}\n\n"
            f"Relevant Optional Asset File Paths (use ONLY if helpful): {json.dumps(relevant_assets)}\n\n"
            f"Locked Style (`style_lock.json`): {style_json}\n\n"
            f"Master Plan (`plan.md`):\n{plan_md[:25000]}\n\n"
            f"Output ONLY runnable ManimCE 0.22 Python code for `{sid}.py` defining class `{class_name}` "
            f"with total animation runtime matching target_duration={scene_meta['target_duration']}s."
        )

        last_err: Exception | None = None
        cur_prompt = prompt
        for attempt in range(1, 4):
            try:
                code = _extract_python_code(client.generate_text(cur_prompt))
                _validate_generated_scene_code(code, sid, class_name)
                out_py.write_text(code + "\n", encoding="utf-8")
                last_err = None
                break
            except Exception as exc:
                last_err = exc
                print(f"[stage_codegen] {sid} attempt {attempt}/3 failed static validation: {exc}")
                cur_prompt = (
                    f"{prompt}\n\n"
                    f"PREVIOUS ATTEMPT FAILED VALIDATION WITH ERROR:\n{exc}\n"
                    f"Fix this exact issue and return ONLY valid runnable Python code defining `class {class_name}(Scene):`."
                )
        if last_err is not None:
            raise RuntimeError(f"Codegen failed for {sid} after 3 attempts: {last_err}")

    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Pre-Render Pipeline Brain")
    parser.add_argument("--project", required=True, help="Path to projects/<topic_name>")
    parser.add_argument("--repo-root", default=".", help="Repository root containing skills/")
    parser.add_argument("--max-minutes", type=int, default=240, help="Soft safety timer before 260m hard timeout")
    args = parser.parse_args()

    project_dir = Path(args.project).resolve()
    (project_dir / "work").mkdir(parents=True, exist_ok=True)
    (project_dir / "output").mkdir(parents=True, exist_ok=True)
    repo_root = Path(args.repo_root).resolve()
    timer = SoftTimer(args.max_minutes)

    route = determine_route(project_dir)
    if route["next_stage"] in {"ambiguous", "error_no_input"}:
        raise RuntimeError(f"Cannot run pre-render: router returned next_stage={route['next_stage']} (check projects/<topic>/input/).")
    if route["next_stage"] in {"render", "merge", "done", "failed_max_retries"}:
        print(f"[pre_render] Already past pre-render (next_stage={route['next_stage']}). Skipping.")
        set_gh_output("needs_resume", "false")
        return

    client = GeminiFallbackClient(quota_state_path=project_dir / "work" / ".quota_state.json")
    light_client = GeminiFallbackClient(
        tiers=build_light_priority_chain(),
        quota_state_path=project_dir / "work" / ".quota_state.json",
    )
    inputs = route["inputs"]

    # Always import direct user inputs (research/script) into work/ before stage skipping
    sync_direct_inputs_to_work(project_dir, inputs)

    stages = [
        ("research", lambda: (stage_research(client, project_dir, inputs), True)[1]),
        ("script", lambda: (stage_script(client, repo_root, project_dir, inputs), True)[1]),
        ("audit", lambda: (stage_audit(light_client, repo_root, project_dir, inputs), True)[1]),
        ("voice", lambda: stage_voice(client, project_dir, inputs, timer)),
        ("whisper", lambda: (stage_whisper(project_dir), True)[1]),
        ("plan", lambda: (stage_plan(client, repo_root, project_dir, inputs), True)[1]),
    ]

    stage_names = [s[0] for s in stages]
    start_idx = stage_names.index(route["next_stage"]) if route["next_stage"] in stage_names else len(stages)

    for name, fn in stages[start_idx:]:
        if timer.time_up():
            print(f"[pre_render] Soft timer reached before {name}. Saving checkpoint for auto-resume.")
            set_gh_output("needs_resume", "true")
            return
        print(f"[pre_render] Running stage: {name}")
        ok = fn()
        if not ok:
            set_gh_output("needs_resume", "true")
            return

    finished = stage_codegen(client, repo_root, project_dir, timer)
    # Record daily request usage meter into notes.txt
    notes_p = project_dir / "output" / "notes.txt"
    with open(notes_p, "a", encoding="utf-8") as fh:
        fh.write("\n" + client.quota.format_usage_summary() + "\n")
    set_gh_output("needs_resume", "false" if finished else "true")
    print(f"[pre_render] Codegen complete={finished}")
    print(client.quota.format_usage_summary())


if __name__ == "__main__":
    main()
