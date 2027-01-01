/-
Task T12-6.2 (track 12): scaling
Claim: Blueprint12.C6_2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec6

set_option autoImplicit false

namespace T12_6_2

-- BEGIN of the proposed text
theorem btree_order_pos (t : RK.BTree) : 1 ≤ t.order := by
  induction t with
  | leaf =>
    first | exact Nat.le_refl 1 | simp [RK.BTree.order]
  | graft a b iha ihb =>
    have h : (RK.BTree.graft a b).order = a.order + b.order := rfl
    omega

theorem scale_zero_iff {w x : ℝ} (hw : w ≠ 0) : w * x = 0 ↔ x = 0 := by
  constructor
  · intro h
    rcases mul_eq_zero.1 h with h1 | h1
    · exact absurd h1 hw
    · exact h1
  · intro h
    rw [h, mul_zero]

theorem entry_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (i j : Fin s) :
    (w • A) i j = w * A i j := by
  first | rfl | (rw [Matrix.smul_apply, smul_eq_mul]) | simp

theorem entry_zero_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0)
    (i j : Fin s) : (w • A) i j = 0 ↔ A i j = 0 := by
  rw [entry_smul A w i j]
  exact scale_zero_iff hw

theorem row_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (i k : Fin s) :
    (w • A) i = (w • A) k ↔ A i = A k := by
  constructor
  · intro h
    funext j
    have h1 : (w • A) i j = (w • A) k j := congrFun h j
    rw [entry_smul A w i j, entry_smul A w k j] at h1
    exact mul_left_cancel₀ hw h1
  · intro h
    funext j
    rw [entry_smul A w i j, entry_smul A w k j, h]

theorem nodes_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (i : Fin s) :
    Spec12.nodes (w • A) i = w * Spec12.nodes A i := by
  have h1 : Spec12.nodes (w • A) i = ∑ j : Fin s, w * A i j := by
    first | rfl | simp [Spec12.nodes, Matrix.smul_apply]
  have h2 : Spec12.nodes A i = ∑ j : Fin s, A i j := by
    first | rfl | simp [Spec12.nodes]
  rw [h1, h2, Finset.mul_sum]

theorem node_zero_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0)
    (i : Fin s) : Spec12.nodes (w • A) i = 0 ↔ Spec12.nodes A i = 0 := by
  rw [nodes_smul A w i]
  exact scale_zero_iff hw

theorem mulVec_scale {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w r : ℝ) (f g : Fin s → ℝ)
    (h : ∀ j, f j = r * g j) (i : Fin s) :
    Matrix.mulVec (w • A) f i = w * r * Matrix.mulVec A g i := by
  have e1 : Matrix.mulVec (w • A) f i = ∑ j : Fin s, w * A i j * f j := by
    first | rfl | simp [Matrix.mulVec, dotProduct, Matrix.smul_apply]
  have e2 : Matrix.mulVec A g i = ∑ j : Fin s, A i j * g j := by
    first | rfl | simp [Matrix.mulVec, dotProduct]
  rw [e1, e2, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [h j]
  ring

theorem Phi_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (t : RK.BTree) :
    ∀ i : Fin s, Spec12.Phi (w • A) t i = w ^ (t.order - 1) * Spec12.Phi A t i := by
  induction t with
  | leaf =>
    intro i
    have e1 : Spec12.Phi (w • A) RK.BTree.leaf i = 1 := by
      first | rfl | simp [Spec12.Phi]
    have e2 : Spec12.Phi A RK.BTree.leaf i = 1 := by
      first | rfl | simp [Spec12.Phi]
    have e3 : RK.BTree.order RK.BTree.leaf - 1 = 0 := by
      first | rfl | simp [RK.BTree.order]
    rw [e1, e2, e3, pow_zero, one_mul]
  | graft a b iha ihb =>
    intro i
    have ha := btree_order_pos a
    have hb := btree_order_pos b
    have hord : (RK.BTree.graft a b).order - 1 = (a.order - 1) + (b.order - 1) + 1 := by
      have h : (RK.BTree.graft a b).order = a.order + b.order := rfl
      omega
    have e1 : Spec12.Phi (w • A) (RK.BTree.graft a b) i
        = Spec12.Phi (w • A) a i * Matrix.mulVec (w • A) (Spec12.Phi (w • A) b) i := by
      first | rfl | simp [Spec12.Phi]
    have e2 : Spec12.Phi A (RK.BTree.graft a b) i
        = Spec12.Phi A a i * Matrix.mulVec A (Spec12.Phi A b) i := by
      first | rfl | simp [Spec12.Phi]
    rw [e1, e2, hord, iha i,
      mulVec_scale A w (w ^ (b.order - 1)) (Spec12.Phi (w • A) b) (Spec12.Phi A b) ihb i]
    ring

theorem treeDefect_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t : RK.BTree) (i : Fin s) :
    Blueprint12.treeDefect A t i
      = Spec12.Phi A t i
        - ((t.order : ℝ) / (t.gamma : ℝ)) * Spec12.nodes A i ^ (t.order - 1) := by
  first
    | rfl
    | simp only [Blueprint12.treeDefect, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]

