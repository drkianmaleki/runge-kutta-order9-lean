/-
Task T12-2.5 (track 12): the adjoint rows lie in the annihilators
Claim: Blueprint12.C2_5
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_2_5

-- BEGIN of the proposed text
/-- `gl u n`: the tree `u` with `n` extra leaves attached to its root. -/
def gl (u : RK.BTree) : ℕ → RK.BTree
  | 0 => u
  | n + 1 => RK.BTree.graft (gl u n) RK.BTree.leaf

theorem order_gl (u : RK.BTree) (n : ℕ) : (gl u n).order = u.order + n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h1 : (gl u (n + 1)).order = (gl u n).order + 1 := rfl
    omega

theorem gk_gl (u : RK.BTree) (n : ℕ) : (gl u n).gammaKids = u.gammaKids := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have h1 : (gl u (n + 1)).gammaKids = (gl u n).gammaKids * (1 * 1) := rfl
    have h2 : (gl u n).gammaKids * (1 * 1) = (gl u n).gammaKids := by
      first | simp | omega
    exact (h1.trans h2).trans ih

theorem order_pos (t : RK.BTree) : 0 < t.order := by
  induction t with
  | leaf =>
    first | exact Nat.zero_lt_one | decide
  | graft a b iha ihb =>
    have h : (RK.BTree.graft a b).order = a.order + b.order := rfl
    omega

theorem gk_pos (t : RK.BTree) : 0 < t.gammaKids := by
  induction t with
  | leaf =>
    first | exact Nat.zero_lt_one | decide
  | graft a b iha ihb =>
    have h : (RK.BTree.graft a b).gammaKids = a.gammaKids * (b.order * b.gammaKids) := rfl
    rw [h]
    have hb : 0 < b.order := order_pos b
    first
      | exact Nat.mul_pos iha (Nat.mul_pos hb ihb)
      | exact mul_pos iha (mul_pos hb ihb)
      | positivity

theorem phi_c {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Matrix.mulVec A (Spec12.Phi A RK.BTree.leaf) = Spec12.nodes A := by
  funext i
  first
    | (show (∑ j, A i j * (1 : ℝ)) = ∑ j, A i j
       simp)
    | (simp [Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct])

theorem phi_gl {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (u : RK.BTree) (n : ℕ) :
    Spec12.Phi A (gl u n) = Spec12.Phi A u * Spec12.nodes A ^ n := by
  induction n with
  | zero =>
    show Spec12.Phi A u = Spec12.Phi A u * Spec12.nodes A ^ 0
    rw [pow_zero, mul_one]
  | succ n ih =>
    have h1 : Spec12.Phi A (gl u (n + 1)) =
        Spec12.Phi A (gl u n) * Matrix.mulVec A (Spec12.Phi A RK.BTree.leaf) := rfl
    rw [h1, ih, phi_c, pow_succ, mul_assoc]

theorem phi_T1_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t : RK.BTree) (n : ℕ)
    (i : Fin s) :
    Spec12.Phi A (gl (RK.BTree.graft RK.BTree.leaf t) n) i =
      Spec12.nodes A i ^ n * Matrix.mulVec A (Spec12.Phi A t) i := by
  rw [phi_gl]
  first
    | (show (1 * Matrix.mulVec A (Spec12.Phi A t) i) * Spec12.nodes A i ^ n = _
       ring)
    | (simp only [Spec12.Phi, Pi.mul_apply, Pi.pow_apply]
       ring)

theorem phi_T2_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t : RK.BTree) (n : ℕ)
    (i : Fin s) :
    Spec12.Phi A (gl t n) i = Spec12.nodes A i ^ n * Spec12.Phi A t i := by
  rw [phi_gl]
  first
    | (show Spec12.Phi A t i * Spec12.nodes A i ^ n = _
       ring)
    | (simp only [Pi.mul_apply, Pi.pow_apply]
       ring)

