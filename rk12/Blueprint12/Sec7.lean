/-
Blueprint12/Sec7.lean (track 12): Theorem M, and the claims of section 7
Typed by a model. A second model call compared it with the write-up. Whether a person has read it is in STATUS.md, not here.
-/
import Mathlib
import RK.Defs
import Spec12.Main
import Blueprint12.Defs

set_option autoImplicit false

namespace Blueprint12

-- BEGIN of the typed text
/-! ## The claims of Section 7, and Theorem M -/

/--
T12-1.3, Theorem 1.3 of the write-up (`thm:M`, project name Theorem M).
Let `(A, b, c)` be an explicit Runge–Kutta method with any number of stages, of order at least 9,
with `c_2 ≠ 0` and with rows 1 to 6 of `A` pairwise distinct. Then `dim E_7 ≥ 12`.

Typed as: for every number of stages `s`, every strictly lower triangular real `s` by `s` matrix
`A` and all weights `b` such that the method has order at least 9, `c_2 ≠ 0` (`SecondNodeNe A`:
the second stage exists and its node is not 0) and rows 1 to 6 are pairwise distinct
(`RowsDistinct A 6`, which contains `6 ≤ s`): `12 ≤ Module.finrank ℝ (E A 7)`.

The text takes for granted that the rows 1 to 6 exist; here this is part of `RowsDistinct A 6`,
so nothing is claimed for fewer than six stages. The hypotheses are those of `C4_4` (Theorem F)
together with the distinct rows, in the same order.
-/
def C1_3 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    Spec12.Explicit A → Spec12.HasOrder A b 9 → SecondNodeNe A → RowsDistinct A 6 →
      12 ≤ Module.finrank ℝ (E A 7)

/--
T12-7.1, Theorem 7.1 of the write-up (`thm:K`, project name Theorem K): no explicit tableau
satisfies (H_K).

Typed as: for every number of stages `s`, every real `s` by `s` matrix `A` and all weights `b`,
`HK A b` is false. "Explicit" is not a separate hypothesis: it is the field `expl` of `HK`,
as in Definition 4.5.
-/
def C7_1 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ), ¬ HK A b

/--
T12-7.2, Lemma 7.2 of the write-up (`lem:reduce`, inside project name W2.3): the two reductions,
deleting a last stage of weight 0 (a) and merging two equal rows (b).

Typed as: for every `s` and every `p`, and every explicit method `(A, b)` with `s + 1` stages and
of order at least `p`, if

* (a) the last weight is 0 (`b (Fin.last s) = 0`; stage `s + 1` of the text is the index `s`), or
* (b) two rows of `A` with different indices are equal (`∃ i j, i ≠ j ∧ A i = A j`; the text has
  `i < j`, which is the same up to the names of the two indices),

then there is an explicit method with `s` stages and of order at least `p`.

Departure from the text: this is weaker than the lemma. The text writes the new tableau down
(the truncated one in (a), the merged one in (b)); here only its existence is claimed. This is
all that the proofs of Theorems 1.1 and 1.2 use, and it is far easier to use. The two parts are
joined into one hypothesis "(a) or (b)", since they have the same conclusion.

The text asks for at least two stages. Here the larger method has `s + 1 ≥ 1` stages. The
extra case `s = 0` (one stage) is true: two different indices do not exist, so the weight is 0,
the order condition of the tree with one vertex fails, hence `p = 0`, and the method with no
stages has order at least 0 (see the first test below). The second test shows that the
hypotheses can be satisfied with `p ≥ 1`.
-/
def C7_2 : Prop :=
  ∀ (s p : ℕ) (A : Matrix (Fin (s + 1)) (Fin (s + 1)) ℝ) (b : Fin (s + 1) → ℝ),
    Spec12.Explicit A → Spec12.HasOrder A b p →
    (b (Fin.last s) = 0 ∨ ∃ i j : Fin (s + 1), i ≠ j ∧ A i = A j) →
    ∃ (A' : Matrix (Fin s) (Fin s) ℝ) (b' : Fin s → ℝ),
      Spec12.Explicit A' ∧ Spec12.HasOrder A' b' p

/-! ## Tests of `C7_2` for small `s` -/

