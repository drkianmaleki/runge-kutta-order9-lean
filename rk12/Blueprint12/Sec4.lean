/-
Blueprint12/Sec4.lean (track 12): the claims of section 4: strict growth and the count to eleven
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

/-! ## The matrix `Theta` of Section 4.1 -/

/--
The matrix `Θ = (I - C)(A - ½ (I - C))` of Section 4.1, where `C = diag(c)` is the diagonal
matrix of the nodes `c = Spec12.nodes A` (the project's files call this matrix `T`; in
`Blueprint12.Defs` the letter `T` is the support of `τ`).

It is typed as the matrix product of the text: `1` is the identity matrix and
`Matrix.diagonal (Spec12.nodes A)` is `C`. Entry `(i, j)` is
`(1 - c_i) * (a_ij - ½ δ_ij (1 - c_i))`. The row `b Θ` is `Matrix.vecMul b (Theta A)`.
-/
def Theta {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Matrix (Fin s) (Fin s) ℝ :=
  ((1 : Matrix (Fin s) (Fin s) ℝ) - Matrix.diagonal (Spec12.nodes A)) *
    (A - (1 / 2 : ℝ) •
      ((1 : Matrix (Fin s) (Fin s) ℝ) - Matrix.diagonal (Spec12.nodes A)))

/-! ## The claims of Section 4 -/

/--
T12-4.1, Lemma 4.1 of the write-up (`lem:E1`, project name Lemma E.1), together with the
identity (4.1) (`eq:bTheta`). For every number of stages `s`, every real `s` by `s` matrix `A`
and all weights `b`:

* (Lemma 4.1) if `A` is strictly lower triangular and the method has order at least 2, and if
  `N` is a space of rows (a submodule of `Fin s → ℝ`) such that `N A ⊂ N`, `N C ⊂ N` and
  `ρ · 1 = 0` for every `ρ` in `N`, then the row `b Θ` is not in `N`.
  The row `ρ A` is `Matrix.vecMul ρ A`; the row `ρ C`, with `C = diag(c)`, has the entries
  `ρ_i c_i` and is typed as the pointwise product `ρ * Spec12.nodes A` (as in `C2_4`);
  `ρ · 1` is `dotProduct ρ 1`, the sum of the entries of `ρ`.
* (identity (4.1), added as a second part because the proof of Theorem 4.3 uses it)
  `b Θ = Δ_1 - Δ_2`, with the adjoint rows `Delta A b 1` and `Delta A b 2`. This is an identity
  between rows; it needs no order condition and no triangularity, so it is stated for every
  square matrix `A` and every `b`.

For `s = 0` no method has order at least 2 (the condition of the tree with one vertex reads
`0 = 1`), so the first part claims nothing there; the second part reads `0 = 0`. The hypotheses
of the first part can be satisfied: take `N = ⊥` and any explicit method of order 2.
-/
def C4_1 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    -- Lemma 4.1
    (Spec12.Explicit A → Spec12.HasOrder A b 2 →
      ∀ N : Submodule ℝ (Fin s → ℝ),
        (∀ ρ : Fin s → ℝ, ρ ∈ N → Matrix.vecMul ρ A ∈ N) →
        (∀ ρ : Fin s → ℝ, ρ ∈ N → ρ * Spec12.nodes A ∈ N) →
        (∀ ρ : Fin s → ℝ, ρ ∈ N → dotProduct ρ (1 : Fin s → ℝ) = 0) →
        Matrix.vecMul b (Theta A) ∉ N) ∧
    -- identity (4.1)
    Matrix.vecMul b (Theta A) = Delta A b 1 - Delta A b 2

/--
T12-4.3, Theorem 4.3 of the write-up (`thm:E`, project name Theorem E): strict growth.
For every number of stages `s`, every strictly lower triangular `A`, all weights `b` and every
`p ≥ 3` such that the method has order at least `p`:

* `E_0 ⊊ E_1 ⊊ … ⊊ E_(p-2)`, typed as `E A j < E A (j + 1)` (strict inclusion of subspaces)
  for every `j` with `j + 3 ≤ p`, that is `0 ≤ j ≤ p - 3`;
* in particular `dim E_j ≥ j + 1` for `j ≤ p - 2`, typed as `j + 1 ≤ dim E_j` for every `j`
  with `j + 2 ≤ p`.

Both ranges are written without a subtraction of natural numbers. A method of order at least 3
has at least one stage, so nothing is claimed for `s = 0`.
-/
def C4_3 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ),
    Spec12.Explicit A → Spec12.HasOrder A b p → 3 ≤ p →
      (∀ j : ℕ, j + 3 ≤ p → E A j < E A (j + 1)) ∧
      (∀ j : ℕ, j + 2 ≤ p → j + 1 ≤ Module.finrank ℝ (E A j))

/--
T12-4.4, Theorem 4.4 of the write-up (`thm:F`, project name Theorem F): the count to eleven.
For every number of stages `s`, every strictly lower triangular `A` and all weights `b` such
that the method has order at least 9 and `c_2 ≠ 0` (`SecondNodeNe A`; the second stage exists):

* (i) `dim E_7 ≥ 11`;
* (ii) if `dim E_7 = 11`, then `dim E_4, dim E_5, dim E_6 = 8, 9, 10`,
  `dim D_2, dim D_3, dim D_4, dim D_5 = 1, 2, 3, 4`, and `c ⊙ R(c)` lies in `D_5`.
  The column `c ⊙ R(c)` is the pointwise product `Spec12.nodes A * evalNodes A R`, as in the
  hypothesis `HK`.

Departure from the text, in form only: the text lists `dim E_4, …, dim E_7 = 8, 9, 10, 11`;
the last of these, `dim E_7 = 11`, is the hypothesis of (ii) and is not repeated in its
conclusion.
-/
def C4_4 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    Spec12.Explicit A → Spec12.HasOrder A b 9 → SecondNodeNe A →
      -- (i)
      11 ≤ Module.finrank ℝ (E A 7) ∧
      -- (ii)
      (Module.finrank ℝ (E A 7) = 11 →
        Module.finrank ℝ (E A 4) = 8 ∧
        Module.finrank ℝ (E A 5) = 9 ∧
        Module.finrank ℝ (E A 6) = 10 ∧
        Module.finrank ℝ (D A 2) = 1 ∧
        Module.finrank ℝ (D A 3) = 2 ∧
        Module.finrank ℝ (D A 4) = 3 ∧
        Module.finrank ℝ (D A 5) = 4 ∧
        Spec12.nodes A * evalNodes A R ∈ D A 5)

end
-- END of the typed text

end Blueprint12
