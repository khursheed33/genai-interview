# Lesson 08 — Export to GGUF and Ollama

## Why it matters

After fine-tuning, you need a portable artifact you can run locally. A common path is: **fuse LoRA adapter** -> **export/convert to GGUF** -> **create an Ollama Modelfile** -> **serve**.

## Prerequisites

- [Lesson 06 — LoRA with MLX-LM](06_lora_with_mlx_lm.md)
- [Lesson 07 — Evaluation](07_evaluation_overfitting_forgetting.md)
- [Module 7: Ollama Basics](../../07_working_with_llms_locally/lessons/01_ollama_basics.md)

## Key terms

- **Fuse**: Merge adapter weights into base model weights to produce a standalone adapted model.
- **Export**: Writing a model/artifact into a deployable format.
- **GGUF**: A file format for efficient local LLM inference (used by llama.cpp/Ollama ecosystems).
- **Quantization**: Reducing numeric precision to shrink model size.
- **Modelfile**: Ollama configuration file defining base model, parameters, template, and system prompt.
- **Model tag**: A name/version label for a local model (e.g., `my-model:latest`).
- **Serving**: Making a model available to accept inference requests.
- **Artifact**: A saved file produced by training/export (weights, config, manifest).
- **Manifest**: Metadata file describing model/artifact contents.
- **Reproducibility**: Ability to recreate the same artifact from known inputs/config.

## Intuition

Training creates knowledge; export packages it for delivery.

```text
base + adapter -> fused model -> GGUF quantized file -> Modelfile -> ollama run
```

## Formal explanation

### Export path

1. **Fuse**: $W' = W + \frac{\alpha}{r}BA$ for adapted modules.
2. **Convert** to GGUF (and optionally quantize to Q4/Q5/Q8).
3. **Package** with Modelfile:
   - `FROM ./model.gguf`
   - `PARAMETER temperature 0.2`
   - `SYSTEM ...`
4. **Create/serve**: `ollama create` then `ollama run`.

### Why fuse before export

Adapters are separate deltas; many deployment runtimes expect a single merged weight set (or explicit adapter support). Fusing simplifies deployment.

## Worked example

You trained a LoRA adapter (20 MB) on a 3B base model.

- Fuse produces a full adapted model.
- Quantize to 4-bit GGUF: ~1.5–2.0 GB (weights) instead of much larger FP16.
- Modelfile sets temperature 0.2 and a system prompt.
- `ollama create support-bot -f Modelfile` makes it runnable.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/08_export_ollama_sim.py`

Real commands (reference):

```bash
# Fuse adapter (MLX-LM example)
# python -m mlx_lm.fuse --model <base_model> --adapter-path adapters --save-path fused_model

# Convert to GGUF (llama.cpp tooling example)
# python convert_hf_to_gguf.py fused_model --outfile model-f16.gguf

# Quantize (example)
# ./llama-quantize model-f16.gguf model-q4_k_m.gguf Q4_K_M

# Serve with Ollama
# ollama create my-model -f Modelfile
# ollama run my-model
```

The notebook creates an offline export bundle: manifest JSON, Modelfile, and a fake GGUF header file in `notebooks/outputs/`.

## Common mistakes and pitfalls

- **Skipping evaluation before export**: you may ship regressions.
- **Mismatched template**: model behaves differently than during training.
- **No version tag**: can't roll back.
- **Quantizing too aggressively**: quality drops.
- **Missing reproducibility metadata**: can't rebuild artifact.

## Practice

1. 🟢 Write a Modelfile that uses a local GGUF and sets temperature to 0.1.
2. 🟡 Explain why fusion is useful before GGUF export.
3. 🔴 Design a versioning scheme for three model releases with rollback.

## Recap

- Fuse adapters, export/quantize to GGUF, package with Modelfile, serve with Ollama.
- Keep manifests and versions for reproducibility and rollback.
- Evaluate before export and after quantization.

### Self-check questions

1. What does `ollama create` do?
2. Why keep a manifest?
3. What tradeoff does quantization introduce?

## Further reading

- Ollama Modelfile: https://ollama.com/docs/modelfile
- GGUF/llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX-LM fuse/export docs: https://github.com/ml-explore/mlx-lm
