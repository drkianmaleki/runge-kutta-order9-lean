/-
Task T12-5.6 (track 12): case (L1)
Claim: Blueprint12.C5_6   using T12-2.3, T12-3.2
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec5
import Blueprint12.Sec2
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_5_6

-- BEGIN of the proposed text
set_option maxHeartbeats 1000000

noncomputable def vanishAt {s : ℕ} (i : Fin s) : Submodule ℝ (Fin s → ℝ) where
  carrier := {x : Fin s → ℝ | x i = 0}
  add_mem' := by
    intro x y hx hy
    have h1 : x i = 0 := hx
    have h2 : y i = 0 := hy
    show (x + y) i = 0
    rw [Pi.add_apply, h1, h2, add_zero]
  zero_mem' := by
    show (0 : Fin s → ℝ) i = 0
    rfl
  smul_mem' := by
    intro r x hx
    have h1 : x i = 0 := hx
    show (r • x) i = 0
    rw [Pi.smul_apply, h1, smul_zero]

theorem mem_vanishAt {s : ℕ} (i : Fin s) (x : Fin s → ℝ) : x ∈ vanishAt i ↔ x i = 0 :=
  Iff.rfl

theorem mulVec_apply' {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (v : Fin s → ℝ) (i : Fin s) :
    Matrix.mulVec A v i = ∑ j : Fin s, A i j * v j := by
  first
    | rfl
    | (simp [Matrix.mulVec, dotProduct]; done)

theorem tau_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.tau A i =
      (∑ j : Fin s, A i j * Spec12.nodes A j) - 1 / 2 * Spec12.nodes A i ^ 2 := by
  first
    | (simp [Blueprint12.tau, Matrix.mulVec, dotProduct]; done)
    | rfl
    | (norm_num [Blueprint12.tau, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.tau, Matrix.mulVec, dotProduct]; ring)

theorem d3_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 3 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) - 1 / 3 * Spec12.nodes A i ^ 3 := by
  first
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | rfl
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem d4_apply {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) :
    Blueprint12.d A 4 i =
      (∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) - 1 / 4 * Spec12.nodes A i ^ 4 := by
  first
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | rfl
    | (norm_num [Blueprint12.d, Matrix.mulVec, dotProduct]; done)
    | (simp [Blueprint12.d, Matrix.mulVec, dotProduct]; ring)

theorem sum_lin {s : ℕ} (a b u : Fin s → ℝ) (κ δ γ : ℝ)
    (h : ∀ j : Fin s, κ * (a j - δ * b j) = γ * u j) :
    κ * ((∑ j : Fin s, a j) - δ * (∑ j : Fin s, b j)) = γ * (∑ j : Fin s, u j) := by
  have h1 : (∑ j : Fin s, κ * (a j - δ * b j)) = (∑ j : Fin s, γ * u j) :=
    Finset.sum_congr rfl (fun j _ => h j)
  have h2 : κ * ((∑ j : Fin s, a j) - δ * (∑ j : Fin s, b j)) =
      (∑ j : Fin s, κ * (a j - δ * b j)) := by
    first
      | (rw [Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.mul_sum]; done)
      | (simp only [Finset.mul_sum, Finset.sum_sub_distrib, mul_sub]; done)
      | (simp [Finset.mul_sum, Finset.sum_sub_distrib, mul_sub]; done)
  have h3 : (∑ j : Fin s, γ * u j) = γ * (∑ j : Fin s, u j) := by
    first
      | exact (Finset.mul_sum _ _ _).symm
      | (rw [← Finset.mul_sum]; done)
      | (simp [Finset.mul_sum]; done)
  exact h2.trans (h1.trans h3)

