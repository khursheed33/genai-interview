# Module 0 — Setup & Tooling

## Goals

- Set up a reproducible AI/ML development environment on macOS (Apple Silicon).
- Understand the core tools you'll use throughout the roadmap.
- Verify PyTorch runs on MPS (Apple GPU), MLX works, and Ollama can run a local model.
- Learn how to read ML papers and documentation effectively.

## Prerequisites

- Basic terminal/command-line familiarity.
- Python 3.12, Node.js 22, Git, Docker, PostgreSQL, VS Code/Cursor, and Ollama installed (per learner profile).

## Estimated Time

3–5 hours

## Lesson Plan

| # | Lesson | File | Time |
|---|---|---|---:|
| 1 | Dev Environment | [lessons/01_dev_environment.md](lessons/01_dev_environment.md) | 30 min |
| 2 | Python Envs & Packages | [lessons/02_python_envs_and_packages.md](lessons/02_python_envs_and_packages.md) | 30 min |
| 3 | Jupyter & VS Code | [lessons/03_jupyter_and_vscode.md](lessons/03_jupyter_and_vscode.md) | 25 min |
| 4 | PyTorch & MPS | [lessons/04_pytorch_mps.md](lessons/04_pytorch_mps.md) | 35 min |
| 5 | MLX & Ollama | [lessons/05_mlx_and_ollama.md](lessons/05_mlx_and_ollama.md) | 35 min |
| 6 | Hugging Face Ecosystem | [lessons/06_hugging_face_ecosystem.md](lessons/06_hugging_face_ecosystem.md) | 30 min |
| 7 | How to Read Papers & Docs | [lessons/07_how_to_read_papers_and_docs.md](lessons/07_how_to_read_papers_and_docs.md) | 30 min |
| 8 | Verification & Troubleshooting | [lessons/08_verification_and_troubleshooting.md](lessons/08_verification_and_troubleshooting.md) | 20 min |

## How to Use This Module

1. Read lessons in order.
2. Run the code examples in `notebooks/` (or copy into a REPL/Jupyter).
3. Do the exercises in `exercises/` before checking `solutions/`.
4. Take `quiz.md`.
5. Complete the checkpoint below.

## Checkpoint

- [ ] `python env/verify.py` passes all required checks.
- [ ] You can run a PyTorch tensor operation on `mps`.
- [ ] You can pull and run a small Ollama model locally.
- [ ] You can load a small Hugging Face dataset.
- [ ] You wrote down 3 paper-reading notes using the template in Lesson 7.

## What You Can Build After This

A verified local AI development environment on Apple Silicon capable of running:
- NumPy/pandas/scikit-learn workflows
- PyTorch training on MPS
- Local LLM inference via Ollama and MLX-LM
- Hugging Face model/dataset downloads

## Files in This Module

- `lessons/` — 8 lessons
- `notebooks/` — runnable verification/practice scripts
- `exercises/` — practice tasks
- `solutions/` — solutions with explanations
- `quiz.md` — self-assessment
