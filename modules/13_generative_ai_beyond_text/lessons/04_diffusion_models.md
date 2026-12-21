# Lesson 04 — Diffusion Models

## Why it matters

**Diffusion models** generate samples by reversing a gradual noising process. They power many modern image generators and are conceptually simple: learn to denoise.

## Prerequisites

- [Lesson 01 — Generative Models Overview](01_generative_models_overview.md)
- [Module 2: Gaussian Noise](../../02_math_foundations/lessons/05_probability.md)

## Key terms

- **Diffusion model**: Generative model that learns to reverse gradual noise addition.
- **Forward process**: Adding Gaussian noise over many steps until data becomes noise.
- **Reverse process**: Learned denoising steps from noise back to data.
- **Diffusion timestep t**: Index of noise level.
- **Noise schedule**: Rule controlling variance of added noise over time.
- **Denoising model**: Neural network predicting noise or clean data from noisy input.
- **Classifier-free guidance**: Technique using conditional and unconditional predictions to strengthen conditioning.
- **Latent diffusion**: Diffusion performed in a compressed latent space for efficiency.
- **Stable Diffusion**: Popular latent diffusion ecosystem for image generation.
- **Sampling steps**: Number of reverse denoising steps at inference.

## Intuition

Training: slowly destroy an image with noise, teach a model to undo one small step. Generation: start with noise and repeatedly denoise.

```text
data -> noise -> noise -> ... (forward)
noise -> less noise -> ... -> data (reverse/learned)
```

## Formal explanation

Forward process:

$$
x_t = \sqrt{\alpha_t} x_0 + \sqrt{1-\alpha_t}\epsilon,\quad \epsilon\sim\mathcal{N}(0,I)
$$

where $\alpha_t$ decreases with time.

Training loss (simplified):

$$
L = \mathbb{E}_{t,x_0,\epsilon}[\|\epsilon - \epsilon_\theta(x_t,t)\|^2]
$$

The model predicts the noise $\epsilon$, then subtracts it during reverse sampling.

## Worked example

Let $x_0=10$, $\sqrt{\alpha_t}=0.8$, $\epsilon=1.5$.

$x_t = 0.8*10 + \sqrt{1-0.64}*1.5 = 8 + 0.6*1.5 = 8.9$.

If model predicts $\hat{\epsilon}=1.2$, denoised estimate:

$\hat{x}_0 = (x_t - \sqrt{1-\alpha_t}\hat{\epsilon})/\sqrt{\alpha_t} = (8.9 - 0.6*1.2)/0.8 = (8.9-0.72)/0.8 = 10.225$.

More steps and better noise prediction reduce error.

## Code example

Run: `python modules/13_generative_ai_beyond_text/notebooks/04_diffusion_1d.py`

The script performs a 1D forward noising process and a simple learned/analytic reverse denoising demo with NumPy.

## Common mistakes and pitfalls

- **Too few sampling steps**: poor quality.
- **Wrong schedule**: unstable or slow training.
- **Memory blowups**: use latent diffusion for images on 24 GB.
- **Ignoring guidance tradeoffs**: too much guidance reduces diversity.
- **Skipping safety checks**: image models can generate misleading content.

## Practice

1. 🟢 What does the denoising model predict?
2. 🟡 Compute $x_t$ for $x_0=5$, $\sqrt{\alpha}=0.6$, $\epsilon=2$.
3. 🔴 Why is latent diffusion more memory-efficient?

## Recap

- Diffusion = forward noising + learned reverse denoising.
- Train by predicting added noise.
- Latent diffusion reduces compute for images.

### Self-check questions

1. What is a noise schedule?
2. What does classifier-free guidance do?
3. Why use many reverse steps?

## Further reading

- Ho et al., "Denoising Diffusion Probabilistic Models": https://arxiv.org/abs/2006.11239
- Stable Diffusion paper: https://arxiv.org/abs/2112.10752
- Diffusion explainer: https://lilianweng.github.io/posts/2021-07-11-diffusion-models/
