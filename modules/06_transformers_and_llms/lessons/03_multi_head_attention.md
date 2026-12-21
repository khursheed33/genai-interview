# Lesson 03 — Multi-Head Attention

## Why it matters

A single attention head can learn one pattern of token relationships, but language has many simultaneous patterns: syntax, coreference, nearby-word context, punctuation cues, and more. Multi-head attention lets the model run several attention "views" in parallel, then combine them.

## Prerequisites

- [Lesson 2: Self-Attention](02_self_attention.md)
- [Module 2: Linear Algebra Vectors & Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Attention head**: One independent self-attention computation with its own Q/K/V projections.
- **Multi-head attention (MHA)**: A layer that runs multiple attention heads in parallel and combines their outputs.
- **Head dimension ($d_k$, $d_v$)**: The per-head vector size used for queries/keys/values.
- **Concatenation**: Joining per-head outputs side-by-side into one larger vector.
- **Output projection ($W_O$)**: A learned linear layer that mixes concatenated head outputs back to $d_{model}$.
- **Projection matrix**: A learned matrix that maps vectors from one space/dimension to another.
- **Representation subspace**: A learned feature subspace; different heads can specialize in different subspaces.

## Intuition

Imagine reviewing a sentence with several highlighters:
- one highlights subject-verb links,
- one highlights pronoun references,
- one highlights nearby punctuation/phrase boundaries,
- one highlights entity names.

Each head is a different highlighter. After all heads mark the sentence, we merge their notes (concatenate) and summarize them into one coherent vector (output projection).

## Formal explanation

For input $X \in \mathbb{R}^{T\times d_{model}}$ and $h$ heads:

Each head $i$ has its own projections:
$$
Q_i = XW_Q^{(i)},\quad K_i = XW_K^{(i)},\quad V_i = XW_V^{(i)}
$$

Head output:
$$
head_i = \mathrm{Attention}(Q_i, K_i, V_i) \in \mathbb{R}^{T\times d_v}
$$

Concatenate heads:
$$
H = \mathrm{Concat}(head_1, ..., head_h) \in \mathbb{R}^{T\times (h\cdot d_v)}
$$

Project back to model dimension:
$$
\mathrm{MHA}(X) = H W_O \in \mathbb{R}^{T\times d_{model}}
$$

A common choice is $d_k = d_v = d_{model}/h$ so concatenated size is $h * d_v = d_{model}$.

### What heads learn (practical view)

Heads are not manually assigned roles. During training, different heads often specialize in different patterns, but specialization is not guaranteed and can be messy. Interpretability research shows some heads correlate with linguistic patterns, while others are harder to name.

## Worked example

Use a tiny setup:
- $d_{model}=4$
- $h=2$ heads
- $d_v = 2$ per head
- 1 token (to keep the numbers small)

Suppose the two head outputs for the same token are:
$$
head_1 = [1, 2], \quad head_2 = [3, 4]
$$

### Step 1: concatenate

$$
H = \mathrm{Concat}(head_1, head_2) = [1,2,3,4] \quad (\text{shape } 4)
$$

### Step 2: output projection

Let
$$
W_O = \begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0\\
0&0&0&1
\end{bmatrix}
$$
(identity matrix for simplicity)

Then
$$
\mathrm{MHA\ output} = H W_O = [1,2,3,4]
$$

Now use a mixing projection to show why $W_O$ matters:
$$
W_O' = \begin{bmatrix}
1&0&1&0\\
0&1&0&1\\
1&0&0&1\\
0&1&1&0
\end{bmatrix}
$$

Compute $y = H W_O'$:
- $y_1 = 1*1 + 2*0 + 3*1 + 4*0 = 4$
- $y_2 = 1*0 + 2*1 + 3*0 + 4*1 = 6$
- $y_3 = 1*1 + 2*0 + 3*0 + 4*1 = 5$
- $y_4 = 1*0 + 2*1 + 3*1 + 4*0 = 5$

So output is $[4,6,5,5]$. The projection mixed information from both heads into each output dimension.

### Parameter count intuition

For one MHA layer (ignoring biases for simplicity):
- Q, K, V projections: $3 \times d_{model} \times d_{model}$
- Output projection: $d_{model} \times d_{model}$
- Total: $4 d_{model}^2$

Example: $d_{model}=64 \Rightarrow 4 * 4096 = 16,384$ parameters (just for attention projections).

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/02_multi_head_attention.py`

```python
import torch
import torch.nn as nn

torch.manual_seed(0)
x = torch.randn(1, 3, 8)  # (batch, tokens, d_model)
mha = nn.MultiheadAttention(embed_dim=8, num_heads=2, batch_first=True)
out, attn = mha(x, x, x, need_weights=True, average_attn_weights=False)
print(out.shape)   # (1, 3, 8)
print(attn.shape)  # (1, 2, 3, 3) = (batch, heads, query_tokens, key_tokens)
```

## Common mistakes and pitfalls

- **Assuming more heads always means better**: too many tiny heads can hurt; it's a design tradeoff.
- **Forgetting the output projection**: concatenation alone does not fully mix head information.
- **Dimension mismatch**: $d_{model}$ must be divisible by number of heads in standard implementations.
- **Over-interpreting head roles**: some heads are interpretable, many are not cleanly named.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 3.

- 🟢 Compute concatenated size given $h$ and $d_v$.
- 🟡 Compute MHA projection parameter count for a given $d_{model}$.
- 🔴 Explain why multiple heads can be more expressive than one larger single head.

## Recap

- Multi-head attention runs several self-attention heads in parallel.
- Each head can focus on different patterns/subspaces.
- Head outputs are concatenated and mixed by an output projection.
- Standard MHA projection parameter count is $4d_{model}^2$ (without biases).

### Self-check questions

1. Why is $d_{model}$ usually divisible by the number of heads?
2. What does $W_O$ do?
3. What is one benefit and one limitation of multi-head attention?

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- PyTorch `nn.MultiheadAttention` docs: https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html
- The Annotated Transformer (Harvard NLP): https://nlp.seas.harvard.edu/annotated-transformer/
