#!/usr/bin/env python3
"""join_97.py -- rebuild Script CW of session 97 from the two parts of its reply.

Written by Claude (Opus 5.5) on 16 December 2026, shortly before 22:00 Central.  Session 97's output ran past one message.
The first part ends inside the script, in the middle of the line `rts = list(set(sp`; the second part opens a new
python block whose first line is the model's note "(continuation: this line replaces the cut line ...)" and goes on
with the rest of the script.  The driver kept both parts (texts-97.json), but compute-97-1.py was cut at the break, so
it ends in a SyntaxError.  This builder joins the two code pieces exactly as the note says: the first piece without
its cut last line, then the second piece, unchanged.  It changes no other character, and writes
scripts/compute-97-1-joined.py.  Run from this folder:  ..\\..\\.venv\\Scripts\\python.exe join_97.py
"""
import hashlib, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SESS = os.path.join(os.path.dirname(HERE), "fable-12stage-2026-12-16", "sessions")
parts = json.load(open(os.path.join(SESS, "texts-97.json"), encoding="utf-8"))
assert len(parts) == 2, len(parts)
p0, p1 = parts
start = p0.rindex("```python\n") + len("```python\n")
code0 = p0[start:]
assert "```" not in code0, "the first part's code block is closed: not the case this builder is for"
lines0 = code0.split("\n")
assert lines0[-1].strip() == "rts = list(set(sp", repr(lines0[-1])
assert p1.startswith("```python\n"), repr(p1[:20])
code1 = p1[len("```python\n"):p1.index("```", len("```python\n"))]
lines1 = code1.split("\n")
assert "continuation: this line replaces the cut line" in lines1[0], lines1[0]
assert lines1[1].strip().startswith("rts = list(set(sp.real_roots(") and lines1[1].startswith(lines0[-1][:len(lines0[-1]) - len(lines0[-1].lstrip())]), lines1[1]
joined = "\n".join(lines0[:-1] + lines1)
head = ("# Joined by join_97.py from the two parts of session 97's reply (texts-97.json): the first part's code without its\n"
        "# cut last line, then the continuation block, unchanged.  Nothing else differs from what the model wrote.\n")
os.makedirs(os.path.join(HERE, "scripts"), exist_ok=True)
out = os.path.join(HERE, "scripts", "compute-97-1-joined.py")
with open(out, "w", encoding="utf-8", newline="\n") as fh:
    fh.write(head + joined)
compile(head + joined, out, "exec")
print("written", out, len(joined), "characters,", joined.count("\n") + 1, "lines; sha256",
      hashlib.sha256((head + joined).encode("utf-8")).hexdigest()[:12])
