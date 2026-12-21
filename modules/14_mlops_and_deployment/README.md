# Module 14 — MLOps & Deployment

## Goals

- Understand the ML lifecycle, reproducibility, and experiment tracking.
- Serve models/LLMs behind clean FastAPI endpoints.
- Containerize services with Docker and add basic monitoring.
- Build CI checks for ML code, data, and model behavior.
- Deploy a local LLM service with guardrails and health checks.

## Prerequisites

- [Module 3 — Classical ML](../03_classical_ml/README.md)
- [Module 4 — Deep Learning Fundamentals](../04_deep_learning_fundamentals/README.md)
- [Module 7 — Working with LLMs Locally](../07_working_with_llms_locally/README.md)
- [Module 11 — Evaluation & Observability](../11_evaluation_and_observability/README.md)

## Estimated time

- 12–16 hours

## Lessons

| # | Lesson | File |
|---|---|---|
| 1 | MLOps Fundamentals | [lessons/01_mlops_fundamentals.md](lessons/01_mlops_fundamentals.md) |
| 2 | Experiment Tracking with MLflow | [lessons/02_experiment_tracking_mlflow.md](lessons/02_experiment_tracking_mlflow.md) |
| 3 | Model Serving with FastAPI | [lessons/03_model_serving_fastapi.md](lessons/03_model_serving_fastapi.md) |
| 4 | Docker for ML | [lessons/04_docker_for_ml.md](lessons/04_docker_for_ml.md) |
| 5 | Batching, Caching, and Monitoring | [lessons/05_batching_caching_monitoring.md](lessons/05_batching_caching_monitoring.md) |
| 6 | CI for ML | [lessons/06_ci_for_ml.md](lessons/06_ci_for_ml.md) |
| 7 | Deploying a Local LLM Service | [lessons/07_deploying_local_llm_service.md](lessons/07_deploying_local_llm_service.md) |

## Checkpoint

- Mini-project: package the guarded LLM API as a Dockerized FastAPI service with health checks and an eval smoke test.

## Runtime note

- Lesson notebooks in this module use standard-library simulations by default. Commands for Docker, MLflow, FastAPI servers, Ollama, or MLX-LM may appear as commented reference examples.

## Files

- `lessons/`
- `notebooks/`
- `exercises/14_exercises.md`
- `solutions/14_solutions.md`
- `quiz.md`
