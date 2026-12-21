# Lesson 02 — Self-Attention

## Why it matters

Self-attention is the core mechanism that lets a Transformer decide which tokens in the same sequence should influence each other. If you understand scaled dot-product self-attention and masking, the rest of the Transformer stack becomes a set of structured engineering choices around this core.

## Prerequisites

- [Lesson 1: Transformer Architecture](01_transformer_architecture.md)
- [Module 5: Attention Mechanism](../../05_nlp_foundations/lessons/06_attention_mechanism.md)
- [Module 2: Linear Algebra Vectors & Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Self-attention**: Attention where queries, keys, and values are all derived from the same sequence.
- **Query (Q)**: A vector representing what the current token is looking for.
- **Key (K)**: A vector representing what a token offers for matching.
- **Value (V)**: A vector representing the information a token contributes if selected.
- **Attention score**: The unnormalized relevance between a query and a key (often a dot product).
- **Scaled dot-product attention**: Dot-product attention divided by $\sqrt{d_k}$ to keep scores better scaled.
- **Attention weights**: Softmax-normalized scores that are non-negative and sum to 1 for each query.
- **Causal mask**: A mask that blocks attention to future positions in autoregressive (left-to-right) models.
- **Autoregressive model**: A model that predicts the next token using only previous tokens.
- **Attention matrix**: The matrix of weights showing how much each token attends to every other allowed token.

## Intuition

In a sentence, the meaning of a token depends on other tokens. In "the cat sat because it was tired", the token "it" should attend strongly to "cat".

Self-attention gives each token three roles:
- **Query**: "What am I looking for?"
- **Key**: "What do I contain?"
- **Value**: "What information should I pass along?"

Every token compares its query to every other token's key, gets weights, then mixes the values according to those weights. In decoder-only LLMs, a causal mask prevents cheating by looking ahead.

## Formal explanation

Given input matrix $X \in \mathbb{R}^{T \times d_{model}}$ (T tokens), we learn projection matrices $W_Q, W_K, W_V$:

$$
Q = XW_Q,\quad K = XW_K,\quad V = XW_V
$$

For one attention head with key dimension $d_k$:

$$
\mathrm{Attention}(Q,K,V) = \mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}} + M\right)V
$$

- $QK^T$ gives pairwise scores ($T \times T$).
- Dividing by $\sqrt{d_k}$ prevents very large dot products when dimensions grow.
- $M$ is an optional mask. For causal masking, blocked future positions get $-\infty$ (so softmax becomes 0).
- Softmax is applied row-wise (each query token's weights sum to 1).

### Why scaling matters

If vector components have roughly unit scale, dot products grow with dimension $d_k$. Large scores push softmax into very peaky/saturated regions, which can make gradients less useful. Scaling by $\sqrt{d_k}$ is a simple stabilizer.

## Worked example

We use a tiny 3-token sequence with $d_k=2$ (already projected to Q/K/V for simplicity).

Tokens: `I`, `love`, `cats`

Let
$$
Q = \begin{bmatrix}
1&0\\
0&1\\
1&1
\end{bmatrix},\quad
K = \begin{bmatrix}
1&0\\
0&1\\
1&1
\end{bmatrix},\quad
V = \begin{bmatrix}
1&0\\
0&2\\
3&1
\end{bmatrix}
$$

### Step 1: raw scores $S = QK^T$

$$
S = \begin{bmatrix}
1&0&1\\
0&1&1\\
1&1&2
\end{bmatrix}
$$

(Example: token 3 query $[1,1]$ dotted with token 1 key $[1,0]$ gives 1.)

### Step 2: scale by $\sqrt{d_k}=\sqrt{2}\approx1.4142$

$$
S_{scaled} = S/1.4142 = \begin{bmatrix}
0.7071&0.0000&0.7071\\
0.0000&0.7071&0.7071\\
0.7071&0.7071&1.4142
\end{bmatrix}
$$

### Step 3: causal mask (decoder-only)

Token 1 can see token 1 only; token 2 can see 1-2; token 3 can see 1-3.
Add mask
$$
M=\begin{bmatrix}
0&-\infty&-\infty\\
0&0&-\infty\\
0&0&0
\end{bmatrix}
$$

Masked scores:
$$
S_m = \begin{bmatrix}
0.7071&-\infty&-\infty\\
0.0000&0.7071&-\infty\\
0.7071&0.7071&1.4142
\end{bmatrix}
$$

### Step 4: row-wise softmax

Row 1: $[1,0,0]$

Row 2: softmax([0.0, 0.7071]) over allowed positions
- $e^0=1.0$, $e^{0.7071}=2.0281$, sum $=3.0281$
- weights $=[0.3302, 0.6698, 0]$

Row 3: softmax([0.7071, 0.7071, 1.4142])
- exponentials $[2.0281, 2.0281, 4.1133]$, sum $=8.1695$
- weights $=[0.2483, 0.2483, 0.5035]$

Attention matrix $A$:
$$
A \approx \begin{bmatrix}
1.0000&0.0000&0.0000\\
0.3302&0.6698&0.0000\\
0.2483&0.2483&0.5035
\end{bmatrix}
$$

### Step 5: weighted sum $A V$

Row 1 output: $1.0*[1,0] = [1,0]$

Row 2 output: $0.3302*[1,0] + 0.6698*[0,2] = [0.3302, 1.3396]$

Row 3 output: $0.2483*[1,0] + 0.2483*[0,2] + 0.5035*[3,1] = [1.7588, 1.0001]$

So the context vector for token 3 is about $[1.759, 1.000]$, a blend dominated by token 3's own value but still influenced by tokens 1 and 2.

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/01_self_attention.py`

```python
import torch
import math

Q = torch.tensor([[1., 0.], [0., 1.], [1., 1.]])
K = torch.tensor([[1., 0.], [0., 1.], [1., 1.]])
V = torch.tensor([[1., 0.], [0., 2.], [3., 1.]])

scores = (Q @ K.T) / math.sqrt(Q.shape[-1])
mask = torch.triu(torch.ones(3, 3), diagonal=1).bool()
scores = scores.masked_fill(mask, float('-inf'))
weights = torch.softmax(scores, dim=-1)
out = weights @ V
print(weights)
print(out)
```

## Common mistakes and pitfalls

- **Forgetting to scale**: raw dot products can grow with $d_k$ and make softmax too sharp.
- **Wrong mask shape/value**: use $-\infty$ (or a very large negative number) before softmax for blocked positions.
- **Softmax on wrong axis**: attention weights should normalize across keys for each query row.
- **Mixing up Q, K, V roles**: queries search, keys match, values carry content.
- **Assuming attention is symmetric**: causal masks and learned projections make it directional.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 2.

- 🟢 Compute one row of $QK^T$ by hand.
- 🟡 Apply a causal mask and recompute softmax weights.
- 🔴 Explain what changes when $d_k$ increases but scaling is removed.

## Recap

- Self-attention computes token-to-token relevance using Q and K, then mixes V.
- Scaled dot-product attention uses $\frac{QK^T}{\sqrt{d_k}}$ for numerical stability.
- Causal masking enforces autoregressive behavior in decoder-only models.
- The output is a contextual representation for each token.

### Self-check questions

1. Why do we divide attention scores by $\sqrt{d_k}$?
2. What does the causal mask do to future-token scores?
3. Why are Q, K, and V different projections instead of using $X$ directly three times?

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- The Annotated Transformer (Harvard NLP): https://nlp.seas.harvard.edu/annotated-transformer/
- PyTorch `scaled_dot_product_attention` docs: https://pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html
