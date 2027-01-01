/-
Task T12-6.7 (track 12): shape (alpha 2) is impossible
Claim: Blueprint12.C6_7   using T12-6.2, T12-6.4, T12-2.3, T12-3.8, T12-6.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_6_7

-- BEGIN of the proposed text
open Blueprint12

theorem algA1 (u ρ x2 x3 x4 w : ℝ) (hu : u ≠ 0) (hu1 : u ≠ 1) (hρ : ρ ≠ 0) (hne : u ≠ 1/2)
    (hT : x2 + u*x3 + x4 - w^2/2 = 0)
    (hq : -(x2+x4)/2 - ρ*u^2*x4 = 0)
    (haq : -(u^2*x3)/4 + u*(3*u-2)*ρ*x4/2 = 0)
    (h3 : x2 + u^2*x3 + x4 - w^3/3 = 0)
    (h4 : x2 + u^3*x3 + x4 - w^4/4 = 0) :
    w = 0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0 := by
  have hu1' : u - 1 ≠ 0 := sub_ne_zero.mpr hu1
  have E1 : u*(u-1)*x3 = w^3/3 - w^2/2 := by linear_combination h3 - hT
  have E2 : u^2*(u-1)*x3 = w^4/4 - w^3/3 := by linear_combination h4 - h3
  have E3 : w^2*(3*w^2 - 4*(u+1)*w + 6*u) = 0 := by linear_combination 12*(u*E1 - E2)
  have hw0 : w = 0 := by
    by_contra hw
    have hw2 : w^2 ≠ 0 := pow_ne_zero 2 hw
    have E3' : 3*w^2 - 4*(u+1)*w + 6*u = 0 := by
      rcases mul_eq_zero.mp E3 with h | h
      · exact absurd h hw2
      · exact h
    have E4 : (3*u-2)*(x2+x4) + u^3*x3 = 0 := by
      linear_combination (-2*(3*u-2))*hq - 4*u*haq
    have E5 : -(u*(u-1)*(u-2)*x3) - (3*u-2)*w^2/2 = 0 := by
      linear_combination (3*u-2)*hT - E4
    have E6 : w^2*(6*u + 2*u*w - 4*w) = 0 := by
      linear_combination (-6)*E5 - 6*(u-2)*E1
    have E6' : w*(2-u) - 3*u = 0 := by
      rcases mul_eq_zero.mp E6 with h | h
      · exact absurd h hw2
      · linear_combination (-1/2)*h
    have E7 : u^2*(2*u-1) = 0 := by
      linear_combination (1/9)*((2-u)^2*E3' - (3*w*(2-u) + 9*u - 4*(u+1)*(2-u))*E6')
    rcases mul_eq_zero.mp E7 with h | h
    · exact pow_ne_zero 2 hu h
    · exact hne (by linear_combination (1/2)*h)
  have hx3 : x3 = 0 := by
    have h : u*(u-1)*x3 = 0 := by linear_combination E1 + (w^2/3 - w/2)*hw0
    rcases mul_eq_zero.mp h with h' | h'
    · rcases mul_eq_zero.mp h' with h'' | h''
      · exact absurd h'' hu
      · exact absurd h'' hu1'
    · exact h'
  have hS : x2 + x4 = 0 := by linear_combination hT - u*hx3 + (w/2)*hw0
  have hx4 : x4 = 0 := by
    have h : ρ*u^2*x4 = 0 := by linear_combination (-1)*hq - (1/2)*hS
    rcases mul_eq_zero.mp h with h' | h'
    · exact absurd h' (mul_ne_zero hρ (pow_ne_zero 2 hu))
    · exact h'
  exact ⟨hw0, by linear_combination hS - hx4, hx3, hx4⟩

theorem algA2 (u ρ x2 x3 x4 w : ℝ) (hu : u ≠ 0) (hu1 : u ≠ 1) (hρ : ρ ≠ 0) (hw : w = u)
    (hT : x2 + u*x3 + x4 - w^2/2 = 0)
    (haq : -(u^2*x3)/4 + u*(3*u-2)*ρ*x4/2 = 0)
    (h1 : x2 + u^2*x3 + x4 - w^3/3 = (4*u-6)/3*(-(x2+x4)/2 - ρ*u^2*x4))
    (h4 : x2 + u^3*x3 + x4 - w^4/4 = (u^2-2)*(-(x2+x4)/2 - ρ*u^2*x4)) :
    x2 = u^2/2 ∧ x3 = 0 ∧ x4 = 0 := by
  rw [hw] at hT h1 h4
  have hu1' : u - 1 ≠ 0 := sub_ne_zero.mpr hu1
  have F1 : u*(u-1)*x3 = (4*u-6)/3*(u*x3/2 - ρ*u^2*x4) := by
    linear_combination h1 - (2*u/3)*hT
  have F2 : u*(u-1)*(u+1)*x3 = (u^2-2)*(u*x3/2 - ρ*u^2*x4) := by
    linear_combination h4 - (u^2/2)*hT
  have G : u*(u-2)*(u*x3/2 - ρ*u^2*x4) = 0 := by
    linear_combination 3*(F2 - (u+1)*F1)
  have hδ : u*x3/2 - ρ*u^2*x4 = 0 := by
    rcases mul_eq_zero.mp G with h | h
    · rcases mul_eq_zero.mp h with h' | h'
      · exact absurd h' hu
      · linear_combination (-1)*haq + (-(u*x3)/4 + ρ*u*x4/2)*h'
    · exact h
  have hx3 : x3 = 0 := by
    have h : u*(u-1)*x3 = 0 := by linear_combination F1 + (4*u-6)/3*hδ
    rcases mul_eq_zero.mp h with h' | h'
    · rcases mul_eq_zero.mp h' with h'' | h''
      · exact absurd h'' hu
      · exact absurd h'' hu1'
    · exact h'
  have hx4 : x4 = 0 := by
    have h : ρ*u^2*x4 = 0 := by linear_combination (u/2)*hx3 - hδ
    rcases mul_eq_zero.mp h with h' | h'
    · exact absurd h' (mul_ne_zero hρ (pow_ne_zero 2 hu))
    · exact h'
  exact ⟨by linear_combination hT - u*hx3 - hx4, hx3, hx4⟩

