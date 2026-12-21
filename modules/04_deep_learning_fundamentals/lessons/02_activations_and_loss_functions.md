# Lesson 02 — Activations & Loss Functions

## Why it matters

Activations give neural networks nonlinear power. Losses define what "better" means during training. Choosing the wrong pair can make training slow or impossible.

## Prerequisites

- [Lesson 01 — Perceptron & Neural Networks](01_perceptron_and_neural_networks.md)
- [Module 2: Cross-entropy](../../02_math_foundations/lessons/07_information_theory.md)

## Key terms

- **Activation function**: A nonlinear function applied to a neuron's pre-activation value.
- **ReLU**: Rectified Linear Unit, $\max(0,z)$; common default for hidden layers.
- **Sigmoid**: Maps value to (0,1); used for binary probability outputs.
- **Tanh**: Maps value to (-1,1); zero-centered sigmoid-like activation.
- **Softmax**: Converts scores into a probability distribution over classes.
- **Loss function**: Measures prediction error; minimized during training.
- **MSE loss**: Mean squared error; common for regression.
- **Cross-entropy loss**: Loss for classification probabilities.
- **Logits**: Raw scores before softmax.
- **Numerical stability**: Avoiding overflow/underflow in computation.

## Intuition

Activation functions decide how a neuron responds:
- ReLU: fires only for positive signal (simple, efficient).
- Sigmoid/tanh: squashes signals into a bounded range.
- Softmax: turns a set of scores into probabilities that sum to 1.

Loss functions grade predictions:
- regression: how far is the number?
- classification: how surprised should we be by the true label?

## Formal explanation

### Common activations

| Activation | Formula | Range | Use |
|---|---|---|---|
| ReLU | $\max(0,z)$ | $[0,\infty)$ | hidden layers |
| Sigmoid | $\frac{1}{1+e^{-z}}$ | $(0,1)$ | binary output |
| Tanh | $\frac{e^z-e^{-z}}{e^z+e^{-z}}$ | $(-1,1)$ | hidden layers (less common now) |
| Softmax | $\frac{e^{z_i}}{\sum_j e^{z_j}}$ | simplex | multiclass output |

### Losses

Regression (MSE):
$$
L=\frac{1}{n}\sum_{i=1}^n (y_i-\hat y_i)^2
$$

Binary cross-entropy:
$$
L=-[y\log\hat p + (1-y)\log(1-\hat p)]
$$

Multiclass cross-entropy with softmax:
$$
L=-\sum_{k=1}^{K} y_k \log \hat p_k
$$

Stable softmax subtracts the max logit (Module 2).

## Worked example

Logits `[2.0, 1.0, 0.1]`.
Max = 2.0; shifted `[0, -1, -1.9]`; exp `[1, 0.3679, 0.1496]`; sum ≈1.5175.
Softmax ≈ `[0.659, 0.243, 0.099]`.

If true class is 0, cross-entropy = $-\log(0.659)\approx0.417$.

If predictions were `[0.9,0.05,0.05]`, loss would be $-\log(0.9)\approx0.105$ — lower because it's closer to correct.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/02_activations_losses.py`

```python
import numpy as np

# Stable softmax
def softmax(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - np.max(z))
    return e / e.sum()

# Activations
def relu(z):
    return np.maximum(0, z)

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def tanh(z):
    return np.tanh(z)

z = np.array([-1.0, 0.0, 1.0])
print("ReLU:", relu(z))
print("sigmoid:", sigmoid(z))
print("tanh:", tanh(z))

logits = np.array([2.0, 1.0, 0.1])
p = softmax(logits)
print("softmax:", p)

# Cross-entropy
true = np.array([1.0, 0.0, 0.0])  # one-hot class 0
eps = 1e-12
ce = -np.sum(true * np.log(p + eps))
print("cross-entropy:", ce)

# MSE
y = np.array([1.0, 2.0, 3.0])
yhat = np.array([1.2, 1.8, 3.5])
print("MSE:", np.mean((y - yhat) ** 2))
```

## Common mistakes and pitfalls

- **Using softmax for binary output**: sigmoid is simpler and equivalent.
- **Applying ReLU to output layer incorrectly**: use appropriate output activation for task.
- **Forgetting numerical stability**: large logits overflow.
- **Using MSE with softmax for classification**: cross-entropy trains much better.
- **Dead ReLUs**: units can output 0 for all inputs if biased poorly; initialization matters (Lesson 6).

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 2.

- 🟢 Compute ReLU/sigmoid/tanh for `[-2,-1,0,1,2]`.
- 🟡 Implement stable softmax and cross-entropy for a 3-class example.
- 🔴 Explain why cross-entropy penalizes confident wrong predictions more than MSE.

## Recap

- Activations add nonlinearity; ReLU is the default hidden-layer choice.
- Output activation depends on task (sigmoid/softmax/identity).
- Losses encode the training objective; cross-entropy is standard for classification.
- Use stable softmax in code.

### Self-check questions

1. When do you use sigmoid vs softmax?
2. Why is ReLU popular?
3. What does cross-entropy measure?

## Further reading

- PyTorch activation docs: https://pytorch.org/docs/stable/nn.html#non-linear-activations-weighted-sum-nonlinearity
- PyTorch loss docs: https://pytorch.org/docs/stable/nn.html#loss-functions
