/-
Task T12-5.1 (track 12): under (H_K) the defect tau sits on one node value
Claim: Blueprint12.C5_1   using T12-2.3, T12-5.3, T12-5.4, T12-3.5, T12-5.5, T12-5.6, T12-5.7
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_5_1

-- BEGIN of the proposed text
theorem S1 (h2 : Blueprint12.C2_3) (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ)
    (hexpl : Spec12.Explicit A) (hc2 : Blueprint12.SecondNodeNe A) :
    1 ≤ Blueprint12.m A := by
  obtain ⟨i, hi1, hci⟩ := hc2
  obtain ⟨_, _, _, ⟨_, _, _, hd⟩, _⟩ := h2 s A
  have htau : Blueprint12.tau A i = -((Spec12.nodes A i) ^ 2 / 2) := hd hexpl i hi1
  have hne : Blueprint12.tau A i ≠ 0 := by
    rw [htau]
    have hp : (Spec12.nodes A i) ^ 2 ≠ 0 := pow_ne_zero 2 hci
    intro h0
    apply hp
    linarith
  have hiT : i ∈ Blueprint12.T A := by
    first
      | exact hne
      | (unfold Blueprint12.T; exact hne)
      | (simp only [Blueprint12.T, Set.mem_setOf_eq]; exact hne)
  have hfin : (Spec12.nodes A '' Blueprint12.T A).Finite :=
    (Set.toFinite (Blueprint12.T A)).image _
  have hnonempty : (Spec12.nodes A '' Blueprint12.T A).Nonempty :=
    ⟨Spec12.nodes A i, Set.mem_image_of_mem _ hiT⟩
  have hpos : 0 < (Spec12.nodes A '' Blueprint12.T A).ncard :=
    (Set.ncard_pos hfin).mpr hnonempty
  show 1 ≤ (Spec12.nodes A '' Blueprint12.T A).ncard
  exact hpos

theorem S2 (h35 : Blueprint12.C3_5) (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (h : Blueprint12.HK A b) : Module.finrank ℝ (Blueprint12.D A 3) = 2 := by
  obtain ⟨_, _, hc⟩ := h35 s A h.expl
  obtain ⟨_, hc2⟩ := hc b h.ord h.c2
  exact (hc2 h.dimD4).2.1

theorem main : Blueprint12.C2_3 → Blueprint12.C5_3 → Blueprint12.C5_4 → Blueprint12.C3_5 → Blueprint12.C5_5 → Blueprint12.C5_6 → Blueprint12.C5_7 → Blueprint12.C5_1 := by
  intro h2 h3 h4 h35 h5 h6 h7
  intro s A b h
  have hm3 : Blueprint12.m A ≤ 3 := h3 s A b h
  have hm1 : 1 ≤ Blueprint12.m A := S1 h2 s A h.expl h.c2
  have hne3 : Blueprint12.m A ≠ 3 := h4 s A h.expl h.c2 h.rows h.dimD4
  have rows5 : Blueprint12.RowsDistinct A 5 := by
    have hr := h.rows
    unfold Blueprint12.RowsDistinct at hr ⊢
    obtain ⟨hr1, hr2⟩ := hr
    exact ⟨by omega, fun i j hi hj hij => hr2 i j (by omega) (by omega) hij⟩
  by_contra hne1
  have hm2 : Blueprint12.m A = 2 := by omega
  exact h6 s A b h hm2
    ⟨h7 s A b h hm2, h5 s A h.expl h.c2 rows5 (S2 h35 s A b h) h.dimD4 hm2⟩
-- END of the proposed text

end T12_5_1
