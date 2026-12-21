# Module 8 Exercises — Fine-Tuning & Alignment

Use the lessons and notebooks in this module. Most questions can be answered with offline math or by running the local notebooks.

## Part A — Decision and data (Lessons 01-02)

1. 🟢 **Choose the approach**  
   For each case, choose prompt engineering, RAG, fine-tuning, or a combination. Give one sentence why.
   - (a) A chatbot must answer using company HR policies updated every week.
   - (b) A model must output a strict JSON schema for support-ticket routing.
   - (c) A model needs better tone and brevity for customer emails, and you have 1,500 reviewed examples.

2. 🟡 **Break-even calculation**  
   You serve 50,000 requests/month. Baseline prompts average 1,200 tokens input and 100 output. After fine-tuning, prompts average 300 input and 100 output. Price is $0.001 per 1k tokens. One-time fine-tuning/training cost is $300.
   - Compute baseline monthly cost.
   - Compute fine-tuned monthly cost.
   - Compute break-even months.

3. 🟡 **Dataset cleaning**  
   Given these records, which should be removed or fixed before SFT? Explain.
   - Record A: user "Reset my password", assistant "billing"
   - Record B: user "Reset my password", assistant "account_access" (duplicate user, different label)
   - Record C: user "", assistant "bug"
   - Record D: user "Need invoice", assistant "billing"

4. 🔴 **Leakage-safe split**  
   You have 5,000 chat logs from 200 customers (some customers appear many times). Design a train/validation split strategy that avoids leakage. What would you split by, and what would you check?

## Part B — LoRA and SFT math (Lessons 03-04)

5. 🟢 **LoRA parameter count**  
   A weight matrix has $d_{in}=1024$, $d_{out}=1024$, LoRA rank $r=4$.
   - How many parameters in the full matrix?
   - How many trainable LoRA parameters ($A$ and $B$)?
   - What percent is LoRA of the full matrix?

6. 🟡 **LoRA forward delta**  
   For one adapted matrix, $y = Wx + \frac{\alpha}{r}BAx$. Let $r=2$, $\alpha=4$, $A=\begin{bmatrix}1&0\\0&1\end{bmatrix}$, $B=\begin{bmatrix}1&0\\0&1\end{bmatrix}$, $x=\begin{bmatrix}2\\3\end{bmatrix}$.
   - Compute $Ax$.
   - Compute $BAx$.
   - Compute the scaled delta $\frac{\alpha}{r}BAx$.

7. 🟡 **SFT masking**  
   A tokenized example is:
   `["<bos>", "User", ":", "Hi", "Assistant", ":", "Hello", "<eos>"]`
   You want loss only on the assistant response (`"Hello"`, `"<eos>"`).
   - Write the label list using `-100` for masked positions.
   - Why is masking the prompt useful?

8. 🔴 **Cross-entropy intuition**  
   At the answer position, the model assigns probability 0.7 to the correct token.
   - Compute the cross-entropy loss $-\log(p)$ (use natural log).
   - What happens to loss if probability becomes 0.1?

## Part C — Preference tuning and evaluation (Lessons 05-07)

9. 🟢 **DPO margin**  
   With equal reference probabilities $P_{ref}(y_w)=P_{ref}(y_l)=0.2$, policy gives $P_\theta(y_w)=0.4$, $P_\theta(y_l)=0.2$, $\beta=1$.
   - Compute the DPO margin (the value inside the sigmoid).
   - Is this update direction good or bad?

10. 🟡 **DPO numeric comparison**  
    Use the formula from Lesson 05 (natural logs). Which case has lower DPO loss?
    - Case 1: $P_\theta(y_w)=0.5, P_\theta(y_l)=0.1, P_{ref}(y_w)=0.2, P_{ref}(y_l)=0.2, \beta=1$
    - Case 2: $P_\theta(y_w)=0.1, P_\theta(y_l)=0.5, P_{ref}(y_w)=0.2, P_{ref}(y_l)=0.2, \beta=1$

11. 🟡 **Overfitting or forgetting?**  
    A fine-tuned model shows:
    - Task accuracy: 60% -> 85%
    - General instruction score: 90% -> 70%
    - Train loss down, validation loss up after epoch 2
    Identify the problems and propose two fixes.

12. 🔴 **Eval gate design**  
    You are shipping a support-bot fine-tune. Define a release gate with:
    - one task metric,
    - one regression metric,
    - numeric acceptance thresholds,
    - a rollback condition.

## Part D — Workflow and export (Lessons 06, 08)

13. 🟢 **MLX-LM workflow order**  
    Put these steps in order: evaluate, prepare data, fuse/export, train LoRA adapter, choose base model.

14. 🟡 **Modelfile**  
    Write an Ollama Modelfile for a local GGUF file named `support-bot-q4_k_m.gguf` with temperature 0.1 and a system prompt that forces JSON-only replies.

15. 🔴 **Quantization tradeoff**  
    You can export the same fused model as FP16 GGUF or Q4_K_M GGUF. Compare them in terms of size, speed/memory, quality risk, and when you would choose each. Include one post-quantization check you would run.
