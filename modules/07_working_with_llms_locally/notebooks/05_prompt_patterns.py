"""
Lesson 05 demo: prompt patterns and structured-output validation (offline).

This script shows prompt templates for:
- zero-shot
- few-shot
- chain-of-thought style
- JSON-only structured output

No network or model downloads. A tiny mock "model" returns canned responses so
you can inspect the prompt contract and validation flow.

Run:
    python modules/07_working_with_llms_locally/notebooks/05_prompt_patterns.py
"""

from __future__ import annotations

import json
from typing import Any


def build_zero_shot_prompt(ticket: str) -> str:
    return f"""You are a support ticket classifier.
Return JSON only with keys: category, confidence.
category must be one of: billing, bug, feature_request.
confidence must be one of: low, medium, high.

Ticket: "{ticket}"
"""


def build_few_shot_prompt(ticket: str) -> str:
    return f"""You are a support ticket classifier.
Return JSON only with keys: category, confidence.
category must be one of: billing, bug, feature_request.
confidence must be one of: low, medium, high.

Example 1:
Ticket: "I was charged twice this month."
Output: {{"category":"billing","confidence":"high"}}

Example 2:
Ticket: "Please add dark mode."
Output: {{"category":"feature_request","confidence":"high"}}

Now classify this ticket.
Ticket: "{ticket}"
Output:"""


def build_cot_prompt(question: str) -> str:
    # In production, you may keep reasoning internal and request a concise final field.
    return f"""You are a careful math tutor.
Solve the problem step by step.
Then give the final answer on a new line as: Final: <answer>

Question: {question}
"""


def mock_model(prompt: str) -> str:
    """Deterministic fake responses that mimic model behavior for the demo."""
    p = prompt.lower()
    if "ticket classifier" in p and "app crashes" in p:
        return '{"category":"bug","confidence":"high"}'
    if "ticket classifier" in p and "charged twice" in p:
        return '{"category":"billing","confidence":"high"}'
    if "step by step" in p and "(12*3)+4" in p:
        return "First compute 12*3 = 36. Then add 4 to get 40.\nFinal: 40"
    if "return json only" in p:
        # Fallback fake JSON for unknown tickets.
        return '{"category":"feature_request","confidence":"low"}'
    return "I am not sure."


def validate_ticket_json(text: str) -> dict[str, Any]:
    """Validate the structured output contract."""
    data = json.loads(text)  # may raise JSONDecodeError
    if not isinstance(data, dict):
        raise ValueError("Output must be a JSON object")

    required = {"category", "confidence"}
    if set(data.keys()) != required:
        raise ValueError(f"Output keys must be exactly {sorted(required)}")

    allowed_category = {"billing", "bug", "feature_request"}
    allowed_conf = {"low", "medium", "high"}
    if data["category"] not in allowed_category:
        raise ValueError(f"Invalid category: {data['category']}")
    if data["confidence"] not in allowed_conf:
        raise ValueError(f"Invalid confidence: {data['confidence']}")
    return data


def main() -> None:
    ticket = "The app crashes when I tap Export."

    print("=== Zero-shot prompt ===")
    zero = build_zero_shot_prompt(ticket)
    print(zero)
    zero_out = mock_model(zero)
    print("Model output:", zero_out)
    print("Validated:", validate_ticket_json(zero_out))

    print("\n=== Few-shot prompt ===")
    few = build_few_shot_prompt(ticket)
    print(few)
    few_out = mock_model(few)
    print("Model output:", few_out)
    print("Validated:", validate_ticket_json(few_out))

    print("\n=== Chain-of-thought style prompt ===")
    cot = build_cot_prompt("What is (12*3)+4?")
    print(cot)
    cot_out = mock_model(cot)
    print("Model output:\n" + cot_out)

    print("\n=== Invalid JSON example (what validation catches) ===")
    bad_output = '{"category":"crash","confidence":"high"}'  # invalid category
    try:
        validate_ticket_json(bad_output)
    except Exception as exc:
        print("Bad output:", bad_output)
        print("Validation error:", exc)

    # Real local-model example (optional, when Ollama is installed and running):
    # import subprocess
    # prompt = build_zero_shot_prompt(ticket)
    # result = subprocess.run(["ollama", "run", "llama3.2:3b", prompt], capture_output=True, text=True)
    # print(result.stdout)


if __name__ == "__main__":
    main()
