import json
from pathlib import Path
from manim import *


class Scene04(Scene):
    def construct(self):
        # ---------------------------------------------------------
        # 1. Load Style Palette (Strict Fallback System)
        # ---------------------------------------------------------
        STYLE = {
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

        style_path = Path(__file__).resolve().parent.parent / "style_lock.json"
        if style_path.exists():
            try:
                STYLE.update(json.loads(style_path.read_text(encoding="utf-8")))
            except Exception:
                pass

        self.camera.background_color = STYLE["background"]

        # =========================================================
        # BEAT 1: Network Graph Setup (0.00s - 4.50s)
        # =========================================================
        # Central hub coordinates
        hub_coords = [
            np.array([-0.8, 0.6, 0]),
            np.array([0.8, 0.4, 0]),
            np.array([0.0, -0.8, 0]),
        ]

        # 15 outer node coordinates spread across open layout
        outer_coords = [
            np.array([-3.5, -1.8, 0]),  # Node 0 (Outbreak origin)
            np.array([-3.2, -0.4, 0]),  # Node 1
            np.array([-3.0, 1.2, 0]),   # Node 2
            np.array([-2.2, 2.1, 0]),   # Node 3
            np.array([-1.2, 2.3, 0]),   # Node 4 (Random 1)
            np.array([0.2, 2.4, 0]),    # Node 5
            np.array([1.6, 2.0, 0]),    # Node 6
            np.array([2.8, 1.6, 0]),    # Node 7
            np.array([3.4, 0.5, 0]),    # Node 8
            np.array([3.2, -0.8, 0]),   # Node 9 (Random 2)
            np.array([2.5, -2.0, 0]),   # Node 10
            np.array([1.1, -2.2, 0]),   # Node 11
            np.array([-0.3, -2.3, 0]),  # Node 12
            np.array([-1.8, -2.0, 0]),  # Node 13 (Random 3)
            np.array([-2.6, -1.2, 0]),  # Node 14
        ]

        all_positions = hub_coords + outer_coords

        hub_dots = VGroup(*[
            Dot(pos, radius=0.18, color=STYLE["accent_highlight"])
            for pos in hub_coords
        ])

        outer_dots = VGroup(*[
            Dot(pos, radius=0.10, color=STYLE["secondary_ink"])
            for pos in outer_coords
        ])

        # Define edge topology
        edges_list = [
            (0, 1), (1, 2), (2, 0),  # Hub interconnects
            # Hub 0 connections
            (0, 3), (0, 4), (0, 5), (0, 6), (0, 17),
            # Hub 1 connections
            (1, 7), (1, 8), (1, 9), (1, 10), (1, 11),
            # Hub 2 connections
            (2, 12), (2, 13), (2, 14), (2, 15), (2, 16),
            # Local cluster links
            (3, 4), (4, 17), (15, 16)
        ]

        edges_group = VGroup()
        for u, v in edges_list:
            line = Line(
                all_positions[u],
                all_positions[v],
                stroke_width=1.5,
                stroke_opacity=0.35,
                color=STYLE["secondary_ink"]
            )
            edges_group.add(line)

        graph_group = VGroup(edges_group, outer_dots, hub_dots)

        self.play(FadeIn(graph_group), run_time=2.5)
        self.wait(2.0)  # Beat 1 = 4.50s (Cumulative: 4.50s)

        # =========================================================
        # BEAT 2: Random Sample Detects Late (4.50s - 11.00s)
        # =========================================================
        # Mark 3 outer random nodes (indices 7, 12, 16 in all_positions)
        r_indices = [7, 12, 16]
        random_rings = VGroup(*[
            Circle(radius=0.22, stroke_width=2.5, color=STYLE["accent_primary"]).move_to(all_positions[idx])
            for idx in r_indices
        ])

        self.play(Create(random_rings), run_time=1.0)

        # Day counter indicator (bottom right corner)
        day_val = ValueTracker(0)
        day_label = AlwaysRedraw(lambda: Text(
            f"{int(day_val.get_value())}",
            font_size=STYLE["sizes"]["hero_number"],
            color=STYLE["accent_primary"]
        ).to_corner(DR, buff=0.8))

        # Outbreak wave spreading along edge paths to outer random nodes
        wave_dots = VGroup()
        wave_anims = []
        path_lines = [
            Line(all_positions[3], all_positions[4]),
            Line(all_positions[4], all_positions[17]),
            Line(all_positions[17], all_positions[0]),
            Line(all_positions[0], all_positions[7]),
            Line(all_positions[0], all_positions[1]),
            Line(all_positions[1], all_positions[12]),
            Line(all_positions[2], all_positions[16]),
        ]

        for pl in path_lines:
            d = Dot(pl.get_start(), radius=0.09, color=STYLE["accent_negative"])
            wave_dots.add(d)
            wave_anims.append(MoveAlongPath(d, pl, rate_func=linear))

        self.add(day_label)
        self.play(
            *wave_anims,
            day_val.animate.set_value(28),
            run_time=4.5,
            rate_func=linear
        )
        self.wait(1.0)  # Beat 2 = 6.50s (Cumulative: 11.00s)

        # =========================================================
        # BEAT 3: Friend Sample Detects 14 Days Early (11.00s - 23.80s)
        # =========================================================
        # Reset wave and counter
        self.play(
            FadeOut(wave_dots),
            day_val.animate.set_value(0),
            run_time=0.8
        )

        # Arrows pointing from outer random nodes to connected central hubs
        arrows = VGroup(
            Arrow(all_positions[7], all_positions[0], buff=0.2, color=STYLE["accent_highlight"], stroke_width=2.5, max_tip_length_to_length_ratio=0.2),
            Arrow(all_positions[12], all_positions[1], buff=0.2, color=STYLE["accent_highlight"], stroke_width=2.5, max_tip_length_to_length_ratio=0.2),
            Arrow(all_positions[16], all_positions[2], buff=0.2, color=STYLE["accent_highlight"], stroke_width=2.5, max_tip_length_to_length_ratio=0.2),
        )

        hub_rings = VGroup(*[
            Circle(radius=0.30, stroke_width=3, color=STYLE["accent_highlight"]).move_to(h_pos)
            for h_pos in hub_coords
        ])

        self.play(
            Create(arrows),
            Create(hub_rings),
            run_time=1.5
        )

        # Replay wave reaching central hubs at Day 14
        wave_dots_2 = VGroup()
        wave_anims_2 = []
        path_lines_2 = [
            Line(all_positions[3], all_positions[4]),
            Line(all_positions[4], all_positions[17]),
            Line(all_positions[17], all_positions[0]),  # Hits Hub 0
            Line(all_positions[0], all_positions[1]),   # Hits Hub 1
            Line(all_positions[0], all_positions[2]),   # Hits Hub 2
        ]

        for pl in path_lines_2:
            d = Dot(pl.get_start(), radius=0.09, color=STYLE["accent_negative"])
            wave_dots_2.add(d)
            wave_anims_2.append(MoveAlongPath(d, pl, rate_func=linear))

        self.play(
            *wave_anims_2,
            day_val.animate.set_value(14),
            run_time=2.25,
            rate_func=linear
        )

        # Minimalist comparison line at bottom (No box)
        comp_line = Line(np.array([-2.5, -3.1, 0]), np.array([2.5, -3.1, 0]), color=STYLE["secondary_ink"], stroke_width=2)
        dot_14 = Dot(np.array([-0.8, -3.1, 0]), radius=0.12, color=STYLE["accent_highlight"])
        dot_28 = Dot(np.array([1.8, -3.1, 0]), radius=0.12, color=STYLE["accent_primary"])
        label_14 = Text("14", font_size=STYLE["sizes"]["label"], color=STYLE["accent_highlight"]).next_to(dot_14, UP, buff=0.15)
        label_28 = Text("28", font_size=STYLE["sizes"]["label"], color=STYLE["accent_primary"]).next_to(dot_28, UP, buff=0.15)

        comp_group = VGroup(comp_line, dot_14, dot_28, label_14, label_28)

        self.play(FadeIn(comp_group), run_time=1.5)
        self.wait(6.75)  # Beat 3 = 12.80s (Cumulative: 23.80s)

        # =========================================================
        # BEAT 4: Social Media Feed Reality Check (23.80s - 42.78s)
        # =========================================================
        # Transition out network, day counter, and comparison indicators
        self.play(
            FadeOut(graph_group),
            FadeOut(random_rings),
            FadeOut(hub_rings),
            FadeOut(arrows),
            FadeOut(wave_dots_2),
            FadeOut(day_label),
            FadeOut(comp_group),
            run_time=1.2
        )

        # Setup Feed Motif: 1 focal dot on left vs 3 active hubs on right
        focal_dot = Dot(np.array([-3.0, 0, 0]), radius=0.25, color=STYLE["accent_primary"])

        hubs_feed = VGroup(
            Dot(np.array([1.2, 1.8, 0]), radius=0.32, color=STYLE["accent_highlight"]),
            Dot(np.array([2.6, 0.0, 0]), radius=0.36, color=STYLE["accent_highlight"]),
            Dot(np.array([1.2, -1.8, 0]), radius=0.32, color=STYLE["accent_highlight"]),
        )

        quiet_dots = VGroup(*[
            Dot(np.array([0.2 + (i % 3) * 0.8, -2.2 + (i // 3) * 1.1, 0]), radius=0.10, color=STYLE["secondary_ink"])
            for i in range(12)
        ])

        feed_lines = VGroup(*[
            Line(h.get_center(), focal_dot.get_center(), stroke_width=1.5, stroke_opacity=0.25, color=STYLE["secondary_ink"])
            for h in hubs_feed
        ])

        feed_group = VGroup(quiet_dots, feed_lines, hubs_feed, focal_dot)
        self.play(FadeIn(feed_group), run_time=1.8)

        # Helper to launch activity pulses from active hubs to focal node
        def make_pulses():
            p_group = VGroup()
            anims = []
            for h in hubs_feed:
                p = Dot(h.get_center(), radius=0.12, color=STYLE["accent_highlight"])
                p_group.add(p)
                anims.append(p.animate.move_to(focal_dot.get_center()))
            return p_group, anims

        # Pulse wave 1
        p1, a1 = make_pulses()
        self.add(p1)
        self.play(*a1, run_time=3.5, rate_func=linear)
        self.remove(p1)

        # Pulse wave 2
        p2, a2 = make_pulses()
        self.add(p2)
        self.play(*a2, run_time=3.5, rate_func=linear)
        self.remove(p2)

        # Pulse wave 3
        p3, a3 = make_pulses()
        self.add(p3)
        self.play(*a3, run_time=3.5, rate_func=linear)
        self.remove(p3)

        self.wait(5.48)  # Beat 4 = 18.98s (Cumulative: 42.78s)

        # =========================================================
        # BEAT 5: Reassuring Conclusion & Fade Out (42.78s - 49.28s)
        # =========================================================
        all_feed_dots = VGroup(focal_dot, *hubs_feed, *quiet_dots)
        ring_radius = 2.0
        n_dots = len(all_feed_dots)

        # Clear connecting lines before final convergence
        self.play(FadeOut(feed_lines), run_time=0.5)

        target_anims = []
        for i, d in enumerate(all_feed_dots):
            angle = i * (2 * PI / n_dots)
            target_pos = np.array([ring_radius * np.cos(angle), ring_radius * np.sin(angle), 0])
            target_anims.append(
                d.animate.move_to(target_pos).set_color(STYLE["accent_positive"]).set_width(0.24)
            )

        # Smooth drift into calm balanced circle, holding, and fading cleanly out
        self.play(*target_anims, run_time=3.0, rate_func=smooth)
        self.play(FadeOut(all_feed_dots), run_time=3.0)
        # Beat 5 = 0.5 + 3.0 + 3.0 = 6.50s (Cumulative: 49.28s EXACT)
