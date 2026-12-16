import json
from pathlib import Path
from manim import *


def load_style(path=None):
    """Load style lock configuration with fallback defaults."""
    p = (
        Path(path)
        if path
        else Path(__file__).resolve().parent.parent / "style_lock.json"
    )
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
            "title": 42,
            "label": 28,
            "annotation": 20,
            "hero_number": 58,
        },
    }


class Scene04(MovingCameraScene):
    """
    Scene 04: The 140 Monitor Zoom & Information Lower Bound
    Window: 102.50s -> 141.00s | Target Duration: 38.50s
    """

    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        # =====================================================================
        # BEAT 1: Establish Single 1080p Monitor Setup (0.00s - 4.00s = 4.00s)
        # =====================================================================
        title = Text(
            "SCALE: 500 BILLION OPERATIONS",
            font_size=34,
            color=STYLE["primary_ink"],
            weight=BOLD,
        )
        title.to_edge(UP, buff=0.5)

        subtitle = Text(
            "Visualizing Comparison Workload as Pixels",
            font_size=22,
            color=STYLE["secondary_ink"],
        )
        subtitle.next_to(title, DOWN, buff=0.15)

        # Vector Model of 1080p Monitor
        bezel = RoundedRectangle(
            width=5.8,
            height=3.3,
            corner_radius=0.14,
            color=STYLE["secondary_ink"],
            stroke_width=2.5,
        )
        screen = Rectangle(
            width=5.5,
            height=3.0,
            color=STYLE["grid_muted"],
            fill_color="#0F172A",
            fill_opacity=0.6,
            stroke_width=1,
        )
        stand_stem = Line(
            DOWN * 1.65,
            DOWN * 2.1,
            color=STYLE["secondary_ink"],
            stroke_width=3,
        )
        stand_base = RoundedRectangle(
            width=1.6,
            height=0.1,
            corner_radius=0.04,
            color=STYLE["secondary_ink"],
            fill_color=STYLE["secondary_ink"],
            fill_opacity=0.8,
        ).move_to(DOWN * 2.1)
        monitor_group = VGroup(
            bezel, screen, stand_stem, stand_base
        ).move_to(DOWN * 0.25)

        mon_spec = Text(
            "Single 1080p Display  (1920 x 1080 Pixels)",
            font_size=20,
            color=STYLE["secondary_ink"],
        ).next_to(monitor_group, DOWN, buff=0.2)

        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            FadeIn(subtitle, shift=DOWN * 0.2),
            Create(monitor_group),
            FadeIn(mon_spec),
            run_time=1.8,
        )
        self.wait(2.2)

        # =====================================================================
        # BEAT 2: MergeSort & QuickSort Micro-Bars (4.00s - 11.00s = 7.00s)
        # =====================================================================
        # Inset inspection card placed within the monitor
        inset_card = RoundedRectangle(
            width=4.8,
            height=2.3,
            corner_radius=0.12,
            color=STYLE["grid_muted"],
            fill_color="#090E17",
            fill_opacity=0.92,
            stroke_width=1.5,
        ).move_to(screen.get_center())

        inset_header = Text(
            "Scale: 1 Pixel = 1.87M Comparisons",
            font_size=20,
            color=STYLE["accent_highlight"],
            weight=BOLD,
        ).move_to(inset_card.get_top() + DOWN * 0.3)

        # MergeSort bar (10 pixels equivalent representation)
        merge_label = Text(
            "MergeSort: 10 px  (18.7M)",
            font_size=20,
            color=STYLE["accent_positive"],
        )
        merge_bar = Rectangle(
            width=0.45,
            height=0.22,
            color=STYLE["accent_positive"],
            fill_color=STYLE["accent_positive"],
            fill_opacity=0.9,
            stroke_width=0,
        )
        merge_row = (
            VGroup(merge_bar, merge_label)
            .arrange(RIGHT, buff=0.25)
            .move_to(inset_card.get_center() + UP * 0.15)
        )
        merge_row.align_to(inset_card.get_left() + RIGHT * 0.35, LEFT)

        # QuickSort bar (13 pixels equivalent representation)
        quick_label = Text(
            "QuickSort: 13 px  (24.8M)",
            font_size=20,
            color=STYLE["accent_primary"],
        )
        quick_bar = Rectangle(
            width=0.58,
            height=0.22,
            color=STYLE["accent_primary"],
            fill_color=STYLE["accent_primary"],
            fill_opacity=0.9,
            stroke_width=0,
        )
        quick_row = (
            VGroup(quick_bar, quick_label)
            .arrange(RIGHT, buff=0.25)
            .next_to(merge_row, DOWN, buff=0.25)
        )
        quick_row.align_to(merge_row, LEFT)

        self.play(
            FadeIn(inset_card),
            FadeIn(inset_header),
            run_time=1.0,
        )
        self.play(
            Create(merge_bar),
            FadeIn(merge_label),
            Create(quick_bar),
            FadeIn(quick_label),
            run_time=1.8,
        )
        self.wait(4.2)

        # =====================================================================
        # BEAT 3: BubbleSort 267,000px & 140 Monitors Zoom (11.00s - 20.00s = 9.00s)
        # =====================================================================
        self.camera.frame.save_state()

        # Clean inset elements before wide zoom
        self.play(
            FadeOut(inset_card),
            FadeOut(inset_header),
            FadeOut(merge_row),
            FadeOut(quick_row),
            FadeOut(subtitle),
            run_time=0.8,
        )

        # Build panoramic strip of monitors to the right
        monitor_strip = VGroup()
        for idx in range(11):
            m_rect = RoundedRectangle(
                width=1.9,
                height=1.07,
                corner_radius=0.06,
                color="#334155",
                fill_color="#0F172A",
                fill_opacity=0.8,
                stroke_width=1.5,
            )
            # Sample labels: Monitor #1, #2, #3, ..., #140
            if idx == 0:
                tag = Text("Monitor 1", font_size=14, color=STYLE["secondary_ink"])
            elif idx == 10:
                tag = Text("Monitor 140", font_size=14, color=STYLE["accent_negative"])
            elif idx == 5:
                tag = Text("...", font_size=20, color=STYLE["secondary_ink"])
            else:
                tag = Text(f"#{idx * 14}", font_size=12, color=STYLE["secondary_ink"])
            tag.move_to(m_rect.get_center())
            m_unit = VGroup(m_rect, tag).move_to([idx * 2.2 - 2.0, 0, 0])
            monitor_strip.add(m_unit)

        # Red laser line representing 267,000 pixels
        bubble_beam = Line(
            start=[-3.2, -0.9, 0],
            end=[21.8, -0.9, 0],
            stroke_width=6,
            color=STYLE["accent_negative"],
        )

        wide_title = Text(
            "BUBBLE SORT: 267,000 PIXELS",
            font_size=46,
            color=STYLE["accent_negative"],
            weight=BOLD,
        ).move_to([9.5, 3.2, 0])

        wide_badge = Text(
            "Spanning ~140 HD Displays Edge-to-Edge",
            font_size=30,
            color=STYLE["primary_ink"],
        ).next_to(wide_title, DOWN, buff=0.35)

        wide_stats = Text(
            "Merge: 10 px  |  Quick: 13 px  |  Bubble: 267,000 px",
            font_size=26,
            color=STYLE["secondary_ink"],
        ).move_to([9.5, -2.5, 0])

        # Animate panoramic zoom-out and beam extension
        self.play(
            FadeOut(monitor_group),
            FadeOut(mon_spec),
            FadeOut(title),
            FadeIn(monitor_strip),
            Create(bubble_beam),
            FadeIn(wide_title),
            FadeIn(wide_badge),
            FadeIn(wide_stats),
            self.camera.frame.animate.move_to([9.5, 0.4, 0]).set(width=30.0),
            run_time=4.2,
            rate_func=smooth,
        )
        self.wait(4.0)

        # =====================================================================
        # BEAT 4: Fast Restore & Wall-Clock Benchmark (20.00s - 26.00s = 6.00s)
        # =====================================================================
        # Restore camera to origin while clearing wide panorama
        self.play(
            Restore(self.camera.frame),
            FadeOut(monitor_strip),
            FadeOut(bubble_beam),
            FadeOut(wide_title),
            FadeOut(wide_badge),
            FadeOut(wide_stats),
            run_time=2.0,
            rate_func=smooth,
        )

        # Runtime payoff card
        bench_box = RoundedRectangle(
            width=9.2,
            height=3.6,
            corner_radius=0.16,
            color=STYLE["grid_muted"],
            fill_color="#0D111A",
            fill_opacity=0.9,
            stroke_width=1.5,
        ).move_to(DOWN * 0.1)

        bench_header = Text(
            "1,000,000 INTEGERS RUNTIME",
            font_size=28,
            color=STYLE["primary_ink"],
            weight=BOLD,
        ).move_to(bench_box.get_top() + DOWN * 0.4)

        # Fast Lane (Merge & Quick)
        fast_badge = RoundedRectangle(
            width=8.0,
            height=0.9,
            corner_radius=0.1,
            color=STYLE["accent_positive"],
            fill_color="#064E3B",
            fill_opacity=0.3,
            stroke_width=1.2,
        ).move_to(bench_box.get_center() + UP * 0.3)
        fast_name = Text(
            "QuickSort / MergeSort",
            font_size=22,
            color=STYLE["primary_ink"],
        ).move_to(fast_badge.get_left() + RIGHT * 1.8)
        fast_val = Text(
            "< 0.10 SECONDS",
            font_size=24,
            color=STYLE["accent_positive"],
            weight=BOLD,
        ).move_to(fast_badge.get_right() + LEFT * 1.8)
        fast_row = VGroup(fast_badge, fast_name, fast_val)

        # Slow Lane (Bubble Sort)
        slow_badge = RoundedRectangle(
            width=8.0,
            height=0.9,
            corner_radius=0.1,
            color=STYLE["accent_negative"],
            fill_color="#450A0A",
            fill_opacity=0.3,
            stroke_width=1.2,
        ).move_to(bench_box.get_center() + DOWN * 0.75)
        slow_name = Text(
            "Bubble Sort",
            font_size=22,
            color=STYLE["primary_ink"],
        ).move_to(slow_badge.get_left() + RIGHT * 1.2)
        slow_val = Text(
            "25+ Min (C) / 10+ Hrs (Py)",
            font_size=22,
            color=STYLE["accent_negative"],
            weight=BOLD,
        ).move_to(slow_badge.get_right() + LEFT * 2.1)
        slow_row = VGroup(slow_badge, slow_name, slow_val)

        benchmark_group = VGroup(
            bench_box, bench_header, fast_row, slow_row
        )

        self.play(
            FadeIn(benchmark_group, shift=UP * 0.2),
            run_time=1.5,
        )
        self.wait(2.5)

        # =====================================================================
        # BEAT 5: Information Theory Floor (26.00s - 38.50s = 12.50s)
        # =====================================================================
        self.play(
            FadeOut(benchmark_group, shift=DOWN * 0.2),
            run_time=1.0,
        )

        # Plot twist header
        twist_title = Text(
            "THE CENTRAL PLOT TWIST",
            font_size=32,
            color=STYLE["accent_highlight"],
            weight=BOLD,
        )
        twist_title.to_edge(UP, buff=0.5)

        twist_sub = Text(
            "Information Theory: Comparison Lower Bound",
            font_size=20,
            color=STYLE["secondary_ink"],
        ).next_to(twist_title, DOWN, buff=0.15)

        self.play(
            FadeIn(twist_title, shift=DOWN * 0.15),
            FadeIn(twist_sub, shift=DOWN * 0.15),
            run_time=1.0,
        )

        # Binary Decision Tree Visual (Left Side)
        root = Dot(point=[-3.6, 1.1, 0], radius=0.14, color=STYLE["accent_highlight"])
        node_l1a = Dot(point=[-4.6, 0.3, 0], radius=0.11, color=STYLE["accent_primary"])
        node_l1b = Dot(point=[-2.6, 0.3, 0], radius=0.11, color=STYLE["accent_primary"])

        node_l2a = Dot(point=[-5.1, -0.4, 0], radius=0.08, color=STYLE["secondary_ink"])
        node_l2b = Dot(point=[-4.1, -0.4, 0], radius=0.08, color=STYLE["secondary_ink"])
        node_l2c = Dot(point=[-3.1, -0.4, 0], radius=0.08, color=STYLE["secondary_ink"])
        node_l2d = Dot(point=[-2.1, -0.4, 0], radius=0.08, color=STYLE["secondary_ink"])

        edge_1a = Line(root.get_center(), node_l1a.get_center(), stroke_width=2, color=STYLE["secondary_ink"])
        edge_1b = Line(root.get_center(), node_l1b.get_center(), stroke_width=2, color=STYLE["secondary_ink"])
        edge_2a = Line(node_l1a.get_center(), node_l2a.get_center(), stroke_width=1.5, color=STYLE["secondary_ink"])
        edge_2b = Line(node_l1a.get_center(), node_l2b.get_center(), stroke_width=1.5, color=STYLE["secondary_ink"])
        edge_2c = Line(node_l1b.get_center(), node_l2c.get_center(), stroke_width=1.5, color=STYLE["secondary_ink"])
        edge_2d = Line(node_l1b.get_center(), node_l2d.get_center(), stroke_width=1.5, color=STYLE["secondary_ink"])

        tree_nodes = VGroup(
            edge_1a, edge_1b, edge_2a, edge_2b, edge_2c, edge_2d,
            root, node_l1a, node_l1b, node_l2a, node_l2b, node_l2c, node_l2d,
        )

        perm_label = MathTex(
            r"N! = 10^{5{,}565{,}709}\text{ Orderings}",
            font_size=22,
            color=STYLE["primary_ink"],
        ).move_to([-3.6, -0.9, 0])

        tree_group = VGroup(tree_nodes, perm_label)

        # Mathematical Formula Panel (Right Side)
        eq_bound = MathTex(
            r"\text{Height } h \ge \lceil \log_2(N!) \rceil",
            font_size=28,
            color=STYLE["primary_ink"],
        ).move_to([2.8, 0.9, 0])

        eq_stirling = MathTex(
            r"\log_2(10^6!) \approx N \log_2 N - 1.44 N",
            font_size=23,
            color=STYLE["secondary_ink"],
        ).next_to(eq_bound, DOWN, buff=0.3)

        eq_result = MathTex(
            r"h_{\min} = \mathbf{18{,}488{,}885}\text{ Comparisons}",
            font_size=27,
            color=STYLE["accent_highlight"],
        ).next_to(eq_stirling, DOWN, buff=0.35)

        math_group = VGroup(eq_bound, eq_stirling, eq_result)

        self.play(
            Create(tree_group),
            Write(math_group),
            run_time=2.5,
        )

        # Baseline: Theoretical Floor Line across bottom
        floor_baseline = Line(
            start=[-5.5, -2.1, 0],
            end=[5.5, -2.1, 0],
            stroke_width=3,
            color=STYLE["accent_highlight"],
        )

        floor_tag = Text(
            "THEORETICAL FLOOR: 18.49 MILLION COMPARISONS",
            font_size=22,
            color=STYLE["accent_highlight"],
            weight=BOLD,
        ).next_to(floor_baseline, UP, buff=0.15)

        floor_note = Text(
            "Absolute mathematical limit for any comparison sort",
            font_size=18,
            color=STYLE["secondary_ink"],
        ).next_to(floor_baseline, DOWN, buff=0.15)

        self.play(
            Create(floor_baseline),
            FadeIn(floor_tag),
            FadeIn(floor_note),
            run_time=2.0,
        )

        # Hold payoff state with highlight pulse
        self.play(
            Indicate(floor_baseline, color=STYLE["accent_highlight"], scale_factor=1.03),
            run_time=1.5,
        )
        self.wait(4.5)

        # Total Scene Timing Audit:
        # Beat 1: 1.8 + 2.2 = 4.00s
        # Beat 2: 1.0 + 1.8 + 4.2 = 7.00s
        # Beat 3: 0.8 + 4.2 + 4.0 = 9.00s
        # Beat 4: 2.0 + 1.5 + 2.5 = 6.00s
        # Beat 5: 1.0 + 1.0 + 2.5 + 2.0 + 1.5 + 4.5 = 12.50s
        # Sum = 4.00 + 7.00 + 9.00 + 6.00 + 12.50 = 38.50s (Matches target_duration exactly)
