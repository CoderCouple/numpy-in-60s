"""
YouTube metadata template for NumPy in 60s series.
Run: python numpy60/youtube_template.py [episode_number]
Or import and call generate_metadata(episode_num)
"""

SERIES_NAME = "NumPy in 60 Seconds"
SERIES_HASHTAG = "#numpy60s"
PLAYLIST = "NumPy in 60 Sec"

# Common tags for all episodes
BASE_TAGS = [
    "numpy", "python", "programming", "datascience",
    "machinelearning", "coding", "shorts", "learnpython",
    "computerscience", "numpy60s", "manim", "animation",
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
        "slug": "ndarray",
        "short_title": "ndarray vs Python List — Why It's 150x Faster",
        "points": [
            "How Python lists scatter data with pointers",
            "How NumPy packs values in contiguous memory",
            "CPU cache misses: zigzag vs smooth sweep",
            "Real speed comparison: summing 1 million elements",
        ],
        "hook": "Why is a NumPy array 150x faster than a Python list? It's all about memory layout.",
        "topic_line": "ndarray — Not Just a Python List",
        "tags": ["ndarray", "python list", "memory layout", "contiguous memory",
                 "cache miss", "CPU", "performance"],
    },
    2: {
        "slug": "dtype",
        "short_title": "dtype — How NumPy Stores Every Byte",
        "points": [
            "What int32 and float64 look like byte-by-byte in memory",
            "How type casting transforms data under the hood",
            "Why smaller dtypes mean faster computation",
            "float64 is NumPy's default — and why that matters",
        ],
        "hook": "Every NumPy element has a dtype that controls exactly how bytes are stored in memory.",
        "topic_line": "dtype — How NumPy Stores Data in Memory",
        "tags": ["dtype", "int32", "float64", "memory", "type casting",
                 "bytes", "data types"],
    },
    3: {
        "slug": "vectorization",
        "short_title": "Vectorization — Why Python Loops Are 50x Slower",
        "points": [
            "Python for-loop vs NumPy vectorized operation",
            "Sequential processing vs all-at-once parallel execution",
            "How SIMD instructions process 4 elements simultaneously",
            "Real benchmark: 10 million elements",
        ],
        "hook": "Stop writing for-loops over NumPy arrays. Vectorization is 50x faster — here's why.",
        "topic_line": "Vectorization — Eliminating Python Loops",
        "tags": ["vectorization", "SIMD", "for loop", "parallel processing",
                 "performance", "optimization"],
    },
    4: {
        "slug": "broadcasting",
        "short_title": "Broadcasting — How Mismatched Shapes Just Work",
        "points": [
            "Adding a (3,1) array to a (1,4) array",
            "How NumPy stretches dimensions of size 1",
            "The broadcasting rule visualized step by step",
            "Scalar + array, row + matrix examples",
        ],
        "hook": "How can you add a column to a row and get a matrix? Broadcasting makes it work — no copies needed.",
        "topic_line": "Broadcasting — Math Between Mismatched Shapes",
        "tags": ["broadcasting", "array shapes", "matrix operations",
                 "dimensions", "shape mismatch"],
    },
    5: {
        "slug": "strides",
        "short_title": "Strides — How NumPy Navigates Memory",
        "points": [
            "How strides tell the CPU where to jump in flat memory",
            "Row strides vs column strides visualized",
            "Why reshape is free — same data, different view",
            "Transpose just swaps strides — the zigzag pattern",
        ],
        "hook": "Reshape and transpose are instant in NumPy because no data moves. The secret? Strides.",
        "topic_line": "Strides — How NumPy Navigates Memory",
        "tags": ["strides", "reshape", "transpose", "memory layout",
                 "views", "zero copy"],
    },
}


def generate_metadata(ep_num: int) -> dict:
    """Generate YouTube metadata for a given episode number."""
    ep = EPISODES[ep_num]

    title = f"{ep['short_title']} | NumPy in 60s #{ep_num:02d}"

    points_str = "\n".join(f"→ {p}" for p in ep["points"])
    hashtags = " ".join(
        f"#{t}" for t in ["numpy", "python", "programming", "datascience",
                          "machinelearning", "coding", "shorts", "learnpython",
                          "computerscience", "numpy60s"]
    )

    description = f"""{ep['hook']}

In this episode, we visualize:
{points_str}

🔢 Series: {SERIES_NAME}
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
