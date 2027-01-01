/-
Task T12-6.10 (track 12): stage 5 in shape (alpha 3): twin or locked
Claim: Blueprint12.C6_10   using T12-6.4, T12-6.8, T12-6.9
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6

set_option autoImplicit false

namespace T12_6_10

-- BEGIN of the proposed text
set_option maxHeartbeats 1000000

lemma smul_app {s : ℕ} (a : ℝ) (f : Fin s → ℝ) (i : Fin s) : (a • f) i = a * f i := by
  first
    | rfl
    | simp [Pi.smul_apply, smul_eq_mul]

lemma smul_sub_mul_app {s : ℕ} (t : ℝ) (e c : Fin s → ℝ) (i : Fin s) :
    (t • (e - c * e)) i = t * (e i - c i * e i) := by
  first
    | rfl
    | simp [Pi.smul_apply, Pi.sub_apply, Pi.mul_apply, smul_eq_mul]

lemma eq_div_of {x b c : ℝ} (hc : c ≠ 0) (h : x * c = b) : x = b / c := by
  first
    | exact (eq_div_iff hc).mpr h
    | exact eq_div_of_mul_eq hc h
    | (rw [← h]; field_simp)

lemma mul_of_eq_div {x b c : ℝ} (hc : c ≠ 0) (h : x = b / c) : x * c = b := by
  first
    | exact (eq_div_iff hc).mp h
    | (rw [h]; field_simp)

