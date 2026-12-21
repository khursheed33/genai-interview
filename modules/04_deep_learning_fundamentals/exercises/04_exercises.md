# Module 4 Exercises — Deep Learning Fundamentals

Do these after the corresponding lessons.

## Lesson 1 — Perceptron & Networks

### 🟢 Easy: One neuron
For `x=[1,2]`, `w=[0.5,-0.25]`, `b=0.1`, compute `z = w·x + b`.

### 🟡 Medium: MLP forward
Implement the 2→3→1 MLP from `notebooks/01_neuron.py` with a different input and report hidden/output values.

### 🔴 Hard: Linear collapse
Show algebraically and numerically that `W2 @ (W1 @ x)` equals `(W2 @ W1) @ x`, then explain why activations are needed.

## Lesson 2 — Activations & Losses

### 🟢 Easy: Activation values
Compute ReLU, sigmoid, tanh for `[-2,-1,0,1,2]`.

### 🟡 Medium: Softmax + CE
For logits `[1,2,3]` and true class 2, compute stable softmax and cross-entropy by hand.

### 🔴 Hard: Loss comparison
For true probability 1 and predicted 0.01, compute MSE and cross-entropy. Explain why CE is stronger for confident errors.

## Lesson 3 — Backprop by Hand

### 🟢 Easy: Recompute
Redo the worked example with `W2=1` instead of 3.

### 🟡 Medium: Sigmoid output
For a sigmoid output with binary cross-entropy, derive `dL/dz = p - y`.

### 🔴 Hard: Third layer
Write backward equations for a 3-layer MLP with ReLU hidden layers and MSE output.

## Lesson 4 — Backprop from Scratch

### 🟢 Easy: Run and report
Run `notebooks/04_mlp_numpy.py`; report loss at epoch 0 and final loss.

### 🟡 Medium: Wider hidden layer
Change hidden size from 4 to 8 and compare final loss.

### 🔴 Hard: Gradient checking
Add finite-difference checks for `W1` and `W2` at initialization.

## Lesson 5 — Optimizers

### 🟢 Easy: Compare
Run `notebooks/05_optimizers.py` and report final losses.

### 🟡 Medium: Learning rates
Try Adam with `lr` 0.01, 0.1, 0.5 on the quadratic; report stability.

### 🔴 Hard: Implement Adam
Implement Adam from scratch and verify it matches the notebook's iteration.

## Lesson 6 — Training Deep Networks

### 🟢 Easy: He init
Compute He std for `n_in=512`.

### 🟡 Medium: Vanishing signal
Multiply a vector by 0.5 twenty times. Report magnitude.

### 🔴 Hard: Dropout expectation
Implement inverted dropout with `p=0.3` and verify average output over many masks is close to input.

## Lesson 7 — PyTorch Fundamentals

### 🟢 Easy: Autograd
Create `x=torch.tensor(2.0, requires_grad=True)`, compute `y=x**3`, call `backward()`, report gradient.

### 🟡 Medium: Adam vs SGD
Train the notebook's linear model with Adam instead of SGD; compare loss at step 50.

### 🔴 Hard: DataLoader
Create a `TensorDataset` + `DataLoader` for `y=3x-2` and train with mini-batches.

## Lesson 8 — CNNs

### 🟢 Easy: Output size
Input `32x32`, conv `kernel_size=3`, `padding=1`, stride 1. Report output size.

### 🟡 Medium: Deeper CNN
Add another `Conv2d -> ReLU -> MaxPool2d` block. Adjust the final linear input size and report accuracy.

### 🔴 Hard: Error analysis
Train Fashion-MNIST for 5 epochs, save 5 misclassified images, and describe likely confusions.

## Lesson 9 — RNNs, LSTM, GRU

### 🟢 Easy: Sine task
Run `notebooks/09_rnn_sequence.py`; report final loss.

### 🟡 Medium: LSTM swap
Replace `nn.RNN` with `nn.LSTM` and compare loss after 300 steps.

### 🔴 Hard: Long-range dependency
Explain why a plain RNN struggles when the output depends on the first token of a 100-token sequence.

## Lesson 10 — Training Diagnostics

### 🟢 Easy: Sanity check
Run `notebooks/10_training_diagnostics.py`; report final small-batch loss.

### 🟡 Medium: Bad learning rate
Set learning rate to 1.0 in the small-batch check; describe the curve or instability.

### 🔴 Hard: Early stopping
Add early stopping with patience 5 and save the best validation checkpoint.

## Checkpoint (Module 4)

**Mini-project:** Train a CNN on Fashion-MNIST (or the synthetic fallback) with a train/validation/test split.

Deliverables:

1. Training/validation loss curve.
2. Final test accuracy.
3. Confusion matrix or 5 misclassified examples.
4. Short written error analysis.
5. Reproducibility note with seed, device, and versions.

Solutions: [../solutions/04_solutions.md](../solutions/04_solutions.md).
