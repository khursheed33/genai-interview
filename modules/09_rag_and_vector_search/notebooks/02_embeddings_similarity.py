"""Module 9 Notebook 02: Embedding similarity (offline toy embeddings).

Run:
    python modules/09_rag_and_vector_search/notebooks/02_embeddings_similarity.py
"""

from __future__ import annotations

import numpy as np


def l2_normalize(v: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(v)
    if norm == 0:
        return v
    return v / norm


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(l2_normalize(a), l2_normalize(b)))


def toy_embed(text: str, dim: int = 8) -> np.ndarray:
    """Deterministic offline toy embedding.

    NOT a real semantic model. It maps keywords to dimensions so the
    similarity behavior is visible without downloads.
    """
    v = np.zeros(dim, dtype=np.float32)
    t = text.lower()
    buckets = {
        0: ["leave", "vacation", "holiday", "days"],
        1: ["employee", "policy", "hr", "annual"],
        2: ["vpn", "remote", "network"],
        3: ["security", "mfa", "password"],
        4: ["error", "bug", "certificate"],
        5: ["pay", "invoice", "billing"],
        6: ["setup", "install", "configure"],
        7: ["question", "how", "what"],
    }
    for idx, words in buckets.items():
        for w in words:
            if w in t:
                v[idx] += 1.0
    # small stable hash noise so different texts aren't identical zeros
    if np.allclose(v, 0):
        v[hash(text) % dim] = 1.0
    return l2_normalize(v)


def rank_docs(query: str, docs: dict[str, str]) -> list[tuple[str, float]]:
    q = toy_embed(query)
    scored = []
    for doc_id, text in docs.items():
        scored.append((doc_id, cosine(q, toy_embed(text))))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored


def main() -> None:
    docs = {
        "hr_policy.md": "Employees receive 24 days of annual leave per year.",
        "it_policy.md": "VPN is required for remote access.",
        "security.md": "Use MFA for all internal systems and strong passwords.",
        "it_setup.md": "Configure VPN and install the security certificate.",
    }
    queries = [
        "How many annual leave days?",
        "How do I set up VPN for remote work?",
    ]

    for query in queries:
        print(f"\nQuery: {query}")
        for doc_id, score in rank_docs(query, docs):
            print(f"  {doc_id:<15} score={score:.4f}")

    # Sanity checks.
    leave_scores = dict(rank_docs("annual leave days", docs))
    assert leave_scores["hr_policy.md"] > leave_scores["it_policy.md"]
    vpn_scores = dict(rank_docs("vpn remote setup", docs))
    assert vpn_scores["it_policy.md"] > vpn_scores["hr_policy.md"]
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
