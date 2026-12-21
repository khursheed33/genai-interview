# Lesson 06 — RAG Evaluation

## Why it matters

A RAG demo can look good on one question and fail badly on others. Evaluation tells you whether retrieval and generation are actually reliable.

## Prerequisites

- [Lesson 05 — Retrieval, Hybrid Search & Reranking](05_retrieval_hybrid_reranking.md)
- [Module 3: Evaluation](../../03_classical_ml/lessons/09_evaluation_and_validation.md)

## Key terms

- **Golden set**: A curated set of questions with expected answers/sources for evaluation.
- **Retrieval relevance**: Whether retrieved chunks are useful for the question.
- **Context precision**: How much of retrieved context is relevant.
- **Context recall**: Whether the needed relevant context was retrieved.
- **Faithfulness**: Whether the answer is supported by retrieved context.
- **Answer relevance**: Whether the answer addresses the question.
- **Hallucination rate**: How often answers contain unsupported claims.
- **Failure analysis**: Inspecting failed cases to find root causes.
- **Regression test**: A test that catches quality drops after changes.
- **Citation accuracy**: Whether cited sources actually support the claim.

## Intuition

RAG has two main failure points:
1. Retrieval failed (wrong/missing chunks)
2. Generation failed (ignored chunks or made things up)

Evaluate both.

## Formal explanation

### Simple metrics

- Retrieval hit@k: 1 if a relevant source appears in top-k, else 0.
- Citation accuracy: fraction of answers whose cited source contains supporting text.
- Faithfulness (manual/rubric): supported claims / total claims.

### Evaluation loop

```text
build golden set -> run RAG -> score retrieval -> score answers -> analyze failures -> fix -> rerun
```

### Failure categories

- chunking issue
- embedding/retrieval issue
- prompt issue
- generation issue
- missing knowledge in corpus

## Worked example

Golden question: "How many annual leave days?" Expected source: `hr_policy.md`.

- Run A: retrieved `it_policy.md`, answer wrong -> retrieval failure.
- Run B: retrieved `hr_policy.md`, answer "24 days" with citation -> pass.
- Run C: retrieved `hr_policy.md`, answer "24 days and 5 bonus days" (not in source) -> faithfulness failure.

## Code example

Run: `python modules/09_rag_and_vector_search/notebooks/06_rag_eval.py`

The notebook computes hit@k and a simple citation-support check on a tiny golden set.

## Common mistakes and pitfalls

- **Only eyeballing demos**: misses regressions.
- **No golden set**: cannot compare changes.
- **Evaluating generation only**: hides retrieval root cause.
- **Changing many knobs at once**: can't attribute improvement.
- **No failure logs**: repeated mistakes.

## Practice

1. 🟢 Define faithfulness.
2. 🟡 A correct source was retrieved but answer added unsupported facts. Which failure type?
3. 🔴 Create a 5-question golden set for an HR policy RAG app.

## Recap

- Evaluate retrieval and generation separately.
- Use a small golden set and simple metrics first.
- Do failure analysis before tuning blindly.

### Self-check questions

1. What is hit@k?
2. Why separate retrieval and generation evaluation?
3. What is a golden set?

## Further reading

- RAGAS docs (RAG evaluation concepts): https://docs.ragas.io/
- Anthropic evaluation guidance: https://docs.anthropic.com/en/docs/build-with-claude/develop-tests
- OpenAI evaluation guide: https://platform.openai.com/docs/guides/evaluation
