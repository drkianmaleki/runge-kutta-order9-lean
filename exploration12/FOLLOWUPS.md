# Corrected copies and follow-up programs of the project

The 171 programs in `programs/` are kept as the model wrote them. Where one of them stopped for a reason of code, left a question, or did not finish, the project wrote a corrected copy or a follow-up program, in December 2026 and on 1 January 2027. Claude wrote them in the project's chat, outside the nine runs. They are kept here with their outputs. The files named `certificate-row-...` are exact forms of last steps that the model's table has on numbers; the folder's `README.md` says what they show.

`run_all.py` runs the 16 of them that are programs of their own, and compares each result with the stored one. The other two, `join_97.py` and `fix_153.py`, built a corrected copy from files of the project. They are kept as records and are not run: `join_97.py` because it reads the two parts of the model's reply in session 97 from a file of the project that is not in this repository; `fix_153.py` because it reads a program from the project's own folders and writes beside them. What they built is compared with the originals in the last section.

## The files

| File | What it is |
|---|---|
| `followups/compute-17-1-corrected.py` | compute-17-1 with the sign correction that session 18 gave |
| `followups/compute-17-1-corrected-b.py` | the same, with one more fix in its builder of random tests |
| `followups/followup-33Be-and-T.py` | an exact follow-up to compute-9-1 on the two candidate values of u |
| `followups/compute-17-1-corrected.log` | output of compute-17-1-corrected.py |
| `followups/compute-17-1-corrected-b.log` | output of compute-17-1-corrected-b.py |
| `followups/followup-33Be-and-T.log` | output of followup-33Be-and-T.py |
| `followups/join_97.py` | joins the two parts in which compute-97-1 had arrived |
| `followups/compute-97-1-joined.py` | compute-97-1, joined from its two parts |
| `followups/compute-97-1-joined.log` | output of compute-97-1-joined.py |
| `followups/shared_factor.py` | why two programs of run 6 could not decide: their two conditions are one. Its output ends with SOME FAIL: two of its eleven checks name what was still open then |
| `followups/shared_factor.log` | output of shared_factor.py (it has no header line) |
| `followups/fix_153.py` | changes one line of compute-153-1 in a copy |
| `followups/compute-153-1-fixed.py` | compute-153-1 with that one line changed |
| `followups/compute-153-1-fixed.log` | output of compute-153-1-fixed.py |
| `followups/diag_157.py` | an exact diagnostic for the two FAIL lines of compute-157-1 |
| `followups/diag_157.log` | output of diag_157.py |
| `followups/compute-2-2-rank.py` | written on 1 January 2027: the three ranks that compute-2-2 was written to print, each computed exactly in three ways, and a measurement of why compute-2-2 does not finish |
| `followups/compute-2-2-rank.log` | output of compute-2-2-rank.py |
| `followups/certificate-row-18.py` | written on 1 January 2027, second version of the same day: an exact form of the last step of row 18 (12 not in T) of the model's table, the condition (R9), which compute-128-1 decides on 60-digit numbers |
| `followups/certificate-row-18.log` | output of certificate-row-18.py |
| `followups/certificate-row-15.py` | written on 1 January 2027: an exact form of the numerical last steps of row 15 of the model's table, which compute-117-1 and compute-118-1 decide on 60-digit numbers |
| `followups/certificate-row-15.log` | output of certificate-row-15.py |
| `followups/certificate-row-14.py` | written on 1 January 2027: an exact form of the numerical last steps of row 14, Frames A and B, of the model's table, which compute-120-1 to compute-125-1 and compute-127-1 decide on 60-digit numbers |
| `followups/certificate-row-14.log` | output of certificate-row-14.py |
| `followups/certificate-row-16.py` | written on 1 January 2027: an exact form of the numerical last steps of row 16 of the model's table, which compute-106-1 to compute-112-1 decide on numbers of 50 to 70 digits |
| `followups/certificate-row-16.log` | output of certificate-row-16.py |
| `followups/certificate-row-13.py` | written on 1 January 2027: an exact form of the numerical last step of row 13 of the model's table, which compute-97-1 (joined: compute-97-1-joined.py) decides on 60-digit numbers |
| `followups/certificate-row-13.log` | output of certificate-row-13.py |
| `followups/certificate-row-7d.py` | written on 1 January 2027: an exact form of the numerical last step of leaf 7d of the model's table, which compute-57-1 decides on 60-digit numbers |
| `followups/certificate-row-7d.log` | output of certificate-row-7d.py |
| `followups/certificate-row-7f.py` | written on 1 January 2027: an exact form of the numerical last step of leaf 7f of the model's table, which compute-70-1 decides on 60-digit numbers |
| `followups/certificate-row-7f.log` | output of certificate-row-7f.py |
| `followups/certificate-row-7c.py` | written on 1 January 2027: an exact form of the numerical last step of leaf 7c of the model's table, which compute-52-1 decides on 50-digit numbers |
| `followups/certificate-row-7c.log` | output of certificate-row-7c.py |

