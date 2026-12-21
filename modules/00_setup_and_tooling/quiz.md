# Module 0 Quiz — Setup & Tooling

Answer these after completing the lessons and exercises.  
**Scoring:** 12 questions. Aim for 9+ correct.

---

## Questions

### 1) Virtual environments
Why should you use a project-specific virtual environment?

- A. To make Python run faster
- B. To isolate project dependencies and avoid version conflicts
- C. To disable global packages permanently
- D. To replace Git

### 2) Active interpreter
Which command best confirms which Python executable is currently active?

- A. `python --version`
- B. `which python`
- C. `pip list`
- D. `echo $HOME`

### 3) Reproducibility
What is the main difference between a pinned `requirements.txt` and `pip freeze` output?

- A. `pip freeze` only lists NumPy
- B. `requirements.txt` cannot include versions
- C. `pip freeze` captures the full installed environment (including transitive deps)
- D. There is no difference

### 4) Jupyter kernels
What is a Jupyter kernel?

- A. A Markdown formatter
- B. The running process that executes notebook code and holds state
- C. A GPU driver
- D. A Python package manager

### 5) Notebook pitfall
You deleted a cell that defined `x = 5`, but `print(x)` still works. Why?

- A. Jupyter saved `x` to disk automatically
- B. Python globals are permanent
- C. The kernel still has `x` in memory from earlier execution
- D. VS Code cached the variable

### 6) PyTorch device
What does `device="mps"` mean in PyTorch on an Apple Silicon Mac?

- A. Use NVIDIA CUDA
- B. Use Apple's Metal-backed GPU via MPS
- C. Use CPU only
- D. Use remote cloud GPU

### 7) MPS timing
Why should you call `torch.mps.synchronize()` before measuring elapsed time?

- A. It downloads the model
- B. It converts tensors to NumPy
- C. MPS work can be asynchronous, so timing may end before computation finishes
- D. It enables gradients

### 8) Quantization
A 7B-parameter model stored in 4-bit precision uses approximately how much memory for weights (ignoring overhead)?

- A. ~14 GB
- B. ~7 GB
- C. ~3.5 GB
- D. ~0.5 GB

### 9) Ollama vs MLX-LM
Which statement is most accurate?

- A. Ollama and MLX-LM are identical tools
- B. Ollama is convenient for local model serving/usage; MLX-LM is Apple-native and useful for inference/fine-tuning workflows
- C. MLX-LM only works on NVIDIA GPUs
- D. Ollama cannot run quantized models

### 10) Hugging Face cache
What happens when you load the same Hugging Face model name a second time?

- A. It always re-downloads everything
- B. It uses the local cache if available
- C. It deletes previous weights
- D. It requires a new token

### 11) Reading papers
What is the main goal of "Pass 1" in the three-pass paper reading method?

- A. Memorize every equation
- B. Reimplement the full paper
- C. Quickly understand the problem, claim, and whether it's worth deeper reading
- D. Write the related work section

### 12) Troubleshooting
`import torch` fails in terminal but you know you installed it. What is the best first diagnostic step?

- A. Reinstall macOS
- B. Check whether the active Python is the project `.venv` (`which python`)
- C. Delete the repo
- D. Upgrade Node.js

---

## Answer Key

1. **B** — Isolation prevents dependency conflicts across projects.
2. **B** — `which python` shows the executable path.
3. **C** — `pip freeze` includes exact installed versions, including transitive deps.
4. **B** — The kernel executes code and retains in-memory state.
5. **C** — The variable remains in kernel memory until restart.
6. **B** — MPS is PyTorch's Apple Metal backend.
7. **C** — Without synchronization, timing can be inaccurate.
8. **C** — 7B * 0.5 bytes = 3.5 GB (approx, weights only).
9. **B** — They overlap but have different strengths.
10. **B** — Hugging Face libraries reuse cached files.
11. **C** — Pass 1 is for fast triage/understanding.
12. **B** — Wrong interpreter/venv is the most common cause.

## If You Missed Questions

- Q1–3: Review Lessons 1–2.
- Q4–5: Review Lesson 3.
- Q6–7: Review Lesson 4.
- Q8–9: Review Lesson 5.
- Q10: Review Lesson 6.
- Q11: Review Lesson 7.
- Q12: Review Lesson 8.
