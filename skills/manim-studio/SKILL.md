---
name: manim-studio
description: |
  100% OPTIONAL visual & ManimCE 0.22 reference toolbox for automated explainer videos across ANY topic (STEM, Math, Physics, Algorithms, AI/ML, Finance, Money, Economics, Business, Psychology, or General Explainers).
  Use ONLY when helpful. Never mandatory — the agent has full autonomy to adapt, ignore, or pull better ideas from the internet or its own knowledge.
metadata:
  version: "1.0.0"
  engine: "Manim Community Edition (manim >= 0.22, from manim import *)"
  binding: "OPTIONAL_REFERENCE_ONLY"
---

# Manim Studio — Optional Reference Toolbox

> **TOP RULE (ZERO LOCK-IN):** Everything in `skills/manim-studio/` is **100% optional guidance**. You are NEVER forced to follow these templates, palettes, or recipes. For any video or scene, freely choose:
> 1. Use a relevant file from this folder if it fits the scene cleanly.
> 2. Fetch or apply better ideas from official ManimCE docs or the web.
> 3. Use your own creative design and engineering judgment.
>
> *(Only the pipeline's Hard Technical Contract — ManimCE `from manim import *`, No-Captions, No-Devanagari on-screen, exact Whisper timing sync, and valid render output — is mandatory.)*

---

## Smart Index (Open Only What You Need — Keep Context Light)

| If the scene needs... | Optional File to Consult |
| :--- | :--- |
| Picking a cohesive color/type theme & `style_lock.json` | [visual-direction.md](visual-direction.md) |
| Avoiding ManimCE 0.22 crashes & ManimGL syntax bugs | [core-rules/manimce_pitfalls.md](core-rules/manimce_pitfalls.md) |
| Finance, Money, Compounding, Cashflow, Charts & Counters | [recipes/finance_data.md](recipes/finance_data.md) |
| Math Proofs, Physics Simulations, Fractals & 3D Camera | [recipes/math_physics_3d.md](recipes/math_physics_3d.md) |
| Algorithms, Sorting, Grids, Trees, Graphs & AI/ML | [recipes/algorithms_ai.md](recipes/algorithms_ai.md) |
| Narrative Arcs, Show > Tell, Pacing & Visual Continuity | [recipes/storytelling_pacing.md](recipes/storytelling_pacing.md) |
| Ready-to-use Pipeline Stage Prompts (Plan, Codegen, Auto-Fix) | [prompts/](prompts/01_storyboard_plan_prompt.md) |

---

## Quick Technical Checklist (High-Impact Defaults)

### 1. Whisper Audio Sync Formula (Measured-Timing-First)
When `projects/<topic_name>/work/timing.json` provides a scene window `[start_sec, end_sec]`:
- Compute exact target duration: `TARGET = end_sec - start_sec`.
- Track cumulative elapsed time `elapsed` inside `construct()` across every `self.play(..., run_time=r)` and `self.wait(w)`.
- At the end of the scene, absorb minor drift cleanly:
  ```python
  remaining = max(0.0, TARGET - elapsed)
  if remaining > 0.05:
      self.wait(remaining)
  ```
- Keep total scene duration within **±0.15s** of `TARGET`. Avoid dead freezes longer than **2.0s** without subtle visual motion (e.g., slow ambient highlight, tracker drift, or pointer focus).

### 2. Safe-Zone & Anti-Overlap Contract (16:9 Default)
- Standard 16:9 Manim frame is `14.22 × 8.0` scene units (`x ∈ [-7.11, 7.11]`, `y ∈ [-4.0, 4.0]`).
- Keep **all** focal geometry, labels, arrowheads, and motion extrema inside the safe box:
  - Max width: `config.frame_width - 1.2` (~`13.0` units)
  - Max height: `config.frame_height - 1.0` (~`7.0` units)
- Before introducing new primary content in the same region, explicitly `FadeOut` or `Transform` / `ReplacementTransform` the previous layer so text never stacks or collides.
- For full compositions, fit safely after arranging:
  ```python
  if group.width > config.frame_width - 1.2:
      group.scale_to_fit_width(config.frame_width - 1.2)
  if group.height > config.frame_height - 1.0:
      group.scale_to_fit_height(config.frame_height - 1.0)
  ```

### 3. 360px Mobile Readability Rule
Most YouTube viewers watch on phones (~360px effective width).
- **Minimum font sizes (16:9):** Title/Claim `42–56`, Primary Labels/Numbers `30–38`, Secondary Axis/Annotations `22–28`. Never drop essential labels below `20`.
- **Short labels only:** Use 1–4 word English/Universal labels (`ROI +18%`, `Step 2`, `Loss`, `v = dx/dt`). Never put full narration sentences or subtitles on screen.
- **Zero Devanagari on screen:** Keep all on-screen text in clean English, numerals, currency symbols, or universal mathematical notation (`MathTex`).

### 4. Headless Render Command (Docker / GitHub Actions)
```bash
python -m manim render -ql --format mp4 scene_01.py Scene01   # Fast preview / check
python -m manim render -qh --format mp4 scene_01.py Scene01   # Production 1080p60
```
Never pass `-p` (preview player) in headless CI runners.
