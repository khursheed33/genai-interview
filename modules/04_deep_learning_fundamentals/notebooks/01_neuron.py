"""Single neuron and tiny MLP forward pass."""

import numpy as np

# Single neuron with identity activation
x = np.array([2.0, 3.0])
w = np.array([0.5, -1.0])
b = 0.2
z = np.dot(w, x) + b
print("z:", z, "output:", z)

# Tiny MLP: 2 -> 3 (ReLU) -> 1
W1 = np.array([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]])
b1 = np.array([0.0, 0.1, 0.2])
W2 = np.array([[0.7, 0.8, 0.9]])
b2 = np.array([0.3])


def relu(v):
    return np.maximum(0, v)


h = relu(W1 @ x + b1)
y_hat = W2 @ h + b2
print("hidden:", h)
print("output:", y_hat)
