"""
YouTube metadata template for AI with Intuition series.
Run: python aiintuition/youtube_template.py [episode_number]
Or import and call generate_metadata(episode_num)
"""

SERIES_NAME = "AI with Intuition"
SERIES_HASHTAG = "#aiwithintuition"
PLAYLIST = "AI with Intuition"

# Common tags for all episodes
BASE_TAGS = [
    "ai", "machinelearning", "deeplearning", "neuralnetworks",
    "artificialintelligence", "programming", "shorts", "learnai",
    "computerscience", "aiwithintuition", "manim", "animation",
    "datascience", "python",
]

# Common footer for all descriptions
DESCRIPTION_FOOTER = """
---
🎙️ Voice: AI-generated (ElevenLabs)
🎬 Animation: Manim (3Blue1Brown engine)
"""

# Per-episode data
EPISODES = {
    1: {
        "slug": "gradient_descent",
        "short_title": "Gradient Descent — How Neural Nets Learn by Rolling Downhill",
        "points": [
            "How a ball rolling downhill finds the lowest point",
            "Loss landscapes and finding the minimum",
            "Why gradients point toward improvement",
            "Step by step: how weights update each iteration",
        ],
        "hook": "How does a neural network learn? Imagine a ball rolling downhill — always seeking the lowest point.",
        "topic_line": "Gradient Descent — Rolling Downhill to Learn",
        "tags": ["gradient descent", "optimization", "loss function", "weights",
                 "training", "backprop"],
    },
    2: {
        "slug": "backpropagation",
        "short_title": "Backpropagation — The Chain Rule in Action",
        "points": [
            "How errors flow backward through a network",
            "The chain rule applied to layers of computation",
            "Why each layer learns how much it contributed to the mistake",
            "Credit assignment: tracing blame from output to input",
        ],
        "hook": "Backpropagation is how neural networks learn from mistakes — by tracing blame backward through every layer.",
        "topic_line": "Backpropagation — The Chain Rule in Action",
        "tags": ["backpropagation", "chain rule", "gradient", "training",
                 "credit assignment", "calculus"],
    },
    3: {
        "slug": "loss_functions",
        "short_title": "Loss Functions — How Models Measure Mistakes",
        "points": [
            "What loss means: the gap between prediction and reality",
            "MSE for regression: squaring the difference",
            "Cross-entropy for classification: penalizing wrong confidence",
            "Why the choice of loss function shapes what the model learns",
        ],
        "hook": "Every neural network needs a way to measure how wrong it is. That's exactly what a loss function does.",
        "topic_line": "Loss Functions — Measuring Mistakes",
        "tags": ["loss function", "MSE", "cross entropy", "training",
                 "optimization", "regression", "classification"],
    },
    4: {
        "slug": "learning_rate",
        "short_title": "Learning Rate — Too Big, Too Small, Just Right",
        "points": [
            "What learning rate controls: step size during training",
            "Too big: overshooting and diverging",
            "Too small: crawling forever, stuck in local minima",
            "Just right: steady convergence to the optimum",
        ],
        "hook": "The learning rate is one number that can make or break your neural network's training.",
        "topic_line": "Learning Rate — Finding the Sweet Spot",
        "tags": ["learning rate", "hyperparameter", "training", "convergence",
                 "divergence", "optimization"],
    },
    5: {
        "slug": "overfitting",
        "short_title": "Overfitting — When Your Model Memorizes Instead of Learns",
        "points": [
            "Memorizing training data vs understanding patterns",
            "The homework analogy: memorizing answers vs learning concepts",
            "Train vs test accuracy diverging",
            "Solutions: regularization, dropout, more data",
        ],
        "hook": "Your model aces the training set but fails on new data. It memorized instead of learning — that's overfitting.",
        "topic_line": "Overfitting — Memorization vs Generalization",
        "tags": ["overfitting", "generalization", "regularization", "training",
                 "validation", "bias variance"],
    },
    6: {
        "slug": "activation_functions",
        "short_title": "Neurons & Activation Functions — Why Nonlinearity Matters",
        "points": [
            "What a single neuron computes: weighted sum + activation",
            "ReLU: simple but powerful — zero or pass through",
            "Sigmoid: squashing everything between 0 and 1",
            "Why without activation functions, deep networks collapse to a single layer",
        ],
        "hook": "Without activation functions, a 100-layer neural network is no better than a single layer. Here's why.",
        "topic_line": "Activation Functions — ReLU, Sigmoid & Nonlinearity",
        "tags": ["activation function", "ReLU", "sigmoid", "neuron",
                 "nonlinearity", "neural network"],
    },
    7: {
        "slug": "fully_connected",
        "short_title": "Fully Connected Layers — Weights, Biases, Matrix Multiply",
        "points": [
            "Every input connects to every output",
            "Weights as knobs: amplifying or silencing signals",
            "Bias: shifting the activation threshold",
            "The whole layer is just one matrix multiplication",
        ],
        "hook": "A fully connected layer is just matrix multiplication — and understanding that changes everything.",
        "topic_line": "Fully Connected Layers — Weights & Biases",
        "tags": ["fully connected", "dense layer", "weights", "biases",
                 "matrix multiplication", "linear layer"],
    },
    8: {
        "slug": "cnns",
        "short_title": "CNNs — How Filters See Edges",
        "points": [
            "Why scanning an image pixel by pixel misses structure",
            "Filters as small sliding windows that detect patterns",
            "Edge detection: vertical, horizontal, diagonal filters",
            "Feature maps: what the network actually sees",
        ],
        "hook": "Convolutional neural networks don't look at individual pixels — they slide tiny filters across the image to detect edges and patterns.",
        "topic_line": "CNNs — How Filters See Edges",
        "tags": ["CNN", "convolutional", "filters", "feature maps",
                 "edge detection", "computer vision"],
    },
    9: {
        "slug": "pooling",
        "short_title": "Pooling Layers — Shrinking Feature Maps Without Losing Info",
        "points": [
            "Max pooling: keeping the strongest signal in each region",
            "How pooling reduces spatial dimensions by 2x",
            "Translation invariance: recognizing objects regardless of position",
            "Why smaller feature maps mean fewer parameters",
        ],
        "hook": "Pooling layers shrink your feature maps by keeping only the strongest signals — making the network faster and more robust.",
        "topic_line": "Pooling Layers — Compression Without Loss",
        "tags": ["pooling", "max pooling", "feature maps", "downsampling",
                 "CNN", "translation invariance"],
    },
    10: {
        "slug": "dropout",
        "short_title": "Dropout — Randomly Breaking Your Network Makes It Stronger",
        "points": [
            "Randomly turning off neurons during training",
            "Why sabotage prevents co-dependency between neurons",
            "The ensemble effect: training many sub-networks at once",
            "Dropout at test time: why we turn it off for predictions",
        ],
        "hook": "Randomly disabling neurons during training sounds destructive — but it's one of the most effective ways to prevent overfitting.",
        "topic_line": "Dropout — Breaking Networks to Strengthen Them",
        "tags": ["dropout", "regularization", "overfitting", "ensemble",
                 "training", "neural network"],
    },
    11: {
        "slug": "self_attention",
        "short_title": "Self-Attention — How Every Word Looks at Every Other Word",
        "points": [
            "Why word order alone isn't enough to understand language",
            "Query, Key, Value: looking up meaning by relevance",
            "Attention scores: how 'bank' knows to attend to 'river' vs 'money'",
            "The attention matrix: a map of word relationships",
        ],
        "hook": "In a transformer, every word looks at every other word to figure out what matters. That's self-attention.",
        "topic_line": "Self-Attention — Words Looking at Words",
        "tags": ["self attention", "transformer", "NLP", "query key value",
                 "attention scores", "language model"],
    },
    12: {
        "slug": "multi_head_attention",
        "short_title": "Multi-Head Attention — Seeing from Multiple Angles",
        "points": [
            "Why one attention head isn't enough",
            "Different heads learn different relationships",
            "Head 1: syntax, Head 2: semantics, Head 3: position",
            "Concatenating heads gives a richer representation",
        ],
        "hook": "One attention head sees one type of relationship. Multiple heads see syntax, meaning, and structure — all at once.",
        "topic_line": "Multi-Head Attention — Multiple Perspectives",
        "tags": ["multi-head attention", "transformer", "attention heads",
                 "parallel attention", "NLP"],
    },
    13: {
        "slug": "positional_encoding",
        "short_title": "Positional Encoding — How Transformers Know Word Order",
        "points": [
            "Why transformers process all words simultaneously (no order!)",
            "Sine and cosine waves encode position",
            "How each position gets a unique signal",
            "Why the encoding lets the model learn relative distances",
        ],
        "hook": "Transformers see all words at once — so how do they know that 'the cat sat' is different from 'sat the cat'? Positional encoding.",
        "topic_line": "Positional Encoding — Teaching Order to Transformers",
        "tags": ["positional encoding", "transformer", "sine cosine",
                 "word order", "NLP", "sequence"],
    },
    14: {
        "slug": "kv_cache",
        "short_title": "KV Cache — Why Inference Gets Faster Over Time",
        "points": [
            "Why recomputing attention for every new token is wasteful",
            "Caching Key and Value matrices from previous tokens",
            "Each new token only computes its own Query",
            "How KV cache trades memory for speed during generation",
        ],
        "hook": "Generating one token at a time is slow — unless you cache the work you've already done. That's the KV cache.",
        "topic_line": "KV Cache — Faster Inference Through Memory",
        "tags": ["KV cache", "inference", "transformer", "optimization",
                 "key value", "generation", "LLM"],
    },
    15: {
        "slug": "softmax",
        "short_title": "Softmax — Turning Numbers into Probabilities",
        "points": [
            "Raw model outputs (logits) can be any number",
            "Exponentiation makes everything positive",
            "Normalization makes them sum to 1",
            "Why softmax amplifies the largest value",
        ],
        "hook": "A neural network outputs random numbers. Softmax turns them into probabilities that sum to 1 — here's how.",
        "topic_line": "Softmax — From Logits to Probabilities",
        "tags": ["softmax", "probability", "logits", "classification",
                 "normalization", "neural network"],
    },
    16: {
        "slug": "batch_norm",
        "short_title": "Batch Normalization — Stabilizing the Signal Between Layers",
        "points": [
            "Why activations drift and explode across layers",
            "Normalizing each batch to zero mean, unit variance",
            "Learnable scale and shift parameters",
            "How batch norm speeds up training dramatically",
        ],
        "hook": "Deep networks suffer from internal covariate shift — activations drifting out of control. Batch norm fixes that.",
        "topic_line": "Batch Normalization — Taming Internal Signals",
        "tags": ["batch normalization", "batch norm", "training",
                 "internal covariate shift", "normalization"],
    },
    17: {
        "slug": "adam_optimizer",
        "short_title": "Adam Optimizer — Momentum + Adaptive Learning Rates",
        "points": [
            "Plain SGD: same step size for every parameter",
            "Momentum: using past gradients to maintain direction",
            "Adaptive rates: different step sizes for different parameters",
            "Adam combines both — the default optimizer for deep learning",
        ],
        "hook": "SGD treats every parameter the same. Adam gives each one its own adaptive learning rate — and adds momentum.",
        "topic_line": "Adam Optimizer — Smart Gradient Descent",
        "tags": ["Adam", "optimizer", "SGD", "momentum",
                 "adaptive learning rate", "training"],
    },
    18: {
        "slug": "embeddings",
        "short_title": "Embeddings — Turning Words into Vectors with Meaning",
        "points": [
            "The animal guessing game: 5 yes/no questions = a vector",
            "Similar animals get similar vectors",
            "Each question is a dimension in embedding space",
            "Real AI embeddings: learned, not hand-picked",
        ],
        "hook": "Think of an animal. Now imagine I can only ask 5 yes-or-no questions to guess it. That's how embeddings work.",
        "topic_line": "Embeddings — Meaning as Coordinates",
        "tags": ["embeddings", "word vectors", "word2vec", "representation",
                 "vector space", "semantic similarity"],
    },
    19: {
        "slug": "tokenization",
        "short_title": "Tokenization — BPE: How Models Break Text into Pieces",
        "points": [
            "Why whole words don't work: too many, too rare",
            "Why single characters lose meaning",
            "BPE: merging the most frequent pairs iteratively",
            "Subword units: the sweet spot between words and characters",
        ],
        "hook": "AI models don't read words — they read tokens. BPE finds the perfect way to break text into meaningful pieces.",
        "topic_line": "Tokenization — Breaking Text into Tokens",
        "tags": ["tokenization", "BPE", "byte pair encoding", "subword",
                 "NLP", "text processing", "LLM"],
    },
    20: {
        "slug": "temperature",
        "short_title": "Temperature — Controlling Randomness in AI Output",
        "points": [
            "What temperature does to the probability distribution",
            "Temperature 0: always picking the most likely token",
            "Temperature 1: balanced creativity and coherence",
            "High temperature: wild, unpredictable, creative chaos",
        ],
        "hook": "Temperature is one number that controls whether your AI writes like a textbook or like a poet on caffeine.",
        "topic_line": "Temperature — Tuning Creativity vs Precision",
        "tags": ["temperature", "sampling", "probability", "LLM",
                 "text generation", "creativity", "inference"],
    },
}


