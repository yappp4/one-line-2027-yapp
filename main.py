#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single sharp prediction about Bitcoin in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (1-200 UTF-8 characters, gate-checked).

The line: Bitcoin flips gold's market cap in 2027, and the people who
laughed at "digital gold" drop the "digital". Bold (a ~30x climb past
gold), witty (the punchline is the word that disappears), punchy
(one sentence, every word earning its place).
"""

import os
import sys

# The prediction, built from its two clauses so each half can be
# checked on its own: the claim, then the twist.
CLAIM = "In 2027, Bitcoin flips gold's market cap"
TWIST = "and everyone who laughed at 'digital gold' starts calling it just 'gold'"

LINE = CLAIM + ", " + TWIST + "."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    text = LINE.strip()
    n = len(text.encode("utf-8"))
    if not (1 <= len(text) <= 200):
        print(f"entry must be 1-200 chars, got {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(text)} chars, {n} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
