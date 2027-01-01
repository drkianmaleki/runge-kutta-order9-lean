/-
Task T12-5.4 (track 12): Lemma K.3
Claim: Blueprint12.C5_4   using T12-2.3, T12-3.7, T12-5.2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_5_4

-- BEGIN of the proposed text
theorem sum5 {s : ℕ} (e0 e1 e2 e3 e4 : Fin s) (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1)
    (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3) (h4 : (e4 : ℕ) = 4)
    (f : Fin s → ℝ) (hf : ∀ j : Fin s, 5 ≤ (j : ℕ) → f j = 0) :
    ∑ j, f j = f e0 + f e1 + f e2 + f e3 + f e4 := by
  have hs : 5 ≤ s := by
    have := e4.isLt
    omega
  have hinj : Function.Injective (Fin.castLE hs) := by
    intro x y hxy
    have h : (Fin.castLE hs x : ℕ) = (Fin.castLE hs y : ℕ) := congrArg Fin.val hxy
    first
      | exact Fin.ext h
      | exact Fin.ext (by simpa using h)
      | (simp at h; exact h)
      | (simp at h; exact Fin.ext h)
      | exact Fin.castLE_injective hs hxy
  have key : ∑ j ∈ Finset.univ.image (Fin.castLE hs), f j = ∑ j, f j := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro j _ hj
    apply hf
    by_contra hlt
    exact hj (Finset.mem_image.mpr ⟨⟨(j : ℕ), by omega⟩, Finset.mem_univ _, Fin.ext rfl⟩)
  have e2' : ∑ j ∈ Finset.univ.image (Fin.castLE hs), f j
      = ∑ k : Fin 5, f (Fin.castLE hs k) :=
    Finset.sum_image (fun x _ y _ hxy => hinj hxy)
  have c0 : Fin.castLE hs 0 = e0 := by
    first | exact Fin.ext h0.symm | exact Fin.ext (by simp [h0])
  have c1 : Fin.castLE hs 1 = e1 := by
    first | exact Fin.ext h1.symm | exact Fin.ext (by simp [h1])
  have c2 : Fin.castLE hs 2 = e2 := by
    first | exact Fin.ext h2.symm | exact Fin.ext (by simp [h2])
  have c3 : Fin.castLE hs 3 = e3 := by
    first | exact Fin.ext h3.symm | exact Fin.ext (by simp [h3])
  have c4 : Fin.castLE hs 4 = e4 := by
    first | exact Fin.ext h4.symm | exact Fin.ext (by simp [h4])
  have e3' : ∑ k : Fin 5, f (Fin.castLE hs k) = f e0 + f e1 + f e2 + f e3 + f e4 := by
    rw [Fin.sum_univ_five, c0, c1, c2, c3, c4]
  exact key.symm.trans (e2'.trans e3')

theorem row5 {s : ℕ} (e0 e1 e2 e3 e4 : Fin s) (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1)
    (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3) (h4 : (e4 : ℕ) = 4)
    (r w : Fin s → ℝ) (hr : ∀ j : Fin s, 5 ≤ (j : ℕ) → r j = 0) (hw0 : w e0 = 0) :
    ∑ j, r j * w j = r e1 * w e1 + r e2 * w e2 + r e3 * w e3 + r e4 * w e4 := by
  have h' : ∑ j, r j * w j
      = r e0 * w e0 + r e1 * w e1 + r e2 * w e2 + r e3 * w e3 + r e4 * w e4 :=
    sum5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 (fun j => r j * w j)
      (fun j hj => by
        show r j * w j = 0
        rw [hr j hj, zero_mul])
  linear_combination h' + r e0 * hw0

theorem mom5 {s : ℕ} (e0 e1 e2 e3 e4 : Fin s) (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1)
    (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3) (h4 : (e4 : ℕ) = 4)
    (c τ r : Fin s → ℝ) (hc0 : c e0 = 0) (ht0 : τ e0 = 0)
    (hr : ∀ j : Fin s, 5 ≤ (j : ℕ) → r j = 0) :
    (∑ j, r j = r e0 + r e1 + r e2 + r e3 + r e4) ∧
    (∑ j, r j * c j = r e1 * c e1 + r e2 * c e2 + r e3 * c e3 + r e4 * c e4) ∧
    (∑ j, r j * c j ^ 2
      = r e1 * c e1 ^ 2 + r e2 * c e2 ^ 2 + r e3 * c e3 ^ 2 + r e4 * c e4 ^ 2) ∧
    (∑ j, r j * c j ^ 3
      = r e1 * c e1 ^ 3 + r e2 * c e2 ^ 3 + r e3 * c e3 ^ 3 + r e4 * c e4 ^ 3) ∧
    (∑ j, r j * τ j = r e1 * τ e1 + r e2 * τ e2 + r e3 * τ e3 + r e4 * τ e4) ∧
    (∑ j, r j * (τ j * c j)
      = r e1 * (τ e1 * c e1) + r e2 * (τ e2 * c e2) + r e3 * (τ e3 * c e3)
        + r e4 * (τ e4 * c e4)) :=
  ⟨sum5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r hr,
   row5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r c hr hc0,
   row5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r (fun j => c j ^ 2) hr (by simp [hc0]),
   row5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r (fun j => c j ^ 3) hr (by simp [hc0]),
   row5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r τ hr ht0,
   row5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r (fun j => τ j * c j) hr (by simp [ht0])⟩

