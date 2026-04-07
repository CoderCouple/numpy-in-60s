# NumPy in 60 Seconds

Animated explainer series breaking down NumPy internals — one concept at a time, in under 60 seconds each.

Built with [Manim](https://www.manim.community/) (the 3Blue1Brown engine) and [ElevenLabs](https://elevenlabs.io/) AI voiceover.

## Episodes

### Batch 1 — Core Foundations

| # | Topic | What You'll See | Status |
|---|-------|-----------------|--------|
| 01 | **ndarray** | Pointer-chasing vs contiguous memory, CPU cache misses, 150x speed comparison | Done |
| 02 | **dtype** | Byte-level int32/float64 layout, type casting animation, size comparison | Done |
| 03 | **Vectorization** | Sequential vs parallel processing, SIMD pipeline, 50x benchmark | Done |
| 04 | **Broadcasting** | Shape stretching, dimension alignment rules, grid merge animation | Done |
| 05 | **Strides** | Memory navigation, reshape as zero-copy view, transpose zigzag pattern | Done |

### Batch 2 — Array Operations

| # | Topic | Status |
|---|-------|--------|
| 06 | **Reshaping & Views** — Zero-Copy Shape Changes | Coming Soon |
| 07 | **Fancy Indexing vs Boolean Masking** | Coming Soon |
| 08 | **np.einsum** — One Function to Rule All Tensor Ops | Coming Soon |
| 09 | **Axis Parameter** — The Most Confusing Thing in NumPy | Coming Soon |
| 10 | **np.where** — Vectorized If-Else | Coming Soon |

### Batch 3 — Linear Algebra (ML Core)

| # | Topic | Status |
|---|-------|--------|
| 11 | **Dot Product** — The Building Block of Neural Nets | Coming Soon |
| 12 | **Matrix Multiplication** — np.matmul vs @ vs np.dot | Coming Soon |
| 13 | **Eigenvalues & SVD** — PCA in 5 Lines | Coming Soon |
| 14 | **np.linalg.norm** — Distance & Similarity Metrics | Coming Soon |
| 15 | **Matrix Inverse & Pseudo-Inverse** — Solving Linear Systems | Coming Soon |

### Batch 4 — Performance & Internals

| # | Topic | Status |
|---|-------|--------|
| 16 | **Contiguous Memory** — C Order vs Fortran Order | Coming Soon |
| 17 | **BLAS/LAPACK** — The Compiled C/Fortran Under the Hood | Coming Soon |
| 18 | **Memory Layout** — Why .copy() Sometimes Makes Code Faster | Coming Soon |
| 19 | **Structured Arrays** — Heterogeneous Data Without Pandas | Coming Soon |
| 20 | **Random Generator** — np.random.default_rng vs Legacy | Coming Soon |

## Quick Start

### Prerequisites

- Python 3.10+
- Manim Community (`pip install manim`)
- `manim-voiceover[elevenlabs]` for narration
- An ElevenLabs API key in `.env`:
  ```
  ELEVEN_API_KEY=your_key_here
  ```

### Render

```bash
# All episodes (1080p, both landscape + portrait)
bash render_numpy60.sh

# Single episode
bash render_numpy60.sh qh 1

# Lower quality for fast preview
bash render_numpy60.sh ql 2
```

Output goes to `media/landscape/` and `media/portrait/`.

### YouTube Metadata

```bash
# Generate title, description, and tags for upload
python numpy60/youtube_template.py 1
```

## Project Structure

```
numpy60/
  styles.py              # Colors, base scene, shared helpers
  ep01_ndarray.py        # ndarray vs Python list
  ep02_dtype.py          # dtype & memory layout
  ep03_vectorization.py  # Vectorization vs loops
  ep04_broadcasting.py   # Broadcasting rules
  ep05_strides.py        # Strides & memory navigation
  youtube_template.py    # YouTube metadata generator
render_numpy60.sh        # Render script (both aspect ratios)
```

## Visual Style

- Dark background (`#1a1a2e`), vibrant accent palette
- 80% motion graphics, 20% code — animation is the star
- Every concept explained through movement, not walls of text
- Smooth crossfade transitions, no black frames during speech
- Animations stretch to fill voiceover duration

## License

MIT
