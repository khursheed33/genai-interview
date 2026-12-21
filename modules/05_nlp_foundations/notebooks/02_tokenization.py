"""Lesson 2: Tokenization demo with a tiny BPE implementation.

No external tokenizer downloads. Uses a small inline corpus.
"""

from __future__ import annotations

from collections import Counter


def word_to_symbols(word: str) -> tuple[str, ...]:
    """Represent a word as space-separated symbols ending with </w>."""
    return tuple(list(word) + ["</w>"])


def get_pair_counts(vocab: dict[tuple[str, ...], int]) -> Counter[tuple[str, str]]:
    counts: Counter[tuple[str, str]] = Counter()
    for symbols, freq in vocab.items():
        for i in range(len(symbols) - 1):
            counts[(symbols[i], symbols[i + 1])] += freq
    return counts


def merge_pair(pair: tuple[str, str], vocab: dict[tuple[str, ...], int]) -> dict[tuple[str, ...], int]:
    merged: dict[tuple[str, ...], int] = {}
    a, b = pair
    replacement = a + b
    for symbols, freq in vocab.items():
        new_symbols = []
        i = 0
        while i < len(symbols):
            if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
                new_symbols.append(replacement)
                i += 2
            else:
                new_symbols.append(symbols[i])
                i += 1
        merged[tuple(new_symbols)] = merged.get(tuple(new_symbols), 0) + freq
    return merged


def train_bpe(corpus: dict[str, int], num_merges: int) -> list[tuple[str, str]]:
    vocab = {word_to_symbols(w): freq for w, freq in corpus.items()}
    merges: list[tuple[str, str]] = []
    for step in range(num_merges):
        pair_counts = get_pair_counts(vocab)
        if not pair_counts:
            break
        # Deterministic tie-break: highest freq, then lexicographic pair.
        best_pair = max(pair_counts, key=lambda p: (pair_counts[p], p))
        vocab = merge_pair(best_pair, vocab)
        merges.append(best_pair)
        print(f"merge {step+1}: {best_pair[0]} + {best_pair[1]} -> {best_pair[0]+best_pair[1]} (freq={pair_counts[best_pair]})")
    print("final vocab symbols:", sorted({sym for symbols in vocab for sym in symbols}))
    return merges


def apply_bpe(word: str, merges: list[tuple[str, str]]) -> list[str]:
    symbols = list(word_to_symbols(word))
    for a, b in merges:
        i = 0
        new_symbols = []
        while i < len(symbols):
            if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
                new_symbols.append(a + b)
                i += 2
            else:
                new_symbols.append(symbols[i])
                i += 1
        symbols = new_symbols
    return symbols


def whitespace_tokenize(text: str) -> list[str]:
    return text.lower().strip().split()


def character_tokenize(text: str) -> list[str]:
    return list(text.lower().replace(" ", "_"))


def main() -> None:
    corpus = {"low": 5, "lower": 2, "newest": 6, "widest": 3}
    print("=== Train tiny BPE ===")
    merges = train_bpe(corpus, num_merges=6)
    print("merges:", merges)

    print("\n=== Tokenize words with learned BPE ===")
    for word in ["low", "lowest", "newer", "widest"]:
        print(word, "->", apply_bpe(word, merges))

    print("\n=== Compare tokenization styles ===")
    sentence = "lowest newer widest"
    words = whitespace_tokenize(sentence)
    chars = character_tokenize(sentence)
    bpe_tokens = []
    for w in words:
        bpe_tokens.extend(apply_bpe(w, merges))
    print("sentence:", sentence)
    print("word tokens     :", words, "(count=", len(words), ")")
    print("char tokens     :", chars, "(count=", len(chars), ")")
    print("bpe tokens      :", bpe_tokens, "(count=", len(bpe_tokens), ")")

    print("\n=== Special tokens (concept demo) ===")
    vocab = ["[PAD]", "[UNK]", "[BOS]", "[EOS]"] + sorted({s for w in corpus for s in apply_bpe(w, merges)})
    token_to_id = {tok: i for i, tok in enumerate(vocab)}
    print("vocab size:", len(vocab))
    demo = ["[BOS]"] + apply_bpe("lowest", merges) + ["[EOS]"]
    ids = [token_to_id.get(tok, token_to_id["[UNK]"]) for tok in demo]
    print("tokens:", demo)
    print("ids   :", ids)


if __name__ == "__main__":
    main()
