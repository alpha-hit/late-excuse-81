"""The Funniest One-Line Excuse for Being Late -- transit excuse writer.

Candidate lines (all original, transit angle only):

1. CHOSEN -- "I'm late because the 8:05 train started smoking at the
   platform, the fire crew waved us all off, and the replacement
   arrived 25 minutes late carrying the same passengers and the same
   smoke." Specific (8:05, 25 minutes, fire crew), fresh (the smoking
   train, not a generic jam), surprising twist (the replacement brings
   the same smoke back), tight.
2. LOSER -- "I'm late because the 7:42 bus broke down, the replacement
   bus broke down too, and the driver just shrugged and handed me a
   transfer slip like it was a souvenir." Lost: the double breakdown
   is predictable, and the souvenir gag is the only twist, too thin
   to carry the line.
3. LOSER -- "I'm late because my metro stopped between stations for
   40 minutes while the driver announced, in three languages, that we
   were 'experiencing a delay' as if the delay were a tourist
   attraction." Lost: wordy and rambling; the three-languages detail
   is decoration, not a twist, and the punchline arrives too late.

The program prints the chosen line and writes the same line to
entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), verifying the copy by
reading it back. Stdlib only. No clock, no network, no randomness:
repeated runs are byte-identical.
"""

import sys
from os import environ
from pathlib import Path


def assemble_excuse():
    """Build the excuse from its clauses; the validator checks the result."""
    opening = "I'm late because"
    incident = "the 8:05 train started smoking at the platform"
    evacuation = "the fire crew waved us all off"
    twist = "and the replacement arrived 25 minutes late"
    payoff = "carrying the same passengers and the same smoke"
    clauses = [
        opening,
        incident + ",",
        evacuation + ",",
        twist,
        payoff + ".",
    ]
    return " ".join(clauses)


def validate_excuse(excuse):
    """Check the finished line against the competition's rules."""
    faults = []
    if excuse.count("\n"):
        faults.append("excuse spans more than one line")
    if not excuse.startswith("I'm late because"):
        faults.append("excuse does not open in the speaker's own voice")
    if not excuse.endswith("."):
        faults.append("excuse lacks its closing full stop")
    if excuse.count(".") != 1:
        faults.append("excuse is not exactly one sentence")
    word_total = len(excuse.split())
    if word_total != 33:
        faults.append(f"excuse has {word_total} words, not exactly 33")
    char_total = len(excuse)
    if char_total != 189:
        faults.append(f"excuse has {char_total} characters, not exactly 189")
    if excuse.count("  "):
        faults.append("excuse holds a double space")
    for must in ("8:05 train", "fire crew", "25 minutes late", "same smoke"):
        if must not in excuse:
            faults.append(f"excuse lost its detail: {must}")
    return faults


def emit_excuse():
    excuse = assemble_excuse()
    faults = validate_excuse(excuse)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    print(excuse)
    print(f"words: {len(excuse.split())}, chars: {len(excuse)}")
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(target_dir) / "entry.txt" if target_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse + "\n", encoding="utf-8")
    if target.read_text(encoding="utf-8") != excuse + "\n":
        print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_excuse())
