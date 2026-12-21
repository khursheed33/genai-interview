# Module 4 — Deep Learning Fundamentals

## Goals

- Understand neurons, activations, losses, and backpropagation from first principles.
- Implement a small neural network from scratch in NumPy.
- Use PyTorch with autograd, `nn.Module`, `DataLoader`, and MPS on Apple Silicon.
- Train CNNs and RNNs; diagnose common training failures.

## Prerequisites

- [Module 2 — Math Foundations](../02_math_foundations/README.md) (gradients, chain rule, cross-entropy, optimization).
- [Module 3 — Classical ML](../03_classical_ml/README.md) (evaluation, overfitting, pipelines).

## Estimated Time

25–35 hours

## Lessons

| # | Lesson | File | Time |
|---|---|---|---:|
| 1 | Perceptron & Neural Networks | [lessons/01_perceptron_and_neural_networks.md](lessons/01_perceptron_and_neural_networks.md) | 2 hr |
| 2 | Activations & Loss Functions | [lessons/02_activations_and_loss_functions.md](lessons/02_activations_and_loss_functions.md) | 2 hr |
| 3 | Backpropagation by Hand | [lessons/03_backpropagation_by_hand.md](lessons/03_backpropagation_by_hand.md) | 3 hr |
| 4 | Backprop from Scratch (NumPy) | [lessons/04_backprop_from_scratch_numpy.md](lessons/04_backprop_from_scratch_numpy.md) | 3 hr |
| 5 | Optimizers | [lessons/05_optimizers.md](lessons/05_optimizers.md) | 2 hr |
| 6 | Training Deep Networks | [lessons/06_training_deep_networks.md](lessons/06_training_deep_networks.md) | 2.5 hr |
| 7 | PyTorch Fundamentals | [lessons/07_pytorch_fundamentals.md](lessons/07_pytorch_fundamentals.md) | 4 hr |
| 8 | CNNs | [lessons/08_cnns.md](lessons/08_cnns.md) | 3 hr |
| 9 | RNNs, LSTM, GRU | [lessons/09_rnns_lstm_gru.md](lessons/09_rnns_lstm_gru.md) | 3 hr |
| 10 | Training Diagnostics | [lessons/10_training_diagnostics.md](lessons/10_training_diagnostics.md) | 2 hr |

## Checkpoint

- Mini-project: train a CNN on a small image dataset on MPS, evaluate on test data, and write an error analysis.

## What You Can Build After This

- Neural networks from scratch and in PyTorch on Apple Silicon.
- Image classifiers and simple sequence models with sound training loops.

## Files

- `lessons/`, `notebooks/`, `exercises/`, `solutions/`, `quiz.md`
