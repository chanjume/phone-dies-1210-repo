#!/usr/bin/env python3
"""Phone Dies at 1% — writes the one-line joke to /output/entry.txt.

Entry (130 chars, gate limit 140): at 1% the phone texts "I love you"
to the owner's ex, then dies before it can be unsent — battery and
dignity both at zero. Setup (1% battery), turn (accidental text to the
ex, sent by the phone itself — the owner is the victim, not the sender),
punchline (two things at zero, neither recoverable). One concrete
mechanism (the unsent text), one measurable number (1%), one escalating
irreversible second beat (dignity at zero, like the battery).
"""

import os

ENTRY = "At 1%, my phone texted 'I love you' to my ex, then died before I could unsend it — now my battery and my dignity are both at zero."
# The gate requires 1-140 chars on a single line: no trailing newline, no
# extra whitespace. Write the entry exactly as-is.


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit 140"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
