# Lesson 03 — Jupyter & VS Code

## Why it matters

AI/ML learning involves exploration: inspecting data, plotting, tweaking code, and seeing results immediately. Jupyter notebooks are great for exploration; scripts are great for reproducible pipelines. You need both.

## Prerequisites

- [Lesson 01 — Dev Environment](01_dev_environment.md)
- [Lesson 02 — Python Envs & Packages](02_python_envs_and_packages.md)

## Key terms

- **Jupyter Notebook**: An interactive document (`.ipynb`) with code cells, outputs, and markdown notes.
- **JupyterLab**: A web-based interface for working with notebooks, files, and terminals.
- **Kernel**: The running Python process that executes notebook cells.
- **Cell**: A block in a notebook (code or markdown).
- **REPL**: Read-Eval-Print Loop; an interactive prompt that runs code one expression at a time.
- **Script**: A `.py` file run from top to bottom, usually via `python file.py`.
- **Debugger**: A tool to pause execution, inspect variables, and step through code.
- **Extension**: An add-on for VS Code/Cursor that adds features (Python, Jupyter, etc.).

## Intuition

- Use a **notebook** like a lab notebook: try ideas, visualize, explain.
- Use a **script** like a recipe: run the same steps reliably.
- Use a **module/package** when code needs to be reused.

```
Exploration (notebook) -> Prototype (script) -> Reusable code (module)
```

## Formal explanation

### Notebooks vs scripts

| Aspect | Notebook (`.ipynb`) | Script (`.py`) |
|---|---|---|
| Best for | Exploration, teaching, plots | Pipelines, automation, tests |
| Execution order | Can be out of order (risky) | Top to bottom |
| Version control | Noisy diffs (JSON) | Clean diffs |
| Reproducibility | Lower unless run top-to-bottom | Higher |

### Kernels
A notebook's kernel holds state in memory. If you define `x = 10` in one cell and delete the cell, `x` may still exist in the kernel. This is a common source of confusion.

**Best practice:** "Restart Kernel and Run All" before trusting results.

## Worked example

A confusing notebook situation:

1. Cell 1: `x = 10`
2. Cell 2: `print(x)` -> prints 10
3. Delete Cell 1
4. Run Cell 2 again -> still prints 10 (kernel remembers)

But if you restart the kernel and run Cell 2 only, you get `NameError: name 'x' is not defined`.

This is why scripts are more reproducible for final workflows.

## Code example

### Start JupyterLab

```bash
cd /Users/khursheed33/PROJECTS/learning
source .venv/bin/activate
jupyter lab
```

### A small script you can run as a file

Save/run as `python modules/00_setup_and_tooling/notebooks/hello_ml_env.py`:

```python
"""Small sanity script: runs as a normal Python program."""

# Import standard library module for timing
import time

# Import NumPy for a tiny numeric check
import numpy as np


def main() -> None:
    # Record start time
    start = time.time()

    # Create a small array and compute mean
    arr = np.array([1, 2, 3, 4, 5], dtype=float)
    mean_value = float(arr.mean())

    # Print result
    print("Array:", arr)
    print("Mean:", mean_value)
    print(f"Elapsed: {time.time() - start:.4f}s")


# This makes the file runnable both as script and importable as module.
if __name__ == "__main__":
    main()
```

### VS Code / Cursor tips

- Install extensions: **Python**, **Jupyter**, **Pylance**.
- Select interpreter: Command Palette -> `Python: Select Interpreter` -> choose `.venv`.
- For notebooks, select kernel: top-right kernel picker -> `.venv`.
- Use the built-in terminal so activation and paths are visible.
- Use breakpoints for scripts: click left gutter, run with debugger.

## Common mistakes and pitfalls

- **Wrong kernel/interpreter**: notebook uses a different Python than your terminal.
- **Out-of-order execution**: notebook appears to work but isn't reproducible.
- **Storing big outputs in notebooks**: makes files huge and noisy in Git.
- **Using notebooks for production pipelines**: prefer scripts/modules for repeatable jobs.
- **Not restarting kernel**: hidden state causes false confidence.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 3".

- 🟢 Easy: Launch JupyterLab and run one cell with `1+1`.
- 🟡 Medium: Run `hello_ml_env.py` from terminal and from VS Code.
- 🟡 Medium: In a notebook, demonstrate the "hidden state" problem and fix it by restarting kernel.

## Recap

- Notebooks are for exploration; scripts are for reproducibility.
- The kernel holds state; restart and run all to verify.
- Configure VS Code/Cursor to use the project's `.venv`.

### Self-check questions

1. When should you prefer a `.py` script over a notebook?
2. What is a Jupyter kernel?
3. Why can a notebook give misleading results?

## Further reading

- JupyterLab docs: https://jupyterlab.readthedocs.io/
- VS Code Jupyter docs: https://code.visualstudio.com/docs/datascience/jupyter-notebooks
- VS Code debugging: https://code.visualstudio.com/docs/python/debugging
