/-
Task T12-1.2 (track 12): 12 stages: distinct rows, b_12 not 0, E_7 is everything, D(1), c_12 = 1
Claim: Spec12.TwelveStages   using T12-7.2, T12-1.1, T12-1.3, T12-2.5
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Spec12.Main
import Blueprint12.Sec7
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_1_2

-- BEGIN of the proposed text
theorem dot_indicator (ρ : Fin 12 → ℝ) (j : Fin 12) :
    dotProduct ρ (fun k => if k = j then (1:ℝ) else 0) = ρ j := by
  have h : dotProduct ρ (fun k => if k = j then (1:ℝ) else 0)
      = ∑ k : Fin 12, ρ k * (if k = j then (1:ℝ) else 0) := rfl
  have h0 : ∀ k ∈ (Finset.univ : Finset (Fin 12)), k ≠ j →
      ρ k * (if k = j then (1:ℝ) else 0) = 0 := by
    intro k _ hk
    simp [hk]
  have h1 : j ∉ (Finset.univ : Finset (Fin 12)) →
      ρ j * (if j = j then (1:ℝ) else 0) = 0 := by
    intro hj
    exact absurd (Finset.mem_univ j) hj
  have h2 : ∑ k : Fin 12, ρ k * (if k = j then (1:ℝ) else 0)
      = ρ j * (if j = j then (1:ℝ) else 0) :=
    Finset.sum_eq_single j h0 h1
  have h3 : ρ j * (if j = j then (1:ℝ) else 0) = ρ j := by simp
  exact h.trans (h2.trans h3)

theorem delta_one_apply (A : Matrix (Fin 12) (Fin 12) ℝ) (b : Fin 12 → ℝ) (j : Fin 12) :
    Blueprint12.Delta A b 1 j
      = (∑ i : Fin 12, b i * A i j) - b j * (1 - Spec12.nodes A j) := by
  first
    | (simp [Blueprint12.Delta, Matrix.vecMul, dotProduct]; done)
    | (have h1 : b * Spec12.nodes A ^ ((1 : ℕ) - 1) = b := by
         funext i
         simp
       have h2 : (1 / (((1 : ℕ) : ℝ))) • (b * (1 - Spec12.nodes A ^ (1 : ℕ)))
           = b * (1 - Spec12.nodes A) := by
         funext i
         simp
       have h3 : Blueprint12.Delta A b 1 = Matrix.vecMul b A - b * (1 - Spec12.nodes A) := by
         show Matrix.vecMul (b * Spec12.nodes A ^ ((1 : ℕ) - 1)) A -
             (1 / (((1 : ℕ) : ℝ))) • (b * (1 - Spec12.nodes A ^ (1 : ℕ))) = _
         rw [h1, h2]
       rw [h3]
       rfl)
    | (simp [Blueprint12.Delta, Matrix.vecMul, dotProduct]; ring)
    | (norm_num [Blueprint12.Delta, Matrix.vecMul, dotProduct]; done)

theorem E_top_of_finrank (S : Submodule ℝ (Fin 12 → ℝ))
    (h : 12 ≤ Module.finrank ℝ S) : S = ⊤ := by
  have hfr : Module.finrank ℝ (Fin 12 → ℝ) = 12 := by
    first
      | simp
      | exact Module.finrank_fin_fun ℝ
  have hle : Module.finrank ℝ S ≤ Module.finrank ℝ (Fin 12 → ℝ) := Submodule.finrank_le S
  have heq : Module.finrank ℝ S = Module.finrank ℝ (Fin 12 → ℝ) := by omega
  first
    | exact Submodule.eq_top_of_finrank_eq heq
    | exact Submodule.eq_of_le_of_finrank_eq le_top (by rw [finrank_top]; exact heq)
    | exact Submodule.eq_of_le_of_finrank_le le_top (by rw [finrank_top]; exact le_of_eq heq.symm)

