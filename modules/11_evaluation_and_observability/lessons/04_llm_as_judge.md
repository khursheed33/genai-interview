# Lesson 04 — LLM-as-Judge

## Why it matters

Many outputs (tone, helpfulness, faithfulness) are hard to score with exact match. An **LLM-as-judge** uses a model to apply a rubric, but it must be calibrated against human review.

## Prerequisites

- [Lesson 03 — Building Test Sets](03_building_test_sets.md)
- [Module 9: RAG Evaluation](../../09_rag_and_vector_search/lessons/06_rag_evaluation.md)

## Key terms

- **LLM-as-judge**: Using an LLM to score or compare outputs.
- **Rubric**: Explicit scoring criteria and levels.
- **Pairwise comparison**: Judging which of two answers is better.
- **Absolute scoring**: Assigning a score to a single answer.
- **Position bias**: Tendency to favor the first/second option in pairwise comparison.
- **Self-preference bias**: Tendency to prefer outputs from the same model family.
- **Calibration**: Aligning judge scores with human scores.
- **Groundedness/faithfulness**: Whether claims are supported by provided evidence.
- **Judge prompt**: Prompt containing rubric and output to evaluate.
- **Human review sample**: Subset manually checked to validate the judge.

## Intuition

A judge LLM is a scalable reviewer, not an oracle. Give it a clear rubric, check it against humans, and watch for biases.

## Formal explanation

Judge prompt structure:

```text
You are an evaluator. Score faithfulness from 0-2.
Criteria:
0 = claims unsupported
1 = partially supported
2 = all claims supported by context
Return JSON: {"score": int, "reason": string}
```

Calibration:
- Have humans score a sample.
- Compare judge vs human (agreement, confusion matrix).
- Revise rubric if disagreement is systematic.

Pairwise bias mitigation: present A/B and B/A, or randomize order.

## Worked example

Human score: 2 (fully faithful). Judge score: 2. Another case: judge scores 2 but human finds an unsupported number -> rubric should explicitly say "unsupported numbers => max 1".

## Code example

Run: `python modules/11_evaluation_and_observability/notebooks/04_judge_sim.py`

The script simulates rubric-based scoring and shows calibration agreement against human labels.

## Common mistakes and pitfalls

- **Vague rubric**: inconsistent scores.
- **No calibration**: judge bias goes unnoticed.
- **Allowing free-form answer**: hard to parse; use JSON schema.
- **Judging without evidence**: faithfulness impossible.
- **Trusting one judge run**: stochastic variance.

## Practice

1. 🟢 What is pairwise comparison?
2. 🟡 Why calibrate a judge with human scores?
3. 🔴 Write a 0-2 rubric for answer relevance.

## Recap

- LLM judges can scale evaluation with a clear rubric.
- Calibrate against humans and control biases.
- Prefer structured outputs and evidence-based criteria.

### Self-check questions

1. What is position bias?
2. What should a judge prompt include?
3. Why not trust a judge blindly?

## Further reading

- JudgeBench / LLM-as-judge studies: https://arxiv.org/abs/2310.05636
- MT-Bench paper: https://arxiv.org/abs/2306.05685
- Human evaluation guidance: https://arxiv.org/abs/2304.02654
