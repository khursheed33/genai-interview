# Lesson 01 — Why Evaluation Matters

## Why it matters

LLM systems can change behavior with a prompt tweak, model update, or retrieval change. Without systematic evaluation, quality silently drops and you only hear about it from users.

## Prerequisites

- [Module 3: Model Evaluation](../../03_classical_ml/lessons/09_evaluation_and_validation.md)
- [Module 9: RAG Evaluation](../../09_rag_and_vector_search/lessons/06_rag_evaluation.md)

## Key terms

- **Eval-driven development**: Building tests first and using them to guide changes.
- **Offline eval**: Evaluation on a fixed local dataset before deployment.
- **Online eval**: Evaluation on real production traffic/feedback.
- **Golden set**: Curated examples with expected or reference outputs.
- **Regression**: A quality drop after a change.
- **Metric**: A number that measures some aspect of quality.
- **Rubric**: Scoring rules for judging outputs.
- **Baseline**: Previous version's measured performance.
- **Acceptance gate**: Numeric threshold a change must pass before release.
- **Flaky test**: A test that sometimes passes and sometimes fails for the same system.

## Intuition

"Try it and see" is fine for a demo, not for a product. Evaluation is your unit test suite for behavior that is probabilistic.

## Formal explanation

Evaluation loop:

```text
write tests -> run baseline -> make change -> run tests -> compare -> accept/reject
```

Why LLM eval is harder:
- outputs are open-ended text
- many correct answers exist
- models are stochastic
- small prompt changes cause large behavior changes

Use both:
- deterministic checks (format, exact fields, citations)
- rubric/model-based checks (helpfulness, faithfulness)

## Worked example

Support bot baseline schema validity: 96%. Prompt rewrite improves tone but schema validity drops to 89%. Without eval, you ship worse routing. With an acceptance gate of >=95%, the change is blocked.

## Code example

Run: `python modules/11_evaluation_and_observability/notebooks/01_eval_loop.py`

The script compares a baseline and candidate using a simple acceptance gate.

## Common mistakes and pitfalls

- **Only testing happy path**: misses failures.
- **No baseline**: can't tell improvement from regression.
- **Too few examples**: noisy metrics.
- **No gates**: tests become optional.
- **Optimizing one metric**: harms others.

## Practice

1. 🟢 Define offline and online eval.
2. 🟡 Why can LLM tests be flaky?
3. 🔴 Design an acceptance gate for a RAG answer quality change.

## Recap

- Evaluation catches regressions before users do.
- Combine deterministic and rubric-based checks.
- Use baselines and numeric gates.

### Self-check questions

1. What is eval-driven development?
2. What is a baseline?
3. Why are acceptance gates useful?

## Further reading

- OpenAI evaluation guide: https://platform.openai.com/docs/guides/evaluation
- LangSmith evaluation concepts: https://docs.langchain.com/oss/python/langsmith/evaluation
- Google ML test score paper: https://research.google/pubs/pub46555/
