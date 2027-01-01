# The remaining case with 12 stages: the material of an exploration

**This folder is not a proof, and it is not part of the Lean projects.** It holds what an AI model wrote when it worked through the case that Part 2 of this repository leaves, and what its programs gave. It is here so that anyone can read the arguments and run the computations again.

## What this is

Part 2 proves that an explicit Runge–Kutta method of order 9 with 12 stages would have to satisfy $c_{12} = 1$ and $D(1)$. One case remains: the methods that satisfy both. Between 9 and 28 December 2026, Claude Fable 5.2 worked through that case in nine unattended runs, with 169 sessions in all. It split the methods that satisfy $D(1)$ into a table of cases, wrote an argument for each case, and wrote 171 programs that check steps of these arguments. By its own final account no case is left open, and no method of order 9 with 12 stages was found.

That no such method exists was proved in Lean by the three groups named in the main README, between 24 November and 7 December 2026. This exploration ended on 28 December 2026.

## What kind of evidence this is

- **It is the account of one AI model.** It is not a proof, and it has not been verified independently.
- **The model's own list of what stands between its account and a proof** is in `account/final-state-after-session-169.md`. By that list, the last step is a numerical computation and not an exact one in eight rows and sub-rows of its table of cases. In one more row the list does not say whether four of the programs are exact. For one pattern of one row, the last run could not see the earlier texts that the argument rests on. Since 1 January 2027 the project writes exact forms of those eight last steps, one row at a time. The section "Exact certificates for the numerical endings" says how far that is.
- **A second reader read only the beginning.** On 11 December 2026 ChatGPT read three texts with the statements on which the later work rests. It gave sixteen verdicts: eight "CORRECT AS WRITTEN" and eight "CORRECT, WITH GAPS I COULD FILL". Nothing that was written after session 59 of the 169 has been read by a second AI model.
- **No person has read it.**
- **It is not formalized in Lean, and it is not written up in one piece.** The account is nine notebooks, as the model wrote them session by session. They include steps that later sessions corrected or replaced.
- **Running the programs again does not change any of these points.** It shows that the programs give today what they gave when their results were stored. It does not show that an argument is complete, or that a program checks what its argument needs.
- **This folder itself** was put together on 1 January 2027 by Claude, with a program, from the files of the project. Later on the same day Claude added what the section "What was run on 1 January 2027" describes. No second AI model and no person has read the folder.

## What is here

- `account/`: the model's written account. There is one notebook for each run, with every reply of the model in order, as it wrote it: `run-1-sessions-1-to-16.md` to `run-9-sessions-153-to-169.md`. `final-state-after-session-169.md` is the state that the model wrote at the end of the last run.
- `RUNS.md`: the nine runs, and the 169 sessions with the model's own one-sentence summary of each.
- `programs/`: the 171 programs, byte for byte as the model wrote them. The file `compute-<session>-<number>.py` belongs to that session. The first two lines of each file were added by the program that drove the runs. Their words "NOT RUN" were true when the file was written; the programs were run later.
- `outputs/`: the output of each program as it was stored in December 2026. The first line of a file says how the program ended, how long it took, and with which versions it ran. In that line a person's name was replaced by "the author". Nothing else was changed. Two files are of 1 January 2027 and come from the two programs that had not finished in December: `compute-6-2.log` and `compute-2-2-partial-2027-01-01.log`.
- `outputs-public-input/`: the outputs of the ten programs that read a tableau, as they ran on 1 January 2027 on the methods of Part 1.
- `PROGRAMS.md`: one line for each program, with its result. `programs.json` holds the same for `run_all.py`.
- `followups/` and `FOLLOWUPS.md`: corrected copies and follow-up programs that the project wrote in December 2026 and on 1 January 2027, with their outputs. In the first lines of three of them a person's name was replaced by "the author". The files named `certificate-row-...` are the exact certificates.
- `run_all.py`: runs the programs and the follow-up programs again and compares each result with the stored one.
- `MANIFEST.sha256`: the SHA-256 value of every other file in this folder.

## The results of the programs, in short

Of the 171 programs, in December 2026:

- 129 ended with their own line `ALL PASS`;
- 27 ran to the end and printed values, without such a line. These are programs of runs 1 and 2. Whether the values confirm what the session claimed is a matter of reading the output beside the session's text;
- 8 ended with `FAIL` lines;
- 5 stopped with an error;
- 2 did not finish.

What the project's records say about the fifteen that did not pass:

