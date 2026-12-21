"""Module 13 Notebook 01: Generative vs discriminative and diversity (offline).

Run:
    python modules/13_generative_ai_beyond_text/notebooks/01_generative_overview.py
"""

from __future__ import annotations

import math
import random


def entropy(probs: list[float]) -> float:
    return -sum(p * math.log(p) for p in probs if p > 0)


def sample_counts(probs: list[float], n: int = 1000, seed: int = 0) -> list[int]:
    random.seed(seed)
    classes = list(range(len(probs)))
    draws = random.choices(classes, weights=probs, k=n)
    return [draws.count(i) for i in classes]


def main() -> None:
    balanced = [0.33, 0.33, 0.34]
    collapsed = [0.98, 0.01, 0.01]

    print("=== Diversity comparison ===")
    for name, probs in [("balanced", balanced), ("collapsed", collapsed)]:
        counts = sample_counts(probs)
        print(f"{name:<9} probs={probs} entropy={entropy(probs):.3f} counts={counts}")

    # Discriminative vs generative toy.
    features = [1.2, 2.1]  # e.g., image features
    weights = [0.4, -0.3]
    score = sum(f * w for f, w in zip(features, weights)) - 0.5
    label = "cat" if score > 0 else "dog"
    print("\n=== Discriminative toy ===")
    print(f"score={score:.3f} -> label={label}")

    assert entropy(balanced) > entropy(collapsed)
    assert sum(sample_counts(balanced)) == 1000
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
