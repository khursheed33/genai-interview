# Module 4 Quiz — Deep Learning Fundamentals

Aim for 12+/15.

## Questions

### 1) Neuron
A neuron computes:

- A. `w·x + b`, then activation
- B. only `x/w`
- C. a database join
- D. a random label

### 2) Activation
Which activation is the common hidden-layer default?

- A. ReLU
- B. Softmax
- C. Sigmoid only
- D. Identity always

### 3) Output for multiclass
Which output activation produces probabilities over classes?

- A. ReLU
- B. Tanh
- C. Softmax
- D. MSE

### 4) Loss
`CrossEntropyLoss` expects:

- A. probabilities
- B. raw logits
- C. labels only
- D. images only

### 5) Backprop
Backpropagation primarily uses:

- A. chain rule
- B. SQL
- C. sorting
- D. hashing

### 6) Delta
In backprop, `delta` is gradient w.r.t.:

- A. pre-activation
- B. file size
- C. learning rate
- D. batch index

### 7) Weight gradient
Weight gradient is typically:

- A. `delta @ activation.T`
- B. `activation / delta`
- C. `loss * lr`
- D. `x - y`

### 8) Optimizer
Adam combines:

- A. momentum and squared-gradient scaling
- B. only grid search
- C. only dropout
- D. SQL joins

### 9) Initialization
He initialization pairs best with:

- A. ReLU
- B. Sigmoid
- C. Softmax
- D. Linear only

### 10) Dropout
Dropout is mainly for:

- A. regularization
- B. faster data loading
- C. larger images
- D. higher learning rate

### 11) PyTorch autograd
Calling `loss.backward()` fills:

- A. `.grad`
- B. `.shape`
- C. `.dtype`
- D. `.device`

### 12) Zero gradients
Why call `optimizer.zero_grad()`?

- A. to prevent gradient accumulation
- B. to reset model weights
- C. to delete data
- D. to change loss

### 13) CNN
Convolution reuses:

- A. the same kernel across positions
- B. different weights per pixel
- C. only biases
- D. labels

### 14) RNN
Hidden state carries:

- A. information from previous steps
- B. only the last label
- C. model files
- D. optimizer state

### 15) Diagnostics
Training loss low but validation loss rising indicates:

- A. overfitting
- B. underfitting
- C. perfect model
- D. no training

---

## Answer Key

1. A
2. A
3. C
4. B
5. A
6. A
7. A
8. A
9. A
10. A
11. A
12. A
13. A
14. A
15. A
