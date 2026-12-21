# Curriculum Plan: Master AI, ML, Deep Learning & Generative AI

This plan lists every module, its lessons, prerequisites, learning outcomes, and estimated time. The roadmap is designed to be followed in order.

**AI/ML track estimated time:** ~225–325 hours (depending on prior familiarity with math and ML). The separate Software Engineering Track has its own estimates.

## How to Read This Plan

- **Prerequisites** list modules/lessons you should complete first.
- **Outcomes** describe what you will be able to do after the module.
- Each lesson has its own file under `modules/NN_name/lessons/`.
- Exercises, solutions, quizzes, and notebooks live inside the same module folder.

## Parallel Software Engineering Track

For software engineering role preparation, use the additional [Software Engineering Track](software_engineering/README.md). It builds on topics 01–08 from the supplied interview-topic list and adds:

- 09 System Design
- 10 Software Architecture
- 11 Frontend & Full Stack with React
- 12 DevOps, Docker, Kubernetes, Azure, AWS, and GCP
- 13 Scripting & Linux
- 14 Observability
- 15 Testing & Quality
- 16 Python Application Engineering
- 17 GenAI Application Engineering

The AI/ML curriculum below focuses on model foundations; the parallel track focuses on software delivery and production engineering. Both lead into the full-stack GenAI project briefs under `PROJECTS/`.

---

## Module 0 — Setup & Tooling
**Folder:** `modules/00_setup_and_tooling/`  
**Estimated time:** 3–5 hours  
**Prerequisites:** None (basic terminal familiarity).  
**What you can build after this:** A verified local AI dev environment on Apple Silicon that can run PyTorch on MPS, MLX, and Ollama.

### Lessons
1. `01_dev_environment.md` — Terminal, Homebrew basics, project layout, Python 3.12, Node 22, Git, Docker, VS Code/Cursor.
2. `02_python_envs_and_packages.md` — venv/uv, pip, requirements pinning, reproducibility, `.env` files.
3. `03_jupyter_and_vscode.md` — JupyterLab, notebooks vs scripts, kernels, VS Code Python/Jupyter extensions, debugging.
4. `04_pytorch_mps.md` — What PyTorch is, tensors on CPU vs MPS, verifying MPS, common pitfalls on Apple Silicon.
5. `05_mlx_and_ollama.md` — MLX for Apple Silicon, Ollama for local LLMs, pulling a small model, running a prompt.
6. `06_hugging_face_ecosystem.md` — Hugging Face Hub, models/datasets, tokens, caching, `transformers` and `datasets` libraries.
7. `07_how_to_read_papers_and_docs.md` — Reading ML papers (abstract→method→experiments), reading official docs, evaluating sources.
8. `08_verification_and_troubleshooting.md` — Running `env/verify.py`, interpreting failures, common macOS/MPS issues.

### Outcomes
- Create and activate a reproducible Python environment.
- Run PyTorch tensors on MPS and confirm GPU acceleration.
- Run a small LLM locally with Ollama.
- Download a Hugging Face model/dataset.
- Use a systematic approach to read papers and docs.

### Checkpoint
- Run `env/verify.py` end-to-end and fix any failures.
- Pull and chat with a small Ollama model; record the command and output.

---

## Module 1 — Python for AI
**Folder:** `modules/01_python_for_ai/`  
**Estimated time:** 8–12 hours  
**Prerequisites:** Module 0.  
**What you can build after this:** Data-loading and analysis scripts using NumPy/pandas with clean, vectorized code and basic visualizations.

### Lessons
1. `01_numpy_fundamentals.md` — Arrays, shapes, dtypes, indexing, slicing, broadcasting.
2. `02_vectorization_and_performance.md` — Why loops are slow, vectorized ops, timing, numerical stability basics.
3. `03_pandas_dataframes.md` — Series/DataFrame, loading CSV/JSON, selecting, filtering, groupby, joins.
4. `04_data_cleaning.md` — Missing values, duplicates, types, outliers, reproducible cleaning pipelines.
5. `05_exploratory_data_analysis.md` — Summary stats, distributions, correlations, asking good data questions.
6. `06_visualization_matplotlib.md` — Plot types, labeling, subplots, saving figures, plotting for ML diagnostics.

