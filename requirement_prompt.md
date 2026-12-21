You are an expert AI/ML educator and curriculum designer. Build a complete, self-contained, step-by-step learning roadmap to MASTER AI, Machine Learning, Deep Learning and Generative AI, as a folder of files inside the current directory. Work autonomously, but follow the process and rules below strictly.

## LEARNER PROFILE & ENVIRONMENT
- Learner: strong software background (Python, Node.js, databases), new to formal AI/ML. Goal: go from fundamentals to building, fine-tuning and safely deploying LLM applications.
- Machine: MacBook Air, Apple M5, 24GB unified memory, macOS. No NVIDIA GPU. Use PyTorch with the "mps" device, MLX / mlx-lm for Apple silicon, and Ollama for local LLMs.
- Installed/available: Python 3.12, Node.js 22, Git, Docker, PostgreSQL, MongoDB, VS Code, Cursor, Ollama.
- All practice must run locally on this machine. Prefer small models (<= 8B params, 4-bit) and small datasets. Where something truly needs a big GPU, explain the concept and give a small-scale version that runs locally, and mention the cloud option only as optional.

## PROCESS (follow in order)
1. Create `00_START_HERE.md` with: how to use the roadmap, folder map, estimated time per module, study method, and a progress checklist.
2. Create `PLAN.md` listing every module, its lessons, prerequisites and learning outcomes. Show it, then continue without waiting.
3. Create `PROGRESS.md` and update it after every module so work can resume if interrupted.
4. Generate modules ONE AT A TIME, in order. Finish a module completely (lessons, exercises, solutions, quiz) before starting the next. Do not skip ahead and do not reference concepts before they have been taught.
5. After all modules, create `GLOSSARY.md` (alphabetical, every keyword used anywhere, with a one-line definition and the module where it is first taught), `CHEATSHEETS/`, `PROJECTS/` and `INTERVIEW_PREP.md`.
6. Finally, verify: every term used in a lesson is defined at or before first use, all code runs, links between files work. Fix problems and report a summary.

## FOLDER STRUCTURE
```
00_START_HERE.md
PLAN.md
PROGRESS.md
GLOSSARY.md
env/                  (setup script, requirements, verification script)
modules/
  01_<name>/
    README.md         (goals, prerequisites, time estimate, lesson list)
    lessons/01_<topic>.md ...
    notebooks/        (.ipynb or .py runnable practice)
    exercises/        (problems; no answers)
    solutions/        (full answers with explanations)
    quiz.md           (10-15 questions with answers)
CHEATSHEETS/
PROJECTS/
INTERVIEW_PREP.md
```

## LESSON TEMPLATE (use for EVERY lesson)
1. **Why it matters**: the problem this concept solves.
2. **Prerequisites**: links to earlier lessons.
3. **Key terms**: each keyword defined in plain language BEFORE it is used.
4. **Intuition**: explanation with an analogy and a diagram (ASCII or Mermaid).
5. **Formal explanation**: the math or mechanism, step by step, with every symbol defined.
6. **Worked example**: small numeric example computed by hand.
7. **Code example**: minimal, runnable, commented line by line, using the learner's environment.
8. **Common mistakes and pitfalls**.
9. **Practice**: 3-5 graded exercises (easy, medium, hard) with a pointer to the solution file.
10. **Recap**: bullet summary and 3 self-check questions.

