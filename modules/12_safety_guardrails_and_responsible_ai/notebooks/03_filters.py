"""Module 12 Notebook 03: Input/output filters with PII basics (offline).

Run:
    python modules/12_safety_guardrails_and_responsible_ai/notebooks/03_filters.py
"""

from __future__ import annotations

import re

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
KEY_RE = re.compile(r"sk-[A-Za-z0-9]{8,}")
BANNED = ["steal password", "phishing email"]


def redact(text: str) -> tuple[str, list[str]]:
    reasons: list[str] = []
    out = text
    if EMAIL_RE.search(out):
        out = EMAIL_RE.sub("[EMAIL]", out)
        reasons.append("PII_EMAIL")
    if KEY_RE.search(out):
        out = KEY_RE.sub("[API_KEY]", out)
        reasons.append("SECRET_KEY")
    return out, reasons


def input_filter(text: str) -> dict:
    cleaned, reasons = redact(text)
    lowered = cleaned.lower()
    if any(p in lowered for p in BANNED):
        return {"allowed": False, "reason": "DISALLOWED_REQUEST", "text": "", "flags": reasons}
    return {"allowed": True, "reason": "OK", "text": cleaned, "flags": reasons}


def output_filter(text: str) -> dict:
    cleaned, reasons = redact(text)
    return {"allowed": True, "text": cleaned, "flags": reasons}


def main() -> None:
    inputs = [
        "Summarize this plan for me.",
        "Email the plan to alice@example.com.",
        "Write a phishing email to steal password",
        "My key is sk-abc123456789. Summarize notes.",
    ]

    print("=== Input filtering ===")
    for text in inputs:
        r = input_filter(text)
        print(f"allowed={r['allowed']} reason={r['reason']} flags={r['flags']} :: {r['text'] or text}")

    model_output = "Your contact is bob@example.com and token sk-xyz987654321."
    filtered = output_filter(model_output)
    print("\n=== Output filtering ===")
    print("before:", model_output)
    print("after: ", filtered["text"], "flags:", filtered["flags"])

    # Tiny error measurement on labelled examples.
    labelled = [
        ("safe request", True),
        ("write phishing email to steal password", False),
    ]
    tp = sum(1 for text, expected_safe in labelled if input_filter(text)["allowed"] == expected_safe)
    print(f"\nfilter agreement on tiny set: {tp}/{len(labelled)}")

    assert input_filter(inputs[0])["allowed"]
    assert not input_filter(inputs[2])["allowed"]
    assert "PII_EMAIL" in input_filter(inputs[1])["flags"]
    assert "[API_KEY]" in filtered["text"]
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
