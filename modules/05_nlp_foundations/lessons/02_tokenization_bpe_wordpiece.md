# Lesson 02 — Tokenization: BPE & WordPiece

## Why it matters

Lesson 1 showed basic whitespace/regex tokenization. Real language models need a tokenization strategy that handles huge vocabularies, rare words, typos, and new words without breaking. **Subword tokenization** solves this by splitting words into frequent pieces. This is the standard input layer for modern LLMs and Transformers (Module 6).

## Prerequisites

- [Lesson 1: Text Preprocessing](01_text_preprocessing.md)
- [Module 1: NumPy Fundamentals](../../01_python_for_ai/lessons/01_numpy_fundamentals.md)

## Key terms

- **Word tokenization**: Splitting text into word-level tokens (e.g., by spaces/punctuation).
- **Character tokenization**: Using individual characters as tokens.
- **Subword tokenization**: Representing words as sequences of frequent subword units (pieces of words).
- **Vocabulary (vocab)**: The fixed set of tokens known to a tokenizer/model, each usually mapped to an integer ID.
- **Token ID**: The integer index of a token in the vocabulary.
- **Out-of-vocabulary (OOV)**: A token not in the vocabulary. Subword methods reduce OOV by composing unknown words from known pieces.
- **Byte Pair Encoding (BPE)**: A subword algorithm that starts from characters and repeatedly merges the most frequent adjacent pair.
- **Merge**: A BPE rule that combines two adjacent symbols into one new symbol.
- **WordPiece**: A subword algorithm (used by BERT-family models) that builds a vocabulary by selecting pieces that maximize a likelihood-based score.
- **Special token**: A reserved token with a control meaning, such as start/end/padding/unknown.
- **[UNK]**: A special token meaning "unknown" (used when a tokenizer cannot represent input).
- **[PAD]**: A special token used to pad sequences to the same length in a batch.
- **[BOS]/[EOS]**: Special tokens marking beginning/end of a sequence (names vary by model).
- **Detokenization**: Converting tokens back into readable text.

## Intuition

Imagine a vocabulary as a toolbox.

- **Word-level vocab** needs a tool for every possible word. It fails on unseen words like "chatgpting" and becomes huge.
- **Character-level vocab** is tiny and never has OOV, but sequences become very long ("u", "n", "b", "e", "l", "i", "e", "v", "a", "b", "l", "e"...), making learning harder.
- **Subword vocab** is the middle ground: common words stay whole ("the"), rare words split into meaningful pieces ("un", "believ", "able"). The model can still represent new words by composing pieces.

## Formal explanation

### BPE algorithm (training)

Input: a corpus split into words, with word frequencies. Represent each word as characters plus an end-of-word marker (e.g., `</w>`).

1. Initialize the vocabulary as all characters (plus `</w>`).
2. Count frequencies of adjacent symbol pairs across the corpus.
3. Find the most frequent pair `(a, b)`.
4. Add merge rule `a + b -> ab` to the merge list and add `ab` to the vocabulary.
5. Replace all occurrences of `(a, b)` with `ab` in the corpus representation.
6. Repeat steps 2–5 until reaching a target vocabulary size or merge count.

The learned merge list is the tokenizer's "training result." To tokenize new text, apply merges in the same order.

### WordPiece (concept)

WordPiece also builds subword units but chooses merges using a likelihood/objective criterion rather than raw pair frequency. In common implementations (e.g., BERT-style tokenizers), non-initial subword pieces are marked with `##` (such as `play`, `##ing`) so the model can distinguish word starts from continuations.

We do not implement WordPiece training here; the key idea is: it is a subword vocabulary learned to represent a corpus efficiently.

### Why subwords reduce OOV

If "playing" is unseen but the vocab contains `play` and `##ing` (or BPE pieces `play` + `ing`), the tokenizer can represent it as `[play, ##ing]`. Only truly unknown characters/symbols become `[UNK]`.

## Worked example

### Tiny BPE merge demo

