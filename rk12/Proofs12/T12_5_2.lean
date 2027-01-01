/-
Task T12-5.2 (track 12): three moments
Claim: Blueprint12.C5_2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5

set_option autoImplicit false

namespace T12_5_2

-- BEGIN of the proposed text
theorem moments_Y (Y L H : ℝ) (h1 : L + 2 * H = Y ^ 2) (h2 : L + 3 * H = Y ^ 3)
    (h3 : L + 4 * H = Y ^ 4) : Y = 0 ∨ Y = 1 := by
  have hY : Y ^ 2 * (Y - 1) ^ 2 = 0 := by
    have e : Y ^ 2 * (Y - 1) ^ 2 = Y ^ 4 - 2 * Y ^ 3 + Y ^ 2 := by ring
    rw [e]
    linarith
  rcases mul_eq_zero.mp hY with h | h
  · left
    by_contra hne
    exact pow_ne_zero 2 hne h
  · right
    by_contra hne
    have hne' : Y - 1 ≠ 0 := sub_ne_zero.mpr hne
    exact pow_ne_zero 2 hne' h

theorem moments_case0 (Y L H : ℝ) (h1 : L + 2 * H = Y ^ 2) (h2 : L + 3 * H = Y ^ 3)
    (h : Y = 0) : L = 0 ∧ H = 0 := by
  have p2 : Y ^ 2 = 0 := by
    first
      | (rw [h]; norm_num; done)
      | (rw [h]; done)
      | simp [h]
  have p3 : Y ^ 3 = 0 := by
    first
      | (rw [h]; norm_num; done)
      | (rw [h]; done)
      | simp [h]
  have e1 : L + 2 * H = 0 := by rw [h1]; exact p2
  have e2 : L + 3 * H = 0 := by rw [h2]; exact p3
  constructor
  · linarith
  · linarith

theorem moments_case1 (Y L H : ℝ) (h1 : L + 2 * H = Y ^ 2) (h2 : L + 3 * H = Y ^ 3)
    (h : Y = 1) : L = 1 ∧ H = 0 := by
  have p2 : Y ^ 2 = 1 := by
    first
      | (rw [h]; norm_num; done)
      | (rw [h]; done)
      | simp [h]
  have p3 : Y ^ 3 = 1 := by
    first
      | (rw [h]; norm_num; done)
      | (rw [h]; done)
      | simp [h]
  have e1 : L + 2 * H = 1 := by rw [h1]; exact p2
  have e2 : L + 3 * H = 1 := by rw [h2]; exact p3
  constructor
  · linarith
  · linarith

theorem moments_b (L H : ℝ) (h1 : L + 2 * H = 0) (h2 : L + 3 * H = 0) :
    L = 0 ∧ H = 0 := by
  constructor
  · linarith
  · linarith

theorem main : Blueprint12.C5_2 := by
  intro Y L H
  constructor
  · intro h1 h2 h3
    rcases moments_Y Y L H h1 h2 h3 with h | h
    · left
      exact ⟨h, moments_case0 Y L H h1 h2 h⟩
    · right
      exact ⟨h, moments_case1 Y L H h1 h2 h⟩
  · intro h1 h2
    exact moments_b L H h1 h2
-- END of the proposed text

end T12_5_2
