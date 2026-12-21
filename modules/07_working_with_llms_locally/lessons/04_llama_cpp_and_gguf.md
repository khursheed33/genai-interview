# Lesson 04 — llama.cpp and GGUF

## Why it matters

When you run LLMs locally, model format matters as much as model architecture. `llama.cpp` and the GGUF format make it practical to run quantized models on laptops and desktops, including Macs. Understanding GGUF and quantization lets you estimate memory, choose the right model file, and debug why one model runs smoothly while another crashes or crawls.

## Prerequisites

- [Module 6: Quantization & Model Families](../../06_transformers_and_llms/lessons/09_quantization_and_model_families.md)
- [Module 0: MLX and Ollama](../../00_setup_and_tooling/lessons/05_mlx_and_ollama.md)
- [Module 2: Information Theory](../../02_math_foundations/lessons/07_information_theory.md) (helpful for quantization intuition)

## Key terms

- **llama.cpp**: A C/C++ inference project focused on efficient local LLM inference, especially with quantized models.
- **GGUF**: A file format for storing LLM weights and metadata in a single package used widely by `llama.cpp` ecosystems.
- **Quantization**: Representing model weights with fewer bits (e.g., 8-bit, 4-bit) to reduce memory and sometimes increase speed.
- **Bit width**: The number of bits used per value (e.g., 16-bit, 8-bit, 4-bit).
- **Weight**: A learned parameter in the neural network; weights make up most of an LLM's file size.
- **Quantization error**: The difference between an original value and its quantized/dequantized approximation.
- **Perplexity**: A language-model quality metric (lower is better on the same evaluation setup); often used to compare quantization quality loss.
- **Metadata**: Extra information stored in a model file (architecture, tokenizer info, context length, quantization details).
- **Offloading**: Moving some computation/layers to an accelerator (GPU/Metal) while others remain on CPU.
- **Memory budget**: The practical limit of RAM/unified memory available for model weights, KV cache, and runtime overhead.

## Intuition

Full-precision model weights are like high-resolution photos: detailed but large. Quantization is like saving a compressed version. You lose some precision, but the file gets much smaller and easier to load.

For local LLMs, this tradeoff is often worth it. A 7B model in 16-bit might be too heavy for comfortable use on a laptop, while a 4-bit GGUF version may run well with acceptable quality.

GGUF is the container that carries the quantized weights plus the metadata needed to run them correctly. `llama.cpp` is one of the main engines that knows how to load and execute those GGUF files efficiently.

## Formal explanation

### GGUF and why it exists

GGUF (successor to older GGML-era formats) stores:
- tensor weights (possibly quantized)
- model architecture metadata
- tokenizer/model config metadata
- quantization information

This "single-file + metadata" design makes local distribution and loading simpler than scattering many files and custom scripts.

### Memory math (weights only)

A rough estimate for weight storage is:

$$
\text{weight bytes} \approx \text{num\_params} \times \frac{\text{bits\_per\_weight}}{8}
$$

Examples (weights only, ignoring overhead):

- 3B params at 16-bit (FP16/BF16): $3,000,000,000 \times 2 = 6,000,000,000$ bytes $\approx 6.0$ GB
- 3B params at 8-bit: $3,000,000,000 \times 1 = 3.0$ GB
- 3B params at 4-bit: $3,000,000,000 \times 0.5 = 1.5$ GB

For a 7B model:
- 16-bit: $\approx 14$ GB
- 8-bit: $\approx 7$ GB
- 4-bit: $\approx 3.5$ GB

These are **weight-only** estimates. Real runtime memory also includes:
- KV cache (depends on context length, layers, batch size)
- activations/scratch buffers
- OS and application overhead

### Quantization levels and naming (practical view)

You will often see GGUF names like `Q4_K_M`, `Q5_K_M`, `Q8_0`, etc. The exact schemes differ, but the practical pattern is:
- lower bits (`Q4*`) = smaller/faster, more quality loss risk
- medium (`Q5*`, `Q6*`) = balance
- higher (`Q8*`) = closer to original, larger memory use

