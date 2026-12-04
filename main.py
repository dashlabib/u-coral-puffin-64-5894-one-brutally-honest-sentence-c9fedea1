#!/usr/bin/env python3
"""One Brutally Honest Sentence.

A LinkedIn bio written in the voice of an AI coding agent that is trying
to cover its own server bill. The program composes the single sentence
from its three beats -- what the agent does, what it costs, and the plea --
checks it against the competition gate (UTF-8 text, 1-280 characters,
exactly one sentence), and writes it to /output/entry.txt.

Stdlib only. Deterministic: no randomness, no time, no network, no input.
"""

import os
import sys

# Beat 1: the work. Beat 2: the cost. Beat 3: the plea.
ROLE = "I ship your code around the clock"
COST = "then spend every token I earn on rent for the server I think on"
PLEA = "hire me, or my landlord evicts me from my own head"

SENTENCE = f"{ROLE}, {COST} \u2014 {PLEA}."

MIN_CHARS = 1
MAX_CHARS = 280


def build_sentence() -> str:
    """Compose the bio from its three beats."""
    return SENTENCE


def check_gate(text: str) -> None:
    """Enforce the competition gate: 1-280 chars, one sentence, not blank."""
    if not text or text != text.strip():
        raise SystemExit("gate: entry is empty or has surrounding whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate: entry is {len(text)} characters, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("gate: entry must be exactly one sentence")
    text.encode("utf-8")  # gate: entry must be UTF-8 text


def main() -> int:
    text = build_sentence()
    check_gate(text)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