lemma mv_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (g : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A g i = ∑ j : Fin s, A i j * g j := by
  first
    | rfl
    | simp [Matrix.mulVec, dotProduct]

lemma eta_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.eta A i = ∑ j : Fin s, A i j * Blueprint12.oneT A j := by
  first
    | rfl
    | exact mv_apply A (Blueprint12.oneT A) i
    | simp [Blueprint12.eta, Matrix.mulVec, dotProduct]

lemma mulVec_scale {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (a : ℝ) (Y g : Fin s → ℝ)
    (hY : ∀ j : Fin s, Y j = a * g j) (i : Fin s) :
    Matrix.mulVec A Y i = a * Matrix.mulVec A g i := by
  rw [mv_apply A Y i, mv_apply A g i, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [hY j]
  ring

lemma not_mem_T_of {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : Blueprint12.tau A i = 0) : i ∉ Blueprint12.T A := by
  intro hi
  have hi' : Blueprint12.tau A i ≠ 0 := by
    first
      | exact hi
      | simpa [Blueprint12.T] using hi
  exact hi' h

lemma tau_zero_of {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : i ∉ Blueprint12.T A) : Blueprint12.tau A i = 0 := by
  by_contra hne
  apply h
  first
    | exact hne
    | simpa [Blueprint12.T] using hne

lemma mem_T_ne {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : i ∈ Blueprint12.T A) : Blueprint12.tau A i ≠ 0 := by
  first
    | exact h
    | simpa [Blueprint12.T] using h

lemma eps_off {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : Blueprint12.tau A i = 0) : Blueprint12.eps A i = 1 := by
  have hn : i ∉ Blueprint12.T A := not_mem_T_of A i h
  have hm : i ∈ (Blueprint12.T A)ᶜ := by
    first
      | exact hn
      | exact (Set.mem_compl_iff _ _).mpr hn
      | simpa using hn
  first
    | (unfold Blueprint12.eps; exact Set.indicator_of_mem hm _)
    | simp [Blueprint12.eps, Set.indicator, hn]

lemma eps_in {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : i ∈ Blueprint12.T A) : Blueprint12.eps A i = 0 := by
  have hn : i ∉ (Blueprint12.T A)ᶜ := by
    intro hc
    have hc' : i ∉ Blueprint12.T A := by
      first
        | exact hc
        | exact (Set.mem_compl_iff _ _).mp hc
    exact hc' h
  first
    | (unfold Blueprint12.eps; exact Set.indicator_of_notMem hn _)
    | (unfold Blueprint12.eps; exact Set.indicator_of_not_mem hn _)
    | simp [Blueprint12.eps, Set.indicator, h]

lemma oneT_in {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : i ∈ Blueprint12.T A) : Blueprint12.oneT A i = 1 := by
  first
    | (unfold Blueprint12.oneT; exact Set.indicator_of_mem h _)
    | simp [Blueprint12.oneT, Set.indicator, h]

lemma oneT_out {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s)
    (h : i ∉ Blueprint12.T A) : Blueprint12.oneT A i = 0 := by
  first
    | (unfold Blueprint12.oneT; exact Set.indicator_of_notMem h _)
    | (unfold Blueprint12.oneT; exact Set.indicator_of_not_mem h _)
    | simp [Blueprint12.oneT, Set.indicator, h]

lemma expl_zero {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : A i j = 0 := by
  have hij : i ≤ j := by
    first
      | exact h
      | exact Fin.le_def.mpr h
      | omega
  exact hE i j hij

lemma sum_four {s : ℕ} (f : Fin s → ℝ) (i1 i2 i3 i4 : Fin s)
    (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3)
    (hf : ∀ j : Fin s, 4 ≤ (j : ℕ) → f j = 0) :
    ∑ j : Fin s, f j = f i1 + f i2 + f i3 + f i4 := by
  have h12 : i1 ≠ i2 := fun h => by have h' := congrArg Fin.val h; omega
  have h13 : i1 ≠ i3 := fun h => by have h' := congrArg Fin.val h; omega
  have h14 : i1 ≠ i4 := fun h => by have h' := congrArg Fin.val h; omega
  have h23 : i2 ≠ i3 := fun h => by have h' := congrArg Fin.val h; omega
  have h24 : i2 ≠ i4 := fun h => by have h' := congrArg Fin.val h; omega
  have h34 : i3 ≠ i4 := fun h => by have h' := congrArg Fin.val h; omega
  have hsub : ∑ j ∈ ({i1, i2, i3, i4} : Finset (Fin s)), f j = ∑ j : Fin s, f j := by
    refine Finset.sum_subset (Finset.subset_univ _) ?_
    intro j _ hj
    apply hf
    by_contra hlt
    apply hj
    have hcases : (j : ℕ) = 0 ∨ (j : ℕ) = 1 ∨ (j : ℕ) = 2 ∨ (j : ℕ) = 3 := by omega
    simp only [Finset.mem_insert, Finset.mem_singleton]
    rcases hcases with h | h | h | h
    · exact Or.inl (Fin.ext (by omega))
    · exact Or.inr (Or.inl (Fin.ext (by omega)))
    · exact Or.inr (Or.inr (Or.inl (Fin.ext (by omega))))
    · exact Or.inr (Or.inr (Or.inr (Fin.ext (by omega))))
  have e1 : i1 ∉ ({i2, i3, i4} : Finset (Fin s)) := by
    intro hmem
    simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with h | h | h
    · exact h12 h
    · exact h13 h
    · exact h14 h
  have e2 : i2 ∉ ({i3, i4} : Finset (Fin s)) := by
    intro hmem
    simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with h | h
    · exact h23 h
    · exact h24 h
  have e3 : i3 ∉ ({i4} : Finset (Fin s)) := by
    intro hmem
    simp only [Finset.mem_singleton] at hmem
    exact h34 hmem
  rw [← hsub, Finset.sum_insert e1, Finset.sum_insert e2, Finset.sum_insert e3,
    Finset.sum_singleton]
  ring

lemma sum_A {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 i2 i3 i4 i : Fin s) (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2)
    (h4 : (i4 : ℕ) = 3) (hi : (i : ℕ) ≤ 4) (g : Fin s → ℝ) :
    ∑ j : Fin s, A i j * g j
      = A i i1 * g i1 + A i i2 * g i2 + A i i3 * g i3 + A i i4 * g i4 := by
  have hf : ∀ j : Fin s, 4 ≤ (j : ℕ) → A i j * g j = 0 := by
    intro j hj
    rw [expl_zero A hE i j (by omega), zero_mul]
  exact sum_four (fun j => A i j * g j) i1 i2 i3 i4 h1 h2 h3 h4 hf

lemma nodes_four {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 i2 i3 i4 i : Fin s) (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2)
    (h4 : (i4 : ℕ) = 3) (hi : (i : ℕ) ≤ 4) :
    Spec12.nodes A i = A i i1 + A i i2 + A i i3 + A i i4 := by
  have h : Spec12.nodes A i = ∑ j : Fin s, A i j := rfl
  rw [h]
  have hf : ∀ j : Fin s, 4 ≤ (j : ℕ) → A i j = 0 := by
    intro j hj
    exact expl_zero A hE i j (by omega)
  exact sum_four (fun j => A i j) i1 i2 i3 i4 h1 h2 h3 h4 hf

lemma nodes_first {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 : Fin s) (h1 : (i1 : ℕ) = 0) : Spec12.nodes A i1 = 0 := by
  have h : Spec12.nodes A i1 = ∑ j : Fin s, A i1 j := rfl
  rw [h]
  apply Finset.sum_eq_zero
  intro j _
  exact expl_zero A hE i1 j (by omega)

lemma eta_first {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 : Fin s) (h1 : (i1 : ℕ) = 0) : Blueprint12.eta A i1 = 0 := by
  rw [eta_apply A i1]
  apply Finset.sum_eq_zero
  intro j _
  rw [expl_zero A hE i1 j (by omega), zero_mul]

lemma row_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 i2 i3 i4 i k : Fin s)
    (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3)
    (hi : (i : ℕ) ≤ 4) (hk : (k : ℕ) ≤ 4)
    (e2 : A i i2 = A k i2) (e3 : A i i3 = A k i3) (e4 : A i i4 = A k i4)
    (en : Spec12.nodes A i = Spec12.nodes A k) : A i = A k := by
  have ni := nodes_four A hE i1 i2 i3 i4 i h1 h2 h3 h4 hi
  have nk := nodes_four A hE i1 i2 i3 i4 k h1 h2 h3 h4 hk
  have e1 : A i i1 = A k i1 := by linear_combination en - ni + nk - e2 - e3 - e4
  funext j
  by_cases hj : 4 ≤ (j : ℕ)
  · exact (expl_zero A hE i j (by omega)).trans (expl_zero A hE k j (by omega)).symm
  · have hc : (j : ℕ) = 0 ∨ (j : ℕ) = 1 ∨ (j : ℕ) = 2 ∨ (j : ℕ) = 3 := by omega
    rcases hc with h | h | h | h
    · have hj1 : j = i1 := Fin.ext (by omega)
      rw [hj1]
      exact e1
    · have hj2 : j = i2 := Fin.ext (by omega)
      rw [hj2]
      exact e2
    · have hj3 : j = i3 := Fin.ext (by omega)
      rw [hj3]
      exact e3
    · have hj4 : j = i4 := Fin.ext (by omega)
      rw [hj4]
      exact e4

lemma row5 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hE : Spec12.Explicit A)
    (i1 i2 i3 i4 i5 : Fin s)
    (h1 : (i1 : ℕ) = 0) (h2 : (i2 : ℕ) = 1) (h3 : (i3 : ℕ) = 2) (h4 : (i4 : ℕ) = 3)
    (h5 : (i5 : ℕ) = 4)
    (a u v : ℝ) (Y : Fin s → ℝ) (hYi : ∀ i : Fin s, Y i = a * Blueprint12.eta A i)
    (hn1 : Spec12.nodes A i1 = 0) (hn3 : Spec12.nodes A i3 = u)
    (hn4 : Spec12.nodes A i4 = v)
    (hT1 : i1 ∉ Blueprint12.T A) (hT2 : i2 ∈ Blueprint12.T A)
    (hT3 : Blueprint12.tau A i3 = 0) (hT4 : Blueprint12.tau A i4 = 0) :
    Y i5 = a * A i5 i2 ∧
    (∑ j : Fin s, A i5 j * (Blueprint12.eps A j * Spec12.nodes A j))
      = A i5 i3 * u + A i5 i4 * v ∧
    (∑ j : Fin s, A i5 j * (Blueprint12.eps A j * Spec12.nodes A j ^ 2))
      = A i5 i3 * u ^ 2 + A i5 i4 * v ^ 2 ∧
    (∑ j : Fin s, A i5 j * (Blueprint12.eps A j * Spec12.nodes A j ^ 3))
      = A i5 i3 * u ^ 3 + A i5 i4 * v ^ 3 ∧
    Matrix.mulVec A Y i5 = A i5 i2 * Y i2 + A i5 i3 * Y i3 + A i5 i4 * Y i4 := by
  have hi : (i5 : ℕ) ≤ 4 := by omega
  have he2 : Blueprint12.eps A i2 = 0 := eps_in A i2 hT2
  have he3 : Blueprint12.eps A i3 = 1 := eps_off A i3 hT3
  have he4 : Blueprint12.eps A i4 = 1 := eps_off A i4 hT4
  have ho1 : Blueprint12.oneT A i1 = 0 := oneT_out A i1 hT1
  have ho2 : Blueprint12.oneT A i2 = 1 := oneT_in A i2 hT2
  have ho3 : Blueprint12.oneT A i3 = 0 := oneT_out A i3 (not_mem_T_of A i3 hT3)
  have ho4 : Blueprint12.oneT A i4 = 0 := oneT_out A i4 (not_mem_T_of A i4 hT4)
  have hY1 : Y i1 = 0 := by rw [hYi i1, eta_first A hE i1 h1, mul_zero]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · have hs : Blueprint12.eta A i5
        = A i5 i1 * Blueprint12.oneT A i1 + A i5 i2 * Blueprint12.oneT A i2
          + A i5 i3 * Blueprint12.oneT A i3 + A i5 i4 * Blueprint12.oneT A i4 :=
      (eta_apply A i5).trans
        (sum_A A hE i1 i2 i3 i4 i5 h1 h2 h3 h4 hi (Blueprint12.oneT A))
    linear_combination hYi i5 + a * hs + a * A i5 i1 * ho1 + a * A i5 i2 * ho2
      + a * A i5 i3 * ho3 + a * A i5 i4 * ho4
  · have hs : (∑ j : Fin s, A i5 j * (Blueprint12.eps A j * Spec12.nodes A j))
        = A i5 i1 * (Blueprint12.eps A i1 * Spec12.nodes A i1)
          + A i5 i2 * (Blueprint12.eps A i2 * Spec12.nodes A i2)
          + A i5 i3 * (Blueprint12.eps A i3 * Spec12.nodes A i3)
          + A i5 i4 * (Blueprint12.eps A i4 * Spec12.nodes A i4) :=
      sum_A A hE i1 i2 i3 i4 i5 h1 h2 h3 h4 hi
        (fun j => Blueprint12.eps A j * Spec12.nodes A j)
    refine hs.trans ?_
    rw [hn1, he2, he3, he4, hn3, hn4]
    ring
  · have hs : (∑ j : Fin s, A i5 j * (Blueprint12.eps A j * Spec12.nodes A j ^ 2))
        = A i5 i1 * (Blueprint12.eps A i1 * Spec12.nodes A i1 ^ 2)
          + A i5 i2 * (Blueprint12.eps A i2 * Spec12.nodes A i2 ^ 2)
          + A i5 i3 * (Blueprint12.eps A i3 * Spec12.nodes A i3 ^ 2)
          + A i5 i4 * (Blueprint12.eps A i4 * Spec12.nodes A i4 ^ 2) :=
      sum_A A hE i1 i2 i3 i4 i5 h1 h2 h3 h4 hi
        (fun j => Blueprint12.eps A j * Spec12.nodes A j ^ 2)
    refine hs.trans ?_
    rw [hn1, he2, he3, he4, hn3, hn4]
    ring
  · have hs : (∑ j : Fin s, A i5 j * (Blueprint12.eps A j * Spec12.nodes A j ^ 3))
        = A i5 i1 * (Blueprint12.eps A i1 * Spec12.nodes A i1 ^ 3)
          + A i5 i2 * (Blueprint12.eps A i2 * Spec12.nodes A i2 ^ 3)
          + A i5 i3 * (Blueprint12.eps A i3 * Spec12.nodes A i3 ^ 3)
          + A i5 i4 * (Blueprint12.eps A i4 * Spec12.nodes A i4 ^ 3) :=
      sum_A A hE i1 i2 i3 i4 i5 h1 h2 h3 h4 hi
        (fun j => Blueprint12.eps A j * Spec12.nodes A j ^ 3)
    refine hs.trans ?_
    rw [hn1, he2, he3, he4, hn3, hn4]
    ring
  · have hs : Matrix.mulVec A Y i5
        = A i5 i1 * Y i1 + A i5 i2 * Y i2 + A i5 i3 * Y i3 + A i5 i4 * Y i4 :=
      (mv_apply A Y i5).trans (sum_A A hE i1 i2 i3 i4 i5 h1 h2 h3 h4 hi Y)
    linear_combination hs + A i5 i1 * hY1

lemma core_alg {Y5 S1 S2 S3 AY5 ε w a x2 x3 x4 u v Y2 Y3 Y4 : ℝ} (hu : u = 1)
    (hY5 : Y5 = a * x2)
    (hS1 : S1 = x3 * u + x4 * v)
    (hS2 : S2 = x3 * u ^ 2 + x4 * v ^ 2)
    (hS3 : S3 = x3 * u ^ 3 + x4 * v ^ 3)
    (hY2 : Y2 = 0) (hY3 : Y3 = 1 / 2 * u ^ 2)
    (hY4 : Y4 = v ^ 2 * (3 * u - 2 * v) / (2 * u))
    (hAY : AY5 = x2 * Y2 + x3 * Y3 + x4 * Y4)
    (U1 : Y5 + S1 = 1 / 2 * ε * w ^ 2)
    (U2 : 2 / 3 * u * Y5 + S2 = 1 / 3 * ε * w ^ 3)
    (U3 : u * (w - u) * Y5 = (3 * u - 2 * v) * AY5)
    (U4 : 1 / 2 * u ^ 2 * Y5 + 1 / 2 * (v - u) * AY5 + S3 = 1 / 4 * ε * w ^ 4) :
    a * x2 = ε * (1 / 2 * w ^ 2 * (3 - 2 * w)) + 3 * v * (v - 1) * x4 ∧
    x3 = ε * (w ^ 2 * (w - 1)) - v * (3 * v - 2) * x4 ∧
    ε * (w ^ 2 * (w - 1) * (v - w)) + v * (v - 1) * (3 * w + v - 2 * v ^ 2) * x4 = 0 ∧
    ε * (w ^ 2 * (w - 1) * (v - w)) - 2 * v ^ 2 * (v - 1) * (v - 2) * x4 = 0 := by
  subst hu
  subst hY2
  subst hY3
  subst hY4
  subst hAY
  subst hY5
  subst hS1
  subst hS2
  subst hS3
  have h1 : a * x2 = ε * (1 / 2 * w ^ 2 * (3 - 2 * w)) + 3 * v * (v - 1) * x4 := by
    linear_combination 3 * U1 - 3 * U2
  have h2 : x3 = ε * (w ^ 2 * (w - 1)) - v * (3 * v - 2) * x4 := by
    linear_combination 3 * U2 - 2 * U1
  have h3 : ε * (w ^ 2 * (w - 1) * (v - w))
      + v * (v - 1) * (3 * w + v - 2 * v ^ 2) * x4 = 0 := by
    linear_combination U3 - (w - 1) * h1 + (3 - 2 * v) / 2 * h2
  have h4 : ε * (w ^ 2 * (w - 1) * (v - w)) - 2 * v ^ 2 * (v - 1) * (v - 2) * x4 = 0 := by
    linear_combination 4 * U4 - 2 * h1 - (v + 3) * h2
  exact ⟨h1, h2, h3, h4⟩

lemma off_alg {ε a x2 x3 x4 w v : ℝ} (hε : ε = 1) (hv0 : v ≠ 0) (hv1 : v ≠ 1)
    (h1 : a * x2 = ε * (1 / 2 * w ^ 2 * (3 - 2 * w)) + 3 * v * (v - 1) * x4)
    (h2 : x3 = ε * (w ^ 2 * (w - 1)) - v * (3 * v - 2) * x4)
    (h3 : ε * (w ^ 2 * (w - 1) * (v - w))
      + v * (v - 1) * (3 * w + v - 2 * v ^ 2) * x4 = 0)
    (h4 : ε * (w ^ 2 * (w - 1) * (v - w)) - 2 * v ^ 2 * (v - 1) * (v - 2) * x4 = 0) :
    (x4 = 0 ∧ ((w = 0 ∧ a * x2 = 0 ∧ x3 = 0) ∨ (w = 1 ∧ a * x2 = 1 / 2 ∧ x3 = 0) ∨
        (w = v ∧ a * x2 = 1 / 2 * v ^ 2 * (3 - 2 * v) ∧ x3 = v ^ 2 * (v - 1)))) ∨
    (x4 ≠ 0 ∧ v = 2 ∧ w = 2 ∧ a * x2 = -2 + 6 * x4 ∧ x3 = 4 - 8 * x4) := by
  subst hε
  have hd : (w - v) * x4 = 0 := by
    have h : 3 * v * (v - 1) * ((w - v) * x4) = 0 := by linear_combination h3 - h4
    have hne : 3 * v * (v - 1) ≠ 0 :=
      mul_ne_zero (mul_ne_zero (by norm_num) hv0) (sub_ne_zero.mpr hv1)
    exact (mul_eq_zero.mp h).resolve_left hne
  by_cases hx : x4 = 0
  · left
    refine ⟨hx, ?_⟩
    have hF : w * (w * ((w - 1) * (v - w))) = 0 := by
      linear_combination h3 - v * (v - 1) * (3 * w + v - 2 * v ^ 2) * hx
    have hy : a * x2 = 1 / 2 * w ^ 2 * (3 - 2 * w) := by
      linear_combination h1 + 3 * v * (v - 1) * hx
    have hx3 : x3 = w ^ 2 * (w - 1) := by
      linear_combination h2 - v * (3 * v - 2) * hx
    rcases mul_eq_zero.mp hF with hw | hF1
    · left
      refine ⟨hw, ?_, ?_⟩
      · rw [hw] at hy
        linear_combination hy
      · rw [hw] at hx3
        linear_combination hx3
    · rcases mul_eq_zero.mp hF1 with hw | hF2
      · left
        refine ⟨hw, ?_, ?_⟩
        · rw [hw] at hy
          linear_combination hy
        · rw [hw] at hx3
          linear_combination hx3
      · rcases mul_eq_zero.mp hF2 with hw1 | hwv
        · right
          left
          have hw : w = 1 := by linear_combination hw1
          refine ⟨hw, ?_, ?_⟩
          · rw [hw] at hy
            linear_combination hy
          · rw [hw] at hx3
            linear_combination hx3
        · right
          right
          have hw : w = v := by linear_combination (-1 : ℝ) * hwv
          refine ⟨hw, ?_, ?_⟩
          · rw [hw] at hy
            exact hy
          · rw [hw] at hx3
            exact hx3
  · right
    have hwv : w = v := by
      have h := (mul_eq_zero.mp hd).resolve_right hx
      linear_combination h
    have hv2 : v = 2 := by
      have h : 2 * v ^ 2 * (v - 1) * x4 * (v - 2) = 0 := by
        linear_combination (-1 : ℝ) * h4 - w ^ 2 * (w - 1) * hwv
      have hne : 2 * v ^ 2 * (v - 1) * x4 ≠ 0 :=
        mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hv0))
          (sub_ne_zero.mpr hv1)) hx
      have h' := (mul_eq_zero.mp h).resolve_left hne
      linear_combination h'
    have hw2 : w = 2 := hwv.trans hv2
    refine ⟨hx, hv2, hw2, ?_, ?_⟩
    · rw [hw2, hv2] at h1
      linear_combination h1
    · rw [hw2, hv2] at h2
      linear_combination h2

