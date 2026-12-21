# Module 5 Exercises — NLP Foundations

## Lesson 1 — Text Preprocessing

### 🟢 Easy
1. Normalize `"Cafe\u0301"` and `"Café"` using Unicode NFC. Show they are equal after normalization and print their code points.
2. Tokenize `"The cats are running, faster than the dogs!"` with a simple regex and list the tokens.

### 🟡 Medium
3. Write a tokenizer that keeps contractions like `"don't"` as a token and compare it to a tokenizer that splits on every non-letter.
4. On a 3-document synthetic corpus, compare vocabulary size with and without stopword removal and stemming.

### 🔴 Hard
5. Build a preprocessing function `preprocess(text, lowercase=True, remove_stopwords=False, stem=False)` and show how each option changes tokens for 5 sample sentences.

---

## Lesson 2 — Tokenization: BPE & WordPiece

### 🟢 Easy
1. Given corpus `low:5, lower:2, newest:6, widest:3`, perform the first two BPE merges by hand.
2. Explain why character tokenization avoids OOV but creates longer sequences.

### 🟡 Medium
3. Extend `02_tokenization.py` to tokenize `lowest`, `newer`, and `wider`. Explain which tokens are reused.
4. Create a tiny vocab with special tokens `[PAD],[UNK],[BOS],[EOS]` and map a tokenized sentence to IDs.

### 🔴 Hard
5. Compare word, character, and BPE tokenization for 3 sentences. Report token counts and discuss which would struggle with a new word like `"lowestest"`.

---

## Lesson 3 — Embeddings: Word2Vec & GloVe

### 🟢 Easy
1. Compute cosine similarity by hand for `a=[1,2]`, `b=[2,4]` and `c=[-1,0]`.
2. Why does one-hot encoding give cosine similarity 0 between different words?

### 🟡 Medium
3. Build a 5-word co-occurrence matrix (window size 1) for a tiny 2-sentence corpus and identify which words share contexts.
4. Use TF-IDF cosine similarity on 4 synthetic documents and return the top-2 most similar documents to a query document.

### 🔴 Hard
5. Create a small "embedding" table (8 words, 3 dims) by hand where animals cluster together and vehicles cluster together. Verify with cosine similarities and explain limitations of hand-built embeddings.

---

## Lesson 4 — Language Modeling

### 🟢 Easy
1. From the 3-sentence corpus in the lesson, compute $P_{MLE}(cats\mid like)$ and $P_{add1}(cats\mid like)$.
2. Why does MLE assign probability 0 to unseen bigrams?

### 🟡 Medium
3. Compute perplexity for `<s> you like cats </s>` using the smoothed bigram model from the lesson/notebook.
4. Add one more sentence to the corpus and show how probabilities change.

### 🔴 Hard
5. Modify `04_language_modeling.py` to train the tiny character LM on a different synthetic string and compare greedy samples from two different start characters.

---

## Lesson 5 — Sequence-to-Sequence

### 🟢 Easy
1. For target `<BOS> chat mange <EOS>`, list teacher-forcing decoder inputs and targets.
2. What is the context vector in a basic encoder-decoder RNN seq2seq model?

### 🟡 Medium
3. Perform one beam search step by hand with beam width 2 using probabilities of your choice (at least 3 tokens).
4. Explain why log probabilities are used instead of raw probabilities in beam search.

### 🔴 Hard
5. Extend the toy beam search in `05_seq2seq_attention.py` to a third step and show a case where beam search keeps a path greedy would not prefer initially.

---

## Lesson 6 — Attention Mechanism

### 🟢 Easy
1. Compute dot-product scores and softmax weights for query `[1,0]` and keys `[1,0],[0,1],[1,1]`.
2. Verify that the attention weights sum to 1.

### 🟡 Medium
3. Change the query in `06_attention_demo.py` to `[0.5, 0.5]` and explain which token gets the most attention.
4. Explain the difference between Bahdanau and Luong attention in one paragraph.

### 🔴 Hard
5. Implement a tiny Luong "general" score with matrix $W$ and compare its weights to dot-product attention on the same query/keys. Explain what $W$ allows the model to do.
