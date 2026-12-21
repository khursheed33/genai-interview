# Lesson 07 — Dimensionality Reduction (PCA, t-SNE, UMAP)

## Why it matters

Many datasets have dozens or thousands of features. Dimensionality reduction compresses data, removes redundancy, and can reveal structure visually. It can also cause leakage if done wrong.

## Prerequisites

- [Module 2: Eigenvalues & SVD](../../02_math_foundations/lessons/02_linear_algebra_eigen_svd.md)
- [Lesson 06 — Clustering](06_clustering.md)

## Key terms

- **Dimensionality reduction**: Transforming high-dimensional data into fewer dimensions while preserving important structure.
- **PCA (Principal Component Analysis)**: A linear method that finds directions of maximum variance.
- **Principal component**: A direction capturing variance; components are orthogonal.
- **Explained variance**: Fraction of total variance captured by a component.
- **t-SNE**: A nonlinear method for visualizing high-dimensional data in 2D/3D, preserving local neighborhoods.
- **UMAP**: A nonlinear method similar in purpose to t-SNE, often faster and better at preserving some global structure.
- **Leakage**: Using information from test data while fitting a transformation.
- **Manifold**: A lower-dimensional structure embedded in higher-dimensional space.

## Intuition

PCA rotates the data so the most informative directions become axes. Then you drop axes with little variance.

t-SNE/UMAP are like making a map: nearby points in high-dimensional space stay nearby on the 2D map, but distances between far-apart clusters are less meaningful.

```text
High-dimensional data -> PCA (linear) -> 2D projection
                       -> t-SNE/UMAP (nonlinear) -> 2D visualization
```

## Formal explanation

### PCA
1. Center the data (subtract column means).
2. Compute covariance matrix $C = \frac{1}{n-1}X^TX$ or use SVD.
3. Find eigenvectors of $C$ (principal components) and eigenvalues (variance).
4. Sort by eigenvalue and keep top $k$.
5. Project: $Z = X_k V_k$.

### Choosing components
Explained variance ratio:
$$
\frac{\lambda_i}{\sum_j \lambda_j}
$$
Keep enough components to reach e.g. 90–95% cumulative variance.

### t-SNE/UMAP
- Build neighborhood graph in high-dimensional space.
- Optimize a low-dimensional layout to preserve neighborhoods.
- Hyperparameters (perplexity, n_neighbors, min_dist) strongly affect appearance.

## Worked example

2D points: `[1,1], [2,2], [3,3], [4,4]` lie on a line.
- The first principal component is direction `[1,1]` (normalized `[0.707,0.707]`).
- Variance along this line is high; variance perpendicular is ~0.
- PCA to 1D keeps that line and discards the perpendicular direction.

## Code example

Run: `python modules/03_classical_ml/notebooks/07_dimensionality.py`

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.cluster import KMeans

data = load_digits()
X, y = data.data, data.target  # 64 features (8x8 images)

# Pipeline: scale then PCA (avoids leakage when used inside CV)
pipe = make_pipeline(StandardScaler(), PCA(n_components=2, random_state=42))
X_2d = pipe.fit_transform(X)
print("2D shape:", X_2d.shape)

pca_full = make_pipeline(StandardScaler(), PCA().fit(X)) if False else None
# Inspect explained variance (fit on all here only for illustration)
pca_all = PCA().fit(StandardScaler().fit_transform(X))
cum = np.cumsum(pca_all.explained_variance_ratio_)
print("components for 90% variance:", np.searchsorted(cum, 0.90) + 1)

# Plot PCA projection colored by digit
plt.figure(figsize=(6,5))
plt.scatter(X_2d[:,0], X_2d[:,1], c=y, cmap="tab10", s=10)
plt.title("Digits projected with PCA")
plt.xlabel("PC1"); plt.ylabel("PC2")
plt.tight_layout()
plt.savefig("pca_digits.png", dpi=150)
plt.close()

# PCA before clustering can help
km = KMeans(n_clusters=10, n_init=10, random_state=42).fit_predict(X_2d)
print("cluster sizes:", np.bincount(km))
```

t-SNE/UMAP can be run similarly with `sklearn.manifold.TSNE` or the `umap-learn` package (optional). For the roadmap, PCA is enough to master the core idea; use t-SNE/UMAP for visualization after you understand PCA.

## Common mistakes and pitfalls

- **Fitting PCA on full data before splitting**: leakage. Fit inside a pipeline/CV.
- **Interpreting t-SNE distances globally**: local neighborhoods are reliable; global spacing less so.
- **Not scaling before PCA**: high-variance features dominate.
- **Using PCA blindly for classification**: variance doesn't always equal predictive information.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 7.

- 🟢 Compute PCA to 2D on iris and plot.
- 🟡 Find components needed for 95% variance on digits.
- 🔴 Explain when PCA helps and when it hurts a classifier.

## Recap

- PCA is linear and maximizes variance.
- t-SNE/UMAP are nonlinear visualization tools.
- Scale features and avoid leakage.
- Use explained variance to choose components.

### Self-check questions

1. What does a principal component represent?
2. Why does PCA need centered data?
3. Why shouldn't you trust global distances in t-SNE?

## Further reading

- scikit-learn PCA docs: https://scikit-learn.org/stable/modules/decomposition.html#pca
- scikit-learn t-SNE docs: https://scikit-learn.org/stable/modules/manifold.html#t-sne
- UMAP paper: https://arxiv.org/abs/1802.03426
