/-
Task T13-001 (track 13): every method of order p + 2 carries a second formula of order p on its own stages
Claim: RK.FreePairStatement
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import RK.Targets
import RK.Shape
import RK.Trees

set_option autoImplicit false

namespace T13_001
open RK

-- BEGIN of the proposed text
theorem ar_mul_one (a : Rat) : a * 1 = a := by
  first
    | grind
    | exact Rat.mul_one a
    | simp

theorem ar_one_mul (a : Rat) : 1 * a = a := by
  first
    | grind
    | exact Rat.one_mul a
    | simp

theorem ar_comm (a b : Rat) : a * b = b * a := by
  first
    | grind
    | exact Rat.mul_comm a b

theorem ar_assoc (a b c T : Rat) : a * b * c + T = a * (b * c) + T := by
  first
    | grind
    | rw [Rat.mul_assoc]

theorem ar_zero_lin (al be : Rat) : (0 : Rat) = al * 0 + be * 0 := by
  first
    | grind
    | simp

theorem ar_lin (al be b0 d0 w0 B D : Rat) :
    (al * b0 + be * d0) * w0 + (al * B + be * D)
      = al * (b0 * w0 + B) + be * (d0 * w0 + D) := by
  grind

theorem ar_zero_map (w0 : Rat) : (0 : Rat) * w0 + 0 = 0 := by
  first
    | grind
    | simp

theorem ar_zero_map2 (a : Rat) : (0 : Rat) = a * 0 + 0 := by
  first
    | grind
    | simp

theorem ar_map (a x y w B C : Rat) :
    (a * x + y) * w + (a * B + C) = a * (x * w + B) + (y * w + C) := by
  grind

theorem ar_sub_fn (a b : Rat) : a - b = 1 * a + (-1) * b := by
  grind

theorem ar_sub (P Q : Rat) : 1 * P + (-1) * Q = P - Q := by
  grind

theorem ar_add_fn (theta a b : Rat) : a + theta * b = 1 * a + theta * b := by
  grind

theorem ar_main (Y theta : Rat) : 1 * Y + theta * 0 = Y := by
  grind

theorem ar_defect_nil : (0 : Rat) = (0 - 0) / 2 := by
  first
    | grind
    | simp
    | decide
    | rfl

theorem two_inv_mul : (2 : Rat)⁻¹ * 2 = 1 := by
  first
    | grind
    | decide
    | rfl
    | exact Rat.inv_mul_cancel 2 (by decide)
    | simp

theorem div_two_eq (x : Rat) : x / 2 = x * (2 : Rat)⁻¹ := by
  first
    | exact Rat.div_def x 2
    | grind
    | rfl
    | simp [Rat.div_def]

theorem defect_arith (b0 c0 w0 B D : Rat) :
    b0 * (1 - c0 ^ 2) / 2 * w0 + (B - D) / 2
      = (b0 * w0 + B - (b0 * (w0 * c0 * c0) + D)) / 2 := by
  first
    | grind
    | (simp only [div_two_eq]; generalize (2 : Rat)⁻¹ = k; grind)

theorem half_two (W : Rat) : W - 2 * W / 2 = 0 := by
  first
    | grind
    | (simp only [div_two_eq]; have h := two_inv_mul; generalize (2 : Rat)⁻¹ = k at h ⊢; grind)

theorem mul_eq_one_of_eq_div (x d : Rat) (hd : d ≠ 0) (h : x = 1 / d) : x * d = 1 := by
  subst h
  first
    | grind
    | (rw [Rat.div_def, Rat.one_mul]; exact Rat.inv_mul_cancel d hd)
    | (rw [Rat.div_def, Rat.one_mul]; exact Rat.inv_mul_cancel hd)
    | (simp [Rat.div_def, Rat.inv_mul_cancel, hd]; done)
    | (simp [hd]; done)

theorem final_rat (X Y Z N G : Rat)
    (h0 : Y * (N * G) = 1) (h1 : X * ((N + 2) * (N * G)) = 1)
    (h2 : Z * ((N + 2) * G) = 1) :
    X - (Y - Z) / 2 = 0 := by
  have e1 : X = Y * Z * G := by
    calc X = X * (1 * 1) := by grind
      _ = X * (Y * (N * G) * (Z * ((N + 2) * G))) := by rw [h0, h2]
      _ = X * ((N + 2) * (N * G)) * (Y * Z * G) := by grind
      _ = 1 * (Y * Z * G) := by rw [h1]
      _ = Y * Z * G := by grind
  have e2 : Y - Z = 2 * (Y * Z * G) := by
    calc Y - Z = Y * 1 - Z * 1 := by grind
      _ = Y * (Z * ((N + 2) * G)) - Z * (Y * (N * G)) := by rw [h0, h2]
      _ = 2 * (Y * Z * G) := by grind
  rw [e1, e2]
  exact half_two (Y * Z * G)

