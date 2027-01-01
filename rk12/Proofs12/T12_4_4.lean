/-
Task T12-4.4 (track 12): dim E_7 is at least 11, and what equality forces
Claim: Blueprint12.C4_4   using T12-3.5, T12-3.3, T12-4.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec4
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_4_4

-- BEGIN of the proposed text
theorem finrank_E_lt {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ)
    (h : Blueprint12.E A j < Blueprint12.E A (j + 1)) :
    Module.finrank ℝ (Blueprint12.E A j) < Module.finrank ℝ (Blueprint12.E A (j + 1)) := by
  first
    | exact Submodule.finrank_lt_finrank_of_lt h
    | (by_contra hlt
       push_neg at hlt
       exact h.ne (Submodule.eq_of_le_of_finrank_le h.le hlt))

theorem ne_bot_of_finrank_eq_one {V : Type*} [AddCommGroup V] [Module ℝ V]
    (S : Submodule ℝ V) (h : Module.finrank ℝ S = 1) : S ≠ ⊥ := by
  rintro rfl
  first
    | (simp at h; done)
    | (rw [finrank_bot] at h; omega)
    | (have h0 : Module.finrank ℝ (⊥ : Submodule ℝ V) = 0 := finrank_bot ℝ V
       omega)

theorem exists_ne_zero_of_ne_bot {V : Type*} [AddCommGroup V] [Module ℝ V]
    (S : Submodule ℝ V) (hne : S ≠ ⊥) : ∃ f : V, f ∈ S ∧ f ≠ 0 := by
  by_contra hcon
  apply hne
  rw [Submodule.eq_bot_iff]
  intro x hx
  by_contra hx0
  exact hcon ⟨x, hx, hx0⟩

theorem mem_of_finrank_eq_one {V : Type*} [AddCommGroup V] [Module ℝ V]
    (S : Submodule ℝ V) (x : V)
    (hle : S ≤ Submodule.span ℝ ({x} : Set V))
    (h : Module.finrank ℝ S = 1) : x ∈ S := by
  have hne : S ≠ ⊥ := ne_bot_of_finrank_eq_one S h
  obtain ⟨f, hf, hf0⟩ := exists_ne_zero_of_ne_bot S hne
  obtain ⟨r, hr⟩ := Submodule.mem_span_singleton.mp (hle hf)
  have hr0 : r ≠ 0 := by
    intro hr0
    apply hf0
    rw [← hr, hr0, zero_smul]
  have hx : x = r⁻¹ • f := by
    rw [← hr, smul_smul, inv_mul_cancel₀ hr0, one_smul]
  rw [hx]
  exact S.smul_mem _ hf

theorem evalNodes_X_mul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (f : Polynomial ℝ) :
    Blueprint12.evalNodes A ((Polynomial.X : Polynomial ℝ) * f) =
      Spec12.nodes A * Blueprint12.evalNodes A f := by
  funext i
  first
    | (show Polynomial.eval (Spec12.nodes A i) ((Polynomial.X : Polynomial ℝ) * f) =
        Spec12.nodes A i * Polynomial.eval (Spec12.nodes A i) f
       rw [Polynomial.eval_mul, Polynomial.eval_X])
    | simp [Blueprint12.evalNodes]

theorem cR_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (hle : Blueprint12.Q A 5 ≤
      Submodule.span ℝ ({(Polynomial.X : Polynomial ℝ) * Blueprint12.R} : Set (Polynomial ℝ)))
    (h : Module.finrank ℝ (Blueprint12.Q A 5) = 1) :
    Spec12.nodes A * Blueprint12.evalNodes A Blueprint12.R ∈ Blueprint12.D A 5 := by
  have hx : (Polynomial.X : Polynomial ℝ) * Blueprint12.R ∈ Blueprint12.Q A 5 :=
    mem_of_finrank_eq_one _ _ hle h
  have hx' : (Polynomial.X : Polynomial ℝ) * Blueprint12.R ∈
      Blueprint12.P 5 ⊓ Submodule.comap (Blueprint12.evalNodes A) (Blueprint12.D A 5) := hx
  have hx2 := (Submodule.mem_inf.mp hx').2
  have h3 : Blueprint12.evalNodes A ((Polynomial.X : Polynomial ℝ) * Blueprint12.R) ∈
      Blueprint12.D A 5 := Submodule.mem_comap.mp hx2
  rw [evalNodes_X_mul] at h3
  exact h3

theorem main : Blueprint12.C3_5 → Blueprint12.C3_3 → Blueprint12.C4_3 → Blueprint12.C4_4 := by
  intro h35 h33 h43
  intro s A b hE hO hc
  obtain ⟨_, _, hc35⟩ := h35 s A hE
  obtain ⟨hD, hD4⟩ := hc35 b hO hc
  obtain ⟨hcount, hpi⟩ := h33 s A hE
  obtain ⟨hpi4, hQle, hpi5⟩ := hpi b hO
  obtain ⟨hstrict, _⟩ := h43 s A b 9 hE hO (by norm_num)
  have hd4 : 4 ≤ Module.finrank ℝ (Blueprint12.D A 4) + 1 :=
    hD 4 (by norm_num) (by norm_num)
  have hq4 : Module.finrank ℝ (Blueprint12.Q A 4) = 0 := hpi4 4 (le_refl 4)
  have hc4 : Module.finrank ℝ (Blueprint12.E A 4) + Module.finrank ℝ (Blueprint12.Q A 4) =
      Module.finrank ℝ (Blueprint12.D A 4) + (4 + 1) := hcount 4
  have hc5 : Module.finrank ℝ (Blueprint12.E A 5) + Module.finrank ℝ (Blueprint12.Q A 5) =
      Module.finrank ℝ (Blueprint12.D A 5) + (5 + 1) := hcount 5
  have f45 : Module.finrank ℝ (Blueprint12.E A 4) < Module.finrank ℝ (Blueprint12.E A 5) :=
    finrank_E_lt A 4 (hstrict 4 (by norm_num))
  have f56 : Module.finrank ℝ (Blueprint12.E A 5) < Module.finrank ℝ (Blueprint12.E A 6) :=
    finrank_E_lt A 5 (hstrict 5 (by norm_num))
  have f67 : Module.finrank ℝ (Blueprint12.E A 6) < Module.finrank ℝ (Blueprint12.E A 7) :=
    finrank_E_lt A 6 (hstrict 6 (by norm_num))
  have hq5le : Module.finrank ℝ (Blueprint12.Q A 5) ≤ 1 := hpi5
  have hi : 11 ≤ Module.finrank ℝ (Blueprint12.E A 7) := by omega
  refine ⟨hi, ?_⟩
  intro h7
  have he4 : Module.finrank ℝ (Blueprint12.E A 4) = 8 := by omega
  have he5 : Module.finrank ℝ (Blueprint12.E A 5) = 9 := by omega
  have he6 : Module.finrank ℝ (Blueprint12.E A 6) = 10 := by omega
  have hd4eq : Module.finrank ℝ (Blueprint12.D A 4) = 3 := by omega
  obtain ⟨hd2, hd3, hd5⟩ := hD4 hd4eq
  have hd5' : 4 ≤ Module.finrank ℝ (Blueprint12.D A 5) := hd5
  have hd5eq : Module.finrank ℝ (Blueprint12.D A 5) = 4 := by omega
  have hq5 : Module.finrank ℝ (Blueprint12.Q A 5) = 1 := by omega
  exact ⟨he4, he5, he6, hd2, hd3, hd4eq, hd5eq, cR_mem A hQle hq5⟩
-- END of the proposed text

end T12_4_4
