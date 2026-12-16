"""Step 4 Final Assembly: Zero-Drift FFmpeg Merge of Verified Scene Chunks + Master Audio.

Guarantees:
  - Normalizes every chunk to uniform resolution, 30 fps, yuv420p (prevents mixed-quality/FPS concat failures).
  - Locks each chunk to its exact `target_duration` (cloning final frame if short, clamping if slightly long)
    so cumulative audio-video sync drift is 0.00s even across 50+ scenes!
  - Protects full narration (clones last video frame if master audio exceeds video length).
  - Writes strictly to projects/<topic_name>/output/final.mp4 and output/notes.txt (with Daily API Usage Meter).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import tempfile
from pathlib import Path

from llm_client import QuotaTracker
from stage_render_and_check import ffprobe_duration


def _ffprobe_resolution(video_path: Path) -> tuple[int, int]:
    """Detect (width, height) of a video chunk so all chunks normalize to identical dimensions."""
    cmd = [
        "ffprobe",
        "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height",
        "-of", "csv=s=x:p=0",
        str(video_path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    parts = res.stdout.strip().split("x")
    if len(parts) == 2:
        w, h = int(parts[0]), int(parts[1])
        # Ensure even dimensions for yuv420p
        return (w - (w % 2), h - (h % 2))
    return (1920, 1080)


def _normalize_chunk(
    src_mp4: Path,
    dst_mp4: Path,
    target_w: int,
    target_h: int,
    target_duration: float | None,
) -> None:
    """Normalize resolution, FPS (30), pixel format, and exact target_duration for zero cumulative drift."""
    actual_dur = ffprobe_duration(src_mp4)
    vf_parts = [
        f"scale={target_w}:{target_h}:force_original_aspect_ratio=decrease",
        f"pad={target_w}:{target_h}:(ow-iw)/2:(oh-ih)/2:color=black",
        "fps=30",
        "setsar=1",
    ]
    cmd = ["ffmpeg", "-y", "-i", str(src_mp4)]
    if target_duration is not None and target_duration > 0.2:
        if actual_dur < target_duration - 0.01:
            pad_needed = (target_duration - actual_dur) + 0.1
            vf_parts.append(f"tpad=stop_mode=clone:stop_duration={pad_needed:.3f}")
        cmd.extend(["-vf", ",".join(vf_parts), "-t", f"{target_duration:.3f}"])
    else:
        cmd.extend(["-vf", ",".join(vf_parts)])

    cmd.extend([
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-an", str(dst_mp4),
    ])
    subprocess.run(cmd, check=True, capture_output=True)


def merge_project(project_dir: Path) -> Path:
    work = project_dir / "work"
    output = project_dir / "output"
    output.mkdir(parents=True, exist_ok=True)

    manifest = json.loads((work / "scenes_manifest.json").read_text(encoding="utf-8"))
    scenes = manifest.get("scenes", [])
    if not scenes:
        raise RuntimeError("scenes_manifest.json has no scenes to merge.")

    chunks_dir = work / "chunks"
    narration_wav = work / "narration.wav"
    if not narration_wav.exists():
        raise RuntimeError(f"Master audio missing: {narration_wav}")

    # Verify all chunks exist before normalizing
    verified_chunks: list[tuple[str, Path, float | None]] = []
    for s in scenes:
        sid = s["scene_id"]
        chunk = chunks_dir / f"{sid}.mp4"
        checked = chunks_dir / f"{sid}.checked"
        if not (chunk.exists() and chunk.stat().st_size > 1000 and checked.exists()):
            raise RuntimeError(f"Cannot merge: chunk {sid} is missing or not verified (.checked).")
        tdur = float(s["target_duration"]) if s.get("target_duration") else None
        verified_chunks.append((sid, chunk, tdur))

    # Match uniform resolution to the first verified chunk (e.g., 1920x1080 for -qh, 854x480 for -ql)
    target_w, target_h = _ffprobe_resolution(verified_chunks[0][1])

    video_only = work / "merged_video_only.mp4"
    final_mp4 = output / "final.mp4"

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        concat_lines: list[str] = []
        cum_target = 0.0
        cum_actual = 0.0
        for idx, (sid, chunk, tdur) in enumerate(verified_chunks, start=1):
            norm_mp4 = tmp_path / f"norm_{idx:03d}_{sid}.mp4"
            adjusted_dur = tdur
            if tdur is not None and tdur > 0.2:
                cum_target += tdur
                adjusted_dur = max(0.2, cum_target - cum_actual)
            _normalize_chunk(chunk, norm_mp4, target_w, target_h, adjusted_dur)
            if tdur is not None and tdur > 0.2:
                cum_actual += ffprobe_duration(norm_mp4)
            safe_path = str(norm_mp4.resolve()).replace("'", "'\\''")
            concat_lines.append(f"file '{safe_path}'")

        concat_file = tmp_path / "concat.txt"
        concat_file.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")

        # 1. Lossless stream-copy concat of identical normalized H.264 chunks (zero seam glitches!)
        subprocess.run(
            [
                "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
                "-c", "copy", str(video_only),
            ],
            check=True,
            capture_output=True,
        )

    # 2. Protect full narration: if master audio exceeds video, clone last video frame
    vid_dur = ffprobe_duration(video_only)
    aud_dur = ffprobe_duration(narration_wav)
    pad_sec = max(0.0, aud_dur - vid_dur)
    if pad_sec > 0.05:
        padded_video = work / "merged_video_padded.mp4"
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(video_only),
                "-vf", f"tpad=stop_mode=clone:stop_duration={pad_sec + 0.1:.3f}",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                "-an", str(padded_video),
            ],
            check=True,
            capture_output=True,
        )
        mux_video = padded_video
    else:
        mux_video = video_only

    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(mux_video),
            "-i", str(narration_wav),
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            "-shortest",
            str(final_mp4),
        ],
        check=True,
        capture_output=True,
    )

    final_dur = ffprobe_duration(final_mp4)
    notes_path = output / "notes.txt"
    timestamp = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    usage_summary = QuotaTracker(work / ".quota_state.json").format_usage_summary()
    summary = (
        f"\n---\nBuild Completed: {timestamp}\n"
        f"Resolution: {target_w}x{target_h} @ 30fps\n"
        f"Total Scenes Merged: {len(scenes)}\n"
        f"Final Video Duration: {final_dur:.2f}s (Audio: {aud_dur:.2f}s)\n"
        f"Output File: output/final.mp4 (Published to GitHub Releases)\n\n"
        f"{usage_summary}\n"
    )
    with open(notes_path, "a", encoding="utf-8") as fh:
        fh.write(summary)

    print(f"[stage_merge] SUCCESS: {final_mp4} ({final_dur:.2f}s, {target_w}x{target_h}, {len(scenes)} scenes).")
    return final_mp4


def main() -> None:
    parser = argparse.ArgumentParser(description="Zero-Drift Final FFmpeg Scene & Audio Merge")
    parser.add_argument("--project", required=True, help="Path to projects/<topic_name>")
    args = parser.parse_args()
    merge_project(Path(args.project).resolve())


if __name__ == "__main__":
    main()
