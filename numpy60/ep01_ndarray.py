"""
Episode 01 — ndarray: Not Just a Python List
=============================================
RULES:
  1. No black frames — visuals ALWAYS on screen during speech
  2. Animations stretch to fill voiceover duration (no static waiting)
  3. When talking about Python list → only Python list animates
     When talking about NumPy → only NumPy animates
  4. Crossfade between sections (no gaps)

Render:  manim -qh numpy60/ep01_ndarray.py Ep01NdarrayScene
"""

from manim import (
    VGroup, VMobject, Text, Arrow, Dot, Line,
    RoundedRectangle, Rectangle, Brace, DecimalNumber,
    FadeIn, FadeOut, Write, Create, GrowArrow, Indicate,
    AnimationGroup, LaggedStart, Flash, Transform,
    ValueTracker, always_redraw,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    rate_functions,
    config,
)
import numpy as np

from numpy60.styles import (
    NumPy60Scene, make_title_card,
    make_memory_cell, make_memory_row, make_code_block,
    BG_COLOR, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_GREEN,
    ACCENT_RED, ACCENT_YELLOW, ACCENT_PURPLE, TEXT_PRIMARY,
    TEXT_SECONDARY, TEXT_DIM, MEMORY_CELL_COLOR, POINTER_COLOR,
    TITLE_SIZE, SUBTITLE_SIZE, BODY_SIZE, LABEL_SIZE,
)


