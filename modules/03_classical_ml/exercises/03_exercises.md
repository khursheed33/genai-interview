# Module 3 Exercises — Classical ML

Do these after the corresponding lessons.

## Lesson 1 — ML Landscape

### 🟢 Easy: Problem types
Classify each as supervised classification, supervised regression, unsupervised, or RL:
1. Predict house price from features.
2. Group customers by purchase behavior.
3. Detect spam email.
4. Train a robot to walk using rewards.

### 🟡 Medium: Frame a problem
Frame a problem from your own work: inputs, target, type, metric, and two leakage risks.

### 🔴 Hard: Split reasoning
Why is a random split invalid for predicting next month's sales from past months? Suggest a valid split.

## Lesson 2 — Linear Regression

### 🟢 Easy: Fit a line
Fit a linear regression to `X=[1,2,3]`, `y=[3,5,7]`. Report coefficient and intercept.

### 🟡 Medium: Metrics by hand
Given true `[2,4,6]`, predicted `[2.5,3.5,7]`, compute residuals, MSE, RMSE, MAE.

### 🔴 Hard: Diagnose fit
Fit linear regression to data $y=x^2$. Plot predictions and explain underfitting; suggest a feature transformation.

## Lesson 3 — Logistic Regression

### 🟢 Easy: Sigmoid
Compute sigmoid(0), sigmoid(2), sigmoid(-2) by hand.

### 🟡 Medium: Train and evaluate
Train logistic regression on breast cancer data; print confusion matrix and classification report.

### 🔴 Hard: Threshold tuning
On the same model, compute F1 at thresholds 0.3, 0.5, 0.7. Explain precision/recall tradeoff.

## Lesson 4 — Trees, Forests, Boosting

### 🟢 Easy: Decision tree
Train a decision tree on iris (max_depth=2). Print training/test accuracy.

### 🟡 Medium: Compare models
Compare logistic regression, random forest, and gradient boosting on a tabular dataset using train/test split.

### 🔴 Hard: Capacity control
For a decision tree, sweep `max_depth` 1..10 and plot train vs test accuracy. Identify overfitting.

## Lesson 5 — SVM, KNN, Naive Bayes

### 🟢 Easy: KNN k
Run KNN with k=1 and k=15 on iris. Compare accuracy.

### 🟡 Medium: Naive Bayes by hand
Redo the spam example adding word "offer": P(offer|spam)=0.6, P(offer|ham)=0.05. Compute posterior.

### 🔴 Hard: Scaling impact
Compare SVM accuracy with and without scaling on a dataset with features on different scales.

## Lesson 6 — Clustering

### 🟢 Easy: Inertia
Run KMeans on blobs for k=2,3,4; print inertia.

### 🟡 Medium: Silhouette
Compute silhouette for k=2..6 and choose the best k.

### 🔴 Hard: Shapes
Compare KMeans and DBSCAN on `make_moons`. Explain which fails and why.

## Lesson 7 — Dimensionality Reduction

### 🟢 Easy: PCA on iris
Reduce iris to 2D with PCA and plot (color by label).

### 🟡 Medium: Explained variance
On digits data, find components needed for 95% variance.

### 🔴 Hard: Leakage reasoning
Explain why fitting PCA before train/test split leaks data.

## Lesson 8 — Features & Pipelines

### 🟢 Easy: Simple pipeline
Build pipeline: SimpleImputer -> StandardScaler -> LogisticRegression on numeric data.

### 🟡 Medium: ColumnTransformer
Build a mixed-type pipeline with numeric scaling and categorical one-hot encoding.

### 🔴 Hard: Show leakage
Fit a scaler on full data and compare CV score to a proper pipeline. Explain the difference.

## Lesson 9 — Evaluation & Validation

### 🟢 Easy: Confusion metrics
From TP=40, TN=50, FP=10, FN=5 compute accuracy, precision, recall, F1.

### 🟡 Medium: Imbalanced model
Train logistic regression with class_weight=None vs balanced on imbalanced data. Report F1/ROC-AUC.

### 🔴 Hard: Metric choice
For fraud detection (1% fraud), argue which metric should drive model selection and why.

## Lesson 10 — Tuning & Practical ML

### 🟢 Easy: Grid search
Run GridSearchCV over two hyperparameters on breast cancer data.

### 🟡 Medium: Grid vs random
Compare grid and random search with the same number of fits. Report best score.

### 🔴 Hard: Error analysis
Take 5 misclassified examples from a model and write a short error analysis (patterns, likely causes, next steps).

## Module 3 Checkpoint

Complete the mini-project described in Lesson 10 (or README). Save code, metrics, plots, and a short report.

Solutions: [../solutions/03_solutions.md](../solutions/03_solutions.md).
