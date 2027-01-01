/-
Task T12-3.5 (track 12): the defect spaces grow strictly
Claim: Blueprint12.C3_5   using T12-3.4, T12-2.3
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_3_5

-- BEGIN of the proposed text
theorem mem_of_eq_aux {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) {x y : Fin s → ℝ}
    (h : x = y) (hy : y ∈ V) : x ∈ V := by
  rw [h]; exact hy

theorem mem_of_sub_eq_aux {s : ℕ} {V W : Submodule ℝ (Fin s → ℝ)} (h : V = W)
    {x : Fin s → ℝ} (hx : x ∈ W) : x ∈ V := by
  rw [h]; exact hx

theorem mul_poly_mem_aux {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ)
    (hc : ∀ v : Fin s → ℝ, v ∈ V → v * c ∈ V) (f : Polynomial ℝ) :
    ∀ v : Fin s → ℝ, v ∈ V → (v * fun i : Fin s => Polynomial.eval (c i) f) ∈ V := by
  refine Polynomial.induction_on f ?_ ?_ ?_
  · intro a v hv
    have h : (v * fun i : Fin s => Polynomial.eval (c i) (Polynomial.C a)) = a • v := by
      funext i
      first
        | (show v i * Polynomial.eval (c i) (Polynomial.C a) = a * v i
           rw [Polynomial.eval_C]
           ring)
        | (simp [mul_comm])
    exact mem_of_eq_aux V h (V.smul_mem a hv)
  · intro p q hp hq v hv
    have h : (v * fun i : Fin s => Polynomial.eval (c i) (p + q)) =
        (v * fun i : Fin s => Polynomial.eval (c i) p) +
          (v * fun i : Fin s => Polynomial.eval (c i) q) := by
      funext i
      first
        | (show v i * Polynomial.eval (c i) (p + q) =
             v i * Polynomial.eval (c i) p + v i * Polynomial.eval (c i) q
           rw [Polynomial.eval_add]
           ring)
        | (simp [mul_add])
    exact mem_of_eq_aux V h (V.add_mem (hp v hv) (hq v hv))
  · intro n a ih v hv
    have h : (v * fun i : Fin s =>
          Polynomial.eval (c i) (Polynomial.C a * Polynomial.X ^ (n + 1))) =
        ((v * c) * fun i : Fin s =>
          Polynomial.eval (c i) (Polynomial.C a * Polynomial.X ^ n)) := by
      funext i
      first
        | (show v i * Polynomial.eval (c i) (Polynomial.C a * Polynomial.X ^ (n + 1)) =
             (v i * c i) * Polynomial.eval (c i) (Polynomial.C a * Polynomial.X ^ n)
           simp only [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow,
             Polynomial.eval_X]
           ring)
        | (simp [pow_succ]; ring)
    exact mem_of_eq_aux V h (ih (v * c) (hc v hv))

noncomputable def gmap_aux {s : ℕ} (c : Fin s → ℝ) : Polynomial ℝ →ₗ[ℝ] (Fin s → ℝ) where
  toFun f := fun i => c i * Polynomial.eval (c i) f
  map_add' := by
    intro f g
    funext i
    first
      | (show c i * Polynomial.eval (c i) (f + g) =
           c i * Polynomial.eval (c i) f + c i * Polynomial.eval (c i) g
         rw [Polynomial.eval_add, mul_add])
      | (simp [mul_add])
  map_smul' := by
    intro r f
    funext i
    first
      | (show c i * Polynomial.eval (c i) (r • f) = r * (c i * Polynomial.eval (c i) f)
         rw [Polynomial.eval_smul, smul_eq_mul]
         ring)
      | (simp [mul_left_comm])
      | (simp; ring)

theorem poly_zero_of_roots_aux (f : Polynomial ℝ) (F : Finset ℝ)
    (hf : f ∈ Polynomial.degreeLT ℝ F.card)
    (h0 : ∀ x : ℝ, x ∈ F → Polynomial.eval x f = 0) : f = 0 := by
  have hdeg := Polynomial.mem_degreeLT.1 hf
  by_contra hne
  have hsub : F ⊆ f.roots.toFinset := by
    intro x hx
    rw [Multiset.mem_toFinset, Polynomial.mem_roots hne]
    exact h0 x hx
  have h1 : F.card ≤ f.roots.toFinset.card := Finset.card_le_card hsub
  have h2 : f.roots.toFinset.card ≤ Multiset.card f.roots := Multiset.toFinset_card_le _
  have h3 : Multiset.card f.roots ≤ f.natDegree := Polynomial.card_roots' f
  have h5 : f.natDegree < F.card := by
    first
      | exact (Polynomial.natDegree_lt_iff_degree_lt hne).2 hdeg
      | (rw [Polynomial.degree_eq_natDegree hne] at hdeg; exact_mod_cast hdeg)
  omega

