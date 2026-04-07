# Manim Animation Series

Animated explainer series built with [Manim](https://www.manim.community/) and [ElevenLabs](https://elevenlabs.io/) AI voiceover. Each episode renders in both 16:9 (landscape) and 9:16 (portrait/shorts).

## Series

### [NumPy in 60 Seconds](numpy60/README.md)
Breaking down NumPy internals — one concept at a time, in under 60 seconds each.
5 episodes complete, 20 planned.

### [AI with Intuition](aiintuition/README.md)
Real-world analogies for AI/ML concepts. Pure visual animation — no code-heavy episodes.
1 episode complete, 20 planned.

## Quick Start

```bash
# Prerequisites: Python 3.10+, ElevenLabs API key in .env
# Activate venv
source ~/.manim-env/bin/activate

# Render NumPy series
bash numpy60/render_numpy60.sh qh 1

# Render AI series
bash aiintuition/render_aiintuition.sh qh 1
```

## Visual Style

- Dark background (`#1a1a2e`), vibrant accent palette
- 80% motion graphics, 20% text — animation is the star
- Smooth crossfade transitions, no black frames during speech
- Animations stretch to fill voiceover duration
- Always renders both landscape (16:9) and portrait (9:16)

## License

MIT