theorem eqrow5 {s : ℕ} (e0 e1 e2 e3 e4 : Fin s) (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1)
    (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3) (h4 : (e4 : ℕ) = 4)
    (r r' : Fin s → ℝ) (hz : ∀ j : Fin s, 5 ≤ (j : ℕ) → r j = r' j)
    (g0 : r e0 = r' e0) (g1 : r e1 = r' e1) (g2 : r e2 = r' e2) (g3 : r e3 = r' e3)
    (g4 : r e4 = r' e4) : r = r' := by
  funext j
  by_cases hj : 5 ≤ (j : ℕ)
  · exact hz j hj
  · have h : (j : ℕ) = 0 ∨ (j : ℕ) = 1 ∨ (j : ℕ) = 2 ∨ (j : ℕ) = 3 ∨ (j : ℕ) = 4 := by
      omega
    rcases h with h | h | h | h | h
    · have e : j = e0 := Fin.ext (h.trans h0.symm)
      rw [e]
      exact g0
    · have e : j = e1 := Fin.ext (h.trans h1.symm)
      rw [e]
      exact g1
    · have e : j = e2 := Fin.ext (h.trans h2.symm)
      rw [e]
      exact g2
    · have e : j = e3 := Fin.ext (h.trans h3.symm)
      rw [e]
      exact g3
    · have e : j = e4 := Fin.ext (h.trans h4.symm)
      rw [e]
      exact g4

theorem sum_sub_w {s : ℕ} (x y w : Fin s → ℝ)
    (h : ∑ j, x j * w j = ∑ j, y j * w j) :
    ∑ j, (x j - y j) * w j = 0 := by
  simp only [sub_mul, Finset.sum_sub_distrib]
  exact sub_eq_zero.mpr h

theorem vanish3 (a u v t1 t2 t3 x1 x2 x3 : ℝ) (ha : a ≠ 0) (hau : a ≠ u) (hav : a ≠ v)
    (huv : u ≠ v) (ht2 : t2 ≠ 0) (ht3 : t3 ≠ 0)
    (M1 : x1 * a + x2 * u + x3 * v = 0)
    (M2 : x1 * a ^ 2 + x2 * u ^ 2 + x3 * v ^ 2 = 0)
    (M3 : x1 * a ^ 3 + x2 * u ^ 3 + x3 * v ^ 3 = 0)
    (N0 : x1 * t1 + x2 * t2 + x3 * t3 = 0)
    (N1 : x1 * (t1 * a) + x2 * (t2 * u) + x3 * (t3 * v) = 0) :
    x1 = 0 ∧ x2 = 0 ∧ x3 = 0 := by
  have e1 : x1 * (a * ((a - u) * (a - v))) = 0 := by
    linear_combination M3 - (u + v) * M2 + u * v * M1
  have g1 : x1 = 0 := (mul_eq_zero.mp e1).resolve_right
    (mul_ne_zero ha (mul_ne_zero (sub_ne_zero.mpr hau) (sub_ne_zero.mpr hav)))
  have e3 : x3 * (t3 * (v - u)) = 0 := by
    linear_combination N1 - u * N0 - t1 * (a - u) * g1
  have g3 : x3 = 0 := (mul_eq_zero.mp e3).resolve_right
    (mul_ne_zero ht3 (sub_ne_zero.mpr (Ne.symm huv)))
  have e2 : x2 * t2 = 0 := by
    linear_combination N0 - t1 * g1 - t3 * g3
  exact ⟨g1, (mul_eq_zero.mp e2).resolve_right ht2, g3⟩

theorem line_prop (a u v t1 t2 t3 p1 p2 p3 q1 q2 q3 : ℝ) (hau : a ≠ u)
    (ht1 : t1 ≠ 0) (ht2 : t2 ≠ 0)
    (P0 : p1 * t1 + p2 * t2 + p3 * t3 = 0)
    (P1 : p1 * (t1 * a) + p2 * (t2 * u) + p3 * (t3 * v) = 0)
    (Q0 : q1 * t1 + q2 * t2 + q3 * t3 = 0)
    (Q1 : q1 * (t1 * a) + q2 * (t2 * u) + q3 * (t3 * v) = 0)
    (hp : ¬ (p1 = 0 ∧ p2 = 0 ∧ p3 = 0)) :
    ∃ L : ℝ, q1 = L * p1 ∧ q2 = L * p2 ∧ q3 = L * p3 := by
  have n1 : t1 * (a - u) ≠ 0 := mul_ne_zero ht1 (sub_ne_zero.mpr hau)
  have n2 : t2 * (u - a) ≠ 0 := mul_ne_zero ht2 (sub_ne_zero.mpr (Ne.symm hau))
  have hp3 : p3 ≠ 0 := by
    intro h
    apply hp
    have e1 : p1 * (t1 * (a - u)) = 0 := by
      linear_combination P1 - u * P0 - t3 * (v - u) * h
    have e2 : p2 * (t2 * (u - a)) = 0 := by
      linear_combination P1 - a * P0 - t3 * (v - a) * h
    exact ⟨(mul_eq_zero.mp e1).resolve_right n1, (mul_eq_zero.mp e2).resolve_right n2, h⟩
  have k1 : (q1 * p3 - q3 * p1) * (t1 * (a - u)) = 0 := by
    linear_combination p3 * (Q1 - u * Q0) - q3 * (P1 - u * P0)
  have k2 : (q2 * p3 - q3 * p2) * (t2 * (u - a)) = 0 := by
    linear_combination p3 * (Q1 - a * Q0) - q3 * (P1 - a * P0)
  have j1 : q1 * p3 = q3 * p1 := sub_eq_zero.mp ((mul_eq_zero.mp k1).resolve_right n1)
  have j2 : q2 * p3 = q3 * p2 := sub_eq_zero.mp ((mul_eq_zero.mp k2).resolve_right n2)
  refine ⟨q3 / p3, ?_, ?_, ?_⟩
  · rw [div_mul_eq_mul_div, eq_div_iff hp3]
    exact j1
  · rw [div_mul_eq_mul_div, eq_div_iff hp3]
    exact j2
  · rw [div_mul_eq_mul_div, eq_div_iff hp3]

theorem div_mul_self' (x w : ℝ) (hw : w ≠ 0) : x = x / w * w := by
  rw [div_mul_eq_mul_div, eq_div_iff hw]

theorem stage6_off (h52 : Blueprint12.C5_2) (w W L q4 : ℝ) (hw : w ≠ 0)
    (E1 : L * (w ^ 2 / 2) + q4 * w = W ^ 2 / 2)
    (E2 : L * (w ^ 3 / 3) + q4 * w ^ 2 = W ^ 3 / 3)
    (E3 : L * (w ^ 4 / 4) + q4 * w ^ 3 = W ^ 4 / 4) :
    (W = 0 ∧ L = 0 ∧ q4 = 0) ∨ (W = w ∧ L = 1 ∧ q4 = 0) := by
  obtain ⟨H, hH⟩ : ∃ H : ℝ, q4 = H * w := ⟨q4 / w, div_mul_self' q4 w hw⟩
  obtain ⟨Y, hY⟩ : ∃ Y : ℝ, W = Y * w := ⟨W / w, div_mul_self' W w hw⟩
  subst hH
  subst hY
  have F1 : L + 2 * H = Y ^ 2 := by
    have e : (L + 2 * H - Y ^ 2) * w ^ 2 = 0 := by linear_combination 2 * E1
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (pow_ne_zero 2 hw))
  have F2 : L + 3 * H = Y ^ 3 := by
    have e : (L + 3 * H - Y ^ 3) * w ^ 3 = 0 := by linear_combination 3 * E2
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (pow_ne_zero 3 hw))
  have F3 : L + 4 * H = Y ^ 4 := by
    have e : (L + 4 * H - Y ^ 4) * w ^ 4 = 0 := by linear_combination 4 * E3
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (pow_ne_zero 4 hw))
  unfold Blueprint12.C5_2 at h52
  rcases (h52 Y L H).1 F1 F2 F3 with ⟨y0, l0, k0⟩ | ⟨y0, l0, k0⟩
  · left
    exact ⟨by rw [y0, zero_mul], l0, by rw [k0, zero_mul]⟩
  · right
    exact ⟨by rw [y0, one_mul], l0, by rw [k0, zero_mul]⟩

