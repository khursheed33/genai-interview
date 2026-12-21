# Module 5 Quiz — NLP Foundations

Answer the multiple-choice questions. The answer key is at the end.

## Questions

**1. What is Unicode normalization used for?**  
A. Translating text between languages  
B. Converting equivalent Unicode representations into a consistent form  
C. Increasing vocabulary size  
D. Training a neural network faster

**2. Which statement about stopword removal is most accurate?**  
A. It always improves NLP performance  
B. It is always harmful  
C. It can help some tasks but may hurt tasks that need grammar/context  
D. It is required before tokenization

**3. In BPE, what is merged at each training step?**  
A. The most semantically similar pair of words  
B. The most frequent adjacent symbol pair  
C. Random adjacent characters  
D. The longest token

**4. What problem do subword tokenizers mainly reduce compared to word tokenizers?**  
A. GPU memory usage  
B. Out-of-vocabulary (OOV) issues  
C. The need for training data  
D. The need for embeddings

**5. Which is a special token commonly used for padding?**  
A. `[CLS]` only  
B. `[PAD]`  
C. `[BPE]`  
D. `[VEC]`

**6. What does an embedding represent?**  
A. A dense vector representation of an item such as a token  
B. A list of stopwords  
C. A Unicode normalization rule  
D. A grammar parse tree

**7. Cosine similarity measures...**  
A. The byte size difference between strings  
B. The angle/directional similarity between vectors  
C. The number of shared characters  
D. The perplexity of a model

**8. In Skip-gram Word2Vec, the model primarily predicts...**  
A. The document label from words  
B. Context words from a center word  
C. The center word from context words only by counting  
D. The next sentence from an image

**9. A bigram language model approximates $P(w_t \mid w_{<t})$ as...**  
A. $P(w_t)$  
B. $P(w_t \mid w_{t-1})$  
C. $P(w_{t-1} \mid w_t)$  
D. $P(w_t \mid w_{t-2}, w_{t-1})$

**10. Why is Laplace smoothing used?**  
A. To make training data larger  
B. To avoid zero probabilities for unseen n-grams  
C. To remove punctuation  
D. To convert words to embeddings

**11. Perplexity is best described as...**  
A. A measure of model size  
B. The exponential of average cross-entropy; lower is better on comparable setups  
C. The number of tokens in a vocabulary  
D. A measure of GPU speed

**12. In teacher forcing, the decoder receives...**  
A. A random token at every step  
B. The true previous target token during training  
C. Only the final encoder state  
D. No input tokens

**13. What does beam search keep at each decoding step?**  
A. Only the single best token ever seen  
B. The top $k$ partial sequences by score  
C. All possible sequences  
D. Only sequences with probability exactly 1

**14. In attention, what do the attention weights do?**  
A. They normalize Unicode text  
B. They determine how much each input position contributes to the context vector  
C. They store the vocabulary  
D. They replace the loss function

**15. Which statement about attention is correct?**  
A. Attention weights are negative and sum to 0  
B. Attention weights are non-negative and sum to 1 after softmax  
C. Attention can only be used with images  
D. Attention removes the need for tokenization

---

## Answer Key

1. **B** — Normalization makes equivalent Unicode representations consistent.
2. **C** — Stopword removal is task-dependent.
3. **B** — BPE repeatedly merges the most frequent adjacent pair.
4. **B** — Subwords compose unseen words from known pieces, reducing OOV.
5. **B** — `[PAD]` is the common padding token.
6. **A** — Embeddings are dense vector representations.
7. **B** — Cosine similarity measures directional similarity.
8. **B** — Skip-gram predicts context words from the center word.
9. **B** — A bigram uses the previous token only.
10. **B** — Smoothing prevents zero-probability unseen events.
11. **B** — Lower perplexity means less surprise on comparable data.
12. **B** — Teacher forcing uses the true previous target token.
13. **B** — Beam search keeps top $k$ candidates.
14. **B** — Weights control each input position's contribution.
15. **B** — Softmax produces non-negative weights that sum to 1.
