"""Zero-API Deterministic Input & Checkpoint Router (Step 2).

Scans projects/<topic_name>/input/ (5 subfolders + direct-drop fallback) and work/ checkpoints.
Supports ANY filename, ANY language (Hindi/Hinglish/English), and common formats:
  - Text/Docs: .txt, .md, .json, .docx, .pdf, .rtf
  - Audio:     .mp3, .wav, .m4a, .ogg, .aac, .flac
  - Assets:    .png, .jpg, .jpeg, .webp, .svg, .mp4, .ttf, .otf

0 AI calls when inputs are clear; flags `needs_antigravity_routing=true` ONLY for ambiguous files.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from typing import Any

TEXT_EXTS = {".txt", ".md", ".json", ".docx", ".pdf", ".rtf"}
AUDIO_EXTS = {".mp3", ".wav", ".m4a", ".ogg", ".aac", ".flac"}
ASSET_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".mp4", ".ttf", ".otf"} | AUDIO_EXTS

MAX_PARALLEL_MATRIX = 15


def extract_text(path: Path) -> str:
    """Read text cleanly from .txt, .md, .json, .docx, .pdf, or .rtf in any language."""
    ext = path.suffix.lower()
    if ext in {".txt", ".md", ".json"}:
        return path.read_text(encoding="utf-8", errors="replace").strip()
    if ext == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        return "\n".join((page.extract_text() or "") for page in reader.pages).strip()
    if ext == ".docx":
        from docx import Document
        doc = Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip()).strip()
    if ext == ".rtf":
        from striprtf.striprtf import rtf_to_text
        return rtf_to_text(path.read_text(encoding="utf-8", errors="replace")).strip()
    return ""


def _list_files(folder: Path, allowed_exts: set[str] | None = None) -> list[Path]:
    if not folder.exists():
        return []
    out = []
    for p in sorted(folder.rglob("*")):
        if p.is_file() and not p.name.startswith(".") and p.stat().st_size > 0:
            if allowed_exts is None or p.suffix.lower() in allowed_exts:
                out.append(p)
    return out


def scan_inputs(project_dir: Path) -> dict[str, Any]:
    """Discover user inputs across the 5 standard subfolders plus direct input/ fallback."""
    inp = project_dir / "input"
    found: dict[str, list[str]] = {
        "topic": [str(p) for p in _list_files(inp / "topic", TEXT_EXTS)],
        "research": [str(p) for p in _list_files(inp / "research", TEXT_EXTS)],
        "script": [str(p) for p in _list_files(inp / "script", TEXT_EXTS)],
        "voice": [str(p) for p in _list_files(inp / "voice", AUDIO_EXTS)],
        "assets": [str(p) for p in _list_files(inp / "assets", ASSET_EXTS)],
    }
    ambiguous_files: list[str] = []

    # Fallback: scan files dropped directly inside input/ (not inside the 5 subfolders)
    if inp.exists():
        for p in sorted(inp.iterdir()):
            if not p.is_file() or p.name.startswith("."):
                continue
            ext = p.suffix.lower()
            if ext in AUDIO_EXTS:
                found["voice"].append(str(p))
            elif ext in ASSET_EXTS - AUDIO_EXTS:
                found["assets"].append(str(p))
            elif ext in TEXT_EXTS:
                low_name = p.name.lower()
                if "script" in low_name:
                    found["script"].append(str(p))
                    continue
                if "research" in low_name:
                    found["research"].append(str(p))
                    continue
                if "topic" in low_name:
                    found["topic"].append(str(p))
                    continue

                # Deterministic heuristic by content length/structure for generic filenames
                try:
                    txt = extract_text(p)
                except Exception:
                    ambiguous_files.append(str(p))
                    continue
                low = txt.lower()
                if not txt.strip():
                    continue
                if (ext == ".json" and ("narration" in low or "scenes" in low or "segments" in low)) or ("scene 1" in low and "scene 2" in low):
                    found["script"].append(str(p))
                elif len(txt) <= 1200:
                    found["topic"].append(str(p))
                else:
                    found["research"].append(str(p))
            else:
                ambiguous_files.append(str(p))

    return {
        "inputs": found,
        "ambiguous_files": ambiguous_files,
        "needs_antigravity_routing": len(ambiguous_files) > 0 and not any(
            found[k] for k in ("topic", "research", "script", "voice")
        ),
    }


def determine_route(project_dir: Path) -> dict[str, Any]:
    """Combine input/ scan with work/ & output/ checkpoints to compute exact next stage."""
    scan = scan_inputs(project_dir)
    inputs = scan["inputs"]
    work = project_dir / "work"
    output = project_dir / "output"

    # 1. Already finished? (either local final.mp4 or published to GitHub Releases)
    final_mp4 = output / "final.mp4"
    if (final_mp4.exists() and final_mp4.stat().st_size > 10_000) or (work / ".merge_done").exists():
        return {**scan, "next_stage": "done", "pending_scenes": [], "matrix_json": "[]"}

    # 2. Check existing scenes & chunks for render/merge resume
    scenes_dir = work / "scenes"
    chunks_dir = work / "chunks"
    scene_files = sorted(scenes_dir.glob("scene_*.py")) if scenes_dir.exists() else []
    manifest_path = work / "scenes_manifest.json"
    manifest_scenes: list[str] = []
    if manifest_path.exists():
        try:
            mdata = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest_scenes = [s["scene_id"] for s in mdata.get("scenes", [])]
        except Exception:
            manifest_scenes = []

    if scene_files and (not manifest_scenes or len(scene_files) >= len(manifest_scenes)):
        scene_ids = manifest_scenes or [p.stem for p in scene_files]
        logs_dir = work / "logs"
        pending: list[str] = []
        exhausted: list[str] = []
        for sid in scene_ids:
            chunk = chunks_dir / f"{sid}.mp4"
            ok_flag = chunks_dir / f"{sid}.checked"
            if not (chunk.exists() and chunk.stat().st_size > 1000 and ok_flag.exists()):
                retry_file = logs_dir / f"{sid}_retries.json"
                attempts = 0
                if retry_file.exists():
                    try:
                        attempts = int(json.loads(retry_file.read_text(encoding="utf-8")).get("attempts", 0))
                    except Exception:
                        attempts = 0
                if attempts >= 2:
                    exhausted.append(sid)
                else:
                    pending.append(sid)
        if not pending and not exhausted:
            return {**scan, "next_stage": "merge", "pending_scenes": [], "matrix_json": "[]"}
        if not pending and exhausted:
            return {
                **scan,
                "next_stage": "failed_max_retries",
                "pending_scenes": exhausted,
                "matrix_json": "[]",
            }
        capped = pending[:MAX_PARALLEL_MATRIX]
        return {
            **scan,
            "next_stage": "render",
            "pending_scenes": pending,
            "matrix_json": json.dumps(capped),
        }

    # 3. Pre-render checkpoint detection (latest completed stage wins)
    if (work / "plan.md").exists() and (work / "style_lock.json").exists() and (work / "scenes_manifest.json").exists():
        next_stage = "codegen"
    elif (work / "timing.json").exists():
        next_stage = "plan"
    elif (work / "narration.wav").exists() or inputs["voice"]:
        next_stage = "whisper" if (work / "narration.wav").exists() else "voice"
    elif (work / "script_audited.json").exists():
        next_stage = "voice"
    elif (work / "script.json").exists() or inputs["script"]:
        next_stage = "audit"
    elif (work / "research.md").exists() or inputs["research"]:
        next_stage = "script"
    elif inputs["topic"]:
        next_stage = "research"
    else:
        next_stage = "ambiguous" if scan["ambiguous_files"] else "error_no_input"

    return {
        **scan,
        "next_stage": next_stage,
        "pending_scenes": [],
        "matrix_json": "[]",
    }


def write_github_outputs(route: dict[str, Any]) -> None:
    gh_out = os.environ.get("GITHUB_OUTPUT")
    if not gh_out:
        return
    with open(gh_out, "a", encoding="utf-8") as fh:
        fh.write(f"next_stage={route['next_stage']}\n")
        fh.write(f"needs_antigravity_routing={str(route['needs_antigravity_routing']).lower()}\n")
        fh.write(f"matrix_json={route['matrix_json']}\n")
        fh.write(f"pending_count={len(route['pending_scenes'])}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Deterministic Input & Checkpoint Router")
    parser.add_argument("--project", required=True, help="Path to projects/<topic_name>")
    args = parser.parse_args()

    project_dir = Path(args.project).resolve()
    route = determine_route(project_dir)

    work = project_dir / "work"
    work.mkdir(parents=True, exist_ok=True)
    (work / "route_state.json").write_text(json.dumps(route, indent=2), encoding="utf-8")
    write_github_outputs(route)
    print(json.dumps(route, indent=2))


if __name__ == "__main__":
    main()
