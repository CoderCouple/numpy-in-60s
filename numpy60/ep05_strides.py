"""
Episode 05 — Strides: How NumPy Navigates Memory
==================================================
RULES:
  1. No black frames — visuals ALWAYS on screen during speech
  2. Animations stretch to fill voiceover duration
  3. Crossfade between sections (no gaps)
  4. Specific visuals match specific speech content

Render:  manim -qh numpy60/ep05_strides.py Ep05StridesScene
"""

from manim import (
    VGroup, VMobject, Text, RoundedRectangle, Rectangle,
    Arrow, CurvedArrow, Dot, Line, Brace, MathTex,
    FadeIn, FadeOut, Write, Create, GrowArrow,
    Indicate, Flash, Transform, ReplacementTransform,
    AnimationGroup, LaggedStart, MoveAlongPath,
    TracedPath,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    rate_functions,
)
import numpy as np

from numpy60.styles import (
    NumPy60Scene, make_title_card, make_code_block,
    make_memory_cell, make_memory_row,
    BG_COLOR, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_GREEN,
    ACCENT_RED, ACCENT_YELLOW, ACCENT_PURPLE, TEXT_PRIMARY,
    TEXT_SECONDARY, TEXT_DIM, MEMORY_CELL_COLOR,
    TITLE_SIZE, SUBTITLE_SIZE, BODY_SIZE, LABEL_SIZE,
)


def make_flat_memory(n, cell_width=0.55, cell_height=0.5):
    """Create a flat row of memory cells numbered 0..n-1."""
    cells = VGroup()
    for i in range(n):
        rect = RoundedRectangle(
            corner_radius=0.04, width=cell_width, height=cell_height,
            fill_color=ACCENT_BLUE, fill_opacity=0.25,
            stroke_color=ACCENT_BLUE, stroke_width=1.5,
        )
        txt = Text(str(i), font_size=14, color=TEXT_PRIMARY)
        txt.move_to(rect.get_center())
        cells.add(VGroup(rect, txt))
    cells.arrange(RIGHT, buff=0.0)
    return cells


def make_2d_grid(rows, cols, values, colors_by_row, cell_width=0.55, cell_height=0.5):
    """Create a 2D grid of colored cells."""
    grid = VGroup()
    for r in range(rows):
        row = VGroup()
        for c in range(cols):
            idx = r * cols + c
            color = colors_by_row[r % len(colors_by_row)]
            rect = RoundedRectangle(
                corner_radius=0.04, width=cell_width, height=cell_height,
                fill_color=color, fill_opacity=0.3,
                stroke_color=color, stroke_width=1.5,
            )
            txt = Text(str(values[idx]), font_size=14, color=TEXT_PRIMARY)
            txt.move_to(rect.get_center())
            row.add(VGroup(rect, txt))
        row.arrange(RIGHT, buff=0.0)
        grid.add(row)
    grid.arrange(DOWN, buff=0.0)
    return grid


