/-
Task T12-3.4 (track 12): stagnation: D_j = D_(j+1) puts c into D_j
Claim: Blueprint12.C3_4   using T12-2.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_3_4

-- BEGIN of the proposed text
theorem sx_div_mul (u q : ℝ) (hq : q ≠ 0) : u / q * q = u := by
  first
    | (rw [div_eq_mul_inv, mul_assoc, inv_mul_cancel₀ hq, mul_one])
    | (field_simp)

theorem sx_alg (c a : ℝ) :
    c = 2 * c⁻¹ * a + (-2) * (c⁻¹ * (a - (1 / 2 : ℝ) * c ^ 2)) := by
  by_cases hc : c = 0
  · rw [hc]
    simp
  · have h : c⁻¹ * c = 1 := by
      first
        | exact inv_mul_cancel₀ hc
        | (field_simp)
    linear_combination (-c) * h

theorem sx_mulVec_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (x : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A x i = ∑ l : Fin s, A i l * x l := by
  first
    | rfl
    | simp [Matrix.mulVec, dotProduct]

theorem sx_tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      Matrix.mulVec A (Spec12.nodes A) i - (1 / 2 : ℝ) * (Spec12.nodes A i) ^ 2 := by
  first
    | rfl
    | (unfold Blueprint12.tau; simp only [Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul])
    | simp [Blueprint12.tau]

theorem sx_node_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Spec12.nodes A i =
      2 * (Spec12.nodes A i)⁻¹ * Matrix.mulVec A (Spec12.nodes A) i
        + (-2 : ℝ) * ((Spec12.nodes A i)⁻¹ * Blueprint12.tau A i) := by
  rw [sx_tau_apply]
  exact sx_alg _ _

theorem sx_mulVec_tri {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (k : ℕ) (x y : Fin s → ℝ) (hxy : ∀ i : Fin s, (i : ℕ) < k → x i = y i)
    (i : Fin s) (hi : (i : ℕ) < k + 1) :
    Matrix.mulVec A x i = Matrix.mulVec A y i := by
  have hA' : ∀ i j : Fin s, i ≤ j → A i j = 0 := hA
  rw [sx_mulVec_apply, sx_mulVec_apply]
  refine Finset.sum_congr rfl ?_
  intro l _
  show A i l * x l = A i l * y l
  by_cases h : (i : ℕ) ≤ (l : ℕ)
  · have h0 : A i l = 0 := by
      first
        | exact hA' i l h
        | exact hA' i l (Fin.le_def.mpr h)
        | exact hA' i l (Fin.le_iff_val_le_val.mpr h)
    rw [h0, zero_mul, zero_mul]
  · have hl : (l : ℕ) < k := by omega
    rw [hxy l hl]

theorem sx_fix_mem {s : ℕ} (V : Submodule ℝ (Fin s → ℝ))
    (M : (Fin s → ℝ) → (Fin s → ℝ))
    (hM : ∀ v ∈ V, M v ∈ V)
    (htri : ∀ (k : ℕ) (x y : Fin s → ℝ), (∀ i : Fin s, (i : ℕ) < k → x i = y i) →
      ∀ i : Fin s, (i : ℕ) < k + 1 → M x i = M y i)
    (w u : Fin s → ℝ) (hu : u ∈ V) (hw : ∀ i, w i = M w i + u i) : w ∈ V := by
  have key : ∀ k : ℕ, ∃ v ∈ V, ∀ i : Fin s, (i : ℕ) < k → w i = v i := by
    intro k
    induction k with
    | zero => exact ⟨0, V.zero_mem, fun i hi => absurd hi (Nat.not_lt_zero _)⟩
    | succ k ih =>
      obtain ⟨v, hv, hwv⟩ := ih
      refine ⟨M v + u, V.add_mem (hM v hv) hu, ?_⟩
      intro i hi
      have h1 : M w i = M v i := htri k w v hwv i hi
      have h2 : w i = M w i + u i := hw i
      show w i = M v i + u i
      rw [h2, h1]
  obtain ⟨v, hv, hwv⟩ := key s
  have hwv' : w = v := funext (fun i => hwv i i.isLt)
  rw [hwv']
  exact hv

theorem sx_smul_fun_mem {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (r : ℝ) (f g : Fin s → ℝ)
    (hf : f ∈ V) (hg : ∀ i, g i = r * f i) : g ∈ V := by
  have h : g = r • f := by
    funext i
    first
      | exact hg i
      | (rw [Pi.smul_apply, smul_eq_mul]; exact hg i)
      | simp [hg i]
  rw [h]
  exact V.smul_mem r hf

theorem sx_pow_mul_mem {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ)
    (hc : ∀ v ∈ V, c * v ∈ V) (n : ℕ) : ∀ v ∈ V, c ^ n * v ∈ V := by
  induction n with
  | zero =>
    intro v hv
    have h : c ^ 0 * v = v := by rw [pow_zero, one_mul]
    rw [h]
    exact hv
  | succ n ih =>
    intro v hv
    have h : c ^ (n + 1) * v = c ^ n * (c * v) := by ring
    rw [h]
    exact ih (c * v) (hc v hv)

theorem sx_poly_mul_mem {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ)
    (hc : ∀ v ∈ V, c * v ∈ V) (p : Polynomial ℝ) (v : Fin s → ℝ) (hv : v ∈ V) :
    (fun i => Polynomial.eval (c i) p * v i) ∈ V := by
  have h : ∀ i, Polynomial.eval (c i) p * v i =
      (∑ n ∈ Finset.range (p.natDegree + 1), p.coeff n • (c ^ n * v)) i := by
    intro i
    rw [Polynomial.eval_eq_sum_range, Finset.sum_mul]
    simp only [Finset.sum_apply, Pi.smul_apply, Pi.mul_apply, Pi.pow_apply, smul_eq_mul]
    refine Finset.sum_congr rfl ?_
    intro n _
    ring
  have h' : (fun i => Polynomial.eval (c i) p * v i) =
      ∑ n ∈ Finset.range (p.natDegree + 1), p.coeff n • (c ^ n * v) := funext h
  have H : ∀ n ∈ Finset.range (p.natDegree + 1), p.coeff n • (c ^ n * v) ∈ V :=
    fun n _ => V.smul_mem _ (sx_pow_mul_mem V c hc n v hv)
  rw [h']
  first
    | exact sum_mem H
    | exact Submodule.sum_mem V H
    | exact Submodule.sum_mem H

theorem sx_vanishing (T : Finset ℝ) (a : ℝ) (ha : a ∉ T) :
    ∃ P : Polynomial ℝ, Polynomial.eval a P ≠ 0 ∧ ∀ x ∈ T, Polynomial.eval x P = 0 := by
  refine ⟨∏ y ∈ T, (Polynomial.X - Polynomial.C y : Polynomial ℝ), ?_, ?_⟩
  · rw [Polynomial.eval_prod]
    refine Finset.prod_ne_zero_iff.mpr ?_
    intro y hy
    have hne : a ≠ y := by
      intro h
      apply ha
      rw [h]
      exact hy
    have he : Polynomial.eval a (Polynomial.X - Polynomial.C y : Polynomial ℝ) = a - y := by
      simp
    show Polynomial.eval a (Polynomial.X - Polynomial.C y : Polynomial ℝ) ≠ 0
    rw [he]
    exact sub_ne_zero.mpr hne
  · intro x hx
    rw [Polynomial.eval_prod]
    refine Finset.prod_eq_zero hx ?_
    simp

theorem sx_interp (S : Finset ℝ) (φ : ℝ → ℝ) :
    ∃ p : Polynomial ℝ, ∀ x ∈ S, Polynomial.eval x p = φ x := by
  classical
  refine Finset.induction_on S ?_ ?_
  · exact ⟨0, fun x hx => by simp at hx⟩
  · intro a T ha ih
    obtain ⟨p, hp⟩ := ih
    obtain ⟨P, hPa, hPS⟩ := sx_vanishing T a ha
    refine ⟨p + Polynomial.C ((φ a - Polynomial.eval a p) / Polynomial.eval a P) * P, ?_⟩
    intro x hx
    rw [Finset.mem_insert] at hx
    rw [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_C]
    rcases hx with hx | hx
    · rw [hx, sx_div_mul _ _ hPa]
      ring
    · rw [hPS x hx, hp x hx, mul_zero, add_zero]

theorem sx_inv_mul_mem {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ)
    (hc : ∀ v ∈ V, c * v ∈ V) (v : Fin s → ℝ) (hv : v ∈ V) :
    (fun i => (c i)⁻¹ * v i) ∈ V := by
  classical
  obtain ⟨p, hp⟩ := sx_interp (Finset.univ.image c) (fun x => x⁻¹)
  have h : (fun i => (c i)⁻¹ * v i) = (fun i => Polynomial.eval (c i) p * v i) := by
    funext i
    have h1 : Polynomial.eval (c i) p = (c i)⁻¹ :=
      hp (c i) (Finset.mem_image_of_mem c (Finset.mem_univ i))
    show (c i)⁻¹ * v i = Polynomial.eval (c i) p * v i
    rw [h1]
  rw [h]
  exact sx_poly_mul_mem V c hc p v hv

theorem main : Blueprint12.C2_3 → Blueprint12.C3_4 := by
  intro h23
  unfold Blueprint12.C3_4
  intro s A hA j hj hD
  unfold Blueprint12.C2_3 at h23
  obtain ⟨_, hb, _, hd, hadd⟩ := h23 s A
  obtain ⟨_, _, hDE, hAD, _⟩ := hb
  obtain ⟨_, _, hD2, _⟩ := hd
  obtain ⟨_, hDmono, hpow, _, _⟩ := hadd
  have hc1 : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    have h := hpow 1 1 (le_refl 1)
    rw [pow_one] at h
    exact h
  have hmul : ∀ v ∈ Blueprint12.D A j, Spec12.nodes A * v ∈ Blueprint12.D A j := by
    intro v hv
    have h1 : v * Spec12.nodes A ∈ Blueprint12.D A (j + 1) :=
      hDE j 1 v (Spec12.nodes A) hv hc1
    have h2 : Spec12.nodes A * v = v * Spec12.nodes A := mul_comm _ _
    rw [h2, hD]
    exact h1
  have htau : Blueprint12.tau A ∈ Blueprint12.D A j := by
    have h2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
      rw [hD2]
      first
        | exact Submodule.mem_span_singleton_self _
        | exact Submodule.subset_span (Set.mem_singleton _)
    exact hDmono 2 j hj h2
  have hinv : ∀ v ∈ Blueprint12.D A j,
      (fun i => (Spec12.nodes A i)⁻¹ * v i) ∈ Blueprint12.D A j :=
    fun v hv => sx_inv_mul_mem (Blueprint12.D A j) (Spec12.nodes A) hmul v hv
  have hM : ∀ v ∈ Blueprint12.D A j,
      (fun i => 2 * (Spec12.nodes A i)⁻¹ * Matrix.mulVec A v i) ∈ Blueprint12.D A j := by
    intro v hv
    have h1 : Matrix.mulVec A v ∈ Blueprint12.D A j := by
      rw [hD]
      exact hAD j v hv
    exact sx_smul_fun_mem (Blueprint12.D A j) 2
      (fun i => (Spec12.nodes A i)⁻¹ * Matrix.mulVec A v i)
      (fun i => 2 * (Spec12.nodes A i)⁻¹ * Matrix.mulVec A v i)
      (hinv _ h1) (fun i => mul_assoc _ _ _)
  have htri : ∀ (k : ℕ) (x y : Fin s → ℝ), (∀ i : Fin s, (i : ℕ) < k → x i = y i) →
      ∀ i : Fin s, (i : ℕ) < k + 1 →
        2 * (Spec12.nodes A i)⁻¹ * Matrix.mulVec A x i =
          2 * (Spec12.nodes A i)⁻¹ * Matrix.mulVec A y i := by
    intro k x y hxy i hi
    rw [sx_mulVec_tri A hA k x y hxy i hi]
  have hu : (fun i => (-2 : ℝ) * ((Spec12.nodes A i)⁻¹ * Blueprint12.tau A i))
      ∈ Blueprint12.D A j :=
    sx_smul_fun_mem (Blueprint12.D A j) (-2)
      (fun i => (Spec12.nodes A i)⁻¹ * Blueprint12.tau A i)
      (fun i => (-2 : ℝ) * ((Spec12.nodes A i)⁻¹ * Blueprint12.tau A i))
      (hinv _ htau) (fun i => rfl)
  exact sx_fix_mem (Blueprint12.D A j)
    (fun x i => 2 * (Spec12.nodes A i)⁻¹ * Matrix.mulVec A x i) hM htri
    (Spec12.nodes A)
    (fun i => (-2 : ℝ) * ((Spec12.nodes A i)⁻¹ * Blueprint12.tau A i))
    hu (fun i => sx_node_eq A i)
-- END of the proposed text

end T12_3_4