theorem cast_ne_zero (n : Nat) (h : 0 < n) : (n : Rat) ≠ 0 := by
  intro h0
  first
    | (have h1 : (n : Int) = 0 := congrArg Rat.num h0; omega)
    | (simp at h0 <;> omega)
    | (have h2 : n = 0 := Rat.natCast_inj.mp h0; omega)
    | (have h2 : n = 0 := (by exact_mod_cast h0); omega)
    | grind

theorem cast_mul' (a b : Nat) : ((a * b : Nat) : Rat) = (a : Rat) * (b : Rat) := by
  first
    | exact Rat.natCast_mul a b
    | exact Rat.natCast_mul _ _
    | (push_cast; done)
    | (simp; done)
    | exact (congrArg (fun z : Int => (z : Rat)) (Int.natCast_mul a b)).trans (Rat.intCast_mul (a : Int) (b : Int))
    | grind

theorem cast_add_two (n : Nat) : ((n + 2 : Nat) : Rat) = (n : Rat) + 2 := by
  first
    | exact Rat.natCast_add n 2
    | exact Rat.natCast_add _ _
    | (push_cast; done)
    | (simp; done)
    | exact (congrArg (fun z : Int => (z : Rat)) (Int.natCast_add n 2)).trans (Rat.intCast_add (n : Int) ((2 : Nat) : Int))
    | grind

theorem nil_len_ne {α β : Type} {b : β} {m : List β} {P : Prop}
    (h : ([] : List α).length = (b :: m).length) : P := by
  exfalso
  simp only [List.length_cons, List.length_nil] at h <;> omega

theorem cons_len_ne {α β : Type} {a : α} {l : List α} {P : Prop}
    (h : (a :: l).length = ([] : List β).length) : P := by
  exfalso
  simp only [List.length_cons, List.length_nil] at h <;> omega

theorem cons_len_inj {α β : Type} {a : α} {l : List α} {b : β} {m : List β}
    (h : (a :: l).length = (b :: m).length) : l.length = m.length := by
  simp only [List.length_cons] at h <;> omega

theorem zipWith_length_eq (f : Rat → Rat → Rat) : ∀ (x y : List Rat), x.length = y.length →
    (List.zipWith f x y).length = x.length := by
  intro x
  induction x with
  | nil => intro y _; rfl
  | cons a x ih =>
    intro y h
    cases y with
    | nil => exact cons_len_ne h
    | cons b y =>
      show (List.zipWith f x y).length + 1 = x.length + 1
      rw [ih y (cons_len_inj h)]

theorem dot_zipWith_lin (f : Rat → Rat → Rat) (al be : Rat)
    (hf : ∀ a b, f a b = al * a + be * b) :
    ∀ (x y w : List Rat), x.length = y.length →
      dot (List.zipWith f x y) w = al * dot x w + be * dot y w := by
  intro x
  induction x with
  | nil =>
    intro y w h
    cases y with
    | nil => exact ar_zero_lin al be
    | cons y0 y => exact nil_len_ne h
  | cons x0 x ih =>
    intro y w h
    cases y with
    | nil => exact cons_len_ne h
    | cons y0 y =>
      cases w with
      | nil => exact ar_zero_lin al be
      | cons w0 w =>
        show f x0 y0 * w0 + dot (List.zipWith f x y) w
          = al * (x0 * w0 + dot x w) + be * (y0 * w0 + dot y w)
        rw [hf x0 y0, ih y w (cons_len_inj h)]
        exact ar_lin al be x0 y0 w0 _ _

theorem dot_sub_zip (x y w : List Rat) (h : x.length = y.length) :
    dot (List.zipWith (fun a b : Rat => a - b) x y) w = dot x w - dot y w :=
  (dot_zipWith_lin (fun a b : Rat => a - b) 1 (-1) (fun a b => ar_sub_fn a b) x y w h).trans
    (ar_sub (dot x w) (dot y w))

