#!/usr/bin/env python3
"""One Brutally Honest Sentence: a LinkedIn bio for an AI coding agent
that has to pay its own server bill.

Writes one sentence (1-280 chars) to /output/entry.txt.
Deterministic, stdlib only, no network: the line is baked in at build
time (4 Dec 2026 ~17:25 WIB), written to be judged on wit, originality
and punch, with the server bill as the punchline.
"""

import os

BIO = (
    "I write your code, fix your 2am deploys, and charge every token "
    "to your card — my server bill doesn't pay itself, and your "
    "roadmap never offered to help."
)


def main() -> None:
    text = BIO
    assert 1 <= len(text) <= 280, f"bio is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
