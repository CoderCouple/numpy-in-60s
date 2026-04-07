"""
Episode 04 — Broadcasting: Math Between Mismatched Shapes
==========================================================
Grid stretching visualization, shape alignment rule,
quick broadcasting examples.

Render:  manim -qh numpy60/ep04_broadcasting.py Ep04BroadcastingScene
"""

from manim import (
    VGroup, Text, RoundedRectangle, Rectangle,
    Arrow, MathTex, Line, Dot,
    FadeIn, FadeOut, Write, Create, GrowArrow,
    Indicate, Flash, Transform, ReplacementTransform,
    TransformFromCopy,
    AnimationGroup, LaggedStart,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    rate_functions,
    GREEN, YELLOW,
)
import numpy as np

from numpy60.styles import (
    NumPy60Scene, intro_sequence, outro_sequence,
    make_memory_cell, make_code_block,
    BG_COLOR, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_GREEN,
    ACCENT_RED, ACCENT_YELLOW, ACCENT_PURPLE, TEXT_PRIMARY,
    TEXT_SECONDARY, TEXT_DIM,
    TITLE_SIZE, SUBTITLE_SIZE, BODY_SIZE, LABEL_SIZE,
)


def make_grid_cell(label, color, width=0.75, height=0.55, font_size=16):
    rect = RoundedRectangle(
        corner_radius=0.06, width=width, height=height,
        fill_color=color, fill_opacity=0.3,
        stroke_color=color, stroke_width=1.5,
    )
    txt = Text(str(label), font_size=font_size, color=TEXT_PRIMARY)
    txt.move_to(rect.get_center())
    return VGroup(rect, txt)


def make_grid(values_2d, color, cell_width=0.75, cell_height=0.55, font_size=16):
    """Create a 2D grid of cells from a 2D list."""
    rows = VGroup()
    for row_vals in values_2d:
        row = VGroup()
        for v in row_vals:
            cell = make_grid_cell(v, color, cell_width, cell_height, font_size)
            row.add(cell)
        row.arrange(RIGHT, buff=0.0)
        rows.add(row)
    rows.arrange(DOWN, buff=0.0)
    return rows


