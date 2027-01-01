/-
Task T12-3.1 (track 12): the quartic R: moments, uniqueness, roots, no ratio 3:4
Claim: Blueprint12.C3_1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_3_1

-- BEGIN of the proposed text
theorem cont_eval (p : Polynomial ℝ) :
    Continuous (fun t : ℝ => Polynomial.eval t p) := by
  first
    | exact p.continuous
    | fun_prop
    | continuity

theorem ii_eval (p : Polynomial ℝ) (x : ℝ) :
    IntervalIntegrable (fun t : ℝ => Polynomial.eval t p) MeasureTheory.volume 0 x :=
  (cont_eval p).intervalIntegrable 0 x

theorem integ_add' (p q : Polynomial ℝ) (x : ℝ) :
    Blueprint12.integ (p + q) x = Blueprint12.integ p x + Blueprint12.integ q x := by
  unfold Blueprint12.integ
  simp only [Polynomial.eval_add]
  exact intervalIntegral.integral_add (ii_eval p x) (ii_eval q x)

theorem integ_sub' (p q : Polynomial ℝ) (x : ℝ) :
    Blueprint12.integ (p - q) x = Blueprint12.integ p x - Blueprint12.integ q x := by
  unfold Blueprint12.integ
  simp only [Polynomial.eval_sub]
  exact intervalIntegral.integral_sub (ii_eval p x) (ii_eval q x)

theorem zero_pow_aux (n : ℕ) : (0 : ℝ) ^ (n + 1) = 0 := by
  first
    | simp
    | exact zero_pow (Nat.succ_ne_zero n)

theorem integ_CX (a : ℝ) (n : ℕ) :
    Blueprint12.integ (Polynomial.C a * Polynomial.X ^ n) 1 = a / ((n : ℝ) + 1) := by
  unfold Blueprint12.integ
  simp only [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X]
  first
    | (rw [intervalIntegral.integral_const_mul, integral_pow, zero_pow_aux n, one_pow]; ring)
    | (simp [div_eq_mul_inv])

theorem evalR (x : ℝ) :
    Polynomial.eval x Blueprint12.R =
      x ^ 4 - 20 / 9 * x ^ 3 + 5 / 3 * x ^ 2 - 10 / 21 * x + 5 / 126 := by
  unfold Blueprint12.R
  simp only [Polynomial.eval_add, Polynomial.eval_sub, Polynomial.eval_mul, Polynomial.eval_pow,
    Polynomial.eval_C, Polynomial.eval_X]

/-! ### Part (a) -/

theorem integ_XpowR (j : ℕ) :
    Blueprint12.integ ((Polynomial.X : Polynomial ℝ) ^ j * Blueprint12.R) 1 =
      1 / (((j + 4 : ℕ) : ℝ) + 1) - (20 / 9) / (((j + 3 : ℕ) : ℝ) + 1) +
        (5 / 3) / (((j + 2 : ℕ) : ℝ) + 1) - (10 / 21) / (((j + 1 : ℕ) : ℝ) + 1) +
        (5 / 126) / ((j : ℝ) + 1) := by
  have e : (Polynomial.X : Polynomial ℝ) ^ j * Blueprint12.R =
      Polynomial.C (1 : ℝ) * Polynomial.X ^ (j + 4) -
        Polynomial.C (20 / 9 : ℝ) * Polynomial.X ^ (j + 3) +
        Polynomial.C (5 / 3 : ℝ) * Polynomial.X ^ (j + 2) -
        Polynomial.C (10 / 21 : ℝ) * Polynomial.X ^ (j + 1) +
        Polynomial.C (5 / 126 : ℝ) * Polynomial.X ^ j := by
    unfold Blueprint12.R
    first
      | rw [Polynomial.C_1]
      | simp only [map_one]
    ring
  rw [e]
  first
    | (simp only [integ_add', integ_sub', integ_CX]; done)
    | (simp only [integ_add', integ_sub', integ_CX]; ring)

