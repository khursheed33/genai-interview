# Lesson 04 — Chain Rule & Backprop Intuition

## Why it matters

Neural networks are compositions of many functions. The chain rule tells us how to compute gradients through those compositions. Backpropagation is just the chain rule applied efficiently across a computational graph — it's how deep learning trains.

## Prerequisites

- [Lesson 03 — Derivatives & Gradients](03_calculus_derivatives_gradients.md)

## Key terms

- **Chain rule**: A rule for differentiating a composition of functions.
- **Composition**: Applying one function to the output of another, e.g., $f(g(x))$.
- **Computational graph**: A graph of operations showing how inputs become outputs.
- **Forward pass**: Computing outputs from inputs through the graph.
- **Backward pass**: Computing gradients from output back to inputs using the chain rule.
- **Backpropagation**: An algorithm that computes gradients efficiently by reusing intermediate results in reverse order.
- **Local gradient**: The derivative of one operation with respect to its immediate input.
- **Upstream gradient**: Gradient flowing back from later operations.

## Intuition

Think of a pipeline:
```text
x -> [g] -> a -> [f] -> y
```
A small change in `x` affects `a`, then affects `y`. Chain rule multiplies these effects:

$$
\frac{dy}{dx} = \frac{dy}{da} \cdot \frac{da}{dx}
$$

Backprop is this idea on a full network graph, computed backward so each gradient is reused.

## Formal explanation

### Chain rule (single variable)
If $y = f(a)$ and $a = g(x)$, then:
$$
\frac{dy}{dx} = \frac{dy}{da} \cdot \frac{da}{dx}
$$

### Multivariable chain rule
If $L$ depends on $y$, and $y$ depends on $w$, $b$:
$$
\frac{\partial L}{\partial w} = \frac{\partial L}{\partial y}\frac{\partial y}{\partial w}
$$

### Backprop on a graph
For each node:
- **forward**: compute value
- **backward**: receive upstream gradient, multiply by local gradient, pass to inputs

This avoids recomputing repeated derivatives and scales to millions of parameters.

## Worked example

Let
$$
x=2,\; w=3,\; b=1,\; y = wx + b,\; L = (y - 10)^2
$$

### Forward pass
- $y = 3*2 + 1 = 7$
- $L = (7 - 10)^2 = (-3)^2 = 9$

### Backward pass
We want $\frac{\partial L}{\partial w}$ and $\frac{\partial L}{\partial b}$.

1. $\frac{\partial L}{\partial y} = 2(y-10) = 2*(-3) = -6$
2. $\frac{\partial y}{\partial w} = x = 2$
3. $\frac{\partial y}{\partial b} = 1$

So:
$$
\frac{\partial L}{\partial w} = \frac{\partial L}{\partial y}\frac{\partial y}{\partial w} = -6 * 2 = -12
$$
$$
\frac{\partial L}{\partial b} = \frac{\partial L}{\partial y}\frac{\partial y}{\partial b} = -6 * 1 = -6
$$

Interpretation: the gradient is negative, so increasing $w$ or $b$ slightly **decreases** loss. That makes sense because larger $w$ or $b$ makes $y$ closer to the target 10.

Gradient descent step ($\eta=0.1$):
- $w = 3 - 0.1*(-12) = 4.2$
- $b = 1 - 0.1*(-6) = 1.6$
New $y = 4.2*2 + 1.6 = 10.0$, loss = 0. Perfect.

## Code example

Run: `python modules/02_math_foundations/notebooks/04_chain_rule_backprop.py`

```python
# Manual backprop example

# Forward
x = 2.0
w = 3.0
b = 1.0
target = 10.0

y = w * x + b          # linear
loss = (y - target) ** 2  # squared error

print("forward: y=", y, "loss=", loss)

# Backward
dL_dy = 2 * (y - target)
dy_dw = x
dy_db = 1.0
dy_dx = w

dL_dw = dL_dy * dy_dw
dL_db = dL_dy * dy_db
dL_dx = dL_dy * dy_dx

print("dL/dy:", dL_dy)
print("dL/dw:", dL_dw)
print("dL/db:", dL_db)
print("dL/dx:", dL_dx)

# One gradient descent update
lr = 0.1
w_new = w - lr * dL_dw
b_new = b - lr * dL_db
y_new = w_new * x + b_new
loss_new = (y_new - target) ** 2
print("updated w,b:", w_new, b_new)
print("new y:", y_new, "new loss:", loss_new)

# Two-layer composition example: z = sigmoid(w*x+b), L=(z-t)^2
import math

def sigmoid(v):
    return 1 / (1 + math.exp(-v))

x2, w2, b2, t2 = 1.0, 2.0, -1.0, 1.0
a2 = w2 * x2 + b2
z2 = sigmoid(a2)
L2 = (z2 - t2) ** 2

# backward
dL_dz = 2 * (z2 - t2)
dz_da = z2 * (1 - z2)      # sigmoid derivative
da_dw = x2
da_db = 1.0
dL_dw2 = dL_dz * dz_da * da_dw
dL_db2 = dL_dz * dz_da * da_db
print("\n2-layer example")
print("z:", z2, "loss:", L2)
print("dL/dw:", dL_dw2, "dL/db:", dL_db2)
```

## Common mistakes and pitfalls

- **Sign errors**: easy to drop a minus sign in loss derivative.
- **Forgetting to multiply by upstream gradient**: local gradient alone is not enough.
- **Shape confusion in vector/matrix backprop**: dimensions must line up (Module 4 revisits this).
- **Thinking backprop is different from calculus**: it is the chain rule + efficient bookkeeping.

## Practice

See [exercises/02_exercises.md](../exercises/02_exercises.md) — Lesson 4.

- 🟢 Manually compute gradients for $L=(2w+1-7)^2$.
- 🟡 Do a forward/backward pass for a 2-node composition by hand.
- 🔴 Add a bias term to the sigmoid example and compute both gradients.

## Recap

- Chain rule computes derivatives through composed functions.
- Computational graphs make forward and backward passes explicit.
- Backpropagation reuses upstream gradients to compute all parameter gradients efficiently.
- This is the core mechanism behind neural network training.

### Self-check questions

1. What is the chain rule formula for $y=f(g(x))$?
2. What is the difference between local and upstream gradient?
3. Why is backprop efficient?

## Further reading

- 3Blue1Brown, Backpropagation: https://www.youtube.com/watch?v=Ilg3gGewQ5U
- CS231n backprop notes: https://cs231n.github.io/optimization-2/
- Goodfellow et al., *Deep Learning*, Section 6.5: https://www.deeplearningbook.org/contents/mlp.html
