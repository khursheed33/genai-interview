# Lesson 06 — Training Deep Networks

## Why it matters

Deep networks can fail to train due to poor initialization, vanishing/exploding gradients, or internal distribution shifts. Techniques like proper initialization, batch norm, dropout, and gradient clipping make training stable.

## Prerequisites

- [Lesson 02 — Activations](02_activations_and_loss_functions.md)
- [Lesson 03 — Backprop](03_backpropagation_by_hand.md)

## Key terms

- **Initialization**: Setting initial weights before training.
- **Vanishing gradients**: Gradients become tiny in deep networks; early layers barely learn.
- **Exploding gradients**: Gradients become huge; updates destabilize training.
- **Batch normalization (BatchNorm)**: Normalizes layer inputs per mini-batch to stabilize training.
- **Dropout**: Randomly zeroing some activations during training to reduce overfitting.
- **Gradient clipping**: Limiting gradient magnitude to prevent exploding updates.
- **Internal covariate shift**: Changing input distributions to layers during training; BatchNorm reduces this effect.
- **Skip/residual connection**: Adding a shortcut path for gradients/data to flow (used in ResNets and transformers).

## Intuition

Deep training is like passing a message down a long chain. If each link weakens the message, the start never hears it (vanishing). If each link amplifies, it becomes a shout (exploding).

- Initialization sets links to a reasonable strength.
- BatchNorm keeps signals at useful scales.
- Dropout prevents memorization.
- Clipping stops shout explosions.

## Formal explanation

### Initialization
Xavier/Glorot (for tanh-like):
$$
W \sim \mathcal{U}\left(-\sqrt{\frac{6}{n_{in}+n_{out}}},\sqrt{\frac{6}{n_{in}+n_{out}}}\right)
$$
He (for ReLU):
$$
W \sim \mathcal{N}\left(0,\frac{2}{n_{in}}\right)
$$

### BatchNorm
For mini-batch mean $\mu_B$ and variance $\sigma_B^2$:
$$
\hat x = \frac{x-\mu_B}{\sqrt{\sigma_B^2+\epsilon}},\quad y=\gamma\hat x+\beta
$$
$\gamma,\beta$ are learned scale/shift.

### Dropout
For each activation with probability $p$, set to 0 during training; scale remaining by $1/(1-p)$ (inverted dropout).

## Worked example

He initialization for a layer with 256 inputs: std = $\sqrt{2/256}\approx0.088$. Initial weights around that scale keep ReLU activations from blowing up or vanishing immediately.

Dropout with p=0.5: half hidden units zeroed per batch; the network can't rely on any one unit.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/06_stability.py`

```python
"""Demonstrate initialization, BatchNorm, dropout, clipping (NumPy)."""

import numpy as np

rng = np.random.default_rng(0)

# Initialization scales
n_in = 256
xavier_std = np.sqrt(2 / (n_in + 64))  # rough fan-in/fan-out
he_std = np.sqrt(2 / n_in)
print("xavier-ish std:", xavier_std, "he std:", he_std)

# Vanishing signal demo: multiply by small weights repeatedly
x = np.ones(5)
for _ in range(10):
    x = x * 0.1
print("after 10 small multiplications:", x)

# BatchNorm calculation on a small batch
batch = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
mu = batch.mean(axis=0)
var = batch.var(axis=0)
bn = (batch - mu) / np.sqrt(var + 1e-5)
print("BN mean ~", bn.mean(axis=0), "std ~", bn.std(axis=0))

# Dropout (inverted)
h = np.array([1.0, 2.0, 3.0, 4.0])
mask = (rng.random(4) > 0.5)
h_drop = h * mask / 0.5
print("dropout mask:", mask, "output:", h_drop)

# Gradient clipping
g = np.array([10.0, -20.0])
clip = 5.0
norm = np.linalg.norm(g)
if norm > clip:
    g = g * clip / norm
print("clipped gradient:", g, "norm:", np.linalg.norm(g))
```

## Common mistakes and pitfalls

- **Using sigmoid with large initial weights**: saturates and kills gradients.
- **Applying BatchNorm incorrectly at inference**: must use running statistics, not batch stats.
- **Too much dropout**: underfitting.
- **Clipping all gradients**: if threshold too small, learning stalls.
- **Ignoring initialization**: many "training bugs" are initialization issues.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 6.

- 🟢 Compute He initialization std for 512 inputs.
- 🟡 Show vanishing signal with 20 multiplications by 0.5.
- 🔴 Implement inverted dropout and verify expected value approximately matches original.

## Recap

- Initialization keeps signals at usable scales.
- BatchNorm stabilizes layer inputs; use running stats at inference.
- Dropout regularizes by random zeroing during training.
- Gradient clipping prevents exploding updates.

### Self-check questions

1. Which initialization pairs with ReLU?
2. Why does dropout use scaling?
3. When is gradient clipping useful?

## Further reading

- He et al., "Delving Deep into Rectifiers" (2015): https://arxiv.org/abs/1502.01852
- Ioffe & Szegedy, "Batch Normalization" (2015): https://arxiv.org/abs/1502.03167
- Srivastava et al., "Dropout" (2014): https://jmlr.org/papers/v15/srivastava14a.html
