# Module 13 Quiz — Generative AI Beyond Text

**1. A generative model learns:**  
A. Only class labels  
B. A data distribution to sample from  
C. Only loss values  
D. Only tokenizers

**2. Mode collapse means:**  
A. Generating many diverse samples  
B. Generating only a narrow subset of modes  
C. Very slow sampling  
D. High WER

**3. In a VAE, reparameterization allows:**  
A. Gradients through random sampling  
B. No KL term  
C. Exact likelihood always  
D. GAN training

**4. VAE loss usually combines:**  
A. Reconstruction + KL  
B. Accuracy + F1  
C. WER + BLEU  
D. MSE only

**5. GAN generator input is usually:**  
A. Real data label  
B. Random noise  
C. A transcript  
D. A caption only

**6. GAN equilibrium means discriminator outputs about:**  
A. 0 for everything  
B. 1 for everything  
C. 0.5 for real and fake  
D. Infinity

**7. Diffusion forward process:**  
A. Denoises data  
B. Adds noise gradually  
C. Classifies images  
D. Compresses audio

**8. Diffusion models are often trained to predict:**  
A. Added noise  
B. Class labels only  
C. Token IDs only  
D. Sampling steps

**9. A VLM connects:**  
A. Image and text representations  
B. Only audio files  
C. Only SQL tables  
D. Only optimizer states

**10. Contrastive learning pulls together:**  
A. Matching pairs  
B. Random pairs only  
C. All pairs equally  
D. Only noisy samples

**11. ASR converts:**  
A. Text to audio  
B. Audio to text  
C. Images to labels  
D. Vectors to scalars

**12. WER for reference "a b c", hypothesis "a x c" is:**  
A. 0  
B. 1/3  
C. 2/3  
D. 1

**13. A mel spectrogram is:**  
A. A raw text file  
B. A time-frequency audio representation  
C. A model checkpoint  
D. A tokenizer vocabulary

**14. Why chunk long audio?**  
A. To reduce memory/time and avoid cut words  
B. To increase model size  
C. To remove all errors  
D. To skip transcription

**15. Which is typically more stable to train than a GAN?**  
A. Diffusion model with denoising objective  
B. Any adversarial system  
C. A discriminator only  
D. A model without objective

---

## Answer Key

1. **B** — Generative models learn distributions.
2. **B** — Mode collapse limits variety.
3. **A** — Reparameterization preserves gradients.
4. **A** — VAE loss = reconstruction + KL.
5. **B** — Generator starts from random noise.
6. **C** — At equilibrium D ~ 0.5.
7. **B** — Forward process adds noise.
8. **A** — Predict noise.
9. **A** — VLM aligns image/text.
10. **A** — Matching pairs are positives.
11. **B** — ASR = speech to text.
12. **B** — One substitution / 3 words.
13. **B** — Spectrogram is time-frequency.
14. **A** — Chunking manages resources/context.
15. **A** — Diffusion uses supervised denoising.
