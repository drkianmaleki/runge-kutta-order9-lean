/-
Task T12-6.11 (track 12): a fifth vector in D_5
Claim: Blueprint12.C6_11   using T12-6.2, T12-6.10, T12-6.9, T12-2.3, T12-6.4, T12-6.8
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_6_11

-- BEGIN of the proposed text
open Blueprint12

theorem smul_entry {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (z : ℝ) (i j : Fin s) :
    (z • A) i j = z * A i j := by
  first
    | rfl
    | simp [Matrix.smul_apply, smul_eq_mul]

theorem smul_fun_apply {s : ℕ} (z : ℝ) (g : Fin s → ℝ) (i : Fin s) :
    (z • g) i = z * g i := by
  first
    | rfl
    | simp [Pi.smul_apply, smul_eq_mul]

theorem mul_fun_apply {s : ℕ} (g h : Fin s → ℝ) (i : Fin s) :
    (g * h) i = g i * h i := by
  first
    | rfl
    | simp [Pi.mul_apply]

theorem fin_le {s : ℕ} (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : i ≤ j := by
  first
    | exact h
    | exact Fin.le_def.mpr h
    | (rw [Fin.le_def]; exact h)

theorem exists_first {s : ℕ} (Pr : Fin s → Prop) (h : ∃ i, Pr i) :
    ∃ f, Pr f ∧ ∀ j, j < f → ¬ Pr j := by
  classical
  obtain ⟨i0, hi0⟩ := h
  have key : ∀ n : ℕ, ∀ i : Fin s, (i : ℕ) < n → Pr i →
      ∃ f, Pr f ∧ ∀ j, j < f → ¬ Pr j := by
    intro n
    induction n with
    | zero =>
      intro i hi _
      exact absurd hi (Nat.not_lt_zero _)
    | succ n ih =>
      intro i hin hPi
      by_cases hex : ∃ j, j < i ∧ Pr j
      · obtain ⟨j, hji, hPj⟩ := hex
        have hji' : (j : ℕ) < (i : ℕ) := by
          first
            | exact hji
            | exact Fin.lt_def.mp hji
        exact ih j (by omega) hPj
      · exact ⟨i, hPi, fun j hj hPj => hex ⟨j, hj, hPj⟩⟩
  exact key ((i0 : ℕ) + 1) i0 (Nat.lt_succ_self _) hi0

theorem mem_T_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s) :
    j ∈ Blueprint12.T A ↔ tau A j ≠ 0 := by
  first
    | exact Iff.rfl
    | simp [Blueprint12.T]

theorem ind_mem {α : Type} (S : Set α) (x : α) (h : x ∈ S) :
    Set.indicator S (fun _ => (1 : ℝ)) x = 1 := by
  first
    | exact Set.indicator_of_mem h _
    | simp [Set.indicator, h]

theorem ind_not_mem {α : Type} (S : Set α) (x : α) (h : x ∉ S) :
    Set.indicator S (fun _ => (1 : ℝ)) x = 0 := by
  first
    | exact Set.indicator_of_notMem h _
    | exact Set.indicator_of_not_mem h _
    | simp [Set.indicator, h]

theorem oneT_in {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s) (h : tau A j ≠ 0) :
    oneT A j = 1 := by
  have hm : j ∈ Blueprint12.T A := (mem_T_iff A j).mpr h
  first
    | exact ind_mem (Blueprint12.T A) j hm
    | (unfold oneT; exact ind_mem (Blueprint12.T A) j hm)
    | simp [oneT, hm]

theorem oneT_off {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s) (h : tau A j = 0) :
    oneT A j = 0 := by
  have hm : j ∉ Blueprint12.T A := fun hc => ((mem_T_iff A j).mp hc) h
  first
    | exact ind_not_mem (Blueprint12.T A) j hm
    | (unfold oneT; exact ind_not_mem (Blueprint12.T A) j hm)
    | simp [oneT, hm]

theorem eps_in {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s) (h : tau A j ≠ 0) :
    eps A j = 0 := by
  have hm' : j ∈ Blueprint12.T A := (mem_T_iff A j).mpr h
  have hm : j ∉ (Blueprint12.T A)ᶜ := by
    first
      | exact fun hc => hc hm'
      | (rw [Set.mem_compl_iff]; exact fun hc => hc hm')
      | simpa using hm'
  first
    | exact ind_not_mem ((Blueprint12.T A)ᶜ) j hm
    | (unfold eps; exact ind_not_mem ((Blueprint12.T A)ᶜ) j hm)
    | simp [eps, hm']

theorem eps_off {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s) (h : tau A j = 0) :
    eps A j = 1 := by
  have hm' : j ∉ Blueprint12.T A := fun hc => ((mem_T_iff A j).mp hc) h
  have hm : j ∈ (Blueprint12.T A)ᶜ := by
    first
      | exact hm'
      | exact (Set.mem_compl_iff _ _).mpr hm'
      | simpa using hm'
  first
    | exact ind_mem ((Blueprint12.T A)ᶜ) j hm
    | (unfold eps; exact ind_mem ((Blueprint12.T A)ᶜ) j hm)
    | simp [eps, hm']

theorem mulVec_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (g : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A g i = ∑ j : Fin s, A i j * g j := by
  first
    | rfl
    | simp [Matrix.mulVec, dotProduct]

theorem sum_three {s : ℕ} (g : Fin s → ℝ) (i2 i3 i4 : Fin s)
    (h23 : i2 ≠ i3) (h24 : i2 ≠ i4) (h34 : i3 ≠ i4)
    (hz : ∀ j : Fin s, j ≠ i2 → j ≠ i3 → j ≠ i4 → g j = 0) :
    ∑ j : Fin s, g j = g i2 + g i3 + g i4 := by
  classical
  have h : ∑ j ∈ ({i2, i3, i4} : Finset (Fin s)), g j = ∑ j : Fin s, g j := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro j _ hj
    have a2 : j ≠ i2 := fun e => hj (by simp [e])
    have a3 : j ≠ i3 := fun e => hj (by simp [e])
    have a4 : j ≠ i4 := fun e => hj (by simp [e])
    exact hz j a2 a3 a4
  have n1 : i2 ∉ ({i3, i4} : Finset (Fin s)) := by simp [h23, h24]
  have n2 : i3 ∉ ({i4} : Finset (Fin s)) := by simp [h34]
  rw [← h, Finset.sum_insert n1, Finset.sum_insert n2, Finset.sum_singleton]
  ring

theorem mulVec_row {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i i2 i3 i4 : Fin s) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3)
    (hi : (i : ℕ) ≤ 4) (F : Fin s → ℝ) (hF : ∀ j : Fin s, (j : ℕ) = 0 → F j = 0) :
    Matrix.mulVec A F i = A i i2 * F i2 + A i i3 * F i3 + A i i4 * F i4 := by
  have h23 : i2 ≠ i3 := by
    intro h
    have h' : (i2 : ℕ) = (i3 : ℕ) := by rw [h]
    omega
  have h24 : i2 ≠ i4 := by
    intro h
    have h' : (i2 : ℕ) = (i4 : ℕ) := by rw [h]
    omega
  have h34 : i3 ≠ i4 := by
    intro h
    have h' : (i3 : ℕ) = (i4 : ℕ) := by rw [h]
    omega
  rw [mulVec_eq]
  refine sum_three (fun j => A i j * F j) i2 i3 i4 h23 h24 h34 ?_
  intro j hj2 hj3 hj4
  show A i j * F j = 0
  by_cases hj0 : (j : ℕ) = 0
  · rw [hF j hj0, mul_zero]
  · have hj2' : (j : ℕ) ≠ 1 := fun h => hj2 (Fin.ext (by omega))
    have hj3' : (j : ℕ) ≠ 2 := fun h => hj3 (Fin.ext (by omega))
    have hj4' : (j : ℕ) ≠ 3 := fun h => hj4 (Fin.ext (by omega))
    have hle : i ≤ j := fin_le i j (by omega)
    rw [hE i j hle, zero_mul]

theorem mulVec_row_mul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i i2 i3 i4 : Fin s) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3)
    (hi : (i : ℕ) ≤ 4) (y c : Fin s → ℝ)
    (hF : ∀ j : Fin s, (j : ℕ) = 0 → (y * c) j = 0) :
    Matrix.mulVec A (y * c) i =
      A i i2 * (y i2 * c i2) + A i i3 * (y i3 * c i3) + A i i4 * (y i4 * c i4) := by
  have h := mulVec_row A hE i i2 i3 i4 h2 h3 h4 hi (y * c) hF
  first
    | exact h
    | (rw [h, mul_fun_apply, mul_fun_apply, mul_fun_apply])
    | (rw [h]; simp only [Pi.mul_apply])

theorem comb_zero {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A) (f : Fin s)
    (hmin : ∀ j : Fin s, j < f → tau A j = 0 →
      Spec12.nodes A j = 0 ∨ Spec12.nodes A j = 1 ∨ Spec12.nodes A j = 2) :
    (∑ j : Fin s, A f j * (eps A j * Spec12.nodes A j ^ 3))
      - 3 * (∑ j : Fin s, A f j * (eps A j * Spec12.nodes A j ^ 2))
      + 2 * (∑ j : Fin s, A f j * (eps A j * Spec12.nodes A j)) = 0 := by
  have hterm : ∀ j : Fin s,
      A f j * (eps A j * Spec12.nodes A j ^ 3)
        - 3 * (A f j * (eps A j * Spec12.nodes A j ^ 2))
        + 2 * (A f j * (eps A j * Spec12.nodes A j)) = 0 := by
    intro j
    by_cases hjf : j < f
    · by_cases hjT : tau A j = 0
      · rcases hmin j hjf hjT with h | h | h
        · rw [h]; ring
        · rw [h]; ring
        · rw [h]; ring
      · rw [eps_in A j hjT]; ring
    · have hle : f ≤ j := not_lt.mp hjf
      rw [hE f j hle]; ring
  have hsum : (∑ j : Fin s, A f j * (eps A j * Spec12.nodes A j ^ 3))
      - 3 * (∑ j : Fin s, A f j * (eps A j * Spec12.nodes A j ^ 2))
      + 2 * (∑ j : Fin s, A f j * (eps A j * Spec12.nodes A j))
      = ∑ j : Fin s, (A f j * (eps A j * Spec12.nodes A j ^ 3)
        - 3 * (A f j * (eps A j * Spec12.nodes A j ^ 2))
        + 2 * (A f j * (eps A j * Spec12.nodes A j))) := by
    first
      | simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum]
      | rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum]
  rw [hsum]
  exact Finset.sum_eq_zero (fun j _ => hterm j)

