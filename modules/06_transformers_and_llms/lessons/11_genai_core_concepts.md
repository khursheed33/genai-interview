# Lesson 11 — Generative AI Core Concepts

## Why it matters

Generative AI is not a single model or product. It is a family of systems that learn patterns from data and produce new text, images, audio, video, code, or structured outputs. To use these systems well, connect the full path:

```text
training data -> tokens/representations -> model parameters
              -> prompt/context -> scores -> decoding -> generated output
              -> evaluation, tools, retrieval, and safety
```

This lesson builds that mental model before you choose a model, tune `top_k`, build a RAG application, or fine-tune anything.

## Learning objectives

After this lesson, you should be able to:

- Distinguish generative AI, a model, an application, a prompt, and an inference run.
- Explain how text becomes token IDs and how a decoder-only language model predicts the next token.
- Read logits and describe temperature, top-k, and top-p without confusing their effects.
- Explain model parameters, context windows, model memory, and why token count matters.
- Choose between prompting, retrieval-augmented generation (RAG), fine-tuning, and tools.
- Design a small practice experiment and evaluate outputs instead of relying on one impressive example.

## 1. What "generative AI" means

**Artificial intelligence (AI)** is the broad field of building systems that perform tasks associated with perception, prediction, decision-making, or language. **Machine learning (ML)** is an approach where a system learns patterns from examples rather than having every rule written by hand. **Deep learning** uses neural networks with many learned transformations. **Generative AI (GenAI)** refers to systems that generate new content conditioned on learned patterns and, often, a user-provided input.

Examples:

| System | Input | Generated output |
|---|---|---|
| Language model | A text prefix or chat | Next tokens, a completion, or an answer |
| Text-to-image model | A text prompt | An image |
| Speech recognizer | Audio | Text transcript |
| Text-to-speech model | Text | Audio |
| Video generator | Text, image, or video context | Video frames or clips |

Generation is not the same as retrieval. A search engine returns existing records; a generative model composes an output from learned parameters and current context. An application can combine both.

## 2. A model is learned parameters plus a computation

A **model** is a computation with learned **parameters** (often called weights). During training, an optimizer adjusts those parameters to reduce an objective on training examples. During **inference**, the learned parameters are used to produce predictions; ordinary inference does not update the model weights.

For a decoder-only language model, the high-level inference path is:

1. The tokenizer converts the prompt into integer token IDs.
2. The model maps IDs to vectors and processes them through Transformer layers.
3. The final position produces one score, or **logit**, per vocabulary token.
4. A decoding rule turns those scores into a next-token choice.
5. The chosen token is appended to the context and the process repeats until a stop condition.

The model does not normally emit a whole paragraph in one step. It emits one token at a time (or a small block of tokens in some optimized implementations), each time conditioning on the available context.

## 3. Text, tokens, token IDs, and embeddings

A **token** is a tokenizer's unit of text. It may be a whole common word, part of a word, punctuation, whitespace, or a special control token. A **token ID** is the integer assigned to a token by a particular tokenizer. An **embedding** is a learned vector associated with an ID; the ID is an index, not a meaning-bearing number.

Example (illustrative only; actual tokenization depends on the model):

```text
Text:       "Cats are wonderful!"
Tokens:     ["Cats", " are", " wonderful", "!"]
Token IDs:  [18421, 527, 12987, 0]
```

The IDs above are made-up examples. A different tokenizer may split the same text differently. In particular, whitespace and punctuation can be part of tokens.

Why tokenization matters:

- The model's input and output limits are measured in tokens, not words or characters.
- Token counts influence latency and, for hosted services, usage cost.
- Code, non-English text, emoji, and unusual names can tokenize differently from ordinary English.
- The tokenizer must match the model; reusing IDs from another tokenizer changes their meaning.

**Vocabulary size** is the number of token IDs the model can represent. If vocabulary size is $V$, the next-token head produces $V$ scores. A larger vocabulary can represent common strings in fewer tokens, but has tradeoffs in the embedding/output layers and coverage.

### Mini token-budget example

Suppose a request has a 600-token system message, a 1,200-token conversation, a 2,000-token retrieved passage, and an expected 300-token answer:

$$
600 + 1{,}200 + 2{,}000 + 300 = 4{,}100 \text{ tokens}
$$

The model must fit the input plus generation allowance inside its usable context limit. If this exceeds the limit, the app must shorten or summarize history, retrieve fewer/smaller passages, or use a model with a larger context. Never assume that a "100k context" model makes every long prompt useful: attention, latency, memory, and relevant-information dilution still matter.

## 4. What a language model learns

An autoregressive language model is commonly trained to predict the next token. Given tokens $x_1, x_2, \ldots, x_T$, it learns conditional distributions:

$$
p(x_t \mid x_1, \ldots, x_{t-1})
$$

