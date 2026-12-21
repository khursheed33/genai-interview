# Module 8 Solutions — Fine-Tuning & Alignment

## 1) Choose the approach

- (a) **RAG (+ prompt engineering)**. Policies change weekly, so the model needs fresh external knowledge at inference time.
- (b) **Fine-tuning (+ prompt engineering)**, if you have good labeled examples. Fine-tuning helps enforce consistent schema/style; prompts still define the contract.
- (c) **Fine-tuning (+ prompt engineering)**. Tone/brevity is a stable behavior and 1,500 reviewed examples is a reasonable starting dataset.

## 2) Break-even calculation

- Baseline tokens/request = 1200 + 100 = 1300
- Baseline monthly cost = 50,000 * (1300/1000) * 0.001 = 50,000 * 1.3 * 0.001 = **$65.00**
- Fine-tuned tokens/request = 300 + 100 = 400
- Fine-tuned monthly cost = 50,000 * (400/1000) * 0.001 = 50,000 * 0.4 * 0.001 = **$20.00**
- Monthly savings = $65.00 - $20.00 = $45.00
- Break-even = $300 / $45.00 = **6.67 months** (about 6 months 20 days)

## 3) Dataset cleaning

- **Record A**: fix or remove. Likely label noise (password reset is not billing).
- **Record B**: investigate and resolve conflict with A. Duplicate/conflicting label; keep only the correct one after review.
- **Record C**: remove. Empty input is invalid.
- **Record D**: keep. Valid and consistent.

## 4) Leakage-safe split

- Split by **customer ID** (group split), not by random row. All logs from one customer go to train or validation, not both.
- Also dedupe near-duplicates and template-copied messages before split.
- Checks: no customer ID overlap, no exact-text overlap, and similar label distribution across splits.
- If time-based behavior exists, consider a time split as an additional test.

## 5) LoRA parameter count

- Full matrix = $d_{in} * d_{out} = 1024 * 1024 = 1,048,576$.
- LoRA params = $r(d_{in}+d_{out}) = 4(1024+1024) = 4(2048) = 8,192$.
- Percent = $8192 / 1,048,576 * 100 = 0.78125\%$.

## 6) LoRA forward delta

- $Ax = \begin{bmatrix}1&0\\0&1\end{bmatrix}\begin{bmatrix}2\\3\end{bmatrix} = \begin{bmatrix}2\\3\end{bmatrix}$.
- $BAx = \begin{bmatrix}1&0\\0&1\end{bmatrix}\begin{bmatrix}2\\3\end{bmatrix} = \begin{bmatrix}2\\3\end{bmatrix}$.
- Scaled delta = $\frac{\alpha}{r}BAx = \frac{4}{2}\begin{bmatrix}2\\3\end{bmatrix} = 2\begin{bmatrix}2\\3\end{bmatrix} = \begin{bmatrix}4\\6\end{bmatrix}$.

## 7) SFT masking

- Labels: `[-100, -100, -100, -100, -100, -100, "Hello", "<eos>"]` (or token IDs for the last two and `-100` elsewhere).
- Masking the prompt focuses loss on the assistant response, preventing the model from wasting capacity learning to copy prompt tokens and reducing unwanted behavior drift.

## 8) Cross-entropy intuition

- $L = -\log(0.7) = 0.3567$ (natural log).
- If probability becomes 0.1, $L = -\log(0.1) = 2.3026$, which is much worse. Lower probability on the correct token means higher loss.

## 9) DPO margin

- Margin = $\beta[(\log P_\theta(y_w)-\log P_{ref}(y_w)) - (\log P_\theta(y_l)-\log P_{ref}(y_l))]$
- = $1 * [(\log 0.4 - \log 0.2) - (\log 0.2 - \log 0.2)]$
- = $[\log(2) - 0] = 0.6931$.
- Positive margin means the policy prefers the chosen response more than the rejected one relative to the reference: **good direction**.

## 10) DPO numeric comparison

- Case 1 margin = $\log(0.5/0.2) - \log(0.1/0.2)=\log(2.5)-\log(0.5)=0.9163 - (-0.6931)=1.6094$.
  - Loss = $-\log(\sigma(1.6094)) = -\log(0.8337)=0.1819$.
- Case 2 margin = $\log(0.1/0.2) - \log(0.5/0.2)=\log(0.5)-\log(2.5)=-0.6931 - 0.9163 = -1.6094$.
  - Loss = $-\log(\sigma(-1.6094)) = -\log(0.1663)=1.7940$.
- **Case 1 has lower loss**.

## 11) Overfitting or forgetting?

- Problems: **catastrophic forgetting** (general score dropped 90% -> 70%) and **overfitting** (train loss down, validation loss up after epoch 2).
- Fixes (any two): stop earlier (epoch 2), lower learning rate, add/mix general instruction data, reduce LoRA rank or training steps, increase validation/regression checks.

## 12) Eval gate design

Example gate:
- Task metric: JSON schema-valid routing accuracy on 100 held-out tickets. Accept if >= 90% and >= +10 points over baseline.
- Regression metric: general instruction-following score on 50 fixed prompts. Accept only if drop <= 2 points.
- Rollback condition: if post-deploy schema validity falls below 95% over a day-1 audit batch or regression complaints spike, roll back to previous model tag.

## 13) MLX-LM workflow order

1. Prepare data
2. Choose base model
3. Train LoRA adapter
4. Evaluate
5. Fuse/export

## 14) Modelfile

```text
FROM ./support-bot-q4_k_m.gguf
PARAMETER temperature 0.1
SYSTEM """You are a support ticket classifier. Reply with JSON only."""
```

## 15) Quantization tradeoff

- **FP16 GGUF**: larger size, higher memory use, usually best quality/closest to fused model; slower or less feasible on small machines. Choose when quality matters most and hardware can handle it.
- **Q4_K_M GGUF**: much smaller and faster/lower memory, better for local 24 GB Mac deployment; small quality risk (especially reasoning/format edge cases). Choose for local serving.
- Post-quantization check: run the same fixed eval set on FP16/fused and Q4 outputs and compare task accuracy/schema validity (or spot-check exact regressions).

All answers are consistent with the offline notebooks and lesson formulas.