theorem kill5 {s : ℕ} (e0 e1 e2 e3 e4 : Fin s) (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1)
    (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3) (h4 : (e4 : ℕ) = 4)
    (c τ r : Fin s → ℝ) (hc0 : c e0 = 0) (ht0 : τ e0 = 0) (ha : c e1 ≠ 0)
    (hau : c e1 ≠ c e2) (hav : c e1 ≠ c e3) (huv : c e2 ≠ c e3)
    (ht2 : τ e2 ≠ 0) (ht3 : τ e3 ≠ 0)
    (hr : ∀ j : Fin s, 5 ≤ (j : ℕ) → r j = 0) (r4 : r e4 = 0)
    (S0 : ∑ j, r j = 0) (S1 : ∑ j, r j * c j = 0) (S2 : ∑ j, r j * c j ^ 2 = 0)
    (S3 : ∑ j, r j * c j ^ 3 = 0) (ST0 : ∑ j, r j * τ j = 0)
    (ST1 : ∑ j, r j * (τ j * c j) = 0) : ∀ j, r j = 0 := by
  obtain ⟨d0, d1, d2, d3, f0, f1⟩ := mom5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 c τ r hc0 ht0 hr
  obtain ⟨g1, g2, g3⟩ := vanish3 (c e1) (c e2) (c e3) (τ e1) (τ e2) (τ e3)
    (r e1) (r e2) (r e3) ha hau hav huv ht2 ht3
    (by linear_combination S1 - d1 - c e4 * r4)
    (by linear_combination S2 - d2 - c e4 ^ 2 * r4)
    (by linear_combination S3 - d3 - c e4 ^ 3 * r4)
    (by linear_combination ST0 - f0 - τ e4 * r4)
    (by linear_combination ST1 - f1 - (τ e4 * c e4) * r4)
  have g0 : r e0 = 0 := by linear_combination S0 - d0 - g1 - g2 - g3 - r4
  exact fun j => congrFun
    (eqrow5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r (fun _ => (0 : ℝ)) hr g0 g1 g2 g3 r4) j

