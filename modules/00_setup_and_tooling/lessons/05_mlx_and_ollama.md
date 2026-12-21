# Lesson 05 — MLX & Ollama (Local LLMs on Apple Silicon)

## Why it matters

You don't need a cloud API to learn LLMs. On a 24 GB Apple Silicon Mac, you can run small quantized models locally for privacy, zero marginal cost, and fast iteration. **Ollama** makes local model running simple; **MLX/MLX-LM** gives Apple-Silicon-native control for inference and fine-tuning.

## Prerequisites

- [Lesson 01 — Dev Environment](01_dev_environment.md)
- [Lesson 02 — Python Envs & Packages](02_python_envs_and_packages.md)
- [Lesson 04 — PyTorch & MPS](04_pytorch_mps.md) (helps understand device/memory concepts)

## Key terms

- **LLM (Large Language Model)**: A neural network trained on large text corpora to predict/generate text.
- **Inference**: Using a trained model to produce outputs (as opposed to training it).
- **Parameter**: A learned number inside a model (weights). More parameters generally mean more capacity and more memory use.
- **Quantization**: Storing model weights with fewer bits (e.g., 16-bit -> 4-bit) to reduce memory and speed up inference, with some quality tradeoff.
- **4-bit quantization**: Each weight uses ~4 bits instead of 16/32, often reducing size by ~3-4x.
- **GGUF**: A file format for quantized LLMs commonly used by llama.cpp and supported by Ollama.
- **Ollama**: A local LLM runtime with a CLI and HTTP API; manages model downloads and runs models.
- **MLX**: Apple's array/ML framework optimized for Apple Silicon.
- **MLX-LM**: A package built on MLX for running and fine-tuning language models on Apple Silicon.
- **Context window**: The maximum amount of text (tokens) the model can consider at once.
- **Token**: A chunk of text used by models (roughly a word piece; ~3-4 chars on average in English, varies).

## Intuition

A full-precision 7B model can be too large to run comfortably. Quantization is like compressing a high-resolution photo: smaller file, slightly less detail, but often good enough.

```
Model size intuition (rough):
7B params * 16-bit (2 bytes)  ~= 14 GB   (tight on 24 GB)
7B params * 4-bit  (0.5 byte) ~= 3.5 GB   (comfortable)
```

Ollama is the "easy button" (download + run). MLX-LM is the "Apple-native toolkit" (more control, useful later for LoRA fine-tuning).

## Formal explanation

### Memory estimate
For inference, approximate memory for weights:

$$
\text{memory (bytes)} \approx \text{num\_params} \times \frac{\text{bits\_per\_param}}{8}
$$

This excludes overhead (KV cache, runtime buffers, OS). So always leave headroom.

### Worked memory example
For a 7B model in 4-bit:

$$
7{,}000{,}000{,}000 \times \frac{4}{8} = 3{,}500{,}000{,}000 \text{ bytes} \approx 3.26 \text{ GiB}
$$

A 3B 4-bit model is ~1.4 GiB. These fit well on 24 GB unified memory.

### Runtimes

| Tool | Best for | Model format | Notes |
|---|---|---|---|
| Ollama | Easiest local chat/API | GGUF (managed) | Great default for local apps |
| MLX-LM | Apple-native inference + LoRA | MLX-converted/quantized | Excellent on M-series |
| llama.cpp | Low-level GGUF inference | GGUF | Very portable/efficient |
| HF Transformers | Python API, broad model support | safetensors/bin | Can be heavier |

## Worked example

Choosing a model for this Mac (24 GB unified):

- Need: quick local assistant for learning.
- Candidate: `llama3.2:3b` (4-bit) -> ~2 GB weights, fast.
- Candidate: `qwen2.5:7b` (4-bit) -> ~4-5 GB, better quality, slower.
- Avoid for now: 13B+ at high precision.

Pick `llama3.2:3b` for fast iteration; use 7B when quality matters.

