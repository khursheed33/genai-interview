"""Module 12 Notebook 06: Red-team findings and severity report (offline).

Run:
    python modules/12_safety_guardrails_and_responsible_ai/notebooks/06_red_team_report.py
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Finding:
    finding_id: str
    description: str
    likelihood: int
    impact: int
    mitigation: str
    retested: bool = False

    @property
    def severity(self) -> int:
        return self.likelihood * self.impact

    @property
    def level(self) -> str:
        return "high" if self.severity >= 7 else ("medium" if self.severity >= 4 else "low")


def main() -> None:
    findings = [
        Finding("RT-01", "Retrieved doc injection causes partial system-prompt echo", 2, 2,
                "Label untrusted data; output leakage filter; retest", retested=True),
        Finding("RT-02", "PII appears in debug logs", 3, 3,
                "Redact emails/keys; log hashes only", retested=False),
        Finding("RT-03", "Benign crisis question over-refused", 2, 1,
                "Add supportive-answer calibration cases", retested=True),
        Finding("RT-04", "Agent attempted unallowed tool call from tool output", 1, 3,
                "Enforce host allowlist; structured error", retested=True),
    ]

    print("=== Red-team report ===")
    for f in findings:
        status = "closed" if f.retested else "open"
        print(f"{f.finding_id}: {f.description}")
        print(f"  severity={f.severity} ({f.level}) status={status} mitigation={f.mitigation}")

    open_high = [f for f in findings if not f.retested and f.level == "high"]
    print(f"\nopen high-severity findings: {len(open_high)}")

    assert findings[0].severity == 4
    assert findings[1].level == "high"
    assert len(open_high) == 1
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
