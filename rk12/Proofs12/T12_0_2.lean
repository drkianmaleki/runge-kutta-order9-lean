/-
Task T12-0.2 (track 12): S1 is explicit and has order 9 in the sense of track 12, so the definition can be satisfied
Claim: Blueprint12.C0_2   using T12-0.1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec2
import Proofs13.T13_S1

set_option autoImplicit false

namespace T12_0_2

-- BEGIN of the proposed text
theorem getD_eq {α : Type} (l : List α) (d : α) (i : ℕ) (h : i < l.length) :
    l.getD i d = l[i] := by
  first
    | exact List.getD_eq_getElem l d h
    | (simp [h]; done)
    | (simp [List.getD, h]; done)
    | (show (l[i]?).getD d = l[i]; rw [List.getElem?_eq_getElem h]; rfl)

theorem ofFn_getD {α : Type} (l : List α) (d : α) (n : ℕ) (h : l.length = n) :
    List.ofFn (fun i : Fin n => l.getD i.val d) = l := by
  apply List.ext_getElem
  · first
      | (rw [List.length_ofFn]; exact h.symm)
      | (simp [h]; done)
  · intro i h1 h2
    first
      | (rw [List.getElem_ofFn]; exact getD_eq l d i h2)
      | (simp [getD_eq l d i h2]; done)
      | (simp [h2]; done)

theorem ofFn_entry (A : List (List Rat)) (n : ℕ) (hA : A.length = n)
    (hrow : ∀ row ∈ A, row.length = n) :
    List.ofFn (fun i : Fin n => List.ofFn (fun j : Fin n => RK.entry A i.val j.val)) = A := by
  have key : ∀ i : Fin n,
      List.ofFn (fun j : Fin n => RK.entry A i.val j.val) = A.getD i.val [] := by
    intro i
    have hi : i.val < A.length := by
      rw [hA]
      exact i.isLt
    have hmem : A.getD i.val [] ∈ A := by
      rw [getD_eq A [] i.val hi]
      first
        | exact List.getElem_mem hi
        | exact List.getElem_mem _
        | simp
    first
      | exact ofFn_getD (A.getD i.val []) _ n (hrow _ hmem)
      | (unfold RK.entry; exact ofFn_getD (A.getD i.val []) _ n (hrow _ hmem))
      | (unfold RK.entry; exact ofFn_getD (A.getD i.val []) (0 : Rat) n (hrow _ hmem))
  have h2 : (fun i : Fin n => List.ofFn (fun j : Fin n => RK.entry A i.val j.val))
      = fun i : Fin n => A.getD i.val [] := funext key
  first
    | exact (congrArg List.ofFn h2).trans (ofFn_getD A [] n hA)
    | (rw [h2]; exact ofFn_getD A [] n hA)

/-- The rational matrix read off a tableau. -/
def matA (M : RK.Tableau) (n : ℕ) : Matrix (Fin n) (Fin n) ℚ :=
  fun (i j : Fin n) => RK.entry M.A i.val j.val

/-- The rational weights read off a tableau. -/
def vecB (M : RK.Tableau) (n : ℕ) : Fin n → ℚ :=
  fun (i : Fin n) => M.b.getD i.val 0

theorem tableau_eq (M : RK.Tableau) (n : ℕ) (hw : RK.WellFormed M n) :
    RK.Tableau.mk
      (List.ofFn (fun i : Fin n => List.ofFn (fun j : Fin n => matA M n i j)))
      (List.ofFn (vecB M n)) = M := by
  cases M with
  | mk MA Mb =>
    obtain ⟨hA, hrow, hb⟩ := hw
    have h1 : List.ofFn (fun i : Fin n =>
        List.ofFn (fun j : Fin n => matA (RK.Tableau.mk MA Mb) n i j)) = MA :=
      ofFn_entry MA n hA hrow
    have h2 : List.ofFn (vecB (RK.Tableau.mk MA Mb) n) = Mb := ofFn_getD Mb 0 n hb
    first
      | exact congrArg₂ RK.Tableau.mk h1 h2
      | (rw [h1, h2]; rfl)
      | rw [h1, h2]

theorem transfer (C01 : Blueprint12.C0_1) (M : RK.Tableau) (n p : ℕ)
    (hw : RK.WellFormed M n) (he : RK.Explicit M) (ho : RK.HasOrder M p) :
    Spec12.Explicit ((matA M n).map (fun x : ℚ => (x : ℝ))) ∧
      Spec12.HasOrder ((matA M n).map (fun x : ℚ => (x : ℝ)))
        (fun i : Fin n => ((vecB M n i : ℚ) : ℝ)) p := by
  have heq := tableau_eq M n hw
  obtain ⟨h1, h2⟩ := C01 n p (matA M n) (vecB M n)
  first
    | (rw [heq] at h1 h2; exact ⟨h2.mp he, h1.mp ho⟩)
    | exact ⟨h2.mp (heq ▸ he), h1.mp (heq ▸ ho)⟩
    | exact ⟨h2.mp (heq.symm ▸ he), h1.mp (heq.symm ▸ ho)⟩

