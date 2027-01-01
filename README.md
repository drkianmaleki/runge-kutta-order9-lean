# Explicit Runge–Kutta methods of order 9 with 13 stages and rational coefficients, checked in Lean 4

This repository holds 18 explicit Runge–Kutta methods with 13 stages and exact rational coefficients. It also holds a Lean 4 project in which Lean's kernel has checked that each of them has order exactly 9 and carries two embedded pairs, of orders 9(7) and 9(8), and that two general statements about such methods hold. The Lean project needs Lean 4.37.1 and nothing else: no Mathlib.

A person set the method of this work and directed it, and AI models carried out a large part of it. The section "Who did what" has the details. This README itself was written by Claude (Fable 5.2, an AI model made by Anthropic) on 31 December 2026, from the records of the project, and the author of the repository read it before it was published. Please read the section "What this does not say" before quoting anything from here.

A second part, on explicit Runge–Kutta methods of order 9 with 12 stages, is in preparation and will be added when its Lean proofs are complete.

## What is here

- `rk13/`: the Lean project.
- `coefficients/`: the numbers of each entry as plain JSON, for use outside Lean.
- `tools/export_coefficients.py`: writes those JSON files from the Lean files, and compares them.
- `MANIFEST.sha256`: the SHA-256 value of every file in `rk13/`, `coefficients/` and `tools/`.
- `LICENSE`: the MIT license.

## What Lean has checked

There are 21 theorems. `rk13/Closed13.lean` lists them, each with its proof and without any hypothesis.

### 19 statements about the entries

The entries are `S1`, `EQ1`, `W2`, `S6`, `N1`, `T1`, `T2`, `T3`, `H1`, `H2`, `H2eq`, `DT1`, `R4`, `X4`, `C4`, `E5`, `R5` and `X5`, which are 18 different methods, and `S1cert`, which is the method `S1` with other parameters for its two pairs. The names are labels of the project and mean nothing more. For each entry, the statement `Spec13.Member_<name>` says:

- **The method.** The tableau has 13 stages, it is explicit (the matrix is strictly lower triangular), and the stored nodes are its row sums. It has order exactly 9: it satisfies the order conditions of all 486 rooted trees with at most 9 vertices, and it fails every one of the 719 conditions of order 10.
- **The 9(7) pair.** A second row of weights on the same 13 stages satisfies all conditions up to order 7 and fails every one of the 115 conditions of order 8.
- **The 9(8) pair.** The tableau with one more stage, which the weights of the method do not use, still has order exactly 9. A third row of weights on its 14 stages satisfies all conditions up to order 8 and fails every one of the 286 conditions of order 9.
- **The formulas.** Both pairs are what two closed formulas give for the four parameters stored with the entry, and the method satisfies the two hypotheses (H1) and (H2) below.

### Two general statements

Both are in `rk13/RK/Targets.lean`, and both speak about tableaux and parameters with rational entries. They use a row that is defined from the tableau $(A, b)$ with nodes $c$:

```math
\delta_1(j) = \sum_i b_i c_i a_{ij} - \frac{b_j \, (1 - c_j^2)}{2}
```

- `RK.FreePairStatement`: if a tableau satisfies the order conditions up to order $p + 2$, then for every number $\theta$ the weights $b + \theta \delta_1$ satisfy the order conditions up to order $p$.
- `RK.Pair98Statement`: let $M$ be an explicit method that satisfies the order conditions up to order 9, and (H1) and (H2). Let $\xi$ be a number that is not one of the eight nodes named in (H1). Then, for all numbers $\alpha$ and $\lambda$: the tableau with the extra stage (`extend14`) satisfies the conditions up to order 9; the weights `pair98Weights` satisfy the conditions up to order 8 on it; and for $\lambda \neq 0$ these weights do not satisfy all conditions up to order 9.

The two hypotheses use the number

```math
\kappa = \sum_j \delta_1(j) \, c_j^7
```

- (H1): the stages $j$ with $\delta_1(j) \neq 0$ have exactly eight distinct nodes, and $\kappa \neq 0$.
- (H2): at every stage $j$ with $\delta_1(j) \neq 0$,

```math
(Ac)_j = \frac{c_j^2}{2}, \qquad (Ac^2)_j = \frac{c_j^3}{3}, \qquad (A(Ac))_j = \frac{c_j^3}{6}
```

The formulas for the extra stage and for the two rows of weights are in `rk13/RK/Formulas.lean`, which is 100 lines long.

## How it was checked