### Outcomes
- Manipulate numerical data efficiently with NumPy.
- Load, clean, and explore datasets with pandas.
- Create clear plots for data and model diagnostics.
- Write vectorized code and reason about performance.

### Checkpoint
- Mini-project: load a real CSV dataset, clean it, compute summary stats, and produce 3 diagnostic plots with a short written EDA report.

---

## Module 2 — Math Foundations
**Folder:** `modules/02_math_foundations/`  
**Estimated time:** 20–30 hours  
**Prerequisites:** Module 1 (NumPy).  
**What you can build after this:** From-scratch implementations of core math operations behind ML (dot products, gradient descent, probability calculations) with intuition for why they work.

### Lessons
1. `01_linear_algebra_vectors_matrices.md` — Scalars/vectors/matrices/tensors, operations, dot product, norms, geometric intuition.
2. `02_linear_algebra_eigen_svd.md` — Linear transforms, eigenvalues/eigenvectors, SVD, PCA intuition, conditioning.
3. `03_calculus_derivatives_gradients.md` — Derivatives, partial derivatives, gradients, Jacobian intuition.
4. `04_chain_rule_and_backprop_intuition.md` — Chain rule, computational graphs, gradient flow (manual backprop preview).
5. `05_probability.md` — Random variables, distributions (Bernoulli, Gaussian, categorical), expectation, variance, Bayes' rule.
6. `06_statistics.md` — Sampling, confidence intervals, hypothesis tests, correlation vs causation, common pitfalls.
7. `07_information_theory.md` — Entropy, cross-entropy, KL divergence, perplexity intuition, why cross-entropy is used for classification.
8. `08_optimization.md` — Loss surfaces, convexity, gradient descent variants, learning rate, local minima/saddles.

### Outcomes
- Perform and interpret vector/matrix operations used in ML.
- Compute derivatives and gradients by hand for simple functions.
- Apply Bayes' rule and reason about uncertainty.
- Explain entropy/cross-entropy and connect them to ML loss functions.
- Implement gradient descent from scratch.

### Checkpoint
- Mini-project: implement gradient descent to fit a line and a logistic curve from scratch (NumPy only); plot loss over time and explain the gradients.

---

## Module 3 — Classical ML
**Folder:** `modules/03_classical_ml/`  
**Estimated time:** 20–25 hours  
**Prerequisites:** Modules 1–2.  
**What you can build after this:** End-to-end classical ML pipelines (tabular data) with proper evaluation, tuning, and baseline models.

### Lessons
1. `01_ml_landscape.md` — Supervised/unsupervised/reinforcement learning, problem framing, train/val/test splits, data leakage.
2. `02_linear_regression.md` — Model, cost (MSE), closed-form vs gradient descent, assumptions, evaluation (RMSE/MAE/R²).
3. `03_logistic_regression.md` — Sigmoid, log loss, decision boundary, multiclass (softmax intro), calibration basics.
4. `04_trees_forests_boosting.md` — Decision trees, random forests, gradient boosting, XGBoost/LightGBM, feature importance.
5. `05_svm_knn_naive_bayes.md` — Margins and kernels (SVM), distance-based KNN, probabilistic Naive Bayes; when to use each.
6. `06_clustering.md` — K-means, hierarchical clustering, DBSCAN, choosing k, evaluating clusters.
7. `07_dimensionality_reduction.md` — PCA, t-SNE, UMAP; visualization vs feature reduction; leakage pitfalls.
8. `08_features_and_pipelines.md` — Feature engineering, scaling, encoding categoricals, sklearn Pipelines/ColumnTransformer.
9. `09_evaluation_and_validation.md` — Bias-variance, overfitting, regularization, cross-validation, metrics (accuracy, precision, recall, F1, ROC-AUC, PR-AUC, RMSE), class imbalance.
10. `10_hyperparameter_tuning_and_practical_ml.md` — Grid/random search, Bayesian intuition, experiment hygiene, model selection, error analysis.

### Outcomes
- Frame a real problem as an ML task.
- Train, evaluate, and compare classical models using scikit-learn.
- Build leak-free pipelines with preprocessing.
- Choose metrics appropriate to the problem and handle class imbalance.
- Diagnose overfitting/underfitting and tune models responsibly.

