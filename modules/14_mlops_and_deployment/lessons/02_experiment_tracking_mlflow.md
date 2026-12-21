# Lesson 02 — Experiment Tracking with MLflow

## Why it matters

When you try several model settings, it becomes easy to forget which run produced which result. A consistent tracking system turns trial-and-error into evidence. It lets you compare runs fairly, justify choices (such as picking a slightly less accurate but faster model), and reproduce good results later.

## Prerequisites

- [Module 3: Classical ML](../../03_classical_ml/README.md)
- [Module 4: Deep Learning Fundamentals](../../04_deep_learning_fundamentals/README.md)
- [Module 11: Evaluation and Observability](../../11_evaluation_and_observability/README.md)

## Key terms

- **Experiment**: A named group of related runs that share a goal, such as comparing models for the same task.
- **Run**: One recorded execution of a workflow (for example, one training attempt) with its settings and results.
- **Parameter**: An input setting chosen for a run, such as a learning rate or maximum depth.
- **Metric**: A measured outcome of a run, such as accuracy or latency.
- **Artifact**: A file or bundle produced by a workflow, such as a model file, plot, or evaluation report.
- **Tag**: A small label (usually a key-value pair) attached to a run to help organize and filter runs.
- **Tracking UI**: A visual interface for browsing experiments, runs, parameters, metrics, and artifacts.
- **MLflow**: An open-source experiment tracker used to record and compare machine learning runs.

## Intuition

Imagine testing two recipes. Each attempt is a **run**. The oven temperature you chose is a **parameter**. The taste score and cooking time are **metrics**. The written recipe card is an **artifact**. Grouping all attempts for the same dish is an **experiment**.

Experiment tracking is the habit of writing all of this down in a structured way so you can compare attempts later without guessing.

```text
experiment: "sentiment-classifier"
  run A: params={...} metrics={accuracy=..., latency_ms=...}
  run B: params={...} metrics={accuracy=..., latency_ms=...}
```

## Formal explanation

An experiment tracker stores records with a simple structure:

- **Run metadata**: run ID, experiment name, timestamps, tags
- **Parameters**: key-value inputs (usually strings/numbers)
- **Metrics**: key-value measurements (numbers)
- **Artifacts**: files produced by the run

Model selection can be written as a constrained choice. For example, choose the run with the highest accuracy among runs that satisfy a latency limit:

`choose argmax(accuracy) over runs where latency_ms <= 150`

This makes tradeoffs explicit. A run that is "best" on one metric may be rejected because it fails a constraint that matters for the application.

**MLflow** is a popular tool that provides this structure and a tracking UI. It is optional in this lesson: the key idea is the data model. We can simulate the same records locally using plain Python data structures and files.

## Worked example

You run two training attempts for the same experiment:

- **Run A**: accuracy = 0.82, latency = 120 ms
- **Run B**: accuracy = 0.86, latency = 180 ms

A product constraint requires latency <= 150 ms.

Check the constraint for each run:

- Run A: 120 <= 150 is true (passes)
- Run B: 180 <= 150 is false (fails)

Only Run A satisfies the constraint, so Run A is selected even though Run B has higher accuracy.

The accuracy difference is:

- 0.86 - 0.82 = 0.04 (4 percentage points)

But the latency difference is:

- 180 - 120 = 60 ms (Run B is 60 ms slower)

Because the 150 ms limit is a hard requirement in this example, the extra 0.04 accuracy does not outweigh the 60 ms latency increase.

## Code example

Run: `python modules/14_mlops_and_deployment/notebooks/02_experiment_tracking.py`

```python
# Simulate a tiny experiment-tracking record system using only the standard library.
import json
from pathlib import Path

# Two runs from the same experiment. In real tracking, IDs are usually generated.
runs = [
    {
        "run_id": "run_a",
        "experiment": "sentiment-classifier",
        "parameters": {"model": "logreg", "max_features": 5000},
        "metrics": {"accuracy": 0.82, "latency_ms": 120},
        "tags": {"owner": "student", "notes": "baseline"},
    },
    {
        "run_id": "run_b",
        "experiment": "sentiment-classifier",
        "parameters": {"model": "small-tree", "max_depth": 10},
        "metrics": {"accuracy": 0.86, "latency_ms": 180},
        "tags": {"owner": "student", "notes": "higher accuracy"},
    },
]

# Selection rule: maximize accuracy, but only among runs that meet the latency limit.
latency_limit_ms = 150
eligible_runs = [run for run in runs if run["metrics"]["latency_ms"] <= latency_limit_ms]

if not eligible_runs:
    raise ValueError("No runs meet the latency constraint.")

# max() picks the run with the highest accuracy among eligible runs.
selected_run = max(eligible_runs, key=lambda run: run["metrics"]["accuracy"])

print("Eligible runs (latency <= 150 ms):", [run["run_id"] for run in eligible_runs])
print("Selected run:", selected_run["run_id"])
print("Selected accuracy:", selected_run["metrics"]["accuracy"])
print("Selected latency_ms:", selected_run["metrics"]["latency_ms"])

# Write a JSON Lines record (one JSON object per line) for later inspection.
output_dir = Path("outputs")
output_dir.mkdir(parents=True, exist_ok=True)
output_path = output_dir / "runs.jsonl"

record = {
    "experiment": selected_run["experiment"],
    "selected_run_id": selected_run["run_id"],
    "selection_rule": "max accuracy with latency_ms <= 150",
    "metrics": selected_run["metrics"],
    "parameters": selected_run["parameters"],
}

with output_path.open("w", encoding="utf-8") as f:
    f.write(json.dumps(record) + "\n")

print("Wrote record to:", output_path)

# Real MLflow UI command (reference only; MLflow is not required for this lesson):
# mlflow ui
```

## Common mistakes and pitfalls

- **Tracking only the best run**: Failed or mediocre runs contain useful information about what does not work.
- **Comparing metrics without constraints**: Accuracy alone can hide latency, memory, or cost problems.
- **Changing many parameters at once**: It becomes unclear which change caused the result.
- **Forgetting artifacts**: Metrics without the saved model or report can be hard to reproduce or audit.
- **Using inconsistent names**: If one run logs `acc` and another logs `accuracy`, comparisons become messy.

## Practice

1. 🟢 Name two parameters and two metrics you might record for a text classification run.
2. 🟡 A run has accuracy 0.90 and latency 200 ms. Another has accuracy 0.85 and latency 90 ms. Which one would you choose under a 100 ms limit? Show the comparison.
3. 🔴 Design a simple run record schema (fields only) for an experiment that compares three models. Include metadata, parameters, metrics, and tags.

## Recap

- Experiment tracking records runs so model comparisons are structured and repeatable.
- A run stores parameters, metrics, artifacts, and tags inside an experiment.
- Selection rules should include real constraints, not just a single score.

### Self-check questions

1. What is the difference between a parameter and a metric?
2. Why can the highest-accuracy run be the wrong choice?
3. What does a tracking UI make easier compared with reading raw files manually?

## Further reading

- [MLflow Documentation: Tracking](https://mlflow.org/docs/latest/ml/tracking/)
- [MLflow Documentation: Tracking UI](https://mlflow.org/docs/latest/ml/tracking/#tracking-ui)
- [Google Developers, "Machine Learning Foundational Courses: Testing and Debugging"](https://developers.google.com/machine-learning/testing-debugging)
