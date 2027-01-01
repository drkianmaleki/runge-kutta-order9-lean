/-
Task T12-6.8 (track 12): the data of shape (alpha 3)
Claim: Blueprint12.C6_8   using T12-6.4, T12-2.3, T12-3.8
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_6_8

-- BEGIN of the proposed text
theorem div_mul_self_eq (x a : ℝ) (ha : a ≠ 0) : x / a * a = x := by
  first
    | exact (eq_div_iff ha).mp rfl
    | field_simp
    | exact div_mul_cancel₀ x ha

theorem cancel_left_real {a x y : ℝ} (ha : a ≠ 0) (h : a * x = a * y) : x = y := by
  have h6 : a * (x - y) = 0 := by linear_combination h
  rcases mul_eq_zero.mp h6 with h7 | h7
  · exact absurd h7 ha
  · linear_combination h7

theorem key_R4 (a u v p r σ k : ℝ) (ha : a ≠ 0) (hu : u ≠ 0)
    (hk : k * u = 3 * u - 2 * v) (hp2 : p * (2 * a) = u ^ 2)
    (hσ2 : σ * u ^ 2 = v ^ 2 * (v - u))
    (hr2 : 2 * a * u * r = v ^ 2 * (3 * u - 2 * v)) :
    (v - u) * r = k * (σ * p) := by
  have h : (2 * a * u ^ 2) * ((v - u) * r - k * (σ * p)) = 0 := by
    linear_combination (u * (v - u)) * hr2 - (k * σ * u ^ 2) * hp2 -
      (k * u ^ 2) * hσ2 - (u * v ^ 2 * (v - u)) * hk
  have hne : (2 : ℝ) * a * u ^ 2 ≠ 0 :=
    mul_ne_zero (mul_ne_zero (by norm_num) ha) (pow_ne_zero 2 hu)
  rcases mul_eq_zero.mp h with h1 | h1
  · exact absurd h1 hne
  · linear_combination h1

theorem key_D3 (a u p K2 : ℝ) (hK2 : K2 * a = u ^ 2 - 2 * a ^ 2)
    (hp2 : p * (2 * a) = u ^ 2) :
    p * a ^ 3 - u ^ 4 / 4 = K2 * (p * (-(1 / 2) * a ^ 2)) := by
  linear_combination (1 / 2 * p * a) * hK2 + (1 / 4 * u ^ 2) * hp2

theorem key_D4 (a u v p r σ K2 K3 : ℝ)
    (hK2 : K2 * a = u ^ 2 - 2 * a ^ 2) (hK3 : K3 * a = v - u)
    (hp2 : p * (2 * a) = u ^ 2) (hσ2 : σ * u ^ 2 = v ^ 2 * (v - u))
    (hr2 : 2 * a * u * r = v ^ 2 * (3 * u - 2 * v)) :
    r * a ^ 3 + σ * u ^ 3 - v ^ 4 / 4 =
      (K2 * r + K3 * (σ * p)) * (-(1 / 2) * a ^ 2) := by
  linear_combination (1 / 2 * a * r) * hK2 + (1 / 2 * a * σ * p) * hK3 +
    (1 / 4 * σ * (v - u)) * hp2 + (u + (v - u) / 4) * hσ2 + (1 / 4 * u) * hr2

theorem nodes_mem_E1 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Spec12.nodes A ∈ Blueprint12.E A 1 := by
  have h : Spec12.Phi A (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) = Spec12.nodes A := by
    funext i
    simp [Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct]
  have hmem : (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf).order ≤ 1 + 1 := by
    first | decide | simp [RK.BTree.order]
  rw [← h]
  unfold Blueprint12.E
  exact Submodule.subset_span ⟨RK.BTree.graft RK.BTree.leaf RK.BTree.leaf, hmem, rfl⟩