### Checkpoint
- Mini-project: build a complete tabular classification pipeline (EDA → baseline → tuned model → evaluation report) using a scikit-learn/UCI-style dataset.

---

## Module 4 — Deep Learning Fundamentals
**Folder:** `modules/04_deep_learning_fundamentals/`  
**Estimated time:** 25–35 hours  
**Prerequisites:** Modules 1–3 (especially gradients, cross-entropy, optimization).  
**What you can build after this:** Neural networks trained from scratch (NumPy) and in PyTorch on MPS, including CNNs and basic RNNs.

### Lessons
1. `01_perceptron_and_neural_networks.md` — Perceptron, MLPs, layers, weights/biases, forward pass.
2. `02_activations_and_loss_functions.md` — ReLU, sigmoid, tanh, softmax; MSE, cross-entropy; numerical stability.
3. `03_backpropagation_by_hand.md` — Computational graph, chain rule, manual gradient derivation for a small network.
4. `04_backprop_from_scratch_numpy.md` — Implement forward/backward passes and training loop in NumPy.
5. `05_optimizers.md` — SGD, momentum, RMSProp, Adam; learning rate schedules; weight decay.
6. `06_training_deep_networks.md` — Initialization, batch norm, dropout, gradient clipping, vanishing/exploding gradients.
7. `07_pytorch_fundamentals.md` — Tensors, autograd, nn.Module, loss functions, DataLoader, training/eval loops, saving models, MPS device.
8. `08_cnns.md` — Convolutions, pooling, receptive fields, LeNet-style network, image classification on a small dataset.
9. `09_rnns_lstm_gru.md` — Sequence modeling, RNN, LSTM, GRU, teacher forcing basics, limitations.
10. `10_training_diagnostics.md` — Learning curves, overfitting detection, debugging training, sanity checks, reproducibility.

### Outcomes
- Explain and implement backpropagation.
- Build and train neural networks in PyTorch on MPS.
- Train a CNN for image classification and an RNN/LSTM for a simple sequence task.
- Diagnose and fix common training failures.

### Checkpoint
- Mini-project: train a CNN on Fashion-MNIST (or CIFAR-10 subset) on MPS with proper train/val/test evaluation and a short error analysis.

---

## Module 5 — NLP Foundations
**Folder:** `modules/05_nlp_foundations/`  
**Estimated time:** 12–16 hours  
**Prerequisites:** Modules 1–4.  
**What you can build after this:** Text preprocessing pipelines, tokenizers, and simple embedding/language-model experiments.

### Lessons
1. `01_text_preprocessing.md` — Unicode, normalization, tokenization basics, stopwords, stemming/lemmatization, pitfalls.
2. `02_tokenization_bpe_wordpiece.md` — Subword tokenization, BPE, WordPiece, vocab, special tokens, tradeoffs.
3. `03_embeddings_word2vec_glove.md` — Distributional semantics, Word2Vec (skip-gram/CBOW), GloVe, similarity, limitations.
4. `04_language_modeling.md` — N-gram LMs, neural LMs, perplexity, next-token prediction.
5. `05_sequence_to_sequence.md` — Encoder-decoder architecture, teacher forcing, beam search basics.
6. `06_attention_mechanism.md` — Bahdanau/Luong attention intuition, alignment, attention weights, bridge to transformers.

### Outcomes
- Build a clean text preprocessing pipeline.
- Explain and use subword tokenization.
- Train/use word embeddings and reason about their geometry.
- Explain attention and why it helped sequence models.

### Checkpoint
- Mini-project: build a small text classifier using tokenization + embeddings (and compare to a bag-of-words baseline).

---

## Module 6 — Transformers & LLMs
**Folder:** `modules/06_transformers_and_llms/`  
**Estimated time:** 23–31 hours  
**Prerequisites:** Modules 2, 4, 5.  
**What you can build after this:** A working mini-GPT trained from scratch on a tiny corpus, and a solid mental model of how modern LLMs work.

