# Lesson 01 — When to Fine-Tune

## Why it matters

Fine-tuning can make a model better at a specific task, but it is not the first tool to reach for. Choosing between **prompt engineering**, **retrieval-augmented generation (RAG)**, and **fine-tuning** saves time, money, and avoids unnecessary model maintenance.

## Prerequisites

- [Module 6: Transformers & LLMs](../../06_transformers_and_llms/README.md)
- [Module 7: Prompt Engineering](../../07_working_with_llms_locally/lessons/05_prompt_engineering.md)

## Key terms

- **Prompt engineering**: Designing instructions, examples, and output constraints so a base or instruct model behaves as needed without changing weights.
- **Fine-tuning**: Training an existing model's weights further on task-specific data.
- **Retrieval-augmented generation (RAG)**: Adding relevant external documents to the prompt at inference time so the model can answer using fresh or private knowledge.
- **Base model**: A pretrained model trained mainly for next-token prediction, not yet optimized for instruction following.
- **Instruction-tuned model**: A model further trained to follow user instructions and chat formats.
- **Data flywheel**: A loop where real usage produces data that improves the system, which improves usage.
- **Inference cost**: The compute/time/money cost of running a model for predictions.
- **Training cost**: The compute/time/money cost of adapting model weights.
- **Latency**: Time from request to response (or first token).
- **Evaluation set**: A fixed set of examples used to measure quality consistently.

## Intuition

Think of three ways to improve a worker:

- **Prompt engineering** = give better instructions.
- **RAG** = give them the right reference book during the task.
- **Fine-tuning** = send them to training so the skill becomes internal.

Use the cheapest option that solves the real problem.

```text
Problem
  |-- needs better instruction/style? -> prompt engineering
  |-- needs private/fresh knowledge? -> RAG
  |-- needs consistent behavior/format/domain skill at scale? -> fine-tuning
```

## Formal explanation

### Decision framework

Score each option by:

1. **Knowledge freshness**: Does the answer depend on changing documents? RAG wins.
2. **Behavior consistency**: Must output follow strict style/schema? Fine-tuning or prompting can help.
3. **Data availability**: Fine-tuning needs quality examples (often hundreds to thousands).
4. **Cost**: Prompting has no training cost but may increase prompt tokens; fine-tuning has training cost but can reduce prompt size.
5. **Latency**: RAG adds retrieval overhead; fine-tuning does not add retrieval.

A simple decision rule:

- Start with **prompting**.
- Add **RAG** when knowledge is external/changing/private.
- Use **fine-tuning** when you need stable behavior, domain adaptation, or lower prompt complexity and you have good data.

### Cost sketch

For $N$ requests/month, average prompt tokens $p$, completion tokens $c$, and price per 1k tokens $r$:

$$
Cost_{month} \approx N \times \frac{(p+c)}{1000} \times r
$$

Fine-tuning adds one-time training cost $T$ but may reduce $p$ (shorter prompts). Break-even roughly when monthly savings exceed $T$.

## Worked example

Suppose a support classifier handles 100,000 requests/month.

- Prompting baseline: prompt 900 tokens, output 30 tokens, $r=\$0.002/1k$.
  - Cost = 100,000 * (930/1000) * 0.002 = **$186/month**.
- Fine-tuned model: prompt 200 tokens, output 30 tokens (same $r$ assumption for simplicity).
  - Cost = 100,000 * (230/1000) * 0.002 = **$46/month**.
- Savings = $140/month. If fine-tuning cost $T=\$420$, break-even = 420/140 = **3 months**.

But only fine-tune if you also have labeled examples and a stable schema. If policy docs change weekly, add RAG.

## Code example

Run: `python modules/08_fine_tuning_and_alignment/notebooks/01_finetune_decision.py`

```python
# Tiny decision score for prompting vs RAG vs fine-tuning
def recommend(needs_fresh_knowledge, needs_strict_behavior, has_training_data):
    if needs_fresh_knowledge:
        return "RAG (+ prompt engineering)"
    if needs_strict_behavior and has_training_data:
        return "Fine-tuning (+ prompt engineering)"
    return "Prompt engineering first"

print(recommend(True, True, True))
print(recommend(False, True, True))
print(recommend(False, True, False))
```

## Common mistakes and pitfalls

- **Fine-tuning for missing knowledge**: model still goes stale; use RAG for fresh facts.
- **No evaluation set**: you cannot prove improvement.
- **Bad data**: fine-tuning amplifies noise and bias.
- **Ignoring simpler fixes**: better prompts often solve 80% of the issue.
- **No cost model**: training may be cheap once but maintenance is ongoing.

## Practice

1. 🟢 A bot must answer from this week's company policy PDF. Which approach first?
2. 🟡 You need JSON output with 99% schema validity and have 2,000 labeled examples. Which approach?
3. 🔴 Estimate break-even for 50k requests/month where prompting uses 1200 tokens and fine-tuning uses 300 tokens, $r=$0.001/1k, training cost $300.

## Recap

- Prompt engineering is the default starting point.
- RAG is for external, private, or changing knowledge.
- Fine-tuning is for stable behavior, domain style, or efficiency when you have quality data.
- Use a cost and evaluation framework before training.

### Self-check questions

1. When does RAG beat fine-tuning?
2. What do you need before fine-tuning?
3. How can fine-tuning reduce inference cost?

## Further reading

- OpenAI fine-tuning guide: https://platform.openai.com/docs/guides/fine-tuning
- Hugging Face PEFT docs: https://huggingface.co/docs/peft/index
- Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (2020): https://arxiv.org/abs/2005.11401
