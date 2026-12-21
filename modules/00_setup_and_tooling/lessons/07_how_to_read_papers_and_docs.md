# Lesson 07 — How to Read Papers & Docs

## Why it matters

AI moves fast. Tutorials become outdated, but papers and official docs are primary sources. If you can read them efficiently, you can learn new techniques directly, evaluate claims, and avoid misinformation.

## Prerequisites

- [Lesson 01 — Dev Environment](01_dev_environment.md)

## Key terms

- **Paper**: A formal research document describing a problem, method, experiments, and results.
- **Abstract**: A short summary at the start of a paper.
- **Method**: The section explaining how the proposed approach works.
- **Baseline**: A reference method used for comparison.
- **Ablation study**: An experiment that removes/changes parts of a method to see what matters.
- **Benchmark**: A standardized task/dataset used to compare models.
- **Official documentation**: The authoritative usage guide written/maintained by a tool's creators.
- **API reference**: Documentation listing functions/classes, parameters, and behavior.
- **Changelog/Release notes**: A record of what changed between software versions.

## Intuition

Reading a paper front-to-back like a novel is slow and often confusing. Instead, use a "zoom-in" strategy: first understand the problem and claim, then the method, then the evidence.

Analogy: like debugging code — start with the symptom (what problem?), then suspected cause (how?), then test evidence (does it really work?).

```
Pass 1 (5-10 min):  Title + Abstract + Figures + Conclusion
Pass 2 (20-40 min): Intro + Method + Key results
Pass 3 (as needed): Math/details + reproduce/implement
```

## Formal explanation

### Three-pass reading method (practical)

**Pass 1 — Triage**
- Question: What problem is solved? What is the main claim?
- Output: 3-sentence summary.

**Pass 2 — Understanding**
- Question: How does it work? What are inputs/outputs? How is it evaluated?
- Output: method sketch + assumptions + key metrics.

**Pass 3 — Deep/critical**
- Question: Are claims supported? What are limits? Can I reproduce a small part?
- Output: notes on limitations, reproducibility, and implementation ideas.

### How to read docs efficiently

When using a library:
1. Start with the **Quickstart** / "Getting started".
2. Check the **API reference** for exact parameters and return types.
3. Check **version** compatibility (docs may differ from your installed version).
4. Use **examples** and tests as ground truth.

### Critical questions to ask
- What is the task and metric?
- What data was used? Is it comparable?
- Is the baseline strong?
- What does it cost (compute, memory, latency)?
- What are failure cases?

## Worked example

Example: reading the "Attention Is All You Need" paper (Transformer).

**Pass 1 notes (example):**
- Problem: sequence transduction models relied on RNN/CNN; hard to parallelize.
- Claim: attention-only Transformer performs well and trains faster.
- Evidence: strong machine translation BLEU scores.

**Pass 2 notes:**
- Method: encoder-decoder with self-attention, multi-head attention, positional encoding.
- Key metric: BLEU on WMT translation tasks.
- Why it matters: parallelizable; became foundation for modern LLMs.

**Pass 3 notes (later in roadmap):**
- Re-derive scaled dot-product attention.
- Implement a mini-transformer.

This gives useful understanding without getting stuck on every equation first.

## Code example

Create a paper-reading template and use it consistently.

```bash
# Create a notes file for a paper/doc you read
cat > /tmp/paper_notes_template.md << 'EOF'
# Reading Notes

## Source
- Title:
- Authors/Org:
- Link:
- Date:
- Version (for docs):

## Pass 1 (5-10 min)
- Problem:
- Main idea/claim:
- Why I care:

## Pass 2
- Inputs/outputs:
- Method summary:
- Evaluation (datasets/metrics/baselines):
- Key results:

## Pass 3 / Critical
- Assumptions/limitations:
- What might fail in practice:
- Reproducibility notes:
- Questions to revisit:

## Action
- One thing to try in code:
EOF

cp /tmp/paper_notes_template.md ~/Desktop/paper_notes_template.md 2>/dev/null || true
echo "Template created at /tmp/paper_notes_template.md"
```

A small Python helper to capture structured notes as JSON (useful for your own index):

```python
"""Save structured reading notes to a JSON file."""

import json
from pathlib import Path

# Notes for one source (paper or doc page)
note = {
    "title": "Attention Is All You Need",
    "link": "https://arxiv.org/abs/1706.03762",
    "type": "paper",
    "pass1_summary": "Introduces Transformer using self-attention instead of recurrence.",
    "key_terms": ["self-attention", "multi-head attention", "positional encoding"],
    "try_in_code": "Implement scaled dot-product attention with NumPy/PyTorch.",
}

# Save to a local file
out = Path("/tmp/reading_note.json")
out.write_text(json.dumps(note, indent=2))
print("Saved:", out)
print(out.read_text())
```

## Common mistakes and pitfalls

- **Reading linearly from start to end**: easy to get stuck. Use passes.
- **Confusing claims with proof**: marketing/blog posts are not evidence.
- **Ignoring version mismatch**: docs may be for a different library version than yours.
- **Skipping limitations section**: that's where real-world constraints appear.
- **No notes**: you reread the same material later. Write a 5-minute summary.

## Practice

See [exercises/01_setup_exercises.md](../exercises/01_setup_exercises.md) — Section "Lesson 7".

- 🟢 Easy: Use the template to summarize one official doc page (e.g., PyTorch MPS notes).
- 🟡 Medium: Do Pass 1 on "Attention Is All You Need" and write 3 sentences.
- 🔴 Hard: Compare a paper abstract claim with the actual benchmark table; note one limitation.

## Recap

- Use a three-pass method for papers.
- For docs, start with quickstart, then API reference, then version-specific details.
- Always capture notes: problem, method, evidence, limitations, next action.

### Self-check questions

1. What is the goal of Pass 1 when reading a paper?
2. Why should you check library version when reading docs?
3. What is an ablation study?

## Further reading

- Keshav, "How to Read a Paper": https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf
- Vaswani et al., "Attention Is All You Need" (2017): https://arxiv.org/abs/1706.03762
- PyTorch docs: https://pytorch.org/docs/stable/index.html
- Hugging Face docs: https://huggingface.co/docs
