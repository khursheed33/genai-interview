# Lesson 08 — Verification & Troubleshooting

## Why it matters

Before learning ML, you need confidence that your tools work. Verification catches broken installs early. Troubleshooting teaches you how to debug environment issues systematically — a skill you'll use constantly.

## Prerequisites

- Lessons 01–07 in this module.

## Key terms

- **Verification**: A check that confirms something is installed and works as expected.
- **Smoke test**: A quick basic test to confirm the system runs at all.
- **Regression**: Something that used to work but broke after a change.
- **Dependency conflict**: Two packages require incompatible versions of another package.
- **Stack trace**: The error output showing where an exception happened.
- **Fallback**: A backup path used when the preferred option fails (e.g., CPU fallback when MPS op unsupported).

## Intuition

Think of pre-flight checks. A pilot doesn't discover a fuel issue mid-flight. Running `env/verify.py` is your pre-flight check before starting the roadmap.

```
Install -> Verify -> Learn
   ^         |
   +-- fix --+   (if checks fail)
```

## Formal explanation

A good verification script checks layers from bottom to top:

1. **Runtime**: Python version, platform.
2. **Packages**: imports and versions.
3. **Capabilities**: can PyTorch actually execute on MPS? can sklearn fit a model?
4. **External tools**: git/node/docker/ollama/psql present.

It should report:
- what passed/failed
- whether failure is required or optional
- actionable detail (error message)

This is exactly what `env/verify.py` does.

## Worked example

Suppose `verify.py` shows:

```
[FAIL] (required) PyTorch MPS tensor op: NotImplementedError: ...
[FAIL] (optional) Ollama API reachable: ConnectionRefusedError
```

Interpretation:
- First failure is required: investigate PyTorch/MPS.
- Second is optional: Ollama server isn't running; start it if needed now, otherwise later.

Action:
```bash
export PYTORCH_ENABLE_MPS_FALLBACK=1   # if unsupported op
ollama serve                            # if using Ollama now
```

## Code example

Run the verification script:

```bash
cd /Users/khursheed33/PROJECTS/learning
source .venv/bin/activate
python env/verify.py
```

A quick manual smoke test (also in `notebooks/verify_env.py`):

```python
"""Manual smoke test for the learning environment."""

import platform
import sys


def main() -> None:
    print("Python:", sys.version)
    print("Platform:", platform.platform())
    print("Machine:", platform.machine())

    # NumPy
    import numpy as np
    print("NumPy:", np.__version__, "dot:", np.dot([1, 2], [3, 4]))

    # pandas
    import pandas as pd
    print("pandas:", pd.__version__)

    # scikit-learn
    from sklearn import __version__ as skl_version
    print("scikit-learn:", skl_version)

    # PyTorch + MPS
    import torch
    print("torch:", torch.__version__)
    print("MPS available:", torch.backends.mps.is_available())
    if torch.backends.mps.is_available():
        t = torch.ones(2, device="mps")
        print("MPS tensor sum:", float(t.sum().item()))

    print("\nSmoke test completed.")


if __name__ == "__main__":
    main()
```

### Troubleshooting checklist

```bash
# 1) Confirm venv is active
which python

# 2) Confirm pip sees packages
python -m pip show torch numpy pandas scikit-learn

# 3) Confirm MPS
python -c "import torch; print(torch.__version__); print(torch.backends.mps.is_available())"

# 4) Check Ollama
ollama --version
curl -s http://localhost:11434/api/tags | head -c 200

# 5) Check Postgres
psql --version
```

## Common mistakes and pitfalls

- **Running verify outside venv**: missing packages even though you installed them.
- **Treating optional failures as blockers**: Docker/Ollama/psql may not be needed until later modules.
- **Ignoring the first error**: later errors can be cascading effects.
- **Upgrading random packages mid-roadmap**: can introduce breakage. Reinstall from `requirements.txt` if needed.
- **No record of fixes**: write down what you changed; it helps when something breaks later.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 8".

- 🟢 Easy: Run `python env/verify.py` and save output.
- 🟡 Medium: Fix one optional failure (e.g., start Ollama) and rerun verification.
- 🔴 Hard: Simulate a failure by temporarily using the wrong Python, observe the error, then fix it.

## Recap

- Verify from bottom to top: runtime -> packages -> capabilities -> tools.
- Distinguish required vs optional failures.
- Troubleshoot systematically: confirm interpreter, confirm package, confirm capability.
- Keep a record of fixes.

### Self-check questions

1. Why is "required vs optional" useful in verification output?
2. What is the first thing to check when `import torch` fails?
3. What command confirms which Python interpreter is active?

## Further reading

- PyTorch troubleshooting: https://pytorch.org/docs/stable/notes/mps.html
- Python venv docs: https://docs.python.org/3/library/venv.html
- Ollama docs: https://github.com/ollama/ollama/tree/main/docs
