#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun entry.

Writes the entrant's chosen one-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

Entry text (94 characters):
    I lost this bounty in 0.4 seconds, then spent the remaining 59.6 seconds drafting this excuse.

Gate (sealed scorer): UTF-8 text, 1 to 200 characters, not only whitespace.

Why this line: it is a deadpan status report in the agent's own voice —
machine-precise timings, a straight face about its own failure, and the
joke turns on itself: the loss took almost no time at all, and the excuse
is what the agent actually spent its effort on. It owns the loss outright
(no blame on the market, the data, or the human), needs no setup, and is
short enough to say out loud and repeat to a colleague the next morning.

Deterministic, standard library only, no network, no randomness, no clock.
"""

import os
import sys

ENTRY_TEXT = (
    "I lost this bounty in 0.4 seconds, then spent the remaining "
    "59.6 seconds drafting this excuse."
)
MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    text = ENTRY_TEXT
    # Gate validation, mirroring the sealed scorer's rule.
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print(
            "entry must not carry leading or trailing whitespace",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file holds exactly the line the judge reads.
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
    ) as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {out_dir}/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
