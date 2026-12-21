# My AI/ML Engineering Roadmap

**Current Focus:** Phase 1 — NumPy & Pandas fundamentals
**Environment:** Mac (Apple Silicon) + VS Code / Jupyter

---

## Phase 1: Python & Core Data Stack (Browser-Friendly)
*Can run completely inside JupyterLite (Pyodide) or VS Code.*
- [ ] **NumPy:** Arrays, shapes, broadcasting, mean/median/std, slicing
- [ ] **Pandas:** DataFrames, filtering, `groupby`, handling missing values, merging
- [ ] **Data Visualization:** Matplotlib basics, Seaborn plots (histograms, scatter, heatmaps)
- [ ] **SciPy Basics:** Basic probability distributions, descriptive stats, correlation

## Phase 2: Classical Machine Learning (Browser-Friendly)
*Can run completely inside JupyterLite (Pyodide) or VS Code.*
- [ ] **ML Workflow:** Train/test split, cross-validation, data leakage prevention
- [ ] **Preprocessing:** Scaling (`StandardScaler`), encoding (`OneHotEncoder`), Pipelines
- [ ] **Supervised Learning:** Linear/Logistic Regression, Decision Trees, Random Forests
- [ ] **Evaluation Metrics:** Accuracy, Precision, Recall, F1, ROC-AUC, RMSE, MAE
- [ ] **Mini-Project:** End-to-end tabular prediction using Scikit-Learn

## Phase 3: Gradient Boosting & Tabular Mastery (Local Mac / VS Code)
*Requires local environment (`uv pip install -r env/requirements.txt`).*
- [ ] **XGBoost & LightGBM:** Training, early stopping, feature importance
- [ ] **Imbalanced Data:** `imbalanced-learn` (SMOTE, class weights)
- [ ] **Hyperparameter Tuning:** GridSearch / RandomizedSearch

## Phase 4: Deep Learning with PyTorch (Local Mac / VS Code)
*Uses Apple Silicon MPS acceleration (`torch.device("mps")`).*
- [ ] **Tensors & Autograd:** Tensor operations, gradients, backpropagation basics
- [ ] **Neural Networks:** `nn.Module`, loss functions, optimizers (Adam), training loop
- [ ] **Computer Vision Basics:** `torchvision`, CNNs, transfer learning
- [ ] **Mini-Project:** Train a classifier on a small dataset using PyTorch

## Phase 5: Hugging Face & Transformers (Local Mac / VS Code)
*Note: Does not run in Pyodide; use local VS Code or Google Colab.*
- [ ] **Datasets & Tokenizers:** Loading datasets (`imdb`), text tokenization
- [ ] **Inference Pipelines:** Sentiment analysis, summarization, embeddings
- [ ] **Sentence Transformers:** Generating text embeddings & cosine similarity
- [ ] **Fine-Tuning Basics:** `accelerate`, `safetensors`, `evaluate`

## Phase 6: Local LLMs, RAG & Vector Search (Local Mac / VS Code)
- [ ] **Apple Silicon Local LLMs:** Running models locally with `mlx` & `mlx-lm`
- [ ] **Vector Databases:** `faiss-cpu` and `chromadb` (or `pgvector` + `psycopg`)
- [ ] **Document Processing:** Loading PDFs with `pypdf`, chunking text
- [ ] **Mini-Project:** Build a basic Q&A RAG pipeline over a PDF

## Phase 7: Serving, MLOps & Engineering (Local Mac / VS Code)
- [ ] **API Serving:** Wrap a model in `FastAPI` + `uvicorn` + `pydantic`
- [ ] **Experiment Tracking:** Logging runs, metrics, and models with `MLflow`
- [ ] **Code Quality:** Unit testing with `pytest`, linting/formatting with `ruff`