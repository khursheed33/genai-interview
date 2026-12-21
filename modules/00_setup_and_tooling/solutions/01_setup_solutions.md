# Module 0 Solutions — Setup & Tooling

These are reference solutions. Your outputs may differ slightly (versions, times, model responses).

## Lesson 1

### Easy: Tool inventory
Example commands:

```bash
mkdir -p notes
{
  echo "python: $(python3.12 --version 2>&1)"
  echo "node: $(node --version 2>&1)"
  echo "git: $(git --version 2>&1)"
  echo "docker: $(docker --version 2>&1)"
  echo "psql: $(psql --version 2>&1)"
  echo "ollama: $(ollama --version 2>&1)"
} | tee notes/tool_versions.txt
```

### Medium: Confirm active Python
```bash
source .venv/bin/activate
which python
python -c "import sys; print(sys.executable)"
```

Explanation: both paths should be inside `/Users/khursheed33/PROJECTS/learning/.venv/`. That proves installs/imports use the project environment, not system Python.

### Medium: Why isolation matters
Example answer: If Project A upgrades a shared global package (say `numpy`) for a new feature, Project B may break because it relied on old behavior. The failure can look unrelated (import errors, numeric differences, failing tests). A per-project virtual environment prevents one project's dependency changes from affecting another.

## Lesson 2

### Easy: Package check
```bash
source .venv/bin/activate
python - <<'PY'
import numpy, pandas, torch
print('numpy', numpy.__version__)
print('pandas', pandas.__version__)
print('torch', torch.__version__)
PY
```

### Medium: Reproducibility snapshot
```bash
source .venv/bin/activate
pip install -r env/requirements.txt
pip freeze > env/requirements.lock.txt
```

Explanation: `requirements.txt` is the curated, human-maintained list of direct dependencies (often pinned). `requirements.lock.txt` (from `pip freeze`) captures the full installed set including transitive dependencies, which is more exact for reproducing the same environment.

### Medium: Environment variables
`.env`:
```env
OLLAMA_HOST=http://localhost:11434
```

`read_env.py`:
```python
import os
from dotenv import load_dotenv

load_dotenv()  # loads .env from current directory if present
host = os.getenv("OLLAMA_HOST", "http://localhost:11434")
print(host)
```

## Lesson 3

### Easy: First notebook
- Launch: `jupyter lab`
- Create notebook, run `1+1`, see output `2`.

### Medium: Script run
Terminal:
```bash
source .venv/bin/activate
python modules/00_setup_and_tooling/notebooks/hello_ml_env.py
```
VS Code/Cursor: select `.venv` interpreter, open the file, click Run.

### Medium: Hidden state demo
What happens: after deleting the cell that defined `x`, the kernel still has `x` in memory, so printing works. After restarting the kernel, memory is cleared and `x` is undefined, causing `NameError`. This shows notebooks can hide state and why "Restart Kernel and Run All" is important.

## Lesson 4

### Easy: MPS check
```bash
source .venv/bin/activate
python modules/00_setup_and_tooling/notebooks/pytorch_mps_check.py
```
Record the printed torch version, `MPS available: True`, and the matmul time.

### Medium: Device mismatch
Broken example:
```python
import torch
cpu = torch.tensor([1.0, 2.0])
mps = torch.tensor([3.0, 4.0], device="mps")
print(cpu + mps)  # RuntimeError: Expected all tensors to be on the same device
```

Fix:
```python
import torch
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
cpu = torch.tensor([1.0, 2.0], device=device)
mps = torch.tensor([3.0, 4.0], device=device)
print(cpu + mps)
```

### Hard: CPU vs MPS timing
Example approach:
```python
import time
import torch

def bench(device, n):
    x = torch.randn((n, n), device=device)
    y = torch.randn((n, n), device=device)
    _ = x @ y
    if device.type == "mps":
        torch.mps.synchronize()
    start = time.time()
    _ = x @ y
    if device.type == "mps":
        torch.mps.synchronize()
    return time.time() - start

for n in [256, 1024, 2048]:
    cpu_t = bench(torch.device("cpu"), n)
    if torch.backends.mps.is_available():
        mps_t = bench(torch.device("mps"), n)
        print(n, "cpu", cpu_t, "mps", mps_t)
```

Explanation: for small matrices, dispatch/transfer overhead can dominate, so CPU may be similar or faster. For larger matrices, MPS parallelism usually pays off.

## Lesson 5

### Easy: Local model run
```bash
ollama pull llama3.2:3b
ollama run llama3.2:3b "What is overfitting?"
ollama run llama3.2:3b "Explain a tensor in one sentence."
ollama run llama3.2:3b "Give 3 examples of supervised learning."
```
Save prompt/output pairs in a notes file.

### Medium: API call
```bash
curl http://localhost:11434/api/generate \
  -d '{"model":"llama3.2:3b","prompt":"Say hello in one short sentence.","stream":false}' \
  > notes/ollama_response.json
```

### Hard: Model comparison
Example rubric:
- **Quality:** did the 7B model give more accurate/detailed answers?
- **Speed:** 3B should generally be faster on this machine.
- **Memory:** 7B uses more RAM/unified memory; watch Activity Monitor.

The key lesson: bigger models may be better but cost more latency and memory.

## Lesson 6

### Easy: Quickstart
```bash
source .venv/bin/activate
python modules/00_setup_and_tooling/notebooks/hf_quickstart.py
```
You should see dataset rows and sentiment predictions. First run downloads model/dataset to HF cache.

### Medium: Dataset inspection
```python
from datasets import load_dataset
ds = load_dataset("imdb", split="train[:10]")
print(ds.column_names)
print(ds[0])
```

### Medium: Model card review
Good answer includes:
- **Purpose** (task)
- **Size** (params or disk size)
- **License** (e.g., Apache-2.0, MIT, Llama license)
- **Limitations** (bias, domain limits, hallucination, language coverage)
- **Intended use** (and out-of-scope use)

## Lesson 7

### Easy: Doc summary
Use the 5-bullet structure: problem/context, key API/commands, constraints, version notes, one thing to try.

### Medium: Paper Pass 1
Example (Attention Is All You Need):
- **Problem:** RNN/CNN sequence models are sequential and harder to parallelize.
- **Main claim:** A Transformer based only on attention achieves strong translation quality.
- **Why it matters:** Enabled highly parallel training and became the foundation for modern LLMs.

### Hard: Claim vs evidence
Example: abstract claims state-of-the-art BLEU on WMT 2014 En-De/En-Fr; verify exact numbers in the results table and note caveats (task-specific benchmark, compute resources, 2017-era setup).

## Lesson 8

### Easy: Run verification
```bash
source .venv/bin/activate
python env/verify.py | tee notes/verify_output.txt
```

### Medium: Fix optional failure
Example: if Ollama API is unreachable, run `ollama serve` (or open app) then rerun verify. Document the changed line from FAIL to PASS.

### Hard: Debug wrong interpreter
Diagnostic steps:
1. `which python` (is it `.venv`?)
2. `python -c "import sys; print(sys.executable)"`
3. If wrong, `source .venv/bin/activate`
4. Rerun `python env/verify.py`

This confirms most "module not found" issues are interpreter/venv mismatches.
