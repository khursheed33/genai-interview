"""Information theory demo."""


def entropy(p):
    import numpy as np

    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return -np.sum(p * np.log2(p))


def cross_entropy(p, q):
    import numpy as np

    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    eps = 1e-12
    return -np.sum(p * np.log2(q + eps))


def kl_divergence(p, q):
    import numpy as np

    p = np.asarray(p, dtype=float)
    q = np.asarray(q, dtype=float)
    eps = 1e-12
    mask = p > 0
    return np.sum(p[mask] * np.log2((p[mask] + eps) / (q[mask] + eps)))


import numpy as np

P = [0.5, 0.5]
Q = [0.9, 0.1]
print("H(P):", entropy(P))
print("H(P,Q):", cross_entropy(P, Q))
print("D_KL(P||Q):", kl_divergence(P, Q))

# Classification-style cross-entropy (one-hot true label)
true_label = np.array([1.0, 0.0, 0.0])
pred_good = np.array([0.8, 0.15, 0.05])
pred_bad = np.array([0.2, 0.7, 0.1])
print("CE good pred:", cross_entropy(true_label, pred_good))
print("CE bad pred:", cross_entropy(true_label, pred_bad))

# Perplexity (using natural log cross-entropy)
ce_nats = -np.sum(true_label * np.log(pred_good + 1e-12))
print("Perplexity:", np.exp(ce_nats))
