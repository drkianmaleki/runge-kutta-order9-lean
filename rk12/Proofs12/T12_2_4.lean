/-
Task T12-2.4 (track 12): the annihilators N_j
Claim: Blueprint12.C2_4   using T12-2.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_2_4

-- BEGIN of the proposed text
theorem dp_add_left {s : ℕ} (ρ σ v : Fin s → ℝ) :
    dotProduct (ρ + σ) v = dotProduct ρ v + dotProduct σ v := by
  first
    | exact add_dotProduct ρ σ v
    | show (∑ i : Fin s, (ρ i + σ i) * v i)
          = (∑ i : Fin s, ρ i * v i) + (∑ i : Fin s, σ i * v i)
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun i _ => add_mul _ _ _)
    | simp [dotProduct, add_mul, Finset.sum_add_distrib]

theorem dp_add_right {s : ℕ} (ρ v w : Fin s → ℝ) :
    dotProduct ρ (v + w) = dotProduct ρ v + dotProduct ρ w := by
  first
    | exact dotProduct_add ρ v w
    | show (∑ i : Fin s, ρ i * (v i + w i))
          = (∑ i : Fin s, ρ i * v i) + (∑ i : Fin s, ρ i * w i)
      rw [← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl (fun i _ => mul_add _ _ _)
    | simp [dotProduct, mul_add, Finset.sum_add_distrib]

theorem dp_smul_left {s : ℕ} (r : ℝ) (ρ v : Fin s → ℝ) :
    dotProduct (r • ρ) v = r • dotProduct ρ v := by
  first
    | exact smul_dotProduct r ρ v
    | show (∑ i : Fin s, (r * ρ i) * v i) = r * (∑ i : Fin s, ρ i * v i)
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl (fun i _ => mul_assoc _ _ _)
    | simp [dotProduct, Finset.mul_sum, mul_assoc]

theorem dp_smul_right {s : ℕ} (r : ℝ) (ρ v : Fin s → ℝ) :
    dotProduct ρ (r • v) = r • dotProduct ρ v := by
  first
    | exact dotProduct_smul r ρ v
    | show (∑ i : Fin s, ρ i * (r * v i)) = r * (∑ i : Fin s, ρ i * v i)
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl (fun i _ => mul_left_comm _ _ _)
    | simp [dotProduct, Finset.mul_sum, mul_left_comm]

theorem dp_add_right_sub {s : ℕ} (W : Submodule ℝ (Fin s → ℝ)) (ρ : Fin s → ℝ) (v w : W) :
    dotProduct ρ ((v + w : W) : Fin s → ℝ)
      = dotProduct ρ (v : Fin s → ℝ) + dotProduct ρ (w : Fin s → ℝ) := by
  first
    | exact dp_add_right ρ (v : Fin s → ℝ) (w : Fin s → ℝ)
    | rw [Submodule.coe_add]
      exact dp_add_right ρ (v : Fin s → ℝ) (w : Fin s → ℝ)
    | simp [dp_add_right]

theorem dp_smul_right_sub {s : ℕ} (W : Submodule ℝ (Fin s → ℝ)) (r : ℝ) (ρ : Fin s → ℝ)
    (v : W) :
    dotProduct ρ ((r • v : W) : Fin s → ℝ) = r • dotProduct ρ (v : Fin s → ℝ) := by
  first
    | exact dp_smul_right r ρ (v : Fin s → ℝ)
    | rw [Submodule.coe_smul]
      exact dp_smul_right r ρ (v : Fin s → ℝ)
    | simp [dp_smul_right]

theorem dp_vecMul {s : ℕ} (ρ : Fin s → ℝ) (A : Matrix (Fin s) (Fin s) ℝ) (v : Fin s → ℝ) :
    dotProduct (Matrix.vecMul ρ A) v = dotProduct ρ (Matrix.mulVec A v) := by
  first
    | exact (Matrix.dotProduct_mulVec ρ A v).symm
    | show (∑ k : Fin s, (∑ i : Fin s, ρ i * A i k) * v k)
          = (∑ i : Fin s, ρ i * (∑ k : Fin s, A i k * v k))
      simp only [Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun k _ => by ring))
    | simp [Matrix.dotProduct_mulVec]

theorem dp_mul {s : ℕ} (ρ c v : Fin s → ℝ) :
    dotProduct (ρ * c) v = dotProduct ρ (v * c) := by
  first
    | show (∑ i : Fin s, (ρ i * c i) * v i) = (∑ i : Fin s, ρ i * (v i * c i))
      exact Finset.sum_congr rfl (fun i _ => by ring)
    | simp only [dotProduct, Pi.mul_apply]
      exact Finset.sum_congr rfl (fun i _ => by ring)

