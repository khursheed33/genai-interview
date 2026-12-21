"""Module 11 Notebook 02: Benchmark vs task-specific eval (offline).

Run:
    python modules/11_evaluation_and_observability/notebooks/02_benchmark_caveats.py
"""

from __future__ import annotations


def main() -> None:
    models = {
        "A": {"benchmark": 90, "task": 62, "citation": 0.55},
        "B": {"benchmark": 82, "task": 95, "citation": 0.96},
    }

    print("=== Benchmark vs task-specific scores ===")
    leaderboard_winner = max(models, key=lambda m: models[m]["benchmark"])
    task_winner = max(models, key=lambda m: models[m]["task"])

    for name, scores in models.items():
        print(f"{name}: benchmark={scores['benchmark']} task={scores['task']} citation={scores['citation']}")

    print(f"\nLeaderboard winner: {leaderboard_winner}")
    print(f"Task-specific winner: {task_winner}")

    # Show how tuning on holdout inflates perceived quality.
    tuned_on_holdout = {"benchmark": 94, "task": 63, "citation": 0.58}
    print(f"\nModel A after 'tuning' on public benchmark: {tuned_on_holdout}")
    print("Higher benchmark, but task/citation barely improve -> likely overfit/contamination risk.")

    assert leaderboard_winner == "A"
    assert task_winner == "B"
    assert tuned_on_holdout["benchmark"] > models["A"]["benchmark"]
    assert tuned_on_holdout["task"] < models["B"]["task"]
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
