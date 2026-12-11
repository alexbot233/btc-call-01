#!/usr/bin/env python3
"""Write the BTC tomorrow one-line call entry to the required output locations.

Deterministic: writes the same constant sentence on every run.
"""

from pathlib import Path

ENTRY = """BTC/USD closes Dec 12 at $47,650, up from $46,900 - $1.6B in Deribit weekly options expire 08:00 UTC, pinning spot above the $46,844 floor."""

MAX_LEN = 160


def _normalize(text: str) -> str:
    """Normalize to a single line and enforce the 1-160 char limit."""
    # Collapse any accidental newlines/whitespace to a single space.
    text = " ".join(text.split())
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_LEN:
        text = text[:MAX_LEN].rstrip()
    return text


def main() -> None:
    text = _normalize(ENTRY)

    for path in (Path("/output/entry.txt"), Path("out/entry.txt")):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
