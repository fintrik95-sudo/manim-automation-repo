# Universal GitHub Actions Video Generation Pipeline (ManimCE 0.22)

100% project-agnostic, crash-proof GitHub Actions video automation engine with cached Docker, **max 15 parallel render runners**, strict top-down Gemini model fallback, failure-only Antigravity auto-fix, and a **100% optional** Manim Studio skill toolbox (`skills/manim-studio/`).

## 1. Quick Setup (GitHub Secrets)
Go to **Repo Settings → Secrets and variables → Actions** and add:
- `GEMINI_API_KEYS` *(required)*: One or more Gemini API keys (comma or newline separated) for automatic key rotation + strict top-down fallback (`gemini-4-hydrogen` `xhigh` → `gemini-3.8-flash` `high` → `gemini-3.6-flash` `high` → `gemini-3.5-flash-lite` `high`).
- `ANTIGRAVITY_API_KEY` *(optional)*: Dedicated key(s) for failure-only error fixes (falls back to `GEMINI_API_KEYS` if omitted).
- `GEMINI_TIER_1_5_MODEL` *(optional)*: Insert a mid-tier model (e.g., `gemini-3.1-pro-preview`) between Hydrogen and 3.8 Flash.

## 2. Folder Structure (Per Video)
Drop your files anywhere inside `projects/<topic_name>/input/` (any filename, Hindi/Hinglish/English, any common extension):

```text
projects/<topic_name>/
├── input/
│   ├── topic/       # Idea or topic (.txt, .md, .docx, .pdf, .rtf)
│   ├── research/    # Optional research docs
│   ├── script/      # Optional pre-written script
│   ├── voice/       # Optional pre-recorded audio (.mp3, .wav, .m4a, etc.)
│   └── assets/      # Strictly optional & relevance-checked media
├── work/            # Auto-managed checkpoints (auto-resume ready)
└── output/          # Final deliverables only: final.mp4 & notes.txt
```

## 3. Run the Pipeline
1. Push your `projects/<topic_name>/input/...` files to the repo.
2. Open **Actions → Universal Video Automation Pipeline → Run workflow**.
3. Enter `topic_name` (exact folder name under `projects/`) and click **Run workflow**.
4. Download your finished video from `projects/<topic_name>/output/final.mp4` or the `final-video-<topic_name>` workflow artifact.
