# Module 3 Solutions — Classical ML

Reference answers.

## Lesson 1

### Easy
1. supervised regression
2. unsupervised clustering
3. supervised binary classification
4. reinforcement learning

### Medium
Example: predict support ticket escalation. Inputs: ticket text length, customer tier, hour, past tickets. Target: escalated yes/no. Metric: recall (don't miss escalations). Leakage: including agent's final resolution code (created after escalation), or using future ticket counts.

### Hard
Random splits mix future into training, so the model can learn patterns that depend on information not available earlier. Use a time-based split (train on past months, validate on later months).

## Lesson 2

### Easy
Fit y = mx+b to [1,2,3] -> [3,5,7]: m=2, b=1.

### Medium
Residuals: [0.5, -0.5, 1.0]. MSE = (0.25+0.25+1)/3 = 0.5. RMSE ≈0.707. MAE=(0.5+0.5+1)/3≈0.667.

### Hard
A straight line can't represent a quadratic; training and test errors both high. Add feature $x^2$ (polynomial regression) or use a tree/other nonlinear model.

## Lesson 3

### Easy
sigmoid(0)=0.5, sigmoid(2)=0.8808, sigmoid(-2)=0.1192.

### Medium
See `notebooks/03_logistic_regression.py` output. Accuracy is typically ~0.98 with few errors.

### Hard
Code sketch:
```python
for t in [0.3, 0.5, 0.7]:
    pred = (probs >= t).astype(int)
    print(t, precision_score(y_test,pred), recall_score(y_test,pred), f1_score(y_test,pred))
```
Lower threshold increases recall, decreases precision; higher threshold does the opposite.

## Lesson 4

### Easy
`DecisionTreeClassifier(max_depth=2)` on iris: training accuracy high (~0.95+), test moderate.

### Medium
Use same split across models; trees often competitive on tabular data. Use pipelines/scaling only for logistic regression.

### Hard
`max_depth` 1 -> underfit; increasing depth improves train accuracy; beyond some point test accuracy peaks then drops (overfit).

## Lesson 5

### Easy
k=1 usually lower training error but can be worse on test due to noise; k=15 smoother.

### Medium
Unnormalized: spam = 0.3*0.8*0.6=0.144; ham = 0.7*0.1*0.05=0.0035. Posterior spam ≈ 0.976.

### Hard
Distance-based SVM degrades without scaling because large-range features dominate distance.

## Lesson 6

### Easy
Inertia decreases as k increases; e.g. k=2 highest, k=4 lower.

### Medium
Use `silhouette_score` for k=2..6; choose k with highest score (within reason).

### Hard
KMeans assumes round clusters and splits moons incorrectly; DBSCAN uses density and finds the two moon shapes.

## Lesson 7

### Easy
Use `PCA(n_components=2)` then scatter colored by target.

### Medium
`np.searchsorted(np.cumsum(pca.explained_variance_ratio_), 0.95)+1`.

### Hard
Scaling/PCA computed on full data uses test-set statistics; CV estimate becomes optimistic. Put PCA in a Pipeline fitted inside CV.

## Lesson 8

### Easy
```python
Pipeline([("impute", SimpleImputer()), ("scale", StandardScaler()), ("clf", LogisticRegression())])
```

### Medium
See `notebooks/08_pipelines.py`.

### Hard
Leaky scaling can inflate CV score because each fold sees test-fold mean/std. Proper pipeline limits learning to training folds.

## Lesson 9

### Easy
Accuracy=(40+50)/105=0.857; precision=40/50=0.8; recall=40/45=0.889; F1≈0.842.

### Medium
`class_weight="balanced"` typically improves recall/F1 for minority class; ROC-AUC may change modestly.

### Hard
Use PR-AUC and recall at fixed precision (or cost-weighted metric) because positives are rare and false positives/negatives have very different costs.

## Lesson 10

### Easy
See `notebooks/10_tuning.py` grid search section.

### Medium
Random search with equal budget often finds similar/better configs and explores more values.

### Hard
Error analysis example: examine confusion matrix and sample errors; note patterns (e.g., class overlap, mislabeled rows, feature gaps), propose data or model changes.

## Checkpoint (reference outline)

Report structure:
- Dataset + problem statement
- EDA findings and cleaning decisions
- Pipeline design
- 3 models compared via CV (metric table)
- Best model tuned; final test metric reported once
- Confusion matrix + F1/ROC-AUC/PR-AUC
- 3 misclassified examples with commentary
- Limitations and next steps
