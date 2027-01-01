/-
RK/Check.lean
=============
A faster way to check order conditions, and the proof that it is sound.

Lean's kernel evaluates arithmetic on natural numbers quickly and arithmetic on rationals slowly.
So the certificates do not evaluate `OrderCond` directly. They use a copy of the tableau with the
denominators cleared, in which an integer is a sign and a natural number, and they check an equation
between natural numbers (`NatCond`). The theorem `orderCond_iff_natCond` says that this equation
holds exactly when the order condition holds.

Nothing in this file has to be trusted: the integer copy is checked against the tableau by the kernel
(`ScaledMatrix`, `ScaledVec`), and the equivalence is proved.
-/
import RK.Canon

namespace RK
open BTree

/-! ## Signed integers as a sign and a magnitude -/

/-- The sign of an integer: zero, positive, negative. -/
inductive Sg where
  | z : Sg
  | p : Sg
  | n : Sg
  deriving DecidableEq, Repr

/-- `(s, m)` stands for the integer `0`, `m` or `-m`, according to the sign `s`. -/
abbrev SN := Sg × Nat

/-- The rational number that `(s, m)` stands for. -/
def SN.val (a : SN) : Rat :=
  match a.1 with
  | .z => 0
  | .p => (a.2 : Rat)
  | .n => -(a.2 : Rat)

theorem SN.val_z (m : Nat) : SN.val (Sg.z, m) = 0 := rfl
theorem SN.val_p (m : Nat) : SN.val (Sg.p, m) = (m : Rat) := rfl
theorem SN.val_n (m : Nat) : SN.val (Sg.n, m) = -(m : Rat) := rfl

/-- The rational vector that a list of signed integers stands for. -/
def vals (v : List SN) : List Rat := v.map SN.val

/-- A pair `(P, N)` of natural numbers used as a running sum: it stands for `P - N`. -/
def accVal (r : Nat × Nat) : Rat := (r.1 : Rat) - (r.2 : Rat)

/-!
The functions below are written with the recursors of `List`, `Sg`, `Bool` and `BTree` and with
`Nat.add`, `Nat.sub` and `Nat.mul` directly, because the kernel evaluates that form several times
faster than definitions by pattern matching. They are `noncomputable` only in the sense that Lean
generates no executable code for them; the kernel evaluates them. Each is followed by the equations
that characterise it, proved by `rfl`; the proofs further down use only these equations.
-/

/-- Add the product `a * x` to the running sum `r`. A factor with sign `z` costs no arithmetic. -/
noncomputable def step (a x : SN) (r : Nat × Nat) : Nat × Nat :=
  Sg.rec (motive := fun _ => Nat × Nat) r
    (Sg.rec (motive := fun _ => Nat × Nat) r
      (Nat.add r.1 (Nat.mul a.2 x.2), r.2) (r.1, Nat.add r.2 (Nat.mul a.2 x.2)) x.1)
    (Sg.rec (motive := fun _ => Nat × Nat) r
      (r.1, Nat.add r.2 (Nat.mul a.2 x.2)) (Nat.add r.1 (Nat.mul a.2 x.2), r.2) x.1)
    a.1

theorem step_z (m : Nat) (x : SN) (r : Nat × Nat) : step (Sg.z, m) x r = r := rfl
theorem step_pz (m k : Nat) (r : Nat × Nat) : step (Sg.p, m) (Sg.z, k) r = r := rfl
theorem step_nz (m k : Nat) (r : Nat × Nat) : step (Sg.n, m) (Sg.z, k) r = r := rfl
theorem step_pp (m k : Nat) (r : Nat × Nat) :
    step (Sg.p, m) (Sg.p, k) r = (r.1 + m * k, r.2) := rfl
theorem step_pn (m k : Nat) (r : Nat × Nat) :
    step (Sg.p, m) (Sg.n, k) r = (r.1, r.2 + m * k) := rfl
theorem step_np (m k : Nat) (r : Nat × Nat) :
    step (Sg.n, m) (Sg.p, k) r = (r.1, r.2 + m * k) := rfl
theorem step_nn (m k : Nat) (r : Nat × Nat) :
    step (Sg.n, m) (Sg.n, k) r = (r.1 + m * k, r.2) := rfl

/-- The dot product of two integer vectors, as a running sum `(P, N)`. -/
noncomputable def dotAcc (x : List SN) : List SN → Nat × Nat :=
  List.rec (motive := fun _ => List SN → Nat × Nat) (fun _ => (0, 0))
    (fun a _ ih y =>
      List.rec (motive := fun _ => Nat × Nat) (0, 0) (fun b y' _ => step a b (ih y')) y) x

