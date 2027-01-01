/-
Task T12-5.5 (track 12): Lemma (C)
Claim: Blueprint12.C5_5   using T12-2.3, T12-3.7, T12-3.8, T12-5.2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_5_5

-- BEGIN of the proposed text
theorem fin_ne {s : ℕ} {i j : Fin s} (h : (i : ℕ) ≠ (j : ℕ)) : i ≠ j :=
  fun e => h (congrArg Fin.val e)

theorem expl_zero {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : A i j = 0 := by
  first
    | exact hE i j (Fin.le_def.mpr h)
    | exact hE i j h
    | exact hE i j (Fin.le_iff_val_le_val.mpr h)

theorem sum_four {s : ℕ} (f : Fin s → ℝ) (a b c e : Fin s)
    (hab : a ≠ b) (hac : a ≠ c) (hae : a ≠ e) (hbc : b ≠ c) (hbe : b ≠ e) (hce : c ≠ e)
    (h : ∀ j : Fin s, j ≠ a → j ≠ b → j ≠ c → j ≠ e → f j = 0) :
    ∑ j : Fin s, f j = f a + f b + f c + f e := by
  have hsub : ∑ j ∈ ({a, b, c, e} : Finset (Fin s)), f j = ∑ j : Fin s, f j := by
    apply Finset.sum_subset (Finset.subset_univ _)
    intro j _ hj
    apply h j
    · intro e1; apply hj; rw [e1]; simp
    · intro e1; apply hj; rw [e1]; simp
    · intro e1; apply hj; rw [e1]; simp
    · intro e1; apply hj; rw [e1]; simp
  have h1 : a ∉ ({b, c, e} : Finset (Fin s)) := by simp [hab, hac, hae]
  have h2 : b ∉ ({c, e} : Finset (Fin s)) := by simp [hbc, hbe]
  have h3 : c ∉ ({e} : Finset (Fin s)) := by simp [hce]
  rw [← hsub, Finset.sum_insert h1, Finset.sum_insert h2, Finset.sum_insert h3,
    Finset.sum_singleton]
  ring

theorem mulVec_row {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i0 i1 i2 i3 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3) (i : Fin s) (hi : (i : ℕ) ≤ 4) (f : Fin s → ℝ) :
    Matrix.mulVec A f i = A i i0 * f i0 + A i i1 * f i1 + A i i2 * f i2 + A i i3 * f i3 := by
  have hs : Matrix.mulVec A f i = ∑ j : Fin s, A i j * f j := by
    first
      | rfl
      | simp [Matrix.mulVec, dotProduct]
  rw [hs]
  exact sum_four (fun j => A i j * f j) i0 i1 i2 i3
    (fin_ne (by omega)) (fin_ne (by omega)) (fin_ne (by omega))
    (fin_ne (by omega)) (fin_ne (by omega)) (fin_ne (by omega))
    (by
      intro j hj0 hj1 hj2 hj3
      have hv0 : (j : ℕ) ≠ 0 := fun e => hj0 (Fin.ext (by omega))
      have hv1 : (j : ℕ) ≠ 1 := fun e => hj1 (Fin.ext (by omega))
      have hv2 : (j : ℕ) ≠ 2 := fun e => hj2 (Fin.ext (by omega))
      have hv3 : (j : ℕ) ≠ 3 := fun e => hj3 (Fin.ext (by omega))
      show A i j * f j = 0
      rw [expl_zero hE i j (by omega), zero_mul])

theorem row_ext {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i0 i1 i2 i3 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3) (i k : Fin s) (hi : (i : ℕ) ≤ 4) (hk : (k : ℕ) ≤ 4)
    (e0 : A i i0 = A k i0) (e1 : A i i1 = A k i1) (e2 : A i i2 = A k i2)
    (e3 : A i i3 = A k i3) : A i = A k := by
  funext j
  by_cases hj0 : j = i0
  · rw [hj0]; exact e0
  by_cases hj1 : j = i1
  · rw [hj1]; exact e1
  by_cases hj2 : j = i2
  · rw [hj2]; exact e2
  by_cases hj3 : j = i3
  · rw [hj3]; exact e3
  have hv0 : (j : ℕ) ≠ 0 := fun e => hj0 (Fin.ext (by omega))
  have hv1 : (j : ℕ) ≠ 1 := fun e => hj1 (Fin.ext (by omega))
  have hv2 : (j : ℕ) ≠ 2 := fun e => hj2 (Fin.ext (by omega))
  have hv3 : (j : ℕ) ≠ 3 := fun e => hj3 (Fin.ext (by omega))
  rw [expl_zero hE i j (by omega), expl_zero hE k j (by omega)]

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      Matrix.mulVec A (Spec12.nodes A) i - (1 / 2) * Spec12.nodes A i ^ 2 := by
  first
    | rfl
    | (simp [Blueprint12.tau]; done)
    | (unfold Blueprint12.tau; simp only [Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul])

theorem tau_apply1 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      Matrix.mulVec A (Spec12.nodes A ^ 1) i - (1 / 2) * Spec12.nodes A i ^ 2 := by
  have h : Spec12.nodes A ^ 1 = Spec12.nodes A := pow_one _
  have e := tau_apply A i
  rw [h]
  exact e

theorem d3_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 3 i =
      Matrix.mulVec A (Spec12.nodes A ^ 2) i - (1 / 3) * Spec12.nodes A i ^ 3 := by
  have hc : ((3 : ℕ) : ℝ) = 3 := by norm_num
  first
    | (simp [Blueprint12.d]; done)
    | (unfold Blueprint12.d; simp only [Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]; norm_num; done)
    | (have hd : Blueprint12.d A 3 i = Matrix.mulVec A (Spec12.nodes A ^ (3 - 1)) i - (1 / ((3 : ℕ) : ℝ)) * Spec12.nodes A i ^ 3 := rfl; rw [hd, hc]; all_goals first | rfl | norm_num)

theorem d4_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 4 i =
      Matrix.mulVec A (Spec12.nodes A ^ 3) i - (1 / 4) * Spec12.nodes A i ^ 4 := by
  have hc : ((4 : ℕ) : ℝ) = 4 := by norm_num
  first
    | (simp [Blueprint12.d]; done)
    | (unfold Blueprint12.d; simp only [Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]; norm_num; done)
    | (have hd : Blueprint12.d A 4 i = Matrix.mulVec A (Spec12.nodes A ^ (4 - 1)) i - (1 / ((4 : ℕ) : ℝ)) * Spec12.nodes A i ^ 4 := rfl; rw [hd, hc]; all_goals first | rfl | norm_num)

theorem pow_zero_at {s : ℕ} (f : Fin s → ℝ) (i : Fin s) (hf : f i = 0) (n : ℕ)
    (hn : n ≠ 0) : (f ^ n) i = 0 := by
  have h : (f ^ n) i = f i ^ n := by first | rfl | simp
  rw [h, hf]
  first
    | exact zero_pow hn
    | simp [hn]

theorem vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i0 i1 i2 i3 i4 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3) (h4 : (i4 : ℕ) = 4) (f : Fin s → ℝ) (hf : f i0 = 0) :
    Matrix.mulVec A f i1 = 0 ∧
    Matrix.mulVec A f i2 = A i2 i1 * f i1 ∧
    Matrix.mulVec A f i3 = A i3 i1 * f i1 + A i3 i2 * f i2 ∧
    Matrix.mulVec A f i4 = A i4 i1 * f i1 + A i4 i2 * f i2 + A i4 i3 * f i3 := by
  have e1 := mulVec_row hE i0 i1 i2 i3 h0 h1 h2 h3 i1 (by omega) f
  have e2 := mulVec_row hE i0 i1 i2 i3 h0 h1 h2 h3 i2 (by omega) f
  have e3 := mulVec_row hE i0 i1 i2 i3 h0 h1 h2 h3 i3 (by omega) f
  have e4 := mulVec_row hE i0 i1 i2 i3 h0 h1 h2 h3 i4 (by omega) f
  have z11 := expl_zero hE i1 i1 (by omega)
  have z12 := expl_zero hE i1 i2 (by omega)
  have z13 := expl_zero hE i1 i3 (by omega)
  have z22 := expl_zero hE i2 i2 (by omega)
  have z23 := expl_zero hE i2 i3 (by omega)
  have z33 := expl_zero hE i3 i3 (by omega)
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination e1 + A i1 i0 * hf + f i1 * z11 + f i2 * z12 + f i3 * z13
  · linear_combination e2 + A i2 i0 * hf + f i2 * z22 + f i3 * z23
  · linear_combination e3 + A i3 i0 * hf + f i3 * z33
  · linear_combination e4 + A i4 i0 * hf

