"""Tiny MLP trained from scratch in NumPy."""

import numpy as np

rng = np.random.default_rng(42)
X = rng.uniform(-1, 1, size=(32, 1))
y = 2 * X + 1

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
    return Yhat, Z1, A1


for epoch in range(400):
    Yhat, Z1, A1 = forward(X)
    loss = 0.5 * np.mean((Yhat - y) ** 2)

    n = X.shape[0]
    dYhat = (Yhat - y) / n
    dW2 = A1.T @ dYhat
    db2 = np.sum(dYhat, axis=0, keepdims=True)
    dA1 = dYhat @ W2.T
    dZ1 = dA1 * (Z1 > 0)
    dW1 = X.T @ dZ1
    db1 = np.sum(dZ1, axis=0, keepdims=True)

    W2 -= lr * dW2
    b2 -= lr * db2
    W1 -= lr * dW1
    b1 -= lr * db1

    if epoch % 100 == 0:
        print(f"epoch {epoch} loss {loss:.6f}")

Yhat, _, _ = forward(X)
print("final loss:", 0.5 * np.mean((Yhat - y) ** 2))
print("sample predictions:", Yhat[:3].ravel())
print("sample targets:", y[:3].ravel())
