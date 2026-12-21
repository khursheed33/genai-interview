# Lesson 02 — Hugging Face Transformers Local

## Why it matters

Hugging Face Transformers is the standard Python interface for loading many open models, tokenizers, and generation pipelines. Even when you eventually serve models through Ollama or MLX, you need to understand the Transformers workflow to debug tokenization, control generation, inspect model configs, and run local experiments reproducibly.

## Prerequisites

- [Module 0: Hugging Face Ecosystem](../../00_setup_and_tooling/lessons/06_hugging_face_ecosystem.md)
- [Module 6: Build a Mini-GPT](../../06_transformers_and_llms/lessons/06_build_mini_gpt.md)
- [Module 6: Inference & Sampling](../../06_transformers_and_llms/lessons/08_inference_and_sampling.md)

## Key terms

- **Hugging Face Transformers**: A Python library that provides model classes, tokenizers, and utilities for loading and running Transformer models.
- **Tokenizer**: A component that converts text to token IDs and back, using a model-specific vocabulary and rules.
- **Model ID**: The repository identifier for a model on the Hugging Face Hub (for example, `gpt2` or an org/model name).
- **`AutoTokenizer` / `AutoModelForCausalLM`**: Convenience classes that load the correct tokenizer/model implementation for a given model ID.
- **Device**: Where tensors/model parameters live (CPU, CUDA GPU, or Apple `mps`).
- **`generate()`**: A high-level method for autoregressive text generation with sampling/decoding options.
- **Attention mask**: A tensor indicating which tokens are real vs padding so the model ignores padding tokens.
- **Padding**: Adding filler tokens so sequences in a batch share the same length.
- **Truncation**: Cutting input text/tokens to fit a maximum length.
- **`torch.no_grad()`**: A context manager that disables gradient tracking to reduce memory and speed up inference.

## Intuition

Running a local Transformer model is like operating a small machine with two adapters:

1. **Tokenizer adapter** (text <-> token IDs)
2. **Model adapter** (token IDs -> logits -> next token)

Most bugs happen at the adapters: wrong device, wrong padding/truncation settings, or mismatched tokenizer/model. The model math may be fine, but the input contract is broken.

On Apple Silicon, device placement matters. A model on CPU works but may be slower; MPS can accelerate many operations, but not every model/feature is equally optimized. Good local workflows make device choice explicit and include fallbacks.

## Formal explanation

### Typical local generation flow

1. Load tokenizer and model (from local cache or local path).
2. Tokenize prompt into tensors (`input_ids`, maybe `attention_mask`).
3. Move tensors/model to the target device.
4. Call `generate()` under `torch.no_grad()`.
5. Decode generated token IDs back to text.

Conceptually:

```python
inputs = tokenizer(prompt, return_tensors="pt")
inputs = {k: v.to(device) for k, v in inputs.items()}
outputs = model.generate(**inputs, max_new_tokens=50)
text = tokenizer.decode(outputs[0], skip_special_tokens=True)
```

### Device placement (CPU/MPS)

On macOS with PyTorch:
- `cpu` always available
- `mps` available on Apple Silicon when PyTorch MPS backend is available

A safe pattern:
- choose `mps` if available, else `cpu`
- move both model and input tensors to the same device
- if an MPS op fails for a specific model, fall back to CPU

### Memory tips (local)

- Use smaller models (for learning, even tiny GPT-2 scale is enough).
- Use `torch.no_grad()` for inference.
- Limit `max_new_tokens` and context length.
- Use batch size 1 when experimenting.
- Use `dtype=torch.float16` or `bfloat16` when supported (tradeoff: speed/memory vs numeric behavior).
- Clear unused variables and caches in long sessions.

### `transformers` pipeline vs manual control

- **Pipeline**: fast for demos (`pipeline("text-generation", model=...)`).
- **Manual tokenizer + model**: better for learning and debugging because you see every step.

For this module's learning goals, manual control is more educational.

## Worked example

### Example 1: token budget

A prompt tokenizes to 120 tokens. You set `max_new_tokens=80`.

- Total generated sequence length (roughly) = 120 + 80 = 200 tokens (plus special tokens depending on tokenizer/model).
- If the model's max context is 256, this is safe.
- If the prompt grows to 220 tokens, generation may truncate or fail depending on settings.

This is why prompt length and `max_new_tokens` must be planned together.

### Example 2: device mismatch

You load the model on MPS but forget to move `input_ids` (still on CPU). PyTorch raises a device mismatch error because tensor operations require operands on compatible devices.

Fix: move the whole input batch to the model device.

### Example 3: deterministic vs sampled generation

For the same prompt:
- `do_sample=False` (greedy) gives stable, repeatable outputs.
- `do_sample=True, temperature=0.9, top_p=0.95` gives more varied outputs.

For structured extraction tasks, prefer deterministic/low-randomness settings.

## Code example

Run: `python modules/07_working_with_llms_locally/notebooks/02_transformers_offline_pattern.py`

This script is an **offline simulation** of the Transformers local workflow (no model download). It teaches the real contract:
- prompt -> token IDs -> model device placement -> generation settings -> decoded text
- CPU/MPS device selection logic (with safe fallback)
- attention mask and truncation handling

The script also includes commented real Hugging Face code you can run later when models are cached locally.

```python
# Real pattern (run later with a local/cached model):
# from transformers import AutoTokenizer, AutoModelForCausalLM
# import torch
# device = "mps" if torch.backends.mps.is_available() else "cpu"
# tok = AutoTokenizer.from_pretrained("gpt2")
# model = AutoModelForCausalLM.from_pretrained("gpt2").to(device)
# inputs = tok("Hello", return_tensors="pt")
# inputs = {k: v.to(device) for k, v in inputs.items()}
# out = model.generate(**inputs, max_new_tokens=20, do_sample=False)
# print(tok.decode(out[0], skip_special_tokens=True))
```

## Common mistakes and pitfalls

- **Model/tokenizer mismatch**: always load tokenizer and model from the same model ID/path.
- **Device mismatch**: model and tensors must be on the same device.
- **No padding token handling**: some GPT-style tokenizers need a pad token configured for batched generation.
- **Ignoring truncation**: long prompts silently break workflows if you don't plan context limits.
- **Downloading during lessons unintentionally**: for reproducible local practice, use cached models or offline simulations.

## Practice

1. 🟢 Write the 5-step local generation flow from memory.
2. 🟡 Given a 300-token prompt and a 512-token context window, compute the maximum safe `max_new_tokens`.
3. 🔴 Debug a hypothetical script that fails with a CPU/MPS device mismatch and missing pad token; list the fixes in order.

## Recap

- Hugging Face Transformers local inference is mostly about getting the input/output contract right.
- Tokenizer, device placement, and generation settings determine whether a run is correct and efficient.
- On Apple Silicon, MPS can help, but explicit device handling and CPU fallback are good engineering practice.
- Offline simulations are useful for learning the workflow before running large models.

### Self-check questions

1. Why should tokenizer and model come from the same model ID?
2. What does `torch.no_grad()` improve during inference?
3. What two limits must fit inside the model context window?

## Further reading

- Hugging Face Transformers docs: https://huggingface.co/docs/transformers/index
- Generation with LLMs (HF docs): https://huggingface.co/docs/transformers/main/en/llm_tutorial
- PyTorch MPS backend notes: https://pytorch.org/docs/stable/notes/mps.html