theorem node_vals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i0 i1 i2 i3 i4 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3) (h4 : (i4 : ℕ) = 4) :
    Spec12.nodes A i0 = 0 ∧
    Spec12.nodes A i1 = A i1 i0 ∧
    Spec12.nodes A i2 = A i2 i0 + A i2 i1 ∧
    Spec12.nodes A i3 = A i3 i0 + A i3 i1 + A i3 i2 ∧
    Spec12.nodes A i4 = A i4 i0 + A i4 i1 + A i4 i2 + A i4 i3 := by
  have key : ∀ i : Fin s, (i : ℕ) ≤ 4 →
      Spec12.nodes A i = A i i0 + A i i1 + A i i2 + A i i3 := by
    intro i hi
    have hn : Spec12.nodes A i = ∑ j : Fin s, A i j := rfl
    rw [hn]
    exact sum_four (fun j => A i j) i0 i1 i2 i3
      (fin_ne (by omega)) (fin_ne (by omega)) (fin_ne (by omega))
      (fin_ne (by omega)) (fin_ne (by omega)) (fin_ne (by omega))
      (by
        intro j hj0 hj1 hj2 hj3
        have hv0 : (j : ℕ) ≠ 0 := fun e => hj0 (Fin.ext (by omega))
        have hv1 : (j : ℕ) ≠ 1 := fun e => hj1 (Fin.ext (by omega))
        have hv2 : (j : ℕ) ≠ 2 := fun e => hj2 (Fin.ext (by omega))
        have hv3 : (j : ℕ) ≠ 3 := fun e => hj3 (Fin.ext (by omega))
        show A i j = 0
        exact expl_zero hE i j (by omega))
  have z00 := expl_zero hE i0 i0 (by omega)
  have z01 := expl_zero hE i0 i1 (by omega)
  have z02 := expl_zero hE i0 i2 (by omega)
  have z03 := expl_zero hE i0 i3 (by omega)
  have z11 := expl_zero hE i1 i1 (by omega)
  have z12 := expl_zero hE i1 i2 (by omega)
  have z13 := expl_zero hE i1 i3 (by omega)
  have z22 := expl_zero hE i2 i2 (by omega)
  have z23 := expl_zero hE i2 i3 (by omega)
  have z33 := expl_zero hE i3 i3 (by omega)
  have k0 := key i0 (by omega)
  have k1 := key i1 (by omega)
  have k2 := key i2 (by omega)
  have k3 := key i3 (by omega)
  have k4 := key i4 (by omega)
  refine ⟨?_, ?_, ?_, ?_, k4⟩
  · linear_combination k0 + z00 + z01 + z02 + z03
  · linear_combination k1 + z11 + z12 + z13
  · linear_combination k2 + z22 + z23
  · linear_combination k3 + z33

theorem dvals {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ} (hE : Spec12.Explicit A)
    (i0 i1 i2 i3 i4 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3) (h4 : (i4 : ℕ) = 4) (hc0 : Spec12.nodes A i0 = 0)
    (n k : ℕ) (hn : n ≠ 0) (κ : ℝ) (F : Fin s → ℝ)
    (hF : ∀ i, F i = Matrix.mulVec A (Spec12.nodes A ^ n) i - κ * Spec12.nodes A i ^ k) :
    F i1 = -(κ * Spec12.nodes A i1 ^ k) ∧
    F i2 = A i2 i1 * Spec12.nodes A i1 ^ n - κ * Spec12.nodes A i2 ^ k ∧
    F i3 = A i3 i1 * Spec12.nodes A i1 ^ n + A i3 i2 * Spec12.nodes A i2 ^ n
      - κ * Spec12.nodes A i3 ^ k ∧
    F i4 = A i4 i1 * Spec12.nodes A i1 ^ n + A i4 i2 * Spec12.nodes A i2 ^ n
      + A i4 i3 * Spec12.nodes A i3 ^ n - κ * Spec12.nodes A i4 ^ k := by
  have hf0 : (Spec12.nodes A ^ n) i0 = 0 := pow_zero_at (Spec12.nodes A) i0 hc0 n hn
  obtain ⟨v1, v2, v3, v4⟩ :=
    vals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 (Spec12.nodes A ^ n) hf0
  have w2 : Matrix.mulVec A (Spec12.nodes A ^ n) i2 = A i2 i1 * Spec12.nodes A i1 ^ n := by
    first
      | exact v2
      | simpa only [Pi.pow_apply] using v2
  have w3 : Matrix.mulVec A (Spec12.nodes A ^ n) i3 =
      A i3 i1 * Spec12.nodes A i1 ^ n + A i3 i2 * Spec12.nodes A i2 ^ n := by
    first
      | exact v3
      | simpa only [Pi.pow_apply] using v3
  have w4 : Matrix.mulVec A (Spec12.nodes A ^ n) i4 =
      A i4 i1 * Spec12.nodes A i1 ^ n + A i4 i2 * Spec12.nodes A i2 ^ n
        + A i4 i3 * Spec12.nodes A i3 ^ n := by
    first
      | exact v4
      | simpa only [Pi.pow_apply] using v4
  refine ⟨?_, ?_, ?_, ?_⟩
  · linear_combination hF i1 + v1
  · linear_combination hF i2 + w2
  · linear_combination hF i3 + w3
  · linear_combination hF i4 + w4

theorem mem_T_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    i ∈ Blueprint12.T A ↔ Blueprint12.tau A i ≠ 0 := by
  first
    | exact Iff.rfl
    | simp [Blueprint12.T]