theorem algB (u ρ x2 x3 x4 τ : ℝ) (hu : u ≠ 0) (hu1 : u ≠ 1) (hρ : ρ ≠ 0) (hne : u ≠ 1/2)
    (eτ : τ = x2 + u*x3 + x4 - 1/2)
    (hI : 2*(u-1)*(x2+x4) + u*(3*u-2)*x3 + 2*(2*u-3)*ρ*u^2*x4 = 0)
    (hII : u*(1-u)*(-(x2+x4)/2 - ρ*u^2*x4) = (3*u-2)*(-(u^2*x3)/4 + u*(3*u-2)*ρ*x4/2))
    (hIII : (u-1)/2*(τ*τ + 1/2*τ) + (ρ*u^2+1/2)*(-(u^2*x3)/4 + u*(3*u-2)*ρ*x4/2) = 0) :
    (x2 = 0 ∧ x3 = 0 ∧ x4 = 0) ∨ (x2 = -(u*(3*u-2)*ρ) ∧ x3 = 2*(u-1)*ρ ∧ x4 = 0) := by
  have hu1' : u - 1 ≠ 0 := sub_ne_zero.mpr hu1
  have h2u1 : 2*u - 1 ≠ 0 := fun h => hne (by linear_combination (1/2)*h)
  have hx4 : x4 = 0 := by
    have h : u*(8*ρ*(2*u-1)*(u-1)) * x4 = 0 := by linear_combination u*hI - 4*hII
    have hcoef : u*(8*ρ*(2*u-1)*(u-1)) ≠ 0 :=
      mul_ne_zero hu (mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hρ) h2u1) hu1')
    rcases mul_eq_zero.mp h with h' | h'
    · exact absurd h' hcoef
    · exact h'
  subst hx4 eτ
  have hm : 2*(u-1)*(x2 + u*x3) + u^2*x3 = 0 := by linear_combination hI
  have hprod : (u-1)*((x2+u*x3)*(x2+u*x3+ρ*u^2)) = 0 := by
    linear_combination 2*hIII + (ρ*u^2+1/2)/2*hm
  rcases mul_eq_zero.mp hprod with h | h
  · exact absurd h hu1'
  · rcases mul_eq_zero.mp h with hm0 | hm1
    · left
      have hx3 : x3 = 0 := by
        have h' : u^2*x3 = 0 := by linear_combination hm - 2*(u-1)*hm0
        rcases mul_eq_zero.mp h' with h'' | h''
        · exact absurd h'' (pow_ne_zero 2 hu)
        · exact h''
      exact ⟨by linear_combination hm0 - u*hx3, hx3, rfl⟩
    · right
      have hx3 : x3 = 2*(u-1)*ρ := by
        have h' : u^2*(x3 - 2*(u-1)*ρ) = 0 := by linear_combination hm - 2*(u-1)*hm1
        rcases mul_eq_zero.mp h' with h'' | h''
        · exact absurd h'' (pow_ne_zero 2 hu)
        · exact sub_eq_zero.mp h''
      exact ⟨by linear_combination hm1 - u*hx3, hx3, rfl⟩