theorem stage6 (h52 : Blueprint12.C5_2) {s : ℕ} (e0 e1 e2 e3 e4 : Fin s)
    (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1) (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3)
    (h4 : (e4 : ℕ) = 4) (c τ p r : Fin s → ℝ) (W : ℝ)
    (hc0 : c e0 = 0) (ht0 : τ e0 = 0) (ht4 : τ e4 = 0) (hw : c e4 ≠ 0)
    (hau : c e1 ≠ c e2) (ht1 : τ e1 ≠ 0) (ht2 : τ e2 ≠ 0)
    (hp : ∀ j : Fin s, 5 ≤ (j : ℕ) → p j = 0) (p4 : p e4 = 0)
    (hr : ∀ j : Fin s, 5 ≤ (j : ℕ) → r j = 0)
    (P0 : ∑ j, p j = c e4) (P1 : ∑ j, p j * c j = c e4 ^ 2 / 2)
    (P2 : ∑ j, p j * c j ^ 2 = c e4 ^ 3 / 3) (P3 : ∑ j, p j * c j ^ 3 = c e4 ^ 4 / 4)
    (PT0 : ∑ j, p j * τ j = 0) (PT1 : ∑ j, p j * (τ j * c j) = 0)
    (Q0 : ∑ j, r j = W) (Q1 : ∑ j, r j * c j = W ^ 2 / 2)
    (Q2 : ∑ j, r j * c j ^ 2 = W ^ 3 / 3) (Q3 : ∑ j, r j * c j ^ 3 = W ^ 4 / 4)
    (QT0 : ∑ j, r j * τ j = 0) (QT1 : ∑ j, r j * (τ j * c j) = 0) :
    (∀ j, r j = 0) ∨ (W = c e4 ∧ ∀ j, r j = p j) := by
  obtain ⟨a0, a1, a2, a3, b0, b1⟩ := mom5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 c τ p hc0 ht0 hp
  obtain ⟨d0, d1, d2, d3, f0, f1⟩ := mom5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 c τ r hc0 ht0 hr
  have pe1 : p e1 * c e1 + p e2 * c e2 + p e3 * c e3 = c e4 ^ 2 / 2 := by
    linear_combination P1 - a1 - c e4 * p4
  have pe2 : p e1 * c e1 ^ 2 + p e2 * c e2 ^ 2 + p e3 * c e3 ^ 2 = c e4 ^ 3 / 3 := by
    linear_combination P2 - a2 - c e4 ^ 2 * p4
  have pe3 : p e1 * c e1 ^ 3 + p e2 * c e2 ^ 3 + p e3 * c e3 ^ 3 = c e4 ^ 4 / 4 := by
    linear_combination P3 - a3 - c e4 ^ 3 * p4
  have pt0 : p e1 * τ e1 + p e2 * τ e2 + p e3 * τ e3 = 0 := by
    linear_combination PT0 - b0 - τ e4 * p4
  have pt1 : p e1 * (τ e1 * c e1) + p e2 * (τ e2 * c e2) + p e3 * (τ e3 * c e3) = 0 := by
    linear_combination PT1 - b1 - (τ e4 * c e4) * p4
  have qe1 : r e1 * c e1 + r e2 * c e2 + r e3 * c e3 + r e4 * c e4 = W ^ 2 / 2 := by
    linear_combination Q1 - d1
  have qe2 : r e1 * c e1 ^ 2 + r e2 * c e2 ^ 2 + r e3 * c e3 ^ 2 + r e4 * c e4 ^ 2
      = W ^ 3 / 3 := by
    linear_combination Q2 - d2
  have qe3 : r e1 * c e1 ^ 3 + r e2 * c e2 ^ 3 + r e3 * c e3 ^ 3 + r e4 * c e4 ^ 3
      = W ^ 4 / 4 := by
    linear_combination Q3 - d3
  have qt0 : r e1 * τ e1 + r e2 * τ e2 + r e3 * τ e3 = 0 := by
    linear_combination QT0 - f0 - r e4 * ht4
  have qt1 : r e1 * (τ e1 * c e1) + r e2 * (τ e2 * c e2) + r e3 * (τ e3 * c e3) = 0 := by
    linear_combination QT1 - f1 - (r e4 * c e4) * ht4
  have hpne : ¬ (p e1 = 0 ∧ p e2 = 0 ∧ p e3 = 0) := by
    rintro ⟨x1, x2, x3⟩
    have hsq : c e4 * c e4 = 0 := by
      linear_combination (-2 : ℝ) * pe1 + 2 * c e1 * x1 + 2 * c e2 * x2 + 2 * c e3 * x3
    exact hw (mul_self_eq_zero.mp hsq)
  obtain ⟨L, l1, l2, l3⟩ := line_prop (c e1) (c e2) (c e3) (τ e1) (τ e2) (τ e3)
    (p e1) (p e2) (p e3) (r e1) (r e2) (r e3) hau ht1 ht2 pt0 pt1 qt0 qt1 hpne
  have E1 : L * (c e4 ^ 2 / 2) + r e4 * c e4 = W ^ 2 / 2 := by
    linear_combination qe1 - c e1 * l1 - c e2 * l2 - c e3 * l3 - L * pe1
  have E2 : L * (c e4 ^ 3 / 3) + r e4 * c e4 ^ 2 = W ^ 3 / 3 := by
    linear_combination qe2 - c e1 ^ 2 * l1 - c e2 ^ 2 * l2 - c e3 ^ 2 * l3 - L * pe2
  have E3 : L * (c e4 ^ 4 / 4) + r e4 * c e4 ^ 3 = W ^ 4 / 4 := by
    linear_combination qe3 - c e1 ^ 3 * l1 - c e2 ^ 3 * l2 - c e3 ^ 3 * l3 - L * pe3
  rcases stage6_off h52 (c e4) W L (r e4) hw E1 E2 E3 with ⟨y0, l0, k0⟩ | ⟨y1, l0, k0⟩
  · left
    have g1 : r e1 = 0 := by rw [l1, l0, zero_mul]
    have g2 : r e2 = 0 := by rw [l2, l0, zero_mul]
    have g3 : r e3 = 0 := by rw [l3, l0, zero_mul]
    have g0 : r e0 = 0 := by linear_combination Q0 - d0 - g1 - g2 - g3 - k0 + y0
    exact fun j => congrFun
      (eqrow5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r (fun _ => (0 : ℝ)) hr g0 g1 g2 g3 k0) j
  · right
    refine ⟨y1, ?_⟩
    have g1 : r e1 = p e1 := by rw [l1, l0, one_mul]
    have g2 : r e2 = p e2 := by rw [l2, l0, one_mul]
    have g3 : r e3 = p e3 := by rw [l3, l0, one_mul]
    have g4 : r e4 = p e4 := by rw [k0, p4]
    have g0 : r e0 = p e0 := by
      linear_combination Q0 - d0 - (P0 - a0) - g1 - g2 - g3 - g4 + y1
    exact fun j => congrFun
      (eqrow5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 r p
        (fun j hj => by rw [hr j hj, hp j hj]) g0 g1 g2 g3 g4) j

