#!/usr/bin/env python3
"""Write the pillow's one-line alibi to /output/entry.txt.

Gag choice: the pillow does not deny being comfortable; it denies
kidnapping. Revision pass added the pillow-specific grudges up
front (drooled on, punched flat) so the voice could belong to no
other object, then escalates: five alarms set to escape, yet the
owner still crawls back begging for five more minutes. That makes
the defence airtight before the punchline reframes the whole late
morning as a surrender the pillow merely accepted. The reversal
(hostage-taker -> gracious victor) is the single joke, it lands at
the very end, and nothing after it dilutes it. No apology, no
softness: just smug, legalistic nerve from under the owner's head.
"""

from pathlib import Path

ENTRY = (
    "You drool on me, punch me flat, set five alarms to escape, "
    "then crawl back begging for five more minutes; "
    "I don't take hostages, I accept surrenders."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate checks: one stripped line, 1-160 characters, no internal newline.
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside 1-160"

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
