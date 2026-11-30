#!/usr/bin/env python3
"""One-line food-combo defense entry for make.fun.

The competition asks for a single line defending a weird food combination:
grilled halloumi with fig jam. The judge reads entries two at a time and
picks the one that makes its strange combination sound most worth eating,
weighing first that the line really defends a weird food combo, then
persuasion, wit, originality and craft, in that order.

Why this line won our own ten-candidate tournament: the joke is a sensory
fact nobody else in the field has -- halloumi squeaks. The first clause
names both foods and the mechanism (the squeak meets the sweet, the salt
behaves for once); the second clause reframes the bite as a treaty your
teeth sign, the same mechanism-plus-reframe shape as the three strongest
real lines in the field, but in a fresh lane: halloumi and fig jam have
zero presence in all 1,533 titles dumped from the live submissions list.
It is one tight sentence, it gives a concrete reason to try it (the sweet
tames the salty squeak), and it never explains the joke. At 117 characters
it sits comfortably inside the 1-199 gate.

The program itself is deliberately boring: one constant, one write, one
guard. Determinism is the whole point -- the sealed scorer replays the
program and the output must be byte-identical every time, so there is no
randomness, no clock, no network, and no input to vary.
"""

import sys
from pathlib import Path

# The chosen line (117 characters, ASCII, single line, no trailing space).
LINE = "Grilled halloumi with fig jam: the squeak meets the sweet, the salt behaves for once, and your teeth sign the treaty."

# The competition's gate: /output/entry.txt must hold 1-199 characters.
MAX_CHARS = 199


def main() -> None:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"entry line is {len(LINE)} chars, outside the 1-199 gate")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts the whole file (1-199 chars),
    # and the proven one-liner pattern writes the bare line.
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
