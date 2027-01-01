/-
Blueprint12/Sec2.lean (track 12): the two bridges to track 13, and the claims of section 2
Typed by a model. A second model call compared it with the write-up. Whether a person has read it is in STATUS.md, not here.
-/
import Mathlib
import RK.Defs
import Spec12.Main
import Blueprint12.Defs

set_option autoImplicit false

namespace Blueprint12

-- BEGIN of the typed text
noncomputable section

/--
T12-0.1 (not in the write-up; section 4.2 of the plan of 30 December): the two definitions of
order agree, and so do the two definitions of explicitness.

For every number of stages `s`, every `p`, every rational `s` by `s` matrix `A` and every
rational weight vector `b`, let `M` be the tableau of track 13 whose lists hold the entries of
`A` and `b` (row `i` of `M.A` is `List.ofFn (fun j => A i j)`, and `M.b` is `List.ofFn b`).
Then

* `M` has order at least `p` in the sense of track 13 (`RK.HasOrder M p`, exact rational
  arithmetic on lists) exactly when the real matrix and the real weights with the same entries
  have order at least `p` in the sense of track 12 (`Spec12.HasOrder`);
* `M` is `RK.Explicit` exactly when the real matrix is `Spec12.Explicit`.

The real matrix is `A.map` of the cast from the rationals, the real weights are
`fun i => (b i : ℝ)`. For `s = 0` both sides of the first equivalence are true for `p = 0` and
false for `p ≥ 1`, and both sides of the second are true.
-/
def C0_1 : Prop :=
  ∀ (s p : ℕ) (A : Matrix (Fin s) (Fin s) ℚ) (b : Fin s → ℚ),
    (RK.HasOrder
        (RK.Tableau.mk
          (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
          (List.ofFn b)) p ↔
      Spec12.HasOrder (A.map (fun x : ℚ => (x : ℝ))) (fun i : Fin s => ((b i : ℚ) : ℝ)) p) ∧
    (RK.Explicit
        (RK.Tableau.mk
          (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
          (List.ofFn b)) ↔
      Spec12.Explicit (A.map (fun x : ℚ => (x : ℝ))))

/--
T12-0.2 (not in the write-up; follows from T13-S1 and T12-0.1): the definition of track 12 can
be satisfied at order 9 with 13 stages. There are a real 13 by 13 matrix `A` and weights `b`
such that `A` is strictly lower triangular and the method has order at least 9 in the sense of
`Spec12`.

The method S1 of track 13 is not named here, because its file is not among the imports; the
claim is the existence that S1 gives through `C0_1`.
-/
def C0_2 : Prop :=
  ∃ (A : Matrix (Fin 13) (Fin 13) ℝ) (b : Fin 13 → ℝ),
    Spec12.Explicit A ∧ Spec12.HasOrder A b 9

/--
T12-2.3, Lemma 2.3 of the write-up (`lem:W20`, project name W2.0): first properties of the
spaces `E_j` and `D_j`. For every number of stages `s` and every real `s` by `s` matrix `A`:

* (a) If `A` is strictly lower triangular, then at stage 1 (every index `i` with
  `(i : ℕ) = 0`; there is none if `s = 0`): the stage vector of the tree with one vertex is `1`,
  the stage vector of every tree with at least two vertices is `0`, and every vector of every
  `D A j` is `0`. The text says "the value at stage 1 is `I(v)(0)`" for expressions; here the
  spaces are spans over trees, and the interpretation of a tree with `n` vertices is a multiple
  of `t^(n-1)`, which at `0` is `1` for `n = 1` and `0` otherwise.
* (b) `E_j ⊙ E_k ⊂ E_(j+k)`, `A E_j ⊂ E_(j+1)`, `D_j ⊙ E_k ⊂ D_(j+k)`, `A D_j ⊂ D_(j+1)`, and
  `E_j = 𝒫_j(c) + D_j`, where `𝒫_j(c)` is `Submodule.map (evalNodes A) (P j)`.
* (c) For weights `b` such that the method has order at least `p`, and for `j + 1 ≤ p`
  (the text has `j = p - 1`; typed with `j` so that no subtraction of natural numbers occurs
  and `p = 0` claims nothing): `b · v = 0` for every `v` in `D A j`, and
  `∑ i, b i * f(c_i) = ∫_0^1 f` for every polynomial `f` of degree at most `j`. The sum is
  `dotProduct b (evalNodes A f)`, the integral is `integ f 1`.
* (d) `D_0 = D_1 = {0}`, `D_2 = ℝ τ`, and, if `A` is strictly lower triangular, `τ_2 = -c_2^2/2`
  at stage 2 (every index `i` with `(i : ℕ) = 1`; there is none if `s ≤ 1`).

Added (not parts of Lemma 2.3; Definition 2.1 and Section 2.2 state them, and later proofs use
them without saying so):

* `E A j ≤ E A k` and `D A j ≤ D A k` for `j ≤ k`;
* the power `c^k` lies in `E A j` for `k ≤ j`;
* `d_k` lies in `D A k` for `k ≥ 2`;
* `D A j ≤ E A j`.

Departure from the text: the section assumes throughout that `A` is strictly lower triangular.
Here this is a hypothesis only where it is needed, in (a) and in the formula for `τ_2`; all
other parts hold for every square matrix.
-/
def C2_3 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    -- (a)
    (Spec12.Explicit A → ∀ i : Fin s, (i : ℕ) = 0 →
      (Spec12.Phi A RK.BTree.leaf i = 1 ∧
        (∀ t : RK.BTree, 2 ≤ t.order → Spec12.Phi A t i = 0) ∧
        (∀ (j : ℕ) (v : Fin s → ℝ), v ∈ D A j → v i = 0))) ∧
    -- (b)
    ((∀ (j k : ℕ) (v w : Fin s → ℝ), v ∈ E A j → w ∈ E A k → v * w ∈ E A (j + k)) ∧
      (∀ (j : ℕ) (v : Fin s → ℝ), v ∈ E A j → Matrix.mulVec A v ∈ E A (j + 1)) ∧
      (∀ (j k : ℕ) (v w : Fin s → ℝ), v ∈ D A j → w ∈ E A k → v * w ∈ D A (j + k)) ∧
      (∀ (j : ℕ) (v : Fin s → ℝ), v ∈ D A j → Matrix.mulVec A v ∈ D A (j + 1)) ∧
      (∀ j : ℕ, E A j = Submodule.map (evalNodes A) (P j) ⊔ D A j)) ∧
    -- (c)
    (∀ (b : Fin s → ℝ) (p j : ℕ), Spec12.HasOrder A b p → j + 1 ≤ p →
      ((∀ v : Fin s → ℝ, v ∈ D A j → dotProduct b v = 0) ∧
        (∀ f : Polynomial ℝ, f ∈ P j → dotProduct b (evalNodes A f) = integ f 1))) ∧
    -- (d)
    (D A 0 = ⊥ ∧
      D A 1 = ⊥ ∧
      D A 2 = Submodule.span ℝ ({tau A} : Set (Fin s → ℝ)) ∧
      (Spec12.Explicit A → ∀ i : Fin s, (i : ℕ) = 1 →
        tau A i = -((Spec12.nodes A i) ^ 2 / 2))) ∧
    -- added
    ((∀ j k : ℕ, j ≤ k → E A j ≤ E A k) ∧
      (∀ j k : ℕ, j ≤ k → D A j ≤ D A k) ∧
      (∀ j k : ℕ, k ≤ j → Spec12.nodes A ^ k ∈ E A j) ∧
      (∀ k : ℕ, 2 ≤ k → d A k ∈ D A k) ∧
      (∀ j : ℕ, D A j ≤ E A j))

/--
T12-2.4, Lemma 2.4 of the write-up (`lem:N`, project name W2.4(a)): the annihilators `N_j`.
For every number of stages `s`, every real `s` by `s` matrix `A` and every `j`:

* `N_(j+1) ⊂ N_j`;
* `dim N_j = s - dim E_j`, typed as the sum `dim N_j + dim E_j = s`, without a subtraction of
  natural numbers;
* if `ρ` lies in `N_(j+1)`, then `ρ A` and `ρ C` lie in `N_j`. The row `ρ A` is
  `Matrix.vecMul ρ A`. The row `ρ C`, with `C = diag(c)`, has the entries `ρ_i c_i`; it is typed
  as the pointwise product `ρ * Spec12.nodes A`.

Departure from the text: the standing hypothesis that `A` is strictly lower triangular is not
needed and is left out.
-/
def C2_4 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ),
    N A (j + 1) ≤ N A j ∧
    Module.finrank ℝ (N A j) + Module.finrank ℝ (E A j) = s ∧
    (∀ ρ : Fin s → ℝ, ρ ∈ N A (j + 1) →
      (Matrix.vecMul ρ A ∈ N A j ∧ ρ * Spec12.nodes A ∈ N A j))

/--
T12-2.5, Proposition 2.5 of the write-up (`prop:adjoint`, project name W2.1(a); Lemma 8 of
Fang's preprint): the adjoint rows lie in the annihilators. For a method of order at least `p`
and `1 ≤ r ≤ p - 1`, the row `Δ_r` lies in `N_(p-1-r)`.

Typed without a subtraction of natural numbers: for every `r ≥ 1` and every `j` with
`r + j + 1 ≤ p`, `Delta A b r` lies in `N A j`. The case `r + j + 1 = p` is `j = p - 1 - r`,
the statement of the text; smaller `j` add nothing new, because `N_(j+1) ⊂ N_j` (and a method
of order at least `p` has order at least `r + j + 1`). The condition `r ≤ p - 1` follows from
`r + j + 1 ≤ p`.

Departure from the text: the standing hypothesis that `A` is strictly lower triangular is not
needed (the sum in `Delta` runs over all stages) and is left out.
-/
def C2_5 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p r j : ℕ),
    Spec12.HasOrder A b p → 1 ≤ r → r + j + 1 ≤ p → Delta A b r ∈ N A j

end
-- END of the typed text

end Blueprint12
