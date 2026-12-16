import json
import math
from pathlib import Path
import numpy as np
from manim import *


def load_style(path=None):
    p = Path(path) if path else Path(__file__).resolve().parent.parent / "style_lock.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {
        "direction": "technical_cyber_dark",
        "background": "#0A0D14",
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
            "title": 42,
            "label": 28,
            "annotation": 20,
            "hero_number": 58,
        },
    }


class Scene03(Scene):
    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        PRIMARY_INK = STYLE["primary_ink"]
        SECONDARY_INK = STYLE["secondary_ink"]
        GRID_MUTED = STYLE["grid_muted"]
        SKY_BLUE = STYLE["accent_primary"]
        EMERALD = STYLE["accent_positive"]
        CRIMSON = STYLE["accent_negative"]
        AMBER = STYLE["accent_highlight"]
        CARD_FILL = "#111827"

        FONT_SANS = STYLE.get("font_sans", "sans-serif")
        FONT_MONO = STYLE.get("font_mono", "monospace")

        sizes = STYLE.get("sizes", {})
        FS_TITLE = max(42, int(sizes.get("title", 42)))
        FS_LABEL = max(30, int(sizes.get("label", 30)))
        FS_ANNOT = max(22, int(sizes.get("annotation", 22)))
        FS_HERO = max(58, int(sizes.get("hero_number", 58)))

        def make_pill(text_str, font_size, text_color, border_color, fill_color=CARD_FILL, pad_x=0.34, pad_y=0.22, font=FONT_SANS):
            txt = Text(text_str, font=font, font_size=font_size, color=text_color)
            box = RoundedRectangle(
                width=txt.width + pad_x,
                height=txt.height + pad_y,
                corner_radius=0.14,
                stroke_color=border_color,
                stroke_width=2.5,
                fill_color=fill_color,
                fill_opacity=0.95,
            )
            txt.move_to(box.get_center())
            return VGroup(box, txt)

        # =====================================================================
        # ACT 1 (0.00s -> 17.30s): The Scaling Explosion (N = 100 -> 1,000,000)
        # =====================================================================
        title_text = Text("Scaling Explosion", font=FONT_SANS, font_size=FS_TITLE, color=PRIMARY_INK)
        title_text.move_to([-3.45, 3.16, 0])

        size_pill = make_pill("Size Jump: 10,000x", FS_LABEL, AMBER, AMBER, pad_x=0.36, pad_y=0.20)
        size_pill.move_to([3.95, 3.16, 0])
        title_group = VGroup(title_text, size_pill)

        axes = Axes(
            x_range=[2, 6, 1],
            y_range=[0, 5, 1],
            x_length=7.6,
            y_length=3.6,
            axis_config={
                "color": SECONDARY_INK,
                "stroke_width": 2.5,
                "include_tip": False,
                "include_numbers": False,
            },
            tips=False,
        )
        axes.shift(LEFT * 1.15 + DOWN * 0.45)

        grid_lines = VGroup()
        for yv in range(1, 6):
            gl = DashedLine(
                axes.c2p(2, yv),
                axes.c2p(6, yv),
                dash_length=0.10,
                stroke_width=1.4,
                color=GRID_MUTED,
            )
            grid_lines.add(gl)

        x_tick_map = {2: "100", 3: "1K", 4: "10K", 5: "100K", 6: "1M"}
        x_labels = VGroup()
        for xv, lbl in x_tick_map.items():
            t = Text(lbl, font=FONT_MONO, font_size=FS_ANNOT, color=SECONDARY_INK)
            t.next_to(axes.c2p(xv, 0), DOWN, buff=0.20)
            x_labels.add(t)

        y_tick_map = {0: "1x", 1: "10x", 2: "100x", 3: "1Kx", 4: "10Kx", 5: "100Kx"}
        y_labels = VGroup()
        for yv, lbl in y_tick_map.items():
            t = Text(lbl, font=FONT_MONO, font_size=FS_ANNOT, color=SECONDARY_INK)
            t.next_to(axes.c2p(2, yv), LEFT, buff=0.18)
            y_labels.add(t)

        y_axis_header = Text("Work Growth", font=FONT_SANS, font_size=FS_ANNOT, color=PRIMARY_INK)
        y_axis_header.next_to(axes.c2p(2, 5), UP, buff=0.24).shift(RIGHT * 0.35)

        x_axis_header = Text("Items (N)", font=FONT_SANS, font_size=FS_ANNOT, color=PRIMARY_INK)
        x_axis_header.next_to(axes.c2p(6, 0), RIGHT, buff=0.22)

        axes_labels = VGroup(grid_lines, x_labels, y_labels, y_axis_header, x_axis_header)

        # Beat 1.1: 0.00s -> 2.00s
        self.play(
            FadeIn(title_group, shift=DOWN * 0.18),
            Create(axes),
            FadeIn(axes_labels),
            run_time=1.60,
        )
        self.wait(0.40)

        # Beat 1.2: 2.00s -> 5.30s (100 -> 1,000,000 sweep)
        x_tracker = ValueTracker(2.0)
        start_dot = Dot(axes.c2p(2, 0), radius=0.08, color=AMBER)

        span_line = Arrow(
            start=[axes.c2p(2, 0)[0], -3.06, 0],
            end=[axes.c2p(6, 0)[0], -3.06, 0],
            buff=0,
            stroke_width=3.5,
            max_tip_length_to_length_ratio=0.035,
            color=AMBER,
        )
        span_label_bg = RoundedRectangle(
            width=2.55,
            height=0.40,
            corner_radius=0.10,
            stroke_color=AMBER,
            stroke_width=1.8,
            fill_color=STYLE["background"],
            fill_opacity=1.0,
        ).move_to(span_line.get_center())
        span_label_txt = Text("100 -> 1,000,000", font=FONT_MONO, font_size=FS_ANNOT, color=AMBER)
        span_label_txt.move_to(span_label_bg.get_center())
        span_badge = VGroup(span_label_bg, span_label_txt)

        x_guide = always_redraw(
            lambda: DashedLine(
                axes.c2p(x_tracker.get_value(), 0),
                axes.c2p(x_tracker.get_value(), 4.9),
                dash_length=0.12,
                stroke_width=2.0,
                color=AMBER,
            )
        )

        self.add(x_guide)
        self.play(FadeIn(start_dot), FadeIn(span_badge), run_time=0.80)
        self.play(
            x_tracker.animate.set_value(6.0),
            Create(span_line),
            run_time=2.10,
            rate_func=smooth,
        )
        x_guide.clear_updaters()
        self.wait(0.40)

        # Beat 1.3: 5.30s -> 9.20s (Merge Sort: 33,000x)
        def merge_y(x):
            return (x - 2.0) + 1.087 * math.log10(x / 2.0)

        merge_curve = axes.plot(merge_y, x_range=[2.0, 6.0, 0.05], color=EMERALD, stroke_width=5.0)
        merge_end = axes.c2p(6.0, merge_y(6.0))
        merge_dot = Dot(axes.c2p(2.0, 0.0), radius=0.09, color=EMERALD)

        merge_badge = make_pill("Merge: 33,000x", FS_LABEL, EMERALD, EMERALD, pad_x=0.30, pad_y=0.20)
        merge_badge.move_to([4.72, 0.28, 0])
        merge_leader = Line(
            merge_end,
            merge_badge.get_left() + LEFT * 0.05,
            color=EMERALD,
            stroke_width=2.5,
        )

        self.play(
            Create(merge_curve),
            MoveAlongPath(merge_dot, merge_curve),
            FadeOut(x_guide),
            run_time=2.40,
            rate_func=smooth,
        )
        self.play(
            Create(merge_leader),
            FadeIn(merge_badge, shift=RIGHT * 0.15),
            Indicate(merge_dot, color=EMERALD, scale_factor=1.3),
            run_time=0.90,
        )
        self.wait(0.60)

        # Beat 1.4: 9.20s -> 11.90s (QuickSort: 38,000x)
        def quick_y(x):
            return (x - 2.0) + 1.215 * math.log10(x / 2.0)

        quick_curve = axes.plot(quick_y, x_range=[2.0, 6.0, 0.05], color=SKY_BLUE, stroke_width=5.0)
        quick_end = axes.c2p(6.0, quick_y(6.0))
        quick_dot = Dot(axes.c2p(2.0, 0.0), radius=0.09, color=SKY_BLUE)

        quick_badge = make_pill("Quick: 38,000x", FS_LABEL, SKY_BLUE, SKY_BLUE, pad_x=0.30, pad_y=0.20)
        quick_badge.move_to([4.72, 1.18, 0])
        quick_leader = Line(
            quick_end,
            quick_badge.get_left() + LEFT * 0.05,
            color=SKY_BLUE,
            stroke_width=2.5,
        )

        self.play(
            Create(quick_curve),
            MoveAlongPath(quick_dot, quick_curve),
            run_time=1.70,
            rate_func=smooth,
        )
        self.play(
            Create(quick_leader),
            FadeIn(quick_badge, shift=RIGHT * 0.15),
            Indicate(quick_dot, color=SKY_BLUE, scale_factor=1.3),
            run_time=0.70,
        )
        self.wait(0.30)

        # Beat 1.5: 11.90s -> 17.30s (Bubble Sort: 101,000,000x)
        def bubble_y(x):
            n = 10.0 ** x
            return math.log10(max(1.0, (n * (n - 1.0)) / 9900.0))

        x_cross = math.log10(0.5 + math.sqrt(0.25 + 9.9e8))  # ~4.4978 where y = 5.0
        bubble_in_curve = axes.plot(bubble_y, x_range=[2.0, x_cross, 0.04], color=CRIMSON, stroke_width=6.0)

        break_start = axes.c2p(x_cross, 5.0)
        break_end = axes.c2p(x_cross + 0.85, 6.70)
        bubble_out_arrow = Arrow(
            break_start,
            break_end,
            buff=0,
            stroke_width=6.5,
            max_tip_length_to_length_ratio=0.14,
            color=CRIMSON,
        )

        bubble_badge = make_pill("Bubble: 101,000,000x", FS_LABEL, CRIMSON, CRIMSON, pad_x=0.34, pad_y=0.22)
        bubble_badge.move_to([4.12, 2.25, 0])
        bubble_connector = DashedLine(
            break_end + RIGHT * 0.08,
            bubble_badge.get_left() + LEFT * 0.06,
            dash_length=0.08,
            stroke_width=2.5,
            color=CRIMSON,
        )

        self.play(Create(bubble_in_curve), run_time=1.80, rate_func=rush_into)
        self.play(
            Create(bubble_out_arrow),
            Create(bubble_connector),
            FadeIn(bubble_badge, shift=UP * 0.18),
            run_time=1.60,
            rate_func=rush_from,
        )
        self.play(Indicate(bubble_badge, color=CRIMSON, scale_factor=1.12), run_time=1.00)
        self.wait(1.00)

        act1_group = VGroup(
            title_group,
            axes,
            axes_labels,
            start_dot,
            span_line,
            span_badge,
            merge_curve,
            merge_dot,
            merge_leader,
            merge_badge,
            quick_curve,
            quick_dot,
            quick_leader,
            quick_badge,
            bubble_in_curve,
            bubble_out_arrow,
            bubble_connector,
            bubble_badge,
        )

        # =====================================================================
        # ACT 2 (17.30s -> 29.80s): 500 Billion Comparisons & Early Exit Trap
        # =====================================================================
        # Beat 2.1: 17.30s -> 23.40s
        self.play(FadeOut(act1_group), run_time=0.90)

        hero_header = Text("N = 1,000,000 Numbers", font=FONT_SANS, font_size=FS_TITLE, color=PRIMARY_INK)
        hero_header.move_to([0, 2.85, 0])

        formula_lhs = Text("Worst Case:", font=FONT_SANS, font_size=FS_LABEL, color=SECONDARY_INK)
        formula_rhs = MathTex(r"\frac{N(N - 1)}{2}", font_size=46, color=PRIMARY_INK)
        formula_group = VGroup(formula_lhs, formula_rhs).arrange(RIGHT, buff=0.28).move_to([0, 1.65, 0])

        hero_card = RoundedRectangle(
            width=10.6,
            height=1.85,
            corner_radius=0.20,
            stroke_color=CRIMSON,
            stroke_width=3.2,
            fill_color=CARD_FILL,
            fill_opacity=0.95,
        ).move_to([0, -0.15, 0])

        comp_tracker = ValueTracker(0.0)
        hero_counter = Text("0", font=FONT_MONO, font_size=FS_HERO + 6, color=CRIMSON)
        hero_counter.move_to(hero_card.get_center())
        last_comp_str = ["0"]

        def update_hero_counter(mob):
            val = int(round(comp_tracker.get_value()))
            s = f"{val:,}"
            if s != last_comp_str[0]:
                last_comp_str[0] = s
                updated = Text(s, font=FONT_MONO, font_size=FS_HERO + 6, color=CRIMSON)
                updated.move_to(hero_card.get_center())
                mob.become(updated)

        hero_counter.add_updater(update_hero_counter)

        billion_badge = make_pill(
            "~500 Billion Comparisons",
            FS_LABEL + 4,
            AMBER,
            AMBER,
            pad_x=0.45,
            pad_y=0.24,
        ).move_to([0, -1.95, 0])

        self.play(
            FadeIn(hero_header, shift=DOWN * 0.15),
            FadeIn(formula_group, shift=UP * 0.10),
            Create(hero_card),
            FadeIn(hero_counter),
            run_time=1.30,
        )
        self.play(
            comp_tracker.animate.set_value(499_999_500_000),
            run_time=2.90,
            rate_func=rush_from,
        )
        hero_counter.clear_updaters()
        self.play(
            FadeIn(billion_badge, shift=UP * 0.15),
            Indicate(hero_card, color=CRIMSON, scale_factor=1.03),
            run_time=1.00,
        )

        # Beat 2.2: 23.40s -> 29.80s (Early Exit Flag: 99.8% Passes)
        hero_top_group = VGroup(hero_header, hero_card, hero_counter)
        top_summary_pill = make_pill(
            "Bubble Sort: ~500B Operations",
            FS_LABEL,
            CRIMSON,
            CRIMSON,
            pad_x=0.42,
            pad_y=0.22,
        ).move_to([0, 2.75, 0])

        self.play(
            FadeOut(formula_group),
            FadeOut(billion_badge),
            ReplacementTransform(hero_top_group, top_summary_pill),
            run_time=1.10,
        )

        track_w = 10.4
        track_h = 0.72
        track_y = 0.25

        flag_badge = make_pill(
            "Early Exit Flag: ON",
            FS_LABEL,
            EMERALD,
            EMERALD,
            pad_x=0.34,
            pad_y=0.20,
        )
        flag_badge.move_to([-3.25, 1.28, 0])

        saved_badge = make_pill(
            "0.2% Saved",
            FS_ANNOT + 4,
            AMBER,
            AMBER,
            pad_x=0.30,
            pad_y=0.18,
        )
        saved_badge.move_to([4.05, 1.28, 0])

        track_bg = Rectangle(
            width=track_w,
            height=track_h,
            stroke_color=SECONDARY_INK,
            stroke_width=2.5,
            fill_color=GRID_MUTED,
            fill_opacity=0.85,
        ).move_to([0, track_y, 0])

        track_left = track_bg.get_left()

        pct_tracker = ValueTracker(0.0)

        def build_bar_fill():
            frac = max(0.004, min(1.0, pct_tracker.get_value() / 100.0))
            fill_rect = Rectangle(
                width=track_w * frac,
                height=track_h - 0.08,
                stroke_width=0,
                fill_color=CRIMSON,
                fill_opacity=0.92,
            )
            fill_rect.align_to(track_left, LEFT).set_y(track_y)
            return fill_rect

        bar_fill = always_redraw(build_bar_fill)

        saved_sliver = Rectangle(
            width=0.06,
            height=track_h - 0.08,
            stroke_width=0,
            fill_color=AMBER,
            fill_opacity=0.95,
        )
        saved_sliver.align_to(track_bg.get_right(), RIGHT).set_y(track_y)

        t0 = Text("0%", font=FONT_MONO, font_size=FS_ANNOT, color=SECONDARY_INK).move_to([-5.2, -0.48, 0])
        t50 = Text("50%", font=FONT_MONO, font_size=FS_ANNOT, color=SECONDARY_INK).move_to([0.0, -0.48, 0])
        t100 = Text("100% Passes", font=FONT_MONO, font_size=FS_ANNOT, color=SECONDARY_INK).move_to([4.6, -0.48, 0])
        tick_labels = VGroup(t0, t50, t100)

        pct_readout = Text("Passes Completed: 0.0%", font=FONT_MONO, font_size=FS_LABEL + 4, color=PRIMARY_INK)
        pct_readout.move_to([0, -1.65, 0])
        last_pct_str = ["0.0"]

        def update_pct_readout(mob):
            val = pct_tracker.get_value()
            s = f"{val:.1f}"
            if s != last_pct_str[0]:
                last_pct_str[0] = s
                col = CRIMSON if val >= 85.0 else PRIMARY_INK
                updated = Text(f"Passes Completed: {s}%", font=FONT_MONO, font_size=FS_LABEL + 4, color=col)
                updated.move_to([0, -1.65, 0])
                mob.become(updated)

        pct_readout.add_updater(update_pct_readout)

        self.play(
            FadeIn(flag_badge, shift=RIGHT * 0.15),
            Create(track_bg),
            FadeIn(tick_labels),
            FadeIn(pct_readout),
            run_time=1.30,
        )
        self.add(bar_fill)
        self.play(pct_tracker.animate.set_value(99.8), run_time=2.80, rate_func=rush_from)

        bar_fill.clear_updaters()
        pct_readout.clear_updaters()

        self.play(
            FadeIn(saved_sliver),
            FadeIn(saved_badge, shift=DOWN * 0.10),
            Indicate(saved_sliver, color=AMBER, scale_factor=1.45),
            run_time=1.20,
        )

        act2_group = VGroup(
            top_summary_pill,
            flag_badge,
            track_bg,
            bar_fill,
            saved_sliver,
            saved_badge,
            tick_labels,
            pct_readout,
        )

        # =====================================================================
        # ACT 3 (29.80s -> 37.50s): Wall-Clock Runtime (Python vs C vs O(N log N))
        # =====================================================================
        # Beat 3.1: 29.80s -> 33.70s
        self.play(FadeOut(act2_group), run_time=0.80)

        act3_title = Text("Runtime at N = 1,000,000", font=FONT_SANS, font_size=FS_TITLE, color=PRIMARY_INK)
        act3_title.move_to([0, 3.00, 0])

        def build_clock_face(center, radius, accent_color):
            ring = Circle(
                radius=radius,
                stroke_color=accent_color,
                stroke_width=3.5,
                fill_color=STYLE["background"],
                fill_opacity=0.9,
            ).move_to(center)
            ticks = VGroup()
            for k in range(12):
                ang = k * TAU / 12.0
                dir_vec = np.array([math.sin(ang), math.cos(ang), 0.0])
                inner = radius * (0.80 if k % 3 == 0 else 0.87)
                outer = radius * 0.96
                tick = Line(
                    center + inner * dir_vec,
                    center + outer * dir_vec,
                    stroke_width=2.8 if k % 3 == 0 else 1.6,
                    color=SECONDARY_INK,
                )
                ticks.add(tick)
            pin = Dot(center, radius=0.055, color=PRIMARY_INK)
            return VGroup(ring, ticks, pin)

        # Left Card: Pure Python (10+ Hours)
        py_center = np.array([-3.25, 0.20, 0.0])
        py_box = RoundedRectangle(
            width=5.4,
            height=4.15,
            corner_radius=0.20,
            stroke_color=CRIMSON,
            stroke_width=3.0,
            fill_color=CARD_FILL,
            fill_opacity=0.95,
        ).move_to(py_center)
        py_header = Text("Pure Python", font=FONT_SANS, font_size=FS_LABEL + 4, color=PRIMARY_INK)
        py_header.move_to([-3.25, 1.72, 0])
        py_clock_center = np.array([-3.25, 0.28, 0.0])
        py_clock_radius = 0.88
        py_clock_face = build_clock_face(py_clock_center, py_clock_radius, CRIMSON)

        py_card_shell = VGroup(py_box, py_header, py_clock_face)

        py_clock_tracker = ValueTracker(0.0)

        def build_py_hands():
            theta_m = py_clock_tracker.get_value()
            theta_h = theta_m / 12.0
            m_dir = np.array([math.sin(theta_m), math.cos(theta_m), 0.0])
            h_dir = np.array([math.sin(theta_h), math.cos(theta_h), 0.0])
            m_hand = Line(
                py_clock_center,
                py_clock_center + 0.68 * m_dir,
                stroke_width=3.5,
                color=CRIMSON,
            )
            h_hand = Line(
                py_clock_center,
                py_clock_center + 0.46 * h_dir,
                stroke_width=5.0,
                color=PRIMARY_INK,
            )
            return VGroup(h_hand, m_hand)

        py_clock_hands = always_redraw(build_py_hands)
        py_time_text = Text("10+ Hours", font=FONT_MONO, font_size=FS_TITLE + 4, color=CRIMSON)
        py_time_text.move_to([-3.25, -1.25, 0])

        self.play(
            FadeIn(act3_title, shift=DOWN * 0.15),
            FadeIn(py_card_shell, shift=UP * 0.20),
            run_time=1.00,
        )
        self.add(py_clock_hands)
        self.play(
            py_clock_tracker.animate.set_value(6.0 * TAU),
            FadeIn(py_time_text, shift=UP * 0.10),
            run_time=2.10,
            rate_func=linear,
        )
        py_clock_hands.clear_updaters()

        # Beat 3.2: 33.70s -> 37.50s (Compiled C: 25 Minutes & Merge/Quick Contrast)
        c_center = np.array([3.25, 0.20, 0.0])
        c_box = RoundedRectangle(
            width=5.4,
            height=4.15,
            corner_radius=0.20,
            stroke_color=AMBER,
            stroke_width=3.0,
            fill_color=CARD_FILL,
            fill_opacity=0.95,
        ).move_to(c_center)
        c_header = Text("Compiled C", font=FONT_SANS, font_size=FS_LABEL + 4, color=PRIMARY_INK)
        c_header.move_to([3.25, 1.72, 0])
        c_clock_center = np.array([3.25, 0.28, 0.0])
        c_clock_radius = 0.88
        c_clock_face = build_clock_face(c_clock_center, c_clock_radius, AMBER)

        c_card_shell = VGroup(c_box, c_header, c_clock_face)

        c_clock_tracker = ValueTracker(0.01)

        def build_c_sector():
            theta = max(0.01, c_clock_tracker.get_value())
            sec = Sector(
                radius=c_clock_radius - 0.06,
                start_angle=PI / 2.0,
                angle=-theta,
                fill_color=AMBER,
                fill_opacity=0.30,
                stroke_width=0,
            )
            sec.shift(c_clock_center)
            return sec

        def build_c_hands():
            theta_m = c_clock_tracker.get_value()
            theta_h = theta_m / 12.0
            m_dir = np.array([math.sin(theta_m), math.cos(theta_m), 0.0])
            h_dir = np.array([math.sin(theta_h), math.cos(theta_h), 0.0])
            m_hand = Line(
                c_clock_center,
                c_clock_center + 0.68 * m_dir,
                stroke_width=3.8,
                color=AMBER,
            )
            h_hand = Line(
                c_clock_center,
                c_clock_center + 0.46 * h_dir,
                stroke_width=5.0,
                color=PRIMARY_INK,
            )
            return VGroup(h_hand, m_hand)

        c_sector = always_redraw(build_c_sector)
        c_clock_hands = always_redraw(build_c_hands)

        c_time_text = Text("25 Min", font=FONT_MONO, font_size=FS_TITLE + 4, color=AMBER)
        c_time_text.move_to([3.25, -1.25, 0])

        fast_footer = make_pill(
            "Merge / Quick: < 0.1s",
            FS_LABEL + 2,
            EMERALD,
            EMERALD,
            pad_x=0.50,
            pad_y=0.22,
            font=FONT_MONO,
        ).move_to([0, -2.75, 0])

        self.play(FadeIn(c_card_shell, shift=UP * 0.20), run_time=0.90)
        self.add(c_sector, c_clock_hands)
        self.play(
            c_clock_tracker.animate.set_value(5.0 * PI / 6.0),
            FadeIn(c_time_text, shift=UP * 0.10),
            run_time=1.60,
            rate_func=smooth,
        )
        c_sector.clear_updaters()
        c_clock_hands.clear_updaters()

        self.play(FadeIn(fast_footer, shift=UP * 0.15), run_time=0.80)
        self.wait(0.50)
