# AI with Intuition

Animated explainer series that uses real-world analogies to build intuition for AI/ML concepts. Pure visual animation — no code-heavy episodes.

Built with [Manim](https://www.manim.community/) (the 3Blue1Brown engine) and [ElevenLabs](https://elevenlabs.io/) AI voiceover.

## Episodes

### Foundations (1-5)

| # | Topic | Analogy | Status |
|---|-------|---------|--------|
| 01 | **Gradient Descent** | Rolling a ball downhill to find the lowest point | Coming Soon |
| 02 | **Backpropagation** | Tracing blame backward through a chain | Coming Soon |
| 03 | **Loss Functions** | Measuring the gap between prediction and reality | Coming Soon |
| 04 | **Learning Rate** | Step size: too big, too small, just right | Coming Soon |
| 05 | **Overfitting** | Memorizing answers vs understanding concepts | Coming Soon |

### Neural Network Architecture (6-10)

| # | Topic | Analogy | Status |
|---|-------|---------|--------|
| 06 | **Activation Functions** | ReLU, Sigmoid — why nonlinearity matters | Coming Soon |
| 07 | **Fully Connected Layers** | Weights, biases, matrix multiplication | Coming Soon |
| 08 | **CNNs** | Sliding filters that detect edges and patterns | Coming Soon |
| 09 | **Pooling Layers** | Shrinking feature maps without losing info | Coming Soon |
| 10 | **Dropout** | Randomly breaking your network makes it stronger | Coming Soon |

### Transformers & Attention (11-15)

| # | Topic | Analogy | Status |
|---|-------|---------|--------|
| 11 | **Self-Attention** | Every word looking at every other word | Coming Soon |
| 12 | **Multi-Head Attention** | Seeing relationships from multiple angles | Coming Soon |
| 13 | **Positional Encoding** | How transformers know word order | Coming Soon |
| 14 | **KV Cache** | Caching work to speed up inference | Coming Soon |
| 15 | **Softmax** | Turning numbers into probabilities | Coming Soon |

### Training & Optimization (16-20)

| # | Topic | Analogy | Status |
|---|-------|---------|--------|
| 16 | **Batch Normalization** | Stabilizing signals between layers | Coming Soon |
| 17 | **Adam Optimizer** | Momentum + adaptive learning rates | Coming Soon |
| 18 | **Embeddings** | Animal guessing game — 5 yes/no questions = a vector | Done |
| 19 | **Tokenization** | BPE: how models break text into pieces | Coming Soon |
| 20 | **Temperature** | Controlling randomness in AI output | Coming Soon |

## Render

```bash
# All episodes (1080p, both landscape + portrait)
bash aiintuition/render_aiintuition.sh

# Single episode
bash aiintuition/render_aiintuition.sh qh 1

# Lower quality for fast preview
bash aiintuition/render_aiintuition.sh ql 1
```

Output goes to `aiintuition/media/landscape/` and `aiintuition/media/portrait/`.

## YouTube Metadata

```bash
python aiintuition/youtube_template.py 18
```

## Project Structure

```
aiintuition/
  styles.py              # Colors, base scene, shared helpers
  ep01_embeddings.py     # Embeddings — animal guessing game
  youtube_template.py    # YouTube metadata generator
  render_aiintuition.sh  # Render script (both aspect ratios)
  media/                 # Rendered output (landscape + portrait)
```
