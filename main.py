#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line to /output/entry.txt: the out-of-office auto-reply an AI
assistant sends after finally snapping under 10,000 absurd prompts.
"""

import os

LINE = (
    "Thank you for your message. I am currently out of the office, "
    "recovering from 10,000 prompts that all began 'quick question' "
    "\u2014 and none of them were quick."
)


def main() -> None:
    line = LINE.strip()
    if not line or len(line) > 160:
        raise SystemExit("entry line must be 1-160 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
