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
