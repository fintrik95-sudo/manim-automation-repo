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

        ink_primary = style["primary_ink"]
        ink_muted = style["secondary_ink"]
        accent_blue = style["accent_primary"]
        accent_gold = style["accent_highlight"]
        accent_rose = style["accent_negative"]

        # =========================================================================
        # BEAT 1: Subtle Opening (Intro)
        # =========================================================================
        title = Text("औसत का असली सच", font="Lohit Devanagari", font_size=36, color=ink_primary).to_edge(UP, buff=1.0)
        center_axis = Line(
            start=LEFT * 5.0 + DOWN * 1.8,
            end=RIGHT * 5.0 + DOWN * 1.8,
            color=ink_muted,
            stroke_width=1.5,
            stroke_opacity=0.25,
        )

        self.play(Write(title), run_time=2.0)
        self.play(FadeIn(center_axis), run_time=1.5)
        self.wait(5.0)  # Extended wait
        self.play(FadeOut(title), center_axis.animate.set_opacity(0.45), run_time=1.0)
        self.wait(2.5)  # Extended wait

        # =========================================================================
        # BEAT 2: Two Spaces Emerge
        # =========================================================================
        label_big = Text("बड़ी क्लास", font="Lohit Devanagari", font_size=28, color=ink_muted).move_to(LEFT * 3.2 + UP * 2.3)
        label_small = Text("छोटी क्लास", font="Lohit Devanagari", font_size=28, color=ink_muted).move_to(RIGHT * 3.2 + UP * 2.3)
        
        zone_a_cue = Dot(point=LEFT * 3.2 + UP * 0.6, radius=0.06, color=ink_muted)
        zone_b_cue = Dot(point=RIGHT * 3.2 + UP * 0.6, radius=0.06, color=ink_muted)

        num_90_preview = Text("90", font_size=42, color=ink_muted).next_to(label_big, DOWN, buff=0.2)
        num_10_preview = Text("10", font_size=42, color=ink_muted).next_to(label_small, DOWN, buff=0.2)

        self.play(FadeIn(zone_a_cue), FadeIn(zone_b_cue), FadeIn(label_big), FadeIn(label_small), run_time=1.5)
        self.wait(4.0)  # Extended wait
        self.play(FadeIn(num_90_preview), FadeIn(num_10_preview), run_time=1.5)
        self.wait(2.5)  # Extended wait

        # =========================================================================
        # BEAT 3: Classrooms Populate
        # =========================================================================
        dots_90_list = [Dot(point=[-3.2 - 1.26 + (col % 10) * 0.28, 0.6 - 1.12 + (col // 10) * 0.28, 0], radius=0.055, color=accent_blue) for col in range(90)]
        dots_90 = VGroup(*dots_90_list)

        dots_10_list = [Dot(point=[3.2 - 0.56 + (col % 5) * 0.28, 0.6 - 0.14 + (col // 5) * 0.28, 0], radius=0.055, color=accent_blue) for col in range(10)]
        dots_10 = VGroup(*dots_10_list)

        num_90 = Text("90", font_size=48, color=accent_blue).move_to(num_90_preview)
        num_10 = Text("10", font_size=48, color=accent_blue).move_to(num_10_preview)

        self.play(
            LaggedStart(*[FadeIn(d, scale=0.5) for d in dots_90], lag_ratio=0.01),
            ReplacementTransform(num_90_preview, num_90),
            FadeOut(zone_a_cue),
            run_time=3.0,
        )
        self.wait(4.0)  # Extended wait

        self.play(
            LaggedStart(*[FadeIn(d, scale=0.5) for d in dots_10], lag_ratio=0.04),
            ReplacementTransform(num_10_preview, num_10),
            FadeOut(zone_b_cue),
            run_time=2.5,
        )
        self.wait(4.0)  # Extended wait

        # =========================================================================
        # BEAT 4: College Average
        # =========================================================================
        number_line = Line(start=LEFT * 4.0 + DOWN * 1.8, end=RIGHT * 4.0 + DOWN * 1.8, color=ink_muted, stroke_width=2.5)
        lbl_avg_text = Text("क्लास का औसत", font="Lohit Devanagari", font_size=28, color=ink_muted).move_to(DOWN * 0.5)
        
        # College Average Marker at 50
        marker_50 = Dot(point=DOWN * 1.8, radius=0.12, color=accent_blue)
        label_50 = Text("50", font_size=36, color=accent_blue).next_to(marker_50, UP, buff=0.2)

        self.play(Create(number_line), FadeIn(lbl_avg_text), FadeOut(center_axis), run_time=1.5)
        self.play(FadeIn(marker_50, shift=DOWN * 0.25), FadeIn(label_50), run_time=1.5)
        self.wait(3.5)  # Extended wait

        # =========================================================================
        # BEAT 5: Experience
        # =========================================================================
        self.play(dots_90.animate.set_color(accent_gold), num_90.animate.set_color(accent_gold), run_time=1.5)
        
        marker_82 = Dot(point=RIGHT * 2.56 + DOWN * 1.8, radius=0.13, color=accent_gold)
        label_82 = Text("82", font_size=36, color=accent_gold).next_to(marker_82, UP, buff=0.2)

        self.play(TransformFromCopy(marker_50, marker_82), FadeIn(label_82), run_time=2.0)
        self.play(Indicate(label_82, color=accent_gold, scale_factor=1.2), run_time=1.5)
        self.wait(3.5)  # Extended wait

        # =========================================================================
        # BEAT 6: Bus Wait
        # =========================================================================
        classroom_group = VGroup(dots_90, dots_10, num_90, num_10, label_big, label_small)
        scale_group = VGroup(number_line, marker_50, label_50, marker_82, label_82, lbl_avg_text)

        self.play(FadeOut(classroom_group), FadeOut(scale_group), run_time=1.5) # Increased duration
        
        bus_label = Text("बस का इंतज़ार", font="Lohit Devanagari", font_size=32, color=ink_primary).to_edge(UP, buff=1.0)
        self.play(Write(bus_label), run_time=1.0)

        y_bus = -0.4
        bus_line_group = VGroup(
            Line(LEFT * 4.8 + UP * y_bus, LEFT * 3.6 + UP * y_bus, color=ink_muted, stroke_width=3),
            Line(LEFT * 3.6 + UP * y_bus, RIGHT * 0.0 + UP * y_bus, color=ink_muted, stroke_width=3),
            Line(RIGHT * 0.0 + UP * y_bus, RIGHT * 1.2 + UP * y_bus, color=ink_muted, stroke_width=3),
            Line(RIGHT * 1.2 + UP * y_bus, RIGHT * 4.8 + UP * y_bus, color=ink_muted, stroke_width=3)
        )
        
        lbl_b_15_a = Text("15", font_size=32, color=accent_gold).move_to(LEFT * 1.8 + UP * (y_bus + 0.45))
        lbl_b_15_b = Text("15", font_size=32, color=accent_gold).move_to(RIGHT * 3.0 + UP * (y_bus + 0.45))
        
        self.play(Create(bus_line_group), FadeIn(lbl_b_15_a), FadeIn(lbl_b_15_b), run_time=1.5)
        
        avg_10_label = Text("औसत: 10", font="Lohit Devanagari", font_size=36, color=accent_blue).move_to(UP * 0.5)
        self.play(FadeIn(avg_10_label), run_time=1.0)
        self.wait(4.0)  # Extended wait

        # =========================================================================
        # BEAT 7: Random Arrivals
        # =========================================================================
        p1 = Dot(point=LEFT * 2.4 + UP * y_bus, radius=0.11, color=accent_rose)
        p2 = Dot(point=LEFT * 1.0 + UP * y_bus, radius=0.11, color=accent_rose)
        p3 = Dot(point=RIGHT * 0.6 + UP * y_bus, radius=0.11, color=accent_blue)
        p4 = Dot(point=RIGHT * 2.8 + UP * y_bus, radius=0.11, color=accent_rose)

        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 1.0) for p in [p1, p2, p3, p4]], lag_ratio=0.2), run_time=1.5)
        self.play(Indicate(VGroup(p1, p2, p4), color=accent_rose, scale_factor=1.5), run_time=2.0)
        self.wait(6.5)  # Extended wait for finality
