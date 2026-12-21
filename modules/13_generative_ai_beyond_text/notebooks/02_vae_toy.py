"""Module 13 Notebook 02: Tiny 1D VAE on CPU (offline).

Run:
    python modules/13_generative_ai_beyond_text/notebooks/02_vae_toy.py
"""

from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F


class TinyVAE(nn.Module):
    def __init__(self, latent_dim: int = 2):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(1, 8), nn.ReLU(), nn.Linear(8, latent_dim * 2))
        self.dec = nn.Sequential(nn.Linear(latent_dim, 8), nn.ReLU(), nn.Linear(8, 1))

    def reparameterize(self, mu: torch.Tensor, logvar: torch.Tensor) -> torch.Tensor:
        std = torch.exp(0.5 * logvar)
        eps = torch.randn_like(std)
        return mu + std * eps

    def forward(self, x: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        h = self.enc(x)
        mu, logvar = h.chunk(2, dim=-1)
        z = self.reparameterize(mu, logvar)
        return self.dec(z), mu, logvar


def vae_loss(x: torch.Tensor, recon: torch.Tensor, mu: torch.Tensor, logvar: torch.Tensor, beta: float = 1.0) -> torch.Tensor:
    recon_loss = F.mse_loss(recon, x)
    kl = -0.5 * torch.mean(1 + logvar - mu.pow(2) - logvar.exp())
    return recon_loss + beta * kl


def main() -> None:
    torch.manual_seed(0)
    data = torch.tensor([[-2.0], [-1.0], [0.0], [1.0], [2.0], [1.5], [-1.5], [0.5]])
    model = TinyVAE(latent_dim=2)
    opt = torch.optim.Adam(model.parameters(), lr=1e-2)

    for epoch in range(120):
        recon, mu, logvar = model(data)
        loss = vae_loss(data, recon, mu, logvar, beta=0.1)
        opt.zero_grad()
        loss.backward()
        opt.step()

    with torch.no_grad():
        recon, _, _ = model(data)
        mse = F.mse_loss(recon, data).item()
        z = torch.randn(5, 2)
        samples = model.dec(z).squeeze(-1).tolist()

    print("=== Tiny VAE ===")
    print(f"final train MSE: {mse:.4f}")
    print("samples from prior:", [round(v, 3) for v in samples])

    # KL sanity check formula from lesson.
    mu_val, sigma = 1.8, 0.5
    kl = 0.5 * (sigma**2 + mu_val**2 - 1 - math.log(sigma**2))
    print(f"lesson KL example: {kl:.4f}")

    assert mse < 1.0
    assert len(samples) == 5
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
