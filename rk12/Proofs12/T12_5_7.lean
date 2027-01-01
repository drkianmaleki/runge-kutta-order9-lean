/-
Task T12-5.7 (track 12): case (L2)
Claim: Blueprint12.C5_7   using T12-2.3, T12-3.1, T12-3.2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_5_7

-- BEGIN of the proposed text
lemma exists_first {s : ℕ} (p : Fin s → Prop) (h : ∃ i, p i) :
    ∃ i, p i ∧ ∀ j, j < i → ¬ p j := by
  by_contra hcon
  have step : ∀ i : Fin s, p i → ∃ j : Fin s, j < i ∧ p j := by
    intro i hi
    by_contra h'
    apply hcon
    refine ⟨i, hi, ?_⟩
    intro j hj hpj
    exact h' ⟨j, hj, hpj⟩
  have key : ∀ n : ℕ, ∀ i : Fin s, (i : ℕ) < n → ¬ p i := by
    intro n
    induction n with
    | zero =>
      intro i hi
      exact absurd hi (Nat.not_lt_zero _)
    | succ n ih =>
      intro i hi hp
      obtain ⟨j, hj, hpj⟩ := step i hp
      have hj' : (j : ℕ) < (i : ℕ) := by
        first
          | exact hj
          | exact Fin.lt_def.mp hj
      exact ih j (by omega) hpj
  obtain ⟨i, hi⟩ := h
  exact key ((i : ℕ) + 1) i (by omega) hi

lemma fin4_cases (P : Fin 4 → Prop) (h0 : P 0) (h1 : P 1) (h2 : P 2) (h3 : P 3) :
    ∀ j : Fin 4, P j := by
  intro j
  fin_cases j
  · first | exact h0 | simpa using h0
  · first | exact h1 | simpa using h1
  · first | exact h2 | simpa using h2
  · first | exact h3 | simpa using h3

noncomputable section

def w4 {s : ℕ} (c τ : Fin s → ℝ) : Fin 4 → (Fin s → ℝ) :=
  ![τ, τ * c, τ * τ, τ * τ * c]

def offZ {s : ℕ} (τ : Fin s → ℝ) : Submodule ℝ (Fin s → ℝ) where
  carrier := {v : Fin s → ℝ | ∀ i, τ i = 0 → v i = 0}
  add_mem' := by
    intro a b ha hb i hi
    have h1 : a i = 0 := ha i hi
    have h2 : b i = 0 := hb i hi
    show a i + b i = 0
    rw [h1, h2, add_zero]
  zero_mem' := by
    intro i _
    first | rfl | simp
  smul_mem' := by
    intro r a ha i hi
    have h1 : a i = 0 := ha i hi
    first
      | (show r * a i = 0; rw [h1, mul_zero])
      | simp [h1]

end

lemma mem_offZ {s : ℕ} (τ v : Fin s → ℝ) :
    v ∈ offZ τ ↔ ∀ i, τ i = 0 → v i = 0 := Iff.rfl

lemma w4_0 {s : ℕ} (c τ : Fin s → ℝ) : w4 c τ 0 = τ := by
  first | rfl | simp [w4]

lemma w4_1 {s : ℕ} (c τ : Fin s → ℝ) : w4 c τ 1 = τ * c := by
  first | rfl | simp [w4]

lemma w4_2 {s : ℕ} (c τ : Fin s → ℝ) : w4 c τ 2 = τ * τ := by
  first | rfl | simp [w4]

lemma w4_3 {s : ℕ} (c τ : Fin s → ℝ) : w4 c τ 3 = τ * τ * c := by
  first | rfl | simp [w4]

