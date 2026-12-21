# Module 2 Exercises — Math Foundations

Do these after the corresponding lessons.

## Lesson 1 — Vectors & Matrices

### 🟢 Easy: Dot products and norms
Compute by hand, then verify with NumPy:
- $\mathbf{a}=[1,2,3]$, $\mathbf{b}=[4,5,6]$. Find $\mathbf{a}\cdot\mathbf{b}$ and $\lVert \mathbf{a} \rVert_2$.

### 🟡 Medium: Matrix multiplication
Compute by hand:
$$
A=\begin{bmatrix}1&2\\0&3\end{bmatrix},\quad B=\begin{bmatrix}2&1\\4&5\end{bmatrix}
$$
Find $AB$ and $A^T$, then verify in Python.

### 🔴 Hard: Linear model score
Features `x=[age=30, income=50000]`, weights `w=[0.1, 0.001]`, bias `b=-5`. Compute score $w\cdot x+b$. Which feature contributes most to the score? Why might raw feature scales be a problem?

## Lesson 2 — Eigenvalues & SVD

### 🟢 Easy: Eigenpair
For $A=\begin{bmatrix}2&0\\0&5\end{bmatrix}$, find eigenvectors/eigenvalues and verify $Av=\lambda v$.

### 🟡 Medium: SVD reconstruction
Compute SVD of a 2x2 matrix and reconstruct it ($U\Sigma V^T$). Confirm with `np.allclose`.

### 🔴 Hard: Low-rank intuition
Build a rank-1 matrix by outer product `u @ v.T` where `u=[1,2,3]`, `v=[4,5]`. Use SVD to show only one large singular value.

## Lesson 3 — Derivatives & Gradients

### 🟢 Easy: Basic derivative
Compute derivative of $f(x)=3x^2+2x$ at $x=2$ by hand and verify numerically.

### 🟡 Medium: Gradient step
For $L(w)=(2w-6)^2$, compute $dL/dw$ and do two gradient descent steps from $w=1$ with $\eta=0.1$.

### 🔴 Hard: Gradient checking
Write a function `grad_numerical(f, x, h=1e-5)` for scalar `x`. Test on $f(x)=x^3-2x$ at `x=1.5`.

## Lesson 4 — Chain Rule & Backprop Intuition

### 🟢 Easy: Chain rule
If $y=3a$ and $a=2x$, compute $dy/dx$ by chain rule.

### 🟡 Medium: Manual backprop
For `x=1, w=2, b=0, y=w*x+b, target=4, L=(y-target)^2`, compute forward values and gradients $dL/dw$, $dL/db$ by hand.

### 🔴 Hard: Sigmoid chain
Extend the previous problem with $z=\mathrm{sigmoid}(y)$ and $L=(z-target)^2$. Compute $dL/dw$ by hand.

## Lesson 5 — Probability

### 🟢 Easy: Expected value
A biased coin pays \$10 on heads (p=0.3) and \$0 on tails. Compute expected payoff.

### 🟡 Medium: Bayes rule
Spam rate is 20%. A spam filter catches 90% of spam and falsely flags 10% of ham. Given an email is flagged, what is P(spam | flagged)?

### 🔴 Hard: Simulation
Simulate 10,000 Bernoulli(p=0.3) samples; compare empirical mean to theoretical p. Repeat for p=0.7.

## Lesson 6 — Statistics

### 🟢 Easy: Summary
Compute mean, median, std (ddof=1) for `[10,12,11,13,100]` by hand; note outlier effect.

### 🟡 Medium: Confidence interval
For sample mean 50, sample std 10, n=64, compute 95% CI using 1.96.

### 🔴 Hard: Correlation vs causation
Give two examples where correlation does not imply causation; explain the hidden/common cause.

## Lesson 7 — Information Theory

### 🟢 Easy: Entropy
Compute entropy (bits) of `[0.5,0.5]` and `[1,0]`.

### 🟡 Medium: Cross-entropy
True `[1,0]`, predictions `[0.9,0.1]` and `[0.6,0.4]`. Compute cross-entropy (base 2) for both.

### 🔴 Hard: KL asymmetry
For `P=[0.5,0.5]`, `Q=[0.9,0.1]`, compute $D_{KL}(P||Q)$ and $D_{KL}(Q||P)$ and explain why they differ.

## Lesson 8 — Optimization

### 🟢 Easy: One-dimensional GD
Run gradient descent on $f(x)=(x-5)^2$ from $x=0$, $\eta=0.1$, 5 steps. Report x values.

### 🟡 Medium: Learning rate comparison
Use $f(x)=(x-3)^2$. Compare $\eta \in \{0.01, 0.1, 1.1\}$ for 10 steps. Which converges?

### 🔴 Hard: Fit a line manually
Fit `y=wx+b` to 5 points of your choice using gradient descent from scratch. Print learned w,b and final loss.

## Checkpoint (Module 2)

**Mini-project:** From-scratch gradient descent line + logistic fit.
1. Fit `y = wx + b` to a small synthetic linear dataset using NumPy and hand-derived gradients.
2. Fit logistic regression `p = sigmoid(wx+b)` to a small binary dataset by minimizing cross-entropy via gradient descent.
3. Plot loss vs step for both.
4. Write a short explanation connecting gradients, learning rate, and loss.

Solutions: [../solutions/02_solutions.md](../solutions/02_solutions.md).
