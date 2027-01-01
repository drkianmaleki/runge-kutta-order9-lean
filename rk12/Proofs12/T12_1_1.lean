/-
Task T12-1.1 (track 12): an explicit method of order at least 9 has at least 12 stages
Claim: Spec12.LowerBound   using T12-7.2, T12-4.3, T12-1.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Spec12.Main
import Blueprint12.Sec7
import Blueprint12.Sec4

set_option autoImplicit false

namespace T12_1_1

-- BEGIN of the proposed text
theorem fin_le_of_val_le {n : ℕ} (i j : Fin n) (h : i.val ≤ j.val) : i ≤ j := by
  first
    | exact h
    | exact Fin.le_def.mpr h
    | simpa [Fin.le_def] using h

theorem finrank_le_card (s : ℕ) (W : Submodule ℝ (Fin s → ℝ)) :
    Module.finrank ℝ W ≤ s := by
  have h : Module.finrank ℝ W ≤ Module.finrank ℝ (Fin s → ℝ) := by
    first
      | exact Submodule.finrank_le W
      | exact Submodule.finrank_le _
      | exact LinearMap.finrank_le_finrank_of_injective (f := W.subtype) W.injective_subtype
  have h2 : Module.finrank ℝ (Fin s → ℝ) = s := by
    first
      | exact Module.finrank_fin_fun ℝ
      | simp
  first
    | omega
    | exact le_of_le_of_eq h h2

theorem second_row_sum {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (h0 : 0 < s) (h1 : 1 < s) :
    Spec12.nodes A ⟨1, h1⟩ = A ⟨1, h1⟩ ⟨0, h0⟩ := by
  show ∑ j : Fin s, A ⟨1, h1⟩ j = A ⟨1, h1⟩ ⟨0, h0⟩
  refine Finset.sum_eq_single (⟨0, h0⟩ : Fin s) ?_ ?_
  · intro j _ hj
    have hj1 : 1 ≤ j.val := by
      have hne : j.val ≠ 0 := fun h => hj (Fin.ext h)
      omega
    exact hE ⟨1, h1⟩ j (fin_le_of_val_le (n := s) ⟨1, h1⟩ j hj1)
  · intro h
    exact absurd (Finset.mem_univ _) h

theorem distinct_case (h43 : Blueprint12.C4_3) (h13 : Blueprint12.C1_3)
    (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b 9)
    (hd : ∀ i j : Fin s, i ≠ j → A i ≠ A j) : 12 ≤ s := by
  have h8 : 7 + 1 ≤ Module.finrank ℝ (Blueprint12.E A 7) :=
    (h43 s A b 9 hE hO (by norm_num)).2 7 (by norm_num)
  have hfin : Module.finrank ℝ (Blueprint12.E A 7) ≤ s := finrank_le_card s _
  have h0 : 0 < s := by omega
  have h1 : 1 < s := by omega
  have h6 : 6 ≤ s := by omega
  have hrows : Blueprint12.RowsDistinct A 6 := by
    show 6 ≤ s ∧ ∀ i j : Fin s, (i : ℕ) < 6 → (j : ℕ) < 6 → i ≠ j → A i ≠ A j
    exact ⟨h6, fun i j _ _ hij => hd i j hij⟩
  have hc2 : Blueprint12.SecondNodeNe A := by
    show ∃ i : Fin s, (i : ℕ) = 1 ∧ Spec12.nodes A i ≠ 0
    refine ⟨⟨1, h1⟩, rfl, ?_⟩
    intro hn
    have hsum : Spec12.nodes A ⟨1, h1⟩ = A ⟨1, h1⟩ ⟨0, h0⟩ := second_row_sum A hE h0 h1
    have hrow0 : ∀ j : Fin s, A ⟨0, h0⟩ j = 0 := by
      intro j
      have hz : (⟨0, h0⟩ : Fin s).val ≤ j.val := Nat.zero_le _
      exact hE ⟨0, h0⟩ j (fin_le_of_val_le (n := s) ⟨0, h0⟩ j hz)
    have hrow1 : ∀ j : Fin s, A ⟨1, h1⟩ j = 0 := by
      intro j
      by_cases hj : j = ⟨0, h0⟩
      · rw [hj]
        exact hsum.symm.trans hn
      · have hj1 : 1 ≤ j.val := by
          have hne : j.val ≠ 0 := fun h => hj (Fin.ext h)
          omega
        exact hE ⟨1, h1⟩ j (fin_le_of_val_le (n := s) ⟨1, h1⟩ j hj1)
    have hne : (⟨0, h0⟩ : Fin s) ≠ ⟨1, h1⟩ := by
      intro h
      have h' : (0 : ℕ) = 1 := congrArg Fin.val h
      first
        | omega
        | exact absurd h' (by decide)
    have heq : A ⟨0, h0⟩ = A ⟨1, h1⟩ := by
      funext j
      rw [hrow0 j, hrow1 j]
    exact hd ⟨0, h0⟩ ⟨1, h1⟩ hne heq
  have h12 : 12 ≤ Module.finrank ℝ (Blueprint12.E A 7) := h13 s A b hE hO hc2 hrows
  omega

theorem lower (h72 : Blueprint12.C7_2) (h43 : Blueprint12.C4_3) (h13 : Blueprint12.C1_3) :
    ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
      Spec12.Explicit A → Spec12.HasOrder A b 9 → 12 ≤ s := by
  intro s
  induction s with
  | zero =>
    intro A b hE hO
    exact distinct_case h43 h13 0 A b hE hO (fun i => Fin.elim0 i)
  | succ n ih =>
    intro A b hE hO
    by_cases hex : ∃ i j : Fin (n + 1), i ≠ j ∧ A i = A j
    · obtain ⟨A', b', hE', hO'⟩ := h72 n 9 A b hE hO (Or.inr hex)
      have hn : 12 ≤ n := ih A' b' hE' hO'
      omega
    · apply distinct_case h43 h13 (n + 1) A b hE hO
      intro i j hij heq
      exact hex ⟨i, j, hij, heq⟩

theorem main : Blueprint12.C7_2 → Blueprint12.C4_3 → Blueprint12.C1_3 → Spec12.LowerBound := by
  intro h72 h43 h13
  unfold Spec12.LowerBound
  exact lower h72 h43 h13
-- END of the proposed text

end T12_1_1
