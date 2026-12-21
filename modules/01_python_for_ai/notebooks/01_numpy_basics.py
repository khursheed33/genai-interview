"""NumPy fundamentals demo."""

import numpy as np

# Create arrays
a = np.array([1, 2, 3])  # 1D vector
m = np.array([[80, 90, 70], [60, 75, 85]], dtype=float)  # 2D matrix

print("a shape:", a.shape, "dtype:", a.dtype)
print("m shape:", m.shape, "dtype:", m.dtype)

# Indexing and slicing
print("m[0, 1] =", m[0, 1])  # row 0, col 1 -> 90
print("first row:", m[0])  # [80, 90, 70]
print("quiz 2 column:", m[:, 1])  # [90, 75]

# Vectorized operations (no Python loop)
curved = m + 5  # broadcasting scalar
print("curved:\n", curved)

# Aggregations
print("overall mean:", m.mean())
print("mean per student (axis=1):", m.mean(axis=1))
print("mean per quiz (axis=0):", m.mean(axis=0))

# Broadcasting with a vector
weights = np.array([0.2, 0.3, 0.5])  # shape (3,)
weighted = m * weights  # (2,3) * (3,) -> (2,3)
print("weighted scores:\n", weighted)
print("final score per student:", weighted.sum(axis=1))

# Reshaping
v = np.arange(6)  # [0,1,2,3,4,5]
print("reshaped to (2,3):\n", v.reshape(2, 3))
