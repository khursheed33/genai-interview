"""Activations, stable softmax, and losses."""

import numpy as np


def softmax(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - np.max(z))
    return e / e.sum()


def relu(z):
    return np.maximum(0, z)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


z = np.array([-1.0, 0.0, 1.0])
print("ReLU:", relu(z))
print("sigmoid:", sigmoid(z))
print("tanh:", np.tanh(z))

logits = np.array([2.0, 1.0, 0.1])
p = softmax(logits)
print("softmax:", p)

true = np.array([1.0, 0.0, 0.0])
eps = 1e-12
print("cross-entropy:", -np.sum(true * np.log(p + eps)))

y = np.array([1.0, 2.0, 3.0])
yhat = np.array([1.2, 1.8, 3.5])
print("MSE:", np.mean((y - yhat) ** 2))
