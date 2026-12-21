"""
Lesson 04 demo: GGUF/quantization math and tiny quantization-error simulation.

No model downloads. Uses NumPy for simple numeric demonstrations.

Run:
    python modules/07_working_with_llms_locally/notebooks/04_gguf_quant_math.py
"""

from __future__ import annotations

import numpy as np


def bytes_to_gb(num_bytes: float) -> float:
    return num_bytes / 1_000_000_000


def weight_memory_gb(params_billions: float, bits_per_weight: int) -> float:
    params = params_billions * 1_000_000_000
    total_bytes = params * (bits_per_weight / 8.0)
    return bytes_to_gb(total_bytes)


def estimate_runtime_gb(weight_gb: float, context_tokens: int, model_billions: float) -> float:
    """Very rough teaching estimate, not a benchmark.

    Heuristic:
    - base overhead ~1.2 GB
    - KV cache grows with context and model size (toy coefficient)
    """
    kv_cache_gb = 0.00015 * context_tokens * model_billions
    overhead_gb = 1.2
    return weight_gb + kv_cache_gb + overhead_gb


def uniform_quantize(values: np.ndarray, step: float) -> np.ndarray:
    """Toy quantizer: round to nearest step size."""
    return np.round(values / step) * step


def main() -> None:
    print("=== GGUF / Quantization math (weights only) ===")
    model_sizes_b = [3, 7, 8]
    bit_widths = [16, 8, 4]

    print("Weight memory estimates (GB):")
    header = "model".ljust(10) + "".join([f"{b}-bit".rjust(10) for b in bit_widths])
    print(header)
    print("-" * len(header))
    for b in model_sizes_b:
        row = f"{b}B".ljust(10)
        for bits in bit_widths:
            row += f"{weight_memory_gb(b, bits):>10.2f}"
        print(row)

    print("\nExample from lesson: 3B params at 4-bit")
    three_b_4bit = weight_memory_gb(3, 4)
    print(f"3B * 4 bits / 8 = {three_b_4bit:.2f} GB (weights only)")

    print("\n=== Rough runtime budget (toy estimate) ===")
    print("Assumes some KV cache + overhead; real values vary by runtime/settings.")
    for params_b in [3, 7]:
        for bits in [4, 8]:
            w = weight_memory_gb(params_b, bits)
            est = estimate_runtime_gb(w, context_tokens=4096, model_billions=params_b)
            print(f"{params_b}B {bits}-bit, ctx=4096 -> weights {w:.2f} GB, rough runtime {est:.2f} GB")

    print("\n=== Tiny quantization error simulation ===")
    original = np.array([0.12, -0.33, 0.48, -0.05, 0.137, -0.221], dtype=np.float32)
    quantized = uniform_quantize(original, step=0.05)
    abs_error = np.abs(original - quantized)

    print("Original:  ", np.round(original, 4).tolist())
    print("Quantized: ", np.round(quantized, 4).tolist())
    print("Abs error: ", np.round(abs_error, 4).tolist())
    print(f"Mean abs error: {abs_error.mean():.4f}")
    print(f"Max abs error:  {abs_error.max():.4f}")

    # Show why lower-bit quantization is appealing on a 24 GB Mac.
    print("\n=== Practical recommendation (24 GB Mac) ===")
    print("- Start with 3B-8B models in 4-bit for responsiveness and memory headroom.")
    print("- Try 5-bit/6-bit if quality matters and memory still fits your context length.")
    print("- Use 8-bit when you need higher fidelity and can afford the memory.")

    # Quick sanity checks
    assert np.isclose(weight_memory_gb(3, 4), 1.5)
    assert weight_memory_gb(7, 4) < weight_memory_gb(7, 8) < weight_memory_gb(7, 16)


if __name__ == "__main__":
    main()
