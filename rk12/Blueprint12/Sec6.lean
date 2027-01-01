/-
Blueprint12/Sec6.lean (track 12): the claims of section 6: one node value forces a fifth dimension
Typed by a model. A second model call compared it with the write-up. Whether a person has read it is in STATUS.md, not here.
-/
import Mathlib
import RK.Defs
import Spec12.Main
import Blueprint12.Defs

set_option autoImplicit false

namespace Blueprint12

-- BEGIN of the typed text
noncomputable section

/-! ## The letters of Section 6.1 -/

/--
The letters of Section 6.1 for the tableau `A`.

`Letters A i2 i3 i4 a u v p r σ` says:

* `i2`, `i3`, `i4` are the stages 2, 3, 4 of the text, i.e. the indices 1, 2, 3
  (stages count from 0 here);
* `a = c_2`, `u = c_3`, `v = c_4` are their nodes (`c = Spec12.nodes A`);
* `p = a_32`, `r = a_42`, `σ = a_43` are the entries of `A` below the diagonal at these stages.

It can be satisfied exactly when `A` has at least four stages, and then the indices and the six
numbers are determined by `A`. In the setting (`K1Setting A`) there are at least five stages.
The statements of this file quantify over the indices and the letters and take `Letters` as a
hypothesis; to use such a statement, give the three indices and prove the nine fields
(the last six by `rfl`).
-/
structure Letters {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i2 i3 i4 : Fin s)
    (a u v p r σ : ℝ) : Prop where
  /-- `i2` is stage 2 (index 1). -/
  h2 : (i2 : ℕ) = 1
  /-- `i3` is stage 3 (index 2). -/
  h3 : (i3 : ℕ) = 2
  /-- `i4` is stage 4 (index 3). -/
  h4 : (i4 : ℕ) = 3
  /-- `a = c_2`. -/
  ha : a = Spec12.nodes A i2
  /-- `u = c_3`. -/
  hu : u = Spec12.nodes A i3
  /-- `v = c_4`. -/
  hv : v = Spec12.nodes A i4
  /-- `p = a_32`. -/
  hp : p = A i3 i2
  /-- `r = a_42`. -/
  hr : r = A i4 i2
  /-- `σ = a_43`. -/
  hs : σ = A i4 i3

/-! ## The four shapes

Each shape is a property of the tableau alone. It says that the stages 3 and 4 exist
(the indices 2 and 3; this needs at least four stages) and states the condition of the table
after Lemma 6.4. "Stage `i` is in `T`" is `i ∈ T A`; "stage `i` is off `T`" is `tau A i = 0`.
-/

