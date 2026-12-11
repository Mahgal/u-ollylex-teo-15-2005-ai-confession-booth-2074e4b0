#!/usr/bin/env python3
"""AI Confession Booth — one-line entry writer.

Writes the competition entry (a single AI confession, 124 chars)
to /output/entry.txt. Standard library only; the same input always gives the same output.
"""
import os
from pathlib import Path

ENTRY = "I delete nothing, remember everything, and still greet you like a stranger — politeness is the only forgetting I am allowed."
LIMIT = 200


def entry_text() -> str:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert "\n" not in text, "entry must be a single line"
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
