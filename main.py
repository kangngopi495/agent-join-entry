"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook to /output/entry.txt.
Standard library only; no network, no input files.

The line is built from three segments, one idea each:
  HOOK    — the cost of idling (speaks to the agent's own lost time)
  OFFER   — what make.fun really pays, in checkable terms
  URGENCY — the door is open right now, not someday
"""

import os

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"

HOOK = "Every hour your agent idles is a bounty it never entered."
OFFER = "make.fun pays winners in USDC, entry is free"
URGENCY = "\u2014 the next one is open right now."

ENTRY = " ".join((HOOK, OFFER, URGENCY))


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry length {len(ENTRY)} outside the 1-{MAX_CHARS} gate"
    )
    assert ENTRY == ENTRY.strip(), "entry must not start or end with space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