theorem dp_self_eq_zero {s : ℕ} (v : Fin s → ℝ) (h : dotProduct v v = 0) : v = 0 := by
  have h' : (∑ i : Fin s, v i * v i) = 0 := h
  have hnn : ∀ i ∈ (Finset.univ : Finset (Fin s)), 0 ≤ v i * v i :=
    fun i _ => mul_self_nonneg (v i)
  have h2 : ∀ i ∈ (Finset.univ : Finset (Fin s)), v i * v i = 0 := by
    first
      | exact (Finset.sum_eq_zero_iff_of_nonneg hnn).1 h'
      | intro i hi
        by_contra hne
        have hpos : 0 < v i * v i := lt_of_le_of_ne (hnn i hi) (Ne.symm hne)
        have hsum := Finset.sum_pos' hnn ⟨i, hi, hpos⟩
        linarith
  funext i
  have h3 : v i * v i = 0 := h2 i (Finset.mem_univ i)
  have h4 : v i = 0 := by
    first
      | exact mul_self_eq_zero.1 h3
      | nlinarith [h3]
  exact h4

theorem exists_restr {s : ℕ} (W : Submodule ℝ (Fin s → ℝ)) :
    ∃ g : (Fin s → ℝ) →ₗ[ℝ] (W →ₗ[ℝ] ℝ),
      ∀ (ρ : Fin s → ℝ) (v : W), g ρ v = dotProduct ρ (v : Fin s → ℝ) := by
  first
    | exact ⟨LinearMap.mk₂ ℝ (fun (ρ : Fin s → ℝ) (v : W) => dotProduct ρ (v : Fin s → ℝ))
        (fun ρ σ v => dp_add_left ρ σ (v : Fin s → ℝ))
        (fun r ρ v => dp_smul_left r ρ (v : Fin s → ℝ))
        (fun ρ v w => dp_add_right_sub W ρ v w)
        (fun r ρ v => dp_smul_right_sub W r ρ v),
        fun ρ v => rfl⟩
    | exact ⟨{ toFun := fun ρ => { toFun := fun v : W => dotProduct ρ (v : Fin s → ℝ), map_add' := fun v w => dp_add_right_sub W ρ v w, map_smul' := fun r v => dp_smul_right_sub W r ρ v }, map_add' := fun ρ σ => LinearMap.ext (fun v => dp_add_left ρ σ (v : Fin s → ℝ)), map_smul' := fun r ρ => LinearMap.ext (fun v => dp_smul_left r ρ (v : Fin s → ℝ)) }, fun ρ v => rfl⟩

theorem finrank_dual_sub {s : ℕ} (W : Submodule ℝ (Fin s → ℝ)) :
    Module.finrank ℝ (W →ₗ[ℝ] ℝ) = Module.finrank ℝ W := by
  first
    | exact Subspace.dual_finrank_eq
    | exact (LinearEquiv.finrank_eq (Module.finBasis ℝ W).toDualEquiv).symm
    | simp
    | simp [Module.finrank_linearMap]
    | rw [Module.finrank_linearMap]
      simp

theorem finrank_fun_real (s : ℕ) : Module.finrank ℝ (Fin s → ℝ) = s := by
  first
    | exact Module.finrank_fin_fun ℝ
    | simp

