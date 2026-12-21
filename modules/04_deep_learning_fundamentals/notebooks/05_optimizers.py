"""Compare SGD, momentum, RMSProp, Adam on a tiny quadratic."""

import numpy as np


def run(optimizer, steps=100, lr=0.1):
    x = 5.0
    v = 0.0
    m = 0.0
    s = 0.0
    beta = 0.9
    beta1, beta2 = 0.9, 0.999
    eps = 1e-8
    losses = []
    for t in range(1, steps + 1):
        g = 2 * (x - 2)
        if optimizer == "sgd":
            x -= lr * g
        elif optimizer == "momentum":
            v = beta * v + g
            x -= lr * v
        elif optimizer == "rmsprop":
            s = beta * s + (1 - beta) * g**2
            x -= lr * g / (np.sqrt(s) + eps)
        elif optimizer == "adam":
            m = beta1 * m + (1 - beta1) * g
            s = beta2 * s + (1 - beta2) * g**2
            mhat = m / (1 - beta1**t)
            shat = s / (1 - beta2**t)
            x -= lr * mhat / (np.sqrt(shat) + eps)
        losses.append((x - 2) ** 2)
    return losses


for opt in ["sgd", "momentum", "rmsprop", "adam"]:
    losses = run(opt)
    print(opt, "loss@10:", round(losses[9], 8), "final loss:", round(losses[-1], 8))