theorem step {s : ℕ} (a c t : Fin s → ℝ) (x γ δ κ : ℝ) (hκ : κ ≠ 0)
    (hF : ∀ j : Fin s, a j = 0 ∨ (c j = 0 ∧ t j = 0) ∨ (c j = γ ∧ t j = κ) ∨ c j = δ)
    (h1 : (∑ j : Fin s, a j * c j) = 1 / 2 * x ^ 2)
    (h2 : (∑ j : Fin s, a j * c j ^ 2) = 1 / 3 * x ^ 3)
    (h3 : (∑ j : Fin s, a j * c j ^ 3) = 1 / 4 * x ^ 4)
    (hU : (∑ j : Fin s, a j * (t j * (c j - δ))) = 0) : x = 0 := by
  have P2 : ∀ j : Fin s,
      κ * (a j * c j ^ 2 - δ * (a j * c j)) = γ * (a j * (t j * (c j - δ))) := by
    intro j
    rcases hF j with h | ⟨hc, ht⟩ | ⟨hc, ht⟩ | hc
    · rw [h]; ring
    · rw [hc, ht]; ring
    · rw [hc, ht]; ring
    · rw [hc]; ring
  have P3 : ∀ j : Fin s,
      κ * (a j * c j ^ 3 - δ * (a j * c j ^ 2)) = γ ^ 2 * (a j * (t j * (c j - δ))) := by
    intro j
    rcases hF j with h | ⟨hc, ht⟩ | ⟨hc, ht⟩ | hc
    · rw [h]; ring
    · rw [hc, ht]; ring
    · rw [hc, ht]; ring
    · rw [hc]; ring
  have e2 : κ * ((∑ j : Fin s, a j * c j ^ 2) - δ * (∑ j : Fin s, a j * c j)) =
      γ * (∑ j : Fin s, a j * (t j * (c j - δ))) :=
    sum_lin (fun j => a j * c j ^ 2) (fun j => a j * c j)
      (fun j => a j * (t j * (c j - δ))) κ δ γ P2
  have e3 : κ * ((∑ j : Fin s, a j * c j ^ 3) - δ * (∑ j : Fin s, a j * c j ^ 2)) =
      γ ^ 2 * (∑ j : Fin s, a j * (t j * (c j - δ))) :=
    sum_lin (fun j => a j * c j ^ 3) (fun j => a j * c j ^ 2)
      (fun j => a j * (t j * (c j - δ))) κ δ (γ ^ 2) P3
  have f2 : κ * (1 / 3 * x ^ 3 - δ * (1 / 2 * x ^ 2)) = 0 := by
    linear_combination e2 - κ * h2 + κ * δ * h1 + γ * hU
  have f3 : κ * (1 / 4 * x ^ 4 - δ * (1 / 3 * x ^ 3)) = 0 := by
    linear_combination e3 - κ * h3 + κ * δ * h2 + γ ^ 2 * hU
  have g2 : 1 / 3 * x ^ 3 - δ * (1 / 2 * x ^ 2) = 0 := by
    rcases mul_eq_zero.mp f2 with h | h
    · exact absurd h hκ
    · exact h
  have g3 : 1 / 4 * x ^ 4 - δ * (1 / 3 * x ^ 3) = 0 := by
    rcases mul_eq_zero.mp f3 with h | h
    · exact absurd h hκ
    · exact h
  by_contra hx
  have k2 : x ^ 2 * (2 * x - 3 * δ) = 0 := by linear_combination 6 * g2
  have k2' : 2 * x - 3 * δ = 0 := by
    rcases mul_eq_zero.mp k2 with h | h
    · exact absurd h (pow_ne_zero 2 hx)
    · exact h
  have k4 : x ^ 4 = 0 := by linear_combination 36 * g3 - 4 * x ^ 3 * k2'
  exact pow_ne_zero 4 hx k4

