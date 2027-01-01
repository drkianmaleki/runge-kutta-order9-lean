/-
Task T12-5.3 (track 12): four or more node values on T
Claim: Blueprint12.C5_3   using T12-2.3, T12-3.1, T12-3.2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_5_3

-- BEGIN of the proposed text
theorem exists_first {s : ℕ} (p : Fin s → Prop) (h : ∃ i, p i) :
    ∃ i, p i ∧ ∀ j : Fin s, j < i → ¬ p j := by
  have key : ∀ n : ℕ, ∀ i : Fin s, (i : ℕ) < n → p i →
      ∃ i, p i ∧ ∀ j : Fin s, j < i → ¬ p j := by
    intro n
    induction n with
    | zero =>
      intro i hi _
      exact absurd hi (Nat.not_lt_zero _)
    | succ n ih =>
      intro i hi hpi
      by_cases hex : ∃ j : Fin s, j < i ∧ p j
      · obtain ⟨j, hj, hpj⟩ := hex
        have hj' : (j : ℕ) < (i : ℕ) := by
          first
            | exact hj
            | exact Fin.lt_def.mp hj
        exact ih j (by omega) hpj
      · exact ⟨i, hpi, fun j hj hpj => hex ⟨j, hj, hpj⟩⟩
  obtain ⟨i, hi⟩ := h
  exact key ((i : ℕ) + 1) i (by omega) hi

theorem sum_lower {s : ℕ} {A : Matrix (Fin s) (Fin s) ℝ}
    (hA : ∀ i j : Fin s, i ≤ j → A i j = 0) (i : Fin s)
    (u w : Fin s → ℝ) (h : ∀ j : Fin s, j < i → u j = w j) :
    (∑ j, A i j * u j) = ∑ j, A i j * w j := by
  apply Finset.sum_congr rfl
  intro j _
  by_cases hj : j < i
  · rw [h j hj]
  · simp [hA i j (not_lt.mp hj)]

theorem sum_expandA {s : ℕ} (a c : Fin s → ℝ) (q0 q1 q2 : ℝ) :
    (∑ j, a j * (c j * (q0 + q1 * c j + q2 * c j ^ 2))) =
      q0 * (∑ j, a j * c j) + q1 * (∑ j, a j * c j ^ 2) + q2 * (∑ j, a j * c j ^ 3) := by
  have h : ∀ j, a j * (c j * (q0 + q1 * c j + q2 * c j ^ 2)) =
      q0 * (a j * c j) + q1 * (a j * c j ^ 2) + q2 * (a j * c j ^ 3) := fun j => by ring
  first
    | (simp only [h, Finset.sum_add_distrib, Finset.mul_sum]; done)
    | (rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib,
        ← Finset.sum_add_distrib]; apply Finset.sum_congr rfl; intro j _; ring)

theorem sum_expandB {s : ℕ} (a c : Fin s → ℝ) (q0 q1 q2 : ℝ) :
    (∑ j, a j * (c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2))) =
      q0 * (∑ j, a j * c j ^ 2) + q1 * (∑ j, a j * c j ^ 3) + q2 * (∑ j, a j * c j ^ 4) := by
  have h : ∀ j, a j * (c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) =
      q0 * (a j * c j ^ 2) + q1 * (a j * c j ^ 3) + q2 * (a j * c j ^ 4) := fun j => by ring
  first
    | (simp only [h, Finset.sum_add_distrib, Finset.mul_sum]; done)
    | (rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib,
        ← Finset.sum_add_distrib]; apply Finset.sum_congr rfl; intro j _; ring)

theorem sum_lin {s : ℕ} (a u w : Fin s → ℝ) (x : ℝ) :
    (∑ j, a j * (x * u j - w j)) = x * (∑ j, a j * u j) - (∑ j, a j * w j) := by
  have h : ∀ j, a j * (x * u j - w j) = x * (a j * u j) - a j * w j := fun j => by ring
  first
    | (simp only [h, Finset.sum_sub_distrib, Finset.mul_sum]; done)
    | (rw [Finset.mul_sum, ← Finset.sum_sub_distrib]; apply Finset.sum_congr rfl;
        intro j _; ring)

