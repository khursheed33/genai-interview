# Lesson 06 — Speech & Audio

## Why it matters

Speech-to-text (ASR) turns audio into text, enabling voice notes, meeting transcripts, and accessible interfaces. Whisper-style models make local ASR practical on Apple Silicon.

## Prerequisites

- [Lesson 01 — Generative Models Overview](01_generative_models_overview.md)
- [Module 7: Local Models](../../07_working_with_llms_locally/README.md)

## Key terms

- **ASR (Automatic Speech Recognition)**: Converting spoken audio into text.
- **Whisper**: A family of robust speech recognition/translation models.
- **Audio waveform**: Sequence of amplitude values over time.
- **Sampling rate**: Number of audio samples per second (e.g., 16,000 Hz).
- **Spectrogram**: Time-frequency representation of audio.
- **Mel spectrogram**: Spectrogram scaled to human-like hearing perception.
- **Transcript**: Text output of ASR.
- **Word Error Rate (WER)**: Edit distance divided by reference word count.
- **Chunking**: Splitting long audio into smaller segments.
- **Diarization**: Labeling who spoke when.

## Intuition

ASR is like listening to a waveform, converting it to a visual pattern (spectrogram), then reading that pattern as text.

## Formal explanation

Pipeline:

```text
audio -> resample -> features (mel spectrogram) -> ASR model -> text chunks -> transcript
```

WER:

$$
WER = \frac{S + D + I}{N}
$$

where $S$ substitutions, $D$ deletions, $I$ insertions, $N$ reference words.

Local practicality:
- small Whisper models (tiny/base/small) run on Mac CPU/MLX
- larger models need more memory/time
- chunk long audio; keep overlap to avoid cut words

```bash
# Reference only (not executed by roadmap scripts):
# whisper audio.m4a --model small --language en --output_format txt
# mlx_whisper audio.m4a --model mlx-community/whisper-small
```

## Worked example

Reference: "please summarize the notes" (5 words).  
Hypothesis: "please summarize note" -> substitution "notes"->"note" (S=1), deletion "the" (D=1), N=5.  
WER = (1+1+0)/5 = 0.4 = 40%.

## Code example

Run: `python modules/13_generative_ai_beyond_text/notebooks/06_asr_sim.py`

The script simulates audio notes, a tiny word-based recognizer, WER calculation, and chunking; no audio/model download required.

## Common mistakes and pitfalls

- **No chunking for long audio**: memory/time blowups.
- **Expecting perfect punctuation**: ASR may need cleanup.
- **Ignoring WER limits**: WER is not semantic accuracy.
- **No privacy plan**: audio may contain sensitive data.
- **Wrong sample rate**: degraded transcription.

## Practice

1. 🟢 What is a spectrogram?
2. 🟡 Compute WER: reference "a b c" (3 words), hypothesis "a x c" (1 substitution).
3. 🔴 Design an audio-note pipeline with chunking and summarization.

## Recap

- ASR converts waveform/spectrogram features into text.
- Whisper is a practical local option.
- Measure WER and handle chunking/privacy.

### Self-check questions

1. What is sampling rate?
2. What does WER measure?
3. Why chunk long audio?

## Further reading

- Whisper paper: https://arxiv.org/abs/2212.04356
- openai-whisper: https://github.com/openai/whisper
- MLX Whisper: https://github.com/ml-explore/mlx-examples/tree/main/whisper