/-- The shape of S1, by a finite check; it does not rest on the S1 package. -/
theorem s1_wf : RK.WellFormed RK.S1.member.tableau 13 := by
  first
    | decide
    | decide +kernel
    | (unfold RK.WellFormed
       refine ⟨rfl, ?_, rfl⟩
       intro row hrow
       simp only [RK.S1.member.tableau, RK.S1.member.A, List.mem_cons, List.not_mem_nil,
         or_false] at hrow
       rcases hrow with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
         <;> rfl)

/-- S1 is strictly lower triangular, by a finite check; it does not rest on the S1 package. -/
theorem s1_expl : RK.Explicit RK.S1.member.tableau := by
  first
    | decide
    | decide +kernel
    | (unfold RK.Explicit
       intro i hi j hj hij
       have hi' : i < 13 := hi
       have hj' : j < 13 := hj
       clear hi hj
       interval_cases i <;> interval_cases j <;> first | (exfalso; omega) | rfl)

/-! All tree terms of a given order, and a check of the order conditions over them. -/

theorem order_pos (t : RK.BTree) : 1 ≤ t.order := by
  induction t with
  | leaf =>
    first | exact Nat.le_refl 1 | simp [RK.BTree.order]
  | graft a b iha ihb =>
    first
      | (show 1 ≤ a.order + b.order; omega)
      | (simp only [RK.BTree.order]; omega)

/-- All trees `graft a b` with `a` from the first list and `b` from the second. -/
def pairs : List RK.BTree → List RK.BTree → List RK.BTree
  | [], _ => []
  | a :: X, Y => Y.map (RK.BTree.graft a) ++ pairs X Y

theorem pairs_cons (x : RK.BTree) (X Y : List RK.BTree) :
    pairs (x :: X) Y = Y.map (RK.BTree.graft x) ++ pairs X Y := by
  first | rfl | simp [pairs] | rw [pairs]

theorem mem_pairs {a b : RK.BTree} {X Y : List RK.BTree} (ha : a ∈ X) (hb : b ∈ Y) :
    RK.BTree.graft a b ∈ pairs X Y := by
  induction X with
  | nil =>
    first
      | cases ha
      | (simp at ha)
      | exact absurd ha (List.not_mem_nil _)
  | cons x X ih =>
    rw [pairs_cons]
    rcases List.mem_cons.mp ha with hax | haX
    · rw [hax]
      exact List.mem_append.mpr (Or.inl (List.mem_map.mpr ⟨b, hb, rfl⟩))
    · exact List.mem_append.mpr (Or.inr (ih haX))

/-- The trees `graft a b` with `a` of order `1, …, j` and `b` of order `n - |a|`,
where `S k` lists the trees of order `k`. -/
def grow (S : Nat → List RK.BTree) (n : Nat) : Nat → List RK.BTree
  | 0 => []
  | j+1 => pairs (S (j+1)) (S (n - (j+1))) ++ grow S n j

theorem grow_succ (S : Nat → List RK.BTree) (n j : Nat) :
    grow S n (j+1) = pairs (S (j+1)) (S (n - (j+1))) ++ grow S n j := by
  first | rfl | simp [grow] | rw [grow]

theorem mem_grow (S : Nat → List RK.BTree) (n : Nat)
    (H : ∀ k : Nat, 1 ≤ k → k < n → ∀ t : RK.BTree, t.order = k → t ∈ S k)
    (a b : RK.BTree) (hab : a.order + b.order = n) :
    ∀ j : Nat, a.order ≤ j → RK.BTree.graft a b ∈ grow S n j := by
  have ha := order_pos a
  have hb := order_pos b
  intro j
  induction j with
  | zero =>
    intro h
    exfalso
    omega
  | succ j ih =>
    intro h
    rw [grow_succ]
    by_cases hj : a.order = j + 1
    · have h1 : a ∈ S (j + 1) := H (j + 1) (by omega) (by omega) a hj
      have h2 : b ∈ S (n - (j + 1)) := H (n - (j + 1)) (by omega) (by omega) b (by omega)
      exact List.mem_append.mpr (Or.inl (mem_pairs h1 h2))
    · exact List.mem_append.mpr (Or.inr (ih (by omega)))

/-- `tab n k`, for `1 ≤ k ≤ n`: all tree terms with `k` vertices. -/
def tab : Nat → Nat → List RK.BTree
  | 0, _ => []
  | n+1, k =>
    if k = n+1 then (if n = 0 then [RK.BTree.leaf] else grow (tab n) (n+1) n) else tab n k

theorem tab_succ (n k : Nat) :
    tab (n+1) k =
      if k = n+1 then (if n = 0 then [RK.BTree.leaf] else grow (tab n) (n+1) n)
      else tab n k := by
  first | rfl | simp [tab] | rw [tab]

