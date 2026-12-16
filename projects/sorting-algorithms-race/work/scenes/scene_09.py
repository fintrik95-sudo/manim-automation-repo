import json
from pathlib import Path
from manim import *


def load_style():
    """Load locked visual palette with safe fallback defaults."""
    p = Path("work/style_lock.json")
    if not p.exists():
        p = Path(__file__).resolve().parent.parent / "style_lock.json"
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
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
        "sizes": {
            "title": 40,
            "label": 26,
            "annotation": 20,
            "hero_number": 52,
        },
    }


class Scene09(Scene):
    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        # ---------------------------------------------------------
        # ACT 1: Opening & Partially Sorted Ribbon (0.00s -> 9.80s)
        # ---------------------------------------------------------
        # Header block
        title_main = Text(
            "TIMSORT ARCHITECTURE",
            font="sans-serif",
            font_size=32,
            weight=BOLD,
            color=STYLE["primary_ink"],
        )
        title_sub = Text(
            "Python & Java",
            font="sans-serif",
            font_size=20,
            weight=BOLD,
            color=STYLE["accent_highlight"],
        )
        title_group = VGroup(title_main, title_sub).arrange(DOWN, buff=0.15)
        title_group.to_edge(UP, buff=0.55)

        # Baseline and 16 bars representing 3 natural ascending runs
        y_base = -1.2
        baseline = Line(
            LEFT * 5.2,
            RIGHT * 5.2,
            color=STYLE["grid_muted"],
            stroke_width=2,
        ).shift(DOWN * 1.2)

        heights = [
            0.45, 0.75, 1.10, 1.45, 1.80,  # Run 1 (5 items)
            0.55, 0.90, 1.25, 1.95, 2.30,  # Run 2 (5 items)
            0.35, 0.65, 1.00, 1.40, 2.05, 2.45,  # Run 3 (6 items)
        ]
        n_bars = len(heights)
        w_bar = 0.44
        spacing = 0.62
        x_start = - (n_bars - 1) * spacing / 2

        bars = VGroup()
        for i, h in enumerate(heights):
            x_pos = x_start + i * spacing
            bar = Rectangle(
                width=w_bar,
                height=h,
                fill_color=STYLE["accent_primary"],
                fill_opacity=0.72,
                stroke_color=STYLE["primary_ink"],
                stroke_width=1.5,
            )
            bar.move_to([x_pos, y_base + h / 2, 0])
            bars.add(bar)

        data_label = Text(
            "Partially Sorted Input",
            font="sans-serif",
            font_size=20,
            color=STYLE["secondary_ink"],
        ).next_to(baseline, DOWN, buff=0.35)

        # 0.00 -> 1.50s (1.50s)
        self.play(FadeIn(title_group, shift=DOWN * 0.2), run_time=1.50)

        # 1.50 -> 4.00s (2.50s)
        self.play(
            Create(baseline),
            LaggedStart(
                *[FadeIn(b, shift=UP * 0.3) for b in bars],
                lag_ratio=0.04,
            ),
            run_time=2.50,
        )

        # 4.00 -> 5.00s (1.00s)
        self.play(Write(data_label), run_time=1.00)

        # 5.00 -> 7.50s (2.50s)
        self.play(
            Indicate(bars[0:5], color=STYLE["accent_positive"], scale_factor=1.03),
            Indicate(bars[5:10], color=STYLE["accent_positive"], scale_factor=1.03),
            Indicate(bars[10:16], color=STYLE["accent_positive"], scale_factor=1.03),
            run_time=2.50,
        )

        # 7.50 -> 9.80s (2.30s)
        self.wait(2.30)

        # ---------------------------------------------------------
        # ACT 2: Run Detection, Merge & Complexity (9.80s -> 29.80s)
        # ---------------------------------------------------------
        scan_line = Line(
            [x_start - 0.45, y_base - 0.15, 0],
            [x_start - 0.45, y_base + 2.75, 0],
            color=STYLE["accent_highlight"],
            stroke_width=3.5,
        )

        def make_run_badge(text, center_x, center_y):
            box = RoundedRectangle(
                corner_radius=0.12,
                width=2.4,
                height=0.52,
                fill_color=STYLE["background"],
                fill_opacity=0.9,
                stroke_color=STYLE["accent_positive"],
                stroke_width=1.5,
            )
            lbl = Text(
                text,
                font="sans-serif",
                font_size=18,
                weight=BOLD,
                color=STYLE["accent_positive"],
            )
            lbl.move_to(box.get_center())
            return VGroup(box, lbl).move_to([center_x, center_y, 0])

        x_r1 = (bars[0].get_x() + bars[4].get_x()) / 2
        x_r2 = (bars[5].get_x() + bars[9].get_x()) / 2
        x_r3 = (bars[10].get_x() + bars[15].get_x()) / 2

        run1_badge = make_run_badge("Natural Run 1", x_r1, y_base + 2.15)
        run2_badge = make_run_badge("Natural Run 2", x_r2, y_base + 2.60)
        run3_badge = make_run_badge("Natural Run 3", x_r3, y_base + 2.75)

        # 9.80 -> 10.60s (0.80s)
        self.play(Create(scan_line), run_time=0.80)

        # 10.60 -> 12.00s (1.40s)
        self.play(
            scan_line.animate.move_to([bars[4].get_right()[0] + 0.1, y_base + 1.3, 0]),
            FadeIn(run1_badge, shift=UP * 0.1),
            bars[0:5].animate.set_color(STYLE["accent_positive"]),
            run_time=1.40,
        )

        # 12.00 -> 13.40s (1.40s)
        self.play(
            scan_line.animate.move_to([bars[9].get_right()[0] + 0.1, y_base + 1.3, 0]),
            FadeIn(run2_badge, shift=UP * 0.1),
            bars[5:10].animate.set_color(STYLE["accent_positive"]),
            run_time=1.40,
        )

        # 13.40 -> 14.80s (1.40s)
        self.play(
            scan_line.animate.move_to([bars[15].get_right()[0] + 0.1, y_base + 1.3, 0]),
            FadeIn(run3_badge, shift=UP * 0.1),
            bars[10:16].animate.set_color(STYLE["accent_positive"]),
            run_time=1.40,
        )

        # 14.80 -> 15.20s (0.40s)
        self.play(FadeOut(scan_line), run_time=0.40)

        # Small block insertion sort pill
        insert_box = RoundedRectangle(
            corner_radius=0.15,
            width=4.8,
            height=0.62,
            fill_color="#0F172A",
            fill_opacity=0.92,
            stroke_color=STYLE["accent_highlight"],
            stroke_width=1.8,
        )
        insert_lbl = Text(
            "Small Blocks: InsertionSort",
            font="sans-serif",
            font_size=20,
            weight=BOLD,
            color=STYLE["accent_highlight"],
        )
        insert_lbl.move_to(insert_box.get_center())
        insert_badge = VGroup(insert_box, insert_lbl).move_to([0, 1.85, 0])

        # 15.20 -> 16.40s (1.20s)
        self.play(FadeIn(insert_badge, shift=UP * 0.15), run_time=1.20)

        # 16.40 -> 17.80s (1.40s)
        self.play(
            Indicate(insert_badge, color=STYLE["accent_highlight"], scale_factor=1.04),
            run_time=1.40,
        )

        # 17.80 -> 18.80s (1.00s)
        self.wait(1.00)

        # Compute monotonic zipper merge targets
        sorted_indices = sorted(range(n_bars), key=lambda idx: heights[idx])
        target_positions = {}
        for rank, orig_idx in enumerate(sorted_indices):
            tgt_x = x_start + rank * spacing
            tgt_y = y_base + heights[orig_idx] / 2
            target_positions[orig_idx] = np.array([tgt_x, tgt_y, 0])

        merge_label = Text(
            "Zipper Merge",
            font="sans-serif",
            font_size=22,
            weight=BOLD,
            color=STYLE["accent_positive"],
        ).next_to(baseline, DOWN, buff=0.35)

        # 18.80 -> 22.30s (3.50s)
        self.play(
            FadeOut(run1_badge),
            FadeOut(run2_badge),
            FadeOut(run3_badge),
            FadeOut(insert_badge),
            FadeOut(data_label),
            LaggedStart(
                *[
                    bars[i].animate.move_to(target_positions[i]).set_color(
                        STYLE["accent_positive"]
                    )
                    for i in range(n_bars)
                ],
                lag_ratio=0.03,
            ),
            run_time=3.50,
        )

        # 22.30 -> 23.30s (1.00s)
        self.play(FadeIn(merge_label, shift=DOWN * 0.1), run_time=1.00)

        # 23.30 -> 24.30s (1.00s)
        self.wait(1.00)

        # Performance metric cards (Adaptive O(N) & Stability)
        def make_metric_card(top_txt, bot_txt, color):
            box = RoundedRectangle(
                corner_radius=0.15,
                width=3.7,
                height=1.0,
                fill_color="#0F172A",
                fill_opacity=0.92,
                stroke_color=color,
                stroke_width=1.6,
            )
            t_top = Text(top_txt, font="sans-serif", font_size=16, color=STYLE["secondary_ink"])
            t_bot = Text(bot_txt, font="sans-serif", font_size=22, weight=BOLD, color=color)
            txts = VGroup(t_top, t_bot).arrange(DOWN, buff=0.1)
            txts.move_to(box.get_center())
            return VGroup(box, txts)

        card_linear = make_metric_card("Linear Time", "O(N) Adaptive", STYLE["accent_positive"])
        card_stable = make_metric_card("Guaranteed Stability", "Order Preserved", STYLE["accent_primary"])
        perf_card_group = VGroup(card_linear, card_stable).arrange(RIGHT, buff=0.55)
        perf_card_group.move_to([0, 1.85, 0])

        # 24.30 -> 25.80s (1.50s)
        self.play(FadeIn(perf_card_group, shift=UP * 0.2), run_time=1.50)

        # 25.80 -> 27.60s (1.80s)
        self.play(
            Circumscribe(perf_card_group, color=STYLE["accent_highlight"], buff=0.1),
            run_time=1.80,
        )

        # 27.60 -> 29.80s (2.20s)
        self.wait(2.20)

        # ---------------------------------------------------------
        # ACT 3: Silicon Synthesis & Finale Triad (29.80s -> 46.60s)
        # ---------------------------------------------------------
        # 29.80 -> 31.00s (1.20s)
        self.play(
            FadeOut(bars),
            FadeOut(baseline),
            FadeOut(merge_label),
            FadeOut(perf_card_group),
            FadeOut(title_group),
            run_time=1.20,
        )

        # Finale Title
        finale_title = Text(
            "THE SILICON SYNTHESIS",
            font="sans-serif",
            font_size=32,
            weight=BOLD,
            color=STYLE["primary_ink"],
        ).move_to([0, 3.3, 0])

        finale_sub = Text(
            "1,000,000 Elements",
            font="sans-serif",
            font_size=19,
            weight=BOLD,
            color=STYLE["accent_highlight"],
        ).move_to([0, 2.85, 0])

        # 31.00 -> 32.80s (1.80s)
        self.play(
            FadeIn(finale_title, shift=DOWN * 0.15),
            FadeIn(finale_sub),
            run_time=1.80,
        )

        # Three pillar cards
        def make_pillar_card(head_txt, sub_txt, math_str, color, width=3.8, height=1.05):
            box = RoundedRectangle(
                corner_radius=0.15,
                width=width,
                height=height,
                fill_color="#0F172A",
                fill_opacity=0.92,
                stroke_color=color,
                stroke_width=1.8,
            )
            t_head = Text(head_txt, font="sans-serif", font_size=18, weight=BOLD, color=color)
            t_sub = Text(sub_txt, font="sans-serif", font_size=15, color=STYLE["primary_ink"])
            t_math = MathTex(math_str, font_size=20, color=STYLE["secondary_ink"])
            content = VGroup(t_head, t_sub, t_math).arrange(DOWN, buff=0.08)
            content.move_to(box.get_center())
            return VGroup(box, content)

        pillar_math = make_pillar_card(
            "Mathematical Bounds",
            "Theoretical Limit",
            r"\approx 18.49\text{M Ops}",
            STYLE["accent_primary"],
        ).move_to([0, 1.6, 0])

        pillar_algo = make_pillar_card(
            "Algorithm Design",
            "Adaptive Hybrids",
            r"\text{Introsort \& Timsort}",
            STYLE["accent_positive"],
        ).move_to([-3.8, -0.9, 0])

        pillar_hw = make_pillar_card(
            "Physical Hardware",
            "L1/L2 Cache Locality",
            r"\text{RAM Writes Dominant}",
            STYLE["accent_highlight"],
        ).move_to([3.8, -0.9, 0])

        # Connecting triangle lines
        l_top_left = Line(
            pillar_math.get_bottom() + LEFT * 0.4,
            pillar_algo.get_top() + RIGHT * 0.3,
            color=STYLE["grid_muted"],
            stroke_width=2.5,
        )
        l_top_right = Line(
            pillar_math.get_bottom() + RIGHT * 0.4,
            pillar_hw.get_top() + LEFT * 0.3,
            color=STYLE["grid_muted"],
            stroke_width=2.5,
        )
        l_bottom = Line(
            pillar_algo.get_right(),
            pillar_hw.get_left(),
            color=STYLE["grid_muted"],
            stroke_width=2.5,
        )
        tri_lines = VGroup(l_top_left, l_top_right, l_bottom)

        # Center core badge
        center_box = RoundedRectangle(
            corner_radius=0.18,
            width=3.2,
            height=0.9,
            fill_color="#0A0D14",
            fill_opacity=0.96,
            stroke_color=STYLE["accent_highlight"],
            stroke_width=2.0,
        )
        c_title = Text(
            "The True Winner",
            font="sans-serif",
            font_size=15,
            weight=BOLD,
            color=STYLE["accent_highlight"],
        )
        c_sub = Text(
            "Hardware Synergy",
            font="sans-serif",
            font_size=19,
            weight=BOLD,
            color=STYLE["primary_ink"],
        )
        c_content = VGroup(c_title, c_sub).arrange(DOWN, buff=0.08)
        c_content.move_to(center_box.get_center())
        center_core = VGroup(center_box, c_content).move_to([0, -0.1, 0])

        # 32.80 -> 35.30s (2.50s)
        self.play(
            LaggedStart(
                FadeIn(pillar_math, shift=DOWN * 0.2),
                FadeIn(pillar_algo, shift=RIGHT * 0.2),
                FadeIn(pillar_hw, shift=LEFT * 0.2),
                lag_ratio=0.18,
            ),
            Create(tri_lines),
            run_time=2.50,
        )

        # 35.30 -> 36.80s (1.50s)
        self.play(FadeIn(center_core, scale=0.88), run_time=1.50)

        # Bottom algorithm summary pills
        def make_compact_pill(title_str, sub_str, color):
            box = RoundedRectangle(
                corner_radius=0.12,
                width=3.7,
                height=0.55,
                fill_color="#0F172A",
                fill_opacity=0.88,
                stroke_color=color,
                stroke_width=1.4,
            )
            t1 = Text(title_str, font="sans-serif", font_size=15, weight=BOLD, color=color)
            t2 = Text(sub_str, font="sans-serif", font_size=14, color=STYLE["primary_ink"])
            cnt = VGroup(t1, t2).arrange(RIGHT, buff=0.18)
            cnt.move_to(box.get_center())
            return VGroup(box, cnt)

        pill_qs = make_compact_pill("QuickSort:", "Fastest In-Place", STYLE["accent_primary"])
        pill_ms = make_compact_pill("MergeSort:", "Guaranteed Safety", STYLE["accent_positive"])
        pill_ts = make_compact_pill("TimSort:", "Adaptive Standard", STYLE["accent_highlight"])
        matrix_group = VGroup(pill_qs, pill_ms, pill_ts).arrange(RIGHT, buff=0.25)
        matrix_group.move_to([0, -1.95, 0])

        # 36.80 -> 38.80s (2.00s)
        self.play(FadeIn(matrix_group, shift=UP * 0.15), run_time=2.00)

        # 38.80 -> 40.80s (2.00s)
        self.play(
            Indicate(pillar_hw, color=STYLE["accent_highlight"], scale_factor=1.04),
            Indicate(center_core, color=STYLE["accent_primary"], scale_factor=1.05),
            run_time=2.00,
        )

        # Golden takeaway motto banner
        banner_box = RoundedRectangle(
            corner_radius=0.14,
            width=10.6,
            height=0.68,
            fill_color="#0F172A",
            fill_opacity=0.94,
            stroke_color=STYLE["accent_highlight"],
            stroke_width=1.6,
        )
        banner_txt = Text(
            "Data Movement Dominates",
            font="sans-serif",
            font_size=23,
            weight=BOLD,
            color=STYLE["accent_highlight"],
        )
        banner_txt.move_to(banner_box.get_center())
        takeaway_banner = VGroup(banner_box, banner_txt).move_to([0, -2.9, 0])

        # 40.80 -> 42.60s (1.80s)
        self.play(FadeIn(takeaway_banner, shift=UP * 0.15), run_time=1.80)

        # 42.60 -> 44.20s (1.60s)
        self.play(
            Circumscribe(takeaway_banner, color=STYLE["accent_highlight"], buff=0.1),
            run_time=1.60,
        )

        # 44.20 -> 46.60s (2.40s)
        # Total scene duration: 9.80 + 20.00 + 16.80 = 46.60s
        self.wait(2.40)
