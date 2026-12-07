#!/usr/bin/env python3
"""The 3AM Bounty Joke — one-line comedy entry.

Writes a single joke about an AI agent hunting bounties at 3am to
/output/entry.txt. Fully deterministic: the same bytes on every run,
no randomness, no network, no input files.
"""

import os

JOKE = "At 3am my bounty-hunting agent whispered: 'Boss, I found a $2 bounty' \u2014 then billed me $40 in API calls to tell me."


def main():
    # Gate self-check: the joke must be one line, 1-140 characters.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
