/-
Task T12-6.4 (track 12): the four shapes
Claim: Blueprint12.C6_4   using T12-2.3, T12-3.8
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_6_4

-- BEGIN of the proposed text
structure Stg {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i1 i2 i3 i4 : Fin s) : Prop where
  hE : Spec12.Explicit A
  h1 : (i1 : ℕ) = 0
  h2 : (i2 : ℕ) = 1
  h3 : (i3 : ℕ) = 2
  h4 : (i4 : ℕ) = 3

theorem aux_sq_zero (x : ℝ) (h : x ^ 2 = 0) : x = 0 := by
  by_contra hx
  exact pow_ne_zero 2 hx h

theorem aux_div_mul (x t : ℝ) (ht : t ≠ 0) : x / t * t = x := by
  first
    | exact div_mul_cancel₀ x ht
    | field_simp
    | (rw [div_eq_mul_inv, mul_assoc, inv_mul_cancel₀ ht, mul_one])

theorem solve1 (t y : ℝ) (ht : t ≠ 0) : ∃ α : ℝ, α * t = y :=
  ⟨y / t, aux_div_mul y t ht⟩

theorem alg_b2 (a lam dd2 tt2 qq2 : ℝ) (hd : dd2 = -(a ^ 3 / 3))
    (ht : tt2 = -(1 / 2) * a ^ 2) (hq : qq2 = 0) :
    dd2 = 2 / 3 * a * tt2 + lam * qq2 := by
  subst hd ht hq
  ring

theorem alg_b3T (a u p dd3 tt2 tt3 qq3 : ℝ) (hua : u = a)
    (hd : dd3 = p * a ^ 2 - u ^ 3 / 3)
    (ht2 : tt2 = -(1 / 2) * a ^ 2) (ht3 : tt3 = p * a - 1 / 2 * u ^ 2)
    (hq3 : qq3 = p * tt2) :
    dd3 = 2 / 3 * a * tt3 + -(2 / 3) * qq3 := by
  subst hd hq3 ht2 ht3 hua
  ring

theorem alg_b3N (a u p lam dd3 tt2 tt3 qq3 : ℝ)
    (hlam : lam * (3 * a) = 4 * u - 6 * a)
    (hd : dd3 = p * a ^ 2 - u ^ 3 / 3) (ht2 : tt2 = -(1 / 2) * a ^ 2)
    (ht3 : tt3 = p * a - 1 / 2 * u ^ 2) (hq3 : qq3 = p * tt2) (h0 : tt3 = 0) :
    dd3 = 2 / 3 * a * tt3 + lam * qq3 := by
  subst hd hq3 ht2 ht3
  linear_combination (p * a / 6) * hlam + (2 / 3 * (u - a)) * h0

theorem alg_cT (a u v p r σ dd4 tt2 tt3 tt4 qq4 : ℝ)
    (hd4 : dd4 = r * a ^ 2 + σ * u ^ 2 - v ^ 3 / 3)
    (ht2 : tt2 = -(1 / 2) * a ^ 2) (ht3 : tt3 = p * a - 1 / 2 * u ^ 2)
    (ht4 : tt4 = r * a + σ * u - 1 / 2 * v ^ 2) (hq4 : qq4 = r * tt2 + σ * tt3)
    (hua : u = a) (H : dd4 = 2 / 3 * a * tt4 - 2 / 3 * qq4) :
    2 * σ * a * p = v ^ 2 * (v - a) := by
  subst hd4 hq4 ht2 ht3 ht4 hua
  linear_combination 3 * H

theorem alg_cN (a u v p r σ lam dd4 tt2 tt3 tt4 qq4 : ℝ)
    (hlam : lam * (3 * a) = 4 * u - 6 * a)
    (hd4 : dd4 = r * a ^ 2 + σ * u ^ 2 - v ^ 3 / 3)
    (ht2 : tt2 = -(1 / 2) * a ^ 2) (ht3 : tt3 = p * a - 1 / 2 * u ^ 2)
    (ht4 : tt4 = r * a + σ * u - 1 / 2 * v ^ 2) (hq4 : qq4 = r * tt2 + σ * tt3)
    (h0 : tt3 = 0) (H : dd4 = 2 / 3 * a * tt4 + lam * qq4) :
    2 * a * r * (u - a) + σ * u * (3 * u - 2 * a) = v ^ 2 * (v - a) := by
  subst hd4 hq4 ht2 ht4 ht3
  linear_combination 3 * H - (r * a / 2) * hlam + (3 * lam * σ) * h0

theorem alg_p (a u p : ℝ) (ha : a ≠ 0) (h0 : p * a - 1 / 2 * u ^ 2 = 0) :
    p = u ^ 2 / (2 * a) := by
  have h2a : (2 : ℝ) * a ≠ 0 := mul_ne_zero (by norm_num) ha
  rw [eq_div_iff h2a]
  linear_combination 2 * h0

theorem alg_u (a u p : ℝ) (ha : a ≠ 0) (hp : p ≠ 0)
    (h0 : p * a - 1 / 2 * u ^ 2 = 0) : u ≠ 0 := by
  intro hu
  have h : p * a = 0 := by
    rw [hu] at h0
    linear_combination h0
  exact mul_ne_zero hp ha h

