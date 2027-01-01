/-
Blueprint12/Sec3.lean (track 12): the claims of section 3: the quartic, quadrature, the count, stagnation, determination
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
T12-3.1, Lemma 3.1 of the write-up (`lem:R`, project names P7, Fact N, (N″)): the quartic
`R(t) = t^4 - (20/9) t^3 + (5/3) t^2 - (10/21) t + 5/126` (`Blueprint12.R`).

* (a) `∫_0^1 t^j R(t) dt = 0` for `j = 1, 2, 3, 4`; the integral is `integ (X ^ j * R) 1`.
* (b) If `h` has degree at most 4 and `∫_0^1 t h(t) f(t) dt = 0` for every `f` of degree at
  most 3, then `h` is a multiple of `R`: `h = C r * R` for some real `r`.
* (c) `R` has four simple real roots, one in each of the intervals `(0.13, 0.15)`,
  `(0.41, 0.42)`, `(0.72, 0.73)`, `(0.94, 0.95)`, and no others. Typed as: there are reals
  `x1, x2, x3, x4` in these intervals (so `x1 < x2 < x3 < x4`), each with `R(x_i) = 0`; every
  real root of `R` is one of them; and `R = (X - x1)(X - x2)(X - x3)(X - x4)`. The
  factorisation says that the roots are simple (they are distinct, and `R` is monic of
  degree 4). The decimal numbers are written as fractions with denominator 100.
* (d) No two roots of `R` are in the ratio `3 : 4`. Typed without division: for all real roots
  `x, y` of `R`, `4 x ≠ 3 y`. This covers both orders of the pair, and also `x = y` (then
  `4 x = 3 x` would give `x = 0`, which is not a root).

"`x` is a root of `R`" is `Polynomial.eval x R = 0` everywhere.
-/
def C3_1 : Prop :=
  -- (a)
  (∀ j : ℕ, 1 ≤ j → j ≤ 4 → integ ((Polynomial.X : Polynomial ℝ) ^ j * R) 1 = 0) ∧
  -- (b)
  (∀ h : Polynomial ℝ, h ∈ P 4 →
    (∀ f : Polynomial ℝ, f ∈ P 3 → integ ((Polynomial.X : Polynomial ℝ) * h * f) 1 = 0) →
    ∃ r : ℝ, h = Polynomial.C r * R) ∧
  -- (c)
  (∃ x1 x2 x3 x4 : ℝ,
    ((13 / 100 : ℝ) < x1 ∧ x1 < (15 / 100 : ℝ)) ∧
    ((41 / 100 : ℝ) < x2 ∧ x2 < (42 / 100 : ℝ)) ∧
    ((72 / 100 : ℝ) < x3 ∧ x3 < (73 / 100 : ℝ)) ∧
    ((94 / 100 : ℝ) < x4 ∧ x4 < (95 / 100 : ℝ)) ∧
    Polynomial.eval x1 R = 0 ∧
    Polynomial.eval x2 R = 0 ∧
    Polynomial.eval x3 R = 0 ∧
    Polynomial.eval x4 R = 0 ∧
    (∀ x : ℝ, Polynomial.eval x R = 0 → x = x1 ∨ x = x2 ∨ x = x3 ∨ x = x4) ∧
    R = ((Polynomial.X : Polynomial ℝ) - Polynomial.C x1) *
        ((Polynomial.X : Polynomial ℝ) - Polynomial.C x2) *
        ((Polynomial.X : Polynomial ℝ) - Polynomial.C x3) *
        ((Polynomial.X : Polynomial ℝ) - Polynomial.C x4)) ∧
  -- (d)
  (∀ x y : ℝ, Polynomial.eval x R = 0 → Polynomial.eval y R = 0 → 4 * x ≠ 3 * y)

/--
T12-3.2, Lemma 3.2 of the write-up (`lem:quad`, project names W2.4(b), (c)): consequences of
quadrature. For every number of stages `s`, every strictly lower triangular `A` and all weights
`b` such that the method has order at least 9:

* (a) the weighted stages (those with `b i ≠ 0`) have at least five distinct node values: the
  set of the nodes `c_i` with `b i ≠ 0` has at least five elements;
* (b) if `f` has degree at most `j`, `j ≤ 4`, and `f(c)` lies in `D A j`, then `f = 0`;
* (c) if `f` has degree at most 5 and `f(c)` lies in `D A 5`, then `f = r · t R(t)` for some
  real `r`, typed as `f = C r * (X * R)`.

Added (not a part of the lemma, a direct consequence of (a); the later claims cite (a) in this
form): there are at least five node values, `NodeValues A 5`.

