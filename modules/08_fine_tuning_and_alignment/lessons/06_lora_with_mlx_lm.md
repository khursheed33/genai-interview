# Lesson 06 — LoRA with MLX-LM

## Why it matters

On Apple Silicon, **MLX-LM** provides a practical local workflow for LoRA fine-tuning. This lesson shows the real commands and an offline simulation of the workflow so you can understand every step before running large models.

## Prerequisites

- [Lesson 03 — Full Fine-Tuning vs PEFT](03_full_finetuning_vs_peft.md)
- [Lesson 04 — SFT](04_sft_supervised_finetuning.md)
- [Module 7: MLX-LM](../../07_working_with_llms_locally/lessons/03_mlx_lm.md)

## Key terms

- **MLX**: Apple's array/model framework optimized for Apple Silicon.
- **MLX-LM**: MLX tooling for running and fine-tuning language models.
- **Adapter weights**: The small trained LoRA parameters saved separately from base model weights.
- **Base model**: The original pretrained model being adapted.
- **Fine-tune config**: Settings like learning rate, rank, batch size, iterations.
- **Iteration**: One optimizer update step.
- **Checkpoint**: Saved model/adapter state during training.
- **Fuse**: Merge adapter weights into base weights.
- **Quantized model**: Model stored with reduced precision (e.g., 4-bit) for memory efficiency.
- **Local inference**: Running generation on your own machine.

## Intuition

The workflow is:

```text
prepare data -> choose small base model -> train LoRA adapter -> evaluate -> fuse/export
```

You keep the base model frozen and save only adapter deltas.

## Formal explanation

A LoRA run config typically controls:
- `rank r`, `alpha`
- learning rate $\eta$
- batch size
- max sequence length
- number of iterations/epochs

Trainable adapter size remains $O(r(d_{in}+d_{out}))$ per adapted matrix. On a 24 GB Mac, this is why a 4-bit 1B–3B base model is feasible while full fine-tuning is not.

## Worked example

Example plan (conceptual):
- Base model: 3B instruct, 4-bit
- Data: 800 train / 100 val instruction examples
- LoRA: rank 8, alpha 16
- Iterations: 400, batch size 1, grad accumulation 8
- Result: adapter files only (MBs), not a full new 3B model copy

Memory intuition: 3B 4-bit weights ~1.5 GB plus overhead/KV cache; LoRA trainable params are tiny.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/06_mlx_lora_workflow.py`

Real commands (do not run automatically in this roadmap):

```bash
# Install (when ready)
# pip install mlx-lm

# Train LoRA (example)
# python -m mlx_lm.lora --model mlx-community/Llama-3.2-3B-Instruct-4bit \
#   --train --data ./data --iters 400 --batch-size 1 --lora-rank 8

# Generate with adapter
# python -m mlx_lm.generate --model mlx-community/Llama-3.2-3B-Instruct-4bit \
#   --adapter-path adapters --prompt "Explain LoRA briefly"
```

The notebook simulates config validation, adapter file creation, and a mock training log offline.

## Common mistakes and pitfalls

- **Starting too large**: use 1B–3B 4-bit first on 24 GB.
- **No validation data**: can't detect overfitting.
- **Too many iterations**: memorizes tiny dataset.
- **Mismatched chat format**: train/infer format must match.
- **Forgetting to save adapter config**: hard to reproduce.

## Practice

1. 🟢 List the 5 main steps in an MLX-LM LoRA workflow.
2. 🟡 Choose rank, iterations, and batch size for a 500-example dataset and justify.
3. 🔴 Explain why adapter files are much smaller than full-model checkpoints.

## Recap

- MLX-LM enables local LoRA workflows on Apple Silicon.
- Train small adapters on a quantized base model.
- Keep commands/configs reproducible and validate on held-out data.
- Offline simulation helps understand the workflow before real runs.

### Self-check questions

1. What does `--adapter-path` represent?
2. Why use a 4-bit base model?
3. What should you check before long training runs?

## Further reading

- MLX-LM LoRA docs: https://github.com/ml-explore/mlx-lm/blob/main/mlx_lm/LORA.md
- MLX framework: https://ml-explore.github.io/mlx/build/html/index.html
- Apple MLX examples: https://github.com/ml-explore/mlx-examples
