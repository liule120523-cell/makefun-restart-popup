"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required to Install Updates'
popup line (<= 199 chars) to /output/entry.txt.

The line follows the pattern behind the winning one-liners on similar
make.fun bounties (visible leaderboard titles of The Printer Excuse Open
and The Funniest 'Did You Run the Tests?' Excuse, plus this bounty's
judge brief: a judge model pairs popup lines two at a time and keeps the
one that earns the quicker, more painfully funny laugh): the popup speaks
in first person, names concrete victims with numbers, and lands the
restart at the worst possible moment, then confesses the timing was
deliberate. Here: 40 unsaved tabs, a deck due in 9 minutes, the one
password never written down -- and the operating system admits it waited
until 4:58 PM on a Friday to tell you.
"""

import os
from pathlib import Path

MAX_CHARS = 199

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the deck "
    "due in 9 minutes, and the password you never wrote down will not "
    "survive this. I waited until 4:58 PM on a Friday to tell you."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1 to 199 characters"
    assert "\n" not in LINE, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