theorem key_real (x y e S1 S2 S3 : ℝ) (he : e = 1)
    (U1 : y + S1 = 1 / 2 * e * x ^ 2)
    (U2 : 2 / 3 * 1 * y + S2 = 1 / 3 * e * x ^ 3)
    (U4 : 1 / 2 * (2 - x) * y + S3 = 1 / 4 * e * x ^ 4)
    (hc : S3 - 3 * S2 + 2 * S1 = 0) (hx0 : x ≠ 0) (hx2 : x ≠ 2) : y ≠ 0 := by
  subst he
  intro hy
  have hpos : x ^ 2 * (x - 2) ^ 2 ≠ 0 :=
    mul_ne_zero (pow_ne_zero 2 hx0) (pow_ne_zero 2 (sub_ne_zero.mpr hx2))
  apply hpos
  linear_combination (-4) * U4 + 12 * U2 - 8 * U1 + 4 * hc + 2 * (2 - x) * hy

theorem vdm (g1 g2 g3 x : ℝ) (h1 : g1 + g2 + g3 = 0) (h2 : g1 + 2 * g2 + 4 * g3 = 0)
    (h3 : g1 + g2 * x + g3 * x ^ 2 = 0) (hx1 : x ≠ 1) (hx2 : x ≠ 2) :
    g1 = 0 ∧ g2 = 0 ∧ g3 = 0 := by
  have e3 : g3 * ((x - 1) * (x - 2)) = 0 := by
    linear_combination h3 + (x - 2) * h1 + (1 - x) * h2
  have hne : (x - 1) * (x - 2) ≠ 0 :=
    mul_ne_zero (sub_ne_zero.mpr hx1) (sub_ne_zero.mpr hx2)
  have z3 : g3 = 0 := (mul_eq_zero.mp e3).resolve_right hne
  have z2 : g2 = 0 := by linear_combination h2 - h1 - 3 * z3
  have z1 : g1 = 0 := by linear_combination h1 - z2 - z3
  exact ⟨z1, z2, z3⟩

