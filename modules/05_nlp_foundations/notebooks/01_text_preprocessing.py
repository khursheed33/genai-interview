"""Lesson 1: Text preprocessing demo (inline, no downloads).

Shows Unicode normalization, simple tokenization, stopword filtering,
and a tiny rule-based stemmer.
"""

from __future__ import annotations

import re
import unicodedata


def normalize_text(text: str) -> str:
    """Normalize Unicode to NFC and lowercase."""
    return unicodedata.normalize("NFC", text).lower()


def simple_tokenize(text: str) -> list[str]:
    """Tokenize into word-like tokens (keeps accented latin chars)."""
    return re.findall(r"[a-zà-ÿ']+", normalize_text(text))


def toy_stem(token: str) -> str:
    """Very small rule-based stemmer for demonstration only."""
    for suffix in ("ing", "ed", "es", "s"):
        if token.endswith(suffix) and len(token) > len(suffix) + 2:
            return token[: -len(suffix)]
    return token


def main() -> None:
    # Two visually similar strings with different Unicode representations.
    composed = "Café"
    decomposed = "Cafe\u0301"  # 'e' + combining acute accent
    print("=== Unicode normalization ===")
    print("composed == decomposed:", composed == decomposed)
    print("len(composed), len(decomposed):", len(composed), len(decomposed))
    c_nfc = unicodedata.normalize("NFC", composed)
    d_nfc = unicodedata.normalize("NFC", decomposed)
    print("after NFC equal:", c_nfc == d_nfc)
    print("NFC code points:", [hex(ord(ch)) for ch in d_nfc])

    # Tiny synthetic corpus.
    corpus = [
        "The Café cats are running, faster than the dogs!",
        "Cafe\u0301 owners love their cats.",
        "Dogs are running in the park.",
    ]
    stopwords = {"the", "are", "than", "in", "their"}

    print("\n=== Tokenization + stopword removal ===")
    vocab = set()
    for doc in corpus:
        tokens = simple_tokenize(doc)
        filtered = [t for t in tokens if t not in stopwords]
        stemmed = [toy_stem(t) for t in filtered]
        vocab.update(stemmed)
        print("doc:", doc)
        print("  tokens :", tokens)
        print("  filtered:", filtered)
        print("  stemmed:", stemmed)

    print("\nVocabulary size after stemming:", len(vocab))
    print("Vocabulary:", sorted(vocab))

    # Show why preprocessing choices matter.
    print("\n=== Task-dependent choice ===")
    s = "I love this!!!"
    print("original:", s)
    print("aggressive alpha-only tokens:", re.findall(r"[a-z]+", s.lower()))
    print("note: punctuation/emphasis removed; may hurt sentiment analysis")


if __name__ == "__main__":
    main()