theorem dotAcc_nil (y : List SN) : dotAcc [] y = (0, 0) := rfl
theorem dotAcc_cons_nil (a : SN) (x : List SN) : dotAcc (a :: x) [] = (0, 0) := rfl
theorem dotAcc_cons_cons (a b : SN) (x y : List SN) :
    dotAcc (a :: x) (b :: y) = step a b (dotAcc x y) := rfl

/-- The integer `P - N` as a sign and a magnitude. -/
noncomputable def norm (r : Nat × Nat) : SN :=
  Bool.rec (motive := fun _ => SN) (Sg.n, Nat.sub r.2 r.1)
    (Bool.rec (motive := fun _ => SN) (Sg.p, Nat.sub r.1 r.2) (Sg.z, 0) (Nat.beq r.1 r.2))
    (Nat.ble r.2 r.1)

theorem norm_of_lt (r : Nat × Nat) (h : Nat.ble r.2 r.1 = false) : norm r = (Sg.n, r.2 - r.1) := by
  unfold norm
  rw [h]
  rfl

theorem norm_of_eq (r : Nat × Nat) (h : Nat.ble r.2 r.1 = true) (h' : Nat.beq r.1 r.2 = true) :
    norm r = (Sg.z, 0) := by
  unfold norm
  rw [h, h']

theorem norm_of_gt (r : Nat × Nat) (h : Nat.ble r.2 r.1 = true) (h' : Nat.beq r.1 r.2 = false) :
    norm r = (Sg.p, r.1 - r.2) := by
  unfold norm
  rw [h, h']
  rfl

/-- The dot product of two integer vectors. -/
noncomputable def dotSN (x y : List SN) : SN := norm (dotAcc x y)

/-- The product of two signed integers. -/
noncomputable def mulSN (a x : SN) : SN :=
  Sg.rec (motive := fun _ => SN) (Sg.z, 0)
    (Sg.rec (motive := fun _ => SN) (Sg.z, 0) (Sg.p, Nat.mul a.2 x.2) (Sg.n, Nat.mul a.2 x.2) x.1)
    (Sg.rec (motive := fun _ => SN) (Sg.z, 0) (Sg.n, Nat.mul a.2 x.2) (Sg.p, Nat.mul a.2 x.2) x.1)
    a.1

theorem mulSN_z (m : Nat) (x : SN) : mulSN (Sg.z, m) x = (Sg.z, 0) := rfl
theorem mulSN_pz (m k : Nat) : mulSN (Sg.p, m) (Sg.z, k) = (Sg.z, 0) := rfl
theorem mulSN_nz (m k : Nat) : mulSN (Sg.n, m) (Sg.z, k) = (Sg.z, 0) := rfl
theorem mulSN_pp (m k : Nat) : mulSN (Sg.p, m) (Sg.p, k) = (Sg.p, m * k) := rfl
theorem mulSN_pn (m k : Nat) : mulSN (Sg.p, m) (Sg.n, k) = (Sg.n, m * k) := rfl
theorem mulSN_np (m k : Nat) : mulSN (Sg.n, m) (Sg.p, k) = (Sg.n, m * k) := rfl
theorem mulSN_nn (m k : Nat) : mulSN (Sg.n, m) (Sg.n, k) = (Sg.p, m * k) := rfl

/-- The componentwise product of two integer vectors. -/
noncomputable def hadSN (x : List SN) : List SN → List SN :=
  List.rec (motive := fun _ => List SN → List SN) (fun _ => [])
    (fun a _ ih y =>
      List.rec (motive := fun _ => List SN) [] (fun b y' _ => mulSN a b :: ih y') y) x

theorem hadSN_nil (y : List SN) : hadSN [] y = [] := rfl
theorem hadSN_cons_nil (a : SN) (x : List SN) : hadSN (a :: x) [] = [] := rfl
theorem hadSN_cons_cons (a b : SN) (x y : List SN) :
    hadSN (a :: x) (b :: y) = mulSN a b :: hadSN x y := rfl

/-- Matrix times vector, on integers. -/
noncomputable def matVecSN (A : List (List SN)) (v : List SN) : List SN :=
  List.rec (motive := fun _ => List SN) [] (fun row _ ih => dotSN row v :: ih) A

theorem matVecSN_nil (v : List SN) : matVecSN [] v = [] := rfl
theorem matVecSN_cons (row : List SN) (A : List (List SN)) (v : List SN) :
    matVecSN (row :: A) v = dotSN row v :: matVecSN A v := rfl

theorem matVecSN_eq_map (v : List SN) :
    ∀ A : List (List SN), matVecSN A v = A.map fun row => dotSN row v
  | [] => rfl
  | row :: A => by rw [matVecSN_cons, matVecSN_eq_map v A]; rfl

/-- The vector of ones: one entry `(p, 1)` per row of `A`. -/
noncomputable def onesSN (A : List (List SN)) : List SN :=
  List.rec (motive := fun _ => List SN) [] (fun _ _ ih => (Sg.p, 1) :: ih) A

theorem onesSN_eq_map : ∀ A : List (List SN), onesSN A = A.map fun _ => ((Sg.p, 1) : SN)
  | [] => rfl
  | row :: A => by
    show ((Sg.p, 1) : SN) :: onesSN A = _
    rw [onesSN_eq_map A]; rfl

/-- The greatest common divisor of `s` and of the magnitudes in `x`. -/
noncomputable def gcdList (x : List SN) (s : Nat) : Nat :=
  List.rec (motive := fun _ => Nat) s (fun a _ ih => Nat.gcd a.2 ih) x

theorem gcdList_nil (s : Nat) : gcdList [] s = s := rfl
theorem gcdList_cons (a : SN) (x : List SN) (s : Nat) :
    gcdList (a :: x) s = Nat.gcd a.2 (gcdList x s) := rfl

/-- Divide every magnitude in `x` by `g`. -/
noncomputable def divList (x : List SN) (g : Nat) : List SN :=
  List.rec (motive := fun _ => List SN) [] (fun a _ ih => (a.1, Nat.div a.2 g) :: ih) x

theorem divList_nil (g : Nat) : divList [] g = [] := rfl
theorem divList_cons (a : SN) (x : List SN) (g : Nat) :
    divList (a :: x) g = (a.1, a.2 / g) :: divList x g := rfl

/-- The vector `x` with scale `s`, with the common factor of all of them removed. -/
noncomputable def reduce (x : List SN) (s : Nat) : List SN × Nat :=
  (fun g => (divList x g, Nat.div s g)) (gcdList x s)

theorem reduce_eq (x : List SN) (s : Nat) :
    reduce x s = (divList x (gcdList x s), s / gcdList x s) := rfl

/--
The elementary weight vector of the integer copy of a tableau, with its scale: a pair `(v, s)` of an
integer vector and a positive number such that `v = s * Φ(t)`. Here `A` is the matrix times `D`.
The common factor of `v` and `s` is removed at every tree, which keeps the numbers short.
-/
noncomputable def PhiR (A : List (List SN)) (D : Nat) (t : BTree) : List SN × Nat :=
  BTree.rec (motive := fun _ => List SN × Nat) (onesSN A, 1)
    (fun _ _ rt ru => reduce (hadSN rt.1 (matVecSN A ru.1)) (Nat.mul rt.2 (Nat.mul ru.2 D))) t

theorem PhiR_leaf (A : List (List SN)) (D : Nat) : PhiR A D .leaf = (onesSN A, 1) := rfl
theorem PhiR_graft (A : List (List SN)) (D : Nat) (t u : BTree) :
    PhiR A D (.graft t u)
      = reduce (hadSN (PhiR A D t).1 (matVecSN A (PhiR A D u).1))
          ((PhiR A D t).2 * ((PhiR A D u).2 * D)) := rfl

/--
The order condition of `t`, as an equation between natural numbers.

`AI` holds the entries of the matrix times `D`, and `bI` the weights times `E`. With
`PhiR AI D t = (v, s)` and `dotAcc bI v = (P, N)` one has `P - N = E * s * (b · Φ(t))`, and the order
condition `b · Φ(t) = 1 / γ(t)` reads `γ(t) * P = γ(t) * N + E * s`.
-/
noncomputable def NatCond (AI : List (List SN)) (D : Nat) (bI : List SN) (E : Nat) (t : BTree) :
    Prop :=
  t.gamma * (dotAcc bI (PhiR AI D t).1).1
    = t.gamma * (dotAcc bI (PhiR AI D t).1).2 + E * (PhiR AI D t).2

noncomputable instance (AI : List (List SN)) (D : Nat) (bI : List SN) (E : Nat) (t : BTree) :
    Decidable (NatCond AI D bI E t) := by
  unfold NatCond; infer_instance

/-! ## The integer copy agrees with the tableau -/

/-- A row with its trailing zeros restored. -/
def padRow (n : Nat) (r : List Rat) : List Rat := r ++ List.replicate (n - r.length) 0

/-- `AI` is the matrix `A` times `D`. Rows of `AI` may leave out trailing zeros. -/
def ScaledMatrix (A : List (List Rat)) (D : Nat) (AI : List (List SN)) : Prop :=
  A.map (fun row => row.map (· * (D : Rat))) = AI.map (fun row => padRow A.length (vals row))

instance (A : List (List Rat)) (D : Nat) (AI : List (List SN)) : Decidable (ScaledMatrix A D AI) := by
  unfold ScaledMatrix; infer_instance

/-- `bI` is the vector `b` times `E`. -/
def ScaledVec (b : List Rat) (E : Nat) (bI : List SN) : Prop :=
  b.map (· * (E : Rat)) = vals bI

instance (b : List Rat) (E : Nat) (bI : List SN) : Decidable (ScaledVec b E bI) := by
  unfold ScaledVec; infer_instance

/-! ## Soundness -/

/-- Multiply every entry of a vector by `k`. -/
def smul (k : Rat) (v : List Rat) : List Rat := v.map (· * k)

theorem dot_smul (k l : Rat) : ∀ x y : List Rat, dot (smul k x) (smul l y) = dot x y * (k * l)
  | [], y => by simp [smul, dot]
  | a :: x, [] => by simp [smul, dot]
  | a :: x, b :: y => by
    have ih := dot_smul k l x y
    simp only [smul, List.map_cons, dot] at ih ⊢
    rw [ih]
    grind

theorem had_smul (k l : Rat) : ∀ x y : List Rat, had (smul k x) (smul l y) = smul (k * l) (had x y)
  | [], y => by simp [smul, had]
  | a :: x, [] => by simp [smul, had]
  | a :: x, b :: y => by
    have ih := had_smul k l x y
    simp only [smul, List.map_cons, had] at ih ⊢
    rw [ih]
    congr 1
    grind

theorem matVec_smul (k l : Rat) (A : List (List Rat)) (v : List Rat) :
    matVec (A.map (smul k)) (smul l v) = smul (k * l) (matVec A v) := by
  simp only [matVec, smul, List.map_map]
  apply List.map_congr_left
  intro row _
  exact dot_smul k l row v

theorem accVal_zero : accVal (0, 0) = 0 := by decide +kernel

/-- One step of the running sum adds the product of the two values. -/
theorem step_val (a x : SN) (r : Nat × Nat) : accVal (step a x r) = accVal r + a.val * x.val := by
  obtain ⟨sa, ma⟩ := a
  obtain ⟨sx, mx⟩ := x
  cases sa <;> cases sx
  · rw [step_z, SN.val_z]; grind
  · rw [step_z, SN.val_z]; grind
  · rw [step_z, SN.val_z]; grind
  · rw [step_pz, SN.val_z]; grind
  · rw [step_pp, SN.val_p, SN.val_p]
    simp only [accVal, Rat.natCast_add, Rat.natCast_mul]
    grind
  · rw [step_pn, SN.val_p, SN.val_n]
    simp only [accVal, Rat.natCast_add, Rat.natCast_mul]
    grind
  · rw [step_nz, SN.val_z]; grind
  · rw [step_np, SN.val_n, SN.val_p]
    simp only [accVal, Rat.natCast_add, Rat.natCast_mul]
    grind
  · rw [step_nn, SN.val_n, SN.val_n]
    simp only [accVal, Rat.natCast_add, Rat.natCast_mul]
    grind

theorem dotAcc_val : ∀ x y : List SN, accVal (dotAcc x y) = dot (vals x) (vals y)
  | [], y => by
    rw [dotAcc_nil, accVal_zero]
    rfl
  | a :: x, [] => by
    rw [dotAcc_cons_nil, accVal_zero]
    rfl
  | a :: x, b :: y => by
    have ih := dotAcc_val x y
    rw [dotAcc_cons_cons, step_val, ih]
    show dot (vals x) (vals y) + a.val * b.val = a.val * b.val + dot (vals x) (vals y)
    grind

theorem natCast_sub_of_le {a b : Nat} (h : b ≤ a) : ((a - b : Nat) : Rat) = (a : Rat) - (b : Rat) := by
  have h1 : ((a - b + b : Nat) : Rat) = (a : Rat) := by rw [Nat.sub_add_cancel h]
  rw [Rat.natCast_add] at h1
  grind

/-- Normalising a running sum does not change its value. -/
theorem norm_val (r : Nat × Nat) : (norm r).val = accVal r := by
  cases h : Nat.ble r.2 r.1 with
  | false =>
    have hle : r.1 ≤ r.2 := by
      have h2 : ¬ r.2 ≤ r.1 := fun hc => by
        rw [Nat.ble_eq_true_of_le hc] at h
        exact Bool.noConfusion h
      omega
    rw [norm_of_lt r h, SN.val_n, natCast_sub_of_le hle]
    unfold accVal
    grind
  | true =>
    have hle : r.2 ≤ r.1 := Nat.le_of_ble_eq_true h
    cases h' : Nat.beq r.1 r.2 with
    | true =>
      have heq : r.1 = r.2 := Nat.eq_of_beq_eq_true h'
      rw [norm_of_eq r h h', SN.val_z]
      unfold accVal
      rw [heq]
      grind
    | false =>
      rw [norm_of_gt r h h', SN.val_p, natCast_sub_of_le hle]
      rfl

theorem dotSN_val (x y : List SN) : (dotSN x y).val = dot (vals x) (vals y) := by
  unfold dotSN
  rw [norm_val, dotAcc_val]

theorem mulSN_val (a x : SN) : (mulSN a x).val = a.val * x.val := by
  obtain ⟨sa, ma⟩ := a
  obtain ⟨sx, mx⟩ := x
  cases sa <;> cases sx
  · simp only [mulSN_z, SN.val_z]; grind
  · simp only [mulSN_z, SN.val_z]; grind
  · simp only [mulSN_z, SN.val_z]; grind
  · rw [mulSN_pz, SN.val_z, SN.val_z]; grind
  · rw [mulSN_pp, SN.val_p, SN.val_p, SN.val_p, Rat.natCast_mul]
  · rw [mulSN_pn, SN.val_n, SN.val_p, SN.val_n, Rat.natCast_mul]; grind
  · rw [mulSN_nz, SN.val_z, SN.val_z]; grind
  · rw [mulSN_np, SN.val_n, SN.val_n, SN.val_p, Rat.natCast_mul]; grind
  · rw [mulSN_nn, SN.val_p, SN.val_n, SN.val_n, Rat.natCast_mul]; grind

theorem had_vals : ∀ x y : List SN, had (vals x) (vals y) = vals (hadSN x y)
  | [], y => by
    rw [hadSN_nil]
    rfl
  | a :: x, [] => by
    rw [hadSN_cons_nil]
    rfl
  | a :: x, b :: y => by
    have ih := had_vals x y
    rw [hadSN_cons_cons]
    show a.val * b.val :: had (vals x) (vals y) = (mulSN a b).val :: vals (hadSN x y)
    rw [ih, mulSN_val]

theorem matVec_vals (AI : List (List SN)) (v : List SN) :
    matVec (AI.map vals) (vals v) = vals (matVecSN AI v) := by
  rw [matVecSN_eq_map]
  simp only [matVec, vals, List.map_map]
  apply List.map_congr_left
  intro row _
  exact (dotSN_val row v).symm

theorem dot_replicate_zero : ∀ (m : Nat) (w : List Rat), dot (List.replicate m 0) w = 0
  | 0, w => by simp [dot]
  | m + 1, [] => by simp [List.replicate, dot]
  | m + 1, b :: w => by
    have ih := dot_replicate_zero m w
    simp only [List.replicate, dot]
    rw [ih]
    grind

theorem dot_append_zeros (m : Nat) : ∀ (x w : List Rat), dot (x ++ List.replicate m 0) w = dot x w
  | [], w => by simp [dot, dot_replicate_zero]
  | a :: x, [] => by simp [dot]
  | a :: x, b :: w => by
    have ih := dot_append_zeros m x w
    simp only [List.cons_append, dot]
    rw [ih]

theorem matVec_pad (n : Nat) (R : List (List Rat)) (w : List Rat) :
    matVec (R.map (padRow n)) w = matVec R w := by
  simp only [matVec, List.map_map]
  apply List.map_congr_left
  intro row _
  exact dot_append_zeros _ row w

theorem scaled_length {A : List (List Rat)} {D : Nat} {AI : List (List SN)}
    (hA : ScaledMatrix A D AI) : A.length = AI.length := by
  have h := congrArg List.length hA
  simpa using h

/-- `A` times `D`, as a matrix of rationals, acts like the padded rows of `AI`. -/
theorem scaled_matVec {A : List (List Rat)} {D : Nat} {AI : List (List SN)}
    (hA : ScaledMatrix A D AI) (w : List Rat) :
    matVec (A.map (smul (D : Rat))) w = matVec (AI.map vals) w := by
  have h1 : A.map (smul (D : Rat)) = (AI.map vals).map (padRow A.length) := by
    rw [List.map_map]
    exact hA
  rw [h1, matVec_pad]

/-! ### Removing a common factor -/

theorem gcdList_dvd_scale : ∀ (x : List SN) (s : Nat), gcdList x s ∣ s
  | [], s => Nat.dvd_refl s
  | _ :: x, s => Nat.dvd_trans (Nat.gcd_dvd_right _ _) (gcdList_dvd_scale x s)

theorem gcdList_dvd_mem : ∀ (x : List SN) (s : Nat) (a : SN), a ∈ x → gcdList x s ∣ a.2
  | [], _, _, h => by simp at h
  | b :: x, s, a, h => by
    rw [gcdList_cons]
    rcases List.mem_cons.mp h with h1 | h1
    · rw [h1]
      exact Nat.gcd_dvd_left _ _
    · exact Nat.dvd_trans (Nat.gcd_dvd_right _ _) (gcdList_dvd_mem x s a h1)

theorem gcdList_pos (x : List SN) {s : Nat} (hs : 0 < s) : 0 < gcdList x s :=
  Nat.pos_of_dvd_of_pos (gcdList_dvd_scale x s) hs

theorem natCast_div_mul {a g : Nat} (h : g ∣ a) : ((a / g : Nat) : Rat) * (g : Rat) = (a : Rat) := by
  rw [← Rat.natCast_mul, Nat.div_mul_cancel h]

theorem val_div (a : SN) (g : Nat) (h : g ∣ a.2) :
    SN.val (a.1, a.2 / g) * (g : Rat) = a.val := by
  obtain ⟨sa, ma⟩ := a
  have hm : ((ma / g : Nat) : Rat) * (g : Rat) = (ma : Rat) := natCast_div_mul h
  cases sa
  · rw [SN.val_z, SN.val_z]; grind
  · rw [SN.val_p, SN.val_p]; exact hm
  · rw [SN.val_n, SN.val_n]; grind

theorem divList_vals (g : Nat) :
    ∀ x : List SN, (∀ a ∈ x, g ∣ a.2) → smul (g : Rat) (vals (divList x g)) = vals x
  | [], _ => rfl
  | a :: x, h => by
    have ih := divList_vals g x (fun b hb => h b (List.mem_cons_of_mem a hb))
    have ha := val_div a g (h a List.mem_cons_self)
    rw [divList_cons]
    show SN.val (a.1, a.2 / g) * (g : Rat) :: smul (g : Rat) (vals (divList x g)) = a.val :: vals x
    rw [ih, ha]

theorem smul_smul (k l : Rat) (v : List Rat) : smul k (smul l v) = smul (l * k) v := by
  simp only [smul, List.map_map]
  apply List.map_congr_left
  intro a _
  show a * l * k = a * (l * k)
  grind

theorem smul_cancel {k : Rat} (hk : k ≠ 0) : ∀ u w : List Rat, smul k u = smul k w → u = w
  | [], [], _ => rfl
  | [], _ :: _, h => by simp [smul] at h
  | _ :: _, [], h => by simp [smul] at h
  | a :: u, b :: w, h => by
    simp only [smul, List.map_cons, List.cons.injEq] at h
    have hab : a = b := by grind
    have ih := smul_cancel hk u w h.2
    rw [hab, ih]

/-- `PhiR` returns a positive scale `s` and the vector `s * Φ(t)`. -/
theorem phiR_scaled {A : List (List Rat)} {D : Nat} {AI : List (List SN)} (hD : 0 < D)
    (hA : ScaledMatrix A D AI) :
    ∀ t : BTree, 0 < (PhiR AI D t).2 ∧
      smul (((PhiR AI D t).2 : Nat) : Rat) (Phi A t) = vals (PhiR AI D t).1
  | .leaf => by
    have hlen := scaled_length hA
    have h1 : (1 : Rat) * ((1 : Nat) : Rat) = SN.val (Sg.p, 1) := by decide +kernel
    have e1 : ((fun x : Rat => x * ((1 : Nat) : Rat)) ∘ fun (_ : List Rat) => (1 : Rat))
        = fun _ => SN.val (Sg.p, 1) := by
      funext _
      exact h1
    rw [PhiR_leaf]
    refine ⟨Nat.one_pos, ?_⟩
    show (A.map fun _ => (1 : Rat)).map (· * ((1 : Nat) : Rat)) = vals (onesSN AI)
    rw [onesSN_eq_map]
    show (A.map fun _ => (1 : Rat)).map (· * ((1 : Nat) : Rat))
        = (AI.map fun _ => ((Sg.p, 1) : SN)).map SN.val
    rw [List.map_map, List.map_map, e1]
    show A.map (fun _ => SN.val (Sg.p, 1)) = AI.map (fun _ => SN.val (Sg.p, 1))
    rw [List.map_const', List.map_const', hlen]
  | .graft t u => by
    obtain ⟨hst, iht⟩ := phiR_scaled hD hA t
    obtain ⟨hsu, ihu⟩ := phiR_scaled hD hA u
    -- before the common factor is removed: the vector `x` with scale `s`
    have hs : 0 < (PhiR AI D t).2 * ((PhiR AI D u).2 * D) := Nat.mul_pos hst (Nat.mul_pos hsu hD)
    have hx : smul ((((PhiR AI D t).2 * ((PhiR AI D u).2 * D) : Nat)) : Rat) (Phi A (graft t u))
        = vals (hadSN (PhiR AI D t).1 (matVecSN AI (PhiR AI D u).1)) := by
      have hsc : ((((PhiR AI D t).2 * ((PhiR AI D u).2 * D) : Nat)) : Rat)
          = (((PhiR AI D t).2 : Nat) : Rat) * ((D : Rat) * (((PhiR AI D u).2 : Nat) : Rat)) := by
        simp only [Rat.natCast_mul]
        grind
      rw [hsc]
      show smul _ (had (Phi A t) (matVec A (Phi A u))) = _
      rw [← had_vals, ← matVec_vals, ← iht, ← ihu, ← scaled_matVec hA, matVec_smul, had_smul]
    -- the common factor `g`
    have hgpos := gcdList_pos (hadSN (PhiR AI D t).1 (matVecSN AI (PhiR AI D u).1)) hs
    have hgs := gcdList_dvd_scale (hadSN (PhiR AI D t).1 (matVecSN AI (PhiR AI D u).1))
      ((PhiR AI D t).2 * ((PhiR AI D u).2 * D))
    have hgx := gcdList_dvd_mem (hadSN (PhiR AI D t).1 (matVecSN AI (PhiR AI D u).1))
      ((PhiR AI D t).2 * ((PhiR AI D u).2 * D))
    rw [PhiR_graft, reduce_eq]
    refine ⟨Nat.div_pos (Nat.le_of_dvd hs hgs) hgpos, ?_⟩
    have hg0 : ((gcdList (hadSN (PhiR AI D t).1 (matVecSN AI (PhiR AI D u).1))
        ((PhiR AI D t).2 * ((PhiR AI D u).2 * D)) : Nat) : Rat) ≠ 0 := by
      rw [Ne, Rat.natCast_eq_zero_iff]
      exact Nat.ne_of_gt hgpos
    apply smul_cancel hg0
    rw [smul_smul, natCast_div_mul hgs, hx]
    exact (divList_vals _ _ hgx).symm

theorem BTree.gammaKids_pos (t : BTree) : 0 < t.gammaKids := by
  induction t with
  | leaf => exact Nat.one_pos
  | graft t u iht ihu =>
    show 0 < t.gammaKids * (u.order * u.gammaKids)
    exact Nat.mul_pos iht (Nat.mul_pos u.order_pos ihu)

theorem BTree.gamma_pos (t : BTree) : 0 < t.gamma :=
  Nat.mul_pos t.order_pos t.gammaKids_pos

/--
Soundness and completeness of the check: for a tableau `M` with integer copy `(AI, D)`, `(bI, E)`,
the order condition of `t` holds exactly when the equation `NatCond` between natural numbers holds.
-/
theorem orderCond_iff_natCond (M : Tableau) (AI : List (List SN)) (D : Nat) (bI : List SN) (E : Nat)
    (hD : 0 < D) (hE : 0 < E) (hA : ScaledMatrix M.A D AI) (hb : ScaledVec M.b E bI) (t : BTree) :
    OrderCond M t ↔ NatCond AI D bI E t := by
  obtain ⟨hs, hphi⟩ := phiR_scaled hD hA t
  -- the rational numbers involved
  have hval : dot M.b (Phi M.A t) * ((E : Rat) * (((PhiR AI D t).2 : Nat) : Rat))
      = ((dotAcc bI (PhiR AI D t).1).1 : Rat) - ((dotAcc bI (PhiR AI D t).1).2 : Rat) := by
    rw [← dot_smul]
    have hb' : smul (E : Rat) M.b = vals bI := hb
    rw [hb', hphi, ← dotAcc_val]
    rfl
  have hk : (E : Rat) * (((PhiR AI D t).2 : Nat) : Rat) ≠ 0 := by
    have h1 : ((E * (PhiR AI D t).2 : Nat) : Rat) ≠ 0 := by
      rw [Ne, Rat.natCast_eq_zero_iff]
      exact Nat.ne_of_gt (Nat.mul_pos hE hs)
    simpa only [Rat.natCast_mul] using h1
  have hg : ((t.gamma : Nat) : Rat) ≠ 0 := by
    rw [Ne, Rat.natCast_eq_zero_iff]
    exact Nat.ne_of_gt t.gamma_pos
  unfold OrderCond NatCond
  constructor
  · intro h
    have h2 : ((t.gamma : Nat) : Rat) * ((dotAcc bI (PhiR AI D t).1).1 : Rat)
        = ((t.gamma : Nat) : Rat) * ((dotAcc bI (PhiR AI D t).1).2 : Rat)
          + (E : Rat) * (((PhiR AI D t).2 : Nat) : Rat) := by
      grind
    have h3 : ((t.gamma * (dotAcc bI (PhiR AI D t).1).1 : Nat) : Rat)
        = ((t.gamma * (dotAcc bI (PhiR AI D t).1).2 + E * (PhiR AI D t).2 : Nat) : Rat) := by
      simp only [Rat.natCast_add, Rat.natCast_mul]
      exact h2
    exact Rat.natCast_inj.mp h3
  · intro h
    have h3 : ((t.gamma * (dotAcc bI (PhiR AI D t).1).1 : Nat) : Rat)
        = ((t.gamma * (dotAcc bI (PhiR AI D t).1).2 + E * (PhiR AI D t).2 : Nat) : Rat) := by
      rw [h]
    simp only [Rat.natCast_add, Rat.natCast_mul] at h3
    grind

/-- If the check fails on one tree, the order condition of that tree fails. -/
theorem not_orderCond_of_natCond (M : Tableau) (AI : List (List SN)) (D : Nat) (bI : List SN)
    (E : Nat) (hD : 0 < D) (hE : 0 < E) (hA : ScaledMatrix M.A D AI) (hb : ScaledVec M.b E bI)
    (t : BTree) (h : ¬ NatCond AI D bI E t) : ¬ OrderCond M t :=
  fun hc => h ((orderCond_iff_natCond M AI D bI E hD hE hA hb t).mp hc)

/-- If the check fails on every tree of a cover that has exactly `m` vertices, every order condition
of order `m` fails. -/
theorem allFailAt_of_natCond (M : Tableau) (m n : Nat) (L : List BTree) (AI : List (List SN))
    (D : Nat) (bI : List SN) (E : Nat) (hL : Covers L n) (hm : m ≤ n) (hD : 0 < D) (hE : 0 < E)
    (hA : ScaledMatrix M.A D AI) (hb : ScaledVec M.b E bI)
    (h : ∀ t ∈ L, t.order = m → ¬ NatCond AI D bI E t) : AllFailAt M m :=
  allFailAt_of_cover hL hm fun t ht ho hc =>
    h t ht ho ((orderCond_iff_natCond M AI D bI E hD hE hA hb t).mp hc)

/-! ## A method and its embedded weights in one pass

The two weight vectors of a pair share the matrix, so they share the elementary weights. `PairCond`
puts the checks on one tree into one proposition, so that the kernel computes each elementary weight
vector once.
-/

/--
The checks of a pair of orders `p(q)` on the tree `t`: if `|t| ≤ p`, the condition of the main
weights holds; if `|t| ≤ q`, the condition of the embedded weights holds; if `|t| = q + 1`, the
condition of the embedded weights fails.
-/
noncomputable def PairCond (AI : List (List SN)) (D : Nat) (bI : List SN) (E : Nat) (hI : List SN)
    (H : Nat) (p q : Nat) (t : BTree) : Prop :=
  (t.order ≤ p → NatCond AI D bI E t) ∧ (t.order ≤ q → NatCond AI D hI H t) ∧
    (t.order = q + 1 → ¬ NatCond AI D hI H t)

noncomputable instance (AI : List (List SN)) (D : Nat) (bI : List SN) (E : Nat) (hI : List SN)
    (H : Nat) (p q : Nat) (t : BTree) : Decidable (PairCond AI D bI E hI H p q t) := by
  unfold PairCond; infer_instance

section pair
variable (M : Tableau) (bhat : List Rat) (p q n : Nat) (L : List BTree) (AI : List (List SN))
  (D : Nat) (bI : List SN) (E : Nat) (hI : List SN) (H : Nat)

/-- The main weights have order `p`. -/
theorem pair_main (hL : Covers L n) (hp : p ≤ n) (hD : 0 < D) (hE : 0 < E)
    (hA : ScaledMatrix M.A D AI) (hb : ScaledVec M.b E bI)
    (h : ∀ t ∈ L, PairCond AI D bI E hI H p q t) : HasOrder M p :=
  hasOrder_of_cover hL hp fun t ht ho =>
    (orderCond_iff_natCond M AI D bI E hD hE hA hb t).mpr ((h t ht).1 ho)

/-- The embedded weights have order `q`. -/
theorem pair_hat (hL : Covers L n) (hq : q ≤ n) (hD : 0 < D) (hH : 0 < H)
    (hA : ScaledMatrix M.A D AI) (hh : ScaledVec bhat H hI)
    (h : ∀ t ∈ L, PairCond AI D bI E hI H p q t) : HasOrder (M.withWeights bhat) q :=
  hasOrder_of_cover hL hq fun t ht ho =>
    (orderCond_iff_natCond (M.withWeights bhat) AI D hI H hD hH hA hh t).mpr ((h t ht).2.1 ho)

/-- Every order condition of order `q + 1` fails for the embedded weights. -/
theorem pair_hat_allFail (hL : Covers L n) (hq : q + 1 ≤ n) (hD : 0 < D) (hH : 0 < H)
    (hA : ScaledMatrix M.A D AI) (hh : ScaledVec bhat H hI)
    (h : ∀ t ∈ L, PairCond AI D bI E hI H p q t) : AllFailAt (M.withWeights bhat) (q + 1) :=
  allFailAt_of_cover hL hq fun t ht ho hc =>
    (h t ht).2.2 ho
      ((orderCond_iff_natCond (M.withWeights bhat) AI D hI H hD hH hA hh t).mp hc)

end pair

/-- If every order condition of order `m` fails and there is a tree with `m` vertices, the tableau
does not have order `m`. -/
theorem not_hasOrder_of_allFailAt {M : Tableau} {m : Nat} (h : AllFailAt M m) (t : BTree)
    (ht : t.order = m) : ¬ HasOrder M m :=
  fun H => h t ht (H t (Nat.le_of_eq ht))

end RK