### Lessons
1. `01_transformer_architecture.md` — The Transformer paper, encoder/decoder, high-level data flow.
2. `02_self_attention.md` — Queries/keys/values, scaled dot-product attention, masking, hand-worked example.
3. `03_multi_head_attention.md` — Multiple heads, concatenation/projection, what heads learn.
4. `04_positional_encodings_and_rope.md` — Why position matters, sinusoidal encodings, RoPE intuition.
5. `05_building_blocks.md` — LayerNorm, residuals, feed-forward networks, encoder vs decoder blocks.
6. `06_build_mini_gpt.md` — Build a decoder-only mini-GPT in PyTorch (char/token level), train on tiny text.
7. `07_pretraining_and_scaling.md` — Next-token pretraining, data, scaling laws (Chinchilla intuition), compute/cost reality.
8. `08_inference_and_sampling.md` — Context window, KV cache, greedy/temperature/top-k/top-p sampling, stop conditions.
9. `09_quantization_and_model_families.md` — Weights/precision, GGUF, 4-bit quantization, base vs instruct, open-weight families (Llama/Qwen/Gemma/Phi etc.), choosing models for 24GB Mac.
10. `10_limitations_hallucination_evaluation.md` — Hallucination, knowledge cutoff, prompt sensitivity, reasoning limits, how to evaluate.
11. `11_genai_core_concepts.md` — GenAI system overview; model, parameter, token, token ID, embedding, logits, context, chat templates, decoding (temperature/top-k/top-p), memory, prompting, RAG vs fine-tuning vs tools, multimodal systems, evaluation, safety, and hands-on practice labs.

### Outcomes
- Explain self-attention mathematically and intuitively.
- Implement a mini-GPT in PyTorch and train it on MPS/CPU.
- Explain pretraining, scaling, and inference-time tradeoffs.
- Choose and run an appropriate quantized local model.

### Checkpoint
- Mini-project: train mini-GPT on a small text corpus, generate samples, and analyze the effect of temperature/top-p.

---

## Module 7 — Working with LLMs Locally
**Folder:** `modules/07_working_with_llms_locally/`  
**Estimated time:** 8–12 hours  
**Prerequisites:** Modules 0, 6.  
**What you can build after this:** Local LLM-powered scripts/apps using Ollama, MLX-LM, and Hugging Face, with solid prompt engineering.

### Lessons
1. `01_ollama_basics.md` — Models, pulls, Modelfile, parameters, CLI and REST API, streaming.
2. `02_huggingface_transformers_local.md` — Loading models/tokenizers, generation, device placement (MPS/CPU), memory tips.
3. `03_mlx_lm.md` — MLX-LM for Apple Silicon, running quantized models, prompt format, performance tips.
4. `04_llama_cpp_and_gguf.md` — llama.cpp, GGUF format, quantization levels, when to use it.
5. `05_prompt_engineering.md` — Zero/few-shot, system prompts, chain-of-thought, structured output (JSON), prompt iteration.
6. `06_function_calling_and_tool_use.md` — Tool/function calling patterns, schemas, validation, safe execution basics.

### Outcomes
- Run and configure local models through multiple runtimes.
- Design prompts for reliability and structured outputs.
- Implement a simple tool-calling loop locally.

### Checkpoint
- Mini-project: build a local CLI assistant (Ollama or MLX-LM) that answers questions and can call 2–3 local tools (e.g., calculator, file search, weather-from-file mock).

---

## Module 8 — Fine-Tuning & Alignment
**Folder:** `modules/08_fine_tuning_and_alignment/`  
**Estimated time:** 16–22 hours  
**Prerequisites:** Modules 4, 6, 7.  
**What you can build after this:** A LoRA fine-tuned small LLM on your Mac, exported and served with Ollama.

### Lessons
1. `01_when_to_finetune.md` — Prompting vs RAG vs fine-tuning decision framework; data and cost considerations.
2. `02_dataset_preparation.md` — Instruction formats (chat templates), data quality, cleaning, train/val splits, leakage.
3. `03_full_finetuning_vs_peft.md` — Full fine-tuning, PEFT, adapters, LoRA/QLoRA concepts and math intuition.
4. `04_sft_supervised_finetuning.md` — SFT objective, masking, batching, practical tips for small models.
5. `05_preference_tuning_rlhf_dpo.md` — RLHF overview, reward models, PPO (high level), DPO intuition and when used.
6. `06_lora_with_mlx_lm.md` — Hands-on: LoRA fine-tune a small model with MLX-LM on Apple Silicon.
7. `07_evaluation_overfitting_forgetting.md` — Eval sets, regression tests, overfitting, catastrophic forgetting, merging adapters.
8. `08_export_to_gguf_and_ollama.md` — Fusing adapters, converting/exporting to GGUF, creating an Ollama Modelfile, serving.

