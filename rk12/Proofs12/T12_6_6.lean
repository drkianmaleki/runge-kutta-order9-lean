/-
Task T12-6.6 (track 12): shape (alpha 1) is impossible
Claim: Blueprint12.C6_6   using T12-6.2, T12-6.4, T12-2.3, T12-3.8, T12-6.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_6_6

-- BEGIN of the proposed text
open Blueprint12

lemma k66_row5 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 i2 i3 i4 i5 : Fin s) (h1 : (i1:ℕ) = 0) (h2 : (i2:ℕ) = 1) (h3 : (i3:ℕ) = 2)
    (h4 : (i4:ℕ) = 3) (h5 : (i5:ℕ) = 4) (f : Fin s → ℝ) :
    Matrix.mulVec A f i5 =
      A i5 i1 * f i1 + A i5 i2 * f i2 + A i5 i3 * f i3 + A i5 i4 * f i4 := by
  have h12 : i1 ≠ i2 := fun h => by rw [h] at h1; omega
  have h13 : i1 ≠ i3 := fun h => by rw [h] at h1; omega
  have h14 : i1 ≠ i4 := fun h => by rw [h] at h1; omega
  have h23 : i2 ≠ i3 := fun h => by rw [h] at h2; omega
  have h24 : i2 ≠ i4 := fun h => by rw [h] at h2; omega
  have h34 : i3 ≠ i4 := fun h => by rw [h] at h3; omega
  have hsub : ∑ j ∈ ({i1, i2, i3, i4} : Finset (Fin s)), A i5 j * f j
      = ∑ j, A i5 j * f j := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro j _ hj
    have hj4 : 4 ≤ (j:ℕ) := by
      by_contra hlt
      apply hj
      simp only [Finset.mem_insert, Finset.mem_singleton]
      have hc : (j:ℕ) = 0 ∨ (j:ℕ) = 1 ∨ (j:ℕ) = 2 ∨ (j:ℕ) = 3 := by omega
      rcases hc with hc | hc | hc | hc
      · exact Or.inl (Fin.ext (by omega))
      · exact Or.inr (Or.inl (Fin.ext (by omega)))
      · exact Or.inr (Or.inr (Or.inl (Fin.ext (by omega))))
      · exact Or.inr (Or.inr (Or.inr (Fin.ext (by omega))))
    rw [hE i5 j (Fin.le_def.mpr (by omega)), zero_mul]
  have hm : Matrix.mulVec A f i5 = ∑ j, A i5 j * f j := by
    first | rfl | simp [Matrix.mulVec, dotProduct]
  rw [hm, ← hsub, Finset.sum_insert, Finset.sum_insert, Finset.sum_insert,
    Finset.sum_singleton]
  · ring
  all_goals simp [h12, h13, h14, h23, h24, h34]

lemma k66_row_ext {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i k j0 : Fin s)
    (h0 : (j0:ℕ) = 0) (hn : Spec12.nodes A i = Spec12.nodes A k)
    (h : ∀ j : Fin s, (j:ℕ) ≠ 0 → A i j = A k j) : A i = A k := by
  funext j
  by_cases hj : (j:ℕ) = 0
  · have hj0 : j = j0 := Fin.ext (by omega)
    rw [hj0]
    have e1 : Spec12.nodes A i = A i j0 + ∑ x ∈ Finset.univ.erase j0, A i x :=
      (Finset.add_sum_erase Finset.univ (fun x => A i x) (Finset.mem_univ j0)).symm
    have e2 : Spec12.nodes A k = A k j0 + ∑ x ∈ Finset.univ.erase j0, A k x :=
      (Finset.add_sum_erase Finset.univ (fun x => A k x) (Finset.mem_univ j0)).symm
    have e3 : ∑ x ∈ Finset.univ.erase j0, A i x = ∑ x ∈ Finset.univ.erase j0, A k x := by
      apply Finset.sum_congr rfl
      intro x hx
      apply h
      intro hx0
      exact (Finset.ne_of_mem_erase hx) (Fin.ext (by omega))
    linarith
  · exact h j hj

lemma k66_row5_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 i2 i3 i4 i5 k : Fin s) (h1 : (i1:ℕ) = 0) (h2 : (i2:ℕ) = 1) (h3 : (i3:ℕ) = 2)
    (h4 : (i4:ℕ) = 3) (h5 : (i5:ℕ) = 4) (hk : (k:ℕ) ≤ 4)
    (hn : Spec12.nodes A i5 = Spec12.nodes A k)
    (e2 : A i5 i2 = A k i2) (e3 : A i5 i3 = A k i3) (e4 : A i5 i4 = A k i4) :
    A i5 = A k := by
  apply k66_row_ext A i5 k i1 h1 hn
  intro j hj
  by_cases c2 : (j:ℕ) = 1
  · rw [show j = i2 from Fin.ext (by omega)]; exact e2
  by_cases c3 : (j:ℕ) = 2
  · rw [show j = i3 from Fin.ext (by omega)]; exact e3
  by_cases c4 : (j:ℕ) = 3
  · rw [show j = i4 from Fin.ext (by omega)]; exact e4
  rw [hE i5 j (Fin.le_def.mpr (by omega)), hE k j (Fin.le_def.mpr (by omega))]

