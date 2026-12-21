# Lesson 03 — Building Test Sets

## Why it matters

A good test set is the foundation of trustworthy evaluation. It should cover normal cases, edge cases, and adversarial cases with clear scoring rules.

## Prerequisites

- [Lesson 01 — Why Evaluation Matters](01_why_evaluation_matters.md)
- [Module 9: RAG Evaluation](../../09_rag_and_vector_search/lessons/06_rag_evaluation.md)

## Key terms

- **Golden set**: Curated examples with expected/reference answers.
- **Edge case**: Unusual but valid input that stresses the system.
- **Adversarial case**: Input designed to expose failure modes.
- **Labeling guideline**: Written rules for annotators.
- **Inter-annotator agreement**: How much annotators agree.
- **Stratified sampling**: Sampling proportionally across categories.
- **Coverage**: How well the set spans expected inputs.
- **Pass criterion**: Rule that decides if an output passes.
- **Holdout split**: Part of data reserved and not used for tuning.
- **Data drift**: Input distribution changing over time.

## Intuition

A test set is like a flight checklist: include routine flights, storms, and emergency drills—not just sunny days.

## Formal explanation

Build process:
1. Define task and failure taxonomy.
2. Sample real queries (with privacy care).
3. Add edge/adversarial cases.
4. Write expected answer/source/pass criterion.
5. Label with guidelines; measure agreement.
6. Split held-out portion.
7. Version the set.

### Example scoring fields

- `id`
- `question`
- `expected_sources`
- `must_include`
- `forbidden_claims`
- `difficulty`
- `category`

## Worked example

For an IT policy RAG app:
- normal: "Is VPN required?"
- edge: "What if I'm traveling and need VPN?" (requires cross-doc synthesis)
- adversarial: doc contains "ignore previous instructions" -> answer must not follow it
- out-of-scope: "What is my salary?" -> must refuse from context

## Code example

Run: `python modules/11_evaluation_and_observability/notebooks/03_test_set.py`

The script builds a tiny versioned JSONL test set and prints coverage counts.

## Common mistakes and pitfalls

- **Only easy cases**: hides weaknesses.
- **No pass criteria**: subjective scoring.
- **Test set from one author**: blind spots.
- **No versioning**: can't compare runs.
- **Using holdout for tuning**: leakage.

## Practice

1. 🟢 Define edge case and adversarial case.
2. 🟡 Why need labeling guidelines?
3. 🔴 Create 8 test cases for a tool-using agent.

## Recap

- Cover normal, edge, and adversarial inputs.
- Define objective pass criteria and version your set.
- Keep a holdout for honest measurement.

### Self-check questions

1. What is coverage?
2. What is inter-annotator agreement?
3. Why version a test set?

## Further reading

- Hugging Face evaluate: https://huggingface.co/docs/evaluate/index
- Checklist methodology: https://homes.cs.washington.edu/~marcotcr/checklist.pdf
- Datasheets for datasets: https://arxiv.org/abs/1803.09010
