# Lesson 07 — Information Theory

## Why it matters

Many ML losses come from information theory. Cross-entropy is the default loss for classification, and KL divergence measures how different two probability distributions are. Understanding these makes model training objectives much less mysterious.

## Prerequisites

- [Lesson 05 — Probability](05_probability.md)

## Key terms

- **Information**: A measure of surprise; rare events carry more information.
- **Entropy**: The average uncertainty/surprise in a probability distribution.
- **Cross-entropy**: A measure of how well a predicted distribution matches the true distribution.
- **KL divergence (Kullback–Leibler divergence)**: A measure of how one probability distribution differs from another.
- **Log loss**: Another name for cross-entropy loss in classification.
- **Perplexity**: A common language-model metric derived from cross-entropy; lower is better.
- **Bit**: Unit of information when using log base 2.
- **Nat**: Unit of information when using natural log (base $e$).

## Intuition

If I tell you "the sun rose today," that's low information (expected). If I tell you "it snowed in the desert today," that's high information (surprising).

- **Entropy**: average surprise of a source.
- **Cross-entropy**: average surprise when you use the wrong beliefs (predicted probs) to encode reality.
- **KL divergence**: extra surprise caused by using wrong beliefs instead of true ones.

## Formal explanation

### Self-information
For an event with probability $p$:
$$
I(p) = -\log(p)
$$
Lower probability -> larger information.

### Entropy
For discrete distribution $P$:
$$
H(P) = -\sum_{i} P(i)\log P(i)
$$

### Cross-entropy
True distribution $P$, predicted distribution $Q$:
$$
H(P,Q) = -\sum_{i} P(i)\log Q(i)
$$

In classification with one-hot true label $y$ and predicted probability $\hat{y}$ for the true class:
$$
L = -\log(\hat{y})
$$

### KL divergence
$$
D_{KL}(P\|Q) = \sum_{i} P(i)\log\frac{P(i)}{Q(i)} = H(P,Q) - H(P)
$$

Properties:
- $D_{KL}(P\|Q) \ge 0$
- equals 0 when $P=Q$
- not symmetric: $D_{KL}(P\|Q) \neq D_{KL}(Q\|P)$ in general

### Perplexity
For cross-entropy $H$ (in nats):
$$
\text{Perplexity} = e^{H}
$$

## Worked example

True distribution for a fair coin: $P=[0.5, 0.5]$

Entropy:
$$
H(P)= - (0.5\log_2 0.5 + 0.5\log_2 0.5) = - ( -0.5 -0.5 ) = 1 \text{ bit}
$$

Predicted distribution $Q=[0.9, 0.1]$ (confident but wrong-ish):
$$
H(P,Q)= - (0.5\log_2 0.9 + 0.5\log_2 0.1)
$$
$$
= - (0.5*(-0.1520) + 0.5*(-3.3219)) = - (-0.0760 -1.6610) = 1.737 bits
$$

KL divergence:
$$
D_{KL}(P\|Q)=H(P,Q)-H(P)=0.737 bits
$$

The bad prediction adds 0.737 bits of extra surprise on average.

## Code example

Run: `python modules/02_math_foundations/notebooks/07_information_theory.py`

```python
import numpy as np

def entropy(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return -np.sum(p * np.log2(p))

def cross_entropy(p, q):
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    eps = 1e-12
    return -np.sum(p * np.log2(q + eps))

def kl_divergence(p, q):
    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    eps = 1e-12
    mask = p > 0
    return np.sum(p[mask] * np.log2((p[mask] + eps) / (q[mask] + eps)))

P = [0.5, 0.5]
Q = [0.9, 0.1]
print("H(P):", entropy(P))
print("H(P,Q):", cross_entropy(P, Q))
print("D_KL(P||Q):", kl_divergence(P, Q))

# Classification-style cross-entropy (one-hot true label)
true_label = np.array([1.0, 0.0, 0.0])
pred_good = np.array([0.8, 0.15, 0.05])
pred_bad = np.array([0.2, 0.7, 0.1])
print("CE good pred:", cross_entropy(true_label, pred_good))
print("CE bad pred:", cross_entropy(true_label, pred_bad))

# Perplexity (using natural log cross-entropy)
ce_nats = -np.sum(true_label * np.log(pred_good + 1e-12))
print("Perplexity:", np.exp(ce_nats))
```

## Common mistakes and pitfalls

- **Log of zero**: always add a tiny epsilon in code (`1e-12`).
- **Confusing entropy and cross-entropy**: entropy uses true distribution only; cross-entropy uses true and predicted.
- **Thinking KL is symmetric**: $D_{KL}(P\|Q)$ is not the same as $D_{KL}(Q\|P)$.
- **Using wrong base**: log2 gives bits, natural log gives nats. Be consistent.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 7.

- 🟢 Compute entropy of `[0.5, 0.5]` and `[1.0, 0.0]`.
- 🟡 Compute cross-entropy for true `[1,0]` with predictions `[0.9,0.1]` and `[0.6,0.4]`.
- 🔴 Show numerically that $D_{KL}(P\|Q) \neq D_{KL}(Q\|P)$.

## Recap

- Entropy measures uncertainty in a distribution.
- Cross-entropy measures mismatch between true and predicted distributions.
- KL divergence is the extra cost of using $Q$ instead of $P$.
- Cross-entropy is the standard loss for classification.

### Self-check questions

1. Which prediction has lower cross-entropy: 0.9 or 0.6 for the true class?
2. What is KL divergence when $P=Q$?
3. Why is cross-entropy used in classification?

## Further reading

- Shannon, "A Mathematical Theory of Communication" (1948): https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf
- 3Blue1Brown-adjacent intuition: https://colah.github.io/posts/2015-09-Visual-Information/
- Cross-entropy loss (PyTorch docs): https://pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html
