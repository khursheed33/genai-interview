# Capstone 3 — Fine-Tune an LLM with LoRA and Serve with Ollama

Fine-tune a small permitted instruction-following model using LoRA on Apple Silicon, evaluate it before and after, export for Ollama, and verify a local prompt.

## Deliverables

- Training data with provenance and train/eval split
- LoRA configuration and memory estimate
- Before/after evaluation on a fixed prompt set
- Quantized/exported artifact or documented export command
- Ollama `Modelfile` and representative local responses
- Safety limitations and failure examples

## Acceptance checks

- Do not present training loss as the only quality result.
- Include a fixed evaluation set that did not participate in training.
- Check that the exported model loads and responds locally.
- Document licensing, source provenance, and memory requirements.