theorem two_values {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i1 : Fin s)
    (h1 : Blueprint12.tau A i1 ≠ 0) (hm : Blueprint12.m A = 2) :
    ∃ β : ℝ, β ≠ Spec12.nodes A i1 ∧
      (∃ j : Fin s, Blueprint12.tau A j ≠ 0 ∧ Spec12.nodes A j = β) ∧
      (∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
        Spec12.nodes A i = Spec12.nodes A i1 ∨ Spec12.nodes A i = β) := by
  have hm' : (Spec12.nodes A '' Blueprint12.T A).ncard = 2 := hm
  obtain ⟨x, y, hxy, hS⟩ := Set.ncard_eq_two.mp hm'
  have hmem : ∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
      Spec12.nodes A i = x ∨ Spec12.nodes A i = y := by
    intro i hi
    have h : Spec12.nodes A i ∈ Spec12.nodes A '' Blueprint12.T A :=
      Set.mem_image_of_mem (Spec12.nodes A) ((mem_T_iff A i).mpr hi)
    rw [hS] at h
    simpa using h
  have hx : ∃ j : Fin s, Blueprint12.tau A j ≠ 0 ∧ Spec12.nodes A j = x := by
    have h : x ∈ Spec12.nodes A '' Blueprint12.T A := by
      rw [hS]; simp
    obtain ⟨j, hj, hjx⟩ := h
    exact ⟨j, (mem_T_iff A j).mp hj, hjx⟩
  have hy : ∃ j : Fin s, Blueprint12.tau A j ≠ 0 ∧ Spec12.nodes A j = y := by
    have h : y ∈ Spec12.nodes A '' Blueprint12.T A := by
      rw [hS]; simp
    obtain ⟨j, hj, hjy⟩ := h
    exact ⟨j, (mem_T_iff A j).mp hj, hjy⟩
  rcases hmem i1 h1 with h | h
  · refine ⟨y, ?_, hy, ?_⟩
    · rw [h]; exact Ne.symm hxy
    · intro i hi
      rcases hmem i hi with h' | h'
      · left; exact h'.trans h.symm
      · right; exact h'
  · refine ⟨x, ?_, hx, ?_⟩
    · rw [h]; exact hxy
    · intro i hi
      rcases hmem i hi with h' | h'
      · right; exact h'
      · left; exact h'.trans h.symm

theorem hmul_of {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (htau : Blueprint12.tau A ∈ Blueprint12.D A 2)
    (hDE : ∀ (j k : ℕ) (v w : Fin s → ℝ), v ∈ Blueprint12.D A j → w ∈ Blueprint12.E A k →
      v * w ∈ Blueprint12.D A (j + k))
    (hcE : ∀ j k : ℕ, k ≤ j → Spec12.nodes A ^ k ∈ Blueprint12.E A j) (x : ℝ) :
    ∃ u : Fin s → ℝ, u ∈ Blueprint12.D A 3 ∧
      ∀ i, u i = (Spec12.nodes A i - x) * Blueprint12.tau A i := by
  have h1 : Spec12.nodes A ^ 1 ∈ Blueprint12.E A 1 := hcE 1 1 (le_refl 1)
  have h0 : Spec12.nodes A ^ 0 ∈ Blueprint12.E A 1 := hcE 1 0 (Nat.zero_le 1)
  have hw : Spec12.nodes A ^ 1 - x • Spec12.nodes A ^ 0 ∈ Blueprint12.E A 1 :=
    Submodule.sub_mem _ h1 (Submodule.smul_mem _ x h0)
  have h : Blueprint12.tau A * (Spec12.nodes A ^ 1 - x • Spec12.nodes A ^ 0)
      ∈ Blueprint12.D A 3 := hDE 2 1 _ _ htau hw
  refine ⟨_, h, fun i => ?_⟩
  have e : (Blueprint12.tau A * (Spec12.nodes A ^ 1 - x • Spec12.nodes A ^ 0)) i =
      Blueprint12.tau A i * (Spec12.nodes A i ^ 1 - x * Spec12.nodes A i ^ 0) := by
    first
      | rfl
      | simp only [Pi.mul_apply, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]
  linear_combination e

theorem smul_vec {s : ℕ} (S : Submodule ℝ (Fin s → ℝ)) (u : Fin s → ℝ) (hu : u ∈ S)
    (k : ℝ) : ∃ e : Fin s → ℝ, e ∈ S ∧ ∀ i, e i = k * u i :=
  ⟨k • u, S.smul_mem k hu, fun i => by first | rfl | simp⟩

theorem comb2 {s : ℕ} (S : Submodule ℝ (Fin s → ℝ)) (V u w : Fin s → ℝ)
    (hV : V ∈ S) (hu : u ∈ S) (hw : w ∈ S) (a b : ℝ) :
    ∃ W : Fin s → ℝ, W ∈ S ∧ ∀ i, W i = V i - a * u i - b * w i :=
  ⟨V - a • u - b • w, S.sub_mem (S.sub_mem hV (S.smul_mem a hu)) (S.smul_mem b hw),
    fun i => by first | rfl | simp⟩

theorem comb3 {s : ℕ} (S : Submodule ℝ (Fin s → ℝ)) (V u w x : Fin s → ℝ)
    (hV : V ∈ S) (hu : u ∈ S) (hw : w ∈ S) (hx : x ∈ S) (a b c : ℝ) :
    ∃ W : Fin s → ℝ, W ∈ S ∧ ∀ i, W i = V i - a * u i - b * w i - c * x i :=
  ⟨V - a • u - b • w - c • x,
    S.sub_mem (S.sub_mem (S.sub_mem hV (S.smul_mem a hu)) (S.smul_mem b hw)) (S.smul_mem c hx),
    fun i => by first | rfl | simp⟩

theorem form2 {s : ℕ} (S : Submodule ℝ (Fin s → ℝ))
    (det : ∀ v : Fin s → ℝ, v ∈ S →
      (∀ i : Fin s, ((i : ℕ) = 1 → v i = 0) ∧ ((i : ℕ) = 2 → v i = 0)) → v = 0)
    (i1 i2 : Fin s) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (ea eb : Fin s → ℝ) (hea : ea ∈ S) (heb : eb ∈ S)
    (a1 : ea i1 = 1) (b1 : eb i1 = 0) (a2 : ea i2 = 0) (b2 : eb i2 = 1)
    (V : Fin s → ℝ) (hV : V ∈ S) (i : Fin s) :
    V i = ea i * V i1 + eb i * V i2 := by
  obtain ⟨W, hW, hW'⟩ := comb2 S V ea eb hV hea heb (V i1) (V i2)
  have hv : ∀ k : Fin s, ((k : ℕ) = 1 → W k = 0) ∧ ((k : ℕ) = 2 → W k = 0) := by
    intro k
    constructor
    · intro hk
      have hk1 : k = i1 := Fin.ext (by omega)
      rw [hk1]
      linear_combination hW' i1 - V i1 * a1 - V i2 * b1
    · intro hk
      have hk2 : k = i2 := Fin.ext (by omega)
      rw [hk2]
      linear_combination hW' i2 - V i1 * a2 - V i2 * b2
  have hW0 : W = 0 := det W hW hv
  have hWi : W i = 0 := by
    first
      | exact congrFun hW0 i
      | simp [hW0]
  linear_combination hWi - hW' i

theorem form3 {s : ℕ} (S : Submodule ℝ (Fin s → ℝ))
    (det : ∀ v : Fin s → ℝ, v ∈ S →
      (∀ i : Fin s, ((i : ℕ) = 1 → v i = 0) ∧ ((i : ℕ) = 2 → v i = 0) ∧
        ((i : ℕ) = 3 → v i = 0)) → v = 0)
    (i1 i2 i3 : Fin s) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2) (h3 : (i3 : ℕ) = 3)
    (ea eb g : Fin s → ℝ) (hea : ea ∈ S) (heb : eb ∈ S) (hg : g ∈ S)
    (a1 : ea i1 = 1) (b1 : eb i1 = 0) (g1 : g i1 = 0)
    (a2 : ea i2 = 0) (b2 : eb i2 = 1) (g2 : g i2 = 0)
    (a3 : ea i3 = 0) (b3 : eb i3 = 0) (g3 : g i3 = 1)
    (V : Fin s → ℝ) (hV : V ∈ S) (i : Fin s) :
    V i = ea i * V i1 + eb i * V i2 + g i * V i3 := by
  obtain ⟨W, hW, hW'⟩ := comb3 S V ea eb g hV hea heb hg (V i1) (V i2) (V i3)
  have hv : ∀ k : Fin s, ((k : ℕ) = 1 → W k = 0) ∧ ((k : ℕ) = 2 → W k = 0) ∧
      ((k : ℕ) = 3 → W k = 0) := by
    intro k
    refine ⟨?_, ?_, ?_⟩
    · intro hk
      have hk1 : k = i1 := Fin.ext (by omega)
      rw [hk1]
      linear_combination hW' i1 - V i1 * a1 - V i2 * b1 - V i3 * g1
    · intro hk
      have hk2 : k = i2 := Fin.ext (by omega)
      rw [hk2]
      linear_combination hW' i2 - V i1 * a2 - V i2 * b2 - V i3 * g2
    · intro hk
      have hk3 : k = i3 := Fin.ext (by omega)
      rw [hk3]
      linear_combination hW' i3 - V i1 * a3 - V i2 * b3 - V i3 * g3
  have hW0 : W = 0 := det W hW hv
  have hWi : W i = 0 := by
    first
      | exact congrFun hW0 i
      | simp [hW0]
  linear_combination hWi - hW' i

