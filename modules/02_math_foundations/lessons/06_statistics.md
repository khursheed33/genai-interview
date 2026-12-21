# Lesson 06 — Statistics

## Why it matters

Machine learning uses data samples to make decisions. Statistics helps you summarize data, quantify uncertainty, and decide whether an observed effect is real or just noise. This is essential for A/B tests, model evaluation, and experiment analysis.

## Prerequisites

- [Lesson 05 — Probability](05_probability.md)

## Key terms

- **Population**: The full group you care about (all users, all emails).
- **Sample**: A subset of the population that you actually observe.
- **Statistic**: A number computed from a sample (e.g., sample mean).
- **Parameter**: A true (usually unknown) value describing a population (e.g., true mean).
- **Mean**: The average value.
- **Median**: The middle value when data is sorted.
- **Standard deviation (std)**: A measure of spread around the mean.
- **Confidence interval (CI)**: A range of plausible values for a population parameter, based on a sample.
- **Hypothesis test**: A procedure to assess whether data provides enough evidence against a default assumption.
- **Null hypothesis ($H_0$)**: The default assumption (often "no effect" or "no difference").
- **Alternative hypothesis ($H_1$)**: The claim you want evidence for.
- **p-value**: The probability of observing a result at least as extreme as yours if $H_0$ were true.
- **Correlation**: A measure of linear relationship between two variables.
- **Causation**: A relationship where one variable directly affects another.

## Intuition

If you flip a coin 10 times and get 7 heads, is the coin biased or just luck? Statistics gives tools to answer this carefully.

- **Descriptive statistics**: summarize what you saw.
- **Inferential statistics**: make a cautious claim about the larger population.

```text
Population (unknown truth)
      |
   sampling
      v
Sample (observed data) -> statistic -> inference about population
```

## Formal explanation

### Sample mean and standard deviation
For sample $x_1, ..., x_n$:

$$
\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i
$$

$$
s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2}
$$

The $n-1$ (Bessel's correction) gives an unbiased estimate of population variance.

### Confidence interval (intuition + common form)
A 95% CI for a mean (large-sample approximation):

$$
\bar{x} \pm 1.96 \cdot \frac{s}{\sqrt{n}}
$$

Interpretation: if we repeated sampling many times, 95% of such intervals would contain the true mean. (It does **not** mean "95% probability the true mean is in this one interval" in the frequentist framing.)

### Hypothesis testing
1. State $H_0$ and $H_1$.
2. Choose significance level $\alpha$ (commonly 0.05).
3. Compute test statistic and p-value.
4. If $p < \alpha$, reject $H_0$ (evidence against $H_0$).

### Correlation (Pearson)
$$
r = \frac{\sum (x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum (x_i-\bar{x})^2}\sqrt{\sum (y_i-\bar{y})^2}}
$$

$r \in [-1, 1]$.

## Worked example

### Confidence interval
Sample of 100 model latencies (ms): $\bar{x}=120$, $s=20$.

Standard error:
$$
SE = \frac{s}{\sqrt{n}} = \frac{20}{\sqrt{100}} = 2
$$

95% CI:
$$
120 \pm 1.96 * 2 = 120 \pm 3.92 = [116.08, 123.92]
$$

We are reasonably confident the true mean latency is around 116–124 ms.

### Correlation vs causation
Ice cream sales and drowning incidents are correlated (both rise in summer). Ice cream does not cause drowning; hot weather is a confounding factor.

## Code example

Run: `python modules/02_math_foundations/notebooks/06_statistics.py`

```python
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
```

## Common mistakes and pitfalls

- **P-value misunderstanding**: p-value is not "probability $H_0$ is true".
- **Confusing statistical and practical significance**: tiny effects can be statistically significant with large $n$.
- **Correlation implies causation**: no. Look for confounders.
- **Small sample overconfidence**: wide uncertainty, unstable estimates.
- **Multiple testing**: testing many hypotheses increases false positives.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 6.

- 🟢 Compute mean, median, std for a small dataset.
- 🟡 Compute a 95% confidence interval by hand.
- 🔴 Explain a scenario where correlation is not causation.

## Recap

- Statistics uses samples to infer population properties.
- Confidence intervals express uncertainty around estimates.
- Hypothesis tests quantify evidence against a null hypothesis.
- Correlation is not causation.

### Self-check questions

1. What does a 95% confidence interval represent?
2. What does a small p-value indicate?
3. Why is $n-1$ used in sample standard deviation?

## Further reading

- Khan Academy statistics: https://www.khanacademy.org/math/statistics-probability
- SciPy stats tutorial: https://docs.scipy.org/doc/scipy/tutorial/stats.html
- "Statistics Done Wrong" (common pitfalls): https://www.statisticsdonewrong.com/
