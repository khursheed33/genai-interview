# Lesson 02 — Python Environments & Packages

## Why it matters

ML projects depend on many libraries (NumPy, PyTorch, Transformers, etc.) that change often. If dependency versions drift, code breaks or results change. Reproducible environments make your experiments reliable and shareable.

## Prerequisites

- [Lesson 01 — Dev Environment](01_dev_environment.md)

## Key terms

- **Virtual environment (venv)**: An isolated Python environment with its own interpreter and installed packages.
- **`uv`**: A fast Python package and environment manager (an alternative to pip/venv workflows).
- **pip**: Python's standard package installer.
- **Dependency**: A package your project needs to run.
- **Version pinning**: Specifying exact package versions (e.g., `numpy==1.26.4`) to make installs reproducible.
- **Transitive dependency**: A dependency required by one of your dependencies.
- **Lock/snapshot**: A record of exact installed versions (often from `pip freeze`).
- **Environment variable**: A key-value setting in your shell/process (e.g., `HF_HOME=/path`).
- **`.env` file**: A file that stores environment variables for local development (not committed if it contains secrets).

## Intuition

Imagine baking with a recipe. "Flour" is ambiguous (which kind? how much?). "250g all-purpose flour, brand X" is reproducible. `requirements.txt` is your recipe; the virtual environment is your clean kitchen.

```
Project
  ├── .venv/                 (clean kitchen)
  ├── requirements.txt       (recipe)
  └── .env                   (local settings / secrets)
```

## Formal explanation

### Environment isolation
When you activate `.venv`, your shell's `PATH` is adjusted so:
- `python` resolves to `.venv/bin/python`
- `pip` resolves to `.venv/bin/pip`

This means package installs go into `.venv/lib/...`, not the global system.

### Reproducibility levels
1. **Unpinned**: `numpy` (may install any version) — easy, not reproducible.
2. **Pinned**: `numpy==1.26.4` — reproducible for direct deps.
3. **Locked snapshot**: output of `pip freeze` includes transitive deps — most reproducible.

For this roadmap we use pinned requirements in `env/requirements.txt`. You can additionally snapshot:

```bash
pip freeze > env/requirements.lock.txt
```

### Secrets and config
Use environment variables for secrets (API tokens) and machine-specific config. Store them in `.env` and load with `python-dotenv`. Never commit secrets.

## Worked example

You install packages without activating the venv:

```bash
pip install pandas  # goes to global/user site-packages
python -c "import pandas"  # may fail in project venv
```

Correct flow:

```bash
source .venv/bin/activate
pip install pandas
python -c "import pandas; print(pandas.__version__)"
```

Now `pandas` is available to the project's interpreter.

## Code example

```bash
# From repo root
cd /Users/khursheed33/PROJECTS/learning

# Create venv (only once)
python3.12 -m venv .venv

# Activate (every new terminal session)
source .venv/bin/activate

# Upgrade pip tooling
python -m pip install --upgrade pip setuptools wheel

# Install roadmap dependencies
pip install -r env/requirements.txt

# Show installed package versions
python -m pip list | head -n 20

# Example: use python-dotenv to load a .env file
cat > .env.example << 'EOF'
# Example local config (copy to .env and edit)
HF_HOME=/Users/yourname/.cache/huggingface
OLLAMA_HOST=http://localhost:11434
EOF

python - <<'PY'
# Demonstrates reading environment variables safely.
import os
from dotenv import load_dotenv

# load_dotenv() reads .env if present; does nothing if missing.
load_dotenv()

# os.getenv returns None (or default) if not set.
ollama_host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
print("OLLAMA_HOST =", ollama_host)
PY
```

### Using `uv` (optional, faster)

```bash
# Install uv (once)
brew install uv

# Create and install
uv venv .venv --python python3.12
source .venv/bin/activate
uv pip install -r env/requirements.txt
```

`uv` is compatible with standard venvs and pip requirements; it is mainly faster.

## Common mistakes and pitfalls

- **`pip install` outside venv**: pollutes global environment.
- **Unpinned dependencies**: "worked yesterday" becomes "broken today".
- **Committing `.env` secrets**: leaks tokens. Add `.env` to `.gitignore`.
- **Name shadowing**: naming a file `numpy.py` breaks `import numpy`.
- **Forgetting to restart Jupyter kernel** after installing packages.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 2".

- 🟢 Easy: Activate `.venv` and print `which python` and `pip --version`.
- 🟡 Medium: Install requirements and generate `env/requirements.lock.txt` with `pip freeze`.
- 🟡 Medium: Create a `.env` file with one variable and read it using `python-dotenv`.

## Recap

- Virtual environments isolate project dependencies.
- Pinning versions improves reproducibility.
- Use `.env` for local config/secrets; never commit secrets.
- `uv` can speed up installs but the concepts are the same.

### Self-check questions

1. What is the difference between a pinned requirement and a lock file?
2. How do you confirm a package was installed into the project venv?
3. Why should `.env` files with secrets not be committed?

## Further reading

- pip User Guide: https://pip.pypa.io/en/stable/user_guide/
- uv documentation: https://docs.astral.sh/uv/
- python-dotenv: https://saurabh-kumar.com/python-dotenv/
