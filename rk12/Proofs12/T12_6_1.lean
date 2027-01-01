/-
Task T12-6.1 (track 12): tau on one node value: dim D_5 is at least 5
Claim: Blueprint12.C6_1   using T12-6.4, T12-6.5, T12-6.6, T12-6.7, T12-6.11
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6

set_option autoImplicit false

namespace T12_6_1

-- BEGIN of the proposed text
theorem ncard_four_le (w x y z : ℝ) : ({w, x, y, z} : Set ℝ).ncard ≤ 4 := by
  first
    | (have h1 := Set.ncard_insert_le w ({x, y, z} : Set ℝ)
       have h2 := Set.ncard_insert_le x ({y, z} : Set ℝ)
       have h3 := Set.ncard_insert_le y ({z} : Set ℝ)
       have h4 : ({z} : Set ℝ).ncard = 1 := Set.ncard_singleton z
       omega)
    | (have h : ({w, x, y, z} : Set ℝ) = ↑({w, x, y, z} : Finset ℝ) := by simp
       rw [h]
       first
         | rw [Set.ncard_coe_finset]
         | rw [Set.ncard_coe_Finset]
       exact Finset.card_le_four)

theorem exists_stage {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (u a : ℝ)
    (h5 : 5 ≤ (Set.range (Spec12.nodes A)).ncard)
    (hT : ∀ i : Fin s, i ∈ Blueprint12.T A → Spec12.nodes A i = a) :
    ∃ i : Fin s, Blueprint12.tau A i = 0 ∧ Spec12.nodes A i ≠ 0 ∧ Spec12.nodes A i ≠ u ∧
      Spec12.nodes A i ≠ 2 * u := by
  by_contra hcon
  have hsub : Set.range (Spec12.nodes A) ⊆ ({0, u, 2 * u, a} : Set ℝ) := by
    rintro x ⟨i, rfl⟩
    by_contra hx
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff, not_or] at hx
    obtain ⟨h0, hu, h2u, hna⟩ := hx
    apply hcon
    refine ⟨i, ?_, h0, hu, h2u⟩
    by_contra ht
    exact hna (hT i (show i ∈ Blueprint12.T A from ht))
  have hle : (Set.range (Spec12.nodes A)).ncard ≤ ({0, u, 2 * u, a} : Set ℝ).ncard :=
    Set.ncard_le_ncard hsub (Set.toFinite _)
  have h4 : ({0, u, 2 * u, a} : Set ℝ).ncard ≤ 4 := ncard_four_le 0 u (2 * u) a
  exact absurd (le_trans h5 (le_trans hle h4)) (by norm_num)

theorem main : Blueprint12.C6_4 → Blueprint12.C6_5 → Blueprint12.C6_6 → Blueprint12.C6_7 → Blueprint12.C6_11 → Blueprint12.C6_1 := by
  intro h4 h5 h6 h7 h11
  unfold Blueprint12.C6_1
  intro s A hK
  obtain ⟨hs, _⟩ := hK.rows
  obtain ⟨i2, hi2⟩ : ∃ i : Fin s, (i : ℕ) = 1 := ⟨⟨1, by omega⟩, rfl⟩
  obtain ⟨i3, hi3⟩ : ∃ i : Fin s, (i : ℕ) = 2 := ⟨⟨2, by omega⟩, rfl⟩
  obtain ⟨i4, hi4⟩ : ∃ i : Fin s, (i : ℕ) = 3 := ⟨⟨3, by omega⟩, rfl⟩
  have hL : Blueprint12.Letters A i2 i3 i4 (Spec12.nodes A i2) (Spec12.nodes A i3)
      (Spec12.nodes A i4) (A i3 i2) (A i4 i2) (A i4 i3) :=
    ⟨hi2, hi3, hi4, rfl, rfl, rfl, rfl, rfl, rfl⟩
  have h4' := h4 s A hK i2 i3 i4 (Spec12.nodes A i2) (Spec12.nodes A i3)
      (Spec12.nodes A i4) (A i3 i2) (A i4 i2) (A i4 i3) hL
  obtain ⟨_, _, _, _, ⟨_, _, hT⟩, _, hshape, _⟩ := h4'
  have hα3 : Blueprint12.ShapeAlpha3 A := by
    rcases hshape with h | h | h | h
    · exact absurd h (h5 s A hK)
    · exact absurd h (h6 s A hK)
    · exact absurd h (h7 s A hK)
    · exact h
  have hfive : 5 ≤ (Set.range (Spec12.nodes A)).ncard := hK.five
  have hex := exists_stage A (Spec12.nodes A i3) (Spec12.nodes A i2) hfive hT
  exact h11 s A hK hα3 i2 i3 i4 (Spec12.nodes A i2) (Spec12.nodes A i3)
      (Spec12.nodes A i4) (A i3 i2) (A i4 i2) (A i4 i3) hL hex
-- END of the proposed text

end T12_6_1
