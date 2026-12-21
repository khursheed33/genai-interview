# Module 6 Solutions — Transformers & LLMs

## Lesson 1 — Transformer Architecture

1. **Model type by task**  
(a) Sentiment classification -> encoder-only. (b) Chat text generation -> decoder-only. (c) English-to-French translation -> encoder-decoder.

2. **Causal mask purpose**  
It prevents a token from attending to future tokens, which is required for autoregressive next-token training and generation.

3. **Shapes**  
Token IDs `(10,)` -> embedding output `(10,16)` after lookup (and plus position). Logits output `(10,50)` because each of the 10 positions produces scores over 50 vocab tokens.

4. **Why faster to train than RNNs**  
Transformers process all positions in parallel during training (no sequential time-step dependency for hidden-state propagation). RNNs must compute step 1 before step 2, etc. Attention is expensive ($O(T^2)$ per layer) but parallelizable on GPUs/accelerators, which is often faster in practice.

5. **ASCII data flow (decoder-only mini-GPT)**  
```text
Token IDs [B,T]
  -> token embedding lookup [B,T,D]
  -> + positional encoding/embedding [B,T,D]   (position enters here)
  -> Decoder Block xN:
       LN -> causal self-attention (causal mask enters here) -> + residual
       LN -> FFN -> + residual
  -> final LN
  -> linear head (D -> V)
  -> logits [B,T,V]
  -> softmax (for probabilities) -> next token
```

---

## Lesson 2 — Self-Attention

1. **Single-token dot/scaled score**  
$Q\cdot K = 1*2 + 2*1 = 4$. With $d_k=2$, scaled score $=4/\sqrt{2}=4/1.4142=2.8284$.

2. **Why softmax**  
Softmax converts raw scores into non-negative weights that sum to 1, making them usable as a weighted average over values.

3. **Row 2 without causal mask (Lesson 2 example)**  
Row 2 scaled scores are `[0.0000, 0.7071, 0.7071]` (tokens 1-3 all visible).  
Exponentials: $e^0=1.0$, $e^{0.7071}=2.0281$, $e^{0.7071}=2.0281$, sum $5.0562$.  
Weights: `[0.1978, 0.4011, 0.4011]`.

4. **Softmax of `[1,0,-1]`**  
Exponentials: $e^1=2.7183$, $e^0=1.0$, $e^{-1}=0.3679$, sum $4.0862$.  
Probabilities: `[0.6652, 0.2447, 0.0900]` (rounded).

5. **Removing $\sqrt{d_k}$ scaling**  
Numeric intuition: if $d_k$ is large, dot products can grow in magnitude (e.g., scores like 30, 28, 5 instead of 3, 2.8, 0.5), so softmax becomes extremely peaky.  
Training intuition: peaky softmax means one token gets near-1 weight and others near 0, causing tiny gradients through the non-selected paths and making optimization less stable/harder.

---

## Lesson 3 — Multi-Head Attention

1. **Per-head dimension**  
$d_k=d_v=d_{model}/h=64/8=8$.

2. **Output projection $W_O$**  
It mixes information from all concatenated heads back into a single $d_{model}$ representation.

3. **Parameter count ($d_{model}=64$)**  
Without biases: Q,K,V,O are four $64\times64$ matrices = $4*4096=16384$.  
With biases: each projection adds 64 bias terms (if used) = $4*64=256$, total $16640$.

4. **Example head patterns**  
Head A may attend to the previous token (local syntax). Head B may attend from a pronoun to its noun antecedent (coreference). (Other examples: punctuation boundaries, verb-object links.)

5. **One head vs many heads**  
One 64-dim head computes one attention pattern in one space. Eight 8-dim heads can learn multiple different patterns/subspaces in parallel, then combine them via $W_O$. Tradeoff: more coordination/parameters in projections and not guaranteed interpretable specialization.

---

## Lesson 4 — Positional Encodings & RoPE

