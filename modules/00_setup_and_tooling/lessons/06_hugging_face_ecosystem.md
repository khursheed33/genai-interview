# Lesson 06 — Hugging Face Ecosystem

## Why it matters

Hugging Face is the main hub for open ML models, datasets, and tooling. You'll use it to download datasets, run pre-trained models, and later fine-tune LLMs. Understanding how it works saves time and avoids common auth/cache issues.

## Prerequisites

- [Lesson 02 — Python Envs & Packages](02_python_envs_and_packages.md)
- [Lesson 05 — MLX & Ollama](05_mlx_and_ollama.md)

## Key terms

- **Hugging Face Hub**: A platform hosting models, datasets, and demo apps (Spaces).
- **Model card**: Documentation for a model (intended use, limits, training data, license).
- **Dataset card**: Documentation for a dataset (source, structure, license, biases).
- **`transformers`**: A Python library for loading and running many pre-trained models.
- **`datasets`**: A Python library for loading and processing datasets efficiently.
- **Tokenizer**: A component that converts text into token IDs a model can process.
- **Model weights**: The learned parameters stored in files (e.g., `.safetensors`).
- **Cache**: Local storage where downloaded models/datasets are saved for reuse.
- **Gated model**: A model that requires accepting terms or authentication before download.
- **Access token**: A secret token used to authenticate with Hugging Face for gated/private resources.

## Intuition

Think of Hugging Face as "GitHub + package registry for ML assets":
- Hub = repository hosting
- `transformers`/`datasets` = client libraries
- local cache = your downloaded package cache

When you load a model by name, the library checks cache first, then downloads if needed.

## Formal explanation

### Typical loading flow

```text
model name -> check local cache -> (download if missing) -> load config/tokenizer/weights -> return usable object
```

### Caching
Default cache is usually under `~/.cache/huggingface/`.
You can control it with environment variables:

```bash
export HF_HOME="$HOME/.cache/huggingface"
```

### Security/licensing
- Always read the **model card** and **license** before using a model.
- Gated models require `huggingface-cli login` (or `hf auth login`) and license acceptance.
- Don't commit tokens to Git.

## Worked example

You want a tiny sentiment model for a quick test:
1. Search Hub for "sentiment-analysis" model with small size.
2. Read model card (license, intended use).
3. Load via `pipeline` or `AutoModelForSequenceClassification`.
4. Run on a sample sentence.
5. Confirm files are cached locally so next run is faster.

## Code example

Run as `python modules/00_setup_and_tooling/notebooks/hf_quickstart.py` (requires internet on first run).

```python
"""Small Hugging Face quickstart (uses small public assets)."""

from datasets import load_dataset
from transformers import pipeline


def main() -> None:
    # Load a tiny slice of a public dataset (small and quick).
    # IMDB is a common sentiment dataset; we only take 5 rows for a sanity check.
    ds = load_dataset("imdb", split="train[:5]")
    print("Dataset rows:", len(ds))
    print("First label:", ds[0]["label"])
    print("First text (truncated):", ds[0]["text"][:120])

    # Use a small sentiment pipeline model.
    # This downloads the model on first use, then uses cache.
    clf = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english",
    )

    samples = [
        "I love learning how AI works.",
        "This bug is frustrating, but I'll fix it.",
    ]
    results = clf(samples)

    for text, r in zip(samples, results):
        print("---")
        print("text:", text)
        print("label:", r["label"], "score:", round(r["score"], 4))


if __name__ == "__main__":
    main()
```

### Useful CLI commands

```bash
# Login (only needed for gated/private models)
huggingface-cli login

# See cache info (if huggingface-cli installed)
huggingface-cli whoami

# Alternative newer CLI name in some installs
hf auth whoami
```

## Common mistakes and pitfalls

- **Downloading huge models by accident**: check model size before loading.
- **Ignoring license/model card**: can cause misuse or legal issues.
- **No disk space for cache**: model downloads can be several GB.
- **Auth errors for gated models**: accept license on Hub and login locally.
- **Confusing model family names**: e.g., base vs instruct vs chat variants.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 6".

- 🟢 Easy: Run the HF quickstart script and observe the cached download.
- 🟡 Medium: Load 10 rows from a dataset and print column names and one sample.
- 🟡 Medium: Pick one model card on Hugging Face and write 5 bullets: purpose, size, license, limits, intended use.

## Recap

- Hugging Face Hub hosts models/datasets; `transformers` and `datasets` are the main Python clients.
- Downloads are cached locally; first run is slower than later runs.
- Always check model/dataset cards and licenses.
- Use tokens only when needed and keep them private.

### Self-check questions

1. What is the difference between the Hub and the `transformers` library?
2. Why are model cards important?
3. What happens when you load the same model name twice?

## Further reading

- Hugging Face Hub docs: https://huggingface.co/docs/hub/index
- Transformers docs: https://huggingface.co/docs/transformers/index
- Datasets docs: https://huggingface.co/docs/datasets/index
- Model cards: https://huggingface.co/docs/hub/model-cards
