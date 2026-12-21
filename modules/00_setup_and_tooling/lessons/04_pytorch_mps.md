# Lesson 04 — PyTorch & MPS on Apple Silicon

## Why it matters

Deep learning frameworks run tensor math efficiently on GPUs. On Apple Silicon Macs, PyTorch uses **MPS** (Metal Performance Shaders) to accelerate many operations. Knowing how to place tensors on the right device and debug device issues is essential for the rest of this roadmap.

## Prerequisites

- [Lesson 02 — Python Envs & Packages](02_python_envs_and_packages.md)

## Key terms

- **PyTorch**: A popular Python deep learning library for tensors, automatic differentiation, and neural networks.
- **Tensor**: A multi-dimensional array (scalar=0D, vector=1D, matrix=2D, etc.).
- **Device**: Where a tensor/computation runs (`cpu`, `mps`, or `cuda`).
- **CPU**: Central Processing Unit; general-purpose processor.
- **GPU**: Graphics Processing Unit; specialized for parallel math. On Mac, this is integrated in the Apple Silicon chip.
- **MPS (Metal Performance Shaders)**: Apple's GPU-accelerated framework; PyTorch's Apple GPU backend.
- **Unified memory**: CPU and GPU share the same RAM on Apple Silicon (24 GB on your machine).
- **Dtype**: Data type of tensor values (e.g., `float32`, `int64`).

## Intuition

A tensor operation like matrix multiplication can be split into many small multiply-add operations. GPUs run many of these in parallel. 

Analogy: a CPU is a highly skilled chef cooking one complex dish quickly; a GPU is a kitchen with many cooks doing many simple steps at once. For big batches of tensor math, many cooks win.

```
Same code, different device:
  tensor on CPU  -> runs on CPU cores
  tensor on MPS  -> runs on Apple GPU via Metal
```

## Formal explanation

### Tensors and devices
A PyTorch tensor has:
- **shape** (dimensions)
- **dtype** (number type)
- **device** (where stored/computed)

Operations generally require operands on the same device.

### Device selection pattern

```python
import torch
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
```

### Why MPS matters on your machine
- Your M5 Mac has no NVIDIA CUDA GPU.
- MPS gives GPU acceleration for many PyTorch ops.
- Unified memory (24 GB) is shared, so model + data + overhead all count.

### Limits
- Not every PyTorch op is optimized or implemented for MPS.
- Some ops may be slower on MPS than CPU for tiny tensors (transfer/dispatch overhead).
- For local LLM inference, MLX/llama.cpp/Ollama are often more convenient than raw PyTorch.

## Worked example

Matrix multiply shape check:

- `A` has shape `(2, 3)` (2 rows, 3 cols)
- `B` has shape `(3, 4)`
- `A @ B` is valid because inner dims match (`3 == 3`)
- Result shape is `(2, 4)`

On MPS, the math is identical; only the compute device changes.

## Code example

Run this as a script: `python modules/00_setup_and_tooling/notebooks/pytorch_mps_check.py`

```python
"""Verify PyTorch and MPS on Apple Silicon."""

import time
import torch


def main() -> None:
    # Print PyTorch version
    print("torch version:", torch.__version__)

    # Check MPS availability
    mps_built = torch.backends.mps.is_built()
    mps_available = torch.backends.mps.is_available()
    print("MPS built:", mps_built)
    print("MPS available:", mps_available)

    # Choose device
    device = torch.device("mps" if mps_available else "cpu")
    print("Using device:", device)

    # Create tensors on the selected device
    x = torch.randn((1024, 1024), device=device, dtype=torch.float32)
    y = torch.randn((1024, 1024), device=device, dtype=torch.float32)

    # Warm-up (first run can include compile/setup overhead)
    _ = x @ y
    if device.type == "mps":
        torch.mps.synchronize()  # wait for MPS work to finish for timing

    # Timed matrix multiplication
    start = time.time()
    z = x @ y
    if device.type == "mps":
        torch.mps.synchronize()
    elapsed = time.time() - start

    # Print basic result info
    print("Result shape:", tuple(z.shape))
    print("Result mean:", float(z.mean().item()))
    print(f"Matmul time: {elapsed:.4f} seconds")

    # Demonstrate CPU <-> MPS movement
    z_cpu = z.to("cpu")
    print("Moved result to:", z_cpu.device)


if __name__ == "__main__":
    main()
```

Expected:
- `MPS available: True` on your M5 Mac (after proper PyTorch install)
- A successful matmul and printed shape `(1024, 1024)`

## Common mistakes and pitfalls

- **Device mismatch**: `RuntimeError` when one tensor is on CPU and another on MPS. Fix by moving both to same device.
- **Assuming MPS == CUDA**: APIs are similar, but performance/coverage differs.
- **Timing without synchronization**: MPS work is async; use `torch.mps.synchronize()` for accurate timings.
- **Too-large tensors**: unified memory is shared; large allocations can slow or crash the process.
- **Unsupported op on MPS**: set `PYTORCH_ENABLE_MPS_FALLBACK=1` or run that part on CPU.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 4".

- 🟢 Easy: Run the MPS check script and record device and timing.
- 🟡 Medium: Intentionally create a device mismatch error and fix it.
- 🔴 Hard: Compare matmul time for CPU vs MPS for sizes 256, 1024, 2048 (small loop) and note when MPS wins.

## Recap

- PyTorch tensors can run on CPU or MPS on Apple Silicon.
- Use a device-selection pattern and keep tensors on the same device.
- MPS gives acceleration but has some op/overhead limitations.
- Synchronize before timing MPS operations.

### Self-check questions

1. What is a tensor and what properties does it have?
2. Why do we need `torch.mps.synchronize()` when timing?
3. What does "unified memory" mean for your 24 GB Mac?

## Further reading

- PyTorch MPS backend: https://pytorch.org/docs/stable/notes/mps.html
- PyTorch tensors: https://pytorch.org/docs/stable/tensors.html
- Apple Metal: https://developer.apple.com/metal/
