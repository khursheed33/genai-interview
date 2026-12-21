# Lesson 02 — Dataset Preparation

## Why it matters

Fine-tuning quality is mostly data quality. A small, clean, well-formatted dataset usually beats a large noisy one. Good preparation also prevents **data leakage** that makes evaluation look better than reality.

## Prerequisites

- [Lesson 01 — When to Fine-Tune](01_when_to_finetune.md)
- [Module 1: Data Cleaning](../../01_python_for_ai/lessons/04_data_cleaning.md)

## Key terms

- **Instruction dataset**: Examples that teach a model how to respond to instructions, usually with input and desired output.
- **Chat template**: The formatted structure used to represent system/user/assistant messages for a model.
- **Supervised pair**: An input prompt paired with a target response.
- **Data quality**: How correct, consistent, relevant, and useful examples are.
- **Deduplication**: Removing duplicate or near-duplicate examples.
- **Train/validation split**: Dividing data so training and evaluation use different examples.
- **Data leakage**: Information from validation/test leaking into training, inflating metrics.
- **Label noise**: Incorrect or inconsistent target outputs.
- **Schema**: The expected structure/fields of a record.
- **Gold example**: A carefully verified high-quality example.

## Intuition

Dataset preparation is like preparing exam material. If practice questions are wrong, duplicated, or include the final exam answers, the student looks good but learns badly.

A good instruction record is clear:

```text
system: role/rules
user: task + input
assistant: ideal answer
```

## Formal explanation

### Record format

A chat-style record:

```json
{
  "messages": [
    {"role": "system", "content": "You classify support tickets."},
    {"role": "user", "content": "My card was charged twice."},
    {"role": "assistant", "content": "{\"category\":\"billing\"}"}
  ]
}
```

### Cleaning pipeline

1. **Validate schema** (required fields exist).
2. **Normalize text** (Unicode, whitespace).
3. **Remove empties/noise**.
4. **Deduplicate** exact and near duplicates.
5. **Split train/validation** before heavy tuning decisions.
6. **Audit samples** manually.

### Leakage prevention

- Split by conversation/document/group when related examples exist.
- Keep validation unseen.
- Do not tune prompts/hyperparameters repeatedly on test data.

## Worked example

Raw data (5 rows):

| id | user | assistant |
|---|---|---|
| 1 | "Refund please" | "billing" |
| 2 | "Refund please" | "billing" |
| 3 | "App crashes" | "bug" |
| 4 | "" | "bug" |
| 5 | "Need invoice" | "billing" |

Cleaning:
- remove duplicate id 2
- remove empty input id 4
- remaining 3 rows; split 2 train / 1 validation

Leakage example: if id 1 appears in train and id 2 duplicate appears in validation, validation is contaminated.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/02_dataset_prep.py`

```python
record = {
    "messages": [
        {"role": "system", "content": "Classify tickets."},
        {"role": "user", "content": "My card was charged twice."},
        {"role": "assistant", "content": '{"category":"billing"}'},
    ]
}
# The notebook validates schema, dedupes, splits, and writes JSONL-like output.
```

## Common mistakes and pitfalls

- **Duplicates across splits**: inflates scores.
- **Inconsistent labels**: model learns conflicting behavior.
- **Missing system instructions**: weak behavior boundaries.
- **Overlong examples**: waste context window.
- **No manual audit**: automated cleaning misses semantic errors.

## Practice

1. 🟢 Write one valid chat-format instruction record for sentiment classification.
2. 🟡 Given 100 records with 20 duplicates, explain a safe train/validation split.
3. 🔴 Design a leakage check for a dataset where the same customer appears many times.

## Recap

- Data quality determines fine-tuning quality.
- Use a clear chat schema and clean/dedupe before training.
- Split data to prevent leakage.
- Manually audit gold examples.

### Self-check questions

1. What is data leakage?
2. Why dedupe before splitting?
3. What belongs in a chat template?

## Further reading

- Hugging Face chat templating: https://huggingface.co/docs/transformers/chat_templating
- OpenAI data preparation guidance: https://platform.openai.com/docs/guides/fine-tuning
- Data-centric AI overview: https://datacentricai.org/