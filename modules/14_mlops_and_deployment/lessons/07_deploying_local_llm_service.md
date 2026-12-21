# Lesson 07 — Deploying a Local LLM Service

## Why it matters

Running a model in a notebook is not the same as serving it reliably. A local LLM service lets you expose a model through a stable interface with health checks, guardrails, and predictable resource usage. This is the practical bridge between "it works on my machine" and "it works as a service on my machine."

## Prerequisites

- [Module 14 Lesson 03: Model Serving with FastAPI](03_model_serving_fastapi.md)
- [Module 14 Lesson 04: Docker for ML](04_docker_for_ml.md)
- [Module 14 Lesson 05: Batching, Caching, and Monitoring](05_batching_caching_monitoring.md)
- [Module 07: Working with LLMs Locally](../../07_working_with_llms_locally/README.md)
- [Module 12: Safety, Guardrails & Responsible AI](../../12_safety_guardrails_and_responsible_ai/README.md)

## Key terms

- **Local LLM**: A large language model that runs on your own machine (CPU/GPU) instead of being called over a remote hosted API.
- **Quantization**: A technique that stores model weights with fewer bits (lower precision) to reduce memory use and often improve speed, at some quality cost.
- **4-bit**: A quantization setting where each weight is stored using 4 bits (0.5 bytes) on average, much smaller than 16-bit or 32-bit formats.
- **GGUF**: A file format commonly used by `llama.cpp`/Ollama ecosystems for storing quantized LLM weights and model metadata.
- **KV cache**: A memory store of previous attention keys and values that speeds up generation by avoiding recomputation (as covered in Module 6).
- **Ollama**: A local runtime and model manager that can download/run LLMs and expose a local API for generation.
- **MLX-LM**: Apple's MLX-based toolkit for running and serving language models efficiently on Apple Silicon Macs.
- **Token**: A chunk of text (word piece, character group, or symbol) used by an LLM as the unit of input and output.
- **Guardrail**: A safety control that checks or constrains inputs/outputs to reduce harmful or unwanted behavior (see [Module 12](../../12_safety_guardrails_and_responsible_ai/README.md) for the full safety context).
- **Health check**: A simple endpoint or command that reports whether a service is running and ready to handle requests.
- **Endpoint**: A specific URL path on a service (such as `/health` or `/generate`) that accepts requests and returns responses.

## Intuition

Deploying a local LLM service is like opening a small workshop. The model is the tool, but the service needs a front desk (API **endpoints**), a "we're open" sign (**health check**), safety rules (**guardrails**), and enough workspace (memory budget). **Quantization** makes the tool smaller so it fits on your bench.

```text
Client request
  -> /health? (service alive)
  -> guardrail (input allowed?)
  -> local LLM generates tokens
  -> response returned
```

## Formal explanation

### Memory budget for a quantized model

A rough weight-memory estimate is:

$$
\text{weight memory (bytes)} = \text{parameters} \times \frac{\text{bits per parameter}}{8}
$$

This is an approximation for the weights only. Real serving also needs runtime overhead (KV cache, buffers, framework/runtime memory), so:

$$
\text{total memory} \approx \text{weight memory} + \text{runtime overhead}
$$

The service fits on a machine only if total memory is comfortably below available RAM (leave headroom).

### Request/response flow

A minimal local LLM service usually exposes:
- a **health check** endpoint (for liveness/readiness)
- a generation **endpoint** that accepts a prompt, applies **guardrails**, runs the **local LLM**, and returns generated text

For a simple request, total **tokens** processed can be approximated as:

$$
\text{total tokens} = \text{prompt tokens} + \text{output tokens}
$$

(Token counts drive latency and context limits; see [Module 7](../../07_working_with_llms_locally/README.md).)

## Worked example

### 1) Memory estimate (numeric)

An 8-billion-parameter model is quantized to **4-bit** weights.

- Parameters: $8 \times 10^9$
- 4 bits = $4/8 = 0.5$ bytes per parameter

Weight memory:

$$
8{,}000{,}000{,}000 \times 0.5\ \text{bytes} = 4{,}000{,}000{,}000\ \text{bytes} = 4.0\ \text{GB}
$$

(Using decimal GB for simple estimation: $1\ \text{GB} = 10^9\ \text{bytes}$.)

Add runtime overhead of 1.2 GB:

$$
4.0\ \text{GB} + 1.2\ \text{GB} = 5.2\ \text{GB}
$$

A 24 GB Mac has enough memory for the weights plus overhead ($5.2\ \text{GB} < 24\ \text{GB}$), with room for the OS and other processes.

