# Lesson 06 — Clustering

## Why it matters

Often data has no labels, but you still want structure: customer segments, document groups, anomaly groups. Clustering finds groups without supervision and is useful for exploration and feature creation.

## Prerequisites

- [Lesson 01 — ML Landscape](01_ml_landscape.md)
- [Module 2: Vectors & norms](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Clustering**: Grouping similar data points without labels.
- **K-means**: An algorithm that assigns points to `k` clusters and updates cluster centers.
- **Centroid**: The center (mean) of a cluster.
- **Inertia**: Sum of squared distances to assigned centroids; used by K-means.
- **Hierarchical clustering**: Builds a tree of clusters by merging or splitting.
- **DBSCAN**: Density-based clustering that can find irregular shapes and noise points.
- **Noise point**: A point not assigned to a dense cluster (DBSCAN).
- **Silhouette score**: A metric for cluster quality (−1 to 1; higher is better).
- **Elbow method**: Choosing `k` by looking for diminishing returns in inertia.

## Intuition

Clustering is like organizing a messy room without labels: put similar items together.

- K-means: choose `k` spots, assign items to nearest spot, move spots to the middle, repeat.
- DBSCAN: find dense neighborhoods; sparse points are noise.

```text
K-means steps:
1. place k centers
2. assign each point to nearest center
3. move centers to cluster means
4. repeat until stable
```

## Formal explanation

### K-means objective
Minimize inertia:
$$
\sum_{i=1}^{n}\lVert x_i - \mu_{c_i}\rVert^2
$$
where $\mu_{c_i}$ is the centroid of the assigned cluster.

### Algorithm (Lloyd's)
1. Initialize $k$ centroids.
2. Assignment step: $c_i = \arg\min_j \lVert x_i-\mu_j\rVert^2$.
3. Update step: $\mu_j = \text{mean}(x_i : c_i=j)$.
4. Repeat until assignments don't change.

### DBSCAN ideas
Parameters:
- `eps`: neighborhood radius
- `min_samples`: minimum points to form dense region

Labels: core points, border points, noise.

## Worked example

1D points `[1,2,3,10,11,12]` with $k=2$.
Initial centers `[2, 11]`:
- Assign: 1,2,3 -> center 2; 10,11,12 -> center 11.
- Update means: (1+2+3)/3=2; (10+11+12)/3=11.
Stable. Inertia = (1-2)^2+0^2+(3-2)^2 + (10-11)^2+0+... = 4.

This found two natural groups.

## Code example

Run: `python modules/03_classical_ml/notebooks/06_clustering.py`

```python
import numpy as np
from sklearn.datasets import make_blobs, make_moons
from sklearn.cluster import KMeans, DBSCAN
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# Blob data (K-means works well)
X, y_true = make_blobs(n_samples=300, centers=3, cluster_std=0.8, random_state=42)
X = StandardScaler().fit_transform(X)

km = KMeans(n_clusters=3, n_init=10, random_state=42)
labels = km.fit_predict(X)
print("KMeans silhouette:", silhouette_score(X, labels))
print("centroids:\n", km.cluster_centers_)

# Elbow method (inertia vs k)
inertias = []
for k in range(2, 8):
    m = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    inertias.append(m.inertia_)
print("inertias:", [round(v,2) for v in inertias])

# Moon data (DBSCAN handles shape better than KMeans)
Xm, ym = make_moons(n_samples=300, noise=0.05, random_state=42)
db = DBSCAN(eps=0.3, min_samples=5)
db_labels = db.fit_predict(Xm)
n_clusters = len(set(db_labels)) - (1 if -1 in db_labels else 0)
n_noise = (db_labels == -1).sum()
print("DBSCAN clusters:", n_clusters, "noise points:", n_noise)
```

## Common mistakes and pitfalls

- **Choosing k blindly**: use domain knowledge + diagnostics.
- **Not scaling features**: distance metrics are scale-sensitive.
- **Assuming clusters exist**: algorithms always return groups, even in uniform noise.
- **Evaluating with labels when labels weren't used**: okay only if ground truth exists for validation.
- **K-means assumes round-ish clusters**: DBSCAN/hierarchical may be better for odd shapes.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 6.

- 🟢 Run K-means on blobs with k=2,3,4; print inertia.
- 🟡 Compute silhouette for k=2..6 and choose best k.
- 🔴 Compare KMeans vs DBSCAN on moon-shaped data.

## Recap

- Clustering finds groups without labels.
- K-means minimizes distance to centroids; scale matters.
- DBSCAN finds dense regions and noise; handles irregular shapes.
- Validate clusters with metrics and domain sense.

### Self-check questions

1. What does K-means minimize?
2. What is a noise point in DBSCAN?
3. Why should you scale features before clustering?

## Further reading

- scikit-learn clustering docs: https://scikit-learn.org/stable/modules/clustering.html
- Ester et al., "A Density-Based Algorithm for Discovering Clusters" (1996)