- **On a Windows PC, with Lean 4.37.1** (30 and 31 December 2026): Lean compiled all 21 proofs, and Lean's separate checker, `leanchecker`, read back from disk and accepted the 109 compiled files that the proofs rest on. The other four files only import or restate: `RK.lean`, `RK/All.lean`, `RKExtra.lean` and `Closed13.lean`.
- **This repository as it stands, built from nothing on Linux** (31 December 2026), with a compiler built from the source of Lean 4.37.1 (the first stage of the tag `v4.37.1`, which calls itself 4.37.0-pre): `lake build` ran 233 jobs in 3 minutes 20 seconds on two processor cores, and one file needed at most about 1.2 GB of memory. `leanchecker` then accepted all 113 files, in 2 minutes.
- **The axioms.** `rk13/Audit.lean` prints the axioms behind each of the 21 theorems. For every one they are `propext`, `Classical.choice` and `Quot.sound`, the three standard axioms of Lean. No proof uses `sorry`, and none relies on compiled code (`native_decide`).

A proof in Lean shows that a statement follows from the definitions as they are typed. Whether the typed definitions say what is meant is a separate question, and it is answered by reading them. The files to read are short: `RK/Defs.lean` (tableau, rooted trees, order conditions), `RK/Pairs.lean`, `RK/Formulas.lean`, `RK/Targets.lean` and `Spec13/Members.lean`, about 500 lines together.

## What this does not say

- **No person has refereed the definitions or the statements yet** (31 December 2026). Two AI models compared them with the text they were typed from, an unpublished report of the project: Claude, and ChatGPT as a second reader. That is not a referee's reading. The next five points come from these readings.
- **Rational numbers only.** The two general statements are typed and proved for tableaux and parameters with rational entries. The report states them for real numbers, and the real form does not follow from the rational one by logic alone.
- **`RK.Pair98Statement` does not say that the node of the new stage is $\xi$.** The report's theorem does. For the 19 entries it can be read off: Lean proves that the nodes of the 14-stage tableau are the stored list, and the last number of that list is the stored $\xi$.
- **`RK.FreePairStatement` does not say that the weights $b + \theta \delta_1$ differ from $b$.** The comment above it in `RK/Targets.lean` ("carries a second formula") says a little more than the statement. For the 19 entries the statements do say it: the 9(7) weights fail every condition of order 8, and $b$ satisfies them all. The statement is also a little wider than the report's proposition, which asks for an explicit method and for $p$ of at least 3; Lean proved the wider form.
- **`IsEmbeddedPair` does not ask that the second order is lower than the first.** It is used here only with the orders 9 and 7, and 9 and 8.
- **`Explicit` and `HasOrder` alone do not ask that the lists of a tableau have the right lengths.** `WellFormed` does, and each of the 21 statements asks for it: the two general statements as a hypothesis, and the 19 others as a part of the claim.
- **"Order" means the order conditions.** A tableau has order $p$ here if it satisfies the order condition of every rooted tree with at most $p$ vertices. That these conditions give a method that converges with order $p$ is Butcher's classical theorem, which is not proved in this project.
- **No claim of novelty is made here.**
- **No comparison with other methods is made here.** These are Runge–Kutta methods like any other, and they can be used as such. This repository proves their order; it does not compare their accuracy or their cost with those of other methods.
- **Nothing here is about fewer than 13 stages.**
- **Some comments in the Lean files are older than the proofs, or name things that are not here.** The head of `RK/Targets.lean` says that its two statements are not proved; they are, in `Proofs13/T13_001.lean` and `Proofs13/T13_002.lean`. In `lakefile.toml`, "Trusted: a person reads them" names the role of a file in the project's checking harness, a file that is meant for a person to read and that the proving model may not change; it does not say that the reading has happened. Comments also name `SPEC.md`, `FABLE-BRIEF.md`, "the report", `tools/gen_lean.py`, `tools/judge.py`, "the harness" and "the judge", which belong to the project and are not in this repository. The Lean files are kept byte for byte as they were checked, so these comments were not edited.

## How to check it yourself

1. Install `elan`, the Lean version manager: https://github.com/leanprover/elan . The file `rk13/lean-toolchain` selects Lean 4.37.1.
2. Go into the Lean project and build it:

   ```
   cd rk13
   lake build
   ```

   Two warnings appear, a deprecated name in `RK/Trees.lean` and an unused name in `Proofs13/T13_002.lean`. On another machine the time can differ a good deal from the one given above.

3. Build the file with the 21 theorems:

   ```
   lake build Closed13
   ```

4. Print the axioms behind each theorem:

   ```
   lake env lean Audit.lean
   ```

5. Compare the files with the manifest, from the top folder (Linux; on macOS `shasum -a 256 -c MANIFEST.sha256`):

   ```
   sha256sum -c MANIFEST.sha256
   ```

   `.gitattributes` keeps git from changing line ends, so the values hold on every system.

## The coefficients as plain text

`coefficients/<name>.json` holds the numbers of one entry as exact fractions, written as strings such as `"3/8"`:

- `method`: the matrix `A` (13 rows of 13), the weights `b` and the nodes `c`;
- `pair_9_7`: the second row of weights, `b_hat`, on the same 13 stages;
- `pair_9_8`: the matrix `A` (14 rows of 14), the weights `b`, the nodes `c`, and the third row of weights, `b_hat`;
- `parameters`: the four numbers `t`, `xi`, `alpha` and `lam` of the two formulas.

