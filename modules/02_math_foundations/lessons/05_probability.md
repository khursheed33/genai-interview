# Lesson 05 — Probability

## Why it matters

ML models make predictions under uncertainty. Probability gives us the language to quantify uncertainty, model randomness, and reason from evidence. Concepts like Bayes' rule, distributions, and expected value show up in classification, generative models, and evaluation.

## Prerequisites

- [Module 1: NumPy Fundamentals](../../01_python_for_ai/lessons/01_numpy_fundamentals.md)

## Key terms

- **Probability**: A number between 0 and 1 describing how likely an event is.
- **Random variable**: A variable whose value depends on chance (e.g., outcome of a dice roll).
- **Event**: A set of outcomes (e.g., "dice roll is even").
- **Distribution**: A function/rule describing probabilities of possible values of a random variable.
- **Bernoulli distribution**: A distribution for a binary outcome (0/1) with success probability $p$.
- **Categorical distribution**: A distribution over $k$ possible classes with probabilities summing to 1.
- **Gaussian (Normal) distribution**: A bell-shaped continuous distribution defined by mean and variance.
- **Expected value (mean)**: The average value you would get over many repetitions.
- **Variance**: A measure of how spread out values are around the mean.
- **Conditional probability**: Probability of event A given event B happened, $P(A|B)$.
- **Bayes' rule**: A formula for updating beliefs given new evidence.

## Intuition

Probability is a way to reason when you don't know the answer for sure.

- Weather forecast: 70% chance of rain means rain is likely, not guaranteed.
- Spam filter: given the words in an email, what's the probability it's spam?

Bayes' rule is "belief updating":
```text
prior belief + new evidence -> updated belief
```

## Formal explanation

### Basic rules
- $0 \le P(A) \le 1$
- $P(\Omega)=1$ (something in the sample space happens)
- If $A$ and $B$ disjoint: $P(A \cup B)=P(A)+P(B)$

### Conditional probability
$$
P(A|B)=\frac{P(A \cap B)}{P(B)}, \quad P(B)>0
$$

### Bayes' rule
$$
P(A|B)=\frac{P(B|A)P(A)}{P(B)}
$$

Where:
- $P(A)$ = prior (belief before evidence)
- $P(B|A)$ = likelihood (how likely evidence is if A is true)
- $P(A|B)$ = posterior (updated belief after evidence)

### Expected value and variance
Discrete random variable $X$:
$$
\mathbb{E}[X]=\sum_x x P(X=x)
$$
$$
\mathrm{Var}(X)=\mathbb{E}[(X-\mathbb{E}[X])^2]=\mathbb{E}[X^2]-(\mathbb{E}[X])^2
$$

### Common distributions

| Distribution | Use case | Key params |
|---|---|---|
| Bernoulli($p$) | coin flip / binary label | $p$ |
| Categorical($p_1..p_k$) | multiclass label | class probs |
| Gaussian($\mu,\sigma^2$) | continuous noise/measurements | mean, variance |

Gaussian PDF:
$$
\mathcal{N}(x;\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}
$$

## Worked example

### Bayes' rule (medical-style test)

- 1% of people have a disease: $P(D)=0.01$
- Test is 95% sensitive: $P(+|D)=0.95$
- Test has 5% false positive rate: $P(+|\neg D)=0.05$

What is $P(D|+)$ (probability of disease given positive test)?

First compute $P(+)$:
$$
P(+) = P(+|D)P(D) + P(+|\neg D)P(\neg D)
$$
$$
P(+) = 0.95*0.01 + 0.05*0.99 = 0.0095 + 0.0495 = 0.059
$$

Now Bayes:
$$
P(D|+) = \frac{0.95*0.01}{0.059} = \frac{0.0095}{0.059} \approx 0.161
$$

So even with a positive test, probability is only ~16.1% because the disease is rare (low prior). This is a classic base-rate intuition.

### Expected value
Fair die $X \in \{1..6\}$:
$$
\mathbb{E}[X]=\frac{1+2+3+4+5+6}{6}=3.5
$$

## Code example

Run: `python modules/02_math_foundations/notebooks/05_probability.py`

```python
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
samples = rng.binomial(n=1, p=0.3, size=10000)
print("Bernoulli sample mean (should be ~0.3):", samples.mean())

# Gaussian samples
gauss = rng.normal(loc=0.0, scale=1.0, size=10000)
print("Gaussian mean ~", gauss.mean())
print("Gaussian std ~", gauss.std())
```

## Common mistakes and pitfalls

- **Ignoring base rates**: leads to wrong interpretations (like the medical test example).
- **Confusing $P(A|B)$ and $P(B|A)$**: these are generally different.
- **Assuming independence without justification**: many ML features are correlated.
- **Thinking probability 0.7 means certainty**: it means 30% of the time it won't happen.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 5.

- 🟢 Compute expected value of a biased coin payoff.
- 🟡 Apply Bayes' rule to a spam-filter example.
- 🔴 Simulate 10,000 Bernoulli samples and compare empirical mean to $p$.

## Recap

- Probability quantifies uncertainty.
- Conditional probability and Bayes' rule update beliefs with evidence.
- Expected value/variance summarize distributions.
- Common ML distributions: Bernoulli, categorical, Gaussian.

### Self-check questions

1. What is the difference between prior and posterior in Bayes' rule?
2. Why can a positive test still mean low disease probability?
3. What does variance measure?

## Further reading

- Blitzstein & Hwang, *Introduction to Probability*: https://projects.iq.harvard.edu/stat110/home
- 3Blue1Brown, Bayes theorem: https://www.youtube.com/watch?v=HZGCoVF3YvM
- Khan Academy probability: https://www.khanacademy.org/math/statistics-probability/probability-library