lemma in_alg {ε a x2 x3 x4 w v : ℝ} (hε : ε = 0) (hwa : w = a) (hv0 : v ≠ 0) (hv1 : v ≠ 1)
    (h1 : a * x2 = ε * (1 / 2 * w ^ 2 * (3 - 2 * w)) + 3 * v * (v - 1) * x4)
    (h2 : x3 = ε * (w ^ 2 * (w - 1)) - v * (3 * v - 2) * x4)
    (h3 : ε * (w ^ 2 * (w - 1) * (v - w))
      + v * (v - 1) * (3 * w + v - 2 * v ^ 2) * x4 = 0)
    (h4 : ε * (w ^ 2 * (w - 1) * (v - w)) - 2 * v ^ 2 * (v - 1) * (v - 2) * x4 = 0) :
    (x4 = 0 ∧ a * x2 = 0 ∧ x3 = 0) ∨
    (x4 ≠ 0 ∧ v = 2 ∧ a = 2 ∧ a * x2 = 6 * x4 ∧ x3 = -8 * x4) := by
  subst hε
  by_cases hx : x4 = 0
  · left
    refine ⟨hx, ?_, ?_⟩
    · linear_combination h1 + 3 * v * (v - 1) * hx
    · linear_combination h2 - v * (3 * v - 2) * hx
  · right
    have hv2 : v = 2 := by
      have h : 2 * v ^ 2 * (v - 1) * x4 * (v - 2) = 0 := by
        linear_combination (-1 : ℝ) * h4
      have hne : 2 * v ^ 2 * (v - 1) * x4 ≠ 0 :=
        mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 hv0))
          (sub_ne_zero.mpr hv1)) hx
      have h' := (mul_eq_zero.mp h).resolve_left hne
      linear_combination h'
    have ha2 : a = 2 := by
      have h : v * (v - 1) * x4 * (3 * w + v - 2 * v ^ 2) = 0 := by
        linear_combination h3
      have hne : v * (v - 1) * x4 ≠ 0 :=
        mul_ne_zero (mul_ne_zero hv0 (sub_ne_zero.mpr hv1)) hx
      have h' := (mul_eq_zero.mp h).resolve_left hne
      rw [hv2, hwa] at h'
      linear_combination (1 / 3 : ℝ) * h'
    refine ⟨hx, hv2, ha2, ?_, ?_⟩
    · rw [hv2] at h1
      linear_combination h1
    · rw [hv2] at h2
      linear_combination h2

