> [!note]
> > The following text is NOT written and NOT checked by AI for content and grammar. It is supposed to be a few words between humans.
>
> A few words with the community: 
>
> I am not an expert in this field by any mean. I have taught someone how to use RK4 method in an online tutoring session in the past. That is it. I am not expert when it comes to higher orders and mathematical proof. None of the skills that I developed during my PhD was useful in this project. 
>
> Roughly in October 2026 I decided to reach out to the mathematicians and engineers at different universities to find a project that is worth doing to strengthen my resume. Adam Larios from University of Nebraska Lincoln responded and suggested that I work on this open problem. We met roughly weekly ever since.
>
> The project is completed in less than 2 months. When our work was completed, I noticed that 3 other groups have already proved the non-existence of stage-12 order-9 and our novelty claimed has shrunk to stage 13 with rational coefficients and the embedded methods.
> 
> I heard that Terence Tao credit should go to people who can explain the proof developed by AI. I can not explain the proof and I deserve no credit. 
> This project does not make me feel proud of myself, I believe that anyone who can read, copy-paste, and has money to pay to AI models can do this. 
> The only this that I did was to have ChatGPT check what Claude has done. Based on the philosophy that only a machine and beat a machine which I believe I learned from the movie about Alan Turing (The Imitation Game (2014)). 
> 
> Before powerful AI models, a project would have taught me many new ideas, skills, thinking methods and it was fun. In contrast to today, a project like this does not teach me anything and it is not fun. 
> 
> I just hope someone find this research project useful.  
>
> End of personal note

# Explicit Runge–Kutta methods of order 9 with 13 stages and rational coefficients, checked in Lean 4

This repository has two parts.

- **Part 1, 13 stages.** 18 explicit Runge–Kutta methods with 13 stages and exact rational coefficients, and a Lean 4 project in which Lean's kernel has checked that each of them has order exactly 9 and carries two embedded pairs: a 9(7) pair on the same 13 stages, and a 9(8) pair with one more stage. It has also checked two general statements about such methods. This Lean project needs Lean 4.37.1 and nothing else: no Mathlib.
- **Part 2, 12 stages.** A second Lean 4 project, which uses Mathlib. It proves steps towards a known result: that 12 stages are not enough for order 9. Three other groups proved that result before this part was finished. The dates are in the next section.

The project also worked through the case that Part 2 leaves, with an AI model, and found no method of order 9 with 12 stages. That work is an exploration and not a proof. Its material is in the folder `exploration12/`, and the section "The remaining case with 12 stages" says what it is.

A person set the method of this work and directed it, and AI models carried out a large part of it. The section "Who did what" has the details. Apart from the personal note at the top, which the author of the repository wrote himself, this README was written by Claude, an AI model made by Anthropic (Fable 5.2 on 31 December 2026; on 1 January 2027 Opus 5.6 added Part 2 and the dates, and Fable 5.2 made the corrections that followed from a check by a second AI model and then added the section on the remaining case with 12 stages and the folder `exploration12/`), from the records of the project, and the author of the repository read it before it was published. Please read the sections "Who found what, and when" and "What this does not say" before quoting anything from here.

## Who found what, and when

Several groups worked on these questions in the same weeks. This is the order of events, as far as this project knows it. A name stands for the person whose project it is. In the projects of Zhang, Ketcheson and Moenius, as in this one, AI models did a part of the work, and their repositories say so.

