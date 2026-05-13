"""S17 — GFM divergence hero. 33.0 vs 89.6 on the same Scale-MAE checkpoint."""

from manim import BOLD, DOWN, LEFT, RIGHT, UP, FadeIn, Line, VGroup, Write

from _theme import (
    BG,
    BORDER,
    CORAL,
    DIM,
    EARTH,
    MOON,
    PANEL2,
    SURFACE,
    PacedScene,
    cleanup,
    mono,
    panel,
    sans,
    scene_tag,
)


class S17_GFMDivergence(PacedScene):
    """Same model, same benchmark, same protocol — different reported numbers."""

    def construct(self):
        self.camera.background_color = BG  # ty: ignore[invalid-assignment]
        tag = scene_tag("the divergence", accent=CORAL)
        self.play(FadeIn(tag), run_time=0.5)

        meta_y = 2.55
        meta_card = panel(12.0, 1.2, radius=0.16, fill=SURFACE, stroke=BORDER)
        meta_card.move_to([0, meta_y, 0])

        labels = [
            ("model", "Scale-MAE (ViT-L)"),
            ("benchmark", "NWPU-RESISC45"),
            ("protocol", "linear probe"),
        ]
        x_positions = [-4.6, -0.3, 3.6]
        meta_items = VGroup()
        for (lbl, val), x in zip(labels, x_positions, strict=True):
            l = mono(lbl, size=18, color=DIM).move_to([x, meta_y + 0.25, 0])
            v = mono(val, size=22, color=MOON, weight=BOLD).move_to([x, meta_y - 0.25, 0])
            meta_items.add(l, v)

        self.play(FadeIn(meta_card), run_time=0.4)
        self.play(FadeIn(meta_items, shift=UP * 0.1), run_time=0.6)
        self.wait(0.2)

        # The two big numbers
        left_num = sans("33.0", size=180, color=CORAL, weight=BOLD)
        right_num = sans("89.6", size=180, color=EARTH, weight=BOLD)
        left_num.move_to([-4.2, 0, 0])
        right_num.move_to([4.2, 0, 0])

        left_paper = mono("Li et al. 2024 (MA3E)", size=20, color=DIM)
        right_paper = mono("Reed et al. 2023 (Scale-MAE)", size=20, color=DIM)
        left_paper.next_to(left_num, DOWN, buff=0.45)
        right_paper.next_to(right_num, DOWN, buff=0.45)

        self.play(Write(left_num), run_time=0.9)
        self.play(FadeIn(left_paper, shift=UP * 0.08), run_time=0.3)
        self.wait(0.4)
        self.play(Write(right_num), run_time=0.9)
        self.play(FadeIn(right_paper, shift=UP * 0.08), run_time=0.3)
        self.wait(0.3)

        # Connecting bracket + delta
        brace_y = -1.95
        brace = Line([-3.05, brace_y, 0], [3.05, brace_y, 0], color=DIM, stroke_width=2)
        ltick = Line(
            [-3.05, brace_y + 0.1, 0], [-3.05, brace_y - 0.1, 0], color=DIM, stroke_width=2
        )
        rtick = Line([3.05, brace_y + 0.1, 0], [3.05, brace_y - 0.1, 0], color=DIM, stroke_width=2)
        delta_label = sans("Δ = 56.6 pts", size=40, color=CORAL, weight=BOLD)
        delta_label.next_to(brace, DOWN, buff=0.18)

        self.play(FadeIn(VGroup(ltick, brace, rtick)), run_time=0.5)
        self.play(Write(delta_label), run_time=0.7)
        self.wait(0.6)

        # Punchline panel
        punch = panel(11.5, 1.0, radius=0.18, fill=PANEL2, stroke=BORDER)
        punch.to_edge(DOWN, buff=0.35)
        punch_txt = mono(
            "seed variance ≈ 1 pt    →    cross-paper spread is ~10× larger",
            size=22,
            color=MOON,
            weight=BOLD,
        )
        punch_txt.move_to(punch.get_center())
        self.play(FadeIn(punch), run_time=0.3)
        self.play(Write(punch_txt), run_time=0.8)
        self.wait(1.5)

        cleanup(self, hold=0.3)
