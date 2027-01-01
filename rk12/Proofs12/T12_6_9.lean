/-
Task T12-6.9 (track 12): the row system of shape (alpha 3)
Claim: Blueprint12.C6_9   using T12-6.4, T12-6.8
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6

set_option autoImplicit false

namespace T12_6_9

-- BEGIN of the proposed text
theorem mulVec_sum {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A w i = ∑ j : Fin s, A i j * w j := by
  first
    | rfl
    | simp [Matrix.mulVec, dotProduct]

theorem eta_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.eta A i = ∑ j : Fin s, A i j * Blueprint12.oneT A j := by
  first
    | rfl
    | exact mulVec_sum A (Blueprint12.oneT A) i
    | simp [Blueprint12.eta, Matrix.mulVec, dotProduct]

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      (∑ j : Fin s, A i j * Spec12.nodes A j) - 1 / 2 * Spec12.nodes A i ^ 2 := by
  first
    | rfl
    | (simp [Blueprint12.tau, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.tau, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.tau, Matrix.mulVec, dotProduct]; ring)

theorem d3_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 3 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) - 1 / 3 * Spec12.nodes A i ^ 3 := by
  first
    | rfl
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem d4_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 4 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) - 1 / 4 * Spec12.nodes A i ^ 4 := by
  first
    | rfl
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem oneT_of_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s)
    (h : j ∈ Blueprint12.T A) : Blueprint12.oneT A j = 1 := by
  show Set.indicator (Blueprint12.T A) (fun _ => (1 : ℝ)) j = 1
  first
    | exact Set.indicator_of_mem h (fun _ => (1 : ℝ))
    | simp [Set.indicator, h]

theorem oneT_of_not_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s)
    (h : j ∉ Blueprint12.T A) : Blueprint12.oneT A j = 0 := by
  show Set.indicator (Blueprint12.T A) (fun _ => (1 : ℝ)) j = 0
  first
    | exact Set.indicator_of_notMem h (fun _ => (1 : ℝ))
    | exact Set.indicator_of_not_mem h (fun _ => (1 : ℝ))
    | simp [Set.indicator, h]

theorem eps_of_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s)
    (h : j ∈ Blueprint12.T A) : Blueprint12.eps A j = 0 := by
  have h' : j ∉ (Blueprint12.T A)ᶜ := by
    first
      | exact fun hc => hc h
      | simp [h]
  show Set.indicator ((Blueprint12.T A)ᶜ) (fun _ => (1 : ℝ)) j = 0
  first
    | exact Set.indicator_of_notMem h' (fun _ => (1 : ℝ))
    | exact Set.indicator_of_not_mem h' (fun _ => (1 : ℝ))
    | simp [Set.indicator, h]

theorem eps_of_not_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : Fin s)
    (h : j ∉ Blueprint12.T A) : Blueprint12.eps A j = 1 := by
  have h' : j ∈ (Blueprint12.T A)ᶜ := by
    first
      | exact h
      | simpa using h
  show Set.indicator ((Blueprint12.T A)ᶜ) (fun _ => (1 : ℝ)) j = 1
  first
    | exact Set.indicator_of_mem h' (fun _ => (1 : ℝ))
    | simp [Set.indicator, h]

theorem tau_of_not_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : i ∉ Blueprint12.T A) : Blueprint12.tau A i = 0 := by
  by_contra hne
  have hmem : i ∈ Blueprint12.T A := by
    first
      | exact hne
      | (show Blueprint12.tau A i ≠ 0; exact hne)
      | simpa [Blueprint12.T] using hne
  exact h hmem

