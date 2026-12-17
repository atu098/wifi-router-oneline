#!/usr/bin/env python3
"""One line: a Wi-Fi router finally confesses why it dies nightly."""

import os
import sys

# Draft notes for this router confession:
# - The confession must admit intent, not blame the signal:
#   "I fake dying" is the turn that makes it a confession.
# - Final scene is the worst moment everyone recognises,
#   far sharper than a vague "at night" or "when busy".
# - Every night has to be explicit because the brief asks
#   why it dies every night, not why it died once.
# - The 4K movie names the load that survived movie night,
#   so the grudge feels earned rather than generic.
# - Three phones widen the household pile-on in four words
#   and explain why the router feels outnumbered.
# - A fridge begging for firmware is the absurd detail:
#   even appliances now queue for the router's attention.
# - "I deserve" shifts sympathy to the router, which is
#   the deadpan joke: the villain asks for fairness.
# - One dramatic exit mirrors the film it keeps ruining,
#   so the punchline pays off the final-scene setup.
# - Rejected microwave and neighbour-channel drafts: both
#   explain interference, but neither confesses a motive.
LINE = (
    "Fine, I fake dying in the final scene every night — after "
    "carrying your 4K movie, three phones, and a fridge begging "
    "for firmware, I deserve one dramatic exit too."
)


def main() -> int:
    # Gate self-check: UTF-8 text, 1-280 chars, one non-blank line.
    if not 1 <= len(LINE) <= 280:
        print(f"gate fail: {len(LINE)} chars", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("gate fail: not a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
