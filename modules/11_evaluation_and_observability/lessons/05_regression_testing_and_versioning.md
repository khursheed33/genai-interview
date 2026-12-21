# Lesson 05 — Regression Testing & Versioning

## Why it matters

LLM systems change constantly: prompts, models, retrieval settings, and code. Versioning and automated regression tests tell you exactly what changed and whether it broke behavior.

## Prerequisites

- [Lesson 03 — Building Test Sets](03_building_test_sets.md)
- [Lesson 04 — LLM-as-Judge](04_llm_as_judge.md)

## Key terms

- **Regression test**: Test that catches a quality drop after a change.
- **Versioning**: Tracking versions of prompts, models, code, and data.
- **Snapshot**: Frozen copy of inputs/config used for a run.
- **Seed**: A number used to make randomness reproducible.
- **Run manifest**: Metadata describing an eval run.
- **CI (Continuous Integration)**: Automated checks on code changes.
- **Diff review**: Comparing outputs between versions.
- **Canonical example**: Stable example that must always pass.
- **Baseline artifact**: Saved outputs/metrics of previous version.
- **Rollback**: Returning to a previous known-good version.

## Intuition

Treat prompts and retrieval configs like code: review changes, run tests, and keep release tags.

## Formal explanation

Version these separately:
- prompt template
- model name/version
- generation parameters (temperature, top_p)
- retrieval config (top-k, chunking)
- test set version
- code commit

Run manifest example fields:
- run_id
- timestamp
- config hashes
- model
- metrics
- failures

### Regression gate

Compare candidate metrics to baseline:

$$
\Delta = metric_{candidate} - metric_{baseline}
$$

Accept if $\Delta \ge -t$ for critical metrics and no canonical failures.

## Worked example

Baseline: schema validity 98%, groundedness 0.91. Candidate prompt: schema 99%, groundedness 0.84. Gate: groundedness drop <= 0.03 -> reject candidate.

## Code example

Run: `python modules/11_evaluation_and_observability/notebooks/05_regression.py`

The script creates run manifests, a baseline, compares a candidate, and prints accept/reject.

## Common mistakes and pitfalls

- **Changing multiple things at once**: can't attribute regressions.
- **No seeds**: flaky comparisons.
- **No baseline artifact**: can't diff outputs.
- **Only aggregate metrics**: misses single critical failures.
- **No rollback plan**: bad releases linger.

## Practice

1. 🟢 What belongs in a run manifest?
2. 🟡 Why version the test set separately?
3. 🔴 Design a regression gate for a RAG app with 3 metrics.

## Recap

- Version every component that can change behavior.
- Automate regression tests and compare to a baseline.
- Keep manifests and rollback plans.

### Self-check questions

1. What is a snapshot?
2. Why use seeds?
3. What is a rollback?

## Further reading

- DVC for data versioning: https://dvc.org/doc
- MLflow tracking: https://mlflow.org/docs/latest/tracking.html
- Git LFS: https://git-lfs.com/
