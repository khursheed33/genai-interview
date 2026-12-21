# Lesson 01 — NumPy Fundamentals

## Why it matters

Machine learning is mostly math on arrays: features, weights, images, and token IDs are all tensors/arrays. NumPy is the foundation for fast numerical computing in Python and the mental model behind PyTorch tensors.

## Prerequisites

- [Module 0: Python Envs & Packages](../../00_setup_and_tooling/lessons/02_python_envs_and_packages.md)

## Key terms

- **NumPy**: A Python library for fast numerical computing with multi-dimensional arrays.
- **Array (`ndarray`)**: NumPy's main data structure; a grid of values of the same type.
- **Shape**: The size of each dimension of an array (e.g., `(3, 4)` means 3 rows, 4 columns).
- **Dimension (axis)**: A direction along the array. Axis 0 is rows in a 2D array; axis 1 is columns.
- **Dtype**: The data type of elements in an array (e.g., `float64`, `int32`).
- **Vector**: A 1D array (e.g., `[1, 2, 3]`).
- **Matrix**: A 2D array (rows and columns).
- **Broadcasting**: NumPy rules for applying operations to arrays of different shapes.
- **Scalar**: A single number (0D value).

## Intuition

Think of a spreadsheet:
- a single cell = scalar
- one row/column = vector
- whole table = matrix
- a stack of tables = 3D array

NumPy lets you do math on the whole table at once instead of cell by cell.

```text
Scalar:  7
Vector:  [1, 2, 3]                 shape (3,)
Matrix:  [[1, 2, 3],               shape (2, 3)
          [4, 5, 6]]
```

## Formal explanation

An `ndarray` is defined by:
- **data**: contiguous block of values
- **shape**: tuple of dimension sizes
- **dtype**: element type
- **strides**: how many bytes to step to move along each axis (internal detail)

### Shape rules (core)
- `(n,)` means 1D vector of length `n`
- `(m, n)` means matrix with `m` rows and `n` columns
- `(b, m, n)` means batch of `b` matrices

### Broadcasting (simplified)
When operating on two arrays, NumPy compares shapes from right to left. Dimensions are compatible if they are equal or one of them is 1.

Example:
- `(3, 4) + (4,)` -> `(4,)` is stretched across 3 rows -> result `(3, 4)`
- `(3, 1) + (1, 4)` -> result `(3, 4)`

This avoids writing explicit loops.

## Worked example

Suppose you have 2 students and 3 quiz scores:

$$
S = \begin{bmatrix}
80 & 90 & 70 \\
60 & 75 & 85
\end{bmatrix}
$$

Shape is `(2, 3)`.

- Mean per student (axis=1):  
  student 1 = (80+90+70)/3 = 80  
  student 2 = (60+75+85)/3 = 73.33

- Mean per quiz (axis=0):  
  quiz 1 = (80+60)/2 = 70  
  quiz 2 = (90+75)/2 = 82.5  
  quiz 3 = (70+85)/2 = 77.5

Adding a curve of `+5` points to every score uses broadcasting: scalar `5` added to shape `(2,3)`.

## Code example

Run: `python modules/01_python_for_ai/notebooks/01_numpy_basics.py`

```python
import numpy as np

# Create arrays
a = np.array([1, 2, 3])                 # 1D vector
m = np.array([[80, 90, 70],             # 2D matrix
              [60, 75, 85]], dtype=float)

print("a shape:", a.shape, "dtype:", a.dtype)
print("m shape:", m.shape, "dtype:", m.dtype)

# Indexing and slicing
print("m[0, 1] =", m[0, 1])             # row 0, col 1 -> 90
print("first row:", m[0])                # [80, 90, 70]
print("quiz 2 column:", m[:, 1])         # [90, 75]

# Vectorized operations (no Python loop)
curved = m + 5                           # broadcasting scalar
print("curved:\n", curved)

# Aggregations
print("overall mean:", m.mean())
print("mean per student (axis=1):", m.mean(axis=1))
print("mean per quiz (axis=0):", m.mean(axis=0))

# Broadcasting with a vector
weights = np.array([0.2, 0.3, 0.5])      # shape (3,)
weighted = m * weights                    # (2,3) * (3,) -> (2,3)
print("weighted scores:\n", weighted)
print("final score per student:", weighted.sum(axis=1))

# Reshaping
v = np.arange(6)                          # [0,1,2,3,4,5]
print("reshaped to (2,3):\n", v.reshape(2, 3))
```

## Common mistakes and pitfalls

- **Shape confusion**: `(3,)` (1D) is not the same as `(3,1)` or `(1,3)`. This matters in ML math.
- **Unintended integer dtype**: `np.array([1,2,3])` is int; division may surprise you in older code patterns. Use `dtype=float` when needed.
- **Wrong axis**: `axis=0` vs `axis=1` is a common bug. Remember: axis 0 collapses rows.
- **Copy vs view**: slices can be views; modifying them may modify original. Use `.copy()` when needed.
- **Broadcasting hiding bugs**: wrong shapes may still broadcast unexpectedly. Always print shapes.

## Practice

See [exercises/01_exercises.md](../exercises/01_exercises.md) — Lesson 1.

- 🟢 Create a `(3, 4)` array and compute row/column means.
- 🟡 Use broadcasting to normalize each column (subtract mean, divide by std).
- 🔴 Explain why `(3,)` and `(3,1)` behave differently in matrix multiplication.

## Recap

- NumPy arrays store typed, multi-dimensional numeric data.
- Shape and axis are the core mental model.
- Broadcasting applies operations across compatible shapes without loops.
- Always inspect `shape` and `dtype` when debugging.

### Self-check questions

1. What is the shape of a 2D array with 5 rows and 2 columns?
2. If `m` is shape `(2,3)`, what does `m.mean(axis=0)` return?
3. When are two dimensions compatible for broadcasting?

## Further reading

- NumPy quickstart: https://numpy.org/doc/stable/user/quickstart.html
- NumPy broadcasting: https://numpy.org/doc/stable/user/basics.broadcasting.html
- NumPy indexing: https://numpy.org/doc/stable/user/basics.indexing.html
