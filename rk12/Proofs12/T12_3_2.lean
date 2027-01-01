/-
Task T12-3.2 (track 12): consequences of quadrature
Claim: Blueprint12.C3_2   using T12-2.3, T12-3.1
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3
import Blueprint12.Sec2

set_option autoImplicit false

namespace T12_3_2

-- BEGIN of the proposed text
theorem mem_P_iff (k : ℕ) (f : Polynomial ℝ) :
    f ∈ Blueprint12.P k ↔ f.natDegree ≤ k := by
  unfold Blueprint12.P
  rw [Polynomial.mem_degreeLT]
  by_cases hf : f = 0
  · subst hf
    have h1 : (0 : Polynomial ℝ).degree < ((k + 1 : ℕ) : WithBot ℕ) := by
      first
        | (rw [Polynomial.degree_zero]; exact WithBot.bot_lt_coe _)
        | (rw [Polynomial.degree_lt_iff_coeff_zero]; intro m _; simp)
        | simp
    have h2 : (0 : Polynomial ℝ).natDegree ≤ k := by simp
    exact ⟨fun _ => h2, fun _ => h1⟩
  · constructor
    · intro h
      have h' := (Polynomial.natDegree_lt_iff_degree_lt hf).mpr h
      omega
    · intro h
      exact (Polynomial.natDegree_lt_iff_degree_lt hf).mp (by omega)

theorem exists_ne_zero (g : Polynomial ℝ) (hg : g ≠ 0) :
    ∃ c ∈ Set.Icc (0:ℝ) 1, Polynomial.eval c g ≠ 0 := by
  by_contra hcon
  push_neg at hcon
  apply hg
  apply Polynomial.eq_zero_of_infinite_isRoot
  have hinf : (Set.Icc (0:ℝ) 1).Infinite := by
    first
      | exact Set.Icc_infinite zero_lt_one
      | exact (Set.Ioo_infinite zero_lt_one).mono Set.Ioo_subset_Icc_self
  refine hinf.mono ?_
  intro x hx
  show Polynomial.IsRoot g x
  exact hcon x hx

theorem pos_int (F : ℝ → ℝ) (h1 : ContinuousOn F (Set.Icc (0:ℝ) 1))
    (h2 : ∀ x ∈ Set.Ioc (0:ℝ) 1, 0 ≤ F x) (h3 : ∃ c ∈ Set.Icc (0:ℝ) 1, 0 < F c) :
    0 < intervalIntegral F 0 1 MeasureTheory.volume := by
  first
    | exact intervalIntegral.integral_pos zero_lt_one h1 h2 h3
    | (have h := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
          (f := fun _ => (0:ℝ)) (g := F) zero_lt_one continuousOn_const h1 h2 h3
       simpa using h)

theorem integ_sq_pos (g : Polynomial ℝ) (hg : g ≠ 0) :
    0 < Blueprint12.integ (g * g) 1 := by
  obtain ⟨c, hc, hgc⟩ := exists_ne_zero g hg
  have h1 : ContinuousOn (fun t : ℝ => Polynomial.eval t (g * g)) (Set.Icc (0:ℝ) 1) := by
    first
      | exact (Polynomial.continuous (g * g)).continuousOn
      | exact Polynomial.continuousOn _
      | fun_prop
  have h2 : ∀ x ∈ Set.Ioc (0:ℝ) 1, 0 ≤ (fun t : ℝ => Polynomial.eval t (g * g)) x := by
    intro x _
    show 0 ≤ Polynomial.eval x (g * g)
    rw [Polynomial.eval_mul]
    exact mul_self_nonneg _
  have h3 : ∃ c ∈ Set.Icc (0:ℝ) 1, 0 < (fun t : ℝ => Polynomial.eval t (g * g)) c := by
    refine ⟨c, hc, ?_⟩
    show 0 < Polynomial.eval c (g * g)
    rw [Polynomial.eval_mul]
    exact mul_self_pos.mpr hgc
  have key := pos_int (fun t : ℝ => Polynomial.eval t (g * g)) h1 h2 h3
  exact key

