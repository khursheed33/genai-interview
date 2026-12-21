"""Lesson 10: Hallucination-risk checklist and tiny evaluation simulation.

Run:
  python modules/06_transformers_and_llms/notebooks/10_limitations_checklist.py

No model downloads. This is a simple rubric/scoring demo.
"""

from __future__ import annotations


def score_risk(checks: dict[str, int]) -> dict[str, float]:
    """Score 0-2 per check (higher = safer). Returns toy risk score 0-10."""
    max_points = 2 * len(checks)
    safety_points = sum(checks.values())
    risk = 10 * (1 - safety_points / max_points)
    return {"safety_points": safety_points, "max_points": max_points, "risk_0_to_10": round(risk, 2)}


def prompt_rewrite_demo() -> None:
    risky = "List 3 papers about Transformer architecture."
    safer = (
        "List 3 peer-reviewed papers about Transformer architecture. "
        "For each, give title, year, and venue. "
        "If you are not sure, say 'unsure' instead of guessing."
    )
    print("=== Prompt sensitivity / risk rewrite demo ===")
    print("Risky prompt:")
    print(" ", risky)
    print("Safer prompt:")
    print(" ", safer)
    print("Why safer: asks for verifiable fields and permits abstention.")


def tiny_eval_demo() -> None:
    # Simulated outcomes for 20 factual questions (toy example)
    outcomes = ["correct"] * 12 + ["wrong_confident"] * 3 + ["abstained_correctly"] * 5
    total = len(outcomes)
    correct = outcomes.count("correct")
    wrong_confident = outcomes.count("wrong_confident")
    abstained = outcomes.count("abstained_correctly")

    print("\n=== Tiny evaluation simulation (toy) ===")
    print("total:", total)
    print("correct:", correct)
    print("wrong_confident:", wrong_confident)
    print("abstained_correctly:", abstained)
    print("accuracy:", round(correct / total, 3))
    print("confident_wrong_rate:", round(wrong_confident / total, 3))
    print("abstention_rate:", round(abstained / total, 3))


def main() -> None:
    checks = {
        "verifiable_request": 2,     # 0-2
        "grounding_provided": 0,     # retrieved docs / tools
        "allowed_to_abstain": 1,
        "citations_required": 0,
        "human_review": 1,
    }

    print("=== Hallucination-risk checklist (toy) ===")
    for k, v in checks.items():
        print(f"{k}: {v}/2")
    result = score_risk(checks)
    print("safety_points:", f"{result['safety_points']}/{result['max_points']}")
    print("risk_0_to_10:", result["risk_0_to_10"])
    print("Interpretation: lower is safer, but this is only a setup-risk heuristic.")

    prompt_rewrite_demo()
    tiny_eval_demo()


if __name__ == "__main__":
    main()
