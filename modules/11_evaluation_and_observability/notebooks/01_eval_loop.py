"""Module 11 Notebook 01: Eval-driven acceptance gate (offline).

Run:
    python modules/11_evaluation_and_observability/notebooks/01_eval_loop.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class EvalResult:
    name: str
    schema_validity: float
    faithfulness: float
    latency_p95_ms: int


def accept(candidate: EvalResult, baseline: EvalResult) -> tuple[bool, list[str]]:
    """Accept candidate only if critical metrics don't regress beyond thresholds."""
    reasons: list[str] = []
    if candidate.schema_validity < 0.95:
        reasons.append("schema validity below 0.95")
    if candidate.schema_validity < baseline.schema_validity - 0.01:
        reasons.append("schema validity regressed > 1 point")
    if candidate.faithfulness < baseline.faithfulness - 0.03:
        reasons.append("faithfulness regressed > 3 points")
    if candidate.latency_p95_ms > baseline.latency_p95_ms * 1.2:
        reasons.append("p95 latency more than 20% worse")
    return (not reasons), reasons


def main() -> None:
    baseline = EvalResult("v1", schema_validity=0.96, faithfulness=0.90, latency_p95_ms=1500)
    candidates = [
        EvalResult("v2-tone", schema_validity=0.89, faithfulness=0.91, latency_p95_ms=1550),
        EvalResult("v3-safe", schema_validity=0.97, faithfulness=0.92, latency_p95_ms=1600),
    ]

    print("=== Eval loop demo ===")
    print(f"baseline: {baseline}")
    for c in candidates:
        ok, reasons = accept(c, baseline)
        print(f"\n{candidate_name(c)}: accept={ok}")
        print(" reasons:", reasons or ["all gates passed"])

    assert accept(candidates[0], baseline)[0] is False
    assert accept(candidates[1], baseline)[0] is True
    print("\nAll checks passed.")


def candidate_name(c: EvalResult) -> str:
    return c.name


if __name__ == "__main__":
    main()
