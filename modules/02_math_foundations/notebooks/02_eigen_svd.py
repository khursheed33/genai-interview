"""Eigenvalues and SVD demo."""

import numpy as np

A = np.array([[3.0, 1.0], [0.0, 2.0]])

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
M = np.array([[3.0, 0.0], [0.0, 1.0], [0.0, 0.0]])  # 3x2 matrix
U, s, Vt = np.linalg.svd(M, full_matrices=False)
print("U shape:", U.shape)
print("singular values:", s)
print("Vt shape:", Vt.shape)

# Reconstruct
Sigma = np.diag(s)
M_recon = U @ Sigma @ Vt
print("reconstruction close:", np.allclose(M, M_recon))

# Low-rank approximation example
B = np.array([[1.0, 2.0, 3.0], [2.0, 4.0, 6.0], [3.0, 6.0, 9.0]])  # rank 1
U2, s2, Vt2 = np.linalg.svd(B, full_matrices=False)
print("singular values of B:", s2)