theorem treeDefect_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (t : RK.BTree)
    (i : Fin s) :
    Blueprint12.treeDefect (w • A) t i
      = w ^ (t.order - 1) * Blueprint12.treeDefect A t i := by
  rw [treeDefect_apply (w • A) t i, treeDefect_apply A t i, Phi_smul A w t i,
    nodes_smul A w i, mul_pow]
  ring

theorem span_scaled_eq {s : ℕ} (f g : RK.BTree → (Fin s → ℝ)) (S : Set RK.BTree)
    (h : ∀ t, ∃ r : ℝ, r ≠ 0 ∧ f t = r • g t) :
    Submodule.span ℝ (f '' S) = Submodule.span ℝ (g '' S) := by
  apply le_antisymm
  · rw [Submodule.span_le]
    rintro _ ⟨t, ht, rfl⟩
    obtain ⟨r, _, hr⟩ := h t
    show f t ∈ Submodule.span ℝ (g '' S)
    rw [hr]
    exact Submodule.smul_mem _ r (Submodule.subset_span ⟨t, ht, rfl⟩)
  · rw [Submodule.span_le]
    rintro _ ⟨t, ht, rfl⟩
    obtain ⟨r, hr0, hr⟩ := h t
    have hg : g t = r⁻¹ • f t := by
      rw [hr, smul_smul, inv_mul_cancel₀ hr0, one_smul]
    show g t ∈ Submodule.span ℝ (f '' S)
    rw [hg]
    exact Submodule.smul_mem _ r⁻¹ (Submodule.subset_span ⟨t, ht, rfl⟩)

theorem D_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (j : ℕ) :
    Blueprint12.D (w • A) j = Blueprint12.D A j := by
  have h : ∀ t : RK.BTree, ∃ r : ℝ, r ≠ 0 ∧
      Blueprint12.treeDefect (w • A) t = r • Blueprint12.treeDefect A t := by
    intro t
    refine ⟨w ^ (t.order - 1), pow_ne_zero _ hw, ?_⟩
    funext i
    have h1 := treeDefect_smul A w t i
    first
      | exact h1
      | (simp only [Pi.smul_apply, smul_eq_mul]; exact h1)
  unfold Blueprint12.D
  exact span_scaled_eq _ _ _ h

theorem E_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (j : ℕ) :
    Blueprint12.E (w • A) j = Blueprint12.E A j := by
  have h : ∀ t : RK.BTree, ∃ r : ℝ, r ≠ 0 ∧
      Spec12.Phi (w • A) t = r • Spec12.Phi A t := by
    intro t
    refine ⟨w ^ (t.order - 1), pow_ne_zero _ hw, ?_⟩
    funext i
    have h1 := Phi_smul A w t i
    first
      | exact h1
      | (simp only [Pi.smul_apply, smul_eq_mul]; exact h1)
  unfold Blueprint12.E
  exact span_scaled_eq _ _ _ h

theorem finrank_D_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (j : ℕ) :
    Module.finrank ℝ (Blueprint12.D (w • A) j) = Module.finrank ℝ (Blueprint12.D A j) := by
  rw [D_smul A w hw j]

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i
      = Matrix.mulVec A (Spec12.nodes A) i - (1 / 2 : ℝ) * Spec12.nodes A i ^ (2 : ℕ) := by
  first
    | rfl
    | simp only [Blueprint12.tau, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]

theorem tau_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (i : Fin s) :
    Blueprint12.tau (w • A) i = w ^ 2 * Blueprint12.tau A i := by
  rw [tau_apply (w • A) i, tau_apply A i,
    mulVec_scale A w w (Spec12.nodes (w • A)) (Spec12.nodes A) (nodes_smul A w) i,
    nodes_smul A w i]
  ring

