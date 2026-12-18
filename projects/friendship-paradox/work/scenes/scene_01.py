import json
from pathlib import Path
import numpy as np
from manim import *


def load_style(path=None):
    p = Path(path) if path else Path(__file__).resolve().parent.parent / "style_lock.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {
        "direction": "minimal_editorial_story",
        "background": "#0E141B",
        "primary_ink": "#F8FAFC",
        "secondary_ink": "#94A3B8",
        "grid_muted": "#1E293B",
        "accent_primary": "#38BDF8",
        "accent_positive": "#10B981",
        "accent_negative": "#FB7185",
        "accent_highlight": "#FBBF24",
        "font_sans": "sans-serif",
        "font_mono": "monospace",
        "sizes": {
            "title": 44,
            "label": 30,
            "annotation": 26,
            "hero_number": 56,
        },
    }


STYLE = load_style()
BG_COLOR = STYLE.get("background", "#0E141B")
PRIMARY_INK = STYLE.get("primary_ink", "#F8FAFC")
SECONDARY_INK = STYLE.get("secondary_ink", "#94A3B8")
BLUE = STYLE.get("accent_primary", "#38BDF8")
EMERALD = STYLE.get("accent_positive", "#10B981")
CORAL = STYLE.get("accent_negative", "#FB7185")
GOLD = STYLE.get("accent_highlight", "#FBBF24")
FONT_SANS = STYLE.get("font_sans", "sans-serif")

SIZES = STYLE.get("sizes", {})
SIZE_LABEL = max(32, int(SIZES.get("label", 32)))
SIZE_ANNOTATION = max(26, int(SIZES.get("annotation", 26)))
SIZE_HERO = max(46, int(SIZES.get("hero_number", 56)))

TARGET_DURATION = 112.68