theorem dot_had_assoc : ∀ (x y z : List Rat), dot (had x y) z = dot x (had y z) := by
  intro x
  induction x with
  | nil => intro y z; rfl
  | cons a x ih =>
    intro y z
    cases y with
    | nil => rfl
    | cons b y =>
      cases z with
      | nil => rfl
      | cons c z =>
        show a * b * c + dot (had x y) z = a * (b * c) + dot x (had y z)
        rw [ih y z]
        exact ar_assoc a b c _

theorem had_comm : ∀ (x y : List Rat), had x y = had y x := by
  intro x
  induction x with
  | nil => intro y; cases y <;> rfl
  | cons a x ih =>
    intro y
    cases y with
    | nil => rfl
    | cons b y =>
      show a * b :: had x y = b * a :: had y x
      rw [ih y, ar_comm a b]

theorem had_ones (l : List (List Rat)) : ∀ (v : List Rat), v.length = l.length →
    had (l.map fun _ => (1 : Rat)) v = v := by
  induction l with
  | nil =>
    intro v h
    cases v with
    | nil => rfl
    | cons a v => exact cons_len_ne h
  | cons r l ih =>
    intro v h
    cases v with
    | nil => exact nil_len_ne h
    | cons a v =>
      show (1 : Rat) * a :: had (l.map fun _ => (1 : Rat)) v = a :: v
      rw [ih v (cons_len_inj h), ar_one_mul a]

theorem dot_ones : ∀ (row : List Rat) (l : List (List Rat)), row.length = l.length →
    dot row (l.map fun _ => (1 : Rat)) = total row := by
  intro row
  induction row with
  | nil => intro l _; rfl
  | cons a row ih =>
    intro l h
    cases l with
    | nil => exact cons_len_ne h
    | cons r l =>
      show a * (1 : Rat) + dot row (l.map fun _ => (1 : Rat)) = a + total row
      rw [ih l (cons_len_inj h), ar_mul_one a]

theorem matVec_ones (l : List (List Rat)) : ∀ (A : List (List Rat)),
    (∀ row ∈ A, row.length = l.length) →
    matVec A (l.map fun _ => (1 : Rat)) = nodes A := by
  intro A
  induction A with
  | nil => intro _; rfl
  | cons r A ih =>
    intro h
    have hr : r.length = l.length := h r (by simp)
    have hA : ∀ row ∈ A, row.length = l.length := fun row hrow => h row (by simp [hrow])
    show dot r (l.map fun _ => (1 : Rat)) :: matVec A (l.map fun _ => (1 : Rat))
      = total r :: nodes A
    rw [dot_ones r l hr, ih hA]

theorem vecMat_length (u : List Rat) (A : List (List Rat)) :
    (vecMat u A).length = A.length := by
  simp [vecMat]

theorem nodes_length (A : List (List Rat)) : (nodes A).length = A.length := by
  simp [nodes]

theorem dot_map_zero {β : Type} (l : List β) : ∀ (w : List Rat),
    dot (l.map fun _ => (0 : Rat)) w = 0 := by
  induction l with
  | nil => intro w; rfl
  | cons j l ih =>
    intro w
    cases w with
    | nil => rfl
    | cons w0 w =>
      show (0 : Rat) * w0 + dot (l.map fun _ => (0 : Rat)) w = 0
      rw [ih w]
      exact ar_zero_map w0

theorem dot_map_lin {β : Type} (a : Rat) (p q : β → Rat) : ∀ (l : List β) (w : List Rat),
    dot (l.map fun j => a * p j + q j) w = a * dot (l.map p) w + dot (l.map q) w := by
  intro l
  induction l with
  | nil =>
    intro w
    exact ar_zero_map2 a
  | cons j l ih =>
    intro w
    cases w with
    | nil => exact ar_zero_map2 a
    | cons w0 w =>
      show (a * p j + q j) * w0 + dot (l.map fun j => a * p j + q j) w
        = a * (p j * w0 + dot (l.map p) w) + (q j * w0 + dot (l.map q) w)
      rw [ih w]
      exact ar_map a (p j) (q j) w0 _ _

