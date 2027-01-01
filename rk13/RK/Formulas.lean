/-
RK/Formulas.lean
================
The closed formulas for the two embedded pairs of a 13-stage member (SPEC.md, section 5; they are
Proposition 6.1 and Theorem 6.3 of the report of 11 December 2026).

The certificates in `RK/Cert/` show, for each member, that the stored embedded weights and the
stored fourteenth stage are exactly what these formulas give. The formulas are not needed for the
statements "this tableau is a 9(7) pair" and "this tableau is a 9(8) pair"; those are proved from
the stored numbers alone.

This file contains definitions only.
-/
import RK.Defs

namespace RK

/-- The row vector `u A`: its `j`-th entry is the sum over `i` of `u_i * a_ij`. -/
def vecMat (u : List Rat) (A : List (List Rat)) : List Rat :=
  (List.range A.length).map fun j => dot u (A.map fun row => row.getD j 0)

/--
The defect row of the simplifying assumption `D(2)`:
`delta1(j) = (sum over i of b_i c_i a_ij) - b_j (1 - c_j ^ 2) / 2`, with `c` the row sums of `A`.
-/
def delta1 (M : Tableau) : List Rat :=
  List.zipWith (· - ·) (vecMat (had M.b (nodes M.A)) M.A)
    (List.zipWith (fun bj cj => bj * (1 - cj ^ 2) / 2) M.b (nodes M.A))

/-- `kappa = delta1 . c ^ 7`. -/
def kappa (M : Tableau) : Rat := dot (delta1 M) ((nodes M.A).map (· ^ 7))

/-- `d7 = delta1 / kappa`, so that `d7 . c ^ 7 = 1` when `kappa` is not zero. -/
def d7 (M : Tableau) : List Rat := (delta1 M).map (· / kappa M)

/-- The embedded weights of the 9(7) pair with parameter `t`: `b + t d7`. -/
def pair97Weights (M : Tableau) (t : Rat) : List Rat :=
  List.zipWith (fun bj dj => bj + t * dj) M.b (d7 M)

/-- The distinct nodes of the stages `j` with `delta1(j)` not zero. -/
def nodesJ (M : Tableau) : List Rat :=
  (((delta1 M).zip (nodes M.A)).filter fun p => p.1 ≠ 0).map (·.2) |>.eraseDups

/--
The row vector `v` of the 9(8) construction for the new node `xi`:
`v_j = d7(j) * (product of (xi - x) over the nodes x in nodesJ other than c_j)`.
Where `delta1(j) = 0` this is zero.
-/
def vRow (M : Tableau) (xi : Rat) : List Rat :=
  List.zipWith (fun dj cj => dj * (((nodesJ M).filter (· ≠ cj)).map (xi - ·)).foldl (· * ·) 1)
    (d7 M) (nodes M.A)

/-- The new row of the matrix: `v A + alpha d7`. -/
def row14 (M : Tableau) (xi alpha : Rat) : List Rat :=
  List.zipWith (fun x dj => x + alpha * dj) (vecMat (vRow M xi) M.A) (d7 M)

/-- The tableau with the extra stage, and weights `(b, 0)`. -/
def extend14 (M : Tableau) (xi alpha : Rat) : Tableau :=
  ⟨M.A.map (· ++ [0]) ++ [row14 M xi alpha ++ [0]], M.b ++ [0]⟩

/-- The embedded weights of the 9(8) pair: `(b - lam v, lam)`. -/
def pair98Weights (M : Tableau) (xi lam : Rat) : List Rat :=
  List.zipWith (fun bj vj => bj - lam * vj) M.b (vRow M xi) ++ [lam]

/-- Hypothesis (H1) of the 9(8) theorem: the stages with `delta1(j)` not zero have exactly eight
distinct nodes, and `kappa` is not zero. -/
def HypH1 (M : Tableau) : Prop := (nodesJ M).length = 8 ∧ kappa M ≠ 0

instance (M : Tableau) : Decidable (HypH1 M) := by unfold HypH1; infer_instance

/--
Hypothesis (H2) of the 9(8) theorem: at every stage `j` with `delta1(j)` not zero,
`(A c)_j = c_j ^ 2 / 2`, `(A c ^ 2)_j = c_j ^ 3 / 3` and `(A (A c))_j = c_j ^ 3 / 6`.
-/
def HypH2 (M : Tableau) : Prop :=
  ∀ j, j < M.A.length → (delta1 M).getD j 0 ≠ 0 →
    (matVec M.A (nodes M.A)).getD j 0 = ((nodes M.A).getD j 0) ^ 2 / 2 ∧
    (matVec M.A ((nodes M.A).map (· ^ 2))).getD j 0 = ((nodes M.A).getD j 0) ^ 3 / 3 ∧
    (matVec M.A (matVec M.A (nodes M.A))).getD j 0 = ((nodes M.A).getD j 0) ^ 3 / 6

instance (M : Tableau) : Decidable (HypH2 M) := by unfold HypH2; infer_instance

/--
The stored pairs of a member are instances of the closed formulas (SPEC.md, section 5): the method
`M` satisfies (H1) and (H2); the 9(7) weights are `b + t d7` with `t` not zero; the 14-stage tableau
`N` and the 9(8) weights are those of the construction with a new node `xi` that is not a node of
`nodesJ`, a number `alpha`, and `lam` not zero.
-/
structure PairsByFormula (M : Tableau) (bhat97 : List Rat) (N : Tableau) (bhat98 : List Rat)
    (t xi alpha lam : Rat) : Prop where
  h1 : HypH1 M
  h2 : HypH2 M
  t_ne : t ≠ 0
  hat97 : bhat97 = pair97Weights M t
  xi_new : xi ∉ nodesJ M
  lam_ne : lam ≠ 0
  tableau14 : N = extend14 M xi alpha
  hat98 : bhat98 = pair98Weights M xi lam

end RK