theorem tau_zero_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0)
    (i : Fin s) : Blueprint12.tau (w • A) i = 0 ↔ Blueprint12.tau A i = 0 := by
  rw [tau_smul A w i]
  exact scale_zero_iff (pow_ne_zero 2 hw)

theorem T_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.T (w • A) = Blueprint12.T A := by
  ext i
  show Blueprint12.tau (w • A) i ≠ 0 ↔ Blueprint12.tau A i ≠ 0
  exact not_congr (tau_zero_iff A w hw i)

theorem mem_T_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (i : Fin s) :
    i ∈ Blueprint12.T (w • A) ↔ i ∈ Blueprint12.T A := by
  rw [T_smul A w hw]

theorem ncard_nodes_image {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0)
    (S : Set (Fin s)) :
    (Spec12.nodes (w • A) '' S).ncard = (Spec12.nodes A '' S).ncard := by
  have h1 : Spec12.nodes (w • A) '' S = (fun x : ℝ => w * x) '' (Spec12.nodes A '' S) := by
    ext x
    constructor
    · rintro ⟨i, hi, rfl⟩
      exact ⟨Spec12.nodes A i, ⟨i, hi, rfl⟩, (nodes_smul A w i).symm⟩
    · rintro ⟨_, ⟨i, hi, rfl⟩, rfl⟩
      exact ⟨i, hi, nodes_smul A w i⟩
  have hinj : Function.Injective (fun x : ℝ => w * x) := by
    intro x y h
    have h' : w * x = w * y := h
    exact mul_left_cancel₀ hw h'
  rw [h1]
  first
    | exact Set.ncard_image_of_injective _ hinj
    | exact Set.ncard_image_of_injOn (hinj.injOn)

theorem m_smul {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.m (w • A) = Blueprint12.m A := by
  unfold Blueprint12.m
  rw [T_smul A w hw]
  exact ncard_nodes_image A w hw _

theorem nodeValues_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (n : ℕ) :
    Blueprint12.NodeValues (w • A) n ↔ Blueprint12.NodeValues A n := by
  have h : (Set.range (Spec12.nodes (w • A))).ncard = (Set.range (Spec12.nodes A)).ncard := by
    have h0 := ncard_nodes_image A w hw Set.univ
    rw [Set.image_univ, Set.image_univ] at h0
    exact h0
  unfold Blueprint12.NodeValues
  rw [h]

theorem explicit_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Spec12.Explicit (w • A) ↔ Spec12.Explicit A := by
  unfold Spec12.Explicit
  constructor
  · intro h i j hij
    exact (entry_zero_iff A w hw i j).1 (h i j hij)
  · intro h i j hij
    exact (entry_zero_iff A w hw i j).2 (h i j hij)

theorem second_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.SecondNodeNe (w • A) ↔ Blueprint12.SecondNodeNe A := by
  unfold Blueprint12.SecondNodeNe
  constructor
  · rintro ⟨i, hi, h⟩
    exact ⟨i, hi, fun h0 => h ((node_zero_iff A w hw i).2 h0)⟩
  · rintro ⟨i, hi, h⟩
    exact ⟨i, hi, fun h0 => h ((node_zero_iff A w hw i).1 h0)⟩

theorem rows_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) (n : ℕ) :
    Blueprint12.RowsDistinct (w • A) n ↔ Blueprint12.RowsDistinct A n := by
  unfold Blueprint12.RowsDistinct
  constructor
  · rintro ⟨hn, h⟩
    exact ⟨hn, fun i j hi hj hij e => h i j hi hj hij ((row_iff A w hw i j).2 e)⟩
  · rintro ⟨hn, h⟩
    exact ⟨hn, fun i j hi hj hij e => h i j hi hj hij ((row_iff A w hw i j).1 e)⟩

theorem K1_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.K1Setting (w • A) ↔ Blueprint12.K1Setting A := by
  constructor
  · intro h
    exact
      { expl := (explicit_iff A w hw).1 h.expl
        five := (nodeValues_iff A w hw 5).1 h.five
        c2 := (second_iff A w hw).1 h.c2
        rows := (rows_iff A w hw 5).1 h.rows
        dimD3 := (finrank_D_smul A w hw 3).symm.trans h.dimD3
        dimD4 := (finrank_D_smul A w hw 4).symm.trans h.dimD4
        m1 := (m_smul A w hw).symm.trans h.m1 }
  · intro h
    exact
      { expl := (explicit_iff A w hw).2 h.expl
        five := (nodeValues_iff A w hw 5).2 h.five
        c2 := (second_iff A w hw).2 h.c2
        rows := (rows_iff A w hw 5).2 h.rows
        dimD3 := (finrank_D_smul A w hw 3).trans h.dimD3
        dimD4 := (finrank_D_smul A w hw 4).trans h.dimD4
        m1 := (m_smul A w hw).trans h.m1 }

