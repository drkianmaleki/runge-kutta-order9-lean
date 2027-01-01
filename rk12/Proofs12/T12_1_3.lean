/-
Task T12-1.3 (track 12): rows 1 to 6 distinct and c_2 not 0: dim E_7 is at least 12
Claim: Blueprint12.C1_3   using T12-4.4, T12-7.1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec7
import Blueprint12.Sec4

set_option autoImplicit false

namespace T12_1_3

-- BEGIN of the proposed text
/-- The core step: from the two parts of Theorem F for one method, and the impossibility of
(H_K) for that method, the dimension of `E_7` is at least 12. -/
theorem core {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b 9)
    (hc2 : Blueprint12.SecondNodeNe A) (hrows : Blueprint12.RowsDistinct A 6)
    (h11 : 11 ≤ Module.finrank ℝ (Blueprint12.E A 7))
    (hEq : Module.finrank ℝ (Blueprint12.E A 7) = 11 →
        Module.finrank ℝ (Blueprint12.E A 4) = 8 ∧
        Module.finrank ℝ (Blueprint12.E A 5) = 9 ∧
        Module.finrank ℝ (Blueprint12.E A 6) = 10 ∧
        Module.finrank ℝ (Blueprint12.D A 2) = 1 ∧
        Module.finrank ℝ (Blueprint12.D A 3) = 2 ∧
        Module.finrank ℝ (Blueprint12.D A 4) = 3 ∧
        Module.finrank ℝ (Blueprint12.D A 5) = 4 ∧
        Spec12.nodes A * Blueprint12.evalNodes A Blueprint12.R ∈ Blueprint12.D A 5)
    (hK : ¬ Blueprint12.HK A b) :
    12 ≤ Module.finrank ℝ (Blueprint12.E A 7) := by
  by_contra hlt
  have heq : Module.finrank ℝ (Blueprint12.E A 7) = 11 := by omega
  obtain ⟨_, _, _, _, _, hD4, hD5, hcR⟩ := hEq heq
  exact hK ⟨hE, hO, hc2, hrows, hD4, hD5, hcR⟩

theorem main : Blueprint12.C4_4 → Blueprint12.C7_1 → Blueprint12.C1_3 := by
  intro h44 h71
  intro s A b hE hO hc2 hrows
  have h := h44 s A b hE hO hc2
  exact core A b hE hO hc2 hrows h.1 h.2 (h71 s A b)
-- END of the proposed text

end T12_1_3
