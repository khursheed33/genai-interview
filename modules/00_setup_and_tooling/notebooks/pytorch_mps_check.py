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
