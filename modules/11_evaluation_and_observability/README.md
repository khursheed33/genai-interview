# Module 11 — Evaluation & Observability

## Goals

- Explain why ad hoc "it looks good" checks fail and apply eval-driven development.
- Understand common benchmarks and their limitations.
- Build golden, edge-case, and adversarial test sets.
- Use LLM-as-judge patterns with rubrics and bias control.
- Add regression/version tracking and CI-style eval runs.
- Instrument a local LLM feature for token/cost/latency and trace debugging.

## Prerequisites

- [Module 3 — Classical ML](../03_classical_ml/README.md)
- [Module 7 — Working with LLMs Locally](../07_working_with_llms_locally/README.md)
- [Module 9 — RAG & Vector Search](../09_rag_and_vector_search/README.md)
- [Module 10 — Agents & Tool Use](../10_agents_and_tool_use/README.md)

## Estimated time

- 8–12 hours

## Lessons

| # | Lesson | File |
|---|---|---|
| 1 | Why Evaluation Matters | [lessons/01_why_evaluation_matters.md](lessons/01_why_evaluation_matters.md) |
| 2 | Benchmarks and Their Limits | [lessons/02_benchmarks_and_their_limits.md](lessons/02_benchmarks_and_their_limits.md) |
| 3 | Building Test Sets | [lessons/03_building_test_sets.md](lessons/03_building_test_sets.md) |
| 4 | LLM-as-Judge | [lessons/04_llm_as_judge.md](lessons/04_llm_as_judge.md) |
| 5 | Regression Testing & Versioning | [lessons/05_regression_testing_and_versioning.md](lessons/05_regression_testing_and_versioning.md) |
| 6 | Observability, Cost & Latency | [lessons/06_observability_cost_latency.md](lessons/06_observability_cost_latency.md) |

## Checkpoint

- Mini-project: create an evaluation suite for the Module 9 RAG app (golden questions, scoring rubric, automated run script). The script runs offline against the local simulated RAG answers.

## What you can build after this

- An evaluation harness for LLM features with regression tests and basic observability.

## Runtime note

- All notebooks run offline on CPU with tiny inline data. No external model/service is required.

## Files

- `lessons/`
- `notebooks/`
- `exercises/11_exercises.md`
- `solutions/11_solutions.md`
- `quiz.md`