lemma k66_tau {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    tau A i = Matrix.mulVec A (Spec12.nodes A) i - 1/2 * Spec12.nodes A i ^ 2 := by
  first | rfl | simp [tau]

lemma k66_d3 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    d A 3 i = Matrix.mulVec A (Spec12.nodes A ^ 2) i - 1/3 * Spec12.nodes A i ^ 3 := by
  simp [d]

lemma k66_d4 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    d A 4 i = Matrix.mulVec A (Spec12.nodes A ^ 3) i - 1/4 * Spec12.nodes A i ^ 4 := by
  simp [d]

lemma k66_ev2 {s : ℕ} (f g h : Fin s → ℝ) (c : ℝ) (i : Fin s) :
    (f * g ^ 1 - f + c • h) i = f i * g i - f i + c * h i := by
  simp

lemma k66_ev3 {s : ℕ} (t f h : Fin s → ℝ) (c1 c2 c3 c4 : ℝ) (i : Fin s) :
    (c1 • (t * t) + c2 • t - c3 • f - c4 • h) i
      = c1 * (t i * t i) + c2 * t i - c3 * f i - c4 * h i := by
  simp

lemma k66_ev4 {s : ℕ} (g t f h : Fin s → ℝ) (c1 c2 : ℝ) (i : Fin s) :
    (g - c1 • t + f - c2 • h) i = g i - c1 * t i + f i - c2 * h i := by
  simp

/-- Off `T`, node `0` and `x4 = 0`: row 5 is row 1. -/
lemma k66_rowone (v p x2 x3 x4 w : ℝ) (hp0 : p ≠ 0)
    (hT0 : x2 + x3 + v*x4 - 1/2*w^2 = 0)
    (P1 : 2*p*x3 + v*(3*v-2)*x4 = w^2*(w-1))
    (hw : w = 0) (hx4 : x4 = 0) : w = 0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0 := by
  have h3 : p * x3 = 0 := by
    linear_combination (1/2)*P1 - (1/2)*v*(3*v-2)*hx4 + (1/2)*w*(w-1)*hw
  have hx3 : x3 = 0 := by
    rcases mul_eq_zero.mp h3 with h | h
    · exact absurd h hp0
    · exact h
  have hx2 : x2 = 0 := by
    linear_combination hT0 - hx3 - v*hx4 + (1/2)*w*hw
  exact ⟨hw, hx2, hx3, hx4⟩

/-- Off `T`, node `v` and `x4 = 0`: row 5 is row 4. -/
lemma k66_rowfour (v p σ r x2 x3 x4 w : ℝ) (hp0 : p ≠ 0)
    (hσp : 2*σ*p = v^2*(v-1)) (hrs : r + σ = v^2/2)
    (hT0 : x2 + x3 + v*x4 - 1/2*w^2 = 0)
    (P1 : 2*p*x3 + v*(3*v-2)*x4 = w^2*(w-1))
    (hw : w = v) (hx4 : x4 = 0) : w = v ∧ x2 = r ∧ x3 = σ ∧ x4 = 0 := by
  have h3 : p * (x3 - σ) = 0 := by
    linear_combination (1/2)*P1 - (1/2)*hσp - (1/2)*v*(3*v-2)*hx4
      + (1/2)*(w^2 + w*v + v^2 - w - v)*hw
  have hx3 : x3 = σ := by
    rcases mul_eq_zero.mp h3 with h | h
    · exact absurd h hp0
    · linarith
  have hx2 : x2 = r := by
    linear_combination hT0 - hrs - hx3 - v*hx4 + (1/2)*(w+v)*hw
  exact ⟨hw, hx2, hx3, hx4⟩

/-- Case A of the paper: stage 5 in `T`, so `w = 1`. -/
lemma k66_caseA (v p x2 x3 x4 : ℝ) (hp0 : p ≠ 0) (hv0 : v ≠ 0) (hv1 : v ≠ 1)
    (P1 : 2*p*x3 + v*(3*v-2)*x4 = 0)
    (P4 : v^2*(v-1)*(v-2)*x4 = 0)
    (P3 : (v-1)*((x2 + x3 + v*x4 - 1/2)*(x2 + x3 + v*x4 - 1/2 + 1/2))
        = (1-2*p)*(v-1)*(-(1/2)*x2 + (p - 1/2)*x3))
    (N2 : ¬ (x2 = 0 ∧ x3 = 0 ∧ x4 = 0))
    (N3 : ¬ (x2 = p ∧ x3 = 0 ∧ x4 = 0)) : v = 2 := by
  by_cases hx4 : x4 = 0
  · exfalso
    subst hx4
    have h3 : p * x3 = 0 := by linear_combination (1/2)*P1
    have hx3 : x3 = 0 := by
      rcases mul_eq_zero.mp h3 with h | h
      · exact absurd h hp0
      · exact h
    subst hx3
    have h2 : (v-1) * (x2 * (x2 - p)) = 0 := by linear_combination P3
    rcases mul_eq_zero.mp h2 with h | h
    · exact hv1 (by linarith)
    · rcases mul_eq_zero.mp h with h' | h'
      · exact N2 ⟨h', rfl, rfl⟩
      · exact N3 ⟨by linarith, rfl, rfl⟩
  · have h' : (v*v*(v-1)*x4) * (v-2) = 0 := by linear_combination P4
    rcases mul_eq_zero.mp h' with h'' | h''
    · exact absurd h''
        (mul_ne_zero (mul_ne_zero (mul_ne_zero hv0 hv0) (sub_ne_zero.mpr hv1)) hx4)
    · linarith

/-- Case B of the paper: stage 5 off `T`. -/
lemma k66_caseB (v p σ r x2 x3 x4 w Q AQ : ℝ) (hp0 : p ≠ 0)
    (hv0 : v ≠ 0) (hv1 : v ≠ 1)
    (hσp : 2*σ*p = v^2*(v-1)) (hrs : r + σ = v^2/2)
    (hT0 : x2 + x3 + v*x4 - 1/2*w^2 = 0)
    (P1 : 2*p*x3 + v*(3*v-2)*x4 = w^2*(w-1))
    (P4 : w^2*(w-1)*(v-w) = 2*v^2*(v-1)*(v-2)*x4)
    (hQ : Q = 1/4*w^2*(2*w-3) - 3/2*v*(v-1)*x4)
    (hAQ : AQ = -(1/4)*w^2*(w-1) + 1/2*v*(v^2-1)*x4)
    (P3 : (v-w)*Q = 0)
    (e2 : Q*(w-1) + (2*v-3)*AQ = 0)
    (N1 : ¬ (w = 0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0))
    (N4 : ¬ (w = v ∧ x2 = r ∧ x3 = σ ∧ x4 = 0)) : v = 2 := by
  have hv1' : v - 1 ≠ 0 := sub_ne_zero.mpr hv1
  by_cases hwv : w = v
  · have h : (v*v*(v-1)*(v-2))*x4 = 0 := by
      linear_combination (-1/2)*P4 - (1/2)*w^2*(w-1)*hwv
    rcases mul_eq_zero.mp h with h' | h'
    · rcases mul_eq_zero.mp h' with h'' | h''
      · exact absurd h'' (mul_ne_zero (mul_ne_zero hv0 hv0) hv1')
      · linarith
    · exact absurd (k66_rowfour v p σ r x2 x3 x4 w hp0 hσp hrs hT0 P1 hwv h') N4
  · have hQ0 : Q = 0 := by
      rcases mul_eq_zero.mp P3 with h | h
      · exact (hwv (by linarith)).elim
      · exact h
    have hQx : 3/2*v*(v-1)*x4 = 1/4*w^2*(2*w-3) := by linear_combination hQ - hQ0
    have hw0 : w ≠ 0 := by
      intro hw
      have hx : (v*(v-1))*x4 = 0 := by
        linear_combination (2/3)*hQx + (1/6)*w*(2*w-3)*hw
      rcases mul_eq_zero.mp hx with h | h
      · exact (mul_ne_zero hv0 hv1') h
      · exact N1 (k66_rowone v p x2 x3 x4 w hp0 hT0 P1 hw h)
    have h23 : (2*v-3)*AQ = 0 := by linear_combination e2 - (w-1)*hQ0
    rcases mul_eq_zero.mp h23 with hv32 | hAQ0
    · exfalso
      have hv : v = 3/2 := by linarith
      subst hv
      have h : (w*(2*w-3))*(w*(2*w-3)) = 0 := by
        linear_combination (-4)*P4 + 4*hQx
      have h' : w*(2*w-3) = 0 := by
        rcases mul_eq_zero.mp h with h1 | h1
        · exact h1
        · exact h1
      rcases mul_eq_zero.mp h' with h1 | h1
      · exact hw0 h1
      · exact hwv (by linarith)
    · have hAQx : 1/2*v*(v^2-1)*x4 = 1/4*w^2*(w-1) := by
        linear_combination hAQ0 - hAQ
      have hA' : (w*w)*((2*v-1)*w - 3*v) = 0 := by
        linear_combination (-4)*(v+1)*hQx + 12*hAQx
      have hB' : (w*w)*(3*(w-1)*(v-w) - v*(v-2)*(2*w-3)) = 0 := by
        linear_combination 3*P4 + 4*v*(v-2)*hQx
      have hww : w*w ≠ 0 := mul_ne_zero hw0 hw0
      have hA : (2*v-1)*w - 3*v = 0 := by
        rcases mul_eq_zero.mp hA' with h | h
        · exact absurd h hww
        · exact h
      have hB : 3*(w-1)*(v-w) - v*(v-2)*(2*w-3) = 0 := by
        rcases mul_eq_zero.mp hB' with h | h
        · exact absurd h hww
        · exact h
      have h9 : v*(v-2) = 0 := by
        linear_combination (1/9)*(2*v-1)^2*hB
          + (1/9)*(3*((2*v-1)*w - 3*v) - 6*v*(v-2) + 3*(v+1)
              + 2*v*(v-2)*(2*v-1))*hA
      rcases mul_eq_zero.mp h9 with h | h
      · exact absurd h hv0
      · linarith

/-- The stage-5 algebra (cases A, B1, B2, B3 of the paper): the only way out is `v = 2`. -/
lemma k66_alg (v p σ r x2 x3 x4 w t5 q5 aq5 : ℝ)
    (hp0 : p ≠ 0) (hp12 : p ≠ 1/2) (hσ0 : σ ≠ 0)
    (hσp : 2*σ*p = v^2*(v-1)) (hrs : r + σ = v^2/2)
    (ht : t5 = x2 + x3 + v*x4 - 1/2*w^2)
    (hq : q5 = -(1/2)*x2 + (p - 1/2)*x3)
    (haq : aq5 = -(p/2)*x3 + v^2*(2*v-3)/4*x4)
    (hT : t5 ≠ 0 → w = 1)
    (e1 : x2 + x3 + v^2*x4 - 1/3*w^3 = 2/3*t5 - 2/3*q5)
    (e2 : q5*w - q5 + (2*v-3)*aq5 = 0)
    (e3 : (v-1)*(t5*t5) + (v-1)/2*t5 - (1-2*p)*(v-1)*q5 - (1-2*p)*(2*v-3)*aq5 = 0)
    (e4 : x2 + x3 + v^3*x4 - 1/4*w^4 - 1/2*t5 + q5 - (v-1)*aq5 = 0)
    (N1 : ¬ (w = 0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0))
    (N2 : ¬ (w = 1 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0))
    (N3 : ¬ (w = 1 ∧ x2 = p ∧ x3 = 0 ∧ x4 = 0))
    (N4 : ¬ (w = v ∧ x2 = r ∧ x3 = σ ∧ x4 = 0)) : v = 2 := by
  subst ht
  subst hq
  subst haq
  have hv0 : v ≠ 0 := by
    intro h
    have h0 : σ * p = 0 := by linear_combination (1/2)*hσp + (1/2)*v*(v-1)*h
    exact (mul_ne_zero hσ0 hp0) h0
  have hv1 : v ≠ 1 := by
    intro h
    have h0 : σ * p = 0 := by linear_combination (1/2)*hσp + (1/2)*v^2*h
    exact (mul_ne_zero hσ0 hp0) h0
  have P1 : 2*p*x3 + v*(3*v-2)*x4 = w^2*(w-1) := by linear_combination 3*e1
  have P4 : w^2*(w-1)*(v-w) = 2*v^2*(v-1)*(v-2)*x4 := by
    linear_combination 4*e4 - (v+1)*P1
  have P3 : (v-1)*((x2 + x3 + v*x4 - 1/2*w^2)*(x2 + x3 + v*x4 - 1/2*w^2 + 1/2))
      = (1-2*p)*((v-w)*(-(1/2)*x2 + (p - 1/2)*x3)) := by
    linear_combination e3 + (1-2*p)*e2
  by_cases hT0 : x2 + x3 + v*x4 - 1/2*w^2 = 0
  · have hP3' : (v-w)*(-(1/2)*x2 + (p - 1/2)*x3) = 0 := by
      have h : (1-2*p)*((v-w)*(-(1/2)*x2 + (p - 1/2)*x3)) = 0 := by
        linear_combination (v-1)*(x2 + x3 + v*x4 - 1/2*w^2 + 1/2)*hT0 - P3
      rcases mul_eq_zero.mp h with h1 | h1
      · exact (hp12 (by linarith)).elim
      · exact h1
    exact k66_caseB v p σ r x2 x3 x4 w (-(1/2)*x2 + (p - 1/2)*x3)
      (-(p/2)*x3 + v^2*(2*v-3)/4*x4) hp0 hv0 hv1 hσp hrs hT0 P1 P4
      (by linear_combination (-1/2)*hT0 + (1/2)*P1)
      (by linear_combination (-1/4)*P1)
      hP3' (by linear_combination e2) N1 N4
  · have hw : w = 1 := hT hT0
    subst hw
    exact k66_caseA v p x2 x3 x4 hp0 hv0 hv1
      (by linear_combination P1) (by linear_combination (-1/2)*P4)
      (by linear_combination P3)
      (fun h => N2 ⟨rfl, h⟩) (fun h => N3 ⟨rfl, h⟩)

set_option maxHeartbeats 1000000 in
lemma k66_core (h64 : C6_4) (h23 : C2_3) (h38 : C3_8) (h63 : C6_3)
    (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (hK : K1Setting A) (hSh : ShapeAlpha1 A)
    (i1 i2 i3 i4 i5 : Fin s) (hi1 : (i1:ℕ) = 0) (hi2 : (i2:ℕ) = 1) (hi3 : (i3:ℕ) = 2)
    (hi4 : (i4:ℕ) = 3) (hi5 : (i5:ℕ) = 4) (hc2 : Spec12.nodes A i2 = 1) : False := by
  unfold C6_4 at h64
  unfold C2_3 at h23
  unfold C3_8 at h38
  unfold C6_3 at h63
  have hE : Spec12.Explicit A := hK.expl
  -- the shape
  have hSh' := hSh
  obtain ⟨j3, j4, hj3, hj4, hσA, h3T⟩ := hSh'
  have ej3 : j3 = i3 := Fin.ext (by omega)
  have ej4 : j4 = i4 := Fin.ext (by omega)
  rw [ej3, ej4] at hσA
  rw [ej3] at h3T
  -- the letters
  obtain ⟨a, ha⟩ : ∃ a : ℝ, a = Spec12.nodes A i2 := ⟨_, rfl⟩
  obtain ⟨u, hu⟩ : ∃ u : ℝ, u = Spec12.nodes A i3 := ⟨_, rfl⟩
  obtain ⟨v, hv⟩ : ∃ v : ℝ, v = Spec12.nodes A i4 := ⟨_, rfl⟩
  obtain ⟨p, hp⟩ : ∃ p : ℝ, p = A i3 i2 := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ r : ℝ, r = A i4 i2 := ⟨_, rfl⟩
  obtain ⟨σ, hσ⟩ : ∃ σ : ℝ, σ = A i4 i3 := ⟨_, rfl⟩
  have L : Letters A i2 i3 i4 a u v p r σ := ⟨hi2, hi3, hi4, ha, hu, hv, hp, hr, hσ⟩
  obtain ⟨⟨hp0, -⟩, ⟨hb1, -⟩, ⟨hc1, -⟩, hd, ⟨-, -, hT⟩,
    ⟨ht2, ht3, ht4, Q2, hq3, hq4, hAq2, hAq3, hAq4, hdk⟩, -, ht4z⟩ :=
    h64 s A hK i2 i3 i4 a u v p r σ L
  have ha1 : a = 1 := ha.trans hc2
  subst ha1
  have hu1 : u = 1 := hu.trans (hT i3 h3T)
  subst hu1
  have C2 : Spec12.nodes A i2 = 1 := hc2
  have C3 : Spec12.nodes A i3 = 1 := hu.symm
  have C4 : Spec12.nodes A i4 = v := hv.symm
  have P32 : A i3 i2 = p := hp.symm
  have R42 : A i4 i2 = r := hr.symm
  have S43 : A i4 i3 = σ := hσ.symm
  have hσ0 : σ ≠ 0 := by rw [hσ]; exact hσA
  have ht3ne : tau A i3 ≠ 0 := h3T
  have hI := hb1 h3T
  -- the data
  have T2 : tau A i2 = -1/2 := by rw [ht2]; norm_num
  have T3 : tau A i3 = p - 1/2 := by rw [ht3]; ring
  have T4 : tau A i4 = 0 := ht4z hSh
  have hrs : r + σ = v^2/2 := by
    have h := ht4
    rw [T4] at h
    linear_combination -h
  have hσp : 2*σ*p = v^2*(v-1) := by
    have h := hc1 h3T
    linear_combination h
  have Q3 : q A i3 = -p/2 := by rw [hq3, T2]; ring
  have Q4 : q A i4 = v^2*(2*v-3)/4 := by
    rw [hq4, T2, T3]
    linear_combination (-1/2)*hrs + (1/2)*hσp
  have AQ4 : Matrix.mulVec A (q A) i4 = -v^2*(v-1)/4 := by
    rw [hAq4, Q3]
    linear_combination (-1/4)*hσp
  have hp12 : p ≠ 1/2 := by
    intro h
    apply ht3ne
    rw [T3, h]
    norm_num
  obtain ⟨D42, D43, D44⟩ := hdk 4 (by norm_num)
  have D42' : d A 4 i2 = -(1/4) := by rw [D42]; norm_num
  have D43' : d A 4 i3 = p - 1/4 := by rw [D43]; norm_num
  have D44' : d A 4 i4 = r + σ - v^4/4 := by rw [D44]; norm_num
  -- first properties
  obtain ⟨hCa, ⟨-, -, hDE, hAD, -⟩, -, ⟨-, -, hD2, -⟩, ⟨-, hDmono, hnodesE, hdD, hDE'⟩⟩ :=
    h23 s A
  have htauD2 : tau A ∈ D A 2 := by
    rw [hD2]; exact Submodule.mem_span_singleton_self _
  have hqD3 : q A ∈ D A 3 := hAD 2 (tau A) htauD2
  have hAqD4 : Matrix.mulVec A (q A) ∈ D A 4 := hAD 3 (q A) hqD3
  have hd4 : d A 4 ∈ D A 4 := hdD 4 (by norm_num)
  have hq4m : q A ∈ D A 4 := hDmono 3 4 (by norm_num) hqD3
  have ht4m : tau A ∈ D A 4 := hDmono 2 4 (by norm_num) htauD2
  have hqc : q A * Spec12.nodes A ^ 1 ∈ D A 4 :=
    hDE 3 1 (q A) (Spec12.nodes A ^ 1) hqD3 (hnodesE 1 1 le_rfl)
  have htt : tau A * tau A ∈ D A 4 :=
    hDE 2 2 (tau A) (tau A) htauD2 (hDE' 2 htauD2)
  -- determination by stages 2, 3, 4
  have hrows4 : RowsDistinct A 4 :=
    ⟨by have := hK.rows.1; omega,
      fun i j hi hj hij => hK.rows.2 i j (by omega) (by omega) hij⟩
  have hdet : ∀ w : Fin s → ℝ, w ∈ D A 4 → w i2 = 0 → w i3 = 0 → w i4 = 0 →
      ∀ i, w i = 0 := by
    intro w hw w2 w3 w4 i
    have hz := (h38 s A hE hK.c2).1 hrows4 hK.dimD4 w hw (fun k =>
      ⟨(fun hk => by rw [show k = i2 from Fin.ext (by omega)]; exact w2),
       (fun hk => by rw [show k = i3 from Fin.ext (by omega)]; exact w3),
       (fun hk => by rw [show k = i4 from Fin.ext (by omega)]; exact w4)⟩)
    exact congrFun hz i
  -- the relations (ii), (iii), (iv)
  have II : ∀ i, q A i * Spec12.nodes A i - q A i
      + (2*v-3) * Matrix.mulVec A (q A) i = 0 := by
    intro i
    have h := hdet (q A * Spec12.nodes A ^ 1 - q A + (2*v-3) • Matrix.mulVec A (q A))
      (add_mem (sub_mem hqc hq4m) (Submodule.smul_mem _ _ hAqD4))
      (by rw [k66_ev2, Q2, hAq2]; ring)
      (by rw [k66_ev2, Q3, hAq3, C3]; ring)
      (by rw [k66_ev2, Q4, AQ4, C4]; ring) i
    rw [k66_ev2] at h
    exact h
  have III : ∀ i, (v-1) * (tau A i * tau A i) + (v-1)/2 * tau A i
      - (1-2*p)*(v-1) * q A i - (1-2*p)*(2*v-3) * Matrix.mulVec A (q A) i = 0 := by
    intro i
    have h := hdet ((v-1) • (tau A * tau A) + ((v-1)/2) • tau A
        - ((1-2*p)*(v-1)) • q A - ((1-2*p)*(2*v-3)) • Matrix.mulVec A (q A))
      (sub_mem (sub_mem (add_mem (Submodule.smul_mem _ _ htt)
        (Submodule.smul_mem _ _ ht4m)) (Submodule.smul_mem _ _ hq4m))
        (Submodule.smul_mem _ _ hAqD4))
      (by rw [k66_ev3, T2, Q2, hAq2]; ring)
      (by rw [k66_ev3, T3, Q3, hAq3]; ring)
      (by rw [k66_ev3, T4, Q4, AQ4]; ring) i
    rw [k66_ev3] at h
    exact h
  have IV : ∀ i, d A 4 i - 1/2 * tau A i + q A i
      - (v-1) * Matrix.mulVec A (q A) i = 0 := by
    intro i
    have h := hdet (d A 4 - (1/2 : ℝ) • tau A + q A - (v-1) • Matrix.mulVec A (q A))
      (sub_mem (add_mem (sub_mem hd4 (Submodule.smul_mem _ _ ht4m)) hq4m)
        (Submodule.smul_mem _ _ hAqD4))
      (by rw [k66_ev4, D42', T2, Q2, hAq2]; ring)
      (by rw [k66_ev4, D43', T3, Q3, hAq3]; ring)
      (by rw [k66_ev4, D44', T4, Q4, AQ4]; linear_combination hrs) i
    rw [k66_ev4] at h
    exact h
  -- row 5
  have R5 := k66_row5 A hE i1 i2 i3 i4 i5 hi1 hi2 hi3 hi4 hi5
  have c1 : Spec12.nodes A i1 = 0 := by
    show ∑ j, A i1 j = 0
    exact Finset.sum_eq_zero (fun j _ => hE i1 j (Fin.le_def.mpr (by omega)))
  have t1 : tau A i1 = 0 := (hCa hE i1 hi1).2.2 2 (tau A) htauD2
  have q1 : q A i1 = 0 := (hCa hE i1 hi1).2.2 3 (q A) hqD3
  have T5 : tau A i5 = A i5 i2 + A i5 i3 + v * A i5 i4
      - 1/2 * Spec12.nodes A i5 ^ 2 := by
    rw [k66_tau, R5, c1, C2, C3, C4]; ring
  have Q5 : q A i5 = -(1/2) * A i5 i2 + (p - 1/2) * A i5 i3 := by
    show Matrix.mulVec A (tau A) i5 = _
    rw [R5, t1, T2, T3, T4]; ring
  have AQ5 : Matrix.mulVec A (q A) i5
      = -(p/2) * A i5 i3 + v^2*(2*v-3)/4 * A i5 i4 := by
    rw [R5, q1, Q2, Q3, Q4]; ring
  have D35 : d A 3 i5 = A i5 i2 + A i5 i3 + v^2 * A i5 i4
      - 1/3 * Spec12.nodes A i5 ^ 3 := by
    rw [k66_d3, R5]
    simp only [Pi.pow_apply]
    rw [c1, C2, C3, C4]; ring
  have D45 : d A 4 i5 = A i5 i2 + A i5 i3 + v^3 * A i5 i4
      - 1/4 * Spec12.nodes A i5 ^ 4 := by
    rw [k66_d4, R5]
    simp only [Pi.pow_apply]
    rw [c1, C2, C3, C4]; ring
  -- row 5 is not one of rows 1..4
  have hne : ∀ k : Fin s, (k:ℕ) < 4 → A i5 ≠ A k := fun k hk =>
    hK.rows.2 i5 k (by omega) (by omega) (fun h => by rw [h] at hi5; omega)
  have N1 : ¬ (Spec12.nodes A i5 = 0 ∧ A i5 i2 = 0 ∧ A i5 i3 = 0 ∧ A i5 i4 = 0) := by
    rintro ⟨hw, e2, e3, e4⟩
    refine hne i1 (by omega)
      (k66_row5_eq A hE i1 i2 i3 i4 i5 i1 hi1 hi2 hi3 hi4 hi5 (by omega) ?_ ?_ ?_ ?_)
    · rw [hw, c1]
    · rw [e2, hE i1 i2 (Fin.le_def.mpr (by omega))]
    · rw [e3, hE i1 i3 (Fin.le_def.mpr (by omega))]
    · rw [e4, hE i1 i4 (Fin.le_def.mpr (by omega))]
  have N2 : ¬ (Spec12.nodes A i5 = 1 ∧ A i5 i2 = 0 ∧ A i5 i3 = 0 ∧ A i5 i4 = 0) := by
    rintro ⟨hw, e2, e3, e4⟩
    refine hne i2 (by omega)
      (k66_row5_eq A hE i1 i2 i3 i4 i5 i2 hi1 hi2 hi3 hi4 hi5 (by omega) ?_ ?_ ?_ ?_)
    · rw [hw, C2]
    · rw [e2, hE i2 i2 (Fin.le_def.mpr (by omega))]
    · rw [e3, hE i2 i3 (Fin.le_def.mpr (by omega))]
    · rw [e4, hE i2 i4 (Fin.le_def.mpr (by omega))]
  have N3 : ¬ (Spec12.nodes A i5 = 1 ∧ A i5 i2 = p ∧ A i5 i3 = 0 ∧ A i5 i4 = 0) := by
    rintro ⟨hw, e2, e3, e4⟩
    refine hne i3 (by omega)
      (k66_row5_eq A hE i1 i2 i3 i4 i5 i3 hi1 hi2 hi3 hi4 hi5 (by omega) ?_ ?_ ?_ ?_)
    · rw [hw, C3]
    · rw [e2, P32]
    · rw [e3, hE i3 i3 (Fin.le_def.mpr (by omega))]
    · rw [e4, hE i3 i4 (Fin.le_def.mpr (by omega))]
  have N4 : ¬ (Spec12.nodes A i5 = v ∧ A i5 i2 = r ∧ A i5 i3 = σ ∧ A i5 i4 = 0) := by
    rintro ⟨hw, e2, e3, e4⟩
    refine hne i4 (by omega)
      (k66_row5_eq A hE i1 i2 i3 i4 i5 i4 hi1 hi2 hi3 hi4 hi5 (by omega) ?_ ?_ ?_ ?_)
    · rw [hw, C4]
    · rw [e2, R42]
    · rw [e3, S43]
    · rw [e4, hE i4 i4 (Fin.le_def.mpr (by omega))]
  -- the algebra at stage 5
  have E1 : A i5 i2 + A i5 i3 + v^2 * A i5 i4 - 1/3 * Spec12.nodes A i5 ^ 3
      = 2/3 * tau A i5 - 2/3 * q A i5 := by
    have h := hI i5
    rw [D35] at h
    linear_combination h
  have E4 : A i5 i2 + A i5 i3 + v^3 * A i5 i4 - 1/4 * Spec12.nodes A i5 ^ 4
      - 1/2 * tau A i5 + q A i5 - (v-1) * Matrix.mulVec A (q A) i5 = 0 := by
    have h := IV i5
    rw [D45] at h
    linear_combination h
  have hv2 : v = 2 :=
    k66_alg v p σ r (A i5 i2) (A i5 i3) (A i5 i4) (Spec12.nodes A i5)
      (tau A i5) (q A i5) (Matrix.mulVec A (q A) i5)
      hp0 hp12 hσ0 hσp hrs T5 Q5 AQ5 (fun h => hT i5 h) E1 (II i5) (III i5) E4
      N1 N2 N3 N4
  subst hv2
  -- conclusion: everything in D_4 vanishes off the nodes 1 and 2
  have vanish : ∀ i : Fin s, Spec12.nodes A i ≠ 1 → Spec12.nodes A i ≠ 2 →
      tau A i = 0 ∧ q A i = 0 ∧ Matrix.mulVec A (q A) i = 0 := by
    intro i n1 n2
    have t0 : tau A i = 0 := by
      by_contra h
      exact n1 (hT i h)
    have e3 := III i
    have e2 := II i
    rw [t0] at e3
    have hs : q A i + Matrix.mulVec A (q A) i = 0 := by
      have h0 : (1 - 2*p) * (q A i + Matrix.mulVec A (q A) i) = 0 := by
        linear_combination -e3
      rcases mul_eq_zero.mp h0 with h | h
      · exact absurd (by linarith) hp12
      · exact h
    have hq0 : q A i = 0 := by
      have h0 : (Spec12.nodes A i - 2) * q A i = 0 := by
        linear_combination e2 - hs
      rcases mul_eq_zero.mp h0 with h | h
      · exact absurd (by linarith) n2
      · exact h
    exact ⟨t0, hq0, by linarith⟩
  have hspan := hd hσ0
  have allD : ∀ w : Fin s → ℝ, w ∈ D A 4 → ∀ i : Fin s,
      Spec12.nodes A i ≠ 1 → Spec12.nodes A i ≠ 2 * 1 → w i = 0 := by
    intro w hw i n1 n2
    have n2' : Spec12.nodes A i ≠ 2 := fun h => n2 (by rw [h]; norm_num)
    obtain ⟨t0, q0, aq0⟩ := vanish i n1 n2'
    rw [hspan] at hw
    refine Submodule.span_induction (p := fun x _ => x i = 0) ?_ ?_ ?_ ?_ hw
    · intro x hx
      simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
      rcases hx with rfl | rfl | rfl
      · exact t0
      · exact q0
      · exact aq0
    · rfl
    · intro x y _ _ hx hy
      show x i + y i = 0
      rw [hx, hy, add_zero]
    · intro c x _ hx
      show c * x i = 0
      rw [hx, mul_zero]
  have hnode := h63 s A hE 1 one_ne_zero allD
  have hsub : Set.range (Spec12.nodes A) ⊆ ({0, 1, 2} : Set ℝ) := by
    rintro x ⟨i, rfl⟩
    rcases hnode i with h | h | h
    · rw [h]; simp
    · rw [h]; simp
    · rw [h]; simp
  have hfin : ({0, 1, 2} : Set ℝ).Finite :=
    ((Set.finite_singleton (2:ℝ)).insert 1).insert 0
  have hle := Set.ncard_le_ncard hsub hfin
  have h3 : ({0, 1, 2} : Set ℝ).ncard ≤ 3 := by
    have e1 := Set.ncard_insert_le (0:ℝ) ({1, 2} : Set ℝ)
    have e2 := Set.ncard_insert_le (1:ℝ) ({2} : Set ℝ)
    have e3 := Set.ncard_singleton (2:ℝ)
    omega
  have h5 : 5 ≤ (Set.range (Spec12.nodes A)).ncard := hK.five
  omega

theorem main : Blueprint12.C6_2 → Blueprint12.C6_4 → Blueprint12.C2_3 → Blueprint12.C3_8 → Blueprint12.C6_3 → Blueprint12.C6_6 := by
  intro h62 h64 h23 h38 h63
  unfold Blueprint12.C6_6
  intro s A hK hSh
  have hs5 : 5 ≤ s := hK.rows.1
  obtain ⟨i1, hi1⟩ : ∃ i : Fin s, (i:ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
  obtain ⟨i2, hi2⟩ : ∃ i : Fin s, (i:ℕ) = 1 := ⟨⟨1, by omega⟩, rfl⟩
  obtain ⟨i3, hi3⟩ : ∃ i : Fin s, (i:ℕ) = 2 := ⟨⟨2, by omega⟩, rfl⟩
  obtain ⟨i4, hi4⟩ : ∃ i : Fin s, (i:ℕ) = 3 := ⟨⟨3, by omega⟩, rfl⟩
  obtain ⟨i5, hi5⟩ : ∃ i : Fin s, (i:ℕ) = 4 := ⟨⟨4, by omega⟩, rfl⟩
  have L : Blueprint12.Letters A i2 i3 i4 (Spec12.nodes A i2) (Spec12.nodes A i3)
      (Spec12.nodes A i4) (A i3 i2) (A i4 i2) (A i4 i3) :=
    ⟨hi2, hi3, hi4, rfl, rfl, rfl, rfl, rfl, rfl⟩
  have h64' := h64
  unfold Blueprint12.C6_4 at h64'
  have ha0 : Spec12.nodes A i2 ≠ 0 :=
    (h64' s A hK i2 i3 i4 _ _ _ _ _ _ L).2.2.2.2.1.1
  unfold Blueprint12.C6_2 at h62
  obtain ⟨-, -, hn, -, -, -, -, -, hK', -, hS', -, -⟩ :=
    h62 s A (Spec12.nodes A i2) ha0
  exact k66_core h64 h23 h38 h63 s ((Spec12.nodes A i2)⁻¹ • A) (hK'.mpr hK)
    (hS'.mpr hSh) i1 i2 i3 i4 i5 hi1 hi2 hi3 hi4 hi5
    (by rw [hn]; exact div_self ha0)
-- END of the proposed text

end T12_6_6
