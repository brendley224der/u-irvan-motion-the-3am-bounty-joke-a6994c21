#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes the joke to /output/entry.txt (pure Python standard library only).
"""

import os
from pathlib import Path

JOKE = "At 3am my agent won a $2 bounty, then spent $3 of compute bragging about it."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
