/-
RK/Trees.lean
=============
A list of all rooted-tree terms with at most `n` vertices, and the proof that the list is complete.
With it, a statement about all trees of bounded order follows from a check of finitely many trees.
-/
import RK.Defs

namespace RK
open BTree

theorem BTree.order_pos (t : BTree) : 0 < t.order := by
  induction t with
  | leaf => exact Nat.one_pos
  | graft t u iht _ =>
    show 0 < t.order + u.order
    omega

/--
From the lists `prev = [L₁, …, Lₙ]`, where `Lₖ` holds the terms with `k` vertices, all terms
`graft a u` with `a ∈ Lₖ` and `u ∈ L_{n+1-k}`, `k = 1, …, n`: the terms with `n + 1` vertices.
-/
def nextLevel (prev : List (List BTree)) : List BTree :=
  (List.range prev.length).flatMap fun i =>
    (prev.getD i []).flatMap fun a =>
      (prev.getD (prev.length - 1 - i) []).map fun u => graft a u

/-- `levels n = [L₁, …, Lₙ]`, where `Lₖ` lists the terms with exactly `k` vertices. -/
def levels : Nat → List (List BTree)
  | 0 => []
  | n + 1 => levels n ++ [if n = 0 then [leaf] else nextLevel (levels n)]

/-- All terms with at most `n` vertices. -/
def treesUpTo (n : Nat) : List BTree := (levels n).flatten

/-- All terms with exactly `n` vertices. -/
def treesOfOrder (n : Nat) : List BTree := (levels n).getD (n - 1) []

theorem levels_length (n : Nat) : (levels n).length = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [levels, ih]

theorem levels_getD_lt {n k : Nat} (h : k < n) :
    (levels (n + 1)).getD k [] = (levels n).getD k [] := by
  have hk : k < (levels n).length := by rw [levels_length]; exact h
  simp only [levels, List.getD_eq_getElem?_getD, List.getElem?_append_left hk]

theorem levels_getD_last (n : Nat) :
    (levels (n + 1)).getD n [] = (if n = 0 then [leaf] else nextLevel (levels n)) := by
  simp [levels, List.getD_eq_getElem?_getD, levels_length]

/-- Completeness, level by level: a term with `k ≤ n` vertices is in the `k`-th list of `levels n`. -/
theorem mem_levels : ∀ (n : Nat) (t : BTree), t.order ≤ n →
    t ∈ (levels n).getD (t.order - 1) [] := by
  intro n
  induction n with
  | zero =>
    intro t h
    have := t.order_pos
    omega
  | succ n ih =>
    intro t h
    by_cases hlt : t.order ≤ n
    · have hk : t.order - 1 < n := by
        have := t.order_pos
        omega
      rw [levels_getD_lt hk]
      exact ih t hlt
    · have heq : t.order = n + 1 := by omega
      have hidx : t.order - 1 = n := by omega
      rw [hidx, levels_getD_last]
      cases t with
      | leaf =>
        have hn : n = 0 := by
          have : (1 : Nat) = n + 1 := heq
          omega
        simp [hn]
      | graft a u =>
        have ha := a.order_pos
        have hu := u.order_pos
        have hsum : a.order + u.order = n + 1 := heq
        have hn : n ≠ 0 := by omega
        rw [if_neg hn]
        unfold nextLevel
        rw [levels_length]
        refine List.mem_flatMap.mpr ⟨a.order - 1, List.mem_range.mpr (by omega), ?_⟩
        refine List.mem_flatMap.mpr ⟨a, ih a (by omega), ?_⟩
        refine List.mem_map.mpr ⟨u, ?_, rfl⟩
        have hj : n - 1 - (a.order - 1) = u.order - 1 := by omega
        rw [hj]
        exact ih u (by omega)

/-- Completeness: every term with at most `n` vertices is in `treesUpTo n`. -/
theorem mem_treesUpTo {n : Nat} {t : BTree} (h : t.order ≤ n) : t ∈ treesUpTo n := by
  have hm := mem_levels n t h
  rw [List.getD_eq_getElem?_getD] at hm
  cases hL : (levels n)[t.order - 1]? with
  | none =>
    rw [hL] at hm
    simp at hm
  | some L =>
    rw [hL] at hm
    exact List.mem_flatten.mpr ⟨L, List.mem_of_getElem? hL, hm⟩

/-- Completeness: every term with exactly `n` vertices is in `treesOfOrder n`. -/
theorem mem_treesOfOrder {n : Nat} {t : BTree} (h : t.order = n) : t ∈ treesOfOrder n := by
  have hm := mem_levels n t (Nat.le_of_eq h)
  rw [h] at hm
  exact hm

/-! ## From the listed trees to all trees -/

/-- If the order condition holds for every listed term with at most `p` vertices, `M` has order `p`. -/
theorem hasOrder_of_listed {M : Tableau} {p : Nat} (h : ∀ t ∈ treesUpTo p, OrderCond M t) :
    HasOrder M p :=
  fun t ht => h t (mem_treesUpTo ht)

/-- If the order condition fails for every listed term with exactly `n` vertices, it fails for every
tree with `n` vertices. -/
theorem allFailAt_of_listed {M : Tableau} {n : Nat} (h : ∀ t ∈ treesOfOrder n, ¬ OrderCond M t) :
    AllFailAt M n :=
  fun t ht => h t (mem_treesOfOrder ht)

/-- One failing tree with at most `p` vertices shows that `M` does not have order `p`. -/
theorem not_hasOrder_of_witness (M : Tableau) (p : Nat) (t : BTree) (ht : t.order ≤ p)
    (h : ¬ OrderCond M t) : ¬ HasOrder M p :=
  fun H => h (H t ht)

end RK
