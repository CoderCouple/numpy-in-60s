"""
Shared styles, colors, helpers, and base scene for NumPy in 60s series.
All episodes import from here for visual consistency.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

from manim import (
    Scene, VGroup, Text, RoundedRectangle, Code,
    FadeIn, FadeOut, Write,
    UP, DOWN, LEFT, RIGHT, ORIGIN,
    config,
)
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.elevenlabs import ElevenLabsService

# Load .env from project root
load_dotenv(Path(__file__).resolve().parent.parent / ".env")

# ── Brand Colors ─────────────────────────────────────────────────────────────
BG_COLOR       = "#1a1a2e"
CODE_BG        = "#0f0f23"
ACCENT_BLUE    = "#4fc3f7"
ACCENT_ORANGE  = "#ff9800"
ACCENT_GREEN   = "#66bb6a"
ACCENT_RED     = "#ef5350"
ACCENT_PURPLE  = "#ab47bc"
ACCENT_YELLOW  = "#ffee58"
MEMORY_CELL_COLOR = "#2196f3"
MEMORY_BORDER  = "#64b5f6"
POINTER_COLOR  = "#ff7043"
TEXT_PRIMARY    = "#ffffff"
TEXT_SECONDARY  = "#b0bec5"
TEXT_DIM        = "#546e7a"

# ── Font Sizes ───────────────────────────────────────────────────────────────
TITLE_SIZE     = 48
SUBTITLE_SIZE  = 28
BODY_SIZE      = 24
LABEL_SIZE     = 20
CODE_FONT_SIZE = 20


# ── ElevenLabs Voice Config ──────────────────────────────────────────────────
ELEVENLABS_VOICE_ID = "onwK4e9ZLuTAKqWW03F9"  # Daniel - Steady Broadcaster
ELEVENLABS_MODEL    = "eleven_multilingual_v2"


def get_speech_service():
    """Return configured ElevenLabs service."""
    return ElevenLabsService(
        voice_id=ELEVENLABS_VOICE_ID,
        model=ELEVENLABS_MODEL,
        transcription_model=None,  # skip whisper — we provide text directly
    )


# ── Base Scene ───────────────────────────────────────────────────────────────
class NumPy60Scene(VoiceoverScene):
    """Base scene with dark background + ElevenLabs voiceover."""

    def setup(self):
        super().setup()
        self.camera.background_color = BG_COLOR
        self.set_speech_service(get_speech_service())


# ── Helper: Title Card ───────────────────────────────────────────────────────
def make_title_card(topic: str, episode_num: int) -> VGroup:
    """Branded intro card with series name and episode title."""
    series = Text(
        "NumPy in 60s",
        font_size=LABEL_SIZE,
        color=ACCENT_BLUE,
        weight="BOLD",
    )
    ep_badge = Text(
        f"#{episode_num:02d}",
        font_size=LABEL_SIZE,
        color=ACCENT_ORANGE,
    ).next_to(series, RIGHT, buff=0.3)

    header = VGroup(series, ep_badge).to_edge(UP, buff=0.6)

    title = Text(
        topic,
        font_size=TITLE_SIZE,
        color=TEXT_PRIMARY,
        weight="BOLD",
    ).next_to(header, DOWN, buff=0.6)

    return VGroup(header, title)


# ── Helper: Memory Cell ─────────────────────────────────────────────────────
def make_memory_cell(
    label: str,
    width: float = 0.8,
    height: float = 0.6,
    color: str = MEMORY_CELL_COLOR,
    font_size: int = LABEL_SIZE,
) -> VGroup:
    """Single memory cell: rounded rect + centered label."""
    rect = RoundedRectangle(
        corner_radius=0.08,
        width=width,
        height=height,
        fill_color=color,
        fill_opacity=0.3,
        stroke_color=color,
        stroke_width=2,
    )
    txt = Text(str(label), font_size=font_size, color=TEXT_PRIMARY)
    txt.move_to(rect.get_center())
    return VGroup(rect, txt)


def make_memory_row(
    labels: list,
    color: str = MEMORY_CELL_COLOR,
    cell_width: float = 0.8,
    cell_height: float = 0.6,
    buff: float = 0.0,
    font_size: int = LABEL_SIZE,
) -> VGroup:
    """Horizontal row of memory cells."""
    cells = VGroup(*[
        make_memory_cell(lbl, cell_width, cell_height, color, font_size)
        for lbl in labels
    ])
    cells.arrange(RIGHT, buff=buff)
    return cells


# ── Helper: Code Block ───────────────────────────────────────────────────────
def make_code_block(
    code_str: str,
    font_size: int = CODE_FONT_SIZE,
    language: str = "python",
) -> Code:
    """Styled code block with consistent look."""
    return Code(
        code_string=code_str,
        language=language,
        formatter_style="monokai",
        background="rectangle",
        add_line_numbers=False,
        background_config={
            "stroke_color": ACCENT_BLUE,
            "stroke_width": 1,
        },
        paragraph_config={
            "font_size": font_size,
        },
    )


# ── Helper: Intro / Outro Sequences ─────────────────────────────────────────
def intro_sequence(scene, topic: str, episode_num: int, duration: float = 3.0):
    """Play standard branded intro. ~3 seconds."""
    card = make_title_card(topic, episode_num)
    scene.play(FadeIn(card, shift=UP * 0.3), run_time=0.8)
    scene.wait(duration - 1.6)
    scene.play(FadeOut(card), run_time=0.8)


def outro_sequence(scene, next_topic: str = None, duration: float = 3.0):
    """Play standard outro. ~3 seconds."""
    if next_topic:
        nxt = Text(
            f"Next: {next_topic}",
            font_size=SUBTITLE_SIZE,
            color=ACCENT_ORANGE,
        )
    else:
        nxt = Text(
            "NumPy in 60s",
            font_size=SUBTITLE_SIZE,
            color=ACCENT_BLUE,
            weight="BOLD",
        )

    scene.play(FadeIn(nxt, shift=UP * 0.3), run_time=0.8)
    scene.wait(duration - 1.6)
    scene.play(FadeOut(nxt), run_time=0.8)