### Outcomes
- Decide when fine-tuning is appropriate.
- Prepare a clean instruction dataset.
- Fine-tune a small model with LoRA on M5.
- Evaluate for quality, overfitting, and forgetting.
- Export and serve the model locally.

### Checkpoint
- Mini-project: fine-tune a 1B–3B model on a small instruction dataset with MLX-LM, evaluate before/after, and serve via Ollama.

---

## Module 9 — RAG & Vector Search
**Folder:** `modules/09_rag_and_vector_search/`  
**Estimated time:** 12–16 hours  
**Prerequisites:** Modules 1, 5, 7.  
**What you can build after this:** A local RAG chatbot that answers questions over your own documents using embeddings + pgvector.

### Lessons
1. `01_rag_fundamentals.md` — What RAG is, why it helps, architecture, when not to use it.
2. `02_embeddings_models.md` — Sentence/document embeddings, similarity metrics, choosing local embedding models.
3. `03_chunking_strategies.md` — Chunk size/overlap, structure-aware chunking, metadata, tradeoffs.
4. `04_vector_databases.md` — FAISS, Chroma, pgvector (PostgreSQL); indexing, persistence, local setup.
5. `05_retrieval_hybrid_reranking.md` — Dense vs sparse (BM25) retrieval, hybrid search, reranking, top-k tuning.
6. `06_rag_evaluation.md` — Faithfulness, relevance, context precision/recall, golden sets, failure analysis.
7. `07_build_local_rag_app.md` — End-to-end local RAG app (ingest → embed → store → retrieve → generate → cite).

### Outcomes
- Build a full RAG pipeline locally.
- Choose chunking/retrieval strategies based on tradeoffs.
- Use pgvector with PostgreSQL.
- Evaluate RAG quality and debug failures.

### Checkpoint
- Mini-project: RAG chatbot over a folder of Markdown/PDF docs with citations and a small evaluation set.

---

## Module 10 — Agents & Tool Use
**Folder:** `modules/10_agents_and_tool_use/`  
**Estimated time:** 10–14 hours  
**Prerequisites:** Modules 7, 9.  
**What you can build after this:** A small tool-using agent with explicit control flow, memory, and guardrails.

