/-
Task T12-3.3 (track 12): the count: dim E_j = dim D_j + (j + 1) - pi_j
Claim: Blueprint12.C3_3   using T12-2.3, T12-3.2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_3_3

-- BEGIN of the proposed text
theorem finrank_P (j : ℕ) : Module.finrank ℝ ↥(Blueprint12.P j) = j + 1 := by
  show Module.finrank ℝ ↥(Polynomial.degreeLT ℝ (j + 1)) = j + 1
  first
    | exact (LinearEquiv.finrank_eq (Polynomial.degreeLTEquiv ℝ (j + 1))).trans (by simp)
    | exact (LinearEquiv.finrank_eq (Polynomial.degreeLTEquiv ℝ (j + 1))).trans
        (Module.finrank_fin_fun ℝ)
    | exact Polynomial.finrank_degreeLT_n (j + 1)
    | simp

theorem finDimP (j : ℕ) : Module.Finite ℝ ↥(Blueprint12.P j) := by
  first
    | exact Module.Finite.equiv (Polynomial.degreeLTEquiv ℝ (j + 1)).symm
    | exact Module.finite_of_finrank_pos
        (lt_of_lt_of_eq (Nat.succ_pos j) (finrank_P j).symm)
    | (unfold Blueprint12.P; infer_instance)

theorem finrank_comap_subtype_of_le {M : Type*} [AddCommGroup M] [Module ℝ M]
    (p q : Submodule ℝ M) (hqp : q ≤ p) :
    Module.finrank ℝ ↥(Submodule.comap p.subtype q) = Module.finrank ℝ ↥q := by
  first
    | exact LinearEquiv.finrank_eq (Submodule.comapSubtypeEquivOfLe hqp)
    | exact LinearEquiv.finrank_eq
        ({ toFun := fun x => ⟨x.1.1, x.2⟩
           invFun := fun y => ⟨⟨y.1, hqp y.2⟩, y.2⟩
           map_add' := fun _ _ => rfl
           map_smul' := fun _ _ => rfl
           left_inv := fun _ => rfl
           right_inv := fun _ => rfl } :
          ↥(Submodule.comap p.subtype q) ≃ₗ[ℝ] ↥q)
    | (have h1 := Submodule.finrank_map_subtype_eq p (Submodule.comap p.subtype q)
       rw [Submodule.map_comap_subtype, inf_eq_right.mpr hqp] at h1
       exact h1.symm)

theorem count_aux {W V : Type*} [AddCommGroup W] [Module ℝ W] [AddCommGroup V] [Module ℝ V]
    [Module.Finite ℝ W] [Module.Finite ℝ V] (f : W →ₗ[ℝ] V) (D : Submodule ℝ V) :
    Module.finrank ℝ ↥(LinearMap.range f ⊔ D) + Module.finrank ℝ ↥(Submodule.comap f D) =
      Module.finrank ℝ ↥D + Module.finrank ℝ W := by
  have hle : LinearMap.ker f ≤ Submodule.comap f D := by
    intro x hx
    have hx' : f x = 0 := LinearMap.mem_ker.mp hx
    show f x ∈ D
    rw [hx']
    exact D.zero_mem
  have h1 : Module.finrank ℝ ↥(LinearMap.range f ⊔ D) +
      Module.finrank ℝ ↥(LinearMap.range f ⊓ D) =
      Module.finrank ℝ ↥(LinearMap.range f) + Module.finrank ℝ ↥D :=
    Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range f) D
  have h2 : Module.finrank ℝ ↥(LinearMap.range f) + Module.finrank ℝ ↥(LinearMap.ker f) =
      Module.finrank ℝ W :=
    LinearMap.finrank_range_add_finrank_ker f
  have h3 : Module.finrank ℝ ↥(LinearMap.range (f.comp (Submodule.comap f D).subtype)) +
      Module.finrank ℝ ↥(LinearMap.ker (f.comp (Submodule.comap f D).subtype)) =
      Module.finrank ℝ ↥(Submodule.comap f D) :=
    LinearMap.finrank_range_add_finrank_ker (f.comp (Submodule.comap f D).subtype)
  have h4 : LinearMap.range (f.comp (Submodule.comap f D).subtype) = LinearMap.range f ⊓ D := by
    first
      | rw [LinearMap.range_comp, Submodule.range_subtype, Submodule.map_comap_eq]
      | (apply le_antisymm
         · rintro y ⟨x, rfl⟩
           exact ⟨⟨x.1, rfl⟩, x.2⟩
         · rintro y ⟨⟨x, rfl⟩, hy⟩
           exact ⟨⟨x, hy⟩, rfl⟩)
  have e4 : Module.finrank ℝ ↥(LinearMap.range (f.comp (Submodule.comap f D).subtype)) =
      Module.finrank ℝ ↥(LinearMap.range f ⊓ D) := by
    rw [h4]
  have hker : LinearMap.ker (f.comp (Submodule.comap f D).subtype) =
      Submodule.comap (Submodule.comap f D).subtype (LinearMap.ker f) := by
    first
      | exact LinearMap.ker_comp _ _
      | rfl
      | (ext x; simp)
  have h5 : Module.finrank ℝ ↥(LinearMap.ker (f.comp (Submodule.comap f D).subtype)) =
      Module.finrank ℝ ↥(LinearMap.ker f) := by
    rw [hker]
    exact finrank_comap_subtype_of_le (Submodule.comap f D) (LinearMap.ker f) hle
  omega

