/-
Task T12-4.3 (track 12): strict growth of E_0, ..., E_(p-2)
Claim: Blueprint12.C4_3   using T12-2.3, T12-2.4, T12-2.5, T12-4.1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec4
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_4_3

-- BEGIN of the proposed text
theorem mem_N_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (ρ : Fin s → ℝ) :
    ρ ∈ Blueprint12.N A j ↔ ∀ v ∈ Blueprint12.E A j, dotProduct ρ v = 0 := by
  first
    | exact Iff.rfl
    | exact ⟨fun h => h, fun h => h⟩
    | (unfold Blueprint12.N; exact Iff.rfl)
    | (constructor <;> intro h <;> exact h)

theorem finrank_lt_of_lt {s : ℕ} {S T : Submodule ℝ (Fin s → ℝ)} (h : S < T) :
    Module.finrank ℝ S < Module.finrank ℝ T := by
  first
    | exact Submodule.finrank_lt_finrank_of_lt h
    | exact Submodule.finrank_strictMono h
    | (by_contra hle; exact (ne_of_lt h) (Submodule.eq_of_le_of_finrank_le (le_of_lt h) (not_lt.mp hle)))

theorem one_eq_zero_of_mem_bot {s : ℕ}
    (h : (1 : Fin s → ℝ) ∈ (⊥ : Submodule ℝ (Fin s → ℝ))) : (1 : Fin s → ℝ) = 0 := by
  first
    | exact (Submodule.mem_bot ℝ).mp h
    | exact Submodule.mem_bot.mp h
    | simpa using h

theorem strict_step
    (h23 : Blueprint12.C2_3) (h24 : Blueprint12.C2_4) (h25 : Blueprint12.C2_5)
    (h41 : Blueprint12.C4_1)
    {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ)
    (hexp : Spec12.Explicit A) (hord : Spec12.HasOrder A b p) (j : ℕ) (hj : j + 3 ≤ p) :
    Blueprint12.E A j < Blueprint12.E A (j + 1) := by
  obtain ⟨_, _, _, _, hmono, _, hpow, _, _⟩ := h23 s A
  have hle : Blueprint12.E A j ≤ Blueprint12.E A (j + 1) := hmono j (j + 1) (by omega)
  rcases lt_or_eq_of_le hle with h | hE
  · exact h
  · exfalso
    have hN : ∀ ρ : Fin s → ℝ, ρ ∈ Blueprint12.N A j → ρ ∈ Blueprint12.N A (j + 1) := by
      intro ρ hρ
      exact (mem_N_iff A (j + 1) ρ).mpr
        (fun v hv => (mem_N_iff A j ρ).mp hρ v (by rw [hE]; exact hv))
    obtain ⟨hlem, hid⟩ := h41 s A b
    have hord2 : Spec12.HasOrder A b 2 := fun t ht => hord t (le_trans ht (by omega))
    have hone : (1 : Fin s → ℝ) ∈ Blueprint12.E A j := by
      have h := hpow j 0 (Nat.zero_le j)
      rwa [pow_zero] at h
    have hnot := hlem hexp hord2 (Blueprint12.N A j)
      (fun ρ hρ => ((h24 s A j).2.2 ρ (hN ρ hρ)).1)
      (fun ρ hρ => ((h24 s A j).2.2 ρ (hN ρ hρ)).2)
      (fun ρ hρ => (mem_N_iff A j ρ).mp hρ 1 hone)
    have hD1 : Blueprint12.Delta A b 1 ∈ Blueprint12.N A j :=
      h25 s A b p 1 j hord (le_refl 1) (by omega)
    have hD2 : Blueprint12.Delta A b 2 ∈ Blueprint12.N A j :=
      h25 s A b p 2 j hord (by omega) (by omega)
    refine hnot ?_
    rw [hid]
    first
      | exact Submodule.sub_mem _ hD1 hD2
      | exact sub_mem hD1 hD2

theorem base_rank (h23 : Blueprint12.C2_3) {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (b : Fin s → ℝ) (p : ℕ)
    (hord : Spec12.HasOrder A b p) (hp : 1 ≤ p) :
    1 ≤ Module.finrank ℝ (Blueprint12.E A 0) := by
  obtain ⟨_, _, _, _, _, _, hpow, _, _⟩ := h23 s A
  have hone : (1 : Fin s → ℝ) ∈ Blueprint12.E A 0 := by
    have h := hpow 0 0 (Nat.le_refl 0)
    rwa [pow_zero] at h
  have hne : Blueprint12.E A 0 ≠ ⊥ := by
    intro hbot
    rw [hbot] at hone
    have h0 : (1 : Fin s → ℝ) = 0 := one_eq_zero_of_mem_bot hone
    have hfalse : ∀ i : Fin s, False := by
      intro i
      have hi := congrFun h0 i
      simp at hi
    have hleafle : RK.BTree.order RK.BTree.leaf ≤ p := by
      have h1 : RK.BTree.order RK.BTree.leaf = 1 := by
        first | rfl | simp [RK.BTree.order]
      omega
    have hleaf : ∑ i : Fin s, b i * Spec12.Phi A RK.BTree.leaf i
        = 1 / ((RK.BTree.gamma RK.BTree.leaf : ℕ) : ℝ) :=
      hord RK.BTree.leaf hleafle
    have hsum0 : ∑ i : Fin s, b i * Spec12.Phi A RK.BTree.leaf i = 0 :=
      Finset.sum_eq_zero (fun i _ => (hfalse i).elim)
    have hg : RK.BTree.gamma RK.BTree.leaf = 1 := by
      first
        | rfl
        | decide
        | simp [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]
    have h2 : (1 : ℝ) / ((RK.BTree.gamma RK.BTree.leaf : ℕ) : ℝ) = 0 :=
      hleaf.symm.trans hsum0
    rw [hg] at h2
    norm_num at h2
  have hlt : (⊥ : Submodule ℝ (Fin s → ℝ)) < Blueprint12.E A 0 :=
    bot_lt_iff_ne_bot.mpr hne
  have hlt2 := finrank_lt_of_lt hlt
  omega

theorem rank_bound {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (p : ℕ)
    (h0 : 1 ≤ Module.finrank ℝ (Blueprint12.E A 0))
    (hstrict : ∀ j : ℕ, j + 3 ≤ p → Blueprint12.E A j < Blueprint12.E A (j + 1)) :
    ∀ j : ℕ, j + 2 ≤ p → j + 1 ≤ Module.finrank ℝ (Blueprint12.E A j) := by
  intro j
  induction j with
  | zero =>
    intro _
    omega
  | succ n ih =>
    intro hn
    have h1 := ih (by omega)
    have h2 := finrank_lt_of_lt (hstrict n (by omega))
    omega

theorem main : Blueprint12.C2_3 → Blueprint12.C2_4 → Blueprint12.C2_5 → Blueprint12.C4_1 → Blueprint12.C4_3 := by
  intro h23 h24 h25 h41
  unfold Blueprint12.C4_3
  intro s A b p hexp hord hp
  have hstrict : ∀ j : ℕ, j + 3 ≤ p → Blueprint12.E A j < Blueprint12.E A (j + 1) :=
    fun j hj => strict_step h23 h24 h25 h41 A b p hexp hord j hj
  exact ⟨hstrict, rank_bound A p (base_rank h23 A b p hord (by omega)) hstrict⟩
-- END of the proposed text

end T12_4_3
