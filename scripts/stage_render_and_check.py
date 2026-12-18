"""Parallel Scene Renderer & Step 8 Scene Check (ffprobe + Single Contact-Sheet + 360px Mobile Check).

Runs on each parallel GitHub Actions matrix runner (up to 15 concurrent jobs).
On pass: removes any stale error log, writes projects/<topic_name>/work/chunks/<scene_id>.checked and exits 0.
On fail: ALWAYS writes projects/<topic_name>/work/logs/<scene_id>_error.json (even on Vision API errors) and exits 1.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw
from llm_client import GeminiFallbackClient, build_light_priority_chain, load_user_rules_block


def ffprobe_duration(video_path: Path) -> float:
    """Zero-API exact video duration check via ffprobe."""
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(video_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    raw = res.stdout.strip()
    try:
        dur = float(raw)
    except ValueError as exc:
        raise RuntimeError(f"ffprobe returned invalid duration {raw!r} for {video_path}") from exc
    if dur <= 0:
        raise RuntimeError(f"ffprobe returned non-positive duration {dur} for {video_path}")
    return dur


def extract_contact_sheets(video_path: Path, duration: float, out_dir: Path) -> tuple[Path, Path]:
    """Extract 6 keyframes and build (1) 3x2 full contact sheet and (2) 360px mobile readability sheet."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fractions = [0.05, 0.22, 0.42, 0.62, 0.80, 0.95]
    frames: list[Image.Image] = []

    for idx, frac in enumerate(fractions):
        ts = max(0.0, min(max(0.0, duration - 0.15), duration * frac))
        frame_path = out_dir / f"frame_{idx:02d}.png"
        subprocess.run(
            [
                "ffmpeg", "-y", "-ss", f"{ts:.3f}", "-i", str(video_path),
                "-frames:v", "1", "-q:v", "2", str(frame_path),
            ],
            capture_output=True,
            check=True,
        )
        if not frame_path.exists():
            subprocess.run(
                ["ffmpeg", "-y", "-sseof", "-0.2", "-i", str(video_path), "-frames:v", "1", "-q:v", "2", str(frame_path)],
                capture_output=True,
                check=True,
            )
        with Image.open(frame_path) as im:
            frames.append(im.convert("RGB").copy())

    tile_w, tile_h = 640, 360
    sheet = Image.new("RGB", (tile_w * 3, tile_h * 2), (18, 18, 18))
    draw = ImageDraw.Draw(sheet)
    for i, im in enumerate(frames):
        resized = im.resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        r, c = divmod(i, 3)
        sheet.paste(resized, (c * tile_w, r * tile_h))
        ts_lbl = f"t={duration * fractions[i]:.1f}s"
        draw.rectangle([c * tile_w + 6, r * tile_h + 6, c * tile_w + 110, r * tile_h + 28], fill=(0, 0, 0))
        draw.text((c * tile_w + 12, r * tile_h + 10), ts_lbl, fill=(255, 255, 0))
    sheet_path = out_dir / "contact_sheet_full.png"
    sheet.save(sheet_path)

    mob_w, mob_h = 360, 202
    sample_indices = [1, 3, 5]
    mob_sheet = Image.new("RGB", (mob_w, mob_h * len(sample_indices)), (18, 18, 18))
    for row, idx in enumerate(sample_indices):
        resized = frames[idx].resize((mob_w, mob_h), Image.Resampling.LANCZOS)
        mob_sheet.paste(resized, (0, row * mob_h))
    mob_path = out_dir / "contact_sheet_360px_mobile.png"
    mob_sheet.save(mob_path)

    return sheet_path, mob_path


