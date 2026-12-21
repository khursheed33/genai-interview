# Lesson 09 — Quantization & Model Families

## Why it matters

A model's architecture tells you what it can compute, but **precision and format** often determine whether it can run on your machine at all. On a 24 GB Mac, quantization is the difference between "this model fits and is usable" and "this model swaps or crashes." You also need to choose the right model family and variant (base vs instruct) for the task.

## Prerequisites

- [Lesson 7: Pretraining & Scaling](07_pretraining_and_scaling.md)
- [Lesson 8: Inference & Sampling](08_inference_and_sampling.md)
- [Module 0: MLX and Ollama](../../00_setup_and_tooling/lessons/05_mlx_and_ollama.md)

## Key terms

- **Precision**: The numeric format used for model weights/activations (e.g., FP16, INT8, 4-bit).
- **FP16 / BF16**: 16-bit floating-point formats commonly used in training/inference.
- **Quantization**: Converting model weights (and sometimes activations) to lower-precision formats to reduce memory and often speed up inference.
- **4-bit quantization**: A quantized representation using roughly 4 bits per weight (with overhead/metadata in practice).
- **GGUF**: A file format commonly used for local LLM inference (especially with `llama.cpp`/Ollama ecosystems).
- **Base model**: A pretrained next-token model not specifically tuned for instruction following.
- **Instruct model**: A model fine-tuned to follow instructions/chat formats more reliably.
- **Model family**: A related series of models from one project/organization (e.g., Llama, Qwen, Gemma, Phi).
- **VRAM / unified memory budget**: The memory available for model weights and runtime activations/KV cache. On Apple Silicon, CPU/GPU share unified memory.

## Intuition

Quantization is like storing a high-resolution photo in a compressed format. You lose some detail, but the file is much smaller and easier to handle. For LLM weights, lower precision usually means:
- much smaller memory footprint
- faster local inference potential
- some quality loss (often acceptable, sometimes noticeable)

Model choice is a budget problem: quality vs speed vs memory. On a 24 GB Mac, a well-chosen 4-bit 7B/8B instruct model is often more useful than a larger model that barely fits.

## Formal explanation

### Memory estimate (weights only, rough)

$$
\text{Memory (bytes)} \approx N \times \frac{b}{8}
$$

where $N$ is parameter count and $b$ is bits per weight.

Examples (weights only):
- 7B params at 16-bit: $7,000,000,000 * 2 = 14,000,000,000$ bytes $\approx 13.04$ GB
- 7B params at 8-bit: $\approx 6.52$ GB
- 7B params at 4-bit: $\approx 3.26$ GB

Real runtime memory is higher because of:
- quantization metadata/overheads
- KV cache
- runtime buffers
- OS and other apps

### Base vs instruct

- **Base model**: good for completion-style tasks and as a starting point for fine-tuning.
- **Instruct model**: usually better for chat, Q&A, and following directions.
- Same family/size can feel very different depending on this.

### Choosing a model for a 24 GB Mac (practical guidance)

This is guidance, not a benchmark claim:
- **3B-8B 4-bit instruct**: usually the sweet spot for responsiveness and usability.
- **~13B 4-bit**: may run, but memory headroom and speed can be tight depending on context and app load.
- **Larger than that**: often impractical for comfortable local interactive use on 24 GB.

Also consider:
- context length need
- coding vs general chat vs reasoning
- latency tolerance
- tool ecosystem (Ollama/MLX/llama.cpp)

## Worked example

### Example 1: quantization math

For an 8B model:
- FP16 (16 bits): $8B * 2$ bytes = 16 GB (weights only)
- INT8 (8 bits): $8B * 1$ byte = 8 GB
- 4-bit: $8B * 0.5$ byte = 4 GB

A 4-bit quantized 8B model saves about 12 GB compared with FP16 weights alone.

### Example 2: 24 GB Mac budget (rough)

Suppose 24 GB unified memory total:
- macOS + apps already using ~6-8 GB
- leaves ~16-18 GB

A 7B FP16 model (~13 GB weights only) is already borderline before KV cache. A 7B 4-bit model (~3.3 GB weights only) leaves room for context and a smoother experience.

### Example 3: model selection scenario

Task: local coding assistant on a 24 GB MacBook Air.
- Need: decent instruction following, responsive latency
- Good starting point: a 7B/8B 4-bit instruct model from a strong open-weight family
- If outputs are too weak: try a better 7B/8B family or a higher-quality quantization before jumping to a much larger model

## Code example

Run: `python modules/06_transformers_and_llms/notebooks/08_quantization_intuition.py`  
Also see: `python modules/06_transformers_and_llms/notebooks/09_model_family_table.py`

```python
def weight_memory_gb(params_billions, bits_per_weight):
    bytes_total = params_billions * 1e9 * (bits_per_weight / 8)
    return bytes_total / (1024**3)

for bits in [16, 8, 4]:
    print(bits, "bits ->", weight_memory_gb(7, bits), "GB")
```

## Common mistakes and pitfalls

- **Comparing models by parameter count only**: quantization, tuning, and data quality matter.
- **Ignoring runtime overhead**: weights are not the whole memory story.
- **Using a base model for chat and blaming the model**: you may need an instruct variant.
- **Assuming 4-bit always ruins quality**: often it is a good tradeoff for local use.
- **Trusting tables as benchmarks**: model families change quickly; verify current model cards and benchmarks.

## Practice

See [exercises/06_exercises.md](../exercises/06_exercises.md) — Lesson 9.

- 🟢 Estimate memory for a 3B model at 16-bit and 4-bit.
- 🟡 Pick a model setup for a 24 GB Mac given a task and explain the tradeoffs.
- 🔴 Explain why an instruct model is usually better than a base model for chat assistants.

## Recap

- Quantization reduces model memory by lowering numeric precision.
- On a 24 GB Mac, 4-bit 3B-8B instruct models are often the practical default.
- Base vs instruct matters as much as family name.
- Use memory math as a guide, then validate with actual local runs.

### Self-check questions

1. Why does 4-bit quantization help local inference?
2. What is the difference between a base model and an instruct model?
3. Why is "fits in memory" not the same as "runs well"?

## Further reading

- GGUF format (llama.cpp project): https://github.com/ggml-org/llama.cpp
- Hugging Face quantization docs (overview): https://huggingface.co/docs/transformers/quantization/overview
- MLX documentation: https://ml-explore.github.io/mlx/build/html/index.html
- Ollama docs: https://ollama.com/docs