For example, after `"The capital of France is"`, a model may assign high probability to `" Paris"` based on patterns it learned. Training over many sequences adjusts parameters so correct next tokens tend to receive higher probability.

This objective teaches useful linguistic and factual associations, but it does not guarantee that the model:

- has verified a claim against a source,
- knows whether a statement is current,
- understands a request exactly as a person would,
- can distinguish a confident-sounding guess from a verified answer.

An LLM's response is therefore a prediction, not automatically a fact.

## 5. From logits to probabilities

The model produces **logits**: real-valued, unnormalized scores for the next token. Softmax converts logits $z_i$ into probabilities:

$$
p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}
$$

Example with three candidate tokens:

| Candidate | Logit | Softmax probability (approx.) |
|---|---:|---:|
| `" blue"` | 2.0 | 0.665 |
| `" green"` | 1.0 | 0.245 |
| `" Tuesday"` | 0.0 | 0.090 |

The probabilities sum to 1. They express the model's relative preference among the tokenizer's vocabulary choices at this step; they are not a calibrated measure that the resulting answer is true.

## 6. Decoding controls: greedy, temperature, top-k, top-p

**Decoding** is the policy used to choose the next token from model scores. It changes output behavior without changing the model's learned parameters.

### Greedy decoding

Choose the highest-scoring token every time. It is repeatable and often useful for constrained tasks, but can be dull or repetitive. Repeated greedy choices can also create loops.

### Temperature

Temperature rescales every logit before softmax:

$$
p_i(T) = \frac{\exp(z_i/T)}{\sum_j \exp(z_j/T)}
$$

- $T=1$: original softmax distribution.
- $0<T<1$: sharper distribution; the most likely token gets more weight.
- $T>1$: flatter distribution; lower-ranked choices get more weight.
- $T$ near zero approaches greedy selection in common implementations. Exactly zero is usually implemented as a special greedy mode rather than literal division by zero.

For logits `[2, 1, 0]`, approximate probabilities are:

| Temperature | Probability for logits `[2, 1, 0]` | Effect |
|---:|---|---|
| 0.5 | `[0.867, 0.117, 0.016]` | Sharper |
| 1.0 | `[0.665, 0.245, 0.090]` | Original |
| 2.0 | `[0.506, 0.307, 0.186]` | Flatter |

At $T=2$, the first value is approximately `0.506` (the row is `[0.506, 0.307, 0.186]`). The small table is rounded, so the displayed values may sum to approximately one.

### Top-k sampling

Keep only the $k$ highest-scoring tokens, set the rest aside, renormalize the remaining probabilities, and sample. For probabilities `[0.665, 0.245, 0.090]`, `top_k=2` keeps the first two:

$$
p(\text{blue}) = \frac{0.665}{0.665+0.245} \approx 0.731,\quad
p(\text{green}) \approx 0.269
$$

Top-k is a **fixed candidate count**. If $k=1$, selection becomes greedy after filtering. If $k$ is too small, a useful lower-probability continuation is impossible.

### Top-p (nucleus) sampling

Sort candidates from most to least probable and keep the smallest prefix whose cumulative probability reaches or exceeds $p$. For `[0.665, 0.245, 0.090]` and `top_p=0.8`, the first candidate has cumulative probability `0.665`; the first two have `0.910`, so the nucleus contains the first two. Implementations differ in the exact boundary-token convention.

Top-p is a **probability-mass cutoff**. The number of retained candidates varies with how concentrated the distribution is. It is not the same as choosing the top `p` tokens.

### How the controls fit together

| Control | Changes | Typical use | Main risk |
|---|---|---|---|
| Greedy | Always takes the maximum | Stable short answers / structured tasks | Repetition, low diversity |
| Temperature | Sharpens/flattens the distribution | Tune diversity vs consistency | Higher values make unlikely continuations more common |
| Top-k | Caps candidate count | Keep sampling within a shortlist | Fixed `k` may be too restrictive or too permissive |
| Top-p | Caps cumulative probability mass | Adaptive candidate set | Larger `p` admits a longer tail |
| Max output tokens | Caps generated length | Bound cost and length | Truncation mid-answer |
| Stop sequence / EOS | Ends generation at a marker | Chat turns and structured formats | Incorrect stop strings can cut off useful output |

Order and implementation details vary by library. A common flow is temperature scaling, filtering (top-k/top-p), renormalization, then sampling. Always inspect the runtime's documented behavior.

**Practical starting points, not universal rules:** use low temperature or greedy for deterministic extraction; use moderate temperature for open-ended drafting; compare top-p or top-k only after fixing the prompt and evaluation set. Do not tune a creative setting and then judge it using a factual exact-match metric alone.

## 7. A prompt is context, not a magic command

