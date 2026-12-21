# Topic 14 — Observability

## Goal

Understand what a running service is doing and whether users are receiving the expected experience. Observability combines logs, metrics, and traces; no single signal replaces the others.

## Three signals

| Signal | Answers | Example |
|---|---|---|
| Logs | What event or error happened? | `request validation failed: missing title` |
| Metrics | How often/how much/how long? | API 5xx rate, P95 latency |
| Traces | Which operations contributed to this request? | API -> database -> queue -> worker |

Use structured logs with stable fields such as timestamp, level, service, environment, route, status, and trace ID. Avoid high-cardinality metric labels such as raw user IDs or arbitrary prompts.

## Trace example

```text
trace_id=tr-a91
  API POST /tasks                 180 ms
    auth validation                 4 ms
    database INSERT               35 ms
    queue publish                  12 ms
  worker send notification       1,240 ms
    provider request             1,180 ms
```

The trace shows that the API was fast but asynchronous notification delivery was slow. A single end-to-end average would not reveal that distinction.

For cross-service traces, propagate trace context across HTTP and queue messages. Each operation is a span with a parent, start/end time, status, and carefully selected attributes. OpenTelemetry provides portable APIs/SDKs and exporter conventions; use a backend appropriate to the environment.

## SLI, SLO, and error budget

- **SLI:** measured indicator of user-visible service behavior, such as successful requests / valid requests.
- **SLO:** target for the SLI over a window, such as 99.9% successful requests over 30 days.
- **SLA:** external contractual promise with consequences if missed.
- **Error budget:** allowed unreliability implied by an SLO.

If a 99.9% SLO is measured over 1,000,000 valid requests, the allowed failure count is:

$$
1{,}000{,}000 \times (1 - 0.999) = 1{,}000
$$

Define whether client errors, planned maintenance, retries, or health probes count. Ambiguous denominators produce misleading SLOs.

## Latency and alerting

Track percentiles (P50, P95, P99), not only averages. If most requests take 100 ms but a small fraction take 8 seconds, a mean can hide user pain.

Alert on actionable symptoms and user impact:

- elevated server error rate,
- sustained latency SLO burn,
- queue age or dead-letter growth,
- database saturation,
- model/tool timeouts or invalid outputs.

Avoid alerting on every transient exception. Provide an owner, runbook, severity, and a way to distinguish symptoms from causes.

## GenAI observability

For an LLM request, consider recording:

- model/provider and model version,
- prompt-template and retrieval-index versions,
- input/output token counts and configured limits,
- time to first token and total generation latency,
- tool name/status and MCP server,
- retrieved source IDs, not necessarily full private source text,
- safety/evaluation status and structured error category.

Do not log sensitive prompts or complete retrieved documents by default. Redact or hash values, limit retention, and restrict trace access. For hosted inference, estimate usage from actual provider pricing; do not assume all token types have equal prices.

## Debugging example

Users report that answers became slower after a release:

1. Filter traces to the new model/prompt version.
2. Compare P95 spans for retrieval, model first-token latency, and generation.
3. Compare prompt token counts and retrieved chunk count.
4. Identify whether the bottleneck is model, retrieval, network, or retries.
5. Check correctness metrics before optimizing by truncating context.
6. Roll back or change one variable and compare against a baseline.

## Practice

Instrument one API endpoint with a request ID, structured logs, latency/error metrics, and a trace containing database and external-service spans. Add a dashboard/runbook with:

- request rate, error rate, P50/P95/P99 latency,
- dependency latency and error rate,
- one user-facing SLO,
- redaction rules,
- steps to diagnose database and external API degradation.

Then add a GenAI trace with model version, prompt version, token usage, tool calls, and source references; verify that raw secrets and private document text are absent.

## Self-check

1. What question does a trace answer that a metric cannot?
2. Why should a latency SLO use percentiles or a distribution?
3. How do you define the denominator for a success-rate SLI?
4. What makes an alert actionable?
5. Which GenAI telemetry helps explain cost or quality regressions without storing full prompts?
