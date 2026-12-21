"""Optimization demo: gradient descent."""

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
