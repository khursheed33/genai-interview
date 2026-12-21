# Lesson 08 — Optimization

## Why it matters

Training an ML model means minimizing a loss function. Optimization is the process of finding parameters that make loss low. Gradient descent and its variants are the engines behind almost all modern ML and deep learning.

## Prerequisites

- [Lesson 03 — Derivatives & Gradients](03_calculus_derivatives_gradients.md)
- [Lesson 04 — Chain Rule & Backprop Intuition](04_chain_rule_and_backprop_intuition.md)

## Key terms

- **Optimization**: The process of finding inputs/parameters that minimize or maximize a function.
- **Objective/Loss function**: The function being minimized (error/cost).
- **Parameter**: A value the model learns (e.g., weight, bias).
- **Gradient descent (GD)**: Iterative optimization that steps in the negative gradient direction.
- **Learning rate**: Step size for parameter updates.
- **Batch gradient descent**: Uses the full dataset for each gradient update.
- **Stochastic Gradient Descent (SGD)**: Uses one sample (or very small batch) per update.
- **Mini-batch gradient descent**: Uses a small batch of samples per update (most common).
- **Convex function**: A function shaped like a bowl; any local minimum is global.
- **Local minimum**: A point lower than nearby points but not necessarily lowest overall.
- **Global minimum**: The lowest point over the whole domain.
- **Saddle point**: A point where gradient is zero but it's not a minimum or maximum.

## Intuition

Optimization is hill-descending in fog. You feel the slope locally and take steps downhill.

- Too big a step: you jump over the valley.
- Too small a step: you take forever.
- Bumpy terrain: you may get stuck in local dips.

```text
Loss
 ^
 |\
 | \      /\
 |  \____/  \___
 +-----------------> parameter
    ^good min   ^local min
```

## Formal explanation

### Gradient descent
Given loss $L(\theta)$:
$$
\theta_{t+1} = \theta_t - \eta \nabla_\theta L(\theta_t)
$$

- $\theta$: parameters
- $\eta$: learning rate
- $\nabla_\theta L$: gradient

### Variants

| Variant | Uses per update | Pros | Cons |
|---|---|---|---|
| Batch GD | all data | stable gradient | slow on big data |
| SGD | 1 sample | fast/noisy updates | noisy |
| Mini-batch GD | small batch | good balance | needs batch size choice |

### Convexity
For convex functions, gradient descent (with suitable learning rate) converges to a global minimum. Many deep learning losses are non-convex, but GD/SGD variants still work well in practice.

## Worked example

Minimize $f(x)= (x-3)^2$.
Derivative: $f'(x)=2(x-3)$.

Start $x_0=0$, $\eta=0.1$:
- Step 0: grad = 2*(0-3) = -6, $x_1 = 0 - 0.1*(-6)=0.6$
- Step 1: grad = 2*(0.6-3)= -4.8, $x_2 = 0.6 - 0.1*(-4.8)=1.08$
- Step 2: grad = 2*(1.08-3)= -3.84, $x_3 = 1.08 - 0.1*(-3.84)=1.464$

Values approach 3. Loss $f(x)$ goes 9, 5.76, 3.6864, 2.359...

With too large $\eta=1.1$:
- $x_1 = 0 - 1.1*(-6)=6.6$
- $x_2 = 6.6 - 1.1*(2*(6.6-3)) = 6.6 - 1.1*7.2 = 6.6 - 7.92 = -1.32$
It oscillates/diverges.

## Code example

Run: `python modules/02_math_foundations/notebooks/08_optimization.py`

```python
import numpy as np

# Minimize f(x) = (x-3)^2
def f(x):
    return (x - 3) ** 2

def grad(x):
    return 2 * (x - 3)

# Good learning rate
x = 0.0
lr = 0.1
for step in range(20):
    x = x - lr * grad(x)
    if step % 5 == 0:
        print(f"step={step:2d} x={x:.6f} f(x)={f(x):.6f}")

print("final x:", x)

# Bad learning rate
x = 0.0
lr = 1.1
for step in range(6):
    g = grad(x)
    x = x - lr * g
    print(f"bad lr step={step} x={x:.4f} grad={g:.4f}")

# Gradient descent for linear regression (1D)
rng = np.random.default_rng(0)
X = np.linspace(0, 5, 50)
y = 2 * X + 1 + rng.normal(0, 0.5, size=len(X))

w, b = 0.0, 0.0
lr = 0.01
for epoch in range(200):
    y_hat = w * X + b
    err = y_hat - y
    dw = (2 / len(X)) * np.sum(err * X)
    db = (2 / len(X)) * np.sum(err)
    w -= lr * dw
    b -= lr * db

print("learned w,b:", w, b)
print("true ~ w=2, b=1")
```

## Common mistakes and pitfalls

- **Learning rate not tuned**: biggest practical issue.
- **No feature scaling**: gradients can be skewed; slows convergence.
- **Confusing loss decrease with good generalization**: can overfit.
- **Not checking convergence**: always inspect loss curve.
- **Using batch GD on huge data unnecessarily**: mini-batches are usually better.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 8.

- 🟢 Run gradient descent on $f(x)=(x-5)^2$ and report steps.
- 🟡 Try 3 learning rates and compare convergence.
- 🔴 Fit a line `y = wx + b` to 5 points using gradient descent.

## Recap

- Optimization finds parameters that minimize loss.
- Gradient descent uses local slope to step downhill.
- Learning rate controls convergence speed and stability.
- Mini-batch SGD is the workhorse of deep learning.

### Self-check questions

1. What happens when learning rate is too large?
2. What is the difference between SGD and batch GD?
3. Why are convex functions easier to optimize?

## Further reading

- Goodfellow et al., *Deep Learning*, Chapter 8 (Optimization): https://www.deeplearningbook.org/contents/optimization.html
- Sebastian Ruder, "An overview of gradient descent optimization algorithms": https://arxiv.org/abs/1609.04747
- CS231n optimization notes: https://cs231n.github.io/optimization-1/
