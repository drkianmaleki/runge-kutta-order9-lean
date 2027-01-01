# Notebook of the Fable research run on order 9 with 12 stages (9 December 2026)

Every reply, in order, as the model wrote it. Nothing here has been checked by a second reader, and none of the proposed computations has been run.



---

<!-- session 1, 2026-12-09 10:41, 11 min -->

## 1. STATE

**Setting (item D).** s = 12, order 9, M = 0, z = 1 (only b_2 = 0), and the 11 weighted nodes c_1 = 0, c_3, …, c_12 are pairwise distinct. Notation: q = A e_2 (column 2 of A), η = Δ_2/b, "∘" is the entrywise product, and Ann(X) is the set of rows annihilating X. Everything below except L1 and R-F assumes D(1) (Δ_1 = 0).

**Established this session**

- **L1 [CHECKED]** (Corollary 3, re-derived):
  - τ = −(c_2²/2) e_2; e_2 ∈ D_2, q ∈ D_3; Δ_{r,2} = 0 for r ≤ 6.
  - D_4 = span(e_2, q, cq).
  - A q = β(c − c_3) q on all stages, with β ≠ 0, a_43 ≠ 0, q_3 ≠ 0, q_4 ≠ 0.
  - A c³ − c⁴/4 = (γ + εc) q − (c_2⁴/4) e_2.
  - b_i q_i = P(c_i)/Π'(c_i) for i = 3..12, with Π = ∏_{i=3}^{12}(x − c_i) and deg P ≤ 3. So q ≠ 0 on at least 7 of the stages 3..12.
- **L2 [PROOF]** (exact annihilator at level 4):
  - c_12 = 1 and Δ_{2,11} = b_11(1 − c_11)²/2 ≠ 0.
  - Δ_2 is supported on {1, 3, …, 11} and is nonzero on at least 8 of these stages.
  - On stages 2..12, Ann(D_4) = span(b c^m, m ≤ 4) ⊕ span(c^m Δ_2, m ≤ 2), of dimension exactly 8. This re-proves dim D_4 = 3 under D(1) without Corollary 1 or strict growth.
  - On all 12 stages: Δ_3 = l(c)Δ_2 with deg l ≤ 1; Δ_4 = m(c)Δ_2 with deg m ≤ 2; Δ_2 A = β′(c − c_11)Δ_2.
- **L3 [PROOF]** (the identity behind the squeeze, any s): dim D_j + dim Ann(E_j) = s − (j+1) + ι_j, where ι_j = dim(P_j(c) ∩ D_j).
  - ι_4 = 0 and ι_j ≤ 2j − 9 for j ≥ 5; with ι_j at its maximum this gives Theorem S again for j ≥ 5.
  - The 13-stage dimensions quoted in the brief (dim E_4..E_8 = 9, 11, 12, 13, 13) give ι_5, …, ι_8 = 1, 3, 5, 7, the maximum each time. This is the reason "c D(c) is a defect of degree 5" there.
- **L4 [PROOF]** (representation): every row ρ annihilating E_4 equals k D(c) b + v(c) Δ_2 on stages ≥ 2, with k = 126 ρ_12/b_12 and deg v ≤ 2. Applied to b∘q and b∘cq:
  - (c_i − 1) b_i a_{i2} = h(c_i) Δ_{2,i} on all stages, with deg h ≤ 2 and h(0)Δ_{2,1} = 0.
  - Writing Δ_{2,i} = n_2(c_i)/ω′(c_i) on the nodes 0, c_3, …, c_11 (deg n_2 ≤ 2), the polynomial identity **x P(x) = h(x) n_2(x)** holds.
  - (b∘q) A = v′(c)Δ_2 with deg v′ ≤ 2.
- **L5 [PROOF]** (trichotomy): dim D_5 ∈ {4, 5}, and exactly one of the following holds.
  - **D-a**: dim D_5 = 5. Then a_{12,2} = 0, c D(c) ∈ D_5, Ann(E_5) = span(Δ_2, cΔ_2), and b∘q = (v_0 + v_1 c)Δ_2 with v_0 Δ_{2,1} = 0.
  - **D-b**: dim D_5 = 4 and a_{12,2} = 0. Then b∘q = (v_0 + v_1 c)Δ_2 with v_0 Δ_{2,1} = 0.
  - **D-c**: dim D_5 = 4 and a_{12,2} ≠ 0. Then c D(c) ∈ D_5 = span(e_2, q, cq, c²q), so t(c_i) a_{i2} = c_i D(c_i) for i ≥ 3 with deg t ≤ 2. Also Ann(E_5) = span(Δ_2, cΔ_2, b∘q) and (x − k t) h = x(x − 1) v with k = 126 a_{12,2}.
- **R-F [PROOF]** (without D(1), same row of the table): if Δ_1 ≠ 0 then b_i D(c_i) = v(c_i) Δ_{1,i} for i ≥ 2, with v ≠ 0 and deg v ≤ 3. This is presumably the content of Fang's Theorem 3(4), which I have not seen. It is the starting point for item F in this row.
- **Prediction for Khashin's 13-stage family [NEEDS COMPUTATION]**: L2 to L4 hold there verbatim, with 13 in place of 12 and dim D_4 = 4. Since its D(2) defect is nonzero at stage 1 and dim E_5 = 11, the proofs give b_i a_{i2} = α c_i Δ_{2,i} on all 13 stages with one constant α. Script 2 tests this. A failure would refute L3 to L5 or the reported dimensions.

**Where 12 stages is used.** Only in dim D_4 = 3 (so D_4 = span(e_2, q, cq), which gives the right eigen-relation A q = β(c − c_3) q and the d_4 formula) and in dim D_5 ≤ 5. L2 to L4 are counts "dim Ann = s − 1 − dim D_4 = 8" that come out the same for (s, dim D_4) = (12, 3) and (13, 4). They do not exclude Khashin's family.

**No contradiction was found.** Each pairing I tried between the right relation (A q = β(c − c_3) q), the left relation (Δ_2 A = β′(c − c_11)Δ_2) and the proportionality (c − 1) b∘q = hΔ_2 reduces to an order condition that already holds.

**What this session changed.** Case D is now split into three rigid shapes. In D-a and D-b, column 2 of A is (linear in c) × η, which is Khashin's shape. In D-c, column 2 is the explicit rational function c D(c)/t(c) of the node, and η = (c − 1) q/h.

**Agenda status**

- D: in progress. Structure through level 5 is done; the sub-cases D-a, D-b, D-c are open.
- A, B, C, E, G: open.
- F: open, with R-F as the entry point for the row M = 0, z = 1.

**Where the next session should start: D-c**, the most rigid sub-case.

1. D_5 = span(e_2, q, cq, c²q) forces A(cq) = s(c) q and A c⁴ − c⁵/5 = (quadratic) q + λ_5 e_2.
2. c D(c) = t(c) q + c_2 D(c_2) e_2 is a defect. Hence I(c) with I(x) = ∫_0^x s D(s) ds is a defect of degree 6, and so is c² D(c).
3. Write D_6 = span(e_2, c^m q (m ≤ 3), q², A(c²q), d_6). Use L3 at j = 6 (dim Ann(E_6) ≥ 1, so ι_6 ≥ dim D_6 − 4, and ι_6 ≤ 3) and the relation A(c D(c)) = t_0 A q + t_1 A(cq) + t_2 A(c²q) + c_2 D(c_2) q to pin down dim D_6.
4. Substitute q = c D(c)/t(c) into rows 3, 4, 5 of A q = β(c − c_3) q, A(cq) = s(c) q and the d_3, d_4, d_5 formulas. These rows involve only c_2, …, c_5, a_43, a_53, a_54 and the constants. Count equations against unknowns; I expect an overdetermined system in few variables that can be handed to exact elimination.

Then do the same for D-a and D-b with q = (v_0 + v_1 c) η.

```json
{"session": 1, "item": "D", "verdict": "Case D (M=0, z=1, distinct weighted nodes, with D(1)): level-4 annihilator is exactly span(b c^m, c^m Delta_2); (c-1) b∘q = h(c) Delta_2 and xP = h n_2; case split into three rigid sub-cases D-a/D-b/D-c by dim D_5 and a_{12,2}; none closed yet",
 "status": {"A": "open", "B": "open", "C": "open", "D": "in progress", "E": "open", "F": "open", "G": "open"},
 "next": "D", "all_settled": false}
```

## 2. Check of the previous session

none

## 3. Work

### 3.0 Conventions

Rows act on stage vectors by ρ·v = Σ ρ_i v_i. The row "f(c)ρ" has entries f(c_i)ρ_i, and b∘w has entries b_i w_i. P_j(c) = {p(c) : deg p ≤ j}.

Statements of Fang that are used and unchecked: Lemma 6 (b_12 ≠ 0, c_2 ≠ 0), Lemma 8 (Δ_r annihilates E_{8−r}; Δ_1, Δ_2 not both zero), and the case hypotheses themselves.

Two elementary facts are used repeatedly.

- **(N) Numerators.** A row μ on n distinct nodes x_i can be written uniquely as μ_i = N(x_i)/Π′(x_i) with deg N ≤ n − 1. It annihilates 1, x, …, x^a iff deg N ≤ n − 2 − a. So if nonzero it is nonzero on at least a + 2 nodes.
- **(R) Radau.** If deg u ≤ 4 and ∫_0^1 x u(x) p(x) dx = 0 for all deg p ≤ 3, then u = kD. Also D(1) = 1/126, D(0) = 5/126, ∫_0^1 D = 1/630 (Script 1).

### 3.1 Lemma 1 (basics) [CHECKED]

(a) M = 0 gives τ = 0 on weighted stages. Also τ_2 = −c_2²/2 ≠ 0, so τ = −(c_2²/2) e_2. Hence e_2 ∈ D_2, q = A e_2 ∈ D_3, and c^m q ∈ D_{3+m}.

(b) For r ≤ 6, Δ_{r,2} = b·(c^{r−1} q) − 0 = 0, because c^{r−1}q is a defect of degree ≤ 8.

(c) Σ_{i=3}^{12} b_i q_i c_i^m = 0 for m ≤ 5. By (N) on the 10 nodes c_3..c_12, b_i q_i = P(c_i)/Π′(c_i) with deg P ≤ 3. Stage 3 with τ_3 = 0 gives q_3 = a_32 = c_3²/(2c_2) ≠ 0, so P ≠ 0 and q is nonzero on at least 7 of the stages 3..12. Hence e_2, q, cq, c²q, … are independent for as many powers as needed below (up to c⁵q).

(d) dim D_4 = 3. Under D(1) this follows from Lemma 2 below, with no use of Corollary 1. In general it is Corollary 3, which I re-read: the r = 1 branch of Corollary 1 goes through because Δ_{1,2} = b·q = 0. So D_4 = span(e_2, q, cq).

(e) A q ∈ D_4 and (Aq)_2 = (Aq)_3 = 0, so A q = β(c − c_3) q on all stages. Stage 4 reads a_43 a_32 = β(c_4 − c_3) a_42.

Claim: a_43 ≠ 0. On stage 4, τ_4 = 0 and d_3 = κq give a_42 c_2 + a_43 c_3 = c_4²/2 and a_42(c_2² − κ) + a_43 c_3² = c_4³/3, with c_2² − κ = 2c_2c_3/3. If a_43 = 0, the first gives a_42 = c_4²/(2c_2) and the second gives c_3 c_4²/3 = c_4³/3, so c_3 = c_4, which is excluded.

Hence β ≠ 0 and q_4 = a_42 ≠ 0.

(f) d_4 = A c³ − c⁴/4 ∈ D_4, and its stage-2 entry is −c_2⁴/4. This gives the stated formula.

### 3.2 Lemma 2 (level 4 is met with equality) [PROOF]

Assume D(1).

**(i)** Column 12 of D(1) reads 0 = b_12(1 − c_12), so c_12 = 1 and every Δ_r vanishes at stage 12. Column 11 reads b_12 a_{12,11} = b_11(1 − c_11). Hence

Δ_{2,11} = b_12 a_{12,11} − b_11(1 − c_11²)/2 = b_11(1 − c_11)²/2 ≠ 0.

**(ii)** Δ_2 vanishes at stages 2 and 12 and annihilates c^k for k ≤ 6. By (N) on the 10 distinct nodes 0, c_3, …, c_11 it is nonzero on at least 8 of them, so on at least 7 of the stages 3..11. Hence Δ_2, cΔ_2, c²Δ_2 are independent on stages ≥ 2.

**(iii)** The rows b c^m (m ≤ 4) and c^mΔ_2 (m ≤ 2) annihilate D_4 (degrees 4 + m ≤ 8, resp. ≤ 6). By step (ii) of Theorem S they are 8 independent rows on stages 2..12. D_4 ⊇ span(e_2, q, cq) has dimension ≥ 3 in an 11-dimensional space. So dim D_4 = 3 and

Ann(D_4) = { u(c) b + v(c) Δ_2 : deg u ≤ 4, deg v ≤ 2 } on stages 2..12.

**(iv) Reduction step, used repeatedly.** Let ρ be a row on 12 stages with ρ·D_4 = 0 and ρ·(c p(c)) = 0 for all deg p ≤ 3. By (iii), ρ = u b + vΔ_2 on stages ≥ 2. Multiply entry i by c_i p(c_i) and sum; stage 1 drops out. Since Δ_2·(x v p) = 0 (degree ≤ 6), what remains is ∫ x u p = 0, so u = kD by (R). Stage 12 gives ρ_12 = k D(1) b_12.

**(v)** Δ_3 annihilates E_5 and vanishes at stage 12, so (iv) gives Δ_3 = v(c)Δ_2 with deg v ≤ 2 on stages ≥ 2. The row cΔ_3 annihilates E_4, so likewise x v(x) agrees with a polynomial of degree ≤ 2 on the at least 7 nodes carrying Δ_2. Hence deg v ≤ 1. Both sides annihilate the vector 1, so the stage-1 entries agree too.

The same argument gives Δ_4 = m(c)Δ_2 with deg m ≤ 2.

**(vi)** Δ_2A annihilates E_5, cΔ_2A annihilates E_4, and (Δ_2A)_12 = 0. So Δ_2A = v(c)Δ_2 with deg v ≤ 1. Also (Δ_2A)_11 = Δ_{2,12} a_{12,11} = 0 and Δ_{2,11} ≠ 0, so v(c_11) = 0. Both sides annihilate 1 (Δ_2A·1 = Δ_2·c = 0). Hence **Δ_2A = β′(c − c_11)Δ_2 on all stages**. ∎

Whether β′ ≠ 0 is not settled. β′ = 0 would mean Δ_2A = 0, in particular a_{11,10} = 0.

### 3.3 Lemma 3 (the identity behind the squeeze) [PROOF]

For any s and any j, E_j = P_j(c) + D_j, because each expression equals its interpretation at c plus a defect. So

dim E_j = (j + 1) + dim D_j − ι_j, where ι_j = dim(P_j(c) ∩ D_j).

This holds as long as the method has at least j + 1 distinct nodes. Since dim Ann(E_j) = s − dim E_j,

**dim D_j + dim Ann(E_j) = s − j − 1 + ι_j.**

*Bound on ι_j.* Let p(c) = w ∈ D_j as stage vectors. Then p(0) = w_1 = 0. For deg r ≤ 8 − j, ∫ p r = b·(p(c) r(c)) = b·(w r(c)) = 0. So p = x u with deg u ≤ j − 1 and x u ⟂ P_{8−j}.

- For j ≥ 5 the 9 − j conditions are independent on the j-dimensional space {x u}: a dependency would be a nonzero r ∈ P_{8−j} with ∫ x r u = 0 for all u, and u = r gives ∫ x r² > 0. So ι_j ≤ 2j − 9.
- For j = 4, p ⟂ P_4 ∋ p, so ι_4 = 0.
- For j = 5, ι_5 ≤ 1 and the intersection lies in span(c D(c)).

*Relation to Theorem S.* The rows of L_j, taken as full rows, lie in Ann(E_j). Restriction to stages ≥ 2 is injective on Ann(E_j), because a multiple of e_1ᵀ cannot annihilate 1. So for j ≥ 5,

dim D_j + dim L_j ≤ s − j − 1 + (2j − 9) = s − 10 + j,

which is Theorem S again, here without using D(1). Equality forces ι_j = 2j − 9.

*Remark.* If p(c) ∈ D_j then (∫_0^x p)(c) ∈ D_{j+1}. Indeed, if p(c) = w, then A w is a defect and A p(c) = (∫p)(c) + a defect.

*Calibration.* The brief's 13-stage data give ι_5..ι_8 = 1, 3, 5, 7, all maximal. ∎

### 3.4 Lemma 4 (representation; column 2 against the D(2) defect) [PROOF]

Assume D(1).

**(i)** If ρ annihilates E_4, then ρ kills D_4 and all c p(c) with deg p ≤ 3. By Lemma 2(iv),

ρ_i = k D(c_i) b_i + v(c_i) Δ_{2,i} for i ≥ 2, with k = 126 ρ_12/b_12 and deg v ≤ 2.

Consistency check: dim Ann(E_4) = 12 − 8 = 4 = dim{(k, v)}. The row ρ^D, with entries D(c_i) b_i for i ≥ 2 and ρ^D_1 = (25 b_1 − 1)/630, annihilates E_4 by the order conditions alone. So Ann(E_4) = span(ρ^D, c^mΔ_2 (m ≤ 2)).

**(ii)** b∘q annihilates E_5, because q v is a defect of degree ≤ 8 for v ∈ E_5. b∘cq annihilates E_4. Their stage-12 entries are both b_12 q_12. So with k = 126 q_12,

b∘q = k ρ^D + v(c)Δ_2 and b∘cq = k ρ^D + v_1(c)Δ_2 on stages ≥ 2.

Subtracting,

**(c_i − 1) b_i q_i = h(c_i) Δ_{2,i}, with h = v_1 − v and deg h ≤ 2.**

Both sides annihilate 1, so this holds at stage 1 too: h(0)Δ_{2,1} = 0.

**(iii) Polynomial form.** Put ω = xΠ/(x − 1). By (N), Δ_{2,i} = n_2(c_i)/ω′(c_i) on the nodes 0, c_3..c_11, with deg n_2 ≤ 2. For i = 3..11, ω′(c_i) = c_iΠ′(c_i)/(c_i − 1). Inserting b_i q_i = P(c_i)/Π′(c_i) gives c_i P(c_i) = h(c_i) n_2(c_i) at nine distinct points. Both sides have degree ≤ 4, so

**x P(x) = h(x) n_2(x).**

Consequences:

- h ≠ 0.
- Since q_3, q_4 ≠ 0: Δ_{2,3}, Δ_{2,4} ≠ 0 and h(c_3), h(c_4) ≠ 0.
- For 3 ≤ i ≤ 11, q vanishes at stage i iff h(c_i) n_2(c_i) = 0.
- a_{12,2} = 0 iff P(1) = 0 iff h(1) n_2(1) = 0.

**(iv)** (b∘q)A annihilates E_4 and has stage-12 entry 0. So (b∘q)A = v′(c)Δ_2 with deg v′ ≤ 2. ∎

### 3.5 Lemma 5 (trichotomy at level 5) [PROOF]

Assume D(1).

**dim D_5 ∈ {4, 5}.** D_5 ⊇ span(e_2, q, cq, c²q) gives ≥ 4. Ann(D_5) on stages 2..12 contains the six independent rows b c^m (m ≤ 3), Δ_2, cΔ_2, which gives ≤ 5.

Ann(E_5) contains Δ_2, cΔ_2 and b∘q. By Lemma 3, dim Ann(E_5) = 12 − 6 − dim D_5 + ι_5 with ι_5 ≤ 1.

**D-a: dim D_5 = 5.** Then dim Ann(E_5) = 1 + ι_5 ≥ 2. So ι_5 = 1, c D(c) ∈ D_5 and Ann(E_5) = span(Δ_2, cΔ_2). Hence b∘q = (v_0 + v_1c)Δ_2 on all stages. Stage 12 gives a_{12,2} = 0, and stage 1 gives v_0Δ_{2,1} = 0.

**D-b: dim D_5 = 4 and a_{12,2} = 0.** Then k = 0 in Lemma 4(ii), so b∘q = vΔ_2 and b∘cq = v_1Δ_2. Then x v − v_1 has degree ≤ 3 and vanishes on at least 7 nodes, so deg v ≤ 1. Again b∘q = (v_0 + v_1c)Δ_2 with v_0Δ_{2,1} = 0.

**D-c: dim D_5 = 4 and a_{12,2} ≠ 0.** The row b∘q is nonzero at stage 12, so it is not in span(Δ_2, cΔ_2). So dim Ann(E_5) = 2 + ι_5 ≥ 3, hence ι_5 = 1 and c D(c) ∈ D_5 = span(e_2, q, cq, c²q). That is, **c_i D(c_i) = t(c_i) a_{i2} for i ≥ 3, with deg t ≤ 2**. Here t ≠ 0, t(1) a_{12,2} = 1/126, and D(c_i) = 0 wherever t(c_i) = 0.

To relate t, h, v: multiply b_i q_i = k D(c_i) b_i + v(c_i)Δ_{2,i} by c_i t(c_i)(c_i − 1) and use Lemma 4(ii) twice. This gives t (x − k t) h = x(x − 1) t v at the at least 7 nodes of stages 3..11 carrying Δ_2. Both sides have degree ≤ 6, so the identity is polynomial, and

**(x − k t) h = x (x − 1) v.**

In D-c both q and η are rational functions of the node: q = c D(c)/t(c) and η = (c − 1) q/h(c), where the denominators are nonzero.

**Common to D-a and D-b.** h = (x − 1)(v_0 + v_1x) and P = (x − 1)P̃ with x P̃ = (v_0 + v_1x) n_2. So one of two things holds:

- v_0 = 0: then b_i a_{i2} = v_1 c_i Δ_{2,i} for all i, and P̃ = v_1 n_2.
- Δ_{2,1} = 0: then n_2 = x ñ and P̃ = (v_0 + v_1x) ñ. ∎

### 3.6 Remarks

**R-F (no D(1)) [PROOF].** Suppose Δ_1 ≠ 0.

- Δ_{1,2} = b·q = 0. By (N) on the 11 weighted nodes, Δ_1 is nonzero on at least 9 of them, so the rows c^mΔ_1 (m ≤ 3) are independent on stages ≥ 2.
- Together with b c^m (m ≤ 4) these are 9 rows in Ann(D_4), which has dimension 11 − 3 = 8 on stages 2..12.
- So there is a relation u b + vΔ_1 = 0. Multiplying by c p(c) with deg p ≤ 3 gives u = kD by (R), and k ≠ 0 by the independence of the c^mΔ_1.
- Hence **D(c_i) b_i = v(c_i)Δ_{1,i} for i ≥ 2, with deg v ≤ 3**. Moreover Ann(D_4) is spanned by these rows, so c^mΔ_2 (m ≤ 2), Δ_3, cΔ_3 and Δ_4 are combinations of them.

**Pairings that carry no information [CHECKED].**

- Left-multiplying A q = β(c − c_3) q by b c^{r−1} gives Δ_r·q = (β + 1/r) M_r − β c_3 M_{r−1}, with M_k = b·(c^k q). This is trivial for r ≤ 5 and involves degree-9 quantities from r = 6 on.
- Δ_2 A q, (b∘q) A q and b·(q · c D(c)) all reduce to isotropy relations b·(c^m q²) = 0 (m ≤ 2) or to Δ_2·(c^m q) = 0 (m ≤ 3).

A contradiction, if there is one, must come from the stage-by-stage (triangular) structure or from levels 6 to 8, not from these global pairings.

**Explanation of an observation in the brief [PROOF, given the reported dimensions].** At 13 stages with dim D_5 = 6 and dim L_5 = 2, Lemma 3 gives ι_5 ≥ 6 + 2 + 6 − 13 = 1. So c D(c) ∈ D_5 is forced.

## 4. Computations to run

### Script 1: exact constants and the bound ι_j ≤ 2j − 9 (fact (R) and Lemma 3)

Purpose: confirm ∫D = 1/630, D(0) = 5/126, D(1) = 1/126, xD ⟂ cubics, and that {x u : deg u ≤ j − 1, x u ⟂ P_{8−j}} has dimension max(0, 2j − 9) for j = 4..8.

```python
from sympy import symbols, Rational as R, integrate, Matrix
x = symbols('x')
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
assert all(integrate(x*D*x**m, (x,0,1)) == 0 for m in range(4))
assert integrate(D, (x,0,1)) == R(1,630)
assert D.subs(x,0) == R(5,126) and D.subs(x,1) == R(1,126)
# I(x) = int_0^x s D(s) ds : check I(1)=0 and int_0^1 I r = 0 for deg r <= 2
s = symbols('s')
I = integrate((s*D.subs(x,s)), (s,0,x))
assert I.subs(x,1) == 0
assert all(integrate(I*x**m, (x,0,1)) == 0 for m in range(3))
for j in range(4,9):
    # rows: r = x^m (m<=8-j); columns: x*u, u = x^k (k<=j-1); entry = int x^(k+1+m)
    M = Matrix(9-j, j, lambda m,k: R(1, k+m+2))
    nullity = j - M.rank()
    print(j, nullity, max(0, 2*j-9))
    assert nullity == max(0, 2*j-9)
print("all exact checks passed")
```

Confirms: all asserts pass and the printed nullities are 0, 1, 3, 5, 7. Any assertion failure refutes (R) or Lemma 3's bound.

### Script 2: calibration of Lemmas 2 to 5 on Khashin's 13-stage tableau

The tableau is not reproduced here. The script reads it from a JSON file `{"A": [[...]], "b": [...], "c": [...]}`, stage 2 being the zero-weight stage. Adapt `load` to the project's format (the tableau used by `a_reduced.py check`).

Purpose: the proofs of Lemmas 2 to 4 apply verbatim to Khashin's family (D(1), z = 1, M = 0, dim D_4 = 4, Ann(D_4) of dimension 12 − 4 = 8). Predictions:

- (K1) b_i a_{i2} = α c_i Δ_{2,i} for all i, with one constant α.
- (K2) (b∘q)A ∈ span(c^mΔ_2, m ≤ 2).
- (K3) Δ_2 A = β′(c − c_12)Δ_2. This is already known and serves as a control.
- (K4) Δ_3 = (linear)Δ_2 and Δ_4 = (quadratic)Δ_2. Also controls.
- (K5) A q is **not** in span(q, cq) on the weighted stages. This is where 12 stages differs.

```python
import sys, json, numpy as np
def load(path):
    d = json.load(open(path))
    return np.array(d["A"], float), np.array(d["b"], float), np.array(d["c"], float)
A, b, c = load(sys.argv[1]); s = len(b)
q = A[:, 1].copy()
Delta = lambda r: (b * c**(r-1)) @ A - b * (1 - c**r) / r
D1, D2, D3, D4 = Delta(1), Delta(2), Delta(3), Delta(4)
def fit(target, rows, idx=None):
    M = np.array(rows).T
    if idx is not None: M, target = M[idx], target[idx]
    x, *_ = np.linalg.lstsq(M, target, rcond=None)
    return np.linalg.norm(M @ x - target) / max(np.linalg.norm(target), 1e-300), x
print("|Delta_1| =", np.linalg.norm(D1), " b_2 =", b[1], " q_s =", q[-1], " Delta_2[stage 1] =", D2[0])
r, x = fit(b*q, [c*D2]);                  print("K1  b∘q = alpha c Delta_2      rel.resid", r, "alpha", x)
r, x = fit(b*q, [D2, c*D2]);              print("K1' b∘q in span(D2, cD2)       rel.resid", r, "coef", x)
r, x = fit((c-1)*b*q, [D2, c*D2, c*c*D2]);print("L4  (c-1)b∘q = h(c)Delta_2     rel.resid", r, "h", x)
r, x = fit((b*q) @ A, [D2, c*D2, c*c*D2]);print("K2  (b∘q)A = v'(c)Delta_2      rel.resid", r, "v'", x)
r, x = fit(D2 @ A, [D2, c*D2]);           print("K3  Delta_2 A = lin*Delta_2    rel.resid", r, "root", -x[0]/x[1], "c_{s-1}", c[-2])
r, x = fit(D3, [D2, c*D2]);               print("K4  Delta_3 = lin*Delta_2      rel.resid", r)
r, x = fit(D4, [D2, c*D2, c*c*D2]);       print("K4  Delta_4 = quad*Delta_2     rel.resid", r)
w = np.abs(b) > 1e-12
r, x = fit(A @ q, [q, c*q], idx=w);       print("K5  Aq in span(q,cq) on J      rel.resid", r, "(expected NOT small at 13 stages)")
```

Confirms: K1, K1′, L4, K2, K3, K4 have relative residuals at rounding level (about 1e-12 or better), the root in K3 equals c_12, and the K5 residual is of order 1.

Refutes: a non-small residual in K1′, L4 or K2 would mean an error in Lemma 3, 4 or 5, or in the reported dim E_5 = 11. A non-small residual in K1 alone, with K1′ small, would only mean Δ_{2,1} = 0 for that member. A small residual in K5 would mean Khashin's family has an unexpected relation and the "where 12 is used" statement needs revisiting.


---

<!-- session 2, 2026-12-09 10:55, 14 min -->

## 1. STATE

**Setting (item D, unchanged).** s = 12, order 9, M = 0, z = 1 (only b_2 = 0), weighted nodes c_1 = 0, c_3, …, c_12 pairwise distinct, D(1) assumed. Notation from session 1:

- q = A e_2, μ_i = b_i q_i = P(c_i)/Π′(c_i) with Π = ∏_{i=3}^{12}(x − c_i), deg P ≤ 3.
- π = Π/(x − 1), ω = xπ, Δ_{2,i} = n_2(c_i)/ω′(c_i) with deg n_2 ≤ 2.
- (c − 1) b∘q = h(c) Δ_2 with deg h ≤ 2, and x P = h n_2.
- ξ_1 < … < ξ_4 are the roots of the Radau quartic D; w_k > 0 are the weights of the 4-point Gauss rule for the weight x on [0,1], whose nodes are the ξ_k.

**Established so far**

- **L1 to L5 of session 1 [CHECKED]** (section 2). One dependency made explicit: the formula d_3 = κq − (c_2³/3)e_2 rests on Fang's Theorem 3(3), or on Fang's Theorem 1 (strict growth). Neither is checked.
- **N1 [PROOF]** (all of case D with D(1)):
  - a_{11,2} = (c_11 − 1) h(c_11)/2;
  - Δ_2 C A = (c − c_11)(σ_0 + σ_1 c) Δ_2 on all stages, a seventh known left relation.
- **T1 [PROOF]** (sub-case D-c under hypothesis (G): no node c_3, …, c_11 is a root of D). Recall D-c: dim D_5 = 4, a_{12,2} ≠ 0, c_i D(c_i) = t(c_i) q_i for i ≥ 3, deg t ≤ 2.
  - q, t, P, h are nonzero at every node c_3..c_12; gcd(t, D) = 1.
  - **n_2 = ν t** with a constant ν ≠ 0: the numerator of the D(2) defect row is the denominator of column 2. Hence x P = ν t h.
  - Closed forms, for i = 3..12 (Δ_2 for i = 3..11):
    - q_i = c_i D(c_i)/t(c_i);
    - b_i = ν t(c_i)² h(c_i) / (c_i² D(c_i) Π′(c_i));
    - Δ_{2,i} = ν t(c_i)/(c_i π′(c_i)), and Δ_{2,1} = ν t(0)/π(0).
  - t(0) h(0) = 0. Branch (d1): t(0) = 0, equivalently Δ_{2,1} = 0, and then **b_1 = 1/25**. Branch (d2): h(0) = 0.
  - The quadrature conditions are equivalent to four "Gauss conditions" ν t(ξ_k)² h(ξ_k) = −w_k ξ_k² D′(ξ_k) Π(ξ_k), k = 1..4, plus b_1 = 1/25 + (126/5) P(0) t(0)/Π(0).
  - The conditions b·(c^m q) = 0 (m ≤ 5), the isotropy b·(c^m q²) = 0 (m ≤ 2), Δ_2·c^k = 0 (k ≤ 6) and Δ_2·(c^m q) = 0 (m ≤ 3) hold identically for the closed forms.
  - Stage 11: **2 c_11 D(c_11) = (c_11 − 1) t(c_11) h(c_11)**.
  - Sign corollary: at least one of the gaps (ξ_1, ξ_2), (ξ_2, ξ_3), (ξ_3, ξ_4) contains an odd number of the nodes c_3..c_11.
- **T2 [PROOF]** (D-c under (G), reduction of the first eight rows). Every N ∈ P_5 is uniquely a t + b D with a ∈ P_3, b ∈ P_1. There is an explicit linear map Θ: P_5 → x·P_6, depending only on c_2, c_3, t and the eight constants γ, ε, β, s_0, s_1, δ_0, δ_1, δ_2, with

  Θ(N)(c_i) = Σ_{j=3}^{i−1} [t(c_i) c_j a_{ij}/t(c_j)] N(c_j) for i = 3..12 and all N ∈ P_5.

  So in the basis of values at c_3..c_8 the map N ↦ Θ(N) is strictly lower triangular. Equivalently, Θ(π_{i−1} r) is divisible by x π_i for i = 3..8, deg r ≤ 8 − i, where π_i = ∏_{j=3}^{i}(x − c_j). In particular Θ(π_7) = const · x π_8. The entries a_{ij} (i ≤ 8) are then determined.
- **Count [NEEDS COMPUTATION, Script 2]**: these are 18 independent equations in the 18 unknowns c_2..c_8, t, and the eight constants. If so, the first eight rows alone leave finitely many candidates.
- **R6 [SKETCH]**: in D-c at least one nontrivial relation α_1 q² + α_2 A(c²q) + α_3 I(c) ∈ span(e_2, q, cq, c²q, c³q) holds, with I(x) = ∫_0^x sD(s) ds.

**What this session changed.** In D-c under (G) the weights, column 2 and the D(2) defect row are explicit rational functions of the nodes and of two quadratics t, h and a scalar ν.

- Data: c_3..c_11, t, h, ν, which is 16 numbers.
- Explicit conditions not involving A: four Gauss conditions, t(0)h(0) = 0, the stage-11 equation.
- Conditions from A: the square 18 × 18 system for rows 3 to 8, which involves c_3..c_8 and t only. The column side has not been written yet.
- No contradiction yet, but the case is now a concrete, heavily overdetermined polynomial system.

**Where 12 stages is used.** T1 and T2 use the definition of D-c (D_4 = span(e_2, q, cq), D_5 = span(e_2, q, cq, c²q), a_{12,2} ≠ 0). There is no 13-stage analogue: Khashin's family has a(13,2) = 0 and dim D_5 = 6. So nothing here excludes it. The partial-fraction calculus itself does not depend on the number of stages.

**Open inside D**

- D-c under (G): show the system is empty.
- D-c′: some node c_i (3 ≤ i ≤ 11) is a Radau node. Then at that stage t(c_i) = 0 or q_i = 0, and T1 needs to be redone.
- D-a and D-b: not touched this session.

**Agenda status.** D in progress. A, B, C, E, F, G open.

**Where the next session should start** (item D, sub-case D-c under (G)):

1. Write the column-side dual of T2. Relative to 1/π′(c_i) and after multiplying by x²(x − 1)D/(νt), the rows b c^m (m ≤ 3), Δ_2, cΔ_2, b∘q have numerators t h·P_3 + x(x − 1)D·P_1 + x D h·P_0, a 7-dimensional space of polynomials of degree ≤ 7. Their images under A are known, with constants l, m, β′, σ, v′. A row whose numerator vanishes at c_{j+1}, …, c_11 and whose stage-12 entry is 0 has (ρA)_j = 0. This should give a triangular system for columns 11, 10, …, 7 in c_7..c_11, t, h.
2. Combine with T2, the Gauss conditions and stage 11. Look for a small closed subsystem; stages 3, 4, 5 with t give 4 equations in c_2..c_5, t.
3. Then D-c′, and then D-a/D-b with the same calculus. There μ_i = P̃(c_i)/π′(c_i), q_12 = 0 and x P̃ = (v_0 + v_1 x) n_2.

```json
{"session": 2, "item": "D", "verdict": "Session 1 re-derived, no error. Sub-case D-c with no weighted node at a Radau node: numerator of Delta_2 equals nu*t, closed rational forms for q, b, Delta_2 in terms of nodes and two quadratics t, h; quadrature reduces to 4 Gauss conditions; b_1 = 1/25 when Delta_2 vanishes at stage 1; rows 3-8 reduced to a square 18x18 polynomial system via an explicit triangular operator Theta. Not yet shown empty.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "in progress", "E": "open", "F": "open", "G": "open"},
 "next": "D", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 1: L2 (exact level-4 annihilator), L3 (dim D_j + dim Ann(E_j) = s − j − 1 + ι_j), L4 ((c − 1) b∘q = hΔ_2 and xP = h n_2), L5 (trichotomy D-a/D-b/D-c). I re-derived each. **[CHECKED]**, no error found.

- **L1.** τ = −(c_2²/2)e_2; Δ_{r,2} = b·(c^{r−1}q) = 0 for r ≤ 6; numerator degree 10 − 2 − 5 = 3 for μ. The stage-4 computation gives a_43 = c_4²(c_4 − c_3)/c_3² and a_42 = c_4²(3c_3 − 2c_4)/(2c_2c_3), consistent with the brief's "q_4 ≠ 0 iff c_4 ≠ 3c_3/2". The step A q = β(c − c_3)q uses only D_4 = span(e_2, q, cq) and (Aq)_2 = (Aq)_3 = 0.
  - Dependency to record: d_3 = κq − (c_2³/3)e_2 (no cq term) is Fang's Theorem 3(3), or follows from dim D_3 = 2, which is Fang's strict growth. It is not proved inside the project.
- **L2.** Δ_{2,11} = b_11(1 − c_11)²/2 recomputed from columns 11 of D(1) and of Δ_2. The eight rows b c^m (m ≤ 4), c^mΔ_2 (m ≤ 2) are independent on stages 2..12: by step (ii) of Theorem S the b-part is kD and stage 12 gives k = 0; then v(c)Δ_2 = 0 with Δ_2 nonzero on at least 7 distinct nodes gives v = 0. Hence dim D_4 ≤ 3. The degree reductions (deg ≤ 1 for Δ_3 and Δ_2A) use "x v − v′ of degree ≤ 3 vanishes at 7 nodes". Correct.
- **L3.** E_j = P_j(c) + D_j, and the bound ι_j ≤ 2j − 9 by positivity of ∫ x r². Correct. For j ≥ 5 it gives Theorem S without D(1).
- **L4.** The stage-12 entries of b∘q and b∘cq coincide because c_12 = 1. The nine-point identity c_iP(c_i) = h(c_i)n_2(c_i) with both sides of degree ≤ 4 is right; ω′(c_i) = c_iΠ′(c_i)/(c_i − 1) checked.
- **L5.** Counts dim Ann(E_5) = 6 − dim D_5 + ι_5 checked in the three cases. (x − kt)h = x(x − 1)v re-derived; both sides have degree ≤ 6 after multiplying by t, and there are 7 nodes.

The outputs of session 1's scripts were not given to me. Nothing below depends on them.

## 3. Work

### 3.0 A tool

**(PF)** If G has simple roots and deg F ≤ deg G − 2, then Σ_{G(r)=0} F(r)/G′(r) = 0. This is the sum of residues of F/G; complex roots are allowed.

### 3.1 N1: two general facts for case D with D(1) [PROOF]

**(i)** L4 at stage 11 reads (c_11 − 1) b_11 q_11 = h(c_11) Δ_{2,11}, and L2 gives Δ_{2,11} = b_11(1 − c_11)²/2. Since b_11 ≠ 0 and c_11 ≠ 1, q_11 = a_{11,2} = (c_11 − 1) h(c_11)/2.

**(ii)** The row cΔ_2 annihilates E_5, so (cΔ_2)A = Δ_2CA annihilates E_4 (module remark). Its stage-12 entry is 0. By L4(i), Δ_2CA = v″(c)Δ_2 with deg v″ ≤ 2 on stages ≥ 2. Both sides annihilate the vector 1, so the identity holds on all stages. Its stage-11 entry is c_12Δ_{2,12}a_{12,11} = 0 and Δ_{2,11} ≠ 0, so v″(c_11) = 0. ∎

### 3.2 Theorem T1 (closed forms in D-c under (G)) [PROOF]

Assume D-c and (G): D(c_i) ≠ 0 for i = 3..11. D(c_12) = D(1) = 1/126 ≠ 0 anyway.

**Step 0.** From t(c_i)q_i = c_iD(c_i) ≠ 0: t(c_i) ≠ 0 and q_i ≠ 0 for all i = 3..12. Then μ_i ≠ 0, so P(c_i) ≠ 0. Since c_iP(c_i) = h(c_i)n_2(c_i) (L4), h(c_i) ≠ 0 and n_2(c_i) ≠ 0 for i = 3..11. For i ≥ 3,

b_i = μ_i/q_i = P(c_i) t(c_i) / (c_i D(c_i) Π′(c_i)).

**Step 1 (Gauss conditions).** Let deg g ≤ 7. The order conditions give Σ_{i≥3} b_i c_i g(c_i) = ∫_0^1 x g, because stage 1 has node 0 and b_2 = 0. Apply (PF) to F = P t g (degree ≤ 12) and G = DΠ (degree 14, simple roots by (G)):

Σ_{i=3}^{12} P t g/(DΠ′) (c_i) + Σ_{k=1}^{4} P(ξ_k)t(ξ_k)g(ξ_k)/(D′(ξ_k)Π(ξ_k)) = 0.

Hence ∫_0^1 x g dx = Σ_k W_k g(ξ_k) for all deg g ≤ 7, with W_k = −P(ξ_k)t(ξ_k)/(D′(ξ_k)Π(ξ_k)).

- Taking g to be the cubic Lagrange polynomial ℓ_k of the ξ's gives W_k = ∫xℓ_k = w_k.
- ℓ_k² − ℓ_k is D times a quadratic and xD ⟂ P_3, so w_k = ∫xℓ_k² > 0.
- Conversely, every g ∈ P_7 is D g_1 + g_0 with deg g_1, deg g_0 ≤ 3, and both sides vanish on D g_1. So the quadrature conditions for polynomials vanishing at 0 are equivalent to

**(Ga)** P(ξ_k) t(ξ_k) = −w_k D′(ξ_k) Π(ξ_k), k = 1..4.

In particular t(ξ_k) ≠ 0 and P(ξ_k) ≠ 0, so gcd(t, D) = 1.

**Step 2 (n_2 = νt).** Δ_2 annihilates p(c)q for deg p ≤ 3 (a defect of degree ≤ 6). Stage 1 contributes nothing, and ω′(c_i) = c_iπ′(c_i), so

Σ_{i=3}^{11} n_2(c_i) D(c_i) p(c_i) / (t(c_i) π′(c_i)) = 0 for all p ∈ P_3. (∗)

*Generic case: deg t = 2 with simple roots ρ_1, ρ_2.* They are not nodes by Step 0 and may be complex. Apply (PF) to F = n_2Dp (degree ≤ 9) and G = tπ (degree 11): (∗) becomes

Σ_{k=1,2} n_2(ρ_k)D(ρ_k)p(ρ_k)/(t′(ρ_k)π(ρ_k)) = 0 for all p ∈ P_3.

Choosing p with p(ρ_1) = 1, p(ρ_2) = 0 and vice versa gives n_2(ρ_k)D(ρ_k) = 0. By Step 1, D(ρ_k) ≠ 0, so n_2(ρ_1) = n_2(ρ_2) = 0. Since deg n_2 ≤ 2, n_2 = νt.

*Degenerate cases*, with the same residue computation:

- t = t_2(x − ρ)²: the residue at the double pole is (n_2Dp/π)′(ρ)/t_2. Vanishing for all p forces (n_2D)(ρ) = (n_2D)′(ρ) = 0, hence n_2 = ν(x − ρ)².
- deg t = 1 with root ρ: F/G has degree −1, so the residue at infinity enters. (∗) reads n_2(ρ)D(ρ)p(ρ)/π(ρ) = [x²]n_2 · [x³]p. Taking p ∈ P_2 gives n_2(ρ) = 0; then p = x³ gives [x²]n_2 = 0. So n_2 = ν(x − ρ).
- t constant: (∗) says the eighth divided difference of n_2Dp on nine nodes vanishes. p = x² and p = x³ give [x²]n_2 = [x¹]n_2 = 0.

In all cases **n_2 = νt**, and ν ≠ 0 because Δ_2 ≠ 0.

**Step 3 (closed forms).** x P = h n_2 = νth. Substituting into Step 0 and into Δ_{2,i} = n_2(c_i)/ω′(c_i) gives the formulas in the STATE. Also:

- μ_i = ν t(c_i)h(c_i)/(c_iΠ′(c_i));
- η_i = Δ_{2,i}/b_i = c_i(c_i − 1)D(c_i)/(t(c_i)h(c_i)) for i = 3..11;
- x = 0 in xP = νth gives t(0)h(0) = 0;
- Δ_{2,1} = νt(0)/π(0), so branch (d1), t(0) = 0, is exactly Δ_{2,1} = 0.

**Step 4 (b_1).** Apply (PF) to F = Pt (degree ≤ 5) and G = xDΠ (15 simple roots):

Σ_{i≥3} b_i + P(0)t(0)/(D(0)Π(0)) + Σ_k P(ξ_k)t(ξ_k)/(ξ_kD′(ξ_k)Π(ξ_k)) = 0.

By (Ga) the last sum is −Σ_k w_k/ξ_k. With the cubic G_0 = (D(0) − D(x))/(xD(0)), which equals 1/ξ_k at ξ_k,

Σ_k w_k/ξ_k = ∫_0^1 xG_0 = 1 − (∫D)/D(0) = 1 − (1/630)(126/5) = 24/25.

So b_1 = 1 − Σ_{i≥3}b_i = 1/25 + (126/5)P(0)t(0)/Π(0). In branch (d1) this is b_1 = 1/25, the Radau weight.

**Step 5 (what is automatic).** With the closed forms:

- deg P ≤ 3 gives b·(c^mq) = 0 for m ≤ 5.
- Σ_{i≥3} μ_iq_ip(c_i) = Σ νhDp/Π′ is a ninth divided difference of a polynomial of degree ≤ 8, so the isotropy holds for deg p ≤ 2.
- deg n_2 ≤ 2 gives Δ_2·c^k = 0 for k ≤ 6.
- Δ_2·(pq) = Σ_{i=3}^{11} νDp/π′ = 0 for deg p ≤ 3.
- (c_i − 1)μ_i = h(c_i)Δ_{2,i} holds identically.

So among conditions not involving A, exactly (Ga), t(0)h(0) = 0 and the value of b_1 remain.

**Step 6 (stage 11).** N1(i) with q_11 = c_11D(c_11)/t(c_11) gives 2c_11D(c_11) = (c_11 − 1)t(c_11)h(c_11).

**Step 7 (signs).** By (Ga) and xP = νth, h(ξ_k) = −w_kξ_kD′(ξ_k)Π(ξ_k)/(νt(ξ_k)²). D′ alternates in sign along ξ_1 < … < ξ_4. Π(ξ_k) and Π(ξ_{k+1}) have opposite signs iff the number N_k of nodes c_3..c_11 in (ξ_k, ξ_{k+1}) is odd. So h changes sign between ξ_k and ξ_{k+1} iff N_k is even. A nonzero polynomial of degree ≤ 2 has at most two sign changes, so N_1, N_2, N_3 are not all even. ∎

**Count.** Data (c_3..c_11; t; h; ν) is 16 numbers. Conditions (Ga) (4), t(0)h(0) = 0 (1), stage 11 (1). Then c_2 = c_3t(c_3)/(2D(c_3)) (from q_3 = c_3²/(2c_2)) and b_1 are determined. This leaves a 10-parameter set of candidate triples (b, q, Δ_2) before any condition on the rest of A.

### 3.3 Theorem T2 (the first eight rows in D-c under (G)) [PROOF]

**Known images.** On stages i ≥ 3, with d_k = Ac^{k−1} − c^k/k:

- d_2 = 0, d_3 = κq_i, d_4 = (γ + εc_i)q_i, with κ = c_2² − 2c_2c_3/3 (L1).
- d_5 = δ(c_i)q_i with δ = δ_0 + δ_1x + δ_2x², since d_5 ∈ D_5 = span(e_2, q, cq, c²q).
- (Aq)_i = β(c_i − c_3)q_i.
- (A(cq))_i = (c_i − c_3)(s_0 + s_1c_i)q_i. Reason: A(cq) ∈ D_5, its stage-2 entry is 0, and its stage-3 entry is a_32c_2q_2 = 0 with q_3 ≠ 0.

**The map.** For a = Σ_{k≤3}a_kx^k and b = b_0 + b_1x put F = c·a(c) + b(c)q, a 12-vector. Then:

- F_1 = 0 and F_2 = c_2a(c_2).
- For j ≥ 3, F_j = c_jN(c_j)/t(c_j) with **N = a t + b D ∈ P_5**.
- Since gcd(t, D) = 1 (T1), the map (a, b) ↦ N is injective from the 6-dimensional space P_3 × P_1 into P_5, hence bijective.

Applying A and using the known images, for i ≥ 3,

Σ_{j=3}^{i−1} a_{ij}F_j = (AF)_i − a_{i2}F_2 = Â(c_i) + [G(c_i) − c_2a(c_2)] q_i,

where Â(x) = ∫_0^x s a(s)ds and G(x) = a_1κ + a_2(γ + εx) + a_3δ(x) + (x − c_3)(b_0β + b_1(s_0 + s_1x)). Multiply by t(c_i) and use t(c_i)q_i = c_iD(c_i). Define

**Θ(N) := t·Â + x D·(G − c_2a(c_2))**, a polynomial of degree ≤ 7 divisible by x.

Then for i = 3..12 and every N ∈ P_5:

**Θ(N)(c_i) = Σ_{j=3}^{i−1} m_{ij} N(c_j), with m_{ij} = t(c_i) c_j a_{ij}/t(c_j).** (T2)

**Consequences.**

- For i ≤ 8 the right side involves at most five point evaluations on the 6-dimensional space P_5. So (T2) says: Θ(N)(c_i) = 0 whenever N(c_3) = … = N(c_{i−1}) = 0. Equivalently Θ(π_{i−1}r) ≡ 0 mod xπ_i for deg r ≤ 8 − i. For i = 8: Θ(π_7) = const · xπ_8.
- The evaluations at c_3, …, c_{i−1} are independent on P_5, so the m_{ij}, and therefore a_{ij} for 3 ≤ j < i ≤ 8, are uniquely determined by Θ and the nodes.
- Conversely (T2) for i ≤ 8 is equivalent to the row conditions on 1, c, c², c³, c⁴, q, cq for rows 3..8.
- For i ≥ 9 the row has at least six free entries and (T2) only determines part of it.

**Checks done by hand.**

- Θ(D) = βx(x − c_3)D and Θ(xD) = x(x − c_3)(s_0 + s_1x)D vanish at c_3 identically.
- Θ(t)(c_3) = 0 is c_2 = c_3t(c_3)/(2D(c_3)), i.e. q_3 = c_3²/(2c_2). Θ(xt)(c_3) = (2c_3/3)Θ(t)(c_3).
- At i = 4, with ψ_i = t(c_i)/D(c_i) = c_i/q_i: N = D and N = t give β = (c_4ψ_4 − c_3ψ_3)/(2(c_4 − c_3)ψ_3). N = xt then gives ψ_4/ψ_3 = c_3²/(c_4(3c_3 − 2c_4)), which is session 1's formula for a_42/a_32. N = xD gives s_0 + s_1c_4 = c_3β. N = x²t reproduces the definition of γ + εc_4.

**Count [NEEDS COMPUTATION].** Unknowns: c_2, …, c_8 (7), t (3), γ, ε, β, s_0, s_1, δ_0, δ_1, δ_2 (8): 18. Equations: stage 3 gives 6, of which two are identically zero and one is a multiple of another, so 3; stages 4..8 give 5 + 4 + 3 + 2 + 1 = 15. Total 18. The equations are linear in the eight constants, so eliminating them leaves 10 equations in c_2..c_8, t. Script 2 tests independence through a Jacobian rank.

### 3.4 R6: a forced relation at degree 6 in D-c [SKETCH]

- ι_6 = 3. Since cD(c) ∈ D_5, the vectors cD(c), c²D(c) and I(c) (I = ∫_0^x sD) lie in D_6. They are independent on 11 distinct nodes, and ι_6 ≤ 3.
- By L3, dim D_6 = 12 − 7 + 3 − dim Ann(E_6) ≤ 7, because Δ_2 ∈ Ann(E_6).
- D_6 is spanned by e_2, c^mq (m ≤ 3), q², A(c²q), d_6. The generator list (products with a defect factor, A applied to D_5, and d_6) is the standard one; I did not write its proof out. Moreover d_6 ≡ t_2A(c²q) − I(c) mod D_5, from applying A to cD(c) = t(c)q + c_2D(c_2)e_2.
- So the eight vectors e_2, q, cq, c²q, c³q, q², A(c²q), I(c) are dependent. On weighted stages, dividing by q_i: α_1c_iD(c_i)/t(c_i) + α_2(A(c²q))_i/q_i + α_3I(c_i)t(c_i)/(c_iD(c_i)) = p_3(c_i) with deg p_3 ≤ 3.
- If α_2 = 0 this is the polynomial identity α_1x²D² + α_3It² − p_3xDt = const · Π, of degree 10. If α_2 ≠ 0 it determines A(c²q), which adds a right vector to T2 and one more constrained row.

## 4. Computations to run

### Script 1: the partial-fraction calculus of T1 (high-precision numerics, no tableau needed)

Purpose: for random nodes, random t, h, ν with t(0)h(0) = 0, define q, μ, b, Δ_2 by the closed forms and check Steps 1, 4, 5 of T1. These are checks of my algebra, not of the existence of a method.

```python
from mpmath import mp, mpf, polyroots, matrix, lu_solve
import random
mp.dps = 40
Dc = [mpf(1), -mpf(20)/9, mpf(5)/3, -mpf(10)/21, mpf(5)/126]
def pv(co, x):
    r = mpf(0)
    for a in co: r = r*x + a
    return r
D  = lambda x: pv(Dc, x)
dD = lambda x: 4*x**3 - mpf(20)/3*x**2 + mpf(10)/3*x - mpf(10)/21
xi = sorted([r.real for r in polyroots(Dc, maxsteps=500, extraprec=300)])
V = matrix(4, 4)
for m in range(4):
    for k in range(4): V[m, k] = xi[k]**m
w = lu_solve(V, matrix([mpf(1)/(m+2) for m in range(4)]))
w = [w[k] for k in range(4)]
print("Gauss weights > 0:", all(x > 0 for x in w),
      " exact to degree 7:", max(abs(sum(w[k]*xi[k]**m for k in range(4)) - mpf(1)/(m+2)) for m in range(8)),
      " sum w/xi - 24/25:", abs(sum(w[k]/xi[k] for k in range(4)) - mpf(24)/25))
random.seed(11)
for branch in ("d1", "d2"):
    while True:
        nodes = sorted(set(mpf(random.randint(30, 970))/1000 for _ in range(9)))
        if len(nodes) == 9: break
    nodes = nodes + [mpf(1)]                       # c_3..c_11, c_12 = 1
    rnd = lambda: mpf(random.randint(-900, 900))/317 + mpf(1)/7
    nu = rnd()
    if branch == "d1":                             # t(0) = 0
        t1, t2, h0, h1, h2 = rnd(), rnd(), rnd(), rnd(), rnd()
        t = lambda x: x*(t1 + t2*x); h = lambda x: h0 + h1*x + h2*x*x
        P = lambda x: nu*(t1 + t2*x)*h(x)
    else:                                          # h(0) = 0
        t0, t1, t2, h1, h2 = rnd(), rnd(), rnd(), rnd(), rnd()
        t = lambda x: t0 + t1*x + t2*x*x; h = lambda x: x*(h1 + h2*x)
        P = lambda x: nu*t(x)*(h1 + h2*x)
    def prod_except(x, pts, skip=None):
        r = mpf(1)
        for j, y in enumerate(pts):
            if j != skip: r *= (x - y)
        return r
    Pi  = lambda x: prod_except(x, nodes)
    dPi = [prod_except(nodes[i], nodes, i) for i in range(10)]
    dpi = [prod_except(nodes[i], nodes[:9], i) for i in range(9)]
    q  = [c*D(c)/t(c) for c in nodes]
    mu = [P(nodes[i])/dPi[i] for i in range(10)]
    b  = [mu[i]/q[i] for i in range(10)]
    d2 = [nu*t(nodes[i])/(nodes[i]*dpi[i]) for i in range(9)]
    d2_1 = nu*t(mpf(0))/prod_except(mpf(0), nodes[:9])
    scale = max(abs(x) for x in mu + b + d2)
    C1 = max(abs(sum(mu[i]*nodes[i]**m for i in range(10))) for m in range(6))
    C2 = max(abs(sum(mu[i]*q[i]*nodes[i]**m for i in range(10))) for m in range(3))
    C3a = max(abs((d2_1 if k == 0 else 0) + sum(d2[i]*nodes[i]**k for i in range(9))) for k in range(7))
    C3b = max(abs(sum(d2[i]*q[i]*nodes[i]**m for i in range(9))) for m in range(4))
    C4 = max(abs((nodes[i]-1)*mu[i] - h(nodes[i])*d2[i]) for i in range(9))
    W  = [-P(x)*t(x)/(dD(x)*Pi(x)) for x in xi]
    C5 = max(abs(sum(b[i]*nodes[i]**(m+1) for i in range(10)) - sum(W[k]*xi[k]**m for k in range(4))) for m in range(8))
    C7 = abs(sum(b) + P(mpf(0))*t(mpf(0))/(D(mpf(0))*Pi(mpf(0))) - sum(W[k]/xi[k] for k in range(4)))
    print(branch, "scale %.2e" % float(scale), ["%.1e" % float(x/scale) for x in (C1, C2, C3a, C3b, C4, C5, C7)])
```

Confirms: the first line prints True and two numbers below 1e-30; for both branches the seven scaled residuals (C1, C2, C3a, C3b, C4, C5, C7) are below 1e-25.

- C5 small means: the quadrature functional on x·P_7 equals the four-point functional with weights W_k, so the quadrature conditions are exactly W_k = w_k.
- C7 small confirms the b_1 formula.

Refutes: a residual of order 1 in C2 or C3b would contradict Step 5; in C5 or C7, Steps 1 and 4.

### Script 2: the count in T2 (exact)

Purpose: build the 36 equations Θ(N_k)(c_i) = Σ_j m_{ij}N_k(c_j) for i = 3..8, k = 1..6, in the 33 unknowns (c_2..c_8, t, the eight constants, fifteen m_{ij}). Check the three predicted trivial dependencies, and compute the rank of the Jacobian at random rational points.

```python
import sympy as sp, random
x = sp.Symbol('x'); R = sp.Rational
cs = sp.symbols('c2:9')                                  # c2,...,c8
c2 = cs[0]; node = {i: cs[i-2] for i in range(3, 9)}; c3 = node[3]
consts = sp.symbols('t0 t1 t2 ga ep be s0 s1 d0 d1 d2')
t0, t1, t2, ga, ep, be, s0, s1, d0, d1, d2 = consts
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
t = t0 + t1*x + t2*x**2
kap = c2**2 - 2*c2*c3/3
def Theta(a, b):
    Ahat = sum(a[k]*x**(k+2)/(k+2) for k in range(4))
    G = a[1]*kap + a[2]*(ga + ep*x) + a[3]*(d0 + d1*x + d2*x**2) + (x - c3)*(b[0]*be + b[1]*(s0 + s1*x))
    return t*Ahat + x*D*(G - c2*sum(a[k]*c2**k for k in range(4)))
basis = [([1,0,0,0],[0,0]), ([0,1,0,0],[0,0]), ([0,0,1,0],[0,0]),
         ([0,0,0,1],[0,0]), ([0,0,0,0],[1,0]), ([0,0,0,0],[0,1])]
N  = [sum(a[k]*x**k for k in range(4))*t + (b[0] + b[1]*x)*D for a, b in basis]
Th = [Theta(a, b) for a, b in basis]
m = {(i, j): sp.Symbol('m_%d_%d' % (i, j)) for i in range(4, 9) for j in range(3, i)}
eqs = [Th[k].subs(x, node[i]) - sum(m[i, j]*N[k].subs(x, node[j]) for j in range(3, i))
       for i in range(3, 9) for k in range(6)]
unk = list(cs) + list(consts) + list(m.values())
print(len(eqs), "equations,", len(unk), "unknowns")
print("identically zero:", [n for n, e in enumerate(eqs) if sp.expand(e) == 0], "(expected [4, 5])")
print("eq1 - (2 c3/3) eq0 == 0:", sp.expand(eqs[1] - 2*c3/3*eqs[0]) == 0)
J = sp.Matrix(eqs).jacobian(unk)
random.seed(7)
for trial in range(3):
    pt = {u: R(random.randint(-40, 40), random.randint(7, 23)) + R(1, 29) for u in unk}
    print("trial", trial, "Jacobian rank:", J.subs(pt).rank(), "(expected 33)")
```

Confirms: "36 equations, 33 unknowns"; identically zero [4, 5]; the dependency line prints True; rank 33 in each trial. Then the map defining the system for rows 3 to 8 is generically finite-to-one, which supports the count "18 independent equations in 18 unknowns".

Refutes: rank below 33 in all trials would mean a hidden dependency. Then rows 3 to 8 would leave a positive-dimensional family and the count in the STATE must be corrected.

Limitation: the rank is computed at random points, not on the solution set. It does not by itself prove that the solution set is finite.


---

<!-- session 3, 2026-12-09 11:14, 19 min -->

## 1. STATE

**Headline.** Case D is empty: no 12-stage method of order 9 has M = 0, b_2 = 0 as its only zero weight, and pairwise distinct weighted nodes. The proof is by hand, uses only rows 3, 4, 5 of the tableau, and does not need D(1). An exact script (Script A) is given as an independent check; nothing has been run.

**Established**

- **Lemma R (three rows) [PROOF].** Let x = c_2 ≠ 0 and let 0, u = c_3, v = c_4, w = c_5 be pairwise distinct. Suppose that for i = 3, 4, 5, with q_i = a_i2 and constants κ, γ, ε, β_0, β_1:
  - (Ac)_i = c_i²/2;
  - (Ac²)_i = c_i³/3 + κ q_i;
  - (Ac³)_i = c_i⁴/4 + (γ + ε c_i) q_i;
  - (Aq)_i = (β_0 + β_1 c_i) q_i.

  Then the four equations for row 5 are inconsistent. Their compatibility condition is (9/2)·u·w²·(3u − 2v)·(w − u)·(w − v)² = 0, and rows 3 and 4 force 3u ≠ 2v.
- **Theorem D [PROOF].** Case D is empty, with or without D(1). It rests on Theorem S at j = 4 and its variant without D(1) (both read by the second reader). No theorem of Fang is used: Lemma 8 is replaced by a two-line column argument.
- **Corollary D1 [PROOF]** (any number of stages). If M = 0, b_2 = 0, stages 3, 4, 5 are weighted with 0, c_3, c_4, c_5 distinct, and q = A e_2 is nonzero on at least three distinct weighted nodes, then D_4 is strictly larger than span(e_2, q, cq), so dim W_4 ≥ 3. This is the 13-stage sanity check: Khashin's family has dim W_4 = 3 and is not excluded. Twelve stages enter Theorem D only through the squeeze (dim D_4 ≤ 3).
- **Corollary D2 [PROOF, given Fang's Theorem 3(3) and Theorem 4, both unchecked].** A 12-stage method of order 9 with at most one zero weight has two weighted stages with the same node.
- **By-products [PROOF]**, independent of any case:
  - I(x) := ∫_0^x sD(s) ds = x²(x − 1)D′(x)/24;
  - the Gauss weights for the weight x on [0,1] satisfy w_k ξ_k (1 − ξ_k) D′(ξ_k)² = 1/126².

  They may help where the Radau rule appears (item C; M = 2, z = 3).
- **Sessions 1 and 2.** L1 to L5, N1, T1, T2 were re-derived where I needed them and found correct, apart from one typo and one overlooked condition (section 2). They now describe an empty case. Still reusable:
  - the partial-fraction calculus (PF);
  - dim D_j + dim Ann(E_j) = s − j − 1 + ι_j with ι_j ≤ 2j − 9;
  - the "three-row test" below.

**What this session changed.**

- Item D is settled. Session 2's "square 18 × 18 system" contains one equation, at stage 5, that involves neither t nor the eight constants. It factors completely, and every root is excluded by the hypotheses.
- A generic Jacobian rank (session 2's Script 2) could not have seen this.

**A tool for the other cases (three-row test).** In every case the first weighted rows have very few entries but must satisfy all the right-hand relations that the squeeze forces (A applied to c, c², c³ and to the generators of D_3, D_4). Write these out for the first three weighted rows before anything else.

**Agenda status**

- D: settled, empty (proof; Script A is the exact check).
- D2 (new, split from E): M = 0, z = 1 with a repeated weighted node. This is the rest of Fang's row "M = 0, z = 1". Open.
- A, B, C, E, F, G: open.

I put D2 before A because Lemma R and rows 3, 4 are fresh and apply directly; closing D2 would close a whole row of Fang's table.

**Where the next session should start (D2).** Assume M = 0, z = 1, so b_2 = 0, τ = −(c_2²/2)e_2 and q = A e_2 ∈ D_3.

1. Rows 3 and 4 as in the proof of Lemma R. They need d_3 ∈ span(e_2, q), which follows from dim D_3 = 2 (Fang's Theorem 1 if dim D_4 = 3; otherwise it must be argued).
2. Split by dim D_4.
   - **dim D_4 = 3.** If q is nonzero on two distinct node values, then D_4 = span(e_2, q, cq) and Lemma R leaves only c_5 ∈ {0, c_3, c_4}. Otherwise q lives on one node value; then c_4 = 3c_3/2, q_4 = 0, and Aq ∈ D_4 is a new generator. Treat these sub-cases one by one. Lemma 6 (no identical rows) removes several of them.
   - **dim D_4 ≥ 4.** Corollary 1 applies: Δ_r is carried by at most 4 − r node values with zero sums, hence by repeated nodes. With D(1): dim D_4 = 4, dim L_4 ≤ 2. Then apply the three-row test to rows 3 to 6 with the extra generator of D_4.
3. Then item A, starting with the three-row test on rows 4, 5, 6.

```json
{"session": 3, "item": "D", "verdict": "Case D (M=0, z=1, distinct weighted nodes) is empty, with or without D(1): rows 3-5 with stage order 2, d_3 = kappa q, d_4 in span(q, cq), Aq in span(q, cq) force 9u w^2 (3u-2v)(w-u)(w-v)^2 = 0 (u,v,w = c_3,c_4,c_5), impossible. Hand proof complete; exact check script given, not run. At any stage count the same lemma gives dim W_4 >= 3 in Khashin's setting, consistent with 13 stages.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "settled: empty (proof; exact check script given)", "D2": "open (new: M=0, z=1 with a repeated weighted node)", "E": "open", "F": "open", "G": "open"},
 "next": "D2", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 2: N1, T1 (closed forms in D-c under (G)), T2 (the operator Θ and the square count for rows 3 to 8).

- **N1 [CHECKED].** Δ_{2,11} = b_11(1 − c_11)²/2 recomputed from column 11; a_{11,2} = (c_11 − 1)h(c_11)/2 follows.
- **T1, Steps 0 to 4 [CHECKED].** Re-derived:
  - b_i = P t/(c D Π′) at c_i;
  - the residue identity giving (Ga);
  - n_2 = νt, including the three degenerate cases;
  - b_1 = 1/25 + (126/5)P(0)t(0)/Π(0).
- **[ERROR], minor (typo).** The STATE of session 2 writes the Gauss conditions as ν t(ξ_k)² h(ξ_k) = −w_k ξ_k² D′(ξ_k) Π(ξ_k). From (Ga) and xP = νth the factor is ξ_k, not ξ_k², as session 2's own Step 7 has it. With the identity of 3.4 the correct form is: D divides π − 126² ν D′ t² h.
- **[ERROR], gap in T1 Step 5.** "Exactly (Ga), t(0)h(0) = 0 and b_1 remain" overlooks Δ_2·(q∘q) = 0. The vector q∘q is an expression of degree 6, and Δ_2 annihilates E_6. With the closed forms this reads Σ_{i=3}^{11} c_i D(c_i)²/(t(c_i)π′(c_i)) = 0, and it is not automatic. It excludes branch (d1), t(0) = 0:
  - if t = t_2 x(x − ρ), (PF) applied to D²/(t_2(x − ρ)π) gives D(ρ) = 0, against gcd(t, D) = 1;
  - if t = t_2 x², the residue at 0 gives D(0) = 0;
  - if t = t_1 x, the sum equals 1/t_1 ≠ 0.

  This is now moot (the whole case is empty), but the condition type is worth remembering: Δ_2 applied to a product of two defects of total degree at most 6.
- **T2 [CHECKED]** (the formula). (AF)_i = Â(c_i) + G(c_i)q_i, F_j = c_j N(c_j)/t(c_j), m_ij = t(c_i) c_j a_ij / t(c_j): correct. The count "39 equations, 39 unknowns" for rows 3 to 8 is also correct as a count.
- **What the count hid.** Session 2 checked stage 4 by hand, not stage 5. At stage 5 the row has three entries and must satisfy the conditions from c, c², c³ and q, with κ, γ, ε, β already fixed by rows 3 and 4. That is one equation in c_3, c_4, c_5 alone (c_2 scales out). It is 9u·w²·(3u − 2v)·(w − u)·(w − v)² = 0 (section 3.1). So "not yet shown empty" becomes "empty", for D-a, D-b and D-c together.

Outputs of the earlier scripts were not given to me; nothing below depends on them.

## 3. Work

### 3.1 Lemma R (three rows) [PROOF]

**Statement.** As in the STATE: an explicit tableau, x = c_2 ≠ 0, with 0, u = c_3, v = c_4, w = c_5 pairwise distinct, q_i = a_i2 (so q_1 = q_2 = 0), and for i = 3, 4, 5:

- (R1) Σ_j a_ij c_j = c_i²/2;
- (R2) Σ_j a_ij c_j² = c_i³/3 + κ q_i;
- (R3) Σ_j a_ij c_j³ = c_i⁴/4 + (γ + ε c_i) q_i;
- (R4) Σ_j a_ij q_j = (β_0 + β_1 c_i) q_i.

Then there is a contradiction.

**Row 3** (one entry, a_32 = q_3).

- (R1): q_3 = u²/(2x) ≠ 0.
- (R2): κ = x² − 2xu/3, so x² − κ = 2xu/3.
- (R3): γ + εu = x³ − xu²/2.
- (R4): 0 = (β_0 + β_1 u) q_3, so β_0 = −β_1 u.

**Row 4** (entries q_4 = a_42 and a_43).

- (R1) and (R2) read x q_4 + u a_43 = v²/2 and (2xu/3) q_4 + u² a_43 = v³/3. Hence
  - a_43 = v²(v − u)/u²,
  - q_4 = v²(3u − 2v)/(2xu).
- (R4): a_43 q_3 = v²(v − u)/(2x) ≠ 0, and it must equal β_1(v − u)q_4. So q_4 ≠ 0, that is 3u ≠ 2v, and β_1 = u/(3u − 2v).
- (R3): (x³ − γ − εv) q_4 = v⁴/4 − a_43 u³ = v²(v − 2u)²/4. So γ + εv = x³ − x·u(v − 2u)²/(2(3u − 2v)).

Interpolating the two values, γ + εc = x³ − x G(c) with

G(c) = u[4u² − 3uv + (v − u)c] / (2(3u − 2v)).

Check: G(u) = u²/2 and G(v) = u(2u − v)²/(2(3u − 2v)).

**Row 5.** Put Y = x q_5, a = a_53, b = a_54. (R1) to (R3) are equations (1) to (3) as they stand; (R4), multiplied by x, is equation (4):

- (1) Y + u a + v b = w²/2
- (2) (2u/3) Y + u² a + v² b = w³/3
- (3) G(w) Y + u³ a + v³ b = w⁴/4
- (4) −[u(w − u)/(3u − 2v)] Y + (u²/2) a + [v²(3u − 2v)/(2u)] b = 0

In (4) I used x q_3 = u²/2 and x q_4 = v²(3u − 2v)/(2u). Note that x has disappeared.

*Eliminate a and b from (1), (2), (3).* The combination uv·(1) − (u + v)·(2) + (3) has no a and no b:

Y [G(w) − u(2u − v)/3] = w²[3w² − 4(u + v)w + 6uv]/12.

Since G(w) − u(2u − v)/3 = u[3(v − u)w + v(5u − 4v)]/(6(3u − 2v)), this is

**(I)** u R_1 Y = ½ w²(3u − 2v) P_1, with P_1 = 3w² − 4(u + v)w + 6uv and R_1 = 3(v − u)w + v(5u − 4v).

*Eliminate a and b from (1), (2), (4).* The combination (4) − v·(1) + [(2v − u)/(2u)]·(2) has no a and no b:

Y [−u(w − u)/(3u − 2v) − (u + v)/3] = (w²/(6u)) [(2v − u)w − 3uv].

The bracket on the left is −[3uw + uv − 2v²]/(3(3u − 2v)), so

**(II)** u R_2 Y = ½ w²(3u − 2v) P_2, with P_2 = (u − 2v)w + 3uv and R_2 = 3uw + uv − 2v².

*Compatibility.* R_2·(I) − R_1·(II) gives 0 = ½ w²(3u − 2v)(P_1R_2 − P_2R_1). Expanding in powers of w:

- P_1R_2 = 9u w³ − (12u² + 9uv + 6v²) w² + (14u²v + 4uv² + 8v³) w + 6u²v² − 12uv³
- P_2R_1 = (−3u² + 9uv − 6v²) w² + (−4u²v − 5uv² + 8v³) w + 15u²v² − 12uv³
- P_1R_2 − P_2R_1 = 9u[w³ − (u + 2v)w² + (2uv + v²)w − uv²] = **9u(w − u)(w − v)²**

So (9/2)·u·w²·(3u − 2v)·(w − u)·(w − v)² = 0. But u ≠ 0, w ≠ 0, 3u ≠ 2v, w ≠ u, w ≠ v. Contradiction. ∎

**Checks done by hand.**

- At w = v both (I) and (II) give Y = v²(3u − 2v)/(2u) = x q_4, as they must (row 5 equal to row 4 is a solution).
- At (x, u, v, w) = (1, 2, 4, 1): P_1R_2 − P_2R_1 = 27·(−18) − 18·(−18) = −162 = 9·2·(−1)·9. Solving (1), (2), (4) gives Y = 1/2; solving (1), (2), (3) gives Y = 3/4.
- The row-4 formula q_4 = 0 ⟺ c_3 = 2c_4/3 is the classical condition for a_42 = 0 with stage order 3 at stage 4.

### 3.2 Theorem D: case D is empty [PROOF]

**Hypotheses.** s = 12, order 9, τ = Ac − c²/2 vanishes on every weighted stage (M = 0), b_2 = 0 is the only zero weight, and the nodes c_1 = 0, c_3, …, c_12 are pairwise distinct. D(1) is not assumed.

**Step 1 (basics).**

- τ_1 = 0 and τ_2 = −c_2²/2, so τ = −(c_2²/2)e_2.
- c_2 ≠ 0: otherwise (Ac)_3 = a_32 c_2 = 0 ≠ c_3²/2.
- So e_2 ∈ D_2, q = A e_2 ∈ D_3, and c^m q is a defect of degree 3 + m.
- Hence μ = b∘q annihilates c^m for m ≤ 5. It lives on stages 3..12, which have distinct nodes, and μ_3 = b_3 c_3²/(2c_2) ≠ 0. So μ, and therefore q, is nonzero on at least 7 distinct nodes.
- In particular e_2, q, cq are independent, and so are q, cq, c²q on the weighted stages.

**Step 2 (dim D_4 = 3; this is Corollary 3 of the note, re-derived).** Suppose dim D_4 ≥ 4.

- *If Δ_1 = 0.* Theorem S at j = 4 gives dim L_4 ≤ 2. So v(c_i)Δ_{2,i} = 0 for i ≥ 2 with some nonzero v of degree ≤ 2. Also Δ_{2,2} = b·(cq) − 0 = 0. Since weighted nodes are distinct, Δ_2 lives on stage 1 and at most two further stages, all at distinct nodes. It annihilates 1, c, c², so Δ_2 = 0. Then column 11 of Δ_1 = 0 and of Δ_2 = 0 gives b_12 a_{12,11} = b_11(1 − c_11) = b_11(1 − c_11²)/2, with c_12 = 1 from column 12. Hence b_11(1 − c_11)² = 0, which contradicts b_11 ≠ 0 and c_11 ≠ c_12.
- *If Δ_1 ≠ 0.* The nine rows b c^m (m ≤ 4) and Δ_1 c^m (m ≤ 3) annihilate D_4 on stages 2..12, a space of rows of dimension at most 7. Two independent relations (u_k(c) b + v_k(c) Δ_1 = 0) have u_k = k_k D by step (ii) of Theorem S. A combination has u = 0 and v ≠ 0 with deg v ≤ 3. And Δ_{1,2} = b·q = 0. So Δ_1 lives on stage 1 and at most three further stages at distinct nodes. It annihilates 1, c, c², c³, so Δ_1 = 0, a contradiction.

So dim D_4 ≤ 3, and by Step 1, **D_4 = span(e_2, q, cq)**.

**Step 3 (the four relations).** On the weighted stages i ≥ 3:

- (R1) holds because τ_i = 0.
- d_3 = Ac² − c³/3 ∈ D_3 ⊂ D_4, so d_3 = κ′e_2 + (κ_0 + κ_1 c)q. Also c∘d_3 ∈ D_4, so κ_1 c²q ∈ span(e_2, q, cq). By Step 1 this forces κ_1 = 0. This gives (R2). Neither Fang's Theorem 3(3) nor strict growth is needed here.
- d_4 = Ac³ − c⁴/4 ∈ D_4 gives (R3).
- Aq ∈ D_4, and (Aq)_2 = 0 = q_2, gives (R4).

**Step 4.** Stages 3, 4, 5 are weighted, and 0, c_3, c_4, c_5 are pairwise distinct. Lemma R applies and gives a contradiction. ∎

**Where 12 stages is used.** Only in Step 2 (the bound s − 6 = 6 of the squeeze, and 11 − 4 = 7 without D(1)). Steps 1, 3, 4 hold for any s.

### 3.3 Corollaries

**Corollary D1 [PROOF]** (any s; the 13-stage sanity check). Under the hypotheses listed in the STATE, D_4 ≠ span(e_2, q, cq). Otherwise Steps 3 and 4 apply verbatim; Step 3 needs q nonzero on three distinct weighted nodes. Hence dim D_4 ≥ 4 and dim W_4 ≥ 3.

- At 13 stages with distinct weighted nodes the squeeze allows dim D_4 = 4. Khashin's family has dim W_4 = 3, exactly the smallest value Lemma R permits. So the argument does not exclude it, and it explains the observed value 3.
- At 12 stages the squeeze forbids 4 and Lemma R forbids 3.

**Corollary D2 [PROOF, given Fang's Theorem 3(3) and Theorem 4, unchecked].** If a 12-stage method of order 9 has z ≤ 1, then two weighted stages share a node.

- z = 1 and distinct weighted nodes: Theorem 3(3) gives M = 0 and puts the zero weight at stage 2. That is case D, which is empty.
- z = 0 and distinct weighted nodes: Theorem 3(3) gives M = 0, Theorem 4 gives M = 1.

**Effect on Fang's table.** Row "M = 0, z = 1" survives only with a repeated weighted node (item D2). Fang's substitution (21), (22) for the distinct-node case has no solutions at 12 stages.

### 3.4 Two identities for the Radau quartic [PROOF]

**(a)** I(x) = ∫_0^x sD(s) ds = x²(x − 1)D′(x)/24.

- Both sides equal x⁶/6 − (4/9)x⁵ + (5/12)x⁴ − (10/63)x³ + (5/252)x²; expanded by hand, Script B repeats it.
- Consequences: I(0) = I(1) = 0. For deg g ≤ 2, with Ĝ = ∫_0^x g, ∫_0^1 x²(1 − x)D′ g = −24∫_0^1 I g = 24∫_0^1 xD·Ĝ = 0. So D′ is orthogonal to P_2 for the weight x²(1 − x).

**(b)** w_k ξ_k (1 − ξ_k) D′(ξ_k)² = 1/126², where w_k are the weights of the 4-point Gauss rule for the weight x on [0,1].

- Let L_k = D/(x − ξ_k), a cubic. The rule is exact for x·g with g = (1 − x)D′L_k (degree 7), and g(ξ_j) = δ_jk(1 − ξ_k)D′(ξ_k)². So w_k(1 − ξ_k)D′(ξ_k)² = ∫_0^1 x(1 − x)D′L_k.
- Write L_k = L_k(0) + x g_2 with deg g_2 ≤ 2. By (a) the second part integrates to zero.
- ∫_0^1 x(1 − x)D′ = −∫_0^1 (1 − 2x)D = −1/630, and L_k(0) = −D(0)/ξ_k = −5/(126 ξ_k).
- The product is 5/(126·630·ξ_k) = 1/(126² ξ_k). ∎

A numerical look by hand: ξ_1 ≈ 0.1398 gives w_1 ≈ 0.0312, which is ξ_1 times the Radau weight 0.2231.

### 3.5 First remarks for D2 [SKETCH]

In M = 0, z = 1 with repeated weighted nodes, Step 1 of Theorem D still gives τ = −(c_2²/2)e_2 and q ∈ D_3, and row 3 is unchanged.

- If d_3 ∈ span(e_2, q), row 4 has the formulas of 3.1, provided c_4 ∉ {0, c_3}. The case c_4 = c_3 gives rows 3 and 4 identical, and c_4 = 0 gives row 4 equal to row 1; Fang's Lemma 6 forbids both.
- Lemma R then excludes "dim D_4 = 3, q nonzero on two node values, c_5 ∉ {0, c_3, c_4}".
- What remains for dim D_4 = 3: c_5 = c_3 or c_5 = c_4 (a repeated node already among stages 3, 4, 5), c_5 = 0, or q carried by one node value (c_4 = 3c_3/2).
- For dim D_4 ≥ 4, Corollary 1 puts Δ_r on repeated nodes with zero sums.

None of this is worked out.

## 4. Computations to run

### Script A: exact check of Lemma R

Purpose: derive rows 3 and 4 from the raw conditions (R1) to (R4) without using my formulas, form the 4 × 4 augmented matrix of row 5, and factor its determinant.

```python
import sympy as sp, random
x, u, v, w = sp.symbols('x u v w')
a32, a42, a43, a52, a53, a54 = sp.symbols('a32 a42 a43 a52 a53 a54')
kap, ga, ep, b0, b1 = sp.symbols('kap ga ep b0 b1')
c = {2: x, 3: u, 4: v, 5: w}
row = {3: {2: a32}, 4: {2: a42, 3: a43}, 5: {2: a52, 3: a53, 4: a54}}
q = {2: sp.Integer(0), 3: a32, 4: a42, 5: a52}          # q_i = a_i2, q_2 = 0
def conds(i):
    r, ci = row[i], c[i]
    S = lambda f: sum(r[j]*f(j) for j in r)
    return [S(lambda j: c[j]) - ci**2/2,                            # (R1)
            S(lambda j: c[j]**2) - ci**3/3 - kap*q[i],              # (R2)
            S(lambda j: c[j]**3) - ci**4/4 - (ga + ep*ci)*q[i],     # (R3)
            S(lambda j: q[j]) - (b0 + b1*ci)*q[i]]                  # (R4)
sol = {}
sol[a32] = sp.solve(conds(3)[0], a32)[0]
sol[kap] = sp.solve(conds(3)[1].subs(sol), kap)[0]
sol.update(sp.solve([e.subs(sol) for e in conds(4)[:2]], [a42, a43], dict=True)[0])
sol.update(sp.solve([conds(3)[2].subs(sol), conds(4)[2].subs(sol)], [ga, ep], dict=True)[0])
sol.update(sp.solve([conds(3)[3].subs(sol), conds(4)[3].subs(sol)], [b0, b1], dict=True)[0])
print("a43 =", sp.factor(sol[a43]))
print("a42 =", sp.factor(sol[a42]))
print("b1  =", sp.factor(sol[b1]), "  b0 + b1*u =", sp.simplify(sol[b0] + sol[b1]*u))
E5 = [sp.together(e.subs(sol)) for e in conds(5)]
unk = [a52, a53, a54]
M = sp.Matrix([[sp.diff(e, t) for t in unk] + [e.subs({t: 0 for t in unk})] for e in E5])
print("row 5 linear in its entries:",
      all(sp.simplify(sp.diff(e, s, t)) == 0 for e in E5 for s in unk for t in unk))
print("det of augmented 4x4 matrix =", sp.factor(M.det()))
random.seed(3)
done = 0
while done < 6:
    vals = {s: sp.Rational(random.randint(-40, 40), random.randint(1, 9)) for s in (x, u, v, w)}
    xs, us, vs, ws = (vals[s] for s in (x, u, v, w))
    if 0 in (xs, us, vs, ws) or len({us, vs, ws}) < 3 or 3*us == 2*vs:
        continue
    Mn = M.subs(vals)
    print("ranks (coefficients, augmented):", Mn[:, :3].rank(), Mn.rank(), "(expected 3 4)")
    done += 1
```

Confirms Lemma R (and with it Theorem D) if:

- a43 = v²(v − u)/u², a42 = v²(3u − 2v)/(2ux) up to the way sympy writes signs, b1 = u/(3u − 2v), and b0 + b1·u = 0;
- the linearity line prints True;
- the factored determinant contains w only through the factors w², (w − u) and (w − v)², and every other factor is a rational constant or a power of x, u, v, (u − v), (3u − 2v);
- the six random instances print ranks 3 and 4.

Refutes: any further factor involving w in the determinant (for instance an irreducible polynomial in u, v, w), or augmented rank 3 at an admissible random point. Then row 5 would be solvable on a hypersurface and case D would be open again.

### Script B: the two identities of 3.4 (exact)

```python
import sympy as sp
x, s, xi = sp.symbols('x s xi'); R = sp.Rational
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
I = sp.integrate((s*D.subs(x, s)), (s, 0, x))
print("(a) I - x^2 (x-1) D'/24 =", sp.expand(I - x**2*(x - 1)*sp.diff(D, x)/24))
print("int_0^1 D =", sp.integrate(D, (x, 0, 1)), "(expected 1/630)")
print("x D orthogonal to P_3:", [sp.integrate(x*D*x**k, (x, 0, 1)) for k in range(4)])
Lk = sp.cancel((D - D.subs(x, xi))/(x - xi))            # equals D/(x - xi_k) when D(xi_k) = 0
J = sp.integrate(sp.expand(x*Lk), (x, 0, 1))            # = w_k D'(xi_k) at a root xi_k
expr = sp.expand(xi*(1 - xi)*sp.diff(D, x).subs(x, xi)*J - R(1, 15876))
print("(b) remainder mod D(xi):", sp.rem(expr, D.subs(x, xi), xi))
```

Confirms: (a) prints 0; the integral is 1/630; the orthogonality list is [0, 0, 0, 0]; (b) prints 0. Here w_k = J(ξ_k)/D′(ξ_k), so a zero remainder is the identity w_k ξ_k(1 − ξ_k)D′(ξ_k)² = 1/15876 at each root.

Refutes: any nonzero output in (a) or (b).

### Calibration on Khashin's tableau (for whoever has the coefficients; no script, since I have no file)

On Khashin's 13-stage tableau, with q = column 2:

1. Rows 3 and 4 should satisfy a_43 = c_4²(c_4 − c_3)/c_3² and a_42 = c_4²(3c_3 − 2c_4)/(2c_2c_3).
2. On the weighted stages 3..13, at least one of the vectors Aq and Ac³ − c⁴/4 should lie outside span(q, cq).

Item 2 is what Corollary D1 predicts. If both vectors were in the span to rounding accuracy, Lemma R would be contradicted by a known method, and the proof above would have to be wrong.


---

<!-- session 4, 2026-12-09 11:24, 10 min -->

## 1. STATE

**Headline.** Item D2 (M = 0, z = 1, a repeated weighted node) is split by dim D_4. The half with dim D_4 = 3 is now reduced to one rigid configuration, called (α): c_4 = c_5 = 2c_3, with rows 3, 4, 5 explicit up to one parameter. Every other configuration with dim D_4 = 3 is empty. (α) itself is not closed, and nothing has been run.

**Established this session** (x = c_2, u = c_3, v = c_4, w = c_5, q = A e_2)

- **Lemma N [PROOF]** (any s, any node pattern). Δ_1 and Δ_2 cannot both vanish. Three-line proof, so this half of Fang's Lemma 8 no longer has to be cited.
- **Lemma I [PROOF, given Butcher 1985]**. A 12-stage method of order 9 has no two identical rows, c_2 ≠ 0 and c_3 ≠ 0. This replaces the citation of Fang's Lemma 6.
- **Lemma R⁺ [PROOF]**. Session 3's Lemma R extended to the degenerate values of c_5.
  - c_5 = 0 gives row 5 = row 1.
  - c_5 = c_3 gives row 5 = row 3.
  - c_5 = c_4 ≠ 2c_3 gives row 5 = row 4.
  - c_5 = c_4 = 2c_3 leaves a one-parameter family for row 5.
- **Lemma β [PROOF]**. If q is carried by a single node value, then c_4 = 3c_3/2 and row 5 is unique: x·a_52 = w²(2w − 3u)²/(2u²). This forces c_5 ∈ {0, u, 3u/2}, and each value duplicates an earlier row. This branch is empty.
- **Theorem D2.1 [PROOF, given Fang's Theorem 1 (strict growth D_3 ≠ D_4) and Butcher's bound]**. In the row M = 0, z = 1 at 12 stages, dim D_4 = 3 forces (α):
  - c_4 = c_5 = 2c_3 and D_4 = span(e_2, q, cq);
  - Aq = (c_3 − c)∘q on all stages;
  - a_32 = u²/(2x), a_42 = −2u²/x, a_43 = 4u;
  - a_52 = Y/x, a_53 = 4(u² − Y)/(3u), a_54 = (2u² + Y)/(6u), with Y ≠ −2u².
- **Proposition 5 [PROOF]** (level 5 in (α)). Neither g = A(cq) nor d_5 = Ac⁴ − c⁵/5 lies in F = ℝe_2 + {f(c)∘q}. Both are detected by Λ(w) = w_4 q_5 − w_5 q_4, and Λ(d_5 + (2xu/5) g) = 0. Hence dim D_5 ≥ 5 as soon as q is nonzero on three node values.
- **Proposition 6 [PROOF]** (row 6 in (α)). c_6 ∉ {0, u}. If c_6 = 2u then a_65 = 0 and row 6 has the shape of row 5 with its own parameter. Otherwise row 6 is unique, with x·a_62 = −c_6²(c_6 − 2u)/(2u) ≠ 0, so q is nonzero on three node values.
- **Corollary D2.2 [PROOF, given Theorem S and Corollary 1]**. In the row M = 0, z = 1 with D(1), either (α) holds or all of the following hold:
  - dim D_4 ∈ {4, 5};
  - Δ_2 ≠ 0 is carried by at most two node values among stages 3..11, with zero sum on each;
  - c_11 = 1, or stage 11 has a same-node partner that carries Δ_2.
- **Remark μ [PROOF]**. The row μ = b∘q annihilates E_5 and μA annihilates E_4. These are extra rows for the squeeze in this row of the table.

**What this session changed.** D2 is now two items.

- D2a (dim D_4 = 3): reduced to (α); (α) is open.
- D2b (dim D_4 ≥ 4): open; only Corollary D2.2 is known.

The level-4 "three-row test" is exhausted: in (α) rows 5, 6, 7, … satisfy all level-4 relations. A kill of (α) has to come from levels 5 and 6.

**Calibration (13 stages).** Theorem D2.1 does not use the stage count except through "no identical rows"; its real hypothesis is dim D_4 = 3. Every known 13-stage set has dim D_4 = 4, so none is touched. Twelve stages matter only through the squeeze: at 12 stages dim D_4 ≥ 4 costs concentration of Δ_2, which Khashin's family (Δ_2 on 11 stages) does not have.

**Agenda status**

- D: settled, empty (session 3; re-derived here).
- D2a: in progress. Reduced to (α).
- D2b: open.
- A, B, C, E, F, G: open.

**Where the next session should start: (α) with D(1).**

1. Level 5. Δ_2 ≠ 0 gives dim D_5 ≤ 6. With q on three or more node values, dim D_5 ∈ {5, 6}.
   - dim D_5 = 6: dim L_5 = 1, so Δ_2 sits on one node value with zero sum, and Δ_3, Δ_2A are multiples of Δ_2.
   - dim D_5 = 5: D_5 = span(e_2, q, cq, c²q, g) and d_5 = θ(c)q − (2xu/5)g mod e_2. If dim L_5 = 2 then μ ∈ L_5 (section 3.7), so a_{12,2} = 0.
2. Level 6. dim D_6 ≤ 7, while D_6 contains e_2, q, cq, c²q, c³q, g, cg, q∘q, d_5, c·d_5, Ag, A(c²q), A·d_5, d_6. Write the forced relations on rows 3 to 7, using Proposition 6, and look for an equation free of the unknown constants, as in Lemma R.
3. Then D2b, with the three-row test on D_4 = span(e_2, q, cq, one more generator) and Corollary D2.2.

```json
{"session": 4, "item": "D2", "verdict": "Session 3 re-derived, no error in Lemma R or Theorem D. Row M=0, z=1 with dim D_4 = 3 is reduced to one rigid configuration (alpha): c_4 = c_5 = 2 c_3, rows 3-5 explicit with one parameter, Aq = (c_3 - c) q; the branch with q on one node value (c_4 = 3c_3/2) is empty; in (alpha) A(cq) and d_5 are outside span(e_2, f(c)q), so dim D_5 >= 5 when q meets three nodes. (alpha) not closed; exact check script given, not run.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: D2a (dim D_4 = 3) reduced to configuration (alpha), open; D2b (dim D_4 >= 4) open", "E": "open", "F": "open", "G": "open"},
 "next": "D2", "all_settled": false}
```

## 2. Check of the previous session

Main claim of session 3: Lemma R, and with it Theorem D (case D is empty).

- **Lemma R [CHECKED].** I recomputed every line.
  - Row 3: q_3 = u²/(2x), κ = x² − 2xu/3, γ + εu = x³ − xu²/2, β_0 = −β_1u.
  - Row 4: a_43 = v²(v − u)/u², q_4 = v²(3u − 2v)/(2xu), β_1 = u/(3u − 2v), and G(c).
  - Row 5: the two eliminations. The coefficients of a and b cancel in uv·(1) − (u + v)·(2) + (3) and in (4) − v·(1) + [(2v − u)/(2u)]·(2).
  - The expansions of P_1R_2 and P_2R_1 and the factorisation 9u(w − u)(w − v)² are correct.
- **Theorem D [CHECKED].**
  - Step 1: μ = b∘q is nonzero on at least 7 nodes.
  - Step 2: both branches. Δ_{2,2} = b·(cq) = 0 and Δ_{1,2} = b·q = 0 are right.
  - Step 3: κ_1 = 0 from c∘d_3 ∈ D_4, and the e_2-component of Aq vanishes.
  - Step 4 follows. I found no error.
- **Remark on Step 2.** The column-11 argument "Δ_1 = Δ_2 = 0 forces c_11 = c_12" needs distinct nodes, which case D has. Lemma N below removes that restriction.
- **[ERROR], minor, in session 3's plan for D2.** It says "dim D_4 ≥ 4. … With D(1): dim D_4 = 4". Theorem S with dim L_4 ≥ 1 gives only dim D_4 ≤ 5. The value 5 (Δ_2 on one node value, Δ_3 and Δ_4 multiples of Δ_2) is not excluded by anything written so far. Corollary D2.2 states it correctly.
- **Section 3.5 of session 3 [CHECKED and completed].** The list "c_5 ∈ {0, c_3, c_4} or q on one node value" was right. Sections 3.2 to 3.4 below settle each item.

Outputs of Scripts A and B of session 3 were not given to me. Nothing below depends on them; Script C repeats what I need.

## 3. Work

### 3.0 Setting

Row sums hold (c = A1). Throughout: x = c_2, u = c_3, v = c_4, w = c_5, q = A e_2 (so q_1 = q_2 = 0), Y_i = x q_i. The first-column entry a_i1 never enters the relations (c_1 = 0, q_1 = 0) and is fixed by the row sum. So two rows with the same node and the same entries in columns ≥ 2 are identical.

**Lemma I [PROOF, given Butcher's bound].** A 12-stage explicit method of order 9 has no two identical rows; c_2 ≠ 0; and if τ_3 = 0 then c_3 ≠ 0.

*Proof.*
- If rows i < k coincide, the stage values coincide. Delete stage k, add column k to column i and b_k to b_i. The result is an 11-stage method with the same output, which contradicts Butcher (1985).
- c_2 = 0 makes row 2 equal to row 1.
- If c_3 = 0 and τ_3 = 0 then a_32 c_2 = 0, so a_32 = 0 and row 3 equals row 1. ∎

**Lemma N [PROOF]** (any s). For an explicit method with Σb_i = 1 and Σb_ic_i = 1/2, Δ_1 and Δ_2 are not both zero.

*Proof.*
- (Δ_2 − Δ_1)_j = Σ_{i>j} b_i(c_i − 1)a_ij + b_j(1 − c_j)²/2.
- If both rows vanish, downward induction on j gives b_j(1 − c_j)² = 0 for every j: the sum is zero once c_i = 1 on all weighted i > j.
- Then all weight sits at c = 1 and b·c = 1 ≠ 1/2. ∎

The same formula gives, under D(1) with b_12 ≠ 0 (so c_12 = 1): **Δ_{2,11} = b_11(1 − c_11)²/2**.

**Hypotheses (H)** for sections 3.1 to 3.6, purely algebraic:

- x ≠ 0, and τ_i = 0 for i = 3, 4, 5, 6;
- d_3 = Ac² − c³/3 ∈ span(e_2, q);
- the space V = span(e_2, q, cq, Aq, d_4) has dimension at most 3, where d_4 = Ac³ − c⁴/4;
- rows 1, 3, 4, 5, 6 are pairwise different.

In the row M = 0, z = 1 of Fang's table with dim D_4 = 3, (H) holds:

- b_2 = 0, because τ_2 = −x²/2 ≠ 0;
- τ = −(x²/2)e_2, so e_2 ∈ D_2 and q ∈ D_3;
- V ⊂ D_4;
- dim D_3 = 2 by strict growth (Fang, Theorem 1), so D_3 = span(e_2, q);
- Lemma I gives the rest.

### 3.1 Rows 3 and 4 [PROOF]

From session 3, using only (R1), (R2) and u ≠ 0:

- q_3 = u²/(2x) and κ = x² − 2xu/3;
- a_43 = v²(v − u)/u² and q_4 = v²(3u − 2v)/(2xu).

If v = u this is row 3. If v = 0 it is row 1. So v ∉ {0, u} and a_43 ≠ 0.

**Dichotomy.** Either cq ∉ span(e_2, q), which is branch (i), or q is carried by the single node value u, which is branch (β).

### 3.2 Branch (i): Lemma R⁺ [PROOF]

Here V = span(e_2, q, cq), so (R3) and (R4) of Lemma R hold on stages ≥ 3. Row 4 gives q_4 ≠ 0, β_1 = u/(3u − 2v) and G as in session 3.

For row 5, the system (1) to (4) of session 3 is equivalent to (1), (2), (I), (II). The combinations have coefficients free of w, and (3), (4) enter with coefficient 1. Here

- (I) u R_1 Y = ½w²(3u − 2v)P_1,
- (II) u R_2 Y = ½w²(3u − 2v)P_2,

for every w, and (1), (2) determine (a_53, a_54) from Y, because uv(v − u) ≠ 0.

- **w ∉ {0, u, v}:** impossible (Lemma R).
- **w = 0:** R_1 = v(5u − 4v) and R_2 = v(u − 2v) do not vanish together, since that would give v = 0. So Y = 0, then a_53 = a_54 = 0, and row 5 = row 1.
- **w = u:** R_1 = (3u − 2v)(2v − u), P_1 = u(2v − u), R_2 = (3u − 2v)(u + v), P_2 = u(u + v).
  - If 2v ≠ u, (I) gives Y = u²/2. If u + v ≠ 0, (II) gives the same. Both exceptions together would give v = 0.
  - So Y = x q_3, then (1), (2) give a_53 = a_54 = 0, and row 5 = row 3.
- **w = v:** R_1 = P_1 = v(2u − v) and R_2 = P_2 = 2v(2u − v).
  - If v ≠ 2u, then Y = v²(3u − 2v)/(2u) = x q_4, and (1), (2) give (a_53, a_54) = (a_43, 0). Row 5 = row 4.
  - If v = 2u, both (I) and (II) are void.

So only **w = v = 2u** survives. Then 3u − 2v = −u, q_4 = −2u²/x, a_43 = 4u, β_1 = −1, G(c) = u(2u − c)/2, and (1), (2) give, with Y = x q_5 free,

a_53 = 4(u² − Y)/(3u), a_54 = (2u² + Y)/(6u).

Y = −2u² is row 4, so it is excluded.

Checks by hand:
- (3): u³a_53 + 8u³a_54 = (4u²/3)(u² − Y) + (4u²/3)(2u² + Y) = 4u⁴ = w⁴/4, and G(2u) = 0.
- (4): uY + (2u/3)(u² − Y) − (u/3)(2u² + Y) = 0.

### 3.3 Branch (β): Lemma β [PROOF]

q is carried by the node value u, so q_4 = 0 and v = 3u/2. Then a_43 = 9u/8. Put p = Aq.

- p_3 = 0 and p_4 = a_43 q_3 = 9u³/(16x) ≠ 0, so p ∉ span(e_2, q).
- Hence V = span(e_2, q, p), and d_4 = δ′e_2 + γq + εp.
- Stage 3: γ = x³ − xu²/2.
- Stage 4: u³a_43 = v⁴/4 + εp_4, that is 72u⁴/64 = 81u⁴/64 + ε·9u³/(16x), so ε = −xu/4.

Row 5, with a = a_53, b = a_54 and p_5 = a u²/(2x):

- (1) Y + ua + (3u/2)b = w²/2
- (2) (2u/3)Y + u²a + (9u²/4)b = w³/3
- (3′) (u²/2)Y + (9u³/8)a + (27u³/8)b = w⁴/4

Scaled to u = 1, the determinant is 27/32 − 9/8 + 3/8 = 3/32 ≠ 0. Cramer's numerator for Y is (3w²/64)(2w − 3)². Hence

**Y = w²(2w − 3u)²/(2u²)**, and (a, b) are unique.

Since q lives on node u only, either w = u or Y = 0, so w ∈ {u, 0, 3u/2}. By uniqueness:

- w = u gives (Y, a, b) = (u²/2, 0, 0), which is row 3;
- w = 0 gives (0, 0, 0), which is row 1;
- w = 3u/2 gives (0, 9u/8, 0), which is row 4.

Each contradicts (H). Branch (β) is empty. ∎

### 3.4 Theorem D2.1 [PROOF, given Fang's Theorem 1 and Butcher's bound]

**Statement.** Under (H), in particular for a 12-stage method of order 9 with M = 0, z = 1 and dim D_4 = 3:

- c_4 = c_5 = 2c_3;
- V = span(e_2, q, cq), which equals D_4 in the 12-stage case;
- rows 3, 4, 5 are as in 3.2, with Y ≠ −2u²;
- d_3 = κq − (x³/3)e_2;
- **Aq = (u − c)∘q on all stages**;
- d_4 = [x³ − xu(2u − c)/2]∘q − (x⁴/4)e_2.

*Proof.* 3.1 gives the dichotomy, 3.3 removes (β), and 3.2 leaves (α). The identity for Aq holds at stages 1 and 2 because both sides vanish there. ∎

**Remarks.**

- Stages 4 and 5 form a twin at node 2c_3 with different q. This is consistent with Theorem D, since case D has distinct nodes.
- At level 4, (α) is not contradictory: rows 5 and 6 (section 3.6) satisfy all of (R1) to (R4), and later rows have more entries than equations.

### 3.5 Proposition 5: level 5 in (α) [PROOF]

Let F = ℝe_2 + {f(c)∘q}. Every w ∈ F has Λ(w) := w_4q_5 − w_5q_4 = 0, because stages 4 and 5 share a node.

- g = A(cq):
  - g_4 = a_43·u·q_3 = 2u⁴/x;
  - g_5 = a_53·u·q_3 + a_54·2u·q_4 = −(2u²/(3x))(u² + 2Y);
  - Λ(g) = −2u⁴(Y + 2u²)/(3x²) ≠ 0.
- d_5 = Ac⁴ − c⁵/5:
  - d_{5,4} = x⁴q_4 − 12u⁵/5;
  - d_{5,5} = x⁴q_5 + 4u⁵/15 + 4u³Y/3;
  - Λ(d_5) = 4u⁵(Y + 2u²)/(15x) ≠ 0.
- Λ(d_5 + (2xu/5)g) = 0.

So g ∉ F and d_5 ∉ F. Since g and d_5 lie in D_5:

- D_5 ⊇ span(e_2, q, cq, c²q) ⊕ ℝg;
- **dim D_5 ≥ 5 whenever q is nonzero on three node values**;
- if dim D_5 = 5 (and q on three node values), d_5 = θ(c)q − (2xu/5)g mod e_2 with deg θ ≤ 2.

Both tests fail in the same way: they would force Y = −2u², which is row 5 = row 4. ∎

### 3.6 Proposition 6: row 6 in (α) [PROOF]

Let w = c_6, Y = x q_6, a = a_63, B = a_64 + a_65, d = a_65, and Y_5 = x q_5. Stages 4 and 5 share a node, so (R1) to (R3) involve only Y, a, B, and (I) holds with v = 2u:

3u²(w − 2u)Y = −(3/2)u w²(w − 2u)².

**If w ≠ 2u:**

- Y = −w²(w − 2u)/(2u);
- a = w²(w − u)/(3u²);
- B = w²(w − u)/(12u²);
- (R4) reads a u²/2 − 2u²(B − d) + dY_5 = (u − w)Y, so d = w²(w − u)(w − 2u)/(2u(2u² + Y_5)).

Checks: (1) gives w²/2, (2) gives w³/3, (3) gives w²[(w − 2u)²/4 + u(w − u)] = w⁴/4.

- w = 0 gives the zero row, which is row 1.
- w = u gives Y = u²/2 and a = B = d = 0, which is row 3.

Both are excluded. For w ∉ {0, u, 2u}, q_6 ≠ 0 at a third node value.

**If w = 2u:**

- Y is free, a = 4(u² − Y)/(3u), B = (2u² + Y)/(6u);
- (R4) reduces to d(2u² + Y_5) = 0, so a_65 = 0.

Row 6 then has the shape of row 5 with parameter Y_6 ∉ {−2u², Y_5}: a triple node. ∎

### 3.7 With D(1): Corollary D2.2 and the next step

**Corollary D2.2 [PROOF, given Theorem S and Corollary 1].** Take M = 0, z = 1 and D(1).

- Δ_2 ≠ 0 by Lemma N.
- Δ_{2,2} = b·(cq) = 0 and Δ_{2,12} = 0.
- Δ_2 restricted to stages 2..12 is nonzero: a row carried by stage 1 alone cannot annihilate the vector 1.
- So dim L_4 ≥ 1 and dim D_4 ≤ 5.
- If dim D_4 = 3, Theorem D2.1 gives (α).
- If dim D_4 ≥ 4, Corollary 1 puts Δ_2 on at most two node values among stages 3..11 (plus stage 1 if one of them is 0), with zero sum on each.
- Δ_{2,11} = b_11(1 − c_11)²/2. So either c_11 = 1 = c_12, or stage 11 carries Δ_2 and has a partner at the same node. ∎

**Remark μ [PROOF].** For f ∈ E_5 the vector q∘f is a defect of degree ≤ 8, so μ·f = 0 with μ = b∘q. Hence μc^m annihilates D_j for m ≤ 5 − j, and μA annihilates D_4.

**In (α) with D(1) [SKETCH].**

- dim L_5 ≥ 1, so dim D_5 ≤ 6.
- Let dim D_5 = 5 and dim L_5 = 2. Then Ann(D_5) on stages 2..12 has dimension 6 and equals span(b c^m, m ≤ 3) ⊕ L_5. So μ = u(c)b + λ with λ ∈ L_5 and deg u ≤ 3.
- Pair with c·p(c), deg p ≤ 4.
  - μ gives 0.
  - λ gives 0: Δ_2 sees degree ≤ 6, Δ_3 degree ≤ 5, and Δ_2A sees A(cp) ∈ E_6.
  - What is left is ∫_0^1 x u p = 0 for all such p, so u = 0.
- Hence μ ∈ L_5. Since every row of L_5 vanishes at stage 12, a_{12,2} = 0.

Not yet done: the case dim L_5 = 1, the case dim D_5 = 6, and all of level 6.

## 4. Computations to run

### Script C: exact check of sections 3.2, 3.3, 3.5, 3.6

Purpose: derive everything from the raw relations (R1) to (R4), without using my formulas.

```python
import sympy as sp
R = sp.Rational
x, u, v, w, Y = sp.symbols('x u v w Y')
a32, a42, a43, a52, a53, a54, a62, a63, a64, a65 = sp.symbols('a32 a42 a43 a52 a53 a54 a62 a63 a64 a65')
kap, ga, ep, b0, b1 = sp.symbols('kap ga ep b0 b1')

def conds(ci, r, c, q, qi):
    S = lambda f: sum(r[j]*f(j) for j in r)
    return [S(lambda j: c[j]) - ci**2/2,                         # (R1)
            S(lambda j: c[j]**2) - ci**3/3 - kap*qi,             # (R2)
            S(lambda j: c[j]**3) - ci**4/4 - (ga + ep*ci)*qi,    # (R3)
            S(lambda j: q[j]) - (b0 + b1*ci)*qi]                 # (R4)

c = {2: x, 3: u, 4: v}
q = {2: sp.Integer(0), 3: a32, 4: a42}
e3 = conds(u, {2: a32}, c, q, a32)
e4 = conds(v, {2: a42, 3: a43}, c, q, a42)
sol = {a32: sp.solve(e3[0], a32)[0]}
sol[kap] = sp.solve(e3[1].subs(sol), kap)[0]
sol.update(sp.solve([e.subs(sol) for e in e4[:2]], [a42, a43], dict=True)[0])
sol.update(sp.solve([e3[2].subs(sol), e4[2].subs(sol)], [ga, ep], dict=True)[0])
sol.update(sp.solve([e3[3].subs(sol), e4[3].subs(sol)], [b0, b1], dict=True)[0])

def row5(c5, extra=None):
    E = conds(c5, {2: a52, 3: a53, 4: a54}, c, q, a52)
    return [sp.together(e.subs(sol).subs(extra or {})) for e in E]

print("== 3.2: degenerate values of c5 ==")
for name, c5 in (("c5=0", sp.Integer(0)), ("c5=u", u), ("c5=v", v)):
    E = row5(c5)
    s12 = sp.solve(E[:2], [a53, a54], dict=True)[0]
    r3, r4 = [sp.factor(sp.together(e.subs(s12))) for e in E[2:]]
    print(name, "\n  (R3) residual:", r3, "\n  (R4) residual:", r4)
    print("  a52 from (R3):", [sp.factor(t) for t in sp.solve(r3, a52)],
          " from (R4):", [sp.factor(t) for t in sp.solve(r4, a52)])
print("  reference: a32 =", sol[a32], " a42 =", sp.factor(sol[a42]), " a43 =", sp.factor(sol[a43]))

al = {v: 2*u}
E = row5(v, al)
s12 = sp.solve(E[:2], [a53, a54], dict=True)[0]
print("alpha: residuals of (R3),(R4):", [sp.simplify(e.subs(s12)) for e in E[2:]], "(expected [0, 0])")
r5 = {k: sp.factor(val.subs(a52, Y/x)) for k, val in s12.items()}
print("alpha row 5:", r5, " a42 =", sp.factor(sol[a42].subs(al)), " a43 =", sp.factor(sol[a43].subs(al)),
      " b1 =", sp.factor(sol[b1].subs(al)), " b0 =", sp.factor(sol[b0].subs(al)))

print("== 3.3: branch beta ==")
be = {v: R(3, 2)*u}
q3, A43, vb = sol[a32], sp.factor(sol[a43].subs(be)), R(3, 2)*u
print("a42 =", sp.simplify(sol[a42].subs(be)), " a43 =", A43)
g2, e2 = sp.symbols('g2 e2')
G2 = sp.solve(x**3*q3 - u**4/4 - g2*q3, g2)[0]
E2 = sp.solve(u**3*A43 - vb**4/4 - e2*A43*q3, e2)[0]
print("gamma =", sp.factor(G2), " epsilon =", sp.factor(E2))
eqs = [x*a52 + u*a53 + vb*a54 - w**2/2,
       x**2*a52 + u**2*a53 + vb**2*a54 - w**3/3 - sol[kap]*a52,
       x**3*a52 + u**3*a53 + vb**3*a54 - w**4/4 - G2*a52 - E2*a53*q3]
sb = sp.solve(eqs, [a52, a53, a54], dict=True)
print("number of solutions:", len(sb), "  x*a52 =", sp.factor(x*sb[0][a52]))
for w0 in (sp.Integer(0), u, vb):
    print("  c5 =", w0, "->", [sp.simplify(sb[0][t].subs(w, w0)) for t in (a52, a53, a54)])

print("== 3.5: level 5 in alpha ==")
Am = {(3, 2): sol[a32], (4, 2): sol[a42].subs(al), (4, 3): sol[a43].subs(al),
      (5, 2): Y/x, (5, 3): r5[a53], (5, 4): r5[a54]}
cc = {2: x, 3: u, 4: 2*u, 5: 2*u}
qq = {2: sp.Integer(0), 3: Am[(3, 2)], 4: Am[(4, 2)], 5: Am[(5, 2)]}
rw = lambda i, f: sum(Am[(i, j)]*f(j) for j in range(2, i))
g = {i: rw(i, lambda j: cc[j]*qq[j]) for i in (4, 5)}
d5 = {i: rw(i, lambda j: cc[j]**4) - cc[i]**5/5 for i in (4, 5)}
Lam = lambda t: sp.factor(t[4]*qq[5] - t[5]*qq[4])
print("Lambda(g)  =", Lam(g))
print("Lambda(d5) =", Lam(d5))
print("Lambda(d5 + (2xu/5) g) =", sp.simplify(Lam(d5) + R(2, 5)*x*u*Lam(g)))

print("== 3.6: row 6 in alpha ==")
E6 = conds(w, {2: a62, 3: a63, 4: a64, 5: a65}, {2: x, 3: u, 4: v, 5: v},
           {2: sp.Integer(0), 3: a32, 4: a42, 5: Y/x}, a62)
E6 = [sp.together(e.subs(sol).subs(al)) for e in E6]
s6 = sp.solve(E6, [a62, a63, a64, a65], dict=True)
print("generic c6: solutions", len(s6), {k: sp.factor(val) for k, val in s6[0].items()})
E6t = [sp.together(e.subs(w, 2*u)) for e in E6]
s6t = sp.solve(E6t, [a63, a64, a65], dict=True)
print("c6 = 2u:", {k: sp.factor(val) for k, val in s6t[0].items()} if s6t else "no solution")
```

**Confirms** the claims if all of the following hold.

- **3.2**
  - c5 = 0: both residuals are a52 times a nonzero factor. The factors are, up to units, v(5u − 4v) and v(u − 2v). Both solve lists are [0].
  - c5 = u: both solve lists are [u²/(2x)]. The (R3) residual carries the factor (u − 2v) and the (R4) residual the factor (u + v).
  - c5 = v: both residuals carry the factor (2u − v), and both solve lists give the printed a42.
  - Reference values: a42 = v²(3u − 2v)/(2ux) and a43 = v²(v − u)/u², up to sign conventions.
  - alpha: residuals [0, 0]; a53 = 4(u² − Y)/(3u), a54 = (Y + 2u²)/(6u), a42 = −2u²/x, a43 = 4u, b1 = −1, b0 = u.
- **3.3**
  - a42 = 0, a43 = 9u/8, gamma = x(2x² − u²)/2, epsilon = −ux/4.
  - One solution, with x·a52 = w²(2w − 3u)²/(2u²).
  - The three rows are [0, 0, 0], [u²/(2x), 0, 0], [0, 9u/8, 0].
- **3.5**
  - Lambda(g) = −2u⁴(Y + 2u²)/(3x²).
  - Lambda(d5) = 4u⁵(Y + 2u²)/(15x).
  - The combination is 0.
- **3.6**
  - Generic c6: one solution, with a62 = −w²(w − 2u)/(2ux), a63 = w²(w − u)/(3u²), a65 = w²(w − u)(w − 2u)/(2u(Y + 2u²)), a64 + a65 = w²(w − u)/(12u²).
  - c6 = 2u: a65 = 0, a63 = 4(u² − x·a62)/(3u), a64 = (2u² + x·a62)/(6u), with a62 free.

**Refutes:**

- In 3.2: a residual for c5 ∈ {0, u, v} whose a52-root differs from the row-1, row-3 or row-4 value, or which vanishes identically for some v ≠ 2u. Then another degenerate configuration survives and Theorem D2.1 is incomplete.
- In 3.3: more than one solution, or a different polynomial for x·a52. Branch (β) would have to be redone.
- In 3.5: Lambda(g) or Lambda(d5) identically zero. Proposition 5 would be false.

### Calibration on known 13-stage tableaus (for whoever has the files; no script, since I have none)

1. On every known 13-stage set with z = 1 (Khashin's family): confirm that dim span(e_2, q, cq, Aq, d_4) = 4 on all stages. Theorem D2.1 says the value 3 would force c_4 = c_5 = 2c_3, which Khashin's nodes do not satisfy. A value of 3 would contradict the theorem.
2. On all 13-stage sets: check the general formula Δ_{2,12} = b_12(1 − c_12)²/2 for the stage before the last. It needs only D(1) and b_13 ≠ 0.


---

<!-- session 5, 2026-12-09 11:38, 14 min -->

## 1. STATE

**Headline.** Configuration (α) (M = 0, z = 1, dim D_4 = 3, c_4 = c_5 = 2c_3) is not closed, but under D(1) its level 5 is now fully determined. dim D_5 = 6 is impossible, so dim D_5 = 5 whenever q meets three node values. The fifth-order defect d_5 then has a closed form with no free constant. (α) splits into two branches by the support of Δ_2: (S) spread and (C) concentrated. No script output was given to me; nothing below depends on one.

Notation: x = c_2, u = c_3, q = A e_2, μ = b∘q, g = A(cq), δ = q_5 − q_4 ≠ 0. Rows live on stages 2..12.

**Established this session**

- **Lemma R re-derived independently [CHECKED].** Two new closed forms (III), (IV) for row 5 give S_3T_4 − S_4T_3 = 9u(w−u)(w−v)², and every degenerate case of Lemma R⁺ follows from them. One unstated step of session 4 (q_4 ≠ 0 in branch (i)) is filled in.
- **Theorem 5A [PROOF, given Theorem S and D2.1].** In (α) with D(1): dim D_5 ≤ 5. If q is nonzero on three node values (true when c_6 ≠ 2u), then D_5 = span(e_2, q, cq, c²q, g), and Ann(D_5) is 6-dimensional, equal to span(b c^m, m ≤ 3) plus a 2-dimensional space containing Δ_2, cΔ_2, Δ_3, Δ_2A and μ.
- **Dichotomy [PROOF]** (same hypotheses).
  - **(S)** Δ_2 meets at least two node values. Then μ = ℓ(c)Δ_2 with ℓ ≠ 0 of degree ≤ 1.
  - **(C)** Δ_2 sits on one node value λ. Then Δ_3 and Δ_2A lie in span(Δ_2, μ).
- **Theorem 5B [PROOF]** (branch (S)).
  - a_{12,2} = 0 and ℓ(0)Δ_{2,1} = 0.
  - Ann(D_5) = span(b c^m, m ≤ 3) ⊕ span(Δ_2, cΔ_2), and Ann(D_4) = span(b c^m, m ≤ 4) ⊕ span(Δ_2, cΔ_2, c²Δ_2).
  - Δ_3, Δ_2A are (degree ≤ 1)×Δ_2; Δ_4, Δ_2CA and μA are (degree ≤ 2)×Δ_2.
  - The twin functional Λ = q_5 e_4 − q_4 e_5 equals δ·U(c) b + v(c)Δ_2, with U an explicit quartic depending only on 2u and deg v ≤ 2.
  - Hence on the stages 3, 6, 7, …, 12: v(c_i) q_i = −δ ℓ(c_i) U(c_i). Off the twin, q is a rational function of the node.
- **Proposition 5C [PROOF]** (level 5, no free constant). If dim D_5 = 5 and c_6 ∉ {2u}, then on all stages
  d_5 = [x⁴ + (2xu/5)(c² − 2u²)] q − (2xu/5) g − (x⁵/5) e_2.
  This is a fifth universal linear relation (R5) on every row. Row 6 satisfies it identically in c_6.
- **Proposition 5D [PROOF]** (branch (C)). The last carrier of Δ_2 is the last stage m with c_m ≠ 1, and λ = c_m. If Δ_2 has exactly two carriers j < m, they agree on E_6, q vanishes on every stage after m, and A_j − A_m = ρΔ_2 + σμ with σ ≠ 0.
- **Remark [PROOF]**: with Y_i = x q_i, the relations (R1)–(R5) do not contain x, and are homogeneous in u. The row algebra of (α) can be done at x = u = 1.

**What this session changed.** D2a is now three sub-branches:

- **(S)**: Khashin-like on the adjoint side, with the b-side parametrised by ℓ, v, δ and the nodes.
- **(C)**: third-set-like.
- **(T)**: q on only two node values, so c_6 = 2u is a triple node and a later stage has node u. Nothing is proved about (T) beyond dim D_5 ∈ {4, 5}.

I looked for a local contradiction and counted that none exists at level 5: each row k ≥ 7 has k − 2 unknowns against 5 equations. None exists at level 6 on stages ≤ 9 either. A kill of (α) must combine the row side with the b-side; this is a count, not a proof that (α) is non-empty.

**Calibration (13 stages).** Theorem 5A uses 12 stages exactly once: dim D_5 = 6 leaves a 5-dimensional annihilator, which forces Δ_2 onto one node. At 13 stages the annihilator of a 6-dimensional D_5 has dimension 6, and the same argument gives a prediction instead: in Khashin's family b∘(A e_2) = (linear in c) × Δ_2 on stages 2..13. This agrees with the known a_{13,2} = 0, and it is testable (section 4, calibration).

**Agenda status**

- D: settled, empty (session 3; re-derived twice).
- D2a: in progress; reduced to (S), (C), (T), with five constant-free row relations.
- D2b (dim D_4 ≥ 4): open.
- A, B, C, E, F, G: open.

**Where the next session should start: branch (S).**

1. Write the b-side in closed form, as session 2 did for case D-c. The unknowns are ℓ (2), v (3), δ, the nodes, and the two weights b_4, b_5. The conditions are:
   - ω = Δ_2/b = −δU/v and q = ℓω off the twin;
   - Δ_2 kills degree ≤ 6, μ kills degree ≤ 5, b q² kills degree ≤ 2;
   - q_3 = u²/(2x), q_6 = −c_6²(c_6 − 2u)/(2ux), q_12 = 0, Δ_{2,11} = b_11(1 − c_11)²/2.
   
   Count unknowns against equations.
2. Use the output of Script E part 3 (row 7 from (R1)–(R5)) to compare q_7 with the rational form R(c_7).
3. Then (C) with two carriers (Proposition 5D), then (T), then D2b.

```json
{"session": 5, "item": "D2", "verdict": "Session 4 re-derived by an independent route, no error. In configuration (alpha) with D(1): dim D_5 <= 5 (the value 6 is impossible at 12 stages), d_5 has a closed form with no free constant, and (alpha) splits into (S) Delta_2 spread, where b∘q = (linear in c) x Delta_2, a_{12,2} = 0 and q is a rational function of the node off the twin, and (C) Delta_2 on one node value. (alpha) not closed; scripts given, not run.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: D2a reduced to sub-branches (S), (C), (T) of configuration (alpha), each open; D2b (dim D_4 >= 4) open", "E": "open", "F": "open", "G": "open"},
 "next": "D2", "all_settled": false}
```

## 2. Check of the previous session

Main claim of session 4: Theorem D2.1 (dim D_4 = 3 forces (α)), resting on Lemma R⁺ and Lemma β.

**Lemma R and R⁺ [CHECKED, by a different route].** I solved (R1), (R2) of row 5 for a = a_53, b = a_54 in terms of Y = x q_5 (with v = c_4, w = c_5):

- b = [w²(2w − 3u) + 2uY] / (6v(v − u)),
- a = −[w²(2w − 3v) + 2(3v − 2u)Y] / (6u(v − u)).

The constants from rows 3 and 4 are β_1 = u/(3u − 2v) and (γ + εc − x³)/x = −u²/2 − u(v − u)(c − u)/(2(3u − 2v)). Substituting into (R3) and (R4) gives two equations linear in Y:

- (III) u·T_3·Y = ½ w²(3u − 2v)·S_3, with T_3 = 3(v − u)w + v(5u − 4v) and S_3 = 3w² − 4w(u + v) + 6uv;
- (IV) 2u·T_4·Y = w²(3u − 2v)·S_4, with T_4 = 3uw + v(u − 2v) and S_4 = 3uv − w(2v − u).

Expanding, S_3T_4 − S_4T_3 = 9u[w³ − (u + 2v)w² + (2uv + v²)w − uv²] = 9u(w − u)(w − v)². This is session 3's factorisation. The degenerate cases agree with session 4:

- w = 0: T_3 = v(5u − 4v) and T_4 = v(u − 2v).
- w = u: T_3 = (2v − u)(3u − 2v), S_3 = u(2v − u), and (IV) gives 2u·u(u + v)(3u − 2v)·Y = u²(3u − 2v)·u(u + v).
- w = v: T_3 = S_3 = v(2u − v) and T_4 = S_4 = 2v(2u − v). Both equations are void exactly when v = 2u.

**Rows of (α) [CHECKED].** Rows 4 and 5 satisfy (R1)–(R4) by direct substitution. For row 5, the formulas for a and b above at v = w = 2u give 4(u² − Y)/(3u) and (2u² + Y)/(6u).

**Proposition 5 [CHECKED].** g_4, g_5, d_{5,4}, d_{5,5}, Λ(g), Λ(d_5) and the vanishing combination were recomputed and agree.

**Proposition 6 [CHECKED].** (III) at v = 2u reads 3u²(w − 2u)Y = −(3/2)u w²(w − 2u)². I verified (R1) and (R4) for the generic row 6.

**Small gap filled.** Branch (i) of session 4 asserts "row 4 gives q_4 ≠ 0" without the reason. Here it is: if q_4 = 0, then (R4) at stage 4 reads a_43 q_3 = 0, so v²(v − u) = 0, which is excluded.

**Section 3.7 sketch of session 4 [CHECKED and completed]**: see Theorem 5A and 5B below. I found no error in session 4.

## 3. Work

### 3.0 Setting and a pairing lemma

Assume (α) of Theorem D2.1, D(1), and 12 stages. Then b_12 ≠ 0 (otherwise deleting stage 12 gives 11 stages) and c_12 = 1. Every Δ_r, and every row (row)·A, vanishes at stage 12. From session 4: Δ_2 ≠ 0 on stages 2..12; μ = b∘q annihilates E_5; μ_3 ≠ 0 and μ_4 ≠ 0, at the distinct nodes u and 2u.

**Lemma P [PROOF]** (step (ii) of Theorem S, isolated). Let ρ = u(c)·b + λ on stages 2..12, with deg u ≤ d ≤ 3. Suppose ρ and λ both give 0 on every vector c·p(c) with deg p ≤ d. Then u = 0.

*Proof.* Pair with c·u(c). The quadrature conditions (degree 2d + 1 ≤ 8; stage 1 contributes 0) give ∫_0^1 x u(x)² dx = 0. ∎

The rows Δ_2, cΔ_2, Δ_3, Δ_2A and μ all vanish on c·p(c) with deg p ≤ 3: the degrees needed are at most 6, 6, 5, A(cp) ∈ E_5, and 5.

### 3.1 Theorem 5A: dim D_5 ≤ 5 [PROOF, given Theorem S]

**Statement.** In (α) with D(1), dim D_5 ≤ 5. If q is nonzero on at least three node values, then dim D_5 = 5 and D_5 = span(e_2, q, cq, c²q, g).

*Proof.*

- The rows b c^m (m ≤ 3), Δ_2, cΔ_2, Δ_3, Δ_2A and μ annihilate D_5 (Theorem S (i), the module remark, Remark μ).
- The four rows b c^m and Δ_2 are independent (Theorem S (ii)). So dim D_5 ≤ 11 − 5 = 6.
- Suppose dim D_5 = 6. Then Ann(D_5) = span(b c^m, Δ_2).
  - μ = u·b + ρΔ_2, and Lemma P gives u = 0. So μ = ρΔ_2 with ρ ≠ 0.
  - cΔ_2 = u′·b + λΔ_2, and Lemma P gives u′ = 0. So (c_i − λ)Δ_{2,i} = 0, hence (c_i − λ)μ_i = 0 for i ≥ 2.
  - Stages 3 and 4 then give u = λ = 2u, which is false.
- Lower bound: g ∉ ℝe_2 + {f(c)q} (Proposition 5), and q, cq, c²q are independent when q meets three node values. ∎

This is the only place where the stage count 12 enters. At 13 stages Ann(D_5) would have dimension 12 − 6 = 6 and the argument gives no contradiction.

**Other generators of D_5.** With D_4 = span(e_2, q, cq): A d_4, A(c d_3), c d_4 and A²q = u(u − c)q − g all lie in span(e_2, q, cq, c²q, g). The only further generator is d_5.

### 3.2 The dichotomy [PROOF]

Assume dim D_5 = 5. Then Ann(D_5) has dimension 6.

**Case (b): μ ∈ span(b c^m, Δ_2).** By Lemma P, μ = ρΔ_2 with ρ ≠ 0. Then cΔ_2 = cμ/ρ is not in span(b c^m, Δ_2): otherwise Lemma P gives (c − λ′)μ = 0, which fails at stages 3 and 4. So Ann(D_5) = span(b c^m) ⊕ span(Δ_2, cΔ_2).

**Case (a): otherwise.** Ann(D_5) = span(b c^m) ⊕ span(Δ_2, μ). By Lemma P, cΔ_2 = λΔ_2 + νμ.

- (a1) ν ≠ 0: μ = (c − λ)Δ_2/ν, and again Ann(D_5) = span(b c^m) ⊕ span(Δ_2, cΔ_2).
- (a2) ν = 0: Δ_2 is carried by the single node value λ on stages 2..12.

In (b) and (a1), Δ_2 is nonzero at stages 3 and 4, because μ is. So:

- **(S) = (b) ∪ (a1)** holds exactly when Δ_2 meets two or more node values on stages 2..12. Then **μ = ℓ(c)Δ_2**, with ℓ ≠ 0 of degree ≤ 1 and ℓ(u)ℓ(2u) ≠ 0.
- **(C) = (a2)** holds exactly when Δ_2 meets one node value. Then Δ_3 = αΔ_2 + α′μ and Δ_2A = βΔ_2 + β′μ, and stage 12 gives α′q_12 = β′q_12 = 0. ∎

### 3.3 Theorem 5B: branch (S) [PROOF]

Assume (S) and that q meets three node values.

1. **a_{12,2} = 0**, since μ_12 = ℓ(1)Δ_{2,12} = 0.
2. **ℓ(0)Δ_{2,1} = 0.** Indeed 0 = μ·1 = Σ_{i≥2} ℓ(c_i)Δ_{2,i} = Δ_2·ℓ(c) − ℓ(0)Δ_{2,1}, and Δ_2 kills ℓ(c).
3. **Level 5.** Δ_3 = ℓ_3(c)Δ_2 and Δ_2A = m(c)Δ_2 on stages 2..12, with degrees ≤ 1 (3.2 and Lemma P).
4. **Level 4.** Δ_2 is nonzero wherever μ is, so it meets three node values, and Δ_2, cΔ_2, c²Δ_2 are independent. Theorem S at j = 4 gives dim L_4 ≤ 3, and dim Ann(D_4) = 8. Hence
   **Ann(D_4) = span(b c^m, m ≤ 4) ⊕ span(Δ_2, cΔ_2, c²Δ_2).**
   Every row on stages 2..12 that vanishes at stage 2 and is orthogonal to q and cq has the form u(c)b + v(c)Δ_2 with deg u ≤ 4 and deg v ≤ 2.
5. **Adjoint identities.** For a row that kills c·p(c) with deg p ≤ 3 and vanishes at stage 12, step (ii) of Theorem S gives u = kD and then k = 0. This applies to Δ_4 and Δ_2CA, so Δ_4 = v_4(c)Δ_2 and Δ_2CA = v_3(c)Δ_2, with degrees ≤ 2. Consequently μA = ℓ_0Δ_2A + ℓ_1Δ_2CA = n(c)Δ_2 with deg n ≤ 2. Where ℓ(c_j) ≠ 0 this reads (b∘q)A = (n/ℓ)(c)·(b∘q): μ is a left eigen-row of A up to a rational factor, just as q is a right eigenvector (Aq = (u − c)q).
6. **The twin functional.** Λ = q_5 e_4 − q_4 e_5 is supported on stages 4, 5 and kills e_2, q, cq. By 4, Λ = u_Λ(c)b + v(c)Δ_2.
   - Pair with c^k for k = 1..4. The left side is (2u)^k δ. The Δ_2 term vanishes (degree ≤ 6). The b term is ∫_0^1 u_Λ x^k dx.
   - Stage 12 gives u_Λ(1) = 0.
   - Let U be the quartic with U(1) = 0 and ∫_0^1 U x^k dx = (2u)^k for k = 1..4. It is unique: a quartic with zero data has xU orthogonal to all cubics, so U = kD, and D(1) ≠ 0 gives k = 0. Hence **u_Λ = δU**.
   - Reading Λ = δU(c)b + v(c)Δ_2 stage by stage, with ω_i = Δ_{2,i}/b_i:
     - for i ∈ {3, 6, 7, …, 12}: **δU(c_i) + v(c_i)ω_i = 0**, and with q_i = ℓ(c_i)ω_i, **v(c_i)q_i = −δℓ(c_i)U(c_i)**;
     - at the twin: q_5 = b_4[δU(2u) + v(2u)q_4/ℓ(2u)] and −q_4 = b_5[δU(2u) + v(2u)q_5/ℓ(2u)].
   - If v ≡ 0, then U(c_i) = 0 on the eight stages 3, 6, …, 12, which therefore occupy at most four node values. This sub-case is not excluded here.
7. **Top end.** Under D(1), Δ_{r,11} = b_11(1 − c_11)·[1 − (1 + c_11 + … + c_11^{r−1})/r]. If c_11 ≠ 1 this gives:
   - m(c_11) = 0;
   - ℓ_3(c_11) = 2(c_11 + 2)/3;
   - v_4(c_11) = (c_11² + 2c_11 + 3)/2;
   - q_11 = ℓ(c_11)(1 − c_11)²/2.

**Counting at the top end.** The constants ℓ_3, v_4, m, v_3 number 2 + 3 + 2 + 3 = 10. Columns 11, 10, 9, 8 give 4 + 3 + 2 + 1 = 10 net equations. So the top end alone is exactly determined and gives no contradiction, as Khashin's 13-stage analogue suggests it should not.

### 3.4 Proposition 5C: the closed form of d_5 [PROOF]

Assume dim D_5 = 5 and c_6 = w ∉ {0, u, 2u}. Then d_5 = θ(c)q − (2xu/5)g mod e_2 with deg θ ≤ 2 (session 4), and θ is fixed by its values at u, 2u and w.

- Stage 3: g_3 = 0 and d_{5,3} = x⁴q_3 − u⁵/5, so θ(u) = x⁴ − 2xu³/5.
- Stages 4, 5: θ(2u) = x⁴ + 4xu³/5. Both stages give the same value.
- Stage 6, with row 6 of Proposition 6:
  - g_6 = w²(w − u)(6w − 13u)/(6x);
  - d_{5,6} = x⁴q_6 + (5/3)u²w²(w − u) − w⁵/5;
  - (θ(w) − x⁴)q_6 = (w²/15)(−3w³ + 6uw² + 6u²w − 12u³) = −(w²/5)(w − 2u)(w² − 2u²);
  - with q_6 = −w²(w − 2u)/(2ux): θ(w) − x⁴ = (2xu/5)(w² − 2u²).

The three values lie on θ(c) = x⁴ + (2xu/5)(c² − 2u²), for every w. Hence, on all stages:

**(R5)** (Ac⁴)_i = c_i⁵/5 + [x⁴ + (2xu/5)(c_i² − 2u²)] q_i − (2xu/5) (A(cq))_i (i ≠ 2).

**Remarks.**

- With Y_i = x q_i, the five relations (R1)–(R5) read
  - Y_i + Σ_{j≥3} a_ij c_j = c_i²/2;
  - (2u/3)Y_i + Σ a_ij c_j² = c_i³/3;
  - Σ a_ij c_j³ = c_i⁴/4 − (u/2)(2u − c_i)Y_i;
  - Σ a_ij Y_j = (u − c_i)Y_i;
  - Σ a_ij c_j⁴ = c_i⁵/5 + (2u/5)(c_i² − 2u²)Y_i − (2u/5)Σ a_ij c_j Y_j.
  
  They contain no x and no unknown constant, and they are homogeneous under c → tc, Y → t²Y, a_ij → t·a_ij (j ≥ 3).
- Row k ≥ 7 has k − 2 unknowns (Y_k and a_kj, 3 ≤ j < k) and 5 equations. Row 7 is generically determined by its node, and rows 8, 9, … keep k − 7 free parameters. So level 5 alone cannot contradict.
- Level 6 has dim D_6 ≤ 7 = dim D_5 + 2, against six new generators c³q, cg, Ag, A(c²q), q∘q, d_6. That forces four vector relations, each with six unknown constants, and stages 3..8 are needed just to fix the constants.
- So a contradiction, if there is one, needs the b-side structure of 3.3.

### 3.5 Proposition 5D: branch (C) [PROOF]

Assume (C) and dim D_5 = 5, so Ann(D_5) = span(b c^m, m ≤ 3) ⊕ span(Δ_2, μ).

**(1) The last carrier.** Under D(1), Δ_{2,j} = Σ_{i>j} b_i(c_i − 1)a_ij + b_j(1 − c_j)²/2 (Lemma N). Let m be the last stage with c_m ≠ 1; m ≥ 3, since c_3 ≠ c_4. Then Δ_{2,m} = b_m(1 − c_m)²/2 ≠ 0. All carriers on stages ≥ 2 share the node λ, so λ = c_m ≠ 1, and m is the last carrier.

**(2) Two carriers.** Suppose Δ_2 is nonzero exactly at stages j < m (all 12 stages counted). Since Δ_2 kills 1, Δ_{2,j} = −Δ_{2,m}; the two stages share a node.

- Δ_2 kills E_6, so w_j = w_m for every w ∈ E_6.
- So r = A_j − A_m (a row, supported on stages < m) kills E_5, hence D_5.
- By Lemma P, r = ρΔ_2 + σμ on stages 2..12.
- At stage m: 0 = ρΔ_{2,m} + σ b_m q_m. At stages i > m: 0 = σ b_i q_i.
- If σ = 0, then ρ = 0, r vanishes on stages 2..12, and r·1 = c_j − c_m = 0 gives r_1 = 0. Rows j and m would be identical, contradicting Lemma I.
- So σ ≠ 0. Then **q_i = 0 for every i > m**, and **a_ji − a_mi = σ b_i q_i for 2 ≤ i < m, i ≠ j**. For j ≥ 2, adding the stage-j and stage-m equations gives a_mj = −σ q_m(b_j + b_m). ∎

This is the shape of the third set and the c6 = c12 set (two same-node stages with opposite Δ_2, agreeing up to degree 6), now with an explicit formula for the difference of the two rows.

### 3.6 What remains of (α)

- **(S)**: 3.3 and (R1)–(R5).
- **(C)**: 3.5; three or more carriers are untouched.
- **(T)**: q on exactly two node values. Then dim D_5 ∈ {4, 5}, c_6 = 2u (Proposition 6), μ and b∘q² have zero sums at each of the nodes u and 2u, and some later stage has node u with q ≠ 0. Nothing more is proved.
- **Without D(1)**: (α) is untouched; this belongs to item F.

## 4. Computations to run

### Script E: exact checks of section 2 and of 3.3, 3.4, and row 7

Purpose:

- Part 1 confirms the independent re-derivation of Lemma R.
- Part 2 confirms rows 3–6 and (R5).
- Part 3 solves row 7 from (R1)–(R5) at x = u = 1 (allowed by the homogeneity remark), as input for the next session.
- Part 4 computes U.

```python
import sympy as sp
R = sp.Rational
x, u, v, w, Y, s = sp.symbols('x u v w Y s')

print("== Part 1: Lemma R by formulas (III), (IV) ==")
T3 = 3*(v-u)*w + v*(5*u-4*v); S3 = 3*w**2 - 4*w*(u+v) + 6*u*v
T4 = 3*u*w + v*(u-2*v);       S4 = 3*u*v - w*(2*v-u)
print("S3*T4 - S4*T3 =", sp.factor(S3*T4 - S4*T3))
a, b, Z = sp.symbols('a b Z')                 # a53, a54, Z = x*a52
q3 = u**2/(2*x); a43 = v**2*(v-u)/u**2; q4 = v**2*(3*u-2*v)/(2*x*u)
kap = x**2 - 2*x*u/3
ga, ep, b0, b1 = sp.symbols('ga ep b0 b1')
cst = sp.solve([x**3*q3 - u**4/4 - (ga+ep*u)*q3,
                x**3*q4 + u**3*a43 - v**4/4 - (ga+ep*v)*q4,
                b0 + b1*u,
                a43*q3 - (b0+b1*v)*q4], [ga, ep, b0, b1], dict=True)[0]
q5 = Z/x
e = [x*q5 + u*a + v*b - w**2/2,
     x**2*q5 + u**2*a + v**2*b - w**3/3 - kap*q5,
     x**3*q5 + u**3*a + v**3*b - w**4/4 - (ga+ep*w)*q5,
     a*q3 + b*q4 - (b0+b1*w)*q5]
ab = sp.solve(e[:2], [a, b], dict=True)[0]
r3 = sp.together(e[2].subs(cst).subs(ab)); r4 = sp.together(e[3].subs(cst).subs(ab))
III = Z*u*T3 - w**2*(3*u-2*v)*S3/2
IV = 2*u*Z*T4 - w**2*(3*u-2*v)*S4
print("(R3)/(III) =", sp.factor(sp.cancel(r3/III)))
print("(R4)/(IV)  =", sp.factor(sp.cancel(r4/IV)))

print("== Part 2: rows 3-6 of (alpha) and (R5) ==")
c = {1: sp.Integer(0), 2: x, 3: u, 4: 2*u, 5: 2*u, 6: w}
A = {3: {2: u**2/(2*x)},
     4: {2: -2*u**2/x, 3: 4*u},
     5: {2: Y/x, 3: 4*(u**2-Y)/(3*u), 4: (2*u**2+Y)/(6*u)}}
a65 = w**2*(w-u)*(w-2*u)/(2*u*(2*u**2+Y))
A[6] = {2: -w**2*(w-2*u)/(2*u*x), 3: w**2*(w-u)/(3*u**2),
        4: w**2*(w-u)/(12*u**2) - a65, 5: a65}
q = {2: sp.Integer(0)}
for i in (3, 4, 5, 6):
    q[i] = A[i][2]

def resid(i, row, qi):
    S = lambda f: sum(row[j]*f(j) for j in row)
    ci = c[i]
    return [S(lambda j: c[j]) - ci**2/2,
            S(lambda j: c[j]**2) - ci**3/3 - kap*qi,
            S(lambda j: c[j]**3) - ci**4/4 - (x**3 - x*u*(2*u-ci)/2)*qi,
            S(lambda j: q[j]) - (u-ci)*qi,
            S(lambda j: c[j]**4) - ci**5/5 - (x**4 + R(2, 5)*x*u*(ci**2-2*u**2))*qi
            + R(2, 5)*x*u*S(lambda j: c[j]*q[j])]

for i in (3, 4, 5, 6):
    print("stage", i, [sp.simplify(t) for t in resid(i, A[i], q[i])])

print("== Part 3: row 7 from (R1)-(R5), at x = u = 1 ==")
c[7] = s
un = sp.symbols('a72 a73 a74 a75 a76')
row7 = dict(zip(range(2, 7), un))
eq7 = [sp.together(t.subs({x: 1, u: 1})) for t in resid(7, row7, un[0])]
M = sp.Matrix([[sp.diff(t, z) for z in un] for t in eq7])
print("det =", sp.factor(M.det()))
sol7 = sp.solve(eq7, un, dict=True)
print("number of solutions:", len(sol7))
if sol7:
    for z in un:
        print(z, "=", sp.factor(sol7[0][z]))

print("== Part 4: the quartic U ==")
t, al = sp.symbols('t al')
k = sp.symbols('k0:5')
U = sum(k[i]*t**i for i in range(5))
eqU = [sp.integrate(U*t**j, (t, 0, 1)) - al**j for j in range(1, 5)] + [U.subs(t, 1)]
solU = sp.solve(eqU, k, dict=True)
print("solutions:", len(solU))
print("U(t; al) =", sp.factor(U.subs(solU[0])))
```

**Confirms** if all of the following hold.

- Part 1: the first line prints 9·u·(w − u)·(w − v)². Each of the two ratios is free of Z, so (R3) and (R4) are nonzero multiples of (III) and (IV).
- Part 2: every stage prints five zeros.
- Part 4: exactly one solution.

**Refutes:**

- A nonzero entry in Part 2. If it is in position 5, Proposition 5C is false; if it is in positions 1–4, Proposition 6 or Theorem D2.1 is false.
- A ratio in Part 1 that depends on Z.

**Part 3 is exploratory.**

- If det is not identically zero, row 7 is unique. Its a72 = q_7 (at x = u = 1) is the function to compare, in branch (S), with R(c_7) = −δℓU/v. In particular, the output shows whether q_7 depends on Y and on c_6.
- If det ≡ 0, the five relations are dependent at row 7 and the count in 3.4 must be redone.

### Calibration on Khashin's 13-stage tableau (data not available to me)

Purpose: test the mechanism of 3.2 where a method exists. Prediction: b∘(A e_2) = (ℓ_0 + ℓ_1 c)∘Δ_2 on stages 2..13.

```python
import numpy as np
def calib(A, b, c):
    # A: 13x13 strictly lower triangular, b, c: length 13; zero weight at index 1 (stage 2)
    D2 = (b*c) @ A - b*(1 - c**2)/2
    mu = b*A[:, 1]
    X = np.vstack([D2[1:], c[1:]*D2[1:]]).T
    coef, *_ = np.linalg.lstsq(X, mu[1:], rcond=None)
    return coef, np.abs(X @ coef - mu[1:]).max(), np.abs(mu).max()
```

- **Confirms:** the residual is at rounding level (about 1e-13 relative to max|μ|) on members of Khashin's family.
- **Refutes:** a residual of the size of μ. Then either the reported equality dim L_5 + dim D_5 = 8 with L_5 = span(Δ_2, cΔ_2) does not hold on that member, or Remark μ or Lemma P is wrong. Section 3 would have to be re-examined before anything is built on it.


---

<!-- session 6, 2026-12-09 11:54, 16 min -->

## 1. STATE

**Headline.** Branch (S) of configuration (α) is not closed, but in generic position its whole b-side is now in closed form. The quadratic v of session 5 is forced to be c_v·(t − 1)·p_μ(t). On the seven simple stages 3, 6, …, 11, the quantities q, Δ_2/b, b and Δ_2∘q are explicit rational functions of the node, built from one cubic U_3 that depends only on u = c_3. The b-side leaves, by a count, five free nodes plus the trivial parameter c_2; after that every remaining unknown a_ij enters linearly. No script output was given to me; nothing below depends on one.

Notation as in session 5: x = c_2, u = c_3, τ = 2u, q = A e_2, μ = b∘q, ω = Δ_2/b, δ = q_5 − q_4 ≠ 0, Λ = q_5e_4 − q_4e_5. New: σ = Δ_2∘q, I = {3, 6, 7, …, 11} (the simple stages), Π_7 = ∏_{i∈I}(t − c_i), Π_8 = (t − τ)Π_7, Π_9 = tΠ_8.

**Genericity hypotheses of this session** (their failures are listed as sub-cases):

- (G1) the ten weighted node values 0, u, 2u, c_6, …, c_11, 1 are pairwise distinct;
- (G2) U(c_i) ≠ 0 for i ∈ I;
- (G3) π_3(τ) ≠ 0, where π_3 = (2t − 1)(7t² − 7t + 1); that is, u ∉ {1/4, (1 ± √(3/7))/4}.

**Established this session** (all under (α), D(1), branch (S), 12 stages)

- **Lemma 6.1 [PROOF].** U(t) = τ(1 − t)K_3(t, τ), with K_3 the reproducing kernel of the cubics in L²([0,1], t(1−t)dt). U_3 = U/(t − 1) is orthogonal to quadratics for the weight φ = t(t − τ)(t − 1), has degree exactly 3 iff (G3), and U(τ) ≠ 0.
- **Lemma 6.2 [PROOF, (G1)].** Node forms: Δ_2 = p/Π_9′, μ = p_μ/Π_8′, σ = κ_3/Π_8′ (node sums at the twin), with deg p, p_μ ≤ 1 and deg κ_3 ≤ 3, and t·p_μ = ℓ·p.
- **Lemma 6.3 [PROOF, (G1)].** v(c)σ + δU(c)μ = q_4q_5(e_4 − e_5) as rows, hence the polynomial identity v·κ_3 = −δ·p_μ·U.
- **Lemma 6.4 [PROOF, (G1)–(G3)].** The quadrature conditions force gcd(v·p, U_3) = 1.
- **Theorem 6A [PROOF, given Theorem S, sessions 3–5, (G1)–(G3)].** v = c_v(t − 1)p_μ and κ_3 = −E·U_3 with E = δ/c_v. For i ∈ I:
  - ω_i = −E·U_3(c_i)/p_μ(c_i);
  - q_i = −E·c_iU_3(c_i)/p(c_i);
  - b_i = −p(c_i)p_μ(c_i)/(E·c_iU_3(c_i)Π_8′(c_i));
  - Δ_2, μ and q are nonzero at every simple stage.
  
  Two sub-branches: **(S1)** p = p_1t (Δ_2 vanishes at stage 1), where q = C·U_3(c) on I; **(S0)** ℓ = ℓ_1t, p_μ = ℓ_1p, where q = C·cU_3(c)/p(c).
- **Corollary 6B [PROOF].** b_1U(0) − p(0)p_μ(0)/(E·Π_9′(0)) = ∫U − 1, and (b_4 + b_5)U(τ) = 1 − (τ − 1)p(τ)p_μ(τ)/(E·Π_9′(τ)). In (S1), b_1 = (∫U − 1)/U(0) depends on u only.
- **Proposition 6C [PROOF of the reduction; the count is a count].** The b-side is the square system (B) of 3.6: six equations in c_6, c_11 and four constants. Three further quadrature conditions hold automatically. So the b-side imposes two conditions on the seven simple nodes; x is free (a scaling).

**What this session changed.** Generic (S) is now: five free nodes, and then a linear system for the 39 entries a_ij (7 ≤ i ≤ 12, 3 ≤ j < i) with explicit coefficients. The first new condition is local: row 7 has 4 unknowns and the 5 equations (R1)–(R5) with Y_7 prescribed.

**Where 12 stages is used.** Only through sessions 4–5: dim D_4 = 3, the twin, and Ann(D_4) = span(b c^m) ⊕ span(c^kΔ_2), which makes Λ representable. Khashin's 13-stage family has dim W_4 = 3 and no such twin functional, so Theorem 6A says nothing about it. One ingredient is testable there: Δ_2∘(Ae_2) annihilates 1, c, c², c³.

**Agenda status**

- D: settled, empty (session 3).
- D2a, branch (S) generic: reduced to an explicit system (b-side closed form plus linear row system); not closed.
- D2a, exceptional sub-cases of (S), open: (X1) a further node coincidence among the weighted stages; (X2) π_3(2u) = 0; (X3) U(c_i) = 0 at a simple stage.
- D2a, branches (C) and (T): open, as left by session 5.
- D2b, A, B, C, E, F, G: open.

**Where the next session should start.**

1. Row 7 in generic (S). By (R1)–(R3), a_76·π(c_6) = (u/2)(c_7 − 2u)(Y_7 − P(c_7)), with π = t(t − u)(t − 2u) and P = −t²(t − 2u)/(2u). Insert Y_7 = x·q_7 from Theorem 6A, solve (R1)–(R4) for a_73, a_74, a_75, a_76, and write (R5) as one polynomial condition on (u, c_6, c_7, Y, p). Session 5's Script E part 3 gives the same row with Y_7 free; its output would shorten this.
2. Then the mirror at the top end: columns 11, 10, 9 with ω now explicit.
3. Then the linear system of 3.7, to be run exactly on the solutions of Script G.

```json
{"session": 6, "item": "D2", "verdict": "Session 5 re-derived (Theorem 5A, dichotomy, Theorem 5B, row 6), no error. In branch (S) of (alpha), generic position: v = c_v (t-1) p_mu, and on the simple stages q, Delta_2/b, b, Delta_2∘q are explicit rational functions of the node built from one cubic U_3 = -2u K_3(t,2u) depending only on c_3; b-side reduced to a square 6x6 system leaving five free nodes; remaining unknowns enter linearly. (S) not closed; two scripts given, not run.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: (S) generic reduced to explicit b-side closed form plus a linear row system; exceptional sub-cases X1-X3 of (S), branches (C), (T) and D2b open", "E": "open", "F": "open", "G": "open"},
 "next": "D2", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 5: Theorem 5A, the dichotomy (S)/(C), Theorem 5B.

- **Lemma P [CHECKED].** Pairing ρ = u(c)b + λ with c·u(c) gives ∫x u² = 0; the degree needed is 2d + 1 ≤ 7.
- **Theorem 5A [CHECKED].** If dim D_5 = 6, then Ann(D_5) = span(b c^m, m ≤ 3, Δ_2). Lemma P gives μ = ρΔ_2 and (c − λ)Δ_2 = 0, so μ sits on one node value. But μ_3 = b_3u²/(2x) and μ_4 = −2b_4u²/x are nonzero at the nodes u ≠ 2u. The argument uses only that μ meets two node values.
- **Dichotomy [CHECKED].** Cases (b), (a1), (a2) re-derived; in (S), μ = ℓ(c)Δ_2 with ℓ ≠ 0.
- **Theorem 5B [CHECKED], items 1–6.**
  - For item 5, I confirmed that Δ_4 and Δ_2CA kill c·p(c) for deg p ≤ 3 (degrees 4 and 6) and vanish at stage 12.
  - For item 6, the pairing with c^k (k = 1..4) uses deg(v·c^k) ≤ 6 and that stage 1 contributes nothing for k ≥ 1. At k = 0 it does contribute; this is Corollary 6B below.
- **Row 6 (Proposition 6 of session 4, used in 5C) [CHECKED, by a different route].**
  - At u = 1, with S = a_64 + a_65, the combination 2(R1) − 3(R2) + (R3) kills a_63 and S.
  - It leaves 0 = (1 − w/2)(w²(1 − w/2) − Y_6). So Y_6 = −w²(w − 2)/2 for every w ≠ 2, including w = 0 and w = u.
  - Then S = w²(w − 1)/12, a_63 = w²(w − 1)/3, and (R4) gives a_65(Y + 2) = w²(w − 1)(w − 2)/2. These match session 5's formulas.
  - Consequence, which session 5 used without proof in (T): c_6 = u makes row 6 equal to row 3, and c_6 = 0 makes it the zero row. Both are excluded by Lemma 6, so c_6 ∉ {0, u}.
- **Proposition 5C** checked at stage 3 only (θ(u)); **Proposition 5D** read, not re-derived. Neither is used below.

I found no error in session 5.

## 3. Work

### 3.0 Setting

Assume (α), D(1), 12 stages, branch (S), and (G1). Facts taken from sessions 4–5:

- b_2 = 0 is the only zero weight; c_12 = 1.
- Δ_2 vanishes at stages 2 and 12; q_1 = q_2 = q_12 = 0.
- μ = ℓ(c)Δ_2 on stages 2..12.
- Λ = δU(c)b + v(c)Δ_2 on stages 2..12, with deg v ≤ 2. Here U is the unique polynomial of degree ≤ 4 with U(1) = 0 and ∫_0^1 U t^k dt = τ^k for k = 1..4.

Read at a simple stage i ∈ I, where Λ_i = 0, this gives

**(Λ_i)** δ·U(c_i)·b_i + v(c_i)·Δ_{2,i} = 0.

### 3.1 Lemma 6.1: U is a kernel [PROOF]

Let w_0 = t(1 − t) and let K_3(t, s) be the reproducing kernel of the polynomials of degree ≤ 3 in L²([0,1], w_0). Let π_3 be the orthogonal cubic of w_0, proportional to (2t − 1)(7t² − 7t + 1).

**Statement.**

- (a) U(t) = τ(1 − t)K_3(t, τ).
- (b) U_3 := U/(t − 1) satisfies ∫_0^1 φ·U_3·t^k dt = 0 for k = 0, 1, 2, where φ = t(t − τ)(t − 1).
- (c) deg U_3 = 3 iff π_3(τ) ≠ 0.
- (d) U(τ) ≠ 0 for τ ∉ {0, 1}.
- (e) The Gram matrix H = (∫φ t^{i+j})_{0≤i,j≤2} is singular iff π_3(τ) = 0.

*Proof.*

- (a) The right side V vanishes at 1 and has degree ≤ 4. For k = 1..4, ∫V t^k = τ∫w_0K_3(t, τ)t^{k−1}dt = τ·τ^{k−1}. Uniqueness of U (session 5) gives U = V.
- (b) ∫φU_3t^k = ∫U·t(t − τ)t^k = τ^{k+2} − τ·τ^{k+1} = 0, valid since k + 2 ≤ 4.
- (c) The t³-coefficient of K_3(t, τ) is π_3(τ) times a nonzero constant.
- (d) K_3(τ, τ) > 0.
- (e) If f ≠ 0 of degree ≤ 2 is φ-orthogonal to all quadratics, then (t − τ)f is a cubic w_0-orthogonal to all quadratics, so it is a multiple of π_3 and π_3(τ) = 0. Conversely, f = π_3/(t − τ) works. ∎

### 3.2 Lemma 6.2: node forms [PROOF, (G1)]

A measure on n distinct points that annihilates all polynomials of degree ≤ n − 2 − e has the form (polynomial of degree ≤ e)/Π′ at the points, where Π is the node polynomial.

- **Δ_2** lives on stages 1, 3, …, 11 (nine node values, the twin summed) and kills degree ≤ 6. So Δ_2 = p/Π_9′ with deg p ≤ 1.
- **μ** lives on stages 3..11 (eight node values) and kills degree ≤ 5, since c^kq ∈ D_{3+k}. So μ = p_μ/Π_8′ with deg p_μ ≤ 1 and p_μ ≠ 0.
- **σ = Δ_2∘q** lives on stages 3..11 and kills degree ≤ 3, since Δ_2 annihilates E_6 ∋ c^kq for k ≤ 3 (Lemma 8). So σ = κ_3/Π_8′ with deg κ_3 ≤ 3.
- From μ = ℓΔ_2 and Π_9′(n) = nΠ_8′(n): n·p_μ(n) = ℓ(n)p(n) at eight nonzero points, with both sides of degree ≤ 2. Hence **t·p_μ = ℓ·p**. In particular ℓ(0)p(0) = 0, which is session 5's ℓ(0)Δ_{2,1} = 0.

So either p = p_1t, which is **(S1)** with ℓ = p_μ/p_1; or p(0) ≠ 0, ℓ = ℓ_1t, p_μ = ℓ_1p, which is **(S0)**.

### 3.3 Lemma 6.3: the twin identity [PROOF, (G1)]

On weighted stages i ≥ 3, Λ_i/b_i = δU(c_i) + v(c_i)ω_i. Multiply by μ_i, using μ_iω_i = σ_i:

**v(c)σ + δU(c)μ = μ∘(Λ/b) = q_4q_5(e_4 − e_5).**

Indeed μ_4Λ_4/b_4 = q_4q_5 and μ_5Λ_5/b_5 = −q_5q_4. The right side sits on one node with total 0.

Read on node values: at each of the seven simple nodes, and at τ after summing the twin, v(n)κ_3(n) + δU(n)p_μ(n) = 0. The polynomial vκ_3 + δp_μU has degree ≤ 5 and eight distinct roots, so

**(G)** v·κ_3 = −δ·p_μ·U identically.

Since δ, p_μ and U are nonzero, v ≠ 0 and κ_3 ≠ 0. This settles session 5's open sub-case "v ≡ 0" under (G1).

### 3.4 Lemma 6.4: quadrature forces gcd(v·p, U_3) = 1 [PROOF, (G1)–(G3)]

Put N = v·p, of degree ≤ 3. By (Λ_i), Lemma 6.2 and (G2), for i ∈ I:

b_i = −N(c_i)/(δ·U(c_i)·Π_9′(c_i)).

Since Π_9′(c_i) = c_i(c_i − τ)Π_7′(c_i), this gives b_iφ(c_i) = −N(c_i)/(δ·U_3(c_i)·Π_7′(c_i)).

The weight φ vanishes at the nodes 0, τ, 1 and b_2 = 0. So for every polynomial f of degree ≤ 5, the quadrature conditions (degree ≤ 8) give

L(f) := ∫_0^1 φf dt = Σ_{i∈I} b_iφ(c_i)f(c_i) = −(1/δ) Σ_{i∈I} [N f/U_3](c_i)/Π_7′(c_i).

Let h = gcd(N, U_3), U* = U_3/h of degree d, and N* = N/h of degree ≤ d. For f = U*g with deg g ≤ 5 − d, the sum is the divided difference of N*g over seven distinct points. N*g has degree ≤ 5, so the sum is zero, and L(U*g) = 0.

If d ≤ 2, then U* is a nonzero polynomial of degree ≤ 2 that is L-orthogonal to 1, t, t². So H is singular, and π_3(τ) = 0 by Lemma 6.1(e), against (G3). Hence d = 3 and h = 1. ∎

### 3.5 Theorem 6A [PROOF]

**Statement.** Under (G1)–(G3):

1. v = c_v·(t − 1)·p_μ(t) with c_v ≠ 0, and κ_3 = −E·U_3 with E = δ/c_v.
2. For every i ∈ I, the values p(c_i), p_μ(c_i), ω_i, q_i are nonzero, and
   - ω_i = −E·U_3(c_i)/p_μ(c_i),
   - σ_i = −E·U_3(c_i)/Π_8′(c_i),
   - q_i = −E·c_i·U_3(c_i)/p(c_i),
   - b_i = −p(c_i)·p_μ(c_i)/(E·c_i·U_3(c_i)·Π_8′(c_i)).
3. In (S1), q_i = C·U_3(c_i) on I. In (S0), q_i = C·c_iU_3(c_i)/p(c_i).

*Proof.*

- (G) reads vκ_3 = −δ·p_μ·(t − 1)·U_3. By Lemma 6.4, gcd(v, U_3) = 1, so v divides (t − 1)p_μ.
- Degrees: deg U = 4 by (G3), so deg v + deg κ_3 = deg p_μ + 4, and deg κ_3 ≤ 3 gives deg v ≥ deg p_μ + 1 = deg((t − 1)p_μ). Hence v = c_v(t − 1)p_μ, and (G) gives κ_3 = −(δ/c_v)U_3. This is item 1.
- (Λ_i) divided by b_i(c_i − 1) is p_μ(c_i)ω_i = −E·U_3(c_i). The right side is nonzero by (G2), so p_μ(c_i) ≠ 0 and ω_i ≠ 0.
- Then Δ_{2,i} = b_iω_i ≠ 0, so p(c_i) ≠ 0.
- σ_i = μ_iω_i gives the formula for σ. q_i = σ_i/Δ_{2,i} and b_i = Δ_{2,i}μ_i/σ_i give the other two.
- Item 3 is item 2 with p = p_1t, respectively with general p. ∎

**Corollary 6B [PROOF].** The row δU(c)b + v(c)Δ_2 on all twelve stages equals Λ + ε_1e_1.

- Applied to the vector 1: δ∫U + 0 = δ + ε_1, since deg U ≤ 4 and deg v ≤ 2 ≤ 6. So ε_1 = δ(∫U − 1).
- With v(0) = −c_v·p_μ(0) and Δ_{2,1} = p(0)/Π_9′(0): **b_1U(0) − p(0)p_μ(0)/(E·Π_9′(0)) = ∫_0^1U − 1.**
- Summing the twin entries: **(b_4 + b_5)U(τ) = 1 − (τ − 1)p(τ)p_μ(τ)/(E·Π_9′(τ)).**
- In (S1), p(0) = 0, so b_1 = (∫U − 1)/U(0), a function of u alone. This is the analogue of b_1 = 1/25 in session 2.

**Remarks.**

- **[PROOF]** In generic (S), Δ_2 is carried by every simple stage and by the twin. μ_4 ≠ 0 gives Δ_{2,4} ≠ 0, so p has no root at a node of stages 3..11.
- **[PROOF]** The scaling x → sx, q → q/s, ℓ → ℓ/s, E → E/s leaves b, Δ_2, ω and Y = xq unchanged. So c_2 is a free parameter of the b-side, as it is of (R1)–(R5).

### 3.6 Proposition 6C: the b-side system (B)

Fix u and c_7, …, c_10. The unknowns are c_6, c_11, E and three coefficients:

- in (S1): p = p_1t and p_μ = m_0 + m_1t;
- in (S0): p = p_0 + p_1t and p_μ = ℓ_1p.

With b_i, q_i, ω_i given by Theorem 6A, the equations are:

- **(Q_k), k = 0, 1, 2:** Σ_{i∈I} b_iφ(c_i)c_i^k = I_k, where I_k = −1/((k+3)(k+4)) + τ/((k+2)(k+3)).
- **(B2):** ω_11 = (1 − c_11)²/2. This is Δ_{2,11} = b_11(1 − c_11)²/2, from D(1).
- **(B3):** x·q_3 = u²/2.
- **(B4):** x·q_6 = −c_6²(c_6 − 2u)/(2u), from row 6.

**Claim [PROOF].** Given (Q_0)–(Q_2), the conditions (Q_3)–(Q_5) hold automatically. Then b_1, b_4 + b_5 and b_12 are determined by three quadrature conditions, and all nine quadrature conditions hold.

*Proof.*

- By the computation of 3.4 with h = 1, the functional f ↦ Σ_I b_iφ(c_i)f(c_i) vanishes on U_3·g for deg g ≤ 2. So does L, by Lemma 6.1(b).
- Every f of degree ≤ 5 is U_3g + r with deg g, deg r ≤ 2, so agreement on 1, t, t² gives agreement on degree ≤ 5.
- The polynomials of degree ≤ 8 are φ·(degree ≤ 5) ⊕ span(1, t, t²). ∎

**Count.** There are six equations in six unknowns, and the twin then fixes b_4, b_5 and Y:

- twin, stage 4: q_5 = b_4[δU(τ) + v(τ)q_4/ℓ(τ)];
- twin, stage 5: −q_4 = b_5[δU(τ) + v(τ)q_5/ℓ(τ)];
- the sum b_4 + b_5, from Corollary 6B.

The nodes u, c_7, …, c_10 stay free. So the b-side cuts seven nodes down to five, in each of (S0), (S1). I did not prove that (B) is solvable; Script G tests it.

In (S1), (B3)/(B4) contain no constant: U_3(c_6)·u³ + c_6²(c_6 − 2u)·U_3(u) = 0. This is a cubic in c_6 with the root c_6 = u, which is excluded. So c_6 is one of at most two algebraic functions of u.

### 3.7 What remains of generic (S): a linear problem

After (B), every b_i, q_i and Δ_{2,i} is known. The unknowns are a_ij for 7 ≤ i ≤ 12, 3 ≤ j < i: 39 numbers. All remaining conditions of levels ≤ 5 are linear in them:

- (R1)–(R5) on rows 7..12: 30 equations;
- D(1) on columns 3..11: 9 equations;
- the definition of Δ_2 on columns 3..11: 9 equations;
- Δ_3 = ℓ_3Δ_2, Δ_2A = β(c − c_11)Δ_2, Δ_4 = v_4Δ_2, Δ_2CA = v_3Δ_2, with 2 + 1 + 3 + 3 constants.

Each column family, paired with the five vectors c, c², c³, q, c⁴ + (2xu/5)cq, repeats a b-weighted sum of row equations. So about five equations per family are dependent. A rough count gives 30 + 4 + 4 + 2 + 3 + 1 + 1 = 45 independent linear conditions against 39 + 5 unknowns, before any condition of level 6–8. **[CONJECTURE]** Generic (S) is empty. The count is not a proof.

## 4. Computations to run

### Script F: exact check of Lemma 6.1

Purpose: confirm U = τ(1 − t)K_3, the exceptional set of (G3), the orthogonality of U_3, and the singular set of H. It also prints ∫U − 1, U(0) and U(τ) for Corollary 6B.

```python
import sympy as sp
t, T = sp.symbols('t tau')
k = sp.symbols('k0:5')
U = sum(k[j]*t**j for j in range(5))
eqs = [sp.integrate(U*t**j, (t, 0, 1)) - T**j for j in range(1, 5)] + [U.subs(t, 1)]
U = sp.expand(U.subs(sp.solve(eqs, k, dict=True)[0]))
w = t*(1 - t)
ip = lambda f, g: sp.integrate(sp.expand(w*f*g), (t, 0, 1))
P = []
for n in range(4):
    f = t**n
    for g in P:
        f -= ip(t**n, g)/ip(g, g)*g
    P.append(sp.expand(f))
K3 = sum(P[n]*P[n].subs(t, T)/ip(P[n], P[n]) for n in range(4))
print("U - tau(1-t)K3 =", sp.simplify(U - T*(1 - t)*K3))
print("leading coeff of U:", sp.factor(sp.Poly(U, t).LC()), "| pi_3:", sp.factor(P[3]))
U3 = sp.cancel(U/(t - 1))
phi = t*(t - T)*(t - 1)
print("orthogonality:", [sp.simplify(sp.integrate(sp.expand(phi*U3*t**j), (t, 0, 1))) for j in range(3)])
H = sp.Matrix(3, 3, lambda i, j: sp.integrate(sp.expand(phi*t**(i + j)), (t, 0, 1)))
print("det H =", sp.factor(H.det()))
print("int U - 1 =", sp.factor(sp.integrate(U, (t, 0, 1)) - 1))
print("U(0) =", sp.factor(U.subs(t, 0)), "| U(tau) =", sp.factor(U.subs(t, T)))
```

- **Confirms:** the first line prints 0; the leading coefficient of U and det H are constant multiples of (2τ − 1)(7τ² − 7τ + 1); the orthogonality list is [0, 0, 0].
- **Refutes:** a nonzero first line or orthogonality entry (Lemma 6.1 false); another factor in det H (then (G3) must be restated).

### Script G: the b-side system (B), with the automatic identities as a test

Purpose: solve (B) numerically from random starts in each sub-branch (x = 1, allowed by the scaling remark). On every root found, test the consequences that Theorem 6A and Corollary 6B predict but that were not imposed: (Q_3)–(Q_5), the quadrature conditions of degree 3..8, and the two identities of Corollary 6B.

```python
import mpmath as mp, random
mp.mp.dps = 40

def run(branch, seed, tries=300):
    rnd = random.Random(seed)
    u = mp.mpf(rnd.uniform(0.05, 0.3)); tau = 2*u
    mid = [mp.mpf(z) for z in sorted(rnd.uniform(0.3, 0.95) for _ in range(4))]
    M = mp.matrix(5, 5); r = mp.matrix(5, 1)
    for i in range(4):
        for j in range(5):
            M[i, j] = mp.mpf(1)/(i + j + 2)
        r[i] = tau**(i + 1)
    for j in range(5):
        M[4, j] = 1
    k = mp.lu_solve(M, r)
    U = lambda s: sum(k[j]*s**j for j in range(5))
    U3 = lambda s: U(s)/(s - 1)
    kap0 = sum(k[j]/(j + 1) for j in range(5)) - 1
    Ik = lambda n: -mp.mpf(1)/((n + 3)*(n + 4)) + tau/((n + 2)*(n + 3))
    phi = lambda s: s*(s - tau)*(s - 1)

    def setup(c6, c11, a, b_, c_, E):
        nd = [u, c6] + mid + [c11]
        if branch == 'S1':
            p = lambda s: a*s
            pm = lambda s: b_ + c_*s
        else:
            p = lambda s: a + b_*s
            pm = lambda s: c_*(a + b_*s)
        d7 = [mp.fprod(nd[i] - nd[j] for j in range(7) if j != i) for i in range(7)]
        bw = [-p(n)*pm(n)/(E*n*U3(n)*(n - tau)*d7[i]) for i, n in enumerate(nd)]
        q = [-E*n*U3(n)/p(n) for n in nd]
        om = [-E*U3(n)/pm(n) for n in nd]
        return nd, p, pm, bw, q, om

    def F(*X):
        nd, p, pm, bw, q, om = setup(*X)
        c6, c11 = X[0], X[1]
        Q = [sum(bw[i]*phi(nd[i])*nd[i]**n for i in range(7)) - Ik(n) for n in range(3)]
        return Q + [om[6] - (1 - c11)**2/2, q[0] - u**2/2,
                    q[1] + c6**2*(c6 - 2*u)/(2*u)]

    for _ in range(tries):
        X0 = [rnd.uniform(0.2, 1.2), rnd.uniform(0.8, 1.2)] + [rnd.uniform(-2, 2) for _ in range(4)]
        try:
            X = mp.findroot(F, X0, tol=1e-28, maxsteps=80)
        except Exception:
            continue
        X = [X[i] for i in range(6)]
        nd, p, pm, bw, q, om = setup(*X)
        E = X[5]
        Qhi = [sum(bw[i]*phi(nd[i])*nd[i]**n for i in range(7)) - Ik(n) for n in range(3, 6)]
        V = mp.matrix([[1, 1, 1], [0, tau, 1], [0, tau**2, 1]])
        rhs = mp.matrix([mp.mpf(1)/(n + 1) - sum(bw[i]*nd[i]**n for i in range(7)) for n in range(3)])
        b1, bt, b12 = mp.lu_solve(V, rhs)
        quad = [sum(bw[i]*nd[i]**n for i in range(7)) + bt*tau**n + b12 - mp.mpf(1)/(n + 1)
                for n in range(3, 9)]
        P7 = lambda s: mp.fprod(s - m for m in nd)
        id1 = b1*U(0) - pm(0)*p(0)/(E*(-tau*P7(0))) - kap0
        id2 = bt*U(tau) - 1 + (tau - 1)*pm(tau)*p(tau)/(E*tau*P7(tau))
        print(branch, "seed", seed, "u =", mp.nstr(u, 8), "mid =", [mp.nstr(z, 6) for z in mid])
        print("  c6, c11, constants:", [mp.nstr(z, 12) for z in X])
        print("  Q3..Q5:", [mp.nstr(abs(z), 3) for z in Qhi])
        print("  quadrature 3..8:", [mp.nstr(abs(z), 3) for z in quad])
        print("  Cor 6B:", mp.nstr(abs(id1), 3), mp.nstr(abs(id2), 3))
        print("  b1, b4+b5, b12:", mp.nstr(b1, 12), mp.nstr(bt, 12), mp.nstr(b12, 12))
        return
    print(branch, "seed", seed, ": no root found in", tries, "tries")

for br in ('S1', 'S0'):
    for sd in range(1, 6):
        run(br, sd)
```

- **Confirms:** on every root found, the nine "Q3..Q5" and "quadrature" numbers and the two "Cor 6B" numbers are below 1e-25. That supports the algebra of Lemma 6.4, Proposition 6C and Corollary 6B. A root found also shows (B) is solvable for those free nodes; the printed c_6, c_11 show whether the root is admissible (real, distinct from the other nodes, c_11 ≠ 1).
- **Refutes:** any of those numbers of size 1e-5 or larger on a converged root. Then the bookkeeping of Theorem 6A is wrong and section 3 must be re-examined before use.
- **Not conclusive:** "no root found" for all seeds of a branch. It would suggest that branch has an empty b-side, to be proved by elimination on (B).


---

<!-- session 7, 2026-12-09 12:05, 11 min -->

## 1. STATE

**Headline.** In configuration (α) with D(1), the row conditions of level ≤ 5 on rows 6–12 collapse to two scalar equations per row, (E1) and (E2), by exact elimination. Row 7 is then rigid: a_76 = 0 and Y_7 = P(c_7), so row 7 has the same polynomial shape as rows 3 and 6. Combined with session 6's closed form, generic (S) loses one free node, and gains a sharp criterion: it is empty as soon as one more simple stage is shown to have Y_i = P(c_i). Nothing was run; Script H checks all the algebra exactly.

**Caveat on sources.** I had session 6's reply only. I rebuilt rows 3–6 and the row equations (R1)–(R5) from the facts session 6 quotes. The rebuild reproduces every quoted formula: row 6, the constant 2xu/5, and a_76·π(c_6) = (u/2)(c_7 − 2u)(Y_7 − P(c_7)). If session 5's (R5) differs from the one in 3.1, Theorem 7A must be re-checked; Script H part 1 re-derives (R5) from rows 3–6.

**Setting (carried forward).**
- Stages: b_2 = 0 is the only zero weight; x = c_2, u = c_3, c_4 = c_5 = 2u (the twin), c_12 = 1.
- q = A e_2, Y_i = x·q_i, P(t) = −t²(t − 2u)/(2u), π(t) = t(t − u)(t − 2u).
- Rows 3–5: Y_3 = u²/2, Y_4 = −2u², Y_5 = Y (one parameter), δ = q_5 − q_4 = (Y + 2u²)/x ≠ 0.
- Λ = q_5e_4 − q_4e_5; dim D_4 = 3; dim D_5 = 5.
- I = {3, 6, …, 11} are the simple stages.

**Established this session** (all in (α) with D(1), 12 stages)

- **Lemma 7.0 [PROOF, given dim D_5 = 5 and session 4's rows].** d_5 + (2xu/5)·A(cq) = [x⁴ + (2xu/5)(c² − 2u²)]·q + const·e_2. With column 2 removed, the five row equations (R1)–(R5) of 3.1 contain no x.
- **Theorem 7A [PROOF by elimination; Script H part 2].** Let c_6 ∉ {0, u, 2u}. For a row i ≥ 7 with c_i ≠ 2u, put ρ_j = Y_j − P(c_j) and ζ_i = Σ_{6≤j<i} a_ij π(c_j). Then (R1)–(R5) on row i are equivalent to formulas for a_i3, a_i4 + a_i5, a_i5 together with
  - (E1) ζ_i = (u/2)(c_i − 2u)·ρ_i,
  - (E2) Σ_{6≤j<i} a_ij [(c_j − c_i)π(c_j) + ζ_j] = 0.
  
  In matrix form, with Ã the block of A on stages 6..12: ζ = Ãπ(c) and Ãζ + Ã(cπ(c)) = c∘ζ.
- **Corollary 7B [PROOF].** If also c_7 ∉ {c_6, 2u}, then a_76 = 0 and Y_7 = P(c_7). Row 7 is the polynomial row R(c_7) of 3.3, and c_7 ∉ {0, u}.
- **Theorem 7C [PROOF, given Theorem 6A].** In generic (S), i.e. under (G1)–(G3):
  - (S1): the cubic F_1(t) = U_3(u)P(t) − P(u)U_3(t) is nonzero and vanishes at u, c_6, c_7. So c_6 and c_7 are the two roots of F_1/(t − u), functions of u alone.
  - (S0): the cubic F_0(t) = 2u·xE·U_3(t) − t(t − 2u)p(t) is nonzero and vanishes at u, c_6, c_7.
  - In both: ρ_i ≠ 0 for i = 8, …, 11, and ρ_i = k·(c_i − u)(c_i − c_6)(c_i − c_7) on I. So ζ is an explicit quartic in the node on stages 6..11.
  - **Criterion.** If any stage i ∈ {8, …, 11} has Y_i = P(c_i), generic (S) is empty.
- **Explicit U_3 [PROOF, Christoffel–Darboux].** U_3(t) ∝ [π_4(t)π_3(2u) − π_3(t)π_4(2u)]/(t − 2u), with z = 2t − 1, π_3 = z(7z² − 3), π_4 = 21z⁴ − 14z² + 1.

**What this session changed.**
- The b-side of generic (S) is now 7 equations in 7 unknowns: session 6's system (B) plus (B5) Y_7 = P(c_7); the unknowns are c_6, c_7, c_11, E and three constants. Free nodes: u, c_8, c_9, c_10 (four, not five).
- The rows contribute only the entries a_ij with 6 ≤ j < i. With Y_i prescribed by Theorem 6A, rows 8..12 have 0, 1, 2, 3, 4 free entries.
- Count for levels ≤ 5: 10 free entries + 4 free nodes = 14 unknowns, against session 6's 15 net column conditions. This is a count, not a proof.

**Where 12 stages is used.** Only through (α) and dim D_5 = 5 (sessions 4–5). Khashin's 13-stage family has dim W_4 = 3 and no twin, so nothing here applies to it.

**Agenda status**
- D: settled, empty (session 3).
- D2a, (S) generic: reduced further. Rows are in the form (E1)/(E2), row 7 is rigid, four free nodes. Not closed.
- D2a, exceptional sub-cases (X1)–(X3) and branches (C), (T): open. Theorem 7A and Corollary 7B hold there too whenever the node hypotheses hold, because they use rows only.
- D2b, A, B, C, E, F, G: open.

**Where the next session should start.**
1. Level 6. The squeeze gives dim D_6 ≤ 7, so the eleven vectors e_2, c^k q (k ≤ 3), g = A(cq), c·g, q∘q, A(c²q), A(g), d_6 satisfy at least four linear relations. On the polynomial rows (stages 3, 6, 7), x·g = Γ(c) with Γ(t) = t²(t − u)(t − 13u/6) and Y = P(c); the twin values are in 3.3. Write the four relations on stages 3–7 and then on row 8, where B_86 and B_87 are known from (E1)/(E2) in terms of ρ_8. Target: ρ_8 = 0, which closes generic (S) by the Criterion. A first look at the count: each relation has 6 constants and 5 equations from stages 3–7, so row 8 alone may not suffice and row 9 may be needed.
2. If Script H's output is available: use the printed quadratic for c_6, c_7 in (S1) and its discriminant. If it has no admissible real roots for real u, (S1) is closed outright.
3. Otherwise the columns: (C1)–(C6) on columns 11, 10, 9 with ω explicit.

```json
{"session": 7, "item": "D2", "verdict": "Session 6 re-derived, no error. In (alpha) with D(1): rows 6-12 at level <= 5 reduce exactly to two equations per row, zeta = A~ pi(c) = (u/2)(c-2u)(Y-P(c)) and A~ zeta + A~(c pi) = c zeta; row 7 is rigid (a_76 = 0, Y_7 = P(c_7)). In generic (S) this fixes c_6, c_7 as roots of an explicit cubic (functions of u alone in S1), leaves four free nodes, and gives a criterion: one more simple stage with Y_i = P(c_i) empties generic (S). Not closed; one exact script given, not run.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: (S) generic reduced to b-side closed form + rows in (E1)/(E2) form with row 7 rigid; criterion for emptiness stated; X1-X3, (C), (T), D2b open", "E": "open", "F": "open", "G": "open"},
 "next": "D2", "all_settled": false}
```

## 2. Check of the previous session

Main claim of session 6: Theorem 6A, the closed forms on the simple stages in generic (S).

- **Lemma 6.2 [CHECKED].** The three node forms and t·p_μ = ℓ·p are correct.
  - Δ_2 sits on nine node values and kills degree ≤ 6, so its numerator has degree ≤ 1.
  - μ sits on eight node values and kills degree ≤ 5, since c^k q ∈ D_{3+k} for k ≤ 5.
  - σ = Δ_2∘q kills degree ≤ 3, since c^k q ∈ E_6 for k ≤ 3.
- **Lemma 6.3 [CHECKED].** μ_iΛ_i/b_i = q_iΛ_i equals q_4q_5 at stage 4 and −q_4q_5 at stage 5, and μ_iω_i = σ_i. The polynomial v·κ_3 + δ·p_μ·U has degree ≤ 5 and eight roots, so it vanishes.
- **Lemma 6.4 [CHECKED].** With h = gcd(N, U_3) and d = deg(U_3/h), the product N*·g has degree ≤ 5, so the sixth divided difference on seven points vanishes. d ≤ 2 would make H singular, against (G3).
- **Theorem 6A [CHECKED].** The degree count gives v = c_v(t − 1)p_μ, and the four formulas follow.
- **Corollary 6B [CHECKED].** Adding the two twin equations reproduces the second identity.
- **Extra consistency test, not in session 6 [CHECKED].** The level-6 order conditions Σ b_i c_i^k q_i² = 0 (k ≤ 2, isotropy of W_4) reduce in (S1) to the single twin identity b_4q_4² + b_5q_5² = C·U_3(τ)(b_4q_4 + b_5q_5). This identity follows from session 6's two twin equations: multiply them by q_4 and q_5 and add. So isotropy gives no contradiction and no new condition.
- **Proposition 6C.** Its proof (the three automatic quadrature conditions) is correct. Its count "five free nodes" holds for the b-side alone. Corollary 7B below adds the equation Y_7 = P(c_7), so four nodes are free. Session 6 had named row 7 as the first new condition; this is not an error.

I found no error in session 6.

## 3. Work

### 3.0 Normalisation

The row system below is homogeneous under c → c/u, a_ij → a_ij/u, Y → Y/u². I compute with u = 1 and state results for general u. This is a formal scaling of the row equations only, not of the method. In 3.1–3.3: nodes c_3 = 1, c_4 = c_5 = 2, P(t) = t² − t³/2, π(t) = t(t − 1)(t − 2).

### 3.1 Lemma 7.0: the row equations without x [PROOF]

From sessions 4–5, on every weighted stage:
- Ac = c²/2,
- Ac² = c³/3 + κq with κ = x² − 2x/3,
- Ac³ = c⁴/4 + (γ + εc)q,
- Aq = (1 − c)q.

**Rows 3–5, re-derived.**
- Row 3: a_32·x = 1/2.
- Row 4: Y_4 = −2, a_43 = 4. The third equation then gives γ + 2ε = x³; row 3 gives γ + ε = x³ − x/2. So γ = x³ − x and ε = x/2.
- Row 5: Y_5 = Y, a_54 = (Y + 2)/6, a_53 = (4 − 4Y)/3. The third and fourth equations hold identically.

**The fifth equation.** D_5 = V ⊕ span(g), where V = span(e_2, q, cq, c²q) and g = A(cq). Λ kills V. From rows 4–5:
- (d_5)_4 = −2x³ − 12/5 and (d_5)_5 = Yx³ + 4Y/3 + 4/15, so Λ·d_5 = 4(Y + 2)/(15x);
- g_4 = 2/x and g_5 = −(2 + 4Y)/(3x), so Λ·g = −2(Y + 2)/(3x²) ≠ 0.

Hence G = d_5 + (2x/5)g lies in D_5 and is killed by Λ, so G ∈ V: G = f(c)q + const·e_2 with deg f ≤ 2.
- Stage 3 gives f(1) = x⁴ − 2x/5.
- Stage 4 gives f(2) = x⁴ + 4x/5; stage 5 agrees.
- Stage 6, with row 6 as in session 6, gives G_6 = x⁴q_6 − (w²/5)(w − 2)(w² − 2)/x and Y_6 = −w²(w − 2)/2, so f(w) = x⁴ + (2x/5)(w² − 2).

So f(t) = x⁴ + (2x/5)(t² − 2). ∎

Removing column 2 (a_i2 = Y_i/x), every x cancels. For each weighted row i, with sums over 3 ≤ j < i:

- (R1) Σ a_ij c_j = c_i²/2 − Y_i
- (R2) Σ a_ij c_j² = c_i³/3 − (2/3)Y_i
- (R3) Σ a_ij c_j³ = c_i⁴/4 + (c_i/2 − 1)Y_i
- (R4) Σ a_ij Y_j = (1 − c_i)Y_i
- (R5) Σ a_ij (c_j⁴ + (2/5)c_jY_j) = c_i⁵/5 + (2/5)(c_i² − 2)Y_i

For general u the right sides are: c_i²/2 − Y_i; c_i³/3 − (2u/3)Y_i; c_i⁴/4 + (u·c_i/2 − u²)Y_i; (u − c_i)Y_i; c_i⁵/5 + (2u/5)(c_i² − 2u²)Y_i. In (R5) the weight on the left is c_j⁴ + (2u/5)c_jY_j.

### 3.2 Theorem 7A: elimination [PROOF]

Fix a row i ≥ 7 with node s ≠ 2. Write a = a_i3, S = a_i4 + a_i5, and r_j = a_ij, w_j = c_j, Y_j = P(w_j) + ρ_j for 6 ≤ j < i. Write Y_i = P(s) + ρ_i.

**Step 1.** 2(R1) − 3(R2) + (R3) kills a and S. The coefficient of r_j is 2w − 3w² + w³ = π(w). The right side is s²(1 − s/2)² + (s/2 − 1)Y_i = ((s − 2)/2)(Y_i − P(s)). So

**(E1)** Σ_j r_j π(w_j) = ((s − 2)/2)·ρ_i.

**Step 2.** (R1) and (R2) give, with a_0 = s²(s − 1)/3 and S_0 = s²(s − 1)/12:
- S = S_0 + ρ_i/6 − Σ r_j w_j(w_j − 1)/2,
- a = a_0 − (4/3)ρ_i + Σ r_j w_j(w_j − 2).

**Step 3.** (R4) reads a/2 − 2S + (Y + 2)a_i5 + Σ r_j(P(w_j) + ρ_j) = (1 − s)(P(s) + ρ_i), and a_0/2 − 2S_0 = 0. Since Y + 2 = xδ ≠ 0, this determines a_i5:

(Y + 2)a_i5 = (1 − s)P(s) + (2 − s)ρ_i − Σ r_j[(3/2)w_j² − 2w_j + P(w_j) + ρ_j].

**Step 4.** Multiply (R5) by 5/2. The weights (5/2)c_j⁴ + c_jY_j are 3 at stage 3, 36 at stage 4, 36 + 2(Y + 2) at stage 5, and 2w⁴ + w³ + wρ_j at a stage with node w. Subtract 2·(R4):

2a + 40S + Σ r_j[2w_j⁴ + 2w_j³ − 2w_j² + (w_j − 2)ρ_j] = s⁵/2 + (s² + 2s − 4)Y_i.

- At r = 0, ρ = 0 both sides equal 4s²(s − 1).
- The ρ_i terms: 4ρ_i − (s² + 2s − 4)ρ_i = −(s − 2)(s + 4)ρ_i.
- The r_j terms: 2w⁴ + 2w³ − 20w² + 16w = 2π(w)(w + 4).

So −(s − 2)(s + 4)ρ_i + Σ r_j[2π(w_j)(w_j + 4) + (w_j − 2)ρ_j] = 0. Insert (E1) in the form (s − 2)ρ_i = 2Σ r_jπ(w_j):

**(E2)** Σ_j r_j [2π(w_j)(w_j − s) + (w_j − 2)ρ_j] = 0.

**Converse.** Steps 2 and 3 are invertible: the determinant in (a, S) is 2 and the coefficient of a_i5 is Y + 2 ≠ 0. So (R1)–(R5) hold iff a, S, a_i5 are given by steps 2–3 and (E1), (E2) hold. ∎

**General u.** Put ζ_j = (u/2)(c_j − 2u)ρ_j for j ≥ 6, where c_j ≠ 2u. Then:
- (E1): ζ_i = Σ_{6≤j<i} a_ij π(c_j);
- (E2): Σ_{6≤j<i} a_ij [(c_j − c_i)π(c_j) + ζ_j] = 0.

Both are homogeneous of degree 4 and 5.

**Remarks.**
- **[PROOF]** Conceptually, ζ_i = (Aπ(c))_i − π(x)q_i = Π_4(c_i) + (u/2)(c_i − 2u)Y_i with Π_4 = ∫_0^t π = t²(t − 2u)²/4. So (E1) is the defect identity for the cubic π, and (E2) says that Ã maps cπ + ζ to c∘ζ.
- **[PROOF]** With B = diag(π(c))⁻¹ Ã diag(π(c)) and χ = ζ/π(c), the two equations are χ = B·1 and B(c + χ) = c∘χ. That is ([C, B] − B²)·1 = 0.
- At a node c_i = 2u with i ≥ 7 (sub-case X1), (E1) reads ζ_i = 0 and Y_i is not determined by it.

### 3.3 Corollary 7B: row 7 [PROOF]

For i = 7 the only index is j = 6, and ρ_6 = 0 by row 6. (E2) reads

2·a_76·π(c_6)·(c_6 − c_7) = 0.

- π(c_6) ≠ 0 because c_6 ∉ {0, u, 2u}. Session 6 showed c_6 ∉ {0, u} from Lemma 6; c_6 ≠ 2u is (G1).
- c_7 ≠ c_6 by (G1).

So a_76 = 0, and (E1) with c_7 ≠ 2u gives ρ_7 = 0. Steps 2–3 give row 7 = R(c_7), where the **polynomial row R(s)** is, for general u:

- Y = P(s),
- a_i3 = s²(s − u)/(3u²),
- a_i4 + a_i5 = s²(s − u)/(12u²),
- a_i5·(Y + 2u²) = s²(s − u)(s − 2u)/(2u),
- a_ij = 0 for j ≥ 6.

Rows 3 and 6 are R(u) and R(c_6); R(0) is the zero row. So c_7 = u would make row 7 equal to row 3 and c_7 = 0 would make it equal to row 1. Both are excluded by Fang's Lemma 6. ∎

**For later (level 6) [PROOF].** On a polynomial row, at u = 1, x·(A(cq))_i = a/2 − 4S + 2(Y + 2)a_i5 = s²(s − 1)(s − 13/6). For general u: x·g = Γ(c), Γ(t) = t²(t − u)(t − 13u/6). At the twin: x·g_4 = 2u³ and x·g_5 = −u(2u² + 4Y)/3, which is −(2 + 4Y)/3 at u = 1.

**Row 8, for use next [PROOF].** With ρ_6 = ρ_7 = 0, (E1) and (E2) give B_86 + B_87 = χ_8 and B_86c_6 + B_87c_7 = c_8χ_8. So

B_86 = χ_8(c_8 − c_7)/(c_6 − c_7), B_87 = χ_8(c_6 − c_8)/(c_6 − c_7),

with χ_8 = ρ_8/(2c_8(c_8 − u)) in the u-normalised form. Row 8 is a one-parameter family in ρ_8, and it is R(c_8) exactly when ρ_8 = 0.

### 3.4 Theorem 7C: consequences in generic (S) [PROOF, given Theorem 6A]

Assume (G1)–(G3). By Theorem 6A, on I:
- (S1): Y_i = xC·U_3(c_i);
- (S0): Y_i = −xE·c_iU_3(c_i)/p(c_i).

Stages 3, 6, 7 have Y_i = P(c_i) at the three distinct nodes u, c_6, c_7, none of them 0 or 2u.

**(S1).** xC = P(u)/U_3(u), so F_1(t) = U_3(u)P(t) − P(u)U_3(t) vanishes at u, c_6, c_7.
- F_1 ≠ 0: F_1(2u) = −P(u)U_3(2u), with P(u) = u²/2 ≠ 0 and U_3(2u) = −2u·K_3(2u, 2u) ≠ 0.
- deg F_1 ≤ 3 and it has three distinct roots, so deg F_1 = 3 and F_1 = k_1(t − u)(t − c_6)(t − c_7).
- So c_6 and c_7 are the roots of the quadratic F_1/(t − u), whose coefficients depend on u only. They must be real, distinct, and outside {0, u, 2u, 1}.

**(S0).** P(c_i)p(c_i) + xE·c_iU_3(c_i) = 0, that is, F_0(t) = 2u·xE·U_3(t) − t(t − 2u)p(t) vanishes at u, c_6, c_7.
- F_0(2u) = 2u·xE·U_3(2u) ≠ 0, so F_0 is a nonzero cubic with exactly these roots.
- For given (u, c_6, c_7) this is three homogeneous linear equations in (xE, p_0, p_1), which is one determinant condition on the three nodes.

**Both sub-branches.** For i ∈ I, the deviation ρ_i = Y_i − P(c_i) is a nonzero multiple of F(c_i), divided by p(c_i) in (S0). Hence:
- ρ_i ≠ 0 for i = 8, …, 11;
- in (S1), ρ_i = k(c_i − u)(c_i − c_6)(c_i − c_7) and ζ_i = (u·k/2)(c_i − 2u)(c_i − u)(c_i − c_6)(c_i − c_7) on stages 6..11;
- at stage 12, Y_12 = 0, so ζ_12 = Π_4(1) = (1 − 2u)²/4.

**Criterion.** A fourth simple stage with Y_i = P(c_i) gives the cubic four distinct roots, so F ≡ 0, which contradicts F(2u) ≠ 0. So generic (S) is empty if any of the stages 8..11 is shown to be a polynomial row. Equivalently, by (E1), in generic (S) every row 8..11 has ζ_i ≠ 0. ∎

**(S1) in closed form.** Rows 8–11 must satisfy, with the explicit quartic Z(t) = (u·k/2)(t − 2u)(t − u)(t − c_6)(t − c_7):

Ãπ(c) = Z(c), Ã(cπ(c) + Z(c)) = c·Z(c) on stages 6..11.

So Ã sends one cubic to a quartic and one quartic to a quintic, exactly.

**Explicit U_3 [PROOF].** U_3 = −2u·K_3(t, 2u) for the weight t(1 − t). By Christoffel–Darboux, K_3(t, τ) is a constant times [π_4(t)π_3(τ) − π_3(t)π_4(τ)]/(t − τ), with π_n the orthogonal polynomials of that weight. These are the derivatives of the shifted Legendre polynomials P_4 and P_5: with z = 2t − 1, π_3 = z(7z² − 3), which is 4(2t − 1)(7t² − 7t + 1), and π_4 = 21z⁴ − 14z² + 1. The constant does not enter F_1.

### 3.5 Count after this session (a count, not a proof)

| Block | Unknowns | Equations |
|---|---|---|
| b-side | c_6, c_7, c_11, E, three constants | (Q_0)–(Q_2), (B2), (B3), (B4), (B5): Y_7 = P(c_7) |
| free nodes | u, c_8, c_9, c_10 | none |
| rows 8–12 | a_ij with 6 ≤ j < i: 2 + 3 + 4 + 5 + 6 = 20 | (E1), (E2) per row: 10 |
| columns, level ≤ 5 | 9 constants | session 6's net count: 15 |

That is 10 free entries plus 4 free nodes against 15 conditions, before any condition of level 6–8.

## 4. Computations to run

### Script H: exact check of Lemma 7.0, Theorem 7A, Corollary 7B, and the node quadratic of Theorem 7C

Purpose, by part:
1. Rebuild rows 3–6 from the four row conditions of sessions 4–5; re-derive the constant λ = 2xu/5 and the quadratic f; solve row 7 and factor the residual of (R5).
2. Verify the elimination (E1)/(E2) for general u, with three earlier stages carrying arbitrary deviations ρ_j.
3. Check the Christoffel–Darboux form of U_3; print the quadratic whose roots are c_6, c_7 in (S1), its discriminant, and its roots for sample u.

```python
import sympy as sp

x, u, Y, w, s, t = sp.symbols('x u Y w s t')
R = sp.Rational
P = lambda v: -v**2*(v - 2*u)/(2*u)
pi = lambda v: v*(v - u)*(v - 2*u)

# ---------- part 1: rows 3..7 from first principles ----------
kap = x**2 - 2*x*u/3
gam = x**3 - x*u**2
eps = x*u/2
c = {1: sp.Integer(0), 2: x, 3: u, 4: 2*u, 5: 2*u, 6: w, 7: s}
a = {}                                   # a[i][j], 2 <= j < i (column 1 never enters)
q = {1: sp.Integer(0), 2: sp.Integer(0)}

def req(i, row):
    S = lambda f: sum(row[j]*f(j) for j in range(2, i))
    qi = row[2]
    return [S(lambda j: c[j]) - c[i]**2/2,
            S(lambda j: c[j]**2) - c[i]**3/3 - kap*qi,
            S(lambda j: c[j]**3) - c[i]**4/4 - (gam + eps*c[i])*qi,
            S(lambda j: q[j]) - (u - c[i])*qi]

def settle(i, row, unknowns, use):
    E = req(i, row)
    sol = sp.solve([E[k] for k in use], unknowns, dict=True)[0]
    row = {j: sp.simplify(sp.sympify(row[j]).subs(sol)) for j in row}
    print("row", i, "residuals:", [sp.simplify(e) for e in req(i, row)])
    a[i] = row
    q[i] = row[2]

A = lambda i, j: sp.Symbol('a%d_%d' % (i, j))
settle(3, {2: A(3, 2)}, [A(3, 2)], [0])
settle(4, {2: A(4, 2), 3: A(4, 3)}, [A(4, 2), A(4, 3)], [0, 1])
settle(5, {2: Y/x, 3: A(5, 3), 4: A(5, 4)}, [A(5, 3), A(5, 4)], [0, 1])
settle(6, {j: A(6, j) for j in range(2, 6)}, [A(6, j) for j in range(2, 6)], [0, 1, 2, 3])
print("x*q_4, x*q_6 - P(w):", sp.simplify(x*q[4]), sp.simplify(x*q[6] - P(w)))

d5 = lambda i, row: sum(row[j]*c[j]**4 for j in range(2, i)) - c[i]**5/5
g = lambda i, row: sum(row[j]*c[j]*q[j] for j in range(2, i))
lam = sp.simplify(-(q[5]*d5(4, a[4]) - q[4]*d5(5, a[5])) / (q[5]*g(4, a[4]) - q[4]*g(5, a[5])))
print("lambda =", lam, "(expected 2*u*x/5)")
G = lambda i, row: d5(i, row) + lam*g(i, row)
fexp = lambda v: x**4 + R(2, 5)*x*u*(v**2 - 2*u**2)
print("f checks (stages 3,4,5,6):",
      [sp.simplify(G(i, a[i])/q[i] - fexp(c[i])) for i in (3, 4, 5, 6)])

row7 = {j: A(7, j) for j in range(2, 7)}
E7 = req(7, row7)
sol7 = sp.solve(E7, [A(7, j) for j in range(2, 6)], dict=True)[0]
r7 = {j: sp.simplify(row7[j].subs(sol7)) for j in row7}
res5 = sp.factor(sp.simplify(G(7, r7) - fexp(s)*r7[2]))
print("row 7, (R5) residual:", res5)
print("row 7, Y_7 - P(s):", sp.factor(sp.simplify(x*r7[2] - P(s))))
print("row 7 at a_76 = 0:", {j: sp.factor(r7[j].subs(A(7, 6), 0)) for j in r7})

# ---------- part 2: the elimination (E1)/(E2), general u ----------
n = 3
r = sp.symbols('r1:%d' % (n + 1)); wj = sp.symbols('w1:%d' % (n + 1)); rho = sp.symbols('rho1:%d' % (n + 1))
a3, a4, a5, Yi = sp.symbols('a3 a4 a5 Yi')
nodes = [u, 2*u, 2*u] + list(wj)
Ys = [u**2/2, -2*u**2, Y] + [P(wj[k]) + rho[k] for k in range(n)]
co = [a3, a4, a5] + list(r)
S = lambda vec: sum(co[k]*vec[k] for k in range(len(co)))
Q1 = S(nodes) - (s**2/2 - Yi)
Q2 = S([v**2 for v in nodes]) - (s**3/3 - 2*u*Yi/3)
Q3 = S([v**3 for v in nodes]) - (s**4/4 + (u*s/2 - u**2)*Yi)
Q4 = S(Ys) - (u - s)*Yi
Q5 = S([nodes[k]**4 + R(2, 5)*u*nodes[k]*Ys[k] for k in range(len(co))]) \
     - (s**5/5 + R(2, 5)*u*(s**2 - 2*u**2)*Yi)
sol = sp.solve([Q1, Q2, Q4], [a3, a4, a5], dict=True)[0]
zeta = sum(r[k]*pi(wj[k]) for k in range(n))
print("E1 check:", sp.simplify(Q3.subs(sol) - (zeta - u*(s - 2*u)*(Yi - P(s))/2)))
E2 = sum(r[k]*(2*pi(wj[k])*(wj[k] - s) + u*(wj[k] - 2*u)*rho[k]) for k in range(n))
Ysol = P(s) + 2*zeta/(u*(s - 2*u))
print("E2 check, ratio (R5 residual)/E2:", sp.factor(sp.simplify(Q5.subs(sol).subs(Yi, Ysol)/E2)))

# ---------- part 3: U_3 and the nodes c_6, c_7 in (S1) ----------
T = sp.Symbol('tau')
k = sp.symbols('k0:5')
Ug = sum(k[j]*t**j for j in range(5))
eqs = [sp.integrate(Ug*t**j, (t, 0, 1)) - T**j for j in range(1, 5)] + [Ug.subs(t, 1)]
U = sp.expand(Ug.subs(sp.solve(eqs, k, dict=True)[0]))
U3 = sp.cancel(U/(t - 1)).subs(T, 2*u)
z = lambda v: 2*v - 1
p3 = lambda v: z(v)*(7*z(v)**2 - 3)
p4 = lambda v: 21*z(v)**4 - 14*z(v)**2 + 1
CD = sp.cancel((p4(t)*p3(2*u) - p3(t)*p4(2*u))/(t - 2*u))
print("U_3 / Christoffel-Darboux form:", sp.factor(sp.cancel(U3/CD)))
F1 = sp.expand(U3.subs(t, u)*P(t) - P(u)*U3)
Qd = sp.Poly(sp.numer(sp.together(sp.cancel(F1/(t - u)))), t)
print("quadratic for c_6, c_7:", sp.factor(Qd.as_expr()))
print("leading coefficient:", sp.factor(Qd.LC()), "| discriminant:", sp.factor(Qd.discriminant()))
print("values at t = 0, 2u, 1:", [sp.factor(Qd.as_expr().subs(t, v)) for v in (0, 2*u, 1)])
for u0 in [R(1, 20), R(1, 10), R(1, 8), R(1, 6), R(1, 5), R(3, 10), R(1, 3), R(2, 5), R(9, 20), R(3, 5)]:
    print("u =", u0, "roots:", [sp.N(z0, 12) for z0 in sp.Poly(Qd.as_expr().subs(u, u0), t).nroots()])
```

**Confirms:**
- Part 1: all row residuals are 0; x·q_4 = −2u² and x·q_6 − P(w) = 0; lambda = 2ux/5; the four f checks are 0. The row-7 (R5) residual is a constant times a_76·w(w − u)(w − 2u)(w − s) over powers of u and (s − 2u). Y_7 − P(s) is a multiple of a_76. At a_76 = 0 the row equals R(s) of 3.3.
- Part 2: "E1 check" prints 0, and the ratio is a nonzero constant (expected 2/5, possibly times a power of u).
- Part 3: the first line is free of t.

**Refutes:**
- A nonzero row residual or f check: my reconstruction of sessions 4–5 is wrong, and Lemma 7.0 must be redone against their text.
- An (R5) residual for row 7 with a factor that does not contain a_76, or with an extra factor that can vanish for admissible nodes: Corollary 7B fails or needs a sub-case.
- A non-constant ratio in part 2: Theorem 7A is false as stated.

**Informative (part 3):**
- The discriminant, as a function of u, shows for which u the nodes c_6, c_7 of (S1) are real and distinct.
- The values at 0, 2u, 1 show for which u a root collides with a forbidden node.
- If the discriminant is negative for all real u outside the (G3) set, generic (S1) is empty.
- Otherwise the sample roots give starting data for Script G, with c_6 and c_7 now fixed by u.


---

<!-- session 8, 2026-12-09 12:19, 14 min -->

## 1. STATE

**Headline.** A count on the spaces E_j (not D_j) gives an exact identity that sharpens the squeeze. In configuration (α) it forces the Radau vector c·D(c) to be a defect of degree 5. That yields a sixth row equation, a closed relation (T6) between u, c_6, c_7, and makes row 8 rigid. In generic (S1) the nodes u, c_6, c_7, c_8 are then confined to the roots of one univariate polynomial T(u), unless T vanishes identically (Script I tests this). Nothing was run; Script I checks the algebra and computes T.

**Sources.** I had session 7's reply only. Sessions 4–6 are used through the facts session 7 quotes. I rebuilt how Theorem 6A produces Y = xC·U_3(c) on the simple stages (section 2); I did not re-check its genericity lemma.

**Setting (unchanged).** b_2 = 0 only; x = c_2, u = c_3, c_4 = c_5 = 2u, τ = 2u; q = A e_2, Y_i = x q_i; P(t) = −t²(t − 2u)/(2u), π(t) = t(t − u)(t − 2u), Γ(t) = t²(t − u)(t − 13u/6); ρ_i = Y_i − P(c_i); g = A(cq); Λ = q_5 e_4 − q_4 e_5.

**Established this session**

- **Theorem 8E [PROOF]** (any s, order ≥ 9, no D(1) needed). Let π_j be the dimension of the space of polynomials p of degree ≤ j with p(c) ∈ D_j. Then dim E_j = dim D_j + (j + 1) − π_j, and π_j ≤ max(0, 2j − 9). The annihilator of E_j contains the rows Δ_r c^m (r + m ≤ 8 − j) and the rows b∘w with w ∈ D_{8−j}. For j = 5 the only candidate polynomial is t·D(t).
- **Sanity at 13 stages [CHECKED against the brief's §4 dimensions].** Every known set has π_4..π_8 = 0, 1, 3, 5, 7, the maximum at every level. So Theorem 8E excludes none of them.
- **Theorem 8A [PROOF, given session 4's rows 3–5 and g ∉ span(e_2, f(c)q)].** In (α) with q on at least three node values, with or without D(1): dim D_5 = 5, c·D(c) ∈ D_5, dim E_5 = 10, and the annihilator of E_5 is exactly 2-dimensional. This re-derives session 5's "dim D_5 ≤ 5" by a different route.
- **Theorem 8B [PROOF]. Sixth row equation.** On every weighted stage, c_i D(c_i) = f̃(c_i) Y_i − (3D(2u)/u³)·x g_i with one quadratic f̃, and x g_i = Γ(c_i) + (c_i² − 15u c_i/4 + 13u²/6) ρ_i − (5/(2u)) M_i, where M_i = Σ_{6≤j<i} a_ij c_j π(c_j).
- **Theorem 8C [PROOF]. Relation (T6).** If rows 6 and 7 are polynomial rows (hypotheses of Corollary 7B), then
  τ − c_6 − c_7 = 2 c_6 c_7 (63τ³ − 112τ² + 63τ − 12),
  equivalently D(0)(1 − τ/c_6)(1 − τ/c_7) = (tD)′(τ).
- **Theorem 8D [PROOF]. Row 8 is rigid.** With H(t) = D(0)(t − u)(t − 2u)(t − c_6)(t − c_7)/(2u² c_6 c_7) and Ψ(t) = 2u(H − D) + (3D(2u)/(4u³)) t²(t² − 5ut + 20u²/3): ρ_8 = c_8²(c_8 − 2u) H(c_8)/Ψ(c_8). In particular ρ_8 ≠ 0 for c_8 ∉ {0, u, 2u, c_6, c_7}. Session 7's Criterion can therefore never fire at row 8.
- **Corollary 8G [PROOF given Theorems 6A, 7C].**
  - In (S): D(2u) ≠ 0.
  - In generic (S1): c_6, c_7 are functions of u (session 7); (T6) becomes T(u) = 0 with T univariate; c_8 is the root of a linear equation k·J_1(t) = h_4·t with coefficients in u.
  - Rows 9–12 now carry three moment equations each: Σ a_ij π_j, Σ a_ij c_j π_j, Σ a_ij ζ_j are explicit. Row 9 is rigid.
- **Remark for item F [PROOF].** In (α) with c_6 ∉ {0, u, 2u} and Δ_1 ≠ 0: Δ_1 sits on a single node value, and Δ_2 is a multiple of Δ_1.
- **Corollary 8H for item E [PROOF].** At 12 stages, any case: dim D_6 ≤ 8 − dim span(Δ_1, cΔ_1, Δ_2, b∘τ), and dim D_5 ≤ 7 − dim span(Δ_1 c^m (m ≤ 2), Δ_2, cΔ_2, Δ_3, b∘D_3). In Fang's Theorem 4 case with D(1), b∘τ ≠ 0, so dim D_6 ≤ 6 unless b∘τ is a multiple of Δ_2.

**What this session changed.**
- Level 5 is now complete on the rows: six equations per row, (R1)–(R5) and the new one.
- Generic (S1): a count gave four free nodes u, c_8, c_9, c_10 before; now u is confined to the roots of T and c_8 is a function of u. The first eight stages are isolated unless T ≡ 0.
- Session 7's proposed target "ρ_8 = 0" is unreachable; replaced by the closed form.
- One slip found in session 7 (general-u twin values of g, section 2).

**Where 12 stages is used.** In Theorem 8A through 12 − 6 − dim D_5 + π_5 ≥ 2. With 13 stages the same count gives dim D_5 ≤ 6. Khashin's family has dim D_5 = 6, π_5 = 1, and a 2-dimensional annihilator of E_5: consistent.

**Agenda status**
- D: settled, empty (session 3).
- D2a, generic (S1): reduced to finitely many candidate values of u (Script I), each with c_6, c_7, c_8 fixed. Not closed.
- D2a, generic (S0): Theorems 8B–8D apply; (T6) is one extra equation. Not closed.
- D2a (X1)–(X3), (C), (T), and D2b: open. Theorems 8A–8D are rows-only and hold there under their node hypotheses.
- E, F: first general statements (8E, 8H, the remark). Otherwise open.
- A, B, C, G: open.

**Where the next session should start.**
1. If Script I's output is available: for each admissible real root u of T, the first eight stages are explicit. Test them against session 6's b-side system. If no root is admissible, generic (S1) is empty.
2. Level 6 through Theorem 8E. If (c − 2u)g ∉ span(e_2, c^k q, k ≤ 3), then dim D_6 = 7 and π_6 = 3, so c·J_3(c) ∈ D_6, where J_3 is the cubic orthogonal to quadratics for the weight t. Write c J_3(c) = F(c) q + L(c) g (deg F ≤ 3, deg L ≤ 1). Stages 3–8 fix the six constants; row 9 is rigid by 8G, so it gives the first test. The other branch, (c − 2u)g = f(c)q, is explicit on stages 3–8 and should be tested first.
3. Then (S0) with (T6).

```json
{"session": 8, "item": "D2", "verdict": "Session 7 re-derived; one slip in its general-u twin values of g (no consequence). New exact identity dim E_j = dim D_j + (j+1) - pi_j (pi_j = polynomial defects), consistent with all 13-stage data. In (alpha), with or without D(1): c D(c) is a defect of degree 5, giving a sixth row equation, the relation tau - c6 - c7 = 2 c6 c7 (63 tau^3 - 112 tau^2 + 63 tau - 12) with tau = 2 c3, and a closed form for row 8 (rho_8 never zero). In generic (S1) this confines u to the roots of one univariate polynomial T (unless T is identically zero) and fixes c6, c7, c8. Not closed; one exact script given, not run.",
 "status": {"A": "open", "B": "open", "C": "open", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: generic (S1) reduced to finitely many u with stages 1-8 explicit (Script I); (S0), X1-X3, (C), (T), D2b open", "E": "in progress: Theorem 8E and Corollary 8H; cases open", "F": "in progress: one remark in (alpha); otherwise open", "G": "open"},
 "next": "D2", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 7: Lemma 7.0, Theorem 7A, Corollary 7B, Theorem 7C.

- **Rows 3–5 and Lemma 7.0 [CHECKED]** by hand at u = 1.
  - Y_4 = −2, a_43 = 4, γ = x³ − x, ε = x/2, a_54 = (Y + 2)/6, a_53 = (4 − 4Y)/3.
  - Λ·d_5 = 4(Y + 2)/(15x) and Λ·g = −2(Y + 2)/(3x²), so the constant is 2x/5.
  - f(1) = x⁴ − 2x/5 and f(2) = x⁴ + 4x/5; stage 5 agrees.
- **Theorem 7A [CHECKED]**, every step.
  - 2(R1) − 3(R2) + (R3) has coefficient π(w) and right side ((s − 2)/2)ρ_i.
  - The formulas for S, a, a_i5 are correct.
  - In step 4 the weights are 3, 36, 36 + 2(Y + 2), 2w⁴ + w³ + wρ. Both sides equal 4s²(s − 1) at r = ρ = 0. The ρ_i coefficient is −(s − 2)(s + 4). The r_j coefficient is 2π(w)(w + 4) + (w − 2)ρ_j. (E2) follows.
- **Corollary 7B [CHECKED].** a_76 = 0, ρ_7 = 0, and Γ(t) = t²(t − u)(t − 13u/6) on polynomial rows.
- **[ERROR], minor.** In 3.3 "for later", the general-u twin values of g have the wrong weight. Since a_43 = 4u, x·g_4 = 2u⁴ (not 2u³) and x·g_5 = −u²(2u² + 4Y)/3 (not −u(2u² + 4Y)/3). The u = 1 values are right. Nothing in session 7 used the general-u values; I use the corrected ones below.
- **Theorem 7C [CHECKED, conditional on Theorem 6A].** I rebuilt the source of the (S1) formula.
  - Λ = δ·U(c)∘b + v(c)∘Δ_2 on stages 2..12, with ∫U t^j = τ^j for j = 1..4 and U(1) = 0, so U = (t − 1)U_3.
  - On a simple stage Λ_i = 0 gives b_i = −v Δ_2/(δU), and b∘q = ℓ(c)Δ_2 gives q_i = −δ ℓ U/v.
  - With v ∝ (t − 1)p_μ and t·p_μ = ℓ·p, the branch p ∝ t gives Y = xC·U_3(c). This is (S1); it is the branch where Δ_2 vanishes at stage 1.
  - The cubic argument for F_1 is then correct.
  - I did not re-derive Lemma 6.4 (v ∝ (t − 1)p_μ).
- **On the Criterion.** It is correct as a statement. Theorem 8D shows row 8 can never satisfy it.

## 3. Work

### 3.1 Theorem 8E: the count on E_j [PROOF]

Let the method have s stages and order ≥ 9, and let 0 ≤ j ≤ 8. Let 𝒫_j be the space of polynomials p of degree ≤ j whose stage vector p(c) lies in D_j, and π_j = dim 𝒫_j.

**(a)** dim E_j = dim D_j + (j + 1) − π_j.

Every expression of degree ≤ j equals its interpretation evaluated at c plus a defect, so E_j = P_j(c) + D_j. The map p ↦ p(c) + D_j from P_j onto E_j/D_j has kernel 𝒫_j.

**(b)** Each p ∈ 𝒫_j has p(0) = 0 and ∫_0^1 p r = 0 for all r of degree ≤ 8 − j. Hence π_j ≤ max(0, 2j − 9): the values 0, 1, 3, 5, 7 for j = 4..8. Also 𝒫_5 ⊆ span(t·D(t)).

Let p(c) = w with w a defect of degree ≤ j. Stage 1 gives p(0) = 0. For deg r ≤ 8 − j, b·(r(c)p(c)) = b·(r(c)w) = 0 by the order conditions, and the left side is ∫ r p by quadrature. Write p = t·h with deg h ≤ j − 1. The form (h, r) ↦ ∫ t h r on P_{j−1} × P_{8−j} has rank min(j, 9 − j). For j = 5 the Radau fact of the squeeze note gives p ∝ tD.

**(c)** The annihilator of E_j has dimension s − (j + 1) − dim D_j + π_j. It contains Δ_r c^m for r ≥ 1, r + m ≤ 8 − j (Fang's Lemma 8 and the module remark) and b∘w for w ∈ D_{8−j}, because w·v is a defect of degree ≤ 8 for v ∈ E_j.

**Comparison with Theorem S.** For j ≥ 5 the bound has the same value when π_j is maximal. The differences are:
- D(1) and b_s ≠ 0 are not needed.
- The rows b∘D_{8−j} and Δ_1 c^m are included.
- The slack is identified: the bound drops by one for each missing polynomial defect.

For j = 4 one must add the row b∘K_4(c, 0) − e_1, which also annihilates E_4; Theorem S is then recovered.

**13 stages.** From the brief's §4: dim E_2..E_8 = 4, 6, 9, 11, 12, 13, 13 and dim D_2..D_8 = 1, 2, 4, 6, 8, 10, 11. So π = 0, 0, 0, 1, 3, 5, 7. The annihilators of E_4, E_5, E_6 have dimensions 4, 2, 1, matching span(Δ_2, cΔ_2) at level 5.

**Corollary 8H [PROOF].** At s = 12, (c) with j = 6 and j = 5 gives the two bounds stated in the STATE. b∘τ = 0 exactly when M = 0.

### 3.2 Theorem 8A: c·D(c) is a defect in (α) [PROOF]

**Hypotheses.** (α), and q is nonzero on at least three node values. This holds when c_6 ∉ {0, u, 2u}, because (R1)–(R4) give Y_6 = P(c_6) ≠ 0. From session 4: e_2, q, cq, c²q, g are independent, so dim D_5 ≥ 5.

**Two independent rows in the annihilator of E_5.** The row b∘q annihilates E_5. It is nonzero at stage 3 (node u) and at stage 4 (node 2u), since q_3 = u²/(2x), q_4 = −2u²/x and b_3, b_4 ≠ 0. Let Δ be Δ_1 if Δ_1 ≠ 0 and Δ_2 otherwise; Δ ≠ 0 by Lemma 8. Both Δ and cΔ annihilate E_5.
- If Δ sits on two or more node values, Δ and cΔ are independent.
- If Δ sits on one node value, b∘q is not a multiple of it.

**Count.** By 8E(c) at s = 12: 2 ≤ 6 − dim D_5 + π_5 ≤ 7 − dim D_5. Hence dim D_5 = 5 and π_5 = 1, so c·D(c) ∈ D_5; dim E_5 = 10 and the annihilator is exactly 2-dimensional. ∎

**Consequences.**
- In branch (S) the annihilator is span(Δ_2, cΔ_2). So b∘q, Δ_3 and Δ_2 A are each (linear in c) × Δ_2. This re-derives session 5's shape of (S).
- **Remark for F [PROOF].** Let Δ_1 ≠ 0 and c_6 ∉ {0, u, 2u}.
  - If Δ_1 sat on two node values, then b∘q ∈ span(Δ_1, cΔ_1) would be supported on those two values, which must be u and 2u. But q_6 ≠ 0 at a third node. So Δ_1 sits on one node value c*.
  - Then the annihilator is span(Δ_1, b∘q). Write Δ_2 = αΔ_1 + β b∘q. The row cΔ_2 also lies in the span, so β(c − m) b∘q is a multiple of Δ_1 for some m. Since b∘q sits on three node values, β = 0.

### 3.3 Theorem 8B: the sixth row equation [PROOF]

D_5 = V ⊕ span(g) with V = span(e_2, q, cq, c²q). So c·D(c) = f(c) q + λ′ g + κ′ e_2 on all stages, with deg f ≤ 2.

**The constant λ′.** Apply Λ, which kills V. With the corrected twin values:
- Λ·g = −(2u⁴/(3x²))(Y + 2u²),
- Λ·(cD(c)) = 2u D(2u)(Y + 2u²)/x.

So λ′ = −3x D(2u)/u³. Put f̃ = f/x. On every weighted stage:

**(R6)** c_i D(c_i) = f̃(c_i) Y_i − (3D(2u)/u³)·x g_i.

Stage 4 gives f̃(2u) = −4D(2u)/u; stage 5 then holds identically. Stage 3 gives f̃(u) = 2D(u)/u.

**x g_i on a general row.** Using steps 2–3 of Theorem 7A, for u = 1:

x g_i = a/2 − 4S + 2(Y + 2)a_i5 + Σ r_j w_j Y_j = Γ(s) − 2(s − 4/3)ρ_i + Σ r_j [(w_j − 2)ρ_j − π(w_j)(w_j − 1)/2].

Restore u by weights, insert ζ_j = (u/2)(c_j − 2u)ρ_j, then use (E2) in the form Σ r_j ζ_j = c_i ζ_i − M_i and (E1):

**x g_i = Γ(c_i) + (c_i² − (15u/4)c_i + 13u²/6) ρ_i − (5/(2u)) M_i**, with M_i = Σ_{6≤j<i} a_ij c_j π(c_j).

Checks by hand: row 5 (ρ = Y, M = 0) gives −u²(2u² + 4Y)/3; row 4 (ρ = −2u²) gives 2u⁴.

**(E3).** Put H(t) = D(t) + t(t − 2u) f̃(t)/(2u) + 3D(2u) t(t − u)(t − 13u/6)/u³, so that t·H(t) = tD − f̃P + (3D(2u)/u³)Γ. Then (R6) reads

c_i H(c_i) = f̃(c_i) ρ_i − (3D(2u)/u³)[(c_i² − (15u/4)c_i + 13u²/6) ρ_i − (5/(2u)) M_i]. ∎

### 3.4 Theorem 8C: the relation (T6) [PROOF]

Assume the hypotheses of Corollary 7B, so rows 3, 6, 7 are polynomial rows with ρ = 0 and M = 0. (E3) gives H(u) = H(c_6) = H(c_7) = 0.

- H(2u) = D(2u) + 3D(2u)(2u)(u)(−u/6)/u³ = 0, whatever f̃ is.
- H(0) = D(0) = 5/126.

H has degree ≤ 4 and four distinct roots u, 2u, c_6, c_7 (c_7 ∉ {0, u} by 7B). So

H(t) = h_4 (t − u)(t − 2u)(t − c_6)(t − c_7), h_4 = D(0)/(2u² c_6 c_7).

Then f̃ is determined by t(t − 2u) f̃(t)/(2u) = N(t), with N = H − D − (3D(2u)/u³) t(t − u)(t − 13u/6). Here N(0) = N(2u) = 0, so f̃ is a quadratic and f̃(u) = 2D(u)/u holds.

The twin condition remains. N′(2u) = f̃(2u) = −4D(2u)/u. The derivative of t(t − u)(t − 13u/6) at 2u is 3u²/2, so

H′(2u) = D′(2u) + 9D(2u)/(2u) − 4D(2u)/u = D′(2u) + D(2u)/(2u).

With H′(2u) = h_4·u·(2u − c_6)(2u − c_7) and τ = 2u:

**D(0)(τ − c_6)(τ − c_7) = c_6 c_7 · (tD)′(τ).**

Since (tD)′(t) − D(0) = (5/63) t (63t³ − 112t² + 63t − 12), this is

**(T6) τ − c_6 − c_7 = 2 c_6 c_7 (63τ³ − 112τ² + 63τ − 12).** ∎

(T6) is a rows-only relation. It holds in every branch of (α) where rows 6 and 7 are polynomial rows.

### 3.5 Theorem 8D: row 8 [PROOF]

For row 8, ζ_6 = ζ_7 = 0, so (E2) gives M_8 = c_8 ζ_8 = (u/2) c_8 (c_8 − 2u) ρ_8. Write s = c_8. (E3) becomes s·H(s) = ρ_8·J(s) with

J(t) = f̃(t) + (3D(2u)/(4u³))(t² + 5ut − 26u²/3).

Multiply by t(t − 2u) and insert f̃:

t(t − 2u) J(t) = Ψ(t) := 2u[H(t) − D(t)] + (3D(2u)/(4u³)) t²(t² − 5ut + 20u²/3).

Checks by hand:
- Ψ(0) = 0.
- Ψ(2u) = −2u D(2u) + 2u D(2u) = 0.
- Ψ′(2u) = 2u[H′(2u) − D′(2u)] − D(2u), which is zero exactly by (T6).

So Ψ = t(t − 2u)² J_1(t) with J_1 linear, and J(2u) = 0. The latter is forced: row 5 is a one-parameter family in Y.

Hence

**ρ_8 = c_8²(c_8 − 2u) H(c_8)/Ψ(c_8) = h_4 c_8 (c_8 − u)(c_8 − c_6)(c_8 − c_7)/J_1(c_8).**

If c_8 ∉ {0, u, 2u, c_6, c_7} then c_8 H(c_8) ≠ 0, so ρ_8 ≠ 0 and J_1(c_8) ≠ 0. Row 8 is determined by (u, c_6, c_7, c_8), through session 7's B_86, B_87. ∎

### 3.6 Corollary 8G: consequences in (S) and generic (S1) [PROOF given Theorems 6A, 7C]

**D(2u) ≠ 0 in (S).** If D(2u) = 0, (R6) at stage 12 reads D(1) = f̃(1)·Y_12. In (S), a_{12,2} = 0, so Y_12 = 0, while D(1) = 1/126. Contradiction. For D(2u) ≠ 0, stage 12 gives x g_12 = −u³/(378 D(2u)).

**Generic (S1).** By Theorem 7C, c_6 + c_7 and c_6 c_7 are rational functions of u. Inserting them in (T6) gives one equation T(u) = 0. So u is algebraic with finitely many values, unless T ≡ 0; Script I prints T.

On the simple stages ρ_i = k(c_i − u)(c_i − c_6)(c_i − c_7), with k = P(u)·lc(U_3)/U_3(u) + 1/(2u). Comparing with Theorem 8D at stage 8:

k·J_1(c_8) = h_4·c_8.

This is linear in c_8 with coefficients in u. So c_8 is a function of u, or the equation is void for that u.

**Rows 9–12.** If D(2u) ≠ 0, (E3) gives M_i explicitly from c_i and ρ_i. Each row then has three linear equations on its entries a_ij (6 ≤ j < i): (E1), (E2), (E3). Row 9 has three entries and is rigid. Rows 10, 11, 12 keep 1, 2, 3 free entries.

**Count for generic (S1), level ≤ 5 rows only (a count, not a proof).** Free: c_9, c_10 and six row entries. Fixed up to finitely many choices: u, c_6, c_7, c_8, rows 3–9. The column conditions and levels 6–8 are untouched.

### 3.7 Level 6, prepared [SKETCH]

Let V_6 = span(e_2, c^k q, k ≤ 3).
- **Branch (i):** (c − 2u)g ∈ V_6. On stages 3–8 everything is explicit, so this is a finite test.
- **Branch (ii):** D_6 = V_6 ⊕ span(g, cg), dim D_6 = 7. By 8E, π_6 = 3, the maximum, so c·J_3(c) ∈ D_6 and the annihilator of E_6 is span(Δ_2). Also q² = F_q(c) q + L_q(c) g. The twin gives x L_q(2u) = −3Y and x F_q(2u) = −3Y − 2u² (computed at u = 1 and scaled; to be re-checked).

## 4. Computations to run

### Script I: exact check of Theorems 8B–8D, and the polynomial T(u) of generic (S1)

Purpose, by part:
- **Part A.** Rebuild rows 4–8 from (R1)–(R5) for general u. Check the x g formula and M_8. Solve the defect identity for f̃ and λ′ on stages 3–6. Check that the stage-7 residual is (T6) times a factor, and that the stage-8 solution for ρ_8 equals c_8²(c_8 − 2u)H/Ψ once (T6) holds.
- **Part B.** In generic (S1): compute U_3, the quadratic for c_6, c_7, the polynomial T(u), its real roots, and for each root the values c_6, c_7, c_8, D(2u).

```python
import sympy as sp

u, Y, w6, w7, s, t, rho = sp.symbols('u Y w6 w7 s t rho')
R = sp.Rational
D = lambda v: v**4 - R(20, 9)*v**3 + R(5, 3)*v**2 - R(10, 21)*v + R(5, 126)
P = lambda v: -v**2*(v - 2*u)/(2*u)
pi = lambda v: v*(v - u)*(v - 2*u)
Gam = lambda v: v**2*(v - u)*(v - R(13, 6)*u)

# ---------------- Part A: rows 3..8, column 2 eliminated ----------------
nodes, Ys, Gs = [u], [u**2/2], [sp.Integer(0)]          # stage 3

def add_row(name, si, Yi, extra, use):
    n = len(nodes)
    coef = list(sp.symbols('a%s_3:%d' % (name, n + 3)))
    S = lambda f: sum(coef[k]*f(nodes[k], Ys[k]) for k in range(n))
    res = [S(lambda c, y: c) - (si**2/2 - Yi),
           S(lambda c, y: c**2) - (si**3/3 - 2*u*Yi/3),
           S(lambda c, y: c**3) - (si**4/4 + (u*si/2 - u**2)*Yi),
           S(lambda c, y: y) - (u - si)*Yi,
           S(lambda c, y: c**4 + R(2, 5)*u*c*y) - (si**5/5 + R(2, 5)*u*(si**2 - 2*u**2)*Yi)]
    sol = sp.solve([res[k] for k in use], coef + extra, dict=True)[0]
    cv = [sp.factor(sp.sympify(cf).subs(sol)) for cf in coef]
    Yv = sp.factor(sp.sympify(Yi).subs(sol))
    print('row', name, 'residuals:', [sp.simplify(r.subs(sol)) for r in res])
    G = sp.factor(sum(cv[k]*nodes[k]*Ys[k] for k in range(n)))
    nodes.append(si); Ys.append(Yv); Gs.append(G)
    return cv, Yv, G

Y4, Y6, Y7 = sp.symbols('Y4 Y6 Y7')
a4, y4, G4 = add_row('4', 2*u, Y4, [Y4], [0, 3])
a5, y5, G5 = add_row('5', 2*u, Y, [], [0, 1])
a6, y6, G6 = add_row('6', w6, Y6, [Y6], [0, 1, 2, 3])
a7, y7, G7 = add_row('7', w7, Y7, [Y7], [0, 1, 2, 3, 4])
a8, y8, G8 = add_row('8', s, P(s) + rho, [], [0, 1, 2, 3, 4])
print('Y4, x g4, x g5:', y4, G4, sp.factor(G5))
print('Y6-P, Y7-P, a76:', sp.simplify(y6 - P(w6)), sp.simplify(y7 - P(w7)), a7[3])
print('G6-Gam, G7-Gam:', sp.simplify(G6 - Gam(w6)), sp.simplify(G7 - Gam(w7)))
M8 = a8[3]*w6*pi(w6) + a8[4]*w7*pi(w7)
print('M8 check:', sp.simplify(M8 - s*(u/2)*(s - 2*u)*rho))
print('x g8 formula check:', sp.simplify(
    G8 - (Gam(s) + (s**2 - R(15, 4)*u*s + R(13, 6)*u**2)*rho - R(5, 2)*M8/u)))

f0, f1, f2, lam = sp.symbols('f0 f1 f2 lam')
eq = lambda i: nodes[i]*D(nodes[i]) - (f0 + f1*nodes[i] + f2*nodes[i]**2)*Ys[i] - lam*Gs[i]
sol = sp.solve([eq(0), eq(1), eq(2), eq(3)], [f0, f1, f2, lam], dict=True)[0]
print('lambda + 3 D(2u)/u^3:', sp.simplify(sol[lam] + 3*D(2*u)/u**3))
tau = 2*u
Kc = 63*tau**3 - 112*tau**2 + 63*tau - 12
T6 = tau - w6 - w7 - 2*w6*w7*Kc
print('stage-7 residual / T6:', sp.factor(sp.cancel(sp.together(eq(4).subs(sol))/T6)))
w7s = sp.solve(T6, w7)[0]
rho8 = sp.solve(sp.together(eq(5).subs(sol)), rho)[0]
H = R(5, 126)*(t - u)*(t - 2*u)*(t - w6)*(t - w7)/(2*u**2*w6*w7)
Psi = 2*u*(H - D(t)) + 3*D(2*u)/(4*u**3)*t**2*(t**2 - 5*u*t + R(20, 3)*u**2)
form = s**2*(s - 2*u)*H.subs(t, s)/Psi.subs(t, s)
print('rho_8 formula check (on T6):', sp.simplify((rho8 - form).subs(w7, w7s)))
print('Psi(0), Psi(2u):', sp.simplify(Psi.subs(t, 0)), sp.simplify(Psi.subs(t, 2*u)))
print("Psi'(2u) / T6:", sp.factor(sp.cancel(sp.together(sp.diff(Psi, t).subs(t, 2*u))/T6)))

# ---------------- Part B: generic (S1) ----------------
TT = sp.Symbol('TT')
kk = sp.symbols('k0:5')
Ug = sum(kk[j]*t**j for j in range(5))
eqs = [sp.integrate(Ug*t**j, (t, 0, 1)) - TT**j for j in range(1, 5)] + [Ug.subs(t, 1)]
Uq = sp.expand(Ug.subs(sp.solve(eqs, kk, dict=True)[0]))
U3 = sp.expand(sp.cancel(Uq/(t - 1)).subs(TT, 2*u))
F1 = sp.expand(2*u*(U3.subs(t, u)*P(t) - P(u)*U3))
Q, rem = sp.div(sp.Poly(F1, t), sp.Poly(t - u, t))
print('remainder (expect 0):', rem.as_expr())
q2, q1, q0 = [sp.factor(cf) for cf in Q.all_coeffs()]
print('quadratic for c6, c7: q2, q1, q0 =', q2, '|', q1, '|', q0)
e1, e2 = sp.cancel(-q1/q2), sp.cancel(q0/q2)
Tu = sp.numer(sp.together(tau - e1 - 2*e2*Kc))
print('T(u) =', sp.factor(Tu))
kS1 = sp.cancel(P(u)*sp.Poly(U3, t).LC()/U3.subs(t, u) + 1/(2*u))
h4 = R(5, 126)/(2*u**2*e2)
HS = h4*(t - u)*(t - 2*u)*(t**2 - e1*t + e2)
PsiS = 2*u*(HS - D(t)) + 3*D(2*u)/(4*u**3)*t**2*(t**2 - 5*u*t + R(20, 3)*u**2)
Kq = sp.Poly(sp.together(kS1*PsiS - h4*t**2*(t - 2*u)**2), t)
c8 = sp.cancel(-Kq.coeff_monomial(t)/(4*u**2*Kq.coeff_monomial(t**4)))
if sp.Poly(Tu, u).is_zero:
    print('T is identically zero: (T6) gives no condition in (S1)')
else:
    for r0 in sp.Poly(Tu, u).sqf_part().nroots(n=30, maxsteps=500):
        if abs(sp.im(r0)) > sp.Float(10)**(-20):
            continue
        u0 = sp.re(r0)
        if abs(u0) < sp.Float(10)**(-20):
            continue
        ev = lambda ex: sp.N(sp.sympify(ex).subs(u, u0), 25)
        E1, E2 = ev(e1), ev(e2)
        disc = E1**2 - 4*E2
        print('u =', u0, '| 2u =', 2*u0, '| disc =', disc)
        if disc > 0:
            print('   c6, c7 =', (E1 - sp.sqrt(disc))/2, (E1 + sp.sqrt(disc))/2)
        print('   D(2u) =', ev(D(2*u)), '| k =', ev(kS1), '| c8 =', ev(c8))
```

**Confirms (Part A):**
- All row residuals are 0; Y_4 = −2u², x g_4 = 2u⁴, x g_5 = −u²(2u² + 4Y)/3; a_76 = 0.
- "M8 check", "x g8 formula check", "lambda + 3 D(2u)/u^3", "rho_8 formula check", Psi(0), Psi(2u) all print 0.
- "stage-7 residual / T6" and "Psi'(2u) / T6" are free of the factor T6, with no numerator factor that vanishes for admissible nodes (factors w7, w7 − u, w7 − 2u, w7 − w6 are expected).

**Refutes:**
- A nonzero check invalidates the corresponding formula of 3.3–3.5.
- A stage-7 residual not divisible by T6 means (T6) is wrong as stated; the residual printed is then the correct relation.

**Informative (Part B):**
- If T is identically zero, (T6) adds nothing in (S1), and Corollary 8G's finiteness claim falls.
- Otherwise each real root u with disc > 0, c_6, c_7, c_8 real, pairwise distinct and outside {0, u, 2u, 1}, and D(2u) ≠ 0 is a candidate. If there is none, generic (S1) is empty, given Theorems 6A and 7C.
- Surviving candidates give exact starting data (u, c_6, c_7, c_8) for the b-side system of session 6 and for the level-6 test of 3.7.


---

<!-- session 9, 2026-12-09 12:33, 14 min -->

## 1. STATE

**Headline.** I left D2 for this session and worked on items A, B, C and E. D2 is waiting on Script I (never run), and a tenth unrun script there would add little. Dualising session 8's Theorem 8E gives a short proof that settles item A in a stronger form than the squeeze note's section 6 and reduces B and C to one rigid structure. Nothing was run.

**Definitions.**
- N_j is the space of rows that annihilate E_j, and n_j = dim N_j. At 12 stages n_j = 11 − j − dim D_j + π_j (Theorem 8E).
- top(ρ) is the largest stage index where the row ρ is nonzero.
- A *dead row* is a nonzero row ρ with ρA = 0, ρ·1 = 0, supported on stages that share one node value.
- κ_4 = b∘K(c) − e_1 with K = 630·D (the Radau quartic). It lies in N_4, and K(0) = 25, K(1) = 5.

**Established this session**

- **Lemma 9.1 (dual filtration) [PROOF].** N_8 ⊂ N_7 ⊂ …; N_{j+1}C ⊂ N_j; N_{j+1}A ⊂ N_j; N_{j+k}∘E_k ⊂ N_j.
- **Lemma 9.2 (top lemma) [PROOF].**
  - ρA is zero or has a smaller top than ρ.
  - A dead row is carried by at least three stages; with two carriers two rows of A would coincide.
  - If N_{j+1} = N_j ≠ 0, this space contains a dead row.
- **Theorem 9B [PROOF; uses Fang's Lemmas 6 and 8 only].** Take 12 stages, order 9 and D(1). Then dim D_4 ∈ {3, 4, 5}. If dim D_4 ≥ 4, N_5 contains a dead row. For dim D_4 = 4 exactly one of the following holds:
  - **(A2)** Δ_2 sits on two node values, with parts Δ' (larger top) and Δ''. Then Δ''A = 0 and Δ'A = βΔ''. Δ'' has at least 3 carriers, Δ' at least 2.
  - **(A1-dead)** Δ_2 sits on one node value, Δ_2A = 0, at least 3 carriers.
  - **(A1-live)** Δ_2 sits on one node value and r = Δ_2A ≠ 0 is a dead row with top below top(Δ_2).

  In (A2) and (A1-live), given Fang's strict growth: N_5 is 2-dimensional, dim D_5 = 5 and c·D(c) ∈ D_5.
- **Corollary 9B′ (items A, B, C) [PROOF, given Fang's Theorem 3(1) for dim W_4 = 2].** In the case M = 0, z = 2, W_3 = 0 with D(1):
  - At least three *weighted* stages among {1, 4, …, 11} share a node, and their rows of A are linearly dependent with coefficients summing to zero.
  - "Each repeated node carries exactly two stages" is impossible in every sub-case. The restriction W_4 = span(η_1, η_2) is not needed, and the sub-case b_1 = 1/25 is covered.
  - The two-stage shape of the 13-stage "third set" and "c6 = c12 set" cannot occur at 12 stages.
  - Section 6's description of W_4 is confirmed: b∘D_4 is a 2-dimensional subspace of span(Δ′, Δ″, κ_4), and a κ_4 component forces b_1 = 1/25 when stage 1 carries no Δ_2.
- **Corollary 9C (configuration (α), q on at least three node values) [PROOF, given Theorem 8A].**
  - n_6 = 1 and dim D_6 = 4 + π_6 ∈ {6, 7}.
  - Branch (S): N_7 = 0, so E_7 is all of R^12, dim D_7 = 4 + π_7 and dim D_8 = 3 + π_8. Hence π_8 ≥ π_7 + 2 ≥ 5: one polynomial defect of degree at most 8 beyond t^k·tD(t) (k ≤ 3) is forced.
  - Branch (C): N_7 = 0 or Δ_2 is dead.
  - Without D(1): Δ_1 is a dead row. This sharpens session 8's remark.
- **Proposition 9D (any 12-stage method of order 9, with or without D(1)) [PROOF, given Fang's Theorem 1 and Lemma 8].** dim D_6 ≤ 7, dim D_7 ≤ 9, dim D_8 ≤ 10, and π_6 ≥ 1, π_7 ≥ 2, π_8 ≥ 4. So some nonzero polynomial p = t·(a J_3 + b J_4 + c J_5) has p(c) ∈ D_6, where J_k are the orthogonal polynomials for the weight t on [0, 1] and J_4 = D.

**Where 12 stages is used.** Only through n_4 = 12 − 5 − dim D_4. With dim D_4 = 4 the rows of N_4 that vanish at the last stage form a 2-dimensional space, which the pair (C, A) must preserve. At 13 stages that space is 3-dimensional (it is L_4 of the note) and the argument gives nothing. The third set, where Δ_2 = δ(e_11 − e_12) and rows 11, 12 differ, is not excluded.

**What this session changed.**
- Item A is settled (empty), by a triangularity argument that replaces the note's "at most five nodes" sketch.
- Items B and C merge into one question: can a dead row exist? There are three explicit configurations.
- Item E gets a dichotomy under D(1): dim D_4 = 3, or a dead row.
- One missing hypothesis found in session 8's Theorem 8C (section 2).

**Agenda status**
- A: settled, empty (proof; rests on Fang's Lemmas 6, 8 and Theorem 3(1)).
- B, C: in progress. Reduced to configurations (A2), (A1-dead), (A1-live); not closed.
- D: settled (session 3).
- D2: in progress, unchanged except Corollary 9C. Script I pending.
- E: in progress. Theorem 9B covers every row with D(1) and dim D_4 ≥ 4. The rows with dim D_4 = 3 (Theorem 4, M = 2, (α)) stay open.
- F: in progress. In (α) without D(1), Δ_1 is dead. Theorem 9B's proof needs c_12 = 1 and does not transfer.
- G: open.

**Where the next session should start.**
1. Item B: try to exclude a dead row ρ ∈ N_5 in the case W_3 = 0, z = 2. Available tools:
   - E_3 is polynomial on the weighted stages, so on the carriers of ρ every expression of degree at most 3 is constant and E_4 restricted to them is span(1) + W_4.
   - b∘D_4 ⊂ N_4 and W_4 is isotropic: if b∘w = ρ for some w ∈ D_4, then Σ ρ_i²/b_i = 0.
   - Triangularity: with carriers i_1 < … < i_k, a_{i_k, j} = 0 for i_{k−1} ≤ j < i_k.
   - c·D(c) ∈ D_5 in (A2) and (A1-live).
   - Fang's Theorem 3(1) fixes c_4.

   Start with (A2), which has at least five carriers on two nodes among nine stages.
2. If Script I's output is available, return to D2 as session 8 describes, adding Corollary 9C's condition π_8 ≥ π_7 + 2.

```json
{"session": 9, "item": "A", "verdict": "Session 8 re-derived (8E, 8A, algebra of 8C/8D); one missing hypothesis in 8C (c7 != 2 c3). New: dual filtration N_j = Ann(E_j) and a top lemma. Theorem 9B: at 12 stages with D(1), dim D_4 is 3, 4 or 5, and dim D_4 >= 4 forces a dead row in N_5 (a row killed by A, zero sum, on >= 3 stages sharing a node). Hence item A is empty in a stronger form: in the case M=0, z=2, W_3=0 with D(1) at least three weighted stages share a node with dependent rows of A; two-stage concentration (the 13-stage third-set shape) is impossible, including the b_1 = 1/25 sub-case. B and C reduced to three explicit configurations. In (alpha): n_6 = 1, branch (S) has E_7 = R^12 and pi_8 >= pi_7 + 2. Nothing run.",
 "status": {"A": "settled: empty (proof; rests on Fang Lemmas 6, 8, Theorem 3(1))", "B": "in progress: forced, reduced to configurations (A2), (A1-dead), (A1-live)", "C": "in progress: merged into B, no separate sub-case needed", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged except Corollary 9C; Script I pending", "E": "in progress: with D(1), dim D_4 = 3 or a dead row; rows with dim D_4 = 3 open", "F": "in progress: in (alpha) without D(1) Delta_1 is a dead row; otherwise open", "G": "open"},
 "next": "B", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 8: Theorem 8E, Theorem 8A, and the chain 8B → 8C → 8D.

- **Theorem 8E [CHECKED].**
  - Each elementary expression of degree k has interpretation const·t^k, and c^k is itself an expression of degree k. So E_j = P_j(c) + D_j, and the kernel of p ↦ p(c) + D_j is 𝒫_j. This is (a).
  - For p ∈ 𝒫_j: p(0) = 0 from stage 1, and b·(r(c)p(c)) = 0 = ∫ r p for deg r ≤ 8 − j. The rank count gives max(0, 2j − 9). This is (b).
  - Δ_r annihilates E_{8−r} for every r, by the same computation as Lemma 8, and b∘w annihilates E_j for w ∈ D_{8−j}. This is (c).
  - The 13-stage values π = 0, 1, 3, 5, 7 follow from the brief's dimensions.
  - Note: π_j counts polynomials, so a p vanishing at all nodes counts. The statements are unaffected.
- **Theorem 8A [CHECKED].** b∘q ∈ N_5 is nonzero at nodes u and 2u; Δ and cΔ lie in N_5. So n_5 ≥ 2 and dim D_5 ≤ 4 + π_5 ≤ 5.
- **Algebra of 8B–8D [CHECKED], downstream of the formula for x·g_i.**
  - (R6) at stages 3, 4, 5 gives f̃(u) = 2D(u)/u and f̃(2u) = −4D(2u)/u; stage 5 holds identically.
  - H(2u) = 0, H(0) = 5/126, H′(2u) = D′(2u) + D(2u)/(2u).
  - (tD)′(t) − D(0) = (5/63)·t·(63t³ − 112t² + 63t − 12), which gives (T6).
  - J and the identity t(t − 2u)J = Ψ: I expanded both sides and they agree. Ψ(2u) = 0.
  - Not re-derived: the general-row formula for x·g_i and the Λ values. They need session 7's row data, which I do not have.
- **[ERROR], minor: missing hypothesis in Theorem 8C.** The factorisation of H needs u, 2u, c_6, c_7 pairwise distinct.
  - c_6 ≠ c_7 is fine: otherwise rows 6 and 7 coincide, against Lemma 6.
  - c_7 ≠ 2u is not provided by Corollary 7B as quoted (it gives c_7 ∉ {0, u}). If c_7 = 2u, stage 7 gives H(2u) = 0, which holds anyway, and (T6) is not forced.
  - So (T6), Theorem 8D and Corollary 8G hold under the extra hypothesis c_7 ≠ 2u. The case c_7 = 2u (a third stage at the twin node, with q_7 = 0) is an open sub-branch of (α).

## 3. Work

Standing assumptions: 12 stages, explicit, order 9. From Fang I use Lemma 6, Lemma 8, and, where stated, Theorem 1 (strict growth) and Theorem 3(1).

Two facts of Lemma 6 have one-line proofs, recorded so that Theorem 9B does not depend on the paper for them **[PROOF]**:
- If rows i < m of A coincide, the two stages compute the same value. Delete stage m, add column m of A to column i and b_m to b_i. The result is an explicit 11-stage method with the same numerical solution, against Butcher's bound.
- If b_12 = 0, stage 12 is unused, with the same contradiction.

### 3.1 Lemma 9.1 (dual filtration) [PROOF]

Let ρ ∈ N_{j+k}, y ∈ E_k, v ∈ E_j.
- (ρ∘y)·v = ρ·(y∘v), and y∘v ∈ E_{j+k}. So ρ∘y ∈ N_j. With y = c this is ρC ∈ N_{j+k−1}.
- For ρ ∈ N_{j+1}: (ρA)·v = ρ·(Av), and Av ∈ E_{j+1}. So ρA ∈ N_j.
- Known members: Δ_r c^m ∈ N_j for r + m ≤ 8 − j, and b∘D_{8−j} ⊂ N_j (session 8).

### 3.2 Lemma 9.2 (top lemma) [PROOF]

(i) Let ρ ≠ 0 and m = top(ρ). Since (ρA)_j = Σ_{k>j} ρ_k a_kj, we get (ρA)_j = 0 for j ≥ m.

(ii) Let ρ be a dead row. ρ·1 = 0 excludes a single carrier. With two carriers ρ = δ(e_i − e_m), and ρA = 0 says rows i and m of A coincide: impossible. So ρ has at least three carriers i_1 < … < i_k at one node, and Σ ρ_i·row_i(A) = 0.

(iii) Let N_{j+1} = N_j = N ≠ 0. By 9.1, NC ⊂ N and NA ⊂ N. Choose ρ ∈ N nonzero with the smallest top m. Then ρA ∈ N has a smaller top, so ρA = 0. Also ρ(C − c_m) ∈ N has a smaller top, so it is zero and ρ sits on the node value c_m. ρ·1 = 0 because N ⊂ N_0. So ρ is dead.

### 3.3 Lemma 9.3 (the row κ_4) [PROOF]

Let K be the polynomial of degree at most 4 with ∫_0^1 K r = r(0) for all deg r ≤ 4.
- t·K is orthogonal to all cubics, so K = k·D by the Radau fact.
- ∫_0^1 D = 1/5 − 5/9 + 5/9 − 5/21 + 5/126 = 1/630, so k = 630. Hence K(0) = 25 and K(1) = 630/126 = 5.
- For v ∈ E_4 with interpretation p: κ_4·v = b·(K(c)∘v) − v_1 = ∫ K p − p(0) = 0. So κ_4 ∈ N_4.

Under D(1): Δ_{1,12} = −b_12(1 − c_12) = 0 and b_12 ≠ 0, so c_12 = 1. Then
- κ_{4,12} = 5·b_12 ≠ 0;
- every Δ_r vanishes at stage 12;
- every row ρA vanishes at stage 12 (column 12 of A is zero).

Put N_4^0 = {ρ ∈ N_4 : ρ_12 = 0}. Its dimension is n_4 − 1 = 6 − dim D_4, using π_4 = 0.

### 3.4 Theorem 9B [PROOF]

**Statement.** Assume D(1). Then dim D_4 ≤ 5. If dim D_4 = 5, Δ_2 is a dead row. If dim D_4 = 4, one of (A2), (A1-dead), (A1-live) of the STATE holds. In every case with dim D_4 ≥ 4 there is a dead row in N_5 that vanishes at stage 12.

**Proof.** Δ_2 ≠ 0 by Lemma 8, and Δ_2 ∈ N_6. The rows Δ_2, cΔ_2, c²Δ_2 lie in N_4^0.

*dim D_4 ≥ 6* gives N_4^0 = 0, impossible.

*dim D_4 = 5.* N_4^0 = span(Δ_2). cΔ_2 is a multiple of Δ_2, so Δ_2 sits on one node value. Δ_2A ∈ N_5 ⊂ N_4 vanishes at stage 12, so it is a multiple of Δ_2; by 9.2(i) it is zero. Δ_2·1 = 0. So Δ_2 is dead.

*dim D_4 = 4.* N_4^0 is 2-dimensional. The three rows c^mΔ_2 are dependent, so Δ_2 sits on at most two node values. Δ_2 annihilates 1 and c, so its sum over each node value is zero.

**Two node values γ′ ≠ γ″.** Let Δ′, Δ″ be the parts of Δ_2 on them, with tops m′ > m″ (the tops differ because the nodes differ).
- span(Δ_2, cΔ_2) = span(Δ′, Δ″) ⊂ N_5, and N_4^0 = span(Δ′, Δ″).
- Δ″A ∈ N_4 vanishes at stage 12, so Δ″A = αΔ′ + βΔ″. Its entries at m′ and at m″ vanish by 9.2(i). Entry m′ gives α = 0, then entry m″ gives β = 0. So Δ″A = 0 and Δ″ is dead, with at least 3 carriers.
- Likewise Δ′A = αΔ′ + βΔ″, and entry m′ gives α = 0. So Δ′A = βΔ″.
- Δ′ has zero sum, so at least 2 carriers. If it has exactly two, β ≠ 0, otherwise two rows coincide.

**One node value.** If Δ_2A = 0, Δ_2 is dead: (A1-dead). Otherwise put r = Δ_2A.
- r ∈ N_5, r_12 = 0, and top(r) < m = top(Δ_2). So N_4^0 = span(Δ_2, r).
- rA ∈ N_4 vanishes at stage 12, so rA = aΔ_2 + b·r. Entry m gives a = 0. Then top(rA) < top(r) gives b = 0. So rA = 0.
- rC ∈ N_4 and (rC)_12 = 0, so rC = a′Δ_2 + b′r. Entry m gives a′ = 0. So r sits on the node value b′.
- r·1 = 0. So r is dead, with at least 3 carriers, all of index below m: (A1-live). ∎

**Addendum [PROOF, given Fang's Theorem 1].** Strict growth gives dim D_5 ≥ 5 when dim D_4 = 4. So dim E_5 ≥ 5 + 6 − 1 = 10 and n_5 ≤ 2. In (A2) and (A1-live), N_5 contains two independent rows, so n_5 = 2 = 6 − dim D_5 + π_5. Hence π_5 = 1 and dim D_5 = 5: c·D(c) is a defect of degree 5, and N_5 = N_4^0 is invariant under C and A.

**Consequences in all three configurations [PROOF].** Δ_3, cΔ_3 and Δ_4 lie in N_4^0. So D(2), D(3), D(4) hold at every stage outside the carriers of the two spanning rows.

### 3.5 Corollary 9B′: items A, B, C [PROOF, given Fang's Theorem 3(1)]

**Setting.** D(1), M = 0, b_2 = b_3 = 0 the only zero weights, W_3 = 0.

**dim D_4 = 4.** Defects vanish at stage 1 and D_3 vanishes on weighted stages, so D_3 ⊂ span(e_2, e_3). Strict growth gives dim D_3 ≥ 2, so D_3 = span(e_2, e_3). Then dim D_4 = 2 + dim W_4 = 4 by Fang's Theorem 3(1).

Independently of that theorem, 3.4 gives dim D_4 ≤ 5, and the value 5 is impossible here: b∘D_4 ⊂ N_4 would be 3-dimensional inside a 2-dimensional space. So only the lower bound dim W_4 ≥ 2 is taken from Fang.

**Carriers are weighted.** e_2, e_3 ∈ E_3, so every row of N_3 vanishes at stages 2 and 3. Rows of N_4^0 vanish at stage 12. So the dead row of Theorem 9B is carried by at least three stages among {1, 4, …, 11}, all weighted.

**Item A.** The note's claim holds in a stronger form. If every node value carrying Δ_2 had exactly two carriers, (A2) is excluded (Δ″ needs three) and so is (A1-dead). In (A1-live) the pair i < m carrying Δ_2 has row_i − row_m = r/δ, a dead row on three further stages of index below m sharing a node. So in every sub-case three weighted stages share a node. If each repeated weighted node carries exactly two stages, the case is empty.

**Section 6's description of W_4.** In (A2), N_4 = span(Δ′, Δ″, κ_4), and b∘D_4 is a 2-dimensional subspace of it. For w ∈ D_4 write b∘w = α′Δ′ + α″Δ″ + kκ_4.
- On a weighted stage i ≠ 1: w_i = (α′Δ′_i + α″Δ″_i)/b_i + 630k·D(c_i).
- At stage 1: 0 = α′Δ′_1 + α″Δ″_1 + k(25b_1 − 1).

So W_4 is a plane in span(η′, η″, D(c)), and k ≠ 0 with stage 1 not a carrier forces b_1 = 1/25. The dead-row conclusion does not depend on which plane.

**Remaining for B.** Exclude, or realise, a dead row. The tools are listed in the STATE.

### 3.6 Corollary 9C: configuration (α) [PROOF, given Theorem 8A]

Assume (α) with q on at least three node values. By 8A, n_5 = 2, π_5 = 1, dim D_5 = 5.

- **n_6 = 1.** n_6 ≥ 1 by Lemma 8. If n_6 = 2 then N_6 = N_5 is invariant under C and contains b∘q. Then b∘q, c·b∘q, c²·b∘q would be three independent rows in a 2-dimensional space. So N_6 = span(Δ), with Δ the first nonzero of Δ_1, Δ_2, and dim D_6 = 4 + π_6. Strict growth gives dim D_6 ≥ 6, so π_6 ∈ {2, 3}.
- **Branch (S)** (D(1), Δ_2 on at least two node values). If Δ_2 ∈ N_7 then cΔ_2 ∈ N_6 = span(Δ_2), a contradiction. So N_7 = 0 and E_7 = R^12. Then dim D_7 = 4 + π_7 and dim D_8 = 3 + π_8. Strict growth gives π_7 ≥ π_6 + 1 ≥ 3 and π_8 ≥ π_7 + 2 ≥ 5. The polynomials t^k·tD(t), k ≤ 3, account for only four dimensions of 𝒫_8. So a fifth polynomial defect of degree at most 8 exists; it has the form t·h with ∫ t·h = 0. This is a new necessary condition in (S).
- **Branch (C)** (Δ_2 on one node value). If N_7 ≠ 0 then N_7 = N_6 and Δ_2A ∈ span(Δ_2), so Δ_2A = 0 and Δ_2 is dead.
- **Without D(1).** Δ_1 ∈ N_7 ⊂ N_6 = span(Δ_1). So N_7 = N_6, and by 9.2(iii) Δ_1 is a dead row: one node value, Δ_1A = 0, at least three carriers. Δ_2 is a multiple of Δ_1.

### 3.7 Proposition 9D: universal bounds [PROOF, given Fang's Theorem 1 and Lemma 8]

For any 12-stage method of order 9, n_j = 11 − j − dim D_j + π_j ≥ 0, and n_6 ≥ 1 because Δ_1 or Δ_2 is a nonzero row of N_6. Strict growth gives dim D_j ≥ j − 1. Hence:
- dim D_6 ≤ 4 + π_6 ≤ 7, dim D_7 ≤ 4 + π_7 ≤ 9, dim D_8 ≤ 3 + π_8 ≤ 10, without D(1). The squeeze needed D(1) for these.
- π_6 ≥ 1, π_7 ≥ 2, π_8 ≥ 4.

At 13 stages the same count forces no polynomial defect at level 6, although the known sets have the maximum.

**A limit of the method [SKETCH].** One would like n_5 > n_6 in general, which would give dim D_5 ≤ 5 in every case. This does not follow formally: E_5 = E_6 does not force E_6 = E_7, because products of two A-rooted factors of degree 3 first appear at degree 6. What 9.2(iii) gives is: dim D_5 ≤ 5 unless N_5 = N_6 contains a dead row. In that exceptional case b∘D_3, cΔ_2 and Δ_3 all lie in N_6, which has dimension at most 3.

### 3.8 Sanity at 13 stages [CHECKED against the brief's data]

- n_4..n_8 = 4, 2, 1, 0, 0. There is no stall while N_j ≠ 0, so 9.2(iii) makes no claim.
- Theorem 9B's proof needs dim N_4^0 = 2. At 13 stages with dim D_4 = 4 it is 3; the note's L_4 is exactly this space. In the third set Δ_2 = δ(e_11 − e_12) and Δ_2A = δ(row_11 − row_12) ≠ 0. This is the (A1-live) shape, but the closing step "rA ∈ span(Δ_2, r)" is unavailable because Δ_3 supplies a third direction. No known family is excluded.

## 4. Computations to run

### Script J: constants of Lemma 9.3, and the dual profile of a stored tableau (calibration)

Purpose:
- Part 1 checks K = 630·D, K(0) = 25, K(1) = 5 exactly.
- Part 2 is a generic routine. For a tableau given as a JSON file with keys "A", "b", "c" it prints dim E_j, dim D_j, π_j, n_j, the dimension of the rows of N_4 that vanish at the last stage, and the dimension of {ρ ∈ N_5 : ρA = 0}. Run it on each stored 13-stage set. With no argument it runs a smoke test on classical RK4.

```python
import sys, json
import numpy as np
import sympy as sp

# ---------- Part 1: exact constants ----------
t = sp.Symbol('t')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
print('int D =', sp.integrate(D, (t, 0, 1)))
print('reproducing residuals (expect five zeros):',
      [sp.integrate(K*t**k, (t, 0, 1)) - (1 if k == 0 else 0) for k in range(5)])
print('K(0), K(1) =', K.subs(t, 0), K.subs(t, 1))

# ---------- Part 2: dual profile ----------
def rank(M, tol=1e-9):
    if M.size == 0:
        return 0
    sv = np.linalg.svd(M, compute_uv=False)
    return int((sv > tol*max(sv[0], 1e-300)).sum())

def profile(A, b, c, jmax=8, tol=1e-9):
    A = np.array(A, float); b = np.array(b, float); c = np.array(c, float)
    s = len(b)
    # G[k]: elementary expressions of degree k as (vector, coef), interpretation = coef*t^k
    G = [[(np.ones(s), 1.0)]]
    for k in range(1, jmax + 1):
        cur = []
        for a in range(1, k + 1):
            for (v, cv) in G[a - 1]:
                Av, cA = A @ v, cv/a
                for (w, cw) in G[k - a]:
                    cur.append((Av*w, cA*cw))
        G.append(cur)
    E, Dm, N5 = [], [], None
    for j in range(jmax + 1):
        E += [v for (v, cv) in G[j]]
        Dm += [v - cv*c**j for (v, cv) in G[j]]
        ME, MD = np.array(E).T, np.array(Dm).T
        dE, dD = rank(ME, tol), rank(MD, tol)
        U = np.linalg.svd(ME)[0]
        N = U[:, dE:].T                      # rows spanning N_j
        line = 'j=%d  dimE=%d  dimD=%d  pi=%d  n=%d' % (j, dE, dD, dD + j + 1 - dE, s - dE)
        if j == 4 and N.shape[0] > 0:
            line += '  | rows of N_4 vanishing at last stage: %d' % (N.shape[0] - rank(N[:, -1:], tol))
        if j == 5 and N.shape[0] > 0:
            line += '  | rows of N_5 killed by A: %d' % (N.shape[0] - rank(N @ A, tol))
        print(line)

if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    profile(d['A'], d['b'], d['c'])
else:
    A4 = [[0, 0, 0, 0], [.5, 0, 0, 0], [0, .5, 0, 0], [0, 0, 1, 0]]
    profile(A4, [1/6, 1/3, 1/3, 1/6], [0, .5, .5, 1], jmax=3)
```

**Confirms.**
- Part 1 prints 1/630, five zeros, and 25, 5.
- Part 2 on every known 13-stage set should print dimE = 9, 11, 12, 13, 13; π = 0, 1, 3, 5, 7; n = 4, 2, 1, 0, 0 for j = 4..8, and 3 rows of N_4 vanishing at the last stage. All of this follows from the brief's data and Lemma 9.3.

**Refutes.**
- Any other value in Part 1 invalidates Lemma 9.3, and with it the stage-12 separation used throughout Theorem 9B.
- At 13 stages, a count of rows of N_4 vanishing at the last stage different from n_4 − 1 would contradict Lemma 9.3.

**Informative.** The count "rows of N_5 killed by A" at 13 stages shows whether dead-type rows occur in the known families. If it is 0 everywhere, a dead row is a structure no known method has, which is the heuristic reason to expect item B to be empty.

**Still pending:** Script I of session 8. Its Part B decides whether generic (S1) has any admissible u. Read its output with the extra hypothesis c_7 ≠ 2u from section 2.


---

<!-- session 10, 2026-12-09 12:45, 12 min -->

## 1. STATE

**Headline.** Item B (the case M = 0, z = 2, W_3 = 0 with D(1)) is not closed, but it is now much more rigid. In configurations (A2) and (A1-live) of Theorem 9B the dual filtration stalls for three levels, N_5 = N_6 = N_7. In the generic branch the dead row has exactly three carriers and stage 11 is the top carrier of Δ_2. Nothing was run.

**Notation carried over.**
- N_j = Ann(E_j), n_j = dim N_j = 11 − j − dim D_j + π_j at 12 stages (Theorem 8E); π_j counts polynomials p of degree ≤ j with p(c) ∈ D_j.
- κ_4 = b∘K(c) − e_1 ∈ N_4 with K = 630·D, K(0) = 25, K(1) = 5.
- N_4^0 is the set of rows of N_4 that vanish at stage 12.
- A dead row is a nonzero row ρ with ρA = 0, ρ·1 = 0, carried by stages sharing one node; it has at least 3 carriers.
- J is the set of weighted stages.

**Established before this session (each re-derived at least once by a later session).**
- Session 3, Theorem D [PROOF]: M = 0, z = 1 with distinct weighted nodes is empty.
- Sessions 4–8 [PROOF, scripts never run]: the row M = 0, z = 1 with dim D_4 = 3 reduces to configuration (α): c_4 = c_5 = 2c_3, Aq = (c_3 − c)q, dim D_5 = 5, c·D(c) ∈ D_5. It has branches (S) and (C), and the relation (T6) holds under the extra hypothesis c_7 ≠ 2c_3. Script I is pending.
- Session 8, Theorem 8E [PROOF].
- Session 9 [PROOF]: Lemmas 9.1–9.3, Theorem 9B, Corollaries 9B′ and 9C, Proposition 9D. In particular, with D(1): dim D_4 ∈ {3, 4, 5}, and dim D_4 = 4 gives (A2), (A1-dead) or (A1-live).

**Established this session.** The setting is 12 stages, order 9, D(1), M = 0, b_2 = b_3 = 0 the only zero weights, W_3 = 0. "(T)" means (A2) or (A1-live); then N_5 = N_4^0 = span(ρ_1, ρ_2), where
- ρ_1 is dead (Δ″ in (A2), r = Δ_2A in (A1-live)), on node γ_1 with carriers C_1;
- ρ_2 (Δ′ resp. Δ_2) is on node γ_2 with carriers C_2, ρ_2A = βρ_1, and top(ρ_2) = top(Δ_2).

Results:
- **Lemma 10.0 [PROOF].** W_4 = span(d_4, q_3) on J, with d_4 = Ac³ − c⁴/4 and q_3 = Ae_3; on J, q_2 = θq_3. So dim W_4 ≤ 2 without Fang; only dim W_4 ≥ 2 is taken from Fang's Theorem 3(1).
- **Lemma 10.1 (lifting) [PROOF].** Let ρ be a row with zero sum, carried by stages sharing a node on which D_k vanishes. If ρA ∈ N_{j−1} and j ≤ 2k + 1, then ρ ∈ N_j. Here k = 3, so every dead row on weighted stages lies in N_7.
- **Theorem 10A (saturation) [PROOF, given Fang's Theorem 1 and Theorem 3(1)].** In (T):
  - N_5 = N_6 = N_7 and E_5 = E_6 = E_7 = Ann(ρ_1, ρ_2), of dimension 10.
  - dim D_5, D_6, D_7 = 5, 6, 7 and π_5, π_6, π_7 = 1, 3, 5 (all maximal).
  - The space 𝒬 of polynomials p of degree ≤ 7 with p(c) ∈ D_4 has dimension ≥ 2.
  - In (A1-dead): Δ_2 ∈ N_7, so dim D_7 ≤ 8.
- **Dichotomy [PROOF].** In (T), exactly one of:
  - **(i)** c·D(c) ∉ D_4. Then E_5 = P_5(c) ⊕ D_4, D_7 = D_4 + (polynomial defects), and 𝒬 = span(p_6, p_7) with p_6, p_7 monic of degree 6 and 7.
  - **(ii) "Radau-locked"**: c·D(c) ∈ D_4. Then every non-carrier weighted stage other than stage 1 has its node in {1} ∪ {roots of D}, and Σ b_i c_i⁵ D(c_i) = 0.
- **Proposition 10B (geometry of branch (i)) [PROOF].**
  - (a) top(Δ_2) = 11, c_11 = γ_2 ≠ 1, Δ_{r,11} = b_11[(1 − γ_2) − (1 − γ_2^r)/r]. Stage 12 is the only stage above the carriers.
  - (b) Non-carrier weighted stages other than stage 1 have pairwise distinct nodes.
  - (c) If γ_1 ≠ γ_2 and stage 1 is not a carrier: |C_1| = 3 exactly, |C_2| ∈ {2, 3}, Σ_{C_1} ρ_{1,i}²/b_i = 0, ρ_1/b is not constant on C_1 (so the weights on C_1 have mixed signs), and the same sum vanishes on C_2 when |C_2| = 3. If γ_1 = γ_2: |C_1 ∪ C_2| ≤ 5. If stage 1 ∈ C_1: |C_1| ≤ 4.
  - (d) The number of distinct weighted nodes is 6, 7 or 8. If it is 6, the node polynomial of the weighted nodes is orthogonal to 1, t, t² on [0, 1].
  - (e) On every non-carrier weighted stage i ≠ 1: a_{i3} = 630·k·D(c_i) and a_{i2} = θ·a_{i3}, with one constant k.
- **Remark 10C [PROOF]** (12 stages, D(1), dim D_4 = 4, any row of the case table). There is a nonzero φ_0 = x_1 t + x_2 t² + x_3 t³ with b φ_0(C) A = b∘Φ_0(c) at every stage, Φ_0(t) = ∫_t^1 φ_0. This is a generalised D-condition. In (T)(i) it gives ∫_{γ_2}^1 (φ_0(1) − φ_0(t)) dt = 0.

**Where 12 stages is used.** Only through dim N_4^0 = 2, which gives n_5 = 2 in (T). Lifting then forces n_7 = 2, which is the largest value strict growth allows. At 13 stages n_7 = 0 and Lemma 10.1 says only that a two-stage Δ_2 at level 6 has Δ_2A at level exactly 5. That matches the third set and the c6 = c12 set ("agree up to degree 6").

**Agenda status.**
- A: settled, empty (session 9).
- B, C: in progress. Reduced to (T)(i) with the rigid geometry above, (T)(ii) Radau-locked, and (A1-dead) with Δ_2 ∈ N_7. None closed.
- D: settled. D2: in progress, unchanged, Script I pending.
- E: in progress. Lemma 10.1 and Remark 10C are general tools; the rows with dim D_4 = 3 are open.
- F: in progress, as session 9 left it. G: open. Branch (T)(i) now has a concrete ansatz (section 3.6).

**Where the next session should start.** Take (T)(i) in its minimal shape: γ_1 ≠ γ_2, C_1 = {i_1 < i_2 < i_3}, C_2 = {i_4, 11} or three stages, stage 1 not a carrier.
1. Decide where stage 4 sits. q_3(4) = a_43 ≠ 0, so stage 4 is a carrier or k·D(c_4) ≠ 0. Use Fang's fixed c_4 and rows 4, 5 explicitly (stage order 3 plus (e)).
2. Use the level-8 conditions b·(w∘w′) = 0 on W_4 = span(q_3, d_4) with the closed form of 3.4, and ρ_1·(w∘w′) (whether ρ_1 ∈ N_8).
3. Use D(1) columnwise from the top: column 11 is known, then column 10, with Δ_3, Δ_4 ∈ span(ρ_1, ρ_2).
4. Then (ii) and (A1-dead).

```json
{"session": 10, "item": "B", "verdict": "Session 9 re-derived (9.1-9.3, 9B, addendum, 9B'), no error. New in the case M=0, z=2, W_3=0 with D(1): lifting lemma (a zero-sum single-node row on weighted stages with rho A in N_{j-1} lies in N_j for j<=7), so dead rows lie in N_7; in (A2)/(A1-live) N_5=N_6=N_7, E_5=E_7 has dimension 10, dim D_5..D_7 = 5,6,7 with pi = 1,3,5 maximal. Dichotomy: (i) c D(c) not in D_4, then E_5 = P_5(c)+D_4, top carrier of Delta_2 is stage 11, non-carrier weighted nodes distinct, the dead row has exactly three carriers with sum rho^2/b = 0, 6-8 distinct weighted nodes; or (ii) Radau-locked. Item B not closed; one calibration script given, not run.",
 "status": {"A": "settled: empty (proof; rests on Fang Lemmas 6, 8, Theorem 3(1))", "B": "in progress: reduced to (T)(i) rigid 3-carrier geometry, (T)(ii) Radau-locked, (A1-dead) with Delta_2 in N_7", "C": "in progress: merged into B", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged; Script I pending", "E": "in progress: with D(1), dim D_4 = 3 or a dead row; generalised D(phi_0) condition when dim D_4 = 4; rows with dim D_4 = 3 open", "F": "in progress: unchanged", "G": "open: ansatz for (T)(i) stated"},
 "next": "B", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 9: Lemmas 9.1–9.3, Theorem 9B with its addendum, Corollary 9B′.

- **Lemma 9.1 [CHECKED].** (ρ∘y)·v = ρ·(y∘v) and (ρA)·v = ρ·(Av), with degrees adding.
- **Lemma 9.2 [CHECKED].**
  - (ρA)_j = Σ_{k>j} ρ_k a_kj vanishes for j ≥ top(ρ).
  - Two carriers would give two equal rows of A.
  - In (iii), the minimal-top element ρ has ρA = 0 and ρ(C − c_m) = 0, and ρ·1 = 0 since N ⊂ N_0.
- **Lemma 9.3 [CHECKED].**
  - ∫D = 1/5 − 5/9 + 5/9 − 5/21 + 5/126 = 1/630 and D(1) = (126 − 280 + 210 − 60 + 5)/126 = 1/126, so K(1) = 5.
  - κ_4 kills P_4(c) by quadrature (degree ≤ 8). It kills D_4 because K(c)∘w is a defect of degree ≤ 8 and w_1 = 0.
  - dim N_4^0 = 6 − dim D_4 uses π_4 = 0, which holds.
- **Theorem 9B [CHECKED].** I repeated the entry-by-entry argument at the tops m′ and m″ in the two-node case, and the one-node case (rA = aΔ_2 + b·r, entry m gives a = 0, nilpotency gives b = 0; rC likewise). No gap.
- **Addendum [CHECKED].** n_5 ≤ 2 from strict growth, hence n_5 = 2, π_5 = 1, dim D_5 = 5 in (A2) and (A1-live).
- **Corollary 9B′ [CHECKED].** D_3 = span(e_2, e_3), so rows of N_3 vanish at stages 2 and 3 and the carriers are weighted. The item-A argument holds in each configuration.
- **A caution, not an error.** "c·D(c) ∈ D_5" (that is, π_5 = 1) does not say c·D(c) ∉ D_4. Membership in D_4 would need the degree-9 identity Σ b_i c_i⁵ D(c_i) = 0, which order 9 neither gives nor forbids. This is the dichotomy (i)/(ii) of this session; session 9 did not need it.
- **Not re-derived:** Corollary 9C (it needs session-7 data). Proposition 9D's arithmetic was re-done and is correct.

## 3. Work

Setting throughout: 12 stages, order 9, D(1), M = 0, b_2 = b_3 = 0 and no other zero weight, W_3 = 0. From session 9: D_3 = span(e_2, e_3), dim D_4 = 4, N_4 = N_4^0 ⊕ span(κ_4), and c_12 = 1.

### 3.1 Lemma 10.0 [PROOF]

*Statement.* W_4 = span(d_4, q_3) restricted to J, and q_2 = θq_3 on J with θ = −τ_3/τ_2.

*Proof.*
- An elementary expression of degree 4 is a product of A-rooted factors. A factor of degree ≤ 3 equals its polynomial interpretation on J, since D_3 vanishes on J. So products of two or more factors are polynomial on J.
- A single factor is Av with v of degree 3, and v = λc³ + x e_2 + y e_3. Hence Av = λAc³ + x q_2 + y q_3, and W_4 = span(d_4, q_2, q_3) on J.
- Aτ ∈ D_3 vanishes on J, so τ_2 q_2 + τ_3 q_3 = 0 on J, with τ_2 = −c_2²/2 ≠ 0 (Lemma 6). ∎

*Remark.* q_3(4) = a_43 ≠ 0. If a_43 = 0, then a_42τ_2 = 0 gives a_42 = 0, stage order 1–2 gives c_4 = 0, and row 4 equals row 1.

### 3.2 Lemma 10.1 (lifting) [PROOF]

*Statement.* Let ρ be a row with ρ·1 = 0 whose carriers share a node γ, and suppose every element of D_k vanishes on the carriers. If ρA ∈ N_{j−1} with j ≤ 2k + 1, then ρ ∈ N_j.

*Proof.*
- E_j is spanned by products Π(Av_i) of A-rooted factors with total degree ≤ j, the empty product being 1.
- A factor of degree d ≤ k equals λc^d on the carriers, a constant λγ^d. At stage 1 both sides are 0.
- Since j ≤ 2k + 1, at most one factor has degree above k.
- If there is none, ρ·(product) = const·ρ·1 = 0.
- If there is one, Av with deg v ≤ j − 1, then ρ·(product) = const·(ρA)·v = 0. ∎

*Use here.* k = 3 and the carriers are weighted stages. A dead row on weighted stages lies in N_7. More precisely it kills every A-rooted expression of any degree, so it lies in N_8 exactly when ρ·(w∘w′) = 0 for all w, w′ ∈ D_4.

*Sanity at 13 stages.* In the third set, ε = e_11 − e_12 is proportional to Δ_2 ∈ N_6, and n_7 = 0. The lemma then forces εA = row_11 − row_12 to lie in N_5 but not in N_6. This is the brief's "agree up to degree 6, differ from 7 on". Script K tests it.

### 3.3 Theorem 10A (saturation) [PROOF, given Fang's Theorems 1 and 3(1)]

*Statement.* In (T): N_5 = N_6 = N_7 = span(ρ_1, ρ_2); E_5 = E_6 = E_7 = Ann(ρ_1, ρ_2); dim D_j = j and π_j = 2j − 9 for j = 5, 6, 7; dim 𝒬 ≥ 2.

*Proof.*
- ρ_1 is dead on weighted carriers, so ρ_1 ∈ N_7 by Lemma 10.1.
- ρ_2 has zero sum on one node of weighted stages (session 9), and ρ_2A = βρ_1 ∈ N_7 ⊂ N_6. So ρ_2 ∈ N_7 by Lemma 10.1 with j = 7.
- Hence N_7 ⊇ span(ρ_1, ρ_2) = N_5 ⊇ N_6 ⊇ N_7, and all three are equal.
- n_j = 2 means dim D_j = 9 − j + π_j. Strict growth from dim D_4 = 4 gives dim D_j ≥ j, so π_j ≥ 2j − 9. That is the maximum (Theorem 8E(b)), so π_j = 2j − 9 and dim D_j = j.
- The linear map 𝒫_7 → D_7/D_4, p ↦ p(c) + D_4, goes from dimension 5 to dimension 3, and its kernel is 𝒬. ∎

*(A1-dead).* Δ_2 is dead on weighted carriers, so Δ_2 ∈ N_7 and n_7 ≥ 1. Then dim D_7 ≤ 3 + π_7 ≤ 8 and dim D_6 ≤ 7. [PROOF]

**Dichotomy [PROOF].** Let w ∈ D_4. Then b∘w ∈ N_4 = span(ρ_1, ρ_2, κ_4), so on J

  w = (α_1ρ_1 + α_2ρ_2)/b + 630k·D(c) − (k/b_1)e_1,  with w_1 = 0.  (★)

The triple (α_1, α_2, k) ranges over a plane Π ≅ W_4.

*(i) c·D(c) ∉ D_4.*
- D_5 = D_4 ⊕ span(c·D(c)) because π_5 = 1 and dim D_5 = 5. So E_5 = P_5(c) + D_5 = P_5(c) + D_4. This sum has dimension 10 = 6 + 4, so it is direct.
- 𝒬 ∩ P_5 = 0. If p ∈ 𝒬 has degree ≤ 5, then p(0) = 0 and ∫p·t^m = 0 for m ≤ 3, so p is a multiple of tD. Hence dim 𝒬 ≤ 2, and with Theorem 10A dim 𝒬 = 2.
- The level-6 map 𝒫_6 → D_6/D_4 (dimensions 3 → 2) has a kernel. So 𝒬 has a monic element p_6 of degree 6 and a monic element p_7 of degree 7.
- D_7 = D_4 + 𝒫_7(c): every defect of degree ≤ 7 is a degree-4 defect plus a polynomial in c.

*(ii) c·D(c) ∈ D_4.*
- Apply (★) to w = c·D(c). Stage 12 gives D(1) = 630k·D(1), so k = 1/630.
- At a non-carrier weighted stage i ≠ 1 this gives (c_i − 1)·D(c_i) = 0.
- c⁴∘w is a defect of degree 8, so Σ b_i c_i⁵ D(c_i) = 0.
- At a carrier group on its own node γ, not containing stage 1: (γ − 1)D(γ) = α·ρ_i/b_i on the group. So either (γ − 1)D(γ) = 0, or ρ ∝ b on the group and the group has total weight zero.

I could not exclude (ii). A six-node rule on {0, 1} ∪ {roots of D} is exact to degree 8, because t(t − 1)D(t) is orthogonal to quadratics. So quadrature alone does not kill it.

### 3.4 Proposition 10B: geometry of branch (i) [PROOF]

Assume (T)(i). The facts used are E_5 = P_5(c) ⊕ D_4 = Ann(ρ_1, ρ_2) and (★).

**(a) Stage 11 is the top carrier.**
- Let m = top(Δ_2) = top(ρ_2), the largest top in N_5.
- Claim: every stage j > m has c_j = 1. Induct downward from j = 12. If the stages above j all have node 1, then with D(1),
  Δ_{2,j} = Σ_{i>j} b_i a_ij − b_j(1 − c_j²)/2 = b_j(1 − c_j) − b_j(1 − c_j²)/2 = b_j(1 − c_j)²/2.
  Since b_j ≠ 0 and Δ_{2,j} = 0, c_j = 1.
- Suppose m ≤ 10. Then stages 11 and 12 are non-carriers at node 1. The row ε = e_11 − e_12 kills P(c), e_2, e_3, and by (★) every w ∈ D_4, since w_11 = 630k·D(1) = w_12. So ε ∈ Ann(E_5) = N_5 = N_4^0, but ε_12 ≠ 0. Contradiction.
- So m = 11. The same computation with only stage 12 above gives Δ_{r,11} = b_11[(1 − γ_2) − (1 − γ_2^r)/r], and for r = 2 this is b_11(1 − γ_2)²/2 ≠ 0, so γ_2 ≠ 1.
- Consequently Δ_3 − (2(2 + γ_2)/3)·Δ_2 and Δ_4 − ((3 + 2γ_2 + γ_2²)/2)·Δ_2 are multiples of ρ_1.

**(b) Distinct non-carrier nodes.** Let i ≠ j be non-carrier weighted stages other than stage 1 with c_i = c_j. Then e_i − e_j kills P(c), e_2, e_3 and, by (★), D_4. So it lies in N_5 = span(ρ_1, ρ_2), which is impossible for non-carriers.

**(c) Carrier counts.**
- Let γ_1 ≠ γ_2 and 1 ∉ C_1. Take u supported on C_1 with ρ_1·u = 0. Then ρ_2·u = 0 as well, so u ∈ E_5 and u = p(c) + d with d ∈ D_4.
- By (★), on C_1: u_i = (p + 630kD)(γ_1) + α_1ρ_{1,i}/b_i.
- So the (|C_1| − 1)-dimensional space Ann(ρ_1) ∩ R^{C_1} lies in span(1, ρ_1/b), and |C_1| ≤ 3. With Lemma 9.2(ii), |C_1| = 3.
- Then span(1, ρ_1/b) = Ann(ρ_1) on C_1. So ρ_1/b is not constant, and ρ_1·(ρ_1/b) = Σ_{C_1} ρ_{1,i}²/b_i = 0. The three weights on C_1 therefore do not share a sign.
- The same argument on C_2 (if 1 ∉ C_2) gives |C_2| ≤ 3, with Σ_{C_2} ρ_{2,i}²/b_i = 0 when |C_2| = 3.
- If γ_1 = γ_2, Ann(ρ_1, ρ_2) on C = C_1 ∪ C_2 lies in span(1, ρ_1/b, ρ_2/b), so |C| ≤ 5.
- If stage 1 ∈ C_1, the vector e_1 of (★) adds one dimension, so |C_1| ≤ 4.

*Consequence.* In the main sub-case the dead row is one relation among exactly three rows of A: row_{i_3} = λ·row_{i_1} + (1 − λ)·row_{i_2} with c_{i_1} = c_{i_2} = c_{i_3}. If |C_2| = 2, then ρ_2 = δ(e_{i_4} − e_11) and row_{i_4} − row_11 = (β/δ)ρ_1 with β ≠ 0. So rows i_4 and 11 differ only in the three columns of C_1.

**(d) Number of weighted nodes.**
- Let m_J be the number of distinct weighted nodes. E_5 restricted to J equals Pol + W_4, where Pol is the space of functions of the node, and it has dimension 8. With dim W_4 = 2 this gives m_J ≥ 6. Three stages share a node, so m_J ≤ 8.
- If m_J = 6, the weighted node polynomial ω_J (monic, degree 6, ω_J(0) = 0) vanishes on J, so ω_J(c) ∈ span(e_2, e_3) ⊂ D_4 and ω_J ∈ 𝒬. Hence ω_J = p_6 and ∫ω_J t^m = 0 for m ≤ 2.

**(e) Column 3.** Apply (★) to w = q_3: a_{i3} = 630k·D(c_i) at non-carrier weighted stages i ≠ 1, and a_{i2} = θa_{i3} by Lemma 10.0. In particular a_{12,3} = 5k and a_{12,2} = 5kθ.

### 3.5 Remark 10C: a generalised D-condition [PROOF]

Assume 12 stages, D(1) and dim D_4 = 4, in any row of the case table.
- For a polynomial φ put Δ_φ = b φ(C) A − b∘Φ(c), with Φ(t) = ∫_t^1 φ. It is linear in φ, Δ_{t^{r−1}} = Δ_r, Δ_1 = 0, and Δ_φ ∈ N_{7 − deg φ}.
- For deg φ ≤ 3, Δ_φ ∈ N_4 and it vanishes at stage 12 (Φ(1) = 0 and column 12 of A is zero). So φ ↦ Δ_φ maps span(t, t², t³) into the 2-dimensional N_4^0.
- Hence there is φ_0 ≠ 0 in span(t, t², t³) with Δ_{φ_0} = 0, that is, Σ_i b_i φ_0(c_i) a_ij = b_j Φ_0(c_j) for every j.
- Evaluated at j = 11 in (T)(i) with 3.4(a): (1 − γ_2)φ_0(1) = ∫_{γ_2}^1 φ_0.

At 13 stages N_4^0 is 3-dimensional and no such φ_0 is forced. Indeed Δ_2, Δ_3, Δ_4 are independent in the third set.

### 3.6 The ansatz for (T)(i), for item G [SKETCH]

Minimal shape (γ_1 ≠ γ_2, stage 1 not a carrier, |C_2| = 2):
- Stages 2, 3 have zero weight; stage 12 has c = 1; stage 11 has node γ_2 ≠ 1.
- C_1 = {i_1 < i_2 < i_3} ⊂ {4, …, 10} at node γ_1, with one affine relation among the three rows and Σρ²/b = 0.
- C_2 = {i_4, 11} with row_{i_4} − row_11 supported on C_1.
- The remaining three stages of {4, …, 10} are non-carriers at distinct nodes, where D(2), D(3), D(4) hold.
- There are 6 or 7 distinct weighted nodes: 0, 1, three free, γ_1, γ_2.
- Stage order 3 holds on all ten weighted stages, and a_{i3} = 630k·D(c_i), a_{i2} = θa_{i3} on non-carriers.

I have not counted unknowns against equations. That is the first task once stage 4's place is decided (STATE, next step 1).

## 4. Computations to run

### Script K: calibration of Lemma 10.1 on stored 13-stage sets

**Purpose.**
- Part 1 checks the factorisations behind 3.4(a) exactly.
- Part 2 takes a tableau as a JSON file with keys "A", "b", "c". It prints the largest defect of degree ≤ 3 on weighted stages (zero means W_3 = 0), the level of Δ_2 and of Δ_2A, and the levels of e_i − e_j and (e_i − e_j)A for every pair of weighted stages sharing a node. The level of a row is the largest j ≤ 8 with the row in N_j.
- With no argument it runs a smoke test on classical RK4.

```python
import sys, json
import numpy as np
import sympy as sp

# ---------- Part 1: top-carrier formulas (exact) ----------
g = sp.Symbol('g')
for r, target in [(2, (1-g)**2/2), (3, (1-g)**2*(2+g)/3), (4, (1-g)**2*(3+2*g+g**2)/4)]:
    expr = (1-g) - (1-g**r)/sp.Integer(r)
    print('r=%d residual (expect 0):' % r, sp.simplify(expr - target))

# ---------- Part 2: levels ----------
def monomials(A, c, jmax):
    s = len(c)
    G = [[(np.ones(s), 1.0)]]
    for k in range(1, jmax + 1):
        cur = []
        for a in range(1, k + 1):
            for (v, cv) in G[a - 1]:
                Av, cA = A @ v, cv / a
                for (w, cw) in G[k - a]:
                    cur.append((Av * w, cA * cw))
        G.append(cur)
    return G

def level(row, G, tol=1e-8):
    nr = np.abs(row).sum()
    if nr == 0:
        return 99
    lev = -1
    for k in range(len(G)):
        for (v, cv) in G[k]:
            if abs(row @ v) > tol * nr * max(1.0, np.abs(v).max()):
                return lev
        lev = k
    return lev

def report(A, b, c, jmax=8):
    A = np.array(A, float); b = np.array(b, float); c = np.array(c, float)
    s = len(b)
    G = monomials(A, c, jmax)
    wt = [i for i in range(s) if abs(b[i]) > 1e-12]
    md = 0.0
    for k in range(min(3, jmax) + 1):
        for (v, cv) in G[k]:
            md = max(md, max(abs(v[i] - cv * c[i]**k) for i in wt))
    print('zero weights at stages:', [i + 1 for i in range(s) if i not in wt])
    print('max defect of degree <= 3 on weighted stages (0 means W_3 = 0): %.2e' % md)
    d2 = (b * c) @ A - b * (1 - c**2) / 2
    print('Delta_2 carried by stages:', [i + 1 for i in range(s) if abs(d2[i]) > 1e-10])
    print('level(Delta_2) = %d, level(Delta_2 A) = %d' % (level(d2, G), level(d2 @ A, G)))
    for x in range(len(wt)):
        for y in range(x + 1, len(wt)):
            i, j = wt[x], wt[y]
            if abs(c[i] - c[j]) < 1e-9:
                e = np.zeros(s); e[i] = 1.0; e[j] = -1.0
                print('stages %d,%d share node %.6f: level(e_i-e_j) = %d, level((e_i-e_j)A) = %d'
                      % (i + 1, j + 1, c[i], level(e, G), level(e @ A, G)))

if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    report(d['A'], d['b'], d['c'])
else:
    A4 = [[0, 0, 0, 0], [.5, 0, 0, 0], [0, .5, 0, 0], [0, 0, 1, 0]]
    report(A4, [1/6, 1/3, 1/3, 1/6], [0, .5, .5, 1], jmax=3)
```

**Confirms.**
- Part 1 prints three zeros.
- On a set with W_3 = 0 (our family, Moenius's, the third set, the c2 = c3 set, the c6 = c12 set): every printed pair with level(e_i − e_j) = L ≤ 6 has level((e_i − e_j)A) = L − 1 exactly.
- For the third set (pair 11, 12) and the c6 = c12 set (pair 6, 12) the output should be level 6 and level 5, with level(Δ_2) = 6 and level(Δ_2A) = 5.

**Refutes.** On a set with W_3 = 0, a pair with level((e_i − e_j)A) ≥ L while level(e_i − e_j) = L ≤ 6 contradicts Lemma 10.1, and Theorem 10A falls with it.

**Not covered.** In Khashin's family (W_3 ≠ 0) the lemma applies only with k = 2, that is, up to j = 5. A mismatch there at levels 6–7 refutes nothing.

**Still pending.** Script I (session 8) and Script J (session 9).


---

<!-- session 11, 2026-12-09 13:02, 17 min -->

## 1. STATE

**Headline.** In the case M = 0, z = 2, W_3 = 0 with D(1), branch (T)(i) of session 10 is empty whenever stage 1 is not a carrier, and (A1-live)(i) with both rows on one node is empty outright. This is a hand proof resting on sessions 9–10 and on Fang's Lemmas 6, 8 and Theorems 1, 3(1); nothing was run. Branch (T)(ii) is not closed, but its aggregated quadrature is now shown to be exactly the five-node Radau rule, with total weight zero at node 1.

**Notation carried over (sessions 8–10).**
- N_j = Ann(E_j); κ_4 = b∘K(c) − e_1 ∈ N_4 with K = 630·D, K(0) = 25, K(1) = 5; N_4^0 = rows of N_4 vanishing at stage 12.
- J = weighted stages {1, 4, …, 12}. Setting: 12 stages, order 9, D(1), b_2 = b_3 = 0 only, W_3 = 0, so dim D_4 = 4, D_3 = span(e_2, e_3), c_12 = 1.
- (T) = (A2) or (A1-live): N_5 = N_4^0 = span(ρ_1, ρ_2); ρ_1 is dead (ρ_1A = 0) on node γ_1 with carriers C_1; ρ_2 is on node γ_2 with carriers C_2, ρ_2A = βρ_1, top(ρ_2) = top(Δ_2). η_a = ρ_a/b.
- (★): for w ∈ D_4, on J: w = (α_1ρ_1 + α_2ρ_2)/b + k·K(c) − (k/b_1)e_1.
- Branch (i): c·D(c) ∉ D_4, so E_5 = P_5(c) ⊕ D_4 = Ann(ρ_1, ρ_2). Branch (ii): c·D(c) ∈ D_4.
- A "non-carrier" is a weighted stage outside C_1 ∪ C_2.

**Established before this session.** Unchanged from the STATE of session 10: Theorem D; configuration (α) for z = 1 (Script I pending); Theorem 8E; Theorem 9B and item A; Lemma 10.1, Theorem 10A, Proposition 10B, Remark 10C.

**Established this session.**
- **Lemma 11.1 (stage 1) [PROOF].** In (★), k·(25b_1 − 1) = 0 when stage 1 is not a carrier. So either b_1 = 1/25, or k ≡ 0, D_4 vanishes on every non-carrier and W_4 = span(η_1, η_2). Session 10 did not draw this.
- **Lemma 11.2 (rows 4, 5) [PROOF].** c_4 ≠ 0, and the vectors (q_3, d_4) restricted to stages {4, 5} have rank 2. So D_4 restricted to {4, 5} is 2-dimensional.
- **Lemma 11.3 (column lemma) [PROOF].** At a non-carrier column j: Σ_{i>j} b_i a_ij φ(c_i) = b_j ∫_{c_j}^1 φ for every cubic φ. If c_j ≠ 1, the stages i > j with a_ij ≠ 0 cannot lie on node values {ξ, 1} for a single ξ.
- **Lemma 11.4 (top non-carrier) [PROOF].** In (T)(i) with γ_1 ≠ γ_2: let j* be the largest non-carrier in {4, …, 10}. Then at least two members of C_1 and two members of C_2 lie above j*. If γ_1 = γ_2 there is an immediate contradiction.
- **Lemma 11.5 (second carrier) [PROOF].** In (T)(i) with γ_1 ≠ γ_2: η_2 takes the same value at the two highest carriers of C_2. With stage 1 ∉ C_2 this forces C_2 = {j, 11}, j > j*, b_j = −b_11.
- **Lemma 11.6 (the measure ν) [PROOF], any order-9 method.** ν = Σ_i b_i K(c_i) δ_{c_i} − δ_0 annihilates quartics, so ν = 0 or ν has at least six support points.
- **Theorem 11A [PROOF, given sessions 9–10 and Fang].** Empty are:
  - (a) (A1-live)(i) with γ_1 = γ_2, whether or not stage 1 is a carrier;
  - (b) (T)(i), γ_1 ≠ γ_2, stage 1 not a carrier, b_1 ≠ 1/25;
  - (c) the same with b_1 = 1/25.
- **Proposition 11B [PROOF].** In (T)(ii): ν = 0. The aggregated weights are the left Radau rule (1/25 at node 0, support in {0} ∪ roots of D), the weights at node 1 sum to zero (so a second weighted stage has node 1), and each carrier group off the Radau nodes has total weight zero.

**Where 12 stages is used.** Through dim N_4^0 = 2 only: it gives Δ_3, Δ_4 ∈ span(ρ_1, ρ_2) (Lemmas 11.3, 11.5) and E_5 = Ann(ρ_1, ρ_2) (session 10). At 13 stages N_4^0 is 3-dimensional and Δ_2, Δ_3, Δ_4 are independent in the third set, so neither lemma applies there and the third set is not excluded.

**Agenda status.**
- A: settled, empty (session 9).
- B: in progress. The sub-case "W_4 = span(η_1, η_2), three or more stages at a repeated node" (case b_1 ≠ 1/25) is empty in (T) when stage 1 is not a carrier. Left: (R1) (T)(i) with stage 1 a carrier; (R4) (A1-dead).
- C (b_1 = 1/25): in progress. Empty in branch (i) with stage 1 not a carrier. Left: (R3) = (T)(ii), now Radau-locked in the strong sense of 11B.
- D: settled. D2: unchanged, Script I pending.
- E: in progress. Lemmas 11.3 and 11.6 are general tools (11.3 needs dim D_4 = 4 with D(1); 11.6 needs nothing).
- F: unchanged. G: open. The ansatz of session 10 (section 3.6) is now void, since its case is empty.

**Where the next session should start.**
1. (R1): stage 1 a carrier, γ_1 ≠ γ_2, branch (i). Lemmas 11.3–11.5 hold verbatim. If stage 1 ∈ C_1 (γ_1 = 0), then C_2 = {j, 11} and b_j = −b_11, and ν has at most 2 + (7 − |C_1|) support points. For |C_1| = 4 that is five points, a contradiction. For |C_1| = 3 the dead row reads row_{i_3} = λ·row_{i_2} with both stages at node 0; use Lemma 11.2 and stage order 3 there. If stage 1 ∈ C_2 then γ_2 = c_11 = 0.
2. (R3): use 11B. Find the second stage at node 1, redo the "top carrier" induction of 10B(a) without E_5 = P_5 ⊕ D_4, then apply Lemma 11.3.
3. (R4): (A1-dead). Δ_2 is dead; describe N_4^0 = span(Δ_2, ρ′) and repeat 11.3–11.6.

```json
{"session": 11, "item": "B", "verdict": "Session 10 re-derived (10.1, 10A, (*), 10B a-d, 10C), no error; one consequence it missed: (*) at stage 1 gives k(25 b_1 - 1) = 0. New, case M=0, z=2, W_3=0 with D(1): column lemma (at a non-carrier column the entries above reproduce the integral from c_j to 1 on cubics), rank-2 lemma for rows 4-5, equal eta_2 at the two top carriers of C_2, and the measure nu = sum b K(c) delta - delta_0 (kills quartics). Together: branch (T)(i) is empty when stage 1 is not a carrier (b_1 != 1/25 and b_1 = 1/25 both), and (A1-live)(i) on one node is empty. In (T)(ii) the aggregated quadrature is exactly the 5-node Radau rule with total weight zero at node 1. Left in B/C: stage 1 a carrier, (T)(ii), (A1-dead). One exact algebra script given, not run.",
 "status": {"A": "settled: empty (proof; rests on Fang Lemmas 6, 8, Theorem 3(1))", "B": "in progress: (T)(i) with stage 1 not a carrier empty (proof); left: stage 1 a carrier, (A1-dead)", "C": "in progress: b_1 = 1/25 empty in branch (i) with stage 1 not a carrier; left: (T)(ii), now Radau rule with zero weight sum at node 1", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged; Script I pending", "E": "in progress: column lemma and measure nu are general tools; rows with dim D_4 = 3 open", "F": "in progress: unchanged", "G": "open"},
 "next": "B", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 10: Lemma 10.0, Lemma 10.1, Theorem 10A, the dichotomy, Proposition 10B, Remark 10C.

- **Lemma 10.1 [CHECKED].** E_j is spanned by products of A-rooted factors; a factor of degree ≤ k is constant on the carriers; with j ≤ 2k + 1 at most one factor is not; ρ·(product) is then a constant times ρ·1 or (ρA)·v.
- **Theorem 10A [CHECKED].** ρ_1, ρ_2 ∈ N_7 by lifting, and n_7 = 4 − dim D_7 + π_7 ≤ 4 − 7 + 5. I re-derived π_j ≤ 2j − 9 from p(0) = 0 and ∫p·t^m = 0 for m ≤ 8 − j.
- **(★) [CHECKED].** b∘w ∈ N_4 for w ∈ D_4, because w∘v is a defect of degree ≤ 8 for v ∈ E_4. Also κ_4 ∈ N_4, since ∫K = 1 and ∫K·t^m = 0 for m = 1..4.
- **Proposition 10B (a), (b), (c), (d) [CHECKED].** I repeated the induction "every stage above top(Δ_2) has node 1", the row e_11 − e_12, and the count Ann(ρ_1) ∩ R^{C_1} ⊂ span(1, η_1). I also re-derived the top-carrier factorisations for r = 2, 3, 4 by hand.
- **Remark 10C [CHECKED].** span(t, t², t³) maps into the 2-dimensional N_4^0.
- **An omission, not an error.** Session 10 wrote (★) "with w_1 = 0" but never evaluated it at stage 1. There κ_4 has entry 25b_1 − 1 and the ρ's vanish if stage 1 is not a carrier, so k·(25b_1 − 1) = 0. This is Lemma 11.1 below; it separates the note's two sub-cases (W_4 = span(η_1, η_2), versus b_1 = 1/25). Session 10's "next step 1" ("stage 4 is a carrier or k·D(c_4) ≠ 0") is sharpened accordingly.
- **Not re-derived:** the (A2)/(A1) structure of Theorem 9B beyond the top-entry argument (Δ′A = βΔ″, Δ″ dead), which I repeated.

## 3. Work

Setting as in the STATE. Further notation:
- s_i = a_i3 = q_3(i) and d_4 = Ac³ − c⁴/4.
- On J, a_i2 = θ·a_i3 (Lemma 10.0). Put m_k = θc_2^k + c_3^k.
- B_x = Σ_{c_i = x} b_i, the aggregated weight at node x.

### 3.1 Lemma 11.1 (stage 1) [PROOF]

*Statement.* In (T), let stage 1 not be a carrier. Then k·(25b_1 − 1) = 0 for every w ∈ D_4. Hence:
- (I) if b_1 ≠ 1/25, then k ≡ 0 on D_4, every w ∈ D_4 vanishes on every non-carrier, W_4 = span(η_1, η_2), and branch (ii) is impossible;
- (II) otherwise b_1 = 1/25.

*Proof.* b∘w = α_1ρ_1 + α_2ρ_2 + kκ_4. At stage 1 the left side is b_1w_1 = 0 and the right side is k(25b_1 − 1). In (I): if c·D(c) ∈ D_4, its value D(1) ≠ 0 at the non-carrier stage 12 contradicts k = 0. ∎

### 3.2 Lemma 11.2 (rows 4 and 5) [PROOF]

*Statement.* (a) a_43 ≠ 0 and c_4 ≠ 0. (b) There is no σ with (s_5, d_4(5)) = σ·(s_4, d_4(4)).

*Proof.* Stage order 3 on J gives, for i ∈ J and k = 1, 2:

  s_i m_k + Σ_{j∈J, j<i} a_ij c_j^k = c_i^{k+1}/(k+1),  and  s_i m_3 + Σ_j a_ij c_j³ − c_i⁴/4 = d_4(i).

(a) a_43 ≠ 0 is the remark after Lemma 10.0. If c_4 = 0, stage 4 gives m_1 = m_2 = 0, so c_3(c_3 − c_2) = 0.
- If c_3 = 0: θ = 0, so τ_3 = 0, so a_32 = 0 and row 3 = row 1.
- If c_3 = c_2: θ = −1, so τ_3 = τ_2, so a_32 = 0 and row 3 = row 2.

Both contradict Fang's Lemma 6.

(b) Write g = c_4, h = c_5. Stage 4 gives s_4m_k = g^{k+1}/(k+1) for k = 1, 2, and s_4m_3 = g⁴/4 + d_4(4). Substituting s_5 = σs_4 and d_4(5) = σd_4(4) in the three equations of stage 5:

  a_54 g^k + σ g^{k+1}/(k+1) = h^{k+1}/(k+1),  k = 1, 2, 3.

With x = h/g and U = a_54/g: U + σ/2 = x²/2, U + σ/3 = x³/3, U + σ/4 = x⁴/4. The first two give σ = 3x² − 2x³ and U = x³ − x². The third becomes −x²(x − 1)²/4 = 0.
- x = 1: σ = 1, a_54 = 0, and row 5 = row 4.
- x = 0: σ = 0, a_54 = 0, c_5 = 0, and row 5 = row 1.

Both contradict Lemma 6. ∎

*Consequences in (T), stage 1 not a carrier.*
- Stages 4 and 5 are not both non-carriers, because there w = k·K(c) has rank ≤ 1 on {4, 5}.
- They are not carriers in the same group.
- In case (I) both are carriers, at different nodes: stage 4 because a_43 ≠ 0, stage 5 because otherwise σ = 0.

### 3.3 Lemma 11.3 (column lemma) [PROOF]

*Statement.* In (T), let j be a non-carrier. For every polynomial φ of degree ≤ 3:

  Σ_{i>j} b_i a_ij φ(c_i) = b_j ∫_{c_j}^1 φ(t) dt.

If c_j ≠ 1, the set {c_i : i > j, a_ij ≠ 0} is not contained in {ξ, 1} for any ξ.

*Proof.* Δ_1 = 0. For r = 2, 3, 4, Δ_r annihilates E_{8−r} ⊃ E_4 and vanishes at stage 12, so Δ_r ∈ N_4^0 = span(ρ_1, ρ_2) and Δ_{r,j} = 0. That is the identity for φ = t^{r−1}, r = 1..4.

Suppose the measure is Sδ_ξ + Tδ_1. Testing with (t − ξ)(t − 1) and t(t − ξ)(t − 1), and writing y = 1 − c_j, e = 1 − ξ:

  y³/3 − e·y²/2 = 0  and  (y³/3 − e·y²/2) − (y⁴/4 − e·y³/3) = 0.

So y = 3e/2 and y = 4e/3, giving y = 0. A single node (S = 0, or ξ = 1) is the special case. ∎

In words: a two-node rule exact on cubics on [c_j, 1] is the Gauss rule, whose nodes are interior.

### 3.4 Lemma 11.4 (top non-carrier) [PROOF]

*Statement.* Assume (T)(i). Among stages 4..11 the carriers number at most 6, so there is a largest non-carrier j* ∈ {4, …, 10}.
- If γ_1 = γ_2: contradiction.
- If γ_1 ≠ γ_2: at least two members of C_1 and at least two members of C_2 lie above j*.

*Proof.*
- By 10B(a), stage 11 is a carrier and stage 12 is the only stage above the carriers. By 10B(b), c_{j*} ≠ 1.
- All stages j* + 1, …, 11 are carriers, so the measure of Lemma 11.3 at j* sits on {γ_1, γ_2, 1}, with masses S_a = Σ_{i∈C_a, i>j*} b_i a_{i j*} and T = b_12 a_{12,j*}.
- If γ_1 = γ_2 the nodes are {γ, 1}, which Lemma 11.3 forbids.
- If γ_1 ≠ γ_2, Lemma 11.3 forces S_1 ≠ 0 and S_2 ≠ 0.
- Column j* of ρ_1A = 0 and of ρ_2A = βρ_1 (with ρ_{1,j*} = 0) gives Σ_{i∈C_a, i>j*} ρ_{a,i} a_{i j*} = 0 for a = 1, 2.
- If only one member of C_a lies above j*, its entry in column j* is zero and S_a = 0. ∎

The count for γ_1 = γ_2 uses |C_1 ∪ C_2| ≤ 5 among stages 4..11 (session 10, 10B(c), plus one if stage 1 is a carrier).

### 3.5 Lemma 11.5 (second carrier of C_2) [PROOF]

*Statement.* Assume (T)(i), γ_1 ≠ γ_2. Let j be the second-highest member of C_2. Then η_{2,j} = η_{2,11}. If stage 1 ∉ C_2, then C_2 = {j, 11} and b_j = −b_11.

*Proof.*
- By Lemma 11.4, j > j*, so every stage strictly between j and 11 is a carrier outside C_2, hence in C_1.
- Column j of ρ_2A = βρ_1: ρ_{2,11}·a_{11,j} = βρ_{1,j} = 0, so a_{11,j} = 0.
- Put S = Σ_{i∈C_1, i>j} b_i a_ij and T = b_12 a_{12,j}. D(1) gives S + T = b_j(1 − γ_2). For r = 2, 3, 4:

  Δ_{r,j} = γ_1^{r−1}S + T − b_j(1 − γ_2^r)/r = S(γ_1^{r−1} − 1) + b_j(1 − γ_2)² g_r(γ_2),

  with g_2 = 1/2, g_3 = (2 + γ_2)/3, g_4 = (3 + 2γ_2 + γ_2²)/4.
- Δ_r = x_rρ_1 + y_rρ_2. At stage 11 (10B(a)): y_r·ρ_{2,11} = b_11(1 − γ_2)² g_r(γ_2). At stage j: Δ_{r,j} = y_r·ρ_{2,j}. Hence

  S(γ_1^{r−1} − 1) = Ξ·g_r(γ_2),  Ξ = b_j(1 − γ_2)²(η_{2,j}/η_{2,11} − 1),  r = 2, 3, 4.

- If Ξ ≠ 0, then S(γ_1 − 1) ≠ 0, and dividing gives γ_1 + 1 = 2(2 + γ_2)/3 and γ_1² + γ_1 + 1 = (3 + 2γ_2 + γ_2²)/2. Substituting γ_1 = (1 + 2γ_2)/3 gives (13 + 10γ_2 + 4γ_2²)/9 = (3 + 2γ_2 + γ_2²)/2, that is (γ_2 − 1)² = 0. This contradicts γ_2 ≠ 1.
- So Ξ = 0 and η_{2,j} = η_{2,11} =: η.
- If |C_2| = 3 with third member l: the zero sum gives b_lη_l = −(b_j + b_11)η, and Σρ_2²/b = 0 (10B(c)) gives b_lη_l² + (b_j + b_11)η² = 0. Hence b_lη_l(η_l − η) = 0, so η_2 is constant on C_2, which 10B(c) forbids.
- So |C_2| = 2, ρ_2 = δ(e_j − e_11), and δ/b_j = −δ/b_11. ∎

### 3.6 Lemma 11.6 (the measure ν) [PROOF]

*Statement (any explicit method of order 9).* ν = Σ_i b_i K(c_i) δ_{c_i} − δ_0 annihilates every polynomial of degree ≤ 4. So ν = 0, or ν has at least six support points. Its mass at node x is K(x)·B_x − [x = 0]; at node 1 it is 5·B_1.

*Proof.* ν(t^m) = ∫_0^1 K·t^m − δ_{m0} for m ≤ 4, by quadrature of degree 8. ∫K = 630/630 = 1, and ∫K·t^m = 0 for m = 1..4 because t·D is orthogonal to cubics. A nonzero measure on at most five points cannot kill 1, t, …, t⁴. ∎

*Corollary.* A method whose weight at node 0 is 1/25, whose weight at node 1 is nonzero, and whose other nodes with B_x·K(x) ≠ 0 number at most four, does not have order 9.

### 3.7 Theorem 11A [PROOF, given sessions 9–10 and Fang's Lemmas 6, 8, Theorems 1, 3(1)]

*Statement.* In the setting, the following are empty: (a) (A1-live)(i) with γ_1 = γ_2; (b) (T)(i) with γ_1 ≠ γ_2, stage 1 not a carrier, b_1 ≠ 1/25; (c) the same with b_1 = 1/25.

*Proof.*

(a) Lemma 11.4.

For (b) and (c), Lemmas 11.4 and 11.5 give C_2 = {j, 11} with j > j* and b_j = −b_11, and |C_1| = 3 by 10B(c). So three stages of {4, …, 10} are non-carriers.

(b) By Lemma 11.1, k ≡ 0. By Lemma 11.2, stages 4 and 5 are carriers at different nodes, so one of them lies in C_2 = {j, 11}. Stages 4 and 5 are carriers and three non-carriers exist in {4, …, 10}, so j* ≥ 6 and j ≥ 7. Contradiction.

(c) Let y_1, y_2, y_3 be the nodes of the three non-carriers in {4, …, 10}.
- By 10B(b), y_1, y_2, y_3 and 1 are pairwise distinct.
- γ_1 is none of y_1, y_2, y_3, 1. Suppose a non-carrier i ≠ 1 has c_i = γ_1. Since 1 and η_1 are independent on C_1, choose μ on C_1 with Σμ = 1 and μ·η_1 = 0. The row e_i − μ kills P_5(c), e_2, e_3 and, by (★), D_4. So it lies in N_5 = span(ρ_1, ρ_2), which is impossible for a row with entry 1 at a non-carrier.
- γ_2 ≠ 1 by 10B(a).
- So node 1 carries stage 12 only, and ν has mass 5b_12 ≠ 0 there.
- The support of ν lies in {0, 1, γ_1, γ_2, y_1, y_2, y_3}. The mass at γ_2 is K(γ_2)(b_j + b_11) = 0 unless γ_2 coincides with another listed point. The mass at 0 is 25b_1 − 1 = 0 unless 0 coincides with another listed point (if 0 = γ_2 the mass is still 25(b_1 + b_j + b_11) − 1 = 0).
- Each of the two points 0 and γ_2 either drops out or merges with another point, and if they merge with each other the merged point drops out. At most five support points remain.
- Lemma 11.6 gives ν = 0, contradicting the mass at node 1. ∎

*Remark.* (b) is the sub-case of the note's section 6 with three or more stages at a repeated node; (c) is its b_1 = 1/25 sub-case, in branch (i). Both are closed under the standing hypotheses: (T), branch (i), stage 1 not a carrier.

### 3.8 Proposition 11B: branch (ii) is locked to the Radau rule [PROOF]

*Statement.* In (T)(ii): ν = 0. Hence B_0 = 1/25, B_x·K(x) = 0 at every node x ≠ 0, and B_1 = 0. So some weighted stage other than stage 12 has node 1, and the weights at node 1 cancel. The nodes with B_x ≠ 0 are 0 and roots of D, with the Radau weights.

*Proof.*
- Session 10: applying (★) to c·D(c) at stage 12 gives k = 1/630, and every non-carrier other than stage 1 has (c_i − 1)·D(c_i) = 0.
- So at a node occupied only by non-carriers and different from 0 and 1, K vanishes and ν has no mass.
- The support of ν lies in {0, 1, γ_1, γ_2}: four points. Lemma 11.6 gives ν = 0.
- Read off the masses. A rule of degree 8 supported on {0} ∪ roots of D is the Radau rule. ∎

I could not close (ii). The second stage at node 1 is the place to attack. 10B(a), (b) are not available in (ii), because E_5 ≠ P_5(c) ⊕ D_4 there.

### 3.9 Sanity at 13 stages

- Lemmas 11.3 and 11.5 need Δ_3, Δ_4 ∈ span(ρ_1, ρ_2), that is dim N_4^0 = 2. At 13 stages dim N_4^0 = 3. In the third set and the c6 = c12 set, Δ_2 sits on two stages but Δ_3 is spread (note, section 3), so D(3) fails at the other columns and the column lemma is false there, as it must be.
- Lemma 11.6 holds at any stage count and conflicts with nothing: every known 13-stage set has at least 8 distinct weighted nodes.
- Lemma 11.2 needs b_2 = b_3 = 0 ≠ b_4. No known 13-stage set has exactly these zero weights, so it cannot be calibrated.

### 3.10 What is left of items B and C

| piece | status |
|---|---|
| (T)(i), stage 1 not a carrier | empty [PROOF] (Theorem 11A) |
| (A1-live)(i), γ_1 = γ_2 | empty [PROOF] |
| (R1) (T)(i), γ_1 ≠ γ_2, stage 1 a carrier | open; 11.3–11.6 apply; |C_1| = 4 with stage 1 ∈ C_1 gives five support points for ν [SKETCH] |
| (R3) (T)(ii) | open; Radau rule, B_1 = 0 [PROOF] |
| (R4) (A1-dead) | open; Δ_2 ∈ N_7 (session 10) |

## 4. Computations to run

### Script L: the exact algebra behind Lemmas 11.2, 11.3, 11.5, 11.6

**Purpose.** Each elimination done by hand in section 3 is repeated symbolically. With a JSON tableau as argument (keys "A", "b", "c"), it also prints the masses of ν and its moments, as a check of Lemma 11.6 on any stored order-9 tableau.

```python
import sys, json
import sympy as sp

R = sp.Rational
x, sg, U, xi, g1, g2, t, S, Xi, z = sp.symbols('x sigma U xi gamma1 gamma2 t S Xi z')

# --- Lemma 11.2: U + sigma/(k+1) = x^(k+1)/(k+1), k = 1, 2, 3 ---
sol = sp.solve([U + sg/2 - x**2/2, U + sg/3 - x**3/3], [U, sg], dict=True)[0]
print('L11.2 third equation after elimination:',
      sp.factor((U + sg/4 - x**4/4).subs(sol)))
for x0 in (0, 1):
    print('   x = %d: U = %s, sigma = %s' % (x0, sol[U].subs(x, x0), sol[sg].subs(x, x0)))

# --- Lemma 11.3: two nodes {xi, 1} cannot reproduce the integral over [x, 1] on cubics ---
I1 = sp.integrate(sp.expand((t - xi)*(t - 1)), (t, x, 1))
I2 = sp.integrate(sp.expand(t*(t - xi)*(t - 1)), (t, x, 1))
print('L11.3 resultant in xi:', sp.factor(sp.resultant(I1, I2, xi)))
print('L11.3 coefficient of xi in I1:', sp.factor(sp.Poly(I1, xi).LC()))
print('L11.3 one node:', sp.factor(sp.integrate(t - 1, (t, x, 1))))

# --- Lemma 11.5: S (g1^(r-1) - 1) = Xi g_r(g2), r = 2, 3, 4 ---
gr = {r: sp.cancel(((1 - g2) - (1 - g2**r)/R(r))/(1 - g2)**2) for r in (2, 3, 4)}
print('L11.5 g_r:', gr)
eqs = [S*(g1**(r - 1) - 1) - Xi*gr[r] for r in (2, 3, 4)]
G = sp.groebner(eqs + [Xi*(g2 - 1)*z - 1], z, S, g1, Xi, g2, order='lex')
print('L11.5 Groebner basis with Xi != 0 and gamma2 != 1:', G.exprs)

# --- Lemma 11.6: facts about K = 630 D ---
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
print('L11.6 K(0), K(1), int K, int K^2:', K.subs(t, 0), K.subs(t, 1),
      sp.integrate(K, (t, 0, 1)), sp.integrate(sp.expand(K**2), (t, 0, 1)))
print('L11.6 int K t^m, m = 1..4:', [sp.integrate(sp.expand(K*t**m), (t, 0, 1)) for m in range(1, 5)])

# --- optional: the measure nu on a stored tableau ---
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    b = np.array(d['b'], float); c = np.array(d['c'], float)
    Kc = 630*(c**4 - 20/9*c**3 + 5/3*c**2 - 10/21*c + 5/126)
    print('nu moments m = 0..4 (expect 0):',
          [float((b*Kc*c**m).sum() - (1.0 if m == 0 else 0.0)) for m in range(5)])
    nodes = []
    for i in range(len(c)):
        for nd in nodes:
            if abs(nd[0] - c[i]) < 1e-9:
                nd[1] += b[i]*Kc[i]; break
        else:
            nodes.append([c[i], b[i]*Kc[i]])
    for nd in nodes:
        if abs(nd[0]) < 1e-12:
            nd[1] -= 1.0
    supp = [(round(n0, 6), m0) for n0, m0 in nodes if abs(m0) > 1e-9]
    print('support points of nu: %d' % len(supp)); print(supp)
```

**Confirms.**
- L11.2 prints −x²(x − 1)²/4, then U = 0, σ = 0 at x = 0 and U = 0, σ = 1 at x = 1.
- L11.3 prints a nonzero constant times (x − 1)⁶ (by hand: −(1 − x)⁶/72), the coefficient (x − 1)²/2, and −(x − 1)²/2.
- L11.5 prints g_r = 1/2, (γ_2 + 2)/3, (γ_2² + 2γ_2 + 3)/4, and the Gröbner basis [1].
- L11.6 prints 25, 5, 1, 25 and [0, 0, 0, 0].
- On a stored 13-stage tableau: moments at rounding level, and 0 or at least 6 support points.

**Refutes.**
- Any other factor in L11.2 (a third root x) would reopen Lemma 11.2(b), and with it Theorem 11A(b).
- A resultant in L11.3 with a root x ≠ 1 would break Lemmas 11.3 and 11.4.
- A Gröbner basis other than [1] in L11.5 would break Lemma 11.5 and Theorem 11A(b), (c).
- A wrong value in L11.6 would break Lemma 11.6, Theorem 11A(c) and Proposition 11B.

**Not covered.** The structural inputs from sessions 9–10 (Theorem 9B, Theorem 10A, Proposition 10B) cannot be tested on an example, since no 12-stage method is known; they rest on the proofs.

**Still pending.** Script I (session 8), Script J (session 9), Script K (session 10).


---

<!-- session 12, 2026-12-09 13:17, 16 min -->

## 1. STATE

**Headline.** The case M = 0, z = 2 (b_2 = b_3 = 0 only), W_3 = 0 with D(1) is empty. This is a hand proof; nothing was run. It closes agenda items B and C, and with session 9 the whole of Corollary 2's case under D(1). It rests on Fang's Lemma 6, Lemma 8 and Theorem 1 (strict growth), none checked in this project, and on the squeeze. The next session should referee sections 3.2–3.5 before building on them.

**Notation (carried over).**
- N_j = Ann(E_j); κ_4 = b∘K(c) − e_1 ∈ N_4, K = 630·D, K(0) = 25, K(1) = 5; N_4^0 = rows of N_4 vanishing at stage 12.
- J = weighted stages {1, 4, …, 12}. Setting: 12 stages, order 9, D(1), W_3 = 0, so c_12 = 1 and D_3 = span(e_2, e_3).
- (★): for w ∈ D_4, b∘w ∈ N_4.
- g_2 = 1/2, g_3(x) = (2 + x)/3, g_4(x) = (3 + 2x + x²)/4.
- This session: a *carrier* is a stage in the support of N_4^0, and p = top(Δ_2).

**Established before this session** (unchanged): Theorem D; configuration (α) for z = 1 (Script I pending); Theorem 8E; Theorem 9B and item A; Lemma 10.1, Theorem 10A; Lemmas 11.1–11.6, Theorem 11A, Proposition 11B.

**Established this session.**
- **Standing facts re-derived [CHECKED]:** dim D_4 = 4 (from Lemma 11.2, without Fang's Theorem 3(1)); dim N_4 = 3 and dim N_4^0 = 2; Δ_2, Δ_3, Δ_4 ∈ N_4^0; the top identities; the trichotomy (A2) / (A1-live) / (A1-dead).
- **Lemma 12.1 [PROOF].** c_5 ≠ 0. Stages 4 and 5 are never both non-carriers.
- **Lemma 12.2 (top non-carrier) [PROOF].** Let j* be the largest weighted non-carrier with node ≠ 1; it exists. Every stage above j* is a carrier or has node 1. The carriers above j* do not all share one node, and no carrier node equals 1.
- **Theorem 12A (two single-node rows) [PROOF].** Let N_4^0 = span(ρ_1, ρ_2) with ρ_a on one node γ_a, ρ_1A = 0, ρ_2A = βρ_1. Then γ_1, γ_2, 1 are distinct, p lies in C_2, C_2 = {j, p}, ρ_2 ∝ e_j − e_p, b_j = −b_p, a_pj = 0, and stage 1 ∉ C_2.
- **Theorem 12B [PROOF, using Theorem 11A(c) of session 11, re-checked].** That configuration is empty. So (A2) and (A1-live) are empty in both branches (i) and (ii), with stage 1 a carrier or not.
- **Theorem 12C [PROOF].** (A1-dead) is empty: Δ_2 on one node with Δ_2A = 0 is impossible. The proof does not use W_3 = 0.
- **Corollary 12D [PROOF, given Fang's Lemmas 6, 8, Theorem 1].** No 12-stage method of order 9 with D(1) has M = 0, z = 2, W_3 = 0.

**Where 12 stages is used.** Only through dim N_4^0 = 2 (= 12 − 9 − 1). It forces Δ_3 and Δ_4 into the span of Δ_2 and one more row. At 13 stages N_4^0 is 3-dimensional, and in the third set and the c6 = c12 set Δ_3 is spread, so nothing here applies. Theorem 12A's conclusion (Δ_2 on two stages sharing a node, with opposite values) is the shape of those two 13-stage sets; whether their two weights are also opposite is one of the things Script M prints.

**Agenda status.**
- A: settled, empty (session 9).
- B, C: settled, empty under D(1) (this session, pending a referee pass).
- D: settled. D2: unchanged, Script I pending.
- E: in progress. Theorem 12C's proof uses only dim D_4 = 4, D(1), (★), Lemma 6 and nonzero weights above stage 3, so it is a template for every row with dim D_4 = 4.
- F: unchanged. G: open.

**Where the next session should start.**
1. Referee 3.2–3.5, in particular step 4 of Theorem 12A and steps 5–8 of Theorem 12C.
2. Item E, first target [CONJECTURE]: "12 stages, D(1), dim D_4 = 4, all zero weights among stages 2..z+1: empty". What transfers verbatim:
   - the trichotomy (it needs only dim N_4^0 = 2 and Δ_2 ∈ N_6);
   - Lemma 12.2 and Theorem 12C, if no zero-weight stage lies above j*.

   What does not transfer:
   - Lemma 11.2 and the lifting lemma, which use W_3 = 0;
   - hence Theorem 12B's ending.
3. So for M = 0, z ≥ 2 with W_3 ≠ 0 and dim D_4 = 4: Theorem 12A's structure holds, and a new ending is needed.

```json
{"session": 12, "item": "B", "verdict": "Session 11 re-derived, no error (one overstated side remark after Lemma 11.2, no consequence). New: the case M=0, z=2, W_3=0 with D(1) is empty. Theorem 12A: if N_4^0 is spanned by two single-node rows (rho_1 dead, rho_2 A = beta rho_1) then top(Delta_2) lies in C_2, C_2 = {j,p}, rho_2 = e_j - e_p, b_j = -b_p; Theorem 12B: that is empty (k=0 via rows 4-5; stage 1 a carrier via c_4, c_5 != 0 and a node count; b_1 = 1/25 branch (i) via session 11's nu argument; branch (ii) via a stage count against the Radau rule). Theorem 12C: (A1-dead) is empty (equal Delta_r/b at the two top carriers puts N_4^0 on one node, which the column lemma forbids). Hand proofs, nothing run; one calibration script given.",
 "status": {"A": "settled: empty (proof; rests on Fang Lemmas 6, 8, Theorem 3(1))", "B": "settled: empty under D(1) (proof this session; rests on Fang Lemmas 6, 8, Theorem 1; needs a referee pass)", "C": "settled: empty under D(1) (same proof)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged; Script I pending", "E": "in progress: Theorem 12C is a template for any row with dim D_4 = 4 under D(1); rows with dim D_4 = 3 open", "F": "in progress: unchanged", "G": "open"},
 "next": "E", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 11: Lemmas 11.1–11.6, Theorem 11A, Proposition 11B.

- **Lemma 11.1 [CHECKED].** (★) at stage 1 gives k(25b_1 − 1) = 0 when stage 1 is not a carrier.
- **Lemma 11.2 [CHECKED].** I redid a_i2 = θa_i3 on J (from Aτ ∈ D_3 and W_3 = 0), the cases c_4 = 0, and the elimination: σ = 3x² − 2x³, U = x³ − x², third equation −x²(x − 1)²/4.
- **Lemma 11.3 [CHECKED].** With y = 1 − c_j, e = 1 − ξ the two tests give y = 3e/2 and y = 4e/3.
- **Lemma 11.4 [CHECKED].**
- **Lemma 11.5 [CHECKED].** I redid g_r and the elimination to (γ_2 − 1)² = 0. The step "Σρ_2²/b = 0 (10B(c))" is cited from a statement about ρ_1; it holds for ρ_2 by the same count (E_5 restricted to C_2 lies in span(1, η_2) and contains Ann(ρ_2) ∩ R^{C_2}). Section 3.3 below replaces this step by a shorter argument.
- **Lemma 11.6 [CHECKED].** ∫K = 1, ∫K·t^m = 0 for m = 1..4, D(1) = 1/126.
- **Theorem 11A [CHECKED]**, given 10B(a)–(c), which I re-derived: the top induction, the row e_i − e_i′ for two non-carriers, and the count |C_1| − 1 ≤ 2.
- **Proposition 11B [CHECKED].**
- **One overstatement, no consequence [ERROR, minor].** After Lemma 11.2, "stages 4 and 5 are not carriers in the same group" is claimed for all of (T). On a group, w = α_aη_a + k·K(γ_a), which can have rank 2 on two stages when k ≠ 0 and K(γ_a) ≠ 0. The claim is right when k ≡ 0, and Theorem 11A(b) uses it only there.

## 3. Work

### 3.1 Standing facts, re-derived

Setting: 12 stages, order 9, D(1), b_2 = b_3 = 0 only, W_3 = 0.

- **(S1) [CHECKED].** W_4 = span(q_3, d_4) on J, with q_3 = Ae_3 and d_4 = Ac³ − c⁴/4. By Lemma 11.2(b) it has rank 2 on stages {4, 5}. With D_3 = span(e_2, e_3) (Fang, Theorem 1: strict growth) dim D_4 = 4. π_4 = 0, so dim E_4 = 9 and dim N_4 = 3.
- **(S2) [CHECKED].** κ_4 ∈ N_4 with entry 5b_12 ≠ 0 at stage 12, so dim N_4^0 = 2. Δ_r ∈ N_{8−r} vanishes at stage 12, so Δ_2, Δ_3, Δ_4 ∈ N_4^0. Rows of N_4 vanish at stages 2, 3. Δ_2 ≠ 0 (Fang, Lemma 8).
- **(S3) (★) [CHECKED].** For w ∈ D_4: b∘w = ρ + k·κ_4 with ρ ∈ N_4^0. So at a weighted non-carrier i ≠ 1, w_i = k·K(c_i).
- **(S4) top identities [CHECKED].** With D(1), Δ_{2,i} = Σ_{l>i} b_l(c_l − 1)a_li + b_i(1 − c_i)²/2. Downward induction gives: every stage above p has node 1, c_p ≠ 1, and more generally:

  if all stages l > i with a_li ≠ 0 have node 1, then Δ_{r,i} = b_i(1 − c_i)² g_r(c_i) for r = 2, 3, 4.

- **(S5).** A rule exact to degree 8 has at least five nodes with nonzero aggregated weight.
- **(S6) trichotomy [CHECKED].** Δ_2, Δ_2C, Δ_2C² ∈ N_4^0, so Δ_2 sits on at most two node values (stage 1 included).
  - *(A2), two node values.* The node parts ρ′, ρ″ span N_4^0 = span(Δ_2, Δ_2C) ⊂ N_5, so N_4^0 is stable under ρ ↦ ρA, which is nilpotent and lowers tops. The image is spanned by a row whose top is not the highest, hence by a single-node part. So ρ_1 (dead) and ρ_2 are the two node parts, ρ_2A = βρ_1.
  - *(A1-live), one node value, Δ_2A ≠ 0.* N_4^0 = span(Δ_2, ρ_1) with ρ_1 = Δ_2A ∈ N_5. ρ_1A = 0 by tops. ρ_1C ∈ N_4^0 gives ρ_1 = u + v with u ∝ Δ_2, and u = 0 by tops. So ρ_1 is on one node.
  - *(A1-dead):* Δ_2 on one node value, Δ_2A = 0.

### 3.2 Lemma 12.1 and Lemma 12.2

**Lemma 12.1 [PROOF].** (a) c_5 ≠ 0. (b) Stages 4 and 5 are not both non-carriers.

*Proof.* (a) Stage order 3 at stages 4 and 5, with s_i = a_i3, g = c_4, m_k = θc_2^k + c_3^k: s_4m_k = g^{k+1}/(k+1) and s_5m_k + a_54g^k = c_5^{k+1}/(k+1), k = 1, 2. If c_5 = 0, then s_5g/((k+1)s_4) + a_54 = 0 for k = 1, 2 (g ≠ 0 and s_4 ≠ 0 by Lemma 11.2(a)). So s_5 = 0 and a_54 = 0, and row 5 = row 1, against Lemma 6.
(b) By (S3), D_4 would have rank ≤ 1 on {4, 5}, against Lemma 11.2(b). ∎

**Lemma 12.2 (top non-carrier) [PROOF].** Assume all carriers lie on node values γ_1, γ_2 (possibly equal). Let j* be the largest weighted non-carrier with c ≠ 1. Then:
- (a) j* exists and j* ∈ {4, …, 11}; every stage above j* is a carrier or has node 1;
- (b) γ_1, γ_2, 1 are pairwise distinct;
- (c) for a = 1, 2: S_a = Σ_{i∈C_a, i>j*} b_i a_{ij*} ≠ 0;
- (d) if a row ρ supported on C_a has (ρA)_{j*} = 0, at least two members of C_a lie above j*.

*Proof.*
- (a) By (S5) some weighted stage has a node outside {0, 1, γ_1, γ_2}. It is a non-carrier, not stage 1, with node ≠ 1. Maximality gives the rest.
- (b), (c) Δ_{r,j*} = 0 for r = 1..4, so Lemma 11.3 applies at column j*. The column measure sits on {γ_1, γ_2, 1} with masses S_1, S_2, T. Lemma 11.3 forbids support inside {ξ, 1}.
- (d) With one member i above j*, ρ_i a_{ij*} = 0 gives S_a = 0. ∎

### 3.3 Theorem 12A: two single-node rows

**Hypothesis (H).** N_4^0 = span(ρ_1, ρ_2), with ρ_a ≠ 0 supported on weighted stages of one node γ_a (support C_a), ρ_1A = 0, ρ_2A = βρ_1. By 3.1 (S6), (A2) and (A1-live) satisfy (H).

**Theorem 12A [PROOF].** Under (H): γ_1, γ_2, 1 are pairwise distinct; p ∈ C_2; C_2 = {j, p} with j > j*; ρ_2 ∝ e_j − e_p; b_j = −b_p; a_pj = 0; stage 1 ∉ C_2; β ≠ 0.

*Proof.*
1. Lemma 12.2 gives (b), and by (d) two members of each C_a lie above j*. For C_2 this uses (ρ_2A)_{j*} = βρ_1(j*) = 0.
2. p is a carrier and every stage above p has node 1, so p is the highest carrier. Let p ∈ C_a, let a′ be the other index, and let j be the second-highest member of C_a. Then j > j*.
3. Column j of ρ_aA is 0 (for a = 2 because j ∉ C_1). Only p lies above j in C_a, so a_pj = 0.
4. The stages above j with a nonzero entry in column j lie in C_{a′} (node γ_{a′}) or have node 1. Put S = Σ_{i∈C_{a′}, i>j} b_i a_ij. D(1) gives, for r = 2, 3, 4:

   Δ_{r,j} = S(γ_{a′}^{r−1} − 1) + b_j(1 − γ_a)² g_r(γ_a),  Δ_{r,p} = b_p(1 − γ_a)² g_r(γ_a).

   Δ_r ∈ span(ρ_1, ρ_2) and only ρ_a is nonzero at j and p, so Δ_{r,j} = Δ_{r,p}·ρ_a(j)/ρ_a(p). Hence

   S(γ_{a′}^{r−1} − 1) = Ξ·g_r(γ_a),  Ξ = (1 − γ_a)²(b_p ρ_a(j)/ρ_a(p) − b_j).

   If Ξ ≠ 0, dividing gives γ_{a′} + 1 = 2(2 + γ_a)/3 and γ_{a′}² + γ_{a′} + 1 = (3 + 2γ_a + γ_a²)/2, hence (γ_a − 1)² = 0. That is false. So ρ_a(j)/b_j = ρ_a(p)/b_p.
5. By (★), w_j = w_p for every w ∈ D_4 (neither stage is stage 1, and ρ_{a′} vanishes at both). Polynomials in c agree at j and p. So e_j − e_p annihilates E_4 = P_4(c) + D_4 and vanishes at stage 12: it lies in N_4^0. By supports it is a multiple of ρ_a. So C_a = {j, p}, and step 4 gives b_j = −b_p.
6. If a = 1, then ρ_1A = 0 gives row j = row p, against Lemma 6. So a = 2. If β = 0 the same contradiction arises. ∎

This replaces the isotropy step of Lemma 11.5, and it removes the case "stage 1 ∈ C_2" (R1 of session 11, second half).

### 3.4 Theorem 12B: configuration (H) is empty

**Theorem 12B [PROOF; case 3(i) is Theorem 11A(c) of session 11, re-checked].** No tableau in the setting satisfies (H).

*Proof.* Keep the conclusions of Theorem 12A. Let k: D_4 → R be the coefficient of κ_4 in (★).

**Case 1: k ≡ 0.**
- Stage 4 is a carrier, since a_43 ≠ 0 and w_4 = 0 at a non-carrier. It is not in C_2, because the members of C_2 exceed j* ≥ 4. So 4 ∈ C_1.
- Stage 5 is a carrier, otherwise (q_3, d_4) vanishes at stage 5 and has rank ≤ 1 on {4, 5}. It is not in C_1, since there (w_4, w_5) = α_1(η_1(4), η_1(5)). So 5 ∈ C_2.
- Then 5 = j > j* ≥ 4 forces j* = 4, but stage 4 is a carrier. Contradiction.

**Case 2: stage 1 ∈ C_1** (so γ_1 = 0).
- c_4 ≠ 0 and c_5 ≠ 0 (Lemmas 11.2, 12.1), so stages 4 and 5 are not in C_1. Stage 4 is not in C_2. So stage 4 is a non-carrier.
- By Lemma 12.1(b), stage 5 is a carrier, so 5 = j and j* = 4.
- By Lemma 12.2(a), stages 6..12 lie in C_1 ∪ {p} or have node 1.
- The weighted nodes lie in {0, c_4, γ_2, 1}, against (S5).

**Case 3: k ≢ 0 and stage 1 is not a carrier.** Then b_1 = 1/25 (Lemma 11.1).
- Lifting (Lemma 10.1, re-derived: a product of A-rooted factors of degree ≤ 7 has at most one factor of degree ≥ 4, and the others are constant on a node of J) puts ρ_1, ρ_2 in N_7. Since n_5 = 6 − dim D_5 + π_5 ≤ 2, N_5 = span(ρ_1, ρ_2) and dim E_5 = 10.
- **(i) c·D(c) ∉ D_4.** E_5 = P_5(c) ⊕ D_4 = Ann(ρ_1, ρ_2). The hypotheses of Theorem 11A(c) hold: C_2 = {j, 11} with b_j = −b_11; |C_1| = 3; the three non-carriers of {4, …, 10} and stage 12 have distinct nodes, none equal to γ_1. Then ν has at most five support points and mass 5b_12 ≠ 0 at node 1, against Lemma 11.6.
- **(ii) c·D(c) ∈ D_4.** By Proposition 11B, B_1 = 0 and the aggregated rule is the Radau rule, with nonzero weight at 0 and at each of the four roots of D. Count weighted stages in disjoint sets:
  - C_1: at least 3 (a dead zero-sum row on two stages gives equal rows);
  - C_2: exactly 2, with b_j + b_p = 0;
  - node 1: at least 2 non-carriers (B_1 = 0 and no carrier has node 1);
  - each root r of D needs a stage outside C_2, either a member of C_1 (only if γ_1 = r) or a non-carrier: at least 4 − ε further stages, ε = 1 if γ_1 is a root of D, else 0;
  - stage 1, which is in none of these sets.

  Total ≥ 3 + 2 + 2 + (4 − ε) + 1 ≥ 11 > 10. Contradiction.

If k ≡ 0, Case 1 applies. Otherwise stage 1 is in C_1 (Case 2) or is not a carrier (Case 3), since stage 1 ∉ C_2. ∎

The count in (ii) also excludes stage 1 ∈ C_1 directly (then ε = 0 and the total is still ≥ 11). Case 2 is therefore covered twice.

### 3.5 Theorem 12C: (A1-dead) is empty

**Theorem 12C [PROOF].** In the setting, Δ_2 supported on one node γ with Δ_2A = 0 is impossible.

*Proof.* Let C be the support of Δ_2. Here j* denotes the largest weighted stage outside C with node ≠ 1; it exists by (S5).

1. γ ≠ 1 and every stage above p has node 1 (S4). Every stage above j* lies in C or has node 1.
2. Column j* for r = 1, 2 (Δ_{1,j*} = Δ_{2,j*} = 0): with S the mass on C, T the mass on node 1 and c = c_{j*}, S + T = b_{j*}(1 − c) and γS + T = b_{j*}(1 − c²)/2. So S = b_{j*}(1 − c)²/(2(1 − γ)) ≠ 0.
3. Column j* of Δ_2A = 0, with S ≠ 0, shows that two members of C lie above j*. Let j be the second-highest member of C; j > j*.
4. Column j of Δ_2A = 0 gives a_pj = 0. The stages above j other than p are outside C and above j*, so they have node 1. By (S4), for r = 2, 3, 4:

   Δ_{r,j} = b_j(1 − γ)² g_r(γ),  Δ_{r,p} = b_p(1 − γ)² g_r(γ).

5. Put Δ_r′ = Δ_r − 2g_r(γ)Δ_2 for r = 3, 4. Both vanish at j and at p. If Δ_3′ = Δ_4′ = 0, every Δ_r vanishes off C, and Lemma 11.3 at column j* finds the column measure on {γ, 1}: contradiction. So N_4^0 = span(Δ_2, ρ′) with ρ′ ∈ {Δ_3′, Δ_4′} nonzero and ρ′(j) = ρ′(p) = 0.
6. By (★), for w ∈ D_4: w_j = α_1(1 − γ)²/2 + k·K(γ) = w_p. So e_j − e_p ∈ N_4^0, as in step 5 of Theorem 12A.
7. Write e_j − e_p = xΔ_2 + yρ′. If y = 0, then Δ_2 ∝ e_j − e_p and Δ_2A = 0 gives row j = row p, against Lemma 6. So y ≠ 0 and ρ′ = (e_j − e_p − xΔ_2)/y is supported on C.
8. Now all of N_4^0 is supported on C, on the single node γ. Every Δ_r vanishes at j*, and Lemma 11.3 again finds the column measure on {γ, 1}. Contradiction. ∎

*Remark.* The proof uses dim N_4^0 = 2, (★), D(1), Lemma 6, (S5), and b_i ≠ 0 for the stages above j*. It does not use W_3 = 0. It is stated here only in the setting.

### 3.6 Corollary 12D and sanity at 13 stages

**Corollary 12D [PROOF, given Fang's Lemma 6, Lemma 8, Theorem 1].** No explicit 12-stage method of order 9 with D(1) has M = 0, z = 2 and W_3 = 0.

*Proof.* By (S6) the tableau is in (A2), (A1-live) or (A1-dead). The first two satisfy (H) and are empty by Theorem 12B. The third is empty by Theorem 12C. ∎

*Sanity.*
- Every contradiction passes through dim N_4^0 = 2. At 13 stages with dim D_4 = 4 it is 3.
- In the third set and the c6 = c12 set, Δ_2 sits on two stages of one node with opposite values, and Δ_3 is spread. That is the conclusion of Theorem 12A for the row ρ_2, without (H). The spread Δ_3 is what the third dimension allows; at 12 stages it is not available.
- Theorem 12B, case 3(ii), needs a 5-node aggregated rule. All 13-stage sets have at least 8 weighted nodes, so there is no conflict.
- Not calibrated: no 13-stage set has z = 2. The general identities (S2), (S4), (★) can be tested on any D(1) tableau; Script M does that.

### 3.7 Pointer for item E [SKETCH]

In any row of Fang's table with D(1) and dim D_4 = 4:
- dim N_4^0 = 2 and the trichotomy holds;
- (★) and the top identities hold wherever the weights above the stage in question are nonzero;
- Theorem 12C then excludes (A1-dead), and Theorem 12A gives the two-stage shape for ρ_2 in (A2) and (A1-live).

What is missing is a replacement for Lemma 11.2 and for lifting when W_3 ≠ 0. That is the place to start in E.

## 4. Computations to run

### Script M: algebra of section 3, and calibration of the standing facts on a stored tableau

**Purpose.**
- Part 1 repeats the hand eliminations of Lemma 12.1, Lemma 12.2 / Theorem 12C step 2, and Theorem 12A step 4.
- Part 2, with a JSON tableau as argument (keys "A", "b", "c"; any stored 13-stage set with D(1)), checks the identities that no 12-stage example can test: κ_4 ∈ N_4, Δ_r ∈ N_4, b∘d_4 ∈ N_4, and the top identities at p. It prints dim E_4, dim N_4, dim N_4^0 and the support of Δ_2.

```python
import sys, json
import sympy as sp

R = sp.Rational
# ---------- Part 1: algebra ----------
s4, s5, a54, g = sp.symbols('s4 s5 a54 g')
m1 = g**2/(2*s4); m2 = g**3/(3*s4)
sol = sp.solve([s5*m1 + a54*g, s5*m2 + a54*g**2], [s5, a54], dict=True)
print('L12.1 solutions (expect only s5 = a54 = 0):', sol)

S, T, bj, c, gam = sp.symbols('S T b_j c gamma')
st = sp.solve([S + T - bj*(1 - c), gam*S + T - bj*(1 - c**2)/2], [S, T], dict=True)[0]
print('T12C step 2, S =', sp.factor(st[S]), ' (expect b_j (1-c)^2 / (2 (1-gamma)))')

ga, gb, Xi, z = sp.symbols('gamma_a gamma_b Xi z')
gr = {r: sp.cancel(((1 - ga) - (1 - ga**r)/R(r))/(1 - ga)**2) for r in (2, 3, 4)}
print('g_r:', gr)
eqs = [S*(gb**(r - 1) - 1) - Xi*gr[r] for r in (2, 3, 4)]
G = sp.groebner(eqs + [Xi*(ga - 1)*z - 1], z, S, gb, Xi, ga, order='lex')
print('T12A step 4, Groebner basis with Xi != 0, gamma_a != 1 (expect [1]):', G.exprs)

# ---------- Part 2: calibration on a stored tableau ----------
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); cc = np.array(d['c'], float)
    n = len(cc); tol = 1e-8

    def basis(M):
        U, sv, _ = np.linalg.svd(M, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for a in range(1, deg):
            Ra = A @ E[a - 1]; Eb = E[deg - a]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))
    E4 = E[4]
    print('stages %d, dim E_4 = %d, dim N_4 = %d' % (n, E4.shape[1], n - E4.shape[1]))

    def Delta(r):
        return (b*cc**(r - 1)) @ A - b*(1 - cc**r)/r
    print('|Delta_1| =', np.abs(Delta(1)).max())
    Kc = 630*(cc**4 - 20/9*cc**3 + 5/3*cc**2 - 10/21*cc + 5/126)
    kap = b*Kc; kap[0] -= 1.0
    print('kappa_4 . E_4 (expect 0):', np.abs(kap @ E4).max())
    for r in (2, 3, 4):
        print('Delta_%d . E_4 (expect 0): %.2e, entry at last stage: %.2e'
              % (r, np.abs(Delta(r) @ E4).max(), abs(Delta(r)[-1])))
    d4 = A @ cc**3 - cc**4/4
    print('(b o d_4) . E_4 (expect 0):', np.abs((b*d4) @ E4).max())
    # N_4^0: rows of N_4 vanishing at the last stage
    U, sv, _ = np.linalg.svd(E4, full_matrices=True)
    N4 = U[:, E4.shape[1]:].T
    print('dim N_4^0 =', N4.shape[0] - (1 if np.abs(N4[:, -1]).max() > tol else 0))
    D2 = Delta(2); supp = [i + 1 for i in range(n) if abs(D2[i]) > tol]
    print('support of Delta_2 (1-based):', supp)
    print('nodes there:', [round(float(cc[i - 1]), 10) for i in supp])
    print('Delta_2 / b there:', [float(D2[i - 1]/b[i - 1]) if abs(b[i - 1]) > tol else None for i in supp])
    p = supp[-1] - 1
    print('nodes above p (expect all 1):', cc[p + 1:])
    gnum = {2: 0.5, 3: (2 + cc[p])/3, 4: (3 + 2*cc[p] + cc[p]**2)/4}
    for r in (2, 3, 4):
        print('top identity r=%d (expect 0): %.2e' % (r, Delta(r)[p] - b[p]*(1 - cc[p])**2*gnum[r]))
```

**Confirms.**
- Part 1 prints the single solution s5 = 0, a54 = 0; S = b_j(1 − c)²/(2(1 − γ)) up to arrangement of signs; g_r = 1/2, (γ_a + 2)/3, (γ_a² + 2γ_a + 3)/4; Gröbner basis [1].
- Part 2, on each known 13-stage set:
  - dim E_4 = 9, dim N_4 = 4, dim N_4^0 = 3;
  - all pairings at rounding level;
  - all nodes above p equal to 1;
  - the three top identities at rounding level;
  - in the third set, Δ_2 on stages 11 and 12 of one node with opposite values. The printed Δ_2/b shows whether the two weights are opposite as well; that is the 13-stage analogue of "b_j = −b_p" in Theorem 12A and is not forced there.

**Refutes.**
- A nonzero solution in L12.1 would reopen Lemma 12.1 and Theorem 12B, case 2.
- A Gröbner basis other than [1] would break step 4 of Theorem 12A and Lemma 11.5.
- On a stored tableau with D(1):
  - a nonzero pairing κ_4·E_4, Δ_r·E_4 or (b∘d_4)·E_4 would break (S2) or (★);
  - a node ≠ 1 above p, or a nonzero top identity, would break (S4) and with it Theorems 12A and 12C.

**Not covered.** The steps that use dim N_4^0 = 2 (Theorem 12A step 5, Theorem 12C steps 5–8, the count in Theorem 12B case 3(ii)) have no 13-stage analogue and rest on the proofs alone.

**Still pending.** Script I (session 8), Script J (session 9), Script K (session 10), Script L (session 11).


---

<!-- session 13, 2026-12-09 13:30, 12 min -->

## 1. STATE

**Headline.** With D(1), a 12-stage method of order 9 has dim D_4 = 3, whatever the zero weights are. This is Theorem 13A: a hand proof, nothing was run, and it needs a referee pass. The general form is dim D_4 ≤ s − 9 for s stages, which the known 13-stage sets meet with equality (dim D_4 = 4). The proof is short and self-contained apart from Butcher's bound and Fang's strict growth. It makes Theorems 12B and 12C unnecessary, and with them the lifting lemma, the measure ν and the Radau count.

**Notation.**
- N_j = Ann(E_j) (rows); 𝒩 = N_4^0 = rows of N_4 vanishing at stage s.
- κ_4 = b∘K(c) − e_1 with K = 630·D.
- u_r(x) = x^(r−1) − 1 and G_r(x) = (1 − x) − (1 − x^r)/r = (1 − x)²g_r(x), with g_2 = 1/2, g_3 = (2 + x)/3, g_4 = (3 + 2x + x²)/4.
- (T): with D(1), Δ_{r,i} = Σ_{l>i} b_l u_r(c_l) a_li + b_i G_r(c_i) for r = 2, 3, 4.
- (★): for w ∈ D_4, b∘w − (w_s/5)κ_4 ∈ 𝒩.
- "Weighted" means b_i ≠ 0; p = top(Δ_2).

**Established before this session** (unchanged): Theorem D; configuration (α) for M = 0, z = 1 (Script I pending); Theorem 8E; Theorem 9B; sessions 10–12.

**Established this session.**
- **Session 12 [CHECKED].** Lemmas 12.1, 12.2 and Theorems 12A, 12B, 12C, 12D hold. I rebuilt the cited session 10–11 statements from scratch, since their text is not in front of me. One implicit step is filled (at least six distinct nodes, needed for n_5 ≤ 2).
- **Fact U [PROOF].** For x ≠ 1 and y ≠ 1 the vectors u(y) and G(x) in R³ are independent.
- **Lemma 13.1 (column) [PROOF].** With D(1): if i is weighted, c_i ≠ 1 and Δ_{2,i} = Δ_{3,i} = Δ_{4,i} = 0, then the column masses S_x = Σ_{l>i, c_l=x} b_l a_li are nonzero for at least two values x ≠ 1.
- **Lemma 13.2 (pair) [PROOF].** If i ≠ i′ are weighted, not stage 1, share a node ≠ 1, and ρ(i)/b_i = ρ(i′)/b_i′ for all ρ ∈ 𝒩, then e_i − e_i′ ∈ 𝒩.
- **Theorem 13A [PROOF, given Butcher's bound and Fang's Theorem 1].** An s-stage explicit method of order 9 with D(1), b_s ≠ 0 and no two equal rows of A has dim 𝒩 ≥ 3, that is dim D_4 ≤ s − 9. At s = 12: dim D_2, D_3, D_4 = 1, 2, 3; dim E_2, E_3, E_4 = 4, 6, 8; dim N_4 = 4; dim 𝒩 = 3.
- **Corollary 13B [PROOF].** With D(1) at 12 stages:
  - (a) Corollary 1's hypothesis dim D_4 ≥ 4 never holds, so the concentrated shapes (third set, c6 = c12 set) have no 12-stage counterpart.
  - (b) Corollary 2's case is empty, by a second proof.
  - (c) W_3 = 0 forces b_4 = 0 or b_5 = 0, hence z ≥ 3.
  - (d) The row M = 0, z = 1 is exactly configuration (α). This cites session 4's reduction, not re-read here.
- **Lemma 13C (flag) [PROOF].** With dims 1, 2, 3 and m = number of node values on supp τ (all stages):
  - m ≥ 2 gives D_3 = span(τ, cτ), Aτ = α(c − c_2)τ and d_3 = (2c_2/3 + ε(c − c_2))τ;
  - m ≥ 3 gives D_4 = span(τ, cτ, c²τ) and τ = Q(c) on supp τ, with deg Q ≤ 2.
- **Corollary 13D [PROOF, with Fang's Theorem 1 and Theorem 3(2)].** For M = 0 with D(1):
  - m ≥ 3 forces W_4 = 0, z ≥ 4 and b_2 = b_3 = b_4 = 0;
  - m = 2 forces W_3 = 0, b_2 = b_3 = 0, z ≥ 3, dim W_4 ≤ 1 and c²τ ∈ span(τ, cτ);
  - m = 1 leaves τ on stages of node c_2 inside Z, with dim W_3 = 1.

**Where 12 stages is used.** Only in dim 𝒩 = s − 6 − dim D_4, and in irreducibility (Butcher: no 11-stage method, so no equal rows and b_12 ≠ 0). The argument forbids dim 𝒩 ∈ {1, 2}. At 13 stages it gives dim D_4 ≤ 4, which is attained. At 11 stages it gives dim D_4 ≤ 2, against strict growth, in line with Butcher under D(1).

**Agenda status.**
- A, B, C: settled, empty under D(1). There are now two proofs, which share Theorem 12A.
- D: settled. D2: unchanged; under D(1) the whole row M = 0, z = 1 is (α).
- E: in progress. Under D(1) every row has the minimal flag 1, 2, 3 and dim 𝒩 = 3. Rows M = 0, z ≥ 2 are split by m (Corollary 13D).
- F: unchanged (Theorem 13A needs D(1)). G: open.

**Where the next session should start.**
1. Referee Theorem 13A, in particular steps II.2 and II.3 and the treatment of zero-weight stages.
2. Item E, row M = 0, sub-case m ≥ 3 (W_4 = 0, b_2 = b_3 = b_4 = 0, z ≥ 4).
   - There E_4 restricted to J equals P_4(c): stage order 4 on at most 8 weighted stages.
   - 𝒩 is 3-dimensional and contains Δ_2, Δ_2C, Δ_2C², Δ_3, Δ_3C, Δ_4, Δ_2A.
   - Every w ∈ D_4 vanishes on J, so (★) gives nothing; work with N_5 and D_5 (dim D_5 ≥ 4, squeeze dim L_5 + dim D_5 ≤ 7).
   - Target: a level-5 analogue of Theorem 13A (is dim L_5 = 1 impossible?).
3. Then m = 2 (z = 3, Z = {2, 3, 4} or {2, 3, 5}, or z ≥ 4), then m = 1.

Pending scripts: I (session 8), M (session 12), N (this session). Scripts J, K, L check statements that Theorem 13A supersedes, so they have lower priority.

```json
{"session": 13, "item": "E", "verdict": "Session 12 re-derived, no error (cited session 10-11 lemmas rebuilt from scratch; one implicit step filled). New: Theorem 13A, with D(1) a 12-stage order-9 method has dim D_4 = 3 for every zero-weight pattern (general s: dim D_4 <= s-9, attained by all known 13-stage sets). Short proof: top identities at the two highest members of each carrier group plus the pair lemma force two equal rows. Consequences: Corollary 1's hypothesis is void under D(1); second proof that Corollary 2's case is empty; W_3 = 0 forces z >= 3; row M=0, z=1 is exactly (alpha); flag lemma splits M=0, z>=2 by the number m of node values of tau. Hand proofs, nothing run; one script given.",
 "status": {"A": "settled: empty under D(1) (two proofs)", "B": "settled: empty under D(1) (two proofs)", "C": "settled: empty under D(1) (two proofs)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: under D(1) the row M=0, z=1 is exactly configuration (alpha); Script I pending", "E": "in progress: with D(1) every row has dim D_2..D_4 = 1,2,3 and dim N_4^0 = 3 (Theorem 13A, needs referee); M=0, z>=2 split by m (Corollary 13D); no row closed yet beyond A-C", "F": "in progress: unchanged", "G": "open"},
 "next": "E", "all_settled": false}
```

## 2. Check of the previous session

Main claim of session 12: Corollary 12D, through Lemmas 12.1–12.2 and Theorems 12A–12C.

- **(S1)–(S6) [CHECKED].**
  - I redid the rank-2 statement on stages {4, 5}: with x = c_5/c_4, s_5/s_4 = 3x² − 2x³, a_54/c_4 = x³ − x², and the rank condition is −x²(x − 1)²/4 = 0. Both roots give a row equal to row 1 or row 4.
  - The case c_4 = 0 forces θ(1 + θ) = 0, and then row 3 equals row 1 or row 2.
  - The trichotomy is right. In (A2) the node part of Δ_2 with the lower top is dead. So p ∈ C_2 by construction, and the alternative "a = 1" in Theorem 12A never occurs.
- **Lemma 12.1 and Lemma 12.2 [CHECKED].**
- **Theorem 12A [CHECKED].** The elimination in step 4 gives γ′ = (1 + 2γ)/3 and then (γ − 1)² = 0. Steps 5 and 6 are correct.
- **Theorem 12B [CHECKED],** including the cited statements, which I rebuilt:
  - Lifting: on a node of J every factor of degree ≤ 3 is constant, and at most one factor has degree ≥ 4.
  - |C_1| = 3: the restriction of E_5 to C_1 is Ann(ρ_1), of dimension |C_1| − 1, and lies in span(1, η_1).
  - Non-carrier nodes are distinct: otherwise e_i − e_i′ ∈ N_5 with support off the carriers.
  - Case 3(i): ν has at most five atoms and mass 5b_12 at node 1.
  - Case 3(ii): k = 1/630 from stage 12, so b_i(c_i − 1)D(c_i) = ρ_i − δ_{i1}/630; aggregation gives the Radau rule with B_1 = 0, and the count is ≥ 11 > 10.
  - One implicit step filled: n_5 ≤ 2 needs dim P_5(c) = 6. Five node values in all would make the rule a 5-point rule of degree 8 containing 0, hence Radau, but c_12 = 1 is a node value and D(1) ≠ 0.
- **Theorem 12C [CHECKED].** Its remark that W_3 = 0 is not used is right. Section 3.3 below extends the proof to zero weights anywhere.
- **No error found.**

## 3. Work

### 3.1 Setting and standing facts

Setting: explicit, s stages, order ≥ 9, D(1), b_s ≠ 0, no two equal rows of A. For s = 12 the last two follow from Butcher's bound: an unused last stage, or two equal rows, give an 11-stage method of order 9. This is the content of Fang's Lemma 6 that is used. Then c_s = 1.

- **(F1) [CHECKED].** E_j = P_j(c) + D_j. Defects vanish at stage 1. For w ∈ D_j and v ∈ E_m with j + m ≤ 8, b·(w∘v) = 0.
- **(F2) [CHECKED].** Δ_r ∈ N_(8−r): for v of degree ≤ 8 − r with interpretation v̂, both terms of Δ_r·v equal ∫_0^1 v̂(t)(1 − t^r)/r dt. Also N_j·C ⊂ N_(j−1) and N_j·A ⊂ N_(j−1), and ρA vanishes at stage s.
- **(F3) [CHECKED].** The weighted stages have at least five node values. P_4(c) ∩ D_4 = 0, so dim E_4 = 5 + dim D_4 and dim N_4 = s − 5 − dim D_4.
- **(F4) [CHECKED].** κ_4 ∈ N_4.
  - ∫D = 1/5 − 5/9 + 5/9 − 5/21 + 5/126 = 1/630.
  - ∫tD = (42 − 112 + 105 − 40 + 5)/252 = 0.
  - K(0) = 25 and K(1) = 5.
  - Its entry at stage s is 5b_s ≠ 0, so dim 𝒩 = s − 6 − dim D_4.
  - Δ_2, Δ_2C, Δ_2C², Δ_3, Δ_3C, Δ_4 and Δ_2A lie in 𝒩, and Δ_2 ≠ 0 (by (T), below).
- **(T) [CHECKED].** Subtract Δ_{1,i} = 0 from Δ_{r,i}. G_r = (1 − x)²g_r was verified by expansion for r = 2, 3, 4.
- **Top [PROOF].** By (T) with r = 2 and downward induction: every weighted stage above p has node 1, and Δ_{2,p} = b_p(1 − c_p)²/2. So b_p ≠ 0 and c_p ≠ 1. If Δ_2 = 0, all weighted nodes would equal 1; so Δ_2 ≠ 0.

**Fact U [PROOF].** u(y) = (y − 1)(1, y + 1, y² + y + 1) and G(x) = (1 − x)²(1/2, (2 + x)/3, (3 + 2x + x²)/4). Proportionality needs y + 1 = 2(2 + x)/3 and y² + y + 1 = (3 + 2x + x²)/2. The first gives y = (1 + 2x)/3. The second then reads 26 + 20x + 8x² = 27 + 18x + 9x², that is (x − 1)² = 0. ∎

For y = x the first two components already suffice: their determinant is −(x − 1)⁴/6.

**Lemma 13.1 (column) [PROOF].** By (T), Σ_{x≠1} S_x u(x) = −b_i G(c_i), and the right side is nonzero. With no term this is false. With one term, u(x) would be parallel to G(c_i), against Fact U. ∎

**Lemma 13.2 (pair) [PROOF].** For w ∈ D_4, (★) at a weighted stage i ≠ 1 gives w_i = ρ(i)/b_i + (w_s/5)K(c_i) with ρ ∈ 𝒩. So w_i = w_i′. Polynomials in c agree at i and i′. Hence e_i − e_i′ kills E_4, and it vanishes at stage s because the common node is not 1. ∎

### 3.2 Theorem 13A: statement and reduction to two cases

**Theorem 13A [PROOF].** In the setting, dim 𝒩 ≥ 3.

Assume d = dim 𝒩 ∈ {1, 2} (d ≥ 1 because Δ_2 ≠ 0).

**Shape.** Δ_2, Δ_2C, Δ_2C² ∈ 𝒩, so Δ_2 sits on at most d node values. This counts all stages, zero-weight ones included.

- If Δ_2 sits on one node value and Δ_2A = 0: **Case I.** This is automatic when d = 1, since Δ_2A ∈ 𝒩 has a lower top.
- If Δ_2 sits on one node value and ρ_1 := Δ_2A ≠ 0 (so d = 2): 𝒩 = span(Δ_2, ρ_1) ⊂ N_5. By tops ρ_1A = 0. Since ρ_1C ∈ 𝒩, ρ_1 sits on one node value (session 12, (S6)). Put ρ_2 = Δ_2.
- If Δ_2 sits on two node values (d = 2): the node parts span 𝒩 = span(Δ_2, Δ_2C) ⊂ N_5. The map ρ ↦ ρA sends 𝒩 to itself and lowers tops. So the part ρ_1 with the lower top is dead and the other part ρ_2 has ρ_2A = βρ_1.

In the last two situations, **Case II**: 𝒩 = span(ρ_1, ρ_2), ρ_a ≠ 0 on one node value γ_a with support C_a, ρ_1A = 0, ρ_2A = βρ_1, and p is the top of C_2.

### 3.3 Case I is empty

Let C = supp Δ_2, on node γ = c_p ≠ 1.

- **I.1.** Let j* be the largest weighted stage outside C with node ≠ 1. It exists by (F3). Every weighted stage above j* lies in C or has node 1.
- **I.2.** (T) with r = 2 at j*, where Δ_2 vanishes: (γ − 1)S + b_j*(1 − c_j*)²/2 = 0 with S = Σ_{l∈C, l>j*} b_l a_{lj*}. So S ≠ 0. Column j* of Δ_2A = 0 reads Σ_{i∈C, i>j*} Δ_{2,i} a_{ij*} = 0. One member of C above j* would give a_{ij*} = 0 and S = 0. So at least two members of C lie above j*. Let j be the second-highest member of C; then j > j*.
- **I.3.** Column j of Δ_2A = 0 gives a_pj = 0. Every weighted stage above j other than p has node 1. By (T), Δ_{r,j} = b_j G_r(γ) and Δ_{r,p} = b_p G_r(γ) for r = 2, 3, 4. In particular b_j ≠ 0.
- **I.4.** Put Δ_r′ = Δ_r − 2g_r(γ)Δ_2 for r = 3, 4. Both lie in 𝒩 and vanish at j and p.
  - If Δ_3′ = Δ_4′ = 0, then Δ_2, Δ_3, Δ_4 vanish at j*. The weighted stages above j* with node ≠ 1 all have node γ, against Lemma 13.1.
  - For d = 1 this already ends the case: Δ_r′ ∈ span(Δ_2) vanishes at p, so it is 0.
- **I.5.** For d = 2: 𝒩 = span(Δ_2, ρ′) with ρ′ ≠ 0 one of the Δ_r′.
  - Every ρ ∈ 𝒩 has ρ(j)/b_j = ρ(p)/b_p, so by Lemma 13.2, e_j − e_p = xΔ_2 + yρ′.
  - If y = 0, then Δ_2 ∝ e_j − e_p and Δ_2A = 0 makes rows j and p of A equal. Excluded.
  - If y ≠ 0, then ρ′ is supported on C. So all of 𝒩 is supported on C, Δ_3 and Δ_4 vanish at j*, and Lemma 13.1 is contradicted as in I.4. ∎

This is Theorem 12C with zero weights allowed anywhere. The changes: "weighted" is inserted wherever a stage contributes to a column mass, and b_j ≠ 0 is read off I.3.

### 3.4 Case II is empty

Carriers are the stages of C_1 ∪ C_2.

- **II.1.** Let j* be the largest weighted non-carrier with node ≠ 1.
  - It exists and j* ≥ 2. Otherwise the weighted nodes lie in {0, γ_1, γ_2, 1}, against (F3).
  - Every weighted stage above j* is a carrier or has node 1.
  - Δ_2, Δ_3, Δ_4 ∈ 𝒩 vanish at j*. By Lemma 13.1: γ_1 ≠ γ_2, neither is 1, and S_a = Σ_{l∈C_a, l>j*} b_l a_{lj*} ≠ 0 for a = 1, 2.
  - (ρ_1A)_{j*} = 0 and (ρ_2A)_{j*} = βρ_1(j*) = 0. As in I.2, each C_a has at least two members above j*, at least one of them weighted.
- **II.2 (Theorem 12A, zero weights allowed).** Let j be the second-highest member of C_2; then j > j*.
  - (ρ_2A)_j = βρ_1(j) = 0 gives a_pj = 0.
  - The weighted stages above j are p, members of C_1, or have node 1. By (T): Δ_{r,p} = b_p G_r(γ_2) and Δ_{r,j} = S·u_r(γ_1) + b_j G_r(γ_2), with S = Σ_{l∈C_1, l>j} b_l a_lj.
  - Δ_r = x_rρ_1 + y_rρ_2, so Δ_{r,j} = λΔ_{r,p} with λ = ρ_2(j)/ρ_2(p) ≠ 0. Hence S·u(γ_1) = (λb_p − b_j)G(γ_2).
  - By Fact U both sides vanish: b_j = λb_p ≠ 0.
  - So every ρ ∈ 𝒩 has ρ(j)/b_j = ρ(p)/b_p (ρ_1 vanishes at both). By Lemma 13.2, e_j − e_p ∈ 𝒩. Its support lies in C_2, so it is a multiple of ρ_2.
  - Normalise ρ_2 = e_j − e_p. Then C_2 = {j, p}, λ = −1, b_j = −b_p, and row_j(A) − row_p(A) = βρ_1.
- **II.3 (new ending).** Let i ∈ C_1 with i > j*.
  - The weighted stages above i lie in C_1, are j or p, or have node 1. By (T):

    Δ_{r,i} = U_i u_r(γ_1) + V_i u_r(γ_2) + b_i G_r(γ_1),

    with U_i = Σ_{l∈C_1, l>i} b_l a_li and V_i = b_j a_ji + b_p a_pi (a_li = 0 for l ≤ i).
  - By II.2, V_i = −b_p(a_ji − a_pi) = −βb_pρ_1(i).
  - Also Δ_{r,i} = x_rρ_1(i). So with X_r = x_r + βb_p u_r(γ_2), which does not depend on i:

    ρ_1(i)·X = U_i u(γ_1) + b_i G(γ_1) in R³.

  - u(γ_1) and G(γ_1) are independent (Fact U). So b_i/ρ_1(i) is the same for every member of C_1 above j*.
  - By II.1 there are two such members, i_0 weighted and i_1. The common value is nonzero, so i_1 is weighted too.
  - Every ρ ∈ 𝒩 has ρ(i_0)/b_{i_0} = ρ(i_1)/b_{i_1} (ρ_2 vanishes on C_1). Both stages exceed j* ≥ 2 and have node γ_1 ≠ 1. By Lemma 13.2, e_{i_0} − e_{i_1} ∈ 𝒩. Its support lies in C_1, so it is a multiple of ρ_1.
  - Then ρ_1A = 0 makes rows i_0 and i_1 of A equal. Excluded. ∎

Cases I and II exhaust d ∈ {1, 2}. So dim 𝒩 ≥ 3, that is dim D_4 ≤ s − 9. At s = 12, Fang's Theorem 1 (strict growth, dim D_4 ≥ 3) gives equality. ∎

*Why this was missed.* Sessions 10–12 applied the top identity only at the top pair of the group containing p. The identity V_i = −βb_pρ_1(i) lets the same identity work inside C_1: the pair {j, p} acts on column i exactly through ρ_1(i).

### 3.5 Corollary 13B (12 stages, D(1))

- **(a) [PROOF].** dim D_4 ≥ 4 is impossible. So the hypothesis of Corollary 1 of the squeeze note is never met with D(1), and π_j = 0 for j ≤ 4 gives dim E_2, E_3, E_4 = 4, 6, 8.
- **(b) [PROOF].** In the case M = 0, z = 2, W_3 = 0, (S1) gives dim D_4 = 4. So the case is empty. This uses nothing of sessions 9–12 except Lemma 11.2 and Theorem 12A (= II.2).
- **(c) [PROOF].** Let W_3 = 0.
  - D_3 ⊂ R^Z has dimension 2, so dim W_4 = 3 − dim(D_4 ∩ R^Z) ≤ 1.
  - b_3 = 0: otherwise τ_3 = 0 and (Aτ)_3 = a_32τ_2 = 0 give a_32 = 0 and c_3 = 0, so row 3 equals row 1.
  - Suppose b_4 ≠ 0 and b_5 ≠ 0. Then τ_4 = τ_5 = 0 and (Aτ)_4 = (Aτ)_5 = 0 give a_i2 = θa_i3 at i = 4, 5, and stage order 3 holds there.
  - On stages 1..5, D_3 contains a multiple of e_3: Aτ = a_32τ_2e_3 there if a_32 ≠ 0; otherwise cτ − c_2τ = (c_3 − c_2)τ_3e_3, which is nonzero because a_32 = 0 with c_3 ∈ {0, c_2} gives an equal row.
  - So Ae_3 and d_4, restricted to {4, 5}, lie in the restriction of D_4. They have rank 2 there by the elimination of section 2.
  - That is dim W_4 ≥ 2, a contradiction. Hence b_4 = 0 or b_5 = 0, and z ≥ 3.
- **(d) [cited].** Row M = 0, z = 1: dim D_4 = 3, so session 4's reduction applies and the row is configuration (α). Session 4 was not re-read in this session.

### 3.6 Sanity

- 13 stages: the bound is dim D_4 ≤ 4, with equality in all six known sets (dim 𝒩 = 3 = dim L_4).
- 11 stages: dim D_4 ≤ 2 contradicts strict growth, in line with Butcher's theorem under D(1).
- The proof needs order 9 exactly where it uses Δ_4 ∈ N_4, κ_4 and (★), each of total degree 8. At order 7 the column lemma has only r ≤ 3 and the single-term equation has the solution x = (1 + 2c)/3. So there is no lower-order test.
- Not calibrated on any 12-stage object: none exists.

### 3.7 The minimal flag: start of item E

**Lemma 13C [PROOF].** Let dim D_2, D_3, D_4 = 1, 2, 3, and let m be the number of node values on supp τ, over all stages. τ_2 = −c_2²/2 ≠ 0, so c_2 is one of them.

- (a) If m ≥ 2: τ and cτ are independent in D_3, so D_3 = span(τ, cτ).
  - Aτ = l(c)τ with l linear. (Aτ)_2 = 0 gives l = α(c − c_2).
  - d_3 = l_3(c)τ. d_3(2) = −c_2³/3 gives l_3(c_2) = 2c_2/3.
  - Stage 3: a_32τ_2 = α(c_3 − c_2)τ_3.
- (b) If m ≥ 3: τ, cτ, c²τ are independent in D_4, so D_4 = span(τ, cτ, c²τ).
  - τ∘τ ∈ D_4 gives τ_i = Q(c_i) on supp τ with deg Q ≤ 2.
  - Every element of D_4, in particular d_4, A²τ and A(cτ), is (quadratic in c)·τ and vanishes off supp τ. ∎

**Corollary 13D [PROOF, with Fang's Theorem 1 and Theorem 3(2)].** Let M = 0 (τ ∈ R^Z) with D(1).

- m ≥ 3: D_4 ⊂ R^Z, so W_4 = 0. Hence z ≥ 4 and b_2 = b_3 = b_4 = 0. The weighted stages (at most 8) have stage order 4.
- m = 2: D_3 ⊂ R^Z, so W_3 = 0. Then b_2 = b_3 = 0, z ≥ 3 by 13B(c), and dim W_4 ≤ 1. If dim W_4 = 1, then D_4 ∩ R^Z = D_3, which contains c²τ.
- m = 1: τ sits on stages of node c_2 inside Z. D_3 ∩ R^Z ≠ D_3: otherwise W_3 = 0, 13B(c) gives z ≥ 3, and one needs a second defect of degree 3 inside R^Z. This is left open; for z = 1 it is (α).

**[CONJECTURE]** A level-5 analogue of Theorem 13A: with D(1) at 12 stages, dim D_5 = 4 (at 13 stages dim D_5 = 6 = s − 7). The tools would be N_5, the rows Δ_2, Δ_2C, Δ_3, Δ_2A, and (T) for r ≤ 3 only. So Fact U is not available in the same form, and a new column lemma is needed.

## 4. Computations to run

### Script N: algebra of Theorem 13A, and its general-s form on stored tableaux

**Purpose.**
- Part 1 repeats Fact U and the identity G_r = (1 − x)²g_r exactly.
- Part 2 takes a JSON tableau (keys "A", "b", "c") of any order-9 method with D(1): the 13-stage sets, and Verner's 16-stage methods if stored. It checks (T), κ_4 ∈ N_4, (★) on a computed basis of D_4, and prints dim D_2..D_4, dim 𝒩 and dim L_4. Theorem 13A predicts dim 𝒩 ≥ 3.

```python
import sys, json
import sympy as sp

R = sp.Rational
x, y, z = sp.symbols('x y z')

def u(t):
    return [t**(r - 1) - 1 for r in (2, 3, 4)]

def G(t):
    return [sp.expand((1 - t) - (1 - t**r)/R(r)) for r in (2, 3, 4)]

g = [R(1, 2), (2 + x)/3, (3 + 2*x + x**2)/4]
print('G_r - (1-x)^2 g_r (expect [0,0,0]):',
      [sp.simplify(G(x)[k] - (1 - x)**2*g[k]) for k in range(3)])
M = sp.Matrix([u(y), G(x)])
minors = [sp.factor(M[:, [i, j]].det()) for i, j in ((0, 1), (0, 2), (1, 2))]
print('2x2 minors of [u(y); G(x)]:', minors)
Gb = sp.groebner(minors + [(x - 1)*(y - 1)*z - 1], z, y, x, order='lex')
print('Fact U: Groebner basis with x != 1, y != 1 (expect [1]):', Gb.exprs)
print('y = x, first two components (expect -(x-1)^4/6):',
      sp.factor(sp.Matrix([u(x)[:2], G(x)[:2]]).det()))

if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); c = np.array(d['c'], float)
    n = len(c); tol = 1e-8

    def basis(Mx):
        U, sv, _ = np.linalg.svd(Mx, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    def null_right(Mx):
        U, sv, Vt = np.linalg.svd(Mx)
        rk = int((sv > tol*max(1.0, sv[0])).sum()) if sv.size else 0
        return Vt[rk:].T

    def rank(Mx):
        sv = np.linalg.svd(Mx, compute_uv=False)
        return int((sv > tol*max(1.0, sv[0])).sum())

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for a in range(1, deg):
            Ra = A @ E[a - 1]; Eb = E[deg - a]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))

    def Delta(r):
        return (b*c**(r - 1)) @ A - b*(1 - c**r)/r

    print('stages:', n, ' |Delta_1| (D(1), expect 0): %.2e' % np.abs(Delta(1)).max(),
          ' b_s = %.3e' % b[-1])
    rows_equal = [(i + 1, k + 1) for i in range(n) for k in range(i + 1, n)
                  if np.abs(A[i] - A[k]).max() < tol]
    print('pairs of equal rows of A (expect none):', rows_equal)

    D = {}
    for j in (2, 3, 4):
        T = np.array([(b*c**m) @ E[j] for m in range(j + 1)])
        D[j] = E[j] @ null_right(T)
        print('dim E_%d = %d, dim D_%d = %d' % (j, E[j].shape[1], j, D[j].shape[1]))
    E4 = E[4]
    print('max |w_1| over D_4 (expect 0): %.2e' % np.abs(D[4][0]).max())

    for r in (2, 3, 4):
        rhs = (b*(c**(r - 1) - 1)) @ A + b*((1 - c) - (1 - c**r)/r)
        print('(T) r=%d, max residual (expect 0): %.2e' % (r, np.abs(Delta(r) - rhs).max()))

    Kc = 630*(c**4 - 20/9*c**3 + 5/3*c**2 - 10/21*c + 5/126)
    kap = b*Kc; kap[0] -= 1.0
    print('kappa_4 . E_4 (expect 0): %.2e' % np.abs(kap @ E4).max())
    print('(star): max |(b o w) . E_4| over D_4 (expect 0): %.2e'
          % np.abs((b[:, None]*D[4]).T @ E4).max())

    U, sv, _ = np.linalg.svd(E4, full_matrices=True)
    N4 = U[:, E4.shape[1]:].T
    dimN0 = N4.shape[0] - (1 if np.abs(N4[:, -1]).max() > tol else 0)
    print('dim N_4 = %d, dim N_4^0 = %d  (Theorem 13A: >= 3;  s - 6 - dim D_4 = %d)'
          % (N4.shape[0], dimN0, n - 6 - D[4].shape[1]))
    L4 = np.array([Delta(2), Delta(2)*c, Delta(2)*c**2, Delta(3), Delta(3)*c, Delta(4)])
    print('dim L_4 = %d;  L_4 . E_4 (expect 0): %.2e' % (rank(L4), np.abs(L4 @ E4).max()))
    D2 = Delta(2)
    supp = [i + 1 for i in range(n) if abs(D2[i]) > tol]
    print('support of Delta_2:', supp, ' node values there:',
          sorted(set(round(float(c[i - 1]), 9) for i in supp)))
```

**Confirms.**
- Part 1: three zeros; a Gröbner basis [1]; the determinant −(x − 1)⁴/6.
- Part 2, on every stored order-9 tableau with D(1), b_s ≠ 0 and no equal rows:
  - (T), κ_4 and (★) residuals at rounding level;
  - dim N_4^0 = s − 6 − dim D_4;
  - dim N_4^0 ≥ 3 (for the 13-stage sets: dim D_2..D_4 = 1, 2, 4 and dim N_4^0 = 3).

**Refutes.**
- A Gröbner basis other than [1] breaks Fact U, and with it Lemma 13.1 and steps II.2 and II.3.
- A nonzero (T), κ_4 or (★) residual on a D(1) tableau breaks the standing facts.
- A tableau with D(1), b_s ≠ 0, no equal rows and dim N_4^0 ≤ 2 would be a counterexample to Theorem 13A.

**Not covered.** For the known 13-stage sets, dim N_4^0 = 3 already follows from the dimensions in section 4 of the brief, so Part 2 calibrates the identities and not the theorem. The steps that use dim 𝒩 ≤ 2 (the shape reduction, I.5, II.2, II.3) rest on the proof alone.

**Still pending.** Scripts I (session 8) and M (session 12). Scripts J, K, L (sessions 9–11) check statements that Theorem 13A supersedes.


---

<!-- session 14, 2026-12-09 13:49, 19 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof or a sketch.

- Theorem 13A (dim D_4 = 3 with D(1) at 12 stages) passes a line-by-line referee read.
- New tool, the low-stage rank lemma: in any explicit tableau with c_2 ≠ 0 and rows 1–4 of A distinct, D_3 has rank 2 on stages {2, 3} and D_4 has rank 3 on stages {2, 3, 4}. It uses no order condition, so it can be tested on the 13-stage sets.
- It gives proofs, inside this project, of the two parts of Fang's Theorem 3 used so far: W_3 = 0 ⇒ b_2 = b_3 = 0, and W_4 = 0 ⇒ b_2 = b_3 = b_4 = 0.
- At 12 stages with D(1), every defect of degree ≤ 4 is determined by its values at stages 2, 3, 4.
- First closed branch of item E: for m ≥ 3, the support T of τ contains {2, 3, 4} with distinct nodes and meets {5, 6}.

**Notation.** As in session 13: N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12 (dim 3); T = supp τ over all stages; m = number of node values on T. "Flag" means dim D_2, D_3, D_4 = 1, 2, 3.

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A, Corollary 13B, Lemma 13C, Corollary 13D.

**Established this session.**
- **Session 13 [CHECKED].** Fact U, (T), Top, Lemmas 13.1 and 13.2, the shape reduction, Cases I and II, 13B(c), 13C. No error.
- **[ERROR, minor]** The closing conjecture of session 13 misstates the level-5 analogue. By the pattern dim D_4 ≤ s − 9, it would be dim D_5 ≤ s − 7 = 5, not "dim D_5 = 4". No consequence; the conjecture stays open.
- **Lemma 14.1 (low-stage rank) [PROOF].** Any explicit tableau, c_2 ≠ 0, rows 1–4 of A pairwise distinct: rank of D_3 on {2, 3} is 2, rank of D_4 on {2, 3, 4} is 3.
- **Corollary 14.2 [PROOF].** For any s: W_3 = 0 ⇒ b_2 = b_3 = 0; W_4 = 0 ⇒ b_2 = b_3 = b_4 = 0.
- **Theorem 14A (determination) [PROOF, given the flag].** The restrictions D_3 → R^{2,3} and D_4 → R^{2,3,4} are bijective.
- **Corollary 14.3 [PROOF].** With the flag:
  - m ≥ 3 gives τ_2τ_3τ_4 ≠ 0 and c_2, c_3, c_4 pairwise distinct;
  - m = 2 gives τ_3 ≠ 0 and c_3 ≠ c_2;
  - for m ≥ 2, 4 ∈ T or 5 ∈ T.
- **Theorem 14B [PROOF].** Flag and m ≥ 3: 5 ∈ T or 6 ∈ T. For M = 0 this gives b_2 = b_3 = b_4 = 0, b_5 = 0 or b_6 = 0, and z ≥ 4, without Fang's Theorem 1 or 3(2).
- **Lemma 14.4 (m = 2 dichotomy) [PROOF].** Flag and m = 2: either τ is constant on each of its two node groups, or D_4 ⊂ R^T. In the second case {2, 3, 4, 5} ⊂ T, except possibly when c_3 = c_4 = 0 (not proved there).
- **Lemma 14.5 (rows M = 2) [PROOF, given Fang's Theorem 2].**
  - The two stages of each cancelling pair agree on every expression of degree ≤ 5 (any s, no D(1)).
  - With D(1) at 12 stages and both pair nodes ≠ 1: 𝒩 = span(ρ_2, ρ_1, ρ_1A), where ρ_a = e_{i_a} − e_{i_a′}.
  - Then either (i) ρ_1A is a dead single-node row, or (ii) (b∘τ)A is a multiple of ρ_1.

**Where 12 stages is used.** Lemma 14.1 and Corollary 14.2: nowhere. Theorems 14A, 14B and Lemma 14.4: only through dim D_4 = 3 (Theorem 13A).

**Sanity at 13 stages.** Our 8-parameter family has T = {2, 3, 4} and stages 5, 6 outside T. Theorem 14B does not exclude it: there dim D_4 = 4, d_4 ≠ 0 on stages ≥ 5, and the third moment equation of the proof (k = 3) is absent. That equation is exactly what 12 stages adds.

**Agenda status.**
- A, B, C, D: settled as before. D2: unchanged, (α) open.
- E: in progress.
  - M = 0, m ≥ 3: three branches left, by membership of 5 and 6 in T: (5 ∈ T, 6 ∈ T), (5 ∈ T, 6 ∉ T), (5 ∉ T, 6 ∈ T). In each, rows 2–6 are an explicit square system (section 3.4).
  - M = 0, m = 2: split by Lemma 14.4.
  - M = 0, m = 1 and rows M = 1: not touched.
  - Rows M = 2: reduced to dichotomy (i)/(ii) of Lemma 14.5.
- F: unchanged. G: open.

**Where the next session should start.**
1. Rows M = 2, branch (i). 𝒩 is spanned by three single-node rows ρ_2, ρ_1, R_1 = ρ_1A with R_1A = 0. Run step II.3 of Theorem 13A on supp R_1. The identity Σ_{l∈P_a} b_l a_li = b_{i_a}(ρ_aA)(i) makes the pairs act on column i through R_1(i), so b_i/R_1(i) is constant on the members of supp R_1 above j*. Missing: two members of supp R_1 above j*. The column lemma now allows three carrier nodes, so a finer count is needed. Also treat a pair at node 1.
2. Branch (ii): Σ_i b_iτ_i a_ij = 0 off the lower pair.
3. M = 0, m ≥ 3, branch (5 ∉ T, 6 ∈ T), which has the fewest unknowns.

Pending scripts: I (session 8), M (session 12), N (session 13), P (this session).

```json
{"session": 14, "item": "E", "verdict": "Theorem 13A re-derived line by line, no error (one slip in session 13's closing conjecture: the level-5 analogue is dim D_5 <= s-7 = 5). New: low-stage rank lemma (any explicit tableau: D_3 has rank 2 on stages {2,3}, D_4 rank 3 on {2,3,4}), which re-proves the used parts of Fang's Theorem 3(1),(2) and, with dim D_4 = 3, shows every defect of degree <= 4 is determined by stages 2-4. Consequences with D(1) at 12 stages: for m >= 3, supp tau contains {2,3,4} with distinct nodes and meets {5,6} (so M=0 gives z >= 4 without Fang); m = 2 dichotomy; in rows M=2 (given Fang's Theorem 2) each cancelling pair agrees to degree 5 and N_4^0 = span(rho_2, rho_1, rho_1 A) with a two-way split. Hand proofs, nothing run; one script given.",
 "status": {"A": "settled: empty under D(1) (two proofs)", "B": "settled: empty under D(1) (two proofs)", "C": "settled: empty under D(1) (two proofs)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged, configuration (alpha) open", "E": "in progress: Theorem 13A refereed; determination by stages 2-4; M=0, m>=3 cut to three branches by membership of stages 5, 6 in supp tau; m=2 split in two; rows M=2 reduced to dichotomy (i)/(ii); no further row closed", "F": "in progress: unchanged", "G": "open"},
 "next": "E", "all_settled": false}
```

## 2. Check of the previous session

Main claim of session 13: Theorem 13A (setting: explicit, s stages, order ≥ 9, D(1), b_s ≠ 0, no equal rows; then dim 𝒩 ≥ 3).

- **Standing facts [CHECKED].**
  - G_r = (1 − x)²g_r for r = 2, 3, 4, by expansion.
  - Fact U: proportionality forces y = (1 + 2x)/3 and then (x − 1)² = 0.
  - (T), by subtracting Δ_1 = 0.
  - Top, by downward induction from stage s.
  - κ_4 ∈ N_4, with entry 5b_s at stage s.
  - P_4(c) ∩ D_4 = 0. I used the direct argument: if p(c) = w with w a formal defect, then b·(p(c)∘(p(c) − w)) = ∫p² = 0.
- **Lemmas 13.1 and 13.2 [CHECKED].** Lemma 13.2 needs i, i′ ≠ 1 and ≠ s; both are secured where it is applied.
- **Shape reduction [CHECKED].**
  - "At most d node values" is right for d ≤ 2: three node values would make Δ_2, Δ_2C, Δ_2C² independent.
  - In the second situation ρ_1 = Δ_2A is single-node: ρ_1C ∈ 𝒩 has no Δ_2 component, because it vanishes at p.
  - That γ_1 ≠ γ_2 there is only obtained in II.1, from Lemma 13.1. The order of the argument is sound.
- **Case I [CHECKED],** steps I.1–I.5. In I.5 with y = 0 the pair has b_j = −b_p; the contradiction is still the equal rows.
- **Case II [CHECKED].**
  - II.2: all C_1 members lie below p, because top(ρ_1) < p; so the formula Δ_{r,p} = b_pG_r(γ_2) is right.
  - II.3: the fixed vector X is nonzero because one member i_0 is weighted. Hence the G-coefficient of X is nonzero and every member of C_1 above j* is weighted. Session 13 states this in one line; it is correct.
- **Corollary 13B(c) [CHECKED],** including the elimination −x²(x − 1)²/4 and the case c_4 = 0. The proof shows more than stated: D_3 cannot vanish on both stages 4 and 5 (used in Corollary 14.3).
- **Lemma 13C [CHECKED].**
- **[ERROR, minor]** The conjecture after Corollary 13D says "dim D_5 = 4 (at 13 stages dim D_5 = 6 = s − 7)". At s = 12 the expression s − 7 is 5. The squeeze gives dim D_5 ≤ 7 − dim L_5, so "dim D_5 ≤ 5" is the statement to aim at.

## 3. Work

### 3.1 The low-stage rank lemma

**Lemma 14.1 [PROOF].** Let (A, b, c) be explicit with c_2 ≠ 0 and rows 1, 2, 3, 4 of A pairwise distinct. Then the restriction of D_3 to stages {2, 3} is R², and the restriction of D_4 to stages {2, 3, 4} is R³.

*Proof, level 3.*
- τ_2 = −c_2²/2 ≠ 0, and Aτ has values (0, a_32τ_2) at stages 2, 3. If a_32 ≠ 0 the rank is 2.
- If a_32 = 0, then τ_3 = −c_3²/2 and cτ − c_2τ has values (0, (c_3 − c_2)τ_3). This is zero only if c_3 = 0 (row 3 = row 1) or c_3 = c_2 (row 3 = row 2).

*Proof, level 4.* Choose u², u³ ∈ D_3 with values (1, 0) and (0, 1) at stages 2, 3. Put x = u²_4, y = u³_4. Suppose the rank on {2, 3, 4} is < 3. Then every w ∈ D_4 satisfies w_4 = xw_2 + yw_3. Apply this to six elements of D_4:

- Au³, with values (0, 0, a_43): a_43 = 0.
- Au², with values (0, a_32, a_42): a_42 = y·a_32.
- cu² and cu³: x(c_4 − c_2) = 0 and y(c_4 − c_3) = 0.
- τ: with a_43 = 0 and a_42 = ya_32 this reads c_4² = xc_2² + yc_3². (†)
- τ²: τ_4² = xτ_2² + yτ_3².

Four cases:
- x = y = 0. Then c_4 = 0 and a_42 = a_43 = 0: row 4 = row 1.
- x ≠ 0, y = 0. Then c_4 = c_2 and a_42 = a_43 = 0: row 4 = row 2.
- x = 0, y ≠ 0. Then c_4 = c_3 and τ_4 = yτ_3.
  - If c_3 ≠ 0, (†) gives y = 1.
  - If c_3 = 0, then τ_3 = a_32c_2 ≠ 0 (else row 3 = row 1), and the τ² relation gives y² = y, so y = 1.
  - Either way a_42 = a_32, a_43 = 0, c_4 = c_3: row 4 = row 3.
- x ≠ 0, y ≠ 0. Then c_2 = c_3 = c_4, and (†) gives x + y = 1. The τ and τ² relations give xy(τ_2 − τ_3)² = 0. So τ_3 = τ_2, a_32 = 0, and row 3 = row 2.

Every case contradicts the hypothesis. ∎

**Corollary 14.2 [PROOF].** Under the hypotheses of Lemma 14.1, for any s:
- If W_3 = 0, every element of D_3 vanishes at weighted stages; the rank statement forces b_2 = b_3 = 0.
- If W_4 = 0, likewise b_2 = b_3 = b_4 = 0.

These are the first assertion of Fang's Theorem 3(1) and his Theorem 3(2). Corollary 13D no longer needs Theorem 3(2).

**Theorem 14A (determination) [PROOF, given the flag].** If dim D_3 = 2 and dim D_4 = 3 (12 stages with D(1), by Theorem 13A), the restrictions D_3 → R^{2,3} and D_4 → R^{2,3,4} are bijective. A defect of degree ≤ 4 that vanishes at stages 2, 3, 4 vanishes everywhere. So D_4 has a cardinal basis w², w³, w⁴ with w^a_k = δ_ak, and every linear relation among degree-4 defects that holds at stages 2–4 holds at all twelve stages.

**Corollary 14.3 [PROOF].** Assume the flag.
- (a) m ≥ 3: by Lemma 13C(b), D_4 = P_2(c)τ. Bijectivity on {2, 3, 4} means the matrix (τ_a c_a^k), a = 2, 3, 4, k = 0, 1, 2, is nonsingular. So τ_2τ_3τ_4 ≠ 0 and c_2, c_3, c_4 are pairwise distinct. In particular {2, 3, 4} ⊂ T.
- (b) m = 2: D_3 = span(τ, cτ) and bijectivity on {2, 3} give τ_2τ_3(c_3 − c_2) ≠ 0. So 3 ∈ T, and the two node values of T are c_2 and c_3.
- (c) m ≥ 2: 4 ∈ T or 5 ∈ T.
  - Otherwise D_3 = span(τ, cτ) vanishes at stages 4 and 5, and u³ = e_3 on stages 1..5.
  - D_4/D_3 has dimension 1, so the vectors (a_43, a_53) and (d_4(4), d_4(5)) are dependent.
  - Stage order 3 at stages 4, 5 with a_i2 = −(τ_3/τ_2)a_i3 then gives −x²(x − 1)²/4 = 0 with x = c_5/c_4, hence an equal row. This is the elimination of 13B(c), re-checked in section 2; it needs no weights.

### 3.2 m ≥ 3: stages 5 and 6 cannot both lie outside T

**Theorem 14B [PROOF].** Assume the flag and m ≥ 3. Then 5 ∈ T or 6 ∈ T.

*Proof.* Suppose T ∩ {1, ..., 6} = {2, 3, 4}. Every element of D_4 = P_2(c)τ vanishes off T. So for i ∈ {5, 6}:
- (a) τ_i = d_3(i) = d_4(i) = 0, that is Σ_j a_ij c_j^k = c_i^(k+1)/(k + 1) for k = 1, 2, 3;
- (b) (Aτ)_i = (A(cτ))_i = 0, that is Σ_{j=2..4} a_ij τ_j = Σ_{j=2..4} a_ij c_jτ_j = 0. Stage 5 does not contribute at i = 6, because τ_5 = 0.

By Corollary 14.3(a), condition (b) has a one-dimensional solution space: (a_i2, a_i3, a_i4) = θ_i ν, with ν_j = 1/(τ_j ∏_{k≠j}(c_j − c_k)) and all ν_j ≠ 0. Put m_k = Σ_j ν_j c_j^k.

*Row 5.* θ_5 m_k = c_5^(k+1)/(k + 1) for k = 1, 2, 3.
- If θ_5 = 0, then c_5 = 0 and row 5 = row 1.
- If θ_5 ≠ 0 and c_5 = 0, then m_1 = m_2 = m_3 = 0. With c_2 ≠ 0, distinct nodes and at most one of c_3, c_4 equal to 0, this forces two of the ν_j to vanish. Impossible.
- So θ_5 ≠ 0, c_5 ≠ 0 and m_k = c_5^(k+1)/((k + 1)θ_5).

*Row 6.* θ_6 m_k + a_65 c_5^k = c_6^(k+1)/(k + 1). Divide by c_5^(k+1) and put P = θ_6/θ_5, R = a_65/c_5, X = c_6/c_5:

  P/2 + R = X²/2,  P/3 + R = X³/3,  P/4 + R = X⁴/4.

The first two give P = 3X² − 2X³ and R = X³ − X². The third becomes X²(X − 1)² = 0.
- X = 0: θ_6 = a_65 = c_6 = 0, so row 6 = row 1.
- X = 1: θ_6 = θ_5, a_65 = 0, c_6 = c_5, so row 6 = row 5.

Both are excluded. ∎

**Consequences [PROOF].** For M = 0 and m ≥ 3, T ⊂ Z. So b_2 = b_3 = b_4 = 0, one of b_5, b_6 vanishes, and z ≥ 4. The theorem holds for every M; for M ≥ 1 the set T may contain weighted stages.

**What is left for m ≥ 3 [PROOF of the framing].** After rows 2–4 all the polynomial data of the flag are fixed: Q with τ = Q(c) on T, α, and the multipliers l_3, q_4, q_5 of d_3, d_4, A(cτ). Put φ_j = (1, c_j, c_j², c_j³, τ_j, c_jτ_j) ∈ R⁶. Every later row satisfies Σ_{j<i} a_ij φ_j = Ψ(c_i), where:
- for i ∉ T: Ψ_0(c) = (c, c²/2, c³/3, c⁴/4, 0, 0);
- for i ∈ T: Ψ_T(c) = (c, c²/2 + Q, c³/3 + l_3Q, c⁴/4 + q_4Q, α(c − c_2)Q, q_5Q).

Counts:
- Rows 2–4 leave four parameters: c_2, c_3, c_4, a_32, a_42, a_43, with two constraints (α and l_3 are fixed by stage 3 and must hold at stage 4).
- Row 5 imposes one constraint on them, after c_5 is spent.
- Row 6 then fixes c_6 up to finitely many values.

The three remaining branches are each such a system. Theorem 14B is the statement that the (∉, ∉) system has only degenerate solutions.

### 3.3 m = 2

**Lemma 14.4 [PROOF].** Assume the flag and m = 2. Let σ_2 and σ_3 be τ restricted to the stages of node c_2 and c_3 respectively. Both lie in D_3 = span(τ, cτ), by Corollary 14.3(b). Put

  e = τ_4² − τ_2σ_2(4) − τ_3σ_3(4).

So e = 0 if 4 ∉ T, and e = τ_4(τ_4 − τ_a) if stage 4 shares its node with stage a ∈ {2, 3}.

- (a) The vector τ² − τ_2σ_2 − τ_3σ_3 lies in D_4 and vanishes at stages 2, 3. If e = 0 it vanishes at stage 4 too, hence everywhere (Theorem 14A). Then τ = τ_2 on every T-stage of node c_2 and τ = τ_3 on every T-stage of node c_3.
- (b) If e ≠ 0, then 4 ∈ T and D_4 = span(σ_2, σ_3, τ²) ⊂ R^T.
  - Stages off T have stage order 4, and their rows are orthogonal to σ_2 and σ_3 separately, because Aσ_a ∈ D_4.
  - For M = 0 this gives W_4 = 0.
  - Then 5 ∈ T, unless c_3 = c_4 = 0. Proof: suppose 5 ∉ T, and say c_4 = c_2. Then a_53 = 0, a_52τ_2 + a_54τ_4 = 0, and (a_52 + a_54)c_2^k = c_5^(k+1)/(k + 1) for k = 1, 2, 3.
    - If c_5 ≠ 0, the ratios give c_2 = 2c_5/3 and c_2 = 3c_5/4.
    - If c_5 = 0, then a_52 + a_54 = 0, and with τ_4 ≠ τ_2 the row vanishes: row 5 = row 1.
  - The case c_4 = c_3 ≠ 0 is the same with stage 3 in place of stage 2.
  - The case c_4 = c_3 = 0 leaves a one-parameter row 5 with c_5 = 0. It is **not excluded here**.

With Corollary 13B(c), the row M = 0, m = 2 is cut into (a) "τ two-valued", with 4 ∈ T or 5 ∈ T, and (b) "D_4 ⊂ R^T", with b_2 = ... = b_5 = 0 outside the exceptional node pattern.

### 3.4 Rows M = 2

Fang's Theorem 2 (not checked): the weighted stages with τ ≠ 0 are two pairs P_a = {i_a, i_a′}, a = 1, 2. Each pair has a common node γ_a (γ_1 ≠ γ_2), a common value of τ, and opposite weights. Put ρ_a = e_{i_a} − e_{i_a′} and β_a = b_{i_a}τ_{i_a} ≠ 0.

**Lemma 14.5 [PROOF, given Fang's Theorem 2].**

- (a) Any s, no D(1): ρ_1, ρ_2 ∈ N_5. The two stages of each pair agree on every expression of degree ≤ 5.

  *Proof.* b∘τ = β_1ρ_1 + β_2ρ_2 annihilates E_6, and b∘cτ = γ_1β_1ρ_1 + γ_2β_2ρ_2 annihilates E_5 (order conditions of degree ≤ 8). Since γ_1 ≠ γ_2, both ρ_a lie in N_5. ∎

- (b) 12 stages, D(1), γ_1, γ_2 ≠ 1, pairs labelled so that i_a > i_a′ and i_2 > i_1. Put R_a = ρ_aA = row_{i_a} − row_{i_a′}. Then 𝒩 = span(ρ_2, ρ_1, R_1) and R_2 = xρ_1 + yR_1.

  *Proof.* R_a ∈ N_4, it vanishes at stage 12, and it is nonzero (no equal rows). Its top is below i_a. The three rows have tops i_2 > i_1 > t_3 = top(R_1), and dim 𝒩 = 3. R_2 has top below i_2. ∎

- (c) Dichotomy. Either (i) R_1A = 0 and R_1 sits on one node value, or (ii) β_1 + β_2y = 0, that is (b∘τ)A = β_2x ρ_1.

  *Proof.*
  - (b∘τ)A = β_2xρ_1 + (β_1 + β_2y)R_1 lies in N_5.
  - Its images under A and under C lie in 𝒩: (b∘τ)A² = β_2xR_1 + (β_1 + β_2y)R_1A and (b∘τ)AC = β_2xγ_1ρ_1 + (β_1 + β_2y)R_1C.
  - R_1A has top below t_3, and R_1C has top ≤ t_3. An element of 𝒩 with top ≤ t_3 is a multiple of R_1.
  - So (β_1 + β_2y)R_1A = 0 and (β_1 + β_2y)(R_1C − c_{t_3}R_1) = 0. ∎

In (ii): Σ_i b_iτ_i a_ij = 0 for every column j outside the lower pair. In (i): 𝒩 is spanned by three single-node rows with nilpotent action ρ_2 → xρ_1 + yR_1, ρ_1 → R_1 → 0.

**[SKETCH] towards closing (i).** For i ∈ supp R_1 above j*, with j* the largest weighted non-carrier of node ≠ 1, the identity (T) reads

  R_1(i)·X = U_i u(γ_3) + b_i G(γ_3),

with X independent of i. The reason: the pairs contribute b_{i_1}R_1(i)u(γ_1) + b_{i_2}yR_1(i)u(γ_2). So b_i/R_1(i) is constant there, and Lemma 13.2 would turn two such stages into equal rows. What is missing is the existence of two members of supp R_1 above j*. A pair at node 1 is also not treated.

### 3.5 Sanity

- Lemma 14.1 is a statement about every explicit tableau, so Script P can test it on all stored sets. Its proof is purely algebraic (no sign argument), so a Gröbner check applies.
- Theorem 14B at 13 stages: see the STATE. The proof uses dim D_4 = 3 twice: D_4 = P_2(c)τ, and d_4 = 0 off T.
- Lemma 14.5 cannot be calibrated: no known order-9 set has M = 2.

## 4. Computations to run

### Script P: Lemma 14.1 and Theorem 14B, exact; low-stage ranks on stored tableaux

**Purpose.**
- Part 1: the exceptional system of Lemma 14.1 has no solution with rows 1–4 distinct and c_2 ≠ 0. Each "rows differ" condition is a disjunction, so there are 32 Gröbner bases with the Rabinowitsch trick.
- Part 2: the elimination of Theorem 14B. The moments m_1, m_2, m_3 are kept as unknowns, which makes 18 bases.
- Part 3 (optional argument: a JSON tableau with keys "A", "b", "c"): dim D_3, dim D_4 and the ranks of D_3 on stages {2, 3} and of D_4 on stages {2, 3, 4}.

```python
import sys, json, itertools
import sympy as sp

def empty(eqs, nonzero, gens):
    zz = sp.Symbol('zz')
    G = sp.groebner(list(eqs) + [zz*sp.Mul(*nonzero) - 1], zz, *gens, order='grevlex')
    return G.exprs == [1]

# Part 1: Lemma 14.1, exceptional case (a43 = 0 already substituted)
c2, c3, c4, a32, a42, x, y = sp.symbols('c2 c3 c4 a32 a42 x y')
t2 = -c2**2/2
t3 = a32*c2 - c3**2/2
t4 = a42*c2 - c4**2/2
eqs1 = [a42 - y*a32, x*(c4 - c2), y*(c4 - c3),
        t4 - x*t2 - y*t3, t4**2 - x*t2**2 - y*t3**2]
eqs1 = [sp.expand(4*e) for e in eqs1]
alts1 = [[c3, a32],            # row 3 != row 1
         [c3 - c2, a32],       # row 3 != row 2
         [c4, a42],            # row 4 != row 1
         [c4 - c2, a42],       # row 4 != row 2
         [c4 - c3, a42 - a32]] # row 4 != row 3
res1 = [empty(eqs1, [c2] + list(ch), (x, y, a42, a32, c4, c3, c2))
        for ch in itertools.product(*alts1)]
print('Part 1: all 32 branches empty (expect True):', all(res1), len(res1))

# Part 2: Theorem 14B
P, R, X = sp.symbols('P R X')
sol = sp.solve([P/2 + R - X**2/2, P/3 + R - X**3/3], [P, R], dict=True)[0]
print('Part 2a: third equation (expect -X**2*(X - 1)**2/4):',
      sp.factor(sol[P]/4 + sol[R] - X**4/4))
m1, m2, m3, th5, c5, th6, a65, c6 = sp.symbols('m1 m2 m3 th5 c5 th6 a65 c6')
mm = {1: m1, 2: m2, 3: m3}
eqs2 = []
for k in (1, 2, 3):
    eqs2.append(sp.expand((k + 1)*(th5*mm[k]) - c5**(k + 1)))
    eqs2.append(sp.expand((k + 1)*(th6*mm[k] + a65*c5**k) - c6**(k + 1)))
alts2 = [[m1, m2],                      # nu has nonzero entries on three distinct nodes
         [th6, a65, c6],                # row 6 != row 1
         [th6 - th5, a65, c6 - c5]]     # row 6 != row 5
res2 = [empty(eqs2, [th5] + list(ch), (m1, m2, m3, th6, a65, c6, th5, c5))
        for ch in itertools.product(*alts2)]
print('Part 2b: all 18 branches empty (expect True):', all(res2), len(res2))

# Part 3: low-stage ranks on a stored tableau
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); c = np.array(d['c'], float)
    n = len(c); tol = 1e-8

    def basis(Mx):
        U, sv, _ = np.linalg.svd(Mx, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    def null_right(Mx):
        U, sv, Vt = np.linalg.svd(Mx)
        rk = int((sv > tol*max(1.0, sv[0])).sum()) if sv.size else 0
        return Vt[rk:].T

    def rank(Mx):
        sv = np.linalg.svd(Mx, compute_uv=False)
        return int((sv > tol*max(1.0, sv[0])).sum()) if sv.size else 0

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for a in range(1, deg):
            Ra = A @ E[a - 1]; Eb = E[deg - a]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))
    D = {}
    for j in (3, 4):
        Tm = np.array([(b*c**m) @ E[j] for m in range(j + 1)])
        D[j] = E[j] @ null_right(Tm)
    eq = [(i + 1, k + 1) for i in range(4) for k in range(i + 1, 4)
          if np.abs(A[i] - A[k]).max() < tol]
    print('stages:', n, ' c_2 = %.6f' % c[1], ' equal rows among 1..4 (expect none):', eq)
    print('dim D_3 = %d, rank on stages {2,3} = %d (expect 2)'
          % (D[3].shape[1], rank(D[3][[1, 2], :])))
    print('dim D_4 = %d, rank on stages {2,3,4} = %d (expect 3)'
          % (D[4].shape[1], rank(D[4][[1, 2, 3], :])))
    tau = A @ c - c**2/2
    T = [i + 1 for i in range(n) if abs(tau[i]) > tol]
    print('supp tau:', T, ' node values there:',
          sorted(set(round(float(c[i - 1]), 9) for i in T)))
```

**Confirms.**
- Part 1 prints True with 32 branches.
- Part 2a prints −X²(X − 1)²/4; Part 2b prints True with 18 branches.
- Part 3, on every stored tableau (the 13-stage sets, Verner's methods, lower-order tableaux too): ranks 2 and 3.

**Refutes.**
- A False in Part 1 gives a branch in which the exceptional system has a solution with distinct rows. Lemma 14.1 would fail, and with it Corollary 14.2, Theorem 14A and Corollary 14.3.
- A False in Part 2b breaks Theorem 14B.
- A stored tableau with distinct rows 1–4 and a rank below 2 or 3 in Part 3 is a counterexample to Lemma 14.1.

**Not covered.**
- The steps that use dim D_4 = 3 (Theorem 14A, the reduction to ν in Theorem 14B, Lemma 14.4) and Lemma 14.5 rest on the proofs alone. No 12-stage object and no M = 2 example exists to test them.
- The Gröbner computations work over the complex numbers, so "empty" there is stronger than what the real statement needs.

**Still pending.** Scripts I (session 8), M (session 12), N (session 13).


---

<!-- session 15, 2026-12-09 14:04, 16 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. The rows M = 2 of Fang's table (two cancelling pairs, z = 2 or 3) are empty under D(1), except for one configuration: the upper pair contains stage 12 and sits at node 1. The proof is short and does not use Theorem 13A or the dichotomy of Lemma 14.5.

**Notation.**
- N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12.
- In rows M = 2: pairs P_a = {i_a′ < i_a}, a = 1, 2, with i_1 < i_2, node γ_a, common τ-value τ_(a), weights B_a = b_{i_a} = −b_{i_a′}. Put ρ_a = e_{i_a} − e_{i_a′}, R_a = ρ_a A, β_a = B_a τ_(a).
- B = weighted stages with τ = 0 (pairwise distinct nodes); Z = zero-weight stages.
- H_r(x) = (1 − x) − (1 − x^r)/r = (1 − x)² h_r(x), with h = (1/2, (x+2)/3, (x²+2x+3)/4) for r = 2, 3, 4.
- ũ(x) = (1, x+1, x²+x+1), so x^(r−1) − 1 = (x − 1) ũ_r(x).

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A and corollaries; Lemma 14.1, Theorems 14A, 14B, Lemmas 14.4, 14.5.

**Established this session.**
- **Session 14 [CHECKED].** Lemma 14.1 (both levels, all four cases), Corollary 14.2, Theorem 14A, Corollary 14.3(a),(b), Theorem 14B (including the elimination −X²(X−1)²/4), Lemma 14.5(a)–(c). No error. Two remarks are in section 2.
- **Lemma 15.1 [PROOF, given Fang's Theorem 2; no D(1)].** In rows M = 2:
  - W_4 = span(1_{P_1}, 1_{P_2}), so every defect of degree ≤ 4 vanishes on B;
  - the stages of B have stage order 4 and their rows annihilate D_3;
  - stages 2, 3, 4 lie in Z ∪ P_1 ∪ P_2, at most one in each pair, so at least one of them has zero weight.
- **Lemma 15.2 [PROOF].** κ_4 = b∘K(c) − e_1 lies in N_4 for every method of order 9, where K is the degree-4 reproducing kernel at 0 on [0, 1]. K = 630·D (the Radau quartic), K(0) = 25, K(1) = 5. At 12 stages with c_12 = 1 this gives dim 𝒩 ≤ 3, from Lemma 14.1 alone.
- **Theorem 15A [PROOF, given Fang's Theorem 2 and Lemma 6].** A 12-stage method of order 9 with D(1) and M = 2 has stage 12 in a pair. If stage 12 is in no pair:
  - 𝒩 = span(ρ_2, ρ_1, R_1);
  - a 3-dimensional space of cubics p then satisfies an exact "column quadrature" on every column outside the pairs;
  - the two highest B-stages below stage 12 make that impossible (one 3×3 determinant, −(x−1)(x−y)²/24).
- **Lemma 15.3 [PROOF].** D_5 ∩ P_4(c) = 0 for any s. Hence, given strict growth (Fang's Theorem 1), N_5 ⊊ N_4.
- **Lemma 15.4 [PROOF].** In the remaining configuration P_2 = {p, 12} (c_p = 1, b_p = −b_12), with D(1):
  - (a) dim 𝒩 = 3 and dim(N_5 ∩ 𝒩) ≤ 2.
  - (b) Δ_2, Δ_3, Δ_4 vanish above w_1, the largest weighted stage with node ≠ 1, and equal b(1−x)²h(x) there.
  - (c) At least a 2-dimensional space of cubics has exact column quadrature off P_1. This is one dimension short of a contradiction by the argument of 15A.
  - (d) If w_1 ∈ B: 𝒩 = span(Δ_2, ρ_1, R_1), Δ_2 lives off P_1 on the single node c_{w_1}, and every other B-stage with node ≠ 1 lies below i_1.
  - (e) The row Φ′ = (1 − 25b_1)e_1 − Σ_{i∈B∖{1}} b_i K(c_i) e_i lies in 𝒩. It is zero only if B carries the left Radau rule with b_1 = 1/25.

**Where 12 stages is used.** Only in dim 𝒩 ≤ 3, that is 12 − 5 − dim D_4 − 1 ≤ 3. At 13 stages the same count gives dim 𝒩 ≤ 4 and only a 2-dimensional space of cubics, which is no contradiction. So the argument excludes nothing at 13 stages (where no M = 2 example is known anyway).

**Agenda status.**
- A, B, C, D: settled as before. D2: unchanged, (α) open.
- E: in progress.
  - Rows M = 2 with D(1): empty unless stage 12 is in the upper pair (Theorem 15A). That configuration is framed by Lemma 15.4 and is open.
  - M = 0, m ≥ 3: three branches (session 14), open.
  - M = 0, m = 2: split by Lemma 14.4, open.
  - M = 0, m = 1 and rows M = 1: not touched.
- F: unchanged. One remark for F: Lemma 15.1 and Lemma 14.5(a) need no D(1).
- G: open.

**Where the next session should start.**
1. The configuration of Lemma 15.4 (pair {p, 12} at node 1). Split by w_1 ∈ B or w_1 = i_1.
   - For w_1 ∈ B, use (d) and (e): Φ′ = aΔ_2 + bρ_1 + cR_1 gives R_1 explicitly on B (R_1(j) = −b_j K(c_j)/c off node c_{w_1}), unless c = 0, which is the Radau-locked case. Then the identity V_j = ωR_1(j) of section 3.4 becomes an explicit recursion down the B-stages.
   - For w_1 = i_1, start from Δ_·(i_1) = B_1(1−γ_1)²h(γ_1) and N_5 ∩ 𝒩 = span(ρ_1, Ψ).
2. Then try the mechanism of 15A (explicit rows filling 𝒩, then the top two B-stages) on rows M = 1. There b∘τ, (b∘τ)A, b∘τ² are explicit single-node rows of 𝒩.
3. M = 0, m ≥ 3, branch (5 ∉ T, 6 ∈ T).

Pending scripts: I (session 8), M (session 12), N (session 13), P (session 14), Q (this session).

```json
{"session": 15, "item": "E", "verdict": "Session 14 re-derived, no error. New: rows M=2 (given Fang's Theorem 2) are empty under D(1) unless stage 12 belongs to the upper pair (node 1). Proof: with stage 12 unpaired, N_4^0 = span(rho_2, rho_1, rho_1 A), so a 3-dim space of cubics has exact column quadrature off the pairs, and the two highest tau=0 weighted stages below stage 12 contradict it (determinant -(x-1)(x-y)^2/24). Also, without D(1): in rows M=2, W_4 = span of the two pair indicators, the other weighted stages have stage order 4, and stages 2,3,4 lie in Z or one per pair. Remaining configuration (pair {p,12}) framed by Lemma 15.4, open. Hand proofs, nothing run; one script given.",
 "status": {"A": "settled: empty under D(1) (two proofs)", "B": "settled: empty under D(1) (two proofs)", "C": "settled: empty under D(1) (two proofs)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged, configuration (alpha) open", "E": "in progress: rows M=2 with D(1) empty except the configuration 'stage 12 in the upper pair' (framed, open); M=0 m>=3 three branches open; M=0 m=2 split, open; M=0 m=1 and rows M=1 untouched", "F": "in progress: unchanged (Lemma 15.1 holds without D(1))", "G": "open"},
 "next": "E", "all_settled": false}
```

## 2. Check of the previous session

Main claims of session 14: Lemma 14.1, Theorems 14A and 14B, Lemma 14.5.

- **Lemma 14.1 [CHECKED].**
  - Level 3: τ_2 = −c_2²/2 ≠ 0 and Aτ = (0, a_32τ_2) on stages (2, 3). If a_32 = 0, then cτ − c_2τ = (0, (c_3 − c_2)(−c_3²/2)), which vanishes only when row 3 equals row 1 or row 2.
  - Level 4: I re-derived the six relations (a_43 = 0, a_42 = y a_32, x(c_4 − c_2) = 0, y(c_4 − c_3) = 0, (†), the τ² relation) and the four cases. In the last case the identity (xτ_2 + yτ_3)² − xτ_2² − yτ_3² = −xy(τ_2 − τ_3)² holds when x + y = 1.
- **Theorem 14A, Corollary 14.3(a),(b) [CHECKED].** A surjection between spaces of equal dimension. The proof does not need Fang for dim D_3 = 2: Lemma 14.1 gives dim D_3 ≥ 2 and dim D_4 − dim D_3 ≥ 1.
- **Theorem 14B [CHECKED].**
  - The solution space of (b) is the line θν.
  - Row 5: the case θ_5 ≠ 0, c_5 = 0 is simpler than written. m_1 = m_2 = m_3 = 0 is a Vandermonde system for (ν_j c_j) on three distinct nodes, so every ν_j c_j = 0, which contradicts c_2 ≠ 0.
  - Row 6: P = 3X² − 2X³, R = X³ − X², and the third equation is −X²(X − 1)²/4. Both roots give an equal row.
- **Lemma 14.5 [CHECKED],** parts (a), (b), (c). Remark: the hypothesis "γ_1, γ_2 ≠ 1" is only used as "stage 12 is in no pair". Part (c) uses nothing else from D(1) beyond dim 𝒩 = 3.
- Corollary 14.3(c) and Lemma 14.4 were not re-derived this session (not used below).
- No error found.

## 3. Work

### 3.1 Standing facts

**(★) [PROOF].** With D(1), for every column j and r = 2, 3, 4:

  Δ_r(j) = Σ_{i>j} b_i (c_i^(r−1) − 1) a_ij + b_j H_r(c_j).

This is Δ_r − Δ_1 with Δ_1 = 0. More generally, for p(t) = Σ_{r=1..4} p_r t^(r−1) put Δ_p = Σ p_r Δ_r. Then

  Δ_p(j) = Σ_i b_i p(c_i) a_ij − b_j ∫_{c_j}^1 p(t) dt.

Δ_p lies in N_4 (Δ_r annihilates E_(8−r), by the integration-by-parts argument of Lemma 8 extended to r = 3, 4). It vanishes at stage 12, because c_12 = 1.

**Lemma 15.2 (κ_4) [PROOF].** Let K be the polynomial of degree 4 with ∫_0^1 K p = p(0) for all p of degree ≤ 4. Then κ_4 = b∘K(c) − e_1 ∈ N_4.

*Proof.* For an expression v of degree ≤ 4 with interpretation v̂, the expression K(c)∘v has degree ≤ 8, so b·(K(c)∘v) = ∫K v̂ = v̂(0). And v_1 = v̂(0) for every expression, by induction on its construction: the vector 1 gives 1, products multiply, and (Av)_1 = 0 = (∫_0^t v̂)(0). ∎

K = Σ_{k≤4} (2k+1)(−1)^k P_k*(t) with P_k* the shifted Legendre polynomials. So K(1) = 1 − 3 + 5 − 7 + 9 = 5 and K(0) = 25. By Christoffel–Darboux K is proportional to (P_5* + P_4*)/t, so K = 630·D.

*Consequence [PROOF].* E_4 = P_4(c) ⊕ D_4 (session 14, check of 13A), and dim D_4 ≥ 3 by Lemma 14.1 with Fang's Lemma 6. So dim N_4 ≤ 4. With c_12 = 1 the entry κ_4(12) = 5b_12 is nonzero, hence dim 𝒩 ≤ 3. Theorem 13A is not needed for this inequality.

### 3.2 Rows M = 2: the weighted defect space (no D(1))

Fang's Theorem 2, as summarised in Appendix 1, is assumed: the pairs, γ_1 ≠ γ_2, distinct nodes on B, and z ∈ {2, 3}.

**Lemma 15.1 [PROOF, given Fang's Theorem 2].**

(a) W_4 = span(1_{P_1}, 1_{P_2}) on the weighted stages J.

*Proof.* On J the vectors τ and cτ are τ_(1)1_{P_1} + τ_(2)1_{P_2} and γ_1τ_(1)1_{P_1} + γ_2τ_(2)1_{P_2}, so W_4 contains both indicators. For the upper bound I re-derived Fang's Lemma 5.
- The form β(u, v) = Σ_J b_i u_i v_i is nondegenerate on R^J.
- W_4 is β-orthogonal to W_4 and to P_4(c)|_J (order conditions of degree 8).
- P_4(c)|_J has dimension 5 and meets W_4 in 0: if p(c) = w on J with w ∈ W_4, then ∫p² = β(p(c), w) = 0.
- So W_4 ⊂ (W_4 ⊕ P_4)^⊥ and 2 dim W_4 ≤ |J| − 5 ≤ 5, since z ≥ 2. Hence dim W_4 ≤ 2. ∎

(b) Every w ∈ D_4 vanishes on B. In particular τ = d_3 = d_4 = 0 on B (stage order 4), and (Aw)_i = 0 for i ∈ B and w ∈ D_3.

(c) Stages 2, 3, 4 lie in Z ∪ P_1 ∪ P_2, with at most one in each pair.

*Proof.* By Lemma 14.1, D_4 restricted to {2, 3, 4} is all of R³. A stage of B among them would give a zero coordinate. Two stages of one pair would give two equal coordinates. ∎

So at least one of b_2, b_3, b_4 vanishes, and B ∖ {1} ⊂ {5, ..., 12}.

### 3.3 Theorem 15A

**Theorem 15A [PROOF, given Fang's Theorem 2 and Lemma 6].** Let a 12-stage explicit method of order 9 satisfy D(1) and have M = 2. Then stage 12 belongs to a pair. So i_2 = 12, γ_2 = 1, and b_{i_2′} = −b_12.

*Proof.* Suppose stage 12 is in no pair. Then 12 ∈ B (b_12 ≠ 0, Lemma 6) and c_12 = 1.

*Step 1: 𝒩 = span(ρ_2, ρ_1, R_1).*
- By Lemma 14.5(a), ρ_1, ρ_2 ∈ N_5 ⊂ N_4, and they vanish at stage 12.
- R_1 = row_{i_1} − row_{i_1′} lies in N_4 (ρ_1 kills AE_4 ⊂ E_5). It vanishes at stage 12, is nonzero (Lemma 6), and is supported on columns < i_1.
- The tops are i_2 > i_1 > top(R_1), so the three rows are independent. By Lemma 15.2, dim 𝒩 ≤ 3.
- R_2 ∈ 𝒩 has top < i_2, so R_2 = xρ_1 + yR_1.

*Step 2: three cubics with exact column quadrature.* Call a column j *off* if j ∉ P_1 ∪ P_2 and j ≠ 12. For p ∈ P_3 and j off, split the sum in (★) over Z, the pairs and B:

  Δ_p(j) = B_1 p(γ_1) R_1(j) + B_2 p(γ_2) R_2(j) + Q_p(j),
  Q_p(j) := Σ_{i∈B, i>j} b_i a_ij p(c_i) − b_j ∫_{c_j}^1 p.

- The pair terms use b_{i_a′} = −b_{i_a} and the common node.
- By Step 1, Δ_p = λ_2(p)ρ_2 + λ_1(p)ρ_1 + λ_0(p)R_1 with λ_k linear in p. At an off column, ρ_1 = ρ_2 = 0 and R_2(j) = yR_1(j).
- Hence Q_p(j) = ℓ(p) R_1(j) for every off column j, with ℓ(p) = λ_0(p) − B_1p(γ_1) − yB_2p(γ_2), a linear functional on the 4-dimensional space P_3.
- So 𝒫 = ker ℓ has dimension ≥ 3, and 𝒫_0 = {p ∈ 𝒫 : p(1) = 0} has dimension ≥ 2. For p ∈ 𝒫_0, Q_p(j) = 0 at every off column.

*Step 3: the two highest B-stages.* |B| ≥ 5, since a rule exact to degree 8 needs five nodes. Let j* > j** be the two largest elements of B ∖ {12}, with nodes x = c_{j*} and y = c_{j**}. The nodes of B are distinct and c_12 = 1, so x ≠ 1, y ≠ 1, x ≠ y. Take p ∈ 𝒫_0. The term i = 12 drops out of Q_p because p(1) = 0.
- Column j*: b_{j*} ∫_x^1 p = 0.
- Column j**: b_{j*} a_{j*,j**} p(x) − b_{j**} ∫_y^1 p = 0.

On the 3-dimensional space {p ∈ P_3 : p(1) = 0} with basis t^(r−1) − 1 (r = 2, 3, 4), three functionals have coordinate vectors:
- p ↦ ∫_x^1 p: −(1−x)² h(x);
- p ↦ p(x): (x−1) ũ(x);
- p ↦ ∫_y^1 p: −(1−y)² h(y).

Now det[ũ(x); h(x); h(y)] = −(x − 1)(x − y)²/24.
- Subtracting the second row from the third leaves (y − x)·(0, 1/3, (x+y+2)/4), and the remaining 3×3 determinant is (x − 1)(x − y)/24.
- Checked at (x, y) = (0, 2): value 1/6. Checked at (2, 0): value −1/6.

So the three functionals are independent. The two conditions above are then independent as well (the second contains ∫_y^1 with coefficient b_{j**} ≠ 0), and their common kernel has dimension 1. This contradicts dim 𝒫_0 ≥ 2. ∎

**Remarks.**
- The proof uses D(1) (for (★) and c_12 = 1), Lemma 14.5(a), Lemma 14.1, Lemma 15.2, and from Fang: the pair structure, distinct nodes on B, Lemma 6. It does not use Theorem 13A, the dichotomy 14.5(c), or z ≤ 3.
- Session 14 planned to treat branches (i) and (ii) of Lemma 14.5 separately. That is no longer needed when stage 12 is unpaired.
- The mechanism is the one behind Theorem 13A. Once 𝒩 restricted to the off columns is one-dimensional, the columns of the two highest "ordinary" weighted stages must both integrate a 2-dimensional space of cubics from c_j to 1, and "Fact U" forbids it.

### 3.4 The remaining configuration: stage 12 in the upper pair

Setting: D(1), M = 2, P_2 = {p, 12}, γ_2 = 1, b_p = −b_12, γ_1 ≠ 1. Now 12 ∉ B, and B may contain one stage with node 1.

**Lemma 15.3 [PROOF].** For any s and order ≥ 9, D_5 ∩ P_4(c) = 0. So if D_5 ≠ D_4 (Fang's Theorem 1), then E_5 ≠ E_4 and N_5 ⊊ N_4.

*Proof.* Let p(c) = w ∈ D_5 with deg p ≤ 4.
- For k ≤ 3, c^k∘w is a defect of degree ≤ 8, so ∫t^k p = 0. Hence p = a·P_4*.
- Defects vanish at stage 1, so p(0) = a = 0.
- If E_5 = E_4 = P_4(c) ⊕ D_4, any w ∈ D_5 is p(c) + w_4. Then p(c) ∈ D_5, so p = 0 and w ∈ D_4. ∎

**Lemma 15.4 [PROOF, given Fang's Theorems 1, 2 and Lemma 6].** In the setting above:

(a) dim 𝒩 = 3 and dim(N_5 ∩ 𝒩) ≤ 2.
- ρ_1, R_1 and Δ_2 ∈ 𝒩. By (b) below, top(Δ_2) = w_1, and either w_1 > i_1, or w_1 = i_1 and dim 𝒩 = 3 by Theorem 13A.
- dim N_5 ≤ 3 by Lemma 15.3, and ρ_2 ∈ N_5 has ρ_2(12) = 1.

(b) Let w_1 be the largest weighted stage with node ≠ 1 (it exists and w_1 ≥ i_1). Put x = c_{w_1}. Then Δ_r(j) = 0 for j > w_1 and Δ_r(w_1) = b_{w_1}(1−x)² h_r(x), r = 2, 3, 4. So top(Δ_2) = top(Δ_4) = w_1, and w_1 ∈ B or w_1 = i_1.

*Proof.* In (★), a weighted stage i > j ≥ w_1 has c_i = 1. For j > w_1, either b_j = 0 or c_j = 1. ∎

(c) Call j *off* if j ∉ P_1 and j ≠ 12 (stage p is off). With Q_p as in 15A, Q_p|_off = [Δ_p − B_1p(γ_1)R_1 − B_2p(1)R_2]|_off lies in 𝒩|_off, which has dimension ≤ 2 because ρ_1 restricts to 0. So a subspace 𝒫 ⊂ P_3 of dimension ≥ 2 satisfies

  Σ_{i∈B, i>j} b_i a_ij p(c_i) = b_j ∫_{c_j}^1 p for all off j and all p ∈ 𝒫.

The right side is 0 for j ∈ Z and j = p. Running Step 3 of 15A on this gives no contradiction: 𝒫 is one dimension too small. The pair at node 1 contributes B_2p(1)R_2, and R_2 is a second independent row off P_1.

(d) If w_1 ∈ B, then:
- 𝒩 = span(Δ_2, ρ_1, R_1), with tops w_1 > i_1 > top(R_1);
- N_5 ∩ 𝒩 = span(Δ_2, ρ_1);
- Δ_2C = xΔ_2 + bρ_1, so Δ_2 vanishes at every stage outside P_1 whose node is not x;
- Δ_3 = (2(x+2)/3)Δ_2 + μρ_1;
- every B-stage with node ≠ 1 other than w_1 lies below i_1.

*Proof of the last point.* Let j_2 be the next B-stage with node y ≠ 1, and suppose j_2 > i_1.
- Then R_1(j_2) = ρ_1(j_2) = 0 and Δ_2(j_2) = 0 (node y ≠ x), so Δ_r(j_2) = 0 for r = 2, 3, 4.
- By (★), b_{w_1} a_{w_1,j_2}(x−1) ũ(x) + b_{j_2}(1−y)² h(y) = 0.
- ũ(x) ∝ h(y) forces x = (2y+1)/3 and then (y−1)² = 0 (Fact U). So b_{j_2} = 0, a contradiction. ∎

If w_1 = i_1, every B-stage with node ≠ 1 lies below i_1 by definition. So in all cases at most one B-stage with node ≠ 1 lies above i_1.

(e) Φ′ := 5b_12ρ_2 − κ_4 + B_1K(γ_1)ρ_1 = (1 − 25b_1)e_1 − Σ_{i∈B∖{1}} b_iK(c_i)e_i lies in 𝒩.
- The entries at p and 12 cancel because b_p = −b_12 and K(1) = 5.
- Φ′ kills quartics and sits on distinct nodes, so it is either zero or carried by at least six stages of B ∪ {1}.
- It is zero exactly when b_1 = 1/25 and the other nodes of B are the four roots of D. That needs |B| = 5, z = 3, and the left Radau rule on B.

**[SKETCH] of the next step.** For w_1 ∈ B, write Φ′ = aΔ_2 + bρ_1 + cR_1.
- If c ≠ 0, then R_1(j) = −b_jK(c_j)/c on the B-stages with node ≠ x, and R_1 = 0 on Z ∖ {1} and at p off node x. So in (★) the row R_1 is explicit. With V_j := Σ_{i∈B,i>j} b_ia_ij(c_i−1)ũ(c_i) + b_j(1−c_j)²h(c_j) one gets V_j = ωR_1(j) for a fixed ω ∈ R³. This is a triangular recursion for the entries a_ij (i, j ∈ B) with three unknown constants.
- If c = 0, Φ′ would sit on one node, so Φ′ = 0: the Radau-locked case.

Neither sub-case is finished.

### 3.5 Sanity

- **13 stages.** dim 𝒩 = 13 − 6 − dim D_4. With dim D_4 = 3 the space 𝒩 has dimension 4, 𝒩|_off has dimension up to 2, dim 𝒫_0 ≥ 1, and there is no contradiction. With dim D_4 = 4 (every known set) the argument of 15A would go through, and every known set has M = 0, so there is no conflict.
- **Lemma 15.2** can be tested on every stored order-9 tableau (Script Q, part 6): κ_4·E_4 = 0 and κ_4(s) = 5b_s.
- **Theorem 15A cannot be calibrated.** No order-9 tableau with M = 2 is known, and it rests on Fang's Theorem 2, which nobody in the project has checked.

## 4. Computations to run

### Script Q: the algebra of Theorem 15A, the kernel K, and κ_4 on stored tableaux

**Purpose.**
- Parts 1–3: the factorisations H_r = (1−x)²h_r, the determinant of Step 3, and Fact U.
- Part 4: Step 3 as an ideal-membership statement. The six top-two equations, with b_{j*} b_{j**} (1−x)(1−y)(x−y) ≠ 0, have no solution even over the complex numbers.
- Part 5: K reproduces at 0, K(0) = 25, K(1) = 5, K = 630·D.
- Part 6 (optional argument: a JSON tableau with keys "A", "b", "c"): κ_4 and Δ_2, Δ_3, Δ_4 annihilate E_4, and dim N_4.

```python
import sys, json
import sympy as sp

x, y, t = sp.symbols('x y t')
H = lambda r, z: (1 - z) - (1 - z**r)/sp.Integer(r)
h = lambda z: [sp.Rational(1, 2), (z + 2)/3, (z**2 + 2*z + 3)/4]
ut = lambda z: [sp.Integer(1), z + 1, z**2 + z + 1]

# Part 1
print('Part 1a (expect [0, 0, 0]):',
      [sp.expand(H(r, x) - (1 - x)**2*h(x)[r - 2]) for r in (2, 3, 4)])
print('Part 1b (expect [0, 0, 0]):',
      [sp.expand((x**(r - 1) - 1) - (x - 1)*ut(x)[r - 2]) for r in (2, 3, 4)])

# Part 2: determinant of Step 3
print('Part 2 (expect -(x - 1)*(x - y)**2/24):',
      sp.factor(sp.Matrix([ut(x), h(x), h(y)]).det()))

# Part 3: Fact U (u~(x) proportional to h(y) forces y = 1)
m1 = ut(x)[1]*h(y)[0] - ut(x)[0]*h(y)[1]
m2 = ut(x)[2]*h(y)[0] - ut(x)[0]*h(y)[2]
xs = sp.solve(m1, x)[0]
print('Part 3 (expect x = (2*y + 1)/3 and -(y - 1)**2/36):', xs, sp.factor(m2.subs(x, xs)))

# Part 4: the top-two system of Theorem 15A has no solution
b1, b2, a, R1, R2, w2, w3, w4, zz = sp.symbols('b1 b2 a R1 R2 w2 w3 w4 zz')
w = {2: w2, 3: w3, 4: w4}
eqs = []
for r in (2, 3, 4):
    eqs.append(sp.expand(12*(b1*H(r, x) - w[r]*R1)))                              # column j*
    eqs.append(sp.expand(12*(b1*a*(x**(r - 1) - 1) + b2*H(r, y) - w[r]*R2)))      # column j**
G = sp.groebner(eqs + [zz*b1*b2*(1 - x)*(1 - y)*(x - y) - 1],
                zz, w2, w3, w4, R1, R2, a, b1, b2, x, y, order='grevlex')
print('Part 4 (expect True):', G.exprs == [1])

# Part 5: the kernel K
K = sp.expand(sum((2*k + 1)*(-1)**k*sp.legendre(k, 2*t - 1) for k in range(5)))
D = t**4 - sp.Rational(20, 9)*t**3 + sp.Rational(5, 3)*t**2 - sp.Rational(10, 21)*t + sp.Rational(5, 126)
print('Part 5a (expect [1, 0, 0, 0, 0]):', [sp.integrate(K*t**m, (t, 0, 1)) for m in range(5)])
print('Part 5b (expect 25, 5, 0):', K.subs(t, 0), K.subs(t, 1), sp.expand(K - 630*D))

# Part 6: kappa_4 and the adjoint rows on a stored tableau
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); c = np.array(d['c'], float)
    n = len(c); tol = 1e-8

    def basis(Mx):
        U, sv, _ = np.linalg.svd(Mx, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for q in range(1, deg):
            Ra = A @ E[q - 1]; Eb = E[deg - q]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))
    E4 = E[4]
    Kf = sp.lambdify(t, K, 'numpy')
    kap = b*Kf(c); kap[0] -= 1.0
    print('stages:', n, ' dim E_4 =', E4.shape[1], ' dim N_4 =', n - E4.shape[1])
    print('D(1) residual:', np.abs(b @ A - b*(1 - c)).max(), ' c_s =', c[-1])
    print('kappa_4 on E_4 (expect ~0): %.2e' % np.abs(kap @ E4).max(),
          '  kappa_4(s)/b_s (expect 5 if c_s = 1): %.12f' % (kap[-1]/b[-1]))
    for r in (2, 3, 4):
        Dl = (b*c**(r - 1)) @ A - b*(1 - c**r)/r
        print('Delta_%d on E_4 (expect ~0): %.2e   at stage s: %.2e   max entry: %.2e'
              % (r, np.abs(Dl @ E4).max(), abs(Dl[-1]), np.abs(Dl).max()))
```

**Confirms.**
- Part 1: zeros. Part 2: −(x − 1)(x − y)²/24. Part 3: x = (2y+1)/3 and −(y − 1)²/36.
- Part 4: True.
- Part 5: [1, 0, 0, 0, 0], then 25, 5, 0.
- Part 6, on every stored order-9 tableau with D(1): κ_4 and Δ_2, Δ_3, Δ_4 vanish on E_4 to rounding, and κ_4(s)/b_s = 5. On the 13-stage sets dim N_4 = 13 − 5 − 4 = 4.

**Refutes.**
- A different determinant in Part 2, or False in Part 4, breaks Step 3 of Theorem 15A. Part 4 may be slow (11 variables); Part 2 alone carries the proof.
- A nonzero residual of κ_4 on E_4 in Part 6 breaks Lemma 15.2. The bound dim 𝒩 ≤ 3 would then fail, and with it Step 1 of 15A.

**Not covered.**
- Step 1 and Step 2 of Theorem 15A (the structure of 𝒩 from the pairs) and Lemmas 15.1, 15.3, 15.4 rest on the proofs alone, and on Fang's Theorem 2, Theorem 1 (strict growth) and Lemma 6. No 12-stage object and no M = 2 example exists to test them.

**Still pending.** Scripts I (session 8), M (session 12), N (session 13), P (session 14).


---

<!-- session 16, 2026-12-09 14:18, 14 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. The one configuration left open in rows M = 2 by session 15 (upper pair {p, 12} at node 1, with D(1)) is not closed, but it is reduced to four rigid top shapes. Two new tools do the work: every row of 𝒩 vanishes above w_1 (Theorem 16A), and a gauge lemma (16D) under which a zero-weight stage used equally by an unused pair can be deleted, contradicting Butcher's bound.

**Notation** (session 15's, plus):
- Setting (C): 12 stages, order 9, D(1), M = 2, Fang's Theorem 2, P_2 = {p, 12} at node 1, b_p = −b_12 = −B_2.
- P_1 = {i_1′ < i_1} at node γ_1 ≠ 1, weights ∓B_1; ρ_a, R_a = ρ_a A as before.
- w_1 = largest weighted stage with node ≠ 1, x = c_{w_1}; e = the B-stage with node 1, if there is one.
- 𝒩 = rows of N_4 vanishing at stage 12 (dim 3).
- P_3^0 = cubics q with q(1) = 0.
- Q_q(j) = Σ_{i∈B, i>j} b_i a_ij q(c_i) − b_j ∫_{c_j}^1 q.
- "Unused" = zero column of A. "Admissible reordering" = a permutation of the stages that keeps A strictly lower triangular.

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A; Lemma 14.1, Theorems 14A, 14B; Lemmas 15.1–15.4, Theorem 15A.

**Established this session.**
- **Session 15 [CHECKED]:** (★), Lemma 15.2, Lemma 15.1, Theorem 15A (all three steps, determinant recomputed), Lemmas 15.3, 15.4(a)–(e). No error; two small remarks in section 2.
- **Lemma 16.1 [PROOF].** On P_3^0, the map q ↦ (Q_q(j*), Q_q(j**)) at the two highest B-columns with node ≠ 1 has rank 2.
- **Theorem 16A [PROOF, given Fang's Theorem 2, Lemma 6].** In (C):
  - every row of 𝒩 vanishes at all stages above w_1;
  - 𝒩 restricted to the columns off P_1 is exactly 2-dimensional, with kernel ℝρ_1;
  - a row of 𝒩 that vanishes at j* and j** is a multiple of ρ_1.
- **Corollary 16B [PROOF].** The node-1 B-stage e, if any, lies below i_1. R_2(j) = 0 for j > w_1. Φ′ = 0 as soon as both top B-nodes are roots of D.
- **Lemma 16C [PROOF].** A set of zero-weight stages used only by one another can be deleted, which is impossible at 12 stages (Butcher). An unused stage can be moved to the last position.
- **Lemma 16D (gauge) [PROOF].** If both stages of P_2 are unused, every elementary weight of order ≤ 9 is unchanged when the same vector δ, with δ·1 = δ·c = 0, is added to both rows. The order conditions see the pair only through g = B_2 R_2 and σ = (Ac)_12.
- **Lemma 16F [PROOF].** If w_1 ∈ B, then a_{w_1,j} = 0 and R_2(j) = 0 for every i_1 < j < w_1. This comes from D(1) against Δ_2 at a zero-weight column, a factor 2 against a factor 1.
- **Theorem 16E (top shapes) [PROOF, given Fang's Theorem 2, Lemma 6, Butcher's bound].** Up to an admissible reordering, (C) is one of:
  - (I) p unused; stages (9, 10, 11, 12) = (i_1, w_1 ∈ B, p, 12); a_{12,11} = 0.
  - (II) p unused; (10, 11, 12) = (i_1 = w_1, p, 12); a_{12,11} = 0; all B-stages ≤ 9.
  - (III) p used; (10, 11, 12) = (i_1, w_1 ∈ B, 12); p ≤ 9; a_{11,10} = 0; a_{12,11} ≠ 0.
  - (IV) p used; (11, 12) = (i_1 = w_1, 12); p ≤ 10; a_{12,11} ≠ 0.
- **Proposition 16G [PROOF one direction, SKETCH converse].** Shapes (I), (II) are equivalent to a 10-stage tableau (A°, b°, c°) and one number σ, with g = b°(1−c°) − b°A° and explicit modified order conditions. B_2 and row 11 are pure gauge (9 free parameters).
- **Lemma 16H [PROOF].** If w_1 ∈ B: Δ_2 A = b′ρ_1; and if x ≠ γ_1, some zero-weight stage below w_1 has node x.

**Where 12 stages is used.** In dim 𝒩 ≤ 3 (Theorem 16A) and in "an 11-stage method of order 9 does not exist" (Lemma 16C). At 13 stages neither holds, so nothing here excludes a 13-stage method.

**Agenda status.**
- A, B, C, D: settled as before. D2: unchanged, (α) open.
- E: in progress.
  - Rows M = 2 with D(1): four shapes (I)–(IV), open.
  - M = 0 with m ≥ 3, M = 0 with m = 2: open, as in session 14.
  - M = 0 with m = 1, and rows M = 1: untouched.
- F: unchanged. Lemma 16D needs no D(1).
- G: open. Proposition 16G is a first concrete reduced system (10 stages plus one number).

**Where the next session should start.**
1. Shape (I). The data are R_2 = aΔ_2 + bρ_1 + cR_1 with a = 2/(B_2(1−x)) and c = −β_1/β_2; Δ_2 A = b′ρ_1; Q_q̂(j) = 0 on the B-columns below i_1 for q̂ = (t−1)(t−γ_1); a zero-weight stage at node x; rows 11, 12 in gauge. The columns j_2, j_3 (next two B-stages) and the stage order 4 of stage 10 should give a small explicit system.
2. Shape (II): N_5 ∩ 𝒩 = span(ρ_1, Ψ) and the onto map of Theorem 16A.
3. Shapes (III), (IV): find the analogue of the gauge for a used p, or show p is forced unused.
4. Then rows M = 1 by the mechanism of 15A/16A.

Pending scripts: I (session 8), M (12), N (13), P (14), Q (15), R (this session).

```json
{"session": 16, "item": "E", "verdict": "Session 15 re-derived, no error. New, rows M=2 with D(1) (given Fang's Theorem 2): in the remaining configuration (upper pair {p,12} at node 1) every row of N_4 vanishing at stage 12 vanishes above w_1; a node-1 B-stage lies below i_1; gauge lemma (an unused pair enters the order conditions only through B_2 R_2 and (Ac)_12), so zero-weight stages near the top are deletable (Butcher). Result: four rigid top shapes, (I) (9,10,11,12)=(i_1,w_1 in B,p,12), (II) (10,11,12)=(i_1,p,12), (III) (10,11,12)=(i_1,w_1 in B,12) with p used, (IV) (11,12)=(i_1,12) with p used; shapes I-II reformulated as a 10-stage tableau plus one number. Not closed. Hand proofs, nothing run; one exact script given.",
 "status": {"A": "settled: empty under D(1) (two proofs)", "B": "settled: empty under D(1) (two proofs)", "C": "settled: empty under D(1) (two proofs)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: unchanged, configuration (alpha) open", "E": "in progress: rows M=2 with D(1) reduced to four top shapes (I)-(IV), open; M=0 m>=3 three branches open; M=0 m=2 split, open; M=0 m=1 and rows M=1 untouched", "F": "in progress: unchanged (Lemmas 15.1, 16D hold without D(1))", "G": "open (Proposition 16G: first reduced system, for shapes I-II)"},
 "next": "E", "all_settled": false}
```

## 2. Check of the previous session

Main claim of session 15: Theorem 15A (with D(1) and M = 2, stage 12 is in a pair), with Lemmas 15.1–15.4.

- **(★) and Δ_p [CHECKED].** H_2 = (1−x)²/2, H_3 = (1−x)²(x+2)/3, H_4 = (1−x)²(x²+2x+3)/4, all recomputed. Δ_r ∈ N_{8−r} by integration by parts, for r ≤ 4.
- **Lemma 15.2 [CHECKED].** K(1) = 1 − 3 + 5 − 7 + 9 = 5 and K(0) = 25. dim N_4 = 12 − 5 − dim D_4 ≤ 4, and κ_4(12) = 5b_12 ≠ 0, so dim 𝒩 ≤ 3.
- **Lemma 15.1 [CHECKED].** The isotropy count 2 dim W_4 ≤ |J| − 5 ≤ 5; the consequences (b), (c) follow.
- **Theorem 15A [CHECKED].**
  - Step 1: the tops i_2 > i_1 > top(R_1) give independence, and R_2 has no ρ_2 component.
  - Step 2: the split of (★) over Z, the pairs and B is right.
  - Step 3: I recomputed the determinant. h(y) − h(x) = (y−x)(0, 1/3, (x+y+2)/4); the two minors are (1−x²)/4 and (1−x)/6; the total is (1−x)(x−y)²/24 = −(x−1)(x−y)²/24.
- **Lemma 15.3 [CHECKED].**
- **Lemma 15.4 [CHECKED],** parts (a)–(e), including Fact U (x = (2y+1)/3, then (y−1)² = 0).
- Two remarks, neither an error:
  - In (e), "sits on distinct nodes" assumes no B-stage shares node 0 with a zero-weight stage 1. Not used below.
  - In (d), the conclusion also holds for the node-1 B-stage (Corollary 16B(a) below).

No error found.

## 3. Work

Setting (C) throughout. From session 15 I use:
- ρ_1, ρ_2 ∈ N_5; R_1, R_2 ∈ 𝒩; dim 𝒩 = 3.
- Lemma 15.4(b): Δ_r(j) = 0 for j > w_1, and Δ_r(w_1) = b_{w_1}(1−x)²h_r(x).
- Lemma 15.4(d): if w_1 ∈ B then 𝒩 = span(Δ_2, ρ_1, R_1), N_5 ∩ 𝒩 = span(Δ_2, ρ_1), Δ_2 vanishes off P_1 at every node ≠ x, and the other B-stages with node ≠ 1 lie below i_1.
- Φ′ = e_1 − Σ_{i∈B} b_i K(c_i) e_i ∈ 𝒩.

### 3.1 The decomposition, and the two top B-columns

**(D) [PROOF].** For q ∈ P_3 and every column j:

  Δ_q(j) = B_1 q(γ_1) R_1(j) + B_2 q(1) R_2(j) + Q_q(j).

This is (★) split over Z, P_1, P_2 and B. For q ∈ P_3^0 the R_2 term drops. Also Δ_q = Σ_{r≥2} q_r Δ_r, because Δ_1 = 0.

**Lemma 16.1 [PROOF].** Let j* > j** be the two largest B-stages with node ≠ 1. They exist, because |B| ≥ 5 and the nodes of B are distinct. Put x* = c_{j*}, y* = c_{j**}. Then q ↦ (Q_q(j*), Q_q(j**)) has rank 2 on P_3^0.

*Proof.* B-stages above j* have node 1 and q(1) = 0, so:
- Q_q(j*) = −b_{j*} ∫_{x*}^1 q;
- Q_q(j**) = b_{j*} a_{j*,j**} q(x*) − b_{j**} ∫_{y*}^1 q.

By Step 3 of Theorem 15A the functionals ∫_{x*}^1, ev_{x*}, ∫_{y*}^1 are independent on the 3-dimensional space P_3^0 (determinant −(x*−1)(x*−y*)²/24, with x*, y* ≠ 1 and x* ≠ y*). Since b_{j*} and b_{j**} are nonzero, the two functionals above are independent. ∎

### 3.2 Theorem 16A

**Theorem 16A [PROOF, given Fang's Theorem 2 and Lemma 6].** In (C):

(a) every n ∈ 𝒩 has n(j) = 0 for all j > w_1;

(b) call j *off* if j ∉ P_1. Then μ: P_3^0 → 𝒩|_off, q ↦ Q_q|_off, is onto; dim 𝒩|_off = 2; ker μ is one-dimensional; and the kernel of the restriction 𝒩 → 𝒩|_off is ℝρ_1;

(c) a row of 𝒩 vanishing at j* and j** is a multiple of ρ_1.

*Proof.*
- **μ is well defined.** By (D), Q_q|_off = Δ_q|_off − B_1 q(γ_1) R_1|_off, which lies in 𝒩|_off. Since ρ_1|_off = 0, dim 𝒩|_off ≤ 2.
- **(b).** By Lemma 16.1, μ followed by evaluation at (j*, j**) has rank 2. So μ has rank 2, 𝒩|_off has dimension exactly 2, and ker μ equals the common kernel of the two functionals, which has dimension 1. The restriction 𝒩 → 𝒩|_off then has a 1-dimensional kernel, and it contains ρ_1.
- **(c).** If n ∈ 𝒩 vanishes at j*, j**, write n|_off = μ(q). Then q is in the common kernel, which is ker μ. So n|_off = 0 and n ∈ ℝρ_1.
- **(a), case w_1 ∈ B.** 𝒩 = span(Δ_2, ρ_1, R_1), and all three vanish above w_1 > i_1.
- **(a), case w_1 = i_1.** Let 𝒩_0 be the rows of 𝒩 vanishing above i_1.
  - It contains ρ_1, R_1 and every Δ_q with q ∈ P_3^0.
  - If 𝒩_0 ≠ 𝒩, then 𝒩_0 = span(ρ_1, R_1), so Δ_q = λ_1(q)ρ_1 + λ_0(q)R_1.
  - At off columns this gives Q_q(j) = ℓ(q)R_1(j) with ℓ(q) = λ_0(q) − B_1 q(γ_1).
  - On ker ℓ, of dimension ≥ 2, Q_q vanishes at j* and j**. That contradicts Lemma 16.1. ∎

**Corollary 16B [PROOF].**

(a) If a B-stage e with node 1 exists, then e < i_1. So B ∖ {w_1} lies below i_1, and the weighted stages above w_1 are exactly the members of P_2 above w_1.
- Φ′(e) = −5b_e ≠ 0.
- If w_1 = i_1: Φ′ vanishes above w_1 by 16A(a), so e < i_1.
- If w_1 ∈ B: Φ′ = aΔ_2 + bρ_1 + cR_1, and Δ_2(e) = ρ_1(e) = 0 (node 1 ≠ x). So R_1(e) ≠ 0, which needs e < i_1.

(b) R_2(j) = 0 for j > w_1.

(c) If K(x*) = K(y*) = 0, then Φ′ ∈ ℝρ_1 by 16A(c). Φ′ vanishes on P_1, so Φ′ = 0. That is the Radau-locked case: b_1 = 1/25 and B carries the left Radau rule.

### 3.3 Deleting stages, and the gauge of an unused pair

**Lemma 16C [PROOF].**

(a) Let U be a set of stages with b_j = 0 for j ∈ U and a_ij = 0 whenever j ∈ U, i ∉ U. Deleting U leaves an explicit method with the same elementary weights. A 12-stage method of order 9 has no such nonempty U (Butcher: order 9 needs 12 stages).

(b) An unused stage can be moved to the last position. Theorem 15A holds for every admissible ordering: the last stage is always in P_2.

**Lemma 16D (gauge) [PROOF; needs neither D(1) nor M = 2].** Let stages 11, 12 of a 12-stage tableau satisfy:
- both columns are zero (in particular a_{12,11} = 0);
- b_11 = −b_12 = −B_2;
- R_2 = row_12 − row_11 annihilates E_4;
- (Ac)_11 = (Ac)_12 =: σ.

Since 1 ∈ E_4, c_11 = c_12. Let δ be a vector on stages 1..10 with δ·1 = δ·c = 0. Adding δ to both rows 11 and 12 changes no elementary weight b·Φ_t with |t| ≤ 9.

*Proof.* Rows 1..10 are untouched and do not use stages 11, 12, so Φ_t is unchanged on stages 1..10. For t = [t_1, ..., t_m] with v_k = Φ_{t_k}:

  b·Φ_t = Σ_{i≤10} b_i Φ_t(i) + B_2 [Π_k (r_12·v_k) − Π_k (r_11·v_k)].

Σ_k |t_k| ≤ 8, so there are two cases.
- *All |t_k| ≤ 5.* Then v_k ∈ E_4 and R_2·v_k = 0. So r_12·v_k = r_11·v_k, before and after the shift (the shift keeps R_2), and the bracket is 0 both times.
- *Some |t_1| ≥ 6.* The other children have at most 2 vertices in all, so each other v_k is 1 or c. Their factors are r·1 = c_12 and r·c = σ, equal for the two rows and unchanged by δ. The bracket is (R_2·v_1) times a common unchanged factor. ∎

*Consequence.* In that situation, if a zero-weight stage j ≤ 10 is used only by stages 11, 12 and R_2(j) = 0, the method does not exist.
- The common entry α = a_{11,j} = a_{12,j} is removed by δ = −α e_j + δ′, with δ′ on columns 1, 2 (nodes 0 and c_2 ≠ 0) chosen so that δ·1 = δ·c = 0.
- Then stage j is unused with b_j = 0, and Lemma 16C(a) applies.

### 3.4 The factor-2 lemma

**Lemma 16F [PROOF].** In (C) with w_1 ∈ B: for every j with i_1 < j < w_1, a_{w_1,j} = 0 and R_2(j) = 0.

*Proof.*
- By 15.4(d) and 16B(a), the stages strictly between i_1 and w_1 lie in Z ∪ {p}. So b_j(1−c_j) = 0 and b_j H_2(c_j) = 0 there. The weighted stages above such j are w_1 and members of P_2.
- R_2 = aΔ_2 + bρ_1 + cR_1.
- At column w_1: D(1) gives B_2 R_2(w_1) = b_{w_1}(1−x), and Δ_2(w_1) = b_{w_1}(1−x)²/2. So a = 2/(B_2(1−x)).
- At column j, ρ_1 and R_1 vanish, and (★) gives Δ_2(j) = b_{w_1}(x−1)a_{w_1,j}. Hence R_2(j) = −2b_{w_1}a_{w_1,j}/B_2.
- D(1) at column j gives b_{w_1}a_{w_1,j} + B_2 R_2(j) = 0, that is R_2(j) = −b_{w_1}a_{w_1,j}/B_2.
- The two values agree only if a_{w_1,j} = 0. ∎

### 3.5 Theorem 16E: the top shapes

**Theorem 16E [PROOF, given Fang's Theorem 2, Lemma 6, Butcher's bound].** In (C), up to an admissible reordering, exactly one of (I)–(IV) of the STATE holds.

*Proof.* Split by whether p is unused.

**Class (U): p unused.** Reorder so that p = 11. Then a_{12,11} = 0 and Lemma 16D applies: R_2 ∈ N_4, and (Ac)_11 = (Ac)_12 because ρ_2 ∈ N_5.
- *Stage 10.* D(1) at column 10 reads B_2 R_2(10) = b_10(1−c_10).
  - If b_10 = 0: R_2(10) = 0 and stage 10 is used only by 11, 12. The consequence of 16D gives a contradiction.
  - If b_10 ≠ 0 and c_10 = 1: stage 10 is e, above w_1, against 16B(a).
  - So stage 10 is weighted with node ≠ 1, that is w_1 = 10.
- *If 10 = i_1:* shape (II).
- *If 10 ∈ B:* suppose i_1 < 9.
  - Stage 9 lies between i_1 and w_1, so it is in Z, since p = 11.
  - By 16F, a_{10,9} = 0 and R_2(9) = 0. So stage 9 has zero weight and is used only by 11, 12, equally.
  - The consequence of 16D gives a contradiction. So i_1 = 9: shape (I).

**Class (V): p used.**
- *Stage 11.* Suppose a_{12,11} = 0. Then column 11 is zero.
  - b_11 ≠ 0 by 16C(a).
  - D(1) gives b_11(1−c_11) = 0, so c_11 = 1, and 11 ∈ {p, e}.
  - e < i_1 excludes e, so 11 = p is unused, a contradiction.
  - Hence a_{12,11} ≠ 0. D(1) then gives b_11(1−c_11) ≠ 0, so 11 = w_1.
- *If 11 = i_1:* shape (IV).
- *If 11 ∈ B:* by 16F, a_{11,j} = 0 and R_2(j) = 0 for i_1 < j < 11.
  - Suppose p > i_1. The stages in (p, 11) are in Z with a_{12,j} = R_2(j) = 0. They are used only by one another, so by 16C(a) there are none, and p = 10. Then a_{11,10} = 0 and a_{12,10} = R_2(10) = 0, so p is unused, a contradiction.
  - So p < i_1. The stages in (i_1, 11) are in Z with a_{11,j} = 0 and a_{12,j} = R_2(j) = 0. By 16C(a) there are none, so i_1 = 10: shape (III). ∎

**Remarks.**
- In (I) and (III) the stages i_1, w_1 are adjacent, and all other B-stages (at least four, pairwise distinct nodes, possibly one at node 1) lie below i_1.
- In (I), positions 1..8 hold exactly i_1′, Z and B ∖ {10}. In (II), positions 1..9 hold exactly i_1′, Z and B.
- By 16C(b), the hypothesis "p used" in (III), (IV) is intrinsic.

### 3.6 Shapes (I), (II) as a 10-stage problem

**Proposition 16G.** Let a method be in class (U) with P_2 = {11, 12}. Let (A°, b°, c°) be stages 1..10, g = B_2 R_2 (a row on stages 1..10) and σ = (Ac)_12.

(a) [PROOF] g = b°(1−c°) − b°A°. This is D(1) at columns 1..10. Also g·1 = 0 automatically, g·c = −b°·τ° = 0, and g·Φ_s = 0 for |s| ≤ 5.

(b) [PROOF] For every tree t = [t_1, ..., t_m] with |t| ≤ 9:

  b°·Φ_t + ε(t) = 1/γ(t),

where ε(t) = 0 if all |t_k| ≤ 5, and ε(t) = σ^a g·Φ_{t_1} if |t_1| ≥ 6, with a ∈ {0, 1} the number of children equal to [•]. This is the computation in the proof of 16D.

(c) [SKETCH] Conversely, a 10-stage explicit tableau and a number σ satisfying (b), with g defined by (a) and g·c = 0, g·Φ_s = 0 for |s| ≤ 5, give a 12-stage method of order 9 with D(1). Take any B_2 ≠ 0, any row r with r·1 = 1 and r·c = σ, then row_11 = r, row_12 = r + g/B_2, b_11 = −B_2, b_12 = B_2. D(1) at columns 11, 12 holds because c_11 = c_12 = 1.

So class (U) has 9 gauge parameters (B_2 and r), and its content is 56 numbers (45 + 10 + 1) against the conditions (b). The trees with a child of at least 6 vertices are [s], [s,•], [s,•,•], [s,[•]]: 183 + 68 + 20 + 20 = 291 of the 486. For t = [s], condition (b) reads b°·((1−c)Φ_s) = 1/γ([s]).

### 3.7 More structure when w_1 ∈ B (shapes (I), (III))

**Lemma 16H [PROOF].** In (C) with w_1 ∈ B:

(a) Δ_2 A = b′ρ_1 for a constant b′.
- Δ_2 ∈ N_6, so Δ_2 A ∈ N_5 ∩ 𝒩 = span(Δ_2, ρ_1).
- top(Δ_2 A) < w_1 = top(Δ_2), so there is no Δ_2 component.

(b) (β_1R_1 + β_2R_2) = (b∘τ)A ∈ N_5 ∩ 𝒩. So in R_2 = aΔ_2 + bρ_1 + cR_1 one has c = −β_1/β_2 ≠ 0, and a = 2/(B_2(1−x)) by 16F.

(c) If x ≠ γ_1, some zero-weight stage below w_1 has node x.
- Δ_2 annihilates 1 and c, and it is carried by P_1 (node γ_1) and by the stages of node x outside P_1.
- So its sum over the node-x stages is zero.
- Δ_2(w_1) ≠ 0; the other node-x stages off P_1 are in Z (B has distinct nodes, P_2 has node 1) and lie below w_1 by 15.4(b).
- Then Δ_2′ = Δ_2 − Δ_2(i_1)ρ_1 is a zero-sum row of N_5 on node x, and Δ_2′A = b′ρ_1 − Δ_2(i_1)R_1.

(d) With q̂ = (t−1)(t−γ_1): Q_q̂(j) = 0 at every column j off P_1 with node ≠ x.
- Δ_2 and Δ_3 − (2(x+2)/3)Δ_2 = μρ_1 both vanish there.
- By (D), the combination q_3 − (γ_1 − m)q_2 = q̂, with q_2 = t−1, q_3 = (t−1)(t−m), m = (2x+1)/3, removes R_1.

In particular, at the highest B-column j_2 below i_1 (node y):

  b_{w_1} a_{w_1,j_2} (x−1)(x−γ_1) = b_{j_2} ∫_y^1 (t−1)(t−γ_1) dt.

### 3.8 Sanity

- **13 stages.** dim 𝒩 ≤ 4 there, so 16A fails as stated, and deleting a stage is no contradiction. Lemma 16D itself is stage-count free (its proof only counts vertices), and Script R tests it exactly at two scales.
- **Not calibrated.** No M = 2 tableau of order 9 is known, so 16A, 16B, 16E, 16F, 16H rest on the proofs and on Fang's Theorem 2, Lemma 6 and Butcher's bound.

## 4. Computations to run

### Script R: the gauge lemma 16D, exactly, at two scales

**Purpose.** Lemma 16D in scaled form: if the row difference R of an unused pair annihilates E_k, the common shift δ (δ·1 = δ·c = 0) changes no elementary weight for trees with at most k + 5 vertices. The script builds random rational tableaux with such a pair (no order conditions imposed) and compares all elementary weights before and after the shift.
- k = 1: trees up to 7 vertices.
- k = 4: the case used in Theorem 16E, trees up to 10 vertices, 19 base stages so that a nonzero R annihilating E_4 exists.

```python
import random
from fractions import Fraction as F
from functools import lru_cache
import sympy as sp

@lru_cache(None)
def forests(m):
    # multisets of rooted trees with m vertices in all; a tree is the sorted tuple of its
    # children, so the trees with n vertices are forests(n - 1)
    if m == 0:
        return ((),)
    out = set()
    for k in range(1, m + 1):
        for t in forests(k - 1):
            for f in forests(m - k):
                out.add(tuple(sorted(f + (t,))))
    return tuple(sorted(out))

def make_phi(A):
    s = len(A); memo = {}
    def phi(t):
        if t not in memo:
            v = [F(1)]*s
            for ch in t:
                w = phi(ch)
                v = [v[i]*sum(A[i][j]*w[j] for j in range(i)) for i in range(s)]
            memo[t] = v
        return memo[t]
    return phi

def null_vec(rows, rnd):
    M = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in r] for r in rows])
    ns = M.nullspace()
    assert ns, 'no null vector: use more base stages'
    v = sp.zeros(M.cols, 1)
    for n in ns:
        v += rnd.randint(1, 3)*n
    return [F(int(x.p), int(x.q)) for x in v]

def test(k, nb, nmax, seed):
    rnd = random.Random(seed)
    rq = lambda: F(rnd.randint(-4, 4), rnd.randint(1, 3))
    s = nb + 2
    A = [[F(0)]*s for _ in range(s)]
    for i in range(1, nb):
        for j in range(i):
            A[i][j] = rq()
    phi0 = make_phi([row[:nb] for row in A[:nb]])
    low = [t for n in range(1, k + 2) for t in forests(n - 1)]      # spans E_k
    R = null_vec([phi0(t) for t in low], rnd)                        # R annihilates E_k
    delta = null_vec([phi0(()), phi0(((),))], rnd)                   # delta.1 = delta.c = 0
    r = [rq() for _ in range(nb)]
    B2 = F(3, 7)
    b = [rq() for _ in range(nb)] + [-B2, B2]
    A1 = [row[:] for row in A]
    for j in range(nb):
        A1[nb][j] = r[j]
        A1[nb + 1][j] = r[j] + R[j]
    A2 = [row[:] for row in A1]
    for i in (nb, nb + 1):
        for j in range(nb):
            A2[i][j] += delta[j]
    p1, p2 = make_phi(A1), make_phi(A2)
    for n in range(1, nmax + 1):
        bad = 0
        for t in forests(n - 1):
            w1 = sum(b[i]*p1(t)[i] for i in range(s))
            w2 = sum(b[i]*p2(t)[i] for i in range(s))
            bad += (w1 != w2)
        print('k=%d  vertices=%2d  trees=%4d  changed weights=%d' % (k, n, len(forests(n - 1)), bad))

print('tree counts (expect 1 1 2 4 9 20 48 115 286 719):', [len(forests(n - 1)) for n in range(1, 11)])
test(1, 6, 7, 1)      # expect 0 changed up to 6 vertices, > 0 at 7
test(4, 19, 10, 2)    # expect 0 changed up to 9 vertices, > 0 at 10
```

**Confirms.**
- Tree counts 1, 1, 2, 4, 9, 20, 48, 115, 286, 719.
- k = 1: "changed weights = 0" for 1 to 6 vertices.
- k = 4: "changed weights = 0" for 1 to 9 vertices. This is Lemma 16D as used.
- A positive count at 7 vertices (k = 1) and at 10 vertices (k = 4) shows the bound k + 5 is sharp and that the test is not vacuous.

**Refutes.** Any changed weight at ≤ 6 vertices (k = 1) or ≤ 9 vertices (k = 4) breaks Lemma 16D. Shapes (I), (II), the step "w_1 = 10" and Proposition 16G would then fall. Theorem 16A and Lemma 16F would stand.

**Not covered.** Theorem 16A, Corollary 16B, Lemmas 16F and 16H and Theorem 16E beyond the gauge step are hand proofs; no M = 2 tableau exists to test them. The determinant they share with Theorem 15A is Part 2 of Script Q.

**Still pending.** Scripts I (session 8), M (12), N (13), P (14), Q (15).