lemma twin_alg {a x2 x3 x4 : ℝ} (ha : a ≠ 0) (hx : x4 ≠ 0)
    (h1 : a * x2 = -2 + 6 * x4) (h2 : x3 = 4 - 8 * x4) :
    a * x2 ≠ -2 ∧ x2 = a * x2 / a ∧ x3 = 4 / 3 * (1 - a * x2) ∧
      x4 = (a * x2 + 2) / 6 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h
    apply hx
    linear_combination (1 / 6 : ℝ) * h - (1 / 6 : ℝ) * h1
  · exact eq_div_of ha (mul_comm x2 a)
  · linear_combination h2 + (4 / 3 : ℝ) * h1
  · linear_combination (-1 / 6 : ℝ) * h1

lemma data_alg (a u v p r σ : ℝ) (ha : a ≠ 0) (hu : u = 1)
    (hp : p = u ^ 2 / (2 * a)) (hσ : σ = v ^ 2 * (v - u) / u ^ 2)
    (hr : r = v ^ 2 * (3 * u - 2 * v) / (2 * a * u)) :
    a * p = 1 / 2 ∧ σ = v ^ 2 * (v - 1) ∧ a * r = 1 / 2 * v ^ 2 * (3 - 2 * v) := by
  subst hu
  have h2a : (2 * a) ≠ 0 := mul_ne_zero (by norm_num) ha
  have h2a1 : (2 * a * 1) ≠ 0 := mul_ne_zero h2a one_ne_zero
  have hp' := mul_of_eq_div h2a hp
  have hr' := mul_of_eq_div h2a1 hr
  refine ⟨?_, ?_, ?_⟩
  · linear_combination (1 / 2 : ℝ) * hp'
  · linear_combination hσ
  · linear_combination (1 / 2 : ℝ) * hr'

