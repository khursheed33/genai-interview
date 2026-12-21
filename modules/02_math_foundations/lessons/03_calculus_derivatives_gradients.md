# Lesson 03 — Calculus: Derivatives & Gradients

## Why it matters

Training a model means adjusting parameters to reduce error. Derivatives tell us how the error changes when we nudge parameters. Gradients are the multi-variable version used by gradient descent and backpropagation.

## Prerequisites

- [Lesson 01 — Vectors & Matrices](01_linear_algebra_vectors_matrices.md)

## Key terms

- **Derivative**: The instantaneous rate of change of a function with respect to one variable.
- **Slope**: How much $y$ changes for a small change in $x$; derivative is slope at a point.
- **Partial derivative**: Derivative of a multi-variable function with respect to one variable, holding others constant.
- **Gradient**: A vector of partial derivatives; points in the direction of steepest increase.
- **Loss function**: A function measuring how wrong a model's predictions are.
- **Learning rate**: A small step size used when updating parameters.
- **Gradient descent**: An optimization method that updates parameters in the opposite direction of the gradient.

## Intuition

Imagine standing on a hill in fog (the loss surface). You can't see the whole landscape, but you can feel the local slope under your feet. The gradient tells you which way is uphill; to minimize loss, step downhill.

```text
loss
  ^
  |      *
  |    *   *
  |  *       *
  +--------------> parameter
      <- step downhill (negative gradient)
```

## Formal explanation

### Derivative
For $f(x)$:
$$
f'(x) = \lim_{h \to 0} \frac{f(x+h)-f(x)}{h}
$$

Common rules:
- $\frac{d}{dx} x^n = n x^{n-1}$
- $\frac{d}{dx} (af(x)+bg(x)) = a f'(x) + b g'(x)$

### Partial derivatives and gradient
For $f(x,y)$:
$$
\frac{\partial f}{\partial x}, \quad \frac{\partial f}{\partial y}
$$

Gradient:
$$
\nabla f(x,y)=\begin{bmatrix}
\frac{\partial f}{\partial x}\\
\frac{\partial f}{\partial y}
\end{bmatrix}
$$

### Gradient descent update
To minimize $L(\theta)$:
$$
\theta_{new} = \theta_{old} - \eta \nabla_\theta L(\theta_{old})
$$
where $\eta$ (eta) is the learning rate.

## Worked example

### 1) Single-variable derivative
Let $f(x)=x^2$. Derivative:
$$
f'(x)=2x
$$
At $x=3$, slope is $6$.

### 2) Gradient example
Let $L(w,b) = (w + b - 4)^2$.

Compute partial derivatives using chain rule intuition:
Let $e = w+b-4$, so $L=e^2$.

$$
\frac{\partial L}{\partial w} = 2e \cdot 1 = 2(w+b-4)
$$
$$
\frac{\partial L}{\partial b} = 2e \cdot 1 = 2(w+b-4)
$$

At point $(w,b)=(1,1)$:
- $e = 1+1-4 = -2$
- gradient $= [2*(-2), 2*(-2)] = [-4, -4]$

With learning rate $\eta=0.1$:
$$
w_{new}=1 - 0.1*(-4)=1.4,\quad b_{new}=1 - 0.1*(-4)=1.4
$$
Loss goes from $(-2)^2=4$ down to $(1.4+1.4-4)^2 = (-1.2)^2 = 1.44$.

## Code example

Run: `python modules/02_math_foundations/notebooks/03_derivatives_gradients.py`

```python
import numpy as np

# Numerical derivative of f(x)=x^2 at x=3
def f(x):
    return x**2

x = 3.0
h = 1e-5
numeric_deriv = (f(x + h) - f(x - h)) / (2 * h)
print("numeric derivative at x=3:", numeric_deriv)  # ~6

# Gradient descent on L(w,b) = (w+b-4)^2
w, b = 1.0, 1.0
lr = 0.1
for step in range(10):
    e = w + b - 4
    loss = e**2
    grad_w = 2 * e
    grad_b = 2 * e
    w = w - lr * grad_w
    b = b - lr * grad_b
    print(f"step={step:2d} loss={loss:.6f} w={w:.4f} b={b:.4f} grad=({grad_w:.4f},{grad_b:.4f})")

print("final w+b:", w + b)
```

## Common mistakes and pitfalls

- **Learning rate too large**: overshoots and diverges.
- **Learning rate too small**: painfully slow convergence.
- **Confusing gradient sign**: gradient points uphill; minimizing uses minus sign.
- **Ignoring scale of features/parameters**: can make optimization unstable (later modules cover normalization).
- **Using numerical derivative for big models**: fine for checking, too slow for training.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 3.

- 🟢 Compute derivative of $f(x)=3x^2 + 2x$ at $x=2$.
- 🟡 Compute gradient of $L(w)= (2w-6)^2$ and do 2 gradient descent steps.
- 🔴 Implement numerical gradient checking for a 2-variable function.

## Recap

- Derivatives measure local rate of change.
- Gradients generalize derivatives to multiple parameters.
- Gradient descent updates parameters opposite the gradient.
- Learning rate controls step size and stability.

### Self-check questions

1. What does a positive derivative at a point mean?
2. Why do we subtract the gradient in gradient descent?
3. What happens if the learning rate is too large?

## Further reading

- 3Blue1Brown, Calculus: https://www.3blue1brown.com/topics/calculus
- Khan Academy, Multivariable calculus (gradients): https://www.khanacademy.org/math/multivariable-calculus
- Goodfellow et al., *Deep Learning*, Section 4.3: https://www.deeplearningbook.org/contents/numerical.html
