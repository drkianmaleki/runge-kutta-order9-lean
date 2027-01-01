/-
Task T12-0.1 (track 12): the two definitions of order agree: lists of rationals (track 13) and real matrices (track 12)
Claim: Blueprint12.C0_1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_0_1

-- BEGIN of the proposed text
/-- The rational stage vector, indexed by `Fin s`. -/
noncomputable def phiQ {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) : RK.BTree → Fin s → ℚ
  | RK.BTree.leaf => fun _ => 1
  | RK.BTree.graft t u => fun i => phiQ A t i * ∑ j : Fin s, A i j * phiQ A u j

theorem phiQ_leaf_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (i : Fin s) :
    phiQ A RK.BTree.leaf i = 1 := by
  first | rfl | simp [phiQ]

theorem phiQ_graft_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (t u : RK.BTree) (i : Fin s) :
    phiQ A (RK.BTree.graft t u) i = phiQ A t i * ∑ j : Fin s, A i j * phiQ A u j := by
  first | rfl | simp [phiQ]

/-! ### Equations of the list functions -/

theorem dot_nil (m : List ℚ) : RK.dot [] m = 0 := by
  first | rfl | simp [RK.dot]

theorem dot_cons (a b : ℚ) (l m : List ℚ) :
    RK.dot (a :: l) (b :: m) = a * b + RK.dot l m := by
  first | rfl | simp [RK.dot]

theorem had_nil (m : List ℚ) : RK.had [] m = [] := by
  first | rfl | simp [RK.had]

theorem had_cons (a b : ℚ) (l m : List ℚ) :
    RK.had (a :: l) (b :: m) = a * b :: RK.had l m := by
  first | rfl | simp [RK.had]

theorem Phi_leaf (L : List (List ℚ)) :
    RK.Phi L RK.BTree.leaf = List.map (fun _ => (1 : ℚ)) L := by
  first | rfl | simp [RK.Phi]

theorem Phi_graft (L : List (List ℚ)) (t u : RK.BTree) :
    RK.Phi L (RK.BTree.graft t u) = RK.had (RK.Phi L t) (RK.matVec L (RK.Phi L u)) := by
  first | rfl | simp [RK.Phi]

/-! ### `List.ofFn` -/

theorem ofFn_zero' {α : Type} (f : Fin 0 → α) : List.ofFn f = [] := by
  first | exact List.ofFn_zero | exact List.ofFn_zero _ | simp | rfl

theorem ofFn_succ' {α : Type} {n : ℕ} (f : Fin (n + 1) → α) :
    List.ofFn f = f 0 :: List.ofFn (fun i : Fin n => f i.succ) := by
  first
    | exact List.ofFn_succ
    | exact List.ofFn_succ _
    | rw [List.ofFn_succ]
    | simp [List.ofFn_succ]

