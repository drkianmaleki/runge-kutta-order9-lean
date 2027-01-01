/-
RK/Defs.lean
============
The definitions that every certificate in this project is about: rooted trees, density, elementary
weights, the order conditions of a Runge–Kutta method, explicitness and nodes.

This file is the specification. It is short on purpose, so that a person can read all of it.
It uses plain Lean 4 with exact rational numbers (`Rat`) and no other library.
-/

namespace RK

/-! ## Rooted trees -/

/--
Rooted trees, written with the Butcher product.

* `leaf` is the tree `τ` with one vertex.
* `graft t u` is the tree `t` with the root of `u` attached to the root of `t` by a new edge.

The tree `[t₁, …, tₘ]`, whose root carries the subtrees `t₁, …, tₘ`, is
`graft (… (graft (graft leaf t₁) t₂) …) tₘ`. A rooted tree with several subtrees at a vertex has one
such term for each order in which the subtrees are attached. Order, density and elementary weights
do not depend on that order, and the statements of this project quantify over all terms, so they
cover every rooted tree.
-/
inductive BTree where
  | leaf : BTree
  | graft : BTree → BTree → BTree
  deriving DecidableEq, Repr

namespace BTree

/-- `|t|`: the number of vertices of `t`. -/
def order : BTree → Nat
  | leaf => 1
  | graft t u => t.order + u.order

/-- The product of the densities of the subtrees at the root of `t`. -/
def gammaKids : BTree → Nat
  | leaf => 1
  | graft t u => t.gammaKids * (u.order * u.gammaKids)

/-- The density `γ(t) = |t| · γ(t₁) ⋯ γ(tₘ)` for `t = [t₁, …, tₘ]`, with `γ(τ) = 1`. -/
def gamma (t : BTree) : Nat := t.order * t.gammaKids

/-- The tree `[t₁, …, tₘ]` whose root carries the listed subtrees; `node []` is `τ`. -/
def node (subtrees : List BTree) : BTree := subtrees.foldl graft leaf

end BTree

/-! ## Methods -/

/--
A Runge–Kutta tableau with `s` stages: the matrix `A`, as the list of its `s` rows, and the weights
`b`. Entry `a_{ij}` is entry `j` of row `i`. The nodes are not stored: they are the row sums of `A`
(see `nodes`).
-/
structure Tableau where
  A : List (List Rat)
  b : List Rat
  deriving DecidableEq, Repr

/-- `x · y = Σᵢ xᵢ yᵢ`, over the common length of the two lists. -/
def dot : List Rat → List Rat → Rat
  | a :: x, b :: y => a * b + dot x y
  | _, _ => 0

/-- The product `A v` of a matrix, given by its rows, and a vector. -/
def matVec (A : List (List Rat)) (v : List Rat) : List Rat := A.map fun row => dot row v

/-- The componentwise product `(xᵢ yᵢ)ᵢ` of two vectors. -/
def had : List Rat → List Rat → List Rat
  | a :: x, b :: y => a * b :: had x y
  | _, _ => []

/--
The elementary weight vector `Φ(t)`, one entry per stage:
`Φ(τ) = 1` and `Φ(t ∘ u) = Φ(t) ⊙ (A Φ(u))`.
For `t = [t₁, …, tₘ]` this is the componentwise product of the vectors `A Φ(tₖ)`.
-/
def Phi (A : List (List Rat)) : BTree → List Rat
  | .leaf => A.map fun _ => 1
  | .graft t u => had (Phi A t) (matVec A (Phi A u))

/-- The order condition of the tree `t`: `b · Φ(t) = 1 / γ(t)`. -/
def OrderCond (M : Tableau) (t : BTree) : Prop :=
  dot M.b (Phi M.A t) = 1 / (t.gamma : Rat)

instance (M : Tableau) (t : BTree) : Decidable (OrderCond M t) := by
  unfold OrderCond; infer_instance

/-- `M` satisfies the order conditions of all trees with at most `p` vertices. -/
def HasOrder (M : Tableau) (p : Nat) : Prop :=
  ∀ t : BTree, t.order ≤ p → OrderCond M t

/-- `M` satisfies the order conditions up to order `p`, and not all of those up to order `p + 1`. -/
def HasExactOrder (M : Tableau) (p : Nat) : Prop :=
  HasOrder M p ∧ ¬ HasOrder M (p + 1)

/-- Every order condition of a tree with exactly `n` vertices fails for `M`. -/
def AllFailAt (M : Tableau) (n : Nat) : Prop :=
  ∀ t : BTree, t.order = n → ¬ OrderCond M t

/-! ## Shape, explicitness, nodes -/

/-- `M` has `s` stages: `A` has `s` rows of `s` entries each, and `b` has `s` entries. -/
def WellFormed (M : Tableau) (s : Nat) : Prop :=
  M.A.length = s ∧ (∀ row ∈ M.A, row.length = s) ∧ M.b.length = s

instance (M : Tableau) (s : Nat) : Decidable (WellFormed M s) := by
  unfold WellFormed; infer_instance

/-- Entry `a_{i+1, j+1}` of the matrix (indices count from 0 here). -/
def entry (A : List (List Rat)) (i j : Nat) : Rat := (A.getD i []).getD j 0

/-- `M` is explicit: `a_{ij} = 0` whenever `j ≥ i` (the matrix is strictly lower triangular). -/
def Explicit (M : Tableau) : Prop :=
  ∀ i, i < M.A.length → ∀ j, j < M.A.length → i ≤ j → entry M.A i j = 0

instance (M : Tableau) : Decidable (Explicit M) := by
  unfold Explicit; infer_instance

/-- The sum of the entries of a list. -/
def total : List Rat → Rat
  | [] => 0
  | a :: x => a + total x

/-- The nodes `c = A 1`: `cᵢ` is the sum of row `i` of `A`. -/
def nodes (A : List (List Rat)) : List Rat := A.map total

/-- The same stages with other weights (an embedded formula). -/
def Tableau.withWeights (M : Tableau) (w : List Rat) : Tableau := ⟨M.A, w⟩

end RK
