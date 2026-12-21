"""Manual backprop for a tiny network (no autograd)."""

import numpy as np

x = np.array([[2.0]])
y = np.array([[5.0]])
W1 = np.array([[1.0]])
b1 = np.array([[0.0]])
W2 = np.array([[3.0]])
b2 = np.array([[1.0]])

# Forward
z1 = W1 @ x + b1
a1 = np.maximum(0, z1)
yhat = W2 @ a1 + b2
loss = 0.5 * (yhat - y) ** 2
print("z1:", z1, "a1:", a1, "yhat:", yhat, "loss:", loss)

# Backward
delta2 = yhat - y
dW2 = delta2 @ a1.T
db2 = delta2
delta1 = (W2.T @ delta2) * (z1 > 0)
dW1 = delta1 @ x.T
db1 = delta1
print("dL/dW2:", dW2, "dL/db2:", db2)
print("dL/dW1:", dW1, "dL/db1:", db1)

# Numerical gradient check for W2
def forward_loss(W2_test):
    z = W1 @ x + b1
    a = np.maximum(0, z)
    yh = W2_test @ a + b2
    return 0.5 * np.sum((yh - y) ** 2)


eps = 1e-5
W2p = W2.copy()
W2m = W2.copy()
W2p[0, 0] += eps
W2m[0, 0] -= eps
num = (forward_loss(W2p) - forward_loss(W2m)) / (2 * eps)
print("numerical dL/dW2:", num)
