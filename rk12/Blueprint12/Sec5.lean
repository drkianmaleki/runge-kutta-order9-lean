/-
Blueprint12/Sec5.lean (track 12): the claims of section 5: under (H_K) the defect sits on one node value
Typed by a model. A second model call compared it with the write-up. Whether a person has read it is in STATUS.md, not here.
-/
import Mathlib
import RK.Defs
import Spec12.Main
import Blueprint12.Defs

set_option autoImplicit false

namespace Blueprint12

-- BEGIN of the typed text
/-! ## Constancy of `tau` on the groups of `T`

For a node value `γ` the write-up calls `T_γ` the set of the stages of `T` with node `γ`
(a "group"). The three notions below speak about groups through one of their stages, so that
no node value has to be named.
-/

/--
"`τ` is constant on the group of stage `i`": at every stage `k` of `T` that has the node of
stage `i`, `τ` has the value `τ_i`. It is meant for a stage `i` of `T`; then it says that `τ` is
constant on `T_γ` for `γ = c_i`, and it depends only on the node of `i`.
-/
def ConstAt {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i : Fin s) : Prop :=
  ∀ k : Fin s, k ∈ T A → Spec12.nodes A k = Spec12.nodes A i → tau A k = tau A i

/--
"`τ` is constant on every group": `ConstAt A i` for every stage `i` of `T`. In plain words: any
two stages of `T` with equal nodes have equal values of `τ` (see the first test below).
For `m = 2` this is "`τ` is constant on both groups `T_α`, `T_β`". True if `T` is empty.
-/
def ConstAll {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∀ i : Fin s, i ∈ T A → ConstAt A i

/--
"`τ` is constant on at least one group": there is a stage `i` of `T` with `ConstAt A i`.
False if `T` is empty. For `m = 2`:

* "constant on at least one of the two groups" is `ConstSome A`;
* "constant on exactly one of the two groups" is `ConstSome A ∧ ¬ ConstAll A` (one group is
  constant, and some group is not; there are only two groups);
* "constant on neither group" is `¬ ConstSome A`.
-/
def ConstSome {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∃ i : Fin s, i ∈ T A ∧ ConstAt A i

/-! ## The claims of Section 5 -/

/--
T12-5.2, Lemma 5.2 of the write-up (`lem:1901`, project name Lemma 190.1): three moments.
Let `Y, L, H` be real numbers.

* (a) If `L + (k+1) H = Y^(k+1)` for `k = 1, 2, 3`, then `(Y, L, H)` is `(0, 0, 0)` or
  `(1, 1, 0)`.
* (b) If `L + (k+1) H = 0` for `k = 1, 2`, then `L = H = 0`.

Departure from the text, in form only: the equations are written out for each `k`
(`L + 2 H = Y^2`, `L + 3 H = Y^3`, `L + 4 H = Y^4`), so that no cast of a natural number occurs.
-/
def C5_2 : Prop :=
  ∀ Y L H : ℝ,
    -- (a)
    (L + 2 * H = Y ^ 2 → L + 3 * H = Y ^ 3 → L + 4 * H = Y ^ 4 →
      (Y = 0 ∧ L = 0 ∧ H = 0) ∨ (Y = 1 ∧ L = 1 ∧ H = 0)) ∧
    -- (b)
    (L + 2 * H = 0 → L + 3 * H = 0 → L = 0 ∧ H = 0)

/--
T12-5.3, Proposition 5.3 of the write-up (`prop:m4`, project names K.1, K.2): four or more node
values on `T` are impossible. For every number of stages `s`, every matrix `A` and all weights
`b` that satisfy (H_K) (`HK A b`): `m ≤ 3`, where `m = m A` is the number of node values that
occur on the support `T` of `τ`.
-/
def C5_3 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    HK A b → m A ≤ 3

/--
T12-5.4, Lemma 5.4 of the write-up (`lem:K3`, project name Lemma K.3): three node values on `T`
are impossible. No weights and no order condition are involved. For every number of stages `s`
and every strictly lower triangular `A` with `c_2 ≠ 0` (`SecondNodeNe A`), rows 1 to 6 pairwise
distinct (`RowsDistinct A 6`, which contains `6 ≤ s`) and `dim D_4 = 3`: `m ≠ 3`.
-/
def C5_4 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A → SecondNodeNe A → RowsDistinct A 6 →
      Module.finrank ℝ (D A 4) = 3 → m A ≠ 3

/--
T12-5.5, Lemma 5.5 of the write-up (`lem:C`, project name Lemma (C)): the case "constant on both
groups" of `m = 2`. No weights and no order condition are involved. For every number of stages
`s` and every strictly lower triangular `A` with `c_2 ≠ 0`, rows 1 to 5 pairwise distinct
(`RowsDistinct A 5`, which contains `5 ≤ s`), `dim D_3 = 2`, `dim D_4 = 3` and `m = 2`:
`τ` is not constant on both groups, typed as `¬ ConstAll A` (there are two stages of `T` with
equal nodes and different values of `τ`).
-/
def C5_5 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    Spec12.Explicit A → SecondNodeNe A → RowsDistinct A 5 →
      Module.finrank ℝ (D A 3) = 2 → Module.finrank ℝ (D A 4) = 3 → m A = 2 →
        ¬ ConstAll A

/--
T12-5.6, Lemma 5.6 of the write-up (`lem:L1`, project name (L1)): the case "constant on exactly
one group" of `m = 2`. For every number of stages `s`, every `A` and all weights `b` that satisfy
(H_K), if `m = 2`, then `τ` is not constant on exactly one of the two groups.

"Constant on exactly one of the two groups" is typed as `ConstSome A ∧ ¬ ConstAll A`: `τ` is
constant on the group of some stage of `T`, and not on the group of every stage of `T`. With
`m = 2` there are exactly two groups, so this is the statement of the text.
-/
def C5_6 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    HK A b → m A = 2 → ¬ (ConstSome A ∧ ¬ ConstAll A)

/--
T12-5.7, Lemma 5.7 of the write-up (`lem:L2`, project name (L2)): the case "constant on neither
group" of `m = 2`. For every number of stages `s`, every `A` and all weights `b` that satisfy
(H_K), if `m = 2`, then `τ` is constant on at least one of the two groups: there is a stage `i`
of `T` such that `τ` has the value `τ_i` at every stage of `T` with the node `c_i`
(`ConstSome A`).
-/
def C5_7 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    HK A b → m A = 2 → ConstSome A

/--
T12-5.1, Theorem 5.1 of the write-up (`thm:K2`, project name Theorem K₂): under (H_K) the defect
`τ` sits on one node value. For every number of stages `s`, every `A` and all weights `b` that
satisfy (H_K): `m = 1`, i.e. exactly one node value occurs on the support `T` of `τ`.
-/
def C5_1 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
    HK A b → m A = 1

/-! ## Tests of the definitions -/

-- Test 1: `ConstAll A` in plain words: two stages of `T` with equal nodes have equal `τ`.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) :
    ConstAll A ↔
      ∀ i k : Fin s, i ∈ T A → k ∈ T A →
        Spec12.nodes A k = Spec12.nodes A i → tau A k = tau A i := by
  constructor
  · intro h i k hi hk hc
    exact h i hi k hk hc
  · intro h i hi k hk hc
    exact h i k hi hk hc

-- Test 2: the three cases of `m = 2` (the conclusions of `C5_5`, `C5_6`, `C5_7`) exclude each
-- other by logic alone.
example {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ)
    (hC : ¬ ConstAll A) (hL1 : ¬ (ConstSome A ∧ ¬ ConstAll A)) (hL2 : ConstSome A) : False :=
  hL1 ⟨hL2, hC⟩

-- Test 3: Theorem 5.1 follows from the other claims of this file together with the facts (S1)
-- (`m ≥ 1`) and (S2) (`dim D_3 = 2`) of the text, which come from Lemma 2.3(d) and
-- Corollary 3.5(c).
example (h3 : C5_3) (h4 : C5_4) (h5 : C5_5) (h6 : C5_6) (h7 : C5_7)
    (S1 : ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ), HK A b → 1 ≤ m A)
    (S2 : ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (b : Fin s → ℝ),
      HK A b → Module.finrank ℝ (D A 3) = 2) : C5_1 := by
  intro s A b h
  have hm3 : m A ≤ 3 := h3 s A b h
  have hm1 : 1 ≤ m A := S1 s A b h
  have hne3 : m A ≠ 3 := h4 s A h.expl h.c2 h.rows h.dimD4
  have rows5 : RowsDistinct A 5 := by
    have hr := h.rows
    unfold RowsDistinct at hr ⊢
    obtain ⟨hr1, hr2⟩ := hr
    exact ⟨by omega, fun i j hi hj hij => hr2 i j (by omega) (by omega) hij⟩
  by_contra hne1
  have hm2 : m A = 2 := by omega
  exact h6 s A b h hm2
    ⟨h7 s A b h hm2, h5 s A h.expl h.c2 rows5 (S2 s A b h) h.dimD4 hm2⟩
-- END of the typed text

end Blueprint12
