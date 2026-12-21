# Module 6 Quiz — Transformers & LLMs

**Instructions:** Answer each question by choosing the best option (A-D). Then check the answer key at the end.

---

### 1. What is the main architectural innovation of the original Transformer?
A) Convolutional kernels for images  
B) Attention-based sequence modeling without recurrence as the core mechanism  
C) Decision trees for token routing  
D) A larger vocabulary only

### 2. In a decoder-only Transformer, what does a causal mask do?
A) Hides padding tokens only  
B) Prevents a token from attending to future tokens  
C) Forces all attention weights to be equal  
D) Removes the need for positional encodings

### 3. In scaled dot-product attention, why are scores divided by $\sqrt{d_k}$?
A) To make the output a probability distribution  
B) To reduce the effect of large dot products as dimension grows  
C) To convert vectors into integers  
D) To remove the need for softmax

### 4. Which statement about Q, K, and V is correct?
A) Q and K contain output content; V is only a mask  
B) Q is what a token looks for, K is what a token offers for matching, V is the information mixed by attention weights  
C) Q, K, and V must always be identical to the input  
D) V is used only in encoder-only models

### 5. What is the usual purpose of multi-head attention?
A) To reduce the sequence length  
B) To let the model learn multiple attention patterns in parallel  
C) To replace the feed-forward network  
D) To avoid using matrix multiplications

### 6. If $d_{model}=64$ and there are 8 heads, what is the per-head dimension (assuming equal split)?
A) 4  
B) 8  
C) 16  
D) 64

### 7. Why do Transformers need positional encodings or RoPE?
A) Because attention alone is order-agnostic  
B) Because embeddings cannot be learned  
C) Because softmax requires positions  
D) Because token IDs are continuous values

### 8. What is a key difference between sinusoidal positional encoding and RoPE?
A) Sinusoidal encoding is learned; RoPE is fixed random noise  
B) Sinusoidal encoding is added as absolute position vectors; RoPE rotates Q/K based on position  
C) RoPE is only used in CNNs  
D) Sinusoidal encoding removes the need for attention

### 9. What does a residual connection do in a Transformer block?
A) Adds the input of a sublayer to its output  
B) Normalizes activations to mean 0  
C) Converts logits to probabilities  
D) Deletes low-attention tokens

### 10. What is the main role of the feed-forward network (FFN) in a Transformer block?
A) To compute attention weights between tokens  
B) To apply a per-token nonlinear transformation after attention mixing  
C) To store the KV cache  
D) To tokenize the input text

### 11. During mini-GPT training, why are targets shifted by one token?
A) To reduce vocabulary size  
B) Because the task is next-token prediction for each position  
C) To make the loss always zero  
D) To avoid using embeddings

### 12. Which statement about pretraining is most accurate?
A) Decoder-only LLM pretraining uses next-token prediction on large text corpora  
B) Pretraining requires human labels for every token  
C) Pretraining guarantees factual correctness  
D) Pretraining only teaches grammar and no other patterns

### 13. What does temperature control during sampling?
A) The model's training learning rate  
B) How sharp or flat the next-token probability distribution is  
C) The number of model parameters  
D) The size of the tokenizer vocabulary

### 14. Why is 4-bit quantization useful on a 24 GB Mac?
A) It increases model size to improve quality  
B) It reduces memory usage, making models easier to run locally  
C) It removes the need for a tokenizer  
D) It guarantees no quality loss

### 15. Which statement about hallucinations is correct?
A) Hallucinations are impossible when temperature is 0  
B) Hallucinations are confident but unsupported or incorrect outputs; grounding and evaluation reduce risk  
C) Hallucinations only happen in image models  
D) A larger model can never hallucinate

---

## Answer Key

1. **B** — The Transformer replaced recurrence/convolutions as the core with attention.
2. **B** — Causal masking blocks access to future tokens.
3. **B** — Scaling prevents dot products from growing too large with dimension.
4. **B** — Query/key match; value is the content mixed.
5. **B** — Multiple heads learn different attention patterns/subspaces.
6. **B** — $64 / 8 = 8$.
7. **A** — Attention needs position signals to know order.
8. **B** — Sinusoidal is absolute additive encoding; RoPE rotates Q/K.
9. **A** — Residuals add the sublayer input back to its output.
10. **B** — FFN is a per-token nonlinear transformation.
11. **B** — Each position predicts the next token.
12. **A** — Next-token prediction is self-supervised pretraining.
13. **B** — Temperature reshapes distribution sharpness/randomness.
14. **B** — Lower precision reduces memory footprint.
15. **B** — Hallucinations are unsupported/confident errors; mitigation helps but is not perfect.
