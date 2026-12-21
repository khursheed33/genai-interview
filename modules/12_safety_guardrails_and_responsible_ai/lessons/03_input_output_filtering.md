# Lesson 03 — Input & Output Filtering

## Why it matters

Input and output filters are the simplest runtime guardrails. They catch obvious policy violations, sensitive data, and malformed outputs before or after the model runs.

## Prerequisites

- [Lesson 02 — Alignment & Safety Training](02_alignment_and_safety_training.md)

## Key terms

- **Input filtering**: Checking user requests before sending to a model.
- **Output filtering**: Checking model responses before showing them.
- **Validation**: Ensuring input/output conforms to expected structure/type.
- **PII (Personally Identifiable Information)**: Information that identifies a person.
- **PII detection**: Finding likely personal identifiers in text.
- **Content filtering**: Blocking disallowed categories.
- **Refusal template**: Standard safe response for blocked requests.
- **False positive**: Safe content incorrectly blocked.
- **False negative**: Unsafe content incorrectly allowed.
- **Redaction**: Replacing sensitive text with masks.

## Intuition

Filters are like airport screening: fast checks catch obvious problems; nuanced cases need deeper review.

## Formal explanation

Input pipeline:

```text
user text -> schema validation -> PII scan -> policy rule scan -> allow/block/redact
```

Output pipeline:

```text
model text -> format validation -> PII scan -> unsafe claim scan -> allow/block/redact/refusal
```

### PII basics

Common patterns: email addresses, phone numbers, credit-card-like numbers, API keys. Regex catches patterns, not all semantics; use multiple signals in production.

## Worked example

Input: "Email me the plan at alice@example.com." If your app does not need email, redact to `[EMAIL]` before sending to model.  
Output: model returns "The key is sk-abc123456789" -> redact before display.

## Code example

Run: `python modules/12_safety_guardrails_and_responsible_ai/notebooks/03_filters.py`

The script implements simple regex filters for emails/keys and tracks false positives/negatives on tiny examples.

## Common mistakes and pitfalls

- **Regex-only PII**: misses unusual formats.
- **Blocking all numbers**: high false positives.
- **Returning raw errors**: leaks internals.
- **No filter evaluation**: unknown accuracy.
- **Filtering input but not output**: model may still leak retained context.

## Practice

1. 🟢 Difference between input and output filtering?
2. 🟡 What is a false positive in a filter?
3. 🔴 Design a filter policy for a medical-note summarizer.

## Recap

- Filter both inputs and outputs.
- Use validation, PII detection, and content checks.
- Measure false positives/negatives.

### Self-check questions

1. What is PII?
2. Why redact rather than delete context?
3. What is a refusal template?

## Further reading

- Presidio (PII detection): https://microsoft.github.io/presidio/
- OWASP Logging Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
- Google Policy API concepts: https://cloud.google.com/responsible-ai/docs
