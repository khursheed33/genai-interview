# Lesson 05 — Optimizers

## Why it matters

Gradient descent is the basic engine, but plain SGD can be slow or unstable. Optimizers like momentum and Adam adapt updates to make training faster and more reliable.

## Prerequisites

- [Module 2: Optimization](../../02_math_foundations/lessons/08_optimization.md)
- [Lesson 04 — Backprop from Scratch](04_backprop_from_scratch_numpy.md)

## Key terms

- **Optimizer**: Algorithm that updates parameters using gradients.
- **SGD**: Stochastic gradient descent; update using mini-batch gradients.
- **Momentum**: Accumulates past gradients to smooth and accelerate updates.
- **Velocity**: Running average of gradients used by momentum.
- **RMSProp**: Scales updates by a running average of squared gradients.
- **Adam**: Combines momentum and RMSProp with bias correction.
- **Learning rate schedule**: Changing learning rate during training.
- **Weight decay**: Regularization that shrinks weights (equivalent to L2 penalty in many cases).

## Intuition

- SGD: take steps based only on current slope — noisy but simple.
- Momentum: roll downhill with inertia; keeps moving through flat/noisy regions.
- Adam: adapts step size per parameter; common default for deep learning.

```text
SGD:      v = g
Momentum: v = beta*v + g
Adam:     v = beta1*v + g;  s = beta2*s + g^2; update ~ v/sqrt(s)
```

## Formal explanation

### SGD
$$
\theta \leftarrow \theta - \eta g
$$

### Momentum
$$
v \leftarrow \beta v + g,\quad \theta \leftarrow \theta - \eta v
$$
Typical $\beta=0.9$.

### RMSProp
$$
s \leftarrow \beta s + (1-\beta)g^2,\quad \theta \leftarrow \theta - \eta \frac{g}{\sqrt{s}+\epsilon}
$$

### Adam
$$
m \leftarrow \beta_1 m + (1-\beta_1)g
$$
$$
v \leftarrow \beta_2 v + (1-\beta_2)g^2
$$
Bias correction:
$$
\hat m = \frac{m}{1-\beta_1^t},\quad \hat v = \frac{v}{1-\beta_2^t}
$$
Update:
$$
\theta \leftarrow \theta - \eta \frac{\hat m}{\sqrt{\hat v}+\epsilon}
$$

## Worked example

Two parameters with gradients:
- $g_1 = 0.01$ (small, consistent)
- $g_2 = 100$ (large)

Plain SGD with $\eta=0.1$ updates: -0.001 and -10 — huge scale difference.

Adam normalizes by gradient magnitude: both get similar effective step scale, allowing better progress on $g_1$ without exploding on $g_2$.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/05_optimizers.py`

```python
"""Compare SGD, momentum, RMSProp, Adam on a tiny quadratic."""

import numpy as np

def run(optimizer, steps=100, lr=0.1):
    x = 5.0
    v = 0.0
    m = 0.0
    s = 0.0
    beta = 0.9
    beta1, beta2 = 0.9, 0.999
    eps = 1e-8
    losses = []
    for t in range(1, steps + 1):
        g = 2 * (x - 2)  # gradient of (x-2)^2
        if optimizer == "sgd":
            x -= lr * g
        elif optimizer == "momentum":
            v = beta * v + g
            x -= lr * v
        elif optimizer == "rmsprop":
            s = beta * s + (1 - beta) * g**2
            x -= lr * g / (np.sqrt(s) + eps)
        elif optimizer == "adam":
            m = beta1 * m + (1 - beta1) * g
            s = beta2 * s + (1 - beta2) * g**2
            mhat = m / (1 - beta1**t)
            shat = s / (1 - beta2**t)
            x -= lr * mhat / (np.sqrt(shat) + eps)
        losses.append((x - 2)**2)
    return losses

for opt in ["sgd", "momentum", "rmsprop", "adam"]:
    losses = run(opt)
    print(opt, "final loss:", losses[-1], "loss@10:", losses[9])
```

## Common mistakes and pitfalls

- **Using Adam blindly with bad learning rate**: still needs tuning.
- **Too much weight decay**: can underfit.
- **Schedules applied too early/late**: can hurt convergence.
- **Momentum with very noisy gradients**: can overshoot.
- **Forgetting bias correction in Adam from scratch**: early steps are too small.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 5.

- 🟢 Run all 4 optimizers and report final losses.
- 🟡 Try learning rates 0.01, 0.1, 0.5 for Adam.
- 🔴 Implement Adam from scratch with bias correction and compare to code.

## Recap

- Optimizers determine how parameters move using gradients.
- Momentum smooths direction; RMSProp adapts scale; Adam combines both.
- Adam is a strong default but not magic.
- Learning rate remains crucial.

### Self-check questions

1. What does momentum add over SGD?
2. What does RMSProp adapt?
3. Why does Adam need bias correction?

## Further reading

- Ruder, "An overview of gradient descent optimization algorithms": https://arxiv.org/abs/1609.04747
- Kingma & Ba, "Adam: A Method for Stochastic Optimization" (2015): https://arxiv.org/abs/1412.6980
- PyTorch optimizers: https://pytorch.org/docs/stable/optim.html
