/-
Task T13-002 (track 13): one extra stage gives a 9(8) pair, by a closed formula
Claim: RK.Pair98Statement
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import RK.Targets
import RK.Shape
import RK.Trees

set_option autoImplicit false

namespace T13_002
open RK

-- BEGIN of the proposed text
def sumN : Nat → (Nat → Rat) → Rat
  | 0, _ => 0
  | n+1, f => f 0 + sumN n (fun j => f (j+1))

def pw (x : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => x * pw x n

theorem pw_add (x : Rat) (a b : Nat) : pw x (a + b) = pw x a * pw x b := by
  induction a with
  | zero => simp only [Nat.zero_add, pw] <;> grind
  | succ a ih =>
    have e : a + 1 + b = (a + b) + 1 := by omega
    rw [e]; simp only [pw, ih] <;> grind

theorem pw7 (x : Rat) : pw x 7 = x ^ 7 := by simp only [pw] <;> grind

theorem zdiv (k : Rat) : (0:Rat) / k = 0 := by
  first | exact Rat.zero_div k | simp | grind

theorem mul_ne0 (a b : Rat) (ha : a ≠ 0) (hb : b ≠ 0) : a * b ≠ 0 := by
  first | exact Rat.mul_ne_zero ha hb | grind

theorem mul_eq0 (a b : Rat) (h : a * b = 0) : a = 0 ∨ b = 0 := by
  by_cases ha : a = 0
  · exact Or.inl ha
  · by_cases hb : b = 0
    · exact Or.inr hb
    · exact absurd h (mul_ne0 a b ha hb)

theorem sumN_congr : ∀ (n : Nat) (f g : Nat → Rat), (∀ j, j < n → f j = g j) → sumN n f = sumN n g
  | 0, _, _, _ => rfl
  | n+1, f, g, h => by
    have ih := sumN_congr n (fun j => f (j+1)) (fun j => g (j+1)) (fun j hj => h (j+1) (by omega))
    show f 0 + sumN n (fun j => f (j+1)) = g 0 + sumN n (fun j => g (j+1))
    rw [ih, h 0 (by omega)]

theorem sumN_zero : ∀ n : Nat, sumN n (fun _ => 0) = 0
  | 0 => rfl
  | n+1 => by
    have ih := sumN_zero n
    show (0:Rat) + sumN n (fun _ => 0) = 0
    rw [ih] <;> grind

theorem sumN_add : ∀ (n : Nat) (f g : Nat → Rat),
    sumN n (fun j => f j + g j) = sumN n f + sumN n g
  | 0, _, _ => by show (0:Rat) = 0 + 0; grind
  | n+1, f, g => by
    have ih := sumN_add n (fun j => f (j+1)) (fun j => g (j+1))
    show f 0 + g 0 + sumN n (fun j => f (j+1) + g (j+1)) =
      (f 0 + sumN n (fun j => f (j+1))) + (g 0 + sumN n (fun j => g (j+1)))
    rw [ih] <;> grind

theorem sumN_mul : ∀ (n : Nat) (k : Rat) (f : Nat → Rat),
    sumN n (fun j => k * f j) = k * sumN n f
  | 0, k, _ => by show (0:Rat) = k * 0; grind
  | n+1, k, f => by
    have ih := sumN_mul n k (fun j => f (j+1))
    show k * f 0 + sumN n (fun j => k * f (j+1)) = k * (f 0 + sumN n (fun j => f (j+1)))
    rw [ih] <;> grind

theorem sumN_lin2 (n : Nat) (x y : Rat) (f g : Nat → Rat) :
    sumN n (fun j => x * f j + y * g j) = x * sumN n f + y * sumN n g := by
  rw [sumN_add n (fun j => x * f j) (fun j => y * g j), sumN_mul, sumN_mul]

theorem sumN_lin3 (n : Nat) (x y z : Rat) (f g h : Nat → Rat) :
    sumN n (fun j => x * f j + y * g j + z * h j) =
      x * sumN n f + y * sumN n g + z * sumN n h := by
  rw [sumN_add n (fun j => x * f j + y * g j) (fun j => z * h j), sumN_lin2, sumN_mul]

theorem sumN_mul_r (n : Nat) (k : Rat) (f : Nat → Rat) :
    sumN n f * k = sumN n (fun j => f j * k) := by
  have e : sumN n f * k = k * sumN n f := by grind
  rw [e, ← sumN_mul]
  exact sumN_congr _ _ _ (fun j _ => by grind)

theorem sumN_swap : ∀ (n m : Nat) (f : Nat → Nat → Rat),
    sumN n (fun j => sumN m (fun i => f i j)) = sumN m (fun i => sumN n (fun j => f i j))
  | 0, m, f => (sumN_zero m).symm
  | n+1, m, f => by
    have ih := sumN_swap n m (fun i j => f i (j+1))
    show sumN m (fun i => f i 0) + sumN n (fun j => sumN m (fun i => f i (j+1))) =
      sumN m (fun i => f i 0 + sumN n (fun j => f i (j+1)))
    rw [ih, sumN_add m (fun i => f i 0) (fun i => sumN n (fun j => f i (j+1)))]

theorem dot_nil_l (y : List Rat) : dot [] y = 0 := by cases y <;> rfl
theorem dot_nil_r (x : List Rat) : dot x [] = 0 := by cases x <;> rfl
theorem had_nil_l (y : List Rat) : had [] y = [] := by cases y <;> rfl
theorem had_nil_r (x : List Rat) : had x [] = [] := by cases x <;> rfl
theorem getD_nil0 (j : Nat) : ([] : List Rat).getD j 0 = 0 := by simp

theorem dot_eq_sumN : ∀ (x y : List Rat) (n : Nat), y.length ≤ n →
    dot x y = sumN n (fun j => x.getD j 0 * y.getD j 0)
  | [], y, n, _ => by
    rw [dot_nil_l]
    exact ((sumN_congr n _ _ (fun j _ => by rw [getD_nil0]; exact Rat.zero_mul _)).trans
      (sumN_zero n)).symm
  | a :: x, [], n, _ => by
    rw [dot_nil_r]
    exact ((sumN_congr n _ _ (fun j _ => by rw [getD_nil0]; exact Rat.mul_zero _)).trans
      (sumN_zero n)).symm
  | a :: x, b :: y, 0, h => by have : y.length + 1 ≤ 0 := h; omega
  | a :: x, b :: y, n+1, h => by
    have ih := dot_eq_sumN x y n (by have : y.length + 1 ≤ n + 1 := h; omega)
    show a * b + dot x y = a * b + sumN n (fun j => x.getD j 0 * y.getD j 0)
    rw [ih]

theorem getD_had : ∀ (x y : List Rat) (j : Nat), (had x y).getD j 0 = x.getD j 0 * y.getD j 0
  | [], y, j => by rw [had_nil_l, getD_nil0]; exact (Rat.zero_mul _).symm
  | a :: x, [], j => by rw [had_nil_r, getD_nil0]; exact (Rat.mul_zero _).symm
  | a :: x, b :: y, 0 => rfl
  | a :: x, b :: y, j+1 => getD_had x y j

theorem getD_map_z (f : Rat → Rat) (hf : f 0 = 0) :
    ∀ (l : List Rat) (j : Nat), (l.map f).getD j 0 = f (l.getD j 0)
  | [], j => by
    show ([] : List Rat).getD j 0 = f (([] : List Rat).getD j 0)
    rw [getD_nil0, hf]
  | a :: l, 0 => rfl
  | a :: l, j+1 => getD_map_z f hf l j

theorem getD_map0 (f : Rat → Rat) :
    ∀ (l : List Rat) (j : Nat), j < l.length → (l.map f).getD j 0 = f (l.getD j 0)
  | [], j, h => by have : j < 0 := h; omega
  | a :: l, 0, _ => rfl
  | a :: l, j+1, h => getD_map0 f l j (by have : j + 1 < l.length + 1 := h; omega)

theorem getD_ones :
    ∀ (l : List (List Rat)) (j : Nat), j < l.length → (l.map fun _ => (1:Rat)).getD j 0 = 1
  | [], j, h => by have : j < 0 := h; omega
  | a :: l, 0, _ => rfl
  | a :: l, j+1, h => getD_ones l j (by have : j + 1 < l.length + 1 := h; omega)

theorem getD_zipWith_z (f : Rat → Rat → Rat) (hf : ∀ b, f 0 b = 0) :
    ∀ (x y : List Rat) (j : Nat), x.getD j 0 = 0 → (List.zipWith f x y).getD j 0 = 0
  | [], y, j, _ => by cases y <;> exact getD_nil0 j
  | a :: x, [], j, _ => getD_nil0 j
  | a :: x, b :: y, 0, h => by
    have h' : a = 0 := h
    show f a b = 0
    rw [h']; exact hf b
  | a :: x, b :: y, j+1, h => getD_zipWith_z f hf x y j h

theorem getD_zipWith_lt (f : Rat → Rat → Rat) : ∀ (x y : List Rat) (j : Nat),
    j < x.length → j < y.length → (List.zipWith f x y).getD j 0 = f (x.getD j 0) (y.getD j 0)
  | [], _, j, h, _ => by have : j < 0 := h; omega
  | a :: x, [], j, _, h => by have : j < 0 := h; omega
  | a :: x, b :: y, 0, _, _ => rfl
  | a :: x, b :: y, j+1, h1, h2 =>
    getD_zipWith_lt f x y j (by have : j + 1 < x.length + 1 := h1; omega)
      (by have : j + 1 < y.length + 1 := h2; omega)

theorem getD_snoc_lt (a : Rat) : ∀ (l : List Rat) (j : Nat), j < l.length →
    (l ++ [a]).getD j 0 = l.getD j 0
  | [], j, h => by have : j < 0 := h; omega
  | b :: l, 0, _ => rfl
  | b :: l, j+1, h => getD_snoc_lt a l j (by have : j + 1 < l.length + 1 := h; omega)

theorem getD_snoc_eq (a : Rat) : ∀ (l : List Rat), (l ++ [a]).getD l.length 0 = a
  | [] => rfl
  | b :: l => getD_snoc_eq a l

theorem getD_range_map (f : Nat → Rat) : ∀ (n j : Nat), j < n →
    ((List.range n).map f).getD j 0 = f j
  | 0, j, h => by omega
  | n+1, j, h => by
    have hl : (List.map f (List.range n)).length = n := by simp
    rw [List.range_succ, List.map_append]
    by_cases hj : j < n
    · have hjl : j < (List.map f (List.range n)).length := by omega
      have e := getD_snoc_lt (f n) (List.map f (List.range n)) j hjl
      exact e.trans (getD_range_map f n j hj)
    · have e2 : n = j := by omega
      have e := getD_snoc_eq (f n) (List.map f (List.range n))
      rw [hl] at e
      rw [← e2]
      exact e

theorem vecMat_getD (u : List Rat) (A : List (List Rat)) (j : Nat) (hj : j < A.length) :
    (vecMat u A).getD j 0 = dot u (A.map fun row => row.getD j 0) := by
  have h := getD_range_map
    (fun (k : Nat) => dot u (List.map (fun (row : List Rat) => row.getD k 0) A)) A.length j hj
  first
    | exact h
    | (unfold vecMat; exact h)
    | (simp only [vecMat]; exact h)

theorem getD_col (j : Nat) : ∀ (A : List (List Rat)) (i : Nat),
    (A.map fun row => row.getD j 0).getD i 0 = entry A i j
  | [], i => by
    show ([] : List Rat).getD i 0 = (([] : List (List Rat)).getD i []).getD j 0
    simp
  | r :: A, 0 => rfl
  | r :: A, i+1 => getD_col j A i

theorem getD_matVec (y : List Rat) (n : Nat) (hy : y.length ≤ n) :
    ∀ (A : List (List Rat)) (i : Nat),
    (matVec A y).getD i 0 = sumN n (fun j => entry A i j * y.getD j 0)
  | [], i => by
    have e : (([] : List (List Rat)).getD i []) = [] := by simp
    show ([] : List Rat).getD i 0 = sumN n (fun j => entry [] i j * y.getD j 0)
    rw [getD_nil0]
    exact ((sumN_congr n _ _ (fun j _ => by
      show (([] : List (List Rat)).getD i []).getD j 0 * y.getD j 0 = 0
      rw [e, getD_nil0]; exact Rat.zero_mul _)).trans (sumN_zero n)).symm
  | r :: A, 0 => dot_eq_sumN r y n hy
  | r :: A, i+1 => getD_matVec y n hy A i

theorem map_congr' {α β : Type} (f g : α → β) :
    ∀ (l : List α), (∀ a, a ∈ l → f a = g a) → l.map f = l.map g
  | [], _ => rfl
  | a :: l, h => by
    have ih := map_congr' f g l (fun x hx => h x (by simp [hx]))
    show f a :: l.map f = g a :: l.map g
    rw [ih, h a (by simp)]

theorem dot_snoc (a b : Rat) : ∀ (x y : List Rat), x.length = y.length →
    dot (x ++ [a]) (y ++ [b]) = dot x y + a * b
  | [], [], _ => by
    show a * b + dot [] [] = dot [] [] + a * b
    rw [dot_nil_l] <;> grind
  | [], c :: y, h => by have : 0 = y.length + 1 := h; omega
  | c :: x, [], h => by have : x.length + 1 = 0 := h; omega
  | c :: x, e :: y, h => by
    have ih := dot_snoc a b x y (by have : x.length + 1 = y.length + 1 := h; omega)
    show c * e + dot (x ++ [a]) (y ++ [b]) = (c * e + dot x y) + a * b
    rw [ih] <;> grind

theorem had_snoc (a b : Rat) : ∀ (x y : List Rat), x.length = y.length →
    had (x ++ [a]) (y ++ [b]) = had x y ++ [a * b]
  | [], [], _ => rfl
  | [], c :: y, h => by have : 0 = y.length + 1 := h; omega
  | c :: x, [], h => by have : x.length + 1 = 0 := h; omega
  | c :: x, e :: y, h => by
    have ih := had_snoc a b x y (by have : x.length + 1 = y.length + 1 := h; omega)
    show c * e :: had (x ++ [a]) (y ++ [b]) = c * e :: (had x y ++ [a * b])
    rw [ih]

theorem dot_zipsub (lam : Rat) : ∀ (b v y : List Rat), b.length = v.length →
    dot (List.zipWith (fun bj vj => bj - lam * vj) b v) y = dot b y - lam * dot v y
  | [], [], y, _ => by
    show dot [] y = dot [] y - lam * dot [] y
    rw [dot_nil_l] <;> grind
  | [], c :: v, _, h => by have : 0 = v.length + 1 := h; omega
  | a :: b, [], _, h => by have : b.length + 1 = 0 := h; omega
  | a :: b, c :: v, [], _ => by
    rw [dot_nil_r, dot_nil_r, dot_nil_r] <;> grind
  | a :: b, c :: v, e :: y, h => by
    have ih := dot_zipsub lam b v y (by have : b.length + 1 = v.length + 1 := h; omega)
    show (a - lam * c) * e + dot (List.zipWith (fun bj vj => bj - lam * vj) b v) y =
      (a * e + dot b y) - lam * (c * e + dot v y)
    rw [ih] <;> grind

theorem dot_zipadd (al : Rat) : ∀ (b v y : List Rat), b.length = v.length →
    dot (List.zipWith (fun x dj => x + al * dj) b v) y = dot b y + al * dot v y
  | [], [], y, _ => by
    show dot [] y = dot [] y + al * dot [] y
    rw [dot_nil_l] <;> grind
  | [], c :: v, _, h => by have : 0 = v.length + 1 := h; omega
  | a :: b, [], _, h => by have : b.length + 1 = 0 := h; omega
  | a :: b, c :: v, [], _ => by
    rw [dot_nil_r, dot_nil_r, dot_nil_r] <;> grind
  | a :: b, c :: v, e :: y, h => by
    have ih := dot_zipadd al b v y (by have : b.length + 1 = v.length + 1 := h; omega)
    show (a + al * c) * e + dot (List.zipWith (fun x dj => x + al * dj) b v) y =
      (a * e + dot b y) + al * (c * e + dot v y)
    rw [ih] <;> grind

theorem dot_ones : ∀ (row : List Rat) (l : List (List Rat)), row.length ≤ l.length →
    dot row (l.map fun _ => (1:Rat)) = total row
  | [], _, _ => dot_nil_l _
  | a :: row, [], h => by have : row.length + 1 ≤ 0 := h; omega
  | a :: row, r :: l, h => by
    have ih := dot_ones row l (by have : row.length + 1 ≤ l.length + 1 := h; omega)
    show a * 1 + dot row (l.map fun _ => (1:Rat)) = a + total row
    rw [ih] <;> grind

theorem had_ones : ∀ (l : List (List Rat)) (y : List Rat), y.length ≤ l.length →
    had (l.map fun _ => (1:Rat)) y = y
  | _, [], _ => had_nil_r _
  | [], b :: y, h => by have : y.length + 1 ≤ 0 := h; omega
  | r :: l, b :: y, h => by
    have ih := had_ones l y (by have : y.length + 1 ≤ l.length + 1 := h; omega)
    show 1 * b :: had (l.map fun _ => (1:Rat)) y = b :: y
    rw [ih, Rat.one_mul]

theorem had_phi_leaf (A : List (List Rat)) (y : List Rat) (h : y.length ≤ A.length) :
    had (Phi A .leaf) y = y := had_ones A y h

theorem had_self : ∀ x : List Rat, had x x = x.map (fun a => a ^ 2)
  | [] => rfl
  | a :: x => by
    have ih := had_self x
    have e : a * a = a ^ 2 := by grind
    show a * a :: had x x = a ^ 2 :: x.map (fun a => a ^ 2)
    rw [ih, e]

theorem foldl_ne : ∀ (l : List Rat) (a : Rat), a ≠ 0 → (∀ x, x ∈ l → x ≠ 0) →
    l.foldl (· * ·) a ≠ 0
  | [], a, ha, _ => ha
  | b :: l, a, ha, hl =>
    foldl_ne l (a * b) (mul_ne0 a b ha (hl b (by simp))) (fun x hx => hl x (by simp [hx]))

/- products over node lists, eraseDups -/

def pr (ξ : Rat) : List Rat → Rat
  | [] => 1
  | x :: l => (ξ - x) * pr ξ l

def Nw (ξ c : Rat) : List Rat → Rat
  | [] => 0
  | x :: l => pr ξ l + (c - x) * Nw ξ c l

def ND : List Rat → Prop
  | [] => True
  | a :: l => a ∉ l ∧ ND l

theorem foldl_pr (ξ : Rat) : ∀ (l : List Rat) (a : Rat),
    (l.map (ξ - ·)).foldl (· * ·) a = a * pr ξ l
  | [], a => by show a = a * 1; grind
  | x :: l, a => by
    show (l.map (ξ - ·)).foldl (· * ·) (a * (ξ - x)) = a * ((ξ - x) * pr ξ l)
    rw [foldl_pr ξ l (a * (ξ - x))]; grind

theorem pr_diff (ξ c : Rat) : ∀ l : List Rat, pr ξ l - pr c l = (ξ - c) * Nw ξ c l
  | [] => by show (1:Rat) - 1 = (ξ - c) * 0; grind
  | x :: l => by
    have ih := pr_diff ξ c l
    show (ξ - x) * pr ξ l - (c - x) * pr c l = (ξ - c) * (pr ξ l + (c - x) * Nw ξ c l)
    grind

theorem pr_root (c : Rat) : ∀ l : List Rat, c ∈ l → pr c l = 0
  | [], h => by cases h
  | x :: l, h => by
    show (c - x) * pr c l = 0
    rcases List.mem_cons.mp h with e | e
    · rw [e]; grind
    · rw [pr_root c l e]; grind

theorem filter_pos' (p : Rat → Bool) (x : Rat) (l : List Rat) (h : p x = true) :
    List.filter p (x :: l) = x :: List.filter p l := by
  first | exact List.filter_cons_of_pos h | simp [List.filter, h]

theorem filter_neg' (p : Rat → Bool) (x : Rat) (l : List Rat) (h : p x = false) :
    List.filter p (x :: l) = List.filter p l := by
  first | exact List.filter_cons_of_neg (by simp [h]) | simp [List.filter, h]

theorem filt_all (p : Rat → Bool) : ∀ l : List Rat, (∀ x, x ∈ l → p x = true) → l.filter p = l
  | [], _ => rfl
  | x :: l, h => by
    rw [filter_pos' p x l (h x (by simp)), filt_all p l (fun y hy => h y (by simp [hy]))]

theorem pr_filter (ξ c : Rat) (p : Rat → Bool) (hp : ∀ x, p x = true ↔ x ≠ c) :
    ∀ l : List Rat, ND l → c ∈ l → pr ξ (l.filter p) * (ξ - c) = pr ξ l
  | [], _, h => by cases h
  | x :: l, hn, h => by
    have hn' : x ∉ l ∧ ND l := hn
    by_cases hx : x = c
    · have hpx : p x = false := by
        cases hq : p x with
        | false => rfl
        | true => exact absurd hx ((hp x).mp hq)
      rw [filter_neg' p x l hpx,
        filt_all p l (fun y hy => (hp y).mpr (fun e => hn'.1 (by rw [hx, ← e]; exact hy)))]
      show pr ξ l * (ξ - c) = (ξ - x) * pr ξ l
      rw [hx]; grind
    · have hc : c ∈ l := by
        rcases List.mem_cons.mp h with e | e
        · exact absurd e.symm hx
        · exact e
      have ih := pr_filter ξ c p hp l hn'.2 hc
      rw [filter_pos' p x l ((hp x).mpr hx)]
      show (ξ - x) * pr ξ (l.filter p) * (ξ - c) = (ξ - x) * pr ξ l
      rw [← ih]; grind

theorem filt_len (p : Rat → Bool) : ∀ l : List Rat, (l.filter p).length ≤ l.length
  | [] => by first | exact Nat.le_refl _ | simp
  | x :: l => by
    have ih := filt_len p l
    have hT : p x = true → (List.filter p (x :: l)).length ≤ (x :: l).length := by
      intro h
      rw [filter_pos' p x l h]
      show (List.filter p l).length + 1 ≤ l.length + 1
      omega
    have hF : p x = false → (List.filter p (x :: l)).length ≤ (x :: l).length := by
      intro h
      rw [filter_neg' p x l h]
      show (List.filter p l).length ≤ l.length + 1
      omega
    cases h : p x with
    | true => exact hT h
    | false => exact hF h

theorem bne_spec (x a : Rat) : ((!(x == a)) = true) ↔ x ≠ a := by
  first
    | (simp; done)
    | (by_cases h : x = a <;> simp [h]; done)
    | grind

theorem ed_cons' (a : Rat) (l : List Rat) : ∃ l' : List Rat,
    (a :: l).eraseDups = a :: l'.eraseDups ∧ l'.length ≤ l.length ∧
      (∀ x, x ∈ l' ↔ (x ∈ l ∧ x ≠ a)) := by
  refine ⟨_, List.eraseDups_cons, ?_, ?_⟩
  · first
      | exact List.length_filter_le _ _
      | exact filt_len _ _
  · intro x
    constructor
    · intro h
      have h' := List.mem_filter.mp h
      exact ⟨h'.1, (bne_spec x a).mp h'.2⟩
    · intro h
      exact List.mem_filter.mpr ⟨h.1, (bne_spec x a).mpr h.2⟩

theorem ed_spec : ∀ (n : Nat) (l : List Rat), l.length ≤ n →
    ND l.eraseDups ∧ ∀ x, x ∈ l.eraseDups ↔ x ∈ l
  | _, [], _ => by
    have e : ([] : List Rat).eraseDups = [] := by first | rfl | simp
    rw [e]; exact ⟨True.intro, fun x => Iff.rfl⟩
  | 0, a :: l, h => by have : l.length + 1 ≤ 0 := h; omega
  | n+1, a :: l, h => by
    obtain ⟨l', e, hl, hm⟩ := ed_cons' a l
    have ih := ed_spec n l' (by have : l.length + 1 ≤ n + 1 := h; omega)
    rw [e]
    have nd : ND (a :: l'.eraseDups) := by
      show a ∉ l'.eraseDups ∧ ND l'.eraseDups
      exact ⟨fun ha => ((hm a).mp ((ih.2 a).mp ha)).2 rfl, ih.1⟩
    refine ⟨nd, fun x => ?_⟩
    constructor
    · intro hx
      rcases List.mem_cons.mp hx with e1 | e1
      · exact List.mem_cons.mpr (Or.inl e1)
      · exact List.mem_cons.mpr (Or.inr ((hm x).mp ((ih.2 x).mp e1)).1)
    · intro hx
      rcases List.mem_cons.mp hx with e1 | e1
      · exact List.mem_cons.mpr (Or.inl e1)
      · by_cases hxa : x = a
        · exact List.mem_cons.mpr (Or.inl hxa)
        · exact List.mem_cons.mpr (Or.inr ((ih.2 x).mpr ((hm x).mpr ⟨e1, hxa⟩)))

theorem mem_zip_getD : ∀ (x y : List Rat) (j : Nat), j < x.length → j < y.length →
    (x.getD j 0, y.getD j 0) ∈ x.zip y
  | [], _, j, h, _ => by have : j < 0 := h; omega
  | a :: x, [], j, _, h => by have : j < 0 := h; omega
  | a :: x, b :: y, 0, _, _ => by
    show (a, b) ∈ (a, b) :: x.zip y
    exact List.mem_cons.mpr (Or.inl rfl)
  | a :: x, b :: y, j+1, h1, h2 => by
    show (x.getD j 0, y.getD j 0) ∈ (a, b) :: x.zip y
    exact List.mem_cons.mpr (Or.inr (mem_zip_getD x y j
      (by have : j + 1 < x.length + 1 := h1; omega)
      (by have : j + 1 < y.length + 1 := h2; omega)))

theorem mem_zf (x y : List Rat) (j : Nat) (h1 : j < x.length) (h2 : j < y.length)
    (h : x.getD j 0 ≠ 0) :
    y.getD j 0 ∈ ((x.zip y).filter fun p => p.1 ≠ 0).map (·.2) := by
  refine List.mem_map.mpr ⟨(x.getD j 0, y.getD j 0),
    List.mem_filter.mpr ⟨mem_zip_getD x y j h1 h2, ?_⟩, rfl⟩
  first | exact decide_eq_true h | simp [h] | simpa using h

/- casts and the density identity -/

theorem cast0 : ((0 : Nat) : Rat) = 0 := by first | rfl | simp | grind
theorem cast1 : ((1 : Nat) : Rat) = 1 := by first | rfl | simp | grind

theorem cadd (a b : Nat) : ((a + b : Nat) : Rat) = (a : Rat) + (b : Rat) := by
  first
    | exact Rat.natCast_add a b
    | exact Rat.natCast_add
    | (push_cast; rfl)
    | norm_cast
    | simp
    | grind

theorem cmul (a : Nat) : ∀ b : Nat, ((a * b : Nat) : Rat) = (a : Rat) * (b : Rat)
  | 0 => by
    show ((0:Nat):Rat) = (a:Rat) * ((0:Nat):Rat)
    rw [cast0]; grind
  | b+1 => by
    have e : a * (b + 1) = a * b + a := Nat.mul_succ a b
    rw [e, cadd, cadd, cmul a b, cast1]; grind

theorem cnonneg : ∀ n : Nat, (0 : Rat) ≤ (n : Rat)
  | 0 => by
    rw [cast0]
    first | exact Rat.le_refl | exact Rat.le_refl _ | decide | grind
  | n+1 => by
    have ih := cnonneg n
    rw [cadd, cast1]; grind

theorem cast_pos' (n : Nat) (h : 1 ≤ n) : (n : Rat) ≠ 0 ∧ (n : Rat) + 2 ≠ 0 := by
  have h0 := cnonneg (n - 1)
  have e : n = (n - 1) + 1 := by omega
  have e2 := cadd (n - 1) 1
  rw [← e, cast1] at e2
  constructor <;> grind

theorem one_div_mul (d : Rat) (h : d ≠ 0) : 1 / d * d = 1 := by grind

theorem alg_id (x γ : Rat) (hx : x ≠ 0) (hy : x + 2 ≠ 0) (hg : γ ≠ 0) :
    1 * (1 / ((x + 2) * (x * γ))) + (-1/2) * (1 / (x * γ)) + (1/2) * (1 / ((x + 2) * γ)) = 0 := by
  have h1 := one_div_mul _ (mul_ne0 _ _ hy (mul_ne0 _ _ hx hg))
  have h2 := one_div_mul _ (mul_ne0 _ _ hx hg)
  have h3 := one_div_mul _ (mul_ne0 _ _ hy hg)
  generalize 1 / ((x + 2) * (x * γ)) = A at h1 ⊢
  generalize 1 / (x * γ) = B at h2 ⊢
  generalize 1 / ((x + 2) * γ) = C at h3 ⊢
  have h20 : (2:Rat) ≠ 0 := by first | decide | grind
  have hD : (2:Rat) * ((x + 2) * (x * γ)) ≠ 0 :=
    mul_ne0 _ _ h20 (mul_ne0 _ _ hy (mul_ne0 _ _ hx hg))
  have hp : (1 * A + (-1/2) * B + (1/2) * C) * (2 * ((x + 2) * (x * γ))) = 0 := by grind
  rcases mul_eq0 _ _ hp with h | h
  · exact h
  · exact absurd h hD

theorem gam_id (r g : Nat) (hr : 1 ≤ r) (hg : 1 ≤ g) :
    1 * (1 / (((1 + 1 + r) * (1 * (1 * 1) * (r * g)) : Nat) : Rat))
      + (-1/2) * (1 / ((r * g : Nat) : Rat))
      + (1/2) * (1 / (((r + 1 + 1) * (g * (1 * 1) * (1 * 1)) : Nat) : Rat)) = 0 := by
  have E1 : (((1 + 1 + r) * (1 * (1 * 1) * (r * g)) : Nat) : Rat) =
      ((r:Rat) + 2) * ((r:Rat) * (g:Rat)) := by
    simp only [cmul, cadd, cast1] <;> grind
  have E2 : ((r * g : Nat) : Rat) = (r:Rat) * (g:Rat) := cmul r g
  have E3 : (((r + 1 + 1) * (g * (1 * 1) * (1 * 1)) : Nat) : Rat) =
      ((r:Rat) + 2) * (g:Rat) := by
    simp only [cmul, cadd, cast1] <;> grind
  rw [E1, E2, E3]
  exact alg_id _ _ (cast_pos' r hr).1 (cast_pos' r hr).2 (cast_pos' g hg).1

/- trees -/

theorem order_pos : ∀ t : BTree, 1 ≤ t.order
  | .leaf => Nat.le_refl 1
  | .graft t u => by
    have := order_pos t
    show 1 ≤ t.order + u.order
    omega

theorem gk_pos : ∀ t : BTree, 1 ≤ t.gammaKids
  | .leaf => Nat.le_refl 1
  | .graft t u => by
    have h1 := gk_pos t
    have h2 := gk_pos u
    have h3 := order_pos u
    show 1 ≤ t.gammaKids * (u.order * u.gammaKids)
    first
      | exact Nat.mul_le_mul h1 (Nat.mul_le_mul h3 h2)
      | exact Nat.mul_pos h1 (Nat.mul_pos h3 h2)

theorem order_eq_one (t : BTree) (h : t.order ≤ 1) : t = .leaf := by
  cases t with
  | leaf => rfl
  | graft a b =>
    have ha := order_pos a
    have hb := order_pos b
    have h' : a.order + b.order ≤ 1 := h
    omega

theorem small_trees (u : BTree) (hu : u.order ≤ 3) :
    u = .leaf ∨ u = .graft .leaf .leaf ∨ u = .graft (.graft .leaf .leaf) .leaf ∨
      u = .graft .leaf (.graft .leaf .leaf) := by
  cases u with
  | leaf => exact Or.inl rfl
  | graft a b =>
    have ha := order_pos a
    have hb := order_pos b
    have hu' : a.order + b.order ≤ 3 := hu
    cases a with
    | leaf =>
      cases b with
      | leaf => exact Or.inr (Or.inl rfl)
      | graft p q =>
        have hp := order_pos p
        have hq := order_pos q
        have h3 : 1 + (p.order + q.order) ≤ 3 := hu'
        have ep := order_eq_one p (by omega)
        have eq := order_eq_one q (by omega)
        subst ep; subst eq
        exact Or.inr (Or.inr (Or.inr rfl))
    | graft p q =>
      have hp := order_pos p
      have hq := order_pos q
      have h3 : (p.order + q.order) + b.order ≤ 3 := hu'
      have ep := order_eq_one p (by omega)
      have eq := order_eq_one q (by omega)
      have eb := order_eq_one b (by omega)
      subst ep; subst eq; subst eb
      exact Or.inr (Or.inr (Or.inl rfl))

def addL (t : BTree) : Nat → BTree
  | 0 => t
  | n+1 => .graft (addL t n) .leaf

theorem order_addL (t : BTree) : ∀ n : Nat, (addL t n).order = t.order + n
  | 0 => rfl
  | n+1 => by
    have ih := order_addL t n
    show (addL t n).order + 1 = t.order + (n+1)
    omega

def cF (M : Tableau) (j : Nat) : Rat := (nodes M.A).getD j 0
def bF (M : Tableau) (j : Nat) : Rat := M.b.getD j 0
def dF (M : Tableau) (j : Nat) : Rat := (d7 M).getD j 0
def vF (M : Tableau) (xi : Rat) (j : Nat) : Rat := (vRow M xi).getD j 0
def pF (M : Tableau) (t : BTree) (j : Nat) : Rat := (Phi M.A t).getD j 0
def aF (M : Tableau) (t : BTree) (j : Nat) : Rat := (matVec M.A (Phi M.A t)).getD j 0
def PiX (M : Tableau) (xi : Rat) : Rat := ((nodesJ M).map (xi - ·)).foldl (· * ·) 1

def eL (M : Tableau) (xi alpha : Rat) : BTree → Rat
  | .leaf => 1
  | .graft t u => eL M xi alpha t * dot (row14 M xi alpha) (Phi M.A u)

structure Hyp (M : Tableau) (s : Nat) (xi : Rat) : Prop where
  hw : WellFormed M s
  ho : HasOrder M 9
  h1 : HypH1 M
  h2 : HypH2 M
  hxi : xi ∉ nodesJ M

theorem PiX_eq (M : Tableau) (xi : Rat) : PiX M xi = pr xi (nodesJ M) := by
  unfold PiX
  rw [foldl_pr xi (nodesJ M) 1]
  exact Rat.one_mul _

theorem nodesJ_nd (M : Tableau) : ND (nodesJ M) := by
  unfold nodesJ
  exact (ed_spec _ _ (Nat.le_refl _)).1

variable {M : Tableau} {s : Nat} {xi : Rat}

theorem vRow_len (H : Hyp M s xi) : (vRow M xi).length = s := by
  simp [vRow, vecMat, d7, delta1, nodes, H.hw.1, H.hw.2.2]

theorem row14_len (H : Hyp M s xi) (alpha : Rat) : (row14 M xi alpha).length = s := by
  simp [row14, vecMat, d7, delta1, nodes, H.hw.1, H.hw.2.2]

theorem delta_len (H : Hyp M s xi) : (delta1 M).length = s := by
  simp [delta1, vecMat, nodes, H.hw.1, H.hw.2.2]

theorem d7_len (H : Hyp M s xi) : (d7 M).length = s := by
  simp [d7, delta1, vecMat, nodes, H.hw.1, H.hw.2.2]

theorem nodes_len (H : Hyp M s xi) : (nodes M.A).length = s := by
  simp [nodes, H.hw.1]

theorem dF_eq (M : Tableau) (j : Nat) : dF M j = (delta1 M).getD j 0 / kappa M := by
  unfold dF d7
  exact getD_map_z (fun x => x / kappa M) (zdiv _) _ _

theorem K3z (M : Tableau) (xi : Rat) (j : Nat) (h : dF M j = 0) : vF M xi j = 0 := by
  unfold vF vRow
  refine getD_zipWith_z _ ?_ _ _ j h
  intro b
  first | exact Rat.zero_mul _ | simp

theorem matVec_ones (H : Hyp M s xi) : matVec M.A (Phi M.A .leaf) = nodes M.A := by
  show M.A.map (fun row => dot row (M.A.map fun _ => (1:Rat))) = M.A.map total
  exact map_congr' _ _ _ (fun row hr => dot_ones row M.A (by
    have := H.hw.2.1 row hr
    have := H.hw.1
    omega))

theorem phi_ll (H : Hyp M s xi) : Phi M.A (.graft .leaf .leaf) = nodes M.A := by
  show had (Phi M.A .leaf) (matVec M.A (Phi M.A .leaf)) = nodes M.A
  rw [matVec_ones H]
  exact had_phi_leaf M.A _ (by simp [nodes])

theorem aF_leaf (H : Hyp M s xi) (j : Nat) : aF M .leaf j = cF M j := by
  show (matVec M.A (Phi M.A .leaf)).getD j 0 = (nodes M.A).getD j 0
  rw [matVec_ones H]

theorem pF_leaf (H : Hyp M s xi) (j : Nat) (hj : j < s) : pF M .leaf j = 1 := by
  show ((M.A).map fun _ => (1:Rat)).getD j 0 = 1
  exact getD_ones _ _ (by have := H.hw.1; omega)

theorem pF_graft (M : Tableau) (t u : BTree) (j : Nat) :
    pF M (.graft t u) j = pF M t j * aF M u j := by
  show (had (Phi M.A t) (matVec M.A (Phi M.A u))).getD j 0 =
    (Phi M.A t).getD j 0 * (matVec M.A (Phi M.A u)).getD j 0
  exact getD_had _ _ _

theorem pF_addL (H : Hyp M s xi) (t : BTree) (j : Nat) :
    ∀ i : Nat, pF M (addL t i) j = pw (cF M j) i * pF M t j
  | 0 => by
    show pF M t j = 1 * pF M t j
    grind
  | i+1 => by
    have ih := pF_addL H t j i
    show pF M (.graft (addL t i) .leaf) j = cF M j * pw (cF M j) i * pF M t j
    rw [pF_graft, ih, aF_leaf H] <;> grind

/-- `(u A) . y = u . (A y)`. -/
theorem dot_vecMat (H : Hyp M s xi) (u y : List Rat) (hy : y.length ≤ s) :
    dot (vecMat u M.A) y = sumN s (fun i => u.getD i 0 * (matVec M.A y).getD i 0) := by
  have hA : M.A.length = s := H.hw.1
  have e1 : dot (vecMat u M.A) y =
      sumN s (fun j => sumN s (fun i => u.getD i 0 * (entry M.A i j * y.getD j 0))) := by
    rw [dot_eq_sumN (vecMat u M.A) y s hy]
    exact sumN_congr _ _ _ (fun j hj => by
      have hc : (M.A.map fun row => row.getD j 0).length ≤ s := by
        first | (rw [List.length_map]; omega) | simp [hA]
      rw [vecMat_getD u M.A j (by omega),
        dot_eq_sumN u (M.A.map fun row => row.getD j 0) s hc, sumN_mul_r]
      exact sumN_congr _ _ _ (fun i _ => by rw [getD_col]; grind))
  have e2 : sumN s (fun i => u.getD i 0 * (matVec M.A y).getD i 0) =
      sumN s (fun i => sumN s (fun j => u.getD i 0 * (entry M.A i j * y.getD j 0))) :=
    sumN_congr _ _ _ (fun i _ => by rw [getD_matVec y s hy, ← sumN_mul])
  rw [e1, e2]
  exact sumN_swap s s (fun i j => u.getD i 0 * (entry M.A i j * y.getD j 0))

theorem ordsum (H : Hyp M s xi) (u : BTree) (hu : u.order ≤ 9) :
    sumN s (fun j => bF M j * pF M u j) = 1 / (u.gamma : Rat) := by
  have e : dot M.b (Phi M.A u) = 1 / (u.gamma : Rat) := H.ho u hu
  exact (dot_eq_sumN M.b (Phi M.A u) s
    (by have := phi_length M.A u; have := H.hw.1; omega)).symm.trans e

theorem delta_getD (H : Hyp M s xi) (j : Nat) (hj : j < s) :
    (delta1 M).getD j 0 = (vecMat (had M.b (nodes M.A)) M.A).getD j 0
      - (M.b.getD j 0) * (1 - (cF M j) ^ 2) / 2 := by
  have hA := H.hw.1
  have hb := H.hw.2.2
  have hn := nodes_len H
  have hv : (vecMat (had M.b (nodes M.A)) M.A).length = s := by simp [vecMat, hA]
  have hz : (List.zipWith (fun bj cj : Rat => bj * (1 - cj ^ 2) / 2) M.b (nodes M.A)).length
      = s := by simp [hb, hn]
  have e1 := getD_zipWith_lt (fun a b : Rat => a - b) (vecMat (had M.b (nodes M.A)) M.A)
    (List.zipWith (fun bj cj : Rat => bj * (1 - cj ^ 2) / 2) M.b (nodes M.A)) j
    (by omega) (by omega)
  have e2 := getD_zipWith_lt (fun bj cj : Rat => bj * (1 - cj ^ 2) / 2) M.b (nodes M.A) j
    (by omega) (by omega)
  rw [e2] at e1
  exact e1

theorem K1d (H : Hyp M s xi) (t : BTree) (ht : t.order ≤ 7) :
    sumN s (fun j => (delta1 M).getD j 0 * pF M t j) = 0 := by
  have hr := order_pos t
  have hy : (Phi M.A t).length ≤ s := by have := phi_length M.A t; have := H.hw.1; omega
  have o1 : sumN s (fun j => bF M j * pF M (.graft (.graft .leaf .leaf) t) j) =
      1 / (((1 + 1 + t.order) * (1 * (1 * 1) * (t.order * t.gammaKids)) : Nat) : Rat) :=
    ordsum H (.graft (.graft .leaf .leaf) t) (by show 1 + 1 + t.order ≤ 9; omega)
  have o2 : sumN s (fun j => bF M j * pF M t j) = 1 / ((t.order * t.gammaKids : Nat) : Rat) :=
    ordsum H t (by omega)
  have o3 : sumN s (fun j => bF M j * pF M (addL t 2) j) =
      1 / (((t.order + 1 + 1) * (t.gammaKids * (1 * 1) * (1 * 1)) : Nat) : Rat) :=
    ordsum H (addL t 2) (by show t.order + 1 + 1 ≤ 9; omega)
  have eV : sumN s (fun j => (vecMat (had M.b (nodes M.A)) M.A).getD j 0 * pF M t j) =
      sumN s (fun j => bF M j * pF M (.graft (.graft .leaf .leaf) t) j) := by
    have e1 := dot_eq_sumN (vecMat (had M.b (nodes M.A)) M.A) (Phi M.A t) s hy
    have e2 := dot_vecMat H (had M.b (nodes M.A)) (Phi M.A t) hy
    refine (e1.symm.trans e2).trans (sumN_congr _ _ _ (fun i hi => ?_))
    rw [getD_had, pF_graft, pF_graft, pF_leaf H i hi, aF_leaf H]
    simp only [bF, cF, aF] <;> grind
  have e3 : sumN s (fun j => bF M j * pF M (addL t 2) j) =
      sumN s (fun j => bF M j * (pw (cF M j) 2 * pF M t j)) :=
    sumN_congr _ _ _ (fun j _ => by rw [pF_addL H])
  have e0 : sumN s (fun j => (delta1 M).getD j 0 * pF M t j) =
      sumN s (fun j => 1 * ((vecMat (had M.b (nodes M.A)) M.A).getD j 0 * pF M t j) +
        (-1/2) * (bF M j * pF M t j) + (1/2) * (bF M j * (pw (cF M j) 2 * pF M t j))) :=
    sumN_congr _ _ _ (fun j hj => by
      rw [delta_getD H j hj]
      simp only [pw, bF] <;> grind)
  rw [e0, sumN_lin3, eV, ← e3, o1, o2, o3]
  exact gam_id _ _ hr (gk_pos t)

/-- Lemma 3.1 (k = 1) divided by kappa. -/
theorem K1 (H : Hyp M s xi) (t : BTree) (ht : t.order ≤ 7) :
    sumN s (fun j => dF M j * pF M t j) = 0 := by
  have e : sumN s (fun j => dF M j * pF M t j) =
      sumN s (fun j => (1 / kappa M) * ((delta1 M).getD j 0 * pF M t j)) :=
    sumN_congr _ _ _ (fun j _ => by rw [dF_eq]; grind)
  rw [e, sumN_mul, K1d H t ht]
  exact Rat.mul_zero _

theorem K2 (H : Hyp M s xi) : sumN s (fun j => dF M j * pw (cF M j) 7) = 1 := by
  have hk : kappa M ≠ 0 := H.h1.2
  have e0 : kappa M =
      sumN s (fun j => (delta1 M).getD j 0 * ((nodes M.A).map (fun x => x ^ 7)).getD j 0) :=
    dot_eq_sumN _ _ s (by simp [nodes, H.hw.1])
  have e1 : sumN s (fun j => dF M j * pw (cF M j) 7) =
      sumN s (fun j => (1 / kappa M) *
        ((delta1 M).getD j 0 * ((nodes M.A).map (fun x => x ^ 7)).getD j 0)) :=
    sumN_congr _ _ _ (fun j hj => by
      have hl : j < (nodes M.A).length := by
        have h1 : (nodes M.A).length = M.A.length := by simp [nodes]
        have h2 := H.hw.1
        omega
      rw [dF_eq, getD_map0 (fun x => x ^ 7) (nodes M.A) j hl, pw7]
      show _ = 1 / kappa M * ((delta1 M).getD j 0 * ((nodes M.A).getD j 0) ^ 7)
      unfold cF
      grind)
  rw [e1, sumN_mul, ← e0]
  grind

theorem nodesJ_mem (H : Hyp M s xi) (j : Nat) (hj : j < s) (hd : dF M j ≠ 0) :
    cF M j ∈ nodesJ M := by
  have hδ : (delta1 M).getD j 0 ≠ 0 := fun h0 => hd (by rw [dF_eq, h0]; exact zdiv _)
  have hn := nodes_len H
  have hl := delta_len H
  have h1 := mem_zf (delta1 M) (nodes M.A) j (by omega) (by omega) hδ
  unfold nodesJ
  exact ((ed_spec _ _ (Nat.le_refl _)).2 _).mpr h1

theorem vF_eq (H : Hyp M s xi) (j : Nat) (hj : j < s) :
    vF M xi j = dF M j * pr xi ((nodesJ M).filter (· ≠ cF M j)) := by
  have h1 : j < (d7 M).length := by have := d7_len H; omega
  have h2 : j < (nodes M.A).length := by have := nodes_len H; omega
  have e := getD_zipWith_lt
    (fun dj cj => dj * (((nodesJ M).filter (· ≠ cj)).map (xi - ·)).foldl (· * ·) 1)
    (d7 M) (nodes M.A) j h1 h2
  have e2 := foldl_pr xi ((nodesJ M).filter (· ≠ cF M j)) 1
  rw [Rat.one_mul] at e2
  rw [← e2]
  exact e

/-- The filtered product identity for `vRow`. -/
theorem K3 (H : Hyp M s xi) (j : Nat) (hj : j < s) :
    vF M xi j * (xi - cF M j) = dF M j * PiX M xi := by
  by_cases hd : dF M j = 0
  · rw [K3z M xi j hd, hd]; grind
  · have e := pr_filter xi (cF M j) (fun x => decide (x ≠ cF M j))
      (fun x => by first | exact decide_eq_true_iff | simp) (nodesJ M) (nodesJ_nd M)
      (nodesJ_mem H j hj hd)
    rw [vF_eq H j hj, PiX_eq, ← e]; grind

theorem K5 (H : Hyp M s xi) : PiX M xi ≠ 0 := by
  unfold PiX
  refine foldl_ne _ 1 (by first | decide | grind) (fun x hx h0 => ?_)
  obtain ⟨y, hy, e⟩ := List.mem_map.mp hx
  have e' : xi - y = x := e
  have e2 : xi = y := by grind
  exact H.hxi (by rw [e2]; exact hy)

theorem vF_N (H : Hyp M s xi) (j : Nat) (hj : j < s) :
    vF M xi j = dF M j * Nw xi (cF M j) (nodesJ M) := by
  by_cases hd : dF M j = 0
  · rw [K3z M xi j hd, hd]; grind
  · have hm := nodesJ_mem H j hj hd
    have h3 := K3 H j hj
    have hr := pr_root (cF M j) (nodesJ M) hm
    have hdiff := pr_diff xi (cF M j) (nodesJ M)
    have hne : xi - cF M j ≠ 0 := fun h0 => H.hxi (by
      have e : xi = cF M j := by grind
      rw [e]; exact hm)
    have h6 : pr xi (nodesJ M) = (xi - cF M j) * Nw xi (cF M j) (nodesJ M) := by
      rw [hr] at hdiff; grind
    rw [PiX_eq, h6] at h3
    have h4 : (vF M xi j - dF M j * Nw xi (cF M j) (nodesJ M)) * (xi - cF M j) = 0 := by
      grind
    rcases mul_eq0 _ _ h4 with h5 | h5
    · grind
    · exact absurd h5 hne

/-- `(v A + alpha d) . Phi(u) = v . (A Phi(u))` for `|u| ≤ 7`. -/
theorem row14_dot (H : Hyp M s xi) (alpha : Rat) (u : BTree) (hu : u.order ≤ 7) :
    dot (row14 M xi alpha) (Phi M.A u) = sumN s (fun j => vF M xi j * aF M u j) := by
  have hl : (vecMat (vRow M xi) M.A).length = (d7 M).length := by
    have h1 : (vecMat (vRow M xi) M.A).length = s := by simp [vecMat, H.hw.1]
    have h2 := d7_len H
    omega
  have hy : (Phi M.A u).length ≤ s := by have := phi_length M.A u; have := H.hw.1; omega
  have e1 : dot (d7 M) (Phi M.A u) = 0 :=
    (dot_eq_sumN (d7 M) (Phi M.A u) s hy).trans (K1 H u hu)
  have e2 := dot_vecMat H (vRow M xi) (Phi M.A u) hy
  have e3 := dot_zipadd alpha (vecMat (vRow M xi) M.A) (d7 M) (Phi M.A u) hl
  rw [e1, e2] at e3
  have e4 : dot (row14 M xi alpha) (Phi M.A u) =
      sumN s (fun i => (vRow M xi).getD i 0 * (matVec M.A (Phi M.A u)).getD i 0) + alpha * 0 :=
    e3
  rw [e4]
  show sumN s (fun j => vF M xi j * aF M u j) + alpha * 0 = sumN s (fun j => vF M xi j * aF M u j)
  grind

theorem d_leaves (H : Hyp M s xi) (t : BTree) (i : Nat) (h : t.order + i ≤ 7) :
    sumN s (fun j => dF M j * (pw (cF M j) i * pF M t j)) = 0 := by
  have e := K1 H (addL t i) (by have := order_addL t i; omega)
  rw [← e]
  exact sumN_congr _ _ _ (fun j _ => by rw [pF_addL H])

theorem d_leaves_a (H : Hyp M s xi) (u : BTree) (i : Nat) (h : u.order + 1 + i ≤ 7) :
    sumN s (fun j => dF M j * (pw (cF M j) i * aF M u j)) = 0 := by
  have e := d_leaves H (.graft .leaf u) i (by show 1 + u.order + i ≤ 7; omega)
  rw [← e]
  exact sumN_congr _ _ _ (fun j hj => by rw [pF_graft, pF_leaf H j hj] <;> grind)

theorem d_pow (H : Hyp M s xi) (i : Nat) (h : i ≤ 6) :
    sumN s (fun j => dF M j * (pw (cF M j) i * 1)) = 0 := by
  have e := d_leaves H .leaf i (by show 1 + i ≤ 7; omega)
  rw [← e]
  exact sumN_congr _ _ _ (fun j hj => by rw [pF_leaf H j hj])

theorem N_step (x : Rat) (l : List Rat) (m : Nat) :
    sumN s (fun j => dF M j * (pw (cF M j) m * Nw xi (cF M j) (x :: l))) =
      sumN s (fun j => pr xi l * (dF M j * (pw (cF M j) m * 1)) +
        1 * (dF M j * (pw (cF M j) (m+1) * Nw xi (cF M j) l)) +
        (-x) * (dF M j * (pw (cF M j) m * Nw xi (cF M j) l))) :=
  sumN_congr _ _ _ (fun j _ => by
    show dF M j * (pw (cF M j) m * (pr xi l + (cF M j - x) * Nw xi (cF M j) l)) =
      pr xi l * (dF M j * (pw (cF M j) m * 1)) +
      1 * (dF M j * (cF M j * pw (cF M j) m * Nw xi (cF M j) l)) +
      (-x) * (dF M j * (pw (cF M j) m * Nw xi (cF M j) l))
    grind)

theorem NA (H : Hyp M s xi) : ∀ (l : List Rat) (m : Nat), m + l.length ≤ 7 →
    sumN s (fun j => dF M j * (pw (cF M j) m * Nw xi (cF M j) l)) = 0
  | [], m, _ =>
    (sumN_congr _ _ _ (fun j _ => by
      show dF M j * (pw (cF M j) m * 0) = 0
      grind)).trans (sumN_zero s)
  | x :: l, m, h => by
    have h' : m + (l.length + 1) ≤ 7 := h
    have i0 := d_pow H m (by omega)
    have i1 := NA H l (m+1) (by omega)
    have i2 := NA H l m (by omega)
    rw [N_step, sumN_lin3, i0, i1, i2]; grind

theorem NB (H : Hyp M s xi) : ∀ (l : List Rat) (x : Rat) (m : Nat), m + l.length = 7 →
    sumN s (fun j => dF M j * (pw (cF M j) m * Nw xi (cF M j) (x :: l))) = 1
  | [], x, m, h => by
    have h' : m + 0 = 7 := h
    have hm : m = 7 := by omega
    subst hm
    refine (sumN_congr _ _ _ (fun j _ => ?_)).trans (K2 H)
    show dF M j * (pw (cF M j) 7 * (1 + (cF M j - x) * 0)) = dF M j * pw (cF M j) 7
    grind
  | y :: l, x, m, h => by
    have h' : m + (l.length + 1) = 7 := h
    have i0 := d_pow H m (by omega)
    have i1 := NB H l y (m+1) (by omega)
    have i2 := NA H (y :: l) m (by show m + (l.length + 1) ≤ 7; omega)
    rw [N_step, sumN_lin3, i0, i1, i2]; grind

/-- `v . 1 = 1` (divided differences, in Newton form). -/
theorem K4 (H : Hyp M s xi) : sumN s (fun j => vF M xi j) = 1 := by
  have hlen : (nodesJ M).length = 8 := H.h1.1
  have key : ∀ l : List Rat, l.length = 8 →
      sumN s (fun j => dF M j * (pw (cF M j) 0 * Nw xi (cF M j) l)) = 1 := by
    intro l hl
    cases l with
    | nil => have : (0:Nat) = 8 := hl; omega
    | cons x l => exact NB H l x 0 (by have : l.length + 1 = 8 := hl; omega)
  rw [← key (nodesJ M) hlen]
  exact sumN_congr _ _ _ (fun j hj => by
    rw [vF_N H j hj]
    show _ = dF M j * (1 * Nw xi (cF M j) (nodesJ M))
    grind)

theorem v_pow (H : Hyp M s xi) (w : Nat → Rat) : ∀ k : Nat,
    (∀ i, i < k → sumN s (fun j => dF M j * (pw (cF M j) i * w j)) = 0) →
    sumN s (fun j => vF M xi j * (pw (cF M j) k * w j)) =
      pw xi k * sumN s (fun j => vF M xi j * w j) := by
  intro k
  induction k with
  | zero =>
    intro _
    have e0 : sumN s (fun j => vF M xi j * (pw (cF M j) 0 * w j)) =
        sumN s (fun j => vF M xi j * w j) :=
      sumN_congr _ _ _ (fun j _ => by simp only [pw] <;> grind)
    rw [e0]
    simp only [pw] <;> grind
  | succ k ih =>
    intro hd
    have e1 := ih (fun i hi => hd i (by omega))
    have e2 := hd k (by omega)
    have e3 : sumN s (fun j => vF M xi j * (pw (cF M j) (k+1) * w j)) =
        sumN s (fun j => xi * (vF M xi j * (pw (cF M j) k * w j)) +
          (- PiX M xi) * (dF M j * (pw (cF M j) k * w j))) :=
      sumN_congr _ _ _ (fun j hj => by
        have h3 := K3 H j hj
        simp only [pw] <;> grind)
    rw [e3, sumN_lin2, e1, e2]
    simp only [pw] <;> grind

theorem v_powc (H : Hyp M s xi) (k : Nat) (hk : k ≤ 7) :
    sumN s (fun j => vF M xi j * (pw (cF M j) k * 1)) = pw xi k := by
  have h1 := v_pow H (fun _ => 1) k (fun i hi => d_pow H i (by omega))
  have h4 : sumN s (fun j => vF M xi j * 1) = 1 :=
    (sumN_congr _ _ _ (fun j _ => by grind)).trans (K4 H)
  rw [h1, h4] <;> grind

theorem v_mono (H : Hyp M s xi) (p w : Nat → Rat) (κ : Rat) (k : Nat) (hk : k ≤ 7)
    (hp : ∀ j, j < s → dF M j ≠ 0 → p j = κ * pw (cF M j) k)
    (hw' : ∀ i, i < k → sumN s (fun j => dF M j * (pw (cF M j) i * w j)) = 0) :
    sumN s (fun j => vF M xi j * (p j * w j)) =
      sumN s (fun j => vF M xi j * p j) * sumN s (fun j => vF M xi j * w j) := by
  have pt : ∀ j, j < s → ∀ z : Rat,
      vF M xi j * (p j * z) = κ * (vF M xi j * (pw (cF M j) k * z)) := by
    intro j hj z
    by_cases hd : dF M j = 0
    · rw [K3z M xi j hd] <;> grind
    · rw [hp j hj hd] <;> grind
  have e1 : sumN s (fun j => vF M xi j * (p j * w j)) =
      κ * (pw xi k * sumN s (fun j => vF M xi j * w j)) := by
    rw [← v_pow H w k hw', ← sumN_mul]
    exact sumN_congr _ _ _ (fun j hj => pt j hj (w j))
  have e2 : sumN s (fun j => vF M xi j * p j) = κ * pw xi k := by
    have h5 : sumN s (fun j => vF M xi j * p j) =
        sumN s (fun j => κ * (vF M xi j * (pw (cF M j) k * 1))) :=
      sumN_congr _ _ _ (fun j hj => by have := pt j hj 1; grind)
    rw [h5, sumN_mul, v_powc H k hk]
  rw [e1, e2] <;> grind

theorem H2' (H : Hyp M s xi) (j : Nat) (hj : j < s) (hd : dF M j ≠ 0) :
    (matVec M.A (nodes M.A)).getD j 0 = ((nodes M.A).getD j 0) ^ 2 / 2 ∧
    (matVec M.A ((nodes M.A).map (· ^ 2))).getD j 0 = ((nodes M.A).getD j 0) ^ 3 / 3 ∧
    (matVec M.A (matVec M.A (nodes M.A))).getD j 0 = ((nodes M.A).getD j 0) ^ 3 / 6 := by
  refine H.h2 j (by have := H.hw.1; omega) (fun h0 => hd ?_)
  rw [dF_eq, h0]
  exact zdiv _

theorem L1 (H : Hyp M s xi) (u : BTree) (hu : u.order ≤ 3) :
    ∃ κ : Rat, ∀ j, j < s → dF M j ≠ 0 → aF M u j = κ * pw (cF M j) u.order := by
  rcases small_trees u hu with e | e | e | e
  · subst e
    refine ⟨1, fun j _ _ => ?_⟩
    rw [aF_leaf H]
    show cF M j = 1 * pw (cF M j) 1
    simp only [pw] <;> grind
  · subst e
    refine ⟨1/2, fun j hj hd => ?_⟩
    have h := (H2' H j hj hd).1
    show (matVec M.A (Phi M.A (.graft .leaf .leaf))).getD j 0 =
      1/2 * pw ((nodes M.A).getD j 0) 2
    rw [phi_ll H, h]
    simp only [pw] <;> grind
  · subst e
    refine ⟨1/3, fun j hj hd => ?_⟩
    have h := (H2' H j hj hd).2.1
    show (matVec M.A (had (Phi M.A (.graft .leaf .leaf)) (matVec M.A (Phi M.A .leaf)))).getD j 0 =
      1/3 * pw ((nodes M.A).getD j 0) 3
    rw [phi_ll H, matVec_ones H, had_self, h]
    simp only [pw] <;> grind
  · subst e
    refine ⟨1/6, fun j hj hd => ?_⟩
    have h := (H2' H j hj hd).2.2
    show (matVec M.A (had (Phi M.A .leaf) (matVec M.A (Phi M.A (.graft .leaf .leaf))))).getD j 0 =
      1/6 * pw ((nodes M.A).getD j 0) 3
    rw [phi_ll H, had_phi_leaf M.A (matVec M.A (nodes M.A))
      (by have := matVec_length M.A (nodes M.A); omega), h]
    simp only [pw] <;> grind

theorem L2 (H : Hyp M s xi) : ∀ t : BTree, t.order ≤ 4 →
    ∃ κ : Rat, ∀ j, j < s → dF M j ≠ 0 → pF M t j = κ * pw (cF M j) (t.order - 1)
  | .leaf, _ => ⟨1, fun j hj _ => by
      rw [pF_leaf H j hj]
      show (1:Rat) = 1 * 1
      grind⟩
  | .graft t u, h => by
    have ht := order_pos t
    have hu := order_pos u
    have h' : t.order + u.order ≤ 4 := h
    obtain ⟨κ1, h1⟩ := L2 H t (by omega)
    obtain ⟨κ2, h2⟩ := L1 H u (by omega)
    refine ⟨κ1 * κ2, fun j hj hd => ?_⟩
    have e : (BTree.graft t u).order - 1 = (t.order - 1) + u.order := by
      show t.order + u.order - 1 = _
      omega
    rw [e, pw_add, pF_graft, h1 j hj hd, h2 j hj hd] <;> grind

theorem claimF (H : Hyp M s xi) (alpha : Rat) : ∀ t : BTree, t.order ≤ 8 →
    sumN s (fun j => vF M xi j * pF M t j) = eL M xi alpha t
  | .leaf, _ => by
    show _ = (1 : Rat)
    exact (sumN_congr _ _ _ (fun j hj => by rw [pF_leaf H j hj] <;> grind)).trans (K4 H)
  | .graft t u, h => by
    have ht := order_pos t
    have hu := order_pos u
    have h' : t.order + u.order ≤ 8 := h
    have ih := claimF H alpha t (by omega)
    have er := row14_dot H alpha u (by omega)
    show _ = eL M xi alpha t * dot (row14 M xi alpha) (Phi M.A u)
    rw [er, ← ih]
    have e0 : sumN s (fun j => vF M xi j * pF M (.graft t u) j) =
        sumN s (fun j => vF M xi j * (pF M t j * aF M u j)) :=
      sumN_congr _ _ _ (fun j _ => by rw [pF_graft])
    rw [e0]
    by_cases hc : u.order ≤ 3
    · obtain ⟨κ, hκ⟩ := L1 H u hc
      have e1 := v_mono H (aF M u) (pF M t) κ u.order (by omega) hκ
        (fun i hi => d_leaves H t i (by omega))
      have e2 : sumN s (fun j => vF M xi j * (pF M t j * aF M u j)) =
          sumN s (fun j => vF M xi j * (aF M u j * pF M t j)) :=
        sumN_congr _ _ _ (fun j _ => by grind)
      rw [e2, e1] <;> grind
    · obtain ⟨κ, hκ⟩ := L2 H t (by omega)
      exact v_mono H (pF M t) (aF M u) κ (t.order - 1) (by omega) hκ
        (fun i hi => d_leaves_a H u i (by omega))

theorem claimL (H : Hyp M s xi) (alpha : Rat) (t : BTree) (ht : t.order ≤ 8) :
    dot (vRow M xi) (Phi M.A t) = eL M xi alpha t := by
  rw [← claimF H alpha t ht]
  exact dot_eq_sumN _ _ s (by have := phi_length M.A t; have := H.hw.1; omega)

theorem eL_bushy (H : Hyp M s xi) (alpha : Rat) :
    ∀ i : Nat, eL M xi alpha (addL .leaf i) = pw xi i
  | 0 => rfl
  | i+1 => by
    have ih := eL_bushy H alpha i
    have e : sumN s (fun j => vF M xi j * aF M .leaf j) = pw xi 1 :=
      (sumN_congr _ _ _ (fun j _ => by
        rw [aF_leaf H]
        simp only [pw] <;> grind)).trans (v_powc H 1 (by omega))
    show eL M xi alpha (addL .leaf i) * dot (row14 M xi alpha) (Phi M.A .leaf) = xi * pw xi i
    rw [ih, row14_dot H alpha .leaf (by show 1 ≤ 7; omega), e]
    simp only [pw] <;> grind

theorem fail9 (H : Hyp M s xi) (alpha : Rat) :
    dot (vRow M xi) (Phi M.A (addL .leaf 8)) - eL M xi alpha (addL .leaf 8) = - PiX M xi := by
  have e0 : dot (vRow M xi) (Phi M.A (addL .leaf 8)) =
      sumN s (fun j => vF M xi j * pF M (addL .leaf 8) j) :=
    dot_eq_sumN _ _ s (by have := phi_length M.A (addL .leaf 8); have := H.hw.1; omega)
  have e1 : sumN s (fun j => vF M xi j * pF M (addL .leaf 8) j) =
      sumN s (fun j => xi * (vF M xi j * (pw (cF M j) 7 * 1)) +
        (- PiX M xi) * (dF M j * pw (cF M j) 7)) :=
    sumN_congr _ _ _ (fun j hj => by
      have h3 := K3 H j hj
      rw [pF_addL H, pF_leaf H j hj]
      simp only [pw] <;> grind)
  rw [e0, e1, sumN_lin2, v_powc H 7 (by omega), K2 H, eL_bushy H alpha 8]
  simp only [pw] <;> grind

theorem matVec_ext (A : List (List Rat)) (r y : List Rat) (e : Rat)
    (hA : ∀ row, row ∈ A → row.length = y.length) (hr : r.length = y.length) :
    matVec (A.map (· ++ [0]) ++ [r ++ [0]]) (y ++ [e]) = matVec A y ++ [dot r y] := by
  have key : ∀ row : List Rat, row.length = y.length →
      dot (row ++ [0]) (y ++ [e]) = dot row y := by
    intro row h
    rw [dot_snoc _ _ _ _ h] <;> grind
  unfold matVec
  rw [List.map_append, List.map_map]
  simp only [List.map_cons, List.map_nil, key r hr]
  congr 1
  exact map_congr' _ _ _ (fun row hrow => key row (hA row hrow))

theorem phi_ext (H : Hyp M s xi) (alpha : Rat) : ∀ t : BTree,
    Phi (extend14 M xi alpha).A t = Phi M.A t ++ [eL M xi alpha t]
  | .leaf => by
    show ((M.A.map (· ++ [0]) ++ [row14 M xi alpha ++ [0]]).map fun _ => (1:Rat)) =
      (M.A.map fun _ => (1:Rat)) ++ [1]
    simp
  | .graft t u => by
    have iht := phi_ext H alpha t
    have ihu := phi_ext H alpha u
    have lt := phi_length M.A t
    have lu := phi_length M.A u
    have hA : ∀ row, row ∈ M.A → row.length = (Phi M.A u).length := by
      intro row hr
      have := H.hw.2.1 row hr
      have := H.hw.1
      omega
    have hr : (row14 M xi alpha).length = (Phi M.A u).length := by
      have := row14_len H alpha
      have := H.hw.1
      omega
    show had (Phi (extend14 M xi alpha).A t)
        (matVec (extend14 M xi alpha).A (Phi (extend14 M xi alpha).A u)) =
      had (Phi M.A t) (matVec M.A (Phi M.A u)) ++
        [eL M xi alpha t * dot (row14 M xi alpha) (Phi M.A u)]
    rw [iht, ihu]
    show had _ (matVec (M.A.map (· ++ [0]) ++ [row14 M xi alpha ++ [0]]) _) = _
    rw [matVec_ext M.A _ _ _ hA hr]
    exact had_snoc _ _ _ _ (by have := matVec_length M.A (Phi M.A u); omega)

theorem dot_b0 (H : Hyp M s xi) (alpha : Rat) (t : BTree) :
    dot (M.b ++ [0]) (Phi (extend14 M xi alpha).A t) = dot M.b (Phi M.A t) := by
  have hl : M.b.length = (Phi M.A t).length := by
    have := phi_length M.A t
    have := H.hw.1
    have := H.hw.2.2
    omega
  rw [phi_ext H alpha t, dot_snoc _ _ _ _ hl] <;> grind

theorem dot_hat (H : Hyp M s xi) (alpha lam : Rat) (t : BTree) :
    dot (pair98Weights M xi lam) (Phi (extend14 M xi alpha).A t) =
      dot M.b (Phi M.A t) - lam * (dot (vRow M xi) (Phi M.A t) - eL M xi alpha t) := by
  have hv : M.b.length = (vRow M xi).length := by
    have := vRow_len H
    have := H.hw.2.2
    omega
  have hl : (List.zipWith (fun bj vj => bj - lam * vj) M.b (vRow M xi)).length =
      (Phi M.A t).length := by
    have h1 := phi_length M.A t
    have h2 := H.hw.1
    have h3 := H.hw.2.2
    have h4 := vRow_len H
    simp only [List.length_zipWith]
    omega
  unfold pair98Weights
  rw [phi_ext H alpha t, dot_snoc _ _ _ _ hl, dot_zipsub _ _ _ _ hv] <;> grind

theorem main : RK.Pair98Statement := by
  intro M s xi alpha lam hw he ho h1 h2 hxi
  have H : Hyp M s xi := ⟨hw, ho, h1, h2, hxi⟩
  refine ⟨?_, ?_, ?_⟩
  · intro t ht
    show dot (M.b ++ [0]) (Phi (extend14 M xi alpha).A t) = 1 / (t.gamma : Rat)
    rw [dot_b0 H]
    exact ho t ht
  · intro t ht
    have e : dot M.b (Phi M.A t) = 1 / (t.gamma : Rat) := ho t (by omega)
    show dot (pair98Weights M xi lam) (Phi (extend14 M xi alpha).A t) = 1 / (t.gamma : Rat)
    rw [dot_hat H, claimL H alpha t ht, e] <;> grind
  · intro hl hord
    have ho9 : (addL BTree.leaf 8).order ≤ 9 := by
      have h := order_addL BTree.leaf 8
      have h' : BTree.leaf.order = 1 := rfl
      omega
    have e9 : dot (pair98Weights M xi lam) (Phi (extend14 M xi alpha).A (addL .leaf 8)) =
        1 / ((addL BTree.leaf 8).gamma : Rat) := hord _ ho9
    have eb : dot M.b (Phi M.A (addL .leaf 8)) = 1 / ((addL BTree.leaf 8).gamma : Rat) :=
      ho _ ho9
    have hx := fail9 H alpha
    rw [dot_hat H, eb, hx] at e9
    have hz : lam * PiX M xi = 0 := by grind
    exact mul_ne0 _ _ hl (K5 H) hz
-- END of the proposed text

end T13_002
