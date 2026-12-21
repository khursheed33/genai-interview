# Lesson 02 — Linear Algebra: Eigenvalues & SVD

## Why it matters

Some matrix operations are easier to understand when you break them into simpler parts. Eigenvalues/eigenvectors reveal directions that a transformation preserves, and SVD (Singular Value Decomposition) breaks any matrix into simple components. These ideas power PCA, dimensionality reduction, embeddings, and numerical stability in ML.

## Prerequisites

- [Lesson 01 — Vectors & Matrices](01_linear_algebra_vectors_matrices.md)

## Key terms

- **Linear transformation**: A mapping that preserves vector addition and scalar multiplication; represented by a matrix.
- **Eigenvector**: A non-zero vector whose direction does not change when a matrix is applied (only scaled).
- **Eigenvalue**: The scale factor by which an eigenvector is stretched/shrunk.
- **Matrix decomposition**: Writing a matrix as a product of simpler matrices.
- **SVD (Singular Value Decomposition)**: A decomposition of any matrix into $U \Sigma V^T$.
- **Singular value**: A non-negative number in $\Sigma$ indicating how much variance/energy is captured along a direction.
- **Rank**: The number of linearly independent rows/columns; how much information a matrix carries.
- **Low-rank approximation**: Approximating a matrix using fewer singular components to compress noise/redundancy.
- **Conditioning**: How sensitive a computation is to small input changes; ill-conditioned matrices are numerically fragile.

## Intuition

A matrix can stretch space in different directions. Eigenvectors are the "special directions" that don't rotate — they only stretch/shrink.

SVD is like taking a complicated transformation and rewriting it as:
1. rotate/reflect ($V^T$)
2. scale along axes ($\Sigma$)
3. rotate/reflect again ($U$)

```text
Any matrix A  ~=  U * Sigma * V^T
                  (rotate) (stretch) (rotate)
```

This is useful because big singular values = important directions, small ones = noise/detail.

## Formal explanation

### Eigenvalues/eigenvectors
For a square matrix $A \in \mathbb{R}^{n\times n}$, an eigenvector $\mathbf{v} \neq 0$ and eigenvalue $\lambda$ satisfy:
$$
A\mathbf{v} = \lambda \mathbf{v}
$$

Not every matrix has a full real eigenbasis, but symmetric matrices do (important in ML covariance matrices).

### SVD
For any matrix $A \in \mathbb{R}^{m\times n}$:
$$
A = U \Sigma V^T
$$
- $U \in \mathbb{R}^{m\times m}$: left singular vectors (orthonormal columns)
- $\Sigma \in \mathbb{R}^{m\times n}$: diagonal-like matrix with singular values $\sigma_1 \ge \sigma_2 \ge ... \ge 0$
- $V \in \mathbb{R}^{n\times n}$: right singular vectors (orthonormal columns)

### Low-rank approximation
Using top $k$ singular values:
$$
A_k = \sum_{i=1}^{k} \sigma_i \mathbf{u}_i \mathbf{v}_i^T
$$
This is the best rank-$k$ approximation (Eckart–Young theorem) and is the basis of PCA-like compression.

## Worked example

Let
$$
A=\begin{bmatrix}3&0\\0&1\end{bmatrix}
$$

It stretches x-axis by 3 and y-axis by 1.
- For $\mathbf{v}_1=[1,0]^T$, $A\mathbf{v}_1=3\mathbf{v}_1$ so eigenvalue $\lambda_1=3$.
- For $\mathbf{v}_2=[0,1]^T$, $A\mathbf{v}_2=1\mathbf{v}_2$ so eigenvalue $\lambda_2=1$.

SVD is easy here:
$$
A = I \begin{bmatrix}3&0\\0&1\end{bmatrix} I^T
$$
Singular values are 3 and 1.

A rank-1 approximation keeps only $\sigma_1=3$:
$$
A_1 = 3 \begin{bmatrix}1\\0\end{bmatrix}\begin{bmatrix}1&0\end{bmatrix}=\begin{bmatrix}3&0\\0&0\end{bmatrix}
$$
This keeps the strongest direction.

## Code example

Run: `python modules/02_math_foundations/notebooks/02_eigen_svd.py`

```python
import numpy as np

A = np.array([[3.0, 1.0],
              [0.0, 2.0]])

# Eigen decomposition (square matrix)
eigvals, eigvecs = np.linalg.eig(A)
print("eigenvalues:", eigvals)
print("eigenvectors (columns):\n", eigvecs)

# Verify A v = lambda v for first eigenpair
v0 = eigvecs[:, 0]
lam0 = eigvals[0]
print("A@v0:", A @ v0)
print("lam0*v0:", lam0 * v0)

# SVD
M = np.array([[3.0, 0.0],
              [0.0, 1.0],
              [0.0, 0.0]])  # 3x2 matrix
U, s, Vt = np.linalg.svd(M, full_matrices=False)
print("U shape:", U.shape)
print("singular values:", s)
print("Vt shape:", Vt.shape)

# Reconstruct
Sigma = np.diag(s)
M_recon = U @ Sigma @ Vt
print("reconstruction close:", np.allclose(M, M_recon))

# Low-rank approximation example
B = np.array([[1., 2., 3.],
              [2., 4., 6.],
              [3., 6., 9.]])  # rank 1
U2, s2, Vt2 = np.linalg.svd(B, full_matrices=False)
print("singular values of B:", s2)
```

## Common mistakes and pitfalls

- **Thinking eigenvectors exist nicely for every matrix**: use SVD for general rectangular matrices.
- **Ignoring numerical precision**: use `np.allclose`, not exact `==` for floats.
- **Mixing eigenvalues and singular values**: related in special cases, but not the same thing.
- **Forgetting SVD ordering**: singular values are sorted descending by convention.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 2.

- 🟢 Verify an eigenpair for a 2x2 matrix.
- 🟡 Compute SVD of a matrix and reconstruct it.
- 🔴 Create a rank-1 matrix and confirm only one singular value is large.

## Recap

- Eigenvectors keep direction under a matrix transform; eigenvalues give scale.
- SVD factors any matrix into $U\Sigma V^T$.
- Large singular values capture important structure.
- SVD is central to PCA, compression, and numerical ML methods.

### Self-check questions

1. What equation defines an eigenvector/eigenvalue pair?
2. What do singular values represent?
3. Why is SVD more general than eigendecomposition?

## Further reading

- 3Blue1Brown, Eigenvectors and eigenvalues: https://www.youtube.com/watch?v=PFDu9oVAE-g
- Strang, *Linear Algebra and Learning from Data* (SVD chapters)
- NumPy SVD docs: https://numpy.org/doc/stable/reference/generated/numpy.linalg.svd.html
