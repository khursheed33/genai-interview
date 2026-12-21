# Lesson 04 — Positional Encodings & RoPE

## Why it matters

Self-attention processes tokens as a set of vectors. Without position information, the model cannot distinguish "dog bites man" from "man bites dog". Positional encodings inject order information so Transformers can reason about sequence structure.

## Prerequisites

- [Lesson 2: Self-Attention](02_self_attention.md)
- [Module 2: Linear Algebra Vectors & Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Positional encoding**: Information added to token representations so the model knows token positions.
- **Absolute positional encoding**: A position representation tied to an absolute index (1st, 2nd, 3rd...).
- **Sinusoidal positional encoding**: A fixed (non-learned) absolute encoding using sine and cosine waves of different frequencies.
- **Learned positional embedding**: A trainable vector per position index.
- **Relative position**: The distance/relationship between token positions (e.g., "5 tokens apart"), not just absolute indices.
- **Rotary Position Embedding (RoPE)**: A method that rotates query/key vectors based on position so attention scores depend on relative positions.
- **Rotation matrix**: A matrix that rotates a 2D vector by an angle while preserving its length.

## Intuition

Attention gives tokens a way to compare content. Positional encoding gives them a sense of where they are.

- **Absolute encoding** is like seat numbers in a theater: seat 1, seat 2, seat 3.
- **Sinusoidal encoding** gives each seat a unique pattern of waves (like multiple clock hands at different speeds).
- **RoPE** is like rotating each token's "direction" by an amount based on position. When two tokens compare, the difference in rotations depends on how far apart they are, which naturally encodes relative position.

## Formal explanation

### Sinusoidal positional encoding (original Transformer)

For position $pos$ and dimension index $i$ (pairing dimensions as 2i, 2i+1):

$$
PE_{(pos,2i)} = \sin\left(\frac{pos}{10000^{2i/d_{model}}}\right)
$$
$$
PE_{(pos,2i+1)} = \cos\left(\frac{pos}{10000^{2i/d_{model}}}\right)
$$

Properties:
- deterministic (no learned parameters)
- each position gets a unique vector
- different dimensions use different frequencies
- relative offsets can be represented by linear combinations in this encoding scheme

### RoPE (Rotary Position Embedding) intuition

RoPE applies a position-dependent rotation to query and key vectors before the dot product.

For a 2D pair $(x_1, x_2)$ at position $p$ with angle $\theta_p$:

$$
\mathrm{Rot}(x,p)=\begin{bmatrix}
\cos\theta_p & -\sin\theta_p\\
\sin\theta_p & \cos\theta_p
\end{bmatrix}
\begin{bmatrix}x_1\\x_2\end{bmatrix}
$$

If $q$ is at position $p$ and $k$ is at position $p-r$, then the rotated dot product depends on $(p - (p-r)) = r$ (the relative offset). This is the key reason RoPE is useful for Transformer attention.

RoPE is commonly used in modern decoder-only LLM families because it gives a clean way to encode relative positions in Q/K interactions.

## Worked example

### A) Sinusoidal encoding (tiny numeric)

Let $d_{model}=4$ and positions $pos=0,1$. The denominators are:
- for pair $(0,1)$, $i=0$: $10000^{0/4}=1$
- for pair $(2,3)$, $i=1$: $10000^{2/4}=100$

So:
- $PE(0) = [\sin(0), \cos(0), \sin(0), \cos(0)] = [0, 1, 0, 1]$
- $PE(1) = [\sin(1), \cos(1), \sin(1/100), \cos(1/100)] = [0.8415, 0.5403, 0.0100, 0.99995]$

Notice the last two dimensions change slowly (low frequency), while the first two change faster.

### B) RoPE rotation (tiny numeric)

Take a 2D query/key pair $x=[1,0]$.
- position $p=0$, angle $\theta_0=0$ radians -> rotated vector is $[1,0]$
- position $p=1$, angle $\theta_1=\pi/4$ (45 degrees)

Rotation:
$$
\mathrm{Rot}([1,0],1)=\begin{bmatrix}
\cos 45^\circ & -\sin 45^\circ\\
\sin 45^\circ & \cos 45^\circ
\end{bmatrix}
\begin{bmatrix}1\\0\end{bmatrix}
=
\begin{bmatrix}
0.7071\\
0.7071
\end{bmatrix}
$$

The vector length stays 1, but its orientation changes with position. Dot products between rotated Q/K vectors will therefore depend on position offsets.

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/03_positional_encodings.py`

```python
import numpy as np

def sinusoidal(pos, d_model):
    pe = np.zeros(d_model)
    for i in range(0, d_model, 2):
        denom = 10000 ** (i / d_model)
        pe[i] = np.sin(pos / denom)
        pe[i + 1] = np.cos(pos / denom)
    return pe

print(sinusoidal(0, 4))
print(sinusoidal(1, 4))
```

## Common mistakes and pitfalls

- **Forgetting to add positional information**: Transformer attention has no built-in sequence order.
- **Confusing sinusoidal encoding with learned positional embeddings**: sinusoidal is fixed; learned embeddings are trained parameters.
- **Thinking RoPE adds vectors like sinusoidal PE**: RoPE rotates Q/K vectors (a different mechanism).
- **Assuming position encoding solves long-context limits by itself**: it helps represent position, but context length and compute/memory limits still matter.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 4.

- 🟢 Compute a sinusoidal encoding for a small $d_{model}$.
- 🟡 Rotate a 2D vector by a given angle and verify length is preserved.
- 🔴 Explain the difference between absolute and relative position information.

## Recap

- Transformers need positional information because attention is order-agnostic.
- Sinusoidal encodings are fixed absolute-position vectors made of sine/cosine waves.
- RoPE rotates Q/K vectors so attention can capture relative positional relationships.
- Positional encoding is necessary but not sufficient for long-context reasoning.

### Self-check questions

1. Why does self-attention need positional encodings?
2. What is one difference between sinusoidal PE and RoPE?
3. Why is relative position useful in language?

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- Su et al. (2021), *RoFormer: Enhanced Transformer with Rotary Position Embedding*: https://arxiv.org/abs/2104.09864
- The Illustrated Transformer (positional encoding section): https://jalammar.github.io/illustrated-transformer/
