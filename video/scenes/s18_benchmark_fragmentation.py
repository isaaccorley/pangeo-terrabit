"""S18 — Benchmark fragmentation. 152 papers across 401 distinct benchmarks."""

import random

import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    TAU,
    UP,
    Circle,
    Create,
    Dot,
    FadeIn,
    LaggedStartMap,
    Line,
    VGroup,
)

from _theme import (
    BG,
    BORDER,
    CORAL,
    DIM,
    EARTH,
    MOON,
    PERI,
    SURFACE,
    PacedScene,
    cleanup,
    mono,
    panel,
    sans,
    stat_chip,
)


def _heading(text, color=MOON, accent=CORAL, size=38):
    h = sans(text, size=size, color=color, weight=BOLD)
    bar = Line(LEFT * h.width * 0.14, RIGHT * h.width * 0.14, color=accent, stroke_width=5)
    bar.next_to(h, DOWN, buff=0.22, aligned_edge=LEFT).align_to(h, LEFT)
    return VGroup(h, bar)


class S18_BenchmarkFragmentation(PacedScene):
    """152 papers, 401 benchmarks; 35% of papers share zero with the top-10."""

    def construct(self):
        self.camera.background_color = BG  # ty: ignore[invalid-assignment]

        heading = _heading("no shared core benchmarks", color=MOON, accent=CORAL, size=38)
        heading.to_edge(UP, buff=0.6).to_edge(LEFT, buff=0.9)
        self.play(FadeIn(heading), run_time=0.6)

        scatter_card = panel(7.2, 5.4, radius=0.2, fill=SURFACE, stroke=BORDER)
        scatter_card.move_to([-3.4, -0.6, 0])
        self.play(FadeIn(scatter_card), run_time=0.3)

        scatter_title = mono("401 distinct benchmarks", size=20, color=DIM)
        scatter_title.next_to(scatter_card.get_top(), DOWN, buff=0.18)
        self.play(FadeIn(scatter_title), run_time=0.25)

        random.seed(7)
        center = scatter_card.get_center()
        dots = VGroup()
        for _ in range(10):
            r = random.uniform(0.1, 0.9)
            theta = random.uniform(0, TAU)
            d = Dot(
                point=center + np.array([r * np.cos(theta), r * np.sin(theta), 0]),
                color=EARTH,
                radius=0.10,
                fill_opacity=0.95,
            )
            dots.add(d)
        for _ in range(391):
            x = random.uniform(-3.1, 3.1)
            y = random.uniform(-2.2, 2.2)
            if abs(y) < 0.05 and abs(x) < 0.6:
                continue
            d = Dot(
                point=center + np.array([x, y, 0]),
                color=DIM,
                radius=0.035,
                fill_opacity=0.65,
            )
            dots.add(d)

        self.play(LaggedStartMap(FadeIn, dots, lag_ratio=0.002), run_time=1.6)
        self.wait(0.2)

        ring = Circle(radius=1.05, color=CORAL, stroke_width=3).move_to(center)
        ring_label = mono("top-3 = 10.6% of evals", size=18, color=CORAL)
        ring_label.move_to(center + DOWN * 1.55)
        self.play(Create(ring), run_time=0.6)
        self.play(FadeIn(ring_label), run_time=0.3)
        self.wait(0.4)

        right_x = 3.4
        c1 = stat_chip("152 papers", "2019 — 2025", color=MOON, width=5.0, height=1.4).move_to(
            [right_x, 1.7, 0]
        )
        c2 = stat_chip(
            "401 benchmarks", "average 2.6 evals each", color=PERI, width=5.0, height=1.4
        ).move_to([right_x, 0.1, 0])
        c3 = stat_chip(
            "35% zero overlap",
            "with the field-wide top-10",
            color=CORAL,
            width=5.0,
            height=1.4,
        ).move_to([right_x, -1.5, 0])

        self.play(FadeIn(c1, shift=LEFT * 0.2), run_time=0.4)
        self.play(FadeIn(c2, shift=LEFT * 0.2), run_time=0.4)
        self.play(FadeIn(c3, shift=LEFT * 0.2), run_time=0.4)
        self.wait(1.5)

        cleanup(self, hold=0.3)
