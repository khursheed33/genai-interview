# Capstone 1 — Classical ML End to End

Build one leak-free tabular ML project using a public or local dataset.

## Deliverables

- Problem framing and success metric
- Reproducible EDA
- Train/validation/test split
- scikit-learn preprocessing pipeline
- Baseline plus one tuned model
- Error analysis and model card
- README with setup, run, and results

## Suggested structure

```text
projects/01_classical_ml/
  data/
  notebooks/
  src/
  reports/
  README.md
```

## Acceptance checks

- No test leakage through preprocessing or feature selection.
- Run the full pipeline from a clean environment.
- Report baseline, tuned result, confidence/uncertainty if appropriate, and limitations.
- Include at least five failure examples or a clearly explained reason none are available.
