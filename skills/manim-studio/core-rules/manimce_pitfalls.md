# ManimCE 0.22 Core Syntax & Top 12 Anti-Crash Cheat Sheet (Optional Reference)

> **OPTIONAL SHIELD:** Use this quick reference to prevent the most common Manim Community Edition (`manim >= 0.22`) crashes—especially when running on fast fallback models or headless CI containers.

---

## Top 12 Crash Traps & Exact Fixes

### 1. Never Mix ManimGL (`manimlib`) with ManimCE (`manim`)
- **Wrong (ManimGL):** `from manimlib import *`, `InteractiveScene`, `ShowCreation(obj)`, `Tex(R"\pi")` for math, `self.camera.frame` on normal `Scene`.
- **Right (ManimCE):** `from manim import *`, `Scene` / `MovingCameraScene` / `ThreeDScene`, `Create(obj)`, `MathTex(r"\pi")`.

### 2. `self.camera.frame` Requires `MovingCameraScene`
- Accessing `self.camera.frame` inside a regular `Scene` throws `AttributeError`.
- Always inherit from `MovingCameraScene` when zooming/panning in 2D, and save/restore cleanly:
  ```python
  class ZoomDemo(MovingCameraScene):
      def construct(self):
          self.camera.frame.save_state()
          self.play(self.camera.frame.animate.move_to(target).set(width=4))
          self.play(Restore(self.camera.frame))
  ```

### 3. `Text(..., width=...)` Shrinks — It Does NOT Wrap!
- Passing `width=5` to a long `Text(...)` squashes the font down to tiny unreadable letters.
- **Fix:** Break lines explicitly with `\n` (short 2–4 word lines) or use `Paragraph(..., alignment="center", line_spacing=0.6)`.

### 4. `VGroup` vs. `Group` (Mixed Raster/Vector Crash)
- `VGroup` ONLY accepts vector `VMobject`s (`Circle`, `Text`, `MathTex`, `Line`, `Axes`). Putting an `ImageMobject` inside a `VGroup` raises `TypeError`.
- **Fix:** Use `Group(...)` whenever mixing `ImageMobject` (from `input/assets/`) with vector objects.

### 5. `Transform` vs. `ReplacementTransform` (Ghost Object Bug)
- `Transform(a, b)` mutates `a` into `b`'s shape, so **`a` stays the live object** (animating `b` later will do nothing or duplicate it!).
- `ReplacementTransform(a, b)` removes `a` and makes **`b` the live object**.
- **Rule of thumb:** Prefer `ReplacementTransform(old, new)` when switching to a new variable name.

### 6. Never Mutate the Same Mobject Twice in One `self.play()`
- **Crash/Glitch:** `self.play(box.animate.shift(RIGHT), box.animate.set_color(RED))`
- **Fix (Chain on one `.animate`):**
  ```python
  self.play(box.animate.shift(RIGHT).set_color(RED))
  ```
- Also avoid animating a `VGroup` and one of its child mobjects simultaneously in the same `self.play()`.

### 7. `Sector` vs. `AnnularSector` Keyword Collision
- In ManimCE 0.22, `Sector` takes `radius=...` (NOT `outer_radius`). `AnnularSector` takes `inner_radius=...` and `outer_radius=...`. Mixing them raises `TypeError`.

### 8. `Code` Mobject API in ManimCE 0.21–0.22
- Use `code_string=...` (or `code_file=...`), NEVER deprecated `code=...`.
- Do NOT set `paragraph_config={"color": ...}` — syntax colors come from Pygments `formatter_style`:
  ```python
  snippet = Code(
      code_string="def compound(p, r, t):\n    return p * (1 + r) ** t",
      language="python",
      formatter_style="monokai",
      background="rectangle",
      paragraph_config={"font_size": 24},
  )
  ```

### 9. `SurroundingRectangle` & Keyword Arguments
- `SurroundingRectangle(*mobjects, color=YELLOW, buff=0.15)` accepts multiple positional mobjects, so always pass `color`, `buff`, `corner_radius`, and `stroke_width` as **keyword arguments**.

### 10. 3D Labels Must Be Fixed in Frame (`ThreeDScene`)
- In `ThreeDScene`, normal labels rotate sideways with the 3D camera and become unreadable.
- **Fix:** Pin HUD titles/legends to screen space:
  ```python
  title = Text("Gradient Descent", font_size=34).to_corner(UL)
  self.add_fixed_in_frame_mobjects(title)
  ```
- Keep `Sphere` / `Surface` `resolution=(16, 32)` modest so headless Cairo renders stay fast.

### 11. Updaters & `always_redraw` Cleanup
- Use `ValueTracker` as the single source of truth for dynamic geometry, labels, and markers.
- Always call `mob.clear_updaters()` before `FadeOut` or transforming a dynamic object, otherwise it can snap back mid-fade.
- Do not recreate heavy `MathTex` objects inside `always_redraw` on every frame (triggers slow LaTeX compiles per frame!). Use `DecimalNumber` or update a `Text` label only when the formatted string changes.

### 12. Clean Text Crossfades (No Overlapping Glyphs)
- Swapping two unrelated labels at the same position with simultaneous `FadeOut(old), FadeIn(new)` creates unreadable overlapping letters at the midpoint.
- **Fix:** Sequence them cleanly:
  ```python
  self.play(Succession(FadeOut(old_label, run_time=0.25), FadeIn(new_label, run_time=0.25)))
  ```

---

## Fast API Reference (ManimCE 0.22)

- **Creation:** `Create`, `Write`, `FadeIn`, `GrowFromCenter`, `DrawBorderThenFill`
- **Removal:** `FadeOut`, `Uncreate`, `ShrinkToCenter`
- **Emphasis:** `Indicate(mob, color=YELLOW)`, `Circumscribe(mob, color=YELLOW)`, `Flash(point)`
- **Groups & Timing:** `AnimationGroup(...)`, `LaggedStart(*anims, lag_ratio=0.15)`, `Succession(...)`
- **Rate Functions:** `smooth` (default), `linear` (mandatory for real physical time & steady motion), `rate_functions.ease_out_cubic` (clean UI/card arrivals)
- **Layout:** `.arrange(RIGHT, buff=0.5)`, `.arrange_in_grid(rows=2, cols=3, buff=0.4)`, `.next_to(ref, DOWN, buff=0.3)`, `.to_edge(UP, buff=0.5)`, `.align_to(ref, LEFT)`
- **Math Coloring:** Split `MathTex` explicitly for clean `TransformMatchingTex`:
  ```python
  eq1 = MathTex("A", "=", "P", r"(1 + r)^t", font_size=48)
  eq1.set_color_by_tex("P", BLUE)
  eq1.set_color_by_tex("A", GREEN)
  ```