## MODULES (cover all of these, in this order; add anything missing)
0. **Setup & tooling**: uv/venv, Jupyter, VS Code, Git, PyTorch (MPS), MLX, Ollama, Hugging Face; a verification script; how to read papers and docs.
1. **Python for AI**: NumPy, pandas, matplotlib, vectorization, data cleaning, EDA.
2. **Math foundations**: linear algebra (vectors, matrices, dot products, eigenvalues, SVD), calculus (derivatives, gradients, chain rule), probability (distributions, Bayes), statistics (hypothesis tests, correlation), information theory (entropy, cross-entropy, KL divergence), optimization.
3. **Classical ML**: supervised vs unsupervised vs reinforcement learning; linear/logistic regression, decision trees, random forests, gradient boosting (XGBoost/LightGBM), SVM, KNN, Naive Bayes, clustering, PCA/t-SNE/UMAP; features and pipelines; bias-variance, overfitting, regularization, cross-validation, metrics (accuracy, precision, recall, F1, ROC-AUC, RMSE), class imbalance, hyperparameter tuning, scikit-learn throughout.
4. **Deep learning fundamentals**: perceptron, neural networks, activations, loss functions, backpropagation (derived by hand, then coded from scratch in NumPy), optimizers (SGD, Adam), batch norm, dropout, initialization, PyTorch (tensors, autograd, nn.Module, DataLoader, training loops, MPS), CNNs, RNN/LSTM/GRU, training diagnostics.
5. **NLP foundations**: text preprocessing, tokenization (BPE, WordPiece), embeddings (Word2Vec, GloVe), language modeling, sequence-to-sequence, attention.
6. **Transformers & LLMs**: self-attention, multi-head attention, positional encodings (incl. RoPE), encoder/decoder architectures, build a mini-GPT from scratch in PyTorch, pretraining, scaling laws, context window, KV cache, sampling (temperature, top-k, top-p), hallucination, quantization (GGUF, 4-bit), open-weight model families, base vs instruct models.
7. **Working with LLMs locally**: Ollama (Modelfile, API), Hugging Face transformers, llama.cpp, MLX-LM; prompt engineering (zero/few-shot, chain-of-thought, structured output), function/tool calling.
8. **Fine-tuning & alignment**: full fine-tuning vs PEFT, LoRA/QLoRA, dataset preparation (instruction formats), SFT, preference tuning (RLHF, DPO), evaluation of fine-tuned models, MLX-LM LoRA on this Mac, merging adapters and exporting to GGUF/Ollama, overfitting and catastrophic forgetting.
9. **RAG & vector search**: embeddings models, chunking strategies, vector databases (FAISS, Chroma, pgvector on PostgreSQL), hybrid search, reranking, RAG evaluation, building a local RAG app.
10. **Agents & tool use**: ReAct, planning, tool/function calling, memory, MCP (Model Context Protocol), multi-step workflows, LangGraph or a framework-free implementation, reliability and failure modes.
11. **Evaluation & observability**: benchmarks, LLM-as-judge, test sets, regression testing, prompt/version tracking, cost and latency.
12. **Safety, guardrails & responsible AI**: how safety alignment works, input/output filtering, classifier-based guards (e.g. Llama Guard), rule-based guardrails, red-teaming methodology, prompt injection and jailbreak concepts (defensive focus), bias and fairness, privacy, licensing, building a guardrail layer around a local model.
13. **Generative AI beyond text**: diffusion models, GANs, VAEs, multimodal models, speech (Whisper) and vision-language models, with small local demos (e.g. MLX or diffusers where feasible).
14. **MLOps & deployment**: experiment tracking (MLflow), model serving (FastAPI), Docker, batching, caching, monitoring, basic CI for ML, deploying a local LLM service.
15. **Capstone projects** (full code, step-by-step): (a) classical ML end-to-end project, (b) build and train a mini-GPT, (c) fine-tune a small LLM with LoRA and serve it with Ollama, (d) local RAG chatbot over personal documents with pgvector, (e) a guarded LLM API with input/output safety layer and evaluation suite.

## QUALITY RULES
- Strict sequence: no concept is used before it is taught. If a forward reference is unavoidable, add a short definition with a link.
- Every term and keyword gets a definition at first use AND an entry in GLOSSARY.md.
- Every concept has at least one concrete example; math is always accompanied by a numeric example and code.
- Code must be correct, minimal, commented, and tested by actually running it (use small data). Pin library versions in `env/requirements.txt`. Use only freely available datasets (scikit-learn built-ins, Hugging Face datasets, small downloadable CSVs).
- Explain WHY, not just WHAT; include intuition, pitfalls, and how real teams use the concept.
- Use plain, precise language; no filler, no hype. Prefer tables for comparisons and Mermaid/ASCII for diagrams.
- Include a "time to complete" and "what you can build after this" for each module.
- Add an end-of-module checkpoint: a mini project plus a self-assessment checklist.
- Cite sources for key ideas (original papers, official docs) with titles and links, and add a "further reading" list per module. Do not invent references; if unsure, omit.
- Keep each file focused; split long lessons into multiple files instead of producing huge files.
- Never leave placeholders such as "TODO" or "content here". Every file must be complete.

## START NOW
Begin with step 1 (`00_START_HERE.md`), then `PLAN.md`, `PROGRESS.md`, and `env/` setup. Then build modules sequentially starting with Module 0. After each module, update PROGRESS.md and print a one-paragraph summary of what was created.