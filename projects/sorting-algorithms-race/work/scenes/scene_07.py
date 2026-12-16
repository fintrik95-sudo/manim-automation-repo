import json
from pathlib import Path
from manim import *


def load_style(path=None):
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


class Scene07(Scene):
    def construct(self):
        # ---------------------------------------------------------
        # Palette & Style Initialization
        # ---------------------------------------------------------
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        INK = STYLE["primary_ink"]
        MUTED = STYLE["secondary_ink"]
        GRID = STYLE["grid_muted"]
        CYAN = STYLE["accent_primary"]  # QuickSort / Registers
        GREEN = STYLE["accent_positive"]  # MergeSort / Cache hits
        RED = STYLE["accent_negative"]  # Memory penalty / Excessive writes
        AMBER = STYLE["accent_highlight"]  # Hardware bus / Takeaways

        # ---------------------------------------------------------
        # Persistent Screen Anchor: Title Header
        # ---------------------------------------------------------
        title = Text(
            "DATA MOVEMENT: THE TRUE COST",
            font_size=32,
            weight=BOLD,
            color=INK,
        ).to_edge(UP, buff=0.35)
        title_line = Line(
            LEFT * 5.8, RIGHT * 5.8, stroke_color=GRID, stroke_width=1.5
        ).next_to(title, DOWN, buff=0.15)

        # ---------------------------------------------------------
        # Beat 1: Hardware Latency Gap (0.00s - 10.50s)
        # Register Compare (~1 cycle) vs RAM Write (40-100 cycles)
        # ---------------------------------------------------------
        # Top Card: Register Comparison
        box_reg = RoundedRectangle(
            width=11.2,
            height=1.65,
            corner_radius=0.15,
            stroke_color=CYAN,
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.75,
        ).move_to(UP * 1.4)

        reg_title = Text(
            "CPU REGISTERS: LOCAL LOGIC", font_size=20, color=CYAN, weight=BOLD
        ).move_to(box_reg.get_corner(UL) + RIGHT * 2.8 + DOWN * 0.32)

        r1_box = RoundedRectangle(
            width=1.35,
            height=0.6,
            corner_radius=0.08,
            stroke_color=CYAN,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        r1_txt = Text("R1: 42", font_size=18, color=INK)
        cmp_sym = Text("<", font_size=22, color=AMBER, weight=BOLD)
        r2_box = RoundedRectangle(
            width=1.35,
            height=0.6,
            corner_radius=0.08,
            stroke_color=CYAN,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        r2_txt = Text("R2: 87", font_size=18, color=INK)
        reg_cells = (
            VGroup(
                VGroup(r1_box, r1_txt), cmp_sym, VGroup(r2_box, r2_txt)
            )
            .arrange(RIGHT, buff=0.25)
            .move_to(box_reg.get_center() + LEFT * 2.2 + DOWN * 0.15)
        )

        pill_reg = RoundedRectangle(
            width=4.8,
            height=0.7,
            corner_radius=0.1,
            stroke_color=GREEN,
            stroke_width=1.5,
            fill_color="#10B981",
            fill_opacity=0.15,
        ).move_to(box_reg.get_center() + RIGHT * 2.8 + DOWN * 0.15)
        txt_reg_metric = Text(
            "1 Clock Cycle (~0.3 ns)", font_size=20, color=GREEN, weight=BOLD
        ).move_to(pill_reg.get_center())
        reg_group = VGroup(reg_title, reg_cells, pill_reg, txt_reg_metric)

        # Bottom Card: Memory Bus Write
        box_mem = RoundedRectangle(
            width=11.2,
            height=1.65,
            corner_radius=0.15,
            stroke_color=RED,
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.75,
        ).move_to(DOWN * 0.8)

        mem_title = Text(
            "MEMORY BUS: PHYSICAL WRITES",
            font_size=20,
            color=RED,
            weight=BOLD,
        ).move_to(box_mem.get_corner(UL) + RIGHT * 3.0 + DOWN * 0.32)

        cpu_box = RoundedRectangle(
            width=1.35,
            height=0.6,
            corner_radius=0.08,
            stroke_color=MUTED,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        cpu_txt = Text("CPU", font_size=18, color=INK)
        bus_arr = Arrow(
            start=LEFT * 0.65,
            end=RIGHT * 0.65,
            color=AMBER,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.25,
        )
        bus_lbl = Text("Bus", font_size=14, color=AMBER).next_to(
            bus_arr, UP, buff=0.06
        )
        dram_box = RoundedRectangle(
            width=1.35,
            height=0.6,
            corner_radius=0.08,
            stroke_color=RED,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        dram_txt = Text("DRAM", font_size=18, color=RED)
        bus_cells = (
            VGroup(
                VGroup(cpu_box, cpu_txt),
                VGroup(bus_arr, bus_lbl),
                VGroup(dram_box, dram_txt),
            )
            .arrange(RIGHT, buff=0.22)
            .move_to(box_mem.get_center() + LEFT * 2.2 + DOWN * 0.15)
        )

        pill_mem = RoundedRectangle(
            width=4.8,
            height=0.7,
            corner_radius=0.1,
            stroke_color=RED,
            stroke_width=1.5,
            fill_color="#EF4444",
            fill_opacity=0.15,
        ).move_to(box_mem.get_center() + RIGHT * 2.8 + DOWN * 0.15)
        txt_mem_metric = Text(
            "40–100 Clock Cycles", font_size=20, color=RED, weight=BOLD
        ).move_to(pill_mem.get_center())
        mem_group = VGroup(mem_title, bus_cells, pill_mem, txt_mem_metric)

        hardware_cards = VGroup(box_reg, reg_group, box_mem, mem_group)

        # Execution of Beat 1 (Total: 10.50s)
        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            Create(title_line),
            run_time=1.2,
        )
        self.play(
            FadeIn(box_reg, shift=UP * 0.2),
            FadeIn(reg_group),
            run_time=1.8,
        )
        self.wait(1.5)
        self.play(
            FadeIn(box_mem, shift=UP * 0.2),
            FadeIn(mem_group),
            run_time=2.0,
        )
        self.play(
            Indicate(
                pill_mem, color=STYLE["accent_negative"], scale_factor=1.05
            ),
            run_time=1.2,
        )
        self.wait(1.3)
        self.play(FadeOut(hardware_cards), run_time=1.5)

        # ---------------------------------------------------------
        # Beat 2: Merge Sort Buffer Streaming (10.50s - 20.00s)
        # 20 Levels x 1M Ints = 20M - 40M Memory Writes
        # ---------------------------------------------------------
        divider = DashedLine(
            UP * 2.5,
            DOWN * 3.1,
            dash_length=0.15,
            dashed_ratio=0.5,
            stroke_color=GRID,
            stroke_width=1.5,
        )

        # Left Card (Merge Sort)
        card_merge = RoundedRectangle(
            width=5.8,
            height=5.3,
            corner_radius=0.15,
            stroke_color=GREEN,
            stroke_width=1.2,
            fill_color="#0F172A",
            fill_opacity=0.45,
        ).move_to(LEFT * 3.4 + DOWN * 0.35)

        header_merge = Text(
            "Merge Sort", font_size=24, color=GREEN, weight=BOLD
        ).move_to(LEFT * 3.4 + UP * 1.9)
        sub_merge = Text(
            "Auxiliary Buffer Required", font_size=18, color=MUTED
        ).next_to(header_merge, DOWN, buff=0.1)
        header_merge_group = VGroup(header_merge, sub_merge)

        # Right Card (QuickSort)
        card_quick = RoundedRectangle(
            width=5.8,
            height=5.3,
            corner_radius=0.15,
            stroke_color=CYAN,
            stroke_width=1.2,
            fill_color="#0F172A",
            fill_opacity=0.45,
        ).move_to(RIGHT * 3.4 + DOWN * 0.35)

        header_quick = Text(
            "QuickSort (Hoare)", font_size=24, color=CYAN, weight=BOLD
        ).move_to(RIGHT * 3.4 + UP * 1.9)
        sub_quick = Text(
            "In-Place Pointer Swapping", font_size=18, color=MUTED
        ).next_to(header_quick, DOWN, buff=0.1)
        header_quick_group = VGroup(header_quick, sub_quick)

        # Merge Sort Arrays
        merge_array_top = (
            VGroup(
                *[
                    RoundedRectangle(
                        width=0.82,
                        height=0.45,
                        corner_radius=0.06,
                        fill_color=GRID,
                        fill_opacity=0.85,
                        stroke_color=MUTED,
                        stroke_width=1.0,
                    )
                    for _ in range(5)
                ]
            )
            .arrange(RIGHT, buff=0.08)
            .move_to(LEFT * 3.4 + UP * 0.8)
        )
        lbl_merge_top = Text(
            "Primary Array (4 MB)", font_size=16, color=INK
        ).next_to(merge_array_top, UP, buff=0.1)

        merge_array_bot = (
            VGroup(
                *[
                    RoundedRectangle(
                        width=0.82,
                        height=0.45,
                        corner_radius=0.06,
                        fill_color="#1E1B4B",
                        fill_opacity=0.85,
                        stroke_color=RED,
                        stroke_width=1.0,
                    )
                    for _ in range(5)
                ]
            )
            .arrange(RIGHT, buff=0.08)
            .move_to(LEFT * 3.4 + DOWN * 0.35)
        )
        lbl_merge_bot = Text(
            "Auxiliary Buffer (+4 MB)", font_size=16, color=RED
        ).next_to(merge_array_bot, DOWN, buff=0.1)
        merge_labels = VGroup(lbl_merge_top, lbl_merge_bot)

        # Merge Write Arrows
        arr_down = Arrow(
            start=LEFT * 4.3 + UP * 0.5,
            end=LEFT * 4.3 + DOWN * 0.05,
            color=RED,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.25,
        )
        lbl_down = Text("Write", font_size=14, color=RED).next_to(
            arr_down, LEFT, buff=0.08
        )
        arr_up = Arrow(
            start=LEFT * 2.5 + DOWN * 0.05,
            end=LEFT * 2.5 + UP * 0.5,
            color=RED,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.25,
        )
        lbl_up = Text("Copy", font_size=14, color=RED).next_to(
            arr_up, RIGHT, buff=0.08
        )
        merge_arrows = VGroup(arr_down, lbl_down, arr_up, lbl_up)

        txt_levels = Text(
            "20 Recursion Levels", font_size=18, color=AMBER, weight=BOLD
        ).move_to(LEFT * 3.4 + DOWN * 1.25)
        merge_stats = VGroup(txt_levels)

        badge_merge = VGroup(
            RoundedRectangle(
                width=4.8,
                height=0.7,
                corner_radius=0.1,
                fill_color="#EF4444",
                fill_opacity=0.2,
                stroke_color=RED,
                stroke_width=1.5,
            ),
            Text("20M – 40M RAM Writes", font_size=20, color=RED, weight=BOLD),
        ).move_to(LEFT * 3.4 + DOWN * 2.1)

        # Execution of Beat 2 (Total: 9.50s)
        self.play(
            Create(divider),
            FadeIn(card_merge),
            FadeIn(card_quick),
            FadeIn(header_merge_group),
            FadeIn(header_quick_group),
            run_time=2.0,
        )
        self.play(
            Create(merge_array_top),
            Create(merge_array_bot),
            FadeIn(merge_labels),
            run_time=2.0,
        )
        self.play(
            Create(merge_arrows),
            FadeIn(merge_stats),
            run_time=2.0,
        )
        self.play(FadeIn(badge_merge, shift=UP * 0.2), run_time=1.5)
        self.play(
            Indicate(
                badge_merge, color=STYLE["accent_negative"], scale_factor=1.04
            ),
            run_time=1.0,
        )
        self.wait(1.0)

        # ---------------------------------------------------------
        # Beat 3: QuickSort Hoare Partitioning & 4x Ratio (20.00s - 30.00s)
        # Average 4.6M Swaps (~9.2M Writes) vs ~35M Writes
        # ---------------------------------------------------------
        # QuickSort In-Place Array
        quick_center_x = 3.4
        quick_y = 0.55
        cell_values = [14, 85, 22, 40, 91, 18, 75]
        cell_colors = [CYAN, RED, CYAN, AMBER, CYAN, RED, CYAN]
        is_pivot = [False, False, False, True, False, False, False]
        is_valid = [True, False, True, False, True, False, True]

        quick_cells = []
        quick_ticks = []
        for i in range(7):
            cx = quick_center_x + (i - 3) * 0.7
            box = RoundedRectangle(
                width=0.6,
                height=0.55,
                corner_radius=0.06,
                fill_color=GRID,
                fill_opacity=0.85,
                stroke_color=cell_colors[i],
                stroke_width=1.2,
            )
            val = Text(
                str(cell_values[i]),
                font_size=16,
                color=cell_colors[i],
                weight=BOLD,
            )
            c_mob = VGroup(box, val).move_to([cx, quick_y, 0])
            quick_cells.append(c_mob)

            if is_valid[i]:
                tick = Text("✓", font_size=16, color=GREEN, weight=BOLD).next_to(
                    c_mob, UP, buff=0.1
                )
                quick_ticks.append(tick)
            elif is_pivot[i]:
                p_lbl = Text(
                    "Pivot", font_size=13, color=AMBER, weight=BOLD
                ).next_to(c_mob, UP, buff=0.1)
                quick_ticks.append(p_lbl)

        # Static elements: 0, 2, 3, 4, 6 and checkmarks
        static_indices = [0, 2, 3, 4, 6]
        quick_static_group = VGroup(
            *[quick_cells[idx] for idx in static_indices], *quick_ticks
        )

        # Swapping elements: 1 (val 85) and 5 (val 18)
        cell_1 = quick_cells[1]
        cell_5 = quick_cells[5]

        # Pointers L and R below the swapping elements
        ptr_l_arr = Arrow(
            start=DOWN * 0.35,
            end=UP * 0.05,
            color=AMBER,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.3,
        ).next_to(cell_1, DOWN, buff=0.1)
        ptr_l_txt = Text(
            "L", font_size=15, color=AMBER, weight=BOLD
        ).next_to(ptr_l_arr, DOWN, buff=0.05)
        ptr_l = VGroup(ptr_l_arr, ptr_l_txt)

        ptr_r_arr = Arrow(
            start=DOWN * 0.35,
            end=UP * 0.05,
            color=AMBER,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.3,
        ).next_to(cell_5, DOWN, buff=0.1)
        ptr_r_txt = Text(
            "R", font_size=15, color=AMBER, weight=BOLD
        ).next_to(ptr_r_arr, DOWN, buff=0.05)
        ptr_r = VGroup(ptr_r_arr, ptr_r_txt)
        quick_pointers = VGroup(ptr_l, ptr_r)

        # QuickSort Stats
        txt_skip = Text(
            "Skips Valid Elements", font_size=18, color=GREEN, weight=BOLD
        ).move_to(RIGHT * 3.4 + DOWN * 0.8)
        quick_writes_lbl = Text(
            "Average: 4.6M Swaps", font_size=19, color=CYAN, weight=BOLD
        ).move_to(RIGHT * 3.4 + DOWN * 1.3)
        quick_writes_final = Text(
            "~9.2M Total Writes", font_size=19, color=CYAN, weight=BOLD
        ).move_to(RIGHT * 3.4 + DOWN * 1.3)
        badge_quick = VGroup(
            RoundedRectangle(
                width=4.8,
                height=0.7,
                corner_radius=0.1,
                fill_color="#38BDF8",
                fill_opacity=0.15,
                stroke_color=CYAN,
                stroke_width=1.5,
            ),
            Text("In-Place Partitions", font_size=20, color=CYAN, weight=BOLD),
        ).move_to(RIGHT * 3.4 + DOWN * 2.1)
        quick_stats_group = VGroup(txt_skip, quick_writes_lbl, badge_quick)

        # Arcs for non-colliding curved item swap above the array
        pos_a = cell_1.get_center()
        pos_b = cell_5.get_center()
        arc_1 = ArcBetweenPoints(pos_a, pos_b, angle=PI / 2.2)
        arc_2 = ArcBetweenPoints(pos_b, pos_a, angle=-PI / 2.8)

        # 4x Ratio Callout Badge (Center Screen Overlay)
        box_ratio = RoundedRectangle(
            width=5.4,
            height=1.35,
            corner_radius=0.15,
            fill_color="#0A0D14",
            fill_opacity=0.95,
            stroke_color=AMBER,
            stroke_width=2.5,
        ).move_to(DOWN * 0.4)
        txt_ratio_head = Text(
            "UP TO 4× FEWER WRITES", font_size=22, color=AMBER, weight=BOLD
        )
        txt_ratio_sub = Text(
            "Quick: ~9M  vs  Merge: ~35M", font_size=18, color=INK
        )
        badge_ratio = (
            VGroup(box_ratio, txt_ratio_head, txt_ratio_sub)
            .arrange(DOWN, buff=0.12)
            .move_to(DOWN * 0.4)
        )

        # Group for unified split-screen cleanup
        split_group = VGroup(
            divider,
            card_merge,
            card_quick,
            header_merge_group,
            header_quick_group,
            merge_array_top,
            merge_array_bot,
            merge_labels,
            merge_arrows,
            merge_stats,
            badge_merge,
            quick_static_group,
            cell_1,
            cell_5,
            quick_pointers,
            quick_stats_group,
            badge_ratio,
        )

        # Execution of Beat 3 (Total: 10.00s)
        self.play(
            Create(quick_static_group),
            Create(cell_1),
            Create(cell_5),
            FadeIn(quick_pointers),
            FadeIn(quick_stats_group),
            run_time=2.0,
        )
        self.play(
            MoveAlongPath(cell_1, arc_1),
            MoveAlongPath(cell_5, arc_2),
            Transform(quick_writes_lbl, quick_writes_final),
            run_time=2.5,
            rate_func=smooth,
        )
        self.play(FadeIn(badge_ratio, scale=1.1), run_time=2.0)
        self.play(
            Circumscribe(
                badge_ratio, color=STYLE["accent_highlight"], stroke_width=2.5
            ),
            run_time=1.5,
        )
        self.wait(2.0)

        # ---------------------------------------------------------
        # Beat 4: Architectural Law & Transition Bridge (30.00s - 38.00s)
        # Comparing is Cheap / Moving Physical Bytes is Expensive
        # ---------------------------------------------------------
        box_takeaway_top = RoundedRectangle(
            width=11.2,
            height=1.35,
            corner_radius=0.12,
            stroke_color=CYAN,
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.75,
        ).move_to(UP * 1.0)
        txt_tk_top_title = Text(
            "COMPARING NUMBERS IS CHEAP", font_size=21, color=CYAN, weight=BOLD
        )
        txt_tk_top_sub = Text(
            "ALU Registers  •  1 Clock Cycle (~0.3 ns)",
            font_size=18,
            color=INK,
        )
        card_takeaway_top = (
            VGroup(box_takeaway_top, txt_tk_top_title, txt_tk_top_sub)
            .arrange(DOWN, buff=0.12)
            .move_to(UP * 1.0)
        )

        box_takeaway_bot = RoundedRectangle(
            width=11.2,
            height=1.35,
            corner_radius=0.12,
            stroke_color=RED,
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.75,
        ).move_to(DOWN * 0.7)
        txt_tk_bot_title = Text(
            "MOVING BYTES IS EXPENSIVE", font_size=21, color=RED, weight=BOLD
        )
        txt_tk_bot_sub = Text(
            "DRAM Memory Bus  •  40–100 Cycles Latency",
            font_size=18,
            color=AMBER,
        )
        card_takeaway_bottom = (
            VGroup(box_takeaway_bot, txt_tk_bot_title, txt_tk_bot_sub)
            .arrange(DOWN, buff=0.12)
            .move_to(DOWN * 0.7)
        )

        # Warning Cliffhanger Ribbon
        warning_box = RoundedRectangle(
            width=8.6,
            height=0.7,
            corner_radius=0.1,
            fill_color="#EF4444",
            fill_opacity=0.2,
            stroke_color=RED,
            stroke_width=1.5,
        )
        warning_txt = Text(
            "NEXT: QUICKSORT'S CATASTROPHIC WEAKNESS",
            font_size=18,
            color=RED,
            weight=BOLD,
        )
        warning_bar = (
            VGroup(warning_box, warning_txt)
            .arrange(ORIGIN)
            .move_to(DOWN * 2.3)
        )

        # Execution of Beat 4 (Total: 8.00s)
        self.play(
            FadeOut(split_group),
            FadeIn(card_takeaway_top, shift=DOWN * 0.2),
            FadeIn(card_takeaway_bottom, shift=UP * 0.2),
            run_time=2.0,
        )
        self.wait(0.5)
        self.play(
            Indicate(
                card_takeaway_bottom,
                color=STYLE["accent_negative"],
                scale_factor=1.03,
            ),
            run_time=1.8,
        )
        self.wait(1.0)
        self.play(
            Circumscribe(
                card_takeaway_top,
                color=STYLE["accent_primary"],
                stroke_width=2.0,
            ),
            run_time=1.2,
        )
        self.play(FadeIn(warning_bar, shift=UP * 0.2), run_time=1.0)
        self.wait(0.5)

        # Total cumulative duration = exactly 38.00 seconds.
