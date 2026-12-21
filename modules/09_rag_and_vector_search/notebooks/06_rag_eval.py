"""Module 9 Notebook 06: Tiny RAG evaluation (offline).

Run:
    python modules/09_rag_and_vector_search/notebooks/06_rag_eval.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Doc:
    doc_id: str
    text: str


def lexical_retrieve(query: str, docs: list[Doc], k: int = 2) -> list[Doc]:
    q = set(query.lower().replace("?", "").split())
    scored = []
    for d in docs:
        words = set(d.text.lower().replace(".", "").split())
        scored.append((len(q & words), d))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [d for s, d in scored[:k] if s > 0]


def generate_answer(question: str, ctx: list[Doc]) -> dict:
    """Tiny grounded generator: choose the context doc that matches question intent."""
    if not ctx:
        return {"answer": "I don't know from the provided documents.", "citations": []}
    q = question.lower()
    for d in ctx:
        text = d.text.lower()
        if "leave" in q and "leave" in text:
            return {"answer": "Employees receive 24 days of annual leave per year.", "citations": [d.doc_id]}
        if "vpn" in q and "vpn" in text:
            return {"answer": "VPN is required for remote access.", "citations": [d.doc_id]}
        if ("mfa" in q or "authentication" in q) and "mfa" in text:
            return {"answer": "Use MFA for all internal systems.", "citations": [d.doc_id]}
    return {"answer": f"Based on context: {ctx[0].text}", "citations": [ctx[0].doc_id]}


def hit_at_k(retrieved: list[Doc], expected_source: str) -> float:
    return 1.0 if any(d.doc_id == expected_source for d in retrieved) else 0.0


def citation_supported(answer: str, citations: list[str], docs: list[Doc]) -> float:
    if not citations:
        return 0.0
    cited = [d for d in docs if d.doc_id in citations]
    text = " ".join(d.text.lower() for d in cited)
    # simple support check: key answer numbers/keywords must appear in cited text
    for token in ["24", "vpn", "mfa"]:
        if token in answer.lower() and token not in text:
            return 0.0
    return 1.0


def main() -> None:
    docs = [
        Doc("hr_policy.md", "Employees receive 24 days of annual leave per year."),
        Doc("it_policy.md", "VPN is required for remote access."),
        Doc("security.md", "Use MFA for all internal systems."),
    ]

    golden = [
        {"question": "How many annual leave days do employees get?", "expected_source": "hr_policy.md", "must_include": "24"},
        {"question": "Is VPN required for remote access?", "expected_source": "it_policy.md", "must_include": "VPN"},
        {"question": "What authentication is required for internal systems?", "expected_source": "security.md", "must_include": "MFA"},
    ]

    hit_scores = []
    support_scores = []
    answer_scores = []

    print("=== RAG evaluation ===")
    for item in golden:
        retrieved = lexical_retrieve(item["question"], docs, k=2)
        result = generate_answer(item["question"], retrieved)
        hit = hit_at_k(retrieved, item["expected_source"])
        supported = citation_supported(result["answer"], result["citations"], docs)
        answered = 1.0 if item["must_include"].lower() in result["answer"].lower() else 0.0

        hit_scores.append(hit)
        support_scores.append(supported)
        answer_scores.append(answered)

        print(f"\nQ: {item['question']}")
        print(" retrieved:", [d.doc_id for d in retrieved])
        print(" answer:", result["answer"])
        print(" citations:", result["citations"])
        print(f" hit@2={hit:.0f} supported={supported:.0f} answer_contains_expected={answered:.0f}")

    def avg(xs: list[float]) -> float:
        return sum(xs) / len(xs)

    print("\n=== Summary ===")
    print(f"hit@2: {avg(hit_scores):.2f}")
    print(f"citation_supported: {avg(support_scores):.2f}")
    print(f"answer_contains_expected: {avg(answer_scores):.2f}")

    assert avg(hit_scores) == 1.0
    assert avg(support_scores) == 1.0
    assert avg(answer_scores) == 1.0
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
