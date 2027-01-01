#!/usr/bin/env python3
"""fix_153.py -- make a copy of Script EX (compute-153-1.py, session 153 of the ninth run) that can run.

Written by Claude (Fable 5.2) on Monday 28 December 2026 at about 11:10 Central, after the run of the ninth run's 17
scripts that the author approved at 11:00.

Why.  Script EX stops in its part B with

    AttributeError: 'int' object has no attribute 'subs'

Root cause: in lemma_pattern() the list of equations ends with  sum(D2[l]*a[l][j] for l in range(j+1, s))  for every
column j.  For the last column the range is empty, Python's sum() then returns the plain integer 0, and line 37 calls
.subs() on that integer.  The entry is the equation 0 = 0; the next line of the script drops it.

What this does.  It copies the script and changes that one line, so that the entry is turned into a sympy zero first
(sp.sympify).  No test changes.  The original file is not touched; it stays the record of what session 153 proposed.

  python fix_153.py        (writes fixed/compute-153-1-fixed.py and prints both SHA-256 values)
"""
import hashlib, os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "fable-12stage-2026-12-27-run9", "sessions", "compute-153-1.py")
DST = os.path.join(HERE, "fixed", "compute-153-1-fixed.py")
OLD = "        sub = [sp.expand(e.subs(b[k], 1)) for e in eqs]\n"
NEW = "        sub = [sp.expand(sp.sympify(e).subs(b[k], 1)) for e in eqs]\n"
HEAD = (
    "# COPY of compute-153-1.py (Script EX, session 153) with ONE line changed; made by fix_153.py on 28 December 2026.\n"
    "# The original stops in part B with \"AttributeError: 'int' object has no attribute 'subs'\": for the last column\n"
    "# the sum over later stages is empty, Python's sum() returns the plain integer 0, and the script calls .subs on it.\n"
    "# The changed line wraps that entry in sp.sympify(). The entry is the equation 0 = 0 and is dropped on the next\n"
    "# line, so no test changes. Everything below this header is the original text.\n")


def main():
    src = open(SRC, encoding="utf-8").read()
    assert src.count(OLD) == 1, "the line to change is not there exactly once"
    out = HEAD + src.replace(OLD, NEW)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(out)
    changed = [i for i, (p, q) in enumerate(zip(src.splitlines(), out.splitlines()[HEAD.count("\n"):]), 1) if p != q]
    print("original", hashlib.sha256(src.encode("utf-8")).hexdigest()[:12], len(src.splitlines()), "lines")
    print("copy    ", hashlib.sha256(out.encode("utf-8")).hexdigest()[:12], len(out.splitlines()), "lines;",
          "lines of the original that differ:", changed)


if __name__ == "__main__":
    main()
