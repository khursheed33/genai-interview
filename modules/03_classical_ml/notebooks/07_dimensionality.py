"""Dimensionality reduction demo."""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

data = load_digits()
X, y = data.data, data.target  # 64 features (8x8 images)

# Pipeline: scale then PCA (avoids leakage when used inside CV)
pipe = make_pipeline(StandardScaler(), PCA(n_components=2, random_state=42))
X_2d = pipe.fit_transform(X)
print("2D shape:", X_2d.shape)

# Inspect explained variance (fit on all here only for illustration)
pca_all = PCA().fit(StandardScaler().fit_transform(X))
cum = np.cumsum(pca_all.explained_variance_ratio_)
print("components for 90% variance:", np.searchsorted(cum, 0.90) + 1)

# Plot PCA projection colored by digit
plt.figure(figsize=(6, 5))
plt.scatter(X_2d[:, 0], X_2d[:, 1], c=y, cmap="tab10", s=10)
plt.title("Digits projected with PCA")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.tight_layout()
plt.savefig("pca_digits.png", dpi=150)
plt.close()

# PCA before clustering can help
km = KMeans(n_clusters=10, n_init=10, random_state=42).fit_predict(X_2d)
print("cluster sizes:", np.bincount(km))
