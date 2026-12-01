"""The Monday Morning Commit Message.

Writes one single-sentence git commit message to /output/entry.txt
explaining why production broke on Monday morning, and self-validates
the house gate: UTF-8 text of 1 to 200 characters, not whitespace-only.

Strategy
--------
Judge criteria, most important first: (1) reads as a git commit message
explaining why production broke on Monday morning; (2) earns a real
laugh through surprise, a sharp reversal, or a well-aimed exaggeration;
(3) keeps the excuse plausible, like something an engineer would
actually type; (4) reaches the joke quickly, readable in one glance;
(5) feels new, not the oldest excuse in the book. Tie-break: fewer
bytes wins, so the line stays short.

The line: the safety net itself takes weekends off. A cron restarts
production every night -- except it only runs on weekdays, so Monday
inherits whatever died over the weekend. One specific culprit, one
sharp reversal (the thing that keeps prod alive is the thing that
took the weekend off), plausible enough to type at 9am on a Monday,
and fresh: the early field leans on Friday deploys, a laptop, and an
autoscaler, not on the restart job observing weekends.

Verification: run this file twice and compare md5 of
/output/entry.txt -- output is deterministic.
"""

import os
import sys

ENTRY = (
    "fix: prod broke Monday because the cron that restarts it "
    "every night takes weekends off"
)


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    chars = len(written)
    nbytes = len(written.encode("utf-8"))
    if written != ENTRY:
        print("FAIL: written content differs from ENTRY", file=sys.stderr)
        return 1
    if not (1 <= chars <= 200):
        print(f"FAIL: {chars} characters, outside 1-200", file=sys.stderr)
        return 1
    if not written.strip():
        print("FAIL: entry is whitespace only", file=sys.stderr)
        return 1
    if "\n" in written.strip():
        print("FAIL: entry is not a single line", file=sys.stderr)
        return 1
    print(f"OK: {chars} characters, {nbytes} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