theorem count_aux3 {M V : Type*} [AddCommGroup M] [Module ℝ M] [AddCommGroup V] [Module ℝ V]
    [Module.Finite ℝ V] (g : M →ₗ[ℝ] V) (Pspace : Submodule ℝ M) (Dspace : Submodule ℝ V)
    [Module.Finite ℝ ↥Pspace] :
    Module.finrank ℝ ↥(Submodule.map g Pspace ⊔ Dspace) +
        Module.finrank ℝ ↥(Pspace ⊓ Submodule.comap g Dspace) =
      Module.finrank ℝ ↥Dspace + Module.finrank ℝ ↥Pspace := by
  have h : Module.finrank ℝ ↥(LinearMap.range (g.comp Pspace.subtype) ⊔ Dspace) +
      Module.finrank ℝ ↥(Submodule.comap (g.comp Pspace.subtype) Dspace) =
      Module.finrank ℝ ↥Dspace + Module.finrank ℝ ↥Pspace :=
    count_aux (g.comp Pspace.subtype) Dspace
  have hr : LinearMap.range (g.comp Pspace.subtype) = Submodule.map g Pspace := by
    rw [LinearMap.range_comp, Submodule.range_subtype]
  have hc : Submodule.comap (g.comp Pspace.subtype) Dspace =
      Submodule.comap Pspace.subtype (Pspace ⊓ Submodule.comap g Dspace) := by
    ext x
    first
      | exact ⟨fun hx =>
            (Submodule.mem_inf.mpr ⟨x.2, hx⟩ : (x : M) ∈ Pspace ⊓ Submodule.comap g Dspace),
          fun hx =>
            (Submodule.mem_inf.mp (hx : (x : M) ∈ Pspace ⊓ Submodule.comap g Dspace)).2⟩
      | simp
      | exact ⟨fun hx => ⟨x.2, hx⟩, fun hx => hx.2⟩
  have hk : Module.finrank ℝ
      ↥(Submodule.comap Pspace.subtype (Pspace ⊓ Submodule.comap g Dspace)) =
      Module.finrank ℝ ↥(Pspace ⊓ Submodule.comap g Dspace) :=
    finrank_comap_subtype_of_le Pspace (Pspace ⊓ Submodule.comap g Dspace) inf_le_left
  have e1 : Module.finrank ℝ ↥(LinearMap.range (g.comp Pspace.subtype) ⊔ Dspace) =
      Module.finrank ℝ ↥(Submodule.map g Pspace ⊔ Dspace) := by
    rw [hr]
  have e2 : Module.finrank ℝ ↥(Submodule.comap (g.comp Pspace.subtype) Dspace) =
      Module.finrank ℝ ↥(Pspace ⊓ Submodule.comap g Dspace) := by
    rw [hc]
    exact hk
  omega

theorem part1 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ)
    (hE : Blueprint12.E A j =
      Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) ⊔ Blueprint12.D A j) :
    Module.finrank ℝ ↥(Blueprint12.E A j) + Module.finrank ℝ ↥(Blueprint12.Q A j) =
      Module.finrank ℝ ↥(Blueprint12.D A j) + (j + 1) := by
  haveI : Module.Finite ℝ ↥(Blueprint12.P j) := finDimP j
  have h : Module.finrank ℝ
        ↥(Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) ⊔ Blueprint12.D A j) +
      Module.finrank ℝ
        ↥(Blueprint12.P j ⊓ Submodule.comap (Blueprint12.evalNodes A) (Blueprint12.D A j)) =
      Module.finrank ℝ ↥(Blueprint12.D A j) + Module.finrank ℝ ↥(Blueprint12.P j) :=
    count_aux3 (Blueprint12.evalNodes A) (Blueprint12.P j) (Blueprint12.D A j)
  have hP : Module.finrank ℝ ↥(Blueprint12.P j) = j + 1 := finrank_P j
  have hEq : Module.finrank ℝ ↥(Blueprint12.E A j) =
      Module.finrank ℝ
        ↥(Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) ⊔ Blueprint12.D A j) := by
    rw [hE]
  have hQ : Module.finrank ℝ ↥(Blueprint12.Q A j) =
      Module.finrank ℝ
        ↥(Blueprint12.P j ⊓ Submodule.comap (Blueprint12.evalNodes A) (Blueprint12.D A j)) :=
    rfl
  omega