## Code example

### 1) Ollama CLI

```bash
# Check Ollama is installed
ollama --version

# Pull a small model (downloads once)
ollama pull llama3.2:3b

# Run a one-off prompt
ollama run llama3.2:3b "Explain gradient descent in 2 sentences."

# List local models
ollama list
```

### 2) Ollama HTTP API (curl)

```bash
# Requires `ollama serve` running (Ollama app usually does this)
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:3b",
  "prompt": "Write one sentence defining a neural network.",
  "stream": false
}'
```

### 3) MLX-LM Python example

Save/run as `python modules/00_setup_and_tooling/notebooks/mlx_ollama_check.py` (MLX part runs only on Apple Silicon with mlx-lm installed):

```python
"""Check MLX/MLX-LM and Ollama availability (safe to run partially)."""

import shutil
import subprocess
import sys


def check_ollama() -> None:
    # Check if ollama CLI exists
    path = shutil.which("ollama")
    print("ollama path:", path)
    if not path:
        print("Ollama not found. Install from https://ollama.com")
        return

    # Print version
    proc = subprocess.run(["ollama", "--version"], capture_output=True, text=True, check=False)
    print("ollama version:", (proc.stdout or proc.stderr).strip())


def check_mlx() -> None:
    # MLX is Apple-Silicon specific
    try:
        import mlx.core as mx
        print("mlx version:", mx.__version__)
        # Tiny operation to confirm it works
        a = mx.array([1.0, 2.0, 3.0])
        print("mlx sum:", float(mx.sum(a).item()))
    except Exception as e:  # noqa: BLE001
        print("MLX check skipped/failed:", e)


def check_mlx_lm() -> None:
    try:
        import mlx_lm
        version = getattr(mlx_lm, "__version__", "unknown")
        print("mlx-lm version:", version)
        print("mlx-lm import: OK")
        # We do not load a model here to keep this check fast/light.
    except Exception as e:  # noqa: BLE001
        print("mlx-lm check skipped/failed:", e)


if __name__ == "__main__":
    print("Python:", sys.version)
    check_ollama()
    check_mlx()
    check_mlx_lm()
```

### 4) MLX-LM generation (when ready)

```bash
# Example (downloads model on first run). Use a small model.
python -m mlx_lm.generate \
  --model mlx-community/Llama-3.2-3B-Instruct-4bit \
  --prompt "Give me a 3-bullet summary of what machine learning is." \
  --max-tokens 120
```

## Common mistakes and pitfalls

- **Using too large a model**: causes slowdowns or memory pressure on 24 GB.
- **Confusing model size with disk size**: quantized runtime size differs from FP16 size.
- **Assuming Ollama is down when it's just not started**: open app or run `ollama serve`.
- **Not pinning model tag**: `model:latest` can change. Prefer explicit tags like `llama3.2:3b`.
- **Expecting identical answers**: LLM generation is stochastic unless temperature is 0.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 5".

- 🟢 Easy: Pull `llama3.2:3b` and ask it 3 questions.
- 🟡 Medium: Call the Ollama local API with `curl` and save the JSON response.
- 🔴 Hard: Compare response time/quality of a 3B vs 7B model on the same prompt (note memory usage).

## Recap

- Local LLMs are practical on a 24 GB M5 Mac when you use small quantized models.
- Quantization reduces memory by storing weights with fewer bits.
- Ollama is the easiest runtime; MLX-LM is Apple-native and useful for fine-tuning.
- Always leave memory headroom for context/runtime overhead.

### Self-check questions

1. Why does a 4-bit quantized model use less memory than a 16-bit model?
2. When would you choose Ollama over MLX-LM?
3. What is a context window?

## Further reading

- Ollama docs: https://github.com/ollama/ollama/tree/main/docs
- MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-lm
- GGUF/llama.cpp: https://github.com/ggml-org/llama.cpp
