"""
Lesson 03 demo: MLX-LM workflow and performance metrics (offline simulation).

No MLX installation or model download is required. This script simulates:
- model selection based on memory budget
- prompt formatting (chat template style)
- TTFT and tokens/sec measurement
- a simple generation loop contract

Run:
    python modules/07_working_with_llms_locally/notebooks/03_mlx_lm_mock.py
"""

from __future__ import annotations

import time
from dataclasses import dataclass


@dataclass
class ModelSpec:
    name: str
    params_billion: float
    bits_per_weight: int
    context_window: int

    @property
    def weight_gb(self) -> float:
        # Weight-only estimate: params * bits / 8 bytes
        return (self.params_billion * 1_000_000_000 * self.bits_per_weight / 8) / 1_000_000_000


def choose_model(specs: list[ModelSpec], memory_budget_gb: float) -> ModelSpec:
    """Pick the largest model (by params) that fits a simple weight budget."""
    # In real life, leave room for KV cache/runtime overhead. We reserve 4 GB here.
    usable = max(0.0, memory_budget_gb - 4.0)
    candidates = [s for s in specs if s.weight_gb <= usable]
    if not candidates:
        raise ValueError("No model fits the budget. Try a smaller/more quantized model.")
    return sorted(candidates, key=lambda s: (s.params_billion, -s.bits_per_weight))[-1]


def format_chat_prompt(system: str, user: str) -> str:
    """A simple chat-template-style formatter (model-specific in real systems)."""
    return (
        "<|system|>\n"
        f"{system.strip()}\n"
        "<|user|>\n"
        f"{user.strip()}\n"
        "<|assistant|>\n"
    )


def mock_generate(prompt: str, max_tokens: int = 40) -> dict[str, object]:
    """Simulate token generation with TTFT and throughput metrics."""
    # Simulated model behavior: deterministic text based on prompt keywords.
    prompt_lower = prompt.lower()
    if "kv cache" in prompt_lower:
        answer = (
            "KV cache stores past attention keys and values so each new token "
            "can reuse them instead of recomputing the whole prompt."
        )
    elif "python" in prompt_lower:
        answer = "def reverse_list(items):\n    return list(reversed(items))"
    else:
        answer = "This is a simulated MLX-LM response."

    words = answer.split()
    words = words[:max_tokens]

    # Simulate TTFT and per-token generation delay (small sleeps for demo).
    t0 = time.perf_counter()
    time.sleep(0.05)  # TTFT
    ttft = time.perf_counter() - t0

    generated = []
    t_gen_start = time.perf_counter()
    for w in words:
        time.sleep(0.005)  # per-token decode cost (simulated)
        generated.append(w)
    gen_time = time.perf_counter() - t_gen_start

    text = " ".join(generated)
    metrics = {
        "ttft_seconds": ttft,
        "generation_seconds": gen_time,
        "generated_tokens": len(generated),
        "tokens_per_second": (len(generated) / gen_time) if gen_time > 0 else float("inf"),
    }
    return {"text": text, "metrics": metrics}


def main() -> None:
    print("=== MLX-LM workflow (offline simulation) ===")

    specs = [
        ModelSpec("3B-4bit", params_billion=3.0, bits_per_weight=4, context_window=8192),
        ModelSpec("7B-4bit", params_billion=7.0, bits_per_weight=4, context_window=8192),
        ModelSpec("7B-8bit", params_billion=7.0, bits_per_weight=8, context_window=8192),
    ]

    print("Model weight estimates (weights only):")
    for s in specs:
        print(f"- {s.name}: {s.weight_gb:.2f} GB, context={s.context_window}")

    memory_budget_gb = 24.0
    chosen = choose_model(specs, memory_budget_gb=memory_budget_gb)
    print(f"\nMemory budget: {memory_budget_gb:.1f} GB (reserve ~4 GB overhead)")
    print(f"Chosen model: {chosen.name} ({chosen.weight_gb:.2f} GB weights)")

    system = "You are a concise local AI tutor."
    user = "Explain KV cache in 2 sentences."
    prompt = format_chat_prompt(system, user)
    print("\n=== Formatted prompt ===")
    print(prompt)

    # Real MLX-LM example (when installed and model is available):
    # from mlx_lm import load, generate
    # model, tokenizer = load("mlx-community/Llama-3.2-3B-Instruct-4bit")
    # text = generate(model, tokenizer, prompt=prompt, max_tokens=80)

    result = mock_generate(prompt, max_tokens=40)
    metrics = result["metrics"]
    assert isinstance(metrics, dict)

    print("=== Generation result ===")
    print(result["text"])
    print("\n=== Metrics ===")
    print(f"TTFT: {metrics['ttft_seconds']:.3f} s")
    print(f"Generated tokens: {metrics['generated_tokens']}")
    print(f"Generation time: {metrics['generation_seconds']:.3f} s")
    print(f"Throughput: {metrics['tokens_per_second']:.2f} tok/s")

    # Practical note: first run on real systems may include model load/compile overhead.
    print("\nNote: Real MLX-LM runs should separate model-load time from steady-state generation.")


if __name__ == "__main__":
    main()
