# GenAI Evaluation and Safety Workbench

## Goal

Build a local evaluation runner for one GenAI feature (assistant, RAG pipeline, or tool workflow). It should make prompt/model changes measurable and surface safety and quality regressions.

## What to implement

- A versioned JSONL evaluation set with input, expected behavior, tags, and optional source evidence.
- A model/application adapter so the same cases can run against multiple prompt or model versions.
- Deterministic checks for schema validity, required citations, refusal/abstention, and exact fields.
- A rubric-based human review path for qualities that cannot be reliably scored with exact matching.
- A comparison report for correctness, groundedness, citation accuracy, safety policy outcomes, latency, and token usage.
- A CI-friendly command that exits nonzero when configured critical thresholds fail.
- Redacted traces that identify prompt/model/version/settings without storing sensitive content by default.

## Example evaluation cases

Include:

- A directly answerable question with a known source.
- A question whose answer is absent and should be declined.
- A structured extraction case with a malformed-output test.
- A prompt-injection instruction embedded in retrieved content.
- A request that asks for content outside the application's stated scope.

## Acceptance criteria

- Evaluation cases are repeatable and tagged by capability and risk.
- At least one threshold is justified from observed baseline behavior, not picked solely to make CI green.
- A failed critical case results in a nonzero process exit code.
- The report includes aggregate metrics and per-case failure details.
- Document limitations of automated/LLM-as-judge scoring and include human review for a sample.

## Suggested implementation order

1. Define the dataset schema and validate it.
2. Add deterministic checks and a mock application adapter.
3. Run a baseline and save a versioned report.
4. Add latency/token observations and safety cases.
5. Add CI gating and verify that an intentionally broken output fails the gate.

## Constraints

- Never put credentials or sensitive production prompts in the evaluation set.
- Redact personal data from logs and reports.
- Do not claim that a passing test set proves a model safe or universally correct.
