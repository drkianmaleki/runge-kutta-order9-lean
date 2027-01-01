/-
Task T12-3.7 (track 12): D_3 and D_4 are onto at the first stages
Claim: Blueprint12.C3_7   using T12-2.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_3_7

-- BEGIN of the proposed text
theorem fin_ne {s : ℕ} (i j : Fin s) (h : (i : ℕ) ≠ (j : ℕ)) : i ≠ j :=
  fun e => h (congrArg Fin.val e)

theorem expl_zero {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : A i j = 0 := by
  have hij : i ≤ j := by
    first
      | exact Fin.le_def.mpr h
      | exact h
  exact hA i j hij

theorem expl_far {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (i : Fin s) (hi : (i : ℕ) ≤ 3) (j : Fin s)
    (hj0 : j ≠ i0) (hj1 : j ≠ i1) (hj2 : j ≠ i2) : A i j = 0 := by
  have e0 : (j : ℕ) ≠ 0 := fun h => hj0 (Fin.ext (by omega))
  have e1 : (j : ℕ) ≠ 1 := fun h => hj1 (Fin.ext (by omega))
  have e2 : (j : ℕ) ≠ 2 := fun h => hj2 (Fin.ext (by omega))
  exact expl_zero A hA i j (by omega)

theorem sum_three {s : ℕ} (f : Fin s → ℝ) (i0 i1 i2 : Fin s)
    (h01 : i0 ≠ i1) (h02 : i0 ≠ i2) (h12 : i1 ≠ i2)
    (hz : ∀ j : Fin s, j ≠ i0 → j ≠ i1 → j ≠ i2 → f j = 0) :
    ∑ j, f j = f i0 + f i1 + f i2 := by
  have hsub : ∑ j ∈ ({i0, i1, i2} : Finset (Fin s)), f j = ∑ j, f j := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro j _ hj
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hj
    exact hz j hj.1 hj.2.1 hj.2.2
  rw [← hsub, Finset.sum_insert, Finset.sum_insert, Finset.sum_singleton]
  · ring
  all_goals simp [h01, h02, h12]

theorem mv_three {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (v : Fin s → ℝ) (i : Fin s) (hi : (i : ℕ) ≤ 3) :
    Matrix.mulVec A v i = A i i0 * v i0 + A i i1 * v i1 + A i i2 * v i2 := by
  have key := sum_three (fun j => A i j * v j) i0 i1 i2
    (fin_ne i0 i1 (by omega)) (fin_ne i0 i2 (by omega)) (fin_ne i1 i2 (by omega))
    (by
      intro j hj0 hj1 hj2
      show A i j * v j = 0
      rw [expl_far A hA i0 i1 i2 h0 h1 h2 i hi j hj0 hj1 hj2, zero_mul])
  first
    | exact key
    | simpa [Matrix.mulVec, dotProduct] using key

theorem nodes_three {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (i : Fin s) (hi : (i : ℕ) ≤ 3) :
    Spec12.nodes A i = A i i0 + A i i1 + A i i2 := by
  have key := sum_three (fun j => A i j) i0 i1 i2
    (fin_ne i0 i1 (by omega)) (fin_ne i0 i2 (by omega)) (fin_ne i1 i2 (by omega))
    (by
      intro j hj0 hj1 hj2
      exact expl_far A hA i0 i1 i2 h0 h1 h2 i hi j hj0 hj1 hj2)
  first
    | exact key
    | simpa [Spec12.nodes] using key

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      Matrix.mulVec A (Spec12.nodes A) i - (1 / 2 : ℝ) * (Spec12.nodes A i) ^ 2 := by
  first
    | rfl
    | simp only [Blueprint12.tau, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]

theorem tau_three {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (i : Fin s) (hi : (i : ℕ) ≤ 3) :
    Blueprint12.tau A i =
      A i i0 * Spec12.nodes A i0 + A i i1 * Spec12.nodes A i1 + A i i2 * Spec12.nodes A i2
        - (1 / 2 : ℝ) * (Spec12.nodes A i) ^ 2 := by
  rw [tau_apply, mv_three A hA i0 i1 i2 h0 h1 h2 (Spec12.nodes A) i hi]

theorem row_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (i k : Fin s) (hi : (i : ℕ) ≤ 3) (hk : (k : ℕ) ≤ 3)
    (e0 : A i i0 = A k i0) (e1 : A i i1 = A k i1) (e2 : A i i2 = A k i2) : A i = A k := by
  funext j
  by_cases hj0 : j = i0
  · rw [hj0]; exact e0
  · by_cases hj1 : j = i1
    · rw [hj1]; exact e1
    · by_cases hj2 : j = i2
      · rw [hj2]; exact e2
      · rw [expl_far A hA i0 i1 i2 h0 h1 h2 i hi j hj0 hj1 hj2,
          expl_far A hA i0 i1 i2 h0 h1 h2 k hk j hj0 hj1 hj2]

theorem sq_eq_zero_real {a : ℝ} (h : a ^ 2 = 0) : a = 0 :=
  mul_self_eq_zero.mp (by linear_combination h)

theorem onto2 {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (i1 i2 : Fin s) (p q : Fin s → ℝ)
    (hp : p ∈ V) (hq : q ∈ V) (hp1 : p i1 ≠ 0) (hq1 : q i1 = 0) (hq2 : q i2 ≠ 0)
    (y2 y3 : ℝ) : ∃ v : Fin s → ℝ, v ∈ V ∧ v i1 = y2 ∧ v i2 = y3 := by
  obtain ⟨k, hk⟩ : ∃ k : ℝ, k * p i1 = 1 := ⟨(p i1)⁻¹, inv_mul_cancel₀ hp1⟩
  obtain ⟨l, hl⟩ : ∃ l : ℝ, l * q i2 = 1 := ⟨(q i2)⁻¹, inv_mul_cancel₀ hq2⟩
  refine ⟨(y2 * k) • p + ((y3 - y2 * k * p i2) * l) • q,
    V.add_mem (V.smul_mem _ hp) (V.smul_mem _ hq), ?_, ?_⟩
  · simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination y2 * hk + ((y3 - y2 * k * p i2) * l) * hq1
  · simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    linear_combination (y3 - y2 * k * p i2) * hl

theorem alg_core (a21 a31 a32 a41 a42 a43 x y t2 t3 t4 : ℝ) (h2 : a21 ≠ 0)
    (R13 : ¬(a31 = 0 ∧ a32 = 0)) (R23 : ¬(a31 = a21 ∧ a32 = 0))
    (R14 : ¬(a41 = 0 ∧ a42 = 0 ∧ a43 = 0)) (R24 : ¬(a41 = a21 ∧ a42 = 0 ∧ a43 = 0))
    (R34 : ¬(a41 = a31 ∧ a42 = a32 ∧ a43 = 0))
    (ht2 : t2 = -(a21 ^ 2 / 2)) (ht3 : t3 = a32 * a21 - (a31 + a32) ^ 2 / 2)
    (ht4 : t4 = a42 * a21 + a43 * (a31 + a32) - (a41 + a42 + a43) ^ 2 / 2)
    (e1 : a43 = 0) (e2 : a42 = y * a32)
    (e3 : (a41 + a42 + a43) * x = x * a21)
    (e4 : (a41 + a42 + a43) * y = y * (a31 + a32))
    (e5 : t4 = x * t2 + y * t3) (e6 : t4 ^ 2 = x * t2 ^ 2 + y * t3 ^ 2) : False := by
  subst ht2 ht3 ht4 e1 e2
  by_cases hx : x = 0
  · by_cases hy : y = 0
    · subst hx hy
      have h41 : a41 = 0 := sq_eq_zero_real (by linear_combination (-2 : ℝ) * e5)
      exact R14 ⟨h41, by ring, rfl⟩
    · subst hx
      have h4 : y * (a41 + y * a32 - (a31 + a32)) = 0 := by linear_combination e4
      have hc : a41 + y * a32 - (a31 + a32) = 0 := (mul_eq_zero.mp h4).resolve_left hy
      have hk : (y - 1) * (a31 + a32) ^ 2 = 0 := by
        linear_combination 2 * e5 + (a41 + y * a32 + a31 + a32) * hc
      rcases mul_eq_zero.mp hk with h | h
      · have hy1 : y = 1 := by linear_combination h
        subst hy1
        exact R34 ⟨by linear_combination hc, by ring, rfl⟩
      · have h3 : a31 + a32 = 0 := sq_eq_zero_real h
        have h41 : a41 = -(y * a32) := by linear_combination hc + h3
        subst h41
        have h31 : a31 = -a32 := by linear_combination h3
        subst h31
        have hk2 : y * (y - 1) * (a32 * a21) ^ 2 = 0 := by linear_combination e6
        rcases mul_eq_zero.mp hk2 with h' | h'
        · rcases mul_eq_zero.mp h' with h'' | h''
          · exact hy h''
          · have hy1 : y = 1 := by linear_combination h''
            subst hy1
            exact R34 ⟨by ring, by ring, rfl⟩
        · have h5 : a32 * a21 = 0 := sq_eq_zero_real h'
          have h32 : a32 = 0 := (mul_eq_zero.mp h5).resolve_right h2
          exact R13 ⟨by linarith, h32⟩
  · have h3' : x * (a41 + y * a32 - a21) = 0 := by linear_combination e3
    have hc2 : a41 + y * a32 - a21 = 0 := (mul_eq_zero.mp h3').resolve_left hx
    by_cases hy : y = 0
    · subst hy
      exact R24 ⟨by linear_combination hc2, by ring, rfl⟩
    · have h4 : y * (a41 + y * a32 - (a31 + a32)) = 0 := by linear_combination e4
      have hc : a41 + y * a32 - (a31 + a32) = 0 := (mul_eq_zero.mp h4).resolve_left hy
      have h41 : a41 = a21 - y * a32 := by linear_combination hc2
      subst h41
      have h31 : a31 = a21 - a32 := by linear_combination (-1 : ℝ) * hc
      subst h31
      have h1 : (x + y - 1) * a21 ^ 2 = 0 := by linear_combination 2 * e5
      have hxy : x + y - 1 = 0 := by
        rcases mul_eq_zero.mp h1 with h | h
        · exact h
        · exact absurd (sq_eq_zero_real h) h2
      have hk : y * (y - 1) * (a32 * a21) ^ 2 = 0 := by
        linear_combination e6 + (a21 ^ 2 / 2) ^ 2 * hxy
      rcases mul_eq_zero.mp hk with h | h
      · rcases mul_eq_zero.mp h with h' | h'
        · exact hy h'
        · exact hx (by linear_combination hxy - h')
      · have h5 : a32 * a21 = 0 := sq_eq_zero_real h
        have h32 : a32 = 0 := (mul_eq_zero.mp h5).resolve_right h2
        exact R23 ⟨by linarith, h32⟩

theorem basics {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2) :
    Spec12.nodes A i0 = 0 ∧ Spec12.nodes A i1 = A i1 i0 ∧
    Spec12.nodes A i2 = A i2 i0 + A i2 i1 ∧
    Blueprint12.tau A i0 = 0 ∧
    Blueprint12.tau A i1 = -((A i1 i0) ^ 2 / 2) ∧
    Blueprint12.tau A i2 = A i2 i1 * A i1 i0 - (A i2 i0 + A i2 i1) ^ 2 / 2 := by
  have z00 : A i0 i0 = 0 := expl_zero A hA i0 i0 (by omega)
  have z01 : A i0 i1 = 0 := expl_zero A hA i0 i1 (by omega)
  have z02 : A i0 i2 = 0 := expl_zero A hA i0 i2 (by omega)
  have z11 : A i1 i1 = 0 := expl_zero A hA i1 i1 (by omega)
  have z12 : A i1 i2 = 0 := expl_zero A hA i1 i2 (by omega)
  have z22 : A i2 i2 = 0 := expl_zero A hA i2 i2 (by omega)
  have c0 : Spec12.nodes A i0 = 0 := by
    have h := nodes_three A hA i0 i1 i2 h0 h1 h2 i0 (by omega)
    linear_combination h + z00 + z01 + z02
  have c1 : Spec12.nodes A i1 = A i1 i0 := by
    have h := nodes_three A hA i0 i1 i2 h0 h1 h2 i1 (by omega)
    linear_combination h + z11 + z12
  have c2 : Spec12.nodes A i2 = A i2 i0 + A i2 i1 := by
    have h := nodes_three A hA i0 i1 i2 h0 h1 h2 i2 (by omega)
    linear_combination h + z22
  have t0 : Blueprint12.tau A i0 = 0 := by
    have h := tau_three A hA i0 i1 i2 h0 h1 h2 i0 (by omega)
    rw [h, c0, z00, z01, z02]; ring
  have t1 : Blueprint12.tau A i1 = -((A i1 i0) ^ 2 / 2) := by
    have h := tau_three A hA i0 i1 i2 h0 h1 h2 i1 (by omega)
    rw [h, c0, c1, z11, z12]; ring
  have t2 : Blueprint12.tau A i2 = A i2 i1 * A i1 i0 - (A i2 i0 + A i2 i1) ^ 2 / 2 := by
    have h := tau_three A hA i0 i1 i2 h0 h1 h2 i2 (by omega)
    rw [h, c0, c1, c2, z22]; ring
  exact ⟨c0, c1, c2, t0, t1, t2⟩

theorem level3 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (hc1 : Spec12.nodes A i1 ≠ 0)
    (r02 : A i0 ≠ A i2) (r12 : A i1 ≠ A i2)
    (htau : Blueprint12.tau A ∈ Blueprint12.D A 3)
    (hAtau : Matrix.mulVec A (Blueprint12.tau A) ∈ Blueprint12.D A 3)
    (hctau : Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A 3)
    (y2 y3 : ℝ) :
    ∃ v : Fin s → ℝ, v ∈ Blueprint12.D A 3 ∧ v i1 = y2 ∧ v i2 = y3 := by
  have z00 : A i0 i0 = 0 := expl_zero A hA i0 i0 (by omega)
  have z01 : A i0 i1 = 0 := expl_zero A hA i0 i1 (by omega)
  have z02 : A i0 i2 = 0 := expl_zero A hA i0 i2 (by omega)
  have z11 : A i1 i1 = 0 := expl_zero A hA i1 i1 (by omega)
  have z12 : A i1 i2 = 0 := expl_zero A hA i1 i2 (by omega)
  have z22 : A i2 i2 = 0 := expl_zero A hA i2 i2 (by omega)
  obtain ⟨c0, c1, c2, t0, t1, t2⟩ := basics A hA i0 i1 i2 h0 h1 h2
  have t1ne : Blueprint12.tau A i1 ≠ 0 := by
    intro h
    have hz : A i1 i0 = 0 :=
      sq_eq_zero_real (by linear_combination (-2 : ℝ) * h + 2 * t1)
    exact hc1 (c1.trans hz)
  have q1 : Matrix.mulVec A (Blueprint12.tau A) i1 = 0 := by
    have h := mv_three A hA i0 i1 i2 h0 h1 h2 (Blueprint12.tau A) i1 (by omega)
    linear_combination h + (A i1 i0) * t0 + (Blueprint12.tau A i1) * z11
      + (Blueprint12.tau A i2) * z12
  have q2 : Matrix.mulVec A (Blueprint12.tau A) i2 = A i2 i1 * Blueprint12.tau A i1 := by
    have h := mv_three A hA i0 i1 i2 h0 h1 h2 (Blueprint12.tau A) i2 (by omega)
    linear_combination h + (A i2 i0) * t0 + (Blueprint12.tau A i2) * z22
  by_cases ha : A i2 i1 = 0
  · have hw : Blueprint12.tau A * Spec12.nodes A - (Spec12.nodes A i1) • Blueprint12.tau A
        ∈ Blueprint12.D A 3 :=
      (Blueprint12.D A 3).sub_mem hctau ((Blueprint12.D A 3).smul_mem _ htau)
    have hval : ∀ i : Fin s,
        (Blueprint12.tau A * Spec12.nodes A - (Spec12.nodes A i1) • Blueprint12.tau A) i =
          Blueprint12.tau A i * Spec12.nodes A i - Spec12.nodes A i1 * Blueprint12.tau A i := by
      intro i
      first
        | rfl
        | simp only [Pi.sub_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]
    refine onto2 (Blueprint12.D A 3) i1 i2 (Blueprint12.tau A) _ htau hw t1ne ?_ ?_ y2 y3
    · rw [hval]; ring
    · rw [hval]
      intro h
      rw [t2, c2, c1, ha] at h
      have h' : A i2 i0 * A i2 i0 * (A i2 i0 - A i1 i0) = 0 := by
        linear_combination (-2 : ℝ) * h
      rcases mul_eq_zero.mp h' with e | e
      · have e' : A i2 i0 = 0 := mul_self_eq_zero.mp e
        exact r02 (row_eq A hA i0 i1 i2 h0 h1 h2 i0 i2 (by omega) (by omega)
          (by rw [z00, e']) (by rw [z01, ha]) (by rw [z02, z22]))
      · have e' : A i2 i0 = A i1 i0 := by linear_combination e
        exact r12 (row_eq A hA i0 i1 i2 h0 h1 h2 i1 i2 (by omega) (by omega)
          e'.symm (by rw [z11, ha]) (by rw [z12, z22]))
  · refine onto2 (Blueprint12.D A 3) i1 i2 (Blueprint12.tau A)
      (Matrix.mulVec A (Blueprint12.tau A)) htau hAtau t1ne q1 ?_ y2 y3
    rw [q2]
    exact mul_ne_zero ha t1ne

theorem level4 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i0 i1 i2 i3 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3)
    (hc1 : Spec12.nodes A i1 ≠ 0)
    (r02 : A i0 ≠ A i2) (r12 : A i1 ≠ A i2) (r03 : A i0 ≠ A i3) (r13 : A i1 ≠ A i3)
    (r23 : A i2 ≠ A i3)
    (u uu : Fin s → ℝ) (hu : u ∈ Blueprint12.D A 4) (huu : uu ∈ Blueprint12.D A 4)
    (u0 : u i0 = 0) (u1 : u i1 = 1) (u2 : u i2 = 0)
    (uu0 : uu i0 = 0) (uu1 : uu i1 = 0) (uu2 : uu i2 = 1)
    (hAu : Matrix.mulVec A u ∈ Blueprint12.D A 4)
    (hAuu : Matrix.mulVec A uu ∈ Blueprint12.D A 4)
    (hcu : u * Spec12.nodes A ∈ Blueprint12.D A 4)
    (hcuu : uu * Spec12.nodes A ∈ Blueprint12.D A 4)
    (htau : Blueprint12.tau A ∈ Blueprint12.D A 4)
    (htt : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 4)
    (y2 y3 y4 : ℝ) :
    ∃ v : Fin s → ℝ, v ∈ Blueprint12.D A 4 ∧ v i1 = y2 ∧ v i2 = y3 ∧ v i3 = y4 := by
  by_cases hex : ∃ w : Fin s → ℝ, w ∈ Blueprint12.D A 4 ∧
      w i3 ≠ u i3 * w i1 + uu i3 * w i2
  · obtain ⟨w, hw, hne⟩ := hex
    have hd : w i3 - (u i3 * w i1 + uu i3 * w i2) ≠ 0 := sub_ne_zero.mpr hne
    obtain ⟨l, hl⟩ : ∃ l : ℝ, l * (w i3 - (u i3 * w i1 + uu i3 * w i2)) = 1 :=
      ⟨(w i3 - (u i3 * w i1 + uu i3 * w i2))⁻¹, inv_mul_cancel₀ hd⟩
    refine ⟨y2 • u + y3 • uu
        + ((y4 - y2 * u i3 - y3 * uu i3) * l) • (w - w i1 • u - w i2 • uu), ?_, ?_, ?_, ?_⟩
    · exact (Blueprint12.D A 4).add_mem
        ((Blueprint12.D A 4).add_mem ((Blueprint12.D A 4).smul_mem _ hu)
          ((Blueprint12.D A 4).smul_mem _ huu))
        ((Blueprint12.D A 4).smul_mem _
          ((Blueprint12.D A 4).sub_mem
            ((Blueprint12.D A 4).sub_mem hw ((Blueprint12.D A 4).smul_mem _ hu))
            ((Blueprint12.D A 4).smul_mem _ huu)))
    · simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination (y2 - (y4 - y2 * u i3 - y3 * uu i3) * l * w i1) * u1 +
        (y3 - (y4 - y2 * u i3 - y3 * uu i3) * l * w i2) * uu1
    · simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination (y2 - (y4 - y2 * u i3 - y3 * uu i3) * l * w i1) * u2 +
        (y3 - (y4 - y2 * u i3 - y3 * uu i3) * l * w i2) * uu2
    · simp only [Pi.add_apply, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      linear_combination (y4 - y2 * u i3 - y3 * uu i3) * hl
  · exfalso
    have H : ∀ w : Fin s → ℝ, w ∈ Blueprint12.D A 4 →
        w i3 = u i3 * w i1 + uu i3 * w i2 := by
      intro w hw
      by_contra hne
      exact hex ⟨w, hw, hne⟩
    have z00 : A i0 i0 = 0 := expl_zero A hA i0 i0 (by omega)
    have z01 : A i0 i1 = 0 := expl_zero A hA i0 i1 (by omega)
    have z02 : A i0 i2 = 0 := expl_zero A hA i0 i2 (by omega)
    have z11 : A i1 i1 = 0 := expl_zero A hA i1 i1 (by omega)
    have z12 : A i1 i2 = 0 := expl_zero A hA i1 i2 (by omega)
    have z22 : A i2 i2 = 0 := expl_zero A hA i2 i2 (by omega)
    obtain ⟨c0, c1, c2, t0, t1, t2⟩ := basics A hA i0 i1 i2 h0 h1 h2
    have c3 : Spec12.nodes A i3 = A i3 i0 + A i3 i1 + A i3 i2 :=
      nodes_three A hA i0 i1 i2 h0 h1 h2 i3 (by omega)
    have t3 : Blueprint12.tau A i3 =
        A i3 i1 * A i1 i0 + A i3 i2 * (A i2 i0 + A i2 i1)
          - (A i3 i0 + A i3 i1 + A i3 i2) ^ 2 / 2 := by
      have h := tau_three A hA i0 i1 i2 h0 h1 h2 i3 (by omega)
      rw [h, c0, c1, c2, c3]; ring
    have a1 : Matrix.mulVec A uu i1 = 0 := by
      have h := mv_three A hA i0 i1 i2 h0 h1 h2 uu i1 (by omega)
      linear_combination h + (A i1 i0) * uu0 + (uu i1) * z11 + (uu i2) * z12
    have a2 : Matrix.mulVec A uu i2 = 0 := by
      have h := mv_three A hA i0 i1 i2 h0 h1 h2 uu i2 (by omega)
      linear_combination h + (A i2 i0) * uu0 + (A i2 i1) * uu1 + (uu i2) * z22
    have a3 : Matrix.mulVec A uu i3 = A i3 i2 := by
      have h := mv_three A hA i0 i1 i2 h0 h1 h2 uu i3 (by omega)
      linear_combination h + (A i3 i0) * uu0 + (A i3 i1) * uu1 + (A i3 i2) * uu2
    have e1 : A i3 i2 = 0 := by
      have hH := H (Matrix.mulVec A uu) hAuu
      linear_combination hH - a3 + (u i3) * a1 + (uu i3) * a2
    have b1 : Matrix.mulVec A u i1 = 0 := by
      have h := mv_three A hA i0 i1 i2 h0 h1 h2 u i1 (by omega)
      linear_combination h + (A i1 i0) * u0 + (u i1) * z11 + (u i2) * z12
    have b2 : Matrix.mulVec A u i2 = A i2 i1 := by
      have h := mv_three A hA i0 i1 i2 h0 h1 h2 u i2 (by omega)
      linear_combination h + (A i2 i0) * u0 + (A i2 i1) * u1 + (u i2) * z22
    have b3 : Matrix.mulVec A u i3 = A i3 i1 := by
      have h := mv_three A hA i0 i1 i2 h0 h1 h2 u i3 (by omega)
      linear_combination h + (A i3 i0) * u0 + (A i3 i1) * u1 + (A i3 i2) * u2
    have e2 : A i3 i1 = uu i3 * A i2 i1 := by
      have hH := H (Matrix.mulVec A u) hAu
      linear_combination hH - b3 + (u i3) * b1 + (uu i3) * b2
    have e3 : (A i3 i0 + A i3 i1 + A i3 i2) * u i3 = u i3 * A i1 i0 := by
      have hH : u i3 * Spec12.nodes A i3 =
          u i3 * (u i1 * Spec12.nodes A i1) + uu i3 * (u i2 * Spec12.nodes A i2) := by
        have h := H (u * Spec12.nodes A) hcu
        first
          | exact h
          | (simp only [Pi.mul_apply] at h; exact h)
      rw [u1, u2, c3, c1] at hH
      linear_combination hH
    have e4 : (A i3 i0 + A i3 i1 + A i3 i2) * uu i3 = uu i3 * (A i2 i0 + A i2 i1) := by
      have hH : uu i3 * Spec12.nodes A i3 =
          u i3 * (uu i1 * Spec12.nodes A i1) + uu i3 * (uu i2 * Spec12.nodes A i2) := by
        have h := H (uu * Spec12.nodes A) hcuu
        first
          | exact h
          | (simp only [Pi.mul_apply] at h; exact h)
      rw [uu1, uu2, c3, c2] at hH
      linear_combination hH
    have e5 : Blueprint12.tau A i3 =
        u i3 * Blueprint12.tau A i1 + uu i3 * Blueprint12.tau A i2 :=
      H (Blueprint12.tau A) htau
    have e6 : Blueprint12.tau A i3 ^ 2 =
        u i3 * Blueprint12.tau A i1 ^ 2 + uu i3 * Blueprint12.tau A i2 ^ 2 := by
      have hH : Blueprint12.tau A i3 * Blueprint12.tau A i3 =
          u i3 * (Blueprint12.tau A i1 * Blueprint12.tau A i1)
            + uu i3 * (Blueprint12.tau A i2 * Blueprint12.tau A i2) := by
        have h := H (Blueprint12.tau A * Blueprint12.tau A) htt
        first
          | exact h
          | (simp only [Pi.mul_apply] at h; exact h)
      linear_combination hH
    have h21 : A i1 i0 ≠ 0 := fun h => hc1 (c1.trans h)
    have R13 : ¬(A i2 i0 = 0 ∧ A i2 i1 = 0) := fun h =>
      r02 (row_eq A hA i0 i1 i2 h0 h1 h2 i0 i2 (by omega) (by omega)
        (by rw [z00, h.1]) (by rw [z01, h.2]) (by rw [z02, z22]))
    have R23 : ¬(A i2 i0 = A i1 i0 ∧ A i2 i1 = 0) := fun h =>
      r12 (row_eq A hA i0 i1 i2 h0 h1 h2 i1 i2 (by omega) (by omega)
        h.1.symm (by rw [z11, h.2]) (by rw [z12, z22]))
    have R14 : ¬(A i3 i0 = 0 ∧ A i3 i1 = 0 ∧ A i3 i2 = 0) := fun h =>
      r03 (row_eq A hA i0 i1 i2 h0 h1 h2 i0 i3 (by omega) (by omega)
        (by rw [z00, h.1]) (by rw [z01, h.2.1]) (by rw [z02, h.2.2]))
    have R24 : ¬(A i3 i0 = A i1 i0 ∧ A i3 i1 = 0 ∧ A i3 i2 = 0) := fun h =>
      r13 (row_eq A hA i0 i1 i2 h0 h1 h2 i1 i3 (by omega) (by omega)
        h.1.symm (by rw [z11, h.2.1]) (by rw [z12, h.2.2]))
    have R34 : ¬(A i3 i0 = A i2 i0 ∧ A i3 i1 = A i2 i1 ∧ A i3 i2 = 0) := fun h =>
      r23 (row_eq A hA i0 i1 i2 h0 h1 h2 i2 i3 (by omega) (by omega)
        h.1.symm h.2.1.symm (by rw [z22, h.2.2]))
    exact alg_core (A i1 i0) (A i2 i0) (A i2 i1) (A i3 i0) (A i3 i1) (A i3 i2)
      (u i3) (uu i3) (Blueprint12.tau A i1) (Blueprint12.tau A i2) (Blueprint12.tau A i3)
      h21 R13 R23 R14 R24 R34 t1 t2 t3 e1 e2 e3 e4 e5 e6

theorem main : Blueprint12.C2_3 → Blueprint12.C3_7 := by
  intro h23
  unfold Blueprint12.C3_7
  intro s A hA hc2
  unfold Blueprint12.C2_3 at h23
  obtain ⟨ha, hb, _, hd, hadd⟩ := h23 s A
  obtain ⟨_, _, hDE, hAD, _⟩ := hb
  obtain ⟨_, _, hD2, _⟩ := hd
  obtain ⟨_, hDmono, hcpow, _, hDsubE⟩ := hadd
  unfold Blueprint12.SecondNodeNe at hc2
  obtain ⟨i1, hi1, hc1⟩ := hc2
  have hcE : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    have h := hcpow 1 1 (le_refl 1)
    rwa [pow_one] at h
  have htau2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have htauE : Blueprint12.tau A ∈ Blueprint12.E A 2 := hDsubE 2 htau2
  have htau3 : Blueprint12.tau A ∈ Blueprint12.D A 3 := hDmono 2 3 (by norm_num) htau2
  have htau4 : Blueprint12.tau A ∈ Blueprint12.D A 4 := hDmono 2 4 (by norm_num) htau2
  have hAtau : Matrix.mulVec A (Blueprint12.tau A) ∈ Blueprint12.D A 3 :=
    hAD 2 (Blueprint12.tau A) htau2
  have hctau : Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A 3 :=
    hDE 2 1 (Blueprint12.tau A) (Spec12.nodes A) htau2 hcE
  have htt : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 4 :=
    hDE 2 2 (Blueprint12.tau A) (Blueprint12.tau A) htau2 htauE
  refine ⟨?_, ?_⟩
  · intro hrows y2 y3
    unfold Blueprint12.RowsDistinct at hrows
    obtain ⟨hs, hdist⟩ := hrows
    obtain ⟨i0, h0⟩ : ∃ i : Fin s, (i : ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
    obtain ⟨i2, h2⟩ : ∃ i : Fin s, (i : ℕ) = 2 := ⟨⟨2, by omega⟩, rfl⟩
    have r02 : A i0 ≠ A i2 :=
      hdist i0 i2 (by omega) (by omega) (fin_ne i0 i2 (by omega))
    have r12 : A i1 ≠ A i2 :=
      hdist i1 i2 (by omega) (by omega) (fin_ne i1 i2 (by omega))
    obtain ⟨v, hv, hv1, hv2⟩ :=
      level3 A hA i0 i1 i2 h0 hi1 h2 hc1 r02 r12 htau3 hAtau hctau y2 y3
    refine ⟨v, hv, fun i => ⟨fun hi => ?_, fun hi => ?_⟩⟩
    · have e : i = i1 := Fin.ext (by omega)
      rw [e]; exact hv1
    · have e : i = i2 := Fin.ext (by omega)
      rw [e]; exact hv2
  · intro hrows y2 y3 y4
    unfold Blueprint12.RowsDistinct at hrows
    obtain ⟨hs, hdist⟩ := hrows
    obtain ⟨i0, h0⟩ : ∃ i : Fin s, (i : ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
    obtain ⟨i2, h2⟩ : ∃ i : Fin s, (i : ℕ) = 2 := ⟨⟨2, by omega⟩, rfl⟩
    obtain ⟨i3, h3⟩ : ∃ i : Fin s, (i : ℕ) = 3 := ⟨⟨3, by omega⟩, rfl⟩
    have r02 : A i0 ≠ A i2 :=
      hdist i0 i2 (by omega) (by omega) (fin_ne i0 i2 (by omega))
    have r12 : A i1 ≠ A i2 :=
      hdist i1 i2 (by omega) (by omega) (fin_ne i1 i2 (by omega))
    have r03 : A i0 ≠ A i3 :=
      hdist i0 i3 (by omega) (by omega) (fin_ne i0 i3 (by omega))
    have r13 : A i1 ≠ A i3 :=
      hdist i1 i3 (by omega) (by omega) (fin_ne i1 i3 (by omega))
    have r23 : A i2 ≠ A i3 :=
      hdist i2 i3 (by omega) (by omega) (fin_ne i2 i3 (by omega))
    have L3 := level3 A hA i0 i1 i2 h0 hi1 h2 hc1 r02 r12 htau3 hAtau hctau
    obtain ⟨u, hu, u1, u2⟩ := L3 1 0
    obtain ⟨uu, huu, uu1, uu2⟩ := L3 0 1
    have u0 : u i0 = 0 := (ha hA i0 h0).2.2 3 u hu
    have uu0 : uu i0 = 0 := (ha hA i0 h0).2.2 3 uu huu
    have hu4 : u ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) hu
    have huu4 : uu ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) huu
    have hAu : Matrix.mulVec A u ∈ Blueprint12.D A 4 := hAD 3 u hu
    have hAuu : Matrix.mulVec A uu ∈ Blueprint12.D A 4 := hAD 3 uu huu
    have hcu : u * Spec12.nodes A ∈ Blueprint12.D A 4 :=
      hDE 3 1 u (Spec12.nodes A) hu hcE
    have hcuu : uu * Spec12.nodes A ∈ Blueprint12.D A 4 :=
      hDE 3 1 uu (Spec12.nodes A) huu hcE
    obtain ⟨v, hv, hv1, hv2, hv3⟩ :=
      level4 A hA i0 i1 i2 i3 h0 hi1 h2 h3 hc1 r02 r12 r03 r13 r23
        u uu hu4 huu4 u0 u1 u2 uu0 uu1 uu2 hAu hAuu hcu hcuu htau4 htt y2 y3 y4
    refine ⟨v, hv, fun i => ⟨fun hi => ?_, fun hi => ?_, fun hi => ?_⟩⟩
    · have e : i = i1 := Fin.ext (by omega)
      rw [e]; exact hv1
    · have e : i = i2 := Fin.ext (by omega)
      rw [e]; exact hv2
    · have e : i = i3 := Fin.ext (by omega)
      rw [e]; exact hv3
-- END of the proposed text

end T12_3_7
