# Lesson 04 — Supervised Fine-Tuning (SFT)

## Why it matters

**Supervised fine-tuning (SFT)** teaches a pretrained language model to produce desired responses by training on prompt-response examples. It is the core step behind many instruction-following models.

## Prerequisites

- [Lesson 02 — Dataset Preparation](02_dataset_preparation.md)
- [Lesson 03 — Full Fine-Tuning vs PEFT](03_full_finetuning_vs_peft.md)
- [Module 6: Inference and Sampling](../../06_transformers_and_llms/lessons/08_inference_and_sampling.md)

## Key terms

- **Supervised fine-tuning (SFT)**: Fine-tuning on labeled prompt-response pairs.
- **Instruction tuning**: SFT using instruction-style examples.
- **Causal language modeling**: Predicting the next token given previous tokens.
- **Cross-entropy loss**: Loss that penalizes low probability assigned to the correct next token.
- **Label masking**: Ignoring some token positions in loss computation (often prompt tokens).
- **Prompt tokens**: Input/context tokens the model should condition on.
- **Response tokens**: Target tokens the model should learn to generate.
- **Batching**: Processing multiple examples together.
- **Padding**: Adding fill tokens so sequences in a batch have equal length.
- **Attention mask**: Mask indicating which tokens are real vs padding.
- **Overfitting**: Training loss improves but validation performance worsens.

## Intuition

In SFT, the model reads a prompt and learns the assistant's answer. We usually don't grade it on repeating the prompt; we grade it on generating the response.

```text
<system><user>  -> condition on this
<assistant>     -> compute loss here
```

## Formal explanation

For a token sequence $x_{1:T}$, causal LM loss is:

$$
L = -\frac{1}{|M|}\sum_{t \in M} \log p_\theta(x_t \mid x_{<t})
$$

where $M$ is the set of masked-in target positions (response tokens).

### Masking

Set label to `-100` (PyTorch ignore index) for prompt/padding tokens:

```text
tokens: [You, :, hi, Assistant, :, hello, <pad>]
labels: [-100,-100,-100,-100,-100, hello, -100]
```

Only `hello` contributes to loss.

## Worked example

Toy example: prompt `Q:2+2 A:` target `4`.

If model gives probability 0.8 to token `4` at the answer position:
$$
L = -\log(0.8)=0.2231
$$
If probability is 0.1:
$$
L=-\log(0.1)=2.3026
$$

Lower loss means the model assigned higher probability to the correct answer token.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/04_sft_masking.py`

```python
import torch
import torch.nn.functional as F

logits = torch.tensor([[[0.1, 0.9], [2.0, 0.1]]])  # predicts token 1 then token 0
labels = torch.tensor([[-100, 0]])                   # mask first, train second
loss = F.cross_entropy(logits.view(-1,2), labels.view(-1), ignore_index=-100)
print(loss.item())
```

## Common mistakes and pitfalls

- **No masking**: model wastes capacity learning to copy prompts.
- **Wrong padding mask**: padding pollutes loss/attention.
- **Too many epochs**: overfitting on tiny datasets.
- **Learning rate too high**: unstable or catastrophic forgetting.
- **No validation split**: can't detect memorization.

## Practice

1. 🟢 Compute loss when correct-token probability is 0.5.
2. 🟡 Explain why prompt tokens are often masked in SFT.
3. 🔴 Design a mini-batch with two different-length examples and show labels/masks.

## Recap

- SFT trains on prompt-response pairs using next-token cross-entropy.
- Mask prompt/padding tokens so loss focuses on responses.
- Small, clean datasets require careful epochs and validation.

### Self-check questions

1. What does `ignore_index=-100` do?
2. What is the SFT objective?
3. Why can SFT overfit quickly?

## Further reading

- Hugging Face TRL SFT docs: https://huggingface.co/docs/trl/sft_trainer
- Ouyang et al., "Training language models to follow instructions..." (2022): https://arxiv.org/abs/2203.02155
- PyTorch CrossEntropyLoss: https://pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html
