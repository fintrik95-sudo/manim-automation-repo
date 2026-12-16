"""Step 6 & Step 7: Failure-Only Antigravity Auto-Fix Rescue Wrapper.

Rules enforced:
  - Triggered ONLY on real render crashes, ffprobe mismatches, or Scene Check visual defects.
  - Never treats a missing error log as success unless `.checked` actually exists!
  - Respects the user's requested `--quality` flag (-ql / -qm / -qh) instead of hardcoding -qh.
  - Step 7: Strict Max 3 Retries Cap per scene error; stops cleanly with actionable logs after 3.
  - Step 6: Adaptive thinking + max 1-minute cooldown gap between error retries.
  - Verifies patch with AST + required class_name + No-Devanagari + No-ManimGL + fast `-ql` smoke check.
  - Clears stale error log automatically once verified.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any, Optional

from llm_client import GeminiFallbackClient, load_user_rules_block, ModelTier
from stage_render_and_check import _sanitize_quality_argv, clear_error_log, normalize_quality_flag, render_and_check_scene

MAX_RETRIES = 3


def load_retry_state(state_path: Path) -> dict[str, Any]:
    if state_path.exists():
        try:
            return json.loads(state_path.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"attempts": 0, "history": []}


def save_retry_state(state_path: Path, state: dict[str, Any]) -> None:
    state_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = state_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, state_path)


def choose_adaptive_tiers(error_data: dict[str, Any]) -> list[ModelTier]:
    """Adaptive thinking depth: xhigh for deep crashes/complex errors, high for simple layout/duration fixes."""
    stage = error_data.get("stage", "")
    thinking = "high" if stage in {"ffprobe_duration_mismatch", "vision_scene_check"} else "xhigh"
    chain = [ModelTier("gemini-4-hydrogen", thinking)]
    tier_1_5 = os.environ.get("GEMINI_TIER_1_5_MODEL", "").strip()
    if tier_1_5:
        chain.append(ModelTier(tier_1_5, "high"))
    chain.extend([
        ModelTier("gemini-3.8-flash", "high"),
        ModelTier("gemini-3.6-flash", "high"),
        ModelTier("gemini-3.5-flash-lite", "high"),
    ])
    return chain


def extract_python_code(raw: str) -> str:
    m = re.search(r"```python\s*(.*?)```", raw, flags=re.S)
    return m.group(1).strip() if m else raw.strip()


def validate_patched_code(code: str, scene_id: str, expected_class: Optional[str] = None) -> None:
    tree = ast.parse(code)
    if "manimlib" in code:
        raise ValueError(f"Patched {scene_id} uses ManimGL (manimlib); only ManimCE is allowed.")
    if expected_class:
        classes = {node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)}
        if expected_class not in classes:
            raise ValueError(f"Patched {scene_id} is missing required class `{expected_class}` (found: {sorted(classes)}).")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if re.search(r"[\u0900-\u097F]", node.value):
                raise ValueError(f"Patched {scene_id} contains Devanagari on-screen string.")


def build_rescue_client(project_dir: Path, error_data: dict[str, Any]) -> GeminiFallbackClient:
    """Prefer dedicated ANTIGRAVITY_API_KEY if provided in GitHub Secrets, else standard GEMINI_API_KEYS."""
    ag_raw = os.environ.get("ANTIGRAVITY_API_KEY", "").strip()
    api_keys = [k.strip() for k in re.split(r"[\n,]+", ag_raw) if k.strip()] if ag_raw else None
    return GeminiFallbackClient(
        api_keys=api_keys,
        tiers=choose_adaptive_tiers(error_data),
        quota_state_path=project_dir / "work" / ".quota_state.json",
    )


def _lookup_expected_class(work: Path, scene_id: str) -> Optional[str]:
    manifest_p = work / "scenes_manifest.json"
    if not manifest_p.exists():
        return None
    try:
        manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
        meta = next((s for s in manifest.get("scenes", []) if s.get("scene_id") == scene_id), None)
        return meta.get("class_name") if meta else None
    except Exception:
        return None


def rescue_scene(
    project_dir: Path,
    repo_root: Path,
    scene_id: str,
    quality_flag: str = "-qh",
    cooldown_seconds: int = 60,
    max_retries: int = MAX_RETRIES,
) -> bool:
    work = project_dir / "work"
    logs_dir = work / "logs"
    error_path = logs_dir / f"{scene_id}_error.json"
    retry_path = logs_dir / f"{scene_id}_retries.json"
    scene_py = work / "scenes" / f"{scene_id}.py"
    checked_flag = work / "chunks" / f"{scene_id}.checked"

    if not error_path.exists():
        if checked_flag.exists():
            print(f"[antigravity_rescue] {scene_id} is already verified (.checked exists). Nothing to fix.")
            return True
        print(f"[antigravity_rescue] ERROR: {scene_id} failed with no error log and no .checked flag! Cannot treat as success.")
        return False

    expected_class = _lookup_expected_class(work, scene_id)
    state = load_retry_state(retry_path)
    prompt_tpl_path = repo_root / "skills" / "manim-studio" / "prompts" / "03_antigravity_autofix_prompt.md"
    prompt_tpl = prompt_tpl_path.read_text(encoding="utf-8") if prompt_tpl_path.exists() else ""

    while state["attempts"] < max_retries:
        attempt = state["attempts"] + 1
        error_data = json.loads(error_path.read_text(encoding="utf-8"))
        broken_code = scene_py.read_text(encoding="utf-8") if scene_py.exists() else ""

        print(f"[antigravity_rescue] {scene_id}: Attempt {attempt}/{max_retries} (stage={error_data.get('stage')}, quality={quality_flag})")
        client = build_rescue_client(project_dir, error_data)

        # If failure was only a Vision API error (not a code defect), retry render_and_check directly first
        if error_data.get("stage") == "vision_api_error":
            state["attempts"] = attempt
            try:
                for stale in (work / "chunks" / f"{scene_id}.checked",):
                    if stale.exists():
                        stale.unlink()
                render_and_check_scene(project_dir=project_dir, scene_id=scene_id, quality_flag=quality_flag)
                clear_error_log(project_dir, scene_id)
                return True
            except Exception as exc:
                state["history"].append({"attempt": attempt, "model": client.last_used_model, "error": str(exc)[:500]})
                save_retry_state(retry_path, state)
                if state["attempts"] < max_retries and cooldown_seconds > 0:
                    time.sleep(min(60, cooldown_seconds))
                continue

        prompt = (
            f"{prompt_tpl}\n\n"
            f"{load_user_rules_block(repo_root)}"
            f"Scene ID: {scene_id}\n"
            f"Required Class Name: {expected_class or 'preserve existing class name'}\n"
            f"Retry Attempt: {attempt} of {max_retries}\n"
            f"Error Details JSON:\n{json.dumps(error_data, indent=2, ensure_ascii=False)}\n\n"
            f"Current Broken Code (`{scene_id}.py`):\n```python\n{broken_code}\n```\n\n"
            "Return ONLY the complete, fixed Python code for this scene."
        )

        sheet_dir = logs_dir / f"{scene_id}_sheets"
        images = [p for p in [sheet_dir / "contact_sheet_full.png", sheet_dir / "contact_sheet_360px_mobile.png"] if p.exists()]

        state["attempts"] = attempt
        try:
            patched = extract_python_code(client.generate_text(prompt, image_paths=images or None))
            validate_patched_code(patched, scene_id, expected_class=expected_class)
            scene_py.write_text(patched + "\n", encoding="utf-8")

            state["history"].append({"attempt": attempt, "model": client.last_used_model, "stage": error_data.get("stage")})
            save_retry_state(retry_path, state)

            for stale in (work / "chunks" / f"{scene_id}.mp4", checked_flag):
                if stale.exists():
                    stale.unlink()

            # Fast -ql smoke check before heavy -qm/-qh; if user already requested -ql, run full check once
            if quality_flag != "-ql":
                render_and_check_scene(project_dir=project_dir, scene_id=scene_id, quality_flag="-ql", skip_vision=True)
                for stale in (work / "chunks" / f"{scene_id}.mp4", checked_flag):
                    if stale.exists():
                        stale.unlink()
            render_and_check_scene(project_dir=project_dir, scene_id=scene_id, quality_flag=quality_flag)
            clear_error_log(project_dir, scene_id)
            print(f"[antigravity_rescue] {scene_id} FIXED and verified on attempt {attempt}!")
            return True
        except Exception as exc:
            state["history"].append({"attempt": attempt, "model": client.last_used_model, "error": str(exc)[:500]})
            save_retry_state(retry_path, state)
            error_data["last_rescue_error"] = str(exc)[:1000]
            error_path.write_text(json.dumps(error_data, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"[antigravity_rescue] Attempt {attempt} failed: {exc}")
            if state["attempts"] < max_retries and cooldown_seconds > 0:
                wait_sec = min(60, cooldown_seconds)
                print(f"[antigravity_rescue] Waiting {wait_sec}s before next retry...")
                time.sleep(wait_sec)

    print(f"[antigravity_rescue] STOP: {scene_id} reached Max {max_retries} Retries Cap. Check {error_path}.")
    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Failure-Only Antigravity Auto-Fix Rescue")
    parser.add_argument("--project", required=True, help="Path to projects/<topic_name>")
    parser.add_argument("--repo-root", default=".", help="Repository root containing skills/")
    parser.add_argument("--scene-id", required=True, help="Scene ID (e.g. scene_01)")
    parser.add_argument("--quality", default="-qh", help="Manim quality flag (-ql, -qm, -qh)")
    parser.add_argument("--cooldown-seconds", type=int, default=60, help="Max 1-min gap between retries")
    args = parser.parse_args(_sanitize_quality_argv(sys.argv[1:]))

    ok = rescue_scene(
        project_dir=Path(args.project).resolve(),
        repo_root=Path(args.repo_root).resolve(),
        scene_id=args.scene_id,
        quality_flag=normalize_quality_flag(args.quality),
        cooldown_seconds=args.cooldown_seconds,
    )
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
