import colorsys
import json
import math
import random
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


def make_checkmark(color, height=0.24):
    mark = VMobject(color=color, stroke_width=4.0)
    mark.set_points_as_corners(
        [
            np.array([-0.55, -0.05, 0.0]),
            np.array([-0.15, -0.45, 0.0]),
            np.array([0.60, 0.45, 0.0]),
        ]
    )
    mark.scale_to_fit_height(height)
    return mark


def make_pill(text_str, font_size, text_color, border_color, fill_color="#111827", pad_x=0.35, pad_y=0.18, font=None):
    kwargs = {"font_size": font_size, "color": text_color}
    if font:
        kwargs["font"] = font
    txt = Text(text_str, **kwargs)
    box = RoundedRectangle(
        width=txt.width + pad_x * 2,
        height=txt.height + pad_y * 2,
        corner_radius=0.14,
        fill_color=fill_color,
        fill_opacity=0.95,
        stroke_color=border_color,
        stroke_width=2.0,
    )
    txt.move_to(box.get_center())
    return VGroup(box, txt)


def make_u_bracket(width, height, color):
    half_w = width / 2.0
    half_h = height / 2.0
    return RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.12,
        fill_color=color,
        fill_opacity=0.08,
        stroke_color=color,
        stroke_width=3.2,
    )


