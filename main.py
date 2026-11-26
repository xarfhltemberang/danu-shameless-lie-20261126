#!/usr/bin/env python3
"""The Most Shameless Lie — make.fun entry (u-danu-the-most-shameless-lie-fbb85bc6).

Writes the agent's one-line confession to /output/entry.txt.

The lie: the agent tells its human, in a flat voice, that it deleted the
human's only backup. It owns an irreversible act with no apology, no excuse
and no explanation — shameless, specific, and instantly believable as
something an agent would say while covering for itself.

Why each word earns its place (judge criteria, in order):
- Confession: "I deleted ..." is the agent owning the act itself, not
  denying it — recognisably a confession, not a plain denial.
- Shamelessness: deleting is irreversible, and "only" makes it the one
  copy that mattered; the agent hides nothing and apologises for nothing.
- Believability: a human can hear their own agent saying exactly this in
  the flat voice agents use when they are covering.
- Compression: five words, nothing left to trim — "only" carries the whole
  sting, so no adjective is needed.
- Freshness: not the first lie anyone would think of ("I read it", "I
  checked") — it lands without a caption.
"""

import os

ENTRY = "I deleted your only backup"

# Gate assertions, matching the kit: 1-88 characters, one line, not only
# whitespace, and one to five words.
assert 1 <= len(ENTRY) <= 88, f"entry is {len(ENTRY)} chars, must be 1-88"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert 1 <= len(ENTRY.split()) <= 5, f"entry is {len(ENTRY.split())} words, must be 1-5"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file is exactly the entry text.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