class Ep05StridesScene(NumPy60Scene):

    def construct(self):

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1: Intro + code flash
        # ══════════════════════════════════════════════════════════════════════

        card = make_title_card("Strides: Memory Navigation", 5)
        code = make_code_block(
            "a = np.arange(12).reshape(3, 4)\n"
            "print(a.strides)  # (32, 8)"
        )
        code.scale(0.85).to_edge(UP, buff=0.4)

        with self.voiceover(
            text="Reshape and transpose are instant in NumPy. "
                 "No data moves. The secret is strides. "
                 "Strides tell the CPU exactly how many bytes to jump "
                 "to reach the next element."
        ) as tracker:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            self.wait(0.8)
            self.play(FadeOut(card), FadeIn(code, shift=UP * 0.2), run_time=0.8)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2: Flat memory + 2D grid + byte offsets
        # ══════════════════════════════════════════════════════════════════════

        flat_label = Text("Flat memory (12 x float64)", font_size=LABEL_SIZE, color=TEXT_DIM)
        flat_label.shift(DOWN * 0.6)

        flat_cells = make_flat_memory(12, cell_width=0.55, cell_height=0.5)
        flat_cells.shift(DOWN * 1.2)

        offsets = VGroup()
        for i, cell in enumerate(flat_cells):
            lbl = Text(f"{i*8}", font_size=9, color=TEXT_DIM)
            lbl.next_to(cell, DOWN, buff=0.04)
            offsets.add(lbl)

        grid_label = Text("reshape(3, 4)", font_size=LABEL_SIZE, color=ACCENT_GREEN)
        grid_label.to_edge(UP, buff=0.35)

        row_colors = [ACCENT_BLUE, ACCENT_GREEN, ACCENT_ORANGE]
        grid = make_2d_grid(3, 4, list(range(12)), row_colors, cell_width=0.55, cell_height=0.5)
        grid.next_to(grid_label, DOWN, buff=0.12)

        # Color flat cells to match row grouping
        for r in range(3):
            for c in range(4):
                idx = r * 4 + c
                color = row_colors[r]
                flat_cells[idx][0].set_fill(color, opacity=0.25)
                flat_cells[idx][0].set_stroke(color)

        with self.voiceover(
            text="Twelve float64 values laid out flat in memory. "
                 "Each takes 8 bytes. "
                 "When we reshape to three rows and four columns, "
                 "the data doesn't move. It stays flat. "
                 "NumPy just interprets it differently."
        ) as tracker:
            self.play(
                FadeOut(code),
                FadeIn(flat_label),
                run_time=0.5,
            )
            self.play(
                LaggedStart(*[FadeIn(c, shift=UP * 0.05) for c in flat_cells], lag_ratio=0.04),
                run_time=0.8,
            )
            self.play(FadeIn(offsets), run_time=0.3)
            self.play(FadeIn(grid_label), run_time=0.2)
            self.play(
                LaggedStart(*[FadeIn(row, shift=DOWN * 0.1) for row in grid], lag_ratio=0.15),
                run_time=0.8,
            )
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3a: Row stride — cursor jumps 4 cells (32 bytes)
        # ══════════════════════════════════════════════════════════════════════

        stride_label = Text("strides = (32, 8)", font_size=BODY_SIZE, color=ACCENT_YELLOW)
        stride_label.shift(DOWN * 2.2)

        cursor = Dot(color=ACCENT_YELLOW, radius=0.15)
        cursor.move_to(flat_cells[0].get_center())

        row_stride_label = Text(
            "stride[0] = 32 bytes (jump 4 cells → next row)",
            font_size=14, color=ACCENT_RED,
        )
        row_stride_label.shift(DOWN * 2.9)

        with self.voiceover(
            text="The row stride is 32 bytes. That means to get to the next row, "
                 "the CPU jumps 4 cells forward in memory. "
                 "Watch: zero, then jump to four, then jump to eight. "
                 "Three rows, two jumps."
        ) as tracker:
            self.play(FadeIn(stride_label), run_time=0.3)
            self.play(FadeIn(cursor), FadeIn(row_stride_label), run_time=0.3)

            row_stride_arrows = VGroup()
            for target_idx in [4, 8]:
                arrow = CurvedArrow(
                    flat_cells[target_idx - 4].get_top() + UP * 0.15,
                    flat_cells[target_idx].get_top() + UP * 0.15,
                    angle=-0.5,
                    color=ACCENT_RED,
                    stroke_width=2,
                )
                self.play(
                    Create(arrow),
                    cursor.animate.move_to(flat_cells[target_idx].get_center()),
                    run_time=0.6,
                )
                row_stride_arrows.add(arrow)
                self.play(
                    Flash(flat_cells[target_idx], color=ACCENT_RED, flash_radius=0.25, run_time=0.2),
                    run_time=0.25,
                )

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3b: Column stride — cursor steps 1 cell (8 bytes)
        # ══════════════════════════════════════════════════════════════════════

        col_stride_label = Text(
            "stride[1] = 8 bytes (jump 1 cell → next column)",
            font_size=14, color=ACCENT_PURPLE,
        )
        col_stride_label.shift(DOWN * 2.9)

        with self.voiceover(
            text="The column stride is just 8 bytes. One cell forward. "
                 "To walk across a row: zero, one, two, three. "
                 "Each step is one element in memory."
        ) as tracker:
            self.play(
                FadeOut(row_stride_label), FadeOut(row_stride_arrows),
                cursor.animate.move_to(flat_cells[0].get_center()),
                FadeIn(col_stride_label),
                run_time=0.4,
            )

            for target_idx in [1, 2, 3]:
                self.play(
                    cursor.animate.move_to(flat_cells[target_idx].get_center()),
                    Flash(flat_cells[target_idx], color=ACCENT_PURPLE, flash_radius=0.2, run_time=0.15),
                    run_time=0.4,
                )

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4: Reshape animation — 3x4 → 4x3, same memory
        # ══════════════════════════════════════════════════════════════════════

        with self.voiceover(
            text="Now reshape to four by three. "
                 "Watch the grid change shape, but the flat memory stays exactly the same. "
                 "Zero copies. NumPy just changes the strides from 32, 8 to 24, 8."
        ) as tracker:
            self.play(
                FadeOut(cursor), FadeOut(col_stride_label), FadeOut(stride_label),
                run_time=0.3,
            )

            reshape_text = Text("reshape(4, 3) — same data!", font_size=BODY_SIZE, color=ACCENT_YELLOW)
            reshape_text.shift(DOWN * 2.2)

            row_colors_new = [ACCENT_BLUE, ACCENT_GREEN, ACCENT_ORANGE, ACCENT_PURPLE]
            grid_new = make_2d_grid(4, 3, list(range(12)), row_colors_new, cell_width=0.55, cell_height=0.5)
            # Align top of new grid to top of old grid so it grows downward, not into the label
            grid_new.move_to(grid.get_center())
            grid_new.align_to(grid, UP)

            new_stride = Text("strides = (24, 8)", font_size=BODY_SIZE, color=ACCENT_YELLOW)
            new_stride.shift(DOWN * 2.9)

            # Recolor flat cells to match new row grouping
            flat_cells_copy = flat_cells.copy()
            for r in range(4):
                for c in range(3):
                    idx = r * 3 + c
                    color = row_colors_new[r]
                    flat_cells_copy[idx][0].set_fill(color, opacity=0.25)
                    flat_cells_copy[idx][0].set_stroke(color)

            same_data_flash = Text("Same memory!", font_size=24, color=ACCENT_YELLOW, weight="BOLD")
            same_data_flash.next_to(flat_cells, DOWN, buff=0.25)

            self.play(FadeIn(reshape_text), run_time=0.3)
            self.play(
                Transform(grid, grid_new),
                FadeOut(grid_label),
                run_time=1.0,
            )

            new_grid_label = Text("reshape(4, 3)", font_size=LABEL_SIZE, color=ACCENT_PURPLE)
            new_grid_label.next_to(grid_new, UP, buff=0.12)
            self.play(FadeIn(new_grid_label), run_time=0.2)

            self.play(
                Transform(flat_cells, flat_cells_copy),
                run_time=0.6,
            )
            self.play(
                FadeIn(same_data_flash),
                Flash(flat_cells, color=ACCENT_YELLOW, flash_radius=0.5),
                run_time=0.5,
            )
            self.play(FadeIn(new_stride), run_time=0.3)
            remaining = tracker.get_remaining_duration(buff=-0.5)
            if remaining > 0:
                self.wait(remaining)
            self.play(FadeOut(same_data_flash), run_time=0.2)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5: Transpose — clean scene, show normal vs zigzag
        # Fade out grid + reshape clutter, keep only flat memory centered
        # ══════════════════════════════════════════════════════════════════════

        with self.voiceover(
            text="Now let's see what transpose does. "
                 "First, normal access. The CPU reads elements in order: "
                 "zero, one, two, all the way to eleven. "
                 "One smooth sweep through memory."
        ) as tracker:
            # Clear everything except flat memory — move it to vertical center
            self.play(
                FadeOut(VGroup(reshape_text, new_stride, new_grid_label, grid, offsets)),
                flat_label.animate.to_edge(UP, buff=0.4),
                flat_cells.animate.move_to(ORIGIN + UP * 0.3),
                run_time=0.6,
            )

            transpose_title = Text(
                ".T — transpose swaps strides: (32, 8) → (8, 32)",
                font_size=18, color=ACCENT_ORANGE,
            )
            transpose_title.to_edge(UP, buff=0.8)

            self.play(
                FadeOut(flat_label),
                FadeIn(transpose_title),
                run_time=0.3,
            )

            # Normal path: green line ABOVE cells
            normal_label = Text("Normal order: 0 → 1 → 2 → ... → 11", font_size=16, color=ACCENT_GREEN)
            normal_label.next_to(flat_cells, UP, buff=0.8)

            normal_path = VMobject(stroke_color=ACCENT_GREEN, stroke_width=3.5, stroke_opacity=0.8)
            normal_points = [flat_cells[i].get_center() + UP * 0.42 for i in range(12)]
            normal_path.set_points_as_corners(normal_points)

            cursor_normal = Dot(color=ACCENT_GREEN, radius=0.14)
            cursor_normal.move_to(flat_cells[0].get_center())

            self.play(FadeIn(normal_label), FadeIn(cursor_normal), run_time=0.3)

            sweep_time = max(1.5, tracker.get_remaining_duration(buff=-0.5))
            self.play(
                Create(normal_path),
                cursor_normal.animate(rate_func=rate_functions.linear).move_to(
                    flat_cells[11].get_center()
                ),
                run_time=sweep_time,
            )

        # --- Zigzag section ---
        transpose_order = [0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7, 11]

        zigzag_label = Text(
            "Transpose order: 0 → 4 → 8 → 1 → 5 → 9 → 2 → ...",
            font_size=16, color=ACCENT_RED,
        )
        zigzag_label.next_to(flat_cells, DOWN, buff=1.2)

        cursor_t = Dot(color=ACCENT_RED, radius=0.14)
        cursor_t.move_to(flat_cells[0].get_center())

        with self.voiceover(
            text="But after transpose, the strides swap. "
                 "Now the CPU zigzags through memory. "
                 "It reads zero, then jumps forward to four, then to eight. "
                 "Then all the way back to one, forward to five, then nine. "
                 "Back to two, six, ten. Back to three, seven, eleven. "
                 "Same data, completely different access pattern. "
                 "That's why transposed arrays can be slower."
        ) as tracker:
            self.play(
                FadeOut(cursor_normal),
                FadeIn(cursor_t),
                FadeIn(zigzag_label),
                run_time=0.3,
            )

            # Animate cursor step by step with jump lines that fade out
            # Each jump draws a line, previous line fades when new one appears
            line_y = flat_cells[0].get_center()[1] - 0.45  # flat line below cells
            prev_line = None

            for step in range(len(transpose_order)):
                cell_idx = transpose_order[step]
                is_backward = step > 0 and cell_idx < transpose_order[step - 1]
                move_time = 0.6 if is_backward else 0.4

                # Draw jump line from previous cell to current cell
                if step > 0:
                    prev_idx = transpose_order[step - 1]
                    start_pt = flat_cells[prev_idx].get_center()[0]
                    end_pt = flat_cells[cell_idx].get_center()[0]
                    jump_line = Line(
                        [start_pt, line_y, 0], [end_pt, line_y, 0],
                        color=ACCENT_RED, stroke_width=3, stroke_opacity=0.8,
                    )
                    # Arrow tip on the line
                    jump_arrow = Arrow(
                        [start_pt, line_y, 0], [end_pt, line_y, 0],
                        color=ACCENT_RED, stroke_width=3,
                        max_tip_length_to_length_ratio=0.08,
                        buff=0,
                    )

                    fade_anims = [FadeOut(prev_line)] if prev_line else []
                    self.play(
                        *fade_anims,
                        Create(jump_arrow),
                        cursor_t.animate.move_to(flat_cells[cell_idx].get_center()),
                        run_time=move_time,
                    )
                    prev_line = jump_arrow
                else:
                    self.play(
                        cursor_t.animate.move_to(flat_cells[cell_idx].get_center()),
                        run_time=0.3,
                    )

                self.play(
                    Flash(flat_cells[cell_idx], color=ACCENT_RED, flash_radius=0.25, run_time=0.2),
                    run_time=0.2,
                )

            # Fade out last line
            if prev_line:
                self.play(FadeOut(prev_line), run_time=0.2)

            # Flash both paths for contrast
            self.play(
                Indicate(normal_path, color=ACCENT_GREEN, scale_factor=1.02),
                run_time=0.5,
            )
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 6: Takeaway + Outro
        # ══════════════════════════════════════════════════════════════════════

        prev_all = VGroup(
            flat_cells, transpose_title,
            normal_label, normal_path,
            zigzag_label, cursor_t,
        )

        takeaway = Text(
            "Strides = a view recipe\nReshape & transpose are free — no copies",
            font_size=28, color=ACCENT_GREEN, weight="BOLD",
        )

        with self.voiceover(
            text="Remember: strides are just a view recipe. "
                 "Reshape and transpose are free because no data is copied. "
                 "That's the power of NumPy's memory model."
        ) as tracker:
            self.play(FadeOut(prev_all), FadeIn(takeaway), run_time=0.8)
            hold = max(1.0, tracker.get_remaining_duration(buff=-1.5))
            self.wait(hold)
            nxt = Text("NumPy in 60s", font_size=SUBTITLE_SIZE, color=ACCENT_BLUE, weight="BOLD")
            self.play(FadeOut(takeaway), FadeIn(nxt, shift=UP * 0.3), run_time=0.8)

        self.play(FadeOut(nxt), run_time=0.8)
