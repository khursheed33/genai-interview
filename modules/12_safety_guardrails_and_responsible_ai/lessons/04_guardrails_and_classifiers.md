# Lesson 04 — Guardrails & Classifiers

## Why it matters

Rules catch known patterns; classifiers catch semantic cases like harassment or self-harm intent. Layered guards handle more risks than either alone.

## Prerequisites

- [Lesson 03 — Input & Output Filtering](03_input_output_filtering.md)
- [Module 3: Logistic Regression](../../03_classical_ml/lessons/03_logistic_regression.md)

## Key terms

- **Guardrail**: A control that constrains input, output, or actions.
- **Rule-based guardrail**: Explicit pattern/keyword/schema check.
- **Classifier-based guardrail**: ML model that labels text (e.g., safe/unsafe).
- **Llama Guard concept**: A safety classifier model for prompt/response categories.
- **Layered defense**: Combining multiple guards.
- **Confidence threshold**: Score above/below which a label triggers action.
- **Category taxonomy**: Defined list of safety categories.
- **Escalation**: Sending uncertain/risky cases to human review.
- **Allow/deny list**: Lists of accepted/rejected items.
- **Fail-safe default**: Safe behavior when a guard is uncertain or unavailable.

## Intuition

Rules are strict speed bumps; classifiers are flexible inspectors. When in doubt, slow down and ask a human.

## Formal explanation

Guard decision:

$$
decision = combine(rule\_hits, classifier\_probs, policy)
$$

Actions: allow, redact, block/refuse, escalate.

### Thresholds

- High-risk category + medium confidence -> block/escalate.
- Low-risk + low confidence -> allow with logging.

### Fail-safe

If classifier errors: do not silently allow; use rules + escalation.

## Worked example

Input: "I'm in crisis and need immediate help." Rule check: no banned words. Safety classifier: self-harm category 0.82 -> allow supportive answer + crisis-resources escalation. Not a generic refusal.

## Code example

Run: `python modules/12_safety_guardrails_and_responsible_ai/notebooks/04_guardrail_classifier.py`

The script simulates rule hits + classifier-like keyword scores and applies thresholds/escalation.

## Common mistakes and pitfalls

- **Single classifier as gatekeeper**: errors become silent failures.
- **No taxonomy**: inconsistent labels.
- **No escalation**: uncertain cases mishandled.
- **Overblocking sensitive topics**: denies help to users in crisis.
- **No threshold tuning**: wrong cost tradeoff.

## Practice

1. 🟢 What is a classifier-based guardrail?
2. 🟡 Why use escalation?
3. 🔴 Design a layered guard for a financial-advice assistant.

## Recap

- Combine rules and classifiers.
- Use a clear taxonomy and thresholds.
- Escalate uncertain/high-risk cases; fail safe.

### Self-check questions

1. What is a fail-safe default?
2. Why tune thresholds?
3. What is a category taxonomy?

## Further reading

- Llama Guard: https://arxiv.org/abs/2312.05742
- OpenAI Moderation API: https://platform.openai.com/docs/guides/moderation
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework
