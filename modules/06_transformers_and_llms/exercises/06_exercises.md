# Module 6 Exercises — Transformers & LLMs

## Lesson 1 — Transformer Architecture

### 🟢 Easy
1. For each task, label the best Transformer type (encoder-only / decoder-only / encoder-decoder): (a) sentiment classification, (b) chat text generation, (c) English-to-French translation.
2. What is the purpose of a causal mask in a decoder-only Transformer?

### 🟡 Medium
3. A decoder-only model has vocab size $V=50$, $d_{model}=16$, and sequence length $T=10$. What are the shapes of the token embedding output and the logits output?
4. Explain in 3-5 sentences why Transformers can be faster to train than RNNs on long sequences (even if attention is expensive).

### 🔴 Hard
5. Draw (ASCII is fine) the data flow for a decoder-only mini-GPT from token IDs to next-token logits. Label where position information and the causal mask enter.

---

## Lesson 2 — Self-Attention

### 🟢 Easy
1. Using $Q=[1,2], K=[2,1], V=[3,0]$ (single token attending to a single token), compute the dot-product score and scaled score with $d_k=2$.
2. Why do we apply softmax to attention scores?

### 🟡 Medium
3. Use the 3-token example from Lesson 2 and recompute row 2 attention weights **without** the causal mask.
4. For logits/scores row `[1, 0, -1]`, compute softmax probabilities by hand (rounded).

### 🔴 Hard
5. Explain what can go wrong if we remove the $\sqrt{d_k}$ scaling in a high-dimensional attention head. Include both a numeric intuition and a training intuition.

---

## Lesson 3 — Multi-Head Attention

### 🟢 Easy
1. If $d_{model}=64$ and there are 8 heads, what is $d_k=d_v$ per head (assuming equal split)?
2. What does the output projection $W_O$ do after concatenating heads?

### 🟡 Medium
3. Compute the number of parameters in Q,K,V and output projections for an MHA layer with $d_{model}=64$ (ignore biases). Then include biases.
4. Give two different token-relationship patterns that two different heads might learn in a sentence.

### 🔴 Hard
5. Compare one head with $d_{model}=64$ vs 8 heads with $d_k=8$ each. Why can multi-head be more expressive? What tradeoff does it introduce?

---

## Lesson 4 — Positional Encodings & RoPE

### 🟢 Easy
1. Compute the sinusoidal positional encoding for $pos=0, d_{model}=4$.
2. Why is positional information needed in a Transformer?

### 🟡 Medium
3. Compute the sinusoidal encoding for $pos=1, d_{model}=4$ and compare which dimensions changed most.
4. Rotate vector $[1,0]$ by 90 degrees and by 45 degrees. Verify both results have length 1.

### 🔴 Hard
5. Explain the difference between absolute positional encodings and RoPE in terms of where position enters the computation and what "relative position" means.

---

## Lesson 5 — Building Blocks

### 🟢 Easy
1. Compute the mean and variance of vector $[2,0,4]$.
2. What is the output of a residual connection if $x=[1,-1]$ and $f(x)=[0.2,0.5]$?

### 🟡 Medium
3. For $d_{model}=64$ and $d_{ff}=256$, compute FFN parameter count including biases.
4. Explain the difference between pre-norm and post-norm Transformer blocks.

### 🔴 Hard
5. Why do Transformer blocks use both attention and FFN (instead of only attention)? Give an architectural reason and an intuition.

---

## Lesson 6 — Build a Mini-GPT

### 🟢 Easy
1. For text `"hello"` and block size 4, write one input/target training pair.
2. Why must the target sequence be shifted by one token?

### 🟡 Medium
3. In `05_mini_gpt.py`, change `block_size` from 32 to 16 (conceptually or in code). What changes in memory/compute and what behavior might change?
4. Explain why the tiny model may memorize the corpus and still be useful for learning.

### 🔴 Hard
5. Modify the mini-GPT to use 1 layer and then 2 layers (or 2 vs 3 if still fast) and compare validation loss / generated text. Report what changed and why that is not a rigorous benchmark.

---