theorem natDeg_lt {k : ℕ} {f : Polynomial ℝ} (hf : f ∈ Blueprint12.P k) :
    f.natDegree < k + 1 := by
  have hf' : f ∈ Polynomial.degreeLT ℝ (k + 1) := hf
  rw [Polynomial.mem_degreeLT] at hf'
  by_cases h0 : f = 0
  · rw [h0, Polynomial.natDegree_zero]
    exact Nat.succ_pos k
  · exact (Polynomial.natDegree_lt_iff_degree_lt h0).mpr hf'

theorem mem_P_of_natDeg {k : ℕ} {f : Polynomial ℝ} (h : f.natDegree < k + 1) :
    f ∈ Blueprint12.P k := by
  show f ∈ Polynomial.degreeLT ℝ (k + 1)
  rw [Polynomial.mem_degreeLT]
  first
    | exact lt_of_le_of_lt Polynomial.degree_le_natDegree (by exact_mod_cast h)
    | exact (Polynomial.degree_lt_iff_coeff_zero f (k + 1)).mpr
        (fun m hm => Polynomial.coeff_eq_zero_of_natDegree_lt (lt_of_lt_of_le h hm))

theorem poly_zero_of_roots {f : Polynomial ℝ} {S : Set ℝ} {n : ℕ} (hdeg : f.natDegree < n)
    (hS : n ≤ S.ncard) (hroot : ∀ t ∈ S, Polynomial.eval t f = 0) : f = 0 := by
  classical
  by_contra hf
  have hsub : S ⊆ ((f.roots.toFinset : Finset ℝ) : Set ℝ) := by
    intro t ht
    have hmem : t ∈ f.roots := (Polynomial.mem_roots hf).mpr (hroot t ht)
    first
      | exact Finset.mem_coe.mpr (Multiset.mem_toFinset.mpr hmem)
      | simpa using hmem
  have h1 : S.ncard ≤ ((f.roots.toFinset : Finset ℝ) : Set ℝ).ncard := by
    first
      | exact Set.ncard_le_ncard hsub (Finset.finite_toSet _)
      | exact Set.ncard_le_ncard hsub
  have h2 : ((f.roots.toFinset : Finset ℝ) : Set ℝ).ncard = f.roots.toFinset.card := by
    simp
  have h3 : f.roots.toFinset.card ≤ Multiset.card f.roots := by
    first
      | exact Multiset.toFinset_card_le _
      | exact Multiset.card_le_card (Multiset.dedup_le _)
  have h4 : Multiset.card f.roots ≤ f.natDegree := Polynomial.card_roots' f
  omega

theorem finrank_P (k : ℕ) : Module.finrank ℝ (Blueprint12.P k) = k + 1 := by
  show Module.finrank ℝ (Polynomial.degreeLT ℝ (k + 1)) = k + 1
  first
    | exact Polynomial.finrank_degreeLT_n (k + 1)
    | (rw [LinearEquiv.finrank_eq (Polynomial.degreeLTEquiv ℝ (k + 1))]; simp)

theorem evalNodes_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (f : Polynomial ℝ) (i : Fin s) :
    Blueprint12.evalNodes A f i = Polynomial.eval (Spec12.nodes A i) f := rfl