- **`compute-2-2` and `compute-6-2` did not finish in December.** Neither ended within 10 minutes. A second try, with a limit of 60 minutes, was still running when its output so far was copied. These partial outputs are `outputs/compute-2-2-partial.log` and `outputs/compute-6-2-partial.log`. On 1 January 2027 both were started again.
  - **`compute-6-2` ended after 33 minutes.** It is a numerical search from random starting values. For five random sets of nodes, each in two branches that it calls `S1` and `S0`, it looks for a root of six equations and prints what it finds. In branch `S1` it found a root for all five sets, and in branch `S0` for one. For the other four it prints "no root found in 300 tries". It has no `PASS` line. Its complete output is `outputs/compute-6-2.log`, and the partial output of December is the beginning of it, line for line.
  - **`compute-2-2` does not finish.** Its last step asks sympy's `Matrix.rank()` for the rank of a 36 by 33 matrix of rational numbers, at three points. That method eliminates without dividing by the pivot, and the numbers grow: on the first matrix the largest numerator or denominator has 99 bits at the start and 157,704 bits after 20 of the 33 steps. On the author's computer the first 22 columns took 18 seconds, 3.3 times as long as the first 21. The project stopped the program after 33 minutes (`outputs/compute-2-2-partial-2027-01-01.log`). `followups/compute-2-2-rank.py` holds this measurement. It also computes the three ranks exactly, in three ways. Each rank is 33, the value that `compute-2-2` says it expects.
- **`compute-17-1` stops on its own assertion.** It needed a sign correction that session 18 had already given, and then one fix in its builder of random tests. With both changes (`followups/compute-17-1-corrected-b.py`) it runs to its end, and each of its parts reports OK.
- **`compute-83-1` and `compute-94-1` stop with an error.** Later arguments of the same run replaced what they were meant to check.
- **`compute-97-1` arrived cut in two.** The model's reply came in two parts, and the file holds only the first. Joined from both parts (`followups/compute-97-1-joined.py`), it ends with `ALL PASS`.
- **`compute-85-1`, `compute-89-2`, `compute-90-1`, `compute-91-1` and `compute-92-1` end with `FAIL` lines.** They could not decide the cases they were written for. For two of them, `followups/shared_factor.py` shows why: their two conditions are one and the same. Its own output ends with `SOME FAIL`, because two of its eleven checks name what was still open at that time. Run 7 took these cases up again in other ways, and all 32 of its programs end with `ALL PASS`.
- **`compute-140-1` and `compute-141-1` end with `FAIL` lines.** They were written to decide one remaining piece of row 22 of the table, and both break down on the set of points where it matters. Run 9 took that piece up again with three other eliminations (`compute-156-1`, `compute-164-1`, `compute-169-1`), which pass.
- **`compute-153-1` stops with a Python error,** a method called on a plain integer. With that one line changed (`followups/compute-153-1-fixed.py`) it prints `ALL PASS`, and then names what it does not test.
- **`compute-157-1` prints two `FAIL` lines,** both for reasons of code: a loss of precision in the way it evaluates a polynomial, and a point that should have been left out. `followups/diag_157.py`, an exact diagnostic that the project wrote, finds that the decision the program was written for holds. Nobody else has read that diagnostic.

`FOLLOWUPS.md` lists the follow-up programs with their stored results, and says line by line how each corrected copy differs from its original.

## Exact certificates for the numerical endings

By the model's own table (session 168, section 3.3), eight leaves end on numbers: their last step is a value computed with 50 to 70 digits at algebraic points. On 1 January 2027 the project began to write exact forms of these last steps, as follow-up programs. Claude writes them in the project's chat, with the device that the model itself had prepared for this (its Lemma 142.1 and `compute-142-1`). Nobody else has read them.

An exact certificate changes one thing: the last step of that leaf no longer rests on rounding. It does not check the arguments that lead to that step. Those stay the account of one model, as the section "What kind of evidence this is" says.

| Leaf of the table | Where the numerical step is | Exact certificate |
|---|---|---|
| 18, with 12 not in T | the condition (R9), in `compute-128-1` | `followups/certificate-row-18.py`, 1 January 2027 |
| 15 | (R9), and `compute-117-1`, `compute-118-1` | none yet |
| 14, Frames A and B | (R9), and `compute-121-1` to `compute-125-1` | none yet |
| 16 | `compute-106-1` to `compute-112-1` | none yet |
| 13 | `compute-97-1` | none yet |
| 7d | `compute-57-1` | none yet |
| 7f | `compute-70-1` | none yet |
| 7c | `compute-52-1` | none yet |

**Row 18, with 12 not in T.** The model's program takes the common points of two curves, forms six nodes and a quadrature rule on them, and finds with 60 digits that a sum called (R9) is not zero, in both orders of two of the nodes, at both real points. The certificate shows the same without rounding. The points belong to an irreducible polynomial of degree 12. Over the field that this polynomial defines, the product of (R9) over the two orders is one element, and that element is not zero. So (R9) is not zero in either order at any of the twelve roots, real or complex. A second, independent computation encloses (R9) at the two real roots in intervals that exclude zero. It agrees with the first to 40 digits and reproduces the model's four numbers. Not tested: the lemmas of session 128 that lead to (R9), and why the points of the other factor of the resultant need no test.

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