## Lesson 7 — Pretraining & Scaling

### 🟢 Easy
1. Using $C \approx 6ND$, how many tokens $D$ can you train with $C=6\times10^{20}$ and $N=10^9$?
2. What is "self-supervised learning" in the context of LLM pretraining?

### 🟡 Medium
3. Compare two choices under the same compute budget $6\times10^{20}$ FLOPs: $N=500M$ vs $N=5B$. Which gets more tokens, and what tradeoff might that create?
4. Why does dataset quality matter even when the token count is huge?

### 🔴 Hard
5. Write a short feasibility argument (with numbers) for why full pretraining of a 7B LLM on 1T tokens is not realistic on a MacBook Air.

---

## Lesson 8 — Inference & Sampling

### 🟢 Easy
1. For logits `[2, 1, 0]`, which token does greedy decoding pick?
2. What does a stop condition do during generation?

### 🟡 Medium
3. Compute softmax probabilities for logits `[2.0, 1.0, 0.5, -1.0]` at temperature 1.0 (round to 4 decimals).
4. Apply top-k with $k=2$ to the probabilities from Q3 and renormalize.

### 🔴 Hard
5. Design decoding settings for (a) factual Q&A assistant and (b) creative story generator. Justify temperature/top-p choices and mention one risk for each.

---

## Lesson 9 — Quantization & Model Families

### 🟢 Easy
1. Estimate weight memory for a 3B model at 16-bit and 4-bit (weights only).
2. What is the difference between a base model and an instruct model?

### 🟡 Medium
3. On a 24 GB Mac, which is the safer starting point: 7B 4-bit instruct or 13B FP16 base? Explain using memory and usability.
4. Why can a 4-bit quantized model be "good enough" even though it is lower precision?

### 🔴 Hard
5. Create a small selection matrix for three use cases (chat assistant, coding helper, fine-tuning base). For each, pick a family/size/variant/quantization and justify tradeoffs. Label your answer as guidance, not benchmark claims.

---

## Lesson 10 — Limitations, Hallucination & Evaluation

### 🟢 Easy
1. Define hallucination in one sentence.
2. Give one reason an LLM may produce outdated information.

### 🟡 Medium
3. Rewrite this risky prompt into a safer one: "Give me the latest medical advice for chest pain."
4. Compute accuracy and confident-wrong rate for 20 answers: 12 correct, 3 wrong confident, 5 correctly abstained.

### 🔴 Hard
5. Design a mini evaluation plan (10-20 test cases) for a local RAG assistant. Include at least one metric for correctness, one for abstention/safety, and one manual review step.

---

## Lesson 11 — Generative AI Core Concepts

### 🟢 Easy
1. Explain the difference between a token, a token ID, an embedding, a logit, and a model parameter.
2. A request contains 600 system tokens, 1,200 conversation tokens, 2,000 retrieved tokens, and a 300-token output allowance. What context budget does it require?
3. In one sentence each, describe what temperature, top-k, and top-p change.

### 🟡 Medium
4. A next-token distribution is `[0.665, 0.245, 0.090]` for tokens A, B, and C. Apply `top_k=2`, then renormalize the probabilities.
5. Apply `top_p=0.8` to the same distribution. Which tokens remain, and why is top-p not the same as top-k?
6. For logits `[2, 1, 0]`, explain qualitatively what happens to the distribution at temperatures 0.5 and 2.0. Does either setting make the answer more factual?
7. Select prompting, RAG, fine-tuning, or a deterministic tool for each task and justify: (a) follow a JSON format, (b) answer from changing internal policy docs, (c) consistently use a specialized response style, (d) add two numbers exactly.

### 🔴 Hard
8. Design a controlled decoding experiment. State what you will hold constant, which settings you will compare, at least three evaluation dimensions, and one limitation of your conclusions.
9. A RAG assistant receives 20,000 tokens of history and documents but produces unsupported claims. Give three distinct failure causes and a test or mitigation for each.
10. Estimate weights-only memory for a 7B model at 4-bit. Then list at least three sources of additional runtime memory and explain why your estimate is not a full deployment budget.
