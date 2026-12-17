import json
from pathlib import Path
from manim import *


def load_style():
    """Load visual palette from work/style_lock.json with safe fallbacks."""
    p = Path(__file__).resolve().parent.parent / "style_lock.json"
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {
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


class Scene02(Scene):
    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        # =========================================================================
        # PART 1: Bubble Sort Turtle Defect (9.0s total)
        # Voiceover anchor: "If a tiny value starts at index 999,000,
        # it forces almost 1 million full sweeps across the entire data set."
        # =========================================================================

        title1 = Text(
            "Bubble Sort: Local Vision Defect",
            font_size=32,
            color=STYLE["primary_ink"],
        ).to_edge(UP, buff=0.5)

        # Ribbon representing 1,000,000 elements array (sized cleanly inside safe margins)
        ribbon = Rectangle(
            width=8.2,
            height=0.6,
            color=STYLE["secondary_ink"],
            fill_color=STYLE["grid_muted"],
            fill_opacity=0.6,
        ).shift(UP * 0.8)

        lbl_0 = Text(
            "Index 0", font_size=22, color=STYLE["secondary_ink"]
        ).next_to(ribbon, LEFT, buff=0.2)
        lbl_max = Text(
            "Index 999,999", font_size=22, color=STYLE["secondary_ink"]
        ).next_to(ribbon, RIGHT, buff=0.2)

        # Red turtle block positioned at the far right
        turtle = Square(
            side_length=0.45,
            color=STYLE["accent_negative"],
            fill_color=STYLE["accent_negative"],
            fill_opacity=0.9,
        ).move_to(ribbon.get_right() + LEFT * 0.3)

        turtle_label = Text(
            "Turtle Block", font_size=22, color=STYLE["accent_negative"]
        ).next_to(turtle, UP, buff=0.15)

        # 0.0s - 1.2s: Fade in visual anchor
        self.play(
            FadeIn(title1),
            Create(ribbon),
            FadeIn(lbl_0),
            FadeIn(lbl_max),
            FadeIn(turtle),
            FadeIn(turtle_label),
            run_time=1.2,
        )

        sub_text = Text(
            "Tiny value stuck at index 999,999",
            font_size=24,
            color=STYLE["secondary_ink"],
        ).next_to(ribbon, DOWN, buff=0.4)

        # Dynamic counter for sweeps required
        tracker = ValueTracker(0)
        counter_num = Integer(0, font_size=38, color=STYLE["accent_negative"])
        counter_label = Text(
            "Sweeps Required: ", font_size=26, color=STYLE["primary_ink"]
        )
        counter_group = (
            VGroup(counter_label, counter_num)
            .arrange(RIGHT, buff=0.2)
            .shift(DOWN * 1.5 + LEFT * 0.4)
        )

        # Scanning sweep indicator line
        sweep_line = Line(
            ribbon.get_left() + UP * 0.4,
            ribbon.get_left() + DOWN * 0.4,
            color=STYLE["accent_negative"],
            stroke_width=3,
        )

        # 1.2s - 2.0s: Annotate defect & fade in counter BEFORE attaching updater
        self.play(
            FadeIn(sub_text),
            FadeIn(counter_group),
            Create(sweep_line),
            run_time=0.8,
        )

        # Attach updater after FadeIn so Transform starting_mobject never desyncs
        counter_num.add_updater(
            lambda m: m.set_value(int(round(tracker.get_value())))
        )

        # 2.0s - 5.5s: Animate sweep line & turtle crawling left 1 slot per sweep
        self.play(
            tracker.animate.set_value(998747),
            sweep_line.animate.move_to(ribbon.get_right()),
            turtle.animate.shift(LEFT * 1.2),
            turtle_label.animate.shift(LEFT * 1.2),
            run_time=3.5,
            rate_func=linear,
        )

        # Cleanup updaters immediately after counting finishes
        counter_num.clear_updaters()
        counter_num.set_value(998747)

        # Hero callout card
        hero_card = Text(
            "~1,000,000 Full Sweeps Required",
            font_size=32,
            color=STYLE["accent_negative"],
        ).shift(DOWN * 2.4)

        # 5.5s - 7.5s: Flash payoff scale impact
        self.play(
            FadeIn(hero_card),
            Indicate(counter_group, color=STYLE["accent_negative"]),
            run_time=2.0,
        )

        # 7.5s - 9.0s: Clean screen transition
        self.play(
            FadeOut(title1),
            FadeOut(ribbon),
            FadeOut(lbl_0),
            FadeOut(lbl_max),
            FadeOut(turtle),
            FadeOut(turtle_label),
            FadeOut(sub_text),
            FadeOut(counter_group),
            FadeOut(sweep_line),
            FadeOut(hero_card),
            run_time=1.5,
        )

        # =========================================================================
        # PART 2: Merge Sort Divide & Zipper (11.0s total)
        # Voiceover anchor: "MergeSort avoids this local vision entirely.
        # It recursively splits the list down the middle until every piece has length 1..."
        # =========================================================================

        title2 = Text(
            "Merge Sort: Divide & Zipper",
            font_size=32,
            color=STYLE["accent_positive"],
        ).to_edge(UP, buff=0.5)

        current_sub = Text(
            "Recursive Divide", font_size=24, color=STYLE["secondary_ink"]
        ).next_to(title2, DOWN, buff=0.15)

        # 8 unsorted items
        values = [3, 7, 1, 8, 2, 5, 4, 6]
        colors = [
            "#EF4444",
            "#F59E0B",
            "#10B981",
            "#38BDF8",
            "#818CF8",
            "#A855F7",
            "#EC4899",
            "#F43F5E",
        ]

        def make_block(val, col):
            sq = Square(
                side_length=0.65, color=col, fill_color=col, fill_opacity=0.8
            )
            txt = Text(str(val), font_size=22, color=STYLE["primary_ink"])
            return VGroup(sq, txt)

        # Level 0 (Initial Unsorted Row)
        blocks_l0 = (
            VGroup(*[make_block(v, c) for v, c in zip(values, colors)])
            .arrange(RIGHT, buff=0.08)
            .shift(UP * 1.4)
        )

        # 9.0s - 10.0s: Fade in Merge Sort state
        self.play(
            FadeIn(title2),
            FadeIn(current_sub),
            Create(blocks_l0),
            run_time=1.0,
        )

        # Level 1 target groups
        g1_l1 = (
            VGroup(*[make_block(v, c) for v, c in zip(values[:4], colors[:4])])
            .arrange(RIGHT, buff=0.08)
            .shift(LEFT * 2.2 + UP * 0.4)
        )
        g2_l1 = (
            VGroup(*[make_block(v, c) for v, c in zip(values[4:], colors[4:])])
            .arrange(RIGHT, buff=0.08)
            .shift(RIGHT * 2.2 + UP * 0.4)
        )

        # Swap parent wrapper in scene so no orphaned slice mobjects remain
        left_l0 = VGroup(*blocks_l0[:4])
        right_l0 = VGroup(*blocks_l0[4:])
        self.remove(blocks_l0)
        self.add(left_l0, right_l0)

        # 10.0s - 11.2s: Divide L0 into L1
        self.play(
            ReplacementTransform(left_l0, g1_l1),
            ReplacementTransform(right_l0, g2_l1),
            run_time=1.2,
        )

        # Level 2 target groups
        g1_l2 = (
            VGroup(*[make_block(v, c) for v, c in zip(values[:2], colors[:2])])
            .arrange(RIGHT, buff=0.08)
            .shift(LEFT * 3.3 + DOWN * 0.6)
        )
        g2_l2 = (
            VGroup(
                *[make_block(v, c) for v, c in zip(values[2:4], colors[2:4])]
            )
            .arrange(RIGHT, buff=0.08)
            .shift(LEFT * 1.1 + DOWN * 0.6)
        )
        g3_l2 = (
            VGroup(
                *[make_block(v, c) for v, c in zip(values[4:6], colors[4:6])]
            )
            .arrange(RIGHT, buff=0.08)
            .shift(RIGHT * 1.1 + DOWN * 0.6)
        )
        g4_l2 = (
            VGroup(*[make_block(v, c) for v, c in zip(values[6:], colors[6:])])
            .arrange(RIGHT, buff=0.08)
            .shift(RIGHT * 3.3 + DOWN * 0.6)
        )

        g1_l1_a = VGroup(*g1_l1[:2])
        g1_l1_b = VGroup(*g1_l1[2:])
        g2_l1_a = VGroup(*g2_l1[:2])
        g2_l1_b = VGroup(*g2_l1[2:])
        self.remove(g1_l1, g2_l1)
        self.add(g1_l1_a, g1_l1_b, g2_l1_a, g2_l1_b)

        # 11.2s - 12.4s: Divide L1 into L2
        self.play(
            ReplacementTransform(g1_l1_a, g1_l2),
            ReplacementTransform(g1_l1_b, g2_l2),
            ReplacementTransform(g2_l1_a, g3_l2),
            ReplacementTransform(g2_l1_b, g4_l2),
            run_time=1.2,
        )

        # Subtitle transition into Zipper Merge phase
        subtitle2_new = Text(
            "Zipper Merge (Sorted Runs)",
            font_size=24,
            color=STYLE["accent_positive"],
        ).next_to(title2, DOWN, buff=0.15)

        # 12.4s - 13.6s: Clean subtitle swap
        self.play(FadeOut(current_sub), run_time=0.6)
        self.play(FadeIn(subtitle2_new), run_time=0.6)
        current_sub = subtitle2_new

        # Zipper targets (Sorted sub-blocks)
        sorted_q1_vals, sorted_q1_cols = [1, 3, 7, 8], [
            "#10B981",
            "#EF4444",
            "#F59E0B",
            "#38BDF8",
        ]
        sorted_q2_vals, sorted_q2_cols = [2, 4, 5, 6], [
            "#818CF8",
            "#EC4899",
            "#A855F7",
            "#F43F5E",
        ]

        q1_zipper = (
            VGroup(
                *[
                    make_block(v, c)
                    for v, c in zip(sorted_q1_vals, sorted_q1_cols)
                ]
            )
            .arrange(RIGHT, buff=0.08)
            .shift(LEFT * 2.2 + UP * 0.4)
        )
        q2_zipper = (
            VGroup(
                *[
                    make_block(v, c)
                    for v, c in zip(sorted_q2_vals, sorted_q2_cols)
                ]
            )
            .arrange(RIGHT, buff=0.08)
            .shift(RIGHT * 2.2 + UP * 0.4)
        )

        # Match each block 1-to-1 by value/color ([1,3,7,8] and [2,4,5,6])
        sub_level2_left = VGroup(g2_l2[0], g1_l2[0], g1_l2[1], g2_l2[1])
        sub_level2_right = VGroup(g3_l2[0], g4_l2[0], g3_l2[1], g4_l2[1])
        self.remove(g1_l2, g2_l2, g3_l2, g4_l2)
        self.add(sub_level2_left, sub_level2_right)

        # 13.6s - 15.1s: Zipper pairs into sorted quads
        self.play(
            ReplacementTransform(sub_level2_left, q1_zipper),
            ReplacementTransform(sub_level2_right, q2_zipper),
            run_time=1.5,
        )

        # Fully sorted array
        full_sorted_vals = [1, 2, 3, 4, 5, 6, 7, 8]
        full_sorted_cols = [
            "#10B981",
            "#818CF8",
            "#EF4444",
            "#EC4899",
            "#A855F7",
            "#F43F5E",
            "#F59E0B",
            "#38BDF8",
        ]
        full_sorted_group = (
            VGroup(
                *[
                    make_block(v, c)
                    for v, c in zip(full_sorted_vals, full_sorted_cols)
                ]
            )
            .arrange(RIGHT, buff=0.08)
            .shift(UP * 1.4)
        )

        green_box = SurroundingRectangle(
            full_sorted_group,
            color=STYLE["accent_positive"],
            buff=0.12,
            stroke_width=3,
        )

        # Match each block 1-to-1 by value/color into [1,2,3,4,5,6,7,8]
        sorted_quads = VGroup(
            q1_zipper[0],
            q2_zipper[0],
            q1_zipper[1],
            q2_zipper[1],
            q2_zipper[2],
            q2_zipper[3],
            q1_zipper[2],
            q1_zipper[3],
        )
        self.remove(q1_zipper, q2_zipper)
        self.add(sorted_quads)

        # 15.1s - 16.6s: Zipper quads into final fully sorted array
        self.play(
            ReplacementTransform(sorted_quads, full_sorted_group),
            Create(green_box),
            run_time=1.5,
        )

        # 16.6s - 18.1s: Indicate sorted stability payoff
        self.play(
            Indicate(full_sorted_group, color=STYLE["accent_positive"]),
            run_time=1.5,
        )

        # 18.1s - 20.0s: Fade out Merge Sort objects
        self.play(
            FadeOut(title2),
            FadeOut(current_sub),
            FadeOut(full_sorted_group),
            FadeOut(green_box),
            run_time=1.9,
        )

        # =========================================================================
        # PART 3: QuickSort Long-Range Leaps (9.5s total)
        # Voiceover anchor: "QuickSort takes a different approach. It picks a pivot value
        # and swaps items across vast distances in single leaps."
        # =========================================================================

        title3 = Text(
            "QuickSort: Out-of-Place Leaps",
            font_size=32,
            color=STYLE["accent_primary"],
        ).to_edge(UP, buff=0.5)

        current_sub3 = Text(
            "Pivot Partitioning Threshold",
            font_size=24,
            color=STYLE["secondary_ink"],
        ).next_to(title3, DOWN, buff=0.15)

        # Heights representing array data values
        bar_heights = [2.8, 0.8, 3.2, 1.2, 2.4, 0.6, 3.5, 1.0, 2.0, 1.6]
        x_positions = np.linspace(-4.5, 4.5, 10)

        def create_bar(h, x):
            b = Rectangle(
                width=0.58,
                height=h,
                color=STYLE["accent_primary"],
                fill_color=STYLE["accent_primary"],
                fill_opacity=0.75,
            )
            b.move_to(np.array([x, -1.8 + h / 2.0, 0]))
            return b

        bars = VGroup(
            *[create_bar(h, x) for h, x in zip(bar_heights, x_positions)]
        )

        # 20.0s - 21.2s: Fade in QuickSort bar array
        self.play(
            FadeIn(title3),
            FadeIn(current_sub3),
            Create(bars),
            run_time=1.2,
        )

        # Pivot line at height threshold = 1.8 (y = 0.0)
        pivot_line = Line(
            LEFT * 4.8,
            RIGHT * 4.8,
            color=STYLE["accent_highlight"],
            stroke_width=3,
        )
        pivot_line.move_to(np.array([0, 0.0, 0]))

        pivot_lbl = Text(
            "Pivot Threshold", font_size=22, color=STYLE["accent_highlight"]
        )
        pivot_lbl.next_to(pivot_line, UP, buff=0.1).to_edge(RIGHT, buff=0.65)

        # 21.2s - 22.7s: Draw glowing pivot threshold line across screen
        self.play(
            Create(pivot_line),
            FadeIn(pivot_lbl),
            run_time=1.5,
        )

        # First long-range swap: Bar 0 (h=2.8 > pivot) <-> Bar 7 (h=1.0 < pivot)
        bar0 = bars[0]
        bar7 = bars[7]
        pos0 = bar0.get_center()
        pos7 = bar7.get_center()
        target0 = np.array([x_positions[7], -1.8 + bar_heights[0] / 2.0, 0])
        target7 = np.array([x_positions[0], -1.8 + bar_heights[7] / 2.0, 0])

        arc1 = ArcBetweenPoints(pos0, target0, angle=-PI / 2.2)
        arc2 = ArcBetweenPoints(pos7, target7, angle=-PI / 2.2)

        leap_lbl = Text(
            "Long-Range Parabolic Leaps",
            font_size=24,
            color=STYLE["accent_highlight"],
        ).next_to(title3, DOWN, buff=0.15)

        # 22.7s - 23.5s: Swap label & highlight pair 1
        self.play(FadeOut(current_sub3), run_time=0.4)
        self.play(
            FadeIn(leap_lbl),
            bar0.animate.set_color(STYLE["accent_negative"]),
            bar7.animate.set_color(STYLE["accent_positive"]),
            run_time=0.4,
        )
        current_sub3 = leap_lbl

        # 23.5s - 25.7s: Execute wide curved swap 1 across array
        self.play(
            MoveAlongPath(bar0, arc1),
            MoveAlongPath(bar7, arc2),
            run_time=2.2,
            rate_func=smooth,
        )

        # Second long-range swap: Bar 2 (h=3.2 > pivot) <-> Bar 5 (h=0.6 < pivot)
        bar2 = bars[2]
        bar5 = bars[5]
        pos2 = bar2.get_center()
        pos5 = bar5.get_center()
        target2 = np.array([x_positions[5], -1.8 + bar_heights[2] / 2.0, 0])
        target5 = np.array([x_positions[2], -1.8 + bar_heights[5] / 2.0, 0])

        arc3 = ArcBetweenPoints(pos2, target2, angle=-PI / 2.5)
        arc4 = ArcBetweenPoints(pos5, target5, angle=-PI / 2.5)

        # 25.7s - 27.2s: Highlight pair 2 then execute inner long-range leap 2
        self.play(
            bar2.animate.set_color(STYLE["accent_negative"]),
            bar5.animate.set_color(STYLE["accent_positive"]),
            run_time=0.5,
        )
        self.play(
            MoveAlongPath(bar2, arc3),
            MoveAlongPath(bar5, arc4),
            run_time=1.0,
            rate_func=smooth,
        )

        # Final resolution label
        final_sub = Text(
            "Partition Complete in Single Bounds",
            font_size=24,
            color=STYLE["accent_primary"],
        ).next_to(title3, DOWN, buff=0.15)

        # 27.2s - 29.5s: Hold final resolution state (Target total duration = 29.5s)
        self.play(
            FadeOut(current_sub3),
            bars.animate.set_color(STYLE["accent_primary"]),
            run_time=0.5,
        )
        self.play(
            FadeIn(final_sub),
            Indicate(pivot_line, color=STYLE["accent_highlight"]),
            run_time=1.8,
        )
