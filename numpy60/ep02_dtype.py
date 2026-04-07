"""
Episode 02 — dtype: How NumPy Stores Data in Memory
=====================================================
RULES:
  1. No black frames — visuals ALWAYS on screen during speech
  2. Animations stretch to fill voiceover duration
  3. Crossfade between sections (no gaps)
  4. Specific visuals match specific speech content

Render:  manim -qh numpy60/ep02_dtype.py Ep02DtypeScene
"""

from manim import (
    VGroup, Text, Rectangle, RoundedRectangle,
    Line, Arrow, Brace, MathTex,
    FadeIn, FadeOut, Write, Create, GrowArrow,
    Indicate, Flash, Transform, ReplacementTransform,
    AnimationGroup, LaggedStart, TransformFromCopy,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    rate_functions,
)
import numpy as np

from numpy60.styles import (
    NumPy60Scene, make_title_card,
    make_memory_cell, make_memory_row, make_code_block,
    BG_COLOR, ACCENT_BLUE, ACCENT_ORANGE, ACCENT_GREEN,
    ACCENT_RED, ACCENT_YELLOW, ACCENT_PURPLE, TEXT_PRIMARY,
    TEXT_SECONDARY, TEXT_DIM, MEMORY_CELL_COLOR,
    TITLE_SIZE, SUBTITLE_SIZE, BODY_SIZE, LABEL_SIZE,
)


def make_byte_cell(label: str, color: str, width=0.45, height=0.5):
    """Single byte cell for memory visualization."""
    rect = RoundedRectangle(
        corner_radius=0.04, width=width, height=height,
        fill_color=color, fill_opacity=0.35,
        stroke_color=color, stroke_width=1.5,
    )
    txt = Text(str(label), font_size=12, color=TEXT_PRIMARY)
    txt.move_to(rect.get_center())
    return VGroup(rect, txt)


def make_byte_group(byte_labels: list, color: str, value_label: str):
    """Group of byte cells with a value label brace on top."""
    cells = VGroup(*[make_byte_cell(b, color) for b in byte_labels])
    cells.arrange(RIGHT, buff=0.0)
    brace = Brace(cells, UP, buff=0.08, color=color)
    val = Text(value_label, font_size=16, color=color, weight="BOLD")
    val.next_to(brace, UP, buff=0.05)
    return VGroup(cells, brace, val)