These files are a convenience. What Lean checked is `rk13/RK/Data/<name>.lean`. The JSON files were written from those Lean files by `tools/export_coefficients.py`, which reads them as text, and this command compares them again (Python 3.8 or later, nothing else):

```
python tools/export_coefficients.py --check
```

## What is where in the Lean project

- `RK/Defs.lean`, `RK/Trees.lean`, `RK/Canon.lean`, `RK/CanonTrees.lean`, `RK/Check.lean`: the definitions, the rooted trees each once, and a faster checker of order conditions with the proof that it is sound.
- `RK/Data/`: the numbers of each entry. `RK/Hints/` and `RK/Cert/`: the same numbers with denominators cleared, which the kernel compares with the data, and the certificates of each entry. `RK/Extra/`: that each method fails every condition of order 10.
- `RK/Pairs.lean`, `RK/Formulas.lean`: what a pair is, and the closed formulas for the two pairs.
- `RK/Targets.lean`: the two general statements. `Spec13/Members.lean`: the 19 statements about the entries.
- `RK/Sanity.lean`: the definitions tried on known ground, with the classical tableaux and the deliberately wrong ones of `RK/Data/Classical.lean`. `RK/Shape.lean`: a remark on the definitions, with its proof.
- `Proofs13/`: one file for each of the 21 proofs. `Closed13.lean`: the 21 theorems in one place.

## Earlier work

- That 13 stages suffice for an explicit method of order 9 with exact coefficients is a theorem of Moenius: M. Moenius, "An explicit 13-stage Runge–Kutta method of order 9 with exact algebraic coefficients", Zenodo preprint, 2026, https://doi.org/10.5281/zenodo.23874041 .
- The starting point of the work behind this repository was the 13-stage tableau of order 9 that Khashin found by numerical search and printed: S. I. Khashin, "A symbolic-numeric approach to the solution of the Butcher equations", preliminary version of 1 August 2010, section 4.4, https://math.ivanovo.ac.ru/dalgebra/Khashin/articles/2010_08_Khashin_RK_prelim.pdf . The article is in Canadian Applied Mathematics Quarterly 17(3), 2009, 555–569.

## Who did what: the author, Claude, ChatGPT and Lean

The methods and the Lean project come from a research project on finding numerical methods with AI models. People set the goals and made the decisions. AI models carried out a large part of the work, inside a process that was built so that no result rests on an AI model's word.

**The author of this repository** orchestrated the work:

- **The method of work.** AI models propose, and programs decide. The definitions, the statements, the verifier programs and the build settings are *trusted* files: they are changed only on a person's decision, and they are locked by their checksums. Everything else is untrusted and has to pass the checks. A method is accepted only when two separate verifier programs accept it, and a proof only when Lean accepts it.
- **The decisions along the way.** What each run may cost and when it starts, what to keep, what to do after each result, and what goes into this repository.
- **A second reader.** The decision to have a second AI model, from another maker, read the Lean definitions and statements against the mathematics, so that this reading does not rest on the model that wrote them.
- **The runs.** They were started and supervised on the author's own computer.

One thing no person has done yet: referee the Lean definitions, the statements and the report line by line.

**Claude** (AI models made by Anthropic):

- wrote the programs with which the methods were constructed and searched for;
- wrote the Lean project. Claude Fable 5.2 wrote the definitions, the checker with the proof that it is sound, the two general statements, and the script that generates the files of numbers and certificates (19 December 2026). Claude Opus 5.6 wrote the 19 statements about the entries and the short proofs that join the certificates to them (30 December 2026);
- found the proofs of the two general statements. Claude Fable 5.2 wrote them in the night of 30 to 31 December 2026, in unattended sessions of the checking harness, which hands each proposed proof to Lean and keeps only what Lean accepts. Claude wrote the programs of that harness;
- compared the typed definitions and statements with the text they were typed from, checked each finding of ChatGPT against the Lean files, and wrote this README, the JSON files and the script that makes them.

**ChatGPT** (made by OpenAI; which of its models answered was not recorded) was the second reader:

- it read the basic definitions of `RK/Defs.lean` against the textbook definitions, and 15 definitions and statements of `RK/Pairs.lean`, `RK/Formulas.lean`, `RK/Targets.lean` and `Spec13/Members.lean` against the text of the project's report;
- it found that the basic definitions say what is meant for tableaux of the right shape, that 12 of the 15 items say what is meant, and that three need a qualification. The five points that follow from its findings are listed under "What this does not say";
- it wrote no file of this repository, and it was not asked to check the proofs.

**Lean 4** decided what counts as proved: its kernel for every proof, and its separate checker `leanchecker` for the compiled files. No AI model's judgment is used for that.

## License and how to cite

- The license is the MIT license: see `LICENSE`.
- To cite this work, give the address of this repository and the date of the version you used.
- The list of contributors and acknowledgements is not final.
