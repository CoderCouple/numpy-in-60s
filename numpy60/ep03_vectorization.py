"""
Episode 03 — Vectorization: Eliminating Python Loops
=====================================================
RULES:
  1. No black frames — visuals ALWAYS on screen during speech
  2. Animations stretch to fill voiceover duration
  3. Crossfade between sections
  4. Python loop speech → left side animates. NumPy speech → right side animates.

Render:  manim -qh numpy60/ep03_vectorization.py Ep03VectorizationScene
"""

from manim import (
    VGroup, Text, Rectangle, RoundedRectangle,
    Line, Arrow, Dot, Brace, DecimalNumber,
    FadeIn, FadeOut, Write, Create, GrowArrow,
    Indicate, Flash, Transform, ReplacementTransform,
    AnimationGroup, LaggedStart,
    ValueTracker, always_redraw,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    rate_functions,
)
import numpy as np

from numpy60.styles import (
    NumPy60Scene, make_title_card,
    make_memory_cell, make_memory_row, make_code_block,
    BG_COLOR, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_GREEN,
    ACCENT_RED, ACCENT_YELLOW, ACCENT_PURPLE, TEXT_PRIMARY,
    TEXT_SECONDARY, TEXT_DIM,
    TITLE_SIZE, SUBTITLE_SIZE, BODY_SIZE, LABEL_SIZE,
)