### 2) Token count (numeric)

If a request uses 1 prompt token and the model generates 3 output tokens:

$$
1 + 3 = 4\ \text{tokens total}
$$

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/07_local_llm_service_sim.py`

```python
"""Simulate a tiny local LLM service with a health check and guardrail.

No real model is downloaded or run. This demonstrates the service shape:
health endpoint + guarded generate endpoint.
"""


def tiny_local_llm(prompt: str) -> str:
    """Toy local LLM: returns a deterministic response (simulates generation)."""
    # A real local LLM would tokenize the prompt and generate output tokens.
    return f"local-llm-response: {prompt.strip()}"


def health() -> dict:
    """Health check endpoint response."""
    return {"status": "ok"}


def generate(request: dict) -> dict:
    """Generate endpoint with a simple input guardrail."""
    prompt = request.get("prompt", "")

    # Toy guardrail: block prompts containing the word "secret".
    # Real systems use layered checks (see Module 12).
    if "secret" in prompt.lower():
        return {
            "ok": False,
            "error": "blocked_by_guardrail",
            "reason": "Prompt contains a blocked term.",
        }

    output = tiny_local_llm(prompt)
    prompt_tokens = len(prompt.split())      # toy token count
    output_tokens = len(output.split())      # toy token count
    return {
        "ok": True,
        "output": output,
        "usage": {
            "prompt_tokens": prompt_tokens,
            "output_tokens": output_tokens,
            "total_tokens": prompt_tokens + output_tokens,
        },
    }


# Simulate service calls
health_response = health()
blocked = generate({"prompt": "Tell me the secret password"})
allowed = generate({"prompt": "Summarize MLOps in one line"})

print("health():", health_response)
print("blocked request:", blocked)
print("allowed request:", allowed)

# Assertions (self-checks)
assert health_response == {"status": "ok"}
assert blocked["ok"] is False
assert blocked["error"] == "blocked_by_guardrail"
assert allowed["ok"] is True
assert "local-llm-response:" in allowed["output"]
# Token arithmetic example: "Summarize MLOps in one line" -> 5 prompt tokens (toy split)
assert allowed["usage"]["prompt_tokens"] == 5
assert allowed["usage"]["total_tokens"] == (
    allowed["usage"]["prompt_tokens"] + allowed["usage"]["output_tokens"]
)

print("All checks passed.")
```

Reference local runtime commands (**REFERENCE ONLY** — not executed):

```bash
# REFERENCE ONLY: start a local MLX-LM server (Apple Silicon)
# mlx_lm.server --model <local-4bit-model>

# REFERENCE ONLY: run a local model with Ollama
# ollama run llama3.2:3b
```

## Common mistakes and pitfalls

- **Ignoring memory headroom**: A model that "just fits" by weights alone can crash when runtime overhead (KV cache, concurrency) is included.
- **Exposing an unguarded endpoint**: A generation endpoint without guardrails can leak sensitive data or produce unsafe outputs; apply layered defenses from [Module 12](../../12_safety_guardrails_and_responsible_ai/README.md).
- **Assuming local means safe**: Local deployment avoids third-party API data sharing, but prompt injection, unsafe outputs, and data leakage can still happen.
- **No eval smoke test before deploy**: Always run a small smoke/eval check (see [Module 11](../../11_evaluation_and_observability/README.md) and [Lesson 06](06_ci_for_ml.md)) before exposing the service.

## Practice

1. 🟢 What does a `/health` endpoint tell you?
2. 🟡 A 3B-parameter model uses 4-bit quantization. Estimate weight memory in GB (decimal). Show your arithmetic.
3. 🔴 Design a minimal local LLM deployment plan for a 24 GB Mac: model choice, memory budget, guardrail, and one smoke test.

## Recap

- A local LLM service wraps model inference behind endpoints like `/health` and `/generate`.
- Quantization (such as 4-bit GGUF/MLX models) reduces weight memory, but runtime overhead still matters.
- Guardrails and smoke tests are required before exposing the service, even when running locally.

### Self-check questions

1. Why is weight memory not the same as total serving memory?
2. What is the difference between Ollama and MLX-LM in this lesson's context?
3. Why should a local generation endpoint still include a guardrail?

## Further reading

- Ollama documentation: https://ollama.com/docs
- MLX-LM repository (Apple): https://github.com/ml-explore/mlx-lm
- llama.cpp GGUF/quantization documentation: https://github.com/ggml-org/llama.cpp
