# Start Here: Software Engineering, AI/ML & Generative AI

Welcome. This repository combines an AI/ML and Generative AI curriculum with a software-engineering track for building, testing, deploying, and operating production applications.

## Who This Is For

- **You:** A developer extending Python/AI skills toward software engineering roles that build full-stack and GenAI products.
- **Goal:** Understand AI foundations and build real systems: Python APIs, React applications, cloud deployments, classical ML models, LLM/RAG features, and guarded GenAI services.
- **Mindset:** Learn by doing. Every concept is paired with intuition, math, and runnable code.

## Your Environment (Target Machine)

| Item | Details |
|---|---|
| Machine | MacBook Air, Apple M5, 24 GB unified memory, macOS |
| GPU | No NVIDIA GPU. Use Apple **MPS** (Metal Performance Shaders) for PyTorch. |
| Python | 3.12 |
| Node.js | 22 |
| Tools installed | Git, Docker, PostgreSQL, MongoDB, VS Code, Cursor, Ollama |
| Local LLM strategy | Small models (≤ 8B params, 4-bit quantized) via Ollama, MLX-LM, or llama.cpp |
| Practice rule | Core exercises run locally; cloud deployment is an optional, cost-aware practice path. |

> **Note on memory:** 24 GB unified memory is shared between CPU and GPU. For LLM work, prefer 3B–8B models in 4-bit quantization (roughly 2–5 GB). Close heavy apps when running models.

## How to Use This Roadmap

1. **Read this file once**, then follow the modules in order (Module 0 → Module 15).
2. **Do the setup first** (`env/`). Run the verification script before starting Module 1.
3. **Work sequentially.** Modules build on each other. Do not skip ahead.
4. **For each lesson:** read the lesson, run the code, then do the exercises *before* looking at solutions.
5. **For each module:** finish the quiz and the checkpoint mini-project. Use the self-assessment checklist.
6. **Track progress** in `PROGRESS.md` (check off items as you go).
7. **Use the glossary** (`GLOSSARY.md`) whenever you see an unfamiliar term.
8. **Keep a learning journal** (optional but recommended): after each lesson, write 3 sentences — what you learned, what confused you, what you'll try next.

### Software Engineering Role Path

The AI/ML modules are not a substitute for core software engineering practice. Follow the [Software Engineering Track](software_engineering/README.md) for system design, architecture, React/TypeScript, Linux, testing, observability, Python service engineering, Docker, Kubernetes, and Azure/AWS/GCP deployment.

Topics 01–08 in that track are recorded as completed in the supplied interview-topic list. The local track adds topics 09–17 and an integration project. Study both tracks in parallel: the engineering path explains how to ship and operate applications; the AI path explains models and GenAI patterns.

### Study Method (Recommended)

- **Pace:** 5–8 hours/week is sustainable. Adjust to your schedule.
- **Session structure (60–90 min):**
  1. 5 min — review previous recap.
  2. 25–40 min — read lesson & work through math/example.
  3. 25–35 min — run code, tweak it, break it, fix it.
  4. 5–10 min — do self-check questions and update `PROGRESS.md`.
- **Active recall:** Close the lesson and explain the concept out loud. If you can't, re-read.
- **Spaced repetition:** Revisit quizzes after 2 days and 2 weeks.
- **Build habit:** Prefer small daily sessions over occasional marathons.

### How to Run Code

```bash
# From the repo root
cd /Users/khursheed33/PROJECTS/learning
uv venv .venv                # or: python3 -m venv .venv
source .venv/bin/activate
uv pip install -r env/requirements.txt   # or: pip install -r env/requirements.txt

# Run a Python script
python modules/01_python_for_ai/notebooks/example.py

# Start Jupyter
jupyter lab
```

See `env/README.md` for full setup details and troubleshooting.

## Folder Map

```
.
├── 00_START_HERE.md          ← You are here
├── PLAN.md                   ← Full curriculum plan (modules, lessons, outcomes)
├── PROGRESS.md               ← Your progress tracker (update as you go)
├── GLOSSARY.md               ← Alphabetical definitions of every key term
├── INTERVIEW_PREP.md         ← Interview questions & practice
├── env/
│   ├── README.md             ← Setup instructions
│   ├── requirements.txt      ← Pinned Python dependencies
│   ├── setup.sh              ← Automated setup script (macOS)
│   └── verify.py             ← Environment verification script
├── modules/
│   ├── 00_setup_and_tooling/
│   ├── 01_python_for_ai/
│   ├── 02_math_foundations/
│   ├── 03_classical_ml/
│   ├── 04_deep_learning_fundamentals/
│   ├── 05_nlp_foundations/
│   ├── 06_transformers_and_llms/
│   ├── 07_working_with_llms_locally/
│   ├── 08_fine_tuning_and_alignment/
│   ├── 09_rag_and_vector_search/
│   ├── 10_agents_and_tool_use/
│   ├── 11_evaluation_and_observability/
│   ├── 12_safety_guardrails_and_responsible_ai/
│   ├── 13_generative_ai_beyond_text/
│   ├── 14_mlops_and_deployment/
│   └── 15_capstone_projects/
├── CHEATSHEETS/              ← Quick reference sheets
├── PROJECTS/                 ← Standalone project briefs & pointers
└── software_engineering/     ← Role-focused software engineering curriculum
    ├── README.md
    └── topics/               ← System design through Python and GenAI engineering
```

### Inside Each Module

