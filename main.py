#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single funny one-liner to entry.txt."""

import os
from pathlib import Path

LINE = "I tried to be spontaneous, but my wallet asked for two weeks' notice in writing."


def output_path() -> Path:
    """Resolve the grader output location without ever writing into the repo."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must read as one complete sentence")
    if "{" in text or "}" in text:
        raise ValueError("entry must not contain a template placeholder")

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