theorem inv_mul_self_one (x : ℝ) (hx : x ≠ 0) : x⁻¹ * x = 1 := by
  first
    | exact inv_mul_cancel₀ hx
    | field_simp

theorem cancel_sq (x v : ℝ) (hv : v ≠ 0) (h : x * (v * v) = 0) : x = 0 := by
  rcases mul_eq_zero.mp h with h1 | h1
  · exact h1
  · exact absurd (mul_self_eq_zero.mp h1) hv

theorem alg2 (α β x y t1 t2 : ℝ) (hα : α ≠ 0) (hβ : β ≠ α) (ht : t2 ≠ 0)
    (e1 : x * α + y * β = 0) (e2 : x * α ^ 2 + y * β ^ 2 = 0) (e3 : x * t1 + y * t2 = 0) :
    x = 0 ∧ y = 0 := by
  have h1 : (y * β) * (β - α) = 0 := by linear_combination e2 - α * e1
  have h2 : y * β = 0 := by
    rcases mul_eq_zero.mp h1 with h | h
    · exact h
    · exact absurd (sub_eq_zero.mp h) hβ
  have h3 : x * α = 0 := by linear_combination e1 - h2
  have hx : x = 0 := by
    rcases mul_eq_zero.mp h3 with h | h
    · exact h
    · exact absurd h hα
  have h4 : y * t2 = 0 := by linear_combination e3 - t1 * hx
  have hy : y = 0 := by
    rcases mul_eq_zero.mp h4 with h | h
    · exact h
    · exact absurd h ht
  exact ⟨hx, hy⟩

theorem stage4_moment (n k : ℕ) (κ c1 c2 c3 p r σ εa εb F1 F2 F3 : ℝ)
    (V1 : F1 = -(κ * c1 ^ k))
    (V2 : F2 = p * c1 ^ n - κ * c2 ^ k)
    (V3 : F3 = r * c1 ^ n + σ * c2 ^ n - κ * c3 ^ k)
    (R : F3 = εa * F1 + εb * F2) :
    (r - εb * p) * c1 ^ n + σ * c2 ^ n = κ * (c3 ^ k - εa * c1 ^ k - εb * c2 ^ k) := by
  linear_combination R - V3 + εa * V1 + εb * V2

theorem stage4_A (p r σ t1 t2 εa εb W1 W2 W3 : ℝ)
    (U1 : W1 = 0) (U2 : W2 = p * t1) (U3 : W3 = r * t1 + σ * t2)
    (R : W3 = εa * W1 + εb * W2) :
    (r - εb * p) * t1 + σ * t2 = 0 := by
  linear_combination R - U3 + εb * U2 + εa * U1

theorem stage4_alg (c1 c2 c3 p r σ t1 t2 εa εb : ℝ) (h1 : c1 ≠ 0) (h12 : c2 ≠ c1)
    (ht2 : t2 ≠ 0)
    (G1 : (r - εb * p) * c1 ^ 1 + σ * c2 ^ 1 =
      (1 / 2) * (c3 ^ 2 - εa * c1 ^ 2 - εb * c2 ^ 2))
    (G2 : (r - εb * p) * c1 ^ 2 + σ * c2 ^ 2 =
      (1 / 3) * (c3 ^ 3 - εa * c1 ^ 3 - εb * c2 ^ 3))
    (G3 : (r - εb * p) * t1 + σ * t2 = 0)
    (hcase : (εa = 1 ∧ εb = 0 ∧ c3 = c1) ∨ (εa = 0 ∧ εb = 1 ∧ c3 = c2) ∨
      (εa = 0 ∧ εb = 0 ∧ c3 = 0)) :
    r = εb * p ∧ σ = 0 := by
  have e1' : (r - εb * p) * c1 ^ 1 + σ * c2 ^ 1 = 0 := by
    rcases hcase with ⟨ha, hb, hc⟩ | ⟨ha, hb, hc⟩ | ⟨ha, hb, hc⟩
    · rw [G1, ha, hb, hc]; ring
    · rw [G1, ha, hb, hc]; ring
    · rw [G1, ha, hb, hc]; ring
  have e1 : (r - εb * p) * c1 + σ * c2 = 0 := by linear_combination e1'
  have e2 : (r - εb * p) * c1 ^ 2 + σ * c2 ^ 2 = 0 := by
    rcases hcase with ⟨ha, hb, hc⟩ | ⟨ha, hb, hc⟩ | ⟨ha, hb, hc⟩
    · rw [G2, ha, hb, hc]; ring
    · rw [G2, ha, hb, hc]; ring
    · rw [G2, ha, hb, hc]; ring
  obtain ⟨hx, hy⟩ := alg2 c1 c2 (r - εb * p) σ t1 t2 h1 h12 ht2 e1 e2 G3
  exact ⟨by linear_combination hx, hy⟩

theorem Q_alg (p r σ a41 a42 X εa εb G x1 x2 x3 W1 W2 W3 W4 : ℝ)
    (U1 : W1 = 0) (U2 : W2 = p * x1) (U3 : W3 = r * x1 + σ * x2)
    (U4 : W4 = a41 * x1 + a42 * x2 + X * x3)
    (R : W4 = εa * W1 + εb * W2 + G * W3) :
    a41 * x1 + a42 * x2 + X * x3 = εb * (p * x1) + G * (r * x1 + σ * x2) := by
  linear_combination R - U4 + εb * U2 + G * U3 + εa * U1

theorem moment_alg (n k : ℕ) (κ c1 c2 c3 c4 p r σ a41 a42 X εa εb G F1 F2 F3 F4 : ℝ)
    (V1 : F1 = -(κ * c1 ^ k))
    (V2 : F2 = p * c1 ^ n - κ * c2 ^ k)
    (V3 : F3 = r * c1 ^ n + σ * c2 ^ n - κ * c3 ^ k)
    (V4 : F4 = a41 * c1 ^ n + a42 * c2 ^ n + X * c3 ^ n - κ * c4 ^ k)
    (R : F4 = εa * F1 + εb * F2 + G * F3)
    (Q1 : a41 = εb * p + G * r) (Q2 : a42 = G * σ) :
    X * c3 ^ n = κ * (c4 ^ k - εa * c1 ^ k - εb * c2 ^ k - G * c3 ^ k) := by
  linear_combination R - V4 + εa * V1 + εb * V2 + G * V3 - c1 ^ n * Q1 - c2 ^ n * Q2