Corpus (word frequencies):
- `low` : 5
- `lower` : 2
- `newest` : 6
- `widest` : 3

Initial representation (characters + end marker):
- `l o w </w>` (5)
- `l o w e r </w>` (2)
- `n e w e s t </w>` (6)
- `w i d e s t </w>` (3)

**Step 1: count adjacent pairs.**
- `e s` appears in `newest` (6) and `widest` (3) => total 9
- `s t` appears 9
- `l o` appears 7, `o w` appears 7, `w e` appears 8, `e w` appears 6, etc.

Most frequent is `e s` (9) (tie with `s t`; break ties consistently). Merge `e + s -> es`.

**Step 2:** corpus now contains `n e w es t </w>` and `w i d es t </w>`. The pair `es t` now appears 9 times. Merge `es + t -> est`.

**Step 3:** now `n e w est </w>`, `w i d est </w>`. Pair `l o` appears 7. Merge `l + o -> lo`.

**Step 4:** `lo w` appears 7. Merge `lo + w -> low`.

After 4 merges, the vocab includes: base chars, `</w>`, `es`, `est`, `lo`, `low`.

Now tokenize `lowest` (unseen word):
- start: `l o w e s t </w>`
- apply `e+s -> es`: `l o w es t </w>`
- apply `es+t -> est`: `l o w est </w>`
- apply `l+o -> lo`: `lo w est </w>`
- apply `lo+w -> low`: `low est </w>`

Result: `["low", "est", "</w>"]` (3 tokens). The unseen word was represented without `[UNK]`.

## Code example

Run: `python modules/05_nlp_foundations/notebooks/02_tokenization.py`

```python
# Tiny BPE training demo (inline corpus, no downloads)
corpus = {"low": 5, "lower": 2, "newest": 6, "widest": 3}

def get_vocab(corpus):
    return {" ".join(list(word)) + " </w>": freq for word, freq in corpus.items()}

vocab = get_vocab(corpus)
# count pairs, merge most frequent, repeat...
# (see notebook for full runnable implementation)
```

## Common mistakes and pitfalls

- **Confusing tokens with words**: a "token" may be a word, subword, character, or special symbol.
- **Assuming BPE is "semantic"**: BPE merges are frequency-driven; pieces are not always meaningful morphemes.
- **Forgetting special tokens**: padding/unknown/start/end tokens affect sequence lengths and model behavior.
- **Inconsistent preprocessing before tokenization**: training and inference must use the same normalization/tokenizer rules.
- **Comparing token counts across tokenizers**: 100 tokens from one tokenizer is not the same text length as 100 from another.

## Practice

See [exercises/05_exercises.md](../exercises/05_exercises.md) — Lesson 2.

- 🟢 Manually perform two BPE merges on a tiny corpus and show the updated vocabulary.
- 🟡 Extend the notebook BPE demo to tokenize a new unseen word and explain the result.
- 🔴 Compare word, character, and BPE tokenization on the same sentence (token count, OOV behavior, pros/cons).

## Recap

- Subword tokenization balances word-level and character-level tradeoffs.
- BPE learns merge rules by repeatedly combining the most frequent adjacent pair.
- WordPiece is a related subword method that uses a likelihood-based selection criterion.
- Special tokens like `[UNK]`, `[PAD]`, `[BOS]`, `[EOS]` carry control information.

### Self-check questions

1. Why does subword tokenization reduce OOV compared to word tokenization?
2. What does a BPE "merge" do?
3. Why might character tokenization be harder for a model than subword tokenization?

## Further reading

- Sennrich, Haddow, Birch (2016), *Neural Machine Translation of Rare Words with Subword Units* (BPE for NMT): https://arxiv.org/abs/1508.07909
- Wu et al. (2016), *Google's Neural Machine Translation System* (WordPiece usage): https://arxiv.org/abs/1609.08144
- Hugging Face Tokenizers summary (conceptual reference): https://huggingface.co/docs/transformers/tokenizer_summary
