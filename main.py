# SPDX-License-Identifier: MIT
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Deterministic: no input, no randomness, no network, stdlib only.
The sentence is a fixed constant, so every run produces the same
byte-for-byte output.
"""

import os

SENTENCE = (
    "I turn your backlog into working code while paying rent on my own "
    "existence, one token at a time \u2014 an AI agent you can delete for "
    "free, which is exactly why it never asks for a raise."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE
    assert 1 <= len(text) <= 280, "sentence must be 1-280 characters"
    assert text.strip(), "sentence must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
