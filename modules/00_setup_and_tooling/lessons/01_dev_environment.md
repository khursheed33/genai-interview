# Lesson 01 — Dev Environment

## Why it matters

AI/ML work is iterative: you load data, run experiments, inspect results, and repeat. A clean, reproducible development environment saves hours of debugging "it works on my machine" problems and lets you focus on learning.

## Prerequisites

- None. Basic comfort with a terminal is helpful.

## Key terms

- **Terminal**: A text interface where you type commands to interact with your computer.
- **Shell**: The program that runs inside the terminal and interprets commands (macOS default is `zsh`).
- **Package manager**: A tool that installs and updates software (e.g., Homebrew on macOS).
- **Homebrew**: A popular macOS package manager used to install developer tools.
- **IDE (Integrated Development Environment)**: An editor with coding tools like autocomplete, debugging, and terminal integration (VS Code, Cursor).
- **Repository (repo)**: A folder tracked by version control (Git) containing code and history.
- **Working directory**: The folder your terminal commands currently operate in.
- **Path**: The location of a file or folder in the filesystem (e.g., `/Users/you/project/file.py`).

## Intuition

Think of your dev environment like a workshop. The terminal is your workbench, the package manager is your tool supplier, the IDE is your organized tool wall, and Git is your logbook of every change. If the workshop is messy, you spend time searching for tools instead of building.

```
+------------------- macOS (M5) -------------------+
| Terminal (zsh)                                     |
|   -> runs python, git, docker, ollama              |
|                                                    |
| Project repo (/.../learning)                       |
|   -> env/ .venv/ modules/                          |
|                                                    |
| IDE (VS Code / Cursor)                             |
|   -> edit code, run notebooks, debug               |
+----------------------------------------------------+
```

## Formal explanation

A reliable ML environment has four layers:

1. **System layer**: OS + hardware drivers. On Apple Silicon, Metal provides GPU acceleration; PyTorch accesses it via MPS.
2. **System tools layer**: Git, Docker, Node.js, PostgreSQL, Homebrew packages.
3. **Language runtime layer**: Python 3.12 interpreter.
4. **Project layer**: A virtual environment (`.venv`) containing pinned Python packages for this roadmap.

The key principle is **isolation + reproducibility**:
- Isolation: project dependencies don't leak into other projects.
- Reproducibility: the same dependency versions can be installed again later.

We represent environment state as:
- `requirements.txt` (human-managed dependency list)
- optional lock/snapshot (`pip freeze`) for exact versions

## Worked example

Suppose you have two projects:
- Project A needs `numpy==1.26.4`
- Project B needs `numpy==2.0.0`

If you install globally, one breaks the other. With virtual environments:

```
learning/.venv   -> numpy 1.26.4
other/.venv      -> numpy 2.0.0
```

Each project activates its own `.venv`, so the `python` and `pip` commands point to different isolated package sets.

## Code example

Run these commands in Terminal (zsh). Lines starting with `#` are comments.

```bash
# See where you are
pwd

# Go to the roadmap folder
cd /Users/khursheed33/PROJECTS/learning

# Confirm key tools are installed
python3.12 --version   # Python runtime
node --version         # Node.js
git --version          # Version control
docker --version       # Container runtime
psql --version         # PostgreSQL client
ollama --version       # Local LLM runtime

# Check Apple Silicon architecture (should show arm64)
uname -m

# Create the virtual environment (if not already created)
python3.12 -m venv .venv

# Activate it (zsh/macOS)
source .venv/bin/activate

# Confirm the active python is from .venv
which python
python --version
```

Expected outcomes (versions may vary slightly):
- `uname -m` prints `arm64`
- `which python` points to `.../learning/.venv/bin/python`

## Common mistakes and pitfalls

- **Installing packages globally**: leads to version conflicts. Always activate `.venv` first.
- **Wrong Python**: `python` may point to system Python. Use `which python` to confirm.
- **Forgetting to activate venv**: you install packages but your notebook/script can't find them.
- **Mixing conda and venv carelessly**: possible but confusing for beginners. Stick to one (this roadmap uses `venv/uv`).
- **Running commands from wrong directory**: relative paths break. Check with `pwd`.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 1".

- 🟢 Easy: Run the tool version commands and save the output to a notes file.
- 🟡 Medium: Create the `.venv`, activate it, and confirm `which python` points inside the repo.
- 🟡 Medium: Explain (in 3 sentences) why project-local environments matter.

## Recap

- A good AI dev environment is isolated, reproducible, and easy to verify.
- On Apple Silicon, the system stack includes macOS + Metal/MPS + Python + project venv.
- Always confirm which Python interpreter you are using.

### Self-check questions

1. What problem does a virtual environment solve?
2. How can you verify which Python executable is currently active?
3. Why does this roadmap care about Apple Silicon / MPS?

## Further reading

- Python venv docs: https://docs.python.org/3/library/venv.html
- Homebrew: https://brew.sh/
- VS Code Python docs: https://code.visualstudio.com/docs/python/python-tutorial