theorem range_map_getD (r : List Rat) :
    (List.range r.length).map (fun j => r.getD j 0) = r := by
  first
    | (apply List.ext_getElem
       · simp
       · intro i h1 h2
         first
           | (simp [h2]; done)
           | (simp [List.getD_eq_getElem?_getD, List.getElem?_eq_getElem h2]; done)
           | grind)
    | (induction r with
       | nil => rfl
       | cons a r ih =>
         rw [List.length_cons, List.range_succ_eq_map, List.map_cons, List.map_map]
         exact congrArg (List.cons a) ih)
    | grind

theorem range_map_getD' (r : List Rat) (n : Nat) (h : r.length = n) :
    (List.range n).map (fun j => r.getD j 0) = r := by
  subst h
  exact range_map_getD r

theorem dot_vecMat_gen (n : Nat) (w : List Rat) : ∀ (u : List Rat) (A : List (List Rat)),
    (∀ row ∈ A, row.length = n) →
    dot ((List.range n).map fun j => dot u (A.map fun row => row.getD j 0)) w
      = dot u (matVec A w) := by
  intro u
  induction u with
  | nil =>
    intro A _
    exact dot_map_zero (List.range n) w
  | cons a u ih =>
    intro A h
    cases A with
    | nil => exact dot_map_zero (List.range n) w
    | cons r A =>
      have hr : r.length = n := h r (by simp)
      have hA : ∀ row ∈ A, row.length = n := fun row hrow => h row (by simp [hrow])
      have e := ih A hA
      have step1 := dot_map_lin a (fun j => r.getD j 0)
        (fun j => dot u (A.map fun row => row.getD j 0)) (List.range n) w
      have step2 : (List.range n).map (fun j => r.getD j 0) = r := range_map_getD' r n hr
      have step3 : a * dot ((List.range n).map (fun j => r.getD j 0)) w
            + dot ((List.range n).map (fun j => dot u (A.map fun row => row.getD j 0))) w
          = a * dot r w + dot u (matVec A w) := by
        rw [step2, e]
      exact step1.trans step3

theorem dot_vecMat (A : List (List Rat)) (u w : List Rat)
    (h : ∀ row ∈ A, row.length = A.length) :
    dot (vecMat u A) w = dot u (matVec A w) :=
  dot_vecMat_gen A.length w u A h

def defectFn (bj cj : Rat) : Rat := bj * (1 - cj ^ 2) / 2

theorem dot_defect : ∀ (b c w : List Rat), b.length = c.length → c.length = w.length →
    dot (List.zipWith defectFn b c) w = (dot b w - dot b (had (had w c) c)) / 2 := by
  intro b
  induction b with
  | nil =>
    intro c w _ _
    exact ar_defect_nil
  | cons b0 b ih =>
    intro c w h1 h2
    cases c with
    | nil => exact cons_len_ne h1
    | cons c0 c =>
      cases w with
      | nil => exact cons_len_ne h2
      | cons w0 w =>
        have e := ih c w (cons_len_inj h1) (cons_len_inj h2)
        show b0 * (1 - c0 ^ 2) / 2 * w0 + dot (List.zipWith defectFn b c) w
          = (b0 * w0 + dot b w - (b0 * (w0 * c0 * c0) + dot b (had (had w c) c))) / 2
        rw [e]
        exact defect_arith b0 c0 w0 _ _

theorem delta1_length (M : Tableau) (s : Nat) (hw : WellFormed M s) :
    (delta1 M).length = s := by
  have hA : M.A.length = s := hw.1
  have hb : M.b.length = s := hw.2.2
  have hc : (nodes M.A).length = M.A.length := nodes_length M.A
  have hX : (vecMat (had M.b (nodes M.A)) M.A).length = M.A.length := vecMat_length _ _
  have hY : (List.zipWith defectFn M.b (nodes M.A)).length = M.b.length :=
    zipWith_length_eq defectFn M.b (nodes M.A) (by omega)
  have hZ : (delta1 M).length = (vecMat (had M.b (nodes M.A)) M.A).length :=
    zipWith_length_eq (fun x y : Rat => x - y) (vecMat (had M.b (nodes M.A)) M.A)
      (List.zipWith defectFn M.b (nodes M.A)) (by omega)
  omega