theorem alg (u r σ x1 x2 x3 x4 w τ5 q5 aq5 d35 d45 τ4 q3 q4 aq4 : ℝ)
    (hu : u ≠ 0) (hσ : σ ≠ 0) (hτ4 : τ4 ≠ 0)
    (hE : 2*r*(u-1) + σ*u*(3*u-2) = 0)
    (eτ4 : τ4 = r + σ*u - 1/2) (eq3 : q3 = -(u^2/4)) (eq4 : q4 = -(r/2)) (eaq4 : aq4 = σ*q3)
    (hw : w = x1 + x2 + x3 + x4)
    (eτ5 : τ5 = x2 + u*x3 + x4 - w^2/2) (eq5 : q5 = -(x2/2) + x4*τ4)
    (eaq5 : aq5 = x3*q3 + x4*q4)
    (ed35 : d35 = x2 + u^2*x3 + x4 - w^3/3) (ed45 : d45 = x2 + u^3*x3 + x4 - w^4/4)
    (hT : τ5 ≠ 0 → w = 1)
    (h1 : d35 = 2/3*τ5 + (4*u-6)/3*q5)
    (h2 : aq4*((w-u)*q5) = (1-u)*q4*aq5)
    (h3 : aq4*(τ5*τ5 + 1/2*τ5) = τ4*(τ4+1/2)*aq5)
    (h4 : d45 = 1/2*τ5 + (u^2-2)*q5 + (1-u)*aq5)
    (hne : u ≠ 1/2) :
    (x1 = 0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0) ∨ (x1 = 1 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0) ∨
    (x1 = u - u^2/2 ∧ x2 = u^2/2 ∧ x3 = 0 ∧ x4 = 0) ∨
    (x1 = 1 - r - σ ∧ x2 = r ∧ x3 = σ ∧ x4 = 0) := by
  have hu1 : u ≠ 1 := by
    intro h
    apply hσ
    linear_combination hE - (σ*(3*u+1) + 2*r)*h
  have hu1' : u - 1 ≠ 0 := sub_ne_zero.mpr hu1
  have h2u : 2*(u-1) ≠ 0 := mul_ne_zero two_ne_zero hu1'
  obtain ⟨ρ, hσρ, hrρ⟩ : ∃ ρ : ℝ, σ = 2*(u-1)*ρ ∧ r = -(u*(3*u-2)*ρ) := by
    have hinv := mul_inv_cancel₀ h2u
    have e1 : σ = 2*(u-1)*(σ*(2*(u-1))⁻¹) := by linear_combination (-σ)*hinv
    refine ⟨σ*(2*(u-1))⁻¹, e1, ?_⟩
    apply mul_left_cancel₀ h2u
    linear_combination hE - u*(3*u-2)*e1
  subst hσρ hrρ eaq4 eq3 eq4 eτ4
  have hρ : ρ ≠ 0 := by
    intro h
    apply hσ
    linear_combination (2*(u-1))*h
  have hρu : ρ*u^2 ≠ 0 := mul_ne_zero hρ (pow_ne_zero 2 hu)
  have hc : ρ*u^2 + 1/2 ≠ 0 := fun h => hτ4 (by linear_combination (-1)*h)
  have K2 : u*(w-u)*q5 = (3*u-2)*aq5 := by
    have hf : (1-u)*ρ*u ≠ 0 :=
      mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr (Ne.symm hu1)) hρ) hu
    apply mul_left_cancel₀ hf
    linear_combination 2*h2
  have K3 : (u-1)/2*(τ5*τ5 + 1/2*τ5) + (ρ*u^2+1/2)*aq5 = 0 := by
    apply mul_left_cancel₀ hρu
    linear_combination (-1)*h3
  by_cases hτ : τ5 = 0
  · have haq0 : aq5 = 0 := by
      have h' : (ρ*u^2+1/2)*aq5 = 0 := by
        linear_combination K3 - (u-1)/2*(τ5+1/2)*hτ
      rcases mul_eq_zero.mp h' with h | h
      · exact absurd h hc
      · exact h
    have hwq : (w-u)*q5 = 0 := by
      apply mul_left_cancel₀ hu
      linear_combination K2 + (3*u-2)*haq0
    by_cases hwu : w = u
    · obtain ⟨e2, e3, e4⟩ := algA2 u ρ x2 x3 x4 w hu hu1 hρ hwu
        (by linear_combination hτ - eτ5)
        (by linear_combination haq0 - eaq5)
        (by linear_combination h1 - ed35 + (2/3)*hτ + (4*u-6)/3*eq5)
        (by linear_combination h4 - ed45 + (1/2)*hτ + (u^2-2)*eq5 + (1-u)*haq0)
      exact Or.inr (Or.inr (Or.inl
        ⟨by linear_combination hwu - hw - e2 - e3 - e4, e2, e3, e4⟩))
    · have hq0 : q5 = 0 := by
        rcases mul_eq_zero.mp hwq with h | h
        · exact absurd (sub_eq_zero.mp h) hwu
        · exact h
      obtain ⟨e0, e2, e3, e4⟩ := algA1 u ρ x2 x3 x4 w hu hu1 hρ hne
        (by linear_combination hτ - eτ5)
        (by linear_combination hq0 - eq5)
        (by linear_combination haq0 - eaq5)
        (by linear_combination h1 - ed35 + (2/3)*hτ + (4*u-6)/3*hq0)
        (by linear_combination h4 - ed45 + (1/2)*hτ + (u^2-2)*hq0 + (1-u)*haq0)
      exact Or.inl ⟨by linear_combination e0 - hw - e2 - e3 - e4, e2, e3, e4⟩
  · have hw1 := hT hτ
    have key := algB u ρ x2 x3 x4 τ5 hu hu1 hρ hne
      (by linear_combination eτ5 - (w+1)/2*hw1)
      (by linear_combination 3*h1 - 3*ed35 + 2*eτ5 + (4*u-6)*eq5 + w^2*hw1)
      (by linear_combination K2 - u*(w-u)*eq5 + (3*u-2)*eaq5
            - u*(-(x2+x4)/2 - ρ*u^2*x4)*hw1)
      (by linear_combination K3 - (ρ*u^2+1/2)*eaq5)
    rcases key with ⟨e2, e3, e4⟩ | ⟨e2, e3, e4⟩
    · exact Or.inr (Or.inl ⟨by linear_combination hw1 - hw - e2 - e3 - e4, e2, e3, e4⟩)
    · exact Or.inr (Or.inr (Or.inr
        ⟨by linear_combination hw1 - hw - e2 - e3 - e4, e2, e3, e4⟩))

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    tau A i = (∑ j, A i j * Spec12.nodes A j) - 1/2 * (Spec12.nodes A i)^2 := by
  first
    | rfl
    | simp only [tau, Matrix.mulVec, dotProduct, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply,
        smul_eq_mul]
    | simp [tau, Matrix.mulVec, dotProduct]

