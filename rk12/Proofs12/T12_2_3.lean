/-
Task T12-2.3 (track 12): first properties of the spaces E_j and D_j
Claim: Blueprint12.C2_3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_2_3

-- BEGIN of the proposed text
noncomputable section

def mrg : RK.BTree → RK.BTree → RK.BTree
  | t, RK.BTree.leaf => t
  | t, RK.BTree.graft u1 u2 => RK.BTree.graft (mrg t u1) u2

def cpw : ℕ → RK.BTree
  | 0 => RK.BTree.leaf
  | (k + 1) => RK.BTree.graft (cpw k) RK.BTree.leaf

def kap (t : RK.BTree) : ℝ := ((RK.BTree.gammaKids t : ℕ) : ℝ)⁻¹

def mulL {s : ℕ} (w : Fin s → ℝ) : (Fin s → ℝ) →ₗ[ℝ] (Fin s → ℝ) where
  toFun v := v * w
  map_add' := by
    intro x y
    first
      | exact add_mul x y w
      | (funext i; simp [add_mul])
  map_smul' := by
    intro r x
    first
      | exact smul_mul_assoc r x w
      | (funext i; simp [mul_assoc])

def mvL {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : (Fin s → ℝ) →ₗ[ℝ] (Fin s → ℝ) where
  toFun v := Matrix.mulVec A v
  map_add' := by
    intro x y
    first
      | exact Matrix.mulVec_add A x y
      | simp [Matrix.mulVec_add]
  map_smul' := by
    intro r x
    first
      | exact Matrix.mulVec_smul A r x
      | simp [Matrix.mulVec_smul]

def dotL {s : ℕ} (b : Fin s → ℝ) : (Fin s → ℝ) →ₗ[ℝ] ℝ where
  toFun v := dotProduct b v
  map_add' := by
    intro x y
    first
      | exact dotProduct_add b x y
      | simp [dotProduct, mul_add, Finset.sum_add_distrib]
  map_smul' := by
    intro r x
    first
      | exact dotProduct_smul r b x
      | simp [dotProduct, Finset.mul_sum, mul_left_comm]

def evL {s : ℕ} (i : Fin s) : (Fin s → ℝ) →ₗ[ℝ] ℝ where
  toFun v := v i
  map_add' := by
    intro x y
    first | rfl | simp
  map_smul' := by
    intro r x
    first | rfl | simp

/-! ### Trees -/

theorem ord_leaf : RK.BTree.order RK.BTree.leaf = 1 := by
  first | rfl | simp [RK.BTree.order]

theorem ord_graft (t u : RK.BTree) :
    RK.BTree.order (RK.BTree.graft t u) = RK.BTree.order t + RK.BTree.order u := by
  first | rfl | simp [RK.BTree.order]

theorem gk_leaf : RK.BTree.gammaKids RK.BTree.leaf = 1 := by
  first | rfl | simp [RK.BTree.gammaKids]

theorem gk_graft (t u : RK.BTree) :
    RK.BTree.gammaKids (RK.BTree.graft t u) =
      RK.BTree.gammaKids t * (RK.BTree.order u * RK.BTree.gammaKids u) := by
  first | rfl | simp [RK.BTree.gammaKids]

theorem ord_pos (t : RK.BTree) : 1 ≤ RK.BTree.order t := by
  induction t with
  | leaf =>
    have h := ord_leaf
    omega
  | graft a c iha ihc =>
    have h := ord_graft a c
    omega

theorem mrg_leaf (t : RK.BTree) : mrg t RK.BTree.leaf = t := by
  first | rfl | simp [mrg]

theorem mrg_graft (t u1 u2 : RK.BTree) :
    mrg t (RK.BTree.graft u1 u2) = RK.BTree.graft (mrg t u1) u2 := by
  first | rfl | simp [mrg]

theorem cpw_zero : cpw 0 = RK.BTree.leaf := by
  first | rfl | simp [cpw]

theorem cpw_succ (k : ℕ) : cpw (k + 1) = RK.BTree.graft (cpw k) RK.BTree.leaf := by
  first | rfl | simp [cpw]

theorem cpw_one : cpw 1 = RK.BTree.graft RK.BTree.leaf RK.BTree.leaf := by
  first
    | rfl
    | (have h := cpw_succ 0
       rw [cpw_zero] at h
       exact h)

theorem ord_mrg (t u : RK.BTree) :
    RK.BTree.order (mrg t u) + 1 = RK.BTree.order t + RK.BTree.order u := by
  induction u with
  | leaf =>
    have e : RK.BTree.order (mrg t RK.BTree.leaf) = RK.BTree.order t := by rw [mrg_leaf]
    have e2 := ord_leaf
    omega
  | graft u1 u2 ih1 ih2 =>
    have e : RK.BTree.order (mrg t (RK.BTree.graft u1 u2)) =
        RK.BTree.order (mrg t u1) + RK.BTree.order u2 := by
      rw [mrg_graft, ord_graft]
    have e2 := ord_graft u1 u2
    omega

theorem gk_mrg (t u : RK.BTree) :
    RK.BTree.gammaKids (mrg t u) = RK.BTree.gammaKids t * RK.BTree.gammaKids u := by
  induction u with
  | leaf => rw [mrg_leaf, gk_leaf, Nat.mul_one]
  | graft u1 u2 ih1 ih2 =>
    have e : RK.BTree.gammaKids (mrg t (RK.BTree.graft u1 u2)) =
        RK.BTree.gammaKids (mrg t u1) * (RK.BTree.order u2 * RK.BTree.gammaKids u2) := by
      rw [mrg_graft, gk_graft]
    have e2 := gk_graft u1 u2
    rw [e, e2, ih1]
    first
      | exact Nat.mul_assoc _ _ _
      | ring

theorem ord_cpw (k : ℕ) : RK.BTree.order (cpw k) = k + 1 := by
  induction k with
  | zero =>
    have e : RK.BTree.order (cpw 0) = RK.BTree.order RK.BTree.leaf := by rw [cpw_zero]
    have h2 := ord_leaf
    omega
  | succ k ih =>
    have e : RK.BTree.order (cpw (k + 1)) =
        RK.BTree.order (cpw k) + RK.BTree.order RK.BTree.leaf := by
      rw [cpw_succ, ord_graft]
    have h2 := ord_leaf
    omega

theorem gk_cpw (k : ℕ) : RK.BTree.gammaKids (cpw k) = 1 := by
  induction k with
  | zero =>
    have e : RK.BTree.gammaKids (cpw 0) = RK.BTree.gammaKids RK.BTree.leaf := by rw [cpw_zero]
    exact e.trans gk_leaf
  | succ k ih =>
    have e : RK.BTree.gammaKids (cpw (k + 1)) =
        RK.BTree.gammaKids (cpw k) *
          (RK.BTree.order RK.BTree.leaf * RK.BTree.gammaKids RK.BTree.leaf) := by
      rw [cpw_succ, gk_graft]
    simp [e, ih, ord_leaf, gk_leaf]

theorem ord_le_one (t : RK.BTree) (h : RK.BTree.order t ≤ 1) : t = RK.BTree.leaf := by
  cases t with
  | leaf => rfl
  | graft a c =>
    exfalso
    have ha := ord_pos a
    have hc := ord_pos c
    have hg := ord_graft a c
    omega

theorem ord_le_two (t : RK.BTree) (h : RK.BTree.order t ≤ 2) : t = cpw 0 ∨ t = cpw 1 := by
  cases t with
  | leaf =>
    left
    exact cpw_zero.symm
  | graft a c =>
    right
    have ha := ord_pos a
    have hc := ord_pos c
    have hg := ord_graft a c
    have ea : a = RK.BTree.leaf := ord_le_one a (by omega)
    have ec : c = RK.BTree.leaf := ord_le_one c (by omega)
    subst ea
    subst ec
    exact cpw_one.symm

theorem ord_le_three (t : RK.BTree) (h : RK.BTree.order t ≤ 3) :
    t = cpw 0 ∨ t = cpw 1 ∨ t = cpw 2 ∨
      t = RK.BTree.graft RK.BTree.leaf (cpw 1) := by
  cases t with
  | leaf =>
    left
    exact cpw_zero.symm
  | graft a c =>
    have ha := ord_pos a
    have hc := ord_pos c
    have hg := ord_graft a c
    right
    by_cases hc1 : RK.BTree.order c ≤ 1
    · have ec : c = RK.BTree.leaf := ord_le_one c hc1
      have ha2 : RK.BTree.order a ≤ 2 := by omega
      rcases ord_le_two a ha2 with ea | ea
      · left
        subst ea
        subst ec
        exact (cpw_succ 0).symm
      · right
        left
        subst ea
        subst ec
        exact (cpw_succ 1).symm
    · have ea : a = RK.BTree.leaf := ord_le_one a (by omega)
      have hc2 : RK.BTree.order c ≤ 2 := by omega
      right
      right
      rcases ord_le_two c hc2 with ec | ec
      · exfalso
        have h0 := ord_cpw 0
        rw [← ec] at h0
        omega
      · subst ea
        subst ec
        rfl

/-! ### The coefficient -/

theorem kap_mrg (t u : RK.BTree) : kap (mrg t u) = kap t * kap u := by
  unfold kap
  rw [gk_mrg, Nat.cast_mul, mul_inv]

theorem kap_cpw (k : ℕ) : kap (cpw k) = 1 := by
  unfold kap
  rw [gk_cpw]
  simp

theorem kap_graft_leaf (u : RK.BTree) :
    kap (RK.BTree.graft RK.BTree.leaf u) = ((RK.BTree.order u : ℕ) : ℝ)⁻¹ * kap u := by
  unfold kap
  rw [gk_graft, gk_leaf, Nat.one_mul, Nat.cast_mul, mul_inv]

theorem ratio_eq (t : RK.BTree) :
    ((RK.BTree.order t : ℕ) : ℝ) / ((RK.BTree.gamma t : ℕ) : ℝ) = kap t := by
  have h : RK.BTree.gamma t = RK.BTree.order t * RK.BTree.gammaKids t := by
    first | rfl | simp [RK.BTree.gamma]
  have hpos : ((RK.BTree.order t : ℕ) : ℝ) ≠ 0 := by
    have h1 := ord_pos t
    have h2 : RK.BTree.order t ≠ 0 := by omega
    first | exact_mod_cast h2 | exact Nat.cast_ne_zero.mpr h2
  unfold kap
  rw [h, Nat.cast_mul]
  first
    | (have e : ((RK.BTree.order t : ℕ) : ℝ) /
           (((RK.BTree.order t : ℕ) : ℝ) * ((RK.BTree.gammaKids t : ℕ) : ℝ)) =
           (((RK.BTree.order t : ℕ) : ℝ) / ((RK.BTree.order t : ℕ) : ℝ)) *
             (((RK.BTree.gammaKids t : ℕ) : ℝ))⁻¹ := by ring
       rw [e, div_self hpos, one_mul])
    | (have e2 := mul_div_mul_left (1 : ℝ) ((RK.BTree.gammaKids t : ℕ) : ℝ) hpos
       rw [mul_one] at e2
       rw [e2, one_div])

/-! ### Stage vectors -/

theorem Phi_leaf {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Spec12.Phi A RK.BTree.leaf = 1 := by
  first
    | rfl
    | (funext i; simp [Spec12.Phi])

theorem Phi_leaf_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Spec12.Phi A RK.BTree.leaf i = 1 := by
  first
    | rfl
    | simp [Phi_leaf]
    | simp [Spec12.Phi]

theorem Phi_graft {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t u : RK.BTree) :
    Spec12.Phi A (RK.BTree.graft t u) =
      Spec12.Phi A t * Matrix.mulVec A (Spec12.Phi A u) := by
  first
    | rfl
    | simp [Spec12.Phi]

theorem Phi_mrg {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t u : RK.BTree) :
    Spec12.Phi A (mrg t u) = Spec12.Phi A t * Spec12.Phi A u := by
  induction u with
  | leaf => rw [mrg_leaf, Phi_leaf, mul_one]
  | graft u1 u2 ih1 ih2 =>
    have e1 : Spec12.Phi A (mrg t (RK.BTree.graft u1 u2)) =
        Spec12.Phi A (mrg t u1) * Matrix.mulVec A (Spec12.Phi A u2) := by
      rw [mrg_graft, Phi_graft]
    have e2 := Phi_graft A u1 u2
    rw [e1, e2, ih1]
    exact mul_assoc _ _ _

theorem mulVec_apply' {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (v : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A v i = ∑ j : Fin s, A i j * v j := by
  first
    | rfl
    | simp [Matrix.mulVec, dotProduct]

theorem nodes_apply' {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Spec12.nodes A i = ∑ j : Fin s, A i j := by
  first
    | rfl
    | simp [Spec12.nodes]

theorem mulVec_one_nodes {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Matrix.mulVec A (1 : Fin s → ℝ) = Spec12.nodes A := by
  funext i
  rw [mulVec_apply', nodes_apply']
  apply Finset.sum_congr rfl
  intro j _
  first
    | (rw [Pi.one_apply, mul_one])
    | simp

theorem Phi_cpw {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) :
    Spec12.Phi A (cpw k) = Spec12.nodes A ^ k := by
  induction k with
  | zero => rw [cpw_zero, Phi_leaf, pow_zero]
  | succ k ih =>
    rw [cpw_succ, Phi_graft, ih, Phi_leaf, mulVec_one_nodes]
    first
      | exact (pow_succ _ _).symm
      | exact (pow_succ' _ _).symm

/-! ### Tree defects -/

theorem td_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t : RK.BTree) :
    Blueprint12.treeDefect A t =
      Spec12.Phi A t - kap t • Spec12.nodes A ^ (RK.BTree.order t - 1) := by
  first
    | (unfold Blueprint12.treeDefect
       rw [ratio_eq])
    | simp only [Blueprint12.treeDefect, ratio_eq]

theorem td_cpw {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) :
    Blueprint12.treeDefect A (cpw k) = 0 := by
  have ho : RK.BTree.order (cpw k) - 1 = k := by
    have h3 := ord_cpw k
    omega
  rw [td_eq, ho, Phi_cpw, kap_cpw, one_smul, sub_self]

theorem td_leaf {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Blueprint12.treeDefect A RK.BTree.leaf = 0 := by
  have h := td_cpw A 0
  rw [cpw_zero] at h
  exact h

theorem td_graft_leaf_cpw {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ) (hk : 1 ≤ k) :
    Blueprint12.treeDefect A (RK.BTree.graft RK.BTree.leaf (cpw (k - 1))) =
      Blueprint12.d A k := by
  have ho : RK.BTree.order (RK.BTree.graft RK.BTree.leaf (cpw (k - 1))) - 1 = k := by
    have h1 := ord_graft RK.BTree.leaf (cpw (k - 1))
    have h2 := ord_leaf
    have h3 := ord_cpw (k - 1)
    omega
  have hk1 : k - 1 + 1 = k := by omega
  rw [td_eq, ho, Phi_graft, Phi_leaf, one_mul, Phi_cpw, kap_graft_leaf, kap_cpw, ord_cpw,
    hk1, mul_one]
  first
    | (unfold Blueprint12.d
       rw [one_div])
    | simp [Blueprint12.d]

theorem d_two {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Blueprint12.d A 2 = Blueprint12.tau A := by
  first
    | (simp [Blueprint12.d, Blueprint12.tau]; done)
    | (funext i; norm_num [Blueprint12.d, Blueprint12.tau]; done)
    | (funext i; simp [Blueprint12.d, Blueprint12.tau]; ring)

theorem td_tau {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Blueprint12.treeDefect A (RK.BTree.graft RK.BTree.leaf (cpw 1)) = Blueprint12.tau A := by
  have h := td_graft_leaf_cpw A 2 (by omega)
  rw [d_two] at h
  exact h

/-! ### Membership and induction for `E` and `D` -/

theorem Phi_mem_E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (t : RK.BTree)
    (h : RK.BTree.order t ≤ j + 1) : Spec12.Phi A t ∈ Blueprint12.E A j := by
  unfold Blueprint12.E
  exact Submodule.subset_span ⟨t, h, rfl⟩

theorem td_mem_D {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (t : RK.BTree)
    (h : RK.BTree.order t ≤ j + 1) : Blueprint12.treeDefect A t ∈ Blueprint12.D A j := by
  unfold Blueprint12.D
  exact Submodule.subset_span ⟨t, h, rfl⟩

theorem E_le {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (S : Submodule ℝ (Fin s → ℝ))
    (h : ∀ t : RK.BTree, RK.BTree.order t ≤ j + 1 → Spec12.Phi A t ∈ S) :
    Blueprint12.E A j ≤ S := by
  unfold Blueprint12.E
  apply Submodule.span_le.mpr
  rintro _ ⟨t, ht, rfl⟩
  exact h t ht

theorem D_le {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (S : Submodule ℝ (Fin s → ℝ))
    (h : ∀ t : RK.BTree, RK.BTree.order t ≤ j + 1 → Blueprint12.treeDefect A t ∈ S) :
    Blueprint12.D A j ≤ S := by
  unfold Blueprint12.D
  apply Submodule.span_le.mpr
  rintro _ ⟨t, ht, rfl⟩
  exact h t ht

theorem pow_mem_E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j k : ℕ) (h : k ≤ j) :
    Spec12.nodes A ^ k ∈ Blueprint12.E A j := by
  have h1 := Phi_mem_E A j (cpw k) (by
    have h3 := ord_cpw k
    omega)
  rw [Phi_cpw] at h1
  exact h1

theorem D_le_E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) :
    Blueprint12.D A j ≤ Blueprint12.E A j := by
  apply D_le
  intro t ht
  rw [td_eq]
  exact Submodule.sub_mem _ (Phi_mem_E A j t ht)
    (Submodule.smul_mem _ _ (pow_mem_E A j (RK.BTree.order t - 1) (by omega)))

theorem E_mono {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j k : ℕ) (h : j ≤ k) :
    Blueprint12.E A j ≤ Blueprint12.E A k := by
  apply E_le
  intro t ht
  exact Phi_mem_E A k t (by omega)

theorem D_mono {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j k : ℕ) (h : j ≤ k) :
    Blueprint12.D A j ≤ Blueprint12.D A k := by
  apply D_le
  intro t ht
  exact td_mem_D A k t (by omega)

theorem d_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k j : ℕ) (hk : 1 ≤ k) (hkj : k ≤ j) :
    Blueprint12.d A k ∈ Blueprint12.D A j := by
  have h := td_mem_D A j (RK.BTree.graft RK.BTree.leaf (cpw (k - 1))) (by
    have h1 := ord_graft RK.BTree.leaf (cpw (k - 1))
    have h2 := ord_leaf
    have h3 := ord_cpw (k - 1)
    omega)
  rw [td_graft_leaf_cpw A k hk] at h
  exact h

theorem tau_mem_D2 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Blueprint12.tau A ∈ Blueprint12.D A 2 := by
  have h := td_mem_D A 2 (RK.BTree.graft RK.BTree.leaf (cpw 1)) (by
    have h1 := ord_graft RK.BTree.leaf (cpw 1)
    have h2 := ord_leaf
    have h3 := ord_cpw 1
    omega)
  rw [td_tau] at h
  exact h

/-! ### Products -/

theorem bilin_mem {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (k : ℕ)
    (S : Submodule ℝ (Fin s → ℝ)) (G : Set (Fin s → ℝ))
    (h : ∀ g ∈ G, ∀ u : RK.BTree, RK.BTree.order u ≤ k + 1 → g * Spec12.Phi A u ∈ S)
    (v w : Fin s → ℝ) (hv : v ∈ Submodule.span ℝ G) (hw : w ∈ Blueprint12.E A k) :
    v * w ∈ S := by
  have h1 : ∀ u : RK.BTree, RK.BTree.order u ≤ k + 1 →
      ∀ x ∈ Submodule.span ℝ G, x * Spec12.Phi A u ∈ S := by
    intro u hu x hx
    have hle : Submodule.span ℝ G ≤ Submodule.comap (mulL (Spec12.Phi A u)) S := by
      apply Submodule.span_le.mpr
      intro g hg
      first
        | exact h g hg u hu
        | (show mulL (Spec12.Phi A u) g ∈ S
           exact h g hg u hu)
    exact hle hx
  have hle : Blueprint12.E A k ≤ Submodule.comap (mulL v) S := by
    apply E_le
    intro u hu
    show Spec12.Phi A u * v ∈ S
    have e : Spec12.Phi A u * v = v * Spec12.Phi A u := mul_comm _ _
    rw [e]
    exact h1 u hu v hv
  have h2 : w * v ∈ S := hle hw
  have e : v * w = w * v := mul_comm _ _
  rw [e]
  exact h2

theorem E_mul_E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j k : ℕ) (v w : Fin s → ℝ)
    (hv : v ∈ Blueprint12.E A j) (hw : w ∈ Blueprint12.E A k) :
    v * w ∈ Blueprint12.E A (j + k) := by
  refine bilin_mem A k (Blueprint12.E A (j + k))
    (Spec12.Phi A '' {t : RK.BTree | RK.BTree.order t ≤ j + 1}) ?_ v w hv hw
  rintro _ ⟨t, ht, rfl⟩ u hu
  have ht' : RK.BTree.order t ≤ j + 1 := ht
  have h1 := ord_mrg t u
  rw [← Phi_mrg A t u]
  exact Phi_mem_E A (j + k) (mrg t u) (by omega)

theorem td_mul_Phi {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t u : RK.BTree) :
    Blueprint12.treeDefect A t * Spec12.Phi A u =
      Blueprint12.treeDefect A (mrg t u) -
        kap t • Blueprint12.treeDefect A (mrg (cpw (RK.BTree.order t - 1)) u) := by
  have hn := ord_pos t
  have h1 := ord_mrg t u
  have h2 := ord_mrg (cpw (RK.BTree.order t - 1)) u
  have h3 := ord_cpw (RK.BTree.order t - 1)
  have ho : RK.BTree.order (mrg (cpw (RK.BTree.order t - 1)) u) =
      RK.BTree.order (mrg t u) := by omega
  rw [td_eq A t, td_eq A (mrg t u), td_eq A (mrg (cpw (RK.BTree.order t - 1)) u), ho,
    Phi_mrg, Phi_mrg, Phi_cpw, kap_mrg, kap_mrg, kap_cpw, one_mul]
  funext i
  simp only [Pi.mul_apply, Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]
  ring

theorem D_mul_E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j k : ℕ) (v w : Fin s → ℝ)
    (hv : v ∈ Blueprint12.D A j) (hw : w ∈ Blueprint12.E A k) :
    v * w ∈ Blueprint12.D A (j + k) := by
  refine bilin_mem A k (Blueprint12.D A (j + k))
    (Blueprint12.treeDefect A '' {t : RK.BTree | RK.BTree.order t ≤ j + 1}) ?_ v w hv hw
  rintro _ ⟨t, ht, rfl⟩ u hu
  have ht' : RK.BTree.order t ≤ j + 1 := ht
  have hn := ord_pos t
  have h1 := ord_mrg t u
  have h2 := ord_mrg (cpw (RK.BTree.order t - 1)) u
  have h3 := ord_cpw (RK.BTree.order t - 1)
  rw [td_mul_Phi]
  exact Submodule.sub_mem _ (td_mem_D A (j + k) (mrg t u) (by omega))
    (Submodule.smul_mem _ _
      (td_mem_D A (j + k) (mrg (cpw (RK.BTree.order t - 1)) u) (by omega)))

/-! ### The matrix -/

theorem mulVec_E {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (v : Fin s → ℝ)
    (hv : v ∈ Blueprint12.E A j) : Matrix.mulVec A v ∈ Blueprint12.E A (j + 1) := by
  have hle : Blueprint12.E A j ≤ Submodule.comap (mvL A) (Blueprint12.E A (j + 1)) := by
    apply E_le
    intro t ht
    show Matrix.mulVec A (Spec12.Phi A t) ∈ Blueprint12.E A (j + 1)
    have e : Spec12.Phi A (RK.BTree.graft RK.BTree.leaf t) =
        Matrix.mulVec A (Spec12.Phi A t) := by
      rw [Phi_graft, Phi_leaf, one_mul]
    rw [← e]
    exact Phi_mem_E A (j + 1) (RK.BTree.graft RK.BTree.leaf t) (by
      have h1 := ord_graft RK.BTree.leaf t
      have h2 := ord_leaf
      omega)
  exact hle hv

theorem mulVec_td {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (t : RK.BTree) :
    Matrix.mulVec A (Blueprint12.treeDefect A t) =
      Blueprint12.treeDefect A (RK.BTree.graft RK.BTree.leaf t) -
        kap t • Blueprint12.d A (RK.BTree.order t) := by
  have hn := ord_pos t
  have ho : RK.BTree.order (RK.BTree.graft RK.BTree.leaf t) - 1 = RK.BTree.order t := by
    have h1 := ord_graft RK.BTree.leaf t
    have h2 := ord_leaf
    omega
  rw [td_eq A t, td_eq A (RK.BTree.graft RK.BTree.leaf t), ho, Phi_graft, Phi_leaf, one_mul,
    kap_graft_leaf]
  unfold Blueprint12.d
  rw [Matrix.mulVec_sub, Matrix.mulVec_smul]
  funext i
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, one_div]
  ring

theorem mulVec_D {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (v : Fin s → ℝ)
    (hv : v ∈ Blueprint12.D A j) : Matrix.mulVec A v ∈ Blueprint12.D A (j + 1) := by
  have hle : Blueprint12.D A j ≤ Submodule.comap (mvL A) (Blueprint12.D A (j + 1)) := by
    apply D_le
    intro t ht
    show Matrix.mulVec A (Blueprint12.treeDefect A t) ∈ Blueprint12.D A (j + 1)
    have hn := ord_pos t
    rw [mulVec_td]
    refine Submodule.sub_mem _
      (td_mem_D A (j + 1) (RK.BTree.graft RK.BTree.leaf t) ?_)
      (Submodule.smul_mem _ _ (d_mem A (RK.BTree.order t) (j + 1) hn (by omega)))
    have h1 := ord_graft RK.BTree.leaf t
    have h2 := ord_leaf
    omega
  exact hle hv

/-! ### Polynomials -/

theorem evalNodes_X_pow {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (m : ℕ) :
    Blueprint12.evalNodes A (Polynomial.X ^ m) = Spec12.nodes A ^ m := by
  funext i
  have e : Blueprint12.evalNodes A (Polynomial.X ^ m) i =
      Polynomial.eval (Spec12.nodes A i) (Polynomial.X ^ m) := rfl
  rw [e]
  simp

theorem X_pow_mem_P (m j : ℕ) (h : m ≤ j) :
    (Polynomial.X ^ m : Polynomial ℝ) ∈ Blueprint12.P j := by
  have hlt : m < j + 1 := by omega
  first
    | (unfold Blueprint12.P
       rw [Polynomial.mem_degreeLT]
       refine lt_of_le_of_lt (Polynomial.degree_X_pow_le m) ?_
       first
         | exact_mod_cast hlt
         | exact WithBot.coe_lt_coe.mpr hlt)
    | (unfold Blueprint12.P
       rw [Polynomial.degreeLT_eq_span_X_pow]
       exact Submodule.subset_span (Finset.mem_coe.mpr
         (Finset.mem_image.mpr ⟨m, Finset.mem_range.mpr hlt, rfl⟩)))

theorem P_le (j : ℕ) (S : Submodule ℝ (Polynomial ℝ))
    (h : ∀ k : ℕ, k ≤ j → (Polynomial.X ^ k : Polynomial ℝ) ∈ S) :
    Blueprint12.P j ≤ S := by
  first
    | (unfold Blueprint12.P
       rw [Polynomial.degreeLT_eq_span_X_pow]
       apply Submodule.span_le.mpr
       intro f hf
       have hf' : ∃ k : ℕ, k < j + 1 ∧ (Polynomial.X ^ k : Polynomial ℝ) = f := by
         first
           | (rcases Finset.mem_image.mp (Finset.mem_coe.mp hf) with ⟨k, hk, hkf⟩
              exact ⟨k, Finset.mem_range.mp hk, hkf⟩)
           | simpa using hf
       obtain ⟨k, hk, rfl⟩ := hf'
       exact h k (by omega))
    | (intro f hf
       have hdeg : f.degree < ((j + 1 : ℕ) : WithBot ℕ) := Polynomial.mem_degreeLT.mp hf
       have hnat : f.natDegree < j + 1 := by
         by_cases hf0 : f = 0
         · rw [hf0]
           simp
         · exact (Polynomial.natDegree_lt_iff_degree_lt hf0).mpr hdeg
       rw [Polynomial.as_sum_range' f (j + 1) hnat]
       apply Submodule.sum_mem
       intro k hk
       rw [← Polynomial.C_mul_X_pow_eq_monomial, ← Polynomial.smul_eq_C_mul]
       have hk' := Finset.mem_range.mp hk
       exact Submodule.smul_mem _ _ (h k (by omega)))

theorem smul_pow_mem_map {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j m : ℕ) (r : ℝ)
    (h : m ≤ j) :
    r • Spec12.nodes A ^ m ∈
      Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) := by
  refine Submodule.smul_mem _ r ?_
  have h1 : Blueprint12.evalNodes A (Polynomial.X ^ m) ∈
      Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) :=
    Submodule.mem_map_of_mem (X_pow_mem_P m j h)
  rw [evalNodes_X_pow] at h1
  exact h1

theorem E_eq {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) :
    Blueprint12.E A j =
      Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) ⊔ Blueprint12.D A j := by
  apply le_antisymm
  · apply E_le
    intro t ht
    have e : Spec12.Phi A t =
        kap t • Spec12.nodes A ^ (RK.BTree.order t - 1) + Blueprint12.treeDefect A t := by
      rw [td_eq]
      first
        | abel
        | simp
    rw [e]
    exact Submodule.add_mem _
      (Submodule.mem_sup_left
        (smul_pow_mem_map A j (RK.BTree.order t - 1) (kap t) (by omega)))
      (Submodule.mem_sup_right (td_mem_D A j t ht))
  · apply sup_le
    · refine Submodule.map_le_iff_le_comap.mpr ?_
      apply P_le
      intro k hk
      show Blueprint12.evalNodes A (Polynomial.X ^ k) ∈ Blueprint12.E A j
      rw [evalNodes_X_pow]
      exact pow_mem_E A j k hk
    · exact D_le_E A j

/-! ### Integrals -/

theorem integrable_eval (f : Polynomial ℝ) (a c : ℝ) :
    IntervalIntegrable (fun t : ℝ => Polynomial.eval t f) MeasureTheory.volume a c := by
  have hc : Continuous (fun t : ℝ => Polynomial.eval t f) := by
    first
      | exact Polynomial.continuous f
      | exact f.continuous
      | fun_prop
      | continuity
  exact hc.intervalIntegrable a c

theorem integ_add (f g : Polynomial ℝ) :
    Blueprint12.integ (f + g) 1 = Blueprint12.integ f 1 + Blueprint12.integ g 1 := by
  unfold Blueprint12.integ
  have e : (fun t : ℝ => Polynomial.eval t (f + g)) =
      fun t : ℝ => Polynomial.eval t f + Polynomial.eval t g := by
    funext t
    simp
  rw [e]
  exact intervalIntegral.integral_add (integrable_eval f 0 1) (integrable_eval g 0 1)

theorem integ_smul (r : ℝ) (f : Polynomial ℝ) :
    Blueprint12.integ (r • f) 1 = r * Blueprint12.integ f 1 := by
  unfold Blueprint12.integ
  have e : (fun t : ℝ => Polynomial.eval t (r • f)) =
      fun t : ℝ => r * Polynomial.eval t f := by
    funext t
    simp
  rw [e]
  first
    | exact intervalIntegral.integral_const_mul r _
    | (simp; done)

theorem integ_X_pow (k : ℕ) :
    Blueprint12.integ (Polynomial.X ^ k) 1 = ((k + 1 : ℕ) : ℝ)⁻¹ := by
  unfold Blueprint12.integ
  have e : (fun t : ℝ => Polynomial.eval t ((Polynomial.X : Polynomial ℝ) ^ k)) =
      fun t : ℝ => t ^ k := by
    funext t
    simp
  rw [e]
  first
    | (rw [integral_pow]; simp; done)
    | (rw [integral_pow, one_pow, zero_pow (by omega : k + 1 ≠ 0), sub_zero, one_div,
        Nat.cast_add, Nat.cast_one]; done)
    | (simp; done)
    | (rw [integral_pow]; push_cast; norm_num; done)

def integL : Polynomial ℝ →ₗ[ℝ] ℝ where
  toFun f := Blueprint12.integ f 1
  map_add' := by
    intro f g
    exact integ_add f g
  map_smul' := by
    intro r f
    exact integ_smul r f

/-! ### Order -/

theorem dot_Phi {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ)
    (h : Spec12.HasOrder A b p) (t : RK.BTree) (ht : RK.BTree.order t ≤ p) :
    dotProduct b (Spec12.Phi A t) = ((RK.BTree.order t : ℕ) : ℝ)⁻¹ * kap t := by
  have h1 : dotProduct b (Spec12.Phi A t) = 1 / ((RK.BTree.gamma t : ℕ) : ℝ) := h t ht
  have h2 : RK.BTree.gamma t = RK.BTree.order t * RK.BTree.gammaKids t := by
    first | rfl | simp [RK.BTree.gamma]
  unfold kap
  rw [h1, h2, Nat.cast_mul, one_div, mul_inv]

theorem dot_pow {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ)
    (h : Spec12.HasOrder A b p) (k : ℕ) (hk : k + 1 ≤ p) :
    dotProduct b (Spec12.nodes A ^ k) = ((k + 1 : ℕ) : ℝ)⁻¹ := by
  have h1 := dot_Phi A b p h (cpw k) (by
    have h3 := ord_cpw k
    omega)
  rw [Phi_cpw, ord_cpw, kap_cpw, mul_one] at h1
  exact h1

theorem dot_sub_smul {s : ℕ} (b x y : Fin s → ℝ) (r : ℝ) :
    dotProduct b (x - r • y) = dotProduct b x - r * dotProduct b y := by
  first
    | (rw [dotProduct_sub, dotProduct_smul, smul_eq_mul]; done)
    | exact ((dotL b).map_sub x (r • y)).trans (by rw [(dotL b).map_smul r y]; rfl)
    | (simp [dotProduct, mul_sub, Finset.sum_sub_distrib, Finset.mul_sum, mul_left_comm]; done)

theorem dot_td {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ)
    (h : Spec12.HasOrder A b p) (t : RK.BTree) (ht : RK.BTree.order t ≤ p) :
    dotProduct b (Blueprint12.treeDefect A t) = 0 := by
  have hn := ord_pos t
  have h1 := dot_Phi A b p h t ht
  have h2 := dot_pow A b p h (RK.BTree.order t - 1) (by omega)
  have hk : RK.BTree.order t - 1 + 1 = RK.BTree.order t := by omega
  rw [hk] at h2
  rw [td_eq, dot_sub_smul, h1, h2]
  ring

theorem dot_D {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p j : ℕ)
    (h : Spec12.HasOrder A b p) (hj : j + 1 ≤ p) (v : Fin s → ℝ)
    (hv : v ∈ Blueprint12.D A j) : dotProduct b v = 0 := by
  have hle : Blueprint12.D A j ≤ LinearMap.ker (dotL b) := by
    apply D_le
    intro t ht
    rw [LinearMap.mem_ker]
    exact dot_td A b p h t (by omega)
  have h1 := hle hv
  rw [LinearMap.mem_ker] at h1
  exact h1

theorem quad {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p j : ℕ)
    (h : Spec12.HasOrder A b p) (hj : j + 1 ≤ p) (f : Polynomial ℝ)
    (hf : f ∈ Blueprint12.P j) :
    dotProduct b (Blueprint12.evalNodes A f) = Blueprint12.integ f 1 := by
  have hle : Blueprint12.P j ≤
      LinearMap.ker ((dotL b).comp (Blueprint12.evalNodes A) - integL) := by
    apply P_le
    intro k hk
    rw [LinearMap.mem_ker, LinearMap.sub_apply, sub_eq_zero]
    show dotProduct b (Blueprint12.evalNodes A (Polynomial.X ^ k)) =
      Blueprint12.integ (Polynomial.X ^ k) 1
    rw [evalNodes_X_pow, integ_X_pow]
    exact dot_pow A b p h k (by omega)
  have h1 := hle hf
  rw [LinearMap.mem_ker, LinearMap.sub_apply, sub_eq_zero] at h1
  exact h1

/-! ### Stages 1 and 2 -/

theorem fin_le {s : ℕ} (i j : Fin s) (h : (i : ℕ) ≤ (j : ℕ)) : i ≤ j := by
  first
    | exact Fin.le_def.mpr h
    | exact h
    | omega

theorem row_zero {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A) (i : Fin s)
    (hi : (i : ℕ) = 0) (j : Fin s) : A i j = 0 := by
  have hij : i ≤ j := fin_le i j (by omega)
  exact hA i j hij

theorem nodes_row0 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i : Fin s) (hi : (i : ℕ) = 0) : Spec12.nodes A i = 0 := by
  rw [nodes_apply']
  apply Finset.sum_eq_zero
  intro j _
  exact row_zero A hA i hi j

theorem mulVec_row0 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i : Fin s) (hi : (i : ℕ) = 0) (v : Fin s → ℝ) : Matrix.mulVec A v i = 0 := by
  rw [mulVec_apply']
  apply Finset.sum_eq_zero
  intro j _
  rw [row_zero A hA i hi j, zero_mul]

theorem Phi_stage0 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i : Fin s) (hi : (i : ℕ) = 0) (t : RK.BTree) (ht : 2 ≤ RK.BTree.order t) :
    Spec12.Phi A t i = 0 := by
  cases t with
  | leaf =>
    exfalso
    have h1 := ord_leaf
    omega
  | graft a c =>
    rw [Phi_graft, Pi.mul_apply, mulVec_row0 A hA i hi, mul_zero]

theorem td_stage0 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i : Fin s) (hi : (i : ℕ) = 0) (t : RK.BTree) : Blueprint12.treeDefect A t i = 0 := by
  by_cases h1 : 2 ≤ RK.BTree.order t
  · have hP := Phi_stage0 A hA i hi t h1
    have hc := nodes_row0 A hA i hi
    have hz : RK.BTree.order t - 1 ≠ 0 := by omega
    have hzp : (0 : ℝ) ^ (RK.BTree.order t - 1) = 0 := zero_pow hz
    rw [td_eq]
    simp only [Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]
    rw [hP, hc, hzp]
    simp
  · have ht : t = RK.BTree.leaf := ord_le_one t (by omega)
    rw [ht]
    exact congrFun (td_leaf A) i

theorem D_stage0 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i : Fin s) (hi : (i : ℕ) = 0) (j : ℕ) (v : Fin s → ℝ) (hv : v ∈ Blueprint12.D A j) :
    v i = 0 := by
  have hle : Blueprint12.D A j ≤ LinearMap.ker (evL i) := by
    apply D_le
    intro t ht
    rw [LinearMap.mem_ker]
    exact td_stage0 A hA i hi t
  have h1 := hle hv
  rw [LinearMap.mem_ker] at h1
  exact h1

theorem tau_stage1 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hA : Spec12.Explicit A)
    (i : Fin s) (hi : (i : ℕ) = 1) :
    Blueprint12.tau A i = -((Spec12.nodes A i) ^ 2 / 2) := by
  have hsum : Matrix.mulVec A (Spec12.nodes A) i = 0 := by
    rw [mulVec_apply']
    apply Finset.sum_eq_zero
    intro j _
    by_cases hj : (j : ℕ) = 0
    · rw [nodes_row0 A hA j hj, mul_zero]
    · have hij : i ≤ j := fin_le i j (by omega)
      rw [hA i j hij, zero_mul]
  unfold Blueprint12.tau
  simp only [Pi.sub_apply, Pi.smul_apply, Pi.pow_apply, smul_eq_mul]
  rw [hsum]
  ring

/-! ### The small defect spaces -/

theorem D_zero {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Blueprint12.D A 0 = ⊥ := by
  refine le_antisymm ?_ bot_le
  apply D_le
  intro t ht
  have e : t = RK.BTree.leaf := ord_le_one t (by omega)
  rw [e, td_leaf]
  exact Submodule.zero_mem _

theorem D_one {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Blueprint12.D A 1 = ⊥ := by
  refine le_antisymm ?_ bot_le
  apply D_le
  intro t ht
  rcases ord_le_two t (by omega) with e | e
  · rw [e, td_cpw]
    exact Submodule.zero_mem _
  · rw [e, td_cpw]
    exact Submodule.zero_mem _

theorem D_two {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Blueprint12.D A 2 = Submodule.span ℝ ({Blueprint12.tau A} : Set (Fin s → ℝ)) := by
  apply le_antisymm
  · apply D_le
    intro t ht
    rcases ord_le_three t (by omega) with e | e | e | e
    · rw [e, td_cpw]
      exact Submodule.zero_mem _
    · rw [e, td_cpw]
      exact Submodule.zero_mem _
    · rw [e, td_cpw]
      exact Submodule.zero_mem _
    · rw [e, td_tau]
      exact Submodule.subset_span (Set.mem_singleton _)
  · apply Submodule.span_le.mpr
    intro x hx
    have hx' : x = Blueprint12.tau A := by
      first
        | exact hx
        | exact Set.mem_singleton_iff.mp hx
    rw [hx']
    exact tau_mem_D2 A

end

theorem main : Blueprint12.C2_3 := by
  unfold Blueprint12.C2_3
  intro s A
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro hA i hi
    exact ⟨Phi_leaf_apply A i, fun t ht => Phi_stage0 A hA i hi t ht,
      fun j v hv => D_stage0 A hA i hi j v hv⟩
  · exact ⟨fun j k v w hv hw => E_mul_E A j k v w hv hw,
      fun j v hv => mulVec_E A j v hv,
      fun j k v w hv hw => D_mul_E A j k v w hv hw,
      fun j v hv => mulVec_D A j v hv,
      fun j => E_eq A j⟩
  · intro b p j h hj
    exact ⟨fun v hv => dot_D A b p j h hj v hv, fun f hf => quad A b p j h hj f hf⟩
  · exact ⟨D_zero A, D_one A, D_two A, fun hA i hi => tau_stage1 A hA i hi⟩
  · exact ⟨fun j k h => E_mono A j k h, fun j k h => D_mono A j k h,
      fun j k h => pow_mem_E A j k h,
      fun k hk => d_mem A k k (by omega) (le_refl k),
      fun j => D_le_E A j⟩
-- END of the proposed text

end T12_2_3
