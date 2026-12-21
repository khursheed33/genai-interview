# Lesson 03 — Full Fine-Tuning vs PEFT

## Why it matters

Full fine-tuning updates every model parameter, which can be expensive. **Parameter-Efficient Fine-Tuning (PEFT)** methods like **LoRA** adapt large models by training a small number of extra parameters, making local fine-tuning practical on a 24 GB Mac.

## Prerequisites

- [Lesson 02 — Dataset Preparation](02_dataset_preparation.md)
- [Module 4: Training Deep Networks](../../04_deep_learning_fundamentals/lessons/06_training_deep_networks.md)

## Key terms

- **Full fine-tuning**: Updating all model parameters during training.
- **Parameter-Efficient Fine-Tuning (PEFT)**: Methods that adapt a model by training only a small subset/additional parameters.
- **Adapter**: Small trainable module inserted into a pretrained model.
- **LoRA (Low-Rank Adaptation)**: A PEFT method that adds trainable low-rank matrices to selected weight matrices while freezing original weights.
- **Rank (`r`)**: The inner dimension of LoRA matrices; controls capacity and parameter count.
- **Alpha (`α`)**: A LoRA scaling factor used in the update.
- **QLoRA**: LoRA applied to a quantized base model to reduce memory use.
- **Frozen weights**: Parameters kept unchanged during training.
- **Trainable parameters**: Parameters updated by the optimizer.
- **Merge**: Combining adapter weights into base weights for deployment.

## Intuition

Full fine-tuning rewrites the whole textbook. LoRA clips small sticky notes onto selected pages: much cheaper, and often enough.

```text
Full FT:   [W1][W2][W3]... all updated
LoRA:      [W1 frozen] + (A1 x B1), [W2 frozen] + (A2 x B2) ...
```

## Formal explanation

For a frozen weight matrix $W \in \mathbb{R}^{d_{out} \times d_{in}}$, LoRA learns:

$$
\Delta W = B A, \quad A \in \mathbb{R}^{r \times d_{in}},\; B \in \mathbb{R}^{d_{out} \times r}
$$

The adapted output is:

$$
y = Wx + \frac{\alpha}{r} BAx
$$

### Parameter count

- Full matrix: $d_{out} \times d_{in}$
- LoRA: $r(d_{in} + d_{out})$
- Savings when $r \ll \min(d_{in}, d_{out})$

### QLoRA

QLoRA keeps base weights quantized (e.g., 4-bit) and trains LoRA adapters in higher precision. This reduces memory enough for local experiments.

## Worked example

Suppose one projection matrix has $d_{in}=4096$, $d_{out}=4096$, rank $r=8$.

- Full matrix params: $4096 * 4096 = 16,777,216$
- LoRA params: $8*(4096+4096) = 65,536$
- Ratio: $65,536 / 16,777,216 = 0.0039 = 0.39\%$

So LoRA trains ~0.39% of that matrix's parameters.

If 32 such matrices are adapted: $32 * 65,536 = 2,097,152$ trainable params, still tiny compared to billions.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/03_lora_math.py`

```python
import numpy as np

d_in, d_out, r, alpha = 8, 8, 2, 4
W = np.random.default_rng(0).normal(0, 0.1, size=(d_out, d_in))
A = np.zeros((r, d_in))
B = np.zeros((d_out, r))
x = np.ones(d_in)

base = W @ x
lora = (alpha / r) * (B @ (A @ x))
print(base + lora)  # initially same as base because B starts at zero
```

## Common mistakes and pitfalls

- **Using rank too high**: loses efficiency benefit.
- **Using rank too low**: underfits complex tasks.
- **Forgetting which modules are adapted**: unclear behavior/performance.
- **Training on bad data**: PEFT won't fix bad labels.
- **Assuming QLoRA is identical to full precision training**: quantization introduces tradeoffs.

## Practice

1. 🟢 Compute LoRA params for $d_{in}=1024, d_{out}=1024, r=4$.
2. 🟡 Compare full vs LoRA param counts for 24 layers with 2 adapted 4096x4096 matrices each.
3. 🔴 Explain when full fine-tuning is still justified over LoRA.

## Recap

- Full fine-tuning updates all weights; PEFT updates a small subset/additions.
- LoRA adds low-rank matrices $BA$ scaled by $\alpha/r$.
- QLoRA combines quantized base weights with LoRA adapters.
- LoRA often makes local adaptation feasible.

### Self-check questions

1. What does rank control?
2. Why initialize LoRA so the initial delta is zero?
3. What is QLoRA?

## Further reading

- Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models" (2021): https://arxiv.org/abs/2106.09685
- Dettmers et al., "QLoRA" (2023): https://arxiv.org/abs/2305.14314
- Hugging Face PEFT LoRA docs: https://huggingface.co/docs/peft/conceptual_guides/lora