theorem sub_dot {s : ℕ} (x y v : Fin s → ℝ) :
    dotProduct (x - y) v = dotProduct x v - dotProduct y v := by
  first
    | (simp only [dotProduct, Pi.sub_apply, sub_mul, Finset.sum_sub_distrib]; done)
    | exact sub_dotProduct x y v

theorem vecMul_dot {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w v : Fin s → ℝ) :
    dotProduct (Matrix.vecMul w A) v = dotProduct w (Matrix.mulVec A v) := by
  first
    | exact (Matrix.dotProduct_mulVec w A v).symm
    | (simp only [dotProduct, Matrix.vecMul, Matrix.mulVec, Finset.sum_mul, Finset.mul_sum]
       rw [Finset.sum_comm]
       refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
       ring)

theorem delta_dot {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b v : Fin s → ℝ) (r : ℕ) :
    dotProduct (Blueprint12.Delta A b r) v =
      (∑ i, b i * (Spec12.nodes A i ^ (r - 1) * Matrix.mulVec A v i)) -
        (1 / (r : ℝ)) * ((∑ i, b i * v i) - ∑ i, b i * (Spec12.nodes A i ^ r * v i)) := by
  have h1 : dotProduct (Matrix.vecMul (b * Spec12.nodes A ^ (r - 1)) A) v =
      ∑ i, b i * (Spec12.nodes A i ^ (r - 1) * Matrix.mulVec A v i) := by
    rw [vecMul_dot]
    show (∑ i, (b * Spec12.nodes A ^ (r - 1)) i * Matrix.mulVec A v i) = _
    refine Finset.sum_congr rfl (fun i _ => ?_)
    first
      | (show b i * Spec12.nodes A i ^ (r - 1) * Matrix.mulVec A v i = _
         ring)
      | (simp only [Pi.mul_apply, Pi.pow_apply]
         ring)
  have h2 : dotProduct ((1 / (r : ℝ)) • (b * (1 - Spec12.nodes A ^ r))) v =
      (1 / (r : ℝ)) * ((∑ i, b i * v i) - ∑ i, b i * (Spec12.nodes A i ^ r * v i)) := by
    have e1 : dotProduct ((1 / (r : ℝ)) • (b * (1 - Spec12.nodes A ^ r))) v =
        ∑ i, ((1 / (r : ℝ)) * (b i * v i) -
          (1 / (r : ℝ)) * (b i * (Spec12.nodes A i ^ r * v i))) := by
      show (∑ i, ((1 / (r : ℝ)) • (b * (1 - Spec12.nodes A ^ r))) i * v i) = _
      refine Finset.sum_congr rfl (fun i _ => ?_)
      first
        | (show (1 / (r : ℝ)) * (b i * (1 - Spec12.nodes A i ^ r)) * v i = _
           ring)
        | (simp only [Pi.smul_apply, Pi.mul_apply, Pi.sub_apply, Pi.pow_apply,
             Pi.one_apply, smul_eq_mul]
           ring)
    rw [e1]
    simp only [Finset.sum_sub_distrib, Finset.mul_sum, mul_sub]
  calc dotProduct (Blueprint12.Delta A b r) v
      = dotProduct (Matrix.vecMul (b * Spec12.nodes A ^ (r - 1)) A) v -
          dotProduct ((1 / (r : ℝ)) • (b * (1 - Spec12.nodes A ^ r))) v :=
        sub_dot (Matrix.vecMul (b * Spec12.nodes A ^ (r - 1)) A)
          ((1 / (r : ℝ)) • (b * (1 - Spec12.nodes A ^ r))) v
    _ = _ := by rw [h1, h2]