theorem rows_distinct (h72 : Blueprint12.C7_2) (hLB : Spec12.LowerBound)
    (A : Matrix (Fin 12) (Fin 12) ℝ) (b : Fin 12 → ℝ)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b 9) :
    ∀ i j : Fin 12, i ≠ j → A i ≠ A j := by
  intro i j hij hA
  obtain ⟨A', b', hE', hO'⟩ := h72 11 9 A b hE hO (Or.inr ⟨i, j, hij, hA⟩)
  have h12 := hLB 11 A' b' hE' hO'
  omega

theorem last_weight_ne (h72 : Blueprint12.C7_2) (hLB : Spec12.LowerBound)
    (A : Matrix (Fin 12) (Fin 12) ℝ) (b : Fin 12 → ℝ)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b 9) :
    b 11 ≠ 0 := by
  intro hb
  have hlast : (Fin.last 11 : Fin 12) = 11 := by
    first | rfl | decide
  have hb' : b (Fin.last 11) = 0 := (congrArg b hlast).trans hb
  obtain ⟨A', b', hE', hO'⟩ := h72 11 9 A b hE hO (Or.inl hb')
  have h12 := hLB 11 A' b' hE' hO'
  omega

theorem second_node (A : Matrix (Fin 12) (Fin 12) ℝ) (hE : Spec12.Explicit A)
    (hrows : ∀ i j : Fin 12, i ≠ j → A i ≠ A j) : Blueprint12.SecondNodeNe A := by
  have h0lt : (0 : ℕ) < 12 := by norm_num
  have h1lt : (1 : ℕ) < 12 := by norm_num
  show ∃ i : Fin 12, (i : ℕ) = 1 ∧ Spec12.nodes A i ≠ 0
  refine ⟨⟨1, h1lt⟩, rfl, ?_⟩
  intro hc
  have hne : (⟨0, h0lt⟩ : Fin 12) ≠ ⟨1, h1lt⟩ := by
    intro h
    have h' : (0 : ℕ) = 1 := congrArg Fin.val h
    omega
  have hnode : Spec12.nodes A ⟨1, h1lt⟩ = A ⟨1, h1lt⟩ ⟨0, h0lt⟩ := by
    show ∑ k : Fin 12, A ⟨1, h1lt⟩ k = A ⟨1, h1lt⟩ ⟨0, h0lt⟩
    have hs0 : ∀ k ∈ (Finset.univ : Finset (Fin 12)), k ≠ (⟨0, h0lt⟩ : Fin 12) →
        A ⟨1, h1lt⟩ k = 0 := by
      intro k _ hk
      have hk0 : (k : ℕ) ≠ 0 := fun h => hk (Fin.ext h)
      have h1k : (⟨1, h1lt⟩ : Fin 12) ≤ k := by
        show (1 : ℕ) ≤ (k : ℕ)
        omega
      exact hE _ _ h1k
    have hs1 : (⟨0, h0lt⟩ : Fin 12) ∉ (Finset.univ : Finset (Fin 12)) →
        A ⟨1, h1lt⟩ ⟨0, h0lt⟩ = 0 := by
      intro h
      exact absurd (Finset.mem_univ _) h
    exact Finset.sum_eq_single (⟨0, h0lt⟩ : Fin 12) hs0 hs1
  have h10 : A ⟨1, h1lt⟩ ⟨0, h0lt⟩ = 0 := hnode.symm.trans hc
  apply hrows ⟨0, h0lt⟩ ⟨1, h1lt⟩ hne
  funext j
  have h0j : (⟨0, h0lt⟩ : Fin 12) ≤ j := by
    show (0 : ℕ) ≤ (j : ℕ)
    exact Nat.zero_le _
  have hA0 : A ⟨0, h0lt⟩ j = 0 := hE _ _ h0j
  have hA1 : A ⟨1, h1lt⟩ j = 0 := by
    by_cases hj : (j : ℕ) = 0
    · have hj' : j = ⟨0, h0lt⟩ := Fin.ext hj
      rw [hj']
      exact h10
    · have h1j : (⟨1, h1lt⟩ : Fin 12) ≤ j := by
        show (1 : ℕ) ≤ (j : ℕ)
        omega
      exact hE _ _ h1j
  exact hA0.trans hA1.symm

theorem d_one (A : Matrix (Fin 12) (Fin 12) ℝ) (b : Fin 12 → ℝ)
    (hN : Blueprint12.Delta A b 1 ∈ Blueprint12.N A 7)
    (htop : Blueprint12.E A 7 = ⊤) :
    ∀ j : Fin 12, ∑ i : Fin 12, b i * A i j = b j * (1 - Spec12.nodes A j) := by
  intro j
  have hmem : ∀ v ∈ Blueprint12.E A 7, dotProduct (Blueprint12.Delta A b 1) v = 0 := by
    first
      | exact hN
      | (intro v hv; exact hN v hv)
  have hv : (fun k : Fin 12 => if k = j then (1:ℝ) else 0) ∈ Blueprint12.E A 7 := by
    rw [htop]
    first
      | exact Submodule.mem_top
      | trivial
  have h0 : dotProduct (Blueprint12.Delta A b 1)
      (fun k : Fin 12 => if k = j then (1:ℝ) else 0) = 0 := hmem _ hv
  have h1 : Blueprint12.Delta A b 1 j = 0 :=
    (dot_indicator (Blueprint12.Delta A b 1) j).symm.trans h0
  have h2 : (∑ i : Fin 12, b i * A i j) - b j * (1 - Spec12.nodes A j) = 0 :=
    (delta_one_apply A b j).symm.trans h1
  linarith

theorem main : Blueprint12.C7_2 → Spec12.LowerBound → Blueprint12.C1_3 → Blueprint12.C2_5 → Spec12.TwelveStages := by
  intro h72 hLB h13 h25
  unfold Spec12.TwelveStages
  intro A b hE hO
  have hrows := rows_distinct h72 hLB A b hE hO
  have hb := last_weight_ne h72 hLB A b hE hO
  have hc2 := second_node A hE hrows
  have hr6 : Blueprint12.RowsDistinct A 6 := by
    show 6 ≤ 12 ∧ ∀ i j : Fin 12, (i : ℕ) < 6 → (j : ℕ) < 6 → i ≠ j → A i ≠ A j
    exact ⟨by norm_num, fun i j _ _ hij => hrows i j hij⟩
  have hdim : 12 ≤ Module.finrank ℝ (Blueprint12.E A 7) := h13 12 A b hE hO hc2 hr6
  have htop : Blueprint12.E A 7 = ⊤ := E_top_of_finrank (Blueprint12.E A 7) hdim
  have hN : Blueprint12.Delta A b 1 ∈ Blueprint12.N A 7 :=
    h25 12 A b 9 1 7 hO (le_refl 1) (by norm_num)
  have hD1 := d_one A b hN htop
  refine ⟨hrows, hb, hD1, ?_⟩
  have h11v : ((11 : Fin 12) : ℕ) = 11 := by
    first | rfl | decide | simp
  have hcol : ∀ i : Fin 12, A i 11 = 0 := by
    intro i
    have hi : i ≤ (11 : Fin 12) := by
      show (i : ℕ) ≤ ((11 : Fin 12) : ℕ)
      have hlt := i.isLt
      first
        | omega
        | (rw [h11v]; omega)
    exact hE i 11 hi
  have hsum : ∑ i : Fin 12, b i * A i 11 = 0 :=
    Finset.sum_eq_zero (fun i _ => by rw [hcol i, mul_zero])
  have h := hD1 11
  rw [hsum] at h
  have h2 : 1 - Spec12.nodes A 11 = 0 := by
    rcases mul_eq_zero.mp h.symm with h3 | h3
    · exact absurd h3 hb
    · exact h3
  linarith
-- END of the proposed text

end T12_1_2
