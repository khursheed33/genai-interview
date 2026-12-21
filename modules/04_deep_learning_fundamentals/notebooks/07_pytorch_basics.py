"""PyTorch tensors, autograd, nn.Module, training loop, and saving."""

import torch
import torch.nn as nn

device = "mps" if torch.backends.mps.is_available() else "cpu"
print("device:", device)

# Autograd
x = torch.tensor(3.0, requires_grad=True)
y = x**2
y.backward()
print("dy/dx at x=3:", x.grad.item())

# Toy linear regression
X = torch.linspace(-1, 1, 64).unsqueeze(1)
y = 2 * X + 1
model = nn.Linear(1, 1).to(device)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
X, y = X.to(device), y.to(device)

for step in range(200):
    pred = model(X)
    loss = loss_fn(pred, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 50 == 0:
        print(f"step={step} loss={loss.item():.6f}")

model.eval()
with torch.no_grad():
    test = torch.tensor([[2.0]], device=device)
    print("prediction for x=2:", round(model(test).item(), 4))

path = "pytorch_basics_model.pt"
torch.save(model.state_dict(), path)
model2 = nn.Linear(1, 1).to(device)
model2.load_state_dict(torch.load(path, map_location=device, weights_only=True))
with torch.no_grad():
    print("loaded prediction:", round(model2(test).item(), 4))
