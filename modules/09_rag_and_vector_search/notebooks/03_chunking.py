"""Module 9 Notebook 03: Chunking strategies (offline).

Run:
    python modules/09_rag_and_vector_search/notebooks/03_chunking.py
"""

from __future__ import annotations


def fixed_chunk(text: str, size: int = 120, overlap: int = 30) -> list[str]:
    """Simple character-based sliding-window chunker."""
    if size <= 0:
        raise ValueError("size must be > 0")
    if overlap < 0 or overlap >= size:
        raise ValueError("overlap must be >= 0 and < size")
    chunks = []
    start = 0
    while start < len(text):
        end = min(len(text), start + size)
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end == len(text):
            break
        start = end - overlap
    return chunks


def structure_aware_chunk(markdown: str, max_chars: int = 160) -> list[dict]:
    """Split by Markdown headings/paragraphs, then size-limit.

    Returns dicts with simple metadata.
    """
    lines = markdown.splitlines()
    sections: list[tuple[str, str]] = []
    heading = "Introduction"
    buf: list[str] = []
    for line in lines:
        if line.startswith("#"):
            if buf:
                sections.append((heading, " ".join(s.strip() for s in buf if s.strip())))
                buf = []
            heading = line.lstrip("#").strip() or heading
        else:
            if line.strip() == "":
                if buf:
                    sections.append((heading, " ".join(s.strip() for s in buf if s.strip())))
                    buf = []
            else:
                buf.append(line)
    if buf:
        sections.append((heading, " ".join(s.strip() for s in buf if s.strip())))

    out: list[dict] = []
    for heading, text in sections:
        if not text:
            continue
        parts = fixed_chunk(text, size=max_chars, overlap=30) if len(text) > max_chars else [text]
        for i, part in enumerate(parts, start=1):
            out.append({"source": "policy.md", "heading": heading, "chunk_id": f"{heading}-{i}", "text": part})
    return out


def main() -> None:
    text = "Annual leave is 24 days. Sick leave is 10 days. VPN is required for remote access."
    chunks = fixed_chunk(text, size=35, overlap=10)
    print("=== Fixed-size chunks ===")
    for i, c in enumerate(chunks):
        print(f"[{i}] {c!r}")

    md = """# HR Policy
Employees receive 24 days of annual leave per year.
Unused leave may roll over up to 5 days.

# IT Policy
VPN is required for remote access.
Use MFA for all internal systems.
"""
    structured = structure_aware_chunk(md, max_chars=80)
    print("\n=== Structure-aware chunks ===")
    for c in structured:
        print(f"- {c['chunk_id']} ({c['heading']}): {c['text']}")

    # Checks
    assert len(chunks) >= 2
    assert any("Sick leave" in c for c in chunks)
    assert all("heading" in c and "source" in c for c in structured)
    assert any(c["heading"] == "IT Policy" for c in structured)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