theorem arith (N K R : ℝ) (hN : 0 < N) (hK : 0 < K) (hR : 0 < R) :
    1 / ((N + R) * (N * K)) - 1 / R * (1 / (N * K) - 1 / ((N + R) * K)) = 0 := by
  have h1 : N ≠ 0 := ne_of_gt hN
  have h2 : K ≠ 0 := ne_of_gt hK
  have h3 : R ≠ 0 := ne_of_gt hR
  have h4 : N + R ≠ 0 := ne_of_gt (add_pos hN hR)
  first
    | (field_simp
       ring)
    | (field_simp
       done)
    | (have e1 : N * N⁻¹ = 1 := mul_inv_cancel₀ h1
       have e3 : R * R⁻¹ = 1 := mul_inv_cancel₀ h3
       have e4 : (N + R) * (N + R)⁻¹ = 1 := mul_inv_cancel₀ h4
       linear_combination (-(N⁻¹ * (N + R)⁻¹ * K⁻¹)) * e3 + (R⁻¹ * N⁻¹ * K⁻¹) * e4
         - (R⁻¹ * (N + R)⁻¹ * K⁻¹) * e1)

theorem delta_tree {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p r j : ℕ)
    (h : Spec12.HasOrder A b p) (hr : 1 ≤ r) (hp : r + j + 1 ≤ p) (t : RK.BTree)
    (ht : t.order ≤ j + 1) :
    dotProduct (Blueprint12.Delta A b r) (Spec12.Phi A t) = 0 := by
  -- orders and densities of the two auxiliary trees
  have ho1 : (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).order = t.order + r := by
    have h0 : (RK.BTree.graft RK.BTree.leaf t).order = 1 + t.order := rfl
    have h1 := order_gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)
    omega
  have hk1 : (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).gammaKids =
      t.order * t.gammaKids := by
    have h0 : (RK.BTree.graft RK.BTree.leaf t).gammaKids = 1 * (t.order * t.gammaKids) := rfl
    exact (gk_gl _ _).trans (h0.trans (Nat.one_mul _))
  have hg1 : (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).gamma =
      (t.order + r) * (t.order * t.gammaKids) := by
    have h0 : (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).gamma =
        (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).order *
          (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).gammaKids := rfl
    rw [h0, ho1, hk1]
  have ho2 : (gl t r).order = t.order + r := order_gl t r
  have hg2 : (gl t r).gamma = (t.order + r) * t.gammaKids := by
    have h0 : (gl t r).gamma = (gl t r).order * (gl t r).gammaKids := rfl
    rw [h0, ho2, gk_gl]
  have hg0 : t.gamma = t.order * t.gammaKids := rfl
  -- the same over the reals
  have hc1 : ((gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)).gamma : ℝ) =
      ((t.order : ℝ) + (r : ℝ)) * ((t.order : ℝ) * (t.gammaKids : ℝ)) := by
    rw [hg1]
    first
      | (simp only [Nat.cast_mul, Nat.cast_add]; done)
      | (push_cast; ring)
  have hc2 : ((gl t r).gamma : ℝ) = ((t.order : ℝ) + (r : ℝ)) * (t.gammaKids : ℝ) := by
    rw [hg2]
    first
      | (simp only [Nat.cast_mul, Nat.cast_add]; done)
      | (push_cast; ring)
  have hc0 : (t.gamma : ℝ) = (t.order : ℝ) * (t.gammaKids : ℝ) := by
    rw [hg0]
    first
      | (simp only [Nat.cast_mul]; done)
      | (push_cast; ring)
  -- the three order conditions
  have e1 : (∑ i, b i * Spec12.Phi A (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)) i) =
      1 / (((t.order : ℝ) + (r : ℝ)) * ((t.order : ℝ) * (t.gammaKids : ℝ))) := by
    have e := h (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)) (by rw [ho1]; omega)
    rw [hc1] at e
    exact e
  have e2 : (∑ i, b i * Spec12.Phi A (gl t r) i) =
      1 / (((t.order : ℝ) + (r : ℝ)) * (t.gammaKids : ℝ)) := by
    have e := h (gl t r) (by rw [ho2]; omega)
    rw [hc2] at e
    exact e
  have e0 : (∑ i, b i * Spec12.Phi A t i) = 1 / ((t.order : ℝ) * (t.gammaKids : ℝ)) := by
    have e := h t (by omega)
    rw [hc0] at e
    exact e
  have f1 : (∑ i, b i * (Spec12.nodes A i ^ (r - 1) *
        Matrix.mulVec A (Spec12.Phi A t) i)) =
      1 / (((t.order : ℝ) + (r : ℝ)) * ((t.order : ℝ) * (t.gammaKids : ℝ))) := by
    have g : (∑ i, b i * (Spec12.nodes A i ^ (r - 1) *
          Matrix.mulVec A (Spec12.Phi A t) i)) =
        ∑ i, b i * Spec12.Phi A (gl (RK.BTree.graft RK.BTree.leaf t) (r - 1)) i :=
      Finset.sum_congr rfl (fun i _ => by rw [phi_T1_apply])
    exact g.trans e1
  have f2 : (∑ i, b i * (Spec12.nodes A i ^ r * Spec12.Phi A t i)) =
      1 / (((t.order : ℝ) + (r : ℝ)) * (t.gammaKids : ℝ)) := by
    have g : (∑ i, b i * (Spec12.nodes A i ^ r * Spec12.Phi A t i)) =
        ∑ i, b i * Spec12.Phi A (gl t r) i :=
      Finset.sum_congr rfl (fun i _ => by rw [phi_T2_apply])
    exact g.trans e2
  have hn : (0 : ℝ) < (t.order : ℝ) := by exact_mod_cast order_pos t
  have hk : (0 : ℝ) < (t.gammaKids : ℝ) := by exact_mod_cast gk_pos t
  have hr0 : 0 < r := by omega
  have hr' : (0 : ℝ) < (r : ℝ) := by exact_mod_cast hr0
  rw [delta_dot, f1, f2, e0]
  exact arith _ _ _ hn hk hr'

