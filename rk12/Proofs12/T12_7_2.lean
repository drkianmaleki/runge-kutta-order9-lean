/-
Task T12-7.2 (track 12): merging equal rows, deleting a last stage of weight 0
Claim: Blueprint12.C7_2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec7

set_option autoImplicit false

namespace T12_7_2

-- BEGIN of the proposed text
theorem phi_leaf {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : Fin s) :
    Spec12.Phi A RK.BTree.leaf k = 1 := by
  first
    | rfl
    | simp [Spec12.Phi]

theorem phi_graft {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t u : RK.BTree) (k : Fin s) :
    Spec12.Phi A (RK.BTree.graft t u) k
      = Spec12.Phi A t k * ∑ l : Fin s, A k l * Spec12.Phi A u l := by
  first
    | rfl
    | simp [Spec12.Phi, Matrix.mulVec, dotProduct]

/-- The stage vectors of the small tableau are the restrictions of the old ones. -/
theorem phi_restrict {n1 n2 : ℕ} (A : Matrix (Fin n2) (Fin n2) ℝ)
    (A' : Matrix (Fin n1) (Fin n1) ℝ) (e : Fin n1 → Fin n2)
    (h : ∀ (u : RK.BTree) (k : Fin n1),
      ∑ l : Fin n1, A' k l * Spec12.Phi A u (e l)
        = ∑ x : Fin n2, A (e k) x * Spec12.Phi A u x) :
    ∀ (t : RK.BTree) (k : Fin n1), Spec12.Phi A' t k = Spec12.Phi A t (e k) := by
  intro t
  induction t with
  | leaf =>
    intro k
    exact (phi_leaf A' k).trans (phi_leaf A (e k)).symm
  | graft t u iht ihu =>
    intro k
    rw [phi_graft, phi_graft, iht k, ← h u k]
    congr 1
    apply Finset.sum_congr rfl
    intro l _
    rw [ihu l]

/-- The order conditions carry over. -/
theorem order_transfer {n1 n2 p : ℕ} (A : Matrix (Fin n2) (Fin n2) ℝ) (b : Fin n2 → ℝ)
    (A' : Matrix (Fin n1) (Fin n1) ℝ) (b' : Fin n1 → ℝ) (e : Fin n1 → Fin n2)
    (hΦ : ∀ (t : RK.BTree) (k : Fin n1), Spec12.Phi A' t k = Spec12.Phi A t (e k))
    (hb : ∀ t : RK.BTree,
      ∑ l : Fin n1, b' l * Spec12.Phi A t (e l) = ∑ x : Fin n2, b x * Spec12.Phi A t x)
    (hO : Spec12.HasOrder A b p) : Spec12.HasOrder A' b' p := by
  intro t ht
  have h1 : ∑ x : Fin n2, b x * Spec12.Phi A t x = 1 / (t.gamma : ℝ) := hO t ht
  have h2 : ∑ l : Fin n1, b' l * Spec12.Phi A' t l
      = ∑ l : Fin n1, b' l * Spec12.Phi A t (e l) := by
    apply Finset.sum_congr rfl
    intro l _
    rw [hΦ t l]
  exact h2.trans ((hb t).trans h1)

/-- Equal rows give equal entries of every stage vector. -/
theorem phi_eq_rows {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) (i j : Fin n) (hrow : A i = A j)
    (t : RK.BTree) : Spec12.Phi A t i = Spec12.Phi A t j := by
  induction t with
  | leaf =>
    exact (phi_leaf A i).trans (phi_leaf A j).symm
  | graft t u iht _ =>
    rw [phi_graft, phi_graft, iht]
    have h : ∀ l : Fin n, A i l = A j l := fun l => congrFun hrow l
    congr 1
    apply Finset.sum_congr rfl
    intro l _
    rw [h l]

/-! ### Part (a): deleting the last stage -/

theorem split_last {s : ℕ} (g : Fin (s + 1) → ℝ) (h : g (Fin.last s) = 0) :
    ∑ l : Fin s, g (Fin.castSucc l) = ∑ x : Fin (s + 1), g x := by
  have h1 : ∑ x : Fin (s + 1), g x = ∑ l : Fin s, g (Fin.castSucc l) + g (Fin.last s) :=
    Fin.sum_univ_castSucc g
  rw [h1, h, add_zero]

theorem castSucc_mono {s : ℕ} (k l : Fin s) (hkl : k ≤ l) :
    Fin.castSucc k ≤ Fin.castSucc l := by
  first
    | exact Fin.castSucc_le_castSucc_iff.mpr hkl
    | exact hkl
    | (rw [Fin.le_def] at hkl ⊢; simpa using hkl)

theorem caseA_core {s p : ℕ} (A : Matrix (Fin (s + 1)) (Fin (s + 1)) ℝ) (b : Fin (s + 1) → ℝ)
    (A' : Matrix (Fin s) (Fin s) ℝ) (b' : Fin s → ℝ)
    (hA' : ∀ (k l : Fin s), A' k l = A (Fin.castSucc k) (Fin.castSucc l))
    (hb' : ∀ (l : Fin s), b' l = b (Fin.castSucc l))
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b p) (hb : b (Fin.last s) = 0) :
    Spec12.Explicit A' ∧ Spec12.HasOrder A' b' p := by
  constructor
  · intro k l hkl
    rw [hA' k l]
    exact hE (Fin.castSucc k) (Fin.castSucc l) (castSucc_mono k l hkl)
  · have hΦ : ∀ (t : RK.BTree) (k : Fin s),
        Spec12.Phi A' t k = Spec12.Phi A t (Fin.castSucc k) := by
      refine phi_restrict A A' Fin.castSucc ?_
      intro u k
      have h2 : A (Fin.castSucc k) (Fin.last s) = 0 :=
        hE (Fin.castSucc k) (Fin.last s) (Fin.le_last _)
      have h0 : A (Fin.castSucc k) (Fin.last s) * Spec12.Phi A u (Fin.last s) = 0 := by
        rw [h2, zero_mul]
      have h3 : ∑ l : Fin s, A (Fin.castSucc k) (Fin.castSucc l)
            * Spec12.Phi A u (Fin.castSucc l)
          = ∑ x : Fin (s + 1), A (Fin.castSucc k) x * Spec12.Phi A u x :=
        split_last (fun x => A (Fin.castSucc k) x * Spec12.Phi A u x) h0
      calc ∑ l : Fin s, A' k l * Spec12.Phi A u (Fin.castSucc l)
          = ∑ l : Fin s, A (Fin.castSucc k) (Fin.castSucc l)
              * Spec12.Phi A u (Fin.castSucc l) := by
            apply Finset.sum_congr rfl
            intro l _
            rw [hA' k l]
        _ = ∑ x : Fin (s + 1), A (Fin.castSucc k) x * Spec12.Phi A u x := h3
    have hbb : ∀ t : RK.BTree,
        ∑ l : Fin s, b' l * Spec12.Phi A t (Fin.castSucc l)
          = ∑ x : Fin (s + 1), b x * Spec12.Phi A t x := by
      intro t
      have h0 : b (Fin.last s) * Spec12.Phi A t (Fin.last s) = 0 := by
        rw [hb, zero_mul]
      have h3 : ∑ l : Fin s, b (Fin.castSucc l) * Spec12.Phi A t (Fin.castSucc l)
          = ∑ x : Fin (s + 1), b x * Spec12.Phi A t x :=
        split_last (fun x => b x * Spec12.Phi A t x) h0
      calc ∑ l : Fin s, b' l * Spec12.Phi A t (Fin.castSucc l)
          = ∑ l : Fin s, b (Fin.castSucc l) * Spec12.Phi A t (Fin.castSucc l) := by
            apply Finset.sum_congr rfl
            intro l _
            rw [hb' l]
        _ = ∑ x : Fin (s + 1), b x * Spec12.Phi A t x := h3
    exact order_transfer A b A' b' Fin.castSucc hΦ hbb hO

theorem caseA {s p : ℕ} (A : Matrix (Fin (s + 1)) (Fin (s + 1)) ℝ) (b : Fin (s + 1) → ℝ)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b p) (hb : b (Fin.last s) = 0) :
    ∃ (A' : Matrix (Fin s) (Fin s) ℝ) (b' : Fin s → ℝ),
      Spec12.Explicit A' ∧ Spec12.HasOrder A' b' p :=
  ⟨(fun k l => A (Fin.castSucc k) (Fin.castSucc l)), (fun l => b (Fin.castSucc l)),
    caseA_core A b (fun k l => A (Fin.castSucc k) (Fin.castSucc l))
      (fun l => b (Fin.castSucc l)) (fun _ _ => rfl) (fun _ => rfl) hE hO hb⟩

/-! ### Part (b): merging two equal rows -/

theorem succAbove_val {s : ℕ} (j : Fin (s + 1)) (l : Fin s) :
    ((j.succAbove l : Fin (s + 1)) : ℕ)
      = if (l : ℕ) < (j : ℕ) then (l : ℕ) else (l : ℕ) + 1 := by
  by_cases h : (l : ℕ) < (j : ℕ)
  · have h' : Fin.castSucc l < j := by
      first
        | exact h
        | (rw [Fin.lt_def]; simpa using h)
    have e1 : j.succAbove l = Fin.castSucc l := by
      first
        | exact Fin.succAbove_of_castSucc_lt j l h'
        | exact if_pos h'
        | simp [Fin.succAbove, h']
    have e2 : ((Fin.castSucc l : Fin (s + 1)) : ℕ) = (l : ℕ) := by
      first
        | rfl
        | simp
    rw [e1, e2, if_pos h]
  · have h' : ¬ Fin.castSucc l < j := by
      first
        | exact h
        | (rw [Fin.lt_def]; simpa using h)
    have e1 : j.succAbove l = Fin.succ l := by
      first
        | exact if_neg h'
        | simp [Fin.succAbove, h']
        | exact Fin.succAbove_of_le_castSucc j l (not_lt.mp h')
    have e2 : ((Fin.succ l : Fin (s + 1)) : ℕ) = (l : ℕ) + 1 := by
      first
        | rfl
        | simp
    rw [e1, e2, if_neg h]

theorem succAbove_mono {s : ℕ} (j : Fin (s + 1)) (k l : Fin s) (hkl : k ≤ l) :
    j.succAbove k ≤ j.succAbove l := by
  have h0 : (k : ℕ) ≤ (l : ℕ) := by
    first
      | exact hkl
      | exact Fin.le_def.mp hkl
  rw [Fin.le_def, succAbove_val, succAbove_val]
  split_ifs <;> omega

theorem exists_i0 {s : ℕ} (i j : Fin (s + 1)) (hij : i < j) :
    ∃ i0 : Fin s, j.succAbove i0 = i := by
  have h1 : (i : ℕ) < (j : ℕ) := by
    first
      | exact hij
      | exact Fin.lt_def.mp hij
  have h2 : (j : ℕ) < s + 1 := j.isLt
  have h3 : (i : ℕ) < s := by omega
  refine ⟨⟨(i : ℕ), h3⟩, ?_⟩
  apply Fin.ext
  rw [succAbove_val]
  first
    | exact if_pos h1
    | simp [h1]

theorem merge_sum {s : ℕ} (j : Fin (s + 1)) (i0 : Fin s) (r v : Fin (s + 1) → ℝ)
    (hv : v (j.succAbove i0) = v j) :
    ∑ l : Fin s, (r (j.succAbove l) + (if l = i0 then r j else 0)) * v (j.succAbove l)
      = ∑ x : Fin (s + 1), r x * v x := by
  have h1 : ∑ x : Fin (s + 1), r x * v x
      = r j * v j + ∑ l : Fin s, r (j.succAbove l) * v (j.succAbove l) := by
    first
      | exact Fin.sum_univ_succAbove (fun x => r x * v x) j
      | exact Fin.sum_univ_succAbove _ j
  have h2 : ∀ l : Fin s,
      (r (j.succAbove l) + (if l = i0 then r j else 0)) * v (j.succAbove l)
        = r (j.succAbove l) * v (j.succAbove l)
          + (if l = i0 then r j * v (j.succAbove l) else 0) := by
    intro l
    split_ifs <;> ring
  have h3 : ∑ l : Fin s, (if l = i0 then r j * v (j.succAbove l) else 0)
      = r j * v (j.succAbove i0) := by
    first
      | simp
      | (rw [Finset.sum_ite_eq']; simp)
      | (rw [Finset.sum_eq_single i0 (fun l _ hl => if_neg hl)
          (fun h => absurd (Finset.mem_univ i0) h), if_pos rfl])
  calc ∑ l : Fin s, (r (j.succAbove l) + (if l = i0 then r j else 0)) * v (j.succAbove l)
      = ∑ l : Fin s, (r (j.succAbove l) * v (j.succAbove l)
          + (if l = i0 then r j * v (j.succAbove l) else 0)) :=
        Finset.sum_congr rfl (fun l _ => h2 l)
    _ = ∑ l : Fin s, r (j.succAbove l) * v (j.succAbove l)
          + ∑ l : Fin s, (if l = i0 then r j * v (j.succAbove l) else 0) :=
        Finset.sum_add_distrib
    _ = ∑ x : Fin (s + 1), r x * v x := by
        rw [h3, h1, hv]
        ring

theorem caseB_core {s p : ℕ} (A : Matrix (Fin (s + 1)) (Fin (s + 1)) ℝ) (b : Fin (s + 1) → ℝ)
    (i j : Fin (s + 1)) (i0 : Fin s)
    (A' : Matrix (Fin s) (Fin s) ℝ) (b' : Fin s → ℝ)
    (hA' : ∀ (k l : Fin s), A' k l
      = A (j.succAbove k) (j.succAbove l) + (if l = i0 then A (j.succAbove k) j else 0))
    (hb' : ∀ (l : Fin s), b' l = b (j.succAbove l) + (if l = i0 then b j else 0))
    (hi0 : j.succAbove i0 = i) (hij : i < j) (hrow : A i = A j)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b p) :
    Spec12.Explicit A' ∧ Spec12.HasOrder A' b' p := by
  have hv : ∀ t : RK.BTree, Spec12.Phi A t (j.succAbove i0) = Spec12.Phi A t j := by
    intro t
    rw [hi0]
    exact phi_eq_rows A i j hrow t
  constructor
  · intro k l hkl
    have hmono : j.succAbove k ≤ j.succAbove l := succAbove_mono j k l hkl
    have h1 : A (j.succAbove k) (j.succAbove l) = 0 :=
      hE (j.succAbove k) (j.succAbove l) hmono
    have h2 : (if l = i0 then A (j.succAbove k) j else 0) = 0 := by
      by_cases h : l = i0
      · rw [if_pos h]
        have h4 : j.succAbove l = i := by
          rw [h]
          exact hi0
        have h5 : j.succAbove k ≤ j :=
          le_of_lt (lt_of_le_of_lt (le_trans hmono (le_of_eq h4)) hij)
        exact hE (j.succAbove k) j h5
      · rw [if_neg h]
    rw [hA' k l, h1, h2, add_zero]
  · have hΦ : ∀ (t : RK.BTree) (k : Fin s),
        Spec12.Phi A' t k = Spec12.Phi A t (j.succAbove k) := by
      refine phi_restrict A A' j.succAbove ?_
      intro u k
      calc ∑ l : Fin s, A' k l * Spec12.Phi A u (j.succAbove l)
          = ∑ l : Fin s, (A (j.succAbove k) (j.succAbove l)
              + (if l = i0 then A (j.succAbove k) j else 0))
                * Spec12.Phi A u (j.succAbove l) := by
            apply Finset.sum_congr rfl
            intro l _
            rw [hA' k l]
        _ = ∑ x : Fin (s + 1), A (j.succAbove k) x * Spec12.Phi A u x :=
            merge_sum j i0 (A (j.succAbove k)) (Spec12.Phi A u) (hv u)
    have hbb : ∀ t : RK.BTree,
        ∑ l : Fin s, b' l * Spec12.Phi A t (j.succAbove l)
          = ∑ x : Fin (s + 1), b x * Spec12.Phi A t x := by
      intro t
      calc ∑ l : Fin s, b' l * Spec12.Phi A t (j.succAbove l)
          = ∑ l : Fin s, (b (j.succAbove l) + (if l = i0 then b j else 0))
                * Spec12.Phi A t (j.succAbove l) := by
            apply Finset.sum_congr rfl
            intro l _
            rw [hb' l]
        _ = ∑ x : Fin (s + 1), b x * Spec12.Phi A t x :=
            merge_sum j i0 b (Spec12.Phi A t) (hv t)
    exact order_transfer A b A' b' j.succAbove hΦ hbb hO

theorem caseB {s p : ℕ} (A : Matrix (Fin (s + 1)) (Fin (s + 1)) ℝ) (b : Fin (s + 1) → ℝ)
    (hE : Spec12.Explicit A) (hO : Spec12.HasOrder A b p)
    (i j : Fin (s + 1)) (hij : i < j) (hrow : A i = A j) :
    ∃ (A' : Matrix (Fin s) (Fin s) ℝ) (b' : Fin s → ℝ),
      Spec12.Explicit A' ∧ Spec12.HasOrder A' b' p := by
  obtain ⟨i0, hi0⟩ := exists_i0 i j hij
  exact ⟨(fun k l => A (j.succAbove k) (j.succAbove l)
        + (if l = i0 then A (j.succAbove k) j else 0)),
    (fun l => b (j.succAbove l) + (if l = i0 then b j else 0)),
    caseB_core A b i j i0
      (fun k l => A (j.succAbove k) (j.succAbove l)
        + (if l = i0 then A (j.succAbove k) j else 0))
      (fun l => b (j.succAbove l) + (if l = i0 then b j else 0))
      (fun _ _ => rfl) (fun _ => rfl) hi0 hij hrow hE hO⟩

theorem main : Blueprint12.C7_2 := by
  unfold Blueprint12.C7_2
  intro s p A b hE hO h
  rcases h with hb | ⟨i, j, hij, hrow⟩
  · exact caseA A b hE hO hb
  · rcases lt_trichotomy i j with h | h | h
    · exact caseB A b hE hO i j h hrow
    · exact absurd h hij
    · exact caseB A b hE hO j i h hrow.symm
-- END of the proposed text

end T12_7_2
