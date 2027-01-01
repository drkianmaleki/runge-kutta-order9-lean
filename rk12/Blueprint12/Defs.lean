/-
Blueprint12/Defs.lean (track 12): the definitions that sections 2 to 7 share
Typed by a model. A second model call compared it with the write-up. Whether a person has read it is in STATUS.md, not here.
-/
import Mathlib
import RK.Defs
import Spec12.Main

set_option autoImplicit false

namespace Blueprint12

-- BEGIN of the typed text
noncomputable section

/-! ## The defects `tau`, `d k` and `q` -/

/--
The defect `τ = A c - c^2 / 2` of the write-up (Section 2.2), a column with one entry per stage.
Here `c = A 1` is `Spec12.nodes A`; the nodes are not defined a second time in this file.
Entry `i` is `∑ j, A i j * c j - (c i)^2 / 2`. Powers and products of columns are the pointwise
powers and products of functions.
-/
def tau {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Fin s → ℝ :=
  Matrix.mulVec A (Spec12.nodes A) - (1 / 2 : ℝ) • Spec12.nodes A ^ (2 : ℕ)

/--
The defect `d_k = A c^(k-1) - c^k / k` of the write-up (Section 2.2), meant for `k ≥ 2`;
`d A 2 = tau A`. Entry `i` is `∑ j, A i j * (c j)^(k-1) - (c i)^k / k`.
For `k = 1` it is the zero column. For `k = 0` it has no meaning (the subtraction `k - 1` of
natural numbers stops at 0 and `1 / 0 = 0`, so the value is `c`); do not use it there.
-/
def d {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) : Fin s → ℝ :=
  Matrix.mulVec A (Spec12.nodes A ^ (k - 1)) - (1 / (k : ℝ)) • Spec12.nodes A ^ k

/-- The column `q = A τ` of the write-up (Sections 2.2 and 6.1). -/
def q {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Fin s → ℝ :=
  Matrix.mulVec A (tau A)

/-! ## The spaces `E A j`, `D A j` and the annihilator `N A j` -/

/--
The defect of a rooted tree `t` with `n` vertices: its stage vector minus `(n / γ(t)) c^(n-1)`.
In the words of the write-up: the monomial expression `v_t` has degree `n - 1` and interpretation
`n t^(n-1) / γ(t)` (Remark 2.2), and `c^(n-1)` has interpretation `t^(n-1)`, so this is the value
of an expression of degree `n - 1` whose interpretation is zero. A tree has at least one vertex,
so the subtraction `n - 1` is harmless. For the tree with one vertex the defect is `0`.
-/
def treeDefect {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t : RK.BTree) : Fin s → ℝ :=
  Spec12.Phi A t - ((t.order : ℝ) / (t.gamma : ℝ)) • Spec12.nodes A ^ (t.order - 1)

/--
The space `E_j` of Definition 2.1: the values of the expressions of degree at most `j`.
Typed as the span of the stage vectors `Spec12.Phi A t` of the rooted trees `t` with at most
`j + 1` vertices (a tree with `n` vertices gives a monomial expression of degree `n - 1`, and
every monomial expression comes from a tree, Remark 2.2).
-/
def E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) : Submodule ℝ (Fin s → ℝ) :=
  Submodule.span ℝ (Spec12.Phi A '' {t : RK.BTree | t.order ≤ j + 1})

/--
The defect space `D_j` of Definition 2.1: the values of the expressions of degree at most `j`
whose interpretation is the zero polynomial.

Departure from the text, in form only: it is typed as the span of the vectors `treeDefect A t`
over the rooted trees `t` with at most `j + 1` vertices. This is the same space. If
`∑ λ_t v_t` has interpretation zero, then `∑ λ_t (n_t / γ_t) c^(n_t - 1)` is the zero column, so
the value is `∑ λ_t treeDefect A t`; and each `treeDefect A t` is the value of an expression of
degree at most `j` with interpretation zero. What the text needs of its own form belongs to
Lemma 2.3.
-/
def D {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) : Submodule ℝ (Fin s → ℝ) :=
  Submodule.span ℝ (treeDefect A '' {t : RK.BTree | t.order ≤ j + 1})

/--
The annihilator `N_j` of `E_j` (Section 2.4): the rows `ρ` with `ρ · v = 0` for every `v` in
`E A j`. Rows are functions `Fin s → ℝ`, and `ρ · v` is `dotProduct ρ v`.
Membership unfolds to `∀ v ∈ E A j, dotProduct ρ v = 0`.
-/
def N {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) : Submodule ℝ (Fin s → ℝ) where
  carrier := {ρ : Fin s → ℝ | ∀ v ∈ E A j, dotProduct ρ v = 0}
  add_mem' := by
    intro ρ σ hρ hσ v hv
    have h1 : dotProduct ρ v = 0 := hρ v hv
    have h2 : dotProduct σ v = 0 := hσ v hv
    have h : dotProduct (ρ + σ) v = dotProduct ρ v + dotProduct σ v := by
      simp [dotProduct, add_mul, Finset.sum_add_distrib]
    rw [h, h1, h2, add_zero]
  zero_mem' := by
    intro v _
    simp [dotProduct]
  smul_mem' := by
    intro r ρ hρ v hv
    have h1 : dotProduct ρ v = 0 := hρ v hv
    have h : dotProduct (r • ρ) v = r * dotProduct ρ v := by
      simp [dotProduct, Finset.mul_sum, mul_assoc]
    rw [h, h1, mul_zero]

/-! ## Adjoint rows -/

/--
The adjoint row `Δ_r = b C^(r-1) A - (1/r) b ⊙ (1 - c^r)` of Section 2.4, meant for `r ≥ 1`.
Entry `j` is `∑ i, b i * (c i)^(r-1) * A i j - (1/r) * (b j * (1 - (c j)^r))`.
The sum runs over all stages `i`; for a strictly lower triangular `A` this is the sum over
`i > j` of the text. The simplifying assumption `D(1)` is `Delta A b 1 = 0`.
For `r = 0` the value has no meaning (`r - 1 = 0` and `1 / 0 = 0`); do not use it there.
-/
def Delta {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (r : ℕ) : Fin s → ℝ :=
  Matrix.vecMul (b * Spec12.nodes A ^ (r - 1)) A -
    (1 / (r : ℝ)) • (b * (1 - Spec12.nodes A ^ r))

/-! ## Polynomials: `P k`, evaluation at the nodes, `Q A j`, integrals, the quartic `R` -/

/--
The space `𝒫_k` of real polynomials of degree at most `k`, as a submodule of the polynomials:
Mathlib's `Polynomial.degreeLT ℝ (k + 1)`. Use this one shape for "`f ∈ 𝒫_k`".
-/
def P (k : ℕ) : Submodule ℝ (Polynomial ℝ) :=
  Polynomial.degreeLT ℝ (k + 1)

/--
The linear map `f ↦ f(c)`: the column with the entries `f(c_i)`, where `c = Spec12.nodes A`.
By definition `evalNodes A f i = Polynomial.eval (Spec12.nodes A i) f`.
The space `𝒫_j(c)` of Lemma 2.3(b) is `(P j).map (evalNodes A)`.
-/
def evalNodes {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Polynomial ℝ →ₗ[ℝ] (Fin s → ℝ) where
  toFun f := fun i => Polynomial.eval (Spec12.nodes A i) f
  map_add' := by
    intro f g
    funext i
    simp
  map_smul' := by
    intro r f
    funext i
    simp

/--
The space `𝒬_j` of Lemma 3.3: the polynomials `f` of degree at most `j` with `f(c)` in `D_j`.
It is a space of polynomials, not of columns. Its dimension is the number `π_j` of the text.
-/
def Q {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) : Submodule ℝ (Polynomial ℝ) :=
  P j ⊓ Submodule.comap (evalNodes A) (D A j)

/--
The integral of the polynomial `f` from `0` to `x`: Mathlib's interval integral of
`t ↦ f(t)` over `0..x`. This is the one way in which this project writes the integrals of the
write-up: `∫_0^x f` is `integ f x`, and `∫_0^1 f` is `integ f 1`. A product under the integral
is a product of polynomials, e.g. `∫_0^1 t^j R(t) dt` is `integ (Polynomial.X ^ j * R) 1`.
-/
def integ (f : Polynomial ℝ) (x : ℝ) : ℝ :=
  intervalIntegral (fun t : ℝ => Polynomial.eval t f) 0 x MeasureTheory.volume

/--
The quartic `R(t) = t^4 - (20/9) t^3 + (5/3) t^2 - (10/21) t + 5/126` of Section 3.1
(the project's files call it `D(t)`).
-/
def R : Polynomial ℝ :=
  (Polynomial.X : Polynomial ℝ) ^ 4 -
    Polynomial.C (20 / 9 : ℝ) * Polynomial.X ^ 3 +
    Polynomial.C (5 / 3 : ℝ) * Polynomial.X ^ 2 -
    Polynomial.C (10 / 21 : ℝ) * Polynomial.X +
    Polynomial.C (5 / 126 : ℝ)

/-! ## Rows and nodes -/

/--
"Rows 1 to `n` of `A` are pairwise distinct": the method has at least `n` stages, and the rows
with the indices `0, …, n - 1` are pairwise distinct (`A i` is row `i`; stage `i` of the text is
index `i - 1`).

The text takes for granted that the rows exist; here `n ≤ s` is part of the definition, because
the claims that use it need it (Lemma 3.6, Lemma K.3 and Lemma (C) argue with the last of these
rows). For `n ≤ 1` the second part says nothing.
-/
def RowsDistinct {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (n : ℕ) : Prop :=
  n ≤ s ∧ ∀ i j : Fin s, (i : ℕ) < n → (j : ℕ) < n → i ≠ j → A i ≠ A j

/--
"`c_2 ≠ 0`": the second stage exists (it is the index `1`) and its node is not `0`.
False for methods with fewer than two stages.
-/
def SecondNodeNe {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∃ i : Fin s, (i : ℕ) = 1 ∧ Spec12.nodes A i ≠ 0

/-! ## The support of `tau` and node values -/

/--
The support `T` of `τ` (Section 2.5): the set of stages `i` with `τ_i ≠ 0`.
A stage is off `T` if `tau A i = 0`.
-/
def T {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Set (Fin s) :=
  {i | tau A i ≠ 0}

/--
The number `m` of node values that occur on `T` (Section 2.5): the number of elements of the
set of the nodes `c_i` with `i` in `T A`. "`τ` sits on one node value" is `m A = 1`.
-/
def m {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : ℕ :=
  (Spec12.nodes A '' T A).ncard

/--
"There are at least `n` node values": the set of the numbers that occur as some node `c_i` has
at least `n` elements. For `n ≥ 1` this needs at least `n` stages.
-/
def NodeValues {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (n : ℕ) : Prop :=
  n ≤ (Set.range (Spec12.nodes A)).ncard

/-! ## The hypothesis (H_K) and the setting of Section 6 -/

/--
The hypothesis (H_K) of Definition 4.5, for the method with matrix `A` and weights `b`:
`A` is strictly lower triangular, the method has order at least 9, `c_2 ≠ 0`, rows 1 to 6 of `A`
are pairwise distinct, `dim D_4 = 3`, `dim D_5 = 4`, and `c ⊙ R(c)` lies in `D_5`.
The column `c ⊙ R(c)` is the pointwise product `Spec12.nodes A * evalNodes A R`.
-/
structure HK {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) : Prop where
  /-- `A` is strictly lower triangular. -/
  expl : Spec12.Explicit A
  /-- The method has order at least 9. -/
  ord : Spec12.HasOrder A b 9
  /-- `c_2 ≠ 0`. -/
  c2 : SecondNodeNe A
  /-- Rows 1 to 6 of `A` are pairwise distinct. -/
  rows : RowsDistinct A 6
  /-- `dim D_4 = 3`. -/
  dimD4 : Module.finrank ℝ (D A 4) = 3
  /-- `dim D_5 = 4`. -/
  dimD5 : Module.finrank ℝ (D A 5) = 4
  /-- `c ⊙ R(c) ∈ D_5`. -/
  cR : Spec12.nodes A * evalNodes A R ∈ D A 5

/--
The setting of Section 6.1: the hypotheses of Theorem 6.1 (Theorem K_1). No weights occur.
`A` is strictly lower triangular, there are at least five node values, `c_2 ≠ 0`, rows 1 to 5
of `A` are pairwise distinct, `dim D_3 = 2`, `dim D_4 = 3`, and `m = 1`.
From `rows` one gets `5 ≤ s`, so the stages 2, 3, 4, 5 of the text (indices 1, 2, 3, 4) exist.
The letters `a, u, v, p, r, σ, w, x_2, x_3, x_4` of the text are entries of `Spec12.nodes A`
and of `A` at these indices; they are not part of this definition.
-/
structure K1Setting {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop where
  /-- `A` is strictly lower triangular. -/
  expl : Spec12.Explicit A
  /-- There are at least five node values. -/
  five : NodeValues A 5
  /-- `c_2 ≠ 0`. -/
  c2 : SecondNodeNe A
  /-- Rows 1 to 5 of `A` are pairwise distinct. -/
  rows : RowsDistinct A 5
  /-- `dim D_3 = 2`. -/
  dimD3 : Module.finrank ℝ (D A 3) = 2
  /-- `dim D_4 = 3`. -/
  dimD4 : Module.finrank ℝ (D A 4) = 3
  /-- `τ` sits on one node value. -/
  m1 : m A = 1

/-! ## Tests of the definitions -/

-- Test 1: the stage vector of the tree with two vertices is the column of nodes.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Spec12.Phi A (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) = Spec12.nodes A := by
  funext i
  simp [Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct]

-- Test 2: the nodes lie in `E A 1`.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Spec12.nodes A ∈ E A 1 := by
  have h : Spec12.Phi A (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) = Spec12.nodes A := by
    funext i
    simp [Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct]
  have hmem : (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf).order ≤ 1 + 1 := by
    first | decide | simp [RK.BTree.order]
  rw [← h]
  unfold E
  exact Submodule.subset_span ⟨RK.BTree.graft RK.BTree.leaf RK.BTree.leaf, hmem, rfl⟩

-- Test 3: `tau` lies in `D A 2`; it is the defect of the tree with three vertices in a row.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : tau A ∈ D A 2 := by
  have h : treeDefect A
      (RK.BTree.graft RK.BTree.leaf (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf)) = tau A := by
    funext i
    first
      | (norm_num [treeDefect, tau, Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct,
          RK.BTree.order, RK.BTree.gamma, RK.BTree.gammaKids]; done)
      | (simp [treeDefect, tau, Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct,
          RK.BTree.order, RK.BTree.gamma, RK.BTree.gammaKids]; ring)
  have hmem : (RK.BTree.graft RK.BTree.leaf
      (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf)).order ≤ 2 + 1 := by
    first | decide | simp [RK.BTree.order]
  rw [← h]
  unfold D
  exact Submodule.subset_span
    ⟨RK.BTree.graft RK.BTree.leaf (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf), hmem, rfl⟩

-- Test 4: `d_2 = τ`.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : d A 2 = tau A := by
  first
    | (simp [d, tau]; done)
    | (funext i; norm_num [d, tau]; done)
    | (funext i; simp [d, tau]; ring)

-- Test 5: `evalNodes A f` is the column of the values of `f` at the nodes.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (f : Polynomial ℝ) (i : Fin s) :
    evalNodes A f i = Polynomial.eval (Spec12.nodes A i) f := rfl

-- Test 6: Euler's method (one stage, `A = 0`, `b = 1`) has order 1 and not order 2.
example :
    Spec12.HasOrder (0 : Matrix (Fin 1) (Fin 1) ℝ) (fun _ => 1) 1 ∧
      ¬ Spec12.HasOrder (0 : Matrix (Fin 1) (Fin 1) ℝ) (fun _ => 1) 2 := by
  constructor
  · intro t ht
    have hpos : ∀ w : RK.BTree, 1 ≤ w.order := by
      intro w
      induction w with
      | leaf =>
        first | exact Nat.le_refl 1 | simp [RK.BTree.order]
      | graft a b iha ihb =>
        first
          | (show 1 ≤ a.order + b.order; omega)
          | (simp only [RK.BTree.order]; omega)
    cases t with
    | leaf =>
      simp [Spec12.Phi, RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]
    | graft a b =>
      exfalso
      have ha := hpos a
      have hb := hpos b
      have hab : a.order + b.order ≤ 1 := ht
      omega
  · intro h
    have h2 := h (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf)
      (by first | decide | simp [RK.BTree.order])
    norm_num [Spec12.Phi, RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids,
      Matrix.mulVec, dotProduct] at h2

end
-- END of the typed text

end Blueprint12