### Lessons
1. `01_what_are_agents.md` — Agent definition, autonomy spectrum, when agents are (and aren't) appropriate.
2. `02_react_and_planning.md` — ReAct pattern, planning/execution loops, task decomposition.
3. `03_tool_calling_deep_dive.md` — Schemas, validation, tool errors, idempotency, least privilege.
4. `04_memory_and_state.md` — Short-term vs long-term memory, state machines, conversation/context management.
5. `05_mcp_model_context_protocol.md` — MCP concepts, servers/tools/resources, local MCP usage patterns.
6. `06_workflows_langgraph_and_framework_free.md` — Building multi-step workflows; framework-free implementation and a small LangGraph example.
7. `07_reliability_and_failure_modes.md` — Loops, hallucinated tool calls, prompt injection via tools, observability, human-in-the-loop.
8. `08_genai_harness_traceability_and_evaluation.md` — Harness responsibilities, agent/tool/MCP boundaries, useful GenAI tools, memory lifecycle and token budgets, end-to-end traces, evaluation of answers and trajectories, with hands-on practices.

### Outcomes
- Design an agent with bounded autonomy.
- Implement a ReAct-style loop with real tools.
- Understand MCP and how tools are exposed.
- Handle agent failures safely.

### Checkpoint
- Mini-project: build a local "research & summarize" agent that can search local files, read docs, and produce a cited summary with step limits.

---

## Module 11 — Evaluation & Observability
**Folder:** `modules/11_evaluation_and_observability/`  
**Estimated time:** 8–12 hours  
**Prerequisites:** Modules 3, 7, 9, 10.  
**What you can build after this:** An evaluation harness for LLM features with regression tests and basic observability.

### Lessons
1. `01_why_evaluation_matters.md` — Why "it seems good" fails, eval-driven development, offline vs online eval.
2. `02_benchmarks_and_their_limits.md` — Common benchmarks, contamination, what benchmarks do/don't tell you.
3. `03_building_test_sets.md` — Golden sets, edge cases, adversarial cases, labeling guidelines.
4. `04_llm_as_judge.md` — LLM-as-judge patterns, rubrics, biases, calibrating with human review.
5. `05_regression_testing_and_versioning.md` — Prompt/version tracking, snapshots, CI-style eval runs.
6. `06_observability_cost_latency.md` — Logging traces, token/cost/latency tracking, debugging production-like issues.

### Outcomes
- Design meaningful evals for ML and LLM systems.
- Build a small regression test suite for prompts/RAG/agents.
- Instrument an LLM app for basic observability.

### Checkpoint
- Mini-project: create an evaluation suite for the Module 9 RAG app (golden questions, scoring rubric, automated run script).

---

## Module 12 — Safety, Guardrails & Responsible AI
**Folder:** `modules/12_safety_guardrails_and_responsible_ai/`  
**Estimated time:** 10–14 hours  
**Prerequisites:** Modules 7, 9, 10, 11.  
**What you can build after this:** A guarded LLM API with input/output filtering, prompt-injection defenses, and a red-team checklist.

### Lessons
1. `01_responsible_ai_foundations.md` — Harms, bias, fairness, privacy, transparency, model cards, licensing.
2. `02_alignment_and_safety_training.md` — What alignment means, SFT/RLHF/DPO at a high level, system prompts vs training.
3. `03_input_output_filtering.md` — Validation, PII detection basics, content filtering, refusal handling.
4. `04_guardrails_and_classifiers.md` — Rule-based guardrails, classifier-based guards (Llama Guard concept), layered defenses.
5. `05_prompt_injection_and_jailbreaks_defensive.md` — Threat model, prompt injection patterns, data exfiltration risks, defensive mitigations (no attack recipes).
6. `06_red_teaming_methodology.md` — Structured red-teaming, test plans, severity rating, documenting findings.
7. `07_building_a_guardrail_layer.md` — Implement a guardrail wrapper around a local model (input checks, output checks, logging).

### Outcomes
- Reason about AI risks and mitigations.
- Build layered guardrails for an LLM application.
- Design and run a basic red-team evaluation.

### Checkpoint
- Mini-project: wrap a local LLM in a guardrail layer with input validation, output filtering, and a red-team test report.

---

## Module 13 — Generative AI Beyond Text
**Folder:** `modules/13_generative_ai_beyond_text/`  
**Estimated time:** 10–14 hours  
**Prerequisites:** Modules 4, 6, 7.  
**What you can build after this:** Small local demos for image generation/understanding and speech-to-text.

### Lessons
1. `01_generative_models_overview.md` — Generative vs discriminative, modalities, evaluation challenges.
2. `02_vaes.md` — Autoencoders, VAEs, latent space, reconstruction vs KL tradeoff (intuition + small demo).
3. `03_gans.md` — Generator/discriminator, training dynamics, mode collapse, where GANs are still used.
4. `04_diffusion_models.md` — Forward/reverse process intuition, denoising, guidance, Stable Diffusion ecosystem (small local demo).
5. `05_multimodal_and_vision_language.md` — Vision-language models, image captioning/VQA concepts, small local demo.
6. `06_speech_and_audio.md` — ASR basics, Whisper, running Whisper locally on Mac, practical considerations.

### Outcomes
- Explain VAEs, GANs, and diffusion models at a conceptual level.
- Run a small local image or multimodal demo (within 24GB constraints).
- Run local speech-to-text with Whisper.

### Checkpoint
- Mini-project: build a local "audio note → transcript → summary" pipeline using Whisper + a local LLM.

---

## Module 14 — MLOps & Deployment
**Folder:** `modules/14_mlops_and_deployment/`  
**Estimated time:** 12–16 hours  
**Prerequisites:** Modules 3, 4, 7, 11.  
**What you can build after this:** A containerized local LLM/ML service with tracking, basic monitoring, and CI checks.

### Lessons
1. `01_mlops_fundamentals.md` — ML lifecycle, reproducibility, environments, data/model versioning concepts.
2. `02_experiment_tracking_mlflow.md` — MLflow basics, logging params/metrics/artifacts, comparing runs.
3. `03_model_serving_fastapi.md` — Serving patterns, FastAPI endpoints, request/response schemas, streaming.
4. `04_docker_for_ml.md` — Docker basics for ML apps, images, volumes, running the local service.
5. `05_batching_caching_monitoring.md` — Batching, caching, latency/throughput, logging, health checks.
6. `06_ci_for_ml.md` — Basic CI checks: lint, tests, eval smoke tests, data/schema validation.
7. `07_deploying_local_llm_service.md` — Put it together: deploy a local LLM-backed API with Docker and a simple client.

### Outcomes
- Track experiments reproducibly.
- Serve a model/LLM behind a clean API.
- Containerize and run the service locally.
- Add basic monitoring and CI checks.

### Checkpoint
- Mini-project: package the guarded LLM API as a Dockerized FastAPI service with health checks and an eval smoke test.

---

## Module 15 — Capstone Projects
**Folder:** `modules/15_capstone_projects/`  
**Estimated time:** 30–50 hours  
**Prerequisites:** All prior modules.  
**What you can build after this:** A portfolio of end-to-end AI systems demonstrating ML, LLMs, fine-tuning, RAG, and safety.

### Projects
1. `01_classical_ml_end_to_end.md` — Full tabular ML project: problem framing, EDA, baseline, feature pipeline, tuned model, evaluation, error analysis, model card.
2. `02_build_and_train_mini_gpt.md` — Build/train a mini-GPT from scratch in PyTorch, evaluate perplexity, sample text, document design choices.
3. `03_finetune_llm_lora_ollama.md` — Fine-tune a small LLM with LoRA (MLX-LM), evaluate before/after, export to GGUF, serve with Ollama.
4. `04_local_rag_chatbot_pgvector.md` — Local RAG chatbot over personal documents using PostgreSQL+pgvector, citations, eval set.
5. `05_guarded_llm_api_eval_suite.md` — FastAPI LLM service with guardrails (input/output), red-team tests, eval suite, Docker, README.

### Outcomes
- Integrate skills across the full stack: data, modeling, LLMs, retrieval, safety, deployment.
- Produce portfolio-ready projects with clear documentation.
- Make and justify engineering tradeoffs.

### Capstone Completion Criteria
Each project must include:
- Problem statement and constraints
- Setup/run instructions
- Working code
- Evaluation results
- Limitations and next steps
- A short "what I learned" write-up

---

## End-of-Roadmap Deliverables

After Module 15, the repo will also contain:

- `GLOSSARY.md` — alphabetical, every keyword used anywhere, one-line definition + first-taught module.
- `CHEATSHEETS/` — quick references (NumPy/pandas, ML metrics, PyTorch, transformers, prompting, RAG, eval, safety, CLI commands).
- `PROJECTS/` — project index and templates.
- `INTERVIEW_PREP.md` — conceptual, coding, system-design, and behavioral questions for AI/ML roles.

## Quality Gates (applied throughout)

- No forward references without definition/link.
- Every term defined at first use and in glossary.
- Every concept has an example; every math has a numeric example and code.
- Code runnable on MacBook Air M5 24GB (MPS/CPU), small models/datasets.
- No TODOs/placeholders. No invented citations.

## Suggested Weekly Pacing (example)

- **Weeks 1–2:** Module 0–1
- **Weeks 3–6:** Module 2
- **Weeks 7–10:** Module 3
- **Weeks 11–15:** Module 4
- **Weeks 16–17:** Module 5
- **Weeks 18–22:** Module 6
- **Weeks 23–24:** Module 7
- **Weeks 25–28:** Module 8
- **Weeks 29–31:** Module 9
- **Weeks 32–33:** Module 10
- **Weeks 34–35:** Module 11
- **Weeks 36–37:** Module 12
- **Weeks 38–39:** Module 13
- **Weeks 40–41:** Module 14
- **Weeks 42–52:** Module 15 capstones

Adjust freely. The sequence matters more than the calendar.
