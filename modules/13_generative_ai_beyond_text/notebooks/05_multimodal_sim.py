"""Module 13 Notebook 05: Toy vision-language caption ranking (offline).

Run:
    python modules/13_generative_ai_beyond_text/notebooks/05_multimodal_sim.py
"""

from __future__ import annotations

import numpy as np


def normalize(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v)
    return v if n == 0 else v / n


def toy_image_embed(kind: str) -> np.ndarray:
    vectors = {
        "dog": [0.9, 0.1, 0.0],
        "car": [0.1, 0.9, 0.0],
        "chart": [0.0, 0.2, 0.95],
    }
    return normalize(np.array(vectors.get(kind, [0.3, 0.3, 0.3]), dtype=np.float32))


def toy_text_embed(text: str) -> np.ndarray:
    t = text.lower()
    v = np.zeros(3, dtype=np.float32)
    for word, idx in {"dog": 0, "car": 1, "chart": 2}.items():
        if word in t:
            v[idx] += 1.0
    if not np.any(v):
        v[:] = 0.2
    return normalize(v)


def rank_captions(image_kind: str, captions: list[str]) -> list[tuple[str, float]]:
    img = toy_image_embed(image_kind)
    scored = [(c, float(np.dot(img, toy_text_embed(c)))) for c in captions]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored


def simple_vqa(image_kind: str, question: str) -> str:
    q = question.lower()
    if "animal" in q:
        return "yes" if image_kind == "dog" else "no"
    if "vehicle" in q:
        return "yes" if image_kind == "car" else "no"
    return f"The image shows a {image_kind}."


def main() -> None:
    captions = ["a dog in the park", "a red car", "a bar chart"]
    for kind in ["dog", "car", "chart"]:
        ranked = rank_captions(kind, captions)
        print(f"\nImage kind: {kind}")
        for caption, score in ranked:
            print(f"  score={score:.3f} caption={caption!r}")
        print("  VQA (is it an animal?):", simple_vqa(kind, "Is there an animal?"))

    best = rank_captions("dog", captions)[0][0]
    assert "dog" in best
    assert simple_vqa("car", "Is there a vehicle?") == "yes"
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