theorem eval_deg2 {f : Polynomial ℝ} (hf : f ∈ Blueprint12.P 2) (t : ℝ) :
    Polynomial.eval t f = f.coeff 0 + f.coeff 1 * t + f.coeff 2 * t ^ 2 := by
  have h := natDeg_lt hf
  rw [Polynomial.eval_eq_sum_range' h]
  first
    | (simp [Finset.sum_range_succ]; done)
    | (simp [Finset.sum_range_succ]; ring)
    | (rw [Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_succ,
        Finset.sum_range_zero]; ring)
    | (norm_num [Finset.sum_range_succ]; ring)

theorem natDeg_g (x : ℝ) {Q : Polynomial ℝ} (hQ : Q ∈ Blueprint12.P 2) :
    (Polynomial.X * (Polynomial.X - Polynomial.C x) * Q).natDegree < 4 + 1 := by
  have h1 := natDeg_lt hQ
  have h2 : (Polynomial.X * (Polynomial.X - Polynomial.C x) * Q).natDegree ≤
      (Polynomial.X * (Polynomial.X - Polynomial.C x) : Polynomial ℝ).natDegree + Q.natDegree :=
    Polynomial.natDegree_mul_le
  have h3 : (Polynomial.X * (Polynomial.X - Polynomial.C x) : Polynomial ℝ).natDegree ≤
      (Polynomial.X : Polynomial ℝ).natDegree +
        (Polynomial.X - Polynomial.C x : Polynomial ℝ).natDegree :=
    Polynomial.natDegree_mul_le
  have h4 : (Polynomial.X : Polynomial ℝ).natDegree = 1 := Polynomial.natDegree_X
  have h5 : (Polynomial.X - Polynomial.C x : Polynomial ℝ).natDegree = 1 :=
    Polynomial.natDegree_X_sub_C x
  omega

noncomputable def phi {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) :
    Blueprint12.P k →ₗ[ℝ] (Fin s → ℝ) where
  toFun f := Blueprint12.tau A * Blueprint12.evalNodes A (f : Polynomial ℝ)
  map_add' := by
    intro f g
    show Blueprint12.tau A * Blueprint12.evalNodes A ((f : Polynomial ℝ) + (g : Polynomial ℝ)) =
      Blueprint12.tau A * Blueprint12.evalNodes A (f : Polynomial ℝ) +
        Blueprint12.tau A * Blueprint12.evalNodes A (g : Polynomial ℝ)
    rw [map_add, mul_add]
  map_smul' := by
    intro r f
    show Blueprint12.tau A * Blueprint12.evalNodes A (r • (f : Polynomial ℝ)) =
      r • (Blueprint12.tau A * Blueprint12.evalNodes A (f : Polynomial ℝ))
    first
      | rw [map_smul, mul_smul_comm]
      | (funext i; simp [evalNodes_apply, mul_left_comm]; done)
      | (funext i; simp [evalNodes_apply]; ring)

theorem surj_of_dim {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k n : ℕ)
    (hm : k + 1 ≤ (Spec12.nodes A '' Blueprint12.T A).ncard)
    (hdim : Module.finrank ℝ (Blueprint12.D A n) = k + 1)
    (hin : ∀ f : Polynomial ℝ, f ∈ Blueprint12.P k →
      Blueprint12.tau A * Blueprint12.evalNodes A f ∈ Blueprint12.D A n)
    (v : Fin s → ℝ) (hv : v ∈ Blueprint12.D A n) :
    ∃ f : Polynomial ℝ, f ∈ Blueprint12.P k ∧
      v = Blueprint12.tau A * Blueprint12.evalNodes A f := by
  classical
  have hinj : Function.Injective (phi A k) := by
    refine (injective_iff_map_eq_zero (phi A k)).mpr ?_
    intro f hf
    have hroots : ∀ t ∈ Spec12.nodes A '' Blueprint12.T A,
        Polynomial.eval t (f : Polynomial ℝ) = 0 := by
      rintro t ⟨i, hi, rfl⟩
      have hi' : Blueprint12.tau A i ≠ 0 := hi
      have h' : Blueprint12.tau A i *
          Polynomial.eval (Spec12.nodes A i) (f : Polynomial ℝ) = 0 := congrFun hf i
      exact (mul_eq_zero.mp h').resolve_left hi'
    have h0 : (f : Polynomial ℝ) = 0 := poly_zero_of_roots (natDeg_lt f.2) hm hroots
    first
      | exact Subtype.ext h0
      | exact Submodule.coe_eq_zero.mp h0
  have hrange : LinearMap.range (phi A k) ≤ Blueprint12.D A n := by
    rintro w ⟨f, rfl⟩
    exact hin (f : Polynomial ℝ) f.2
  have hfr : Module.finrank ℝ (LinearMap.range (phi A k)) =
      Module.finrank ℝ (Blueprint12.D A n) := by
    rw [LinearMap.finrank_range_of_inj hinj, finrank_P, hdim]
  have heq : LinearMap.range (phi A k) = Blueprint12.D A n :=
    Submodule.eq_of_le_of_finrank_eq hrange hfr
  have hv' : v ∈ LinearMap.range (phi A k) := by
    rw [heq]; exact hv
  obtain ⟨f, hf⟩ := hv'
  exact ⟨f.1, f.2, hf.symm⟩

theorem mom_gen {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (n : ℕ) (i : Fin s)
    (h : Blueprint12.d A (n + 1) i = 0) :
    (∑ j, A i j * Spec12.nodes A j ^ n) =
      Spec12.nodes A i ^ (n + 1) / ((n + 1 : ℕ) : ℝ) := by
  have h' : (∑ j, A i j * Spec12.nodes A j ^ n) -
      (1 / ((n + 1 : ℕ) : ℝ)) * Spec12.nodes A i ^ (n + 1) = 0 := by
    first
      | exact h
      | simpa [Blueprint12.d, Matrix.mulVec, dotProduct] using h
  linear_combination h'

theorem mulVec_zero_sum {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (v w : Fin s → ℝ) (i : Fin s)
    (h : Matrix.mulVec A v i = 0) (hvw : ∀ j, w j = v j) : (∑ j, A i j * w j) = 0 := by
  have h' : (∑ j, A i j * v j) = 0 := by
    first
      | exact h
      | simpa [Matrix.mulVec, dotProduct] using h
  rw [← h']
  exact Finset.sum_congr rfl (fun j _ => by rw [hvw j])

theorem alg1 (x q0 q1 q2 : ℝ) (hx : x ≠ 0)
    (e1 : q0 * (x ^ 2 / 2) + q1 * (x ^ 3 / 3) + q2 * (x ^ 4 / 4) = 0)
    (e2 : q0 * (x ^ 3 / 3) + q1 * (x ^ 4 / 4) + q2 * (x ^ 5 / 5) = 0) :
    5 * q1 + 6 * q2 * x = 0 ∧ 10 * q0 - 3 * q2 * x ^ 2 = 0 := by
  have h5 : x ^ 4 * (5 * q1 + 6 * q2 * x) = 0 := by
    linear_combination (-120 * x) * e1 + 180 * e2
  have hq1 : 5 * q1 + 6 * q2 * x = 0 := (mul_eq_zero.mp h5).resolve_left (pow_ne_zero 4 hx)
  have h6 : x ^ 2 * (10 * q0 - 3 * q2 * x ^ 2) = 0 := by
    linear_combination 20 * e1 - (4 / 3) * x ^ 3 * hq1
  exact ⟨hq1, (mul_eq_zero.mp h6).resolve_left (pow_ne_zero 2 hx)⟩

theorem alg2 (x y q0 q1 q2 : ℝ) (hy : y ≠ 0) (hyx : y ≠ x) (hq2 : q2 ≠ 0)
    (hq1 : 5 * q1 + 6 * q2 * x = 0) (hq0 : 10 * q0 - 3 * q2 * x ^ 2 = 0)
    (e3 : x * (q0 * (y ^ 2 / 2) + q1 * (y ^ 3 / 3) + q2 * (y ^ 4 / 4)) -
      (q0 * (y ^ 3 / 3) + q1 * (y ^ 4 / 4) + q2 * (y ^ 5 / 5)) = 0) :
    4 * y = 3 * x := by
  have hprod : q2 * y ^ 2 * (y - x) ^ 2 * (4 * y - 3 * x) = 0 := by
    linear_combination (-20) * e3 + (x * y ^ 2 - 2 * y ^ 3 / 3) * hq0 +
      (4 * x * y ^ 3 / 3 - y ^ 4) * hq1
  have hne : q2 * y ^ 2 * (y - x) ^ 2 ≠ 0 :=
    mul_ne_zero (mul_ne_zero hq2 (pow_ne_zero 2 hy)) (pow_ne_zero 2 (sub_ne_zero.mpr hyx))
  have h4 := (mul_eq_zero.mp hprod).resolve_left hne
  linarith

set_option maxHeartbeats 1000000 in
theorem core {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (c ta : Fin s → ℝ) (q0 q1 q2 : ℝ)
    (hA : ∀ i j : Fin s, i ≤ j → A i j = 0)
    (hQ : ∀ i, ta i ≠ 0 → ta i = q0 + q1 * c i + q2 * c i ^ 2)
    (hmom : ∀ i, ta i = 0 →
      ((∑ j, A i j * c j) = c i ^ 2 / 2) ∧ ((∑ j, A i j * c j ^ 2) = c i ^ 3 / 3) ∧
      ((∑ j, A i j * c j ^ 3) = c i ^ 4 / 4) ∧ ((∑ j, A i j * c j ^ 4) = c i ^ 5 / 5))
    (hS : ∀ i, ta i = 0 →
      ((∑ j, A i j * (c j * ta j)) = 0) ∧ ((∑ j, A i j * (c j ^ 2 * ta j)) = 0))
    (rt : ℝ → Prop) (hR : ∀ i, ta i = 0 → c i ≠ 0 → rt (c i))
    (hd : ∀ x y : ℝ, rt x → rt y → 4 * x ≠ 3 * y)
    (hT : ∃ i, ta i ≠ 0) :
    ∃ x : ℝ, ∀ i, ta i = 0 → c i = 0 ∨ c i = x := by
  by_cases h1 : ∃ i, ta i = 0 ∧ c i ≠ 0
  swap
  · refine ⟨0, fun i hi => Or.inl ?_⟩
    by_contra hne
    exact h1 ⟨i, hi, hne⟩
  obtain ⟨i, ⟨hti, hci⟩, hmin⟩ := exists_first (fun k => ta k = 0 ∧ c k ≠ 0) h1
  refine ⟨c i, ?_⟩
  by_contra hcon
  have h2 : ∃ k, ta k = 0 ∧ c k ≠ 0 ∧ c k ≠ c i := by
    by_contra hno
    apply hcon
    intro k hk
    by_contra hk2
    apply hno
    exact ⟨k, hk, fun h => hk2 (Or.inl h), fun h => hk2 (Or.inr h)⟩
  obtain ⟨i2, ⟨ht2, hc2, hc2x⟩, hmin2⟩ :=
    exists_first (fun k => ta k = 0 ∧ c k ≠ 0 ∧ c k ≠ c i) h2
  -- the first stage off the support with a nonzero node
  obtain ⟨m1, m2, m3, m4⟩ := hmom i hti
  obtain ⟨s1, s2⟩ := hS i hti
  have hlow : ∀ j : Fin s, j < i → ta j = 0 → c j = 0 := by
    intro j hj htj
    by_contra hcj
    exact hmin j hj ⟨htj, hcj⟩
  have hlowA : ∀ j : Fin s, j < i →
      c j * ta j = c j * (q0 + q1 * c j + q2 * c j ^ 2) := by
    intro j hj
    by_cases htj : ta j = 0
    · rw [hlow j hj htj]; ring
    · rw [← hQ j htj]
  have hlowB : ∀ j : Fin s, j < i →
      c j ^ 2 * ta j = c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2) := by
    intro j hj
    by_cases htj : ta j = 0
    · rw [hlow j hj htj]; ring
    · rw [← hQ j htj]
  have eA : (∑ j, A i j * (c j * ta j)) =
      ∑ j, A i j * (c j * (q0 + q1 * c j + q2 * c j ^ 2)) :=
    sum_lower hA i (fun j => c j * ta j)
      (fun j => c j * (q0 + q1 * c j + q2 * c j ^ 2)) hlowA
  have eB : (∑ j, A i j * (c j ^ 2 * ta j)) =
      ∑ j, A i j * (c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) :=
    sum_lower hA i (fun j => c j ^ 2 * ta j)
      (fun j => c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) hlowB
  have a1 := sum_expandA (A i) c q0 q1 q2
  have b1 := sum_expandB (A i) c q0 q1 q2
  rw [m1, m2, m3] at a1
  rw [m2, m3, m4] at b1
  have e1 : q0 * (c i ^ 2 / 2) + q1 * (c i ^ 3 / 3) + q2 * (c i ^ 4 / 4) = 0 := by
    first
      | linear_combination (-1 : ℝ) * a1 - eA + s1
      | (rw [← a1, ← eA]; exact s1)
  have e2 : q0 * (c i ^ 3 / 3) + q1 * (c i ^ 4 / 4) + q2 * (c i ^ 5 / 5) = 0 := by
    first
      | linear_combination (-1 : ℝ) * b1 - eB + s2
      | (rw [← b1, ← eB]; exact s2)
  obtain ⟨hq1, hq0⟩ := alg1 (c i) q0 q1 q2 hci e1 e2
  have hq2 : q2 ≠ 0 := by
    intro hz
    rw [hz] at hq1 hq0
    have a : q0 = 0 := by linear_combination (1 / 10 : ℝ) * hq0
    have b : q1 = 0 := by linear_combination (1 / 5 : ℝ) * hq1
    obtain ⟨k, hk⟩ := hT
    apply hk
    rw [hQ k hk, a, b, hz]; ring
  -- the first stage off the support with a node outside {0, x}
  obtain ⟨n1, n2, n3, n4⟩ := hmom i2 ht2
  obtain ⟨r1, r2⟩ := hS i2 ht2
  have hlow2 : ∀ j : Fin s, j < i2 → ta j = 0 → c j = 0 ∨ c j = c i := by
    intro j hj htj
    by_contra hcj
    exact hmin2 j hj ⟨htj, fun h => hcj (Or.inl h), fun h => hcj (Or.inr h)⟩
  have hlowC : ∀ j : Fin s, j < i2 →
      c i * (c j * ta j) - c j ^ 2 * ta j =
        c i * (c j * (q0 + q1 * c j + q2 * c j ^ 2)) -
          c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2) := by
    intro j hj
    by_cases htj : ta j = 0
    · rcases hlow2 j hj htj with h | h
      · rw [h]; ring
      · rw [h, htj]; ring
    · rw [← hQ j htj]
  have eC : (∑ j, A i2 j * (c i * (c j * ta j) - c j ^ 2 * ta j)) =
      ∑ j, A i2 j * (c i * (c j * (q0 + q1 * c j + q2 * c j ^ 2)) -
        c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) :=
    sum_lower hA i2 (fun j => c i * (c j * ta j) - c j ^ 2 * ta j)
      (fun j => c i * (c j * (q0 + q1 * c j + q2 * c j ^ 2)) -
        c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) hlowC
  have k1 : (∑ j, A i2 j * (c i * (c j * ta j) - c j ^ 2 * ta j)) =
      c i * (∑ j, A i2 j * (c j * ta j)) - ∑ j, A i2 j * (c j ^ 2 * ta j) :=
    sum_lin (A i2) (fun j => c j * ta j) (fun j => c j ^ 2 * ta j) (c i)
  have k2 : (∑ j, A i2 j * (c i * (c j * (q0 + q1 * c j + q2 * c j ^ 2)) -
        c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2))) =
      c i * (∑ j, A i2 j * (c j * (q0 + q1 * c j + q2 * c j ^ 2))) -
        ∑ j, A i2 j * (c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) :=
    sum_lin (A i2) (fun j => c j * (q0 + q1 * c j + q2 * c j ^ 2))
      (fun j => c j ^ 2 * (q0 + q1 * c j + q2 * c j ^ 2)) (c i)
  have a2 := sum_expandA (A i2) c q0 q1 q2
  have b2 := sum_expandB (A i2) c q0 q1 q2
  rw [n1, n2, n3] at a2
  rw [n2, n3, n4] at b2
  have e3 : c i * (q0 * (c i2 ^ 2 / 2) + q1 * (c i2 ^ 3 / 3) + q2 * (c i2 ^ 4 / 4)) -
      (q0 * (c i2 ^ 3 / 3) + q1 * (c i2 ^ 4 / 4) + q2 * (c i2 ^ 5 / 5)) = 0 := by
    first
      | linear_combination (-(c i)) * a2 + b2 - k2 - eC + k1 + (c i) * r1 - r2
      | (rw [← a2, ← b2, ← k2, ← eC, k1, r1, r2]; ring)
  have h43 : 4 * c i2 = 3 * c i :=
    alg2 (c i) (c i2) q0 q1 q2 hc2 hc2x hq2 hq1 hq0 e3
  exact hd (c i2) (c i) (hR i2 ht2 hc2) (hR i hti hci) h43

set_option maxHeartbeats 1000000 in
theorem final (h23 : Blueprint12.C2_3) (h31 : Blueprint12.C3_1) (h32 : Blueprint12.C3_2)
    {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (hK : Blueprint12.HK A b)
    (hm : 4 ≤ (Spec12.nodes A '' Blueprint12.T A).ncard) : False := by
  obtain ⟨_, ⟨_, _, hDEm, hAD, hEs⟩, _, ⟨_, _, hD2, _⟩, ⟨_, hDmono, hcE, hdD, hDleE⟩⟩ :=
    h23 s A
  have h31' := h31
  unfold Blueprint12.C3_1 at h31'
  obtain ⟨_, _, _, h31d⟩ := h31'
  obtain ⟨_, hb2, _, _⟩ := h32 s A b hK.expl hK.ord
  have htD : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]; exact Submodule.mem_span_singleton_self _
  have hevE : ∀ (k : ℕ) (f : Polynomial ℝ), f ∈ Blueprint12.P k →
      Blueprint12.evalNodes A f ∈ Blueprint12.E A k := by
    intro k f hf
    rw [hEs k]
    exact Submodule.mem_sup_left (Submodule.mem_map_of_mem hf)
  have hT : ∃ i, Blueprint12.tau A i ≠ 0 := by
    by_contra hno
    have hempty : Spec12.nodes A '' Blueprint12.T A = ∅ := by
      ext t
      constructor
      · rintro ⟨i, hi, _⟩
        exact (hno ⟨i, hi⟩).elim
      · intro h
        first
          | exact False.elim h
          | simp at h
    first
      | (rw [hempty, Set.ncard_empty] at hm; omega)
      | (simp [hempty] at hm)
  -- Step 1
  have sur5 := surj_of_dim A 3 5 (by omega) (by have := hK.dimD5; omega)
    (fun f hf => hDEm 2 3 _ _ htD (hevE 3 f hf))
  have sur4 := surj_of_dim A 2 4 (by omega) (by have := hK.dimD4; omega)
    (fun f hf => hDEm 2 2 _ _ htD (hevE 2 f hf))
  have van : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 5 →
      ∀ i : Fin s, Blueprint12.tau A i = 0 → v i = 0 := by
    intro v hv i hi
    obtain ⟨f, _, hf⟩ := sur5 v hv
    rw [hf, Pi.mul_apply, hi, zero_mul]
  obtain ⟨Qp, hQp, hQeq⟩ := sur4 (Blueprint12.tau A * Blueprint12.tau A)
    (hDEm 2 2 _ _ htD (hDleE 2 htD))
  have hQon : ∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
      Blueprint12.tau A i = Polynomial.eval (Spec12.nodes A i) Qp := by
    intro i hi
    have h' : Blueprint12.tau A i * Blueprint12.tau A i =
        Blueprint12.tau A i * Polynomial.eval (Spec12.nodes A i) Qp := congrFun hQeq i
    exact mul_left_cancel₀ hi h'
  have hQ : ∀ i : Fin s, Blueprint12.tau A i ≠ 0 →
      Blueprint12.tau A i = Qp.coeff 0 + Qp.coeff 1 * Spec12.nodes A i +
        Qp.coeff 2 * Spec12.nodes A i ^ 2 :=
    fun i hi => (hQon i hi).trans (eval_deg2 hQp _)
  -- Step 2
  have hd0 : ∀ k : ℕ, 2 ≤ k → k ≤ 5 → ∀ i : Fin s, Blueprint12.tau A i = 0 →
      Blueprint12.d A k i = 0 :=
    fun k hk hk5 i hi => van _ (hDmono k 5 hk5 (hdD k hk)) i hi
  have hmom : ∀ i : Fin s, Blueprint12.tau A i = 0 →
      ((∑ j, A i j * Spec12.nodes A j) = Spec12.nodes A i ^ 2 / 2) ∧
      ((∑ j, A i j * Spec12.nodes A j ^ 2) = Spec12.nodes A i ^ 3 / 3) ∧
      ((∑ j, A i j * Spec12.nodes A j ^ 3) = Spec12.nodes A i ^ 4 / 4) ∧
      ((∑ j, A i j * Spec12.nodes A j ^ 4) = Spec12.nodes A i ^ 5 / 5) := by
    intro i hi
    have g1 := mom_gen A 1 i (hd0 2 (by norm_num) (by norm_num) i hi)
    have g2 := mom_gen A 2 i (hd0 3 (by norm_num) (by norm_num) i hi)
    have g3 := mom_gen A 3 i (hd0 4 (by norm_num) (by norm_num) i hi)
    have g4 := mom_gen A 4 i (hd0 5 (by norm_num) (by norm_num) i hi)
    simp only [pow_one] at g1
    exact ⟨g1.trans (by norm_num), g2.trans (by norm_num), g3.trans (by norm_num),
      g4.trans (by norm_num)⟩
  have hS : ∀ i : Fin s, Blueprint12.tau A i = 0 →
      ((∑ j, A i j * (Spec12.nodes A j * Blueprint12.tau A j)) = 0) ∧
      ((∑ j, A i j * (Spec12.nodes A j ^ 2 * Blueprint12.tau A j)) = 0) := by
    intro i hi
    have z1 : Matrix.mulVec A (Blueprint12.tau A * Spec12.nodes A ^ 1) i = 0 :=
      van _ (hDmono 4 5 (by norm_num)
        (hAD 3 _ (hDEm 2 1 _ _ htD (hcE 1 1 le_rfl)))) i hi
    have z2 : Matrix.mulVec A (Blueprint12.tau A * Spec12.nodes A ^ 2) i = 0 :=
      van _ (hAD 4 _ (hDEm 2 2 _ _ htD (hcE 2 2 le_rfl))) i hi
    constructor
    · exact mulVec_zero_sum A _ (fun j => Spec12.nodes A j * Blueprint12.tau A j) i z1
        (fun j => by
          first
            | (show Spec12.nodes A j * Blueprint12.tau A j =
                Blueprint12.tau A j * Spec12.nodes A j ^ 1
               ring)
            | simp [mul_comm])
    · exact mulVec_zero_sum A _ (fun j => Spec12.nodes A j ^ 2 * Blueprint12.tau A j) i z2
        (fun j => by
          first
            | (show Spec12.nodes A j ^ 2 * Blueprint12.tau A j =
                Blueprint12.tau A j * Spec12.nodes A j ^ 2
               ring)
            | simp [mul_comm])
  have hR : ∀ i : Fin s, Blueprint12.tau A i = 0 → Spec12.nodes A i ≠ 0 →
      Polynomial.eval (Spec12.nodes A i) Blueprint12.R = 0 := by
    intro i hi hci
    have h' : Spec12.nodes A i * Polynomial.eval (Spec12.nodes A i) Blueprint12.R = 0 :=
      van _ hK.cR i hi
    exact (mul_eq_zero.mp h').resolve_left hci
  -- Steps 3 and 4
  obtain ⟨x, hx⟩ := core A (Spec12.nodes A) (Blueprint12.tau A)
    (Qp.coeff 0) (Qp.coeff 1) (Qp.coeff 2) hK.expl hQ hmom hS
    (fun t => Polynomial.eval t Blueprint12.R = 0) hR h31d hT
  -- Step 5
  have hg : Blueprint12.evalNodes A (Polynomial.X * (Polynomial.X - Polynomial.C x) * Qp) =
      Blueprint12.tau A * (Spec12.nodes A ^ 2 - x • Spec12.nodes A ^ 1) := by
    funext i
    have e : Blueprint12.evalNodes A (Polynomial.X * (Polynomial.X - Polynomial.C x) * Qp) i =
        Spec12.nodes A i * (Spec12.nodes A i - x) *
          Polynomial.eval (Spec12.nodes A i) Qp := by
      rw [evalNodes_apply]
      simp only [Polynomial.eval_mul, Polynomial.eval_sub, Polynomial.eval_X,
        Polynomial.eval_C]
    have e2 : (Blueprint12.tau A * (Spec12.nodes A ^ 2 - x • Spec12.nodes A ^ 1)) i =
        Blueprint12.tau A i * (Spec12.nodes A i ^ 2 - x * Spec12.nodes A i ^ 1) := by
      first
        | rfl
        | simp [Pi.mul_apply, Pi.sub_apply, Pi.pow_apply, Pi.smul_apply, smul_eq_mul]
    rw [e, e2]
    by_cases hi : Blueprint12.tau A i = 0
    · rcases hx i hi with h | h
      · rw [h, hi]; ring
      · rw [h, hi]; ring
    · rw [← hQon i hi]; ring
  have hgD : Blueprint12.evalNodes A (Polynomial.X * (Polynomial.X - Polynomial.C x) * Qp) ∈
      Blueprint12.D A 4 := by
    rw [hg]
    exact hDEm 2 2 _ _ htD (Submodule.sub_mem _ (hcE 2 2 le_rfl)
      (Submodule.smul_mem _ x (hcE 2 1 (by norm_num))))
  have hg0 := hb2 4 _ le_rfl (mem_P_of_natDeg (natDeg_g x hQp)) hgD
  have hQ0 : Qp = 0 := by
    rcases mul_eq_zero.mp hg0 with h | h
    · rcases mul_eq_zero.mp h with h | h
      · exact absurd h Polynomial.X_ne_zero
      · exact absurd h (Polynomial.X_sub_C_ne_zero x)
    · exact h
  obtain ⟨k, hk⟩ := hT
  apply hk
  rw [hQon k hk, hQ0, Polynomial.eval_zero]

theorem main : Blueprint12.C2_3 → Blueprint12.C3_1 → Blueprint12.C3_2 → Blueprint12.C5_3 := by
  intro h23 h31 h32
  unfold Blueprint12.C5_3
  intro s A b hK
  by_contra hcon
  have hm : 4 ≤ Blueprint12.m A := by omega
  exact final h23 h31 h32 A b hK hm
-- END of the proposed text

end T12_5_3