theorem partA : ∀ j : ℕ, 1 ≤ j → j ≤ 4 →
    Blueprint12.integ ((Polynomial.X : Polynomial ℝ) ^ j * Blueprint12.R) 1 = 0 := by
  intro j h1 h4
  rw [integ_XpowR]
  interval_cases j <;> norm_num

/-! ### Part (b) -/

theorem X_pow_mem (k : ℕ) (hk : k < 4) :
    (Polynomial.X : Polynomial ℝ) ^ k ∈ Blueprint12.P 3 := by
  show (Polynomial.X : Polynomial ℝ) ^ k ∈ Polynomial.degreeLT ℝ (3 + 1)
  rw [Polynomial.mem_degreeLT]
  first
    | exact lt_of_le_of_lt (Polynomial.degree_X_pow_le k) (by exact_mod_cast hk)
    | exact lt_of_le_of_lt (Polynomial.degree_X_pow_le k) (WithBot.coe_lt_coe.mpr hk)
    | (rw [Polynomial.degree_lt_iff_coeff_zero]
       intro m hm
       rw [Polynomial.coeff_X_pow]
       have hmk : m ≠ k := by omega
       simp [hmk])

theorem coeff_zero_of_mem (h : Polynomial ℝ) (hh : h ∈ Blueprint12.P 4) (n : ℕ)
    (hn : 5 ≤ n) : h.coeff n = 0 := by
  have h1 : h ∈ Polynomial.degreeLT ℝ (4 + 1) := hh
  rw [Polynomial.mem_degreeLT] at h1
  have hn' : 4 + 1 ≤ n := hn
  first
    | exact (Polynomial.degree_lt_iff_coeff_zero h (4 + 1)).mp h1 n hn'
    | exact Polynomial.coeff_eq_zero_of_degree_lt (lt_of_lt_of_le h1 (by exact_mod_cast hn'))
    | exact Polynomial.coeff_eq_zero_of_degree_lt
        (lt_of_lt_of_le h1 (WithBot.coe_le_coe.mpr hn'))

theorem decomp4 (h : Polynomial ℝ) (hh : h ∈ Blueprint12.P 4) :
    h = Polynomial.C (h.coeff 0) * Polynomial.X ^ 0 + Polynomial.C (h.coeff 1) * Polynomial.X ^ 1 +
        Polynomial.C (h.coeff 2) * Polynomial.X ^ 2 + Polynomial.C (h.coeff 3) * Polynomial.X ^ 3 +
        Polynomial.C (h.coeff 4) * Polynomial.X ^ 4 := by
  have hz : ∀ n : ℕ, 5 ≤ n → h.coeff n = 0 := fun n hn => coeff_zero_of_mem h hh n hn
  first
    | (ext n
       simp only [Polynomial.coeff_add, Polynomial.coeff_C_mul_X_pow]
       by_cases h5 : 5 ≤ n
       · rw [hz n h5]
         have e0 : n ≠ 0 := by omega
         have e1 : n ≠ 1 := by omega
         have e2 : n ≠ 2 := by omega
         have e3 : n ≠ 3 := by omega
         have e4 : n ≠ 4 := by omega
         simp [e0, e1, e2, e3, e4]
       · have h4 : n ≤ 4 := by omega
         interval_cases n <;> simp)
    | (have hnat : h.natDegree < 5 := by
         have h4 : h.natDegree ≤ 4 :=
           Polynomial.natDegree_le_iff_coeff_eq_zero.mpr (fun N hN => hz N (by omega))
         omega
       have hs := Polynomial.as_sum_range' h 5 hnat
       simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add,
         ← Polynomial.C_mul_X_pow_eq_monomial] at hs
       exact hs)

theorem mom (a0 a1 a2 a3 a4 : ℝ) (k : ℕ) :
    Blueprint12.integ
      ((Polynomial.X : Polynomial ℝ) *
        (Polynomial.C a0 * Polynomial.X ^ 0 + Polynomial.C a1 * Polynomial.X ^ 1 +
          Polynomial.C a2 * Polynomial.X ^ 2 + Polynomial.C a3 * Polynomial.X ^ 3 +
          Polynomial.C a4 * Polynomial.X ^ 4) * Polynomial.X ^ k) 1 =
      a0 / (((k + 1 : ℕ) : ℝ) + 1) + a1 / (((k + 2 : ℕ) : ℝ) + 1) +
        a2 / (((k + 3 : ℕ) : ℝ) + 1) + a3 / (((k + 4 : ℕ) : ℝ) + 1) +
        a4 / (((k + 5 : ℕ) : ℝ) + 1) := by
  have e : (Polynomial.X : Polynomial ℝ) *
        (Polynomial.C a0 * Polynomial.X ^ 0 + Polynomial.C a1 * Polynomial.X ^ 1 +
          Polynomial.C a2 * Polynomial.X ^ 2 + Polynomial.C a3 * Polynomial.X ^ 3 +
          Polynomial.C a4 * Polynomial.X ^ 4) * Polynomial.X ^ k =
      Polynomial.C a0 * Polynomial.X ^ (k + 1) + Polynomial.C a1 * Polynomial.X ^ (k + 2) +
        Polynomial.C a2 * Polynomial.X ^ (k + 3) + Polynomial.C a3 * Polynomial.X ^ (k + 4) +
        Polynomial.C a4 * Polynomial.X ^ (k + 5) := by
    ring
  rw [e]
  first
    | (simp only [integ_add', integ_CX]; done)
    | (simp only [integ_add', integ_CX]; ring)

theorem partB (h : Polynomial ℝ) (hh : h ∈ Blueprint12.P 4)
    (hf : ∀ f : Polynomial ℝ, f ∈ Blueprint12.P 3 →
      Blueprint12.integ ((Polynomial.X : Polynomial ℝ) * h * f) 1 = 0) :
    ∃ r : ℝ, h = Polynomial.C r * Blueprint12.R := by
  obtain ⟨a0, a1, a2, a3, a4, hd⟩ : ∃ a0 a1 a2 a3 a4 : ℝ,
      h = Polynomial.C a0 * Polynomial.X ^ 0 + Polynomial.C a1 * Polynomial.X ^ 1 +
        Polynomial.C a2 * Polynomial.X ^ 2 + Polynomial.C a3 * Polynomial.X ^ 3 +
        Polynomial.C a4 * Polynomial.X ^ 4 :=
    ⟨_, _, _, _, _, decomp4 h hh⟩
  subst hd
  have E0 := (mom a0 a1 a2 a3 a4 0).symm.trans
    (hf (Polynomial.X ^ 0) (X_pow_mem 0 (by norm_num)))
  have E1 := (mom a0 a1 a2 a3 a4 1).symm.trans
    (hf (Polynomial.X ^ 1) (X_pow_mem 1 (by norm_num)))
  have E2 := (mom a0 a1 a2 a3 a4 2).symm.trans
    (hf (Polynomial.X ^ 2) (X_pow_mem 2 (by norm_num)))
  have E3 := (mom a0 a1 a2 a3 a4 3).symm.trans
    (hf (Polynomial.X ^ 3) (X_pow_mem 3 (by norm_num)))
  norm_num at E0 E1 E2 E3
  have h0 : a0 = a4 * (5 / 126) := by linarith
  have h1 : a1 = -(a4 * (10 / 21)) := by linarith
  have h2 : a2 = a4 * (5 / 3) := by linarith
  have h3 : a3 = -(a4 * (20 / 9)) := by linarith
  refine ⟨a4, ?_⟩
  first
    | (rw [h0, h1, h2, h3]
       unfold Blueprint12.R
       simp only [Polynomial.C_mul, Polynomial.C_neg]
       ring)
    | (apply Polynomial.funext
       intro r
       simp only [Polynomial.eval_add, Polynomial.eval_mul, Polynomial.eval_pow,
         Polynomial.eval_C, Polynomial.eval_X, evalR]
       rw [h0, h1, h2, h3]
       ring)

/-! ### Part (c) -/

theorem root_pn (a b : ℝ) (hab : a ≤ b)
    (ha : 0 < Polynomial.eval a Blueprint12.R) (hb : Polynomial.eval b Blueprint12.R < 0) :
    ∃ x : ℝ, a < x ∧ x < b ∧ Polynomial.eval x Blueprint12.R = 0 := by
  have hc : ContinuousOn (fun t : ℝ => Polynomial.eval t Blueprint12.R) (Set.Icc a b) :=
    (cont_eval Blueprint12.R).continuousOn
  have hsub := intermediate_value_Ioo' hab hc
  have h0 : (0 : ℝ) ∈ Set.Ioo (Polynomial.eval b Blueprint12.R)
      (Polynomial.eval a Blueprint12.R) := Set.mem_Ioo.mpr ⟨hb, ha⟩
  obtain ⟨x, hx, hx0⟩ := hsub h0
  obtain ⟨hxa, hxb⟩ := Set.mem_Ioo.mp hx
  exact ⟨x, hxa, hxb, hx0⟩

theorem root_np (a b : ℝ) (hab : a ≤ b)
    (ha : Polynomial.eval a Blueprint12.R < 0) (hb : 0 < Polynomial.eval b Blueprint12.R) :
    ∃ x : ℝ, a < x ∧ x < b ∧ Polynomial.eval x Blueprint12.R = 0 := by
  have hc : ContinuousOn (fun t : ℝ => Polynomial.eval t Blueprint12.R) (Set.Icc a b) :=
    (cont_eval Blueprint12.R).continuousOn
  have hsub := intermediate_value_Ioo hab hc
  have h0 : (0 : ℝ) ∈ Set.Ioo (Polynomial.eval a Blueprint12.R)
      (Polynomial.eval b Blueprint12.R) := Set.mem_Ioo.mpr ⟨ha, hb⟩
  obtain ⟨x, hx, hx0⟩ := hsub h0
  obtain ⟨hxa, hxb⟩ := Set.mem_Ioo.mp hx
  exact ⟨x, hxa, hxb, hx0⟩

theorem roots_exist :
    ∃ x1 x2 x3 x4 : ℝ,
      ((13 / 100 : ℝ) < x1 ∧ x1 < (15 / 100 : ℝ)) ∧
      ((41 / 100 : ℝ) < x2 ∧ x2 < (42 / 100 : ℝ)) ∧
      ((72 / 100 : ℝ) < x3 ∧ x3 < (73 / 100 : ℝ)) ∧
      ((94 / 100 : ℝ) < x4 ∧ x4 < (95 / 100 : ℝ)) ∧
      Polynomial.eval x1 Blueprint12.R = 0 ∧
      Polynomial.eval x2 Blueprint12.R = 0 ∧
      Polynomial.eval x3 Blueprint12.R = 0 ∧
      Polynomial.eval x4 Blueprint12.R = 0 := by
  obtain ⟨x1, a1, b1, r1⟩ := root_pn (13 / 100) (15 / 100) (by norm_num)
    (by rw [evalR]; norm_num) (by rw [evalR]; norm_num)
  obtain ⟨x2, a2, b2, r2⟩ := root_np (41 / 100) (42 / 100) (by norm_num)
    (by rw [evalR]; norm_num) (by rw [evalR]; norm_num)
  obtain ⟨x3, a3, b3, r3⟩ := root_pn (72 / 100) (73 / 100) (by norm_num)
    (by rw [evalR]; norm_num) (by rw [evalR]; norm_num)
  obtain ⟨x4, a4, b4, r4⟩ := root_np (94 / 100) (95 / 100) (by norm_num)
    (by rw [evalR]; norm_num) (by rw [evalR]; norm_num)
  exact ⟨x1, x2, x3, x4, ⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩, ⟨a4, b4⟩, r1, r2, r3, r4⟩

theorem cubic_zero (p3 p2 p1 p0 x1 x2 x3 x4 : ℝ)
    (h12 : x1 ≠ x2) (h13 : x1 ≠ x3) (h14 : x1 ≠ x4)
    (h23 : x2 ≠ x3) (h24 : x2 ≠ x4) (h34 : x3 ≠ x4)
    (e1 : p3 * x1 ^ 3 + p2 * x1 ^ 2 + p1 * x1 + p0 = 0)
    (e2 : p3 * x2 ^ 3 + p2 * x2 ^ 2 + p1 * x2 + p0 = 0)
    (e3 : p3 * x3 ^ 3 + p2 * x3 ^ 2 + p1 * x3 + p0 = 0)
    (e4 : p3 * x4 ^ 3 + p2 * x4 ^ 2 + p1 * x4 + p0 = 0) :
    p3 = 0 ∧ p2 = 0 ∧ p1 = 0 ∧ p0 = 0 := by
  have q12 : p3 * (x1 ^ 2 + x1 * x2 + x2 ^ 2) + p2 * (x1 + x2) + p1 = 0 := by
    have hm : (x1 - x2) * (p3 * (x1 ^ 2 + x1 * x2 + x2 ^ 2) + p2 * (x1 + x2) + p1) = 0 := by
      linear_combination e1 - e2
    exact (mul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr h12)
  have q13 : p3 * (x1 ^ 2 + x1 * x3 + x3 ^ 2) + p2 * (x1 + x3) + p1 = 0 := by
    have hm : (x1 - x3) * (p3 * (x1 ^ 2 + x1 * x3 + x3 ^ 2) + p2 * (x1 + x3) + p1) = 0 := by
      linear_combination e1 - e3
    exact (mul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr h13)
  have q14 : p3 * (x1 ^ 2 + x1 * x4 + x4 ^ 2) + p2 * (x1 + x4) + p1 = 0 := by
    have hm : (x1 - x4) * (p3 * (x1 ^ 2 + x1 * x4 + x4 ^ 2) + p2 * (x1 + x4) + p1) = 0 := by
      linear_combination e1 - e4
    exact (mul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr h14)
  have r123 : p3 * (x1 + x2 + x3) + p2 = 0 := by
    have hm : (x2 - x3) * (p3 * (x1 + x2 + x3) + p2) = 0 := by
      linear_combination q12 - q13
    exact (mul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr h23)
  have r124 : p3 * (x1 + x2 + x4) + p2 = 0 := by
    have hm : (x2 - x4) * (p3 * (x1 + x2 + x4) + p2) = 0 := by
      linear_combination q12 - q14
    exact (mul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr h24)
  have hp3 : p3 = 0 := by
    have hm : (x3 - x4) * p3 = 0 := by
      linear_combination r123 - r124
    exact (mul_eq_zero.mp hm).resolve_left (sub_ne_zero.mpr h34)
  have hp2 : p2 = 0 := by
    linear_combination r123 - (x1 + x2 + x3) * hp3
  have hp1 : p1 = 0 := by
    linear_combination q12 - (x1 ^ 2 + x1 * x2 + x2 ^ 2) * hp3 - (x1 + x2) * hp2
  have hp0 : p0 = 0 := by
    linear_combination e1 - x1 ^ 3 * hp3 - x1 ^ 2 * hp2 - x1 * hp1
  exact ⟨hp3, hp2, hp1, hp0⟩

theorem vieta (x1 x2 x3 x4 : ℝ)
    (h12 : x1 ≠ x2) (h13 : x1 ≠ x3) (h14 : x1 ≠ x4)
    (h23 : x2 ≠ x3) (h24 : x2 ≠ x4) (h34 : x3 ≠ x4)
    (r1 : x1 ^ 4 - 20 / 9 * x1 ^ 3 + 5 / 3 * x1 ^ 2 - 10 / 21 * x1 + 5 / 126 = 0)
    (r2 : x2 ^ 4 - 20 / 9 * x2 ^ 3 + 5 / 3 * x2 ^ 2 - 10 / 21 * x2 + 5 / 126 = 0)
    (r3 : x3 ^ 4 - 20 / 9 * x3 ^ 3 + 5 / 3 * x3 ^ 2 - 10 / 21 * x3 + 5 / 126 = 0)
    (r4 : x4 ^ 4 - 20 / 9 * x4 ^ 3 + 5 / 3 * x4 ^ 2 - 10 / 21 * x4 + 5 / 126 = 0) :
    x1 + x2 + x3 + x4 - 20 / 9 = 0 ∧
    5 / 3 - (x1 * x2 + x1 * x3 + x1 * x4 + x2 * x3 + x2 * x4 + x3 * x4) = 0 ∧
    x1 * x2 * x3 + x1 * x2 * x4 + x1 * x3 * x4 + x2 * x3 * x4 - 10 / 21 = 0 ∧
    5 / 126 - x1 * x2 * x3 * x4 = 0 :=
  cubic_zero (x1 + x2 + x3 + x4 - 20 / 9)
    (5 / 3 - (x1 * x2 + x1 * x3 + x1 * x4 + x2 * x3 + x2 * x4 + x3 * x4))
    (x1 * x2 * x3 + x1 * x2 * x4 + x1 * x3 * x4 + x2 * x3 * x4 - 10 / 21)
    (5 / 126 - x1 * x2 * x3 * x4) x1 x2 x3 x4 h12 h13 h14 h23 h24 h34
    (by linear_combination r1) (by linear_combination r2)
    (by linear_combination r3) (by linear_combination r4)

theorem partC :
    ∃ x1 x2 x3 x4 : ℝ,
      ((13 / 100 : ℝ) < x1 ∧ x1 < (15 / 100 : ℝ)) ∧
      ((41 / 100 : ℝ) < x2 ∧ x2 < (42 / 100 : ℝ)) ∧
      ((72 / 100 : ℝ) < x3 ∧ x3 < (73 / 100 : ℝ)) ∧
      ((94 / 100 : ℝ) < x4 ∧ x4 < (95 / 100 : ℝ)) ∧
      Polynomial.eval x1 Blueprint12.R = 0 ∧
      Polynomial.eval x2 Blueprint12.R = 0 ∧
      Polynomial.eval x3 Blueprint12.R = 0 ∧
      Polynomial.eval x4 Blueprint12.R = 0 ∧
      (∀ x : ℝ, Polynomial.eval x Blueprint12.R = 0 → x = x1 ∨ x = x2 ∨ x = x3 ∨ x = x4) ∧
      Blueprint12.R = ((Polynomial.X : Polynomial ℝ) - Polynomial.C x1) *
          ((Polynomial.X : Polynomial ℝ) - Polynomial.C x2) *
          ((Polynomial.X : Polynomial ℝ) - Polynomial.C x3) *
          ((Polynomial.X : Polynomial ℝ) - Polynomial.C x4) := by
  obtain ⟨x1, x2, x3, x4, ⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩, ⟨a4, b4⟩, r1, r2, r3, r4⟩ :=
    roots_exist
  obtain ⟨v1, v2, v3, v4⟩ := vieta x1 x2 x3 x4
    (ne_of_lt (by linarith)) (ne_of_lt (by linarith)) (ne_of_lt (by linarith))
    (ne_of_lt (by linarith)) (ne_of_lt (by linarith)) (ne_of_lt (by linarith))
    ((evalR x1).symm.trans r1) ((evalR x2).symm.trans r2)
    ((evalR x3).symm.trans r3) ((evalR x4).symm.trans r4)
  have hfac : ∀ r : ℝ, r ^ 4 - 20 / 9 * r ^ 3 + 5 / 3 * r ^ 2 - 10 / 21 * r + 5 / 126 =
      (r - x1) * (r - x2) * (r - x3) * (r - x4) := by
    intro r
    linear_combination r ^ 3 * v1 + r ^ 2 * v2 + r * v3 + v4
  refine ⟨x1, x2, x3, x4, ⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩, ⟨a4, b4⟩, r1, r2, r3, r4, ?_, ?_⟩
  · intro x hx
    have hx' : (x - x1) * (x - x2) * (x - x3) * (x - x4) = 0 :=
      (hfac x).symm.trans ((evalR x).symm.trans hx)
    rcases mul_eq_zero.mp hx' with h | h
    · rcases mul_eq_zero.mp h with h | h
      · rcases mul_eq_zero.mp h with h | h
        · exact Or.inl (sub_eq_zero.mp h)
        · exact Or.inr (Or.inl (sub_eq_zero.mp h))
      · exact Or.inr (Or.inr (Or.inl (sub_eq_zero.mp h)))
    · exact Or.inr (Or.inr (Or.inr (sub_eq_zero.mp h)))
  · first
      | (apply Polynomial.funext
         intro r
         rw [evalR, hfac r]
         simp only [Polynomial.eval_mul, Polynomial.eval_sub, Polynomial.eval_X,
           Polynomial.eval_C])
      | (have c1 : Polynomial.C x1 + Polynomial.C x2 + Polynomial.C x3 + Polynomial.C x4 =
             (Polynomial.C (20 / 9 : ℝ) : Polynomial ℝ) := by
           simp only [← Polynomial.C_add]
           exact congrArg Polynomial.C (by linarith)
         have c2 : Polynomial.C x1 * Polynomial.C x2 + Polynomial.C x1 * Polynomial.C x3 +
             Polynomial.C x1 * Polynomial.C x4 + Polynomial.C x2 * Polynomial.C x3 +
             Polynomial.C x2 * Polynomial.C x4 + Polynomial.C x3 * Polynomial.C x4 =
             (Polynomial.C (5 / 3 : ℝ) : Polynomial ℝ) := by
           simp only [← Polynomial.C_mul, ← Polynomial.C_add]
           exact congrArg Polynomial.C (by linarith)
         have c3 : Polynomial.C x1 * Polynomial.C x2 * Polynomial.C x3 +
             Polynomial.C x1 * Polynomial.C x2 * Polynomial.C x4 +
             Polynomial.C x1 * Polynomial.C x3 * Polynomial.C x4 +
             Polynomial.C x2 * Polynomial.C x3 * Polynomial.C x4 =
             (Polynomial.C (10 / 21 : ℝ) : Polynomial ℝ) := by
           simp only [← Polynomial.C_mul, ← Polynomial.C_add]
           exact congrArg Polynomial.C (by linarith)
         have c4 : Polynomial.C x1 * Polynomial.C x2 * Polynomial.C x3 * Polynomial.C x4 =
             (Polynomial.C (5 / 126 : ℝ) : Polynomial ℝ) := by
           simp only [← Polynomial.C_mul]
           exact congrArg Polynomial.C (by linarith)
         unfold Blueprint12.R
         rw [← c1, ← c2, ← c3, ← c4]
         ring)

/-! ### Part (d) -/

theorem partD : ∀ x y : ℝ, Polynomial.eval x Blueprint12.R = 0 →
    Polynomial.eval y Blueprint12.R = 0 → 4 * x ≠ 3 * y := by
  obtain ⟨x1, x2, x3, x4, ⟨a1, b1⟩, ⟨a2, b2⟩, ⟨a3, b3⟩, ⟨a4, b4⟩, -, -, -, -, hall, -⟩ :=
    partC
  intro x y hx hy
  rcases hall x hx with h1 | h1 | h1 | h1 <;>
    rcases hall y hy with h2 | h2 | h2 | h2 <;>
    intro hxy <;>
    linarith

theorem main : Blueprint12.C3_1 := by
  unfold Blueprint12.C3_1
  exact ⟨partA, partB, partC, partD⟩
-- END of the proposed text

end T12_3_1
