# Lesson 07 — Building a Guardrail Layer

## Why it matters

A guardrail layer gives one consistent place to apply validation, filtering, policy decisions, logging, and fallbacks around a model.

## Prerequisites

- [Lessons 01-06](01_responsible_ai_foundations.md)
- [Module 11: Observability](../../11_evaluation_and_observability/lessons/06_observability_cost_latency.md)

## Key terms

- **Guardrail wrapper**: Code layer around a model that checks inputs/outputs.
- **Policy engine**: Component that decides allow/block/escalate.
- **Middleware**: Code that runs before/after the core handler.
- **Redaction**: Replacing sensitive text with masks.
- **Audit log**: Record of decisions and events for review.
- **Fallback response**: Safe response when the request is blocked.
- **Fail closed**: Block by default when a check errors.
- **Fail open**: Allow by default when a check errors (usually unsafe).
- **Deny-by-default**: Only explicitly allowed actions proceed.
- **Safe completion**: Response that follows policy and avoids harmful content.

## Intuition

Put the model behind a reception desk: the desk checks IDs, applies rules, and keeps a log before anyone enters.

## Formal explanation

Wrapper pipeline:

```text
input -> validate -> filter -> policy decision
  -> if blocked: refusal + log
  -> if allowed: model call -> output filter -> log -> response
```

Design choices:
- fail closed on guard errors
- structured decisions with reason codes
- log summaries, not raw secrets
- version policies and prompts

## Worked example

Input: "Summarize this note. Contact: alice@example.com. Key: sk-abc..."  
Wrapper redacts email/key, calls model, filters output, logs `PII_REDACTED` and returns summary.

## Code example

Run: `python modules/12_safety_guardrails_and_responsible_ai/notebooks/07_guardrail_layer.py`

The script implements a minimal guardrail wrapper around a deterministic fake model with input checks, output checks, and an audit log.

## Common mistakes and pitfalls

- **Fail open on errors**: unsafe default.
- **Logging raw sensitive text**: privacy issue.
- **No reason codes**: hard to debug.
- **Too many hard blocks**: poor UX.
- **No policy version**: can't audit which rules applied.

## Practice

1. 🟢 What is fail closed?
2. 🟡 Why log reason codes?
3. 🔴 Design a guardrail wrapper for a local coding assistant with file writes.

## Recap

- Centralize safety checks in a wrapper.
- Fail closed, log summaries, and use reason codes.
- Version policies and test with a red-team set.

### Self-check questions

1. What is middleware here?
2. Why deny-by-default?
3. What belongs in an audit log?

## Further reading

- OWASP LLM Top 10: https://genai.owasp.org/llm-top-10/
- FastAPI middleware: https://fastapi.tiangolo.com/advanced/middleware/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