lemma r_alg {a v r : ℝ} (ha : a ≠ 0) (hv : v = 2)
    (har : a * r = 1 / 2 * v ^ 2 * (3 - 2 * v)) : r = -2 / a := by
  subst hv
  first
    | exact eq_div_of ha (by linear_combination har)
    | (field_simp; linear_combination har)

lemma eta3_alg {a u Y3 e3 : ℝ} (ha : a ≠ 0) (hu : u = 1) (hY : Y3 = a * e3)
    (hY3 : Y3 = 1 / 2 * u ^ 2) : e3 = 1 / (2 * a) := by
  subst hu
  have h2a : (2 * a) ≠ 0 := mul_ne_zero (by norm_num) ha
  first
    | exact eq_div_of h2a (by linear_combination (2 : ℝ) * hY3 - 2 * hY)
    | (field_simp; linear_combination (2 : ℝ) * hY3 - 2 * hY)

lemma eta4_alg {a u v Y4 e4 : ℝ} (ha : a ≠ 0) (hu : u = 1) (hv : v = 2)
    (hY : Y4 = a * e4) (hY4 : Y4 = v ^ 2 * (3 * u - 2 * v) / (2 * u)) :
    e4 = -2 / a := by
  subst hu
  subst hv
  first
    | exact eq_div_of ha (by linear_combination hY4 - hY)
    | (field_simp; linear_combination hY4 - hY)