theorem stage5_on (c1 c2 c3 c4 X εa εb G : ℝ) (hv : c3 ≠ 0)
    (M1 : X * c3 ^ 1 = (1 / 2) * (c4 ^ 2 - εa * c1 ^ 2 - εb * c2 ^ 2 - G * c3 ^ 2))
    (M2 : X * c3 ^ 2 = (1 / 3) * (c4 ^ 3 - εa * c1 ^ 3 - εb * c2 ^ 3 - G * c3 ^ 3))
    (hcase : (εa = 1 ∧ εb = 0 ∧ c4 = c1) ∨ (εa = 0 ∧ εb = 1 ∧ c4 = c2)) :
    X = 0 ∧ G = 0 := by
  have e1 : 2 * (X * c3 ^ 1) = -(G * c3 ^ 2) := by
    rcases hcase with ⟨ha, hb, hc⟩ | ⟨ha, hb, hc⟩
    · rw [M1, ha, hb, hc]; ring
    · rw [M1, ha, hb, hc]; ring
  have e2 : 3 * (X * c3 ^ 2) = -(G * c3 ^ 3) := by
    rcases hcase with ⟨ha, hb, hc⟩ | ⟨ha, hb, hc⟩
    · rw [M2, ha, hb, hc]; ring
    · rw [M2, ha, hb, hc]; ring
  have hX : X = 0 := by
    apply cancel_sq X c3 hv
    linear_combination e2 - c3 * e1
  have hG : G = 0 := by
    apply cancel_sq G c3 hv
    linear_combination e1 - 2 * c3 * hX
  exact ⟨hX, hG⟩

theorem stage5_off (c1 c2 c3 c4 X εa εb G : ℝ) (hv : c3 ≠ 0)
    (M1 : X * c3 ^ 1 = (1 / 2) * (c4 ^ 2 - εa * c1 ^ 2 - εb * c2 ^ 2 - G * c3 ^ 2))
    (M2 : X * c3 ^ 2 = (1 / 3) * (c4 ^ 3 - εa * c1 ^ 3 - εb * c2 ^ 3 - G * c3 ^ 3))
    (M3 : X * c3 ^ 3 = (1 / 4) * (c4 ^ 4 - εa * c1 ^ 4 - εb * c2 ^ 4 - G * c3 ^ 4))
    (ha : εa = 0) (hb : εb = 0) :
    X = 0 ∧ ((c4 = 0 ∧ G = 0) ∨ (c4 = c3 ∧ G = 1)) := by
  have e1 : 2 * (X * c3 ^ 1) = c4 ^ 2 - G * c3 ^ 2 := by
    rw [M1, ha, hb]; ring
  have e2 : 3 * (X * c3 ^ 2) = c4 ^ 3 - G * c3 ^ 3 := by
    rw [M2, ha, hb]; ring
  have e3 : 4 * (X * c3 ^ 3) = c4 ^ 4 - G * c3 ^ 4 := by
    rw [M3, ha, hb]; ring
  have h1 : X * c3 ^ 2 = c4 ^ 2 * (c4 - c3) := by linear_combination e2 - c3 * e1
  have h2 : X * c3 ^ 3 = c4 ^ 3 * (c4 - c3) := by linear_combination e3 - c3 * e2
  have h3 : (c4 * (c4 - c3)) * (c4 * (c4 - c3)) = 0 := by
    linear_combination c3 * h1 - h2
  have h4 : c4 * (c4 - c3) = 0 := mul_self_eq_zero.mp h3
  have hX : X = 0 := by
    apply cancel_sq X c3 hv
    linear_combination h1 + c4 * h4
  have h5 : G * (c3 * c3) = c4 ^ 2 := by linear_combination e1 - 2 * c3 * hX
  refine ⟨hX, ?_⟩
  rcases mul_eq_zero.mp h4 with h | h
  · left
    refine ⟨h, ?_⟩
    apply cancel_sq G c3 hv
    linear_combination h5 + c4 * h
  · right
    have hw : c4 = c3 := sub_eq_zero.mp h
    refine ⟨hw, ?_⟩
    have hG1 : (G - 1) * (c3 * c3) = 0 := by linear_combination h5 + (c4 + c3) * h
    linear_combination cancel_sq (G - 1) c3 hv hG1

theorem indicators {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i1 : Fin s)
    (hτ1 : Blueprint12.tau A i1 ≠ 0) (hm : Blueprint12.m A = 2)
    (hC : Blueprint12.ConstAll A)
    (htau : Blueprint12.tau A ∈ Blueprint12.D A 2)
    (hDE : ∀ (j k : ℕ) (v w : Fin s → ℝ), v ∈ Blueprint12.D A j → w ∈ Blueprint12.E A k →
      v * w ∈ Blueprint12.D A (j + k))
    (hcE : ∀ j k : ℕ, k ≤ j → Spec12.nodes A ^ k ∈ Blueprint12.E A j) :
    ∃ (β κ : ℝ) (ea eb : Fin s → ℝ),
      β ≠ Spec12.nodes A i1 ∧ κ ≠ 0 ∧
      ea ∈ Blueprint12.D A 3 ∧ eb ∈ Blueprint12.D A 3 ∧ (∃ j : Fin s, eb j = 1) ∧
      ∀ i : Fin s,
        (ea i = 1 ∧ eb i = 0 ∧ Spec12.nodes A i = Spec12.nodes A i1 ∧
          Blueprint12.tau A i = Blueprint12.tau A i1) ∨
        (ea i = 0 ∧ eb i = 1 ∧ Spec12.nodes A i = β ∧ Blueprint12.tau A i = κ) ∨
        (ea i = 0 ∧ eb i = 0 ∧ Blueprint12.tau A i = 0) := by
  obtain ⟨β, hβ, ⟨jb, hjb, hjbβ⟩, hall⟩ := two_values A i1 hτ1 hm
  obtain ⟨ua, hua, hua'⟩ := hmul_of A htau hDE hcE β
  obtain ⟨ub, hub, hub'⟩ := hmul_of A htau hDE hcE (Spec12.nodes A i1)
  have hna : (Spec12.nodes A i1 - β) * Blueprint12.tau A i1 ≠ 0 :=
    mul_ne_zero (sub_ne_zero.mpr (Ne.symm hβ)) hτ1
  have hnb : (β - Spec12.nodes A i1) * Blueprint12.tau A jb ≠ 0 :=
    mul_ne_zero (sub_ne_zero.mpr hβ) hjb
  obtain ⟨ea, hea, hea'⟩ := smul_vec (Blueprint12.D A 3) ua hua
    (((Spec12.nodes A i1 - β) * Blueprint12.tau A i1)⁻¹)
  obtain ⟨eb, heb, heb'⟩ := smul_vec (Blueprint12.D A 3) ub hub
    (((β - Spec12.nodes A i1) * Blueprint12.tau A jb)⁻¹)
  have hebj : eb jb = 1 := by
    rw [heb' jb, hub' jb, hjbβ]
    exact inv_mul_self_one _ hnb
  refine ⟨β, Blueprint12.tau A jb, ea, eb, hβ, hjb, hea, heb, ⟨jb, hebj⟩, ?_⟩
  intro i
  by_cases hi : Blueprint12.tau A i = 0
  · right; right
    refine ⟨?_, ?_, hi⟩
    · rw [hea' i, hua' i, hi]; ring
    · rw [heb' i, hub' i, hi]; ring
  · rcases hall i hi with hc | hc
    · left
      have hτ : Blueprint12.tau A i = Blueprint12.tau A i1 :=
        hC i1 ((mem_T_iff A i1).mpr hτ1) i ((mem_T_iff A i).mpr hi) hc
      refine ⟨?_, ?_, hc, hτ⟩
      · rw [hea' i, hua' i, hc, hτ]
        exact inv_mul_self_one _ hna
      · rw [heb' i, hub' i, hc]; ring
    · right; left
      have hτ : Blueprint12.tau A i = Blueprint12.tau A jb :=
        hC jb ((mem_T_iff A jb).mpr hjb) i ((mem_T_iff A i).mpr hi) (hc.trans hjbβ.symm)
      refine ⟨?_, ?_, hc, hτ⟩
      · rw [hea' i, hua' i, hc]; ring
      · rw [heb' i, hub' i, hc, hτ]
        exact inv_mul_self_one _ hnb