theorem mulVec_scal {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (c : ℝ) (f g : Fin s → ℝ)
    (h : ∀ j, f j = c * g j) (i : Fin s) :
    Matrix.mulVec A f i = c * Matrix.mulVec A g i := by
  first
    | show (∑ j, A i j * f j) = c * (∑ j, A i j * g j)
    | simp only [Matrix.mulVec, dotProduct]
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  linear_combination (A i j) * h j

theorem main : Blueprint12.C6_4 → Blueprint12.C2_3 → Blueprint12.C3_8 → Blueprint12.C6_8 := by
  intro h64 h23 h38
  intro s A hK hS i2 i3 i4 a u v p r σ L
  -- the shape
  obtain ⟨j3, j4, hj3, hj4, hσA, ht3j, ht4j⟩ := hS
  have e3 : j3 = i3 := Fin.ext (hj3.trans L.h3.symm)
  have e4 : j4 = i4 := Fin.ext (hj4.trans L.h4.symm)
  have ht3 : Blueprint12.tau A i3 = 0 := by
    rw [← e3]
    exact ht3j
  have ht4 : Blueprint12.tau A i4 = 0 := by
    rw [← e4]
    exact ht4j
  have hσ : σ ≠ 0 := by
    rw [L.hs, ← e3, ← e4]
    exact hσA
  -- Lemma 6.4
  obtain ⟨-, ⟨-, hb2⟩, ⟨-, hc2⟩, -, ⟨ha0, -, -⟩,
      ⟨htau2, -, htau4, hq2, hq3, hq4, hAq2, hAq3, hAq4, hdk⟩, -, -⟩ :=
    h64 s A hK i2 i3 i4 a u v p r σ L
  obtain ⟨hR3, hp, hu0⟩ := hb2 ht3
  have hE4N := hc2 ht3
  -- part (a)
  have h4 : r * a + σ * u - 1 / 2 * v ^ 2 = 0 := htau4.symm.trans ht4
  have hσu : σ * u ^ 2 = v ^ 2 * (v - u) := by
    linear_combination hE4N - 2 * (u - a) * h4
  have hra : 2 * a * u * r = v ^ 2 * (3 * u - 2 * v) := by
    linear_combination (2 * u) * h4 - 2 * hσu
  have h2a : (2 : ℝ) * a ≠ 0 := mul_ne_zero (by norm_num) ha0
  have h2u : (2 : ℝ) * u ≠ 0 := mul_ne_zero (by norm_num) hu0
  have h2au : (2 : ℝ) * a * u ≠ 0 := mul_ne_zero h2a hu0
  have hp2 : p * (2 * a) = u ^ 2 := (eq_div_iff h2a).mp hp
  have hσ_eq : σ = v ^ 2 * (v - u) / u ^ 2 := by
    rw [eq_div_iff (pow_ne_zero 2 hu0)]
    exact hσu
  have hr_eq : r = v ^ 2 * (3 * u - 2 * v) / (2 * a * u) := by
    rw [eq_div_iff h2au]
    linear_combination hra
  have hv0 : v ≠ 0 := by
    intro hv
    have h0 : σ * u ^ 2 = 0 := by linear_combination hσu + v * (v - u) * hv
    rcases mul_eq_zero.mp h0 with h | h
    · exact hσ h
    · exact pow_ne_zero 2 hu0 h
  have hvu : v ≠ u := by
    intro hv
    have h0 : σ * u ^ 2 = 0 := by linear_combination hσu + v ^ 2 * hv
    rcases mul_eq_zero.mp h0 with h | h
    · exact hσ h
    · exact pow_ne_zero 2 hu0 h
  -- Lemma 2.3
  obtain ⟨-, ⟨-, -, hDE, hAD, -⟩, -, ⟨-, -, hD2, -⟩, ⟨-, hDmono, hcE, hdD, hDleE⟩⟩ := h23 s A
  have hDE' : ∀ (j k n : ℕ) (x y : Fin s → ℝ), j + k = n → x ∈ Blueprint12.D A j →
      y ∈ Blueprint12.E A k → x * y ∈ Blueprint12.D A n := by
    intro j k n x y hn hx hy
    subst hn
    exact hDE j k x y hx hy
  have hAD' : ∀ (j n : ℕ) (x : Fin s → ℝ), j + 1 = n → x ∈ Blueprint12.D A j →
      Matrix.mulVec A x ∈ Blueprint12.D A n := by
    intro j n x hn hx
    subst hn
    exact hAD j x hx
  have htD2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have htE2 : Blueprint12.tau A ∈ Blueprint12.E A 2 := hDleE 2 htD2
  have htD4 : Blueprint12.tau A ∈ Blueprint12.D A 4 := hDmono 2 4 (by norm_num) htD2
  have httD4 : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 4 :=
    hDE' 2 2 4 _ _ (by norm_num) htD2 htE2
  have hqD3 : Blueprint12.q A ∈ Blueprint12.D A 3 := by
    show Matrix.mulVec A (Blueprint12.tau A) ∈ Blueprint12.D A 3
    exact hAD' 2 3 (Blueprint12.tau A) (by norm_num) htD2
  have hqD4 : Blueprint12.q A ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) hqD3
  have hAqD4 : Matrix.mulVec A (Blueprint12.q A) ∈ Blueprint12.D A 4 :=
    hAD' 3 4 (Blueprint12.q A) (by norm_num) hqD3
  have hcE1 : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    first
      | exact nodes_mem_E1 A
      | (have h1 := hcE 1 1 (le_refl 1); rw [pow_one] at h1; exact h1)
      | (have h1 := hcE 1 1 (le_refl 1); simpa using h1)
  have hqcD4 : Blueprint12.q A * Spec12.nodes A ∈ Blueprint12.D A 4 :=
    hDE' 3 1 4 _ _ (by norm_num) hqD3 hcE1
  have hd4D4 : Blueprint12.d A 4 ∈ Blueprint12.D A 4 := hdD 4 (by norm_num)
  -- Corollary 3.8
  have hrows4 : Blueprint12.RowsDistinct A 4 := by
    have h5 := hK.rows
    unfold Blueprint12.RowsDistinct at h5 ⊢
    obtain ⟨h1, h2⟩ := h5
    exact ⟨by omega, fun i j hi hj hij => h2 i j (by omega) (by omega) hij⟩
  have hdet := (h38 s A hK.expl hK.c2).1 hrows4 hK.dimD4
  have hdet' : ∀ w : Fin s → ℝ, w ∈ Blueprint12.D A 4 → w i2 = 0 → w i3 = 0 → w i4 = 0 →
      ∀ i : Fin s, w i = 0 := by
    intro w hw h2 h3 h4' i
    have hw0 : w = 0 := by
      apply hdet w hw
      intro k
      refine ⟨fun hk => ?_, fun hk => ?_, fun hk => ?_⟩
      · have hk' : k = i2 := Fin.ext (hk.trans L.h2.symm)
        rw [hk']
        exact h2
      · have hk' : k = i3 := Fin.ext (hk.trans L.h3.symm)
        rw [hk']
        exact h3
      · have hk' : k = i4 := Fin.ext (hk.trans L.h4.symm)
        rw [hk']
        exact h4'
    have hi : w i = (0 : Fin s → ℝ) i := congrFun hw0 i
    exact hi
  -- tau squared
  have hsq : ∀ i : Fin s, Blueprint12.tau A i * Blueprint12.tau A i =
      Blueprint12.tau A i2 * Blueprint12.tau A i := by
    obtain ⟨w, hwdef⟩ : ∃ w : Fin s → ℝ, w = Blueprint12.tau A * Blueprint12.tau A -
        Blueprint12.tau A i2 • Blueprint12.tau A := ⟨_, rfl⟩
    have hwi : ∀ i : Fin s, w i = Blueprint12.tau A i * Blueprint12.tau A i -
        Blueprint12.tau A i2 * Blueprint12.tau A i := fun i => congrFun hwdef i
    have hw : w ∈ Blueprint12.D A 4 := by
      rw [hwdef]
      first
        | exact (Blueprint12.D A 4).sub_mem httD4 ((Blueprint12.D A 4).smul_mem _ htD4)
        | exact sub_mem httD4 (Submodule.smul_mem _ _ htD4)
    have h2 : w i2 = 0 := by
      linear_combination hwi i2
    have h3 : w i3 = 0 := by
      linear_combination hwi i3 + (Blueprint12.tau A i3 - Blueprint12.tau A i2) * ht3
    have h4' : w i4 = 0 := by
      linear_combination hwi i4 + (Blueprint12.tau A i4 - Blueprint12.tau A i2) * ht4
    intro i
    have h := hdet' w hw h2 h3 h4' i
    linear_combination h - hwi i
  have htau_one : ∀ i : Fin s,
      Blueprint12.tau A i = Blueprint12.tau A i2 * Blueprint12.oneT A i := by
    intro i
    by_cases hi : i ∈ Blueprint12.T A
    · have hne : Blueprint12.tau A i ≠ 0 := hi
      have h1 : Blueprint12.oneT A i = 1 := by
        unfold Blueprint12.oneT
        first
          | exact Set.indicator_of_mem hi _
          | simp [Set.indicator, hi]
      have h2 : Blueprint12.tau A i = Blueprint12.tau A i2 := by
        have h5 : (Blueprint12.tau A i - Blueprint12.tau A i2) * Blueprint12.tau A i = 0 := by
          linear_combination hsq i
        rcases mul_eq_zero.mp h5 with h6 | h6
        · linear_combination h6
        · exact absurd h6 hne
      rw [h1]
      linear_combination h2
    · have h0 : Blueprint12.tau A i = 0 := by
        by_contra hne
        exact hi hne
      have h1 : Blueprint12.oneT A i = 0 := by
        unfold Blueprint12.oneT
        first
          | exact Set.indicator_of_notMem hi _
          | exact Set.indicator_of_not_mem hi _
          | simp [Set.indicator, hi]
      rw [h1]
      linear_combination h0
  have hq_eta : ∀ i : Fin s,
      Blueprint12.q A i = Blueprint12.tau A i2 * Blueprint12.eta A i := by
    intro i
    show Matrix.mulVec A (Blueprint12.tau A) i =
      Blueprint12.tau A i2 * Matrix.mulVec A (Blueprint12.oneT A) i
    exact mulVec_scal A (Blueprint12.tau A i2) (Blueprint12.tau A) (Blueprint12.oneT A)
      htau_one i
  -- the scalar identities
  have hk : (3 * u - 2 * v) / u * u = 3 * u - 2 * v := div_mul_self_eq _ u hu0
  have hK2 : (u ^ 2 - 2 * a ^ 2) / a * a = u ^ 2 - 2 * a ^ 2 := div_mul_self_eq _ a ha0
  have hK3 : (v - u) / a * a = v - u := div_mul_self_eq _ a ha0
  have hkR4 : (v - u) * r = (3 * u - 2 * v) / u * (σ * p) :=
    key_R4 a u v p r σ _ ha0 hu0 hk hp2 hσu hra
  have hkD3 : p * a ^ 3 - u ^ 4 / 4 =
      (u ^ 2 - 2 * a ^ 2) / a * (p * (-(1 / 2) * a ^ 2)) :=
    key_D3 a u p _ hK2 hp2
  have hkD4 : r * a ^ 3 + σ * u ^ 3 - v ^ 4 / 4 =
      ((u ^ 2 - 2 * a ^ 2) / a * r + (v - u) / a * (σ * p)) * (-(1 / 2) * a ^ 2) :=
    key_D4 a u v p r σ _ _ hK2 hK3 hp2 hσu hra
  -- the values of d_4 at the first stages
  obtain ⟨hd42, hd43, hd44⟩ := hdk 4 (by norm_num)
  have hd42' : Blueprint12.d A 4 i2 = -(a ^ 4 / 4) := by
    first
      | exact hd42
      | (rw [hd42]; norm_num)
      | (simpa using hd42)
  have hd43' : Blueprint12.d A 4 i3 = p * a ^ 3 - u ^ 4 / 4 := by
    first
      | exact hd43
      | (rw [hd43]; norm_num)
      | (simpa using hd43)
  have hd44' : Blueprint12.d A 4 i4 = r * a ^ 3 + σ * u ^ 3 - v ^ 4 / 4 := by
    first
      | exact hd44
      | (rw [hd44]; norm_num)
      | (simpa using hd44)
  -- (R4)
  have hR4 : ∀ i : Fin s, (Spec12.nodes A i - u) * Blueprint12.q A i =
      (3 * u - 2 * v) / u * Matrix.mulVec A (Blueprint12.q A) i := by
    obtain ⟨w, hwdef⟩ : ∃ w : Fin s → ℝ, w = Blueprint12.q A * Spec12.nodes A -
        u • Blueprint12.q A -
        ((3 * u - 2 * v) / u) • Matrix.mulVec A (Blueprint12.q A) := ⟨_, rfl⟩
    have hwi : ∀ i : Fin s, w i = Blueprint12.q A i * Spec12.nodes A i -
        u * Blueprint12.q A i -
        (3 * u - 2 * v) / u * Matrix.mulVec A (Blueprint12.q A) i :=
      fun i => congrFun hwdef i
    have hw : w ∈ Blueprint12.D A 4 := by
      rw [hwdef]
      first
        | exact (Blueprint12.D A 4).sub_mem
            ((Blueprint12.D A 4).sub_mem hqcD4 ((Blueprint12.D A 4).smul_mem _ hqD4))
            ((Blueprint12.D A 4).smul_mem _ hAqD4)
        | exact sub_mem (sub_mem hqcD4 (Submodule.smul_mem _ _ hqD4))
            (Submodule.smul_mem _ _ hAqD4)
    have h2 : w i2 = 0 := by
      linear_combination hwi i2 + (Spec12.nodes A i2 - u) * hq2 -
        (3 * u - 2 * v) / u * hAq2
    have h3 : w i3 = 0 := by
      linear_combination hwi i3 - Blueprint12.q A i3 * L.hu -
        (3 * u - 2 * v) / u * hAq3
    have h4' : w i4 = 0 := by
      linear_combination hwi i4 - Blueprint12.q A i4 * L.hv + (v - u) * hq4 -
        (3 * u - 2 * v) / u * hAq4 + (v - u) * σ * ht3 -
        (3 * u - 2 * v) / u * σ * hq3 + Blueprint12.tau A i2 * hkR4
    intro i
    have h := hdet' w hw h2 h3 h4' i
    linear_combination h - hwi i
  -- (D4)
  have hD4 : ∀ i : Fin s, Blueprint12.d A 4 i = 1 / 2 * a ^ 2 * Blueprint12.tau A i +
      (u ^ 2 - 2 * a ^ 2) / a * Blueprint12.q A i +
      (v - u) / a * Matrix.mulVec A (Blueprint12.q A) i := by
    obtain ⟨w, hwdef⟩ : ∃ w : Fin s → ℝ, w = Blueprint12.d A 4 -
        (1 / 2 * a ^ 2) • Blueprint12.tau A -
        ((u ^ 2 - 2 * a ^ 2) / a) • Blueprint12.q A -
        ((v - u) / a) • Matrix.mulVec A (Blueprint12.q A) := ⟨_, rfl⟩
    have hwi : ∀ i : Fin s, w i = Blueprint12.d A 4 i -
        1 / 2 * a ^ 2 * Blueprint12.tau A i -
        (u ^ 2 - 2 * a ^ 2) / a * Blueprint12.q A i -
        (v - u) / a * Matrix.mulVec A (Blueprint12.q A) i :=
      fun i => congrFun hwdef i
    have hw : w ∈ Blueprint12.D A 4 := by
      rw [hwdef]
      first
        | exact (Blueprint12.D A 4).sub_mem
            ((Blueprint12.D A 4).sub_mem
              ((Blueprint12.D A 4).sub_mem hd4D4 ((Blueprint12.D A 4).smul_mem _ htD4))
              ((Blueprint12.D A 4).smul_mem _ hqD4))
            ((Blueprint12.D A 4).smul_mem _ hAqD4)
        | exact sub_mem
            (sub_mem (sub_mem hd4D4 (Submodule.smul_mem _ _ htD4))
              (Submodule.smul_mem _ _ hqD4))
            (Submodule.smul_mem _ _ hAqD4)
    have h2 : w i2 = 0 := by
      linear_combination hwi i2 + hd42' - (1 / 2 * a ^ 2) * htau2 -
        (u ^ 2 - 2 * a ^ 2) / a * hq2 - (v - u) / a * hAq2
    have h3 : w i3 = 0 := by
      linear_combination hwi i3 + hd43' - (1 / 2 * a ^ 2) * ht3 -
        (u ^ 2 - 2 * a ^ 2) / a * hq3 - (v - u) / a * hAq3 -
        (u ^ 2 - 2 * a ^ 2) / a * p * htau2 + hkD3
    have h4' : w i4 = 0 := by
      linear_combination hwi i4 + hd44' - (1 / 2 * a ^ 2) * ht4 -
        (u ^ 2 - 2 * a ^ 2) / a * hq4 - (v - u) / a * hAq4 -
        (u ^ 2 - 2 * a ^ 2) / a * σ * ht3 - (v - u) / a * σ * hq3 -
        ((u ^ 2 - 2 * a ^ 2) / a * r + (v - u) / a * (σ * p)) * htau2 + hkD4
    intro i
    have h := hdet' w hw h2 h3 h4' i
    linear_combination h - hwi i
  -- assemble
  refine ⟨⟨hp, hu0, hσ_eq, hr_eq, hv0, hvu⟩, ⟨htau_one, ?_⟩,
    fun i => ⟨hR3 i, hR4 i, hD4 i⟩⟩
  intro Y hY
  have hYi : ∀ i : Fin s, Y i = a * Blueprint12.eta A i := fun i => congrFun hY i
  have hY2 : Y i2 = 0 := by
    have h5 : a * Y i2 = a * 0 := by
      linear_combination a * hYi i2 - 2 * hq2 + 2 * hq_eta i2 +
        2 * Blueprint12.eta A i2 * htau2
    exact cancel_left_real ha0 h5
  have hY3 : Y i3 = 1 / 2 * u ^ 2 := by
    have h5 : a * Y i3 = a * (1 / 2 * u ^ 2) := by
      linear_combination a * hYi i3 - 2 * hq3 + 2 * hq_eta i3 +
        (2 * Blueprint12.eta A i3 - 2 * p) * htau2 + a / 2 * hp2
    exact cancel_left_real ha0 h5
  have hY4 : Y i4 = r * a := by
    have h5 : a * Y i4 = a * (r * a) := by
      linear_combination a * hYi i4 - 2 * hq4 + 2 * hq_eta i4 +
        (2 * Blueprint12.eta A i4 - 2 * r) * htau2 - 2 * σ * ht3
    exact cancel_left_real ha0 h5
  refine ⟨?_, hY2, hY3, ?_⟩
  · intro i
    linear_combination hq_eta i + Blueprint12.eta A i * htau2 + 1 / 2 * a * hYi i
  · rw [hY4, eq_div_iff h2u]
    linear_combination hra
-- END of the proposed text

end T12_6_8
