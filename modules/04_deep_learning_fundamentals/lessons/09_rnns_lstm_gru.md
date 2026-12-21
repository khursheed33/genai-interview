# Lesson 09 — RNNs, LSTM & GRU

## Why it matters

Many inputs are sequences: text, time series, events, and sensor readings. Recurrent Neural Networks (RNNs) process one step at a time while carrying hidden state, and LSTM/GRU units improve memory over longer sequences.

## Prerequisites

- [Lesson 07 — PyTorch Fundamentals](07_pytorch_fundamentals.md)
- [Module 2: Chain Rule](../../02_math_foundations/lessons/04_chain_rule_and_backprop_intuition.md)
- [Module 5 attention bridge is not required; attention appears later](../../05_nlp_foundations/lessons/06_attention_mechanism.md)

## Key terms

- **Sequence**: Ordered list of items, such as tokens or time steps.
- **RNN (Recurrent Neural Network)**: Network that applies the same transition at each time step using a hidden state.
- **Hidden state**: Vector carrying information from previous steps.
- **Recurrence**: Reusing the same weights across time steps.
- **Backpropagation through time (BPTT)**: Backpropagation applied across an unrolled sequence.
- **Vanishing gradient**: Gradient becomes too small to learn long-range dependencies.
- **Long-range dependency**: Relationship between distant positions in a sequence.
- **LSTM (Long Short-Term Memory)**: RNN variant with gates and a cell state designed to preserve information.
- **GRU (Gated Recurrent Unit)**: Simpler gated RNN variant with fewer parameters than LSTM.
- **Gate**: Learned sigmoid-controlled value that decides how much information flows.
- **Cell state**: LSTM's separate memory path.
- **Teacher forcing**: Training technique that feeds the true previous token instead of the model's prediction.
- **BPTT truncation**: Limiting how many time steps gradients flow during training.

## Intuition

An RNN reads a sequence like a person reading a sentence: each word updates a short mental note. A plain RNN has a leaky memory, so early details fade. LSTMs and GRUs add gates that decide what to keep, forget, and reveal.

```text
x1 -> h1 -> x2 -> h2 -> ... -> output
      ^      ^
    same weights reused each step
```

## Formal explanation

### Plain RNN

For input $x_t$ and previous hidden state $h_{t-1}$:

$$
h_t = \\tanh(W_{xh}x_t + W_{hh}h_{t-1} + b_h)
$$

$$
\\hat y_t = W_{hy}h_t + b_y
$$

The same $W_{xh}, W_{hh}, W_{hy}$ are used for every $t$.

### LSTM idea

An LSTM maintains hidden state $h_t$ and cell state $c_t$ with gates:

- forget gate: what to remove from $c_{t-1}$
- input gate: what new information to add
- output gate: what to expose as $h_t$

### GRU idea

A GRU uses reset and update gates, combining memory and hidden state into fewer components.

### BPTT

Unroll the network over $T$ steps, then apply normal backpropagation across the unrolled graph. Long $T$ can cause unstable gradients, so sequences are often truncated.

## Worked example

Sequence `[4, 5, 6]`, initial hidden state `h0 = 0`, simple RNN with scalar weights `W_xh=0.1`, `W_hh=0.5`, bias 0.

- $h_1 = \\tanh(0.1*4 + 0.5*0) = \\tanh(0.4) \\approx 0.380$
- $h_2 = \\tanh(0.1*5 + 0.5*0.380) = \\tanh(0.690) \\approx 0.598$
- $h_3 = \\tanh(0.1*6 + 0.5*0.598) = \\tanh(0.899) \\approx 0.716$

The state carries a compressed summary of earlier values.

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/09_rnn_sequence.py`

```python
import torch
import torch.nn as nn

torch.manual_seed(0)

# Toy sequence task: predict next value in y = sin(x)
seq = torch.linspace(0, 4 * 3.14159, 200)
X = seq[:-1].unsqueeze(1)
y = torch.sin(seq[1:]).unsqueeze(1)

class TinyRNN(nn.Module):
    def __init__(self, input_size=1, hidden_size=16, output_size=1):
        super().__init__()
        self.rnn = nn.RNN(input_size, hidden_size, batch_first=True)
        self.fc = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        # x shape: (batch, sequence, features)
        out, _ = self.rnn(x)
        return self.fc(out)

# Reshape to (batch=1, sequence=199, features=1)
Xb, yb = X.unsqueeze(0), y.unsqueeze(0)
model = TinyRNN()
loss_fn = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for step in range(300):
    pred = model(Xb)
    loss = loss_fn(pred, yb)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 100 == 0:
        print(f"step={step} loss={loss.item():.6f}")

# LSTM and GRU have the same forward signature here
lstm = nn.LSTM(1, 16, batch_first=True)
gru = nn.GRU(1, 16, batch_first=True)
out_l, _ = lstm(Xb)
out_g, _ = gru(Xb)
print("RNN/LSTM/GRU output shapes:", pred.shape, out_l.shape, out_g.shape)
```

## Common mistakes and pitfalls

- **Confusing sequence length with batch size**: batch and time dimensions are separate.
- **Expecting plain RNNs to remember very long sequences**: use LSTM/GRU or attention-based models.
- **Not truncating BPTT**: long sequences can be slow and unstable.
- **Teacher forcing mismatch**: training with true inputs but inference with predictions can hurt.
- **Ignoring padding/masking**: variable-length sequences need packed sequences or masks.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 9.

- 🟢 Run the sine example and report final loss.
- 🟡 Replace `nn.RNN` with `nn.LSTM` and compare loss.
- 🔴 Explain why LSTM gates help with vanishing gradients.

## Recap

- RNNs reuse weights over time and carry hidden state.
- BPTT trains across unrolled sequences.
- LSTM and GRU add gates to improve memory.
- Transformers later replace recurrence with attention, but RNNs remain useful for small sequence tasks.

### Self-check questions

1. What is hidden state?
2. What problem do LSTM gates address?
3. What is teacher forcing?

## Further reading

- PyTorch RNN docs: https://pytorch.org/docs/stable/generated/torch.nn.RNN.html
- PyTorch LSTM docs: https://pytorch.org/docs/stable/generated/torch.nn.LSTM.html
- Hochreiter & Schmidhuber, LSTM (1997): https://doi.org/10.1162/neco.1997.9.8.1735
