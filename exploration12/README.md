# The remaining case with 12 stages: the material of an exploration

**This folder is not a proof, and it is not part of the Lean projects.** It holds what an AI model wrote when it worked through the case that Part 2 of this repository leaves, and what its programs gave. It is here so that anyone can read the arguments and run the computations again.

## What this is

Part 2 proves that an explicit Runge–Kutta method of order 9 with 12 stages would have to satisfy $c_{12} = 1$ and $D(1)$. One case remains: the methods that satisfy both. Between 9 and 28 December 2026, Claude Fable 5.2 worked through that case in nine unattended runs, with 169 sessions in all. It split the methods that satisfy $D(1)$ into a table of cases, wrote an argument for each case, and wrote 171 programs that check steps of these arguments. By its own final account no case is left open, and no method of order 9 with 12 stages was found.

That no such method exists was proved in Lean by the three groups named in the main README, between 24 November and 7 December 2026. This exploration ended on 28 December 2026.

## What kind of evidence this is

- **It is the account of one AI model.** It is not a proof, and it has not been verified independently.
- **The model's own list of what stands between its account and a proof** is in `account/final-state-after-session-169.md`. By that list, the last step is a numerical computation and not an exact one in eight rows and sub-rows of its table of cases. In one more row the list does not say whether four of the programs are exact. For one pattern of one row, the last run could not see the earlier texts that the argument rests on.
- **A second reader read only the beginning.** On 11 December 2026 ChatGPT read three texts with the statements on which the later work rests. It gave sixteen verdicts: eight "CORRECT AS WRITTEN" and eight "CORRECT, WITH GAPS I COULD FILL". Nothing that was written after session 59 of the 169 has been read by a second AI model.
- **No person has read it.**
- **It is not formalized in Lean, and it is not written up in one piece.** The account is nine notebooks, as the model wrote them session by session. They include steps that later sessions corrected or replaced.
- **This folder itself** was put together on 1 January 2027 by Claude, with a program, from the files of the project. No second AI model and no person has read it.

## What is here

- `account/`: the model's written account. There is one notebook for each run, with every reply of the model in order, as it wrote it: `run-1-sessions-1-to-16.md` to `run-9-sessions-153-to-169.md`. `final-state-after-session-169.md` is the state that the model wrote at the end of the last run.
- `RUNS.md`: the nine runs, and the 169 sessions with the model's own one-sentence summary of each.
- `programs/`: the 171 programs, byte for byte as the model wrote them. The file `compute-<session>-<number>.py` belongs to that session. The first two lines of each file were added by the program that drove the runs. Their words "NOT RUN" were true when the file was written; the programs were run later.
- `outputs/`: the output of each program as it was stored in December 2026. The first line of a file says how the program ended, how long it took, and with which versions it ran. In that line a person's name was replaced by "the author". Nothing else was changed.
- `PROGRAMS.md`: one line for each program, with its result. `programs.json` holds the same for `run_all.py`.
- `followups/` and `FOLLOWUPS.md`: corrected copies and follow-up programs that the project wrote in December, with their outputs. In the first lines of three of them a person's name was replaced by "the author".
- `run_all.py`: runs the programs again and compares each result with the stored one.
- `MANIFEST.sha256`: the SHA-256 value of every other file in this folder.

## The results of the programs, in short

Of the 171 programs, in December 2026:

- 129 ended with their own line `ALL PASS`;
- 27 ran to the end and printed values, without such a line. These are programs of runs 1 and 2. Whether the values confirm what the session claimed is a matter of reading the output beside the session's text;
- 8 ended with `FAIL` lines;
- 5 stopped with an error;
- 2 did not finish.

What the project's records of December say about the fifteen that did not pass:

