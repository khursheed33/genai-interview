# Module 2 Quiz — Math Foundations

Aim for 10+/15.

## Questions

### 1) Dot product
What is `[1,2] · [3,4]`?
- A. 10
- B. 11
- C. 12
- D. 14

### 2) Matrix shape
If `A` is `(3,4)` and `B` is `(4,2)`, shape of `A @ B` is:
- A. `(3,2)`
- B. `(2,3)`
- C. `(4,4)`
- D. invalid

### 3) Broadcasting
`A * B` in NumPy means:
- A. matrix multiplication
- B. elementwise multiplication
- C. transpose
- D. inverse

### 4) Eigenvector
An eigenvector $v$ satisfies:
- A. $Av = 0$
- B. $Av = \lambda v$
- C. $v^Tv=0$
- D. $A=v$

### 5) SVD
SVD decomposes a matrix into:
- A. $U\Sigma V^T$
- B. $AA^T$
- C. $A+A^T$
- D. $\nabla A$

### 6) Derivative
If $f(x)=x^3$, $f'(2)=$
- A. 4
- B. 8
- C. 12
- D. 6

### 7) Gradient
A gradient is:
- A. a scalar slope only
- B. a vector of partial derivatives
- C. a loss function
- D. a matrix inverse

### 8) Chain rule
If $y=f(g(x))$, then $dy/dx=$
- A. $f'(x)g'(x)$
- B. $f'(g(x))g'(x)$
- C. $f(x)g(x)$
- D. $g'(x)$ only

### 9) Bayes rule
Bayes rule computes:
- A. $P(A|B)$ from $P(B|A)$ and priors
- B. only variances
- C. matrix determinants
- D. entropy only

### 10) Base rate
A rare disease test positive result gives low posterior probability mainly because:
- A. tests are always wrong
- B. prior probability is low
- C. probabilities don't apply
- D. sensitivity is low

### 11) p-value
A small p-value means:
- A. $H_0$ is definitely true
- B. data is unlikely under $H_0$
- C. effect is large
- D. sample is invalid

### 12) Correlation
Correlation close to 1 means:
- A. causation proven
- B. strong positive linear relationship
- C. no relationship
- D. negative relationship

### 13) Entropy
A fair coin has entropy (bits):
- A. 0
- B. 0.5
- C. 1
- D. 2

### 14) Cross-entropy
For true class prediction probability 0.1, cross-entropy (natural log) is about:
- A. 0.1
- B. 1.0
- C. 2.3
- D. 0

### 15) Gradient descent
If learning rate is too large, training will likely:
- A. converge perfectly
- B. diverge or oscillate
- C. stop immediately
- D. increase data size

---

## Answer Key

1. **B** — 1*3+2*4=11.
2. **A** — inner dims match, output (3,2).
3. **B** — `*` is elementwise; `@` is matrix multiply.
4. **B** — definition.
5. **A** — SVD = UΣV^T.
6. **C** — derivative 3x² = 12 at x=2.
7. **B** — vector of partial derivatives.
8. **B** — chain rule.
9. **A** — posterior from likelihood and prior.
10. **B** — low prior/base rate.
11. **B** — unlikely under H0, not proof.
12. **B** — linear association, not causation.
13. **C** — 1 bit.
14. **C** — -ln(0.1)≈2.3026.
15. **B** — overshoot/divergence.