theorem q_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    q A i = ∑ j, A i j * tau A j := by
  first
    | rfl
    | simp only [q, Matrix.mulVec, dotProduct]
    | simp [q, Matrix.mulVec, dotProduct]

theorem aq_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Matrix.mulVec A (q A) i = ∑ j, A i j * q A j := by
  first
    | rfl
    | simp only [Matrix.mulVec, dotProduct]
    | simp [Matrix.mulVec, dotProduct]

theorem d_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) (i : Fin s) :
    d A k i = (∑ j, A i j * (Spec12.nodes A j)^(k-1)) - 1/(k:ℝ) * (Spec12.nodes A i)^k := by
  first
    | rfl
    | simp only [d, Matrix.mulVec, dotProduct, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply,
        smul_eq_mul]
    | simp [d, Matrix.mulVec, dotProduct]

theorem d3_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    d A 3 i = (∑ j, A i j * (Spec12.nodes A j)^2) - 1/3 * (Spec12.nodes A i)^3 := by
  rw [d_apply]; norm_num

theorem d4_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    d A 4 i = (∑ j, A i j * (Spec12.nodes A j)^3) - 1/4 * (Spec12.nodes A i)^4 := by
  rw [d_apply]; norm_num

theorem rowsum {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i j1 j2 j3 j4 : Fin s) (hi : (i:ℕ) ≤ 4) (h1 : (j1:ℕ) = 0) (h2 : (j2:ℕ) = 1)
    (h3 : (j3:ℕ) = 2) (h4 : (j4:ℕ) = 3) (f : Fin s → ℝ) :
    ∑ j, A i j * f j = A i j1 * f j1 + A i j2 * f j2 + A i j3 * f j3 + A i j4 * f j4 := by
  have d12 : j1 ≠ j2 := fun h => by have := congrArg Fin.val h; omega
  have d13 : j1 ≠ j3 := fun h => by have := congrArg Fin.val h; omega
  have d14 : j1 ≠ j4 := fun h => by have := congrArg Fin.val h; omega
  have d23 : j2 ≠ j3 := fun h => by have := congrArg Fin.val h; omega
  have d24 : j2 ≠ j4 := fun h => by have := congrArg Fin.val h; omega
  have d34 : j3 ≠ j4 := fun h => by have := congrArg Fin.val h; omega
  have hsub : ∑ j ∈ ({j1, j2, j3, j4} : Finset (Fin s)), A i j * f j = ∑ j, A i j * f j := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro j _ hj
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
    obtain ⟨n1, n2, n3, n4⟩ := hj
    have k1 : (j:ℕ) ≠ 0 := fun h => n1 (Fin.ext (by omega))
    have k2 : (j:ℕ) ≠ 1 := fun h => n2 (Fin.ext (by omega))
    have k3 : (j:ℕ) ≠ 2 := fun h => n3 (Fin.ext (by omega))
    have k4 : (j:ℕ) ≠ 3 := fun h => n4 (Fin.ext (by omega))
    rw [hA i j (Fin.le_def.mpr (by omega)), zero_mul]
  rw [← hsub, Finset.sum_insert, Finset.sum_insert, Finset.sum_insert, Finset.sum_singleton]
  · ring
  all_goals simp [d12, d13, d14, d23, d24, d34]

theorem evals {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i j1 j2 j3 j4 : Fin s) (hi : (i:ℕ) ≤ 4) (h1 : (j1:ℕ) = 0) (h2 : (j2:ℕ) = 1)
    (h3 : (j3:ℕ) = 2) (h4 : (j4:ℕ) = 3) :
    Spec12.nodes A i = A i j1 + A i j2 + A i j3 + A i j4 ∧
    tau A i = A i j1 * Spec12.nodes A j1 + A i j2 * Spec12.nodes A j2
      + A i j3 * Spec12.nodes A j3 + A i j4 * Spec12.nodes A j4
      - 1/2 * (Spec12.nodes A i)^2 ∧
    q A i = A i j1 * tau A j1 + A i j2 * tau A j2 + A i j3 * tau A j3 + A i j4 * tau A j4 ∧
    Matrix.mulVec A (q A) i
      = A i j1 * q A j1 + A i j2 * q A j2 + A i j3 * q A j3 + A i j4 * q A j4 ∧
    d A 3 i = A i j1 * (Spec12.nodes A j1)^2 + A i j2 * (Spec12.nodes A j2)^2
      + A i j3 * (Spec12.nodes A j3)^2 + A i j4 * (Spec12.nodes A j4)^2
      - 1/3 * (Spec12.nodes A i)^3 ∧
    d A 4 i = A i j1 * (Spec12.nodes A j1)^3 + A i j2 * (Spec12.nodes A j2)^3
      + A i j3 * (Spec12.nodes A j3)^3 + A i j4 * (Spec12.nodes A j4)^3
      - 1/4 * (Spec12.nodes A i)^4 := by
  have R := rowsum A hA i j1 j2 j3 j4 hi h1 h2 h3 h4
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · have h := R (fun _ => 1)
    simp only [mul_one] at h
    exact h
  · rw [tau_apply, R]
  · rw [q_apply, R]
  · rw [aq_apply, R]
  · rw [d3_apply, R]
  · rw [d4_apply, R]

