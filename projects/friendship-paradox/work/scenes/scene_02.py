import json
from pathlib import Path
from manim import *


def load_style():
    p = Path(__file__).resolve().parent.parent / "style_lock.json"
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


class Scene02(Scene):
    def construct(self):
        STYLE = load_style()
        self.camera.background_color = STYLE["background"]

        # ----------------------------------------------------
        # Phase 1: Hand-off setup & Network re-centering (0.00s -> 7.44s)
        # ----------------------------------------------------
        alice_pos = np.array([-3.2, 1.4, 0])
        bob_pos = np.array([-3.2, -1.4, 0])
        carol_pos = np.array([-1.1, 0.0, 0])
        dave_pos = np.array([0.9, 0.0, 0])

        alice_circle = Circle(
            radius=0.34,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(alice_pos)
        alice_num = Text("2", font_size=28, weight=BOLD, color=STYLE["primary_ink"]).move_to(
            alice_pos
        )
        alice_label = Text("Alice", font_size=24, color=STYLE["secondary_ink"]).next_to(
            alice_circle, LEFT, buff=0.3
        )

        bob_circle = Circle(
            radius=0.34,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(bob_pos)
        bob_num = Text("2", font_size=28, weight=BOLD, color=STYLE["primary_ink"]).move_to(bob_pos)
        bob_label = Text("Bob", font_size=24, color=STYLE["secondary_ink"]).next_to(
            bob_circle, LEFT, buff=0.3
        )

        carol_circle = Circle(
            radius=0.34,
            color=STYLE["accent_highlight"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(carol_pos)
        carol_num = Text("3", font_size=28, weight=BOLD, color=STYLE["primary_ink"]).move_to(
            carol_pos
        )
        carol_label = Text("Carol", font_size=24, color=STYLE["secondary_ink"]).next_to(
            carol_circle, DL, buff=0.2
        )

        dave_circle = Circle(
            radius=0.34,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(dave_pos)
        dave_num = Text("1", font_size=28, weight=BOLD, color=STYLE["primary_ink"]).move_to(
            dave_pos
        )
        dave_label = Text("Dave", font_size=24, color=STYLE["secondary_ink"]).next_to(
            dave_circle, RIGHT, buff=0.3
        )

        line_ab = Line(alice_pos, bob_pos, color=STYLE["secondary_ink"], stroke_width=2.5)
        line_ac = Line(alice_pos, carol_pos, color=STYLE["secondary_ink"], stroke_width=2.5)
        line_bc = Line(bob_pos, carol_pos, color=STYLE["secondary_ink"], stroke_width=2.5)
        line_cd = Line(carol_pos, dave_pos, color=STYLE["secondary_ink"], stroke_width=2.5)

        # Right scale carrying over from Scene 01 ending
        scale_line = Line(
            np.array([2.2, -0.5, 0]),
            np.array([5.2, -0.5, 0]),
            color=STYLE["secondary_ink"],
            stroke_width=2,
        )
        marker1 = Dot(np.array([2.8, -0.5, 0]), color=STYLE["accent_primary"], radius=0.12)
        num1 = Text("2", font_size=26, color=STYLE["accent_primary"]).next_to(
            marker1, UP, buff=0.15
        )
        marker2 = Dot(np.array([4.2, -0.5, 0]), color=STYLE["accent_highlight"], radius=0.12)
        num2 = Text("2.4", font_size=26, color=STYLE["accent_highlight"]).next_to(
            marker2, UP, buff=0.15
        )
        right_scale_group = VGroup(scale_line, marker1, num1, marker2, num2)

        graph_group = VGroup(
            line_ab,
            line_ac,
            line_bc,
            line_cd,
            alice_circle,
            alice_num,
            alice_label,
            bob_circle,
            bob_num,
            bob_label,
            carol_circle,
            carol_num,
            carol_label,
            dave_circle,
            dave_num,
            dave_label,
        )

        self.add(graph_group, right_scale_group)

        # Smooth handoff transition: fade out scale and center network
        self.play(FadeOut(right_scale_group), run_time=1.5)
        self.wait(0.5)
        self.play(graph_group.animate.shift(1.1 * RIGHT), run_time=2.5)
        self.wait(2.94)

        # ----------------------------------------------------
        # Phase 2: Spotlight on Carol & Popularity Explanation (7.44s -> 16.96s)
        # ----------------------------------------------------
        self.play(
            carol_circle.animate.set_stroke(color=STYLE["accent_highlight"], width=6),
            run_time=1.5,
        )
        self.wait(1.52)

        carol_node = VGroup(carol_circle, carol_num)
        self.play(carol_node.animate.scale(1.2), rate_func=there_and_back, run_time=1.2)
        self.wait(1.06)

        self.play(carol_label.animate.set_color(STYLE["accent_highlight"]), run_time=0.6)
        self.wait(0.64)

        flash_lines = VGroup(
            Line(
                np.array([-2.1, 1.4, 0]),
                np.array([0, 0, 0]),
                color=STYLE["accent_highlight"],
                stroke_width=4,
            ),
            Line(
                np.array([-2.1, -1.4, 0]),
                np.array([0, 0, 0]),
                color=STYLE["accent_highlight"],
                stroke_width=4,
            ),
            Line(
                np.array([2.0, 0, 0]),
                np.array([0, 0, 0]),
                color=STYLE["accent_highlight"],
                stroke_width=4,
            ),
        )
        self.play(Create(flash_lines), run_time=1.0)
        self.play(FadeOut(flash_lines), run_time=0.8)
        self.wait(1.20)

        # ----------------------------------------------------
        # Phase 3: Repeated Counting Pulses (16.96s -> 21.66s)
        # ----------------------------------------------------
        td1 = Dot(point=np.array([-2.1, 1.4, 0]), color=STYLE["accent_highlight"], radius=0.12)
        td2 = Dot(point=np.array([-2.1, -1.4, 0]), color=STYLE["accent_highlight"], radius=0.12)
        td3 = Dot(point=np.array([2.0, 0, 0]), color=STYLE["accent_highlight"], radius=0.12)
        self.add(td1, td2, td3)

        self.play(td1.animate.move_to(np.array([0.4, 0.6, 0])), run_time=1.2)
        self.wait(0.74)

        self.play(td2.animate.move_to(np.array([0.75, 0.6, 0])), run_time=1.2)
        self.wait(0.60)

        self.play(td3.animate.move_to(np.array([1.1, 0.6, 0])), run_time=0.7)
        self.wait(0.26)

        # ----------------------------------------------------
        # Phase 4: Popularity Contrast & Graph Handoff (21.66s -> 27.88s)
        # ----------------------------------------------------
        self.wait(0.84)

        tally_group = VGroup(td1, td2, td3)
        self.play(tally_group.animate.scale(1.3), rate_func=there_and_back, run_time=1.5)
        self.wait(0.80)

        dave_td = Dot(point=np.array([0, 0, 0]), color=STYLE["accent_primary"], radius=0.12)
        self.add(dave_td)
        self.play(dave_td.animate.move_to(np.array([2.0, -0.6, 0])), run_time=1.2)
        self.wait(1.88)

        # ----------------------------------------------------
        # Phase 5: The Star / Influencer Example (27.88s -> 41.32s)
        # ----------------------------------------------------
        all_graph_1 = VGroup(graph_group, tally_group, dave_td)
        self.play(FadeOut(all_graph_1), run_time=1.0)
        self.wait(1.08)

        star_center_circle = Circle(
            radius=0.55,
            color=STYLE["accent_highlight"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=4,
        ).move_to(ORIGIN)
        star_center_num = Text(
            "4", font_size=40, weight=BOLD, color=STYLE["accent_highlight"]
        ).move_to(ORIGIN)
        self.play(Create(star_center_circle), FadeIn(star_center_num), run_time=1.5)
        self.wait(1.68)

        p_left = np.array([-2.8, 0, 0])
        p_right = np.array([2.8, 0, 0])
        p_top = np.array([0, 2.0, 0])
        p_bot = np.array([0, -2.0, 0])

        s_line1 = Line(ORIGIN, p_left, color=STYLE["secondary_ink"], stroke_width=2.5)
        s_line2 = Line(ORIGIN, p_right, color=STYLE["secondary_ink"], stroke_width=2.5)
        s_line3 = Line(ORIGIN, p_top, color=STYLE["secondary_ink"], stroke_width=2.5)
        s_line4 = Line(ORIGIN, p_bot, color=STYLE["secondary_ink"], stroke_width=2.5)
        star_lines = VGroup(s_line1, s_line2, s_line3, s_line4)

        c_left = Circle(
            radius=0.35,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(p_left)
        c_right = Circle(
            radius=0.35,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(p_right)
        c_top = Circle(
            radius=0.35,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(p_top)
        c_bot = Circle(
            radius=0.35,
            color=STYLE["accent_primary"],
            fill_color=STYLE["background"],
            fill_opacity=1.0,
            stroke_width=3,
        ).move_to(p_bot)
        star_outer_circles = VGroup(c_left, c_right, c_top, c_bot)

        n_left = Text("1", font_size=30, weight=BOLD, color=STYLE["primary_ink"]).move_to(p_left)
        n_right = Text("1", font_size=30, weight=BOLD, color=STYLE["primary_ink"]).move_to(p_right)
        n_top = Text("1", font_size=30, weight=BOLD, color=STYLE["primary_ink"]).move_to(p_top)
        n_bot = Text("1", font_size=30, weight=BOLD, color=STYLE["primary_ink"]).move_to(p_bot)
        star_outer_nums = VGroup(n_left, n_right, n_top, n_bot)

        self.play(
            Create(star_lines),
            Create(star_outer_circles),
            FadeIn(star_outer_nums),
            run_time=1.5,
        )
        self.wait(1.12)

        self.play(
            star_center_circle.animate.set_stroke(color=STYLE["accent_highlight"], width=6),
            star_lines.animate.set_color(STYLE["accent_highlight"]),
            run_time=1.2,
        )
        self.wait(1.60)

        self.play(
            star_outer_circles.animate.set_stroke(color=STYLE["accent_primary"], width=5),
            run_time=1.2,
        )
        self.wait(1.56)

        # ----------------------------------------------------
        # Phase 6: All Four Say 'Four!' (41.32s -> 48.42s)
        # ----------------------------------------------------
        self.wait(0.60)
        self.play(
            star_outer_circles.animate.scale(1.1), rate_func=there_and_back, run_time=1.20
        )

        arr_left = Arrow(
            p_left + RIGHT * 0.4,
            ORIGIN + LEFT * 0.6,
            color=STYLE["accent_negative"],
            buff=0,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25,
        )
        arr_right = Arrow(
            p_right + LEFT * 0.4,
            ORIGIN + RIGHT * 0.6,
            color=STYLE["accent_negative"],
            buff=0,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25,
        )
        arr_top = Arrow(
            p_top + DOWN * 0.4,
            ORIGIN + UP * 0.6,
            color=STYLE["accent_negative"],
            buff=0,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25,
        )
        arr_bot = Arrow(
            p_bot + UP * 0.4,
            ORIGIN + DOWN * 0.6,
            color=STYLE["accent_negative"],
            buff=0,
            stroke_width=3,
            max_tip_length_to_length_ratio=0.25,
        )
        inward_arrows = VGroup(arr_left, arr_right, arr_top, arr_bot)
        self.play(Create(inward_arrows), run_time=1.5)
        self.wait(0.80)

        f_left = Text("4", font_size=34, weight=BOLD, color=STYLE["accent_highlight"]).move_to(
            p_left + LEFT * 0.8
        )
        f_right = Text("4", font_size=34, weight=BOLD, color=STYLE["accent_highlight"]).move_to(
            p_right + RIGHT * 0.8
        )
        f_top = Text("4", font_size=34, weight=BOLD, color=STYLE["accent_highlight"]).move_to(
            p_top + UP * 0.7
        )
        f_bot = Text("4", font_size=34, weight=BOLD, color=STYLE["accent_highlight"]).move_to(
            p_bot + DOWN * 0.7
        )
        outer_fours = VGroup(f_left, f_right, f_top, f_bot)

        self.wait(1.22)
        self.play(FadeIn(outer_fours, scale=1.3), run_time=0.68)
        self.wait(0.70)

        # ----------------------------------------------------
        # Phase 7: 4x Popularity Contrast & Payoff Hold (48.42s -> 53.20s)
        # ----------------------------------------------------
        self.play(Indicate(outer_fours, color=STYLE["accent_highlight"]), run_time=1.0)
        self.wait(0.46)

        self.play(
            outer_fours.animate.scale(1.15),
            star_outer_nums.animate.scale(1.15),
            rate_func=there_and_back,
            run_time=1.2,
        )
        self.wait(2.12)
