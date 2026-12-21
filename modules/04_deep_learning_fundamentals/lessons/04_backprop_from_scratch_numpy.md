# Lesson 04 — Backprop from Scratch in NumPy

## Why it matters

Implementing backprop from scratch makes the mechanics concrete. You will see exactly how forward caches, gradients, and parameter updates fit together before PyTorch automates it.

## Prerequisites

- [Lesson 03 — Backpropagation by Hand](03_backpropagation_by_hand.md)
- [Module 2: Gradient Descent](../../02_math_foundations/lessons/08_optimization.md)

## Key terms

- **Cache**: Values saved during the forward pass for reuse in backward.
- **Batch**: A small set of samples processed together.
- **Gradient**: Derivative of loss w.r.t. a parameter.
- **Parameter update**: Changing weights using gradients and learning rate.
- **Epoch**: One full pass over the training data.
- **Gradient checking**: Comparing analytical and numerical gradients.

## Intuition

Forward pass: compute and remember. Backward pass: use what you remembered to compute gradients. Update: nudge parameters downhill. Repeat.

```text
forward (cache) -> loss -> backward (gradients) -> update -> repeat
```

## Formal explanation

For a 2-layer MLP with ReLU hidden and MSE output:

Forward:
$$
Z_1 = XW_1 + b_1,\quad A_1=\mathrm{ReLU}(Z_1),\quad \hat Y = A_1W_2+b_2
$$

Loss:
$$
L = \frac{1}{2n}\sum(\hat Y-Y)^2
$$

Backward (batch):
$$
d\hat Y = \frac{(\hat Y-Y)}{n}
$$
$$
dW_2 = A_1^T d\hat Y,\quad db_2=\sum d\hat Y
$$
$$
dA_1 = d\hat Y W_2^T,\quad dZ_1 = dA_1 \odot \mathbf{1}(Z_1>0)
$$
$$
dW_1 = X^T dZ_1,\quad db_1=\sum dZ_1
$$

Updates:
$$
W \leftarrow W - \eta dW
$$

## Worked example (numeric)

Batch of one sample: $X=[2]$, $y=5$.
$W_1=1,b_1=0 \rightarrow Z_1=2,A_1=2$.
$W_2=3,b_2=1 \rightarrow \hat y=7$.
$d\hat y = (7-5)/1 = 2$.
$dW_2 = A_1^T d\hat y = 2*2 = 4$.
With $\eta=0.1$: $W_2 = 3 - 0.1*4 = 2.6$.

Next forward prediction is $2.6*2+1=6.2$ — closer to 5.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/04_mlp_numpy.py`

```python
"""Tiny MLP trained from scratch in NumPy."""

import numpy as np

# Deterministic synthetic data: y = 2x + 1
rng = np.random.default_rng(42)
X = rng.uniform(-1, 1, size=(32, 1))
y = 2 * X + 1

# Network: 1 -> 4 (ReLU) -> 1
W1 = rng.normal(0, 0.5, size=(1, 4))
b1 = np.zeros((1, 4))
W2 = rng.normal(0, 0.5, size=(4, 1))
b2 = np.zeros((1, 1))
lr = 0.05


def relu(z):
    return np.maximum(0, z)


def forward(X):
    Z1 = X @ W1 + b1
    A1 = relu(Z1)
    Yhat = A1 @ W2 + b2
    return Yhat, (Z1, A1)


for epoch in range(400):
    # Forward
    Yhat, (Z1, A1) = forward(X)
    loss = 0.5 * np.mean((Yhat - y) ** 2)

    # Backward
    n = X.shape[0]
    dYhat = (Yhat - y) / n
    dW2 = A1.T @ dYhat
    db2 = np.sum(dYhat, axis=0, keepdims=True)
    dA1 = dYhat @ W2.T
    dZ1 = dA1 * (Z1 > 0)
    dW1 = X.T @ dZ1
    db1 = np.sum(dZ1, axis=0, keepdims=True)

    # Update
    W2 -= lr * dW2
    b2 -= lr * db2
    W1 -= lr * dW1
    b1 -= lr * db1

    if epoch % 100 == 0:
        print(f"epoch {epoch} loss {loss:.6f}")

Yhat, _ = forward(X)
print("final loss:", 0.5 * np.mean((Yhat - y) ** 2))
print("sample predictions:", Yhat[:3].ravel())
print("sample targets:", y[:3].ravel())
```

## Common mistakes and pitfalls

- **Forgetting to divide by batch size**: gradient scale changes with batch size.
- **Using `*` instead of `@` for matrix products**: shapes may still work but semantics wrong.
- **Reusing stale activations**: recompute forward each iteration after updates.
- **No initialization care**: large initial weights can kill ReLUs (Lesson 6).
- **No gradient checking**: silent algebra mistakes are common.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 4.

- 🟢 Run the script and report loss at epochs 0 and 300.
- 🟡 Change hidden size from 4 to 8; compare final loss.
- 🔴 Add gradient checking for W1 and W2 using finite differences.

## Recap

- Forward caches enable backward computation.
- Backward propagates gradients layer by layer.
- Updates apply gradients scaled by learning rate.
- Gradient checking validates hand-derived math.

### Self-check questions

1. What is the purpose of caching in forward pass?
2. Why divide gradients by batch size?
3. What is gradient checking?

## Further reading

- CS231n "Backprop" and "Neural Networks" notes: https://cs231n.github.io/
- NumPy matmul docs: https://numpy.org/doc/stable/reference/generated/numpy.matmul.html
