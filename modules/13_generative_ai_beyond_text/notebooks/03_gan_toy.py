"""Module 13 Notebook 03: Tiny 1D GAN-style training (offline).

Run:
    python modules/13_generative_ai_beyond_text/notebooks/03_gan_toy.py
"""

from __future__ import annotations

import math
import random


def sigmoid(z: float) -> float:
    return 1.0 / (1.0 + math.exp(-z))


def bce_loss(d_real: float, d_fake: float) -> float:
    eps = 1e-12
    return -(math.log(d_real + eps) + math.log(1 - d_fake + eps))


def main() -> None:
    random.seed(0)
    real_value = 2.0
    fake_value = 0.2  # generator output parameter (mean)
    d_w, d_b = 0.0, 0.0

    print("=== Tiny GAN dynamics ===")
    for step in range(1, 41):
        # One discriminator update on real/fake scalar samples.
        real_noise = random.uniform(-0.05, 0.05)
        fake_noise = random.uniform(-0.05, 0.05)
        x_real = real_value + real_noise
        x_fake = fake_value + fake_noise

        p_real = sigmoid(d_w * x_real + d_b)
        p_fake = sigmoid(d_w * x_fake + d_b)
        # Gradient of BCE wrt logits: real target 1, fake target 0.
        grad_real = p_real - 1.0
        grad_fake = p_fake - 0.0
        d_w -= 0.5 * (grad_real * x_real + grad_fake * x_fake)
        d_b -= 0.5 * (grad_real + grad_fake)

        # Simple generator update: move fake toward real if discriminator rejects it.
        p_current = sigmoid(d_w * fake_value + d_b)
        if p_current < 0.5:
            fake_value += 0.02 * (real_value - fake_value)

    p_real = sigmoid(d_w * real_value + d_b)
    p_fake = sigmoid(d_w * fake_value + d_b)
    print(f"steps=40 fake_mean={fake_value:.3f} D(real)={p_real:.3f} D(fake)={p_fake:.3f}")
    print(f"discriminator BCE check: {bce_loss(p_real, p_fake):.4f}")

    assert fake_value > 1.0
    assert p_fake > 0.1
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