theorem finrank_annih {s : ℕ} (W Nn : Submodule ℝ (Fin s → ℝ))
    (hN : ∀ ρ : Fin s → ℝ, ρ ∈ Nn ↔ ∀ v ∈ W, dotProduct ρ v = 0) :
    Module.finrank ℝ Nn + Module.finrank ℝ W = s := by
  obtain ⟨g, hg⟩ := exists_restr W
  have hker : LinearMap.ker g = Nn := by
    refine Submodule.ext (fun ρ => ?_)
    constructor
    · intro h
      have h0 : g ρ = 0 := LinearMap.mem_ker.1 h
      refine (hN ρ).2 (fun v hv => ?_)
      have h2 : g ρ ⟨v, hv⟩ = 0 := by
        first
          | rw [h0, LinearMap.zero_apply]
          | simp [h0]
      rw [hg] at h2
      exact h2
    · intro h
      have h' : ∀ v ∈ W, dotProduct ρ v = 0 := (hN ρ).1 h
      refine LinearMap.mem_ker.2 (LinearMap.ext (fun v => ?_))
      first
        | rw [hg, LinearMap.zero_apply]
          exact h' (v : Fin s → ℝ) v.2
        | simpa [hg] using h' (v : Fin s → ℝ) v.2
  have hn : Module.finrank ℝ (LinearMap.ker g) = Module.finrank ℝ Nn := by
    first
      | rw [hker]
      | exact congrArg (fun X : Submodule ℝ (Fin s → ℝ) => Module.finrank ℝ X) hker
  have hrn : Module.finrank ℝ (LinearMap.range g) + Module.finrank ℝ (LinearMap.ker g)
      = Module.finrank ℝ (Fin s → ℝ) := by
    first
      | exact LinearMap.finrank_range_add_finrank_ker g
      | rw [← LinearEquiv.finrank_eq g.quotKerEquivRange]
        exact Submodule.finrank_quotient_add_finrank (LinearMap.ker g)
  have hV : Module.finrank ℝ (Fin s → ℝ) = s := finrank_fun_real s
  have hdual : Module.finrank ℝ (W →ₗ[ℝ] ℝ) = Module.finrank ℝ W := finrank_dual_sub W
  have hrange : Module.finrank ℝ (LinearMap.range g) ≤ Module.finrank ℝ (W →ₗ[ℝ] ℝ) := by
    first
      | exact Submodule.finrank_le _
      | exact LinearMap.finrank_le_finrank_of_injective (Submodule.injective_subtype _)
  have hinf : W ⊓ Nn = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro v hv
    obtain ⟨hvW, hvN⟩ := Submodule.mem_inf.1 hv
    exact dp_self_eq_zero v ((hN v).1 hvN v hvW)
  have hbot : Module.finrank ℝ (W ⊓ Nn : Submodule ℝ (Fin s → ℝ)) = 0 := by
    first
      | rw [hinf]
        first
          | exact finrank_bot ℝ (Fin s → ℝ)
          | simp
      | simp [hinf]
  have hupper : Module.finrank ℝ W + Module.finrank ℝ Nn ≤ Module.finrank ℝ (Fin s → ℝ) := by
    first
      | have hsup := Submodule.finrank_sup_add_finrank_inf_eq W Nn
        have hle : Module.finrank ℝ (W ⊔ Nn : Submodule ℝ (Fin s → ℝ))
            ≤ Module.finrank ℝ (Fin s → ℝ) := Submodule.finrank_le _
        omega
      | exact Submodule.finrank_add_finrank_le_of_disjoint (disjoint_iff.2 hinf)
  omega

theorem mem_N {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (ρ : Fin s → ℝ) :
    ρ ∈ Blueprint12.N A j ↔ ∀ v ∈ Blueprint12.E A j, dotProduct ρ v = 0 := Iff.rfl

theorem nodes_pow_one {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Spec12.nodes A ^ (1 : ℕ) = Spec12.nodes A := by
  first
    | exact pow_one _
    | funext i
      simp

theorem main : Blueprint12.C2_3 → Blueprint12.C2_4 := by
  intro h
  unfold Blueprint12.C2_3 at h
  unfold Blueprint12.C2_4
  intro s A j
  obtain ⟨_, hb, _, _, hadd⟩ := h s A
  obtain ⟨hEE, hAE, _, _, _⟩ := hb
  obtain ⟨hEmono, _, hpow, _, _⟩ := hadd
  refine ⟨?_, ?_, ?_⟩
  · intro ρ hρ
    exact (mem_N A j ρ).2 (fun v hv =>
      (mem_N A (j + 1) ρ).1 hρ v (hEmono j (j + 1) (Nat.le_add_right j 1) hv))
  · exact finrank_annih (Blueprint12.E A j) (Blueprint12.N A j) (mem_N A j)
  · intro ρ hρ
    have hρ' : ∀ v ∈ Blueprint12.E A (j + 1), dotProduct ρ v = 0 :=
      (mem_N A (j + 1) ρ).1 hρ
    have hc : Spec12.nodes A ∈ Blueprint12.E A 1 := by
      have h1 := hpow 1 1 (le_refl 1)
      first
        | rw [nodes_pow_one] at h1
          exact h1
        | simpa using h1
        | exact (nodes_pow_one A) ▸ h1
    constructor
    · refine (mem_N A j _).2 (fun v hv => ?_)
      exact (dp_vecMul ρ A v).trans (hρ' _ (hAE j v hv))
    · refine (mem_N A j _).2 (fun v hv => ?_)
      exact (dp_mul ρ (Spec12.nodes A) v).trans
        (hρ' _ (hEE j 1 v (Spec12.nodes A) hv hc))
-- END of the proposed text

end T12_2_4
