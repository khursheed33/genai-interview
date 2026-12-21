"""RNN, LSTM, and GRU on a tiny sine-prediction task."""

import torch
import torch.nn as nn

torch.manual_seed(0)

seq = torch.linspace(0, 4 * 3.14159, 200)
X = seq[:-1].unsqueeze(1)
y = torch.sin(seq[1:]).unsqueeze(1)


class TinyRNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.rnn = nn.RNN(1, 16, batch_first=True)
        self.fc = nn.Linear(16, 1)

    def forward(self, x):
        out, _ = self.rnn(x)
        return self.fc(out)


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

lstm = nn.LSTM(1, 16, batch_first=True)
gru = nn.GRU(1, 16, batch_first=True)
out_l, _ = lstm(Xb)
out_g, _ = gru(Xb)
print("RNN/LSTM/GRU output shapes:", tuple(pred.shape), tuple(out_l.shape), tuple(out_g.shape))