theorem li_three {s : ℕ} (v1 v2 v3 : Fin s → ℝ) (i0 i1 k1 : Fin s) (p r e : ℝ)
    (h10 : v1 i0 ≠ 0) (h20 : v2 i0 = 0)
    (h11 : v1 i1 = 0) (h21 : v2 i1 = p * e) (h31 : v3 i1 = p * p)
    (h1k : v1 k1 = 0) (h2k : v2 k1 = r * e) (h3k : v3 k1 = r * r)
    (hp : p ≠ 0) (hr : r ≠ 0) (hpr : p ≠ r) (he : e ≠ 0) :
    LinearIndependent ℝ (![v1, v2, v3] : Fin 3 → Fin s → ℝ) := by
  rw [Fintype.linearIndependent_iff]
  intro g hg
  have hsum : g 0 • v1 + g 1 • v2 + g 2 • v3 = 0 := by
    rw [Fin.sum_univ_three] at hg
    first
      | exact hg
      | simpa using hg
  have e0 : g 0 * v1 i0 + g 1 * v2 i0 + g 2 * v3 i0 = 0 := by
    have h := congrFun hsum i0
    first
      | exact h
      | simpa using h
  have e1 : g 0 * v1 i1 + g 1 * v2 i1 + g 2 * v3 i1 = 0 := by
    have h := congrFun hsum i1
    first
      | exact h
      | simpa using h
  have ek : g 0 * v1 k1 + g 1 * v2 k1 + g 2 * v3 k1 = 0 := by
    have h := congrFun hsum k1
    first
      | exact h
      | simpa using h
  have a1 : g 1 * e + g 2 * p = 0 := by
    have h : p * (g 1 * e + g 2 * p) = 0 := by
      linear_combination e1 - g 0 * h11 - g 1 * h21 - g 2 * h31
    rcases mul_eq_zero.mp h with h' | h'
    · exact absurd h' hp
    · exact h'
  have ak : g 1 * e + g 2 * r = 0 := by
    have h : r * (g 1 * e + g 2 * r) = 0 := by
      linear_combination ek - g 0 * h1k - g 1 * h2k - g 2 * h3k
    rcases mul_eq_zero.mp h with h' | h'
    · exact absurd h' hr
    · exact h'
  have hg2 : g 2 = 0 := by
    have h : g 2 * (p - r) = 0 := by linear_combination a1 - ak
    rcases mul_eq_zero.mp h with h' | h'
    · exact h'
    · exact absurd (sub_eq_zero.mp h') hpr
  have hg1 : g 1 = 0 := by
    have h : g 1 * e = 0 := by linear_combination a1 - p * hg2
    rcases mul_eq_zero.mp h with h' | h'
    · exact h'
    · exact absurd h' he
  have hg0 : g 0 = 0 := by
    have h : g 0 * v1 i0 = 0 := by
      linear_combination e0 - g 1 * h20 - v3 i0 * hg2
    rcases mul_eq_zero.mp h with h' | h'
    · exact h'
    · exact absurd h' h10
  intro k
  fin_cases k
  · first
      | exact hg0
      | simpa using hg0
  · first
      | exact hg1
      | simpa using hg1
  · first
      | exact hg2
      | simpa using hg2

theorem vanish_of_three {s : ℕ} (V : Submodule ℝ (Fin s → ℝ))
    (hV : Module.finrank ℝ V = 3)
    (v : Fin 3 → Fin s → ℝ) (hv : ∀ k : Fin 3, v k ∈ V) (hli : LinearIndependent ℝ v)
    (i : Fin s) (hz : ∀ k : Fin 3, v k i = 0) : ∀ x ∈ V, x i = 0 := by
  have hle : Submodule.span ℝ (Set.range v) ≤ V := by
    apply Submodule.span_le.mpr
    rintro _ ⟨k, rfl⟩
    exact hv k
  have hfr : Module.finrank ℝ (Submodule.span ℝ (Set.range v)) = 3 := by
    have h := finrank_span_eq_card hli
    first
      | (rw [Fintype.card_fin] at h; exact h)
      | simpa using h
  have hEq : Submodule.span ℝ (Set.range v) = V := by
    first
      | exact Submodule.eq_of_le_of_finrank_eq hle (hfr.trans hV.symm)
      | exact FiniteDimensional.eq_of_le_of_finrank_eq hle (hfr.trans hV.symm)
      | exact Submodule.eq_of_le_of_finrank_le hle (le_of_eq (hV.trans hfr.symm))
  have hsp : Submodule.span ℝ (Set.range v) ≤ vanishAt i := by
    apply Submodule.span_le.mpr
    rintro _ ⟨k, rfl⟩
    exact (mem_vanishAt i (v k)).mpr (hz k)
  intro x hx
  have hx' : x ∈ Submodule.span ℝ (Set.range v) := by
    rw [hEq]
    exact hx
  exact (mem_vanishAt i x).mp (hsp hx')

theorem vanish_abstract {s : ℕ} (V : Submodule ℝ (Fin s → ℝ))
    (hV : Module.finrank ℝ V = 3)
    (c t u w tt : Fin s → ℝ) (i0 i1 k1 : Fin s)
    (eu : ∀ j : Fin s, u j = t j * (c j - c i1))
    (ew : ∀ j : Fin s, w j = t j * (c j - c i0))
    (ett : ∀ j : Fin s, tt j = t j * t j)
    (hu : u ∈ V) (hw : w ∈ V) (htt : tt ∈ V)
    (h0 : t i0 ≠ 0) (h1 : t i1 ≠ 0) (hk : t k1 ≠ 0)
    (hck : c k1 = c i1) (hne : t k1 ≠ t i1) (hgd : c i0 ≠ c i1) :
    ∀ i : Fin s, t i = 0 → ∀ x ∈ V, x i = 0 := by
  have a10 : u i0 ≠ 0 := by
    rw [eu]
    exact mul_ne_zero h0 (sub_ne_zero.mpr hgd)
  have a20 : w i0 = 0 := by rw [ew, sub_self, mul_zero]
  have a11 : u i1 = 0 := by rw [eu, sub_self, mul_zero]
  have a21 : w i1 = t i1 * (c i1 - c i0) := ew i1
  have a31 : tt i1 = t i1 * t i1 := ett i1
  have a1k : u k1 = 0 := by rw [eu, hck, sub_self, mul_zero]
  have a2k : w k1 = t k1 * (c i1 - c i0) := by rw [ew, hck]
  have a3k : tt k1 = t k1 * t k1 := ett k1
  have hli : LinearIndependent ℝ (![u, w, tt] : Fin 3 → Fin s → ℝ) :=
    li_three u w tt i0 i1 k1 (t i1) (t k1) (c i1 - c i0)
      a10 a20 a11 a21 a31 a1k a2k a3k h1 hk
      (fun h => hne h.symm) (sub_ne_zero.mpr (fun h => hgd h.symm))
  have hmem : ∀ k : Fin 3, (![u, w, tt] : Fin 3 → Fin s → ℝ) k ∈ V := by
    intro k
    fin_cases k
    · first
        | exact hu
        | simpa using hu
    · first
        | exact hw
        | simpa using hw
    · first
        | exact htt
        | simpa using htt
  intro i hti
  have z1 : u i = 0 := by rw [eu, hti, zero_mul]
  have z2 : w i = 0 := by rw [ew, hti, zero_mul]
  have z3 : tt i = 0 := by rw [ett, hti, zero_mul]
  have hz : ∀ k : Fin 3, (![u, w, tt] : Fin 3 → Fin s → ℝ) k i = 0 := by
    intro k
    fin_cases k
    · first
        | exact z1
        | simpa using z1
    · first
        | exact z2
        | simpa using z2
    · first
        | exact z3
        | simpa using z3
  exact vanish_of_three V hV _ hmem hli i hz

theorem two_values (S : Set ℝ) (hS : S.ncard = 2) (γ δ : ℝ) (hγ : γ ∈ S) (hδ : δ ∈ S)
    (hne : γ ≠ δ) : ∀ x ∈ S, x = γ ∨ x = δ := by
  have hfin : S.Finite := by
    first
      | exact Set.finite_of_ncard_ne_zero (by omega)
      | exact Set.finite_of_ncard_pos (by omega)
  have hsub : ({γ, δ} : Set ℝ) ⊆ S := by
    intro x hx
    rw [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
    rcases hx with h | h
    · rw [h]; exact hγ
    · rw [h]; exact hδ
  have hcard : ({γ, δ} : Set ℝ).ncard = 2 := Set.ncard_pair hne
  have hSet : ({γ, δ} : Set ℝ) = S :=
    Set.eq_of_subset_of_ncard_le hsub (by omega) hfin
  intro x hx
  have hx' : x ∈ ({γ, δ} : Set ℝ) := by
    rw [hSet]
    exact hx
  rw [Set.mem_insert_iff, Set.mem_singleton_iff] at hx'
  exact hx'

theorem ncard_le_three (S : Set ℝ) (γ δ : ℝ)
    (h : ∀ x ∈ S, x = 0 ∨ x = γ ∨ x = δ) : S.ncard ≤ 3 := by
  have hsub : S ⊆ ({0, γ, δ} : Set ℝ) := by
    intro x hx
    first
      | (rw [Set.mem_insert_iff, Set.mem_insert_iff, Set.mem_singleton_iff]; exact h x hx)
      | (simpa using h x hx)
  have hfin : ({0, γ, δ} : Set ℝ).Finite := by
    first
      | exact Set.toFinite _
      | simp
  have h4 : S.ncard ≤ ({0, γ, δ} : Set ℝ).ncard := Set.ncard_le_ncard hsub hfin
  have h1 : ({0, γ, δ} : Set ℝ).ncard ≤ ({γ, δ} : Set ℝ).ncard + 1 :=
    Set.ncard_insert_le 0 {γ, δ}
  have h2 : ({γ, δ} : Set ℝ).ncard ≤ ({δ} : Set ℝ).ncard + 1 :=
    Set.ncard_insert_le γ {δ}
  have h3 : ({δ} : Set ℝ).ncard = 1 := Set.ncard_singleton δ
  omega

theorem facts (h23 : Blueprint12.C2_3) {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    (∀ δ : ℝ, (fun j : Fin s => Blueprint12.tau A j * (Spec12.nodes A j - δ))
        ∈ Blueprint12.D A 4) ∧
    ((fun j : Fin s => Blueprint12.tau A j * Blueprint12.tau A j) ∈ Blueprint12.D A 4) ∧
    (∀ δ : ℝ, Matrix.mulVec A
        (fun j : Fin s => Blueprint12.tau A j * (Spec12.nodes A j - δ))
        ∈ Blueprint12.D A 4) ∧
    Blueprint12.d A 3 ∈ Blueprint12.D A 4 ∧ Blueprint12.d A 4 ∈ Blueprint12.D A 4 := by
  obtain ⟨_, ⟨_, _, hDE, hAD, _⟩, _, ⟨_, _, hD2, _⟩, _, hDmono, hpow, hd, hDsubE⟩ :=
    h23 s A
  have htau : Blueprint12.tau A ∈ Blueprint12.D A 2 := by
    rw [hD2]
    exact Submodule.mem_span_singleton_self _
  have hone : (1 : Fin s → ℝ) ∈ Blueprint12.E A 1 := by
    have h := hpow 1 0 (Nat.zero_le 1)
    first
      | (rw [pow_zero] at h; exact h)
      | simpa using h
  have hnodes : Spec12.nodes A ∈ Blueprint12.E A 1 := by
    have h := hpow 1 1 (le_refl 1)
    first
      | (rw [pow_one] at h; exact h)
      | simpa using h
  have h34 : Blueprint12.D A 3 ≤ Blueprint12.D A 4 := hDmono 3 4 (by norm_num)
  have hshift : ∀ δ : ℝ,
      (fun j : Fin s => Blueprint12.tau A j * (Spec12.nodes A j - δ))
        ∈ Blueprint12.D A 3 := by
    intro δ
    have hE : Spec12.nodes A - δ • (1 : Fin s → ℝ) ∈ Blueprint12.E A 1 := by
      first
        | exact Submodule.sub_mem _ hnodes (Submodule.smul_mem _ δ hone)
        | exact sub_mem hnodes (Submodule.smul_mem _ δ hone)
    have h : Blueprint12.tau A * (Spec12.nodes A - δ • (1 : Fin s → ℝ))
        ∈ Blueprint12.D A 3 :=
      hDE 2 1 _ _ htau hE
    have hEq : (fun j : Fin s => Blueprint12.tau A j * (Spec12.nodes A j - δ)) =
        Blueprint12.tau A * (Spec12.nodes A - δ • (1 : Fin s → ℝ)) := by
      funext j
      first
        | (simp; done)
        | (simp [Pi.mul_apply, Pi.sub_apply, Pi.smul_apply]; done)
        | (show Blueprint12.tau A j * (Spec12.nodes A j - δ) =
            Blueprint12.tau A j * (Spec12.nodes A j - δ * 1); ring)
    rw [hEq]
    exact h
  have htt : (fun j : Fin s => Blueprint12.tau A j * Blueprint12.tau A j)
      ∈ Blueprint12.D A 4 := by
    have h : Blueprint12.tau A * Blueprint12.tau A ∈ Blueprint12.D A 4 :=
      hDE 2 2 _ _ htau (hDsubE 2 htau)
    have hEq : (fun j : Fin s => Blueprint12.tau A j * Blueprint12.tau A j) =
        Blueprint12.tau A * Blueprint12.tau A := by
      funext j
      first
        | rfl
        | simp
    rw [hEq]
    exact h
  refine ⟨fun δ => h34 (hshift δ), htt, fun δ => ?_, h34 (hd 3 (by norm_num)),
    hd 4 (by norm_num)⟩
  exact hAD 3 _ (hshift δ)

theorem main : Blueprint12.C2_3 → Blueprint12.C3_2 → Blueprint12.C5_6 := by
  intro h23 h32
  unfold Blueprint12.C5_6
  intro s A b hHK hm hcon
  obtain ⟨hsome, hnall⟩ := hcon
  have hsome' : ∃ i : Fin s, i ∈ Blueprint12.T A ∧ Blueprint12.ConstAt A i := hsome
  obtain ⟨i0, hi0T, hconst⟩ := hsome'
  have hi0 : Blueprint12.tau A i0 ≠ 0 := hi0T
  have hconst' : ∀ k : Fin s, Blueprint12.tau A k ≠ 0 →
      Spec12.nodes A k = Spec12.nodes A i0 →
      Blueprint12.tau A k = Blueprint12.tau A i0 := by
    intro k hk hck
    exact hconst k hk hck
  have hex : ∃ i1 k1 : Fin s, Blueprint12.tau A i1 ≠ 0 ∧ Blueprint12.tau A k1 ≠ 0 ∧
      Spec12.nodes A k1 = Spec12.nodes A i1 ∧
      Blueprint12.tau A k1 ≠ Blueprint12.tau A i1 := by
    by_contra hno
    apply hnall
    intro i hi k hk hck
    by_contra hne
    exact hno ⟨i, k, hi, hk, hck, hne⟩
  obtain ⟨i1, k1, hi1, hk1, hck1, hne1⟩ := hex
  have hgd : Spec12.nodes A i0 ≠ Spec12.nodes A i1 := by
    intro h
    apply hne1
    have q1 : Blueprint12.tau A k1 = Blueprint12.tau A i0 :=
      hconst' k1 hk1 (hck1.trans h.symm)
    have q2 : Blueprint12.tau A i1 = Blueprint12.tau A i0 := hconst' i1 hi1 h.symm
    exact q1.trans q2.symm
  have hvals : ∀ j : Fin s, Blueprint12.tau A j ≠ 0 →
      Spec12.nodes A j = Spec12.nodes A i0 ∨ Spec12.nodes A j = Spec12.nodes A i1 := by
    intro j hj
    exact two_values (Spec12.nodes A '' Blueprint12.T A) hm
      (Spec12.nodes A i0) (Spec12.nodes A i1)
      (Set.mem_image_of_mem (Spec12.nodes A) (show i0 ∈ Blueprint12.T A from hi0))
      (Set.mem_image_of_mem (Spec12.nodes A) (show i1 ∈ Blueprint12.T A from hi1))
      hgd (Spec12.nodes A j)
      (Set.mem_image_of_mem (Spec12.nodes A) (show j ∈ Blueprint12.T A from hj))
  obtain ⟨hshift, htt, hAshift, hd3, hd4⟩ := facts h23 A
  have hexpl : ∀ i j : Fin s, i ≤ j → A i j = 0 := hHK.expl
  have hvan : ∀ i : Fin s, Blueprint12.tau A i = 0 →
      ∀ x ∈ Blueprint12.D A 4, x i = 0 :=
    vanish_abstract (Blueprint12.D A 4) hHK.dimD4 (Spec12.nodes A) (Blueprint12.tau A)
      (fun j : Fin s => Blueprint12.tau A j * (Spec12.nodes A j - Spec12.nodes A i1))
      (fun j : Fin s => Blueprint12.tau A j * (Spec12.nodes A j - Spec12.nodes A i0))
      (fun j : Fin s => Blueprint12.tau A j * Blueprint12.tau A j)
      i0 i1 k1 (fun _ => rfl) (fun _ => rfl) (fun _ => rfl)
      (hshift (Spec12.nodes A i1)) (hshift (Spec12.nodes A i0)) htt
      hi0 hi1 hk1 hck1 hne1 hgd
  have hstep : ∀ i : Fin s, Blueprint12.tau A i = 0 →
      (∀ j : Fin s, j < i → Blueprint12.tau A j = 0 → Spec12.nodes A j = 0) →
      Spec12.nodes A i = 0 := by
    intro i hti ih
    have hF : ∀ j : Fin s, A i j = 0 ∨
        (Spec12.nodes A j = 0 ∧ Blueprint12.tau A j = 0) ∨
        (Spec12.nodes A j = Spec12.nodes A i0 ∧
          Blueprint12.tau A j = Blueprint12.tau A i0) ∨
        Spec12.nodes A j = Spec12.nodes A i1 := by
      intro j
      by_cases hji : i ≤ j
      · exact Or.inl (hexpl i j hji)
      · by_cases htj : Blueprint12.tau A j = 0
        · exact Or.inr (Or.inl ⟨ih j (not_le.mp hji) htj, htj⟩)
        · rcases hvals j htj with h | h
          · exact Or.inr (Or.inr (Or.inl ⟨h, hconst' j htj h⟩))
          · exact Or.inr (Or.inr (Or.inr h))
    have e1 : (∑ j : Fin s, A i j * Spec12.nodes A j) =
        1 / 2 * Spec12.nodes A i ^ 2 := by
      have h := tau_apply A i
      linear_combination hti - h
    have e2 : (∑ j : Fin s, A i j * Spec12.nodes A j ^ 2) =
        1 / 3 * Spec12.nodes A i ^ 3 := by
      have h := d3_apply A i
      have hz : Blueprint12.d A 3 i = 0 := hvan i hti (Blueprint12.d A 3) hd3
      linear_combination hz - h
    have e3 : (∑ j : Fin s, A i j * Spec12.nodes A j ^ 3) =
        1 / 4 * Spec12.nodes A i ^ 4 := by
      have h := d4_apply A i
      have hz : Blueprint12.d A 4 i = 0 := hvan i hti (Blueprint12.d A 4) hd4
      linear_combination hz - h
    have eU : (∑ j : Fin s, A i j *
        (Blueprint12.tau A j * (Spec12.nodes A j - Spec12.nodes A i1))) = 0 := by
      have h := hvan i hti _ (hAshift (Spec12.nodes A i1))
      first
        | exact h
        | (rw [mulVec_apply'] at h; exact h)
        | (simpa [Matrix.mulVec, dotProduct] using h)
    exact step (A i) (Spec12.nodes A) (Blueprint12.tau A) (Spec12.nodes A i)
      (Spec12.nodes A i0) (Spec12.nodes A i1) (Blueprint12.tau A i0) hi0 hF e1 e2 e3 eU
  have hoff : ∀ n : ℕ, ∀ i : Fin s, (i : ℕ) < n → Blueprint12.tau A i = 0 →
      Spec12.nodes A i = 0 := by
    intro n
    induction n with
    | zero =>
      intro i hi _
      exact absurd hi (Nat.not_lt_zero _)
    | succ n ih =>
      intro i hi hti
      apply hstep i hti
      intro j hj htj
      have hj' : (j : ℕ) < (i : ℕ) := by
        first
          | exact hj
          | exact Fin.lt_def.mp hj
      exact ih j (by omega) htj
  have hall : ∀ x ∈ Set.range (Spec12.nodes A),
      x = 0 ∨ x = Spec12.nodes A i0 ∨ x = Spec12.nodes A i1 := by
    rintro x ⟨i, rfl⟩
    by_cases hti : Blueprint12.tau A i = 0
    · exact Or.inl (hoff ((i : ℕ) + 1) i (by omega) hti)
    · exact Or.inr (hvals i hti)
  have hle3 : (Set.range (Spec12.nodes A)).ncard ≤ 3 :=
    ncard_le_three (Set.range (Spec12.nodes A)) (Spec12.nodes A i0) (Spec12.nodes A i1) hall
  obtain ⟨_, _, _, hNV⟩ := h32 s A b hHK.expl hHK.ord
  have hNV' : 5 ≤ (Set.range (Spec12.nodes A)).ncard := hNV
  omega
-- END of the proposed text

end T12_5_6