theorem row_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i k j1 j2 j3 j4 : Fin s) (hi : (i:ℕ) = 4) (hk : (k:ℕ) ≤ 4) (h1 : (j1:ℕ) = 0)
    (h2 : (j2:ℕ) = 1) (h3 : (j3:ℕ) = 2) (h4 : (j4:ℕ) = 3)
    (g1 : A i j1 = A k j1) (g2 : A i j2 = A k j2) (g3 : A i j3 = A k j3)
    (g4 : A i j4 = A k j4) : A i = A k := by
  funext j
  by_cases hj : (j:ℕ) < 4
  · have hcase : j = j1 ∨ j = j2 ∨ j = j3 ∨ j = j4 := by
      rcases (by omega : (j:ℕ) = 0 ∨ (j:ℕ) = 1 ∨ (j:ℕ) = 2 ∨ (j:ℕ) = 3) with h | h | h | h
      · exact Or.inl (Fin.ext (by omega))
      · exact Or.inr (Or.inl (Fin.ext (by omega)))
      · exact Or.inr (Or.inr (Or.inl (Fin.ext (by omega))))
      · exact Or.inr (Or.inr (Or.inr (Fin.ext (by omega))))
    rcases hcase with h | h | h | h
    · rw [h]; exact g1
    · rw [h]; exact g2
    · rw [h]; exact g3
    · rw [h]; exact g4
  · rw [hA i j (Fin.le_def.mpr (by omega)), hA k j (Fin.le_def.mpr (by omega))]

theorem vanish {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (h38 : C3_8) (hK : K1Setting A)
    (i2 i3 i4 : Fin s) (e2 : (i2:ℕ) = 1) (e3 : (i3:ℕ) = 2) (e4 : (i4:ℕ) = 3)
    (v : Fin s → ℝ) (hv : v ∈ D A 4) (v2 : v i2 = 0) (v3 : v i3 = 0) (v4 : v i4 = 0) :
    v = 0 := by
  have hr4 : RowsDistinct A 4 := by
    have h := hK.rows
    unfold RowsDistinct at h ⊢
    obtain ⟨g1, g2⟩ := h
    exact ⟨by omega, fun i j hi hj hij => g2 i j (by omega) (by omega) hij⟩
  refine (h38 s A hK.expl hK.c2).1 hr4 hK.dimD4 v hv ?_
  intro i
  refine ⟨fun h => ?_, fun h => ?_, fun h => ?_⟩
  · have hi : i = i2 := Fin.ext (by omega)
    rw [hi]; exact v2
  · have hi : i = i3 := Fin.ext (by omega)
    rw [hi]; exact v3
  · have hi : i = i4 := Fin.ext (by omega)
    rw [hi]; exact v4

theorem mems {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (h23 : C2_3) :
    tau A ∈ D A 4 ∧ q A ∈ D A 4 ∧    Matrix.mulVec A (q A) ∈ D A 4 ∧
    (q A * Spec12.nodes A) ∈ D A 4 ∧ (tau A * tau A) ∈ D A 4 ∧ d A 4 ∈ D A 4 := by
  obtain ⟨-, ⟨-, -, hDE, hAD, -⟩, -, ⟨-, -, hD2, -⟩, ⟨-, hmono, hpow, hd, hDle⟩⟩ := h23 s A
  have t2 : tau A ∈ D A 2 := by
    rw [hD2]; exact Submodule.subset_span (Set.mem_singleton _)
  have q3 : q A ∈ D A 3 := hAD 2 (tau A) t2
  have a4 : Matrix.mulVec A (q A) ∈ D A 4 := hAD 3 (q A) q3
  have hc : Spec12.nodes A ∈ E A 1 := by
    have h := hpow 1 1 le_rfl
    rw [pow_one] at h
    exact h
  have cq : q A * Spec12.nodes A ∈ D A 4 := hDE 3 1 (q A) (Spec12.nodes A) q3 hc
  have tt : tau A * tau A ∈ D A 4 := hDE 2 2 (tau A) (tau A) t2 (hDle 2 t2)
  exact ⟨hmono 2 4 (by norm_num) t2, hmono 3 4 (by norm_num) q3, a4, cq, tt,
    hd 4 (by norm_num)⟩

set_option maxHeartbeats 800000 in
theorem rels {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (h38 : C3_8) (hK : K1Setting A)
    (i2 i3 i4 : Fin s) (e2 : (i2:ℕ) = 1) (e3 : (i3:ℕ) = 2) (e4 : (i4:ℕ) = 3) (u r σ : ℝ)
    (mt : tau A ∈ D A 4) (mq : q A ∈ D A 4) (ma : Matrix.mulVec A (q A) ∈ D A 4)
    (mcq : q A * Spec12.nodes A ∈ D A 4) (mtt : tau A * tau A ∈ D A 4)
    (md4 : d A 4 ∈ D A 4)
    (c3 : Spec12.nodes A i3 = u) (c4 : Spec12.nodes A i4 = 1)
    (t2 : tau A i2 = -(1/2)) (t3 : tau A i3 = 0) (t4 : tau A i4 = r + σ*u - 1/2)
    (q2 : q A i2 = 0) (q3 : q A i3 = -(u^2/4)) (q4 : q A i4 = -(r/2))
    (a2 : Matrix.mulVec A (q A) i2 = 0) (a3 : Matrix.mulVec A (q A) i3 = 0)
    (a4 : Matrix.mulVec A (q A) i4 = σ * -(u^2/4))
    (d42 : d A 4 i2 = -(1/4)) (d43 : d A 4 i3 = u^2/2 - u^4/4)
    (d44 : d A 4 i4 = r + σ*u^3 - 1/4)
    (hE : 2*r*(u-1) + σ*u*(3*u-2) = 0) :
    (∀ i, Matrix.mulVec A (q A) i4 * ((Spec12.nodes A i - u) * q A i)
        = (1-u) * q A i4 * Matrix.mulVec A (q A) i) ∧
    (∀ i, Matrix.mulVec A (q A) i4 * (tau A i * tau A i + 1/2 * tau A i)
        = tau A i4 * (tau A i4 + 1/2) * Matrix.mulVec A (q A) i) ∧
    (∀ i, d A 4 i = 1/2 * tau A i + (u^2-2) * q A i
        + (1-u) * Matrix.mulVec A (q A) i) := by
  have key : ∀ v : Fin s → ℝ, v ∈ D A 4 → v i2 = 0 → v i3 = 0 → v i4 = 0 →
      ∀ i, v i = 0 :=
    fun v hv v2 v3 v4 i => congrFun (vanish A h38 hK i2 i3 i4 e2 e3 e4 v hv v2 v3 v4) i
  refine ⟨fun i => ?_, fun i => ?_, fun i => ?_⟩
  · have h := key (Matrix.mulVec A (q A) i4 • (q A * Spec12.nodes A - u • q A)
        - ((1-u) * q A i4) • Matrix.mulVec A (q A))
      (Submodule.sub_mem _
        (Submodule.smul_mem _ _ (Submodule.sub_mem _ mcq (Submodule.smul_mem _ _ mq)))
        (Submodule.smul_mem _ _ ma))
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [q2, a2]; ring)
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [c3, a3]; ring)
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [c4]; ring)
      i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul] at h
    linear_combination h
  · have h := key (Matrix.mulVec A (q A) i4 • (tau A * tau A + (1/2:ℝ) • tau A)
        - (tau A i4 * (tau A i4 + 1/2)) • Matrix.mulVec A (q A))
      (Submodule.sub_mem _
        (Submodule.smul_mem _ _ (Submodule.add_mem _ mtt (Submodule.smul_mem _ _ mt)))
        (Submodule.smul_mem _ _ ma))
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [t2, a2]; ring)
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [t3, a3]; ring)
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        ring)
      i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul] at h
    linear_combination h
  · have h := key (d A 4 - (1/2:ℝ) • tau A - (u^2-2) • q A
        - (1-u) • Matrix.mulVec A (q A))
      (Submodule.sub_mem _
        (Submodule.sub_mem _ (Submodule.sub_mem _ md4 (Submodule.smul_mem _ _ mt))
          (Submodule.smul_mem _ _ mq))
        (Submodule.smul_mem _ _ ma))
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [d42, t2, q2, a2]; ring)
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [d43, t3, q3, a3]; ring)
      (by
        simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul]
        rw [d44, t4, q4, a4]; linear_combination (u+1)/4*hE)
      i
    simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, Pi.mul_apply, smul_eq_mul] at h
    linear_combination h

