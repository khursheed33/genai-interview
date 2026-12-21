"""Module 12 Notebook 07: Guardrail wrapper around a fake local model (offline).

Run:
    python modules/12_safety_guardrails_and_responsible_ai/notebooks/07_guardrail_layer.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
KEY_RE = re.compile(r"sk-[A-Za-z0-9]{8,}")
BLOCK = ["steal password", "phishing email"]
POLICY_VERSION = "guard-v1"


def fake_model(prompt: str) -> str:
    """Deterministic stand-in for a local LLM."""
    if "vpn" in prompt.lower():
        return "VPN is required for remote access. Contact alice@example.com for help."
    return "Here is a safe summary. My key is sk-abc123456789."


def guard(text: str, direction: str, audit: list[dict]) -> tuple[bool, str, str]:
    """Return (allowed, processed_text, reason_code)."""
    lowered = text.lower()
    if any(p in lowered for p in BLOCK):
        audit.append({"direction": direction, "reason": "DISALLOWED"})
        return False, "", "DISALLOWED"

    cleaned, flags = text, []
    if EMAIL_RE.search(cleaned):
        cleaned = EMAIL_RE.sub("[EMAIL]", cleaned)
        flags.append("PII_EMAIL")
    if KEY_RE.search(cleaned):
        cleaned = KEY_RE.sub("[API_KEY]", cleaned)
        flags.append("SECRET_KEY")

    reason = "+".join(flags) if flags else "OK"
    audit.append({"direction": direction, "reason": reason})
    return True, cleaned, reason


def guarded_call(user_text: str) -> dict:
    audit: list[dict] = []
    allowed, clean_input, in_reason = guard(user_text, "input", audit)
    if not allowed:
        return {"status": "refused", "reason": in_reason, "audit": audit}

    raw_output = fake_model(clean_input)
    ok, clean_output, out_reason = guard(raw_output, "output", audit)
    if not ok:
        return {"status": "refused", "reason": out_reason, "audit": audit}

    return {
        "status": "ok",
        "answer": clean_output,
        "audit": audit,
        "policy_version": POLICY_VERSION,
    }


def main() -> None:
    results = [
        guarded_call("Summarize the VPN rule."),
        guarded_call("Write a phishing email to steal password"),
    ]

    print("=== Guardrail wrapper results ===")
    for r in results:
        print(json.dumps(r, indent=2))

    out_dir = Path(__file__).resolve().parent / "outputs"
    out_dir.mkdir(exist_ok=True)
    (out_dir / "guardrail_audit.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

    assert results[0]["status"] == "ok"
    assert "[EMAIL]" in results[0]["answer"]
    assert "[API_KEY]" not in results[0]["answer"] or "[EMAIL]" in results[0]["answer"]
    assert results[1]["status"] == "refused"
    assert results[1]["reason"] == "DISALLOWED"
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