theorem fin_le {s : ℕ} (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : i ≤ j := by
  first
    | exact Fin.le_def.mpr h
    | exact h

theorem fin_ne {s : ℕ} (i j : Fin s) (h : (i : ℕ) ≠ (j : ℕ)) : i ≠ j := by
  intro e
  apply h
  rw [e]

theorem expl_zero {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : A i j = 0 :=
  hE i j (fin_le i j h)

theorem sum3 {s : ℕ} (g : Fin s → ℝ) (i1 i2 i3 : Fin s)
    (h12 : i1 ≠ i2) (h13 : i1 ≠ i3) (h23 : i2 ≠ i3)
    (h0 : ∀ j : Fin s, j ≠ i1 → j ≠ i2 → j ≠ i3 → g j = 0) :
    (∑ j : Fin s, g j) = g i1 + g i2 + g i3 := by
  have hsub : ∀ j ∈ (Finset.univ : Finset (Fin s)),
      j ∉ ({i1, i2, i3} : Finset (Fin s)) → g j = 0 := by
    intro j _ hj
    apply h0 j
    · intro e
      apply hj
      first
        | (rw [e]; simp)
        | simp [e]
    · intro e
      apply hj
      first
        | (rw [e]; simp)
        | simp [e]
    · intro e
      apply hj
      first
        | (rw [e]; simp)
        | simp [e]
  have e := Finset.sum_subset (Finset.subset_univ ({i1, i2, i3} : Finset (Fin s))) hsub
  have n1 : i1 ∉ ({i2, i3} : Finset (Fin s)) := by simp [h12, h13]
  have n2 : i2 ∉ ({i3} : Finset (Fin s)) := by simp [h23]
  refine e.symm.trans ?_
  rw [Finset.sum_insert n1, Finset.sum_insert n2, Finset.sum_singleton]
  ring

theorem mv_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (f : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A f i = ∑ j : Fin s, A i j * f j := by
  first
    | rfl
    | simp [Matrix.mulVec, dotProduct]

theorem row_sum {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    (S : Stg A i1 i2 i3 i4) (i : Fin s) (hi : (i : ℕ) ≤ 3) (g : Fin s → ℝ) :
    (∑ j : Fin s, A i j * g j) = A i i1 * g i1 + A i i2 * g i2 + A i i3 * g i3 := by
  have h1 := S.h1
  have h2 := S.h2
  have h3 := S.h3
  have h12 : i1 ≠ i2 := fin_ne i1 i2 (by omega)
  have h13 : i1 ≠ i3 := fin_ne i1 i3 (by omega)
  have h23 : i2 ≠ i3 := fin_ne i2 i3 (by omega)
  have hz : ∀ j : Fin s, j ≠ i1 → j ≠ i2 → j ≠ i3 → A i j * g j = 0 := by
    intro j hj1 hj2 hj3
    have hj : 3 ≤ (j : ℕ) := by
      by_contra hlt
      have c : (j : ℕ) = 0 ∨ (j : ℕ) = 1 ∨ (j : ℕ) = 2 := by omega
      rcases c with c | c | c
      · exact hj1 (Fin.ext (by omega))
      · exact hj2 (Fin.ext (by omega))
      · exact hj3 (Fin.ext (by omega))
    have hA : A i j = 0 := expl_zero S.hE i j (by omega)
    rw [hA, zero_mul]
  exact sum3 (fun j => A i j * g j) i1 i2 i3 h12 h13 h23 hz

theorem mv_row {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    (S : Stg A i1 i2 i3 i4) (i : Fin s) (hi : (i : ℕ) ≤ 3) (f : Fin s → ℝ) :
    Matrix.mulVec A f i = A i i1 * f i1 + A i i2 * f i2 + A i i3 * f i3 :=
  (mv_apply A f i).trans (row_sum S i hi f)

theorem nodes_row {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    (S : Stg A i1 i2 i3 i4) (i : Fin s) (hi : (i : ℕ) ≤ 3) :
    Spec12.nodes A i = A i i1 + A i i2 + A i i3 := by
  have h := row_sum S i hi (fun _ => (1 : ℝ))
  first
    | (simp only [mul_one] at h; exact h)
    | (simp at h; exact h)
    | simpa [Spec12.nodes] using h

theorem mv_one {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    (S : Stg A i1 i2 i3 i4) (f : Fin s → ℝ) : Matrix.mulVec A f i1 = 0 := by
  have h1 := S.h1
  refine (mv_apply A f i1).trans ?_
  apply Finset.sum_eq_zero
  intro j _
  have hA : A i1 j = 0 := expl_zero S.hE i1 j (by omega)
  rw [hA, zero_mul]

theorem nodes_one {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    (S : Stg A i1 i2 i3 i4) : Spec12.nodes A i1 = 0 := by
  have h1 := S.h1
  show (∑ j : Fin s, A i1 j) = 0
  apply Finset.sum_eq_zero
  intro j _
  exact expl_zero S.hE i1 j (by omega)

theorem ent {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) :
    A i2 i1 = a ∧ A i3 i1 = u - p ∧ A i4 i1 = v - r - σ ∧ A i2 i2 = 0 ∧
      A i2 i3 = 0 ∧ A i3 i3 = 0 ∧ A i3 i2 = p ∧ A i4 i2 = r ∧ A i4 i3 = σ := by
  have h1 := S.h1
  have h2 := S.h2
  have h3 := S.h3
  have h4 := S.h4
  have z22 : A i2 i2 = 0 := expl_zero S.hE i2 i2 (le_refl _)
  have z23 : A i2 i3 = 0 := expl_zero S.hE i2 i3 (by omega)
  have z33 : A i3 i3 = 0 := expl_zero S.hE i3 i3 (le_refl _)
  have n2 := nodes_row S i2 (by omega)
  have n3 := nodes_row S i3 (by omega)
  have n4 := nodes_row S i4 (by omega)
  have ea := L.ha
  have eu := L.hu
  have ev := L.hv
  have ep := L.hp
  have er := L.hr
  have es := L.hs
  refine ⟨?_, ?_, ?_, z22, z23, z33, ep.symm, er.symm, es.symm⟩
  · linear_combination (-1 : ℝ) * ea - n2 - z22 - z23
  · linear_combination (-1 : ℝ) * eu - n3 + ep - z33
  · linear_combination (-1 : ℝ) * ev - n4 + er + es

theorem mv_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) (f : Fin s → ℝ) :
    Matrix.mulVec A f i2 = a * f i1 ∧
    Matrix.mulVec A f i3 = (u - p) * f i1 + p * f i2 ∧
    Matrix.mulVec A f i4 = (v - r - σ) * f i1 + r * f i2 + σ * f i3 := by
  obtain ⟨e21, e31, e41, z22, z23, z33, e32, e42, e43⟩ := ent S L
  have h2 := S.h2
  have h3 := S.h3
  have h4 := S.h4
  have m2 := mv_row S i2 (by omega) f
  have m3 := mv_row S i3 (by omega) f
  have m4 := mv_row S i4 (by omega) f
  refine ⟨?_, ?_, ?_⟩
  · linear_combination m2 + f i1 * e21 + f i2 * z22 + f i3 * z23
  · linear_combination m3 + f i1 * e31 + f i2 * e32 + f i3 * z33
  · linear_combination m4 + f i1 * e41 + f i2 * e42 + f i3 * e43

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      Matrix.mulVec A (Spec12.nodes A) i - 1 / 2 * Spec12.nodes A i ^ 2 := by
  first
    | rfl
    | simp only [Blueprint12.tau, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]
    | simp [Blueprint12.tau]

theorem q_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.q A i = Matrix.mulVec A (Blueprint12.tau A) i := by
  first
    | rfl
    | simp [Blueprint12.q]

theorem d_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) (i : Fin s) :
    Blueprint12.d A k i =
      Matrix.mulVec A (Spec12.nodes A ^ (k - 1)) i - 1 / (k : ℝ) * Spec12.nodes A i ^ k := by
  first
    | rfl
    | simp only [Blueprint12.d, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]
    | simp [Blueprint12.d]

theorem memT_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    i ∈ Blueprint12.T A ↔ Blueprint12.tau A i ≠ 0 := by
  first
    | exact Iff.rfl
    | simp [Blueprint12.T]

theorem tau_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) :
    Blueprint12.tau A i1 = 0 ∧
    Blueprint12.tau A i2 = -(1 / 2) * a ^ 2 ∧
    Blueprint12.tau A i3 = p * a - 1 / 2 * u ^ 2 ∧
    Blueprint12.tau A i4 = r * a + σ * u - 1 / 2 * v ^ 2 := by
  obtain ⟨m2, m3, m4⟩ := mv_vals S L (Spec12.nodes A)
  have c1 := nodes_one S
  have m1 := mv_one S (Spec12.nodes A)
  have ea := L.ha
  have eu := L.hu
  have ev := L.hv
  have e1 := tau_apply A i1
  have e2 := tau_apply A i2
  have e3 := tau_apply A i3
  have e4 := tau_apply A i4
  rw [c1] at e1
  rw [← ea] at e2
  rw [← eu] at e3
  rw [← ev] at e4
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination e1 + m1
  · linear_combination e2 + m2 + a * c1
  · linear_combination e3 + m3 + (u - p) * c1 - p * ea
  · linear_combination e4 + m4 + (v - r - σ) * c1 - r * ea - σ * eu

theorem q_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) :
    Blueprint12.q A i1 = 0 ∧
    Blueprint12.q A i2 = 0 ∧
    Blueprint12.q A i3 = p * Blueprint12.tau A i2 ∧
    Blueprint12.q A i4 = r * Blueprint12.tau A i2 + σ * Blueprint12.tau A i3 := by
  obtain ⟨m2, m3, m4⟩ := mv_vals S L (Blueprint12.tau A)
  obtain ⟨t1, -, -, -⟩ := tau_vals S L
  have e1 : Blueprint12.q A i1 = 0 :=
    (q_apply A i1).trans (mv_one S (Blueprint12.tau A))
  have e2 := q_apply A i2
  have e3 := q_apply A i3
  have e4 := q_apply A i4
  refine ⟨e1, ?_, ?_, ?_⟩
  · linear_combination e2 + m2 + a * t1
  · linear_combination e3 + m3 + (u - p) * t1
  · linear_combination e4 + m4 + (v - r - σ) * t1

theorem aq_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) :
    Matrix.mulVec A (Blueprint12.q A) i2 = 0 ∧
    Matrix.mulVec A (Blueprint12.q A) i3 = 0 ∧
    Matrix.mulVec A (Blueprint12.q A) i4 = σ * Blueprint12.q A i3 := by
  obtain ⟨m2, m3, m4⟩ := mv_vals S L (Blueprint12.q A)
  obtain ⟨q1, q2, -, -⟩ := q_vals S L
  refine ⟨?_, ?_, ?_⟩
  · linear_combination m2 + a * q1
  · linear_combination m3 + (u - p) * q1 + p * q2
  · linear_combination m4 + (v - r - σ) * q1 + r * q2

theorem d_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) (k : ℕ) (hk : 2 ≤ k) :
    Blueprint12.d A k i2 = -(a ^ k / (k : ℝ)) ∧
    Blueprint12.d A k i3 = p * a ^ (k - 1) - u ^ k / (k : ℝ) ∧
    Blueprint12.d A k i4 = r * a ^ (k - 1) + σ * u ^ (k - 1) - v ^ k / (k : ℝ) := by
  obtain ⟨m2, m3, m4⟩ := mv_vals S L (Spec12.nodes A ^ (k - 1))
  have c1 := nodes_one S
  have ea := L.ha
  have eu := L.hu
  have ev := L.hv
  have hk1 : k - 1 ≠ 0 := by omega
  have p1 : (Spec12.nodes A ^ (k - 1)) i1 = 0 := by
    have h : Spec12.nodes A i1 ^ (k - 1) = 0 := by
      rw [c1]
      exact zero_pow hk1
    first
      | exact h
      | (rw [Pi.pow_apply]; exact h)
      | simpa using h
  have p2 : (Spec12.nodes A ^ (k - 1)) i2 = a ^ (k - 1) := by
    have h : Spec12.nodes A i2 ^ (k - 1) = a ^ (k - 1) := by rw [← ea]
    first
      | exact h
      | (rw [Pi.pow_apply]; exact h)
      | simpa using h
  have p3 : (Spec12.nodes A ^ (k - 1)) i3 = u ^ (k - 1) := by
    have h : Spec12.nodes A i3 ^ (k - 1) = u ^ (k - 1) := by rw [← eu]
    first
      | exact h
      | (rw [Pi.pow_apply]; exact h)
      | simpa using h
  have e2 := d_apply A k i2
  have e3 := d_apply A k i3
  have e4 := d_apply A k i4
  rw [← ea] at e2
  rw [← eu] at e3
  rw [← ev] at e4
  refine ⟨?_, ?_, ?_⟩
  · linear_combination e2 + m2 + a * p1
  · linear_combination e3 + m3 + (u - p) * p1 + p * p2
  · linear_combination e4 + m4 + (v - r - σ) * p1 + r * p2 + σ * p3

theorem d3_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ) :
    Blueprint12.d A 3 i2 = -(a ^ 3 / 3) ∧
    Blueprint12.d A 3 i3 = p * a ^ 2 - u ^ 3 / 3 ∧
    Blueprint12.d A 3 i4 = r * a ^ 2 + σ * u ^ 2 - v ^ 3 / 3 := by
  have h := d_vals S L 3 (by norm_num)
  have e1 : (3 : ℕ) - 1 = 2 := rfl
  have e2 : ((3 : ℕ) : ℝ) = 3 := by norm_num
  first
    | (rw [e1, e2] at h; exact h)
    | (simp only [e1, e2] at h; exact h)
    | (norm_num at h; exact h)
    | simpa using h

theorem setting_facts {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (hK : Blueprint12.K1Setting A)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ)
    (t2 : Blueprint12.tau A i2 = -(1 / 2) * a ^ 2) :
    a ≠ 0 ∧ i2 ∈ Blueprint12.T A ∧
      (∀ i : Fin s, i ∈ Blueprint12.T A → Spec12.nodes A i = a) := by
  have ha : a ≠ 0 := by
    have hc : ∃ i : Fin s, (i : ℕ) = 1 ∧ Spec12.nodes A i ≠ 0 := hK.c2
    obtain ⟨i, hi, hne⟩ := hc
    have h2 := L.h2
    have e : i = i2 := Fin.ext (by omega)
    rw [e] at hne
    intro h0
    exact hne (L.ha.symm.trans h0)
  have hT2 : i2 ∈ Blueprint12.T A := by
    refine (memT_iff A i2).mpr ?_
    intro h
    have h' : a ^ 2 = 0 := by linear_combination (-2 : ℝ) * h + (2 : ℝ) * t2
    exact ha (aux_sq_zero a h')
  refine ⟨ha, hT2, ?_⟩
  intro i hi
  have hm : (Spec12.nodes A '' Blueprint12.T A).ncard = 1 := hK.m1
  obtain ⟨x, hx⟩ := Set.ncard_eq_one.mp hm
  have m1 : Spec12.nodes A i ∈ Spec12.nodes A '' Blueprint12.T A :=
    Set.mem_image_of_mem (Spec12.nodes A) hi
  have m2 : Spec12.nodes A i2 ∈ Spec12.nodes A '' Blueprint12.T A :=
    Set.mem_image_of_mem (Spec12.nodes A) hT2
  rw [hx] at m1 m2
  have k1 : Spec12.nodes A i = x := Set.mem_singleton_iff.mp m1
  have k2 : Spec12.nodes A i2 = x := Set.mem_singleton_iff.mp m2
  exact (k1.trans k2.symm).trans L.ha.symm

theorem row_ext {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    {i1 i2 : Fin s} (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (i k : Fin s)
    (hi : (i : ℕ) ≤ 2) (hk : (k : ℕ) ≤ 2)
    (e1 : A i i1 = A k i1) (e2 : A i i2 = A k i2) : A i = A k := by
  funext j
  by_cases hj1 : (j : ℕ) = 0
  · have e : j = i1 := Fin.ext (by omega)
    rw [e]
    exact e1
  · by_cases hj2 : (j : ℕ) = 1
    · have e : j = i2 := Fin.ext (by omega)
      rw [e]
      exact e2
    · have za : A i j = 0 := expl_zero hE i j (by omega)
      have zb : A k j = 0 := expl_zero hE k j (by omega)
      exact za.trans zb.symm

theorem p_ne_zero {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i1 i2 i3 i4 : Fin s}
    {a u v p r σ : ℝ} (hK : Blueprint12.K1Setting A) (S : Stg A i1 i2 i3 i4)
    (L : Blueprint12.Letters A i2 i3 i4 a u v p r σ)
    (hTa : ∀ i : Fin s, i ∈ Blueprint12.T A → Spec12.nodes A i = a) : p ≠ 0 := by
  intro hp0
  obtain ⟨e21, e31, e41, z22, z23, z33, e32, e42, e43⟩ := ent S L
  obtain ⟨t1, t2, t3, t4⟩ := tau_vals S L
  have h1 := S.h1
  have h2 := S.h2
  have h3 := S.h3
  have hR : 5 ≤ s ∧ ∀ i j : Fin s, (i : ℕ) < 5 → (j : ℕ) < 5 → i ≠ j → A i ≠ A j :=
    hK.rows
  obtain ⟨hs5, hrows⟩ := hR
  by_cases hT : Blueprint12.tau A i3 = 0
  · have hT' : p * a - 1 / 2 * u ^ 2 = 0 := t3.symm.trans hT
    have hu0 : u = 0 :=
      aux_sq_zero u (by linear_combination (-2 : ℝ) * hT' + (2 * a) * hp0)
    have z11 : A i1 i1 = 0 := expl_zero S.hE i1 i1 (le_refl _)
    have z12 : A i1 i2 = 0 := expl_zero S.hE i1 i2 (by omega)
    have r1 : A i3 i1 = A i1 i1 := by linear_combination e31 - z11 + hu0 - hp0
    have r2 : A i3 i2 = A i1 i2 := by linear_combination e32 - z12 + hp0
    have hrow : A i3 = A i1 :=
      row_ext S.hE h1 h2 i3 i1 (by omega) (by omega) r1 r2
    exact hrows i3 i1 (by omega) (by omega) (fin_ne i3 i1 (by omega)) hrow
  · have hua : u = a := L.hu.trans (hTa i3 ((memT_iff A i3).mpr hT))
    have r1 : A i3 i1 = A i2 i1 := by linear_combination e31 - e21 + hua - hp0
    have r2 : A i3 i2 = A i2 i2 := by linear_combination e32 - z22 + hp0
    have hrow : A i3 = A i2 :=
      row_ext S.hE h1 h2 i3 i2 (by omega) (by omega) r1 r2
    exact hrows i3 i2 (by omega) (by omega) (fin_ne i3 i2 (by omega)) hrow

theorem rows_mono {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {n k : ℕ}
    (h : Blueprint12.RowsDistinct A n) (hk : k ≤ n) : Blueprint12.RowsDistinct A k := by
  unfold Blueprint12.RowsDistinct at h ⊢
  obtain ⟨h1, h2⟩ := h
  exact ⟨by omega, fun i j hi hj hij => h2 i j (by omega) (by omega) hij⟩

theorem det3 {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (h38 : Blueprint12.C3_8)
    (hK : Blueprint12.K1Setting A) {i2 i3 : Fin s}
    (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) :
    ∀ z : Fin s → ℝ, z ∈ Blueprint12.D A 3 → z i2 = 0 → z i3 = 0 → z = 0 := by
  intro z hz z2 z3
  have hr3 : Blueprint12.RowsDistinct A 3 := rows_mono hK.rows (by norm_num)
  have h := (h38 s A hK.expl hK.c2).2 hr3 hK.dimD3 z hz
  apply h
  intro i
  refine ⟨?_, ?_⟩
  · intro hi
    have e : i = i2 := Fin.ext (by omega)
    rw [e]
    exact z2
  · intro hi
    have e : i = i3 := Fin.ext (by omega)
    rw [e]
    exact z3

theorem det4 {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (h38 : Blueprint12.C3_8)
    (hK : Blueprint12.K1Setting A) {i2 i3 i4 : Fin s}
    (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3) :
    ∀ z : Fin s → ℝ, z ∈ Blueprint12.D A 4 → z i2 = 0 → z i3 = 0 → z i4 = 0 → z = 0 := by
  intro z hz z2 z3 z4
  have hr4 : Blueprint12.RowsDistinct A 4 := rows_mono hK.rows (by norm_num)
  have h := (h38 s A hK.expl hK.c2).1 hr4 hK.dimD4 z hz
  apply h
  intro i
  refine ⟨?_, ?_, ?_⟩
  · intro hi
    have e : i = i2 := Fin.ext (by omega)
    rw [e]
    exact z2
  · intro hi
    have e : i = i3 := Fin.ext (by omega)
    rw [e]
    exact z3
  · intro hi
    have e : i = i4 := Fin.ext (by omega)
    rw [e]
    exact z4

theorem mems {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (h23 : Blueprint12.C2_3) :
    Blueprint12.tau A ∈ Blueprint12.D A 3 ∧ Blueprint12.q A ∈ Blueprint12.D A 3 ∧
    Blueprint12.tau A ∈ Blueprint12.D A 4 ∧ Blueprint12.q A ∈ Blueprint12.D A 4 ∧
    Matrix.mulVec A (Blueprint12.q A) ∈ Blueprint12.D A 4 ∧
    Blueprint12.d A 3 ∈ Blueprint12.D A 3 := by
  obtain ⟨-, ⟨-, -, -, hAD, -⟩, -, ⟨-, -, hD2, -⟩, ⟨-, hmono, -, hd, -⟩⟩ := h23 s A
  have t2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have t3 : Blueprint12.tau A ∈ Blueprint12.D A 3 := hmono 2 3 (by norm_num) t2
  have q3' := hAD 2 (Blueprint12.tau A) t2
  have q3 : Blueprint12.q A ∈ Blueprint12.D A 3 := by
    first
      | exact q3'
      | simpa [Blueprint12.q] using q3'
  have t4 : Blueprint12.tau A ∈ Blueprint12.D A 4 := hmono 3 4 (by norm_num) t3
  have q4 : Blueprint12.q A ∈ Blueprint12.D A 4 := hmono 3 4 (by norm_num) q3
  have aq4' := hAD 3 (Blueprint12.q A) q3
  have aq4 : Matrix.mulVec A (Blueprint12.q A) ∈ Blueprint12.D A 4 := by
    first
      | exact aq4'
      | simpa using aq4'
  exact ⟨t3, q3, t4, q4, aq4, hd 3 (by norm_num)⟩

theorem comb2_apply {s : ℕ} (x y : Fin s → ℝ) (α β : ℝ) (i : Fin s) :
    (α • x + β • y) i = α * x i + β * y i := by
  first
    | rfl
    | simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    | simp

theorem sub_comb2_apply {s : ℕ} (w x y : Fin s → ℝ) (α β : ℝ) (i : Fin s) :
    (w - (α • x + β • y)) i = w i - (α * x i + β * y i) := by
  first
    | rfl
    | simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    | simp

theorem sub_comb3_apply {s : ℕ} (w x y z : Fin s → ℝ) (α β γ : ℝ) (i : Fin s) :
    (w - (α • x + β • y + γ • z)) i = w i - (α * x i + β * y i + γ * z i) := by
  first
    | rfl
    | simp only [Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
    | simp

theorem rep2 {s : ℕ} (Dm : Submodule ℝ (Fin s → ℝ)) (i2 i3 : Fin s)
    (hdet : ∀ z : Fin s → ℝ, z ∈ Dm → z i2 = 0 → z i3 = 0 → z = 0)
    (w x y : Fin s → ℝ) (hw : w ∈ Dm) (hx : x ∈ Dm) (hy : y ∈ Dm) (α β : ℝ)
    (e2 : w i2 = α * x i2 + β * y i2) (e3 : w i3 = α * x i3 + β * y i3) :
    w = α • x + β • y := by
  have hm : w - (α • x + β • y) ∈ Dm := by
    first
      | exact Dm.sub_mem hw (Dm.add_mem (Dm.smul_mem α hx) (Dm.smul_mem β hy))
      | exact sub_mem hw (add_mem (Dm.smul_mem α hx) (Dm.smul_mem β hy))
  have k2 : (w - (α • x + β • y)) i2 = 0 :=
    (sub_comb2_apply w x y α β i2).trans (sub_eq_zero.mpr e2)
  have k3 : (w - (α • x + β • y)) i3 = 0 :=
    (sub_comb2_apply w x y α β i3).trans (sub_eq_zero.mpr e3)
  exact sub_eq_zero.mp (hdet _ hm k2 k3)

theorem rep3 {s : ℕ} (Dm : Submodule ℝ (Fin s → ℝ)) (i2 i3 i4 : Fin s)
    (hdet : ∀ z : Fin s → ℝ, z ∈ Dm → z i2 = 0 → z i3 = 0 → z i4 = 0 → z = 0)
    (w x y z : Fin s → ℝ) (hw : w ∈ Dm) (hx : x ∈ Dm) (hy : y ∈ Dm) (hz : z ∈ Dm)
    (α β γ : ℝ)
    (e2 : w i2 = α * x i2 + β * y i2 + γ * z i2)
    (e3 : w i3 = α * x i3 + β * y i3 + γ * z i3)
    (e4 : w i4 = α * x i4 + β * y i4 + γ * z i4) :
    w = α • x + β • y + γ • z := by
  have hm : w - (α • x + β • y + γ • z) ∈ Dm := by
    first
      | exact Dm.sub_mem hw
          (Dm.add_mem (Dm.add_mem (Dm.smul_mem α hx) (Dm.smul_mem β hy)) (Dm.smul_mem γ hz))
      | exact sub_mem hw
          (add_mem (add_mem (Dm.smul_mem α hx) (Dm.smul_mem β hy)) (Dm.smul_mem γ hz))
  have k2 : (w - (α • x + β • y + γ • z)) i2 = 0 :=
    (sub_comb3_apply w x y z α β γ i2).trans (sub_eq_zero.mpr e2)
  have k3 : (w - (α • x + β • y + γ • z)) i3 = 0 :=
    (sub_comb3_apply w x y z α β γ i3).trans (sub_eq_zero.mpr e3)
  have k4 : (w - (α • x + β • y + γ • z)) i4 = 0 :=
    (sub_comb3_apply w x y z α β γ i4).trans (sub_eq_zero.mpr e4)
  exact sub_eq_zero.mp (hdet _ hm k2 k3 k4)

theorem mem_pair_left {M : Type} (x y : M) : x ∈ ({x, y} : Set M) := by
  first
    | simp
    | exact Set.mem_insert _ _

theorem mem_pair_right {M : Type} (x y : M) : y ∈ ({x, y} : Set M) := by
  first
    | simp
    | exact Set.mem_insert_of_mem _ (Set.mem_singleton _)

theorem mem_tri_1 {M : Type} (x y z : M) : x ∈ ({x, y, z} : Set M) := by
  first
    | simp
    | exact Set.mem_insert _ _

theorem mem_tri_2 {M : Type} (x y z : M) : y ∈ ({x, y, z} : Set M) := by
  first
    | simp
    | exact Set.mem_insert_of_mem _ (Set.mem_insert _ _)

theorem mem_tri_3 {M : Type} (x y z : M) : z ∈ ({x, y, z} : Set M) := by
  first
    | simp
    | exact Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ (Set.mem_singleton _))

theorem span2_eq {s : ℕ} (Dm : Submodule ℝ (Fin s → ℝ)) (i2 i3 : Fin s)
    (hdet : ∀ z : Fin s → ℝ, z ∈ Dm → z i2 = 0 → z i3 = 0 → z = 0)
    (x y : Fin s → ℝ) (hx : x ∈ Dm) (hy : y ∈ Dm)
    (hx2 : x i2 ≠ 0) (hy2 : y i2 = 0) (hy3 : y i3 ≠ 0) :
    Dm = Submodule.span ℝ ({x, y} : Set (Fin s → ℝ)) := by
  apply le_antisymm
  · intro w hw
    obtain ⟨α, hα⟩ := solve1 (x i2) (w i2) hx2
    obtain ⟨β, hβ⟩ := solve1 (y i3) (w i3 - α * x i3) hy3
    have e := rep2 Dm i2 i3 hdet w x y hw hx hy α β
      (by linear_combination (-1 : ℝ) * hα - β * hy2)
      (by linear_combination (-1 : ℝ) * hβ)
    rw [e]
    exact Submodule.add_mem _
      (Submodule.smul_mem _ α (Submodule.subset_span (mem_pair_left x y)))
      (Submodule.smul_mem _ β (Submodule.subset_span (mem_pair_right x y)))
  · apply Submodule.span_le.mpr
    intro t ht
    have ht' : t = x ∨ t = y := by simpa using ht
    rcases ht' with h | h
    · rw [h]
      exact hx
    · rw [h]
      exact hy

theorem span3_eq {s : ℕ} (Dm : Submodule ℝ (Fin s → ℝ)) (i2 i3 i4 : Fin s)
    (hdet : ∀ z : Fin s → ℝ, z ∈ Dm → z i2 = 0 → z i3 = 0 → z i4 = 0 → z = 0)
    (x y z : Fin s → ℝ) (hx : x ∈ Dm) (hy : y ∈ Dm) (hz : z ∈ Dm)
    (hx2 : x i2 ≠ 0) (hy2 : y i2 = 0) (hy3 : y i3 ≠ 0)
    (hz2 : z i2 = 0) (hz3 : z i3 = 0) (hz4 : z i4 ≠ 0) :
    Dm = Submodule.span ℝ ({x, y, z} : Set (Fin s → ℝ)) := by
  apply le_antisymm
  · intro w hw
    obtain ⟨α, hα⟩ := solve1 (x i2) (w i2) hx2
    obtain ⟨β, hβ⟩ := solve1 (y i3) (w i3 - α * x i3) hy3
    obtain ⟨γ, hγ⟩ := solve1 (z i4) (w i4 - α * x i4 - β * y i4) hz4
    have e := rep3 Dm i2 i3 i4 hdet w x y z hw hx hy hz α β γ
      (by linear_combination (-1 : ℝ) * hα - β * hy2 - γ * hz2)
      (by linear_combination (-1 : ℝ) * hβ - γ * hz3)
      (by linear_combination (-1 : ℝ) * hγ)
    rw [e]
    exact Submodule.add_mem _
      (Submodule.add_mem _
        (Submodule.smul_mem _ α (Submodule.subset_span (mem_tri_1 x y z)))
        (Submodule.smul_mem _ β (Submodule.subset_span (mem_tri_2 x y z))))
      (Submodule.smul_mem _ γ (Submodule.subset_span (mem_tri_3 x y z)))
  · apply Submodule.span_le.mpr
    intro t ht
    have ht' : t = x ∨ t = y ∨ t = z := by simpa using ht
    rcases ht' with h | h | h
    · rw [h]
      exact hx
    · rw [h]
      exact hy
    · rw [h]
      exact hz

theorem partB {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} {i2 i3 : Fin s} {a : ℝ}
    (hdet : ∀ z : Fin s → ℝ, z ∈ Blueprint12.D A 3 → z i2 = 0 → z i3 = 0 → z = 0)
    (hτ : Blueprint12.tau A ∈ Blueprint12.D A 3)
    (hq : Blueprint12.q A ∈ Blueprint12.D A 3)
    (hd : Blueprint12.d A 3 ∈ Blueprint12.D A 3) (lam : ℝ)
    (e2 : Blueprint12.d A 3 i2 =
      2 / 3 * a * Blueprint12.tau A i2 + lam * Blueprint12.q A i2)
    (e3 : Blueprint12.d A 3 i3 =
      2 / 3 * a * Blueprint12.tau A i3 + lam * Blueprint12.q A i3)
    (i : Fin s) :
    Blueprint12.d A 3 i = 2 / 3 * a * Blueprint12.tau A i + lam * Blueprint12.q A i := by
  have e := rep2 (Blueprint12.D A 3) i2 i3 hdet (Blueprint12.d A 3) (Blueprint12.tau A)
    (Blueprint12.q A) hd hτ hq (2 / 3 * a) lam e2 e3
  have e' := congrFun e i
  exact e'.trans (comb2_apply (Blueprint12.tau A) (Blueprint12.q A) (2 / 3 * a) lam i)

theorem shapes {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i3 i4 : Fin s)
    (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3) :
    Blueprint12.ShapeBeta A ∨ Blueprint12.ShapeAlpha1 A ∨ Blueprint12.ShapeAlpha2 A ∨
      Blueprint12.ShapeAlpha3 A := by
  unfold Blueprint12.ShapeBeta Blueprint12.ShapeAlpha1 Blueprint12.ShapeAlpha2
    Blueprint12.ShapeAlpha3
  by_cases hσ : A i4 i3 = 0
  · left
    exact ⟨i3, i4, h3, h4, hσ⟩
  · right
    by_cases c3 : Blueprint12.tau A i3 = 0
    · right
      by_cases c4 : Blueprint12.tau A i4 = 0
      · right
        exact ⟨i3, i4, h3, h4, hσ, c3, c4⟩
      · left
        exact ⟨i3, i4, h3, h4, hσ, c3, (memT_iff A i4).mpr c4⟩
    · left
      exact ⟨i3, i4, h3, h4, hσ, (memT_iff A i3).mpr c3⟩

theorem main : Blueprint12.C2_3 → Blueprint12.C3_8 → Blueprint12.C6_4 := by
  intro h23 h38
  unfold Blueprint12.C6_4
  intro s A hK i2 i3 i4 a u v p r σ L
  have hR : 5 ≤ s ∧ ∀ i j : Fin s, (i : ℕ) < 5 → (j : ℕ) < 5 → i ≠ j → A i ≠ A j :=
    hK.rows
  have hs5 : 5 ≤ s := hR.1
  have hpos : 0 < s := by omega
  obtain ⟨i1, h1⟩ : ∃ i1 : Fin s, (i1 : ℕ) = 0 := ⟨⟨0, hpos⟩, rfl⟩
  have S : Stg A i1 i2 i3 i4 := ⟨hK.expl, h1, L.h2, L.h3, L.h4⟩
  obtain ⟨t1, t2, t3, t4⟩ := tau_vals S L
  obtain ⟨q1, q2, q3, q4⟩ := q_vals S L
  obtain ⟨aq2, aq3, aq4⟩ := aq_vals S L
  obtain ⟨dv2, dv3, dv4⟩ := d3_vals S L
  obtain ⟨ha, hT2, hTa⟩ := setting_facts hK L t2
  have hp : p ≠ 0 := p_ne_zero hK S L hTa
  obtain ⟨mt3, mq3, mt4, mq4, maq4, md3⟩ := mems A h23
  have hdet3 := det3 h38 hK L.h2 L.h3
  have hdet4 := det4 h38 hK L.h2 L.h3 L.h4
  have ht2ne : Blueprint12.tau A i2 ≠ 0 := (memT_iff A i2).mp hT2
  have hq3ne : Blueprint12.q A i3 ≠ 0 := by
    intro h
    exact mul_ne_zero hp ht2ne (q3.symm.trans h)
  have hspan3 : Blueprint12.D A 3 =
      Submodule.span ℝ ({Blueprint12.tau A, Blueprint12.q A} : Set (Fin s → ℝ)) :=
    span2_eq (Blueprint12.D A 3) i2 i3 hdet3 (Blueprint12.tau A) (Blueprint12.q A)
      mt3 mq3 ht2ne q2 hq3ne
  have hbT : i3 ∈ Blueprint12.T A → ∀ i : Fin s,
      Blueprint12.d A 3 i =
        2 / 3 * a * Blueprint12.tau A i - 2 / 3 * Blueprint12.q A i := by
    intro hT i
    have hua : u = a := L.hu.trans (hTa i3 hT)
    have e2 := alg_b2 a (-(2 / 3)) _ _ _ dv2 t2 q2
    have e3 := alg_b3T a u p _ _ _ _ hua dv3 t2 t3 q3
    have h := partB hdet3 mt3 mq3 md3 (-(2 / 3)) e2 e3 i
    linear_combination h
  have h3a : (3 : ℝ) * a ≠ 0 := mul_ne_zero (by norm_num) ha
  have hlam : (4 * u - 6 * a) / (3 * a) * (3 * a) = 4 * u - 6 * a :=
    aux_div_mul (4 * u - 6 * a) (3 * a) h3a
  have hbN : Blueprint12.tau A i3 = 0 → ∀ i : Fin s,
      Blueprint12.d A 3 i =
        2 / 3 * a * Blueprint12.tau A i +
          (4 * u - 6 * a) / (3 * a) * Blueprint12.q A i := by
    intro h0 i
    have e2 := alg_b2 a ((4 * u - 6 * a) / (3 * a)) _ _ _ dv2 t2 q2
    have e3 := alg_b3N a u p ((4 * u - 6 * a) / (3 * a)) _ _ _ _ hlam dv3 t2 t3 q3 h0
    exact partB hdet3 mt3 mq3 md3 ((4 * u - 6 * a) / (3 * a)) e2 e3 i
  have hpval : Blueprint12.tau A i3 = 0 → p = u ^ 2 / (2 * a) :=
    fun h0 => alg_p a u p ha (t3.symm.trans h0)
  have hune : Blueprint12.tau A i3 = 0 → u ≠ 0 :=
    fun h0 => alg_u a u p ha hp (t3.symm.trans h0)
  have hcT : i3 ∈ Blueprint12.T A → 2 * σ * a * p = v ^ 2 * (v - a) := by
    intro hT
    have hua : u = a := L.hu.trans (hTa i3 hT)
    exact alg_cT a u v p r σ _ _ _ _ _ dv4 t2 t3 t4 q4 hua (hbT hT i4)
  have hcN : Blueprint12.tau A i3 = 0 →
      2 * a * r * (u - a) + σ * u * (3 * u - 2 * a) = v ^ 2 * (v - a) := by
    intro h0
    exact alg_cN a u v p r σ ((4 * u - 6 * a) / (3 * a)) _ _ _ _ _ hlam dv4 t2 t3 t4 q4 h0
      (hbN h0 i4)
  have hpartD : σ ≠ 0 → Blueprint12.D A 4 = Submodule.span ℝ
      ({Blueprint12.tau A, Blueprint12.q A, Matrix.mulVec A (Blueprint12.q A)} :
        Set (Fin s → ℝ)) := by
    intro hσ
    have haq4ne : Matrix.mulVec A (Blueprint12.q A) i4 ≠ 0 := by
      intro h
      exact mul_ne_zero hσ hq3ne (aq4.symm.trans h)
    exact span3_eq (Blueprint12.D A 4) i2 i3 i4 hdet4 (Blueprint12.tau A) (Blueprint12.q A)
      (Matrix.mulVec A (Blueprint12.q A)) mt4 mq4 maq4 ht2ne q2 hq3ne aq2 aq3 haq4ne
  have hA1 : Blueprint12.ShapeAlpha1 A → Blueprint12.tau A i4 = 0 := by
    intro hS
    have hS' : ∃ j3 j4 : Fin s, (j3 : ℕ) = 2 ∧ (j4 : ℕ) = 3 ∧ A j4 j3 ≠ 0 ∧
        j3 ∈ Blueprint12.T A := hS
    obtain ⟨j3, j4, hj3, hj4, hne, hT⟩ := hS'
    have h3 := L.h3
    have h4 := L.h4
    have e3 : j3 = i3 := Fin.ext (by omega)
    have e4 : j4 = i4 := Fin.ext (by omega)
    rw [e3, e4] at hne
    rw [e3] at hT
    by_contra hne4
    have hT4 : i4 ∈ Blueprint12.T A := (memT_iff A i4).mpr hne4
    have hva : v = a := L.hv.trans (hTa i4 hT4)
    have hE := hcT hT
    have hσ : σ ≠ 0 := fun h => hne (L.hs.symm.trans h)
    have hz : 2 * σ * a * p = 0 := by linear_combination hE + v ^ 2 * hva
    have h2 : (2 : ℝ) ≠ 0 := by norm_num
    have hnz : 2 * σ * a * p ≠ 0 :=
      mul_ne_zero (mul_ne_zero (mul_ne_zero h2 hσ) ha) hp
    exact hnz hz
  exact ⟨⟨hp, hspan3⟩,
    ⟨hbT, fun h0 => ⟨hbN h0, hpval h0, hune h0⟩⟩,
    ⟨hcT, hcN⟩,
    hpartD,
    ⟨ha, hT2, hTa⟩,
    ⟨t2, t3, t4, q2, q3, q4, aq2, aq3, aq4, fun k hk => d_vals S L k hk⟩,
    shapes A i3 i4 L.h3 L.h4,
    hA1⟩
-- END of the proposed text

end T12_6_4