class Ep01NdarrayScene(NumPy60Scene):

    def construct(self):

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1: Intro title + code flash (one voiceover, no gaps)
        # ══════════════════════════════════════════════════════════════════════

        card = make_title_card("ndarray: Not Just a List", 1)
        code = make_code_block(
            "py_list = [1, 2, 3, 4, 5]\n"
            "np_arr  = np.array([1, 2, 3, 4, 5])"
        )
        code.scale(0.9).to_edge(UP, buff=0.5)
        question = Text(
            "Same data... different memory layout",
            font_size=LABEL_SIZE, color=TEXT_SECONDARY,
        ).next_to(code, DOWN, buff=0.3)

        with self.voiceover(
            text="A Python list and a NumPy array can hold the same numbers. "
                 "But underneath, they are completely different. "
                 "These two lines look almost identical, "
                 "but the way they store data in memory is worlds apart."
        ) as tracker:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            self.wait(0.8)
            self.play(FadeOut(card), FadeIn(code, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(question, shift=UP * 0.2), run_time=0.5)
            # Stretch: keep code visible for remaining speech time
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # PRE-BUILD all memory viz objects (before voiceover starts)
        # ══════════════════════════════════════════════════════════════════════

        # --- Python list side ---
        py_label = Text("Python list", font_size=BODY_SIZE, color=ACCENT_RED)
        py_label.to_edge(UP, buff=0.4).shift(LEFT * 3.2)

        ptr_cells = VGroup()
        for _ in range(5):
            ptr_cells.add(make_memory_cell(
                "ptr", width=0.7, height=0.45, color=ACCENT_RED, font_size=16,
            ))
        ptr_cells.arrange(DOWN, buff=0.08).next_to(py_label, DOWN, buff=0.3)

        scattered_cells = VGroup()
        positions = [
            LEFT * 4.8 + UP * 1.5, LEFT * 5.5 + DOWN * 0.2,
            LEFT * 4.2 + DOWN * 1.0, LEFT * 5.8 + DOWN * 2.0,
            LEFT * 4.5 + DOWN * 2.8,
        ]
        values = [1, 2, 3, 4, 5]
        for pos, val in zip(positions, values):
            cell = make_memory_cell(str(val), width=0.7, height=0.5, color=ACCENT_PURPLE, font_size=18)
            cell.move_to(pos)
            overhead = Text("28B", font_size=12, color=TEXT_DIM)
            overhead.next_to(cell, DOWN, buff=0.05)
            scattered_cells.add(VGroup(cell, overhead))

        ptr_arrows = VGroup()
        for pc, sc in zip(ptr_cells, scattered_cells):
            ptr_arrows.add(Arrow(
                pc.get_right(), sc[0].get_left(), buff=0.08,
                color=POINTER_COLOR, stroke_width=2, max_tip_length_to_length_ratio=0.15,
            ))

        py_all = VGroup(py_label, ptr_cells, ptr_arrows, scattered_cells)

        # --- NumPy side ---
        np_label = Text("NumPy ndarray", font_size=BODY_SIZE, color=ACCENT_GREEN)
        np_label.to_edge(UP, buff=0.4).shift(RIGHT * 3.2)

        np_header = make_memory_cell(
            "header: dtype, shape, strides",
            width=4.2, height=0.45, color=ACCENT_BLUE, font_size=14,
        )
        np_header.next_to(np_label, DOWN, buff=0.3)

        np_row = make_memory_row(
            [str(v) for v in values],
            color=ACCENT_GREEN, cell_width=0.8, cell_height=0.55, buff=0.0,
        )
        np_row.next_to(np_header, DOWN, buff=0.1)

        byte_labels = VGroup()
        for i, cell in enumerate(np_row):
            bl = Text(f"{i*8}B", font_size=11, color=TEXT_DIM)
            bl.next_to(cell, DOWN, buff=0.05)
            byte_labels.add(bl)

        np_brace = Brace(np_row, DOWN, buff=0.25, color=ACCENT_GREEN)
        np_brace_label = Text("40 bytes, contiguous", font_size=14, color=ACCENT_GREEN)
        np_brace_label.next_to(np_brace, DOWN, buff=0.1)

        np_all = VGroup(np_label, np_header, np_row, byte_labels, np_brace, np_brace_label)

        divider = Line(UP * 3, DOWN * 3, color=TEXT_DIM, stroke_width=1, stroke_opacity=0.3)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2a: Python list memory — ONLY animate left side
        # ══════════════════════════════════════════════════════════════════════

        with self.voiceover(
            text="A Python list stores an array of pointers. "
                 "Each pointer leads to a separate Python object, "
                 "scattered randomly across memory. "
                 "And every single integer wastes 28 bytes of overhead."
        ) as tracker:
            # Crossfade: code out → labels + divider in
            self.play(
                FadeOut(VGroup(code, question)),
                FadeIn(py_label), FadeIn(np_label), FadeIn(divider),
                run_time=0.6,
            )
            # Animate ONLY the Python list side
            self.play(
                LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in ptr_cells], lag_ratio=0.1),
                run_time=1.0,
            )
            self.play(
                LaggedStart(*[GrowArrow(a) for a in ptr_arrows], lag_ratio=0.1),
                LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in scattered_cells], lag_ratio=0.1),
                run_time=1.8,
            )
            # Stretch: keep Python list visible for remaining speech
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2b: NumPy array memory — ONLY animate right side
        # Python list stays visible for contrast, but no new animations on it
        # ══════════════════════════════════════════════════════════════════════

        with self.voiceover(
            text="But a NumPy array is completely different. "
                 "It packs all values tightly, side by side, "
                 "in one contiguous block of memory. "
                 "Just 40 bytes. Clean and compact."
        ) as tracker:
            # Animate ONLY the NumPy side
            self.play(FadeIn(np_header, shift=DOWN * 0.1), run_time=0.6)
            self.play(
                FadeIn(np_row, shift=DOWN * 0.1),
                FadeIn(byte_labels),
                run_time=1.0,
            )
            self.play(FadeIn(np_brace), FadeIn(np_brace_label), run_time=0.6)
            # Stretch: keep both sides visible for remaining speech
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3a: CPU cursor — Python list zigzag (left side only)
        # ══════════════════════════════════════════════════════════════════════

        cpu_dot_py = Dot(color=ACCENT_RED, radius=0.12)
        cpu_dot_py.move_to(ptr_cells[0].get_center())

        miss_counter = DecimalNumber(0, num_decimal_places=0, font_size=18, color=ACCENT_RED)
        miss_label_text = Text("cache misses: ", font_size=14, color=TEXT_DIM)
        miss_group = VGroup(miss_label_text, miss_counter).arrange(RIGHT, buff=0.1)
        miss_group.next_to(scattered_cells, DOWN, buff=0.4)

        with self.voiceover(
            text="Now watch the CPU try to read the Python list. "
                 "It bounces from pointer to object, to the next pointer, "
                 "to the next object. Scattered everywhere. "
                 "Cache miss after cache miss."
        ) as tracker:
            self.play(FadeIn(cpu_dot_py), FadeIn(miss_group), run_time=0.4)

            for i in range(5):
                rt = 0.4 if i < 3 else 0.25
                self.play(
                    cpu_dot_py.animate.move_to(scattered_cells[i][0].get_center()),
                    run_time=rt,
                )
                miss_counter.set_value(i + 1)
                self.play(
                    Flash(scattered_cells[i][0], color=ACCENT_RED, flash_radius=0.3, run_time=0.2),
                    run_time=0.25,
                )
                if i < 4:
                    self.play(
                        cpu_dot_py.animate.move_to(ptr_cells[min(i + 1, 4)].get_center()),
                        run_time=0.25,
                    )

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3b: CPU cursor — NumPy smooth sweep (right side only)
        # ══════════════════════════════════════════════════════════════════════

        cpu_dot_np = Dot(color=ACCENT_GREEN, radius=0.12)
        cpu_dot_np.move_to(np_row[0].get_center())

        hit_label = Text("cache misses: 0", font_size=14, color=ACCENT_GREEN)
        hit_label.next_to(np_brace_label, DOWN, buff=0.4)

        with self.voiceover(
            text="Now the NumPy array. One smooth sweep through contiguous memory. "
                 "Zero cache misses. The CPU absolutely loves this."
        ) as tracker:
            self.play(FadeIn(cpu_dot_np), FadeIn(hit_label), run_time=0.4)
            # Stretch sweep to fill most of the voiceover
            sweep_time = max(1.5, tracker.get_remaining_duration(buff=-1.0))
            self.play(
                cpu_dot_np.animate(rate_func=rate_functions.linear)
                    .move_to(np_row[-1].get_center()),
                run_time=sweep_time,
            )
            self.play(
                Flash(np_row, color=ACCENT_GREEN, flash_radius=0.4, run_time=0.3),
                run_time=0.3,
            )

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4: Racing bars speed comparison
        # Crossfade from memory viz → bars
        # ══════════════════════════════════════════════════════════════════════

        memory_viz = VGroup(
            py_all, np_all, divider,
            cpu_dot_py, cpu_dot_np, miss_group, hit_label,
        )

        bench_title = Text(
            "Sum of 1,000,000 elements",
            font_size=BODY_SIZE, color=TEXT_PRIMARY,
        ).to_edge(UP, buff=0.6)

        bar_y_py, bar_y_np = 0.8, -0.8
        bar_x_start, bar_max_width = -4.5, 8.0

        py_bar_label = Text("Python list", font_size=LABEL_SIZE, color=ACCENT_RED)
        py_bar_label.move_to([bar_x_start + 0.8, bar_y_py + 0.45, 0])
        np_bar_label = Text("NumPy ndarray", font_size=LABEL_SIZE, color=ACCENT_GREEN)
        np_bar_label.move_to([bar_x_start + 1.0, bar_y_np + 0.45, 0])

        py_progress = ValueTracker(0)
        np_progress = ValueTracker(0)

        py_bar = always_redraw(lambda: Rectangle(
            width=max(0.01, py_progress.get_value() * bar_max_width), height=0.5,
            fill_color=ACCENT_RED, fill_opacity=0.7,
            stroke_color=ACCENT_RED, stroke_width=2,
        ).move_to([bar_x_start + py_progress.get_value() * bar_max_width / 2, bar_y_py, 0]))

        np_bar = always_redraw(lambda: Rectangle(
            width=max(0.01, np_progress.get_value() * bar_max_width), height=0.5,
            fill_color=ACCENT_GREEN, fill_opacity=0.7,
            stroke_color=ACCENT_GREEN, stroke_width=2,
        ).move_to([bar_x_start + np_progress.get_value() * bar_max_width / 2, bar_y_np, 0]))

        py_time = always_redraw(lambda: Text(
            f"{py_progress.get_value() * 120:.0f} ms", font_size=18, color=ACCENT_RED,
        ).next_to(py_bar, RIGHT, buff=0.2))

        np_time = always_redraw(lambda: Text(
            f"{np_progress.get_value() * 0.8:.1f} ms", font_size=18, color=ACCENT_GREEN,
        ).next_to(np_bar, RIGHT, buff=0.2))

        with self.voiceover(
            text="Let's race them. Summing one million elements. "
                 "NumPy finishes almost instantly. "
                 "Meanwhile, Python is still crawling along. "
                 "One hundred and fifty times faster."
        ) as tracker:
            self.add(py_bar, np_bar, py_time, np_time)
            self.play(
                FadeOut(memory_viz),
                FadeIn(bench_title), FadeIn(py_bar_label), FadeIn(np_bar_label),
                run_time=0.6,
            )
            # NumPy zips to finish
            self.play(
                np_progress.animate(rate_func=rate_functions.ease_out_cubic).set_value(1.0),
                py_progress.animate(rate_func=rate_functions.linear).set_value(0.15),
                run_time=1.0,
            )
            self.play(Indicate(np_bar, color=ACCENT_GREEN, scale_factor=1.05), run_time=0.4)
            # Python crawls — stretch this to fill remaining speech
            crawl_time = max(2.0, tracker.get_remaining_duration(buff=-2.0))
            self.play(
                py_progress.animate(rate_func=rate_functions.linear).set_value(1.0),
                run_time=crawl_time,
            )
            speed_text = Text("150x faster", font_size=40, color=ACCENT_YELLOW, weight="BOLD")
            self.play(Write(speed_text), run_time=0.6)
            self.play(Flash(speed_text, color=ACCENT_YELLOW, flash_radius=0.8), run_time=0.4)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5: Key takeaway + Outro (crossfade, no black frames)
        # ══════════════════════════════════════════════════════════════════════

        bars_group = VGroup(bench_title, py_bar_label, np_bar_label, speed_text)
        takeaway = Text(
            "Contiguous memory = CPU friendly = fast",
            font_size=30, color=ACCENT_GREEN, weight="BOLD",
        )

        with self.voiceover(
            text="Remember: contiguous memory means CPU friendly, "
                 "and that means fast. Next up, dtype."
        ) as tracker:
            self.remove(py_bar, np_bar, py_time, np_time)
            self.play(FadeOut(bars_group), FadeIn(takeaway), run_time=0.8)
            # Stretch takeaway visibility
            hold = max(1.0, tracker.get_remaining_duration(buff=-1.5))
            self.wait(hold)
            nxt = Text("Next: dtype", font_size=SUBTITLE_SIZE, color=ACCENT_ORANGE)
            self.play(FadeOut(takeaway), FadeIn(nxt, shift=UP * 0.3), run_time=0.8)

        self.play(FadeOut(nxt), run_time=0.8)
