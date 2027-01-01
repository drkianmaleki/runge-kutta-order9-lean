/-
Task T12-3.8 (track 12): elements of D_4 are determined by the stages 2, 3, 4
Claim: Blueprint12.C3_8   using T12-3.7
Written by the harness. Between the two marks stands the proposed text; the judge decided about it.
-/
import Mathlib
import Blueprint12.Sec3

set_option autoImplicit false

namespace T12_3_8

-- BEGIN of the proposed text
noncomputable def restr {s n : ℕ} (e : Fin n → Fin s) (V : Submodule ℝ (Fin s → ℝ)) :
    V →ₗ[ℝ] (Fin n → ℝ) where
  toFun v := fun k => (v : Fin s → ℝ) (e k)
  map_add' := by
    intro a b
    first | rfl | (funext k; simp)
  map_smul' := by
    intro r a
    first | rfl | (funext k; simp)

theorem restr_apply {s n : ℕ} (e : Fin n → Fin s) (V : Submodule ℝ (Fin s → ℝ)) (v : V)
    (k : Fin n) : restr e V v k = (v : Fin s → ℝ) (e k) := rfl

theorem inj_of_surj {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V] {n : ℕ}
    (hfin : Module.finrank ℝ V = n) (f : V →ₗ[ℝ] (Fin n → ℝ))
    (hsurj : Function.Surjective f) : Function.Injective f := by
  have H : Module.finrank ℝ V = Module.finrank ℝ (Fin n → ℝ) := by
    first
      | (rw [hfin]; simp; done)
      | (simp [hfin]; done)
      | rw [hfin, Module.finrank_fin_fun]
  first
    | exact (LinearMap.injective_iff_surjective_of_finrank_eq_finrank H).2 hsurj
    | (have h1 := LinearMap.finrank_range_add_finrank_ker f
       have h2 : LinearMap.range f = ⊤ := LinearMap.range_eq_top.2 hsurj
       rw [h2, finrank_top] at h1
       have h3 : Module.finrank ℝ (LinearMap.ker f) = 0 := by omega
       exact LinearMap.ker_eq_bot.1 (Submodule.finrank_eq_zero.1 h3))

theorem det_of_onto {s n : ℕ} (e : Fin n → Fin s) (V : Submodule ℝ (Fin s → ℝ))
    (hfin : Module.finrank ℝ V = n)
    (honto : ∀ y : Fin n → ℝ, ∃ v : Fin s → ℝ, v ∈ V ∧ ∀ k : Fin n, v (e k) = y k)
    (v : Fin s → ℝ) (hv : v ∈ V) (hz : ∀ k : Fin n, v (e k) = 0) : v = 0 := by
  have hsurj : Function.Surjective (restr e V) := by
    intro y
    obtain ⟨w, hw, hwy⟩ := honto y
    refine ⟨⟨w, hw⟩, ?_⟩
    funext k
    first
      | exact hwy k
      | (rw [restr_apply]; exact hwy k)
      | simpa [restr] using hwy k
  have hinj : Function.Injective (restr e V) := inj_of_surj hfin (restr e V) hsurj
  have hzero : restr e V ⟨v, hv⟩ = restr e V 0 := by
    funext k
    first
      | exact hz k
      | (rw [restr_apply, restr_apply]; exact hz k)
      | (rw [restr_apply, restr_apply]; simpa using hz k)
      | simpa [restr] using hz k
  have h0 : (⟨v, hv⟩ : V) = 0 := hinj hzero
  first
    | exact congrArg Subtype.val h0
    | simpa using congrArg Subtype.val h0

def shiftIdx {s n : ℕ} (hs : n + 1 ≤ s) (k : Fin n) : Fin s :=
  ⟨(k : ℕ) + 1, by have := k.isLt; omega⟩

theorem shiftIdx_val {s n : ℕ} (hs : n + 1 ≤ s) (k : Fin n) :
    ((shiftIdx hs k : Fin s) : ℕ) = (k : ℕ) + 1 := rfl