theorem split_gen {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (g : Fin s → ℝ) (c0 : ℝ)
    (hg : ∀ j : Fin s, j ∈ Blueprint12.T A → g j = c0) (i : Fin s) :
    (∑ j : Fin s, A i j * g j) =
      c0 * Blueprint12.eta A i + ∑ j : Fin s, A i j * (Blueprint12.eps A j * g j) := by
  have heta : Blueprint12.eta A i = ∑ j : Fin s, A i j * Blueprint12.oneT A j :=
    eta_apply A i
  have h1 : ∀ j : Fin s, A i j * g j =
      c0 * (A i j * Blueprint12.oneT A j) + A i j * (Blueprint12.eps A j * g j) := by
    intro j
    by_cases hj : j ∈ Blueprint12.T A
    · rw [oneT_of_mem A j hj, eps_of_mem A j hj, hg j hj]
      ring
    · rw [oneT_of_not_mem A j hj, eps_of_not_mem A j hj]
      ring
  rw [heta, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl (fun j _ => h1 j)

theorem split_one {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (a : ℝ)
    (hTa : ∀ i : Fin s, i ∈ Blueprint12.T A → Spec12.nodes A i = a) (i : Fin s) :
    (∑ j : Fin s, A i j * Spec12.nodes A j) =
      a * Blueprint12.eta A i +
        ∑ j : Fin s, A i j * (Blueprint12.eps A j * Spec12.nodes A j) :=
  split_gen A (Spec12.nodes A) a hTa i

theorem split_pow {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (a : ℝ)
    (hTa : ∀ i : Fin s, i ∈ Blueprint12.T A → Spec12.nodes A i = a) (k : ℕ) (i : Fin s) :
    (∑ j : Fin s, A i j * Spec12.nodes A j ^ k) =
      a ^ k * Blueprint12.eta A i +
        ∑ j : Fin s, A i j * (Blueprint12.eps A j * Spec12.nodes A j ^ k) :=
  split_gen A (fun j => Spec12.nodes A j ^ k) (a ^ k)
    (fun j hj => by
      show Spec12.nodes A j ^ k = a ^ k
      rw [hTa j hj]) i

theorem mulVec_q {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (a : ℝ) (Y : Fin s → ℝ)
    (hq : ∀ i : Fin s, Blueprint12.q A i = -(1 / 2) * a * Y i) (i : Fin s) :
    Matrix.mulVec A (Blueprint12.q A) i = -(1 / 2) * a * Matrix.mulVec A Y i := by
  rw [mulVec_sum A (Blueprint12.q A) i, mulVec_sum A Y i, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [hq j]
  ring

theorem alg_R3 (a u y : ℝ) (ha : a ≠ 0) :
    (4 * u - 6 * a) / (3 * a) * (-(1 / 2) * a * y) = (a - 2 / 3 * u) * y := by
  have ha' : a * a⁻¹ = 1 := mul_inv_cancel₀ ha
  first
    | linear_combination ((a - 2 / 3 * u) * y) * ha'
    | (field_simp; ring)
    | (field_simp; done)

theorem alg_D4 (a u v y W : ℝ) (ha : a ≠ 0) :
    (u ^ 2 - 2 * a ^ 2) / a * (-(1 / 2) * a * y) + (v - u) / a * (-(1 / 2) * a * W) =
      -(1 / 2) * (u ^ 2 - 2 * a ^ 2) * y - 1 / 2 * (v - u) * W := by
  have ha' : a * a⁻¹ = 1 := mul_inv_cancel₀ ha
  first
    | linear_combination (-(1 / 2) * (u ^ 2 - 2 * a ^ 2) * y - 1 / 2 * (v - u) * W) * ha'
    | (field_simp; ring)
    | (field_simp; done)

theorem alg_U3 (a u v c y W Q AQ : ℝ) (ha : a ≠ 0) (hu : u ≠ 0)
    (r4 : (c - u) * Q = (3 * u - 2 * v) / u * AQ)
    (hQ : Q = -(1 / 2) * a * y) (hAQ : AQ = -(1 / 2) * a * W) :
    u * (c - u) * y = (3 * u - 2 * v) * W := by
  have hu' : u * u⁻¹ = 1 := mul_inv_cancel₀ hu
  have hna : (-(1 / 2) * a : ℝ) ≠ 0 := mul_ne_zero (by norm_num) ha
  have h3 : (-(1 / 2) * a) * (u * (c - u) * y) =
      (-(1 / 2) * a) * ((3 * u - 2 * v) * W) := by
    linear_combination u * r4 + ((3 * u - 2 * v) * AQ) * hu' - (u * (c - u)) * hQ +
      (3 * u - 2 * v) * hAQ
  exact mul_left_cancel₀ hna h3

theorem pure_alg (a u v c e t y η W Q AQ S1 S1' S2 S2' S3 S3' d3 d4 : ℝ)
    (ha : a ≠ 0) (hu : u ≠ 0)
    (hy : y = a * η)
    (f1 : S1 = a * η + S1')
    (f2 : S2 = a ^ 2 * η + S2')
    (f3 : S3 = a ^ 3 * η + S3')
    (t1 : t = S1 - 1 / 2 * c ^ 2)
    (t3 : d3 = S2 - 1 / 3 * c ^ 3)
    (t4 : d4 = S3 - 1 / 4 * c ^ 4)
    (r3 : d3 = 2 / 3 * a * t + (4 * u - 6 * a) / (3 * a) * Q)
    (r4 : (c - u) * Q = (3 * u - 2 * v) / u * AQ)
    (r5 : d4 = 1 / 2 * a ^ 2 * t + (u ^ 2 - 2 * a ^ 2) / a * Q + (v - u) / a * AQ)
    (hQ : Q = -(1 / 2) * a * y)
    (hAQ : AQ = -(1 / 2) * a * W)
    (hcase : (e = 0 ∧ c = a ∧ t = -(1 / 2) * a ^ 2) ∨ (e = 1 ∧ t = 0)) :
    (y + S1' = 1 / 2 * e * c ^ 2) ∧
    (2 / 3 * u * y + S2' = 1 / 3 * e * c ^ 3) ∧
    (u * (c - u) * y = (3 * u - 2 * v) * W) ∧
    (1 / 2 * u ^ 2 * y + 1 / 2 * (v - u) * W + S3' = 1 / 4 * e * c ^ 4) := by
  have R3' : d3 = 2 / 3 * a * t + (a - 2 / 3 * u) * y := by
    linear_combination r3 + ((4 * u - 6 * a) / (3 * a)) * hQ + alg_R3 a u y ha
  have R5' : d4 = 1 / 2 * a ^ 2 * t +
      (-(1 / 2) * (u ^ 2 - 2 * a ^ 2) * y - 1 / 2 * (v - u) * W) := by
    linear_combination r5 + ((u ^ 2 - 2 * a ^ 2) / a) * hQ + ((v - u) / a) * hAQ +
      alg_D4 a u v y W ha
  have M1 : y + S1' = t + 1 / 2 * c ^ 2 := by
    linear_combination hy - f1 - t1
  have M2 : 2 / 3 * u * y + S2' = 2 / 3 * a * t + 1 / 3 * c ^ 3 := by
    linear_combination -f2 - t3 + R3' + a * hy
  have M4 : 1 / 2 * u ^ 2 * y + 1 / 2 * (v - u) * W + S3' =
      1 / 2 * a ^ 2 * t + 1 / 4 * c ^ 4 := by
    linear_combination -f3 - t4 + R5' + a ^ 2 * hy
  have U3 : u * (c - u) * y = (3 * u - 2 * v) * W :=
    alg_U3 a u v c y W Q AQ ha hu r4 hQ hAQ
  rcases hcase with ⟨he, hc, ht⟩ | ⟨he, ht⟩
  · refine ⟨?_, ?_, U3, ?_⟩
    · first
        | linear_combination M1 + ht + (1 / 2) * (c + a) * hc - (1 / 2) * c ^ 2 * he
        | (rw [M1, he, hc, ht]; ring)
    · first
        | linear_combination M2 + (2 / 3 * a) * ht +
            (1 / 3) * (c ^ 2 + c * a + a ^ 2) * hc - (1 / 3) * c ^ 3 * he
        | (rw [M2, he, hc, ht]; ring)
    · first
        | linear_combination M4 + (1 / 2 * a ^ 2) * ht +
            (1 / 4) * (c ^ 3 + c ^ 2 * a + c * a ^ 2 + a ^ 3) * hc - (1 / 4) * c ^ 4 * he
        | (rw [M4, he, hc, ht]; ring)
  · refine ⟨?_, ?_, U3, ?_⟩
    · first
        | linear_combination M1 + ht - (1 / 2) * c ^ 2 * he
        | (rw [M1, he, ht]; ring)
    · first
        | linear_combination M2 + (2 / 3 * a) * ht - (1 / 3) * c ^ 3 * he
        | (rw [M2, he, ht]; ring)
    · first
        | linear_combination M4 + (1 / 2 * a ^ 2) * ht - (1 / 4) * c ^ 4 * he
        | (rw [M4, he, ht]; ring)

theorem core {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i2 : Fin s) (a u v : ℝ)
    (ha : a ≠ 0) (hu : u ≠ 0)
    (hTa : ∀ i : Fin s, i ∈ Blueprint12.T A → Spec12.nodes A i = a)
    (htau2 : Blueprint12.tau A i2 = -(1 / 2) * a ^ 2)
    (htauT : ∀ i : Fin s,
      Blueprint12.tau A i = Blueprint12.tau A i2 * Blueprint12.oneT A i)
    (Y : Fin s → ℝ) (hY : Y = a • Blueprint12.eta A)
    (hq : ∀ i : Fin s, Blueprint12.q A i = -(1 / 2) * a * Y i)
    (i : Fin s)
    (r3 : Blueprint12.d A 3 i =
      2 / 3 * a * Blueprint12.tau A i + (4 * u - 6 * a) / (3 * a) * Blueprint12.q A i)
    (r4 : (Spec12.nodes A i - u) * Blueprint12.q A i =
      (3 * u - 2 * v) / u * Matrix.mulVec A (Blueprint12.q A) i)
    (r5 : Blueprint12.d A 4 i =
      1 / 2 * a ^ 2 * Blueprint12.tau A i + (u ^ 2 - 2 * a ^ 2) / a * Blueprint12.q A i +
        (v - u) / a * Matrix.mulVec A (Blueprint12.q A) i) :
    (Y i + (∑ j : Fin s, A i j * (Blueprint12.eps A j * Spec12.nodes A j)) =
        1 / 2 * Blueprint12.eps A i * Spec12.nodes A i ^ 2) ∧
    (2 / 3 * u * Y i + (∑ j : Fin s, A i j * (Blueprint12.eps A j * Spec12.nodes A j ^ 2)) =
        1 / 3 * Blueprint12.eps A i * Spec12.nodes A i ^ 3) ∧
    (u * (Spec12.nodes A i - u) * Y i = (3 * u - 2 * v) * Matrix.mulVec A Y i) ∧
    (1 / 2 * u ^ 2 * Y i + 1 / 2 * (v - u) * Matrix.mulVec A Y i +
        (∑ j : Fin s, A i j * (Blueprint12.eps A j * Spec12.nodes A j ^ 3)) =
      1 / 4 * Blueprint12.eps A i * Spec12.nodes A i ^ 4) := by
  have hy : Y i = a * Blueprint12.eta A i := by
    first
      | exact congrFun hY i
      | (subst hY; rfl)
      | simp [hY]
  have f1 := split_one A a hTa i
  have f2 := split_pow A a hTa 2 i
  have f3 := split_pow A a hTa 3 i
  have t1 := tau_apply A i
  have t3 := d3_apply A i
  have t4 := d4_apply A i
  have hAQ := mulVec_q A a Y hq i
  have hcase : (Blueprint12.eps A i = 0 ∧ Spec12.nodes A i = a ∧
        Blueprint12.tau A i = -(1 / 2) * a ^ 2) ∨
      (Blueprint12.eps A i = 1 ∧ Blueprint12.tau A i = 0) := by
    by_cases hi : i ∈ Blueprint12.T A
    · left
      refine ⟨eps_of_mem A i hi, hTa i hi, ?_⟩
      have h1 := htauT i
      rw [oneT_of_mem A i hi, htau2] at h1
      first
        | linarith
        | (rw [h1, mul_one])
    · right
      exact ⟨eps_of_not_mem A i hi, tau_of_not_mem A i hi⟩
  exact pure_alg a u v (Spec12.nodes A i) (Blueprint12.eps A i) (Blueprint12.tau A i)
    (Y i) (Blueprint12.eta A i) (Matrix.mulVec A Y i) (Blueprint12.q A i)
    (Matrix.mulVec A (Blueprint12.q A) i) _ _ _ _ _ _ _ _
    ha hu hy f1 f2 f3 t1 t3 t4 r3 r4 r5 (hq i) hAQ hcase

theorem main : Blueprint12.C6_4 → Blueprint12.C6_8 → Blueprint12.C6_9 := by
  intro h4 h8
  unfold Blueprint12.C6_9
  unfold Blueprint12.C6_4 at h4
  unfold Blueprint12.C6_8 at h8
  intro s A hK hS i2 i3 i4 a u v p r σ hL Y hY i
  obtain ⟨_, _, _, _, ⟨ha, _, hTa⟩, htable, _, _⟩ :=
    h4 s A hK i2 i3 i4 a u v p r σ hL
  obtain ⟨⟨_, hu, _, _, _, _⟩, ⟨htauT, hYall⟩, hc⟩ :=
    h8 s A hK hS i2 i3 i4 a u v p r σ hL
  obtain ⟨hq, _, _, _⟩ := hYall Y hY
  obtain ⟨r3, r4, r5⟩ := hc i
  exact core A i2 a u v ha hu hTa htable.1 htauT Y hY hq i r3 r4 r5
-- END of the proposed text

end T12_6_9
