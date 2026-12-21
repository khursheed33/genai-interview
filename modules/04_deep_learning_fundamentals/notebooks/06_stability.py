"""Initialization, BatchNorm, dropout, and gradient clipping intuition."""

import numpy as np

rng = np.random.default_rng(0)

n_in = 256
xavier_std = np.sqrt(2 / (n_in + 64))
he_std = np.sqrt(2 / n_in)
print("xavier-ish std:", round(xavier_std, 4), "he std:", round(he_std, 4))

x = np.ones(5)
for _ in range(10):
    x = x * 0.1
print("after 10 small multiplications:", x)

batch = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
mu = batch.mean(axis=0)
var = batch.var(axis=0)
bn = (batch - mu) / np.sqrt(var + 1e-5)
print("BN mean ~", bn.mean(axis=0), "std ~", bn.std(axis=0))

h = np.array([1.0, 2.0, 3.0, 4.0])
mask = rng.random(4) > 0.5
print("dropout mask:", mask, "output:", h * mask / 0.5)

g = np.array([10.0, -20.0])
clip = 5.0
norm = np.linalg.norm(g)
if norm > clip:
    g = g * clip / norm
print("clipped gradient:", g, "norm:", round(np.linalg.norm(g), 4))