def run_vision_scene_check(
    client: GeminiFallbackClient,
    scene_id: str,
    full_sheet: Path,
    mobile_sheet: Path,
) -> dict[str, Any]:
    """Single batched Vision call checking overlaps, clipping, blank frames, and 360px readability."""
    prompt = (
        f"Inspect these two contact sheets for Manim scene `{scene_id}`:\n"
        "Image 1: 3x2 full-resolution keyframes across the clip.\n"
        "Image 2: 360px mobile-screen preview strip.\n\n"
        f"{load_user_rules_block()}"
        "Check strictly for:\n"
        "1. Overlapping text or colliding geometry\n"
        "2. Labels or graphics clipped outside the frame edge\n"
        "3. Completely blank/black frames (except brief intentional start/end)\n"
        "4. Unreadable/tiny labels on the 360px mobile preview\n"
        "5. Any severe violation of the USER MANDATORY RULES above (User Mandatory Rules always take priority over default skills).\n\n"
        'Return strict JSON: {"passed": true/false, "defects": ["specific defect 1", ...]}'
    )
    return client.generate_json(prompt, image_paths=[full_sheet, mobile_sheet])


def write_error_log(project_dir: Path, scene_id: str, payload: dict[str, Any]) -> None:
    logs_dir = project_dir / "work" / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)
    (logs_dir / f"{scene_id}_error.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def clear_error_log(project_dir: Path, scene_id: str) -> None:
    err_path = project_dir / "work" / "logs" / f"{scene_id}_error.json"
    if err_path.exists():
        err_path.unlink()


def render_and_check_scene(
    project_dir: Path,
    scene_id: str,
    quality_flag: str = "-qh",
    duration_tolerance: float = 1.2,
    skip_vision: bool = False,
) -> None:
    work = project_dir / "work"
    manifest = json.loads((work / "scenes_manifest.json").read_text(encoding="utf-8"))
    meta = next((s for s in manifest["scenes"] if s["scene_id"] == scene_id), None)
    if not meta:
        write_error_log(project_dir, scene_id, {
            "scene_id": scene_id,
            "stage": "manifest_missing_scene",
            "traceback": f"Scene {scene_id} not found in scenes_manifest.json",
        })
        raise RuntimeError(f"Scene {scene_id} not found in scenes_manifest.json")

    class_name = meta["class_name"]
    target_duration = float(meta["target_duration"])
    scene_py = work / "scenes" / f"{scene_id}.py"
    chunks_dir = work / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    out_mp4 = chunks_dir / f"{scene_id}.mp4"
    ok_flag = chunks_dir / f"{scene_id}.checked"

    if out_mp4.exists() and out_mp4.stat().st_size > 1000 and ok_flag.exists():
        clear_error_log(project_dir, scene_id)
        print(f"[render_check] {scene_id} already rendered and verified. Skipping.")
        return

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        media_dir = tmp_path / "media"
        cmd = [
            "python", "-m", "manim", "render", quality_flag,
            "--format", "mp4", "--media_dir", str(media_dir),
            str(scene_py), class_name,
        ]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            write_error_log(project_dir, scene_id, {
                "scene_id": scene_id,
                "stage": "render",
                "target_duration": target_duration,
                "traceback": (proc.stderr or proc.stdout)[-4000:],
            })
            raise RuntimeError(f"Manim render failed for {scene_id}:\n{(proc.stderr or proc.stdout)[-1500:]}")

        rendered_files = list(media_dir.rglob(f"{class_name}.mp4"))
        if not rendered_files:
            write_error_log(project_dir, scene_id, {
                "scene_id": scene_id,
                "stage": "render_missing_output",
                "target_duration": target_duration,
                "traceback": f"Render exited 0 but {class_name}.mp4 was not found.",
            })
            raise RuntimeError(f"Missing rendered MP4 for {scene_id}")

        shutil.copy2(rendered_files[0], out_mp4)

        # Gate 1: ffprobe duration check (0 API calls)
        actual_dur = ffprobe_duration(out_mp4)
        drift = abs(actual_dur - target_duration)
        if drift > duration_tolerance:
            write_error_log(project_dir, scene_id, {
                "scene_id": scene_id,
                "stage": "ffprobe_duration_mismatch",
                "target_duration": target_duration,
                "actual_duration": actual_dur,
                "drift_seconds": round(drift, 3),
                "traceback": f"Duration mismatch: actual={actual_dur:.2f}s vs target={target_duration:.2f}s (tolerance ±{duration_tolerance}s).",
            })
            raise RuntimeError(f"Duration mismatch on {scene_id}: actual={actual_dur:.2f}s vs target={target_duration:.2f}s")

        # Gate 2: Single contact-sheet + 360px mobile readability Vision check
        if not skip_vision:
            try:
                m_num = re.search(r"(\d+)$", scene_id)
                if m_num:
                    stagger_sec = ((int(m_num.group(1)) - 1) % 10) * 3
                    if stagger_sec > 0:
                        time.sleep(stagger_sec)
                sheet_dir = work / "logs" / f"{scene_id}_sheets"
                full_sheet, mob_sheet = extract_contact_sheets(out_mp4, actual_dur, sheet_dir)
                client = GeminiFallbackClient(
                    tiers=build_light_priority_chain(),
                    quota_state_path=work / ".quota_state.json",
                )
                verdict = run_vision_scene_check(client, scene_id, full_sheet, mob_sheet)
                if isinstance(verdict, list):
                    verdict = next((item for item in verdict if isinstance(item, dict)), {})
                if not isinstance(verdict, dict):
                    raise ValueError(f"Unexpected Vision verdict type: {type(verdict).__name__}")
            except Exception as v_exc:
                write_error_log(project_dir, scene_id, {
                    "scene_id": scene_id,
                    "stage": "vision_api_error",
                    "target_duration": target_duration,
                    "actual_duration": actual_dur,
                    "traceback": f"Vision Scene Check API/runtime error: {v_exc}",
                })
                raise RuntimeError(f"Vision Scene Check errored for {scene_id}: {v_exc}") from v_exc

            if not verdict.get("passed", False):
                write_error_log(project_dir, scene_id, {
                    "scene_id": scene_id,
                    "stage": "vision_scene_check",
                    "target_duration": target_duration,
                    "actual_duration": actual_dur,
                    "visual_defects": verdict.get("defects", []),
                })
                raise RuntimeError(f"Scene Check failed for {scene_id}: {verdict.get('defects')}")

    # Passed all gates -> clear any stale error log and mark verified!
    clear_error_log(project_dir, scene_id)
    ok_flag.write_text(json.dumps({"scene_id": scene_id, "duration": actual_dur, "status": "passed"}), encoding="utf-8")
    print(f"[render_check] {scene_id} PASSED ({actual_dur:.2f}s).")


def _sanitize_quality_argv(argv: list[str]) -> list[str]:
    """Allow `--quality -qh` (leading dash) as well as `--quality=-qh` without argparse failing."""
    out: list[str] = []
    i = 0
    while i < len(argv):
        if argv[i] == "--quality" and i + 1 < len(argv):
            out.append(f"--quality={argv[i + 1]}")
            i += 2
            continue
        out.append(argv[i])
        i += 1
    return out


def normalize_quality_flag(val: str) -> str:
    v = (val or "-qh").strip()
    if not v.startswith("-") and v in {"ql", "qm", "qh", "qk"}:
        v = f"-{v}"
    return v


def main() -> None:
    parser = argparse.ArgumentParser(description="Parallel Render & Scene Check")
    parser.add_argument("--project", required=True, help="Path to projects/<topic_name>")
    parser.add_argument("--scene-id", required=True, help="Scene ID (e.g. scene_01)")
    parser.add_argument("--quality", default="-qh", help="Manim quality flag (-ql, -qm, -qh)")
    parser.add_argument("--tolerance", type=float, default=1.2, help="Allowed duration drift in seconds")
    parser.add_argument("--skip-vision", action="store_true", help="Skip Vision check (for local dry runs)")
    args = parser.parse_args(_sanitize_quality_argv(sys.argv[1:]))

    render_and_check_scene(
        project_dir=Path(args.project).resolve(),
        scene_id=args.scene_id,
        quality_flag=normalize_quality_flag(args.quality),
        duration_tolerance=args.tolerance,
        skip_vision=args.skip_vision,
    )


if __name__ == "__main__":
    main()