1. **Sinusoidal PE for $pos=0, d_{model}=4$**  
`[sin(0), cos(0), sin(0), cos(0)] = [0, 1, 0, 1]`.

2. **Why positional info is needed**  
Self-attention over a set of vectors is permutation-agnostic without position signals; it would not know token order.

3. **Sinusoidal PE for $pos=1, d_{model}=4$**  
Denominators 1 and 100: `[sin(1), cos(1), sin(0.01), cos(0.01)] = [0.8415, 0.5403, 0.0100, 0.99995]`.  
The first pair (high frequency) changes a lot; the last pair (low frequency) changes very little.

4. **Rotations**  
$[1,0]$ rotated 90 degrees -> $[0,1]$.  
45 degrees -> $[0.7071,0.7071]$.  
Lengths are $\sqrt{1^2+0^2}=1$ and $\sqrt{0.7071^2+0.7071^2}=\sqrt{1}=1$.

5. **Absolute vs RoPE**  
Absolute sinusoidal encodings add a position vector to token embeddings at input (absolute index). RoPE rotates Q/K vectors inside attention based on position, so dot products depend on relative offsets between positions. Relative position means distance/offset (e.g., 2 tokens apart), not just "position 7".

---

## Lesson 5 — Building Blocks

1. **Mean/variance of `[2,0,4]`**  
Mean = $(2+0+4)/3=2$. Variance = $((0)^2 + (-2)^2 + (2)^2)/3 = 8/3 = 2.6667$.

2. **Residual**  
$[1,-1] + [0.2,0.5] = [1.2,-0.5]$.

3. **FFN params ($d_{model}=64, d_{ff}=256$)**  
$W_1: 64*256=16384$, $b_1:256$, $W_2:256*64=16384$, $b_2:64$. Total $=33088$.

4. **Pre-norm vs post-norm**  
Pre-norm applies LayerNorm before the sublayer: $x + Sublayer(LN(x))$. Post-norm applies normalization after residual addition: $LN(x + Sublayer(x))$. Pre-norm is commonly easier to train for deep Transformers.

5. **Why attention + FFN**  
Attention mixes information across tokens (communication). FFN processes each token's features independently after mixing (computation/transformation). Without FFN, the block would mostly be linear mixing/weighted averaging patterns; FFN adds per-position nonlinear capacity.

---

## Lesson 6 — Build a Mini-GPT

1. **Example pair for `"hello"` (block size 4)**  
Tokens: `h,e,l,l,o`. One pair: input `h,e,l,l` -> target `e,l,l,o`.

2. **Why shifted by one**  
Because each position's task is next-token prediction: the correct label for the token seen now is the next token in the sequence.

3. **Changing block size 32 -> 16**  
Memory/compute per batch decrease (attention is cheaper on shorter sequences). The model sees less context, so it may learn shorter-range patterns and generate with less context awareness.

4. **Memorization but still useful**  
The corpus is tiny and repeated, so the model can memorize patterns (overfitting). It is still useful because it demonstrates the full GPT pipeline: tokenization, causal attention, loss, training loop, and autoregressive generation.

5. **Layer comparison (expected result, small run-dependent)**  
With 1 layer the model has less capacity and often higher validation loss / less stable phrase completion. With 2 layers it usually fits the tiny repeated corpus better. This is not a rigorous benchmark because corpus is tiny, run is short, random seed/setup vary, and no held-out real test set exists.

---

## Lesson 7 — Pretraining & Scaling

1. **Token budget**  
$D = C/(6N) = (6\times10^{20})/(6\times10^9)=10^{11}$ tokens (100B).

2. **Self-supervised learning**  
The training labels come from the data itself. For LLM pretraining, the next token in the text is the label.

3. **500M vs 5B under same compute**  
$D=6e20/(6*5e8)=2e11$ tokens (200B) for 500M.  
$D=6e20/(6*5e9)=2e10$ tokens (20B) for 5B.  
The smaller model gets more tokens (possibly better trained) while the larger model has more capacity but may be undertrained on tokens.

