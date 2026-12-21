# Module 5 Solutions — NLP Foundations

## Lesson 1 — Text Preprocessing

1. **Unicode normalization**  
`unicodedata.normalize("NFC", "Cafe\u0301") == unicodedata.normalize("NFC", "Café")` is `True`. Both become 4 code points: `U+0043 U+0061 U+0066 U+00E9`.

2. **Tokenization**  
Using a simple word regex and lowercasing gives: `["the", "cats", "are", "running", "faster", "than", "the", "dogs"]` (punctuation removed).

3. **Contractions**  
A tokenizer like `r"[a-z']+"` on `"don't stop"` gives `["don't", "stop"]`. A tokenizer like `r"[a-z]+"` gives `["don", "t", "stop"]`, which loses the contraction structure.

4. **Vocab size**  
Example corpus: `["The cats are running", "Dogs are running fast", "Cats and dogs"]`. Without stopword removal/stemming vocab includes `the, cats, are, running, dogs, fast, and` (8). With stopwords removed and simple stemming it can shrink to `cat, run, dog, fast` (4). Exact size depends on rules.

5. **Preprocess function**  
```python
import re, unicodedata
STOP = {"the","are","is","and","in","to"}
def toy_stem(t):
    for s in ("ing","ed","s"):
        if t.endswith(s) and len(t) > len(s)+2: return t[:-len(s)]
    return t
def preprocess(text, lowercase=True, remove_stopwords=False, stem=False):
    text = unicodedata.normalize("NFC", text)
    if lowercase: text = text.lower()
    toks = re.findall(r"[a-zà-ÿ']+", text)
    if remove_stopwords: toks = [t for t in toks if t not in STOP]
    if stem: toks = [toy_stem(t) for t in toks]
    return toks
```
Example: `"The cats are running"` -> lowercase only `['the','cats','are','running']`; +stopword removal `['cats','running']`; +stemming `['cat','run']`.

---

## Lesson 2 — Tokenization: BPE & WordPiece

1. **First two merges**  
Initial symbols include `l o w </w>`, `l o w e r </w>`, `n e w e s t </w>`, `w i d e s t </w>`. Most frequent pair is `e s` (9) -> merge to `es`. Next most frequent becomes `es t` (9) -> merge to `est`.

2. **Character tokenization**  
It uses a tiny fixed vocabulary (characters) so unseen words can still be represented as characters (no OOV), but each word becomes many tokens, making sequences longer and harder to model.

3. **Extending BPE**  
Using the merges from the notebook (`e+s`, `es+t`, `l+o`, `lo+w`, `n+e`, `ne+w`):  
- `lowest` -> `['low', 'est', '</w>']` (reuses `low`, `est`)  
- `newer` -> `['new', 'e', 'r', '</w>']` (reuses `new`)  
- `wider` -> `['w', 'i', 'd', 'e', 'r', '</w>']` (only base chars; limited by small corpus)

4. **Special tokens/IDs**  
Example vocab: `[PAD]=0,[UNK]=1,[BOS]=2,[EOS]=3, low=4, est=5, </w>=6`. Sentence tokens `[BOS, low, est, </w>, EOS]` -> IDs `[2,4,5,6,3]`.

5. **Comparison**  
Sentence `lowest newer widest`:
- Word: `['lowest','newer','widest']` (3 tokens) but `lowestest` would be OOV.
- Char: long sequence (many tokens) but no OOV.
- BPE: medium length (e.g., `low est </w> new er </w> ...` depending on merges), handles unseen words by composing known pieces; still may split oddly with tiny training corpus.

---

## Lesson 3 — Embeddings: Word2Vec & GloVe

1. **Cosine by hand**  
`a=[1,2], b=[2,4]`: dot=10, ||a||=sqrt(5), ||b||=sqrt(20), cosine=10/sqrt(100)=1.0.  
`a·c = 1*(-1)+2*0 = -1`, ||c||=1, cosine(a,c) = -1/sqrt(5) = -0.4472.

2. **One-hot similarity**  
Different one-hot vectors have 1s in different positions, so dot product is 0 and cosine similarity is 0. They encode identity, not meaning.

3. **Co-occurrence (window 1)**  
Corpus: `"cat sat mat"`, `"dog sat rug"`. Tokens around `sat` include `cat, mat, dog, rug`, so `cat` and `dog` share the context word `sat` (similar row pattern) while `mat` and `rug` also share `sat`.

4. **TF-IDF similarity**  
Using `TfidfVectorizer` + `cosine_similarity` (as in notebook), doc most similar to `"the cat sat on the mat"` is `"the dog sat on the rug"`, then `"the car drove on the road"`. Exact scores depend on vectorizer settings.