theorem indep_real {g0 g1 g2 g3 g4 x : ℝ}
    {O2 Y2 C2 W2 O3 Y3 C3 W3 O4 Y4 C4 W4 O5 Y5 C5 W5 Ox Yx Wx : ℝ}
    (hO2 : O2 = 1) (hY2 : Y2 = 0) (hW2 : W2 = 0)
    (hY3 : Y3 ≠ 0) (hC3 : C3 = 1) (hC4 : C4 = 2) (hC5 : C5 = 2)
    (hdet : Y4 * W5 - W4 * Y5 ≠ 0)
    (hYx : Yx ≠ 0) (hx1 : x ≠ 1) (hx2 : x ≠ 2)
    (e2 : g0 * O2 + g1 * Y2 + g2 * (Y2 * C2) + g3 * (Y2 * C2 * C2) + g4 * W2 = 0)
    (e3 : g0 * O3 + g1 * Y3 + g2 * (Y3 * C3) + g3 * (Y3 * C3 * C3) + g4 * W3 = 0)
    (e4 : g0 * O4 + g1 * Y4 + g2 * (Y4 * C4) + g3 * (Y4 * C4 * C4) + g4 * W4 = 0)
    (e5 : g0 * O5 + g1 * Y5 + g2 * (Y5 * C5) + g3 * (Y5 * C5 * C5) + g4 * W5 = 0)
    (ex : g0 * Ox + g1 * Yx + g2 * (Yx * x) + g3 * (Yx * x * x) + g4 * Wx = 0) :
    g0 = 0 ∧ g1 = 0 ∧ g2 = 0 ∧ g3 = 0 ∧ g4 = 0 := by
  subst hO2 hY2 hW2 hC3 hC4 hC5
  have z0 : g0 = 0 := by linear_combination e2
  subst z0
  have z4 : g4 = 0 := by
    have h : g4 * (Y4 * W5 - W4 * Y5) = 0 := by
      linear_combination Y4 * e5 - Y5 * e4
    exact (mul_eq_zero.mp h).resolve_right hdet
  subst z4
  have zG : g1 + 2 * g2 + 4 * g3 = 0 := by
    have h : (g1 + 2 * g2 + 4 * g3) * (Y4 * W5 - W4 * Y5) = 0 := by
      linear_combination W5 * e4 - W4 * e5
    exact (mul_eq_zero.mp h).resolve_right hdet
  have z3 : g1 + g2 + g3 = 0 := by
    have h : (g1 + g2 + g3) * Y3 = 0 := by
      linear_combination e3
    exact (mul_eq_zero.mp h).resolve_right hY3
  have zx : g1 + g2 * x + g3 * x ^ 2 = 0 := by
    have h : (g1 + g2 * x + g3 * x ^ 2) * Yx = 0 := by
      linear_combination ex
    exact (mul_eq_zero.mp h).resolve_right hYx
  obtain ⟨a1, a2, a3⟩ := vdm g1 g2 g3 x z3 zG zx hx1 hx2
  exact ⟨rfl, a1, a2, a3, rfl⟩

