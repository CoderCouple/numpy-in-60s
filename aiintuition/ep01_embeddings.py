"""
Episode 01 — Embeddings: Turning Meaning into Numbers
=====================================================
Analogy: Animal guessing game — 5 yes/no questions = a vector.

RULES:
  1. No black frames — visuals ALWAYS on screen during speech
  2. Animations stretch to fill voiceover duration (no static waiting)
  3. Crossfade between sections (no gaps)
  4. 80% animation, 20% text

Render:  manim -qh aiintuition/ep01_embeddings.py Ep01EmbeddingsScene
"""

from manim import (
    VGroup, VMobject, Text, Arrow, Dot, Line,
    RoundedRectangle, Rectangle, Brace, DecimalNumber,
    FadeIn, FadeOut, Write, Create, GrowArrow, Indicate,
    AnimationGroup, LaggedStart, Flash, Transform,
    ReplacementTransform, MoveToTarget, SurroundingRectangle,
    ValueTracker, always_redraw,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    rate_functions,
    config,
    Axes, NumberPlane,
    MathTex,
)
import numpy as np

from aiintuition.styles import (
    AIIntuitionScene, make_title_card,
    make_cell, make_cell_row, make_code_block,
    BG_COLOR, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_GREEN,
    ACCENT_RED, ACCENT_YELLOW, ACCENT_PURPLE, ACCENT_CYAN,
    ACCENT_PINK, TEXT_PRIMARY, TEXT_SECONDARY, TEXT_DIM,
    TITLE_SIZE, SUBTITLE_SIZE, BODY_SIZE, LABEL_SIZE,
)