theorem dot_ofFn : ∀ (n : ℕ) (x y : Fin n → ℚ),
    RK.dot (List.ofFn x) (List.ofFn y) = ∑ i : Fin n, x i * y i := by
  intro n
  induction n with
  | zero =>
    intro x y
    rw [ofFn_zero' x, dot_nil]
    first | done | simp | exact (Fin.sum_univ_zero _).symm | rfl
  | succ n ih =>
    intro x y
    rw [ofFn_succ' x, ofFn_succ' y, dot_cons, ih]
    first
      | done
      | exact (Fin.sum_univ_succ (fun i => x i * y i)).symm
      | rw [Fin.sum_univ_succ]
      | simp [Fin.sum_univ_succ]

theorem had_ofFn : ∀ (n : ℕ) (x y : Fin n → ℚ),
    RK.had (List.ofFn x) (List.ofFn y) = List.ofFn (fun i : Fin n => x i * y i) := by
  intro n
  induction n with
  | zero =>
    intro x y
    rw [ofFn_zero' x, had_nil]
    first | done | exact (ofFn_zero' _).symm | simp
  | succ n ih =>
    intro x y
    rw [ofFn_succ' x, ofFn_succ' y, had_cons, ih]
    first
      | done
      | exact (ofFn_succ' (fun i => x i * y i)).symm
      | simp [List.ofFn_succ]

theorem map_ofFn' {α β : Type} (g : α → β) : ∀ (n : ℕ) (f : Fin n → α) (h : Fin n → β),
    (∀ i : Fin n, g (f i) = h i) → List.map g (List.ofFn f) = List.ofFn h := by
  intro n
  induction n with
  | zero =>
    intro f h _
    rw [ofFn_zero' f, ofFn_zero' h]
    first | done | rfl | simp
  | succ n ih =>
    intro f h hh
    rw [ofFn_succ' f, ofFn_succ' h]
    show g (f 0) :: List.map g (List.ofFn (fun i : Fin n => f i.succ))
        = h 0 :: List.ofFn (fun i : Fin n => h i.succ)
    rw [hh 0, ih (fun i : Fin n => f i.succ) (fun i : Fin n => h i.succ) (fun i => hh i.succ)]

theorem matVec_ofFn (m n : ℕ) (A : Fin m → Fin n → ℚ) (x : Fin n → ℚ) :
    RK.matVec (List.ofFn (fun i : Fin m => List.ofFn (fun j : Fin n => A i j))) (List.ofFn x)
      = List.ofFn (fun i : Fin m => ∑ j : Fin n, A i j * x j) := by
  show List.map (fun row => RK.dot row (List.ofFn x))
      (List.ofFn (fun i : Fin m => List.ofFn (fun j : Fin n => A i j)))
      = List.ofFn (fun i : Fin m => ∑ j : Fin n, A i j * x j)
  refine map_ofFn' _ m _ _ ?_
  intro i
  exact dot_ofFn n (fun j => A i j) x

theorem getD_ofFn {α : Type} (d : α) : ∀ (n : ℕ) (f : Fin n → α) (i : ℕ) (hi : i < n),
    (List.ofFn f).getD i d = f ⟨i, hi⟩ := by
  intro n
  induction n with
  | zero =>
    intro f i hi
    first | omega | exact absurd hi (Nat.not_lt_zero i)
  | succ n ih =>
    intro f i hi
    rw [ofFn_succ' f]
    cases i with
    | zero => first | rfl | simp
    | succ k =>
      have h := ih (fun j : Fin n => f j.succ) k (by omega)
      first | exact h | (simp; exact h) | simpa using h

/-! ### The rational stage vector on lists -/

theorem Phi_ofFn {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (t : RK.BTree) :
    RK.Phi (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))) t
      = List.ofFn (phiQ A t) := by
  induction t with
  | leaf =>
    rw [Phi_leaf]
    refine map_ofFn' _ s _ _ ?_
    intro i
    first | rfl | exact (phiQ_leaf_apply A i).symm
  | graft t u iht ihu =>
    have h1 : RK.matVec (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
        (List.ofFn (phiQ A u))
        = List.ofFn (fun i : Fin s => ∑ j : Fin s, A i j * phiQ A u j) :=
      matVec_ofFn s s A (phiQ A u)
    have h2 : RK.had (List.ofFn (phiQ A t))
        (List.ofFn (fun i : Fin s => ∑ j : Fin s, A i j * phiQ A u j))
        = List.ofFn (fun i : Fin s => phiQ A t i * ∑ j : Fin s, A i j * phiQ A u j) :=
      had_ofFn s _ _
    have h3 : phiQ A (RK.BTree.graft t u)
        = (fun i : Fin s => phiQ A t i * ∑ j : Fin s, A i j * phiQ A u j) := by
      first | rfl | (funext i; exact phiQ_graft_apply A t u i)
    rw [Phi_graft, iht, ihu, h1, h2, h3]

/-! ### The real stage vector is the cast of the rational one -/

theorem specPhi_leaf_apply {s : ℕ} (B : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Spec12.Phi B RK.BTree.leaf i = 1 := by
  first | rfl | simp [Spec12.Phi]

theorem specPhi_graft_apply {s : ℕ} (B : Matrix (Fin s) (Fin s) ℝ) (t u : RK.BTree)
    (i : Fin s) :
    Spec12.Phi B (RK.BTree.graft t u) i
      = Spec12.Phi B t i * ∑ j : Fin s, B i j * Spec12.Phi B u j := by
  first | rfl | simp [Spec12.Phi, Matrix.mulVec, dotProduct]

theorem map_cast_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (i j : Fin s) :
    (A.map (fun x : ℚ => (x : ℝ))) i j = ((A i j : ℚ) : ℝ) := by
  first | rfl | simp [Matrix.map_apply] | simp

theorem Phi_cast {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (B : Matrix (Fin s) (Fin s) ℝ)
    (hB : ∀ i j : Fin s, B i j = ((A i j : ℚ) : ℝ)) (t : RK.BTree) :
    ∀ i : Fin s, Spec12.Phi B t i = ((phiQ A t i : ℚ) : ℝ) := by
  induction t with
  | leaf =>
    intro i
    rw [specPhi_leaf_apply, phiQ_leaf_apply]
    first | done | exact Rat.cast_one.symm | simp | norm_num
  | graft t u iht ihu =>
    intro i
    have h1 : ∀ j : Fin s,
        B i j * Spec12.Phi B u j = ((A i j * phiQ A u j : ℚ) : ℝ) := by
      intro j
      rw [hB i j, ihu j]
      first | done | exact (Rat.cast_mul _ _).symm | (push_cast; done) | simp | norm_num
    have h2 : (∑ j : Fin s, B i j * Spec12.Phi B u j)
        = ∑ j : Fin s, ((A i j * phiQ A u j : ℚ) : ℝ) :=
      Finset.sum_congr rfl (fun j _ => h1 j)
    rw [specPhi_graft_apply, phiQ_graft_apply, iht i, h2]
    first
      | done
      | (push_cast; done)
      | (push_cast; rfl)
      | norm_cast
      | (rw [Rat.cast_mul, Rat.cast_sum]; done)
      | simp

/-! ### Order conditions -/

theorem cond_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (b : Fin s → ℚ) (t : RK.BTree) :
    RK.OrderCond
        (RK.Tableau.mk
          (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
          (List.ofFn b)) t ↔
      ((∑ i : Fin s, ((b i : ℚ) : ℝ) * Spec12.Phi (A.map (fun x : ℚ => (x : ℝ))) t i)
        = 1 / (t.gamma : ℝ)) := by
  have hL : RK.dot (List.ofFn b)
      (RK.Phi (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))) t)
      = ∑ i : Fin s, b i * phiQ A t i := by
    rw [Phi_ofFn A t]
    first | done | exact dot_ofFn s b (phiQ A t)
  have hpt : ∀ i : Fin s,
      ((b i : ℚ) : ℝ) * Spec12.Phi (A.map (fun x : ℚ => (x : ℝ))) t i
        = ((b i * phiQ A t i : ℚ) : ℝ) := by
    intro i
    rw [Phi_cast A (A.map (fun x : ℚ => (x : ℝ))) (map_cast_apply A) t i]
    first | done | exact (Rat.cast_mul _ _).symm | (push_cast; done) | simp | norm_num
  have hsum : (∑ i : Fin s, ((b i : ℚ) : ℝ) * Spec12.Phi (A.map (fun x : ℚ => (x : ℝ))) t i)
      = ∑ i : Fin s, ((b i * phiQ A t i : ℚ) : ℝ) :=
    Finset.sum_congr rfl (fun i _ => hpt i)
  have hcs : (∑ i : Fin s, ((b i * phiQ A t i : ℚ) : ℝ))
      = ((∑ i : Fin s, b i * phiQ A t i : ℚ) : ℝ) := by
    first | exact (Rat.cast_sum _ _).symm | (push_cast; done) | (push_cast; rfl) | simp
  have hR : (∑ i : Fin s, ((b i : ℚ) : ℝ) * Spec12.Phi (A.map (fun x : ℚ => (x : ℝ))) t i)
      = ((∑ i : Fin s, b i * phiQ A t i : ℚ) : ℝ) := hsum.trans hcs
  have hG : (1 / (t.gamma : ℝ)) = ((1 / (t.gamma : ℚ) : ℚ) : ℝ) := by
    first | (push_cast; done) | (push_cast; rfl) | simp | norm_num
  constructor
  · intro h
    have h0 : RK.dot (List.ofFn b)
        (RK.Phi (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))) t)
        = 1 / (t.gamma : ℚ) := h
    have h' : (∑ i : Fin s, b i * phiQ A t i) = 1 / (t.gamma : ℚ) := hL.symm.trans h0
    have h2 : ((∑ i : Fin s, b i * phiQ A t i : ℚ) : ℝ) = ((1 / (t.gamma : ℚ) : ℚ) : ℝ) := by
      rw [h']
    exact hR.trans (h2.trans hG.symm)
  · intro h
    have h' : ((∑ i : Fin s, b i * phiQ A t i : ℚ) : ℝ) = ((1 / (t.gamma : ℚ) : ℚ) : ℝ) :=
      hR.symm.trans (h.trans hG)
    have h'' : (∑ i : Fin s, b i * phiQ A t i) = 1 / (t.gamma : ℚ) := by
      first | exact Rat.cast_injective h' | exact_mod_cast h'
    have h0 : RK.dot (List.ofFn b)
        (RK.Phi (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))) t)
        = 1 / (t.gamma : ℚ) := hL.trans h''
    exact h0

theorem order_iff {s : ℕ} (p : ℕ) (A : Matrix (Fin s) (Fin s) ℚ) (b : Fin s → ℚ) :
    RK.HasOrder
        (RK.Tableau.mk
          (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
          (List.ofFn b)) p ↔
      Spec12.HasOrder (A.map (fun x : ℚ => (x : ℝ))) (fun i : Fin s => ((b i : ℚ) : ℝ)) p := by
  constructor
  · intro h t ht
    exact (cond_iff A b t).mp (h t ht)
  · intro h t ht
    exact (cond_iff A b t).mpr (h t ht)

/-! ### Explicitness -/

theorem entry_ofFn {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (i j : ℕ) (hi : i < s)
    (hj : j < s) :
    RK.entry (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))) i j
      = A ⟨i, hi⟩ ⟨j, hj⟩ := by
  have h1 : (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).getD i
      ([] : List ℚ) = List.ofFn (fun j : Fin s => A ⟨i, hi⟩ j) :=
    getD_ofFn ([] : List ℚ) s (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)) i hi
  have h2 : (List.ofFn (fun j : Fin s => A ⟨i, hi⟩ j)).getD j (0 : ℚ) = A ⟨i, hi⟩ ⟨j, hj⟩ :=
    getD_ofFn (0 : ℚ) s (fun j : Fin s => A ⟨i, hi⟩ j) j hj
  show ((List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).getD i
      ([] : List ℚ)).getD j (0 : ℚ) = A ⟨i, hi⟩ ⟨j, hj⟩
  rw [h1]
  exact h2

theorem explicit_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℚ) (b : Fin s → ℚ) :
    RK.Explicit
        (RK.Tableau.mk
          (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
          (List.ofFn b)) ↔
      Spec12.Explicit (A.map (fun x : ℚ => (x : ℝ))) := by
  have hlen : (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).length = s := by
    simp
  constructor
  · intro h i j hij
    have hi' : (i : ℕ) <
        (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).length := by
      rw [hlen]; exact i.isLt
    have hj' : (j : ℕ) <
        (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).length := by
      rw [hlen]; exact j.isLt
    have hij' : (i : ℕ) ≤ (j : ℕ) := by
      first | exact hij | exact Fin.le_def.mp hij | exact_mod_cast hij | simpa using hij
    have h1 : RK.entry (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j)))
        (i : ℕ) (j : ℕ) = 0 := h (i : ℕ) hi' (j : ℕ) hj' hij'
    have e := entry_ofFn A (i : ℕ) (j : ℕ) i.isLt j.isLt
    have h2 : A i j = 0 := by
      first | exact e.symm.trans h1 | simpa using e.symm.trans h1
    rw [map_cast_apply A i j, h2]
    first | done | exact Rat.cast_zero | simp
  · intro h i hi j hj hij
    have hi0 : i < (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).length :=
      hi
    have hj0 : j < (List.ofFn (fun i : Fin s => List.ofFn (fun j : Fin s => A i j))).length :=
      hj
    have hi' : i < s := by
      first | exact lt_of_lt_of_eq hi0 hlen | omega
    have hj' : j < s := by
      first | exact lt_of_lt_of_eq hj0 hlen | omega
    have hij' : (⟨i, hi'⟩ : Fin s) ≤ ⟨j, hj'⟩ := by
      first | exact hij | exact Fin.mk_le_mk.mpr hij | simpa using hij
    have h1 : ((A ⟨i, hi'⟩ ⟨j, hj'⟩ : ℚ) : ℝ) = 0 :=
      (map_cast_apply A ⟨i, hi'⟩ ⟨j, hj'⟩).symm.trans (h ⟨i, hi'⟩ ⟨j, hj'⟩ hij')
    have h2 : A ⟨i, hi'⟩ ⟨j, hj'⟩ = 0 := by
      first | exact_mod_cast h1 | exact Rat.cast_eq_zero.mp h1
    exact (entry_ofFn A i j hi' hj').trans h2

theorem main : Blueprint12.C0_1 := by
  unfold Blueprint12.C0_1
  intro s p A b
  exact ⟨order_iff p A b, explicit_iff A b⟩
-- END of the proposed text

end T12_0_1
