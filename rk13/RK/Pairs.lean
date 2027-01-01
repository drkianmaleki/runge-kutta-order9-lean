/-
RK/Pairs.lean
=============
What the certificates assert, as three short definitions: an explicit method of exact order `p`,
an embedded pair, and a tableau that extends another by one stage the weights do not use.

This file is part of what has to be read to know what was proved. It contains no proofs.
-/
import RK.Defs

namespace RK

/--
`M` is an explicit Runge-Kutta method with `s` stages and nodes `c`, of order exactly `p`:
the tableau has the right shape, the matrix is strictly lower triangular, `c` is the vector of row
sums, every order condition of order at most `p` holds, and some condition of order `p + 1` fails.
-/
structure IsExplicitMethod (M : Tableau) (c : List Rat) (s p : Nat) : Prop where
  wellFormed : WellFormed M s
  explicit : Explicit M
  nodes : nodes M.A = c
  order : HasOrder M p
  notHigher : ¬ HasOrder M (p + 1)

/--
`(M, bhat)` is an embedded pair of orders `p(q)` on `s` stages: `M` is an explicit method of order
exactly `p`, and the second weight vector `bhat`, on the same stages, has order exactly `q`.
-/
structure IsEmbeddedPair (M : Tableau) (bhat c : List Rat) (s p q : Nat) : Prop where
  method : IsExplicitMethod M c s p
  hatLength : bhat.length = s
  hatOrder : HasOrder (M.withWeights bhat) q
  hatNotHigher : ¬ HasOrder (M.withWeights bhat) (q + 1)

/--
`N` is `M` with one more stage that the weights of `N` do not use: the first rows of `N.A` are the
rows of `M.A` with a zero appended, there is exactly one further row, and the weights of `N` are
those of `M` followed by zero.
-/
def ExtendsByUnusedStage (M N : Tableau) : Prop :=
  N.A.length = M.A.length + 1 ∧ N.A.take M.A.length = M.A.map (· ++ [0]) ∧ N.b = M.b ++ [0]

instance (M N : Tableau) : Decidable (ExtendsByUnusedStage M N) := by
  unfold ExtendsByUnusedStage; infer_instance

/--
What is certified about one member of the 13-stage family (SPEC.md, section 4).

* `M`, with nodes `c`, is an explicit 13-stage method of order exactly 9.
* With the weights `bhat97` on the same stages it is a 9(7) pair, and `bhat97` fails every order
  condition of order 8.
* `N` is `M` with a fourteenth stage that its weights do not use. With the weights `bhat98` it is a
  9(8) pair on 14 stages, and `bhat98` fails every order condition of order 9.
-/
structure CertifiedMember (M : Tableau) (c bhat97 : List Rat) (N : Tableau) (c14 bhat98 : List Rat) :
    Prop where
  method : IsExplicitMethod M c 13 9
  pair97 : IsEmbeddedPair M bhat97 c 13 9 7
  hat97AllFail8 : AllFailAt (M.withWeights bhat97) 8
  extends14 : ExtendsByUnusedStage M N
  pair98 : IsEmbeddedPair N bhat98 c14 14 9 8
  hat98AllFail9 : AllFailAt (N.withWeights bhat98) 9

end RK
