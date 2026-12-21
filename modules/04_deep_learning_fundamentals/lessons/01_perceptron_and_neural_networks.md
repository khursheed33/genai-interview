# Lesson 01 — Perceptron & Neural Networks

## Why it matters

Deep learning models are built from simple units layered together. Understanding the perceptron and multilayer networks gives you the foundation for every architecture that follows, including LLMs.

## Prerequisites

- [Module 2: Linear Algebra](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)
- [Module 2: Chain Rule](../../02_math_foundations/lessons/04_chain_rule_and_backprop_intuition.md)

## Key terms

- **Perceptron**: The simplest artificial neuron: weighted sum of inputs plus bias, then a threshold/activation.
- **Neuron (unit)**: A computational node that computes a weighted sum and applies an activation.
- **Layer**: A group of neurons processing the same input.
- **Input layer**: The features fed into the network.
- **Hidden layer**: A layer between input and output that learns internal representations.
- **Output layer**: The final layer producing predictions.
- **MLP (Multilayer Perceptron)**: A feedforward neural network with one or more hidden layers.
- **Weight**: A learned parameter controlling the influence of an input.
- **Bias**: A learned offset added before activation.
- **Forward pass**: Computing outputs by applying layers in order.
- **Feedforward**: Information flows one direction, input to output, with no loops.

## Intuition

A neuron is like a tiny decision unit: it collects evidence (weighted inputs), adds a baseline (bias), and decides how strongly to fire (activation).

```text
x1 --w1--\
x2 --w2---> [sum + bias] -> activation -> output
x3 --w3--/
```

Stacking layers lets the network build increasingly abstract features (edges -> shapes -> objects; words -> phrases -> meaning).

## Formal explanation

### Single neuron
Given inputs $x_1..x_d$, weights $w_1..w_d$, bias $b$:
$$
z = \sum_{j=1}^{d} w_j x_j + b = w\cdot x + b
$$
$$
a = \phi(z)
$$
where $\phi$ is an activation function (Lesson 2).

### Vectorized layer
For a layer with input vector $x \in \mathbb{R}^{d}$ and output $h\in\mathbb{R}^{m}$:
$$
h = \phi(Wx + b)
$$
where $W$ is $(m\times d)$ and $b$ is $(m,)$.

### MLP forward pass
For layers 1..L:
$$
h^{(1)}=\phi_1(W^{(1)}x+b^{(1)})
$$
$$
h^{(2)}=\phi_2(W^{(2)}h^{(1)}+b^{(2)})
$$
$$
\hat y = \text{output}(W^{(L)}h^{(L-1)}+b^{(L)})
$$

## Worked example

One neuron with $x=[2,3]$, $w=[0.5,-1.0]$, bias $b=0.2$, activation = identity $\phi(z)=z$:
$$
z=0.5*2 + (-1)*3 + 0.2 = 1 - 3 + 0.2 = -1.8
$$
Output = -1.8.

If we used a step activation: output = 1 if $z\ge0$ else 0 -> 0.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/01_neuron.py`

```python
import numpy as np

# Single neuron with identity activation
x = np.array([2.0, 3.0])
w = np.array([0.5, -1.0])
b = 0.2

z = np.dot(w, x) + b
out = z  # identity activation
print("z:", z, "output:", out)

# A small MLP forward pass by hand
# Layer 1: 2 inputs -> 3 hidden units
W1 = np.array([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]])
b1 = np.array([0.0, 0.1, 0.2])
# Layer 2: 3 hidden -> 1 output
W2 = np.array([[0.7, 0.8, 0.9]])
b2 = np.array([0.3])

def relu(v):  # defined here; formally covered in Lesson 2
    return np.maximum(0, v)

h = relu(W1 @ x + b1)
y_hat = W2 @ h + b2
print("hidden:", h)
print("output:", y_hat)
```

## Common mistakes and pitfalls

- **Confusing weights and biases**: weights multiply inputs; bias shifts.
- **No activation between layers**: stacked linear layers collapse into one linear layer.
- **Shape mismatches**: layer output dimension must match next layer input dimension.
- **Thinking neurons are literal brain cells**: this is a rough analogy, not biology.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 1.

- 🟢 Compute a neuron's output for given x,w,b.
- 🟡 Implement a 2-layer MLP forward pass in NumPy.
- 🔴 Show that two linear layers without activation equal one linear layer.

## Recap

- Neurons compute weighted sums plus bias, then apply activation.
- Layers stack to form MLPs.
- Forward pass computes predictions layer by layer.
- Nonlinear activations are essential for expressive networks.

### Self-check questions

1. What does a bias do?
2. Why do we need hidden layers?
3. What is a forward pass?

## Further reading

- Nielsen, *Neural Networks and Deep Learning*, Chapter 1: http://neuralnetworksanddeeplearning.com/chap1.html
- Goodfellow et al., *Deep Learning*, Chapter 6: https://www.deeplearningbook.org/contents/mlp.html
