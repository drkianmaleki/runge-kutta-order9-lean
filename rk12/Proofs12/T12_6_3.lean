/-
Task T12-6.3 (track 12): the node lemma
Claim: Blueprint12.C6_3   using T12-2.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_6_3

-- BEGIN of the proposed text
theorem fin_lt_val {s : ℕ} {i j : Fin s} (h : j < i) : (j : ℕ) < (i : ℕ) := by
  first
    | exact h
    | exact Fin.lt_def.mp h
    | omega

theorem sum_comb {s : ℕ} (f g h : Fin s → ℝ) (a b : ℝ) :
    (∑ j : Fin s, (f j - a * g j + b * h j)) =
      (∑ j : Fin s, f j) - a * (∑ j : Fin s, g j) + b * (∑ j : Fin s, h j) := by
  first
    | rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum]
    | simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]
    | simp [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]

theorem alg {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (c : Fin s → ℝ) (γ : ℝ) (i : Fin s)
    (hzero : ∀ j : Fin s, A i j * (c j ^ 3 - 3 * γ * c j ^ 2 + 2 * γ ^ 2 * c j) = 0)
    (h2 : (∑ j : Fin s, A i j * c j) = 1 / 2 * c i ^ 2)
    (h3 : (∑ j : Fin s, A i j * c j ^ 2) = 1 / 3 * c i ^ 3)
    (h4 : (∑ j : Fin s, A i j * c j ^ 3) = 1 / 4 * c i ^ 4) :
    c i = 0 ∨ c i = 2 * γ := by
  have hz : (∑ j : Fin s,
      (A i j * c j ^ 3 - 3 * γ * (A i j * c j ^ 2) + 2 * γ ^ 2 * (A i j * c j))) = 0 := by
    apply Finset.sum_eq_zero
    intro j _
    linear_combination hzero j
  have hcomb := sum_comb (fun j : Fin s => A i j * c j ^ 3)
    (fun j : Fin s => A i j * c j ^ 2) (fun j : Fin s => A i j * c j) (3 * γ) (2 * γ ^ 2)
  have hs : (∑ j : Fin s, A i j * c j ^ 3) - 3 * γ * (∑ j : Fin s, A i j * c j ^ 2)
      + 2 * γ ^ 2 * (∑ j : Fin s, A i j * c j) = 0 := by
    first
      | exact hcomb.symm.trans hz
      | (rw [sum_comb] at hz; exact hz)
      | (simp only [] at hcomb; linarith)
  have hfin : (c i * c i) * ((c i - 2 * γ) * (c i - 2 * γ)) = 0 := by
    linear_combination 4 * hs - 4 * h4 + 12 * γ * h3 - 8 * γ ^ 2 * h2
  rcases mul_eq_zero.mp hfin with h | h
  · left
    exact mul_self_eq_zero.mp h
  · right
    have h' : c i - 2 * γ = 0 := mul_self_eq_zero.mp h
    linarith

theorem d_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) (i : Fin s) :
    Blueprint12.d A k i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ (k - 1)) -
        1 / (k : ℝ) * Spec12.nodes A i ^ k := by
  first
    | rfl
    | simp [Blueprint12.d, Matrix.mulVec, dotProduct]

theorem d2 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 2 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j) - 1 / 2 * Spec12.nodes A i ^ 2 := by
  first
    | (rw [d_apply]; norm_num; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem d3 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 3 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) - 1 / 3 * Spec12.nodes A i ^ 3 := by
  first
    | (rw [d_apply]; norm_num; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem d4 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 4 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) - 1 / 4 * Spec12.nodes A i ^ 4 := by
  first
    | (rw [d_apply]; norm_num; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem stage {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hexp : Spec12.Explicit A) (γ : ℝ)
    (i : Fin s)
    (hprev : ∀ j : Fin s, j < i →
      (Spec12.nodes A j = 0 ∨ Spec12.nodes A j = γ ∨ Spec12.nodes A j = 2 * γ))
    (h2 : Blueprint12.d A 2 i = 0) (h3 : Blueprint12.d A 3 i = 0)
    (h4 : Blueprint12.d A 4 i = 0) :
    Spec12.nodes A i = 0 ∨ Spec12.nodes A i = 2 * γ := by
  refine alg A (Spec12.nodes A) γ i ?_ ?_ ?_ ?_
  · intro j
    by_cases hji : i ≤ j
    · have hA : A i j = 0 := hexp i j hji
      rw [hA, zero_mul]
    · have hlt : j < i := not_le.mp hji
      rcases hprev j hlt with h | h | h
      · rw [h]; ring
      · rw [h]; ring
      · rw [h]; ring
  · linarith [d2 A i, h2]
  · linarith [d3 A i, h3]
  · linarith [d4 A i, h4]

theorem main : Blueprint12.C2_3 → Blueprint12.C6_3 := by
  intro h23
  intro s A hexp γ hγ H
  obtain ⟨_, _, _, _, _, hDmono, _, hd, _⟩ := h23 s A
  have hd2 : Blueprint12.d A 2 ∈ Blueprint12.D A 4 :=
    hDmono 2 4 (by norm_num) (hd 2 (le_refl 2))
  have hd3 : Blueprint12.d A 3 ∈ Blueprint12.D A 4 :=
    hDmono 3 4 (by norm_num) (hd 3 (by norm_num))
  have hd4 : Blueprint12.d A 4 ∈ Blueprint12.D A 4 := hd 4 (by norm_num)
  have key : ∀ n : ℕ, ∀ i : Fin s, (i : ℕ) < n →
      (Spec12.nodes A i = 0 ∨ Spec12.nodes A i = γ ∨ Spec12.nodes A i = 2 * γ) := by
    intro n
    induction n with
    | zero =>
      intro i hi
      exact absurd hi (Nat.not_lt_zero _)
    | succ n ih =>
      intro i hi
      by_cases h1 : Spec12.nodes A i = γ
      · exact Or.inr (Or.inl h1)
      · by_cases h2 : Spec12.nodes A i = 2 * γ
        · exact Or.inr (Or.inr h2)
        · have hprev : ∀ j : Fin s, j < i →
              (Spec12.nodes A j = 0 ∨ Spec12.nodes A j = γ ∨
                Spec12.nodes A j = 2 * γ) := by
            intro j hj
            have hj' : (j : ℕ) < (i : ℕ) := fin_lt_val hj
            exact ih j (by omega)
          rcases stage A hexp γ i hprev (H _ hd2 i h1 h2) (H _ hd3 i h1 h2)
            (H _ hd4 i h1 h2) with h | h
          · exact Or.inl h
          · exact Or.inr (Or.inr h)
  intro i
  exact key ((i : ℕ) + 1) i (by omega)
-- END of the proposed text

end T12_6_3
