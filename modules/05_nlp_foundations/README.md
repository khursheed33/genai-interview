# Module 5 — NLP Foundations

## Goals

- Build clean, reproducible text preprocessing pipelines for natural language data.
- Understand and implement basic tokenization, including a tiny Byte Pair Encoding (BPE) demo.
- Explain distributional word embeddings and compute similarity with small examples.
- Understand language modeling, perplexity, and sequence-to-sequence models with attention.
- Build intuition for how attention connects to Transformers (Module 6).

## Prerequisites

- [Module 1 — Python for AI](../01_python_for_ai/README.md) (NumPy, pandas, vectorized thinking).
- [Module 2 — Math Foundations](../02_math_foundations/README.md) (probability, information theory, optimization basics).
- [Module 4 — Deep Learning Fundamentals](../04_deep_learning_fundamentals/README.md) (neural networks, training loops, PyTorch basics).

## Estimated Time

10–14 hours

## Lessons

| # | Lesson | File | Time |
|---|---|---|---:|
| 1 | Text Preprocessing | [lessons/01_text_preprocessing.md](lessons/01_text_preprocessing.md) | 1.5 hr |
| 2 | Tokenization: BPE & WordPiece | [lessons/02_tokenization_bpe_wordpiece.md](lessons/02_tokenization_bpe_wordpiece.md) | 2 hr |
| 3 | Embeddings: Word2Vec & GloVe | [lessons/03_embeddings_word2vec_glove.md](lessons/03_embeddings_word2vec_glove.md) | 2 hr |
| 4 | Language Modeling | [lessons/04_language_modeling.md](lessons/04_language_modeling.md) | 2 hr |
| 5 | Sequence-to-Sequence | [lessons/05_sequence_to_sequence.md](lessons/05_sequence_to_sequence.md) | 2 hr |
| 6 | Attention Mechanism | [lessons/06_attention_mechanism.md](lessons/06_attention_mechanism.md) | 2 hr |

## Checkpoint

- Mini-project: build a small text classifier on an inline synthetic corpus using tokenization + simple embeddings/features, and compare to a bag-of-words baseline. Report accuracy and a few failure cases.

## What You Can Build After This

- A text preprocessing and tokenization pipeline for small NLP experiments.
- A tiny BPE tokenizer and an intuition for WordPiece-style tokenization.
- Simple embedding-based similarity and a baseline text classifier.
- A toy next-token language model and a tiny seq2seq + attention demo.

## Files

- `lessons/` — lesson notes
- `notebooks/` — runnable Python scripts (small inline synthetic corpora only)
- `exercises/05_exercises.md` — practice problems
- `solutions/05_solutions.md` — full solutions
- `quiz.md` — 15-question multiple-choice quiz with answer key