| Date | Who | What |
|---|---|---|
| 1985 | J. C. Butcher | Order 9 needs at least 12 stages ([article](https://doi.org/10.1007/BF01935372)) |
| 2009, 2010 | S. I. Khashin | A method of order 9 with 13 stages, found numerically ([preprint](https://math.ivanovo.ac.ru/dalgebra/Khashin/articles/2010_08_Khashin_RK_prelim.pdf)) |
| 2 November 2026 | M. Moenius | A method of order 9 with 13 stages and exact algebraic coefficients, so 13 stages are enough ([preprint](https://doi.org/10.5281/zenodo.23874041)) |
| 23 and [24 November 2026](https://github.com/dzhang314/RKResearch/commit/4f36a41c5c259bd45d59f9f5c39a7d5ada05905c) | D. K. Zhang | 12 stages are not enough. The first snapshot of his repository, of 23 November, lists 13 as a lower bound for the number of stages at order 9 ([table](https://github.com/dzhang314/RKResearch/blob/b7967d90d5e9a1e80966464901374a9cbb260f95/ai-generated/lower-bounds/README.md)). The proof in Lean is of 24 November ([file](https://github.com/dzhang314/RKResearch/blob/main/ai-generated/lean/RKCert/ERKOrderNineOrderedComplete.lean), theorem `explicit_order_nine_at_least_thirteen`) |
| [27 November 2026](https://github.com/dzhang314/RKResearch/commit/cf211d376eda75739a33bbc4b04b482ef256ba14) | D. K. Zhang | A method of order 9 with 14 stages and rational coefficients ([folder](https://github.com/dzhang314/RKResearch/tree/main/ai-generated/research/erk9-fourteen-rational-triple)), with a proof in Lean ([commit](https://github.com/dzhang314/RKResearch/commit/952d03f1f02985762a91453a9ab014d8f4cd9b46)) |
| 27 November 2026 | Y. Fang | Restrictions on methods of order 9 with 12 stages ([preprint](https://doi.org/10.5281/zenodo.24596457)) |
| **[3 December 2026](https://github.com/ketch/high-order-RK-AI/commit/2ba57ddabbcad956748553908169be12e99fd0bf)** | **D. I. Ketcheson** | **Numerical methods of order 9 with 13 stages. Two of the four in this commit have the structure of the 18 methods here** ([repository](https://github.com/ketch/high-order-RK-AI), folder `search/solutions`) |
| [4 December 2026](https://github.com/ketch/high-order-RK-AI/commit/0e60cd36d785e74078bdfa5d9df2e44c1efe1cda) | D. I. Ketcheson | 12 stages are not enough, by computer algebra (same repository, `FINDINGS.md`, item 29) |
| [4 December 2026](https://github.com/ketch/high-order-RK-AI/commit/5a74e44414130291f3e25b02370d90ddb97635f3) | D. I. Ketcheson | A proof in Lean that a method of order 9 with 13 stages exists, with the method of Moenius as the example |
| [5 December 2026](https://github.com/ketch/high-order-RK-AI/commit/b24239d05e9ee3d4fa0ad487117f3ea6a4b4bb8e) | D. I. Ketcheson | 12 stages are not enough, with a proof in Lean: order $p \geq 9$ needs at least $p + 4$ stages. Since [6 December](https://github.com/ketch/rk-stage-bounds/commit/3a0d026d45955507e4fbad51d769ab6cd883d8e6) the proof has a [repository](https://github.com/ketch/rk-stage-bounds) of its own |
| **5 December 2026** | **this project** | **A family with eight parameters and this structure, two days after Ketcheson's numerical methods, and methods of it with rational coefficients** |
| 6 and [7 December 2026](https://github.com/doubleMcyber/rk9-lean/commit/3fa25b29bf8c7fee64e64b390f364808d522df51) | M. Moenius | 12 stages are not enough, so that 13 is the least number of stages for order 9: in a [preprint](https://doi.org/10.5281/zenodo.24888681) and with a proof in Lean ([repository](https://github.com/doubleMcyber/rk9-lean)) |
| [7 December 2026](https://github.com/ketch/high-order-RK-AI/commit/2b98ef3d0e098291d5a8f773c672575d6ba22a21) | D. I. Ketcheson | A short written proof of the same. One of its steps, that 12 stages would force $c_{12}=1$ and the condition $D(1)$, is also a theorem of Part 2 here ([proof](https://github.com/ketch/high-order-RK-AI/blob/main/realization/order9/PROOF.md)) |
| [8 December 2026](https://github.com/ketch/high-order-RK-AI/commit/bf2aa28fe9d836924099f24ea13aec9ceea88b6a) | D. I. Ketcheson | A written proof that a construction with 13 stages and $b_2 = b_3 = b_4 = 0$ has order 9 if eight equations hold; it is the starting point of his method of order 20 ([proof](https://github.com/ketch/high-order-RK-AI/blob/main/realization/checks/orders20_23_exact/PROOF.md)). Whether it covers the family here has not been checked |
| 28 December 2026 | this project | The case that Part 2 leaves worked through by an AI model, with no method of order 9 with 12 stages found. This is an exploration and not a proof (see "The remaining case with 12 stages"; its material is in `exploration12/`) |
| 30 December 2026 | this project | A written proof of steps towards the result that 12 stages are not enough: what a method with 12 stages would have to satisfy |
| 31 December 2026 | this project | Lean proofs that 18 rational methods with 13 stages have order 9, and carry a 9(7) pair on 13 stages and a 9(8) pair on 14 stages (Part 1 here) |
| 1 January 2027 | this project | Lean proofs of the steps of 30 December about 12 stages (Part 2 here) |

**Ketcheson had numerical methods with the structure of this family two days before this project found it.** All 18 methods here have $b_2 = b_3 = b_4 = 0$, $c_9 = c_{10}$ and $c_{13} = 1$, and stage order 3 at stages 5 to 13. Two of the four numerical methods in his commit of 3 December 2026 have the same structure. His notes give 8 as the local dimension of the set of solutions at these two, and say that it has not been tested whether they lie on families of dimension 8. This project found a family with eight parameters and this structure on 5 December 2026, by its own records. It then derived closed formulas for the family, which give methods with rational coefficients; 18 of these are here. A numerical comparison by this project indicates that his methods belong to this family: the formulas reproduce the stored numbers of 17 of his methods, to 60 digits or more for the 12 whose files hold that many. This is not a proof, and neither the comparison nor the formulas for the family are part of this repository. GitHub gives 8 December 2026 as the day on which his repository was created there.

What this repository documents are the 18 methods with their exact rational coefficients, and Lean proofs of their exact order, of their two embedded pairs, and of two general statements about such pairs.

**When this project started.** In early November 2026: the first version of its software is dated 5 November 2026. Its search at order 9 began on 4 December 2026, and its work on 12 stages on 5 December 2026. Until 31 December 2026 the project was local and not public, so its dates before that day come from its own files.

**About the dates.** For the work of others, a date is that of the publication record or of the commit; where it is a commit, the row has a link to it. Where a time is known, the date is in UTC. Part 1 was put on GitHub in the evening of 31 December 2026 in the author's time zone, which was already 1 January 2027 in UTC. For the table, the statements that the other groups proved in Lean were read, but their proofs were not built again.

## What is here

- `rk13/`: the Lean project of Part 1.
- `rk12/`: the Lean project of Part 2. It uses some files of `rk13/`.
- `coefficients/`: the numbers of each method of Part 1 as plain JSON, for use outside Lean.
- `tools/export_coefficients.py`: writes those JSON files from the Lean files, and compares them.
- `exploration12/`: the material of the exploration of the remaining case with 12 stages: the model's written account, its 171 programs with their stored outputs, and a program that runs them again. It is not a proof, and it is not part of the Lean projects. It has a `README.md` and a `MANIFEST.sha256` of its own.
- `MANIFEST.sha256`: the SHA-256 value of every file in `rk12/`, `rk13/`, `coefficients/` and `tools/`.
- `LICENSE`: the MIT license.

## Part 1, 13 stages: what Lean has checked

There are 21 theorems. `rk13/Closed13.lean` lists them. Each is closed there: its proof uses no statement that is left unproved. The conditions inside a statement, such as "if a tableau satisfies the order conditions up to order 9", are part of the statement.

### 19 statements about the entries

The entries are `S1`, `EQ1`, `W2`, `S6`, `N1`, `T1`, `T2`, `T3`, `H1`, `H2`, `H2eq`, `DT1`, `R4`, `X4`, `C4`, `E5`, `R5` and `X5`, which are 18 different methods, and `S1cert`, which is the method `S1` with other parameters for its two pairs. The names are labels of the project and mean nothing more. For each entry, the statement `Spec13.Member_<name>` says:

- **The method.** The tableau has 13 stages, it is explicit (the matrix is strictly lower triangular), and the stored nodes are its row sums. It has order exactly 9: it satisfies the order conditions of all 486 rooted trees with at most 9 vertices, and it fails every one of the 719 conditions of order 10.
- **The 9(7) pair.** A second row of weights on the same 13 stages satisfies all conditions up to order 7 and fails every one of the 115 conditions of order 8.
- **The 9(8) pair.** The tableau with one more stage, which the weights of the method do not use, still has order exactly 9. A third row of weights on its 14 stages satisfies all conditions up to order 8 and fails every one of the 286 conditions of order 9.
- **The formulas.** Both pairs are what two closed formulas give for the four parameters stored with the entry, with $t \neq 0$, $\lambda \neq 0$ and $\xi$ not one of the eight nodes of (H1). The method satisfies the two hypotheses (H1) and (H2) below.

### Two general statements

Both are in `rk13/RK/Targets.lean`. Both speak about tableaux with any number of stages, and about tableaux and parameters with rational entries. They use a row that is defined from the tableau $(A, b)$ with nodes $c$:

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

## Part 2, 12 stages: what Lean has checked

There are 38 theorems. `rk12/Closed12.lean` lists them, closed in the same sense as in Part 1. These are the three main ones. They are about explicit methods with real coefficients, and each has the form "if ..., then ...".

- **At least 12 stages** (`Spec12.LowerBound`). An explicit method that satisfies the order conditions up to order 9 has at least 12 stages. This is Butcher's bound of 1985.
- **What a method with 12 stages would have to satisfy** (`Spec12.TwelveStages`). If such a method has exactly 12 stages, then the rows of $A$ are pairwise different, $b_{12} \neq 0$, $c_{12} = 1$, and the condition known as $D(1)$ holds: for every stage $j$,

```math
\sum_i b_i a_{ij} = b_j \, (1 - c_j)
```

- **Any number of stages** (`Blueprint12.C1_3`). Let $E_7$ be the space spanned by the stage vectors of all rooted trees with at most 8 vertices. If an explicit method satisfies the order conditions up to order 9, $c_2 \neq 0$, and the first six rows of $A$ are pairwise different, then $\dim E_7 \geq 12$.

The second statement is a step towards the result of the three groups, by which no method of order 9 with 12 stages exists. The third statement holds for every number of stages, and its hypotheses can be met: the method `S1` of Part 1 has $c_2 = 3/8$ and six different first rows, as its numbers show. Part 2 and the three groups all count dimensions or ranks of spaces that are spanned by stage vectors. The three groups use further arguments to exclude what then remains.

The other 35 theorems are 33 steps of the proofs, and two links between the two parts. The first link says that the two Lean projects mean the same by "order" and by "explicit", for every tableau with rational entries. The second says that an explicit method with 13 stages that satisfies the order conditions up to order 9 exists in the sense of Part 2. Its proof uses the method `S1` of Part 1.

## The remaining case with 12 stages: explored by an AI model, not proved

Part 2 proves that a method of order 9 with 12 stages would have to satisfy $c_{12} = 1$ and $D(1)$. One case remains: the methods that satisfy both. The project worked through this case too, before the written proof behind Part 2. Lean has checked none of that work. Its material is in the folder `exploration12/`: the model's written account, its programs, and what they gave. This section says what was done and what kind of evidence it is.

- **What was done.** Claude Fable 5.2 worked in nine unattended runs between 9 and 28 December 2026, with 169 sessions in all. It split the methods that satisfy $D(1)$ into a table of cases, and wrote an argument for each case. It also wrote 171 programs that check steps of these arguments, by exact computer algebra or by numerical computation. All 171 were run in December 2026, and 169 of them finished.
- **What came out.** The model's final account says that every case ends without a method: "No leaf is open and no leaf is a candidate." No method of order 9 with 12 stages was found.
- **What kind of evidence this is.** It is the account of one AI model. It is not a proof, and it has not been verified independently.
  - By the model's own list, the last step is a numerical computation and not an exact one in eight rows and sub-rows of the table. In one more row the list does not say whether four of the programs are exact, and for one pattern of one row the last run could not see the earlier texts that the argument rests on.
  - On 1 January 2027 the project wrote an exact form of each of those eight numerical last steps, as follow-up programs: the files `certificate-row-...` in `exploration12/followups/`. Claude Fable 5.2 wrote them, and nobody else has read them. Such a program removes the rounding from one last step. It does not check the arguments that lead to that step. `exploration12/README.md` has the list.
  - Not every program passed. Of the 171, 129 ended with their own line `ALL PASS`, 27 printed values without such a line, 8 ended with `FAIL` lines, 5 stopped with an error, and 2 did not finish. `exploration12/PROGRAMS.md` lists every program with its result, and `exploration12/README.md` says what the project's records tell about the fifteen that did not pass.
  - The two programs that did not finish were started again on 1 January 2027. One ended after 33 minutes. The other does not finish: a follow-up program of the project measures why, and computes its three results exactly in another way.
  - ChatGPT, as a second reader, read three texts with the statements on which the later work rests, on 11 December 2026. It gave sixteen verdicts: eight "CORRECT AS WRITTEN" and eight "CORRECT, WITH GAPS I COULD FILL". Nothing that was written after session 59 of the 169 has been read by a second AI model.
  - No person has read it.
  - It is not formalized in Lean, and it is not written up in one piece.
  - The computations can be run again: `exploration12/run_all.py` runs the programs and compares each result with the stored one. On 1 January 2027 this was done for the 169 programs that had finished, on the computer and in the environment of December. The 159 that read no file gave the stored result of December again. The other 10 read a tableau. In December they were given tableaux of the project that are not in this repository; on 1 January they were run on the methods of Part 1, and those outputs are now the stored ones. On the same day the 169 programs were run on a second computer, with other versions of Python and numpy: 168 gave the stored result again, and for one the last line of the output differs in the last digits of floating-point numbers.
  - Running the programs again shows that they give what they gave before. It does not show that an argument is complete, or that a program checks what its argument needs.
  - This section and the folder `exploration12/` were added on 1 January 2027, after the check of this repository by a second AI model. No second AI model has read them.
- **What is known without it.** The three groups in the table above proved in Lean that no method of order 9 with 12 stages exists, between 24 November and 7 December 2026. This exploration ended on 28 December 2026.

## How it was checked

The first three points are the project's own records of its builds and checks. The fourth is a build during the check by a second AI model. The commands to repeat them are in the section "How to check it yourself".

- **Part 1, on a Windows PC with Lean 4.37.1** (30 and 31 December 2026): Lean compiled all 21 proofs, and Lean's separate checker, `leanchecker`, read back from disk and accepted the 109 compiled files that the proofs rest on. The other four files only import or restate: `RK.lean`, `RK/All.lean`, `RKExtra.lean` and `Closed13.lean`.
- **Part 1, built once more from nothing on Linux** (31 December 2026), with a compiler built from the source of Lean 4.37.1 (the first stage of the tag `v4.37.1`, which calls itself 4.37.0-pre): `lake build` ran 233 jobs in 3 minutes 20 seconds on two processor cores, and one file needed at most about 1.2 GB of memory. `leanchecker` then accepted all 113 files, in 2 minutes.
- **Part 2, on the same Windows PC with Lean 4.37.1 and Mathlib v4.37.1** (31 December 2026 and 1 January 2027): Lean compiled all 38 proofs, and `leanchecker` read back from disk and accepted the 115 compiled files of this repository that they rest on, 69 of them from `rk13/`. Mathlib's own files were not read back. Part 2 has not been checked on a second computer.
- **Both parts, built again from a fresh copy of the files of this repository** (1 January 2027, on the same Windows PC, with Lean 4.37.1), during the check of the repository by a second AI model (see "Who did what"): `lake build` ran 233 jobs for Part 1 and 18,685 jobs for Part 2, and the two `Audit.lean` files printed the three axioms below for all 21 and all 38 theorems. Mathlib and the other packages came from copies that were already on that PC, at the revisions of `lake-manifest.json`, and Mathlib's compiled files from its cache there. `leanchecker` was not run again.
- **The axioms.** `rk13/Audit.lean` and `rk12/Audit.lean` print the axioms behind each of the 21 and 38 theorems. For every one they are `propext`, `Classical.choice` and `Quot.sound`, the three standard axioms of Lean. No proof uses `sorry`, and none relies on compiled code (`native_decide`).

A proof in Lean shows that a statement follows from the definitions as they are typed. Whether the typed definitions say what is meant is a separate question, and it is answered by reading them. The files to read are short. For Part 1: `RK/Defs.lean` (tableau, rooted trees, order conditions), `RK/Pairs.lean`, `RK/Formulas.lean`, `RK/Targets.lean` and `Spec13/Members.lean`, about 500 lines together. For the first two theorems of Part 2: `Spec12/Main.lean`, 91 lines, and the rooted trees in `RK/Defs.lean`. For the third: also `Blueprint12/Defs.lean` and the beginning of `Blueprint12/Sec7.lean`.

## What this does not say

### Both parts

- **Below the personal note, no claim of novelty is made.** The table above says what others had, and when.
- **No person has refereed the definitions or the statements yet** (1 January 2027). Two AI models compared them with the texts they were typed from, which are unpublished texts of the project: Claude, and ChatGPT as a second reader. That is not a referee's reading. Several of the points below come from these readings.
- **"Order" means the order conditions.** A tableau has order at least $p$ here if it satisfies the order condition of every rooted tree with at most $p$ vertices, and order exactly $p$ if it also fails a condition of order $p + 1$. That a method with these conditions converges with order $p$, for sufficiently smooth problems, is the classical theorem of Butcher. It is not proved in this project.
- **Some comments in the Lean files name things that are not here, or are out of date.** They mention the texts that the statements were typed from ("the report", "the write-up", "the paper", with section and lemma numbers and "project names"), and files and programs of the project ("the harness", "the judge", `STATUS.md`, `SPEC.md`, `FABLE-BRIEF.md`, `tools/judge.py`, `tools/gen_lean.py`). The words "Trusted: a person reads them" in the two `lakefile.toml` name the role of a file in the project's checking harness, a file that is meant for a person to read and that the proving model may not change; they do not say that the reading has happened. The head of `RK/Targets.lean` says of its two statements "THEY ARE NOT PROVED HERE". That is true of that file; the proofs are in `Proofs13/T13_001.lean` and `Proofs13/T13_002.lean`. Four comments in `Blueprint12/Defs.lean` give a wrong section or lemma number. The Lean files are kept byte for byte as they were checked, so these comments were not edited.

### Part 1

- **Rational numbers only.** The two general statements are typed and proved for tableaux and parameters with rational entries. The report states them for real numbers, and the real form does not follow from the rational one by logic alone.
- **`RK.Pair98Statement` does not say that the node of the new stage is $\xi$.** The report's theorem does. For the 19 entries it can be read off: Lean proves that the nodes of the 14-stage tableau are the stored list, and the last number of that list is the stored $\xi$.
- **`RK.FreePairStatement` does not say that the weights $b + \theta \delta_1$ differ from $b$.** The comment above it in `RK/Targets.lean` ("carries a second formula") says a little more than the statement. For the 19 entries the statements do say it: the 9(7) weights fail every condition of order 8, and $b$ satisfies them all. The statement is also a little wider than the report's proposition, which asks for an explicit method and for $p$ of at least 3; Lean proved the wider form.
- **`IsEmbeddedPair` does not ask that the second order is lower than the first.** In the 21 statements it is used only with the orders 9 and 7, and 9 and 8. A test in `RK/Sanity.lean` uses it once more, to reject a wrong pair with the orders 5 and 4.
- **`Explicit` and `HasOrder` of `RK/Defs.lean` alone do not ask that the lists of a tableau have the right lengths.** `WellFormed` does, and each of the 21 statements asks for it: the two general statements as a hypothesis, and the 19 others as a part of the claim.
- **Nothing is proved here about the family as a whole.** Lean checked 18 methods of it, one by one.
- **Exact numbers only.** What is proved is about the exact rational coefficients. Nothing is said about rounded coefficients, or about a program that uses them in floating-point arithmetic.
- **No comparison with other methods is made here.** These are Runge–Kutta methods like any other, and they can be used as such. This repository proves their order; it does not compare their accuracy or their cost with those of other methods.

### Part 2

- **Methods with 12 stages are not excluded here.** Part 2 proves that a method of order 9 with 12 stages would have to satisfy $c_{12} = 1$ and $D(1)$. It does not prove that there is no such method. The three groups have proved that. The project's own exploration of the case that remains is not a proof of it either (see "The remaining case with 12 stages").
- **One part of the written theorem is in no Lean statement.** The write-up also says that $E_7$ is the whole space $\mathbb{R}^{12}$ when there are 12 stages. `Spec12.TwelveStages` leaves this out, and a comment in `Spec12/Main.lean` says that it is stated in another file. It is not. It appears only as a step inside the proof, in `Proofs12/T12_1_2.lean`, where Lean checks it on the way to $D(1)$.
- **Ten statements in `Blueprint12/` differ from the write-up.** Of the 36 statements there, 34 come from the write-up. Nine of these say more than it does, and one, Lemma 7.2, says less: only that a smaller method exists. Lean proved all of them as they are typed. The other two are the links between the two parts, which the write-up does not have.

## How to check it yourself

Install `elan`, the Lean version manager: https://github.com/leanprover/elan . The file `lean-toolchain` in each project selects Lean 4.37.1.

### Part 1

1. From the top folder of the repository, go into the Lean project and build it:

   ```
   cd rk13
   lake build
   ```

   Two warnings appear, a deprecated name in `RK/Trees.lean` and an unused name in `Proofs13/T13_002.lean`. On another machine the time can differ a good deal from the one given above.

2. Build the file with the 21 theorems, and print the axioms behind each of them:

   ```
   lake build Closed13
   lake env lean Audit.lean
   ```

### Part 2

1. From the top folder of the repository, go into the Lean project and fetch the compiled files of Mathlib, which take several gigabytes on the disk. Without them Lean compiles Mathlib itself, which takes hours.

   ```
   cd rk12
   lake exe cache get
   ```

2. Build the project. It also builds the files of `rk13/` that it uses.

   ```
   lake build
   ```

3. Build the file with the 38 theorems, and print the axioms behind each of them:

   ```
   lake build Closed12
   lake env lean Audit.lean
   ```

### The files

Compare the files with the manifest, from the top folder (Linux; on macOS `shasum -a 256 -c MANIFEST.sha256`):

```
sha256sum -c MANIFEST.sha256
```

`.gitattributes` keeps git from changing line ends, so the values hold on every system. The folder `exploration12/` has a manifest of its own, which is checked in the same way from inside that folder.

### The exploration of the remaining case

With Python 3 and the libraries sympy, mpmath and numpy, from the top folder of the repository:

```
cd exploration12
python run_all.py
```

This runs the programs of the exploration again and compares each result with the stored one. `exploration12/README.md` says what is compared and what to expect.

## The coefficients as plain text

`coefficients/<name>.json` holds the numbers of one entry as exact fractions, written as strings such as `"3/8"`:

- `method`: the matrix `A` (13 rows of 13), the weights `b` and the nodes `c`;
- `pair_9_7`: the second row of weights, `b_hat`, on the same 13 stages;
- `pair_9_8`: the matrix `A` (14 rows of 14), the weights `b`, the nodes `c`, and the third row of weights, `b_hat`;
- `parameters`: the four numbers `t`, `xi`, `alpha` and `lam` of the two formulas in `rk13/RK/Formulas.lean`. The 9(7) weights are $b + (t/\kappa) \delta_1$, with $\delta_1$ and $\kappa$ as above.

These files are a convenience. What Lean checked is `rk13/RK/Data/<name>.lean`. The JSON files were written from those Lean files by `tools/export_coefficients.py`, which reads them as text, and this command compares them again (Python 3.8 or later, nothing else):

```
python tools/export_coefficients.py --check
```

## What is where in the Lean projects

In `rk13/`:

- `RK/Defs.lean`, `RK/Trees.lean`, `RK/Canon.lean`, `RK/CanonTrees.lean`, `RK/Check.lean`: the definitions; the rooted trees as terms, and a table that holds each rooted tree with at most 10 vertices once; and a faster checker of order conditions with the proof that it is sound.
- `RK/Data/`: the numbers of each entry. `RK/Hints/`: the matrices and the weights of each entry with denominators cleared. `RK/Cert/`: the kernel compares these with the data, and the certificates of each entry are proved. `RK/Extra/`: that each method fails every condition of order 10.
- `RK/Pairs.lean`, `RK/Formulas.lean`: what a pair is, and the closed formulas for the two pairs.
- `RK/Targets.lean`: the two general statements. `Spec13/Members.lean`: the 19 statements about the entries.
- `RK/Sanity.lean`: the definitions tried on known ground, with the classical tableaux and the deliberately wrong ones of `RK/Data/Classical.lean`. `RK/Shape.lean`: a remark on the definitions, with its proof.
- `Proofs13/`: one file for each of the 21 proofs. `Closed13.lean`: the 21 theorems in one place.

In `rk12/`:

- `Spec12/Main.lean`: the definitions for real matrices, and the first two theorems.
- `Blueprint12/`: the definitions of the spaces and the 36 other statements, by section of the write-up. The third theorem is in `Sec7.lean`.
- `Proofs12/`: one file for each of the 38 proofs. `Closed12.lean`: the 38 theorems in one place.

## Where this work started

- The 13-stage tableau of order 9 that Khashin found by numerical search and printed was the starting point of Part 1: S. I. Khashin, "A symbolic-numeric approach to the solution of the Butcher equations", preliminary version of 1 August 2010, section 4.4, https://math.ivanovo.ac.ru/dalgebra/Khashin/articles/2010_08_Khashin_RK_prelim.pdf . The article is in Canadian Applied Mathematics Quarterly 17(3), 2009, 555–569.
- That 13 stages suffice for an explicit method of order 9 with exact coefficients is a theorem of Moenius: M. Moenius, "An explicit 13-stage Runge–Kutta method of order 9 with exact algebraic coefficients", Zenodo preprint, 2026, https://doi.org/10.5281/zenodo.23874041 . The first step from Khashin's tableau towards the family of Part 1 also came from this preprint: its abstract says that four of the weights are zero in his method, and so this project asked for one more zero weight, a step that the preprint describes too.
- Part 2 started from Y. Fang, "Defect-space restrictions for twelve-stage explicit Runge–Kutta methods of order nine", Zenodo preprint, 2026, https://doi.org/10.5281/zenodo.24596457 . It uses Lemma 8 of that preprint, and proves the part that it uses again, in a more general form.

## Who did what: the author, Claude, ChatGPT and Lean

The methods and the Lean projects come from a research project on finding numerical methods with AI models. People set the goals and made the decisions. AI models carried out a large part of the work, inside a process that was built so that no result rests on an AI model's word.

**The author of this repository** orchestrated the work:

- **The method of work.** AI models propose, and programs decide. The definitions, the statements, the verifier programs and the build settings are *trusted* files: they are changed only on a person's decision, and they are locked by their checksums. Everything else is untrusted and has to pass the checks. A method is accepted only when two separate verifier programs accept it, and a proof only when Lean accepts it. The programs of this process, the harness and the two verifiers, are not part of this repository.
- **The decisions along the way.** What each run may cost and when it starts, what to keep, what to do after each result, and what goes into this repository.
- **A second reader.** The decision to have a second AI model, from another maker, read the Lean definitions and statements against the mathematics, so that this reading does not rest on the model that wrote them.
- **The runs.** They were started and supervised on the author's own computer.

One thing no person has done yet: referee the Lean definitions, the statements and the texts behind them line by line.

**Claude** (AI models made by Anthropic):

- wrote the programs with which the methods were constructed and searched for;
- wrote the Lean project of Part 1. Claude Fable 5.2 wrote the definitions, the checker with the proof that it is sound, the two general statements, and the script that generates the files of numbers and certificates (19 December 2026). Claude Opus 5.6 wrote the 19 statements about the entries and the short proofs that join the certificates to them (30 December 2026);
- found the proofs of the two general statements. Claude Fable 5.2 wrote them in the night of 30 to 31 December 2026, in unattended sessions of the checking harness, which hands each proposed proof to Lean and keeps only what Lean accepts. Claude wrote the programs of that harness;
- found the written proof behind Part 2. Claude Fable 5.2 worked it out in unattended sessions in December 2026 and wrote it up on 30 December;
- worked through the case that Part 2 leaves. Claude Fable 5.2 did this in nine unattended runs between 9 and 28 December 2026. It is the exploration of the section "The remaining case with 12 stages", which is not a proof. On 1 January 2027 Claude Fable 5.2 put its material together in `exploration12/`, with a program, and wrote the README of that folder. On the same day it ran the programs again as that README tells, and wrote nine follow-up programs: one that gives the three ranks that `compute-2-2` was written to print, and the eight exact certificates;
- wrote the Lean project of Part 2. Claude Fable 5.2 typed its definitions and statements in the night of 30 to 31 December 2026, and found the 38 Lean proofs in three unattended runs of the harness between 30 December 2026 and 1 January 2027;
- compared the typed definitions and statements with the texts they were typed from, checked each finding of ChatGPT against the Lean files, searched for the work of others, and wrote this README, the JSON files and the script that makes them.

**ChatGPT** (AI models made by OpenAI) was the second reader. For its readings of December 2026, which model answered was not recorded. Its answers of 1 January 2027 name GPT-6, working in Codex.

- for Part 1, it read the basic definitions of `RK/Defs.lean` against the textbook definitions, and 15 definitions and statements of `RK/Pairs.lean`, `RK/Formulas.lean`, `RK/Targets.lean` and `Spec13/Members.lean` against the text of the project's report. It found that the basic definitions say what is meant for tableaux of the right shape, that 12 of the 15 items say what is meant, and that three need a qualification. The first five points under "What this does not say", Part 1, follow from its findings;
- for Part 2, it read all definitions and all 38 statements against the write-up (31 December 2026). It found that the definitions and the two main statements say what is meant. Of the other 36 statements, 26 are the same as in the write-up, nine say more and one says less;
- it also read the written proof behind Part 2, in the form in which Claude had found it (30 December 2026), and asked for eleven corrections, which went into the write-up;
- on 11 December 2026 it read three texts of the exploration of the remaining case with 12 stages (see that section). It has not read the rest of that exploration, and it has not read the folder `exploration12/`;
- on 1 January 2027, before Part 2 was published, it checked this repository in three separate sessions: this README against the files; the numbers, in exact arithmetic with a program of its own, and the build of both Lean projects; and the dates and the credits, on the web. It reported no error in the numbers or in the Lean files. For this README it asked for ten corrections that it called necessary, and suggested more. They were compared with the sources and made. Among them: Ketcheson's proof in Lean is of 5 December and not of 6 December; his methods of 3 December are numerical methods with the structure of the family here, and whether they lie on such a family is left open in his own notes; and several sentences said more than the Lean statements do;
- it wrote no file of this repository, and it was not asked to judge the Lean proofs. Lean does that.

**Lean 4** decided what counts as proved: its kernel for every proof, and its separate checker `leanchecker` for the compiled files. No AI model's judgment is used for that.

## License and how to cite

- The license is the MIT license: see `LICENSE`. Mathlib, which Part 2 uses, is not included here and has its own license.
- To cite this work, give the address of this repository and the date of the version you used. Please cite the work of the others in the table above for what they found.
- The list of contributors and acknowledgements is not final.