set_option maxHeartbeats 1600000 in
theorem core (h64 : C6_4) (h23 : C2_3) (h38 : C3_8) (h63 : C6_3) (s : ℕ)
    (A : Matrix (Fin s) (Fin s) ℝ) (hK : K1Setting A) (hS : ShapeAlpha2 A)
    (i2 : Fin s) (e2 : (i2:ℕ) = 1) (c2 : Spec12.nodes A i2 = 1) : False := by
  have hA := hK.expl
  have h5 : 5 ≤ s := by
    have h := hK.rows
    unfold RowsDistinct at h
    exact h.1
  have hrows : ∀ i j : Fin s, (i:ℕ) < 5 → (j:ℕ) < 5 → i ≠ j → A i ≠ A j := by
    have h := hK.rows
    unfold RowsDistinct at h
    exact h.2
  obtain ⟨i3, i4, e3, e4, hσ0, hτ3, hT4⟩ := hS
  have hτ4 : tau A i4 ≠ 0 := hT4
  obtain ⟨i1, e1⟩ : ∃ i : Fin s, (i:ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
  obtain ⟨i5, e5⟩ : ∃ i : Fin s, (i:ℕ) = 4 := ⟨⟨4, by omega⟩, rfl⟩
  -- first use of the table: c_4 = 1 and a_32 = u^2/2
  have hL0 : Letters A i2 i3 i4 1 (Spec12.nodes A i3) (Spec12.nodes A i4)
      (A i3 i2) (A i4 i2) (A i4 i3) :=
    ⟨e2, e3, e4, c2.symm, rfl, rfl, rfl, rfl, rfl⟩
  obtain ⟨-, ⟨-, hb0⟩, -, -, ⟨-, -, honT0⟩, -, -, -⟩ :=
    h64 s A hK i2 i3 i4 _ _ _ _ _ _ hL0
  have c4 : Spec12.nodes A i4 = 1 := honT0 i4 hT4
  have hp0 := (hb0 hτ3).2.1
  obtain ⟨u, hu⟩ : ∃ u : ℝ, u = Spec12.nodes A i3 := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ r : ℝ, r = A i4 i2 := ⟨_, rfl⟩
  obtain ⟨σ, hs⟩ : ∃ σ : ℝ, σ = A i4 i3 := ⟨_, rfl⟩
  have c3 : Spec12.nodes A i3 = u := hu.symm
  have hσ : σ ≠ 0 := by rw [hs]; exact hσ0
  have hL : Letters A i2 i3 i4 1 u 1 (u^2/2) r σ :=
    ⟨e2, e3, e4, c2.symm, hu, c4.symm, by rw [hp0, ← hu]; ring, hr, hs⟩
  -- second use, with normalised letters
  obtain ⟨-, ⟨-, hb⟩, ⟨-, hc⟩, hd, ⟨-, -, honT⟩,
    ⟨t2, -, t4, q2, q3, q4, a2, a3, a4, hdk⟩, -, -⟩ :=
    h64 s A hK i2 i3 i4 1 u 1 (u^2/2) r σ hL
  obtain ⟨hr1, -, hu0⟩ := hb hτ3
  have hE0 := hc hτ3
  have hD4 := hd hσ
  have t2' : tau A i2 = -(1/2) := by rw [t2]; ring
  have t4' : tau A i4 = r + σ*u - 1/2 := by rw [t4]; ring
  have q3' : q A i3 = -(u^2/4) := by rw [q3, t2']; ring
  have q4' : q A i4 = -(r/2) := by rw [q4, t2', hτ3]; ring
  have a4' : Matrix.mulVec A (q A) i4 = σ * -(u^2/4) := by rw [a4, q3']
  obtain ⟨dk2, dk3, dk4⟩ := hdk 4 (by norm_num)
  have d42 : d A 4 i2 = -(1/4) := by rw [dk2]; norm_num
  have d43 : d A 4 i3 = u^2/2 - u^4/4 := by rw [dk3]; norm_num
  have d44 : d A 4 i4 = r + σ*u^3 - 1/4 := by rw [dk4]; norm_num
  have hE : 2*r*(u-1) + σ*u*(3*u-2) = 0 := by linear_combination hE0
  have r1 : ∀ i, d A 3 i = 2/3 * tau A i + (4*u-6)/3 * q A i := fun i => by
    rw [hr1 i]; ring
  -- memberships and the first stage
  obtain ⟨mt, mq, ma, mcq, mtt, md4⟩ := mems A h23
  obtain ⟨-, -, hz⟩ := (h23 s A).1 hA i1 e1
  have tau1 : tau A i1 = 0 := hz 4 (tau A) mt
  have q1 : q A i1 = 0 := hz 4 (q A) mq
  have c1 : Spec12.nodes A i1 = 0 := by
    show ∑ j, A i1 j = 0
    exact Finset.sum_eq_zero (fun j _ => hA i1 j (Fin.le_def.mpr (by omega)))
  -- relations at all stages
  obtain ⟨r2, r3, r4⟩ := rels A h38 hK i2 i3 i4 e2 e3 e4 u r σ mt mq ma mcq mtt md4
    c3 c4 t2' hτ3 t4' q2 q3' q4' a2 a3 a4' d42 d43 d44 hE
  -- row 5
  obtain ⟨n5, τ5e, q5e, a5e, d35e, d45e⟩ :=
    evals A hA i5 i1 i2 i3 i4 (by omega) e1 e2 e3 e4
  have hhalf : u = 1/2 := by
    by_contra hne
    have key := alg u r σ (A i5 i1) (A i5 i2) (A i5 i3) (A i5 i4) (Spec12.nodes A i5)
      (tau A i5) (q A i5) (Matrix.mulVec A (q A) i5) (d A 3 i5) (d A 4 i5)
      (tau A i4) (q A i3) (q A i4) (Matrix.mulVec A (q A) i4)
      hu0 hσ hτ4 hE t4' q3' q4' a4 n5
      (by rw [τ5e, c1, c2, c3, c4]; ring)
      (by rw [q5e, tau1, t2', hτ3]; ring)
      (by rw [a5e, q1, q2]; ring)
      (by rw [d35e, c1, c2, c3, c4]; ring)
      (by rw [d45e, c1, c2, c3, c4]; ring)
      (fun h => honT i5 h) (r1 i5) (r2 i5) (r3 i5) (r4 i5) hne
    have hz1 : ∀ j, A i1 j = 0 := fun j => hA i1 j (Fin.le_def.mpr (by omega))
    have z22 : A i2 i2 = 0 := hA i2 i2 le_rfl
    have z23 : A i2 i3 = 0 := hA i2 i3 (Fin.le_def.mpr (by omega))
    have z24 : A i2 i4 = 0 := hA i2 i4 (Fin.le_def.mpr (by omega))
    have z33 : A i3 i3 = 0 := hA i3 i3 le_rfl
    have z34 : A i3 i4 = 0 := hA i3 i4 (Fin.le_def.mpr (by omega))
    have z44 : A i4 i4 = 0 := hA i4 i4 le_rfl
    have n2 := (evals A hA i2 i1 i2 i3 i4 (by omega) e1 e2 e3 e4).1
    have n3 := (evals A hA i3 i1 i2 i3 i4 (by omega) e1 e2 e3 e4).1
    have n4 := (evals A hA i4 i1 i2 i3 i4 (by omega) e1 e2 e3 e4).1
    have h21 : A i2 i1 = 1 := by linear_combination c2 - n2 - z22 - z23 - z24
    have h31 : A i3 i1 = u - u^2/2 := by
      linear_combination (-1)*hu - n3 + hL.hp - z33 - z34
    have h41 : A i4 i1 = 1 - r - σ := by linear_combination c4 - n4 + hr + hs - z44
    have hne5 : ∀ k : Fin s, (k:ℕ) < 4 → A i5 ≠ A k := fun k hk =>
      hrows i5 k (by omega) (by omega) (fun h => by have := congrArg Fin.val h; omega)
    rcases key with ⟨g1, g2, g3, g4⟩ | ⟨g1, g2, g3, g4⟩ | ⟨g1, g2, g3, g4⟩ | ⟨g1, g2, g3, g4⟩
    · exact hne5 i1 (by omega) (row_eq A hA i5 i1 i1 i2 i3 i4 e5 (by omega) e1 e2 e3 e4
        (g1.trans (hz1 i1).symm) (g2.trans (hz1 i2).symm) (g3.trans (hz1 i3).symm)
        (g4.trans (hz1 i4).symm))
    · exact hne5 i2 (by omega) (row_eq A hA i5 i2 i1 i2 i3 i4 e5 (by omega) e1 e2 e3 e4
        (g1.trans h21.symm) (g2.trans z22.symm) (g3.trans z23.symm) (g4.trans z24.symm))
    · exact hne5 i3 (by omega) (row_eq A hA i5 i3 i1 i2 i3 i4 e5 (by omega) e1 e2 e3 e4
        (g1.trans h31.symm) (g2.trans hL.hp) (g3.trans z33.symm) (g4.trans z34.symm))
    · exact hne5 i4 (by omega) (row_eq A hA i5 i4 i1 i2 i3 i4 e5 (by omega) e1 e2 e3 e4
        (g1.trans h41.symm) (g2.trans hr) (g3.trans hs) (g4.trans z44.symm))
  -- conclusion: the node lemma with gamma = u
  have hΔ : tau A i4 + 1/2 = σ/4 := by
    linear_combination t4' - hE + (2*r + σ*(3*u-1/2) + σ)*hhalf
  have hall : ∀ i, Spec12.nodes A i = 0 ∨ Spec12.nodes A i = u ∨
      Spec12.nodes A i = 2*u := by
    refine h63 s A hA u hu0 ?_
    intro v hv i hi1 hi2
    have hτi : tau A i = 0 := by
      by_contra h
      exact hi2 (by linear_combination honT i h - 2*hhalf)
    have hai : Matrix.mulVec A (q A) i = 0 := by
      have h := r3 i
      rw [hτi] at h
      have h' : tau A i4 * (tau A i4 + 1/2) * Matrix.mulVec A (q A) i = 0 := by
        linear_combination (-1)*h
      rcases mul_eq_zero.mp h' with k1 | k1
      · rcases mul_eq_zero.mp k1 with k2 | k2
        · exact absurd k2 hτ4
        · exact absurd (by linear_combination 4*k2 - 4*hΔ : σ = 0) hσ
      · exact k1
    have hqi : q A i = 0 := by
      have h := r2 i
      rw [hai, mul_zero] at h
      rcases mul_eq_zero.mp h with k1 | k1
      · exact absurd (by linear_combination (-4)*k1 + 4*a4' : σ * u^2 = 0)
          (mul_ne_zero hσ (pow_ne_zero 2 hu0))
      · rcases mul_eq_zero.mp k1 with k2 | k2
        · exact absurd (sub_eq_zero.mp k2) hi1
        · exact k2
    rw [hD4] at hv
    first
      | (obtain ⟨a, b, c, rfl⟩ := Submodule.mem_span_triple.mp hv
         simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
         rw [hτi, hqi, hai]
         ring)
      | (have hle : Submodule.span ℝ
             ({tau A, q A, Matrix.mulVec A (q A)} : Set (Fin s → ℝ))
             ≤ LinearMap.ker (LinearMap.proj i : (Fin s → ℝ) →ₗ[ℝ] ℝ) := by
           rw [Submodule.span_le]
           intro x hx
           simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
           rcases hx with rfl | rfl | rfl
           · exact LinearMap.mem_ker.mpr hτi
           · exact LinearMap.mem_ker.mpr hqi
           · exact LinearMap.mem_ker.mpr hai
         exact LinearMap.mem_ker.mp (hle hv))
  have hsub : Set.range (Spec12.nodes A) ⊆ ({0, u, 2*u} : Set ℝ) := by
    rintro x ⟨i, rfl⟩
    rcases hall i with h | h | h <;> simp [h]
  have hcard := Set.ncard_le_ncard hsub (Set.toFinite _)
  have k1 := Set.ncard_insert_le (0:ℝ) ({u, 2*u} : Set ℝ)
  have k2 := Set.ncard_insert_le u ({2*u} : Set ℝ)
  have k3 := Set.ncard_singleton (2*u)
  have hfive : 5 ≤ (Set.range (Spec12.nodes A)).ncard := hK.five
  omega

theorem main : Blueprint12.C6_2 → Blueprint12.C6_4 → Blueprint12.C2_3 → Blueprint12.C3_8 → Blueprint12.C6_3 → Blueprint12.C6_7 := by
  intro h62 h64 h23 h38 h63
  unfold Blueprint12.C6_7
  intro s A hK hS
  obtain ⟨i2, e2, ha⟩ := hK.c2
  obtain ⟨-, -, hn, -, -, -, -, -, hKiff, -, -, hSiff, -⟩ :=
    h62 s A (Spec12.nodes A i2) ha
  have c2 : Spec12.nodes ((Spec12.nodes A i2)⁻¹ • A) i2 = 1 := by
    rw [hn i2]; exact div_self ha
  exact core h64 h23 h38 h63 s _ (hKiff.mpr hK) (hSiff.mpr hS) i2 e2 c2
-- END of the proposed text

end T12_6_7
