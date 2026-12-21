# Module 3 Quiz — Classical ML

Aim for 11+/15.

## Questions

### 1) Problem type
Predicting house price from features is:
- A. classification
- B. regression
- C. clustering
- D. RL

### 2) Split purpose
The test set is for:
- A. tuning hyperparameters
- B. final unbiased evaluation
- C. training
- D. scaling

### 3) Leakage
Which is leakage?
- A. Using age as feature
- B. Fitting scaler on train only
- C. Including a feature created after the outcome
- D. Stratifying splits

### 4) Linear regression
MSE is:
- A. Average squared error
- B. Average absolute error
- C. Probability
- D. Matrix inverse

### 5) Logistic regression
Sigmoid maps inputs to:
- A. any real number
- B. (0,1)
- C. (-1,1)
- D. integers only

### 6) Trees
A random forest reduces variance mainly by:
- A. deeper single tree
- B. averaging many decorrelated trees
- C. removing features
- D. using sigmoid

### 7) Boosting
Boosting trees learn from:
- A. raw features only
- B. residuals/errors of previous trees
- C. random labels
- D. test data

### 8) SVM
An SVM maximizes:
- A. margin
- B. learning rate
- C. variance
- D. entropy

### 9) KNN
Choosing small k tends to:
- A. high bias, low variance
- B. low bias, high variance
- C. no bias
- D. no variance

### 10) Naive Bayes
"Naive" refers to:
- A. conditional independence assumption
- B. no probabilities
- C. no training
- D. random guessing

### 11) Clustering
K-means minimizes:
- A. cross-entropy
- B. distance to centroids (inertia)
- C. margin
- D. F1

### 12) PCA
PCA keeps directions with:
- A. lowest labels
- B. highest variance
- C. highest entropy always
- D. random projections

### 13) Pipelines
Pipelines help avoid leakage by:
- A. fitting preprocessing within CV folds
- B. removing test data
- C. using more hyperparameters
- D. scaling after evaluation

### 14) Metrics
For rare positive class, accuracy can be misleading because:
- A. it ignores negative class
- B. predicting all negative can score high
- C. it is always below 0.5
- D. it uses logs

### 15) Tuning
Random search is often efficient because:
- A. it never repeats values
- B. it explores more values per important parameter for a fixed budget
- C. it uses gradients
- D. it needs no validation

---

## Answer Key

1. B
2. B
3. C
4. A
5. B
6. B
7. B
8. A
9. B
10. A
11. B
12. B
13. A
14. B
15. B