- **`compute-2-2` and `compute-6-2` did not finish.** Neither ended within 10 minutes. A second try, with a limit of 60 minutes, was still running when its output so far was copied. These partial outputs are `outputs/compute-2-2-partial.log` and `outputs/compute-6-2-partial.log`. No complete output of these two programs exists.
- **`compute-17-1` stops on its own assertion.** It needed a sign correction that session 18 had already given, and then one fix in its builder of random tests. With both changes (`followups/compute-17-1-corrected-b.py`) it runs to its end, and each of its parts reports OK.
- **`compute-83-1` and `compute-94-1` stop with an error.** Later arguments of the same run replaced what they were meant to check.
- **`compute-97-1` arrived cut in two.** The model's reply came in two parts, and the file holds only the first. Joined from both parts (`followups/compute-97-1-joined.py`), it ends with `ALL PASS`.
- **`compute-85-1`, `compute-89-2`, `compute-90-1`, `compute-91-1` and `compute-92-1` end with `FAIL` lines.** They could not decide the cases they were written for. For two of them, `followups/shared_factor.py` shows why: their two conditions are one and the same. Its own output ends with `SOME FAIL`, because two of its eleven checks name what was still open at that time. Run 7 took these cases up again in other ways, and all 32 of its programs end with `ALL PASS`.
- **`compute-140-1` and `compute-141-1` end with `FAIL` lines.** They were written to decide one remaining piece of row 22 of the table, and both break down on the set of points where it matters. Run 9 took that piece up again with three other eliminations (`compute-156-1`, `compute-164-1`, `compute-169-1`), which pass.
- **`compute-153-1` stops with a Python error,** a method called on a plain integer. With that one line changed (`followups/compute-153-1-fixed.py`) it prints `ALL PASS`, and then names what it does not test.
- **`compute-157-1` prints two `FAIL` lines,** both for reasons of code: a loss of precision in the way it evaluates a polynomial, and a point that should have been left out. `followups/diag_157.py`, an exact diagnostic that the project wrote, finds that the decision the program was written for holds. Nobody else has read that diagnostic.

## How to run the programs again

You need Python 3 with sympy, mpmath and numpy:

```
python -m pip install sympy mpmath numpy
```

Then, from the top folder of the repository:

```
cd exploration12
python run_all.py
```

This runs 169 programs, one after the other, and takes a few minutes. `python run_all.py --jobs 4` runs four at a time. Each program runs as its own process in an empty scratch folder, and nothing in this folder is changed. For each program the command prints how it ended in December and how it ends now, and compares the numbers of `PASS` and `FAIL` lines and the last line of the output.

- **The expected last line,** with the versions named below, is `Result: 10 other input, 159 same.`
- **"other input":** ten programs read a tableau. In December they were given a 13-stage tableau of the project that is not in this repository. `run_all.py` gives them the method `S1` of Part 1 instead and shows their results without comparing them.
- **The programs that fail or stop do so again.** That is the stored result, and `run_all.py` reports it as "same".
- **The two programs that did not finish** are left out. `python run_all.py --slow --limit 7200` includes them and can take hours.
- **Other versions.** Some programs use random numbers, and some compute with many digits. With other versions of Python or of the libraries, an output can differ.

`python run_all.py --run 7` runs the programs of one run, and `python run_all.py --only 169-1` a single one.

## What was run again when this folder was put together

In December 2026 the programs ran in a Linux environment on the author's computer, with Python 3.10.12, sympy 1.14.0, mpmath 1.3.0 and numpy 2.2.6.

On 1 January 2027, `run_all.py` was run once from this folder for all 169 programs that had finished in December, on the same computer and in the same environment. 159 of them ended the same way, with the same numbers of `PASS` and `FAIL` lines and the same last line. The other 10 are the tableau programs, which ran to the end on the method `S1`.

It has not been run on a second computer or with other versions.

## How to read the account

- **Start with `account/final-state-after-session-169.md`.** It is one page: the result as the model states it, and its list of what a complete proof would still need.
- **Then the table of cases.** The model's full summary is in the last notebook: the table of cases in section 3.3 of session 168, and the chains of arguments in section 3.2 of session 169.
- **Names.** A label such as "Theorem 59A" or "Lemma 169.1" means a statement of session 59 or of session 169. The model names its programs by letters, such as "Script FN"; the files are named by session, such as `compute-169-1.py`. "Row 23", the case $c_{12} \neq 1$, is the case that Part 2 of this repository settles.
- **`RUNS.md`** gives one sentence for each session, which helps to find the session in which a case was treated.

## What is not here

- The instructions that the model was given for each run, and the logs of the runs.
- The project's day-by-day records of December, on which the list of the fifteen programs above rests.
- The 13-stage tableau that ten programs were given in December.