5. **Hand-built embedding table**  
Example:
`cat=[0.9,0.8,0.1], dog=[0.85,0.75,0.15], lion=[0.8,0.7,0.2], car=[0.1,0.2,0.9], truck=[0.15,0.25,0.85], bus=[0.2,0.3,0.8], apple=[0.7,0.1,0.2], banana=[0.75,0.15,0.25]`. Cosine(cat,dog) will be high (~0.999) and cosine(cat,car) low (~0.45 in this toy). Limitations: hand-crafted, subjective, not learned from data, wrong for many meanings/contexts.

---

## Lesson 4 — Language Modeling

1. **Bigram probabilities**  
`P_MLE(cats|like)=2/3=0.6667`. `P_add1(cats|like)=(2+1)/(3+7)=3/10=0.3`.

2. **Zero probability**  
MLE uses count/total. If a bigram never appears, count is 0 so probability is 0; then any sentence containing it gets total probability 0.

3. **Perplexity for `<s> you like cats </s>`**  
Using same smoothed model: `P(you|<s>)=(1+1)/(3+7)=0.2`, `P(like|you)=(1+1)/(1+7)=0.25`, `P(cats|like)=0.3`, `P(</s>|cats)=(2+1)/(2+7)=0.3333`.  
Avg NLL = -1/4(ln0.2+ln0.25+ln0.3+ln0.3333)= -1/4(-1.6094-1.3863-1.2040-1.0986)=1.3246. PP=exp(1.3246)=3.761.

4. **Adding a sentence**  
Adding `<s> i like birds </s>` increases V and counts. `P(cats|like)` becomes `(2+1)/(4+8)=0.25` (down from 0.3), and `P(birds|like)` becomes `(1+1)/(4+8)=0.1667` instead of 0.0833.

5. **Tiny char LM modification**  
Change `text` or start token. Example: starting from `"y"` may produce `"you like cats..."` patterns; starting from `"i"` may produce `"i like..."`. Greedy sampling is deterministic given the same trained model/seed.

---

## Lesson 5 — Sequence-to-Sequence

1. **Teacher forcing**  
Target: `<BOS> chat mange <EOS>`  
- input `<BOS>` -> target `chat`  
- input `chat` -> target `mange`  
- input `mange` -> target `<EOS>`

2. **Context vector**  
In basic RNN seq2seq, it's usually the encoder's final hidden state (a fixed-size summary of the input sequence).

3. **Beam search step**  
Suppose beams after step 1: A (logp -0.5), B (logp -0.7), beam width 2. Expansions: A->x -0.9, A->y -1.2, B->x -0.8, B->y -1.6. Keep top 2 overall: B->x (-0.8), A->x (-0.9).

4. **Why log probabilities**  
Products of many probabilities underflow to 0 in floating point. Logs turn products into sums (`log ab = log a + log b`), preserving ranking and numerical stability.

5. **Beam search extension**  
A path with a weaker first token can become best after step 2/3 if its continuations have high probability. The notebook's beam logic can be extended by adding `step3` probabilities and another expansion loop.

---

## Lesson 6 — Attention Mechanism

1. **Scores/weights**  
Query `[1,0]`, keys `[1,0],[0,1],[1,1]` give dot scores `[1,0,1]`. Softmax: `exp(1)/(exp(1)+exp(0)+exp(1))=2.7183/6.4366=0.4223`, middle `1/6.4366=0.1554`, last `0.4223`.

2. **Sum to 1**  
`0.4223 + 0.1554 + 0.4223 = 1.0` (up to rounding).

3. **Query [0.5,0.5]**  
Scores with keys `[1,0],[0.2,0.1],[0,1]` are `[0.5,0.15,0.5]`. Softmax gives highest equal weights to `cat` and `fish` (0.4223 each) and lower for `eats` (0.1554), so context is roughly average of cat and fish.

4. **Bahdanau vs Luong**  
Bahdanau attention computes alignment with an additive learned scorer (small feedforward network over decoder state and encoder state), often using the previous decoder state. Luong attention uses simpler multiplicative/dot-style scorers (dot, general, concat variants) and is computationally convenient; the dot/general forms connect closely to Transformer attention.

5. **Luong general**  
`score = q^T W k`. With `W=[[0.8,0.2],[0.1,0.9]]`, query `[1,0]` becomes `[0.8,0.2]` before dotting keys, so scoring is in a learned transformed space. This lets the model learn which dimensions should interact, unlike plain dot product which treats dimensions as directly comparable.
