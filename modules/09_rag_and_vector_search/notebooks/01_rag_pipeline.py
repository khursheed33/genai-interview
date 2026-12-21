"""Module 9 Notebook 01: Tiny offline RAG pipeline skeleton.

Run:
    python modules/09_rag_and_vector_search/notebooks/01_rag_pipeline.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Doc:
    doc_id: str
    text: str


def retrieve(query: str, docs: list[Doc], k: int = 2) -> list[Doc]:
    """Very small lexical retriever: score by shared word count."""
    q_words = set(query.lower().split())
    scored = []
    for doc in docs:
        d_words = set(doc.text.lower().replace(".", " ").split())
        score = len(q_words & d_words)
        scored.append((score, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [d for score, d in scored[:k] if score > 0]


def build_prompt(question: str, context_docs: list[Doc]) -> str:
    context = "\n".join(f"[{d.doc_id}] {d.text}" for d in context_docs) or "[none]"
    return (
        "Answer using only the context. If missing, say 'I don't know from the provided documents.'\n"
        f"Question: {question}\n"
        f"Context:\n{context}\n"
        "Answer with citation:"
    )


def generate_grounded_answer(question: str, context_docs: list[Doc]) -> str:
    """Offline 'generator' for demo: returns the most relevant sentence with citation."""
    if not context_docs:
        return "I don't know from the provided documents."
    # Simple rule: if question asks about leave days, return matching doc text.
    q = question.lower()
    for d in context_docs:
        if "leave" in q and "leave" in d.text.lower():
            return f"{d.text} [{d.doc_id}]"
    top = context_docs[0]
    return f"Based on context: {top.text} [{top.doc_id}]"


def main() -> None:
    docs = [
        Doc("hr_policy.md", "Employees receive 24 days of annual leave per year."),
        Doc("it_policy.md", "VPN is required for remote access."),
        Doc("security.md", "Use MFA for all internal systems."),
    ]

    question = "How many annual leave days do employees get?"
    retrieved = retrieve(question, docs, k=2)
    prompt = build_prompt(question, retrieved)
    answer = generate_grounded_answer(question, retrieved)

    print("=== Retrieved ===")
    for d in retrieved:
        print(f"- {d.doc_id}")
    print("\n=== Prompt ===")
    print(prompt)
    print("\n=== Answer ===")
    print(answer)

    assert len(retrieved) >= 1
    assert "24 days" in answer
    assert "[hr_policy.md]" in answer
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