lemma w4_indep {s : ℕ} (c τ : Fin s → ℝ) (α β : ℝ) (hαβ : α ≠ β) (i1 i2 i3 i4 : Fin s)
    (c1 : c i1 = α) (c2 : c i2 = α) (c3 : c i3 = β) (c4 : c i4 = β)
    (t1 : τ i1 ≠ 0) (t2 : τ i2 ≠ 0) (t3 : τ i3 ≠ 0) (t4 : τ i4 ≠ 0)
    (t12 : τ i1 ≠ τ i2) (t34 : τ i3 ≠ τ i4) :
    LinearIndependent ℝ (w4 c τ) := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hg' : g 0 • τ + g 1 • (τ * c) + g 2 • (τ * τ) + g 3 • (τ * τ * c) = 0 := by
    first
      | (rw [Fin.sum_univ_four, w4_0, w4_1, w4_2, w4_3] at hg; exact hg)
      | (simpa [Fin.sum_univ_four, w4_0, w4_1, w4_2, w4_3] using hg)
      | (simpa [Fin.sum_univ_four, w4] using hg)
  have ev : ∀ i : Fin s,
      g 0 * τ i + g 1 * (τ i * c i) + g 2 * (τ i * τ i) + g 3 * (τ i * τ i * c i) = 0 := by
    intro i
    have h := congrFun hg' i
    first
      | exact h
      | (simpa using h)
      | (simp at h; linarith)
  have e1 := ev i1
  have e2 := ev i2
  have e3 := ev i3
  have e4 := ev i4
  rw [c1] at e1
  rw [c2] at e2
  rw [c3] at e3
  rw [c4] at e4
  have key : ∀ (γ t : ℝ), t ≠ 0 →
      g 0 * t + g 1 * (t * γ) + g 2 * (t * t) + g 3 * (t * t * γ) = 0 →
      (g 0 + g 1 * γ) + (g 2 + g 3 * γ) * t = 0 := by
    intro γ t ht e
    have h : t * ((g 0 + g 1 * γ) + (g 2 + g 3 * γ) * t) = 0 := by linear_combination e
    rcases mul_eq_zero.mp h with h' | h'
    · exact absurd h' ht
    · exact h'
  have f1 := key α (τ i1) t1 e1
  have f2 := key α (τ i2) t2 e2
  have f3 := key β (τ i3) t3 e3
  have f4 := key β (τ i4) t4 e4
  have key2 : ∀ (u v t t' : ℝ), t ≠ t' → u + v * t = 0 → u + v * t' = 0 →
      u = 0 ∧ v = 0 := by
    intro u v t t' htt h h'
    have hv : v * (t - t') = 0 := by linear_combination h - h'
    have hv0 : v = 0 := by
      rcases mul_eq_zero.mp hv with h0 | h0
      · exact h0
      · exact absurd (sub_eq_zero.mp h0) htt
    refine ⟨?_, hv0⟩
    rw [hv0] at h
    linarith
  obtain ⟨A0, A1⟩ := key2 _ _ _ _ t12 f1 f2
  obtain ⟨B0, B1⟩ := key2 _ _ _ _ t34 f3 f4
  obtain ⟨G0, G1⟩ := key2 (g 0) (g 1) α β hαβ A0 B0
  obtain ⟨G2, G3⟩ := key2 (g 2) (g 3) α β hαβ A1 B1
  exact fin4_cases (fun j => g j = 0) G0 G1 G2 G3

lemma vanish_off {s : ℕ} (Dm : Submodule ℝ (Fin s → ℝ)) (hdim : Module.finrank ℝ Dm = 4)
    (c τ : Fin s → ℝ)
    (h1 : τ ∈ Dm) (h2 : τ * c ∈ Dm) (h3 : τ * τ ∈ Dm) (h4 : τ * τ * c ∈ Dm)
    (α β : ℝ) (hαβ : α ≠ β) (i1 i2 i3 i4 : Fin s)
    (c1 : c i1 = α) (c2 : c i2 = α) (c3 : c i3 = β) (c4 : c i4 = β)
    (t1 : τ i1 ≠ 0) (t2 : τ i2 ≠ 0) (t3 : τ i3 ≠ 0) (t4 : τ i4 ≠ 0)
    (t12 : τ i1 ≠ τ i2) (t34 : τ i3 ≠ τ i4) :
    ∀ v ∈ Dm, ∀ i, τ i = 0 → v i = 0 := by
  have hli : LinearIndependent ℝ (w4 c τ) :=
    w4_indep c τ α β hαβ i1 i2 i3 i4 c1 c2 c3 c4 t1 t2 t3 t4 t12 t34
  have hw : ∀ j : Fin 4, w4 c τ j ∈ Dm := by
    refine fin4_cases (fun j => w4 c τ j ∈ Dm) ?_ ?_ ?_ ?_
    · show w4 c τ 0 ∈ Dm
      rw [w4_0]
      exact h1
    · show w4 c τ 1 ∈ Dm
      rw [w4_1]
      exact h2
    · show w4 c τ 2 ∈ Dm
      rw [w4_2]
      exact h3
    · show w4 c τ 3 ∈ Dm
      rw [w4_3]
      exact h4
  have hwZ : ∀ j : Fin 4, w4 c τ j ∈ offZ τ := by
    refine fin4_cases (fun j => w4 c τ j ∈ offZ τ) ?_ ?_ ?_ ?_
    · show w4 c τ 0 ∈ offZ τ
      rw [w4_0, mem_offZ]
      intro i hi
      exact hi
    · show w4 c τ 1 ∈ offZ τ
      rw [w4_1, mem_offZ]
      intro i hi
      show τ i * c i = 0
      first
        | (rw [hi]; ring)
        | simp [hi]
    · show w4 c τ 2 ∈ offZ τ
      rw [w4_2, mem_offZ]
      intro i hi
      show τ i * τ i = 0
      first
        | (rw [hi]; ring)
        | simp [hi]
    · show w4 c τ 3 ∈ offZ τ
      rw [w4_3, mem_offZ]
      intro i hi
      show τ i * τ i * c i = 0
      first
        | (rw [hi]; ring)
        | simp [hi]
  have hle : Submodule.span ℝ (Set.range (w4 c τ)) ≤ Dm := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    exact hw j
  have hleZ : Submodule.span ℝ (Set.range (w4 c τ)) ≤ offZ τ := by
    rw [Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    exact hwZ j
  have hfr : Module.finrank ℝ (Submodule.span ℝ (Set.range (w4 c τ))) =
      Module.finrank ℝ Dm := by
    first
      | (rw [finrank_span_eq_card hli, hdim, Fintype.card_fin])
      | (simp [finrank_span_eq_card hli, hdim])
  have hspan : Submodule.span ℝ (Set.range (w4 c τ)) = Dm := by
    first
      | exact Submodule.eq_of_le_of_finrank_eq hle hfr
      | exact Submodule.eq_of_le_of_finrank_le hle (le_of_eq hfr.symm)
      | exact FiniteDimensional.eq_of_le_of_finrank_eq hle hfr
  intro v hv i hi
  rw [← hspan] at hv
  exact (mem_offZ τ v).mp (hleZ hv) i hi

lemma sum_lin4 {s : ℕ} (a c : Fin s → ℝ) (k1 k2 k3 k4 : ℝ) :
    (∑ j : Fin s, a j * (k1 * c j + k2 * c j ^ 2 + k3 * c j ^ 3 + k4 * c j ^ 4)) =
      k1 * (∑ j : Fin s, a j * c j) + k2 * (∑ j : Fin s, a j * c j ^ 2) +
        k3 * (∑ j : Fin s, a j * c j ^ 3) + k4 * (∑ j : Fin s, a j * c j ^ 4) := by
  have hterm : ∀ j : Fin s,
      a j * (k1 * c j + k2 * c j ^ 2 + k3 * c j ^ 3 + k4 * c j ^ 4) =
        k1 * (a j * c j) + k2 * (a j * c j ^ 2) + k3 * (a j * c j ^ 3) +
          k4 * (a j * c j ^ 4) := by
    intro j
    ring
  first
    | (rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]; exact Finset.sum_congr rfl (fun j _ => hterm j))
    | (simp only [Finset.mul_sum, ← Finset.sum_add_distrib]; exact Finset.sum_congr rfl (fun j _ => hterm j))
    | (simp only [hterm, Finset.sum_add_distrib, Finset.mul_sum])

lemma poly_moment {s : ℕ} (a c : Fin s → ℝ) (y k1 k2 k3 k4 : ℝ)
    (m1 : (∑ j : Fin s, a j * c j) = y ^ 2 / 2)
    (m2 : (∑ j : Fin s, a j * c j ^ 2) = y ^ 3 / 3)
    (m3 : (∑ j : Fin s, a j * c j ^ 3) = y ^ 4 / 4)
    (m4 : (∑ j : Fin s, a j * c j ^ 4) = y ^ 5 / 5)
    (hz : ∀ j : Fin s, a j * (k1 * c j + k2 * c j ^ 2 + k3 * c j ^ 3 + k4 * c j ^ 4) = 0) :
    k1 * (y ^ 2 / 2) + k2 * (y ^ 3 / 3) + k3 * (y ^ 4 / 4) + k4 * (y ^ 5 / 5) = 0 := by
  have h := sum_lin4 a c k1 k2 k3 k4
  have hs : (∑ j : Fin s, a j * (k1 * c j + k2 * c j ^ 2 + k3 * c j ^ 3 + k4 * c j ^ 4)) = 0 :=
    Finset.sum_eq_zero (fun j _ => hz j)
  linear_combination (-1 : ℝ) * h + hs - k1 * m1 - k2 * m2 - k3 * m3 - k4 * m4

lemma core {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (c τ : Fin s → ℝ) (S P : ℝ)
    (hexp : ∀ i j : Fin s, i ≤ j → A i j = 0)
    (hPi : ∀ i : Fin s, τ i ≠ 0 → c i ^ 2 - S * c i + P = 0)
    (hm1 : ∀ i : Fin s, τ i = 0 → (∑ j : Fin s, A i j * c j) = c i ^ 2 / 2)
    (hm2 : ∀ i : Fin s, τ i = 0 → (∑ j : Fin s, A i j * c j ^ 2) = c i ^ 3 / 3)
    (hm3 : ∀ i : Fin s, τ i = 0 → (∑ j : Fin s, A i j * c j ^ 3) = c i ^ 4 / 4)
    (hm4 : ∀ i : Fin s, τ i = 0 → (∑ j : Fin s, A i j * c j ^ 4) = c i ^ 5 / 5)
    (hno : ∀ i k : Fin s, τ i = 0 → τ k = 0 → c i ≠ 0 → c k ≠ 0 → 4 * c i ≠ 3 * c k) :
    ∃ x : ℝ, ∀ i : Fin s, τ i = 0 → c i = 0 ∨ c i = x := by
  by_cases h1 : ∃ i : Fin s, τ i = 0 ∧ c i ≠ 0
  · obtain ⟨i0, hp0, hmin0⟩ := exists_first (fun i : Fin s => τ i = 0 ∧ c i ≠ 0) h1
    have hp0' : τ i0 = 0 ∧ c i0 ≠ 0 := hp0
    obtain ⟨ht0, hc0⟩ := hp0'
    have hmin0' : ∀ j : Fin s, j < i0 → ¬ (τ j = 0 ∧ c j ≠ 0) := hmin0
    refine ⟨c i0, ?_⟩
    by_contra hcon
    have h2 : ∃ i : Fin s, τ i = 0 ∧ c i ≠ 0 ∧ c i ≠ c i0 := by
      by_contra h
      apply hcon
      intro i hi
      by_contra h'
      apply h
      refine ⟨i, hi, ?_, ?_⟩
      · intro h0
        exact h' (Or.inl h0)
      · intro h0
        exact h' (Or.inr h0)
    obtain ⟨i1, hp1, hmin1⟩ :=
      exists_first (fun i : Fin s => τ i = 0 ∧ c i ≠ 0 ∧ c i ≠ c i0) h2
    have hp1' : τ i1 = 0 ∧ c i1 ≠ 0 ∧ c i1 ≠ c i0 := hp1
    obtain ⟨ht1, hc1, hne1⟩ := hp1'
    have hmin1' : ∀ j : Fin s, j < i1 → ¬ (τ j = 0 ∧ c j ≠ 0 ∧ c j ≠ c i0) := hmin1
    have hlow0 : ∀ j : Fin s, j < i0 → c j = 0 ∨ c j ^ 2 - S * c j + P = 0 := by
      intro j hj
      by_cases hτ : τ j = 0
      · left
        by_contra h
        exact hmin0' j hj ⟨hτ, h⟩
      · right
        exact hPi j hτ
    have hlow1 : ∀ j : Fin s, j < i1 →
        c j = 0 ∨ c j = c i0 ∨ c j ^ 2 - S * c j + P = 0 := by
      intro j hj
      by_cases hτ : τ j = 0
      · by_cases h0 : c j = 0
        · exact Or.inl h0
        · right
          left
          by_contra h
          exact hmin1' j hj ⟨hτ, h0, h⟩
      · exact Or.inr (Or.inr (hPi j hτ))
    have hz1 : ∀ j : Fin s,
        A i0 j * (P * c j + (-S) * c j ^ 2 + 1 * c j ^ 3 + 0 * c j ^ 4) = 0 := by
      intro j
      by_cases hj : j < i0
      · rcases hlow0 j hj with h | h
        · rw [h]
          ring
        · linear_combination (A i0 j * c j) * h
      · rw [hexp i0 j (not_lt.mp hj)]
        ring
    have hz2 : ∀ j : Fin s,
        A i0 j * (0 * c j + P * c j ^ 2 + (-S) * c j ^ 3 + 1 * c j ^ 4) = 0 := by
      intro j
      by_cases hj : j < i0
      · rcases hlow0 j hj with h | h
        · rw [h]
          ring
        · linear_combination (A i0 j * c j * c j) * h
      · rw [hexp i0 j (not_lt.mp hj)]
        ring
    have hz3 : ∀ j : Fin s,
        A i1 j * (c i0 * P * c j + (-(c i0 * S + P)) * c j ^ 2 + (c i0 + S) * c j ^ 3
          + (-1) * c j ^ 4) = 0 := by
      intro j
      by_cases hj : j < i1
      · rcases hlow1 j hj with h | h | h
        · rw [h]
          ring
        · rw [h]
          ring
        · linear_combination (A i1 j * c j * (c i0 - c j)) * h
      · rw [hexp i1 j (not_lt.mp hj)]
        ring
    have E1 := poly_moment (A i0) c (c i0) P (-S) 1 0
      (hm1 i0 ht0) (hm2 i0 ht0) (hm3 i0 ht0) (hm4 i0 ht0) hz1
    have E2 := poly_moment (A i0) c (c i0) 0 P (-S) 1
      (hm1 i0 ht0) (hm2 i0 ht0) (hm3 i0 ht0) (hm4 i0 ht0) hz2
    have E3 := poly_moment (A i1) c (c i1) (c i0 * P) (-(c i0 * S + P)) (c i0 + S) (-1)
      (hm1 i1 ht1) (hm2 i1 ht1) (hm3 i1 ht1) (hm4 i1 ht1) hz3
    have g1 : c i0 ^ 2 * (P / 2 - S * c i0 / 3 + c i0 ^ 2 / 4) = 0 := by
      linear_combination E1
    have F1 : P / 2 - S * c i0 / 3 + c i0 ^ 2 / 4 = 0 := by
      rcases mul_eq_zero.mp g1 with h | h
      · exact absurd h (pow_ne_zero 2 hc0)
      · exact h
    have g2 : c i0 ^ 3 * (P / 3 - S * c i0 / 4 + c i0 ^ 2 / 5) = 0 := by
      linear_combination E2
    have F2 : P / 3 - S * c i0 / 4 + c i0 ^ 2 / 5 = 0 := by
      rcases mul_eq_zero.mp g2 with h | h
      · exact absurd h (pow_ne_zero 3 hc0)
      · exact h
    have hP : P = 3 * c i0 ^ 2 / 10 := by
      linear_combination (18 : ℝ) * F1 - (24 : ℝ) * F2
    have hSx : S * c i0 = 6 * c i0 ^ 2 / 5 := by
      linear_combination (-3 : ℝ) * F1 + (3 / 2 : ℝ) * hP
    have hS : S = 6 * c i0 / 5 := by
      have h : c i0 * (S - 6 * c i0 / 5) = 0 := by linear_combination hSx
      rcases mul_eq_zero.mp h with h' | h'
      · exact absurd h' hc0
      · linarith
    have hfin : c i1 ^ 2 * ((c i1 - c i0) ^ 2 * (4 * c i1 - 3 * c i0)) = 0 := by
      linear_combination (-20 : ℝ) * E3
        + 20 * (-(c i0 * c i1 ^ 3) / 3 + c i1 ^ 4 / 4) * hS
        + 20 * (c i0 * c i1 ^ 2 / 2 - c i1 ^ 3 / 3) * hP
    rcases mul_eq_zero.mp hfin with h | h
    · exact pow_ne_zero 2 hc1 h
    · rcases mul_eq_zero.mp h with h' | h'
      · exact pow_ne_zero 2 (sub_ne_zero.mpr hne1) h'
      · exact hno i1 i0 ht1 ht0 hc1 hc0 (by linarith)
  · refine ⟨0, ?_⟩
    intro i hi
    left
    by_contra h
    exact h1 ⟨i, hi, h⟩

lemma d2_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 2 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j) - (1 / 2 : ℝ) * Spec12.nodes A i ^ 2 := by
  first
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

lemma d3_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 3 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) - (1 / 3 : ℝ) * Spec12.nodes A i ^ 3 := by
  first
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)
    | rfl
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