## The stored results

Read off the stored outputs, in the same way as in `PROGRAMS.md`.

| Program | Written | Result | PASS | FAIL | Last line of the output, or the error |
|---|---|---|---|---|---|
| `followups/compute-17-1-corrected.py` | December 2026 | stopped with an error | 0 | 0 | AssertionError |
| `followups/compute-17-1-corrected-b.py` | December 2026 | ran to the end | 0 | 0 | Part 3 OK: (CI) and Lemma 17.2 on 20 random D(1) tableaux (draws breaking the builder precondition skipped) |
| `followups/followup-33Be-and-T.py` | December 2026 | ALL PASS | 4 | 0 | ALL PASS |
| `followups/compute-97-1-joined.py` | December 2026 | ALL PASS | 7 | 0 | ALL PASS |
| `followups/shared_factor.py` | December 2026 | SOME FAIL | 9 | 2 | SOME FAIL |
| `followups/compute-153-1-fixed.py` | December 2026 | ALL PASS | 10 | 0 | Not tested: Theorem 153A (no 12-stage data), Proposition 153C(b), (c). |
| `followups/diag_157.py` | December 2026 | ALL PASS | 5 | 0 | ALL PASS t=1s |
| `followups/compute-2-2-rank.py` | 1 January 2027 | ALL PASS | 9 | 0 | ALL PASS |
| `followups/certificate-row-18.py` | 1 January 2027 | ALL PASS | 11 | 0 | ALL PASS |
| `followups/certificate-row-15.py` | 1 January 2027 | ALL PASS | 14 | 0 | ALL PASS |
| `followups/certificate-row-14.py` | 1 January 2027 | ALL PASS | 25 | 0 | ALL PASS |
| `followups/certificate-row-16.py` | 1 January 2027 | ALL PASS | 24 | 0 | ALL PASS |
| `followups/certificate-row-13.py` | 1 January 2027 | ALL PASS | 10 | 0 | ALL PASS |
| `followups/certificate-row-7d.py` | 1 January 2027 | ALL PASS | 12 | 0 | ALL PASS |
| `followups/certificate-row-7f.py` | 1 January 2027 | ALL PASS | 11 | 0 | ALL PASS |
| `followups/certificate-row-7c.py` | 1 January 2027 | ALL PASS | 12 | 0 | ALL PASS |

## How the corrected copies differ from the originals

Checked by the program that wrote this file, on the files of this folder.

- `followups/compute-17-1-corrected.py` and `programs/compute-17-1.py`: line 2 of the original changed (line 2 of the copy); line 26 of the original changed (line 26 of the copy). Every other line is the same.
- `followups/compute-17-1-corrected-b.py` and `programs/compute-17-1.py`: line 2 of the original changed (line 2 of the copy); line 26 of the original changed (line 26 of the copy); line 50 of the original changed (lines 50 to 51 of the copy); line 68 of the original changed (lines 69 to 71 of the copy). Every other line is the same.
- `followups/compute-153-1-fixed.py` and `programs/compute-153-1.py`: 5 lines added before line 1 of the original (lines 1 to 5 of the copy); line 37 of the original changed (line 42 of the copy). Every other line is the same.
- `followups/compute-97-1-joined.py` and `programs/compute-97-1.py`: after two head lines, lines 3 to 96 of the joined program are lines 4 to 97 of the original, which is all of it except its three head lines and its last line, the line that was cut. The other 54 lines of the joined program stand as one block in the model's account, `account/run-6-sessions-83-to-102.md`.