class Ep03VectorizationScene(NumPy60Scene):

    def construct(self):

        N_CELLS = 8
        values = list(range(1, N_CELLS + 1))
        results = [v * 2 for v in values]

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1: Intro + code flash
        # ══════════════════════════════════════════════════════════════════════

        card = make_title_card("Vectorization", 3)

        code_slow = make_code_block(
            "for i in range(len(a)):\n"
            "    result[i] = a[i] * 2"
        )
        code_fast = make_code_block("result = a * 2")
        code_slow.scale(0.85).shift(LEFT * 3 + UP * 1)
        code_fast.scale(0.85).shift(RIGHT * 3 + UP * 1)

        slow_label = Text("Python loop", font_size=LABEL_SIZE, color=ACCENT_RED)
        slow_label.next_to(code_slow, UP, buff=0.15)
        fast_label = Text("Vectorized", font_size=LABEL_SIZE, color=ACCENT_GREEN)
        fast_label.next_to(code_fast, UP, buff=0.15)

        with self.voiceover(
            text="You have an array and you want to multiply every element by two. "
                 "The Python way is a for loop. "
                 "The NumPy way? One line. No loop at all. "
                 "But why is the NumPy version so much faster?"
        ) as tracker:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            self.wait(0.6)
            self.play(
                FadeOut(card),
                FadeIn(code_slow, shift=UP * 0.2), FadeIn(slow_label),
                FadeIn(code_fast, shift=UP * 0.2), FadeIn(fast_label),
                run_time=0.8,
            )
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # PRE-BUILD split-screen elements
        # ══════════════════════════════════════════════════════════════════════

        seq_title = Text("Python loop", font_size=BODY_SIZE, color=ACCENT_RED)
        seq_title.move_to(LEFT * 3.5 + UP * 2.8)
        par_title = Text("NumPy vectorized", font_size=BODY_SIZE, color=ACCENT_GREEN)
        par_title.move_to(RIGHT * 3.5 + UP * 2.8)
        divider = Line(UP * 3, DOWN * 3, color=TEXT_DIM, stroke_width=1, stroke_opacity=0.3)

        # Left side
        input_label_l = Text("input", font_size=14, color=TEXT_DIM)
        input_row_l = make_memory_row(
            [str(v) for v in values],
            color=ACCENT_BLUE, cell_width=0.55, cell_height=0.45, buff=0.0, font_size=14,
        )
        input_row_l.move_to(LEFT * 3.5 + UP * 1.5)
        input_label_l.next_to(input_row_l, LEFT, buff=0.2)

        result_label_l = Text("result", font_size=14, color=TEXT_DIM)
        result_cells_l = VGroup()
        for v in results:
            result_cells_l.add(make_memory_cell("", width=0.55, height=0.45, color=TEXT_DIM, font_size=14))
        result_cells_l.arrange(RIGHT, buff=0.0)
        result_cells_l.move_to(LEFT * 3.5 + DOWN * 0.2)
        result_label_l.next_to(result_cells_l, LEFT, buff=0.2)

        op_text_l = Text("x2", font_size=18, color=ACCENT_YELLOW)
        op_text_l.move_to(LEFT * 3.5 + UP * 0.6)

        timer_l = DecimalNumber(0, num_decimal_places=1, font_size=20, color=ACCENT_RED)
        timer_l_label = Text("time: ", font_size=14, color=TEXT_DIM)
        timer_l_group = VGroup(timer_l_label, timer_l).arrange(RIGHT, buff=0.1)
        timer_l_group.move_to(LEFT * 3.5 + DOWN * 1.5)

        left_all = VGroup(input_row_l, input_label_l, result_cells_l, result_label_l, op_text_l, timer_l_group)

        # Right side
        input_label_r = Text("input", font_size=14, color=TEXT_DIM)
        input_row_r = make_memory_row(
            [str(v) for v in values],
            color=ACCENT_BLUE, cell_width=0.55, cell_height=0.45, buff=0.0, font_size=14,
        )
        input_row_r.move_to(RIGHT * 3.5 + UP * 1.5)
        input_label_r.next_to(input_row_r, LEFT, buff=0.2)

        result_label_r = Text("result", font_size=14, color=TEXT_DIM)
        result_cells_r = VGroup()
        for v in results:
            result_cells_r.add(make_memory_cell("", width=0.55, height=0.45, color=TEXT_DIM, font_size=14))
        result_cells_r.arrange(RIGHT, buff=0.0)
        result_cells_r.move_to(RIGHT * 3.5 + DOWN * 0.2)
        result_label_r.next_to(result_cells_r, LEFT, buff=0.2)

        op_text_r = Text("x2", font_size=18, color=ACCENT_YELLOW)
        op_text_r.move_to(RIGHT * 3.5 + UP * 0.6)

        timer_r = DecimalNumber(0, num_decimal_places=1, font_size=20, color=ACCENT_GREEN)
        timer_r_label = Text("time: ", font_size=14, color=TEXT_DIM)
        timer_r_group = VGroup(timer_r_label, timer_r).arrange(RIGHT, buff=0.1)
        timer_r_group.move_to(RIGHT * 3.5 + DOWN * 1.5)

        right_all = VGroup(input_row_r, input_label_r, result_cells_r, result_label_r, op_text_r, timer_r_group)

        highlight = RoundedRectangle(
            corner_radius=0.05, width=0.58, height=0.48,
            stroke_color=ACCENT_YELLOW, stroke_width=3, fill_opacity=0,
        )

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2a: Python loop — sequential processing (LEFT side only)
        # ══════════════════════════════════════════════════════════════════════

        with self.voiceover(
            text="The Python loop processes elements one at a time. "
                 "Read element one, multiply by two, store the result. "
                 "Move to the next. Read, multiply, store. "
                 "Each step waits for the previous one to finish."
        ) as tracker:
            # Crossfade: code out, split-screen in
            self.play(
                FadeOut(VGroup(code_slow, code_fast, slow_label, fast_label)),
                FadeIn(seq_title), FadeIn(par_title), FadeIn(divider),
                FadeIn(left_all), FadeIn(right_all),
                run_time=0.6,
            )

            # Sequential processing on LEFT side only
            for i in range(N_CELLS):
                highlight.move_to(input_row_l[i].get_center())
                filled = make_memory_cell(
                    str(results[i]), width=0.55, height=0.45, color=ACCENT_GREEN, font_size=14,
                )
                filled.move_to(result_cells_l[i].get_center())

                anims = [FadeIn(highlight, run_time=0.15)] if i == 0 else [
                    highlight.animate.move_to(input_row_l[i].get_center())
                ]
                self.play(*anims, run_time=0.2)
                timer_l.set_value((i + 1) * 0.5)
                self.play(FadeIn(filled, shift=DOWN * 0.1), run_time=0.2)
                result_cells_l[i] = filled

            timer_l.set_value(4.0)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2b: NumPy vectorized — all at once (RIGHT side only)
        # ══════════════════════════════════════════════════════════════════════

        all_highlight = RoundedRectangle(
            corner_radius=0.05, width=input_row_r.width + 0.1, height=0.5,
            stroke_color=ACCENT_YELLOW, stroke_width=3, fill_opacity=0,
        )
        all_highlight.move_to(input_row_r.get_center())

        filled_r_group = VGroup()
        for j in range(N_CELLS):
            f = make_memory_cell(str(results[j]), width=0.55, height=0.45, color=ACCENT_GREEN, font_size=14)
            f.move_to(result_cells_r[j].get_center())
            filled_r_group.add(f)

        with self.voiceover(
            text="Now watch NumPy. It processes all eight elements at once. "
                 "One instruction, all results, instantly. "
                 "That is the power of vectorization."
        ) as tracker:
            self.play(FadeOut(highlight), run_time=0.15)
            self.play(FadeIn(all_highlight), run_time=0.2)
            self.play(
                LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in filled_r_group], lag_ratio=0.03),
                run_time=0.5,
            )
            timer_r.set_value(0.5)
            self.play(
                Flash(filled_r_group, color=ACCENT_GREEN, flash_radius=0.3),
                run_time=0.4,
            )
            self.remove(all_highlight)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3: SIMD pipeline visualization
        # Crossfade from split-screen
        # ══════════════════════════════════════════════════════════════════════

        split_all = VGroup(
            seq_title, par_title, divider,
            left_all, right_all, filled_r_group,
        )

        simd_title = Text("Under the hood", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        simd_title.to_edge(UP, buff=0.5)

        # Single lane CPU
        single_box = Rectangle(
            width=3, height=0.8,
            fill_color=ACCENT_RED, fill_opacity=0.3,
            stroke_color=ACCENT_RED, stroke_width=2,
        )
        single_label = Text("Python: 1 element at a time", font_size=16, color=ACCENT_RED)
        single_label.move_to(single_box.get_center())
        single_group = VGroup(single_box, single_label).shift(UP * 0.8)

        with self.voiceover(
            text="Under the hood, a Python loop sends one element at a time "
                 "through the CPU. One in, one out, over and over."
        ) as tracker:
            # Crossfade
            self.play(FadeOut(split_all), FadeIn(simd_title), run_time=0.5)
            self.play(FadeIn(single_group), run_time=0.4)

            # Animate dots through single lane
            for i in range(4):
                d = Dot(radius=0.1, color=ACCENT_BLUE)
                d.move_to(single_box.get_left() + LEFT * 0.8)
                self.play(FadeIn(d), run_time=0.1)
                rt = max(0.35, tracker.get_remaining_duration(buff=-0.5) / max(1, 4 - i))
                self.play(d.animate.move_to(single_box.get_right() + RIGHT * 0.5), run_time=rt)
                self.play(FadeOut(d), run_time=0.1)

        # Transform to 4-lane SIMD
        multi_box = Rectangle(
            width=3, height=2.4,
            fill_color=ACCENT_GREEN, fill_opacity=0.15,
            stroke_color=ACCENT_GREEN, stroke_width=2,
        ).shift(DOWN * 1.0)

        lanes = VGroup()
        for i in range(4):
            lane = Rectangle(
                width=2.6, height=0.45,
                fill_color=ACCENT_GREEN, fill_opacity=0.3,
                stroke_color=ACCENT_GREEN, stroke_width=1,
            )
            lane.move_to(multi_box.get_top() + DOWN * (0.35 + i * 0.55))
            lanes.add(lane)

        multi_label = Text("NumPy (C + SIMD): 4 at once", font_size=16, color=ACCENT_GREEN)
        multi_label.next_to(multi_box, UP, buff=0.15)

        simd_text = Text("Single Instruction, Multiple Data", font_size=20, color=ACCENT_YELLOW)
        simd_text.next_to(multi_box, DOWN, buff=0.4)

        with self.voiceover(
            text="But NumPy hands the work to compiled C code that uses SIMD instructions. "
                 "Single Instruction, Multiple Data. "
                 "Four elements flow through four lanes simultaneously. "
                 "Same operation, four times the throughput."
        ) as tracker:
            self.play(
                Transform(single_group, VGroup(multi_box, lanes)),
                FadeIn(multi_label),
                run_time=0.8,
            )

            # 4 dots flow through 4 lanes simultaneously
            data_dots = VGroup()
            for lane in lanes:
                d = Dot(radius=0.1, color=ACCENT_BLUE)
                d.move_to(lane.get_left() + LEFT * 0.8)
                data_dots.add(d)

            self.play(FadeIn(data_dots), run_time=0.2)
            self.play(
                AnimationGroup(*[
                    d.animate.move_to(lane.get_right() + RIGHT * 0.5)
                    for d, lane in zip(data_dots, lanes)
                ]),
                run_time=0.8,
            )
            self.play(FadeOut(data_dots), run_time=0.2)
            self.play(Write(simd_text), run_time=0.6)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4: Racing bars
        # ══════════════════════════════════════════════════════════════════════

        simd_all = VGroup(simd_title, single_group, multi_label, simd_text)

        bench_title = Text(
            "a * 2  —  10 million elements", font_size=BODY_SIZE, color=TEXT_PRIMARY,
        ).to_edge(UP, buff=0.6)

        bar_x_start, bar_max_width = -4.5, 8.0
        py_bar_label = Text("Python loop", font_size=LABEL_SIZE, color=ACCENT_RED)
        py_bar_label.move_to([bar_x_start + 0.8, 1.2, 0])
        np_bar_label = Text("NumPy", font_size=LABEL_SIZE, color=ACCENT_GREEN)
        np_bar_label.move_to([bar_x_start + 0.5, -0.5, 0])

        py_p = ValueTracker(0)
        np_p = ValueTracker(0)

        py_bar = always_redraw(lambda: Rectangle(
            width=max(0.01, py_p.get_value() * bar_max_width), height=0.5,
            fill_color=ACCENT_RED, fill_opacity=0.7, stroke_color=ACCENT_RED, stroke_width=2,
        ).move_to([bar_x_start + py_p.get_value() * bar_max_width / 2, 0.5, 0]))

        np_bar = always_redraw(lambda: Rectangle(
            width=max(0.01, np_p.get_value() * bar_max_width), height=0.5,
            fill_color=ACCENT_GREEN, fill_opacity=0.7, stroke_color=ACCENT_GREEN, stroke_width=2,
        ).move_to([bar_x_start + np_p.get_value() * bar_max_width / 2, -1.2, 0]))

        py_time_text = always_redraw(lambda: Text(
            f"{py_p.get_value() * 850:.0f} ms", font_size=18, color=ACCENT_RED,
        ).next_to(py_bar, RIGHT, buff=0.2))

        np_time_text = always_redraw(lambda: Text(
            f"{np_p.get_value() * 17:.1f} ms", font_size=18, color=ACCENT_GREEN,
        ).next_to(np_bar, RIGHT, buff=0.2))

        with self.voiceover(
            text="Let's benchmark. Multiplying ten million elements by two. "
                 "NumPy is done in 17 milliseconds. "
                 "Python? Still going. Eight hundred and fifty milliseconds. "
                 "Fifty times slower."
        ) as tracker:
            self.add(py_bar, np_bar, py_time_text, np_time_text)
            self.play(
                FadeOut(simd_all),
                FadeIn(bench_title), FadeIn(py_bar_label), FadeIn(np_bar_label),
                run_time=0.6,
            )
            self.play(
                np_p.animate(rate_func=rate_functions.ease_out_cubic).set_value(1.0),
                py_p.animate(rate_func=rate_functions.linear).set_value(0.15),
                run_time=1.0,
            )
            self.play(Indicate(np_bar, color=ACCENT_GREEN, scale_factor=1.05), run_time=0.4)
            crawl_time = max(2.0, tracker.get_remaining_duration(buff=-2.0))
            self.play(
                py_p.animate(rate_func=rate_functions.linear).set_value(1.0),
                run_time=crawl_time,
            )
            speed = Text("50x faster", font_size=40, color=ACCENT_YELLOW, weight="BOLD")
            self.play(Write(speed), run_time=0.6)
            self.play(Flash(speed, color=ACCENT_YELLOW, flash_radius=0.8), run_time=0.4)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5: Takeaway + Outro
        # ══════════════════════════════════════════════════════════════════════

        bars_group = VGroup(bench_title, py_bar_label, np_bar_label, speed)
        takeaway = Text(
            "Let NumPy loop in C\nNever loop in Python over arrays",
            font_size=28, color=ACCENT_GREEN, weight="BOLD",
        )

        with self.voiceover(
            text="The rule is simple. Let NumPy loop in C. "
                 "Never loop in Python over arrays. "
                 "Next up, broadcasting."
        ) as tracker:
            self.remove(py_bar, np_bar, py_time_text, np_time_text)
            self.play(FadeOut(bars_group), FadeIn(takeaway), run_time=0.8)
            hold = max(1.0, tracker.get_remaining_duration(buff=-1.5))
            self.wait(hold)
            nxt = Text("Next: Broadcasting", font_size=SUBTITLE_SIZE, color=ACCENT_ORANGE)
            self.play(FadeOut(takeaway), FadeIn(nxt, shift=UP * 0.3), run_time=0.8)

        self.play(FadeOut(nxt), run_time=0.8)
