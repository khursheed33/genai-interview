# AI/ML Interview Preparation

See the parallel [Software Engineering Track](software_engineering/README.md) for system design, architecture, React/TypeScript, Python services, cloud, testing, and observability practice.

## Conceptual

- Explain overfitting, underfitting, bias, and variance with a diagnostic curve.
- Why is data leakage harmful, and where can it enter a pipeline?
- Derive and compare MSE, cross-entropy, precision, recall, F1, and ROC-AUC.
- Explain backpropagation from the chain rule.
- Compare RNN, CNN, and Transformer inductive biases.
- Why does scaled dot-product attention include a square-root scaling factor?
- Explain pretraining, fine-tuning, instruction tuning, and preference alignment.
- Compare RAG with parametric model knowledge.
- Explain data poisoning and indirect prompt injection.

## Coding

- Implement dot product and matrix-vector multiplication in NumPy.
- Implement a train/validation/test split without leakage.
- Implement a scikit-learn preprocessing and model pipeline.
- Implement a small PyTorch training loop with evaluation mode.
- Implement minibatch attention or a tiny GPT forward pass.
- Implement cosine similarity for normalized embeddings.
- Implement a bounded retry and health check for a service.
- Use an exit code to make a CI smoke test fail reliably.

## System design

- Design a local RAG system over private documents.
- Design an LLM API with guardrails, caching, monitoring, and rate limits.
- Design an offline model registry and experiment comparison flow.
- Design a fraud or tabular-classification pipeline with class imbalance.
- Design evaluation for a generative assistant and set rollout gates.
- Design a data-source-change detector and retraining trigger.

## Behavioral

- Describe a project where you diagnosed an unexpected model failure.
- Explain a tradeoff you made under memory or latency constraints.
- Give an example of communicating uncertainty to a nontechnical stakeholder.
- Explain how you handle unsafe or ambiguous requirements.
- Describe how you use reproducible evidence instead of only intuition.

## Software engineering practice prompts

- Design a URL shortener and estimate peak requests, storage, and cache needs.
- Explain how you would split a modular monolith, and what evidence would justify microservices.
- Trace a React form submission through a typed Python API to a database transaction.
- Compare Docker Compose, a managed container service, and Kubernetes for a small team.
- Define an SLI/SLO for an API and explain how you would debug a P95 latency regression.
- Design unit, integration, contract, and end-to-end tests for a feature.
- Explain how an LLM/RAG feature should enforce authorization, validate output, and preserve citations.
- Review a deployment failure and describe rollback, schema compatibility, and post-incident follow-up.
