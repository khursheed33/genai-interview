"""Vectors and matrices demo."""

import numpy as np

# Vectors
w = np.array([2.0, -1.0, 0.5])
x = np.array([3.0, 4.0, 10.0])

# Dot product
dot = np.dot(w, x)
print("dot product:", dot)  # 7.0

# Norm
x_norm = np.linalg.norm(x)
print("L2 norm of x:", x_norm)  # sqrt(125)

# Cosine similarity
cos_theta = np.dot(w, x) / (np.linalg.norm(w) * np.linalg.norm(x))
print("cos(theta):", cos_theta)

# Matrix multiplication
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
C = A @ B
print("A @ B =\n", C)

# Transpose
print("A^T =\n", A.T)

# Linear model score: y = w·x + b
weights = np.array([0.5, 1.0])
features = np.array([2.0, 3.0])
bias = 0.2
score = np.dot(weights, features) + bias
print("linear score:", score)
