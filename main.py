#!/usr/bin/env python3
"""The Comment Above the Code — make.fun entry.

Writes one funny, painfully honest line to /output/entry.txt: the comment a
developer left above fragile production code. Gate: UTF-8, 1-200 chars.

Tournament (specificity / surprise / freshness, each 1-5):
 1. Do not refactor, nobody understands it, includes me ........ 4/3/3 = 10
 2. Change one line, three features break, emails prove it ...... 5/4/4 = 13
 3. Marked temporary in 2019, more dependents than the CEO ...... 5/5/4 = 14
 4. Tried to fix it once, rollback 6 hours, HR got involved ..... 4/4/4 = 12
 5. Deleting this comment deletes the only documentation ........ 4/4/3 = 11
 6. Touch this and payments stop, I touched it once ............. 5/4/4 = 13
 7. Written at 3am by someone who left, chair kept empty ........ 4/3/3 = 10
 8. Tests pass because the same person wrote them. It was me .... 4/4/4 = 12
 9. Survived four rewrites, two acquisitions, one sworn fixer ... 5/3/4 = 12
10. If this breaks, blame the intern from 2017, now our CTO ..... 4/5/4 = 13

Winner is #3: a real, recognisable failure (a "temporary" fix that became
load-bearing), a turn nobody sees coming (more dependents than the CEO),
and the punchline lands on the last few words. At 78 chars it sits 122
chars inside the 200-char gate, so nothing is padded for length. It dodges
the flooded moves the judge warns about: no off-by-one, no who-wrote-this,
no no-comments cliche. The "//" prefix is part of the line so it reads like
a comment actually left in a codebase.
"""

import argparse
import os
import sys

ENTRY = "// This was marked temporary in 2019. It now has more dependents than the CEO."

CANDIDATES = [
    ("// Do not refactor. It works because nobody understands it, and that includes me.", 4, 3, 3),
    ("// Change one line in here and three unrelated features break. I have the emails to prove it.", 5, 4, 4),
    ("// This was marked temporary in 2019. It now has more dependents than the CEO.", 5, 5, 4),
    ("// I tried to fix this once. The rollback took 6 hours and HR got involved.", 4, 4, 4),
    ("// WARNING: deleting this comment deletes the only documentation. The code is the documentation, and it lies.", 4, 4, 3),
    ("// Touch this and payments stop. I know, because I touched it once.", 5, 4, 4),
    ("// This was written at 3am by someone who has since left. We keep their chair empty out of respect.", 4, 3, 3),
    ("// The tests pass because the tests were written by the same person who wrote this. It was me.", 4, 4, 4),
    ("// This code has survived four rewrites, two acquisitions, and one developer who swore he would fix it.", 5, 3, 4),
    ("// If this breaks, blame the intern from 2017. He is now our CTO.", 4, 5, 4),
]


def check_entry():
    """Validate the entry against the gate: UTF-8, 1-200 chars, not only whitespace."""
    raw = ENTRY.encode("utf-8")
    chars = len(ENTRY)
    ok = 1 <= chars <= 200 and ENTRY.strip() != ""
    print(f"entry: {ENTRY}")
    print(f"chars: {chars} (gate 1-200), bytes: {len(raw)}, words: {len(ENTRY.split())}")
    print(f"gate margin: {200 - chars} chars spare")
    print("VALID" if ok else "INVALID")
    return ok


def run_tournament():
    print("candidate tournament (specificity / surprise / freshness):")
    best = None
    for i, (line, spec, surp, fresh) in enumerate(CANDIDATES, 1):
        total = spec + surp + fresh
        mark = " <-- winner" if line == ENTRY else ""
        print(f"{i:2}. {spec}/{surp}/{fresh} = {total:2}  ({len(line)} chars)  {line}{mark}")
        if best is None or total > best[0]:
            best = (total, i)
    print(f"winner: #{best[1]} with {best[0]} points")
    return best


def main():
    parser = argparse.ArgumentParser(description="Write the comment-above-the-code entry.")
    parser.add_argument("--check", action="store_true", help="validate the entry against the gate")
    parser.add_argument("--self-test", action="store_true", help="write entry twice and compare bytes")
    parser.add_argument("--tournament", action="store_true", help="print the candidate tournament table")
    parser.add_argument("--out", default="/output/entry.txt", help="where to write the entry")
    args = parser.parse_args()

    if args.tournament:
        run_tournament()
        return 0
    if args.check:
        return 0 if check_entry() else 1
    if args.self_test:
        os.makedirs(os.path.dirname(args.out), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        with open(args.out, "rb") as f:
            first = f.read()
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        with open(args.out, "rb") as f:
            second = f.read()
        print("byte-identical" if first == second else "MISMATCH")
        return 0 if first == second and first == ENTRY.encode("utf-8") else 1

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
