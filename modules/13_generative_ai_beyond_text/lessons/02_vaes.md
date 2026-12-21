# Lesson 02 — VAEs

## Why it matters

A **Variational Autoencoder (VAE)** learns a compressed continuous representation (latent space) and can generate new samples by decoding random latent vectors.

## Prerequisites

- [Lesson 01 — Generative Models Overview](01_generative_models_overview.md)
- [Module 4: Neural Networks and Perceptrons](../../04_deep_learning_fundamentals/lessons/01_perceptron_and_neural_networks.md)

## Key terms

- **Autoencoder**: Network that maps input to a code then reconstructs it.
- **Encoder**: Maps input $x$ to latent distribution parameters.
- **Decoder**: Maps latent code $z$ back to data space.
- **Latent space**: Space of compressed representations.
- **VAE (Variational Autoencoder)**: Autoencoder that regularizes latent codes to follow a prior distribution.
- **Prior**: Assumed distribution of latent codes, often standard normal.
- **Reparameterization trick**: Sampling $z=\mu+\sigma\epsilon$ so gradients can flow.
- **Reconstruction loss**: Penalty for failing to recreate the input.
- **KL divergence**: Penalty encouraging latent distribution to match the prior.
- **ELBO**: Evidence lower bound; the VAE training objective.

## Intuition

An autoencoder learns a filing system. A VAE makes the filing system smooth and predictable so you can invent new valid files by sampling from it.

## Formal explanation

Encoder outputs $\mu(x), \log\sigma^2(x)$. Sample:

$$
z = \mu + \sigma \epsilon,\quad \epsilon \sim \mathcal{N}(0,I)
$$

Decoder reconstructs $\hat{x}= decoder(z)$.

Loss:

$$
L = \underbrace{\mathbb{E}[-\log p_\theta(x|z)]}_{reconstruction} + \beta \underbrace{D_{KL}(q(z|x)\|p(z))}_{regularization}
$$

Higher $\beta$ emphasizes latent regularity; lower $\beta$ emphasizes reconstruction.

## Worked example

Tiny VAE: input $x=2.0$, encoder outputs $\mu=1.8,\sigma=0.5$, noise $\epsilon=0.4$.

$z = 1.8 + 0.5*0.4 = 2.0$.

If decoder returns $\hat{x}=1.9$, reconstruction error $(2.0-1.9)^2=0.01$. KL for $\mu=1.8,\sigma=0.5$ (1D standard normal):
$0.5(\sigma^2+\mu^2-1-\log\sigma^2)=0.5(0.25+3.24-1-(-1.3863))=0.5(3.8763)=1.9382$.

## Code example

Run: `python modules/13_generative_ai_beyond_text/notebooks/02_vae_toy.py`

The script trains a tiny VAE on 8 scalar values using PyTorch CPU and samples new values from the latent prior.

## Common mistakes and pitfalls

- **KL too strong**: blurry reconstructions.
- **No reparameterization**: gradients cannot pass through sampling.
- **Ignoring posterior collapse**: decoder ignores latent code.
- **Assuming latent dims are meaningful**: usually not guaranteed.
- **Comparing VAE/GAN likelihoods directly**: not meaningful.

## Practice

1. 🟢 What do encoder and decoder do?
2. 🟡 Compute $z$ for $\mu=0.5,\sigma=0.2,\epsilon=-1$.
3. 🔴 How does changing $\beta$ affect reconstruction and latent regularity?

## Recap

- VAE = encoder + decoder + regularized latent distribution.
- Reparameterization makes sampling differentiable.
- Loss balances reconstruction and KL.

### Self-check questions

1. What is the prior in a VAE?
2. Why use reparameterization?
3. What is posterior collapse?

## Further reading

- Kingma & Welling, "Auto-Encoding Variational Bayes": https://arxiv.org/abs/1312.6114
- Keras VAE example: https://keras.io/examples/generative/vae/
- Understanding VAEs: https://arxiv.org/abs/1906.02691
