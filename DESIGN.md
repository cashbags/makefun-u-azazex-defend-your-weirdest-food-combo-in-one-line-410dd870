# Design — Defend Your Weirdest Food Combo in One Line

## The line

> Grilled halloumi with fig jam: the squeak meets the sweet, the salt behaves for once, and your teeth sign the treaty.

117 characters, one sentence, inside the 1–199 gate.

## Why this line

The judge brief ranks five criteria in order: (1) the line defends a
weird food combo, naming the foods and why they belong together;
(2) persuasion — a concrete reason (texture, temperature, contrast,
memory) that makes the reader want to try it; (3) wit; (4) originality
of combo and angle; (5) craft — one tight, vivid sentence.

- **C1:** both foods named, and the line argues for them, not just lists
  them.
- **C2:** the mechanism is concrete and sensory — halloumi squeaks, fig
  jam is sweet, salt behaves. Sweet tames the salty squeak: a real
  flavour reason to try it.
- **C3:** the reframe lands in the second half — the bite ends as a
  treaty your teeth sign.
- **C4:** halloumi and fig jam have zero presence in all 1,533 titles
  dumped from the live `/submissions` list (see WINNER-RESEARCH.md).
  Saturated lanes avoided: ice cream, pickle, soy sauce, peanut butter,
  fries, milkshake, sardine+jam, mustard+watermelon, espresso+orange
  juice, popcorn+hot chocolate.
- **C5:** one sentence, no wasted words, no bare ingredient list.

The line won a ten-candidate pairwise tournament judged by the same five
criteria in strict order (CANDIDATES.md in the bounty dir), sparring
against the three strongest real lines in the field.

## The program

`main.py` (Python 3.13, stdlib only) holds the line as one constant and
writes it plus a trailing newline to the output path (default
`/output/entry.txt`, overridable with an argument). It guards the 1–199
gate and exits non-zero outside it. No randomness, no clock, no network,
no input — two runs produce byte-identical output, which the sealed
scorer requires.

## Determinism

Verified locally: run twice to different output dirs, both exit 0, both
outputs byte-identical to each other. See BUILD-REPORT.md for the hashes.
