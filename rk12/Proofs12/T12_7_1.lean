/-
Task T12-7.1 (track 12): no explicit tableau satisfies (H_K)
Claim: Blueprint12.C7_1   using T12-3.2, T12-3.5, T12-5.1, T12-6.1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec7
import Blueprint12.Sec3
import Blueprint12.Sec5
import Blueprint12.Sec6

set_option autoImplicit false

namespace T12_7_1

-- BEGIN of the proposed text
theorem rows5 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (h : Blueprint12.RowsDistinct A 6) : Blueprint12.RowsDistinct A 5 := by
  unfold Blueprint12.RowsDistinct at h ⊢
  obtain ⟨hr1, hr2⟩ := h
  exact ⟨by omega, fun i j hi hj hij => hr2 i j (by omega) (by omega) hij⟩

theorem main : Blueprint12.C3_2 → Blueprint12.C3_5 → Blueprint12.C5_1 → Blueprint12.C6_1 → Blueprint12.C7_1 := by
  intro h32 h35 h51 h61
  unfold Blueprint12.C7_1
  intro s A b h
  unfold Blueprint12.C3_2 at h32
  unfold Blueprint12.C3_5 at h35
  unfold Blueprint12.C5_1 at h51
  unfold Blueprint12.C6_1 at h61
  -- at least five node values
  obtain ⟨_, _, _, hfive⟩ := h32 s A b h.expl h.ord
  -- dim D_3 = 2
  obtain ⟨_, _, hc⟩ := h35 s A h.expl
  obtain ⟨_, hd⟩ := hc b h.ord h.c2
  obtain ⟨_, hD3, _⟩ := hd h.dimD4
  -- m = 1
  have hm : Blueprint12.m A = 1 := h51 s A b h
  -- the setting of Section 6.1
  have hK : Blueprint12.K1Setting A :=
    { expl := h.expl
      five := hfive
      c2 := h.c2
      rows := rows5 A h.rows
      dimD3 := hD3
      dimD4 := h.dimD4
      m1 := hm }
  have h5 : 5 ≤ Module.finrank ℝ (Blueprint12.D A 5) := h61 s A hK
  have h4 : Module.finrank ℝ (Blueprint12.D A 5) = 4 := h.dimD5
  omega
-- END of the proposed text

end T12_7_1