theorem orth {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (hDE : ∀ (j k : ℕ) (v w : Fin s → ℝ), v ∈ Blueprint12.D A j → w ∈ Blueprint12.E A k →
      v * w ∈ Blueprint12.D A (j + k))
    (hEd : ∀ j : ℕ, Blueprint12.E A j =
      Submodule.map (Blueprint12.evalNodes A) (Blueprint12.P j) ⊔ Blueprint12.D A j)
    (hmono : ∀ j k : ℕ, j ≤ k → Blueprint12.D A j ≤ Blueprint12.D A k)
    (hD8 : ∀ v : Fin s → ℝ, v ∈ Blueprint12.D A 8 → dotProduct b v = 0)
    (hQ8 : ∀ f : Polynomial ℝ, f ∈ Blueprint12.P 8 →
      dotProduct b (Blueprint12.evalNodes A f) = Blueprint12.integ f 1)
    (j k : ℕ) (hjk : j + k ≤ 8) (f g : Polynomial ℝ) (hf : f ∈ Blueprint12.P j)
    (hfD : Blueprint12.evalNodes A f ∈ Blueprint12.D A j) (hg : g ∈ Blueprint12.P k) :
    Blueprint12.integ (f * g) 1 = 0 := by
  have hgE : Blueprint12.evalNodes A g ∈ Blueprint12.E A k := by
    rw [hEd k]
    exact Submodule.mem_sup_left (Submodule.mem_map_of_mem hg)
  have h1 : Blueprint12.evalNodes A f * Blueprint12.evalNodes A g ∈ Blueprint12.D A 8 :=
    hmono (j + k) 8 hjk (hDE j k _ _ hfD hgE)
  have h2 : Blueprint12.evalNodes A (f * g) =
      Blueprint12.evalNodes A f * Blueprint12.evalNodes A g := by
    funext i
    show Polynomial.eval (Spec12.nodes A i) (f * g) =
      Polynomial.eval (Spec12.nodes A i) f * Polynomial.eval (Spec12.nodes A i) g
    exact Polynomial.eval_mul
  have h3 : f * g ∈ Blueprint12.P 8 := by
    have hf' := (mem_P_iff j f).mp hf
    have hg' := (mem_P_iff k g).mp hg
    have hm : (f * g).natDegree ≤ f.natDegree + g.natDegree := Polynomial.natDegree_mul_le
    exact (mem_P_iff 8 (f * g)).mpr (by omega)
  have h4 : dotProduct b (Blueprint12.evalNodes A (f * g)) = 0 := by
    rw [h2]
    exact hD8 _ h1
  exact (hQ8 (f * g) h3).symm.trans h4

theorem prodF_ne_zero (F : Finset ℝ) :
    (∏ x ∈ F, ((Polynomial.X : Polynomial ℝ) - Polynomial.C x)) ≠ 0 := by
  first
    | exact Finset.prod_ne_zero_iff.mpr (fun x _ => Polynomial.X_sub_C_ne_zero x)
    | exact (Polynomial.monic_prod_of_monic F _ (fun x _ => Polynomial.monic_X_sub_C x)).ne_zero

theorem prodF_natDegree (F : Finset ℝ) :
    (∏ x ∈ F, ((Polynomial.X : Polynomial ℝ) - Polynomial.C x)).natDegree ≤ F.card := by
  calc (∏ x ∈ F, ((Polynomial.X : Polynomial ℝ) - Polynomial.C x)).natDegree
      ≤ ∑ x ∈ F, ((Polynomial.X : Polynomial ℝ) - Polynomial.C x).natDegree :=
        Polynomial.natDegree_prod_le F _
    _ = F.card := by simp

theorem weighted_nodes_aux {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (hQ8 : ∀ f : Polynomial ℝ, f ∈ Blueprint12.P 8 →
      dotProduct b (Blueprint12.evalNodes A f) = Blueprint12.integ f 1)
    (F : Finset ℝ) (hF : ∀ i : Fin s, b i ≠ 0 → Spec12.nodes A i ∈ F) : 5 ≤ F.card := by
  by_contra hcard
  have hcard' : F.card ≤ 4 := by omega
  obtain ⟨g, hgdef⟩ : ∃ g : Polynomial ℝ,
      g = ∏ x ∈ F, ((Polynomial.X : Polynomial ℝ) - Polynomial.C x) := ⟨_, rfl⟩
  have hg0 : g ≠ 0 := by
    rw [hgdef]
    exact prodF_ne_zero F
  have hgdeg : g.natDegree ≤ F.card := by
    rw [hgdef]
    exact prodF_natDegree F
  have hroot : ∀ i : Fin s, b i ≠ 0 → Polynomial.eval (Spec12.nodes A i) g = 0 := by
    intro i hbi
    rw [hgdef, Polynomial.eval_prod]
    apply Finset.prod_eq_zero (hF i hbi)
    simp
  have hP : g * g ∈ Blueprint12.P 8 := by
    have hm : (g * g).natDegree ≤ g.natDegree + g.natDegree := Polynomial.natDegree_mul_le
    exact (mem_P_iff 8 (g * g)).mpr (by omega)
  have hpos := integ_sq_pos g hg0
  have hzero : dotProduct b (Blueprint12.evalNodes A (g * g)) = 0 := by
    show (∑ i : Fin s, b i * Blueprint12.evalNodes A (g * g) i) = 0
    apply Finset.sum_eq_zero
    intro i _
    by_cases hbi : b i = 0
    · rw [hbi, zero_mul]
    · have h1 : Blueprint12.evalNodes A (g * g) i = 0 := by
        show Polynomial.eval (Spec12.nodes A i) (g * g) = 0
        rw [Polynomial.eval_mul, hroot i hbi, mul_zero]
      rw [h1, mul_zero]
  rw [hQ8 _ hP] at hzero
  linarith

theorem pos_stages {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ)
    (hord : Spec12.HasOrder A b 9) : 0 < s := by
  by_contra h0
  have hs0 : s = 0 := by omega
  subst hs0
  have h1 := hord RK.BTree.leaf (by first | decide | simp [RK.BTree.order])
  first
    | (simp [Spec12.Phi, RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids] at h1; done)
    | (norm_num [Spec12.Phi, RK.BTree.gamma, RK.BTree.order, RK.BTree.gammaKids] at h1; done)

theorem node_zero {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (hexp : Spec12.Explicit A)
    (hs : 0 < s) : Spec12.nodes A ⟨0, hs⟩ = 0 := by
  show ∑ j : Fin s, A ⟨0, hs⟩ j = 0
  apply Finset.sum_eq_zero
  intro j _
  apply hexp
  first
    | exact Fin.le_def.mpr (Nat.zero_le _)
    | exact Nat.zero_le _
    | simp [Fin.le_def]

theorem part_b (f : Polynomial ℝ) (horth : Blueprint12.integ (f * f) 1 = 0) : f = 0 := by
  by_contra hf0
  have hpos := integ_sq_pos f hf0
  linarith

theorem part_c (f : Polynomial ℝ) (hf : f ∈ Blueprint12.P 5)
    (h0 : Polynomial.eval 0 f = 0)
    (horth : ∀ g : Polynomial ℝ, g ∈ Blueprint12.P 3 → Blueprint12.integ (f * g) 1 = 0)
    (h31b : ∀ h : Polynomial ℝ, h ∈ Blueprint12.P 4 →
      (∀ f : Polynomial ℝ, f ∈ Blueprint12.P 3 →
        Blueprint12.integ ((Polynomial.X : Polynomial ℝ) * h * f) 1 = 0) →
      ∃ r : ℝ, h = Polynomial.C r * Blueprint12.R) :
    ∃ r : ℝ, f = Polynomial.C r * ((Polynomial.X : Polynomial ℝ) * Blueprint12.R) := by
  have hdvd : (Polynomial.X : Polynomial ℝ) ∣ f := by
    rw [Polynomial.X_dvd_iff, Polynomial.coeff_zero_eq_eval_zero]
    exact h0
  obtain ⟨h, rfl⟩ := hdvd
  have hh : h ∈ Blueprint12.P 4 := by
    have hf' := (mem_P_iff 5 _).mp hf
    refine (mem_P_iff 4 h).mpr ?_
    by_cases hz : h = 0
    · rw [hz]
      simp
    · have hd : ((Polynomial.X : Polynomial ℝ) * h).natDegree = h.natDegree + 1 := by
        first
          | exact Polynomial.natDegree_X_mul hz
          | (rw [Polynomial.natDegree_mul Polynomial.X_ne_zero hz, Polynomial.natDegree_X]; ring)
      omega
  obtain ⟨r, hr⟩ := h31b h hh horth
  refine ⟨r, ?_⟩
  rw [hr]
  ring

theorem main : Blueprint12.C2_3 → Blueprint12.C3_1 → Blueprint12.C3_2 := by
  intro h23 h31
  unfold Blueprint12.C2_3 at h23
  unfold Blueprint12.C3_1 at h31
  unfold Blueprint12.C3_2
  intro s A b hexp hord
  obtain ⟨ha, ⟨_, _, hDE, _, hEd⟩, hc, _, ⟨_, hmono, _, _, _⟩⟩ := h23 s A
  obtain ⟨hD8, hQ8⟩ := hc b 9 8 hord (by norm_num)
  obtain ⟨_, h31b, _, _⟩ := h31
  have horth := orth A b hDE hEd hmono hD8 hQ8
  have hfin : (Spec12.nodes A '' {i : Fin s | b i ≠ 0}).Finite :=
    (Set.toFinite {i : Fin s | b i ≠ 0}).image (Spec12.nodes A)
  have hA : 5 ≤ (Spec12.nodes A '' {i : Fin s | b i ≠ 0}).ncard := by
    have hcard : (Spec12.nodes A '' {i : Fin s | b i ≠ 0}).ncard = hfin.toFinset.card := by
      first
        | exact Set.ncard_eq_toFinset_card _ hfin
        | (rw [← Set.ncard_coe_finset hfin.toFinset, Set.Finite.coe_toFinset])
        | (rw [← Set.ncard_coe_Finset hfin.toFinset, Set.Finite.coe_toFinset])
    rw [hcard]
    apply weighted_nodes_aux A b hQ8
    intro i hbi
    rw [Set.Finite.mem_toFinset]
    exact ⟨i, hbi, rfl⟩
  refine ⟨hA, ?_, ?_, ?_⟩
  · intro j f hj hf hfD
    apply part_b f
    exact horth j j (by omega) f f hf hfD hf
  · intro f hf hfD
    have hs : 0 < s := pos_stages A b hord
    have hnode : Spec12.nodes A ⟨0, hs⟩ = 0 := node_zero A hexp hs
    have h1 : Blueprint12.evalNodes A f ⟨0, hs⟩ = 0 :=
      (ha hexp ⟨0, hs⟩ rfl).2.2 5 _ hfD
    have h0 : Polynomial.eval (Spec12.nodes A ⟨0, hs⟩) f = 0 := h1
    rw [hnode] at h0
    exact part_c f hf h0 (fun g hg => horth 5 3 (by norm_num) f g hf hfD hg) h31b
  · show 5 ≤ (Set.range (Spec12.nodes A)).ncard
    exact le_trans hA
      (Set.ncard_le_ncard (Set.image_subset_range _ _) (Set.finite_range _))
-- END of the proposed text

end T12_3_2
