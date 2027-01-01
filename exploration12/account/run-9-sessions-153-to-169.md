# Notebook of the ninth Fable research run on order 9 with 12 stages (prepared 27 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md, 17 to 33 in ..\fable-12stage-2026-12-10\NOTEBOOK.md, 34 to 53 in ..\fable-12stage-2026-12-10-run3\NOTEBOOK.md, 54 to 62 in ..\fable-12stage-2026-12-11\NOTEBOOK.md, 63 to 82 in ..\fable-12stage-2026-12-11-run5\NOTEBOOK.md, 83 to 102 in ..\fable-12stage-2026-12-16\NOTEBOOK.md, 103 to 134 in ..\fable-12stage-2026-12-16-run7\NOTEBOOK.md and 135 to 152 in ..\fable-12stage-2026-12-17-run8\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the computations proposed in this run has been run.



---

<!-- session 153, 2026-12-27 21:04, 14 min -->

## 1. STATE

**Headline.** I ran nothing. The lead holds: **(X3e) is empty by Theorem 49A**, re-proved here from visible text as Theorem 153A, so row 8 is closed again. For (I5) I found why EN and EO broke down: on the twin set, (L3) and (E8) are consequences of the level-6 row equations (E5 to E7). The U-block gives nothing beyond (L1), (L2), (L4), and (I5) must be decided on the T-side.

**Established this session.**
- **R [CHECKED]:** 152.1, 152A, 152.2, Steps 1 to 3 of 152B; Steps 4 to 6 of 152B and 152.3 read only. One slip in 152.2(c): k_2 must be the highest weighted stage with node outside {y, 1}; as written the link is void if c_{k_2} = 1. All of 152.2, 152B and 152.3 is now vacuous (153B).
- **The lead [CHECKED]:** Lemma 42.1, Theorem 42B(a) to (c), Theorem 8E(a), (b), Theorem 49A. No error. 49A's only input I could not see (31A) is replaced by Lemma 152.1.
- **Theorem 153A [PROOF, given 13A, 26A, 27A(i),(ii), Lemma 6, Lemma 8]** (= 49A). 12 stages, order ≥ 9, D(1), shape (α3), any M:
  - dim D_5 = 5, π_5 = 1, dim E_5 = 10, n_5 = 2;
  - N_5 = span(Δ_2, cΔ_2, Δ_2A), and every row of N_5 vanishes at stage 12;
  - η_12 = 0 and 12 ∉ T, so D_4 = span(1_T, η, c∘η) vanishes at stage 12;
  - the ten vectors c^k (k ≤ 5), 1_T, η, c∘η, c²∘η are independent, so (Rad) never holds, and D_5 = Y ⊕ ℝ·c∘D(c).
- **Corollary 153B [PROOF].** In every row with m = 1 under D(1):
  - the exception of the Z′-count cannot occur, so |Z′| + 2·dim W_4 ≤ 6;
  - (X3e) is empty, because it needs η_12 = 5/ℓ(1) ≠ 0 (151.1(a));
  - second route: 151A Step 2 and 152.2(c) reach "Δ_2 on one node with Δ_2A = 0", which Lemma 42.1 forbids with five weighted nodes.
- **V [CHECKED / simplified].**
  - Row 8: 71.2(a), (b) re-derived. The chain 71.2, 71A, 72A, 72B, BW uses from 49A exactly N_5 ⊂ 𝒩, n_5 = 2 and q_12 = 0, all in 153A. It stands, and dim W_4 = 1 for |Z′| = 3 is forced.
  - (5-R) of row 15, 130A (12 ∈ T), the (Rad) cases of 130B and 135A/B, and 131.1(f) with 134A are each void in one line by 153A (frames as quoted in the verdicts). The earlier proofs are second routes; none is in doubt.
  - W2.5 and W1.5 corrected (section 3.4).
- **Proposition 153C, row 22, (I5).**
  - (a) [PROOF] On root quadruples of m_λ, (L4) implies (L3): the linear forms satisfy L3 = κ·L4. This is EN's |Det_A| = |Det_B|.
  - (b) [PROOF] (E8) is equivalent to (E4) = (L3), given (E5) to (E7). So rank(E4, …, E8) ≤ 3 and every 5 × 5 minor of (E1, E4, …, E8) vanishes identically. This is EO's zero eliminants.
  - (c) [SKETCH] Every column statement at the columns u_1, u_2, u_3, 10 follows from the level ≤ 6 row equations of the U-rows: D(1), Δ_2 = 0, Δ_3 = β_3R, Δ_4 = (β_4 + β_4′c)R, RA = β(c − y)R. So (Θ_3), (Θ_4), the row-12 reserve and the 3:2 link are all dependent.
  - Consequence: the pattern-independent system of (I5) is exactly Det_B = 0. Its solutions are EN's 18 points, and it cannot decide (I5).
  - [CHECKED] Negative coordinates are admissible: 140A asks only for distinct real roots outside {0, 1}.

**Status by row.**
- Empty by proof: rows 1, 4, 6, 10, 20b; row 2 for 3 ≤ M ≤ 7 and for M = 2 with m ≥ 3.
- Empty with exact last step: rows 5, **8 (no gap left)**, 9, 11, 12, 19, 20a, 21.
- Last step on numbers: rows 7, 13, 14, 15, 16, 18. Row 17: exactness not stated.
- **Open: row 22 at (I5).** No candidate method; the 18 points satisfy only the U-block.
- Cited: Butcher's bound; Fang's Theorem 2 in three places. Row 23 is outside this run.

**Agenda.**
- Item 1 (R, E for (X3e)): settled.
- Item 2: void.
- Item 3 (V): settled.
- Item 4 ((I5)): in progress. The dependence is explained; an independent condition is not yet found.
- Items 5 to 9: as before.

**Plan (19 sessions left after this one).**
- 154 to 157: (I5).
- 158: interim G.
- 159 to 161: H.
- 162 to 169: W, starting with the part on row 8.
- 170: reserve.
- 171, 172: final G.

**Where session 154 starts.**
1. Write 153C(c) in full; the proof is the pairing Δ_r·(ψ(c)∘v) in section 3.5.
2. The T-side. T = {2, 3, 4, r, t, 11}, τ = Q(c) on T, and Q is known up to scale at each of the 18 points. Re-derive from 20.1(a) the level-3 and level-4 row system on T-rows, with constants read off stages 2, 3, 4:
   - d_3 = ℓ_3(c)∘τ and Aτ = ℓ_A(c)∘τ, with ℓ_3(c_2) = 2c_2/3 and ℓ_A(c_2) = 0;
   - d_4 and A(c∘τ) in τ∘P_2(c).
3. The off-T row u_1 sees only T-columns. Its measure μ on the T-nodes below satisfies ∫g dμ = ∫_0^p g for g ∈ t·P_2 and ∫Q dμ = 0. Count per pattern (r, t): for u_1 = 5 this is one condition on (c_2, c_3, c_4).
4. T°-columns (139.3) and the rows g and 11 (V_g = V_11 on E_6). Check each for duality before counting it.
5. Then one script at the 18 points.

```json
{"session": 153, "item": "R+E+V",
 "verdict": "Row 8, leaf (X3e) (M = 0, m = 1, |Z'| = 3, dim W_4 = 2, exception b_1 = 1/25): EMPTY. The lead was refereed line by line and stands: Lemma 42.1, Theorem 42B (a)-(c), Theorem 8E (a),(b), Theorem 49A re-derived, no error. Theorem 153A (= 49A, proved from visible text; 31A replaced by Lemma 152.1; given 13A, 26A, 27A(i),(ii), Lemma 6, Lemma 8): at 12 stages with D(1) in shape (alpha3), any M: dim D_5 = 5, pi_5 = 1, n_5 = 2, N_5 = span(Delta_2, c Delta_2, Delta_2 A) vanishes at stage 12, hence eta_12 = 0, 12 not in T, D_4 vanishes at stage 12, the Z'-count has no exception, and (Rad) never holds. (X3e) needs eta_12 = 5/l(1) != 0 (151.1(a)): contradiction. Second route: 151A/152.2 reach a dead single-node Delta_2, which Lemma 42.1 forbids. Session 152 checked (152.1, 152A, 152.2, Steps 1-3 of 152B; slip: k_2 must be off node 1); 152.2, 152B, 152.3 are now vacuous. V: row 8's chain 71.2, 71A, 72A, 72B, BW stands (71.2(a),(b) re-derived; it uses exactly N_5 in N^0, n_5 = 2, q_12 = 0); (5-R) of row 15, 130A, the (Rad) cases of 130B/135A/135B and 131.1(f)+134A are void in one line by 153A, none in doubt; W2.5/W1.5 corrected. Row 22, leaf (I5): Proposition 153C explains EN and EO: on root quadruples of m_lambda the level-6 row equations (E5-E7) imply (L3) = (E4), and (E8) is equivalent to (E4) (proof by the six-node rule and int Z_2 (t-1)(t-y) = 0); sketch: every column equation at the U-columns follows from the U-rows, so the backup equations of 140/141 are all dependent and the pattern-independent system is exactly Det_B = 0 (EN's 18 points). (I5) stays OPEN and must be decided on the T-side. Script EX: Lemma 42.1 at s = 3, 4 by Groebner bases, 42B(a) on order-4 methods, L3 proportional to L4 on twin quadruples at 60 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 152", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)", "E": "in progress: (X3e) empty by 153A (= 49A), row 8 closed (exact last step BW); row 21 closed (EK, EL, EU); open: row 22 residual (I5), U-block exhausted (153C), T-side next", "F": "open: c_12 != 1; outside this run", "G": "issued in full in session 147; interim at 158, final in 171-172", "H": "as in 147: cited are Butcher's bound and Fang's Theorem 2 in (F2-i), (F2-ii), (F2-iii); work planned for 159-161", "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)", "V": "settled for the lead: row 8 chain stands; (5-R), 130A, 130B, 134A, 135A/B simplified by 153A, none in doubt; W2.5 and W1.5 corrected", "W": "in progress: W1 (149), W2 (150) written, W2.5 consequence list corrected in 153; row-8 part next after (I5)"},
 "next": "E: (I5) on the T-side (154): 153C(c) in full, T-row system at levels 3-4, row u_1, T-columns; then one script at the 18 points",
 "all_settled": false}
```

## 2. Check of the previous session

**152.1 [CHECKED].**
- H_0(2u) = (32/5 − 12 + 16/3)u⁵ = −4u⁵/15.
- v³ vanishes on stages ≤ 5 in both the twin and the locked case, so d_i = −H_0(c_i) for i ≤ 6.
- Twin: η_4 = −2u²/a and η_5 = ψ/a with ψ ≠ −2 (at u = 1), so η_4 ≠ η_5. Locked: η_5 = 3ξ ≠ 0. Both cases of (a) and (b) follow.

**152A [CHECKED].** If dim E_5 = 9, a defect w = p(c) + y′ has p = k·tD, and (Rad) puts p(c) in Y. So D_5 = Y, against 152.1(a).

**152.2 [CHECKED], one slip.** In (c), k_2 is defined as "the highest weighted stage below k_1 with node ≠ y". If that node is 1, both displayed equations reduce to X = 0 and give no link. Define k_2 as the highest weighted stage with node outside {y, 1}; it exists because there are five weighted nodes. The rest is unchanged.

**152B.** Steps 1 to 3 [CHECKED]: the test tD(t)q(t) gives β_1 = β_θ = 0, and the twin lemma follows from dim R_0 = 2. Steps 4 to 6 read, not re-derived.

**152.3.** Read, not re-derived.

**Standing.** Each is a correct implication from hypotheses that 153A shows contradictory. 152.2(c) states "Δ_2A = 0 and Δ_2 on one node", and Theorem 42B(a) says this cannot happen. So the frames 152.2 and 152.3 describe nothing, and the plan "(Rad-1) with dim E_5 = 10" is void.

## 3. Work

### 3.1 Referee of the lead

**Lemma 42.1 [CHECKED].**
- Identity (T): Δ_2(k) − Δ_1(k) = Σ_{l>k} b_l(c_l − 1)a_lk + b_k(1 − c_k)²/2. It is exact and needs only the definitions.
- Case λ = 1: at k the sum is empty of nonzero terms, so Δ_2(k) = b_k(1 − y)²/2 ≠ 0 at a node y ≠ λ. ✗
- Case λ ≠ 1: downward induction over the node-λ stages l above k.
  - (T) gives Δ_2(l) = (λ − 1)S_l + b_lG_2(λ).
  - Column l of Δ_2A = 0, with the induction hypothesis, gives G_2(λ)S_l = 0.
  - So Δ_2(l) = b_lG_2(λ).
- Column k: S = 0, and (T) gives b_k(1 − y)² = 0. ✗
- The lemma uses D(1) only: no order condition, no c_s, any s.

**Theorem 42B [CHECKED].**
- (a) If the span has dimension ≤ 1, then Δ_2 = 0, or cΔ_2 = λΔ_2 and Δ_2A = βΔ_2.
  - At the top stage of Δ_2 the row Δ_2A vanishes, so β = 0.
  - Lemma 42.1 puts the weighted nodes in {λ, 1}.
  - Then Σ b_i(c_i − λ)²(c_i − 1)² = 0, but quadrature makes it ∫(t − λ)²(t − 1)² > 0.
- (b) c∘E_5 ⊂ E_6 and A·E_5 ⊂ E_6, and Δ_2 ∈ N_6 (Lemma 8).
- (c) follows from 8E.

**Theorem 8E(a), (b) [CHECKED].**
- E_j = P_j(c) + D_j, and the kernel of p ↦ p(c) + D_j is 𝒫_j.
- For j = 5: p(0) = 0 and p ⊥ P_3, so p ∈ ℝ·tD and π_5 ≤ 1.

**Theorem 49A [CHECKED]** in the form 153A. Corollary 42C is not needed. Corollary 42D is contained in 153A.

### 3.2 Theorem 153A [PROOF]

**Hypotheses.** A 12-stage explicit method of order ≥ 9 with D(1), in shape (α3): T = supp τ at node a, τ = τ_2·1_T, η = A1_T, D_4 = span(1_T, η, c∘η), with the data of 27.0 and 27A(i), (ii). Any M.

**Proof.**
1. *The stage f.*
   - At least five node values carry nonzero total weight, and T sits on one node. So at least four values other than a are carried by weighted off-T stages, and one of them is outside {0, u, 2u}.
   - Let f be the first off-T stage at such a node λ.
   - The computation of 151.1(c) uses nothing else: Av³ = Z_0(c) + γ(c − 2u)∘η + α·1_T with γ = au/2, and (Av³)_f = 0.
   - So η_f = −λ²(λ − 2u)/(2au) ≠ 0.
2. *dim Y = 4.* Stages 3, 4, f are off T at three distinct nodes with η ≠ 0, and η_2 = 0 at stage 2 ∈ T. So g(c)∘η + g_0·1_T = 0 forces g = 0 and g_0 = 0.
3. *dim D_5 ≥ 5.* By 152.1(a), d ∈ D_5 ∖ Y.
4. *n_5 ≤ 2.* By 8E, n_5 = 12 − dim E_5 = 6 − dim D_5 + π_5 ≤ 6 − 5 + 1.
5. *n_5 ≥ 2.* By 42B(a), (b), span(Δ_2, cΔ_2, Δ_2A) ⊂ N_5 has dimension ≥ 2.
6. So equality holds throughout: n_5 = 2, π_5 = 1, dim D_5 = 5, dim E_5 = 10 and N_5 = span(Δ_2, cΔ_2, Δ_2A).
7. *Stage 12.* b_12 ≠ 0 (Lemma 6) and D(1) give c_12 = 1, so Δ_2(12) = 0. Also (Δ_2A)(12) = 0, because no stage lies above 12. So N_5 vanishes at stage 12.
8. *η_12 = 0, 12 ∉ T.* 1_T ∈ D_2 and η ∈ D_3, so b∘1_T and b∘η kill E_5 and lie in N_5. At stage 12 this gives b_12·1_T(12) = 0 and b_12η_12 = 0.
9. *No (Rad).* A relation p(c) + g(c)∘η + g_0·1_T = 0 with p ∈ P_5 has p = k·tD (pairing of 151.1(d)). At stage 12 it reads k·D(1) = 0, so k = 0, and step 2 makes it trivial. Since π_5 = 1, c∘D(c) ∈ D_5, and it is not in Y. ∎

**Inputs.**
- 13A and 26A are cited; I cannot see their proofs.
- 27A(i), (ii): the proof is visible and was read, not re-derived constant by constant.
- Lemma 6 and Lemma 8 are W2.3 and W2.4(a).

### 3.3 Corollary 153B [PROOF]

**(X3e) is empty.** (X3e) has 630·D(c_12) = ℓ(1)η_12, that is, 5 = ℓ(1)η_12. But η_12 = 0 by 153A. ✗

**No exception for m = 1.** The exception needs w ∈ D_4 with w_12 = K(1) = 5, and D_4 vanishes at stage 12. So |Z′| + 2·dim W_4 ≤ 6 in every row with m = 1.

**Where sessions 151 and 152 stand against 49A.**
- 151.1(a): η_12 ≠ 0 in (X3e). Correct, and it is the statement that 153A contradicts.
- 151.1(b): "dim E_5 ≤ 10". Correct but weak. With μ(12) ≠ 0 and 42B(a), n_5 ≥ 3 and dim E_5 ≤ 9, hence dim D_5 ≤ 4, against 152.1.
- 151A Step 2 and 152.2(c): "Δ_2 dead on one node". 42B(a) says this is impossible, so both frames are empty.
- 152.3: vacuous.

No step of sessions 151 or 152 is wrong. They lacked Lemma 42.1.

### 3.4 What else the lead touches (item 3)

**Row 8 [CHECKED].**
- With ε = 0 and |Z′| = 3: dim W_4 ≤ 1. Also dim W_4 = 0 would put 3, 4, f in Z′ and give |Z′| ≥ 4. So dim W_4 = 1, as 49C says.
- 71.2(a): at most one of 3, 4, f is weighted, so T = {2} and the three patterns follow.
- 71.2(b):
  - E_4 ∩ ℝ^{Z′} = span(e_2, (c − γ)q), so rank(N_4|_{Z′}) = 1 and dim 𝒩_0 = 2;
  - N_5 kills e_2, (c − γ)q and c(c − γ)q, so it vanishes on Z′;
  - N_5 ⊂ 𝒩 with n_5 = 2 (153A), so N_5 = 𝒩_0.
- 71A, 72A and 72B were read. They use from 49A only what 153A proves. The chain stands.

**Other rows with m = 1** (frames as quoted in the verdicts; I cannot see the proofs).

| Place | What it handled | After 153A |
|---|---|---|
| (5-R), row 15 | pair (5, 1) in the exception | void: no exception. Simplified. |
| 130A, row 18 | 12 ∈ T | void: 12 ∉ T. Simplified. |
| 130B and 135A/B (rows 18, 20b) | (Rad) | void: step 9. Simplified. |
| 131.1(f) with 134A, row 20a | (W2), \|Z′\| = 3 | void: dim W_4 = 2 gives \|Z′\| ≤ 2. Simplified. |
| Remark 151.3 | frame of 130A with ν(12) ≠ 0 | consistent: that frame is empty. |

None is in doubt: each earlier proof closes a case that 153A shows empty for a shorter reason.

**Correction to W2.5** (its last consequence). Replace "The exception raises the admissible values … to (5, 1), (3, 2) and (1, 3)" by:
- Under D(1) the exception needs w ∈ D_4 with w_12 = 5.
- For m = 1 there is none (153A).
- For m ≥ 2, D_4 lives on T (20.1(a) for m ≥ 3; 22A for m = 2, cited), so the exception needs 12 ∈ S. It never occurs for M = 0.

**Correction to W1.5.** For M = 0, m = 1 the admissible pairs (|Z′|, dim W_4) are (1, ≤ 2), (2, ≤ 2), (3, 1), (4, ≤ 1), (5, 0), (6, 0). The gap (X3e) is removed.

### 3.5 Proposition 153C: why EN and EO could not decide (I5)

**Notation of 140 and 141.**
- v_3(x) = x(x − p)(x − q)Q(x).
- The U-weights carry a rule of degree 8 on {0, p, q, w, y, 1}, and Π_U ⊥ P_2.
- b_jΠ_U′(c_j)D(c_j) = λc_0 (140.2).
- M(x) := ∫_x^1 (s − 1)(s − y)ds = (1 − x)²(3y − 2x − 1)/6. So M(1) = 0, M(y) = −(1 − y)³/6 and M(w) = −(1 − w)²(1 + 2w − 3y)/6.

**(★)** b_{u_3}v_3(w)(1 − w)²(1 + 2w − 3y) + b_10v_3(y)(1 − y)³ = 0.

Inserting the weights of 140.2 and multiplying by (w − y), (★) becomes Q(y)(1 − y)²D(w) = Q(w)(1 − w)(1 + 2w − 3y)D(y). That is (L3). So (★) and (L3) are equivalent.

**(a) (L4) implies (L3) [PROOF].**
- Let Q satisfy (L4), with the rows (xD(x), xJ(x)), x = p, q, w, of rank 2. Then there are α, β such that F = Z_2 + αtD + βtJ vanishes at p, q, w; it also vanishes at 0.
- Let ℓ be the coefficient of t⁶ in Z_2. Then Φ = F − ℓΠ_U lies in P_5 and vanishes at 0, p, q, w. So Φ = t(t − p)(t − q)(t − w)·L with L ∈ P_1.
- ∫Φ·(t − 1)(t − y) = ∫Π_U·L = 0.
- ∫(F − Z_2)·(t − 1)(t − y) = 0, because tD ⊥ P_3 and tJ ⊥ P_2. Also ∫Π_U·(t − 1)(t − y) = 0.
- So ∫_0^1 Z_2(t)(t − 1)(t − y)dt = 0.
- Integrate by parts, using Z_2(0) = 0 and M(1) = 0: ∫ t(t − p)(t − q)Q(t)M(t)dt = 0.
- The integrand has degree 8, so the rule applies. Only the nodes w and y contribute: b_{u_3}v_3(w)M(w) + b_10v_3(y)M(y) = 0, which is (★).
- So ker L4 ⊂ ker L3 as linear forms in (k_2, k_1, k_0), and L3 = κ(p, q, w, y)·L4 wherever L4 ≢ 0. Hence Det_A = κ·Det_B on every root quadruple of an m_λ, in every ordering. ∎

**(b) (E8) is equivalent to (E4) given (E5) to (E7) [PROOF].**
- With F and Φ as above, apply the rule to Φ·(t − 1). Only node y contributes on the left: b_10F(y)(y − 1) = ∫Z_2(t − 1).
- By parts, ∫Z_2(t − 1) = −½∫(1 − t)²t(t − p)(t − q)Q. The rule (degree 7) turns this into −½[b_{u_3}v_3(w)(1 − w)² + b_10v_3(y)(1 − y)²].
- So the value F(y) = (Av_3)_10 is fixed by quadrature.
- (E8) says F(y) = a_{10,u_3}v_3(w), with a_{10,u_3} = b_{u_3}(1 − w)²(y − w)/(b_10(1 − y)²) from 141.1.
- Equate and multiply by 2b_10(1 − y)²: the result is b_10v_3(y)(1 − y)³ = −b_{u_3}v_3(w)(1 − w)²(1 + 2w − 3y), which is (★).
- With (a): E4 and E8 lie in span(E5, E6, E7). So rank(E4, …, E8) ≤ 3.
- A 5 × 5 minor of the six rows (E1, E4, …, E8) uses at least four of E4 to E8. So every such minor vanishes identically on the twin curve, Δ_I and Δ_II among them. ∎

**(c) The U-columns add nothing [SKETCH].**
- Let V = ψ(c)∘v with v = c∘(Q(c) − τ) and ψ ∈ P_2. V vanishes on T and at stage 1.
- For r ≤ 3 (and r = 4 with ψ ∈ P_1), compute Δ_r·V from the definition of Δ_r:
  - the S-terms cancel, because R·V = 0;
  - the U-terms are Σ_U b_lc_l^{r−1}(AV)_l − Σ_U b_j((1 − c_j^r)/r)V_j;
  - by the row values of 140.1 and the rule, both are integrals, and they are equal after one integration by parts.
- So the pairing vanishes for any U-rows that satisfy the level ≤ 6 row equations.
- Let δ_j be the defect of a column statement at j ∈ {u_1, u_2, u_3, 10}. Then Σ_j δ_jψ(c_j)v(c_j) = 0 for all ψ ∈ P_2. This leaves a one-parameter family, δ_jv(c_j)Π′(c_j) = const with Π = (t − p)(t − q)(t − w)(t − y).
- Each statement has exactly one free constant of that shape:
  - D(1): the free entry of row 12;
  - Δ_2 = 0: κ′ of 140.4(a);
  - Δ_3 = β_3R: β_3.
- For Δ_4 = (β_4 + β_4′c)R there are two relations and two constants. For RA = β(c − y)R on U-columns there are two relations and one constant, with column 10 trivial.
- So every U-column statement holds automatically where Q(p)Q(q)Q(w)Q(y)κ′ ≠ 0.
- Hence (Θ_3) and (Θ_4) of 140's 3.6, the reserve of 141's 3.4 on U, and the 3:2 link are dependent.
- Not covered: T°-columns (139.3), T-rows, the rows g and 11.

**Count after 153C.**
- U-block: unknowns λ and Q up to scale, three of them. Independent equations (L1), (L2), (L4), three of them. So there are finitely many points, and they are EN's 18.
- "One equation short" is therefore exact for the U-block, and no further U-equation exists at levels ≤ 6.
- The 18 points are not candidates for methods until the T-side is solved.
- A negative coordinate is admissible: nothing in the frame confines nodes to [0, 1].

## 4. Computations to run

**Script EX.**
- Purpose:
  - A: identity (T), exact.
  - B: Lemma 42.1 at s = 3 and s = 4 on fixed node alphabets, by Gröbner bases, exact. For every node pattern and every stage k with node outside {λ, 1}, the hypotheses with b_k = 1 must generate the unit ideal.
  - C: 42B(a) on RK4 and four other order-4 methods, exact.
  - D: 153C(a). D0 is the formula for M, exact. D1 tests that L3 and L4 are proportional on root quadruples of m_λ, in all 24 orderings, at 60 digits. D2 is a control off the twin set.
- Confirms: all PASS, then ALL PASS.
- Refutes:
  - a failing pattern in B (printed) would refute Lemma 42.1; a B line that fails only with "covered n of N" and no bad pattern is a time-out, not a refutation;
  - a FAIL in D1 refutes 153C(a);
  - a FAIL in D2 means the test has no power.
- Does not test: Theorem 153A (no 12-stage data exists), 153C(b), (c).
- Expected running time: under 3 minutes. B3 is the uncertain part and has a 240-second budget.

```python
# Script EX (session 153). Parts A-C and D0 exact (sympy); D1, D2 at 60 digits (mpmath).
import sympy as sp, mpmath as mp, itertools, time
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name, flush=True)
Rq = sp.Rational
def tab(s):
    return [[sp.Symbol('a%d_%d' % (l+1, j+1)) if j < l else sp.Integer(0)
             for j in range(s)] for l in range(s)]
def d12(s, b, c, a):
    D1 = [sum(b[l]*a[l][j] for l in range(j+1, s)) - b[j]*(1 - c[j]) for j in range(s)]
    D2 = [sum(b[l]*c[l]*a[l][j] for l in range(j+1, s)) - b[j]*(1 - c[j]**2)/2 for j in range(s)]
    return D1, D2

# A: identity (T)
s = 5; b = sp.symbols('b1:6'); c = sp.symbols('c1:6'); a = tab(s)
D1, D2 = d12(s, b, c, a)
Tid = [sum(b[l]*(c[l]-1)*a[l][j] for l in range(j+1, s)) + b[j]*(1-c[j])**2/2 for j in range(s)]
check("A1 identity (T): Delta_2 - Delta_1 = sum b_l(c_l-1)a_lj + b_j(1-c_j)^2/2 (s = 5)",
      all(sp.expand(D2[j] - D1[j] - Tid[j]) == 0 for j in range(s)))

# B: Lemma 42.1 on node patterns (unit ideal after b_k = 1)
def lemma_pattern(s, nodes, lam):
    b = sp.symbols('b1:%d' % (s+1)); a = tab(s)
    D1, D2 = d12(s, b, nodes, a)
    eqs = list(D1) + [D2[j] for j in range(s) if nodes[j] != lam]
    eqs += [sum(D2[l]*a[l][j] for l in range(j+1, s)) for j in range(s)]
    ga = [a[l][j] for l in range(s) for j in range(l)]
    for k in range(s):
        if nodes[k] == lam or nodes[k] == 1:
            continue
        sub = [sp.expand(e.subs(b[k], 1)) for e in eqs]
        sub = [e for e in sub if e != 0]
        if any(e.is_number for e in sub):
            continue                      # a nonzero constant: unit ideal
        if not sub:
            return False
        G = sp.groebner(sub, *(ga + [b[i] for i in range(s) if i != k]), order='grevlex')
        if list(G.exprs) != [sp.Integer(1)]:
            return False
    return True
def run(name, s, alphabet, lam, budget):
    pats = [p for p in itertools.product(alphabet, repeat=s) if any(x != lam and x != 1 for x in p)]
    bad = []; n = 0; t1 = time.time()
    for p in pats:
        if time.time() - t1 > budget:
            break
        n += 1
        if not lemma_pattern(s, list(p), lam):
            bad.append(p)
    print("   %s: covered %d of %d patterns, bad patterns: %s" % (name, n, len(pats), bad), flush=True)
    check(name, (not bad) and n == len(pats))
lam0, y1, y2, one = Rq(1, 3), Rq(1, 5), Rq(3, 4), sp.Integer(1)
run("B1 Lemma 42.1, s = 3, lambda = 1/3, nodes in {1/3, 1, 1/5, 3/4}", 3, [lam0, one, y1, y2], lam0, 120)
run("B2 Lemma 42.1, s = 3, lambda = 1, nodes in {1, 1/5, 3/4}", 3, [one, y1, y2], one, 60)
run("B3 Lemma 42.1, s = 4, lambda = 1/3, nodes in {1/3, 1, 1/5}", 4, [lam0, one, y1], lam0, 240)
run("B4 Lemma 42.1, s = 4, lambda = 1, nodes in {1, 1/5}", 4, [one, y1], one, 60)

# C: 42B(a) on order-4 methods with D(1)
def method_test(A, b, c):
    s = 4; C = sp.diag(*c); e = sp.ones(s, 1); I = sp.eye(s)
    D1 = b*A - b*(I - C); D2 = b*C*A - b*(I - C*C)/2
    oc = [(b*e)[0] - 1, (b*c)[0] - Rq(1, 2), (b*C*c)[0] - Rq(1, 3), (b*A*c)[0] - Rq(1, 6),
          (b*C*C*c)[0] - Rq(1, 4), (b*C*A*c)[0] - Rq(1, 8), (b*A*C*c)[0] - Rq(1, 12),
          (b*A*A*c)[0] - Rq(1, 24)]
    rk = sp.Matrix.vstack(D2, D2*C, D2*A).rank()
    return all(x == 0 for x in D1) and all(x == 0 for x in oc) and A*e == c, rk, D2*A
A4 = sp.Matrix([[0, 0, 0, 0], [Rq(1, 2), 0, 0, 0], [0, Rq(1, 2), 0, 0], [0, 0, 1, 0]])
good, rk, d2a = method_test(A4, sp.Matrix([[Rq(1, 6), Rq(1, 3), Rq(1, 3), Rq(1, 6)]]), sp.Matrix([0, Rq(1, 2), Rq(1, 2), 1]))
check("C1 RK4: order 4, D(1), rank(Delta_2, c Delta_2, Delta_2 A) = 2, Delta_2 A = (-1/48, 1/48, 0, 0)",
      good and rk == 2 and list(d2a) == [-Rq(1, 48), Rq(1, 48), 0, 0])
def order4(u, v):
    c = [sp.Integer(0), u, v, sp.Integer(1)]; B = sp.symbols('B1:5')
    sol = sp.solve([sum(B[i]*c[i]**k for i in range(4)) - Rq(1, k+1) for k in range(4)], B, dict=True)[0]
    b = [sol[x] for x in B]; a43 = b[2]*(1 - v)/b[3]
    x32, x42 = sp.symbols('x32 x42')
    so = sp.solve([b[2]*x32 + b[3]*x42 - b[1]*(1 - u),
                   b[2]*v*u*x32 + b[3]*(u*x42 + v*a43) - Rq(1, 8)], [x32, x42], dict=True)[0]
    a32, a42 = so[x32], so[x42]
    A = sp.Matrix([[0, 0, 0, 0], [u, 0, 0, 0], [v - a32, a32, 0, 0], [1 - a42 - a43, a42, a43, 0]])
    return A, sp.Matrix([b]), sp.Matrix(c)
res = [method_test(*order4(u, v))[:2] for (u, v) in
       [(Rq(1, 3), Rq(2, 3)), (Rq(1, 4), Rq(3, 5)), (Rq(2, 5), Rq(7, 9)), (Rq(1, 5), Rq(4, 7))]]
print("   C2 (order 4 and D(1) hold, rank):", res, flush=True)
check("C2 four order-4 methods with distinct nodes: D(1) holds and the rank is >= 2",
      all(g and r >= 2 for g, r in res))

# D: Proposition 153C(a)
x, yv, sv, t = sp.symbols('x y s t')
Mx = sp.integrate((sv - 1)*(sv - yv), (sv, x, 1))
check("D0 M(x) = int_x^1 (s-1)(s-y) ds = (1-x)^2 (3y-2x-1)/6",
      sp.expand(Mx - (1 - x)**2*(3*yv - 2*x - 1)/6) == 0)
mp.mp.dps = 60
Ds = t**4 - Rq(20, 9)*t**3 + Rq(5, 3)*t**2 - Rq(10, 21)*t + Rq(5, 126)
Df = lambda z: mp.polyval([mp.mpf(1), -mp.mpf(20)/9, mp.mpf(5)/3, -mp.mpf(10)/21, mp.mpf(5)/126], z)
Jf = lambda z: mp.polyval([mp.mpf(1), -mp.mpf(12)/7, mp.mpf(6)/7, -mp.mpf(4)/35], z)
def zint(e, X, p, q):                      # int_0^X s (s-p)(s-q) s^e ds
    return X**(e+4)/(e+4) - (p + q)*X**(e+3)/(e+3) + p*q*X**(e+2)/(e+2)
def dep(p, q, w, y):
    L3 = [y**e*(1 - y)**2*Df(w) - w**e*(1 - w)*(1 + 2*w - 3*y)*Df(y) for e in range(3)]
    L4 = [mp.det(mp.matrix([[zint(e, X, p, q), X*Df(X), X*Jf(X)] for X in (p, q, w)])) for e in range(3)]
    cr = [L3[1]*L4[2] - L3[2]*L4[1], L3[2]*L4[0] - L3[0]*L4[2], L3[0]*L4[1] - L3[1]*L4[0]]
    n3 = mp.sqrt(mp.fsum(z*z for z in L3)); n4 = mp.sqrt(mp.fsum(z*z for z in L4))
    if n3 == 0 or n4 == 0:
        return mp.inf
    return mp.sqrt(mp.fsum(z*z for z in cr))/(n3*n4)
used = 0; worst = mp.mpf(0)
for lm in [Rq(1), Rq(1, 2), Rq(3, 10), Rq(7, 10), Rq(9, 10), Rq(6, 5), Rq(7, 4), Rq(2), Rq(3), Rq(1, 5)]:
    m = sp.Poly(sp.expand((1 - lm)*Ds + lm*Ds.subs(t, 1 - t)), t)
    if m.degree() != 4 or m.count_roots() != 4:
        print("   lambda = %s: not four distinct real roots, skipped" % lm, flush=True); continue
    rts = mp.polyroots([mp.mpf(cf.p)/mp.mpf(cf.q) for cf in m.all_coeffs()], maxsteps=500, extraprec=400)
    rts = [mp.re(r) for r in rts]
    wl = max(dep(*perm) for perm in itertools.permutations(rts))
    used += 1; worst = max(worst, wl)
    print("   lambda = %s: largest |L3 x L4|/(|L3||L4|) over 24 orderings = %s" % (lm, mp.nstr(wl, 5)), flush=True)
check("D1 L3 is proportional to L4 on root quadruples of m_lambda (at least 3 values of lambda, 60 digits)",
      used >= 3 and worst < mp.mpf(10)**(-40))
ctl = dep(mp.mpf(1)/5, mp.mpf(2)/5, mp.mpf(3)/5, mp.mpf(4)/5)
print("   control (1/5, 2/5, 3/5, 4/5):", mp.nstr(ctl, 5), flush=True)
check("D2 control: off the twin set L3 and L4 are not proportional (the test has power)", ctl > mp.mpf(10)**(-6))

print("ALL PASS" if ok else "SOME FAIL", flush=True)
print("Verdict: A, B, C, D0 exact; B is exhaustive only for s = 3, 4 on the alphabets named (a test of", flush=True)
print("Lemma 42.1, not a proof for general s); D1, D2 are 60-digit numbers, not a certificate.", flush=True)
print("Not tested: Theorem 153A (no 12-stage data), Proposition 153C(b), (c).", flush=True)
```

I report no result for EX.


---

<!-- session 154, 2026-12-27 21:38, 34 min -->

## 1. STATE

**Established before this session (unchanged).** Under D(1), every row of the master table is empty except row 22 at leaf (I5): M = 1, m = 5, 12 ∉ S, case (I). The U-block of (I5) has exactly the 18 real solutions (p, q, w, y, λ) printed by Script EN, and no further U-equation exists at levels ≤ 6 (153C(a), (b)).

**What this session changed.** In (I5) the T-stages are {2, 3, 4, r, t, 11} with seven patterns (r, t). This session works on the T-columns just below stage 10.

- **Proposition 154C [PROOF].** No T-stage lies between u_3 and 10, whether it has zero weight or is the weighted stage g. So u_3 = 9 and t ≤ 8, and patterns (5,9) and (6,9) are empty. Session 139 had left the case "stage 9 is g" open.
- **Proposition 154B [PROOF].** If stage 8 is a T-stage (patterns (5,8), (6,8), with stage 8 of zero weight or equal to g), then y = (1+w)/2, c_8 = w and β = 1.
- **Corollary 154D [CHECKED on numbers; exact certificate NEEDS COMPUTATION].** At EN's 18 survivors, my hand arithmetic on the printed 12-digit values gives |1 + w − 2y| ≥ 0.092. So patterns (5,8) and (6,8) are empty on numbers. Script EY (section 4) is meant to give the exact certificate; it has not been run.
- **Lemma 154A [PROOF for Q with two distinct roots and ten distinct nodes; SKETCH otherwise].** κ′Π_{T′} + κΠ_{U′} ∈ Q·P_3. This is one net condition on the five T-nodes and is the T–U link for the remaining patterns.
- **Lemma 154.2 [PROOF].** If u_1 = 5, then Q(0)[p⁴/4 − e_1p³/3 + e_2p²/2 − e_3p] + e_3∫_0^pQ = 0, with e_i the elementary symmetric functions of c_2, c_3, c_4.

**Remaining in (I5).** Patterns (5,6), (5,7), (6,7), all with u_3 = 9. No candidate method has appeared.

**Not done.** 153C(c) stays [SKETCH]. It only explains why EN and EO could not decide; nothing in the closing argument depends on it, so I took it off the critical path. Script EX's outcome was not given to me and is not used.

**Agenda.**

| Item | Status |
|---|---|
| 1 (R+E lead) | settled (153) |
| 2 | void |
| 3 (V) | settled (153) |
| 4 (E, (I5)) | in progress: 2 of 7 patterns empty by proof, 2 on numbers (exact script pending), 3 open |
| 5 (ansatz) | not triggered: no pattern yet shows more unknowns than equations |
| 6 (H) | open, planned 159–161 |
| 7 (X) | closed as far as possible |
| 8 (G) | interim at 158, final in 171–172 |
| 9 (W) | W1, W2 written; row-8 part next after (I5) |

**Where session 155 starts.**
1. Read EY's output. If its part C fails for some factor, fall back to Det_B at that factor.
2. Patterns (5,7) and (6,7): stage 7 lies between u_1 and u_2 = 8. The column method of 154B gives, for φ(1) = 0, three Ψ-equations plus the RA-equation in the unknowns b_8a_{87}, b_9a_{97}, b_10a_{10,7}, R(7). The 4×4 determinant is linear in c_7, so c_7 is fixed by U-data. One more equation is then needed: Ψ_φ for quartic φ (in N_3), or (c∘R)A, or the T-row 7 itself.
3. Pattern (5,6): no T-column above u_1 = 7. Use 154A, the rows 2 to 6, and the columns 5, 6 (six unknowns each).
4. In (6,7), u_1 = 5 and Lemma 154.2 applies.
5. Evaluate every new condition at the 18 points to 60 digits before any elimination.

```json
{"session": 154,
 "item": "4 (E): row 22, leaf (I5), T-columns below stage 10",
 "verdict": "row 22, leaf (I5): patterns (5,9),(6,9) empty by proof (154C); patterns (5,8),(6,8) force y=(1+w)/2 (154B), which fails at all 18 EN points on numbers (exact certificate: Script EY, not yet run); patterns (5,6),(5,7),(6,7) open",
 "status": {
  "R": "settled through session 153",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); patterns (5,9),(6,9) empty (154C, proof); (5,8),(6,8) empty on numbers (154B+EN), exact step EY pending; open: (5,6),(5,7),(6,7)",
  "F": "open: c_12 != 1; outside this run",
  "G": "issued in full in session 147; interim at 158, final in 171-172",
  "H": "as in 147: cited are Butcher's bound and Fang's Theorem 2 in (F2-i), (F2-ii), (F2-iii); work planned for 159-161",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead: row 8 chain stands; W2.5 and W1.5 corrected in 153",
  "W": "in progress: W1 (149), W2 (150) written; row-8 part next after (I5)"},
 "next": "read EY; then column 7 in patterns (5,7),(6,7) (c_7 fixed by U-data, find the extra equation), then pattern (5,6) with 154A and rows 2-6",
 "all_settled": false}
```

## 2. Check of the previous session

**153A, steps (3)–(9) [CHECKED].**
- 8E gives dim E_5 = dim D_5 + 6 − π_5, so n_5 = 6 − dim D_5 + π_5 ≤ 2 once dim D_5 ≥ 5 and π_5 ≤ 1.
- 42B gives n_5 ≥ 2, so n_5 = 2 and N_5 = span(Δ_2, cΔ_2, Δ_2A).
- Each of these vanishes at stage 12: Δ_2(12) = 0 under D(1), and nothing lies above stage 12.
- b∘1_T and b∘η lie in N_5, because 1_T and η are defects of degree ≤ 3 and b annihilates defects of degree ≤ 8. With b_12 ≠ 0 this gives 12 ∉ T and η_12 = 0.
- A relation p(c) + g(c)∘η + g_0·1_T = 0 read at stage 12 kills the tD coefficient.

**153A, steps (1)–(2) [CHECKED only relative to the quoted formula].** The formula for Av³ rests on 26A and 27A, which I cannot see. Flagged, not in doubt.

**153B [CHECKED].** (X3e) needs η_12 ≠ 0, which step (8) forbids.

**153C(a) [CHECKED].** F = Z_2 + αtD + βtJ vanishes at 0, p, q, w. The polynomial F·(t−1)(t−y) has degree 8 and vanishes on all six U-nodes, so the degree-8 rule gives ∫_0^1 F(t−1)(t−y) = 0. Since tD ⊥ P_3 and tJ ⊥ P_2, this is ∫Z_2(t−1)(t−y) = 0. Integrating by parts with M(x) = (1−x)²(3y−2x−1)/6 gives ∫v_3M = 0, which has degree 8 and so equals b_{u_3}v_3(w)M(w) + b_10v_3(y)M(y). With M(y) = −(1−y)³/6 this is (★). Inserting b_j ∝ 1/(Π_U′(c_j)D(c_j)) and v_3(x)/Π_U′(x) = Q(x)/((x−1)(x−x′)) turns (★) into exactly (L3).

**153C(b) [CHECKED].** The same computation with the factor (t−1) alone gives b_10F(y)(y−1) = −½[b_{u_3}v_3(w)(1−w)² + b_10v_3(y)(1−y)²]. Inserting (E8) and 141.1, then multiplying by −2(1−y), the bracket (1−y) − 2(y−w) = 1 + 2w − 3y appears and the result is (★).

**153C(c).** Still [SKETCH]; see STATE.

**140.4(b), 141.1 and RA = β(c−y)∘R [CHECKED], re-derived because 154B rests on them.**
- From (T) with Δ_2 = αρ_S: Δ_2(10) = 0 gives b_11(1−γ)R(10) = b_10(1−y)²/2.
- From Δ_3 = α_3ρ_S + β_3R at column 10: β_3 = b_11(1−γ)(1+2y−3γ)/3.
- Δ_2 and Δ_3 at column u_3 then give 141.1 and the formula for R(u_3).
- RA ∈ N_4 vanishes at stages 12, 11, 10, so in 𝒩 = span(ρ_S, R, c∘R) its ρ_S-coefficient is 0 and its R-factor vanishes at y.

No [ERROR] found in session 153.

## 3. Work

**Notation.** As in 139.2 and 140: σ := 1/(2b_11(1−γ)). Then R(10) = σb_10(1−y)² and R(u_3) = σb_{u_3}(1−w)²(1+2w−3y)/(1−y). The statements "Δ_r ∈ N_{8−r}" are Fang's Lemma 8.

**154.0 (weighted column g behaves like a zero-weight column) [PROOF].** Let Δ_r = α_rρ_S + (R-part), r = 2, 3, 4, with α_r = Δ_r(11) = b_11G_r(γ). At column g, (T) contains b_gG_r(γ) = −α_r, and the right-hand side contains α_rρ_S(g) = −α_r. These cancel. Also a_{11,j} − a_{g,j} = R(j) for every j, and R(g) = a_{11,g}. Hence for every T-stage j < 11, zero-weight or g:

Σ_{l∈U, l>j} b_l(c_l^{r−1} − 1)a_lj + b_11(γ^{r−1} − 1)R(j) = (R-part of Δ_r)(j).

**Proposition 154C [PROOF, given 138.1 and 139.2].** No T-stage j satisfies u_3 < j < 10.

*Proof.* Let Y = a_{10,j} and ρ = R(j); ρ ≠ 0 by 139.2. By 154.0:
- r = 2: b_10(1−y)Y = −b_11(1−γ)ρ.
- r = 3: −(1+y)b_10(1−y)Y − b_11(1−γ)(1+γ)ρ = β_3ρ.

Substituting the first and the value of β_3 gives (1+y) = (4+2y)/3, so y = 1. This contradicts 138.1 (stage 10 is off node 1). ∎

Consequence: u_3 = 9, and patterns (5,9), (6,9) are empty.

**Proposition 154B [PROOF, given 139.2, 140.4(b), 141.1].** Let stage 8 be a T-stage, zero-weight or g, with node θ, and u_3 = 9. Then y = (1+w)/2, θ = w and β = 1.

*Proof.* Let X = a_{98}, Y = a_{10,8}, ρ = R(8) ≠ 0.

(i) 154.0 with r = 2, 3 gives
- b_9(w−1)X + b_10(y−1)Y = ρ/(2σ),
- b_9(w²−1)X + b_10(y²−1)Y = (ρ/σ)(2+y)/3.

Hence b_9X = (ρ/σ)(1−y)/(6(1−w)(y−w)) and b_10Y = −(ρ/σ)(1+2y−3w)/(6(y−w)(1−y)).

(ii) Write Ψ_φ(j) − b_11φ(γ)R(j) = ℓ̃(c_j)(φ)·R(j), with ℓ̃ affine in the node. Columns 10 and 9 fix ℓ̃(y) and ℓ̃(w), so ℓ̃(θ) = [(θ−w)ℓ̃(y) − (θ−y)ℓ̃(w)]/(y−w). Take φ = (t−1)(t−y)(t−w), which kills the X-, Y- and stage-12 terms at column 8. Then ℓ̃(θ)(φ) = 0. With I_y(φ) = (2w−1−y)(1−y)³/12 and I_w(φ) = (1−w)³(2y−w−1)/12 this reads

(θ−w)(2w−1−y)(1+2w−3y) = (θ−y)(1−w)(2y−w−1).

The coefficient of θ is 3(w−y)², so
θ − w = (1−w)(2y−w−1)/(3(w−y)) and θ − y = (2w−1−y)(1+2w−3y)/(3(w−y)).

(iii) Column 9 of RA = β(c−y)∘R gives R(10)a_{10,9} = β(w−y)R(9), so β = −(1−y)/(1+2w−3y).

(iv) Column 8 of the same identity is R(9)X + R(10)Y = β(θ−y)ρ. It has no ρ_S-part, so it holds for j = g as well.
- Left side, by (i): ρ[(1−w)(1+2w−3y) − (1−y)(1+2y−3w)]/(6(y−w)) = −ρ(2−w−y)/3.
- Right side, by (ii), (iii): −ρ(1−y)(2w−1−y)/(3(w−y)).

The difference is −ρ(1−w)(1+w−2y)/(3(w−y)). Since ρ ≠ 0 and w ≠ 1, y = (1+w)/2. Then (ii) gives θ = w and (iii) gives β = 1. ∎

*Remark on duality.* The four equations used at column 8 come from Δ_2, Δ_3, Δ_4 and RA. In the unknowns (X, Y, ρ, θ), with a_{12,8} eliminated by φ(1) = 0, they are four equations in three ratios. The surplus is real: the result is a nontrivial condition on (w, y), not an identity. Script EY part A re-derives it from (T) alone, without the functional formalism.

**Corollary 154D.** For the 18 survivors of EN, 1 + w − 2y takes these values in the order of the notebook's list (my arithmetic, 3 decimals):
0.123, 0.106, −1.406, 0.755, −0.148, −0.110, −1.431, −0.484, −0.453, −0.451, 1.230, 0.356, 1.129, 1.569, 1.417, 0.092, −0.159, 0.353.

None is near 0. So patterns (5,8) and (6,8) are empty on numbers [CHECKED on numbers, from EN's printed values]. The exact statement is [NEEDS COMPUTATION]: on the curve y = (1+w)/2 the U-block has no solution (Script EY, part C).

**Lemma 154A (T–U link).** Let T′ = {2, 3, 4, r, t} on five distinct nodes and U′ = {1, u_1, u_2, u_3, 10}. With κ and κ′ as in 139.2 and 140.4(a): N := κ′Π_{T′} + κΠ_{U′} ∈ Q·P_3.

*Proof, for Q with two distinct roots and the ten nodes distinct [PROOF].* Put Π = Π_{T′}Π_{U′}. On each node x, R(x) = N(x)/(Q(x)Π′(x)), because Π′ = Π_{U′}′Π_{T′} on U′ and symmetrically on T′. Divide: N = Qh + r, with h ∈ P_3 and r ∈ P_1. For f ∈ P_5, the sum Σ f·h/Π′ is a ninth divided difference of a polynomial of degree ≤ 8, so it is 0. So μ(R) ⊥ P_5 reads Σ_x f(x)r(x)/(Q(x)Π′(x)) = 0. By partial fractions (no residue at ∞, since deg(fr) ≤ 6 < 11) this equals −Σ_{Q(ρ)=0} f(ρ)r(ρ)/(Q′(ρ)Π(ρ)). The values f(ρ) are free, so r vanishes at both roots and r = 0. ∎

Other cases (double root, deg Q = 1, a T-node equal to a U-node): [SKETCH], same residue computation with multiplicities. Note that 154B produces exactly such a coincidence, θ = w.

Count: five T-nodes, the ratio κ/κ′ and h (4 coefficients) against 6 coefficient equations. That is one net condition on the T-nodes. This is not in the visible notebook.

**Lemma 154.2 (row u_1 = 5) [PROOF].** Row 5 sees stages 1, 2, 3, 4.
- Since d_2, d_3, d_4 vanish off T: Σ_j a_5jc_j^k = p^{k+1}/(k+1) for k = 0, …, 3.
- Since A maps τ into D_3 ⊂ D_4 and D_4 lives on T: Σ_{j∈T} a_5jQ(c_j) = 0.

The first says (a_5j) is the interpolatory rule on {0, c_2, c_3, c_4} for [0, p]. The second then gives a_51Q(0) = ∫_0^pQ. With a_51 = −∫_0^p(t−c_2)(t−c_3)(t−c_4)dt/(c_2c_3c_4) this is the stated equation. ∎

The companion equation with tQ is (L1) and gives nothing new. The level-5 equation only fixes the constant n′.

## 4. Computations to run

**Script EY.**

*Purpose.*
- A: re-derive 154B and 154C from identity (T) by exact symbolic algebra.
- B: 1 + w − 2y at EN's 18 points (12-digit numbers only).
- C: exact certificate that the U-block has no solution with y = (1+w)/2. For each irreducible factor f of k(w) = D(w)D̃(y) − D̃(w)D(y), work in ℚ[w]/f, take p, q as the two remaining roots of m_λ, and compute the norm Det_A(p,q)·Det_A(q,p) (device 142.1). A nonzero norm means Det_A ≠ 0 at every root in both orderings.

*Confirming outcome.* ALL PASS: then patterns (5,8), (6,8) are empty with an exact last step.

*Refuting or undecided outcomes.* An A-line FAIL means an algebra error in 154B or 154C. A C-line FAIL at a factor means Det_A's norm vanishes there, and that factor must be re-examined with Det_B; nothing is then decided for it.

*Expected time.* Under 3 minutes.

```python
import sympy as sp, time
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
Rq = sp.Rational
w, y, th, ga, b9, b10, b11 = sp.symbols('w y theta gamma b9 b10 b11')
R9, R10, a109, X, Y, rho, be3, be4, be4p, be = sp.symbols('R9 R10 a109 X Y rho be3 be4 be4p be')
G = {2: lambda x: (1-x)**2/2, 3: lambda x: (1-x)**2*(2+x)/3,
     4: lambda x: (1-x)**2*(3+2*x+x**2)/4}
Z = lambda e: sp.simplify(e) == 0
# ---------- Part A: columns 10, 9, 8 from identity (T) ----------
c10 = {r: b11*(ga**(r-1)-1)*R10 + b10*G[r](y) for r in (2, 3, 4)}
R10s = sp.solve(c10[2], R10)[0]
be3s = sp.solve((c10[3] - be3*R10).subs(R10, R10s), be3)[0]
rep("A1 beta3", Z(be3s - b11*(1-ga)*(1+2*y-3*ga)/3))
c9 = {r: b10*(y**(r-1)-1)*a109 + b11*(ga**(r-1)-1)*R9 + b9*G[r](w) for r in (2, 3, 4)}
s9 = sp.solve([c9[2], c9[3] - be3s*R9], [a109, R9], dict=True)[0]
rep("A2 141.1", Z(s9[a109] - b9*(1-w)**2*(y-w)/(b10*(1-y)**2)))
rep("A3 140.4(b)", Z(s9[R9] - b9*(1-w)**2*(1+2*w-3*y)/(2*(1-y)*b11*(1-ga))))
s4 = sp.solve([(c10[4] - (be4+be4p*y)*R10).subs(R10, R10s),
               (c9[4] - (be4+be4p*w)*R9).subs(s9)], [be4, be4p], dict=True)[0]
bes = sp.solve((R10*a109 - be*(w-y)*R9).subs(s9).subs(R10, R10s), be)[0]
rep("A4 beta", Z(bes + (1-y)/(1+2*w-3*y)))
c8 = {r: b9*(w**(r-1)-1)*X + b10*(y**(r-1)-1)*Y + b11*(ga**(r-1)-1)*rho for r in (2, 3, 4)}
s8 = sp.solve([c8[2], c8[3] - be3s*rho], [X, Y], dict=True)[0]
ths = sp.solve((c8[4] - (be4+be4p*th)*rho).subs(s8).subs(s4), th)[0]
rep("A5 theta", Z(ths - (4*w**2 - 5*w*y + 2*y - 1)/(3*(w-y))), "theta free of gamma, b's")
res = (R9*X + R10*Y - be*(th-y)*rho).subs(s8).subs(s9).subs({R10: R10s, be: bes, th: ths})
rep("A6 154B residual", Z(res + rho*(1-w)*(1+w-2*y)/(3*(w-y))),
    "RA at column 8 <=> (1-w)(1+w-2y)=0")
e2 = b10*(y-1)*Y + b11*(ga-1)*rho
e3 = (b10*(y**2-1)*Y + b11*(ga**2-1)*rho - be3s*rho).subs(Y, sp.solve(e2, Y)[0])
rep("A7 154C residual", Z(e3 - b11*(1-ga)*rho*(y-1)/3), "forces y=1")
# ---------- Part B: EN's 18 survivors (12-digit numbers) ----------
WY = [(0.213599683381, 0.545490770426), (0.296429645166, 0.595265328373),
      (-0.72927807977, 0.838571722578), (0.847664345492, 0.546541017263),
      (0.548866991043, 0.848489351981), (0.0561095774825, 0.583154805369),
      (-0.754207855115, 0.838370226289), (0.207738966791, 0.845656591124),
      (0.261448729648, 0.857318295785), (0.264554955411, 0.857902430745),
      (0.86979269768, 0.320096121912), (0.129452776948, 0.386891681492),
      (0.538556265188, 0.204762450137), (0.565817188501, -0.00154724832922),
      (0.610179747507, 0.096357995422), (0.33161611525, 0.619746535769),
      (0.11464606696, 0.636696371566), (0.130099447487, 0.388648148019)]
vals = [1 + a - 2*b for a, b in WY]
for i, v in enumerate(vals): print("  point %2d: 1+w-2y = % .9f" % (i+1, v), flush=True)
mB = min(abs(v) for v in vals)
rep("B1 1+w-2y != 0 at 18 points (numbers)", mB > 1e-6, "min |.| = %.6f" % mB)
# ---------- Part C: exact certificate on y=(1+w)/2 ----------
p, q, tt = sp.symbols('p q t')
D = lambda x: x**4 - Rq(20, 9)*x**3 + Rq(5, 3)*x**2 - Rq(10, 21)*x + Rq(5, 126)
Dt = lambda x: D(1 - x)
yy = (1 + w)/2
k = sp.numer(sp.together(D(w)*Dt(yy) - Dt(w)*D(yy)))
rep("C0 k(w) nonzero", sp.expand(k) != 0, "degree %d" % sp.degree(k, w))
L1 = [p**(e+2)/Rq(e+2) for e in range(3)]
L2 = [(p*q**(e+2)/Rq(e+2) - q**(e+3)/Rq(e+3))*p*D(p) + p**(e+3)/Rq(e+3)*q*D(q)
      for e in range(3)]
L3 = [yy**e*(1-yy)**2*D(w) - w**e*(1-w)*(1+2*w-3*yy)*D(yy) for e in range(3)]
decided, nfac = True, 0
for f, mult in sp.factor_list(k, w)[1]:
    red = lambda e: sp.rem(sp.expand(e), f, w)
    name = "factor deg %d" % sp.degree(f, w)
    if red(w*(w-1)*(w+1)) == 0:
        print("  excluded (w or y in {0,1}):", f, flush=True); continue
    den = red(D(w) - Dt(w))
    if den == 0 or red(D(w)) == 0:
        print("  excluded (no lambda, or lambda = 0):", f, flush=True); continue
    nfac += 1
    lam = red(D(w)*sp.invert(den, f, w))
    s1 = red((20 - 4*lam)/9 - w - yy)
    s2 = red(((1-lam)*Rq(5, 126) + lam*Rq(1, 126))*sp.invert(red(w*yy), f, w))
    diff = sp.Poly(sp.expand((1-lam)*D(tt) + lam*Dt(tt)
                             - (tt-w)*(tt-yy)*(tt**2 - s1*tt + s2)), tt)
    rep("C1 " + name + ": m_lambda = (t-w)(t-y)(t^2-s1 t+s2) mod f",
        all(red(c) == 0 for c in diff.all_coeffs()))
    disc = red(s1**2 - 4*s2)
    print("  disc(p,q) mod f is", "ZERO (p=q, excluded)" if disc == 0 else "nonzero", flush=True)
    M = sp.Matrix([L1, L2, [red(e) for e in L3]])
    detA = sp.expand(M.det().subs(q, s1 - p))
    r = sp.rem(detA, p**2 - s1*p + s2, p)
    a1, a0 = red(sp.expand(r).coeff(p, 1)), red(sp.expand(r).coeff(p, 0))
    nrm = red(a0**2 + a0*a1*s1 + a1**2*s2)
    good = (nrm != 0) or (disc == 0)
    decided = decided and good
    rep("C2 " + name + ": norm of Det_A nonzero mod f (exact)", good,
        "t=%.0fs" % (time.time() - t0))
rep("C3 at least one admissible factor examined", nfac > 0, "count %d" % nfac)
# ---------- verdict ----------
allA = all(ok)
if allA and decided and nfac > 0:
    print("VERDICT: 154B and 154C algebra exact (part A); y=(1+w)/2 admits no U-block "
          "solution, exact by reduction modulo each irreducible factor (part C); part B "
          "is 12-digit numbers only. Patterns (5,8),(6,8),(5,9),(6,9) of (I5) are empty.")
else:
    print("VERDICT: not decided; see FAIL lines (part A exact algebra, part C exact, "
          "part B numbers).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

Notes on the script:
- Part C uses the forms (L1), (L2), (L3) exactly as recorded in the notebook (140A) and tested by EN.
- λ = D(w)/(D(w) − D̃(w)) comes from m_λ(w) = 0; the sum and product of roots of m_λ give s_1, s_2, and C1 checks the full factorisation.
- A factor is "excluded" only for a printed reason. If every factor is excluded, C3 fails and nothing is claimed.


---

<!-- session 155, 2026-12-27 21:58, 20 min -->

## 1. STATE

**Inputs.** No output of Script EX or Script EY was given to me. Nothing below uses either.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except row 22 at leaf (I5): M = 1, m = 5, 12 ∉ S, case (I). In (I5) write t for the highest T-stage below 10.
- t = 9 is empty (154C, proof).
- t = 8 forces y = (1+w)/2, c_8 = w and β = 1 (154B, proof).

**What this session changed.**

- **Lemma 155.1 (three columns) [PROOF].** Under D(1), let 8 < 9 < 10 be weighted stages at pairwise distinct nodes q, w, y ≠ 1. Suppose the columns 8, 9, 10 satisfy the top identities with right-hand sides C_r(c_j)·R(j) (C_2 ≠ 0 constant, C_3 constant, C_4 affine in the node), and (RA)(j) = β(c_j − y)R(j) with only stages 9 and 10 contributing. Then the four equations at column 8 are inconsistent: their compatibility condition is b_8(1−q)²(3y−2w−1)·9(1−y)(q−w)²(q−y) = 0.
- **Theorem 155A [PROOF, given the (I5) frame 136.1(b), 138.1, 139.2(a)–(c), 20C, 13A and 154C].** In (I5), t ≤ 7 is impossible. So patterns (5,6), (5,7), (6,7) are empty by hand proof. No node set, no EN point and no T-side equation is used.
- **So (I5) is now only t = 8** (patterns (5,8), (6,8)). There y = (1+w)/2 fails at all 18 EN points by |1+w−2y| ≥ 0.092 (numbers, 154D). The exact certificate is EY part C, whose output I have not seen.
- **Session 154 refereed:** 154.0, 154C and 154B re-derived with all constants; they stand. 154A needs the unstated hypothesis κ′ ≠ 0 (Q nonzero on the U′-nodes). 154A and 154.2 are no longer on the critical path.
- **153C(c) [SKETCH] scope.** The column equation (RA) at column u_2 is not implied by the U-rows: by 155.1 it is inconsistent there, while the U-rows have 18 solutions. 153C(c) can only concern the Δ-equations. Nothing rests on it.

**Frame of the one remaining piece, (I5) with t = 8** (to carry). Write ψ = 1−y, ϑ = 1−q, σ = 1/(2b_11(1−γ)).
- T = {2,3,4,r,8,11} with r ∈ {5,6}; U = {1,u_1,7,9,10,12} on distinct nodes 0, p, q, w, y, 1.
- S = {g,11} at γ with b_g = −b_11; τ = Q(c) on T; Z′ = T∖S.
- N_5 = span(ρ_S, R) and 𝒩 = span(ρ_S, R, c∘R), with R = a_11 − a_g.
- Δ_2 = αρ_S, Δ_3 = α_3ρ_S + β_3R, Δ_4 = α_4ρ_S + (β_4+β_4′c)∘R, RA = β(c−y)∘R.
- Forced: 1−w = 2ψ, c_8 = w, β = 1, σβ_4′ = ψ/4.
- R(10) = σb_10ψ², R(9) = −4σb_9ψ², a_{10,9} = 4ψb_9/b_10.
- Column 8: b_9a_98 = R(8)/(12σψ), b_10a_{10,8} = −2R(8)/(3σψ).
- Column 7 [PROOF by hand; EZ part D checks]: R(7) = σb_7ϑ²(2ψ−ϑ)/ψ, b_9a_97 = b_7ϑ²(ϑ−ψ)/(12ψ²), b_10a_{10,7} = b_7ϑ²(ϑ−ψ)/(3ψ²), R(8)a_87 = σb_7ϑ²(ψ−ϑ)(2ψ−ϑ)/ψ ≠ 0.
- (L3) becomes Q(y)D(w) + 2Q(w)D(y) = 0.

**Agenda.**

| Item | Status |
|---|---|
| 1 (R+E lead) | settled (153) |
| 2 | void |
| 3 (V) | settled (153) |
| 4 (E, (I5)) | in progress: t ≤ 7 and t = 9 empty by proof; t = 8 empty on numbers, exact step EY pending |
| 5 (ansatz) | not triggered; no candidate |
| 6 (H) | open, planned 159–161 |
| 7 (X) | closed as far as possible |
| 8 (G) | interim at 158, final in 171–172 |
| 9 (W) | W1, W2 written; row 22 part becomes writable once t = 8 is exact |

**Where session 156 starts.**
1. Read the outputs of EY and EZ if they are given. If EY prints ALL PASS, row 22 is empty with an exact last step, and the statement "no D(1) method" then rests on the table as in 147 with rows 21 and 22 closed.
2. If EY is not available or fails at a factor, treat t = 8 by hand from the frame above. Three unused sources of equations:
   - the U-block on the line y = (1+w)/2, with (L3) in the form above;
   - R̃ = (c−w)∘R ∈ 𝒩, which vanishes at stages 8, 9, 11, 12, so that R̃A ∈ N_3 has entries (y−w)R(10)a_{10,j} at j = 7, 8, 9, with N_3 = span(ρ_S, R, c∘R, c²∘R, κ_4, b∘p_4(c));
   - for V ∈ τ∘P_3(c): (AV)_i ∈ span(c_iD(c_i), c_iJ(c_i)) at the U-rows i (140.1, j = 6).
3. Try Lemma 155.1 on row 21, leaf L-K case (I). It has the same top (S a cancelling pair, N_5 = span(ρ_S, R)), so a hand proof may replace EL/EU there [CONJECTURE].
4. Calibration (3.4).

```json
{"session": 155,
 "item": "R+E: row 22, leaf (I5), U-column 8",
 "verdict": "row 22, leaf (I5): patterns (5,6),(5,7),(6,7) (highest T-stage below 10 at most 7) are EMPTY BY HAND PROOF: three-column Lemma 155.1 and Theorem 155A show that with U-stages 8,9,10 at distinct nodes q,w,y the equations Delta_2, Delta_3, Delta_4 and RA = beta(c-y)R at column 8 have compatibility condition 9 b_8 (1-q)^2 (3y-2w-1)(1-y)(q-w)^2 (q-y) = 0, impossible; no EN point and no T-side equation used. Session 154 refereed, stands (154.0, 154B, 154C re-derived; 154A needs kappa' != 0). (I5) is now only t = 8 (patterns (5,8),(6,8)): y = (1+w)/2, c_8 = w, beta = 1, empty on numbers at EN's 18 points (margin 0.092); exact certificate Script EY pending, its output not given to me. Script EZ checks 155.1 exactly. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 154",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 empty (155A, proof), t = 9 empty (154C, proof), t = 8 empty on numbers (154B + EN), exact step EY pending",
  "F": "open: c_12 != 1; outside this run",
  "G": "issued in full in session 147; interim at 158, final in 171-172",
  "H": "as in 147: cited are Butcher's bound and Fang's Theorem 2 in (F2-i), (F2-ii), (F2-iii); work planned for 159-161",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); new: Lemma 155.1 may give a hand proof for row 21 L-K case (I), to check",
  "W": "in progress: W1 (149), W2 (150) written; row-8 part and row-22 part next"},
 "next": "E: read EY and EZ; if EY is missing or fails, t = 8 by hand from the frame in the STATE; then 155.1 on row 21 and the calibration test",
 "all_settled": false}
```

## 2. Check of the previous session

**154.0 [CHECKED].** At column g the top identity contains b_gG_r(γ) = −b_11G_r(γ), and the right side contains α_rρ_S(g) = −α_r with α_r = Δ_r(11) = b_11G_r(γ). They cancel. The two S-terms above any column j add to b_11(γ^{r−1}−1)R(j).

**Δ_2 = αρ_S [CHECKED from visible text].** By Corollary 20C, μ_T(Δ_2) = 0 and μ_U(Δ_2) = 0. The six U-nodes are distinct, the four stages of T∖S sit alone on their nodes, and g and 11 share γ. So Δ_2 = α(e_11 − e_g).

**𝒩 = span(ρ_S, R, c∘R) [CHECKED].** In case (I), R ≠ 0 on T. Q·μ_T(R) ⊥ P_3 on five nodes then gives nonzero R at all five lower T-stages, on five distinct nodes. So c∘R ∉ span(ρ_S, R), and dim 𝒩 = 3 (13A).

**154C [CHECKED].** For a T-stage j with u_3 < j < 10 and ρ = R(j) ≠ 0:
- r = 2: b_10(y−1)a_{10,j} = b_11(1−γ)ρ.
- r = 3, with β_3 = b_11(1−γ)(1+2y−3γ)/3: (1+y) − (1+γ) = (1+2y−3γ)/3, so y = 1. ✗

**154B [CHECKED], all four steps.**
- (i) The two linear equations and their solution for b_9X and b_10Y.
- (ii) I_y(φ) = (1−y)³(2w−1−y)/12; the coefficient of θ is 3(w−y)²; the formulas for θ−w and θ−y.
- (iii) β = −(1−y)/(1+2w−3y).
- (iv) The difference of the two sides is −ρ(1−w)(1+w−2y)/(3(w−y)).

Second route for (ii): columns 8 and 9 would share Λ(w) once θ = w, which forces I_w ∈ span(ev_w, ev_y) on cubics vanishing at 1, that is 2y = 1+w.

**154D [CHECKED on six of the 18 values]:** points 1, 2, 5, 6, 16, 17 give 0.123, 0.106, −0.148, −0.110, 0.092, −0.159.

**154A [CHECKED, with one missing hypothesis].** The formula R = N/(QΠ′) on U′ divides by Q(c_j). If κ′ = 0 then Q(y) = Q(w) = 0 and the formula fails. The lemma holds for κ′ ≠ 0. Not used below.

**154.2 [CHECKED]** for c_2c_3c_4 ≠ 0. Not used below.

**Script EY (read as text).** Part C uses (L1), (L2), (L3) as in 140A. The sum and product of the two other roots, (20−4λ)/9 − w − y and ((1−λ)·5/126 + λ/126)/(wy), are right. It tests Det_A only and reports a vanishing norm as undecided. I find no error in it.

No [ERROR] in session 154.

## 3. Work

### 3.0 Notation

𝒬 is the space of cubics vanishing at 1, written φ = Σ_{r=2}^4 q_r(t^{r−1} − 1). I_x(φ) = ∫_x^1 φ, so Σ q_rG_r(x) = −I_x(φ). Put ω = 1−w, ψ = 1−y, ϑ = 1−q. Test functions: φ_2 = (t−1)(t−y), φ_3 = (t−1)(t−w), φ_1 = (t−1)(t−w)(t−y).

Integrals (substitute s = 1−t):
- for φ = (t−1)(t−c): I_x(φ) = −(1−x)²(3(1−c) − 2(1−x))/6;
- I_x(φ_1) = −(1−x)²[6ωψ − 4(ω+ψ)(1−x) + 3(1−x)²]/12.

### 3.1 Lemma 155.1 (three columns) [PROOF]

**Hypotheses.** An explicit tableau with weights b_8, b_9, b_10 ≠ 0 at stages 8 < 9 < 10 with nodes q, w, y, pairwise distinct and ≠ 1. A row R and constants C_2 ≠ 0, C_3, C_4^0, C_4^1, β such that for j ∈ {8, 9, 10}:

- (T_r), r = 2, 3, 4: Σ_{l∈{9,10}, l>j} b_l(c_l^{r−1} − 1)a_lj + b_jG_r(c_j) = C_r(c_j)·R(j), with C_4(x) = C_4^0 + C_4^1x;
- (RA): Σ_{l∈{9,10}, l>j} R(l)a_lj = β(c_j − y)R(j).

**Claim.** No such data exist.

**Proof.** Put σ = 1/(2C_2). Summing q_r·(T_r) gives, for φ ∈ 𝒬,

(T_φ) Σ_{l>j} b_lφ(c_l)a_lj − b_jI_{c_j}(φ) = σ^{−1}Λ(c_j)(φ)·R(j), with Λ(x)(φ) = q_2/2 + σq_3C_3 + σq_4C_4(x).

Λ depends on x only through σC_4^1·q_4·x.

*Step 1, column 10.* (T_φ) reads −b_10I_y(φ) = σ^{−1}Λ(y)(φ)R(10).
- φ = t−1 gives R(10) = σb_10ψ² ≠ 0.
- Hence Λ(y) = −I_y/ψ², and Λ(x)(φ) = −I_y(φ)/ψ² + ε(x−y)q_4 with ε = σC_4^1.

*Step 2, column 9.* (T_φ) reads b_10φ(y)a_{10,9} − b_9I_w(φ) = σ^{−1}Λ(w)(φ)R(9).
- φ_2 (vanishes at y; Λ = ψ/6): R(9) = σb_9ω²(3ψ−2ω)/ψ.
- φ = t−1: a_{10,9} = b_9ω²(ω−ψ)/(b_10ψ²) ≠ 0.
- (RA) at column 9: R(10)a_{10,9} = β(w−y)R(9). The left side is nonzero, so **3ψ ≠ 2ω** and β = −ψ/(3ψ−2ω).
- φ_1: using (2ω−ψ)(2ω−3ψ)... explicitly (ψ−2ω)(3ψ−2ω) − ω(ω−2ψ)·(−1)·… = 3(ω−ψ)², one gets ε = ψ(ψ−ω)/(4(3ψ−2ω)).

*Step 3, column 8.* Unknowns X′ = b_9a_98, Y′ = b_10a_{10,8}, ρ′ = R(8)/σ.
- φ_2: ω(ω−ψ)X′ = [ψρ′ − b_8ϑ²(3ψ−2ϑ)]/6.
- φ_3: ψ(ω−ψ)Y′ = [b_8ϑ²(3ω−2ϑ) − (3ω−2ψ)ρ′]/6.
- φ_1 (kills X′ and Y′), with Λ(q)(φ_1) = −ψN_1/(12(3ψ−2ω)):

  (E1) ψN_1ρ′ = −b_8ϑ²(3ψ−2ω)P_1, where N_1 = 4ω² − 5ωψ − 3ϑ(ω−ψ) and P_1 = 6ωψ − 4(ω+ψ)ϑ + 3ϑ².
- (RA) at column 8: ω²(3ψ−2ω)X′/ψ + ψ²Y′ = −ψ(ψ−ϑ)ρ′/(3ψ−2ω). Insert X′ and Y′:
  - the ρ′-terms on the left add to −(ω+ψ)ρ′/3;
  - the b_8-terms add to b_8ϑ²P_2/(3ψ), with P_2 = 3ωψ − ϑ(2ω−ψ).

  So (E2) ψM_1ρ′ = −b_8ϑ²(3ψ−2ω)P_2, with M_1 = 2ω² − ωψ − 3ψϑ.

*Step 4.* M_1·(E1) − N_1·(E2) gives b_8ϑ²(3ψ−2ω)(P_2N_1 − P_1M_1) = 0. Expanding both products:

**P_2N_1 − P_1M_1 = 9ψ(ϑ−ω)²(ϑ−ψ) = 9(1−y)(q−w)²(y−q).**

(Constant term −9ω²ψ²; ϑ-term 9ωψ(ω+2ψ); ϑ²-term −9ψ(2ω+ψ); ϑ³-term 9ψ.) Every factor of b_8ϑ²(3ψ−2ω)·9ψ(ϑ−ω)²(ϑ−ψ) is nonzero. ✗ ∎

**Hand example.** Take w = −1, y = 0, q = −2, all b = 1, σ = 1. Solving the raw identities column by column gives:
- R(10) = 1, R(9) = −4, a_{10,9} = 4, β_4′ = 1/4, β = 1;
- a_98 = 3/2, a_{10,8} = 6, R(8) = −9.

The (RA) residual is −6 + 6 − 18 = −18. The closed form 3σb_8ϑ²(ϑ−ω)²(ϑ−ψ)/N_1 gives 3·9·1·2/(−3) = −18.

**Remarks.**
- For q = w the system is consistent, with R(8)/b_8 = R(9)/b_9. The double factor (q−w)² is the "twin at node w" solution, and 154B's c_8 = w is its zero-weight form.
- C_3 and the constant part of C_4 play no role; only C_2 ≠ 0 does.

### 3.2 Theorem 155A [PROOF]

**Statement.** In (I5), the highest T-stage below 10 is not ≤ 7. Hence patterns (5,6), (5,7), (6,7) are empty.

**Proof.** Suppose t ≤ 7.

- By 139.2(a), (b): s = 11, j_1 = 10, and the stages 2..9 are the five lower T-stages and u_1 < u_2 < u_3. So 8, 9 ∈ U, and U∖{1} is weighted: b_8b_9b_10 ≠ 0.
- By 138.1(c), case (I), the six U-nodes are distinct. So q, w, y are distinct and ≠ 1.
- g ≤ 7 < 8, and R(11) = R(12) = 0. So for j ∈ {8, 9, 10} the weighted stages above j off node 1 are those of {9, 10} above j, and S. The two S-terms give b_11(γ^{r−1}−1)R(j) (154.0).
- Δ_2 = αρ_S (section 2). Δ_3 ∈ N_5 = span(ρ_S, R) and Δ_4 ∈ 𝒩 = span(ρ_S, R, c∘R) (Fang's Lemma 8; 136.1(b); section 2). ρ_S vanishes on U. So (T_r) holds with C_2 = b_11(1−γ) ≠ 0, C_3 = β_3 + b_11(1−γ²), C_4(x) = β_4 + b_11(1−γ³) + β_4′x. Here γ ≠ 1 by 138.1(a).
- RA ∈ N_4 vanishes at stages 12, 11, 10, and R(10) ≠ 0 = R(11). So RA = β(c−y)∘R (139.2(d), re-derived in 154). At columns 9 and 8 only R(10)a_{10,j} and R(9)a_{9,j} contribute. So (RA) holds.

Lemma 155.1 gives the contradiction. ∎

The proof uses no T-node, no entry of a T-row or T-column, no (L1)–(L4), and no EN output. It uses 69A nowhere: r is irrelevant.

**Corollary 155B.** (I5) is non-empty only if t = 8. Then, by 154B, y = (1+w)/2, c_8 = w, β = 1. Status of that piece: [CHECKED on numbers] empty at EN's 18 points; exact step [NEEDS COMPUTATION] (EY part C, proposed in 154).

### 3.3 The piece t = 8: data at column 7 [PROOF]

Here u_2 = 7, and stage 8 has zero weight or is g. So the three equations (T_φ) at column 7 are exactly those of Step 3 with b_8 replaced by b_7, and with ω = 2ψ (so 3ψ−2ω = −ψ, N_1 = 3ψ(2ψ−ϑ), P_1 = 3(2ψ−ϑ)²).
- (E1): ρ′ = b_7ϑ²(2ψ−ϑ)/ψ.
- φ_2, φ_3: X′ = b_7ϑ²(ϑ−ψ)/(12ψ²) and Y′ = b_7ϑ²(ϑ−ψ)/(3ψ²).
- (RA) now has the extra term R(8)a_87. With R(9)/b_9 = −4σψ², R(10)/b_10 = σψ² and β = 1, the two U-terms cancel, and R(8)a_87 = σ(ψ−ϑ)ρ′ = σb_7ϑ²(ψ−ϑ)(2ψ−ϑ)/ψ.

So a_87 ≠ 0, and column 7 has no surplus equation. A hand proof of t = 8 needs a second relation for a_87 or the U-block; see the STATE.

### 3.4 Remarks

- **Negative coordinates (agenda item 4).** The frame of (I5) admits them. It uses only that the six U-nodes are distinct and real, with p, q, w, y ∉ {0, 1}. No step confines a node to [0, 1]. For t ≤ 7 the question is void by 155A; for t = 8 all 18 points fail 154B's condition, whatever their sign.
- **Calibration test [CONJECTURE, to be checked on stored data].** In the c6 = c12 13-stage set, Δ_2 = α(e_12 − e_6), R = a_12 − a_6, N_5 = span(Δ_2, R). If also N_4-rows vanishing at stage 13 are span(Δ_2, R, c∘R), Lemma 155.1 applies to columns 9, 10, 11. It then predicts that one of the following holds: c_9 ∈ {c_10, c_11}; or one of b_9, b_10, b_11 is zero; or c∘R ∈ span(Δ_2, R). If the stored tableau shows none of these, Lemma 155.1 or my reading of its hypotheses is wrong, and that must be reported.
- **Row 21.** Leaf L-K case (I) has S a cancelling pair and N_5 = span(ρ_S, R). Whether 𝒩 = span(ρ_S, R, c∘R) and three adjacent weighted U-columns occur there I cannot see from the visible text.

## 4. Computations to run

**Script EZ.**

*Purpose.*
- A: columns 10 and 9 from the raw top identities (R(10), R(9), a_{10,9}, β_4′, β).
- B: column 8. B1: closed form of the (RA) residual. B2, B3: the 4×4 compatibility determinant and its factors.
- C: the polynomial identity of Step 4.
- D: the t = 8 data of 3.3.
- E: the hand example, and consistency at q = w.

All exact.

*Confirming outcome.* ALL PASS confirms the algebra of Lemma 155.1. The hypotheses of Theorem 155A are a hand argument and are not tested.

*Refuting outcome.* A FAIL in B1, B2 or C refutes the lemma's algebra. A FAIL in B3 means an unlisted factor in (w, y), which would need a separate look.

*Expected time.* Under one minute.

```python
import sympy as sp, time
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
Z = lambda e: sp.simplify(e) == 0
w, y, q, ga, b8, b9, b10, b11 = sp.symbols('w y q gamma b8 b9 b10 b11')
R10, R9, R8, a109, a98, a108 = sp.symbols('R10 R9 R8 a109 a98 a108')
be3, be4, be4p, be = sp.symbols('be3 be4 be4p be')
G = {2: lambda x: (1-x)**2/2, 3: lambda x: (1-x)**2*(2+x)/3,
     4: lambda x: (1-x)**2*(3+2*x+x**2)/4}
Bc = {2: lambda x: 0, 3: lambda x: be3, 4: lambda x: be4 + be4p*x}
def Dl(r, above, Rj, bj, xj):
    # Delta_r(j) minus its R-part, from the top identity under D(1);
    # above = list of (b_l, c_l, a_lj) for the weighted U-stages above column j
    return (sum(bl*(cl**(r-1) - 1)*al for bl, cl, al in above)
            + b11*(ga**(r-1) - 1)*Rj + bj*G[r](xj) - Bc[r](xj)*Rj)
sig = 1/(2*b11*(1 - ga))
# ---------- Part A: columns 10 and 9 fix every constant ----------
c10 = {r: Dl(r, [], R10, b10, y) for r in (2, 3, 4)}
vR10 = sp.solve(c10[2], R10)[0]
vbe3 = sp.solve(c10[3].subs(R10, vR10), be3)[0]
vbe4 = sp.solve(c10[4].subs(R10, vR10), be4)[0]            # still contains be4p
c9 = {r: Dl(r, [(b10, y, a109)], R9, b9, w).subs(be3, vbe3) for r in (2, 3, 4)}
s9 = sp.solve([c9[2], c9[3]], [a109, R9], dict=True)[0]
va109, vR9 = sp.simplify(s9[a109]), sp.simplify(s9[R9])
vbe4p = sp.solve(c9[4].subs(be4, vbe4).subs({a109: va109, R9: vR9}), be4p)[0]
vbe4 = sp.simplify(vbe4.subs(be4p, vbe4p))
vbe = sp.solve(vR10*va109 - be*(w - y)*vR9, be)[0]
rep("A1 R(10) = sigma b10 (1-y)^2", Z(vR10 - sig*b10*(1-y)**2))
rep("A2 R(9) = sigma b9 (1-w)^2 (1+2w-3y)/(1-y)",
    Z(vR9 - sig*b9*(1-w)**2*(1+2*w-3*y)/(1-y)))
rep("A3 a_{10,9} = b9 (1-w)^2 (y-w)/(b10 (1-y)^2)",
    Z(va109 - b9*(1-w)**2*(y-w)/(b10*(1-y)**2)))
rep("A4 sigma*beta4' = (w-y)(1-y)/(4(1+2w-3y))",
    Z(sig*vbe4p - (w-y)*(1-y)/(4*(1+2*w-3*y))))
rep("A5 beta = -(1-y)/(1+2w-3y)", Z(vbe + (1-y)/(1+2*w-3*y)))
# ---------- Part B: column 8 (U-stage, weight b8, node q) ----------
C = {be3: vbe3, be4: vbe4, be4p: vbe4p}
c8 = [Dl(r, [(b9, w, a98), (b10, y, a108)], R8, b8, q).subs(C) for r in (2, 3, 4)]
ra8 = vR9*a98 + vR10*a108 - vbe*(q - y)*R8
un = [a98, a108, R8]
s8 = sp.solve(c8, un, dict=True)[0]
res = sp.simplify(ra8.subs(s8))
N1 = 4*w**2 - 5*w*y + 2*y - 1 - 3*q*(w - y)
rep("B1 RA residual = 3 sigma b8 (1-q)^2 (q-w)^2 (y-q)/N1",
    Z(res - 3*sig*b8*(1-q)**2*(q-w)**2*(y-q)/N1), "t=%.0fs" % (time.time()-t0))
M = sp.Matrix([[sp.diff(e, u) for u in un] + [e.subs({u: 0 for u in un})]
               for e in c8 + [ra8]])
d = sp.factor(sp.together(M.det()))
rest = sp.cancel(d/(b8*(q-1)**2*(q-w)**2*(q-y)))
rep("B2 compatibility det = b8 (1-q)^2 (q-w)^2 (q-y) * (factor free of q, b8), nonzero",
    d != 0 and not rest.has(q) and not rest.has(b8))
print("  remaining factor:", sp.factor(rest), flush=True)
allowed = [b9, b10, b11, y-1, w-1, w-y, ga-1, 2*w-3*y+1]
bad = [f for f, m in sp.factor_list(sp.numer(sp.together(rest)))[1]
       if not any(sp.expand(f-g) == 0 or sp.expand(f+g) == 0 for g in allowed)]
rep("B3 remaining numerator factors only among b9,b10,b11,1-y,1-w,w-y,1-gamma,1+2w-3y",
    not bad, "unexpected: %s" % bad)
# ---------- Part C: the identity of Step 4 ----------
om, ps, th = sp.symbols('omega psi theta')
P1 = 6*om*ps - 4*(om+ps)*th + 3*th**2
Nn = 4*om**2 - 5*om*ps - 3*th*(om-ps)
P2 = 3*om*ps - th*(2*om-ps)
M1 = 2*om**2 - om*ps - 3*ps*th
rep("C1 P2*N1 - P1*M1 = 9 psi (theta-omega)^2 (theta-psi)",
    sp.expand(P2*Nn - P1*M1 - 9*ps*(th-om)**2*(th-ps)) == 0)
rep("C2 N1 in node variables",
    sp.expand(Nn.subs({om: 1-w, ps: 1-y, th: 1-q}) - N1) == 0)
# ---------- Part D: the t = 8 data (w = 2y-1; column 7 has weight b8 here) ----------
t8 = {w: 2*y - 1}; psi, tht = 1 - y, 1 - q
rep("D1 beta = 1 and sigma*beta4' = psi/4 at w = 2y-1",
    Z(vbe.subs(t8) - 1) and Z((sig*vbe4p).subs(t8) - psi/4))
rep("D2 R(7) = sigma b7 th^2 (2psi-th)/psi",
    Z(s8[R8].subs(t8) - sig*b8*tht**2*(2*psi-tht)/psi))
rep("D3 b9 a_97 = b7 th^2 (th-psi)/(12 psi^2), b10 a_{10,7} = b7 th^2 (th-psi)/(3 psi^2)",
    Z(b9*s8[a98].subs(t8) - b8*tht**2*(tht-psi)/(12*psi**2)) and
    Z(b10*s8[a108].subs(t8) - b8*tht**2*(tht-psi)/(3*psi**2)))
rep("D4 R(8) a_87 = -residual = sigma b7 th^2 (psi-th)(2psi-th)/psi",
    Z(-res.subs(t8) - sig*b8*tht**2*(psi-tht)*(2*psi-tht)/psi))
# ---------- Part E: hand example and the coincident-node solution ----------
ex = {w: -1, y: 0, q: -2, ga: 0, b11: sp.Rational(1, 2), b8: 1, b9: 1, b10: 1}
vals = [s8[a98].subs(ex), s8[a108].subs(ex), s8[R8].subs(ex), res.subs(ex)]
rep("E1 hand example: a98 = 3/2, a108 = 6, R8 = -9, residual = -18",
    vals == [sp.Rational(3, 2), 6, -9, -18], str(vals))
rep("E2 residual vanishes identically at q = w (twin solution)", Z(res.subs(q, w)))
# ---------- verdict ----------
if all(ok):
    print("VERDICT: Lemma 155.1 algebra exact: with U-stages 8, 9, 10 at distinct nodes "
          "q, w, y (none 1) and b8 != 0, the column-8 system (Delta_2, Delta_3, Delta_4, RA) "
          "is inconsistent. NOT tested here: the hypotheses of Theorem 155A (hand frame of "
          "(I5)). Part D: exact formulas for the remaining case t = 8.")
else:
    print("VERDICT: not confirmed; see FAIL lines (all parts are exact algebra).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Script EY** (session 154) remains the exact step for t = 8. I do not re-issue it; reading it as text, I found no error (section 2).


---

<!-- session 156, 2026-12-27 22:12, 14 min -->

## 1. STATE

**Inputs.** No output of Scripts EX, EY or EZ was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except row 22 at leaf (I5): M = 1, m = 5, 12 ∉ S, case (I). With t the highest T-stage below 10:
- t = 9 is empty (154C, proof);
- t ≤ 7 is empty (155A, proof);
- t = 8 forces y = (1+w)/2, c_8 = w, β = 1 (154B, proof).

**What this session changed.**

- **Session 155 refereed; it stands.** Lemma 155.1 was re-derived step by step with every constant, and the hypotheses of Theorem 155A were checked against the frame. No error.
- **154B confirmed by a third route.** It is the zero-weight case of Step 3 of 155.1: N_1 = M_1 = 0 gives (2ω − 3ψ)(ω − 2ψ) = 0 (section 2).
- **Proposition 156.1 [PROOF].** In (I5) with t = 8, w is a root of the twin sextic
  S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1.
  Then λ = D(w)/(D(w) − D̃(w)), and p, q are the roots of t² − s_1t + s_0 with s_1 = (20 − 4λ)/9 − (1 + 3w)/2 and s_0 = (5 − 4λ)/(63w(1 + w)).
- **Hand numbers, not certified.** S changes sign in (−0.62, −0.61) and in (0.400, 0.404). I find no other real root; the Sturm count is in Script FA. The two node sets are roughly:
  - w ≈ −0.618, y ≈ 0.191, {p, q} ≈ {0.525, 0.840}, λ ≈ 2.89;
  - w ≈ 0.404, y ≈ 0.702, {p, q} ≈ {0.135, 0.920}, λ ≈ 0.14.
- **Lemma 156.2 [PROOF].** For t = 8 there is a fifth linear form in Q:
  (L5) (1 − q)(q − w)·Q(q)·D(y) = (1 − y)²·Q(y)·D(q).
- **Theorem 156A [PROOF of the reduction].** (I5) with t = 8 is non-empty only if, at a root w of S and one of the two orders of (p, q), the 5 × 3 matrix (L1, L2, L3, L4, L5) has rank ≤ 2. This is a finite test at explicit algebraic points, at most four real ordered quadruples.
- **Script FA [NEEDS COMPUTATION]** decides it exactly and independently of EY. For each irreducible factor f of S it works in ℚ[w]/f, adjoins p with p² = s_1p − s_0, and computes the norm of each 3 × 3 minor (the product over both orders of (p, q), Lemma 142.1). A nonzero norm excludes every root of f, real or complex. Its decision uses only the minors of (L1..L4), which is Theorem 140A; (L5) is reported separately. It has a positive control: at two of EN's 18 points the same code must show Det_A and Det_B vanishing in the listed ordering only.
- **Status of t = 8 on numbers (unchanged).** It is empty by 154D: none of EN's 18 points has 1 + w = 2y (margin 0.092). The two node sets above agree with that: neither (w, y) pair appears in EN's list.
- **No surplus at the top columns [SKETCH] (3.4).** The rows Δ_5 and ((c − w)∘R)A lie in N_3, and each brings four unknown constants against four column equations (10, 9, 8, 7). A hand proof of t = 8 from the columns 7 to 10 alone is not available by this route.

**Frame of (I5) with t = 8** (to carry). ψ = 1 − y, ϑ = 1 − q, σ = 1/(2b_11(1 − γ)).
- T = {2, 3, 4, r, 8, 11}, r ∈ {5, 6}. U = {1, u_1, 7, 9, 10, 12} on distinct nodes 0, p, q, w, y, 1.
- S = {g, 11} at γ, b_g = −b_11; τ = Q(c) on T.
- N_5 = span(ρ_S, R), 𝒩 = span(ρ_S, R, c∘R), R = a_11 − a_g, RA = (c − y)∘R.
- 1 − w = 2ψ, c_8 = w, σβ_4′ = ψ/4.
- R(10) = σb_10ψ², R(9) = −4σb_9ψ², R(7) = σb_7ϑ²(2ψ − ϑ)/ψ.
- a_{10,9} = 4ψb_9/b_10; b_9a_97 = b_7ϑ²(ϑ − ψ)/(12ψ²); b_10a_{10,7} = b_7ϑ²(ϑ − ψ)/(3ψ²).
- Linear forms in Q: (L1), (L2), (L4) of 140A; (L3) in the form Q(y)D(w) + 2Q(w)D(y) = 0; (L5).
- Nodes: S(w) = 0, and p, q from s_1, s_0.

**Agenda.**

| Item | Status |
|---|---|
| 1 (R+E lead) | settled (153) |
| 2 | void |
| 3 (V) | settled (153) |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced to one exact finite test (156A); empty on numbers; exact step is FA or EY, both unrun |
| 5 (ansatz) | not triggered; no candidate |
| 6 (H) | open |
| 7 (X) | closed as far as possible |
| 8 (G) | interim at 158, final in 171–172 |
| 9 (W) | W1, W2 written; row 8 and row 22 parts writable |

**Plan for the remaining sessions** (about 16 after this one).
- 157: H, namely (F2-ii) and (E1) as far as the visible text reaches.
- 158: interim G.
- 159–161: W, the row 8 part, then rows 21 and 22.
- 162–170: reserve (H, W, any script output that arrives).
- 171–172: final G.

**Where session 157 starts.**
1. If outputs of EY, EZ or FA are given, read them first. A PASS of FA's B2 line or of EY part C closes row 22 with an exact last step. An UNDECIDED factor in FA must be looked at with (L5) and its printed numbers.
2. Otherwise start item 6 (H), from 20.1, 20B, 23.0, 23.1 and the column identity 139.1, which are visible.
3. Lemma 155.1 on row 21 stays a [CONJECTURE]: the frame of L-K case (I) is not visible to me, and row 21 is already decided exactly (EK, EL, EU).

```json
{"session": 156,
 "item": "R+E: row 22, leaf (I5), t = 8",
 "verdict": "row 22, leaf (I5), piece t = 8 (patterns (5,8),(6,8)): reduced by hand proof to one explicit finite test (Theorem 156A). Proposition 156.1: w and y = (1+w)/2 are twins, so w is a root of the sextic S(w) = 294w^6 - 441w^5 + 98w^4 + 133w^3 - 77w^2 + 14w - 1; lambda, p+q, pq are then rational in w. Hand sign table: real roots near w = -0.618 and w = 0.404 (node sets about {-0.618, 0.191, 0.525, 0.840} and {0.135, 0.404, 0.702, 0.920}), neither in EN's list. Lemma 156.2: a fifth linear form (L5) (1-q)(q-w)Q(q)D(y) = (1-y)^2 Q(y)D(q) from column 7. Script FA decides exactly, independent of EY: norms of the 3x3 minors of (L1..L4) in Q[w]/S with p adjoined, positive control at two EN points; not run. Session 155 refereed, stands (155.1 all steps and constants, 155A hypotheses; 154B re-derived as the zero-weight case of 155.1). (I5) with t = 8 stays empty on numbers (154D); exact step pending (FA or EY). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 155",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 empty (155A, proof), t = 9 empty (154C, proof), t = 8 reduced to the exact finite test of 156A, empty on numbers (154B + EN); exact certificate FA (or EY) unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "issued in full in session 147; interim at 158, final in 171-172",
  "H": "as in 147: cited are Butcher's bound and Fang's Theorem 2 in (F2-i), (F2-ii), (F2-iii); work starts in 157",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); 155.1 on row 21 is a conjecture, frame not visible",
  "W": "in progress: W1 (149), W2 (150) written; row-8 part and row-22 part next (159-161)"},
 "next": "H (item 6) from visible text, unless outputs of EY, EZ or FA are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

Notation: ω = 1 − w, ψ = 1 − y, ϑ = 1 − q; X′ = b_9a_98, Y′ = b_10a_{10,8}, ρ′ = R(8)/σ.

**Top identity and (T_φ) [CHECKED].** Under D(1), Δ_r(j) = Σ_{l>j} b_l(c_l^{r−1} − 1)a_lj + b_jG_r(c_j). The two S-terms add to b_11(γ^{r−1} − 1)R(j). Since Σ q_rG_r(x) = −I_x(φ), summing gives (T_φ) with Λ(x)(φ) = q_2/2 + σq_3C_3 + σq_4C_4(x).

**Step 1 [CHECKED].** φ = t − 1 gives R(10) = σb_10ψ², hence Λ(y) = −I_y/ψ².

**Step 2 [CHECKED].**
- I_x((t−1)(t−c)) = −(1−x)²(3(1−c) − 2(1−x))/6, by s = 1 − t.
- R(9) = σb_9ω²(3ψ − 2ω)/ψ and a_{10,9} = b_9ω²(ω − ψ)/(b_10ψ²).
- β = −ψ/(3ψ − 2ω).
- For ε the garbled line of 155 should read ωψ(2ψ − ω) − ψ(2ω − ψ)(3ψ − 2ω) = 3ψ(ω − ψ)². The result ε = ψ(ψ − ω)/(4(3ψ − 2ω)) is right.

**Step 3 [CHECKED].**
- The φ_2 and φ_3 equations hold as stated.
- Λ(q)(φ_1) = −ψN_1/(12(3ψ − 2ω)), from (2ω − ψ)(3ψ − 2ω) + 3(ψ − ω)(ψ − ϑ) = −N_1.
- In (RA) the ρ′-coefficient is [ω(3ψ − 2ω) − ψ(3ω − 2ψ)]/(6(ω − ψ)) = −(ω + ψ)/3.
- The b_8-numerator is 6ωψ(ω − ψ) − 2ϑ(2ω − ψ)(ω − ψ), which gives P_2/(3ψ).
- M_1 = 3ψ(ψ − ϑ) − (ω + ψ)(3ψ − 2ω) + … = 2ω² − ωψ − 3ψϑ.

**Step 4 [CHECKED]** at the constant term (−9ω²ψ²) and the ϑ³ term (9ψ), and on the hand example: ρ′ = −9, X′ = 3/2, Y′ = 6, residual −18. The elimination M_1·(E1) − N_1·(E2) needs no division.

**Theorem 155A [CHECKED].** For t ≤ 7 the stages 8 and 9 are u_2 and u_3, and g ≤ 7. RA ∈ 𝒩 vanishes at stages 10, 11, 12, with ρ_S(11) = 1 and R(10) ≠ 0, so RA = β(c − y)∘R. The hypotheses of 155.1 hold.

**154B, third route [CHECKED].** Column 8 as a T-column is Step 3 with b_8 = 0. This also covers 8 = g, where the weight terms cancel by 154.0. Since R(8) ≠ 0, (E1) and (E2) read N_1 = 0 and M_1 = 0:
- ϑ = ω(4ω − 5ψ)/(3(ω − ψ)) = ω(2ω − ψ)/(3ψ);
- so 2ω² − 7ωψ + 6ψ² = (2ω − 3ψ)(ω − 2ψ) = 0;
- 2ω = 3ψ is excluded by Step 2, so ω = 2ψ, then ϑ = ω and β = 1.

**3.3 of 155 [CHECKED].** At ω = 2ψ: N_1 = 3ψ(2ψ − ϑ) and P_1 = 3(2ψ − ϑ)². The values of ρ′, X′, Y′ follow, and −4ψ²X′ + ψ²Y′ = 0.

No [ERROR] in session 155.

## 3. Work

### 3.0 Notation

As in sessions 140 and 155. D̃(t) = D(1 − t) = t⁴ − (16/9)t³ + t² − (4/21)t + 1/126. So

m_λ = (1 − λ)D + λD̃ = t⁴ − ((20 − 4λ)/9)t³ + … + (5 − 4λ)/126.

Γ(x, y) is the symmetric polynomial with (x − y)Γ(x, y) = 1323[D(x)D̃(y) − D̃(x)D(y)]. By 103.2, Γ = K_3/60, and Γ(2u, y) is the polynomial G(u, y) of Appendix 4, section 6:

Γ = 588x³y³ − 882(x³y² + x²y³) + 378(x³y + xy³) − 42(x³ + y³) + 1358x²y² − 602(x²y + xy²) + 70(x² + y²) + 280xy − 35(x + y) + 5.

Checks done by hand: the leading term (1323·4/9 = 588), and Γ(x, 1) = 42x³ − 56x² + 21x − 2, the cubic of section 6. Script FA, A1, checks the whole identity.

### 3.1 Proposition 156.1 (the twin sextic) [PROOF]

**Statement.** In (I5) with t = 8:
- (a) Γ(w, y) = 0 with y = (1 + w)/2, that is S(w) = 0;
- (b) D(w) ≠ D̃(w), λ = D(w)/(D(w) − D̃(w)), p + q = (20 − 4λ)/9 − w − y and pq = (5 − 4λ)/(126wy).

**Proof.**

(a) By 140.2, w and y are distinct roots of m_λ. The two equations (1 − λ)D(x) + λD̃(x) = 0, x = w, y, have the nonzero solution (1 − λ, λ), so D(w)D̃(y) − D̃(w)D(y) = 0. Dividing by w − y ≠ 0 gives Γ(w, y) = 0. By 154B, y = (1 + w)/2.

Write Γ = y³A_3 + y²A_2 + yA_1 + A_0 with
- A_3 = 588x³ − 882x² + 378x − 42,
- A_2 = −882x³ + 1358x² − 602x + 70,
- A_1 = 378x³ − 602x² + 280x − 35,
- A_0 = −42x³ + 70x² − 35x + 5.

Then 8Γ(x, (1+x)/2) = (1+x)³A_3 + 2(1+x)²A_2 + 4(1+x)A_1 + 8A_0. The four products have coefficients, from x⁶ down:
- (588, 882, −504, −966, 126, 252, −42);
- (0, −1764, −812, 2464, 448, −924, 140);
- (0, 0, 1512, −896, −1288, 980, −140);
- (0, 0, 0, −336, 560, −280, 40).

The sum is (588, −882, 196, 266, −154, 28, −2) = 2S. Check at x = 1: the sum is 40 = 8Γ(1, 1) = 8·5.

(b) m_λ(w) = D(w) + λ(D̃(w) − D(w)) = 0. If D̃(w) = D(w), then D(w) = 0, against 140.2. The rest is Vieta on m_λ. ∎

**Sign table [hand numbers].** S(−1) = 608, S(−0.62) ≈ +0.60, S(−0.61) ≈ −2.42, S(0) = −1, S(0.15) ≈ −0.164, S(0.3) ≈ −0.20, S(0.400) ≈ −0.011, S(0.404) ≈ +0.001, S(1/2) = 5/16, S(0.7) ≈ 0.69, S(1) = 20. So there are real roots near −0.618 and 0.4037. On (0, 0.4) the largest value I find is about −0.16, so I expect exactly two real roots [NEEDS COMPUTATION: FA, A5]. The decision does not depend on this count.

**The two node sets [hand numbers, three digits].**
- w ≈ −0.618: D(w) ≈ 1.641, D̃(w) ≈ 1.073, λ ≈ 2.89, p + q ≈ 1.365, pq ≈ 0.441, so {p, q} ≈ {0.525, 0.840}.
- w ≈ 0.4037: D(w) ≈ −0.0006, D̃(w) ≈ 0.0036, λ ≈ 0.14, p + q ≈ 1.055, pq ≈ 0.125, so {p, q} ≈ {0.135, 0.920}. The second value of λ is sensitive, because D(w) is small.

Both sets are real and distinct, with no node at 0 or 1, so the frame admits both. The first has a negative node, which the frame allows (155, 3.4). EN's list has no point with (w, y) near (−0.618, 0.191) or (0.404, 0.702). The nearest in shape are points 3 and 7 (λ ≈ 3.2, nodes ≈ {−0.73, 0.19, 0.52, 0.84}); there the negative node is w and y ≈ 0.84.

### 3.2 Lemma 156.2 (the fifth form) [PROOF]

**Statement.** In (I5) with t = 8: (1 − q)(q − w)·Q(q)·D(y) = (1 − y)²·Q(y)·D(q).

**Proof.**
- By 140.4(a), R(7)Q(q)Π_{U′}′(q) = R(10)Q(y)Π_{U′}′(y).
- By 155 (3.3, re-derived in section 2), R(7) = σb_7ϑ²(2ψ − ϑ)/ψ and R(10) = σb_10ψ². These use the top identities at column 7, where the weighted stages above are 9, 10, S and 12; stage 8 has zero weight or is g.
- By 140.2, b_jΠ_{U′}′(c_j) = −λc_0/((1 − c_j)D(c_j)) with λc_0 ≠ 0.
- Substituting: ϑ(2ψ − ϑ)Q(q)/(ψD(q)) = ψQ(y)/D(y), and 2ψ − ϑ = q − w. ∎

The case κ′ = 0 (Q(q) = Q(y) = 0) satisfies (L5) trivially, as for (L3).

### 3.3 Theorem 156A [PROOF of the reduction]

**Statement.** If (I5) with t = 8 holds, there are a root w of S and an ordering (p, q) of the roots of t² − s_1t + s_0 such that, with y = (1 + w)/2, the five linear forms in (k_2, k_1, k_0)

- (L1) Z(p),
- (L2) (pZ(q) − Z_1(q))·pD(p) + Z_1(p)·qD(q),
- (L3) Q(y)(1 − y)²D(w) − Q(w)(1 − w)(1 + 2w − 3y)D(y),
- (L4) det[Z_2(x), xD(x), xJ(x)]_{x = p, q, w},
- (L5) of 156.2

have a common nonzero zero. So all ten 3 × 3 minors vanish there.

**Proof.** (L1) to (L4) are Theorem 140A; its proof uses no T-row and no T-column, so it holds for t = 8. (L2) is 140.3 at level 5 with n eliminated; the division is by pD(p) ≠ 0 only. The nodes are 156.1, and (L5) is 156.2. Q ≢ 0. ∎

**The exact test.** Let f be an irreducible factor of S and K = ℚ[w]/f. If f divides w, w ± 1, D(w) or D(w) − D̃(w), the factor is inadmissible. Otherwise λ, s_1, s_0 ∈ K, and a minor μ(p, q, w) reduces in K[p]/(p² − s_1p + s_0), with q = s_1 − p, to Ap + B. Its norm ν = B² + ABs_1 + A²s_0 ∈ K is the product of μ over the two orders of (p, q). If ν ≠ 0 in K for one minor, then at every root of f, real or complex, in both orders, that minor is nonzero (Lemma 142.1), and the factor is excluded. Script FA does this.

### 3.4 Remarks

- **Why no hand closure at the top columns [SKETCH].** After 154B and 155 (3.3) the columns 10, 9, 8, 7 carry no surplus: the Δ_2, Δ_3, Δ_4 and RA equations determine a_{10,9}, a_98, a_{10,8}, a_97, a_{10,7}, R(7) to R(10) and a_87 in terms of b, ψ, ϑ, R(8). The next rows available are Δ_5 and ((c − w)∘R)A, both in N_3 and zero at stage 12. In N_3 such rows are span(ρ_S, R, c∘R, c²∘R, κ_4 − 5b∘p_4(c)). Each row then has four unknowns (a quadratic at w, y, q and one constant) against four equations. A hand proof must go through the U-block, and that is the finite test of 156A.
- **153C(c).** (L5) is a column equation at a U-column. Whether it follows from the U-rows on root quadruples I do not know. FA prints which minors containing (L5) have nonzero norm; if (L1..L4) leave a factor undecided and a minor with (L5) is nonzero, that settles the sketch in the negative and still excludes the factor.
- **Two certificates.** EY (154) tests Det_A on the line y = (1 + w)/2. FA uses the twin sextic and all four minors of 140A, and it checks its own formulas against EN's zeros. They share only Theorem 140A and 154B.

## 4. Computations to run

**Script FA.**

*Purpose.*
- A: the identity for Γ, the sextic S, the forms (L1), (L2) against 137A's "q = 3p/4", tJ ⊥ P_2, and the Sturm count.
- B: the exact decision for t = 8 (B2), and the check that p, q, w, y are the roots of m_λ in the field (B1).
- C: positive control at EN points 2 and 12.
- D: 60-digit values at the real roots.

*Confirming outcome.* ALL PASS: (I5) with t = 8 is empty, exactly, at every root of S. With 154C and 155A, row 22 is then empty with an exact last step, given the hand frames.

*Refuting or undecided outcome.*
- B2 FAIL means a factor with all four norms zero. The script prints the factor, the (L5) minors and the numbers; that point would be a candidate for item 5.
- C FAIL means my forms do not reproduce EN's zeros. Then B2 is not to be trusted, and the forms must be compared with EN's.
- A5 FAIL only corrects my root count.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp, itertools, time
mp.mp.dps = 60
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
Rq = sp.Rational
x, yv, w, t, p_, q_ = sp.symbols('x y w t p q')
Dx = lambda a: a**4 - Rq(20, 9)*a**3 + Rq(5, 3)*a**2 - Rq(10, 21)*a + Rq(5, 126)
Fr = Rq                                   # constants: exact here, numeric in parts C, D
def pw(a, n):
    r = a*0 + 1
    for _ in range(n): r = r*a
    return r
def Dg(a): return pw(a, 4) - pw(a, 3)*Fr(20, 9) + pw(a, 2)*Fr(5, 3) - a*Fr(10, 21) + Fr(5, 126)
def Jg(a): return pw(a, 3) - pw(a, 2)*Fr(12, 7) + a*Fr(6, 7) - Fr(4, 35)
def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
def rows(p, q, w_, y_):                   # linear forms in (k2, k1, k0), Q = k2 t^2 + k1 t + k0
    s1, s0 = p + q, p*q
    Z  = lambda a, m: pw(a, m+2)*Fr(1, m+2)
    Z1 = lambda a, m: pw(a, m+3)*Fr(1, m+3)
    Z2 = lambda a, m: pw(a, m+4)*Fr(1, m+4) - s1*pw(a, m+3)*Fr(1, m+3) + s0*pw(a, m+2)*Fr(1, m+2)
    ms = (2, 1, 0)
    L1 = [Z(p, m) for m in ms]
    L2 = [(p*Z(q, m) - Z1(q, m))*p*Dg(p) + Z1(p, m)*q*Dg(q) for m in ms]
    L3 = [pw(y_, m)*pw(1 - y_, 2)*Dg(w_) - pw(w_, m)*(1 - w_)*(1 + 2*w_ - 3*y_)*Dg(y_) for m in ms]
    L4 = [det3([[Z2(a, m), a*Dg(a), a*Jg(a)] for a in (p, q, w_)]) for m in ms]
    L5 = [pw(q, m)*(1 - q)*(q - w_)*Dg(y_) - pw(y_, m)*pw(1 - y_, 2)*Dg(q) for m in ms]  # t = 8 only
    return [L1, L2, L3, L4, L5]
M4 = list(itertools.combinations(range(4), 3))          # (0,1,2) = Det_A, (0,1,3) = Det_B
M5 = [c for c in itertools.combinations(range(5), 3) if 4 in c]
# ---------- Part A: identities ----------
Gam = (588*x**3*yv**3 - 882*(x**3*yv**2 + x**2*yv**3) + 378*(x**3*yv + x*yv**3) - 42*(x**3 + yv**3)
       + 1358*x**2*yv**2 - 602*(x**2*yv + x*yv**2) + 70*(x**2 + yv**2) + 280*x*yv - 35*(x + yv) + 5)
rep("A1 (x-y)*Gamma = 1323 [D(x)D(1-y) - D(1-x)D(y)]",
    sp.expand((x - yv)*Gam - 1323*(Dx(x)*Dx(1 - yv) - Dx(1 - x)*Dx(yv))) == 0)
S = 294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1
rep("A2 4*Gamma(w,(1+w)/2) = S(w)", sp.expand(4*Gam.subs({x: w, yv: (1 + w)/2}) - S) == 0)
Ls = rows(p_, q_, w, yv); kk = [1, -Rq(6, 5)*p_, Rq(3, 10)*p_**2]
dot = lambda L: sp.expand(sum(a*b for a, b in zip(L, kk)))
rep("A3 (L1),(L2) reproduce 137A: Q = t^2-6pt/5+3p^2/10 gives -q^2(q-p)^2(4q-3p)/20 * pD(p)",
    dot(Ls[0]) == 0 and sp.expand(dot(Ls[1]) + q_**2*(q_ - p_)**2*(4*q_ - 3*p_)/20*p_*Dx(p_)) == 0)
rep("A4 tJ orthogonal to P_2", all(sp.integrate(t**(k + 1)*Jg(t), (t, 0, 1)) == 0 for k in range(3)))
rep("A5 S has exactly two real roots (Sturm)", sp.Poly(S, w).count_roots() == 2,
    "count = %d" % sp.Poly(S, w).count_roots())
# ---------- Part B: exact decision in K = Q[w]/f, with p adjoined ----------
class El:                                 # a*P + b in K[P]/(P^2 - S1 P + S0)
    def __init__(s, a, b): s.a, s.b = a, b
    def __add__(s, o): o = lift(o); return El(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return El(-s.a, -s.b)
    def __sub__(s, o): return s + (-lift(o))
    def __rsub__(s, o): return lift(o) + (-s)
    def __mul__(s, o):
        o = lift(o); ac = (s.a*o.a).rem(F)
        return El((s.a*o.b + s.b*o.a + ac*S1).rem(F), (s.b*o.b - ac*S0).rem(F))
    __rmul__ = __mul__
    def iszero(s): return s.a.is_zero and s.b.is_zero
    def norm(s): return (s.b*s.b + s.a*s.b*S1 + s.a*s.a*S0).rem(F)
def KK(e): return sp.Poly(sp.sympify(e), w, domain='QQ').rem(F)
def lift(o): return o if isinstance(o, El) else El(KK(0), KK(o))
def exact_factor(fx):
    global F, S1, S0
    F = sp.Poly(fx, w, domain='QQ')
    inv = lambda P_: sp.Poly(sp.invert(P_.as_expr(), F.as_expr(), w), w, domain='QQ')
    wy, dd, dw = KK(w*(1 + w)/2), KK(Dx(w) - Dx(1 - w)), KK(Dx(w))
    if wy.is_zero or KK(w - 1).is_zero: return "inadmissible (a node at 0 or 1)", True, [], []
    if dd.is_zero or dw.is_zero: return "inadmissible (D(w) = 0, Lemma 140.2)", True, [], []
    lam = (dw*inv(dd)).rem(F)
    S1 = KK((20 - 4*lam.as_expr())/9 - w - (1 + w)/2)
    S0 = (KK(5 - 4*lam.as_expr())*inv(KK(126)*wy)).rem(F)
    P = El(KK(1), KK(0)); Q = El(KK(0), S1) - P
    We, Ye, Lm = El(KK(0), KK(w)), El(KK(0), KK((1 + w)/2)), El(KK(0), lam)
    chk = all((Dg(a) + Lm*(Dg(1 - a) - Dg(a))).iszero() for a in (P, Q, We, Ye))
    L = rows(P, Q, We, Ye)
    nz = lambda cs: [c for c in cs if not det3([L[i] for i in c]).norm().is_zero]
    n4, n5 = nz(M4), nz(M5)
    return ("excluded" if n4 else "UNDECIDED"), chk, n4, n5
facs = [f for f, m in sp.factor_list(S)[1]]
res = [exact_factor(f) for f in facs]
for f, r in zip(facs, res):
    print("  factor of degree %d: %s | minors of (L1..L4) with nonzero norm: %s | with (L5): %s"
          % (sp.degree(f, w), r[0], r[2], r[3]), flush=True)
rep("B1 p, q, w, y are roots of m_lambda in the field (exact)", all(r[1] for r in res))
decided = all(r[0] != "UNDECIDED" for r in res)
rep("B2 DECISION t = 8: every irreducible factor of S is inadmissible or has a 3x3 minor of "
    "(L1..L4) with nonzero norm (both orders of p, q; every root, real or complex)", decided,
    "t=%.0fs" % (time.time() - t0))
# ---------- Part C: positive control at two of EN's points ----------
Fr = lambda a, b: mp.mpf(a)/b
def nrm(L, cs):                           # rows scaled to max-norm 1, then |minors|
    Ls_ = [[e/max(abs(u) for u in r) for e in r] for r in L]
    return {c: abs(det3([Ls_[i] for i in c])) for c in cs}
EN = {"2": ('0.0786243764241', '0.864201652476', '0.296429645166', '0.595265328373'),
      "12": ('0.677090377045', '0.90098456057', '0.129452776948', '0.386891681492')}
for name, cs in EN.items():
    nd = [mp.mpf(s) for s in cs]; tab = []
    for pm in itertools.permutations(range(4)):
        v = nrm(rows(*[nd[i] for i in pm]), M4[:2]); tab.append((max(v.values()), pm))
    tab.sort()
    rep("C control, EN point %s: Det_A and Det_B vanish in the listed ordering and in no other" % name,
        tab[0][1] == (0, 1, 2, 3) and tab[0][0] < tab[1][0]*mp.mpf('1e-4'),
        "smallest %s at %s, next %s" % (mp.nstr(tab[0][0], 5), tab[0][1], mp.nstr(tab[1][0], 5)))
# ---------- Part D: numbers at the real roots of S ----------
marg = []
for r in sp.real_roots(sp.Poly(S, w)):
    w0 = mp.mpf(str(sp.N(r, 60))); y0 = (1 + w0)/2
    l0 = Dg(w0)/(Dg(w0) - Dg(1 - w0)); s1 = (20 - 4*l0)/9 - w0 - y0; s0 = (5 - 4*l0)/(126*w0*y0)
    sq = mp.sqrt(s1*s1 - 4*s0)
    for p0, q0 in (((s1 + sq)/2, (s1 - sq)/2), ((s1 - sq)/2, (s1 + sq)/2)):
        v = nrm(rows(p0, q0, w0, y0), M4 + M5); marg.append(max(v[c] for c in M4))
        print("  w=%s y=%s p=%s q=%s lambda=%s" % tuple(mp.nstr(z, 12) for z in (w0, y0, p0, q0, l0)))
        print("    scaled |minors|:", {c: mp.nstr(v[c], 6) for c in M4 + M5}, flush=True)
rep("D1 numbers (60 digits): at every real root and order some minor of (L1..L4) is nonzero",
    len(marg) > 0 and min(marg) > mp.mpf('1e-30'), "smallest largest-minor = %s" % mp.nstr(min(marg), 6))
# ---------- verdict ----------
print("DECISION (exact, from B1, B2):", "t = 8 EMPTY at every root of S" if decided and all(r[1] for r in res)
      else "NOT decided", flush=True)
if all(ok):
    print("VERDICT: row 22, leaf (I5), t = 8 is empty. Exact: A1-A5, B1, B2 (norms in Q[w]/f, every "
          "root, both orders). Numbers: C (control against EN, 12-digit inputs), D1 (60 digits). "
          "NOT tested: the hand frame (140A, 154B, 156.1) and Lemma 156.2.")
else:
    print("VERDICT: not confirmed; see FAIL lines. B2 is exact; C is the validity test of the formulas.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EY (154) and EZ (155)** stay as proposed and are not re-issued.


---

<!-- session 157, 2026-12-27 22:31, 19 min -->

## 1. STATE

**Inputs.** No output of Scripts EX, EY, EZ or FA was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except row 22 at leaf (I5) (M = 1, m = 5, 12 ∉ S, case (I)). With t the highest T-stage below 10:
- t = 9 is empty (154C, proof), and t ≤ 7 is empty (155A, proof).
- t = 8 forces y = (1+w)/2, c_8 = w, β = 1 (154B), and is reduced to the finite test of 156A.
- t = 8 is empty on numbers (154D, against EN's 18 points); the exact step is FA or EY, both unrun.
- Still cited: Butcher's bound, and Fang's Theorem 2 in (F2-i) M ≥ 8, (F2-ii) M = 2 with m = 2, and (F2-iii) the case (E1).

**What this session changed.**
- **Session 156 refereed; it stands** (section 2). The sextic S, the Vieta data, R(7), (L5) and the form of (L3) were re-derived from the column identity alone.
- **Item 6 (H), (F2-i): M ≥ 8 under D(1), first work, from visible text only.**
  - **Lemma 157.1 (B-lock) [PROOF]**, for any m ≥ 3: if g ∈ P_6 and Q·g vanishes at every weighted off-T node, then ∫_0^1 Qg = 0.
  - **Theorem 157A [PROOF, given 13A, the flag, 20.1(a), 42B(a),(b), Fact N]:** M ≥ 8 with 12 ∈ T is empty. dim E_5 = 10 contradicts 42B(a). (Rad) forces Q = κ·p_2 with both roots of p_2 roots of D, in ratio (7 − 2√6)/5 ≈ 0.4202, and no two roots of D have that ratio.
  - **Proposition 157.3 [PROOF, given also 49.1]:** M ≥ 8 with 12 ∉ T forces frame A below; in particular M = 8 exactly.
  - **Theorem 157B [PROOF of the reduction]:** frame A needs a real s and distinct real roots x, y of m_s with two equations, (i) and (ii). Three sub-cases are closed here:
    - deg Q ≤ 1: empty by hand, exactly;
    - c∘D(c) ∉ D_5 (n_1 = 0): empty by hand, exactly (378x² − 531x + 200 has negative discriminant);
    - b_1 = 0 (m = D̃): (i) fails on hand numbers, margin about 0.2 against terms of size 1 to 3.
  - **Script FB [NEEDS COMPUTATION]** decides the rest: resultants of (i) and (ii) against the twin curve, an exact gcd, then 60-digit values.
- (F2-ii) and (F2-iii) were not touched. (E1) is not defined in any text I can see.

**Frame A (M ≥ 8, 12 ∉ T), to carry.**
- Z′ = ∅; T = S, eight stages in {2..11} on eight distinct nodes; U = {1, e, e′, 12}, e < e′, nodes 0, x, y, 1; x ≠ y, both outside {0, 1}.
- τ = Q(c) on T; Q(x)Q(y) ≠ 0; Q·(t−x)(t−y) ∈ span(D, D̃). If b_1 = 0 it is a multiple of D̃; if b_1 ≠ 0 then Q(0)Q(1) ≠ 0.
- E_5 = P_5(c) ⊕ τ∘P_3(c); N_5 = b∘τ∘P_1(c).
- With Q = t² − e_1t + e_0 monic and s = x + y + e_1: Q(t−x)(t−y) = m_s := N − sC, where N = t⁴ − (5/3)t² + (20/21)t − 5/42, C = t³ − (3/2)t² + (9/14)t − 1/14, and λ = 5 − 9s/4. Also e_0xy = (3s − 5)/42.
- (i) Z(x) = 0, that is 3x² − 4e_1x + 6e_0 = 0.
- (ii) (xZ(y) − Z_1(y))·xD(x) + Z_1(x)·yD(y) = 0.
- Z = ∫_0^t sQ, Z_1 = ∫_0^t s²Q.

**Frame of (I5) with t = 8, to carry** (ψ = 1 − y, ϑ = 1 − q, σ = 1/(2b_11(1 − γ))).
- T = {2, 3, 4, r, 8, 11}, r ∈ {5, 6}; U = {1, u_1, 7, 9, 10, 12} on nodes 0, p, q, w, y, 1; S = {g, 11} at γ with b_g = −b_11; τ = Q(c) on T.
- N_5 = span(ρ_S, R), R = a_11 − a_g, RA = (c − y)∘R; 1 − w = 2ψ; σβ_4′ = ψ/4.
- R(10) = σb_10ψ², R(9) = −4σb_9ψ², R(7) = σb_7ϑ²(2ψ − ϑ)/ψ; a_{10,9} = 4ψb_9/b_10.
- Nodes: S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0; λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): the forms (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0, and (L5): (1−q)(q−w)Q(q)D(y) = (1−y)²Q(y)D(q) have rank ≤ 2 in (k_2, k_1, k_0).

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | in progress: (F2-i) closed for 12 ∈ T (157A), reduced for 12 ∉ T (157B, FB unrun); (F2-ii), (F2-iii) open |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim at 159, final in the last two sessions |
| 9 (W) | W1, W2 written; row 8 and row 22 parts next |

**Plan.** 158: H, (F2-ii). 159: interim G. 160–162: W (row 8; rows 21 and 22). 163 onward: reserve (H, script outputs). Last two sessions: final G.

**Where session 158 starts.**
1. If outputs of EY, EZ, FA or FB are given, read them first. FB's line D2 PASS closes (F2-i) exactly, and D3 PASS alone closes it on numbers. FA's line B2 PASS closes row 22 exactly.
2. Otherwise (F2-ii), M = 2 with m = 2, from the m = 2 frame visible in 136's 3.0, Lemma 157.1's analogue, 23.0, 23.1 and 139.1.
3. Referee 157A and 157.3. The steps most worth re-deriving are the sign-change count in 157.3 and the kernel count in step 2 of 157A.

```json
{"session": 157,
 "item": "R+H: (F2-i), M >= 8 under D(1)",
 "verdict": "rows 2/3, citation (F2-i) (M >= 8 under D(1)), first work from visible text. Lemma 157.1 (B-lock, any m >= 3): if g in P_6 and Q g vanishes at the weighted off-T nodes then int_0^1 Q g = 0. Theorem 157A (hand proof, given 13A, flag, 20.1(a), 42B, Fact N): M >= 8 with 12 in T is EMPTY (dim E_5 = 10 contradicts 42B(a); (Rad) forces Q = kappa p_2 with two roots of D in ratio (7-2 sqrt 6)/5, impossible). Proposition 157.3: M >= 8 with 12 not in T forces frame A: Z' empty, T = S = 8 stages on 8 distinct nodes, U = {1,e,e',12} on 0,x,y,1, Q(t-x)(t-y) in span(D, D(1-t)), so M = 8. Theorem 157B: frame A needs x,y roots of m_s with (i) Z(x) = 0 and (ii) the level-5 equation; empty by hand for deg Q <= 1 and when cD(c) is not a defect (378x^2-531x+200 has no real root); b_1 = 0 fails (i) on hand numbers; general case: Script FB (resultants on the twin curve, exact gcd, 60-digit fallback), not run. Session 156 refereed, stands (sextic S, Vieta data, R(7), (L5), (L3) re-derived). Row 22 leaf (I5), t = 8: unchanged, exact step FA or EY unrun. (F2-ii), (F2-iii) not touched; (E1) is not defined in visible text. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 156",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers (154B + EN); exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "issued in full in session 147; interim at 159, final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T empty by proof (157A); 12 not in T reduced to the finite test of 157B (FB unrun; three sub-cases closed by hand). (F2-ii) M = 2, m = 2 and (F2-iii) (E1): still cited; Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); 155.1 on row 21 is a conjecture, frame not visible",
  "W": "in progress: W1 (149), W2 (150) written; row-8 part and row-22 part next (160-162)"},
 "next": "H: (F2-ii) M = 2 with m = 2 from visible text, unless outputs of EY, EZ, FA or FB are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 156.1 [CHECKED].**
- D̃ = D(1 − t) = t⁴ − (16/9)t³ + t² − (4/21)t + 1/126, recomputed coefficient by coefficient.
- The four coefficient rows of 8Γ(x, (1+x)/2) were recomputed; their sum is (588, −882, 196, 266, −154, 28, −2) = 2S.
- m_λ has t³-coefficient −(20 − 4λ)/9 and constant term (5 − 4λ)/126, so p + q and pq are as stated. D(w) = D̃(w) would give D(w) = 0.
- S(1/2) = 5/16 and S(0.4) ≈ −0.0108, recomputed.

**Lemma 156.2 [CHECKED], from scratch.** For a column j off S, with φ = Σ_{r=2}^4 q_r(t^{r−1} − 1):

Σ_{l∈B, l>j} b_lφ(c_l)a_lj = b_jI_{c_j}(φ) + R(j)·[−I_y(φ)/(σψ²) + β_4′(c_j − y)·q_4].

The bracket comes from column 10, where the left side is zero and φ = t − 1 gives R(10) = σb_10ψ².
- Column 9 with φ = (t−1)(t−y): R(9) = σb_9ω²(3ψ − 2ω)/ψ, which is −4σb_9ψ² at ω = 2ψ.
- Column 9 with φ = (t−1)(t−y)²: σβ_4′ = ψ(ψ − ω)/(4(3ψ − 2ω)), which is ψ/4 at ω = 2ψ.
- Column 7 with φ = (t−1)(t−w)(t−y), which removes a_97 and a_{10,7}: I_q(φ) = −ϑ²(2ψ − ϑ)²/4 and I_y(φ) = −ψ⁴/4. So R(7)·ψ(2ψ − ϑ)/(4σ) = b_7ϑ²(2ψ − ϑ)²/4, and since q ≠ w, R(7) = σb_7ϑ²(2ψ − ϑ)/ψ.
- With 140.4(a) and the weights of 140.2 this gives (L5); 2ψ − ϑ = q − w.

**(L3) at y = (1+w)/2 [CHECKED].** 1 + 2w − 3y = −ψ and 1 − w = 2ψ, so (L3) reads Q(y)D(w) + 2Q(w)D(y) = 0.

**Theorem 156A [CHECKED].** It is 140A, 154B, 156.1 and 156.2. The norm B² + ABs_1 + A²s_0 is (Ap + B)(Aq + B).

**Script FA [read as text].** The class El, the forms in `rows`, the minor lists and the verdict logic agree with 156A. I found no defect.

No [ERROR] in session 156.

## 3. Work

### 3.0 Setting and inputs

A 12-stage explicit method of order ≥ 9 with D(1) and M ≥ 8, that is, the weighted stages with τ ≠ 0 (the set S) meet at least eight nodes.

Cited, not visible: 13A (dim D_4 = 3) and the flag dim D_2, D_3 = 1, 2. Visible and used: 20.1(a), 49.1, 42.1 and 42B(a), (b) (re-derived in 153), 137.1(a), (c), Fact N.

By 20.1(a) (m ≥ 3): τ = Q(c) on T = supp τ with Q ∈ P_2 and Q ≠ 0 at T-nodes; D_3 = τ∘P_1(c) and D_4 = τ∘P_2(c) vanish off T.

Notation.
- U is the set of off-T stages (stage 1 ∈ U). B is the set of weighted off-T stages.
- 𝒳 = P_5(c) + τ∘P_3(c) ⊂ E_5.
- ω_0 = t(1 − t), and 𝒫_ω = {m ∈ P_4 : m ⊥ P_2 for ω_0}. It has dimension 2 because ω_0 > 0, and it equals span(D, D̃) (FB A1; this is 104.1(i)).
- p_2(t; x) = t² − (6/5)xt + (3/10)x².

### 3.1 Lemma 157.1 (B-lock) [PROOF; flag, m ≥ 3, order ≥ 9; no D(1)]

**Statement.** If g ∈ P_6 and Q(c_i)g(c_i) = 0 for every i ∈ B, then ∫_0^1 Qg = 0.

**Proof.** deg(Qg) ≤ 8, so ∫Qg = Σ_i b_iQ(c_i)g(c_i). The B-terms vanish by hypothesis and the zero-weight terms vanish. On S, Q(c_i) = τ_i, so the sum is b·(τ∘g(c)). That is zero because τ∘c^k is a defect of degree 2 + k ≤ 8. ∎

**Corollary.** Let N be the set of B-nodes where Q ≠ 0, n = |N| ≤ 6, and Π_N = Π_{x∈N}(t − x). Then Q·Π_N ⊥ P_{6−n} on [0, 1]. A nonzero polynomial orthogonal to P_k changes sign at least k + 1 times in (0, 1).

### 3.2 Lemma 157.2 (level 5) [PROOF]

**(a)** b∘τ and b∘c∘τ lie in N_5 (they are in b∘D_3) and are independent (S has at least two nodes). So dim E_5 ≤ 10.

**(b)** Let p(c) = τ∘h(c) with p ∈ P_5 and h ∈ P_3. Pairing with b∘q(c), q ∈ P_3, gives ∫pq = 0, and stage 1 gives p(0) = 0, so p = k·tD. On the T-nodes (at least 8) the polynomial k·tD − Qh of degree ≤ 5 vanishes, so k·tD ≡ Qh. If k ≠ 0, then Q divides tD, and c_iD(c_i) = 0 for i ∈ U.

**(c)** If E_5 = 𝒳: a defect d ∈ E_5 is r(c) + τ∘h(c), and r(c) is then a defect, so r = n·tD. Hence for V ∈ E_5 with interpretation p_V, V_i = p_V(c_i) + n_V·c_iD(c_i) on U (this is 137.1(a)). When a relation (b) with k ≠ 0 holds, the last term vanishes on U.

**(d)** Put v_k = c^k∘(Q(c) − τ), k = 0, 1, 2. It vanishes on T and has interpretation t^kQ. For i ∈ U, D_4 vanishes off T and (c) applies, so

Σ_{j∈U, j<i} a_ij c_j^k Q(c_j) = ∫_0^{c_i} s^kQ ds + δ_{k,2}·n_1·c_iD(c_i),

with one constant n_1, which is 0 if c∘D(c) ∉ D_5. ∎

### 3.3 Theorem 157A: M ≥ 8 with 12 ∈ T is empty [PROOF, given 3.0]

1. 12 ∈ T is weighted, so b_12τ_12 ≠ 0. If n_5 = 2, then N_5 = span(b∘τ, b∘c∘τ), and its rows vanishing at stage 12 are ℝ·b∘(c − 1)∘τ. But Δ_2, c∘Δ_2 and Δ_2A lie in N_5, vanish at stage 12, and span dimension ≥ 2 (42B(a), (b)). ✗ So dim E_5 ≤ 9.
2. dim 𝒳 = 10 − (dimension of the relations in 157.2(b)) ≥ 9, since two relations with the same k differ by one with k = 0, which is trivial. So E_5 = 𝒳 has dimension 9, and one relation holds with k ≠ 0. The relations are the h ∈ P_3 with Q(c_i)h(c_i) = 0 on U. This space is one-dimensional only if U has three distinct nodes with Q ≠ 0, so some U-stage has a nonzero node.
3. Let i_1 be the first U-stage with a nonzero node x_1. The earlier U-stages sit at node 0. By 157.2(d) with k = 1, 2 and no n_1-term (157.2(c)): Z(x_1) = Z_1(x_1) = 0. So Q = κ·p_2(t; x_1) with κ ≠ 0 (137.1(c); FB A3).
4. Q divides tD (157.2(b)). The roots of p_2 are x_1(6 ± √6)/10, both nonzero, so both are roots of D. Their ratio is (6 − √6)/(6 + √6) = (7 − 2√6)/5, which lies in (0.4201, 0.4203).
5. By Fact N the roots of D lie in (0.13, 0.15), (0.41, 0.42), (0.72, 0.73), (0.94, 0.95). The six ratios (smaller over larger) lie in (0.309, 0.366), (0.561, 0.584), (0.757, 0.777), (0.178, 0.209), (0.4315, 0.447), (0.136, 0.160). None contains 0.4202. ✗ ∎

FB B1 certifies step 5 exactly: the remainder of D modulo p_2(t; x) has coprime coefficients in x.

### 3.4 Proposition 157.3: frame A [PROOF, given 3.0 and 49.1]

Let 12 ∉ T.

1. **Z′ = ∅.** W_4 = D_4|_J = τ∘P_2(c)|_S has dimension 3, since S has at least three nodes. By 49.1, |Z′| + 6 ≤ 6 + ε. ε = 1 needs a w ∈ D_4 with w_12 = K(1) = 5, but D_4 vanishes at 12 ∉ T. So every stage 2..12 is weighted, T = S ⊂ {2..11}, and |T| ≥ 8.
2. **E_5.** A relation of 157.2(b) with k ≠ 0 would give D(1) = 0 at stage 12 ∈ U. So 𝒳 is a direct sum of dimension 10, E_5 = 𝒳, and N_5 = b∘τ∘P_1(c).
3. **Lock.** The B-nodes are 1 (stage 12), 0 if b_1 ≠ 0, and the nodes of at most two stages of {2..11}∖T. So at most two points of N lie in (0, 1), and Q has at most two roots there.
   - n ≤ 2: Q·Π_N has degree ≤ 4 and would be ⊥ P_4, which needs 5 sign changes. ✗
   - n = 3: degree ≤ 5 and ⊥ P_3 needs 4 sign changes. So both extra stages exist, at distinct nodes x, y ∈ (0, 1), and Q has two simple roots in (0, 1). Then Q(0)Q(1) ≠ 0, so 1 ∈ N and 0 ∉ N, that is b_1 = 0. Q·Π_N is a multiple of (t − 1)D̃.
   - n = 4: N = {0, 1, x, y}, b_1 ≠ 0, and Q·(t−x)(t−y) ∈ 𝒫_ω.
4. In both cases there are two extra stages e < e′, so |T| = 8 = M on eight distinct nodes, U = {1, e, e′, 12}, and Q·(t−x)(t−y) ∈ span(D, D̃) with Q(x)Q(y) ≠ 0. ∎

So M ≥ 9 is impossible, and M = 8 needs frame A.

### 3.5 Theorem 157B: frame A reduced [PROOF of the reduction]

**Statement.** In frame A:
- (i) Z(x) = 0;
- (ii) (xZ(y) − Z_1(y))·xD(x) + Z_1(x)·yD(y) = 0;
- (iii) Q·(t−x)(t−y) ∈ span(D, D̃).

**Proof.** Apply 157.2(d).
- Row e: its only earlier U-stage is stage 1, so k = 1 gives Z(x) = 0 and k = 2 gives Z_1(x) + n_1xD(x) = 0.
- Row e′: its earlier U-stages are 1 and e, so a_{e′e}·xQ(x) = Z(y) and a_{e′e}·x²Q(x) = Z_1(y) + n_1yD(y). Hence xZ(y) − Z_1(y) = n_1yD(y).
- Eliminating n_1 gives (ii). (iii) is 157.3. ∎

These are (L1) and (L2) of 140.3 with (p, q) = (x, y). Here Q is tied to the nodes by (iii).

**Sub-cases closed by hand.**

- **(a) deg Q ≤ 1 [PROOF].** Degree 0 is excluded in 157.3 (n = 3 needs two roots of Q; n = 4 needs Q(t−x)(t−y) ∈ 𝒫_ω, whose only quadratic is 0). For Q = κ(t − r), the product is a multiple of D − D̃ = −(2/63)(2t − 1)(7t² − 7t + 1), and (i) reads r = 2x/3.
  - x = 1/2 gives r = 1/3, and 7/9 − 7/3 + 1 ≠ 0.
  - x = (7 ± √21)/14 gives r = (7 ± √21)/21, which is not 1/2, and 7r² − 7r + 1 = (−14 ∓ 7√21)/63 ≠ 0. ✗ (FB C1.)
- **(b) n_1 = 0, or D(x) = 0 [PROOF].**
  - If D(x) = 0, then (iii) at t = x gives m = D, so D(y) = 0 and Z_1(x) = 0. If n_1 = 0, Z_1(x) = 0 directly.
  - With (i), Q = κp_2(t; x). Then xZ(y) − Z_1(y) = −κy²(y − x)²(4y − 3x)/20 = 0 gives y = 3x/4.
  - The roots of m_s are then x·{(6 ± √6)/10, 3/4, 1}, so s = 2.95x and σ_2 = 3.15x².
  - On the family m_s, σ_2 = 3s/2 − 5/3. This reads 378x² − 531x + 200 = 0, with discriminant 281961 − 302400 < 0. ✗ (FB A4, A5.)
- **(c) b_1 = 0 [hand numbers, not certified].** m = D̃, with roots 0.0571, 0.2768, 0.5836, 0.8602.
  - (i) is 3x² − 4(r_1 + r_2)x + 6r_1r_2 = 0, with r_1, r_2 the roots of Q.
  - It needs a root of Q in (0, x), so x ≠ 0.0571.
  - For the nine other assignments the left side is 1.17, 0.22, 0.23, 0.34, −0.83, −0.20, −0.28, −0.49, 1.64.

**What is left.** deg Q = 2 with n_1 ≠ 0 and b_1 ≠ 0: the curve {x ≠ y roots of one m_s} with the two equations (i) and (ii). In the variables (x, y): s = N(x)/C(x), e_1 = s − x − y, e_0 = (3s − 5)/(42xy), and the twin condition is P_1 = [N(x)C(y) − N(y)C(x)]/(x − y) = 0. C(x) ≠ 0 on every solution, because C(x) = 0 = m_s(x) would give D(x) = D̃(x) = 0. Script FB decides.

**Count.** One parameter, two equations. Whether (i) and (ii) are independent on the twin curve is tested by FB (D1, D2) before anything is concluded. This follows the lesson of EN and EO.

### 3.6 Remarks

- **Scope of 157A.** Its steps 1 to 4 use M ≥ 8 only through "T has at least six nodes" and "S has at least two nodes with 12 ∈ S". It is the (Rad) argument of 137A in the frame N_5 ⊇ b∘τ∘P_1(c).
- **Why M ≤ 7 is different.** There Q·ν ⊥ P_6 on at most seven nodes forces the node sums of b on S to vanish (146A's route). For M = 8 the measure can be alive, and frame A is the alive case.
- **(F2-iii).** The label (E1) is defined in session 146, which I cannot see. I do not work on it.
- **T-side reserve for frame A [SKETCH].** For l ∈ T the entries a_{l,e} and a_{l,e′} are values at c_l of polynomials of degree ≤ 5 (157.2(d) applied to T-rows, where E_5-values are polynomials on T). ψ_{e′} vanishes at the T-nodes below e′, so e′ ≤ 8 (else column e′ would have no weighted entry above it off node 1, against Δ_2(e′) = 0 and the top identity). This is only needed if FB leaves a survivor.

## 4. Computations to run

**Script FB.**

*Purpose.*
- A: the identities used (𝒫_ω, the family m_s, p_2, the n_1 = 0 case, a numerical control of the parametrisation at s = 2).
- B1: step 5 of 157A, exactly.
- C1: sub-case (a), exactly.
- D: the decision for frame A. D1 says the twin curve and (i) meet in finitely many points. D2 says the x-eliminants of (i) and (ii) against the twin curve have no common admissible factor, which is an exact certificate at every root, real or complex.
- D3: at every real point of {twin, (i)}, the relative size of (ii) at 60 digits.

*Confirming outcome.* ALL PASS: frame A is empty exactly, and with 157A, M ≥ 8 is impossible under D(1) without Fang's Theorem 2.

*Other outcomes.*
- D2 FAIL with D3 PASS: empty on numbers only. The common factor shares x but not y, or is complex.
- D1 FAIL, or R13 identically zero: (i) and (ii) are dependent on the twin curve. The T-side reserve of 3.6 is then needed, and nothing is decided.
- D3 FAIL: a real point satisfies (i) and (ii). It would be a candidate frame for item 5, to be tested next with the T-columns.

*Expected time.* One to three minutes (two resultants in y, of degrees 3 against about 3 and 7).

```python
import sympy as sp, mpmath as mp, time
mp.mp.dps = 60
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, y, s, e1, e0 = sp.symbols('t x y s e1 e0')
cD = [(1, 1), (-20, 9), (5, 3), (-10, 21), (5, 126)]      # D
cN = [(1, 1), (0, 1), (-5, 3), (20, 21), (-5, 42)]        # m_s = Nn - s*Cc
cC = [(1, 1), (-3, 2), (9, 14), (-1, 14)]
def ev(cs, a, num=False):
    r = 0
    for p, q in cs: r = r*a + (mp.mpf(p)/q if num else R(p, q))
    return r
D, Nn, Cc = (lambda a: ev(cD, a)), (lambda a: ev(cN, a)), (lambda a: ev(cC, a))
Dn, Nm, Cm = (lambda a: ev(cD, a, True)), (lambda a: ev(cN, a, True)), (lambda a: ev(cC, a, True))
# ---------- Part A: identities ----------
rep("A1 D and D(1-t) are orthogonal to P_2 for the weight t(1-t)",
    all(sp.integrate(sp.expand(t*(1 - t)*f*t**k), (t, 0, 1)) == 0 for f in (D(t), D(1 - t)) for k in range(3)))
lam = 5 - R(9, 4)*s
rep("A2 (1-lam)D + lam D(1-t) = Nn - s Cc with lam = 5 - 9s/4; 14 Cc = (2t-1)(7t^2-7t+1); D - D(1-t) = -(4/9)Cc",
    sp.expand((1 - lam)*D(t) + lam*D(1 - t) - Nn(t) + s*Cc(t)) == 0
    and sp.expand(14*Cc(t) - (2*t - 1)*(7*t**2 - 7*t + 1)) == 0 and sp.expand(D(t) - D(1 - t) + R(4, 9)*Cc(t)) == 0)
p2 = t**2 - R(6, 5)*x*t + R(3, 10)*x**2
rep("A3 t p_2 is orthogonal to P_1 on [0,x]", all(sp.expand(sp.integrate(t**k*p2, (t, 0, x))) == 0 for k in (1, 2)))
Q = t**2 - e1*t + e0
Z = lambda X: sp.integrate(t*Q, (t, 0, X)); Z1 = lambda X: sp.integrate(t**2*Q, (t, 0, X))
E_i = Z(x); E_ii = (x*Z(y) - Z1(y))*x*D(x) + Z1(x)*y*D(y)
rep("A4 Q = p_2: x Z(y) - Z_1(y) = -y^2 (y-x)^2 (4y-3x)/20",
    sp.expand((x*Z(y) - Z1(y)).subs({e1: R(6, 5)*x, e0: R(3, 10)*x**2}) + y**2*(y - x)**2*(4*y - 3*x)/20) == 0)
q4 = sp.Poly(sp.expand(p2*(t - x)*(t - R(3, 4)*x)), t).all_coeffs()
quad = sp.expand(120*(q4[2] + R(3, 2)*q4[1] + R(5, 3)))
rep("A5 n_1 = 0: sigma_2 = 3s/2 - 5/3 reads 378x^2 - 531x + 200 = 0, which has no real root",
    sp.expand(quad - (378*x**2 - 531*x + 200)) == 0 and sp.Poly(quad, x).count_roots() == 0)
sx = Nn(x)/Cc(x); sub = {e1: sx - x - y, e0: (3*sx - 5)/(42*x*y)}
P1 = sp.Poly(sp.cancel((Nn(x)*Cc(y) - Nn(y)*Cc(x))/(x - y)), x, y)
rts = [mp.re(z) for z in mp.polyroots([1, -2, mp.mpf(4)/3, -mp.mpf(1)/3, mp.mpf(1)/42], maxsteps=500, extraprec=400)]
xa, ya, ra, rb = rts; sv = Nm(xa)/Cm(xa); a1 = sv - xa - ya; a0 = (3*sv - 5)/(42*xa*ya)
rep("A6 control at s = 2: twin polynomial vanishes, s recovered, t^2 - e1 t + e0 has the other two roots",
    max(abs(P1.eval({x: xa, y: ya})), abs(sv - 2), abs(ra**2 - a1*ra + a0), abs(rb**2 - a1*rb + a0)) < mp.mpf('1e-45'))
# ---------- Part B: 12 in T (Theorem 157A, step 5) ----------
rr = sp.Poly(sp.rem(sp.expand(D(t)), p2, t), t).all_coeffs()
gB = sp.gcd(sp.Poly(rr[0], x), sp.Poly(rr[-1], x)) if len(rr) == 2 else sp.Poly(x, x)
rep("B1 p_2(t;x) divides D(t) for no x, real or complex (exact gcd of the remainder's coefficients)",
    len(rr) == 2 and gB.degree() == 0)
# ---------- Part C: frame A with deg Q = 1 ----------
c3 = 14*x**3 - 21*x**2 + 9*x - 1
rep("C1 no root x of 14x^3-21x^2+9x-1 has 2x/3 as a root (exact resultant)",
    sp.resultant(c3, sp.expand(c3.subs(x, 2*x/3)), x) != 0)
# ---------- Part D: frame A with deg Q = 2 ----------
def num(e):
    p = sp.Poly(sp.fraction(sp.cancel(e.subs(sub)))[0], x, y)
    return p.terms_gcd()[1].primitive()[1]
P2, P3 = num(E_i), num(E_ii)
print("  degrees (x,y): twin %s, (i) %s, (ii) %s" % (P1.degree_list(), P2.degree_list(), P3.degree_list()), flush=True)
R12 = sp.Poly(sp.resultant(P1.as_expr(), P2.as_expr(), y), x)
R13 = sp.Poly(sp.resultant(P1.as_expr(), P3.as_expr(), y), x)
rep("D1 the twin curve meets (i), and meets (ii), in finitely many points (both eliminants nonzero)",
    not R12.is_zero and not R13.is_zero, "deg R12 = %s, deg R13 = %s, t=%.0fs" % (R12.degree(), R13.degree(), time.time() - t0))
bad = [sp.Poly(b, x).monic() for b in (x, x - 1, 2*x - 1, 7*x**2 - 7*x + 1)]   # x = 0, x = 1, C(x) = 0
g = sp.gcd(R12, R13)
adm = [f for f, m in sp.factor_list(g.as_expr(), x)[1] if sp.Poly(f, x).monic() not in bad]
exact = (not R12.is_zero) and (not R13.is_zero) and not adm
rep("D2 EXACT DECISION: gcd(R12, R13) has no factor besides x, x-1 and the factors of C(x)", exact,
    "admissible common factors: %s" % [sp.Poly(f, x).degree() for f in adm])
# ---------- D3: numbers at the real points of {twin, (i)} ----------
def vals(x0, y0):
    sv = Nm(x0)/Cm(x0); a1 = sv - x0 - y0; a0 = (3*sv - 5)/(42*x0*y0)
    Zf = lambda X: (X**4/4, -a1*X**3/3, a0*X**2/2); Zg = lambda X: (X**5/5, -a1*X**4/4, a0*X**3/3)
    irel = abs(sum(Zf(x0)))/sum(abs(v) for v in Zf(x0))
    T1 = (x0*sum(Zf(y0)) - sum(Zg(y0)))*x0*Dn(x0); T2 = sum(Zg(x0))*y0*Dn(y0)
    return sv, irel, abs(T1 + T2)/(abs(T1) + abs(T2))
cy = [sp.lambdify(x, c, 'mpmath') for c in sp.Poly(P1.as_expr(), y).all_coeffs()]
pts = []
for f, m in sp.factor_list(R12.as_expr(), x)[1]:
    if sp.Poly(f, x).monic() in bad: continue
    for r in sp.real_roots(sp.Poly(f, x)):
        x0 = mp.mpf(str(sp.N(r, 60))); cf = [c(x0) for c in cy]
        while cf and abs(cf[0]) < mp.mpf('1e-45'): cf = cf[1:]
        for y0 in (mp.polyroots(cf, maxsteps=500, extraprec=400) if len(cf) > 1 else []):
            if abs(mp.im(y0)) > mp.mpf('1e-40'): continue
            y0 = mp.re(y0)
            if min(abs(y0), abs(y0 - 1), abs(y0 - x0)) < mp.mpf('1e-30'): continue
            sv, irel, iirel = vals(x0, y0)
            if irel < mp.mpf('1e-30'):
                pts.append(iirel)
                print("  point: x=%s y=%s s=%s lambda=%s  relative size of (ii) = %s"
                      % tuple(mp.nstr(z, 12) for z in (x0, y0, sv, 5 - mp.mpf(9)/4*sv, iirel)), flush=True)
print("  real points of {twin, (i)} with x != y, both outside {0,1}: %d" % len(pts), flush=True)
numbers = (not R12.is_zero) and all(v > mp.mpf('1e-10') for v in pts)
rep("D3 numbers (60 digits): (ii) is nonzero at every real point of {twin, (i)}"
    + (" [no such point: (i) alone excludes frame A]" if not pts else ""), numbers,
    "smallest relative |(ii)| = %s" % (mp.nstr(min(pts), 6) if pts else "n/a"))
# ---------- verdict ----------
if exact: print("DECISION: frame A (M = 8, 12 not in T) is EMPTY, exact (every root, real or complex).")
elif numbers: print("DECISION: frame A is empty ON NUMBERS only (D3); the exact gcd test D2 did not decide.")
else: print("DECISION: NOT decided; see D1-D3. A real point with (i) and (ii) is a candidate frame, not a method.")
print("Exact: A1-A5, B1, C1, D1, D2. Numbers: A6 (control), D3. NOT tested: the hand frame "
      "(157.1, 157.2, 157A steps 1-4, 157.3) and the cited 13A, 20.1, 49.1, 42B.")
print("ALL PASS" if all(ok) else "SOME FAIL", "t=%.0fs" % (time.time() - t0), flush=True)
```

**Scripts EY (154), EZ (155) and FA (156)** stay as proposed and are not re-issued.


---

<!-- session 158, 2026-12-27 22:50, 19 min -->

## 1. STATE

**Inputs.** No output of Scripts EX, EY, EZ, FA or FB was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except row 22 at leaf (I5), piece t = 8. That piece is reduced to the finite test of 156A and is empty on numbers; the exact step (FA or EY) is unrun. Still cited: Butcher's bound, and Fang's Theorem 2 in (F2-i) M ≥ 8 (157A proves the half 12 ∈ T; 157B reduces 12 ∉ T to Script FB, unrun), (F2-ii) M = 2 with m = 2, and (F2-iii) the case (E1).

**What this session changed.**
- **Session 157 refereed; it stands** (section 2). One addition to frame A [PROOF]: 𝒩 = b∘τ∘P_2(c), so Δ_2, Δ_3, Δ_4 vanish on U, every U-column is exact on cubics, and e′ ≤ 9. I can confirm only e′ ≤ 9, not the "e′ ≤ 8" of 157's sketch 3.6.
- **Item 6 (H), (F2-ii): M = 2 with m = 2 under D(1), from visible text.**
  - **Theorem 158A [PROOF, given 13A, the flag, the m = 2 frame of sessions 21/22A as stated in 26C and 136's 3.0, 42B, W2.5, 23.1, Facts F and N].** Such a method has Fang's structure (P), or is in one residual leaf (R-I).
  - **(P):** S is two cancelling pairs (same node, same τ, opposite weights); z ∈ {2, 3}; the other weighted stages (8 − z of them) sit on pairwise distinct nodes and carry a rule of degree 8.
  - Five non-Fang configurations are empty by hand proof:
    - (Rp), (Tr), (Ex), by the two-tops Lemma 158.2 (71.1 with (TT), restated and re-proved);
    - type (4, 2), by b·τ⁴ = 0;
    - (R-II), by 23.1 with Fact N (exact: EW B2).
  - **(R-I) is open.** It has z ≤ 1, so it belongs to row 2 (M = 2, z ≤ 1); row 3's citation (the pair structure for z = 2, 3) is removed by 158A.
  - Whether (P) is literally the hypothesis (T2-c) of sessions 15–21 cannot be checked from visible text.
- **Script FC [NEEDS COMPUTATION]** checks the identities used and enumerates the count of 158A. An enumeration tests only that the cases are covered.

**Leaf (R-I), to carry** (M = 2, m = 2; T on nodes γ ≠ δ).
- Z′ = ∅: stages 2..12 are all weighted. T = S = S_γ ⊔ S_δ with |S_γ| = |S_δ| = 4, and τ takes four distinct values on each.
- Three off-T stages j_2 < j_1 < j_0 lie in {6..12}; stages 2–5 lie in T.
- On S_X: b_i = κ_X/(τ_iΠ_X′(τ_i)) with Π_X = Π_{S_X}(t − τ_i); κ_γ = −κ_δ ≠ 0; Σ_{S_X}b = −κ_X/Π_{S_X}τ_i ≠ 0.
- No Z′-exception: N_4 = b∘D_4 ⊕ ℝκ_4.
- If 12 ∉ T [PROOF, 3.6]: 𝒩 = b∘D_4 vanishes off T; Δ_2 = α·b∘τ with α ≠ 0; N_5 = b∘τ∘P_1(c), dim E_5 = 10; Δ_3 = b∘τ∘ℓ_3(c); every off-T column is exact on cubics; no two stages of one S_X are the two highest stages off node 1.
- If 12 ∈ T: nothing proved yet.

**Frame A (M = 8, 12 ∉ T), to carry.**
- Z′ = ∅; T = S, eight stages on eight nodes; U = {1, e, e′, 12} on 0, x, y, 1.
- τ = Q(c) on T; Q(t−x)(t−y) = m_s = N − sC, with N = t⁴ − (5/3)t² + (20/21)t − 5/42 and C = t³ − (3/2)t² + (9/14)t − 1/14.
- (i) Z(x) = 0. (ii) (xZ(y) − Z_1(y))·xD(x) + Z_1(x)·yD(y) = 0. Script FB decides.
- New: 𝒩 = b∘τ∘P_2(c); e′ ≤ 9.

**Frame of (I5) with t = 8, to carry** (ψ = 1 − y, ϑ = 1 − q).
- T = {2, 3, 4, r, 8, 11}; U = {1, u_1, 7, 9, 10, 12} on 0, p, q, w, y, 1; y = (1+w)/2.
- S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0.
- λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): the forms (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0, and (L5): (1−q)(q−w)Q(q)D(y) = (1−y)²Q(y)D(q) have rank ≤ 2. Script FA decides.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-i): 12 ∈ T proved (157A); 12 ∉ T reduced (157B, FB unrun). (F2-ii): reduced to (R-I) (158A). (F2-iii): untouched; (E1) not defined in visible text |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim at 160; final in the last two sessions |
| 9 (W) | W1, W2 written; row 8 and row 22 parts at 161–163 |

**Where session 159 starts.**
1. If outputs of EY, EZ, FA, FB or FC are given, read them first.
2. Otherwise (R-I) with 12 ∉ T. The tools, in order:
   - the first off-T stage j_2 has stage order 4, and its row meets only the nodes 0, γ, δ (26C(c));
   - cubic exactness at columns j_1 and j_2;
   - (b∘τ_X)A ∈ b∘D_4;
   - the top identities for Δ_3 − (1 + x)Δ_2 on S_X.
3. Then (R-I) with 12 ∈ T.
4. Referee 158.2 and the count of 158A (FC's enumeration is the cross-check).

```json
{"session": 158,
 "item": "R+H: (F2-ii), M = 2 with m = 2 under D(1)",
 "verdict": "rows 2/3, citation (F2-ii) (M = 2, m = 2 under D(1)), first work from visible text. Theorem 158A (hand proof, given 13A, the flag, the m = 2 frame of 21/22A as stated in 26C and 136's 3.0, 42B, the Z'-count W2.5, 23.1, Facts F and N): such a method has Fang's structure (P) (two cancelling pairs, z in {2,3}, the other 8-z weighted stages on distinct nodes carrying a degree-8 rule) or lies in ONE residual leaf (R-I): Z' empty, T = S, four stages with four distinct tau-values at each of the two tau-nodes, three off-T stages, kappa_gamma = -kappa_delta != 0. Five non-Fang configurations are EMPTY by hand proof: (Rp) pairs with a doubled Radau node, (Tr) pair + triple, (Ex) dim W_4 = 3 with the b_1 = 1/25 exception (all three by the two-tops Lemma 158.2 = 71.1 + (TT) restated and re-proved, using E_5 = P_5(c) + D' when 12 in S), type (4,2) by b.tau^4 = 0, and (R-II) (five tau-values at a Radau node, pair at node 1) by 23.1 + Fact N. (R-I) has z <= 1, so row 3's citation of the pair structure is removed and row 2 keeps (R-I); for 12 not in T its frame is proved (N^0 = b*D_4, Delta_2 = alpha b*tau, N_5 = b*tau*P_1(c)). Session 157 refereed, stands (157.1, 157.2, 157A, 157.3 sign count, 157B and its sub-cases (a),(b) re-derived; addition: in frame A N^0 = b*tau*P_2(c), U-columns exact on cubics, e' <= 9). Script FC checks the identities and enumerates the count (coverage only), not run. Row 22 leaf (I5), t = 8: unchanged, FA or EY unrun; (F2-i) 12 not in T: FB unrun. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 157",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers; exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "issued in full in session 147; interim at 160, final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T proved (157A), 12 not in T reduced (157B, FB unrun). (F2-ii) M = 2, m = 2: Fang's structure (P) proved except one residual leaf (R-I) (158A; FC unrun, coverage only). (F2-iii) (E1): still cited, not defined in visible text. Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153)",
  "W": "in progress: W1 (149), W2 (150) written; row-8 part and row-22 part at 161-163"},
 "next": "H: residual (R-I) of (F2-ii), starting with 12 not in T, unless outputs of EY, EZ, FA, FB or FC are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 157.1 [CHECKED].** deg(Qg) ≤ 8, so ∫Qg = Σ b_iQ(c_i)g(c_i). The off-T part vanishes by hypothesis, and the T-part is b·(τ∘g(c)) = 0.

**Lemma 157.2 [CHECKED].** In (d) only k ≥ 1 is usable: v_0 = Q(0) ≠ 0 at stage 1, so the k = 0 equation contains the unknown a_{i1}. Sessions 157A and 157B use k = 1, 2 only.

**Theorem 157A [CHECKED].**
- Step 1: the rows of span(b∘τ, b∘c∘τ) vanishing at stage 12 form a line, against 42B(a).
- Step 2, re-derived because its sentence is terse. On at least 8 T-nodes, p(c) = τ∘h(c) forces p ≡ Qh. So the relations are exactly the h ∈ P_3 with Q(c_i)h(c_i) = 0 on U. That space is a line exactly when U meets three nodes with Q ≠ 0, so a U-stage with nonzero node exists.
- Steps 3–5: ∫_0^1 t·p_2(t; 1)dt = 1/4 − 2/5 + 3/20 = 0 and ∫_0^1 t²p_2 = 1/5 − 3/10 + 1/10 = 0. The ratio is (6 − √6)²/30 = (7 − 2√6)/5 ≈ 0.42020. The nearest interval, ξ_2/ξ_4 ∈ (0.4316, 0.4468), misses it.

**Proposition 157.3 [CHECKED].** The sign count was re-derived.
- n ≤ 2: a polynomial of degree ≤ 4 orthogonal to P_4 is zero.
- n = 3: four sign changes need x, y ∈ (0, 1) and two simple roots of Q in (0, 1). Then Q(0)Q(1) ≠ 0, so 1 ∈ N, 0 ∉ N and b_1 = 0.
- n = 4: needs four distinct off-T weighted nodes, so b_1 ≠ 0.

**Theorem 157B [CHECKED].**
- (i) and (ii) follow from rows e and e′; (ii) also holds when D(x) = 0.
- N = D + (20/9)C and D̃ − D = (4/9)C, recomputed coefficient by coefficient.
- Sub-case (b): root sum 2.95x, σ_2 = 3.15x², σ_2 = 3s/2 − 5/3, and 531² − 4·378·200 = −20439 < 0.

**Addition to frame A [PROOF].** b∘D_4 = b∘τ∘P_2(c) has dimension 3, lies in N_4 and vanishes at stage 12 ∉ T. So it equals 𝒩 (dim 𝒩 = 3, 13A).
- Δ_2, Δ_3, Δ_4 ∈ 𝒩 vanish on U. By 139.1, for j ∈ U and every cubic φ: Σ_{l>j} b_lφ(c_l)a_lj = b_j∫_{c_j}^1 φ.
- If e′ = 10, this reads I_y ∝ ev_{c_11} on cubics vanishing at 1. Take φ = (t − 1)(t − c_11)²: ✗. So e′ ≤ 9.

No [ERROR] in session 157.

## 3. Work

### 3.0 Setting, inputs, notation

A 12-stage explicit method of order ≥ 9 with D(1), M = 2, m = 2.

*Cited, not visible:* 13A (dim D_4 = 3, dim 𝒩 = 3); the flag dim D_3 = 2; the m = 2 frame (sessions 21, 22A; statements in 26C and 136's 3.0):
- T = supp τ sits on two nodes γ ≠ δ;
- D_4 = span(τ_γ, τ_δ, τ²) is supported on T (τ_X = τ∘1_{c=X});
- stages 2–5 lie in T, as a *couple* at each node with two different τ-values.

*Visible and used:* W2.5 (= 49.1), 42B(a), (b), 139.1, Fact F, 23.1, Fact N, (R0) of 72A.

Notation.
- S_X is the set of weighted T-stages at node X; both are nonempty (M = 2).
- v_X is the number of distinct τ-values on S_X; σ_X = Σ_{S_X} b_i; μ_X^{(k)} = Σ_{S_X} b_iτ_i^k.
- B is the set of weighted off-T stages, and B′ = B ∖ {1}.
- 𝒟 = span(τ_γ, τ_δ, τ_γ², τ_δ²) ⊂ D_5, of dimension 4 by the couples. 𝒳 = P_5(c) + 𝒟.
- The *type* of a stage is (node, τ-value).
- 𝒬 is the space of cubics vanishing at 1.
- A node is *live* if the total weight at it is nonzero.

**(Q) [PROOF].** There are at least five live nodes. Exactly five cannot contain both 0 and 1 (R0). Five live nodes containing 0 are {0, ξ_1, …, ξ_4}, with total weight 1/25 at 0: the node polynomial is t·r with r ⊥ P_3 for the weight t, so r ∝ D; and Σ wK(c) = ∫K = 1 with K = 630D and K(0) = 25.

### 3.1 Lemma 158.1 (moments, rank, couples) [PROOF]

**(a)** μ_X^{(k)} = 0 for k = 1, 2, 3, and μ_γ^{(4)} + μ_δ^{(4)} = 0.

*Proof.* τ_X = (c − X′)∘τ/(X − X′) ∈ D_3, and τ_X^k = τ^{k−1}∘τ_X is a defect of degree 2k + 1 ≤ 7. τ⁴ is a defect of degree 8. b kills defects of degree ≤ 8. ∎

**(b)** Let β_j be the weight sums of the τ-levels t_1, …, t_v of S_X. Then Σβ_jt_j^k = 0 for k = 1, 2, 3, so the number of levels with β_j ≠ 0 is 0 or at least 4.
- v_X ≤ 3: every level has zero sum, hence at least two stages; σ_X = μ_X^{(4)} = 0. So |S_X| ≥ 2, 4, 6 for v_X = 1, 2, 3.
- v_X = 4: β_j = κ_X/(t_jΠ′(t_j)), μ_X^{(4)} = κ_X and σ_X = −κ_X/(t_1t_2t_3t_4). If κ_X = 0, all levels cancel and |S_X| ≥ 8.
- v_X ≥ 5: |S_X| ≥ 5.

(FC A2 checks the divided differences.)

**(c)** dim W_4 = 2 if v_γ = v_δ = 1, and 3 otherwise.

*Proof.* W_4 is spanned by τ_γ, τ_δ, τ² on S. If v_γ ≥ 2, a relation aτ_i + cτ_i² = 0 at two distinct nonzero values gives a = c = 0. If both are 1, τ² = t_γτ_γ + t_δτ_δ on S. ∎

**(d)** If v_X = 1, the X-couple contains a zero-weight stage. Its two members have different τ.

### 3.2 Lemma 158.2 (two tops) [PROOF; D(1), dim 𝒩 = 3, 139.1, Fact F]

**Statement.** Let the weighted stages ≤ 11 off node 1 be split into *light groups* G and *units* K, each on one node, such that:
- (a) n_G := Σ_{t∈G} b_ta_t ∈ 𝒩 for every light group;
- (b) β_K := Σ_K b ≠ 0 and n_K := Σ_{t∈K} b_ta_t − β_Ka_{min K} ∈ 𝒩 for every unit (trivial for a single stage);
- (c) 𝒩 contains two independent rows ρ_1, ρ_2 whose sum over every unit is zero.

Then the two units with the largest lowest stages, H_1 and H_2, do not sit at distinct nodes.

**Proof.** 𝒩 = span(ρ_1, ρ_2, ν). For n ∈ 𝒩 the sum over a unit U is x(n)·ν̂(U), where x(n) is the ν-coordinate. For φ ∈ 𝒬, 139.1 reads Σ_l b_lφ(c_l)a_lj − b_jI_{c_j}(φ) = Δ_φ(j) with Δ_φ ∈ 𝒩. The left sum is

Σ_G φ(c_G)n_G(j) + Σ_K φ(c_K)(β_Ka_{min K, j} + n_K(j)).

Summing over j ∈ U gives

Σ_K β_Kφ(c_K)â_{min K, U} − β_UI_{c_U}(φ) = Ψ′(φ)·ν̂(U),

where Ψ′ = x(Δ_φ) − Σ_G φ(c_G)x(n_G) − Σ_K φ(c_K)x(n_K) is one functional for all U.
- U = H_1: every min K ≤ min H_1, so all â vanish. Hence −β_{H_1}I_{c_{H_1}} = Ψ′·ν̂(H_1), and ν̂(H_1) ≠ 0.
- U = H_2: only K = H_1 contributes. So β_{H_2}I_{c_{H_2}} ∈ span(ev_{c_{H_1}}, I_{c_{H_1}}) on 𝒬.

For distinct nodes ≠ 1 this contradicts Fact F. ∎

This is Lemma 71.1 with (TT), with light groups made explicit. FC A1 re-checks Fact F on 𝒬.

### 3.3 Lemma 158.3 (level 5 when 12 ∈ S) [PROOF]

Let 12 ∈ S and let the stages meet at least six nodes. Then E_5 = 𝒳 has dimension 9, n_5 = 3, and e_i − e_j ∈ N_5 ∩ 𝒩 for two stages i, j < 12 of equal type.

**Proof.**
- b∘τ_X ∈ b∘D_3 ⊂ N_5 is nonzero at stage 12 for the node X = 1. The rows Δ_2, c∘Δ_2, Δ_2A lie in N_5, vanish at stage 12 and span dimension ≥ 2 (42B). So n_5 ≥ 3.
- If p(c) = d ∈ 𝒟 with p ∈ P_5: pairing with b∘q(c), q ∈ P_3, and stage 1 give p = k·tD, and k = 0 gives d = 0. So dim 𝒳 ≥ 6 + 4 − 1 = 9.
- Hence E_5 = 𝒳. Stages of equal type agree on 𝒳. ∎

### 3.4 Theorem 158A (the count) [PROOF, given 3.0]

**Statement.** The method has structure (P), or is in one of (Rp), (Tr), (Ex), (R-II), (R-I) defined below.

**Proof.** W2.5 gives |Z′| + 2·dim W_4 ≤ 6 + ε. Here ε = 1 needs b_1 = 1/25 and a w ∈ D_4 with w = K(c) on the weighted stages ≥ 2. Then B′ ⊂ roots(D), and 12 ∈ S because K(1) = 5.

**Case A: v_γ = v_δ = 1** (dim W_4 = 2). σ_γ = σ_δ = 0, so the live nodes are B-nodes and |B| ≥ 5. |Z′| ≥ 2 by 158.1(d). Each |S_X| ≥ 2.
- |Z′| = 3 needs ε = 1. Then |S| + |B′| = 8 and B′ covers the four roots, so S is two pairs and B′ is four stages on the roots: (P), z = 3.
- |Z′| = 2: |S| + |B′| = 9.
  - b_1 = 0: |B′| ≥ 5, so pairs and five distinct B-nodes: (P), z = 3.
  - b_1 ≠ 0, |B′| = 5: pairs. Six distinct B-nodes give (P) with z = 2. Otherwise there are exactly five live nodes containing 0, so by (Q) they are {0, ξ_i} and 12 ∈ S. This is **(Rp)**: one node carries two B-stages k < k′.
  - b_1 ≠ 0, |B′| = 4: |S| = 5, a pair and a triple; B is five stages on {0, ξ_i}; 12 ∈ S. This is **(Tr)**.

**Case B: dim W_4 = 3.** Then |Z′| ≤ ε.
- **Z′ = ∅.** By 158.1(d), v_γ, v_δ ≥ 2, so |S_X| ≥ 4 and |B′| ≤ 3.
  - The live nodes number at most |B′| + [b_1 ≠ 0] + [σ_γ ≠ 0] + [σ_δ ≠ 0].
  - |B′| ≤ 1 fails.
  - |B′| = 2 needs b_1 ≠ 0 and exactly five live nodes {0, y_1, y_2, γ, δ}. Stage 12 sits at one of the last four, against (R0).
  - |B′| = 3: |S_γ| = |S_δ| = 4, and each v_X ∈ {2, 4} (v = 3 needs six stages).
    - (2, 2): σ = 0 and |B| ≤ 4. ✗
    - (4, 2): μ_γ^{(4)} + μ_δ^{(4)} = κ_γ ≠ 0, against 158.1(a). ✗
    - (4, 4): this is **(R-I)**, with κ_γ = −κ_δ ≠ 0.
- **|Z′| = 1, ε = 1.** Let 12 ∈ S_δ, δ = 1, and w = ατ_γ + βτ_δ + ωτ². On S_δ: 5 = βτ_i + ωτ_i², so v_δ ≤ 2. On S_γ: K(γ) = ατ_i + ωτ_i².
  - v_γ ≤ 2: σ = 0 at both nodes, B′ covers the four roots, |S| ≤ 6, and one v is 2. So the sizes are {4, 2} with v = {2, 1}, |B′| = 4. This is **(Ex)**: three cancelling pairs, and Z′ = {z} in the couple of the v = 1 node.
  - v_γ ≥ 3: α = ω = 0 and D(γ) = 0, so v_δ = 1 and μ_δ^{(4)} = 0 = μ_γ^{(4)}.
    - v_γ = 3 needs 6 + 2 + 4 > 10 stages.
    - v_γ = 4 has κ_γ = 0 and needs 8 + 2 stages, leaving no B′.
    - v_γ ≥ 5: all live nodes lie in {0} ∪ roots(D), so |B′| ≥ 3 and the sizes are (5, 2, 3). This is **(R-II)**: S_γ = T_γ is five stages with five τ-values at a root γ of D, S_δ = {p, 12}, z ∈ T at node 1, B′ on the other three roots, b_1 = 1/25. ∎

FC part B enumerates this count independently.

### 3.5 Theorem 158B: (Rp), (Tr), (Ex), (R-II) are empty [PROOF]

In all four, 12 ∈ S and the nodes include 0, the four roots of D and 1, so Lemma 158.3 applies.

**(Ex), (Tr).** The units are the five single stages of B, on five distinct nodes ≠ 1. The light groups are the S-groups off node 1.
- (c): the zero-sum same-type rows on S that vanish at stage 12 lie in N_5 ∩ 𝒩 and vanish on B. There are two independent ones: in (Ex) the two pairs without stage 12; in (Tr) two of the differences of the triple and the pair.
- (a): a light group has zero level sums, so n_G is a combination of rows (e_t − e_{t′})A with e_t − e_{t′} ∈ N_5. These lie in N_4 and vanish at stage 12.
- Lemma 158.2: the two highest B-stages share a node. ✗

**(Rp).** The units are the four single B-stages and K = {k, k′} with β_K ≠ 0, on five distinct nodes.
- (b): n_K = b_{k′}(e_{k′} − e_k)A ∈ 𝒩, since both stages are off T at one node.
- (c): ρ_1 is the difference of the pair off node 1, and ρ_2 = e_{k′} − e_k.
- Lemma 158.2. ✗

**(R-II).** N_5 = Ann(𝒳). Let ρ ∈ N_5.
- On T_δ = {p, 12, z}: killing τ_δ and τ_δ² gives ρ_z = 0 and ρ_p + ρ_12 = 0.
- The node sums at 0, the three B′-roots and γ kill P_5 on five nodes, so all vanish.
- So N_5 = ℝ(e_12 − e_p) ⊕ {ρ on S_γ : ρ ⊥ 1, τ, τ²}.
- Δ_2 and Δ_3 lie in N_5 and vanish at stage 12, so both are supported on S_γ.
- By the top identity the highest weighted stage off node 1 carries Δ_2, so it lies in S_γ and all of B′ is below it.
- At the highest B′-stage, at node y ≠ γ: every weighted stage above it has node γ or 1, and Δ_2 = Δ_3 = 0 there. 23.1 gives 3γ = 2y + 1 with γ, y roots of D, against Fact N (exact: EW B2; FC A3 again). ✗ ∎

**Corollary 158C.** Under D(1), M = 2 with m = 2 implies (P) or (R-I). In (R-I) z ≤ 1. So row 3 (M = 2, z ∈ {2, 3}, m = 2) no longer cites Fang's Theorem 2 for the pair structure, and row 2 (M = 2, z ≤ 1, m = 2) is exactly (R-I).

### 3.6 The frame of (R-I) with 12 ∉ T [PROOF]

- **ε = 0.** A quadratic ατ + ωτ² constant on four values is zero, so K would vanish on all weighted stages ≥ 2, including stage 12. So N_4 = b∘D_4 ⊕ ℝκ_4, and for 12 ∉ T: 𝒩 = b∘D_4.
- **Δ_2 = α·b∘τ.** Write Δ_2 = b∘(ατ_γ + βτ_δ + ωτ²) ∈ N_6. Testing with τ_γ² (degree 5) gives ωκ_γ = 0. Testing with τ³ (degree 6) gives (α − β)κ_γ = 0.
- **n_5 = 2.** By 42C, n_5 = 3 would give D_5 = 𝒟 ∋ c∘D(c), which is D(1) ≠ 0 at stage 12 ∉ T. So N_5 = b∘τ∘P_1(c), and Δ_3 = b∘τ∘ℓ_3(c).
- **Top.** For i ∈ S_X at node x: (Δ_3 − (1 + x)Δ_2)(i) = b_i(1 − x)³/6 + Σ_{l>i, c_l∉{1,x}} b_l(c_l − 1)(c_l − x)a_li = b_iτ_i·c_X, with one constant c_X. If no stage above i had a node outside {1, x}, then τ_i = (1 − x)³/(6c_X). The four τ-values are distinct, so this holds for at most one stage of S_X.
- **Off-T columns.** As in frame A, every off-T column is exact on cubics. At the highest off-T stage with node y ≠ 1 this gives γ, δ ≠ 1 and ∫_y^1 (1 − t)(t − γ)(t − δ)dt = 0.

I found no contradiction in (R-I) and did not count unknowns against equations.

## 4. Computations to run

**Script FC.**

*Purpose.*
- A1: Fact F on 𝒬 (the determinant of 20.2).
- A2: the divided differences of 158.1(b).
- A3: the 3:2 link and the exact form of Fact N.
- A4: the K-facts of (Q).
- B: an independent enumeration of the count of 158A over (b_1, |Z′|, group sizes, τ-level types, |B′|, position of stage 12) with the rules of 3.1 and 3.4.

*Confirming outcome.* ALL PASS, with B1 listing exactly the labels (P), (Tr), (Ex), (R-I), (R-II) and no OTHER. (Rp) is a node coincidence inside (P) that a count cannot see.

*Refuting outcome.* A label OTHER means a configuration that 158A missed. A FAIL in A1–A4 means an identity used in 3.1, 3.2 or 3.5 is wrong.

*Not tested.* Lemmas 158.2 and 158.3 and Theorem 158B (hand arguments), and the cited m = 2 frame and 13A.

*Expected time.* A few seconds.

```python
import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, y = sp.symbols('t x y')
D = lambda a: a**4 - R(20, 9)*a**3 + R(5, 3)*a**2 - R(10, 21)*a + R(5, 126)
# ---------- Part A: identities ----------
basis = [t - 1, (t - 1)*t, (t - 1)*t**2]
I = lambda f, a: sp.integrate(f, (t, a, 1))
Mx = sp.Matrix([[f.subs(t, x) for f in basis], [I(f, x) for f in basis], [I(f, y) for f in basis]])
d = sp.factor(Mx.det())
rep("A1 Fact F on cubics vanishing at 1: det(ev_x, I_x, I_y) = +-(1-x)^4 (y-x)^2 (1-y)^2/24",
    sp.expand(d**2 - ((1 - x)**4*(y - x)**2*(1 - y)**2/24)**2) == 0, str(d))
ts = sp.symbols('t1:5'); Pi = sp.Mul(*[t - a for a in ts]); dPi = sp.diff(Pi, t)
g = [1/dPi.subs(t, a) for a in ts]
mom = [sp.simplify(sum(g[j]*ts[j]**k for j in range(4))) for k in range(4)]
sig = sp.simplify(sum(g[j]/ts[j] for j in range(4)) + 1/sp.Mul(*ts))
rep("A2 four levels: beta_j = kappa/(t_j Pi'(t_j)) has moments 0,0,0 (k=1,2,3), kappa (k=4), sum -kappa/(t1 t2 t3 t4)",
    mom == [0, 0, 0, 1] and sig == 0)
G2 = (1 - y)**2/2; G3 = (1 - y)**2*(2 + y)/3
rep("A3a G_3(y) - (1+x) G_2(y) = (1-y)^2 (1+2y-3x)/6", sp.expand(G3 - (1 + x)*G2 - (1 - y)**2*(1 + 2*y - 3*x)/6) == 0)
res = sp.resultant(sp.expand(126*D(y)), sp.expand(126*81*D((2*y + 1)/3)), y)
rep("A3b EXACT: no roots g, y of D with 3g = 2y + 1 (resultant nonzero; EW B2 again)", res != 0)
K = 630*D(t)
rep("A4 K = 630 D: int K t^k = delta_k0 for k <= 4, K(0) = 25, K(1) = 5",
    [sp.integrate(K*t**k, (t, 0, 1)) for k in range(5)] == [1, 0, 0, 0, 0] and K.subs(t, 0) == 25 and K.subs(t, 1) == 5)
# ---------- Part B: enumeration of the count of Theorem 158A ----------
def types(s):   # (number of tau-levels v, sigma != 0, mu4 != 0) allowed for a group of s weighted stages (158.1(b))
    out = []
    if s >= 2: out.append((1, 0, 0))
    if s >= 4: out += [(2, 0, 0), (4, 1, 1)]
    if s >= 6: out.append((3, 0, 0))
    if s >= 8: out.append((4, 0, 0))
    if s >= 5: out += [(5, a, b) for a in (0, 1) for b in (0, 1)]   # v >= 5: no restriction used
    return out
def label(zp, G, X, nB, b1):   # G sorted list of (size, v, sigma != 0); X = index of the group of stage 12, or None
    szv = [(a[0], a[1]) for a in G]
    if szv == [(2, 1), (2, 1)] and zp in (2, 3): return "(P)"
    if szv == [(2, 1), (3, 1)] and (zp, nB, b1) == (2, 4, 'R') and X is not None: return "(Tr)"
    if szv == [(2, 1), (4, 2)] and (zp, nB, b1) == (1, 4, 'R') and X is not None: return "(Ex)"
    if G == [(4, 4, 1), (4, 4, 1)] and (zp, nB) == (0, 3): return "(R-I)"
    if G == [(2, 1, 0), (5, 5, 1)] and (zp, nB, b1) == (1, 3, 'R') and X == 0: return "(R-II)"
    return "OTHER"
found = {}
for b1 in ('0', 'R', 'g'):               # b_1 = 0, b_1 = 1/25, other nonzero
    for zp in range(0, 8):               # |Z'|
        for sg in range(2, 10):
            for sd in range(2, 10):
                nB = 11 - zp - sg - sd   # |B'|
                if nB < 0: continue
                for tg in types(sg):
                    for td in types(sd):
                        if tg[2] != td[2]: continue                          # mu4_gamma + mu4_delta = 0
                        if zp < (tg[0] == 1) + (td[0] == 1): continue        # couples, 158.1(d)
                        dimW = 2 if tg[0] == td[0] == 1 else 3
                        for loc in ('B', 'g', 'd'):                          # where stage 12 is
                            if loc == 'B' and nB < 1: continue
                            tX, tY = (tg, td) if loc == 'g' else (td, tg)
                            good = False
                            if zp + 2*dimW <= 6:                             # Z'-count without the exception
                                nmax = nB + (b1 != '0') + tg[1] + td[1]      # largest possible number of live nodes
                                good = nmax >= 6 or (nmax == 5 and (b1 == '0' or
                                       (b1 == 'R' and loc != 'B' and tX[1] == 0)))   # (Q): five nodes with 0 exclude 1
                            elif (zp + 2*dimW == 7 and b1 == 'R' and loc != 'B'      # the exception
                                  and tX[0] <= 2 and (tY[0] <= 2 or tX[0] == 1)):
                                good = min(4, nB + (1 if (tY[0] >= 3 and tY[1]) else 0)) >= 4   # four roots of D live
                            if not good: continue
                            Gl = sorted([(sg, tg[0], tg[1]), (sd, td[0], td[1])])
                            X = None if loc == 'B' else Gl.index((sg, tg[0], tg[1]) if loc == 'g' else (sd, td[0], td[1]))
                            lab = label(zp, Gl, X, nB, b1)
                            found.setdefault(lab, set()).add((b1, zp, tuple(Gl), nB, loc != 'B'))
for lab in sorted(found):
    print("  %-7s %d configurations, e.g. %s" % (lab, len(found[lab]), sorted(found[lab])[0]), flush=True)
rep("B1 count of 158A (coverage only): the survivors are exactly (P), (Tr), (Ex), (R-I), (R-II)",
    set(found) == {"(P)", "(Tr)", "(Ex)", "(R-I)", "(R-II)"}, "labels found: %s" % sorted(found))
print("Exact: A1-A4. Enumeration (tests coverage of the count only): B1. NOT tested: Lemmas 158.2, 158.3, "
      "Theorem 158B, the frame of (R-I), and the cited m = 2 frame and 13A. (Rp) is a node coincidence inside (P).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EY (154), EZ (155), FA (156) and FB (157)** stay as proposed and are not re-issued.


---

<!-- session 159, 2026-12-27 23:01, 12 min -->

## 1. STATE

**Inputs.** No output of Scripts EX, EY, EZ, FA, FB or FC was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except row 22 at leaf (I5), piece t = 8. That piece is reduced to the finite test of 156A and is empty on numbers; the exact step (FA or EY) is unrun. Still cited: Butcher's bound, and Fang's Theorem 2 in three places:
- (F2-i) M ≥ 8: 157A proves 12 ∈ T; 157B reduces 12 ∉ T to Script FB, unrun.
- (F2-ii) M = 2 with m = 2: reduced by 158A to the residual leaf (R-I).
- (F2-iii) the case (E1), which is not defined in visible text.

**What this session changed.**
- **Session 158 refereed; it stands** (section 2): 158.1, 158.2, 158.3, the count of 158A case by case, and all four parts of 158B.
- **Theorem 159A [PROOF, given 13A, the m = 2 frame, 8E, 42B].** (R-I) with 12 ∈ T is empty. Proof in five lines: n_5 ≥ 3 forces D_5 = 𝒟 ∋ c∘D(c), and at node 1 a quadratic in τ with constant term −D(1) ≠ 0 would vanish at four τ-values.
- **Lemma 159.1 [PROOF].** In (R-I) with 12 ∉ T the six values 0, γ, δ, y_2, y_1, 1 are pairwise distinct, E_5 = P_5(c) ⊕ 𝒟, stage 11 ∈ T, and stages 10 and 11 are not at the same T-node.
- **Theorem 159B [PROOF of the reduction].** (R-I) with 12 ∉ T forces the finite node system (E0)–(E4) below: four unknowns, three equations (E0) that leave a curve, and four more. The branch 4(y_2 − y_1) = 2 is empty by hand.
- **Script FD [NEEDS COMPUTATION]** decides the system. It tests independence first, gives an exact gcd, and gives an exact certificate through (E3), (E4) wherever an admissible real point survives (E0)–(E2).
- **Link to FB.** (E0), (E1), (E3) are exactly the system of frame A (157B) with Q replaced by W = (t − γ)(t − δ). If FB certifies frame A empty for every quadratic Q, (R-I) is empty as well.
- Hand numbers for one labelling [SKETCH, not a proof]: with (γ, δ, y_1, y_2) = (r_1, r_3, r_2, r_4), the roots of m_λ in increasing order, the defects of (E1) and (E2) at λ = 0, 1/2, 1 are (−0.009, −0.051, −0.093) and (+0.139, +0.046, +0.007). They vanish near λ ≈ −0.1 and λ ≈ 1.07, not together.

**Leaf (R-I), 12 ∉ T, to carry** (M = 2, m = 2; T on nodes γ ≠ δ).
- Z′ = ∅; T = S, four stages with four distinct τ-values at each node; U = {1, j_2, j_1, 12} with 6 ≤ j_2 < j_1 ≤ 10, on nodes 0, y_2, y_1, 1; stage 11 ∈ T.
- 𝒩 = b∘D_4; Δ_2 = α·b∘τ; N_5 = b∘τ∘P_1(c); E_5 = P_5(c) ⊕ 𝒟.
- W = t² − e_1t + e_2 = (t − γ)(t − δ); Z(x) = ∫_0^x tW; Z_1(x) = ∫_0^x t²W; H(x) = ∫_x^1 (1 − t)W; I(y_1) = ∫_0^1 t(t − 1)W(t)(t − y_2)dt, and I(y_2) likewise with y_1.
- (E0) t(t − 1)W(t)(t − y_1)(t − y_2) ⊥ P_2 on [0, 1], that is W·(t − y_1)(t − y_2) = N − sC.
- (E1) 3y_2² − 4e_1y_2 + 6e_2 = 0.
- (E2) 3(1 − y_1)² − 4(2 − e_1)(1 − y_1) + 6(1 − e_1 + e_2) = 0.
- (E3) (y_2Z(y_1) − Z_1(y_1))·y_2D(y_2) + Z_1(y_2)·y_1D(y_1) = 0.
- (E4) (1 − y_2)·I(y_1)·Z(y_1) + y_1·I(y_2)·H(y_2) = 0.
- (E1), (E2) give e_1 = (3y_2² − 3y_1² − 2y_1 − 1)/(4(y_2 − y_1) − 2) and e_2 = (4e_1y_2 − 3y_2²)/6.

**Frame A (M = 8, 12 ∉ T), to carry.** Z′ = ∅; T = S on eight nodes; U = {1, e, e′, 12} on 0, x, y, 1; e′ ≤ 9; 𝒩 = b∘τ∘P_2(c); Q(t − x)(t − y) = N − sC, with N = t⁴ − (5/3)t² + (20/21)t − 5/42 and C = t³ − (3/2)t² + (9/14)t − 1/14; (i) Z(x) = 0; (ii) = (E3) with (x, y, Q) for (y_2, y_1, W). Script FB decides.

**Frame of (I5) with t = 8, to carry.**
- T = {2, 3, 4, r, 8, 11}; U = {1, u_1, 7, 9, 10, 12} on 0, p, q, w, y, 1; y = (1 + w)/2.
- S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0.
- λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): the forms (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0, and (L5): (1 − q)(q − w)Q(q)D(y) = (1 − y)²Q(y)D(q) have rank ≤ 2. Script FA decides.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-i): 12 ∈ T proved; 12 ∉ T reduced (FB unrun). (F2-ii): (R-I) with 12 ∈ T empty (159A); 12 ∉ T reduced to (E0)–(E4) (159B, FD unrun). (F2-iii): untouched |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim at 160; final in the last two sessions |
| 9 (W) | W1, W2 written; row 8 at 161, rows 21/22 at 162–163, the H results (157–159) at 164 |

**Where session 160 starts.**
1. If outputs of EY, EZ, FA, FB, FC or FD are given, read them first.
2. Interim synthesis G, short form: rows 2, 3, 8 and 22 changed since session 147.
3. If words remain, a T-side equation for (R-I): (b∘τ)A = ℓ_1·b∘τ∘(c − c_11), a_{11,j_1} = 0 if j_1 = 10, and the top identities on S_X. This would give a hand route independent of FD.
4. Referee 159A, 159.1 and (E0)–(E4).

```json
{"session": 159,
 "item": "R+H: (F2-ii), residual leaf (R-I) of M = 2, m = 2 under D(1)",
 "verdict": "rows 2/3, citation (F2-ii), residual leaf (R-I) (M = 2, m = 2, Z' empty, T = S with four tau-values at each of the two tau-nodes). Session 158 refereed, stands (158.1, two-tops Lemma 158.2, 158.3, the count of 158A case by case, all four parts of 158B). Theorem 159A (hand proof, given 13A, the m = 2 frame, 8E, 42B): (R-I) with 12 in T is EMPTY: b*tau_delta and the 42B rows give n_5 >= 3, so D_5 = D' contains cD(c), and at node 1 a quadratic in tau with constant term -D(1) would vanish at four tau-values. Lemma 159.1 (12 not in T): the six node values 0, gamma, delta, y_2, y_1, 1 are distinct, E_5 = P_5(c) + D' (direct), stage 11 in T, stages 10 and 11 not at one tau-node. Theorem 159B (reduction, hand proof): with W = (t-gamma)(t-delta) and off-T stages j_2 < j_1 at nodes y_2, y_1: (E0) W(t-y_1)(t-y_2) = N - sC (six-node rule), (E1) int_0^{y_2} tW = 0 (row j_2), (E2) int_{y_1}^1 (1-t)W = 0 (column j_1, cubic exactness), (E3) the level-5 equation of rows j_2, j_1, (E4) a_{j_1 j_2} computed from row and column; four unknowns, (E0) leaves a curve, four further equations. The branch 4(y_2-y_1) = 2 is empty by hand. (E0),(E1),(E3) is the frame-A system of 157B with Q = W, so FB would also decide. Script FD decides exactly (independence test, gcd of two resultants, exact divisibility certificates through (E3),(E4), 80-digit root data); not run. Hand numbers in one labelling: (E1) and (E2) vanish near lambda = -0.1 and 1.07, not together (sketch). Row 22 leaf (I5), t = 8: unchanged, FA or EY unrun; (F2-i) 12 not in T: FB unrun. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 158",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers; exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "issued in full in session 147; interim at 160, final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T proved (157A), 12 not in T reduced (157B, FB unrun). (F2-ii) M = 2, m = 2: Fang's structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty by proof (159A); (R-I) with 12 not in T reduced to the finite system (E0)-(E4) (159B, FD unrun). (F2-iii) (E1): still cited, not defined in visible text. Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153)",
  "W": "in progress: W1 (149), W2 (150) written; row 8 at 161, rows 21/22 at 162-163, H results at 164"},
 "next": "G (interim, short form) and R for session 159, unless outputs of EY, EZ, FA, FB, FC or FD are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 158.1 [CHECKED].**
- (a): τ_X = (c − X′)∘τ/(X − X′) has degree 3, and τ_X^k = τ^{k−1}∘τ_X has degree 2k + 1 ≤ 7 for k ≤ 3; τ⁴ has degree 8.
- (b): the three equations Σ(β_jt_j)t_j^k = 0, k = 0, 1, 2, leave zero or at least four nonzero β_j. For v = 4, partial fractions of 1/Π at t = 0 give σ = −κ/(t_1t_2t_3t_4), and μ^{(4)} = κ.
- (c), (d): re-derived.

**Lemma 158.2 (two tops) [CHECKED].**
- For φ ∈ 𝒬, stages at node 1 and zero-weight stages drop out of 139.1, so the left sum runs over the groups and units exactly.
- Summed over a unit U, every element of 𝒩 contributes its ν-coordinate times ν̂(U), by (c).
- At U = H_1 no row a_{min K} reaches a column of H_1, because min K ≤ min H_1 for every K.
- I_x ≠ 0 on 𝒬 for x ≠ 1: take φ = (t − 1)(t − x)². So ν̂(H_1) ≠ 0 and Ψ′ ∝ I_{c_{H_1}}.
- At U = H_2 only K = H_1 contributes. The conclusion I_{c_{H_2}} ∈ span(ev_{c_{H_1}}, I_{c_{H_1}}) on 𝒬 contradicts Fact F for distinct nodes ≠ 1.

**Lemma 158.3 [CHECKED].** n_5 ≥ 3 because b∘τ_δ is nonzero at stage 12 and the three rows of 42B vanish there. dim 𝒳 ≥ 9 needs six distinct nodes, as stated.

**Theorem 158A [CHECKED]**, every branch re-counted from 11 = |Z′| + |S| + |B′|.
- Case A, |Z′| = 2, b_1 ≠ 0, |B′| = 5 [filling]: if a B′-stage at node 0 cancels b_1, at most four nodes are live, which is impossible. Otherwise all five distinct B-nodes are live and contain 0, so (Q) excludes node 1 and 12 ∈ S. In (Rp) the coincident pair may contain stage 1; 158B's proof covers this, because stage 1 is a weighted stage off node 1.
- Case B, Z′ = ∅: |S_X| ≥ 4 for every v_X ≥ 2, so |B′| ≤ 3, and only (4, 4) survives.
- Case B, |Z′| = 1: the sub-cases v_γ ≤ 2 and v_γ = 3, 4, ≥ 5 re-derived; the sizes (5, 2, 3) are forced.

**Theorem 158B [CHECKED].**
- (Ex), (Tr), (Rp): hypotheses (a), (b), (c) of 158.2 verified in each. In (Ex) the group of four has two types, and its n_G is a combination of same-type differences.
- (R-II): on T_δ = {p, 12, z} the two conditions have determinant t_0τ_z(τ_z − t_0) ≠ 0. The five node sums at 0, the three B′-roots and γ vanish. 23.1 then gives 3γ = 2y + 1 between two roots of D, against Fact N.

**3.6 of session 158 [CHECKED]:** ε = 0, 𝒩 = b∘D_4, ω = 0 and α = β by the tests τ_γ² and τ³, n_5 = 2, the top formula with constant (1 − x)³/6.

No [ERROR] in session 158.

## 3. Work

### 3.0 Setting

(R-I) as in the STATE of session 158: a 12-stage method of order ≥ 9 with D(1), M = 2, m = 2, Z′ = ∅, T = S = S_γ ⊔ S_δ with four distinct τ-values on each, three off-T stages j_2 < j_1 < j_0 in {6, …, 12}.

*Cited, not visible:* 13A (dim D_4 = 3, dim 𝒩 = 3); the m = 2 frame of sessions 21 and 22A (D_4 = span(τ_γ, τ_δ, τ²) is supported on T; stages 2–5 lie in T as couples).

*Visible and used:* 8E, 42B, 139.1, W2.4.

𝒟 = span(τ_γ, τ_δ, τ_γ², τ_δ²) ⊂ D_5 has dimension 4 and is supported on T.

### 3.1 Theorem 159A: (R-I) with 12 ∈ T is empty [PROOF]

Let 12 ∈ S_δ, so δ = 1.

1. b∘τ_δ ∈ b∘D_3 ⊂ N_5, and its entry at stage 12 is b_12τ_12 ≠ 0.
2. Δ_2, c∘Δ_2 and Δ_2A lie in N_5 (42B(b)), vanish at stage 12, and span dimension ≥ 2 (42B(a)). So n_5 ≥ 3.
3. By 8E, n_5 = 6 − dim D_5 + π_5 with π_5 ≤ 1, and dim D_5 ≥ dim 𝒟 = 4. So dim D_5 = 4 and π_5 = 1. Hence D_5 = 𝒟 and c∘D(c) ∈ 𝒟.
4. On S_δ this reads 1·D(1) = a_δτ_i + b_δτ_i² for four distinct values τ_i. The polynomial b_δt² + a_δt − 1/126 has at most two roots. ✗ ∎

The argument needs only three τ-values on the weighted T-stages at node 1. It does not use Z′ = ∅ or the count of 158A.

### 3.2 Lemma 159.1 (frame for 12 ∉ T) [PROOF]

Let 12 ∉ T. Then j_0 = 12. Write y_2 = c_{j_2}, y_1 = c_{j_1}. From 158's 3.6 (checked above): 𝒩 = b∘D_4, Δ_2 = α·b∘τ with α ≠ 0, N_5 = span(b∘τ_γ, b∘τ_δ), dim E_5 = 10.

**(a) The values 0, γ, δ, y_2, y_1, 1 are pairwise distinct, and E_5 = P_5(c) ⊕ 𝒟.**
- Let p ∈ P_5 and d ∈ 𝒟 with p(c) + d = 0. For q ∈ P_3, q(c)∘d is a defect of degree ≤ 8, so ∫qp = b·(q(c)∘p(c)) = 0. Stage 1 gives p(0) = 0. So p = k·tD (W2.4(c)).
- Stage 12 is off T, so k·D(1) = 0 and k = 0. Hence p = 0 and d = 0.
- So P_5 ⊕ 𝒟 → ℝ¹² is injective, with image of dimension 10 inside E_5. The image is E_5.
- Every node is one of the six values. If two of them coincided, a nonzero p ∈ P_5 would vanish at all nodes. ✗

**(b) Values on U.** If V ∈ E_5 comes from an expression with interpretation p_V, then V_i = p_V(c_i) + n_V·c_iD(c_i) for i ∈ U, and n_V = 0 for V ∈ E_4.
- V − p_V(c) ∈ D_5 ⊂ E_5 is r(c) + d, with r(c) a defect, so r = n·tD as in (a).
- For V ∈ E_4 the defect lies in D_4, which is supported on T.

**(c) Stage 11 ∈ T, j_1 ≤ 10, and stages 10, 11 are not both in one S_X.**
- By (a) every stage ≤ 11 is off node 1. The top identity gives Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0, and Δ_2 is supported on T.
- If 10, 11 ∈ S_X at node x, the formula of 158's 3.6 gives b_i(1 − x)³/6 = c_X·b_iτ_i at both stages, because the only stages above them sit at x and 1. Then τ_10 = τ_11. ✗

**(d) Cubic exactness at U-columns.** Δ_2, Δ_3, Δ_4 ∈ 𝒩 = b∘D_4 vanish on U, and Δ_1 = 0. By 139.1, for j ∈ U and every cubic φ: Σ_{l>j} b_lφ(c_l)a_lj = b_j∫_{c_j}^1 φ. ∎

### 3.3 Theorem 159B (the reduction) [PROOF]

**Statement.** In (R-I) with 12 ∉ T, with the notation of the STATE, the real numbers γ, δ, y_2, y_1 are pairwise distinct, differ from 0 and 1, and satisfy (E0), (E1), (E2), (E3), (E4).

**Proof.** Put v = c∘W(c) ∈ E_3. It vanishes at stage 1 and on T, and v_i = c_iW(c_i) on U.

*(E0).* Π_6 = t(t − 1)W(t)(t − y_1)(t − y_2) vanishes at every node. For k ≤ 2: ∫Π_6t^k = b·(Π_6(c)∘c^k) = 0. Then W·(t − y_1)(t − y_2) is monic, of degree 4 and orthogonal to P_2 for the weight t(1 − t), so it is N − sC (140.2; FD A2). This holds for b_1 = 0 as well.

*(E1).* Av ∈ E_4 has interpretation Z, so (Av)_i = Z(c_i) on U by 159.1(b). Every stage below j_2 is stage 1 or a T-stage, so (Av)_{j_2} = 0. Hence Z(y_2) = 0, and Z(x) = x²(3x² − 4e_1x + 6e_2)/12 with y_2 ≠ 0.

*(E2).* In 159.1(d) at j = j_1 the stages above are T-stages and stage 12. Take φ = (t − γ)(t − δ)(t − 1): the left side is 0 and b_{j_1} ≠ 0. So H(y_1) = 0, and H(x) = (1 − x)²(3(1 − x)² − 4(2 − e_1)(1 − x) + 6(1 − e_1 + e_2))/12 with y_1 ≠ 1 (FD A1).

*(E3).* A(c∘v) ∈ E_5 has interpretation Z_1. By 159.1(b), with one constant n:
- row j_2: 0 = Z_1(y_2) + n·y_2D(y_2);
- row j_1: a_{j_1j_2}·y_2²W(y_2) = Z_1(y_1) + n·y_1D(y_1), while level 4 gives a_{j_1j_2}·y_2W(y_2) = Z(y_1).

So y_2Z(y_1) − Z_1(y_1) = n·y_1D(y_1). Cross-multiplying with the first line removes n.

*(E4).* In 159.1(d) at j = j_2 with the same φ, only l = j_1 contributes: b_{j_1}a_{j_1j_2}W(y_1)(1 − y_1) = b_{j_2}H(y_2).
- With a_{j_1j_2} = Z(y_1)/(y_2W(y_2)): b_{j_1}(1 − y_1)W(y_1)Z(y_1) = b_{j_2}y_2W(y_2)H(y_2).
- The six nodes are distinct, and j_1, j_2 are the only stages at their nodes. The rule is interpolatory, so b_jΠ_6′(c_j) = I(c_j).
- Π_6′(y_1) = y_1(y_1 − 1)W(y_1)(y_1 − y_2) and Π_6′(y_2) = y_2(y_2 − 1)W(y_2)(y_2 − y_1). Substituting and cancelling gives (E4). ∎

**Count.** The unknowns are e_1, e_2, y_1, y_2. (E0) is three equations and leaves the curve of root quadruples of m_λ with a labelling. (E1) to (E4) are four more. Since E2 − E1 = e_1·(4(y_2 − y_1) − 2) − (3y_2² − 3y_1² − 2y_1 − 1), W is rational in (y_1, y_2) off the branch below.

**The branch 4(y_2 − y_1) = 2 is empty [PROOF].**
- There E2 − E1 = 0 reads y_1 = 1/4, so y_2 = 3/4, f_1 = 1 and f_2 = 3/16.
- The coefficients of t³, t², t in (E0) give e_1 = s − 1, e_2 = s/2 − 41/48, and then 5s/112 = 5/56. So s = 2, e_1 = 1, e_2 = 7/48.
- (E1) needs 6e_2 = 3e_1 − 27/16, that is e_2 = 7/32. ✗ (FD B2 repeats this exactly.)

**Whether (E1) and (E2) are one equation.** Under t ↦ 1 − t, m_λ goes to m_{1−λ}, and (E1) for one configuration is (E2) for its mirror image. The mirror image is a different configuration unless λ = 1/2 and γ + δ = 1. I see no identity that ties (E1) to (E2) on a fixed configuration, but I have not proved independence. FD tests it (B0, B1) before it eliminates, and its decision fails if a resultant is zero.

**Hand numbers [SKETCH].** Labelling (γ, δ, y_1, y_2) = (r_1, r_3, r_2, r_4), with r_i the roots of m_λ in increasing order.

| λ | roots of m_λ | y_2 from (E1), minus r_4 | y_1 from (E2), minus r_2 |
|---|---|---|---|
| 0 | 0.1398, 0.4164, 0.7232, 0.9429 | 0.9342 − 0.9429 = −0.009 | 0.5556 − 0.4164 = +0.139 |
| 1/2 | 0.1175, 0.3574, 0.6426, 0.8825 | 0.8318 − 0.8825 = −0.051 | 0.4032 − 0.3574 = +0.046 |
| 1 | 0.0571, 0.2768, 0.5836, 0.8602 | 0.7674 − 0.8602 = −0.093 | 0.2834 − 0.2768 = +0.007 |

In this labelling the two defects vanish on opposite sides of [0, 1] in λ. The other eleven labellings, and quadruples with nodes outside (0, 1), are not covered by hand; FD covers all.

### 3.4 Corollary 159C [PROOF, given 158A]

Under D(1), a method with M = 2 and m = 2 has Fang's structure (P), or lies in (R-I) with 12 ∉ T and its nodes solve (E0)–(E4). So citation (F2-ii) rests on one finite test. Script FD decides it. Script FB decides it too, if its certificate for frame A holds for every real quadratic Q and every ordered pair (x, y).

**What I did not do.** I did not use the T-side of (R-I): the rows of the eight T-stages, (b∘τ)A ∈ N_5, and the top identities on S_X. I found no hand contradiction in (E0)–(E4).

## 4. Computations to run

**Script FD.**

*Purpose.*
- A1–A3: the closed forms of Z and H, the family N − sC, and the identity E2 − E1.
- B0, B1: independence of the three (E0) equations after (E1), (E2) are solved for e_1, e_2.
- B2: the branch 4(y_2 − y_1) = 2, exactly.
- C0: a control at the six-point Lobatto nodes.
- C1: the decision.

*How C1 decides.* It takes g = gcd of two resultants in y_2. For each irreducible factor h of g it tests exactly whether h divides the resultants of R0 with (E3) and with (E4). At each real root it finds the real common solutions to 80 digits, tests admissibility (W with two distinct real roots, six distinct nodes), and prints (E3) and (E4).

*Confirming outcome.* ALL PASS. Then (R-I) with 12 ∉ T is empty. The verdict line says whether this rests on "no admissible real solution of (E0)–(E2)" (exact gcd, root data on numbers), on the exact divisibility certificate, or on 80-digit values.

*Refuting outcome.*
- FAIL B0 or B1: the equations are dependent and nothing is decided.
- FAIL C1 with a line CANDIDATE: an admissible point satisfies all of (E0)–(E4). Then agenda item 5 applies to (R-I).

*Not tested.* The hand arguments of 159A, 159.1 and 159B, the cited m = 2 frame, and 13A.

*Expected time.* Under two minutes.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 80
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, s, e1, e2, y1, y2 = sp.symbols('t x s e1 e2 y1 y2')
D = lambda a: a**4 - R(20, 9)*a**3 + R(5, 3)*a**2 - R(10, 21)*a + R(5, 126)
W = t**2 - e1*t + e2
I01 = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))
Z = sp.integrate(sp.expand(t*W), (t, 0, x)); Z1 = sp.integrate(sp.expand(t**2*W), (t, 0, x))
H = sp.integrate(sp.expand((1 - t)*W), (t, x, 1))
E1 = 3*y2**2 - 4*e1*y2 + 6*e2
E2 = 3*(1 - y1)**2 - 4*(2 - e1)*(1 - y1) + 6*(1 - e1 + e2)
Dn = 4*(y2 - y1) - 2; Nn = 3*y2**2 - 3*y1**2 - 2*y1 - 1
# ---------- Part A: identities ----------
rep("A1 Z(y2) = y2^2 E1/12 and H(y1) = (1-y1)^2 E2/12",
    sp.expand(Z.subs(x, y2) - y2**2*E1/12) == 0 and sp.expand(H.subs(x, y1) - (1 - y1)**2*E2/12) == 0)
Nq = t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42); Cq = t**3 - R(3, 2)*t**2 + R(9, 14)*t - R(1, 14)
rep("A2 t(1-t)(N - sC) is orthogonal to P_2 for every s; D = N - (20/9)C; D(1-t) = N - (16/9)C",
    all(sp.expand(I01(t*(1 - t)*(Nq - s*Cq)*t**k)) == 0 for k in range(3))
    and sp.expand(D(t) - Nq + R(20, 9)*Cq) == 0 and sp.expand(D(1 - t) - Nq + R(16, 9)*Cq) == 0)
rep("A3 E2 - E1 = e1*Dn - Nn, and Nn = y1 - 1/4 on Dn = 0",
    sp.expand(E2 - E1 - e1*Dn + Nn) == 0 and sp.expand(Nn.subs(y2, y1 + R(1, 2)) - y1 + R(1, 4)) == 0)
# ---------- the equations ----------
E0 = [I01(t*(t - 1)*W*(t - y1)*(t - y2)*t**k) for k in range(3)]
E3 = sp.cancel(((y2*Z.subs(x, y1) - Z1.subs(x, y1))*y2*D(y2) + Z1.subs(x, y2)*y1*D(y1))/(y1*y2))
Iy1 = I01(t*(t - 1)*W*(t - y2)); Iy2 = I01(t*(t - 1)*W*(t - y1))
E4 = sp.cancel(((1 - y2)*Iy1*Z.subs(x, y1) + y1*Iy2*H.subs(x, y2))/(y1*(1 - y2)))
def sub(E):   # numerator after e2 := (4 e1 y2 - 3 y2^2)/6, e1 := Nn/Dn
    return sp.Poly(sp.fraction(sp.cancel(sp.expand(E).subs(e2, (4*e1*y2 - 3*y2**2)/6).subs(e1, Nn/Dn)))[0], y1, y2)
Rk = [sub(E) for E in E0]; R3 = sub(E3); R4 = sub(E4)
print("total degrees of R0, R1, R2, R3, R4:", [P.total_degree() for P in Rk + [R3, R4]], flush=True)
# ---------- Part B: independence, special branch ----------
g2 = sp.gcd(sp.gcd(Rk[0], Rk[1]), Rk[2])
rep("B0 independence: R0, R1, R2 have no common factor", g2.total_degree() == 0,
    "" if g2.total_degree() == 0 else "common factor: %s" % sp.factor(g2.as_expr()))
QQy = lambda P: sp.Poly(P.as_expr(), y2, domain='QQ')
r01, r02, r03, r04 = [QQy(Rk[0].resultant(P)) for P in (Rk[1], Rk[2], R3, R4)]
rep("B1 independence: Res_y1(R0,R1) and Res_y1(R0,R2) are nonzero polynomials in y2",
    (not r01.is_zero) and (not r02.is_zero), "degrees %s, %s" % (r01.degree(), r02.degree()))
print("  Res_y1(R0,R3) zero: %s; Res_y1(R0,R4) zero: %s" % (r03.is_zero, r04.is_zero), flush=True)
sb = {y1: R(1, 4), y2: R(3, 4)}
e2sp = sp.solve(E1.subs(sb), e2)[0]
Psp = [sp.Poly(sp.expand(E.subs(sb).subs(e2, e2sp)), e1) for E in E0]
gsp = sp.gcd(sp.gcd(Psp[0], Psp[1]), Psp[2])
rep("B2 EXACT: branch Dn = 0 (y1 = 1/4, y2 = 3/4) has no solution of (E0), (E1)",
    sp.expand(E2.subs(sb).subs(e2, e2sp)) == 0 and (not gsp.is_zero) and gsp.degree() == 0)
# ---------- Part C: control and decision ----------
f = sp.lambdify((e1, e2, y1, y2), E0 + [E3, E4], 'mpmath')
um, up = (1 - 1/mp.sqrt(7))/6, (1 + 1/mp.sqrt(7))/6
q1, q4 = mp.mpf(1)/2 - mp.sqrt(mp.mpf(1)/4 - um), mp.mpf(1)/2 + mp.sqrt(mp.mpf(1)/4 - um)
q2, q3 = mp.mpf(1)/2 - mp.sqrt(mp.mpf(1)/4 - up), mp.mpf(1)/2 + mp.sqrt(mp.mpf(1)/4 - up)
c0 = f(q1 + q3, q1*q3, q2, q4); a_, b_ = q1 + q3, q1*q3
rt = [(2*a_ + sg*mp.sqrt(4*a_**2 - 18*b_))/3 for sg in (-1, 1)]
rep("C0 control at the Lobatto nodes: (E0) holds to 1e-60; (E1) gives y2 = 0.1815, 0.8318 (hand values), not 0.8825",
    max(abs(c0[k]) for k in range(3)) < mp.mpf(10)**(-60) and abs(rt[0] - 0.1815) < 1e-3 and abs(rt[1] - 0.8318) < 1e-3,
    "roots %s, %s" % (mp.nstr(rt[0], 8), mp.nstr(rt[1], 8)))
def spec(P, v):   # coefficients in y1 (highest first) of P(y1, v), leading zeros trimmed
    n = P.degree(y1); cs = [mp.mpf(0)]*(n + 1)
    for (i, j), c in P.terms():
        q = sp.Rational(c); cs[n - i] += mp.mpf(q.p)/q.q*v**j
    sc = max([abs(c) for c in cs] + [mp.mpf(0)])
    while cs and abs(cs[0]) <= sc*mp.mpf(10)**(-50): cs = cs[1:]
    return cs
def relres(P, a, v):
    tot = mp.mpf(0); sc = mp.mpf(0)
    for (i, j), c in P.terms():
        q = sp.Rational(c); term = mp.mpf(q.p)/q.q*a**i*v**j; tot += term; sc += abs(term)
    return abs(tot)/sc if sc else mp.mpf(0)
g = sp.gcd(r01, r02); adm = []; bad = False
print("gcd of the two resultants: degree %s; factors (degree, multiplicity): %s"
      % (g.degree(), [(h.degree(), m) for h, m in g.factor_list()[1]]), flush=True)
for h, mult in g.factor_list()[1]:
    d3 = r03.rem(h).is_zero; d4 = r04.rem(h).is_zero
    rr = sp.real_roots(h)
    print("factor of degree %d: %d real roots; divides Res(R0,R3): %s; divides Res(R0,R4): %s"
          % (h.degree(), len(rr), d3, d4), flush=True)
    for r in rr:
        v = mp.mpf(str(sp.N(r, 75))); cands = None
        for P in Rk:
            cs = spec(P, v)
            if len(cs) == 0: continue
            try: cands = mp.polyroots(cs, maxsteps=2000, extraprec=800) if len(cs) > 1 else []
            except Exception as ex: cands = None; print("  root finding failed at y2 = %s: %s" % (mp.nstr(v, 15), ex))
            break
        if cands is None:
            bad = True; print("  y2 = %s: fibre not resolved (all R_k vanish, or no convergence)" % mp.nstr(v, 15), flush=True); continue
        for a in cands:
            if abs(mp.im(a)) > mp.mpf(10)**(-30)*(1 + abs(a)): continue
            a = mp.re(a)
            if max(relres(P, a, v) for P in Rk) > mp.mpf(10)**(-30): continue
            dn = 4*(v - a) - 2
            if abs(dn) < mp.mpf(10)**(-20): print("  y2 = %s, y1 = %s: on the branch Dn = 0 (see B2)" % (mp.nstr(v, 15), mp.nstr(a, 15))); continue
            a1 = (3*v**2 - 3*a**2 - 2*a - 1)/dn; a2 = (4*a1*v - 3*v**2)/6; disc = a1**2 - 4*a2
            if disc > mp.mpf(10)**(-20):
                ga, de = (a1 - mp.sqrt(disc))/2, (a1 + mp.sqrt(disc))/2; nodes = [mp.mpf(0), ga, de, v, a, mp.mpf(1)]
                mind = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)); good = mind > mp.mpf(10)**(-12)
            else: ga = de = mp.nan; good = False
            vals = f(a1, a2, a, v); lam = (20 - 9*(a1 + a + v))/4
            print("  solution of (E0),(E1),(E2): y2 = %s, y1 = %s, gamma = %s, delta = %s, lambda = %s, disc(W) = %s, admissible: %s"
                  % (mp.nstr(v, 20), mp.nstr(a, 20), mp.nstr(ga, 20), mp.nstr(de, 20), mp.nstr(lam, 15), mp.nstr(disc, 10), good), flush=True)
            print("    (E0) residuals %s; (E3) = %s; (E4) = %s" % ([mp.nstr(abs(vals[k]), 3) for k in range(3)], mp.nstr(vals[3], 60), mp.nstr(vals[4], 60)), flush=True)
            if good: adm.append((d3, d4, abs(vals[3]), abs(vals[4]), mp.nstr(v, 15)))
tol = mp.mpf(10)**(-20)
cand = [p for p in adm if p[0] and p[1] and p[2] < tol and p[3] < tol]
numb = [p for p in adm if p[0] and p[1] and not (p[2] < tol and p[3] < tol)]
for p in cand: print("CANDIDATE: admissible point at y2 = %s satisfies (E0)-(E4) to 1e-20" % p[4], flush=True)
decided = ok[3] and ok[4] and not bad
rep("C1 decision: no admissible real point satisfies (E0)-(E4)", decided and not cand,
    "admissible solutions of (E0)-(E2): %d; undecided fibres: %s" % (len(adm), bad))
if decided and not cand:
    if not adm: print("VERDICT: (R-I) with 12 not in T is EMPTY given 159B. Exact: the gcd. On 80-digit numbers: real roots, admissibility.")
    elif not numb: print("VERDICT: EMPTY given 159B. EXACT at every root of each factor carrying an admissible point: (E3) or (E4) fails (divisibility test).")
    else: print("VERDICT: EMPTY ON NUMBERS given 159B: at %d admissible point(s) (E3), (E4) fail only by 80-digit values." % len(numb))
else: print("VERDICT: NOT DECIDED or CANDIDATE; see the lines above.")
print("NOT tested: the hand arguments of 159A, 159.1, 159B, the cited m = 2 frame and 13A.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EY (154), EZ (155), FA (156), FB (157) and FC (158)** stay as proposed and are not re-issued.


---

<!-- session 160, 2026-12-27 23:14, 13 min -->

## 1. STATE

**Inputs.** No output of Scripts EX, EY, EZ, FA, FB, FC or FD was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except row 22 at leaf (I5), piece t = 8. That piece is reduced to the test of 156A and is empty on numbers; its exact step (FA or EY) is unrun. Fang's Theorem 2 is still cited in three places:
- (F2-i) M ≥ 8: 12 ∈ T is empty (157A); 12 ∉ T is frame A, reduced to Script FB (unrun).
- (F2-ii) M = 2, m = 2: reduced to leaf (R-I) (158A); (R-I) with 12 ∈ T is empty (159A); 12 ∉ T is reduced to a node system (159B, FD unrun).
- (F2-iii) the case (E1), which is not defined in visible text.

**What this session changed.**
- **Session 159 refereed.** 159A, 159.1 and the derivations of (E0) to (E4) stand; every constant was re-derived (section 2).
- **[ERROR] in the count of 159B.** (E3) and (E4) are not independent of (E2).
- **Proposition 160.1 [PROOF].** On (E0)+(E1): y_1Π′(y_1)·Γ_7 = y_2Π′(y_2)·Γ_6 = Ξ. Here Γ_7 = 0 is (E2), Γ_6 = 0 is (E4), and Ξ = 0 is (E3) unless D(y_1) = D(y_2) = 0. So the U-side system of (R-I) is **(E0), (E1), (E2): five equations in four unknowns**, overdetermined by one, not by three.
  - It is the same variety as frame A with Q = W, so FB and FD test one system and must agree.
  - FD still decides correctly, but its "exact certificates through (E3), (E4)" are vacuous: a point passing (E0) to (E2) passes (E3), (E4) and is printed as CANDIDATE. Such a point would be a U-side survivor, not a method.
- **Small gap in (E3) [filled].** If D(y_1) = D(y_2) = 0, the level-5 condition is Z_1(y_2) = 0 and y_2Z(y_1) = Z_1(y_1), not the product form. Nothing depends on it, because (E0) to (E2) decide.
- **Proposition 160.2 [PROOF, given the frame of 159.1].** In (R-I) with 12 ∉ T the stage pattern is forced:
  - j_2 = 6, j_1 = 7, T = {2, 3, 4, 5, 8, 9, 10, 11};
  - each of S_γ, S_δ has two stages in {2, …, 5} and two in {8, …, 11};
  - stages 10 and 11 lie in different S_X;
  - a_{l6} = ρ_X·a_{l7} with a_{l7} ≠ 0 for the two stages l of S_X above 7;
  - γ ∉ {2δ, δ/2}.
- **Interim synthesis G** (section 3.3).
- **Script FE [NEEDS COMPUTATION]** decides (E0)+(E1)+(E2) by a route independent of FD: (E0)+(E1) is a finite set, and (E2) is tested on it with an exact resultant certificate. It also checks 160.1 at every solution, real or complex.

**Leaf (R-I), 12 ∉ T, to carry** (M = 2, m = 2; T on nodes γ ≠ δ).
- Z′ = ∅; T = S = {2, 3, 4, 5, 8, 9, 10, 11}; U = {1, 6, 7, 12} on nodes 0, y_2, y_1, 1; the six node values are distinct.
- 𝒩 = b∘D_4; Δ_2 = α·b∘τ; N_5 = b∘τ∘P_1(c); E_5 = P_5(c) ⊕ 𝒟.
- (b∘τ_X)A ∈ b∘D_4, so it vanishes on U. (b∘τ)A = ℓ_1·b∘τ∘(c − c_11).
- On S_X with τ-values t_1, …, t_4: b_jt_j = κ_X/Π_X′(t_j), and κ_γ = −κ_δ ≠ 0.
- W = t² − e_1t + e_2 = (t − γ)(t − δ); Z(x) = ∫_0^x tW; Z_1(x) = ∫_0^x t²W; H(x) = ∫_x^1 (1 − t)W.
- (E0) W·(t − y_1)(t − y_2) = N − sC, with s = e_1 + y_1 + y_2.
- (E1) 3y_2² − 4e_1y_2 + 6e_2 = 0.
- (E2) 1 + 2y_1 + 3y_1² − 2e_1 − 4e_1y_1 + 6e_2 = 0.
- (E3), (E4): consequences of these (160.1).
- With e_2 from (E1), the three coefficient equations of (E0) are linear in y_1.
- Av − Z(c) = ζ_γτ_γ + ζ_δτ_δ + ζ′τ² for v = c∘W(c), with ζ′ ≠ 0 and ζ′τ_jτ_{j′} = Z(x) on the couple of S_X in {2, …, 5}; Z(γ) = γ³(2δ − γ)/12.

**Frame A (M = 8, 12 ∉ T), to carry.** Z′ = ∅; T = S on eight nodes; U = {1, e, e′, 12} on 0, x, y, 1; Q(t − x)(t − y) = N − sC, with N = t⁴ − (5/3)t² + (20/21)t − 5/42 and C = t³ − (3/2)t² + (9/14)t − 1/14; (i) Z(x) = 0; (ii) = (E3) with (x, y, Q) for (y_2, y_1, W). By 160.1, (ii) may be replaced by ∫_y^1 (1 − t)Q = 0.

**Frame of (I5), t = 8, to carry.**
- T = {2, 3, 4, r, 8, 11}; U = {1, u_1, 7, 9, 10, 12} on 0, p, q, w, y, 1; y = (1 + w)/2.
- S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0.
- λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0, and (L5): (1 − q)(q − w)Q(q)D(y) = (1 − y)²Q(y)D(q) have rank ≤ 2. FA decides.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-i): 12 ∈ T proved, 12 ∉ T on FB. (F2-ii): (R-I) with 12 ∉ T on (E0) to (E2) (FD or FE; same variety as FB). (F2-iii): untouched |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim issued here; final in the last two sessions |
| 9 (W) | W1, W2 written; row 8 at 161, rows 21 and 22 at 162 and 163, the H results (157 to 160) at 164 |

**Plan for the remaining sessions (about 20).** 161 to 164: write-up as above. 165 onward: the T-side of (R-I), a hand decision of (E0) to (E2), or a referee pass over 153 to 160. The final synthesis comes as soon as "What to send now" shows three or fewer sessions left.

**Where session 161 starts.**
1. If outputs of EX to FE are given, read them first. FB, FD and FE must agree on the real solutions of (E0) to (E2).
2. Referee 160.1 (the four sums M_k) and 160.2 (b), (c).
3. Write the part on row 8, from Appendix 3 A and Theorem 153A.

```json
{"session": 160,
 "item": "R+H+G: referee of 159; (F2-ii) leaf (R-I) with 12 not in T; interim synthesis",
 "verdict": "rows 2/3, citation (F2-ii), leaf (R-I) (M = 2, m = 2, Z' empty, T = S, four tau-values at each tau-node), 12 not in T. Session 159 refereed: 159A, 159.1 and the derivations of (E0)-(E4) stand, all constants re-derived. ERROR in the count of 159B: (E3) and (E4) are not independent. Proposition 160.1 (hand proof, six-node rule only): on (E0)+(E1), y_1 Pi'(y_1) Gamma_7 = y_2 Pi'(y_2) Gamma_6 = Xi, where Gamma_7 = 0 is (E2), Gamma_6 = 0 is (E4), Xi = 0 is (E3) (unless D(y_1) = D(y_2) = 0); so the U-side system is (E0),(E1),(E2), five equations in four unknowns, overdetermined by one, and it is the frame-A system of 157B with Q = W: FB and FD test the same variety and must agree; FD's certificates through (E3),(E4) are vacuous (a survivor of (E0)-(E2) is printed as CANDIDATE, i.e. a U-side survivor). Proposition 160.2 (hand proof): the stage pattern is forced: off-T stages are 6 and 7, T = {2,3,4,5,8,9,10,11} with two stages of each tau-node in 2..5 and two in 8..11, stages 10 and 11 at different tau-nodes, a_{l6} = rho_X a_{l7} != 0 on the upper pairs, gamma not in {2 delta, delta/2} (tools: (b*tau_X)A lies in b*D_4 so vanishes on U; Fact F at column j_1, re-proved in two lines). Interim synthesis G issued (short form). Script FE: (E0)+(E1) is a finite set (three equations linear in y_1), exact resultant certificate for (E2) on it, identities of 160.1 checked at every solution; not run. Row 22 leaf (I5), t = 8: unchanged, FA or EY unrun; (F2-i) 12 not in T: FB unrun. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 159",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers; exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160 (short form); final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T proved (157A), 12 not in T reduced (157B, FB unrun). (F2-ii) M = 2, m = 2: structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty (159A); (R-I) with 12 not in T: pattern forced (160.2), U-side system is (E0),(E1),(E2) only (160.1), same variety as frame A with Q = W; FD, FE, FB unrun. (F2-iii) (E1): still cited, not defined in visible text. Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153)",
  "W": "in progress: W1 (149), W2 (150) written; row 8 at 161, rows 21/22 at 162-163, H results at 164"},
 "next": "W (row 8) and R for session 160, unless script outputs are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 159A [CHECKED].**
- τ_δ = (c − γ)∘τ/(δ − γ) ∈ D_3, so b∘τ_δ ∈ N_5, and it is nonzero at stage 12.
- The three rows of 42B vanish at stage 12 and span dimension ≥ 2, so n_5 ≥ 3.
- 8E gives n_5 = 6 − dim D_5 + π_5 with dim D_5 ≥ dim 𝒟 = 4, so dim D_5 = 4 and π_5 = 1.
- At node 1 the relation c∘D(c) ∈ 𝒟 reads b_δt² + a_δt − 1/126 = 0 at four values of t. ✗

**The frame cited from 158's 3.6 [CHECKED, re-derived].**
- 𝒩 = b∘D_4, because b∘D_4 has dimension 3 and vanishes at stage 12.
- On S_X: b_jt_j = κ_X/Π_X′(t_j), Σb_jt_j⁴ = κ_X, and b·τ⁴ = 0 gives κ_γ = −κ_δ.
- Δ_2 = b∘(ατ_γ + βτ_δ + ωτ²). The test τ_γ² gives ωκ_γ = 0; the test τ³ gives (α − β)κ_γ = 0.
- n_5 = 2: n_5 = 3 would need c∘D(c) ∈ 𝒟, which fails at stage 12 ∉ T.

**Lemma 159.1 [CHECKED]**, parts (a) to (d).
- (a): p = k·tD, and stage 12 gives k = 0.
- (c): Δ_3 − (1 + x)Δ_2 at a stage of S_X that sees only nodes x and 1 above it equals b_i(1 − x)³/6, and it equals a constant times b_iτ_i.
- (d): this is 139.1 with Δ_1 = 0.

**Theorem 159B.**
- **[CHECKED]** each derivation. The sign chain of (E4) is right: −I(y_1)Z(y_1)/y_1 = I(y_2)H(y_2)/(1 − y_2).
- **[CHECKED]** E2 − E1 = e_1·Dn − Nn. On the branch Dn = 0: y_1 = 1/4, y_2 = 3/4, s = 2, e_2 = 7/48. The constant term of (E0) already fails there (7/256 against 1/42), before (E1) is used.
- **[ERROR] The count.** "Four further equations" is wrong: (E3) and (E4) follow from (E0), (E1), (E2) (Proposition 160.1). This is the phenomenon of 153C again, and of Appendix 4, section 6: a U-column equation repeats what the U-rows give. 159B stays true as a list of necessary conditions, and FD's decision stays valid (see the STATE).
- **[gap, filled]** (E3) in the case D(y_1) = D(y_2) = 0 (see the STATE).

**Hand numbers [CHECKED at λ = 0]:** (E1) with e_1 = 0.8630, e_2 = 0.1011 gives y_2 = 0.9342.

## 3. Work

### 3.1 Proposition 160.1 (the U-side of (R-I) has three equations, not five) [PROOF]

**Setting.** Let 0, γ, δ, y_2, y_1, 1 be distinct numbers with (E0) and (E1). The proof uses no tableau.
- Π = W·(t − y_1)(t − y_2); ψ = W·(t − 1); Ψ(x) = ∫_x^1 ψ = −H(x).
- By (E0) the interpolatory rule on the six nodes is exact on P_8. Write β_x for its weights, with b_6 = β_{y_2} and b_7 = β_{y_1}.
- Row 6: let g_γ, g_δ solve g_γγ^k + g_δδ^k = y_2^{k+1}/(k + 1) for k = 1, 2, 3. The system is solvable exactly when (E1) holds.
- Row 7: let g′_γ, g′_δ, a solve g′_γγ^k + g′_δδ^k + a·y_2^k = y_1^{k+1}/(k + 1) for k = 1, 2, 3.
- Write m_k(6), m_k(7) for the left sides, for all k.

Combining k = 1, 2, 3 with the coefficients of tW gives a·y_2W(y_2) = Z(y_1). Combining k = 2, 3, 4 with those of t²W gives
- m_4(6) = y_2⁵/5 + ν_6 with ν_6 = −Z_1(y_2);
- m_4(7) = y_1⁵/5 + ν_7 with ν_7 = y_2Z(y_1) − Z_1(y_1).

Define
- Γ_7 = −b_7Ψ(y_1) = b_7H(y_1);
- Γ_6 = b_7aψ(y_1) − b_6Ψ(y_2);
- Γ_X = b_6ψ(y_2)g_X + b_7ψ(y_1)g′_X − β_xΨ(x) for X = γ, δ at node x;
- Ξ = b_6ψ(y_2)ν_6 + b_7ψ(y_1)ν_7.

**Statement.**
- (a) Γ_x = Ξ/(x·Π′(x)) for each of the four nodes x = γ, δ, y_2, y_1. In particular y_1Π′(y_1)Γ_7 = y_2Π′(y_2)Γ_6 = Ξ.
- (b) (E2) ⟺ Γ_7 = 0; (E4) ⟺ Γ_6 = 0; and if (D(y_1), D(y_2)) ≠ (0, 0), (E3) ⟺ Ξ = 0.
- (c) Hence, on (E0)+(E1), the equations (E2) and (E4) are equivalent, and each is equivalent to (E3) off D(y_1) = D(y_2) = 0.

**Proof.**

*(a)* Put M_k = γ^kΓ_γ + δ^kΓ_δ + y_2^kΓ_6 + y_1^kΓ_7 for k = 1, …, 4. Collecting terms,

M_k = b_6ψ(y_2)m_k(6) + b_7ψ(y_1)m_k(7) − Σ_x β_xx^kΨ(x).

- The last sum may run over all six nodes, since k ≥ 1 and Ψ(1) = 0. The polynomial t^kΨ has degree k + 4 ≤ 8, so the sum is ∫t^kΨ = ∫t^{k+1}ψ/(k + 1) by parts.
- For k ≤ 3, m_k = c^{k+1}/(k + 1). Since ψ vanishes at γ, δ, 1, the first two terms are Σ_x β_xψ(x)x^{k+1}/(k + 1) = ∫ψt^{k+1}/(k + 1), of degree ≤ 7. So M_1 = M_2 = M_3 = 0.
- For k = 4 the same computation leaves M_4 = Ξ.
- Lagrange: Σ_x x^{k−1}·(xΓ_x) = 0 for k − 1 = 0, 1, 2 and = Ξ for k − 1 = 3. The unique solution is xΓ_x = Ξ/Π′(x).

*(b)*
- Γ_7 = b_7H(y_1), with b_7 ≠ 0 and y_1 ≠ 1. This is (E2).
- Γ_6 = b_6H(y_2) − b_7a·W(y_1)(1 − y_1). This is the equation from which 159B derived (E4).
- ψ·tD has degree 8 and tD ⊥ P_3, so b_6ψ(y_2)·y_2D(y_2) + b_7ψ(y_1)·y_1D(y_1) = 0. The vector (b_6ψ(y_2), b_7ψ(y_1)) has nonzero entries and is orthogonal to (y_2D(y_2), y_1D(y_1)). If the latter is nonzero, Ξ = 0 holds exactly when (ν_6, ν_7) is parallel to it, and that determinant is (E3). ∎

**Consequences.**
- The U-side of (R-I) is (E0), (E1), (E2). After (E1) removes e_2, the three coefficient equations of (E0) are linear in y_1 (Script FE, A2). So (E0)+(E1) is a finite set, and (E2) is one test on it.
- Frame A (157B) has the system (E0), (i), (ii) with Q for W. So (R-I) on the U-side is frame A restricted to quadratics Q with two real roots that are nodes. A certificate from FB for all Q closes (R-I); a real solution found by FD or FE must also appear in FB.
- Nothing U-side remains to add: Ĝ_γ = Ĝ_δ = 0 (the folded T-columns) are parts of the same identity.

### 3.2 Proposition 160.2 (the stage pattern of (R-I), 12 ∉ T) [PROOF, given 159.1 and the m = 2 frame]

**(a)** For j ∈ {j_2, j_1} and X ∈ {γ, δ}: Σ_{l∈S_X, l>j} b_lτ_la_{lj} = 0.

*Proof.* b∘τ_X ∈ N_5, so (b∘τ_X)A ∈ N_4. It vanishes at stage 12, so it lies in 𝒩 = b∘D_4, which is supported on T. ∎

**(b)** s_X := Σ_{l∈S_X, l>j_1} b_la_{l,j_1} ≠ 0 for both X.

*Proof.* By 159.1(d), on cubics: s_γ·ev_γ + s_δ·ev_δ + b_12a_{12,j_1}·ev_1 = b_{j_1}·I_{y_1}. If s_γ = 0, then I_{y_1} ∈ span(ev_δ, ev_1). That is impossible, directly:
- test with (t − 1)(t − δ)(t − a) for every a; put L = 1 − y_1 and ξ = 1 − δ;
- the two conditions are L³/3 − ξL²/2 = 0 and L⁴/4 − ξL³/3 = 0;
- the first gives ξ = 2L/3, and then the second is L⁴/36 = 0. ✗ (This is the part of Fact F that is used.) ∎

**(c)** j_2 = 6, j_1 = 7, and each S_X has exactly two stages in {8, …, 11} and two in {2, …, 5}.

*Proof.* If only one stage l of S_X lay above j_1, (b) would give b_la_{l,j_1} ≠ 0 and (a) would give b_lτ_la_{l,j_1} = 0. So at least four T-stages lie above j_1, and j_1 ≤ 7. Stages 2 to 5 lie in T, so j_2 ≥ 6. ∎

With 159.1(c): stages 10 and 11 are at different T-nodes. The order of (8, 9, 10, 11) is (X′, X, X′, X) or (X, X′, X′, X), where X is the class of stage 11.

**(d)** Let {l_1, l_2} = S_X ∩ {8, …, 11}. By (a) at columns 6 and 7, both vectors (b_{l_1}a_{l_1j}, b_{l_2}a_{l_2j}) are orthogonal to (τ_{l_1}, τ_{l_2}). By (b) the one for j = 7 is nonzero, hence has both entries nonzero. So a_{l6} = ρ_Xa_{l7} for l = l_1, l_2.

**(e)** γ ∉ {2δ, δ/2}.

*Proof.* v = c∘W(c) vanishes on stages 1 to 5, so Av vanishes on stages 2 to 5. Av − Z(c) ∈ D_4, say ζ_γτ_γ + ζ_δτ_δ + ζ′τ². On the couple {j, j′} of S_X below 6: Z(x) + ζ_Xt + ζ′t² = 0 at two distinct values of t.
- If ζ′ = 0, then Z(γ) = Z(δ) = 0. With Z(γ) = γ³(2δ − γ)/12 and Z(δ) = δ³(2γ − δ)/12, this forces γ = δ = 0. ✗
- So ζ′ ≠ 0 and Z(x) = ζ′τ_jτ_{j′} ≠ 0. ∎

**Consistency check [CHECKED].** For l ∈ S_X above 7, (Av)_l = a_{l7}(ρ_Xy_2W(y_2) + y_1W(y_1)) = ζ′(τ_l − τ_j)(τ_l − τ_{j′}). The ratio of the two values that (d) predicts agrees with b_jτ_j = κ_X/Π_X′(τ_j) identically. So the frame is coherent at this level, and no contradiction comes from it.

**What I did not do.** I did not close (R-I) by hand. The T-side still has constraints that were not used: one each from Δ_4, from (b∘τ_X)A at stages 8 to 10, and from the rows of stages 8 to 11.

### 3.3 Interim synthesis G (short form): the master table under D(1) after session 160

| Status | Rows and leaves | Rests on |
|---|---|---|
| Empty: proof | 1, 4, 6, 10, 20b; row 2 for 3 ≤ M ≤ 7 and for M = 2, m ≥ 3 off (E1); M ≥ 8 with 12 ∈ T; M = 2, m = 2 outside Fang's structure except (R-I); (R-I) with 12 ∈ T; row 22 (I5) with t ≤ 7 and t = 9 | 146A, 146B; 157A; 158A, 158B; 159A; 155A, 154C |
| Empty: exact last step | 5, 9, 11, 12, 19, 20a; row 8; row 21 | row 8: 71.2, 71A, 72A, 72B, BW, with (X3e) void by 153A (= 49A, on 42.1, 42B, 8E, 152.1). Row 21: EK F3, EL D1 to D3 and E2, EU C3, on 23C, 136.1, 137.1, 138A, 139A |
| Empty: numbers | 7, 13, 14, 15, 16, 18. Row 17: exactness not stated. Row 22 (I5), t = 8 | (I5), t = 8: 154B, 156A; exact step FA or EY unrun |
| Reduced to an unrun finite test | (F2-i) frame A (M = 8, 12 ∉ T); (F2-ii) leaf (R-I), 12 ∉ T | 157.3, 157B, FB; 158A, 159.1, 159B, 160.1, 160.2, FD or FE. One variety (160.1) |
| Cited | Butcher's bound; Fang's Theorem 2 for (E1) (M = 2, m ≥ 3) | (E1) is not defined in visible text |
| Candidate | none | |
| Outside | row 23, c_12 ≠ 1 | |

**Chains of the rows that changed since session 147.**
- Row 8: 49.1 = W2.5, then 153A, then 71.2, 71A, 72A, 72B (BW). Sessions 151 and 152 are a second, partial route.
- Row 21: 22A to 23D, 136.1 to 139A, 148A; EK, EL, EU.
- Row 22: 20.1, 20B, 136.1 to 139.3, leaving (I5); 140A with 153C (the U-side is Det_B = 0 alone); 154B, 154C; 155.1, 155A (EZ); 156.1, 156.2, 156A (FA).
- Rows 2 and 3: 146A, 146B; 157.1, 157A, 157.3, 157B (FB); 158.1 to 158.3, 158A, 158B (FC); 159A, 159.1, 159B (FD); 160.1, 160.2 (FE).

**What a complete proof under D(1) still needs.**
1. The outputs of FA or EY (row 22), of FB (frame A), and of FD or FE ((R-I)). EX, EZ and FC check algebra only.
2. If FB, FD or FE leaves a real admissible point: T-side work on that leaf (for (R-I), from 160.2).
3. (E1): its definition, from session 146, then a proof or the citation.
4. Exact certificates for the endings on numbers (rows 7, 13 to 16, 18), with the device 142.1 (EP); row 17's exactness.
5. A reading of everything after session 59 by a second reader.

## 4. Computations to run

**Script FE.**

*Purpose.*
- A1 to A3: (E0) in coefficient form; after (E1) its three equations are linear in y_1; the closed form of (E2).
- B1: independence (nonzero minors and resultants).
- C1: the identities of 160.1 at every solution of (E0)+(E1), real or complex, at 60 digits. F7 is (a) at y_1, F6 is (a) at y_2, F3 is the orthogonality used in (b).
- C2: the decision. For each irreducible factor h of the gcd, an exact test says whether (E2) can hold at any root of h. At real roots it prints the solution, its admissibility and the value of (E2).

*Confirming outcome.* ALL PASS. Then (R-I) with 12 ∉ T is empty, given 159B. The verdict line says whether the exclusion is exact or on numbers. FD must then also print no CANDIDATE.

*Refuting outcomes.*
- FAIL C1: Proposition 160.1 is wrong, and the count of 159B stands instead.
- FAIL C2 with "U-SIDE SURVIVOR": an admissible real point satisfies (E0), (E1), (E2), hence (E3), (E4). It is not a method. The T-side of 160.2 is then the next step, and FB must show the same point.

*Not tested.* The hand arguments of 159.1, 159B and 160.2, the cited m = 2 frame, and 13A.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 60
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, e1, e2, y1, y2 = sp.symbols('t x e1 e2 y1 y2')
D = lambda a: a**4 - R(20, 9)*a**3 + R(5, 3)*a**2 - R(10, 21)*a + R(5, 126)
W = t**2 - e1*t + e2
I01 = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))
Z = sp.integrate(sp.expand(t*W), (t, 0, x)); Z1 = sp.integrate(sp.expand(t**2*W), (t, 0, x))
H = sp.integrate(sp.expand((1 - t)*W), (t, x, 1))
Nq = t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42); Cq = t**3 - R(3, 2)*t**2 + R(9, 14)*t - R(1, 14)
# ---------- Part A: (E0)+(E1) as three equations linear in y1 ----------
dq = sp.Poly(sp.expand(W*(t - y1)*(t - y2) - Nq + (e1 + y1 + y2)*Cq), t)
rep("A1 W(t-y1)(t-y2) - (N - sC) with s = e1+y1+y2 has degree <= 2 in t", dq.degree() <= 2)
cf = [dq.coeff_monomial(t**k) for k in (2, 1, 0)]
eps = (4*e1*y2 - 3*y2**2)/6
lin = [sp.Poly(sp.expand(c.subs(e2, eps)), y1) for c in cf]
rep("A2 with e2 from (E1), the three equations of (E0) are linear in y1", all(p.degree() <= 1 for p in lin))
AP = [sp.Poly(p.coeff_monomial(y1), e1, y2) for p in lin]; BP = [sp.Poly(p.coeff_monomial(1), e1, y2) for p in lin]
E2 = 1 + 2*y1 + 3*y1**2 - 2*e1 - 4*e1*y1 + 6*e2
rep("A3 H(y1) = (1-y1)^2 E2/12", sp.expand(H.subs(x, y1) - (1 - y1)**2*E2/12) == 0)
A0, B0 = AP[0].as_expr(), BP[0].as_expr()
Q = [sp.Poly(sp.expand(AP[i].as_expr()*BP[j].as_expr() - AP[j].as_expr()*BP[i].as_expr()), e1, y2)
     for i, j in ((0, 1), (0, 2), (1, 2))]
T2 = sp.Poly(sp.expand(A0**2*(1 - 2*e1 + 6*eps) - (2 - 4*e1)*A0*B0 + 3*B0**2), e1, y2)   # A0^2 * E2 at y1 = -B0/A0
QQy = lambda P: sp.Poly(P, y2, domain='QQ')
r01 = QQy(sp.resultant(Q[0].as_expr(), Q[1].as_expr(), e1)); r02 = QQy(sp.resultant(Q[0].as_expr(), Q[2].as_expr(), e1))
rT = QQy(sp.resultant(Q[0].as_expr(), T2.as_expr(), e1))
rep("B1 independence: the three minors and both resultants are nonzero polynomials",
    all(not q.is_zero for q in Q) and (not r01.is_zero) and (not r02.is_zero),
    "degrees in y2: %s, %s; Res(Q0,T2) zero: %s" % (r01.degree(), r02.degree(), rT.is_zero))
g = sp.gcd(r01, r02)
# ---------- numerical tools ----------
tiny = mp.mpf(10)**(-30)
def ev(P, a, v):
    tot = mp.mpc(0); sc = mp.mpf(0)
    for (i, j), c in P.terms():
        q = sp.Rational(c); term = mp.mpf(q.p)/q.q*a**i*v**j; tot += term; sc += abs(term)
    return tot, sc
def fibre(v):          # common zeros e1 of the three minors at y2 = v, with y1
    n = Q[0].degree(e1); cs = [mp.mpc(0)]*(n + 1)
    for (i, j), c in Q[0].terms():
        q = sp.Rational(c); cs[n - i] += mp.mpf(q.p)/q.q*v**j
    sc = max(abs(c) for c in cs)
    while len(cs) > 1 and abs(cs[0]) <= sc*mp.mpf(10)**(-45): cs = cs[1:]
    if len(cs) < 2 or sc == 0: return None
    try: rts = mp.polyroots(cs, maxsteps=3000, extraprec=600)
    except Exception: return None
    out = []
    for a in rts:
        if any(abs(ev(P, a, v)[0]) > tiny*ev(P, a, v)[1] for P in Q): continue
        Av = [ev(P, a, v) for P in AP]; Bv = [ev(P, a, v) for P in BP]
        k = max(range(3), key=lambda i: abs(Av[i][0]))
        if abs(Av[k][0]) <= mp.mpf(10)**(-25)*(Av[k][1] + 1):
            if all(abs(Bv[i][0]) <= mp.mpf(10)**(-25)*(Bv[i][1] + 1) for i in range(3)): out.append((a, None))
            continue                                   # otherwise y1 = infinity: not a solution
        out.append((a, -Bv[k][0]/Av[k][0]))
    return out
Iy1 = I01(t*(t - 1)*W*(t - y2)); Iy2 = I01(t*(t - 1)*W*(t - y1))
nu6 = -Z1.subs(x, y2); nu7 = y2*Z.subs(x, y1) - Z1.subs(x, y1)
Xi = -Iy2*nu6*y1 + Iy1*nu7*y2                           # Xi times y1 y2 (y1 - y2)
ex = [Iy1*H.subs(x, y1)*y1*y2*(y1 - y2), (y1 - 1)*Xi,
      (Iy2*H.subs(x, y2)*y1 - Iy1*Z.subs(x, y1)*(y2 - 1))*y2*(y1 - y2), (y2 - 1)*Xi,
      Iy2*D(y2), Iy1*D(y1), E2] + cf
fn = sp.lambdify((e1, e2, y1, y2), ex, 'mpmath')
# ---------- Part C: identities of 160.1 and the decision ----------
cand = []; numb = []; exact = 0; bad = False; ntest = 0; nsol = 0; worst = mp.mpf(0)
print("gcd of the two resultants: degree %s" % g.degree(), flush=True)
for h, mult in g.factor_list()[1]:
    if h.degree() < 1: continue
    dvd = rT.rem(h).is_zero
    hc = [mp.mpf(sp.Rational(c).p)/sp.Rational(c).q for c in h.all_coeffs()]
    try: vs = mp.polyroots(hc, maxsteps=5000, extraprec=1500)
    except Exception as exn: vs = []; bad = True; print("  roots not found for a factor of degree %d: %s" % (h.degree(), exn), flush=True)
    nre = len([v for v in vs if abs(mp.im(v)) <= mp.mpf(10)**(-40)*(1 + abs(v))])
    if vs and nre != h.count_roots(): bad = True; print("  real-root count mismatch: %d against %d" % (nre, h.count_roots()), flush=True)
    print("factor of degree %d (multiplicity %d): %d real roots; h divides Res(Q0, A0^2 E2): %s" % (h.degree(), mult, nre, dvd), flush=True)
    for v in vs:
        isre = abs(mp.im(v)) <= mp.mpf(10)**(-40)*(1 + abs(v))
        if isre: v = mp.re(v)
        fb = fibre(v)
        if fb is None:
            if isre: bad = True; print("  y2 = %s: fibre not resolved" % mp.nstr(v, 15), flush=True)
            continue
        for a, yy in fb:
            rl = isre and abs(mp.im(a)) <= tiny*(1 + abs(a))
            if yy is None:
                if rl: bad = True; print("  y2 = %s, e1 = %s: y1 not determined" % (mp.nstr(v, 15), mp.nstr(a, 15)), flush=True)
                continue
            vals = fn(a, (4*a*v - 3*v**2)/6, yy, v)
            if max(abs(vals[k]) for k in (7, 8, 9)) > tiny: continue
            nsol += 1
            for p_, q_ in ((0, 1), (2, 3), (4, 5)):
                worst = max(worst, abs(vals[p_] - vals[q_])/(abs(vals[p_]) + abs(vals[q_]) + mp.mpf(10)**(-25))); ntest += 1
            if not (rl and abs(mp.im(yy)) <= tiny*(1 + abs(yy))): continue
            a = mp.re(a); yy = mp.re(yy); f2 = (4*a*v - 3*v**2)/6; disc = a*a - 4*f2; E2v = mp.re(vals[6]); good = False
            if disc > mp.mpf(10)**(-20):
                ga, de = (a - mp.sqrt(disc))/2, (a + mp.sqrt(disc))/2; nodes = [mp.mpf(0), ga, de, v, yy, mp.mpf(1)]
                good = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) > mp.mpf(10)**(-12)
            print("  real solution of (E0)+(E1): y2 = %s, y1 = %s, e1 = %s, e2 = %s, s = %s, disc(W) = %s, admissible: %s, (E2) = %s"
                  % (mp.nstr(v, 20), mp.nstr(yy, 20), mp.nstr(a, 20), mp.nstr(f2, 20), mp.nstr(a + yy + v, 15), mp.nstr(disc, 8), good, mp.nstr(E2v, 40)), flush=True)
            if good:
                if abs(E2v) < mp.mpf(10)**(-25): cand.append(mp.nstr(v, 15))
                elif dvd: numb.append(mp.nstr(v, 15))
                else: exact += 1
rep("C1 identities of 160.1 (F7, F6, F3) at every solution of (E0)+(E1), real or complex", ntest > 0 and worst < mp.mpf(10)**(-35),
    "%d tests on %d solutions, worst relative error %s" % (ntest, nsol, mp.nstr(worst, 3)))
for p in cand: print("U-SIDE SURVIVOR: admissible real point at y2 = %s satisfies (E0), (E1), (E2)" % p, flush=True)
decided = ok[3] and not bad
rep("C2 decision: no admissible real solution of (E0)+(E1) satisfies (E2)", decided and not cand,
    "admissible real solutions: %d excluded exactly, %d on numbers, %d survivors; unresolved: %s" % (exact, len(numb), len(cand), bad))
if decided and not cand:
    if not numb: print("VERDICT: (R-I) with 12 not in T is EMPTY given 159B. EXACT: gcd, and the resultant test for (E2) at every root of each factor that carries an admissible real point. On 60-digit numbers: which points are real and admissible.")
    else: print("VERDICT: EMPTY ON NUMBERS given 159B: at %d admissible point(s) (E2) fails only by its 60-digit value." % len(numb))
else: print("VERDICT: NOT DECIDED, or a U-SIDE SURVIVOR (by 160.1 it also satisfies (E3), (E4); it is not a method; the T-side of 160.2 is needed).")
print("NOT tested: the hand arguments of 159.1, 159B, 160.2, the cited m = 2 frame and 13A.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EX (153), EY (154), EZ (155), FA (156), FB (157), FC (158) and FD (159)** stay as proposed and are not re-issued. By 160.1, FD's lines "divides Res(R0,R3)" and "divides Res(R0,R4)" should print True on every factor that carries a common solution of (E0) to (E2). That is the expected behaviour, not a certificate.


---

<!-- session 161, 2026-12-27 23:24, 10 min -->

## 1. STATE

**Inputs.** No output of Scripts EX, EY, EZ, FA, FB, FC, FD or FE was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except:
- row 22, leaf (I5), piece t = 8: reduced to the finite test of 156A and empty on numbers; exact step FA or EY unrun;
- (F2-i), frame A (M = 8, 12 ∉ T): reduced to Script FB (unrun);
- (F2-ii), leaf (R-I) with 12 ∉ T: reduced to (E0), (E1), (E2) (160.1); FD or FE unrun.

**What this session changed.**
- **Session 160 refereed, stands** (section 2): 160.1 (a) to (c) and 160.2 (a) to (e) re-derived with all constants.
- **Remark 161.0 [PROOF].** In (R-I) with 12 ∉ T, and in frame A, D(y_1)·D(y_2) ≠ 0. So the exceptional clause of 160.1(b) is void, and (E3) ⟺ (E2) ⟺ (E4) on (E0)+(E1) with no exception.
- **Theorem 161A [PROOF, given 13A, the flag, 20.1, 20.2, 42B, 8E, Fact N, and 69A′ as stated in 136's 3.0].** A 12-stage method of order ≥ 9 with D(1), M = 2 and m ≥ 3 has Fang's structure (P) in full:
  - S = {p, 12} ∪ {i′, i}: two cancelling pairs, the upper one at node 1 and containing stage 12;
  - z ∈ {2, 3};
  - the 8 − z weighted off-T stages have pairwise distinct nodes and carry a rule of degree 8.

  There is no residual. The one non-Fang configuration that survives the count (z = 2, six weighted off-T stages on five nodes) is empty.
- **Consequence for item H.** (F2-iii) is settled by proof. Whatever (E1) denoted inside M = 2, m ≥ 3 is covered, because 161A has no exception. I conjecture (E1) was the five-node case of Step 5; I cannot check this, since 146B is not visible. Fang's Theorem 2 is now cited nowhere under D(1). What stands in its place is 146A, 157A, 158A, 159A, 161A and the two unrun tests FB and FD/FE.
- **Change of plan, with reason.** Session 160 planned the write-up of row 8 for this session. The agenda puts item 6 (H) before item 9 (W), and the last cited item turned out to be reachable from visible text, so I did that first. The row-8 part moves to session 162.
- **Script FF [NEEDS COMPUTATION]** checks the exact identities of 161A and 161.0.

**Leaf (R-I), 12 ∉ T, to carry** (M = 2, m = 2; T on nodes γ ≠ δ).
- Z′ = ∅; T = S = {2, 3, 4, 5, 8, 9, 10, 11}; U = {1, 6, 7, 12} on nodes 0, y_2, y_1, 1; six distinct node values.
- 𝒩 = b∘D_4; Δ_2 = α·b∘τ; N_5 = b∘τ∘P_1(c); E_5 = P_5(c) ⊕ 𝒟.
- Each of S_γ, S_δ has two stages in {2, …, 5} and two in {8, …, 11}; stages 10 and 11 lie in different classes.
- a_{l6} = ρ_X·a_{l7} with a_{l7} ≠ 0 on the upper pairs; γ ∉ {2δ, δ/2}.
- W = t² − e_1t + e_2 = (t − γ)(t − δ).
- (E0) W·(t − y_1)(t − y_2) = N − sC, with s = e_1 + y_1 + y_2, N = D + (20/9)C, C = (t − 1/2)(t² − t + 1/7).
- (E1) 3y_2² − 4e_1y_2 + 6e_2 = 0.
- (E2) 1 + 2y_1 + 3y_1² − 2e_1 − 4e_1y_1 + 6e_2 = 0.
- (E3) and (E4) follow from these (160.1, 161.0).
- D(y_1)·D(y_2) ≠ 0.

**Frame A (M = 8, 12 ∉ T), to carry.** Z′ = ∅; T = S on eight nodes; U = {1, e, e′, 12} on 0, x, y, 1; Q·(t − x)(t − y) = N − sC; (i) ∫_0^x tQ = 0; (ii) may be replaced by ∫_y^1 (1 − t)Q = 0 (160.1). (R-I) on the U-side is frame A with Q = W.

**Frame of (I5), t = 8, to carry.**
- T = {2, 3, 4, r, 8, 11}; U = {1, u_1, 7, 9, 10, 12} on 0, p, q, w, y, 1; y = (1 + w)/2.
- S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0.
- λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): the five forms (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0, and (L5): (1 − q)(q − w)Q(q)D(y) = (1 − y)²Q(y)D(q), have rank ≤ 2. FA decides.

**Master table, short form (changes since session 160 only).**
- Row 2 and row 3, M = 2 with m ≥ 3: structure (P) by proof (161A). Then sessions 15 to 21 apply as before.
- Cited: Butcher's bound only. Fang's Theorem 2: replaced, subject to FB and FD/FE.
- Everything else as in 160's section 3.3.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-i): 12 ∈ T proved, 12 ∉ T on FB. (F2-ii): (R-I) with 12 ∉ T on (E0) to (E2). (F2-iii): settled (161A) |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in session 160; final in the last two sessions |
| 9 (W) | W1, W2 written; row 8 at 162; rows 21 and 22 at 163 and 164; the H results (157 to 161) at 165 |

**Where session 162 starts.**
1. If outputs of EX to FF are given, read them first. FB, FD and FE must agree on the real solutions of (E0) to (E2).
2. Referee 161A line by line. The steps to press hardest: Step 2 (the rank of V), Step 6 (N_5 inside the coincidence rows) and Step 7 (rows of U).
3. Write the part on row 8, from Appendix 3 A and Theorem 153A.

```json
{"session": 161,
 "item": "R+H: referee of 160; (F2-iii), M = 2 with m >= 3 under D(1)",
 "verdict": "rows 2/3, citation (F2-iii) (M = 2, m >= 3 under D(1)): SETTLED BY HAND PROOF from visible text. Theorem 161A (given 13A, the flag, 20.1, 20.2, 42B, 8E, Fact N, and 69A' as stated in 136's 3.0): such a method has Fang's structure (P) in full, with no residual: S is two cancelling pairs {p,12} at node 1 and {i',i} at gamma != 1 (rank >= 2 of the column matrix V on the weighted off-T stages leaves room for one zero-sum row only), z in {2,3} (count, four T-nodes), and the 8-z weighted off-T stages have distinct nodes. The only non-Fang configuration left by the count, z = 2 with six off-T stages on five nodes, is EMPTY: the five nodes are 0 and the roots of D (Radau), N_5 is the span of three coincidence rows (20.1(c) + 42B), so D_5 = tau*P_3(c) lives on T and every off-T row has order 5 on vectors vanishing on T; the first off-T stage at a nonzero node x_1 forces Q = kappa p_2 and the next new node is 3x_1/4, but no two roots of D are in ratio 3:4 (Fact N). (E1) is not defined in visible text; 161A has no exception, so it is covered. Fang's Theorem 2 is now cited nowhere under D(1), subject to the unrun tests FB (frame A) and FD/FE ((R-I), 12 not in T). Session 160 refereed, stands (160.1 a-c, 160.2 a-e re-derived); Remark 161.0: D(y_1)D(y_2) != 0 in (R-I) and frame A, so the exceptional clause of 160.1(b) is void. Script FF checks the identities of 161A and 161.0 exactly; not run. Row 22 leaf (I5), t = 8: unchanged, FA or EY unrun. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 160",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers; exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160 (short form); final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T proved (157A), 12 not in T reduced (157B, FB unrun). (F2-ii) M = 2, m = 2: structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty (159A); (R-I) with 12 not in T on (E0),(E1),(E2) (160.1, 161.0; FD, FE, FB unrun). (F2-iii) M = 2, m >= 3: settled by proof (161A). Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153)",
  "W": "in progress: W1 (149), W2 (150) written; row 8 at 162, rows 21/22 at 163-164, H results at 165"},
 "next": "R (referee 161A) and W (row 8), unless script outputs are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 160.1 [CHECKED].**
- *The pencil.* D̃ = D(1 − t) = t⁴ − (16/9)t³ + t² − (4/21)t + 1/126, so D − D̃ = −(4/9)C and N = D + (20/9)C. A monic quartic orthogonal to P_2 for the weight t(1 − t) is N − sC, with s the sum of its roots. This is (E0).
- *Rows 6 and 7.* Combining k = 1, 2, 3 with the coefficients of tW gives Z(y_2) = 0 and a·y_2W(y_2) = Z(y_1). Combining k = 2, 3, 4 with those of t²W gives m_4(6) = y_2⁵/5 − Z_1(y_2) and m_4(7) = y_1⁵/5 + y_2Z(y_1) − Z_1(y_1).
- *The sums M_k.* M_k = b_6ψ(y_2)m_k(6) + b_7ψ(y_1)m_k(7) − Σ_x β_xx^kΨ(x).
  - The last sum is ∫t^kΨ = ∫t^{k+1}ψ/(k + 1), with degree k + 4 ≤ 8, since Ψ(1) = 0 and Ψ′ = −ψ.
  - The first two terms are the rule applied to ψt^{k+1}/(k + 1) for k ≤ 3, because ψ vanishes at γ, δ, 1.
  - So M_1 = M_2 = M_3 = 0 and M_4 = Ξ. The Lagrange step gives xΓ_x = Ξ/Π′(x).
- *(b).* H(y) = (1 − y)²·(1 + 2y + 3y² − 2e_1 − 4e_1y + 6e_2)/12, by the substitution u = 1 − t. The orthogonality (b_6ψ(y_2), b_7ψ(y_1)) ⊥ (y_2D(y_2), y_1D(y_1)) is the rule on ψ·tD, of degree 8.
- *That the Γ_x must vanish.* Γ_6, Γ_7 are U-columns of a row of 𝒩 = b∘D_4. Γ_γ, Γ_δ are class sums of such a row, which vanish because b·(τ_X∘w) = 0 for w ∈ D_4.

**Proposition 160.2 [CHECKED]**, parts (a) to (e).
- (b): with L = 1 − y_1 and ξ = 1 − δ, the two test integrals are −ξL²/2 + L³/3 and ξL³/3 − L⁴/4. The first gives ξ = 2L/3; the second is then −L⁴/36 ≠ 0.
- (c): two stages of each S_X above j_1, and stage 12, give j_1 ≤ 7. Stages 2 to 5 lie in T, so j_2 ≥ 6.
- (e): Z(γ) = γ³(2δ − γ)/12.

**[filling]** The clause "unless D(y_1) = D(y_2) = 0" in 160.1(b) never applies (Remark 161.0).

**Script FE, read as text.** Its step A2 holds even before e_2 is eliminated: each coefficient of (E0) is linear in y_1. I found no error. I did not run it.

## 3. Work

### 3.1 Remark 161.0 [PROOF, given Fact N]

In (R-I) with 12 ∉ T, and likewise in frame A: D(y_1) ≠ 0 and D(y_2) ≠ 0.

*Proof.* By the orthogonality in 160.1(b), D(y_1) = 0 exactly when D(y_2) = 0. Suppose both vanish.
- Π = N − sC and D = N − (20/9)C, so (s − 20/9)·C(y_i) = 0.
- If C(y_i) = 0, then y_i is a common root of D and C. The roots of C are 1/2 and (1 ± √(3/7))/2 ≈ 0.1727, 0.8273. None lies in a root interval of Fact N.
- So s = 20/9 and Π = D. The rule applied to tD·g with g ∈ P_3 gives b_12·D(1)·g(1) = 0, because every other node is 0 or a root of D. So b_12 = 0, against Lemma 6. ∎

### 3.2 Theorem 161A (M = 2 with m ≥ 3 under D(1)) [PROOF, given the inputs named]

**Setting.** A 12-stage explicit method of order ≥ 9 with D(1), M = 2, m ≥ 3.
- T = supp τ; S is the set of weighted T-stages, on nodes γ_1 ≠ γ_2, with classes S_1, S_2.
- B is the set of weighted off-T stages (stage 1 included if b_1 ≠ 0); B′ = B ∖ {1}; B′_* is the set of stages of B′ with node ≠ 1.
- U is the set of off-T stages.
- u(x) = (x^{r−1} − 1)_{r=2,3,4} and G(x) = (G_r(x))_{r=2,3,4}.

**Inputs.**
- 13A: dim 𝒩 = 3.
- The flag and Lemma 20.1: D_4 = τ∘P_2(c); τ = Q(c) on T with deg Q ≤ 2; coincidence rows lie in N_4; part (c) on N_5.
- Lemma 20.2: det[u(x), G(x), G(y)] = ±(1 − x)⁴(y − x)²(1 − y)²/24. I re-derived it in the basis of its proof.
- 42B (a), (b) and 8E (a), (b), both refereed in session 153.
- 69A′, in the form stated in 136's 3.0: for m ≥ 3, T has at least four node values. Its proof is not visible to me.
- Fact N.

**Statement.**
- (a) S_1 = {p, 12} at node 1 with b_p = −b_12, and S_2 = {i′ < i} at a node γ ≠ 1 with b_{i′} = −b_i.
- (b) z ∈ {2, 3}, and |B| = 8 − z.
- (c) The stages of B have pairwise distinct nodes, and their weights carry a rule of degree 8.

**Proof.**

*Step 1 (zero sums).* τ and c∘τ lie in D_3, so b·τ = b·(c∘τ) = 0. With β_i = Σ_{S_i} b this reads Q(γ_1)β_1 + Q(γ_2)β_2 = 0 and γ_1Q(γ_1)β_1 + γ_2Q(γ_2)β_2 = 0. Since Q(γ_i) ≠ 0, β_1 = β_2 = 0.
- So |S_i| ≥ 2, and for h ∈ P_8: b·h(c) = Σ_B b_jh(c_j). The B-weights carry a rule of degree 8.
- B has at least five node values with nonzero class weight, so B′_* has at least three node values.
- The rows b∘τ and b∘(c∘τ) lie in b∘D_3 ⊂ N_5. So σ_i := b∘1_{S_i} ∈ N_5, and σ_iA ∈ N_4 vanishes at stage 12.

*Step 2 (the matrix V has rank ≥ 2).* For j ∈ B′_* the top identity reads Δ_r(j) = Σ_{l>j} b_lu_r(c_l)a_{lj} + b_jG_r(c_j). The stages of S_i contribute u_r(γ_i)·(σ_iA)(j), and node-1 stages contribute nothing. So the rows

V_r := Δ_r − u_r(γ_1)σ_1A − u_r(γ_2)σ_2A, r = 2, 3, 4,

lie in 𝒩, and V(j) = Σ_{l∈B′_*, l>j} b_la_{lj}u(c_l) + b_jG(c_j).
- Let 𝒦 be the space of rows of 𝒩 that vanish on B′_*. The 3 × |B′_*| matrix [V_r(j)] has rank ≤ 3 − dim 𝒦.
- Let j_1 be the top stage of B′_*, at node x_1. Then V(j_1) = b_{j_1}G(x_1) ≠ 0.
- Let j be the highest stage of B′_* with node y ≠ x_1. Then V(j) = k·u(x_1) + b_jG(y) for some number k.
- If V(j) were a multiple of V(j_1), then G(y) ∈ span(u(x_1), G(x_1)), against Lemma 20.2.

So the rank is ≥ 2 and **dim 𝒦 ≤ 1**.

*Step 3 (the pairs).* Zero-sum rows on S_i are coincidence rows, since the stages share a node and the value τ = Q(γ_i). So they lie in N_4 (20.1(d)), and they vanish on B′_*.
- If 12 ∉ S, they all lie in 𝒦, so dim 𝒦 ≥ (|S_1| − 1) + (|S_2| − 1) ≥ 2. ✗
- So 12 ∈ S, say 12 ∈ S_1, and γ_1 = 1. The zero-sum rows on S_1 ∖ {12} and on S_2 lie in 𝒦. So (|S_1| − 2) + (|S_2| − 1) ≤ 1, and |S_1| = |S_2| = 2.

With Step 1 this is (a). Write ε_1 = e_12 − e_p and ε_2 = e_i − e_{i′}; both lie in N_5 by Step 1.

*Step 4 (the count).* z counts the zero weights, so 12 = z + 4 + |B| and |B| = 8 − z. Since |B| ≥ 5, z ≤ 3.
- T has at least four node values (69A′) and S has two. So at least two T-stages have zero weight, and z ≥ 2. This is (b).
- If z = 3, then |B| = 5 and the five nodes are distinct.
- If z = 2, then |B| = 6 on at least five node values. Either the nodes are distinct, or the configuration of Step 5 holds.

*Step 5 (the five-node configuration).* Let z = 2 and let B have exactly five node values.
- z = 2 and two zero-weight T-stages force b_1 ≠ 0 and Z′ = T ∖ S. So |T| = 6 on exactly four node values 1, γ, θ_1, θ_2, with one zero-weight stage at each θ_j, and U = B (stage 12 lies in T).
- U has six stages on five node values: exactly one coincident pair {k < k′}. Put n = e_k − e_{k′}.
- All five class weights are nonzero, and stage 1 puts node 0 among the five. The node polynomial is ω = t·h with ∫t·h·q = 0 for q ∈ P_3, so h = D. **The nodes of U are 0 and the four roots of D.**

*Step 6 (N_5 and D_5).*
- Let ρ ∈ N_5. By 20.1(c) with k = 1: Q·μ_T(ρ) ⊥ P_3 on four nodes, so the node sums of ρ on T vanish. Then μ_U(ρ) ⊥ P_5 on five nodes, so the node sums on U vanish. Hence N_5 ⊂ span(ε_1, ε_2, n).
- The rows of span(ε_1, ε_2, n) that vanish at stage 12 are span(ε_2, n).
- By 42B the rows Δ_2, c∘Δ_2, Δ_2A lie in N_5, vanish at stage 12 and span dimension ≥ 2. So span(ε_2, n) ⊂ N_5, and with ε_1 ∈ N_5: **N_5 = span(ε_1, ε_2, n), n_5 = 3.**
- 8E: dim D_5 = 12 − n_5 − 6 + π_5 = 3 + π_5 ≤ 4. The four defects c^j∘τ (j ≤ 3) are independent, because τ ≠ 0 on four node values. So **D_5 = τ∘P_3(c), supported on T.**

(Consistency: π_5 = 1, so c∘D(c) ∈ τ∘P_3(c). Indeed c∘D(c) vanishes on U by Step 5. This is the triple (4, 1, 3) of Corollary 42C.)

*Step 7 (the rows of U).* Put v = c∘(Q(c) − τ) ∈ E_3. It vanishes on T and at stage 1, and v_j = c_jQ(c_j) on U.
- Av ∈ E_4 has interpretation Z(t) = ∫_0^t sQ, and A(c∘v) ∈ E_5 has interpretation Z_1(t) = ∫_0^t s²Q.
- Av − Z(c) ∈ D_4 and A(c∘v) − Z_1(c) ∈ D_5 are supported on T. So for every i ∈ U:

  Σ_{j∈U, j<i} a_{ij}c_jQ(c_j) = Z(c_i) and Σ_{j∈U, j<i} a_{ij}c_j²Q(c_j) = Z_1(c_i).

- Let i_1 be the first U-stage with nonzero node, x_1. Its earlier U-stages sit at node 0, so Z(x_1) = Z_1(x_1) = 0: t·Q ⊥ P_1 on [0, x_1]. These two conditions on Q ∈ P_2 have rank 2, and Q ≢ 0, so Q = κ·p_2 with p_2 = t² − (6/5)x_1t + (3/10)x_1² and κ ≠ 0.
- Let i_2 be the first U-stage with node y ∉ {0, x_1}. It exists, because all four roots of D occur. Its earlier U-stages sit on {0, x_1}, so the second equation minus x_1 times the first has left side 0:

  0 = ∫_0^y t(t − x_1)Q dt = κ·y²(y − x_1)²(4y − 3x_1)/20.

- So y = 3x_1/4, with x_1 and y both roots of D. By Fact N, 3ξ/4 lies in (0.0975, 0.1125), (0.3075, 0.315), (0.54, 0.5475) or (0.705, 0.7125). None of these meets a root interval. ✗

So the five-node configuration is empty, and (c) holds. ∎

**Remarks.**
- The Z′-count is not used. D(1) enters in Step 2 (top identity, Δ_r(12) = 0) and in Step 6 (42B).
- That 12 ∈ S (Steps 1 to 3) needs neither 69A′ nor Fact N. It re-proves the verdict of session 15 without Fang's Theorem 2.
- Step 7 is the device of 137.1(c), whose integral Script EK (A1 to A3) checked; FF checks it again.
- The coincident pair enters only through "five nodes". Its position plays no role, also when it is {1, k} at node 0.

### 3.3 What 161A gives for item H

- **M = 2, m ≥ 3:** structure (P) is proved, so the chain 15A to 21A for row 3 no longer rests on Fang there, and the case z ≤ 1 of row 2 is excluded by (b).
- **M = 2, m = 2:** unchanged: (P) or (R-I) (158A); (R-I) with 12 ∈ T is empty (159A); with 12 ∉ T it is (E0), (E1), (E2).
- **M = 2, m = 1** cannot occur, since M ≤ m.
- So under D(1) every use of Fang's Theorem 2 is now replaced by a project proof (146A, 157A, 158A, 159A, 161A), up to two finite tests: FB, and FD or FE.

**What I did not do.**
- I did not re-prove 69A′; it is cited as stated in 136's 3.0.
- I did not compare 161A with 146B, which is not visible.
- I did not write the row-8 part.

## 4. Computations to run

**Script FF.**

*Purpose.* Exact checks of the identities used in 161A and 161.0.
- A1 to A5: Step 7. The polynomial p_2, the rank of the two conditions, the integral y²(y − x)²(4y − 3x)/20, and "no two roots of D in ratio 3:4" by a resultant (valid at all roots, real or complex).
- B1: Lemma 20.2 (Step 2).
- C1 to C4: Step 5 (h = D) and Remark 161.0 (the pencil, the factorisation of C, the two gcds).

*Confirming outcome.* ALL PASS. Then every computation in 161A and 161.0 is exact.

*Refuting outcomes.* FAIL A4 would leave the five-node configuration of Step 5 open, with the offending root pair as its node data. FAIL B1 would break Step 2. Any other FAIL is an algebra slip in the step it names.

*Not tested.* The hand arguments of Steps 1 to 7, and the cited inputs 13A, 20.1, 42B, 8E, 69A′.

*Expected time.* A few seconds.

```python
import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, y, k0, k1, k2, a0, a1, a2, a3 = sp.symbols('t x y k0 k1 k2 a0 a1 a2 a3')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dt = sp.expand(D.subs(t, 1 - t))
C = t**3 - R(3, 2)*t**2 + R(9, 14)*t - R(1, 14)
N = t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42)
I = lambda f, lo, hi: sp.expand(sp.integrate(sp.expand(f), (t, lo, hi)))
# ---------- Part A: Step 7 of Theorem 161A ----------
p2 = t**2 - R(6, 5)*x*t + R(3, 10)*x**2
rep("A1 int_0^x t p2 = 0 and int_0^x t^2 p2 = 0", I(t*p2, 0, x) == 0 and I(t**2*p2, 0, x) == 0)
Qg = k2*t**2 + k1*t + k0
conds = [I(t*Qg, 0, x), I(t**2*Qg, 0, x)]
M = sp.Matrix([[sp.expand(e).coeff(k, 1) for k in (k2, k1, k0)] for e in conds])
mn = sp.factor(M[:, [1, 2]].det())
rep("A2 the two conditions on Q have rank 2 for x != 0 (a 2x2 minor is a monomial in x)",
    mn != 0 and len(sp.Poly(mn, x).terms()) == 1, "minor = %s" % mn)
lhs = I(t*(t - x)*p2, 0, y)
rep("A3 int_0^y t (t-x) p2 = y^2 (y-x)^2 (4y-3x)/20", sp.expand(lhs - y**2*(y - x)**2*(4*y - 3*x)/20) == 0)
res = sp.resultant(D, sp.expand(D.subs(t, R(3, 4)*t)), t)
rep("A4 no roots xi, xi' of D (real or complex) with xi' = 3 xi/4: resultant nonzero", res != 0, "Res = %s" % res)
PD = sp.Poly(D, t)
rep("A5 D has four real roots, all in (0,1)", PD.count_roots(0, 1) == 4)
rts = [sp.re(r) for r in PD.nroots(n=30)]
for r in sorted(rts):
    dist = min(abs(3*r/4 - s) for s in rts)
    print("   xi = %s   3xi/4 = %s   distance to the nearest root of D: %s"
          % (sp.N(r, 15), sp.N(3*r/4, 15), sp.N(dist, 6)), flush=True)
# ---------- Part B: Lemma 20.2 (Step 2) ----------
u = lambda z: [z**(r - 1) - 1 for r in (2, 3, 4)]
G = lambda z: [sp.integrate(1 - t**(r - 1), (t, z, 1)) for r in (2, 3, 4)]
det = sp.expand(sp.Matrix([u(x), G(x), G(y)]).det())
tgt = sp.expand((1 - x)**4*(y - x)**2*(1 - y)**2/24)
rep("B1 det[u(x), G(x), G(y)] = +-(1-x)^4 (y-x)^2 (1-y)^2/24",
    sp.expand(det - tgt) == 0 or sp.expand(det + tgt) == 0, "det = %s" % sp.factor(det))
# ---------- Part C: Step 5 and Remark 161.0 ----------
h = t**4 + a3*t**3 + a2*t**2 + a1*t + a0
sol = sp.solve([I(t*h*t**k, 0, 1) for k in range(4)], [a0, a1, a2, a3], dict=True)
rep("C1 the monic quartic h with t*h orthogonal to P_3 on [0,1] is D",
    len(sol) == 1 and sp.expand(h.subs(sol[0]) - D) == 0)
rep("C2 int_0^1 D = 1/630 and D(1) = 1/126", I(D, 0, 1) == R(1, 630) and D.subs(t, 1) == R(1, 126))
rep("C3 D - D(1-t) = -(4/9) C, N = D + (20/9) C, C = (t - 1/2)(t^2 - t + 1/7)",
    sp.expand(D - Dt + R(4, 9)*C) == 0 and sp.expand(N - D - R(20, 9)*C) == 0
    and sp.expand(C - (t - R(1, 2))*(t**2 - t + R(1, 7))) == 0)
rep("C4 gcd(D, C) = 1 and gcd(D, D(1-t)) = 1",
    sp.gcd(PD, sp.Poly(C, t)).degree() == 0 and sp.gcd(PD, sp.Poly(Dt, t)).degree() == 0)
if all(ok):
    print("VERDICT: every computation in Theorem 161A (Steps 2, 5, 7) and Remark 161.0 is confirmed, EXACT; "
          "A4 and C4 hold at every root, real or complex. The printed distances are numbers, for illustration only.")
else:
    print("VERDICT: a computation in 161A or 161.0 FAILED; see the FAIL line.")
print("NOT tested: the hand arguments of Steps 1 to 7 and the cited inputs 13A, 20.1, 42B, 8E, 69A'.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EX (153), EY (154), EZ (155), FA (156), FB (157), FC (158), FD (159) and FE (160)** stay as proposed and are not re-issued.


---

<!-- session 162, 2026-12-27 23:33, 8 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FF was given to me. Nothing below uses them, and nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except three finite tests:
- row 22, leaf (I5), piece t = 8: reduced to the test of 156A, empty on numbers; FA or EY unrun;
- (F2-i), frame A (M = 8, 12 ∉ T): FB unrun;
- (F2-ii), leaf (R-I) with 12 ∉ T: the system (E0), (E1), (E2); FD or FE unrun.

**What this session changed.**
- **Session 161 refereed, stands** (section 2). Theorem 161A, Steps 1 to 7, and Remark 161.0 were re-derived with all constants. One dependency is made explicit: Step 4 uses 69A′ ("T has at least four node values") for M = 2. I can see it only as stated under M = 1 in 136's 3.0, and session 69's verdict line calls 69A a rows-only result.
- **Lemma 162.1 [PROOF]** (row 8, patterns (i) and (iii)): stage 6 is the stage f, X(v³) = 0, a_76 ≠ 0 and c_7 = c_6. In (i), q_7 ≠ q_6. In (iii), b_6 = 0, q_7 = 0 and a_76 = y(y − 2u)/(4(y − u)). This re-proves 72.1(c) and the node part of 72.1(d), which no visible text contains.
- **Remark 162.2 [CHECKED by hand; Script FG B4].** In pattern (iii) the two level-5 conditions on row 7, from d_5 and from A(c∘q), are identities. So the equation (S1) of 72.1(d) is not a level-5 equation of row 7, and I could not reconstruct it.
- **Part W-R8 written** (section 3.3): row 8 as a document part. The chain is shorter than session 147's: 153A, 71.2, 71.1 with (TT), 162.1, 71A(1), (2), (4), 72A, 72B, BW. Theorem 71A(3) and the residual (X3Z) are no longer needed.
- **Ledger for row 8.** Patterns (i) and (ii) are empty by proof from visible text. Pattern (iii) rests on three things I cannot see: (S1) of 72.1(d); the step "(★) and 3.3" of session 72, which gives n = (3u − 1)/2; and Script BW with its output, which I know only from 147's table ("exact, Gröbner basis [1]").
- **Script FG [NEEDS COMPUTATION]** checks the exact identities of 162.1, 162.2 and W-R8.

**Leaf (R-I), 12 ∉ T, to carry** (M = 2, m = 2; T on nodes γ ≠ δ).
- Z′ = ∅; T = S = {2, 3, 4, 5, 8, 9, 10, 11}; U = {1, 6, 7, 12} on 0, y_2, y_1, 1; six distinct node values.
- 𝒩 = b∘D_4; Δ_2 = α·b∘τ; N_5 = b∘τ∘P_1(c); E_5 = P_5(c) ⊕ 𝒟.
- Stages 10 and 11 lie in different classes; γ ∉ {2δ, δ/2}.
- W = t² − e_1t + e_2 = (t − γ)(t − δ).
- (E0) W·(t − y_1)(t − y_2) = N − sC, with s = e_1 + y_1 + y_2, N = D + (20/9)C, C = (t − 1/2)(t² − t + 1/7).
- (E1) 3y_2² − 4e_1y_2 + 6e_2 = 0.
- (E2) 1 + 2y_1 + 3y_1² − 2e_1 − 4e_1y_1 + 6e_2 = 0.
- (E3), (E4) follow from these (160.1, 161.0); D(y_1)D(y_2) ≠ 0.

**Frame A (M = 8, 12 ∉ T), to carry.** Z′ = ∅; T = S on eight nodes; U = {1, e, e′, 12} on 0, x, y, 1; Q·(t − x)(t − y) = N − sC; (i) ∫_0^x tQ = 0; (ii) may be replaced by ∫_y^1 (1 − t)Q = 0. (R-I) on the U-side is frame A with Q = W.

**Frame of (I5), t = 8, to carry.**
- T = {2, 3, 4, r, 8, 11}; U = {1, u_1, 7, 9, 10, 12} on 0, p, q, w, y, 1; y = (1 + w)/2.
- S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0.
- λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): the forms (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0 and (L5): (1 − q)(q − w)Q(q)D(y) = (1 − y)²Q(y)D(q) have rank ≤ 2. FA decides.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-i): 12 ∈ T proved, 12 ∉ T on FB. (F2-ii): only (R-I) with 12 ∉ T, on (E0) to (E2). (F2-iii): settled (161A, refereed here) |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in 160; final in the last two sessions |
| 9 (W) | W1 (149), W2 (150), W-R8 (162) written |

**Plan for the remaining sessions** (about 20).
- 163: try to decide (E0) to (E2) by hand. This would close (R-I) and frame A with Q = W without a script. (E1) and (E2) are linear in (e_1, e_2), so the target is one polynomial in (y_1, y_2) against the pencil (E0).
- 164: the same for (I5), t = 8, at the two real roots of S, with error bounds.
- 165 to 167: write-up of rows 21 and 22 and of the H results (157 to 161).
- 168 onwards: re-proofs of inputs that are not visible ((S1), 69A′), as far as they can be reached.
- The last two sessions: synthesis G in full.

**Where session 163 starts.**
1. If outputs of EX to FG are given, read them first.
2. Referee 162.1 (the case a_76 = 0 and the Vandermonde step) and the ledger of W-R8.
3. Then (E0) to (E2) by hand.

```json
{"session": 162,
 "item": "R+W: referee of 161; row 8 written up (W-R8)",
 "verdict": "Session 161 refereed, stands: Theorem 161A (M = 2, m >= 3 under D(1) has Fang's structure (P), no residual), Steps 1-7, and Remark 161.0 re-derived with all constants; one dependency made explicit: Step 4 uses 69A' (T has at least four node values) for M = 2, visible only as stated under M = 1 in 136's 3.0 (session 69's verdict calls 69A rows-only). Row 8 (M = 0, m = 1, |Z'| = 3): written as document part W-R8 from Appendix 3 A and 153A. New Lemma 162.1 (hand proof from 27A, 27.1, 152.1(a), 153A, Lemma 6) re-proves the invisible 72.1(c) and the node part of 72.1(d): in patterns (i) Z' = {2,3,4} and (iii) Z' = {2,4,f}, stage 6 is f, the commutator defect X(v^3) vanishes, a_76 != 0 and c_7 = c_6; in (i) q_7 != q_6 (Vandermonde on nodes u, 2u, gamma); in (iii) b_6 = 0, q_7 = 0, a_76 = y(y-2u)/(4(y-u)). The chain shortens: 153A, 71.2, 71.1+(TT), 162.1, 71A(1),(2),(4), 72A, 72B, BW; 71A(3) and (X3Z) are no longer needed. Patterns (i) and (ii) are empty by proof from visible text; pattern (iii) rests on three things not visible to me: (S1) of 72.1(d), the step '(star) and 3.3' of session 72 (n = (3u-1)/2), and Script BW (known only from 147's table). Remark 162.2: the level-5 conditions on row 7 from d_5 and A(cq) are identities, so (S1) is not one of them. Script FG checks the identities exactly; not run. Unchanged: row 22 leaf (I5), t = 8 (FA or EY unrun); (F2-i) frame A (FB unrun); (F2-ii) leaf (R-I), 12 not in T (FD/FE unrun). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 161",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers; exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160 (short form); final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T proved (157A), 12 not in T reduced (157B, FB unrun). (F2-ii) M = 2, m = 2: structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty (159A); with 12 not in T on (E0),(E1),(E2) (160.1, 161.0; FD, FE, FB unrun). (F2-iii) M = 2, m >= 3: settled by proof (161A, refereed in 162; uses 69A' as cited). Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); row 8 chain re-read and shortened (162): patterns (i),(ii) by proof from visible text, (iii) on (S1), (star), BW, none visible",
  "W": "in progress: W1 (149), W2 (150), W-R8 (162) written; rows 21/22 and the H results to come"},
 "next": "R (referee 162.1) and H: hand decision of (E0)-(E2), unless script outputs are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 161A [CHECKED], step by step.**

- *Step 1.* b·τ = b·(c∘τ) = 0 with τ = Q(γ_i) ≠ 0 on S_i and γ_1 ≠ γ_2 gives β_1 = β_2 = 0. The rows b∘τ and b∘(c∘τ) lie in b∘D_3 ⊂ N_5, and they are the two combinations Q(γ_i)γ_i^kσ_i (k = 0, 1). So σ_i ∈ N_5, and σ_iA ∈ N_4 vanishes at stage 12.
- *Step 2.* With D(1), Δ_r(j) = Σ_{l>j} b_lu_r(c_l)a_lj + b_jG_r(c_j). The S_i-terms are u_r(γ_i)(σ_iA)(j). So V_r ∈ 𝒩, and the rank bound 3 − dim 𝒦 is the rank of the restriction 𝒩 → ℝ^{B′_*}. At the top two "new-node" columns, V(j_1) = b_{j_1}G(x_1) and V(j) = k·u(x_1) + b_jG(y).
  - I checked Lemma 20.2 at one point: for x = 0, y = −1 the determinant of [(−1, −1, −1), (1/2, 2/3, 3/4), (2, 4/3, 2)] is −1/6, and the formula gives 4/24.
  - B′_* has at least three node values, so j exists.
- *Step 3.* A zero-sum row on S_i has zero measure, so it lies in N_4 by 20.1(b). The count (|S_1| − 2) + (|S_2| − 1) ≤ 1 with |S_i| ≥ 2 gives two pairs.
- *Step 4.* 12 = z + 4 + |B|. **[dependency]** z ≥ 2 needs "T has at least four node values". This is 69A′ as stated in 136's 3.0, under M = 1. Session 69's verdict line says 69A uses rows 1 to 6 only, so M should play no role. I cannot see the proof.
- *Step 5.* z = 2 forces b_1 ≠ 0 and U = B. Five nodes with a rule of degree 8 and node 0 give ω = tD.
- *Step 6.* 20.1(c) with k = 1: Q·μ_T(ρ) ⊥ P_3 on four nodes, so μ_T(ρ) = 0. Then μ_U(ρ) ⊥ P_5 on five nodes, so it vanishes. The classes are {p, 12}, {i′, i}, two T-singletons, {k, k′} and four U-singletons, so N_5 ⊂ span(ε_1, ε_2, n). The three rows of 42B vanish at stage 12 and span dimension ≥ 2, so span(ε_2, n) ⊂ N_5. Also σ_1 = b_12ε_1. So n_5 = 3. By 8E, dim D_5 = 3 + π_5 ≤ 4, and the c^j∘τ (j ≤ 3) are independent on four nodes.
- *Step 7.* I recomputed three integrals.
  - ∫_0^x t·p_2 = x⁴(1/4 − 2/5 + 3/20) = 0.
  - ∫_0^x t²p_2 = x⁵(1/5 − 3/10 + 1/10) = 0.
  - t(t − x)p_2 = t⁴ − (11/5)xt³ + (3/2)x²t² − (3/10)x³t, with integral (y²/20)(4y³ − 11xy² + 10x²y − 3x³) = y²(y − x)²(4y − 3x)/20.
  - The four intervals for 3ξ/4 miss the four root intervals of Fact N.

No error.

**Remark 161.0 [CHECKED].** Π(y_i) = D(y_i) = 0 gives (s − 20/9)C(y_i) = 0. The roots of C are 0.5, 0.1727, 0.8273, outside the root intervals. Π = D gives b_12 = 0 by the rule on tD·g.

**Script FF, read as text.** No error found; not run.

## 3. Work

### 3.1 Lemma 162.1 (stages 6 and 7 in row 8) [PROOF]

**Setting.** (H3) of 71's 3.2: 12 stages, order ≥ 9, D(1), M = 0, m = 1, |Z′| = 3. By 71.2(a) (re-read in 3.3 below), T = {2} and q = Ae_2 = η. Write Y = a·q, with a = c_2. On the weighted stages q lives on one node γ. Patterns: (i) Z′ = {2, 3, 4}, γ = c_f; (iii) Z′ = {2, 4, f}, γ = u.

**Inputs.**
- 27A(ii): stage 5 is the twin, at node 2u, with row (ψ/a, 4(1 − ψ)/3, (ψ + 2)/6) at u = 1, ψ = Y_5 ≠ −2.
- 27A(iv) and the system (U1) to (U4) of 27.1.
- 152.1(a): d = A(c∘v³) − H_0(c) ∈ D_5, d ∉ 𝒴 := ℝe_2 + q∘P_2(c), and d_i = −H_0(c_i) for i ≤ 6.
- 153A: dim D_5 = 5.
- Lemma 6: no two identical rows.

**Statement.** In patterns (i) and (iii):
- (a) q_5 = 0, c_6 ∉ {0, u, 2u}, and f = 6;
- (b) X(v³) := A(Av³ + c∘v³) − c∘Av³ = 0;
- (c) a_76 ≠ 0 and c_7 = c_6;
- (d) in (i): 7 ∈ G and q_7 ≠ q_6. In (iii): b_6 = 0, stage 7 is weighted at y = c_6 with q_7 = 0, and a_76 = y(y − 2u)/(4(y − u)).

**Proof.** Normalise u = 1 (27.1) and write x_j for the entries of a row.

*(a)* Stage 5 is weighted at node 2 ≠ γ, so q_5 = 0 and row 5 = (0, 4/3, 1/3).
- By 27A(iv), c_6 ∉ {0, 1}.
- Suppose c_6 = 2. Stage 6 is not f, so it is weighted in both patterns, at a node ≠ γ. So Y_6 = 0.
- The family of 27A(iv) is Y = 6m − 2, x_3 = 4 − 8m, x_5 = 0. So m = x_4 = 1/3 and x_3 = 4/3: row 6 = row 5. ✗
- So c_6 ∉ {0, 1, 2}. Stages 2 to 5 lie in T or at nodes 1, 2, so f = 6, and Y_6 = P(c_6) ≠ 0.

*(b)* X(v³) is an expression of degree ≤ 5 with interpretation ∫Z_0 + H_0 − tZ_0 = 0 (EW A3). So X(v³) ∈ D_5.
- 𝒴 has dimension 4: q_2 = 0 and q_3q_4q_6 ≠ 0 at three distinct nodes. With 153A and 152.1(a), D_5 = 𝒴 ⊕ ℝd.
- v³ vanishes on stages ≤ 5, so Av³ and X(v³) vanish on stages ≤ 6.
- Write X(v³) = g_0e_2 + g(c)∘q + n·d.
  - Stage 5 (q_5 = 0): 0 = −n·H_0(2) = 4n/15, so n = 0.
  - Stage 2: g_0 = 0.
  - Stages 3, 4, 6: g(1) = g(2) = g(c_6) = 0, so g = 0.

*(c)* At stage 7: (Av³)_j = 0 for j ≤ 6 and (Av³)_7 = a_76v_6. So X(v³)_7 = a_76c_6v_6 − c_7a_76v_6 = a_76(c_6 − c_7)π(c_6), with π(c_6) ≠ 0. By (b), a_76 = 0 or c_7 = c_6.

Suppose a_76 = 0. Then row 7 lives on columns 2 to 5 and satisfies the system that 27A(iv) solved for row 6. Stage 7 is weighted in both patterns.
- Node 0 or 1: the row is row 1 or row 3 (27A, proof of (iv)). ✗
- Node 2: weighted off γ, so Y_7 = 0, and the row is row 5 as in (a). ✗
- Node w ∉ {0, 1, 2}: the row is unique, with Y_7 = P(w) ≠ 0. So stage 7 is a weighted carrier, and w = γ. In (iii), γ = 1. ✗ In (i), γ = c_6, and the unique row is row 6. ✗

So a_76 ≠ 0 and c_7 = c_6.

*(d)* Rows 6 and 7 have the same node, so (U1), (U2), (U4) have the same right sides and the same coefficient of Y. Put δ = row 7 − row 6, with m = x_4 + x_5. Then

δY·(1, 2/3, (2 − c_6)/2) + δx_3·(1, 1, 1) + δm·(2, 4, 8) + x_6·(c_6, c_6², c_6³) = 0.

- *Pattern (i).* Stage 7 is weighted at c_6 = γ, so 7 ∈ G. If q_7 = q_6, then δY = 0. The matrix of (δx_3, δm, x_6) has determinant 2c_6(c_6 − 1)(c_6 − 2) ≠ 0, so x_6 = 0, against (c).
- *Pattern (iii).* f = 6 ∈ Z′, so b_6 = 0. Stage 7 is weighted at y = c_6 ≠ 1 = γ, so Y_7 = 0. With Y_7 = 0 the three equations give y(y − 1)(y − 2)x_6 = y²(y − 2)²/4, that is x_6 = y(y − 2)/(4(y − 1)). ∎

### 3.2 Remark 162.2 (row 7 at level 5 in pattern (iii)) [CHECKED by hand; FG B4]

With x_6 as above, x_3 = y² − y³/3 + y²(y − 2)²/(4(y − 1)) and x_2 = 0.
- d_5 = Ac⁴ − c⁵/5 has d-coefficient 1 (stage 5: 4/3 + 16/3 − 32/5 = 4/15 = −H_0(2)). Its equation at stage 7 is 3·(U4) − 2·(U2).
- A(c∘Y) has d-coefficient −5/2 (stage 5: 2/3 − 4/3 = −2/3). Its equation at stage 7, after (U3), reads −x_3 + x_6y²(y − 2)(4y − 3) = 5H_0(y). Both sides, multiplied by 4(y − 1)/y², equal 4y⁴ − 19y³ + (85/3)y² − (40/3)y.

So row 7 carries no condition on (u, y) at level 5 beyond c_7 = c_6. The equation (S1) of 72.1(d) must come from elsewhere (the weights, or rows 8 to 11). I cannot reconstruct it.

### 3.3 Part W-R8: row 8 (M = 0, m = 1, |Z′| = 3)

Its number in session 147's outline is not visible to me.

**R8.0 Statement.** No explicit 12-stage method of order ≥ 9 with D(1) has M = 0, m = 1 and exactly three zero weights among stages 2 to 12.

Status: patterns (i) and (ii) [PROOF]; pattern (iii) [PROOF of the reduction, given two steps of session 72 that I cannot see] and [exact computation: Script BW].

**R8.1 Inputs.**
- W2 (session 150): Lemma 6; dim D_4 = 3 and dim 𝒩 = 3 (13A); E_4 = P_4(c) + D_4; the Z′-count W2.5; κ_4 ∈ N_4 with κ_4(12) = 5b_12.
- Shape (α3) (26A, 27A): T at node a = c_2; stages 3, 4 off T at nodes u, 2u; D_4 = span(1_T, η, c∘η); the twin.
- Theorem 153A: N_5 ⊂ 𝒩, n_5 = 2, dim D_5 = 5, η_12 = 0, and no exception in the Z′-count.
- Fact F (139's 3.0). On 𝒬, the cubics vanishing at 1, it says: I_y ∉ span(ev_x, I_x) for x ≠ y, both ≠ 1. This is Lemma 56.1 as sessions 71 and 72 use it.
- (R0): no five-node rule of degree 8 has nodes 0 and 1, because ∫t(t − 1)r² < 0 (72A).

**R8.2 Frame (71.2) [PROOF].**
- *(a)* By W2.5 without exception, 3 + 2·dim W_4 ≤ 6, so dim W_4 ≤ 1.
  - W_4 = span(η, c∘η)|_J, so the weighted η-carriers sit on one node γ.
  - Stages 3, 4, f carry η at three distinct nodes (151.1(c)). So at least two of them, and stage 2, have zero weight.
  - Hence Z′ = {2} ∪ two of {3, 4, f}, T = {2}, η = q, and exactly one of 3, 4, f is weighted. The patterns are (i) {2, 3, 4}, (ii) {2, 3, f}, (iii) {2, 4, f}.
- *(b)* Let U be the eight stages off Z′ below 12, and G the U-stages at node γ.
  - E_4 ∩ ℝ^{Z′} = span(e_2, (c − γ)∘q), so N_4 has rank 1 on Z′.
  - κ_4 vanishes on Z′ and not at 12. So 𝒩_0 := {ρ ∈ 𝒩 : ρ|_{Z′} = 0} has dimension 2. It is the space of rows on U that kill P_4(c) and q.
  - N_5 ⊂ 𝒩 kills e_2, (c − γ)∘q and c∘(c − γ)∘q. These lie in D_5 and are supported on Z′, because q_12 = 0. The last two span ℝ^{Z′∖{2}}.
  - So **N_5 = 𝒩_0**, and 𝒩 = N_5 ⊕ ℝν.
- *(c)* Let ν_U be the number of node values of U. Then ν_U ∈ {5, 6}, and N_5 is the space of zero-node-sum rows on U that kill q.
  - ν_U = 8 contradicts b·q = 0.
  - ν_U = 7 contradicts N_5 ⊥ c⁵: the six-point measure 1/Π_6′ off γ has fifth moment 1.
  - For ν_U = 6, q is constant on G. For ν_U = 5 it is not.
- *(d)* Σ_G b_iq_i = Σ_G b_iq_i² = 0, from b·q = b·(q∘q) = 0 and q_12 = 0.

**R8.3 The folding tool (71.1, (TT)) [PROOF].**
- For φ ∈ 𝒬, Δ_φ(i) = Σ_{t≤11} b_tφ(c_t)a_ti − b_iI_{c_i}(φ) is a combination of Δ_2, Δ_3, Δ_4, so it lies in 𝒩.
- Partition the stages 1 to 11 into classes of equal node. Here: the node classes of U, or a refinement, and the singletons of Z′.
- A class K is *heavy* if β_K = Σ_K b ≠ 0. Suppose each class has a row a*_K with Σ_K b_ta_t − β_Ka*_K ∈ 𝒩. Taking class sums over the columns of a class L gives

  F_L(φ) = Σ_K β_Kφ(c_K)â*_{K,L} − β_LI_{c_L}(φ) ∈ fold(𝒩).

- A class is *ordinary* if its differences e_t − e_{t′} lie in N_5. Then a*_K is the row of its lowest stage.
- **(TT).** Let fold(𝒩) have dimension ≤ 1, and let H_1, H_2 be heavy classes at distinct nodes x_1, x_2 ≠ 1. Suppose â*_{K,H_1} = 0 for every heavy K off node 1, and â*_{K,H_2} = 0 for every such K ≠ H_1.
  - Then F_{H_1} = −β_1I_{x_1} and F_{H_2} = β_1â*_{H_1,H_2}ev_{x_1} − β_2I_{x_2} are proportional as functionals on 𝒬.
  - So I_{x_2} ∈ span(ev_{x_1}, I_{x_1}), against Fact F.
- In every use below the fold of N_5 is 0, so fold(𝒩) = ℝν̂.

**R8.4 The tree.**

*ν_U = 6 is empty (71A(1)) [PROOF].*
- Every node class of U is ordinary.
- q is constant and nonzero on G with Σ_G bq = 0, so G is light.
- Order 9 needs five heavy node values, among five U-values and 1. So at least three heavy classes sit at distinct nodes ≠ 1.
- Take the two with the highest lowest stages. Their rows are triangular, so (TT) applies.

*ν_U = 5 with exactly two q-values on G is empty (71A(2)) [PROOF].*
- Split G into its two level sets; all classes are ordinary.
- A zero-sum row on G that kills q has zero sums on both level sets, so the fold of N_5 is 0.
- (d) gives β_rq^{(r)} = 0 for r = 1, 2, so at most one level set is heavy.
- (TT) applies to the top two heavy classes off node 1.

*Pattern (ii) is empty (71A(4)) [PROOF].*
- G ⊃ {4, 5} with q_4 ≠ q_5 (the twin), so ν_U = 5.
- With σ = (q_5e_4 − q_4e_5)/(q_5 − q_4), the row b|_G − β_Gσ lies in N_5 by (d). So a*_G = σA lives on columns ≤ 4.
- At least three heavy classes sit off G at distinct nodes ≠ 1, and at most one of them has lowest stage 1.
- So the top two have lowest stages ≥ 6, and (TT) applies.

*Pattern (i) is empty (72A) [PROOF, with 162.1 in place of 72.1(c)].*
- G ⊇ {6, 7} with q_6 ≠ q_7, so ν_U = 5.
- The off-G stages are 1, 5 and some of 8 to 11. Their nodes are 0, 2u and two more, carried by classes M_3, M_4 ⊂ {8, …, 11} with lowest stages r_3 < r_4.
- By (R0), 1 is not a U-value, and M_3, M_4 are heavy.
- a*_G = σA with σ on {6, 7} lives on columns ≤ 6. The classes at 0 and 2u have representative rows 1 and 5.
- (TT) applies with H_1 = M_4, H_2 = M_3.

*Pattern (iii) (72B, BW).*
- By 162.1: f = 6, b_6 = 0, c_7 = c_6 = y, q_7 = 0, and U = {1, 3, 5, 7, …, 11}.
- By the two steps above, ν_U = 5 and G has at least three q-values. The fifth U-value n is carried by a class N ⊂ {8, …, 11}.
- [PROOF] As in 72A: 1 is not a U-value; at most one of the six values 0, u, 2u, y, n, 1 is light, and only 0 can be. Hence **(S2)**: ∫_0^1 Π_6t^k = 0 for k = 0, 1, 2, with Π_6 = t(t − u)(t − 2u)(t − y)(t − n)(t − 1).
- [cited, not visible] **(S1)**, an equation in (u, y) from 72.1(d).
- [cited, not visible] n = (3u − 1)/2, from B_{KN} = 0 for every class K ≠ G and "(★) and 3.3" of session 72. The visible part of the argument (72B(b), the three splits of stages 8 to 11) reads correctly.
- [exact computation, cited] Script BW: the system (S1), (S2), n = (3u − 1)/2 in (u, y) has Gröbner basis [1] (147's table).

**R8.5 What a reader must still be given.**
- The text of 72.1(d) with (S1).
- Session 72's section 3.3 with (★).
- Script BW and its log.
- 13A and 26A, which enter through W2 and 153A.

Nothing else in row 8 is outside this part, Appendix 3 A, B and session 153.

**What I did not do.** I did not re-derive (S1) or the 3:2 step for pattern (iii), and I did not re-prove 69A′ for M = 2.

## 4. Computations to run

**Script FG.**

*Purpose.* Exact checks of the identities in 162.1, 162.2 and W-R8.
- A1, A2: the interpretation of X(v³), and its value at stage 7 on a symbolic tableau.
- B1 to B4: the rows at u = 1. A row on columns 2 to 5 at node 2 with Y = 0 is row 5; the Vandermonde determinant; a_76 in pattern (iii); the two level-5 identities of 162.2.
- C1, C2: Fact F on 𝒬 (the (TT) step), and the fifth moment of the six-point measure (71.2(c)).

*Confirming outcome.* ALL PASS.

*Refuting outcomes.*
- FAIL A2 or B2 breaks 162.1(c) or (d), and with it the proof for pattern (i).
- FAIL B1 breaks 162.1(a).
- FAIL B4 would mean row 7 does carry a level-5 condition, a candidate for (S1).
- FAIL C1 breaks (TT).

*Not tested.* The hand arguments, and the cited inputs 13A, 26A, 27A, 152.1, 153A, (S1), (★), BW.

*Expected time.* A few seconds.

```python
import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, s, y, g, x = sp.symbols('t s y g x')
# ---------- Part A: the commutator defect X(v) = A(Av + c*v) - c*Av (u = 1) ----------
pi = t*(t - 1)*(t - 2)
Z0 = sp.integrate(pi.subs(t, s), (s, 0, t))
H0 = sp.integrate(s*pi.subs(t, s), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
rep("A1 int Z0 + H0 = t Z0 and H0(2) = -4/15", sp.expand(J3 + H0 - t*Z0) == 0 and H0.subs(t, 2) == R(-4, 15))
n = 7
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = sp.Symbol('a%d%d' % (i + 1, j + 1))
c = sp.Matrix(sp.symbols('c1:8'))
v = sp.Matrix([0]*5 + list(sp.symbols('v6 v7')))
had = lambda p, q: sp.Matrix([p[i]*q[i] for i in range(n)])
X = (A*(A*v + had(c, v)) - had(c, A*v)).applyfunc(sp.expand)
rep("A2 v = 0 on stages <= 5: X(v) = 0 on stages <= 6 and X(v)_7 = a76 (c6 - c7) v6",
    all(X[i] == 0 for i in range(6)) and sp.expand(X[6] - A[6, 5]*(c[5] - c[6])*v[5]) == 0)
# ---------- Part B: rows at u = 1, T = {2}, psi = Y_5 = 0 ----------
Y, x3, x4, x5, x6 = sp.symbols('Y x3 x4 x5 x6')
P = lambda w: -w**2*(w - 2)/2
def rowsys(w, node6):      # (U1), (U2), (U4), (U3); columns 3 (node 1), 4, 5 (node 2), 6 (node6)
    m = x4 + x5
    return [Y + x3 + 2*m + node6*x6 - w**2/2,
            R(2, 3)*Y + x3 + 4*m + node6**2*x6 - w**3/3,
            (2 - w)/2*Y + x3 + 8*m + node6**3*x6 - w**4/4,
            (w - 1)*Y + (x3/2 - 2*x4 + 0*x5 + P(node6)*x6)]
sol = sp.solve([e.subs({Y: 0, x6: 0}) for e in rowsys(sp.Integer(2), g)], [x3, x4, x5], dict=True)
rep("B1 a row on columns 2..5 at node 2 with Y = 0 is row 5 = (0, 4/3, 1/3, 0)",
    len(sol) == 1 and sol[0] == {x3: R(4, 3), x4: R(1, 3), x5: 0}, str(sol))
V = sp.Matrix([[1, 2, g], [1, 4, g**2], [1, 8, g**3]])
rep("B2 det[(1,1,1),(2,4,8),(g,g^2,g^3)] = 2 g (g-1)(g-2)", sp.expand(V.det() - 2*g*(g - 1)*(g - 2)) == 0)
sol7 = sp.solve([e.subs(Y, 0) for e in rowsys(y, y)], [x3, x4, x5, x6], dict=True)
good = len(sol7) == 1
r7 = sol7[0] if good else {}
rep("B3 pattern (iii): row 7 (node y, Y_7 = 0) is unique, a76 = y(y-2)/(4(y-1))",
    good and sp.simplify(r7[x6] - y*(y - 2)/(4*(y - 1))) == 0)
if good:
    d7 = r7[x6]*y*pi.subs(t, y) - H0.subs(t, y)          # d at stage 7
    n5 = (R(4, 3) + 16*R(1, 3) - R(32, 5))/(-H0.subs(t, 2))   # d-coefficient of d_5, from stage 5
    e1 = r7[x3] + 16*(r7[x4] + r7[x5]) + y**4*r7[x6] - y**5/5 - n5*d7
    nq = (R(4, 3)*R(1, 2) + R(1, 3)*2*(-2))/(-H0.subs(t, 2))  # d-coefficient of A(cY), from stage 5
    e2 = r7[x3]/2 - 4*r7[x4] + y*P(y)*r7[x6] - nq*d7
    rep("B4 the level-5 conditions on row 7 from d_5 and A(cY) are identities (n = 1, n' = -5/2)",
        n5 == 1 and nq == R(-5, 2) and sp.simplify(e1) == 0 and sp.simplify(e2) == 0)
else:
    rep("B4 not applicable (B3 failed)", False)
# ---------- Part C: (TT) and the frame ----------
basis = [(t - 1)*t**k for k in range(3)]
ev = lambda z: [b.subs(t, z) for b in basis]
In = lambda z: [sp.integrate(b, (t, z, 1)) for b in basis]
det = sp.factor(sp.Matrix([ev(x), In(x), In(y)]).det())
tgt = (1 - x)**4*(y - x)**2*(1 - y)**2/24
rep("C1 on cubics vanishing at 1: det(ev_x, I_x, I_y) = +-(1-x)^4 (y-x)^2 (1-y)^2/24",
    sp.expand(det - tgt) == 0 or sp.expand(det + tgt) == 0, "det = %s" % det)
nodes = [R(0), R(1, 7), R(2, 5), R(3, 4), R(-1, 3), R(5, 9)]
w6 = [1/sp.prod([xi - xj for xj in nodes if xj != xi]) for xi in nodes]
mom = [sum(wi*xi**k for wi, xi in zip(w6, nodes)) for k in range(6)]
rep("C2 six-point measure 1/Pi': moments 0 for k <= 4 and 1 for k = 5 (one exact example)",
    mom[:5] == [0]*5 and mom[5] == 1)
if all(ok):
    print("VERDICT: the identities of Lemma 162.1, Remark 162.2 and part W-R8 are confirmed, EXACT "
          "(A2, B1-B4, C1 symbolic; C2 on one rational example).")
else:
    print("VERDICT: an identity FAILED; see the FAIL line.")
print("NOT tested: the hand arguments, and the inputs 13A, 26A, 27A, 152.1, 153A, (S1), (star), BW.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EX (153), EY (154), EZ (155), FA (156), FB (157), FC (158), FD (159), FE (160) and FF (161)** stay as proposed and are not re-issued.


---

<!-- session 163, 2026-12-27 23:48, 16 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FG was given to me. Nothing below uses them. Nothing was run by me.

**Established before this session (unchanged).** Under D(1) every row of the master table is empty except three finite tests:
- row 22, leaf (I5), piece t = 8: the test of 156A, empty on numbers; FA or EY unrun;
- (F2-i), frame A (M = 8, 12 ∉ T): FB unrun;
- (F2-ii), leaf (R-I) with 12 ∉ T: the system (E0), (E1), (E2); FD or FE unrun.

Frame A and (R-I) are one system on the U-side (160.1).

**What this session changed.**
- **Session 162 refereed, stands** (section 2): Lemma 162.1 (a) to (d), Remark 162.2 and the ledger of W-R8.
- **The hand decision of (E0) to (E2) planned for this session was not reached.** It is reduced to one sign statement on one labelling, with margins 0.028 and 0.011 on hand numbers. A rigorous hand proof would need certified root enclosures on a fine grid, so Script FH decides it.
- **Lemma 163.1 [PROOF].** Every quartic of the pencil m = N − sC has four simple real roots: one in each of the three gaps between consecutive roots of D̃ = D(1 − t), and one outside them. Each root is increasing in the level c = D/D̃.
- **Lemma 163.2 [PROOF].** With γ < δ the roots of W, a = y_2, b = y_1:
  - (E1) ⟺ (2a − 3γ)(3δ − 2a) = a²/2;
  - (E2) ⟺ (3δ − 2b − 1)(1 + 2b − 3γ) = (1 − b)²/2.

  Hence 3γ/2 < a < 3δ/2 and (3γ − 1)/2 < b < (3δ − 1)/2, plus two discriminant conditions.
- **Theorem 163A [PROOF, with hand numbers: the root table of 3.1 to four digits; smallest margin 0.034].** Of the twelve ways to split the four sorted roots ρ_1 < ρ_2 < ρ_3 < ρ_4 into (γ, δ) and (a, b), ten are empty. A solution of (E0) to (E2) must be interlaced:
  - L_II: γ < b < δ < a, or
  - L_I: b < γ < a < δ, the mirror image of L_II under t ↦ 1 − t.

  For (R-I): the nodes satisfy γ < y_1 < δ < y_2 or y_1 < γ < y_2 < δ.
- **Proposition 163.3.** On L_II put e_1 = (2a − 3γ)(3δ − 2a) − a²/2.
  - [PROOF, hand numbers] e_1 < 0 for c ≥ 5 and for c ≤ −1.
  - [NEEDS COMPUTATION] e_1 < 0 on the rest of L_II. Hand samples: −0.160 at c = −1, −0.034 at −0.1, −0.0285 at 0, −0.039 at 0.09, −0.091 at 1/5.
  - On hand samples the second equation is also never zero on L_II: e_2 ≥ +0.011, smallest at m = D̃.
  - If e_1 < 0 on all of L_II, then (E1) fails on L_II and (E2) fails on L_I, so (E0) to (E2) has no real solution. That would close leaf (R-I) and frame A.
- **Session 159's sketch** ("(E1) and (E2) vanish near λ = −0.1 and 1.07") is not reproduced. Near λ = −0.1 I find e_1 = +0.012 on L_I and −0.039 on L_II: near-misses, not zeros.
- **Script FH [NEEDS COMPUTATION]** decides (E0) to (E2) exactly, by a route independent of FB, FD and FE. It also lists every real solution of (E0)+(E1) with its labelling, and tests 163.1, 163A and 163.3 on a grid.

**Leaf (R-I), 12 ∉ T, to carry** (M = 2, m = 2; T on nodes γ ≠ δ).
- Z′ = ∅; T = S = {2, 3, 4, 5, 8, 9, 10, 11}; U = {1, 6, 7, 12} on 0, y_2, y_1, 1; six distinct node values.
- 𝒩 = b∘D_4; Δ_2 = α·b∘τ; N_5 = b∘τ∘P_1(c); E_5 = P_5(c) ⊕ 𝒟. Stages 10, 11 lie in different classes. D(y_1)D(y_2) ≠ 0.
- W = t² − e_1t + e_2 = (t − γ)(t − δ).
- (E0) W·(t − y_1)(t − y_2) = N − sC, with N = t⁴ − (5/3)t² + (20/21)t − 5/42, C = (t − 1/2)(t² − t + 1/7), s the sum of the four roots.
- (E1) 3y_2² − 4e_1y_2 + 6e_2 = 0.
- (E2) 1 + 2y_1 + 3y_1² − 2e_1 − 4e_1y_1 + 6e_2 = 0.
- (E3), (E4) follow (160.1).
- New: only L_I and L_II remain (163A).

**Frame A (M = 8, 12 ∉ T), to carry.** Z′ = ∅; T = S on eight nodes; U = {1, e, e′, 12} on 0, x, y, 1; Q·(t − x)(t − y) = N − sC; (i) ∫_0^x tQ = 0; (ii) may be replaced by ∫_y^1 (1 − t)Q = 0. This is (E0) to (E2) with W = Q, a = x, b = y. The roots of Q are real by 163.1 and may be 0 or 1; 163A covers that.

**Frame of (I5), t = 8, to carry.**
- T = {2, 3, 4, r, 8, 11}; U = {1, u_1, 7, 9, 10, 12} on 0, p, q, w, y, 1; y = (1 + w)/2.
- S(w) = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 = 0.
- λ = D(w)/(D(w) − D̃(w)); p + q = (20 − 4λ)/9 − (1 + 3w)/2; pq = (5 − 4λ)/(63w(1 + w)).
- Test (156A): the forms (L1), (L2), (L4) of 140A, (L3): Q(y)D(w) + 2Q(w)D(y) = 0 and (L5): (1 − q)(q − w)Q(q)D(y) = (1 − y)²Q(y)D(q) have rank ≤ 2. FA decides.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | t ≤ 7 and t = 9 empty by proof; t = 8 reduced (156A), empty on numbers; FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-i): 12 ∈ T proved; 12 ∉ T on (E0) to (E2). (F2-ii): only (R-I) with 12 ∉ T, on (E0) to (E2). (F2-iii): settled (161A). (E0) to (E2): ten of twelve labellings empty by proof (163A); the last sign on FH, or FB, FD, FE |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in 160; final in the last two sessions |
| 9 (W) | W1 (149), W2 (150), W-R8 (162) written |

**Plan** (about 23 sessions left).
- 164: (I5), t = 8, by hand at the two real roots of S, with error bounds. Stop after one session if the margins do not allow it.
- 165 to 167: write-up of rows 21 and 22 and of the H results (157 to 163).
- 168 onwards: re-proofs of inputs that are not visible ((S1) of row 8, 69A′).
- The last two sessions: synthesis G in full.

**Where session 164 starts.**
1. If outputs of EX to FH are given, read them first. FH's verdict and its Part D table settle (R-I) and frame A.
2. Referee 163.1, 163.2 and the six cases of 163A. The numbers to recheck are the root table, D(0.3), D(0.7), D(0.638), D(0.362).
3. Then (I5), t = 8.

```json
{"session": 163,
 "item": "R+H: referee of 162; the system (E0)-(E2) of leaf (R-I) and frame A (rows 2/3, citations (F2-i), (F2-ii))",
 "verdict": "Session 162 refereed, stands (162.1 a-d incl. the case a_76 = 0 and the Vandermonde step, 162.2, the ledger of W-R8). Rows 2/3, leaf (R-I) with 12 not in T and frame A, system (E0)-(E2): NOT decided by hand; reduced to one sign statement. Lemma 163.1 (proof): every quartic N - sC of the pencil has four simple real roots, one in each gap between consecutive roots of D(1-t) and one outside, each increasing in the level c = D/D(1-t). Lemma 163.2 (proof): (E1) <=> (2a-3gamma)(3delta-2a) = a^2/2 and (E2) <=> (3delta-2b-1)(1+2b-3gamma) = (1-b)^2/2 (a = y_2, b = y_1, gamma < delta the roots of W), hence 3gamma/2 < a < 3delta/2, (3gamma-1)/2 < b < (3delta-1)/2 and two discriminant conditions. Theorem 163A (proof with hand numbers, smallest margin 0.034): of the twelve labellings of the four sorted roots, ten are empty; a solution must be interlaced, L_II: gamma < b < delta < a, or its mirror image L_I: b < gamma < a < delta. Proposition 163.3: on L_II e_1 < 0 for c >= 5 and c <= -1 (proof); on the rest hand samples give e_1 <= -0.028 and e_2 >= +0.011, never zero (NEEDS COMPUTATION). If e_1 < 0 on L_II, (R-I) and frame A are empty. Session 159's sketch of zeros near lambda = -0.1 and 1.07 not reproduced: near-misses of size 0.012. Script FH decides exactly (three resultants in one node, gcd, fallback at 50 digits), lists every real solution of (E0)+(E1) with its labelling, and tests 163.1, 163A, 163.3 on a grid; not run. Unchanged: row 22 leaf (I5), t = 8 (FA or EY unrun). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 162",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "in progress: row 22 residual (I5); t <= 7 (155A) and t = 9 (154C) empty by proof; t = 8 reduced to the finite test of 156A, empty on numbers; exact certificate FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160 (short form); final in the last two sessions",
  "H": "in progress: (F2-i) M >= 8: 12 in T proved (157A), 12 not in T = frame A on (E0)-(E2). (F2-ii) M = 2, m = 2: structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty (159A); with 12 not in T on (E0)-(E2). (E0)-(E2): ten of twelve labellings empty by proof (163A); the interlaced pair L_I/L_II rests on one sign, e_1 < 0 on L_II (hand samples: margin 0.028; FH, or FB, FD, FE, all unrun). (F2-iii) M = 2, m >= 3: settled by proof (161A; uses 69A' as cited). Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); row 8 chain re-read and shortened (162, refereed 163): patterns (i),(ii) by proof from visible text, (iii) on (S1), (star), BW, none visible",
  "W": "in progress: W1 (149), W2 (150), W-R8 (162) written; rows 21/22 and the H results to come"},
 "next": "R (referee 163.1, 163.2, 163A) and E: (I5), t = 8, by hand with error bounds, unless script outputs are given: then read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 162.1 [CHECKED]** (u = 1).

- *(a)* In (i) and (iii) stage 5 is weighted at node 2 ≠ γ, so q_5 = 0, ψ = 0 and row 5 = (0, 4/3, 1/3).
  - If c_6 = 2, stage 6 is not f. It is then weighted in both patterns, at a node ≠ γ, so Y_6 = 0.
  - 27A(iv) at w = 2 gives (2 + ψ)x_5 = 0, so x_5 = 0. Then Y = 6m − 2 = 0 gives x_4 = 1/3 and x_3 = 4 − 8/3 = 4/3. That is row 5. ✓
  - So c_6 ∉ {0, 1, 2}, f = 6 and Y_6 = P(c_6) ≠ 0.
- *(b)* X(v³) has degree ≤ 5 and interpretation 0, and it vanishes on stages ≤ 6. D_5 = 𝒴 ⊕ ℝd, since 𝒴 has dimension 4 (q ≠ 0 at stages 3, 4, 6 on three nodes; q_2 = 0). Stage 5 gives n·4/15 = 0, stage 2 gives g_0 = 0, and stages 3, 4, 6 give g = 0. ✓
- *(c)* (Av³)_j = 0 for j ≤ 6 and (c∘v³)_6 = c_6v_6, so X(v³)_7 = a_76(c_6 − c_7)v_6 with v_6 = π(c_6) ≠ 0. ✓ The case a_76 = 0:
  - node 0 gives row 1;
  - node 1 gives (1/(2a), 0, 0, 0) = row 3;
  - node 2 gives row 5;
  - any other node w gives Y_7 = P(w) ≠ 0, a weighted carrier, so w = γ. In (iii) γ = 1 ≠ w. In (i) the row is the unique row at node c_6 on columns 2 to 5, which is row 6.

  All four contradict Lemma 6. ✓
- *(d)* The difference system is right, because column 6 is off T and contributes c_6^k x_6. The determinant is 2g(g − 1)(g − 2). In (iii) I re-derived the elimination: y(y − 1)(y − 2)x_6 = y⁴/4 − y³ + y² = y²(y − 2)²/4. ✓

No error.

**Remark 162.2 and W-R8.** The d-coefficients 1 and −5/2 at stage 5 were recomputed. The ledger of W-R8 is accurate: patterns (i) and (ii) from visible text; pattern (iii) on (S1), (★) and BW. Script FG, read as text: no error found; not run.

## 3. Work

### 3.0 Setting

The system (E0) to (E2) as in the STATE. Write a = y_2, b = y_1, and γ < δ for the roots of W. Then γ, δ, a, b are the four roots of m = N − sC, with a, b ∉ {0, 1}. In frame A, γ or δ may be 0 or 1.

- D̃ = D(1 − t) = D + (4/9)C, so m = (1 − λ)D + λD̃ with s = (20 − 4λ)/9.
- The *level* of a root is c = D/D̃ = λ/(λ − 1).
- The *mirror* t ↦ 1 − t sends λ ↦ 1 − λ and c ↦ 1/c. It sends (γ, δ, a, b) to (1 − δ, 1 − γ, 1 − b, 1 − a) and swaps (E1) with (E2). The swap was checked in session 159 and again here: (E2) is (E1) for W(1 − r) at r = 1 − y_1.
- ξ_1 < … < ξ_4 are the roots of D, and ζ_i = 1 − ξ_{5−i} the roots of D̃: 0.0571, 0.2768, 0.5836, 0.8602.

### 3.1 Lemma 163.1 (the pencil) [PROOF; table by hand, FH A3 and B0]

**Statement.**
- (a) ζ_1 < ξ_1 < ζ_2 < ξ_2 < ζ_3 < ξ_3 < ζ_4 < ξ_4.
- (b) For every real λ ≠ 1, m has four simple real roots: r_i ∈ J_i = (ζ_i, ζ_{i+1}) for i = 1, 2, 3, and r_0 ∈ (ζ_4, ∞) ∪ (−∞, ζ_1). For λ = 1 the roots are the ζ_i. On the line λ = ∞ the pencil gives the cubic C, with roots 0.1727, 0.5, 0.8273.
- (c) Each r_i is strictly increasing in c. On the outer arc: c = 0 at ξ_4, 1/5 at t = 1, 1 at t = ∞, 5 at t = 0.

**Proof.**
- (a) Fact N puts ξ_i in (0.13, 0.15), (0.41, 0.42), (0.72, 0.73), (0.94, 0.95). So ζ_i lies in (0.05, 0.06), (0.27, 0.28), (0.58, 0.59), (0.85, 0.87).
- (b) m(ζ_i) = (1 − λ)D(ζ_i), and D alternates in sign along ζ_1, …, ζ_4 by (a). So each J_i holds an odd number of roots, hence exactly one. The fourth root is real, is not a ζ_i, and cannot lie in a J_i, by parity.
- (c) On each interval between consecutive poles of φ = D/D̃ every level is taken exactly once, by (b). So φ is monotone there. It tends to −∞ at the left end: D(ζ_4) < 0 and D̃ > 0 to the right of ζ_4, and similarly at the other poles. Also φ(0) = D(0)/D(1) = 5 and φ(1) = 1/5. ∎

**Root table** (sorted roots, four digits).

| level | s | roots |
|---|---|---|
| c = ±∞ (m = D̃) | 16/9 | 0.0571, 0.2768, 0.5836, 0.8602 |
| c = −1 | 2 | 0.1175, 0.3574, 0.6426, 0.8825 |
| c = 0 (m = D) | 20/9 | 0.1398, 0.4164, 0.7232, 0.9429 |
| c = 1/5 | 7/3 | 0.1456, 0.4339, 0.7539, 1 |
| c = 1 | ∞ | 0.1727, 0.5, 0.8273 (and ∞) |
| c = 5 | 5/3 | 0, 0.2461, 0.5662, 0.8544 |

- c = −1: m = v² − v/3 + 1/42 with v = t(1 − t), so v = (1/3 ± 1/√63)/2.
- c = 5: m = t(42t³ − 70t² + 35t − 5)/42.
- c = 1/5: the mirror image of c = 5. This is the cubic 42x³ − 56x² + 21x − 2 of Appendix 4, section 6.

The sorted order is (r_1, r_2, r_3, r_0) for c < 1 and (r_0, r_1, r_2, r_3) for c > 1. So ρ_2 and ρ_3 always lie in (ζ_1, ζ_4) ⊂ (0, 1).

### 3.2 Lemma 163.2 (product form) [PROOF; FH A2]

**Statement.** Put
- e_1 := (2a − 3γ)(3δ − 2a) − a²/2,
- e_2 := (3δ − 2b − 1)(1 + 2b − 3γ) − (1 − b)²/2.

Then e_1 = −(3/2)·(left side of (E1)) and e_2 = −(3/2)·(left side of (E2)). If (E1) and (E2) hold with a ≠ 0 and b ≠ 1:
- (i) 3γ/2 < a < 3δ/2;
- (ii) (3γ − 1)/2 < b < (3δ − 1)/2;
- (iii) (2γ − δ)(γ − 2δ) ≥ 0, which for 0 < γ reads δ ≥ 2γ;
- (iv) the mirror of (iii), which for δ < 1 reads 2δ ≥ 1 + γ.

**Proof.**
- (2a − 3γ)(3δ − 2a) = −4a² + 6e_1a − 9e_2. Subtracting a²/2 gives −(3/2)(3a² − 4e_1a + 6e_2).
- e_2 is e_1 for the mirrored data, with 2(1 − b) − 3(1 − δ) = 3δ − 2b − 1 and 3(1 − γ) − 2(1 − b) = 1 + 2b − 3γ.
- (i): the product equals a²/2 > 0 and γ < δ. (ii) is its mirror.
- (iii): (E1) is the quadratic (9/2)a² − 6e_1a + 9e_2 = 0 in a. Its discriminant is 18(2γ − δ)(γ − 2δ). ∎

Two consequences are used below: γ > 0 gives a > γ, and δ < 1 gives b < δ.

### 3.3 Theorem 163A (ten labellings are empty) [PROOF, with the hand numbers of 3.1]

**Statement.** Let (E0), (E1), (E2) hold with real s, a, b ∉ {0, 1}, and let ρ_1 < ρ_2 < ρ_3 < ρ_4 be the roots of m. Then either (γ, b, δ, a) = (ρ_1, ρ_2, ρ_3, ρ_4), which is L_II, or (b, γ, a, δ) = (ρ_1, ρ_2, ρ_3, ρ_4), which is L_I.

**Proof.** By the position of T = {γ, δ}.

1. *T = {ρ_1, ρ_2}.* δ = ρ_2 < 1, so b < ρ_2, so b = ρ_1 ∈ T. ✗
2. *T = {ρ_3, ρ_4}.* γ = ρ_3 > 0, so a > ρ_3, so a = ρ_4 ∈ T. ✗
3. *T = {ρ_1, ρ_3}.* b < ρ_3 gives b = ρ_2 and a = ρ_4. This is L_II.
4. *T = {ρ_2, ρ_4}.* a > ρ_2 gives a = ρ_3 and b = ρ_1. This is L_I.
5. *T = {ρ_2, ρ_3}.* Both nodes lie in (0, 1), so (iii) and (iv) read ρ_3 ≥ 2ρ_2 and 2ρ_3 ≥ 1 + ρ_2. The case is mirror-symmetric, and the mirror swaps (iii) and (iv).
   - 0 ≤ c ≤ 1/5: ρ_3 = r_3 ≤ 0.7539 < 0.8328 ≤ 2r_2. (iii) fails.
   - 1/5 ≤ c < 1: r_3 < 0.8274 < 0.8677 ≤ 2r_2. (iii) fails.
   - c > 1 and c = ∞: mirror of the two lines above. (iv) fails.
   - c < 0. I show that (iv) fails for c ≤ −1. By the mirror, (iii) then fails for −1 ≤ c < 0.
     - Hand values: D(0.3) = −0.005074 and D(0.7) = +0.000895, so φ(0.3) ≈ −5.67. D(0.638) = +0.002867 and D(0.362) = −0.002536, so φ(0.638) ≈ −1.13.
     - For −5.67 ≤ c ≤ −1: r_2 ≥ 0.3, so (iv) needs r_3 ≥ 0.65. But r_3 ≤ r_3(−1) = 0.6426.
     - For c ≤ −5.67 < −1.13: r_3 < 0.638 < 0.6384 = (1 + ζ_2)/2 ≤ (1 + r_2)/2.
6. *T = {ρ_1, ρ_4}.* Then a, b ∈ {ρ_2, ρ_3}. Each of the two labellings is its own mirror image. I show e_1 > 0 for every level in [−∞, 1). By the mirror, e_2 > 0 for every level in (1, +∞] and for c ≤ 0. That covers all levels.
   - For c < 1: γ = r_1 ≤ 0.17268, δ = r_0 ≥ 0.86024, and a ∈ {r_2, r_3} ⊂ [0.27684, 0.82733].
   - There 2a − 3γ ≥ 0.0356 > 0 and 3δ − 2a ≥ 0.926 > 0. So e_1 is decreasing in γ and increasing in δ, and e_1 ≥ f(a) := (2a − 0.51802)(2.58072 − 2a) − a²/2.
   - f is concave, with f(0.27684) = 0.0340 and f(0.82733) = 0.710. So e_1 > 0. ✗ ∎

**Remarks.**
- A root of Q at 0 or 1 (frame A, c = 5 or c = 1/5) is covered, because the ranges are closed.
- The margins are 0.079, 0.040, about 0.007 (0.6426 against 0.65) and 0.034. The four D-values enter only through φ(0.638) > φ(0.3), that is −1.13 against −5.67.

### 3.4 Proposition 163.3 (the labelling L_II)

On L_II: γ = ρ_1, b = ρ_2, δ = ρ_3, a = ρ_4.

**(a) [PROOF, hand numbers]** e_1 < 0 on L_II for c ≥ 5 (c = ∞ included) and for c ≤ −1.
- c ≤ −1: γ ∈ [0.0571, 0.1175], δ ∈ [0.5836, 0.6426], a ∈ [0.8602, 0.8825]. If 3δ − 2a ≤ 0 then e_1 < 0. Otherwise e_1 ≤ (1.7650 − 0.1713)(1.9278 − 1.7204) − 0.8602²/2 = 0.3305 − 0.3700 < 0.
- c ≥ 5: γ ∈ [0, 0.0571], δ ∈ [0.5661, 0.5836], a ∈ [0.8544, 0.8602]. Then e_1 ≤ 1.7205·0.0420 − 0.365 < 0.

**(b) [SKETCH; NEEDS COMPUTATION: FH B3, C2, D1]** e_1 < 0 on the rest of L_II, that is for −1 < c < 1 and 1 < c < 5.

| c | −1 | −0.1 | 0 | 0.09 | 1/5 | → 1 | 5 | ±∞ |
|---|---|---|---|---|---|---|---|---|
| e_1 on L_II | −0.160 | −0.034 | −0.0285 | −0.039 | −0.091 | −∞ | −0.38 | −0.323 |
| e_2 on L_II | +0.084 | | +0.31 | | | +∞ | | +0.0110 |

- The value at c = 0 uses the roots of D to six digits: 1.466512·0.283679 − 0.444526 = −0.028507.
- The largest e_1 is near c = 0. The smallest e_2 is at m = D̃.
- The quartics at c = −0.1 (s = 24/11) and c = 0.09 (λ = −0.1, s = 34/15) were solved by hand to four digits.

**(c) Consequence.** If (b) holds, (E1) has no solution on L_II. By the mirror, (E2) has none on L_I. With 163A, (E0) to (E2) has no real solution. Leaf (R-I) with 12 ∉ T and frame A would then be empty, and with them the citations (F2-i) and (F2-ii).

**Why I stop here.**
- An interval bound on [−0.1, 0] with the endpoint roots gives e_1 ≤ +0.036. The width of 3δ − 2a times 2a − 3γ is 0.107, against a margin of 0.028. A hand proof needs about thirty certified root triples.
- Elimination by hand is no better. With s = N(a)/C(a), (E1) says that b is a common root of the cubic m/(t − a) and of a quadratic in t. The eliminant in a has degree about 20.

So the last step is left to the script.

### 3.5 What I did not do

- I did not prove (b).
- I did not work on (I5).
- 163A is a proof only as far as the four-digit root table is right; FH A3 and B0 to B2 test it.

## 4. Computations to run

**Script FH.**

*Purpose.*
- A1 to A3: the identities of 3.0 to 3.2, and the root table, exactly or to 1e-4.
- B0 to B3, on a grid of 3000 levels in double precision (tests, not proofs):
  - 163.1: four real roots, one per gap;
  - case 5 of 163A: (iii) or (iv) fails;
  - case 6 of 163A: e_1 > 0 for s > 16/9, e_2 > 0 for s < 16/9;
  - 163.3: e_1 < 0 and e_2 > 0 on L_II, with the extreme values printed.
- C0 to C2, the decision, exact. With s = N(a)/C(a) and e_2 taken from the t²-coefficient, so that no division by b occurs: K(a, b) = 0 says b is another root, and H1, H2 are (E1), (E2). The script first tests that the three resultants in b are nonzero polynomials in a, then takes their gcd. Factors dividing a(a − 1)C(a)D(a) are excluded: a ∉ {0, 1}, finite s, and D(a) ≠ 0 by 161.0.
- D1: every real solution of (E0)+(E1), with its labelling (position of a, position of b) and its value of e_2, at 50 digits.

*Confirming outcome.* ALL PASS, with the verdict line "EXACT: no common solution".

*Refuting outcomes.*
- C2 with a remaining factor and a root where both residuals are below 1e-30: a CANDIDATE for (R-I) and frame A, printed with its labelling. By 163A it must be L_I or L_II.
- FAIL B1 or B2 breaks a case of 163A.
- FAIL B3 or D1 refutes 163.3(b), not emptiness.
- FAIL B0 refutes 163.1.

*Exactness.* A1, A2 and C0 to C2 are exact. A gcd without admissible factors holds at every root, real or complex. A3, B and D are numbers.

*Expected time.* Under one minute.

```python
import sympy as sp, numpy as np, mpmath as mp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, a, b, s, g_, d_ = sp.symbols('t a b s g d')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dt = sp.expand(D.subs(t, 1 - t))
C = sp.expand((t - R(1, 2))*(t**2 - t + R(1, 7)))
N = sp.expand(D + R(20, 9)*C)
m = N - s*C
# ---------- Part A: identities ----------
rep("A1 D(1-t) = D + (4/9)C; N = t^4 - (5/3)t^2 + (20/21)t - 5/42",
    sp.expand(Dt - D - R(4, 9)*C) == 0 and sp.expand(N - (t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42))) == 0)
e1f = (2*a - 3*g_)*(3*d_ - 2*a) - a**2/2
e2f = (3*d_ - 2*b - 1)*(1 + 2*b - 3*g_) - (1 - b)**2/2
E1p = 3*a**2 - 4*(g_ + d_)*a + 6*g_*d_
E2p = 1 + 2*b + 3*b**2 - 2*(g_ + d_) - 4*(g_ + d_)*b + 6*g_*d_
rep("A2 e1 = -(3/2)(E1) and e2 = -(3/2)(E2)",
    sp.expand(e1f + R(3, 2)*E1p) == 0 and sp.expand(e2f + R(3, 2)*E2p) == 0)
tab = {R(16, 9): [.0571, .2768, .5836, .8602], R(2): [.1175, .3574, .6426, .8825],
       R(20, 9): [.1398, .4164, .7232, .9429], R(7, 3): [.1456, .4339, .7539, 1.0],
       R(5, 3): [0.0, .2461, .5662, .8544]}
good = True
for sv, want in tab.items():
    got = sorted(float(sp.re(r)) for r in sp.Poly(m.subs(s, sv), t).nroots(n=20))
    good = good and max(abs(x - y) for x, y in zip(got, want)) < 1.01e-4
rep("A3 root table of 3.1 (five levels, four digits)", good)
# ---------- Part B: grid tests of 163.1, 163A (cases 5, 6), 163.3 ----------
e1n = lambda g, d, x: (2*x - 3*g)*(3*d - 2*x) - x*x/2
e2n = lambda g, d, y: (3*d - 2*y - 1)*(1 + 2*y - 3*g) - (1 - y)**2/2
Nc = np.array([float(v) for v in sp.Poly(N, t).all_coeffs()])
Cc = np.array([0.0] + [float(v) for v in sp.Poly(C, t).all_coeffs()])
zeta = sorted(float(sp.re(r)) for r in sp.Poly(Dt, t).nroots(n=20))
slots = case5 = case6 = True; mx1, mn2, at1, at2 = -1e9, 1e9, None, None
for th in np.linspace(-1.5, 1.5, 3000):
    sv = 16/9 + np.tan(th)
    rts = np.roots(Nc - sv*Cc)
    if np.max(np.abs(rts.imag)) > 1e-7: slots = False; continue
    r = np.sort(rts.real)
    inner = [x for x in r if zeta[0] < x < zeta[3]]
    if len(inner) != 3 or any(sum(zeta[i] < x < zeta[i + 1] for x in inner) != 1 for i in range(3)): slots = False
    if r[2] >= 2*r[1] and 2*r[2] >= 1 + r[1]: case5 = False
    f = e1n if sv > 16/9 else e2n            # s > 16/9 is level c < 1
    if min(f(r[0], r[3], r[1]), f(r[0], r[3], r[2])) <= 0: case6 = False
    v1, v2 = e1n(r[0], r[2], r[3]), e2n(r[0], r[2], r[1])     # L_II: (gamma, b, delta, a) sorted
    if v1 > mx1: mx1, at1 = v1, sv
    if v2 < mn2: mn2, at2 = v2, sv
rep("B0 163.1: four real roots, one in each gap of D(1-t) (grid)", slots)
rep("B1 163A case 5: (iii) or (iv) fails for T = {rho2, rho3} (grid)", case5)
rep("B2 163A case 6: e1 > 0 (c < 1) resp. e2 > 0 (c > 1) for T = {rho1, rho4} (grid)", case6)
rep("B3 163.3: e1 < 0 and e2 > 0 on L_II (grid)", mx1 < 0 and mn2 > 0,
    "max e1 = %.5f at s = %.4f; min e2 = %.5f at s = %.4f" % (mx1, at1, mn2, at2))
# ---------- Part C: exact decision of (E0), (E1), (E2) ----------
Na, Ca, Nb, Cb = N.subs(t, a), C.subs(t, a), N.subs(t, b), C.subs(t, b)
rep("C0 gcd(N, C) = 1", sp.gcd(sp.Poly(N, t), sp.Poly(C, t)).degree() == 0)
K = sp.expand(sp.cancel((Ca*Nb - Na*Cb)/(b - a)))
sa = Na/Ca; e1s = sa - a - b; e2s = (R(3, 2)*sa - R(5, 3)) - e1s*(a + b) - a*b
H1 = sp.expand(sp.numer(sp.together(3*a**2 - 4*e1s*a + 6*e2s)))
H2 = sp.expand(sp.numer(sp.together(1 + 2*b + 3*b**2 - 2*e1s - 4*e1s*b + 6*e2s)))
R1 = sp.Poly(sp.resultant(K, H1, b), a); R2 = sp.Poly(sp.resultant(K, H2, b), a)
R3 = sp.Poly(sp.resultant(H1, H2, b), a)
indep = not (R1.is_zero or R2.is_zero or R3.is_zero)
rep("C1 the three resultants are nonzero polynomials", indep, "degrees %s %s %s" % (R1.degree(), R2.degree(), R3.degree()))
excl = sp.Poly(a*(a - 1)*Ca*D.subs(t, a), a)
adm = lambda F: [f for f, k in F.factor_list()[1] if not excl.rem(f).is_zero]
G = sp.gcd(sp.gcd(R1, R2), R3) if indep else sp.Poly(0, a)
rest = adm(G) if indep else []
exact = indep and len(rest) == 0
mp.mp.dps = 50
def config(a0):      # roots of m at s = N(a0)/C(a0); labelling of a0 and of each possible b
    s0 = mp.mpf(sp.N(Na.subs(a, a0)/Ca.subs(a, a0), 50))
    co = [mp.mpf(sp.N(v, 50)) - s0*mp.mpf(sp.N(w, 50)) for v, w in zip(sp.Poly(N, t).all_coeffs(), [0] + sp.Poly(C, t).all_coeffs())]
    rr = sorted(mp.polyroots(co, maxsteps=500, extraprec=200), key=lambda z: mp.re(z))
    allreal = max(abs(mp.im(z)) for z in rr) < mp.mpf(10)**-30
    rr = [mp.re(z) for z in rr]; ia = min(range(4), key=lambda i: abs(rr[i] - a0))
    out = []
    for ib in range(4):
        if ib == ia: continue
        T = [rr[i] for i in range(4) if i not in (ia, ib)]
        out.append((ia + 1, ib + 1, e1n(T[0], T[1], rr[ia]), e2n(T[0], T[1], rr[ib])))
    return allreal, out
cands = []
for f in rest:
    for a0 in set(f.real_roots()):
        allreal, out = config(mp.mpf(sp.N(a0, 50)))
        for (pa, pb, v1, v2) in out:
            if abs(v1) < mp.mpf(10)**-30 and abs(v2) < mp.mpf(10)**-30: cands.append((sp.N(a0, 20), pa, pb))
rep("C2 no common solution of (E0), (E1), (E2)", indep and not cands,
    "gcd without admissible factor (exact)" if exact else "admissible gcd factors of degrees %s; candidates %s" % ([f.degree() for f in rest], cands))
# ---------- Part D: every real solution of (E0)+(E1), with its labelling ----------
inter = []; cnt = 0
if indep:
    for f in adm(R1):
        for a0 in set(f.real_roots()):
            allreal, out = config(mp.mpf(sp.N(a0, 50)))
            for (pa, pb, v1, v2) in out:
                if abs(v1) < mp.mpf(10)**-30:
                    cnt += 1
                    print("   (E1)-solution: a = %s, positions (a, b) = (%d, %d), e2 = %s, all roots real: %s"
                          % (mp.nstr(mp.mpf(sp.N(a0, 50)), 15), pa, pb, mp.nstr(v2, 12), allreal), flush=True)
                    if (pa, pb) in [(4, 2), (3, 1)]: inter.append((pa, pb))
rep("D1 no real solution of (E0)+(E1) is interlaced (L_II = (4,2), L_I = (3,1)), as 163.3 predicts",
    indep and not inter, "%d real solutions listed" % cnt)
if exact:
    print("VERDICT: EXACT: (E0), (E1), (E2) have no common solution, real or complex, with a not in {0, 1}, "
          "C(a) != 0, D(a) != 0: leaf (R-I) with 12 not in T and frame A are empty on the U-side.")
elif indep and not cands:
    print("VERDICT: NUMBERS (50 digits): the gcd has an admissible factor, but at its real roots no b satisfies "
          "(E1) and (E2) together. Not an exact certificate.")
else:
    print("VERDICT: NOT DECIDED or CANDIDATE: see C1, C2.")
print("NOT tested: the hand proofs of 163.1, 163A (B0-B2 are grid tests), and the frames of (R-I) and frame A.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EX (153), EY (154), EZ (155), FA (156), FB (157), FC (158), FD (159), FE (160), FF (161) and FG (162)** stay as proposed and are not re-issued. FB, FD, FE and FH test the same variety and must agree.


---

<!-- session 164, 2026-12-28 00:02, 13 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FH was given to me. Nothing below uses them. Nothing was run by me.

**What this session changed.**
- **Session 163 refereed, stands** (section 2): 163.1, 163.2, all six cases of 163A and 163.3(a) were re-derived, including the four D-values and two lines of the root table.
- **Row 22, leaf (I5), piece t = 8: EMPTY by proof with hand numbers (Theorem 164A).** The smallest margin is 0.129 against an error below 0.002. It rests on 154B (y = (1 + w)/2, not visible to me) and on the count of real roots of S (156.1; the positive half is not re-proved here).
- **Lemma 164.1 [PROOF], new, pattern-free.** In every pattern of (I5), column u_2 gives R(u_2) in closed form (equation (L5g)). At y = (1 + w)/2 it is the (L5) of 156.2, which I could not see and have now re-derived.
- **Lemma 164.2 [CHECKED, exact by hand].** N(w)C(y) − N(y)C(w) at y = (1 + w)/2 equals (w − 1)S(w)/4704, with S the sextic of 156.1. S has exactly one negative root (Descartes).
- **Consequence.** With 154C (t = 9) and 155A (t ≤ 7), leaf (I5) is empty, so **row 22 is empty** and the master table under D(1) has no open row. What is left under D(1) is the system (E0) to (E2) behind the citations (F2-i) and (F2-ii), plus the items in "Still not exact" below.
- **Script FI [NEEDS COMPUTATION]** gives the exact certificate for 164A at every root of S, real or complex, independently of FA and EY. It also prints the pattern-free test at EN's 18 points.

**Row 22, leaf (I5): chain to carry.**
- Frame: 139.2, 139.3, 140.1 to 140.4 (visible).
- t = 9: 154C. t ≤ 7: 155.1, 155A. t = 8: 154B, 164.1, 164.2, 164A.
- Scripts, all unrun: EY, EZ, FA, FI.
- The t = 8 test in one line. Nodes 0, p, q, w, y = (1 + w)/2, 1 with S(w) = 0. Then Q(w) : Q(y) : Q(q) = C(w) : −2C(y) : −(1 − w)²C(q)/(2(1 − q)(q − w)), and ∫_0^p sQ = 0 must hold. It fails at both real roots of S in both orderings of (p, q): Θ̂ = −1.738, +0.129, +0.353, −0.368.

**Leaf (R-I), 12 ∉ T, and frame A, to carry** (unchanged from 163).
- (R-I): M = 2, m = 2, Z′ = ∅, T = S = {2, 3, 4, 5, 8, 9, 10, 11} on nodes γ < δ, U = {1, 6, 7, 12} on 0, y_2, y_1, 1.
- Frame A: M = 8, U = {1, e, e′, 12} on 0, x, y, 1, with Q in place of W.
- W = (t − γ)(t − δ), a = y_2, b = y_1.
  - (E0) W·(t − a)(t − b) = N − sC, with N = t⁴ − (5/3)t² + (20/21)t − 5/42 and C = (t − 1/2)(t² − t + 1/7).
  - (E1) (2a − 3γ)(3δ − 2a) = a²/2.
  - (E2) (3δ − 2b − 1)(1 + 2b − 3γ) = (1 − b)²/2.
- 163A: only the interlaced labellings remain, L_II: γ < b < δ < a, and its mirror L_I.
- Open sign: e_1 := (2a − 3γ)(3δ − 2a) − a²/2 < 0 on L_II for −1 < c < 5. Hand samples give at most −0.028. Scripts FH, or FB, FD, FE, decide; all unrun.

**Still not exact under D(1)** (unchanged).
- Endings on numbers: rows 7, 13, 14, 15, 16, 18.
- Row 17: exactness of AD to AF and BE not stated.
- Row 8, pattern (iii): rests on (S1), (★) and BW, none visible.
- 69A′ is used as cited.
- Butcher's bound is cited.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | settled: t ≤ 7 (155A) and t = 9 (154C) by proof; t = 8 by proof with hand numbers (164A); exact certificate FI, FA or EY unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-iii) settled (161A). (F2-i) and (F2-ii) rest on one sign (163.3(b)); FH, FB, FD, FE unrun |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in 160; final in the last two sessions |
| 9 (W) | W1, W2, W-R8 written; rows 21 and 22 and the H results to come |

**Plan** (about 20 sessions left).
- 165: referee 164; write-up of row 22 (W-R22), which is now complete.
- 166, 167: write-up of row 21 and of the H results (157 to 163).
- 168 onwards: 163.3(b) by a certified hand grid if no script output arrives; re-proofs of invisible inputs (154B, (S1) of row 8, 69A′).
- The last two sessions: synthesis G in full.

**Where session 165 starts.**
1. If outputs of EX to FI are given, read them first: FI's verdict for 164A, FH's for (E0) to (E2).
2. Referee 164.1 (the functional identity at column u_2, the three integrals) and the table of 3.4 (node sets, four values).
3. Then W-R22.

```json
{"session": 164,
 "item": "R+E: referee of 163; row 22, leaf (I5), piece t = 8",
 "verdict": "Row 22, leaf (I5), piece t = 8 (patterns (5,8),(6,8)): EMPTY by proof with hand numbers (Theorem 164A), given 154B (y = (1+w)/2) and the count of real roots of S (156.1; exactly one negative root proved here by Descartes). So leaf (I5) and row 22 are empty (with 154C, 155A); exact certificate pending (Script FI new; FA, EY unrun). Lemma 164.1 (proof, pattern-free, new): in every pattern of (I5) column u_2 gives b_11(1-gamma)R(u_2)/b_{u_2} in closed form (L5g); at y = (1+w)/2 it is (1-q)^2(q-w)/(1-w), which re-derives the invisible (L5) of 156.2. Lemma 164.2 (checked exactly by hand): the twin condition of w and (1+w)/2 is (w-1)S(w)/4704 with S the sextic of 156.1, via D(1/2+x) = E(x) - (2/9)C(x), E even, C odd. Then Q(w):Q(y):Q(q) = C(w) : -2C(y) : -(1-w)^2 C(q)/(2(1-q)(q-w)) determines Q up to scale, and (L1) int_0^p sQ = 0 becomes one scalar test Theta_hat; at the node sets {0.13542, 0.40363, 0.70182, 0.91977} and {-0.61808, 0.19096, 0.52537, 0.83957} it is -1.738, +0.129 (w > 0) and +0.353, -0.368 (w < 0) in the two orderings of (p,q); errors below 0.002. Session 163 refereed, stands (163.1, 163.2, 163A all six cases, 163.3(a); D-values and two table lines recomputed). Unchanged: rows 2/3, leaf (R-I) with 12 not in T and frame A rest on one sign (163.3(b); FH, FB, FD, FE unrun). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 163",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "settled on hand numbers: row 22 leaf (I5) empty: t <= 7 (155A) and t = 9 (154C) by proof, t = 8 by 164A (hand numbers, margin 0.129; given 154B and the real-root count of S); exact certificate FI, FA or EY unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160 (short form); final in the last two sessions",
  "H": "in progress: (F2-iii) settled by proof (161A; uses 69A' as cited). (F2-i) M >= 8: 12 in T proved (157A); 12 not in T = frame A. (F2-ii): structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty (159A). Frame A and (R-I) with 12 not in T are the system (E0)-(E2): ten of twelve labellings empty by proof (163A), the interlaced pair rests on one sign, e_1 < 0 on L_II (hand samples, margin 0.028; FH, FB, FD, FE unrun). Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); row 8 chain re-read and shortened (162): patterns (i),(ii) by proof from visible text, (iii) on (S1), (star), BW, none visible",
  "W": "in progress: W1 (149), W2 (150), W-R8 (162) written; W-R22 next (165), then row 21 and the H results"},
 "next": "R (referee 164.1, 164A and its table) and W: write-up of row 22; if script outputs are given, read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 163.1 [CHECKED].**
- I expanded D(1 − t) = t⁴ − (16/9)t³ + t² − (4/21)t + 1/126, so D̃ − D = (4/9)(t³ − (3/2)t² + (9/14)t − 1/14) = (4/9)C. N = D + (20/9)C has constant term 5/126 − 10/63 = −5/42.
- (b): D alternates in sign along ζ_1, …, ζ_4 by the interlacing, so each gap holds exactly one root and the fourth root is real and outside the gaps. (c): a continuous function that takes each level once on an interval is monotone; the direction at the poles is as stated.
- Table. With x = t − 1/2, D = E − (2/9)C and D̃ = E + (2/9)C, where E = x⁴ − x²/6 + 1/336 and C = x³ − (3/28)x. At c = −1, m = E = v² − v/3 + 1/42 with v = t(1 − t), which gives 0.1175, 0.3574, 0.6426, 0.8825. At c = 5, m = t(42t³ − 70t² + 35t − 5)/42. Both lines agree with the table.

**Lemma 163.2 [CHECKED].**
- (2a − 3γ)(3δ − 2a) − a²/2 = −(3/2)(3a² − 4e_1a + 6e_2).
- (E2) is (E1) for W(1 − r) at r = 1 − b; I expanded it to 1 + 2b + 3b² − 2e_1 − 4e_1b + 6e_2.
- The discriminant is 36e_1² − 162e_2 = 18(2γ − δ)(γ − 2δ).
- (i) follows because the two factors have a positive product and γ < δ.

**Theorem 163A [CHECKED], all six cases.**
- Cases 1 to 4 use only "γ > 0 ⇒ a > γ", "δ < 1 ⇒ b < δ" and ρ_2, ρ_3 ∈ (0, 1).
- Case 5: D(0.3) = −0.005074, D(0.7) = +0.000894, D(0.638) = +0.002867 and D(0.362) = −0.002536 were recomputed, giving φ(0.3) = −5.67 and φ(0.638) = −1.13. For c ≤ −5.67 the bound r_3 < 0.638 is far from tight, since r_3 is then close to ζ_3.
- Case 6: f(0.27684) = 0.0339 and f(0.82733) = 0.7103 were recomputed; f is concave.

**Proposition 163.3(a) [CHECKED]:** 0.3305 − 0.3700 < 0 and 0.0723 − 0.365 < 0. Part (b) stays [NEEDS COMPUTATION]. Script FH, read as text: no error found; not run.

No error.

## 3. Work

### 3.0 Setting and inputs

(I5) as in 140's 3.0: U = {1, u_1, u_2, u_3, 10, 12} on nodes 0, p, q, w, y, 1; S = {g, 11} at node γ; τ = Q(c) on T. Piece t = 8: T = {2, 3, 4, r, 8, 11}, u_1 ∈ {5, 6}, u_2 = 7, u_3 = 9.

Visible inputs:
- 139.1 and 139.2(e): for j ∈ U∖{12}, G_j = (ℓ_0 + ℓ_1c_j)R(j) as functionals on cubics, where G_j = Σ_{l∈B, l>j} b_la_{lj}ev_{c_l} − b_jI_{c_j};
- 140.2: b_j(c_j − 1)Π_{U′}′(c_j)D(c_j) = λc_0 ≠ 0 at the nodes p, q, w, y;
- 140.3: (L1) ∫_0^p sQ = 0;
- 140.4(a): R(j)Q(c_j)Π_{U′}′(c_j) = κ′ on U′;
- 140.4(b): the values of R(10) and R(u_3).

Cited, not visible: **154B** (in the patterns with t = 8, y = (1 + w)/2), refereed in sessions 155 and 156.

Notation: ξ_j := b_11(1 − γ)R(j)/b_j for j ∈ {u_2, u_3, 10}; X = 1 − q, W = 1 − w, Y = 1 − y. By 140.4(b), ξ_10 = Y²/2 and ξ_{u_3} = W²(3Y − 2W)/(2Y), because 1 + 2w − 3y = 3Y − 2W. Both are nonzero (139.2(e)).

### 3.1 Lemma 164.1 (column u_2, every pattern of (I5)) [PROOF]

**Statement.** Put B = (W − X)(2W − Y)(3Y − 2W) + (X − Y)W(2Y − W). Then

**(L5g)** 2Y·B·ξ_{u_2} = X²(W − Y)(3Y − 2W)(3X² − 4(Y + W)X + 6YW).

If y = (1 + w)/2, that is W = 2Y, then ξ_{u_3} = −(1 − w)²/2 and **ξ_{u_2} = (1 − q)²(q − w)/(1 − w)**.

**Proof.**
- The weighted off-T stages above u_2 are u_3, 10 and 12, wherever the T-stages sit: a stage of T° has zero weight, and the S-terms are inside R (139.1). So G_{u_2} = b_12a_{12,u_2}ev_1 + b_10a_{10,u_2}ev_y + b_{u_3}a_{u_3,u_2}ev_w − b_{u_2}I_q.
- Interpolating ℓ_0 + ℓ_1c linearly between the columns 10 and u_3 gives G_{u_2}/R(u_2) = ((q − w)/(y − w))·G_10/R(10) + ((y − q)/(y − w))·G_{u_3}/R(u_3).
- Apply this to k = (t − 1)(t − y)(t − w), which kills ev_1, ev_y, ev_w. Only the I-terms remain: I_q(k) = ξ_{u_2}·[((q − w)/(y − w))·I_y(k)/ξ_10 + ((y − q)/(y − w))·I_w(k)/ξ_{u_3}].
- With s = 1 − t, k = −s(Y − s)(W − s), so I_x(k) = −(Z²/12)(6YW − 4(Y + W)Z + 3Z²) with Z = 1 − x. Hence I_y(k) = −Y³(2W − Y)/12 and I_w(k) = −W³(2Y − W)/12.
- Inserting ξ_10 and ξ_{u_3} and clearing denominators gives (L5g).
- At W = 2Y: I_w(k) = 0, I_y(k) = −Y⁴/4, I_q(k) = −X²(2Y − X)²/4 and 2Y − X = q − w. The identity reads −X²(q − w)²/4 = −ξ_{u_2}(q − w)Y/2. ∎

**Checks done by hand.** At q = y, (L5g) gives ξ = Y²/2 = ξ_10. At q = w it gives ξ = W²(3Y − 2W)/(2Y) = ξ_{u_3}. Both must hold, since the identity is then that of column 10 or u_3 itself.

**Remark.** For a column j ∈ T° between u_2 and u_3 the same evaluation gives (c_j − w)I_y(k)/ξ_10 + (y − c_j)I_w(k)/ξ_{u_3} = 0. If c_8 = w (verdict of session 155), this forces I_w(k) = 0, that is W = 2Y. This is consistent with 154B, which I still cite.

### 3.2 Lemma 164.2 (the sextic) [CHECKED: exact, by hand]

**Statement.** For y = (1 + w)/2: N(w)C(y) − N(y)C(w) = (w − 1)·S(w)/4704, with S = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1. S has exactly one negative root.

**Proof.**
- With x = t − 1/2: N = E + 2C, with E and C as in section 2. So N(w)C(y) − N(y)C(w) = E(w)C(y) − E(y)C(w).
- Put 𝔛 = 2x. Then 336E = e(𝔛) = 21𝔛⁴ − 14𝔛² + 1 and 56C = c(𝔛) = 7𝔛³ − 3𝔛. Here 𝔛_w = 2w − 1 and 𝔛_y = w.
- e(2w − 1) = 8(42w⁴ − 84w³ + 56w² − 14w + 1) and c(2w − 1) = 4(14w³ − 21w² + 9w − 1).
- e(2w − 1)c(w) − e(w)c(2w − 1) = 4(294w⁷ − 735w⁶ + 539w⁵ + 35w⁴ − 210w³ + 91w² − 15w + 1) = 4(w − 1)S(w), by synthetic division with remainder 0. And 336·56/4 = 4704.
- S(−w) has the signs + + + − − − −, one change. ∎

**Positive roots.** S has five sign changes, so Descartes does not settle them. 156.1 states exactly one positive root. My samples agree: S(0.1) = −0.231, S(0.2) = −0.182, S(0.3) = −0.203, S(0.404) = +0.001, S(0.45) = 0.149, S(0.5) = 0.3125, S(0.6) = 0.534, S(0.7) = 0.689, S(0.85) = 3.31, S(1) = 20. I do not prove the count; Script FI A2 counts exactly.

### 3.3 Theorem 164A (piece t = 8) [PROOF, with the hand numbers of 3.4; given 154B and the root count of S]

**Statement.** In (I5) with t = 8:
- (a) S(w) = 0, and p + q = s − w − y, pq = (3s − 5)/(42wy), with s = N(w)/C(w);
- (b) there is κ ≠ 0 with (Q(w), Q(y), Q(q)) = κ·(C(w), −2C(y), −(1 − w)²C(q)/(2(1 − q)(q − w)));
- (c) Θ̂ = 0, where, with F(a, b) = 3p² − 4(a + b)p + 6ab,

  Θ̂ := C(w)F(y, q)/((w − y)(w − q)) − 2C(y)F(w, q)/((y − w)(y − q)) − (1 − w)²C(q)F(w, y)/(2(1 − q)(q − w)²(q − y));
- (d) at both real roots of S and in both orderings of (p, q), |Θ̂| ≥ 0.128.

So the piece is empty.

**Proof.**

(a) By 140.2, w and y are roots of one m_λ = N − sC, so N(w)C(y) = N(y)C(w). By 154B and 164.2, and since w ≠ 1, S(w) = 0. The two formulas are the coefficients of t³ and t⁰ of m_λ.

(b)
- From 140.4(a) and 140.2: R(j)Q(c_j)·λc_0 = κ′b_j(c_j − 1)D(c_j) for j ∈ {7, 9, 10}. So ξ_jQ(c_j) = κ″(c_j − 1)D(c_j) with one constant κ″.
- Insert ξ_10 = (1 − w)²/8, ξ_9 = −(1 − w)²/2 and ξ_7 = (1 − q)²(q − w)/(1 − w) (164.1). This gives Q(y) = −4κ″D(y)/(1 − w), Q(w) = 2κ″D(w)/(1 − w) and Q(q) = −κ″(1 − w)D(q)/((1 − q)(q − w)).
- At a root of m_λ, D = −(4λ/9)C, with λ ≠ 0 (140.2). So the triple is as stated, with κ = −8λκ″/(9(1 − w)).
- If κ = 0, then Q vanishes at three distinct points, so Q ≡ 0, against τ ≠ 0.

(c) Q is the quadratic through the three values of (b). Since ∫_0^p s(s − a)(s − b)ds = (p²/12)F(a, b), (L1) reads κ·(p²/12)·Θ̂ = 0, and p ≠ 0.

(d) Section 3.4. ∎

**What 164A uses of the pattern:** only y = (1 + w)/2. It uses no T-column, no T-row and none of (L2), (L4).

### 3.4 The numbers

**Roots of S.**
- Newton from 0.404 (S = 0.00107, S′ = 3.000) gives w = 0.40364; the twin residual N(w)/C(w) − N(y)/C(y) corrects it to **w = 0.40363**.
- Modulo w² = w + 1, S ≡ 644w + 398. So S((1 − √5)/2) = −0.0139, and with S′ = −311.6 the root is **w = −0.618079**.
- Checks at each root: N(w)/C(w) and N(y)/C(y) agree to 6·10⁻⁶ (set A) and 1.3·10⁻⁶ (set B). The t²-coefficient of m_λ, which was not used to get p and q, is matched to 2·10⁻⁶.

| | w | y | s | p + q | pq | {p, q} |
|---|---|---|---|---|---|---|
| A | 0.40363 | 0.701815 | 2.16064 | 1.055195 | 0.124557 | 0.135422, 0.919774 |
| B | −0.618079 | 0.190961 | 0.937820 | 1.364938 | 0.441083 | 0.525367, 0.839571 |

These are the two node sets of 156.1.

**Values of C.**
- Set A: C(w) = 0.009430, C(y) = −0.013403, C(0.135422) = −0.009397, C(0.919774) = 0.028993.
- Set B: C(w) = −1.277917, C(y) = 0.0035965, C(0.525367) = −0.0027016, C(0.839571) = 0.0027729.

**The four evaluations** (T_1, T_2, T_3 are the three terms of Θ̂).

| case | p | q | F(y,q) | F(w,q) | F(w,y) | T_1 | T_2 | T_3 | Θ̂ |
|---|---|---|---|---|---|---|---|---|---|
| A1 | 0.135422 | 0.919774 | 3.04969 | 1.56564 | 1.15586 | +0.18687 | −0.64575 | −1.27928 | **−1.7382** |
| A2 | 0.919774 | 0.135422 | 0.02792 | 0.88269 | 0.17056 | −0.00329 | +0.14010 | −0.00809 | **+0.1287** |
| B1 | 0.525367 | 0.839571 | −0.37565 | −2.75095 | 1.01743 | +0.40706 | −0.03771 | −0.01671 | **+0.3526** |
| B2 | 0.839571 | 0.525367 | 0.31095 | 0.47768 | 2.84085 | −0.42955 | +0.01270 | +0.04842 | **−0.3684** |

**Error bound.** The nodes are known to within 3·10⁻⁵. In the weakest case, A2:
- T_2 has factors 0.0134, 0.883, 0.298 and 0.566, each stable to 0.1 per cent, so T_2 = 0.1401 ± 0.0003;
- T_1 has the small factor F(y, q) = 0.0279 ± 0.0004, so T_1 = −0.0033 ± 0.0001;
- T_3 = −0.0081 ± 0.0001.

So Θ̂ ≥ 0.128 in case A2. In the other cases every term is stable to 1 per cent and |Θ̂| ≥ 0.34.

### 3.5 Remarks

- **A pattern-free test for all of (I5).** By 164.1 and 140.4, in every pattern Q(c_j) = κ″(c_j − 1)D(c_j)/ξ_j at the three columns u_2, u_3, 10, with ξ_{u_2} from (L5g). With (L1) this is one scalar condition Θ_g(p, q, w, y) = 0 on each ordered root quadruple of m_λ. It is independent of Det_A and Det_B to the extent that it uses column u_2. Script FI Part E prints it at EN's 18 points. I make no claim about its values there: (I5) is empty by 154C, 155A and 164A whatever they are.
- **Negative coordinates.** Set B has w < 0. Nothing in the frame as I see it forbids a negative node, so I did not exclude set B on that ground; the test excludes it.
- **What I did not do.** I did not re-derive 154B. I did not prove that S has one positive root. I did not touch (E0) to (E2).

## 4. Computations to run

**Script FI.**

*Purpose.*
- A1, A2: Lemma 164.2 and the real-root count of S, exact.
- A3 to A5: Lemma 164.1 ((L5g), its two limits, its form at y = (1 + w)/2) and the integral behind Θ̂, exact identities.
- B0 to B3: the decision of 164A at every root of S. p and q are the roots of t² − e_1t + e_2 with e_1, e_2 rational in w. The resultant in p of that quadratic with the numerator H of Θ̂ is a polynomial in w, and it must be coprime to S. This covers both orderings and all roots, real or complex.
- C1: the table of 3.4 at 50 digits.
- E: Θ_g at EN's 18 points (information only; not part of the verdict).

*Confirming outcome.* ALL PASS with the verdict "EXACT".

*Refuting outcomes.*
- FAIL A1 or A2: S or its root count is wrong, and 164A loses (a) or its completeness.
- FAIL A3 or A4: Lemma 164.1 is wrong.
- FAIL B3: either the resultant is zero (the test is not independent) or S shares a factor with it. C1 then says whether a real root is a survivor of (L1), (L3), (L5); such a point is a candidate for (I5) with t = 8 and needs (L2), (L4).
- FAIL C1: my hand table is wrong.

*Exactness.* A and B are exact. C and E are numbers.

*Expected time.* Under two minutes.

```python
import sympy as sp, mpmath as mp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, w, y, p, q = sp.symbols('t w y p q')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
C = sp.expand((t - R(1, 2))*(t**2 - t + R(1, 7)))
N = sp.expand(D + R(20, 9)*C)
Cf = lambda x: C.subs(t, x); Nf = lambda x: N.subs(t, x); Df = lambda x: D.subs(t, x)
S = sp.Poly(294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1, w)
yw = (1 + w)/2
# ---------- Part A: identities ----------
tw = sp.Poly(sp.expand(Nf(w)*Cf(yw) - Nf(yw)*Cf(w)), w)
qt, rm = sp.div(tw, sp.Poly(w - 1, w)*S)
rep("A1 twin condition of w and (1+w)/2 equals const*(w-1)*S(w)", rm.is_zero and qt.degree() == 0, "const = %s" % qt.as_expr())
rep("A2 S has exactly two real roots, one in (-1,0) and one in (0,1)",
    S.count_roots() == 2 and S.count_roots(-1, 0) == 1 and S.count_roots(0, 1) == 1,
    "degrees of the factors of S: %s" % [f.degree() for f, k in S.factor_list()[1]])
kk = sp.expand((t - 1)*(t - y)*(t - w))
I = lambda x: sp.integrate(kk, (t, x, 1))
Y, W, X = 1 - y, 1 - w, 1 - q
xi10 = Y**2/2; xi9 = W**2*(3*Y - 2*W)/(2*Y)
Bq = (W - X)*(2*W - Y)*(3*Y - 2*W) + (X - Y)*W*(2*Y - W)
xi7 = X**2*(W - Y)*(3*Y - 2*W)*(3*X**2 - 4*(Y + W)*X + 6*Y*W)/(2*Y*Bq)
rhs = xi7*((q - w)/(y - w)*I(y)/xi10 + (y - q)/(y - w)*I(w)/xi9)
rep("A3 (L5g): I_q(k) = xi7*[(q-w)I_y(k)/xi10 + (y-q)I_w(k)/xi9]/(y-w)", sp.simplify(I(q) - rhs) == 0)
rep("A4 xi7 = xi10 at q = y, xi7 = xi9 at q = w; at y = (1+w)/2: xi7 = (1-q)^2(q-w)/(1-w), xi9 = -(1-w)^2/2",
    sp.simplify(xi7.subs(q, y) - xi10) == 0 and sp.simplify(xi7.subs(q, w) - xi9) == 0
    and sp.simplify(xi7.subs(y, yw) - (1 - q)**2*(q - w)/(1 - w)) == 0 and sp.simplify(xi9.subs(y, yw) + (1 - w)**2/2) == 0)
F = lambda a, b: 3*p**2 - 4*(a + b)*p + 6*a*b
def terms(vw, vy, vq):
    return [vw*F(y, q)/((w - y)*(w - q)), vy*F(w, q)/((y - w)*(y - q)), vq*F(w, y)/((q - w)*(q - y))]
va, vb, vc = sp.symbols('va vb vc')
Qs = va*(t - y)*(t - q)/((w - y)*(w - q)) + vb*(t - w)*(t - q)/((y - w)*(y - q)) + vc*(t - w)*(t - y)/((q - w)*(q - y))
rep("A5 int_0^p s Q*(s) ds = (p^2/12)*Theta for the interpolant Q* through (w,va),(y,vb),(q,vc)",
    sp.simplify(sp.integrate(sp.expand(t*Qs), (t, 0, p)) - p**2/12*sum(terms(va, vb, vc))) == 0)
hand = terms(Cf(w), -2*Cf(y), -(1 - w)**2*Cf(q)/(2*(1 - q)*(q - w)))      # Theta_hat of 164A (uses y = (1+w)/2)
gen = terms((w - 1)*Df(w)/xi9, (y - 1)*Df(y)/xi10, (q - 1)*Df(q)/xi7)     # pattern-free Theta_g
handD = terms(Df(w), -2*Df(y), -(1 - w)**2*Df(q)/(2*(1 - q)*(q - w)))
rep("A6 Theta_g at y = (1+w)/2 equals (2/(1-w)) * Theta_hat with D in place of C",
    sp.simplify((sum(gen) - 2/(1 - w)*sum(handD)).subs(y, yw)) == 0)
# ---------- Part B: exact decision at every root of S ----------
H = (-2*Cf(w)*F(y, q)*(q - w)*(q - y)*(1 - q) - 4*Cf(y)*F(w, q)*(q - w)**2*(1 - q)
     - (1 - w)**2*Cf(q)*F(w, y)*(w - y))
common = 2*(w - y)*(q - w)**2*(q - y)*(1 - q)
rep("B0 H = Theta_hat * 2(w-y)(q-w)^2(q-y)(1-q)", sp.simplify(H - sum(hand)*common) == 0)
sN = Nf(w)/Cf(w); e1 = sp.cancel(sN - w - yw); e2 = sp.cancel((3*sN - 5)/(42*w*yw))
rep("B1 gcd(S, w(1+w)C(w)) = 1", sp.gcd(S, sp.Poly(sp.expand(w*(1 + w)*Cf(w)), w)).degree() == 0)
c2 = sp.numer(sp.cancel(w*yw + (w + yw)*e1 + e2 - (R(3, 2)*sN - R(5, 3))))
c3 = sp.numer(sp.cancel(w*yw*e1 + (w + yw)*e2 - (R(9, 14)*sN - R(20, 21))))
rep("B2 modulo S the numbers w, y, p, q are the four roots of N - sC (coefficients of t^2 and t)",
    sp.rem(sp.Poly(c2, w), S).is_zero and sp.rem(sp.Poly(c3, w), S).is_zero)
gq = sp.expand(sp.numer(sp.together(p**2 - e1*p + e2)))
H2 = sp.expand(sp.numer(sp.together(H.subs(y, yw).subs(q, e1 - p))))
Rw = sp.Poly(sp.resultant(gq, H2, p), w)
exact = (not Rw.is_zero) and sp.gcd(Rw, S).degree() == 0
rep("B3 the resultant in p of the node quadratic and H is nonzero and coprime to S", exact,
    "degree of the resultant: %s" % (Rw.degree() if not Rw.is_zero else "zero polynomial"))
# ---------- Part C: the table of 3.4 ----------
mp.mp.dps = 50
Nn = sp.lambdify(t, N, 'mpmath'); Cn = sp.lambdify(t, C, 'mpmath')
hn = sp.lambdify((p, q, w, y), sum(hand), 'mpmath')
want = {True: (-1.738, 0.129), False: (0.353, -0.368)}
good = True; small = mp.mpf(10)
for w0 in S.real_roots():
    wv = mp.mpf(sp.N(w0, 50)); yv = (1 + wv)/2; sv = Nn(wv)/Cn(wv)
    a1 = sv - wv - yv; a2 = (3*sv - 5)/(42*wv*yv); rt = mp.sqrt(a1*a1 - 4*a2)
    p1, p2 = (a1 - rt)/2, (a1 + rt)/2
    v = (hn(p1, p2, wv, yv), hn(p2, p1, wv, yv))
    print("   w = %s  y = %s  s = %s  nodes p, q = %s, %s  Theta_hat = %s, %s" % tuple(mp.nstr(z, 10) for z in (wv, yv, sv, p1, p2) + v), flush=True)
    good = good and all(abs(a - b) < 2e-3 for a, b in zip(v, want[wv > 0])); small = min(small, abs(v[0]), abs(v[1]))
rep("C1 hand table of 164A reproduced within 2e-3; smallest |Theta_hat| >= 0.12", good and small >= 0.12, "smallest = %s" % mp.nstr(small, 8))
# ---------- Part E (information only): the pattern-free test at EN's 18 points (p, q, w, y) ----------
EN = [(-0.157768708414, 0.847288759973, 0.213599683381, 0.545490770426), (0.0786243764241, 0.864201652476, 0.296429645166, 0.595265328373),
      (0.18883948778, 0.522981344037, -0.72927807977, 0.838571722578), (0.215038367969, -0.145473337264, 0.847664345492, 0.546541017263),
      (0.218317403308, -0.12043400918, 0.548866991043, 0.848489351981), (0.276085740854, 0.860093967304, 0.0561095774825, 0.583154805369),
      (0.522508389228, 0.188430707778, -0.754207855115, 0.838370226289), (0.540994580735, -0.21865179657, 0.207738966791, 0.845656591124),
      (0.574850694483, 0.0335255075726, 0.261448729648, 0.857318295785), (0.576601327188, 0.0389264319891, 0.264554955411, 0.857902430745),
      (0.611057403971, 0.097176916935, 0.86979269768, 0.320096121912), (0.677090377045, 0.90098456057, 0.129452776948, 0.386891681492),
      (0.844753066891, -0.258378536396, 0.538556265188, 0.204762450137), (0.854298223527, 0.245527668362, 0.565817188501, -0.00154724832922),
      (0.869472128709, 0.318873951411, 0.610179747507, 0.096357995422), (0.873046292833, 0.104328735411, 0.33161611525, 0.619746535769),
      (0.879918966575, 0.351285620096, 0.11464606696, 0.636696371566), (0.902552759711, 0.679496295443, 0.130099447487, 0.388648148019)]
gn = [sp.lambdify((p, q, w, y), g_, 'mpmath') for g_ in gen]
surv = 0
for pt in EN:
    tv = [g_(*[mp.mpf(z) for z in pt]) for g_ in gn]; rel = sum(tv)/sum(abs(z) for z in tv)
    surv += abs(rel) < 1e-6
    print("   INFO EN point p = %.6f q = %.6f w = %.6f y = %.6f: Theta_g / sum|terms| = %s, 2y - 1 - w = %s"
          % (pt + (mp.nstr(rel, 8), mp.nstr(2*mp.mpf(pt[3]) - 1 - mp.mpf(pt[2]), 6))), flush=True)
print("   INFO: %d of the 18 EN points pass the pattern-free test (L1),(L3),(L5g) to 1e-6 (inputs have 12 digits)" % surv, flush=True)
if exact:
    print("VERDICT: EXACT: at no root w of S, real or complex, and in neither ordering of (p, q), does Theta_hat vanish: "
          "piece t = 8 of leaf (I5) is empty, given 154B (y = (1+w)/2) and the frame of (I5).")
elif good and small >= 0.12:
    print("VERDICT: NUMBERS (50 digits) at the real roots of S only; the exact step B3 did not confirm.")
else:
    print("VERDICT: NOT DECIDED or CANDIDATE: see B3 and C1.")
print("NOT tested: 154B, the frame of (I5) (139.2, 140.1-140.4), and the functional identity behind 164.1 (only its algebra, A3-A4).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EX (153), EY (154), EZ (155), FA (156), FB (157), FC (158), FD (159), FE (160), FF (161), FG (162) and FH (163)** stay as proposed and are not re-issued. FA, EY and FI decide the same piece by different routes and must agree; FB, FD, FE and FH likewise for (E0) to (E2).


---

<!-- session 165, 2026-12-28 00:12, 10 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FI was given to me. Nothing below uses them. Nothing was run by me.

**What this session changed.**
- **Session 164 refereed, stands** (section 2). I re-derived 164.1 (the functional identity, the three integrals, (L5g) and its form at y = (1 + w)/2) and 164.2 (coefficient by coefficient). I recomputed all four rows of the table of 164A; they agree to 10⁻⁵.
- **Lemma 165.1 [PROOF], from visible text.** It re-proves 154B, 154C and 155.1/155A, which this run's prompt does not show, in one computation at columns 9 and 8:
  - (a) t = 9 is impossible;
  - (b) t ≤ 7 is impossible; the compatibility condition is 9(1 − y)(q − y)(q − w)² = 0, the condition in 155's verdict;
  - (c) t = 8 forces y = (1 + w)/2, c_8 = w and β = 1, whether stage 8 lies in T° or is g.
- **Lemma 165.2 [PROOF].** S has exactly two real roots: one negative (Descartes) and one in (0.3, 0.5), by three Taylor expansions.
- **Consequence.** The two "given" of Theorem 164A are removed. Leaf (I5) is empty by proof with hand numbers; the numbers enter only in the four values of Θ̂. Every step is visible or re-proved here, given the frame of (I5) (139.2, 139.3, 140.1 to 140.4, 141.1) and what that frame cites.
- **W-R22, part (I5), written** (section 3.3). The other parts of row 22 cannot be written from text I see (listed there).
- **Script FJ [NEEDS COMPUTATION]** checks the algebra of 165.1 and 165.2 exactly.

**Row 22, leaf (I5): chain to carry.**
- Frame: 139.2, 139.3, 140.1 to 140.4, 141.1 (visible). It cites 13A, 20.1, 20B, 69A, 136.1, 136A (Δ_2 = αρ_S) and 138.1.
- Position of t: **165.1**. Sextic: 164.2 and **165.2**. Column u_2: 164.1. Ending: 164A.
- (L5g) in short form, with X = 1 − q, W = 1 − w, Y = 1 − y: 2Y·ξ_{u_2}·[3X(W − Y) − W(4W − 5Y)] = X²(3Y − 2W)(3X² − 4(Y + W)X + 6YW).
- The t = 8 test. Nodes 0, p, q, w, y = (1 + w)/2, 1 with S(w) = 0. Then Q(w) : Q(y) : Q(q) = C(w) : −2C(y) : −(1 − w)²C(q)/(2(1 − q)(q − w)), and ∫_0^p sQ = 0 must hold. Θ̂ = −1.738, +0.129, +0.353, −0.368 at the two real roots in both orderings of (p, q).
- Scripts, all unrun: FI (exact certificate at every root of S), FJ (algebra of 165.1, 165.2), EY, EZ, FA.

**Leaf (R-I), 12 ∉ T, and frame A, to carry** (unchanged from 163).
- (R-I): M = 2, m = 2, Z′ = ∅, T = S = {2, 3, 4, 5, 8, 9, 10, 11} on nodes γ < δ, U = {1, 6, 7, 12} on 0, y_2, y_1, 1.
- Frame A: M = 8, U = {1, e, e′, 12} on 0, x, y, 1, with Q in place of W.
- W = (t − γ)(t − δ), a = y_2, b = y_1.
  - (E0) W·(t − a)(t − b) = N − sC, with N = t⁴ − (5/3)t² + (20/21)t − 5/42 and C = (t − 1/2)(t² − t + 1/7).
  - (E1) (2a − 3γ)(3δ − 2a) = a²/2.
  - (E2) (3δ − 2b − 1)(1 + 2b − 3γ) = (1 − b)²/2.
- 163A: only the interlaced labellings remain, L_II: γ < b < δ < a, and its mirror L_I.
- Open sign: e_1 := (2a − 3γ)(3δ − 2a) − a²/2 < 0 on L_II for −1 < c < 5. Hand samples give at most −0.028. Scripts FH, or FB, FD, FE, decide; all unrun.

**Still not exact under D(1)** (unchanged).
- Endings on numbers: rows 7, 13, 14, 15, 16, 18; row 22 at the four values of Θ̂ (FI B3 would make it exact).
- Row 17: exactness of AD to AF and BE not stated.
- Row 8, pattern (iii): rests on (S1), (★) and BW, none visible.
- 69A′ and 136A are used as cited. Butcher's bound is cited.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | settled: t ≤ 7 and t = 9 by proof (165.1, re-proving 155A and 154C); t = 8 by proof with hand numbers (165.1(c), 164.1, 164.2, 165.2, 164A); exact certificate FI unrun |
| 5 | not triggered; no candidate |
| 6 (H) | (F2-iii) settled (161A). (F2-i) and (F2-ii) rest on one sign (163.3(b)); FH, FB, FD, FE unrun |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in 160; final in the last two sessions |
| 9 (W) | W1, W2, W-R8, W-R22 part (I5) written |

**Plan** (about 22 sessions left).
- 166: referee 165; then 163.3(b), the one statement under D(1) that has neither a proof nor a script result, by a certified hand argument on L_II.
- 167, 168: write-up of the H results (157 to 163), whose sources are the recent verdicts and the frames carried in the STATE; re-proof of 69A′ for M = 2 if a route appears.
- 169 onwards: the rest of rows 21 and 22 only where a source can be re-proved (136A, 139A, 139B are not visible); (S1) of row 8.
- The last two sessions: synthesis G in full.

**Where session 166 starts.**
1. If outputs of EX to FJ are given, read them first: FI for 164A, FJ for 165.1 and 165.2, FH for (E0) to (E2).
2. Referee 165.1: the three equations at column 8 and the elimination to (★); the case 8 = g; the Taylor coefficients of 165.2.
3. Then 163.3(b).

```json
{"session": 165,
 "item": "R+E+W: referee of 164; row 22, leaf (I5): columns 8 and 9 re-proved; W-R22 part (I5)",
 "verdict": "Row 22, leaf (I5): now EMPTY from visible text alone (given the frame 139.2, 139.3, 140.1-140.4, 141.1 and its citations), by proof with hand numbers at four values. Session 164 refereed, stands: 164.1 (functional identity at column u_2, three integrals, (L5g)), 164.2 (expansion to (w-1)S(w)/4704) re-derived; all four rows of the table of 164A recomputed, agree to 1e-5 (Theta_hat = -1.7382, +0.1287, +0.3527, -0.3684). New Lemma 165.1 (hand proof) re-proves the invisible 154B, 154C, 155.1/155A in one computation: beta = Y/(2W-3Y) from column 9; (a) t = 9: columns 10 and g = 9 give y = 1, impossible; (b) t <= 7: Delta_2, Delta_3, RA at the weighted column 8 give xi_8 in closed form (star), and with (L5g) the compatibility condition is 9(1-y)(q-y)(q-w)^2 = 0, impossible; (c) t = 8, stage 8 in T-zero or stage 8 = g: the same equations with zero right side give (2W-3Y)(W-2Y) = 0, so y = (1+w)/2, c_8 = w, beta = 1. (L5g) simplifies: B = (W-Y)[3X(W-Y) - W(4W-5Y)]. New Lemma 165.2 (hand proof): S has exactly two real roots, one negative (Descartes) and one in (0.3,0.5) (S < 0 on [0,0.3], S' > 0 on [0.3,0.5], S > 0 on [0.5,inf) by Taylor expansions at 0.3, 1/2, 1). So Theorem 164A no longer depends on 154B or on 156.1's root count. W-R22 part (I5) written as a document part with its ledger; the rest of row 22 (12 in S; case (II); m = 4) has sources not visible (136A, 136B, 137A, 139A, 139B). Script FJ checks 165.1 and 165.2 exactly; not run. Unchanged: rows 2/3, leaf (R-I) with 12 not in T and frame A rest on one sign (163.3(b); FH, FB, FD, FE unrun). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 164",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "settled on hand numbers: row 22 leaf (I5) empty: t = 9 and t <= 7 by proof (165.1 a, b), t = 8 by 165.1(c), 164.1, 164.2, 165.2, 164A (four hand values, smallest 0.1287, error below 0.002); exact certificate FI unrun; FJ (algebra) unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160 (short form); final in the last two sessions",
  "H": "in progress: (F2-iii) settled by proof (161A; uses 69A' as cited). (F2-i) M >= 8: 12 in T proved (157A); 12 not in T = frame A. (F2-ii): structure (P) proved (158A) except leaf (R-I); (R-I) with 12 in T empty (159A). Frame A and (R-I) with 12 not in T are the system (E0)-(E2): ten of twelve labellings empty by proof (163A), the interlaced pair rests on one sign, e_1 < 0 on L_II (hand samples, margin 0.028; FH, FB, FD, FE unrun). Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); row 8 chain re-read and shortened (162): patterns (i),(ii) by proof from visible text, (iii) on (S1), (star), BW, none visible",
  "W": "in progress: W1 (149), W2 (150), W-R8 (162), W-R22 part (I5) (165) written; H results next; row 21 and the rest of row 22 need sources not visible"},
 "next": "R (referee 165.1, 165.2) and H: the sign 163.3(b) on L_II; if script outputs are given, read them first",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 164.1 [CHECKED].**
- *The identity.* By 139.1, for every column j, Ψ_φ(j) = Σ_{l∈B, l>j} b_la_{lj}φ(c_l) − b_jI_{c_j}(φ), and Ψ_φ = λ_ρ(φ)ρ_S + (ℓ_0(φ) + ℓ_1(φ)c)∘R. At j = u_2 the B-stages above are u_3, 10 and 12 in every pattern.
- *No division by R(u_2).* The interpolation ℓ_0 + ℓ_1q = ((q − w)(ℓ_0 + ℓ_1y) + (y − q)(ℓ_0 + ℓ_1w))/(y − w) gives G_{u_2} = R(u_2)·[…], with only R(10) and R(u_3) in denominators. Both are nonzero (138.1(d), 139.2(e)).
- *Integrals.* With s = 1 − t, k = −s(Y − s)(W − s) and I_x(k) = −(Z²/12)(6YW − 4(Y + W)Z + 3Z²), Z = 1 − x. I re-integrated term by term.
- *(L5g).* I_y(k)/ξ_10 = −Y(2W − Y)/6 and I_w(k)/ξ_{u_3} = −WY(2Y − W)/(6(3Y − 2W)); the bracket is −Y·B/(6(W − Y)(3Y − 2W)). (L5g) follows.
- *Addition.* B factors: **B = (W − Y)·[3X(W − Y) − W(4W − 5Y)]**. This gives the short form in the STATE.
- At W = 2Y: ξ_{u_2} = X²(2Y − X)/W = (1 − q)²(q − w)/(1 − w). ✓.

**Lemma 164.2 [CHECKED].** I expanded D(1/2 + x) = x⁴ − (2/9)x³ − x²/6 + x/42 + 1/336, so E and C are as stated and N = E + 2C. Both products e(2w − 1)c(w) and e(w)c(2w − 1) were expanded; their difference is 4(294w⁷ − 735w⁶ + 539w⁵ + 35w⁴ − 210w³ + 91w² − 15w + 1) = 4(w − 1)S(w). ✓.

**Theorem 164A [CHECKED].**
- (a): N − sC = t⁴ − st³ + (3s/2 − 5/3)t² − (9s/14 − 20/21)t + (3s − 5)/42, so the Vieta data are right.
- (b): ξ_jQ(c_j) = κ″(c_j − 1)D(c_j) from 140.4(a) and 140.2. The three values and κ = −8λκ″/(9(1 − w)) follow. If κ′ = 0, Q vanishes at q, w, y, because ξ_7, ξ_9, ξ_10 ≠ 0.
- (c): the Lagrange form and ∫_0^p s(s − a)(s − b)ds = (p²/12)F(a, b). ✓.
- (d), the table. I recomputed both node sets from w: s = 2 + E/C gives 2.16061 and 2.16064 at w and y (set A), and 0.937820 and 0.93783 (set B). I then recomputed all twelve terms.

| case | T_1 | T_2 | T_3 | Θ̂ (mine) | Θ̂ (164) |
|---|---|---|---|---|---|
| A1 | +0.18687 | −0.64576 | −1.27927 | −1.73817 | −1.7382 |
| A2 | −0.00329 | +0.14010 | −0.00809 | +0.12872 | +0.1287 |
| B1 | +0.40706 | −0.03771 | −0.01670 | +0.35265 | +0.3526 |
| B2 | −0.42955 | +0.01270 | +0.04841 | −0.36844 | −0.3684 |

No error. The two dependencies that 164 named (154B and the positive-root count of S) are removed in section 3.

## 3. Work

### 3.0 Setting

(I5) as in 139.2 and 140's 3.0.
- T = {2, 3, 4, r, t, 11} with r ∈ {5, 6} and r < t ≤ 9; S = {g, 11} at node γ ≠ 1, b_g = −b_11; T° = T∖S has zero weight.
- U = {1, u_1, u_2, u_3, 10, 12} on distinct nodes 0, p, q, w, y, 1; U∖{1} is weighted.
- R = a_11 − a_g; R(11) = R(12) = 0; R ≠ 0 at every stage of T° and at g (139.2(c)); RA = β(c − y)∘R (139.2(d)).
- Δ_2 = αρ_S and Δ_3 = a_3ρ_S + β_3R with β_3 = b_11(1 − γ)(1 + 2y − 3γ)/3 (140.4(b); I re-derived it from column 10).

Notation: Y = 1 − y, W = 1 − w, X = 1 − q, all nonzero. ρ := b_11(1 − γ) ≠ 0, and ξ_j = ρR(j)/b_j at a weighted column.

For t ≤ 8, stage 9 is u_3 (139.3). Then ξ_10 = Y²/2, ξ_9 = W²(3Y − 2W)/(2Y) ≠ 0, and a_{10,9} = b_9W²(y − w)/(b_10Y²) (141.1).

### 3.1 Lemma 165.1 (columns 9 and 8) [PROOF]

**Statement.** In (I5):
- (0) if t ≤ 8, then β = Y/(2W − 3Y);
- (a) t = 9 is impossible;
- (b) t ≤ 7 is impossible;
- (c) if t = 8, then W = 2Y, that is y = (1 + w)/2; also c_8 = w and β = 1.

**Proof.**

(0) RA at column 9: R(10)a_{10,9} = β(w − y)R(9). With R(j) = ξ_jb_j/ρ and 141.1: β = −ξ_10W²/(ξ_9Y²) = −Y/(3Y − 2W).

(a) Let t = 9. By 139.3, stage 9 is g and u_3 = 8. The weighted stages above 9 are 10, 11 and 12, and R(9) = a_{11,9}.
- Δ_2(9) = −α and b_9G_2(γ) = −b_11G_2(γ) = −α. So b_10Ya_{10,9} = −ρR(9).
- Δ_3(9) = −a_3 + β_3R(9) and b_9G_3(γ) = −a_3. So −b_10(1 − y²)a_{10,9} − ρ(1 + γ)R(9) = β_3R(9).
- Insert the first into the second: ρR(9)(y − γ) = ρR(9)(1 + 2y − 3γ)/3. Since R(g) ≠ 0, this is y = 1. ✗

(b) Let t ≤ 7. Then stage 8 is u_2, weighted, at node q; g < 8, so R(8) = a_{11,8}. Put A_9 = b_9a_{98}/b_8, A_10 = b_10a_{10,8}/b_8, ξ = ξ_8.
- Δ_2(8) = 0: −ξ − YA_10 − WA_9 + X²/2 = 0.
- Δ_3(8) = β_3R(8): −(1 + γ)ξ − (1 + y)YA_10 − (1 + w)WA_9 + X²(2 + q)/3 = ξ(1 + 2y − 3γ)/3.
- (RA)(8) = R(9)a_{98} + R(10)a_{10,8} = β(q − y)R(8): ξ_9A_9 + ξ_10A_10 = β(Y − X)ξ.

The second minus (1 + y) times the first gives 6W(W − Y)A_9 = 2Yξ − X²(3Y − 2X); γ has dropped out. Substituting A_9 and A_10 into the third, and using ξ_9 − YW/2 = W(W − Y)(Y − 2W)/(2Y):

**(★)** 2Y(2W² − YW − 3XY)·ξ = −X²(3YW + XY − 2XW)(3Y − 2W).

(L5g) of 164.1 holds at this column: 2Y[3X(W − Y) − W(4W − 5Y)]·ξ = X²(3Y − 2W)(3X² − 4(Y + W)X + 6YW). Two equations c_1ξ = d_1 and c_2ξ = d_2 need c_1d_2 = c_2d_1. I expanded both products:

c_1d_2 − c_2d_1 = 18X²Y²(3Y − 2W)·(X − Y)(X − W)².

Every factor is nonzero: X − Y = y − q, X − W = w − q, and 3Y − 2W ≠ 0 because ξ_9 ≠ 0. ✗

(c) Let t = 8, at node θ, and put X_θ = 1 − θ, Ã_9 = b_9a_{98}, Ã_10 = b_10a_{10,8}, ξ̃ = ρR(8) ≠ 0.
- *Stage 8 ∈ T°.* b_8 = 0 and ρ_S(8) = 0, so the three equations of (b) hold without their X²-terms.
- *Stage 8 = g.* Then θ = γ and R(8) = a_{11,8}. The terms b_8G_2(γ) = −α and b_8G_3(γ) = −a_3 cancel against Δ_2(8) = −α and the ρ_S-part of Δ_3(8), as in (a). The same three homogeneous equations hold.

In both cases the elimination of (b) gives ξ̃·(2W² − YW − 3X_θY) = 0, so

(i) 3X_θY = W(2W − Y).

Next, the cubic k = (t − 1)(t − y)(t − w) kills ev_1, ev_y, ev_w.
- For 8 ∈ T°: G_8 = (ℓ_0 + ℓ_1θ)R(8) (139.3) and G_8(k) = 0.
- For 8 = g: column 11 gives λ_ρ(φ) = b_12a_{12,11}φ(1) − b_11I_γ(φ). Column g then gives Σ_{l∈B, l>g} b_la_{lg}φ(c_l) + b_12a_{12,11}φ(1) = (ℓ_0 + ℓ_1γ)(φ)R(g), and the left side vanishes on k.

So (ℓ_0 + ℓ_1θ)(k) = 0 in both cases. Interpolating between columns 10 and 9 as in 164.1, this is B(X_θ) = 0, that is

(ii) 3X_θ(W − Y) = W(4W − 5Y).

Insert (i) into (ii): (2W − Y)(W − Y) = Y(4W − 5Y), that is (2W − 3Y)(W − 2Y) = 0. Since 2W ≠ 3Y, W = 2Y. Then X_θ = W, so θ = w, and β = 1 by (0). ∎

**Remarks.**
- (b) is 155A, and its compatibility condition is the one in 155's verdict. (c) is 154B. (a) is 154C. I cannot say whether session 154 treated stage 8 = g; (c) covers it, and 164A does not use c_8.
- For stage 8 = g, (c) gives γ = w: stage 9 would sit at the node of S. I did not look for a contradiction there, because 164A excludes the piece anyway.

### 3.2 Lemma 165.2 (real roots of S) [PROOF]

**Statement.** S = 294w⁶ − 441w⁵ + 98w⁴ + 133w³ − 77w² + 14w − 1 has exactly two real roots, one negative and one in (0.3, 0.5).

**Proof.**
- *w < 0:* exactly one root (164.2, Descartes).
- *w ≥ 1:* S(1 + v) = 20 + 210v + 910v² + 1995v³ + 2303v⁴ + 1323v⁵ + 294v⁶ > 0.
- *1/2 ≤ w ≤ 1:* 16·S(1/2 + v) = 5 + 49v(1 − 2v) + v³(−616 + 1568v + 7056v²) + 4704v⁶. For 0 ≤ v ≤ 0.2 the third term is at least −616·0.008 = −4.93. For 0.2 ≤ v ≤ 0.5 the bracket is at least −20.16, so the term is at least −2.52. Both exceed −5, so S > 0.
- *0.3 ≤ w ≤ 0.5:* S′(0.3 + v) = 0.72002 + v(24.542 + 37.38v − 666.4v²) + 441v⁴ + 1764v⁵. The quadratic is concave and positive at v = 0 and at v = 0.2 (value 5.362). So S′ > 0, and S(0.3) = −0.2025 < 0 < S(0.5) = 0.3125: exactly one root.
- *0 ≤ w ≤ 0.3:* S = f + g with f = −1 + 14w − 77w² + 133w³ and g = 49w⁴·h, h = 2 − 9w + 6w², decreasing here. f′ vanishes at 0.1466 (local maximum, f = −0.1834) and 0.2394 (local minimum).
  - [0, 0.2]: f ≤ −0.1834 and g ≤ 98·0.0016 = 0.1568.
  - [0.2, 0.25]: f ≤ f(0.2) = −0.216 and g ≤ 49·0.0039063·0.44 = 0.0842.
  - [0.25, 0.3]: f ≤ f(0.3) = −0.139 and g ≤ 49·0.0081·0.125 = 0.0496.

  So S < 0. ∎

The decimals at 0.3 are exact (finite decimals). Script FJ B1 to B4 checks the counts and the coefficients.

### 3.3 W-R22, part (I5): the leaf M = 1, m = 5, 12 ∉ S, case (I)

**Theorem R22-I5.** No 12-stage method of order ≥ 9 with D(1) lies in (I5). [PROOF, with four hand numbers in Step 7; cited frame below.]

**Standing inputs** (each visible in Appendix 3 C unless marked).
- F1 (20.1, 20B): τ = Q(c) on T with Q ∈ P_2; S = {g, 11} is a cancelling pair; ρ_S ∈ N_6.
- F2 (136.1, 138.1): E_5 = P_5(c) ⊕ 𝒟; N_5 = span(ρ_S, R); case (I) means |U| = ν_U = 6.
- F3 (136A, *cited, not visible*): Δ_2 = αρ_S.
- F4 (139.2): the stage layout of 3.0; 𝒩 = span(ρ_S, R, c∘R); RA = β(c − y)∘R; R ≠ 0 on T° ∪ {g}, at 10 and at u_3.
- F5 (139.1, 139.3): the column identity G_j = (ℓ_0 + ℓ_1c_j)R(j); no T°-stage between u_3 and 10.

**Proof.**

*Step 1 (the rule on U; 140.2).* The U-weights carry a rule of degree 8 on 0, p, q, w, y, 1. So p, q, w, y are the roots of m_λ = N − sC with λ ≠ 0, and b_j(c_j − 1)Π_{U′}′(c_j)D(c_j) = λc_0 ≠ 0. Two fillings:
- D and D(1 − t) are coprime: D(1 − t) − D = (4/9)C, and at the roots of C, D = E takes the values 1/336 and −1/294.
- The monic quartics orthogonal to P_2 for the weight t(1 − t) form a line, because that weight is positive on (0, 1). D and D(1 − t) lie on it, since tD ⊥ P_3.

*Step 2 (columns 10 and u_3; 140.4(b), 141.1).* ξ_10 = Y²/2, ξ_{u_3} = W²(3Y − 2W)/(2Y) ≠ 0, and a_{10,u_3} as in 3.0.

*Step 3 (position of t; 165.1).* t = 9 and t ≤ 7 are impossible. So t = 8, u_1 ∈ {5, 6}, u_2 = 7, u_3 = 9 and y = (1 + w)/2.

*Step 4 (the sextic; 164.2, 165.2).* w and y are roots of one m_λ, so N(w)C(y) = N(y)C(w), which is (w − 1)S(w)/4704 = 0. S has two real roots. They give the node sets

A: w = 0.40363, y = 0.70182, {p, q} = {0.13542, 0.91977};
B: w = −0.61808, y = 0.19096, {p, q} = {0.52537, 0.83957}.

*Step 5 (column 7; 164.1).* ξ_7 = (1 − q)²(q − w)/(1 − w), ξ_9 = −(1 − w)²/2, ξ_10 = (1 − w)²/8.

*Step 6 (Q on three nodes; 140.4(a), 140.2).* R(j)Q(c_j)Π_{U′}′(c_j) = κ′ on U′. With Step 1 and D = −(4λ/9)C on the roots: (Q(w), Q(y), Q(q)) = κ·(C(w), −2C(y), −(1 − w)²C(q)/(2(1 − q)(q − w))), with κ ≠ 0 because Q ≢ 0.

*Step 7 (row u_1; 140.3 level 4).* Every stage below u_1 lies in T ∪ {1}, where c∘(Q(c) − τ) vanishes. So ∫_0^p sQ = 0, that is Θ̂ = 0 (164A(c)). At the two node sets and both orderings, Θ̂ = −1.738, +0.129, +0.353, −0.368, with error below 0.002. ∎

**Ledger.**
- By hand, exact: Steps 1 to 6. FJ and FI A1 to A6 check their algebra.
- On numbers: the four values of Step 7 (164's table; recomputed in section 2). FI B3 gives an exact certificate at every root of S, real or complex. Until it is run, the leaf is "empty: numbers", with margin 0.127.
- Cited: 13A, the flag, 69A (r ∈ {5, 6}), 136A.
- Not used: (L2), (L4), Det_A, Det_B, EN's 18 points, any T-row.

**What I cannot write of row 22.** The pieces 12 ∈ S (136A, 136B, 137A), case (II) (139A) and case (I) with m = 4 (139B) rest on proofs I do not see. Their statements are in the master table (147's 3.1) and their verdict lines.

## 4. Computations to run

**Script FJ.**

*Purpose.* Exact checks of Lemma 165.1 (A0 to A6) and Lemma 165.2 (B1 to B4).
- A0: β from column 9.
- A1: (a), the residue −r(1 − y)/3.
- A2: (★), by solving the three linear equations.
- A3: (L5g) in the short form, from the integrals.
- A4: the compatibility polynomial.
- A5, A6: (i), (ii) and their combination for the homogeneous column.
- B1: the root counts of S on (−3, 0), (0, 3/10), (3/10, 1/2), (1/2, 3) by Sturm sequences. All real roots lie in (−3, 3), since 1 + 441/294 < 3.
- B2 to B4: the three Taylor expansions.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.* FAIL A2 or A4: part (b) of 165.1 is wrong, and with it the re-proof of 155A. FAIL A5 or A6: part (c) is wrong, and 164A again rests on 154B as cited. FAIL B1: the root count is wrong, and 164A(d) is incomplete.

*Not tested.* The frame of (I5), and that the three equations at column 8 are the right ones (their derivation from the top identity is by hand).

*Expected time.* Under 30 seconds.

```python
import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
X, Y, W, xi, A9, A10, g, Xt, t, v, w, r, a = sp.symbols('X Y W xi A9 A10 gamma Xt t v w r a')
y_, w_ = 1 - Y, 1 - W
xi10 = Y**2/2; xi9 = W**2*(3*Y - 2*W)/(2*Y); beta = Y/(2*W - 3*Y)
rep("A0 beta = -xi10 W^2/(xi9 Y^2) (RA at column 9 with 141.1)", sp.simplify(beta + xi10*W**2/(xi9*Y**2)) == 0)
# (a) t = 9: r = b11(1-gamma)R(9), a = b10 a_{10,9}; Delta_2 gives a = -r/Y
e3 = -(1 + y_)*Y*a - (1 + g)*r - r*(1 + 2*y_ - 3*g)/3
rep("A1 t = 9: the Delta_3 equation at column g = 9 reduces to -r(1-y)/3 = 0", sp.simplify(e3.subs(a, -r/Y) + r*Y/3) == 0)
def system(bw, Xn):          # bw = 1: weighted column at node 1 - Xn; bw = 0: zero-weight column, or column g
    nd = 1 - Xn
    e2 = -xi - Y*A10 - W*A9 + bw*Xn**2/2
    e3 = -(1 + g)*xi - (1 + y_)*Y*A10 - (1 + w_)*W*A9 + bw*Xn**2*(2 + nd)/3 - xi*(1 + 2*y_ - 3*g)/3
    eR = xi9*A9 + xi10*A10 - beta*(nd - y_)*xi
    return e2, e3, eR
sol = sp.solve(system(1, X), [xi, A9, A10], dict=True)[0]
c2 = 2*Y*(2*W**2 - Y*W - 3*X*Y); d2 = -X**2*(3*Y*W + X*Y - 2*X*W)*(3*Y - 2*W)
rep("A2 (star): 2Y(2W^2 - YW - 3XY) xi = -X^2 (3YW + XY - 2XW)(3Y - 2W)", sp.simplify(sol[xi]*c2 - d2) == 0)
k = sp.expand((t - 1)*(t - y_)*(t - w_))
I = lambda Z: sp.integrate(k, (t, 1 - Z, 1))
Bp = lambda Z: 3*Z*(W - Y) - W*(4*W - 5*Y)
lin = lambda Z: ((1 - Z) - w_)/(y_ - w_)*I(Y)/xi10 + (y_ - (1 - Z))/(y_ - w_)*I(W)/xi9
c1 = 2*Y*Bp(X); d1 = X**2*(3*Y - 2*W)*(3*X**2 - 4*(Y + W)*X + 6*Y*W)
rep("A3 (L5g) short form: I_q(k)*c1 = d1*[interpolated bracket], and bracket = -Y(W-Y)B'/(6(W-Y)(3Y-2W))",
    sp.simplify(I(X)*c1 - d1*lin(X)) == 0 and sp.simplify(lin(X)*6*(3*Y - 2*W) + Y*Bp(X)) == 0)
rep("A4 compatibility: c1 d2 - c2 d1 = 18 X^2 Y^2 (3Y-2W)(X-Y)(X-W)^2",
    sp.expand(c1*d2 - c2*d1 - 18*X**2*Y**2*(3*Y - 2*W)*(X - Y)*(X - W)**2) == 0)
e2, e3, eR = system(0, Xt)
s2 = sp.solve([e2, e3], [A9, A10], dict=True)[0]
rep("A5 homogeneous column: RA-equation / xi = (2W^2 - YW - 3 Xt Y)/(3(3Y-2W));  k-identity is B'(Xt) = 0",
    sp.simplify(eR.subs(s2)/xi*3*(3*Y - 2*W) - (2*W**2 - Y*W - 3*Xt*Y)) == 0
    and sp.simplify(lin(Xt)*6*(3*Y - 2*W) + Y*Bp(Xt)) == 0)
Xs = sp.solve(2*W**2 - Y*W - 3*Xt*Y, Xt)[0]
rep("A6 (i) into (ii): B'(Xt) = W(2W-3Y)(W-2Y)/Y; at W = 2Y: Xt = W and beta = 1",
    sp.simplify(Bp(Xs) - W*(2*W - 3*Y)*(W - 2*Y)/Y) == 0 and sp.simplify(Xs.subs(W, 2*Y) - 2*Y) == 0
    and sp.simplify(beta.subs(W, 2*Y) - 1) == 0)
Se = 294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1
S = sp.Poly(Se, w)
cnt = (S.count_roots(), S.count_roots(-3, 0), S.count_roots(0, R(3, 10)), S.count_roots(R(3, 10), R(1, 2)), S.count_roots(R(1, 2), 3))
rep("B1 real roots of S: 2 in all; 1 in (-3,0), 0 in [0,0.3], 1 in (0.3,0.5), 0 in [0.5,3]", cnt == (2, 1, 0, 1, 0), str(cnt))
rep("B2 16 S(1/2+v) = 4704v^6 + 7056v^5 + 1568v^4 - 616v^3 - 98v^2 + 49v + 5",
    sp.Poly(sp.expand(16*Se.subs(w, R(1, 2) + v)), v).all_coeffs() == [4704, 7056, 1568, -616, -98, 49, 5])
rep("B3 S'(0.3+v) = 1764v^5 + 441v^4 - 666.4v^3 + 37.38v^2 + 24.542v + 0.72002",
    sp.Poly(sp.expand(sp.diff(Se, w).subs(w, R(3, 10) + v)), v).all_coeffs()
    == [1764, 441, R(-3332, 5), R(1869, 50), R(12271, 500), R(36001, 50000)])
rep("B4 S(1+v) has coefficients 294, 1323, 2303, 1995, 910, 210, 20",
    sp.Poly(sp.expand(Se.subs(w, 1 + v)), v).all_coeffs() == [294, 1323, 2303, 1995, 910, 210, 20])
print("VERDICT: exact identities and exact root counts only. If ALL PASS: the algebra of Lemma 165.1 (a), (b), (c) and "
      "Lemma 165.2 is confirmed. NOT tested: the frame of (I5) and the derivation of the three column equations.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
```

**Scripts EX to FI** stay as proposed and are not re-issued. FI B3 is the exact certificate for Step 7 of Theorem R22-I5. FA and EY decide the same piece by other routes and must agree with it. FB, FD, FE and FH decide (E0) to (E2).


---

<!-- session 166, 2026-12-28 00:26, 15 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FJ was given to me. Nothing below uses them. Nothing was run by me.

**What this session changed.**
- **Session 165 refereed, stands** (section 2). One sign slip in the text of 165.1(b), no consequence.
- **The system (E0)–(E2) has no real solution, by exact hand proof (Theorem 166B).** This was the last statement under D(1) with neither a proof nor a script result (163.3(b)). The proof does not use 163A or 163.3; it re-proves them from the system as carried in the STATE.
  - Lemma 166.1 [PROOF]: root structure of the pencil; re-proves 163.1 in three lines.
  - Lemma 166.2 [PROOF]: (E1) forces γ < a and (E2) forces b < δ, so seven of the twelve labellings fall by signs. Five remain: the interlaced L_II, L_I and three nested N_1, N_2, N_3.
  - Lemma 166.3 [PROOF]: on N_1 and N_2, F_1 < 0; on N_3, F_1 > 0 (rational boxes; smallest margin 0.025).
  - **Theorem 166A [PROOF]**: G := F_1 − F_2 separates. G = h(A) − h(−B), with one rational function h, and one quintic p > 0 on [0, ∞) gives h > −1/5 on (ρ, ∞) and h < −1/5 on (0, ρ). So G > 0 on L_II and G < 0 on L_I.
- **Why 163.3(b) looked hard.** On L_II, F_1 alone comes down to 0.0190 (at the Radau nodes) and F_2 alone to −0.0074 (at the reflected nodes), at different levels. Their difference stays above 0.147 on hand samples.
- **Consequence.** Leaf (R-I) with 12 ∉ T and frame A are empty, given the reductions of sessions 157 to 160, whose proofs I cannot see. With 161A, Fang's Theorem 2 is cited nowhere under D(1), and item H no longer waits on FB, FD, FE, FH.
- **Script FK [NEEDS COMPUTATION]** checks every identity and bound of section 3 exactly and scans all twelve labellings on a grid.

**(E0)–(E2): chain to carry.**
- System: W = (t − γ)(t − δ), γ < δ; a = y_2, b = y_1.
  - (E0) W·(t − a)(t − b) = N − sC.
  - (E1) F_1 := 3a² − 4(γ + δ)a + 6γδ = 0.
  - (E2) F_2 := 3(1 − b)² − 4(2 − γ − δ)(1 − b) + 6(1 − γ)(1 − δ) = 0.
  - e_1 = −(3/2)F_1 and e_2 = −(3/2)F_2 in the notation of 163.
- Shift x = t − 1/2: N − sC = E − κĈ, with E = x⁴ − x²/6 + 1/336, Ĉ = x³ − 3x/28, κ = s − 2, ρ = √(3/28). D is κ = 2/9 and D(1 − t) is κ = −2/9.
- Roots: x_1 < −ρ < x_2 < 0 < x_3 < ρ < x_4, each increasing in κ.
- G = F_1 − F_2 = h(A) − h(−B), with A = a − 1/2, B = b − 1/2 and h = 7x² − 3x + (1 − 4x)E/Ĉ.
- 1680(h + 1/5)Ĉ = p := 5040x⁵ − 3360x⁴ + 196x³ + 260x² − 56x + 5.
- F_1 = 2(2a − 3γ)(f(a, γ) − δ), with f = a(3a − 4γ)/(2(2a − 3γ)).
- Rests on (not visible to me, each refereed once): 157.3, 157B, 158A, 159.1, 159B, 160.1, 161.0.

**Row 22, leaf (I5): chain to carry** (unchanged from 165).
- Frame: 139.2, 139.3, 140.1 to 140.4, 141.1. Position of t: 165.1. Sextic: 164.2, 165.2. Column u_2: 164.1. Ending: 164A.
- The ending is four hand values, Θ̂ = −1.738, +0.129, +0.353, −0.368. FI B3 is the exact certificate; unrun.

**Still not exact under D(1).**
- Endings on numbers: rows 7, 13, 14, 15, 16, 18; row 22 at the four values of Θ̂.
- Row 17: exactness of AD to AF and BE not stated.
- Row 8, pattern (iii): rests on (S1), (★) and BW, none visible.
- Cited: Butcher's bound; 69A′ and 136A as stated.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | settled on hand numbers (164A, 165.1, 165.2); FI unrun |
| 5 | not triggered; no candidate |
| 6 (H) | settled by proof: (F2-iii) 161A; (F2-i), (F2-ii) by 157A, 158A, 159A and 166B, given the reductions 157.3 to 160.1 |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in 160; final still to write |
| 9 (W) | W1, W2, W-R8, W-R22 part (I5) written; rows 2/3 next |

**Plan** (about 19 sessions left; three are needed).
- 167: referee 166; write W-H, the part on rows 2 and 3, as a ledger of 157 to 161 plus section 3 below in full.
- 168, 169: synthesis G in full: the master table leaf by leaf; chains for rows 2, 3, 8, 21, 22; what a complete proof still needs. Then all_settled.
- If script outputs arrive, read them first: FI, FJ, FK, then FH, FB, FD, FE, which must now all report no real solution.

**Where session 167 starts.**
1. Referee 166.2 (the two sign steps), the twelve box values of 166.3, and the expansion of G in 166A(a).
2. Then W-H.

```json
{"session": 166,
 "item": "R+H: referee of 165; the system (E0)-(E2) of leaf (R-I) and frame A (rows 2/3, citations (F2-i), (F2-ii))",
 "verdict": "Rows 2/3, leaf (R-I) with 12 not in T and frame A (M = 8): EMPTY BY EXACT HAND PROOF; the system (E0)-(E2) has no real solution in any of the twelve labellings (Theorem 166B), given the reductions 157.3, 157B, 158A, 159.1, 159B, 160.1, 161.0 (not visible, each refereed once). This settles 163.3(b) and re-proves 163.1 and 163A from the system alone. Shift x = t - 1/2: N - sC = E - kappa Chat, E = x^4 - x^2/6 + 1/336, Chat = x^3 - 3x/28, kappa = s - 2, rho = sqrt(3/28). Lemma 166.1: E'Chat - E Chat' = x^6 - (13/84)x^4 + x^2/112 + 1/3136 > 0, so for every kappa one simple root in each of (-inf,-rho), (-rho,0), (0,rho), (rho,inf), each increasing in kappa. Lemma 166.2: (E1) forces gamma < a and (E2) forces b < delta, so seven labellings fall by signs; left: interlaced L_II, L_I and nested N_1 (gamma<a<b<delta), N_2 (gamma<b<a<delta), N_3 (b<gamma<delta<a). Lemma 166.3: F_1 = 2(2a-3gamma)(f - delta), f = a(3a-4gamma)/(2(2a-3gamma)); rational boxes at kappa = -2/9, 0, 2/9 give F_1 < 0 on N_1, N_2 and F_1 > 0 on N_3 (smallest margin 0.025). Theorem 166A: with F_1 = 0 <=> (E1), F_2 = 0 <=> (E2), the difference G = F_1 - F_2 separates: G = h(A) - h(-B), A = a - 1/2, B = b - 1/2, h = 7x^2 - 3x + (1-4x)E/Chat, and 1680(h + 1/5)Chat = p = 5040x^5 - 3360x^4 + 196x^3 + 260x^2 - 56x + 5 > 0 on [0,inf) (three Taylor bounds); so h > -1/5 on (rho,inf), h < -1/5 on (0,rho), G > 0 on L_II and G < 0 on L_I. F_1 alone comes down to 0.0190 on L_II (the near-miss of 163.3); G stays above 0.147 on samples. With 161A, Fang's Theorem 2 is now cited nowhere under D(1) and item H does not wait on FB, FD, FE, FH. Session 165 refereed, stands (165.1 (0),(a),(b),(c) incl. the case 8 = g, 165.2 all coefficients); one sign slip: with the text's numbering the compatibility polynomial of 165.1(b) is -18 X^2 Y^2 (3Y-2W)(X-Y)(X-W)^2 (Script FJ numbers the pairs the other way and is right). Script FK checks section 3 exactly and scans all twelve labellings; not run. Unchanged: row 22 leaf (I5) empty on four hand values (FI unrun). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 165",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "settled on hand numbers: row 22 leaf (I5) empty (165.1, 164.1, 164.2, 165.2, 164A; four hand values, smallest 0.1287); exact certificate FI unrun; FJ (algebra) unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160; final planned for sessions 168 and 169",
  "H": "settled by proof: (F2-iii) 161A (uses 69A' as cited); (F2-i): 157A (12 in T) and frame A; (F2-ii): 158A, 159A and leaf (R-I) with 12 not in T; frame A and (R-I) are the system (E0)-(E2), empty by 166B (exact), given the reductions 157.3, 157B, 159.1, 159B, 160.1, 161.0. FK (algebra) unrun; FH, FB, FD, FE now only confirm. Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); row 8 chain re-read and shortened (162): patterns (i),(ii) by proof from visible text, (iii) on (S1), (star), BW, none visible",
  "W": "in progress: W1 (149), W2 (150), W-R8 (162), W-R22 part (I5) (165) written; W-H (rows 2/3) next; row 21 and the rest of row 22 need sources not visible"},
 "next": "R (referee 166.2, 166.3, 166A) and W-H; then G in full in 168 and 169",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 165.1 [CHECKED].**
- (0): (RA)(9) = R(10)a_{10,9}, since R(11) = R(12) = 0. With 141.1 this gives β = −ξ_10W²/(ξ_9Y²) = Y/(2W − 3Y). ✓
- (a): at column 9 = g, b_9G_r(γ) cancels the ρ_S-part of Δ_r for r = 2, 3. The two equations give y − γ = (1 + 2y − 3γ)/3, that is y = 1. ✓
- (b): I re-derived the three equations at column 8, the step 6W(W − Y)A_9 = 2Yξ − X²(3Y − 2X), the identity ξ_9 − YW/2 = W(W − Y)(Y − 2W)/(2Y), and (★).
- **[ERROR, harmless]** With the text's numbering (c_1, d_1 from (★); c_2, d_2 from (L5g)), I get c_1d_2 − c_2d_1 = **−**18X²Y²(3Y − 2W)(X − Y)(X − W)². The text has +18. Test point (X, Y, W) = (2, 1, 3): c_1 = 18, d_1 = −12, c_2 = −18, d_2 = 24, difference 216, and the formula with −18 gives 216. Script FJ numbers the two pairs the other way, so its A4 is right as written. The conclusion uses only that the factors are nonzero.
- (c): the homogeneous system gives (i) 3X_θY = W(2W − Y). The interpolation gives 3(W − Y)²X_θ = W(4W − 5Y)(W − Y), which is (ii). Together: (2W − 3Y)(W − 2Y) = 0. ✓
- Case 8 = g: columns 11 and g of 139.1 give Σ_{l∈B, l>g} b_la_{lg}φ(c_l) + b_12a_{12,11}φ(1) = (ℓ_0 + ℓ_1γ)(φ)R(g), and k kills the left side. ✓

**Lemma 165.2 [CHECKED].** I recomputed all seven coefficients of S(1 + v), of 16·S(1/2 + v) and the six of S′(0.3 + v); also S(0.3) = −0.202504, the critical points of f and the three bounds on [0, 0.3]. No error.

**W-R22 part (I5) [CHECKED]** as a ledger: Steps 1 to 7 cite what they use.

## 3. Work

### 3.0 Setting

The system (E0)–(E2) as in the STATE. From 159.1 (and 157.3 for frame A) the six nodes 0, γ, δ, a, b, 1 are distinct. So a ≠ 0, b ≠ 1, and γ, δ, a, b are the four roots of m_s = N − sC.

- ∫_0^a tW = (a²/12)F_1 and ∫_b^1 (1 − t)W = ((1 − b)²/12)F_2, by direct integration. So (E1) is F_1 = 0 and (E2) is F_2 = 0. The product forms of 163.2 are −(3/2)F_1 and −(3/2)F_2.
- With x = t − 1/2: C = Ĉ(x) = x(x² − ρ²), D = E − (2/9)Ĉ, D(1 − t) = E + (2/9)Ĉ, N = E + 2Ĉ. So m_s = E − κĈ with κ = s − 2.
- E(0) = 1/336, E(±ρ) = −1/294. So E and Ĉ have no common root, and every root x of m_s has κ = φ(x) := E(x)/Ĉ(x).
- A *labelling* says which sorted roots r_1 < r_2 < r_3 < r_4 are a and b; γ < δ are the other two. There are twelve.

### 3.1 Lemma 166.1 (roots of the pencil) [PROOF]

**(a)** E′Ĉ − EĈ′ = x⁶ − (13/84)x⁴ + x²/112 + 1/3136 > 0 for all real x.

*Proof.* (4x³ − x/3)(x³ − 3x/28) = 4x⁶ − (16/21)x⁴ + x²/28 and (x⁴ − x²/6 + 1/336)(3x² − 3/28) = 3x⁶ − (17/28)x⁴ + (3/112)x² − 1/3136. With z = x²: z(z² − (13/84)z + 1/112) + 1/3136, and the quadratic has discriminant 169/7056 − 252/7056 < 0. ∎

**(b)** For every real κ, m_s has four simple real roots x_1 < −ρ < x_2 < 0 < x_3 < ρ < x_4, and each x_i is strictly increasing in κ.

*Proof.* By (a), φ′ > 0 on each of the four intervals. Ĉ is negative on (−∞, −ρ) and (0, ρ), positive on (−ρ, 0) and (ρ, ∞). With the signs of E at 0 and ±ρ, φ runs from −∞ to +∞ on each interval. ∎

**(c)** In t-coordinates, r_1 < 1/2 − ρ < r_2 < 1/2 < r_3 < 1/2 + ρ < r_4, with 1/2 − ρ ∈ (0.172, 0.173) and 1/2 + ρ ∈ (0.827, 0.828). At three levels:

| κ | quartic | r_1 | r_2 | r_3 | r_4 |
|---|---|---|---|---|---|
| −2/9 | D(1 − t) | (0.05, 0.06) | (0.27, 0.28) | (0.58, 0.59) | (0.85, 0.87) |
| 0 | E | (0.11, 0.12) | (0.35, 0.36) | (0.64, 0.65) | (0.88, 0.89) |
| 2/9 | D | (0.13, 0.15) | (0.41, 0.42) | (0.72, 0.73) | (0.94, 0.95) |

*Proof.* Rows 1 and 3 are Fact N. Row 2: E(0.14) = +0.0000937, E(0.15) = −0.0002676, E(0.38) = −0.0002391, E(0.39) = +0.0007606. ∎

This re-proves 163.1 with κ in place of the level c.

### 3.2 Lemma 166.2 (signs) [PROOF]

**Statement.** (E1) implies γ < a. (E2) implies b < δ. So a solution has one of five labellings:

- L_II: γ < b < δ < a; L_I: b < γ < a < δ;
- N_1: γ < a < b < δ; N_2: γ < b < a < δ; N_3: b < γ < δ < a.

**Proof.**
- (E1) reads (2a − 3γ)(3δ − 2a) = a²/2 > 0. Both factors negative would give δ < γ. So 3γ/2 < a. If γ > 0 this gives a > γ. If γ ≤ 0, then γ = r_1 by 166.1(c), and a > γ again.
- (E2) reads (2β − 3δ′)(3γ′ − 2β) = β²/2 > 0 with β = 1 − b, δ′ = 1 − δ < γ′ = 1 − γ. So β > 3δ′/2. If δ′ > 0, then b < δ. If δ′ ≤ 0, then δ = r_4 and b < δ.
- The orders of (γ, δ, a, b) with γ < δ, γ < a and b < δ are the five listed. ∎

### 3.3 Lemma 166.3 (the nested labellings) [PROOF]

Put f(a, γ) = a(3a − 4γ)/(2(2a − 3γ)). Then F_1 = a(3a − 4γ) − 2δ(2a − 3γ) = 2(2a − 3γ)(f − δ).

On {a > 0, 2a > 3γ}:
- ∂f/∂γ = a²/(2a − 3γ)² > 0;
- ∂f/∂a = 3(a − γ)(a − 2γ)/(2a − 3γ)².

So for γ > 0, f(·, γ) decreases on (3γ/2, 2γ), increases after, and has minimum f(2γ, γ) = 2γ.

**Statement.** F_1 < 0 on N_1 and N_2. F_1 > 0 on N_3. So (E1) fails on all three.

**Proof.**

*Upper bound.* On a box a ∈ [a_0, a_1], γ ≤ γ_1 with 2a_0 > 3γ_1 and a_0 > 0: f ≤ max(f(a_0, γ_1), f(a_1, γ_1)).

*N_2* (γ = r_1 < 0.173, a = r_3 ∈ (0.5, 0.828), δ = r_4 > 0.827). f(0.5, 0.173) = 0.4200 and f(0.828, 0.173) = 0.6525. So f < δ, and 2a − 3γ > 0.48.

*N_1* (γ = r_1, a = r_2, δ = r_4 > 0.827). By monotonicity in κ and the table:

| κ | γ ≤ | a ∈ | 2a_0 − 3γ_1 | f at the two ends |
|---|---|---|---|---|
| ≤ −2/9 | 0.06 | (0.172, 0.28) | 0.164 | 0.1447, 0.2211 |
| [−2/9, 0] | 0.12 | (0.27, 0.36) | 0.18 | 0.2475, 0.3000 |
| ≥ 0 | 0.173 | (0.35, 0.5) | 0.181 | 0.3461, 0.4200 |

So f < 1/2 < δ and F_1 < 0.

*Lower bound.* For a ≥ a_0, γ ≥ γ_0 > 0 with a_0 ≥ 2γ_0 and a > 3γ/2: f ≥ min(f(a_0, γ_0), a_0). Indeed, if 2γ ≤ a_0, then f(a, γ) ≥ f(a_0, γ) ≥ f(a_0, γ_0); if 2γ > a_0, then f ≥ 2γ > a_0.

*N_3* (γ = r_2 < 1/2, δ = r_3, a = r_4 > 0.827, so 2a − 3γ > 0.15):

| κ | a_0 | γ_0 | f(a_0, γ_0) | δ < |
|---|---|---|---|---|
| ≤ −2/9 | 0.827 | 0.172 | 0.6515 | 0.59 |
| [−2/9, 0] | 0.85 | 0.27 | 0.7020 | 0.65 |
| [0, 2/9] | 0.88 | 0.35 | 0.7685 | 0.73 |
| ≥ 2/9 | 0.94 | 0.41 | 0.8532 | 0.828 |

In each row a_0 exceeds the bound on δ. So f > δ and F_1 > 0. ∎

All entries are values of f at finite decimals, compared with finite decimals; Script FK C2 repeats them in rationals.

### 3.4 Theorem 166A (the interlaced labellings) [PROOF]

**Statement.** Let a ≠ b be two roots of m_s, γ, δ the other two, A = a − 1/2, B = b − 1/2, and h(x) = 7x² − 3x + (1 − 4x)φ(x).
- (a) G := F_1 − F_2 = h(A) − h(−B).
- (b) 1680·(h(x) + 1/5)·Ĉ(x) = p(x) := 5040x⁵ − 3360x⁴ + 196x³ + 260x² − 56x + 5, and p > 0 on [0, ∞).
- (c) h > −1/5 on (ρ, ∞) and h < −1/5 on (0, ρ). Hence G > 0 on L_II and G < 0 on L_I, and (E1), (E2) do not hold together there.

**Proof.**

(a) The term 6γδ cancels: G = 3a² − 3β² + 8β − 6 + σ(6 − 4a − 4β), with σ = γ + δ and β = 1 − b. The sum of the roots is s, so σ = s − 1 − a + β. Since (β − a)(6 − 4a − 4β) = 6β − 6a − 4β² + 4a²,

G = 7a² − 6a − 7β² + 14β − 6 + (s − 1)(6 − 4a − 4β) = 7(a² − b²) − 6a + 1 + 2(s − 1)(1 − 2(a − b)).

Shift, with s − 1 = κ + 1: G = 7A² − (3 + 4κ)A − 7B² − (3 − 4κ)B + 2κ = [7A² − 3A + κ(1 − 4A)] + [−7B² − 3B + κ(1 + 4B)].

Now κ = φ(A) = φ(B) and φ is odd. The first bracket is h(A); the second is −h(−B).

(b) (7x² − 3x + m)Ĉ + (1 − 4x)E = 3x⁵ − 2x⁴ + (m − 1/12)x³ + (13/84)x² − ((9m + 1)/84)x + 1/336. At m = 1/5, times 1680, this is p. Positivity, in three ranges:
- *0 ≤ x ≤ 1/5.* p = 5 − 56x + 260x² + 28x³(7 − 120x + 180x²). The quadratic decreases on [0, 1/3], so it is at least −9.8, and 28x³·(−9.8) ≥ −54.88x². So p ≥ 5 − 56x + 205.12x² > 0, since 56² = 3136 < 4102.4.
- *x = 1/3 + v.* p = 47/27 − 4v + (248/3)v² + 1316v³ + 5040v⁴ + 5040v⁵. For v ≥ 0: p ≥ 47/27 − 4v + (248/3)v² > 0, since 16 < 4·(248/3)·(47/27) ≈ 575.6.
- *1/5 ≤ x ≤ 1/3,* u = 1/3 − x ∈ [0, 2/15]. p = 47/27 + 4u + u²(248/3 − 1316u) + 5040u⁴(1 − u). Here 248/3 − 1316u ≥ −1392/15 and u² ≤ 4/225, so the third term is at least −5568/3375, while 47/27 = 5875/3375.

(c) Ĉ > 0 on (ρ, ∞) and Ĉ < 0 on (0, ρ); apply (b).
- On L_II, a = r_4 and b = r_2: A ∈ (ρ, ∞) and −B ∈ (0, ρ) by 166.1(b). So h(A) > −1/5 > h(−B).
- On L_I, a = r_3 and b = r_1: A ∈ (0, ρ) and −B ∈ (ρ, ∞). So h(A) < −1/5 < h(−B). ∎

**Hand samples** (not used in the proof). On L_II: G = 0.2227, 0.1622, 0.2227 at κ = 2/9, 0, −2/9, and F_1 = 0.0190 at κ = 2/9. On (ρ, ∞), h has minimum about −0.136 near x = 0.41; on (0, ρ), maximum about −0.283 near x = 0.16. So G ≥ 0.147.

### 3.5 Theorem 166B and its ledger

**Theorem 166B [PROOF].** The system (E0), (E1), (E2) has no real solution with γ, δ, a, b distinct, a ≠ 0, b ≠ 1.

*Proof.* 166.2 leaves five labellings; 166.3 excludes N_1, N_2, N_3; 166A excludes L_II and L_I. ∎

**Corollary [PROOF, given the cited reductions].** Under D(1):
- leaf (R-I) (M = 2, m = 2, Z′ = ∅, T = S) with 12 ∉ T is empty, by 159B and 160.1;
- frame A (M = 8, 12 ∉ T) is empty: for deg Q ≤ 1 by 157B, and for deg Q = 2 because Q divides m_s, so Q ∝ W with real roots by 166.1(b), and 157B(i), (ii) with 160.1 and 161.0 are (E1), (E2).

**Ledger.**
- Exact, by hand: all of section 3. No hand numbers beyond finite-decimal comparisons.
- Not visible to me: that the two frames satisfy (E0)–(E2) (157.3, 157B, 158A, 159.1, 159B, 160.1, 161.0).
- Superseded: 163A (hand numbers, margin 0.034) and 163.3. Scripts FB, FD, FE, FH now only confirm; each must report no real solution.

## 4. Computations to run

**Script FK.**

*Purpose.* Exact checks of section 3, and a numerical scan.
- A1 to A6: the shift, 166.1(a), the forms of (E1) and (E2), 166A(a) and the identity for p.
- B1 to B3: p has no root in [0, ∞) (Sturm), the Taylor coefficients at 1/3, the three rational comparisons.
- C1, C2: the sign table of 166.1(c) and every box value of 166.3 in rationals.
- D1, D2: on 6241 levels κ = tan θ, the root localisation, the sign of G on L_II and L_I, the sign of F_1 on N_1, N_2, N_3, and for each of the twelve labellings the smallest value of max(|F_1|, |F_2|).

*Confirming outcome.* ALL PASS.

*Refuting outcomes.* FAIL A4, A5 or A6: Theorem 166A(a) or (b) is wrong. FAIL B1: p has a nonnegative root and 166A(c) fails. FAIL C2: a box of 166.3 is wrong. FAIL D1 or D2: a sign claim fails at a grid point; the script prints the extremes.

*Not tested.* That the frames (R-I) and A satisfy (E0)–(E2). Part D is numbers on a grid, not a proof.

*Expected time.* Under 20 seconds.

```python
import sympy as sp, numpy as np
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, s, a, b, g, d, m, v, A, B, k = sp.symbols('t x s a b gamma delta m v A B kappa')
N = t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42); C = (t - R(1, 2))*(t**2 - t + R(1, 7))
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
E = x**4 - x**2/6 + R(1, 336); Ch = x**3 - R(3, 28)*x
rep("A1 N - sC = E - (s-2)Chat and D = E - (2/9)Chat at t = 1/2 + x",
    sp.expand((N - s*C).subs(t, R(1, 2) + x) - (E - (s - 2)*Ch)) == 0 and sp.expand(D.subs(t, R(1, 2) + x) - (E - R(2, 9)*Ch)) == 0)
Wr = sp.expand(sp.diff(E, x)*Ch - E*sp.diff(Ch, x))
rep("A2 E'Chat - E Chat' = x^6 - 13/84 x^4 + x^2/112 + 1/3136, no real root",
    sp.expand(Wr - (x**6 - R(13, 84)*x**4 + x**2/112 + R(1, 3136))) == 0 and sp.Poly(Wr, x).count_roots() == 0)
F1 = 3*a**2 - 4*(g + d)*a + 6*g*d; F2 = 3*(1 - b)**2 - 4*(2 - g - d)*(1 - b) + 6*(1 - g)*(1 - d)
W = (t - g)*(t - d)
e1 = (2*a - 3*g)*(3*d - 2*a) - a**2/2; e2 = (3*d - 2*b - 1)*(1 + 2*b - 3*g) - (1 - b)**2/2
rep("A3 12 int_0^a tW = a^2 F1; 12 int_b^1 (1-t)W = (1-b)^2 F2; e1 = -(3/2)F1; e2 = -(3/2)F2",
    sp.expand(12*sp.integrate(t*W, (t, 0, a)) - a**2*F1) == 0 and sp.expand(12*sp.integrate((1 - t)*W, (t, b, 1)) - (1 - b)**2*F2) == 0
    and sp.expand(e1 + R(3, 2)*F1) == 0 and sp.expand(e2 + R(3, 2)*F2) == 0)
Gs = 7*(a**2 - b**2) - 6*a + 1 + 2*(s - 1)*(1 - 2*(a - b))
rep("A4 F1 - F2 = 7(a^2-b^2) - 6a + 1 + 2(s-1)(1-2(a-b)) with s = sum of roots", sp.expand(F1 - F2 - Gs.subs(s, a + b + g + d)) == 0)
Gx = Gs.subs({a: R(1, 2) + A, b: R(1, 2) + B, s: k + 2})
rep("A5 shifted: G = [7A^2 - 3A + k(1-4A)] + [-7B^2 - 3B + k(1+4B)]",
    sp.expand(Gx - (7*A**2 - 3*A + k*(1 - 4*A) - 7*B**2 - 3*B + k*(1 + 4*B))) == 0)
Pm = sp.expand((7*x**2 - 3*x + m)*Ch + (1 - 4*x)*E)
pe = 5040*x**5 - 3360*x**4 + 196*x**3 + 260*x**2 - 56*x + 5; p = sp.Poly(pe, x)
rep("A6 (h+m)Chat = 3x^5 - 2x^4 + (m-1/12)x^3 + 13/84 x^2 - (9m+1)/84 x + 1/336; times 1680 at m = 1/5 is p",
    sp.expand(Pm - (3*x**5 - 2*x**4 + (m - R(1, 12))*x**3 + R(13, 84)*x**2 - (9*m + 1)/84*x + R(1, 336))) == 0
    and sp.expand(1680*Pm.subs(m, R(1, 5)) - pe) == 0)
rep("B1 p > 0 on [0, oo): no root there (Sturm), p(0) = 5", p.count_roots(0) == 0 and p.eval(0) == 5, "real roots in all: %d" % p.count_roots())
rep("B2 p(1/3+v) = 5040v^5 + 5040v^4 + 1316v^3 + (248/3)v^2 - 4v + 47/27",
    sp.Poly(sp.expand(pe.subs(x, R(1, 3) + v)), v).all_coeffs() == [5040, 5040, 1316, R(248, 3), -4, R(47, 27)])
rep("B3 the three comparisons of 166A(b)", 56**2 < 4*5*R(5128, 25) and 7 - 24 + R(180, 25) == -R(49, 5)
    and 16 < 4*R(248, 3)*R(47, 27) and R(4, 225)*R(1392, 15) < R(47, 27))
Ev = lambda q: E.subs(x, q); Dv = lambda q: D.subs(t, q); h_ = lambda n, dd: R(n, dd)
sgnD = [Dv(h_(13, 100)) > 0, Dv(h_(15, 100)) < 0, Dv(h_(41, 100)) < 0, Dv(h_(42, 100)) > 0,
        Dv(h_(72, 100)) > 0, Dv(h_(73, 100)) < 0, Dv(h_(94, 100)) < 0, Dv(h_(95, 100)) > 0]
rep("C1 sign tables: E at 0.14, 0.15, 0.38, 0.39; D at Fact N points; 0.327^2 < 3/28 < 0.328^2",
    Ev(h_(14, 100)) > 0 > Ev(h_(15, 100)) and Ev(h_(38, 100)) < 0 < Ev(h_(39, 100)) and all(sgnD)
    and h_(327, 1000)**2 < R(3, 28) < h_(328, 1000)**2)
f = lambda aa, gg: aa*(3*aa - 4*gg)/(2*(2*aa - 3*gg)); q = lambda z: R(str(z))
up = [f(q(aa), q(gg)) for aa, gg in [(.172, .06), (.28, .06), (.27, .12), (.36, .12), (.35, .173), (.5, .173)]]
lo = [(f(q(aa), q(gg)), q(dd), q(aa)) for aa, gg, dd in [(.827, .172, .59), (.85, .27, .65), (.88, .35, .73), (.94, .41, .828)]]
rep("C2 boxes of 166.3: N1 f < 1/2; N2 f < 0.827; N3 min(f, a0) > delta bound; F1 = 2(2a-3g)(f-d)",
    max(up) < R(1, 2) and max(f(q(.5), q(.173)), f(q(.828), q(.173))) < q(.827) and all(fv > dd and aa > dd for fv, dd, aa in lo)
    and sp.simplify(F1 - 2*(2*a - 3*g)*(f(a, g) - d)) == 0, "N1/N2 max %.4f, N3 values %s" % (float(max(up)), [round(float(z[0]), 4) for z in lo]))
lab = {"L_II": (3, 1), "L_I": (2, 0), "N1": (1, 2), "N2": (2, 1), "N3": (3, 0)}
ext = {key: [] for key in lab}; worst = {}; loc = True; errG = 0.0; rho = (3/28)**0.5
for kap in np.tan(np.linspace(-1.56, 1.56, 6241)):
    rt = np.roots([1, -kap, -1/6, 3*kap/28, 1/336]); xr = np.sort(rt.real)
    loc &= bool(np.max(np.abs(rt.imag)) < 1e-7 and xr[0] < -rho < xr[1] < 0 < xr[2] < rho < xr[3])
    r = 0.5 + xr
    for i in range(4):
        for j in range(4):
            if i == j: continue
            gg, dd = [r[n] for n in range(4) if n not in (i, j)]
            f1 = 3*r[i]**2 - 4*(gg + dd)*r[i] + 6*gg*dd
            f2 = 3*(1 - r[j])**2 - 4*(2 - gg - dd)*(1 - r[j]) + 6*(1 - gg)*(1 - dd)
            worst[(i, j)] = min(worst.get((i, j), 1e9), max(abs(f1), abs(f2)))
            for key, ij in lab.items():
                if ij == (i, j): ext[key].append(f1 - f2 if key[0] == "L" else f1)
            if (i, j) == (3, 1):
                Av, Bv = xr[3], xr[1]
                errG = max(errG, abs(f1 - f2 - (7*Av*Av - 3*Av + (1 - 4*Av)*kap - 7*Bv*Bv - 3*Bv + (1 + 4*Bv)*kap))/(1 + kap*kap))
rep("D1 grid: one root in each interval; G = h(A) - h(-B) on L_II (error %.1e)" % errG, loc and errG < 1e-9)
rep("D2 grid signs: G > 0 on L_II, G < 0 on L_I, F1 < 0 on N1 and N2, F1 > 0 on N3",
    min(ext["L_II"]) > 0 and max(ext["L_I"]) < 0 and max(ext["N1"]) < 0 and max(ext["N2"]) < 0 and min(ext["N3"]) > 0,
    "min G(L_II) %.4f, max G(L_I) %.4f, max F1(N1) %.4f, max F1(N2) %.4f, min F1(N3) %.4f"
    % (min(ext["L_II"]), max(ext["L_I"]), max(ext["N1"]), max(ext["N2"]), min(ext["N3"])))
for ij in sorted(worst): print("   labelling a=r_%d, b=r_%d: min over grid of max(|F1|,|F2|) = %.4f" % (ij[0] + 1, ij[1] + 1, worst[ij]), flush=True)
allok = all(ok)
print("VERDICT: A, B, C exact (identities, Sturm count, rational comparisons); D is a double-precision grid, numbers only. "
      + ("The algebra of Theorem 166B is confirmed; the grid shows no labelling with F1 = F2 = 0." if allok else "At least one check failed: see the FAIL lines.")
      + " NOT tested: that the frames (R-I) and A satisfy (E0)-(E2).")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
```

**Scripts EX to FJ** stay as proposed and are not re-issued. FI B3 is the exact certificate for row 22, leaf (I5). FB, FD, FE and FH decide (E0)–(E2) by elimination and must agree with Theorem 166B.


---

<!-- session 167, 2026-12-28 00:33, 7 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FK was given to me. Nothing below uses them. Nothing was run by me.

**What this session changed.**
- **Session 166 refereed, stands** (section 2). One harmless slip: ∂f/∂γ = a²/(2(2a − 3γ)²), not a²/(2a − 3γ)². Only its sign is used.
- **Proposition 167.1 [PROOF]: the two residual frames satisfy (E0), (E1), (E2), proved here from the frame statements and visible tools.** The chain for rows 2 and 3 no longer uses 157B, 159B's (E3) and (E4), 160.1 or 161.0, none of which I can see.
  - New step: (E2) in frame A is direct. At column e′, take the cubic φ = (t − 1)Q in the column identity. The T-part of the sum is ((b∘τ∘(c − 1))A)(e′). That row lies in 𝒩 = b∘τ∘P_2(c), which is supported on T, so the entry is 0.
  - deg Q ≤ 1 in frame A: (E1) and (E2) give a − b = 1/2, but the roots of C differ by ρ or 2ρ.
- **W-H written** (section 3): Theorem H for rows 2 and 3, its ledger, 167.1, and the proof of 166B in condensed full form.

**Rows 2 and 3: chain to carry (Theorem H).**
- 3 ≤ M ≤ 7: 146A.
- M ≥ 8, 12 ∈ T: 157A. M ≥ 8, 12 ∉ T: 157.3 (frame A) → 167.1 → 166B.
- M = 2, m ≥ 3: 161A gives structure (P).
- M = 2, m = 2: 158A gives (P) or leaf (R-I). (R-I) with 12 ∈ T: 159A. (R-I) with 12 ∉ T: 159.1 (six distinct node values) → 167.1 → 166B.
- (P): 15A, 16, 18C, 19A, 20A, 21A.
- Not visible to me, each refereed once: 146A, 157A, 157.3, 158A, 159A, 159.1, 161A, and the chain of sessions 15 to 21.
- System: W = (t − γ)(t − δ), γ < δ; a is the node of the lower off-T stage, b of the upper.
  - (E0) W(t − a)(t − b) = N − sC = E − κĈ at x = t − 1/2, with E = x⁴ − x²/6 + 1/336, Ĉ = x³ − 3x/28, κ = s − 2, ρ² = 3/28.
  - (E1) F_1 = 3a² − 4(γ + δ)a + 6γδ = 0.
  - (E2) F_2 = 3(1 − b)² − 4(2 − γ − δ)(1 − b) + 6(1 − γ)(1 − δ) = 0.
- Key facts of 166B: roots x_1 < −ρ < x_2 < 0 < x_3 < ρ < x_4; G = F_1 − F_2 = h(A) − h(−B) with h = 7x² − 3x + (1 − 4x)E/Ĉ; 1680(h + 1/5)Ĉ = p = 5040x⁵ − 3360x⁴ + 196x³ + 260x² − 56x + 5 > 0 on [0, ∞).

**Row 22, leaf (I5): chain to carry** (unchanged).
- Frame: 139.2, 139.3, 140.1 to 140.4, 141.1. Position of t: 165.1. Sextic: 164.2, 165.2. Column u_2: 164.1. Ending: 164A.
- The ending is four hand values, Θ̂ = −1.738, +0.129, +0.353, −0.368. FI B3 is the exact certificate; unrun.

**Still not exact under D(1).**
- Endings on numbers: rows 7, 13, 14, 15, 16, 18; row 22 at the four values of Θ̂.
- Row 17: exactness of AD to AF and BE not stated.
- Row 8, pattern (iii): rests on (S1), (★) and BW, none visible.
- Cited: Butcher's bound; 69A′ and 136A as stated.
- Scripts proposed in this run and unrun: EX to FL. FK and FL check algebra; FI is the one exact certificate still missing for a leaf.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | settled on hand numbers (164A, 165.1, 165.2); FI unrun |
| 5 | not triggered; no candidate |
| 6 (H) | settled by proof (Theorem H: 146A, 157A, 157.3, 158A, 159A, 159.1, 161A, 167.1, 166B) |
| 7 (X) | closed as far as this run can |
| 8 (G) | interim in 160; final in 168 and 169 |
| 9 (W) | W1, W2, W-R8, W-R22 part (I5), W-H written; nothing else has visible sources |

**Plan** (about 20 sessions left; two are needed).
- 168: referee 167.1 (Step 3 first); synthesis G, part 1: the master table under D(1), leaf by leaf, with the five status classes.
- 169: synthesis G, part 2: chains for rows 2, 3, 8, 21, 22; what a complete proof still needs; the weakest points. Then all_settled.
- If script outputs arrive, read them first: FI, FJ, FK, FL; then FH, FB, FD, FE, which must report no real solution.
- If the lead wants more sessions after 169, the best use is to re-prove the frames 157.3 and 159.1 from visible text.

**Where session 168 starts.**
1. Referee 167.1, Step 3: that (b∘τ∘g(c))A ∈ 𝒩 for g ∈ P_1, and that 𝒩 is supported on T in both frames.
2. Then G, part 1, starting from 147's table 3.1 (Appendix 3 D) and the chains above.

```json
{"session": 167,
 "item": "R+W: referee of 166; rows 2/3 written up (W-H); the reduction of frame A and leaf (R-I) to (E0)-(E2) re-proved",
 "verdict": "Rows 2/3 (M >= 3; M = 2), citations (F2-i), (F2-ii): session 166 refereed, stands: 166.1 (shift, Wronskian x^6 - 13/84 x^4 + x^2/112 + 1/3136, four intervals), 166.2 (both sign steps and the list of five labellings), all twelve box values of 166.3, the expansion G = h(A) - h(-B) and the quintic p with its three bounds in 166A re-derived; one harmless slip (df/dgamma = a^2/(2(2a-3gamma)^2), a factor 1/2 was missing; only the sign is used). New Proposition 167.1 (hand proof from the frame statements 157.3 and 158A/159.1 and visible tools 13A, 20.1(a), 26C, 8E, the column identity 139.1): frame A (M = 8, 12 not in T) and leaf (R-I) with 12 not in T both satisfy (E0), (E1), (E2). (E0): B-lock int Q g = 0 for g in P_6 vanishing on the off-T nodes (frame A), six-node rule (R-I). (E1): v = c(Q(c) - tau) vanishes below the first off-T stage. (E2): column identity at the upper off-T column with phi = (t-1)Q; in frame A the T-part is ((b*tau*(c-1))A)(e') = 0 because N^0 = b*tau*P_2(c) is supported on T. Frame A with deg Q <= 1: (E1), (E2) give a - b = 1/2, but the three nodes are the roots of C, which differ by rho or 2 rho, rho^2 = 3/28. So the chain no longer uses 157B, 159B (E3),(E4), 160.1, 161.0. W-H written: Theorem H (under D(1): M <= 2, M = 2 forces Fang's structure (P), (P) is empty), ledger piece by piece, 167.1, and 166.1-166B in condensed full form. Not visible to me and each refereed once: 146A, 157A, 157.3, 158A, 159A, 159.1, 161A, sessions 15-21. Script FL checks the identities of 167.1 exactly; not run. Unchanged: row 22 leaf (I5) empty on four hand values (FI unrun). No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 166",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "settled on hand numbers: row 22 leaf (I5) empty (165.1, 164.1, 164.2, 165.2, 164A; four hand values, smallest 0.1287); exact certificate FI unrun; FJ (algebra) unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "interim issued in session 160; final planned for sessions 168 and 169",
  "H": "settled by proof (Theorem H in W-H): 3 <= M <= 7 by 146A; M >= 8 by 157A and 157.3 + 167.1 + 166B; M = 2, m >= 3 by 161A; M = 2, m = 2 by 158A, 159A and 159.1 + 167.1 + 166B; structure (P) by sessions 15-21. Fang's Theorem 2 cited nowhere under D(1). FK, FL (algebra) unrun; FH, FB, FD, FE only confirm. Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled for the lead (153); row 8 chain re-read and shortened (162): patterns (i),(ii) by proof from visible text, (iii) on (S1), (star), BW, none visible",
  "W": "settled as far as sources are visible: W1 (149), W2 (150), W-R8 (162), W-R22 part (I5) (165), W-H (167); row 21 and the rest of row 22 need sources not visible"},
 "next": "R (referee 167.1) and G part 1 in 168; G part 2 in 169, then all_settled",
 "all_settled": false}
```

## 2. Check of the previous session

**Setting and Lemma 166.1 [CHECKED].**
- C = t³ − (3/2)t² + (9/14)t − 1/14, and N − (20/9)C = D coefficient by coefficient.
- At t = x + 1/2: C = x(x² − 3/28) and N = x⁴ + 2x³ − x²/6 − (3/14)x + 1/336 = E + 2Ĉ. So N − sC = E − (s − 2)Ĉ.
- E′Ĉ = 4x⁶ − (16/21)x⁴ + x²/28 and EĈ′ = 3x⁶ − (17/28)x⁴ + (3/112)x² − 1/3136. The difference is as stated, and the discriminant 169/7056 − 252/7056 is negative.
- E(±ρ) = 27/2352 − 42/2352 + 7/2352 = −1/294. The four limits of φ at the ends of each interval were rechecked.
- The four values of E at 0.14, 0.15, 0.38, 0.39 recomputed; they agree to the printed digits. The roots of E are x = ±0.1426, ±0.3825.

**Lemma 166.2 [CHECKED].**
- (2a − 3γ)(3δ − 2a) − a²/2 = −(3/2)F_1. Both factors negative would give 3δ < 2a < 3γ. ✓
- A root ≤ 0 can only be r_1, because r_2 > 1/2 − ρ > 0; a root ≥ 1 can only be r_4. ✓
- F_2 is F_1 under (a, γ, δ) → (1 − b, 1 − δ, 1 − γ). ✓
- I enumerated the orders with γ < δ, γ < a, b < δ: γ first gives N_1, N_2, L_II; b first gives L_I, N_3; nothing else. ✓

**Lemma 166.3 [CHECKED, one slip].**
- **[ERROR, harmless]** ∂f/∂γ = (−4a(2a − 3γ) + 3a(3a − 4γ))/(2(2a − 3γ)²) = a²/(2(2a − 3γ)²). The text omits the factor 1/2. ∂f/∂a = 3(a − γ)(a − 2γ)/(2a − 3γ)² is right.
- The upper-bound rule needs 2a > 3γ′ along the path from γ to γ_1; this holds since 2a_0 > 3γ_1. The lower-bound rule needs 2a_0 > 3γ′ on [γ_0, γ] when 2γ ≤ a_0; this holds.
- All twelve values recomputed: 0.14473, 0.22105, 0.24750, 0.30000, 0.34613, 0.41996 (N_1); 0.41996, 0.65250 (N_2); 0.65150, 0.70197, 0.76845, 0.85323 (N_3). The margins on N_3 are 0.0615, 0.052, 0.038, 0.025.

**Theorem 166A [CHECKED].**
- (a) G = 3a² − 3β² + 8β − 6 + σ(6 − 4a − 4β), with σ = s − 1 − a + β. I re-expanded to 7(a² − b²) − 6a + 1 + 2(s − 1)(1 − 2(a − b)), and after the shift to the two brackets. φ is odd, so the second bracket is −h(−B). ✓
- (b) The product (7x² − 3x + m)Ĉ + (1 − 4x)E, re-expanded term by term, has the stated coefficients; at m = 1/5 and times 1680 it is p. Taylor data at 1/3 recomputed: 47/27, −4, 248/3, 1316, 5040, 5040. The three bounds hold: 3136 < 4102.4; 16 < 575.6; 5568/3375 < 5875/3375.
- (c) L_II has a = r_4 and b = r_2; L_I has a = r_3 and b = r_1. ✓
- Hand sample at the Radau nodes on L_II: F_1 = 0.01901 and F_2 = −0.20371, so G = 0.2227, as 166 states.

**Script FK** read as text: its labelling indices match the five labellings, and `count_roots(0)` counts roots in [0, ∞). No change.

## 3. Work: W-H, rows 2 and 3 (M ≥ 3, and M = 2)

### W-H.1 Statement and ledger

**Theorem H [PROOF, given the cited results].** Let an explicit 12-stage method have order at least 9 and D(1). Then:
- (a) M ≤ 2;
- (b) if M = 2, the method has structure (P): S is two cancelling pairs, z ∈ {2, 3}, and the other 8 − z weighted stages have distinct nodes and carry a rule of degree 8;
- (c) structure (P) is impossible.

So M ∈ {0, 1}. Fang's Theorem 2 is not used.

| Piece | Result | Rests on | Text visible to me |
|---|---|---|---|
| 3 ≤ M ≤ 7 | 146A | 13A, 20.1, 69A′, 23.0(b), 146.1; ET passed (algebra) | verdict only |
| M ≥ 8, 12 ∈ T | 157A | 13A, flag, 20.1(a), 42B, Fact N | verdict only |
| M ≥ 8, 12 ∉ T | 157.3: frame A | — | verdict only |
| frame A is empty | 167.1, 166B | 13A, 20.1(a), 8E, 139.1 | yes (W-H.2, W-H.3) |
| M = 2, m ≥ 3 ⇒ (P) | 161A | 13A, 20.1, 20.2, 42B, 8E, Fact N, 69A′ | verdict only |
| M = 2, m = 2 ⇒ (P) or (R-I) | 158A | 13A, the m = 2 frame, 42B, W2.5, 23.1, Facts F, N | verdict only |
| (R-I), 12 ∈ T | 159A | 13A, the m = 2 frame, 8E, 42B | verdict only |
| (R-I), 12 ∉ T: six distinct node values | 159.1 | — | verdict only |
| (R-I), 12 ∉ T is empty | 167.1, 166B | 13A, 26C, 8E, 139.1 | yes |
| (P) is empty | 15A, 16, 18C, 19A, 20A, 21A | 13A | verdict only |

M ≤ m always, so M = 2 has m ≥ 2. Scripts: FK and FL check the visible part (unrun). FB, FD, FE, FH test (E0)–(E2) by elimination and must report no real solution. FC and FF check algebra of 158 and 161 (unrun).

### W-H.2 Proposition 167.1: the two frames satisfy (E0)–(E2) [PROOF]

**Hypotheses.** D(1), order ≥ 9, 12 stages, 12 ∉ T, Z′ = ∅, T = S (every T-stage is weighted), and the off-T stages are 1, j_2 < j_1, 12, at nodes 0, a, b, 1, pairwise distinct. In addition one of:
- **(A)** frame A (157.3): m ≥ 3. By 20.1(a), τ = Q(c) on T with Q ∈ P_2, Q ≢ 0, and D_4 = τ∘P_2(c).
- **(R)** leaf (R-I) (158A, 159.1): T sits on two nodes γ ≠ δ; D_4 = span(τ_γ, τ_δ, τ²) (26C); the values 0, γ, δ, a, b, 1 are distinct. Put W = (t − γ)(t − δ).

**Statement.** In (R), W, a, b satisfy (E0), (E1), (E2). In (A), deg Q = 2, Q = k_2W with real roots γ < δ distinct from a and b, and (E0), (E1), (E2) hold.

**Proof.**

*Step 0: 𝒩 is supported on T.* D_4 is supported on T, and T is weighted, so b∘D_4 has dimension 3. It lies in N_4 (8E(c)) and vanishes at stage 12 ∉ T. Since dim 𝒩 = 3 (13A, W1 S3), 𝒩 = b∘D_4.

*Step 1: (E0).*
- (R): the weighted nodes lie in the six values, so for r ∈ P_2 the polynomial Π·r with Π = t(t − 1)W(t − a)(t − b) vanishes at every weighted node and has degree 8. Hence ∫Πr = 0.
- (A): for g ∈ P_6, ∫Qg = b·(Q(c)∘g(c)) = b·(τ∘g(c)) + Σ_U b_iQ(c_i)g(c_i). The first term is 0, because τ∘g(c) is a defect of degree ≤ 8. Take g = t(t − 1)(t − a)(t − b)r with r ∈ P_2; the second term is 0.
- In both cases a polynomial F ∈ P_4 (F = W(t − a)(t − b) or Q(t − a)(t − b)) is orthogonal to P_2 for the weight t(1 − t). That plane is span(D, D̃) (104.1(i); FL A1). In the shift, αD + βD̃ = (α + β)E − (2/9)(α − β)Ĉ.
- (R): F is monic of degree 4, so F = E − κĈ = N − sC. This is (E0).
- (A): if deg Q = 2, then F/k_2 = E − κĈ; its roots are real and simple (W-H.3, L1), so Q = k_2W with γ < δ real and distinct from a, b. If deg Q ≤ 1, then α + β = 0 and F is a multiple of Ĉ, of degree 3. So Q = k_1(t − r), and {r, a, b} is the root set {1/2, 1/2 ± ρ} of C. Step 4 excludes this.

*Step 2: (E1).* Let q stand for Q in (A) and for W in (R).
- (A): v = c∘(Q(c) − τ) ∈ E_3. (R): v = c∘W(c) ∈ E_3.
- In both, v has interpretation t·q(t), and v vanishes on T and at stage 1.
- Every stage below j_2 lies in T ∪ {1}, so (Av)_{j_2} = 0.
- Av ∈ E_4 has interpretation Z(t) = ∫_0^t s·q(s)ds, and Av − Z(c) ∈ D_4 vanishes off T (8E(a)). So Z(a) = 0, that is ∫_0^a tW = (a²/12)F_1 = 0, and a ≠ 0.

*Step 3: (E2).* For a cubic φ = Σ_{r=1}^4 q_rt^{r−1}, the column identity (139.1) is

Σ_r q_rΔ_r(j) = Σ_l b_lφ(c_l)a_lj − b_j∫_{c_j}^1 φ.

Δ_1 = 0, and Δ_2, Δ_3, Δ_4 lie in 𝒩. By Step 0 the left side vanishes at j = j_1. Take φ = (t − 1)q, of degree ≤ 3. The stages above j_1 are T-stages and stage 12, and φ(1) = 0.
- (R): φ vanishes at γ and δ, so every term of the sum is 0.
- (A): the T-terms add to Σ_{l∈T} b_lτ_l(c_l − 1)a_{l,j_1} = (ρ_1A)(j_1), where ρ_1 = b∘τ∘(c − 1). Now τ∘(c − 1) ∈ D_3, so ρ_1 ∈ N_5 (8E(c)), ρ_1A ∈ N_4, and (ρ_1A)(12) = 0. So ρ_1A ∈ 𝒩, and it vanishes at j_1 by Step 0.

Hence b_{j_1}∫_b^1(t − 1)q = 0, and b_{j_1} ≠ 0 because Z′ = ∅. With u = 1 − t: ∫_b^1(1 − t)W = ((1 − b)²/12)F_2 = 0, and b ≠ 1.

*Step 4: deg Q ≤ 1 in (A).* Steps 2 and 3 hold for q = k_1(t − r).
- ∫_0^a t(t − r) = a²(2a − 3r)/6, so a = 3r/2.
- ∫_b^1(1 − t)(t − r) = (1 − b)²(3(1 − r) − 2(1 − b))/6, so b = (3r − 1)/2.
- So a − b = 1/2. Two roots of C differ by ±ρ or ±2ρ, and ρ² = 3/28 is neither 1/4 nor 1/16. ✗
- deg Q = 0 fails already at Step 1, since F would have degree 2. ∎

**Remarks.**
- In (A), the same identity at column j_2 gives b_{j_1}(b − 1)Q(b)a_{j_1j_2} = b_{j_2}∫_a^1(t − 1)Q. This is the column half of 159B's (E4); it is not needed.
- Step 3 for (A) uses neither the level-5 row equations nor dim E_5.
- What 167.1 still takes from text I cannot see: that M ≥ 8 with 12 ∉ T is frame A (157.3), and that (R-I) with 12 ∉ T has six distinct node values (159.1).

### W-H.3 The system (E0)–(E2) has no real solution (166.1 to 166B, condensed)

**Setting.** γ, δ, a, b are the roots of m_s = E − κĈ, with a ≠ 0, b ≠ 1. Put φ = E/Ĉ, A = a − 1/2, B = b − 1/2.

**L1 (roots).** E′Ĉ − EĈ′ = x⁶ − (13/84)x⁴ + x²/112 + 1/3136 > 0. E(0) = 1/336 and E(±ρ) = −1/294. So φ increases from −∞ to +∞ on each of (−∞, −ρ), (−ρ, 0), (0, ρ), (ρ, ∞). For every κ there are four simple real roots x_1 < −ρ < x_2 < 0 < x_3 < ρ < x_4, each increasing in κ. In t: r_i = 1/2 + x_i, with 1/2 − ρ ∈ (0.172, 0.173).

| κ | r_1 | r_2 | r_3 | r_4 |
|---|---|---|---|---|
| −2/9 | (0.05, 0.06) | (0.27, 0.28) | (0.58, 0.59) | (0.85, 0.87) |
| 0 | (0.11, 0.12) | (0.35, 0.36) | (0.64, 0.65) | (0.88, 0.89) |
| 2/9 | (0.13, 0.15) | (0.41, 0.42) | (0.72, 0.73) | (0.94, 0.95) |

Rows 1 and 3 are Fact N; row 2 is the sign of E at x = 0.14, 0.15, 0.38, 0.39.

**L2 (signs).** F_1 = 0 reads (2a − 3γ)(3δ − 2a) = a²/2 > 0, so 3γ/2 < a, and then γ < a (if γ ≤ 0, then γ = r_1). By the reflection t ↦ 1 − t, F_2 = 0 gives b < δ. Five labellings remain: L_II (γ < b < δ < a), L_I (b < γ < a < δ), N_1 (γ < a < b < δ), N_2 (γ < b < a < δ), N_3 (b < γ < δ < a).

**L3 (nested).** F_1 = 2(2a − 3γ)(f − δ), with f = a(3a − 4γ)/(2(2a − 3γ)). On {a > 0, 2a > 3γ}: ∂f/∂γ = a²/(2(2a − 3γ)²) > 0 and ∂f/∂a = 3(a − γ)(a − 2γ)/(2a − 3γ)².
- Upper rule: for a ∈ [a_0, a_1], γ ≤ γ_1, 2a_0 > 3γ_1: f ≤ max(f(a_0, γ_1), f(a_1, γ_1)).
- Lower rule: for a ≥ a_0 ≥ 2γ_0, γ ≥ γ_0 > 0, 2a > 3γ: f ≥ min(f(a_0, γ_0), a_0).

| Labelling | Range of κ | Box | Values of f | Against |
|---|---|---|---|---|
| N_2 | all | a ∈ [0.5, 0.828], γ ≤ 0.173 | 0.4200, 0.6525 | δ > 0.827 |
| N_1 | ≤ −2/9 | a ∈ [0.172, 0.28], γ ≤ 0.06 | 0.1447, 0.2211 | δ > 1/2 |
| N_1 | [−2/9, 0] | a ∈ [0.27, 0.36], γ ≤ 0.12 | 0.2475, 0.3000 | δ > 1/2 |
| N_1 | ≥ 0 | a ∈ [0.35, 0.5], γ ≤ 0.173 | 0.3461, 0.4200 | δ > 1/2 |
| N_3 | ≤ −2/9 | a ≥ 0.827, γ ≥ 0.172 | 0.6515 | δ < 0.59 |
| N_3 | [−2/9, 0] | a ≥ 0.85, γ ≥ 0.27 | 0.7020 | δ < 0.65 |
| N_3 | [0, 2/9] | a ≥ 0.88, γ ≥ 0.35 | 0.7685 | δ < 0.73 |
| N_3 | ≥ 2/9 | a ≥ 0.94, γ ≥ 0.41 | 0.8532 | δ < 0.828 |

So F_1 < 0 on N_1 and N_2, and F_1 > 0 on N_3.

**L4 (interlaced).** With σ = γ + δ = s − a − b, the term 6γδ cancels in G = F_1 − F_2, and

G = 7(a² − b²) − 6a + 1 + 2(s − 1)(1 − 2(a − b)) = [7A² − 3A + κ(1 − 4A)] + [−7B² − 3B + κ(1 + 4B)] = h(A) − h(−B),

where h = 7x² − 3x + (1 − 4x)φ, because κ = φ(A) = φ(B) and φ is odd. Next, 1680(h + 1/5)Ĉ = p, and p > 0 on [0, ∞):
- on [0, 1/5]: p ≥ 5 − 56x + 205.12x², since 7 − 120x + 180x² ≥ −9.8 there;
- at x = 1/3 + v, v ≥ 0: p ≥ 47/27 − 4v + (248/3)v²;
- at x = 1/3 − u, u ∈ [0, 2/15]: p ≥ 47/27 − (4/225)(1392/15) = 307/3375.

So h > −1/5 on (ρ, ∞) and h < −1/5 on (0, ρ). On L_II, A = x_4 and −B = −x_2 ∈ (0, ρ), so G > 0. On L_I, A = x_3 and −B = −x_1 > ρ, so G < 0.

**Theorem 166B [PROOF].** (E0), (E1), (E2) have no real solution: L2 leaves five labellings, L3 excludes three, L4 excludes two. ∎

Every step is an identity or a comparison of finite decimals. Script FK repeats them in rationals.

## 4. Computations to run

**Script FL.**

*Purpose.* Exact checks of the identities that Proposition 167.1 uses, and of the corrected derivative in L3.
- A1: D and D(1 − t) are orthogonal to P_2 for the weight t(1 − t); D − D(1 − t) = −(4/9)C.
- A2: the two integrals of Step 4, a − b = 1/2, and no two roots of C differ by 1/2 (a resultant).
- A3: 12∫_0^a tW = a²F_1 and 12∫_b^1(1 − t)W = (1 − b)²F_2.
- A4: ∂f/∂γ and ∂f/∂a.
- A5: the column identity of 139.1 on a random explicit tableau with rational entries.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.* FAIL A1: Step 1 has the wrong plane. FAIL A2: Step 4 is wrong. FAIL A3: (E1) or (E2) is misstated. FAIL A5: the identity used in Step 3 is wrong.

*Not tested.* Steps 0 and 3 as arguments (that 𝒩 is supported on T, and that ρ_1A ∈ 𝒩); the frame statements 157.3 and 159.1.

*Expected time.* Under 10 seconds.

```python
import sympy as sp, random
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, r, a, b, g, d = sp.symbols('t r a b gamma delta')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dt = sp.expand(D.subs(t, 1 - t)); C = sp.expand((t - R(1, 2))*(t**2 - t + R(1, 7)))
rep("A1 D, D(1-t) orthogonal to P_2 for weight t(1-t); D - D(1-t) = -(4/9)C",
    all(sp.integrate(t*(1 - t)*P*t**k, (t, 0, 1)) == 0 for P in (D, Dt) for k in range(3))
    and sp.expand(D - Dt + R(4, 9)*C) == 0)
I1 = sp.integrate(t*(t - r), (t, 0, a)); I2 = sp.integrate((1 - t)*(t - r), (t, b, 1))
res = sp.resultant(C, C.subs(t, t + R(1, 2)), t)
rep("A2 Step 4: int_0^a t(t-r) = a^2(2a-3r)/6; int_b^1 (1-t)(t-r) = (1-b)^2(3(1-r)-2(1-b))/6; a-b = 1/2; "
    "no two roots of C differ by 1/2",
    sp.expand(I1 - a**2*(2*a - 3*r)/6) == 0 and sp.expand(I2 - (1 - b)**2*(3*(1 - r) - 2*(1 - b))/6) == 0
    and sp.expand(R(3, 2)*r - (3*r - 1)/2) == R(1, 2) and res != 0, "resultant = %s" % res)
W = (t - g)*(t - d)
F1 = 3*a**2 - 4*(g + d)*a + 6*g*d; F2 = 3*(1 - b)**2 - 4*(2 - g - d)*(1 - b) + 6*(1 - g)*(1 - d)
rep("A3 12 int_0^a tW = a^2 F1 and 12 int_b^1 (1-t)W = (1-b)^2 F2",
    sp.expand(12*sp.integrate(t*W, (t, 0, a)) - a**2*F1) == 0
    and sp.expand(12*sp.integrate((1 - t)*W, (t, b, 1)) - (1 - b)**2*F2) == 0)
f = a*(3*a - 4*g)/(2*(2*a - 3*g))
rep("A4 df/dgamma = a^2/(2(2a-3gamma)^2); df/da = 3(a-gamma)(a-2gamma)/(2a-3gamma)^2",
    sp.simplify(sp.diff(f, g) - a**2/(2*(2*a - 3*g)**2)) == 0
    and sp.simplify(sp.diff(f, a) - 3*(a - g)*(a - 2*g)/(2*a - 3*g)**2) == 0)
random.seed(167); s = 6
A = sp.zeros(s, s)
for i in range(s):
    for j in range(i): A[i, j] = R(random.randint(-9, 9), random.randint(1, 7))
bw = [R(random.randint(1, 9), random.randint(1, 7)) for _ in range(s)]
c = [sum(A[i, j] for j in range(s)) for i in range(s)]
q = [R(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)]
phi = sum(q[k]*t**k for k in range(4))
def Delta(rr, j):
    return sum(bw[l]*c[l]**(rr - 1)*A[l, j] for l in range(s)) - bw[j]*(1 - c[j]**rr)/rr
lhs = [sum(q[k]*Delta(k + 1, j) for k in range(4)) for j in range(s)]
rhs = [sum(bw[l]*phi.subs(t, c[l])*A[l, j] for l in range(s)) - bw[j]*sp.integrate(phi, (t, c[j], 1)) for j in range(s)]
rep("A5 column identity sum_r q_r Delta_r(j) = sum_l b_l phi(c_l) a_lj - b_j int_{c_j}^1 phi (random tableau, 6 stages)",
    all(sp.simplify(lhs[j] - rhs[j]) == 0 for j in range(s)))
allok = all(ok)
print("VERDICT: all five checks are exact. "
      + ("The identities used in Proposition 167.1 and the corrected derivative of 166.3 are confirmed."
         if allok else "At least one check failed: see the FAIL lines.")
      + " NOT tested: Steps 0 and 3 as arguments, and the frame statements 157.3 and 159.1.")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
```

**Scripts EX to FK** stay as proposed and are not re-issued. FI B3 is the exact certificate for row 22, leaf (I5). FK checks W-H.3. FB, FD, FE and FH decide (E0)–(E2) by elimination and must agree with Theorem 166B.


---

<!-- session 168, 2026-12-28 00:39, 6 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FL was given to me. Nothing below uses them, and nothing was run by me.

**What this session changed.**
- **Session 167 refereed; Proposition 167.1 stands** (section 2). Step 3 holds as written: (b∘τ∘(c − 1))A lies in 𝒩, and 𝒩 = b∘D_4 is supported on T in both frames.
- **Proposition 168.1 [PROOF]: the two frame statements that 167.1 took from invisible text are proved here from visible tools.**
  - (a) M ≥ 8 with 12 ∉ T forces frame A: Z′ = ∅, T = S, |T| = 8, and off-T stages 1, j_2 < j_1, 12 at pairwise distinct nodes. This replaces 157.3.
  - (b) In leaf (R-I) with 12 ∉ T the six values 0, γ, δ, a, b, 1 are distinct. This replaces 159.1.
- **Remark 168.2 [PROOF, given 153A]:** three pieces have a one-line proof, because the exception of the Z′-count cannot occur in shape (α3) under D(1), and 12 ∉ T there: piece (5-R) of row 15, row 18 with 12 ∈ T, and row 20a.
- **Synthesis G, part 1** (section 3.3): the master table under D(1), leaf by leaf, in the five status classes. No leaf is open and no leaf is a candidate. Seven rows have a leaf that ends on numbers, and row 17's exactness is not stated.

**Rows 2 and 3: chain to carry (Theorem H of W-H, updated).**
- 3 ≤ M ≤ 7: 146A.
- M ≥ 8, 12 ∈ T: 157A.
- M ≥ 8, 12 ∉ T: 168.1(a) → 167.1 → 166B. All visible.
- M = 2, m ≥ 3: 161A gives structure (P).
- M = 2, m = 2: 158A gives (P) or leaf (R-I). (R-I) with 12 ∈ T: 159A. (R-I) with 12 ∉ T: 168.1(b) → 167.1 → 166B.
- (P): 15A, 16, 18C, 19A, 20A, 21A.
- Not visible to me, each refereed once: 146A, 157A, 158A, 159A, 161A, and sessions 15 to 21.
- System (E0)–(E2) and the facts of 166B are as in session 167's STATE and W-H.3.

**Row 8: chain to carry.** 153A (dim W_4 = 1), 71.2, 71.1 with (TT), 162.1, 71A(1), (2), (4), 72A, 72B, Script BW. Patterns (i) and (ii) are proved from visible text. Pattern (iii) rests on (S1), on the step (★) of session 72, and on BW; none is visible.

**Row 21: chain to carry.** 22.3 to 23D leave L-L2 and L-K. Frames: 136.1, 136A to 136C, 137.1, 137A, 137B, 138.1, 138A, 138.2, 138B, 139.1, 139A; second derivation 148.1 to 148A. Exact certificates: EK F3, EL D1 to D3 and E2, EU C3 (all ran, ALL PASS).

**Row 22: chain to carry.**
- 12 ∈ S: 136.1, 136A, 136B, 137.1, 137A.
- 12 ∉ S, case (II): 138.1, 139A.
- Case (I), m = 4: 139B.
- (I5): frame 139.2, 139.3, 140.1 to 140.4, 141.1; position of t: 165.1; sextic: 164.2, 165.2; column u_2: 164.1; ending: 164A, four hand values Θ̂ = −1.738, +0.129, +0.353, −0.368. FI B3 is the exact certificate; unrun.

**Still not exact under D(1).**
- Endings on numbers: rows 7 (three leaves), 13, 14 (Frames A and B), 15, 16, 18 (12 ∉ T), 22 (leaf (I5), hand values).
- Row 17: exactness of AD to AF and BE not stated.
- Cited: Butcher's bound; 69A′ and 136A as stated.
- Scripts of this run, all unrun: EX to FM. FI is the one exact certificate still missing for a leaf. FK, FL and FM check algebra. FB, FD, FE and FH must report no real solution.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 (E, (I5)) | settled on hand numbers (164A, 165.1, 165.2); FI unrun |
| 5 | not triggered; no candidate |
| 6 (H) | settled by proof (Theorem H; ledger shortened by 168.1) |
| 7 (X) | closed as far as this run can |
| 8 (G) | part 1 issued here; part 2 in session 169 |
| 9 (W) | W1, W2, W-R8, W-R22 part (I5), W-H written; nothing else has visible sources |

**Plan** (about 18 sessions left; one more is needed).
- 169: referee 168.1 (the count in (a) first). Then G, part 2: the chains above for rows 2, 3, 8, 21, 22, written out with result numbers, sessions and scripts; what a complete proof under D(1) still needs (N1 to N5 of 147, updated); the weakest points. Then all_settled.
- If script outputs arrive, read them first: FI, then FJ to FM, then FH, FB, FD, FE.
- If the lead wants sessions after 169, the best use is 157A (M ≥ 8, 12 ∈ T) from visible text. The B-lock with weight t gives Q(t − a)(t − b) = k·D when two off-T nodes are nonzero; the case of three is open to me.

**Where session 169 starts.**
1. Proposition 168.1(a): check that dim W_4 = 3 needs only three τ-nodes on S, and the count 2 + n_E ≤ 4 − n_E.
2. Then G, part 2, from this STATE, from the table in 3.3, and from 147's 3.3 and 3.5 (Appendix 3 D).

```json
{"session": 168,
 "item": "R+G: referee of 167; frames of rows 2/3 re-proved; synthesis G, part 1 (master table under D(1))",
 "verdict": "Rows 2/3: session 167 refereed, stands: Proposition 167.1 Steps 0-4 re-derived (N^0 = b*D_4 supported on T; B-lock and the plane span(D, D(1-t)); (E1) from v = c(Q(c) - tau); (E2) from the column identity with phi = (t-1)Q, where (b*tau*(c-1))A lies in N^0; deg Q <= 1 gives a - b = 1/2 against the roots of C); the identity G = h(A) - h(-B) and the quintic p of W-H.3 re-expanded, agree. New Proposition 168.1 (hand proof from visible tools: 13A, 20.1(a), the Z'-count W2.5 = 49.1, order conditions): (a) M >= 8 with 12 not in T forces frame A (dim W_4 = 3 and K(1) = 5 exclude the exception, so Z' is empty; the B-lock with fewer than two off-T nodes outside {0,1} makes Q(t)Pi(t - c_e) orthogonal to itself for the weight t(1-t), so |T| = 8 and the off-T nodes 0, a, b, 1 are distinct); (b) in leaf (R-I) with 12 not in T the six node values are distinct (fewer would give int t(t-1)k^2 = 0 for a cubic k). So 157.3 and 159.1 leave the ledger; the chain M >= 8, 12 not in T is now 168.1(a), 167.1, 166B, all visible. Remark 168.2 (given 153A): piece (5-R) of row 15, row 18 with 12 in T and row 20a each have a one-line proof. Synthesis G part 1 issued: master table under D(1) leaf by leaf in five classes; no open leaf, no candidate; on numbers: rows 7 (three leaves), 13, 14 (Frames A, B), 15, 16, 18 (12 not in T), 22 (leaf (I5), four hand values, FI unrun); row 17 exactness not stated; row 23 (c_12 != 1) outside. Script FM checks the facts of 168.1 exactly; not run. No candidate. Nothing run by me.",
 "status": {
  "R": "settled through session 167",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "settled on hand numbers: row 22 leaf (I5) empty (165.1, 164.1, 164.2, 165.2, 164A; four hand values, smallest 0.1287); exact certificate FI unrun; FJ (algebra) unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "part 1 (master table, five classes) issued in 168; part 2 (chains, what a proof still needs, weakest points) in 169",
  "H": "settled by proof (Theorem H): 3 <= M <= 7 by 146A; M >= 8 by 157A and 168.1(a) + 167.1 + 166B; M = 2, m >= 3 by 161A; M = 2, m = 2 by 158A, 159A and 168.1(b) + 167.1 + 166B; structure (P) by sessions 15-21. Fang's Theorem 2 cited nowhere under D(1). FK, FL, FM (algebra) unrun; FH, FB, FD, FE only confirm. Butcher's bound cited",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device ready (142.1, EP)",
  "V": "settled (153); 168.2 adds one-line proofs by 153A for (5-R), row 18 with 12 in T, row 20a; row 8 chain as in 162",
  "W": "settled as far as sources are visible: W1 (149), W2 (150), W-R8 (162), W-R22 part (I5) (165), W-H (167, ledger updated in 168); row 21 and the rest of row 22 need sources not visible"},
 "next": "R (referee 168.1) and G part 2 in 169, then all_settled",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 167.1 [CHECKED], step by step.**

*Step 0.*
- D_4 is supported on T: D_4 = τ∘P_2(c) in (A) by 20.1(a), and D_4 = span(τ_γ, τ_δ, τ²) in (R) by 26C.
- T is weighted, so d ↦ b∘d is injective on D_4.
- b∘D_4 ⊂ N_4 by 8E(c), and it vanishes at stage 12 ∉ T.
- dim 𝒩 = 3: dim N_4 = 12 − 5 − 3 = 4, and κ_4(12) = 5b_12 ≠ 0.
- So 𝒩 = b∘D_4. ✓

*Step 1.*
- (A): b·(Q(c)∘g(c)) = b·(τ∘g(c)) + Σ_U b_iQ(c_i)g(c_i), because τ = Q(c) on T and τ = 0 on U. The first term vanishes for g ∈ P_6, since τ∘g(c) is a defect of degree ≤ 8. ✓
- Plane: the quartics orthogonal to P_2 for the weight t(1 − t) form a space of dimension 2. It contains D (tD ⊥ P_3) and D̃ (by reflection). ✓
- Shift: from D = N − (20/9)C, I get N = t⁴ − (5/3)t² + (20/21)t − 5/42. At t = x + 1/2 this is E + 2Ĉ: the coefficients are −1/6, −3/14 and 21/336 − 140/336 + 120/336 = 1/336. So D = E − (2/9)Ĉ and D̃ = E + (2/9)Ĉ. ✓
- deg Q = 0 gives F of degree 2 in the plane, which forces F = 0. deg Q = 1 gives F ∝ Ĉ, with three simple roots. ✓

*Step 2.*
- v ∈ E_3 has interpretation t·q(t), and v vanishes on T ∪ {1}.
- Av − Z(c) lies in E_4 and has interpretation 0, so it lies in D_4 and vanishes at j_2.
- ∫_0^a t(t² − σt + π) = (a²/12)(3a² − 4σa + 6π). ✓

*Step 3.*
- The column identity follows from ∫_{c_j}^1 t^{r−1} = (1 − c_j^r)/r.
- Δ_r ∈ N_{8−r} ⊂ N_4 and Δ_r(12) = 0, so Δ_2, Δ_3, Δ_4 ∈ 𝒩 vanish at j_1.
- (A): τ∘(c − 1) ∈ D_3, so ρ_1 = b∘τ∘(c − 1) kills E_5. Then ρ_1A kills E_4, because A·E_4 ⊂ E_5. Its entry at stage 12 is 0, because column 12 of A is zero. So ρ_1A ∈ 𝒩 = b∘D_4, and (ρ_1A)(j_1) = 0. ✓
- Since τ vanishes off T, the T-sum Σ_{l∈T} b_l(c_l − 1)Q(c_l)a_{l,j_1} is exactly (ρ_1A)(j_1). ✓
- With u = 1 − t: W(1 − u) = (u − (1 − γ))(u − (1 − δ)), which gives F_2. ✓

*Step 4.*
- a³/3 − ra²/2 = a²(2a − 3r)/6.
- (1 − r)(1 − b)²/2 − (1 − b)³/3 = (1 − b)²(3(1 − r) − 2(1 − b))/6.
- So a − b = 1/2. The roots 1/2, 1/2 ± ρ differ by ρ or 2ρ, and ρ² = 3/28 ∉ {1/4, 1/16}. ✓

**W-H.3 [CHECKED, two identities re-expanded].**
- G = F_1 − F_2 = 7(a² − b²) − 2a − 4b − 1 + 2s − 4s(a − b). This equals the stated form, and after the shift it equals [7A² − 3A + κ(1 − 4A)] + [−7B² − 3B + κ(1 + 4B)].
- (7x² − 3x + 1/5)Ĉ + (1 − 4x)E = 3x⁵ − 2x⁴ + (7/60)x³ + (13/84)x² − x/30 + 1/336. Times 1680 this is p.
- The three rows of the root table agree with the roots of D̃, E and D.

**What 167.1 took from invisible text:** the frame statements 157.3 and 159.1. Section 3.1 removes both.

**Script FL** read as text; no change.

## 3. Work

### 3.1 Proposition 168.1: the two frames, from visible tools

**Proposition 168.1 [PROOF, given 13A; uses 20.1(a), W2.5 = 49.1, order conditions].** Let a 12-stage explicit method have order ≥ 9 and D(1), with 12 ∉ T.

- **(a)** If M ≥ 8, then Z′ = ∅, T = S, |T| = 8, and the off-T stages are 1, j_2 < j_1, 12 at pairwise distinct nodes 0, a, b, 1. These are the hypotheses (A) of 167.1.
- **(b)** In leaf (R-I) (158A: Z′ = ∅, T = S on two nodes γ ≠ δ, off-T stages 1, j_2, j_1, 12 at nodes 0, a, b, 1), the six values 0, γ, δ, a, b, 1 are distinct. These are the hypotheses (R) of 167.1.

**Proof of (a).**

1. *Z′ = ∅.*
   - M ≥ 3 gives m ≥ 3. With dim D_4 = 3 (13A), 20.1(a) gives D_4 = τ∘P_2(c) and τ = Q(c) on T, with Q ∈ P_2, Q ≢ 0.
   - S carries at least three node values with τ ≠ 0, so f(c)∘τ = 0 on S forces f = 0. Hence dim W_4 = 3.
   - The exception of W2.5(e) needs K(c_i) = d_i on J′ for some d ∈ D_4. Stage 12 is weighted and off T, so d_12 = 0, while K(1) = 5. No exception.
   - W2.5(f): |Z′| + 6 ≤ 6.
2. *T = S, and |T| ≥ 8.* Every stage i ≥ 2 is weighted, so T = S and |T| ≥ M ≥ 8. Stages 1 and 12 are off T. Let E be the set of off-T stages in {2, …, 11}; |E| ≤ 2.
3. *B-lock.* For g ∈ P_6 that vanishes at every off-T node, ∫Qg = b·(τ∘g(c)) + Σ_U b_iQ(c_i)g(c_i) = 0, as in Step 1 of 167.1.
4. *Count.* Let n_E ≤ 2 be the number of distinct nodes of E outside {0, 1}, and Π_E the monic polynomial of degree n_E with those roots.
   - Take g = t(t − 1)Π_E·r with r ∈ P_{4−n_E}. Then F := Q·Π_E ∈ P_{2+n_E} is orthogonal to P_{4−n_E} for the weight t(1 − t).
   - If n_E ≤ 1, then 2 + n_E ≤ 4 − n_E. Take r = F: ∫t(1 − t)F² = 0, so F = 0 and Q = 0. ✗
   - So n_E = 2. Hence |E| = 2 and |T| = 8, and the two stages of E have distinct nodes a ≠ b outside {0, 1}. ∎

**Proof of (b).** Every weighted node lies in V = {0, γ, δ, a, b, 1}. Suppose |V| ≤ 5. Choose a nonzero cubic k that vanishes on V ∖ {0, 1}. Then t(t − 1)k² has degree 8 and vanishes at every node, so ∫t(t − 1)k² = 0. The integrand is ≤ 0 on [0, 1] and not identically zero. ✗ (This is (R0) of 72A.) ∎

**Remarks.**
- (a) uses M ≥ 8 only through |T| ≥ 8. For 3 ≤ M ≤ 7 the set E may be larger and the count gives less, so 146A is not replaced.
- With 168.1, the chains "M ≥ 8, 12 ∉ T" and "(R-I), 12 ∉ T" rest on 13A, 20.1(a), 26C with 22A, 8E, W2.5, 139.1, 167.1 and 166B, all with visible proofs except 13A and 22A. For (R-I), the definition of the leaf comes from 158A.
- In the ledger W-H.1, the lines "157.3: frame A" and "159.1: six distinct node values" become "168.1(a)" and "168.1(b)", with text visible.

### 3.2 Remark 168.2: three one-line proofs from 153A [PROOF, given 153A = 49A]

153A: in shape (α3) with D(1), N_5 = span(Δ_2, cΔ_2, Δ_2A) ⊂ 𝒩. The rows b∘1_T and b∘η lie in N_5, so 12 ∉ T and η_12 = 0. Every w ∈ D_4 = span(1_T, η, c∘η) then vanishes at stage 12, and K(1) = 5, so the exception of W2.5 cannot hold: |Z′| + 2·dim W_4 ≤ 6 for every M with m = 1. Hence:
- **(5-R)** of row 15 (|Z′| = 5, dim W_4 = 1) is empty.
- **Row 18 with 12 ∈ T** is empty (130A is a second route).
- **Row 20a** ((W2), |Z′| = 3, dim W_4 = 2) is empty (134A with EH A4 is a second route).

Session 153's item V treated these places. I cannot see its text beyond the verdict line, so the three lines above are derived here from the statement of 49A.

### 3.3 Synthesis G, part 1: the master table under D(1)

**Classes.**
- **P**: empty by proof. Hand argument; comparisons of rationals allowed; scripts only re-check algebra.
- **X**: empty with an exact computation as last step (a gcd, a resultant, a norm, a Gröbner basis).
- **N**: empty on numbers. The last step is a high-precision or hand value at algebraic points.
- **O**: open. **C**: candidate.

No leaf is in class O or C.

| # | Row / leaf | Class | Last step and chain |
|---|---|---|---|
| 1 | M=0 with z=0 or ≥8; M=1, z≥6; M=2, z≥4; M≥3, z≥2 | P | 58.1, 58A. Any c_12 |
| 2a | 3 ≤ M ≤ 7 | P | 146A (ET passed, algebra) |
| 2b | M ≥ 8, 12 ∈ T | P | 157A |
| 2c | M ≥ 8, 12 ∉ T | P | 168.1(a), 167.1, 166B (FK, FL, FM unrun, algebra) |
| 2d | M = 2, m ≥ 3 | P | 161A: structure (P), then row 3 |
| 2e | M = 2, m = 2 | P | 158A: (P) or (R-I). (R-I), 12 ∈ T: 159A. (R-I), 12 ∉ T: 168.1(b), 167.1, 166B |
| 3 | Structure (P): M = 2, z = 2, 3 | P | 15A, 16, 18C, 19A, 20A, 21A, on 13A; algebra exact in their scripts |
| 4 | M=0, z=1, distinct weighted nodes | P | Lemma R, Theorem D [3]. Any c_12 |
| 5 | L-α (M=0, z=1, dim D_4=3) | X | 34A to 42A, 54.1, 54.2, 63A; 105.4. AJ, AN, BC exact; BF, BN |
| 6 | M=0, z=2, W_3=0 | P | 9B to 13B |
| 7a | L-W4, z=4 | P | 43, 44A, 44B (AS, AV algebra) |
| 7b | L-W4, z=5, b_1≠0 | X | 45A, 45B, 46, 47A (AY exact), 48A, 50A |
| 7c | L-W4, z=6, b_1≠0, T=Z | **N** | 48B (AZ exact), 52.1: BD(d2) exact, **BD(d1) numbers** |
| 7d | L-W4, z=6, b_1≠0, zero weights off T | **N** for \|T\|=5 on five nodes; P otherwise | 57A + **BI (60 digits)**; 55B, 56A, 56B, 65.1 to 65C, 66A, 67A, 67B, 68A, 69A, 69A′ |
| 7e | L-W4, b_1=0, z=7 | X | 60A (BL exact), 61.1, 62A, 64A, 64B, 65, 66A |
| 7f | L-W4, b_1=0, z=6 | **N** | 70A + **BU (60 digits)** |
| 7g | L-W4, b_1=0, z=5 | P | 68A, 69A′ |
| 8 | M=0, m=1, \|Z′\|=3 | P for patterns (i), (ii); X for (iii) | dim W_4 = 1 by 153A; 71.2, 71.1 + (TT), 162.1, 71A, 72A; (iii): 72B + BW (Gröbner basis [1]) |
| 9 | M=0, m=1, Z′={2,e} | X | (b): 73.1 to 75A (BZ). (a): 76.1 to 85A (CB, CE, CI); 104A(c) |
| 10 | M=0, m=1, Z′=T={2,t} | P | 94.1 to 95B |
| 11 | M=0, m=1, Z={1,2}, except row 12 | X | 86.1 to 93C (CO, CS); 104A; 143.1 |
| 12 | (Z12-R2) main | X | 105.1 to 105B (DE A4 = EF C1 = EH C3) |
| 13 | M=0, m=1, \|Z′\|=4, W_4=0 | **N** | 96.1 to 97C; gcd exact, **CW 60 digits** |
| 14 | M=0, m=1, \|Z′\|=4, dim W_4=1 | **N** for Frames A, B; X for Frame C | A: 120A, 121A. B: 122A to 125A, 127A. **(R9) of 123A and the values of DU to DY, 60 digits.** C: 126A, 126B (DZ exact) |
| 15 | M=0, m=1, \|Z′\|=5 | **N**; (5-R) also P | 113.1 to 118B; **(R9) of 118A, DQ, DR 60 digits**. (5-R): 168.2 |
| 16 | M=0, m=1, \|Z′\|=6 | **N** | 98.1 to 112B; **DF 70 digits, DG to DL 50 to 60 digits** |
| 17 | M=1, z=0, 1 | X or N: not stated | 24A to 33A, 40A; 49B, 53A. AD to AF, BE |
| 18 | M=1, m=1, z≥2, (W1) | **N** for 12 ∉ T; P for 12 ∈ T | 128.1 to 129A; **(R9) of 128B 60 digits**. 12 ∈ T: 130A, and 168.2 |
| 19 | (W2), (gen), \|Z′\|=2 | X | 130.3, 131.1 to 131B, 133A to C, 144.1 to 144.3 (EF, DX, BL, EE; ER passed) |
| 20a | (W2), (gen), \|Z′\|=3 | X; also P | 134A (EH A4); 168.2 |
| 20b | (W2), (Rad) | P | 135.1, 146.1, 135A, 135B (EI passed, algebra) |
| 21 | M=1, m=2 | X | Frames by hand (see STATE); EK F3, EL D1 to D3, E2, EU C3 |
| 22a | M=1, m≥3, 12 ∈ S | P | 136.1, 136A, 136B, 137.1, 137A (EJ passed) |
| 22b | M=1, m≥3, 12 ∉ S, case (II) | X | 138.1, 139A; EL D2, D3, E2; EM passed |
| 22c | case (I), m=4 | P | 139B (EM passed) |
| 22d | case (I), m=5: leaf (I5) | **N** (hand values) | 139.2, 139.3, 140.1 to 140.4, 141.1, 165.1, 164.1, 164.2, 165.2, 164A; **four values of Θ̂, smallest 0.1287 against an error below 0.002**; FI unrun |
| 23 | c_12 ≠ 1 | outside | not part of this run |

**Notes on the table.**
- Rows 2 and 3 no longer cite Fang's Theorem 2.
- Row 21 is class X given hand frames that no script tests, as Appendix 4, section 9, says.
- Rows 22b and 22c: I take the split from 147's table and from the description of EL in Appendix 4. The texts of 139A and 139B are not visible to me.
- EN and EO, the two scripts that failed, are not used: the (I5) chain of 22d does not pass through Det_A, Det_B, Δ_I or Δ_II.
- By Theorem 59A, "empty under D(1)" gives "none with c_12 = 1".

### 3.4 Tally

- Class P or X throughout: rows 1 to 6, 8 to 12, 19, 20a, 20b, 21; leaves 7a, 7b, 7e, 7g, 22a to 22c; Frame C of row 14; (5-R); row 18 with 12 ∈ T.
- Class N: 7c, 7d (one pattern), 7f, 13, 14 (Frames A, B), 15, 16, 18 (12 ∉ T), 22d.
- Not stated: row 17.
- So the statement "no explicit 12-stage method of order 9 satisfies D(1)" is, as of this session, **proved up to the numerical endings of seven rows and the status of row 17**, with every chain read once by the same model. Part 2 (session 169) lists what would turn each N into X.

## 4. Computations to run

**Script FM.**

*Purpose.* Exact checks of the facts used in Proposition 168.1.
- A1: K = 630·D has K(0) = 25, K(1) = 5 and ∫K·t^k = δ_{k0} for k ≤ 4.
- A2: the Gram matrix of the weight t(1 − t) on P_4 is positive definite. This is used for "F ⊥ F forces F = 0" in (a) and for (R0) in (b).
- A3: the space of polynomials of degree ≤ 2 + n orthogonal to P_{4−n} for the weight t(1 − t) has dimension 0, 0, 2 for n = 0, 1, 2.
- A4: for n = 2 that plane is span(D, D(1 − t)).
- A5: the count |Z′| ≤ 12 − 6 − 2·3 = 0.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.* FAIL A1: the exception test in step 1 is wrong. FAIL A2 or A3: step 4 of (a), or (b), is wrong. FAIL A4: the plane used in 167.1 is wrong.

*Not tested.* The arguments themselves: dim W_4 = 3, the B-lock, and the definition of leaf (R-I), which comes from 158A.

*Expected time.* Under 5 seconds.

```python
import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational; t = sp.symbols('t')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
rep("A1 K = 630 D: K(0) = 25, K(1) = 5, int K t^k = delta_k0 for k <= 4",
    K.subs(t, 0) == 25 and K.subs(t, 1) == 5
    and all(sp.integrate(K*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5)))
mom = lambda k: sp.integrate(t*(1 - t)*t**k, (t, 0, 1))
G = sp.Matrix(5, 5, lambda i, j: mom(i + j))
minors = [G[:k, :k].det() for k in range(1, 6)]
rep("A2 Gram matrix of the weight t(1-t) on P_4 is positive definite (all leading minors > 0)",
    all(m > 0 for m in minors), "minors = %s" % minors)
dims = []
for n in range(3):
    Mm = sp.Matrix(5 - n, 3 + n, lambda i, j: mom(i + j))
    dims.append(len(Mm.nullspace()))
rep("A3 polynomials of degree <= 2+n orthogonal to P_(4-n) for t(1-t): dimension 0, 0, 2 for n = 0, 1, 2",
    dims == [0, 0, 2], "dims = %s" % dims)
Dt = sp.expand(D.subs(t, 1 - t))
rep("A4 for n = 2 the plane is span(D, D(1-t))",
    all(sp.integrate(t*(1 - t)*P*t**k, (t, 0, 1)) == 0 for P in (D, Dt) for k in range(3))
    and sp.Poly(D - Dt, t).degree() == 3)
s, dimW4 = 12, 3
rep("A5 Z'-count off the exception: |Z'| <= s - 6 - 2 dim W_4 = 0", s - 6 - 2*dimW4 == 0)
allok = all(ok)
print("VERDICT: all five checks are exact. "
      + ("The facts used in Proposition 168.1 are confirmed."
         if allok else "At least one check failed: see the FAIL lines.")
      + " NOT tested: the arguments of 168.1 (dim W_4 = 3, the B-lock) and the definition of leaf (R-I) from 158A.")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
```

**Scripts EX to FL** stay as proposed and are not re-issued. FI B3 is the exact certificate for row 22, leaf (I5). FB, FD, FE and FH decide (E0)–(E2) by elimination and must agree with Theorem 166B.


---

<!-- session 169, 2026-12-28 00:46, 7 min -->

## 1. STATE

**Inputs.** No output of Scripts EX to FM was given to me. Nothing was run by me, and nothing below uses those scripts.

**What this session changed.**
- **Session 168 refereed; it stands** (section 2): Proposition 168.1(a), (b) and Remark 168.2.
- **Lemma 169.1 and Theorem 169A [PROOF of the reduction]** (section 3.1): the ending of row 22, leaf (I5), piece t = 8, re-derived from visible text (139.1, 139.2, 140.2 to 140.4).
  - It reproduces three things I could only see in verdict lines: session 165's factor B = (W − Y)[3X(W − Y) − W(4W − 5Y)], the value (1 − q)²(q − w)/(1 − w) of (L5), and c_8 = w.
  - It gives 164A's ratio with D in place of C: Q(w) : Q(y) : Q(q) = D(w) : −2D(y) : −(1 − w)²D(q)/(2(1 − q)(q − w)). On the roots of m_λ, D is a constant multiple of the odd part of D about 1/2, so this is the same ratio if 164A's C is that odd part.
  - **Script FN** is a self-contained exact certificate for this ending. I cannot see FI, so FN does not depend on it.
- **Synthesis G, part 2** (section 3.2): chains for the rows that changed since session 147, what a complete proof under D(1) still needs, and the weakest points. With the leaf-by-leaf table in 168's section 3.3, this is the full synthesis.

**The result of the run, as it stands [labels as in 3.2].**
No explicit 12-stage method of order ≥ 9 with D(1) exists (hence none with c_12 = 1, by 59A), **proved up to**:
1. Endings on numbers at algebraic points: rows 7c, 7d (|T| = 5 on five nodes), 7f, 13, 14 (Frames A, B), 15, 16, 18 (12 ∉ T).
2. Row 22d, leaf (I5): four hand values of 164A. FN or FI turns this into an exact certificate; both unrun.
3. Row 17: exactness of AD to AF and BE not stated.
4. Row 8, pattern (iii): (S1), the step (★) of session 72 and Script BW are not visible to this run.
5. Cited: Butcher's bound (1985).
6. Reading: nothing after session 59 has been read by a second model or a person.

No leaf is open and no leaf is a candidate. Fang's Theorem 2 is cited nowhere under D(1). Row 23 (c_12 ≠ 1) is outside this run.

**Chains to carry (short; full in 3.2).**
- Rows 2, 3: 146A; 157A; 168.1(a) → 167.1 → 166B; 161A; 158A, 159A, 168.1(b) → 167.1 → 166B; (P): 15A to 21A.
- Row 8: 153A, 71.2, 71.1 + (TT), 162.1, 71A(1), (2), (4), 72A, 72B, BW.
- Row 21: frames 22.3 to 23D, 136 to 139A, 148; EK F3, EL D1 to D3, E2, EU C3 (ALL PASS).
- Row 22: 136.1 to 137A (12 ∈ S); 138.1, 139A (case (II)); 139B (m = 4); (I5): 139.2, 139.3, 140.1 to 140.4, 165.1, 169.1, 164.2, 165.2, 164A or FN.

**Agenda.**

| Item | Status |
|---|---|
| 1, 3 | settled (153) |
| 2 | void |
| 4 | settled: (I5) empty on hand numbers (164A); reduction re-proved (169.1, 169A); exact certificates FN, FI unrun |
| 5 | not triggered |
| 6 | settled by proof (Theorem H: 146A, 157A, 158A, 159A, 161A, 166B, 167.1, 168.1) |
| 7 | closed as far as this run can |
| 8 | issued in full: part 1 in 168 (table), part 2 here |
| 9 | W1, W2, W-R8, W-R22 part (I5), W-H written; no other part has visible sources |

**If the lead continues after this session** (the agenda is finished; these are optional, in order of value):
1. Read outputs first, if any: FN, FI, FJ; then FK, FL, FM; then FH, FB, FD, FE (must report no real solution).
2. Re-prove 157A (M ≥ 8, 12 ∈ T) from visible text.
3. Check that sessions 15 to 21 use nothing of Fang's Theorem 2 beyond structure (P) as 158A and 161A prove it (weak point 3 in 3.2). The texts must be put into the appendix for that.

```json
{"session": 169,
 "item": "R+E+G: referee of 168; row 22 leaf (I5) ending re-derived with an exact-certificate script; synthesis G, part 2",
 "verdict": "Session 168 refereed, stands: Proposition 168.1(a) (M >= 8, 12 not in T forces frame A: dim W_4 = 3 needs only three tau-nodes on S; exception excluded by K(1) = 5; count 2 + n_E <= 4 - n_E) and (b), Remark 168.2 re-derived. Row 22, leaf (I5), piece t = 8: Lemma 169.1 (hand proof from visible 139.1, 139.2, 140.2-140.4) re-derives the column-u_2 value (L5g): xi_2 * 2Y B' = X^2 (3Y-2W)(6YW - 4(Y+W)X + 3X^2), B' = 3X(W-Y) - W(4W-5Y), W = 1-w, Y = 1-y, X = 1-q; at y = (1+w)/2 it gives (1-q)^2 (q-w)/(1-w), c_8 = w for a T-column, and Q(w):Q(y):Q(q) = D(w) : -2D(y) : -(1-w)^2 D(q)/(2(1-q)(q-w)), agreeing with the verdict lines of 164 and 165. Theorem 169A: (I5) with t = 8 requires S(w) = 0 and int_0^p sQ = 0 with this Q. New Script FN: self-contained exact certificate (resultant modulo S and gcd, both orderings of (p,q), every root of S real or complex) plus 40-digit values and a comparison with 164A's node sets; not run. Synthesis G part 2 issued: chains for rows 2, 3, 8, 15, 18, 20a, 21, 22; what a complete proof under D(1) still needs (run FN/FI; exact certificates for the numeric endings of rows 7, 13, 14, 15, 16, 18; row 17; pattern (iii) of row 8; Butcher cited; reading); weakest points. Under D(1): no open leaf, no candidate; non-existence proved up to those items. Row 23 (c_12 != 1) outside. Nothing run by me.",
 "status": {
  "R": "settled through session 168",
  "A": "settled: empty for c_12 = 1",
  "B": "settled: empty for c_12 = 1",
  "C": "settled: empty for c_12 = 1",
  "D": "settled: empty (proof; algebra checked)",
  "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105.4)",
  "E": "settled: (X3e) empty by 153A; row 22 leaf (I5) empty on four hand values (164A), reduction re-proved from visible text (169.1, 169A); exact certificates FN (new) and FI unrun",
  "F": "open: c_12 != 1; outside this run",
  "G": "settled: issued in full (168 section 3.3: master table; 169 section 3.2: chains, needs, weakest points)",
  "H": "settled by proof (Theorem H); Fang's Theorem 2 cited nowhere under D(1); Butcher's bound cited; FK, FL, FM (algebra) unrun; FH, FB, FD, FE only confirm",
  "X": "closed as far as this run can: (R9), DF, DG-DL, BI, BU, BD(d1), CW, DU-DY remain on numbers (formulas not visible); device 142.1, EP",
  "V": "settled (153; 168.2)",
  "W": "settled as far as sources are visible: W1, W2, W-R8, W-R22 part (I5), W-H"},
 "next": "none: agenda finished. If continued: read script outputs (FN first), then 157A from visible text",
 "all_settled": true}
```

## 2. Check of the previous session

**Proposition 168.1(a) [CHECKED].**
- *dim W_4 = 3.* 20.1(a) is used only through "τ ≠ 0 on three node values and dim D_4 = 3", which give D_4 = τ∘P_2(c) and τ = Q(c) on T. If f(c)∘τ vanishes on J, then f vanishes at the M ≥ 3 nodes of S, so f = 0. Three τ-nodes on S are enough, as session 168 asked me to confirm.
- *No exception.* A w ∈ D_4 is supported on T. Stage 12 is weighted and off T, so w_12 = 0 while K(1) = 5. Then |Z′| + 6 ≤ 6.
- *B-lock.* For g ∈ P_6: ∫Qg = b·(Q(c)∘g(c)) = b·(τ∘g(c)) + Σ_U b_iQ(c_i)g(c_i), and τ∘g(c) is a defect of degree ≤ 8. ✓
- *Count.* g = t(t − 1)Π_E·r has degree ≤ 2 + n_E + (4 − n_E) = 6. F = QΠ_E ∈ P_{2+n_E} is orthogonal to P_{4−n_E} for the weight t(1 − t). For n_E ≤ 1, 2 + n_E ≤ 4 − n_E, so r = F is allowed and F = 0. Hence n_E = 2, |E| = 2, |T| = 8. ✓

**Proposition 168.1(b) [CHECKED].** V contains 0 and 1. If |V| ≤ 5, then V ∖ {0, 1} has at most three points, and a nonzero cubic k vanishes there. t(t − 1)k² has degree 8 and vanishes at every node, so its integral is 0, but it is ≤ 0 and not identically zero on [0, 1]. ✓

**Remark 168.2 [CHECKED, given 49A = 153A].** I re-derived 49A's four steps from Appendix 3 A.
- dim D_5 = 5 by 152.1(a) and 42B(c), so n_5 = 2.
- 42B(a) gives N_5 = span(Δ_2, cΔ_2, Δ_2A), and all three rows vanish at stage 12.
- b∘1_T and b∘η lie in N_5, so 12 ∉ T and η_12 = 0. Hence ε = 0, and |Z′| + 2·dim W_4 ≤ 6 for m = 1.
- (5-R) has 5 + 2 = 7 and row 20a has 3 + 4 = 7; row 18 with 12 ∈ T contradicts 12 ∉ T. ✓

**Table 3.3 of session 168 [CHECKED against the verdict lines of 153 to 167 and Appendix 4, sections 9 and 10].** No change. Row 22d moves from N to X once FN C1 or FI B3 passes.

## 3. Work

### 3.1 Row 22, leaf (I5), piece t = 8: the ending from visible text

Notation of 140's 3.0. Put W = 1 − w, Y = 1 − y, X = 1 − q, and ξ_j := b_11(1 − γ)R(j)/b_j for j ∈ {u_2, u_3, 10}.

**Lemma 169.1 [PROOF, given 139.1, 139.2(d), (e), 140.2, 140.4(a), (b)].** In (I5), in every pattern:
- (a) ξ_10 = Y²/2 and ξ_{u_3} = W²(3Y − 2W)/(2Y) ≠ 0.
- (b) ξ_{u_2}·2Y·B′ = X²(3Y − 2W)(6YW − 4(Y + W)X + 3X²), with B′ = 3X(W − Y) − W(4W − 5Y).
- (c) A stage j ∈ T° with u_2 < j < u_3 has node θ with 3(1 − θ)(W − Y) = W(4W − 5Y).
- (d) Q(c_j) = κ″·(c_j − 1)D(c_j)/ξ_j for j ∈ {u_2, u_3, 10} with ξ_j ≠ 0, with one constant κ″.
- (e) At y = (1 + w)/2, that is Y = W/2: ξ_10 = W²/8, ξ_{u_3} = −W²/2, ξ_{u_2} = X²(W − X)/W ≠ 0, θ = w, κ″ ≠ 0, and

  Q(w) : Q(y) : Q(q) = D(w) : −2D(y) : −W²D(q)/(2X(W − X)).

*Proof.*
- (a) is 140.4(b), with 1 + 2w − 3y = 3Y − 2W. R(u_3) ≠ 0 by 139.2(e).
- (b) By 139.2(e), for j ∈ U ∖ {12} the functional G_j on cubics equals (ℓ_0 + ℓ_1c_j)R(j), with ℓ_0, ℓ_1 functionals independent of j.
  - Take k = (t − 1)(t − y)(t − w). The ev-terms of G_10, G_{u_3}, G_{u_2} vanish on k, because the weighted B-stages above u_2 are u_3, 10, 12.
  - So (ℓ_0 + ℓ_1c_j)(k) = −b_jI_{c_j}(k)/R(j) = −b_11(1 − γ)I_{c_j}(k)/ξ_j for j = 10, u_3, and −b_{u_2}I_q(k) = (ℓ_0 + ℓ_1q)(k)·R(u_2).
  - Interpolating ℓ_0 + ℓ_1q between the nodes y and w gives

    I_q(k) = ξ_{u_2}·[(W − X)/(W − Y)·I_y(k)/ξ_10 + (X − Y)/(W − Y)·I_w(k)/ξ_{u_3}].
  - With s = 1 − t, k = −s(Y − s)(W − s) and I_x(k) = −Z²(6YW − 4(Y + W)Z + 3Z²)/12 for Z = 1 − x. So I_y(k) = −Y³(2W − Y)/12 and I_w(k) = −W³(2Y − W)/12.
  - The bracket is −Y/(6(W − Y)(3Y − 2W)) times (W − X)(2W − Y)(3Y − 2W) + (X − Y)W(2Y − W).
  - That expression expands to 9W²Y − 4W³ − 5WY² + 3X(W − Y)² = (W − Y)·B′. This gives (b).
- (c) For j ∈ T°, b_j = 0 and G_j ∈ span(ev_1, ev_y, ev_w) (139.3), so (ℓ_0 + ℓ_1θ)(k)·R(j) = 0. R(j) ≠ 0 by 139.2(c). The same interpolation with θ in place of q gives B′(1 − θ) = 0.
- (d) 140.4(a) gives R(j)Q(c_j)Π_{U′}′(c_j) = κ′, and 140.2 gives b_j(c_j − 1)Π_{U′}′(c_j)D(c_j) = λc_0. Divide; b_11(1 − γ) ≠ 0 by column 10.
- (e) Substitute Y = W/2: 3Y − 2W = −W/2, 6YW − 4(Y + W)X + 3X² = 3(W − X)², and B′ = (3W/2)(X − W). Since q ≠ w and q ≠ 1, ξ_{u_2} ≠ 0. If κ″ = 0, Q would vanish at three distinct nodes. The ratio follows from (c_j − 1)/ξ_j = 2/W, −4/W, −W/(X(W − X)) at w, y, q. ∎

**Agreement with the invisible text [CHECKED against verdict lines only].**
- (b) contains the factor B′ of session 165's B.
- (e) gives session 164's value (1 − q)²(q − w)/(1 − w), session 165's c_8 = w, and 164A's ratio with D for C.
- On the roots of m_λ, D = λ(D − D̃) = −(4λ/9)·Ĉ(t − 1/2), with Ĉ = x³ − 3x/28. So the two forms of the ratio agree if 164A's C is that odd part.

**Theorem 169A [PROOF of the reduction, given 165.1(c): y = (1 + w)/2 when t = 8].** In (I5) with t = 8:
1. w and y = (1 + w)/2 are roots of one m_λ, so D(w)D̃(y) = D̃(w)D(y). By 164.2 this is (w − 1)S(w) = 0 up to a constant, so S(w) = 0 (FN B1 checks the identity).
2. p and q are the other two roots of m_λ, in one of two orders.
3. Q is the quadratic through the three values of 169.1(e), up to scale.
4. Θ(p, q) := ∫_0^p sQ(s)ds = 0, by (L1) of 140.3.

So (I5) with t = 8 is empty if Θ(p, q)·Θ(q, p) ≠ 0 at every root of S. **[NEEDS COMPUTATION]** FN C1 is the exact certificate. Until then the ending stands on 164A's four hand values. ∎

I did not re-derive 165.1(c). It was refereed in session 166; of it I confirm only that 3Y = 2W is excluded by R(u_3) ≠ 0, and that W = 2Y is consistent with (c).

### 3.2 Synthesis G, part 2

**(a) Status by class** (the leaf-by-leaf table is 168's 3.3).
- **Proof:** rows 1, 2a to 2e, 3, 4, 6, 7a, 7g, 7d except one pattern, 8 (patterns (i), (ii)), 10, 20b, 22a, 22c; (5-R); row 18 with 12 ∈ T.
- **Exact last step:** rows 5, 7b, 7e, 8 (pattern (iii)), 9, 11, 12, 14 (Frame C), 19, 20a, 21, 22b.
- **Numbers:** 7c, 7d (|T| = 5 on five nodes), 7f, 13, 14 (Frames A, B), 15, 16, 18 (12 ∉ T), 22d.
- **Not stated:** row 17. **Open:** none. **Candidate:** none. **Outside:** row 23.

**(b) Chains of the rows that changed since session 147.**

| Row | Chain (session) | Scripts |
|---|---|---|
| 2a, 3 ≤ M ≤ 7 | 146A (146), on 13A, 20.1, 69A′, 23.0(b), 146.1 | ET passed (algebra) |
| 2b, M ≥ 8, 12 ∈ T | 157.1, 157A (157), on 13A, 20.1(a), 42B, Fact N | — |
| 2c, M ≥ 8, 12 ∉ T | 168.1(a) (168) → 167.1 (167): (E0), (E1), (E2) → 166.1 to 166.3, 166A, 166B (166) | FK, FL, FM unrun (algebra); FB, FH must find no real solution |
| 2d, M = 2, m ≥ 3 | 161A (161): structure (P), no residual; on 13A, 20.1, 20.2, 42B, 8E, Fact N, 69A′ | FF unrun (algebra) |
| 2e, M = 2, m = 2 | 158.1 to 158.3, 158A, 158B (158): (P) or (R-I). (R-I), 12 ∈ T: 159A (159). 12 ∉ T: 168.1(b) → 167.1 → 166B | FD, FE must find no real solution |
| 3, structure (P) | 15A, 16, 18C, 19A, 20A, 21A (15 to 21), on 13A | their own scripts, exact |
| 8 | 153A (= 49A; 42.1, 42B, 8E, 152.1) gives dim W_4 = 1; 71.2, 71.1 + (TT), 162.1, 71A(1), (2), (4), 72A; pattern (iii): 72B + BW | BW exact (Gröbner basis); FG unrun (algebra) |
| 15, (5-R) | 153A + Z′-count (168.2); earlier route 118B | — |
| 18, 12 ∈ T | 153A (12 ∉ T) (168.2); earlier route 130A | — |
| 20a | 153A + Z′-count (168.2); earlier route 134A | EH A4 |
| 21 | 22.3, 22.4, 22A to C, 23.0 to 23.2, 23A to D leave L-L2 and L-K. L-L2: 136C, 137B. L-K: 136.1, 136A, 136B, 137A, 138.1, 138A, 138.2, 138B, 139.1, 139A. Second derivation: 148.1 to 148.4, 148A | EK F3, EL D1 to D3 and E2, EU C3: exact, ALL PASS |
| 22a to 22c | 20.1, 20B, 69A, 69A′; 12 ∈ S: 136.1, 136A, 136B, 137.1, 137A; case (II): 138.1, 139A; case (I), m = 4: 139B | EJ, EL, EM passed |
| 22d, (I5) | frame 139.2, 139.3, 140.1 to 140.4; position of t: 165.1 (t = 9 and t ≤ 7 empty; t = 8 gives y = (1 + w)/2); 164.2, 165.2 (sextic S, two real roots); 169.1, 169A; ending 164A | FN (new) or FI: exact, unrun; FJ unrun (algebra). EN, EO not used |

**(c) What a complete proof under D(1) still needs.**

- **N1. Run the scripts of this run** (EX to FN).
  - FN C1 (or FI B3) decides row 22d exactly. If it fails, D3 prints the values at the real roots, and the leaf is back on the numbers of 164A.
  - FJ checks the algebra of 165.1, on which y = (1 + w)/2 rests.
  - FK, FL, FM, FF, FG check algebra used in rows 2, 3, 8.
  - FH, FB, FD, FE eliminate (E0) to (E2). They must report no real solution. A real solution would contradict 166B and show an error in 166 or 167.
- **N2. Exact certificates for the endings on numbers.** The device is 142.1 with Script EP. The formulas are in replies this run could not see: (R9) of 118A, 123A, 128B; the table of 106; BI, BU, BD(d1), CW, DF, DG to DL, DQ, DR, DU to DY. Whoever assembles the document pastes them into EP.
- **N3. Citations.** Butcher (1985): no explicit 11-stage method of order 9 (used for Lemma 6 = W2.3). Nothing of Fang's is cited without proof: Lemmas 5 and 8 are re-proved in 58, strict growth in 145, the parts of Theorem 3 in 14, and Theorem 2 is replaced by Theorem H.
- **N4. Row 17.** Confirm from the logs that AD to AF and BE are exact, or re-certify them (for BE one certified value at one root of D suffices, by 142.1).
- **N5. Row 8, pattern (iii).** Read session 72's (S1) and its step (★), and the output of BW, against 72B.
- **N6. Reading.** Nothing after session 59 has been read by a second model or a person. In this run, 153A, 157A, 158A, 159A, 161A, 165.1 and 166B were each refereed once, by the following session.
- **N7. Outside this run:** c_12 ≠ 1 (row 23).

**(d) The weakest points, in order.**

1. **153A (= 49A) and 13A carry almost every row.** 13A had the ChatGPT reading. 153A had none, and since session 153 it also decides (X3e), (5-R), row 18 with 12 ∈ T and row 20a. Its inputs are short: 42.1, 42B, 8E, 152.1, all in Appendix 3 A.
2. **Endings on numbers in six rows** (N2). Margins are 10⁻³ to 10⁻⁵ at 50 to 70 digits, so an error would be in a formula.
3. **Theorem H is ten sessions old and long.** The step from "(P) is proved" to "(P) is empty" uses sessions 15 to 21, which were written with Fang's Theorem 2 as hypothesis. I could not check that they use nothing of it beyond structure (P) as 158A and 161A state it (two cancelling pairs, z ∈ {2, 3}, distinct nodes on the other weighted stages). **[not verifiable from visible text]**
4. **Row 22d** rests on hand values until FN or FI is run, and on 165.1(c), which no script output has confirmed.
5. **Frames and case trees not re-read since they were written:** 26A (all of m = 1), 22A (all of m = 2), 69A′; 121A, 127A; 131A, 133A to C; 84A, 86B, 90A, 92A, 101.1; the hand frames of row 21.
6. **Row 17** (N4) and **pattern (iii) of row 8** (N5).
7. The linear tests of CN and CP failed their own rank checks; no row leans on them (143).

## 4. Computations to run

**Script FN.**

*Purpose.* Exact certificate for row 22, leaf (I5), piece t = 8 (Theorem 169A), with exact checks of Lemma 169.1.
- A1 to A4: (L5g) in product form; its values at Y = W/2; c_8 = w; the ratio of 169.1(e).
- B1 to B3: the twin condition is const·(w − 1)S(w); the quadratic gL for (p, q); L ≠ 0 at the roots of S.
- C0, C1: Φ(q) = numerator of Θ(p, q)/p² with p = (p + q) − q, reduced modulo S. Res_q(gL, Φ) is the product over both orderings (142.1(a)). C0 fails if Φ vanishes modulo S; C1 fails if the resultant is zero or shares a root with S.
- D1 to D3: the real roots at 40 digits, the node sets compared with 164A's, and Θ in both orderings.

*Confirming outcome.* ALL PASS. C1 then holds at every root of S, real or complex, and row 22d moves to "exact".

*Refuting outcomes.*
- FAIL A1 to A4: Lemma 169.1 is wrong.
- FAIL B1: the sextic is not the twin condition.
- FAIL D2: my m_λ data disagree with 164A's node sets.
- FAIL C1 with D3 passing: the leaf stays on numbers.
- FAIL D3: a point survives (L1). It is then a candidate for the remaining equations of 141A (agenda item 5).

*Comparison printed, not judged.* The last column prints Θ in the C-normalisation. If 164A used it, the values are −1.738, +0.129 (w > 0) and +0.353, −0.368 (w < 0). I cannot see 164A's normalisation, so only nonvanishing is tested.

*Not tested.* y = (1 + w)/2 (165.1(c)) and the frame of (I5).

*Expected time.* Under one minute.

```python
import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, w, p, q, s, W, Y, X = sp.symbols('t w p q s W Y X')
D = lambda x: x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
Dt = lambda x: D(1 - x)
S = 294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1
y = (1 + w)/2
# A: column u_2 (Lemma 169.1); W = 1-w, Y = 1-y, X = 1-q
I = lambda Z: sp.integrate(sp.expand(-s*(Y - s)*(W - s)), (s, 0, Z))
xi10, xi3 = Y**2/2, W**2*(3*Y - 2*W)/(2*Y)
den = (W - X)/(W - Y)*I(Y)/xi10 + (X - Y)/(W - Y)*I(W)/xi3
Bp = 3*X*(W - Y) - W*(4*W - 5*Y)
xi2 = X**2*(3*Y - 2*W)*(6*Y*W - 4*(Y + W)*X + 3*X**2)/(2*Y*Bp)
rep("A1 (L5g): xi_2 * [interpolated bracket] = I_q(k)", sp.cancel(xi2*den - I(X)) == 0)
h = lambda e: sp.cancel(e.subs(Y, W/2))
rep("A2 at Y = W/2: xi_10, xi_3, xi_2 = W^2/8, -W^2/2, X^2 (W-X)/W",
    h(xi10 - W**2/8) == 0 and h(xi3 + W**2/2) == 0 and sp.cancel(h(xi2) - X**2*(W - X)/W) == 0)
rep("A3 at Y = W/2 a T-column between u_2 and u_3 has node w (B' = 0 gives X = W)",
    sp.solve(h(Bp), X) == [W])
f = [h(-W/xi3), h(-Y/xi10), h(-X/xi2)]
rep("A4 Q(w):Q(y):Q(q) = D(w) : -2 D(y) : -W^2 D(q)/(2 X (W-X))",
    sp.cancel(f[1]/f[0] + 2) == 0 and sp.cancel(f[2]/f[0] + W**2/(2*X*(W - X))) == 0)
# B: the twin condition and the quadratic for (p, q)
PS = sp.Poly(S, w)
cst = sp.cancel(sp.expand(D(w)*Dt(y) - Dt(w)*D(y))/((w - 1)*S))
rep("B1 twin condition of w and (1+w)/2 is const*(w-1)*S(w)", cst.is_number and cst != 0, "const = %s" % cst)
print("INFO factors of S over Q:", sp.factor_list(S), flush=True)
k3 = sp.Poly(sp.cancel(sp.expand(D(w)*Dt(t) - Dt(w)*D(t))/(t - w)), t)
L, c2, c1, c0 = k3.all_coeffs()
gL = L*q**2 + (c2 + L*y)*q + (c1 + y*(c2 + L*y))
k3y = k3.as_expr().subs(t, y)
rep("B2 k3(t) = (t - y) gL(t) + k3(y), and k3(y) = const*S",
    sp.expand(k3.as_expr() - (t - y)*gL.subs(q, t) - k3y) == 0 and sp.cancel(k3y/S).is_number)
rep("B3 at every root of S: L != 0 and w not in {0, 1, -1}",
    sp.gcd(sp.Poly(L, w), PS).degree() == 0 and all(S.subs(w, v) != 0 for v in (0, 1, -1)))
# C: the test (L1): Theta(p,q) = int_0^p s Q(s) ds, divided by p^2
J = lambda a, b: (3*p**2 - 4*(a + b)*p + 6*a*b)/12
Th = (D(w)*J(y, q)/((w - y)*(w - q)) - 2*D(y)*J(w, q)/((y - w)*(y - q))
      - (1 - w)**2*D(q)/(2*(1 - q)*(q - w))*J(w, y)/((q - w)*(q - y)))
N = sp.fraction(sp.cancel(Th))[0]
Phi = sp.fraction(sp.cancel(N.subs(p, -(c2 + L*y)/L - q)))[0]
def redS(e):
    P = sp.Poly(sp.expand(e), q)
    return sp.expand(sum(sp.rem(cf, S, w)*q**m for (m,), cf in P.terms()))
Phi_r, g_r = redS(Phi), redS(gL)
rep("C0 Phi is not zero modulo S (the test is not vacuous)", Phi_r != 0)
Res = sp.expand(sp.resultant(g_r, Phi_r, q))
Gc = sp.gcd(sp.Poly(Res, w), PS)
exact = (Res != 0) and Gc.degree() == 0
rep("C1 EXACT: Theta(p,q)*Theta(q,p) != 0 at every root of S (gcd(Res_q(gL, Phi), S) = 1)",
    exact, "gcd degree = %s" % Gc.degree())
# D: numbers at the real roots
exp_nodes = [[0.13542, 0.40363, 0.70182, 0.91977], [-0.61808, 0.19096, 0.52537, 0.83957]]
tiny = sp.Float(10)**-30
rts = sorted([sp.re(r) for r in PS.nroots(n=40) if abs(sp.im(r)) < tiny], reverse=True)
rep("D1 S has exactly two real roots, one positive and one negative", len(rts) == 2 and rts[-1] < 0 < rts[0])
vals = []
for w0, en in zip(rts, exp_nodes):
    qr = sp.Poly(gL.subs(w, w0), q).nroots(n=40)
    real = all(abs(sp.im(r)) < tiny for r in qr); qr = [sp.re(r) for r in qr]
    nodes = sorted([w0, (1 + w0)/2] + qr); lam = D(w0)/(D(w0) - Dt(w0))
    rep("D2 nodes at w = %s are real and agree with 164A's set" % sp.N(w0, 8),
        real and all(abs(a - b) < 1e-4 for a, b in zip(nodes, en)),
        "nodes = %s, lambda = %s" % ([sp.N(v, 8) for v in nodes], sp.N(lam, 8)))
    for p0, q0 in ((qr[0], qr[1]), (qr[1], qr[0])):
        v = sp.N(Th.subs({w: w0, p: p0, q: q0}), 30); vals.append(abs(v))
        print("  p = %s, q = %s: Theta/p^2 = %s; Theta in C-normalisation = %s"
              % (sp.N(p0, 8), sp.N(q0, 8), sp.N(v, 12), sp.N(v*p0**2/(-R(4, 9)*lam), 12)), flush=True)
rep("D3 NUMBERS: |Theta/p^2| > 1e-6 in both orderings at both real roots",
    len(vals) == 4 and min(vals) > 1e-6, "smallest = %s" % (sp.N(min(vals), 6) if vals else None))
allok = all(ok)
print("VERDICT: " + ("row 22, leaf (I5), t = 8: EMPTY. C1 is exact and holds at every root of S, real or "
      "complex, in both orderings of (p, q); D1-D3 are 40-digit numbers." if exact else
      "NOT decided exactly (C1 failed); D3 gives the numbers at the real roots.")
      + " A1-A4 and B1-B3 are exact identities. NOT tested: y = (1+w)/2 (165.1(c)) and the frame of (I5).")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
```

**Scripts EX to FM** stay as proposed and are not re-issued.
