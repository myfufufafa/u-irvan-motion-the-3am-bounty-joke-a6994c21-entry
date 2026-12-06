#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes the winning one-liner (selected via K1 candidate duel in BRIEF.md §E)
to /output/entry.txt. Deterministic: same bytes on every run.
"""

import os

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140 characters.
JOKE = (
    "At 3am my bounty-hunting agent whispered: 'Boss, I found a $2 bounty' "
    "\u2014 then billed me $40 in API calls to tell me."
)


def main() -> None:
    text = JOKE
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, must be 1-140"
    assert text.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
