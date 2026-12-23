#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors.

One original line of English, 160 characters or fewer, in the elevator's
own first-person voice, explaining why it stopped between floors.

Three original candidates were drafted:
  1. I stopped between 6 and 7 because the man from 6B hit my alarm button
     as a joke in 2019, and I've waited seven years for him in a room
     with no exit.
  2. Floor 13 doesn't exist, floor 12 smells of boiled cabbage, and you
     pressed both, so we're staying here until you pick a personality.
  3. I halted between 3 and 4 so the pigeon in my shaft could finish
     explaining why she left the ledge on 9; she needed this more than you.

Candidate 1 is the entry: the most specific grudge (a named flat, a dated
prank on the alarm button), the freshest twist (the stop is not a breakdown
but a seven-year revenge finally finding its passenger), and the punchline
lands in the back half, on the room with no exit.
"""

import os
from pathlib import Path

LINE = (
    "I stopped between 6 and 7 because the man from 6B hit my alarm button "
    "as a joke in 2019, and I've waited seven years for him in a room "
    "with no exit."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    assert "\n" not in LINE, "entry must be a single line"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    assert LINE.startswith("I "), "entry must be in the elevator's first-person voice"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
