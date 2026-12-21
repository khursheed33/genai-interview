# Lesson 07 — PyTorch Fundamentals

## Why it matters

PyTorch is the main framework used for modern deep learning and LLM work. It handles automatic differentiation, GPU/MPS acceleration, reusable neural-network modules, and data loading so you can focus on model design instead of hand-writing every gradient.

## Prerequisites

- [Lesson 04 — Backprop from Scratch](04_backprop_from_scratch_numpy.md)
- [Module 0: PyTorch MPS](../../00_setup_and_tooling/lessons/04_pytorch_mps.md)
- [Module 2: Gradients](../../02_math_foundations/lessons/03_calculus_derivatives_gradients.md)

## Key terms

- **Tensor**: A multidimensional array like a NumPy array, but able to track computations and run on accelerators.
- **Autograd**: PyTorch's automatic differentiation system that computes gradients by recording operations.
- **Computation graph**: The recorded chain of tensor operations used by autograd.
- **`.requires_grad`**: Tensor flag that tells autograd to track operations for gradient computation.
- **`.backward()`**: Method that computes gradients for all tensors with `requires_grad=True` that contributed to the scalar it is called on.
- **`.grad`**: Attribute storing the accumulated gradient of a tensor.
- **`nn.Module`**: Base class for reusable neural-network components with parameters and a `forward()` method.
- **Parameter**: A tensor registered by `nn.Module` that is optimized during training.
- **Loss function**: A callable that compares predictions with targets and returns a scalar to minimize.
- **Optimizer**: An object that updates parameters using gradients.
- **`DataLoader`**: Iterable that batches and shuffles a `Dataset`.
- **Dataset**: Object representing samples and labels.
- **Device**: Where tensors live and computations run, such as CPU or MPS.
- **MPS (Metal Performance Shaders)**: Apple's GPU framework used by PyTorch on Apple Silicon.
- **Training loop**: Repeated forward pass, loss, backward pass, optimizer step, and gradient reset.
- **Eval mode**: `model.eval()`, which disables training-only behavior like dropout.
- **Inference / evaluation**: Running the model to measure or predict without updating weights.
- **State dict**: A dictionary of learned parameter tensors used to save/load a model.

## Intuition

NumPy gives you arrays and hand-written gradients. PyTorch gives you arrays that remember how they were made, so calling `.backward()` gives gradients automatically.

A standard training loop is:

```text
pick device -> model -> loss -> optimizer
for each batch:
    forward -> loss -> zero gradients -> backward -> optimizer step
```

On your Mac, `device = "mps"` runs tensor math on the Apple GPU when available; otherwise `"cpu"` is a correct fallback.

## Formal explanation

### Tensors and autograd

A tensor with `requires_grad=True` records operations into a computation graph. If `loss` is a scalar tensor, `loss.backward()` fills `.grad` for leaf tensors that require gradients.

### `nn.Module`

A module defines layers in `__init__` and computation in `forward()`. Calling `model(x)` invokes `forward()` and any registered hooks.

### Training step

For parameters $\\theta$ and mini-batch loss $L_B$:

$$
g = \\nabla_\\theta L_B, \\qquad \\theta \\leftarrow \\theta - \\eta g
$$

PyTorch computes $g$ with autograd; the optimizer applies the update.

### Data loading

`Dataset` defines `__len__` and `__getitem__`. `DataLoader` combines samples into batches with optional shuffling and parallelism.

## Worked example

Fit $y = 2x + 1$ with a one-layer `nn.Linear` model.

- Start `weight ≈ random`, `bias ≈ random`.
- For batch `x=1`, target `y=3`, if prediction is `1.2`, loss $(1.2-3)^2 = 3.24$.
- Backward computes how weight and bias contributed.
- Adam updates them slightly toward better predictions.

After enough steps, learned `weight ≈ 2`, `bias ≈ 1`.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/07_pytorch_basics.py`

```python
import torch
import torch.nn as nn

# Device selection: MPS on Apple Silicon, CPU otherwise
device = "mps" if torch.backends.mps.is_available() else "cpu"
print("device:", device)

# Autograd demo
x = torch.tensor(3.0, requires_grad=True)
y = x**2
y.backward()
print("dy/dx at x=3:", x.grad)  # 6

# Toy dataset: y = 2x + 1
X = torch.linspace(-1, 1, 64).unsqueeze(1)
y = 2 * X + 1

model = nn.Linear(1, 1).to(device)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)

X, y = X.to(device), y.to(device)
for step in range(200):
    pred = model(X)
    loss = loss_fn(pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 50 == 0:
        print(f"step={step} loss={loss.item():.6f}")

model.eval()
with torch.no_grad():
    test = torch.tensor([[2.0]], device=device)
    print("prediction for x=2:", model(test).item())

# Save and reload learned parameters
torch.save(model.state_dict(), "pytorch_basics_model.pt")
model2 = nn.Linear(1, 1).to(device)
model2.load_state_dict(torch.load("pytorch_basics_model.pt", map_location=device))
print("loaded prediction:", model2(test).item())
```

## Common mistakes and pitfalls

- **Forgetting `optimizer.zero_grad()`**: gradients accumulate and updates become wrong.
- **Calling `.backward()` on a non-scalar tensor**: pass a scalar or supply a `gradient` argument.
- **Mixing devices**: inputs and model must be on the same device.
- **Forgetting `model.eval()`**: dropout/batch norm behave differently at evaluation time.
- **Keeping computation graphs during eval**: use `torch.no_grad()` for efficiency.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 7.

- 🟢 Create a tensor, compute `y = x**3`, and call `backward()`.
- 🟡 Replace SGD with Adam and compare loss after 200 steps.
- 🔴 Build a `Dataset`/`DataLoader` for the toy regression data and train with mini-batches.

## Recap

- PyTorch tensors can track gradients with autograd.
- `nn.Module`, loss functions, and optimizers provide the training building blocks.
- A training loop repeats forward, loss, backward, and update.
- Use MPS when available and always move model and data to the same device.

### Self-check questions

1. What does `loss.backward()` compute?
2. Why must gradients be zeroed each step?
3. What is the difference between `model.train()` and `model.eval()`?

## Further reading

- PyTorch autograd tutorial: https://pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html
- PyTorch training a classifier tutorial: https://pytorch.org/tutorials/beginner/basics/quickstart_tutorial.html
- MPS backend notes: https://pytorch.org/docs/stable/notes/mps.html
