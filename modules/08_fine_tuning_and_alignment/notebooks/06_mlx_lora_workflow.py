"""Module 8 Notebook 06: MLX-LM LoRA workflow simulation (offline).

This script does NOT download models and does NOT call MLX.
It simulates the workflow artifacts and checks.

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/06_mlx_lora_workflow.py
"""

from __future__ import annotations

import json
from pathlib import Path


def validate_config(cfg: dict) -> list[str]:
    """Return a list of validation errors (empty means OK)."""
    errors: list[str] = []
    if cfg["lora_rank"] <= 0:
        errors.append("lora_rank must be > 0")
    if cfg["learning_rate"] <= 0 or cfg["learning_rate"] > 1e-2:
        errors.append("learning_rate should be in (0, 1e-2] for safe small-model LoRA")
    if cfg["batch_size"] < 1:
        errors.append("batch_size must be >= 1")
    if cfg["iters"] < 1:
        errors.append("iters must be >= 1")
    if cfg["max_seq_length"] < 128:
        errors.append("max_seq_length too small for instruction examples")
    return errors


def simulate_training_log(iters: int) -> list[dict]:
    """Create a tiny deterministic 'loss curve' for demonstration."""
    # Synthetic decreasing loss with small noise-like wiggles (deterministic).
    logs = []
    loss = 2.2
    for step in range(10, iters + 1, 10):
        loss = loss * 0.93 + 0.01 * ((step % 20) / 20)
        logs.append({"iter": step, "train_loss": round(loss, 4)})
    return logs


def main() -> None:
    out_dir = Path(__file__).resolve().parent / "outputs" / "mlx_lora_sim"
    out_dir.mkdir(parents=True, exist_ok=True)

    config = {
        "base_model": "mlx-community/Llama-3.2-3B-Instruct-4bit (example, not downloaded)",
        "data_dir": "./data",
        "lora_rank": 8,
        "lora_alpha": 16,
        "learning_rate": 1e-4,
        "batch_size": 1,
        "grad_accumulation": 8,
        "max_seq_length": 1024,
        "iters": 100,
        "seed": 42,
    }

    print("=== MLX-LM LoRA workflow (simulation) ===")
    print("Real command (reference only, not executed):")
    print(
        "python -m mlx_lm.lora --model <base_model> --train --data ./data "
        "--iters 100 --batch-size 1 --lora-rank 8 --learning-rate 1e-4"
    )

    errors = validate_config(config)
    print("\nConfig validation errors:", errors)
    if errors:
        raise SystemExit("Invalid config")

    # Simulate adapter output files (small JSON/metadata only).
    adapter_config = {
        "rank": config["lora_rank"],
        "alpha": config["lora_alpha"],
        "target_modules": ["q_proj", "v_proj"],
        "base_model": config["base_model"],
    }
    (out_dir / "adapter_config.json").write_text(json.dumps(adapter_config, indent=2), encoding="utf-8")
    (out_dir / "adapters.safetensors").write_text("SIMULATED ADAPTER WEIGHTS (not real)\n", encoding="utf-8")

    logs = simulate_training_log(config["iters"])
    (out_dir / "train_log.json").write_text(json.dumps(logs, indent=2), encoding="utf-8")

    print("\nSimulated training log (first 3 / last 1):")
    for row in logs[:3] + logs[-1:]:
        print(row)

    # Show why adapters are small (math only).
    d_in = d_out = 4096
    r = config["lora_rank"]
    per_matrix = r * (d_in + d_out)
    adapted_matrices = 32  # example
    total = per_matrix * adapted_matrices
    print("\nAdapter parameter estimate:")
    print(f"per adapted matrix: {per_matrix:,} params")
    print(f"{adapted_matrices} matrices: {total:,} params")

    print(f"\nWrote simulated artifacts to: {out_dir}")
    assert (out_dir / "adapter_config.json").exists()
    assert logs[-1]["train_loss"] < logs[0]["train_loss"]
    print("All checks passed.")


if __name__ == "__main__":
    main()