This runs 169 of the 171 programs and then the 9 follow-up programs, one after the other, and takes a few minutes. `python run_all.py --jobs 4` runs four at a time. Each program runs as its own process in an empty scratch folder, and nothing in this folder is changed. For each program the command prints how it ended when its result was stored and how it ends now, and compares the numbers of `PASS` and `FAIL` lines and the last line of the output.

- **The last lines on the author's computer** are `Result for the 169 programs: 169 same.` and `Result for the 9 follow-up programs: 9 same.` On another computer a few of the programs that print floating-point numbers can show "same verdict" instead of "same". The last digits of such numbers depend on the processor, on the versions of the libraries, and on how numpy's linear algebra is set up.
- **"same verdict"** means that a program ended in the same way, with the same numbers of `PASS` and `FAIL` lines, and that only its last line differs. This happens where the last line holds a time or the last digits of a floating-point number.
- **The programs that fail or stop do so again.** That is the stored result, and `run_all.py` reports it as "same".
- **The ten programs that read a tableau** are given the methods of Part 1, from the folder `coefficients/` of this repository. A program that reads one tableau gets the method `S1`. `compute-49-1` reads a folder of tableaux and gets all 19 entries. The results are compared with `outputs-public-input/`. What these programs gave in December, on tableaux of the project that are not in this repository, is in `outputs/`.
- **`compute-6-2`** took 33 minutes on the author's computer and is left out. `python run_all.py --slow` includes it.
- **`compute-2-2`** is left out because it does not finish. `followups/compute-2-2-rank.py` is one of the follow-up programs that `run_all.py` runs, and it gives the three ranks.
- **Other versions.** Some programs use random numbers, and some compute with many digits. With other versions of Python or of the libraries, an output can differ.

`python run_all.py --run 7` runs the programs of one run, `python run_all.py --only 169-1` a single one, and `python run_all.py --followups` only the follow-up programs.

## What was run on 1 January 2027

In December 2026 the programs ran in a Linux environment on the author's computer, with Python 3.10.12, sympy 1.14.0, mpmath 1.3.0 and numpy 2.2.6. On 1 January 2027 the following was run. The first four points were run on the same computer and in the same environment.

- **The programs that had finished in December.** `run_all.py` ran all 169. The 159 that read no file each ended as in December, with the same numbers of `PASS` and `FAIL` lines and the same last line.
- **The ten programs that read a tableau** were run on the methods of Part 1, and their outputs were stored in `outputs-public-input/`. Nine ran to the end and printed values. `compute-49-1` printed 59 `PASS` lines and `ALL PASS`. `PROGRAMS.md` has a table of them.
- **The follow-up programs.** The seven of December were run again, and each gave its stored result. The other two, `compute-2-2-rank.py` and `certificate-row-18.py`, were written and run on this day.
- **The two programs that had not finished in December,** as the section above tells.
- **A second computer.** `run_all.py` was then run from a copy of this folder on another computer, under Linux with Python 3.13.18, sympy 1.14.0, mpmath 1.3.0 and numpy 2.5.3. Its last lines were `Result for the 169 programs: 168 same, 1 same verdict.` and `Result for the 9 follow-up programs: 9 same.` The one program with "same verdict" is `compute-15-1`, whose last line holds floating-point numbers of the size of rounding errors. `compute-6-2` was not run there.

It has not been run under Windows or macOS, and not with another version of sympy or of mpmath.

## How to read the account

- **Start with `account/final-state-after-session-169.md`.** It is one page: the result as the model states it, and its list of what a complete proof would still need.
- **Then the table of cases.** The model's full summary is in the last notebook: the table of cases in section 3.3 of session 168, and the chains of arguments in section 3.2 of session 169.
- **Names.** A label such as "Theorem 59A" or "Lemma 169.1" means a statement of session 59 or of session 169. The model names its programs by letters, such as "Script FN"; the files are named by session, such as `compute-169-1.py`. "Row 23", the case $c_{12} \neq 1$, is the case that Part 2 of this repository settles.
- **`RUNS.md`** gives one sentence for each session, which helps to find the session in which a case was treated.

## What is not here

- The instructions that the model was given for each run, and the logs of the runs.
- The project's day-by-day records of December, on which the list of the fifteen programs above rests.
- The tableaux that ten programs were given in December: for nine of them one 13-stage tableau of the project, and for `compute-49-1` a folder of 48 tableaux.
