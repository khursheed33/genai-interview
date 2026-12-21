# Environment Setup (macOS, Apple Silicon)

This folder contains everything needed to set up a reproducible local AI/ML environment on a MacBook Air (Apple M5, 24 GB, macOS).

## What You'll Install

- **Python 3.12** (already installed) + a virtual environment
- **Core scientific stack:** NumPy, pandas, matplotlib, scikit-learn, Jupyter
- **Deep learning:** PyTorch (with MPS support), torchvision, torchaudio
- **LLM/local AI:** Hugging Face transformers/datasets/accelerate, MLX, MLX-LM, sentence-transformers
- **RAG/services:** FAISS, ChromaDB, psycopg/pgvector client, FastAPI, uvicorn
- **Dev tools:** pytest, ruff, python-dotenv, mlflow

> **Note:** Ollama is installed separately (system app). Docker, PostgreSQL, Node.js, Git, VS Code/Cursor are assumed installed per the learner profile.

## Quick Setup

```bash
# 1. Go to repo root
cd /Users/khursheed33/PROJECTS/learning

# 2. Run the setup script (creates .venv and installs deps)
bash env/setup.sh

# 3. Activate the environment
source .venv/bin/activate

# 4. Verify
python env/verify.py
```

If you prefer manual setup, see below.

## Manual Setup

### Option A: Using `uv` (recommended, fast)

```bash
# Install uv if needed
brew install uv
# or: curl -LsSf https://astral.sh/uv/install.sh | sh

cd /Users/khursheed33/PROJECTS/learning
uv venv .venv --python python3.12
source .venv/bin/activate
uv pip install -r env/requirements.txt
```

### Option B: Using `venv` + `pip`

```bash
cd /Users/khursheed33/PROJECTS/learning
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r env/requirements.txt
```

## Verify the Installation

```bash
source .venv/bin/activate
python env/verify.py
```

The script checks:
- Python version
- Core packages import correctly
- PyTorch can use MPS (Apple GPU)
- Basic tensor operations work
- Ollama is reachable (if running)
- PostgreSQL client libraries import

A passing run ends with `ALL REQUIRED CHECKS PASSED`.

## PyTorch on Apple Silicon (MPS)

PyTorch uses Apple's Metal Performance Shaders (MPS) backend for GPU acceleration on M-series chips. In code:

```python
import torch

if torch.backends.mps.is_available():
    device = torch.device("mps")
elif torch.cuda.is_available():
    device = torch.device("cuda")
else:
    device = torch.device("cpu")

print(device)
x = torch.randn(2, 3, device=device)
print(x * 2)
```

**Tips:**
- MPS is great for small/medium models and learning. It is not identical to CUDA.
- Some ops may fall back to CPU; set `PYTORCH_ENABLE_MPS_FALLBACK=1` if you hit unsupported-op errors.
- Unified memory means GPU and CPU share the 24 GB. Large models + large batches can cause memory pressure.
- For LLMs, prefer quantized models (4-bit) via MLX-LM or Ollama.

## Ollama Setup

Ollama should already be installed. Verify and pull a small model:

```bash
# Check Ollama
ollama --version

# Start server (usually runs automatically on macOS app)
ollama serve  # if not already running

# Pull a small model (good for 24GB Mac)
ollama pull llama3.2:3b

# Test
ollama run llama3.2:3b "Explain what a tensor is in one sentence."
```

Recommended small models for this machine:
- `llama3.2:3b` (fast, general)
- `qwen2.5:3b` or `qwen2.5:7b` (strong for size)
- `phi3.5:3.8b` (compact)
- `gemma2:2b` (very small)

Use 4-bit quantized models (Ollama defaults to quantized variants) to stay within memory.

## PostgreSQL + pgvector

PostgreSQL is installed. For the RAG module you'll need the `pgvector` extension:

```bash
# Install pgvector (Homebrew)
brew install pgvector

# Or check if your Postgres distribution already includes it.
# Then in psql:
# CREATE EXTENSION IF NOT EXISTS vector;
```

You can also run Postgres with pgvector via Docker:

```bash
docker run --name pgvector-db -e POSTGRES_PASSWORD=postgres -p 5432:5432 -d pgvector/pgvector:pg16
```

The verification script checks the Python client; the actual DB+extension check is done in Module 9.

## Hugging Face

Some models require accepting a license or using a token.

```bash
# Optional: login (needed for gated models)
huggingface-cli login
# or
hf auth login
```

Cache location defaults to `~/.cache/huggingface/`. You can change it with:
```bash
export HF_HOME="$HOME/.cache/huggingface"
```

## Jupyter

```bash
source .venv/bin/activate
jupyter lab
# or
jupyter notebook
```

Select the `.venv` kernel in VS Code or JupyterLab.

## Common Troubleshooting

### `torch.backends.mps.is_available()` returns False
- Ensure you installed the official PyTorch build (`pip install torch`), not a CPU-only custom build.
- Update macOS if very old (MPS requires modern macOS; your system is fine).
- Check: `python -c "import torch; print(torch.__version__)"`

### MPS "not implemented" error for an operation
- Set fallback: `export PYTORCH_ENABLE_MPS_FALLBACK=1`
- Or move that specific operation to CPU.

### Out of memory when running LLMs
- Use a smaller or more quantized model (4-bit).
- Close other apps.
- Reduce context length / batch size.
- Prefer MLX-LM or Ollama for inference (they're optimized for Apple Silicon).

### Package build fails
- Make sure Xcode Command Line Tools are installed: `xcode-select --install`
- Upgrade pip: `python -m pip install --upgrade pip setuptools wheel`

### Ollama connection refused
- Start it: `ollama serve` or open the Ollama app.
- Default API: `http://localhost:11434`

### Port conflicts
- Jupyter default: 8888. FastAPI examples use 8000. Postgres uses 5432.
- Change ports via CLI flags if needed.

## Reproducibility Notes

- Dependencies are pinned in `requirements.txt`. Re-create the venv to get a clean state.
- Use `python -m pip freeze > env/requirements.lock.txt` to snapshot your exact environment.
- Set random seeds in ML code (we show how in lessons).
- Keep datasets small and versioned where possible.

## Next Step

Once `python env/verify.py` passes, start with:
`modules/00_setup_and_tooling/README.md`