```
modules/NN_name/
├── README.md        # Goals, prerequisites, time estimate, lesson list
├── lessons/         # Numbered lesson files (01_*.md, 02_*.md, ...)
├── notebooks/       # Runnable .py scripts and/or .ipynb notebooks
├── exercises/       # Practice problems (no answers)
├── solutions/       # Full solutions with explanations
└── quiz.md          # 10–15 questions with answers
```

## Estimated Time Per Module

| # | Module | Estimated Time | Difficulty |
|---|---|---:|---|
| 0 | Setup & Tooling | 3–5 hours | Beginner |
| 1 | Python for AI | 8–12 hours | Beginner |
| 2 | Math Foundations | 20–30 hours | Beginner→Intermediate |
| 3 | Classical ML | 20–25 hours | Intermediate |
| 4 | Deep Learning Fundamentals | 25–35 hours | Intermediate |
| 5 | NLP Foundations | 10–14 hours | Intermediate |
| 6 | Transformers & LLMs | 23–31 hours | Intermediate→Advanced |
| 7 | Working with LLMs Locally | 8–12 hours | Intermediate |
| 8 | Fine-Tuning & Alignment | 16–22 hours | Advanced |
| 9 | RAG & Vector Search | 12–16 hours | Intermediate→Advanced |
| 10 | Agents & Tool Use | 12–16 hours | Advanced |
| 11 | Evaluation & Observability | 8–12 hours | Intermediate |
| 12 | Safety, Guardrails & Responsible AI | 10–14 hours | Intermediate→Advanced |
| 13 | Generative AI Beyond Text | 10–14 hours | Intermediate |
| 14 | MLOps & Deployment | 12–16 hours | Intermediate→Advanced |
| 15 | Capstone Projects | 30–50 hours | Advanced |
| | **AI/ML track total** | **~225–325 hours** | |

> These are realistic ranges. If the math or deep learning sections are new to you, take the upper end. Consistency matters more than speed.

## Progress Checklist (High Level)

- [ ] Environment set up and verified (`env/verify.py` passes)
- [ ] Module 0: Setup & Tooling
- [ ] Module 1: Python for AI
- [ ] Module 2: Math Foundations
- [ ] Module 3: Classical ML
- [ ] Module 4: Deep Learning Fundamentals
- [ ] Module 5: NLP Foundations
- [ ] Module 6: Transformers & LLMs
- [ ] Module 7: Working with LLMs Locally
- [ ] Module 8: Fine-Tuning & Alignment
- [ ] Module 9: RAG & Vector Search
- [ ] Module 10: Agents & Tool Use
- [ ] Module 11: Evaluation & Observability
- [ ] Module 12: Safety, Guardrails & Responsible AI
- [ ] Module 13: Generative AI Beyond Text
- [ ] Module 14: MLOps & Deployment
- [ ] Module 15: Capstone Projects
- [ ] Built capstone (a): Classical ML end-to-end
- [ ] Built capstone (b): Mini-GPT from scratch
- [ ] Built capstone (c): Fine-tuned LLM with LoRA + Ollama
- [ ] Built capstone (d): Local RAG chatbot with pgvector
- [ ] Built capstone (e): Guarded LLM API with eval suite
- [ ] Software Engineering topics 09–15: design, architecture, frontend, cloud, Linux, observability, testing
- [ ] Software Engineering topics 16–17: Python application and GenAI engineering
- [ ] Built [Full-Stack GenAI Product](PROJECTS/fullstack_genai_product/README.md)

## What You Will Be Able to Build After This

By the end of this roadmap you will be able to:

- Explain core ML/DL concepts clearly (and the math behind them).
- Train and evaluate classical ML models with scikit-learn.
- Build and train neural networks in PyTorch on Apple Silicon (MPS).
- Implement a small GPT-style transformer from scratch.
- Run LLMs locally with Ollama and MLX-LM, and integrate them into apps.
- Fine-tune a small LLM with LoRA on your Mac and serve it.
- Build a RAG system over your own documents with PostgreSQL + pgvector.
- Build tool-using agents and understand their failure modes.
- Evaluate LLM systems and add safety guardrails.
- Package and deploy an ML/LLM service with FastAPI and Docker.
- Build typed Python APIs and accessible React/TypeScript frontends.
- Design service boundaries, test contracts, and operate systems using logs, metrics, and traces.
- Containerize and deploy applications to Azure, AWS, or GCP; understand when Kubernetes is warranted.
- Integrate GenAI features with authorization, evaluation, privacy, and cost controls.

## Conventions Used in This Repo

- **"Definition" blocks** explain a term in plain language the first time it appears.
- **"Why it matters"** sections connect concepts to real problems.
- **Code** is minimal, commented, and runnable on macOS with MPS/CPU.
- **Math** is always paired with a small numeric example.
- **Exercises** are graded: 🟢 Easy, 🟡 Medium, 🔴 Hard.
- **Citations** point to original papers or official docs. No invented references.

## A Note on Honesty and Limits

AI/ML is a fast-moving field. This roadmap teaches durable fundamentals first, then current (2024–2026 era) practices for LLMs. Tools and model names will change; the concepts (attention, gradient descent, evaluation discipline, safety thinking) will transfer. When a topic requires hardware you don't have (e.g., training a 70B model), the roadmap explains the concept and gives you a small local version.

---

**Next step:** Open [`PLAN.md`](PLAN.md) to see the full curriculum, then go to [`env/README.md`](env/README.md) to set up your machine.  
Then start with [`modules/00_setup_and_tooling/README.md`](modules/00_setup_and_tooling/README.md).
