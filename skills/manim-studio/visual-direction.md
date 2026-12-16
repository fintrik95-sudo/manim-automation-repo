# Visual Direction & Parallel Style Lock (100% Optional Reference)

> **OPTIONAL GUIDE:** Pick one of these directions, blend them, or invent a completely custom look for the video. The only practical goal is **visual cohesion across all parallel scenes** (`scene_01.py` ... `scene_N.py`).

---

## 1. Choose an Art Direction That Fits the Topic

Don't force a dark 3b1b look onto a Finance or Business video if a clean editorial look communicates better—and don't force a sterile spreadsheet look onto a Black Hole video.

| Direction | Best For | Visual Feel & Devices | Common Pitfall to Avoid |
| :--- | :--- | :--- | :--- |
| **A. Editorial / Finance Clean** | Finance, Money, Investing, Economics, Business, Case Studies | Deep navy (`#0B132B`) OR warm off-white (`#F8F6F1`) canvas, crisp tabular numerals, emerald profit (`#10B981`), coral loss (`#EF4444`), gold accent (`#F59E0B`), thin structural rules | Cramped tables, tiny axis labels, or decorative clutter overpowering the numbers |
| **B. Technical / 3b1b Dark Field** | Math, Physics, Space, AI/ML, Algorithms, Systems | Deep charcoal (`#0E1117`), subdued slate grid (`#2D3748`), luminous cyan/blue primary (`#38BDF8`), warm yellow highlight (`#FACC15`), magenta/orange secondary (`#FB7185`) | Making every object glow equally so nothing has visual hierarchy |
| **C. Geometric / Concept Storyboard** | Paradoxes, Game Theory, Psychology, Frameworks, General Explainers | Clean slate (`#111827`) or crisp light (`#FFFFFF`), bold geometric blocks, 2–3 high-contrast semantic colors, smooth morph transitions | Overshooting bounce animations that imply fake intermediate values |

---

## 2. The 3-State Layout Rule (Per Scene)
Before writing animation steps for a scene, mentally lay out **3 key frames**:
1. **Opening State:** Establish the focal subject with generous negative space.
2. **Densest State:** The peak moment when the most labels, arrows, or curves exist together—verify zero overlap and full safe-zone fit here first.
3. **Resolution / Takeaway State:** Clean visual payoff that holds the proof (not a generic fade-to-blank title card).

### Visual Hierarchy Rules
- **One primary focal object** at a time (largest size or highest contrast).
- **Semantic Color Lock:** Once a color means something in Scene 1 (e.g., `BLUE` = Principal / Input, `GREEN` = Compound Interest / Output, `RED` = Tax / Error / Loss, `YELLOW` = Key Insight), keep that exact meaning across the entire video.
- **No Fake Scale Distortion:** When comparing two bars, forces, or waves, use the **exact same axis/length scale**—emphasize the winner via stroke weight, color, or annotation, never by secretly stretching its scale.

---

## 3. Preventing Parallel Style Drift: `work/style_lock.json`
Because up to 15 parallel computers render scenes independently, the Planning stage (`plan.md`) should emit a lightweight `projects/<topic_name>/work/style_lock.json` for the current video. Every scene loads it at the top:

```json
{
  "direction": "editorial_finance_dark",
  "background": "#0B132B",
  "primary_ink": "#F8FAFC",
  "secondary_ink": "#94A3B8",
  "grid_muted": "#1E293B",
  "accent_primary": "#38BDF8",
  "accent_positive": "#10B981",
  "accent_negative": "#EF4444",
  "accent_highlight": "#F59E0B",
  "font_sans": "sans-serif",
  "font_mono": "monospace",
  "sizes": {
    "title": 46,
    "label": 32,
    "annotation": 24,
    "hero_number": 64
  }
}
```

### Clean Helper Snippet Inside Any Scene
```python
import json
from pathlib import Path
from manim import *

def load_style(path=None):
    # Auto-resolves projects/<topic_name>/work/style_lock.json from work/scenes/scene_XX.py
    p = Path(path) if path else Path(__file__).resolve().parent.parent / "style_lock.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {
        "background": "#0E1117",
        "primary_ink": "#F8FAFC",
        "secondary_ink": "#94A3B8",
        "accent_primary": "#38BDF8",
        "accent_positive": "#10B981",
        "accent_negative": "#EF4444",
        "accent_highlight": "#FACC15",
        "sizes": {"title": 46, "label": 32, "annotation": 24, "hero_number": 64},
    }
```
Setting `self.camera.background_color = STYLE["background"]` at the top of `construct()` guarantees seamless cuts when FFmpeg merges all 15 chunks.