def generate_metadata(ep_num: int) -> dict:
    """Generate YouTube metadata for a given episode number."""
    ep = EPISODES[ep_num]

    title = f"{ep['short_title']} | AI with Intuition #{ep_num:02d}"

    points_str = "\n".join(f"→ {p}" for p in ep["points"])
    hashtags = " ".join(
        f"#{t}" for t in ["ai", "machinelearning", "deeplearning",
                          "neuralnetworks", "programming", "shorts",
                          "learnai", "computerscience", "aiwithintuition"]
    )

    description = f"""{ep['hook']}

In this episode, we visualize:
{points_str}

🧠 Series: {SERIES_NAME}
📐 Episode {ep_num:02d}: {ep['topic_line']}

{hashtags}
{DESCRIPTION_FOOTER}"""

    all_tags = ep["tags"] + BASE_TAGS
    # Deduplicate while preserving order
    seen = set()
    unique_tags = []
    for t in all_tags:
        if t not in seen:
            seen.add(t)
            unique_tags.append(t)

    return {
        "title": title,
        "description": description,
        "tags": ", ".join(unique_tags),
        "playlist": PLAYLIST,
        "made_for_kids": False,
    }


def print_metadata(ep_num: int):
    """Print formatted YouTube metadata for an episode."""
    m = generate_metadata(ep_num)
    print(f"{'='*60}")
    print(f"EPISODE {ep_num:02d}")
    print(f"{'='*60}")
    print(f"\n📌 Title:\n{m['title']}\n")
    print(f"📝 Description:\n{m['description']}")
    print(f"🏷️  Tags:\n{m['tags']}\n")
    print(f"📂 Playlist: {m['playlist']}")
    print(f"👶 Made for Kids: {'Yes' if m['made_for_kids'] else 'No'}")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        nums = [int(x) for x in sys.argv[1:]]
    else:
        nums = sorted(EPISODES.keys())
    for n in nums:
        print_metadata(n)
