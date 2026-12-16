from pathlib import Path
import json
from manim import *


def load_style():
    """Load locked visual palette with robust fallback."""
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
        "accent_primary": "#38BDF8",     # QuickSort Sky Blue
        "accent_positive": "#10B981",    # MergeSort Emerald
        "accent_negative": "#EF4444",    # Slow / Coral Red
        "accent_highlight": "#F59E0B",   # Theoretical Limit / Cache Amber
        "sizes": {
            "title": 36,
            "label": 26,
            "annotation": 20,
            "hero_number": 56,
        },
    }


class Scene05(Scene):
    def construct(self):
        style = load_style()
        self.camera.background_color = style["background"]

        # =========================================================================
        # PART 1: THE COMPARISON PARADOX (0.00s - 18.00s | 18.00s)
        # =========================================================================
        # Opening headers
        title_p1 = Text(
            "THE COMPARISON PARADOX",
            font_size=32,
            weight=BOLD,
            color=style["primary_ink"],
        ).to_edge(UP, buff=0.55)

        subtitle_p1 = Text(
            "1,000,000 Numbers Sorted",
            font_size=22,
            color=style["secondary_ink"],
        ).next_to(title_p1, DOWN, buff=0.15)

        # Baseline and Theoretical Floor Line (Carried Anchor: 18.49M)
        baseline_x = -4.8
        baseline = Line(
            start=np.array([baseline_x, 1.4, 0]),
            end=np.array([baseline_x, -1.8, 0]),
            color=style["grid_muted"],
            stroke_width=2.5,
        )

        # Theoretical floor marker at ~18.49M
        limit_x = baseline_x + 4.8
        limit_line = DashedLine(
            start=np.array([limit_x, 1.3, 0]),
            end=np.array([limit_x, -1.7, 0]),
            color=style["accent_highlight"],
            stroke_width=2,
            dash_length=0.12,
        )
        limit_badge = VGroup(
            Text("THEORETICAL FLOOR", font_size=18, weight=BOLD, color=style["accent_highlight"]),
            Text("18.49M Min Comparisons", font_size=16, color=style["accent_highlight"]),
        ).arrange(DOWN, buff=0.06).next_to(limit_line, UP, buff=0.12)

        # [0.00s - 1.50s] (1.50s) Introduce axes and theoretical limit
        self.play(
            FadeIn(title_p1, shift=DOWN * 0.2),
            FadeIn(subtitle_p1),
            Create(baseline),
            Create(limit_line),
            FadeIn(limit_badge),
            run_time=1.5,
        )

        # MergeSort Bar: 18.7M (+2.5% theoretical floor)
        merge_y = 0.5
        merge_bar_width = 4.88
        merge_bar = RoundedRectangle(
            corner_radius=0.12,
            width=merge_bar_width,
            height=0.68,
            color=style["accent_positive"],
            fill_color=style["accent_positive"],
            fill_opacity=0.35,
            stroke_width=2.5,
        )
        merge_bar.move_to(np.array([baseline_x + merge_bar_width / 2, merge_y, 0]))

        merge_label = Text(
            "MergeSort: 18.7M",
            font_size=22,
            weight=BOLD,
            color=style["accent_positive"],
        ).next_to(merge_bar, UP, buff=0.12).align_to(merge_bar, LEFT)

        merge_delta = Text(
            "+2.5% of limit",
            font_size=18,
            color=style["accent_positive"],
        ).next_to(merge_label, RIGHT, buff=0.25)

        # [1.50s - 4.50s] (3.00s) MergeSort executes 18.7M comparisons
        self.play(
            GrowFromEdge(merge_bar, LEFT),
            FadeIn(merge_label),
            FadeIn(merge_delta),
            run_time=2.0,
        )
        self.wait(1.0)

        # QuickSort Bar: 24.8M (+32% more math)
        quick_y = -0.7
        quick_bar_width = 6.45
        quick_bar = RoundedRectangle(
            corner_radius=0.12,
            width=quick_bar_width,
            height=0.68,
            color=style["accent_primary"],
            fill_color=style["accent_primary"],
            fill_opacity=0.35,
            stroke_width=2.5,
        )
        quick_bar.move_to(np.array([baseline_x + quick_bar_width / 2, quick_y, 0]))

        quick_label = Text(
            "QuickSort: 24.8M",
            font_size=22,
            weight=BOLD,
            color=style["accent_primary"],
        ).next_to(quick_bar, UP, buff=0.12).align_to(quick_bar, LEFT)

        quick_delta = Text(
            "+32% MORE WORK",
            font_size=18,
            weight=BOLD,
            color=style["accent_highlight"],
        ).next_to(quick_label, RIGHT, buff=0.25)

        # [4.50s - 8.00s] (3.50s) QuickSort makes 24.8M comparisons
        self.play(
            GrowFromEdge(quick_bar, LEFT),
            FadeIn(quick_label),
            FadeIn(quick_delta),
            run_time=2.2,
        )
        self.wait(1.3)

        # [8.00s - 9.00s] (1.00s) Highlight the 32% extra work gap
        self.play(
            Indicate(quick_delta, color=style["accent_highlight"], scale_factor=1.15),
            quick_bar.animate.set_stroke(style["accent_primary"], width=3.5),
            run_time=1.0,
        )

        # Real-World Execution Times Overlay
        time_merge_card = RoundedRectangle(
            corner_radius=0.1,
            width=2.3,
            height=0.68,
            color=style["secondary_ink"],
            fill_color="#151D2A",
            fill_opacity=0.9,
            stroke_width=1.5,
        ).next_to(merge_bar, RIGHT, buff=0.35)

        time_merge_text = Text(
            "85 ms",
            font_size=22,
            weight=BOLD,
            color=style["secondary_ink"],
        ).move_to(time_merge_card)

        time_quick_card = RoundedRectangle(
            corner_radius=0.1,
            width=3.2,
            height=0.68,
            color=style["accent_positive"],
            fill_color="#0F2A22",
            fill_opacity=0.9,
            stroke_width=2,
        ).next_to(quick_bar, RIGHT, buff=0.35)

        time_quick_text = Text(
            "52 ms (FASTEST)",
            font_size=20,
            weight=BOLD,
            color=style["accent_positive"],
        ).move_to(time_quick_card)

        # [9.00s - 13.50s] (4.50s) Wall-clock times: QuickSort almost always wins
        self.play(
            FadeIn(time_merge_card),
            FadeIn(time_merge_text),
            FadeIn(time_quick_card),
            FadeIn(time_quick_text),
            run_time=1.5,
        )
        self.play(
            Circumscribe(time_quick_card, color=style["accent_positive"], time_width=0.7),
            run_time=1.5,
        )
        self.wait(1.5)

        # Central Paradox Callout Banner
        paradox_bg = RoundedRectangle(
            corner_radius=0.15,
            width=8.8,
            height=0.95,
            color=style["accent_highlight"],
            fill_color="#181512",
            fill_opacity=0.9,
            stroke_width=2,
        ).to_edge(DOWN, buff=0.45)

        paradox_title = Text(
            "THE HARDWARE PARADOX",
            font_size=20,
            weight=BOLD,
            color=style["accent_highlight"],
        )
        paradox_subtitle = Text(
            "Why does 32% more math finish in 39% less time?",
            font_size=18,
            color=style["primary_ink"],
        )
        paradox_content = VGroup(paradox_title, paradox_subtitle).arrange(DOWN, buff=0.08).move_to(paradox_bg)
        paradox_box = VGroup(paradox_bg, paradox_content)

        # [13.50s - 18.00s] (4.50s) Paradox question: why does more math finish first?
        self.play(
            FadeIn(paradox_box, shift=UP * 0.25),
            run_time=1.5,
        )
        self.wait(3.0)

        # =========================================================================
        # PART 2: THE PHYSICAL SILICON TRANSITION (18.00s - 43.00s | 25.00s)
        # =========================================================================
        part1_group = VGroup(
            title_p1, subtitle_p1, baseline, limit_line, limit_badge,
            merge_bar, merge_label, merge_delta,
            quick_bar, quick_label, quick_delta,
            time_merge_card, time_merge_text, time_quick_card, time_quick_text,
            paradox_box,
        )

        title_p2 = Text(
            "PHYSICAL SILICON HIERARCHY",
            font_size=32,
            weight=BOLD,
            color=style["primary_ink"],
        ).to_edge(UP, buff=0.55)

        subtitle_p2 = Text(
            "CPUs Do Not Treat All Memory Equally",
            font_size=20,
            color=style["secondary_ink"],
        ).next_to(title_p2, DOWN, buff=0.15)

        # [18.00s - 22.50s] (4.50s) Transition to physical silicon
        self.play(
            FadeOut(part1_group),
            FadeIn(title_p2, shift=DOWN * 0.2),
            FadeIn(subtitle_p2),
            run_time=1.8,
        )
        self.wait(2.7)

        # Construct Silicon Floorplan: CPU Core (Left) and Main RAM (Right)
        # CPU Core Die Container
        cpu_box = RoundedRectangle(
            corner_radius=0.22,
            width=5.5,
            height=4.1,
            color=style["accent_primary"],
            fill_color="#0D1626",
            fill_opacity=0.75,
            stroke_width=2.5,
        ).move_to(np.array([-3.2, -0.65, 0]))

        cpu_title = Text(
            "CPU CORE (ON-DIE)",
            font_size=20,
            weight=BOLD,
            color=style["accent_primary"],
        ).next_to(cpu_box.get_top(), DOWN, buff=0.22)

        # L1 Cache block
        l1_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.7,
            height=1.1,
            color=style["secondary_ink"],
            fill_color="#162235",
            fill_opacity=0.8,
            stroke_width=1.5,
        ).move_to(np.array([-3.2, 0.25, 0]))

        l1_title = Text("L1 Cache: 32 KB", font_size=20, weight=BOLD, color=style["primary_ink"])
        l1_latency = Text("~1 ns Latency  (1 Cycle)", font_size=17, color=style["accent_highlight"])
        l1_text = VGroup(l1_title, l1_latency).arrange(DOWN, buff=0.08).move_to(l1_box)

        # L2 Cache block
        l2_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.7,
            height=1.1,
            color=style["secondary_ink"],
            fill_color="#162235",
            fill_opacity=0.8,
            stroke_width=1.5,
        ).move_to(np.array([-3.2, -1.05, 0]))

        l2_title = Text("L2 Cache: 256 KB", font_size=20, weight=BOLD, color=style["primary_ink"])
        l2_latency = Text("~3 ns Latency  (3 Cycles)", font_size=17, color=style["accent_highlight"])
        l2_text = VGroup(l2_title, l2_latency).arrange(DOWN, buff=0.08).move_to(l2_box)

        cpu_group = VGroup(cpu_box, cpu_title, l1_box, l1_text, l2_box, l2_text)

        # Main System RAM Container (Off-Die)
        ram_box = RoundedRectangle(
            corner_radius=0.22,
            width=4.3,
            height=4.1,
            color=style["secondary_ink"],
            fill_color="#111827",
            fill_opacity=0.75,
            stroke_width=2.5,
        ).move_to(np.array([3.7, -0.65, 0]))

        ram_title = Text(
            "SYSTEM RAM (DRAM)",
            font_size=20,
            weight=BOLD,
            color=style["secondary_ink"],
        ).next_to(ram_box.get_top(), DOWN, buff=0.22)

        ram_cap = Text(
            "Gigabyte Capacity",
            font_size=18,
            color=style["secondary_ink"],
        ).next_to(ram_title, DOWN, buff=0.18)

        ram_stat_card = RoundedRectangle(
            corner_radius=0.12,
            width=3.6,
            height=1.4,
            color=style["accent_negative"],
            fill_color="#201116",
            fill_opacity=0.85,
            stroke_width=2,
        ).move_to(np.array([3.7, -1.1, 0]))

        ram_stat_num = Text("~100 ns", font_size=26, weight=BOLD, color=style["accent_negative"])
        ram_stat_lbl = Text("200+ Wait Cycles", font_size=17, color=style["primary_ink"])
        ram_stat_group = VGroup(ram_stat_num, ram_stat_lbl).arrange(DOWN, buff=0.08).move_to(ram_stat_card)

        ram_group = VGroup(ram_box, ram_title, ram_cap, ram_stat_card, ram_stat_group)

        # [22.50s - 27.50s] (5.00s) Draw the memory hierarchy blocks
        self.play(
            Create(cpu_box),
            FadeIn(cpu_title),
            Create(l1_box),
            FadeIn(l1_text),
            Create(l2_box),
            FadeIn(l2_text),
            Create(ram_box),
            FadeIn(ram_title),
            FadeIn(ram_cap),
            run_time=2.5,
        )
        self.wait(2.5)

        # Fast pulse inside L1/L2 Cache
        pulse_line_l1 = Line(
            l1_box.get_left() + RIGHT * 0.4,
            l1_box.get_right() - RIGHT * 0.4,
            color=style["accent_highlight"],
            stroke_width=3.5,
        )
        pulse_line_l2 = Line(
            l2_box.get_left() + RIGHT * 0.4,
            l2_box.get_right() - RIGHT * 0.4,
            color=style["accent_highlight"],
            stroke_width=3.5,
        )

        # [27.50s - 33.00s] (5.50s) L1 and L2 operate in 1 to 3 nanoseconds
        self.play(
            l1_box.animate.set_stroke(style["accent_highlight"], width=3).set_fill(
                style["accent_highlight"], opacity=0.2
            ),
            l2_box.animate.set_stroke(style["accent_highlight"], width=3).set_fill(
                style["accent_highlight"], opacity=0.15
            ),
            run_time=2.0,
        )
        self.play(
            ShowPassingFlash(pulse_line_l1, time_width=0.4),
            ShowPassingFlash(pulse_line_l2, time_width=0.4),
            run_time=1.5,
        )
        self.wait(2.0)

        # Motherboard Interconnect Bus (Off-Die)
        bus_start = cpu_box.get_right() + DOWN * 0.3
        bus_end = ram_box.get_left() + DOWN * 0.3
        bus_line = Line(
            bus_start,
            bus_end,
            color=style["accent_negative"],
            stroke_width=3,
        )

        bus_label = Text(
            "Off-Die Bus",
            font_size=16,
            color=style["secondary_ink"],
        ).next_to(bus_line, UP, buff=0.1)

        bus_packet = Dot(
            point=bus_start,
            radius=0.12,
            color=style["accent_negative"],
        )

        # [33.00s - 38.00s] (5.00s) System RAM taking up to 100 ns per request
        self.play(
            Create(bus_line),
            FadeIn(bus_label),
            FadeIn(ram_stat_card),
            FadeIn(ram_stat_group),
            FadeIn(bus_packet),
            run_time=1.5,
        )
        self.play(
            bus_packet.animate(rate_func=linear).move_to(bus_end),
            run_time=2.0,
        )
        self.wait(1.5)

        # Latency Gap Resolution Card
        gap_card_bg = RoundedRectangle(
            corner_radius=0.15,
            width=9.2,
            height=0.9,
            color=style["accent_negative"],
            fill_color="#180C11",
            fill_opacity=0.9,
            stroke_width=2,
        ).to_edge(DOWN, buff=0.35)

        gap_title = Text(
            "100x MEMORY LATENCY GAP",
            font_size=20,
            weight=BOLD,
            color=style["accent_negative"],
        )
        gap_subtitle = Text(
            "L1 Cache: 1 ns   vs   System RAM: 100 ns",
            font_size=17,
            color=style["primary_ink"],
        )
        gap_text = VGroup(gap_title, gap_subtitle).arrange(DOWN, buff=0.06).move_to(gap_card_bg)
        gap_badge = VGroup(gap_card_bg, gap_text)

        # [38.00s - 43.00s] (5.00s) Payoff hold: The 100x latency gap locks in
        self.play(
            FadeIn(gap_badge, shift=UP * 0.2),
            run_time=1.5,
        )
        self.wait(3.5)

        # Total cumulative runtime:
        # Part 1: 1.5 + 2.0 + 1.0 + 2.2 + 1.3 + 1.0 + 1.5 + 1.5 + 1.5 + 1.5 + 3.0 = 18.00s
        # Part 2: 1.8 + 2.7 + 2.5 + 2.5 + 2.0 + 1.5 + 2.0 + 1.5 + 2.0 + 1.5 + 1.5 + 3.5 = 25.00s
        # Total: Exactly 43.00s. Matches target_duration (43.0s).