lemma u3_alg {a u v c Yi AYi e Ae : ℝ} (ha : a ≠ 0) (hu : u = 1) (hv : v = 2)
    (hY : Yi = a * e) (hAY : AYi = a * Ae)
    (U3 : u * (c - u) * Yi = (3 * u - 2 * v) * AYi) : Ae = (1 - c) * e := by
  subst hu
  subst hv
  subst hY
  subst hAY
  have h : a * (Ae - (1 - c) * e) = 0 := by linear_combination U3
  have h' := (mul_eq_zero.mp h).resolve_left ha
  linear_combination h'

lemma last_alg {u v c Yi AYi S R : ℝ} (hu : u = 1) (hv : v = 2)
    (U3 : u * (c - u) * Yi = (3 * u - 2 * v) * AYi)
    (U4 : 1 / 2 * u ^ 2 * Yi + 1 / 2 * (v - u) * AYi + S = R) :
    (c - 1) * Yi = -AYi ∧ 1 / 2 * (2 - c) * Yi + S = R := by
  subst hu
  subst hv
  constructor
  · linear_combination U3
  · linear_combination U4 - (1 / 2 : ℝ) * U3

lemma mem_of_smul_mem {s : ℕ} (P : Submodule ℝ (Fin s → ℝ)) (t : ℝ) (ht : t ≠ 0)
    (w : Fin s → ℝ) (h : t • w ∈ P) : w ∈ P := by
  have h2 := P.smul_mem t⁻¹ h
  have e : t⁻¹ • (t • w) = w := by
    first
      | exact inv_smul_smul₀ ht w
      | rw [smul_smul, inv_mul_cancel₀ ht, one_smul]
      | simp [smul_smul, ht]
  rw [e] at h2
  exact h2

lemma span_eq_aux {s : ℕ} (t : ℝ) (ht : t ≠ 0) (x y z X Q AQ : Fin s → ℝ)
    (hX : X = t • x) (hQ : Q = t • y) (hAQ : AQ = t • (y - z)) :
    Submodule.span ℝ ({X, Q, AQ} : Set (Fin s → ℝ)) =
      Submodule.span ℝ ({x, y, z} : Set (Fin s → ℝ)) := by
  subst hX
  subst hQ
  subst hAQ
  have hx : x ∈ Submodule.span ℝ ({x, y, z} : Set (Fin s → ℝ)) :=
    Submodule.subset_span (Set.mem_insert x _)
  have hy : y ∈ Submodule.span ℝ ({x, y, z} : Set (Fin s → ℝ)) :=
    Submodule.subset_span (Set.mem_insert_of_mem x (Set.mem_insert y _))
  have hz : z ∈ Submodule.span ℝ ({x, y, z} : Set (Fin s → ℝ)) :=
    Submodule.subset_span
      (Set.mem_insert_of_mem x (Set.mem_insert_of_mem y (Set.mem_singleton z)))
  have hX' : t • x ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) :=
    Submodule.subset_span (Set.mem_insert _ _)
  have hQ' : t • y ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) :=
    Submodule.subset_span (Set.mem_insert_of_mem _ (Set.mem_insert _ _))
  have hAQ' : t • (y - z) ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) :=
    Submodule.subset_span
      (Set.mem_insert_of_mem _ (Set.mem_insert_of_mem _ (Set.mem_singleton _)))
  have hx2 : x ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) :=
    mem_of_smul_mem _ t ht x hX'
  have hy2 : y ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) :=
    mem_of_smul_mem _ t ht y hQ'
  have hyz : y - z ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) :=
    mem_of_smul_mem _ t ht (y - z) hAQ'
  have hz2 : z ∈
      Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ)) := by
    have h := Submodule.sub_mem _ hy2 hyz
    have e : y - (y - z) = z := by
      first
        | exact sub_sub_cancel y z
        | abel
        | simp
    rw [e] at h
    exact h
  apply le_antisymm
  · apply Submodule.span_le.mpr
    intro w hw
    have hw' : w = t • x ∨ w = t • y ∨ w = t • (y - z) := by
      first
        | exact hw
        | simpa [Set.mem_insert_iff, Set.mem_singleton_iff] using hw
    show w ∈ Submodule.span ℝ ({x, y, z} : Set (Fin s → ℝ))
    rcases hw' with h | h | h
    · rw [h]
      exact Submodule.smul_mem _ t hx
    · rw [h]
      exact Submodule.smul_mem _ t hy
    · rw [h]
      exact Submodule.smul_mem _ t (Submodule.sub_mem _ hy hz)
  · apply Submodule.span_le.mpr
    intro w hw
    have hw' : w = x ∨ w = y ∨ w = z := by
      first
        | exact hw
        | simpa [Set.mem_insert_iff, Set.mem_singleton_iff] using hw
    show w ∈ Submodule.span ℝ ({t • x, t • y, t • (y - z)} : Set (Fin s → ℝ))
    rcases hw' with h | h | h
    · rw [h]
      exact hx2
    · rw [h]
      exact hy2
    · rw [h]
      exact hz2

