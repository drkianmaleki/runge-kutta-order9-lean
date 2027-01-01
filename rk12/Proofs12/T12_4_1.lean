/-
Task T12-4.1 (track 12): the row b Theta is not in an invariant space of rows that kill 1
Claim: Blueprint12.C4_1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec4

set_option autoImplicit false

namespace T12_4_1

-- BEGIN of the proposed text
theorem sum_ite_single {s : ℕ} (j : Fin s) (f : Fin s → ℝ) :
    ∑ i, (if i = j then f i else 0) = f j := by
  first
    | (simp; done)
    | (rw [Finset.sum_ite_eq']; simp)

theorem sum_ite_single' {s : ℕ} (i : Fin s) (f : Fin s → ℝ) :
    ∑ j, (if i = j then f j else 0) = f i := by
  first
    | (simp; done)
    | (rw [Finset.sum_ite_eq]; simp)

theorem sum_five {s : ℕ} (x1 x2 x3 x4 x5 : Fin s → ℝ) :
    ∑ i, (x1 i - x2 i - (1 / 2 : ℝ) * x3 i + x4 i - (1 / 2 : ℝ) * x5 i) =
      ∑ i, x1 i - ∑ i, x2 i - (1 / 2 : ℝ) * ∑ i, x3 i + ∑ i, x4 i -
        (1 / 2 : ℝ) * ∑ i, x5 i := by
  first
    | (rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_sub_distrib,
        Finset.sum_sub_distrib, Finset.mul_sum, Finset.mul_sum]; done)
    | (simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.mul_sum]; done)

theorem dot_mulVec {s : ℕ} (ρ v : Fin s → ℝ) (M : Matrix (Fin s) (Fin s) ℝ) :
    ∑ i, ρ i * Matrix.mulVec M v i = ∑ j, Matrix.vecMul ρ M j * v j := by
  have h1 : ∀ i, ρ i * Matrix.mulVec M v i = ∑ j, ρ i * M i j * v j := by
    intro i
    show ρ i * ∑ j, M i j * v j = ∑ j, ρ i * M i j * v j
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro j _
    ring
  have h2 : ∀ j, Matrix.vecMul ρ M j * v j = ∑ i, ρ i * M i j * v j := by
    intro j
    show (∑ i, ρ i * M i j) * v j = ∑ i, ρ i * M i j * v j
    rw [Finset.sum_mul]
  have e1 : ∑ i, ρ i * Matrix.mulVec M v i = ∑ i, ∑ j, ρ i * M i j * v j :=
    Finset.sum_congr rfl (fun i _ => h1 i)
  have e2 : ∑ j, Matrix.vecMul ρ M j * v j = ∑ j, ∑ i, ρ i * M i j * v j :=
    Finset.sum_congr rfl (fun j _ => h2 j)
  rw [e1, e2]
  exact Finset.sum_comm

theorem dot_one {s : ℕ} (ρ : Fin s → ℝ) :
    dotProduct ρ (1 : Fin s → ℝ) = ∑ i, ρ i := by
  first
    | (simp [dotProduct]; done)
    | (show ∑ i, ρ i * (1 : Fin s → ℝ) i = ∑ i, ρ i; apply Finset.sum_congr rfl; intro i _; show ρ i * 1 = ρ i; ring)

theorem one_sub_diag {s : ℕ} (c : Fin s → ℝ) :
    (1 : Matrix (Fin s) (Fin s) ℝ) - Matrix.diagonal c =
      Matrix.diagonal (fun k => 1 - c k) := by
  ext k l
  by_cases hkl : k = l
  · subst hkl
    simp [Matrix.one_apply, Matrix.diagonal_apply]
  · simp [Matrix.one_apply, Matrix.diagonal_apply, hkl]

