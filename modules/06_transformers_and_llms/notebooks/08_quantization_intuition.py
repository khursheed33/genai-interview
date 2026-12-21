"""Lesson 9: Quantization memory intuition (no model downloads).

Run:
  python modules/06_transformers_and_llms/notebooks/08_quantization_intuition.py
"""

from __future__ import annotations


def bytes_to_gb(n_bytes: float) -> float:
    return n_bytes / (1024**3)


def weight_memory_gb(params_billions: float, bits_per_weight: float, overhead_factor: float = 1.0) -> float:
    """Rough weight memory estimate.

    overhead_factor can model metadata/format overhead (e.g., 1.1 for +10%).
    This is an approximation, not an exact loader measurement.
    """
    params = params_billions * 1e9
    n_bytes = params * (bits_per_weight / 8.0) * overhead_factor
    return bytes_to_gb(n_bytes)


def main() -> None:
    print("=== Weight memory estimates (rough) ===")
    print("params\tbits\tweights_only_GB\t+10%_overhead_GB")
    for params_b in [1, 3, 7, 8, 13]:
        for bits in [16, 8, 4]:
            base = weight_memory_gb(params_b, bits, overhead_factor=1.0)
            plus = weight_memory_gb(params_b, bits, overhead_factor=1.1)
            print(f"{params_b:>2}B\t{bits:>2}\t{base:>8.2f}\t\t{plus:>8.2f}")

    print("\n=== 24 GB Mac unified-memory scenario (rough) ===")
    total_mem = 24.0
    os_and_apps = 7.0
    available = total_mem - os_and_apps
    print(f"Total memory: {total_mem:.1f} GB")
    print(f"Assumed OS+apps: {os_and_apps:.1f} GB")
    print(f"Approx available for model+runtime: {available:.1f} GB")

    print("\nModel\t\t\tFits weights only?\tLikely comfortable?")
    candidates = [
        ("3B FP16", 3, 16),
        ("3B 4-bit", 3, 4),
        ("7B FP16", 7, 16),
        ("7B 4-bit", 7, 4),
        ("8B 4-bit", 8, 4),
        ("13B 4-bit", 13, 4),
        ("13B FP16", 13, 16),
    ]
    for name, p, bits in candidates:
        w = weight_memory_gb(p, bits, overhead_factor=1.1)
        fits_weights = w < available
        # very rough comfort rule: leave room for KV cache/context/runtime
        comfortable = w < (available - 4.0)
        print(f"{name:<16}\t{str(fits_weights):<18}\t{str(comfortable)} (weights+overhead={w:.2f} GB)")

    print("\nNotes:")
    print("- This is a rough planning calculator, not a benchmark.")
    print("- Real usage also depends on context length, KV cache, runtime, and quantization format.")


if __name__ == "__main__":
    main()