class Ep02DtypeScene(NumPy60Scene):

    def construct(self):

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 1: Intro + code flash (one voiceover, no gaps)
        # ══════════════════════════════════════════════════════════════════════

        card = make_title_card("dtype: Memory Under the Hood", 2)
        code = make_code_block(
            "a = np.array([1, 2, 3], dtype=np.int32)\n"
            "print(a.itemsize)  # 4 bytes"
        )
        code.scale(0.85).to_edge(UP, buff=0.5)

        with self.voiceover(
            text="Every element in a NumPy array has a dtype. "
                 "It tells NumPy exactly how many bytes to use, "
                 "and how to interpret each one. "
                 "Let's look inside the memory."
        ) as tracker:
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.0)
            self.wait(0.8)
            self.play(FadeOut(card), FadeIn(code, shift=UP * 0.2), run_time=0.8)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 2: int32 byte-level visualization
        # ══════════════════════════════════════════════════════════════════════

        section_label = Text("int32 — 4 bytes per element", font_size=BODY_SIZE, color=ACCENT_BLUE)
        section_label.to_edge(UP, buff=0.4)

        int32_bytes = [
            ["01", "00", "00", "00"],
            ["02", "00", "00", "00"],
            ["03", "00", "00", "00"],
        ]
        int32_colors = [ACCENT_BLUE, ACCENT_PURPLE, ACCENT_ORANGE]
        int32_values = ["1", "2", "3"]

        int32_groups = VGroup()
        for bytes_list, color, val in zip(int32_bytes, int32_colors, int32_values):
            g = make_byte_group(bytes_list, color, val)
            int32_groups.add(g)
        int32_groups.arrange(RIGHT, buff=0.15)
        int32_groups.shift(UP * 0.5)

        byte_offsets = VGroup()
        offset = 0
        for group in int32_groups:
            for cell in group[0]:
                lbl = Text(f"+{offset}", font_size=10, color=TEXT_DIM)
                lbl.next_to(cell, DOWN, buff=0.05)
                byte_offsets.add(lbl)
                offset += 1

        all_cells_flat = VGroup(*[cell for g in int32_groups for cell in g[0]])
        total_brace = Brace(all_cells_flat, DOWN, buff=0.35, color=ACCENT_GREEN)
        total_label = Text("12 bytes total", font_size=16, color=ACCENT_GREEN)
        total_label.next_to(total_brace, DOWN, buff=0.08)

        with self.voiceover(
            text="With int32, each integer takes exactly 4 bytes. "
                 "The number 1 is stored as four bytes: 01, 00, 00, 00 in little-endian order. "
                 "Same for 2 and 3. Three integers, twelve bytes total. "
                 "Every element is the exact same size. No exceptions."
        ) as tracker:
            # Crossfade: code out, int32 viz in
            self.play(
                FadeOut(code),
                FadeIn(section_label),
                run_time=0.5,
            )
            for i, group in enumerate(int32_groups):
                self.play(
                    LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in group[0]], lag_ratio=0.08),
                    run_time=0.6,
                )
                self.play(FadeIn(group[1]), FadeIn(group[2]), run_time=0.4)

            self.play(FadeIn(byte_offsets), run_time=0.4)
            self.play(FadeIn(total_brace), FadeIn(total_label), run_time=0.5)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 3: Type casting — int32 to float64
        # int32 stays on screen, float64 appears below with cast arrows
        # ══════════════════════════════════════════════════════════════════════

        morph_label = Text(
            "float64 — 8 bytes per element", font_size=BODY_SIZE, color=ACCENT_GREEN,
        )
        morph_label.to_edge(UP, buff=0.4)

        float64_bytes = [
            ["00", "00", "00", "00", "00", "00", "F0", "3F"],
            ["00", "00", "00", "00", "00", "00", "00", "40"],
            ["00", "00", "00", "00", "00", "00", "08", "40"],
        ]
        float64_colors = [ACCENT_BLUE, ACCENT_PURPLE, ACCENT_ORANGE]
        float64_values = ["1.0", "2.0", "3.0"]

        float64_groups = VGroup()
        for bytes_list, color, val in zip(float64_bytes, float64_colors, float64_values):
            g = make_byte_group(bytes_list, color, val)
            float64_groups.add(g)
        float64_groups.arrange(RIGHT, buff=0.15)
        float64_groups.move_to(DOWN * 1.5)

        cast_arrows = VGroup()
        cast_labels = VGroup()
        for i32_g, f64_g in zip(int32_groups, float64_groups):
            arrow = Arrow(
                i32_g.get_bottom() + DOWN * 0.2,
                f64_g.get_top() + UP * 0.1,
                buff=0.1, color=ACCENT_YELLOW, stroke_width=2,
                max_tip_length_to_length_ratio=0.15,
            )
            cast_arrows.add(arrow)
            cl = Text("cast", font_size=12, color=ACCENT_YELLOW)
            cl.next_to(arrow, RIGHT, buff=0.08)
            cast_labels.add(cl)

        all_f64_cells = VGroup(*[cell for g in float64_groups for cell in g[0]])
        f64_brace = Brace(all_f64_cells, DOWN, buff=0.1, color=ACCENT_ORANGE)
        f64_total = Text("24 bytes total (2x more!)", font_size=16, color=ACCENT_ORANGE)
        f64_total.next_to(f64_brace, DOWN, buff=0.08)

        with self.voiceover(
            text="Now what happens when we cast to float64? "
                 "Each value now needs 8 bytes instead of 4. "
                 "The same three numbers now take 24 bytes. "
                 "Double the memory. The bytes completely change too. "
                 "Floating point has a totally different binary representation."
        ) as tracker:
            # Swap section label (no black frame)
            self.play(
                FadeOut(section_label),
                FadeIn(morph_label),
                run_time=0.4,
            )
            # Cast arrows and float64 groups appear
            self.play(
                LaggedStart(*[GrowArrow(a) for a in cast_arrows], lag_ratio=0.15),
                LaggedStart(*[FadeIn(cl) for cl in cast_labels], lag_ratio=0.15),
                run_time=1.0,
            )
            self.play(
                LaggedStart(*[FadeIn(g, shift=DOWN * 0.15) for g in float64_groups], lag_ratio=0.12),
                run_time=1.2,
            )
            self.play(FadeIn(f64_brace), FadeIn(f64_total), run_time=0.5)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 4: dtype size comparison boxes
        # Crossfade from byte viz to comparison boxes
        # ══════════════════════════════════════════════════════════════════════

        byte_viz = VGroup(
            int32_groups, byte_offsets, total_brace, total_label, morph_label,
            cast_arrows, cast_labels, float64_groups, f64_brace, f64_total,
        )

        comp_title = Text("dtype size comparison", font_size=BODY_SIZE, color=TEXT_PRIMARY)
        comp_title.to_edge(UP, buff=0.5)

        dtypes = [
            ("int8", 1, ACCENT_BLUE),
            ("int32", 4, ACCENT_PURPLE),
            ("float32", 4, ACCENT_ORANGE),
            ("float64", 8, ACCENT_GREEN),
        ]

        boxes = VGroup()
        for name, size, color in dtypes:
            box_width = size * 0.5
            box = Rectangle(
                width=max(box_width, 0.5), height=0.8,
                fill_color=color, fill_opacity=0.4,
                stroke_color=color, stroke_width=2,
            )
            name_text = Text(name, font_size=16, color=color, weight="BOLD")
            name_text.next_to(box, UP, buff=0.1)
            size_text = Text(f"{size} byte{'s' if size > 1 else ''}", font_size=14, color=TEXT_SECONDARY)
            size_text.move_to(box.get_center())
            boxes.add(VGroup(box, name_text, size_text))

        boxes.arrange(RIGHT, buff=0.6, aligned_edge=DOWN)
        boxes.shift(DOWN * 0.3)

        default_note = Text("float64 is NumPy's default", font_size=18, color=ACCENT_YELLOW)
        default_note.next_to(boxes, DOWN, buff=0.5)

        use_note = Text("Smaller dtype = less memory = faster", font_size=18, color=ACCENT_ORANGE)
        use_note.next_to(default_note, DOWN, buff=0.3)

        with self.voiceover(
            text="Here's the full picture. int8 is just 1 byte. int32 and float32 take 4. "
                 "float64 takes 8, and it's NumPy's default. "
                 "Choosing a smaller dtype means less memory and faster computation. "
                 "Pick the smallest type that fits your data."
        ) as tracker:
            # Crossfade: byte viz out, comparison in
            self.play(
                FadeOut(byte_viz),
                FadeIn(comp_title),
                run_time=0.6,
            )
            self.play(
                LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in boxes], lag_ratio=0.15),
                run_time=1.8,
            )
            self.play(
                Indicate(boxes[-1], color=ACCENT_YELLOW, scale_factor=1.1),
                Write(default_note),
                run_time=1.0,
            )
            self.play(FadeIn(use_note, shift=UP * 0.1), run_time=0.6)
            remaining = tracker.get_remaining_duration(buff=-0.3)
            if remaining > 0:
                self.wait(remaining)

        # ══════════════════════════════════════════════════════════════════════
        # SECTION 5: Key takeaway + Outro (crossfade, no black frames)
        # ══════════════════════════════════════════════════════════════════════

        comp_all = VGroup(comp_title, boxes, default_note, use_note)

        takeaway = Text(
            "dtype = fixed size + fixed interpretation\nEvery element identical in memory",
            font_size=28, color=ACCENT_GREEN, weight="BOLD",
        )

        with self.voiceover(
            text="Remember: dtype means fixed size and fixed interpretation. "
                 "Every element in the array is stored identically. "
                 "Next up, vectorization."
        ) as tracker:
            self.play(FadeOut(comp_all), FadeIn(takeaway), run_time=0.8)
            hold = max(1.0, tracker.get_remaining_duration(buff=-1.5))
            self.wait(hold)
            nxt = Text("Next: Vectorization", font_size=SUBTITLE_SIZE, color=ACCENT_ORANGE)
            self.play(FadeOut(takeaway), FadeIn(nxt, shift=UP * 0.3), run_time=0.8)

        self.play(FadeOut(nxt), run_time=0.8)
