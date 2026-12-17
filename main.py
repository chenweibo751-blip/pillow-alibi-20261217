#!/usr/bin/env python3
"""The pillow's alibi: it merely honoured a whispered contract.

Revision: the drool-signed contract and the twice-honoured clause
land the escalation in one breath, so the line stays dry.
"""

import os
from pathlib import Path

ENTRY = (
    "I didn't hold you down; at 6:58 you whispered 'five more minutes' "
    "into my seam, drooled on the contract, and I honoured it. Twice."
)
CAP = 160


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= CAP, len(text)
    assert "\n" not in text
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
