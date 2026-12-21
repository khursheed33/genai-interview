"""Module 9 Notebook 07: Mini local RAG app (offline, end-to-end).

Creates tiny local Markdown docs, chunks/indexes them, retrieves top-k,
produces cited answers (simulated generator), and runs a small eval.

Run:
    python modules/09_rag_and_vector_search/notebooks/07_local_rag_app.py
"""

from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass
class Chunk:
    chunk_id: str
    source: str
    text: str
    vector: np.ndarray


def l2_normalize(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v)
    return v if n == 0 else v / n


def toy_embed(text: str, dim: int = 12) -> np.ndarray:
    """Deterministic toy embedding for offline demo."""
    v = np.zeros(dim, dtype=np.float32)
    buckets = {
        0: ["leave", "annual", "vacation", "days"],
        1: ["hr", "employee", "policy"],
        2: ["vpn", "remote", "access"],
        3: ["security", "mfa", "password"],
        4: ["invoice", "billing", "pay"],
        5: ["setup", "configure", "install"],
        6: ["error", "e1042", "certificate"],
        7: ["support", "ticket"],
        8: ["how", "what", "is", "required"],
    }
    t = text.lower()
    for i, words in buckets.items():
        for w in words:
            if w in t:
                v[i] += 1.0
    if not np.any(v):
        v[hash(text) % dim] = 1.0
    return l2_normalize(v)


def chunk_markdown(source: str, text: str, max_chars: int = 120) -> list[dict]:
    # Simple paragraph/line chunking with metadata.
    parts = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks = []
    for i, part in enumerate(parts, start=1):
        chunks.append({"chunk_id": f"{source}#chunk{i}", "source": source, "text": part[:max_chars]})
    return chunks


def build_index(doc_dir: Path) -> list[Chunk]:
    chunks: list[Chunk] = []
    for path in sorted(doc_dir.glob("*.md")):
        for c in chunk_markdown(path.name, path.read_text(encoding="utf-8")):
            chunks.append(Chunk(c["chunk_id"], c["source"], c["text"], toy_embed(c["text"])))
    return chunks


def retrieve(question: str, index: list[Chunk], k: int = 2) -> list[tuple[Chunk, float]]:
    qv = toy_embed(question)
    scored = [(c, float(np.dot(c.vector, qv))) for c in index]
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored[:k]


def make_prompt(question: str, retrieved: list[tuple[Chunk, float]]) -> str:
    context_lines = []
    for i, (chunk, score) in enumerate(retrieved, start=1):
        context_lines.append(f"[{i}] source={chunk.source} score={score:.3f}\n{chunk.text}")
    context = "\n\n".join(context_lines)
    return (
        "Answer using only the context. If missing, say \"I don't know from the provided documents.\" "
        "Include citation in [source] format.\n\n"
        f"Question: {question}\n\nContext:\n{context}\n"
    )


def generate_answer(question: str, retrieved: list[tuple[Chunk, float]]) -> str:
    """Offline grounded generator: picks best matching chunk by simple rules."""
    if not retrieved:
        return "I don't know from the provided documents."
    q = question.lower()
    # Pick first chunk that contains a useful keyword.
    for chunk, _ in retrieved:
        text = chunk.text.lower()
        if "leave" in q and "leave" in text:
            return f"Employees receive 24 days of annual leave per year. [{chunk.source}]"
        if "vpn" in q and "vpn" in text:
            return f"VPN is required for remote access. [{chunk.source}]"
        if "mfa" in q and "mfa" in text:
            return f"MFA is required for all internal systems. [{chunk.source}]"
    top = retrieved[0][0]
    if "I don't know" in q:
        return "I don't know from the provided documents."
    # If top score is weak, refuse.
    if retrieved[0][1] < 0.25:
        return "I don't know from the provided documents."
    return f"Based on the documents: {top.text} [{top.source}]"


def run_eval(index: list[Chunk]) -> dict:
    golden = [
        {"q": "How many annual leave days do employees get?", "source": "hr_policy.md", "must": "24"},
        {"q": "Is VPN required for remote access?", "source": "it_policy.md", "must": "VPN"},
        {"q": "Do we need MFA for internal systems?", "source": "security.md", "must": "MFA"},
    ]
    passed = 0
    for item in golden:
        retrieved = retrieve(item["q"], index, k=2)
        ans = generate_answer(item["q"], retrieved)
        ok = item["must"].lower() in ans.lower() and f"[{item['source']}]" in ans
        passed += int(ok)
        print(f"Q: {item['q']}")
        print(f" A: {ans}")
        print(f" PASS={ok}")
    return {"passed": passed, "total": len(golden)}


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "outputs" / "rag_docs"
    out_dir.mkdir(parents=True, exist_ok=True)

    docs = {
        "hr_policy.md": "# HR Policy\n\nEmployees receive 24 days of annual leave per year.\n\nUnused leave can roll over up to 5 days.",
        "it_policy.md": "# IT Policy\n\nVPN is required for remote access.\n\nConfigure the VPN client before connecting from home.",
        "security.md": "# Security Policy\n\nUse MFA for all internal systems.\n\nPasswords must be at least 12 characters.",
    }
    for name, content in docs.items():
        (out_dir / name).write_text(content, encoding="utf-8")

    index = build_index(out_dir)
    print(f"Indexed {len(index)} chunks from {len(docs)} docs in {out_dir}")

    question = "What is the VPN rule for remote work?"
    retrieved = retrieve(question, index, k=2)
    prompt = make_prompt(question, retrieved)
    answer = generate_answer(question, retrieved)

    print("\n=== Retrieved ===")
    for chunk, score in retrieved:
        print(f"- {chunk.chunk_id} score={score:.3f}")
    print("\n=== Prompt (preview) ===")
    print(prompt[:500] + ("..." if len(prompt) > 500 else ""))
    print("\n=== Answer ===")
    print(answer)

    print("\n=== Evaluation ===")
    results = run_eval(index)
    print(f"Eval: {results['passed']}/{results['total']} passed")

    # Save a small run artifact.
    artifact = {
        "question": question,
        "answer": answer,
        "retrieved": [{"chunk_id": c.chunk_id, "source": c.source, "score": s} for c, s in retrieved],
        "eval": results,
    }
    artifact_path = out_dir.parent / "rag_run.json"
    artifact_path.write_text(json.dumps(artifact, indent=2), encoding="utf-8")
    print(f"Saved run artifact: {artifact_path}")

    assert "VPN is required" in answer
    assert results["passed"] == results["total"]
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
