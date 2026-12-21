# Lesson 03 — MLX-LM

## Why it matters

MLX-LM is an Apple-Silicon-focused way to run and experiment with LLMs using Apple's MLX framework. If you use a Mac (especially with unified memory), MLX-LM can offer a smooth local workflow for quantized models and quick prompt experiments. Understanding it gives you a second local-runtime option beyond Ollama and Hugging Face Transformers.

## Prerequisites

- [Module 0: MLX and Ollama](../../00_setup_and_tooling/lessons/05_mlx_and_ollama.md)
- [Module 6: Quantization & Model Families](../../06_transformers_and_llms/lessons/09_quantization_and_model_families.md)
- [Module 6: Inference & Sampling](../../06_transformers_and_llms/lessons/08_inference_and_sampling.md)

## Key terms

- **MLX**: An array and neural-network framework designed for Apple Silicon, with a NumPy-like API and lazy evaluation.
- **MLX-LM**: A package built on MLX for loading, generating, and (in some workflows) fine-tuning language models.
- **Unified memory**: Memory shared by CPU and GPU on Apple Silicon, which affects how you budget model size and context.
- **Quantized model**: A model stored with lower-precision weights (for example 4-bit) to reduce memory and often improve speed.
- **Prompt template**: The formatting rules that wrap system/user/assistant messages into the exact text tokens a model expects.
- **Chat template**: A model-specific structured prompt format (often Jinja-style in metadata) for multi-turn conversations.
- **Tokens per second (tok/s)**: A throughput metric measuring how many output tokens are generated per second.
- **Time to first token (TTFT)**: The delay before the first generated token appears after a prompt is submitted.
- **KV cache**: Cached attention keys/values reused during generation so the model does not recompute past tokens every step.

## Intuition

MLX-LM plays a role similar to Ollama (run local LLMs) but closer to a Python/ML workflow. You can think of it as:
- **Ollama**: "local model service" (easy API/CLI)
- **MLX-LM**: "Apple-Silicon-native LLM toolkit" (Python-friendly, good for experiments)

Because Apple Silicon uses unified memory, model weights, KV cache, and your Python process all compete for the same memory pool. A 4-bit quantized model often makes the difference between "runs comfortably" and "swaps or fails."

## Formal explanation

### Typical MLX-LM workflow

1. Pick a model that is compatible with MLX-LM (often a quantized variant).
2. Load model + tokenizer.
3. Format the prompt using the model's chat template.
4. Generate tokens with sampling parameters.
5. Measure performance (TTFT, tok/s) and adjust settings.

Real commands (examples; run only when MLX-LM and model files are available):

```bash
# Install (example)
# pip install mlx-lm

# Generate text with a local or hub model reference supported by mlx-lm
# python -m mlx_lm.generate --model mlx-community/Llama-3.2-3B-Instruct-4bit \
#   --prompt "Explain KV cache in 2 sentences" --max-tokens 80
```

### Prompt format matters

A base model and an instruction-tuned model may expect different prompt formatting. If you send raw text to a chat-tuned model that expects a chat template, quality can drop sharply.

Example (conceptual chat structure):
- system: behavior/rules
- user: request
- assistant: model response

The exact markers/tokens depend on the model family. MLX-LM/tokenizer metadata often provides the correct template.

### Performance tips on Apple Silicon

- **Prefer 4-bit quantized models** for 3B–8B local use on 24 GB machines.
- **Keep context length reasonable**; KV cache grows with context and layers.
- **Use smaller `max_tokens`** for quick iteration.
- **Batch size 1** for interactive local prompting.
- **Warm up once** before measuring throughput (first run may include load/compile overhead).

A rough throughput measurement:

$$
\text{tok/s} = \frac{\text{generated tokens}}{\text{generation time (s)}}
$$

This is not the same as TTFT. A model can have decent tok/s but poor TTFT (slow startup) or vice versa.

## Worked example

### Example 1: choosing a model for a 24 GB Mac

You want a local assistant that feels responsive.

- Option A: 8B model at 4-bit weights
  - weight memory rough estimate: $8\times 10^9 \times 4 / 8 = 4\times 10^9$ bytes $\approx 4$ GB
- Option B: 3B model at 4-bit weights
  - $3\times 10^9 \times 4 / 8 = 1.5\times 10^9$ bytes $\approx 1.5$ GB

Both can fit, but Option B usually leaves more room for long context, other apps, and faster iteration. On a 24 GB machine, 3B/4-bit is often the safest starting point.

### Example 2: throughput calculation

A prompt generates 60 tokens in 3.0 seconds after the first token appears.

$$
\text{tok/s} = 60 / 3.0 = 20\ \text{tok/s}
$$

If the first token took 1.2 seconds, then:
- TTFT = 1.2 s (startup/warmup/prefill feel)
- generation throughput = 20 tok/s (steady decode feel)

Both metrics matter for user experience.

## Code example

Run: `python modules/07_working_with_llms_locally/notebooks/03_mlx_lm_mock.py`

The script is an offline simulation (no MLX install or model download required). It demonstrates:
- model choice by memory budget,
- chat-template formatting,
- TTFT/tok/s metrics,
- a simple generation loop contract.

A real MLX-LM call is included as a comment in the script.

```python
# Real MLX-LM pattern (example, when installed):
# from mlx_lm import load, generate
# model, tokenizer = load("mlx-community/Llama-3.2-3B-Instruct-4bit")
# prompt = "Write a Python function to reverse a list."
# text = generate(model, tokenizer, prompt=prompt, max_tokens=100)
# print(text)
```

## Common mistakes and pitfalls

- **Ignoring prompt template**: using plain prompts with chat-tuned models can degrade output quality.
- **Comparing only tok/s**: TTFT also affects perceived responsiveness.
- **Oversized context**: long prompts/contexts consume memory and slow generation.
- **Assuming all quantized models are identical**: quantization method and model family both matter.
- **Benchmarking without warmup**: first-run numbers can mislead.

## Practice

1. 🟢 Compute the 4-bit weight memory for a 7B model.
2. 🟡 Explain why TTFT and tok/s can tell different stories about responsiveness.
3. 🔴 Draft a prompt-formatting checklist for testing a chat-tuned model locally.

## Recap

- MLX-LM is a practical Apple-Silicon-native path for local LLM experiments.
- Quantization, prompt formatting, and context length are the main levers for usable performance on a 24 GB Mac.
- Measure both TTFT and tokens/sec to understand user experience.
- Offline simulations can teach the workflow and metrics even without model downloads.

### Self-check questions

1. What is the difference between MLX and MLX-LM?
2. Why is 4-bit quantization especially helpful on laptops?
3. Which two timing metrics should you record when benchmarking local generation?

## Further reading

- MLX documentation: https://ml-explore.github.io/mlx/build/html/index.html
- MLX-LM GitHub repository: https://github.com/ml-explore/mlx-lm
- Apple ML research on MLX: https://github.com/ml-explore/mlx
