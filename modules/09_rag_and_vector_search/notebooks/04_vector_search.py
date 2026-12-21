"""Module 9 Notebook 04: Local vector search (NumPy) + SQLite metadata store.

This is an offline stand-in for FAISS/pgvector-style workflows.

Run:
    python modules/09_rag_and_vector_search/notebooks/04_vector_search.py
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import numpy as np


def l2_normalize(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v, axis=-1, keepdims=True)
    n = np.where(n == 0, 1, n)
    return v / n


def toy_embed(text: str, dim: int = 8) -> np.ndarray:
    v = np.zeros(dim, dtype=np.float32)
    t = text.lower()
    buckets = {
        0: ["leave", "vacation", "holiday", "days", "annual"],
        1: ["employee", "policy", "hr"],
        2: ["vpn", "remote", "network", "access"],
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
    if not np.any(v):
        v[hash(text) % dim] = 1.0
    return l2_normalize(v)


def top_k_search(query_vec: np.ndarray, matrix: np.ndarray, k: int = 3) -> list[tuple[int, float]]:
    # Cosine similarity because vectors are normalized.
    scores = matrix @ query_vec
    idxs = np.argsort(-scores)[:k]
    return [(int(i), float(scores[i])) for i in idxs]


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(exist_ok=True)
    db_path = out_dir / "vector_store_demo.sqlite"

    docs = [
        {"source": "hr_policy.md", "section": "Leave", "text": "Employees receive 24 days of annual leave per year."},
        {"source": "it_policy.md", "section": "Remote", "text": "VPN is required for remote access."},
        {"source": "security.md", "section": "Auth", "text": "Use MFA for all internal systems."},
        {"source": "it_policy.md", "section": "VPN Setup", "text": "Configure VPN client before accessing internal network."},
    ]

    vectors = np.vstack([toy_embed(d["text"]) for d in docs]).astype(np.float32)

    # Persist to SQLite as a local stand-in (pgvector would store vector type).
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS chunks")
    cur.execute(
        """
        CREATE TABLE chunks (
            id INTEGER PRIMARY KEY,
            source TEXT,
            section TEXT,
            text TEXT,
            embedding_json TEXT
        )
        """
    )
    for i, d in enumerate(docs):
        cur.execute(
            "INSERT INTO chunks (id, source, section, text, embedding_json) VALUES (?, ?, ?, ?, ?)",
            (i, d["source"], d["section"], d["text"], json.dumps(vectors[i].tolist())),
        )
    conn.commit()

    query = "How many annual leave days do I get?"
    qv = toy_embed(query)
    hits = top_k_search(qv, vectors, k=3)

    print("=== Top-k vector search (NumPy) ===")
    for idx, score in hits:
        d = docs[idx]
        print(f"score={score:.4f} source={d['source']} section={d['section']} text={d['text']}")

    # Metadata filter example (SQL) + local re-rank of filtered rows.
    print("\n=== Metadata-filtered search (source = it_policy.md) ===")
    cur.execute("SELECT id, source, section, text, embedding_json FROM chunks WHERE source = ?", ("it_policy.md",))
    rows = cur.fetchall()
    filtered = []
    for row in rows:
        emb = np.array(json.loads(row[4]), dtype=np.float32)
        filtered.append((row[0], float(np.dot(emb, qv)), row[1], row[2], row[3]))
    filtered.sort(key=lambda x: x[1], reverse=True)
    for row in filtered:
        print(f"score={row[1]:.4f} source={row[2]} section={row[3]} text={row[4]}")

    conn.close()

    assert docs[hits[0][0]]["source"] == "hr_policy.md"
    assert all(r[2] == "it_policy.md" for r in filtered)
    print(f"\nSaved SQLite demo DB: {db_path}")
    print("All checks passed.")


if __name__ == "__main__":
    main()