lemma d4_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 4 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) - (1 / 4 : ℝ) * Spec12.nodes A i ^ 4 := by
  first
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)
    | rfl
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

lemma d5_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 5 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 4) - (1 / 5 : ℝ) * Spec12.nodes A i ^ 5 := by
  first
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)
    | rfl
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

lemma moments_of_d {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h2 : Blueprint12.d A 2 i = 0) (h3 : Blueprint12.d A 3 i = 0)
    (h4 : Blueprint12.d A 4 i = 0) (h5 : Blueprint12.d A 5 i = 0) :
    ((∑ j : Fin s, A i j * Spec12.nodes A j) = Spec12.nodes A i ^ 2 / 2) ∧
    ((∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) = Spec12.nodes A i ^ 3 / 3) ∧
    ((∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) = Spec12.nodes A i ^ 4 / 4) ∧
    ((∑ j : Fin s, A i j * Spec12.nodes A j ^ 4) = Spec12.nodes A i ^ 5 / 5) := by
  have e2 := d2_apply A i
  have e3 := d3_apply A i
  have e4 := d4_apply A i
  have e5 := d5_apply A i
  rw [h2] at e2
  rw [h3] at e3
  rw [h4] at e4
  rw [h5] at e5
  refine ⟨?_, ?_, ?_, ?_⟩
  · linarith
  · linarith
  · linarith
  · linarith

