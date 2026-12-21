"""Module 13 Notebook 04: 1D diffusion forward/reverse demo (offline).

Run:
    python modules/13_generative_ai_beyond_text/notebooks/04_diffusion_1d.py
"""

from __future__ import annotations

import math


def forward_noise(x0: float, sqrt_alphas: list[float], eps: float) -> list[float]:
    path = []
    for sa in sqrt_alphas:
        x_t = sa * x0 + math.sqrt(1 - sa**2) * eps
        path.append(x_t)
    return path


def reverse_estimate(xt: float, sqrt_alpha: float, eps_hat: float) -> float:
    return (xt - math.sqrt(1 - sqrt_alpha**2) * eps_hat) / sqrt_alpha


def ddim_step(xt: float, current_sa: float, prev_sa: float, eps_hat: float) -> float:
    """One deterministic reverse step between adjacent noise levels."""
    x0_hat = reverse_estimate(xt, current_sa, eps_hat)
    return prev_sa * x0_hat + math.sqrt(1 - prev_sa**2) * eps_hat


def main() -> None:
    x0 = 10.0
    eps = 1.5
    sqrt_alphas = [0.95, 0.8, 0.6, 0.4]
    path = forward_noise(x0, sqrt_alphas, eps)

    print("=== Forward noising ===")
    print(f"x0={x0}, eps={eps}")
    for t, (sa, xt) in enumerate(zip(sqrt_alphas, path)):
        print(f"t={t} sqrt_alpha={sa:.2f} x_t={xt:.4f}")

    # Reverse step from t=1 (lesson example).
    xt = path[1]  # sqrt_alpha=0.8
    eps_hat = 1.2
    x0_hat = reverse_estimate(xt, 0.8, eps_hat)
    print("\n=== Reverse denoising ===")
    print(f"x_t={xt:.4f}, eps_hat={eps_hat}, x0_hat={x0_hat:.4f}, error={abs(x0-x0_hat):.4f}")

    # DDIM-style deterministic chain with the true noise.
    current = path[-1]
    for t in reversed(range(1, len(sqrt_alphas))):
        current = ddim_step(
            current, sqrt_alphas[t], sqrt_alphas[t - 1], eps
        )
    print(f"final denoised sample after chain: {current:.4f}")

    assert abs(path[1] - 8.9) < 1e-6
    assert abs(x0_hat - 10.225) < 1e-6
    assert abs(current - path[0]) < 1e-6
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
