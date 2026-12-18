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
        "background": "#0E141B",
        "primary_ink": "#F8FAFC",
        "secondary_ink": "#94A3B8",
        "grid_muted": "#1E293B",
        "accent_primary": "#38BDF8",
        "accent_positive": "#10B981",
        "accent_negative": "#FB7185",
        "accent_highlight": "#FBBF24",
        "sizes": {"title": 44, "label": 30, "annotation": 26, "hero_number": 56},
    }


class Scene03(Scene):
    def construct(self):
        style = load_style()
        self.camera.background_color = style["background"]

        bg_col = style["background"]
        ink_primary = style["primary_ink"]
        ink_muted = style["secondary_ink"]
        accent_blue = style["accent_primary"]
        accent_gold = style["accent_highlight"]
        accent_rose = style["accent_negative"]

        # =========================================================================
        # BEAT 1: Subtle Opening Transition (165.88s -> 171.74s, duration: 5.86s)
        # =========================================================================
        center_axis = Line(
            start=LEFT * 5.0 + DOWN * 1.8,
            end=RIGHT * 5.0 + DOWN * 1.8,
            color=ink_muted,
            stroke_width=1.5,
            stroke_opacity=0.25,
        )

        self.wait(1.00)
        self.play(FadeIn(center_axis), run_time=1.50)
        self.wait(1.50)
        self.play(center_axis.animate.set_opacity(0.45), run_time=1.00)
        self.wait(0.86)

        # =========================================================================
        # BEAT 2: Two Spaces Emerge (171.74s -> 176.90s, duration: 5.16s)
        # =========================================================================
        # Left and right anchor reference markers (clean dots, zero boxes)
        zone_a_cue = Dot(point=LEFT * 3.2 + UP * 0.6, radius=0.06, color=ink_muted)
        zone_b_cue = Dot(point=RIGHT * 3.2 + UP * 0.6, radius=0.06, color=ink_muted)

        num_90_preview = Text("90", font_size=46, color=ink_muted).move_to(
            LEFT * 3.2 + UP * 2.3
        )
        num_10_preview = Text("10", font_size=46, color=ink_muted).move_to(
            RIGHT * 3.2 + UP * 2.3
        )

        self.play(FadeIn(zone_a_cue), FadeIn(zone_b_cue), run_time=1.40)
        self.wait(1.60)
        self.play(FadeIn(num_90_preview), FadeIn(num_10_preview), run_time=1.20)
        self.wait(0.96)

        # =========================================================================
        # BEAT 3: Classrooms Populate: 90 vs 10 Students (176.90s -> 181.74s, 4.84s)
        # =========================================================================
        # 90 Dots Grid: 10 columns x 9 rows centered at (-3.2, 0.6)
        dots_90_list = []
        for row in range(9):
            for col in range(10):
                x = -3.2 - 1.26 + col * 0.28
                y = 0.6 - 1.12 + row * 0.28
                dots_90_list.append(
                    Dot(point=[x, y, 0], radius=0.055, color=accent_blue)
                )
        dots_90 = VGroup(*dots_90_list)

        # 10 Dots Grid: 5 columns x 2 rows centered at (3.2, 0.6)
        dots_10_list = []
        for row in range(2):
            for col in range(5):
                x = 3.2 - 0.56 + col * 0.28
                y = 0.6 - 0.14 + row * 0.28
                dots_10_list.append(
                    Dot(point=[x, y, 0], radius=0.055, color=accent_blue)
                )
        dots_10 = VGroup(*dots_10_list)

        num_90 = Text("90", font_size=52, color=accent_blue).move_to(
            LEFT * 3.2 + UP * 2.3
        )
        num_10 = Text("10", font_size=52, color=accent_blue).move_to(
            RIGHT * 3.2 + UP * 2.3
        )

        # Sub-beat 3A: 90 students in the big hall (2.44s)
        self.play(
            LaggedStart(
                *[FadeIn(d, scale=0.5) for d in dots_90],
                lag_ratio=0.01,
            ),
            ReplacementTransform(num_90_preview, num_90),
            FadeOut(zone_a_cue),
            run_time=2.00,
        )
        self.wait(0.44)

        # Sub-beat 3B: 10 students in the small room (2.40s)
        self.play(
            LaggedStart(
                *[FadeIn(d, scale=0.5) for d in dots_10],
                lag_ratio=0.04,
            ),
            ReplacementTransform(num_10_preview, num_10),
            FadeOut(zone_b_cue),
            run_time=1.80,
        )
        self.wait(0.60)

        # =========================================================================
        # BEAT 4: College Average = 50 (181.74s -> 185.92s, duration: 4.18s)
        # =========================================================================
        number_line = Line(
            start=LEFT * 4.0 + DOWN * 1.8,
            end=RIGHT * 4.0 + DOWN * 1.8,
            color=ink_muted,
            stroke_width=2.5,
        )

        # Subtle tick marks at 0, 50, 100
        tick_0 = Line(
            start=LEFT * 4.0 + DOWN * 1.9,
            end=LEFT * 4.0 + DOWN * 1.7,
            color=ink_muted,
            stroke_width=2,
        )
        tick_50 = Line(
            start=DOWN * 1.9,
            end=DOWN * 1.7,
            color=ink_muted,
            stroke_width=2,
        )
        tick_100 = Line(
            start=RIGHT * 4.0 + DOWN * 1.9,
            end=RIGHT * 4.0 + DOWN * 1.7,
            color=ink_muted,
            stroke_width=2,
        )

        lbl_0 = Text("0", font_size=22, color=ink_muted).move_to(
            LEFT * 4.0 + DOWN * 2.2
        )
        lbl_100 = Text("100", font_size=22, color=ink_muted).move_to(
            RIGHT * 4.0 + DOWN * 2.2
        )

        line_ticks_group = VGroup(tick_0, tick_50, tick_100, lbl_0, lbl_100)

        # College Average Marker at 50
        marker_50 = Dot(point=DOWN * 1.8, radius=0.12, color=accent_blue)
        label_50 = Text("50", font_size=38, color=accent_blue).move_to(
            DOWN * 1.25
        )

        self.play(
            Create(number_line),
            FadeIn(line_ticks_group),
            FadeOut(center_axis),
            run_time=1.40,
        )
        self.play(
            FadeIn(marker_50, shift=DOWN * 0.25),
            FadeIn(label_50),
            run_time=1.40,
        )
        self.wait(1.38)

        # =========================================================================
        # BEAT 5: Student Experience = 82 (185.92s -> 197.64s, duration: 11.72s)
        # =========================================================================
        # 90 out of 100 students are sitting in the 90 room -> glow in gold
        self.play(
            dots_90.animate.set_color(accent_gold),
            num_90.animate.set_color(accent_gold),
            run_time=2.00,
        )
        self.play(dots_90.animate.scale(1.10), run_time=1.00)
        self.play(dots_90.animate.scale(1 / 1.10), run_time=1.00)
        self.wait(2.54)

        # Experienced student average: (90*90 + 10*10) / 100 = 82
        # Position on scale: x = -4.0 + 8.0 * 0.82 = 2.56
        marker_82 = Dot(point=RIGHT * 2.56 + DOWN * 1.8, radius=0.13, color=accent_gold)
        label_82 = Text("82", font_size=42, color=accent_gold).move_to(
            RIGHT * 2.56 + DOWN * 1.25
        )

        self.play(
            TransformFromCopy(marker_50, marker_82),
            FadeIn(label_82),
            run_time=2.00,
        )
        self.play(
            Indicate(label_82, color=accent_gold, scale_factor=1.15),
            run_time=1.40,
        )
        self.wait(1.78)

        # =========================================================================
        # BEAT 6: Bus Stop Timetable: 5 & 15 -> Average 10 (197.64s -> 205.68s, 8.04s)
        # =========================================================================
        classroom_group = VGroup(dots_90, dots_10, num_90, num_10)
        scale_group = VGroup(
            number_line, line_ticks_group, marker_50, label_50, marker_82, label_82
        )

        self.play(
            FadeOut(classroom_group),
            FadeOut(scale_group),
            run_time=1.20,
        )
        self.wait(1.46)

        # Bus timeline: Alternating 5 min and 15 min intervals drawn strictly to scale
        # 40 total minutes mapped across 9.6 units -> 0.24 units/minute
        # Int 1: 5 min  (len 1.20) -> [-4.8, -3.6]
        # Int 2: 15 min (len 3.60) -> [-3.6,  0.0]
        # Int 3: 5 min  (len 1.20) -> [ 0.0,  1.2]
        # Int 4: 15 min (len 3.60) -> [ 1.2,  4.8]
        y_bus = -0.4

        bus_seg_5_a = Line(
            start=LEFT * 4.8 + UP * y_bus,
            end=LEFT * 3.6 + UP * y_bus,
            color=ink_muted,
            stroke_width=3,
        )
        bus_seg_15_a = Line(
            start=LEFT * 3.6 + UP * y_bus,
            end=RIGHT * 0.0 + UP * y_bus,
            color=ink_muted,
            stroke_width=3,
        )
        bus_seg_5_b = Line(
            start=RIGHT * 0.0 + UP * y_bus,
            end=RIGHT * 1.2 + UP * y_bus,
            color=ink_muted,
            stroke_width=3,
        )
        bus_seg_15_b = Line(
            start=RIGHT * 1.2 + UP * y_bus,
            end=RIGHT * 4.8 + UP * y_bus,
            color=ink_muted,
            stroke_width=3,
        )

        b_ticks = VGroup(
            Line(LEFT * 4.8 + UP * (y_bus - 0.15), LEFT * 4.8 + UP * (y_bus + 0.15), color=ink_muted, stroke_width=2),
            Line(LEFT * 3.6 + UP * (y_bus - 0.15), LEFT * 3.6 + UP * (y_bus + 0.15), color=ink_muted, stroke_width=2),
            Line(UP * (y_bus - 0.15), UP * (y_bus + 0.15), color=ink_muted, stroke_width=2),
            Line(RIGHT * 1.2 + UP * (y_bus - 0.15), RIGHT * 1.2 + UP * (y_bus + 0.15), color=ink_muted, stroke_width=2),
            Line(RIGHT * 4.8 + UP * (y_bus - 0.15), RIGHT * 4.8 + UP * (y_bus + 0.15), color=ink_muted, stroke_width=2),
        )

        lbl_b_5_a = Text("5", font_size=28, color=ink_muted).move_to(
            LEFT * 4.2 + UP * (y_bus + 0.45)
        )
        lbl_b_15_a = Text("15", font_size=36, color=accent_gold).move_to(
            LEFT * 1.8 + UP * (y_bus + 0.45)
        )
        lbl_b_5_b = Text("5", font_size=28, color=ink_muted).move_to(
            RIGHT * 0.6 + UP * (y_bus + 0.45)
        )
        lbl_b_15_b = Text("15", font_size=36, color=accent_gold).move_to(
            RIGHT * 3.0 + UP * (y_bus + 0.45)
        )

        bus_line_group = VGroup(
            bus_seg_5_a, bus_seg_15_a, bus_seg_5_b, bus_seg_15_b, b_ticks
        )
        bus_labels_group = VGroup(lbl_b_5_a, lbl_b_15_a, lbl_b_5_b, lbl_b_15_b)

        # Timetable average = 10
        avg_10_label = Text("10", font_size=46, color=accent_blue).move_to(
            UP * 1.7
        )

        self.play(
            Create(bus_line_group),
            FadeIn(bus_labels_group),
            run_time=2.20,
        )
        self.wait(1.24)
        self.play(FadeIn(avg_10_label, shift=DOWN * 0.2), run_time=1.00)
        self.wait(0.94)

        # =========================================================================
        # BEAT 7: Random Arrivals Trap in 15-Min Gap (205.68s -> 214.84s, 9.16s)
        # =========================================================================
        # 15-minute segments widen and highlight
        self.play(
            bus_seg_15_a.animate.set_color(accent_gold).set_stroke(width=5.5),
            bus_seg_15_b.animate.set_color(accent_gold).set_stroke(width=5.5),
            run_time=1.60,
        )
        self.wait(2.12)

        # 4 random arrivals drop from above onto the timeline:
        # 3 fall squarely into the long 15-min intervals, only 1 into a 5-min interval!
        p1 = Dot(point=LEFT * 2.4 + UP * y_bus, radius=0.11, color=accent_rose)
        p2 = Dot(point=LEFT * 1.0 + UP * y_bus, radius=0.11, color=accent_rose)
        p3 = Dot(point=RIGHT * 0.6 + UP * y_bus, radius=0.11, color=accent_blue)
        p4 = Dot(point=RIGHT * 2.8 + UP * y_bus, radius=0.11, color=accent_rose)

        arrival_dots = [p1, p2, p3, p4]
        trapped_group = VGroup(p1, p2, p4)

        self.play(
            LaggedStart(
                *[FadeIn(p, shift=DOWN * 1.8) for p in arrival_dots],
                lag_ratio=0.22,
            ),
            run_time=1.80,
        )
        self.wait(0.40)

        # Emphasize the trapped arrivals inside the long intervals
        self.play(
            Indicate(trapped_group, color=accent_rose, scale_factor=1.25),
            run_time=1.50,
        )
        self.wait(1.74)