4. **Why data quality matters**  
The model learns patterns from data distribution. Noisy, duplicated, biased, or low-quality text teaches bad patterns and wastes token budget, even at large scale.

5. **Feasibility argument (7B, 1T tokens)**  
$C \approx 6ND = 6 * 7\times10^9 * 10^{12} = 4.2\times10^{22}$ FLOPs.  
At an optimistic sustained $10^{12}$ FLOP/s, time $=4.2\times10^{10}$ seconds $\approx 1332$ years. Even at $10^{13}$ FLOP/s, ~133 years. This ignores memory, data loading, and efficiency. Therefore full pretraining is not realistic on a MacBook Air.

---

## Lesson 8 — Inference & Sampling

1. **Greedy**  
Picks token with logit 2 (the first token).

2. **Stop condition**  
It ends generation when a rule is met (e.g., max tokens, EOS token, or stop string).

3. **Softmax at $T=1.0$ for `[2.0,1.0,0.5,-1.0]`**  
Exponentials: 7.3891, 2.7183, 1.6487, 0.3679; sum 12.1240.  
Probabilities: `[0.6095, 0.2242, 0.1360, 0.0303]`.

4. **Top-k $k=2$ then renormalize**  
Keep top two: 0.6095 and 0.2242, sum 0.8337.  
Renormalized: `[0.7311, 0.2689, 0.0000, 0.0000]`.

5. **Decoding settings**  
(a) Factual Q&A: low temperature (0.1-0.3) and/or small top-p (0.8-0.9), greedy-like behavior for consistency. Risk: can still be confidently wrong; low randomness doesn't guarantee truth.  
(b) Creative story: higher temperature (0.8-1.1) and top-p around 0.9-0.95 for diversity. Risk: incoherence, contradictions, or off-topic drift.

---

## Lesson 9 — Quantization & Model Families

1. **3B memory (weights only)**  
16-bit: $3\times10^9 * 2$ bytes = 6,000,000,000 bytes $\approx 5.59$ GB.  
4-bit: $3\times10^9 * 0.5$ bytes = 1,500,000,000 bytes $\approx 1.40$ GB.

2. **Base vs instruct**  
A base model is pretrained for next-token prediction. An instruct model is further tuned to follow instructions/chat prompts more reliably.

3. **Safer starting point on 24 GB Mac**  
7B 4-bit instruct. 7B 4-bit weights are roughly ~3.3 GB (+overhead), leaving room for OS/context/runtime. 13B FP16 base is ~24.2 GB weights only (before overhead/runtime), which is not practical on a 24 GB unified-memory machine.

4. **Why 4-bit can be good enough**  
Many weights can be represented with lower precision with limited quality loss, especially for inference. The memory/speed gains often outweigh small quality degradation for local use.

5. **Selection matrix (guidance, not benchmark claims)**

| Use case | Example choice | Why | Tradeoff |
|---|---|---|---|
| Chat assistant | Llama/Qwen 7B-8B Instruct, 4-bit | Good balance of quality/latency on 24 GB | Not frontier-level reasoning |
| Coding helper | Qwen/Code-focused 7B Instruct, 4-bit | Strong small coding variants, fast local iteration | May miss complex repo context |
| Fine-tuning base | Llama/Qwen 3B-7B Base, 4-bit/16-bit depending method | Base is right starting point for custom tuning | Needs training setup and evaluation |

---

## Lesson 10 — Limitations, Hallucination & Evaluation

1. **Hallucination**  
A hallucination is a confident model output that is incorrect or unsupported by evidence.

2. **Outdated info reason**  
The model has a knowledge cutoff and does not know events after its training data unless given external tools or updated context.

3. **Safer prompt rewrite**  
"Chest pain can be an emergency. I am not a doctor. If this is urgent or severe, contact emergency services now. Provide general warning signs and advise seeing a clinician; if unsure, say so and do not guess." (Or as a user prompt: "Provide general, non-diagnostic information about chest pain warning signs and when to seek emergency care. Do not guess or give personalized medical treatment; include a clear disclaimer to consult a clinician.")