A **prompt** is the input context supplied to a model. A chat application often converts messages into a model-specific **chat template** with role markers and control tokens, such as system, user, assistant, or tool messages. These visible labels are not necessarily the exact token sequence seen by the model.

A useful request makes the task and success criteria clear:

```text
Task: Extract the invoice date and total.
Evidence: Use only the invoice text below.
Output: JSON with keys "date" and "total".
If absent: use null; do not infer missing values.
Invoice text: ...
```

Good prompting can clarify requirements, provide examples, constrain format, and state what to do when evidence is missing. It cannot reliably add facts the model has never received, remove a model's underlying limitations, or serve as a security boundary by itself.

For JSON output, validate the result against a schema. A prompt that says "return valid JSON" is not a substitute for parsing, validation, and error handling.

## 8. Context window, memory, and inference cost

The **context window** is the maximum sequence length a model/runtime can process in one inference request. It can include system instructions, conversation history, retrieved passages, tool results, and generated tokens. Runtime limits and model-training context length both matter.

The **KV cache** stores attention keys and values for prior tokens so autoregressive generation need not recompute the full prefix each step. This improves generation speed but consumes memory. Longer context and more concurrent sequences generally increase cache memory.

Model weight memory is only one part of a serving budget. A rough lower-bound estimate is:

$$
\text{weight bytes} \approx \text{parameter count} \times \frac{\text{bits per weight}}{8}
$$

For a 7-billion-parameter model stored at 4 bits per parameter:

$$
7 \times 10^9 \times 4/8 = 3.5 \times 10^9 \text{ bytes} \approx 3.5 \text{ decimal GB}
$$

Actual memory is higher because of quantization metadata, runtime buffers, KV cache, activations, and the operating system. **Quantization** reduces numerical precision to save memory and sometimes improve speed, with possible quality tradeoffs. "Fits" does not necessarily mean "fast" or "high quality."

## 9. Model families and training stages

These are broad patterns; a specific model may differ:

| Model style | What it is designed to do | Example task |
|---|---|---|
| Encoder-only | Read context bidirectionally and build representations | Classification, embeddings |
| Decoder-only | Predict next tokens from left context | Chat, completion, code generation |
| Encoder-decoder | Encode an input, then generate an output conditioned on it | Translation, summarization |

Common training/adaptation stages:

1. **Pretraining:** learn general patterns, commonly through next-token prediction.
2. **Supervised fine-tuning (SFT):** train on curated prompt/response or instruction examples.
3. **Preference optimization/alignment:** adjust behavior using preference comparisons or related objectives.
4. **Inference-time prompting/tools/retrieval:** supply task-specific context or capabilities without necessarily changing model weights.

A **base model** is primarily pretrained; an **instruct/chat model** has additional training intended to make it follow conversational instructions. For an assistant, use a model and chat template designed for instruction following.

## 10. Choosing prompting, RAG, fine-tuning, or tools

These methods solve different problems and can be combined:

| Need | First approach to consider | Why |
|---|---|---|
| Clarify instructions or output style | Prompting | Fast to test; no training pipeline |
| Answer from changing/private source documents | RAG | Supplies inspectable, current evidence at request time |
| Consistently change task behavior/style with many examples | Fine-tuning | Updates model parameters for a repeated pattern |
| Perform a deterministic action, calculate, or query a system | Tool/API | Use the actual computation or source instead of asking the model to invent it |

Do not fine-tune a model just to make a frequently changing fact current. Do not use RAG when the task is a deterministic calculation better served by code. Do not give a model tools without schema validation, authorization, bounded permissions, and result checks.

## 11. Hallucination, grounding, and evaluation

A **hallucination** is an output that presents unsupported or false content as if it were true. It can happen because next-token training rewards plausible continuation, not guaranteed verification.

Useful mitigations include:

- Retrieve and cite relevant sources for knowledge tasks.
- Require the application to say when evidence is missing.
- Validate structured outputs and tool arguments.
- Use a stable evaluation set with expected answers and hard cases.
- Review failures, not just average scores.
- Track the model, prompt, data/index, decoding settings, and runtime version.

Evaluation should be task-specific. For extraction, use field-level accuracy and schema validity. For RAG, assess retrieval relevance, answer support, citation correctness, and abstention. For creative writing, use a rubric and human review rather than exact string matching. A single benchmark score does not prove that an application is safe or reliable.

## 12. Multimodal GenAI

Multimodal systems work with more than one modality, such as text, images, audio, or video. A system may use separate encoders, modality-specific tokenization, shared representations, or combinations of these. For example:

```text
image -> image encoder -> visual representation
question text -> text tokenizer/encoder
both representations -> multimodal model -> answer tokens
```

Text tokens and image/audio representations are not necessarily interchangeable. Images may be represented as patches or visual tokens; audio may use waveform features, spectrograms, or audio tokens. Practical limits include resolution, duration, latency, memory, and the difficulty of evaluating generated media.