set_option maxHeartbeats 1000000 in
theorem lemmaC {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i0 i1 i2 i3 i4 : Fin s) (h0 : (i0 : ℕ) = 0) (h1 : (i1 : ℕ) = 1) (h2 : (i2 : ℕ) = 2)
    (h3 : (i3 : ℕ) = 3) (h4 : (i4 : ℕ) = 4)
    (hc1ne : Spec12.nodes A i1 ≠ 0)
    (hrows : ∀ i j : Fin s, (i : ℕ) < 5 → (j : ℕ) < 5 → i ≠ j → A i ≠ A j)
    (hm : Blueprint12.m A = 2) (hC : Blueprint12.ConstAll A)
    (hz : ∀ (j : ℕ) (v : Fin s → ℝ), v ∈ Blueprint12.D A j → v i0 = 0)
    (hDE : ∀ (j k : ℕ) (v w : Fin s → ℝ), v ∈ Blueprint12.D A j → w ∈ Blueprint12.E A k →
      v * w ∈ Blueprint12.D A (j + k))
    (hAD : ∀ (j : ℕ) (v : Fin s → ℝ), v ∈ Blueprint12.D A j →
      Matrix.mulVec A v ∈ Blueprint12.D A (j + 1))
    (hDmono : ∀ j k : ℕ, j ≤ k → Blueprint12.D A j ≤ Blueprint12.D A k)
    (hcE : ∀ j k : ℕ, k ≤ j → Spec12.nodes A ^ k ∈ Blueprint12.E A j)
    (hdk : ∀ k : ℕ, 2 ≤ k → Blueprint12.d A k ∈ Blueprint12.D A k)
    (htau : Blueprint12.tau A ∈ Blueprint12.D A 2)
    (det3 : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 3 →
      (∀ i : Fin s, ((i : ℕ) = 1 → v i = 0) ∧ ((i : ℕ) = 2 → v i = 0)) → v = 0)
    (det4 : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 4 →
      (∀ i : Fin s, ((i : ℕ) = 1 → v i = 0) ∧ ((i : ℕ) = 2 → v i = 0) ∧
        ((i : ℕ) = 3 → v i = 0)) → v = 0)
    (g : Fin s → ℝ) (hg : g ∈ Blueprint12.D A 4) (hg1 : g i1 = 0) (hg2 : g i2 = 0)
    (hg3 : g i3 = 1) : False := by
  obtain ⟨N0, N1, N2, N3, N4⟩ := node_vals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4
  have z00 := expl_zero hE i0 i0 (by omega)
  have z01 := expl_zero hE i0 i1 (by omega)
  have z02 := expl_zero hE i0 i2 (by omega)
  have z03 := expl_zero hE i0 i3 (by omega)
  have z11 := expl_zero hE i1 i1 (by omega)
  have z12 := expl_zero hE i1 i2 (by omega)
  have z13 := expl_zero hE i1 i3 (by omega)
  have z22 := expl_zero hE i2 i2 (by omega)
  have z23 := expl_zero hE i2 i3 (by omega)
  have z33 := expl_zero hE i3 i3 (by omega)
  obtain ⟨T1, T2, T3, T4⟩ := dvals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 N0 1 2 (by norm_num)
    (1 / 2) (Blueprint12.tau A) (tau_apply1 A)
  obtain ⟨D31, D32, D33, D34⟩ := dvals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 N0 2 3 (by norm_num)
    (1 / 3) (Blueprint12.d A 3) (d3_apply A)
  obtain ⟨D41, D42, D43, D44⟩ := dvals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 N0 3 4 (by norm_num)
    (1 / 4) (Blueprint12.d A 4) (d4_apply A)
  have hτ1 : Blueprint12.tau A i1 ≠ 0 := by
    intro h
    have hsq : Spec12.nodes A i1 * Spec12.nodes A i1 = 0 := by
      linear_combination 2 * T1 - 2 * h
    exact hc1ne (mul_self_eq_zero.mp hsq)
  obtain ⟨β, κ, ea, eb, hβ, hκ, hea, heb, hex, tri⟩ :=
    indicators A i1 hτ1 hm hC htau hDE hcE
  have he1 : ea i1 = 1 ∧ eb i1 = 0 := by
    rcases tri i1 with ⟨ha, hb, _, _⟩ | ⟨_, _, hc, _⟩ | ⟨_, _, ht⟩
    · exact ⟨ha, hb⟩
    · exact absurd hc.symm hβ
    · exact absurd ht hτ1
  obtain ⟨hea1, heb1⟩ := he1
  have heb2ne : eb i2 ≠ 0 := by
    intro hz2
    have hv : ∀ k : Fin s, ((k : ℕ) = 1 → eb k = 0) ∧ ((k : ℕ) = 2 → eb k = 0) := by
      intro k
      constructor
      · intro hk
        have hk1 : k = i1 := Fin.ext (by omega)
        rw [hk1]; exact heb1
      · intro hk
        have hk2 : k = i2 := Fin.ext (by omega)
        rw [hk2]; exact hz2
    have hzero : eb = 0 := det3 eb heb hv
    obtain ⟨j, hj⟩ := hex
    rw [hzero] at hj
    simp at hj
  have he2 : ea i2 = 0 ∧ eb i2 = 1 ∧ Spec12.nodes A i2 = β ∧ Blueprint12.tau A i2 = κ := by
    rcases tri i2 with ⟨_, hb, _, _⟩ | ⟨ha, hb, hc, ht⟩ | ⟨_, hb, _⟩
    · exact absurd hb heb2ne
    · exact ⟨ha, hb, hc, ht⟩
    · exact absurd hb heb2ne
  obtain ⟨hea2, heb2, hβ2, hτ2⟩ := he2
  have hc21 : Spec12.nodes A i2 ≠ Spec12.nodes A i1 := by
    rw [hβ2]; exact hβ
  have hτ2ne : Blueprint12.tau A i2 ≠ 0 := by
    rw [hτ2]; exact hκ
  have R3 : ∀ V : Fin s → ℝ, V ∈ Blueprint12.D A 3 → ∀ i : Fin s,
      V i = ea i * V i1 + eb i * V i2 :=
    form2 (Blueprint12.D A 3) det3 i1 i2 h1 h2 ea eb hea heb hea1 heb1 hea2 heb2
  have hτ0 : Blueprint12.tau A i0 = 0 := hz 2 (Blueprint12.tau A) htau
  obtain ⟨AT1, AT2, AT3, AT4⟩ :=
    vals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 (Blueprint12.tau A) hτ0
  have htau3 : Blueprint12.tau A ∈ Blueprint12.D A 3 := hDmono 2 3 (by norm_num) htau
  have hd3 : Blueprint12.d A 3 ∈ Blueprint12.D A 3 := hdk 3 (by norm_num)
  have hAtau : Matrix.mulVec A (Blueprint12.tau A) ∈ Blueprint12.D A 3 := hAD 2 _ htau
  have G1 := stage4_moment 1 2 (1 / 2) (Spec12.nodes A i1) (Spec12.nodes A i2)
    (Spec12.nodes A i3) (A i2 i1) (A i3 i1) (A i3 i2) (ea i3) (eb i3)
    (Blueprint12.tau A i1) (Blueprint12.tau A i2) (Blueprint12.tau A i3)
    T1 T2 T3 (R3 _ htau3 i3)
  have G2 := stage4_moment 2 3 (1 / 3) (Spec12.nodes A i1) (Spec12.nodes A i2)
    (Spec12.nodes A i3) (A i2 i1) (A i3 i1) (A i3 i2) (ea i3) (eb i3)
    (Blueprint12.d A 3 i1) (Blueprint12.d A 3 i2) (Blueprint12.d A 3 i3)
    D31 D32 D33 (R3 _ hd3 i3)
  have G3 := stage4_A (A i2 i1) (A i3 i1) (A i3 i2) (Blueprint12.tau A i1)
    (Blueprint12.tau A i2) (ea i3) (eb i3)
    (Matrix.mulVec A (Blueprint12.tau A) i1) (Matrix.mulVec A (Blueprint12.tau A) i2)
    (Matrix.mulVec A (Blueprint12.tau A) i3) AT1 AT2 AT3 (R3 _ hAtau i3)
  have hstage4 : ea i3 = 0 ∧ eb i3 = 0 ∧ Spec12.nodes A i3 ≠ 0 := by
    have key := stage4_alg (Spec12.nodes A i1) (Spec12.nodes A i2) (Spec12.nodes A i3)
      (A i2 i1) (A i3 i1) (A i3 i2) (Blueprint12.tau A i1) (Blueprint12.tau A i2)
      (ea i3) (eb i3) hc1ne hc21 hτ2ne G1 G2 G3
    rcases tri i3 with ⟨ha, hb, hc, _⟩ | ⟨ha, hb, hc, _⟩ | ⟨ha, hb, _⟩
    · exfalso
      obtain ⟨hr, hσ⟩ := key (Or.inl ⟨ha, hb, hc⟩)
      have hr0 : A i3 i1 = 0 := by linear_combination hr + (A i2 i1) * hb
      have hrow : A i3 = A i1 := by
        apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i3 i1 (by omega) (by omega)
        · linear_combination -N3 + hc + N1 - hr0 - hσ
        · linear_combination hr0 - z11
        · linear_combination hσ - z12
        · linear_combination z33 - z13
      exact hrows i3 i1 (by omega) (by omega) (fin_ne (by omega)) hrow
    · exfalso
      have hc32 : Spec12.nodes A i3 = Spec12.nodes A i2 := hc.trans hβ2.symm
      obtain ⟨hr, hσ⟩ := key (Or.inr (Or.inl ⟨ha, hb, hc32⟩))
      have hrp : A i3 i1 = A i2 i1 := by linear_combination hr + (A i2 i1) * hb
      have hrow : A i3 = A i2 := by
        apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i3 i2 (by omega) (by omega)
        · linear_combination -N3 + hc32 + N2 - hrp - hσ
        · exact hrp
        · linear_combination hσ - z22
        · linear_combination z33 - z23
      exact hrows i3 i2 (by omega) (by omega) (fin_ne (by omega)) hrow
    · refine ⟨ha, hb, ?_⟩
      intro hv
      obtain ⟨hr, hσ⟩ := key (Or.inr (Or.inr ⟨ha, hb, hv⟩))
      have hr0 : A i3 i1 = 0 := by linear_combination hr + (A i2 i1) * hb
      have hrow : A i3 = A i0 := by
        apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i3 i0 (by omega) (by omega)
        · linear_combination -N3 + hv - hr0 - hσ - z00
        · linear_combination hr0 - z01
        · linear_combination hσ - z02
        · linear_combination z33 - z03
      exact hrows i3 i0 (by omega) (by omega) (fin_ne (by omega)) hrow
  obtain ⟨hea3, heb3, hvne⟩ := hstage4
  have hea4 : ea ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) hea
  have heb4 : eb ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) heb
  have R4 : ∀ V : Fin s → ℝ, V ∈ Blueprint12.D A 4 → ∀ i : Fin s,
      V i = ea i * V i1 + eb i * V i2 + g i * V i3 :=
    form3 (Blueprint12.D A 4) det4 i1 i2 i3 h1 h2 h3 ea eb g hea4 heb4 hg
      hea1 heb1 hg1 hea2 heb2 hg2 hea3 heb3 hg3
  have hea0 : ea i0 = 0 := hz 3 ea hea
  have heb0 : eb i0 = 0 := hz 3 eb heb
  obtain ⟨AE1, AE2, AE3, AE4⟩ := vals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 ea hea0
  obtain ⟨AB1, AB2, AB3, AB4⟩ := vals hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 eb heb0
  have hAea : Matrix.mulVec A ea ∈ Blueprint12.D A 4 := hAD 3 ea hea
  have hAeb : Matrix.mulVec A eb ∈ Blueprint12.D A 4 := hAD 3 eb heb
  have Q1 : A i4 i1 = eb i4 * A i2 i1 + g i4 * A i3 i1 := by
    have h := Q_alg (A i2 i1) (A i3 i1) (A i3 i2) (A i4 i1) (A i4 i2) (A i4 i3)
      (ea i4) (eb i4) (g i4) (ea i1) (ea i2) (ea i3)
      (Matrix.mulVec A ea i1) (Matrix.mulVec A ea i2) (Matrix.mulVec A ea i3)
      (Matrix.mulVec A ea i4) AE1 AE2 AE3 AE4 (R4 _ hAea i4)
    rw [hea1, hea2, hea3] at h
    linear_combination h
  have Q2 : A i4 i2 = g i4 * A i3 i2 := by
    have h := Q_alg (A i2 i1) (A i3 i1) (A i3 i2) (A i4 i1) (A i4 i2) (A i4 i3)
      (ea i4) (eb i4) (g i4) (eb i1) (eb i2) (eb i3)
      (Matrix.mulVec A eb i1) (Matrix.mulVec A eb i2) (Matrix.mulVec A eb i3)
      (Matrix.mulVec A eb i4) AB1 AB2 AB3 AB4 (R4 _ hAeb i4)
    rw [heb1, heb2, heb3] at h
    linear_combination h
  have htau4 : Blueprint12.tau A ∈ Blueprint12.D A 4 := hDmono 2 4 (by norm_num) htau
  have hd34 : Blueprint12.d A 3 ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) hd3
  have hd4 : Blueprint12.d A 4 ∈ Blueprint12.D A 4 := hdk 4 (by norm_num)
  have M1 := moment_alg 1 2 (1 / 2) (Spec12.nodes A i1) (Spec12.nodes A i2)
    (Spec12.nodes A i3) (Spec12.nodes A i4) (A i2 i1) (A i3 i1) (A i3 i2)
    (A i4 i1) (A i4 i2) (A i4 i3) (ea i4) (eb i4) (g i4)
    (Blueprint12.tau A i1) (Blueprint12.tau A i2) (Blueprint12.tau A i3)
    (Blueprint12.tau A i4) T1 T2 T3 T4 (R4 _ htau4 i4) Q1 Q2
  have M2 := moment_alg 2 3 (1 / 3) (Spec12.nodes A i1) (Spec12.nodes A i2)
    (Spec12.nodes A i3) (Spec12.nodes A i4) (A i2 i1) (A i3 i1) (A i3 i2)
    (A i4 i1) (A i4 i2) (A i4 i3) (ea i4) (eb i4) (g i4)
    (Blueprint12.d A 3 i1) (Blueprint12.d A 3 i2) (Blueprint12.d A 3 i3)
    (Blueprint12.d A 3 i4) D31 D32 D33 D34 (R4 _ hd34 i4) Q1 Q2
  have M3 := moment_alg 3 4 (1 / 4) (Spec12.nodes A i1) (Spec12.nodes A i2)
    (Spec12.nodes A i3) (Spec12.nodes A i4) (A i2 i1) (A i3 i1) (A i3 i2)
    (A i4 i1) (A i4 i2) (A i4 i3) (ea i4) (eb i4) (g i4)
    (Blueprint12.d A 4 i1) (Blueprint12.d A 4 i2) (Blueprint12.d A 4 i3)
    (Blueprint12.d A 4 i4) D41 D42 D43 D44 (R4 _ hd4 i4) Q1 Q2
  rcases tri i4 with ⟨ha, hb, hc, _⟩ | ⟨ha, hb, hc, _⟩ | ⟨ha, hb, _⟩
  · obtain ⟨hX, hG⟩ := stage5_on (Spec12.nodes A i1) (Spec12.nodes A i2)
      (Spec12.nodes A i3) (Spec12.nodes A i4) (A i4 i3) (ea i4) (eb i4) (g i4)
      hvne M1 M2 (Or.inl ⟨ha, hb, hc⟩)
    have h41 : A i4 i1 = 0 := by
      linear_combination Q1 + (A i2 i1) * hb + (A i3 i1) * hG
    have h42 : A i4 i2 = 0 := by linear_combination Q2 + (A i3 i2) * hG
    have hrow : A i4 = A i1 := by
      apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i4 i1 (by omega) (by omega)
      · linear_combination -N4 + hc + N1 - h41 - h42 - hX
      · linear_combination h41 - z11
      · linear_combination h42 - z12
      · linear_combination hX - z13
    exact hrows i4 i1 (by omega) (by omega) (fin_ne (by omega)) hrow
  · have hc42 : Spec12.nodes A i4 = Spec12.nodes A i2 := hc.trans hβ2.symm
    obtain ⟨hX, hG⟩ := stage5_on (Spec12.nodes A i1) (Spec12.nodes A i2)
      (Spec12.nodes A i3) (Spec12.nodes A i4) (A i4 i3) (ea i4) (eb i4) (g i4)
      hvne M1 M2 (Or.inr ⟨ha, hb, hc42⟩)
    have h41 : A i4 i1 = A i2 i1 := by
      linear_combination Q1 + (A i2 i1) * hb + (A i3 i1) * hG
    have h42 : A i4 i2 = 0 := by linear_combination Q2 + (A i3 i2) * hG
    have hrow : A i4 = A i2 := by
      apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i4 i2 (by omega) (by omega)
      · linear_combination -N4 + hc42 + N2 - h41 - h42 - hX
      · exact h41
      · linear_combination h42 - z22
      · linear_combination hX - z23
    exact hrows i4 i2 (by omega) (by omega) (fin_ne (by omega)) hrow
  · obtain ⟨hX, hcases⟩ := stage5_off (Spec12.nodes A i1) (Spec12.nodes A i2)
      (Spec12.nodes A i3) (Spec12.nodes A i4) (A i4 i3) (ea i4) (eb i4) (g i4)
      hvne M1 M2 M3 ha hb
    rcases hcases with ⟨hw, hG⟩ | ⟨hw, hG⟩
    · have h41 : A i4 i1 = 0 := by
        linear_combination Q1 + (A i2 i1) * hb + (A i3 i1) * hG
      have h42 : A i4 i2 = 0 := by linear_combination Q2 + (A i3 i2) * hG
      have hrow : A i4 = A i0 := by
        apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i4 i0 (by omega) (by omega)
        · linear_combination -N4 + hw - h41 - h42 - hX - z00
        · linear_combination h41 - z01
        · linear_combination h42 - z02
        · linear_combination hX - z03
      exact hrows i4 i0 (by omega) (by omega) (fin_ne (by omega)) hrow
    · have h41 : A i4 i1 = A i3 i1 := by
        linear_combination Q1 + (A i2 i1) * hb + (A i3 i1) * hG
      have h42 : A i4 i2 = A i3 i2 := by linear_combination Q2 + (A i3 i2) * hG
      have hrow : A i4 = A i3 := by
        apply row_ext hE i0 i1 i2 i3 h0 h1 h2 h3 i4 i3 (by omega) (by omega)
        · linear_combination -N4 + hw + N3 - h41 - h42 - hX
        · exact h41
        · exact h42
        · linear_combination hX - z33
      exact hrows i4 i3 (by omega) (by omega) (fin_ne (by omega)) hrow