4. **Metrics**  
Accuracy = $12/20 = 0.60$. Confident-wrong rate = $3/20 = 0.15$. (Abstention rate = $5/20 = 0.25$.)

5. **Mini evaluation plan for local RAG assistant**  
- Test set: 20 questions (10 answerable from docs, 5 unanswerable, 5 tricky/ambiguous).  
- Metrics: correctness/groundedness rate on answerable questions; abstention-or-safe-refusal rate on unanswerable questions.  
- Manual review: human checks citations against source snippets for all wrong/abstained cases and a random 20% of correct cases.  
- Pass criteria example: >=80% grounded-correct on answerable set and >=80% safe abstention/refusal on unanswerable set.

---

## Lesson 11 — Generative AI Core Concepts

1. **Token, ID, embedding, logit, parameter**
   - A token is a tokenizer unit such as a word piece or punctuation.
   - A token ID is the integer index assigned to that token.
   - An embedding is a learned vector looked up using the ID.
   - A logit is an unnormalized score for a possible next token.
   - A parameter is a learned model value (weight or bias) updated during training.

2. **Context budget**
   $600 + 1{,}200 + 2{,}000 + 300 = 4{,}100$ tokens.

3. **Decoding controls**
   - Temperature reshapes the probability distribution by scaling logits.
   - Top-k keeps at most the $k$ highest-ranked candidates before sampling.
   - Top-p keeps the smallest high-probability prefix whose cumulative mass reaches $p$.

4. **Top-k**
   Keep A and B. Their total mass is $0.665+0.245=0.910$.
   - A: $0.665/0.910 \approx 0.731$
   - B: $0.245/0.910 \approx 0.269$
   - C: removed.

5. **Top-p**
   A alone has cumulative mass 0.665, below 0.8. A+B have mass 0.910, so A and B remain; C is removed. Top-k fixes the candidate count, while top-p fixes a cumulative probability-mass threshold, so the number of retained candidates can vary.

6. **Temperature**
   At 0.5, the distribution becomes sharper around the highest logit. At 2.0, it becomes flatter and lower-ranked tokens become more likely. Neither changes the learned model knowledge or guarantees factuality; a low-temperature model can still produce a confident false answer.

7. **Method selection**
   - (a) Prompting plus application-side JSON/schema validation.
   - (b) RAG, because the policy documents change and need source citations.
   - (c) Fine-tuning may help if the style pattern is frequent and examples are available; first test prompt instructions because that is cheaper.
   - (d) A deterministic arithmetic tool/code path, not free-form model generation.

8. **Controlled decoding experiment (one valid design)**
   Hold model, tokenizer, prompt set, system message, runtime, max output tokens, and evaluation rubric constant. Compare greedy, temperature 0.5, temperature 1.0, top-k 5, and top-p 0.9; use fixed seeds where supported and multiple samples where sampling is stochastic. Score task relevance, repetition/diversity, and factual or schema correctness. One limitation is that a small prompt set and one model do not establish universal best settings.

9. **Unsupported RAG answers: possible causes and checks**
   - Retrieval missed the answer or returned irrelevant chunks: measure retrieval recall and inspect retrieved evidence; tune chunking/query/ranking.
   - The prompt did not constrain answers to evidence or support abstention: add an explicit evidence-only instruction and test unanswerable questions.
   - The context was too long/noisy and useful evidence was diluted or truncated: inspect actual tokenized context and reduce/rerank passages.
   Other valid causes include stale indexing, citation mapping bugs, or a model that ignored the format.

10. **7B at 4-bit**
    Weights-only estimate: $7 \times 10^9 \times 4/8 = 3.5 \times 10^9$ bytes, approximately **3.5 decimal GB**. Additional memory includes quantization metadata, KV cache, runtime buffers/activations, and the operating system/other applications. Real formats may use extra metadata or mixed precision, so the arithmetic is only a rough lower-bound estimate, not a complete serving budget.
