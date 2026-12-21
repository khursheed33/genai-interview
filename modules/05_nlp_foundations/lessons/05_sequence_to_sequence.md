# Lesson 05 — Sequence-to-Sequence

## Why it matters

Many NLP problems map one sequence to another: translation ("hola" -> "hello"), summarization (long text -> short text), question answering (question + context -> answer). **Sequence-to-sequence (seq2seq)** models handle variable-length inputs and outputs. This lesson introduces the encoder-decoder pattern, teacher forcing, and beam search — core ideas you will see again in Transformers (Module 6).

## Prerequisites

- [Lesson 4: Language Modeling](04_language_modeling.md)
- [Module 4: RNNs, LSTM, GRU](../../04_deep_learning_fundamentals/lessons/09_rnns_lstm_gru.md)

## Key terms

- **Sequence-to-sequence (seq2seq)**: A model setup that maps an input sequence to an output sequence, possibly of different length.
- **Encoder**: The component that reads the input sequence and produces an internal representation.
- **Decoder**: The component that generates the output sequence from the encoder's representation.
- **Encoder-decoder architecture**: A seq2seq design where an encoder processes input and a decoder produces output.
- **Context vector**: A fixed-size vector summarizing the input sequence (in the basic seq2seq design).
- **Hidden state**: The internal vector a recurrent network carries forward through time steps.
- **Teacher forcing**: A training technique where the decoder receives the true previous target token as input, instead of its own previous prediction.
- **Autoregressive generation**: Generating a sequence one token at a time, where each step conditions on previously generated tokens.
- **Greedy decoding**: Decoding by choosing the highest-probability token at each step.
- **Beam search**: A decoding strategy that keeps the top $k$ partial sequences (beams) at each step to find a higher-probability overall output.
- **Beam width**: The number $k$ of candidate sequences kept during beam search.
- **Log probability**: The logarithm of a probability; used in decoding to turn products of small probabilities into sums.

## Intuition

Imagine a human translator. First they read the whole source sentence (encode), forming an understanding. Then they write the translation word by word (decode), using that understanding and what they have written so far.

The basic seq2seq model does the same:
- the **encoder** reads input tokens one by one and compresses them into a context vector;
- the **decoder** starts from that context and generates output tokens one by one.

The bottleneck is the context vector: squeezing a whole sentence into one fixed-size vector can lose information, especially for long inputs. Lesson 6 introduces **attention**, which lets the decoder look back at all encoder states instead of relying on one vector.

## Formal explanation

### Encoder-decoder

Given input tokens $x_1,...,x_m$ and target tokens $y_1,...,y_n$:

**Encoder** (e.g., an RNN/LSTM) produces hidden states:
$$
h_t^{enc} = f_{enc}(x_t, h_{t-1}^{enc})
$$
A simple choice for the context vector is the final hidden state:
$$
c = h_m^{enc}
$$

**Decoder** generates outputs autoregressively:
$$
h_t^{dec} = f_{dec}(y_{t-1}, h_{t-1}^{dec}, c)
$$
$$
P(y_t \mid y_{<t}, x_{1:m}) = \mathrm{softmax}(W_o h_t^{dec})
$$

The model is trained to maximize the probability of the target sequence (equivalently minimize cross-entropy loss over target tokens).

### Teacher forcing

During training, the decoder needs an input $y_{t-1}$. Two options:

- **Teacher forcing**: use the true target token $y_{t-1}^*$.
- **Free running**: use the model's own previous prediction $\hat{y}_{t-1}$.

Teacher forcing makes training stable and fast because the decoder sees correct context. But it creates **exposure bias**: at inference time the model only sees its own predictions, which may differ from ground truth. A common compromise is scheduled sampling (not covered in code here).

### Decoding strategies

At inference, we want a good output sequence.

**Greedy decoding**:
$$
\hat{y}_t = \arg\max_y P(y \mid \hat{y}_{<t}, x)
$$
Fast, but a locally best token can lead to a globally poor sentence.

