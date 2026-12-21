# Lesson 01 — Text Preprocessing

## Why it matters

Natural Language Processing (NLP) models do not read raw text the way humans do. They operate on numbers derived from text. **Text preprocessing** turns messy, real-world strings into a consistent form so that tokenization, features, and models behave predictably. Small preprocessing choices (lowercasing, punctuation handling, Unicode normalization) can change model quality, evaluation results, and even security (e.g., confusing look-alike characters).

## Prerequisites

- [Module 1: Pandas DataFrames](../../01_python_for_ai/lessons/03_pandas_dataframes.md)
- [Module 1: Data Cleaning](../../01_python_for_ai/lessons/04_data_cleaning.md)

## Key terms

- **Natural Language Processing (NLP)**: The field of building systems that work with human language (text or speech).
- **Corpus**: A collection of text documents used for analysis or training. (Plural: corpora.)
- **Document**: A single text item in a corpus (a sentence, review, email, etc.).
- **Unicode**: A universal standard that assigns a unique code point to characters across writing systems.
- **Code point**: The numeric identifier for a Unicode character (written like `U+00E9`).
- **UTF-8**: A common encoding that represents Unicode code points as bytes.
- **Normalization (Unicode normalization)**: Converting text into a standard Unicode form so equivalent characters compare consistently.
- **Token**: A unit of text produced by tokenization (often a word, subword, character, or punctuation symbol).
- **Tokenization**: The process of splitting text into tokens.
- **Stopword**: A very common word (like "the", "is") that is sometimes removed in simple NLP pipelines.
- **Stemming**: A rule-based process that chops word endings to produce a rough root form (a "stem").
- **Lemmatization**: Mapping a word to its dictionary base form (a "lemma") using vocabulary and grammar rules.
- **Vocabulary**: The set of tokens a system knows or uses.
- **Out-of-vocabulary (OOV)**: A token not present in a vocabulary.

## Intuition

Think of preprocessing as cleaning and standardizing ingredients before cooking. If one recipe writes "Café", another "Cafe\u0301", and another "CAFE", a naive system may treat them as different. Preprocessing makes equivalent text look equivalent, and it defines what counts as a "word" or token.

A good pipeline is not "more cleaning is always better." Removing stopwords may help a tiny bag-of-words classifier but hurt a language model that needs grammar. The right preprocessing depends on the task.

## Formal explanation

### A simple preprocessing pipeline

A typical text pipeline for classical NLP looks like:

1. **Decode/ensure Unicode**: read text as Unicode (not broken bytes).
2. **Normalize Unicode**: apply a standard form such as NFC or NFKC.
3. **Case handling**: often lowercase for retrieval/classification (task-dependent).
4. **Tokenize**: split into tokens using rules or a trained tokenizer.
5. **Optional filtering**: remove stopwords, punctuation, or rare tokens (task-dependent).
6. **Optional morphological normalization**: stemming or lemmatization.
7. **Vectorize**: convert tokens to numbers (bag-of-words, TF-IDF, embeddings). Vectorization is covered later in this module.

### Unicode normalization

Unicode can represent the same visible character in different ways. For example, "é" can be:
- a single composed code point: `U+00E9`
- or `e` (`U+0065`) + combining acute accent (`U+0301`)

These look the same but are different sequences. **NFC** composes characters; **NFD** decomposes them. **NFKC/NFKD** also apply compatibility mappings (e.g., some full-width characters map to ASCII forms). Normalization makes string equality and token counts stable.

### Stemming vs lemmatization

- **Stemming** is fast and crude: "running", "runs" -> "run" (often), but may produce non-words ("studies" -> "studi").
- **Lemmatization** is more accurate: "better" -> "good" (with proper rules), "running" -> "run", but requires linguistic resources.

For this course we focus on the concepts and simple rule-based examples; production systems often use libraries like spaCy or NLTK.

## Worked example

### Example A: Unicode + normalization

Suppose a corpus contains two documents:

- $d_1$ = `"Café"` (composed `é`, U+00E9)
- $d_2$ = `"Cafe\u0301"` (`e` + combining accent)

Without normalization, a computer sees different code point sequences:

- $d_1$ length in code points = 4 (`C, a, f, é`)
- $d_2$ length in code points = 5 (`C, a, f, e,  ́`)

After NFC normalization, both become the same 4-code-point string `"Café"`. This prevents duplicate tokens like `"Café"` and `"Café"`.

### Example B: Tokenization and stopword removal

Text: `"The cats are running, faster than the dogs!"`

A simple whitespace/punctuation tokenizer (lowercased) produces:

`["the", "cats", "are", "running", "faster", "than", "the", "dogs"]`

If we remove stopwords `{the, are, than}` we get:

`["cats", "running", "faster", "dogs"]`

Token counts changed from 8 to 4. This may help a small classifier focus on content words, but we lost grammatical information. For a language model (Lesson 4), removing stopwords would destroy the sentence.

### Example C: Stemming (toy rule)

A tiny suffix rule: remove `"ing"` or `"s"` (if length > 4).

- `"running"` -> `"runn"` (crude)
- `"cats"` -> `"cat"`
- `"faster"` -> `"faster"` (no rule)

This shows why stemming is approximate.

## Code example

Run: `python modules/05_nlp_foundations/notebooks/01_text_preprocessing.py`

```python
import re
import unicodedata

text = "The Café cats are running, faster than the dogs!"
# Normalize Unicode (compose accented characters)
text = unicodedata.normalize("NFC", text)
# Lowercase and tokenize with a simple regex
tokens = re.findall(r"[a-zà-ÿ]+", text.lower())
stopwords = {"the", "are", "than"}
filtered = [t for t in tokens if t not in stopwords]
print(tokens)
print(filtered)
```

## Common mistakes and pitfalls

- **Over-cleaning**: stripping punctuation/emojis/numbers can remove meaning (e.g., "I love this!!!" vs "I love this").
- **Lowercasing blindly**: harms tasks where case matters (named entities, "US" vs "us", code).
- **Ignoring Unicode**: accented characters, emojis, and non-Latin scripts break naive ASCII-only pipelines.
- **Stopword removal for generative tasks**: language models need function words to learn grammar.
- **Stemming/lemmatization mismatch**: applying an English stemmer to multilingual text produces garbage.
- **Data leakage through preprocessing**: fitting vocab/IDF on the full dataset (including test) leaks information; in real projects fit on training data only.

## Practice

See [exercises/05_exercises.md](../exercises/05_exercises.md) — Lesson 1.

- 🟢 Normalize two visually identical strings with different Unicode forms and show they become equal.
- 🟡 Write a tokenizer that keeps apostrophes (e.g., "don't") and compare to a naive splitter.
- 🔴 Build a small preprocessing function with options (lowercase, stopwords, stemming) and measure how vocabulary size changes on a tiny corpus.

## Recap

- Preprocessing standardizes raw text into consistent tokens for downstream models.
- Unicode normalization prevents equivalent strings from being treated as different.
- Tokenization defines the units a model sees; stopwords/stemming are task-dependent choices.
- There is no universal "best" pipeline—choose based on the task and data.

### Self-check questions

1. Why can two identical-looking strings compare as different in Python?
2. When would removing stopwords be harmful?
3. What is the difference between stemming and lemmatization?

## Further reading

- Python Unicode HOWTO: https://docs.python.org/3/howto/unicode.html
- Unicode Normalization Forms (UAX #15): https://unicode.org/reports/tr15/
- spaCy linguistic features (tokenization/lemmatization): https://spacy.io/usage/linguistic-features
- Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft), Chapter 2: https://web.stanford.edu/~jurafsky/slp3/
