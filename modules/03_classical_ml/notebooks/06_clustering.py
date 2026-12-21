"""Clustering demo."""

from sklearn.cluster import DBSCAN, KMeans
from sklearn.datasets import make_blobs, make_moons
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

# Blob data (K-means works well)
X, _ = make_blobs(n_samples=300, centers=3, cluster_std=0.8, random_state=42)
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
print("inertias:", [round(v, 2) for v in inertias])

# Moon data (DBSCAN handles shape better than KMeans)
Xm, _ = make_moons(n_samples=300, noise=0.05, random_state=42)
db = DBSCAN(eps=0.3, min_samples=5)
db_labels = db.fit_predict(Xm)
n_clusters = len(set(db_labels)) - (1 if -1 in db_labels else 0)
n_noise = (db_labels == -1).sum()
print("DBSCAN clusters:", n_clusters, "noise points:", n_noise)