class Ep01EmbeddingsScene(AIIntuitionScene):

    def construct(self):

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1: Title card + hook
        # ══════════════════════════════════════════════════════════════════════

        card = make_title_card("Embeddings:\nTurning Meaning into Numbers", 18)

        with self.voiceover(
            text="Think of an animal. Now imagine I can only ask "
                 "five yes-or-no questions to guess it. "
                 "That's the basic idea behind embeddings."
        ) as tracker:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        self.play(FadeOut(card), run_time=0.6)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2: The 5 questions — build the vector
        # ══════════════════════════════════════════════════════════════════════

        questions = [
            "Is it living?",
            "Does it have legs?",
            "Does it live in water?",
            "Can it fly?",
            "Is it a pet?",
        ]
        answers = [1, 1, 0, 1, 1]  # parrot

        # Build question rows on the left
        q_rows = VGroup()
        for i, q_text in enumerate(questions):
            q_label = Text(q_text, font_size=BODY_SIZE, color=TEXT_PRIMARY)
            q_rows.add(q_label)
        q_rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        q_rows.shift(LEFT * 2.5 + UP * 0.5)

        # Answer cells (appear next to each question)
        a_cells = VGroup()
        for i, ans in enumerate(answers):
            color = ACCENT_GREEN if ans == 1 else ACCENT_RED
            label = "Yes" if ans == 1 else "No"
            cell = make_cell(label, width=0.9, height=0.45, color=color, font_size=18)
            cell.next_to(q_rows[i], RIGHT, buff=0.5)
            a_cells.add(cell)

        # Vector building on the right
        vec_label = Text("Vector:", font_size=LABEL_SIZE, color=ACCENT_CYAN)
        vec_label.move_to(RIGHT * 4.0 + UP * 2.5)

        vec_slots = VGroup()
        for i in range(5):
            slot = Text("_", font_size=BODY_SIZE, color=TEXT_DIM)
            vec_slots.add(slot)
        vec_slots.arrange(RIGHT, buff=0.3)
        vec_slots.next_to(vec_label, DOWN, buff=0.4)

        lbracket = Text("[", font_size=36, color=TEXT_SECONDARY)
        rbracket = Text("]", font_size=36, color=TEXT_SECONDARY)
        lbracket.next_to(vec_slots, LEFT, buff=0.1)
        rbracket.next_to(vec_slots, RIGHT, buff=0.1)
        vec_group = VGroup(vec_label, lbracket, vec_slots, rbracket)

        # Animal icon / label at top
        animal_label = Text("🦜 Parrot", font_size=BODY_SIZE, color=ACCENT_ORANGE)
        animal_label.to_edge(UP, buff=0.4)

        with self.voiceover(
            text="Let's try it with a parrot. "
                 "Is it living? Yes. "
                 "Does it have legs? Yes. "
                 "Does it live in water? No. "
                 "Can it fly? Yes. "
                 "Is it a pet? Yes. "
                 "Five questions, five answers — and we've got a vector."
        ) as tracker:
            self.play(
                FadeIn(animal_label, shift=DOWN * 0.2),
                FadeIn(vec_label), FadeIn(lbracket), FadeIn(rbracket),
                FadeIn(vec_slots),
                run_time=0.6,
            )

            # Animate each question → answer → vector slot
            for i in range(5):
                color = ACCENT_GREEN if answers[i] == 1 else ACCENT_RED
                val_text = str(answers[i])

                self.play(FadeIn(q_rows[i], shift=RIGHT * 0.2), run_time=0.35)
                self.play(FadeIn(a_cells[i], shift=LEFT * 0.1), run_time=0.35)

                new_slot = Text(val_text, font_size=BODY_SIZE, color=color)
                new_slot.move_to(vec_slots[i].get_center())
                self.play(
                    Transform(vec_slots[i], new_slot),
                    run_time=0.3,
                )

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3: Vector = embedding — show similar animals
        # ══════════════════════════════════════════════════════════════════════

        section2_all = VGroup(q_rows, a_cells, animal_label)

        embed_label = Text(
            "This is a toy embedding vector",
            font_size=BODY_SIZE, color=ACCENT_CYAN,
        )

        # Similar animals with their vectors
        animals_data = [
            ("🦜 Parrot",  [1, 1, 0, 1, 1], ACCENT_ORANGE),
            ("🐦 Canary",  [1, 1, 0, 1, 1], ACCENT_YELLOW),
            ("🦈 Shark",   [1, 0, 1, 0, 0], ACCENT_BLUE),
        ]

        animal_rows = VGroup()
        for name, vec, color in animals_data:
            name_text = Text(name, font_size=LABEL_SIZE, color=color)
            vec_text = Text(str(vec), font_size=LABEL_SIZE, color=TEXT_SECONDARY)
            row = VGroup(name_text, vec_text).arrange(RIGHT, buff=0.5)
            animal_rows.add(row)
        animal_rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        animal_rows.move_to(DOWN * 1.5)

        similar_label = Text(
            "Similar animals → similar vectors",
            font_size=BODY_SIZE, color=ACCENT_GREEN, weight="BOLD",
        )
        similar_label.move_to(DOWN * 3.0)

        with self.voiceover(
            text="This vector, one one zero one one, is a toy embedding. "
                 "A parrot and a canary get almost identical vectors — "
                 "they're both living, legged, flying pets. "
                 "But a shark? Totally different. "
                 "Similar animals, similar vectors."
        ) as tracker:
            # Move vector to center-top, fade out questions
            vec_target = VGroup(vec_label, lbracket, vec_slots, rbracket)
            vec_nums = VGroup(lbracket, vec_slots, rbracket)
            self.play(
                FadeOut(section2_all),
                vec_target.animate.move_to(UP * 2.5),
                run_time=0.6,
            )
            # Highlight only the brackets+numbers, not the "Vector:" label
            vec_highlight = SurroundingRectangle(
                vec_nums, color=ACCENT_CYAN, buff=0.15, corner_radius=0.1,
            )
            self.play(Create(vec_highlight), run_time=0.4)
            self.play(FadeIn(embed_label.next_to(vec_highlight, DOWN, buff=0.4)), run_time=0.5)

            # Show animal comparisons
            self.play(
                LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in animal_rows], lag_ratio=0.3),
                run_time=1.5,
            )
            self.play(FadeIn(similar_label, shift=UP * 0.2), run_time=0.5)

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4: Questions = dimensions — animals as dots in space
        # ══════════════════════════════════════════════════════════════════════

        section3_all = VGroup(
            vec_group, vec_highlight, embed_label, animal_rows, similar_label,
        )

        # Create axes for 2D projection of embedding space
        axes = Axes(
            x_range=[0, 1.1, 0.5],
            y_range=[0, 1.1, 0.5],
            x_length=6,
            y_length=5,
            axis_config={
                "color": TEXT_DIM,
                "stroke_width": 2,
                "include_ticks": False,
            },
        ).shift(DOWN * 0.3)

        x_label = Text("Can fly?", font_size=BODY_SIZE, color=TEXT_SECONDARY)
        x_label.next_to(axes.x_axis.get_end(), DOWN, buff=0.3)
        y_label = Text("Is a pet?", font_size=BODY_SIZE, color=TEXT_SECONDARY)
        y_label.next_to(axes.y_axis.get_end(), RIGHT, buff=0.3)

        # Animal dots in this 2D space
        # Parrot: fly=1, pet=1
        parrot_pos = axes.c2p(0.9, 0.9)
        parrot_dot = Dot(parrot_pos, color=ACCENT_ORANGE, radius=0.15)
        parrot_name = Text("Parrot", font_size=LABEL_SIZE, color=ACCENT_ORANGE)
        parrot_name.next_to(parrot_dot, UP + RIGHT, buff=0.1)

        # Canary: fly=1, pet=0.7
        canary_pos = axes.c2p(0.8, 0.7)
        canary_dot = Dot(canary_pos, color=ACCENT_YELLOW, radius=0.15)
        canary_name = Text("Canary", font_size=LABEL_SIZE, color=ACCENT_YELLOW)
        canary_name.next_to(canary_dot, DOWN + RIGHT, buff=0.1)

        # Shark: fly=0, pet=0
        shark_pos = axes.c2p(0.1, 0.1)
        shark_dot = Dot(shark_pos, color=ACCENT_BLUE, radius=0.15)
        shark_name = Text("Shark", font_size=LABEL_SIZE, color=ACCENT_BLUE)
        shark_name.next_to(shark_dot, UP + RIGHT, buff=0.1)

        # Cat: fly=0, pet=0.85
        cat_pos = axes.c2p(0.15, 0.85)
        cat_dot = Dot(cat_pos, color=ACCENT_PURPLE, radius=0.15)
        cat_name = Text("Cat", font_size=LABEL_SIZE, color=ACCENT_PURPLE)
        cat_name.next_to(cat_dot, RIGHT, buff=0.15)

        # Eagle: fly=0.95, pet=0.1
        eagle_pos = axes.c2p(0.95, 0.15)
        eagle_dot = Dot(eagle_pos, color=ACCENT_RED, radius=0.15)
        eagle_name = Text("Eagle", font_size=LABEL_SIZE, color=ACCENT_RED)
        eagle_name.next_to(eagle_dot, UP, buff=0.1)

        dim_caption = Text(
            "Each question = one dimension\nAnswers = coordinates",
            font_size=LABEL_SIZE, color=TEXT_SECONDARY,
        )
        dim_caption.to_edge(UP, buff=0.5)

        all_dots = VGroup(
            parrot_dot, parrot_name,
            canary_dot, canary_name,
            shark_dot, shark_name,
            cat_dot, cat_name,
            eagle_dot, eagle_name,
        )

        with self.voiceover(
            text="Each question creates one dimension. "
                 "Answers become coordinates. "
                 "Plot the animals, and look — parrot and canary "
                 "land right next to each other. "
                 "The shark is way over there. "
                 "Closeness in this space means similarity."
        ) as tracker:
            self.play(FadeOut(section3_all), run_time=0.5)
            self.play(
                Create(axes), FadeIn(x_label), FadeIn(y_label),
                run_time=1.0,
            )

            # Plot animals one by one
            self.play(
                FadeIn(parrot_dot, scale=0.5), FadeIn(parrot_name),
                run_time=0.5,
            )
            self.play(
                FadeIn(canary_dot, scale=0.5), FadeIn(canary_name),
                run_time=0.5,
            )
            self.play(
                FadeIn(shark_dot, scale=0.5), FadeIn(shark_name),
                run_time=0.5,
            )
            self.play(
                FadeIn(cat_dot, scale=0.5), FadeIn(cat_name),
                FadeIn(eagle_dot, scale=0.5), FadeIn(eagle_name),
                run_time=0.5,
            )
            self.play(FadeIn(dim_caption, shift=LEFT * 0.2), run_time=0.5)

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5: Real AI embeddings — morph toy → real
        # ══════════════════════════════════════════════════════════════════════

        section4_all = VGroup(axes, x_label, y_label, all_dots, dim_caption)

        # Toy vector
        toy_vec = Text(
            "[1, 1, 0, 1, 1]",
            font_size=36, color=ACCENT_CYAN,
        )
        toy_vec.move_to(UP * 1.0)

        # Real vector
        real_vec = Text(
            "[0.82, -0.14, 0.33, 0.91, ...]",
            font_size=36, color=ACCENT_GREEN,
        )
        real_vec.move_to(UP * 1.0)

        toy_label = Text(
            "Toy: hand-picked questions",
            font_size=LABEL_SIZE, color=TEXT_SECONDARY,
        )
        toy_label.next_to(toy_vec, UP, buff=0.4)

        real_label = Text(
            "Real: learned from data",
            font_size=LABEL_SIZE, color=ACCENT_GREEN,
        )
        real_label.next_to(real_vec, UP, buff=0.4)

        insight = Text(
            "Similar things still land\nnear each other",
            font_size=BODY_SIZE, color=ACCENT_YELLOW, weight="BOLD",
        )
        insight.move_to(DOWN * 1.5)

        with self.voiceover(
            text="In real A.I., embeddings aren't five hand-picked questions. "
                 "They're hundreds or thousands of dimensions, "
                 "learned automatically from data. "
                 "But the core idea is the same — "
                 "similar things still land near each other."
        ) as tracker:
            self.play(FadeOut(section4_all), run_time=0.5)
            self.play(
                FadeIn(toy_label, shift=DOWN * 0.2),
                FadeIn(toy_vec, shift=DOWN * 0.2),
                run_time=0.6,
            )
            self.wait(0.8)

            # Morph toy → real
            self.play(
                Transform(toy_label, real_label),
                Transform(toy_vec, real_vec),
                run_time=1.2,
            )
            self.play(FadeIn(insight, shift=UP * 0.2), run_time=0.6)

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 6: Takeaway + outro
        # ══════════════════════════════════════════════════════════════════════

        section5_all = VGroup(toy_vec, toy_label, insight)

        takeaway = Text(
            "Words, images, and ideas can all\nbe turned into vectors —\n"
            "so machines can compare meaning\nusing math.",
            font_size=BODY_SIZE, color=TEXT_PRIMARY, weight="BOLD",
        )

        nxt = Text("Next: Tokenization", font_size=SUBTITLE_SIZE, color=ACCENT_ORANGE)

        with self.voiceover(
            text="Words, images, and ideas can all be turned into vectors, "
                 "so machines can compare meaning using math. "
                 "Next time — tokenization: how models break text into pieces."
        ) as tracker:
            self.play(FadeOut(section5_all), FadeIn(takeaway), run_time=0.8)

            hold = max(1.0, tracker.get_remaining_duration(buff=-1.5))
            self.wait(hold)

            self.play(FadeOut(takeaway), FadeIn(nxt, shift=UP * 0.3), run_time=0.8)

        self.play(FadeOut(nxt), run_time=0.8)