theorem fin5_cases (Qr : Fin 5 → Prop) (h0 : Qr 0) (h1 : Qr 1) (h2 : Qr 2) (h3 : Qr 3)
    (h4 : Qr 4) : ∀ i : Fin 5, Qr i := by
  intro i
  rcases i with ⟨k, hk⟩
  have hk' : k = 0 ∨ k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 := by omega
  rcases hk' with rfl | rfl | rfl | rfl | rfl
  · exact h0
  · exact h1
  · exact h2
  · exact h3
  · exact h4

theorem five_le_finrank {s : ℕ} (W : Submodule ℝ (Fin s → ℝ))
    (o y c w : Fin s → ℝ)
    (h0 : o ∈ W) (h1 : y ∈ W) (h2 : y * c ∈ W) (h3 : y * c * c ∈ W) (h4 : w ∈ W)
    (H : ∀ g0 g1 g2 g3 g4 : ℝ,
      (∀ i : Fin s, g0 * o i + g1 * y i + g2 * (y i * c i) + g3 * (y i * c i * c i)
        + g4 * w i = 0) →
      g0 = 0 ∧ g1 = 0 ∧ g2 = 0 ∧ g3 = 0 ∧ g4 = 0) :
    5 ≤ Module.finrank ℝ W := by
  classical
  obtain ⟨vec, hvec⟩ : ∃ vec : Fin 5 → (Fin s → ℝ), vec = ![o, y, y * c, y * c * c, w] :=
    ⟨_, rfl⟩
  have hv0 : vec 0 = o := by
    first
      | (subst hvec; rfl)
      | simp [hvec]
  have hv1 : vec 1 = y := by
    first
      | (subst hvec; rfl)
      | simp [hvec]
  have hv2 : vec 2 = y * c := by
    first
      | (subst hvec; rfl)
      | simp [hvec]
  have hv3 : vec 3 = y * c * c := by
    first
      | (subst hvec; rfl)
      | simp [hvec]
  have hv4 : vec 4 = w := by
    first
      | (subst hvec; rfl)
      | simp [hvec]
  have m0 : vec 0 ∈ W := by rw [hv0]; exact h0
  have m1 : vec 1 ∈ W := by rw [hv1]; exact h1
  have m2 : vec 2 ∈ W := by rw [hv2]; exact h2
  have m3 : vec 3 ∈ W := by rw [hv3]; exact h3
  have m4 : vec 4 ∈ W := by rw [hv4]; exact h4
  have hmem : ∀ k : Fin 5, vec k ∈ W := fin5_cases (fun k => vec k ∈ W) m0 m1 m2 m3 m4
  have hli : LinearIndependent ℝ vec := by
    rw [Fintype.linearIndependent_iff]
    intro g hg
    have hg' : ∀ i : Fin s, g 0 * o i + g 1 * y i + g 2 * (y i * c i)
        + g 3 * (y i * c i * c i) + g 4 * w i = 0 := by
      intro i
      have h := congrFun hg i
      first
        | (rw [Fin.sum_univ_five, hv0, hv1, hv2, hv3, hv4] at h; exact h)
        | (rw [Fin.sum_univ_five, hv0, hv1, hv2, hv3, hv4] at h; simp only [Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul, Pi.zero_apply] at h; linear_combination h)
        | (simp [Fin.sum_univ_five, hv0, hv1, hv2, hv3, hv4] at h; linear_combination h)
    obtain ⟨a0, a1, a2, a3, a4⟩ := H (g 0) (g 1) (g 2) (g 3) (g 4) hg'
    exact fin5_cases (fun k => g k = 0) a0 a1 a2 a3 a4
  have hspan : Submodule.span ℝ (Set.range vec) ≤ W := by
    rw [Submodule.span_le]
    rintro x ⟨k, rfl⟩
    exact hmem k
  have e1 : Module.finrank ℝ (Submodule.span ℝ (Set.range vec)) = 5 := by
    first
      | exact (finrank_span_eq_card hli).trans (Fintype.card_fin 5)
      | simpa using finrank_span_eq_card hli
      | (have h := linearIndependent_iff_card_eq_finrank_span.mp hli; simpa [Set.finrank] using h.symm)
  have e2 : Module.finrank ℝ (Submodule.span ℝ (Set.range vec)) ≤ Module.finrank ℝ W := by
    first
      | exact Submodule.finrank_mono hspan
      | exact Submodule.finrank_le_finrank_of_le hspan
      | exact LinearMap.finrank_le_finrank_of_injective (Submodule.inclusion_injective hspan)
  first
    | exact le_of_eq_of_le e1.symm e2
    | omega

