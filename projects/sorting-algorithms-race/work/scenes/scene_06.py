from pathlib import Path
import json
from manim import *


def load_style():
    # Auto-resolves projects/<topic_name>/work/style_lock.json from work/scenes/scene_06.py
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
        "sizes": {"title": 42, "label": 28, "annotation": 20, "hero_number": 58},
    }


class Scene06(Scene):
    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        # =====================================================================
        # TOP HEADER (0.0s -> 1.0s)
        # =====================================================================
        title = Text(
            "WORKING FOOTPRINT & CACHE LOCALITY",
            font_size=24,
            weight=BOLD,
            color=STYLE["primary_ink"],
            font="sans-serif",
        ).move_to([0, 3.3, 0])

        divider = Line(
            LEFT * 6.2,
            RIGHT * 6.2,
            stroke_color=STYLE["grid_muted"],
            stroke_width=1.5,
        ).move_to([0, 2.95, 0])

        self.play(FadeIn(title), Create(divider), run_time=1.0)
        # Cumulative: 1.0s

        # =====================================================================
        # CACHE HIERARCHY TOWER (Right Side: x = 3.4)
        # =====================================================================
        cache_title = Text(
            "HARDWARE MEMORY TIERS",
            font_size=16,
            weight=BOLD,
            color=STYLE["secondary_ink"],
            font="sans-serif",
        ).move_to([3.4, 2.55, 0])

        # L1 Cache Box (32 KB, ~1 ns)
        l1_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.8,
            height=0.80,
            stroke_color=STYLE["accent_highlight"],
            stroke_width=2.0,
            fill_color="#182030",
            fill_opacity=0.85,
        ).move_to([3.4, 1.75, 0])
        l1_tag = Text(
            "L1 CACHE  •  32 KB",
            font_size=16,
            weight=BOLD,
            color=STYLE["accent_highlight"],
            font="sans-serif",
        ).move_to(l1_box.get_center() + UP * 0.18)
        l1_sub = Text(
            "Latency: ~1 ns (Peak Clock)",
            font_size=13,
            color=STYLE["secondary_ink"],
            font="sans-serif",
        ).move_to(l1_box.get_center() + DOWN * 0.18)
        l1_group = VGroup(l1_box, l1_tag, l1_sub)

        # L2 Cache Box (256 KB, ~3 ns)
        l2_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.8,
            height=0.80,
            stroke_color=STYLE["accent_primary"],
            stroke_width=2.0,
            fill_color="#141E2E",
            fill_opacity=0.85,
        ).move_to([3.4, 0.70, 0])
        l2_tag = Text(
            "L2 CACHE  •  256 KB",
            font_size=16,
            weight=BOLD,
            color=STYLE["accent_primary"],
            font="sans-serif",
        ).move_to(l2_box.get_center() + UP * 0.18)
        l2_sub = Text(
            "Latency: ~3-4 ns",
            font_size=13,
            color=STYLE["secondary_ink"],
            font="sans-serif",
        ).move_to(l2_box.get_center() + DOWN * 0.18)
        l2_group = VGroup(l2_box, l2_tag, l2_sub)

        # L3 Cache Box (8 MB, ~15 ns)
        l3_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.8,
            height=0.80,
            stroke_color=STYLE["secondary_ink"],
            stroke_width=1.5,
            fill_color="#0F172A",
            fill_opacity=0.85,
        ).move_to([3.4, -0.35, 0])
        l3_tag = Text(
            "L3 CACHE  •  8 MB (Shared)",
            font_size=16,
            weight=BOLD,
            color=STYLE["secondary_ink"],
            font="sans-serif",
        ).move_to(l3_box.get_center() + UP * 0.18)
        l3_sub = Text(
            "Latency: ~15-20 ns",
            font_size=13,
            color=STYLE["secondary_ink"],
            font="sans-serif",
        ).move_to(l3_box.get_center() + DOWN * 0.18)
        l3_group = VGroup(l3_box, l3_tag, l3_sub)

        # Main RAM Box (Distant, ~100 ns)
        ram_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.8,
            height=0.80,
            stroke_color=STYLE["accent_negative"],
            stroke_width=2.0,
            fill_color="#1F1318",
            fill_opacity=0.85,
        ).move_to([3.4, -1.40, 0])
        ram_tag = Text(
            "MAIN SYSTEM RAM",
            font_size=16,
            weight=BOLD,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to(ram_box.get_center() + UP * 0.18)
        ram_subtext = Text(
            "Latency: ~100 ns (100x Slower!)",
            font_size=13,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to(ram_box.get_center() + DOWN * 0.18)
        ram_group = VGroup(ram_box, ram_tag, ram_subtext)

        # =====================================================================
        # ACT 1: MERGESORT MEMORY FOOTPRINT (1.0s -> 9.5s)
        # =====================================================================
        # Left side: x = -3.4
        merge_header = Text(
            "MERGE SORT  (Out-of-Place)",
            font_size=18,
            weight=BOLD,
            color=STYLE["accent_positive"],
            font="sans-serif",
        ).move_to([-3.4, 2.55, 0])

        primary_box = RoundedRectangle(
            corner_radius=0.1,
            width=4.8,
            height=0.70,
            stroke_color=STYLE["accent_positive"],
            stroke_width=2.0,
            fill_color="#0F291E",
            fill_opacity=0.7,
        ).move_to([-3.4, 1.75, 0])
        primary_text = Text(
            "1M Integers (32-bit):  4 MB",
            font_size=15,
            weight=BOLD,
            color=STYLE["primary_ink"],
            font="sans-serif",
        ).move_to(primary_box.get_center())

        aux_box = RoundedRectangle(
            corner_radius=0.1,
            width=4.8,
            height=0.70,
            stroke_color=STYLE["accent_negative"],
            stroke_width=2.0,
            fill_color="#2A141A",
            fill_opacity=0.7,
        ).move_to([-3.4, 0.85, 0])
        aux_text = Text(
            "+ Auxiliary Buffer:  4 MB",
            font_size=15,
            weight=BOLD,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to(aux_box.get_center())

        total_box = RoundedRectangle(
            corner_radius=0.12,
            width=4.8,
            height=0.70,
            stroke_color=STYLE["accent_negative"],
            stroke_width=2.5,
            fill_color="#3B1218",
            fill_opacity=0.88,
        ).move_to([-3.4, -0.05, 0])
        total_text = Text(
            "TOTAL WORKING SET = 8 MB",
            font_size=16,
            weight=BOLD,
            color=STYLE["primary_ink"],
            font="sans-serif",
        ).move_to(total_box.get_center())

        # Animate MergeSort footprint introduction
        self.play(FadeIn(merge_header), Create(primary_box), Write(primary_text), run_time=1.8)
        # Cumulative: 2.8s

        self.play(FadeIn(aux_box, shift=DOWN * 0.2), Write(aux_text), run_time=1.7)
        # Cumulative: 4.5s

        self.play(Create(total_box), Write(total_text), run_time=1.5)
        # Cumulative: 6.0s

        self.play(
            LaggedStart(
                FadeIn(ram_group),
                FadeIn(l3_group),
                FadeIn(l2_group),
                FadeIn(l1_group),
                lag_ratio=0.15,
            ),
            run_time=2.2,
        )
        # Cumulative: 8.2s

        self.play(FadeIn(cache_title), run_time=0.8)
        # Cumulative: 9.0s

        self.wait(0.5)
        # Cumulative: 9.5s

        # =====================================================================
        # ACT 2: MERGESORT CACHE OVERFLOW & RAM STREAMING (9.5s -> 18.5s)
        # =====================================================================
        overflow_badge = Text(
            "Exceeds L1 & L2 Caches!",
            font_size=14,
            weight=BOLD,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to([-3.4, -0.60, 0])

        arrow_to_l3 = Arrow(
            start=[-1.0, -0.05, 0],
            end=[0.9, -0.35, 0],
            buff=0.1,
            stroke_width=3,
            color=STYLE["secondary_ink"],
        )
        arrow_to_ram = Arrow(
            start=[-1.0, -0.20, 0],
            end=[0.9, -1.40, 0],
            buff=0.1,
            stroke_width=3.5,
            color=STYLE["accent_negative"],
        )
        ram_traffic_label = Text(
            "High RAM Bus Traffic",
            font_size=13,
            weight=BOLD,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to([0.0, -0.60, 0])

        penalty_banner = RoundedRectangle(
            corner_radius=0.08,
            width=4.8,
            height=0.45,
            stroke_color=STYLE["accent_negative"],
            stroke_width=1.5,
            fill_color="#200C12",
            fill_opacity=0.9,
        ).move_to([-3.4, -1.25, 0])
        penalty_text = Text(
            "Penalty: ~100 ns Memory Latency",
            font_size=14,
            weight=BOLD,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to(penalty_banner.get_center())

        self.play(
            Indicate(total_box, color=STYLE["accent_negative"], scale_factor=1.03),
            FadeIn(overflow_badge),
            run_time=1.8,
        )
        # Cumulative: 11.3s

        self.play(
            Create(arrow_to_l3),
            Create(arrow_to_ram),
            FadeIn(ram_traffic_label),
            run_time=2.2,
        )
        # Cumulative: 13.5s

        self.play(
            ram_box.animate.set_stroke(color=STYLE["accent_negative"], width=3.5),
            Indicate(ram_subtext, color=STYLE["accent_negative"]),
            run_time=1.8,
        )
        # Cumulative: 15.3s

        self.play(
            FadeIn(penalty_banner, shift=UP * 0.15),
            FadeIn(penalty_text),
            arrow_to_ram.animate.set_stroke(opacity=0.6),
            run_time=1.7,
        )
        # Cumulative: 17.0s

        self.wait(1.5)
        # Cumulative: 18.5s

        # =====================================================================
        # ACT 3: QUICKSORT ENTERS IN-PLACE (18.5s -> 27.5s)
        # =====================================================================
        merge_all = VGroup(
            merge_header,
            primary_box,
            primary_text,
            aux_box,
            aux_text,
            total_box,
            total_text,
            overflow_badge,
            arrow_to_l3,
            arrow_to_ram,
            ram_traffic_label,
            penalty_banner,
            penalty_text,
        )

        quick_header = Text(
            "QUICKSORT  (In-Place Partition)",
            font_size=18,
            weight=BOLD,
            color=STYLE["accent_primary"],
            font="sans-serif",
        ).move_to([-3.4, 2.55, 0])

        inplace_badge = Text(
            "Zero Aux Buffer  •  Fixed 4 MB Footprint",
            font_size=13,
            weight=BOLD,
            color=STYLE["accent_positive"],
            font="sans-serif",
        ).move_to([-3.4, 2.15, 0])

        # Step 0: Initial 4 MB array
        qs_box_init = RoundedRectangle(
            corner_radius=0.1,
            width=4.8,
            height=0.65,
            stroke_color=STYLE["accent_primary"],
            stroke_width=2.0,
            fill_color="#102538",
            fill_opacity=0.7,
        ).move_to([-3.4, 1.35, 0])
        qs_text_init = Text(
            "Array:  4 MB  (1M Numbers)",
            font_size=15,
            weight=BOLD,
            color=STYLE["primary_ink"],
            font="sans-serif",
        ).move_to(qs_box_init.get_center())

        # Step 1: Split Level 1 (two 2MB chunks)
        box_l1_a = RoundedRectangle(
            corner_radius=0.08,
            width=2.3,
            height=0.65,
            stroke_color=STYLE["accent_primary"],
            stroke_width=1.8,
            fill_color="#102538",
            fill_opacity=0.7,
        ).move_to([-4.65, 1.35, 0])
        box_l1_b = RoundedRectangle(
            corner_radius=0.08,
            width=2.3,
            height=0.65,
            stroke_color=STYLE["accent_primary"],
            stroke_width=1.8,
            fill_color="#102538",
            fill_opacity=0.7,
        ).move_to([-2.15, 1.35, 0])
        qs_split_l1 = VGroup(box_l1_a, box_l1_b)
        qs_text_l1 = VGroup(
            Text("2 MB", font_size=14, color=STYLE["primary_ink"], font="sans-serif").move_to(box_l1_a.get_center()),
            Text("2 MB", font_size=14, color=STYLE["primary_ink"], font="sans-serif").move_to(box_l1_b.get_center()),
        )

        # Step 2: Split Level 2 (four 1MB chunks)
        boxes_l2 = [
            RoundedRectangle(
                corner_radius=0.06,
                width=1.1,
                height=0.65,
                stroke_color=STYLE["accent_primary"],
                stroke_width=1.5,
                fill_color="#102538",
                fill_opacity=0.7,
            ).move_to([-5.25 + i * 1.23, 1.35, 0])
            for i in range(4)
        ]
        qs_split_l2 = VGroup(*boxes_l2)
        qs_text_l2 = VGroup(
            *[
                Text("1 MB", font_size=13, color=STYLE["primary_ink"], font="sans-serif").move_to(b.get_center())
                for b in boxes_l2
            ]
        )

        partition_tag = Text(
            "Recursive Partitioning: Halves Each Level",
            font_size=14,
            color=STYLE["secondary_ink"],
            font="sans-serif",
        ).move_to([-3.4, 0.45, 0])

        self.play(
            FadeOut(merge_all),
            FadeIn(quick_header),
            Create(qs_box_init),
            Write(qs_text_init),
            run_time=2.0,
        )
        # Cumulative: 20.5s

        self.play(FadeIn(inplace_badge), run_time=1.2)
        # Cumulative: 21.7s

        self.play(
            ReplacementTransform(qs_box_init, qs_split_l1),
            ReplacementTransform(qs_text_init, qs_text_l1),
            run_time=1.8,
        )
        # Cumulative: 23.5s

        self.play(
            ReplacementTransform(qs_split_l1, qs_split_l2),
            ReplacementTransform(qs_text_l1, qs_text_l2),
            FadeIn(partition_tag),
            run_time=2.0,
        )
        # Cumulative: 25.5s

        self.wait(2.0)
        # Cumulative: 27.5s

        # =====================================================================
        # ACT 4: LEVEL 5 -> L2 CACHE RESIDENCE (27.5s -> 35.5s)
        # =====================================================================
        level5_tag = Text(
            "Level 5: Subarray Drops Below 256 KB",
            font_size=15,
            weight=BOLD,
            color=STYLE["accent_primary"],
            font="sans-serif",
        ).move_to([-3.4, 0.45, 0])

        l2_chunk_box = RoundedRectangle(
            corner_radius=0.1,
            width=3.6,
            height=0.60,
            stroke_color=STYLE["accent_primary"],
            stroke_width=2.0,
            fill_color="#183652",
            fill_opacity=0.9,
        ).move_to([-3.4, -0.30, 0])
        l2_chunk_label = Text(
            "Subarray: 125 KB",
            font_size=15,
            weight=BOLD,
            color=STYLE["primary_ink"],
            font="sans-serif",
        ).move_to(l2_chunk_box.get_center())
        l2_chunk_group = VGroup(l2_chunk_box, l2_chunk_label)

        l2_active_sub = Text(
            "✓ FITS IN L2 CACHE  (125 KB)",
            font_size=13,
            weight=BOLD,
            color=STYLE["accent_highlight"],
            font="sans-serif",
        ).move_to(l2_box.get_center() + DOWN * 0.18)

        l2_fit_callout = Text(
            "125 KB Subarray Fits Entirely in L2!",
            font_size=14,
            weight=BOLD,
            color=STYLE["accent_highlight"],
            font="sans-serif",
        ).move_to([-3.4, -0.95, 0])

        arrow_to_l2 = Arrow(
            start=[-1.5, -0.30, 0],
            end=[0.9, 0.70, 0],
            buff=0.1,
            stroke_width=3,
            color=STYLE["accent_highlight"],
        )

        self.play(
            FadeIn(l2_chunk_group, shift=RIGHT * 0.2),
            ReplacementTransform(partition_tag, level5_tag),
            run_time=1.6,
        )
        # Cumulative: 29.1s

        self.play(
            Create(arrow_to_l2),
            FadeIn(l2_fit_callout),
            run_time=1.6,
        )
        # Cumulative: 30.7s

        self.play(
            l2_box.animate.set_stroke(color=STYLE["accent_highlight"], width=3.5).set_fill("#182E44", opacity=0.88),
            Transform(l2_sub, l2_active_sub),
            run_time=1.6,
        )
        # Cumulative: 32.3s

        self.wait(3.2)
        # Cumulative: 35.5s

        # =====================================================================
        # ACT 5: LEVEL 8 -> L1 CACHE & PEAK CLOCK CYCLES (35.5s -> 44.0s)
        # =====================================================================
        level8_tag = Text(
            "Level 8: Subarray Hits 16 KB",
            font_size=15,
            weight=BOLD,
            color=YELLOW,
            font="sans-serif",
        ).move_to([-3.4, 0.45, 0])

        l1_chunk_box = RoundedRectangle(
            corner_radius=0.1,
            width=3.6,
            height=0.60,
            stroke_color=YELLOW,
            stroke_width=2.2,
            fill_color="#36250E",
            fill_opacity=0.9,
        ).move_to([-3.4, -0.30, 0])
        l1_chunk_label = Text(
            "Subarray: 16 KB",
            font_size=15,
            weight=BOLD,
            color=YELLOW,
            font="sans-serif",
        ).move_to(l1_chunk_box.get_center())
        l1_chunk_group = VGroup(l1_chunk_box, l1_chunk_label)

        l1_active_sub = Text(
            "✓ 100% L1 RESIDENT (1 ns)",
            font_size=13,
            weight=BOLD,
            color=YELLOW,
            font="sans-serif",
        ).move_to(l1_box.get_center() + DOWN * 0.18)

        l1_fit_callout = Text(
            "16 KB Fits 100% in 32 KB L1!",
            font_size=14,
            weight=BOLD,
            color=YELLOW,
            font="sans-serif",
        ).move_to([-3.4, -0.95, 0])

        arrow_to_l1 = Arrow(
            start=[-1.5, -0.30, 0],
            end=[0.9, 1.75, 0],
            buff=0.1,
            stroke_width=3,
            color=YELLOW,
        )

        # Bottom Payoff Matrix Cards (360px mobile readable: font size 22)
        bottom_box_left = RoundedRectangle(
            corner_radius=0.12,
            width=5.8,
            height=0.85,
            stroke_color=STYLE["accent_negative"],
            stroke_width=2.0,
            fill_color="#250E14",
            fill_opacity=0.95,
        ).move_to([-3.2, -2.60, 0])
        bottom_text_left = Text(
            "MergeSort: RAM Spill (~100 ns)",
            font_size=22,
            weight=BOLD,
            color=STYLE["accent_negative"],
            font="sans-serif",
        ).move_to(bottom_box_left.get_center())
        bottom_left = VGroup(bottom_box_left, bottom_text_left)

        bottom_box_right = RoundedRectangle(
            corner_radius=0.12,
            width=5.8,
            height=0.85,
            stroke_color=YELLOW,
            stroke_width=2.0,
            fill_color="#2B200A",
            fill_opacity=0.95,
        ).move_to([3.2, -2.60, 0])
        bottom_text_right = Text(
            "QuickSort: L1 Resident (~1 ns)",
            font_size=22,
            weight=BOLD,
            color=YELLOW,
            font="sans-serif",
        ).move_to(bottom_box_right.get_center())
        bottom_right = VGroup(bottom_box_right, bottom_text_right)

        bottom_payoff = VGroup(bottom_left, bottom_right)

        self.play(
            ReplacementTransform(l2_chunk_group, l1_chunk_group),
            ReplacementTransform(level5_tag, level8_tag),
            ReplacementTransform(l2_fit_callout, l1_fit_callout),
            ReplacementTransform(arrow_to_l2, arrow_to_l1),
            run_time=1.8,
        )
        # Cumulative: 37.3s

        self.play(
            l1_box.animate.set_stroke(color=YELLOW, width=4.0).set_fill("#382A10", opacity=0.9),
            l1_tag.animate.set_color(YELLOW),
            Transform(l1_sub, l1_active_sub),
            run_time=1.7,
        )
        # Cumulative: 39.0s

        self.play(FadeIn(bottom_payoff, shift=UP * 0.2), run_time=1.6)
        # Cumulative: 40.6s

        self.wait(3.4)
        # Cumulative: 44.00s (Target: 44.0s ± 0.15s)
