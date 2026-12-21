# Lesson 01 — Linear Algebra: Vectors & Matrices

## Why it matters

Machine learning represents data, parameters, and predictions as vectors and matrices. Linear algebra is the language of how models transform inputs into outputs. If you understand dot products and matrix multiplication, neural networks become much less mysterious.

## Prerequisites

- [Module 1: NumPy Fundamentals](../../01_python_for_ai/lessons/01_numpy_fundamentals.md)

## Key terms

- **Scalar**: A single number (e.g., `3.14`, `-2`).
- **Vector**: An ordered list of numbers, often representing a point or direction (e.g., `[2, 5]`).
- **Matrix**: A 2D rectangular array of numbers (rows and columns).
- **Tensor**: A generalization of scalars/vectors/matrices to any number of dimensions (0D scalar, 1D vector, 2D matrix, etc.).
- **Dimension**: The number of values in a vector, or an axis in an array.
- **Dot product**: An operation that multiplies matching elements of two vectors and sums them; measures similarity/projection.
- **Matrix multiplication**: An operation combining rows of the left matrix with columns of the right matrix to produce a new matrix.
- **Transpose**: Flipping a matrix over its diagonal so rows become columns (`A^T`).
- **Norm**: A measure of a vector's size/length (e.g., L2 norm).
- **Linear transformation**: A function that maps vectors to vectors using matrix multiplication (preserves addition and scaling).

## Intuition

- A **vector** can be an arrow: direction + magnitude.
- A **matrix** can be a machine that transforms arrows (rotate, stretch, project).

In ML:
- a data point is a vector of features: `[age, income, years_experience]`
- model weights are a matrix/vector
- prediction is often a dot product: `w · x + b`

```text
Features x = [2, 3]      Weights w = [0.5, 1.0]
Dot product w·x = 0.5*2 + 1.0*3 = 4.0  (a weighted score)
```

## Formal explanation

### Vectors
A vector $\mathbf{x} \in \mathbb{R}^n$ has $n$ real components:
$$
\mathbf{x} = \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}
$$

### Dot product
For $\mathbf{x}, \mathbf{w} \in \mathbb{R}^n$:
$$
\mathbf{w} \cdot \mathbf{x} = \sum_{i=1}^{n} w_i x_i
$$

Geometric meaning:
$$
\mathbf{w} \cdot \mathbf{x} = \lVert \mathbf{w} \rVert \lVert \mathbf{x} \rVert \cos(\theta)
$$
where $\theta$ is the angle between vectors. If dot product is large positive, vectors point in similar directions.

### Norm (L2)
$$
\lVert \mathbf{x} \rVert_2 = \sqrt{\sum_{i=1}^{n} x_i^2}
$$

### Matrix multiplication
If $A$ is $(m \times n)$ and $B$ is $(n \times p)$, then $C = AB$ is $(m \times p)$:
$$
C_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj}
$$

Inner dimensions must match: $(m \times n)(n \times p)$ is valid.

### Transpose
$$
(A^T)_{ij} = A_{ji}
$$

## Worked example

Let
$$
\mathbf{w}=\begin{bmatrix}2\\ -1\\ 0.5\end{bmatrix}, \quad
\mathbf{x}=\begin{bmatrix}3\\ 4\\ 10\end{bmatrix}
$$

Dot product:
$$
\mathbf{w}\cdot\mathbf{x} = 2*3 + (-1)*4 + 0.5*10 = 6 - 4 + 5 = 7
$$

L2 norm of $\mathbf{x}$:
$$
\lVert \mathbf{x} \rVert_2 = \sqrt{3^2 + 4^2 + 10^2} = \sqrt{9 + 16 + 100} = \sqrt{125} \approx 11.1803
$$

Matrix multiply:
$$
A=\begin{bmatrix}1&2\\3&4\end{bmatrix},\;
B=\begin{bmatrix}5&6\\7&8\end{bmatrix}
$$
$$
AB=\begin{bmatrix}
1*5+2*7 & 1*6+2*8\\
3*5+4*7 & 3*6+4*8
\end{bmatrix}=
\begin{bmatrix}
19 & 22\\
43 & 50
\end{bmatrix}
$$

## Code example

Run: `python modules/02_math_foundations/notebooks/01_vectors_matrices.py`

```python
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
```

## Common mistakes and pitfalls

- **Shape mismatch**: matrix multiply requires inner dimensions to match.
- **Confusing elementwise `*` with matrix multiply `@`**: in NumPy, `A*B` is elementwise; `A@B` is matrix multiplication.
- **Ignoring vector orientation**: 1D `(n,)` arrays can be ambiguous; use `(n,1)` or `(1,n)` when needed.
- **Assuming dot product means "same"**: it measures alignment scaled by magnitudes; cosine similarity normalizes magnitude.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 1.

- 🟢 Compute a dot product and L2 norm by hand, then verify in NumPy.
- 🟡 Multiply two matrices by hand and verify with `@`.
- 🔴 Given feature/weight vectors, compute a linear score and explain which feature contributed most.

## Recap

- Vectors/matrices/tensors represent ML data and parameters.
- Dot product combines features and weights into a score.
- Matrix multiplication composes linear transformations.
- Shape discipline prevents most linear algebra bugs.

### Self-check questions

1. What is the dot product of `[1,2,3]` and `[4,5,6]`?
2. When is `A @ B` valid?
3. What is the difference between `A * B` and `A @ B` in NumPy?

## Further reading

- 3Blue1Brown, Essence of Linear Algebra: https://www.3blue1brown.com/topics/linear-algebra
- NumPy linear algebra: https://numpy.org/doc/stable/reference/routines.linalg.html
- Goodfellow et al., *Deep Learning*, Chapter 2 (Linear Algebra): https://www.deeplearningbook.org/contents/linear_algebra.html
