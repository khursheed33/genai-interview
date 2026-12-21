# Lesson 05 — Multimodal & Vision-Language

## Why it matters

Many useful AI tasks combine text and images: captions, visual question answering, and image search. Vision-language models learn shared representations across modalities.

## Prerequisites

- [Module 5: Word Embeddings](../../05_nlp_foundations/lessons/03_embeddings_word2vec_glove.md)
- [Lesson 01 — Generative Models Overview](01_generative_models_overview.md)

## Key terms

- **Multimodal model**: Model that processes multiple data types, such as text and images.
- **Vision-language model (VLM)**: Model connecting image and text representations.
- **Image encoder**: Converts an image into features/embeddings.
- **Text encoder**: Converts text into embeddings.
- **Shared embedding space**: Representation space where image/text embeddings are comparable.
- **Captioning**: Generating text that describes an image.
- **VQA (Visual Question Answering)**: Answering questions about image content.
- **Contrastive learning**: Training to pull matching pairs together and push non-matches apart.
- **Similarity score**: Number measuring embedding closeness.
- **Hallucination**: Description not supported by the image.

## Intuition

A VLM learns a common map: an image of a dog and the sentence "a dog" land near each other.

## Formal explanation

For image $I$ and text $T$:

$$
v = E_I(I),\quad w = E_T(T)
$$

Similarity:

$$
s = \frac{v\cdot w}{\|v\|\|w\|}
$$

Contrastive training uses matched pairs $(I,T)$ as positives and other pairs as negatives.

## Worked example

Toy embeddings:
- image "dog" = [0.9, 0.1]
- text "a dog" = [0.85, 0.15]
- text "a car" = [0.1, 0.9]

Cosine(image, "a dog") ~ 0.998. Cosine(image, "a car") ~ 0.278. Pick caption "a dog".

## Code example

Run: `python modules/13_generative_ai_beyond_text/notebooks/05_multimodal_sim.py`

The script uses deterministic toy image/text embeddings to simulate caption ranking and simple VQA.

## Common mistakes and pitfalls

- **Assuming caption = truth**: captions can hallucinate objects.
- **Ignoring resolution/cropping**: small details get lost.
- **Domain mismatch**: model trained on web images may fail on charts/screenshots.
- **No grounding checks**: text answers may not refer to visible evidence.
- **High memory**: use small local VLMs or quantized models.

## Practice

1. 🟢 What is a VLM?
2. 🟡 Why use a shared embedding space?
3. 🔴 Design a test set for image captioning on charts.

## Recap

- VLMs connect image and text embeddings.
- Contrastive learning aligns matched pairs.
- Evaluate grounding and hallucinations, not only fluency.

### Self-check questions

1. What does an image encoder do?
2. What is contrastive learning?
3. Why can captions hallucinate?

## Further reading

- CLIP paper: https://arxiv.org/abs/2103.00020
- LLaVA paper: https://arxiv.org/abs/2304.08485
- BLIP paper: https://arxiv.org/abs/2201.12086