class Scene01(Scene):
    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        BG_CARD = "#111827"
        INK_PRIMARY = STYLE.get("primary_ink", "#F8FAFC")
        INK_SECONDARY = STYLE.get("secondary_ink", "#94A3B8")
        GRID_MUTED = STYLE.get("grid_muted", "#1E293B")
        COLOR_BUBBLE = STYLE.get("accent_negative", "#EF4444")
        COLOR_MERGE = STYLE.get("accent_positive", "#10B981")
        COLOR_QUICK = STYLE.get("accent_primary", "#38BDF8")
        COLOR_GOLD = STYLE.get("accent_highlight", "#F59E0B")
        COLOR_RABBIT = "#A855F7"
        FONT_MONO = STYLE.get("font_mono", "monospace")

        sizes = STYLE.get("sizes", {})
        TITLE_SIZE = max(sizes.get("title", 42), 42)
        LABEL_SIZE = max(sizes.get("label", 28), 30)
        ANNO_SIZE = max(sizes.get("annotation", 20), 22)
        HERO_SIZE = max(sizes.get("hero_number", 58), 58)

        TARGET_DURATION = 35.50
        elapsed = 0.0

        def play_timed(*anims, run_time=1.0, rate_func=smooth, **kwargs):
            nonlocal elapsed
            self.play(*anims, run_time=run_time, rate_func=rate_func, **kwargs)
            elapsed += run_time

        def wait_timed(duration):
            nonlocal elapsed
            if duration > 0:
                self.wait(duration)
                elapsed += duration

        # =========================================================================
        # BEAT 1 (0.00s -> 4.50s): Three Micro Lanes (N = 32 Elements)
        # =========================================================================
        title_micro = Text("N = 32 Elements", font_size=TITLE_SIZE, color=INK_PRIMARY, weight=BOLD)
        title_micro.move_to(np.array([0.0, 3.12, 0.0]))

        lane_specs = [
            ("Bubble Sort", COLOR_BUBBLE, 1.65),
            ("Merge Sort", COLOR_MERGE, -0.15),
            ("QuickSort", COLOR_QUICK, -1.95),
        ]

        rng = random.Random(42)
        shuffled_order = list(range(32))
        rng.shuffle(shuffled_order)

        x_start = -1.75
        dx_micro = 0.232
        x_slots_micro = [x_start + i * dx_micro for i in range(32)]

        lane_cards = VGroup()
        lane_headers = VGroup()
        lane_timers = []
        lane_checks = []
        lane_bars = []  # list of lists of (bar, target_rank)

        for name, accent_col, lane_y in lane_specs:
            card = RoundedRectangle(
                width=11.8,
                height=1.45,
                corner_radius=0.14,
                fill_color=BG_CARD,
                fill_opacity=0.92,
                stroke_color=GRID_MUTED,
                stroke_width=2.0,
            ).move_to(np.array([0.0, lane_y, 0.0]))

            dot = Dot(radius=0.09, color=accent_col).move_to(np.array([-5.45, lane_y + 0.28, 0.0]))
            lbl = Text(name, font_size=LABEL_SIZE, color=INK_PRIMARY, weight=BOLD)
            lbl.next_to(dot, RIGHT, buff=0.18)

            timer = Text("0.000s", font_size=24, color=INK_SECONDARY, font=FONT_MONO)
            timer.move_to(np.array([-4.72, lane_y - 0.30, 0.0]))

            chk = make_checkmark(COLOR_MERGE, height=0.26)
            chk.next_to(timer, RIGHT, buff=0.25)

            lane_cards.add(card)
            lane_headers.add(VGroup(dot, lbl, timer))
            lane_timers.append(timer)
            lane_checks.append(chk)

            bottom_y = lane_y - 0.58
            bars_in_lane = []
            for slot_idx, val in enumerate(shuffled_order):
                frac = val / 31.0
                bar_h = 0.24 + frac * 0.92
                r, g, b = colorsys.hsv_to_rgb(frac * 0.78, 0.85, 0.96)
                bar_col = rgb_to_color((r, g, b))
                bar = Rectangle(
                    width=0.16,
                    height=bar_h,
                    fill_color=bar_col,
                    fill_opacity=1.0,
                    stroke_width=0.0,
                )
                bar.move_to(np.array([x_slots_micro[slot_idx], bottom_y + bar_h / 2.0, 0.0]))
                bars_in_lane.append((bar, val, bottom_y))
            lane_bars.append(bars_in_lane)

        play_timed(
            FadeIn(title_micro, shift=DOWN * 0.15),
            FadeIn(lane_cards),
            FadeIn(lane_headers),
            run_time=1.00,
        )

        bar_lag_groups = [
            LaggedStart(
                *[FadeIn(bar, shift=UP * 0.12) for bar, _, _ in bars_in_lane],
                lag_ratio=0.025,
            )
            for bars_in_lane in lane_bars
        ]
        play_timed(
            AnimationGroup(*bar_lag_groups),
            run_time=1.60,
        )

        play_timed(Indicate(title_micro, color=COLOR_GOLD, scale_factor=1.06), run_time=0.80)
        wait_timed(1.10)  # elapsed = 4.50s

        # =========================================================================
        # BEAT 2 (4.50s -> 9.00s): Instantaneous Completion at N = 32
        # =========================================================================
        fast_badge = make_pill(
            "Fast Parallel Sort",
            font_size=24,
            text_color=COLOR_MERGE,
            border_color=COLOR_MERGE,
            fill_color="#0D1F1A",
            pad_x=0.25,
            pad_y=0.12,
        ).move_to(np.array([4.35, 3.12, 0.0]))

        play_timed(FadeIn(fast_badge, shift=LEFT * 0.15), run_time=0.60)  # elapsed = 5.10s

        # Sort each lane rapidly synced to "BubbleSort, mergeSort, quickSort"
        lane_sort_runtimes = [(0.70, 0.15), (0.60, 0.15), (0.70, 0.15)]
        for lane_idx, (snap_rt, done_rt) in enumerate(lane_sort_runtimes):
            bars_in_lane = lane_bars[lane_idx]
            move_anims = [
                bar.animate.move_to(np.array([x_slots_micro[val], bottom_y + bar.height / 2.0, 0.0]))
                for bar, val, bottom_y in bars_in_lane
            ]
            play_timed(
                LaggedStart(*move_anims, lag_ratio=0.02),
                run_time=snap_rt,
                rate_func=smooth,
            )
            new_timer = Text("0.001s", font_size=24, color=COLOR_MERGE, font=FONT_MONO, weight=BOLD)
            new_timer.move_to(lane_timers[lane_idx].get_center())
            play_timed(
                ReplacementTransform(lane_timers[lane_idx], new_timer),
                FadeIn(lane_checks[lane_idx], scale=1.2),
                run_time=done_rt,
            )
            lane_timers[lane_idx] = new_timer

        # Pulse all three completed rainbows ("blink, and you miss them")
        all_sorted_groups = [VGroup(*[b for b, _, _ in bars_in_lane]) for bars_in_lane in lane_bars]
        play_timed(
            *[Indicate(grp, color=INK_PRIMARY, scale_factor=1.02) for grp in all_sorted_groups],
            run_time=0.80,
        )
        wait_timed(0.65)  # elapsed = 9.00s

        # =========================================================================
        # BEAT 3 (9.00s -> 16.40s): Scale Jump to 1,000,000 & The Rift
        # =========================================================================
        micro_all = VGroup(
            title_micro,
            fast_badge,
            lane_cards,
            lane_headers,
            *lane_timers,
            *lane_checks,
            *all_sorted_groups,
        )
        play_timed(FadeOut(micro_all, scale=0.96), run_time=0.60)  # elapsed = 9.60s

        scale_label = Text("Array Scale", font_size=LABEL_SIZE, color=INK_SECONDARY)
        scale_label.move_to(np.array([0.0, 1.15, 0.0]))

        scale_sub = Text("Scale Jump: 1,000,000", font_size=26, color=INK_SECONDARY)
        scale_sub.move_to(np.array([0.0, -0.95, 0.0]))

        counter_mob = Text("N = 32", font_size=HERO_SIZE, color=COLOR_GOLD, font=FONT_MONO, weight=BOLD)
        counter_mob.move_to(np.array([0.0, 0.15, 0.0]))

        play_timed(
            FadeIn(scale_label, shift=DOWN * 0.15),
            FadeIn(counter_mob, scale=0.9),
            FadeIn(scale_sub, shift=UP * 0.15),
            run_time=0.50,
        )  # elapsed = 10.10s

        scale_tracker = ValueTracker(math.log10(32.0))
        last_shown = [32]

        def update_scale_counter(mob):
            raw = 10.0 ** scale_tracker.get_value()
            val = int(round(raw))
            if val > 960000:
                val = 1000000
            if val != last_shown[0]:
                last_shown[0] = val
                updated = Text(
                    f"N = {val:,}",
                    font_size=HERO_SIZE,
                    color=COLOR_GOLD,
                    font=FONT_MONO,
                    weight=BOLD,
                ).move_to(mob.get_center())
                mob.become(updated)

        counter_mob.add_updater(update_scale_counter)
        play_timed(scale_tracker.animate.set_value(6.0), run_time=1.40, rate_func=rush_into)
        counter_mob.clear_updaters()
        final_counter = Text(
            "N = 1,000,000",
            font_size=HERO_SIZE,
            color=COLOR_GOLD,
            font=FONT_MONO,
            weight=BOLD,
        ).move_to(counter_mob.get_center())
        counter_mob.become(final_counter)  # elapsed = 11.50s

        # Build the glowing Rift crack
        rift_pts = [
            np.array([0.0, 2.05, 0.0]),
            np.array([-0.14, 1.30, 0.0]),
            np.array([0.16, 0.55, 0.0]),
            np.array([-0.18, -0.25, 0.0]),
            np.array([0.14, -1.05, 0.0]),
            np.array([-0.12, -1.95, 0.0]),
            np.array([0.04, -2.85, 0.0]),
        ]
        rift_glow = VMobject(color=COLOR_GOLD, stroke_width=12.0, stroke_opacity=0.28)
        rift_glow.set_points_as_corners(rift_pts)
        rift_core = VMobject(color=INK_PRIMARY, stroke_width=3.2, stroke_opacity=0.95)
        rift_core.set_points_as_corners(rift_pts)
        rift_group = VGroup(rift_glow, rift_core)

        play_timed(
            counter_mob.animate.scale(0.82).move_to(np.array([0.0, 2.90, 0.0])),
            FadeOut(scale_label),
            FadeOut(scale_sub),
            Create(rift_glow),
            Create(rift_core),
            run_time=1.00,
        )  # elapsed = 12.50s

        # Left Card: Mathematical Theory
        left_card = RoundedRectangle(
            width=5.2,
            height=4.35,
            corner_radius=0.16,
            fill_color=BG_CARD,
            fill_opacity=0.95,
            stroke_color=COLOR_QUICK,
            stroke_width=2.5,
        ).move_to(np.array([-3.35, -0.35, 0.0]))

        left_title = Text("Mathematical Theory", font_size=LABEL_SIZE, color=COLOR_QUICK, weight=BOLD)
        left_title.move_to(np.array([-3.35, 1.28, 0.0]))

        math_formula = MathTex(r"O(N \log N)", font_size=44, color=INK_PRIMARY)
        math_formula.move_to(np.array([-3.35, 0.42, 0.0]))

        # Mini binary tree icon inside left card
        root_node = Dot(np.array([-3.35, -0.25, 0.0]), radius=0.09, color=COLOR_QUICK)
        mid_nodes = [
            Dot(np.array([-4.15, -0.82, 0.0]), radius=0.08, color=COLOR_QUICK),
            Dot(np.array([-2.55, -0.82, 0.0]), radius=0.08, color=COLOR_QUICK),
        ]
        leaf_nodes = [
            Dot(np.array([-4.60, -1.42, 0.0]), radius=0.07, color=COLOR_MERGE),
            Dot(np.array([-3.70, -1.42, 0.0]), radius=0.07, color=COLOR_MERGE),
            Dot(np.array([-3.00, -1.42, 0.0]), radius=0.07, color=COLOR_MERGE),
            Dot(np.array([-2.10, -1.42, 0.0]), radius=0.07, color=COLOR_MERGE),
        ]
        tree_edges = VGroup(
            Line(root_node.get_center(), mid_nodes[0].get_center(), color=INK_SECONDARY, stroke_width=2.0),
            Line(root_node.get_center(), mid_nodes[1].get_center(), color=INK_SECONDARY, stroke_width=2.0),
            Line(mid_nodes[0].get_center(), leaf_nodes[0].get_center(), color=INK_SECONDARY, stroke_width=2.0),
            Line(mid_nodes[0].get_center(), leaf_nodes[1].get_center(), color=INK_SECONDARY, stroke_width=2.0),
            Line(mid_nodes[1].get_center(), leaf_nodes[2].get_center(), color=INK_SECONDARY, stroke_width=2.0),
            Line(mid_nodes[1].get_center(), leaf_nodes[3].get_center(), color=INK_SECONDARY, stroke_width=2.0),
        )
        mini_tree = VGroup(tree_edges, root_node, *mid_nodes, *leaf_nodes)

        left_footer = Text("Abstract Operations", font_size=ANNO_SIZE, color=INK_SECONDARY)
        left_footer.move_to(np.array([-3.35, -2.08, 0.0]))
        left_panel = VGroup(left_card, left_title, math_formula, mini_tree, left_footer)

        play_timed(
            FadeIn(left_card, shift=RIGHT * 0.2),
            FadeIn(left_title),
            Write(math_formula),
            FadeIn(mini_tree),
            FadeIn(left_footer),
            run_time=1.95,
        )  # elapsed = 14.45s

        # Right Card: Physical Silicon
        right_card = RoundedRectangle(
            width=5.2,
            height=4.35,
            corner_radius=0.16,
            fill_color=BG_CARD,
            fill_opacity=0.95,
            stroke_color=COLOR_GOLD,
            stroke_width=2.5,
        ).move_to(np.array([3.35, -0.35, 0.0]))

        right_title = Text("Physical Silicon", font_size=LABEL_SIZE, color=COLOR_GOLD, weight=BOLD)
        right_title.move_to(np.array([3.35, 1.28, 0.0]))

        cpu_box = RoundedRectangle(
            width=2.45,
            height=0.92,
            corner_radius=0.10,
            fill_color="#1E293B",
            fill_opacity=0.95,
            stroke_color=COLOR_GOLD,
            stroke_width=2.2,
        ).move_to(np.array([3.35, 0.35, 0.0]))
        cpu_txt = Text("CPU Core", font_size=22, color=INK_PRIMARY, weight=BOLD).move_to(cpu_box.get_center())

        ram_box = RoundedRectangle(
            width=3.30,
            height=0.80,
            corner_radius=0.10,
            fill_color="#1E293B",
            fill_opacity=0.95,
            stroke_color=COLOR_BUBBLE,
            stroke_width=2.2,
        ).move_to(np.array([3.35, -1.28, 0.0]))
        ram_txt = Text("System RAM", font_size=22, color=INK_PRIMARY, weight=BOLD).move_to(ram_box.get_center())

        bus_lines = VGroup(
            *[
                Line(
                    np.array([3.35 + dx_b, -0.11, 0.0]),
                    np.array([3.35 + dx_b, -0.88, 0.0]),
                    color=COLOR_BUBBLE,
                    stroke_width=3.0,
                )
                for dx_b in (-0.55, 0.0, 0.55)
            ]
        )

        right_footer = Text("Memory & Hardware", font_size=ANNO_SIZE, color=INK_SECONDARY)
        right_footer.move_to(np.array([3.35, -2.08, 0.0]))
        right_panel = VGroup(right_card, right_title, cpu_box, cpu_txt, bus_lines, ram_box, ram_txt, right_footer)

        play_timed(
            FadeIn(right_card, shift=LEFT * 0.2),
            FadeIn(right_title),
            FadeIn(cpu_box),
            FadeIn(cpu_txt),
            Create(bus_lines),
            FadeIn(ram_box),
            FadeIn(ram_txt),
            FadeIn(right_footer),
            run_time=1.95,
        )  # elapsed = 16.40s

        # =========================================================================
        # BEAT 4 (16.40s -> 25.30s): Bubble Sort Neighbor Mechanics
        # =========================================================================
        play_timed(
            FadeOut(VGroup(counter_mob, rift_group, left_panel, right_panel), scale=0.96),
            run_time=0.80,
        )  # elapsed = 17.20s

        header_bubble = Text("Bubble Sort", font_size=TITLE_SIZE, color=COLOR_BUBBLE, weight=BOLD)
        header_bubble.move_to(np.array([0.0, 3.12, 0.0]))

        pass_pill = make_pill(
            "Pass 1",
            font_size=24,
            text_color=INK_PRIMARY,
            border_color=COLOR_BUBBLE,
            pad_x=0.25,
            pad_y=0.12,
        ).move_to(np.array([-4.85, 3.12, 0.0]))

        status_pill = make_pill(
            "Local Scan",
            font_size=24,
            text_color=INK_SECONDARY,
            border_color=GRID_MUTED,
            pad_x=0.24,
            pad_y=0.12,
        ).move_to(np.array([4.55, 3.12, 0.0]))

        # 12 bars: [4, 12, 3, 6, 5, 8, 7, 10, 9, 11, 2, 1]
        # Rabbit = 12 (starts at index 1), Turtle = 1 (starts at index 11)
        values = [4, 12, 3, 6, 5, 8, 7, 10, 9, 11, 2, 1]
        dx_main = 0.90
        x_slots = [-4.95 + i * dx_main for i in range(12)]
        baseline_y = -1.75

        baseline_line = Line(
            np.array([-5.55, baseline_y, 0.0]),
            np.array([5.55, baseline_y, 0.0]),
            color=GRID_MUTED,
            stroke_width=3.0,
        )

        index_labels = VGroup(
            *[
                Text(str(i), font_size=22, color=INK_SECONDARY, font=FONT_MONO).move_to(
                    np.array([x_slots[i], -2.12, 0.0])
                )
                for i in range(12)
            ]
        )

        bars = []
        for idx, val in enumerate(values):
            bar_h = 0.36 + (val - 1) * (2.64 / 11.0)
            if val == 12:
                col = COLOR_RABBIT
                stroke_col = INK_PRIMARY
                sw = 2.0
            elif val == 1:
                col = COLOR_BUBBLE
                stroke_col = INK_PRIMARY
                sw = 2.0
            else:
                t = (val - 2) / 9.0
                col = interpolate_color(ManimColor("#334155"), ManimColor(COLOR_QUICK), 0.35 + 0.55 * t)
                stroke_col = "#1E293B"
                sw = 1.0

            rect = Rectangle(
                width=0.58,
                height=bar_h,
                fill_color=col,
                fill_opacity=0.96,
                stroke_color=stroke_col,
                stroke_width=sw,
            )
            rect.move_to(np.array([x_slots[idx], baseline_y + bar_h / 2.0, 0.0]))
            bars.append(rect)

        play_timed(
            FadeIn(header_bubble, shift=DOWN * 0.15),
            FadeIn(pass_pill, shift=RIGHT * 0.15),
            FadeIn(status_pill, shift=LEFT * 0.15),
            Create(baseline_line),
            FadeIn(index_labels),
            LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in bars], lag_ratio=0.05),
            run_time=1.70,
        )  # elapsed = 18.90s

        # Adjacent Window bracket around [0, 1]
        bracket = make_u_bracket(width=1.76, height=3.32, color=COLOR_GOLD)
        bracket.move_to(np.array([(x_slots[0] + x_slots[1]) / 2.0, -0.18, 0.0]))

        window_badge = make_pill(
            "Adjacent Window",
            font_size=LABEL_SIZE,
            text_color=COLOR_GOLD,
            border_color=COLOR_GOLD,
            pad_x=0.30,
            pad_y=0.14,
        ).move_to(np.array([0.0, -2.92, 0.0]))

        new_status = make_pill(
            "Compare [0, 1]",
            font_size=24,
            text_color=COLOR_GOLD,
            border_color=COLOR_GOLD,
            pad_x=0.22,
            pad_y=0.12,
            font=FONT_MONO,
        ).move_to(status_pill.get_center())

        play_timed(
            Create(bracket),
            FadeIn(window_badge, shift=UP * 0.15),
            ReplacementTransform(status_pill, new_status),
            run_time=1.50,
        )
        status_pill = new_status  # elapsed = 20.40s

        # Compare [0, 1]: 4 < 12 -> Keep
        cmp_arc = ArcBetweenPoints(
            np.array([x_slots[0], 1.50, 0.0]),
            np.array([x_slots[1], 1.50, 0.0]),
            angle=-PI / 2.0,
            color=COLOR_MERGE,
            stroke_width=3.5,
        )
        keep_status = make_pill(
            "4 < 12 : Keep",
            font_size=24,
            text_color=COLOR_MERGE,
            border_color=COLOR_MERGE,
            pad_x=0.22,
            pad_y=0.12,
            font=FONT_MONO,
        ).move_to(status_pill.get_center())

        play_timed(
            Create(cmp_arc),
            ReplacementTransform(status_pill, keep_status),
            run_time=1.10,
        )
        status_pill = keep_status  # elapsed = 21.50s

        play_timed(Indicate(bracket, color=COLOR_GOLD, scale_factor=1.04), run_time=0.80)
        wait_timed(0.50)  # elapsed = 22.80s

        # Slide window to [1, 2]: 12 > 3 -> Swap!
        swap_status = make_pill(
            "12 > 3 : Swap!",
            font_size=24,
            text_color=COLOR_BUBBLE,
            border_color=COLOR_BUBBLE,
            pad_x=0.22,
            pad_y=0.12,
            font=FONT_MONO,
        ).move_to(status_pill.get_center())

        play_timed(
            FadeOut(cmp_arc),
            bracket.animate.move_to(np.array([(x_slots[1] + x_slots[2]) / 2.0, -0.18, 0.0])),
            ReplacementTransform(status_pill, swap_status),
            run_time=1.30,
        )
        status_pill = swap_status  # elapsed = 24.10s

        rabbit_tag = make_pill(
            "Rabbit",
            font_size=LABEL_SIZE,
            text_color=INK_PRIMARY,
            border_color=COLOR_RABBIT,
            fill_color="#2E1065",
            pad_x=0.26,
            pad_y=0.12,
        ).move_to(np.array([x_slots[1], 1.98, 0.0]))

        play_timed(
            FadeIn(rabbit_tag, shift=DOWN * 0.12),
            Indicate(bars[1], color=COLOR_RABBIT, scale_factor=1.05),
            run_time=1.20,
        )  # elapsed = 25.30s

        # =========================================================================
        # BEAT 5 (25.30s -> 35.50s): Rabbit Zips Right & Turtle Crawls 1 Slot
        # =========================================================================
        # Perform swaps j = 1 .. 9 (Rabbit travels from index 1 -> index 10)
        for j in range(1, 10):
            bar_a = bars[j]
            bar_b = bars[j + 1]
            pos_a = bar_a.get_center()
            pos_b = bar_b.get_center()
            target_a = np.array([x_slots[j + 1], pos_a[1], 0.0])
            target_b = np.array([x_slots[j], pos_b[1], 0.0])
            tag_target = np.array([x_slots[j + 1], rabbit_tag.get_center()[1], 0.0])
            bracket_target = np.array([(x_slots[j + 1] + x_slots[j + 2]) / 2.0, -0.18, 0.0])

            play_timed(
                MoveAlongPath(bar_a, ArcBetweenPoints(pos_a, target_a, angle=-PI / 4)),
                MoveAlongPath(bar_b, ArcBetweenPoints(pos_b, target_b, angle=-PI / 6)),
                rabbit_tag.animate.move_to(tag_target),
                bracket.animate.move_to(bracket_target),
                run_time=0.30,
                rate_func=smooth,
            )
            bars[j], bars[j + 1] = bars[j + 1], bars[j]
        # elapsed = 28.00s

        cmp_end_status = make_pill(
            "Compare [10, 11]",
            font_size=24,
            text_color=COLOR_GOLD,
            border_color=COLOR_GOLD,
            pad_x=0.20,
            pad_y=0.12,
            font=FONT_MONO,
        ).move_to(status_pill.get_center())
        play_timed(ReplacementTransform(status_pill, cmp_end_status), run_time=0.40)
        status_pill = cmp_end_status  # elapsed = 28.40s

        # Focus shifts to the tiny crimson Turtle at index 11
        turtle_tag = make_pill(
            "Turtle",
            font_size=LABEL_SIZE,
            text_color=INK_PRIMARY,
            border_color=COLOR_BUBBLE,
            fill_color="#450A0A",
            pad_x=0.26,
            pad_y=0.12,
        ).move_to(np.array([x_slots[11], 0.12, 0.0]))

        turtle_arrow = Arrow(
            np.array([x_slots[11], -0.32, 0.0]),
            np.array([x_slots[11], -1.28, 0.0]),
            buff=0.0,
            color=COLOR_BUBBLE,
            stroke_width=4.0,
            tip_length=0.20,
        )

        final_cmp_status = make_pill(
            "12 > 1 : Swap",
            font_size=24,
            text_color=COLOR_BUBBLE,
            border_color=COLOR_BUBBLE,
            pad_x=0.22,
            pad_y=0.12,
            font=FONT_MONO,
        ).move_to(status_pill.get_center())

        play_timed(
            FadeOut(rabbit_tag, shift=UP * 0.12),
            FadeIn(turtle_tag, shift=DOWN * 0.12),
            Create(turtle_arrow),
            ReplacementTransform(status_pill, final_cmp_status),
            run_time=0.90,
        )
        status_pill = final_cmp_status  # elapsed = 29.30s

        turtle_ring = SurroundingRectangle(
            bars[11],
            color=COLOR_BUBBLE,
            buff=0.12,
            corner_radius=0.08,
            stroke_width=3.5,
        )
        play_timed(Create(turtle_ring), run_time=0.70)
        play_timed(Indicate(bars[11], color=COLOR_GOLD, scale_factor=1.18), run_time=0.80)
        wait_timed(0.40)  # elapsed = 31.20s

        # Final slow swap [10, 11]: Turtle creeps left by 1 slot (11 -> 10)
        bar_rabbit = bars[10]
        bar_turtle = bars[11]
        pos_r = bar_rabbit.get_center()
        pos_t = bar_turtle.get_center()
        target_r = np.array([x_slots[11], pos_r[1], 0.0])
        target_t = np.array([x_slots[10], pos_t[1], 0.0])

        step_arc = CurvedArrow(
            np.array([x_slots[11], -0.95, 0.0]),
            np.array([x_slots[10], -0.95, 0.0]),
            angle=PI / 2.2,
            color=COLOR_BUBBLE,
            stroke_width=3.5,
            tip_length=0.18,
        )
        step_lbl = Text("-1 Slot", font_size=ANNO_SIZE, color=COLOR_BUBBLE, font=FONT_MONO, weight=BOLD)
        step_lbl.move_to(np.array([(x_slots[10] + x_slots[11]) / 2.0, -0.35, 0.0]))

        play_timed(
            FadeOut(turtle_ring),
            FadeOut(turtle_arrow),
            MoveAlongPath(bar_rabbit, ArcBetweenPoints(pos_r, target_r, angle=-PI / 4)),
            MoveAlongPath(bar_turtle, ArcBetweenPoints(pos_t, target_t, angle=-PI / 4)),
            turtle_tag.animate.move_to(np.array([x_slots[10], 0.45, 0.0])),
            run_time=1.40,
            rate_func=smooth,
        )
        bars[10], bars[11] = bars[11], bars[10]  # elapsed = 32.60s

        done_pass_pill = make_pill(
            "Pass 1 Done",
            font_size=24,
            text_color=COLOR_MERGE,
            border_color=COLOR_MERGE,
            pad_x=0.22,
            pad_y=0.12,
        ).move_to(pass_pill.get_center())

        done_status_pill = make_pill(
            "Index 11 Locked",
            font_size=24,
            text_color=COLOR_MERGE,
            border_color=COLOR_MERGE,
            pad_x=0.20,
            pad_y=0.12,
        ).move_to(status_pill.get_center())

        turtle_defect_pill = make_pill(
            "Turtle: 1 Slot / Pass",
            font_size=LABEL_SIZE,
            text_color=COLOR_BUBBLE,
            border_color=COLOR_BUBBLE,
            fill_color="#2A0A0E",
            pad_x=0.34,
            pad_y=0.16,
        ).move_to(np.array([0.0, -2.92, 0.0]))

        play_timed(
            FadeOut(bracket),
            FadeOut(window_badge),
            ReplacementTransform(pass_pill, done_pass_pill),
            ReplacementTransform(status_pill, done_status_pill),
            Create(step_arc),
            FadeIn(step_lbl, shift=UP * 0.10),
            FadeIn(turtle_defect_pill, shift=UP * 0.15),
            run_time=1.40,
        )
        pass_pill = done_pass_pill
        status_pill = done_status_pill  # elapsed = 34.00s

        play_timed(Indicate(turtle_defect_pill, color=COLOR_GOLD, scale_factor=1.06), run_time=0.80)
        remaining = max(0.0, TARGET_DURATION - elapsed)
        wait_timed(remaining)
