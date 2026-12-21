# Lesson 10 — Limitations, Hallucination & Evaluation

## Why it matters

LLMs are powerful pattern learners, not reliable truth engines. If you can explain *how* they fail—hallucinations, prompt sensitivity, context limits, and weak reasoning cases—you can design safer systems and evaluate them realistically. This lesson turns "the model is weird sometimes" into concrete failure modes and checks.

## Prerequisites

- [Lesson 7: Pretraining & Scaling](07_pretraining_and_scaling.md)
- [Lesson 8: Inference & Sampling](08_inference_and_sampling.md)
- [Module 3: Evaluation and Validation](../../03_classical_ml/lessons/09_evaluation_and_validation.md)

## Key terms

- **Hallucination**: A confident but incorrect or unsupported model output presented as if it were true.
- **Knowledge cutoff**: The point in time after which a model has no built-in training knowledge unless given external tools/data.
- **Prompt sensitivity**: When small prompt wording changes cause large output changes.
- **Context window**: The maximum token span the model can attend to in one interaction.
- **Reasoning limitation**: A failure to perform reliable multi-step logical, mathematical, or planning reasoning, especially under ambiguity or long chains.
- **Evaluation**: Measuring model/system quality against defined tasks and criteria.
- **Benchmark**: A standardized dataset/task set used for comparison (useful, but not the whole story).
- **Human evaluation**: Human reviewers judge outputs using a rubric.
- **Grounding**: Providing external trusted context (e.g., retrieved documents) to support factual answers.

## Intuition

A decoder-only LLM is trained to produce plausible next tokens. Plausible is not the same as true.

This is why an LLM can:
- invent a citation that looks real,
- answer confidently with outdated facts,
- solve a problem one way and fail when phrased differently,
- lose track of details in a long prompt.

Good evaluation treats the model like a probabilistic system under test, not an oracle.

## Formal explanation

### Why hallucinations happen (mechanism-level)

The model optimizes next-token likelihood:
$$
P(x_t \mid x_{<t})
$$
It does **not** optimize a built-in truth objective. If several continuations are linguistically plausible, the model may pick a false but fluent one.

Contributing factors:
- missing or weak evidence in training data
- no retrieval/grounding at inference time
- ambiguous prompts
- pressure to answer instead of abstain
- sampling randomness

### Prompt sensitivity

Small prompt changes alter token context $x_{<t}$, which changes the conditional distribution. That can flip the answer. This is why prompt/version control and evaluation suites matter.

### Evaluation basics (practical)

No single metric is enough. Use layers:

1. **Automatic checks** (fast): exact match, format checks, unit tests for code, regex/JSON validity.
2. **Model-assisted checks** (medium): rubric-based LLM judging (with caution).
3. **Human review** (gold for nuance): correctness, helpfulness, safety.
4. **Task-specific benchmarks**: track progress, but beware contamination and mismatch with your real use case.

For factual tasks, measure:
- correctness
- abstention/calibration ("I don't know" when appropriate)
- citation/grounding quality (if retrieval is used)

## Worked example

### Example 1: hallucination risk checklist (numeric scoring)

A simple rubric (0-2 each, higher = safer):

| Check | Score |
|---|---:|
| User asked for verifiable facts | 2 |
| External grounding provided (docs/tool) | 0 |
| Model allowed to say "I don't know" | 1 |
| Output requires citations | 0 |
| Human review before use | 1 |

Total = 4/10 (high risk). This does **not** prove hallucination happened; it flags a setup where hallucination is more likely.

### Example 2: prompt sensitivity mini-test

Prompt A: "List 3 papers about Transformer architecture."  
Prompt B: "List 3 peer-reviewed papers about Transformer architecture with year and venue. If unsure, say unsure."

Prompt B usually reduces fabricated details because it constrains format and permits abstention. The model may still be wrong, but the failure mode is easier to detect.

### Example 3: simple evaluation score

Suppose you test 20 factual questions:
- 12 correct
- 3 wrong but confident
- 5 abstained correctly

Metrics:
- accuracy = 12/20 = 0.60
- harmful/confident-wrong rate = 3/20 = 0.15
- abstention rate = 5/20 = 0.25

A system with slightly lower accuracy but much lower confident-wrong rate may be safer for production.

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/10_limitations_checklist.py`

```python
checks = {
    "grounding_provided": 0,
    "allowed_to_abstain": 1,
    "citations_required": 0,
    "human_review": 1,
}
risk_score = 10 - 2 * sum(checks.values())  # toy score
print("toy risk score:", risk_score)
```

The notebook computes a small checklist score and demonstrates a prompt-sensitivity comparison template (no model download).

## Common mistakes and pitfalls

- **Treating fluent text as evidence**: confidence is not correctness.
- **Using one benchmark as full validation**: real tasks differ from benchmark tasks.
- **Ignoring abstentions**: forcing answers increases hallucination risk.
- **No prompt/version tracking**: you cannot reproduce or debug behavior changes.
- **Evaluating only average accuracy**: confident wrong answers can be worse than abstentions.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 10.

- 🟢 Score a prompt/setup using the hallucination-risk checklist.
- 🟡 Rewrite a prompt to reduce hallucination risk.
- 🔴 Design a tiny evaluation rubric for a local Q&A assistant.

## Recap

- LLMs optimize plausible next-token generation, not guaranteed truth.
- Hallucinations, prompt sensitivity, and context limits are expected failure modes.
- Evaluation should combine automatic checks, human review, and task-specific metrics.
- Safer systems encourage grounding, abstention, and verification.

### Self-check questions

1. Why can an LLM hallucinate even when it sounds confident?
2. What is prompt sensitivity?
3. Why is confident wrong output often worse than "I don't know"?

## Further reading

- Ji et al. (2023), *Survey of Hallucination in Natural Language Generation*: https://arxiv.org/abs/2202.03629
- OpenAI Evals (evaluation framework): https://github.com/openai/evals
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
