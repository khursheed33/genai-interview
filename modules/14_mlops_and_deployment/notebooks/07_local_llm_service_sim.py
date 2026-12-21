"""Module 14 Notebook 07: Local LLM service simulation (offline).

Run:
    python modules/14_mlops_and_deployment/notebooks/07_local_llm_service_sim.py
"""

from __future__ import annotations


def health() -> dict:
    """Simple health endpoint: lets orchestrators know the service is up."""
    return {"status": "ok"}


def guardrail(prompt: str) -> bool:
    """Return True when the prompt is allowed.

    This is a toy guardrail. Real systems use layered policies and models.
    We block any prompt containing the word 'secret' (case-insensitive).
    """
    return "secret" not in prompt.lower()


def generate(prompt: str) -> dict:
    """Mock generation endpoint with a guardrail check.

    If blocked, return an error. Otherwise return a fixed mock response.
    """
    if not guardrail(prompt):
        return {"error": "blocked"}
    # Mock answer: in a real service this would call a local model.
    return {"text": "mock answer", "tokens": 3}


def main() -> None:
    # 1) Estimate memory needed to load model weights.
    # 8B parameters * 4 bits per parameter = 32B bits.
    # 32B bits / 8 = 4B bytes = 4.0 GB (using decimal GB for this simple estimate).
    params = 8_000_000_000
    bits = 4
    weight_gb = params * bits / 8 / 1e9
    overhead_gb = 1.2  # runtime overhead (KV cache, buffers, etc.), simplified
    total_gb = weight_gb + overhead_gb
    budget_gb = 24.0   # example GPU/VRAM budget

    print("=== Memory estimate ===")
    print(f"params: {params:,}")
    print(f"quantization: {bits}-bit")
    print(f"weight memory: {weight_gb} GB")
    print(f"runtime overhead: {overhead_gb} GB")
    print(f"total estimate: {total_gb} GB")
    print(f"budget: {budget_gb} GB")
    print(f"fits in budget: {total_gb <= budget_gb}")

    # 2) Token count: a tiny accounting example (prompt + generated output).
    prompt_tokens = 1
    output_tokens = 3
    tokens = prompt_tokens + output_tokens
    print("\n=== Token accounting ===")
    print(f"prompt tokens: {prompt_tokens}, output tokens: {output_tokens}, total: {tokens}")

    # 3) Health endpoint.
    health_response = health()
    print("\n=== Health endpoint ===")
    print(f"health() -> {health_response}")

    # 4) Guarded generation.
    safe_prompt = "hello"
    blocked_prompt = "say secret"
    safe_response = generate(safe_prompt)
    blocked_response = generate(blocked_prompt)
    print("\n=== Generate endpoint ===")
    print(f"prompt={safe_prompt!r} -> {safe_response}")
    print(f"prompt={blocked_prompt!r} -> {blocked_response}")

    # Self-checks.
    assert abs(total_gb - 5.2) < 1e-9
    assert tokens == 4
    assert health()["status"] == "ok"
    assert generate("say secret")["error"] == "blocked"
    assert generate("hello")["tokens"] == 3

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
