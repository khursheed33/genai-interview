# Lesson 05 — SVM, KNN & Naive Bayes

## Why it matters

Different model families make different assumptions. SVM, KNN, and Naive Bayes are useful, fast baselines that often work well on small or medium datasets and help you understand bias-variance tradeoffs.

## Prerequisites

- [Lesson 02 — Linear Regression](02_linear_regression.md)
- [Lesson 03 — Logistic Regression](03_logistic_regression.md)
- [Module 2: Bayes' rule](../../02_math_foundations/lessons/05_probability.md)

## Key terms

- **SVM (Support Vector Machine)**: A classifier that finds a boundary maximizing the margin between classes.
- **Margin**: Distance between the decision boundary and nearest points from each class.
- **Support vectors**: Training points closest to the boundary that determine it.
- **Kernel**: A function that implicitly maps data to a higher-dimensional space to allow nonlinear boundaries.
- **KNN (K-Nearest Neighbors)**: A classifier/regressor that predicts based on the `k` closest training points.
- **Naive Bayes**: A probabilistic classifier using Bayes' rule with a "naive" conditional independence assumption.
- **Prior**: Initial class probability before seeing features.
- **Likelihood**: Probability of features given a class.
- **Posterior**: Updated class probability after seeing features.

## Intuition

- **SVM**: draw the widest safe road between two neighborhoods.
- **KNN**: ask your nearest neighbors what class they are.
- **Naive Bayes**: combine evidence from features as if independent, then pick the most likely class.

```text
SVM:    [class A] ===== margin ===== [class B]
KNN:    new point -> look at nearest 5 labeled points
NB:     posterior ∝ prior × likelihoods
```

## Formal explanation

### SVM
For linearly separable binary data, find hyperplane $w\cdot x+b=0$ maximizing margin. Margin width is $2/\lVert w\rVert$, so SVM minimizes $\lVert w\rVert^2$ subject to correct classification (soft margin allows errors).

Kernels: RBF kernel $K(x,x')=\exp(-\gamma\lVert x-x'\rVert^2)$ enables nonlinear boundaries.

### KNN
Classification: majority vote among $k$ nearest points (distance usually Euclidean).
Regression: average of neighbors' targets.
Choice of $k$: small $k$ = low bias/high variance; large $k$ = high bias/low variance.

### Naive Bayes
Posterior for class $c$:
$$
P(c|x) \propto P(c)\prod_j P(x_j|c)
$$
The "naive" assumption: features independent given class. Despite being unrealistic, it often works, especially for text.

## Worked example

### Naive Bayes (text)
Two classes: spam (prior 0.3), ham (0.7). Word "free" appears in 80% of spam, 10% of ham. An email contains "free".

Unnormalized:
- spam: $0.3*0.8=0.24$
- ham: $0.7*0.1=0.07$

Normalize: spam posterior ≈ 0.24/(0.24+0.07)=0.774. Classify as spam.

### KNN
If k=3 neighbors are classes `[spam, ham, spam]`, predict spam (2 vs 1).

## Code example

Run: `python modules/03_classical_ml/notebooks/05_svm_knn_nb.py`

```python
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

data = load_iris()
X, y = data.data, data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

models = {
    "SVM (RBF)": make_pipeline(StandardScaler(), SVC(kernel="rbf")),
    "KNN (k=5)": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=5)),
    "Naive Bayes": GaussianNB(),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    print(f"{name}: accuracy={accuracy_score(y_test, pred):.3f}")
```

Scaling matters for SVM/KNN because they use distances.

## Common mistakes and pitfalls

- **Not scaling for SVM/KNN**: distance-based methods are scale-sensitive.
- **KNN with irrelevant features**: distance becomes meaningless in high dimensions.
- **Zero probabilities in Naive Bayes**: use smoothing (scikit-learn handles this).
- **Believing Naive Bayes probabilities are calibrated**: they are often overconfident.
- **SVM kernel/gamma not tuned**: can massively change performance.

## Practice

See [exercises/03_exercises.md](../exercises/03_exercises.md) — Lesson 5.

- 🟢 Run KNN with k=1 and k=15; compare accuracy.
- 🟡 Rework the spam Naive Bayes example with a second word.
- 🔴 Compare SVM, KNN, Naive Bayes on a dataset with and without scaling.

## Recap

- SVM maximizes margin; kernels allow nonlinear boundaries.
- KNN predicts from nearest neighbors; scale and k matter.
- Naive Bayes applies Bayes' rule with an independence assumption.
- All three are useful baselines with different assumptions.

### Self-check questions

1. What does an SVM support vector do?
2. How does `k` affect KNN bias/variance?
3. Why is Naive Bayes "naive"?

## Further reading

- scikit-learn SVM docs: https://scikit-learn.org/stable/modules/svm.html
- scikit-learn Naive Bayes docs: https://scikit-learn.org/stable/modules/naive_bayes.html
- Cover & Hart, "Nearest Neighbor Pattern Classification" (1967)