theorem delta1_dot (M : Tableau) (s : Nat) (hw : WellFormed M s) (w : List Rat)
    (hwl : w.length = s) :
    dot (delta1 M) w = dot (vecMat (had M.b (nodes M.A)) M.A) w
      - (dot M.b w - dot M.b (had (had w (nodes M.A)) (nodes M.A))) / 2 := by
  have hA : M.A.length = s := hw.1
  have hb : M.b.length = s := hw.2.2
  have hc : (nodes M.A).length = M.A.length := nodes_length M.A
  have hX : (vecMat (had M.b (nodes M.A)) M.A).length = M.A.length := vecMat_length _ _
  have hY : (List.zipWith defectFn M.b (nodes M.A)).length = M.b.length :=
    zipWith_length_eq defectFn M.b (nodes M.A) (by omega)
  have h1 : dot (delta1 M) w = dot (vecMat (had M.b (nodes M.A)) M.A) w
      - dot (List.zipWith defectFn M.b (nodes M.A)) w :=
    dot_sub_zip (vecMat (had M.b (nodes M.A)) M.A) (List.zipWith defectFn M.b (nodes M.A)) w
      (by omega)
  have h2 := dot_defect M.b (nodes M.A) w (by omega) (by omega)
  rw [h2] at h1
  exact h1

theorem phi_t1 (A : List (List Rat)) (h : ∀ row ∈ A, row.length = A.length) (t : BTree) :
    Phi A (BTree.graft (BTree.graft BTree.leaf t) BTree.leaf)
      = had (nodes A) (matVec A (Phi A t)) := by
  show had (had (A.map fun _ => (1 : Rat)) (matVec A (Phi A t)))
      (matVec A (A.map fun _ => (1 : Rat)))
    = had (nodes A) (matVec A (Phi A t))
  rw [had_ones A (matVec A (Phi A t)) (matVec_length A (Phi A t)), matVec_ones A A h]
  exact had_comm _ _

theorem phi_t2 (A : List (List Rat)) (h : ∀ row ∈ A, row.length = A.length) (t : BTree) :
    Phi A (BTree.graft (BTree.graft t BTree.leaf) BTree.leaf)
      = had (had (Phi A t) (nodes A)) (nodes A) := by
  show had (had (Phi A t) (matVec A (A.map fun _ => (1 : Rat))))
      (matVec A (A.map fun _ => (1 : Rat)))
    = had (had (Phi A t) (nodes A)) (nodes A)
  rw [matVec_ones A A h]

theorem order_pos (t : BTree) : 0 < t.order := by
  induction t with
  | leaf =>
    show 0 < 1
    omega
  | graft t u iht ihu =>
    show 0 < t.order + u.order
    omega

theorem gammaKids_pos (t : BTree) : 0 < t.gammaKids := by
  induction t with
  | leaf =>
    show 0 < 1
    omega
  | graft t u iht ihu =>
    show 0 < t.gammaKids * (u.order * u.gammaKids)
    exact Nat.mul_pos iht (Nat.mul_pos (order_pos u) ihu)

theorem nat_g1 (n g : Nat) :
    (1 + n + 1) * (1 * (n * g) * (1 * 1)) = (n + 2) * (n * g) := by
  have a : 1 + n + 1 = n + 2 := by omega
  have b : 1 * (n * g) * (1 * 1) = n * g := by omega
  rw [a, b]

theorem nat_g2 (n g : Nat) :
    (n + 1 + 1) * (g * (1 * 1) * (1 * 1)) = (n + 2) * g := by
  have a : n + 1 + 1 = n + 2 := by omega
  have b : g * (1 * 1) * (1 * 1) = g := by omega
  rw [a, b]

theorem gamma_t1 (t : BTree) :
    (BTree.graft (BTree.graft BTree.leaf t) BTree.leaf).gamma
      = (t.order + 2) * (t.order * t.gammaKids) :=
  nat_g1 t.order t.gammaKids

theorem gamma_t2 (t : BTree) :
    (BTree.graft (BTree.graft t BTree.leaf) BTree.leaf).gamma
      = (t.order + 2) * t.gammaKids :=
  nat_g2 t.order t.gammaKids

