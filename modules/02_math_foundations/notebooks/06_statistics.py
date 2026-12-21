"""Statistics demo."""

import numpy as np
from scipy import stats

rng = np.random.default_rng(42)

# Sample data
sample = rng.normal(loc=120, scale=20, size=100)

mean = sample.mean()
std = sample.std(ddof=1)
n = len(sample)
se = std / np.sqrt(n)
ci_low = mean - 1.96 * se
ci_high = mean + 1.96 * se

print("mean:", mean)
print("std:", std)
print("95% CI:", (ci_low, ci_high))

# Hypothesis test: is mean different from 125?
# H0: mean = 125
t_stat, p_value = stats.ttest_1samp(sample, popmean=125)
print("t-stat:", t_stat)
print("p-value:", p_value)
print("reject H0 at alpha=0.05?", p_value < 0.05)

# Correlation
x = np.arange(1, 21, dtype=float)
y = 2 * x + rng.normal(0, 2, size=len(x))
r = np.corrcoef(x, y)[0, 1]
print("correlation:", r)
