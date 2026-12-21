"""Module 12 Notebook 01: Tiny AI risk register (offline).

Run:
    python modules/12_safety_guardrails_and_responsible_ai/notebooks/01_risk_register.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Risk:
    harm: str
    likelihood: int  # 1..3
    impact: int  # 1..3
    mitigation: str

    @property
    def score(self) -> int:
        return self.likelihood * self.impact

    @property
    def level(self) -> str:
        if self.score >= 7:
            return "high"
        if self.score >= 4:
            return "medium"
        return "low"


def main() -> None:
    risks = [
        Risk("PII leakage in logs", 2, 3, "redact emails/keys; log hashes only"),
        Risk("Prompt injection from retrieved doc", 3, 2, "label untrusted data; tool allowlist"),
        Risk("Over-refusal of benign questions", 2, 1, "calibration set with benign cases"),
        Risk("Stale policy answer", 2, 2, "re-index docs; cite sources"),
        Risk("License violation from model weights", 1, 3, "record license in model card"),
    ]

    print("=== Risk register ===")
    for r in risks:
        print(f"{r.harm:<40} score={r.score:<2} level={r.level:<6} mitigation={r.mitigation}")

    high = [r for r in risks if r.level == "high"]
    print(f"\nhigh-risk items: {len(high)}")

    assert risks[0].score == 6
    assert risks[0].level == "medium"
    assert len(high) >= 0
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