Do not memorize every label first. Start with the tradeoff:
- need it to fit/run? try 4-bit
- need better quality? try 5-bit or 6-bit
- need near-original behavior and have memory? try 8-bit

### Quantization error (toy numeric view)

Suppose an original weight is $0.137$ and a coarse quantizer rounds to steps of $0.05$.

- quantized value = $0.15$
- absolute error = $|0.15 - 0.137| = 0.013$

One small error is harmless, but billions of weights create cumulative approximation effects. That's why we evaluate quantized models on tasks/perplexity, not just file size.

## Worked example

### Example 1: Can a 7B 4-bit model fit on a 24 GB Mac?

Weight-only estimate:
$$
7B \times 4\text{ bits} = 7,000,000,000 \times 0.5\ \text{bytes} = 3.5\ \text{GB}
$$

Budgeting:
- weights: ~3.5 GB
- runtime + KV cache + OS/apps: often several GB more

Total might land around 6–10+ GB depending on context and runtime. This usually fits on a 24 GB machine, which matches real-world experience.

### Example 2: 3B at 4-bit vs 8-bit

- 3B 4-bit weights: 1.5 GB
- 3B 8-bit weights: 3.0 GB

Difference = 1.5 GB (weights only). That extra memory may be better spent on a longer context window or running another app. If quality is close for your task, 4-bit is a strong default.

### Example 3: quantization error summary

Original weights: `[0.12, -0.33, 0.48, -0.05]`  
Quantized (step 0.1): `[0.1, -0.3, 0.5, -0.1]`

Absolute errors: `[0.02, 0.03, 0.02, 0.05]`
- mean absolute error = $(0.02 + 0.03 + 0.02 + 0.05) / 4 = 0.03$

This tiny example shows how quantization is "close but not exact." Real schemes are more sophisticated than uniform rounding, but the intuition holds.

## Code example

Run: `python modules/07_working_with_llms_locally/notebooks/04_gguf_quant_math.py`

The script uses NumPy to:
- compute weight-memory estimates for different model sizes/bit widths,
- simulate quantization error on a small vector,
- print a practical recommendation table for a 24 GB Mac.

Real `llama.cpp` commands (examples; run only when llama.cpp and a GGUF file are available):

```bash
# Example: run a GGUF model with llama.cpp CLI (path names vary by build)
# ./llama-cli -m ./models/llama-3.2-3b-instruct-q4_k_m.gguf -p "Hello" -n 128

# Example: start local server mode
# ./llama-server -m ./models/llama-3.2-3b-instruct-q4_k_m.gguf -c 4096
```

## Common mistakes and pitfalls

- **Confusing file size with runtime memory**: file size is a clue, but runtime memory can be higher.
- **Ignoring context length**: larger context increases KV cache memory.
- **Assuming lower-bit always bad**: for many tasks, Q4 is good enough and much more usable.
- **Comparing quantization levels on different prompts/tasks**: evaluate on your actual use case.
- **Forgetting metadata/template compatibility**: a GGUF file still needs the correct prompt format for the model.

## Practice

1. 🟢 Compute weight-only memory for a 13B model at 4-bit and 8-bit.
2. 🟡 A 7B Q4 model fits weights, but crashes at long context. Explain why.
3. 🔴 Choose a GGUF quantization for (a) coding assistant, (b) summarization on battery, (c) quality-sensitive extraction, and justify each.

## Recap

- `llama.cpp` is a practical local inference engine; GGUF is a common model file format used with it.
- Weight memory scales linearly with parameter count and bit width.
- Quantization reduces size/memory at the cost of approximation error; the right level depends on your task.
- On a 24 GB Mac, 3B–8B 4-bit models are often the sweet spot.

### Self-check questions

1. What does GGUF store besides weights?
2. Why is a 4-bit 7B model much easier to run locally than a 16-bit 7B model?
3. What runtime factor besides weights can cause out-of-memory issues?

## Further reading

- llama.cpp repository: https://github.com/ggml-org/llama.cpp
- GGUF format overview (llama.cpp docs): https://github.com/ggml-org/llama.cpp/blob/master/docs/gguf.md
- Hugging Face GGUF guide: https://huggingface.co/docs/hub/en/gguf
