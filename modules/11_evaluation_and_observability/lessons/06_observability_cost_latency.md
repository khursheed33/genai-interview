# Lesson 06 — Observability, Cost & Latency

## Why it matters

Even a good LLM feature can fail in production due to latency spikes, token cost, or silent tool errors. Observability makes behavior measurable and debuggable.

## Prerequisites

- [Lesson 05 — Regression Testing & Versioning](05_regression_testing_and_versioning.md)
- [Module 10: Reliability](../../10_agents_and_tool_use/lessons/07_reliability_and_failure_modes.md)

## Key terms

- **Observability**: Ability to understand system behavior from logs, traces, and metrics.
- **Log**: Event record (e.g., "tool call started").
- **Trace**: End-to-end record of a request across steps.
- **Span**: A timed segment of a trace (one tool call or LLM call).
- **Metric**: Numeric measurement over time (latency, error rate).
- **Token count**: Number of input/output tokens used.
- **Cost tracking**: Attributing monetary cost to requests/features.
- **Latency**: Time to response (or first token).
- **P50/P95 latency**: 50th/95th percentile latency.
- **Redaction**: Removing sensitive data from logs.

## Intuition

Logs tell you what happened, traces tell you the story, metrics tell you trends. Redaction keeps the story safe.

## Formal explanation

Track per request:
- request id, timestamp
- prompt/config version
- input/output token counts
- latency per span
- tool calls and statuses
- error codes
- estimated cost

Cost estimate:

$$
Cost = \frac{input\_tokens}{1000} \cdot price_{in} + \frac{output\_tokens}{1000}\cdot price_{out}
$$

Latency percentiles are more useful than averages because a few slow calls hurt users.

## Worked example

RAG request trace:
- retrieve span: 120 ms
- embed query: 80 ms
- LLM: 1400 ms
- total: 1600 ms
- tokens: 900 in, 120 out
- cost with $0.002/1k: (1020/1000)*0.002 = $0.00204

P95 latency over 1,000 requests is 2.4s -> need optimization.

## Code example

Run: `python modules/11_evaluation_and_observability/notebooks/06_observability.py`

The script logs simulated spans, computes token cost and P95 latency, and demonstrates redaction.

## Common mistakes and pitfalls

- **Logging secrets/PII**: privacy/security risk.
- **Only averages**: hides tail latency.
- **No request IDs**: can't stitch logs.
- **No version tags**: can't connect issue to a prompt/model change.
- **Uncontrolled log volume**: high cost/noise.

## Practice

1. 🟢 What is a trace?
2. 🟡 Why use P95 instead of only mean latency?
3. 🔴 Design log fields for a RAG request with redaction.

## Recap

- Use logs, traces, and metrics together.
- Track tokens/cost/latency per request.
- Redact sensitive content and watch tail latency.

### Self-check questions

1. What is a span?
2. What does P95 mean?
3. Why redact logs?

## Further reading

- OpenTelemetry: https://opentelemetry.io/docs/
- Prometheus metrics: https://prometheus.io/docs/concepts/metric_types/
- OWASP logging guidance: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
