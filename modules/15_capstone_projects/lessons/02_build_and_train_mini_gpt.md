# Capstone 2 — Build and Train a Mini-GPT

Implement a character or small-subword decoder-only Transformer, train it on a permitted tiny corpus, and evaluate the result.

## Deliverables

- Dataset preparation and vocabulary/tokenizer
- Model architecture and configuration
- Training and learning curve
- Perplexity on held-out text
- Temperature/top-p generation samples
- README documenting design choices and limitations

## Suggested checks

- Verify held-out perplexity is better than a unigram baseline.
- Compare at least two sampling configurations.
- Inspect overfitting and note context-window limitations.
- Save only small generated samples/checkpoints needed for the portfolio.
