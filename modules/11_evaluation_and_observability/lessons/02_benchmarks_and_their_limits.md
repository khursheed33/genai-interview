# Lesson 02 — Benchmarks and Their Limits

## Why it matters

Public benchmarks are useful signals, but they do not measure your task. Understanding their limits prevents false confidence.

## Prerequisites

- [Lesson 01 — Why Evaluation Matters](01_why_evaluation_matters.md)

## Key terms

- **Benchmark**: A standardized dataset and metric for comparing systems.
- **Leaderboard**: Ranking of models/systems on a benchmark.
- **Contamination**: Benchmark examples appearing in model training data.
- **Overfitting to a benchmark**: Tuning so heavily to a benchmark that real-world quality doesn't improve.
- **Task-specific eval**: Evaluation built for your actual users/tasks.
- **Metric gaming**: Improving the measured number without improving real quality.
- **Generalization**: Performance on unseen real tasks.
- **Human baseline**: Human performance on the same task.
- **Holdout set**: Data not used during tuning.

## Intuition

A benchmark is like a standardized exam. It can compare students, but passing it doesn't prove they can do your specific job.

## Formal explanation

Benchmarks help with:
- model selection shortlist
- tracking broad capability trends
- reproducible comparisons

They fail at:
- your private domain
- your exact output contract
- freshness/privacy requirements
- safety in your deployment context

Contamination: if model trained on test questions, score is inflated.

### Practical approach

1. Use public benchmarks to shortlist.
2. Build your own task-specific golden set.
3. Keep a holdout set never used for tuning.
4. Report multiple metrics, not one.

## Worked example

Model A scores 90 on a public QA benchmark but fails 40% of your company's policy questions. Model B scores 82 but passes 95% with correct citations. Choose B for your RAG app.

## Code example

Run: `python modules/11_evaluation_and_observability/notebooks/02_benchmark_caveats.py`

The script shows how benchmark rank can disagree with task-specific rank.

## Common mistakes and pitfalls

- **Choosing solely by leaderboard**: wrong for your task.
- **Tuning on holdout**: destroys its value.
- **Ignoring contamination**: inflated scores.
- **Single metric**: hides tradeoffs.
- **Copying benchmark prompts blindly**: may violate your format.

## Practice

1. 🟢 What is contamination?
2. 🟡 Why keep a holdout set?
3. 🔴 Give an example of metric gaming in a support chatbot.

## Recap

- Benchmarks are useful but limited.
- Task-specific eval should drive product decisions.
- Protect holdout sets from tuning.

### Self-check questions

1. What can benchmarks tell you?
2. What can't they tell you?
3. Why report multiple metrics?

## Further reading

- HELM benchmark: https://crfm.stanford.edu/helm/latest/
- BIG-bench: https://github.com/google/BIG-bench
- "Evaluating Large Language Models Trained on Code" (HumanEval): https://arxiv.org/abs/2107.03374
