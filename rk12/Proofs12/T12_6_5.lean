/-
Task T12-6.5 (track 12): shape (beta) is impossible
Claim: Blueprint12.C6_5   using T12-6.2, T12-6.4, T12-2.3, T12-3.8, T12-6.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_6_5

-- BEGIN of the proposed text
theorem fin_le {s : ℕ} (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : i ≤ j := by
  first
    | exact h
    | exact Fin.le_def.mpr h
    | omega

theorem memT {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : Blueprint12.tau A i ≠ 0) : i ∈ Blueprint12.T A := h

theorem exists_mul_eq (x y : ℝ) (hx : x ≠ 0) : ∃ c : ℝ, c * x = y := by
  refine ⟨y / x, ?_⟩
  first
    | exact div_mul_cancel₀ y hx
    | (field_simp; done)
    | (field_simp; ring)

theorem ncard3 (x y z : ℝ) : ({x, y, z} : Set ℝ).ncard ≤ 3 := by
  have h1 : ({x, y, z} : Set ℝ).ncard ≤ ({y, z} : Set ℝ).ncard + 1 :=
    Set.ncard_insert_le x _
  have h2 : ({y, z} : Set ℝ).ncard ≤ ({z} : Set ℝ).ncard + 1 :=
    Set.ncard_insert_le y _
  have h3 : ({z} : Set ℝ).ncard = 1 := Set.ncard_singleton z
  omega

theorem y_apply {s : ℕ} (f c : Fin s → ℝ) (a : ℝ) (i : Fin s) :
    (f * (c ^ 1 - a • c ^ 0)) i = f i * (c i - a) := by
  first
    | (simp only [Pi.mul_apply, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, Pi.one_apply,
        smul_eq_mul, pow_one, pow_zero, mul_one]; done)
    | (simp; done)
    | (show f i * (c i ^ 1 - a * c i ^ 0) = f i * (c i - a); ring)

theorem e4_apply {s : ℕ} (t q : Fin s → ℝ) (x y : ℝ) (i : Fin s) :
    (t * t + x • t + y • q) i = t i * t i + x * t i + y * q i := by
  first
    | rfl
    | (simp only [Pi.add_apply, Pi.mul_apply, Pi.smul_apply, smul_eq_mul]; done)
    | (simp; done)

theorem tri {s : ℕ} (D : Submodule ℝ (Fin s → ℝ)) (i2 i3 i4 : Fin s)
    (hdet : ∀ v : Fin s → ℝ, v ∈ D → v i2 = 0 → v i3 = 0 → v i4 = 0 → v = 0)
    (e2 e3 e4 : Fin s → ℝ) (h2 : e2 ∈ D) (h3 : e3 ∈ D) (h4 : e4 ∈ D)
    (h22 : e2 i2 ≠ 0) (h32 : e3 i2 = 0) (h33 : e3 i3 ≠ 0)
    (h42 : e4 i2 = 0) (h43 : e4 i3 = 0) (h44 : e4 i4 ≠ 0)
    (w : Fin s → ℝ) (hw : w ∈ D) (i : Fin s)
    (z2 : e2 i = 0) (z3 : e3 i = 0) (z4 : e4 i = 0) : w i = 0 := by
  obtain ⟨c1, hc1⟩ : ∃ c1 : ℝ, c1 * e2 i2 = w i2 := exists_mul_eq _ _ h22
  obtain ⟨c2, hc2⟩ : ∃ c2 : ℝ, c2 * e3 i3 = w i3 - c1 * e2 i3 := exists_mul_eq _ _ h33
  obtain ⟨c3, hc3⟩ : ∃ c3 : ℝ, c3 * e4 i4 = w i4 - c1 * e2 i4 - c2 * e3 i4 :=
    exists_mul_eq _ _ h44
  have hmem : w - c1 • e2 - c2 • e3 - c3 • e4 ∈ D :=
    Submodule.sub_mem _
      (Submodule.sub_mem _ (Submodule.sub_mem _ hw (Submodule.smul_mem _ c1 h2))
        (Submodule.smul_mem _ c2 h3))
      (Submodule.smul_mem _ c3 h4)
  have ev : ∀ j : Fin s, (w - c1 • e2 - c2 • e3 - c3 • e4) j
      = w j - c1 * e2 j - c2 * e3 j - c3 * e4 j := by
    intro j
    first
      | rfl
      | (simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; done)
      | (simp; done)
  have hv2 : (w - c1 • e2 - c2 • e3 - c3 • e4) i2 = 0 :=
    (ev i2).trans (by linear_combination (-1 : ℝ) * hc1 - c2 * h32 - c3 * h42)
  have hv3 : (w - c1 • e2 - c2 • e3 - c3 • e4) i3 = 0 :=
    (ev i3).trans (by linear_combination (-1 : ℝ) * hc2 - c3 * h43)
  have hv4 : (w - c1 • e2 - c2 • e3 - c3 • e4) i4 = 0 :=
    (ev i4).trans (by linear_combination (-1 : ℝ) * hc3)
  have hz : w - c1 • e2 - c2 • e3 - c3 • e4 = 0 := hdet _ hmem hv2 hv3 hv4
  have hzi : w i - c1 * e2 i - c2 * e3 i - c3 * e4 i = 0 := by
    first
      | exact (ev i).symm.trans (congrFun hz i)
      | (rw [← ev i, hz]; rfl)
      | (rw [← ev i, hz]; simp)
  linear_combination hzi + c1 * z2 + c2 * z3 + c3 * z4

theorem vanish {s : ℕ} (D : Submodule ℝ (Fin s → ℝ)) (i2 i3 i4 : Fin s)
    (hdet : ∀ v : Fin s → ℝ, v ∈ D → v i2 = 0 → v i3 = 0 → v i4 = 0 → v = 0)
    (t q : Fin s → ℝ) (x y : ℝ)
    (ht : t ∈ D) (hq : q ∈ D) (he : t * t + x • t + y • q ∈ D)
    (ht2 : t i2 ≠ 0) (hq2 : q i2 = 0) (hq3 : q i3 ≠ 0)
    (he2 : t i2 * t i2 + x * t i2 + y * q i2 = 0)
    (he3 : t i3 * t i3 + x * t i3 + y * q i3 = 0)
    (he4 : t i4 * t i4 + x * t i4 + y * q i4 ≠ 0)
    (w : Fin s → ℝ) (hw : w ∈ D) (i : Fin s) (hti : t i = 0) (hqi : q i = 0) :
    w i = 0 := by
  have g2 : (t * t + x • t + y • q) i2 = 0 := (e4_apply t q x y i2).trans he2
  have g3 : (t * t + x • t + y • q) i3 = 0 := (e4_apply t q x y i3).trans he3
  have g4 : (t * t + x • t + y • q) i4 ≠ 0 :=
    fun h => he4 ((e4_apply t q x y i4).symm.trans h)
  have gi : (t * t + x • t + y • q) i = 0 :=
    (e4_apply t q x y i).trans (by linear_combination (t i + x) * hti + y * hqi)
  exact tri D i2 i3 i4 hdet t q (t * t + x • t + y • q) ht hq he ht2 hq2 hq3 g2 g3 g4
    w hw i hti hqi gi

theorem row_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i k i1 : Fin s)
    (hn : Spec12.nodes A i = Spec12.nodes A k)
    (h : ∀ j : Fin s, j ≠ i1 → A i j = A k j) : A i = A k := by
  have hn' : ∑ j : Fin s, A i j = ∑ j : Fin s, A k j := hn
  have hsum : ∑ j : Fin s, (A i j - A k j) = A i i1 - A k i1 := by
    apply Finset.sum_eq_single i1
    · intro j _ hj
      show A i j - A k j = 0
      rw [h j hj, sub_self]
    · intro hni
      exact absurd (Finset.mem_univ i1) hni
  have h0 : ∑ j : Fin s, (A i j - A k j) = 0 := by
    first
      | (rw [Finset.sum_sub_distrib, hn', sub_self]; done)
      | (simp [Finset.sum_sub_distrib, hn']; done)
  have h1 : A i i1 = A k i1 := sub_eq_zero.mp (hsum.symm.trans h0)
  funext j
  by_cases hj : j = i1
  · rw [hj]; exact h1
  · exact h j hj

theorem row_eq3 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i k i1 i2 i3 : Fin s)
    (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2)
    (hn : Spec12.nodes A i = Spec12.nodes A k)
    (e2 : A i i2 = A k i2) (e3 : A i i3 = A k i3)
    (e4 : ∀ j : Fin s, 3 ≤ (j : ℕ) → A i j = A k j) : A i = A k := by
  refine row_eq A i k i1 hn ?_
  intro j hj
  have hj0 : (j : ℕ) ≠ 0 := fun h => hj (Fin.ext (h.trans h1.symm))
  by_cases c1 : (j : ℕ) = 1
  · have hji : j = i2 := Fin.ext (c1.trans h2.symm)
    rw [hji]; exact e2
  · by_cases c2 : (j : ℕ) = 2
    · have hji : j = i3 := Fin.ext (c2.trans h3.symm)
      rw [hji]; exact e3
    · exact e4 j (by omega)

theorem row4_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (hexp : ∀ i j : Fin s, i ≤ j → A i j = 0)
    (i1 i2 i3 i4 k : Fin s)
    (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3)
    (hk : (k : ℕ) ≤ 3)
    (hn : Spec12.nodes A i4 = Spec12.nodes A k)
    (e2 : A i4 i2 = A k i2) (e3 : A i4 i3 = A k i3) : A i4 = A k := by
  refine row_eq3 A i4 k i1 i2 i3 h1 h2 h3 hn e2 e3 ?_
  intro j hj
  have ha : A i4 j = 0 := hexp i4 j (fin_le i4 j (by omega))
  have hb : A k j = 0 := hexp k j (fin_le k j (by omega))
  rw [ha, hb]

theorem node1 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (hexp : ∀ i j : Fin s, i ≤ j → A i j = 0) (i1 : Fin s) (h1 : (i1 : ℕ) = 0) :
    Spec12.nodes A i1 = 0 := by
  have h : ∑ j : Fin s, A i1 j = 0 :=
    Finset.sum_eq_zero (fun j _ => hexp i1 j (fin_le i1 j (by omega)))
  exact h

theorem alg (a u v p r sg t3 t4 : ℝ) (ha0 : a ≠ 0) (hsg : sg = 0)
    (h41 : v = 0 → r = 0 → False) (h42 : v = a → r = 0 → False)
    (h43 : v = u → r = p → False)
    (hT3 : t3 ≠ 0 → u = a) (hT4 : t4 ≠ 0 → v = a)
    (ht3 : t3 = p * a - 1 / 2 * u ^ 2)
    (ht4 : t4 = r * a + sg * u - 1 / 2 * v ^ 2)
    (hcT : t3 ≠ 0 → 2 * sg * a * p = v ^ 2 * (v - a))
    (hcN : t3 = 0 → 2 * a * r * (u - a) + sg * u * (3 * u - 2 * a) = v ^ 2 * (v - a)) :
    u = a ∧ v = a := by
  by_cases h3 : t3 = 0
  · have e1 := hcN h3
    have pa : p * a = 1 / 2 * u ^ 2 := by linear_combination h3 - ht3
    by_cases h4 : t4 = 0
    · exfalso
      have ra : r * a = 1 / 2 * v ^ 2 := by linear_combination h4 - ht4 - u * hsg
      have key : v * v * (u - v) = 0 := by
        linear_combination e1 - u * (3 * u - 2 * a) * hsg - 2 * (u - a) * ra
      rcases mul_eq_zero.mp key with hvv | huv
      · have hv0 : v = 0 := by
          rcases mul_eq_zero.mp hvv with h | h <;> exact h
        have hra0 : r * a = 0 := by linear_combination ra + (1 / 2 : ℝ) * v * hv0
        exact h41 hv0 ((mul_eq_zero.mp hra0).resolve_right ha0)
      · have hvu : v = u := by linarith
        have hrp : (r - p) * a = 0 := by
          linear_combination ra - pa + (1 / 2 : ℝ) * (v + u) * hvu
        exact h43 hvu (sub_eq_zero.mp ((mul_eq_zero.mp hrp).resolve_right ha0))
    · have hva' : v = a := hT4 h4
      have key : a * (r * (u - a)) = 0 := by
        linear_combination (1 / 2 : ℝ) * e1 - (1 / 2 : ℝ) * u * (3 * u - 2 * a) * hsg
          + (1 / 2 : ℝ) * v ^ 2 * hva'
      rcases mul_eq_zero.mp key with h | h
      · exact absurd h ha0
      · rcases mul_eq_zero.mp h with hr | hu
        · exact (h42 hva' hr).elim
        · exact ⟨by linarith, hva'⟩
  · have hua' : u = a := hT3 h3
    have e1 := hcT h3
    have key : v * v * (v - a) = 0 := by linear_combination 2 * a * p * hsg - e1
    rcases mul_eq_zero.mp key with hvv | hvz
    · exfalso
      have hv0 : v = 0 := by
        rcases mul_eq_zero.mp hvv with h | h <;> exact h
      by_cases h4 : t4 = 0
      · have hra0 : r * a = 0 := by
          linear_combination h4 - ht4 - u * hsg + (1 / 2 : ℝ) * v * hv0
        exact h41 hv0 ((mul_eq_zero.mp hra0).resolve_right ha0)
      · have hva' : v = a := hT4 h4
        exact ha0 (by linarith)
    · exact ⟨hua', by linarith⟩

theorem vals (a u v p r sg t2 t3 t4 q2 q3 q4 : ℝ) (ha0 : a ≠ 0) (hp0 : p ≠ 0)
    (hr0 : r ≠ 0) (hrp : r ≠ p) (hsg : sg = 0) (hua : u = a) (hva : v = a)
    (ht2 : t2 = -(1 / 2) * a ^ 2)
    (ht3 : t3 = p * a - 1 / 2 * u ^ 2)
    (ht4 : t4 = r * a + sg * u - 1 / 2 * v ^ 2)
    (hq2 : q2 = 0) (hq3 : q3 = p * t2) (hq4 : q4 = r * t2 + sg * t3) :
    t2 ≠ 0 ∧ q3 ≠ 0 ∧
      t2 * t2 + a ^ 2 / 2 * t2 + (2 * p - a) * q2 = 0 ∧
      t3 * t3 + a ^ 2 / 2 * t3 + (2 * p - a) * q3 = 0 ∧
      t4 * t4 + a ^ 2 / 2 * t4 + (2 * p - a) * q4 ≠ 0 := by
  have ha2 : a ^ 2 ≠ 0 := pow_ne_zero 2 ha0
  have ht2ne : t2 ≠ 0 := by
    intro h
    apply ha2
    linear_combination (-2 : ℝ) * h + 2 * ht2
  have ht3' : t3 = p * a - 1 / 2 * a ^ 2 := by
    linear_combination ht3 - (1 / 2 : ℝ) * (u + a) * hua
  have ht4' : t4 = r * a - 1 / 2 * a ^ 2 := by
    linear_combination ht4 + u * hsg - (1 / 2 : ℝ) * (v + a) * hva
  have hq4' : q4 = r * t2 := by
    linear_combination hq4 + t3 * hsg
  refine ⟨ht2ne, ?_, ?_, ?_, ?_⟩
  · rw [hq3]; exact mul_ne_zero hp0 ht2ne
  · rw [hq2, ht2]; ring
  · rw [ht3', hq3, ht2]; ring
  · have e : t4 * t4 + a ^ 2 / 2 * t4 + (2 * p - a) * q4 = a ^ 2 * (r * (r - p)) := by
      rw [ht4', hq4', ht2]; ring
    rw [e]
    exact mul_ne_zero ha2 (mul_ne_zero hr0 (sub_ne_zero.mpr hrp))

theorem core (h64 : Blueprint12.C6_4) (h23 : Blueprint12.C2_3) (h38 : Blueprint12.C3_8)
    (h63 : Blueprint12.C6_3) (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ)
    (hK : Blueprint12.K1Setting A) (hβ : Blueprint12.ShapeBeta A) : False := by
  unfold Blueprint12.ShapeBeta at hβ
  obtain ⟨i3, i4, h3, h4, hσ0⟩ := hβ
  have hexp : ∀ i j : Fin s, i ≤ j → A i j = 0 := hK.expl
  have hrows := hK.rows
  unfold Blueprint12.RowsDistinct at hrows
  obtain ⟨h5, hrd⟩ := hrows
  obtain ⟨i1, h1⟩ : ∃ i1 : Fin s, (i1 : ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
  obtain ⟨i2, h2⟩ : ∃ i2 : Fin s, (i2 : ℕ) = 1 := ⟨⟨1, by omega⟩, rfl⟩
  obtain ⟨a, ha⟩ : ∃ a : ℝ, a = Spec12.nodes A i2 := ⟨_, rfl⟩
  obtain ⟨u, hu⟩ : ∃ u : ℝ, u = Spec12.nodes A i3 := ⟨_, rfl⟩
  obtain ⟨v, hv⟩ : ∃ v : ℝ, v = Spec12.nodes A i4 := ⟨_, rfl⟩
  obtain ⟨p, hp⟩ : ∃ p : ℝ, p = A i3 i2 := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ r : ℝ, r = A i4 i2 := ⟨_, rfl⟩
  obtain ⟨sg, hs⟩ : ∃ sg : ℝ, sg = A i4 i3 := ⟨_, rfl⟩
  have hsg : sg = 0 := hs.trans hσ0
  have hL : Blueprint12.Letters A i2 i3 i4 a u v p r sg :=
    ⟨h2, h3, h4, ha, hu, hv, hp, hr, hs⟩
  obtain ⟨⟨hp0, _⟩, _, ⟨hcT, hcN⟩, _, ⟨ha0, _, hTa⟩,
    ⟨ht2, ht3, ht4, hq2, hq3, hq4, _, _, _, _⟩, _, _⟩ :=
    h64 s A hK i2 i3 i4 a u v p r sg hL
  have hn1 : Spec12.nodes A i1 = 0 := node1 A hexp i1 h1
  have hne : ∀ k : Fin s, (k : ℕ) < 3 → A i4 ≠ A k := by
    intro k hk
    refine hrd i4 k (by omega) (by omega) ?_
    intro h
    have h' : (i4 : ℕ) = (k : ℕ) := congrArg Fin.val h
    omega
  have h41 : v = 0 → r = 0 → False := by
    intro hv0 hr0
    refine hne i1 (by omega) ?_
    refine row4_eq A hexp i1 i2 i3 i4 i1 h1 h2 h3 h4 (by omega) ?_ ?_ ?_
    · rw [← hv, hv0, hn1]
    · rw [← hr, hr0, hexp i1 i2 (fin_le i1 i2 (by omega))]
    · rw [hσ0, hexp i1 i3 (fin_le i1 i3 (by omega))]
  have h42 : v = a → r = 0 → False := by
    intro hva0 hr0
    refine hne i2 (by omega) ?_
    refine row4_eq A hexp i1 i2 i3 i4 i2 h1 h2 h3 h4 (by omega) ?_ ?_ ?_
    · rw [← hv, ← ha]; exact hva0
    · rw [← hr, hr0, hexp i2 i2 (fin_le i2 i2 (le_refl _))]
    · rw [hσ0, hexp i2 i3 (fin_le i2 i3 (by omega))]
  have h43 : v = u → r = p → False := by
    intro hvu hrp0
    refine hne i3 (by omega) ?_
    refine row4_eq A hexp i1 i2 i3 i4 i3 h1 h2 h3 h4 (by omega) ?_ ?_ ?_
    · rw [← hv, ← hu]; exact hvu
    · rw [← hr, ← hp]; exact hrp0
    · rw [hσ0, hexp i3 i3 (fin_le i3 i3 (le_refl _))]
  obtain ⟨hua, hva⟩ := alg a u v p r sg (Blueprint12.tau A i3) (Blueprint12.tau A i4)
    ha0 hsg h41 h42 h43
    (fun h => hu.trans (hTa i3 (memT A i3 h)))
    (fun h => hv.trans (hTa i4 (memT A i4 h)))
    ht3 ht4 (fun h => hcT (memT A i3 h)) hcN
  have hr0 : r ≠ 0 := fun h => h42 hva h
  have hrp : r ≠ p := fun h => h43 (hva.trans hua.symm) h
  obtain ⟨ht2ne, hq3ne, he42, he43, he44⟩ :=
    vals a u v p r sg (Blueprint12.tau A i2) (Blueprint12.tau A i3) (Blueprint12.tau A i4)
      (Blueprint12.q A i2) (Blueprint12.q A i3) (Blueprint12.q A i4)
      ha0 hp0 hr0 hrp hsg hua hva ht2 ht3 ht4 hq2 hq3 hq4
  obtain ⟨_, ⟨_, _, hDE, hAD, _⟩, _, ⟨_, _, hD2, _⟩, ⟨_, hDmono, hpow, _, hDleE⟩⟩ :=
    h23 s A
  have hτ2 : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.subset_span (Set.mem_singleton _)
  have hq3m : Blueprint12.q A ∈ Blueprint12.D A 3 := hAD 2 (Blueprint12.tau A) hτ2
  have hτ4 : Blueprint12.tau A ∈ Blueprint12.D A 4 := hDmono 2 4 (by norm_num) hτ2
  have hq4m : Blueprint12.q A ∈ Blueprint12.D A 4 := hDmono 3 4 (by norm_num) hq3m
  have hττ : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 4 :=
    hDE 2 2 (Blueprint12.tau A) (Blueprint12.tau A) hτ2 (hDleE 2 hτ2)
  have hE : Spec12.nodes A ^ 1 - a • Spec12.nodes A ^ 0 ∈ Blueprint12.E A 1 :=
    Submodule.sub_mem _ (hpow 1 1 (le_refl 1))
      (Submodule.smul_mem _ a (hpow 1 0 (Nat.zero_le 1)))
  have hy : Blueprint12.q A * (Spec12.nodes A ^ 1 - a • Spec12.nodes A ^ 0)
      ∈ Blueprint12.D A 4 :=
    hDE 3 1 (Blueprint12.q A) (Spec12.nodes A ^ 1 - a • Spec12.nodes A ^ 0) hq3m hE
  have he4m : Blueprint12.tau A * Blueprint12.tau A + (a ^ 2 / 2) • Blueprint12.tau A
      + (2 * p - a) • Blueprint12.q A ∈ Blueprint12.D A 4 :=
    Submodule.add_mem _ (Submodule.add_mem _ hττ (Submodule.smul_mem _ _ hτ4))
      (Submodule.smul_mem _ _ hq4m)
  have hr4 : Blueprint12.RowsDistinct A 4 := by
    unfold Blueprint12.RowsDistinct
    exact ⟨by omega, fun i j hi hj hij => hrd i j (by omega) (by omega) hij⟩
  have hdet : ∀ w : Fin s → ℝ, w ∈ Blueprint12.D A 4 → w i2 = 0 → w i3 = 0 → w i4 = 0 →
      w = 0 := by
    intro w hw e2 e3 e4
    refine (h38 s A hK.expl hK.c2).1 hr4 hK.dimD4 w hw ?_
    intro i
    refine ⟨fun hi => ?_, fun hi => ?_, fun hi => ?_⟩
    · have hii : i = i2 := Fin.ext (hi.trans h2.symm)
      rw [hii]; exact e2
    · have hii : i = i3 := Fin.ext (hi.trans h3.symm)
      rw [hii]; exact e3
    · have hii : i = i4 := Fin.ext (hi.trans h4.symm)
      rw [hii]; exact e4
  have hy0 : Blueprint12.q A * (Spec12.nodes A ^ 1 - a • Spec12.nodes A ^ 0) = 0 := by
    refine hdet _ hy ?_ ?_ ?_
    · exact (y_apply (Blueprint12.q A) (Spec12.nodes A) a i2).trans
        (by linear_combination (Spec12.nodes A i2 - a) * hq2)
    · exact (y_apply (Blueprint12.q A) (Spec12.nodes A) a i3).trans
        (by linear_combination (-(Blueprint12.q A i3)) * hu + Blueprint12.q A i3 * hua)
    · exact (y_apply (Blueprint12.q A) (Spec12.nodes A) a i4).trans
        (by linear_combination (-(Blueprint12.q A i4)) * hv + Blueprint12.q A i4 * hva)
  have hvan : ∀ w : Fin s → ℝ, w ∈ Blueprint12.D A 4 → ∀ i : Fin s,
      Spec12.nodes A i ≠ a → Spec12.nodes A i ≠ 2 * a → w i = 0 := by
    intro w hw i hia _
    have hτi : Blueprint12.tau A i = 0 := by
      by_contra h
      exact hia (hTa i (memT A i h))
    have hqi : Blueprint12.q A i = 0 := by
      have h0 : Blueprint12.q A i * (Spec12.nodes A i - a) = 0 := by
        first
          | exact (y_apply (Blueprint12.q A) (Spec12.nodes A) a i).symm.trans
              (congrFun hy0 i)
          | (rw [← y_apply (Blueprint12.q A) (Spec12.nodes A) a i, hy0]; rfl)
          | (rw [← y_apply (Blueprint12.q A) (Spec12.nodes A) a i, hy0]; simp)
      rcases mul_eq_zero.mp h0 with h | h
      · exact h
      · exact absurd (sub_eq_zero.mp h) hia
    exact vanish (Blueprint12.D A 4) i2 i3 i4 hdet (Blueprint12.tau A) (Blueprint12.q A)
      (a ^ 2 / 2) (2 * p - a) hτ4 hq4m he4m ht2ne hq2 hq3ne he42 he43 he44 w hw i hτi hqi
  have hnodes := h63 s A hK.expl a ha0 hvan
  have hsub : Set.range (Spec12.nodes A) ⊆ ({0, a, 2 * a} : Set ℝ) := by
    rintro x ⟨i, rfl⟩
    rcases hnodes i with h | h | h
    · first
        | exact Set.mem_insert_iff.mpr (Or.inl h)
        | simp [h]
    · first
        | exact Set.mem_insert_of_mem _ (Set.mem_insert_iff.mpr (Or.inl h))
        | simp [h]
    · first
        | exact Set.mem_insert_of_mem _
            (Set.mem_insert_of_mem _ (Set.mem_singleton_iff.mpr h))
        | simp [h]
  have hfive := hK.five
  unfold Blueprint12.NodeValues at hfive
  have hle : (Set.range (Spec12.nodes A)).ncard ≤ ({0, a, 2 * a} : Set ℝ).ncard :=
    Set.ncard_le_ncard hsub (Set.toFinite _)
  have h3' : ({0, a, 2 * a} : Set ℝ).ncard ≤ 3 := ncard3 0 a (2 * a)
  exact absurd (le_trans hfive (le_trans hle h3')) (by norm_num)

theorem main : Blueprint12.C6_2 → Blueprint12.C6_4 → Blueprint12.C2_3 → Blueprint12.C3_8 → Blueprint12.C6_3 → Blueprint12.C6_5 := by
  intro _ h64 h23 h38 h63
  unfold Blueprint12.C6_5
  intro s A hK hβ
  exact core h64 h23 h38 h63 s A hK hβ
-- END of the proposed text

end T12_6_5