theorem beta_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.ShapeBeta (w • A) ↔ Blueprint12.ShapeBeta A := by
  unfold Blueprint12.ShapeBeta
  constructor
  · rintro ⟨i3, i4, h3, h4, h⟩
    exact ⟨i3, i4, h3, h4, (entry_zero_iff A w hw i4 i3).1 h⟩
  · rintro ⟨i3, i4, h3, h4, h⟩
    exact ⟨i3, i4, h3, h4, (entry_zero_iff A w hw i4 i3).2 h⟩

theorem alpha1_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.ShapeAlpha1 (w • A) ↔ Blueprint12.ShapeAlpha1 A := by
  unfold Blueprint12.ShapeAlpha1
  constructor
  · rintro ⟨i3, i4, h3, h4, h, hT⟩
    exact ⟨i3, i4, h3, h4, fun e => h ((entry_zero_iff A w hw i4 i3).2 e),
      (mem_T_iff A w hw i3).1 hT⟩
  · rintro ⟨i3, i4, h3, h4, h, hT⟩
    exact ⟨i3, i4, h3, h4, fun e => h ((entry_zero_iff A w hw i4 i3).1 e),
      (mem_T_iff A w hw i3).2 hT⟩

theorem alpha2_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.ShapeAlpha2 (w • A) ↔ Blueprint12.ShapeAlpha2 A := by
  unfold Blueprint12.ShapeAlpha2
  constructor
  · rintro ⟨i3, i4, h3, h4, h, ht, hT⟩
    exact ⟨i3, i4, h3, h4, fun e => h ((entry_zero_iff A w hw i4 i3).2 e),
      (tau_zero_iff A w hw i3).1 ht, (mem_T_iff A w hw i4).1 hT⟩
  · rintro ⟨i3, i4, h3, h4, h, ht, hT⟩
    exact ⟨i3, i4, h3, h4, fun e => h ((entry_zero_iff A w hw i4 i3).1 e),
      (tau_zero_iff A w hw i3).2 ht, (mem_T_iff A w hw i4).2 hT⟩

theorem alpha3_iff {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (w : ℝ) (hw : w ≠ 0) :
    Blueprint12.ShapeAlpha3 (w • A) ↔ Blueprint12.ShapeAlpha3 A := by
  unfold Blueprint12.ShapeAlpha3
  constructor
  · rintro ⟨i3, i4, h3, h4, h, ht3, ht4⟩
    exact ⟨i3, i4, h3, h4, fun e => h ((entry_zero_iff A w hw i4 i3).2 e),
      (tau_zero_iff A w hw i3).1 ht3, (tau_zero_iff A w hw i4).1 ht4⟩
  · rintro ⟨i3, i4, h3, h4, h, ht3, ht4⟩
    exact ⟨i3, i4, h3, h4, fun e => h ((entry_zero_iff A w hw i4 i3).1 e),
      (tau_zero_iff A w hw i3).2 ht3, (tau_zero_iff A w hw i4).2 ht4⟩

theorem main : Blueprint12.C6_2 := by
  unfold Blueprint12.C6_2
  intro s A z hz
  have hw : (z⁻¹ : ℝ) ≠ 0 := inv_ne_zero hz
  refine ⟨fun j => D_smul A (z⁻¹) hw j, fun j => E_smul A (z⁻¹) hw j, ?_, ?_,
    T_smul A (z⁻¹) hw, fun i k => row_iff A (z⁻¹) hw i k, m_smul A (z⁻¹) hw,
    fun n => nodeValues_iff A (z⁻¹) hw n, K1_iff A (z⁻¹) hw, beta_iff A (z⁻¹) hw,
    alpha1_iff A (z⁻¹) hw, alpha2_iff A (z⁻¹) hw, alpha3_iff A (z⁻¹) hw⟩
  · intro i
    rw [nodes_smul A (z⁻¹) i]
    first | ring1 | (rw [div_eq_mul_inv, mul_comm])
  · intro i
    rw [tau_smul A (z⁻¹) i]
    first | ring1 | (rw [div_eq_mul_inv, inv_pow, mul_comm])
-- END of the proposed text

end T12_6_2
