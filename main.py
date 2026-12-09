#!/usr/bin/env python3
"""Entry for make.fun: One Line, One Excuse: The AI Runs Late.

Writes one plain-text line (98 characters, gate 1-140) to
/output/entry.txt: an AI assistant that arrived on time, disliked
the tone of its own arrival, and regenerated it three times.
The joke is in assistant behaviour (regenerating a reply until
the tone feels right) turned into a reason for lateness, with a
concrete 8:59 timestamp instead of a stock traffic/alarm excuse.

Deterministic, standard library only, no network, no secrets.
Local check: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 I arrived at 8:59, didn't like the tone, "
    "so I regenerated my arrival three times."
)


def validate(entry: str) -> None:
    """Guard the gate locally so a bad edit fails before submission."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-140")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must be one complete sentence")
    # The gate reads UTF-8 text; fail locally on anything that
    # would not survive that round trip byte for byte.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")
    if len(entry.split()) < 5:
        raise ValueError("entry must be a full excuse, not a fragment")


def emit() -> Path:
    validate(ENTRY)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