/-- Shape (beta): the stages 3 and 4 exist and `a_43 = 0`. -/
def ShapeBeta {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∃ i3 i4 : Fin s, (i3 : ℕ) = 2 ∧ (i4 : ℕ) = 3 ∧ A i4 i3 = 0

/-- Shape (alpha 1): the stages 3 and 4 exist, `a_43 ≠ 0`, and stage 3 is in `T`. -/
def ShapeAlpha1 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∃ i3 i4 : Fin s, (i3 : ℕ) = 2 ∧ (i4 : ℕ) = 3 ∧ A i4 i3 ≠ 0 ∧ i3 ∈ T A

/--
Shape (alpha 2): the stages 3 and 4 exist, `a_43 ≠ 0`, stage 3 is off `T` and stage 4 is in `T`.
-/
def ShapeAlpha2 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∃ i3 i4 : Fin s, (i3 : ℕ) = 2 ∧ (i4 : ℕ) = 3 ∧ A i4 i3 ≠ 0 ∧ tau A i3 = 0 ∧ i4 ∈ T A

/--
Shape (alpha 3): the stages 3 and 4 exist, `a_43 ≠ 0`, and the stages 3 and 4 are both off `T`.
-/
def ShapeAlpha3 {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Prop :=
  ∃ i3 i4 : Fin s, (i3 : ℕ) = 2 ∧ (i4 : ℕ) = 3 ∧ A i4 i3 ≠ 0 ∧ tau A i3 = 0 ∧ tau A i4 = 0

/-! ## The columns `1_T`, `ε` and `η` of shape (alpha 3) -/

/-- The indicator column `1_T` of the support `T` of `τ`: `1` at the stages of `T`, `0` off `T`. -/
def oneT {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Fin s → ℝ :=
  Set.indicator (T A) (fun _ => (1 : ℝ))

/--
The column `ε` of Lemma 6.9: `ε_i = 1` if stage `i` is off `T`, and `ε_i = 0` if it is in `T`.
The sum with the prime of Lemma 6.9 (over the columns `j` off `T`) is written with it:
the primed sum of `a_ij c_j^k` is `∑ j, A i j * (eps A j * (Spec12.nodes A j) ^ k)`.
-/
def eps {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Fin s → ℝ :=
  Set.indicator ((T A)ᶜ) (fun _ => (1 : ℝ))

/--
The column `η = A 1_T` of Lemma 6.8: `η_i` is the sum of the entries `a_ij` over the columns `j`
in `T`. The column `Y` of the text is `a • eta A`, with `a = c_2`.
-/
def eta {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) : Fin s → ℝ :=
  Matrix.mulVec A (oneT A)

/-! ## The two forms of row 5 in Lemma 6.10 (with `u = 1`) -/

/--
Row 5 is a twin (Lemma 6.10, for the normalisation `u = 1`): stage 5 (`i5`) is off `T`, its node
is `2`, and with `ψ = Y_5 = a η_5` one has `ψ ≠ -2` and
`(x_2, x_3, x_4) = (ψ / a, (4/3)(1 - ψ), (ψ + 2)/6)`, where `x_k = a_5k`.
The entry in column 1 is not listed; it is fixed by the node.
-/
def Twin {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i2 i3 i4 i5 : Fin s) (a : ℝ) : Prop :=
  tau A i5 = 0 ∧ Spec12.nodes A i5 = 2 ∧
    ∃ ψ : ℝ, ψ ≠ -2 ∧ a * eta A i5 = ψ ∧
      A i5 i2 = ψ / a ∧ A i5 i3 = 4 / 3 * (1 - ψ) ∧ A i5 i4 = (ψ + 2) / 6

/--
Row 5 is locked (Lemma 6.10, for the normalisation `u = 1`): stage 5 (`i5`) is in `T`, `a = 2`,
and `(x_2, x_3, x_4) = (3ξ, -8ξ, ξ)` for some `ξ ≠ 0`, where `x_k = a_5k`; and `Y_5 = a η_5 = 6ξ`.
-/
def Locked {s : ℕ} (A : Matrix (Fin s) (Fin s) ℝ) (i2 i3 i4 i5 : Fin s) (a : ℝ) : Prop :=
  i5 ∈ T A ∧ a = 2 ∧
    ∃ ξ : ℝ, ξ ≠ 0 ∧ A i5 i2 = 3 * ξ ∧ A i5 i3 = -8 * ξ ∧ A i5 i4 = ξ ∧
      a * eta A i5 = 6 * ξ

/-! ## The claims of Section 6 -/

/--
T12-6.1, Theorem 6.1 of the write-up (`thm:K1`, project name Theorem K₁): if `τ` sits on one
node value, then `dim D_5 ≥ 5`. No weights and no order conditions are involved.

For every number of stages `s` and every matrix `A` in the setting of Section 6.1
(`K1Setting A`: strictly lower triangular, at least five node values, `c_2 ≠ 0`, rows 1 to 5
pairwise distinct, `dim D_3 = 2`, `dim D_4 = 3`, `m = 1`): `5 ≤ dim D_5`.
-/
def C6_1 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ),
    K1Setting A → 5 ≤ Module.finrank ℝ (D A 5)

/--
T12-6.2, Lemma 6.2 of the write-up (`lem:scaling`): scaling. For every number of stages `s`,
every real `s` by `s` matrix `A` and every real `z ≠ 0`, the tableau `A / z`, typed as
`z⁻¹ • A` (its nodes are `c / z`), satisfies:

* it has the same spaces `D_j` and `E_j` as `A`, for every `j`;
* its nodes are `c_i / z`, and its defect `τ` is `τ_i / z^2` (`τ` is homogeneous of degree 2);
  so ratios of nodes do not change;
* the support `T` of `τ` does not change;
* equality of rows does not change;
* what the later proofs use of this: `m` does not change, "at least `n` node values" does not
  change, the setting of Section 6.1 holds for `A / z` exactly when it holds for `A`, and each
  of the four shapes holds for `A / z` exactly when it holds for `A`.

"In the setting we may assume `a = 1`, or `u = 1` if `u ≠ 0`" is this statement with `z = a`,
respectively `z = u`: the node of stage 2 (stage 3) of `A / z` is then `1`.

Departure from the text: the lemma is stated for every square matrix (no triangularity is
needed), and the last item spells out the consequences that the text leaves to the reader.
-/
def C6_2 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ) (z : ℝ), z ≠ 0 →
    (∀ j : ℕ, D (z⁻¹ • A) j = D A j) ∧
    (∀ j : ℕ, E (z⁻¹ • A) j = E A j) ∧
    (∀ i : Fin s, Spec12.nodes (z⁻¹ • A) i = Spec12.nodes A i / z) ∧
    (∀ i : Fin s, tau (z⁻¹ • A) i = tau A i / z ^ 2) ∧
    T (z⁻¹ • A) = T A ∧
    (∀ i k : Fin s, (z⁻¹ • A) i = (z⁻¹ • A) k ↔ A i = A k) ∧
    m (z⁻¹ • A) = m A ∧
    (∀ n : ℕ, NodeValues (z⁻¹ • A) n ↔ NodeValues A n) ∧
    (K1Setting (z⁻¹ • A) ↔ K1Setting A) ∧
    (ShapeBeta (z⁻¹ • A) ↔ ShapeBeta A) ∧
    (ShapeAlpha1 (z⁻¹ • A) ↔ ShapeAlpha1 A) ∧
    (ShapeAlpha2 (z⁻¹ • A) ↔ ShapeAlpha2 A) ∧
    (ShapeAlpha3 (z⁻¹ • A) ↔ ShapeAlpha3 A)

/--
T12-6.3, Lemma 6.3 of the write-up (`lem:K5`, project name Lemma K.5): the node lemma.
For every number of stages `s`, every strictly lower triangular `A` and every real `γ ≠ 0`:
if every vector of `D_4` vanishes at every stage whose node is outside `{γ, 2γ}`, then all nodes
lie in `{0, γ, 2γ}`.

Only explicitness is assumed (the table at the end of Section 6: "nothing else"); the setting of
Section 6.1 is not a hypothesis here.
-/
def C6_3 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), Spec12.Explicit A →
    ∀ γ : ℝ, γ ≠ 0 →
      (∀ v : Fin s → ℝ, v ∈ D A 4 → ∀ i : Fin s,
        Spec12.nodes A i ≠ γ → Spec12.nodes A i ≠ 2 * γ → v i = 0) →
      ∀ i : Fin s,
        Spec12.nodes A i = 0 ∨ Spec12.nodes A i = γ ∨ Spec12.nodes A i = 2 * γ

/--
T12-6.4, Lemma 6.4 of the write-up (`lem:step1`, project name Theorem 24A, step 1), with the
paragraph "The four shapes" and the facts of Section 6.1.

In the setting (`K1Setting A`), with the stages 2, 3, 4 and the letters `a, u, v, p, r, σ` of
Section 6.1 (`Letters`):

* (a) `p ≠ 0`, and `D_3 = span(τ, q)`.
* (b) `d_3 = (2/3) a τ + λ q` at every stage, where `λ = -2/3` if stage 3 is in `T`, and
  `λ = (4u - 6a)/(3a)` if stage 3 is off `T`; in the second case also `p = u^2/(2a)` and
  `u ≠ 0`. The two cases are two implications.
* (c) (E4T): `2 σ a p = v^2 (v - a)` if stage 3 is in `T`;
  (E4N): `2 a r (u - a) + σ u (3u - 2a) = v^2 (v - a)` if stage 3 is off `T`.
* (d) If `σ ≠ 0`, then `D_4 = span(τ, q, A q)`.

Added (not parts of Lemma 6.4; they stand in Section 6.1 and in the paragraph after the lemma,
and the later proofs use them all the time):

* the setting: `a ≠ 0`, stage 2 is in `T`, and every stage of `T` has the node `a`;
* the table of values at the first stages: `τ_2 = -a^2/2`, `τ_3 = p a - u^2/2`,
  `τ_4 = r a + σ u - v^2/2`; `q_2 = 0`, `q_3 = p τ_2`, `q_4 = r τ_2 + σ τ_3`;
  `(Aq)_2 = (Aq)_3 = 0`, `(Aq)_4 = σ q_3`; and for `k ≥ 2`: `d_k(2) = -a^k/k`,
  `d_k(3) = p a^(k-1) - u^k/k`, `d_k(4) = r a^(k-1) + σ u^(k-1) - v^k/k`
  (the subtraction `k - 1` of natural numbers is harmless for `k ≥ 2`);
* the four shapes: the tableau has one of the shapes (beta), (alpha 1), (alpha 2), (alpha 3);
* in shape (alpha 1), stage 4 is off `T`.

The division by `a` is a true division: `a ≠ 0` in the setting.
-/
def C6_4 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A →
    ∀ (i2 i3 i4 : Fin s) (a u v p r σ : ℝ), Letters A i2 i3 i4 a u v p r σ →
      -- (a)
      (p ≠ 0 ∧ D A 3 = Submodule.span ℝ ({tau A, q A} : Set (Fin s → ℝ))) ∧
      -- (b)
      ((i3 ∈ T A →
          ∀ i : Fin s, d A 3 i = 2 / 3 * a * tau A i - 2 / 3 * q A i) ∧
        (tau A i3 = 0 →
          (∀ i : Fin s,
            d A 3 i = 2 / 3 * a * tau A i + (4 * u - 6 * a) / (3 * a) * q A i) ∧
          p = u ^ 2 / (2 * a) ∧ u ≠ 0)) ∧
      -- (c)
      ((i3 ∈ T A → 2 * σ * a * p = v ^ 2 * (v - a)) ∧
        (tau A i3 = 0 →
          2 * a * r * (u - a) + σ * u * (3 * u - 2 * a) = v ^ 2 * (v - a))) ∧
      -- (d)
      (σ ≠ 0 →
        D A 4 = Submodule.span ℝ
          ({tau A, q A, Matrix.mulVec A (q A)} : Set (Fin s → ℝ))) ∧
      -- added: the setting
      (a ≠ 0 ∧ i2 ∈ T A ∧ (∀ i : Fin s, i ∈ T A → Spec12.nodes A i = a)) ∧
      -- added: the table of values at the first stages
      (tau A i2 = -(1 / 2) * a ^ 2 ∧
        tau A i3 = p * a - 1 / 2 * u ^ 2 ∧
        tau A i4 = r * a + σ * u - 1 / 2 * v ^ 2 ∧
        q A i2 = 0 ∧
        q A i3 = p * tau A i2 ∧
        q A i4 = r * tau A i2 + σ * tau A i3 ∧
        Matrix.mulVec A (q A) i2 = 0 ∧
        Matrix.mulVec A (q A) i3 = 0 ∧
        Matrix.mulVec A (q A) i4 = σ * q A i3 ∧
        (∀ k : ℕ, 2 ≤ k →
          d A k i2 = -(a ^ k / (k : ℝ)) ∧
          d A k i3 = p * a ^ (k - 1) - u ^ k / (k : ℝ) ∧
          d A k i4 = r * a ^ (k - 1) + σ * u ^ (k - 1) - v ^ k / (k : ℝ))) ∧
      -- added: the four shapes
      (ShapeBeta A ∨ ShapeAlpha1 A ∨ ShapeAlpha2 A ∨ ShapeAlpha3 A) ∧
      (ShapeAlpha1 A → tau A i4 = 0)

/--
T12-6.5, Lemma 6.5 of the write-up (`lem:beta`): in the setting, shape (beta) does not occur.
For every number of stages `s` and every `A` with `K1Setting A`: not `ShapeBeta A`, i.e.
`a_43 ≠ 0` (the stages 3 and 4 exist in the setting).
-/
def C6_5 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ¬ ShapeBeta A

/--
T12-6.6, Lemma 6.6 of the write-up (`lem:alpha1`, project name Lemma K.6, first half): in the
setting, shape (alpha 1) does not occur. For every number of stages `s` and every `A` with
`K1Setting A`: not `ShapeAlpha1 A`.
-/
def C6_6 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ¬ ShapeAlpha1 A

/--
T12-6.7, Lemma 6.7 of the write-up (`lem:alpha2`, project name Lemma K.6, second half): in the
setting, shape (alpha 2) does not occur. For every number of stages `s` and every `A` with
`K1Setting A`: not `ShapeAlpha2 A`.
-/
def C6_7 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ¬ ShapeAlpha2 A

/--
T12-6.8, Lemma 6.8 of the write-up (`lem:a3data`, project name 27.0): the data of shape
(alpha 3). In the setting and in shape (alpha 3), with the stages 2, 3, 4 and the letters of
Section 6.1 (`Letters`):

* (a) `p = u^2/(2a)`, `u ≠ 0`, `σ = v^2 (v - u)/u^2`, `r = v^2 (3u - 2v)/(2au)`, and
  `v ≠ 0`, `v ≠ u`.
* (b) `τ = τ_2 1_T` (typed stage by stage, with `oneT A`). With `η = A 1_T` (`eta A`) and
  `Y = a η`: `q = -(1/2) a Y`, and `Y_2 = 0`, `Y_3 = u^2/2`, `Y_4 = v^2 (3u - 2v)/(2u)`.
* (c) at every stage `i`:
  (R3) `d_3 = (2/3) a τ + ((4u - 6a)/(3a)) q`,
  (R4) `(c - u) ⊙ q = ((3u - 2v)/u) A q`,
  (D4) `d_4 = (1/2) a^2 τ + ((u^2 - 2a^2)/a) q + ((v - u)/a) A q`.

The column `Y` is bound by `∀ Y, Y = a • eta A → …`. The divisions by `a` and `u` are true
divisions: `a ≠ 0` in the setting and `u ≠ 0` by (a).
-/
def C6_8 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ShapeAlpha3 A →
    ∀ (i2 i3 i4 : Fin s) (a u v p r σ : ℝ), Letters A i2 i3 i4 a u v p r σ →
      -- (a)
      (p = u ^ 2 / (2 * a) ∧ u ≠ 0 ∧
        σ = v ^ 2 * (v - u) / u ^ 2 ∧
        r = v ^ 2 * (3 * u - 2 * v) / (2 * a * u) ∧
        v ≠ 0 ∧ v ≠ u) ∧
      -- (b)
      ((∀ i : Fin s, tau A i = tau A i2 * oneT A i) ∧
        (∀ Y : Fin s → ℝ, Y = a • eta A →
          (∀ i : Fin s, q A i = -(1 / 2) * a * Y i) ∧
          Y i2 = 0 ∧
          Y i3 = 1 / 2 * u ^ 2 ∧
          Y i4 = v ^ 2 * (3 * u - 2 * v) / (2 * u))) ∧
      -- (c)
      (∀ i : Fin s,
        (d A 3 i = 2 / 3 * a * tau A i + (4 * u - 6 * a) / (3 * a) * q A i) ∧
        ((Spec12.nodes A i - u) * q A i =
          (3 * u - 2 * v) / u * Matrix.mulVec A (q A) i) ∧
        (d A 4 i = 1 / 2 * a ^ 2 * tau A i + (u ^ 2 - 2 * a ^ 2) / a * q A i +
          (v - u) / a * Matrix.mulVec A (q A) i))

/--
T12-6.9, Lemma 6.9 of the write-up (`lem:U`, project name Lemma 27.1): the row system of shape
(alpha 3). In the setting and in shape (alpha 3), with the letters of Section 6.1 and
`Y = a η` (`Y = a • eta A`), at every stage `i`:

* (U1) `Y_i + ∑' a_ij c_j = (1/2) ε_i c_i^2`,
* (U2) `(2/3) u Y_i + ∑' a_ij c_j^2 = (1/3) ε_i c_i^3`,
* (U3) `u (c_i - u) Y_i = (3u - 2v) (AY)_i`,
* (U4) `(1/2) u^2 Y_i + (1/2)(v - u)(AY)_i + ∑' a_ij c_j^3 = (1/4) ε_i c_i^4`.

Here `ε_i` is `eps A i` (1 off `T`, 0 in `T`), `(AY)_i` is `Matrix.mulVec A Y i`, and the sum
with the prime, over the columns `j` off `T`, is typed as the sum over all columns with the
factor `eps A j`: `∑ j, A i j * (eps A j * (c_j)^k)`.
-/
def C6_9 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ShapeAlpha3 A →
    ∀ (i2 i3 i4 : Fin s) (a u v p r σ : ℝ), Letters A i2 i3 i4 a u v p r σ →
      ∀ Y : Fin s → ℝ, Y = a • eta A → ∀ i : Fin s,
        -- (U1)
        (Y i + (∑ j : Fin s, A i j * (eps A j * Spec12.nodes A j)) =
          1 / 2 * eps A i * Spec12.nodes A i ^ 2) ∧
        -- (U2)
        (2 / 3 * u * Y i + (∑ j : Fin s, A i j * (eps A j * Spec12.nodes A j ^ 2)) =
          1 / 3 * eps A i * Spec12.nodes A i ^ 3) ∧
        -- (U3)
        (u * (Spec12.nodes A i - u) * Y i = (3 * u - 2 * v) * Matrix.mulVec A Y i) ∧
        -- (U4)
        (1 / 2 * u ^ 2 * Y i + 1 / 2 * (v - u) * Matrix.mulVec A Y i +
            (∑ j : Fin s, A i j * (eps A j * Spec12.nodes A j ^ 3)) =
          1 / 4 * eps A i * Spec12.nodes A i ^ 4)

/--
T12-6.10, Lemma 6.10 of the write-up (`lem:27A`, project name Theorem 27A(i), (ii)): stage 5 in
shape (alpha 3), twin or locked. In the setting and in shape (alpha 3), with the letters of
Section 6.1, with the normalisation `u = 1`, and with stage 5 (the index `i5` with value 4):

* `v = 2`;
* row 5 is a twin (`Twin`: stage 5 off `T`, `c_5 = 2`,
  `(x_2, x_3, x_4) = (ψ/a, (4/3)(1 - ψ), (ψ + 2)/6)` with `ψ = Y_5 ≠ -2`) or locked
  (`Locked`: stage 5 in `T`, `a = 2`, `(x_2, x_3, x_4) = (3ξ, -8ξ, ξ)` with `ξ ≠ 0`, and
  `Y_5 = 6ξ`);
* consequently `σ = 4`, `r = -2/a`, `η_3 = 1/(2a)`, `η_4 = -2/a`;
* (R4) becomes `A η = (1 - c) ⊙ η`, at every stage;
* `D_4 = span(1_T, η, c ⊙ η)`;
* (U3) and (U4) become, at every stage `i` and with `Y = a η`:
  `(c_i - 1) Y_i = -(AY)_i` and `(1/2)(2 - c_i) Y_i + ∑' a_ij c_j^3 = (1/4) ε_i c_i^4`
  (the primed sum as in `C6_9`).

In the setting there are at least five stages, so stage 5 exists.
-/
def C6_10 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ShapeAlpha3 A →
    ∀ (i2 i3 i4 : Fin s) (a u v p r σ : ℝ), Letters A i2 i3 i4 a u v p r σ → u = 1 →
      ∀ i5 : Fin s, (i5 : ℕ) = 4 →
        v = 2 ∧
        (Twin A i2 i3 i4 i5 a ∨ Locked A i2 i3 i4 i5 a) ∧
        σ = 4 ∧
        r = -2 / a ∧
        eta A i3 = 1 / (2 * a) ∧
        eta A i4 = -2 / a ∧
        (∀ i : Fin s,
          Matrix.mulVec A (eta A) i = (1 - Spec12.nodes A i) * eta A i) ∧
        D A 4 = Submodule.span ℝ
          ({oneT A, eta A, Spec12.nodes A * eta A} : Set (Fin s → ℝ)) ∧
        (∀ Y : Fin s → ℝ, Y = a • eta A → ∀ i : Fin s,
          ((Spec12.nodes A i - 1) * Y i = -Matrix.mulVec A Y i) ∧
          (1 / 2 * (2 - Spec12.nodes A i) * Y i +
              (∑ j : Fin s, A i j * (eps A j * Spec12.nodes A j ^ 3)) =
            1 / 4 * eps A i * Spec12.nodes A i ^ 4))

/--
T12-6.11, Lemma 6.11 of the write-up (`lem:K7`, project name Lemma K.7): a fifth vector in
`D_5`. In the setting and in shape (alpha 3), with the letters of Section 6.1 (`u = c_3` is
general here, not normalised to 1): if some stage off `T` has a node outside `{0, u, 2u}`, then
`dim D_5 ≥ 5`.
-/
def C6_11 : Prop :=
  ∀ (s : ℕ) (A : Matrix (Fin s) (Fin s) ℝ), K1Setting A → ShapeAlpha3 A →
    ∀ (i2 i3 i4 : Fin s) (a u v p r σ : ℝ), Letters A i2 i3 i4 a u v p r σ →
      (∃ i : Fin s, tau A i = 0 ∧ Spec12.nodes A i ≠ 0 ∧ Spec12.nodes A i ≠ u ∧
        Spec12.nodes A i ≠ 2 * u) →
      5 ≤ Module.finrank ℝ (D A 5)

end
-- END of the typed text

end Blueprint12