lemma ncard_four_le (p q r t : ℝ) : ({p, q, r, t} : Set ℝ).ncard ≤ 4 := by
  first
    | (have a1 := Set.ncard_insert_le p ({q, r, t} : Set ℝ); have a2 := Set.ncard_insert_le q ({r, t} : Set ℝ); have a3 := Set.ncard_insert_le r ({t} : Set ℝ); have a4 : ({t} : Set ℝ).ncard = 1 := Set.ncard_singleton t; omega)
    | (have e : ({p, q, r, t} : Set ℝ) = ↑({p, q, r, t} : Finset ℝ) := by simp
       rw [e]
       first
         | rw [Set.ncard_coe_finset]
         | rw [Set.ncard_coe_Finset]
       exact Finset.card_le_four)

theorem main : Blueprint12.C2_3 → Blueprint12.C3_1 → Blueprint12.C3_2 → Blueprint12.C5_7 := by
  intro h23 h31 h32
  unfold Blueprint12.C2_3 at h23
  unfold Blueprint12.C3_1 at h31
  unfold Blueprint12.C3_2 at h32
  unfold Blueprint12.C5_7
  intro s A b hHK hm
  by_contra hcon
  obtain ⟨_, hB, _, hDd, hE⟩ := h23 s A
  obtain ⟨_, _, hmul, _, _⟩ := hB
  obtain ⟨_, _, hD2, _⟩ := hDd
  obtain ⟨_, hDmono, hcE, hdk, hDsubE⟩ := hE
  obtain ⟨_, _, _, hno34⟩ := h31
  obtain ⟨_, _, _, hNV⟩ := h32 s A b hHK.expl hHK.ord
  have hm' : (Spec12.nodes A '' Blueprint12.T A).ncard = 2 := hm
  obtain ⟨α, β, hαβ, hset⟩ := Set.ncard_eq_two.mp hm'
  have hnc : ∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
      ∃ k : Fin s, Blueprint12.tau A k ≠ 0 ∧ Spec12.nodes A k = Spec12.nodes A i ∧
        Blueprint12.tau A k ≠ Blueprint12.tau A i := by
    intro i hi
    by_contra h
    apply hcon
    show ∃ i : Fin s, i ∈ Blueprint12.T A ∧ Blueprint12.ConstAt A i
    refine ⟨i, hi, ?_⟩
    show ∀ k : Fin s, k ∈ Blueprint12.T A → Spec12.nodes A k = Spec12.nodes A i →
      Blueprint12.tau A k = Blueprint12.tau A i
    intro k hk hc
    by_contra hne
    exact h ⟨k, hk, hc, hne⟩
  have hT : ∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
      Spec12.nodes A i = α ∨ Spec12.nodes A i = β := by
    intro i hi
    have h : Spec12.nodes A i ∈ Spec12.nodes A '' Blueprint12.T A := ⟨i, hi, rfl⟩
    rw [hset] at h
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at h
    exact h
  have hPi : ∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
      Spec12.nodes A i ^ 2 - (α + β) * Spec12.nodes A i + α * β = 0 := by
    intro i hi
    rcases hT i hi with h | h
    · rw [h]
      ring
    · rw [h]
      ring
  have hτ2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have hc1 : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    have h := hcE 1 1 (le_refl 1)
    rwa [pow_one] at h
  have hτ5 : Blueprint12.tau A ∈ Blueprint12.D A 5 := hDmono 2 5 (by norm_num) hτ2
  have hτc3 : Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A (2 + 1) :=
    hmul 2 1 _ _ hτ2 hc1
  have hτc : Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A 5 :=
    hDmono (2 + 1) 5 (by norm_num) hτc3
  have hττ : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A (2 + 2) :=
    hmul 2 2 _ _ hτ2 (hDsubE 2 hτ2)
  have hττ5 : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 5 :=
    hDmono (2 + 2) 5 (by norm_num) hττ
  have hττc4 : Blueprint12.tau A * Blueprint12.tau A * Spec12.nodes A ∈
      Blueprint12.D A (2 + 2 + 1) := hmul (2 + 2) 1 _ _ hττ hc1
  have hττc : Blueprint12.tau A * Blueprint12.tau A * Spec12.nodes A ∈ Blueprint12.D A 5 :=
    hDmono (2 + 2 + 1) 5 (by norm_num) hττc4
  have hαm : α ∈ Spec12.nodes A '' Blueprint12.T A := by
    rw [hset]
    first
      | exact Set.mem_insert _ _
      | simp
  have hβm : β ∈ Spec12.nodes A '' Blueprint12.T A := by
    rw [hset]
    first
      | exact Set.mem_insert_of_mem _ (Set.mem_singleton _)
      | simp
  obtain ⟨ia, hia, hca⟩ := hαm
  obtain ⟨ib, hib, hcb⟩ := hβm
  have hia' : Blueprint12.tau A ia ≠ 0 := hia
  have hib' : Blueprint12.tau A ib ≠ 0 := hib
  obtain ⟨ka, hka, hcka, hnea⟩ := hnc ia hia'
  obtain ⟨kb, hkb, hckb, hneb⟩ := hnc ib hib'
  have hoff := vanish_off (Blueprint12.D A 5) hHK.dimD5 (Spec12.nodes A) (Blueprint12.tau A)
    hτ5 hτc hττ5 hττc α β hαβ ia ka ib kb hca (hcka.trans hca) hcb (hckb.trans hcb)
    hia' hka hib' hkb (Ne.symm hnea) (Ne.symm hneb)
  have hmom : ∀ i : Fin s, Blueprint12.tau A i = 0 →
      ((∑ j : Fin s, A i j * Spec12.nodes A j) = Spec12.nodes A i ^ 2 / 2) ∧
      ((∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) = Spec12.nodes A i ^ 3 / 3) ∧
      ((∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) = Spec12.nodes A i ^ 4 / 4) ∧
      ((∑ j : Fin s, A i j * Spec12.nodes A j ^ 4) = Spec12.nodes A i ^ 5 / 5) := by
    intro i hi
    exact moments_of_d A i
      (hoff _ (hDmono 2 5 (by norm_num) (hdk 2 (le_refl 2))) i hi)
      (hoff _ (hDmono 3 5 (by norm_num) (hdk 3 (by norm_num))) i hi)
      (hoff _ (hDmono 4 5 (by norm_num) (hdk 4 (by norm_num))) i hi)
      (hoff _ (hdk 5 (by norm_num)) i hi)
  have hroot : ∀ i : Fin s, Blueprint12.tau A i = 0 → Spec12.nodes A i ≠ 0 →
      Polynomial.eval (Spec12.nodes A i) Blueprint12.R = 0 := by
    intro i hi hne
    have h := hoff _ hHK.cR i hi
    have h' : Spec12.nodes A i * Polynomial.eval (Spec12.nodes A i) Blueprint12.R = 0 := by
      first
        | exact h
        | simpa [Blueprint12.evalNodes] using h
    rcases mul_eq_zero.mp h' with h0 | h0
    · exact absurd h0 hne
    · exact h0
  obtain ⟨x, hx⟩ := core A (Spec12.nodes A) (Blueprint12.tau A) (α + β) (α * β)
    hHK.expl hPi (fun i hi => (hmom i hi).1) (fun i hi => (hmom i hi).2.1)
    (fun i hi => (hmom i hi).2.2.1) (fun i hi => (hmom i hi).2.2.2)
    (fun i k hi hk hci hck => hno34 _ _ (hroot i hi hci) (hroot k hk hck))
  have hsub : Set.range (Spec12.nodes A) ⊆ ({0, x, α, β} : Set ℝ) := by
    rintro _ ⟨i, rfl⟩
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff]
    by_cases hi : Blueprint12.tau A i = 0
    · rcases hx i hi with h | h
      · exact Or.inl h
      · exact Or.inr (Or.inl h)
    · rcases hT i hi with h | h
      · exact Or.inr (Or.inr (Or.inl h))
      · exact Or.inr (Or.inr (Or.inr h))
  have h4 : ({0, x, α, β} : Set ℝ).ncard ≤ 4 := ncard_four_le 0 x α β
  have h5 : 5 ≤ (Set.range (Spec12.nodes A)).ncard := hNV
  have h6 : (Set.range (Spec12.nodes A)).ncard ≤ ({0, x, α, β} : Set ℝ).ncard := by
    first
      | exact Set.ncard_le_ncard hsub (Set.toFinite _)
      | exact Set.ncard_le_ncard hsub
      | exact Set.ncard_le_ncard hsub (by simp)
  omega
-- END of the proposed text

end T12_5_7
