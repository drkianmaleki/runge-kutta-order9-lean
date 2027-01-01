/-
Spec12/Main.lean (track 12): the trusted part: what a method of order p is, and the two final claims
Typed by a model. A second model call compared it with the write-up. Whether a person has read it is in STATUS.md, not here.
-/
import Mathlib
import RK.Defs

set_option autoImplicit false

namespace Spec12

-- BEGIN of the typed text
noncomputable section

/--
The stage vector of a rooted tree, for a real `s` by `s` matrix `A`; one entry per stage.

* For the tree with one vertex it is the vector of ones.
* For `graft t u` (the tree `t` with the root of `u` attached to the root of `t`) it is the
  componentwise product of `Phi A t` and of the matrix `A` applied to `Phi A u`:
  entry `i` is `Phi A t i * ∑ j, A i j * Phi A u j`.

This is the definition `RK.Phi` of `RK/Defs.lean`, over the reals and with stages indexed by
`Fin s` (so stage `i` of the text is index `i - 1`). For the tree with two vertices it gives the
nodes `c = A 1`. In the write-up this vector is the value of the monomial expression `v_u` of
Remark 2.2.
-/
def Phi {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : RK.BTree → (Fin s → ℝ)
  | .leaf => fun _ => 1
  | .graft t u => Phi A t * Matrix.mulVec A (Phi A u)

/--
The nodes `c = A 1`: `nodes A i` is the sum of row `i` of `A`.
They are not given separately; a method is the pair `(A, b)`.
-/
def nodes {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Fin s → ℝ :=
  fun i => ∑ j : Fin s, A i j

/--
The method with matrix `A` and weights `b` has order at least `p`: for every rooted tree `t` with
at most `p` vertices, the weighted sum `∑ i, b i * Phi A t i` of its stage vector equals
`1 / γ(t)`. These are the usual order conditions (condition (O) and Remark 2.2 of the write-up).
The density `γ(t)` is a positive whole number, so there is no division by zero.
The sum is, by definition, `dotProduct b (Phi A t)`.
-/
def HasOrder {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ) : Prop :=
  ∀ t : RK.BTree, t.order ≤ p → ∑ i : Fin s, b i * Phi A t i = 1 / (t.gamma : ℝ)

/-- The matrix `A` is strictly lower triangular: `a_{ij} = 0` whenever `j ≥ i`. -/
def Explicit {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∀ i j : Fin s, i ≤ j → A i j = 0

/--
Theorem 1.1 of the write-up (`thm:M1`, project name M1):
an explicit Runge–Kutta method of order at least 9 has at least 12 stages.

Typed as: for every number of stages `s`, every real `s` by `s` matrix `A` that is strictly lower
triangular and every weight vector `b`, if all order conditions of the trees with at most 9
vertices hold, then `12 ≤ s`. The nodes are the row sums of `A`; this is built into `Phi`.
-/
def LowerBound : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    Explicit A → HasOrder A b 9 → 12 ≤ s

/--
Theorem 1.2 of the write-up (`thm:M2`, project name M2), without its item (b).
Let `(A, b)` be an explicit Runge–Kutta method with 12 stages and of order at least 9. Then

* (a) the rows of `A` are pairwise distinct (`A i` is row `i`), and `b_12 ≠ 0`;
* (c) the simplifying assumption D(1) holds: `∑ i, b i * a_{ij} = b_j (1 - c_j)` for every
  column `j`;
* (d) `c_12 = 1`.

Stages count from 0 here, so stage 12 of the text is the index `11`, and `c = nodes A`.

Departure from the text: item (b), `E_7 = ℝ^12`, is left out, because it would bring the spaces
`E_j` into this file. It is a step of the proof of (c) and is stated with those spaces in their
own file.
-/
def TwelveStages : Prop :=
  ∀ (A : Matrix (Fin 12) (Fin 12) ℝ) (b : Fin 12 → ℝ),
    Explicit A → HasOrder A b 9 →
      (∀ i j : Fin 12, i ≠ j → A i ≠ A j) ∧
      b 11 ≠ 0 ∧
      (∀ j : Fin 12, ∑ i : Fin 12, b i * A i j = b j * (1 - nodes A j)) ∧
      nodes A 11 = 1

end
-- END of the typed text

end Spec12