theorem main : Blueprint12.C3_7 → Blueprint12.C3_8 := by
  intro h37
  unfold Blueprint12.C3_7 at h37
  unfold Blueprint12.C3_8
  intro s A hexp hc2
  obtain ⟨h3, h4⟩ := h37 s A hexp hc2
  refine ⟨?_, ?_⟩
  · intro hrows hdim v hv hz
    have hs : 3 + 1 ≤ s := by
      have h := hrows
      unfold Blueprint12.RowsDistinct at h
      obtain ⟨h1, _⟩ := h
      omega
    refine det_of_onto (shiftIdx (n := 3) hs) (Blueprint12.D A 4) hdim ?_ v hv ?_
    · intro y
      obtain ⟨w, hw, hwy⟩ :=
        h4 hrows (y ⟨0, by omega⟩) (y ⟨1, by omega⟩) (y ⟨2, by omega⟩)
      refine ⟨w, hw, ?_⟩
      intro k
      have hk := k.isLt
      have hval := shiftIdx_val hs k
      obtain ⟨a1, a2, a3⟩ := hwy (shiftIdx hs k)
      rcases (by omega : (k : ℕ) = 0 ∨ (k : ℕ) = 1 ∨ (k : ℕ) = 2) with h | h | h
      · have e0 : w (shiftIdx hs k) = y ⟨0, by omega⟩ := a1 (by omega)
        have hk0 : k = ⟨0, by omega⟩ := Fin.ext h
        exact e0.trans (congrArg y hk0).symm
      · have e0 : w (shiftIdx hs k) = y ⟨1, by omega⟩ := a2 (by omega)
        have hk0 : k = ⟨1, by omega⟩ := Fin.ext h
        exact e0.trans (congrArg y hk0).symm
      · have e0 : w (shiftIdx hs k) = y ⟨2, by omega⟩ := a3 (by omega)
        have hk0 : k = ⟨2, by omega⟩ := Fin.ext h
        exact e0.trans (congrArg y hk0).symm
    · intro k
      have hk := k.isLt
      have hval := shiftIdx_val hs k
      obtain ⟨a1, a2, a3⟩ := hz (shiftIdx hs k)
      rcases (by omega : (k : ℕ) = 0 ∨ (k : ℕ) = 1 ∨ (k : ℕ) = 2) with h | h | h
      · exact a1 (by omega)
      · exact a2 (by omega)
      · exact a3 (by omega)
  · intro hrows hdim v hv hz
    have hs : 2 + 1 ≤ s := by
      have h := hrows
      unfold Blueprint12.RowsDistinct at h
      obtain ⟨h1, _⟩ := h
      omega
    refine det_of_onto (shiftIdx (n := 2) hs) (Blueprint12.D A 3) hdim ?_ v hv ?_
    · intro y
      obtain ⟨w, hw, hwy⟩ := h3 hrows (y ⟨0, by omega⟩) (y ⟨1, by omega⟩)
      refine ⟨w, hw, ?_⟩
      intro k
      have hk := k.isLt
      have hval := shiftIdx_val hs k
      obtain ⟨a1, a2⟩ := hwy (shiftIdx hs k)
      rcases (by omega : (k : ℕ) = 0 ∨ (k : ℕ) = 1) with h | h
      · have e0 : w (shiftIdx hs k) = y ⟨0, by omega⟩ := a1 (by omega)
        have hk0 : k = ⟨0, by omega⟩ := Fin.ext h
        exact e0.trans (congrArg y hk0).symm
      · have e0 : w (shiftIdx hs k) = y ⟨1, by omega⟩ := a2 (by omega)
        have hk0 : k = ⟨1, by omega⟩ := Fin.ext h
        exact e0.trans (congrArg y hk0).symm
    · intro k
      have hk := k.isLt
      have hval := shiftIdx_val hs k
      obtain ⟨a1, a2⟩ := hz (shiftIdx hs k)
      rcases (by omega : (k : ℕ) = 0 ∨ (k : ℕ) = 1) with h | h
      · exact a1 (by omega)
      · exact a2 (by omega)
-- END of the proposed text

end T12_3_8
