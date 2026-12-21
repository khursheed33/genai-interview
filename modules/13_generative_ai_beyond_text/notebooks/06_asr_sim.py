"""Module 13 Notebook 06: Offline ASR/WER/chunking simulation.

Run:
    python modules/13_generative_ai_beyond_text/notebooks/06_asr_sim.py
"""

from __future__ import annotations


def wer(reference: str, hypothesis: str) -> float:
    """Compute Word Error Rate with dynamic-programming edit distance."""
    r = reference.split()
    h = hypothesis.split()
    n, m = len(r), len(h)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = i
    for j in range(m + 1):
        dp[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            cost = 0 if r[i - 1] == h[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return dp[n][m] / max(1, n)


def chunk_audio(words: list[str], size: int = 4, overlap: int = 1) -> list[list[str]]:
    """Simulate audio chunking by word tokens for an offline demo."""
    chunks = []
    start = 0
    while start < len(words):
        end = min(len(words), start + size)
        chunks.append(words[start:end])
        if end == len(words):
            break
        start = end - overlap
    return chunks


def fake_asr(chunk: list[str]) -> str:
    """Toy recognizer that occasionally drops a filler word."""
    return " ".join(w for w in chunk if w != "the")


def main() -> None:
    reference = "please summarize the meeting notes and list action items"
    words = reference.split()

    print("=== Audio note pipeline simulation ===")
    chunks = chunk_audio(words, size=5, overlap=1)
    transcript_parts = []
    for i, chunk in enumerate(chunks):
        text = fake_asr(chunk)
        transcript_parts.append(text)
        print(f"chunk {i}: {chunk} -> {text}")

    transcript = " ".join(transcript_parts)
    # Simple overlap dedupe: collapse repeated adjacent words caused by overlap.
    cleaned = []
    for word in transcript.split():
        if not cleaned or word != cleaned[-1]:
            cleaned.append(word)
    final = " ".join(cleaned)
    error = wer(reference, final)

    print("\nfinal transcript:", final)
    print(f"WER vs reference: {error:.3f}")

    # Local summary pattern (offline, no LLM download).
    summary = "Summary: " + ", ".join(words[:4]) + " ... (local LLM would expand this)."
    print("summary:", summary)

    assert len(chunks) >= 2
    # The toy recognizer drops one filler word ("the"); overlap de-duplication
    # removes the repeated boundary word, leaving one deletion out of nine words.
    assert abs(error - 1 / len(words)) < 1e-9
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