theorem finrank_degreeLT_aux (n : ℕ) :
    Module.finrank ℝ (Polynomial.degreeLT ℝ n) = n := by
  first
    | exact Polynomial.finrank_degreeLT_n n
    | (rw [LinearEquiv.finrank_eq (Polynomial.degreeLTEquiv ℝ n)]; simp)
    | (have h := LinearEquiv.finrank_eq (Polynomial.degreeLTEquiv ℝ n); rw [h]; exact Module.finrank_fin_fun ℝ)
    | (have h := LinearEquiv.finrank_eq (Polynomial.degreeLTEquiv ℝ n); simpa using h)

theorem card_le_finrank_aux {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (c : Fin s → ℝ)
    (hcV : c ∈ V) (hc : ∀ v : Fin s → ℝ, v ∈ V → v * c ∈ V) :
    (Set.range c \ ({0} : Set ℝ)).ncard ≤ Module.finrank ℝ V := by
  have hS : (Set.range c \ ({0} : Set ℝ)).Finite := by
    first
      | exact (Set.finite_range c).subset (fun x hx => hx.1)
      | exact Set.toFinite _
  have hF : ∃ F : Finset ℝ, (∀ x : ℝ, x ∈ F → (∃ i : Fin s, c i = x) ∧ x ≠ 0) ∧
      (Set.range c \ ({0} : Set ℝ)).ncard = F.card := by
    refine ⟨hS.toFinset, ?_, ?_⟩
    · intro x hx
      have hx' : x ∈ Set.range c \ ({0} : Set ℝ) := by
        first
          | exact Set.Finite.mem_toFinset.1 hx
          | exact (Set.Finite.mem_toFinset hS).1 hx
          | simpa using hx
      have hx2 : x ∈ Set.range c ∧ x ∉ ({0} : Set ℝ) := hx'
      exact ⟨hx2.1, fun h => hx2.2 (Set.mem_singleton_iff.2 h)⟩
    · first
        | exact Set.ncard_eq_toFinset_card _ hS
        | (rw [← Set.ncard_coe_finset hS.toFinset]; simp)
        | (rw [← Set.ncard_coe_Finset hS.toFinset]; simp)
        | simp [Set.ncard_eq_toFinset_card _ hS]
  obtain ⟨F, hFmem, hFcard⟩ := hF
  have hmem : ∀ f : Polynomial ℝ, gmap_aux c f ∈ V := by
    intro f
    have h : gmap_aux c f = c * fun i : Fin s => Polynomial.eval (c i) f := by
      funext i
      rfl
    exact mem_of_eq_aux V h (mul_poly_mem_aux V c hc f c hcV)
  have hker : ∀ f : Polynomial ℝ, f ∈ Polynomial.degreeLT ℝ F.card →
      gmap_aux c f = 0 → f = 0 := by
    intro f hf h0
    apply poly_zero_of_roots_aux f F hf
    intro x hx
    obtain ⟨⟨i, hi⟩, hxne⟩ := hFmem x hx
    have h1 : c i * Polynomial.eval (c i) f = 0 := congrFun h0 i
    rw [hi] at h1
    rcases mul_eq_zero.1 h1 with h2 | h2
    · exact absurd h2 hxne
    · exact h2
  have hφ : ∃ φ : (Polynomial.degreeLT ℝ F.card) →ₗ[ℝ] V, Function.Injective φ := by
    refine ⟨LinearMap.codRestrict V
      ((gmap_aux c).comp (Polynomial.degreeLT ℝ F.card).subtype)
      (fun f => hmem f.1), ?_⟩
    intro x y hxy
    have h1 : gmap_aux c x.1 = gmap_aux c y.1 := by
      first
        | exact congrArg Subtype.val hxy
        | (have h := congrArg Subtype.val hxy; simpa using h)
    have h2 : gmap_aux c (x.1 - y.1) = 0 := by
      first
        | (rw [map_sub, h1, sub_self])
        | (simp [map_sub, h1])
    have h3 : x.1 - y.1 = 0 := hker _ (Submodule.sub_mem _ x.2 y.2) h2
    exact Subtype.ext (sub_eq_zero.1 h3)
  obtain ⟨φ, hinj⟩ := hφ
  have hle : Module.finrank ℝ (Polynomial.degreeLT ℝ F.card) ≤ Module.finrank ℝ V := by
    first
      | exact LinearMap.finrank_le_finrank_of_injective hinj
      | (have h1 := LinearMap.finrank_range_of_inj hinj; have h2 := Submodule.finrank_le (LinearMap.range φ); omega)
  have he : Module.finrank ℝ (Polynomial.degreeLT ℝ F.card) = F.card :=
    finrank_degreeLT_aux F.card
  exact le_trans (le_of_eq hFcard) (le_trans (le_of_eq he.symm) hle)

theorem phi_two_aux {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    Spec12.Phi A (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) = Spec12.nodes A := by
  funext i
  simp [Spec12.Phi, Spec12.nodes, Matrix.mulVec, dotProduct]

theorem dot_nodes_aux {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ) (p : ℕ)
    (hord : Spec12.HasOrder A b p) (hp : 2 ≤ p) :
    dotProduct b (Spec12.nodes A) = 1 / 2 := by
  have ho : (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf).order = 2 := by
    first | rfl | decide | simp [RK.BTree.order]
  have hg : (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf).gamma = 2 := by
    first | rfl | decide | simp [RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids]
  have h := hord (RK.BTree.graft RK.BTree.leaf RK.BTree.leaf) (by rw [ho]; exact hp)
  rw [phi_two_aux A, hg] at h
  have h' : dotProduct b (Spec12.nodes A) = 1 / ((2 : ℕ) : ℝ) := h
  rw [h']
  norm_num

theorem finrank_strict_aux {s : ℕ} {V W : Submodule ℝ (Fin s → ℝ)} (hle : V ≤ W)
    (hne : V ≠ W) : Module.finrank ℝ V + 1 ≤ Module.finrank ℝ W := by
  have hlt : V < W := lt_of_le_of_ne hle hne
  first
    | (have h := Submodule.finrank_lt_finrank_of_lt hlt; omega)
    | (by_contra hcon; apply hne; apply Submodule.eq_of_le_of_finrank_le hle; omega)
    | (by_contra hcon; apply hne; apply FiniteDimensional.eq_of_le_of_finrank_le hle; omega)

theorem finrank_pos_of_mem_aux {s : ℕ} (V : Submodule ℝ (Fin s → ℝ)) (v : Fin s → ℝ)
    (hv : v ∈ V) (hne : v ≠ 0) : 1 ≤ Module.finrank ℝ V := by
  first
    | (have h : 0 < Module.finrank ℝ V := Module.finrank_pos_iff_exists_ne_zero.2 ⟨⟨v, hv⟩, fun h => hne (congrArg Subtype.val h)⟩; omega)
    | (have h1 : Submodule.span ℝ ({v} : Set (Fin s → ℝ)) ≤ V := Submodule.span_le.2 (Set.singleton_subset_iff.2 hv); have h2 : Module.finrank ℝ (Submodule.span ℝ ({v} : Set (Fin s → ℝ))) ≤ Module.finrank ℝ V := Submodule.finrank_mono h1; have h3 : Module.finrank ℝ (Submodule.span ℝ ({v} : Set (Fin s → ℝ))) = 1 := finrank_span_singleton hne; omega)
    | (by_contra hcon; have h0 : Module.finrank ℝ V = 0 := (by omega); have hbot : V = ⊥ := Submodule.finrank_eq_zero.1 h0; rw [hbot] at hv; exact hne ((Submodule.mem_bot ℝ).1 hv))
    | (by_contra hcon; have h0 : Module.finrank ℝ V = 0 := (by omega); have hz := (Module.finrank_zero_iff_forall_zero.1 h0) ⟨v, hv⟩; exact hne (congrArg Subtype.val hz))
    | (by_contra hcon; have h0 : Module.finrank ℝ V = 0 := (by omega); have hz := (finrank_zero_iff_forall_zero.1 h0) ⟨v, hv⟩; exact hne (congrArg Subtype.val hz))

theorem main : Blueprint12.C3_4 → Blueprint12.C2_3 → Blueprint12.C3_5 := by
  intro h34 h23
  unfold Blueprint12.C3_5
  intro s A hexp
  obtain ⟨_, hB, hC, hd, hadd⟩ := h23 s A
  obtain ⟨_, _, hDE, _, _⟩ := hB
  obtain ⟨_, _, hD2, htau2⟩ := hd
  obtain ⟨_, hmonoD, hpowE, _, _⟩ := hadd
  have hcE : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    have h := hpowE 1 1 (le_refl 1)
    have e : Spec12.nodes A ^ 1 = Spec12.nodes A := by
      first
        | exact pow_one _
        | (funext i; simp)
    exact mem_of_eq_aux _ e.symm h
  have hmulc : ∀ j : ℕ, Blueprint12.D A j = Blueprint12.D A (j + 1) →
      ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A j →
        v * Spec12.nodes A ∈ Blueprint12.D A j := by
    intro j heq v hv
    exact mem_of_sub_eq_aux heq (hDE j 1 v (Spec12.nodes A) hv hcE)
  have parta : ∀ j : ℕ, 2 ≤ j → Blueprint12.D A j = Blueprint12.D A (j + 1) →
      (Set.range (Spec12.nodes A) \ ({0} : Set ℝ)).ncard ≤
        Module.finrank ℝ (Blueprint12.D A j) := by
    intro j hj heq
    exact card_le_finrank_aux (Blueprint12.D A j) (Spec12.nodes A)
      (h34 s A hexp j hj heq) (hmulc j heq)
  have partb : ∀ (b : Fin s → ℝ) (p j : ℕ), Spec12.HasOrder A b p → 2 ≤ j → j + 1 ≤ p →
      Blueprint12.D A j ≠ Blueprint12.D A (j + 1) := by
    intro b p j hord hj hjp heq
    have hc : Spec12.nodes A ∈ Blueprint12.D A j := h34 s A hexp j hj heq
    have h0 : dotProduct b (Spec12.nodes A) = 0 :=
      (hC b p j hord hjp).1 (Spec12.nodes A) hc
    have h12 : dotProduct b (Spec12.nodes A) = 1 / 2 :=
      dot_nodes_aux A b p hord (by omega)
    rw [h12] at h0
    norm_num at h0
  have partc : ∀ b : Fin s → ℝ, Spec12.HasOrder A b 9 → Blueprint12.SecondNodeNe A →
      (∀ j : ℕ, 2 ≤ j → j ≤ 9 → j ≤ Module.finrank ℝ (Blueprint12.D A j) + 1) ∧
      (Module.finrank ℝ (Blueprint12.D A 4) = 3 →
        Module.finrank ℝ (Blueprint12.D A 2) = 1 ∧
        Module.finrank ℝ (Blueprint12.D A 3) = 2 ∧
        4 ≤ Module.finrank ℝ (Blueprint12.D A 5)) := by
    intro b hord hc2
    have hc2' : ∃ i : Fin s, (i : ℕ) = 1 ∧ Spec12.nodes A i ≠ 0 := hc2
    obtain ⟨i, hi1, hine⟩ := hc2'
    have htau_ne : Blueprint12.tau A ≠ 0 := by
      intro h0
      have h1 : Blueprint12.tau A i = -((Spec12.nodes A i) ^ 2 / 2) := htau2 hexp i hi1
      have h1' : Blueprint12.tau A i = 0 := congrFun h0 i
      have h2 : Spec12.nodes A i ^ 2 = 0 := by linarith
      have h3 : Spec12.nodes A i = 0 := by
        first
          | exact (pow_eq_zero_iff two_ne_zero).1 h2
          | simpa using h2
      exact hine h3
    have htau_mem : Blueprint12.tau A ∈ Blueprint12.D A 2 :=
      mem_of_sub_eq_aux hD2 (Submodule.subset_span (Set.mem_singleton _))
    have hpos : 1 ≤ Module.finrank ℝ (Blueprint12.D A 2) :=
      finrank_pos_of_mem_aux (Blueprint12.D A 2) (Blueprint12.tau A) htau_mem htau_ne
    have hstep : ∀ j k : ℕ, 2 ≤ j → k = j + 1 → k ≤ 9 →
        Module.finrank ℝ (Blueprint12.D A j) + 1 ≤
          Module.finrank ℝ (Blueprint12.D A k) := by
      intro j k hj hk hk9
      subst hk
      exact finrank_strict_aux (hmonoD j (j + 1) (by omega)) (partb b 9 j hord hj hk9)
    have s23 := hstep 2 3 (by norm_num) (by norm_num) (by norm_num)
    have s34 := hstep 3 4 (by norm_num) (by norm_num) (by norm_num)
    have s45 := hstep 4 5 (by norm_num) (by norm_num) (by norm_num)
    have s56 := hstep 5 6 (by norm_num) (by norm_num) (by norm_num)
    have s67 := hstep 6 7 (by norm_num) (by norm_num) (by norm_num)
    have s78 := hstep 7 8 (by norm_num) (by norm_num) (by norm_num)
    have s89 := hstep 8 9 (by norm_num) (by norm_num) (by norm_num)
    refine ⟨?_, ?_⟩
    · intro j hj hj9
      have hcases : j = 2 ∨ j = 3 ∨ j = 4 ∨ j = 5 ∨ j = 6 ∨ j = 7 ∨ j = 8 ∨ j = 9 := by
        omega
      rcases hcases with h | h | h | h | h | h | h | h <;> subst h <;> omega
    · intro h4
      refine ⟨?_, ?_, ?_⟩ <;> omega
  exact ⟨parta, partb, partc⟩
-- END of the proposed text

end T12_3_5
