"""Probability demo."""

import numpy as np

# Bayes rule
p_d = 0.01
p_pos_given_d = 0.95
p_pos_given_not_d = 0.05
p_not_d = 1 - p_d

p_pos = p_pos_given_d * p_d + p_pos_given_not_d * p_not_d
p_d_given_pos = (p_pos_given_d * p_d) / p_pos
print("P(+):", p_pos)
print("P(D|+):", p_d_given_pos)

# Expected value and variance of a fair die
values = np.array([1, 2, 3, 4, 5, 6])
probs = np.ones(6) / 6
expected = np.sum(values * probs)
variance = np.sum(((values - expected) ** 2) * probs)
print("Expected value:", expected)
print("Variance:", variance)

# Bernoulli samples
rng = np.random.default_rng(42)
samples = rng.binomial(n=1, p=0.3, size=10_000)
print("Bernoulli sample mean (should be ~0.3):", samples.mean())

# Gaussian samples
gauss = rng.normal(loc=0.0, scale=1.0, size=10_000)
print("Gaussian mean ~", gauss.mean())
print("Gaussian std ~", gauss.std())