set_option maxHeartbeats 1000000 in
theorem core (h52 : Blueprint12.C5_2) {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (c τ : Fin s → ℝ) (e0 e1 e2 e3 e4 e5 : Fin s)
    (h0 : (e0 : ℕ) = 0) (h1 : (e1 : ℕ) = 1) (h2 : (e2 : ℕ) = 2) (h3 : (e3 : ℕ) = 3)
    (h4 : (e4 : ℕ) = 4) (h5 : (e5 : ℕ) = 5)
    (hexpl : ∀ i j : Fin s, (i : ℕ) ≤ (j : ℕ) → A i j = 0)
    (hc : ∀ i, c i = ∑ j, A i j)
    (ht0 : τ e0 = 0) (ha : c e1 ≠ 0)
    (hau : c e1 ≠ c e2) (hav : c e1 ≠ c e3) (huv : c e2 ≠ c e3)
    (ht1 : τ e1 ≠ 0) (ht2 : τ e2 ≠ 0) (ht3 : τ e3 ≠ 0)
    (hT3 : ∀ i, τ i ≠ 0 → c i = c e1 ∨ c i = c e2 ∨ c i = c e3)
    (hoff : ∀ i, τ i = 0 →
      (∑ j, A i j * c j = c i ^ 2 / 2) ∧ (∑ j, A i j * c j ^ 2 = c i ^ 3 / 3) ∧
      (∑ j, A i j * c j ^ 3 = c i ^ 4 / 4) ∧ (∑ j, A i j * τ j = 0) ∧
      (∑ j, A i j * (τ j * c j) = 0))
    (hon : ∀ i n, τ i ≠ 0 → τ n ≠ 0 → c i = c n →
      (∑ j, A i j * c j = ∑ j, A n j * c j) ∧
      (∑ j, A i j * c j ^ 2 = ∑ j, A n j * c j ^ 2) ∧
      (∑ j, A i j * c j ^ 3 = ∑ j, A n j * c j ^ 3) ∧
      (∑ j, A i j * τ j = ∑ j, A n j * τ j) ∧
      (∑ j, A i j * (τ j * c j) = ∑ j, A n j * (τ j * c j)))
    (hdist : ∀ i j : Fin s, (i : ℕ) < 6 → (j : ℕ) < 6 → i ≠ j → A i ≠ A j) : False := by
  have zrow0 : ∀ j, A e0 j = 0 := fun j => hexpl e0 j (by omega)
  have hc0 : c e0 = 0 := by
    rw [hc e0]
    exact Finset.sum_eq_zero (fun j _ => zrow0 j)
  have z4 : ∀ j : Fin s, 4 ≤ (j : ℕ) → A e4 j = 0 := fun j hj => hexpl e4 j (by omega)
  have z5 : ∀ j : Fin s, 5 ≤ (j : ℕ) → A e5 j = 0 := fun j hj => hexpl e5 j (by omega)
  have lowz : ∀ n : Fin s, (n : ℕ) ≤ 3 → ∀ j : Fin s, 4 ≤ (j : ℕ) → A n j = 0 :=
    fun n hn j hj => hexpl n j (by omega)
  have inT : ∀ i n : Fin s, τ i ≠ 0 → τ n ≠ 0 → c i = c n →
      (∑ j, (A i j - A n j) = 0) ∧ (∑ j, (A i j - A n j) * c j = 0) ∧
      (∑ j, (A i j - A n j) * c j ^ 2 = 0) ∧ (∑ j, (A i j - A n j) * c j ^ 3 = 0) ∧
      (∑ j, (A i j - A n j) * τ j = 0) ∧ (∑ j, (A i j - A n j) * (τ j * c j) = 0) := by
    intro i n hi hn hcn
    obtain ⟨s1, s2, s3, s4, s5⟩ := hon i n hi hn hcn
    have s0 : ∑ j, A i j = ∑ j, A n j := (hc i).symm.trans (hcn.trans (hc n))
    refine ⟨?_, sum_sub_w (A i) (A n) c s1, sum_sub_w (A i) (A n) (fun j => c j ^ 2) s2,
      sum_sub_w (A i) (A n) (fun j => c j ^ 3) s3, sum_sub_w (A i) (A n) τ s4,
      sum_sub_w (A i) (A n) (fun j => τ j * c j) s5⟩
    rw [Finset.sum_sub_distrib]
    exact sub_eq_zero.mpr s0
  have in5 : ∀ n : Fin s, (n : ℕ) ≤ 3 → τ e4 ≠ 0 → τ n ≠ 0 → c e4 = c n → False := by
    intro n hn hi hτn hcn
    obtain ⟨s0, s1, s2, s3, s4, s5⟩ := inT e4 n hi hτn hcn
    have key := kill5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 c τ (fun j => A e4 j - A n j)
      hc0 ht0 ha hau hav huv ht2 ht3
      (fun j hj => by simp [z4 j (by omega), lowz n hn j (by omega)])
      (by simp [z4 e4 (by omega), lowz n hn e4 (by omega)])
      s0 s1 s2 s3 s4 s5
    apply hdist e4 n (by omega) (by omega)
      (fun h => by
        have := congrArg Fin.val h
        omega)
    funext j
    exact sub_eq_zero.mp (key j)
  have t4 : τ e4 = 0 := by
    by_contra hne
    rcases hT3 e4 hne with h | h | h
    · exact in5 e1 (by omega) hne ht1 h
    · exact in5 e2 (by omega) hne ht2 h
    · exact in5 e3 (by omega) hne ht3 h
  obtain ⟨o1, o2, o3, o4, o5⟩ := hoff e4 t4
  have o0 : ∑ j, A e4 j = c e4 := (hc e4).symm
  have hw : c e4 ≠ 0 := by
    intro hw0
    have key := kill5 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 c τ (A e4)
      hc0 ht0 ha hau hav huv ht2 ht3
      (fun j hj => z4 j (by omega)) (z4 e4 (by omega))
      (o0.trans hw0)
      (by rw [o1, hw0]; norm_num) (by rw [o2, hw0]; norm_num) (by rw [o3, hw0]; norm_num)
      o4 o5
    apply hdist e4 e0 (by omega) (by omega)
      (fun h => by
        have := congrArg Fin.val h
        omega)
    funext j
    rw [key j, zrow0 j]
  have st6 : ∀ (r : Fin s → ℝ) (W : ℝ), (∀ j : Fin s, 5 ≤ (j : ℕ) → r j = 0) →
      ∑ j, r j = W → ∑ j, r j * c j = W ^ 2 / 2 → ∑ j, r j * c j ^ 2 = W ^ 3 / 3 →
      ∑ j, r j * c j ^ 3 = W ^ 4 / 4 → ∑ j, r j * τ j = 0 →
      ∑ j, r j * (τ j * c j) = 0 →
      (∀ j, r j = 0) ∨ (W = c e4 ∧ ∀ j, r j = A e4 j) :=
    fun r W hr q0 q1 q2 q3 q4 q5 =>
      stage6 h52 e0 e1 e2 e3 e4 h0 h1 h2 h3 h4 c τ (A e4) r W hc0 ht0 t4 hw hau ht1 ht2
        (fun j hj => z4 j (by omega)) (z4 e4 (by omega)) hr
        o0 o1 o2 o3 o4 o5 q0 q1 q2 q3 q4 q5
  have in6 : ∀ n : Fin s, (n : ℕ) ≤ 3 → τ e5 ≠ 0 → τ n ≠ 0 → c e5 = c n → False := by
    intro n hn hi hτn hcn
    obtain ⟨s0, s1, s2, s3, s4, s5⟩ := inT e5 n hi hτn hcn
    rcases st6 (fun j => A e5 j - A n j) 0
        (fun j hj => by simp [z5 j hj, lowz n hn j (by omega)])
        s0 (s1.trans (by norm_num)) (s2.trans (by norm_num)) (s3.trans (by norm_num))
        s4 s5 with key | ⟨hW, -⟩
    · apply hdist e5 n (by omega) (by omega)
        (fun h => by
          have := congrArg Fin.val h
          omega)
      funext j
      exact sub_eq_zero.mp (key j)
    · exact hw hW.symm
  have t5 : τ e5 = 0 := by
    by_contra hne
    rcases hT3 e5 hne with h | h | h
    · exact in6 e1 (by omega) hne ht1 h
    · exact in6 e2 (by omega) hne ht2 h
    · exact in6 e3 (by omega) hne ht3 h
  obtain ⟨u1, u2, u3, u4, u5⟩ := hoff e5 t5
  rcases st6 (A e5) (c e5) z5 (hc e5).symm u1 u2 u3 u4 u5 with key | ⟨-, key⟩
  · apply hdist e5 e0 (by omega) (by omega)
      (fun h => by
        have := congrArg Fin.val h
        omega)
    funext j
    rw [key j, zrow0 j]
  · apply hdist e5 e4 (by omega) (by omega)
      (fun h => by
        have := congrArg Fin.val h
        omega)
    funext j
    exact key j

theorem li3 {s : ℕ} (τ c : Fin s → ℝ) (i1 i2 i3 : Fin s)
    (k1 : τ i1 ≠ 0) (k2 : τ i2 ≠ 0) (k3 : τ i3 ≠ 0)
    (n12 : c i1 ≠ c i2) (n13 : c i1 ≠ c i3) (n23 : c i2 ≠ c i3) :
    LinearIndependent ℝ ![τ, τ * c, τ * c ^ 2] := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have key : ∀ i, τ i * (g 0 + g 1 * c i + g 2 * c i ^ 2) = 0 := by
    intro i
    have hgi := congrFun hg i
    simp [Fin.sum_univ_three] at hgi
    linear_combination hgi
  have p1 : g 0 + g 1 * c i1 + g 2 * c i1 ^ 2 = 0 :=
    (mul_eq_zero.mp (key i1)).resolve_left k1
  have p2 : g 0 + g 1 * c i2 + g 2 * c i2 ^ 2 = 0 :=
    (mul_eq_zero.mp (key i2)).resolve_left k2
  have p3 : g 0 + g 1 * c i3 + g 2 * c i3 ^ 2 = 0 :=
    (mul_eq_zero.mp (key i3)).resolve_left k3
  have d12 : (c i1 - c i2) * (g 1 + g 2 * (c i1 + c i2)) = 0 := by
    linear_combination p1 - p2
  have d13 : (c i1 - c i3) * (g 1 + g 2 * (c i1 + c i3)) = 0 := by
    linear_combination p1 - p3
  have f12 : g 1 + g 2 * (c i1 + c i2) = 0 :=
    (mul_eq_zero.mp d12).resolve_left (sub_ne_zero.mpr n12)
  have f13 : g 1 + g 2 * (c i1 + c i3) = 0 :=
    (mul_eq_zero.mp d13).resolve_left (sub_ne_zero.mpr n13)
  have g2z : g 2 * (c i2 - c i3) = 0 := by linear_combination f12 - f13
  have G2 : g 2 = 0 := (mul_eq_zero.mp g2z).resolve_right (sub_ne_zero.mpr n23)
  have G1 : g 1 = 0 := by linear_combination f12 - (c i1 + c i2) * G2
  have G0 : g 0 = 0 := by linear_combination p1 - c i1 * G1 - c i1 ^ 2 * G2
  intro i
  fin_cases i
  · first | exact G0 | simpa using G0
  · first | exact G1 | simpa using G1
  · first | exact G2 | simpa using G2

theorem struct3 {s : ℕ} (W : Submodule ℝ (Fin s → ℝ)) (τ c : Fin s → ℝ)
    (hW : Module.finrank ℝ W = 3)
    (m0 : τ ∈ W) (m1 : τ * c ∈ W) (m2 : τ * c ^ 2 ∈ W)
    (i1 i2 i3 : Fin s) (k1 : τ i1 ≠ 0) (k2 : τ i2 ≠ 0) (k3 : τ i3 ≠ 0)
    (n12 : c i1 ≠ c i2) (n13 : c i1 ≠ c i3) (n23 : c i2 ≠ c i3)
    (v : Fin s → ℝ) (hv : v ∈ W) :
    ∃ α β γ : ℝ, ∀ i, v i = τ i * (α + β * c i + γ * c i ^ 2) := by
  have hli := li3 τ c i1 i2 i3 k1 k2 k3 n12 n13 n23
  have hfr : Module.finrank ℝ (Submodule.span ℝ (Set.range ![τ, τ * c, τ * c ^ 2])) = 3 := by
    rw [finrank_span_eq_card hli, Fintype.card_fin]
  have hle : Submodule.span ℝ (Set.range ![τ, τ * c, τ * c ^ 2]) ≤ W := by
    rw [Submodule.span_le]
    rintro _ ⟨k, rfl⟩
    fin_cases k
    · first | exact m0 | simpa using m0
    · first | exact m1 | simpa using m1
    · first | exact m2 | simpa using m2
  have heq := Submodule.eq_of_le_of_finrank_eq hle (hfr.trans hW.symm)
  rw [← heq] at hv
  rw [Submodule.mem_span_range_iff_exists_fun] at hv
  obtain ⟨g, hg⟩ := hv
  refine ⟨g 0, g 1, g 2, fun i => ?_⟩
  have hgi := congrFun hg i
  simp [Fin.sum_univ_three] at hgi
  linear_combination (-1 : ℝ) * hgi

set_option maxHeartbeats 1000000 in
theorem pigeon3 (x y z a u v w : ℝ) (hau : a ≠ u) (hav : a ≠ v) (huv : u ≠ v)
    (ha : a = x ∨ a = y ∨ a = z) (hu : u = x ∨ u = y ∨ u = z)
    (hv : v = x ∨ v = y ∨ v = z) (hw : w = x ∨ w = y ∨ w = z) :
    w = a ∨ w = u ∨ w = v := by
  rcases ha with rfl | rfl | rfl <;> rcases hu with rfl | rfl | rfl <;>
    rcases hv with rfl | rfl | rfl <;> rcases hw with rfl | rfl | rfl <;> simp_all

theorem mv_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A w i = ∑ j, A i j * w j := rfl

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i
      = (∑ j, A i j * Spec12.nodes A j) - (1 / 2 : ℝ) * Spec12.nodes A i ^ 2 := by
  first
    | rfl
    | simp [Blueprint12.tau, Matrix.mulVec, dotProduct]

theorem d3_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 3 i
      = (∑ j, A i j * Spec12.nodes A j ^ 2) - (1 / 3 : ℝ) * Spec12.nodes A i ^ 3 := by
  first
    | rfl
    | simp [Blueprint12.d, Matrix.mulVec, dotProduct]

theorem d4_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 4 i
      = (∑ j, A i j * Spec12.nodes A j ^ 3) - (1 / 4 : ℝ) * Spec12.nodes A i ^ 4 := by
  first
    | rfl
    | simp [Blueprint12.d, Matrix.mulVec, dotProduct]

set_option maxHeartbeats 1000000 in
theorem main : Blueprint12.C2_3 → Blueprint12.C3_7 → Blueprint12.C5_2 → Blueprint12.C5_4 := by
  intro h23 h37 h52
  unfold Blueprint12.C5_4
  intro s A hexpl hc2 hrows hdim hm
  unfold Blueprint12.C2_3 at h23
  unfold Blueprint12.C3_7 at h37
  obtain ⟨hA, ⟨-, -, hDE, hAD, -⟩, -, ⟨-, -, hD2, -⟩, ⟨-, hmonoD, hcE, hdD, hDleE⟩⟩ :=
    h23 s A
  unfold Blueprint12.RowsDistinct at hrows
  obtain ⟨hs6, hdist⟩ := hrows
  have hrows4 : Blueprint12.RowsDistinct A 4 := by
    unfold Blueprint12.RowsDistinct
    exact ⟨by omega, fun i j hi hj hij => hdist i j (by omega) (by omega) hij⟩
  have hsurj := (h37 s A hexpl hc2).2 hrows4
  obtain ⟨e0, h0⟩ : ∃ e : Fin s, (e : ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
  obtain ⟨e1, h1⟩ : ∃ e : Fin s, (e : ℕ) = 1 := ⟨⟨1, by omega⟩, rfl⟩
  obtain ⟨e2, h2⟩ : ∃ e : Fin s, (e : ℕ) = 2 := ⟨⟨2, by omega⟩, rfl⟩
  obtain ⟨e3, h3⟩ : ∃ e : Fin s, (e : ℕ) = 3 := ⟨⟨3, by omega⟩, rfl⟩
  obtain ⟨e4, h4⟩ : ∃ e : Fin s, (e : ℕ) = 4 := ⟨⟨4, by omega⟩, rfl⟩
  obtain ⟨e5, h5⟩ : ∃ e : Fin s, (e : ℕ) = 5 := ⟨⟨5, by omega⟩, rfl⟩
  obtain ⟨-, -, hD0⟩ := hA hexpl e0 h0
  have hc2' := hc2
  unfold Blueprint12.SecondNodeNe at hc2'
  obtain ⟨i0, hi0, hne0⟩ := hc2'
  have ha : Spec12.nodes A e1 ≠ 0 := by
    have e : i0 = e1 := Fin.ext (hi0.trans h1.symm)
    rw [e] at hne0
    exact hne0
  have hτ2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have m0 : Blueprint12.tau A ∈ Blueprint12.D A 4 := hmonoD 2 4 (by norm_num) hτ2
  have hτc3 : Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A 3 := by
    have h := hDE 2 1 _ _ hτ2 (hcE 1 1 le_rfl)
    rw [pow_one] at h
    exact h
  have m1 : Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A 4 :=
    hmonoD 3 4 (by norm_num) hτc3
  have m2 : Blueprint12.tau A * Spec12.nodes A ^ 2 ∈ Blueprint12.D A 4 :=
    hDE 2 2 _ _ hτ2 (hcE 2 2 le_rfl)
  have mtt : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 4 :=
    hDE 2 2 _ _ hτ2 (hDleE 2 hτ2)
  have md3 : Blueprint12.d A 3 ∈ Blueprint12.D A 4 :=
    hmonoD 3 4 (by norm_num) (hdD 3 (by norm_num))
  have md4 : Blueprint12.d A 4 ∈ Blueprint12.D A 4 := hdD 4 (by norm_num)
  have mAt : Matrix.mulVec A (Blueprint12.tau A) ∈ Blueprint12.D A 4 :=
    hmonoD 3 4 (by norm_num) (hAD 2 _ hτ2)
  have mAtc : Matrix.mulVec A (Blueprint12.tau A * Spec12.nodes A) ∈ Blueprint12.D A 4 :=
    hAD 3 _ hτc3
  unfold Blueprint12.m at hm
  rw [Set.ncard_eq_three] at hm
  obtain ⟨x, y, z, hxy, hxz, hyz, hS⟩ := hm
  have hx : x ∈ Spec12.nodes A '' Blueprint12.T A := by
    rw [hS]
    simp
  have hy : y ∈ Spec12.nodes A '' Blueprint12.T A := by
    rw [hS]
    simp
  have hz : z ∈ Spec12.nodes A '' Blueprint12.T A := by
    rw [hS]
    simp
  obtain ⟨i1, hi1, hx1⟩ := hx
  obtain ⟨i2, hi2, hy2⟩ := hy
  obtain ⟨i3, hi3, hz3⟩ := hz
  have ti1 : Blueprint12.tau A i1 ≠ 0 := hi1
  have ti2 : Blueprint12.tau A i2 ≠ 0 := hi2
  have ti3 : Blueprint12.tau A i3 ≠ 0 := hi3
  have n12 : Spec12.nodes A i1 ≠ Spec12.nodes A i2 := by
    rw [hx1, hy2]
    exact hxy
  have n13 : Spec12.nodes A i1 ≠ Spec12.nodes A i3 := by
    rw [hx1, hz3]
    exact hxz
  have n23 : Spec12.nodes A i2 ≠ Spec12.nodes A i3 := by
    rw [hy2, hz3]
    exact hyz
  have hstruct : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 4 → ∃ α β γ : ℝ, ∀ i,
      v i = Blueprint12.tau A i * (α + β * Spec12.nodes A i + γ * Spec12.nodes A i ^ 2) :=
    fun v hv => struct3 (Blueprint12.D A 4) (Blueprint12.tau A) (Spec12.nodes A) hdim
      m0 m1 m2 i1 i2 i3 ti1 ti2 ti3 n12 n13 n23 v hv
  have hZ : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 4 → ∀ i,
      Blueprint12.tau A i = 0 → v i = 0 := by
    intro v hv i hi
    obtain ⟨α, β, γ, h⟩ := hstruct v hv
    rw [h i, hi, zero_mul]
  obtain ⟨q0, q1, q2, hq⟩ := hstruct _ mtt
  have hQ : ∀ i, Blueprint12.tau A i ≠ 0 → Blueprint12.tau A i
      = q0 + q1 * Spec12.nodes A i + q2 * Spec12.nodes A i ^ 2 := by
    intro i hi
    have hqi : Blueprint12.tau A i * Blueprint12.tau A i = Blueprint12.tau A i
        * (q0 + q1 * Spec12.nodes A i + q2 * Spec12.nodes A i ^ 2) := hq i
    exact mul_left_cancel₀ hi hqi
  have hEQ : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 4 → ∀ i n,
      Blueprint12.tau A i ≠ 0 → Blueprint12.tau A n ≠ 0 →
      Spec12.nodes A i = Spec12.nodes A n → v i = v n := by
    intro v hv i n hi hn hcn
    obtain ⟨α, β, γ, h⟩ := hstruct v hv
    rw [h i, h n, hQ i hi, hQ n hn, hcn]
  obtain ⟨v1, hv1, hv1'⟩ := hsurj 1 0 0
  obtain ⟨v2, hv2, hv2'⟩ := hsurj 0 1 0
  obtain ⟨v3, hv3, hv3'⟩ := hsurj 0 0 1
  have a11 : v1 e1 = 1 := (hv1' e1).1 h1
  have a12 : v1 e2 = 0 := (hv1' e2).2.1 h2
  have a13 : v1 e3 = 0 := (hv1' e3).2.2 h3
  have a22 : v2 e2 = 1 := (hv2' e2).2.1 h2
  have a23 : v2 e3 = 0 := (hv2' e3).2.2 h3
  have a33 : v3 e3 = 1 := (hv3' e3).2.2 h3
  have t1 : Blueprint12.tau A e1 ≠ 0 := fun h => by
    have hh := hZ v1 hv1 e1 h
    rw [a11] at hh
    exact one_ne_zero hh
  have t2 : Blueprint12.tau A e2 ≠ 0 := fun h => by
    have hh := hZ v2 hv2 e2 h
    rw [a22] at hh
    exact one_ne_zero hh
  have t3 : Blueprint12.tau A e3 ≠ 0 := fun h => by
    have hh := hZ v3 hv3 e3 h
    rw [a33] at hh
    exact one_ne_zero hh
  have hau : Spec12.nodes A e1 ≠ Spec12.nodes A e2 := fun h => by
    have hh := hEQ v1 hv1 e1 e2 t1 t2 h
    rw [a11, a12] at hh
    exact one_ne_zero hh
  have hav : Spec12.nodes A e1 ≠ Spec12.nodes A e3 := fun h => by
    have hh := hEQ v1 hv1 e1 e3 t1 t3 h
    rw [a11, a13] at hh
    exact one_ne_zero hh
  have huv : Spec12.nodes A e2 ≠ Spec12.nodes A e3 := fun h => by
    have hh := hEQ v2 hv2 e2 e3 t2 t3 h
    rw [a22, a23] at hh
    exact one_ne_zero hh
  have memS : ∀ i, Blueprint12.tau A i ≠ 0 →
      Spec12.nodes A i = x ∨ Spec12.nodes A i = y ∨ Spec12.nodes A i = z := by
    intro i hi
    have hmem : Spec12.nodes A i ∈ Spec12.nodes A '' Blueprint12.T A :=
      Set.mem_image_of_mem _ (show i ∈ Blueprint12.T A from hi)
    rw [hS] at hmem
    simpa using hmem
  have hT3 : ∀ i, Blueprint12.tau A i ≠ 0 →
      Spec12.nodes A i = Spec12.nodes A e1 ∨ Spec12.nodes A i = Spec12.nodes A e2 ∨
      Spec12.nodes A i = Spec12.nodes A e3 := by
    intro i hi
    exact pigeon3 x y z _ _ _ _ hau hav huv (memS e1 t1) (memS e2 t2) (memS e3 t3)
      (memS i hi)
  refine core h52 A (Spec12.nodes A) (Blueprint12.tau A) e0 e1 e2 e3 e4 e5
    h0 h1 h2 h3 h4 h5 (fun i j hij => hexpl i j hij) (fun i => rfl) (hD0 2 _ hτ2)
    ha hau hav huv t1 t2 t3 hT3 ?_ ?_ hdist
  · intro i hi
    refine ⟨?_, ?_, ?_, hZ _ mAt i hi, hZ _ mAtc i hi⟩
    · linear_combination hi - tau_apply A i
    · linear_combination (hZ _ md3 i hi) - d3_apply A i
    · linear_combination (hZ _ md4 i hi) - d4_apply A i
  · intro i n hi hn hcn
    refine ⟨?_, ?_, ?_, hEQ _ mAt i n hi hn hcn, hEQ _ mAtc i n hi hn hcn⟩
    · linear_combination (hEQ _ m0 i n hi hn hcn) - tau_apply A i + tau_apply A n
        + (1 / 2 : ℝ) * (Spec12.nodes A i + Spec12.nodes A n) * hcn
    · linear_combination (hEQ _ md3 i n hi hn hcn) - d3_apply A i + d3_apply A n
        + (1 / 3 : ℝ) * (Spec12.nodes A i ^ 2 + Spec12.nodes A i * Spec12.nodes A n
          + Spec12.nodes A n ^ 2) * hcn
    · linear_combination (hEQ _ md4 i n hi hn hcn) - d4_apply A i + d4_apply A n
        + (1 / 4 : ℝ) * (Spec12.nodes A i ^ 3 + Spec12.nodes A i ^ 2 * Spec12.nodes A n
          + Spec12.nodes A i * Spec12.nodes A n ^ 2 + Spec12.nodes A n ^ 3) * hcn
-- END of the proposed text

end T12_5_4
