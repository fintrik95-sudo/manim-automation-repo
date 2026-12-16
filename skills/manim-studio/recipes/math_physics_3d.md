# Recipe: Math Proofs, Physics Simulations & 3D Camera (100% Optional Playbook)

> **OPTIONAL PLAYBOOK:** Use these ManimCE 0.22 patterns for Geometry, Calculus, Paradoxes, Fractals, Physics Simulations, Waves, Orbits, and 3D Scenes. Adapt or replace freely.

---

## 1. Physics & Simulation Time Must Stay `linear`
When showing physical motion (Double Pendulum, Brachistochrone race, Orbital Mechanics, Active Noise Cancellation, Coin Rotation):
- **Never apply smooth/bounce easing to physical time!** Use `rate_func=linear` on the time `ValueTracker` so real speed, acceleration, and energy remain truthful.
- **Shared Clock for Controlled Comparisons:** When racing two systems (e.g., Straight Ramp vs. Cycloid Curve, or two Double Pendulums with `0.001` initial offset), drive **both** from the **exact same `ValueTracker`** so equal elapsed time is visually undeniable.
- **Equal-Scale Force Arrows:** If two forces are equal (e.g., Gravity vs. Nuclear Fusion equilibrium), draw their arrows with the **exact same length scale**.

---

## 2. Continuous Representation Handoff (Visual Anchor)
When connecting two views of the same math (e.g., Rotating Circle / Epicycles → Sine Wave, or Geometry → Formula):
- Keep the **shared tracked point** alive as you slide the first view to the left and reveal the second view on the right.
- Connect them with a thin dashed horizontal/vertical projection line driven by `always_redraw` so viewers *see* why both representations are identical.

---

## 3. 2D Camera Zoom & Fractals (`MovingCameraScene`)
For Coastline Paradox, Mandelbrot zoom, Local Linearity, or zooming into a dense graph:
1. Establish the wide overview first and draw a subtle framing rectangle around the target zone.
2. Save the overview state once: `self.camera.frame.save_state()`.
3. Remove wide-shot titles before zooming in; introduce local annotations **after** the camera settles, scaled proportionally to `current_frame_width / overview_width`.
4. Return cleanly via `self.play(Restore(self.camera.frame))` instead of guessing coordinates.

---

## 4. 3D Scenes Done Right (`ThreeDScene`)
For Tesseract projection, Möbius Strip, Non-Euclidean Sphere, Spacetime Curvature, and 3D Gradient Descent Loss Landscapes:

```python
from manim import *

class Clean3DExample(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=65 * DEGREES, theta=-45 * DEGREES)

        axes = ThreeDAxes(x_range=[-3, 3, 1], y_range=[-3, 3, 1], z_range=[-2, 2, 1])
        surface = Surface(
            lambda u, v: axes.c2p(u, v, 0.25 * (u**2 + v**2) - 1.0),
            u_range=[-2.2, 2.2],
            v_range=[-2.2, 2.2],
            resolution=(16, 16),  # Modest resolution = fast CI Cairo render
            fill_opacity=0.75,
        )
        surface.set_color_by_gradient(BLUE, TEAL, YELLOW)

        # Pin HUD labels to screen space so they never rotate sideways
        hud_title = Text("Loss Landscape", font_size=34).to_corner(UL, buff=0.5)
        self.add_fixed_in_frame_mobjects(hud_title)

        self.play(Create(axes), Create(surface), FadeIn(hud_title), run_time=1.8)
        self.begin_ambient_camera_rotation(rate=0.2)
        self.wait(3.0)
        self.stop_ambient_camera_rotation()
```

### 3D Safety Rules
- **Check projected bounds across rotation:** Keep HUD legends in corners (`UL` or `UR`) with generous padding so rotating 3D geometry doesn't swing behind and collide with them.
- **Modest Resolution:** Keep `Sphere` / `Surface` resolution around `(12, 24)` to `(18, 32)` so parallel Cairo jobs render fast without OOM.
- **Assembled → Exploded → Restored:** For layered 3D explanations (like Banach-Tarski or stacked layers), show the assembled shape first, separate pieces cleanly, rotate to inspect, and return cleanly.

---

## 5. Algebraic Derivations (Show the Operation, Not Magic)
- Split `MathTex` into explicit tokens (`MathTex("a^2", "+", "b^2", "=", "c^2")`) before using `TransformMatchingTex`.
- Keep the `=` sign visually aligned across derivation steps.
- When cancelling terms, show the cancellation mark, pause briefly, clear the mark, and **then** slide remaining terms together (so moving terms don't look crossed out).
