"""Lesson 3: Embeddings demo (no downloads).

- Hand-built dense vectors + cosine similarity
- Bag-of-words / TF-IDF similarity with scikit-learn on a tiny synthetic corpus
Word2Vec/GloVe are discussed in the lesson conceptually; we do not download them.
"""

from __future__ import annotations

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def main() -> None:
    # --- Hand-built dense embeddings (toy) ---
    emb = {
        "cat": np.array([0.90, 0.80, 0.10]),
        "dog": np.array([0.85, 0.75, 0.15]),
        "car": np.array([0.10, 0.20, 0.95]),
        "truck": np.array([0.15, 0.25, 0.90]),
    }
    print("=== Hand-built embedding cosine similarities ===")
    pairs = [("cat", "dog"), ("cat", "car"), ("car", "truck"), ("dog", "truck")]
    for w1, w2 in pairs:
        print(f"cos({w1},{w2}) = {cosine(emb[w1], emb[w2]):.4f}")

    # Show the worked-example numbers from the lesson.
    a, b = emb["cat"], emb["dog"]
    dot = float(np.dot(a, b))
    print("\nWorked example (cat,dog):")
    print("dot:", dot)
    print("||cat||:", np.linalg.norm(a))
    print("||dog||:", np.linalg.norm(b))
    print("cosine:", dot / (np.linalg.norm(a) * np.linalg.norm(b)))

    # --- Tiny synthetic corpus similarity with TF-IDF ---
    corpus = [
        "the cat sat on the mat",
        "the dog sat on the rug",
        "the car drove on the road",
        "the truck drove on the highway",
    ]
    print("\n=== TF-IDF document similarity (synthetic corpus) ===")
    tfidf = TfidfVectorizer()
    X = tfidf.fit_transform(corpus)
    sims = cosine_similarity(X)
    for i, doc in enumerate(corpus):
        print(f"[{i}] {doc}")
    print("Similarity matrix (rows/cols in doc order):")
    print(np.round(sims, 3))

    # Rank most similar docs to doc 0.
    query_idx = 0
    ranking = np.argsort(-sims[query_idx])
    print(f"\nMost similar to doc {query_idx}:")
    for idx in ranking:
        if idx == query_idx:
            continue
        print(f"  doc {idx} score={sims[query_idx, idx]:.3f} :: {corpus[idx]}")

    # --- Bag-of-words counts (sparse) vs dense intuition ---
    print("\n=== Count vectors (sparse) ===")
    cv = CountVectorizer()
    C = cv.fit_transform(corpus[:2])
    print("vocab:", cv.get_feature_names_out().tolist())
    print("doc0 counts:", C.toarray()[0].tolist())
    print("doc1 counts:", C.toarray()[1].tolist())
    print("cosine(doc0,doc1):", float(cosine_similarity(C[0], C[1])[0, 0]))

    # --- Tiny co-occurrence demo (window=1) ---
    print("\n=== Tiny co-occurrence counts (window=1) ===")
    tokens = "the cat sat on the mat the dog sat on the rug".split()
    vocab = sorted(set(tokens))
    index = {w: i for i, w in enumerate(vocab)}
    cooc = np.zeros((len(vocab), len(vocab)), dtype=int)
    for i, tok in enumerate(tokens):
        for j in (i - 1, i + 1):
            if 0 <= j < len(tokens):
                cooc[index[tok], index[tokens[j]]] += 1
    print("vocab:", vocab)
    print("co-occurrence row for 'cat':", dict(zip(vocab, cooc[index["cat"]].tolist())))
    print("co-occurrence row for 'dog':", dict(zip(vocab, cooc[index["dog"]].tolist())))
    print("note: similar context words -> similar co-occurrence patterns")


if __name__ == "__main__":
    main()
