"""Module 8 Notebook 01: Fine-tune vs prompt vs RAG decision (offline).

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/01_finetune_decision.py
"""

from __future__ import annotations


def recommend(needs_fresh_knowledge: bool, needs_strict_behavior: bool, has_training_data: bool) -> str:
    """Return a simple recommendation based on three key signals."""
    if needs_fresh_knowledge:
        return "RAG (+ prompt engineering)"
    if needs_strict_behavior and has_training_data:
        return "Fine-tuning (+ prompt engineering)"
    return "Prompt engineering first"


def monthly_token_cost(requests: int, prompt_tokens: int, completion_tokens: int, price_per_1k: float) -> float:
    """Approximate monthly inference cost from token usage."""
    tokens_per_request = prompt_tokens + completion_tokens
    return requests * (tokens_per_request / 1000.0) * price_per_1k


def break_even_months(training_cost: float, baseline_monthly: float, adapted_monthly: float) -> float | None:
    """Return months to recover training cost from monthly savings, or None if no savings."""
    monthly_savings = baseline_monthly - adapted_monthly
    if monthly_savings <= 0:
        return None
    return training_cost / monthly_savings


def main() -> None:
    print("=== Decision examples ===")
    cases = [
        {"name": "Policy bot with weekly updates", "fresh": True, "strict": True, "data": True},
        {"name": "Strict JSON classifier", "fresh": False, "strict": True, "data": True},
        {"name": "Strict format but no labels yet", "fresh": False, "strict": True, "data": False},
    ]
    for case in cases:
        choice = recommend(case["fresh"], case["strict"], case["data"])
        print(f"- {case['name']}: {choice}")

    print("\n=== Cost / break-even example ===")
    requests = 100_000
    price_per_1k = 0.002  # dollars per 1k tokens
    baseline = monthly_token_cost(requests, prompt_tokens=900, completion_tokens=30, price_per_1k=price_per_1k)
    finetuned = monthly_token_cost(requests, prompt_tokens=200, completion_tokens=30, price_per_1k=price_per_1k)
    training_cost = 420.0
    months = break_even_months(training_cost, baseline, finetuned)

    print(f"Baseline monthly cost:   ${baseline:,.2f}")
    print(f"Fine-tuned monthly cost: ${finetuned:,.2f}")
    print(f"Monthly savings:         ${baseline - finetuned:,.2f}")
    print(f"Training cost:           ${training_cost:,.2f}")
    print(f"Break-even months:       {months:.2f}")

    # Simple assertion to catch accidental edits.
    assert recommend(True, False, False).startswith("RAG")
    assert round(baseline - finetuned, 2) == 140.0
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