theorem main : Blueprint12.C2_3 → Blueprint12.C3_7 → Blueprint12.C3_8 → Blueprint12.C5_2 → Blueprint12.C5_5 := by
  intro h23 h37 h38 _
  intro s A hE hc2 hR hD3 hD4 hm hC
  obtain ⟨ha, ⟨_, _, hDE, hAD, _⟩, _, ⟨_, _, hD2, _⟩, ⟨_, hDmono, hcE, hdk, _⟩⟩ := h23 s A
  have hR' : 5 ≤ s ∧ ∀ i j : Fin s, (i : ℕ) < 5 → (j : ℕ) < 5 → i ≠ j → A i ≠ A j := hR
  obtain ⟨hs5, hrows⟩ := hR'
  have hR4 : Blueprint12.RowsDistinct A 4 := by
    unfold Blueprint12.RowsDistinct
    exact ⟨by omega, fun i j hi hj hij => hrows i j (by omega) (by omega) hij⟩
  have hR3 : Blueprint12.RowsDistinct A 3 := by
    unfold Blueprint12.RowsDistinct
    exact ⟨by omega, fun i j hi hj hij => hrows i j (by omega) (by omega) hij⟩
  obtain ⟨i0, h0⟩ : ∃ i : Fin s, (i : ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
  obtain ⟨i1, h1⟩ : ∃ i : Fin s, (i : ℕ) = 1 := ⟨⟨1, by omega⟩, rfl⟩
  obtain ⟨i2, h2⟩ : ∃ i : Fin s, (i : ℕ) = 2 := ⟨⟨2, by omega⟩, rfl⟩
  obtain ⟨i3, h3⟩ : ∃ i : Fin s, (i : ℕ) = 3 := ⟨⟨3, by omega⟩, rfl⟩
  obtain ⟨i4, h4⟩ : ∃ i : Fin s, (i : ℕ) = 4 := ⟨⟨4, by omega⟩, rfl⟩
  have hc2' : ∃ i : Fin s, (i : ℕ) = 1 ∧ Spec12.nodes A i ≠ 0 := hc2
  obtain ⟨k, hk, hkne⟩ := hc2'
  have hc1ne : Spec12.nodes A i1 ≠ 0 := by
    have hki : k = i1 := Fin.ext (by omega)
    rw [← hki]; exact hkne
  have htau : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    first
      | exact Submodule.mem_span_singleton_self _
      | exact Submodule.subset_span (Set.mem_singleton _)
  have hz : ∀ (j : ℕ) (v : Fin s → ℝ), v ∈ Blueprint12.D A j → v i0 = 0 :=
    (ha hE i0 h0).2.2
  obtain ⟨_, hsurj4⟩ := h37 s A hE hc2
  obtain ⟨hdet4, hdet3⟩ := h38 s A hE hc2
  obtain ⟨g, hg, hgv⟩ := hsurj4 hR4 0 0 1
  exact lemmaC A hE i0 i1 i2 i3 i4 h0 h1 h2 h3 h4 hc1ne hrows hm hC hz hDE hAD hDmono hcE hdk
    htau (hdet3 hR3 hD3) (hdet4 hR4 hD4) g hg
    ((hgv i1).1 h1) ((hgv i2).2.1 h2) ((hgv i3).2.2 h3)
-- END of the proposed text

end T12_5_5
