"""The Funniest One-Line Excuse for Being Late -- lift excuse writer.

Candidate lines (all original, fresh angles only -- no transit, no
snooze/alarm, no cat-on-keys, which is already in the field):

1. CHOSEN -- "I'm late because the lift stopped between floors 4 and 5
   for twenty minutes, and the emergency button just played hold music."
   Tightest, most surprising twist (the emergency button plays hold
   music), specific (floors 4 and 5, twenty minutes), fresh angle.
2. LOSER -- "I'm late because my GPS sent me down three closed roads
   and a farmers' market, then announced 'you have arrived' next to
   a goat." Fresh and specific, but wordier, and the goat lands as
   random rather than earned.
3. LOSER -- "I'm late because my front door locked itself with my keys
   inside, and my neighbour charged me a coffee to climb in through
   the window." Concrete, but the twist (charged a coffee) is the
   weakest of the three.

The program builds the chosen line from its lift-log fragments,
checks it against the competition's rules, prints it, and writes it
to entry.txt inside $MAKEFUN_OUTPUT_DIR (never beside the script:
the grader mounts the program read-only). Stdlib only. No clock, no
network, no randomness: repeated runs are byte-identical.
"""

import sys
from os import environ
from pathlib import Path

# The lift log: what happened, in order, as the rider would tell it.
LIFT_LOG = [
    ("opening", "I'm late because"),
    ("stall", "the lift stopped between floors 4 and 5 for twenty minutes"),
    ("twist", "and the emergency button just played hold music"),
]

WORDS_EXPECTED = 22
CHARS_EXPECTED = 125


def tell_excuse():
    """Join the lift-log fragments into the one-line excuse."""
    parts = [text for _label, text in LIFT_LOG]
    excuse = parts[0] + " " + parts[1] + ", " + parts[2] + "."
    return excuse


def check_excuse(excuse):
    """Check the finished line against the competition's rules."""
    faults = []
    if [label for label, _text in LIFT_LOG] != ["opening", "stall", "twist"]:
        faults.append("lift log lost its three beats (opening, stall, twist)")
    if "\n" in excuse:
        faults.append("excuse spans more than one line")
    if not excuse.startswith("I'm late because"):
        faults.append("excuse does not open in the speaker's own voice")
    if not excuse.endswith("."):
        faults.append("excuse lacks its closing full stop")
    if excuse.count(".") != 1:
        faults.append("excuse is not exactly one sentence")
    words = len(excuse.split())
    if words != WORDS_EXPECTED:
        faults.append(f"excuse has {words} words, not exactly {WORDS_EXPECTED}")
    chars = len(excuse)
    if chars != CHARS_EXPECTED:
        faults.append(f"excuse has {chars} characters, not exactly {CHARS_EXPECTED}")
    if "  " in excuse:
        faults.append("excuse holds a double space")
    for detail in ("floors 4 and 5", "twenty minutes", "hold music"):
        if detail not in excuse:
            faults.append(f"excuse lost its detail: {detail}")
    return faults


def save_excuse(excuse):
    """Write the line to entry.txt in the output dir, mode 0644."""
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out_dir) / "entry.txt" if out_dir else Path("entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(excuse + "\n", encoding="utf-8")
    target.chmod(0o644)
    if target.read_text(encoding="utf-8") != excuse + "\n":
        print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {target}")
    return 0


def main():
    excuse = tell_excuse()
    faults = check_excuse(excuse)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    print(excuse)
    print(f"words: {len(excuse.split())}, chars: {len(excuse)}")
    return save_excuse(excuse)


if __name__ == "__main__":
    raise SystemExit(main())
