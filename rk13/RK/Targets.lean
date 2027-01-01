/-
RK/Targets.lean
===============
Statements of two general theorems of the report of 11 December 2026, written with the definitions
of this project. THEY ARE NOT PROVED HERE. Each is a definition of type `Prop`: it says what would
have to be shown, and it adds no axiom and no `sorry` to the project.

Proofs on paper are in the report (reference/), Section 3 and Section 6. They were written by an AI
model and no person has refereed them yet. Proving these two statements in Lean is
task C of FABLE-BRIEF.md.

The certificates in `RK/Cert/` do not depend on this file. For every member they prove the
conclusions of both statements directly, from the stored numbers.
-/
import RK.Pairs
import RK.Formulas

namespace RK

/--
Proposition 3.3 (a) of the report, for `delta1` (Lemma 3.1 with `k = 1`):
if a tableau with `s` stages has order `p + 2`, then for every number `theta` the weights
`b + theta * delta1` satisfy all order conditions up to order `p`.

So every method of order 9 carries a second formula of order at least 7 on its own stages.
-/
def FreePairStatement : Prop :=
  ∀ (M : Tableau) (s p : Nat) (theta : Rat), WellFormed M s → HasOrder M (p + 2) →
    HasOrder (M.withWeights (List.zipWith (fun bj dj => bj + theta * dj) M.b (delta1 M))) p

/--
Theorem 6.3 of the report (one extra stage gives order 8):
let `M` be an explicit method with `s` stages and of order 9 that satisfies (H1) and (H2), and let
`xi` be a number that is not one of the eight nodes of `nodesJ M`. Then, for all numbers `alpha`
and `lam`, the tableau `extend14 M xi alpha` with its weights `(b, 0)` has order 9, the weights
`pair98Weights M xi lam` have order 8 on it, and for `lam ≠ 0` they do not have order 9.
-/
def Pair98Statement : Prop :=
  ∀ (M : Tableau) (s : Nat) (xi alpha lam : Rat),
    WellFormed M s → Explicit M → HasOrder M 9 → HypH1 M → HypH2 M → xi ∉ nodesJ M →
      HasOrder (extend14 M xi alpha) 9 ∧
      HasOrder ((extend14 M xi alpha).withWeights (pair98Weights M xi lam)) 8 ∧
      (lam ≠ 0 → ¬ HasOrder ((extend14 M xi alpha).withWeights (pair98Weights M xi lam)) 9)

/--
How the second statement would apply to a member: from `Pair98Statement`, the order of the 13-stage
method and the fact that the stored pair is an instance of the formulas (`PairsByFormula`, which
`RK/Cert/` proves for every member), the three order statements about the 14-stage pair follow.
This small theorem is proved; it only unfolds the definitions.
-/
theorem pair98_from_statement (h : Pair98Statement) {M N : Tableau} {bhat97 bhat98 : List Rat}
    {t xi alpha lam : Rat} {s : Nat} (hw : WellFormed M s) (he : Explicit M) (ho : HasOrder M 9)
    (hf : PairsByFormula M bhat97 N bhat98 t xi alpha lam) :
    HasOrder N 9 ∧ HasOrder (N.withWeights bhat98) 8 ∧ ¬ HasOrder (N.withWeights bhat98) 9 := by
  have h3 := h M s xi alpha lam hw he ho hf.h1 hf.h2 hf.xi_new
  rw [hf.tableau14, hf.hat98]
  exact ⟨h3.1, h3.2.1, h3.2.2 hf.lam_ne⟩

end RK
