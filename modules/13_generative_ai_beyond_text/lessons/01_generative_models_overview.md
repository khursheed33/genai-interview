# Lesson 01 — Generative Models Overview

## Why it matters

Text LLMs are only one kind of generative model. The same core idea—learning a distribution so you can sample new examples—also powers images, audio, video, and multimodal systems.

## Prerequisites

- [Module 2: Probability](../../02_math_foundations/lessons/05_probability.md)
- [Module 5: Language Modeling](../../05_nlp_foundations/lessons/04_language_modeling.md)

## Key terms

- **Generative model**: A model that learns a data distribution so it can produce new samples.
- **Discriminative model**: A model that predicts a label/decision from inputs.
- **Modality**: A type of data such as text, image, audio, or video.
- **Latent variable**: A hidden variable that explains observed data.
- **Sampling**: Drawing a new example from a learned distribution.
- **Likelihood**: Probability the model assigns to observed data.
- **Perplexity**: Exponentiated negative log-likelihood; lower usually means better language fit.
- **FID (Fréchet Inception Distance)**: Image-quality metric comparing feature distributions of real/generated images.
- **Mode collapse**: A model generates only a narrow subset of the data distribution.
- **Diversity**: How varied generated samples are.
- **Fidelity**: How realistic/good individual samples are.

## Intuition

A discriminative model answers "which category is this?" A generative model answers "what else like this could exist?"

```text
Discriminative: x -> label
Generative: learned P(x) -> new x ~ P(x)
```

## Formal explanation

Given training samples $x_1,\dots,x_n$, a generative model estimates $p_\theta(x)$ and samples $x_{new} \sim p_\theta$.

Evaluation is harder than classification because there is often no single correct answer:
- likelihood/perplexity measures fit
- fidelity measures quality
- diversity/coverage measures mode coverage
- human review catches semantic issues

## Worked example

A classifier on animal images outputs "cat" with 0.93 probability. A generative model learns cat images and produces a new cat image not in training.

Toy probability: if a tiny generator can output 3 shapes with probabilities [0.7,0.2,0.1], diversity is limited; mode collapse toward shape 1 would push it to [0.98,0.01,0.01].

## Code example

Run: `python modules/13_generative_ai_beyond_text/notebooks/01_generative_overview.py`

```python
probs = [0.7, 0.2, 0.1]
# Compare diversity using entropy and show sampling counts.
```

## Common mistakes and pitfalls

- **Judging by one pretty sample**: always look at diversity/failures.
- **Assuming likelihood equals quality**: text metrics don't capture usefulness.
- **Ignoring modality costs**: high-resolution generation needs more memory.
- **No safety review**: image/audio can mislead.

## Practice

1. 🟢 Define generative and discriminative models.
2. 🟡 Why is generative evaluation harder than classification accuracy?
3. 🔴 Name one fidelity metric and one diversity concern.

## Recap

- Generative models learn distributions and sample from them.
- Evaluate quality and diversity, not just one metric.
- Modality changes compute and evaluation choices.

### Self-check questions

1. What does a latent variable represent?
2. Why use human review for generative outputs?
3. What is mode collapse?

## Further reading

- Goodfellow et al., GAN paper: https://arxiv.org/abs/1406.2661
- Diffusion survey: https://arxiv.org/abs/2209.11178
- FID paper: https://arxiv.org/abs/1511.01844