**Beam search** keeps $k$ candidates. For each candidate sequence $s$ with score
$$
S(s)=\sum_{t=1}^{|s|} \log P(y_t \mid y_{<t}, x)
$$
it expands by all possible next tokens, then keeps the top $k$ total sequences. This explores more options than greedy while being cheaper than exhaustive search.

## Worked example

### Toy translation example

Input: `cat eats fish` (3 tokens)  
Target: `chat mange poisson` (3 tokens)

1. Encoder reads `cat`, `eats`, `fish` and produces context vector $c$.
2. Decoder starts with `<BOS>` (beginning-of-sequence special token).
3. With teacher forcing during training:
   - step 1 input: `<BOS>`, target: `chat`
   - step 2 input: `chat` (true token), target: `mange`
   - step 3 input: `mange` (true token), target: `poisson`
   - step 4 input: `poisson` (true token), target: `<EOS>`

### Beam search numeric example

Suppose after `<BOS>` the model gives:
- $P(chat)=0.6$, $P(le)=0.3$, $P(un)=0.1$

Beam width $k=2$ keeps `chat` (log  -0.511) and `le` (log -1.204).

Next step expansions:
- `chat -> mange`: $0.6*0.7=0.42$ (log -0.868)
- `chat -> dort`:  $0.6*0.2=0.12$ (log -2.120)
- `le -> chat`:    $0.3*0.5=0.15$ (log -1.897)
- `le -> chien`:   $0.3*0.4=0.12$ (log -2.120)

Top 2 overall: `chat mange` (0.42) and `le chat` (0.15). Greedy would have followed `chat` then `mange` here too, but beam search keeps a backup path that could win later.

## Code example

Run: `python modules/05_nlp_foundations/notebooks/05_seq2seq_attention.py`

```python
# Tiny seq2seq idea (toy numbers)
import numpy as np

# Encoder "summarizes" input into a context vector (toy)
input_tokens = ["cat", "eats", "fish"]
context = np.mean([[1, 0], [1, 1], [0, 1]], axis=0)  # toy embedding average
print("context:", context)

# Beam search toy: keep top-k log-probability paths
beams = [(["<BOS>"], 0.0)]
candidates = []
for tok, p in [("chat", 0.6), ("le", 0.3), ("un", 0.1)]:
    candidates.append((["<BOS>", tok], np.log(p)))
beams = sorted(candidates, key=lambda x: x[1], reverse=True)[:2]
print("beams:", beams)
```

## Common mistakes and pitfalls

- **Confusing teacher forcing with inference**: teacher forcing uses true previous tokens; inference uses model outputs.
- **Ignoring the fixed-context bottleneck**: basic seq2seq struggles with long sentences because one vector must hold everything.
- **Assuming beam search guarantees the global best sequence**: it is a heuristic search.
- **Using probability products directly**: long sequences underflow numerically; use log probabilities.
- **No end token**: without `<EOS>`, autoregressive generation does not know when to stop.

## Practice

See [exercises/05_exercises.md](../exercises/05_exercises.md) — Lesson 5.

- 🟢 Trace teacher-forced decoder inputs for a 3-token target sequence.
- 🟡 Compute one beam-search step by hand for beam width 2.
- 🔴 Modify the notebook to compare greedy and beam search on the toy example.

## Recap

- Seq2seq models use an encoder to read input and a decoder to generate output.
- Teacher forcing speeds and stabilizes training but differs from autoregressive inference.
- Greedy decoding is simple; beam search keeps multiple candidate sequences using log probabilities.
- The fixed context vector is a bottleneck; attention (Lesson 6) addresses it.

### Self-check questions

1. What does the encoder produce in a basic seq2seq model?
2. Why is teacher forcing used during training?
3. What does beam width control?

## Further reading

- Sutskever, Vinyals, Le (2014), *Sequence to Sequence Learning with Neural Networks*: https://arxiv.org/abs/1409.3215
- Cho et al. (2014), *Learning Phrase Representations using RNN Encoder-Decoder*: https://arxiv.org/abs/1406.1078
- Jurafsky & Martin, *Speech and Language Processing* (3rd ed. draft), Seq2seq/Encoder-Decoder chapter: https://web.stanford.edu/~jurafsky/slp3/
