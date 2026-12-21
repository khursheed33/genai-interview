# Module 13 Exercises — Generative AI Beyond Text

## Part A — Overview and VAEs

1. 🟢 Define generative and discriminative models.
2. 🟡 Why is diversity important when evaluating generative models?
3. 🟡 For a VAE, compute $z$ when $\mu=0.5$, $\sigma=0.2$, $\epsilon=-1$.
4. 🔴 Explain what happens when the KL weight $\beta$ is too large or too small.

## Part B — GANs and diffusion

5. 🟢 What are the generator and discriminator in a GAN?
6. 🟡 Compute discriminator BCE for D(real)=0.9, D(fake)=0.4.
7. 🟡 Compute $x_t$ for $x_0=5$, $\sqrt{\alpha}=0.6$, $\epsilon=2$.
8. 🔴 Explain why diffusion models are typically more stable than GANs.

## Part C — Multimodal and audio

9. 🟢 What does a vision-language model do?
10. 🟡 Given image embedding [0.9,0.1] and captions [0.88,0.12] ("dog") and [0.1,0.9] ("car"), which caption ranks higher by cosine? Explain.
11. 🟡 Compute WER: reference "a b c" (3 words), hypothesis "a x c" (1 substitution).
12. 🔴 Design an "audio note -> transcript -> summary" pipeline with chunking, WER checks, and privacy handling.

## Part D — Practice

13. 🟢 Why should local image/audio demos start small on a 24 GB Mac?
14. 🟡 Name two failure modes you would check in a captioning model.
15. 🔴 Compare VAE, GAN, and diffusion on sample quality, stability, and ease of conditioning.
