# Module 0 Exercises — Setup & Tooling

Do these exercises after reading the corresponding lessons. Do not look at solutions until you try.

## Lesson 1 — Dev Environment

### 🟢 Easy: Tool inventory
Run the version commands for Python, Node, Git, Docker, PostgreSQL (`psql`), and Ollama. Save the output to `notes/tool_versions.txt` (create the `notes/` folder if you want).

### 🟡 Medium: Confirm the active Python
Create/activate `.venv` and run:
- `which python`
- `python -c "import sys; print(sys.executable)"`
Explain why the paths should point inside the repo.

### 🟡 Medium: Why isolation matters
In 3–5 sentences, explain a real bug that can happen when two projects share global Python packages.

## Lesson 2 — Python Envs & Packages

### 🟢 Easy: Package check
Activate `.venv` and print versions for `numpy`, `pandas`, and `torch` using Python.

### 🟡 Medium: Reproducibility snapshot
Install from `env/requirements.txt` (or confirm installed), then generate `env/requirements.lock.txt` using `pip freeze`. In 2-3 sentences, explain the difference between `requirements.txt` and the lock file.

### 🟡 Medium: Environment variables
Create a local `.env` (do not commit it) with `OLLAMA_HOST=http://localhost:11434`. Write a small Python script that loads it with `python-dotenv` and prints the value.

## Lesson 3 — Jupyter & VS Code

### 🟢 Easy: First notebook
Start JupyterLab, create a notebook, run `1+1`, and save it.

### 🟡 Medium: Script run
Run `modules/00_setup_and_tooling/notebooks/hello_ml_env.py` from terminal. Then run it from VS Code/Cursor using the `.venv` interpreter.

### 🟡 Medium: Hidden state demo
In a notebook, create `x = 42` in one cell, run it, delete the cell, then run another cell that prints `x`. Restart kernel and observe the difference. Write 2 sentences explaining what happened.

## Lesson 4 — PyTorch & MPS

### 🟢 Easy: MPS check
Run `modules/00_setup_and_tooling/notebooks/pytorch_mps_check.py`. Record: torch version, whether MPS is available, and matmul time.

### 🟡 Medium: Device mismatch
Write a small script that creates one tensor on CPU and one on MPS and tries to add them. Observe the error. Fix it by moving tensors to the same device.

### 🔴 Hard: CPU vs MPS timing
Measure matrix multiplication time for square matrices of size 256, 1024, and 2048 on CPU and MPS (if available). Print a small table. Write 2-3 sentences explaining why MPS may not win for small sizes.

## Lesson 5 — MLX & Ollama

### 🟢 Easy: Local model run
Pull `llama3.2:3b` with Ollama and ask 3 prompts. Save the prompts and outputs.

### 🟡 Medium: API call
Use `curl` to call `http://localhost:11434/api/generate` with `"stream": false`. Save the JSON response to a file.

### 🔴 Hard: Model comparison
Compare a 3B model and a 7B model (both 4-bit/quantized) on the same prompt. Record: response quality (your judgment), speed, and memory pressure observations.

## Lesson 6 — Hugging Face Ecosystem

### 🟢 Easy: Quickstart
Run `modules/00_setup_and_tooling/notebooks/hf_quickstart.py`. Note which files/models were downloaded.

### 🟡 Medium: Dataset inspection
Load 10 rows from a public dataset with `datasets` and print column names and one full example.

### 🟡 Medium: Model card review
Choose one model on Hugging Face and write 5 bullets: purpose, size, license, limitations, and intended use.

## Lesson 7 — How to Read Papers & Docs

### 🟢 Easy: Doc summary
Read one official doc page (PyTorch MPS notes or Ollama API docs). Summarize it in 5 bullets using the reading template.

### 🟡 Medium: Paper Pass 1
Do Pass 1 on "Attention Is All You Need" (https://arxiv.org/abs/1706.03762). Write: problem, main claim, why it matters.

### 🔴 Hard: Claim vs evidence
From the same paper, find one benchmark/result table and compare the claim in the abstract to the actual numbers. Note one limitation or caveat.

## Lesson 8 — Verification & Troubleshooting

### 🟢 Easy: Run verification
Run `python env/verify.py` and save the output.

### 🟡 Medium: Fix an optional failure
If any optional check fails (e.g., Ollama API not reachable), fix it and rerun verification. Document the before/after.

### 🔴 Hard: Debug wrong interpreter
Intentionally run `python env/verify.py` from a non-venv Python (or deactivate venv) to see failures, then switch back to `.venv` and confirm it passes. Write down the diagnostic steps you used.

## Mini-Checkpoint (Module 0)

1. `env/verify.py` passes required checks.
2. You can run PyTorch on MPS.
3. You can run a small local model with Ollama.
4. You can load a small Hugging Face dataset.
5. You have 3 reading notes (1 doc page + 1 paper Pass 1 + 1 model card).

Solutions: see [../solutions/01_setup_solutions.md](../solutions/01_setup_solutions.md).
