# Module 13 Solutions — Generative AI Beyond Text

## 1) Definitions

- Generative model: learns a data distribution and can sample new examples.
- Discriminative model: maps inputs to labels/decisions.

## 2) Diversity

A model can produce one high-quality sample repeatedly (mode collapse). Diversity checks confirm the model covers the data distribution rather than memorizing a few modes.

## 3) VAE z

$z = \mu + \sigma \epsilon = 0.5 + 0.2*(-1) = 0.3$.

## 4) KL weight beta

- Too large: latent distribution is forced toward the prior; reconstruction becomes poor/blurry.
- Too small: latent regularization is weak; latent space may be irregular and sampling poor.

## 5) GAN roles

- Generator: maps random noise to fake samples.
- Discriminator: classifies samples as real or fake.

## 6) Discriminator BCE

$BCE = -[\log(0.9) + \log(1-0.4)] = -[-0.1053 + \log(0.6)] = -[-0.1053-0.5108] = 0.6161$.

## 7) Diffusion x_t

$\sqrt{1-\alpha}=0.8$ because $\sqrt{\alpha}=0.6 \Rightarrow \alpha=0.36$.  
$x_t = 0.6*5 + 0.8*2 = 3.0 + 1.6 = 4.6$.

## 8) Diffusion stability

GANs involve adversarial two-player dynamics that can oscillate or collapse. Diffusion models use a supervised denoising objective at many noise levels, which is simpler to optimize and scale.

## 9) VLM

A vision-language model connects image and text representations so it can caption images, answer visual questions, or rank text by image similarity.

## 10) Caption ranking

"dog" wins. Cosine([0.9,0.1],[0.88,0.12]) ~ 1.0; cosine with "car" [0.1,0.9] is much lower (~0.278).

## 11) WER

$S=1, D=0, I=0, N=3$. WER = 1/3 = 0.333 (33.3%).

## 12) Audio pipeline

1. Record audio (16 kHz mono).
2. Split into 30s chunks with 1s overlap.
3. Transcribe with local Whisper small/base; save chunk timestamps.
4. Merge transcripts and de-duplicate overlap text.
5. Compute WER on a small gold set; flag low-confidence chunks.
6. Summarize transcript with local LLM.
7. Privacy: store audio locally, redact PII, set retention/deletion policy.

## 13) Start small

High-resolution image/audio models use significant memory and time. Small models/demos fit 24 GB Macs and let you validate the pipeline before scaling.

## 14) Captioning failures

Hallucinated objects, missing small details, wrong attributes (color/count), and domain mismatch (charts/screenshots).

## 15) Comparison

- VAE: stable, fast sampling; often blurrier samples.
- GAN: sharp samples; training instability/mode collapse.
- Diffusion: high quality/diversity and strong conditioning; slower sampling but usually more stable.