/-- The columns annihilated by the row `ρ`. -/
noncomputable def dotKer {s : ℕ} (ρ : Fin s → ℝ) : Submodule ℝ (Fin s → ℝ) where
  carrier := {v : Fin s → ℝ | dotProduct ρ v = 0}
  add_mem' := by
    intro x y hx hy
    have hx' : dotProduct ρ x = 0 := hx
    have hy' : dotProduct ρ y = 0 := hy
    show dotProduct ρ (x + y) = 0
    have h : dotProduct ρ (x + y) = dotProduct ρ x + dotProduct ρ y := by
      first
        | (simp only [dotProduct, Pi.add_apply, mul_add, Finset.sum_add_distrib]; done)
        | exact dotProduct_add ρ x y
        | simp [dotProduct, mul_add, Finset.sum_add_distrib]
    rw [h, hx', hy', add_zero]
  zero_mem' := by
    show dotProduct ρ 0 = 0
    simp [dotProduct]
  smul_mem' := by
    intro c x hx
    have hx' : dotProduct ρ x = 0 := hx
    show dotProduct ρ (c • x) = 0
    have h : dotProduct ρ (c • x) = c * dotProduct ρ x := by
      simp only [dotProduct, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl (fun i _ => ?_)
      ring
    rw [h, hx', mul_zero]

theorem main : Blueprint12.C2_5 := by
  unfold Blueprint12.C2_5
  intro s A b p r j h hr hp
  show ∀ v ∈ Blueprint12.E A j, dotProduct (Blueprint12.Delta A b r) v = 0
  intro v hv
  have hsub : Spec12.Phi A '' {t : RK.BTree | t.order ≤ j + 1} ⊆
      (dotKer (Blueprint12.Delta A b r) : Set (Fin s → ℝ)) := by
    rintro x ⟨t, ht, rfl⟩
    exact delta_tree A b p r j h hr hp t ht
  have hle : Submodule.span ℝ (Spec12.Phi A '' {t : RK.BTree | t.order ≤ j + 1}) ≤
      dotKer (Blueprint12.Delta A b r) := Submodule.span_le.mpr hsub
  exact hle hv
-- END of the proposed text

end T12_2_5
