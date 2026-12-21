# Lesson 03 — Backpropagation by Hand

## Why it matters

Backpropagation is how neural networks learn. Deriving it once by hand removes the mystery and helps you debug gradients, shapes, and training failures.

## Prerequisites

- [Module 2: Chain Rule](../../02_math_foundations/lessons/04_chain_rule_and_backprop_intuition.md)
- [Lesson 01 — Perceptron](01_perceptron_and_neural_networks.md)
- [Lesson 02 — Activations & Losses](02_activations_and_loss_functions.md)

## Key terms

- **Backpropagation**: Efficient gradient computation for a network using the chain rule, from output backward.
- **Computational graph**: Nodes for operations/values with edges for dependencies.
- **Local derivative**: Derivative of one operation w.r.t. its inputs.
- **Upstream gradient**: Gradient arriving from downstream nodes.
- **Parameter gradient**: Derivative of loss w.r.t. a weight/bias.
- **Gradient flow**: How gradients move backward through layers.

## Intuition

Forward pass computes predictions. Backward pass answers: "How much would the loss change if I nudged this parameter?"

Backprop layers multiply local derivatives as they move backward:

```text
forward:  x -> z1 -> a1 -> z2 -> a2 -> loss
backward: dL/dx <- dL/dz1 <- dL/da1 <- dL/dz2 <- dL/da2 <- 1
```

## Formal explanation

Consider a 2-layer network:
- Input $x$
- Hidden pre-activation $z_1 = W_1 x + b_1$
- Hidden activation $a_1 = \mathrm{ReLU}(z_1)$
- Output $z_2 = W_2 a_1 + b_2$
- Prediction $\hat y = z_2$ (regression)
- Loss $L = \frac{1}{2}(y-\hat y)^2$

Goal: $\frac{\partial L}{\partial W_2}, \frac{\partial L}{\partial b_2}, \frac{\partial L}{\partial W_1}, \frac{\partial L}{\partial b_1}$.

### Step-by-step (scalar-ish notation)
Let $\delta_2 = \frac{\partial L}{\partial z_2}$. For squared error with factor 1/2:
$$
\delta_2 = \hat y - y
$$

Output layer gradients:
$$
\frac{\partial L}{\partial W_2} = \delta_2 a_1^T,\quad \frac{\partial L}{\partial b_2}=\delta_2
$$

Backprop to hidden:
$$
\delta_1 = (W_2^T \delta_2) \odot \mathrm{ReLU}'(z_1)
$$
where $\mathrm{ReLU}'(z)=1$ if $z>0$, else 0.

Hidden gradients:
$$
\frac{\partial L}{\partial W_1} = \delta_1 x^T,\quad \frac{\partial L}{\partial b_1}=\delta_1
$$

## Worked example

One input, one hidden unit, one output.
- $x=2$, target $y=5$
- $W_1=1, b_1=0$, so $z_1=2$, $a_1=2$
- $W_2=2, b_2=1$, so $\hat y = 2*2+1=5$
- Loss $L = \frac12(5-5)^2=0$, gradients 0.

Change $W_2=3$: $\hat y=7$, $\delta_2 = 7-5=2$.
- $dL/dW_2 = \delta_2 a_1 = 2*2=4$
- $dL/db_2=2$
- $dL/dW_1 = \delta_2 W_2 * 1 * x = 2*3*2=12$
- $dL/db_1 = 2*3=6$

So increasing $W_2$ increases loss (gradient positive); to reduce loss, descent subtracts these gradients.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/03_backprop_hand.py`

```python
"""Manual backprop for a tiny network (no autograd)."""

import numpy as np

# Setup
x = np.array([[2.0]])         # (1,1)
y = np.array([[5.0]])         # target

W1 = np.array([[1.0]])        # (1,1)
b1 = np.array([[0.0]])
W2 = np.array([[3.0]])        # intentionally wrong to get nonzero gradients
b2 = np.array([[1.0]])

# Forward
z1 = W1 @ x + b1
a1 = np.maximum(0, z1)        # ReLU
z2 = W2 @ a1 + b2
yhat = z2
loss = 0.5 * (yhat - y) ** 2

print("z1", z1, "a1", a1, "yhat", yhat, "loss", loss)

# Backward
delta2 = yhat - y
dW2 = delta2 @ a1.T
db2 = delta2
delta1 = (W2.T @ delta2) * (z1 > 0)   # ReLU derivative
dW1 = delta1 @ x.T
db1 = delta1

print("dL/dW2:", dW2, "dL/db2:", db2)
print("dL/dW1:", dW1, "dL/db1:", db1)

# Verify with numerical gradient (finite differences)
def forward_loss(W1, b1, W2, b2):
    z1 = W1 @ x + b1
    a1 = np.maximum(0, z1)
    yhat = W2 @ a1 + b2
    return 0.5 * np.sum((yhat - y) ** 2)

eps = 1e-5
W2p = W2.copy(); W2p[0,0] += eps
W2m = W2.copy(); W2m[0,0] -= eps
numerical_dW2 = (forward_loss(W1,b1,W2p,b2) - forward_loss(W1,b1,W2m,b2)) / (2*eps)
print("numerical dL/dW2:", numerical_dW2)
```

## Common mistakes and pitfalls

- **Using wrong derivative for activation**: ReLU derivative is 0 for negative pre-activations.
- **Forgetting the activation derivative**: gradient doesn't pass through dead ReLUs.
- **Transpose/shape errors**: use dimensions to check each step.
- **Confusing $\delta$ with weight gradient**: $\delta$ is gradient w.r.t. pre-activation, not weights.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 3.

- 🟢 Recompute the worked example with $W_2=1$.
- 🟡 Derive gradients for sigmoid output with cross-entropy.
- 🔴 Add a third layer and write the backward equations.

## Recap

- Backprop applies the chain rule backward through the computational graph.
- $\delta$ is the gradient w.r.t. pre-activation.
- Weight gradients are outer products of $\delta$ and inputs/activations.
- Verify by hand derivations with numerical gradients.

### Self-check questions

1. What does $\delta_2$ represent?
2. What is the derivative of ReLU at negative z?
3. How do you compute $dL/dW$ from $\delta$ and activation?

## Further reading

- CS231n backprop notes: https://cs231n.github.io/optimization-2/
- 3Blue1Brown backprop: https://www.youtube.com/watch?v=Ilg3gGewQ5U
