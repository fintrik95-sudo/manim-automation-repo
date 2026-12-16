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
        "accent_positive": "#34D399",
        "accent_negative": "#F87171",
        "accent_highlight": "#FBBF24",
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
        GREEN = STYLE["accent_positive"]  # MergeSort / Cache hits (bright mint)
        RED = STYLE["accent_negative"]  # Memory penalty / Writes (bright coral)
        AMBER = STYLE["accent_highlight"]  # Hardware bus / Takeaways

        # ---------------------------------------------------------
        # Persistent Screen Anchor: Title Header
        # ---------------------------------------------------------
        title = Text(
            "DATA MOVEMENT: THE TRUE COST",
            font_size=26,
            weight=BOLD,
            color=INK,
        ).to_edge(UP, buff=0.30)
        title_line = Line(
            LEFT * 5.8, RIGHT * 5.8, stroke_color=GRID, stroke_width=1.5
        ).next_to(title, DOWN, buff=0.12)

        # ---------------------------------------------------------
        # Beat 1: Hardware Latency Gap (0.00s - 10.50s)
        # Register Compare (~1 cycle) vs RAM Write (40-100 cycles)
        # ---------------------------------------------------------
        # Top Card: Register Comparison
        box_reg = RoundedRectangle(
            width=10.6,
            height=1.45,
            corner_radius=0.15,
            stroke_color=CYAN,
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.85,
        ).move_to(UP * 1.35)

        reg_title = Text(
            "CPU REGISTERS: LOCAL LOGIC", font_size=18, color=CYAN, weight=BOLD
        ).move_to(box_reg.get_corner(UL) + RIGHT * 2.6 + DOWN * 0.28)

        r1_box = RoundedRectangle(
            width=1.2,
            height=0.5,
            corner_radius=0.08,
            stroke_color=CYAN,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        r1_txt = Text("R1: 42", font_size=16, color=INK)
        cmp_sym = Text("<", font_size=19, color=AMBER, weight=BOLD)
        r2_box = RoundedRectangle(
            width=1.2,
            height=0.5,
            corner_radius=0.08,
            stroke_color=CYAN,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        r2_txt = Text("R2: 87", font_size=16, color=INK)
        reg_cells = (
            VGroup(
                VGroup(r1_box, r1_txt), cmp_sym, VGroup(r2_box, r2_txt)
            )
            .arrange(RIGHT, buff=0.20)
            .move_to(box_reg.get_center() + LEFT * 2.2 + DOWN * 0.10)
        )

        pill_reg = RoundedRectangle(
            width=4.4,
            height=0.6,
            corner_radius=0.1,
            stroke_color=GREEN,
            stroke_width=1.5,
            fill_color="#10B981",
            fill_opacity=0.18,
        ).move_to(box_reg.get_center() + RIGHT * 2.6 + DOWN * 0.10)
        txt_reg_metric = Text(
            "1 Clock Cycle (~0.3 ns)", font_size=18, color=GREEN, weight=BOLD
        ).move_to(pill_reg.get_center())
        reg_group = VGroup(reg_title, reg_cells, pill_reg, txt_reg_metric)

        # Bottom Card: Memory Bus Write
        box_mem = RoundedRectangle(
            width=10.6,
            height=1.45,
            corner_radius=0.15,
            stroke_color=RED,
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.85,
        ).move_to(DOWN * 0.65)

        mem_title = Text(
            "MEMORY BUS: PHYSICAL WRITES",
            font_size=18,
            color=RED,
            weight=BOLD,
        ).move_to(box_mem.get_corner(UL) + RIGHT * 2.8 + DOWN * 0.28)

        cpu_box = RoundedRectangle(
            width=1.2,
            height=0.5,
            corner_radius=0.08,
            stroke_color=MUTED,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        cpu_txt = Text("CPU", font_size=16, color=INK)
        bus_arr = Arrow(
            start=LEFT * 0.5,
            end=RIGHT * 0.5,
            color=AMBER,
            stroke_width=2.5,
            max_tip_length_to_length_ratio=0.25,
        )
        bus_lbl = Text("Bus", font_size=14, color=AMBER).next_to(
            bus_arr, UP, buff=0.04
        )
        dram_box = RoundedRectangle(
            width=1.2,
            height=0.5,
            corner_radius=0.08,
            stroke_color=RED,
            stroke_width=1.2,
            fill_color=GRID,
            fill_opacity=0.8,
        )
        dram_txt = Text("DRAM", font_size=16, color=RED)
        bus_cells = (
            VGroup(
                VGroup(cpu_box, cpu_txt),
                VGroup(bus_arr, bus_lbl),
                VGroup(dram_box, dram_txt),
            )
            .arrange(RIGHT, buff=0.18)
            .move_to(box_mem.get_center() + LEFT * 2.2 + DOWN * 0.10)
        )

        pill_mem = RoundedRectangle(
            width=4.4,
            height=0.6,
            corner_radius=0.1,
            stroke_color=RED,
            stroke_width=1.5,
            fill_color="#EF4444",
            fill_opacity=0.18,
        ).move_to(box_mem.get_center() + RIGHT * 2.6 + DOWN * 0.10)
        txt_mem_metric = Text(
            "40–100 Clock Cycles", font_size=18, color=RED, weight=BOLD
        ).move_to(pill_mem.get_center())
        mem_group = VGroup(mem_title, bus_cells, pill_mem, txt_mem_metric)

        hardware_cards = VGroup(box_reg, reg_group, box_mem, mem_group)

        # Execution of Beat 1 (Total: 10.50s)
        self.play(
            FadeIn(title, shift=DOWN * 0.2),
            Create(title_line),
            run_time=1.0,
        )
        self.play(
            FadeIn(box_reg, shift=UP * 0.2),
            FadeIn(reg_group),
            run_time=1.4,
        )
        self.wait(1.4)
        self.play(
            FadeIn(box_mem, shift=UP * 0.2),
            FadeIn(mem_group),
            run_time=1.6,
        )
        self.play(
            Indicate(
                pill_mem, color=RED, scale_factor=1.05
            ),
            run_time=1.2,
        )
        self.wait(1.9)
        self.play(FadeOut(hardware_cards), run_time=2.0)

        # ---------------------------------------------------------
        # Beat 2: Merge Sort Buffer Streaming (10.50s - 20.00s)
        # ---------------------------------------------------------
        divider = DashedLine(
            UP * 2.3,
            DOWN * 1.5,
            dash_length=0.15,
            dashed_ratio=0.5,
            stroke_color=GRID,
            stroke_width=1.5,
        )

        # Left Card (Merge Sort)
        card_merge = RoundedRectangle(
            width=5.6,
            height=3.4,
            corner_radius=0.15,
            stroke_color=GREEN,
            stroke_width=1.2,
            fill_color="#0F172A",
            fill_opacity=0.5,
        ).move_to(LEFT * 3.3 + UP * 0.05)

        header_merge = Text(
            "Merge Sort", font_size=21, color=GREEN, weight=BOLD
        ).move_to(LEFT * 3.3 + UP * 1.40)
        sub_merge = Text(
            "Auxiliary Buffer Required", font_size=14, color=MUTED
        ).next_to(header_merge, DOWN, buff=0.06)
        header_merge_group = VGroup(header_merge, sub_merge)

        # Right Card (QuickSort)
        card_quick = RoundedRectangle(
            width=5.6,
            height=3.4,
            corner_radius=0.15,
            stroke_color=CYAN,
            stroke_width=1.2,
            fill_color="#0F172A",
            fill_opacity=0.5,
        ).move_to(RIGHT * 3.3 + UP * 0.05)

        header_quick = Text(
            "QuickSort (Hoare)", font_size=21, color=CYAN, weight=BOLD
        ).move_to(RIGHT * 3.3 + UP * 1.40)
        sub_quick = Text(
            "In-Place Pointer Swapping", font_size=14, color=MUTED
        ).next_to(header_quick, DOWN, buff=0.06)
        header_quick_group = VGroup(header_quick, sub_quick)

        # Merge Sort Arrays
        merge_array_top = (
            VGroup(
                *[
                    RoundedRectangle(
                        width=0.70,
                        height=0.38,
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
            .move_to(LEFT * 3.3 + UP * 0.50)
        )
        lbl_merge_top = Text(
            "Primary Array (4 MB)", font_size=13, color=INK
        ).next_to(merge_array_top, UP, buff=0.06)

        merge_array_bot = (
            VGroup(
                *[
                    RoundedRectangle(
                        width=0.70,
                        height=0.38,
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
            .move_to(LEFT * 3.3 + DOWN * 0.30)
        )
        lbl_merge_bot = Text(
            "Auxiliary Buffer (+4 MB)", font_size=13, color=RED
        ).next_to(merge_array_bot, DOWN, buff=0.06)
        merge_labels = VGroup(lbl_merge_top, lbl_merge_bot)

        # Merge Write Arrows
        arr_down = Arrow(
            start=LEFT * 4.15 + UP * 0.25,
            end=LEFT * 4.15 + DOWN * 0.10,
            color=RED,
            stroke_width=2.0,
            max_tip_length_to_length_ratio=0.25,
        )
        lbl_down = Text("Write", font_size=12, color=RED).next_to(
            arr_down, LEFT, buff=0.05
        )
        arr_up = Arrow(
            start=LEFT * 2.45 + DOWN * 0.10,
            end=LEFT * 2.45 + UP * 0.25,
            color=RED,
            stroke_width=2.0,
            max_tip_length_to_length_ratio=0.25,
        )
        lbl_up = Text("Copy", font_size=12, color=RED).next_to(
            arr_up, RIGHT, buff=0.05
        )
        merge_arrows = VGroup(arr_down, lbl_down, arr_up, lbl_up)

        txt_levels = Text(
            "20 Recursion Levels", font_size=15, color=AMBER, weight=BOLD
        ).move_to(LEFT * 3.3 + DOWN * 0.88)
        merge_stats = VGroup(txt_levels)

        badge_merge = VGroup(
            RoundedRectangle(
                width=4.4,
                height=0.48,
                corner_radius=0.08,
                fill_color="#EF4444",
                fill_opacity=0.2,
                stroke_color=RED,
                stroke_width=1.5,
            ),
            Text("20M – 40M RAM Writes", font_size=16, color=RED, weight=BOLD),
        ).move_to(LEFT * 3.3 + DOWN * 1.32)

        # Execution of Beat 2 (Total: 9.50s)
        self.play(
            Create(divider),
            FadeIn(card_merge),
            FadeIn(card_quick),
            FadeIn(header_merge_group),
            FadeIn(header_quick_group),
            run_time=1.2,
        )
        self.play(
            Create(merge_array_top),
            Create(merge_array_bot),
            FadeIn(merge_labels),
            run_time=1.4,
        )
        self.play(
            Create(merge_arrows),
            FadeIn(merge_stats),
            run_time=1.4,
        )
        self.play(FadeIn(badge_merge, shift=UP * 0.1), run_time=1.0)
        self.play(
            Indicate(
                badge_merge, color=RED, scale_factor=1.04
            ),
            run_time=1.2,
        )
        self.wait(3.3)

        # ---------------------------------------------------------
        # Beat 3: QuickSort Hoare Partitioning & 4x Ratio (20.00s - 29.00s)
        # Average 4.6M Swaps (~9.2M Writes) vs ~35M Writes
        # ---------------------------------------------------------
        quick_center_x = 3.3
        quick_y = 0.40
        cell_values = [14, 85, 22, 40, 91, 18, 75]
        cell_colors = [CYAN, RED, CYAN, AMBER, CYAN, RED, CYAN]
        is_pivot = [False, False, False, True, False, False, False]
        is_valid = [True, False, True, False, True, False, True]

        quick_cells = []
        quick_ticks = []
        for i in range(7):
            cx = quick_center_x + (i - 3) * 0.64
            box = RoundedRectangle(
                width=0.56,
                height=0.46,
                corner_radius=0.06,
                fill_color=GRID,
                fill_opacity=0.85,
                stroke_color=cell_colors[i],
                stroke_width=1.2,
            )
            val = Text(
                str(cell_values[i]),
                font_size=15,
                color=cell_colors[i],
                weight=BOLD,
            )
            c_mob = VGroup(box, val).move_to([cx, quick_y, 0])
            quick_cells.append(c_mob)

            if is_valid[i]:
                tick = Text("✓", font_size=14, color=GREEN, weight=BOLD).next_to(
                    c_mob, UP, buff=0.06
                )
                quick_ticks.append(tick)
            elif is_pivot[i]:
                p_lbl = Text(
                    "Pivot", font_size=12, color=AMBER, weight=BOLD
                ).next_to(c_mob, UP, buff=0.06)
                quick_ticks.append(p_lbl)

        # Static array elements: 0, 2, 3, 4, 6 and checkmarks/pivot label
        static_indices = [0, 2, 3, 4, 6]
        quick_static_group = VGroup(
            *[quick_cells[idx] for idx in static_indices], *quick_ticks
        )

        # Swapping elements: 1 (val 85) and 5 (val 18)
        cell_1 = quick_cells[1]
        cell_5 = quick_cells[5]

        # Pointers L and R cleanly below swapping elements
        ptr_l_arr = Arrow(
            start=DOWN * 0.12,
            end=UP * 0.05,
            color=AMBER,
            stroke_width=2.0,
            max_tip_length_to_length_ratio=0.3,
        ).next_to(cell_1, DOWN, buff=0.04)
        ptr_l_txt = Text(
            "L", font_size=14, color=AMBER, weight=BOLD
        ).next_to(ptr_l_arr, DOWN, buff=0.02)
        ptr_l = VGroup(ptr_l_arr, ptr_l_txt)

        ptr_r_arr = Arrow(
            start=DOWN * 0.12,
            end=UP * 0.05,
            color=AMBER,
            stroke_width=2.0,
            max_tip_length_to_length_ratio=0.3,
        ).next_to(cell_5, DOWN, buff=0.04)
        ptr_r_txt = Text(
            "R", font_size=14, color=AMBER, weight=BOLD
        ).next_to(ptr_r_arr, DOWN, buff=0.02)
        ptr_r = VGroup(ptr_r_arr, ptr_r_txt)
        quick_pointers = VGroup(ptr_l, ptr_r)

        # Clean non-colliding curved paths for swapping elements:
        # cell_1 (left) travels UP and OVER the array
        # cell_5 (right) travels DOWN and UNDER pointers
        pos_1 = cell_1.get_center()
        pos_5 = cell_5.get_center()

        path_1 = VMobject()
        path_1.set_points_smoothly([
            pos_1,
            pos_1 + UP * 0.65 + RIGHT * 0.3,
            pos_5 + UP * 0.65 + LEFT * 0.3,
            pos_5,
        ])

        path_2 = VMobject()
        path_2.set_points_smoothly([
            pos_5,
            pos_5 + DOWN * 0.55 + LEFT * 0.3,
            pos_1 + DOWN * 0.55 + RIGHT * 0.3,
            pos_1,
        ])

        # QuickSort Stats Labels (spaced comfortably inside the panel)
        txt_skip = Text(
            "Skips Valid Elements", font_size=15, color=GREEN, weight=BOLD
        ).move_to(RIGHT * 3.3 + DOWN * 0.48)
        txt_swaps = Text(
            "Average: 4.6M Swaps", font_size=15, color=CYAN, weight=BOLD
        ).move_to(RIGHT * 3.3 + DOWN * 0.88)
        txt_writes = Text(
            "~9.2M Total Writes", font_size=15, color=CYAN, weight=BOLD
        ).move_to(RIGHT * 3.3 + DOWN * 0.88)

        badge_quick = VGroup(
            RoundedRectangle(
                width=4.4,
                height=0.48,
                corner_radius=0.08,
                fill_color="#38BDF8",
                fill_opacity=0.18,
                stroke_color=CYAN,
                stroke_width=1.5,
            ),
            Text("In-Place Partitions", font_size=16, color=CYAN, weight=BOLD),
        ).move_to(RIGHT * 3.3 + DOWN * 1.32)

        # Unified 4x Ratio Banner positioned cleanly BELOW both cards
        box_ratio = RoundedRectangle(
            width=10.4,
            height=0.68,
            corner_radius=0.12,
            fill_color="#0F172A",
            fill_opacity=0.95,
            stroke_color=AMBER,
            stroke_width=2.0,
        )
        txt_ratio_head = Text(
            "UP TO 4× FEWER WRITES", font_size=18, color=AMBER, weight=BOLD
        )
        txt_ratio_sub = Text(
            "(Quick: ~9.2M  vs  Merge: ~35M)", font_size=15, color=INK
        )
        ratio_content = (
            VGroup(txt_ratio_head, txt_ratio_sub)
            .arrange(RIGHT, buff=0.25)
            .move_to(box_ratio.get_center())
        )
        badge_ratio = VGroup(box_ratio, ratio_content).move_to(DOWN * 2.30)

        # Execution of Beat 3 (Total: 9.00s)
        self.play(
            Create(quick_static_group),
            Create(cell_1),
            Create(cell_5),
            FadeIn(quick_pointers),
            FadeIn(txt_skip),
            FadeIn(txt_swaps),
            FadeIn(badge_quick),
            run_time=1.2,
        )
        self.wait(0.3)
        self.play(
            MoveAlongPath(cell_1, path_1),
            MoveAlongPath(cell_5, path_2),
            run_time=1.8,
            rate_func=easeInOut,
        )
        self.play(FadeOut(txt_swaps), run_time=0.2)
        self.play(FadeIn(txt_writes, shift=UP * 0.05), run_time=0.4)
        self.play(
            FadeOut(badge_merge),
            FadeOut(badge_quick),
            FadeIn(badge_ratio, shift=UP * 0.1),
            run_time=1.0,
        )
        self.play(
            Circumscribe(
                badge_ratio, color=AMBER, stroke_width=2.0
            ),
            run_time=1.4,
        )
        self.wait(2.7)

        # ---------------------------------------------------------
        # Beat 4: Architectural Law & Transition Bridge (29.00s - 38.00s)
        # Clean wipe of panels, then show hardware takeaways
        # ---------------------------------------------------------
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
            quick_static_group,
            cell_1,
            cell_5,
            quick_pointers,
            txt_skip,
            txt_writes,
            badge_ratio,
        )

        def make_takeaway_card(
            width, height, stroke_color, title_text, title_color, sub_text, sub_color
        ):
            box = RoundedRectangle(
                width=width,
                height=height,
                corner_radius=0.15,
                stroke_color=stroke_color,
                stroke_width=1.5,
                fill_color="#0F172A",
                fill_opacity=0.95,
            )
            c_title = Text(
                title_text, font_size=20, color=title_color, weight=BOLD
            )
            c_sub = Text(sub_text, font_size=16, color=sub_color)
            content = VGroup(c_title, c_sub).arrange(DOWN, buff=0.10)
            content.move_to(box.get_center())
            return VGroup(box, content)

        card_takeaway_top = make_takeaway_card(
            width=10.4,
            height=1.35,
            stroke_color=CYAN,
            title_text="COMPARING NUMBERS IS CHEAP",
            title_color=CYAN,
            sub_text="ALU Registers  •  1 Clock Cycle (~0.3 ns)",
            sub_color=INK,
        ).move_to(UP * 1.20)

        card_takeaway_bottom = make_takeaway_card(
            width=10.4,
            height=1.35,
            stroke_color=RED,
            title_text="MOVING BYTES IS EXPENSIVE",
            title_color=RED,
            sub_text="DRAM Memory Bus  •  40–100 Cycles Latency",
            sub_color=AMBER,
        ).move_to(DOWN * 0.35)

        # Warning Cliffhanger Ribbon with high visual contrast
        warning_box = RoundedRectangle(
            width=9.6,
            height=0.65,
            corner_radius=0.1,
            fill_color="#450A0A",
            fill_opacity=0.85,
            stroke_color=RED,
            stroke_width=1.5,
        )
        warning_txt = Text(
            "NEXT: QUICKSORT'S CATASTROPHIC WEAKNESS",
            font_size=17,
            color=INK,
            weight=BOLD,
        )
        warning_txt.move_to(warning_box.get_center())
        warning_bar = VGroup(warning_box, warning_txt).move_to(DOWN * 1.85)

        # Execution of Beat 4 (Total: 9.00s)
        self.play(FadeOut(split_group), run_time=0.6)
        self.play(
            FadeIn(card_takeaway_top, shift=DOWN * 0.10),
            FadeIn(card_takeaway_bottom, shift=UP * 0.10),
            run_time=0.8,
        )
        self.wait(0.8)
        self.play(
            Indicate(
                card_takeaway_bottom,
                color=RED,
                scale_factor=1.03,
            ),
            run_time=1.2,
        )
        self.wait(0.6)
        self.play(
            Circumscribe(
                card_takeaway_top,
                color=CYAN,
                stroke_width=2.0,
            ),
            run_time=1.2,
        )
        self.wait(0.4)
        self.play(FadeIn(warning_bar, shift=UP * 0.10), run_time=0.8)
        self.wait(2.6)

        # Total cumulative duration = exactly 38.00 seconds.
