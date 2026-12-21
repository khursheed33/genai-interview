"""Derivatives and gradients demo."""

import numpy as np


# Numerical derivative of f(x)=x^2 at x=3
def f(x):
    return x**2


x = 3.0
h = 1e-5
numeric_deriv = (f(x + h) - f(x - h)) / (2 * h)
print("numeric derivative at x=3:", numeric_deriv)  # ~6

# Gradient descent on L(w,b) = (w+b-4)^2
w, b = 1.0, 1.0
lr = 0.1
for step in range(10):
    e = w + b - 4
    loss = e**2
    grad_w = 2 * e
    grad_b = 2 * e
    w = w - lr * grad_w
    b = b - lr * grad_b
    print(f"step={step:2d} loss={loss:.6f} w={w:.4f} b={b:.4f} grad=({grad_w:.4f},{grad_b:.4f})")

print("final w+b:", w + b)
