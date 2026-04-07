"""
Episode 05 — Strides: How NumPy Navigates Memory
==================================================
Flat memory with stride cursors, reshape animation,
transpose zigzag.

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
    NumPy60Scene, intro_sequence, outro_sequence,
    make_memory_cell, make_memory_row, make_code_block,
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

        # ── 0:00-0:03  Intro ────────────────────────────────────────────────
        intro_sequence(self, "Strides: Memory Navigation", episode_num=5)

        # ── 0:03-0:07  Brief code flash ─────────────────────────────────────
        code = make_code_block(
            "a = np.arange(12).reshape(3, 4)\n"
            "print(a.strides)  # (32, 8)"
        )
        code.scale(0.85).to_edge(UP, buff=0.4)
        self.play(FadeIn(code, shift=UP * 0.2), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(code), run_time=0.4)

        # ── 0:07-0:25  Core viz: flat memory + stride markers ───────────────
        # Flat memory row
        flat_label = Text("Flat memory (12 x float64)", font_size=LABEL_SIZE, color=TEXT_DIM)
        flat_label.to_edge(UP, buff=0.4)

        flat_cells = make_flat_memory(12, cell_width=0.55, cell_height=0.5)
        flat_cells.shift(DOWN * 0.2)

        # Byte offset labels below
        offsets = VGroup()
        for i, cell in enumerate(flat_cells):
            lbl = Text(f"{i*8}", font_size=9, color=TEXT_DIM)
            lbl.next_to(cell, DOWN, buff=0.04)
            offsets.add(lbl)

        self.play(FadeIn(flat_label), run_time=0.3)
        self.play(
            LaggedStart(*[FadeIn(c, shift=UP * 0.05) for c in flat_cells], lag_ratio=0.04),
            run_time=0.8,
        )
        self.play(FadeIn(offsets), run_time=0.3)

        # 2D grid interpretation above
        grid_label = Text("reshape(3, 4)", font_size=LABEL_SIZE, color=ACCENT_GREEN)
        grid_label.shift(UP * 3)

        row_colors = [ACCENT_BLUE, ACCENT_GREEN, ACCENT_ORANGE]
        grid = make_2d_grid(3, 4, list(range(12)), row_colors, cell_width=0.55, cell_height=0.5)
        grid.next_to(grid_label, DOWN, buff=0.15)

        # Color the flat cells to match rows
        for r in range(3):
            for c in range(4):
                idx = r * 4 + c
                color = row_colors[r]
                flat_cells[idx][0].set_fill(color, opacity=0.25)
                flat_cells[idx][0].set_stroke(color)

        self.play(FadeIn(grid_label), run_time=0.2)
        self.play(
            LaggedStart(*[FadeIn(row, shift=DOWN * 0.1) for row in grid], lag_ratio=0.15),
            run_time=0.8,
        )
        self.wait(0.3)

        # Row stride animation: cursor jumps 4 cells (32 bytes)
        stride_label = Text("strides = (32, 8)", font_size=BODY_SIZE, color=ACCENT_YELLOW)
        stride_label.shift(DOWN * 1.5)
        self.play(FadeIn(stride_label), run_time=0.3)

        cursor = Dot(color=ACCENT_YELLOW, radius=0.15)
        cursor.move_to(flat_cells[0].get_center())
        self.play(FadeIn(cursor), run_time=0.2)

        # Row stride jumps: 0 → 4 → 8
        row_stride_label = Text("stride[0] = 32 bytes (jump 4 cells = next row)", font_size=14, color=ACCENT_RED)
        row_stride_label.shift(DOWN * 2.2)
        self.play(FadeIn(row_stride_label), run_time=0.3)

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
                run_time=0.5,
            )

        self.wait(0.3)

        # Col stride: 0 → 1 → 2 → 3
        self.play(
            FadeOut(row_stride_label),
            cursor.animate.move_to(flat_cells[0].get_center()),
            run_time=0.3,
        )

        col_stride_label = Text("stride[1] = 8 bytes (jump 1 cell = next col)", font_size=14, color=ACCENT_PURPLE)
        col_stride_label.shift(DOWN * 2.2)
        self.play(FadeIn(col_stride_label), run_time=0.3)

        for target_idx in [1, 2, 3]:
            self.play(
                cursor.animate.move_to(flat_cells[target_idx].get_center()),
                Flash(flat_cells[target_idx], color=ACCENT_PURPLE, flash_radius=0.2, run_time=0.15),
                run_time=0.3,
            )

        self.wait(0.3)

        # ── 0:25-0:40  Reshape animation ────────────────────────────────────
        # Clean up stride arrows and labels
        self.play(
            FadeOut(cursor), FadeOut(col_stride_label), FadeOut(stride_label),
            run_time=0.3,
        )

        # Morph grid from 3x4 to 4x3
        reshape_text = Text("reshape(4, 3) — same data!", font_size=BODY_SIZE, color=ACCENT_YELLOW)
        reshape_text.shift(DOWN * 1.5)

        row_colors_new = [ACCENT_BLUE, ACCENT_GREEN, ACCENT_ORANGE, ACCENT_PURPLE]
        grid_new = make_2d_grid(4, 3, list(range(12)), row_colors_new, cell_width=0.55, cell_height=0.5)
        grid_new.move_to(grid.get_center())

        new_stride = Text("strides = (24, 8)", font_size=BODY_SIZE, color=ACCENT_YELLOW)
        new_stride.shift(DOWN * 2.2)

        # Recolor flat cells to match new row grouping
        flat_cells_copy = flat_cells.copy()
        for r in range(4):
            for c in range(3):
                idx = r * 3 + c
                color = row_colors_new[r]
                flat_cells_copy[idx][0].set_fill(color, opacity=0.25)
                flat_cells_copy[idx][0].set_stroke(color)

        same_data_flash = Text("Same memory!", font_size=24, color=ACCENT_YELLOW, weight="BOLD")
        same_data_flash.next_to(flat_cells, DOWN, buff=0.8)

        self.play(FadeIn(reshape_text), run_time=0.3)
        self.play(
            Transform(grid, grid_new),
            FadeOut(grid_label),
            run_time=1.0,
        )

        new_grid_label = Text("reshape(4, 3)", font_size=LABEL_SIZE, color=ACCENT_PURPLE)
        new_grid_label.move_to(grid_label.get_center())
        self.play(FadeIn(new_grid_label), run_time=0.2)

        # Flash: memory stays the same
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
        self.wait(0.5)
        self.play(FadeOut(same_data_flash), run_time=0.2)

        # ── 0:40-0:52  Transpose zigzag ─────────────────────────────────────
        self.play(
            FadeOut(VGroup(reshape_text, new_stride, new_grid_label)),
            run_time=0.3,
        )

        transpose_text = Text(".T — transpose (swap strides!)", font_size=BODY_SIZE, color=ACCENT_ORANGE)
        transpose_text.shift(DOWN * 1.5)
        self.play(FadeIn(transpose_text), run_time=0.3)

        t_stride = Text("strides: (32, 8) → (8, 32)", font_size=20, color=ACCENT_ORANGE)
        t_stride.shift(DOWN * 2.2)
        self.play(FadeIn(t_stride), run_time=0.3)

        # Show cursor path for normal access (linear)
        cursor_normal = Dot(color=ACCENT_GREEN, radius=0.12)
        cursor_normal.move_to(flat_cells[0].get_center())
        normal_label = Text("Normal: linear sweep", font_size=14, color=ACCENT_GREEN)
        normal_label.shift(DOWN * 2.8)

        self.play(FadeIn(cursor_normal), FadeIn(normal_label), run_time=0.2)

        # Trace normal path (0,1,2,...,11)
        normal_path = VMobject(stroke_color=ACCENT_GREEN, stroke_width=2, stroke_opacity=0.6)
        normal_points = [flat_cells[i].get_center() + UP * 0.35 for i in range(12)]
        normal_path.set_points_as_corners(normal_points)

        self.play(
            Create(normal_path),
            cursor_normal.animate(rate_func=rate_functions.linear).move_to(
                flat_cells[11].get_center()
            ),
            run_time=1.5,
        )
        self.wait(0.2)

        # Now transpose access pattern: column-major order 0,4,8,1,5,9,2,6,10,3,7,11
        # For a 3x4 array transposed, reading rows of the transpose means reading columns of original
        transpose_order = [0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7, 11]

        cursor_t = Dot(color=ACCENT_RED, radius=0.12)
        cursor_t.move_to(flat_cells[0].get_center())
        t_path_label = Text("Transpose: zigzag!", font_size=14, color=ACCENT_RED)
        t_path_label.next_to(normal_label, DOWN, buff=0.15)

        zigzag_path = VMobject(stroke_color=ACCENT_RED, stroke_width=2, stroke_opacity=0.6)
        zigzag_points = [flat_cells[i].get_center() + DOWN * 0.35 for i in transpose_order]
        zigzag_path.set_points_as_corners(zigzag_points)

        self.play(
            FadeIn(cursor_t), FadeIn(t_path_label),
            FadeOut(cursor_normal),
            run_time=0.2,
        )
        self.play(
            Create(zigzag_path),
            cursor_t.animate(rate_func=rate_functions.linear).move_to(
                flat_cells[transpose_order[-1]].get_center()
            ),
            run_time=2.0,
        )

        # Visual contrast
        self.play(
            Indicate(normal_path, color=ACCENT_GREEN, scale_factor=1.02),
            run_time=0.3,
        )
        self.play(
            Indicate(zigzag_path, color=ACCENT_RED, scale_factor=1.02),
            run_time=0.3,
        )
        self.wait(0.3)

        # ── 0:52-0:57  Key takeaway ─────────────────────────────────────────
        prev_all = VGroup(
            flat_label, flat_cells, offsets, grid,
            transpose_text, t_stride, normal_label, t_path_label,
            normal_path, zigzag_path, cursor_t,
        )
        self.play(FadeOut(prev_all), run_time=0.5)

        takeaway = Text(
            "Strides = a view recipe\nReshape & transpose are free — no copies",
            font_size=28, color=ACCENT_GREEN, weight="BOLD",
        )
        self.play(Write(takeaway), run_time=1.0)
        self.wait(1.5)
        self.play(FadeOut(takeaway), run_time=0.5)

        # ── 0:57-1:00  Outro ────────────────────────────────────────────────
        outro_sequence(self)
