# Module 1 Quiz — Python for AI

Answer after completing Module 1. Aim for 9+/12.

## Questions

### 1) Shape
What is the shape of a 2D NumPy array with 5 rows and 3 columns?

- A. `(3, 5)`
- B. `(5, 3)`
- C. `(15,)`
- D. `(5, 3, 1)`

### 2) Axis
For an array `m` of shape `(4, 2)`, what does `m.mean(axis=0)` compute?

- A. Mean of each row
- B. Mean of each column
- C. Overall scalar mean only
- D. Error

### 3) Broadcasting
Which operation is valid by broadcasting?

- A. `(3, 4) + (3,)`
- B. `(3, 4) + (4,)`
- C. `(3, 4) + (3, 2)`
- D. `(3, 4) + (5,)`

### 4) Vectorization
Why is vectorized NumPy often faster than a Python loop for numeric arrays?

- A. It uses more Python objects
- B. It runs operations in compiled low-level code over contiguous memory
- C. It disables type checking by changing Python syntax
- D. It always uses the GPU

### 5) Numerical stability
Why do we subtract `max(z)` in a stable softmax implementation?

- A. To sort the values
- B. To avoid overflow in `exp` while preserving the result
- C. To make probabilities negative
- D. To normalize the input to integers

### 6) pandas structures
Which statement is correct?

- A. A DataFrame is 1D and a Series is 2D
- B. A Series is 1D labeled data; a DataFrame is a 2D labeled table
- C. Both are unlabeled NumPy arrays
- D. DataFrames cannot contain missing values

### 7) loc vs iloc
Which is true?

- A. `loc` uses integer positions only
- B. `iloc` uses labels only
- C. `loc` is label-based; `iloc` is integer-position-based
- D. They are identical

### 8) GroupBy
What does `df.groupby("city")["score"].mean()` do?

- A. Sorts cities alphabetically
- B. Splits rows by city, computes mean score per city, combines results
- C. Drops missing cities
- D. Computes global mean only

### 9) Missing values
Which is a reasonable default for imputing a skewed numeric feature?

- A. Median
- B. Random string
- C. Always drop the whole dataset
- D. Max value

### 10) Outliers
Why should you be careful when removing outliers?

- A. Outliers never exist
- B. Some outliers are real/important signals (e.g., fraud) and removal can bias results
- C. Removing outliers always improves accuracy
- D. pandas cannot detect outliers

### 11) EDA
Correlation close to 0.9 between two variables means:

- A. One definitely causes the other
- B. They have a strong linear relationship, but causation is not proven
- C. There is no relationship
- D. The data is invalid

### 12) Visualization
Which plot is best for showing the distribution of a single numeric variable?

- A. Histogram
- B. Pie chart of every value
- C. Line plot of random order
- D. Network graph

---

## Answer Key

1. **B** — Rows then columns: `(5, 3)`.
2. **B** — `axis=0` collapses rows, giving per-column means.
3. **B** — `(4,)` is compatible with `(3,4)` on the trailing dimension.
4. **B** — NumPy uses optimized compiled routines on typed arrays.
5. **B** — Shifting by max prevents large exponentials from overflowing.
6. **B** — Correct definitions.
7. **C** — `loc` labels, `iloc` positions.
8. **B** — Split-apply-combine.
9. **A** — Median is robust to skew/outliers.
10. **B** — Outliers may be meaningful.
11. **B** — Correlation is not causation.
12. **A** — Histograms show distributions.

## Review Guide

- Q1–3: Lesson 1
- Q4–5: Lesson 2
- Q6–8: Lesson 3
- Q9–10: Lesson 4
- Q11: Lesson 5
- Q12: Lesson 6
