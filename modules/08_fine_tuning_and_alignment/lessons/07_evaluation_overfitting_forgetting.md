# Lesson 07 — Evaluation, Overfitting, and Forgetting

## Why it matters

A fine-tuned model can score better on your target task but become worse at general skills. Good evaluation checks improvement, **overfitting**, and **catastrophic forgetting** before deployment.

## Prerequisites

- [Lesson 04 — SFT](04_sft_supervised_finetuning.md)
- [Lesson 06 — LoRA with MLX-LM](06_lora_with_mlx_lm.md)
- [Module 3: Evaluation](../../03_classical_ml/lessons/09_evaluation_and_validation.md)

## Key terms

- **Evaluation set (eval set)**: A fixed dataset used to measure model quality.
- **Gold set**: A small, carefully curated high-trust evaluation set.
- **Regression test**: A test ensuring previously good behavior did not break.
- **Overfitting**: Good performance on training data but poor generalization to unseen data.
- **Catastrophic forgetting**: Losing previously learned capabilities after fine-tuning.
- **Baseline**: The original model's performance before adaptation.
- **Before/after evaluation**: Comparing metrics before and after fine-tuning.
- **Validation loss**: Loss on unseen validation data.
- **Task metric**: A metric aligned to the task (accuracy, exact match, rubric score).
- **Merge**: Combining adapter into base weights for inference/deployment.

## Intuition

Fine-tuning is like specialized coaching. The athlete may improve at one move but lose overall fitness. You need both a skill test and a general fitness test.

## Formal explanation

### Evaluation design

Use at least three sets:
- **Train**: learning.
- **Validation/gold**: tuning decisions.
- **Regression/general**: checks old capabilities.

A simple decision gate:

$$
\Delta_{task} = M_{after}^{task} - M_{before}^{task}
$$
$$
\Delta_{regression} = M_{after}^{general} - M_{before}^{general}
$$

Accept when $\Delta_{task}$ is meaningfully positive and $\Delta_{regression}$ is not unacceptably negative.

### Overfitting signals

- train loss down, validation loss up
- exact memorization of training prompts
- brittle outputs on paraphrases

### Forgetting mitigation

- smaller learning rate / fewer steps
- mix general examples with task examples
- LoRA instead of full fine-tune
- early stopping using validation/regression metrics

## Worked example

Before fine-tuning base model:
- Task accuracy: 62%
- General instruction score: 88%

After fine-tuning:
- Task accuracy: 84% ($\Delta_{task}=+22$)
- General instruction score: 74% ($\Delta_{regression}=-14$)

Interpretation: strong task gain but notable forgetting. Try lower LR, fewer iterations, or add general data.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/07_eval_and_forgetting.py`

```python
def delta(after, before):
    return round(after - before, 3)

before = {"task": 0.62, "general": 0.88}
after = {"task": 0.84, "general": 0.74}
print(delta(after["task"], before["task"]))
print(delta(after["general"], before["general"]))
```

## Common mistakes and pitfalls

- **Only measuring task metric**: misses regressions.
- **Tuning on test set**: leaks evaluation.
- **Tiny eval set**: noisy conclusions.
- **No qualitative review**: metrics miss bad formatting/hallucinations.
- **Deploying without rollback plan**: hard to recover.

## Practice

1. 🟢 Define overfitting and catastrophic forgetting.
2. 🟡 A model gains +10 task points and loses -2 general points. What would you do next?
3. 🔴 Design a 30-example eval suite: 20 task, 10 regression.

## Recap

- Evaluate before and after on task and general behavior.
- Overfitting and catastrophic forgetting are common fine-tuning risks.
- Use small, trusted gold sets and regression tests.
- Accept only when task gains outweigh regressions.

### Self-check questions

1. Why keep a regression set?
2. What is a gold set?
3. Name two ways to reduce forgetting.

## Further reading

- Goodfellow et al., "An Empirical Investigation of Catastrophic Forgetting" (2013): https://arxiv.org/abs/1312.6211
- OpenAI evals guidance (conceptual): https://platform.openai.com/docs/guides/evaluation
- Hugging Face evaluation guide: https://huggingface.co/docs/evaluate/index