set_option maxHeartbeats 1000000 in
theorem normalized (h610 : Blueprint12.C6_10) (h69 : Blueprint12.C6_9)
    (h23 : Blueprint12.C2_3) (h64 : Blueprint12.C6_4) (h68 : Blueprint12.C6_8)
    {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hK : K1Setting A) (hSh : ShapeAlpha3 A)
    (i2 i3 i4 : Fin s) (a v p r σ : ℝ) (hL : Letters A i2 i3 i4 a 1 v p r σ)
    (hex : ∃ i : Fin s, tau A i = 0 ∧ Spec12.nodes A i ≠ 0 ∧ Spec12.nodes A i ≠ 1 ∧
      Spec12.nodes A i ≠ 2) :
    5 ≤ Module.finrank ℝ (Blueprint12.D A 5) := by
  classical
  have hE : Spec12.Explicit A := hK.expl
  have hs5 : 5 ≤ s := hK.rows.1
  have h2 : (i2 : ℕ) = 1 := hL.h2
  have h3 : (i3 : ℕ) = 2 := hL.h3
  have h4 : (i4 : ℕ) = 3 := hL.h4
  obtain ⟨i5, hi5⟩ : ∃ i5 : Fin s, (i5 : ℕ) = 4 := ⟨⟨4, by omega⟩, rfl⟩
  obtain ⟨Y, hYdef⟩ : ∃ Y : Fin s → ℝ, Y = a • eta A := ⟨_, rfl⟩
  have hYi : ∀ i : Fin s, Y i = a * eta A i := fun i =>
    (congrFun hYdef i).trans (smul_fun_apply a (eta A) i)
  obtain ⟨_, _, _, _, ⟨_, hi2T, hTa⟩, _⟩ := h64 s A hK i2 i3 i4 a 1 v p r σ hL
  obtain ⟨_, ⟨htauT, hYdata⟩, _⟩ := h68 s A hK hSh i2 i3 i4 a 1 v p r σ hL
  obtain ⟨_, hY2, hY3, hY4⟩ := hYdata Y hYdef
  obtain ⟨hv2, hTL, hσ4, _, _, _, _, _, hU34⟩ :=
    h610 s A hK hSh i2 i3 i4 a 1 v p r σ hL rfl i5 hi5
  obtain ⟨hA0, ⟨_, _, hDE, hAD, _⟩, _, ⟨_, _, hD2, _⟩, ⟨_, hDmono, hpow, _, hDleE⟩⟩ :=
    h23 s A
  have hSh2 : ∃ j3 j4 : Fin s, (j3 : ℕ) = 2 ∧ (j4 : ℕ) = 3 ∧ A j4 j3 ≠ 0 ∧ tau A j3 = 0 ∧
      tau A j4 = 0 := hSh
  obtain ⟨j3, j4, hj3, hj4, _, hτj3, hτj4⟩ := hSh2
  have e3 : j3 = i3 := Fin.ext (by omega)
  have e4 : j4 = i4 := Fin.ext (by omega)
  have hτ3 : tau A i3 = 0 := by rw [← e3]; exact hτj3
  have hτ4 : tau A i4 = 0 := by rw [← e4]; exact hτj4
  have hτ2ne : tau A i2 ≠ 0 := (mem_T_iff A i2).mp hi2T
  have hc3 : Spec12.nodes A i3 = 1 := hL.hu.symm
  have hc4 : Spec12.nodes A i4 = 2 := hL.hv.symm.trans hv2
  have hA43 : A i4 i3 = 4 := hL.hs.symm.trans hσ4
  have hY3' : Y i3 = 1 / 2 := by rw [hY3]; norm_num
  have hY4' : Y i4 = -2 := by rw [hY4, hv2]; norm_num
  have hY3ne : Y i3 ≠ 0 := by rw [hY3']; norm_num
  have hO2 : oneT A i2 = 1 := oneT_in A i2 hτ2ne
  have hτD : tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have hOeq : oneT A = (tau A i2)⁻¹ • tau A := by
    funext i
    have e1 : ((tau A i2)⁻¹ • tau A) i = (tau A i2)⁻¹ * tau A i := smul_fun_apply _ _ i
    have e2 : tau A i = tau A i2 * oneT A i := htauT i
    first
      | (rw [e1, e2, ← mul_assoc, inv_mul_cancel₀ hτ2ne, one_mul])
      | (rw [e1, e2]; field_simp)
      | (rw [e1, e2]; field_simp; ring)
  have hOD : oneT A ∈ Blueprint12.D A 2 := by
    rw [hOeq]
    exact Submodule.smul_mem _ _ hτD
  have hηD : eta A ∈ Blueprint12.D A (2 + 1) := hAD 2 (oneT A) hOD
  have hYD : Y ∈ Blueprint12.D A (2 + 1) := by
    rw [hYdef]
    exact Submodule.smul_mem _ _ hηD
  have hcE : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    have h := hpow 1 1 (le_refl 1)
    have e : Spec12.nodes A ^ 1 = Spec12.nodes A := by
      first
        | exact pow_one _
        | (funext i; simp)
    rw [e] at h
    exact h
  have hYcD : Y * Spec12.nodes A ∈ Blueprint12.D A (2 + 1 + 1) :=
    hDE (2 + 1) 1 Y (Spec12.nodes A) hYD hcE
  have hYccD : Y * Spec12.nodes A * Spec12.nodes A ∈ Blueprint12.D A (2 + 1 + 1 + 1) :=
    hDE (2 + 1 + 1) 1 (Y * Spec12.nodes A) (Spec12.nodes A) hYcD hcE
  have m5a : Blueprint12.D A 2 ≤ Blueprint12.D A 5 := hDmono 2 5 (by norm_num)
  have m5b : Blueprint12.D A (2 + 1) ≤ Blueprint12.D A 5 := hDmono (2 + 1) 5 (by norm_num)
  have m5c : Blueprint12.D A (2 + 1 + 1) ≤ Blueprint12.D A 5 :=
    hDmono (2 + 1 + 1) 5 (by norm_num)
  have m5d : Blueprint12.D A (2 + 1 + 1 + 1) ≤ Blueprint12.D A 5 :=
    hDmono (2 + 1 + 1 + 1) 5 (by norm_num)
  have hO5 : oneT A ∈ Blueprint12.D A 5 := m5a hOD
  have hY5m : Y ∈ Blueprint12.D A 5 := m5b hYD
  have hYc5 : Y * Spec12.nodes A ∈ Blueprint12.D A 5 := m5c hYcD
  have hYcc5 : Y * Spec12.nodes A * Spec12.nodes A ∈ Blueprint12.D A 5 := m5d hYccD
  have hzero : ∀ (F : Fin s → ℝ), F ∈ Blueprint12.D A 5 →
      ∀ j : Fin s, (j : ℕ) = 0 → F j = 0 := by
    intro F hF j hj
    exact (hA0 hE j hj).2.2 5 F hF
  have hfirst : ∃ f : Fin s,
      (tau A f = 0 ∧ Spec12.nodes A f ≠ 0 ∧ Spec12.nodes A f ≠ 1 ∧ Spec12.nodes A f ≠ 2) ∧
      ∀ j : Fin s, j < f →
        ¬ (tau A j = 0 ∧ Spec12.nodes A j ≠ 0 ∧ Spec12.nodes A j ≠ 1 ∧
          Spec12.nodes A j ≠ 2) :=
    exists_first (fun i : Fin s => tau A i = 0 ∧ Spec12.nodes A i ≠ 0 ∧
      Spec12.nodes A i ≠ 1 ∧ Spec12.nodes A i ≠ 2) hex
  obtain ⟨f, ⟨hτf, hf0, hf1, hf2⟩, hfmin⟩ := hfirst
  have hmin : ∀ j : Fin s, j < f → tau A j = 0 →
      Spec12.nodes A j = 0 ∨ Spec12.nodes A j = 1 ∨ Spec12.nodes A j = 2 := by
    intro j hj hτj
    by_cases c0 : Spec12.nodes A j = 0
    · exact Or.inl c0
    · by_cases c1 : Spec12.nodes A j = 1
      · exact Or.inr (Or.inl c1)
      · by_cases c2 : Spec12.nodes A j = 2
        · exact Or.inr (Or.inr c2)
        · exact False.elim ((hfmin j hj) ⟨hτj, c0, c1, c2⟩)
  have hcomb := comb_zero A hE f hmin
  have hepsf : eps A f = 1 := eps_off A f hτf
  obtain ⟨U1, U2, _, _⟩ := h69 s A hK hSh i2 i3 i4 a 1 v p r σ hL Y hYdef f
  have U4 := (hU34 Y hYdef f).2
  have hYf : Y f ≠ 0 :=
    key_real (Spec12.nodes A f) (Y f) (eps A f) _ _ _ hepsf U1 U2 U4 hcomb hf0 hf2
  rcases hTL with hTw | hLk
  · have hTw' : tau A i5 = 0 ∧ Spec12.nodes A i5 = 2 ∧
        ∃ ψ : ℝ, ψ ≠ -2 ∧ a * eta A i5 = ψ ∧
          A i5 i2 = ψ / a ∧ A i5 i3 = 4 / 3 * (1 - ψ) ∧ A i5 i4 = (ψ + 2) / 6 := hTw
    obtain ⟨_, hc5, ψ, hψ, hYψ, _, hr3, hr4⟩ := hTw'
    have hY5 : Y i5 = ψ := (hYi i5).trans hYψ
    have hF0 : ∀ j : Fin s, (j : ℕ) = 0 → (Y * Spec12.nodes A) j = 0 := hzero _ hYc5
    have hrow2 := mulVec_row_mul A hE i2 i2 i3 i4 h2 h3 h4 (by omega) Y (Spec12.nodes A) hF0
    have hrow4 := mulVec_row_mul A hE i4 i2 i3 i4 h2 h3 h4 (by omega) Y (Spec12.nodes A) hF0
    have hrow5 := mulVec_row_mul A hE i5 i2 i3 i4 h2 h3 h4 (by omega) Y (Spec12.nodes A) hF0
    have hW2 : Matrix.mulVec A (Y * Spec12.nodes A) i2 = 0 := by
      rw [hrow2, hE i2 i2 (le_refl _), hE i2 i3 (fin_le i2 i3 (by omega)),
        hE i2 i4 (fin_le i2 i4 (by omega))]
      ring
    have hW4 : Matrix.mulVec A (Y * Spec12.nodes A) i4 = 2 := by
      rw [hrow4, hY2, hY3', hc3, hA43, hE i4 i4 (le_refl _)]
      ring
    have hW5 : Matrix.mulVec A (Y * Spec12.nodes A) i5 = -(4 * ψ + 2) / 3 := by
      rw [hrow5, hY2, hY3', hc3, hY4', hc4, hr3, hr4]
      ring
    have hdet : Y i4 * Matrix.mulVec A (Y * Spec12.nodes A) i5
        - Matrix.mulVec A (Y * Spec12.nodes A) i4 * Y i5 ≠ 0 := by
      rw [hY4', hW5, hW4, hY5]
      intro h
      apply hψ
      linear_combination (3 / 2) * h
    have hw5 : Matrix.mulVec A (Y * Spec12.nodes A) ∈ Blueprint12.D A 5 :=
      m5d (hAD (2 + 1 + 1) (Y * Spec12.nodes A) hYcD)
    refine five_le_finrank (Blueprint12.D A 5) (oneT A) Y (Spec12.nodes A)
      (Matrix.mulVec A (Y * Spec12.nodes A)) hO5 hY5m hYc5 hYcc5 hw5 ?_
    intro g0 g1 g2 g3 g4 hg
    exact indep_real hO2 hY2 hW2 hY3ne hc3 hc4 hc5 hdet hYf hf1 hf2
      (hg i2) (hg i3) (hg i4) (hg i5) (hg f)
  · have hLk' : i5 ∈ Blueprint12.T A ∧ a = 2 ∧
        ∃ ξ : ℝ, ξ ≠ 0 ∧ A i5 i2 = 3 * ξ ∧ A i5 i3 = -8 * ξ ∧ A i5 i4 = ξ ∧
          a * eta A i5 = 6 * ξ := hLk
    obtain ⟨h5T, ha2, ξ, hξ, _, _, _, hYξ⟩ := hLk'
    have hY5 : Y i5 = 6 * ξ := (hYi i5).trans hYξ
    have hc5 : Spec12.nodes A i5 = 2 := (hTa i5 h5T).trans ha2
    have hW2 : (oneT A * Y) i2 = 0 := by
      rw [mul_fun_apply, hY2, mul_zero]
    have hW4 : (oneT A * Y) i4 = 0 := by
      rw [mul_fun_apply, oneT_off A i4 hτ4, zero_mul]
    have hW5 : (oneT A * Y) i5 = 6 * ξ := by
      rw [mul_fun_apply, oneT_in A i5 ((mem_T_iff A i5).mp h5T), hY5, one_mul]
    have hdet : Y i4 * (oneT A * Y) i5 - (oneT A * Y) i4 * Y i5 ≠ 0 := by
      rw [hY4', hW5, hW4, hY5]
      intro h
      apply hξ
      linear_combination (-1 / 12) * h
    have hw5 : oneT A * Y ∈ Blueprint12.D A 5 :=
      hDmono (2 + (2 + 1)) 5 (by norm_num)
        (hDE 2 (2 + 1) (oneT A) Y hOD (hDleE (2 + 1) hYD))
    refine five_le_finrank (Blueprint12.D A 5) (oneT A) Y (Spec12.nodes A)
      (oneT A * Y) hO5 hY5m hYc5 hYcc5 hw5 ?_
    intro g0 g1 g2 g3 g4 hg
    exact indep_real hO2 hY2 hW2 hY3ne hc3 hc4 hc5 hdet hYf hf1 hf2
      (hg i2) (hg i3) (hg i4) (hg i5) (hg f)

theorem main : Blueprint12.C6_2 → Blueprint12.C6_10 → Blueprint12.C6_9 → Blueprint12.C2_3 → Blueprint12.C6_4 → Blueprint12.C6_8 → Blueprint12.C6_11 := by
  intro h62 h610 h69 h23 h64 h68
  intro s A hK hSh i2 i3 i4 a u v p r σ hL hex
  have hu : u ≠ 0 := (h68 s A hK hSh i2 i3 i4 a u v p r σ hL).1.2.1
  obtain ⟨hD, _, hnodes, htau, _, _, _, _, hKiff, _, _, _, hShiff⟩ := h62 s A u hu
  have hK' : K1Setting (u⁻¹ • A) := hKiff.mpr hK
  have hSh' : ShapeAlpha3 (u⁻¹ • A) := hShiff.mpr hSh
  have hL' : Letters (u⁻¹ • A) i2 i3 i4 (a / u) 1 (v / u) (p / u) (r / u) (σ / u) := by
    refine ⟨hL.h2, hL.h3, hL.h4, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [hnodes i2, ← hL.ha]
    · rw [hnodes i3, ← hL.hu]
      exact (div_self hu).symm
    · rw [hnodes i4, ← hL.hv]
    · rw [smul_entry, ← hL.hp]
      ring
    · rw [smul_entry, ← hL.hr]
      ring
    · rw [smul_entry, ← hL.hs]
      ring
  obtain ⟨i, hτi, hi0, hiu, hi2u⟩ := hex
  have hex' : ∃ i : Fin s, tau (u⁻¹ • A) i = 0 ∧ Spec12.nodes (u⁻¹ • A) i ≠ 0 ∧
      Spec12.nodes (u⁻¹ • A) i ≠ 1 ∧ Spec12.nodes (u⁻¹ • A) i ≠ 2 := by
    refine ⟨i, ?_, ?_, ?_, ?_⟩
    · rw [htau i, hτi, zero_div]
    · rw [hnodes i]
      exact div_ne_zero hi0 hu
    · rw [hnodes i]
      intro h
      apply hiu
      have h' := (div_eq_iff hu).mp h
      linarith
    · rw [hnodes i]
      intro h
      apply hi2u
      have h' := (div_eq_iff hu).mp h
      linarith
  have hfin := normalized h610 h69 h23 h64 h68 (u⁻¹ • A) hK' hSh' i2 i3 i4
    (a / u) (v / u) (p / u) (r / u) (σ / u) hL' hex'
  have e : Module.finrank ℝ (Blueprint12.D (u⁻¹ • A) 5)
      = Module.finrank ℝ (Blueprint12.D A 5) := by rw [hD 5]
  first
    | exact le_of_le_of_eq hfin e
    | omega
-- END of the proposed text

end T12_6_11
