#!/usr/bin/env python3
"""Check local Markdown links across the roadmap.

Run from the repository root:
    python env/check_links.py

Reports links whose target file does not exist. External HTTP(S) links are ignored.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    broken: list[str] = []
    checked = 0

    for md in sorted(root.rglob("*.md")):
        if any(part.startswith(".venv") for part in md.parts):
            continue
        text = md.read_text(encoding="utf-8")
        for raw in LINK_RE.findall(text):
            target = raw.strip().split("#", 1)[0].split("?", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            checked += 1
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                broken.append(f"{md.relative_to(root)} -> {raw}")

    print(f"Checked {checked} local links.")
    if broken:
        print(f"Broken links: {len(broken)}")
        for item in broken:
            print(" -", item)
        return 1
    print("All local links resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