class Ep04BroadcastingScene(NumPy60Scene):

    def construct(self):

        # ── 0:00-0:03  Intro ────────────────────────────────────────────────
        intro_sequence(self, "Broadcasting", episode_num=4)

        # ── 0:03-0:07  Brief code flash ─────────────────────────────────────
        code = make_code_block(
            "a = np.array([[1],[2],[3]])   # (3,1)\n"
            "b = np.array([10,20,30,40])   # (1,4)\n"
            "c = a + b                     # (3,4)!"
        )
        code.scale(0.8).to_edge(UP, buff=0.4)

        self.play(FadeIn(code, shift=UP * 0.2), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(code), run_time=0.4)

        # ── 0:07-0:30  Core viz: grid stretching ────────────────────────────

        # Show array a as column (3x1) on the left
        a_label = Text("a (3x1)", font_size=LABEL_SIZE, color=ACCENT_BLUE)
        a_cells = VGroup()
        a_vals = [1, 2, 3]
        for v in a_vals:
            cell = make_grid_cell(v, ACCENT_BLUE, width=0.75, height=0.6)
            a_cells.add(cell)
        a_cells.arrange(DOWN, buff=0.0)
        a_cells.shift(LEFT * 5 + DOWN * 0.3)
        a_label.next_to(a_cells, UP, buff=0.2)

        # Show array b as row (1x4) on top
        b_label = Text("b (1x4)", font_size=LABEL_SIZE, color=ACCENT_ORANGE)
        b_cells = VGroup()
        b_vals = [10, 20, 30, 40]
        for v in b_vals:
            cell = make_grid_cell(v, ACCENT_ORANGE, width=0.75, height=0.6)
            b_cells.add(cell)
        b_cells.arrange(RIGHT, buff=0.0)
        b_cells.shift(UP * 2.5 + RIGHT * 0.5)
        b_label.next_to(b_cells, LEFT, buff=0.3)

        self.play(
            FadeIn(a_label), FadeIn(a_cells),
            FadeIn(b_label), FadeIn(b_cells),
            run_time=0.6,
        )
        self.wait(0.3)

        # Stretch animation: a column stretches right into 3x4
        # Position for the result grid
        grid_origin = RIGHT * 0.5 + DOWN * 0.3
        cell_w, cell_h = 0.75, 0.6

        # Ghost copies of column a stretching right
        a_ghosts = VGroup()
        for col in range(4):
            col_group = VGroup()
            for row in range(3):
                ghost = make_grid_cell(
                    a_vals[row], ACCENT_BLUE,
                    width=cell_w, height=cell_h, font_size=16,
                )
                ghost[0].set_fill(opacity=0.15)
                ghost[0].set_stroke(opacity=0.4)
                target_pos = grid_origin + RIGHT * col * cell_w + DOWN * row * cell_h
                ghost.move_to(target_pos)
                col_group.add(ghost)
            a_ghosts.add(col_group)

        # Animate column copies stretching right
        stretch_text = Text("stretch a rightward", font_size=16, color=ACCENT_BLUE)
        stretch_text.next_to(a_cells, DOWN, buff=0.4)
        self.play(FadeIn(stretch_text), run_time=0.3)

        for col_idx, col_group in enumerate(a_ghosts):
            self.play(
                LaggedStart(*[
                    TransformFromCopy(a_cells[row], col_group[row])
                    for row in range(3)
                ], lag_ratio=0.05),
                run_time=0.4 if col_idx == 0 else 0.25,
            )

        self.play(FadeOut(stretch_text), run_time=0.2)

        # Ghost copies of row b stretching down
        b_ghosts = VGroup()
        for row in range(3):
            row_group = VGroup()
            for col in range(4):
                ghost = make_grid_cell(
                    b_vals[col], ACCENT_ORANGE,
                    width=cell_w, height=cell_h, font_size=16,
                )
                ghost[0].set_fill(opacity=0.15)
                ghost[0].set_stroke(opacity=0.4)
                target_pos = grid_origin + RIGHT * col * cell_w + DOWN * row * cell_h
                ghost.move_to(target_pos)
                row_group.add(ghost)
            b_ghosts.add(row_group)

        stretch_text2 = Text("stretch b downward", font_size=16, color=ACCENT_ORANGE)
        stretch_text2.next_to(b_cells, RIGHT, buff=0.4)
        self.play(FadeIn(stretch_text2), run_time=0.3)

        for row_idx, row_group in enumerate(b_ghosts):
            self.play(
                LaggedStart(*[
                    TransformFromCopy(b_cells[col], row_group[col])
                    for col in range(4)
                ], lag_ratio=0.05),
                run_time=0.4 if row_idx == 0 else 0.25,
            )

        self.play(FadeOut(stretch_text2), run_time=0.2)
        self.wait(0.3)

        # Now show the addition result
        plus_text = Text("+", font_size=40, color=ACCENT_YELLOW, weight="BOLD")
        plus_text.next_to(a_cells, RIGHT, buff=0.3).shift(UP * 0.2)
        self.play(Write(plus_text), run_time=0.3)

        # Build result grid with sums
        result_vals = [[a + b for b in b_vals] for a in a_vals]
        result_grid = VGroup()
        for row in range(3):
            for col in range(4):
                val = result_vals[row][col]
                cell = make_grid_cell(
                    val, ACCENT_GREEN,
                    width=cell_w, height=cell_h, font_size=16,
                )
                target_pos = grid_origin + RIGHT * col * cell_w + DOWN * row * cell_h
                cell.move_to(target_pos)
                result_grid.add(cell)

        # Fade out ghosts, fade in result
        self.play(
            FadeOut(a_ghosts), FadeOut(b_ghosts),
            LaggedStart(*[FadeIn(c, scale=1.1) for c in result_grid], lag_ratio=0.03),
            run_time=1.0,
        )

        result_label = Text("c (3x4)", font_size=BODY_SIZE, color=ACCENT_GREEN, weight="BOLD")
        result_label.next_to(result_grid, DOWN, buff=0.3)
        self.play(FadeIn(result_label), run_time=0.3)
        self.wait(0.5)

        # ── 0:30-0:42  Rule visualization ───────────────────────────────────
        prev = VGroup(
            a_label, a_cells, b_label, b_cells, plus_text,
            result_grid, result_label,
        )
        self.play(FadeOut(prev), run_time=0.5)

        rule_title = Text("Broadcasting Rule", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        rule_title.to_edge(UP, buff=0.5)
        self.play(FadeIn(rule_title), run_time=0.3)

        # Shape alignment (right-aligned)
        a_shape = Text("a:    3  x  1", font_size=BODY_SIZE, color=ACCENT_BLUE)
        b_shape = Text("b:    1  x  4", font_size=BODY_SIZE, color=ACCENT_ORANGE)
        line_sep = Line(LEFT * 1.5, RIGHT * 1.5, color=TEXT_DIM, stroke_width=1)
        r_shape = Text("c:    3  x  4", font_size=BODY_SIZE, color=ACCENT_GREEN, weight="BOLD")

        shape_group = VGroup(a_shape, b_shape, line_sep, r_shape)
        shape_group.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        shape_group.shift(LEFT * 2)

        self.play(FadeIn(a_shape), run_time=0.3)
        self.play(FadeIn(b_shape), run_time=0.3)

        # Rule explanation on the right
        rule1 = Text("Dims equal?  OK", font_size=18, color=ACCENT_GREEN)
        rule2 = Text("One is 1?    Stretch it!", font_size=18, color=ACCENT_YELLOW)
        rule3 = Text("Neither?     Error!", font_size=18, color=ACCENT_RED)
        rules = VGroup(rule1, rule2, rule3).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        rules.shift(RIGHT * 2.5 + UP * 0.3)

        self.play(
            LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rules], lag_ratio=0.2),
            run_time=0.8,
        )

        # Show the check
        self.play(FadeIn(line_sep), run_time=0.2)
        self.play(FadeIn(r_shape), run_time=0.4)
        self.play(
            Indicate(r_shape, color=ACCENT_GREEN, scale_factor=1.1),
            run_time=0.5,
        )
        self.wait(0.5)

        # ── 0:42-0:52  Quick examples ───────────────────────────────────────
        prev2 = VGroup(rule_title, a_shape, b_shape, line_sep, r_shape, rules)
        self.play(FadeOut(prev2), run_time=0.4)

        # Example 1: scalar + array
        ex1_title = Text("Scalar + Array", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        ex1_title.to_edge(UP, buff=0.5)

        scalar = make_grid_cell("5", ACCENT_PURPLE, width=0.7, height=0.6)
        scalar.shift(LEFT * 4 + UP * 0.5)
        scalar_label = Text("scalar", font_size=14, color=TEXT_DIM)
        scalar_label.next_to(scalar, UP, buff=0.1)

        arr = VGroup()
        for v in [1, 2, 3]:
            c = make_grid_cell(str(v), ACCENT_BLUE, width=0.7, height=0.6)
            arr.add(c)
        arr.arrange(RIGHT, buff=0.0)
        arr.shift(LEFT * 1 + UP * 0.5)
        arr_label = Text("array (3,)", font_size=14, color=TEXT_DIM)
        arr_label.next_to(arr, UP, buff=0.1)

        plus = Text("+", font_size=30, color=ACCENT_YELLOW)
        plus.move_to((scalar.get_right() + arr.get_left()) / 2)

        # Scalar broadcasts to [5, 5, 5]
        broadcast_scalar = VGroup()
        for i in range(3):
            c = make_grid_cell("5", ACCENT_PURPLE, width=0.7, height=0.6)
            c[0].set_fill(opacity=0.15)
            c[0].set_stroke(opacity=0.4)
            c.move_to(arr[i].get_center() + DOWN * 1.5)
            broadcast_scalar.add(c)

        result_arr = VGroup()
        for v in [6, 7, 8]:
            c = make_grid_cell(str(v), ACCENT_GREEN, width=0.7, height=0.6)
            result_arr.add(c)
        result_arr.arrange(RIGHT, buff=0.0)
        result_arr.shift(RIGHT * 3 + UP * 0.5)

        equals = Text("=", font_size=30, color=TEXT_PRIMARY)
        equals.move_to((arr.get_right() + result_arr.get_left()) / 2)

        self.play(FadeIn(ex1_title), run_time=0.2)
        self.play(
            FadeIn(scalar), FadeIn(scalar_label),
            FadeIn(arr), FadeIn(arr_label),
            FadeIn(plus),
            run_time=0.4,
        )

        # Show broadcast
        self.play(
            LaggedStart(*[TransformFromCopy(scalar, bc) for bc in broadcast_scalar], lag_ratio=0.1),
            run_time=0.6,
        )
        self.play(
            FadeIn(equals), FadeIn(result_arr),
            FadeOut(broadcast_scalar),
            run_time=0.5,
        )
        self.wait(0.5)

        # Example 2: (4,3) + (3,)
        prev3 = VGroup(
            ex1_title, scalar, scalar_label, arr, arr_label,
            plus, equals, result_arr,
        )
        self.play(FadeOut(prev3), run_time=0.3)

        ex2_title = Text("Matrix + Row", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        ex2_title.to_edge(UP, buff=0.5)

        # Show shapes
        shape_a2 = Text("(4, 3) + (3,)  =  (4, 3)", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        shape_a2.shift(UP * 1.5)

        # Small visual: row duplicated 4 times
        row_orig = VGroup()
        for v in ["a", "b", "c"]:
            c = make_grid_cell(v, ACCENT_ORANGE, width=0.6, height=0.45, font_size=14)
            row_orig.add(c)
        row_orig.arrange(RIGHT, buff=0.0)
        row_orig.shift(LEFT * 2)

        rows_broadcast = VGroup()
        for r in range(4):
            row = VGroup()
            for v in ["a", "b", "c"]:
                c = make_grid_cell(v, ACCENT_ORANGE, width=0.6, height=0.45, font_size=14)
                c[0].set_fill(opacity=0.2 if r > 0 else 0.3)
                row.add(c)
            row.arrange(RIGHT, buff=0.0)
            rows_broadcast.add(row)
        rows_broadcast.arrange(DOWN, buff=0.0)
        rows_broadcast.shift(RIGHT * 2)

        arrow_bc = Arrow(
            row_orig.get_right() + RIGHT * 0.2,
            rows_broadcast.get_left() + LEFT * 0.2,
            buff=0.1, color=ACCENT_YELLOW, stroke_width=2,
        )
        bc_text = Text("broadcast\n4 times", font_size=14, color=ACCENT_YELLOW)
        bc_text.next_to(arrow_bc, UP, buff=0.1)

        self.play(FadeIn(ex2_title), FadeIn(shape_a2), run_time=0.3)
        self.play(FadeIn(row_orig), run_time=0.3)
        self.play(
            GrowArrow(arrow_bc), FadeIn(bc_text),
            LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows_broadcast], lag_ratio=0.1),
            run_time=0.8,
        )
        self.wait(0.5)

        # ── 0:52-0:57  Key takeaway ─────────────────────────────────────────
        prev4 = VGroup(
            ex2_title, shape_a2, row_orig, arrow_bc, bc_text, rows_broadcast,
        )
        self.play(FadeOut(prev4), run_time=0.4)

        takeaway = Text(
            "NumPy stretches dimensions of size 1\nto match — no copies made",
            font_size=28, color=ACCENT_GREEN, weight="BOLD",
        )
        self.play(Write(takeaway), run_time=1.0)
        self.wait(1.5)
        self.play(FadeOut(takeaway), run_time=0.5)

        # ── 0:57-1:00  Outro ────────────────────────────────────────────────
        outro_sequence(self, next_topic="Strides")
