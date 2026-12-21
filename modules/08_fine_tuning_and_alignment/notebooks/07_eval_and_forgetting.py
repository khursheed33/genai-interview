"""Module 8 Notebook 07: Evaluation, overfitting, and forgetting (offline).

Run:
    python modules/08_fine_tuning_and_alignment/notebooks/07_eval_and_forgetting.py
"""

from __future__ import annotations


def delta(after: float, before: float) -> float:
    return round(after - before, 4)


def evaluate_gate(task_before: float, task_after: float, general_before: float, general_after: float,
                  min_task_gain: float = 0.05, max_general_drop: float = 0.03) -> dict:
    """Simple decision gate for accepting a fine-tuned model."""
    task_gain = delta(task_after, task_before)
    general_change = delta(general_after, general_before)
    accept = (task_gain >= min_task_gain) and (general_change >= -max_general_drop)
    return {
        "task_gain": task_gain,
        "general_change": general_change,
        "accept": accept,
        "reason": (
            "accept: task improved enough and regression is within limit"
            if accept
            else "reject/tune more: insufficient task gain or too much forgetting"
        ),
    }


def detect_overfitting(train_losses: list[float], val_losses: list[float]) -> bool:
    """Toy heuristic: train improves overall while validation gets worse after its best point."""
    if len(train_losses) < 2 or len(val_losses) < 2:
        return False
    train_down = train_losses[-1] < train_losses[0]
    min_val_idx = min(range(len(val_losses)), key=lambda i: val_losses[i])
    val_worse_after_best = min_val_idx < len(val_losses) - 1 and val_losses[-1] > val_losses[min_val_idx]
    return train_down and val_worse_after_best


def main() -> None:
    print("=== Before/after evaluation ===")
    before = {"task_accuracy": 0.62, "general_instruction_score": 0.88}
    after_a = {"task_accuracy": 0.84, "general_instruction_score": 0.74}  # forgetting
    after_b = {"task_accuracy": 0.79, "general_instruction_score": 0.86}  # better balance

    gate_a = evaluate_gate(before["task_accuracy"], after_a["task_accuracy"],
                           before["general_instruction_score"], after_a["general_instruction_score"])
    gate_b = evaluate_gate(before["task_accuracy"], after_b["task_accuracy"],
                           before["general_instruction_score"], after_b["general_instruction_score"])

    print("Baseline:", before)
    print("Candidate A:", after_a)
    print("  ->", gate_a)
    print("Candidate B:", after_b)
    print("  ->", gate_b)

    print("\n=== Overfitting signal (toy loss curves) ===")
    train_losses = [1.20, 0.90, 0.65, 0.45, 0.30]
    val_losses =   [1.25, 0.95, 0.80, 0.85, 0.95]
    print("train_losses:", train_losses)
    print("val_losses:  ", val_losses)
    print("overfitting detected:", detect_overfitting(train_losses, val_losses))

    print("\n=== Mitigation suggestions ===")
    suggestions = [
        "reduce learning rate or iterations",
        "mix general instruction examples with task examples",
        "use LoRA rank/alpha conservatively",
        "keep a fixed regression set and stop early",
    ]
    for s in suggestions:
        print("-", s)

    assert gate_a["accept"] is False
    assert gate_b["accept"] is True
    assert detect_overfitting(train_losses, val_losses) is True
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
