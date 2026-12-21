# Lesson 05 — Building Blocks

## Why it matters

Attention is the headline feature of Transformers, but it does not work alone. Residual connections, normalization, and feed-forward networks make deep Transformer stacks trainable and expressive. Understanding these blocks lets you read real GPT-style model code without treating it as magic.

## Prerequisites

- [Lesson 2: Self-Attention](02_self_attention.md)
- [Lesson 3: Multi-Head Attention](03_multi_head_attention.md)
- [Module 4: Training Deep Networks](../../04_deep_learning_fundamentals/lessons/06_training_deep_networks.md)

## Key terms

- **Residual connection**: A skip connection that adds a layer's input to its output (`x + f(x)`) to help gradient flow.
- **Layer Normalization (LayerNorm)**: Normalization that standardizes values across features of a single token vector.
- **Feed-forward network (FFN)**: A small per-token MLP applied independently to each position in a Transformer block.
- **MLP (multilayer perceptron)**: A neural network made of linear layers and nonlinear activations.
- **GELU (Gaussian Error Linear Unit)**: A smooth activation function commonly used in Transformer FFNs.
- **Pre-norm**: A block design where normalization is applied before attention/FFN sublayers.
- **Post-norm**: A block design where normalization is applied after the residual addition.
- **Decoder block**: A Transformer block used for autoregressive models; it includes masked self-attention and an FFN.

## Intuition

Think of a Transformer block as a team of two specialists per token:
1. **Attention**: "look around at other tokens and gather context."
2. **FFN**: "process that gathered context locally and transform features."

Residual connections are like keeping the original draft while adding edits. If an edit is unhelpful, the model can still pass information forward. LayerNorm keeps feature scales under control so training is more stable.

## Formal explanation

A common decoder-only (GPT-style) **pre-norm** block is:

$$
\begin{aligned}
 a_1 &= x + \mathrm{MHA}(\mathrm{LN}(x)) \\
 y   &= a_1 + \mathrm{FFN}(\mathrm{LN}(a_1))
\end{aligned}
$$

Where:
- $x$ is the input token representation
- `MHA` is masked multi-head self-attention
- `FFN` is usually a 2-layer MLP applied to each token independently

### Feed-forward network

A standard FFN:
$$
\mathrm{FFN}(z) = W_2\,\phi(W_1 z + b_1) + b_2
$$

- $W_1$ expands dimension ($d_{model} \to d_{ff}$)
- $\phi$ is an activation (ReLU or GELU; many GPT-style models use GELU)
- $W_2$ projects back ($d_{ff} \to d_{model}$)

A common size is $d_{ff}=4 \times d_{model}$.

### LayerNorm (per token)

For a vector $x \in \mathbb{R}^{d}$:

$$
\mu = \frac{1}{d}\sum_{i=1}^{d} x_i,\qquad
\sigma^2 = \frac{1}{d}\sum_{i=1}^{d}(x_i-\mu)^2
$$
$$
\hat{x}_i = \frac{x_i-\mu}{\sqrt{\sigma^2 + \epsilon}},\qquad
\mathrm{LN}(x)_i = \gamma_i \hat{x}_i + \beta_i
$$

$\gamma$ and $\beta$ are learned scale/shift parameters.

### Encoder block vs decoder block (high level)

- **Encoder block**: self-attention (usually not causal) + FFN.
- **Decoder-only block**: causal self-attention + FFN.
- **Encoder-decoder decoder block**: causal self-attention + cross-attention to encoder outputs + FFN (more complex; not needed for mini-GPT).

## Worked example

### A) LayerNorm on one token vector

Let $x=[2, 0, 4]$, $\epsilon$ ignored for simplicity.

- Mean: $\mu = (2+0+4)/3 = 2$
- Variance: $\sigma^2 = ((0)^2 + (-2)^2 + (2)^2)/3 = (0+4+4)/3 = 8/3 = 2.6667$
- Std: $\sigma = 1.63299$

Normalized:
$$
\hat{x} = [(2-2)/1.633, (0-2)/1.633, (4-2)/1.633] = [0, -1.2247, 1.2247]
$$

If $\gamma=[1,1,1], \beta=[0,0,0]$, output is the same as $\hat{x}$.

### B) Residual connection

Suppose input $x=[1.0, -1.0]$ and a sublayer produces $f(x)=[0.2, 0.5]$.

Residual output:
$$
x + f(x) = [1.2, -0.5]
$$

This preserves the original signal while adding the learned update.

### C) FFN size example

If $d_{model}=64$ and $d_{ff}=256$:
- $W_1$ has $64\times256$ weights (plus bias 256)
- $W_2$ has $256\times64$ weights (plus bias 64)
- Total (including biases): $64*256 + 256 + 256*64 + 64 = 16384 + 256 + 16384 + 64 = 33,088$ parameters

This is often larger than the attention projection parameter count for the same block.

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/04_building_blocks.py`

```python
import torch
import torch.nn as nn

torch.manual_seed(0)
d_model = 8
ln = nn.LayerNorm(d_model)
ffn = nn.Sequential(
    nn.Linear(d_model, 4 * d_model),
    nn.GELU(),
    nn.Linear(4 * d_model, d_model),
)

x = torch.randn(2, 5, d_model)  # (batch, tokens, d_model)
# pre-norm + residual around FFN
y = x + ffn(ln(x))
print(y.shape)  # (2, 5, 8)
```

## Common mistakes and pitfalls

- **Skipping residuals**: deep stacks become much harder to train.
- **Using the wrong normalization axis conceptually**: LayerNorm normalizes across features of a token vector (not across the batch like BatchNorm).
- **Forgetting the FFN is per-token**: same MLP weights are applied to each position independently.
- **Confusing encoder and decoder blocks**: decoder-only GPT blocks need causal masking in self-attention.
- **Ignoring parameter counts**: FFNs are often a major share of Transformer parameters.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 5.

- 🟢 Compute LayerNorm mean/variance for a small vector.
- 🟡 Compute FFN parameter count for a given $d_{model}$.
- 🔴 Explain pre-norm vs post-norm in one paragraph.

## Recap

- Transformer blocks combine attention, FFN, residuals, and normalization.
- Residual connections preserve information and improve optimization.
- LayerNorm stabilizes per-token feature scales.
- FFNs apply a per-token nonlinear transformation and often contain many parameters.

### Self-check questions

1. What does a residual connection add to a block?
2. Why is LayerNorm useful in Transformers?
3. What is the main difference between an encoder block and a decoder-only block?

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- Ba, Kiros, Hinton (2016), *Layer Normalization*: https://arxiv.org/abs/1607.06450
- PyTorch `LayerNorm` docs: https://pytorch.org/docs/stable/generated/torch.nn.LayerNorm.html