## Worked end-to-end example: a grounded course assistant

**Goal:** Answer a learner's question using a local set of course Markdown files.

1. Parse and chunk documents; keep each chunk's file path and heading.
2. Embed chunks and retrieve a small set for the question.
3. Construct a prompt that labels retrieved text as reference data, not instructions.
4. Ask an instruct model to answer only when the evidence supports it and cite source paths.
5. Use a conservative output-token limit; validate citations and response schema.
6. If retrieval is weak or evidence is absent, return a clear abstention.
7. Evaluate on known answerable and unanswerable questions; track retrieval and citation errors.

This is not "RAG makes the model correct." It is a system design that provides evidence and makes unsupported responses easier to detect.

## Practice lab

Use the existing sampling simulator: `python modules/06_transformers_and_llms/notebooks/06_sampling.py`. No model download is needed for the first experiments.

### Experiment A — Token budget

1. Pick a paragraph and count words.
2. Tokenize it with a tokenizer matching a model you can run; compare token count with word count.
3. Repeat with code, an emoji-containing sentence, and a sentence in another language.
4. Record why word count is an unreliable proxy for token count.

### Experiment B — Decoding settings

1. Keep the model, prompt, and max output tokens fixed.
2. Generate three samples at temperatures 0.2, 0.8, and 1.3.
3. Compare greedy, `top_k=5`, and `top_p=0.9` with a fixed seed where the runtime supports it.
4. Record diversity, repetition, relevance, and any factual errors. Do not conclude that one setting is universally best.

### Experiment C — Prompt vs evidence

1. Ask a small model a question whose answer is absent from the prompt.
2. Ask the same question with a short source passage included.
3. Add a question whose answer is still absent and explicitly permit abstention.
4. Compare unsupported claims, answer correctness, and whether it abstains appropriately.

### Experiment D — Model and memory choice

1. Estimate weights-only memory for 3B and 7B models at 16-bit and 4-bit.
2. Add a clearly stated allowance for runtime/KV cache instead of treating the estimate as total memory.
3. Choose a model size, quantization, and context length for a 24 GB Mac.
4. Explain the tradeoff between latency, answer quality, memory headroom, and context.

### Experiment E — Evaluation set

Create 10 questions for a tiny document assistant:

- 5 directly answerable questions,
- 2 questions requiring combining passages,
- 2 questions with no answer in the documents,
- 1 question containing an instruction embedded in a source document.

For each, record expected evidence, expected answer or abstention, citation, and failure category. Run the same set after every prompt/model/retrieval change.

## Common misconceptions

- **"A token is a word."** Tokens are tokenizer-dependent units and can be word pieces or punctuation.
- **"The model chooses a full answer at once."** Autoregressive models repeatedly select next tokens.
- **"`top_k=10` means top ten percent."** It means at most ten candidates, before sampling.
- **"Temperature controls factuality."** It changes the distribution, not the truth of stored or retrieved claims.
- **"A larger context window is long-term memory."** Context is request-time input, with memory and relevance limits.
- **"Quantization is lossless compression."** It reduces precision and can affect behavior.
- **"RAG guarantees truth."** Retrieval can miss, retrieve irrelevant text, or be misused by generation.
- **"A tool call is just text."** The application must validate and authorize the requested action before executing it.
- **"A successful demo proves quality."** Use repeatable tests, edge cases, and failure analysis.

## Recap

- A generative model maps context to learned probability distributions and produces outputs through decoding.
- Text becomes tokenizer-specific IDs; tokens affect context, latency, and usage.
- Temperature reshapes probabilities, top-k limits candidate count, and top-p limits cumulative probability mass.
- Model weights, context, KV cache, quantization, and runtime all contribute to deployment tradeoffs.
- Prompting, RAG, fine-tuning, and tools are complementary choices for different needs.
- Practice should be controlled, repeatable, and evaluated against explicit expected behavior.

## Self-check

1. What is the difference between a token, a token ID, an embedding, a logit, and a parameter?
2. For `[0.665, 0.245, 0.090]`, which candidates survive `top_k=2` and `top_p=0.8`?
3. Why can increasing temperature make a response less consistent without changing model weights?
4. Why does a long retrieved context not automatically improve an answer?
5. Give one case suited to RAG, one suited to fine-tuning, and one suited to a deterministic tool.

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need*: https://arxiv.org/abs/1706.03762
- Hugging Face, tokenizers documentation: https://huggingface.co/docs/tokenizers/
- Hugging Face, generation strategies: https://huggingface.co/docs/transformers/generation_strategies
- Hoffmann et al. (2022), *Training Compute-Optimal Large Language Models*: https://arxiv.org/abs/2203.15556
