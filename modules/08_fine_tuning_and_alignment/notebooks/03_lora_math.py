"""Module 8 Notebook 03: LoRA math with small matrices (offline, CPU).

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/03_lora_math.py
"""

from __future__ import annotations

import numpy as np


def lora_delta(a: np.ndarray, b: np.ndarray, alpha: float, rank: int) -> np.ndarray:
    """Compute scaled LoRA delta: (alpha / rank) * B @ A."""
    return (alpha / rank) * (b @ a)


def count_params(d_in: int, d_out: int, rank: int) -> dict[str, int | float]:
    full = d_in * d_out
    lora = rank * (d_in + d_out)
    return {"full": full, "lora": lora, "percent": 100.0 * lora / full}


def main() -> None:
    rng = np.random.default_rng(0)

    # Small matrix demo (easy to inspect).
    d_in, d_out, rank, alpha = 8, 8, 2, 4
    W = rng.normal(0, 0.1, size=(d_out, d_in)).astype(np.float32)
    A = np.zeros((rank, d_in), dtype=np.float32)  # common LoRA init
    B = np.zeros((d_out, rank), dtype=np.float32)  # common LoRA init
    x = np.ones(d_in, dtype=np.float32)

    base = W @ x
    adapted_before = W @ x + lora_delta(A, B, alpha, rank) @ x
    print("=== Small matrix demo ===")
    print(f"d_in={d_in}, d_out={d_out}, rank={rank}, alpha={alpha}")
    print("initial output equals base output:", np.allclose(base, adapted_before))

    # Simulate one training step by giving B,A non-zero values.
    B[:] = rng.normal(0, 0.05, size=B.shape)
    A[:] = rng.normal(0, 0.05, size=A.shape)
    delta = lora_delta(A, B, alpha, rank)
    adapted_after = W @ x + delta @ x
    print("delta norm:", float(np.linalg.norm(delta)))
    print("output changed after update:", not np.allclose(base, adapted_after))
    print("base[:3]:", np.round(base[:3], 4))
    print("adapted[:3]:", np.round(adapted_after[:3], 4))

    # Realistic-size parameter count example.
    print("\n=== Parameter count example ===")
    d_in2, d_out2, rank2 = 4096, 4096, 8
    stats = count_params(d_in2, d_out2, rank2)
    print(f"Matrix {d_out2}x{d_in2}, rank {rank2}")
    print(f"Full params: {stats['full']:,}")
    print(f"LoRA params: {stats['lora']:,}")
    print(f"LoRA is {stats['percent']:.4f}% of full matrix")

    # 32 adapted matrices (toy model estimate)
    total_lora = 32 * int(stats["lora"])
    total_full = 32 * int(stats["full"])
    print(f"32 matrices full: {total_full:,}")
    print(f"32 matrices LoRA: {total_lora:,}")

    assert np.allclose(base, adapted_before)
    assert stats["lora"] == 65536
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
