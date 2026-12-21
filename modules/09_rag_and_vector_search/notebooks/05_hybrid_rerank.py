"""Module 9 Notebook 05: Hybrid retrieval + simple rerank (offline).

Run:
    python modules/09_rag_and_vector_search/notebooks/05_hybrid_rerank.py
"""

from __future__ import annotations

import math
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def min_max_norm(values: list[float]) -> list[float]:
    lo, hi = min(values), max(values)
    if math.isclose(lo, hi):
        return [1.0 for _ in values]
    return [(v - lo) / (hi - lo) for v in values]


def bm25_like_score(query: str, doc: str) -> float:
    """Tiny BM25-like lexical score (simplified for teaching)."""
    q = tokenize(query)
    d = tokenize(doc)
    if not q or not d:
        return 0.0
    counts = Counter(d)
    score = 0.0
    for term in q:
        tf = counts.get(term, 0)
        if tf == 0:
            continue
        # Saturating TF + small length normalization.
        score += (tf / (tf + 1.0)) * (1.0 + 1.0 / math.sqrt(len(d)))
    return score


def toy_dense_score(query: str, doc: str) -> float:
    """Deterministic toy semantic score based on shared topic buckets."""
    buckets = [
        {"leave", "vacation", "annual", "days", "holiday"},
        {"vpn", "remote", "access", "network", "certificate"},
        {"error", "e1042", "fix", "troubleshoot"},
    ]
    q = set(tokenize(query))
    d = set(tokenize(doc))
    score = 0.0
    for b in buckets:
        q_hit = len(q & b)
        d_hit = len(d & b)
        if q_hit and d_hit:
            score += 0.5 + 0.1 * min(q_hit, d_hit)
    # small lexical overlap bonus
    score += 0.05 * len(q & d)
    return score


def hybrid_rerank(query: str, docs: list[dict], alpha: float = 0.5, k: int = 3) -> list[dict]:
    dense_raw = [toy_dense_score(query, d["text"]) for d in docs]
    sparse_raw = [bm25_like_score(query, d["text"]) for d in docs]
    dense = min_max_norm(dense_raw)
    sparse = min_max_norm(sparse_raw)

    rows = []
    for d, dn, sp, dr, sr in zip(docs, dense, sparse, dense_raw, sparse_raw):
        hybrid = alpha * dn + (1 - alpha) * sp
        rows.append({**d, "dense": dn, "sparse": sp, "dense_raw": dr, "sparse_raw": sr, "hybrid": hybrid})
    rows.sort(key=lambda r: r["hybrid"], reverse=True)
    return rows[:k]


def main() -> None:
    docs = [
        {"id": "hr_policy.md", "text": "Employees receive 24 days of annual leave per year."},
        {"id": "vpn_guide.md", "text": "VPN setup guide for remote access and network configuration."},
        {"id": "vpn_error.md", "text": "Error E1042 occurs when the VPN certificate expires. Renew certificate to fix E1042."},
        {"id": "security.md", "text": "Use MFA for all internal systems."},
    ]

    query = "How to fix VPN error E1042"
    results = hybrid_rerank(query, docs, alpha=0.5, k=3)

    print(f"Query: {query}\n")
    for r in results:
        print(
            f"{r['id']:<14} hybrid={r['hybrid']:.3f} dense={r['dense']:.3f} sparse={r['sparse']:.3f} "
            f"(raw_d={r['dense_raw']:.3f}, raw_s={r['sparse_raw']:.3f})"
        )

    assert results[0]["id"] == "vpn_error.md"
    # Show why hybrid helps vs dense-only on this query.
    dense_only = sorted(results, key=lambda r: r["dense"], reverse=True)[0]["id"]
    print(f"\nTop by dense (within shown set): {dense_only}")
    print("Top by hybrid:", results[0]["id"])
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
