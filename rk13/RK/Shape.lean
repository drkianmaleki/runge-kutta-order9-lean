/-
RK/Shape.lean
=============
A remark on the definitions, with its proof.

`dot` and `had` in `RK/Defs.lean` run over the common length of two lists. For a tableau of the
right shape nothing is ever cut off: every elementary weight vector has exactly one entry per
stage, so in `b · Φ(t)` and in `Φ(t) ⊙ A Φ(u)` both lists have the length `s`.

The certificates do not use this file. It is here so that the reader does not have to take the
remark on trust.
-/
import RK.Defs

namespace RK

theorem had_length : ∀ x y : List Rat, (had x y).length = min x.length y.length
  | [], _ => by simp [had]
  | _ :: _, [] => by simp [had]
  | _ :: x, _ :: y => by
    have ih := had_length x y
    simp only [had, List.length_cons, ih]
    omega

theorem matVec_length (A : List (List Rat)) (v : List Rat) : (matVec A v).length = A.length := by
  simp [matVec]

/-- Every elementary weight vector has one entry per row of `A`. -/
theorem phi_length (A : List (List Rat)) : ∀ t : BTree, (Phi A t).length = A.length
  | .leaf => by simp [Phi]
  | .graft t u => by
    have iht := phi_length A t
    simp only [Phi, had_length, matVec_length, iht]
    omega

/-- For a tableau with `s` stages, the weights and every elementary weight vector have length `s`,
so the dot product in the order condition runs over all `s` stages. -/
theorem orderCond_lengths {M : Tableau} {s : Nat} (h : WellFormed M s) (t : BTree) :
    M.b.length = s ∧ (Phi M.A t).length = s :=
  ⟨h.2.2, by rw [phi_length, h.1]⟩

end RK
