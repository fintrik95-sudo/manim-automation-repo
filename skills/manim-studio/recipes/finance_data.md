# Recipe: Finance, Money & Data Visuals (100% Optional Playbook)

> **OPTIONAL PLAYBOOK:** Use these ManimCE 0.22 patterns when visualizing Finance, Investing, Compounding, Inflation, Tax, Cashflow, Business Metrics, or Data Comparisons. Modify freely or invent better visuals anytime.

---

## 1. Compounding & Growth Curves (Single Tracker Source of Truth)
Keep axes scales fixed so viewers honestly see linear vs. exponential divergence. Drive both the curve trace and live readout from ONE `ValueTracker`.

```python
from manim import *

class CompoundingGrowth(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 30, 5],
            y_range=[0, 100, 20],
            x_length=8.5,
            y_length=4.8,
            axis_config={"include_numbers": True, "font_size": 24},
        ).to_edge(DOWN, buff=0.8)

        x_lbl = axes.get_x_axis_label(Text("Years", font_size=26))
        y_lbl = axes.get_y_axis_label(Text("Value (x)", font_size=26))

        t = ValueTracker(0.1)

        # Principal (linear/flat) vs Compound (exponential)
        linear_curve = always_redraw(lambda: axes.plot(
            lambda x: 1 + 1.2 * x, x_range=[0, t.get_value()], color="#94A3B8", stroke_width=4
        ))
        comp_curve = always_redraw(lambda: axes.plot(
            lambda x: (1.15) ** x, x_range=[0, t.get_value()], color="#10B981", stroke_width=5
        ))
        tip_dot = always_redraw(lambda: Dot(
            axes.c2p(t.get_value(), (1.15) ** t.get_value()), color="#F59E0B", radius=0.09
        ))

        # Fast TeX-free live readout (no slow per-frame LaTeX compile)
        counter = always_redraw(lambda: Text(
            f"Year {int(t.get_value()):02d}  |  {(1.15)**t.get_value():.1f}x",
            font_size=34, color="#F8FAFC"
        ).to_edge(UP, buff=0.5))

        self.play(Create(axes), FadeIn(x_lbl, y_lbl), run_time=1.0)
        self.add(linear_curve, comp_curve, tip_dot, counter)
        self.play(t.animate.set_value(30), run_time=4.0, rate_func=linear)
        for mob in (linear_curve, comp_curve, tip_dot, counter):
            mob.clear_updaters()
```

---

## 2. Cashflow & Money-Pipe Animations (Causality Rule)
For *Income → Tax → Expenses → Investments* or *Bank/UPI/Supply Chain flows*:
1. Establish all nodes and pipes first.
2. Move a labeled token (`Dot` or small pill) along the exact pipe (`MoveAlongPath(..., rate_func=linear)`).
3. Emphasize the destination node **only after arrival** (`Indicate` or counter bump)—never flash all nodes simultaneously if the flow is sequential.
4. **Copy vs. Move Metaphor:** When money moves from Account A to Account B, deduct from A and add to B. When a digital record or interest rate is read/referenced, copy the token and keep the original intact.

---

## 3. Clean Comparisons, Tax Brackets & Stacked Bars
- **Shared Baseline & Equal Scale:** Never stretch one bar's scale to exaggerate a difference; use color, stroke, and a crisp hero callout (`+2.4x`, `30% Tax`) instead.
- **Data-to-Summary Grouping:** When showing individual transactions, samples, or records becoming a summary bar (e.g., Benford's Law, Survivorship Bias, Portfolio Allocation), first group the records by category, then stack them onto a shared baseline, and reveal the final count/percentage **after** the stack settles.
- **Hero Number Typography:** Put the unit or role right beside the large numeral so it is self-explanatory without narration:
  - Good: `12% CAGR` / `₹10L → ₹1.7Cr`
  - Weak: `12%` floating alone.

---

## 4. Finance & Data Anti-Clutter Checklist
- Max **3–4 data series** on screen at once; dim non-focal curves to `opacity=0.25`.
- Use tabular-friendly rounding (`1.2M`, `₹4.5L`, `18.4%`) so live counters don't jitter horizontally.
- Label **synthetic / example data** subtly (`Example: 15% p.a.`) when demonstrating a concept so numbers stay honest.
