"""Module 14 Notebook 02: Experiment tracking (offline, no MLflow server).

Run:
    python modules/14_mlops_and_deployment/notebooks/02_experiment_tracking.py
"""

from __future__ import annotations

import json
from pathlib import Path


def main() -> None:
    # Imagine we ran two training experiments and logged their metrics.
    # In real life this might go to MLflow/W&B; here we keep it in memory.
    runs = [
        {"name": "run_a", "accuracy": 0.82, "latency_ms": 120},
        {"name": "run_b", "accuracy": 0.86, "latency_ms": 180},
    ]

    print("=== All runs ===")
    for run in runs:
        print(f"  {run['name']}: accuracy={run['accuracy']:.2f}, latency_ms={run['latency_ms']}")

    # Deployment constraint: we only accept models fast enough for our SLA.
    latency_budget_ms = 150
    eligible = [r for r in runs if r["latency_ms"] <= latency_budget_ms]
    print(f"\n=== Eligible runs (latency_ms <= {latency_budget_ms}) ===")
    for run in eligible:
        print(f"  {run['name']} qualifies")

    # Among eligible runs, pick the one with the best accuracy.
    # max() with a key is a clean way to select "best by metric".
    chosen = max(eligible, key=lambda r: r["accuracy"])
    print(f"\nChosen run: {chosen['name']} (best accuracy among eligible)")

    # Persist the chosen run as a single JSON line (JSONL format).
    # Overwrite deterministically so repeated runs produce the same file.
    out_path = Path(__file__).resolve().parent / "outputs" / "runs.jsonl"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(chosen, sort_keys=True)
    out_path.write_text(line + "\n", encoding="utf-8")
    print(f"\nWrote chosen run to: {out_path}")
    print(f"File contents: {out_path.read_text(encoding='utf-8').rstrip()}")

    # In a real MLflow setup you might launch the UI like this:
    # mlflow ui

    # Self-checks.
    assert chosen["name"] == "run_a"
    assert out_path.exists()

    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