-- Test 1: the case `s = 0` of `C7_2` (one stage) holds, by the definitions alone.
-- The only weight is 0, so the condition of the tree with one vertex fails; hence `p = 0`,
-- and the method with no stages has order at least 0.
example (p : ℕ) (A : Matrix (Fin (0 + 1)) (Fin (0 + 1)) ℝ) (b : Fin (0 + 1) → ℝ)
    (_hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b p)
    (h : b (Fin.last 0) = 0 ∨ ∃ i j : Fin (0 + 1), i ≠ j ∧ A i = A j) :
    ∃ (A' : Matrix (Fin 0) (Fin 0) ℝ) (b' : Fin 0 → ℝ),
      Spec12.Explicit A' ∧ Spec12.HasOrder A' b' p := by
  -- every tree has at least one vertex
  have hpos : ∀ w : RK.BTree, 1 ≤ RK.BTree.order w := by
    intro w
    induction w with
    | leaf =>
      first | exact Nat.le_refl 1 | simp [RK.BTree.order]
    | graft t1 t2 ih1 ih2 =>
      first
        | (show 1 ≤ RK.BTree.order t1 + RK.BTree.order t2; omega)
        | (simp only [RK.BTree.order]; omega)
  -- the only weight is 0
  have hb : ∀ i : Fin (0 + 1), b i = 0 := by
    intro i
    rcases h with h | ⟨k, l, hkl, _⟩
    · have hi : i = Fin.last 0 := by
        apply Fin.ext
        have h1 := i.isLt
        have h2 : ((Fin.last 0 : Fin (0 + 1)) : ℕ) = 0 := rfl
        omega
      rw [hi]
      exact h
    · exfalso
      apply hkl
      apply Fin.ext
      have h1 := k.isLt
      have h2 := l.isLt
      omega
  -- so the condition of the tree with one vertex fails, and `p = 0`
  have hp : p = 0 := by
    by_contra hne
    have h1le : RK.BTree.order RK.BTree.leaf = 1 := rfl
    have hle : RK.BTree.order RK.BTree.leaf ≤ p := by omega
    have h1 : ∑ i : Fin (0 + 1), b i * Spec12.Phi A RK.BTree.leaf i =
        1 / ((RK.BTree.gamma RK.BTree.leaf : ℕ) : ℝ) := hO RK.BTree.leaf hle
    have hsum : ∑ i : Fin (0 + 1), b i * Spec12.Phi A RK.BTree.leaf i = 0 :=
      Finset.sum_eq_zero (fun i _ => by simp [hb i])
    have hg : RK.BTree.gamma RK.BTree.leaf = 1 := by
      first | rfl | decide | simp [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]
    rw [hsum, hg] at h1
    norm_num at h1
  refine ⟨0, 0, ?_, ?_⟩
  · intro i
    exact Fin.elim0 i
  · intro t ht
    exfalso
    have h3 := hpos t
    omega

-- Test 2: the hypotheses of `C7_2` can be satisfied with `p ≥ 1`. Take `s = 1`, `p = 1` and the
-- method with two stages `A = 0`, `b = (1, 0)`: it is explicit, has order at least 1, and its
-- last weight is 0 (its two rows are also equal). So `C7_2` gives a method with one stage and of
-- order at least 1 (Euler's method is one). `Fin (1 + 1)` and `Fin 2` are the same type.
example (h : C7_2) :
    ∃ (A' : Matrix (Fin 1) (Fin 1) ℝ) (b' : Fin 1 → ℝ),
      Spec12.Explicit A' ∧ Spec12.HasOrder A' b' 1 := by
  have hpos : ∀ w : RK.BTree, 1 ≤ RK.BTree.order w := by
    intro w
    induction w with
    | leaf =>
      first | exact Nat.le_refl 1 | simp [RK.BTree.order]
    | graft t1 t2 ih1 ih2 =>
      first
        | (show 1 ≤ RK.BTree.order t1 + RK.BTree.order t2; omega)
        | (simp only [RK.BTree.order]; omega)
  have hE : Spec12.Explicit (0 : Matrix (Fin 2) (Fin 2) ℝ) := by
    intro i j _
    first | rfl | simp
  have hO : Spec12.HasOrder (0 : Matrix (Fin 2) (Fin 2) ℝ) (![1, 0] : Fin 2 → ℝ) 1 := by
    intro t ht
    cases t with
    | leaf =>
      first
        | (simp [Spec12.Phi, RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids,
            Fin.sum_univ_two]; done)
        | (norm_num [Spec12.Phi, RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids,
            Fin.sum_univ_two]; done)
    | graft t1 t2 =>
      exfalso
      have h1 := hpos t1
      have h2 := hpos t2
      have h12 : RK.BTree.order t1 + RK.BTree.order t2 ≤ 1 := ht
      omega
  have hb : (![1, 0] : Fin 2 → ℝ) (Fin.last 1) = 0 := by
    first | rfl | simp
  exact h 1 1 (0 : Matrix (Fin 2) (Fin 2) ℝ) (![1, 0] : Fin 2 → ℝ) hE hO (Or.inl hb)
-- END of the typed text

end Blueprint12