The column `f(c)` is `evalNodes A f`, and "degree at most `j`" is `f ∈ P j`.
The hypothesis that `A` is strictly lower triangular is the standing one of the write-up; the
proof needs it only in (c), for `f(0) = 0`. A method of order at least 9 has at least one stage,
so nothing is claimed for `s = 0`.
-/
def C3_2 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    Spec12.Explicit A → Spec12.HasOrder A b 9 →
      -- (a)
      5 ≤ (Spec12.nodes A '' {i : Fin s | b i ≠ 0}).ncard ∧
      -- (b)
      (∀ (j : ℕ) (f : Polynomial ℝ), j ≤ 4 → f ∈ P j → evalNodes A f ∈ D A j → f = 0) ∧
      -- (c)
      (∀ f : Polynomial ℝ, f ∈ P 5 → evalNodes A f ∈ D A 5 →
        ∃ r : ℝ, f = Polynomial.C r * ((Polynomial.X : Polynomial ℝ) * R)) ∧
      -- added
      NodeValues A 5

/--
T12-3.3, Lemma 3.3 of the write-up (`lem:count`, project name Theorem 8E(a)): the count.
For every number of stages `s` and every strictly lower triangular `A`:

* for every `j`, `dim E_j = dim D_j + (j + 1) - π_j`, where `π_j` is the dimension of the space
  `Q A j` of the polynomials `f` of degree at most `j` with `f(c)` in `D A j`. Typed as the sum
  `dim E_j + π_j = dim D_j + (j + 1)`, without a subtraction of natural numbers;
* for all weights `b` such that the method has order at least 9: `π_j = 0` for `j ≤ 4`,
  `Q A 5` lies in the line `ℝ · t R(t)` (the span of `X * R`), and `π_5 ≤ 1`.

`Q A j` is a space of polynomials inside `P j`, so it has finite dimension and
`Module.finrank` is its dimension. For `s = 0` the first part reads `0 + (j + 1) = 0 + (j + 1)`.
-/
def C3_3 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A →
      (∀ j : ℕ,
        Module.finrank ℝ (E A j) + Module.finrank ℝ (Q A j) =
          Module.finrank ℝ (D A j) + (j + 1)) ∧
      (∀ b : Fin s → ℝ, Spec12.HasOrder A b 9 →
        (∀ j : ℕ, j ≤ 4 → Module.finrank ℝ (Q A j) = 0) ∧
        Q A 5 ≤ Submodule.span ℝ ({Polynomial.X * R} : Set (Polynomial ℝ)) ∧
        Module.finrank ℝ (Q A 5) ≤ 1)

/--
T12-3.4, Lemma 3.4 of the write-up (`lem:stag`): stagnation of the defect spaces. No weights
are involved. For every number of stages `s`, every strictly lower triangular `A` and every
`j ≥ 2`: if `D_j = D_(j+1)`, then the column of nodes `c` lies in `D_j`.
-/
def C3_4 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A →
      ∀ j : ℕ, 2 ≤ j → D A j = D A (j + 1) → Spec12.nodes A ∈ D A j

/--
T12-3.5, Corollary 3.5 of the write-up (`cor:stag`, project names W2.6, W2.6′): the defect
spaces grow strictly. For every number of stages `s` and every strictly lower triangular `A`:

* (a) if `j ≥ 2` and `D_j = D_(j+1)`, then the nodes take at most `dim D_j` distinct nonzero
  values: the set of the nonzero numbers that occur as a node has at most `dim D_j` elements;
* (b) for weights `b` such that the method has order at least `p`: `D_j ≠ D_(j+1)` for
  `2 ≤ j ≤ p - 1`. Typed as `2 ≤ j` and `j + 1 ≤ p`, without a subtraction of natural numbers;
  the condition `p ≥ 2` of the text follows from these two;
* (c) for weights `b` such that the method has order at least 9, and `c_2 ≠ 0`
  (`SecondNodeNe A`): `dim D_j ≥ j - 1` for `2 ≤ j ≤ 9`, typed as `j ≤ dim D_j + 1`; and if
  moreover `dim D_4 = 3`, then `dim D_2 = 1`, `dim D_3 = 2` and `dim D_5 ≥ 4`.
-/
def C3_5 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A →
      -- (a)
      (∀ j : ℕ, 2 ≤ j → D A j = D A (j + 1) →
        (Set.range (Spec12.nodes A) \ ({0} : Set ℝ)).ncard ≤ Module.finrank ℝ (D A j)) ∧
      -- (b)
      (∀ (b : Fin s → ℝ) (p j : ℕ), Spec12.HasOrder A b p → 2 ≤ j → j + 1 ≤ p →
        D A j ≠ D A (j + 1)) ∧
      -- (c)
      (∀ b : Fin s → ℝ, Spec12.HasOrder A b 9 → SecondNodeNe A →
        (∀ j : ℕ, 2 ≤ j → j ≤ 9 → j ≤ Module.finrank ℝ (D A j) + 1) ∧
        (Module.finrank ℝ (D A 4) = 3 →
          Module.finrank ℝ (D A 2) = 1 ∧
          Module.finrank ℝ (D A 3) = 2 ∧
          4 ≤ Module.finrank ℝ (D A 5)))