class Scene01(Scene):
    def play_t(self, *anims, run_time=1.0, rate_func=smooth, **kwargs):
        self.play(*anims, run_time=run_time, rate_func=rate_func, **kwargs)
        self.elapsed += run_time

    def wait_t(self, duration):
        if duration > 0:
            self.wait(duration)
            self.elapsed += duration

    @staticmethod
    def make_dot(pos, radius, color, z_index=2):
        dot = Circle(
            radius=radius,
            fill_color=color,
            fill_opacity=1.0,
            stroke_width=0,
        )
        dot.move_to(pos)
        dot.set_z_index(z_index)
        return dot

    @staticmethod
    def make_ring(pos, radius, color, stroke_width=4, z_index=1):
        ring = Circle(
            radius=radius,
            fill_opacity=0.0,
            stroke_color=color,
            stroke_width=stroke_width,
        )
        ring.move_to(pos)
        ring.set_z_index(z_index)
        return ring

    @staticmethod
    def make_label(text, color=PRIMARY_INK, font_size=SIZE_LABEL, z_index=3):
        lbl = Text(str(text), font=FONT_SANS, font_size=font_size, color=color)
        lbl.set_z_index(z_index)
        return lbl

    @staticmethod
    def make_offset_arrow(p_start, p_end, color, trim=0.46, perp_offset=0.16, z_index=4):
        vec = np.array(p_end) - np.array(p_start)
        dist = np.linalg.norm(vec)
        if dist < 1e-5:
            dist = 1.0
        unit = vec / dist
        perp = np.array([-unit[1], unit[0], 0.0])
        a_start = np.array(p_start) + unit * trim + perp * perp_offset
        a_end = np.array(p_end) - unit * trim + perp * perp_offset
        arr = Arrow(
            start=a_start,
            end=a_end,
            buff=0.0,
            color=color,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.22,
        )
        arr.set_z_index(z_index)
        return arr

    def construct(self):
        self.camera.background_color = BG_COLOR
        self.elapsed = 0.0

        # =====================================================================
        # BEAT 1: Ambient Opening (0.00s -> 8.96s)
        # =====================================================================
        p0 = np.array([-2.2, 0.3, 0.0])
        p1 = np.array([-0.8, 1.2, 0.0])
        p2 = np.array([0.4, -0.4, 0.0])
        p3 = np.array([1.8, 0.9, 0.0])
        p4 = np.array([2.4, -1.1, 0.0])

        d0 = self.make_dot(p0, 0.15, BLUE)
        d1 = self.make_dot(p1, 0.15, SECONDARY_INK)
        d2 = self.make_dot(p2, 0.15, SECONDARY_INK)
        d3 = self.make_dot(p3, 0.15, SECONDARY_INK)
        d4 = self.make_dot(p4, 0.15, SECONDARY_INK)
        init_dots = [d0, d1, d2, d3, d4]

        l01 = Line(p0, p1, color=SECONDARY_INK, stroke_width=2).set_z_index(0)
        l12 = Line(p1, p2, color=SECONDARY_INK, stroke_width=2).set_z_index(0)
        l23 = Line(p2, p3, color=SECONDARY_INK, stroke_width=2).set_z_index(0)
        l24 = Line(p2, p4, color=SECONDARY_INK, stroke_width=2).set_z_index(0)
        init_pairs = [(l01, d0, d1), (l12, d1, d2), (l23, d2, d3), (l24, d2, d4)]
        init_lines = [l01, l12, l23, l24]

        self.wait_t(0.50)
        self.play_t(
            LaggedStart(*[FadeIn(d, scale=0.6) for d in init_dots], lag_ratio=0.15),
            run_time=1.50,
        )
        self.play_t(
            LaggedStart(*[Create(l) for l in init_lines], lag_ratio=0.2),
            run_time=1.50,
        )

        for l, a, b in init_pairs:
            l.add_updater(lambda m, da=a, db=b: m.put_start_and_end_on(da.get_center(), db.get_center()))

        self.play_t(
            d0.animate.shift(UP * 0.22 + LEFT * 0.12),
            d1.animate.shift(DOWN * 0.15 + RIGHT * 0.15),
            d2.animate.shift(UP * 0.20 + LEFT * 0.10),
            d3.animate.shift(DOWN * 0.18 + RIGHT * 0.12),
            d4.animate.shift(UP * 0.24 + LEFT * 0.14),
            run_time=2.50,
        )
        self.play_t(
            d0.animate.shift(DOWN * 0.16 + RIGHT * 0.10),
            d1.animate.shift(UP * 0.12 + LEFT * 0.10),
            d2.animate.shift(DOWN * 0.14 + RIGHT * 0.08),
            d3.animate.shift(UP * 0.14 + LEFT * 0.10),
            d4.animate.shift(DOWN * 0.16 + RIGHT * 0.10),
            run_time=1.46,
        )

        for l in init_lines:
            l.clear_updaters()

        hook_focal_pos = np.array([-2.8, 0.0, 0.0])
        hub_positions = [
            np.array([-0.1, 1.4, 0.0]),
            np.array([0.5, 0.0, 0.0]),
            np.array([-0.1, -1.4, 0.0]),
        ]

        self.play_t(
            *[FadeOut(l) for l in init_lines],
            FadeOut(d4),
            d0.animate.move_to(hook_focal_pos),
            d1.animate.move_to(hub_positions[0]).set_fill(GOLD),
            d2.animate.move_to(hub_positions[1]).set_fill(GOLD),
            d3.animate.move_to(hub_positions[2]).set_fill(GOLD),
            run_time=1.50,
        )

        # =====================================================================
        # BEAT 2: Social Media Comparison Hook (8.96s -> 19.20s)
        # =====================================================================
        focal_edges = [
            Line(hook_focal_pos, hub_positions[0], color=SECONDARY_INK, stroke_width=2.5).set_z_index(0),
            Line(hook_focal_pos, hub_positions[2], color=SECONDARY_INK, stroke_width=2.5).set_z_index(0),
        ]
        hub_links = [
            Line(hub_positions[0], hub_positions[1], color=SECONDARY_INK, stroke_width=1.8).set_z_index(0),
            Line(hub_positions[1], hub_positions[2], color=SECONDARY_INK, stroke_width=1.8).set_z_index(0),
        ]

        self.play_t(
            d0.animate.scale(0.26 / 0.15),
            d1.animate.scale(0.24 / 0.15),
            d2.animate.scale(0.24 / 0.15),
            d3.animate.scale(0.24 / 0.15),
            Create(focal_edges[0]),
            Create(focal_edges[1]),
            Create(hub_links[0]),
            Create(hub_links[1]),
            run_time=1.64,
        )

        # Peripheral branches from the 3 busy GOLD neighbors
        branch_specs = [
            (hub_positions[0], [(60, 1.6), (32, 2.2), (10, 2.6), (-12, 2.1)]),
            (hub_positions[1], [(24, 3.1), (8, 3.6), (-8, 3.6), (-24, 3.1)]),
            (hub_positions[2], [(12, 2.1), (-10, 2.6), (-32, 2.2), (-60, 1.6)]),
        ]
        outer_dots = []
        outer_lines = []
        for hub_p, rays in branch_specs:
            for deg, length in rays:
                rad = deg * DEGREES
                tip = hub_p + np.array([np.cos(rad) * length, np.sin(rad) * length, 0.0])
                outer_dots.append(self.make_dot(tip, 0.095, SECONDARY_INK, z_index=2))
                outer_lines.append(Line(hub_p, tip, color=SECONDARY_INK, stroke_width=1.8).set_z_index(0))

        self.play_t(
            LaggedStart(*[Create(l) for l in outer_lines], lag_ratio=0.06),
            LaggedStart(*[FadeIn(dot, scale=0.5) for dot in outer_dots], lag_ratio=0.06),
            run_time=2.48,
        )
        self.wait_t(0.60)

        # Wave 1 of outward pulses
        pulses_w1 = [self.make_dot(l.get_start(), 0.065, GOLD, z_index=4) for l in outer_lines]
        self.add(*pulses_w1)
        self.play_t(
            *[MoveAlongPath(p, l.copy(), rate_func=linear) for p, l in zip(pulses_w1, outer_lines)],
            run_time=2.00,
        )
        self.play_t(*[FadeOut(p) for p in pulses_w1], run_time=0.32)

        # Wave 2 of outward pulses
        pulses_w2 = [self.make_dot(l.get_start(), 0.065, GOLD, z_index=4) for l in outer_lines]
        self.add(*pulses_w2)
        self.play_t(
            *[MoveAlongPath(p, l.copy(), rate_func=linear) for p, l in zip(pulses_w2, outer_lines)],
            run_time=2.00,
        )
        hub_rings = [self.make_ring(p, 0.34, GOLD, stroke_width=3.5) for p in hub_positions]
        self.play_t(
            *[FadeOut(p) for p in pulses_w2],
            *[Create(r) for r in hub_rings],
            run_time=0.60,
        )
        self.play_t(*[FadeOut(r) for r in hub_rings], run_time=0.60)

        # =====================================================================
        # BEAT 3: Self-Doubt -> Hidden Mathematical Rule (19.20s -> 31.60s)
        # =====================================================================
        self.wait_t(0.50)
        self.play_t(
            *[FadeOut(dot) for dot in outer_dots],
            *[FadeOut(l) for l in outer_lines],
            run_time=1.30,
        )
        self.play_t(
            d0.animate.scale(0.75),
            d1.animate.set_fill(opacity=0.45),
            d2.animate.set_fill(opacity=0.45),
            d3.animate.set_fill(opacity=0.45),
            run_time=1.20,
        )
        self.wait_t(0.60)

        # Restore confidence -> shared hidden pattern
        sym_positions = [
            np.array([0.0, 1.8, 0.0]),
            np.array([1.8, 0.0, 0.0]),
            np.array([0.0, -1.8, 0.0]),
            np.array([-1.8, 0.0, 0.0]),
        ]
        sym_dots = [self.make_dot(p, 0.20, BLUE, z_index=2) for p in sym_positions]

        self.play_t(
            FadeOut(d1),
            FadeOut(d2),
            FadeOut(d3),
            *[FadeOut(l) for l in focal_edges],
            *[FadeOut(l) for l in hub_links],
            d0.animate.move_to(ORIGIN).scale(0.30 / (0.26 * 0.75)),
            LaggedStart(*[FadeIn(sd, scale=0.6) for sd in sym_dots], lag_ratio=0.15),
            run_time=2.20,
        )

        sym_lines = []
        for i, sp in enumerate(sym_positions):
            sym_lines.append(Line(ORIGIN, sp, color=SECONDARY_INK, stroke_width=2.2).set_z_index(0))
            sym_lines.append(
                Line(sp, sym_positions[(i + 1) % 4], color=SECONDARY_INK, stroke_width=2.2).set_z_index(0)
            )

        self.play_t(
            LaggedStart(*[Create(l) for l in sym_lines], lag_ratio=0.1),
            run_time=1.80,
        )

        math_net = VGroup(d0, *sym_dots, *sym_lines)
        self.play_t(Rotate(math_net, angle=PI / 4), run_time=2.00)

        accent_ring = self.make_ring(sym_dots[0].get_center(), 0.30, GOLD, stroke_width=4)
        self.play_t(Create(accent_ring), run_time=0.80)
        self.play_t(FadeOut(math_net), FadeOut(accent_ring), run_time=1.20)
        self.wait_t(0.80)

        # =====================================================================
        # BEAT 4: 4 Friends Pass 1 — Meet Characters & Draw Connections (31.60s -> 47.28s)
        # =====================================================================
        # Centered coordinates for Pass 1 (shifted LEFT * 1.5 in Pass 2)
        shift_offset = np.array([1.5, 0.0, 0.0])
        alice_p1 = np.array([-3.8, 1.45, 0.0]) + shift_offset   # (-2.3, 1.45)
        bob_p1 = np.array([-3.8, -1.45, 0.0]) + shift_offset    # (-2.3, -1.45)
        carol_p1 = np.array([-1.6, 0.0, 0.0]) + shift_offset    # (-0.1, 0.0)
        dave_p1 = np.array([0.5, 0.0, 0.0]) + shift_offset      # (+2.0, 0.0)

        node_radius = 0.38
        ring_radius = 0.47

        self.wait_t(0.80)
        anchor_rings = [
            self.make_ring(p, node_radius, SECONDARY_INK, stroke_width=2.5, z_index=1)
            for p in [alice_p1, bob_p1, carol_p1, dave_p1]
        ]
        self.play_t(
            LaggedStart(*[Create(r) for r in anchor_rings], lag_ratio=0.18),
            run_time=1.50,
        )

        alice_c = self.make_dot(alice_p1, node_radius, BLUE, z_index=2)
        bob_c = self.make_dot(bob_p1, node_radius, BLUE, z_index=2)
        carol_c = self.make_dot(carol_p1, node_radius, GOLD, z_index=2)
        dave_c = self.make_dot(dave_p1, node_radius, BLUE, z_index=2)

        self.play_t(
            LaggedStart(
                FadeIn(alice_c, scale=0.6),
                FadeIn(bob_c, scale=0.6),
                FadeIn(carol_c, scale=0.6),
                FadeIn(dave_c, scale=0.6),
                lag_ratio=0.15,
            ),
            *[FadeOut(r) for r in anchor_rings],
            run_time=1.80,
        )
        self.wait_t(0.60)

        lbl_alice = self.make_label("Alice", PRIMARY_INK, SIZE_LABEL).next_to(alice_c, LEFT, buff=0.38)
        lbl_bob = self.make_label("Bob", PRIMARY_INK, SIZE_LABEL).next_to(bob_c, LEFT, buff=0.38)
        lbl_carol = self.make_label("Carol", PRIMARY_INK, SIZE_LABEL).next_to(carol_c, DOWN, buff=0.38)
        lbl_dave = self.make_label("Dave", PRIMARY_INK, SIZE_LABEL).next_to(dave_c, DOWN, buff=0.38)

        self.play_t(FadeIn(lbl_alice, shift=RIGHT * 0.12), alice_c.animate.scale(1.10), run_time=0.45)
        self.play_t(alice_c.animate.scale(1 / 1.10), run_time=0.30)

        self.play_t(FadeIn(lbl_bob, shift=RIGHT * 0.12), bob_c.animate.scale(1.10), run_time=0.45)
        self.play_t(bob_c.animate.scale(1 / 1.10), run_time=0.30)

        self.play_t(FadeIn(lbl_carol, shift=UP * 0.12), carol_c.animate.scale(1.10), run_time=0.45)
        self.play_t(carol_c.animate.scale(1 / 1.10), run_time=0.30)

        self.play_t(FadeIn(lbl_dave, shift=UP * 0.12), dave_c.animate.scale(1.10), run_time=0.45)
        self.play_t(dave_c.animate.scale(1 / 1.10), run_time=0.30)

        e_ab = Line(alice_p1, bob_p1, color=SECONDARY_INK, stroke_width=3).set_z_index(0)
        e_ac = Line(alice_p1, carol_p1, color=SECONDARY_INK, stroke_width=3).set_z_index(0)
        e_bc = Line(bob_p1, carol_p1, color=SECONDARY_INK, stroke_width=3).set_z_index(0)
        e_cd = Line(carol_p1, dave_p1, color=SECONDARY_INK, stroke_width=3).set_z_index(0)
        all_edges = [e_ab, e_ac, e_bc, e_cd]

        self.play_t(
            LaggedStart(*[Create(e) for e in all_edges], lag_ratio=0.22),
            run_time=1.80,
        )
        self.wait_t(0.60)

        # Highlight incident edges as each count is spoken in Pass 1
        self.play_t(
            e_ab.animate.set_stroke(BLUE, width=6),
            e_ac.animate.set_stroke(BLUE, width=6),
            run_time=0.65,
        )
        self.play_t(
            e_ab.animate.set_stroke(SECONDARY_INK, width=3),
            e_ac.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.65,
        )

        self.play_t(
            e_ab.animate.set_stroke(BLUE, width=6),
            e_bc.animate.set_stroke(BLUE, width=6),
            run_time=0.60,
        )
        self.play_t(
            e_ab.animate.set_stroke(SECONDARY_INK, width=3),
            e_bc.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.60,
        )

        self.play_t(
            e_ac.animate.set_stroke(GOLD, width=6),
            e_bc.animate.set_stroke(GOLD, width=6),
            e_cd.animate.set_stroke(GOLD, width=6),
            run_time=0.60,
        )
        self.play_t(
            e_ac.animate.set_stroke(SECONDARY_INK, width=3),
            e_bc.animate.set_stroke(SECONDARY_INK, width=3),
            e_cd.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.55,
        )

        self.play_t(
            e_cd.animate.set_stroke(BLUE, width=6),
            run_time=0.65,
        )
        self.play_t(
            e_cd.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.68,
        )
        self.wait_t(0.60)

        # =====================================================================
        # BEAT 5: 4 Friends Pass 2 — Shift Left, Trace & Stamp Numbers (47.28s -> 61.68s)
        # =====================================================================
        friends_net = VGroup(
            alice_c, bob_c, carol_c, dave_c,
            lbl_alice, lbl_bob, lbl_carol, lbl_dave,
            e_ab, e_ac, e_bc, e_cd,
        )
        self.play_t(friends_net.animate.shift(LEFT * 1.5), run_time=2.50)

        self.play_t(
            *[e.animate.set_stroke(PRIMARY_INK, width=4.5) for e in all_edges],
            run_time=0.70,
        )
        self.play_t(
            *[e.animate.set_stroke(SECONDARY_INK, width=3) for e in all_edges],
            run_time=0.70,
        )
        self.wait_t(0.62)

        # Trace outer ring on each friend as repeated
        for c_node, c_col in [(alice_c, BLUE), (bob_c, BLUE), (carol_c, GOLD), (dave_c, BLUE)]:
            tr = self.make_ring(c_node.get_center(), ring_radius, c_col, stroke_width=4, z_index=1)
            self.play_t(Create(tr), run_time=0.40)
            self.play_t(FadeOut(tr), run_time=0.40)

        self.play_t(
            alice_c.animate.scale(1.12),
            bob_c.animate.scale(1.12),
            carol_c.animate.scale(1.12),
            dave_c.animate.scale(1.12),
            run_time=0.65,
        )
        self.play_t(
            alice_c.animate.scale(1 / 1.12),
            bob_c.animate.scale(1 / 1.12),
            carol_c.animate.scale(1 / 1.12),
            dave_c.animate.scale(1 / 1.12),
            run_time=0.65,
        )
        self.wait_t(0.50)

        # Stamp crisp dark numbers inside circles
        num_alice = self.make_label("2", BG_COLOR, SIZE_LABEL, z_index=3).move_to(alice_c.get_center())
        num_bob = self.make_label("2", BG_COLOR, SIZE_LABEL, z_index=3).move_to(bob_c.get_center())
        num_carol = self.make_label("3", BG_COLOR, SIZE_LABEL, z_index=3).move_to(carol_c.get_center())
        num_dave = self.make_label("1", BG_COLOR, SIZE_LABEL, z_index=3).move_to(dave_c.get_center())

        self.play_t(
            e_ab.animate.set_stroke(BLUE, width=5.5),
            e_ac.animate.set_stroke(BLUE, width=5.5),
            FadeIn(num_alice, scale=0.6),
            run_time=0.70,
        )
        self.play_t(
            e_ab.animate.set_stroke(SECONDARY_INK, width=3),
            e_ac.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.65,
        )

        self.play_t(
            e_ab.animate.set_stroke(BLUE, width=5.5),
            e_bc.animate.set_stroke(BLUE, width=5.5),
            FadeIn(num_bob, scale=0.6),
            run_time=0.60,
        )
        self.play_t(
            e_ab.animate.set_stroke(SECONDARY_INK, width=3),
            e_bc.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.55,
        )

        self.play_t(
            e_ac.animate.set_stroke(GOLD, width=5.5),
            e_bc.animate.set_stroke(GOLD, width=5.5),
            e_cd.animate.set_stroke(GOLD, width=5.5),
            FadeIn(num_carol, scale=0.6),
            run_time=0.55,
        )
        self.play_t(
            e_ac.animate.set_stroke(SECONDARY_INK, width=3),
            e_bc.animate.set_stroke(SECONDARY_INK, width=3),
            e_cd.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.45,
        )

        self.play_t(
            e_cd.animate.set_stroke(BLUE, width=5.5),
            FadeIn(num_dave, scale=0.6),
            run_time=0.70,
        )
        self.play_t(
            e_cd.animate.set_stroke(SECONDARY_INK, width=3),
            run_time=0.68,
        )

        # =====================================================================
        # BEAT 6: Overall Average = 2 (61.68s -> 70.10s)
        # =====================================================================
        # Scale geometry on right: val in [1.0, 3.5] -> x = 2.0 + (val - 1.0) * 1.4
        def scale_x(val):
            return np.array([2.0 + (val - 1.0) * 1.4, 0.0, 0.0])

        axis_line = Line(np.array([1.85, 0.0, 0.0]), np.array([5.65, 0.0, 0.0]), color=SECONDARY_INK, stroke_width=2.5).set_z_index(0)
        tick_1 = Line(scale_x(1.0) + DOWN * 0.12, scale_x(1.0) + UP * 0.12, color=SECONDARY_INK, stroke_width=2).set_z_index(0)
        tick_2 = Line(scale_x(2.0) + DOWN * 0.12, scale_x(2.0) + UP * 0.12, color=SECONDARY_INK, stroke_width=2).set_z_index(0)
        tick_3 = Line(scale_x(3.0) + DOWN * 0.12, scale_x(3.0) + UP * 0.12, color=SECONDARY_INK, stroke_width=2).set_z_index(0)

        t_lbl_1 = self.make_label("1", SECONDARY_INK, SIZE_ANNOTATION, z_index=3).move_to(scale_x(1.0) + DOWN * 0.38)
        t_lbl_2 = self.make_label("2", SECONDARY_INK, SIZE_ANNOTATION, z_index=3).move_to(scale_x(2.0) + UP * 0.38)
        t_lbl_3 = self.make_label("3", SECONDARY_INK, SIZE_ANNOTATION, z_index=3).move_to(scale_x(3.0) + DOWN * 0.38)

        self.play_t(
            Create(axis_line),
            Create(tick_1),
            Create(tick_2),
            Create(tick_3),
            FadeIn(t_lbl_1),
            FadeIn(t_lbl_2),
            FadeIn(t_lbl_3),
            run_time=1.60,
        )
        self.wait_t(0.50)

        copy_a = self.make_label("2", BLUE, SIZE_LABEL, z_index=3).move_to(alice_c.get_center()).set_opacity(0.75)
        copy_b = self.make_label("2", BLUE, SIZE_LABEL, z_index=3).move_to(bob_c.get_center()).set_opacity(0.75)
        copy_c = self.make_label("3", GOLD, SIZE_LABEL, z_index=3).move_to(carol_c.get_center()).set_opacity(0.75)
        copy_d = self.make_label("1", BLUE, SIZE_LABEL, z_index=3).move_to(dave_c.get_center()).set_opacity(0.75)
        self.add(copy_a, copy_b, copy_c, copy_d)

        pos_2 = scale_x(2.0)
        self.play_t(
            copy_a.animate.move_to(pos_2).scale(0.55),
            copy_b.animate.move_to(pos_2).scale(0.55),
            copy_c.animate.move_to(pos_2).scale(0.55),
            copy_d.animate.move_to(pos_2).scale(0.55),
            run_time=2.10,
        )

        avg_dot = self.make_dot(pos_2, 0.14, BLUE, z_index=2)
        self.play_t(
            FadeOut(copy_a),
            FadeOut(copy_b),
            FadeOut(copy_c),
            FadeOut(copy_d),
            FadeIn(avg_dot, scale=0.5),
            run_time=1.00,
        )

        avg_stem = Line(pos_2 + DOWN * 0.14, pos_2 + DOWN * 0.68, color=BLUE, stroke_width=3).set_z_index(1)
        avg_hero = self.make_label("2", BLUE, SIZE_HERO, z_index=3).move_to(pos_2 + DOWN * 1.08)

        self.play_t(
            Create(avg_stem),
            FadeIn(avg_hero, shift=DOWN * 0.15),
            run_time=1.20,
        )
        self.play_t(
            avg_dot.animate.scale(1.18),
            avg_hero.animate.scale(1.10),
            run_time=0.50,
        )
        self.play_t(
            avg_dot.animate.scale(1 / 1.18),
            avg_hero.animate.scale(1 / 1.10),
            run_time=0.50,
        )
        self.wait_t(1.02)

        # =====================================================================
        # BEAT 7: Changing the Game — Ask About Friends (70.10s -> 77.24s)
        # =====================================================================
        self.play_t(
            *[e.animate.set_stroke(opacity=0.35) for e in all_edges],
            run_time=1.00,
        )
        self.wait_t(0.70)

        visit_ring = self.make_ring(alice_c.get_center(), ring_radius, PRIMARY_INK, stroke_width=3, z_index=4)
        self.play_t(Create(visit_ring), run_time=0.40)
        self.play_t(visit_ring.animate.move_to(bob_c.get_center()), run_time=0.50)
        self.play_t(visit_ring.animate.move_to(carol_c.get_center()), run_time=0.50)
        self.play_t(visit_ring.animate.move_to(dave_c.get_center()), run_time=0.50)
        self.play_t(FadeOut(visit_ring), run_time=0.40)
        self.wait_t(0.30)

        self.play_t(
            *[e.animate.set_stroke(opacity=0.70) for e in all_edges],
            run_time=0.80,
        )
        self.play_t(
            *[e.animate.set_stroke(opacity=0.35) for e in all_edges],
            run_time=0.80,
        )
        self.wait_t(1.24)

        # =====================================================================
        # BEAT 8: Dave Sees 3 (77.24s -> 85.06s)
        # =====================================================================
        alice_p = alice_c.get_center()
        bob_p = bob_c.get_center()
        carol_p = carol_c.get_center()
        dave_p = dave_c.get_center()

        dave_ring = self.make_ring(dave_p, ring_radius, CORAL, stroke_width=4.5, z_index=1)
        self.play_t(Create(dave_ring), run_time=0.80)
        self.play_t(dave_c.animate.scale(1.10), num_dave.animate.scale(1.10), run_time=0.50)
        self.play_t(dave_c.animate.scale(1 / 1.10), num_dave.animate.scale(1 / 1.10), run_time=0.50)
        self.wait_t(1.06)

        arr_dc = self.make_offset_arrow(dave_p, carol_p, CORAL, trim=0.50, perp_offset=-0.18)
        self.play_t(GrowArrow(arr_dc), run_time=0.85)
        self.play_t(
            e_ac.animate.set_stroke(GOLD, width=5, opacity=0.95),
            e_bc.animate.set_stroke(GOLD, width=5, opacity=0.95),
            e_cd.animate.set_stroke(GOLD, width=5, opacity=0.95),
            carol_c.animate.scale(1.10),
            run_time=0.85,
        )
        self.play_t(
            e_ac.animate.set_stroke(SECONDARY_INK, width=3, opacity=0.35),
            e_bc.animate.set_stroke(SECONDARY_INK, width=3, opacity=0.35),
            e_cd.animate.set_stroke(SECONDARY_INK, width=3, opacity=0.35),
            carol_c.animate.scale(1 / 1.10),
            run_time=0.80,
        )

        dave_exp = self.make_label("3", CORAL, SIZE_LABEL + 2, z_index=3).move_to(carol_p)
        dave_exp_target = self.make_label("3", CORAL, SIZE_LABEL + 2, z_index=3).next_to(dave_c, UP, buff=0.38)
        self.play_t(
            FadeIn(dave_exp, scale=0.6),
            run_time=0.40,
        )
        self.play_t(
            dave_exp.animate.move_to(dave_exp_target.get_center()),
            run_time=1.00,
        )
        self.wait_t(1.06)

        # =====================================================================
        # BEAT 9: Alice & Bob See 2.5 (85.06s -> 92.72s)
        # =====================================================================
        alice_ring = self.make_ring(alice_p, ring_radius, CORAL, stroke_width=4.5, z_index=1)
        bob_ring = self.make_ring(bob_p, ring_radius, CORAL, stroke_width=4.5, z_index=1)

        self.play_t(FadeOut(arr_dc), run_time=0.50)
        self.play_t(Create(alice_ring), Create(bob_ring), run_time=0.90)
        self.play_t(
            alice_c.animate.scale(1.08),
            bob_c.animate.scale(1.08),
            run_time=0.52,
        )
        self.play_t(
            alice_c.animate.scale(1 / 1.08),
            bob_c.animate.scale(1 / 1.08),
            run_time=0.52,
        )

        # Alice points to Bob and Carol (offset inside graph away from left labels)
        arr_ab = self.make_offset_arrow(alice_p, bob_p, CORAL, trim=0.50, perp_offset=0.18)
        arr_ac = self.make_offset_arrow(alice_p, carol_p, CORAL, trim=0.50, perp_offset=0.18)
        alice_exp = self.make_label("2.5", CORAL, SIZE_LABEL + 2, z_index=3).next_to(alice_c, UP, buff=0.38)

        self.play_t(GrowArrow(arr_ab), GrowArrow(arr_ac), run_time=0.90)
        self.play_t(FadeIn(alice_exp, shift=UP * 0.14), run_time=0.80)
        self.play_t(FadeOut(arr_ab), FadeOut(arr_ac), run_time=0.40)
        self.wait_t(0.60)

        # Bob points to Alice and Carol
        arr_ba = self.make_offset_arrow(bob_p, alice_p, CORAL, trim=0.50, perp_offset=-0.18)
        arr_bc = self.make_offset_arrow(bob_p, carol_p, CORAL, trim=0.50, perp_offset=-0.18)
        bob_exp = self.make_label("2.5", CORAL, SIZE_LABEL + 2, z_index=3).next_to(bob_c, DOWN, buff=0.38)

        self.play_t(GrowArrow(arr_ba), GrowArrow(arr_bc), run_time=0.85)
        self.play_t(FadeIn(bob_exp, shift=DOWN * 0.14), run_time=0.85)
        self.play_t(FadeOut(arr_ba), FadeOut(arr_bc), run_time=0.40)
        self.wait_t(0.42)

        # =====================================================================
        # BEAT 10: Carol Sees Less — 1.7 (92.72s -> 97.40s)
        # =====================================================================
        carol_ring = self.make_ring(carol_p, ring_radius, EMERALD, stroke_width=4.5, z_index=1)
        self.play_t(Create(carol_ring), run_time=0.78)
        self.wait_t(0.50)

        arr_ca = self.make_offset_arrow(carol_p, alice_p, EMERALD, trim=0.50, perp_offset=-0.18)
        arr_cb = self.make_offset_arrow(carol_p, bob_p, EMERALD, trim=0.50, perp_offset=0.18)
        arr_cd = self.make_offset_arrow(carol_p, dave_p, EMERALD, trim=0.50, perp_offset=0.18)

        self.play_t(
            GrowArrow(arr_ca),
            GrowArrow(arr_cb),
            GrowArrow(arr_cd),
            run_time=0.90,
        )
        self.wait_t(0.70)

        carol_exp = self.make_label("1.7", EMERALD, SIZE_LABEL + 2, z_index=3).next_to(carol_c, UP, buff=0.38)
        self.play_t(FadeIn(carol_exp, shift=UP * 0.14), run_time=0.90)
        self.wait_t(0.90)

        # =====================================================================
        # BEAT 11: 3 Out of 4 Paradox Highlight (97.40s -> 102.58s)
        # =====================================================================
        self.play_t(
            FadeOut(arr_ca),
            FadeOut(arr_cb),
            FadeOut(arr_cd),
            *[e.animate.set_stroke(SECONDARY_INK, width=3, opacity=0.65) for e in all_edges],
            run_time=1.00,
        )

        self.play_t(
            alice_ring.animate.scale(1.14),
            bob_ring.animate.scale(1.14),
            dave_ring.animate.scale(1.14),
            alice_exp.animate.scale(1.12),
            bob_exp.animate.scale(1.12),
            dave_exp.animate.scale(1.12),
            run_time=0.90,
        )
        self.play_t(
            alice_ring.animate.scale(1 / 1.14),
            bob_ring.animate.scale(1 / 1.14),
            dave_ring.animate.scale(1 / 1.14),
            alice_exp.animate.scale(1 / 1.12),
            bob_exp.animate.scale(1 / 1.12),
            dave_exp.animate.scale(1 / 1.12),
            run_time=0.90,
        )
        self.wait_t(0.50)

        self.play_t(
            alice_ring.animate.scale(1.12),
            bob_ring.animate.scale(1.12),
            dave_ring.animate.scale(1.12),
            run_time=0.70,
        )
        self.play_t(
            alice_ring.animate.scale(1 / 1.12),
            bob_ring.animate.scale(1 / 1.12),
            dave_ring.animate.scale(1 / 1.12),
            run_time=0.70,
        )
        self.wait_t(0.48)

        # =====================================================================
        # BEAT 12: Friends' Average = 2.4 > 2 (102.58s -> 112.68s)
        # =====================================================================
        pos_24 = scale_x(2.4)
        self.play_t(
            dave_exp.animate.move_to(pos_24).scale(0.55).set_color(GOLD),
            alice_exp.animate.move_to(pos_24).scale(0.55).set_color(GOLD),
            bob_exp.animate.move_to(pos_24).scale(0.55).set_color(GOLD),
            carol_exp.animate.move_to(pos_24).scale(0.55).set_color(GOLD),
            run_time=1.80,
        )

        exp_dot = self.make_dot(pos_24, 0.14, GOLD, z_index=2)
        self.play_t(
            FadeOut(dave_exp),
            FadeOut(alice_exp),
            FadeOut(bob_exp),
            FadeOut(carol_exp),
            FadeIn(exp_dot, scale=0.5),
            run_time=0.90,
        )

        exp_stem = Line(pos_24 + UP * 0.14, pos_24 + UP * 0.68, color=GOLD, stroke_width=3).set_z_index(1)
        exp_hero = self.make_label("2.4", GOLD, SIZE_HERO, z_index=3).move_to(pos_24 + UP * 1.08)

        self.play_t(
            Create(exp_stem),
            FadeIn(exp_hero, shift=UP * 0.15),
            run_time=1.30,
        )

        gap_bar = Line(pos_2, pos_24, color=CORAL, stroke_width=6).set_z_index(1)
        self.play_t(Create(gap_bar), run_time=0.80)
        self.wait_t(0.62)

        self.play_t(
            avg_dot.animate.scale(1.16),
            avg_hero.animate.scale(1.08),
            exp_dot.animate.scale(1.16),
            exp_hero.animate.scale(1.08),
            run_time=0.80,
        )
        self.play_t(
            avg_dot.animate.scale(1 / 1.16),
            avg_hero.animate.scale(1 / 1.08),
            exp_dot.animate.scale(1 / 1.16),
            exp_hero.animate.scale(1 / 1.08),
            run_time=0.80,
        )
        self.wait_t(1.40)

        self.play_t(
            alice_ring.animate.scale(1.10),
            bob_ring.animate.scale(1.10),
            dave_ring.animate.scale(1.10),
            run_time=0.50,
        )
        self.play_t(
            alice_ring.animate.scale(1 / 1.10),
            bob_ring.animate.scale(1 / 1.10),
            dave_ring.animate.scale(1 / 1.10),
            run_time=0.50,
        )

        remaining = TARGET_DURATION - self.elapsed
        if remaining > 0:
            self.wait_t(remaining)
