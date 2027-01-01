/-
RK/Canon.lean
=============
Each rooted tree once.

`RK/Trees.lean` lists every term of `BTree` with a given number of vertices. A rooted tree whose
vertices carry several subtrees has many terms, one for each order of attaching the subtrees, and
their order conditions are the same. This file puts the subtrees of every vertex in a fixed order
(`canon`) and proves that order, density, elementary weights and so the order condition do not
change. A check on the canonical forms is then a check on all terms: 486 trees instead of 2056 terms
for order 9.

Nothing in this file has to be trusted. In particular it does not matter whether `canon` really
identifies all terms of the same tree: if it did not, the list of canonical forms would only be
longer than necessary.
-/
import RK.Trees

namespace RK

namespace BTree

/-- A number that tells terms apart (the bracket word of the term, read in base 2). It is used only
to choose the order of subtrees in `canon`. -/
def code : BTree → Nat
  | leaf => 2
  | graft t u => ((t.code / 2) * 2 ^ (2 * u.order) + u.code) * 2

/-- `t` with the tree `u` attached to its root, placed among the subtrees of `t` by `code`. -/
def insertChild : BTree → BTree → BTree
  | leaf, u => graft leaf u
  | graft t v, u => if u.code < v.code then graft (insertChild t u) v else graft (graft t v) u

/-- The same rooted tree, with the subtrees at every vertex in a fixed order. -/
def canon : BTree → BTree
  | leaf => leaf
  | graft t u => insertChild t.canon u.canon

end BTree

open BTree

/-! ## Attaching subtrees in another order changes nothing -/

theorem had_nil_right : ∀ x : List Rat, had x [] = []
  | [] => rfl
  | _ :: _ => rfl

theorem had_right_comm : ∀ x y z : List Rat, had (had x y) z = had (had x z) y
  | [], _, _ => rfl
  | a :: x, [], z => by
    show had [] z = had (had (a :: x) z) []
    rw [had_nil_right]
    rfl
  | a :: x, b :: y, [] => by
    show had (had (a :: x) (b :: y)) [] = had [] (b :: y)
    rw [had_nil_right]
    rfl
  | a :: x, b :: y, c :: z => by
    show a * b * c :: had (had x y) z = a * c * b :: had (had x z) y
    rw [had_right_comm x y z]
    congr 1
    grind

theorem order_insertChild : ∀ t u : BTree, (insertChild t u).order = t.order + u.order
  | leaf, _ => rfl
  | graft t v, u => by
    unfold insertChild
    split
    · show (insertChild t u).order + v.order = t.order + v.order + u.order
      rw [order_insertChild t u]
      omega
    · rfl

theorem gammaKids_insertChild :
    ∀ t u : BTree, (insertChild t u).gammaKids = t.gammaKids * (u.order * u.gammaKids)
  | leaf, _ => rfl
  | graft t v, u => by
    unfold insertChild
    split
    · show (insertChild t u).gammaKids * (v.order * v.gammaKids)
        = t.gammaKids * (v.order * v.gammaKids) * (u.order * u.gammaKids)
      rw [gammaKids_insertChild t u]
      exact Nat.mul_right_comm _ _ _
    · rfl

theorem phi_insertChild (A : List (List Rat)) :
    ∀ t u : BTree, Phi A (insertChild t u) = Phi A (graft t u)
  | leaf, _ => rfl
  | graft t v, u => by
    unfold insertChild
    split
    · show had (Phi A (insertChild t u)) (matVec A (Phi A v))
        = had (had (Phi A t) (matVec A (Phi A v))) (matVec A (Phi A u))
      rw [phi_insertChild A t u]
      exact had_right_comm _ _ _
    · rfl

/-! ## The canonical form has the same order, density and elementary weights -/

theorem order_canon : ∀ t : BTree, t.canon.order = t.order
  | leaf => rfl
  | graft t u => by
    show (insertChild t.canon u.canon).order = t.order + u.order
    rw [order_insertChild, order_canon t, order_canon u]

theorem gammaKids_canon : ∀ t : BTree, t.canon.gammaKids = t.gammaKids
  | leaf => rfl
  | graft t u => by
    show (insertChild t.canon u.canon).gammaKids = t.gammaKids * (u.order * u.gammaKids)
    rw [gammaKids_insertChild, gammaKids_canon t, gammaKids_canon u, order_canon u]

theorem gamma_canon (t : BTree) : t.canon.gamma = t.gamma := by
  unfold BTree.gamma
  rw [order_canon, gammaKids_canon]

theorem phi_canon (A : List (List Rat)) : ∀ t : BTree, Phi A t.canon = Phi A t
  | leaf => rfl
  | graft t u => by
    show Phi A (insertChild t.canon u.canon) = had (Phi A t) (matVec A (Phi A u))
    rw [phi_insertChild]
    show had (Phi A t.canon) (matVec A (Phi A u.canon)) = _
    rw [phi_canon A t, phi_canon A u]

/-- The order condition of a term and of its canonical form are the same statement. -/
theorem orderCond_canon (M : Tableau) (t : BTree) : OrderCond M t.canon ↔ OrderCond M t := by
  unfold OrderCond
  rw [phi_canon, gamma_canon]

/-! ## Lists that cover all trees -/

/-- `L` contains the canonical form of every term with at most `n` vertices. -/
def Covers (L : List BTree) (n : Nat) : Prop := ∀ t : BTree, t.order ≤ n → t.canon ∈ L