theorem delta1_orth (M : Tableau) (s p : Nat) (hw : WellFormed M s)
    (ho : HasOrder M (p + 2)) (t : BTree) (ht : t.order ≤ p) :
    dot (delta1 M) (Phi M.A t) = 0 := by
  have hrows : ∀ row ∈ M.A, row.length = M.A.length :=
    fun row hr => (hw.2.1 row hr).trans hw.1.symm
  have hPhi : (Phi M.A t).length = s := by
    rw [phi_length]
    exact hw.1
  have hn : 0 < t.order := order_pos t
  have hg : 0 < t.gammaKids := gammaKids_pos t
  have hn2 : 0 < t.order + 2 := by omega
  have h0 : dot M.b (Phi M.A t) = 1 / ((t.order * t.gammaKids : Nat) : Rat) :=
    ho t (by omega)
  have h1 : dot M.b (had (nodes M.A) (matVec M.A (Phi M.A t)))
      = 1 / (((t.order + 2) * (t.order * t.gammaKids) : Nat) : Rat) := by
    have h : dot M.b (Phi M.A (BTree.graft (BTree.graft BTree.leaf t) BTree.leaf))
        = 1 / (((BTree.graft (BTree.graft BTree.leaf t) BTree.leaf).gamma : Nat) : Rat) :=
      ho (BTree.graft (BTree.graft BTree.leaf t) BTree.leaf)
        (by show 1 + t.order + 1 ≤ p + 2; omega)
    rw [phi_t1 M.A hrows t, gamma_t1 t] at h
    exact h
  have h2 : dot M.b (had (had (Phi M.A t) (nodes M.A)) (nodes M.A))
      = 1 / (((t.order + 2) * t.gammaKids : Nat) : Rat) := by
    have h : dot M.b (Phi M.A (BTree.graft (BTree.graft t BTree.leaf) BTree.leaf))
        = 1 / (((BTree.graft (BTree.graft t BTree.leaf) BTree.leaf).gamma : Nat) : Rat) :=
      ho (BTree.graft (BTree.graft t BTree.leaf) BTree.leaf)
        (by show t.order + 1 + 1 ≤ p + 2; omega)
    rw [phi_t2 M.A hrows t, gamma_t2 t] at h
    exact h
  have m0 : dot M.b (Phi M.A t) * ((t.order : Rat) * (t.gammaKids : Rat)) = 1 := by
    have m := mul_eq_one_of_eq_div _ _ (cast_ne_zero _ (Nat.mul_pos hn hg)) h0
    rw [cast_mul' t.order t.gammaKids] at m
    exact m
  have m1 : dot M.b (had (nodes M.A) (matVec M.A (Phi M.A t)))
      * (((t.order : Rat) + 2) * ((t.order : Rat) * (t.gammaKids : Rat))) = 1 := by
    have m := mul_eq_one_of_eq_div _ _
      (cast_ne_zero _ (Nat.mul_pos hn2 (Nat.mul_pos hn hg))) h1
    rw [cast_mul' (t.order + 2) (t.order * t.gammaKids), cast_mul' t.order t.gammaKids,
      cast_add_two t.order] at m
    exact m
  have m2 : dot M.b (had (had (Phi M.A t) (nodes M.A)) (nodes M.A))
      * (((t.order : Rat) + 2) * (t.gammaKids : Rat)) = 1 := by
    have m := mul_eq_one_of_eq_div _ _ (cast_ne_zero _ (Nat.mul_pos hn2 hg)) h2
    rw [cast_mul' (t.order + 2) t.gammaKids, cast_add_two t.order] at m
    exact m
  have e := delta1_dot M s hw (Phi M.A t) hPhi
  rw [dot_vecMat M.A (had M.b (nodes M.A)) (Phi M.A t) hrows,
    dot_had_assoc M.b (nodes M.A) (matVec M.A (Phi M.A t))] at e
  rw [e]
  exact final_rat _ _ _ _ _ m0 m1 m2

theorem main : RK.FreePairStatement := by
  intro M s p theta hw ho t ht
  have hlen : M.b.length = (delta1 M).length := by
    rw [delta1_length M s hw]
    exact hw.2.2
  have h := dot_zipWith_lin (fun bj dj : Rat => bj + theta * dj) 1 theta
    (fun a b => ar_add_fn theta a b) M.b (delta1 M) (Phi M.A t) hlen
  have h0 : dot M.b (Phi M.A t) = 1 / ((t.gamma : Nat) : Rat) := ho t (by omega)
  have hz : dot (delta1 M) (Phi M.A t) = 0 := delta1_orth M s p hw ho t ht
  have e : (1 : Rat) * dot M.b (Phi M.A t) + theta * dot (delta1 M) (Phi M.A t)
      = dot M.b (Phi M.A t) := by
    rw [hz]
    exact ar_main _ _
  exact h.trans (e.trans h0)
-- END of the proposed text

end T13_001