/--
T12-3.7, Lemma 3.7 of the write-up (`lem:141`, project name Lemma 14.1): `D_3` and `D_4` are
onto at the first stages. No weights are involved. For every number of stages `s` and every
strictly lower triangular `A` with `c_2 ≠ 0` (`SecondNodeNe A`):

* if rows 1 to 3 of `A` are pairwise distinct, then the restriction of `D_3` to the stages
  `{2, 3}` is onto `ℝ^2`: for all reals `y2, y3` there is `v` in `D A 3` with the value `y2` at
  stage 2 and `y3` at stage 3;
* if rows 1 to 4 of `A` are pairwise distinct, then the restriction of `D_4` to the stages
  `{2, 3, 4}` is onto `ℝ^3`: for all reals `y2, y3, y4` there is `v` in `D A 4` with these
  values at the stages 2, 3, 4.

Stage `k` of the text is the index `i` with `(i : ℕ) = k - 1`; "`v` has the value `y` at stage
`k`" is typed as `∀ i, (i : ℕ) = k - 1 → v i = y`, as in `C2_3`. The hypothesis
`RowsDistinct A n` contains `n ≤ s`, so the stages that are named exist.

Departure from the text: the text assumes rows 1 to 4 pairwise distinct for both halves. Here
the first half asks only for rows 1 to 3 (so it also speaks about methods with exactly three
stages); the proof of "Level 3" uses nothing else. `RowsDistinct A 4` implies
`RowsDistinct A 3`, so the hypotheses of the text give both halves.
-/
def C3_7 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A → SecondNodeNe A →
      (RowsDistinct A 3 →
        ∀ y2 y3 : ℝ, ∃ v : Fin s → ℝ, v ∈ D A 3 ∧
          ∀ i : Fin s, ((i : ℕ) = 1 → v i = y2) ∧ ((i : ℕ) = 2 → v i = y3)) ∧
      (RowsDistinct A 4 →
        ∀ y2 y3 y4 : ℝ, ∃ v : Fin s → ℝ, v ∈ D A 4 ∧
          ∀ i : Fin s, ((i : ℕ) = 1 → v i = y2) ∧ ((i : ℕ) = 2 → v i = y3) ∧
            ((i : ℕ) = 3 → v i = y4))

/--
T12-3.8, Corollary 3.8 of the write-up (`cor:det`, project name Theorem 14A): determination by
the first rows. No weights are involved. For every number of stages `s` and every strictly
lower triangular `A` with `c_2 ≠ 0` (`SecondNodeNe A`):

* if rows 1 to 4 of `A` are pairwise distinct and `dim D_4 = 3`, then a vector of `D A 4` that
  vanishes at the stages 2, 3, 4 (the indices 1, 2, 3) is zero;
* if rows 1 to 3 of `A` are pairwise distinct and `dim D_3 = 2`, then a vector of `D A 3` that
  vanishes at the stages 2, 3 (the indices 1, 2) is zero.

This is the injectivity of the two restrictions; with `C3_7` (onto) they are bijective. The
sentence of the text about linear relations ("a linear relation between elements of `D_4` that
holds at the stages 2, 3, 4 holds at every stage") is this statement applied to the linear
combination, which lies in `D A 4` because `D A 4` is a subspace.

Departure from the text: the text assumes rows 1 to 4 pairwise distinct, `dim D_3 = 2` and
`dim D_4 = 3` for both halves. Here each half has only the hypotheses that it needs, as in
`C3_7`; the hypotheses of the text give both.
-/
def C3_8 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A → SecondNodeNe A →
      (RowsDistinct A 4 → Module.finrank ℝ (D A 4) = 3 →
        ∀ v : Fin s → ℝ, v ∈ D A 4 →
          (∀ i : Fin s, ((i : ℕ) = 1 → v i = 0) ∧ ((i : ℕ) = 2 → v i = 0) ∧
            ((i : ℕ) = 3 → v i = 0)) →
          v = 0) ∧
      (RowsDistinct A 3 → Module.finrank ℝ (D A 3) = 2 →
        ∀ v : Fin s → ℝ, v ∈ D A 3 →
          (∀ i : Fin s, ((i : ℕ) = 1 → v i = 0) ∧ ((i : ℕ) = 2 → v i = 0)) →
          v = 0)

-- Test: "rows 1 to 4 pairwise distinct" (the hypothesis of the text in Lemma 3.7 and
-- Corollary 3.8) gives "rows 1 to 3 pairwise distinct" (the hypothesis of the `D_3` halves).
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (h : RowsDistinct A 4) : RowsDistinct A 3 := by
  unfold RowsDistinct at h ⊢
  obtain ⟨h1, h2⟩ := h
  exact ⟨by omega, fun i j hi hj hij => h2 i j (by omega) (by omega) hij⟩

end
-- END of the typed text

end Blueprint12
