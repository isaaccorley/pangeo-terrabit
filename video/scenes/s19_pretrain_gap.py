"""S19 — Pretraining gap. 87 datasets; 75% of papers run a unique configuration."""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    FadeIn,
    LaggedStartMap,
    Line,
    Rectangle,
    Square,
    VGroup,
)

from _theme import (
    AMBER,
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


def _heading(text, color=MOON, accent=CORAL, size=36):
    h = sans(text, size=size, color=color, weight=BOLD)
    bar = Line(LEFT * h.width * 0.14, RIGHT * h.width * 0.14, color=accent, stroke_width=5)
    bar.next_to(h, DOWN, buff=0.22, aligned_edge=LEFT).align_to(h, LEFT)
    return VGroup(h, bar)


class S19_PretrainGap(PacedScene):
    """No two papers pretrain the same way — 75% unique configurations."""

    def construct(self):
        self.camera.background_color = BG  # ty: ignore[invalid-assignment]

        heading = _heading("no two papers pretrain the same way", color=MOON, accent=AMBER, size=36)
        heading.to_edge(UP, buff=0.6).to_edge(LEFT, buff=0.9)
        self.play(FadeIn(heading), run_time=0.6)

        stack_card = panel(5.4, 5.6, radius=0.2, fill=SURFACE, stroke=BORDER)
        stack_card.move_to([-4.0, -0.7, 0])
        self.play(FadeIn(stack_card), run_time=0.3)

        stack_title = mono("126 papers w/ named pretraining", size=18, color=DIM)
        stack_title.next_to(stack_card.get_top(), DOWN, buff=0.16)
        self.play(FadeIn(stack_title), run_time=0.25)

        # 14 rows × 9 cols = 126 cells; first 94 (top) coral, last 32 earth
        bars = VGroup()
        rows, cols = 14, 9
        cell_w, cell_h = 0.40, 0.24
        spacing_x, spacing_y = 0.48, 0.28
        x0 = stack_card.get_center()[0] - (cols - 1) * spacing_x / 2
        y0 = stack_card.get_center()[1] + (rows - 1) * spacing_y / 2 - 0.10
        unique_idx = set(range(94))
        for i in range(126):
            r = i // cols
            c = i % cols
            x = x0 + c * spacing_x
            y = y0 - r * spacing_y
            color = CORAL if i in unique_idx else EARTH
            cell = Rectangle(
                width=cell_w,
                height=cell_h,
                fill_color=color,
                fill_opacity=0.92,
                color=color,
                stroke_width=0.5,
            )
            cell.move_to([x, y, 0])
            bars.add(cell)

        self.play(LaggedStartMap(FadeIn, bars, lag_ratio=0.005), run_time=1.6)
        self.wait(0.2)

        leg = VGroup(
            VGroup(
                Square(side_length=0.18, fill_color=CORAL, fill_opacity=1, color=CORAL),
                mono("unique config: 94", size=16, color=MOON),
            ).arrange(RIGHT, buff=0.14),
            VGroup(
                Square(side_length=0.18, fill_color=EARTH, fill_opacity=1, color=EARTH),
                mono("shared config: 32", size=16, color=MOON),
            ).arrange(RIGHT, buff=0.14),
        ).arrange(RIGHT, aligned_edge=DOWN, buff=0.5)
        leg.next_to(stack_card, DOWN, buff=0.18)
        self.play(FadeIn(leg), run_time=0.4)

        right_x = 3.0
        c1 = stat_chip(
            "87 distinct datasets",
            "named primary pretraining sources",
            color=PERI,
            width=5.6,
            height=1.4,
        ).move_to([right_x, 1.7, 0])
        c2 = stat_chip(
            "75% unique",
            "94 of 126 papers — no peer reuses the recipe",
            color=CORAL,
            width=5.6,
            height=1.4,
        ).move_to([right_x, 0.1, 0])
        c3 = stat_chip(
            "largest cluster: 7 papers",
            "all on MillionAID alone",
            color=EARTH,
            width=5.6,
            height=1.4,
        ).move_to([right_x, -1.5, 0])

        self.play(FadeIn(c1, shift=LEFT * 0.2), run_time=0.4)
        self.play(FadeIn(c2, shift=LEFT * 0.2), run_time=0.4)
        self.play(FadeIn(c3, shift=LEFT * 0.2), run_time=0.4)
        self.wait(1.5)

        cleanup(self, hold=0.3)