theorem theta_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i j : Fin s) :
    Blueprint12.Theta A i j =
      (1 - Spec12.nodes A i) *
        (A i j - (1 / 2 : ℝ) * (if i = j then 1 - Spec12.nodes A i else 0)) := by
  unfold Blueprint12.Theta
  rw [one_sub_diag]
  by_cases hij : i = j
  · subst hij
    first
      | (simp [Matrix.diagonal_mul, Matrix.sub_apply, Matrix.smul_apply,
          Matrix.diagonal_apply]; done)
      | (simp [Matrix.diagonal_mul, Matrix.sub_apply, Matrix.smul_apply,
          Matrix.diagonal_apply]; ring)
  · first
      | (simp [Matrix.diagonal_mul, Matrix.sub_apply, Matrix.smul_apply,
          Matrix.diagonal_apply, hij]; done)
      | (simp [Matrix.diagonal_mul, Matrix.sub_apply, Matrix.smul_apply,
          Matrix.diagonal_apply, hij]; ring)

theorem theta_mulVec_apply {s : ℕ} (A Θ : Matrix (Fin s) (Fin s) ℝ) (c : Fin s → ℝ)
    (hΘ : ∀ i j, Θ i j =
      (1 - c i) * (A i j - (1 / 2 : ℝ) * (if i = j then 1 - c i else 0)))
    (v : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec Θ v i =
      (1 - c i) * (Matrix.mulVec A v i - (1 / 2 : ℝ) * ((1 - c i) * v i)) := by
  have h1 : Matrix.mulVec Θ v i = ∑ j, Θ i j * v j := by
    first | rfl | simp [Matrix.mulVec, dotProduct]
  have h2 : Matrix.mulVec A v i = ∑ j, A i j * v j := by
    first | rfl | simp [Matrix.mulVec, dotProduct]
  have h3 : ∀ j, Θ i j * v j =
      (1 - c i) * (A i j * v j) -
        (if i = j then (1 / 2 : ℝ) * ((1 - c i) * ((1 - c i) * v j)) else 0) := by
    intro j
    rw [hΘ i j]
    split_ifs <;> ring
  have h4 : ∑ j, Θ i j * v j =
      ∑ j, ((1 - c i) * (A i j * v j) -
        (if i = j then (1 / 2 : ℝ) * ((1 - c i) * ((1 - c i) * v j)) else 0)) :=
    Finset.sum_congr rfl (fun j _ => h3 j)
  have h5 : ∑ j, (if i = j then (1 / 2 : ℝ) * ((1 - c i) * ((1 - c i) * v j)) else 0) =
      (1 / 2 : ℝ) * ((1 - c i) * ((1 - c i) * v i)) :=
    sum_ite_single' i (fun j => (1 / 2 : ℝ) * ((1 - c i) * ((1 - c i) * v j)))
  have h6 : ∑ j, (1 - c i) * (A i j * v j) = (1 - c i) * ∑ j, A i j * v j := by
    rw [Finset.mul_sum]
  rw [h1, h2, h4, Finset.sum_sub_distrib, h5, h6]
  ring

theorem vecMul_theta_apply {s : ℕ} (A Θ : Matrix (Fin s) (Fin s) ℝ) (c : Fin s → ℝ)
    (hΘ : ∀ i j, Θ i j =
      (1 - c i) * (A i j - (1 / 2 : ℝ) * (if i = j then 1 - c i else 0)))
    (b : Fin s → ℝ) (j : Fin s) :
    Matrix.vecMul b Θ j =
      ∑ i, b i * A i j - ∑ i, b i * c i * A i j -
        (1 / 2 : ℝ) * (b j * ((1 - c j) * (1 - c j))) := by
  have h1 : Matrix.vecMul b Θ j = ∑ i, b i * Θ i j := by
    first | rfl | simp [Matrix.vecMul, dotProduct]
  have h3 : ∀ i, b i * Θ i j =
      b i * A i j - b i * c i * A i j -
        (if i = j then (1 / 2 : ℝ) * (b i * ((1 - c i) * (1 - c i))) else 0) := by
    intro i
    rw [hΘ i j]
    split_ifs <;> ring
  have h4 : ∑ i, b i * Θ i j =
      ∑ i, (b i * A i j - b i * c i * A i j -
        (if i = j then (1 / 2 : ℝ) * (b i * ((1 - c i) * (1 - c i))) else 0)) :=
    Finset.sum_congr rfl (fun i _ => h3 i)
  have h5 : ∑ i, (if i = j then (1 / 2 : ℝ) * (b i * ((1 - c i) * (1 - c i))) else 0) =
      (1 / 2 : ℝ) * (b j * ((1 - c j) * (1 - c j))) :=
    sum_ite_single j (fun i => (1 / 2 : ℝ) * (b i * ((1 - c i) * (1 - c i))))
  rw [h1, h4, Finset.sum_sub_distrib, Finset.sum_sub_distrib, h5]

theorem delta_one_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (j : Fin s) :
    Blueprint12.Delta A b 1 j =
      ∑ i, b i * A i j - b j * (1 - Spec12.nodes A j) := by
  unfold Blueprint12.Delta
  first
    | (simp [Matrix.vecMul, dotProduct]; done)
    | (simp [Matrix.vecMul, dotProduct]; ring)
    | (norm_num [Matrix.vecMul, dotProduct]; ring)

theorem delta_two_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (j : Fin s) :
    Blueprint12.Delta A b 2 j =
      ∑ i, b i * Spec12.nodes A i * A i j -
        (1 / 2 : ℝ) * (b j * (1 - Spec12.nodes A j ^ 2)) := by
  unfold Blueprint12.Delta
  first
    | (simp [Matrix.vecMul, dotProduct]; done)
    | (simp [Matrix.vecMul, dotProduct]; ring)
    | (norm_num [Matrix.vecMul, dotProduct]; ring)

theorem identity {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) :
    Matrix.vecMul b (Blueprint12.Theta A) =
      Blueprint12.Delta A b 1 - Blueprint12.Delta A b 2 := by
  funext j
  have h1 := vecMul_theta_apply A (Blueprint12.Theta A) (Spec12.nodes A) (theta_apply A) b j
  have h2 := delta_one_apply A b j
  have h3 := delta_two_apply A b j
  show Matrix.vecMul b (Blueprint12.Theta A) j =
    Blueprint12.Delta A b 1 j - Blueprint12.Delta A b 2 j
  rw [h1, h2, h3]
  ring

theorem ord_one {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (h : Spec12.HasOrder A b 2) : ∑ i, b i = 1 := by
  have h1 := h RK.BTree.leaf (by first | decide | simp [RK.BTree.order])
  have e : ∑ i, b i * Spec12.Phi A RK.BTree.leaf i = ∑ i, b i := by
    apply Finset.sum_congr rfl
    intro i _
    first
      | (show b i * 1 = b i; ring)
      | (simp [Spec12.Phi]; done)
  have hg : ((RK.BTree.gamma RK.BTree.leaf : ℕ) : ℝ) = 1 := by
    first
      | (norm_num [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]; done)
      | (simp [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]; done)
      | (show ((1 : ℕ) : ℝ) = 1; norm_num)
  rw [e, hg] at h1
  have h2 : (1 : ℝ) / 1 = 1 := by norm_num
  linarith [h1, h2]

theorem ord_two {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (h : Spec12.HasOrder A b 2) : ∑ i, b i * Spec12.nodes A i = 1 / 2 := by
  have h2 := h (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf)
    (by first | decide | simp [RK.BTree.order])
  have hPhi : Spec12.Phi A (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) = Spec12.nodes A := by
    funext i
    simp [Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct]
  have hg : ((RK.BTree.gamma (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) : ℕ) : ℝ) = 2 := by
    first
      | (norm_num [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]; done)
      | (simp [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]; done)
      | (show ((2 : ℕ) : ℝ) = 2; norm_num)
  rw [hPhi, hg] at h2
  exact h2

noncomputable def Wsub {s : ℕ} (N : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ) :
    Submodule ℝ (Fin s → ℝ) where
  carrier := {v : Fin s → ℝ | (∀ ρ ∈ N, ∑ i, ρ i * v i = 0) ∧ ∀ i, c i = 1 → v i = 0}
  add_mem' := by
    intro v w hv hw
    have hv' : (∀ ρ ∈ N, ∑ i, ρ i * v i = 0) ∧ ∀ i, c i = 1 → v i = 0 := hv
    have hw' : (∀ ρ ∈ N, ∑ i, ρ i * w i = 0) ∧ ∀ i, c i = 1 → w i = 0 := hw
    show (∀ ρ ∈ N, ∑ i, ρ i * (v + w) i = 0) ∧ ∀ i, c i = 1 → (v + w) i = 0
    refine ⟨fun ρ hρ => ?_, fun i hi => ?_⟩
    · have h : ∑ i, ρ i * (v + w) i = ∑ i, ρ i * v i + ∑ i, ρ i * w i := by
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro i _
        show ρ i * (v i + w i) = ρ i * v i + ρ i * w i
        ring
      linarith [h, hv'.1 ρ hρ, hw'.1 ρ hρ]
    · show v i + w i = 0
      linarith [hv'.2 i hi, hw'.2 i hi]
  zero_mem' := by
    show (∀ ρ ∈ N, ∑ i, ρ i * (0 : Fin s → ℝ) i = 0) ∧
      ∀ i, c i = 1 → (0 : Fin s → ℝ) i = 0
    refine ⟨fun ρ _ => ?_, fun i _ => rfl⟩
    apply Finset.sum_eq_zero
    intro i _
    show ρ i * 0 = 0
    exact mul_zero _
  smul_mem' := by
    intro r v hv
    have hv' : (∀ ρ ∈ N, ∑ i, ρ i * v i = 0) ∧ ∀ i, c i = 1 → v i = 0 := hv
    show (∀ ρ ∈ N, ∑ i, ρ i * (r • v) i = 0) ∧ ∀ i, c i = 1 → (r • v) i = 0
    refine ⟨fun ρ hρ => ?_, fun i hi => ?_⟩
    · have h : ∑ i, ρ i * (r • v) i = r * ∑ i, ρ i * v i := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro i _
        show ρ i * (r * v i) = r * (ρ i * v i)
        ring
      rw [h, hv'.1 ρ hρ, mul_zero]
    · show r * v i = 0
      rw [hv'.2 i hi, mul_zero]

theorem mem_Wsub {s : ℕ} (N : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ)
    (v : Fin s → ℝ) :
    v ∈ Wsub N c ↔ ((∀ ρ ∈ N, ∑ i, ρ i * v i = 0) ∧ ∀ i, c i = 1 → v i = 0) :=
  Iff.rfl

theorem K_A {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (N : Submodule ℝ (Fin s → ℝ))
    (hNA : ∀ ρ : Fin s → ℝ, ρ ∈ N → Matrix.vecMul ρ A ∈ N)
    (v : Fin s → ℝ) (hv : ∀ ρ ∈ N, ∑ i, ρ i * v i = 0) :
    ∀ ρ ∈ N, ∑ i, ρ i * Matrix.mulVec A v i = 0 := by
  intro ρ hρ
  rw [dot_mulVec ρ v A]
  exact hv (Matrix.vecMul ρ A) (hNA ρ hρ)

theorem K_C {s : ℕ} (c : Fin s → ℝ) (N : Submodule ℝ (Fin s → ℝ))
    (hNC : ∀ ρ : Fin s → ℝ, ρ ∈ N → ρ * c ∈ N)
    (v : Fin s → ℝ) (hv : ∀ ρ ∈ N, ∑ i, ρ i * v i = 0) :
    ∀ ρ ∈ N, ∑ i, ρ i * (c i * v i) = 0 := by
  intro ρ hρ
  have h : ∑ i, (ρ * c) i * v i = 0 := hv (ρ * c) (hNC ρ hρ)
  have e : ∑ i, ρ i * (c i * v i) = ∑ i, (ρ * c) i * v i := by
    apply Finset.sum_congr rfl
    intro i _
    show ρ i * (c i * v i) = ρ i * c i * v i
    ring
  rw [e]
  exact h

theorem K_theta {s : ℕ} (A Θ : Matrix (Fin s) (Fin s) ℝ) (c : Fin s → ℝ)
    (hΘ : ∀ i j, Θ i j =
      (1 - c i) * (A i j - (1 / 2 : ℝ) * (if i = j then 1 - c i else 0)))
    (N : Submodule ℝ (Fin s → ℝ))
    (hNA : ∀ ρ : Fin s → ℝ, ρ ∈ N → Matrix.vecMul ρ A ∈ N)
    (hNC : ∀ ρ : Fin s → ℝ, ρ ∈ N → ρ * c ∈ N)
    (v : Fin s → ℝ) (hv : ∀ ρ ∈ N, ∑ i, ρ i * v i = 0) :
    ∀ ρ ∈ N, ∑ i, ρ i * Matrix.mulVec Θ v i = 0 := by
  intro ρ hρ
  have h1 : ∑ i, ρ i * Matrix.mulVec A v i = 0 := K_A A N hNA v hv ρ hρ
  have h2 : ∑ i, ρ i * (c i * Matrix.mulVec A v i) = 0 :=
    K_C c N hNC (Matrix.mulVec A v) (K_A A N hNA v hv) ρ hρ
  have h3 : ∑ i, ρ i * v i = 0 := hv ρ hρ
  have h4 : ∑ i, ρ i * (c i * v i) = 0 := K_C c N hNC v hv ρ hρ
  have h5 : ∑ i, ρ i * (c i * (c i * v i)) = 0 :=
    K_C c N hNC (fun i => c i * v i) (K_C c N hNC v hv) ρ hρ
  have e0 : ∀ i, ρ i * Matrix.mulVec Θ v i =
      ρ i * Matrix.mulVec A v i - ρ i * (c i * Matrix.mulVec A v i) -
        (1 / 2 : ℝ) * (ρ i * v i) + ρ i * (c i * v i) -
        (1 / 2 : ℝ) * (ρ i * (c i * (c i * v i))) := by
    intro i
    rw [theta_mulVec_apply A Θ c hΘ v i]
    ring
  have e1 : ∑ i, ρ i * Matrix.mulVec Θ v i =
      ∑ i, (ρ i * Matrix.mulVec A v i - ρ i * (c i * Matrix.mulVec A v i) -
        (1 / 2 : ℝ) * (ρ i * v i) + ρ i * (c i * v i) -
        (1 / 2 : ℝ) * (ρ i * (c i * (c i * v i)))) :=
    Finset.sum_congr rfl (fun i _ => e0 i)
  have e2 : ∑ i, (ρ i * Matrix.mulVec A v i - ρ i * (c i * Matrix.mulVec A v i) -
        (1 / 2 : ℝ) * (ρ i * v i) + ρ i * (c i * v i) -
        (1 / 2 : ℝ) * (ρ i * (c i * (c i * v i)))) =
      ∑ i, ρ i * Matrix.mulVec A v i - ∑ i, ρ i * (c i * Matrix.mulVec A v i) -
        (1 / 2 : ℝ) * ∑ i, ρ i * v i + ∑ i, ρ i * (c i * v i) -
        (1 / 2 : ℝ) * ∑ i, ρ i * (c i * (c i * v i)) :=
    sum_five (fun i => ρ i * Matrix.mulVec A v i)
      (fun i => ρ i * (c i * Matrix.mulVec A v i))
      (fun i => ρ i * v i) (fun i => ρ i * (c i * v i))
      (fun i => ρ i * (c i * (c i * v i)))
  linarith [e1, e2, h1, h2, h3, h4, h5]

theorem theta_inj {s : ℕ} (A Θ : Matrix (Fin s) (Fin s) ℝ) (c : Fin s → ℝ)
    (hΘ : ∀ i j, Θ i j =
      (1 - c i) * (A i j - (1 / 2 : ℝ) * (if i = j then 1 - c i else 0)))
    (hA : ∀ i j : Fin s, i ≤ j → A i j = 0)
    (v : Fin s → ℝ) (hv : ∀ i, c i = 1 → v i = 0)
    (h0 : Matrix.mulVec Θ v = 0) : v = 0 := by
  have key : ∀ n : ℕ, ∀ i : Fin s, (i : ℕ) < n → v i = 0 := by
    intro n
    induction n with
    | zero =>
      intro i hi
      exact absurd hi (Nat.not_lt_zero _)
    | succ n ih =>
      intro i hi
      have hAv : Matrix.mulVec A v i = 0 := by
        have e : Matrix.mulVec A v i = ∑ j, A i j * v j := by
          first | rfl | simp [Matrix.mulVec, dotProduct]
        rw [e]
        apply Finset.sum_eq_zero
        intro j _
        by_cases hji : j < i
        · have h1 : (j : ℕ) < (i : ℕ) := hji
          have h2 : (j : ℕ) < n := by omega
          rw [ih j h2, mul_zero]
        · rw [hA i j (not_lt.mp hji), zero_mul]
      have h3 : Matrix.mulVec Θ v i = 0 := by
        first
          | exact congrFun h0 i
          | (have h := congrFun h0 i; simpa using h)
      have h5 := theta_mulVec_apply A Θ c hΘ v i
      by_cases hc : c i = 1
      · exact hv i hc
      · have hne : (1 : ℝ) - c i ≠ 0 := fun h => hc (by linarith)
        have h4 : (1 - c i) * ((1 - c i) * v i) = 0 := by
          linear_combination (-2 : ℝ) * h3 + (2 : ℝ) * h5 + (2 * (1 - c i)) * hAv
        rcases mul_eq_zero.mp h4 with h | h
        · exact absurd h hne
        · rcases mul_eq_zero.mp h with h' | h'
          · exact absurd h' hne
          · exact h'
  funext i
  exact key ((i : ℕ) + 1) i (Nat.lt_succ_self _)

theorem exists_preimage_of_inj {V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (f : V →ₗ[ℝ] V) (W : Submodule ℝ V)
    (hW : ∀ v ∈ W, f v ∈ W) (hinj : ∀ v ∈ W, f v = 0 → v = 0)
    (w : V) (hw : w ∈ W) : ∃ v ∈ W, f v = w := by
  have hinj' : Function.Injective (f.restrict hW) := by
    intro x y hxy
    have h2 : f x.1 = f y.1 := by
      have h := congrArg Subtype.val hxy
      first
        | exact h
        | simpa using h
    have h1 : f (x.1 - y.1) = 0 := by
      first
        | rw [map_sub, h2, sub_self]
        | rw [LinearMap.map_sub, h2, sub_self]
    have hmem : x.1 - y.1 ∈ W := by
      first
        | exact W.sub_mem x.2 y.2
        | exact sub_mem x.2 y.2
    have h3 := hinj (x.1 - y.1) hmem h1
    exact Subtype.ext (sub_eq_zero.mp h3)
  have hsurj : Function.Surjective (f.restrict hW) := by
    first
      | exact LinearMap.surjective_of_injective hinj'
      | exact LinearMap.injective_iff_surjective.mp hinj'
      | exact (LinearEquiv.ofInjectiveEndo _ hinj').surjective
  obtain ⟨v, hv⟩ := hsurj ⟨w, hw⟩
  refine ⟨v.1, v.2, ?_⟩
  have h := congrArg Subtype.val hv
  first
    | exact h
    | simpa using h

theorem core {s : ℕ} (A Θ : Matrix (Fin s) (Fin s) ℝ) (c b : Fin s → ℝ)
    (hΘ : ∀ i j, Θ i j =
      (1 - c i) * (A i j - (1 / 2 : ℝ) * (if i = j then 1 - c i else 0)))
    (hA : ∀ i j : Fin s, i ≤ j → A i j = 0)
    (hb1 : ∑ i, b i = 1) (hb2 : ∑ i, b i * c i = 1 / 2)
    (N : Submodule ℝ (Fin s → ℝ))
    (hNA : ∀ ρ : Fin s → ℝ, ρ ∈ N → Matrix.vecMul ρ A ∈ N)
    (hNC : ∀ ρ : Fin s → ℝ, ρ ∈ N → ρ * c ∈ N)
    (hN1 : ∀ ρ : Fin s → ℝ, ρ ∈ N → ∑ i, ρ i = 0) :
    Matrix.vecMul b Θ ∉ N := by
  intro hb
  have hWΘ : ∀ v ∈ Wsub N c, Matrix.mulVec Θ v ∈ Wsub N c := by
    intro v hv
    have hv' := (mem_Wsub N c v).mp hv
    refine (mem_Wsub N c (Matrix.mulVec Θ v)).mpr
      ⟨K_theta A Θ c hΘ N hNA hNC v hv'.1, ?_⟩
    intro i hi
    rw [theta_mulVec_apply A Θ c hΘ v i, hi]
    ring
  have hinj : ∀ v ∈ Wsub N c, Matrix.mulVec Θ v = 0 → v = 0 := by
    intro v hv h0
    have hv' := (mem_Wsub N c v).mp hv
    exact theta_inj A Θ c hΘ hA v hv'.2 h0
  have hw : (fun i : Fin s => 1 - c i) ∈ Wsub N c := by
    refine (mem_Wsub N c (fun i : Fin s => 1 - c i)).mpr ⟨?_, ?_⟩
    · intro ρ hρ
      have h1 : ∑ i, ρ i = 0 := hN1 ρ hρ
      have h2 : ∑ i, (ρ * c) i = 0 := hN1 (ρ * c) (hNC ρ hρ)
      have e : ∑ i, ρ i * (1 - c i) = ∑ i, (ρ i - (ρ * c) i) := by
        apply Finset.sum_congr rfl
        intro i _
        show ρ i * (1 - c i) = ρ i - ρ i * c i
        ring
      have e2 : ∑ i, (ρ i - (ρ * c) i) = ∑ i, ρ i - ∑ i, (ρ * c) i := by
        rw [Finset.sum_sub_distrib]
      show ∑ i, ρ i * (1 - c i) = 0
      linarith [e, e2, h1, h2]
    · intro i hi
      show 1 - c i = 0
      linarith
  have hW' : ∀ v ∈ Wsub N c, (Matrix.mulVecLin Θ) v ∈ Wsub N c := by
    intro v hv
    first
      | exact hWΘ v hv
      | (rw [Matrix.mulVecLin_apply]; exact hWΘ v hv)
  have hinj' : ∀ v ∈ Wsub N c, (Matrix.mulVecLin Θ) v = 0 → v = 0 := by
    intro v hv h
    apply hinj v hv
    first
      | exact h
      | (rw [Matrix.mulVecLin_apply] at h; exact h)
  obtain ⟨v, hvW, hv⟩ := exists_preimage_of_inj (Matrix.mulVecLin Θ) (Wsub N c) hW' hinj'
    (fun i : Fin s => 1 - c i) hw
  have hv2 : Matrix.mulVec Θ v = fun i : Fin s => 1 - c i := by
    first
      | exact hv
      | (rw [Matrix.mulVecLin_apply] at hv; exact hv)
  have hv' := (mem_Wsub N c v).mp hvW
  have h1 : ∑ i, b i * Matrix.mulVec Θ v i = 0 := by
    rw [dot_mulVec b v Θ]
    exact hv'.1 (Matrix.vecMul b Θ) hb
  have h2 : ∑ i, b i * Matrix.mulVec Θ v i = ∑ i, (b i - b i * c i) := by
    apply Finset.sum_congr rfl
    intro i _
    have hvi : Matrix.mulVec Θ v i = 1 - c i := congrFun hv2 i
    rw [hvi]
    ring
  have h3 : ∑ i, (b i - b i * c i) = ∑ i, b i - ∑ i, b i * c i := by
    rw [Finset.sum_sub_distrib]
  linarith [h1, h2, h3, hb1, hb2]

theorem main : Blueprint12.C4_1 := by
  unfold Blueprint12.C4_1
  intro s A b
  constructor
  · intro hA hord N hNA hNC hN1
    have hN1' : ∀ ρ : Fin s → ℝ, ρ ∈ N → ∑ i, ρ i = 0 := by
      intro ρ hρ
      exact (dot_one ρ).symm.trans (hN1 ρ hρ)
    exact core A (Blueprint12.Theta A) (Spec12.nodes A) b (theta_apply A) hA
      (ord_one A b hord) (ord_two A b hord) N hNA hNC hN1'
  · exact identity A b
-- END of the proposed text

end T12_4_1