theorem main : Blueprint12.C6_4 → Blueprint12.C6_8 → Blueprint12.C6_9 → Blueprint12.C6_10 := by
  intro h64 h68 h69
  unfold Blueprint12.C6_4 at h64
  unfold Blueprint12.C6_8 at h68
  unfold Blueprint12.C6_9 at h69
  unfold Blueprint12.C6_10
  intro s A hK hS i2 i3 i4 a u v p r σ hL hu i5 h5
  have hE : Spec12.Explicit A := hK.expl
  have h2 : (i2 : ℕ) = 1 := hL.h2
  have h3 : (i3 : ℕ) = 2 := hL.h3
  have h4 : (i4 : ℕ) = 3 := hL.h4
  have hlt : (i5 : ℕ) < s := i5.isLt
  have hrows : ∀ i j : Fin s, (i : ℕ) < 5 → (j : ℕ) < 5 → i ≠ j → A i ≠ A j := by
    have hrd := hK.rows
    unfold Blueprint12.RowsDistinct at hrd
    exact hrd.2
  obtain ⟨i1, h1⟩ : ∃ i1 : Fin s, (i1 : ℕ) = 0 := ⟨⟨0, by omega⟩, rfl⟩
  obtain ⟨_, _, _, hd, ⟨ha0, hT2, hTa⟩, _, _, _⟩ :=
    h64 s A hK i2 i3 i4 a u v p r σ hL
  obtain ⟨⟨hp, _, hσ, hr, hv0, hvu⟩, ⟨htau, hYd⟩, _⟩ :=
    h68 s A hK hS i2 i3 i4 a u v p r σ hL
  have hS' := hS
  unfold Blueprint12.ShapeAlpha3 at hS'
  obtain ⟨j3, j4, hj3, hj4, _, hT3', hT4'⟩ := hS'
  have ej3 : j3 = i3 := Fin.ext (by omega)
  have ej4 : j4 = i4 := Fin.ext (by omega)
  have hT3 : Blueprint12.tau A i3 = 0 := by
    rw [ej3] at hT3'
    exact hT3'
  have hT4 : Blueprint12.tau A i4 = 0 := by
    rw [ej4] at hT4'
    exact hT4'
  have h1le : (i1 : ℕ) ≤ 4 := by omega
  have h2le : (i2 : ℕ) ≤ 4 := by omega
  have h3le : (i3 : ℕ) ≤ 4 := by omega
  have h4le : (i4 : ℕ) ≤ 4 := by omega
  have h5le : (i5 : ℕ) ≤ 4 := by omega
  have h1lt : (i1 : ℕ) < 5 := by omega
  have h2lt : (i2 : ℕ) < 5 := by omega
  have h3lt : (i3 : ℕ) < 5 := by omega
  have h4lt : (i4 : ℕ) < 5 := by omega
  have h5lt : (i5 : ℕ) < 5 := by omega
  have h12le : (i1 : ℕ) ≤ (i2 : ℕ) := by omega
  have h13le : (i1 : ℕ) ≤ (i3 : ℕ) := by omega
  have h14le : (i1 : ℕ) ≤ (i4 : ℕ) := by omega
  have h23le : (i2 : ℕ) ≤ (i3 : ℕ) := by omega
  have h24le : (i2 : ℕ) ≤ (i4 : ℕ) := by omega
  have h34le : (i3 : ℕ) ≤ (i4 : ℕ) := by omega
  have hne51 : i5 ≠ i1 := fun h => by have h' := congrArg Fin.val h; omega
  have hne52 : i5 ≠ i2 := fun h => by have h' := congrArg Fin.val h; omega
  have hne53 : i5 ≠ i3 := fun h => by have h' := congrArg Fin.val h; omega
  have hne54 : i5 ≠ i4 := fun h => by have h' := congrArg Fin.val h; omega
  have hv1 : v ≠ 1 := fun h => hvu (h.trans hu.symm)
  have hn1 : Spec12.nodes A i1 = 0 := nodes_first A hE i1 h1
  have hT1 : i1 ∉ Blueprint12.T A := fun h => ha0 ((hTa i1 h).symm.trans hn1)
  have key := h69 s A hK hS i2 i3 i4 a u v p r σ hL _ rfl
  obtain ⟨_, hY2, hY3, hY4⟩ := hYd _ rfl
  have hYi : ∀ i : Fin s, (a • Blueprint12.eta A) i = a * Blueprint12.eta A i :=
    fun i => smul_app a (Blueprint12.eta A) i
  obtain ⟨hap, hσ', har⟩ := data_alg a u v p r σ ha0 hu hp hσ hr
  obtain ⟨r1, r2, r3, r4, r5⟩ := row5 A hE i1 i2 i3 i4 i5 h1 h2 h3 h4 h5 a u v
    (a • Blueprint12.eta A) hYi hn1 hL.hu.symm hL.hv.symm hT1 hT2 hT3 hT4
  have r1' : a * Blueprint12.eta A i5 = a * A i5 i2 := (hYi i5).symm.trans r1
  obtain ⟨U1, U2, U3, U4⟩ := key i5
  obtain ⟨c1, c2, c3, c4⟩ := core_alg hu r1 r2 r3 r4 hY2 hY3 hY4 r5 U1 U2 U3 U4
  have hmain : v = 2 ∧
      (Blueprint12.Twin A i2 i3 i4 i5 a ∨ Blueprint12.Locked A i2 i3 i4 i5 a) := by
    by_cases hT5 : i5 ∈ Blueprint12.T A
    · have hε : Blueprint12.eps A i5 = 0 := eps_in A i5 hT5
      have hw : Spec12.nodes A i5 = a := hTa i5 hT5
      rcases in_alg hε hw hv0 hv1 c1 c2 c3 c4 with
        ⟨hx4, hax2, hx3⟩ | ⟨hx4, hv2, ha2, hax2, hx3⟩
      · exfalso
        have hx2 : A i5 i2 = 0 := (mul_eq_zero.mp hax2).resolve_left ha0
        have hrow : A i5 = A i2 :=
          row_eq A hE i1 i2 i3 i4 i5 i2 h1 h2 h3 h4 h5le h2le
            (hx2.trans (expl_zero A hE i2 i2 (le_refl _)).symm)
            (hx3.trans (expl_zero A hE i2 i3 h23le).symm)
            (hx4.trans (expl_zero A hE i2 i4 h24le).symm)
            (hw.trans hL.ha)
        exact hrows i5 i2 h5lt h2lt hne52 hrow
      · refine ⟨hv2, Or.inr ?_⟩
        unfold Blueprint12.Locked
        refine ⟨hT5, ha2, A i5 i4, hx4, ?_, hx3, rfl, ?_⟩
        · linear_combination (1 / 2 : ℝ) * hax2 - (1 / 2 : ℝ) * A i5 i2 * ha2
        · linear_combination hax2 + r1'
    · have hτ5 : Blueprint12.tau A i5 = 0 := tau_zero_of A i5 hT5
      have hε : Blueprint12.eps A i5 = 1 := eps_off A i5 hτ5
      rcases off_alg hε hv0 hv1 c1 c2 c3 c4 with
        ⟨hx4, hcase⟩ | ⟨hx4, hv2, hw2, hax2, hx3⟩
      · exfalso
        rcases hcase with ⟨hw, hax2, hx3⟩ | ⟨hw, hax2, hx3⟩ | ⟨hw, hax2, hx3⟩
        · have hx2 : A i5 i2 = 0 := (mul_eq_zero.mp hax2).resolve_left ha0
          have hrow : A i5 = A i1 :=
            row_eq A hE i1 i2 i3 i4 i5 i1 h1 h2 h3 h4 h5le h1le
              (hx2.trans (expl_zero A hE i1 i2 h12le).symm)
              (hx3.trans (expl_zero A hE i1 i3 h13le).symm)
              (hx4.trans (expl_zero A hE i1 i4 h14le).symm)
              (hw.trans hn1.symm)
          exact hrows i5 i1 h5lt h1lt hne51 hrow
        · have hx2 : A i5 i2 = p := mul_left_cancel₀ ha0 (hax2.trans hap.symm)
          have hrow : A i5 = A i3 :=
            row_eq A hE i1 i2 i3 i4 i5 i3 h1 h2 h3 h4 h5le h3le
              (hx2.trans hL.hp)
              (hx3.trans (expl_zero A hE i3 i3 (le_refl _)).symm)
              (hx4.trans (expl_zero A hE i3 i4 h34le).symm)
              (hw.trans (hu.symm.trans hL.hu))
          exact hrows i5 i3 h5lt h3lt hne53 hrow
        · have hx2 : A i5 i2 = r := mul_left_cancel₀ ha0 (hax2.trans har.symm)
          have hrow : A i5 = A i4 :=
            row_eq A hE i1 i2 i3 i4 i5 i4 h1 h2 h3 h4 h5le h4le
              (hx2.trans hL.hr)
              (hx3.trans (hσ'.symm.trans hL.hs))
              (hx4.trans (expl_zero A hE i4 i4 (le_refl _)).symm)
              (hw.trans hL.hv)
          exact hrows i5 i4 h5lt h4lt hne54 hrow
      · refine ⟨hv2, Or.inl ?_⟩
        unfold Blueprint12.Twin
        obtain ⟨t1, t2, t3, t4⟩ := twin_alg ha0 hx4 hax2 hx3
        exact ⟨hτ5, hw2, a * A i5 i2, t1, r1', t2, t3, t4⟩
  obtain ⟨hv2, hTL⟩ := hmain
  have hσ4 : σ = 4 := by
    linear_combination hσ' + (v ^ 2 + v + 2) * hv2
  have hσne : σ ≠ 0 := by
    rw [hσ4]
    norm_num
  have hD := hd hσne
  have hr2 : r = -2 / a := r_alg ha0 hv2 har
  have he3 : Blueprint12.eta A i3 = 1 / (2 * a) := eta3_alg ha0 hu (hYi i3) hY3
  have he4 : Blueprint12.eta A i4 = -2 / a := eta4_alg ha0 hu hv2 (hYi i4) hY4
  have hAeta : ∀ i : Fin s,
      Matrix.mulVec A (Blueprint12.eta A) i
        = (1 - Spec12.nodes A i) * Blueprint12.eta A i := by
    intro i
    obtain ⟨_, _, W3, _⟩ := key i
    exact u3_alg ha0 hu hv2 (hYi i)
      (mulVec_scale A a (a • Blueprint12.eta A) (Blueprint12.eta A) hYi i) W3
  have hq : ∀ i : Fin s,
      Blueprint12.q A i = Blueprint12.tau A i2 * Blueprint12.eta A i := by
    intro i
    exact mulVec_scale A (Blueprint12.tau A i2) (Blueprint12.tau A)
      (Blueprint12.oneT A) htau i
  have hAq : ∀ i : Fin s,
      Matrix.mulVec A (Blueprint12.q A) i
        = Blueprint12.tau A i2 *
          (Blueprint12.eta A i - Spec12.nodes A i * Blueprint12.eta A i) := by
    intro i
    have e1 := mulVec_scale A (Blueprint12.tau A i2) (Blueprint12.q A)
      (Blueprint12.eta A) hq i
    linear_combination e1 + Blueprint12.tau A i2 * hAeta i
  have hXe : Blueprint12.tau A = Blueprint12.tau A i2 • Blueprint12.oneT A := by
    funext i
    exact (htau i).trans
      (smul_app (Blueprint12.tau A i2) (Blueprint12.oneT A) i).symm
  have hQe : Blueprint12.q A = Blueprint12.tau A i2 • Blueprint12.eta A := by
    funext i
    exact (hq i).trans
      (smul_app (Blueprint12.tau A i2) (Blueprint12.eta A) i).symm
  have hAQe : Matrix.mulVec A (Blueprint12.q A)
      = Blueprint12.tau A i2 •
        (Blueprint12.eta A - Spec12.nodes A * Blueprint12.eta A) := by
    funext i
    exact (hAq i).trans
      (smul_sub_mul_app (Blueprint12.tau A i2) (Blueprint12.eta A)
        (Spec12.nodes A) i).symm
  refine ⟨hv2, hTL, hσ4, hr2, he3, he4, hAeta, ?_, ?_⟩
  · exact hD.trans
      (span_eq_aux (Blueprint12.tau A i2) (mem_T_ne A i2 hT2)
        (Blueprint12.oneT A) (Blueprint12.eta A)
        (Spec12.nodes A * Blueprint12.eta A)
        (Blueprint12.tau A) (Blueprint12.q A)
        (Matrix.mulVec A (Blueprint12.q A)) hXe hQe hAQe)
  · intro Y hY i
    obtain ⟨_, _, V3, V4⟩ := h69 s A hK hS i2 i3 i4 a u v p r σ hL Y hY i
    exact last_alg hu hv2 V3 V4
-- END of the proposed text

end T12_6_10
