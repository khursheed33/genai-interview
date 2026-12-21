# Lesson 03 — GANs

## Why it matters

**Generative Adversarial Networks (GANs)** produce sharp samples by training a generator against a discriminator. Understanding the dynamics helps diagnose instability and mode collapse.

## Prerequisites

- [Lesson 01 — Generative Models Overview](01_generative_models_overview.md)
- [Module 4: Training Deep Networks](../../04_deep_learning_fundamentals/lessons/06_training_deep_networks.md)

## Key terms

- **GAN (Generative Adversarial Network)**: Two-model system with a generator and discriminator trained adversarially.
- **Generator**: Produces fake samples from random noise.
- **Discriminator**: Classifies samples as real or fake.
- **Adversarial training**: Two models optimized against each other.
- **Noise vector**: Random input $z$ to the generator.
- **Minimax objective**: Generator tries to fool discriminator; discriminator tries to detect fakes.
- **Mode collapse**: Generator produces too few varieties of samples.
- **Vanishing gradient**: Discriminator becomes too strong, leaving little learning signal.
- **WGAN**: GAN variant using Wasserstein distance for more stable training.
- **Spectral normalization**: Technique that stabilizes discriminator training.

## Intuition

Generator = art forger; discriminator = art detective. Both improve together. If the forger only paints one painting, it fools the detective briefly but lacks diversity (mode collapse).

## Formal explanation

The original minimax objective:

$$
\min_G \max_D \; \mathbb{E}_{x\sim p_{data}}[\log D(x)] + \mathbb{E}_{z\sim p_z}[\log(1-D(G(z)))]
$$

At equilibrium:
- generator distribution matches data distribution
- discriminator outputs ~0.5 for both real and fake

Practical tips:
- alternate updates
- use label smoothing
- monitor both losses and sample diversity
- prefer stable variants (WGAN-GP) for difficult cases

## Worked example

Tiny scalar GAN:
- real data = 2.0
- generator outputs fake 1.0
- discriminator D(real)=0.8, D(fake)=0.3

Discriminator loss = $-[\log(0.8)+\log(1-0.3)] = -[-0.2231 + \log(0.7)] = -[-0.2231-0.3567]=0.5798$ lower is better.

Generator wants D(fake) high; if G improves fake to 1.9 and D(fake)=0.55, generator is succeeding.

## Code example

Run: `python modules/13_generative_ai_beyond_text/notebooks/03_gan_toy.py`

The script trains a tiny NumPy discriminator on real/fake scalar samples and shows how a generator can shift output toward real data.

## Common mistakes and pitfalls

- **Only watching generator loss**: tells little about quality.
- **Discriminator too strong**: vanishing gradients.
- **Mode collapse**: inspect sample variance.
- **No baselines**: compare to a simple noise/data distribution.
- **Assuming GANs best for all tasks**: diffusion often simpler/stabler now.

## Practice

1. 🟢 What do generator and discriminator do?
2. 🟡 Compute D loss for D(real)=0.9, D(fake)=0.4.
3. 🔴 Explain how you would detect mode collapse with 1D samples.

## Recap

- GANs train generator and discriminator adversarially.
- Equilibrium means discriminator cannot tell real from fake.
- Watch diversity and stability, not only losses.

### Self-check questions

1. What is mode collapse?
2. What is the minimax objective?
3. Why can GAN training be unstable?

## Further reading

- Goodfellow et al., GANs: https://arxiv.org/abs/1406.2661
- WGAN: https://arxiv.org/abs/1701.07875
- GAN training tricks: https://arxiv.org/abs/1606.03498
