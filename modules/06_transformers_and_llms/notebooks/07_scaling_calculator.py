"""Lesson 7: Pretraining/scaling calculator (no downloads).

Run:
  python modules/06_transformers_and_llms/notebooks/07_scaling_calculator.py
"""

from __future__ import annotations


def tokens_for_compute(flops_budget: float, params: float) -> float:
    # Rough dense-transformer training heuristic: C ≈ 6 * N * D
    return flops_budget / (6.0 * params)


def years_at_flops(total_flops: float, flops_per_sec: float) -> float:
    seconds = total_flops / flops_per_sec
    return seconds / (60 * 60 * 24 * 365)


def fmt_tokens(n: float) -> str:
    if n >= 1e12:
        return f"{n/1e12:.2f}T"
    if n >= 1e9:
        return f"{n/1e9:.2f}B"
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    return f"{n:.0f}"


def main() -> None:
    print("=== Compute/token tradeoff (heuristic C ≈ 6*N*D) ===")
    C = 6e20
    print(f"Fixed compute budget: {C:.2e} FLOPs")
    print("params\t\tmax_tokens (rough)")
    for n in [1e8, 3e8, 1e9, 7e9, 1e10]:
        d = tokens_for_compute(C, n)
        print(f"{n/1e9:>4.1f}B\t\t{fmt_tokens(d)}")

    print("\n=== Laptop reality check (very rough) ===")
    params = 1e9
    tokens = 100e9
    train_flops = 6 * params * tokens
    print(f"Toy target: train {params/1e9:.0f}B params on {tokens/1e9:.0f}B tokens")
    print(f"Estimated FLOPs: {train_flops:.2e}")
    for tflops in [0.5, 1.0, 5.0]:
        yrs = years_at_flops(train_flops, tflops * 1e12)
        print(f"At {tflops:.1f} TFLOP/s sustained: {yrs:.2f} years")

    print("\nNote: This ignores memory, data pipeline, optimizer states, and efficiency losses.")
    print("It is an intuition tool, not a training plan.")


if __name__ == "__main__":
    main()
