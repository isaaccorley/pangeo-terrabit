"""S20 — A minimal community standard. R1..R6 cards reveal."""

from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Create,
    FadeIn,
    LaggedStart,
    Line,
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
)


class S20_GFMStandard(PacedScene):
    """Six recommendations spanning authors, reviewers, venues, and maintainers."""

    def construct(self):
        self.camera.background_color = BG  # ty: ignore[invalid-assignment]

        title = sans("a minimal community standard", size=46, color=MOON, weight=BOLD)
        title.to_edge(UP, buff=0.7)
        bar = Line(
            LEFT * title.width * 0.14, RIGHT * title.width * 0.14, color=CORAL, stroke_width=5
        )
        bar.next_to(title, DOWN, buff=0.22)
        self.play(FadeIn(title), Create(bar), run_time=0.7)

        recs = [
            ("R1", "release reusable weights", "or name the constraint that blocks release", EARTH),
            ("R2", "evaluate on a shared core", "shared benchmark set with stated protocol", PERI),
            ("R3", "mark copied vs rerun", "every baseline row tagged with its source", AMBER),
            ("R4", "report uncertainty", "mean ± std over repeated runs where feasible", PERI),
            ("R5", "third-party eval harness", "versioned protocols, CI-gated submissions", EARTH),
            ("R6", "disentangle data from method", "ablate one canonical pretraining set", AMBER),
        ]

        cards = VGroup()
        card_w, card_h = 6.9, 1.45
        text_left_pad = 1.55
        text_max_w = card_w - text_left_pad - 0.35
        for code, title_t, sub, accent in recs:
            card = panel(card_w, card_h, radius=0.18, fill=SURFACE, stroke=BORDER)
            badge = panel(0.95, 0.7, radius=0.14, fill=accent, stroke=accent)
            badge_t = sans(code, size=28, color=BG, weight=BOLD)
            badge_t.move_to(badge.get_center())
            badge_g = VGroup(badge, badge_t)
            badge_g.move_to(card.get_center() + LEFT * (card_w / 2 - 0.85))

            t = sans(title_t, size=24, color=MOON, weight=BOLD)
            if t.width > text_max_w:
                t.scale(text_max_w / t.width)
            s = mono(sub, size=17, color=DIM)
            if s.width > text_max_w:
                s.scale(text_max_w / s.width)
            text_anchor_x = card.get_center()[0] - card_w / 2 + text_left_pad
            t.move_to([text_anchor_x, card.get_center()[1] + 0.22, 0])
            s.move_to([text_anchor_x, card.get_center()[1] - 0.30, 0])
            t.align_to([text_anchor_x, 0, 0], LEFT)
            s.align_to([text_anchor_x, 0, 0], LEFT)

            cards.add(VGroup(card, badge_g, t, s))

        for i, c in enumerate(cards):
            row = i // 2
            col = i % 2
            x = -3.55 + col * 7.1
            y = 1.6 - row * 1.65
            c.move_to([x, y, 0])

        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.12),
            run_time=2.0,
        )
        self.wait(0.6)

        pill = panel(7.6, 0.85, radius=0.42, fill=MOON, stroke=MOON)
        pill_t = sans(
            "github.com/taylor-geospatial/gfm-leaderboard", size=22, color=BG, weight=BOLD
        )
        pill_t.move_to(pill.get_center())
        cta = VGroup(pill, pill_t).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(cta, shift=UP * 0.2), run_time=0.6)
        self.wait(1.5)

        cleanup(self, hold=0.3)
