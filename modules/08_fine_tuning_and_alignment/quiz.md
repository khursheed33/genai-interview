# Module 8 Quiz — Fine-Tuning & Alignment

Answer the questions, then check the key at the end.

**1. When is RAG usually a better first choice than fine-tuning?**  
A. When you need a smaller prompt  
B. When answers depend on fresh or private documents  
C. When you want to change model weights permanently  
D. When you have no evaluation data

**2. What is the main purpose of a train/validation split in fine-tuning data?**  
A. To increase dataset size  
B. To measure generalization on unseen examples  
C. To make training faster  
D. To avoid tokenization

**3. What is data leakage?**  
A. Model weights being copied  
B. Validation/test information influencing training or tuning  
C. Using too much GPU memory  
D. Saving data in JSONL format

**4. In LoRA, what does rank `r` mainly control?**  
A. The base model vocabulary size  
B. The size/capacity of adapter matrices  
C. The number of dataset rows  
D. The tokenizer speed

**5. For a frozen matrix $W \in \mathbb{R}^{d_{out}\times d_{in}}$, LoRA adds which update?**  
A. $W + AB$ where $A,B$ are scalars  
B. $W + \frac{\alpha}{r}BA$  
C. $W \cdot \alpha r$  
D. $B + A$ only

**6. What is a key benefit of QLoRA?**  
A. It removes the need for data  
B. It trains adapters on a quantized base model to reduce memory  
C. It guarantees no overfitting  
D. It replaces evaluation

**7. In SFT, why are prompt tokens often masked with `-100` labels?**  
A. To make the sequence longer  
B. So loss focuses on learning the response tokens  
C. To disable the tokenizer  
D. To speed up downloads

**8. Which loss is standard for token-level SFT in causal LMs?**  
A. Mean squared error on token IDs  
B. Cross-entropy loss on next-token predictions  
C. Hinge loss on sentences  
D. KL divergence only

**9. Preference tuning data usually contains:**  
A. Only unlabeled text  
B. A prompt with a preferred and a rejected response  
C. Only model weights  
D. Only system prompts

**10. What does the reference model do in DPO?**  
A. Provides a baseline to limit drift while optimizing preferences  
B. Stores the dataset labels  
C. Converts models to GGUF  
D. Replaces the tokenizer

**11. Which statement about RLHF is most accurate?**  
A. It never uses human feedback  
B. It commonly trains a reward model then optimizes a policy with RL (often PPO)  
C. It is identical to deduplication  
D. It only works on CPUs

**12. What is catastrophic forgetting?**  
A. Forgetting to save a file  
B. A fine-tuned model losing previously learned general capabilities  
C. A model running out of context window  
D. A tokenizer dropping punctuation

**13. Which evaluation practice is best before export?**  
A. Only check training loss  
B. Compare before/after on task and regression sets  
C. Test one prompt once  
D. Skip evaluation if loss decreased

**14. Why fuse a LoRA adapter before some export/deployment paths?**  
A. To increase dataset size  
B. To merge deltas into base weights for a standalone deployable model  
C. To remove the need for quantization  
D. To change the tokenizer vocabulary

**15. What does an Ollama Modelfile typically define?**  
A. GPU driver versions only  
B. Base model/file, parameters, and system/template settings  
C. Python package versions  
D. Training dataset labels

---

## Answer Key

1. **B** — RAG is for fresh/private/external knowledge.
2. **B** — Validation measures performance on unseen data.
3. **B** — Leakage contaminates evaluation with training/tuning information.
4. **B** — Rank controls adapter width/capacity and parameter count.
5. **B** — LoRA uses a low-rank scaled update $\frac{\alpha}{r}BA$.
6. **B** — QLoRA combines quantized base weights with trainable adapters.
7. **B** — Masking keeps loss on response tokens.
8. **B** — Causal SFT uses next-token cross-entropy.
9. **B** — Preference tuning compares chosen vs rejected responses.
10. **A** — The reference anchors the policy.
11. **B** — RLHF uses reward modeling plus RL optimization (often PPO).
12. **B** — The model regresses on earlier capabilities.
13. **B** — Task + regression checks catch overfitting/forgetting.
14. **B** — Fusion produces merged weights.
15. **B** — Modelfile configures how Ollama runs the model.