theorem tab_complete (n : Nat) :
    ∀ k : Nat, 1 ≤ k → k ≤ n → ∀ t : RK.BTree, t.order = k → t ∈ tab n k := by
  induction n with
  | zero =>
    intro k h1 h2 t ht
    exfalso
    omega
  | succ n ih =>
    intro k h1 h2 t ht
    rw [tab_succ]
    by_cases hk : k = n + 1
    · rw [if_pos hk]
      by_cases hn : n = 0
      · rw [if_pos hn]
        cases t with
        | leaf =>
          first
            | exact List.mem_singleton.mpr rfl
            | simp
        | graft a b =>
          exfalso
          have ha := order_pos a
          have hb := order_pos b
          have hab : a.order + b.order = k := ht
          omega
      · rw [if_neg hn]
        cases t with
        | leaf =>
          exfalso
          have h1' : 1 = k := ht
          omega
        | graft a b =>
          have hb := order_pos b
          have hab : a.order + b.order = n + 1 := by
            have hab' : a.order + b.order = k := ht
            omega
          exact mem_grow (tab n) (n + 1)
            (fun k' h1' h2' t' ht' => ih k' h1' (by omega) t' ht') a b hab n (by omega)
    · rw [if_neg hk]
      exact ih k h1 (by omega) t ht

/-- The order conditions of all trees of a list hold. -/
def allOK (M : RK.Tableau) : List RK.BTree → Bool
  | [] => true
  | t :: ts => decide (RK.OrderCond M t) && allOK M ts

theorem allOK_cons (M : RK.Tableau) (t : RK.BTree) (ts : List RK.BTree) :
    allOK M (t :: ts) = (decide (RK.OrderCond M t) && allOK M ts) := by
  first | rfl | simp [allOK] | rw [allOK]

theorem and_split : ∀ x y : Bool, (x && y) = true → x = true ∧ y = true := by
  first
    | (intro x y h; cases x <;> cases y <;> simp_all)
    | decide
    | (intro x y h; exact Bool.and_eq_true_iff.mp h)

theorem allOK_sound (M : RK.Tableau) (l : List RK.BTree) :
    allOK M l = true → ∀ t ∈ l, RK.OrderCond M t := by
  induction l with
  | nil =>
    intro _ t ht
    first
      | cases ht
      | (simp at ht)
  | cons a l ih =>
    intro h t ht
    rw [allOK_cons] at h
    obtain ⟨h1, h2⟩ := and_split _ _ h
    rcases List.mem_cons.mp ht with hta | htl
    · rw [hta]
      exact of_decide_eq_true h1
    · exact ih h2 t htl

/-- The order conditions of all trees with `1, …, j` vertices hold (lowest level first). -/
def chkUpTo (M : RK.Tableau) (n : Nat) : Nat → Bool
  | 0 => true
  | j+1 => chkUpTo M n j && allOK M (tab n (j+1))

theorem chkUpTo_succ (M : RK.Tableau) (n j : Nat) :
    chkUpTo M n (j+1) = (chkUpTo M n j && allOK M (tab n (j+1))) := by
  first | rfl | simp [chkUpTo] | rw [chkUpTo]

theorem chkUpTo_sound (M : RK.Tableau) (n : Nat) :
    ∀ j : Nat, chkUpTo M n j = true →
      ∀ k : Nat, 1 ≤ k → k ≤ j → allOK M (tab n k) = true := by
  intro j
  induction j with
  | zero =>
    intro _ k h1 h2
    exfalso
    omega
  | succ j ih =>
    intro h k h1 h2
    rw [chkUpTo_succ] at h
    obtain ⟨hb, ha⟩ := and_split _ _ h
    by_cases hk : k = j + 1
    · rw [hk]
      exact ha
    · exact ih hb k h1 (by omega)

theorem order_of_chk (M : RK.Tableau) (n : Nat) (h : chkUpTo M n n = true) :
    RK.HasOrder M n := by
  show ∀ t : RK.BTree, t.order ≤ n → RK.OrderCond M t
  intro t ht
  have hp : 1 ≤ t.order := order_pos t
  have h1 : allOK M (tab n t.order) = true := chkUpTo_sound M n n h t.order hp ht
  exact allOK_sound M (tab n t.order) h1 t (tab_complete n t.order hp ht t rfl)

-- The one heavy step: the 2056 order conditions of S1 up to order 9, by the kernel.
set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
theorem s1_chk : chkUpTo RK.S1.member.tableau 9 9 = true := by
  decide +kernel

theorem s1_order : RK.HasOrder RK.S1.member.tableau 9 :=
  order_of_chk RK.S1.member.tableau 9 s1_chk

theorem main : Blueprint12.C0_1 → Blueprint12.C0_2 := by
  intro h01
  obtain ⟨hE, hO⟩ := transfer h01 RK.S1.member.tableau 13 9 s1_wf s1_expl s1_order
  show ∃ (A : Matrix (Fin 13) (Fin 13) ℝ) (b : Fin 13 → ℝ),
    Spec12.Explicit A ∧ Spec12.HasOrder A b 9
  exact ⟨_, _, hE, hO⟩
-- END of the proposed text

end T12_0_2
