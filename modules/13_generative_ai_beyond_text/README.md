# Module 13 — Generative AI Beyond Text

## Goals

- Distinguish generative from discriminative models and evaluate generative outputs.
- Explain autoencoders, VAEs, GANs, diffusion, multimodal vision-language models, and ASR at a practical level.
- Implement tiny offline demos for VAE latent-space learning, GAN dynamics, and 1D diffusion denoising.
- Simulate caption selection and speech-to-text with small local data.
- Understand local Apple Silicon options within 24 GB constraints.

## Prerequisites

- [Module 6 — Generative AI Core Concepts](../06_transformers_and_llms/lessons/11_genai_core_concepts.md)
- [Module 4 — Deep Learning Fundamentals](../04_deep_learning_fundamentals/README.md)
- [Module 6 — Transformers & LLMs](../06_transformers_and_llms/README.md)
- [Module 7 — Working with LLMs Locally](../07_working_with_llms_locally/README.md)

## Estimated time

- 10–14 hours

## Lessons

| # | Lesson | File |
|---|---|---|
| 1 | Generative Models Overview | [lessons/01_generative_models_overview.md](lessons/01_generative_models_overview.md) |
| 2 | VAEs | [lessons/02_vaes.md](lessons/02_vaes.md) |
| 3 | GANs | [lessons/03_gans.md](lessons/03_gans.md) |
| 4 | Diffusion Models | [lessons/04_diffusion_models.md](lessons/04_diffusion_models.md) |
| 5 | Multimodal & Vision-Language | [lessons/05_multimodal_and_vision_language.md](lessons/05_multimodal_and_vision_language.md) |
| 6 | Speech & Audio | [lessons/06_speech_and_audio.md](lessons/06_speech_and_audio.md) |

## Checkpoint

- Mini-project: offline "audio note -> transcript -> summary" simulation with a local ASR concept and local LLM summary pattern.

## Runtime note

- All notebooks run offline on CPU with tiny synthetic data. No model/dataset downloads are required.
- Real Whisper/Stable Diffusion/MLX commands may appear in lessons as commented reference examples.

## Files

- `lessons/`
- `notebooks/`
- `exercises/13_exercises.md`
- `solutions/13_solutions.md`
- `quiz.md`