/-- If the order condition holds on the trees of a cover that have at most `p` vertices, the
tableau has order `p`. -/
theorem hasOrder_of_cover {M : Tableau} {p n : Nat} {L : List BTree} (hL : Covers L n) (hp : p ≤ n)
    (h : ∀ t ∈ L, t.order ≤ p → OrderCond M t) : HasOrder M p := by
  intro t ht
  have hc := h t.canon (hL t (Nat.le_trans ht hp)) (by rw [order_canon]; exact ht)
  exact (orderCond_canon M t).mp hc

/-- If the order condition fails on the trees of a cover that have exactly `m` vertices, it fails
for every tree with `m` vertices. -/
theorem allFailAt_of_cover {M : Tableau} {m n : Nat} {L : List BTree} (hL : Covers L n) (hm : m ≤ n)
    (h : ∀ t ∈ L, t.order = m → ¬ OrderCond M t) : AllFailAt M m := by
  intro t ht hc
  have hmem := hL t (by rw [ht]; exact hm)
  exact h t.canon hmem (by rw [order_canon]; exact ht) ((orderCond_canon M t).mpr hc)

/-! ## Tables of canonical forms, and how the kernel confirms that a table is complete

The canonical forms are stored by number of vertices, each level in a small search tree (`Trie`)
indexed by the binary digits of `code`, so that the kernel can find a given tree in a few steps.
A table is complete up to `n` vertices as soon as it is closed (`Closed`): it contains the
one-vertex tree, and whenever `s` and `u` are in it and have at most `n` vertices together, the tree
`insertChild s u` is in it. `covers_of_closed` proves that this is enough.
-/

/-- A search tree for trees: at a `node`, the next binary digit of the code chooses the branch. -/
inductive Trie where
  | empty : Trie
  | tip : BTree → Trie
  | node : Trie → Trie → Trie

namespace Trie

/-- The trees stored in the search tree. -/
def toList : Trie → List BTree
  | empty => []
  | tip t => [t]
  | node a b => a.toList ++ b.toList

/-- The tree that the binary digits of `c` lead to, if any. -/
def lookup : Trie → Nat → Option BTree
  | empty, _ => none
  | tip t, _ => some t
  | node a b, c => if c % 2 = 0 then a.lookup (c / 2) else b.lookup (c / 2)

theorem lookup_mem : ∀ (T : Trie) (c : Nat) (x : BTree), T.lookup c = some x → x ∈ T.toList
  | empty, _, _, h => by simp [lookup] at h
  | tip t, _, x, h => by
    simp only [lookup, Option.some.injEq] at h
    simp [toList, h]
  | node a b, c, x, h => by
    unfold lookup at h
    split at h
    · exact List.mem_append_left _ (lookup_mem a _ x h)
    · exact List.mem_append_right _ (lookup_mem b _ x h)

end Trie

/-- The level of a table that holds the trees with `k + 1` vertices. -/
def level (TL : List Trie) (k : Nat) : Trie := TL.getD k .empty

/-- The table `TL` is closed up to `n` vertices. -/
def Closed (TL : List Trie) (n : Nat) : Prop :=
  (level TL 0).lookup BTree.leaf.code = some BTree.leaf ∧
  ∀ i, i < n → ∀ j, j < n → i + j + 2 ≤ n →
    ∀ s ∈ (level TL i).toList, ∀ u ∈ (level TL j).toList,
      (level TL (i + j + 1)).lookup (insertChild s u).code = some (insertChild s u)

instance (TL : List Trie) (n : Nat) : Decidable (Closed TL n) := by
  unfold Closed; infer_instance

/-- In a closed table every term with at most `n` vertices has its canonical form at its level. -/
theorem canon_mem_level {TL : List Trie} {n : Nat} (h : Closed TL n) :
    ∀ t : BTree, t.order ≤ n → t.canon ∈ (level TL (t.order - 1)).toList
  | .leaf, _ => Trie.lookup_mem _ _ _ h.1
  | .graft t u, ht => by
    have ho : (BTree.graft t u).order = t.order + u.order := rfl
    have hpt := t.order_pos
    have hpu := u.order_pos
    have iht := canon_mem_level h t (by omega)
    have ihu := canon_mem_level h u (by omega)
    have hl := h.2 (t.order - 1) (by omega) (u.order - 1) (by omega) (by omega)
      t.canon iht u.canon ihu
    have hm := Trie.lookup_mem _ _ _ hl
    have hidx : t.order - 1 + (u.order - 1) + 1 = (BTree.graft t u).order - 1 := by omega
    rw [hidx] at hm
    exact hm

/-- The trees of the first `n` levels of a table, as one list. -/
def treesOfTable (TL : List Trie) (n : Nat) : List BTree := ((TL.take n).map Trie.toList).flatten

/-- The first `n` levels of a table that is closed up to `N ≥ n` cover the trees with at most `n`
vertices. -/
theorem covers_of_closed {TL : List Trie} {n N : Nat} (h : Closed TL N) (hn : n ≤ N) :
    Covers (treesOfTable TL n) n := by
  intro t ht
  have hpos := t.order_pos
  have hm := canon_mem_level h t (Nat.le_trans ht hn)
  unfold level at hm
  rw [List.getD_eq_getElem?_getD] at hm
  cases hk : TL[t.order - 1]? with
  | none =>
    rw [hk] at hm
    simp [Trie.toList] at hm
  | some T =>
    rw [hk] at hm
    have hT : T ∈ TL.take n := by
      have h2 : (TL.take n)[t.order - 1]? = some T := by
        rw [List.getElem?_take]
        have : t.order - 1 < n := by omega
        simp [this, hk]
      exact List.mem_of_getElem? h2
    exact List.mem_flatten.mpr ⟨T.toList, List.mem_map.mpr ⟨T, hT, rfl⟩, hm⟩

end RK
