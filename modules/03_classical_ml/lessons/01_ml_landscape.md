# Lesson 01 — ML Landscape

## Why it matters

Before choosing an algorithm, you must identify the problem type and how success is measured. Many failed ML projects fail because the wrong question was framed, not because the model was bad.

## Prerequisites

- [Module 1: EDA](../../01_python_for_ai/lessons/05_exploratory_data_analysis.md)
- [Module 2: Probability & Statistics](../../02_math_foundations/lessons/05_probability.md)

## Key terms

- **Machine learning (ML)**: Building systems that learn patterns from data instead of being explicitly programmed with every rule.
- **Supervised learning**: Learning from labeled examples (inputs + known outputs).
- **Unsupervised learning**: Finding structure in data without labels.
- **Reinforcement learning (RL)**: Learning to take actions to maximize reward through interaction.
- **Feature**: An input variable used by a model.
- **Label/Target**: The output variable to predict in supervised learning.
- **Classification**: Predicting a category (e.g., spam/not spam).
- **Regression**: Predicting a number (e.g., price).
- **Training set**: Data used to fit the model.
- **Validation set**: Data used to tune choices during development.
- **Test set**: Held-out data used for final evaluation.
- **Data leakage**: Using information unavailable at prediction time during training, causing overly optimistic results.

## Intuition

ML is like teaching a student:
- **Supervised**: give questions + answer key.
- **Unsupervised**: give a library of books and ask to organize it.
- **RL**: let an agent try actions and get rewards/penalties.

A fair exam requires questions the student hasn't memorized. That's why we hold out test data.

```text
Labeled data -> split -> train (learn) / validation (tune) / test (final)
```

## Formal explanation

### Problem framing checklist
1. What decision will the model support?
2. What is the input at prediction time?
3. What is the output: class, number, ranking, cluster?
4. What metric reflects real value?
5. What data is legitimately available then?

### Split ratios
Common splits: 70/15/15 or 80/20 (train/test), with cross-validation on train.

### Leakage examples
- Including a feature computed using the label.
- Scaling using the full dataset before splitting.
- Random splitting time-series data, allowing future info into training.

## Worked example

Problem: predict whether a customer will churn next month.
- Features known **now**: tenure, monthly_charges, support_tickets_last_30d.
- Label: churned_next_month.
- Type: supervised binary classification.
- Metric: recall/F1 if churn is rare and costly to miss.
- Leakage risk: including `cancellation_reason` (only known after churn).

## Code example

Run: `python modules/03_classical_ml/notebooks/01_splits.py`

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

# Load a small built-in classification dataset
data = load_iris()
X, y = data.data, data.target

# First split: train + temp (holdout)
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.30, random_state=42, stratify=y
)

# Second split: validation + test
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.50, random_state=42, stratify=y_temp
)

print("train:", X_train.shape)
print("val:", X_val.shape)
print("test:", X_test.shape)
print("class proportions train:", [round((y_train==i).mean(),2) for i in range(3)])
```

`stratify=y` keeps class proportions similar across splits.

## Common mistakes and pitfalls

- **Training and evaluating on the same data**: measures memorization.
- **Tuning on test set**: overwrites your unbiased estimate.
- **Ignoring temporal structure**: random splits leak future information.
- **Wrong metric**: accuracy is misleading for rare classes.
- **Features unavailable at inference**: classic leakage.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 1.

- 🟢 Classify 5 scenarios as supervised/unsupervised/RL.
- 🟡 Frame a churn problem with features, label, metric, leakage risks.
- 🔴 Explain why random splitting can leak in time-series data.

## Recap

- Problem framing comes before algorithm choice.
- Supervised learning uses labels; unsupervised finds structure; RL learns via reward.
- Keep validation/test data untouched during training.
- Data leakage invalidates results.

### Self-check questions

1. Why do we need a test set?
2. When is accuracy a bad metric?
3. Give one example of leakage.

## Further reading

- scikit-learn tutorial: https://scikit-learn.org/stable/tutorial/basic/tutorial.html
- Google ML Crash Course (framing): https://developers.google.com/machine-learning/crash-course/framing/ml-framing
