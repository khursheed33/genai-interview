# Lesson 08 — CNNs

## Why it matters

Convolutional Neural Networks (CNNs) are the foundation of modern computer vision. They learn local visual patterns efficiently and are a good first image model to train locally on Apple Silicon.

## Prerequisites

- [Lesson 07 — PyTorch Fundamentals](07_pytorch_fundamentals.md)
- [Module 2: Matrices](../../02_math_foundations/lessons/01_linear_algebra_vectors_matrices.md)

## Key terms

- **Convolution**: Sliding a small weight matrix (filter/kernel) over an image to compute local feature responses.
- **Kernel / filter**: A small learned grid of weights detecting patterns like edges or textures.
- **Stride**: Step size when sliding a kernel.
- **Padding**: Adding border pixels so output size can be preserved or controlled.
- **Feature map / activation map**: Output grid produced by a convolution.
- **Channel**: A feature dimension; RGB images have 3 input channels, later layers have learned channels.
- **Pooling**: Downsampling operation, commonly max pooling, that reduces spatial size.
- **Receptive field**: Region of the original input that influences one output unit.
- **CNN (Convolutional Neural Network)**: A network using convolution layers as its main operation.
- **Flatten**: Reshaping a multidimensional feature map into a vector for a fully connected layer.
- **Data augmentation**: Random but label-preserving transformations used to improve generalization.
- **Fashion-MNIST**: A small dataset of grayscale clothing images used for quick local experiments.

## Intuition

A fully connected layer treats every pixel as an independent input, ignoring spatial structure. A CNN reuses the same small detector across the image: an edge detector is useful everywhere, not just in one corner.

```text
image -> conv (edges) -> conv (shapes) -> pool -> conv (parts) -> classifier
```

Early layers learn simple patterns; deeper layers combine them into more complex ones.

## Formal explanation

### 2D convolution

For input $X$, kernel $K$, output position $(i,j)$:

$$
Y_{i,j} = \\sum_{u,v} X_{i+u,j+v} K_{u,v} + b
$$

The same kernel is reused across positions, which greatly reduces parameters.

### Output shape

For input size $n$, kernel size $k$, padding $p$, stride $s$:

$$
o = \\left\\lfloor \\frac{n + 2p - k}{s} \\right\\rfloor + 1
$$

### Pooling

Max pooling over a $2\\times2$ window with stride 2 halves height and width and keeps the strongest local response.

## Worked example

Input is a $5\\times5$ grayscale image, kernel is $3\\times3$, no padding, stride 1:

$$
o = \\lfloor(5-3)/1\\rfloor+1 = 3
$$

So the feature map is $3\\times3$. With padding 1, output is $5\\times5$.

A CNN for Fashion-MNIST might use:

```text
1x28x28 -> conv(1->16) -> 16x28x28 -> maxpool -> 16x14x14
        -> conv(16->32) -> 32x14x14 -> maxpool -> 32x7x7
        -> flatten -> linear -> 10 classes
```

## Code example

Run: `python modules/04_deep_learning_fundamentals/notebooks/08_cnn_fashion_mnist.py`

```python
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

device = "mps" if torch.backends.mps.is_available() else "cpu"
print("device:", device)

transform = transforms.ToTensor()
train_ds = datasets.FashionMNIST("data", train=True, download=True, transform=transform)
test_ds = datasets.FashionMNIST("data", train=False, download=True, transform=transform)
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
        logits = model(images)
        loss = loss_fn(logits, labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total += loss.item() * len(images)
    print(f"epoch {epoch+1} train loss={total/len(train_ds):.4f}")

model.eval()
correct = 0
with torch.no_grad():
    for images, labels in test_loader:
        images, labels = images.to(device), labels.to(device)
        pred = model(images).argmax(dim=1)
        correct += (pred == labels).sum().item()
print("test accuracy:", correct / len(test_ds))
```

The first run downloads Fashion-MNIST. Later runs use the cached files.

## Common mistakes and pitfalls

- **Wrong flatten size**: compute channels × height × width after pooling.
- **Using CrossEntropyLoss with softmax**: `CrossEntropyLoss` expects raw logits and applies log-softmax internally.
- **No train/eval mode switch**: affects dropout and batch normalization.
- **Downloading huge datasets**: keep the first local CNN small.
- **Assuming accuracy is everything**: inspect misclassified images for error analysis.

## Practice

See [exercises/04_exercises.md](../exercises/04_exercises.md) — Lesson 8.

- 🟢 Compute output size for a $32\\times32$ input with `kernel_size=3`, `padding=1`, stride 1.
- 🟡 Add one more convolution block to the sample CNN and report test accuracy.
- 🔴 Train for 5 epochs, plot training loss and test accuracy, and inspect 5 wrong predictions.

## Recap

- CNNs reuse small learned kernels across space.
- Convolution, padding, stride, and pooling control feature-map size.
- A small CNN can train locally on Fashion-MNIST with MPS or CPU.
- `CrossEntropyLoss` takes logits, not probabilities.

### Self-check questions

1. Why do CNNs need fewer parameters than fully connected image models?
2. What does max pooling do?
3. Why does `CrossEntropyLoss` expect logits?

## Further reading

- PyTorch Conv2d docs: https://pytorch.org/docs/stable/generated/torch.nn.Conv2d.html
- LeCun et al., MNIST/Fashion-MNIST background: http://yann.lecun.com/exdb/mnist/
- CS231n convolutional networks notes: https://cs231n.github.io/convolutional-networks/
