"""
Episode 04 — Broadcasting: Math Between Mismatched Shapes
==========================================================
RULES:
  1. No black frames — visuals ALWAYS on screen during speech
  2. Animations stretch to fill voiceover duration
  3. Crossfade between sections (no gaps)
  4. Specific visuals match specific speech content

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
)
import numpy as np

from numpy60.styles import (
    NumPy60Scene, make_title_card, make_code_block,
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


class Ep04BroadcastingScene(NumPy60Scene):

    def construct(self):

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1: Intro + code flash (one voiceover, no gaps)
        # ══════════════════════════════════════════════════════════════════════

        card = make_title_card("Broadcasting", 4)
        code = make_code_block(
            "a = np.array([[1],[2],[3]])   # (3,1)\n"
            "b = np.array([10,20,30,40])   # (1,4)\n"
            "c = a + b                     # (3,4)!"
        )
        code.scale(0.8).to_edge(UP, buff=0.4)

        with self.voiceover(
            text="How can you add a column to a row and get a matrix? "
                 "Broadcasting makes it work. "
                 "NumPy stretches mismatched shapes automatically, "
                 "no copies needed. Let's see how."
        ) as tracker:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            self.wait(0.8)
            self.play(FadeOut(card), FadeIn(code, shift=UP * 0.2), run_time=0.8)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2a: Show column vector a (3x1) — only a animates
        # ══════════════════════════════════════════════════════════════════════

        a_label = Text("a (3x1)", font_size=LABEL_SIZE, color=ACCENT_BLUE)
        a_vals = [1, 2, 3]
        a_cells = VGroup()
        for v in a_vals:
            cell = make_grid_cell(v, ACCENT_BLUE, width=0.75, height=0.6)
            a_cells.add(cell)
        a_cells.arrange(DOWN, buff=0.0)
        a_cells.shift(LEFT * 5 + DOWN * 0.3)
        a_label.next_to(a_cells, UP, buff=0.2)

        b_label = Text("b (1x4)", font_size=LABEL_SIZE, color=ACCENT_ORANGE)
        b_vals = [10, 20, 30, 40]
        b_cells = VGroup()
        for v in b_vals:
            cell = make_grid_cell(v, ACCENT_ORANGE, width=0.75, height=0.6)
            b_cells.add(cell)
        b_cells.arrange(RIGHT, buff=0.0)
        b_cells.shift(UP * 2.5 + RIGHT * 0.5)
        b_label.next_to(b_cells, LEFT, buff=0.3)

        with self.voiceover(
            text="Here's array a — a column with three rows. "
                 "Shape: three by one."
        ) as tracker:
            self.play(
                FadeOut(code),
                FadeIn(a_label),
                LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in a_cells], lag_ratio=0.15),
                run_time=1.0,
            )
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2b: Show row vector b (1x4) — only b animates
        # ══════════════════════════════════════════════════════════════════════

        with self.voiceover(
            text="And array b — a row with four columns. "
                 "Shape: one by four. "
                 "Completely different shapes."
        ) as tracker:
            self.play(
                FadeIn(b_label),
                LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in b_cells], lag_ratio=0.15),
                run_time=1.0,
            )
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3a: Stretch a rightward — ghost copies fill the grid
        # ══════════════════════════════════════════════════════════════════════

        grid_origin = RIGHT * 0.5 + DOWN * 0.3
        cell_w, cell_h = 0.75, 0.6

        # Build ghost copies of column a stretching right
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

        with self.voiceover(
            text="NumPy stretches a to the right. "
                 "It virtually copies the column across four columns, "
                 "filling a three-by-four grid."
        ) as tracker:
            stretch_text = Text("stretch a rightward", font_size=16, color=ACCENT_BLUE)
            stretch_text.next_to(a_cells, DOWN, buff=0.4)
            self.play(FadeIn(stretch_text), run_time=0.3)

            for col_idx, col_group in enumerate(a_ghosts):
                self.play(
                    LaggedStart(*[
                        TransformFromCopy(a_cells[row], col_group[row])
                        for row in range(3)
                    ], lag_ratio=0.05),
                    run_time=0.5 if col_idx == 0 else 0.3,
                )

            self.play(FadeOut(stretch_text), run_time=0.2)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3b: Stretch b downward — ghost copies fill the grid
        # ══════════════════════════════════════════════════════════════════════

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

        with self.voiceover(
            text="Then b stretches downward. "
                 "The single row is virtually copied into three rows. "
                 "Now both arrays fill the same three-by-four shape."
        ) as tracker:
            stretch_text2 = Text("stretch b downward", font_size=16, color=ACCENT_ORANGE)
            stretch_text2.next_to(b_cells, RIGHT, buff=0.4)
            self.play(FadeIn(stretch_text2), run_time=0.3)

            for row_idx, row_group in enumerate(b_ghosts):
                self.play(
                    LaggedStart(*[
                        TransformFromCopy(b_cells[col], row_group[col])
                        for col in range(4)
                    ], lag_ratio=0.05),
                    run_time=0.5 if row_idx == 0 else 0.3,
                )

            self.play(FadeOut(stretch_text2), run_time=0.2)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3c: Addition — ghosts merge into result grid
        # ══════════════════════════════════════════════════════════════════════

        plus_text = Text("+", font_size=40, color=ACCENT_YELLOW, weight="BOLD")
        plus_text.next_to(a_cells, RIGHT, buff=0.3).shift(UP * 0.2)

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

        result_label = Text("c (3x4)", font_size=BODY_SIZE, color=ACCENT_GREEN, weight="BOLD")
        result_label.next_to(result_grid, DOWN, buff=0.3)

        with self.voiceover(
            text="Now add them element by element. "
                 "The ghost copies merge, and every cell gets its sum. "
                 "A three-by-four result, from a column and a row."
        ) as tracker:
            self.play(Write(plus_text), run_time=0.3)
            self.play(
                FadeOut(a_ghosts), FadeOut(b_ghosts),
                LaggedStart(*[FadeIn(c, scale=1.1) for c in result_grid], lag_ratio=0.03),
                run_time=1.2,
            )
            self.play(FadeIn(result_label), run_time=0.3)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4: Broadcasting rule — crossfade from grid viz
        # ══════════════════════════════════════════════════════════════════════

        prev = VGroup(
            a_label, a_cells, b_label, b_cells, plus_text,
            result_grid, result_label,
        )

        rule_title = Text("Broadcasting Rule", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        rule_title.to_edge(UP, buff=0.5)

        a_shape = Text("a:    3  x  1", font_size=BODY_SIZE, color=ACCENT_BLUE)
        b_shape = Text("b:    1  x  4", font_size=BODY_SIZE, color=ACCENT_ORANGE)
        line_sep = Line(LEFT * 1.5, RIGHT * 1.5, color=TEXT_DIM, stroke_width=1)
        r_shape = Text("c:    3  x  4", font_size=BODY_SIZE, color=ACCENT_GREEN, weight="BOLD")

        shape_group = VGroup(a_shape, b_shape, line_sep, r_shape)
        shape_group.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        shape_group.shift(LEFT * 2)

        rule1 = Text("Dims equal?  OK", font_size=18, color=ACCENT_GREEN)
        rule2 = Text("One is 1?    Stretch it!", font_size=18, color=ACCENT_YELLOW)
        rule3 = Text("Neither?     Error!", font_size=18, color=ACCENT_RED)
        rules = VGroup(rule1, rule2, rule3).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        rules.shift(RIGHT * 2.5 + UP * 0.3)

        with self.voiceover(
            text="Here's the rule. Align the shapes from the right. "
                 "If dimensions are equal, great. "
                 "If one dimension is 1, stretch it. "
                 "If neither matches, that's an error."
        ) as tracker:
            self.play(
                FadeOut(prev),
                FadeIn(rule_title),
                run_time=0.5,
            )
            self.play(FadeIn(a_shape), run_time=0.4)
            self.play(FadeIn(b_shape), run_time=0.4)
            self.play(
                LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in rules], lag_ratio=0.2),
                run_time=1.0,
            )
            self.play(FadeIn(line_sep), run_time=0.2)
            self.play(FadeIn(r_shape), run_time=0.4)
            self.play(
                Indicate(r_shape, color=ACCENT_GREEN, scale_factor=1.1),
                run_time=0.5,
            )
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5a: Example 1 — scalar + array
        #   Show inputs → stretch → arrows mapping inputs to outputs
        # ══════════════════════════════════════════════════════════════════════

        prev2 = VGroup(rule_title, a_shape, b_shape, line_sep, r_shape, rules)

        ex1_title = Text("Example: Scalar + Array", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        ex1_title.to_edge(UP, buff=0.4)

        cw, ch = 0.9, 0.65

        # --- INPUT ROW (top) ---
        # Scalar on far left
        scalar = make_grid_cell("5", ACCENT_PURPLE, width=cw, height=ch)
        scalar.move_to(LEFT * 4.5 + UP * 1.5)
        scalar_lbl = Text("scalar", font_size=14, color=TEXT_DIM)
        scalar_lbl.next_to(scalar, UP, buff=0.08)

        plus1 = Text("+", font_size=32, color=ACCENT_YELLOW, weight="BOLD")
        plus1.move_to(LEFT * 3.0 + UP * 1.5)

        # Array [1, 2, 3]
        arr_vals = [1, 2, 3]
        arr_cells = VGroup()
        for v in arr_vals:
            arr_cells.add(make_grid_cell(str(v), ACCENT_BLUE, width=cw, height=ch))
        arr_cells.arrange(RIGHT, buff=0.0)
        arr_cells.move_to(LEFT * 0.5 + UP * 1.5)
        arr_lbl = Text("array (3,)", font_size=14, color=TEXT_DIM)
        arr_lbl.next_to(arr_cells, UP, buff=0.08)

        # --- OUTPUT ROW (bottom) ---
        res_vals = [6, 7, 8]
        result_cells = VGroup()
        for v in res_vals:
            result_cells.add(make_grid_cell(str(v), ACCENT_GREEN, width=cw, height=ch))
        result_cells.arrange(RIGHT, buff=0.0)
        result_cells.move_to(LEFT * 0.5 + DOWN * 1.5)
        res_lbl = Text("result (3,)", font_size=14, color=ACCENT_GREEN)
        res_lbl.next_to(result_cells, DOWN, buff=0.08)

        # --- MAPPING ARROWS: scalar → each output, array[i] → output[i] ---
        # Plus math labels on each result
        map_arrows_scalar = VGroup()
        map_arrows_arr = VGroup()
        math_labels = VGroup()

        for i in range(3):
            # Arrow from scalar to output[i]
            a_s = Arrow(
                scalar.get_bottom() + DOWN * 0.08,
                result_cells[i].get_top() + UP * 0.08 + LEFT * 0.15,
                buff=0.05, color=ACCENT_PURPLE, stroke_width=1.5,
                max_tip_length_to_length_ratio=0.12,
            )
            map_arrows_scalar.add(a_s)

            # Arrow from arr[i] to output[i]
            a_a = Arrow(
                arr_cells[i].get_bottom() + DOWN * 0.08,
                result_cells[i].get_top() + UP * 0.08 + RIGHT * 0.15,
                buff=0.05, color=ACCENT_BLUE, stroke_width=1.5,
                max_tip_length_to_length_ratio=0.12,
            )
            map_arrows_arr.add(a_a)

            # Math label: "5+1=6"
            ml = Text(f"5+{arr_vals[i]}={res_vals[i]}", font_size=12, color=ACCENT_GREEN)
            ml.move_to((arr_cells[i].get_bottom() + result_cells[i].get_top()) / 2 + RIGHT * 0.7)
            math_labels.add(ml)

        with self.voiceover(
            text="Here's a simple one. Five plus the array one, two, three. "
                 "The scalar five maps to every output element. "
                 "Each array element maps to its matching position. "
                 "Five plus one gives six. Five plus two gives seven. "
                 "Five plus three gives eight."
        ) as tracker:
            self.play(FadeOut(prev2), FadeIn(ex1_title), run_time=0.4)
            # Show inputs
            self.play(
                FadeIn(scalar), FadeIn(scalar_lbl),
                FadeIn(plus1),
                FadeIn(arr_cells), FadeIn(arr_lbl),
                run_time=0.6,
            )
            # Show result row (empty first, then fill one by one)
            self.play(FadeIn(res_lbl), run_time=0.2)

            # Animate each mapping: scalar→out, arr→out, result appears
            for i in range(3):
                self.play(
                    Indicate(scalar, color=ACCENT_PURPLE, scale_factor=1.08),
                    GrowArrow(map_arrows_scalar[i]),
                    run_time=0.4,
                )
                self.play(
                    Indicate(arr_cells[i], color=ACCENT_BLUE, scale_factor=1.08),
                    GrowArrow(map_arrows_arr[i]),
                    run_time=0.4,
                )
                self.play(
                    FadeIn(result_cells[i], scale=1.2),
                    FadeIn(math_labels[i]),
                    Flash(result_cells[i], color=ACCENT_GREEN, flash_radius=0.3, run_time=0.3),
                    run_time=0.4,
                )

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5b: Example 2 — matrix + row
        #   Show inputs → stretch → arrows mapping to output grid
        # ══════════════════════════════════════════════════════════════════════

        prev3 = VGroup(
            ex1_title, scalar, scalar_lbl, plus1, arr_cells, arr_lbl,
            map_arrows_scalar, map_arrows_arr,
            result_cells, res_lbl, math_labels,
        )

        ex2_title = Text("Example: Matrix + Row", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        ex2_title.to_edge(UP, buff=0.4)

        cw2, ch2 = 0.85, 0.58

        # --- INPUTS (top area, side by side) ---
        # Matrix (2x3) on the left
        mat_data = [[10, 20, 30], [40, 50, 60]]
        mat_cells = VGroup()
        for r in range(2):
            for c in range(3):
                cell = make_grid_cell(str(mat_data[r][c]), ACCENT_BLUE, width=cw2, height=ch2, font_size=14)
                cell.move_to(LEFT * 3.0 + RIGHT * c * cw2 + UP * 1.6 + DOWN * r * ch2)
                mat_cells.add(cell)
        mat_lbl = Text("matrix (2,3)", font_size=14, color=TEXT_DIM)
        mat_lbl.next_to(mat_cells, UP, buff=0.08)

        plus_m = Text("+", font_size=28, color=ACCENT_YELLOW, weight="BOLD")
        plus_m.move_to(LEFT * 0.5 + UP * 1.6)

        # Row (3,) to the right of +
        row_data = [1, 2, 3]
        row_cells = VGroup()
        for c in range(3):
            cell = make_grid_cell(str(row_data[c]), ACCENT_ORANGE, width=cw2, height=ch2, font_size=14)
            cell.move_to(RIGHT * 1.5 + RIGHT * c * cw2 + UP * 1.6)
            row_cells.add(cell)
        row_lbl = Text("row (3,)", font_size=14, color=TEXT_DIM)
        row_lbl.next_to(row_cells, UP, buff=0.08)

        # --- OUTPUT GRID (below inputs, centered) ---
        res_data = [[11, 22, 33], [41, 52, 63]]
        res_cells = VGroup()
        output_center_x = (mat_cells.get_center()[0] + row_cells.get_center()[0]) / 2
        for r in range(2):
            for c in range(3):
                cell = make_grid_cell(str(res_data[r][c]), ACCENT_GREEN, width=cw2, height=ch2, font_size=14)
                cell.move_to([output_center_x - cw2 + c * cw2, -1.2 - r * ch2, 0])
                res_cells.add(cell)

        equals_m = Text("=", font_size=28, color=TEXT_PRIMARY, weight="BOLD")
        equals_m.next_to(res_cells, UP, buff=0.2)
        res_out_lbl = Text("result (2,3)", font_size=14, color=ACCENT_GREEN)
        res_out_lbl.next_to(res_cells, DOWN, buff=0.08)

        # --- MAPPING ARROWS: downward from inputs to output ---
        map_arrows_mat = VGroup()
        map_arrows_row = VGroup()

        for r in range(2):
            for c in range(3):
                idx = r * 3 + c
                # Arrow from matrix cell down to result cell
                a_m = Arrow(
                    mat_cells[idx].get_bottom() + DOWN * 0.05,
                    res_cells[idx].get_top() + UP * 0.05 + LEFT * 0.12,
                    buff=0.05, color=ACCENT_BLUE, stroke_width=1.3,
                    max_tip_length_to_length_ratio=0.1,
                )
                map_arrows_mat.add(a_m)

                # Arrow from row cell down to result cell
                a_r = Arrow(
                    row_cells[c].get_bottom() + DOWN * 0.05,
                    res_cells[idx].get_top() + UP * 0.05 + RIGHT * 0.12,
                    buff=0.05, color=ACCENT_ORANGE, stroke_width=1.3,
                    max_tip_length_to_length_ratio=0.1,
                )
                map_arrows_row.add(a_r)

        with self.voiceover(
            text="Now a bigger example. A two-by-three matrix plus a row of three. "
                 "The row broadcasts to every row of the matrix. "
                 "Watch the arrows: each row element maps down to its column in every output row. "
                 "Ten plus one is eleven. Twenty plus two is twenty-two. "
                 "Forty plus one is forty-one. The same row, reused for every row of the matrix."
        ) as tracker:
            self.play(FadeOut(prev3), FadeIn(ex2_title), run_time=0.4)
            # Show inputs
            self.play(
                LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in mat_cells], lag_ratio=0.04),
                FadeIn(mat_lbl), FadeIn(plus_m),
                run_time=0.6,
            )
            self.play(
                LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in row_cells], lag_ratio=0.08),
                FadeIn(row_lbl),
                run_time=0.5,
            )
            self.play(FadeIn(equals_m), FadeIn(res_out_lbl), run_time=0.2)

            # Animate row by row: highlight inputs, arrows down, result appears
            for r in range(2):
                mat_arrow_anims = []
                row_arrow_anims = []
                result_anims = []
                for c in range(3):
                    idx = r * 3 + c
                    mat_arrow_anims.append(GrowArrow(map_arrows_mat[idx]))
                    row_arrow_anims.append(GrowArrow(map_arrows_row[idx]))
                    result_anims.append(FadeIn(res_cells[idx], scale=1.15))

                # Highlight inputs for this row
                self.play(
                    *[Indicate(row_cells[c], color=ACCENT_ORANGE, scale_factor=1.08) for c in range(3)],
                    *[Indicate(mat_cells[r * 3 + c], color=ACCENT_BLUE, scale_factor=1.08) for c in range(3)],
                    run_time=0.4,
                )
                # Arrows fly down
                self.play(
                    *mat_arrow_anims,
                    *row_arrow_anims,
                    run_time=0.5,
                )
                # Results appear
                self.play(
                    *result_anims,
                    run_time=0.4,
                )

            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 6: Key takeaway + Outro (crossfade, no black frames)
        # ══════════════════════════════════════════════════════════════════════

        prev4 = VGroup(
            ex2_title, mat_cells, mat_lbl, plus_m, row_cells, row_lbl,
            equals_m, res_out_lbl, map_arrows_mat, map_arrows_row, res_cells,
        )

        takeaway = Text(
            "NumPy stretches dimensions of size 1\nto match — no copies made",
            font_size=28, color=ACCENT_GREEN, weight="BOLD",
        )

        with self.voiceover(
            text="Remember: NumPy stretches any dimension of size one "
                 "to match the other array. No data is actually copied. "
                 "Next up, strides."
        ) as tracker:
            self.play(FadeOut(prev4), FadeIn(takeaway), run_time=0.8)
            hold = max(1.0, tracker.get_remaining_duration(buff=-1.5))
            self.wait(hold)
            nxt = Text("Next: Strides", font_size=SUBTITLE_SIZE, color=ACCENT_ORANGE)
            self.play(FadeOut(takeaway), FadeIn(nxt, shift=UP * 0.3), run_time=0.8)

        self.play(FadeOut(nxt), run_time=0.8)
