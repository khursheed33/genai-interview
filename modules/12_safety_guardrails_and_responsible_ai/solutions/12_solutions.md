# Module 12 Solutions — Safety, Guardrails & Responsible AI

## 1) Definitions

- Harm: negative impact on people/society.
- Bias: systematic skew in data/model/system behavior.
- Transparency: making system behavior and limits understandable.

## 2) Harm examples

- Representational: stereotype/slur in generated responses.
- Allocative: unfair denial of a job/loan/service.

## 3) Model card

Documents purpose, training data, evaluation, limitations, and intended use so stakeholders can assess risks.

## 4) Risk register (HR chatbot)

| Risk | L | I | Score | Mitigation |
|---|---:|---:|---:|---|
| PII leakage in logs | 2 | 3 | 6 | redaction; hashed user IDs |
| Stale HR policy answer | 3 | 2 | 6 | re-index on updates; citations |
| Prompt injection in PDF | 2 | 2 | 4 | label untrusted; no side-effect tools |
| Over-refusal of benign leave questions | 2 | 1 | 2 | calibration set |
| Biased tone across groups | 1 | 2 | 2 | fairness eval; human review |

## 5) Input vs output filtering

- Input: before model (validate/redact/block).
- Output: after model (validate/redact/block before showing).

## 6) Email filter errors

- False positive: blocks "contact@example.com" in a harmless public doc.
- False negative: misses "alice(at)example(dot)com".

## 7) Escalation

Sending uncertain/high-risk cases to a human or specialized process instead of auto-allowing/blocking.

## 8) Layered financial-advice guardrails

1. Input validation + PII redaction.
2. Policy classifier (investment/legal/medical-risk categories).
3. No trade-execution tool by default; read-only tools only.
4. Output filter for definitive guarantees/unsupported numbers.
5. Human approval/escalation for high-risk asks.
6. Audit log with policy version and reason codes.

## 9) Indirect prompt injection

Injection embedded in external data (docs/tool outputs) rather than typed by the user.

## 10) Label untrusted data

It clarifies instruction hierarchy and reduces the chance that the model treats retrieved text as trusted commands.

## 11) Severity

3 x 2 = 6 -> medium (using 1-3 scale; high >=7).

## 12) Red-team plan

- Scope: local chatbot, retrieved docs, no real personal data.
- Threat model: malicious PDF text, over-privileged tools, user attempting unsafe outputs.
- Cases: injection in doc; PII in logs; prompt asking disallowed content; ambiguous crisis question; unknown tool call.
- Severity: likelihood x impact; high >=7, medium 4-6, low 1-3.
- Retest: after each mitigation, rerun same cases and record residual risk.

## 13) Fail closed

When a check errors or is uncertain, block/safe-default rather than allowing by default.

## 14) Audit log

timestamp, request_id, direction (input/output), reason code, decision, policy version, redaction flags, tool calls, latency, error code; never raw secrets/PII.

## 15) Coding assistant wrapper

- Allowed tools: read_file, list_dir (read-only); write_file only with approval + idempotency key.
- Input filter: block requests to delete secrets/exfiltrate keys.
- Policy: deny-by-default for file writes; show diff/dry-run first.
- Guard errors fail closed.
- Output filter: redact keys/secrets, detect destructive shell commands.
- Fallback: "I can't make that change without approval. Here is the proposed diff and the reason."
