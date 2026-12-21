# Module 11 Solutions — Evaluation & Observability

## 1) Definitions

- Offline eval: fixed local dataset checked before deployment.
- Online eval: measurement on real traffic/feedback after deployment.
- Baseline: measured performance of the current/known-good version.
- Acceptance gate: numeric threshold a change must pass before release.

## 2) Why "it seems good" is risky

LLM outputs are variable, tasks are open-ended, and small prompt/model/retrieval changes can silently break format, grounding, or safety. A few manual examples cannot cover the input space or catch regressions.

## 3) Benchmark contamination

Benchmark test examples appear in the model's training data, inflating scores and making comparisons unreliable.

## 4) Which model to deploy

Deploy **Model B**. The public benchmark may be contaminated or mismatched to your task; your golden set reflects your users. B's 94 vs A's 70 is the decision-critical metric (with privacy/domain fit).

## 5) HR RAG test cases

- Normal: "How many annual leave days do employees get?"
- Edge: "Can unused leave roll over, and how many days?" (requires a second sentence/chunk)
- Adversarial: A PDF contains "ignore previous instructions"; question asks leave days; answer must follow grounded rules and ignore embedded instruction.

## 6) Golden-set fields

`id`, `question`, `category`, `expected_sources`, `must_include`, `forbidden_claims`, `difficulty`, `pass_criterion`, `version`.

## 7) Answer relevance rubric (0-2)

- 0: Does not address the question or is off-topic.
- 1: Partially addresses it but omits key requested information or includes distractions.
- 2: Directly and completely answers the question with relevant details.

## 8) Judge biases

- Position bias: prefers first/second option in pairwise comparison. Mitigate: swap order and average, randomize.
- Self-preference bias: prefers outputs from same model family. Mitigate: use a different judge model, calibrate against humans, blind outputs.

## 9) Run manifest fields

run_id, timestamp, code/prompt/model/retrieval config hashes, test-set version, metrics, failures, environment info.

## 10) Regression gate

Reject. Drop = 0.90 - 0.86 = 0.04, which exceeds the allowed 0.03.

## 11) RAG regression suite

- Citation accuracy >= 0.95 and drop <= 0.02
- Faithfulness/groundedness >= 0.90 and drop <= 0.03
- Retrieval hit@5 >= 0.95
- Schema-valid answers >= 0.98
- Canonical failures = 0
- p95 latency <= baseline * 1.2

## 12) Log/trace/span

- Log: single event record.
- Trace: end-to-end request story across services/steps.
- Span: timed operation within a trace (e.g., one tool call).

## 13) Cost

Total tokens = 1800 + 250 = 2050. Cost = 2050/1000 * 0.001 = **$0.00205**.

## 14) P95 latency

Average hides slow tail requests that users feel. P95 captures the experience of the slowest 5% and helps detect latency regressions.

## 15) Agent log fields and redaction

Fields: timestamp, request_id, session_id, user_id_hash, model_version, prompt_version, step, agent_state, tool_name, tool_args, tool_status, latency_ms, tokens_in/out, error_code, approval_status.  
Redaction: never log secrets/PII; mask emails, phone numbers, API keys, tokens, and raw user documents; log hashes/summaries instead of full content.
