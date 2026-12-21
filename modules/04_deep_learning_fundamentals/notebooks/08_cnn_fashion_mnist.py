"""Small CNN on Fashion-MNIST, with a synthetic fallback if download fails."""

import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
from torchvision import datasets, transforms

device = "mps" if torch.backends.mps.is_available() else "cpu"
print("device:", device)

try:
    transform = transforms.ToTensor()
    train_ds = datasets.FashionMNIST("data", train=True, download=True, transform=transform)
    test_ds = datasets.FashionMNIST("data", train=False, download=True, transform=transform)
    # Keep the demo quick on a laptop
    train_ds = torch.utils.data.Subset(train_ds, range(6000))
    test_ds = torch.utils.data.Subset(test_ds, range(1000))
except Exception as exc:
    print("Fashion-MNIST unavailable; using synthetic images:", type(exc).__name__)
    g = torch.Generator().manual_seed(0)
    Xtr = torch.randn(6000, 1, 28, 28, generator=g)
    ytr = torch.randint(0, 10, (6000,), generator=g)
    Xte = torch.randn(1000, 1, 28, 28, generator=g)
    yte = torch.randint(0, 10, (1000,), generator=g)
    train_ds = TensorDataset(Xtr, ytr)
    test_ds = TensorDataset(Xte, yte)

train_loader = DataLoader(train_ds, batch_size=64, shuffle=True)
test_loader = DataLoader(test_ds, batch_size=256)


class SmallCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(1, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Flatten(),
            nn.Linear(32 * 7 * 7, 10),
        )

    def forward(self, x):
        return self.net(x)


model = SmallCNN().to(device)
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

for epoch in range(3):
    model.train()
    total = 0.0
    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)
        loss = loss_fn(model(images), labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total += loss.item() * len(images)
    print(f"epoch {epoch + 1} train loss={total / len(train_ds):.4f}")

model.eval()
correct = 0
with torch.no_grad():
    for images, labels in test_loader:
        images, labels = images.to(device), labels.to(device)
        pred = model(images).argmax(dim=1)
        correct += (pred == labels).sum().item()
print("test accuracy:", round(correct / len(test_ds), 4))