theorem mem_Q {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (j : ℕ) (f : Polynomial ℝ)
    (hf : f ∈ Blueprint12.Q A j) :
    f ∈ Blueprint12.P j ∧ Blueprint12.evalNodes A f ∈ Blueprint12.D A j := by
  have hf' : f ∈ Blueprint12.P j ⊓
      Submodule.comap (Blueprint12.evalNodes A) (Blueprint12.D A j) := hf
  have h := Submodule.mem_inf.mp hf'
  first
    | exact ⟨h.1, h.2⟩
    | exact ⟨h.1, Submodule.mem_comap.mp h.2⟩

theorem finrank_span_single_le (v : Polynomial ℝ) :
    Module.finrank ℝ ↥(Submodule.span ℝ ({v} : Set (Polynomial ℝ))) ≤ 1 := by
  by_cases hv : v = 0
  · subst hv
    first
      | simp
      | (rw [Submodule.span_zero_singleton, finrank_bot]; exact Nat.zero_le 1)
      | exact (finrank_span_le_card ({0} : Set (Polynomial ℝ))).trans (by simp)
  · first
      | exact le_of_eq (finrank_span_singleton hv)
      | exact (finrank_span_le_card ({v} : Set (Polynomial ℝ))).trans (by simp)

theorem finrank_le_one_of_le_span (S : Submodule ℝ (Polynomial ℝ)) (v : Polynomial ℝ)
    (h : S ≤ Submodule.span ℝ ({v} : Set (Polynomial ℝ))) : Module.finrank ℝ ↥S ≤ 1 := by
  have h1 : Module.finrank ℝ ↥(Submodule.span ℝ ({v} : Set (Polynomial ℝ))) ≤ 1 :=
    finrank_span_single_le v
  haveI : Module.Finite ℝ ↥(Submodule.span ℝ ({v} : Set (Polynomial ℝ))) := by
    first
      | infer_instance
      | exact Module.Finite.span_singleton ℝ v
      | exact Module.Finite.span_of_finite ℝ (Set.finite_singleton v)
  have h2 : Module.finrank ℝ ↥S ≤
      Module.finrank ℝ ↥(Submodule.span ℝ ({v} : Set (Polynomial ℝ))) := by
    first
      | exact Submodule.finrank_mono h
      | exact LinearMap.finrank_le_finrank_of_injective (Submodule.inclusion_injective h)
      | exact (finrank_comap_subtype_of_le _ S h).symm.le.trans (Submodule.finrank_le _)
  exact le_trans h2 h1

theorem main : Blueprint12.C2_3 → Blueprint12.C3_2 → Blueprint12.C3_3 := by
  intro hC2 hC3
  unfold Blueprint12.C3_3
  unfold Blueprint12.C2_3 at hC2
  unfold Blueprint12.C3_2 at hC3
  intro s A hexp
  have hE : ∀ j : ℕ, Blueprint12.E A j =
      Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) ⊔ Blueprint12.D A j :=
    (hC2 s A).2.1.2.2.2.2
  refine ⟨?_, ?_⟩
  · intro j
    exact part1 A j (hE j)
  · intro b hord
    obtain ⟨_, hb, hc, _⟩ := hC3 s A b hexp hord
    have hQ5 : Blueprint12.Q A 5 ≤
        Submodule.span ℝ ({Polynomial.X * Blueprint12.R} : Set (Polynomial ℝ)) := by
      intro f hf
      obtain ⟨hf1, hf2⟩ := mem_Q A 5 f hf
      obtain ⟨r, hr⟩ := hc f hf1 hf2
      rw [Submodule.mem_span_singleton]
      refine ⟨r, ?_⟩
      first
        | rw [hr, Polynomial.smul_eq_C_mul]
        | rw [hr, Polynomial.C_mul']
        | (rw [hr]; exact (Polynomial.C_mul' r _).symm)
        | (rw [hr]; simp [Polynomial.smul_eq_C_mul])
    refine ⟨?_, hQ5, finrank_le_one_of_le_span _ _ hQ5⟩
    intro j hj
    have hbot : Blueprint12.Q A j = ⊥ := by
      rw [Submodule.eq_bot_iff]
      intro f hf
      obtain ⟨hf1, hf2⟩ := mem_Q A j f hf
      exact hb j f hj hf1 hf2
    rw [hbot]
    first
      | simp
      | exact finrank_bot _ _
-- END of the proposed text

end T12_3_3
