import json
from pathlib import Path
from manim import *


def load_style(path=None):
    p = Path(path) if path else Path(__file__).resolve().parent.parent / "style_lock.json"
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
        "sizes": {"title": 42, "label": 28, "annotation": 20, "hero_number": 58},
    }


STYLE = load_style()


class Scene08(Scene):
    """
    Scene 08: QuickSort's Achilles' Heel & C++ Introsort
    Exact duration: 38.00 seconds.
    Covers naive pivot tree collapse, 1M recursion stack overflow,
    and C++ std::sort (Introsort) dynamic switch to HeapSort.
    """

    def construct(self):
        self.camera.background_color = STYLE["background"]

        # =====================================================================
        # PART 1: THE ADVERSARIAL FAILURE & STACK OVERFLOW (0.00s -> 15.00s)
        # =====================================================================

        # 1. Title entrance (0.00 - 1.20s | 1.2s)
        title1 = Text(
            "QuickSort's Achilles' Heel",
            font_size=36,
            color=STYLE["primary_ink"],
        ).to_edge(UP, buff=0.42)
        subtitle1 = Text(
            "Naive Pivot on Already-Sorted Array",
            font_size=24,
            color=STYLE["secondary_ink"],
        ).next_to(title1, DOWN, buff=0.12)

        self.play(
            FadeIn(title1, shift=DOWN * 0.2),
            FadeIn(subtitle1),
            run_time=1.2,
        )

        # 2. Build sorted array with pivot highlight (1.20 - 3.00s | 1.8s)
        array_vals = [1, 2, 3, 4, 5, 6, 7]
        boxes = []
        for i, val in enumerate(array_vals):
            box = RoundedRectangle(
                width=0.8,
                height=0.8,
                corner_radius=0.1,
                fill_color="#141A26",
                fill_opacity=0.9,
                stroke_color=STYLE["accent_highlight"] if i == 0 else STYLE["grid_muted"],
                stroke_width=2.5 if i == 0 else 1.5,
            )
            lbl = Text(str(val), font_size=26, color=STYLE["primary_ink"])
            lbl.move_to(box.get_center())
            box_group = VGroup(box, lbl)
            boxes.append(box_group)

        array_group = VGroup(*boxes).arrange(RIGHT, buff=0.14).move_to(UP * 1.35)

        pivot_tag = Text(
            "Pivot = A[0] (Smallest)",
            font_size=22,
            color=STYLE["accent_highlight"],
        ).next_to(boxes[0], UP, buff=0.22)

        self.play(
            FadeIn(array_group, shift=UP * 0.1),
            FadeIn(pivot_tag, shift=DOWN * 0.1),
            run_time=1.8,
        )

        # 3. Audio hold (3.00 - 3.50s | 0.5s)
        self.wait(0.5)

        # 4. Partition collapse annotation (3.50 - 4.50s | 1.0s)
        split_left = Text("Left Subarray: 0 Items", font_size=22, color=STYLE["secondary_ink"])
        split_right = Text("Right Subarray: N - 1 Items", font_size=22, color=STYLE["accent_negative"])
        split_info = VGroup(split_left, split_right).arrange(RIGHT, buff=0.6).next_to(array_group, DOWN, buff=0.3)

        self.play(FadeIn(split_info, shift=UP * 0.1), run_time=1.0)

        # 5. Transition to Balanced vs Degenerate Comparison (4.50 - 6.00s | 1.5s)
        # Left container: Balanced Tree
        box_left = RoundedRectangle(
            width=5.5,
            height=3.4,
            corner_radius=0.15,
            fill_color="#0F141E",
            fill_opacity=0.75,
            stroke_color=STYLE["accent_primary"],
            stroke_width=1.5,
        ).move_to(LEFT * 3.1 + DOWN * 0.75)

        title_left = Text("Balanced Tree", font_size=24, color=STYLE["accent_primary"]).move_to(
            box_left.get_top() + DOWN * 0.35
        )

        # Mini binary tree graphic
        r_c = Circle(radius=0.14, color=STYLE["accent_primary"], fill_opacity=0.8).move_to(box_left.get_center() + UP * 0.5)
        l1_a = Circle(radius=0.12, color=STYLE["accent_primary"], fill_opacity=0.8).move_to(box_left.get_center() + LEFT * 1.0 + UP * 0.05)
        l1_b = Circle(radius=0.12, color=STYLE["accent_primary"], fill_opacity=0.8).move_to(box_left.get_center() + RIGHT * 1.0 + UP * 0.05)
        e1 = Line(r_c.get_bottom(), l1_a.get_top(), stroke_width=1.5, color=STYLE["secondary_ink"])
        e2 = Line(r_c.get_bottom(), l1_b.get_top(), stroke_width=1.5, color=STYLE["secondary_ink"])

        l2_1 = Circle(radius=0.1, color=STYLE["accent_primary"], fill_opacity=0.6).move_to(l1_a.get_center() + LEFT * 0.55 + DOWN * 0.45)
        l2_2 = Circle(radius=0.1, color=STYLE["accent_primary"], fill_opacity=0.6).move_to(l1_a.get_center() + RIGHT * 0.55 + DOWN * 0.45)
        l2_3 = Circle(radius=0.1, color=STYLE["accent_primary"], fill_opacity=0.6).move_to(l1_b.get_center() + LEFT * 0.55 + DOWN * 0.45)
        l2_4 = Circle(radius=0.1, color=STYLE["accent_primary"], fill_opacity=0.6).move_to(l1_b.get_center() + RIGHT * 0.55 + DOWN * 0.45)

        e3 = Line(l1_a.get_bottom(), l2_1.get_top(), stroke_width=1.2, color=STYLE["secondary_ink"])
        e4 = Line(l1_a.get_bottom(), l2_2.get_top(), stroke_width=1.2, color=STYLE["secondary_ink"])
        e5 = Line(l1_b.get_bottom(), l2_3.get_top(), stroke_width=1.2, color=STYLE["secondary_ink"])
        e6 = Line(l1_b.get_bottom(), l2_4.get_top(), stroke_width=1.2, color=STYLE["secondary_ink"])

        tree_mobs = VGroup(r_c, l1_a, l1_b, e1, e2, l2_1, l2_2, l2_3, l2_4, e3, e4, e5, e6)
        stat_left = Text("Depth = 20 Levels", font_size=22, color=STYLE["primary_ink"]).next_to(
            box_left.get_bottom(), UP, buff=0.25
        )
        bal_group = VGroup(box_left, title_left, tree_mobs, stat_left)

        # Right container: Degenerate Spine
        box_right = RoundedRectangle(
            width=5.5,
            height=3.4,
            corner_radius=0.15,
            fill_color="#180F14",
            fill_opacity=0.8,
            stroke_color=STYLE["accent_negative"],
            stroke_width=1.5,
        ).move_to(RIGHT * 3.1 + DOWN * 0.75)

        title_right = Text("Degenerate Collapse", font_size=24, color=STYLE["accent_negative"]).move_to(
            box_right.get_top() + DOWN * 0.35
        )

        s1 = Circle(radius=0.13, color=STYLE["accent_negative"], fill_opacity=0.9).move_to(box_right.get_center() + LEFT * 1.5 + UP * 0.6)
        s2 = Circle(radius=0.13, color=STYLE["accent_negative"], fill_opacity=0.9).move_to(box_right.get_center() + LEFT * 0.9 + UP * 0.15)
        s3 = Circle(radius=0.13, color=STYLE["accent_negative"], fill_opacity=0.9).move_to(box_right.get_center() + LEFT * 0.3 + DOWN * 0.3)
        se1 = Line(s1.get_bottom(), s2.get_top(), stroke_width=2, color=STYLE["accent_negative"])
        se2 = Line(s2.get_bottom(), s3.get_top(), stroke_width=2, color=STYLE["accent_negative"])
        se_arrow = Arrow(
            s3.get_center(),
            s3.get_center() + RIGHT * 0.8 + DOWN * 0.65,
            color=STYLE["accent_negative"],
            buff=0.08,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.3,
        )
        spine_mobs = VGroup(s1, s2, s3, se1, se2, se_arrow)

        # Odometer trackers on right
        depth_tracker = ValueTracker(20)
        depth_label = Text("Recursion Depth:", font_size=22, color=STYLE["secondary_ink"]).move_to(
            box_right.get_center() + RIGHT * 1.0 + UP * 0.45
        )
        depth_number = DecimalNumber(
            20,
            num_decimal_places=0,
            font_size=28,
            color=STYLE["accent_negative"],
            group_with_commas=True,
        ).next_to(depth_label, DOWN, buff=0.12)
        depth_number.add_updater(lambda m: m.set_value(depth_tracker.get_value()))

        comps_label = Text("500 Billion Comparisons", font_size=22, color=STYLE["accent_negative"]).next_to(
            box_right.get_bottom(), UP, buff=0.25
        )

        degen_group = VGroup(box_right, title_right, spine_mobs, depth_label, depth_number, comps_label)
        tree_comp_group = VGroup(bal_group, degen_group)

        self.play(
            FadeOut(array_group),
            FadeOut(pivot_tag),
            FadeOut(split_info),
            FadeIn(tree_comp_group),
            run_time=1.5,
        )

        # 6. Audio hold (6.00 - 6.50s | 0.5s)
        self.wait(0.5)

        # 7. Stack depth skyrockets to 1,000,000 frames (6.50 - 9.50s | 3.0s)
        self.play(
            depth_tracker.animate.set_value(1000000),
            run_time=3.0,
            rate_func=linear,
        )
        depth_number.clear_updaters()

        # 8. Audio hold (9.50 - 10.00s | 0.5s)
        self.wait(0.5)

        # 9. Stack Overflow Crash Banner appears (10.00 - 11.00s | 1.0s)
        crash_box = RoundedRectangle(
            width=5.2,
            height=1.9,
            corner_radius=0.15,
            fill_color="#24070A",
            fill_opacity=0.96,
            stroke_color=STYLE["accent_negative"],
            stroke_width=2.5,
        ).move_to(box_right.get_center())

        crash_text_main = Text(
            "STACK OVERFLOW",
            font_size=28,
            color=STYLE["accent_negative"],
            weight=BOLD,
        ).move_to(crash_box.get_center() + UP * 0.25)
        crash_text_sub = Text(
            "1,000,000 Call Frames Crash",
            font_size=22,
            color=STYLE["primary_ink"],
        ).next_to(crash_text_main, DOWN, buff=0.15)
        crash_banner = VGroup(crash_box, crash_text_main, crash_text_sub)

        self.play(FadeIn(crash_banner, scale=1.05), run_time=1.0)

        # 10. Alarm Flash & pulse (11.00 - 12.20s | 1.2s)
        self.play(
            crash_box.animate.set_stroke(color=RED, width=3.5),
            Flash(crash_box.get_center(), color=RED, line_length=0.35, num_lines=12),
            run_time=1.2,
        )

        # 11. Hold on crash state (12.20 - 14.00s | 1.8s)
        self.wait(1.8)

        # 12. Fade out failure state completely (14.00 - 15.00s | 1.0s)
        self.play(
            FadeOut(tree_comp_group),
            FadeOut(crash_banner),
            FadeOut(title1),
            FadeOut(subtitle1),
            run_time=1.0,
        )

        # =====================================================================
        # PART 2: C++ INTROSORT ARCHITECTURE & SAFETY (15.00s -> 38.00s)
        # =====================================================================

        # 13. Introduce Introsort header (15.00 - 16.20s | 1.2s)
        intro_title = Text(
            "C++ std::sort: Introsort",
            font_size=36,
            color=STYLE["accent_primary"],
        ).to_edge(UP, buff=0.45)
        intro_sub = Text(
            "Hybrid Architecture: Speed with Guaranteed Safety",
            font_size=24,
            color=STYLE["secondary_ink"],
        ).next_to(intro_title, DOWN, buff=0.12)

        self.play(
            FadeIn(intro_title, shift=DOWN * 0.2),
            FadeIn(intro_sub),
            run_time=1.2,
        )

        # 14. Audio hold (16.20 - 17.00s | 0.8s)
        self.wait(0.8)

        # 15. Draw Phase 1 & 2 blocks: QuickSort & Monitor (17.00 - 19.00s | 2.0s)
        b1_rect = RoundedRectangle(
            width=2.9,
            height=2.2,
            corner_radius=0.15,
            fill_color="#0F172A",
            fill_opacity=0.85,
            stroke_color=STYLE["accent_primary"],
            stroke_width=2.0,
        ).move_to(LEFT * 4.4 + UP * 0.95)

        b1_title = Text("1. QuickSort", font_size=24, color=STYLE["accent_primary"], weight=BOLD).move_to(
            b1_rect.get_top() + DOWN * 0.40
        )
        b1_line1 = Text("Raw Speed Default", font_size=22, color=STYLE["primary_ink"]).next_to(
            b1_title, DOWN, buff=0.15
        )
        b1_line2 = Text("In-Place Partitions", font_size=20, color=STYLE["secondary_ink"]).next_to(
            b1_line1, DOWN, buff=0.12
        )
        box_quick = VGroup(b1_rect, b1_title, b1_line1, b1_line2)

        # Block 2: Recursion Watchdog (Center)
        b2_rect = RoundedRectangle(
            width=2.9,
            height=2.2,
            corner_radius=0.15,
            fill_color="#1E1710",
            fill_opacity=0.85,
            stroke_color=STYLE["accent_highlight"],
            stroke_width=2.0,
        ).move_to(UP * 0.95)

        b2_title = Text("2. Depth Monitor", font_size=24, color=STYLE["accent_highlight"], weight=BOLD).move_to(
            b2_rect.get_top() + DOWN * 0.40
        )
        b2_line1 = Text("Tracks Recursion", font_size=22, color=STYLE["primary_ink"]).next_to(
            b2_title, DOWN, buff=0.15
        )

        # Gauge track & fill bar inside Depth Monitor
        gauge_track = Rectangle(
            width=1.8,
            height=0.22,
            fill_color="#121824",
            fill_opacity=1.0,
            stroke_color=STYLE["grid_muted"],
            stroke_width=1.0,
        ).next_to(b2_line1, DOWN, buff=0.18)

        gauge_bar = Rectangle(
            width=0.02,
            height=0.18,
            fill_color=STYLE["accent_highlight"],
            fill_opacity=1.0,
            stroke_width=0,
        ).align_to(gauge_track, LEFT).shift(RIGHT * 0.02)

        gauge_tracker = ValueTracker(0)
        gauge_num = DecimalNumber(
            0,
            num_decimal_places=0,
            font_size=20,
            color=STYLE["accent_highlight"],
        ).next_to(gauge_track, RIGHT, buff=0.10)
        gauge_num.add_updater(lambda m: m.set_value(gauge_tracker.get_value()))

        box_monitor = VGroup(b2_rect, b2_title, b2_line1, gauge_track, gauge_bar, gauge_num)

        # Connecting Arrow 1
        arrow1 = Arrow(
            b1_rect.get_right(),
            b2_rect.get_left(),
            buff=0.10,
            color=STYLE["secondary_ink"],
            stroke_width=2.5,
        )

        self.play(
            FadeIn(box_quick),
            FadeIn(box_monitor),
            Create(arrow1),
            run_time=2.0,
        )

        # 16. Audio hold (19.00 - 19.50s | 0.5s)
        self.wait(0.5)

        # 17. Threshold rule card appears (19.50 - 21.00s | 1.5s)
        threshold_card = MathTex(
            r"\text{Recursion Depth Limit } = 2 \lfloor \log_2 N \rfloor \approx 40",
            font_size=32,
            color=STYLE["primary_ink"],
        ).move_to(DOWN * 0.65)

        self.play(
            FadeIn(threshold_card, shift=UP * 0.15),
            run_time=1.5,
        )

        # 18. Audio hold (21.00 - 22.00s | 1.0s)
        self.wait(1.0)

        # 19. Adversarial detection simulation: Gauge hits threshold (22.00 - 24.00s | 2.0s)
        target_bar = Rectangle(
            width=1.76,
            height=0.18,
            fill_color=STYLE["accent_highlight"],
            fill_opacity=1.0,
            stroke_width=0,
        ).align_to(gauge_track, LEFT).shift(RIGHT * 0.02)

        self.play(
            gauge_tracker.animate.set_value(40),
            Transform(gauge_bar, target_bar),
            run_time=2.0,
        )
        gauge_num.clear_updaters()

        # 20. Trigger switch arrow & Reveal HeapSort Engine (24.00 - 25.50s | 1.5s)
        # Block 3: HeapSort Engine (Right)
        b3_rect = RoundedRectangle(
            width=2.9,
            height=2.2,
            corner_radius=0.15,
            fill_color="#0A1C16",
            fill_opacity=0.85,
            stroke_color=STYLE["accent_positive"],
            stroke_width=2.0,
        ).move_to(RIGHT * 4.4 + UP * 0.95)

        b3_title = Text("3. HeapSort", font_size=24, color=STYLE["accent_positive"], weight=BOLD).move_to(
            b3_rect.get_top() + DOWN * 0.40
        )
        b3_line1 = Text("Safety Net Active", font_size=22, color=STYLE["primary_ink"]).next_to(
            b3_title, DOWN, buff=0.15
        )
        b3_line2 = Text("O(N log N) Worst-Case", font_size=22, color=STYLE["accent_positive"], weight=BOLD).next_to(
            b3_line1, DOWN, buff=0.12
        )
        if b3_line2.width > 2.55:
            b3_line2.scale_to_fit_width(2.55)
        box_heap = VGroup(b3_rect, b3_title, b3_line1, b3_line2)

        # Trigger Arrow centered between b2 and b3; label placed cleanly below
        arrow_trigger = Arrow(
            b2_rect.get_right(),
            b3_rect.get_left(),
            buff=0.12,
            color=STYLE["accent_highlight"],
            stroke_width=3.5,
        )
        # FIX: Move down to y ~ -1.05 (from 0.95) to clear threshold_card
        trigger_tag = Text(
            "Depth ≥ 40",
            font_size=26,
            color=STYLE["accent_highlight"],
            weight=BOLD,
        ).move_to(arrow_trigger.get_center() + DOWN * 2.0)

        self.play(
            Create(arrow_trigger),
            FadeIn(trigger_tag, shift=DOWN * 0.1),
            FadeIn(box_heap, shift=RIGHT * 0.2),
            run_time=1.5,
        )

        # 21. Audio hold (25.50 - 26.50s | 1.0s)
        self.wait(1.0)

        # 22. Worst-case Safety Shield Payoff (26.50 - 28.30s | 1.8s)
        shield_box = RoundedRectangle(
            width=9.6,
            height=1.35,
            corner_radius=0.15,
            fill_color="#0A2218",
            fill_opacity=0.92,
            stroke_color=STYLE["accent_positive"],
            stroke_width=2.2,
        ).move_to(DOWN * 2.0)

        shield_main = Text(
            "Guaranteed O(N log N) Worst-Case",
            font_size=26,
            color=STYLE["accent_positive"],
            weight=BOLD,
        ).move_to(shield_box.get_center() + UP * 0.22)
        shield_sub = Text(
            "Zero Stack Overflows  |  Immune to Adversarial Input",
            font_size=22,
            color=STYLE["primary_ink"],
        ).next_to(shield_main, DOWN, buff=0.12)
        shield_badge = VGroup(shield_box, shield_main, shield_sub)

        self.play(
            FadeIn(shield_badge, scale=0.94),
            run_time=1.8,
        )

        # 23. Audio hold (28.30 - 29.50s | 1.2s)
        self.wait(1.2)

        # 24. Insertion sort base case annotation (29.50 - 31.00s | 1.5s)
        insertion_note = Text(
            "Subarrays ≤ 16 switch to Insertion Sort for cache locality",
            font_size=22,
            color="#E2E8F0",
        ).next_to(shield_box, DOWN, buff=0.18)

        self.play(
            FadeIn(insertion_note, shift=UP * 0.1),
            run_time=1.5,
        )

        # 25. Audio hold (31.00 - 32.00s | 1.0s)
        self.wait(1.0)

        # 26. Emerald pulse on the Safety Shield (32.00 - 34.00s | 2.0s)
        self.play(
            Indicate(
                shield_badge,
                color=STYLE["accent_positive"],
                scale_factor=1.025,
            ),
            run_time=2.0,
        )

        # 27. Audio hold (34.00 - 35.00s | 1.0s)
        self.wait(1.0)

        # 28. Circumscribe full Introsort pipeline (35.00 - 37.00s | 2.0s)
        flowchart_nodes = VGroup(box_quick, box_monitor, box_heap)
        self.play(
            Circumscribe(
                flowchart_nodes,
                color=STYLE["accent_highlight"],
                time_width=0.8,
                stroke_width=2.5,
            ),
            run_time=2.0,
        )

        # 29. Final hold to lock exact duration (37.00 - 38.00s | 1.0s)
        self.wait(1.0)
