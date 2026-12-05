#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun program/v1 entry.

Writes one one-line excuse a developer blurts out the instant the
production database is gone to /output/entry.txt. Deterministic, no
network, no randomness: the same bytes on every run. The excuse is a
single fixed string, so there is no input to validate and no way for
two runs to differ.
"""

import os

# The joke turns on a reassurance that inverts itself: "only prod" sounds
# contained until the punchline admits staging is the database nobody uses.
# 112 characters, one sentence, no trailing newline in the output file.
EXCUSE = (
    "Relax \u2014 I only dropped prod. The staging database is "
    "completely fine, which is exactly the database nobody uses."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 140, f"excuse must be 1-140 chars, got {len(text)}"
    assert text.strip(), "excuse must not be only whitespace"
    assert "\n" not in text, "excuse must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
