# Notebook of the fifth Fable research run on order 9 with 12 stages (11 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md, 17 to 33 in ..\fable-12stage-2026-12-10\NOTEBOOK.md, 34 to 53 in ..\fable-12stage-2026-12-10-run3\NOTEBOOK.md and 54 to 62 in ..\fable-12stage-2026-12-11\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the computations proposed in this run has been run.



---

<!-- session 63, 2026-12-11 13:32, 17 min -->

## 1. STATE

**Headline.** Nothing was run in this session. Appendix 4's outputs for Scripts BF to BM are now used.

- **D2, leaf L-α, residual (X1-67): empty, by hand proof (Theorem 63A).** So row M = 0, z = 1 is empty for c_12 = 1, given the chain 34A–42A and Lemmas 54.1, 54.2.
- **The brief's question.** Stage 9 cannot sit at the node of stage 8 inside (X1-67). The residual is defined by ν = 8 node values on stages 1, 3, …, 11 (F2). With c_9 = c_8 there are at most seven, so every node sum of Δ_2 vanishes. That is sub-leaf (Z), which 39A, 41A and 42A closed. Lemma 54.1 does not survive c_9 = c_8, because it divides by nonzero node sums.
- **New tool (Lemma 63.1, commutator defect).** For v ∈ E_j, X(v) := A(Av + c∘v) − c∘Av lies in D_{j+2}. If v vanishes below stage m, then X(v) vanishes on stages ≤ m and X(v)_{m+1} = (c_m − c_{m+1})·a_{m+1,m}·v_m.
- **How it closes the leaf.** With ψ = (c − y)∘(π(c) − π(x)e_2), which lives on stages ≥ 8, the seven coordinates of X(ψ) in D_6 are killed by stages 2 to 8. So X(ψ) = 0 and a_98 = 0. Then stages 8 and 9 both make the quintic Ξ_1 of 54A(i) vanish, which gives it six distinct roots. But Ξ_1 ≢ 0 at both pairs.
- **BF's double root.** Inside the frame, X(ψ) = 0 forces (1 + e_1)·Ξ_2 = (t − c_8)·Ξ_1, so c** = c_8, which is what Script BF found. The proof of 63A does not use this identity.
- **R.** Lemma 62.1, Theorem 62A and Proposition 62B are refereed and stand.

**Master table** (12 stages, order 9; "c_12 = 1" and "D(1)" are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| M = 0, z = 1, repeated node (L-α) | **empty: proof** (new) | 34A–42A, 54.1, 54.2, **63A**; AN, BC, BF |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0; z = 6 with b_1 ≠ 0 and T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 4, (Sep) | empty: proof | 55A–56B; BH |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5 on five nodes | **empty: proof + computation** (BI is now in) | 57A; BI |
| L-W4, z = 6, b_1 ≠ 0: \|T\| = 5 with m = 2; (X6) | open | — |
| L-W4, b_1 = 0, z = 7, no Z_0-stage at c_11 | empty: proof, except (X_1) | 60A, 61.1, 62A; BL, BM |
| L-W4, b_1 = 0, z = 7: (7-I), (7-II), (X_1) | open: framed; lead 62C | 62A, 62B |
| L-W4, b_1 = 0, z = 5, 6 | open | 60B |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A; AD–AF, BE |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest open | 20B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. No pending script is left that could produce one.

**Established this session.**
- **[CHECKED]** Lemma 62.1, Theorem 62A, Proposition 62B. No error.
- **[CHECKED]** ν ≤ 7 forces zero node sums of Δ_2, so 54A(iv) ("a root at a node kills the pair") is correct inside (X1-67).
- **[PROOF]** Lemma 63.1, for any explicit tableau.
- **[PROOF, given F1–F5, 54.1, 54.2]** Lemma 63.2: in (X1-67), X(ψ) = 0 and a_98 = 0.
- **[PROOF, given the same, the pair list of AN/BC, D(2u) ≠ 0, and Ξ_1 ≢ 0]** Theorem 63A: (X1-67) is empty. There are two certificates for Ξ_1 ≢ 0:
  - BF found Ξ_1 of exact degree 5 with a finite fifth root c*.
  - By hand: Ξ_1 ≡ 0 would force y = I_1(u)/I_0(u), which equals 0.619 and 0.0888 at the two pairs, against y = 1.336 and 0.359.
- **[PROOF inside the frame]** (1 + e_1)·Ξ_2 = (t − c_8)·Ξ_1. Script BN reports whether session 54's recipe polynomials satisfy it.

**Where 12 stages is used.** Through Theorem S (dim D_6 ≤ 7), which makes stages 2 to 8 enough to determine an element of D_6.

**Resting on.** 63A is a hand proof, unread. It cites F1–F5 and the chain 34A–42A (hand proofs, each read once) and Lemmas 54.1, 54.2. I re-derived 54.1 and 54.2 from F1–F5, with F4 quoted.

**Agenda.**
- R: settled through 62B; 63.1–63A are unread.
- A, B, C, D: settled.
- D2: settled. L-α is empty for c_12 = 1.
- E: in progress. Open:
  - L-W4 with z = 6, b_1 ≠ 0: |T| = 5 with m = 2, and (X6);
  - L-W4 with b_1 = 0: z = 7 in (7-I), (7-II), (X_1); z = 5, 6;
  - L-α3Z, L-L2, L-K, L-M1m3.
- F: c_12 ≠ 1 open.
- H: in progress.
- G: stands as session 61's synthesis plus session 62's 3.5, with this table. Reissue near the end.

**Plan** (about 17 sessions after this one).
- 64: lead 62C.
- 65–66: |T| = 5 with m = 2, and (X6), for z = 6 and z = 7 together.
- 67: L-W4 with b_1 = 0, z = 5, 6.
- 68–71: L-α3Z. Try Lemma 63.1 on its row side first.
- 72–73: L-L2, L-K, L-M1m3.
- 74–76: F.
- 77: H.
- 78: G.
- 79–80: buffer and final G.

**Where session 64 should start.**
1. Referee 63.1–63A; it is short.
2. Lead 62C. The STATEs of sessions 56 and 57 are in Appendix 3, so re-prove 57A(a)–(d) in setting Σ7 from 62B. Check that columns 10, 9, 8 never use column 1 or b_1.
3. If it transfers, (7-I) on five nodes is empty by Res(D(t), D(2t)) ≠ 0 (Script BM).

```json
{"session": 63, "item": "R+D2",
 "verdict": "Leaf L-alpha: the residual (X1-67) is empty by hand proof (Theorem 63A), so row M = 0, z = 1 is empty for c_12 = 1, given the chain 34A-42A and Lemmas 54.1, 54.2. Tool (Lemma 63.1, commutator defect): X(v) = A(Av + c*v) - c*Av lies in D_{j+2} for v in E_j, vanishes on stages <= m if v vanishes below stage m, and X(v)_{m+1} = (c_m - c_{m+1}) a_{m+1,m} v_m. With psi = (c - y)(pi(c) - pi(x) e_2), supported on stages >= 8, the seven D_6-coordinates of X(psi) are killed by stages 2..8, so X(psi) = 0 and a_98 = 0; then stages 8 and 9 both annihilate the quintic Xi_1 of 54A(i), giving it six distinct roots, while Xi_1 is not zero at either pair (BF: degree 5; hand certificate y != I_1/I_0). Stage 9 at the node of stage 8 is not in (X1-67): it gives nu <= 7, zero node sums of Delta_2, i.e. sub-leaf (Z), closed by 39A-42A. Inside the frame (1+e_1) Xi_2 = (t - c_8) Xi_1, the double root Script BF found. Session 62 (62.1, 62A, 62B) refereed, stands. Nothing run; Script BN re-checks the exact facts.",
 "status": {"R": "settled through 62B; 63.1-63A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, hand proof given 34A-42A, 54.1, 54.2; Script BN re-checks Xi_1 != 0)", "E": "in progress: open are L-W4 z = 6, b_1 != 0 (|T| = 5 with m = 2; (X6)); L-W4 b_1 = 0 (z = 7: (7-I), (7-II), (X_1); z = 5, 6); L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 61 + 62 with this session's table; reissue near the end of the run", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: lead 62C (L-W4, b_1 = 0, z = 7: re-prove 57A(a)-(d) in the setting of 62B), then |T| = 5 with m = 2 and (X6)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 62.1 [CHECKED].**
- (a) For m ≥ 3, c^j∘τ ∈ E_{j+2} and Δ_2 kills E_6. So Σ_T Δ_2(t)Q(c_t)c_t^j = 0 for j ≤ 4. Z_0 ≠ ∅ gives |T| ≤ 5, the 5×5 Vandermonde matrix applies, and Q ≠ 0 on T.
- (b) τ_g = (c − h)τ/(g − h) ∈ E_3 and τ_g² = τ_g∘τ ∈ E_5, so Σ s_iτ_i = Σ s_iτ_i² = 0. Two values give s = 0. Three values give the line 1/(τ_iΠ′(τ_i)), whose sum is −1/Π(0) = 1/(τ_1τ_2τ_3); Script BM confirms this. Class sizes are (2,2) or (3,2), so four values cannot occur.
- (c) |U′| = 11 − |T| ≤ 7 and Δ_2 kills c^j for j ≤ 6. In case (X) the measure sits on at most 1 + 6 points.

**Theorem 62A [CHECKED].**
- Δ_2(11) = b_11(1 − c_11)²/2, by D(1) at column 11.
- The class of y_1 in U′ is stage 11 plus E_1, since the weighted nodes are distinct and y_1 ∈ (0, 1).
- For a zero-weight e, D(1) at column e turns Δ_2(e) into −Σ b_{k_j}x_ja_{k_j,e}.

**Proposition 62B [CHECKED].** (a) to (d) re-derived. In (d), kA is supported below p = top(k), so it lies in 𝒩 and its ε-coefficient vanishes at stage 11.

No error. Lead 62C remains a conjecture.

**Appendix 4 against session 62's "pending".** BI closes |T| = 5 on five nodes. BL and BM certify (R1), (R2) and the 2:1 fact. BF refutes the conjecture c** ≠ c‴; section 3 uses that.

## 3. Work

### 3.1 Stage 9 at the node of stage 8 [CHECKED]

- Δ_2 kills c^k for k ≤ 6.
- Δ_2(12) = 0, by D(1) and c_12 = 1.
- Δ_2(2) = b·(c∘q) = 0, because c∘q ∈ D_4.

So the node sums of Δ_2 over the ν node values of stages 1, 3, …, 11 satisfy seven Vandermonde equations. If ν ≤ 7 they all vanish.

In (X1-67), c_4 = c_5 and c_6 = c_7 give ν = 8 with nonzero node sums p_0/Π_8′ (F2). A further coincidence c_9 = c_8 gives ν ≤ 7. That configuration is sub-leaf (Z) of session 39, which is empty by 39A, 41A and 42A. I cite those from their verdict lines and cannot see the proofs.

Hence:
- Inside (X1-67) the nodes 0, u, a, y, c_8, …, c_11 are distinct, and 54A(iv) is right to treat a root at a node as fatal.
- Lemma 54.1 needs Δ_2(i) ≠ 0 at stages 8 and 9 separately. It fails when c_9 = c_8, where only the class sum is known and that sum is 0.
- By BF, both row-9 sextics have all six roots in {0, u, a, y, c_8}. The agreement is to 97 digits and is not an exact statement. Theorem 63A below removes the need for exactness.

### 3.2 Lemma 63.1 (commutator defect) [PROOF]

**Statement.** Let (A, c) be any explicit tableau and v ∈ E_j, with interpretation p. Put X(v) := A(Av + c∘v) − c∘Av.

(a) X(v) ∈ D_{j+2}.

(b) If v_i = 0 for all i < m, then X(v)_i = 0 for i ≤ m and X(v)_{m+1} = (c_m − c_{m+1})·a_{m+1,m}·v_m.

**Proof.**
- (a) X(v) is an expression of degree ≤ j + 2. With P = ∫_0^t p, its interpretation is ∫_0^t (P + sp) ds − tP = 0, because (sP)′ = P + sp.
- (b) (Av)_i = Σ_{m≤k<i} a_ik v_k vanishes for i ≤ m. So (Av + c∘v)_k = 0 for k < m, and the first term of X vanishes for i ≤ m. At i = m + 1 it equals a_{m+1,m}c_mv_m, and c_{m+1}(Av)_{m+1} = c_{m+1}a_{m+1,m}v_m. ∎

**Use.** If the stages ≤ m determine every element of D_{j+2}, then X(v) = 0. So either a_{m+1,m} = 0 or c_{m+1} = c_m.

### 3.3 Lemma 63.2 [PROOF, given F1–F5 and Lemmas 54.1, 54.2]

Frame and notation are those of session 54's 3.1: x, u, a = 2u, y, q = Ae_2, π = t(t − u)(t − a), with k and θ from 54.1. In addition:
- g = (t − y)π and G = ∫_0^t g;
- W = (t − a)(t − y)k;
- p° := π(c) − π(x)e_2, which lies in E_3 because e_2 ∈ D_3;
- ψ := (c − y)∘p° ∈ E_4 and Ξ := Aψ ∈ E_5.

**(a)** p° vanishes on stages 1 to 5 and ψ on stages 1 to 7. ψ_j = g(c_j) for j ≥ 8, and ψ_8 ≠ 0 by F2. So Ξ_i = 0 for i ≤ 8 and Ξ_9 = a_98ψ_8.

**(b)** Ξ − G(c) ∈ D_5 = span(e_2, qP_2(c), cD(c)). Write Ξ = G(c) + γ′e_2 + w_1(c)q + νcD(c).
- Stages 4, 5 (q_4 ≠ q_5): w_1(a) = 0 and ν = −G(a)/(aD(a)) = 2u⁴/(15D(a)).
- Stages 6, 7 (q_6 ≠ q_7): w_1(y) = 0 and G(y) + νyD(y) = 0. This is the second pair equation: G(y) = −(y³/60)(3y² − 15uy + 20u²).
- So w_1 = λ(t − a)(t − y). On a simple stage, q_i = θc_ik(c_i) gives Ξ_i = Ξ_1(c_i), where Ξ_1 := G + λθ·tW + ν·tD has degree ≤ 5.
- Ξ_1 vanishes at 0, a, y, at u (stage 3) and at c_8 (stage 8). So Ξ_1 = e_1(t − c_8)g(t) with e_1 = 1/5 + λθ + ν.
- This Ξ_1 is H − yζ of 54A(i), because Ξ = A(c∘p°) − yAp°.

**(c) X(ψ) = 0.**
- By 63.1, X := X(ψ) ∈ D_6 and X_i = 0 for i ≤ 8.
- By 54.2, X = γe_2 + w(c)q + (α + βc)cD(c) with deg w ≤ 3.
- Stages 4, 5: w(a) = 0 and α + βa = 0, since D(a) ≠ 0.
- Stages 6, 7: w(y) = 0 and α + βy = 0, since D(y) ≠ 0.
- a ≠ y, so α = β = 0.
- Stage 3: w(u) = 0, since q_3 = u²/(2x) ≠ 0.
- Stage 8: w(c_8) = 0, since q_8 = θc_8k(c_8) ≠ 0 by 54.1.
- The cubic w has four distinct roots, so w = 0. Stage 2 gives γ = 0.

**(d) a_98 = 0.** By 63.1(b), 0 = X_9 = (c_8 − c_9)a_98ψ_8, and c_9 ≠ c_8 by F2. ∎

Check of the D_6 basis used in (c) **[CHECKED]**:
- dim D_6 ≤ 7 by Theorem S with L_6 = ℝΔ_2 ≠ 0;
- the seven vectors e_2, q∘c^j (j ≤ 3), cD(c), c²D(c) are independent by 54.2's argument (stage 12, stages 4/5, then the simple stages).

Check of 54.1 **[CHECKED, given F2, F4]**: q_i = μ_iω_i/Δ_2(i), with μ_i = m_0/Π_7′(c_i), Δ_2(i) = p_0/(c_iΠ_7′(c_i)) and ω_i = −E·k(c_i). So q_i = θc_ik(c_i) with θ = −m_0E/p_0.

### 3.4 Theorem 63A [PROOF, given F1–F5, 54.1, 54.2, the pair list and Ξ_1 ≢ 0]

**Statement.** The residual (X1-67) is empty. With 34A–42A, leaf L-α is empty under D(1), hence for c_12 = 1 by 59A.

**Proof.**
- By 63.2(d) and (a), Ξ_9 = 0.
- Stage 9 is simple, so Ξ_9 = Ξ_1(c_9) = e_1(c_9 − c_8)g(c_9).
- By F2, c_9 ∉ {0, u, a, y, c_8}. So e_1 = 0 and Ξ_1 ≡ 0.
- At both pairs Ξ_1 ≢ 0. ∎

**Ξ_1 ≢ 0, first certificate.** Script BF found Ξ_1 of degree 5 with a finite fifth root c* at both pairs, at 60 and at 100 digits.

**Ξ_1 ≢ 0, second certificate, by hand.**
- If Ξ_1 ≡ 0, then G = −t(λθW + νD).
- t(1 − t)W ⊥ P_2, because (t − a)K_3(t, a) is orthogonal to P_2 for the weight t(1 − t). This is the fact behind Remark 54.3, which BF confirmed.
- tD ⊥ P_3.
- So ∫_0^1 (1 − t)G = 0.
- With G = G_1 − yG_0 this reads y = I_1/I_0, where I_0 = 1/120 − u/20 + u²/12 > 0 and I_1 = 1/210 − u/40 + u²/30.
- Pair 1: I_1/I_0 = 0.619 against y = 1.336. Pair 2: I_1/I_0 = 0.0888 against y = 0.359.

**Hand value at pair 2.** ν = −1.530, k(u) = −0.0655, λθ = 2.063, so e_1 = 0.733. From the t-coefficient, e_1·u·a·y·c* = λθW(0) + νD(0) = −0.01094, so c* = −0.1066. BF has −0.10680.

**What the proof does not use.** Row 10, row 11, the b-side, and any equality of high-precision roots.

### 3.5 The double root found by BF [PROOF inside the frame; NEEDS COMPUTATION for the recipe polynomials]

Inside the frame, 63.2(b) gives the vector identity Ξ = e_1(c − c_8)∘ψ + ϑe_12:
- on stages 1, 2, 4, 5, 6, 7 both sides vanish;
- on simple stages it is Ξ_1 = e_1(t − c_8)g;
- stage 12 defines ϑ.

Since Ae_12 = 0, AΞ = e_1V with V := A((c − c_8)∘ψ). V is the vector behind session 54's Ξ_2. Then X(ψ) = 0 reads

 (1 + e_1)·V = (c − c_8)∘Ξ, that is, (1 + e_1)·Ξ_2(t) = (t − c_8)·Ξ_1(t).

So Ξ_2 has the double root c_8, which is BF's c** = c*.

The derivation uses stages 9 to 11 of a method that does not exist. Session 54's Ξ_2 is built from rows ≤ 8 alone. Whether that recipe polynomial satisfies the identity with the constant 1/(1 + e_1) is therefore a computation. Script BN reports it. Neither outcome touches 63A.

### 3.6 Remarks for later sessions

- **[SKETCH]** Lemma 63.1 applies wherever some v ∈ E_j is supported on high stages and D_{j+2} is determined by the low stages. In shape (α3), which is L-α3Z and the m = 1 leaves, the frame has the same D_5 and D_6 type, built from 1_T, η and cD(c). The row side there should be tried with v = (node polynomial vanishing on the low nodes)∘(a low defect).
- The first L-α3Z sub-leaf, M = 0 with Z = {1, 2}, is (α) with b_1 = 0. Lemmas 63.1 and 63.2 do not use b_1. Whether F2 and F4 do is still unread.

## 4. Computations to run

**Script BN (session 63).**

*Purpose.* It checks the exact and numerical facts around Theorem 63A:
1. K_3 is the degree-3 reproducing kernel for the weight t(1 − t): K_3(1, 2u) = 120C(u) and (t − τ)K_3 ⊥ P_2.
2. The interpretation of X(v) is zero, and 63.1(b) holds on a random explicit 12-stage tableau.
3. The two forms of the second pair equation agree.
4. At both pairs, recomputed to 100 digits:
   - Ξ_1 = H − yζ vanishes at 0, u, a, y;
   - e_1 ≠ 0;
   - c* agrees with BF;
   - ∫_0^1 (1 − t)Ξ_1 = I_1 − yI_0 ≠ 0;
   - t(1 − t)W ⊥ P_2.
5. Session 54's recipe sextic Ξ_2 is a multiple r·(t − c*)·Ξ_1.
6. An INFO line: whether r = 1/(1 + e_1).

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.*
- A FAIL on "e_1 != 0" or on the hand certificate removes the last step of 63A at that pair.
- A FAIL in part 2 means a slip in Lemma 63.1.
- A FAIL on proportionality would contradict BF.
- The INFO line decides only whether 3.5's constant holds for the recipe polynomials.

*Expected time.* Under 20 seconds.

```python
import random
import sympy as sp
import mpmath as mp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

# ---------- Part 1: exact facts ----------
t, s, tau, U, Y = sp.symbols('t s tau u y')
Dx = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, (i + j + 2)*(i + j + 3)))
Gi = Gm.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*tau**j for i in range(4) for j in range(4)))
C = 168*U**3 - 112*U**2 + 21*U - 1
out("K_3(1,2u) = 120 C(u) (K_3 = reproducing kernel, weight t(1-t))",
    sp.expand(K3.subs({t: 1, tau: 2*U}) - 120*C) == 0)
out("(t-tau) K_3(t,tau) is orthogonal to P_2 for the weight t(1-t)",
    all(sp.expand(sp.integrate(sp.expand(t*(1 - t)*(t - tau)*K3*t**j), (t, 0, 1))) == 0
        for j in range(3)))

J = lambda f: sp.integrate(f.subs(t, s), (s, 0, t))
out("interpretation of X(v) = A(Av + c v) - c Av is zero (monomials to degree 6)",
    all(sp.expand(J(J(t**n) + t*t**n) - t*J(t**n)) == 0 for n in range(7)))

random.seed(63)
n = 12
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = R(random.randint(-9, 9), random.randint(1, 9))
c = A*sp.ones(n, 1)
good = True
for m in (8, 5, 3):
    v = sp.zeros(n, 1)
    for i in range(m - 1, n):
        v[i] = R(random.randint(1, 9), random.randint(1, 9))
    Av = A*v
    X = A*(Av + sp.Matrix([c[i]*v[i] for i in range(n)])) - sp.Matrix([c[i]*Av[i] for i in range(n)])
    good = good and all(X[i] == 0 for i in range(m)) \
        and X[m] == (c[m - 1] - c[m])*A[m, m - 1]*v[m - 1]
out("Lemma 63.1(b) on a random explicit 12-stage tableau (m = 8, 5, 3)", good)

gs = (s - Y)*s*(s - U)*(s - 2*U)
Gsym = lambda z: sp.integrate(gs, (s, 0, z))
pe = 8*U**4*Dx(Y) - Dx(2*U)*Y**2*(3*Y**2 - 15*U*Y + 20*U**2)
out("pair equation: G(a) y D(y) - G(y) a D(a) = -(u y/30) * (38C's equation)",
    sp.expand(Gsym(2*U)*Y*Dx(Y) - Gsym(Y)*2*U*Dx(2*U) + U*Y*pe/30) == 0)

# ---------- Part 2: the two pairs, 100 digits ----------
mp.mp.dps = 110
TOL = mp.mpf(10)**(-80)
def q2m(r):
    r = sp.Rational(r)
    return mp.mpf(int(r.p))/mp.mpf(int(r.q))
def padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else mp.mpf(0)) + (q[i] if i < len(q) else mp.mpf(0)) for i in range(m)]
def psc(a, p): return [a*z for z in p]
def pmul(p, q):
    r = [mp.mpf(0)]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a*b
    return r
def pev(p, z):
    v = mp.mpf(0)
    for cf in reversed(p):
        v = v*z + cf
    return v
def pint01(p): return sum(cf/(i + 1) for i, cf in enumerate(p))
def pdivlin(p, r):
    m = len(p) - 1
    b = [mp.mpf(0)]*m
    b[m - 1] = p[m]
    for k in range(m - 1, 0, -1):
        b[k - 1] = p[k] + r*b[k]
    return b, p[0] + r*b[0]
def lagr(xs, ys):
    res = [mp.mpf(0)]
    for i, xi in enumerate(xs):
        num, den = [mp.mpf(1)], mp.mpf(1)
        for j, xj in enumerate(xs):
            if j != i:
                num = pmul(num, [-xj, mp.mpf(1)])
                den *= (xi - xj)
        res = padd(res, psc(ys[i]/den, num))
    return res
def pmax(p): return max(abs(z) for z in p)

Kc = [sp.Poly(K3, t).coeff_monomial(t**i) for i in range(4)]
def evtau(expr, val):
    v = mp.mpf(0)
    for cc in sp.Poly(expr, tau).all_coeffs():
        v = v*val + q2m(cc)
    return v
Dm = [q2m(R(5, 126)), q2m(R(-10, 21)), q2m(R(5, 3)), q2m(R(-20, 9)), mp.mpf(1)]
Dn = lambda z: pev(Dm, z)
f1 = lambda u, y: sum(evtau(Kc[i], 2*u)*y**i for i in range(4))
f2 = lambda u, y: 8*u**4*Dn(y) - Dn(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)

pairs = [("1", '0.232705638291241', '1.33618959076265', '3.32317006854381632529836417953'),
         ("2", '0.441617116131536', '0.358927336423818', '-0.106801668982179199108534739223')]
for name, u0, y0, cBF in pairs:
    print("--- pair", name, "---", flush=True)
    sol = mp.findroot(lambda uu, yy: [f1(uu, yy), f2(uu, yy)], (mp.mpf(u0), mp.mpf(y0)),
                      tol=mp.mpf(10)**(-95), maxsteps=80)
    u, y = sol[0], sol[1]
    a = 2*u
    out("pair %s: (u, y) reproduces Appendix 4 to 1e-12" % name,
        abs(u - mp.mpf(u0)) < 1e-12 and abs(y - mp.mpf(y0)) < 1e-12)
    out("pair %s: D(2u) != 0 and D(y) != 0" % name, abs(Dn(a)) > 1e-6 and abs(Dn(y)) > 1e-6)
    Kp = [evtau(Kc[i], a) for i in range(4)]
    kq, rem = pdivlin(Kp, y)
    k = psc(1/kq[2], kq)
    out("pair %s: (t - y) divides K_3(t, 2u)" % name, abs(rem) < TOL*pmax(Kp))
    W = pmul(pmul([-a, mp.mpf(1)], [-y, mp.mpf(1)]), k)
    out("pair %s: t(1-t)W orthogonal to P_2" % name,
        all(abs(pint01(pmul([mp.mpf(0)]*(j + 1) + [mp.mpf(1)], pmul([mp.mpf(1), -1], W)))) < TOL
            for j in range(3)))
    Yh = psc(u/(2*pev(k, u)), [mp.mpf(0)] + k)
    P = [mp.mpf(0), mp.mpf(0), mp.mpf(1), -1/(2*u)]
    zeta = psc(u/2, pmul([-a, mp.mpf(1)], padd(Yh, psc(-1, P))))
    def Gpoly(m):
        p = [mp.mpf(0)]*(m + 5)
        p[m + 2] = 2*u**2/(m + 2); p[m + 3] = -3*u/(m + 3); p[m + 4] = mp.mpf(1)/(m + 4)
        return p
    tD = [mp.mpf(0)] + Dm
    nu5 = 2*u**4/(15*Dn(a))
    r3 = 7*u**2/30 + 2*nu5*Dn(u)/u**2
    ry = u*y/2
    l1 = (ry - r3)/(y - u); l0 = ry - l1*y
    H = padd(padd(Gpoly(1), pmul(pmul([-a, mp.mpf(1)], [l0, l1]), Yh)), psc(nu5, tD))
    Xi1 = padd(H, psc(-y, zeta))
    out("pair %s: Xi_1 has degree <= 5 and vanishes at 0, u, a, y" % name,
        len(Xi1) <= 6 and all(abs(pev(Xi1, z)) < TOL for z in (mp.mpf(0), u, a, y)))
    e1 = Xi1[5]
    cst = -Xi1[4]/e1 - (u + a + y)
    print("  e_1 =", mp.nstr(e1, 20), "  c* =", mp.nstr(cst, 30), flush=True)
    out("pair %s: e_1 != 0 (Xi_1 is not identically zero)" % name, abs(e1) > 1e-6)
    out("pair %s: c* agrees with Script BF to 1e-25" % name, abs(cst - mp.mpf(cBF)) < mp.mpf(10)**(-25))
    I0 = mp.mpf(1)/120 - u/20 + u**2/12
    I1 = mp.mpf(1)/210 - u/40 + u**2/30
    lhs = pint01(pmul([mp.mpf(1), -1], Xi1))
    print("  y - I_1/I_0 =", mp.nstr(y - I1/I0, 15), flush=True)
    out("pair %s: int_0^1 (1-t) Xi_1 = I_1 - y I_0" % name, abs(lhs - (I1 - y*I0)) < TOL)
    out("pair %s: hand certificate, y != I_1/I_0" % name, abs(y - I1/I0) > 1e-3)
    # session 54's recipe for Xi_2
    c8 = cst
    G2 = Gpoly(2)
    w2y = (u/2)*y**2*(y - a)
    h2a = -pev(G2, a)/(a*Dn(a))
    h2y = -(pev(G2, y) + w2y*pev(P, y))/(y*Dn(y))
    sl = (h2y - h2a)/(y - a)
    h2 = [h2a - sl*a, sl]
    w2u = -2*(pev(G2, u) + pev(h2, u)*u*Dn(u))/u**2
    w2c = (y**2*pev(zeta, c8) - pev(G2, c8) - pev(h2, c8)*c8*Dn(c8))/pev(Yh, c8)
    w2 = lagr([a, y, u, c8], [mp.mpf(0), w2y, w2u, w2c])
    Xi2 = padd(padd(padd(G2, pmul(w2, Yh)), pmul(h2, tD)),
               padd(psc(-(y + c8), H), psc(y*c8, zeta)))
    out("pair %s: Xi_2 has degree <= 6 and vanishes at 0, u, a, y, c*" % name,
        len(Xi2) <= 7 and all(abs(pev(Xi2, z)) < TOL for z in (mp.mpf(0), u, a, y, c8)))
    r = Xi2[6]/e1
    diff = padd(Xi2, psc(-r, pmul([-c8, mp.mpf(1)], Xi1)))
    out("pair %s: Xi_2 = r (t - c*) Xi_1, so c** = c* (BF's double root)" % name,
        abs(Xi2[6]) > 1e-12 and pmax(diff) < TOL)
    print("  r =", mp.nstr(r, 20), "  r (1 + e_1) =", mp.nstr(r*(1 + e1), 20), flush=True)
    print("  INFO pair %s: frame constant r = 1/(1+e_1) %s" %
          (name, "HOLDS" if abs(r*(1 + e1) - 1) < TOL else "DOES NOT HOLD"), flush=True)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

Script BN does not test the arguments of 63.2(c) or 63A. They are coordinate counts in D_6 and a root count, and no 12-stage tableau exists to test them on.


---

<!-- session 64, 2026-12-11 13:44, 11 min -->

## 1. STATE

**Headline.** Nothing was run. The output of Script BN (session 63) was not given to me.

- **E, leaf L-W4 with b_1 = 0, z = 7, sub-leaf (7-I) with T = supp τ on five distinct nodes: empty, by hand proof (Theorem 64A, Corollary 64B).** The only exact fact used is Res(D(t), D(2t)) ≠ 0, which Script BM already certified. Lead 62C is confirmed for five distinct T-nodes.
- **Theorem 64A is proved from scratch in a frame (H) that does not mention b_1.** It gives: stages 9 and 10 are off T, stage 8 is in T, and 1 − c_9 = 2(1 − c_10), c_8 = c_9. These are 57A(a)–(d), whose proof I could not see. Every constant I obtain agrees with session 57's STATE and with the outputs of BI and BJ in Appendix 4.
- **z = 7 kills this at once:** 1 − c_9 and 1 − c_10 are two distinct roots of the Radau quartic D, and no two roots of D are in ratio 2:1.
- **Proposition 64C (start of the repeated-node case).** For |T| = 5 on four node values (a T-pair t_1 < t_2), Δ_2 = β(e_11 − e_e) + s(e_{t_1} − e_{t_2}), and the case s = 0 is empty by hand proof. Open: s ≠ 0.
- **R.** Lemma 63.1, Lemma 63.2 and Theorem 63A are refereed and stand.

**Master table** (12 stages, order 9; "c_12 = 1" and "D(1)" are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty: proof | 34A–42A, 54.1, 54.2, 63A; AN, BC, BF |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0; z = 6 with b_1 ≠ 0 and T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 4, (Sep) | empty: proof | 55A–56B; BH |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5 on five nodes | empty: proof + computation | 57A (top re-proved as 64A); BI |
| L-W4, z = 6, b_1 ≠ 0: \|T\| = 5 with a repeated T-node (m ≤ 4); (X6) | open; m = 4 with s = 0 empty (64C) | 64C |
| L-W4, b_1 = 0, z = 7, no Z_0-stage at c_11 | empty: proof, except (X_1) | 60A, 61.1, 62A; BL, BM |
| L-W4, b_1 = 0, z = 7, (7-I), T on five nodes | **empty: proof** (new) | 64A, 64B; BM |
| L-W4, b_1 = 0, z = 7: (7-I) with a repeated T-node; (7-II); (X_1) | open: framed | 62A, 62B, 64C |
| L-W4, b_1 = 0, z = 5, 6 | open | 60B |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A; AD–AF, BE |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest open | 20B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 63.1, 63.2, 63A, and the hand certificate y ≠ I_1/I_0 (both ratios recomputed).
- **[PROOF, given 13A and Fang's Lemma 6]** Lemma 64.1: in frame (H), 𝒩 = span(ε, k, c∘k) with k = a_11 − a_e, N_5 ∩ 𝒩 = span(ε, k), k_t = κ/(τ_tΠ_T′(c_t)) ≠ 0 on T, and kA = α(c − c_p)∘k.
- **[PROOF]** Lemma 64.2: the folded column identity (R_i).
- **[PROOF, given 64.1, 64.2]** Theorem 64A.
- **[PROOF, given 64A and Res(D(t), D(2t)) ≠ 0]** Corollary 64B.
- **[CHECKED]** 57A(a)–(d), by this independent derivation.
- **[PROOF]** Proposition 64C.

**Where 12 stages is used.** In dim 𝒩 = 3 (13A). It makes ε, k, c∘k a basis, so one functional Ψ_1 and one constant ϑ_0 govern every column.

**Resting on.** 13A (dim D_4 = 3) and Fang's Lemma 6 (no two equal rows) are cited. Everything else in section 3 is proved here, including the parts of 60.1 and 62.1 that are used. Script BO checks the algebra and decides nothing.

**Agenda.**
- R: settled through 63A. 64.1–64C are unread.
- A, B, C, D, D2: settled.
- E: in progress. Open:
  - |T| = 5 with a repeated T-node, for z = 6 and z = 7 together: m = 4 with s ≠ 0, m = 3, m = 2, and (X_1);
  - (7-II);
  - L-W4 with b_1 = 0 and z = 5, 6;
  - L-α3Z, L-L2, L-K, L-M1m3.
- F, H: unchanged.
- G: session 61's synthesis plus session 62's 3.5, with this table. Reissue near the end.

**Plan** (about 18 sessions after this one).
- 65: |T| = 5 with a repeated T-node.
- 66: (7-II) and (X_1).
- 67: L-W4 with b_1 = 0, z = 5, 6.
- 68–71: L-α3Z.
- 72–73: L-L2, L-K, L-M1m3.
- 74–76: F.
- 77: H.
- 78: G.
- 79–81: buffer and final G.

**Where session 65 should start.**
1. Referee 64.1–64C. The proofs are short.
2. m = 4 with s ≠ 0, from 64C. Δ_2 = −βε + sπ_T lies in N_6, so (c − c_11)∘Δ_2 = s(g − c_11)π_T lies in N_5.
   - If g ≠ c_11: π_T and ε lie in N_5, and Δ_2A = βk + s(a_{t_1} − a_{t_2}) lies in span(π_T, ε) and vanishes at stage 11. Run columns 10 and 9 with the basis (π_T, ε, ν).
   - If g = c_11: column 10 at a weighted stage gives b_11a_{11,10}δ_{c_11} − b_10I_{c_10} ∈ ℝℓ, which forces 1 − c_10 = (3/2)(1 − c_11). For z = 7 that is excluded by (R1) (Script BL).
3. m = 3: every row of 𝒩 has zero node sums on T, so 𝒩 is spanned by two T-pair differences and ε.
4. (7-II): rebuild 56B's fold with the classes {e, 11} and {e′, ·}. Section 3.3 below is the model.

```json
{"session": 64, "item": "R+E",
 "verdict": "Leaf L-W4 with b_1 = 0, z = 7, sub-leaf (7-I) with T = supp tau on five distinct nodes: empty by hand proof (Theorem 64A, Corollary 64B); lead 62C confirmed there. 64A is proved from scratch in a frame that does not involve b_1: N_4^0 = span(eps, k, c*k) with eps = e_e - e_11, k = a_11 - a_e; folded column identity with one functional Psi_1 and one constant; eigen-row kA = alpha (c - c_10) k. Columns 10, 9, 8 give: stages 10, 9 off T; stage 8 off T forces a 3x3 determinant W^2 Y (Y-W) V^2 (V-W)(Y-V)^2 / (4(2Y-3W)) to vanish, impossible; stage 8 in T forces Y(Y-2W) = 0, i.e. 1 - c_9 = 2(1 - c_10) (W, Y, V = 1 minus the nodes of stages 10, 9, 8). This re-derives 57A(a)-(d) independently, all constants agreeing with BI and BJ. For z = 7 the numbers 1 - c_9, 1 - c_10 are distinct roots of the Radau quartic, and Res(D(t), D(2t)) != 0 (Script BM). Proposition 64C: with five tau-stages on four nodes, Delta_2 = beta(e_11 - e_e) + s(pair difference), and s = 0 is empty; s != 0 open. Session 63 (63.1, 63.2, 63A) refereed, stands. Nothing run; Script BO checks the algebra.",
 "status": {"R": "settled through 63A; 64.1-64C unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A refereed; Script BN pending for the exact facts)", "E": "in progress: (7-I) on five nodes empty (64A, 64B). Open: |T| = 5 with a repeated T-node for z = 6 and z = 7 (m = 4 with s != 0, m = 3, m = 2, (X_1)); (7-II); L-W4 b_1 = 0 with z = 5, 6; L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 61 + 62 with this session's table; reissue near the end of the run", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: |T| = 5 with a repeated T-node (start from Proposition 64C, s != 0), then (7-II) and (X_1)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 63.1 [CHECKED].**
- (a) With P = ∫_0^t p, the interpretation of X(v) is ∫_0^t (P + sp) ds − tP = 0, and the degree is at most j + 2.
- (b) (Av)_i = Σ_{m≤k<i} a_ik v_k vanishes for i ≤ m. The first term of X at stage m + 1 is a_{m+1,m}c_mv_m, and the second is c_{m+1}a_{m+1,m}v_m.

**Lemma 63.2 [CHECKED, given F1–F5, 54.1, 54.2].**
- ψ vanishes on stages 1 to 7: π(c) kills stages 1, 3, 4, 5, the e_2-term kills stage 2, and (c − y) kills stages 6, 7.
- In D_6 = span(e_2, qP_3(c), cD(c), c²D(c)):
  - stages 4, 5 give w(a) = 0 and α + βa = 0;
  - stages 6, 7 give w(y) = 0 and α + βy = 0. This needs q_6 ≠ q_7, which follows from F3: ρ_6 = 0 ≠ ρ_7 at a common node;
  - stages 3 and 8 give two more roots of the cubic w, since q_3 = u²/(2x) ≠ 0 and q_8 = θc_8k(c_8) ≠ 0.
- So X(ψ) = 0 and a_98 = 0.

**Theorem 63A [CHECKED].**
- Ξ_1 has the five roots 0, u, a, y, c_8, and stage 9 adds a sixth. So Ξ_1 ≡ 0.
- Hand certificate: W ∝ (t − a)K_3(t, a) is orthogonal to P_2 for the weight t(1 − t) by the reproducing property, and tD ⊥ P_3. So Ξ_1 ≡ 0 gives ∫_0^1 (1 − t)G = 0, that is y = I_1/I_0.
- I recomputed I_1/I_0 = 0.619 at pair 1 and 0.0888 at pair 2, against y = 1.336 and 0.359.

**3.1 of session 63 [CHECKED].** Seven Vandermonde equations on ν ≤ 7 node values give zero node sums. So c_9 = c_8 leaves (X1-67) for sub-leaf (Z).

No error. 63A still depends on the chain 34A–42A, which I cannot see.

## 3. Work

### 3.1 Frame (H) and notation

**(H1)** 12 stages, order 9, D(1) (so c_12 = 1), b_12 ≠ 0, no two equal rows (Fang's Lemma 6), dim D_4 = 3 (13A).

**(H2)** T = supp τ is five zero-weight stages on five distinct nodes.

**(H3)** Stages 2..10 are T ⊔ P, where P = {p_4 < p_3 < p_2 < p_1} has pairwise distinct nodes w_4, …, w_1, none equal to 0 or 1. One P-stage is e, with b_e = 0 and c_e = c_11. The other three P-stages and stages 11, 12 are weighted.

**(H4)** ε := e_e − e_11 ∈ N_6.

The weight b_1 is arbitrary.

**Notation.**
- β_j := b_{p_j} if p_j ≠ e, and β_j := b_11 if p_j = e. All β_j ≠ 0.
- 𝒬 = cubics vanishing at 1, with the functionals δ_w, I_w(φ) = ∫_w^1 φ, and ℓ = coefficient of t³.
- 𝒩 = rows of N_4 vanishing at stage 12. dim 𝒩 = 3: dim E_4 = 3 + 5, and κ_4 = b∘K(c) − e_1 ∈ N_4 is nonzero at stage 12.
- For φ ∈ 𝒬: Δ_φ := (b∘φ(c))A − b∘Φ(c), with Φ(t) = ∫_t^1 φ.
  - Δ_φ ∈ 𝒩, because ∫_0^1 φP = ∫_0^1 Φp.
  - Δ_φ ∈ N_5 if deg φ ≤ 2.
  - Δ_{t−1} = Δ_2 − Δ_1 = Δ_2.

**(H) holds in (7-I) on five T-nodes [PROOF].**
- z = 7 gives five weighted stages carrying a rule of degree 8 with the node 1. So the nodes are 1 and 1 − ξ_i with D(ξ_i) = 0, and b_1 = 0. This is 60.1.
- Δ_2 kills c^j∘τ for j ≤ 4, so Δ_2 = 0 on T.
- Then Δ_2 kills c^j for j ≤ 6 on the off-T stages ≤ 11, which have at most six node values. So its node sums vanish.
- Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0. Hence c_e = c_11 and Δ_2 = Δ_2(11)·(e_11 − e_e) ∈ N_6.

For z = 6 with b_1 ≠ 0, (H) is the content of 55C, which I cannot see.

### 3.2 Lemma 64.1 (structure of 𝒩) [PROOF, given (H)]

**(a)** D_4 = τ∘P_2(c), supported on T. Also τ² = Q(c)∘τ with deg Q ≤ 2.

*Proof.* τ, cτ, c²τ are independent defects (five nodes) and dim D_4 = 3. ∎

**(b)** The restriction 𝒩 → Ann_T(D_4) ⊕ ℝ^{e} is an isomorphism.

*Proof.* A row of N_4 vanishing on T ∪ {e} lives on stage 1 and the five weighted stages, which have six distinct nodes. It kills P_4(c), so it is a multiple of 1/Π_6′(c_i), which is nonzero at stage 12. So the restriction is injective on 𝒩. The dimensions are 3 = 2 + 1. ∎

**(c)** Put k := a_11 − a_e. Then:
- k ∈ N_5 ∩ 𝒩;
- k_t = κ/(τ_tΠ_T′(c_t)) on T with κ ≠ 0;
- 𝒩 = span(ε, k, c∘k);
- N_5 ∩ 𝒩 = span(ε, k);
- Δ_2 ∈ ℝε.

*Proof.*
- For v ∈ E_5, k·v = −ε·Av = 0. Also k_11 = k_12 = 0. So k and c∘k lie in 𝒩.
- Ann_T(D_4) = {ℓ_1(c_t)/(τ_tΠ_T′(c_t)) : deg ℓ_1 ≤ 1}. If k|_T has numerator ℓ_1, then c∘k has numerator tℓ_1, which must agree with a linear polynomial on five nodes. So ℓ_1 = κ is constant.
- If κ = 0, then k = k_e·ε by (b), and stage 11 gives k_e = 0. So k = 0 and rows 11 and e are equal, which is excluded.
- ε vanishes on T, and k, c∘k are independent on T. So the three rows are a basis.
- If c∘k ∈ N_5, then c²∘k ∈ 𝒩, and κt² would agree with a linear polynomial on five nodes. So N_5 ∩ 𝒩 = span(ε, k).
- Δ_2 = aε + bk lies in N_6. If b ≠ 0, then k ∈ N_6 and c∘k ∈ N_5, which is false. ∎

**(d)** kA = α(c − c_p)∘k for some α, with p the top stage of k.

*Proof.* kA ∈ N_4 vanishes at stages ≥ p, so kA ∈ 𝒩. Its ε-coefficient vanishes at stage 11, and stage p fixes the linear factor. ∎

### 3.3 Lemma 64.2 (folded column identity) [PROOF, given 64.1]

**Statement.** There are a functional Ψ_1 on 𝒬 and a constant ϑ_0 such that for every stage i ≤ 10

 (R_i) Σ_{t∈P, t>i} β_t·a_ti·δ_{c_t} − β_i·I_{c_i} = k_i·(Ψ_1 + c_i·ϑ_0·ℓ) on 𝒬,

with β_i := 0 for i ∉ P. Moreover Ψ_1(t − 1) = b_11(1 − c_11) ≠ 0.

**Proof.**
- Write Δ_φ = λ_ε(φ)ε + λ_k(φ)k + λ_c(φ)c∘k.
- Column 11 gives λ_ε = b_11I_{c_11}.
- On quadratics, Δ_φ ∈ N_5 ∩ 𝒩 = span(ε, k). So λ_c vanishes on ker ℓ, and λ_c = ϑ_0ℓ.
- Δ_{t−1} = Δ_2 ∈ ℝε, so λ_k(t − 1) = 0.
- Column i reads Σ_{weighted t>i} b_ta_tiδ_{c_t} − b_iI_{c_i} = λ_εε_i + (λ_k + c_iλ_c)k_i.
- Substitute a_{11,i} = a_{e,i} + k_i and put Ψ_1 := λ_k − b_11δ_{c_11}.
- For i = e, the term λ_ε = b_11I_{c_11} moves to the left as −β_eI_{c_e}. ∎

**Coordinates.** Write φ = r_1s + r_2s² + r_3s³ with s = 1 − t, and X = 1 − w. Then δ_w = (X, X², X³), I_w = (X²/2, X³/3, X⁴/4) and ℓ = (0, 0, −1).
- det(δ_w, I_w, ℓ) = X⁴/6.
- det(δ_W, I_W, I_Y) = ±W⁴Y²(Y − W)²/24.

This is Lemma 56.1.

### 3.4 Theorem 64A [PROOF, given 64.1, 64.2]

**Statement.** In frame (H), stages 10 and 9 lie in P, stage 8 lies in T, and with W = 1 − c_10, Y = 1 − c_9:

 Y = 2W and c_8 = c_9.

**Proof.**

*Step 1: stage 10 ∈ P and k_10 ≠ 0.*
- If 10 ∈ T, (R_10) reads 0 = k_10(Ψ_1 + c_10ϑ_0ℓ) with k_10 ≠ 0. Evaluating at t − 1 gives Ψ_1(t − 1) = 0, which is false.
- So 10 = p_1, and (R_10) is −β_1I_{w_1} = k_10(Ψ_1 + w_1ϑ_0ℓ). At t − 1 this gives k_10 = β_1W²/(2b_11(1 − c_11)) ≠ 0.
- Hence p = 10 in 64.1(d).
- Put k̃_i := k_iβ_1/k_10 and ϑ̃ := ϑ_0k_10/β_1, and X_i = 1 − c_i. Then for i ≤ 9:

 (R_i) Σ_{t∈P, t>i} β_ta_tiδ_{c_t} − β_iI_{c_i} = −k̃_i·[I_W + (X_i − W)ϑ̃ℓ].

*Step 2: stage 9 ∈ P, and the top constants.*
- If 9 ∈ T: β_1a_{10,9}δ_W = −k̃_9[I_W + (X_9 − W)ϑ̃ℓ]. Since δ_W, I_W, ℓ are independent, k̃_9 = 0, which is false on T.
- So 9 = p_2, with Y ≠ W, and β_1a_{10,9}δ_W + k̃_9I_W − β_2I_Y = −k̃_9(Y − W)ϑ̃ℓ.
- δ_W, I_W, I_Y is a basis and β_2 ≠ 0, so k̃_9ϑ̃ ≠ 0.
- The unique expansion is ℓ = aδ_W + bI_W + cI_Y with
  a = 4/(W²(Y − W)), b = −4(2Y − 3W)/(W³(Y − W)²), c = −4/(Y²(Y − W)²).
- Comparing coefficients:
  - β_1a_{10,9} = β_2Y²(Y − W)/W²;
  - k̃_9 = qβ_2 with q = −Y²(2Y − 3W)/W³;
  - ϑ̃ = (Y − W)W³/(4(2Y − 3W)).
- k̃_9 ≠ 0 gives 2Y ≠ 3W.
- Column 9 of 64.1(d): k_10a_{10,9} = α(W − Y)k_9, so α = W/(2Y − 3W).

*Step 3: stage 8 ∈ P is impossible.*
- Let 8 = p_3 with V = 1 − w_3, and R := I_W + (V − W)ϑ̃ℓ.
- (R_8): x_1δ_W + x_2δ_Y − β_3I_V + x_4R = 0, with x_1 = β_1a_{10,8}, x_2 = β_2a_98, x_4 = k̃_8.
- Column 8 of 64.1(d): x_1 + qx_2 + α(V − W)x_4 = 0.
- Eliminating x_1: x_2u_1 + x_4u_2 = β_3I_V, with u_1 = δ_Y − qδ_W and u_2 = R − α(V − W)δ_W.
- With N = 2Y − 3W and d = V − W:
  - u_1 = (Y(Y − W)/W²)·(2Y − W, 2YW, 3YW²);
  - u_2 = (W²/N)·(N/2 − d, W(N/3 − d), (W/4)(WN − d(Y + 3W)));
  - det(u_1, u_2, I_V) = W²Y(Y − W)V²(V − W)(Y − V)²/(4(2Y − 3W)).
- I computed the determinant at W = 1, where the reduced 3×3 determinant is 6(V − 1)(Y − V)², and restored W by homogeneity (degree 8).
- It is nonzero for distinct nonzero W, Y, V. So β_3 = 0, a contradiction.

This is BI's "det(stage 8 off T)" up to sign.

*Step 4: stage 8 ∈ T forces Y = 2W.*
- (R_8): β_1a_{10,8}δ_W + β_2a_98δ_Y = −k̃_8R with k̃_8 ≠ 0. So R ∈ span(δ_W, δ_Y).
- The determinant condition gives (V − W)ϑ̃ = W³(2Y − W)/12, that is

 V = V* := W + (2Y − W)(2Y − 3W)/(3(Y − W)).

- Then R = Aδ_W + Bδ_Y with A = W(3Y − 2W)/(6(Y − W)) and B = −W³/(6Y(Y − W)).
- Column 8 of 64.1(d) becomes A + qB = α(V* − W).
- A + qB = (Y + W)/3 and α(V* − W) = W(2Y − W)/(3(Y − W)). The difference is Y(Y − 2W)/(3(Y − W)).
- So Y = 2W. Then V* = 2W = Y, α = 1, q = −4, ϑ̃ = W³/4. ∎

**Remarks.**
- Step 4 shows that any T-stage above p_3 has the node 1 − V*. This is 57A(b).
- The values Y = 2W, c_8 = c_9, α = 1, q = −4, ϑ̃ = W³/4 are 57A(d), and BI reports the same. **[CHECKED]**
- The proof uses neither column 1 nor b_1.

### 3.5 Corollary 64B [PROOF, given 64A and Res(D(t), D(2t)) ≠ 0]

**Statement.** For c_12 = 1, leaf L-W4 with b_1 = 0, z = 7, sub-leaf (7-I) with T on five distinct nodes is empty.

**Proof.**
- Normalize to D(1) by 59A. Frame (H) holds by 3.1.
- By 64A, stages 9 and 10 are distinct P-stages. So 1 − c_9 and 1 − c_10 are distinct roots ξ ≠ ξ′ of D, with ξ = 2ξ′.
- Res(D(t), D(2t)) = 709375/26248933872 ≠ 0 (Script BM).
- By hand: the roots are 0.1398, 0.4164, 0.7232, 0.9429, and no ratio is 2. The closest is 0.9429/0.4164 = 2.264. ∎

### 3.6 Proposition 64C (five T-stages on four nodes) [PROOF, given (H1), (H3)]

**Setting.** Replace (H2) by: T has five zero-weight stages on four node values, with t_1 < t_2 sharing the node g. Drop (H4). Then m = 4, D_4 = τ∘P_2(c), and τ_{t_1} = τ_{t_2}. Put π_T := e_{t_1} − e_{t_2}.

**(a)** Δ_2 = β(e_11 − e_e) + s·π_T, with β = b_11(1 − c_11)²/2.

*Proof.* The node sums of Δ_2 vanish on T and off T, as in 3.1. ∎

**(b)** 𝒩 = span(π_T, ε, ν), where ν has nonzero node sums ∝ 1/(τΠ_4′) on T and can be taken with ν_11 = 0. Also N_5 ∩ 𝒩 ⊂ span(π_T, ε).

*Proof.*
- 64.1(b) holds as before. Ann_T(D_4) is spanned by π_T and one row with node sums 1/(τΠ_4′).
- π_T ∈ N_4, and ε = (sπ_T − Δ_2)/β ∈ N_4.
- If ρ ∈ N_5 ∩ 𝒩 has T-node sums b′/(τΠ_4′), then c∘ρ ∈ 𝒩 forces b′c_n to be constant on four nodes. So b′ = 0. ∎

**(c)** If s = 0, no such method exists.

*Proof.*
- ε ∈ N_6, so k = a_11 − a_e ∈ N_5 ∩ 𝒩. It vanishes at stage 11, so k = a·π_T, with a ≠ 0 since there are no equal rows.
- kA = a(a_{t_1} − a_{t_2}) ∈ 𝒩 has no ε-part. If a single T-stage lay above t_2, the ν-part would vanish there, and column t_2 would then kill the π_T-part. So rows t_1 and t_2 would be equal. Hence t_2 = top(T).
- Column identity: Δ_φ = λ_εε + λ_ππ_T + ϑℓ·ν, with λ_ε = b_11I_{c_11} and λ_π(t − 1) = s = 0.
- Column 10, evaluated at t − 1:
  - 10 = t_2: a_{11,10} = −a, and −ab_11(c_11 − 1) = 0 is false;
  - 10 weighted: a_{11,10} = 0, and b_10(1 − c_10)²/2 = 0 is false;
  - 10 = e: a_{11,e} = k_e = 0, and 0 = −β is false. ∎

**Open.** s ≠ 0. There ε lies only in N_4 (in N_5 if g ≠ c_11), and k is no longer an eigen-row.

### 3.7 What is left in L-W4 with b_1 = 0, z = 7

- (7-I) with a repeated T-node: m = 4 with s ≠ 0; m = 3 (𝒩 = two T-pair differences and ε); m = 2.
- (7-II): |T| = 4 with two zero-weight off-T stages.
- (X_1).

The same three cases with b_1 ≠ 0 and z = 6 are the open rows "|T| = 5 with m ≤ 4, (X6)". 64C is stated so that both are treated together.

## 4. Computations to run

**Script BO (session 64).**

*Purpose.* It checks the algebra of 3.3 to 3.5:
- the coordinate forms of δ_w, I_w, ℓ, and the two determinants of Lemma 56.1;
- the expansion of ℓ and the constants p, q, α, ϑ̃ of Step 2;
- V*, A, B and the factor Y(Y − 2W)/(3(Y − W)) of Step 4, with the values at Y = 2W;
- the determinant of Step 3;
- Res(D(t), D(2t)) ≠ 0 and the root ratios of D.

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.*
- A FAIL in the Step 3 determinant reopens "stage 8 off T".
- A FAIL in Step 4 removes Y = 2W, and with it Corollary 64B.
- A FAIL on the resultant would contradict Script BM.

The script does not test Lemma 64.1 or Proposition 64C, which are dimension arguments.

*Expected time.* Under 10 seconds.

```python
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t = sp.symbols('t')
W, Y, V = sp.symbols('W Y V')
r = sp.symbols('r1:4')
phi = sum(r[j]*(1 - t)**(j + 1) for j in range(3))   # general element of Q

def row(expr):
    e = sp.expand(expr)
    return sp.Matrix([[e.coeff(r[j]) for j in range(3)]])
def dl(X): return row(phi.subs(t, 1 - X))
def In(X): return row(sp.integrate(phi, (t, 1 - X, 1)))
ell = row(sp.Poly(sp.expand(phi), t).coeff_monomial(t**3))
def Z(M): return all(sp.simplify(x) == 0 for x in M)
def same(a, b): return sp.simplify(a - b) == 0

# ---- coordinates and Lemma 56.1 ----
out("delta_w = (X, X^2, X^3), I_w = (X^2/2, X^3/3, X^4/4), ell = (0, 0, -1)",
    Z(dl(W) - sp.Matrix([[W, W**2, W**3]])) and
    Z(In(W) - sp.Matrix([[W**2/2, W**3/3, W**4/4]])) and
    Z(ell - sp.Matrix([[0, 0, -1]])))
d1 = sp.Matrix.vstack(dl(W), In(W), ell).det()
out("det(delta_W, I_W, ell) = W^4/6", same(d1, W**4/6))
d2 = sp.factor(sp.Matrix.vstack(dl(W), In(W), In(Y)).det())
print("  det(delta_W, I_W, I_Y) =", d2, flush=True)
c2 = sp.simplify(d2/(W**4*Y**2*(Y - W)**2))
out("det(delta_W, I_W, I_Y) = const * W^4 Y^2 (Y-W)^2, const != 0", c2.is_number and c2 != 0)

# ---- Step 2: expansion of ell and the top constants ----
a, b, c = sp.symbols('a b c')
sol = sp.solve(list(a*dl(W) + b*In(W) + c*In(Y) - ell), [a, b, c], dict=True)[0]
out("ell = a delta_W + b I_W + c I_Y with the stated a, b, c",
    same(sol[a], 4/(W**2*(Y - W))) and
    same(sol[b], -4*(2*Y - 3*W)/(W**3*(Y - W)**2)) and
    same(sol[c], -4/(Y**2*(Y - W)**2)))
Th = -1/sol[c]                      # Theta/beta_2
p = sp.simplify(Th*sol[a])          # beta_1 a_{10,9}/beta_2
q = sp.simplify(Th*sol[b])          # ktilde_9/beta_2
al = sp.simplify(p/((W - Y)*q))     # alpha, from column 9 of kA
th = sp.simplify(Th/(q*(W - Y)))    # thetatilde
out("p = Y^2 (Y-W)/W^2", same(p, Y**2*(Y - W)/W**2))
out("q = -Y^2 (2Y-3W)/W^3", same(q, -Y**2*(2*Y - 3*W)/W**3))
out("alpha = W/(2Y-3W)", same(al, W/(2*Y - 3*W)))
out("thetatilde = (Y-W) W^3/(4(2Y-3W))", same(th, (Y - W)*W**3/(4*(2*Y - 3*W))))

# ---- Step 3: stage 8 off T ----
Rv = In(W) + (V - W)*th*ell
u1 = dl(Y) - q*dl(W)
u2 = Rv - al*(V - W)*dl(W)
Dt = sp.factor(sp.Matrix.vstack(u1, u2, In(V)).det())
print("  det(u1, u2, I_V) =", Dt, flush=True)
out("det(u1, u2, I_V) = W^2 Y (Y-W) V^2 (V-W) (Y-V)^2 / (4 (2Y-3W))",
    same(Dt, W**2*Y*(Y - W)*V**2*(V - W)*(Y - V)**2/(4*(2*Y - 3*W))))
ratio = sp.simplify(Dt*(2*Y - 3*W)/(W**2*Y*(Y - W)*V**2*(V - W)*(Y - V)**2))
out("that determinant is a nonzero constant times the stated product (sign-independent check)",
    ratio.is_number and ratio != 0)

# ---- Step 4: stage 8 in T ----
dV = sp.Matrix.vstack(dl(W), dl(Y), Rv).det()
Vs = sp.solve(sp.Eq(sp.together(dV), 0), V)
Vstar = W + (2*Y - W)*(2*Y - 3*W)/(3*(Y - W))
out("R in span(delta_W, delta_Y) has the single solution V = V*",
    len(Vs) == 1 and same(Vs[0], Vstar))
A_, B_ = sp.symbols('A_ B_')
Rs = Rv.subs(V, Vstar)
sAB = sp.solve([A_*W + B_*Y - Rs[0], A_*W**2 + B_*Y**2 - Rs[1]], [A_, B_], dict=True)[0]
out("A = W(3Y-2W)/(6(Y-W)), B = -W^3/(6Y(Y-W)), third coordinate consistent",
    same(sAB[A_], W*(3*Y - 2*W)/(6*(Y - W))) and
    same(sAB[B_], -W**3/(6*Y*(Y - W))) and
    same(sAB[A_]*W**3 + sAB[B_]*Y**3, Rs[2]))
E = sp.factor(sAB[A_] + q*sAB[B_] - al*(Vstar - W))
print("  A + qB - alpha (V* - W) =", E, flush=True)
out("eigen-row at a T-stage 8: A + qB - alpha(V*-W) = Y(Y-2W)/(3(Y-W))",
    same(E, Y*(Y - 2*W)/(3*(Y - W))))
sub = {Y: 2*W}
out("at Y = 2W: V* = 2W, alpha = 1, q = -4, thetatilde = W^3/4",
    same(Vstar.subs(sub), 2*W) and same(al.subs(sub), 1) and
    same(q.subs(sub), -4) and same(th.subs(sub), W**3/4))

# ---- Corollary 64B: no two roots of D in ratio 2:1 ----
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
res = sp.resultant(D(t), D(2*t), t)
print("  Res(D(t), D(2t)) =", res, flush=True)
out("Res(D(t), D(2t)) = 709375/26248933872 != 0", res == R(709375, 26248933872))
rts = sp.Poly(D(t), t).nroots(n=30)
out("D has four real roots in (0, 1)",
    len(rts) == 4 and all(abs(sp.im(z)) < 1e-25 and 0 < sp.re(z) < 1 for z in rts))
xs = [sp.re(z) for z in rts]
gap = min(abs(xs[i] - 2*xs[j]) for i in range(4) for j in range(4) if i != j)
print("  roots:", [sp.N(x, 12) for x in xs], "  min |xi_i - 2 xi_j| =", sp.N(gap, 8), flush=True)
out("no two roots of D are in ratio 2:1 (numerical margin > 1e-3)", gap > R(1, 1000))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 65, 2026-12-11 13:56, 12 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN and BO were not given to me.

- **E, leaf L-W4 with five τ-stages (|T| = 5) and one zero-weight stage e off T: empty in every node pattern, by hand proof.** This covers both z = 6 with b_1 ≠ 0 and z = 7 with b_1 = 0.
  - m = 5: already closed (57A with BI; 64A, 64B).
  - m = 4, and m = 2 with two τ-values on the triple: **Theorem 65A**. This includes 64C's open case s ≠ 0.
  - m = 3: **Theorem 65B**, in five lines.
  - m = 2 with three τ-values on the triple: **Theorem 65C**.
- **(X_1) is not an exception (Lemma 65.1).** Δ_2 also annihilates τ³, which has degree 6. With that, the node sums of Δ_2 on T vanish in every pattern, so the copy e of stage 11 always exists.
- **No arithmetic fact about the Radau quartic is used.** The proofs use only the independence of point and integral functionals on cubics, and the fact that Δ_2A lies in N_5.
- **R.** 64.1, 64.2, 64A, 64B and 64C are refereed and stand. One wording slip: (R_i) is stated for i ≤ 10 but is valid for 2 ≤ i ≤ 10, since column 1 carries −b_1I_0.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty: proof | 34A–42A, 54.1, 54.2, 63A; AN, BC, BF |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0; z = 6 with b_1 ≠ 0 and T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 4, (Sep) | empty: proof | 55A–56B; BH |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5 | **empty: proof** (m = 5 with BI) | 57A, 64A; **65A–65C** |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 4 with a T-pair of equal node and τ (rest of (X6)) | open | — |
| L-W4, b_1 = 0, z = 7, T ⊇ Z ∖ {1}, or no Z_0-stage at c_11 | empty: proof | 60A, 61.1, 62A; BL, BM |
| L-W4, b_1 = 0, z = 7, \|T\| = 5 ((7-I) and (X_1)) | **empty: proof** | 64A, 64B, **65.1, 65A–65C** |
| L-W4, b_1 = 0, z = 7, \|T\| = 4 ((7-II)) | open: framed | 62A |
| L-W4, b_1 = 0, z = 5, 6 | open | 60B |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A; AD–AF, BE |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest open | 20B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 64.1, 64.2, 64A (all constants recomputed), 64B, 64C.
- **[PROOF]** Lemma 65.1: in frame (F), Δ_2 = β(e_11 − e_e) + π_0, where π_0 is a combination of differences of T-stages with equal node and equal τ, and ε = e_e − e_11 ∈ 𝒩.
- **[PROOF, given (F)]** Theorem 65B (m = 3).
- **[PROOF, given (F)]** Theorem 65A (one T-pair).
- **[PROOF, given (F)]** Theorem 65C (m = 2, five τ-classes).

**Where 12 stages is used.** In dim 𝒩 = 3 (13A). With one off-T zero weight, 𝒩 is spanned by ε, one more "local" row (a pair difference, or the row k living on one node) and a single spread row. Every column then sees at most one functional besides ℓ.

**Resting on (cited, not visible to me).**
- 13A; Fang's Lemma 6; Butcher's bound (for b_11 ≠ 0).
- The Radau lock of session 23 (six distinct weighted nodes when b_1 ≠ 0) and 60.1 (z = 7).
- Session 21's structure of m = 2: stages 2–5 lie in T, two per node, with different τ at each node.
- I could not see where |T| = 3 (T = {2,3,4}, three zero weights off T) is excluded in L-W4. No table row mentions it. Session 66 should settle this in one paragraph.

**Agenda.**
- R: settled through 64C. 65.1 and 65A–65C are unread.
- A, B, C, D, D2: settled.
- E: in progress. Open: L-W4 with |T| = 4 (z = 6 with a T-pair; z = 7 (7-II)); L-W4 with b_1 = 0, z = 5, 6; L-α3Z; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: session 61 + 62 with this table. Reissue near the end.

**Plan** (about 17 sessions after this one).
- 66: |T| = 4, and the |T| = 3 question.
- 67: L-W4 with b_1 = 0, z = 5, 6.
- 68–71: L-α3Z.
- 72–73: L-L2, L-K, L-M1m3.
- 74–76: F.
- 77: H.
- 78: G.
- 79–81: buffer and final G.

**Where session 66 should start.**
1. Referee 65.1 and 65A–65C. The crux is Step 1 of 65A (Δ_2A = βk − sh ∈ span(π_T, ε)) and the constants of 65C.
2. |T| = 4, Z_0 = {e, e′}.
   - 𝒩 ≅ Ann_T(D_4) ⊕ ℝ², and dim Ann_T(D_4) = 1.
   - Lemma 65.1's argument still gives zero node sums of Δ_2 on T and off T: off T there are at most seven node values against seven moments.
   - So a zero-weight stage sits at c_11. Split by c_{e′}: at c_11, at a weighted node, at 0, or at a new value.
   - With a T-pair (m = 3), Ann_T(D_4) = ℝπ_T and every row of 𝒩 vanishes at the two single T-stages. So their columns satisfy Σ_{weighted t} b_ta_tiδ_{c_t} = 0.
   - For z = 7 with (Sep), rebuild 56B's fold. 56B's proof does not seem to use b_1.

```json
{"session": 65, "item": "R+E",
 "verdict": "Leaf L-W4 with five tau-stages and one zero-weight stage e off T = supp tau is empty in every node pattern, for z = 6 with b_1 != 0 and for z = 7 with b_1 = 0 (hand proofs; m = 5 was 57A+BI and 64A/64B). Lemma 65.1: Delta_2 also annihilates tau^3, so its node sums on T vanish in every pattern and the exception (X_1) of session 62 is void; Delta_2 = beta(e_11 - e_e) + (differences of T-stages with equal node and tau). Theorem 65B (m = 3): N_4^0 is spanned by pair differences on T and e_e - e_11, so the top weighted stage below 11 sees only node c_11 above it, impossible. Theorem 65A (one T-pair t_1 < t_2: m = 4, and m = 2 with two tau-values on the triple; includes 64C's s != 0): Delta_2 A = beta k - s h lies in span(pair difference, eps), which forces stage 10 = t_2; then the folded columns read F_i = h_i Psi with one functional Psi != 0 (h = a_{t_2} - a_{t_1}), and stage 9 has no place. Theorem 65C (m = 2, three tau-values on the triple): k = a_11 - a_e lives on the triple's node, stage 10 is off T at that node, 1 - c_9 = (3/2)(1 - c_10), and stage 8 has no place (determinants 3W^7/64 and 3V^2 W^3 (2V-3W)^2/64). No arithmetic fact on the Radau quartic is used. Session 64 refereed, stands. Open in L-W4: |T| = 4 (z = 6 with a T-pair; z = 7 (7-II)), b_1 = 0 with z = 5, 6. Nothing run; Script BP checks the algebra.",
 "status": {"R": "settled through 64C; 65.1, 65A-65C unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A refereed; Script BN pending for the exact facts)", "E": "in progress: L-W4 with |T| = 5 empty for z = 6 (b_1 != 0) and z = 7 (65A-65C). Open: L-W4 with |T| = 4 (z = 6 with a T-pair; z = 7 (7-II)); the unseen exclusion of |T| = 3; L-W4 b_1 = 0 with z = 5, 6; L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 61 + 62 with this session's table; reissue near the end of the run", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-W4 with |T| = 4 (two zero-weight stages off T), for z = 6 with a T-pair and z = 7 (7-II); settle |T| = 3; then b_1 = 0 with z = 5, 6",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 64.1 [CHECKED].**
- (b) A row of N_4 vanishing on T ∪ {e} lives on six distinct nodes and kills P_4(c), so it is a multiple of 1/Π_6′, which is nonzero at stage 12.
- (c) k·v = −ε·Av for v ∈ E_5. The numerator of k on T is constant, because tℓ_1 must agree with a linear polynomial on five nodes. κ = 0 gives equal rows.
- (d) Column 11 kills the ε-part, and column p fixes the linear factor.

**Lemma 64.2 [CHECKED].** Recomputed: Δ_{t−1} = Δ_2 − Δ_1, λ_ε = b_11I_{c_11}, Ψ_1(t − 1) = b_11(1 − c_11). Slip: (R_i) holds for 2 ≤ i ≤ 10 only. Column 1 is never used.

**Theorem 64A [CHECKED].**
- Step 2: I verified the three coordinate equations of ℓ = aδ_W + bI_W + cI_Y, then p, q, ϑ̃ and α.
- Step 4: A, B, the third coordinate (V − W)ϑ̃ = W³(2Y − W)/12, V*, A + qB = (Y + W)/3 and the factor Y(Y − 2W)/(3(Y − W)).
- Step 3: the determinant equals BI's printed expression up to sign, after substituting w_i = 1 − (·).

**Corollary 64B [CHECKED].**

**Proposition 64C [CHECKED].**
- τ_{t_1} = τ_{t_2} follows from τ = Q(c) on T.
- (b) The numerator of a T-node-sum pattern has degree 0 on four nodes.
- (c) All three cases of column 10 hold.
- Theorem 65A below re-proves (c) and settles s ≠ 0.

No error.

## 3. Work

### 3.1 Frame (F) and notation

**(F1)** 12 stages, order 9, D(1), b_12 ≠ 0, no equal rows, dim D_4 = 3, M = 0.

**(F2)** T = supp τ consists of five zero-weight stages.

**(F3)** The other stages of 2..10 form P: three weighted stages and one zero-weight stage e. Stage 11 is weighted. The weighted stages of 2..11 have pairwise distinct nodes, none equal to 0 or 1.

(F) holds for z = 6 with b_1 ≠ 0 and |T| = 5 (Radau lock, session 23), and for z = 7 with |T| = 5 (60.1). In both, b_11 ≠ 0: otherwise D(1) gives a_{12,11} = 0, stage 11 is unused, and Butcher's bound is violated.

**Notation.**
- X := 1 − c_11 and β := b_11X²/2 = Δ_2(11) ≠ 0.
- 𝒬, δ_w, I_w, ℓ and Δ_φ are as in session 64. In the coordinates s = 1 − t: δ_w = (x, x², x³), I_w = (x²/2, x³/3, x⁴/4) and ℓ = (0, 0, −1), with x = 1 − w.
- For 2 ≤ i ≤ 10: Δ_φ(i) = Σ_{weighted t > i} b_ta_ti δ_{c_t} − b_iI_{c_i}.
- Δ_2(i) = −b_11X·a_{11,i} − Σ_{t ∈ P, t > i} b_t(1 − c_t)a_ti + b_i(1 − c_i)²/2.
- E_4 = P_4(c) ⊕ D_4 has dimension 8, and dim 𝒩 = 3.
- A **T-class** is a set of T-stages with the same node and the same τ. Two stages of one class agree on E_4, so their difference lies in 𝒩.

**Independence facts on 𝒬 [PROOF by the coordinates; Script BP].**
- (I1) δ_x and I_w are never proportional. The 2×2 minors are xw²(2w − 3x)/6 and x²w³(3w − 4x)/12.
- (I2) ℓ ∉ span(δ_x, δ_y) for x ≠ y.
- (I3) det(δ_x, I_w, ℓ) = −xw²(2w − 3x)/6. For w = x it is x⁴/6.
- (I4) δ_w, I_w, I_y are independent for w ≠ y (Lemma 56.1).

Here x, w, y stand for 1 − node, all nonzero.

### 3.2 Lemma 65.1 (Δ_2 on T) [PROOF, given (F) and session 21's m = 2 structure]

**Statement.** In frame (F):
- (a) the sum of Δ_2 over every T-class is zero;
- (b) there is a zero-weight stage e ∈ P with c_e = c_11, and Δ_2 = β(e_11 − e_e) + π_0, with π_0 a combination of differences inside T-classes;
- (c) ε := e_e − e_11 ∈ 𝒩, and the restriction 𝒩 → Ann_T(D_4) ⊕ ℝ^{e} is an isomorphism.

**Proof.** Δ_2 annihilates E_6. So it annihilates c^jτ (j ≤ 4), c^jτ² (j ≤ 2) and **τ³**.
- *m ≥ 3.* τ = Q(c) on T, so classes are node groups. T has at most five nodes, so the node sums of Δ_2∘τ vanish.
- *m = 2.* T is a triple at a node a and a pair at a node b. The pair has two τ-values, and the triple has two or three (session 21).
  - At each node, Σ Δ_2τ = Σ Δ_2τ² = 0. On the pair this gives Δ_2 = 0.
  - Then Σ Δ_2τ³ = 0 holds on the triple alone. Its class sums D_v satisfy Σ D_vτ_v^j = 0 for j = 1, 2, 3, with at most three distinct nonzero τ_v. So every D_v = 0.
- (b) By (a), the T-part of Δ_2 has zero moments. So the off-T part kills c^j for j ≤ 6 on the stages 1, P, 11, which have at most six node values. Its node sums vanish. Since Δ_2(11) = β ≠ 0 and the weighted nodes are distinct, the partner is e.
- (c) ε = (π_0 − Δ_2)/β ∈ N_4. The isomorphism is 64.1(b). ∎

**Consequence for (X_1).** Session 62's exception (τ-triple with three τ-values carrying Δ_2) cannot occur: Δ_2 vanishes on that triple. As far as BM's list of identities shows, session 62 used the τ and τ² sums only. I cannot see its proof.

**Patterns for |T| = 5.**
- Five singleton classes: m = 5 (closed), or m = 2 with three τ-values on the triple (3.5).
- Exactly one two-element class: m = 4, or m = 2 with two τ-values on the triple (3.4).
- m = 3: 3.3.

### 3.3 Theorem 65B (m = 3) [PROOF, given (F), 65.1]

**Statement.** Frame (F) with T on three node values is empty.

**Proof.**
- D_4 = τ∘P_2(c), so Ann_T(D_4) is the two-dimensional space Π_T of rows on T with zero node sums. Π_T ⊂ N_4.
- By 65.1(c), 𝒩 = Π_T ⊕ ℝε. So every row of 𝒩 vanishes at the weighted stages of P.
- Let q be the highest weighted stage of P. The only weighted stage above it with node ≠ 1 is stage 11.
- Column q of Δ_φ ∈ 𝒩 reads b_11a_{11,q}δ_{c_11} − b_qI_{c_q} = 0 on 𝒬. This contradicts (I1), since b_q ≠ 0. ∎

### 3.4 Theorem 65A (one T-pair) [PROOF, given (F), 65.1]

**Setting (P).** Frame (F), and:
- T has exactly one two-element class {t_1 < t_2}, with π_T := e_{t_1} − e_{t_2};
- Ann_T(D_4) = span(π_T, θ), where θ is nonzero at each of the other three T-stages and θ_{t_1} + θ_{t_2} ≠ 0;
- (N) N_5 ∩ 𝒩 ⊂ span(π_T, ε).

**(P) holds in the two patterns [PROOF].**
- *m = 4.* This is 64C(b).
- *m = 2, triple {t_1, t_2, r} with τ_p := τ_{t_1} = τ_{t_2} ≠ τ_r, pair {4, 5} with τ_4 ≠ τ_5.* Folding the class, Ann is cut out by ρ̄_pτ_p + ρ_rτ_r = 0, ρ_4τ_4 + ρ_5τ_5 = 0 and Σρτ² = 0.
  - Its solutions are ρ̄_p = xτ_r, ρ_r = −xτ_p, ρ_4 = yτ_5, ρ_5 = −yτ_4, with xτ_pτ_r(τ_p − τ_r) + yτ_4τ_5(τ_4 − τ_5) = 0. So x and y are both nonzero.
  - (N): if ρ ∈ N_5 ∩ 𝒩 has θ-part z, then c∘ρ ∈ 𝒩 forces z(a − b)·Σ_{triple} θτ² = 0. That sum is xτ_pτ_r(τ_p − τ_r) ≠ 0, so z = 0.

**Statement.** Setting (P) is empty.

**Proof.** Choose ν ∈ 𝒩 with ν|_T ≡ θ mod π_T and ν_11 = ν_{t_2} = 0. Then 𝒩 = span(ε, π_T, ν), and ν_i ≠ 0 for i ∈ T ∖ {t_2}. By 65.1, Δ_2 = −βε + sπ_T. Put k := a_11 − a_e and h := a_{t_2} − a_{t_1}.

*Step 0.* For φ ∈ 𝒬, Δ_φ = b_11I_X·ε + λ_π·π_T + ϑℓ·ν.
- Column 11 gives the first coefficient.
- (N), applied to quadratics, gives the last.

*Step 1.* Δ_2A ∈ N_5 ∩ 𝒩 ⊂ span(π_T, ε), and Δ_2A = βk − sh vanishes at column 11. Hence

 (∗) βk − sh = y·π_T.

*Step 2: stage 10 is t_2.*
- 10 weighted: (∗) gives k_10 = a_{11,10} = 0. But Δ_2(10) = 0 gives a_{11,10} = b_10(1 − c_10)²/(2b_11X) ≠ 0.
- 10 = e: (∗) gives a_{11,e} = 0. But Δ_2(e) = −β gives a_{11,e} = X/2.
- 10 ∈ T ∖ {t_2}: column 10 reads b_11a_{11,10}δ_X = ϑν_10ℓ with ν_10 ≠ 0, so ϑ = 0. Then column p_1, the top stage of P, reads b_11a_{11,p_1}δ_X − b_{p_1}I_{c_{p_1}} = b_11I_X·ε_{p_1}.
  - If p_1 is weighted, this contradicts (I1).
  - If p_1 = e, it contradicts (I3).

*Step 3: s ≠ 0.* Column 10 gives λ_π = −σδ_X with σ := b_11a_{11,10}, and s = λ_π(t − 1) = σX. If s = 0, then (∗) gives k = (y/β)π_T and k_10 = a_{11,10} = 0. So k = 0 and rows 11 and e are equal.

*Step 4: ε, π_T ∈ N_5, and h = ην with η ≠ 0.*
- X·Δ_s − Δ_{s²} = (b_11X³/6)·ε lies in N_5, since the π_T-parts cancel. So ε ∈ N_5, and π_T = (βε − Δ_s)/s ∈ N_5.
- h = −π_TA lies in 𝒩 and vanishes at columns 10 and 11. So it has no ε-part and no π_T-part. h ≠ 0 since there are no equal rows.
- Hence h_i ≠ 0 for every i ∈ T ∖ {t_2}.

*Step 5: fold.* Column 10 of (∗) gives y = −βσ/b_11, so b_11k = (2σ/X)h − σπ_T. Put F̂_i := Σ_{t ∈ P, t > i} β_ta_tiδ_{c_t} − β_iI_{c_i}, with β_e := b_11 and β_i := 0 off P. Substituting a_{11,i} = a_{e,i} + k_i in column i (2 ≤ i ≤ 10), the π_T-terms cancel and

 F̂_i = h_i·Ψ, Ψ := (ϑ/η)ℓ − (2σ/X)δ_X ≠ 0.

*Step 6: stage 9 has no place.*
- 9 ∈ T: F̂_9 = 0, so h_9 = 0. This contradicts Step 4.
- 9 ∈ P: −β_9I_{c_9} = h_9Ψ, so Ψ ∝ I_{c_9}. At the next stage p_2 of P, β_9a_{9,p_2}δ_{c_9} − β_{p_2}I_{c_{p_2}} ∈ ℝI_{c_9}. By (I4), β_{p_2} = 0, a contradiction. ∎

### 3.5 Theorem 65C (m = 2, five τ-classes) [PROOF, given (F), 65.1, session 21]

**Setting.** Frame (F). T is a triple at node a with three τ-values and a pair at node b with two.

**Statement.** This setting is empty.

**Proof.**

*Step 0: frame.*
- By 65.1, Δ_2 = −βε. So ε ∈ N_6 and k := a_11 − a_e ∈ N_5 ∩ 𝒩, with k ≠ 0.
- Ann_T(D_4) is {Σ_tr ρτ = 0, Σ_pair ρτ = 0, Σρτ² = 0}. For ρ ∈ N_5 ∩ 𝒩, c∘ρ ∈ 𝒩 forces (a − b)Σ_tr ρτ² = 0, so ρ vanishes on the pair.
- So k|_T = x/(τ_iΠ_τ′(τ_i)) on the triple with x ≠ 0, and k = 0 on the pair.
- c∘k − a·k lies in 𝒩 and vanishes on T and at stage 11. So **(c − a)∘k = 0**.
- N_5 ∩ 𝒩 = span(ε, k).
- Take ν ∈ 𝒩 with ν_11 = 0 completing the basis. It is nonzero on the pair.
- Δ_φ = b_11I_X·ε + λ_k·k + ϑℓ·ν with λ_k(t − 1) = 0. Folding as in 64.2:

 F̂_i = k_iΨ_1 + ν_iϑℓ, Ψ_1(t − 1) = b_11X ≠ 0.

*Step 1: stage 10 ∈ P at node a.*
- If 10 ∈ T, then 0 = k_10Ψ_1 + ν_10ϑℓ. So k_10 = 0, stage 10 is in the pair, and ϑ = 0. Then F̂_i = k_iΨ_1, column p_1 gives Ψ_1 ∝ I_{c_{p_1}}, and column p_2 contradicts (I4).
- So 10 ∈ P. Evaluating at t − 1 gives k_10 = β_10W²/(2b_11X) ≠ 0, with W = 1 − c_10. So c_10 = a.
- Normalize ν_10 = 0. Then Ψ_1 = −(β_10/k_10)I_W, and with k̃ := kβ_10/k_10:

 F̂_i = −k̃_iI_W + ϑν_iℓ.

*Step 2: stage 9 ∈ P with Y := 1 − c_9 = 3W/2.*
- 9 in the triple: β_10a_{10,9}δ_W + k̃_9I_W = ϑν_9ℓ with k̃_9 ≠ 0, against (I3).
- 9 in the pair: β_10a_{10,9}δ_W = ϑν_9ℓ gives ϑ = 0, and column p_2 contradicts (I4) as before.
- So 9 ∈ P and k_9 = 0, because c_9 ≠ a. Then β_10a_{10,9}δ_W − β_9I_Y = ϑν_9ℓ.
- (I1) gives ϑν_9 ≠ 0, and (I3) gives 2Y = 3W.

*Step 3: ν ∝ kA.*
- kA ∈ 𝒩 vanishes at columns 10 and 11, so kA = x_3ν.
- (kA)_9 = k_10a_{10,9} ≠ 0, so x_3 ≠ 0.
- Hence ϑν_i = μ(k̃A)_i, and column 9 becomes β_10a_{10,9}(δ_W − μℓ) = β_9I_Y.
- With Y = 3W/2 this gives β_10a_{10,9} = (9W/8)β_9 and **μ = W³/8**.

*Step 4: stage 8 has no place.* Since (k̃A)_8 = β_10a_{10,8}, column 8 reads

 β_10a_{10,8}·u + β_9a_98·v − β_8I_V + k̃_8I_W = 0, with u := δ_W − μℓ = (W, W², 9W³/8) and v := δ_Y.

- 8 in the triple (β_8 = 0, k̃_8 ≠ 0): det(I_W, u, v) = 3W⁷/64 ≠ 0.
- 8 in the pair (β_8 = k̃_8 = 0): u and v are independent, so a_{10,8} = 0. Then ϑν_8 = μβ_10a_{10,8} = 0, while ϑ ≠ 0 and ν_8 ≠ 0.
- 8 ∈ P (k̃_8 = 0, β_8 ≠ 0): det(I_V, u, v) = 3V²W³(2V − 3W)²/64. So V = Y and c_8 = c_9, against (F3). ∎

### 3.6 Corollary 65D [PROOF, given the above and the cited closures of m = 5]

For c_12 = 1:
- L-W4 with z = 6, b_1 ≠ 0 and |T| = 5 is empty;
- L-W4 with b_1 = 0, z = 7 and |T| = 5 is empty. This is (7-I) in every node pattern, together with (X_1).

**Left in L-W4.**
- |T| = 4 with two zero-weight stages off T: for z = 6 only the pattern with a T-pair; for z = 7 all of (7-II).
- |T| = 3, if it is not excluded.
- b_1 = 0 with z = 5, 6.

## 4. Computations to run

**Script BP (session 65).**

*Purpose.* It checks the algebra used in 3.1 to 3.5:
- the independence facts (I1) to (I4);
- the identity X·I_X(s) − I_X(s²) = X³/6 of 65A Step 4;
- the constants Y = 3W/2, 9W/8 and μ = W³/8 of 65C Step 3;
- the two determinants of 65C Step 4;
- the annihilator computation of 3.4;
- the Vandermonde determinant of 65.1.

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.*
- A FAIL in (I1) to (I4) reopens 65A or 65B.
- A FAIL in the 65C constants or determinants reopens the pattern m = 2 with five classes.

The script does not test the dimension arguments (65.1, Steps 1 to 5 of 65A, Step 0 of 65C). No 12-stage tableau exists to test them on.

*Expected time.* Under 10 seconds.

```python
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t = sp.symbols('t')
X, W, Y, V = sp.symbols('X W Y V')
r = sp.symbols('r1:4')
phi = sum(r[j]*(1 - t)**(j + 1) for j in range(3))      # general element of Q

def row(expr):
    e = sp.expand(expr)
    return sp.Matrix([[e.coeff(r[j]) for j in range(3)]])
def dl(x): return row(phi.subs(t, 1 - x))
def In(x): return row(sp.integrate(phi, (t, 1 - x, 1)))
ell = row(sp.Poly(sp.expand(phi), t).coeff_monomial(t**3))
def same(a, b): return sp.simplify(a - b) == 0
def det3(a, b, c): return sp.factor(sp.Matrix.vstack(a, b, c).det())

out("coordinates: delta = (x,x^2,x^3), I = (x^2/2,x^3/3,x^4/4), ell = (0,0,-1)",
    list(dl(X)) == [X, X**2, X**3] and
    all(same(u, v) for u, v in zip(In(X), [X**2/2, X**3/3, X**4/4])) and
    list(ell) == [0, 0, -1])

# (I1) delta_x and I_w never proportional
M = sp.Matrix.vstack(dl(X), In(W))
m12 = sp.factor(M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0])
m23 = sp.factor(M[0, 1]*M[1, 2] - M[0, 2]*M[1, 1])
out("(I1) minors: X W^2 (2W-3X)/6 and X^2 W^3 (3W-4X)/12",
    same(m12, X*W**2*(2*W - 3*X)/6) and same(m23, X**2*W**3*(3*W - 4*X)/12))
out("(I1) 2W = 3X and 3W = 4X only at X = W = 0",
    sp.solve([2*W - 3*X, 3*W - 4*X], [X, W], dict=True) == [{X: 0, W: 0}])

# (I2), (I3), (I4)
out("(I2) det(delta_X, delta_Y, ell) = -X Y (Y - X)",
    same(det3(dl(X), dl(Y), ell), -X*Y*(Y - X)))
out("(I3) det(delta_X, I_W, ell) = -X W^2 (2W - 3X)/6",
    same(det3(dl(X), In(W), ell), -X*W**2*(2*W - 3*X)/6))
out("(I3) det(delta_X, I_X, ell) = X^4/6", same(det3(dl(X), In(X), ell), X**4/6))
d4 = det3(dl(W), In(W), In(Y))
c4 = sp.simplify(d4/(W**4*Y**2*(Y - W)**2))
print("  det(delta_W, I_W, I_Y) =", d4, flush=True)
out("(I4) det(delta_W, I_W, I_Y) = const * W^4 Y^2 (Y-W)^2, const != 0",
    c4.is_number and c4 != 0)

# 65A Step 4: X*Delta_s - Delta_{s^2} has eps-coefficient b11 X^3/6 and no pi_T part
out("65A Step 4: X I_X(s) - I_X(s^2) = X^3/6 and X delta_X(s) - delta_X(s^2) = 0",
    same(X*In(X)[0] - In(X)[1], X**3/6) and same(X*dl(X)[0] - dl(X)[1], 0))

# 65A Step 5: b11 k = (2 sigma/X) h - sigma pi_T from (*) with y = -beta sigma/b11
b11, sig = sp.symbols('b11 sigma')
beta = b11*X**2/2
out("65A Step 5: b11*s/beta = 2 sigma/X with s = sigma X", same(b11*(sig*X)/beta, 2*sig/X))

# 65C Step 3: I_Y = lam (delta_W - mu ell)
lam, mu = sp.symbols('lam mu')
eqs = list(In(Y) - lam*(dl(W) - mu*ell))
lam0 = sp.solve(eqs[0], lam)[0]
e2 = sp.factor(eqs[1].subs(lam, lam0))
print("  second coordinate after eliminating lam:", e2, flush=True)
out("65C: second coordinate forces Y = 3W/2 (factor 2Y - 3W)",
    same(e2, Y**2*(2*Y - 3*W)/6) or same(e2, -Y**2*(2*Y - 3*W)/6) or
    sp.simplify(e2/(Y**2*(2*Y - 3*W))).is_number)
Y0 = 3*W/2
lam1 = sp.simplify(lam0.subs(Y, Y0))
mu1 = sp.solve(eqs[2].subs({Y: Y0, lam: lam1}), mu)[0]
out("65C: lam = 9W/8 and mu = W^3/8", same(lam1, 9*W/8) and same(mu1, W**3/8))

# 65C Step 4
u = dl(W) - (W**3/8)*ell
v = dl(Y0)
out("65C: u = (W, W^2, 9W^3/8)", all(same(a, b) for a, b in zip(u, [W, W**2, 9*W**3/8])))
out("65C: u and v independent", sp.Matrix.vstack(u, v).rank() == 2)
dA = det3(In(W), u, v)
dB = det3(In(V), u, v)
print("  det(I_W, u, v) =", dA, "   det(I_V, u, v) =", dB, flush=True)
out("65C: det(I_W, u, v) = 3 W^7/64", same(dA, 3*W**7/64))
out("65C: det(I_V, u, v) = 3 V^2 W^3 (2V - 3W)^2/64",
    same(dB, 3*V**2*W**3*(2*V - 3*W)**2/64))

# 3.4: annihilator for m = 2 with a folded tau-class
tp, tr, t4, t5 = sp.symbols('tau_p tau_r tau_4 tau_5')
M2 = sp.Matrix([[tp, tr, 0, 0], [0, 0, t4, t5], [tp**2, tr**2, t4**2, t5**2]])
ns = M2.nullspace()
out("3.4: folded annihilator is one-dimensional", len(ns) == 1)
th = ns[0]
out("3.4: all four folded entries of theta are nonzero rational functions",
    all(sp.simplify(z) != 0 for z in th))
S = sp.simplify(th[0]*tp**2 + th[1]*tr**2)
out("3.4: triple sum of theta*tau^2 = theta_p * tau_p * (tau_p - tau_r)",
    same(S, th[0]*tp*(tp - tr)))

# 65.1: three tau-classes, moments j = 1, 2, 3
t1, t2, t3 = sp.symbols('tau_1 tau_2 tau_3')
Vd = sp.factor(sp.Matrix([[t1, t2, t3], [t1**2, t2**2, t3**2], [t1**3, t2**3, t3**3]]).det())
cV = sp.simplify(Vd/(t1*t2*t3*(t1 - t2)*(t1 - t3)*(t2 - t3)))
out("65.1: det[tau_i^j], j = 1..3, = const * tau1 tau2 tau3 * prod(differences)",
    cV.is_number and cV != 0)
# two classes, moments j = 1, 2
V2 = sp.factor(sp.Matrix([[t1, t2], [t1**2, t2**2]]).det())
out("65.1: two classes: det = tau1 tau2 (tau2 - tau1)", same(V2, t1*t2*(t2 - t1)))

# Delta_2 at a zero-weight copy and at a weighted stage directly below stage 11
a, b10 = sp.symbols('a b10')
sol_e = sp.solve(sp.Eq(-b11*X*a, -beta), a)[0]
sol_w = sp.solve(sp.Eq(-b11*X*a + b10*W**2/2, 0), a)[0]
out("Delta_2(e) = -beta gives a_{11,e} = X/2; Delta_2(10) = 0 gives a_{11,10} = b10 W^2/(2 b11 X)",
    same(sol_e, X/2) and same(sol_w, b10*W**2/(2*b11*X)))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 66, 2026-12-11 14:13, 17 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN, BO and BP were not given to me.

- **E, leaf L-W4 with four τ-stages (|T| = 4) and two zero-weight stages off T: empty in every node pattern, by hand proof (Theorem 66A).** This holds for z = 6 with b_1 ≠ 0 and for z = 7 with b_1 = 0. It closes the rest of (X6) and all of (7-II), and re-proves 56B without using b_1.
- **Tool (Lemma 66.1, one-functional fold).** If the class sums of 𝒩, and of "weighted row minus class-minimum row", lie on one line ℝĝ, the two top weighted classes contradict Lemma 56.1. This is 56A with its closing argument, proved here from the column formula alone.
- **[ERROR, omission since session 55] The sub-leaf |T| = 3 is missing from the table.** Nothing I can see or derive excludes T = {2,3,4} with three zero-weight stages off T, for z = 6 (b_1 ≠ 0) and z = 7 (b_1 = 0). Proposition 66B frames it and closes part of it.
- **R.** 65.1, 65A, 65B and 65C are refereed and stand.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (distinct nodes; L-α) | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0 | empty: proof + exact computation (see question Q below) | 44–50; AY |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 6, 5 | empty | 48B, 52.1, AZ, BD; 57A, BI, 65A–C |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 4 | **empty: proof, all patterns** | **66.1, 66A** (56B for (Sep)) |
| L-W4, z = 7, b_1 = 0, \|T\| = 6, 5 | empty: proof | 60A; 64A, 64B, 65.1, 65A–C |
| L-W4, z = 7, b_1 = 0, \|T\| = 4 ((7-II)) | **empty: proof** | **66.1, 66A** |
| **L-W4, \|Z′\| = 6, \|T\| = 3 (new row)** | **open: framed; empty if all three off-T zero-weight nodes are 0 or weighted nodes** | **66B** |
| L-W4, b_1 = 0, z = 5, 6 | open | 60B |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest open | 20B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 65.1, 65B, 65A (Steps 0–6 and both patterns of (P)), 65C (Steps 0–4, all constants).
- **[PROOF]** Lemma 66.1 (D(1), order 9, the column formula and Lemma 56.1 only).
- **[PROOF, given 13A, 13C/21/22A, 42B (n_5 ≥ 2), Fang's Lemma 6, Butcher's bound]** Theorem 66A.
- **[PROOF, same inputs]** Proposition 66B (a)–(d).

**Question Q (not an error claim).** For z = 4 and z = 5 with b_1 ≠ 0, the visible verdicts of sessions 43–50 name sub-cases with T = Z. The rank count (49.1) does not exclude a zero-weight stage off T there: (|T|, |Z_0|) = (3,1) for z = 4, and (4,1) or (3,2) for z = 5. I cannot see 44B, 45A and 45B, which may cover them. Someone with those STATEs should confirm; otherwise they are sub-leaves, and 66.1 is the tool to try first.

**Where 12 stages is used.** In dim 𝒩 = 3 and n_5 ≥ 2. With two off-T zero weights at weighted nodes, 𝒩 modulo pair differences has dimension at most 1, and so has the image of ρ ↦ ρA on pair differences.

**Resting on (cited, not visible to me).**
- 13A; 13C (m ≥ 3: τ = Q(c) on T, D_4 = τ∘P_2(c), {2,3,4} ⊂ T); sessions 21–22 (m = 2: T ⊇ {2,3,4,5}, two τ-values per node when |T| = 4).
- 42B, through n_5 = dim N_5 ≥ 2.
- The Radau lock (session 23) and 60.1, for distinct weighted nodes outside {0, 1}.
- Fang's Lemma 6 (no equal rows) and Butcher's bound.

**Agenda.**
- R: settled through 65C. 66.1, 66A and 66B are unread.
- A, B, C, D, D2: settled.
- E: in progress. Open: L-W4 with |T| = 3; L-W4 with b_1 = 0, z = 5, 6; question Q; L-α3Z; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue near the end.

**Plan** (about 16 sessions after this one).
- 67: |T| = 3.
- 68: L-W4 with b_1 = 0, z = 5, 6, and question Q.
- 69–72: L-α3Z.
- 73–74: L-L2, L-K, L-M1m3.
- 75–77: F.
- 78: H.
- 79: G.
- 80–82: buffer and final G.

**Where session 67 should start.**
1. Referee 66.1 and 66A. The crux is case A: N_5 ⊂ span(pair differences), which uses six node values against six moments, together with n_5 ≥ 2.
2. |T| = 3, from 66B.
   - Rows 5..12 see T through one vector: a_ij = g_iχ_j.
   - g = A(c²τ) off T lies in D_5, and b∘g on k_4, …, 11 is a multiple of the dependency of the four δ's.
   - Open parts: one new node with both other stages at c_11 and Δ_2A = 0 (a three-stage dead row; Lemma 42.1 may apply, I cannot see it); two or three new nodes.
   - First step: decide N_5 ∩ 𝒩 from Δ_2, cΔ_2, Δ_2A, Δ_{(1−t)²}. Then write rows 5 and 6 with stage order 4, which give 9S_2² = 8S_1S_3 for S_k = Σχ_jc_j^k.
   - This sub-leaf is the 12-stage shape nearest to the known 13-stage families (zero weights at stages 2, 3, 4). If it resists, write the ansatz as agenda item 7 asks.

```json
{"session": 66, "item": "R+E",
 "verdict": "Leaf L-W4 with four tau-stages and two zero-weight stages e, e' off T = supp tau is empty in every node pattern, for z = 6 with b_1 != 0 (rest of (X6); (Sep) re-proved) and z = 7 with b_1 = 0 (all of (7-II)): Theorem 66A, hand proof. Zero node sums of Delta_2 force e at the node of stage 11. If e' sits at a new node, N_5 cap N_4^0 lies in span(pair difference on T, e_e - e_11): with (Sep) rows 11 and e are equal; with a T-pair, stage 10 is forced to be its upper member and e_e - e_11 lies in N_5. If e' sits at node 0 or a weighted node, N_5 lies in the span of pair differences (six node values against six moments) and has dimension >= 2 (42B). In all cases Lemma 66.1 (one-functional fold) applies: class sums of the column identity read F_K = g_K Psi with one functional Psi, and the two top weighted classes contradict the independence of delta_w, I_w, I_y. Omission found: |T| = 3 (T = {2,3,4}, three zero-weight stages off T, |Z'| = 6) was never listed; Proposition 66B frames it (D_4 = R^T, rows >= 5 see T through one vector) and closes it when all three off-T nodes are 0 or weighted nodes, and with one new node except a three-stage dead row. Session 65 refereed, stands. Nothing run; Script BQ checks the algebra.",
 "status": {"R": "settled through 65C; 66.1, 66A, 66B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; Script BN pending)", "E": "in progress: L-W4 with |T| = 4, 5, 6 empty for z = 6 (b_1 != 0) and z = 7 (b_1 = 0). Open: L-W4 with |T| = 3 (new, framed by 66B); L-W4 b_1 = 0 with z = 5, 6; question Q (off-T zero weights for z = 4, 5); L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 61 + 62 with this session's table; reissue near the end of the run", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-W4 with |T| = 3 from Proposition 66B (dead-row exception; two or three new nodes); then b_1 = 0 with z = 5, 6 and question Q",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 65.1 [CHECKED].**
- Δ_2 kills c^jτ (j ≤ 4), c^jτ² (j ≤ 2) and τ³, all of degree ≤ 6.
- For m ≥ 3 the node sums of Δ_2∘τ vanish on at most five nodes. For m = 2 the pair falls to the 2×2 system in τ and τ², and the triple to the 3×3 system in τ, τ², τ³.
- Off T, six node values meet seven moments, so the partner of stage 11 is e.
- (c) Injectivity: a row of 𝒩 vanishing on T ∪ {e} lives on five distinct nodes and kills P_4.

**Theorem 65B [CHECKED].** Π_T ⊂ 𝒩 has dimension 2, so column q reads b_11a_{11,q}δ − b_qI = 0, against (I1). Both minors recomputed.

**Theorem 65A [CHECKED].**
- (P) in both patterns: for m = 4 the node sums of θ∘τ are proportional to 1/Π_4′; for m = 2 I recomputed the solution of the three equations and (N).
- Step 2: when 10 ∈ T ∖ {t_2}, it is not t_1, so π_T(10) = 0 as used.
- Step 4: X·I_X(s) − I_X(s²) = X³/6, and the δ-parts cancel.
- Step 5: y = −βσ/b_11 is exactly what cancels the π_T-terms.
- Step 6: uses ν_{t_1} = θ_{t_1} + θ_{t_2} ≠ 0, which is in (P).

**Theorem 65C [CHECKED].**
- (c − a)∘k vanishes on T and at stage 11, so it is a multiple of ε with coefficient 0.
- Step 3: 9W/8 and μ = W³/8 recomputed.
- Step 4: at W = 1 the two determinants are 27/64 − 9/16 + 3/16 = 3/64 and (3/64)(2V − 3)².

No error. Session 65's closing question on |T| = 3 is answered in 3.4: it is not excluded.

## 3. Work

### 3.1 Frame (F4) and standing facts

**(F4).**
- 12 stages, order 9, D(1), b_12 ≠ 0, no equal rows, dim D_4 = 3, M = 0.
- T = supp τ consists of four zero-weight stages.
- Stages 2..11 are T, two zero-weight stages e, e′ off T, and four weighted stages k_4 < k_3 < k_2 < k_1.
- The weighted nodes are distinct and none is 0 or 1. Put 𝒪 := {0, c_{k_4}, c_{k_3}, c_{k_2}, c_{k_1}}.

(F4) holds for z = 6 with b_1 ≠ 0 (Radau lock) and for z = 7 (60.1). As in session 65, k_1 = 11, X := 1 − c_11 and β := Δ_2(11) = b_11X²/2 ≠ 0.

**Facts.**
- (G1) For φ ∈ 𝒬 and 1 ≤ i ≤ 11: Δ_φ(i) = Σ_{weighted t ≤ 11} b_ta_ti δ_{c_t}(φ) − b_iI_{c_i}(φ), and Δ_φ ∈ 𝒩. Quadratic φ give Δ_φ ∈ N_5, and Δ_{t−1} = Δ_2 ∈ N_6.
- (G2) ρ ∈ N_j implies c∘ρ and ρA ∈ N_{j−1}.
- (G3) If b_10 = 0 then a_{11,10} ≠ 0. Otherwise D(1) at column 10 gives a_{12,10} = 0, stage 10 is unused, and Butcher's bound is violated.
- (G4) n_5 ≥ 2 (42B).
- (I1), (I4) of session 65.

**D_4 on T (cited).**
- m = 4: Ann_T(D_4) = ℝθ with θ = 1/(τΠ_T′).
- m = 2: Ann_T(D_4) = ℝθ with θ nowhere zero (65's computation with two pairs).
- m = 3: T = {2,3,4,r} with one equal-node pair t_1 < t_2, τ_{t_1} = τ_{t_2}, and Ann_T(D_4) = ℝπ_T, π_T = e_{t_1} − e_{t_2}.

Restriction 𝒩 → Ann_T(D_4) ⊕ ℝ^{e,e′} is an isomorphism: the kernel lives on five distinct nodes and kills P_4. Let V := rows of 𝒩 vanishing on T (dimension 2) and U := N_5 ∩ 𝒩.

### 3.2 Lemma 66.1 (one-functional fold) [PROOF]

**Setting.** 12 stages, order 9, D(1). Let 𝒞 be a partition of the stages 1..11 into equal-node classes, each with at most one weighted stage. For a row ρ write ρ̂ for its vector of class sums. For a weighted class L let w_L be its weighted stage, μ_L its smallest stage and b_L its weight. Assume there is ĝ ∈ ℝ^𝒞 with:
- (H1) ν̂ ∈ ℝĝ for every ν ∈ 𝒩;
- (H2) the class sums of a_{w_L} − a_{μ_L} lie in ℝĝ, for every weighted class L;
- (H3) the two weighted classes with the largest minima, K^a above K^b, have distinct nodes, both ≠ 1.

**Statement.** No such method exists.

**Proof.**
- Sum (G1) over i ∈ K. By (H1) the left side is ĝ_Kψ_0(φ) with a functional ψ_0 (take ψ_0 = 0 if ĝ = 0).
- By (H2), Σ_{i∈K} a_{w_L,i} = â_{L,K} + x_Lĝ_K, with â_{L,K} := Σ_{i∈K} a_{μ_L,i}.
- Hence F_K := Σ_L b_Lâ_{L,K}δ_{c_L} − b_KI_{c_K} = ĝ_KΨ, with Ψ := ψ_0 − Σ_L b_Lx_Lδ_{c_L}.
- â_{L,K} = 0 unless min K < μ_L, because A is strictly lower triangular.
- So F_{K^a} = −b_aI_{c_a}. Hence Ψ is a nonzero multiple of I_{c_a}.
- F_{K^b} = b_aâ_{a,b}δ_{c_a} − b_bI_{c_b} ∈ ℝI_{c_a}. By (I4), b_b = 0, a contradiction. ∎

Zero-weight classes play no role. Stage 1 forms or joins the lowest class.

### 3.3 Theorem 66A [PROOF, given the inputs listed in the STATE]

**Statement.** Frame (F4) is empty.

**Step 1: a zero-weight stage at c_11.**
- Δ_2 kills c^jτ (j ≤ 4) and c^jτ² (j ≤ 2). For m = 4 and m = 2 this gives Δ_2|_T = 0. For m = 3 it gives Δ_2|_T = sπ_T.
- Δ_2 − sπ_T kills c^j for j ≤ 6 and lives on 1, k_4, …, k_1, e, e′. That is at most seven node values, so its node sums vanish.
- Δ_2(11) = β ≠ 0, so a stage of Z_0 has node c_11. Call it e. Then ε := e_e − e_11 ∈ V.
- Let ν′ ∈ V be the row with ν′(e) = 0 and ν′(e′) = 1.

**Step 2: C-invariance.** Let ρ ∈ U, with θ-part x.
- For m = 4 and m = 2: (c∘ρ)|_T ∈ ℝθ, and θ is nowhere zero on at least two nodes, so x = 0.
- For m = 3: c∘π_T = c_{t_1}π_T.
- In both cases ρ_V := ρ − xπ_T ∈ V and c∘ρ_V ∈ V.
- Comparing coordinates at e and e′ gives ρ(e′)·(c − c_{e′})∘ν′ = 0.

**Case B: c_{e′} ∉ 𝒪.** Then ν′ is a multiple of 1/Π_6′ on the six distinct nodes 𝒪 ∪ {c_{e′}}. It is nonzero at stage 11, so ρ(e′) = 0 for every ρ ∈ U.

- *(Sep), m ∈ {2, 4}.* U ⊂ ℝε.
  - Δ_2 ∈ U and Δ_2(11) = β give Δ_2 = −βε.
  - So ε ∈ N_6 and k := a_11 − a_e = −εA ∈ U.
  - k vanishes at column 11, so k = 0. Rows 11 and e are equal, a contradiction.
- *m = 3.* U ⊂ span(π_T, ε) and Δ_2 = sπ_T − βε. Put h := a_{t_2} − a_{t_1}.
  - Δ_2A = βk − sh ∈ U vanishes at column 11. So (∗) βk − sh = yπ_T.
  - Stage 10 weighted: (∗) gives a_{11,10} = 0, while Δ_2(10) = 0 gives a_{11,10} = b_10(1 − c_10)²/(2b_11X) ≠ 0.
  - Stage 10 = e: (∗) gives a_{11,e} = 0, while Δ_2(e) = −β gives a_{11,e} = X/2.
  - Stage 10 = e′ or a single T-stage: Δ_2(10) = 0 gives a_{11,10} = 0, against (G3).
  - So 10 = t_2. Put σ := b_11a_{11,10} ≠ 0. Column 10 gives the π_T-coefficient of Δ_φ as −σδ_X, and column 11 gives the ε-coefficient as b_11I_X.
  - For φ_j = (1 − t)^j (j = 1, 2), Δ_{φ_j} ∈ U has no ν′-part: Δ_{φ_j} = −σX^jπ_T + (b_11X^{j+1}/(j+1))ε.
  - XΔ_{φ_1} − Δ_{φ_2} = (b_11X³/6)ε ∈ N_5. So ε ∈ N_5 and k ∈ 𝒩.
  - Apply 66.1 with the classes {e, 11}, {t_1, t_2} and singletons. (H1): π_T and ε fold to 0, so fold(𝒩) = ℝν̂′. (H2): k ∈ 𝒩. (H3): the weighted classes are those of k_4, …, k_1. Contradiction.

**Case A: c_{e′} ∈ 𝒪.** Take as classes the node classes of 1, k_4, …, k_1 together with their copies in Z_0, the T-pair for m = 3, and singletons. Let V_pd be the span of the differences inside off-T classes. Then V_pd = V, of dimension 2.

- *N_5 ⊂ 𝒩.* Let ρ ∈ N_5, with ρ(12) arbitrary. As in Step 2, ρ − xπ_T vanishes on T. It kills P_5(c) and lives on the six node values 𝒪 ∪ {1}. So its node sums vanish: ρ(12) = 0 and ρ − xπ_T ∈ V_pd. Hence U = N_5 and dim U ≥ 2 by (G4).
- *(Sep).* U ⊂ V, so U = V.
  - Each in-class difference lies in N_5, so its image under A lies in 𝒩 by (G2). This is (H2).
  - (H1): fold(𝒩) = ℝν̂_θ, since V folds to 0.
  - 66.1 gives a contradiction.
- *m = 3.* 𝒩 = span(π_T) ⊕ V_pd and fold(𝒩) = 0.
  - The map V_pd → ℝ^𝒞, ρ ↦ fold(ρA), vanishes on U ∩ V_pd: there ρA ∈ 𝒩.
  - U ∩ V_pd has codimension ≤ 1 in V_pd, since dim U ≥ 2 inside the 3-dimensional 𝒩.
  - So the image lies in a line ℝĝ. That gives (H2), and (H1) is trivial.
  - 66.1 gives a contradiction. ∎

**Remark.** For (Sep) with c_{e′} ≠ c_11, U = V also follows without 42B. Write Δ_2 = −βε + s′ε′. If s′ ≠ 0, then (c − c_{e′})Δ_2 ∈ U gives ε, ε′ ∈ U. If s′ = 0, then k = Δ_2A/β ∈ V vanishes at column 11, so it is a nonzero multiple of ε′.

**Corollary 66A′.** For c_12 = 1, L-W4 with |T| = 4 is empty for z = 6, b_1 ≠ 0, and for z = 7, b_1 = 0.

### 3.4 Proposition 66B (the sub-leaf |T| = 3) [PROOF of (a)–(d)]

**Setting (F3).** As (F4), but |T| = 3 and Z_0 = {e, e′, e″}.

**(a) Shape.**
- m = 2 needs |T| ≥ 4, so m ≥ 3 and T = {2,3,4} on three distinct nodes.
- D_4 lives on T and has dimension 3, so **D_4 = ℝ^T**.
- Every row of N_4 vanishes on T, and 𝒩 → ℝ^{Z_0} is an isomorphism (five nodes, as before).
- Stages 5..10 are Z_0 and k_4, k_3, k_2.
- By 49.1, |T| = 3 with three off-T zero weights needs |Z′| = 6, so only z = 6 (b_1 ≠ 0) and z = 7 (b_1 = 0) occur.

**(b) Rank one.**
- Aτ ∈ D_3 and A(c∘τ) ∈ D_4 vanish off T. So for i ≥ 5 the triple (a_i2, a_i3, a_i4) is orthogonal to (τ_j) and (c_jτ_j).
- Hence a_ij = g_iχ_j with χ_j = 1/(τ_jΠ_T′(c_j)).
- g = A(c²∘τ) off T, and g ≠ 0: otherwise stage 4 is unused.
- Column j ∈ T of (G1) gives Σ_{t = k_4..k_1} b_tg_tδ_{c_t} = 0 on 𝒬. So (b_tg_t) is a multiple of the unique dependency of the four δ's, all of whose entries are nonzero.

**(c) All three nodes in 𝒪: empty.** The proof of Case A, m = 3, applies with π_T removed: N_5 ⊂ span(in-class differences) = 𝒩, dim U ≥ 2, the map ρ ↦ fold(ρA) has rank ≤ 1, and 66.1 applies.

**(d) Exactly one node outside 𝒪, at stage f.**
- There are at most seven node values, so Step 1 gives a copy e of stage 11.
- Step 2 gives U ⊂ V_pd, the rows of 𝒩 vanishing at f.
- If the third stage is not at c_11, the Remark gives U = V_pd.
- If it is at c_11, Δ_2A ∈ U vanishes at column 11, so Δ_2A = y(e_e − e_{e″}). For y ≠ 0 again U = V_pd.
- With U = V_pd, 66.1 applies with ĝ = ν̂_f: empty.
- **Exception:** e and e″ both at c_11 and Δ_2A = 0.

**Open in (F3).** The exception of (d); two or three node values outside 𝒪. With three, the zero node sums of Δ_2 are no longer automatic.

## 4. Computations to run

**Script BQ (session 66).**

*Purpose.* It checks the algebra behind 3.2 to 3.4:
- (I4), and the quadratic identity of Case B;
- the values of a_{11,10} and a_{11,e} used at stage 10;
- that a row killing P_4 on six distinct nodes is nowhere zero;
- the moments of χ;
- that the dependency of four δ's on 𝒬 has no zero entry;
- the bookkeeping of the fold in Lemma 66.1, on exact random data: the folded identity, and the triangularity at the two top classes.

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.* A FAIL in (I4) or in the fold bookkeeping reopens 66.1, and with it 66A and 66B(c), (d). A FAIL in the stage-10 values reopens Case B for m = 3.

The script does not test the dimension arguments (Step 2, N_5 ⊂ 𝒩, the use of 42B). No 12-stage tableau exists to test them on.

*Expected time.* Under 10 seconds.

```python
import random
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

X, W, Y = sp.symbols('X W Y')
def dl(x): return sp.Matrix([[x, x**2, x**3]])            # delta at node 1-x on Q, basis (1-t)^j
def In(x): return sp.Matrix([[x**2/2, x**3/3, x**4/4]])   # integral from 1-x to 1
def same(a, b): return sp.simplify(a - b) == 0

# (I4)
d4 = sp.factor(sp.Matrix.vstack(dl(W), In(W), In(Y)).det())
print("  det(delta_W, I_W, I_Y) =", d4, flush=True)
out("(I4) det = -W^4 Y^2 (Y-W)^2/24", same(d4, -W**4*Y**2*(Y - W)**2/24))

# (I1) at equal nodes: delta_X and I_X independent
out("(I1) delta_X, I_X independent (minor -X^4/6)",
    same(dl(X)[0]*In(X)[1] - dl(X)[1]*In(X)[0], -X**4/6))

# Case B, m = 3: X*Delta_{phi_1} - Delta_{phi_2}
out("Case B: X*I_X(phi_1) - I_X(phi_2) = X^3/6 and the delta-parts cancel",
    same(X*In(X)[0] - In(X)[1], X**3/6) and same(X*dl(X)[0] - dl(X)[1], 0))

# stage-10 values
b11, b10, a = sp.symbols('b11 b10 a')
beta = b11*X**2/2
out("Delta_2(10) = 0 (weighted) gives a_{11,10} = b10 W^2/(2 b11 X)",
    same(sp.solve(sp.Eq(-b11*X*a + b10*W**2/2, 0), a)[0], b10*W**2/(2*b11*X)))
out("Delta_2(e) = -beta with e = 10 gives a_{11,e} = X/2",
    same(sp.solve(sp.Eq(-b11*X*a, -beta), a)[0], X/2))

random.seed(66)
def rnd(lo=-9, hi=9, den=7):
    while True:
        v = R(random.randint(lo, hi), random.randint(1, den))
        if v != 0:
            return v
def distinct(n, avoid=()):
    s = []
    while len(s) < n:
        v = rnd()
        if v not in s and v not in avoid:
            s.append(v)
    return s

# a row killing P_4 on six distinct nodes is one-dimensional and nowhere zero
good = True
for _ in range(3):
    xs = distinct(6)
    ns = sp.Matrix(5, 6, lambda i, j: xs[j]**i).nullspace()
    good = good and len(ns) == 1 and all(v != 0 for v in ns[0])
out("six nodes, moments 0..4: null space of dimension 1, no zero entry", good)

# chi_j = 1/(tau_j Pi'(c_j)): moments of chi*tau
good = True
for _ in range(3):
    c = distinct(3); tau = distinct(3)
    chi = [1/(tau[j]*sp.prod([c[j] - c[l] for l in range(3) if l != j])) for j in range(3)]
    m = [sum(chi[j]*tau[j]*c[j]**k for j in range(3)) for k in range(3)]
    good = good and m == [0, 0, 1]
out("66B(b): sum chi tau c^k = 0, 0, 1 for k = 0, 1, 2", good)

# dependency of four deltas on Q: one-dimensional, no zero entry
good = True
for _ in range(3):
    xs = distinct(4)
    ns = sp.Matrix(3, 4, lambda i, j: xs[j]**(i + 1)).nullspace()
    good = good and len(ns) == 1 and all(v != 0 for v in ns[0])
out("66B(b): four deltas on Q have one dependency, no zero entry", good)

# Lemma 66.1: fold bookkeeping on exact random data
def fold_test(seed):
    random.seed(seed)
    classes = [[1], [2], [3], [4, 5], [6, 11], [7, 9], [8], [10]]
    wst = {4: 11, 5: 9, 6: 8, 7: 10}                 # class index -> weighted stage
    nodes = distinct(len(classes), avoid=(R(1),))
    cnode = {}
    for q, K in enumerate(classes):
        for i in K:
            cnode[i] = nodes[q]
    b = {i: R(0) for i in range(1, 12)}
    for q, w in wst.items():
        b[w] = rnd()
    b[1] = rnd()
    A = {i: {j: (rnd() if j < i else R(0)) for j in range(1, 12)} for i in range(1, 12)}
    eta = {j: (rnd() if j <= 5 else R(0)) for j in range(1, 12)}
    zeta = {j: R(0) for j in range(1, 12)}
    zz = rnd(); zeta[4] = zz; zeta[5] = -zz          # zero class sums
    xL = {4: rnd(), 5: rnd(), 6: R(0), 7: R(0)}
    mu = {q: min(classes[q]) for q in wst}
    for q in (4, 5):
        w, m0 = wst[q], mu[q]
        for j in range(1, 12):
            A[w][j] = A[m0][j] + xL[q]*eta[j] + (zeta[j] if q == 4 else R(0))
    lower = all(A[i][j] == 0 for i in range(1, 12) for j in range(i, 12))
    def dv(i): return dl(1 - cnode[i])
    def iv(i): return In(1 - cnode[i])
    ghat = [sum(eta[i] for i in K) for K in classes]
    Psi_part = sum((b[wst[q]]*xL[q]*dv(wst[q]) for q in wst), sp.zeros(1, 3))
    ok = lower
    F = []
    for qK, K in enumerate(classes):
        lhs = sp.zeros(1, 3)
        for i in K:
            lhs += sum((b[wst[q]]*A[wst[q]][i]*dv(wst[q]) for q in wst), sp.zeros(1, 3)) - b[i]*iv(i)
        FK = sum((b[wst[q]]*sum(A[mu[q]][i] for i in K)*dv(wst[q]) for q in wst), sp.zeros(1, 3)) \
             - sum(b[i] for i in K)*iv(K[0])
        F.append(FK)
        ok = ok and (lhs - FK - ghat[qK]*Psi_part) == sp.zeros(1, 3)
    # top two weighted classes by minimum: [10] (index 7), then [8] (index 6)
    ok = ok and F[7] == -b[10]*iv(10)
    ok = ok and F[6] == b[10]*A[10][8]*dv(10) - b[8]*iv(8)
    return ok
out("66.1: folded identity and triangularity, three seeds", all(fold_test(s) for s in (1, 2, 3)))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 67, 2026-12-11 14:29, 16 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BQ were not given to me.

- **E, leaf L-W4 with |T| = 3: empty in every pattern, by a short hand proof (Theorem 67A, Corollary 67B).** If τ lives on exactly the stages 2, 3, 4, stages 5 and 6 have stage order 4 and see the columns 2, 3, 4 through one fixed vector. Three moment equations then force c_6 ∈ {0, c_5}, and row 6 equals row 5 or row 1.
- **So L-W4 with |Z′| = 6 is empty for c_12 = 1:** z = 6 with b_1 ≠ 0 and z = 7 with b_1 = 0, for |T| = 6, 5, 4, 3. Proposition 66B and its open parts are superseded.
- **General form (67B).** For c_12 = 1 and m ≥ 3, stage 5 or stage 6 lies in T = supp τ, in every row of the table, whatever the weights.
- **Question Q of session 66, partly answered.** The patterns (|T|, |Z_0|) = (3,1) for z = 4 and (3,2) for z = 5 do not exist. Only (4,1) for z = 5, b_1 ≠ 0 remains a question.
- **Two tools, proved for later use.** Lemma 67.2 is the top-column analysis of 57A/64A in abstract form. Lemma 67.3 is a one-line dead-Δ_2 lemma.
- **R.** 66.1, 66A and 66B are refereed and stand.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (distinct nodes; L-α) | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4 (b_1 ≠ 0) | empty; T = Z is the only pattern | 44A, 44B; **67B** |
| L-W4, z = 5, b_1 ≠ 0, T = Z | empty: proof + exact computation | 45–50; AY |
| L-W4, z = 5, b_1 ≠ 0, (\|T\|, \|Z_0\|) = (4,1) | question Q: open unless 45A/45B cover it (not visible to me) | — |
| **L-W4, \|Z′\| = 6** (z = 6, b_1 ≠ 0; z = 7, b_1 = 0) | **empty for \|T\| = 6, 5, 4, 3** | 48B, 52.1, AZ, BD, 60A; 57A, BI, 64A–65C; 66A; **67A** |
| L-W4, b_1 = 0, z = 5 (T = Z′), z = 6 (\|T\| = 5 or 4) | open | 60B, 67B |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest open, now with 5 ∈ T or 6 ∈ T | 20B, 67B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** Lemma 66.1; Theorem 66A (Steps 1, 2, Cases A and B); Proposition 66B (a) to (d).
- **[PROOF]** Theorem 67A. It holds for any explicit tableau without identical rows and needs neither a stage count nor D(1).
- **[PROOF, given 13A, 14.1, Fang's Lemma 6]** Corollary 67B. For |T| = 3 it needs only 13A, Lemma 6 and "m = 2 ⇒ |T| ≥ 4" (sessions 21–22, cited).
- **[PROOF]** Lemma 67.2 (two-functional fold with eigen relation). Its constants agree with those certified by BI and BJ.
- **[PROOF]** Lemma 67.3 (dead Δ_2).
- **[SKETCH]** Cross-check: in the |T| = 3 pattern "two new nodes and a copy of stage 11", the frame of 67.2 holds, so 67.2 empties it independently of 67A.

**Where 12 stages is used.** Only through dim D_4 = 3 (13A), which gives D_4 = τ∘P_2(c). The known 13-stage sets have dim D_4 = 4, so Aτ and A(c∘τ) need not vanish off T there, and 67A does not apply.

**Resting on.** 13A (hand proof, re-proved in session 17); 14.1 (low-stage rank lemma, cited, used only for |T| ≥ 4 in 67B); Fang's Lemma 6 with Butcher's bound (no identical rows, zero rows included).

**"New".** Theorem 67A is not in the sources named in the brief.

**Agenda.**
- R: settled through 66B. 67A and 67.2 are unread.
- A, B, C, D, D2: settled.
- E: in progress. Open:
  - L-W4 with b_1 = 0, z = 5, 6;
  - question Q, pattern (4,1) at z = 5, b_1 ≠ 0;
  - L-α3Z; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about 15 sessions after this one).
- 68: L-W4 with b_1 = 0 (z = 5, 6), and pattern (4,1).
- 69–72: L-α3Z.
- 73–74: L-L2, L-K, L-M1m3.
- 75–77: F.
- 78: H.
- 79: G.
- 80–82: buffer and final G.

**Where session 68 should start.**
1. Referee 67A (five lines) and 67.2.
2. Pattern (4,1): |Z′| = 5, T = {2,3,4,r}, Z_0 = {e}. It occurs for z = 5 with b_1 ≠ 0 and for z = 6 with b_1 = 0.
   - By 67B, r ∈ {5, 6} for m ≥ 3; for m = 2, T = {2,3,4,5}.
   - dim 𝒩 = 3 and Ann_T(D_4) ⊕ ℝ^{e} has dimension 2. So 𝒩 contains a nonzero row on the weighted stages ≤ 11 that kills P_4.
   - Split by the node sums of Δ_2, as in 66A Step 1.
   - Then try 66.1 (one functional) and 67.2 (two functionals).
3. L-W4 with b_1 = 0 and T = Z′, for z = 5 and 6: transfer 43–50 as sketched in 60B, re-proving what is not visible.
4. Try the low-row method first in each case. Write the lowest two off-T rows with stage order 4 and with Aτ = A(c∘τ) = 0 off T. It costs a few lines and closed |T| = 3 outright.

```json
{"session": 67, "item": "R+E",
 "verdict": "Leaf L-W4 with three tau-stages (T = supp tau = {2,3,4}) is empty in every pattern, so L-W4 with six zero weights besides stage 1 (z = 6 with b_1 != 0, z = 7 with b_1 = 0) is empty for c_12 = 1: Theorem 67A, hand proof from rows 5 and 6 alone. With dim D_4 = 3 and tau on three nodes, D_4 = tau*P_2(c) lives on T, so stages 5 and 6 have stage order 4 and A tau = A(c tau) = 0 there; rows 5 and 6 then meet columns 2,3,4 through one vector chi, and the three moment equations read a_65 delta_x + rho I^x = I^y on t*P_2 (x = c_5, y = c_6), whose determinant is -x^4 y^2 (y-x)^2/24; so c_6 = c_5 and row 6 = row 5, or c_6 = 0 and row 6 = row 1, against Fang's Lemma 6. General form (67B): for c_12 = 1 and m >= 3, stage 5 or 6 lies in supp tau. Session 66's question Q: the patterns with |T| = 3 at z = 4, 5 do not exist; (|T|,|Z_0|) = (4,1) at z = 5 stays a question. Tools proved: Lemma 67.2 (two-functional fold with eigen relation, the abstract form of 57A/64A: three top classes, determinant W^2 Y V^2 (Y-W)(W-V)(Y-V)^2/(4(2Y-3W)), zero-weight third class forces V = Y) and a dead-Delta_2 lemma. Session 66 (66.1, 66A, 66B) refereed, stands; 66B superseded. Nothing run; Script BR checks the algebra.",
 "status": {"R": "settled through 66B; 67A, 67.2 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; Script BN pending)", "E": "in progress: L-W4 with |Z'| = 6 empty (|T| = 3..6). Open: L-W4 with b_1 = 0, z = 5, 6; question Q reduced to (|T|,|Z_0|) = (4,1) at z = 5, b_1 != 0; L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-W4 with b_1 = 0 (z = 5, 6) and the pattern (|T|,|Z_0|) = (4,1); low rows first, then 66.1 and 67.2",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 66.1 [CHECKED].**
- Summing (G1) over a class K and using (H1), (H2) gives F_K = ĝ_KΨ.
- The top weighted class gives F = −b_aI_{c_a}, so Ψ ∝ I_{c_a} ≠ 0.
- The next gives b_aâ_{ab}δ_{c_a} − b_bI_{c_b} ∈ ℝI_{c_a}, against (I4).
- If ĝ = 0, the first step is already a contradiction.

**Theorem 66A [CHECKED].**
- *Step 1.* Δ_2(11) = b_11X²/2, recomputed from D(1). At most seven node values against seven moments gives zero node sums.
- *Step 2.* The coordinates of c∘ρ_V in the basis (ε, ν′) give ρ(e′)(c − c_{e′})∘ν′ = 0.
- *Case B.* ν′ is a multiple of 1/Π_6′; this also holds for c_{e′} = 1.
  - (Sep): k ∈ ℝε and k_11 = 0 give k = 0.
  - m = 3: I recomputed a_{11,10} = b_10(1 − c_10)²/(2b_11X) and a_{11,e} = X/2.
- *Case A.* N_5 ⊂ 𝒩 from six node values against six moments. The count dim(U ∩ V_pd) ≥ 1 gives a fold map of rank ≤ 1.

**Proposition 66B [CHECKED].** Items (a) to (d) stand. In (d), U ⊂ V_pd follows at once from "ρ kills c⁵". The whole proposition is superseded by 67A: the sub-leaf it frames is empty.

**Remark.** Session 66 proposed writing rows 5 and 6 with stage order 4, and took from row 5 the relation 9S_2² = 8S_1S_3. Row 6 gives more: it closes the sub-leaf (3.1).

No error found.

## 3. Work

### 3.1 Theorem 67A (rows 5 and 6) [PROOF]

Notation: τ = Ac − c²/2, d_3 = Ac² − c³/3, d_4 = Ac³ − c⁴/4. On the space tP_2 = {tp : deg p ≤ 2} put δ_x(φ) = φ(x) and I^x(φ) = ∫_0^x φ.

**Statement.** No explicit Runge-Kutta tableau without identical rows (stage 1 is the zero row) satisfies both:
- (i) τ_2τ_3τ_4 ≠ 0 and c_2, c_3, c_4 are pairwise distinct;
- (ii) τ, d_3, d_4, Aτ and A(c∘τ) vanish at stages 5 and 6.

**Proof.**
- *Rank one.* (Aτ)_5 = (A(c∘τ))_5 = 0 says that (a_5jτ_j)_{j=2,3,4} annihilates 1 and c on three distinct nodes. So a_5j = g_5χ_j with χ_j = 1/(τ_jΠ′(c_j)) and Π = ∏_{j=2}^4(t − c_j). Since τ_5 = 0, the same holds at stage 6: a_6j = g_6χ_j for j = 2, 3, 4.
- *Moments.* Put S_k = Σ_{j=2}^4 χ_jc_j^k, x = c_5, y = c_6. The conditions τ = d_3 = d_4 = 0 at stages 5 and 6 read, for k = 1, 2, 3:
  - g_5S_k = x^{k+1}/(k+1);
  - g_6S_k + a_65x^k = y^{k+1}/(k+1).
- *(S_1, S_2, S_3) ≠ 0.* Otherwise (χ_jc_j) kills P_2 on three distinct nodes, so every c_j = 0.
- *x ≠ 0.* If x = 0 then g_5 = 0 and a_51 = c_5 = 0, so row 5 is the zero row, identical to row 1.
- So g_5 ≠ 0. With ρ = g_6/g_5 the equations for row 6 say **a_65δ_x + ρI^x = I^y on tP_2**.
- *Kernel cubic.* φ = t(t − x)(t − x/2) has δ_x(φ) = 0 and I^x(φ) = 0, and I^y(φ) = y²(y − x)²/4. Hence y = 0 or y = x.
- *y = x.* δ_x and I^x are independent on tP_2 (on t(t − x): 0 and −x³/6). So a_65 = 0 and ρ = 1. Then a_61 = c_6 − g_6S_0 = a_51, and row 6 equals row 5.
- *y = 0.* a_65 = ρ = 0 and a_61 = 0, so row 6 equals row 1. ∎

Equivalently, det(δ_x, I^x, I^y) on (t, t², t³) is −x⁴y²(y − x)²/24. This is Lemma 56.1 mirrored at the left end.

### 3.2 Corollary 67B and its consequences [PROOF, given 13A, 14.1, Lemma 6]

**Statement.** Let a 12-stage method of order 9 have c_12 = 1 and m ≥ 3, where m is the number of node values on T = supp τ. Then stage 5 or stage 6 lies in T. In particular |T| ≥ 4.

**Proof.** Normalize to D(1) by 59A; T, D_j and rows 1 to 11 do not change.
- dim D_4 = 3 (13A), and τ, c∘τ, c²∘τ ∈ D_4 are independent for m ≥ 3. So D_4 = τ∘P_2(c), which vanishes off T.
- d_3, d_4, Aτ and A(c∘τ) lie in D_4. So they vanish at every stage off T, and τ does too.
- By 14.1, D_4 has rank 3 on the stages 2, 3, 4. For τ∘P_2(c) that means (i).
- If 5, 6 ∉ T, then (ii) holds, and 67A gives a contradiction with Lemma 6. ∎

**The case |T| = 3 without 14.1.** Here m = 3, because m = 2 needs |T| ≥ 4 and m = 1 is another leaf. So the three T-nodes are distinct.
- 2 ∈ T, since τ_2 = −c_2²/2 ≠ 0.
- 3 ∈ T. Otherwise (Aτ)_3 = a_32τ_2 = 0 gives a_32 = 0, then τ_3 = −c_3²/2 = 0, and row 3 is zero.
- 4 ∈ T. Otherwise (Aτ)_4 = (A(c∘τ))_4 = 0 with c_2 ≠ c_3 gives a_42 = a_43 = 0, then c_4 = 0, and row 4 is zero.
- So T = {2,3,4}, (i) and (ii) hold, and 67A applies.

**Consequences.**
1. **L-W4 with |T| = 3 is empty**, for every number and position of zero-weight stages off T and for any b_1. With 66A, 64A–65C, 57A + BI, 60A and 48B/52.1, L-W4 with |Z′| = 6 is empty.
2. **Question Q.**
   - z = 4, b_1 ≠ 0: the pattern (3,1) does not exist, so T = Z, which sessions 43–44 treat.
   - z = 5, b_1 ≠ 0: (3,2) does not exist. (4,1) remains.
3. **L-W4 with b_1 = 0.**
   - z = 5: T = Z′.
   - z = 6: |T| = 5, or |T| = 4 with one zero-weight stage off T.
4. **Every leaf with m ≥ 3** (L-M1m3 included): T ∩ {5, 6} ≠ ∅. For |T| = 4 this gives T = {2,3,4,r} with r ∈ {5, 6}.

### 3.3 Lemma 67.2 (two-functional fold with eigen relation) [PROOF]

This is the top-column argument of 57A(a)–(d) and 64A, which I cannot see, re-derived in a form free of the leaf. Theorem 67A does not use it. It is recorded for pattern (4,1) and for b_1 = 0.

**Setting.** As in 66.1: 12 stages, order 9, D(1).
- 𝒞 is a partition of the stages 1..11 into equal-node classes, each with at most one weighted stage.
- β_K is the weight of the class (0 if it has none); μ_L = min L; â_{LK} = Σ_{i∈K} a_{μ_L,i}.
- F_K = Σ_L β_Lâ_{LK}δ_{c_L} − β_KI_{c_K} on 𝒬, and ℓ is the coefficient of t³.
- K_1, K_2, K_3 are the classes with the three largest minima, in decreasing order, at nodes 1 − W, 1 − Y, 1 − V.

**Hypotheses.**
- (T1) W, Y, V are pairwise distinct, and weighted classes have node ≠ 1.
- (T2) F_K = ϑ̂_K(Ψ_0 + c_Kϑ_0ℓ) for every class K, with ϑ̂ nonzero at K_1, K_2, K_3.
- (T3) Σ_{μ_L > μ_K} ϑ̂_Lâ_{LK} = α(c_K − c_{K_1})ϑ̂_K for K = K_2, K_3.

**Statement.** No such method exists.

**Proof.** Use the basis (1 − t)^j of 𝒬, so δ at node 1 − w is (w, w², w³), I is (w²/2, w³/3, w⁴/4) and ℓ = (0, 0, −1).

- *K_1 is weighted.* If β_1 = 0, then F_{K_1} = 0 gives Ψ_0 = −c_{K_1}ϑ_0ℓ, so every F_K ∈ ℝℓ. The top weighted class has F = −βI ∉ ℝℓ.
- *K_2 is weighted.* On quadratics ℓ = 0, so F_{K_2} = qF_{K_1} with q = ϑ̂_2/ϑ̂_1 ≠ 0. If β_2 = 0 this reads â_{12}δ_W = −qI_W on quadratics, which forces q = 0.
- *Constants.* Put b_2 = β_2/β_1. The two quadratic components give
  - q = b_2Y²(3W − 2Y)/W³,
  - â_{12} = b_2Y²(Y − W)/W².
  
  (T3) at K_2 gives α = W/(2Y − 3W). The cubic component gives ϑ̃ := ϑ̂_1ϑ_0/β_1 = (Y − W)W³/(4(2Y − 3W)).
- *K_3.* Put r = ϑ̂_3/ϑ̂_1 ≠ 0, b_3 = β_3/β_1, A_13 = â_{13}, A_23 = b_2â_{23}, s = 3W − 2Y. Then (T2) and (T3) at K_3 are four homogeneous linear equations in (A_13, A_23, b_3, r). Eliminating A_13 and A_23 leaves
  - (3′) −b_3V²[3V² − 4V(W+Y) + 6WY] + rW³[s(2Y − W) + 3(W − V)(W − Y)]/s = 0,
  - (4′) b_3V²[3WY + V(W − 2Y)] + rW³[3W(W − V) − (W + Y)s]/s = 0.
- *K_3 weighted.* The determinant of (3′), (4′) is 9W⁴V²(V − W)(V − Y)²/s. The full 4×4 determinant is W²YV²(Y − W)(W − V)(Y − V)²/(4(2Y − 3W)); by hand it is −9 at (W, Y, V) = (1, 2, 3). It is nonzero, so r = 0, a contradiction.
- *K_3 zero-weight.* (4′) gives W − V = s(W + Y)/(3W). Then (3′) gives Y(Y − 2W) = 0, so Y = 2W and V = Y(2Y − W)/(3W) = Y, against (T1). ∎

These constants are those of 57A (q, p, α, ϑ̃, 9W(W − V)(Y − V)², Y = 2W, v* = w_2), which BI and BJ certified.

### 3.4 Lemma 67.3 and a cross-check

**Lemma 67.3 (dead Δ_2) [PROOF].** Under D(1) with 12 stages and order 9, Δ_2(10) = −b_11(1 − c_11)a_{11,10} + b_10(1 − c_10)²/2.
- If Δ_2A = 0, column 10 gives Δ_2(11)a_{11,10} = 0, so a_{11,10} = 0.
- Then b_10 ≠ 0; otherwise a_{12,10} = 0 as well, and stage 10 is unused.
- So Δ_2(10) = b_10(1 − c_10)²/2.

In particular a dead Δ_2 cannot vanish at a weighted stage 10 with c_10 ≠ 1. This voids the exception of 66B(d).

**Cross-check [SKETCH].** Take T = {2,3,4}, a copy e of stage 11, and two further zero-weight stages at two new distinct nodes. Then:
- 𝒩 = span(ε, ϑ, c∘ϑ) with ε = e_e − e_11 and ϑ = 1/Π_7′ on the seven other stages of {1, 5, …, 11};
- Δ_2 = −βε, and k = a_11 − a_e = y(ϑ + ϑ_11ε) with y ≠ 0;
- kA = α(c − c_{K_1})∘k, from columns 11 and 10;
- Δ_φ has no c∘ϑ-part for quadratic φ.

Folding {e, 11} gives (T1)–(T3) with ϑ̂ = ϑ, so 67.2 empties this pattern too. The two routes agree.

## 4. Computations to run

**Script BR (session 67).**

*Purpose.*
- Part A checks the algebra of Theorem 67A: the elimination, the determinant, the kernel cubic.
- Part B tests the theorem's linear algebra on exact random data. It builds T-data for which row 5 exists, then shows that row 6 (five equations, four entries, node y symbolic) is solvable only for y ∈ {0, c_5}, and that the solution is then row 5 or zero.
- Part C checks the constants and determinants of Lemma 67.2.

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.* A FAIL in A or B reopens Theorem 67A, and with it the sub-leaf |T| = 3 and the answers to question Q. A FAIL in C reopens Lemma 67.2 only.

The script does not test the inputs 13A and 14.1, nor Lemma 6.

*Expected time.* Under 20 seconds.

```python
import random
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

# ---------------- Part A: rows 5 and 6 (Theorem 67A) ----------------
x, y, a, rho, t = sp.symbols('x y a rho t')
E = [a*x**k + rho*x**(k+1)/(k+1) - y**(k+1)/(k+1) for k in (1, 2, 3)]
s = sp.solve(E[:2], [a, rho], dict=True)[0]
out("A1: a_65 = y^2 (y-x)/x^2", zero(s[a] - y**2*(y - x)/x**2))
out("A2: g_6/g_5 = y^2 (3x-2y)/x^3", zero(s[rho] - y**2*(3*x - 2*y)/x**3))
r3 = sp.factor(sp.simplify(E[2].subs(s)))
print("  k = 3 residual:", r3, flush=True)
out("A3: k = 3 residual = -y^2 (y-x)^2/4", zero(r3 + y**2*(y - x)**2/4))
M = sp.Matrix([[x**k, x**(k+1)/(k+1), y**(k+1)/(k+1)] for k in (1, 2, 3)])
d = sp.factor(M.det())
print("  det(delta_x, I^x, I^y) on t*P_2 =", d, flush=True)
out("A4: det = -x^4 y^2 (y-x)^2/24", zero(d + x**4*y**2*(y - x)**2/24))
phi = t*(t - x)*(t - x/2)
out("A5: kernel cubic: I^x = 0 and I^y = y^2 (y-x)^2/4",
    zero(sp.integrate(phi, (t, 0, x))) and zero(sp.integrate(phi, (t, 0, y)) - y**2*(y - x)**2/4))
out("A6: delta_x, I^x independent on t*P_2 (minor -x^4/6)",
    zero(M[0, 0]*M[1, 1] - M[1, 0]*M[0, 1] + x**4/6))

# ---------------- Part B: exact random instances ----------------
def instance(seed):
    random.seed(seed)
    def rnd():
        while True:
            v = R(random.randint(-9, 9), random.randint(1, 7))
            if v != 0:
                return v
    while True:
        c = [rnd(), rnd(), rnd()]
        if len(set(c)) < 3:
            continue
        x0, g5 = rnd(), rnd()
        Vm = sp.Matrix(3, 3, lambda k, j: c[j]**(k + 1))
        rhs = sp.Matrix([x0**(k + 2)/((k + 2)*g5) for k in range(3)])
        chi = list(Vm.LUsolve(rhs))
        if all(v != 0 for v in chi):
            break
    Pp = [sp.prod([c[j] - c[l] for l in range(3) if l != j]) for j in range(3)]
    tau = [1/(chi[j]*Pp[j]) for j in range(3)]
    a5 = [g5*v for v in chi]
    ok = sum(a5[j]*tau[j] for j in range(3)) == 0
    ok = ok and sum(a5[j]*c[j]*tau[j] for j in range(3)) == 0
    ok = ok and all(sum(a5[j]*c[j]**k for j in range(3)) == x0**(k + 1)/R(k + 1) for k in (1, 2, 3))
    yy = sp.symbols('yy')
    rows = [[tau[0], tau[1], tau[2], 0, 0],
            [c[0]*tau[0], c[1]*tau[1], c[2]*tau[2], 0, 0]]
    for k in (1, 2, 3):
        rows.append([c[0]**k, c[1]**k, c[2]**k, x0**k, yy**(k + 1)/R(k + 1)])
    Aug = sp.Matrix(rows)
    det = sp.Poly(sp.expand(Aug.det()), yy)
    if det.is_zero:
        return False
    target = sp.Poly(sp.expand(det.LC()*yy**2*(yy - x0)**2), yy)
    ok = ok and det == target
    ok = ok and Aug[:, :4].rank() == 4
    u = sp.symbols('u0:4')
    for yv in (x0, R(0)):
        eqs = [sum(Aug[i, j]*u[j] for j in range(4)) - Aug[i, 4].subs(yy, yv) for i in range(5)]
        sol = sp.solve(eqs, u, dict=True)
        if len(sol) != 1 or any(v not in sol[0] for v in u):
            return False
        got = [sol[0][v] for v in u]
        want = (a5 + [R(0)]) if yv == x0 else [R(0)]*4
        ok = ok and all(sp.simplify(got[j] - want[j]) == 0 for j in range(4))
    return ok
out("B: row 6 solvable only for c_6 in {0, c_5}; then row 6 = row 5 or the zero row (seeds 1..4)",
    all(instance(sd) for sd in (1, 2, 3, 4)))

# ---------------- Part C: Lemma 67.2 ----------------
W, Y, V, b2, a12, q = sp.symbols('W Y V b2 a12 q')
s2 = sp.solve([a12*W - b2*Y**2/2 + q*W**2/2,
               a12*W**2 - b2*Y**3/3 + q*W**3/3], [a12, q], dict=True)[0]
out("C1: q = b2 Y^2 (3W-2Y)/W^3", zero(s2[q] - b2*Y**2*(3*W - 2*Y)/W**3))
out("C2: a12 = b2 Y^2 (Y-W)/W^2", zero(s2[a12] - b2*Y**2*(Y - W)/W**2))
al = sp.simplify(s2[a12]/((W - Y)*s2[q]))
out("C3: alpha = W/(2Y-3W)", zero(al - W/(2*Y - 3*W)))
th = sp.simplify((s2[a12]*W**3 - b2*Y**4/4 + s2[q]*W**4/4)/(s2[q]*(Y - W)))
out("C4: theta~ = (Y-W) W^3/(4(2Y-3W))", zero(th - (Y - W)*W**3/(4*(2*Y - 3*W))))
qt = sp.simplify(s2[q]/b2)
M4 = sp.Matrix([[W, Y, -V**2/2, W**2/2],
                [W**2, Y**2, -V**3/3, W**3/3],
                [W**3, Y**3, -V**4/4, W**4/4 + (W - V)*th],
                [1, qt, 0, -al*(W - V)]])
d4 = sp.factor(sp.simplify(M4.det()))
print("  det (K_3 weighted) =", d4, flush=True)
out("C5: det = W^2 Y V^2 (Y-W)(W-V)(Y-V)^2/(4(2Y-3W))",
    zero(d4 - W**2*Y*V**2*(Y - W)*(W - V)*(Y - V)**2/(4*(2*Y - 3*W))))
out("C5': det = -9 at (W,Y,V) = (1,2,3)", d4.subs({W: 1, Y: 2, V: 3}) == -9)
M3 = M4[:, [0, 1, 3]]
m124 = sp.simplify(M3[[0, 1, 3], :].det())
m123 = sp.simplify(M3[[0, 1, 2], :].det())
Vs = sp.solve(sp.numer(sp.together(m124)), V)
Vstar = Y*(2*Y - W)/(3*W)
out("C6: K_3 zero-weight: eigen relation gives V = Y(2Y-W)/(3W)",
    len(Vs) == 1 and zero(Vs[0] - Vstar))
res = sp.factor(sp.simplify(m123.subs(V, Vstar)))
print("  minor(1,2,3) at V*:", res, flush=True)
out("C7: minor = W^3 Y^2 (Y-W)(2W-Y)/12, so Y = 2W",
    zero(res - W**3*Y**2*(Y - W)*(2*W - Y)/12))
out("C8: at Y = 2W, V* = Y", zero(Vstar.subs(Y, 2*W) - 2*W))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 68, 2026-12-11 14:45, 16 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BR were not given to me.

- **E, leaf L-W4 with four τ-stages: one proof for every zero-weight pattern (Theorem 68A).** The frame 𝒩 = R ⊕ ℝρ_θ, with R the rows on the seven off-T stages that kill quartics, does not depend on which off-T stages are weighted. So one argument covers every pattern at once.
- **Newly empty, for m ∈ {2, 4}** (m = number of node values on T = supp τ):
  - z = 5, b_1 ≠ 0, (|T|, |Z_0|) = (4,1), which was session 66's question Q;
  - b_1 = 0, z = 5 (T = Z′);
  - b_1 = 0, z = 6, (|T|, |Z_0|) = (4,1).
- **Re-proved by the same argument:** the main case of z = 4 (44A) and the (Sep) case of |Z′| = 6 with |T| = 4 (56B, 66A).
- **m = 3** (a T-pair with equal node and equal τ) is empty except one residual, **(X4)**: Δ_2 restricted off T is a zero-sum row on a single node group, and Δ_2A is a multiple of the T-pair difference.
- **R.** 67A, 67B and 67.3 are re-derived and stand. In 67.2 I re-derived the top constants by hand; its two eliminations (3′), (4′) and the determinants I did not redo.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (distinct nodes; L-α) | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4 (b_1 ≠ 0) | empty | 44A, 44B, 67B; main case again by **68A** |
| L-W4, z = 5, b_1 ≠ 0, T = Z | empty: proof + exact computation | 45–50; AY |
| **L-W4, z = 5, b_1 ≠ 0, (4,1)** | **empty for m = 2, 4; m = 3: residual (X4)** | **68A** |
| L-W4, \|Z′\| = 6 (z = 6, b_1 ≠ 0; z = 7, b_1 = 0) | empty for \|T\| = 6, 5, 4, 3 | 48B–67A |
| **L-W4, b_1 = 0, z = 5 (T = Z′)** | **empty for m = 2, 4; m = 3: (X4)** | **68A** |
| **L-W4, b_1 = 0, z = 6, (4,1)** | **empty for m = 2, 4; m = 3: (X4)** | **68A** |
| L-W4, b_1 = 0, z = 6, \|T\| = 5 (T = Z′) | open | 60B (sketch) |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest open | 20B, 67B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** Theorem 67A, Corollary 67B, Lemma 67.3; the constants q, â_12, α, ϑ̃ of Lemma 67.2.
- **[PROOF, given 13A and the structure of D_4]** Lemma 68.1 (frame). At least five node values on U; R ⊂ 𝒩; dim R = 2; 𝒩 = R ⊕ ℝρ_θ. If U has exactly five node values, R is the space of zero-node-sum rows and no off-T stage below 12 has node 1.
- **[PROOF]** Lemma 68.2 (one-functional fold on the node classes of U).
- **[PROOF, given 68.1, Lemma 56.1, Fang's Lemma 6, Butcher's bound]** Theorem 68A (i): |T| = 4 with T ⊂ Z and ℝ^T ⊂ D_5 is empty. This is m = 4 and m = 2.
- **[PROOF, same inputs]** Theorem 68A (ii): m = 3 is empty outside (X4).
- 68A uses neither 42B nor 67B nor any property of the Radau quartic.

**Where 12 stages is used.** Through dim 𝒩 = 3 (13A), which makes R of codimension one in 𝒩, and through |U| = 7. At 13 stages dim 𝒩 = 4 and the fold has dimension at least 2.

**Resting on.** 13A; D_4 = τ∘P_2(c) for m ≥ 3; D_4 = span(τ_a, τ_b, τ²) on T with two τ-values per node for m = 2 (sessions 21–22, cited, not visible to me); Lemma 56.1 (Script BH confirmed its determinant); Fang's Lemma 6; Butcher's bound.

**"New".** Theorem 68A in this pattern-free form is not in the sources named in the brief.

**Agenda.**
- R: settled through 67.3. 68.1, 68.2 and 68A are unread.
- A, B, C, D, D2: settled.
- E: in progress. Open:
  - L-W4: (X4) (m = 3, |T| = 4, three patterns); b_1 = 0, z = 6, |T| = 5;
  - L-α3Z; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about 14 sessions after this one).
- 69: (X4); then the frame for |T| = 5 with b_1 = 0.
- 70: b_1 = 0, z = 6, |T| = 5.
- 71–73: L-α3Z.
- 74–75: L-L2, L-K, L-M1m3.
- 76–77: F. 78: H. 79: G. 80–82: buffer and final G.

**Where session 69 should start.**
1. Referee 68.1, 68.2 and 68A. The points to test: the count of node values on U in 68.1, and the dead case (b-ii) of 68A.
2. (X4), with T = {2,3,4,r}, r ∈ {5,6} (67B), T-pair t_1 < t_2 = r, ε_T = e_{t_1} − e_{t_2}, h = a_{t_2} − a_{t_1}:
   - Δ_2 = δ + sε_T with δ a zero-sum row on one node group G ⊂ U, and Σ_{i∈G} δ(i)a_i = s·h + λ′ε_T.
   - This relation is supported on columns ≤ 6. So for columns j ≥ 7 the δ-weighted rows of G cancel exactly.
   - If G is a triple, U has five node values, stages 10 and 11 lie in G as in (b-ii), and Lemma 68.2 should apply with g = h.
   - If G is a pair {g_2, 11}, the two rows differ only in the columns ≤ 6. First settle whether c_11 = 1 or c_10 = 1 can occur; then use 65A and 66A as models.
3. |T| = 5 with b_1 = 0: the same frame gives dim R = 1 on the six off-T stages and a two-dimensional T-part. Try to transfer 46–50 in that form.

```json
{"session": 68, "item": "R+E",
 "verdict": "Leaf L-W4 with four tau-stages (T = supp tau, all of zero weight): one hand proof for every zero-weight pattern off T (Theorem 68A). Frame (Lemma 68.1): with U the seven off-T stages below 12, the rows on U killing quartics form a 2-dim space R, U has at least five node values, and N_4^0 = R + R*rho_theta, whatever the weights on U. If R^T lies in D_5 (m = 4, or m = 2), Delta_2 lies in R, so it sits on at most two node values with zero node sums; either R lies in N_5 and is C-invariant (then U has five node values, same-node rows differ by elements of N_4^0, and the one-functional fold contradicts the independence of delta_w, I_w, I_y at the two top heavy classes), or Delta_2 is dead on a triple {g,10,11}, where b_11 a_11 + b_10 a_10 = (b_10+b_11) a_g gives the same fold directly. Newly empty for m = 2 and m = 4: z = 5 with b_1 != 0 and one zero-weight stage off T (question Q); b_1 = 0 with z = 5; b_1 = 0 with z = 6 and |T| = 4. For m = 3 (a T-pair with equal node and tau) the same proof leaves one residual (X4): Delta_2 off T a zero-sum row on one node group and Delta_2 A a multiple of the T-pair difference. Re-proves the main case of z = 4 and the (Sep) case of 56B/66A. Session 67 (67A, 67B, 67.3, constants of 67.2) refereed, stands. Open in L-W4: (X4); b_1 = 0, z = 6, |T| = 5. Nothing run; Script BS checks the algebra.",
 "status": {"R": "settled through 67.3; 68.1, 68.2, 68A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; Script BN pending)", "E": "in progress: L-W4 with |T| = 4 empty for m = 2, 4 in every pattern (68A); open: (X4) (m = 3, |T| = 4), L-W4 with b_1 = 0, z = 6, |T| = 5; L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: residual (X4) (m = 3, |T| = 4), then L-W4 with b_1 = 0, z = 6, |T| = 5 in the weight-free frame",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 67A [CHECKED].**
- Rank one: (a_5jτ_j)_{j=2,3,4} kills 1 and c on three distinct nodes, so a_5j = g_5χ_j. The same holds at stage 6 because τ_5 = 0.
- The kernel cubic φ = t(t − x)(t − x/2) has ∫_0^x φ = x⁴(1/4 − 1/2 + 1/4) = 0 and ∫_0^y φ = y²(y − x)²/4.
- For y = x: on t(t − x), δ_x = 0 and I^x = −x³/6, so ρ = 1 and a_65 = 0, and row 6 equals row 5.
- For y = 0: row 6 is the zero row.

**Caution for later use.** The step "(S_1, S_2, S_3) ≠ 0" needs exactly three T-nodes. With four distinct T-nodes, χ_jc_j ∝ 1/Π_T′(c_j) kills P_2. That is the case τ = −(c_2/2)·c on T, and it would have to be treated separately. 67A as stated is not affected.

**Corollary 67B [CHECKED].** The vectors d_3, d_4, Aτ, A(c∘τ) have degree ≤ 4 and zero interpretation, so they lie in D_4 = τ∘P_2(c) and vanish off T.

**Lemma 67.3 [CHECKED].** With D(1), Δ_2(10) = b_10(1 − c_10)²/2 − b_11(1 − c_11)a_{11,10}. I use this formula in 3.3.

**Lemma 67.2 [CHECKED in part].**
- From the two quadratic components I get q = b_2Y²(3W − 2Y)/W³ and â_12 = b_2Y²(Y − W)/W².
- (T3) gives α = W/(2Y − 3W).
- The cubic component gives â_12W³ − b_2Y⁴/4 + qW⁴/4 = −b_2Y²(Y − W)²/4, hence ϑ̃ = (Y − W)W³/(4(2Y − 3W)).
- I did not redo (3′), (4′) or the two determinants. They agree with the constants Script BJ confirmed.

No error found.

## 3. Work

### 3.1 Setting and Lemma 68.1 (frame)

**Setting (H).** 12 stages, order 9, c_12 = 1, normalized to D(1) by 59A. T = supp τ with |T| = 4 and T ⊂ Z (leaf L-W4). D_4 ⊂ ℝ^T and dim D_4 = 3.

- U = {1, …, 11} ∖ T, seven stages; ν = number of node values on U.
- R = rows supported on U that kill P_4(c).
- 𝒩 = rows of N_4 vanishing at stage 12 (dim 3, by 13A).
- θ spans Ann_T(D_4), which is one-dimensional.
- A node class of U is *heavy* if its weight sum β_K = Σ_{i∈K} b_i is nonzero.
- 𝒬 = cubics vanishing at 1; for φ ∈ 𝒬, Δ_φ(i) = Σ_t b_tφ(c_t)a_ti − b_iI_{c_i}(φ) ∈ 𝒩, with I_y(φ) = ∫_y^1 φ.

**The three cases of D_4 (cited: 13A, sessions 21–22).**
- m = 4: D_4 = τ∘P_2(c), and τ∘P_3(c) = ℝ^T ⊂ D_5.
- m = 2: T = {2,3,4,5}, two nodes a ≠ b with two different nonzero τ-values each, and D_4 = span(τ_a, τ_b, τ²). Then τ²∘c ∈ D_5 gives τ_a², τ_b² ∈ D_5, so ℝ^T ⊂ D_5.
- m = 3: τ = Q(c) on T, so one pair t_1 < t_2 in T has equal node and equal τ. Then θ = ε_T := e_{t_1} − e_{t_2}, and ε_T ∈ 𝒩.

**Facts used [PROOF].**
- (Q1) A rule exact on P_8 has at least five node values with nonzero node weight. If it has exactly five, they do not include both 0 and 1. Otherwise the node polynomial t(t − 1)q with q cubic is orthogonal to P_3, so ∫t(1 − t)q² = 0.
- (Q2) b_11 ≠ 0. A stage with zero weight that no later stage uses is impossible (Butcher's bound).
- (Q3) Let k_J be the top weighted stage with node ≠ 1. It exists by (Q1). Every stage j > k_J has b_j(1 − c_j) = 0, so D(1) gives Δ_2(k_J) = b_{k_J}(1 − c_{k_J})²/2 ≠ 0 and Δ_2(i) = 0 for i > k_J.

**Lemma 68.1 [PROOF, given (H)].**
- (a) ν ≥ 5.
- (b) R ⊂ 𝒩, R = {ρ ∈ 𝒩 : ρ|_T = 0}, dim R = 2, and 𝒩 = R ⊕ ℝρ_θ with ρ_θ|_T = θ. For m = 3 one may take ρ_θ = ε_T.
- (c) If ν = 5, then R is the space of zero-node-sum rows on U, no stage of U has node 1, and U has at least four heavy classes.

*Proof.*
- (a) All weights sit on U ∪ {12}. If ν ≤ 4, at most five node values carry weight, and they include 0 and 1. This contradicts (Q1).
- (b) A row on U killing P_4(c) kills D_4 ⊂ ℝ^T, hence E_4 = D_4 + P_4(c), and it vanishes at stage 12. A row of 𝒩 vanishing on T is such a row. By (a), dim R = 7 − 5 = 2. The restriction 𝒩 → ℝ^T has image in ℝθ and kernel R, and dim 𝒩 = 3.
- (c) Node sums that kill P_4 on five distinct nodes vanish. A U-stage at node 1 would leave five node values including 0 and 1. Five heavy node values are needed, and at most one of them is the node 1. ∎

The lemma does not use which stages of U are weighted.

### 3.2 Lemma 68.2 (one-functional fold on U) [PROOF]

**Statement.** Assume (H) and ν = 5. Let μ_L = min L for a node class L of U. Suppose there is one row g such that, modulo R and modulo rows supported on T,
- (F1) Δ_φ ∈ ℝg for every φ ∈ 𝒬;
- (F2) Σ_{t∈L} b_t(a_t − a_{μ_L}) ∈ ℝg for every node class L of U.

Then no such method exists.

**Proof.** Sum over a U-class K. Rows of R and rows on T have zero class sums. Write ĝ(K) = Σ_{i∈K} g_i and â_{LK} = Σ_{i∈K} a_{μ_L,i}; the latter is 0 unless μ_L > μ_K.
- T-stages have zero weight. Stage 12 drops out because φ(1) = 0. So (F1) and (F2) give, for every U-class K,

  G_K := Σ_L β_Lâ_{LK}δ_{c_L} − β_KI_{c_K} = ĝ(K)·Ψ on 𝒬,

  with one functional Ψ independent of K.
- Let K_a and K_b be the heavy classes with the largest and second-largest minimum. They exist by 68.1(c), and their nodes w ≠ y differ from 1.
- G_{K_a} = −β_aI_w ≠ 0, so Ψ = κI_w with κ ≠ 0.
- G_{K_b} = β_aâ_{ab}δ_w − β_bI_y ∈ ℝI_w. By Lemma 56.1, δ_w, I_w, I_y are independent on 𝒬, so β_b = 0, a contradiction. ∎

### 3.3 Theorem 68A

**Statement.** Assume (H).
- (i) If ℝ^T ⊂ D_5 (in particular for m = 4 and m = 2), no such method exists.
- (ii) If m = 3, no such method exists outside the residual **(X4)**: Δ_2|_U is a zero-sum row on a single node group of U, and Δ_2A ∈ ℝε_T.

**Proof of (i) [PROOF, given 68.1, 68.2, 56.1, Lemma 6].**

*Step 1.* N_5 kills ℝ^T, so every row of N_5 vanishes on T.
- Δ_2 ∈ N_6 vanishes on T and at stage 12, so Δ_2 ∈ R. It is nonzero by (Q3).
- c∘Δ_2 ∈ N_5 and c²∘Δ_2 ∈ N_4 also lie in R.
- Since dim R = 2, v(c)∘Δ_2 = 0 for a nonzero quadratic v. So Δ_2 sits on at most two node values. It kills 1 and c, so its node sums vanish.

*Case (a): two node values y_1 ≠ y_2.* Write Δ_2 = δ¹ + δ². Then (y_2 − y_1)δ¹ = y_2Δ_2 − c∘Δ_2 ∈ N_5, and likewise δ². So R = span(δ¹, δ²) ⊂ N_5, and R consists of zero-node-sum rows.

*Case (b): one node value w.* Δ_2A ∈ N_5 vanishes on T and at stage 12, so Δ_2A ∈ R. Also c∘(Δ_2A) ∈ N_4 vanishes on T and at stage 12, so it lies in R.
- If Δ_2A = μΔ_2, the column of the top carrier of Δ_2 gives μ = 0.
- *(b-i) Δ_2A ≠ 0.* Then R = span(Δ_2, Δ_2A) ⊂ N_5 and c∘R ⊂ R.
- *(b-ii) Δ_2A = 0.* Treated in Step 3.

*Step 2: cases (a) and (b-i).*
- R kills P_4 and is C-invariant, so it kills all polynomials. Its rows have zero node sums, so 7 − ν ≥ 2 and ν = 5.
- R is then all zero-node-sum rows on U (68.1(c)), and R ⊂ N_5.
- For same-node stages t, t′ ∈ U, e_t − e_{t′} ∈ N_5. So a_t − a_{t′} kills E_4 and vanishes at stage 12, that is, a_t − a_{t′} ∈ 𝒩 = R ⊕ ℝρ_θ.
- Δ_φ ∈ 𝒩 as well. So (F1) and (F2) hold with g = ρ_θ, and Lemma 68.2 gives the contradiction.

*Step 3: case (b-ii).* Σ_i Δ_2(i)a_i = 0 as a row.
- With exactly two carriers, two rows of A are identical, against Lemma 6. So at least three carriers share the node w in U.
- With ν ≥ 5 and |U| = 7 this means ν = 5, the node group G of w is a triple, all three are carriers, and R is the space of zero-sum rows on G.
- By 68.1(c), c_11 ≠ 1, so k_J = 11 and 11 ∈ G.
- Column 10 of Δ_2A gives a_{11,10} = 0. Then Δ_2(10) = b_10(1 − c_10)²/2.
- If b_10 = 0, D(1) gives a_{12,10} = 0 and stage 10 is unused, against (Q2). So b_10 ≠ 0. Since c_10 ≠ 1, stage 10 is a carrier, and 10 ∈ G.
- Let g be the third member of G. Then Δ_2 ∝ (b_11, b_10, −(b_10 + b_11)) on (11, 10, g), and the row relation reads

  b_11a_11 + b_10a_10 = (b_10 + b_11)a_g, that is, Σ_{t∈G} b_t(a_t − a_g) = 0.

- Every other class of U is a single stage. So (F2) holds exactly, and (F1) holds with g = ρ_θ. Lemma 68.2 gives the contradiction. ∎

**Proof of (ii) [PROOF, same inputs].** Here 𝒩 = R ⊕ ℝε_T. Put π(ρ) = ρ|_U ∈ R, V = N_5 ∩ 𝒩 and h = a_{t_2} − a_{t_1}.
- For ρ ∈ V, c∘ρ ∈ 𝒩, so c∘π(V) ⊂ R.
- π(Δ_2) ≠ 0 by (Q3). It kills P_6 because ε_T kills all polynomials. And π(Δ_2)∘P_2(c) ⊂ R. So π(Δ_2) sits on at most two node values with zero node sums.
- *Two node values:* π(V) contains δ¹ and δ², so π(V) = R consists of zero-node-sum rows and ν = 5.
- *One node value, π(Δ_2A) ∉ ℝπ(Δ_2):* π(V) = R and c∘R ⊂ R, so again ν = 5.
- In both cases, for same-node t, t′ ∈ U there is λ with e_t − e_{t′} + λε_T ∈ N_5. Hence a_t − a_{t′} − λh ∈ 𝒩.
- Modulo R and rows on T, Δ_φ ≡ 0 and the row differences lie in ℝh. Lemma 68.2 with g = h gives the contradiction.
- *One node value, π(Δ_2A) ∈ ℝπ(Δ_2):* the top carrier of Δ_2 is k_J ∈ U by (Q3), so π(Δ_2A) = 0 and Δ_2A ∈ ℝε_T. This is (X4). ∎

### 3.4 What 68A covers [PROOF, given 67B and sessions 21–22]

With T ⊂ Z, |T| = 4 and Z_1 = Z ∖ T (stage 1 included when b_1 = 0):

| Z_1 | Pattern | Before | Now |
|---|---|---|---|
| ∅ | z = 4, b_1 ≠ 0 | empty (44A, 44B) | main case re-proved |
| {e} | z = 5, b_1 ≠ 0 | question Q | empty for m = 2, 4; (X4) |
| {1} | z = 5, b_1 = 0 | open | empty for m = 2, 4; (X4) |
| {1, e} | z = 6, b_1 = 0 | open | empty for m = 2, 4; (X4) |
| {e, e′}, {1, e, e′} | \|Z′\| = 6 | empty (66A) | (Sep) case re-proved |

- For b_1 = 0 and z = 5, 67B and "m = 2 ⇒ |T| ≥ 4" give T = Z′, so this pattern is all of that row.
- For m = 3 the T-pair is {j, r} with j ∈ {2,3,4} and r ∈ {5,6}, by 67B and 14.1.

**Remark [SKETCH].** (X4) with a triple node group should fall to Step 3 of (i) with g = h. The relation Σδ(i)a_i = s·h + λ′ε_T replaces the dead relation, and the extra terms are multiples of h or supported on T. I did not check that k_J = 11 there, nor the case of a pair {g_2, 11}.

## 4. Computations to run

**Script BS (session 68).**

*Purpose.* It checks the algebra inside 68.1, 68.2 and 68A. It decides nothing; the proofs are by hand.
- A: the determinant of (δ_w, I_w, I_y) on 𝒬 (Lemma 56.1).
- B: the top values of Δ_2 and Δ_3, and the formula for Δ_2(10) under D(1).
- C: (Q1), the Gram matrix of the weight t(1 − t) on cubics is nonsingular.
- D: the m = 2 separation determinant.
- E: for seven stages in four node patterns, dim R = 7 − min(ν, 5), and R is C-invariant exactly when ν = 5, where it equals the zero-node-sum rows.
- F: the bookkeeping of Lemma 68.2 on synthetic exact data, with class rows differing by multiples of one row g, by rows of R and by rows on T.
- G: the dead relation of Step 3.

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.* A FAIL in A, E or F reopens Lemma 68.2 or the C-invariance step. A FAIL in B or G reopens Step 3 of 68A. The inputs 13A, the structure of D_4 and Lemma 6 are not tested.

*Expected time.* Under 20 seconds.

```python
import random
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

# ---------- A: Lemma 56.1 in the basis (1-t)^j of Q ----------
W, Y = sp.symbols('W Y')
M = sp.Matrix([[W, W**2, W**3],
               [W**2/2, W**3/3, W**4/4],
               [Y**2/2, Y**3/3, Y**4/4]])
d = sp.factor(M.det())
print("  det(delta_w, I_w, I_y) =", d, flush=True)
out("A: det = -W^4 Y^2 (Y-W)^2/24", zero(d + W**4*Y**2*(Y - W)**2/24))

# ---------- B: top values under D(1) ----------
c = sp.symbols('c')
out("B1: Delta_2(top) = b (1-c)^2/2", zero((1 - c) - (1 - c**2)/2 - (1 - c)**2/2))
out("B2: Delta_3(top) = b (1-c)^2 (2+c)/3", zero((1 - c) - (1 - c**3)/3 - (1 - c)**2*(2 + c)/3))
b10, b11, b12, a1110, a1210, c10, c11 = sp.symbols('b10 b11 b12 a1110 a1210 c10 c11')
s = sp.solve(b11*a1110 + b12*a1210 - b10*(1 - c10), a1210)[0]
D2 = b11*c11*a1110 + b12*s - b10*(1 - c10**2)/2
out("B3: Delta_2(10) = b10 (1-c10)^2/2 - b11 (1-c11) a_{11,10}",
    zero(D2 - (b10*(1 - c10)**2/2 - b11*(1 - c11)*a1110)))

# ---------- C: no 5-node degree-8 rule through 0 and 1 ----------
t = sp.symbols('t')
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t*(1 - t)*t**(i + j), (t, 0, 1)))
out("C: Gram matrix of t(1-t) on cubics is nonsingular", G.det() != 0)

# ---------- D: m = 2 separation ----------
t1, t2 = sp.symbols('t1 t2')
out("D: det[[t1,t1^2],[t2,t2^2]] = t1 t2 (t2-t1)",
    zero(sp.Matrix([[t1, t1**2], [t2, t2**2]]).det() - t1*t2*(t2 - t1)))

# ---------- E: R on seven stages, four node patterns ----------
def pattern_test(groups, seed):
    random.seed(seed)
    vals = set()
    while len(vals) < len(groups):
        vals.add(R(random.randint(-9, 9), random.randint(1, 7)))
    vals = list(vals)
    cs = [None]*7
    for g, v in zip(groups, vals):
        for i in g:
            cs[i] = v
    nu = len(groups)
    V = sp.Matrix(5, 7, lambda k, i: cs[i]**k)
    ns = V.nullspace()
    okk = len(ns) == 7 - min(nu, 5)
    inv = all(sum(r[i]*cs[i]**5 for i in range(7)) == 0 for r in ns)
    zs = all(all(sum(r[i] for i in g) == 0 for g in groups) for r in ns)
    if nu == 5:
        okk = okk and inv and zs
    else:
        okk = okk and (not inv)
    return okk
pats = [[[0], [1], [2], [3], [4], [5], [6]],
        [[0], [1, 4], [2], [3], [5], [6]],
        [[0], [1, 4], [2, 6], [3], [5]],
        [[0], [1, 4, 6], [2], [3], [5]]]
out("E: dim R = 7 - min(nu,5); C-invariant iff nu = 5, then zero node sums",
    all(pattern_test(p, sd) for p in pats for sd in (1, 2)))

# ---------- F: fold bookkeeping of Lemma 68.2 on synthetic data ----------
def fold_test(seed):
    random.seed(seed)
    def rnd():
        return R(random.randint(-9, 9), random.randint(1, 7))
    n = 11
    T = [1, 2, 3, 4]
    classes = [[0], [5, 8], [6], [7, 10], [9]]
    vals = set()
    while len(vals) < 5:
        v = rnd()
        if v != 1:
            vals.add(v)
    vals = list(vals)
    cs = [rnd() for _ in range(n)]
    for K, v in zip(classes, vals):
        for i in K:
            cs[i] = v
    b = [R(0)]*n
    for K in classes:
        for i in K:
            x = rnd()
            b[i] = x if x != 0 else R(1)
    A = [[rnd() if j < i else R(0) for j in range(n)] for i in range(n)]
    g = [rnd() if j < 7 else R(0) for j in range(n)]
    lam = {i: R(0) for i in range(n)}
    for (mu, tt) in ((5, 8), (7, 10)):
        lam[tt] = rnd()
        row = [A[mu][j] + lam[tt]*g[j] for j in range(n)]
        for j in T:
            row[j] += rnd()
        if tt == 10:
            x = rnd()
            row[5] += x
            row[8] -= x
        A[tt] = row
    ok = True
    for j in (1, 2, 3):
        phi = lambda y: (1 - y)**j
        I = lambda y: (1 - y)**(j + 1)/R(j + 1)
        Psi = sum(b[tt]*lam[tt]*phi(cs[tt]) for tt in range(n))
        for K in classes:
            lhs = sum(sum(b[tt]*phi(cs[tt])*A[tt][i] for tt in range(n)) - b[i]*I(cs[i]) for i in K)
            rhs = -sum(b[i] for i in K)*I(cs[K[0]]) + sum(g[i] for i in K)*Psi
            for L in classes:
                rhs += sum(b[tt] for tt in L)*phi(cs[L[0]])*sum(A[L[0]][i] for i in K)
            ok = ok and (lhs == rhs)
    return ok
out("F: class sums G_K = ghat(K) Psi + class-min terms (seeds 1..4)",
    all(fold_test(sd) for sd in (1, 2, 3, 4)))

# ---------- G: dead relation on the triple {g, 10, 11} ----------
bg, x11, x10, xg, Wn = sp.symbols('bg x11 x10 xg Wn')
dead = (b11*x11 + b10*x10 - (b10 + b11)*xg)*Wn**2/2
out("G: sum Delta_2(i) a_i = 0  <=>  sum_{t in G} b_t (a_t - a_g) = 0",
    zero(dead*2/Wn**2 - (b11*(x11 - xg) + b10*(x10 - xg) + bg*(xg - xg))))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 69, 2026-12-11 14:58, 13 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BS were not given to me.

- **R.** Lemma 68.1, Lemma 68.2 and Theorem 68A are re-derived line by line and stand.
- **E, leaf L-W4: the residual (X4) is void, so |T| = 4 is empty in every zero-weight pattern.** Theorem 69A (rows 1 to 6 only): when τ takes at least three node values, stages 2, 3, 4 lie in T = supp τ on three distinct nodes, the next T-stage r is 5 or 6, and c_r is a fourth node. Otherwise row r equals one of rows 2, 3, 4, against Fang's Lemma 6.
  - **For c_12 = 1 the value m = 3 never occurs, in any row of the table.** If m ≥ 3 then m ≥ 4 and |T| ≥ 4.
  - This also makes vacuous the cases 48A (W5-b), 65B, the T-pair cases of 66A, and 68A(ii).
- **E, leaf L-W4, |T| = 5 on five nodes: weight-free top theorem (69B).** It needs no assumption on which off-T stages are weighted beyond "heavy classes". It gives: positions 10 and 9 are off T, stage 8 is in T, 1 − c_9 = 2(1 − c_10), and c_8 = c_9. This re-derives 57A(a)–(d) and 64A from scratch, with all constants agreeing with Scripts BI and BJ.
- **Corollary 69C: L-W4 with b_1 = 0, z = 6, T = Z′ on five nodes is empty, except one residual (X5-0): c_11 = 0.** Outside it the weighted nodes are the right-Radau nodes, and 69B would need two roots of D in ratio 2:1, which Script BM excludes.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (distinct nodes; L-α) | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4 | empty | 44A, 44B; 68A |
| L-W4, z = 5, b_1 ≠ 0 | **empty** (T = Z: 45–50, AY; (4,1): 68A(i) + 69A) | 45–50, 68A, **69A** |
| L-W4, \|Z′\| = 6 (z = 6, b_1 ≠ 0; z = 7, b_1 = 0) | empty | 48B–67A |
| L-W4, b_1 = 0, z = 5 | **empty** | 68A(i), **69A** |
| L-W4, b_1 = 0, z = 6, \|T\| = 4 | **empty** | 68A(i), **69A** |
| L-W4, b_1 = 0, z = 6, \|T\| = 5, m = 5 | **empty except (X5-0)** (c_11 = 0) | **69B, 69C**; BM |
| L-W4, b_1 = 0, z = 6, \|T\| = 5, m = 4 or m = 2 | open; m = 4 framed (Remark 69.2) | — |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | now m ≥ 4, \|T\| ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, **69A** |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 68.1, 68.2, 68A (i) and (ii).
- **[PROOF, given dim D_4 = 3 (13A), D_4 = τ∘P_2(c) for m ≥ 3, Fang's Lemma 6]** Theorem 69A and Corollary 69A′ (m = 3 does not occur).
- **[PROOF, given 13A, Lemma 6, Butcher's bound]** Lemma 69.1: for |T| = 5 on five nodes with T ⊂ Z, the six off-T stages below 12 have exactly five node values; Δ_2 = β(e_11 − e_g) with c_g = c_11; 𝒩 = span(ε, k, c∘k) with ε = e_g − e_11 and k = a_11 − a_g; folded identity and eigen-row.
- **[PROOF]** Theorem 69B (top three positions).
- **[PROOF, given Res(D(t), D(2t)) ≠ 0, Script BM]** Corollary 69C.
- **[PROOF]** Remark 69.2: for |T| = 5 with m = 4, again ν = 5 and Δ_2 = β(e_11 − e_g) + s·ε_T.

**Where 12 stages is used.** In dim 𝒩 = 3 (13A) and in the count of six off-T stages. 69A uses neither.

**Resting on.** 13A; D_4 = τ∘P_2(c) with τ = Q(c) on T for m ≥ 3 (session 13/20, cited, not visible to me); Fang's Lemma 6; Butcher's bound; the exact fact of Script BM.

**"New".** 69A′ and the weight-free form 69B are not in the sources named in the brief.

**Agenda.**
- R: settled through 68A. 69A, 69.1, 69B, 69C are unread.
- A, B, C, D, D2: settled.
- E: in progress. Open:
  - L-W4: only b_1 = 0, z = 6, |T| = 5, namely (X5-0), m = 4 and m = 2;
  - L-α3Z; L-L2; L-K; L-M1m3 (now m ≥ 4).
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about 12 sessions after this one).
- 70: finish L-W4: m = 4 and m = 2 for |T| = 5 with b_1 = 0; then (X5-0).
- 71–73: L-α3Z. 74–75: L-L2, L-K, L-M1m3.
- 76–77: F. 78: H. 79: G. 80–81: buffer and final G.

**Where session 70 should start.**
1. Referee 69A (short) and the two eliminations of 69B (Script BT re-checks them).
2. m = 4, |T| = 5, T = Z′, b_1 = 0. Start from Remark 69.2. The T-pair is {t_1, t_2} with t_2 the fifth T-stage (69A). Model: 65A. Aim for the weight-free form: Δ_2A ∈ span(ε_T, ε), then a one-functional fold with g = h.
3. (X5-0): c_11 = 0, row 11 = k ∈ N_5, α = 1, stage 8 ∈ T at the node of stage 9, weighted singles at stages 10, 9, 7 and one of 5, 6. The six weighted nodes 0, n_a, n_b, 1 − 2W, 1 − W, 1 carry a degree-8 rule, so there are finitely many node sets (Script BT lists them). Next equations: position 7 and the T-columns, as in 57A's tests.
4. m = 2 with |T| = 5: model 50A.

```json
{"session": 69, "item": "R+E",
 "verdict": "Leaf L-W4: the residual (X4) is void and L-W4 with four tau-stages is empty in every zero-weight pattern. Theorem 69A (rows 1-6 only, given dim D_4 = 3 and D_4 = tau*P_2(c)): if tau takes at least three node values, stages 2,3,4 lie in T = supp tau on three distinct nodes, the next T-stage r is 5 or 6, and c_r is a fourth node, else row r equals one of rows 2,3,4 (the difference row kills 1, c, c^2, c^3, tau, c*tau on stages 1..r-1, which have full rank there). So for c_12 = 1 the value m = 3 never occurs in any row (m >= 3 implies m >= 4); 48A, 65B, the T-pair cases of 66A and 68A(ii) are vacuous. Theorem 69B (|T| = 5 on five nodes, weight-free): the off-T stages have five node values, Delta_2 = beta(e_11 - e_g), N_4^0 = span(eps, k, c*k); positions 10, 9 are off T, stage 8 is in T, 1 - c_9 = 2(1 - c_10), c_8 = c_9 (re-derives 57A/64A; determinant W^2 Y V^2 (Y-W)(W-V)(Y-V)^2/(4(3W-2Y))). Corollary 69C: L-W4 with b_1 = 0, z = 6, T = Z' on five nodes is empty (two right-Radau nodes in ratio 2:1, excluded by Script BM) except the residual (X5-0): c_11 = 0. Session 68 (68.1, 68.2, 68A) refereed, stands. Open in L-W4: b_1 = 0, z = 6, |T| = 5 with m = 4, m = 2, and (X5-0). Nothing run; Script BT checks the algebra.",
 "status": {"R": "settled through 68A; 69A, 69.1, 69B, 69C unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except b_1 = 0, z = 6, |T| = 5 with m = 4, m = 2, or the residual (X5-0); open: L-alpha3Z, L-L2, L-K, L-M1m3 (now m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-W4 with b_1 = 0, z = 6, |T| = 5: m = 4 from Remark 69.2, then m = 2 and (X5-0)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 68.1 [CHECKED].**
- (a) If U had at most four node values, the node values carrying weight would be at most five and would include 0 and 1, against (Q1). (Q1) itself: with nodes 0, 1 and three more, the node polynomial t(t − 1)q gives ∫t(1 − t)q² = 0.
- (b) E_4 = P_4(c) + D_4 and D_4 ⊂ ℝ^T, so a row on U killing P_4(c) lies in 𝒩. The restriction 𝒩 → ℝ^T has kernel R and image in Ann_T(D_4), which is one-dimensional. With dim 𝒩 = 3 this gives dim R = 2 and a surjective restriction.
- (c) Stands, by the same count as (a).

**Lemma 68.2 [CHECKED].** I redid the class sum. With Σ_{t∈L} b_t(a_t − a_{μ_L}) = λ_L g + (R-row) + (T-row), the class sum of Δ_φ over K is G_K + ĝ(K)·Σ_L λ_Lφ(c_L). So G_K = ĝ(K)Ψ with Ψ independent of K. The top two heavy classes then contradict Lemma 56.1.

**Theorem 68A (i) [CHECKED].**
- Step 1: Δ_2, c∘Δ_2 and c²∘Δ_2 lie in R (dimension 2), so Δ_2 sits on at most two node values.
- Cases (a) and (b-i): R ⊂ N_5 and c∘R ⊂ R give ν = 5, and same-node row differences lie in 𝒩.
- Case (b-ii), the point session 68 asked to test: column 10 of Δ_2A gives a_{11,10} = 0. D(1) in column 10 shows that b_10 = 0 would leave stage 10 unused. So b_10 ≠ 0 and 10 ∈ G, and the dead relation is Σ_{t∈G} b_t(a_t − a_g) = 0.
- A small simplification: if b_10 + b_11 = 0 the relation says rows 10 and 11 are equal, which contradicts Lemma 6 directly.

**Theorem 68A (ii) [CHECKED].** The argument is correct. By Theorem 69A below its hypothesis (m = 3) is never met, so (ii) and (X4) are vacuous.

No error found.

## 3. Work

### 3.1 Theorem 69A (the first four τ-stages have four nodes)

**Hypotheses.** An explicit tableau with:
- no two identical rows (Fang's Lemma 6; row 1 is zero);
- τ takes at least three node values on T = supp τ;
- D_4 = τ∘P_2(c), supported on T, of dimension 3 (so τ = Q(c) on T).

For c_12 = 1 the last item holds whenever m ≥ 3 (13A and the cited structure). I use the following consequences.
- (i) E_4 = P_4(c) + D_4.
- (ii) For i ∉ T: τ_i = 0, (Ac^k)_i = c_i^{k+1}/(k+1) for k ≤ 3, and (Aτ)_i = (A(c∘τ))_i = 0. These vectors are defects of degree ≤ 4, so they live on T.
- (iii) If two T-stages t_1 < t_2 share a node, e_{t_1} − e_{t_2} kills E_4. Then h = a_{t_2} − a_{t_1} kills E_3, which contains 1, c, c², c³, τ and c∘τ.

**Statement.**
- (a) 2, 3, 4 ∈ T, and c_2, c_3, c_4 are distinct.
- (b) 5 ∈ T or 6 ∈ T (this is 67B).
- (c) Let r ∈ {5, 6} be the first T-stage above 4. Then c_r ∉ {c_2, c_3, c_4}.

**Proof [PROOF].**

*(a)*
- τ_2 = −c_2²/2 ≠ 0.
- If 3 ∉ T, then (Aτ)_3 = a_32τ_2 = 0, so a_32 = 0 and τ_3 = −c_3²/2 = 0. Row 3 is then zero.
- If c_3 = c_2, then τ_3 = τ_2 gives a_32c_2 = 0, so row 3 equals row 2.
- If 4 ∉ T, then (ii) gives a_42τ_2 + a_43τ_3 = 0 and a_42τ_2c_2 + a_43τ_3c_3 = 0. So a_42 = a_43 = 0, then τ_4 = −c_4²/2 = 0, and row 4 is zero.
- If c_4 = c_j with j ∈ {2, 3}, then h = a_4 − a_j kills τ and c∘τ, so h_2 = h_3 = 0. It kills 1, so h_1 = 0. The rows are equal.

*Notation.* Π = (t − c_2)(t − c_3)(t − c_4), χ_j = 1/(τ_jΠ′(c_j)) and S_k = Σ_{j=2,3,4} χ_jc_j^k.
- A row on columns 2, 3, 4 that kills τ and c∘τ is a multiple of χ.
- (S_1, S_2, S_3) ≠ 0. Otherwise (χ_jc_j) would kill P_2 on three distinct nodes, forcing c_2 = 0.

*(c), r = 5.* Suppose c_5 = c_{t_1} with t_1 ∈ {2, 3, 4}.
- h = a_5 − a_{t_1} lives on columns 1 to 4. By (iii), h = h_1e_1 + ηχ.
- Killing c, c², c³ gives ηS_k = 0, so η = 0. Killing 1 gives h_1 = 0.
- The rows are equal, a contradiction.

*(c), r = 6* (so 5 ∉ T). Put x = c_5.
- By (ii), row 5 is a_51e_1 + g_5χ with g_5S_k = x^{k+1}/(k+1) for k = 1, 2, 3.
- If x = 0, then g_5 = 0 and a_51 = 0, so row 5 is zero. Hence x ≠ 0, g_5 ≠ 0 and S_k = x^{k+1}/((k+1)g_5).
- Suppose c_6 = c_{t_1}. Then h = a_6 − a_{t_1} = h_1e_1 + ηχ + h_5e_5, because τ_5 = 0.
- Killing c^k gives ηx/((k+1)g_5) + h_5 = 0 for k = 1, 2, 3. The cases k = 1, 2 give η = 0, then h_5 = 0, then h_1 = 0.
- Again two equal rows. ∎

**Corollary 69A′ [PROOF].** For c_12 = 1:
- m ≥ 3 implies |T| ≥ 4 and m ≥ 4. The value m = 3 does not occur, for any M and z.
- With |T| = 4 and m ≥ 3 the four T-nodes are distinct. So the residual (X4) is empty, and with 68A(i) **L-W4 with |T| = 4 is empty in every zero-weight pattern**: z = 5 with b_1 ≠ 0 and (|T|, |Z_0|) = (4, 1); b_1 = 0 with z = 5; b_1 = 0 with z = 6 and |T| = 4.
- With |T| = 5: m ∈ {5, 4, 2}. For m = 4 the pair is {t_1, t_2} with t_2 the fifth T-stage.

### 3.2 Lemma 69.1 (weight-free frame, |T| = 5 on five nodes)

**Setting (H5).** c_12 = 1, D(1). T = supp τ ⊂ Z, |T| = 5 on five distinct nodes. Then D_4 = τ∘P_2(c), τ∘P_3(c) ⊂ D_5 has dimension 4, and τ∘P_4(c) = ℝ^T ⊂ D_6.
- U = the six off-T stages below 12, and ν = their number of node values. Stages 1 and 11 lie in U, by (Q2) of session 68.
- R = rows on U killing P_4(c).
- θ_5(t) = 1/(τ_tΠ_T′(c_t)) spans the annihilator of τ∘P_3(c) in ℝ^T.

**Statement [PROOF].**
- (a) ν = 5 and no U-stage has node 1. U has one same-node pair {g, 11}, with node w ≠ 1, and Δ_2 = β(e_11 − e_g) with β = b_11(1 − w)²/2.
- (b) With ε = e_g − e_11 and k = a_11 − a_g: k ∈ N_5, k|_T = κθ_5 with κ ≠ 0, and 𝒩 = span(ε, k, c∘k).
- (c) *Fold.* Call "positions" the stages 1, …, 10, with stage 11 merged into position g. For a position K let β_K be its weight (b_g + b_11 at g) and k̂_K its k-sum. For φ ∈ 𝒬,

  F_K := Σ_{L>K} β_Lφ(c_L)a_{LK} − β_KI_{c_K}(φ) = k̂_K·(Ψ_1 + c_Kϑ_0ℓ)(φ),

  with one functional Ψ_1, one constant ϑ_0, and ℓ the coefficient of t³.
- (d) *Eigen-row.* Σ_{L>K} k̂_La_{LK} = α(c_K − c_{j*})k̂_K, where j* is the top position with k̂ ≠ 0.

**Proof.**
- (a) As in 68.1, ν ≥ 5 and dim R = 6 − 5 = 1.
  - Δ_2 ∈ N_6 kills ℝ^T and vanishes at stage 12, so Δ_2 ∈ R. It is nonzero by (Q3).
  - If ν = 6, R is spanned by a row with six nonzero entries on six distinct nodes. Such a row kills P_4 but not P_5, while Δ_2 kills P_6.
  - So ν = 5, R is spanned by the pair difference, no U-stage has node 1 (as in 68.1(c)), k_J = 11, and Δ_2(11) = b_11(1 − w)²/2.
- (b) Δ_2A = βk ∈ N_5, and it vanishes at stage 12.
  - Rows of N_5 restricted to T lie in ℝθ_5.
  - If κ = 0, then k ∈ R = ℝε. Since k(11) = 0, k = 0, against Lemma 6.
  - c∘k ∈ 𝒩 and its T-part κc∘θ_5 is independent of θ_5. With dim 𝒩 = 3 the span is all of 𝒩.
- (c) Write Δ_φ = λ_0ε + λ_1k + λ_2c∘k.
  - T-stages have zero weight, so Σ_t b_tφ(c_t)a_t = Σ_L β_Lφ(c_L)a_L + φ(w)b_11k, with row g representing its class.
  - Summing over a position removes ε. This gives the identity with Ψ_1 = λ_1 − b_11δ_w.
  - For quadratic φ, Δ_φ ∈ N_5, so its T-part lies in ℝθ_5 and λ_2(φ) = 0. Hence λ_2 = ϑ_0ℓ.
- (d) kA ∈ 𝒩, so kA = xε + (α_0 + αc)∘k. Column 11 gives x = 0, and column j* gives α_0 = −αc_{j*}. Since k_11 = 0, folding the columns is harmless. ∎

**Remark 69.2 (m = 4) [PROOF].** Let |T| = 5 on four nodes, with pair {t_1, t_2} and ε_T = e_{t_1} − e_{t_2} ∈ 𝒩.
- N_6 kills τ∘P_4(c), which is all node functions times τ. So Δ_2|_T ∈ ℝε_T.
- Hence Δ_2 − sε_T ∈ R, and it kills P_6. As in (a): ν = 5 and Δ_2 = β(e_11 − e_g) + sε_T.

### 3.3 Theorem 69B (the top three positions)

**Hypothesis (Hv).** Every node class of U that does not contain stage 1 is heavy.

Put W, Y, V = 1 minus the nodes of positions 10, 9, 8, and use the basis φ_j = (1 − t)^j of 𝒬. Then δ_c(φ_j) = (1 − c)^j, I_c(φ_j) = (1 − c)^{j+1}/(j+1), and ϑ_0ℓ(φ_3) =: ϑ.

**Statement [PROOF, given 69.1, (Hv)].** Positions 10 and 9 are off T, with W ≠ Y. Position 8 is a T-stage. **Y = 2W and c_8 = c_9.**

**Proof.**

*Position 10.*
- If 10 ∈ T, then F_10 = 0 and k_10 ≠ 0, so Ψ_1 = −c_10ϑ_0ℓ. Every F_K then vanishes on quadratics. The top heavy class K_a has F_{K_a} = −β_aI_{c_a}, which is nonzero on φ_1. Contradiction.
- So position 10 is a class K_1 with β_1 ≠ 0, and −β_1I_{w_1} = k̂_1(Ψ_1 + w_1ϑ_0ℓ). Hence k̂_1 ≠ 0, j* = 10, and

  Ψ_1 + c_Kϑ_0ℓ = −(β_1/k̂_1)I_{w_1} + (c_K − w_1)ϑ_0ℓ. (R1)

*Position 9.*
- If 9 ∈ T, then β_1a_{10,9}δ_{w_1} = k_9(R1). On φ_1 and φ_2 this gives a_{10,9} = −(k_9/k̂_1)W/2 = −(k_9/k̂_1)W/3, so k_9 = 0. This is impossible on T.
- So position 9 is a class K_2 with β_2 ≠ 0. Put ρ = k̂_2/k̂_1, q = β_1ρ and â = a_{K_1K_2}. The three components are

  β_1âW^j − β_2Y^{j+1}/(j+1) = −qW^{j+1}/(j+1) + [j = 3]·k̂_2(W − Y)ϑ.

- j = 1, 2 give q = β_2Y²(3W − 2Y)/W³ and β_1â = β_2Y²(Y − W)/W².
- (d) gives â = α(W − Y)ρ. If 3W = 2Y, then ρ = 0 and â = 0, which contradicts β_1â ≠ 0. So α = W/(2Y − 3W).
- j = 3: the left side minus the q-term equals −β_2Y²(Y − W)²/4. Hence k̂_1ϑ/β_1 = (Y − W)W³/(4(3W − 2Y)).

*Position 8.* Put m_i = β_ia_{K_i,8}/β_1, σ = k̂_8/k̂_1 and β′ = β_8/β_1. The fold and (d) give

- (1) m_1W + m_2Y + σW²/2 − β′V²/2 = 0;
- (2) m_1W² + m_2Y² + σW³/3 − β′V³/3 = 0;
- (3) m_1W³ + m_2Y³ + σ[W⁴/4 − (W − V)(Y − W)W³/(4(3W − 2Y))] − β′V⁴/4 = 0;
- (4) m_1 + (Y²(3W − 2Y)/W³)m_2 + σW(W − V)/(3W − 2Y) = 0.

No weight appears in the coefficients.

- *8 ∈ T* (β′ = 0, σ ≠ 0).
  - (1), (2) give m_2 = σW³/(6Y(Y − W)) and m_1 = σW(2W − 3Y)/(6(Y − W)).
  - Then (3) becomes (2Y − W)(3W − 2Y) = 3(W − V)(Y − W), and (4) becomes 3W(W − V) = (Y + W)(3W − 2Y).
  - Eliminating V gives W(2Y − W) = Y² − W², that is **Y(Y − 2W) = 0**. So Y = 2W, and then W − V = −W, so V = 2W = Y.
- *8 off T* (a class K_3 with V ∉ {0, W, Y}).
  - After the same elimination, the 2×2 determinant in (σ, β′) is

    V²·{[(2Y − W)(3W − 2Y) − 3(W − V)(Y − W)]·[V(W − 2Y) + 3WY] − [4V(Y + W) − 6WY − 3V²]·[3W(W − V) − (Y + W)(3W − 2Y)]}/(36(3W − 2Y)).

  - The brace equals 9W(W − V)(Y − V)². This is the identity confirmed by Script BJ, and I re-checked it at (W, Y, V) = (1, 3, 2): −9 on both sides.
  - The full 4×4 determinant is ±W²YV²(Y − W)(W − V)(Y − V)²/(4(3W − 2Y)) ≠ 0. So β′ = 0, against (Hv). ∎

**Remark.** (Hv) holds for T = Z′ with any b_1, and for Z_0 = {e} with e the copy of stage 11. So 69B contains 57A(a)–(d) and 64A.

### 3.4 Corollary 69C (L-W4, b_1 = 0, z = 6, T = Z′, five τ-nodes)

**Statement [PROOF, given 69B and Res(D(t), D(2t)) ≠ 0 (Script BM)].** No such method exists, except possibly in the residual **(X5-0): g = 1, that is, c_11 = 0**.

**Proof.** All five stages of U ∖ {1} are weighted, and b_1 = 0.
- *g ≥ 2.* The weighted node values are w, three single nodes and 1. That is exactly five values, none of them 0.
  - All five node weights are nonzero, so (Hv) holds.
  - The node polynomial (t − 1)q(t) is orthogonal to P_3, so q(t) ∝ D(1 − t). The four nodes ≠ 1 are 1 − ξ, with ξ ranging over the roots of D.
  - By 69B, W and Y = 2W are two distinct roots of D. This contradicts Res(D(t), D(2t)) ≠ 0.
- *g = 1.* The classes are {1, 11} at node 0 and four weighted singles. (Hv) holds and 69B applies, but there are six weighted node values, so no contradiction follows yet. ∎

**(X5-0), reduced system.**
- c_11 = 0 and e_11 − e_1 ∈ N_6. Row 11 is k, which kills E_5, with kA = (c − c_10)∘k (α = 1).
- T = {2, 3, 4, t, 8} with t ∈ {5, 6}. The weighted singles are 10, 9, 7 and the other one of 5, 6. c_8 = c_9 = 2c_10 − 1.
- The nodes 0, n_a, n_b, 1 − 2W, 1 − W, 1 carry a degree-8 rule. Their quartic factor lies in a one-parameter family, with two conditions on it, so there are finitely many node sets.
- No further test has been derived.
- **[CONJECTURE]** The node sets are those of Script BI's sextic. Script BT prints the comparison.

## 4. Computations to run

**Script BT (session 69).**

*Purpose.* It checks the algebra of 69A, 69B and 69C. It decides nothing; the proofs are by hand.
- A: the rank statements of 69A(c). For r = 5, E_3 has rank 4 on stages 1 to 4. For r = 6, E_3 has rank 5 on stages 1 to 5 when row 5 satisfies its conditions. As a control, the rank is 4 when S ∝ (x, x², x³) instead.
- B: the constants q, β_1â, k̂_1ϑ/β_1 and α of position 9.
- C: position 8 in T forces Y(Y − 2W) = 0, and V = Y at Y = 2W.
- D: the 4×4 determinant of position 8 off T.
- E: Res(D(t), D(2t)) ≠ 0; (t − 1)D(1 − t) is orthogonal to P_3; D has four roots in (0, 1).
- INFO: the eliminant of the six-node rules with nodes 1 − W and 1 − 2W, compared with Script BI's sextic, and the node sets for (X5-0).

*Confirms.* Every PASS line, then ALL PASS. The INFO lines are not part of the verdict.

*Refutes.* A FAIL in A reopens 69A and with it (X4). A FAIL in B, C or D reopens 69B. A FAIL in E reopens 69C. The inputs 13A, D_4 = τ∘P_2(c) and Lemma 6 are not tested.

*Expected time.* Under 30 seconds.

```python
import random
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0
def rnd(nz=False):
    while True:
        v = R(random.randint(-9, 9), random.randint(1, 7))
        if v != 0 or not nz:
            return v

# ---------- A: Theorem 69A(c) ----------
def E3(cs, tau):
    return sp.Matrix(len(cs), 6, lambda i, j: [1, cs[i], cs[i]**2, cs[i]**3, tau[i], cs[i]*tau[i]][j])

def test_r5(seed, zero_node):
    random.seed(seed)
    while True:
        c = [rnd(True), rnd(), rnd()]
        if zero_node:
            c[1] = R(0)
        if len(set(c)) == 3 and (zero_node or 0 not in c):
            break
    tau = [R(0)] + [rnd(True) for _ in range(3)]
    return E3([R(0)] + c, tau).rank() == 4

def test_r6(seed, control):
    random.seed(seed)
    while True:
        c = [rnd(True), rnd(True), rnd(True)]
        x, g = rnd(True), rnd(True)
        if len(set(c)) < 3:
            continue
        Mv = sp.Matrix(3, 3, lambda k, j: c[j]**(k + 1))
        if control:
            rhs = sp.Matrix([x**(k + 1) for k in range(3)])
        else:
            rhs = sp.Matrix([x**(k + 2)/((k + 2)*g) for k in range(3)])
        u = Mv.solve(rhs)
        if all(ui != 0 for ui in u):
            break
    def Pi(j):
        p = R(1)
        for i in range(3):
            if i != j:
                p *= (c[j] - c[i])
        return p
    tau = [R(0)] + [1/(u[j]*Pi(j)) for j in range(3)] + [R(0)]
    return E3([R(0)] + c + [x], tau).rank() == (4 if control else 5)

out("A1: r = 5, E_3 has rank 4 on stages 1..4 (also with a T-node at 0)",
    all(test_r5(sd, zn) for sd in range(1, 6) for zn in (False, True)))
out("A2: r = 6, E_3 has rank 5 on stages 1..5 when row 5 has stage order 4",
    all(test_r6(sd, False) for sd in range(1, 9)))
out("A3: control, rank 4 when S is proportional to (x, x^2, x^3)",
    all(test_r6(sd, True) for sd in range(1, 5)))

# ---------- B: position 9 ----------
W, Y, V = sp.symbols('W Y V')
be1, be2, a12, rho = sp.symbols('beta1 beta2 a12 rho')
e = [be1*a12*W**j - be2*Y**(j + 1)/(j + 1) + rho*be1*W**(j + 1)/(j + 1) for j in (1, 2, 3)]
sol = sp.solve(e[:2], [a12, rho], dict=True)[0]
out("B1: q = beta2 Y^2 (3W-2Y)/W^3", zero(be1*sol[rho] - be2*Y**2*(3*W - 2*Y)/W**3))
out("B2: beta1 a12 = beta2 Y^2 (Y-W)/W^2", zero(be1*sol[a12] - be2*Y**2*(Y - W)/W**2))
thn = sp.simplify(e[2].subs(sol)/(sol[rho]*(W - Y)*be1))
out("B3: khat1*theta/beta1 = (Y-W) W^3/(4(3W-2Y))", zero(thn - (Y - W)*W**3/(4*(3*W - 2*Y))))
alpha = sp.simplify(sol[a12]/((W - Y)*sol[rho]))
out("B4: alpha = W/(2Y-3W)", zero(alpha - W/(2*Y - 3*W)))

# ---------- C: position 8 in T ----------
thn = (Y - W)*W**3/(4*(3*W - 2*Y))
alpha = W/(2*Y - 3*W)
qb = Y**2*(3*W - 2*Y)/W**3
M3 = sp.Matrix([[W, Y, W**2/2],
                [W**2, Y**2, W**3/3],
                [W**3, Y**3, W**4/4 - (W - V)*thn],
                [1, qb, -alpha*(W - V)]])
m123 = sp.together(M3.extract([0, 1, 2], [0, 1, 2]).det())
m124 = sp.together(M3.extract([0, 1, 3], [0, 1, 2]).det())
Vs = sp.solve(sp.numer(m124), V)
print("  V from minor(1,2,4):", Vs, flush=True)
out("C1: minor(1,2,4) fixes V uniquely", len(Vs) == 1)
ex = sp.factor(sp.together(m123.subs(V, Vs[0])))
print("  minor(1,2,3) at that V:", ex, flush=True)
def only_factors(expr, allowed):
    cst, facs = sp.factor_list(sp.expand(sp.numer(sp.together(expr))))
    good = cst != 0
    for f, _ in facs:
        good = good and any(sp.simplify(f/a).is_number for a in allowed)
    return good
out("C2: its numerator has only the factors W, Y, Y-W, 3W-2Y, Y-2W",
    only_factors(ex, [W, Y, Y - W, 3*W - 2*Y, Y - 2*W]))
out("C3: it vanishes at Y = 2W, and there V = 2W",
    zero(ex.subs(Y, 2*W)) and zero(Vs[0].subs(Y, 2*W) - 2*W))
brace = ((2*Y - W)*(3*W - 2*Y) - 3*(W - V)*(Y - W))*(V*(W - 2*Y) + 3*W*Y) \
        - (4*V*(Y + W) - 6*W*Y - 3*V**2)*(3*W*(W - V) - (Y + W)*(3*W - 2*Y))
out("C4: brace = 9 W (W-V)(Y-V)^2", sp.expand(brace - 9*W*(W - V)*(Y - V)**2) == 0)

# ---------- D: position 8 off T ----------
M4 = M3.row_join(sp.Matrix([-V**2/2, -V**3/3, -V**4/4, 0]))
d4 = sp.factor(sp.together(M4.det()))
print("  det(position 8 off T) =", d4, flush=True)
exp4 = W**2*Y*V**2*(Y - W)*(W - V)*(Y - V)**2/(4*(3*W - 2*Y))
out("D: det = +-W^2 Y V^2 (Y-W)(W-V)(Y-V)^2/(4(3W-2Y))", zero(d4**2 - exp4**2))

# ---------- E: Radau facts ----------
t = sp.symbols('t')
Dq = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
res = sp.resultant(Dq, Dq.subs(t, 2*t), t)
print("  Res(D(t), D(2t)) =", res, flush=True)
out("E1: Res(D(t), D(2t)) != 0", res != 0)
out("E2: (t-1) D(1-t) is orthogonal to P_3",
    all(sp.integrate(sp.expand((t - 1)*Dq.subs(t, 1 - t)*t**j), (t, 0, 1)) == 0 for j in range(4)))
out("E3: D has four roots in (0,1)", sp.Poly(Dq, t).count_roots(0, 1) == 4)

# ---------- INFO: node sets for (X5-0) ----------
a0, a1, a2, a3 = sp.symbols('a0:4')
qq = t**4 + a3*t**3 + a2*t**2 + a1*t + a0
s = sp.solve([sp.integrate(sp.expand(t*(1 - t)*qq*t**j), (t, 0, 1)) for j in range(3)],
             [a0, a1, a2], dict=True)[0]
qq = sp.expand(qq.subs(s))
e1 = sp.expand(qq.subs(t, 1 - W))
e2 = sp.expand(qq.subs(t, 1 - 2*W))
el = sp.factor(sp.resultant(e1, e2, a3))
print("  INFO eliminant in W:", el, flush=True)
w = sp.symbols('w')
BI = 4704*w**6 - 17640*w**5 + 26852*w**4 - 21098*w**3 + 8932*w**2 - 1897*w + 152
BIW = sp.expand(BI.subs(w, 1 - W))
print("  INFO BI's sextic (w = 1 - W) divides it:",
      sp.rem(sp.expand(sp.numer(sp.together(el))), BIW, W) == 0, flush=True)
for r0 in sp.Poly(BIW, W).nroots(n=30):
    if abs(sp.im(r0)) < 1e-20:
        Wv = sp.re(r0)
        a3v = sp.solve(e1.subs(W, Wv), a3)[0]
        nodes = sp.Poly(qq.subs(a3, a3v), t).nroots(n=20)
        print("  INFO W =", sp.N(Wv, 15), " roots of the quartic:",
              [sp.N(zz, 12) for zz in nodes], flush=True)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 70, 2026-12-11 15:13, 14 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BT were not given to me.

- **R.** Theorem 69A, Lemma 69.1, Theorem 69B and Corollary 69C are re-derived and stand.
- **E, leaf L-W4, five τ-stages with a τ-pair** (m = 4, or m = 2 with two τ-values on the triple): **empty by hand proof, weight-free** (Theorem 70A). Δ_2A ∈ span(ε_T, ε) forces stage 10 to be the upper pair member; then the fold has one functional and the two top off-T classes contradict Lemma 56.1.
- **E, leaf L-W4, five τ-stages, m = 2 with three τ-values on the triple: empty by hand proof, weight-free** (Theorem 70B). k = a_11 − a_g lives on the triple's node, stage 10 is off T at that node, 1 − c_9 = (3/2)(1 − c_10), 𝒩 = span(ε, k, kA), and stage 8 has no place. The two determinants are 3W⁷/64 and −3V²W³(2V − 3W)²/64, the constants in session 65's verdict line.
- **So L-W4 with b_1 = 0, z = 6 is empty except (X5-0)**, and with it all of L-W4 for c_12 = 1.
- **(X5-0) is reduced to a closed test** (Theorem 70C). Its folded system does not see which class hosts the copy of stage 11, so it is the system of 57A's leaf: the same four node sets and four scalar tests T0 to T3. Script BU decides it from scratch. Appendix 4 reports that Script BI found no node set passing T0 to T3. I cannot see BI's code, so I do not transfer that verdict.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (distinct nodes; L-α) | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 (any b_1); \|Z′\| = 6 | empty | 44–50, 56–69 |
| L-W4, b_1 = 0, z = 6, \|T\| = 4 | empty | 68A(i), 69A |
| L-W4, b_1 = 0, z = 6, \|T\| = 5, m = 4 or m = 2 | **empty: proof** | **70A, 70B**, 69A |
| L-W4, b_1 = 0, z = 6, \|T\| = 5, m = 5 | empty except (X5-0); **(X5-0): closed test, Script BU** | 69B, 69C, **70C**; BM |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4, \|T\| ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 69A (a)–(c); 69.1 (a)–(d); 69B (positions 10 and 9, and position 8 in T, recomputed by hand; the 4×4 determinant for position 8 off T is taken from Script BJ's identity); 69C.
- **[PROOF, given 13A, the structure of D_4 for m ≥ 3 and m = 2, Lemma 56.1, Fang's Lemma 6, Butcher's bound]** Lemma 70.1, Theorem 70A, Theorem 70B.
- **[PROOF]** Corollary 70B′: L-W4 with b_1 = 0, z = 6, |T| = 5 and m ∈ {4, 2} is empty.
- **[PROOF of the reduction; the decision NEEDS COMPUTATION, Script BU]** Theorem 70C for (X5-0).
- **[CONJECTURE]** BU finds no survivor, so L-W4 is empty for c_12 = 1.

**Scope of 70A and 70B.** They assume only T ⊂ Z, |T| = 5 and heavy off-T classes (Hv). So they also cover b_1 ≠ 0 with z = 5 and T = Z, and one zero-weight copy of stage 11 off T. They are second proofs of what sessions 45 to 50 and 65A, 65C closed. I cannot see those proofs; only the constants agree.

**Where 12 stages is used.** In dim 𝒩 = 3 (13A) and in the count of six off-T stages.

**Resting on.** 13A; D_4 = τ∘P_2(c) for m ≥ 3 and D_4 = span(τ_a, τ_b, τ²) with two τ-values per node among stages 2 to 5 for m = 2 (sessions 13, 21, 22; cited, not visible to me); Lemma 56.1 (Script BH); Fang's Lemma 6; Butcher's bound.

**"New".** The weight-free forms 70A and 70B are not in the sources named in the brief.

**Agenda.**
- R: settled through 69C. 70.1, 70A, 70B, 70C are unread.
- A, B, C, D, D2: settled.
- E: in progress. L-W4 is empty except (X5-0), which waits for Script BU. Open: L-α3Z, L-L2, L-K, L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about 11 sessions after this one). 71–73: L-α3Z. 74–75: L-L2, L-K, L-M1m3. 76–77: F. 78: H. 79: G. 80–81: buffer and final G.

**Where session 71 should start.**
1. Referee 70A and 70B (short), and the constants of 70C.
2. L-α3Z, sub-leaf M = 0, |Z′| = 3 (T = {2}, stage 5 the twin, μ = b∘η on one node with zero sum, dim W_4 = 1). Use the method of this session:
   - write 𝒩 as N_5 ∩ 𝒩 = span(Δ_2, cΔ_2, Δ_2A) (dimension 2, by 49A) plus one row;
   - show that N_5 ∩ 𝒩 consists of pair differences or single-node rows;
   - fold, and read the top two heavy classes.
   Give a count of unknowns against equations first.
3. Then M = 0, |Z′| = 2, case (b) of 49C (the same shape), then case (a).

```json
{"session": 70, "item": "R+E",
 "verdict": "Leaf L-W4 with b_1 = 0, z = 6 and five tau-stages: empty for m = 4 and m = 2 by weight-free hand proofs. Theorem 70A (a tau-pair t_1 < t_2: m = 4, or m = 2 with two tau-values on the triple): Delta_2 = beta(e_11 - e_g) + s(e_t1 - e_t2) and Delta_2 A lies in span of the two pair differences; column 10 forces t_2 = 10 and a_{11,10} != 0, then h = a_10 - a_t1 lies in N_4^0, the folded columns read F_K = h_K Psi with one functional, and stages 9 and 8 contradict the independence of delta_w, I_w, I_y. Theorem 70B (m = 2, three tau-values on the triple): k = a_11 - a_g lives on the triple's node a, stage 10 is off T at node a, stage 9 is off T with 1 - c_9 = (3/2)(1 - c_10), N_4^0 = span(eps, k, kA), and stage 8 has no place (determinants 3W^7/64 and -3V^2 W^3 (2V-3W)^2/64, the constants of session 65). Both need only T inside Z and heavy off-T classes, so they re-prove 65A, 65C and the z = 5 cases. Residual (X5-0) (five tau-nodes, c_11 = 0) reduced to a closed test (Theorem 70C): its folded system is that of 57A's leaf, same node sets (six-node degree-8 rules containing 0, 1-2W, 1-W, 1) and same tests T0 (int_0^{w_4} tQ = 0) to T3; Script BU decides it from scratch. If BU finds no survivor, L-W4 is empty for c_12 = 1. Session 69 (69A, 69.1, 69B, 69C) refereed, stands. Nothing run.",
 "status": {"R": "settled through 69C; 70.1, 70A, 70B, 70C unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except the residual (X5-0), a closed test decided by Script BU; open: L-alpha3Z, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-alpha3Z, starting with M = 0, |Z'| = 3, by the fold method (N_5 part of N_4^0 plus one row)",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 69A [CHECKED].**
- (a) τ_2 = −c_2²/2 ≠ 0. If 3 ∉ T, then (Aτ)_3 = a_32τ_2 = 0 makes row 3 zero. If c_3 = c_2, then τ_3 = τ_2 gives a_32 = 0 and row 3 = row 2. Stage 4 is handled the same way with Aτ and A(c∘τ).
- (c) For r = 5, the row h = a_5 − a_{t_1} is h_1e_1 + ηχ, and ηS_k = 0 with S ≠ 0. For r = 6, the cases k = 1, 2 of ηx/((k+1)g_5) + h_5 = 0 give η = 0.
- No error. The step "e_r − e_{t_1} kills E_4" uses τ = Q(c) on T, which follows from τ² ∈ D_4 = τ∘P_2(c).

**Lemma 69.1 [CHECKED].**
- dim R = 1 for ν = 5 and for ν = 6.
- Δ_2(11) = b_11(1 − w)²/2 ≠ 0 puts stage 11 in the pair.
- κ ≠ 0, and 𝒩 = span(ε, k, c∘k).
- In the fold, stage 12 drops out because φ(1) = 0.
- Column 11 removes ε from kA.

**Theorem 69B [CHECKED].** Recomputed by hand:
- q = β_2Y²(3W − 2Y)/W³; β_1â = β_2Y²(Y − W)/W²; α = W/(2Y − 3W);
- the j = 3 residue −β_2Y²(Y − W)²/4, hence k̂_1ϑ/β_1 = (Y − W)W³/(4(3W − 2Y));
- for position 8 in T: m_2 = σW³/(6Y(Y − W)), m_1 = σW(2W − 3Y)/(6(Y − W)), and m_1W³ + m_2Y³ = σW³(Y − 2W)/6. The two equations and the elimination give Y(Y − 2W) = 0, and then V = Y.
- For position 8 off T, I did not expand the 4×4 determinant by hand. It rests on the identity that Script BJ confirmed.

**Corollary 69C [CHECKED].** For g ≥ 2 the five node weights are all nonzero, because a degree-8 rule needs five nodes. So (Hv) holds and the right-Radau argument applies.

No error found.

## 3. Work

### 3.1 Setting and Lemma 70.1 (frame and fold)

**Setting (H).**
- c_12 = 1 and D(1). T = supp τ ⊂ Z, |T| = 5, and D_4 ⊂ ℝ^T has dimension 3.
- U is the set of six off-T stages below 12. It contains stages 1 and 11, since b_11 ≠ 0 by Butcher's bound. ν is its number of node values.
- R is the space of rows on U that kill P_4(c).
- 𝒬 is the space of cubics vanishing at 1, with basis φ_j = (1 − t)^j; ℓ is the t³-coefficient.
- **(Hv):** every node class of U that does not contain stage 1 has nonzero total weight.

(Hv) holds when T = Z′ with b_1 = 0. For g ≥ 2 the weighted node values number five. For g = 1 the class {1, 11} has weight b_11.

As in 68.1 and 69.1: ν ≥ 5, dim R = 1, and the restriction 𝒩 → Ann_T(D_4) is onto with kernel R.

**Lemma 70.1 [PROOF].** Assume Δ_2|_T = sε_T, where either s = 0, or ε_T = e_{t_1} − e_{t_2} ∈ 𝒩 is a difference of two T-stages with equal node. Then:

- (a) ν = 5, and no U-stage has node 1. U has one same-node pair {g, 11}, at node w. R = ℝε with ε = e_g − e_11, and Δ_2 = −βε + sε_T with β = b_11(1 − w)²/2 ≠ 0.
- (b) *Fold.* Take as classes the five node classes of U and the T-stages, with a T-pair merged. The representative row of a class is the row of its lowest stage, β_K is its total weight, and a hat denotes the sum over a class. Put k = a_11 − a_g and

  F_K(φ) := Σ_L β_Lφ(c_L)â_{LK} − β_KI_{c_K}(φ), with L over the U-classes.

  Then, for φ ∈ 𝒬, **F_K = −b_11φ(w)k̂_K + (Δ_φ)^_K**. (F)

*Proof.*
- (a) Δ_2 − sε_T lies in R and kills P_6(c). If ν = 6, R is spanned by a row with six nonzero entries that does not kill c⁵, so Δ_2 = sε_T. This contradicts Δ_2(11) ≠ 0. The rest is as in 69.1(a).
- (b) Δ_φ(i) = Σ_t b_tφ(c_t)a_{ti} − b_iI_{c_i}(φ). Stage 12 drops out since φ(1) = 0, and T-stages have zero weight. Rows g and 11 contribute (b_g + b_11)φ(w)a_g + b_11φ(w)k. Summing the columns of a class gives (F). ∎

**(TL), the one-functional conclusion (66.1, 68.2).** Suppose F_K = ĝ_KΨ for every class, with one functional Ψ. Let K_a > K_b be the two highest off-T stages below a stage above which every U-row is absent. Then −β_aI_{c_a} = ĝ_aΨ and β_aâ_{ab}δ_{c_a} − β_bI_{c_b} = ĝ_bΨ. So I_{c_b} ∈ span(δ_{c_a}, I_{c_a}), which contradicts Lemma 56.1, because β_b ≠ 0, c_a ≠ c_b and both nodes differ from 1.

### 3.2 Theorem 70A (five τ-stages with a τ-pair)

**Hypotheses.** (H), (Hv), and two T-stages t_1 < t_2 with equal node and equal τ such that 𝔽 := {v ∈ ℝ^T : v_{t_1} = v_{t_2}} ⊂ D_5 and D_4 ⊂ 𝔽.

These hold in two cases:
- m = 4. Here τ∘P_3(c) = 𝔽, since by 69A the T-nodes are four distinct values.
- m = 2 with two τ-values on the triple. Here span(τ_a, τ_a², τ_b, τ_b²) = 𝔽; τ_a² and τ_b² lie in D_5 separately because c∘τ² ∈ D_5.

**Statement.** No such method exists.

**Proof [PROOF].**

*Step 1 (frame).*
- ε_T = e_{t_1} − e_{t_2} kills E_4, so ε_T ∈ 𝒩.
- Rows of N_5 kill 𝔽, so their T-parts lie in ℝε_T. Hence N_5 ∩ 𝒩 ⊂ span(ε_T, ε).
- Δ_2 ∈ N_6 gives Δ_2|_T = sε_T, so Lemma 70.1 applies.
- Δ_2 and Δ_3 lie in N_5 ∩ 𝒩. With ρ a third basis row of 𝒩, Δ_φ ∈ span(ε, ε_T) + ϑ_0ℓ(φ)ρ. The class sums of ε and ε_T vanish, so (F) reads

  F_K = −b_11φ(w)k̂_K + ϑ_0ℓ(φ)ρ̂_K. (1)

*Step 2 (Δ_2A).* Put h = a_{t_2} − a_{t_1}. Then Δ_2A = βk − sh ∈ N_5 ∩ 𝒩, so it equals xε + λε_T. Column 11 gives x = 0:

  βk − sh = λε_T. (2)

*Step 3 (stage 10 is t_2).*
- Suppose 10 ∉ T. Its class is heavy and no U-row lies above it. So (1) on φ_1 gives β_K(1 − c_10)²/2 = b_11(1 − w)k_10, hence k_10 ≠ 0. But column 10 of (2) reads βk_10 = 0, because t_2 ≤ 9 gives h_10 = 0 and ε_T(10) = 0. Contradiction.
- So 10 ∈ T. Column 10 of (2) reads βa_{11,10} = λε_T(10).
- If 10 ≠ t_2 or λ = 0, then a_{11,10} = 0. D(1) in column 10 with b_10 = 0 gives a_{12,10} = 0, so stage 10 is unused and has zero weight. This contradicts Butcher's bound.
- Hence **t_2 = 10 and λ ≠ 0**.

*Step 4 (one functional).*
- Δ_2AA = λε_TA = −λh ∈ N_4, so h ∈ 𝒩.
- h ∉ span(ε, ε_T): h_11 = h_10 = 0 would force h = 0, against Lemma 6. So take ρ = h.
- By (2), k̂ = (s/β)ĥ. Then (1) becomes F_K = ĥ_KΨ, with Ψ = −(b_11s/β)δ_w + ϑ_0ℓ.

*Step 5.* The only U-row above the two highest off-T stages below 10 would be one at stage 10, which lies in T. Both stages are heavy by (Hv), since U ∖ {11} has four stages besides stage 1. (TL) gives the contradiction. ∎

The proof uses no position of a T-stage, no arithmetic of D, and no property of b_1 or of g.

### 3.3 Theorem 70B (m = 2, three τ-values on the triple)

**Hypotheses.** (H), (Hv); T = T_a ⊔ T_b at nodes a ≠ b, with |T_a| = 3 and |T_b| = 2; D_4 = span(τ_a, τ_b, τ²); τ has three distinct values on T_a and two on T_b.

**Statement.** No such method exists.

**Proof [PROOF].** Put W = 1 − a.

*Step 1 (frame).*
- τ_a² and τ_b² lie in D_5. So rows of N_5 vanish on T_b and are multiples of θ_a on T_a, where θ_a spans the annihilator of τ_a and τ_a² in ℝ^{T_a}. All entries of θ_a are nonzero.
- τ³ ∈ D_6 gives ℝ^T ⊂ D_6. So Δ_2 vanishes on T, and Lemma 70.1 with s = 0 gives Δ_2 = −βε.
- βk = Δ_2A ∈ N_5 ∩ 𝒩, so k|_T = κθ_a. Here κ ≠ 0, else k ∈ ℝε and k = 0.
- N_5 ∩ 𝒩 = span(ε, k).
- (c − a)∘k ∈ 𝒩 has zero T-part and vanishes at stage 11, so **(c − a)∘k = 0**: k lives on stages at node a.
- With ρ a third basis row, (F) reads F_K = Ψ_1k̂_K + ϑ_0ℓρ̂_K, and k̂_K = 0 for every class off node a.

*Step 2 (stage 10).*
- 10 ∈ T_b: then k_10 = 0 and a_{11,10} = 0, so stage 10 is unused. Contradiction.
- 10 ∈ T_a: then F_10 = 0 and k_10 ≠ 0 make Ψ_1 vanish on quadratics. Every F_K then vanishes on quadratics, but the top heavy class has F = −βI, which is nonzero on φ_1. Contradiction.
- So 10 ∉ T, and −β_10I_{c_10} = Ψ_1k_10 on quadratics. Hence **k_10 ≠ 0 and c_10 = a**.

*Step 3 (stage 9).*
- 9 ∈ T_a: on φ_1, φ_2 one gets a_{10,9} = −(k_9/k_10)W/2 = −(k_9/k_10)W/3, so k_9 = 0. Contradiction.
- 9 ∈ T_b: on quadratics a_{10,9} = 0. Then a_{11,9} = 0 and stage 9 is unused. Contradiction.
- So 9 ∉ T, at a node y ≠ a, with Y = 1 − y. On quadratics, β_10a_{10,9}W^j = β_9Y^{j+1}/(j+1) for j = 1, 2. Hence **Y = 3W/2** and a_{10,9} = 9β_9W/(8β_10) ≠ 0.

*Step 4 (the third row is kA).*
- kA ∈ 𝒩. If kA = xε + yk, column 11 gives x = 0 and column 10 gives y = 0. But (kA)_9 = k_10a_{10,9} ≠ 0.
- So 𝒩 = span(ε, k, kA). Take ρ = kA; then ρ_10 = ρ_11 = 0.
- Position 10 on all of 𝒬 gives Ψ_1 = −(β_10/k_10)I_a.
- Position 9 with j = 3: (9/8 − 81/64)β_9W⁴ = ϑk_10a_{10,9}, with ϑ = ϑ_0ℓ(φ_3). So ϑk_10/β_10 = −W³/8.

*Step 5 (stage 8).* Put m_1 = a_{10,8} and m_2 = β_9a_{9,8}/β_10. Note (kA)_8 = k_10m_1.
- *8 off T* (node v, V = 1 − v ∉ {0, W, Y}, β′ = β_8/β_10 ≠ 0). The equations are m_1W^j + m_2Y^j − β′V^{j+1}/(j+1) = −[j = 3](W³/8)m_1. The determinant in (m_1, m_2, β′) is −3V²W³(2V − 3W)²/64 ≠ 0. So β′ = 0, against (Hv).
- *8 ∈ T_a* (σ = k_8/k_10 ≠ 0). The equations are m_1W^j + m_2Y^j + σW^{j+1}/(j+1) = −[j = 3](W³/8)m_1. The determinant is 3W⁷/64 ≠ 0. So σ = 0, a contradiction.
- *8 ∈ T_b.* The quadratics give m_1 = m_2 = 0. Then a_{11,8} = 0 and stage 8 is unused. Contradiction. ∎

**Corollary 70B′ [PROOF].** L-W4 with b_1 = 0, z = 6 and T = Z′ on fewer than five node values is empty.
- By 69A, m ∈ {4, 2}.
- For m = 2, the session-21 structure gives groups 3 + 2 with two τ-values on the two-stage group. The triple then has two or three τ-values.
- 70A and 70B cover every case.

### 3.4 Theorem 70C (the residual (X5-0), and every five-node leaf)

**Setting.** 69.1 and 69B, with six weighted node values 0, w_4, w_3, w_2 = 1 − 2W, w_1 = 1 − W, 1, carrying the class weights β_1, β_p, β_7, β_9, β_10, b_12.
- This is (X5-0), where the class at 0 is {1, 11}.
- It is also the folded form of (W5-a) and of 57A's leaf.
- By 69A and 69B, T = {2, 3, 4, r, 8} with {r, p} = {5, 6}. The off-T positions are 1, p, 7, 9, 10.

Put V = 1 − w_3, P = 1 − w_4, σ_K = k̂_K/k̂_10, Π_5 = t(t − w_4)(t − w_3)(t − w_2)(t − w_1) and R(x) = ∫_0^x tQ.

**Statement [PROOF of (a)–(e)].**
- (a) *Node sets.* Π_6 = (t − 1)Π_5 is orthogonal to P_2 on [0, 1]. This is three equations in W, w_3, w_4.
- (b) *Top.* σ_9 = −4β_9/β_10 and a_{10,9} = 4Wβ_9/β_10. Column 7 gives
  - σ_7 = β_7V²(2W − V)/(β_10W³);
  - a_{10,7} = β_7V²(V − W)/(3β_10W²);
  - a_{9,7} = β_7V²(V − W)/(12β_9W²).
- (c) *Q.* σ_KQ(c_K)Π_5′(c_K) has the same value μ ≠ 0 at all five off-T positions. The positions 10, 9, 7 fix Q up to scale, and then σ_p = μ/(Q(w_4)Π_5′(w_4)).
- (d) **T0:** R(w_4) = 0.
- (e) **T1, T2, T3:** for j = 1, 2, 3,

  β_10a_{10,p}W^j + β_9a_{9,p}(2W)^j + β_7a_{7,p}V^j − β_pP^{j+1}/(j+1) + σ_pβ_10[W^{j+1}/(j+1) + [j = 3]W³(W − P)/4] = 0,

  with
  - a_{7,p} = R(w_3)/(w_4Q(w_4));
  - a_{9,p} = [R(w_2) − a_{9,7}w_3Q(w_3)]/(w_4Q(w_4));
  - a_{10,p} = [R(w_1) − a_{10,7}w_3Q(w_3) − a_{10,9}w_2Q(w_2)]/(w_4Q(w_4)).

**Proof.**
- (b) These are 69B's constants at Y = 2W, where Θ = k̂_10ϑ/β_10 = −W³/4. For column 7, write u = V/W, m_1 = Wa, m_2 = Wb and β′ = β_7/β_10. The three fold equations are
  - a + 2b + σ/2 = β′u²/2;
  - a + 4b + σ/3 = β′u³/3;
  - a + 8b + σ(2 − u)/4 = β′u⁴/4.

  Eliminating a and b gives σ(2 − u) = β′u²(2 − u)², and u ≠ 2 because c_7 ≠ c_9. Then b = β′u²(u − 1)/12 and a = β′u²(u − 1)/3.
- (c) k kills Q(c)c^j and τ∘c^j for j ≤ 3, and τ = Q(c) on T. So Σ_{i∉T} k_iQ(c_i)c_i^j = 0 for j ≤ 3 on five distinct nodes. μ ≠ 0 because σ_10 = 1.
- (d), (e) For an off-T stage i, (A(c∘Q(c)))_i = R(c_i) (stage order 4) and (A(c∘τ))_i = 0. So Σ_{t∉T, t<i} a_{it}c_tQ(c_t) = R(c_i).
  - Below p the only off-T stage is stage 1, at node 0. This is T0.
  - Rows 7, 9, 10 give the three entries of column p, and the fold at column p is (e). ∎

**Count.** There are three unknown nodes and three equations (a), so finitely many node sets, and four further tests on each. The system is overdetermined by four.

**[NEEDS COMPUTATION]** Script BU.

## 4. Computations to run

**Script BU (session 70).**

*Purpose.*
- A, B, C: the determinants and constants of 70A, 70B and 70C(b).
- D: decides (X5-0) and, with it, every five-node leaf. It lists all admissible node sets of 70C(a) in both assignments of (w_4, w_3) and evaluates T0 to T3 at 60 digits.

*Confirms.* Every PASS line, then ALL PASS. PASS in D means that no admissible node set has T0 = T1 = T2 = T3 = 0, so (X5-0) is empty.

*Refutes.*
- FAIL in A or B reopens 70A or 70B.
- FAIL in C reopens the constants of 70C.
- FAIL in D means a node set passes all four tests. That would be a candidate structure, to be continued with columns 1 and T.

*Expected time.* Under one minute.

```python
import sympy as sp
import mpmath as mp

mp.mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

W, V, Y = sp.symbols('W V Y')

# ---------- A: Lemma 56.1 in the basis (1-t)^j (used by 70A) ----------
MA = sp.Matrix([[W, W**2, W**3],
                [W**2/2, W**3/3, W**4/4],
                [Y**2/2, Y**3/3, Y**4/4]])
rA = sp.simplify(MA.det()/(W**4*Y**2*(Y - W)**2))
print("  det(delta_w, I_w, I_y) / (W^4 Y^2 (Y-W)^2) =", rA, flush=True)
out("A: det(delta_w, I_w, I_y) = const * W^4 Y^2 (Y-W)^2, const != 0", rA.is_number and rA != 0)

# ---------- B: Theorem 70B ----------
m = sp.symbols('m')
e1 = m*W - Y**2/2
e2 = m*W**2 - Y**3/3
out("B1: position 9 forces Y = 3W/2", zero(e2 - W*e1 - Y**2*(3*W - 2*Y)/6))
Yv = sp.Rational(3, 2)*W
mv = sp.Rational(9, 8)*W
out("B2: a_{10,9} = 9 beta_9 W/(8 beta_10)", zero(e1.subs({Y: Yv, m: mv})) and zero(e2.subs({Y: Yv, m: mv})))
th = sp.simplify((mv*W**3 - Yv**4/4)/mv)
out("B3: theta k_10/beta_10 = -W^3/8", zero(th + W**3/8))
M1 = sp.Matrix([[W, Yv, W**2/2],
                [W**2, Yv**2, W**3/3],
                [W**3 + W**3/8, Yv**3, W**4/4]])
d1 = sp.factor(M1.det())
print("  det(stage 8 in T_a) =", d1, flush=True)
out("B4: det(stage 8 in T_a) = 3 W^7/64", zero(d1 - 3*W**7/64))
M2 = sp.Matrix([[W, Yv, -V**2/2],
                [W**2, Yv**2, -V**3/3],
                [W**3 + W**3/8, Yv**3, -V**4/4]])
d2 = sp.factor(M2.det())
print("  det(stage 8 off T) =", d2, flush=True)
out("B5: det(stage 8 off T) = -3 V^2 W^3 (2V-3W)^2/64", zero(d2 + 3*V**2*W**3*(2*V - 3*W)**2/64))

# ---------- C: column 7 at Y = 2W (70C(b)) ----------
b7, b9, b10, a107, a97, s7 = sp.symbols('b7 b9 b10 a107 a97 s7')
eq = []
for j in (1, 2, 3):
    extra = W**3*(W - V)/4 if j == 3 else 0
    eq.append(b10*a107*W**j + b9*a97*(2*W)**j - b7*V**(j + 1)/(j + 1)
              + s7*b10*(W**(j + 1)/(j + 1) + extra))
sol = sp.solve(eq, [a107, a97, s7], dict=True)[0]
out("C1: sigma_7 = b7 V^2 (2W-V)/(b10 W^3)", zero(sol[s7] - b7*V**2*(2*W - V)/(b10*W**3)))
out("C2: a_{10,7} = b7 V^2 (V-W)/(3 b10 W^2)", zero(sol[a107] - b7*V**2*(V - W)/(3*b10*W**2)))
out("C3: a_{9,7} = b7 V^2 (V-W)/(12 b9 W^2)", zero(sol[a97] - b7*V**2*(V - W)/(12*b9*W**2)))

# ---------- D: node sets and tests T0..T3 ----------
t, e0, e1s = sp.symbols('t e0 e1')
Pi6 = t*(t - 1)*(t - (1 - W))*(t - (1 - 2*W))*(t**2 + e1s*t + e0)
I = [sp.integrate(sp.expand(Pi6*t**j), (t, 0, 1)) for j in range(3)]
s = sp.solve(I[:2], [e0, e1s], dict=True)[0]
elim = sp.factor(sp.together(I[2].subs(s)))
num = sp.numer(elim)
print("  eliminant in W:", sp.factor(num), flush=True)
w = sp.symbols('w')
BI = 4704*w**6 - 17640*w**5 + 26852*w**4 - 21098*w**3 + 8932*w**2 - 1897*w + 152
print("  INFO: BI's sextic at w = 1 - W divides the eliminant:",
      sp.rem(sp.Poly(num, W), sp.Poly(sp.expand(BI.subs(w, 1 - W)), W)).is_zero, flush=True)
den0 = sp.denom(sp.together(s[e0]))
den1 = sp.denom(sp.together(s[e1s]))

def mpf(x):
    return mp.mpf(str(sp.N(x, 70)))

def tests(Wv, w4, w3):
    w2, w1 = 1 - 2*Wv, 1 - Wv
    nodes = [mp.mpf(0), w4, w3, w2, w1, mp.mpf(1)]
    A = mp.matrix(6, 6)
    rhs = mp.matrix(6, 1)
    for j in range(6):
        rhs[j] = mp.mpf(1)/(j + 1)
        for i in range(6):
            A[j, i] = nodes[i]**j
    be = mp.lu_solve(A, rhs)
    ex = max(abs(sum(be[i]*nodes[i]**j for i in range(6)) - mp.mpf(1)/(j + 1)) for j in (6, 7, 8))
    b1, bp, b7v, b9v, b10v, b12 = [be[i] for i in range(6)]
    heavy = min(abs(be[i]) for i in range(6)) > mp.mpf(10)**(-30)
    five = nodes[:5]
    def P5p(i):
        p = mp.mpf(1)
        for j in range(5):
            if j != i:
                p *= (five[i] - five[j])
        return p
    Vv, Pv = 1 - w3, 1 - w4
    Mm = mp.matrix(3, 3)
    rr = mp.matrix(3, 1)
    for j in (1, 2, 3):
        extra = Wv**3*(Wv - Vv)/4 if j == 3 else 0
        Mm[j - 1, 0] = b10v*Wv**j
        Mm[j - 1, 1] = b9v*(2*Wv)**j
        Mm[j - 1, 2] = b10v*(Wv**(j + 1)/(j + 1) + extra)
        rr[j - 1] = b7v*Vv**(j + 1)/(j + 1)
    x = mp.lu_solve(Mm, rr)
    a107v, a97v, s7v = x[0], x[1], x[2]
    hand = abs(s7v - b7v*Vv**2*(2*Wv - Vv)/(b10v*Wv**3)) < mp.mpf(10)**(-40)
    s9v = -4*b9v/b10v
    a109v = 4*Wv*b9v/b10v
    Qv = [mp.mpf(1), P5p(4)/(s9v*P5p(3)), P5p(4)/(s7v*P5p(2))]
    pts = [w1, w2, w3]
    Mq = mp.matrix(3, 3)
    rq = mp.matrix(3, 1)
    for i in range(3):
        rq[i] = Qv[i]
        for j in range(3):
            Mq[i, j] = pts[i]**j
    q = mp.lu_solve(Mq, rq)
    Q = lambda z: q[0] + q[1]*z + q[2]*z**2
    Rint = lambda z: q[0]*z**2/2 + q[1]*z**3/3 + q[2]*z**4/4
    sc0 = abs(q[0])*w4**2/2 + abs(q[1])*abs(w4)**3/3 + abs(q[2])*w4**4/4
    T = [Rint(w4)/sc0]
    Q4 = Q(w4)
    if abs(Q4) < mp.mpf(10)**(-30):
        T += [mp.mpf(1)]*3          # Q(w_4) = 0 contradicts mu != 0
    else:
        sp4 = P5p(4)/(Q4*P5p(1))
        a7p = Rint(w3)/(w4*Q4)
        a9p = (Rint(w2) - a97v*w3*Q(w3))/(w4*Q4)
        a10p = (Rint(w1) - a107v*w3*Q(w3) - a109v*w2*Q(w2))/(w4*Q4)
        for j in (1, 2, 3):
            extra = Wv**3*(Wv - Pv)/4 if j == 3 else 0
            terms = [b10v*a10p*Wv**j, b9v*a9p*(2*Wv)**j, b7v*a7p*Vv**j,
                     -bp*Pv**(j + 1)/(j + 1), sp4*b10v*(Wv**(j + 1)/(j + 1) + extra)]
            T.append(sum(terms)/sum(abs(z) for z in terms))
    return ex, heavy, hand, T

roots = list(dict.fromkeys(sp.Poly(num, W).real_roots()))
n_sets, survivors, all_exact, all_hand = 0, 0, True, True
tiny = mp.mpf(10)**(-25)
for r in roots:
    if abs(sp.N(den0.subs(W, r), 30)) < 1e-20 or abs(sp.N(den1.subs(W, r), 30)) < 1e-20:
        continue
    Wv = mpf(r)
    e0v, e1v = mpf(s[e0].subs(W, r)), mpf(s[e1s].subs(W, r))
    disc = e1v**2 - 4*e0v
    if disc <= mp.mpf(10)**(-30):
        print("  W =", mp.nstr(Wv, 15), ": companion nodes not real and distinct", flush=True)
        continue
    x1, x2 = (-e1v + mp.sqrt(disc))/2, (-e1v - mp.sqrt(disc))/2
    allnodes = [mp.mpf(0), x1, x2, 1 - 2*Wv, 1 - Wv, mp.mpf(1)]
    dmin = min(abs(allnodes[i] - allnodes[j]) for i in range(6) for j in range(i))
    if dmin < mp.mpf(10)**(-20):
        print("  W =", mp.nstr(Wv, 15), ": two nodes coincide", flush=True)
        continue
    for (w4, w3) in ((x1, x2), (x2, x1)):
        ex, heavy, hand, T = tests(Wv, w4, w3)
        n_sets += 1
        all_exact = all_exact and ex < mp.mpf(10)**(-40) and heavy
        all_hand = all_hand and hand
        dead = any(abs(z) > tiny for z in T)
        survivors += 0 if dead else 1
        print("  W =", mp.nstr(Wv, 15), " w4 =", mp.nstr(w4, 15), " w3 =", mp.nstr(w3, 15),
              " T0..T3 =", [mp.nstr(z, 8) for z in T], " ->", "dead" if dead else "SURVIVES", flush=True)

print("  admissible node sets (with assignment):", n_sets, flush=True)
out("D0: every node set is a degree-8 rule with six nonzero weights", all_exact and n_sets > 0)
out("D1: numerical column 7 agrees with the hand formula for sigma_7", all_hand)
out("D2: no admissible node set has T0 = T1 = T2 = T3 = 0 ((X5-0) and every five-node leaf empty)",
    survivors == 0)
print("ALL PASS" if ok_all else "SOME FAIL (a survivor in D2 is a candidate structure)", flush=True)
```


---

<!-- session 71, 2026-12-11 15:26, 14 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BU were not given to me, so (X5-0) still waits for BU.

- **R.** Lemma 70.1, Theorems 70A and 70B and the constants of 70C(b) are re-derived and stand.
- **E, leaf L-α3Z, sub-leaf M = 0, |Z′| = 3** (first work on this leaf beyond its frame): **empty by hand proof except one residual (X3Z)** (Theorem 71A).
  - Write U for the eight stages off Z′ below 12, G for the U-stages at the node γ that carries q = Ae_2 on the weighted stages, and ν_U for the number of node values on U.
  - N_5 is exactly the space of zero-node-sum rows on U that kill q, and ν_U ∈ {5, 6}.
  - ν_U = 6 is empty. ν_U = 5 with two q-values on G is empty. Z′ = {2, 3, f} is empty in every pattern.
  - **(X3Z):** Z′ = {2, 3, 4} or {2, 4, 6}; ν_U = 5; q takes at least three values on G; G has nonzero total weight and γ ≠ 1; the second stage g_2 of G lies above the second-highest heavy class off G.
- **New tool (Lemma 71.1, weighted fold).** A same-node class K folds as one class when Σ_K b_t a_t ≡ β_K a*_K mod 𝒩 for some row a*_K. The rows of K need not agree modulo 𝒩. For G the row a* is a "virtual stage with q = 0" built from two rows.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, Script BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | **empty except (X3Z)** | **71.1, 71.2, 71A**; 49A |
| L-α3Z, M = 0: Z = {1, 2}; \|Z′\| = 2; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 70.1, 70A, 70B, 70C(b). I could not check T0 to T3 of 70C beyond the form of their derivation.
- **[PROOF; D(1) only]** Lemma 71.1 and its top-two corollary (TT).
- **[PROOF, given 13A, the (α3) data for T = {2}, 49A]** Lemma 71.2:
  - T = {2}, and Z′ is {2, 3, 4}, {2, 3, f} or {2, 4, f};
  - 𝒩_0 := {rows of 𝒩 vanishing on Z′} = N_5, of dimension 2;
  - ν_U ∈ {5, 6}, and N_5 = {zero-node-sum rows on U killing q};
  - Σ_G b_i q_i = Σ_G b_i q_i² = 0.
- **[PROOF, given 71.2, Lemma 56.1, Fang's Lemma 6]** Theorem 71A, items (1) to (5).
- **[PROOF, rows only]** Proposition 71B: in the two surviving patterns f = 6; and the shape of Δ_2 in (X3Z).
- No count of unknowns against equations for (X3Z) was derived.

**Where 12 stages is used.** In dim 𝒩 = 3 (13A), dim N_5 = 2 (49A), and |U| = 8.

**Resting on.** Hand proofs, cited and not visible to me:
- 13A;
- the (α3) data for T = {2}: D_4 = span(e_2, q, cq), Y_3 = u²/2, Y_4 = −2u², c_4 = c_5 = 2u, q_4 ≠ q_5, Aq = (u − c)q, q_f ≠ 0 (sessions 4, 24–27, 31);
- 49A: N_5 ⊂ 𝒩, dim N_5 = 2, q_12 = 0;
- Lemma 56.1 (Script BH); Fang's Lemma 6.

Lemma 49.1 is not used: the rank on Z′ is proved directly in 71.2.

**"New".** Lemma 71.1 and Theorem 71A are not in the sources named in the brief.

**Agenda.**
- R: settled through 70C. 71.1, 71.2, 71A and 71B are unread.
- A, B, C, D, D2: settled.
- E: in progress.
  - L-W4 is empty except (X5-0), which waits for Script BU.
  - L-α3Z with M = 0, |Z′| = 3 is empty except (X3Z).
  - Open: the other L-α3Z sub-leaves, L-L2, L-K, L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about 10 sessions after this one).
- 72: (X3Z); then M = 0, |Z′| = 2, case (b).
- 73: |Z′| = 2 case (a), and |Z′| = 4 to 6.
- 74–75: L-L2, L-K, L-M1m3.
- 76–77: F. 78: H. 79: G. 80–81: buffer and final G.

**Where session 72 should start.**
1. Referee 71.1, 71.2 and 71A (short).
2. (X3Z), with the fold of 71A(3). Every column class L satisfies F_L = ν̂_LΨ with one functional Ψ, and a*_G lives on columns below g_2.
   - Read the columns O_1, O_2 and G, where O_1 > O_2 are the two highest heavy classes off G.
   - Add the un-merged columns g ∈ G: F_g = θ_gΨ_1 + ν_gΨ_2.
   - Add the relation N_5·A ⊂ 𝒩. In (R3) this is a_{j′} − a_j = xθ.
   - Add the rigid rows: stage 6 in pattern (i) has Y_6 = P(γ); row 7 is fixed by c_7 when q_7 = 0.
   - Give the count first.
3. M = 0, |Z′| = 2, case (b) of 49C has the same frame: U has nine stages and μ sits on two node values. Lemma 71.2 should transfer with dim 𝒩_0 = 3 − rank(𝒩|Z′).

```json
{"session": 71, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with three zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2} plus two of {3,4,f}, q = A e_2 carried on the weighted stages by one node gamma): empty by hand proof except one residual (X3Z) (Theorem 71A). Frame (Lemma 71.2): with U the eight stages off Z' below 12, the rows of N_4^0 vanishing on Z' are exactly N_5 (dimension 2), U has 5 or 6 node values, and N_5 = zero-node-sum rows on U that kill q. Tool (Lemma 71.1, weighted fold): a same-node class K folds as one class as soon as sum_K b_t a_t = beta_K a*_K modulo N_4^0; for the gamma-class G the row a* is a virtual stage with q = 0 built from two rows. Then the fold of N_4^0 is one-dimensional and the two top heavy classes contradict the independence of delta_w, I_w, I_y. Empty: six node values on U; five node values with two q-values on G; Z' = {2,3,f} in every pattern (there G contains stages 4, 5 and a* lives on columns <= 4). Residual (X3Z): Z' = {2,3,4} or {2,4,6}, five node values on U, at least three q-values on G, G heavy, gamma != 1, and the second stage of G above the second-highest heavy class off G; rows give f = 6 in both patterns. Session 70 (70.1, 70A, 70B, constants of 70C) refereed, stands. (X5-0) of L-W4 still waits for Script BU. Nothing run; Script BV checks the algebra.",
 "status": {"R": "settled through 70C; 71.1, 71.2, 71A, 71B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0, |Z'| = 3 empty except residual (X3Z); open: other L-alpha3Z sub-leaves, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: residual (X3Z) of L-alpha3Z by the weighted fold (columns O_1, O_2, G and the un-merged G-columns), then M = 0, |Z'| = 2 case (b) with the same frame",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 70.1 [CHECKED].**
- Δ_2(11) = b_11(1 − c_11)²/2 follows from D(1) in column 11.
- For ν = 6 the generator of R has six nonzero entries and does not kill c⁵, so Δ_2 = sε_T. This contradicts Δ_2(11) ≠ 0.
- (F): rows g and 11 contribute (b_g + b_11)φ(w)a_g + b_11φ(w)k. I recomputed it, also for g ∈ {9, 10}, where the class {g, 11} has representative g and k̂ = k_g.

**Theorem 70A [CHECKED].**
- Step 1: Ann_T(𝔽) = ℝε_T, so N_5 ∩ 𝒩 ⊂ span(ε_T, ε).
- Step 2: Δ_2A = βk − sh, and column 11 removes ε.
- Step 3: for 10 ∉ T, the fold on φ_1 gives k_10 ≠ 0, also when g = 10, while column 10 of (2) gives βk_10 = 0. For 10 ∈ T, a_{11,10} = 0 makes stage 10 unused.
- Step 4: h has zero entries in columns 10 and 11, so h ∉ span(ε, ε_T) unless rows 10 and t_1 coincide.
- Step 5: the two highest off-T stages below 10 are heavy and have no U-row above them.

**Theorem 70B [CHECKED].**
- τ_a³ = τ³ − τ_b³ ∈ D_6, because τ_b³ ∈ ℝ^{T_b} ⊂ D_5. So ℝ^T ⊂ D_6.
- (c − a)∘k ∈ R with zero entry at stage 11, so it vanishes.
- Position 9: Y²/(2W) = Y³/(3W²) gives Y = 3W/2.
- ϑk_10/β_10 = −W³/8, from (9/8 − 81/64).
- I expanded the 3×3 determinant for stage 8 off T by hand: −27V²W⁵/64 + 9V³W⁴/16 − 3V⁴W³/16 = −3V²W³(3W − 2V)²/64. Setting V → W with the sign of the column flipped gives 3W⁷/64.

**Theorem 70C(b) [CHECKED].** With u = V/W the three column-7 equations give σ(2 − u) = β′u²(2 − u)², b = β′u²(u − 1)/12 and a = β′u²(u − 1)/3. Θ = −W³/4 is 69B's constant at Y = 2W.

No error found.

## 3. Work

### 3.1 Lemma 71.1 (weighted fold) [PROOF; D(1) and c_12 = 1 only]

Notation as in session 70:
- 𝒬 is the space of cubics vanishing at 1; I_y(φ) = ∫_y^1 φ;
- 𝒩 is the space of rows of N_4 vanishing at stage 12;
- Δ_φ(i) = Σ_{t ≤ 11} b_tφ(c_t)a_{ti} − b_iI_{c_i}(φ), which lies in 𝒩 for φ ∈ 𝒬.

**Statement.** Partition the stages 1..11 into equal-node classes, with β_K = Σ_K b_t. Suppose every class K has a row a*_K with Σ_{t∈K} b_ta_t − β_Ka*_K ∈ 𝒩. Then for every φ ∈ 𝒬 the vector

  F_L(φ) := Σ_K β_Kφ(c_K)â*_{K,L} − β_LI_{c_L}(φ)  (a hat is a sum over the columns of L)

lies in the fold of 𝒩, the space of class sums of 𝒩.

**Proof.** Σ_t b_tφ(c_t)a_t = Σ_K φ(c_K)(β_Ka*_K + n_K) with n_K ∈ 𝒩. Subtract b∘I_c(φ) and take class sums; Δ_φ ∈ 𝒩. ∎

A class is *ordinary* if all its differences e_t − e_{t′} lie in N_5. Then a_t − a_{t′} ∈ 𝒩, and a*_K is the row of its lowest stage. A class is *heavy* if β_K ≠ 0.

**(TT) [PROOF].** Let the fold of 𝒩 be ℝν̂. Let H_1, H_2 be heavy classes at distinct nodes ≠ 1. Suppose â*_{K,H_1} = 0 for every heavy K off node 1, and â*_{K,H_2} = 0 for every such K ≠ H_1. Then no such method exists.

*Proof.* −β_1I_{c_1} = ν̂_1Ψ and β_1â*_{12}δ_{c_1} − β_2I_{c_2} = ν̂_2Ψ. So I_{c_2} ∈ span(δ_{c_1}, I_{c_1}), against Lemma 56.1. ∎

### 3.2 Setting and Lemma 71.2 (frame)

**Setting (H3).** c_12 = 1, D(1), M = 0, m = 1 (shape (α3)), |Z′| = 3.

Cited data, with x = c_2, u = c_3, q = Ae_2, Y = x·q:
- stages 3 and 4 and the stage f are off T, with nodes u, 2u and c_f ∉ {0, u, 2u}, and q_3q_4q_f ≠ 0;
- D_4 = span(1_T, η, c∘η);
- for T = {2}: Y_3 = u²/2, Y_4 = −2u², c_5 = 2u, q_4 ≠ q_5, Aq = (u − c)∘q, and Ac² = c³/3 + κq off stage 2 with κ = x² − 2xu/3;
- 49A: N_5 ⊂ 𝒩, dim N_5 = 2, q_12 = 0.

**Lemma 71.2 [PROOF, given the cited data and 13A].**

(a) T = {2}; q restricted to the weighted stages is nonzero and lives on one node value γ. Z′ is one of:
- (i) {2, 3, 4}, with γ = c_f;
- (ii) {2, 3, f}, with γ = 2u;
- (iii) {2, 4, f}, with γ = u.

In (i) and (iii), q_5 = 0.

(b) Let U be the eight stages off Z′ below 12 (stage 1 included) and G = {i ∈ U : c_i = γ}. Then 𝒩_0 := {ρ ∈ 𝒩 : ρ|_{Z′} = 0} = {rows on U killing P_4(c) and q} has dimension 2, and **𝒩_0 = N_5**. So 𝒩 = N_5 ⊕ ℝν with ν alive on Z′.

(c) ν_U ∈ {5, 6}, and N_5 = {zero-node-sum rows on U that kill q}.
- For ν_U = 6, q is constant on G.
- For ν_U = 5, q is not constant on G.

(d) Σ_G b_iq_i = Σ_G b_iq_i² = 0.

*Proof.*

(a)
- W_4 = span(q, cq)|_J when T = {2}; in general it is span(η, cη)|_J.
- If q vanished on J, then 2, 3, 4, f ∈ Z′, which is four stages.
- If q|_J met two node values, then (c − γ_1)(c − γ_2)q ∈ D_5 would be nonzero and supported on Z′∖T.
- More directly: the three stages 3, 4, f carry η on three distinct nodes. I use the route through 49C: dim W_4 = 1 for |Z′| = 3, so q|_J sits on one node, and at most one of 3, 4, f is weighted.
- With 2 ∈ T ⊂ Z′ and 3, 4, f ∉ T, this gives T = {2} and the three patterns.
- Stage 5 is weighted at node 2u in (i) and (iii), where γ ≠ 2u. So q_5 = 0 there.

(b)
- A row on U that kills P_4(c) and q kills E_4 = P_4(c) + span(e_2, q, cq), because cq = γq on U.
- *Rank on Z′.* Let v = p(c) + αe_2 + w(c)q ∈ E_4 vanish off Z′. For deg r ≤ 4, 0 = b·(r(c)∘v) = ∫rp, so p = 0. Then w(γ) = 0 on G. So E_4 ∩ ℝ^{Z′} = span(e_2, (c − γ)q), and rank(N_4|_{Z′}) = 3 − 2 = 1.
- κ_4 = b∘K(c) − e_1 ∈ N_4 is dead on Z′ and has κ_4(12) = 5b_12 ≠ 0. So N_4 = 𝒩 ⊕ ℝκ_4 and rank(𝒩|_{Z′}) = 1. Hence dim 𝒩_0 = 2.
- Rows of N_5 kill e_2, (c − γ)q and c(c − γ)q. All three lie in D_5 and are supported on Z′. The last two span ℝ^{Z′∖{2}}, because the two stages there carry q ≠ 0 at distinct nodes ≠ γ. So N_5 ⊂ 𝒩_0, and the dimensions agree.

(c)
- The rows on U killing P_4(c) form a space of dimension 8 − min(ν_U, 5). Intersecting with q^⊥ must leave dimension 2, so ν_U ≥ 5.
- N_5 also kills c⁵.
- ν_U = 8: b·q = 0 needs two U-stages at node γ.
- ν_U = 7: the measure with weights 1/Π_6′ on the six nodes ≠ γ lies in 𝒩_0 = N_5, but its c⁵-moment is 1.
- ν_U = 6: the rows killing P_5(c) are the zero-node-sum rows, a space of dimension 2. So all of them lie in N_5 and kill q.
- ν_U = 5: the zero-node-sum rows have dimension 3, and N_5 is the part killing q.

(d) These are b·q = 0 and b·(q∘q) = 0 (degree 6), with q_12 = 0. ∎

### 3.3 Theorem 71A

**Statement.** Under (H3):

1. ν_U = 6 is empty.
2. ν_U = 5 with exactly two q-values on G is empty.
3. Let ν_U = 5 with at least three q-values on G. Let g_1 = min G, and g_2 the lowest G-stage with q ≠ q_{g_1}. Let O_1 > O_2 be the two highest representatives of heavy classes off G with node ≠ 1. The case is empty if β_G = 0, or γ = 1, or q_{g_1} = 0, or g_2 < O_2.
4. Pattern (ii) is empty.
5. So the sub-leaf is empty except **(X3Z)**: pattern (i) or (iii), ν_U = 5, |G| ∈ {3, 4}, at least three q-values on G, β_G ≠ 0, γ ≠ 1, g_2 > O_2.

**Proof [PROOF].**

*Heavy count.* Order 9 needs at least five node values with nonzero total weight. They lie among the U-nodes and the node 1.

*(1)*
- By 71.2(c) every node class of U is ordinary, and the fold of N_5 is 0. So the fold of 𝒩 is ℝν̂.
- q is constant and nonzero on G and Σ_G bq = 0, so G is light.
- At least three heavy classes sit at distinct nodes ≠ 1. The two with the highest representatives satisfy (TT), since representative rows are triangular.

*(2)*
- Split G into its two q-level sets G_1, G_2 and keep the other node classes.
- Every class is ordinary. A zero-node-sum row killing q has class sums x_1 + x_2 = 0 and x_1q^{(1)} + x_2q^{(2)} = 0, so its fold is 0.
- 71.2(d) gives β_1q^{(1)}(q^{(1)} − q^{(2)}) = 0. So β_rq^{(r)} = 0 for both r, and at most one of G_1, G_2 is heavy.
- Heavy classes therefore sit at distinct nodes, and (TT) applies to the top two off node 1.

*(3)*
- Fold by the five node classes of U; the fold of N_5 is 0.
- Classes off G are ordinary, since q = 0 there.
- For G take σ on G with Σσ = 1 and σ·q = 0. Then b|_G − β_Gσ is a zero-sum row killing q, so it lies in N_5, and (b|_G − β_Gσ)A ∈ 𝒩. Hence a*_G = σA.
- If q_{g_1} = 0, take σ = e_{g_1}; G is then triangular like an ordinary class.
- Otherwise take σ = (q_{g_2}e_{g_1} − q_{g_1}e_{g_2})/(q_{g_2} − q_{g_1}); a*_G lives on columns < g_2.
- If β_G = 0 or γ = 1, G contributes no row. In both cases at least three heavy classes off G sit at distinct nodes ∉ {1, γ}.
- If g_2 < O_2, then â*_{G,O_1} = â*_{G,O_2} = 0.
- In each case (TT) applies to O_1, O_2.

*(4)*
- In (ii), G ⊃ {4, 5} with q_4 ≠ q_5.
- ν_U = 6 would make e_4 − e_5 kill q.
- For ν_U = 5 take σ on {4, 5}; a*_G lives on columns ≤ 4.
- The classes off G have representatives in {1} ∪ {6, …, 11}. At least three are heavy off node 1, so O_2 ≥ 6 > 5.
- (TT) applies, whatever the number of q-values.

*(5)* collects (1) to (4). In (i) and (iii), q_{g_1} ≠ 0, since g_1 is f or 3. ∎

### 3.4 Proposition 71B (rows; data for (X3Z)) [PROOF, rows only, given the cited data]

Put π = t(t − u)(t − 2u) and P = −t²(t − 2u)/(2u).

**(a) (E_0) holds for every i ≥ 3 in any leaf with T = {2}:**

  Σ_{j ≥ 6} a_{ij}π(c_j) = (u/2)(c_i − 2u)(Y_i − P(c_i)).

*Proof.* Aπ(c) − G_0(c) ∈ D_4, with G_0 = ∫_0^t π = t²(t − 2u)²/4. Columns 1, 3, 4, 5 drop out, and column 2 is absorbed in the q-part. Rows 4 and 5 (q_4 ≠ q_5) and row 3 fix the q-coefficient as (xu/2)(c − 2u). ∎

**(b) Row 5 in (i) and (iii)** (q_5 = 0): a_53 = 4u/3 and a_54 = u/3.

**(c) In (i) and (iii), f = 6.**
- Row 6 of (E_0) has an empty left side, so c_6 = 2u or Y_6 = P(c_6).
- If stage 6 is weighted with q_6 = 0, then c_6 ∈ {0, 2u}. Stage order 2, d_3 and Aq have determinant −2u³q_4 ≠ 0 in (a_63, a_64, a_65), and they give row 6 = row 1 or row 6 = row 5.
- If stage 6 is weighted with q_6 ≠ 0, then c_6 = γ.
  - In (i) this is f = 6, with Y_6 = P(γ).
  - In (iii) it gives c_6 = u and Y_6 = P(u) = Y_3, and the same three equations give row 6 = row 3.
- Equal rows contradict Fang's Lemma 6. So in (iii) stage 6 has zero weight, and it is f.

Hence U = {1, 5, 6, …, 11} with g_1 = 6 in (i), and U = {1, 3, 5, 7, …, 11} with g_1 = 3 in (iii).

**(d) Δ_2 in (X3Z).** Δ_2 ∈ N_5 and Δ_2·(q∘q) = 0. Let i* be the highest weighted stage with node ≠ 1; then Δ_2(i*) = b_{i*}(1 − c_{i*})²/2 ≠ 0.
- **(R3)** |G| = 3 with three q-values; U∖G has one same-node pair {j, j′}.
  - Δ_2 = y(e_j − e_{j′}), because θ·q² ≠ 0 for θ ⊥ (1, q) on G.
  - i* = j′, and a_{j′} − a_j = xθ with x ≠ 0. So G lies below j′.
- **(R4)** |G| = 4 and the four other U-stages are simple. With four q-values, Δ_2 is a multiple of the row on G orthogonal to 1, q, q², so i* = max G.

## 4. Computations to run

**Script BV (session 71).**

*Purpose.* It checks the algebra used in 71.2, 71A and 71B. It decides nothing, since the proofs are by hand.
- A: rows 3 to 6 (71B (b), (c)) and the constants of (E_0).
- B: the dimension counts of 71.2(c) on exact random node patterns, and the c⁵-moment of the six-node measure.
- C: θ·q² as a product of differences; the weight lemma of 71A(2); the virtual row σ; Lemma 56.1.

*Confirms.* Every PASS line, then ALL PASS.

*Refutes.*
- FAIL in A reopens 71B(c), that is f = 6 in the patterns (i) and (iii).
- FAIL in B reopens 71.2(c).
- FAIL in C reopens 71A (2) to (4).

*Expected time.* A few seconds.

```python
import sympy as sp
import random

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

x, u, t, q5 = sp.symbols('x u t q5')
q3, q4 = u**2/(2*x), -2*u**2/x
kap = x**2 - 2*x*u/3

# ---------- A: rows ----------
out("A1 row 3: d_3 gives kappa = x^2 - 2xu/3", zero(x**2*q3 - u**3/3 - kap*q3))
a43 = 4*u
out("A2 row 4: stage order, d_3, Aq with a_43 = 4u",
    zero(x*q4 + u*a43 - 2*u**2) and zero(x**2*q4 + u**2*a43 - sp.Rational(8, 3)*u**3 - kap*q4)
    and zero(a43*q3 + u*q4))
a3, a4, a5 = sp.symbols('a3 a4 a5')
def row_eqs(ci, qi, q5v, with5=True):
    s5 = a5 if with5 else 0
    return [x*qi + u*a3 + 2*u*(a4 + s5) - ci**2/2,
            x**2*qi + u**2*a3 + 4*u**2*(a4 + s5) - ci**3/3 - kap*qi,
            a3*q3 + a4*q4 + s5*q5v - (u - ci)*qi]
e5 = row_eqs(2*u, 0, 0, with5=False)
s5 = sp.solve([e5[0], e5[2]], [a3, a4], dict=True)[0]
out("A3 row 5 (q_5 = 0): a_53 = 4u/3, a_54 = u/3, d_3 holds",
    zero(s5[a3] - 4*u/3) and zero(s5[a4] - u/3) and zero(e5[1].subs(s5)))
M = sp.Matrix([[u, 2*u, 2*u], [u**2, 4*u**2, 4*u**2], [q3, q4, q5]])
out("A4 det of the row-6 system = 2u^3 (q_5 - q_4)", zero(M.det() - 2*u**3*(q5 - q4)))
s = sp.solve(row_eqs(2*u, 0, 0), [a3, a4, a5], dict=True)[0]
out("A5 row 6 at node 2u, q_6 = q_5 = 0: equals row 5",
    zero(s[a3] - 4*u/3) and zero(s[a4] - u/3) and zero(s[a5]))
s = sp.solve(row_eqs(0, 0, q5), [a3, a4, a5], dict=True)[0]
out("A6 row 6 at node 0, q_6 = 0: zero row", all(zero(s[v]) for v in (a3, a4, a5)))
s = sp.solve(row_eqs(u, q3, 0), [a3, a4, a5], dict=True)[0]
out("A7 row 6 at node u, q_6 = q_3, q_5 = 0: equals row 3", all(zero(s[v]) for v in (a3, a4, a5)))
pi = t*(t - u)*(t - 2*u)
G0 = sp.integrate(sp.expand(pi), (t, 0, t))
P = -t**2*(t - 2*u)/(2*u)
out("A8 G_0 = t^2 (t-2u)^2/4 = -(u/2)(t-2u) P", zero(G0 - t**2*(t - 2*u)**2/4) and zero(G0 + (u/2)*(t - 2*u)*P))
L = (x*u/2)*(t - 2*u)
out("A9 row 3 fixes the q-coefficient; P(u) = u^2/2 = Y_3",
    zero(G0.subs(t, u) + L.subs(t, u)*q3) and zero(P.subs(t, u) - u**2/2))

# ---------- B: dimension counts on U (8 stages) ----------
random.seed(71)
def dimR(nodes, deg):
    V = sp.Matrix([[sp.Rational(c)**j for c in nodes] for j in range(deg + 1)])
    return len(nodes) - V.rank()
okB = True
for trial in range(3):
    base = random.sample(range(1, 40), 8)
    base = [sp.Rational(b, 41) for b in base]
    pats = {8: base,
            7: base[:7] + [base[0]],
            6: base[:6] + [base[0], base[1]],
            5: base[:5] + [base[0], base[0], base[1]],
            4: base[:4] + [base[0], base[0], base[1], base[2]]}
    want4 = {8: 3, 7: 3, 6: 3, 5: 3, 4: 4}
    want5 = {8: 2, 7: 2, 6: 2, 5: 3, 4: 4}
    for nu, nodes in pats.items():
        okB = okB and dimR(nodes, 4) == want4[nu] and dimR(nodes, 5) == want5[nu]
    six = base[:6]
    mom = []
    for j in range(6):
        tot = 0
        for i in range(6):
            d = 1
            for l in range(6):
                if l != i:
                    d *= (six[i] - six[l])
            tot += six[i]**j/d
        mom.append(tot)
    okB = okB and mom[:5] == [0]*5 and mom[5] == 1
out("B1 dim of rows on U killing P_4 / P_5: (3,3,3,3,4) / (2,2,2,3,4) for nu_U = 8..4; "
    "six-node measure kills P_4 and has c^5-moment 1", okB)

# ---------- C: small linear algebra ----------
p1, p2, p3 = sp.symbols('p1 p2 p3')
theta = [p2 - p3, p3 - p1, p1 - p2]
qs = [p1, p2, p3]
out("C1 theta kills 1 and q; theta.q^2 = (p1-p2)(p1-p3)(p2-p3)",
    zero(sum(theta)) and zero(sum(a*b for a, b in zip(theta, qs)))
    and zero(sum(a*b**2 for a, b in zip(theta, qs)) - (p1 - p2)*(p1 - p3)*(p2 - p3)))
Mw = sp.Matrix([[p1, p2], [p1**2, p2**2]])
out("C2 weight lemma: det = p1 p2 (p2 - p1)", zero(Mw.det() - p1*p2*(p2 - p1)))
sig = [p2/(p2 - p1), -p1/(p2 - p1)]
out("C3 virtual row: sum sigma = 1, sigma.q = 0", zero(sum(sig) - 1) and zero(sig[0]*p1 + sig[1]*p2))
W, Y = sp.symbols('W Y')
MA = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Y**2/2, Y**3/3, Y**4/4]])
r = sp.simplify(MA.det()/(W**4*Y**2*(Y - W)**2))
out("C4 Lemma 56.1: det(delta_w, I_w, I_y) = const * W^4 Y^2 (Y-W)^2, const != 0", r.is_number and r != 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 72, 2026-12-11 15:44, 17 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BV were not given to me, so (X5-0) of L-W4 still waits for BU.

- **R.** Lemmas 71.1 and 71.2, Theorem 71A and Proposition 71B are re-derived and stand (two wording remarks, no consequence).
- **E, leaf L-α3Z, sub-leaf M = 0, |Z′| = 3: the residual (X3Z) is cut in two.**
  - **Pattern (i), Z′ = {2, 3, 4}: empty by hand proof (Theorem 72A).** Rows 6 and 7 force stage 7 onto the node γ of stage 6 with q_7 ≠ q_6. The virtual row of the γ-class G then lives on columns ≤ 6, and both high off-G classes are heavy, so the top-two argument (TT) of session 71 applies.
  - **Pattern (iii), Z′ = {2, 4, 6}: reduced to two unknowns against four polynomial equations (Theorem 72B).** Stage 7 sits at the node y of the zero-weight stage 6 with q_7 = 0. The pair (u, y) satisfies 38C's equation (S1), and the fifth U-node is n = (3u − 1)/2. The six values 0, u, 2u, y, n, 1 must carry a degree-8 rule (S2). **Script BW decides; I do not know its outcome.**
- **New tool (Lemma 72.2, ℓ-lemma).** For a cubic φ vanishing at 1 with deg φ ≤ 2, Δ_φ ∈ N_5. So modulo N_5 the column identity sees φ only through its t³-coefficient ℓ(φ). In this leaf this gives the fold (★), with no virtual row.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3, Z′ = {2,3,f} or {2,3,4} | **empty: proof** | 71A, **72A** |
| L-α3Z, M = 0, \|Z′\| = 3, Z′ = {2,4,6} | **2 unknowns, 4 equations; Script BW** | 71A, 71B, **72B** |
| L-α3Z, M = 0: Z = {1,2}; \|Z′\| = 2; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 71.1, (TT), 71.2 (a)–(d), 71A (1)–(5), 71B (a)–(d).
- **[PROOF, rows only, given the (α3) data for T = {2} and dim N_5 = 2]** Lemma 72.1, in patterns (i) and (iii):
  - D_5 = span(e_2, q·P_2(c), cD(c)) and D(2u) ≠ 0;
  - (E2) holds, in the form X(v) = 0;
  - in (i): c_7 = c_6 = γ and q_7 ≠ q_6;
  - in (iii): c_7 = c_6 = y, q_7 = 0, a_76 = G_0(y)/π(y), and 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²).
- **[PROOF, given 71.2, Lemma 56.1, Fang's Lemma 6]** Theorem 72A: pattern (i) is empty.
- **[PROOF; D(1) only]** Lemma 72.2 and the fold (★).
- **[PROOF of the reduction; decision NEEDS COMPUTATION]** Theorem 72B: in pattern (iii) no U-stage has node 1; the classes at 2u, y, n and u are heavy; n = (3u − 1)/2; (S1) and (S2) hold.
- **Count for pattern (iii):** unknowns u, y; equations (S1) and three in (S2); overdetermined by two. (S2) alone is three equations, linear in y.
- **[CONJECTURE]** BW finds no admissible pair, so the sub-leaf M = 0, |Z′| = 3 is empty.
- **[SKETCH]** Remark 72.3: D_6 in (X3Z), for use if BW leaves a pair.

**Where 12 stages is used.** In dim 𝒩 = 3, dim N_5 = 2 and |U| = 8, through 71.2.

**Resting on.** Hand proofs, cited and not visible to me:
- 13A;
- the (α3) data for T = {2}: D_4 = span(e_2, q, cq), d_3 = κq, Aq = (u − c)q, Y_3 = u²/2, Y_4 = −2u², c_4 = c_5 = 2u;
- 49A: dim N_5 = 2, N_5 ⊂ 𝒩, q_12 = 0;
- Lemma 56.1 (Script BH ran); Fang's Lemma 6.

The fact "no five-node rule of degree 8 contains 0 and 1" is proved in 3.2.

**"New".** 72.1, 72A, 72.2 and 72B are not in the sources named in the brief.

**Agenda.**
- R: settled through 71B. Sessions 72's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress.
  - L-W4 is empty except (X5-0), which waits for BU.
  - L-α3Z with M = 0, |Z′| = 3 is empty except pattern (iii), which waits for BW.
  - Open: the other L-α3Z sub-leaves, L-L2, L-K, L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about nine sessions after this one).
- 73: M = 0, |Z′| = 2, case (b), then case (a).
- 74: |Z′| = 4 to 6, and Z = {1, 2}.
- 75–76: L-L2, L-K, L-M1m3.
- 77: F. 78: H. 79: G. 80–81: buffer and final G.

**Where session 73 should start.**
1. Referee 72.1, 72A, 72.2 and 72B (short). The point to check hardest is n = (3u − 1)/2, because BW's verdict rests on it.
2. M = 0, |Z′| = 2, case (b) of 49C: T = {2}, exactly one of 3, 4, f has zero weight, and μ = b∘q sits on two node values with zero node sums.
   - Transfer 71.2 with nine U-stages and dim 𝒩_0 = 3 − rank(𝒩|Z′).
   - Lemma 72.1's method applies wherever q_5 = 0: X(v) = 0 makes stage 7 share the node of stage 6 or copy a lower row.
   - Lemma 72.2 holds unchanged. The class whose lowest stage is highest gives a relation of the form 1 − γ = (2/3)(1 − n) whenever only one other class lies above it.
3. If BW leaves a pair: rows 8 and 9 of pattern (iii) with Remark 72.3, on the model of 54A and 63A.

```json
{"session": 72, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with three zero-weight stages besides stage 1: residual (X3Z) cut in two. Pattern Z' = {2,3,4} is empty by hand proof (Theorem 72A): the commutator defect X(v), v = pi(c) - pi(x)e_2, vanishes (D_5 = span(e_2, q P_2(c), cD(c)), D(2u) != 0), so stage 7 sits at the node gamma of stage 6 with q_7 != q_6, else row 7 copies row 1, 5 or 6; the virtual row of the gamma-class then lives on columns <= 6, both off-G classes above stage 7 are heavy (a five-node degree-8 rule cannot contain 0 and 1), and the top-two argument of session 71 applies. Pattern Z' = {2,4,6} is reduced to two unknowns against four equations (Theorem 72B): stage 7 sits at the node y of the zero-weight stage 6 with q_7 = 0, so 8u^4 D(y) = D(2u) y^2 (3y^2 - 15uy + 20u^2) (38C's equation); new l-lemma (Delta_phi lies in N_5 for phi of degree <= 2, so modulo N_5 the column identity sees only the t^3-coefficient) gives the fifth node n = (3u-1)/2; the six values 0, u, 2u, y, n, 1 must carry a degree-8 rule, three equations linear in y. Script BW decides; outcome unknown. Session 71 (71.1, 71.2, 71A, 71B) refereed, stands. (X5-0) of L-W4 still waits for Script BU. Nothing run.",
 "status": {"R": "settled through 71B; 72.1, 72A, 72.2, 72B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0, |Z'| = 3 empty except pattern Z' = {2,4,6}, reduced to 4 equations in (u, y) (Script BW pending); open: other L-alpha3Z sub-leaves, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-alpha3Z, M = 0, |Z'| = 2, case (b) then case (a), with the frame of 71.2, the row lemma 72.1 and the l-lemma 72.2",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 71.1 and (TT) [CHECKED].**
- For φ ∈ 𝒬 the row b∘φ(c)A − b∘I_c(φ) kills E_4, because both pairings have degree ≤ 8 and equal ∫pΦ. Stage 12 drops from the sum since φ(1) = 0.
- (TT): F_{H_1} = −β_1I_{c_1} forces Ψ ∝ I_{c_1}. Then F_{H_2} puts I_{c_2} in span(δ_{c_1}, I_{c_1}), against 56.1.

**Lemma 71.2 [CHECKED].**
- (a) dim W_4 = 1 by 49C, so q|_J sits on one node. The two abandoned sentences in its proof are not needed.
- (b) E_4 ∩ ℝ^{Z′} = span(e_2, (c − γ)q) by pairing with b∘r(c), deg r ≤ 4. So rank(N_4|Z′) = 1, and κ_4 is dead on Z′ with κ_4(12) = 5b_12. N_5 kills e_2, (c − γ)q and c(c − γ)q, which span ℝ^{Z′}.
- (c) I recounted ν_U = 8, 7, 6, 5: dimensions 8 − min(ν_U, 5) and 8 − min(ν_U, 6).
- (d) q∘q has degree 6 and interpretation 0.

**Theorem 71A [CHECKED], items (1) to (5).**
- (2): β_1q^{(1)} = β_2q^{(2)} = 0 with q^{(1)} ≠ q^{(2)}, so at most one level set is heavy.
- (3), (4): b|_G − β_Gσ ∈ N_5, so a*_G = σA.
- Wording remark on (3): when q_{g_1} = 0, (TT) must be applied to the two highest heavy classes with G included (representative g_1), not to O_1, O_2. This case does not occur in (i) or (iii).

**Proposition 71B [CHECKED].**
- (a) The q-coefficient is m(t) = (ux/2)(t − 2u). It needs only q_3q_4 ≠ 0: row 4 gives m(2u) = 0 and row 3 gives m(u) = −u²x/2.
- (c) The determinant is 2u³(q_5 − q_4), and the right sides agree with those of rows 1, 5, 3.
- (d) Δ_2(i*) = b_{i*}(1 − c_{i*})²/2, and Δ_2 = Δ_φ for φ = t − 1.

No error found.

## 3. Work

Notation as in session 71:
- x = c_2, u = c_3, q = Ae_2, Y = xq;
- π = t(t − u)(t − 2u), G_m(t) = ∫_0^t s^mπ(s)ds, P = −t²(t − 2u)/(2u);
- U is the eight stages off Z′ below 12, and G the U-stages at the node γ;
- 𝒬 is the cubics vanishing at 1, and ℓ(φ) the t³-coefficient of φ.

### 3.1 Lemma 72.1 (rows 6 and 7) [PROOF, rows only]

**Setting.** Pattern (i), Z′ = {2, 3, 4}, or pattern (iii), Z′ = {2, 4, 6}, of 71.2. In both, q_5 = 0, a_53 = 4u/3, a_54 = u/3, stage 6 = f, q_6 ≠ 0, c_6 ∉ {0, u, 2u} and Y_6 = P(c_6) (71B).

**(a) D_5 = span(e_2, q, cq, c²q, cD(c)), and D(2u) ≠ 0.**
- dim N_5 = 2 gives dim E_5 = 10.
- A polynomial defect p(c) with deg p ≤ 5 has p(0) = 0 and ∫pr = 0 for deg r ≤ 3, so p ∈ ℝtD. Hence dim D_5 ≤ 5.
- e_2, q, cq, c²q are independent, because q ≠ 0 at stages 3, 4, 6 on three distinct nodes.
- Row 5 gives (Ac⁴ − c⁵/5)_5 = 20u⁵/3 − 32u⁵/5 = 4u⁵/15 ≠ 0, while e_2 and q vanish at stage 5. So the fifth generator is cD(c), and D(2u) ≠ 0. ∎

**(b) X(v) = 0 for v = π(c) − π(x)e_2.** Here X(v) = A(Av + c∘v) − c∘Av, the commutator defect of 63.1, re-derived:
- its interpretation is ∫∫p + ∫tp − t∫p = 0, so X(v) ∈ D_5;
- v vanishes on stages 1 to 5, so X(v) vanishes on stages 1 to 6, and X(v)_7 = (c_6 − c_7)a_76π(c_6).

Write X(v) = αe_2 + w(c)q + ηcD(c) with deg w ≤ 2.
- Stage 5 gives η·2uD(2u) = 0, so η = 0. Stage 2 gives α = 0.
- Stages 3, 4, 6 give w(u) = w(2u) = w(c_6) = 0, so w = 0. ∎

Hence **(c_6 − c_7)a_76 = 0**.

**(c) Pattern (i): c_7 = γ and q_7 ≠ q_6.** Stage 7 is weighted.
- If c_7 ≠ γ: a_76 = 0 and q_7 = 0. (E_0) in row 7 gives (c_7 − 2u)P(c_7) = 0, so c_7 ∈ {0, 2u}. The three equations Ac = c²/2, Ac² = c³/3, Aq = 0 in (a_73, a_74, a_75) have determinant −2u³q_4 ≠ 0. They give row 7 = row 1 or row 7 = row 5.
- If c_7 = γ and q_7 = q_6: (E_0) gives a_76π(γ) = (u/2)(γ − 2u)(Y_7 − P(γ)) = 0. The same three equations, with the right sides of row 6, give row 7 = row 6.
- Both contradict Fang's Lemma 6. ∎

**(d) Pattern (iii): c_7 = c_6 =: y, q_7 = 0, and (S1).** Stage 7 is weighted and γ = u.
- If c_7 ≠ y: a_76 = 0.
  - Off G: q_7 = 0, so c_7 ∈ {0, 2u}, and row 7 = row 1 or row 5 as in (c).
  - In G: c_7 = u, so (E_0) gives Y_7 = P(u) = Y_3, and row 7 = row 3 (71B(c)'s computation).
- So c_7 = y ∉ {0, u, 2u}. Stage 7 is off G, q_7 = 0, and (E_0) gives a_76π(y) = G_0(y).
- *(E_1) in row 7.* A(c∘π(c)) − G_1(c) ∈ D_5.
  - Row 5 has an empty left side and q_5 = 0, so the cD-coefficient is ν_5 = −G_1(2u)/(2uD(2u)) = 2u⁴/(15D(2u)).
  - Row 7 has q_7 = 0, so a_76yπ(y) = G_1(y) + ν_5yD(y).
- With yG_0(y) − G_1(y) = y³(3y² − 15uy + 20u²)/60 this is

  **(S1)** 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²).

This is 38C's equation. Since the quadratic has negative discriminant, D(y) ≠ 0. ∎

### 3.2 Theorem 72A: pattern (i) is empty [PROOF, given 71.2, 72.1, Lemma 56.1]

**(R0)** No five-node rule of degree 8 has nodes 0 and 1. *Proof.* Its node polynomial is t(t − 1)r with deg r = 3. The rule gives ∫t(t − 1)r² = 0, but the integrand is negative on (0, 1). ∎

**Proof of 72A.**
1. By 72.1(c), G ⊇ {6, 7} with q_6 ≠ q_7. So ν_U = 5 (71.2(c)).
2. The off-G stages are 1, 5 and members of {8, …, 11}. Their four node values are 0, 2u and two more, carried by classes M_3, M_4 ⊂ {8, …, 11} with lowest stages r_3 < r_4.
3. *Heavy count.* The node values with nonzero total weight lie among the five U-values and 1.
   - If 1 were a U-value, all five U-values would be heavy and contain 0 and 1, against (R0).
   - So there are six values, at most one of them light. If M_3 or M_4 were light, the five heavy values would contain 0 and 1.
   - Hence M_3 and M_4 are heavy, at distinct nodes ≠ 1.
4. *Fold by the node classes of U.*
   - Off G, q = 0, so same-node differences lie in N_5 and a*_K is the row of the lowest stage.
   - For G take σ = (q_7e_6 − q_6e_7)/(q_7 − q_6). Then b|_G − β_Gσ ∈ N_5 by 71.2(d), and a*_G = σA lives on columns ≤ 6.
   - The fold of N_5 is 0, so the fold of 𝒩 is ℝν̂.
5. No a*_K with K ≠ M_4 reaches a column ≥ 8, and a*_{M_4} reaches only columns < r_4. So (TT) applies to H_1 = M_4, H_2 = M_3: I_{m_3} ∈ span(δ_{m_4}, I_{m_4}), against Lemma 56.1. ∎

With 71A(4), the patterns {2, 3, f} and {2, 3, 4} are empty. Only (iii) is left.

### 3.3 Lemma 72.2 (ℓ-lemma) [PROOF; D(1), c_12 = 1, order 9]

**Statement.** For φ ∈ 𝒬 with deg φ ≤ 2, Δ_φ ∈ N_5. So if 𝒩 = (N_5 ∩ 𝒩) ⊕ ℝν, then Δ_φ ≡ c_λℓ(φ)ν mod N_5 for every φ ∈ 𝒬, with one constant c_λ.

**Proof.** For v ∈ E_5 with interpretation p, the vectors φ(c)∘Av and Φ(c)∘v, with Φ = ∫_t^1φ, have degree ≤ 8. Both pairings with b equal ∫pΦ. The ν-coordinate of Δ_φ is linear in φ and vanishes on (t − 1)P_1, which is the kernel of ℓ on 𝒬. ∎

**Fold (★), in the frame of 71.2 with ν_U = 5.** N_5 is made of zero-node-sum rows on U. Put B_{KL} = Σ_{t∈K, i∈L} b_ta_{ti} for node classes K, L of U. Then for every class L

  (★) Σ_K B_{KL}δ_{c_K} − β_LI_{c_L} = c_λν̂_Lℓ on 𝒬.

Write φ = s·p(s) with s = 1 − t and p ∈ P_2. On p = 1 and p = s, ℓ vanishes, δ_w gives (W, W²) and I_w gives (W²/2, W³/3), where W = 1 − w.

**Consequence (one class above).** Let L be heavy at node n ≠ 1, and let B_{KL} = 0 for every K except one class at node γ ≠ 1. Then BΓ = βW²/2 and BΓ² = βW³/3, so **1 − γ = (2/3)(1 − n)**. If no class contributes, there is a contradiction.

### 3.4 Theorem 72B: pattern (iii) reduced [PROOF of the reduction]

**Statement.** In pattern (iii), with y = c_6 = c_7 and n the fifth node value of U:
- (a) no U-stage has node 1, and the classes at 2u, y, n and u are heavy;
- (b) n = (3u − 1)/2;
- (c) (S1) holds, and **(S2)** ∫_0^1 Π_6(t)t^k dt = 0 for k = 0, 1, 2, with Π_6 = t(t − u)(t − 2u)(t − y)(t − n)(t − 1);
- (d) 0, u, 2u, y, n, 1 are distinct.

**Proof.**

*(a), (d).*
- U = {1, 3, 5, 7, …, 11}, with 3 ∈ G at node u, stage 5 at 2u and stage 7 at y (72.1(d)).
- ν_U = 5 by 71A(1). So there is exactly one more value n, carried by a class N ⊂ {8, …, 11}.
- As in 72A step 3, 1 is not a U-value, and at most one of the six values is light.
- By (R0) a light value can only be 0, since node 1 carries b_12 ≠ 0.

*(c).*
- (S1) is 72.1(d).
- For (S2): if all six values are heavy, the rule applied to Π_6r with deg r ≤ 2 gives it.
- If node 0 is light, Π_6/t is orthogonal to P_3, and Π_6r = (Π_6/t)(tr).

*(b).* I show that B_{KN} = 0 for every class K ≠ G, including K = N. Then (★) and 3.3 give 1 − u = (2/3)(1 − n).
- G has at least three q-values by 71A(2) and 71.2(c).
- The stages 8 to 11 split as (|G∖{3}|, |N|, extra) ∈ {(3,1,0), (2,2,0), (2,1,1)}.
- *(3,1,0).* The off-G stages are 1, 5, 7 and the single stage of N. No off-G stage lies above N.
- *|G| = 3.* N_5 = span(θ, ε), with θ on G orthogonal to (1, q) and ε = e_j − e_{j′} the one off-G same-node pair.
  - Δ_2 ∈ N_6 kills q∘q, and θ·q² ≠ 0, so Δ_2 = yε.
  - Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0, so j′ = 11 and ε ∈ N_6.
  - Then εA ∈ N_5 has zero entry in column 11, so a_11 − a_j = xθ. Rows 11 and j agree off G.
  - *(2,2,0).* N = {j, 11} and B_{NN} = b_11a_{11,j} = b_11a_{jj} = 0.
  - *(2,1,1).* N = {p}, the pair is {j, 11} with j ∈ {1, 5, 7}, and b_11a_{11,p} = b_11a_{j,p} = 0.
- Classes with all stages ≤ 7 contribute nothing. ∎

**Count.** Two unknowns (u, y) against four equations. (S2) is linear in y, so it alone has no solution unless three 2×2 minors in u share a root.

**[CONJECTURE]** No admissible pair exists.

### 3.5 Remark 72.3 [SKETCH]: D_6 in (X3Z)

- ℝ^{Z′} ⊂ D_5, because (c − γ)q and c(c − γ)q are supported on Z′∖{2}.
- So D_5 = ℝ^{Z′} ⊕ ℝq_G ⊕ ℝcD(c), with q_G = q·1_G.
- With at least three q-values on G, D(2u) ≠ 0 and Theorem S (dim D_6 ≤ 7):

  D_6 = ℝ^{Z′} ⊕ span(q_G, q_G²) ⊕ span(cD(c), c²D(c)), and N_6 = ℝΔ_2.

- Consequences:
  - every weighted off-G stage has stage order 4;
  - the columns Ae_z, z ∈ Z′, equal (λ_z + μ_zc)cD(c) off G;
  - X(v′) with v′ = (c − y)∘v is supported on G.

This is the frame for rows 8 and 9 of pattern (iii), should BW leave a pair. I did not check the independence step in full.

## 4. Computations to run

**Script BW (session 72).**

*Purpose.*
- A: the algebra of 72.1, 72.2 and (R0).
- B: the decision for pattern (iii). It finds the common roots of (S1) and (S2) with n = (3u − 1)/2, and applies the distinctness condition (d) of 72B inside the verdict.

*Method.* (S2) is linear in y. The gcd of its three 2×2 minors is factored over ℚ. On each irreducible factor, y is a rational function of u, and (S1) is tested by an exact remainder. Real roots are then tested for distinct nodes at 60 digits. A Gröbner basis is printed as a cross-check.

*Confirms.* ALL PASS: no admissible pair, so pattern (iii) is empty and the sub-leaf M = 0, |Z′| = 3 of L-α3Z is empty (given 71A, 72A, 72B).

*Refutes.*
- FAIL in A reopens 72.1 or the relation n = (3u − 1)/2.
- FAIL B3 lists surviving pairs (u, y). Each is a candidate structure, to be continued with rows 8 and 9 (Remark 72.3).

*Expected time.* Under one minute.

```python
import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

u, y, t, s, x, W, Gm, Yv, q4, q5 = sp.symbols('u y t s x W Gm Yv q4 q5')
R = sp.Rational
def D(z):
    return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------- A: identities ----------
pis = s*(s - u)*(s - 2*u)
G0 = sp.integrate(sp.expand(pis), (s, 0, t))
G1 = sp.integrate(sp.expand(s*pis), (s, 0, t))
out("A1 G_0 = t^2(t-2u)^2/4; t G_0 - G_1 = t^3(3t^2-15ut+20u^2)/60",
    zero(G0 - t**2*(t - 2*u)**2/4) and zero(t*G0 - G1 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60))
a53, a54 = 4*u/3, u/3
out("A2 row 5: stage order 4; (d_5)_5 = 4u^5/15 = -G_1(2u)",
    all(zero(a53*u**k + a54*(2*u)**k - (2*u)**(k + 1)/(k + 1)) for k in (1, 2, 3))
    and zero(a53*u**4 + a54*(2*u)**4 - (2*u)**5/5 - 4*u**5/15)
    and zero(G1.subs(t, 2*u) + 4*u**5/15))
q3 = u**2/(2*x)
M3 = sp.Matrix([[u, 2*u, 2*u], [u**2, 4*u**2, 4*u**2], [q3, q4, q5]])
out("A3 det = 2u^3(q5-q4); (E_0) coefficient at row 3",
    zero(M3.det() - 2*u**3*(q5 - q4)) and zero(G0.subs(t, u) + (u*x/2)*(u - 2*u)*q3))
nu5 = 2*u**4/(15*D(2*u))
S1 = D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2) - 8*u**4*D(y)
out("A4 (E_1) in row 7 is (S1)",
    zero((y*G0.subs(t, y) - G1.subs(t, y) - nu5*y*D(y))*60*D(2*u)/y - S1))
out("A5 one class above: det = Gm W^2 (2W-3Gm)/6",
    zero(sp.Matrix([[Gm, W**2/2], [Gm**2, W**3/3]]).det() - Gm*W**2*(2*W - 3*Gm)/6))
MA = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Yv**2/2, Yv**3/3, Yv**4/4]])
r56 = sp.simplify(MA.det()/(W**4*Yv**2*(Yv - W)**2))
out("A6 Lemma 56.1: det = const W^4 Y^2 (Y-W)^2, const != 0", r56.is_number and r56 != 0)
Mg = sp.Matrix(4, 4, lambda i, j: sp.integrate(t*(t - 1)*t**(i + j), (t, 0, 1)))
out("A7 (R0): int t(t-1) r^2 < 0 for cubic r", (-Mg).is_positive_definite)
out("A8 tD orthogonal to P_3; D(1) = 1/126",
    all(sp.integrate(t*D(t)*t**k, (t, 0, 1)) == 0 for k in range(4)) and D(1) == R(1, 126))

# ---------- B: pattern (iii) ----------
n = (3*u - 1)/2
Pi6 = t*(t - u)*(t - 2*u)*(t - y)*(t - n)*(t - 1)
e = [sp.expand(sp.integrate(sp.expand(Pi6*t**k), (t, 0, 1))) for k in range(3)]
A = [sp.expand(ek.subs(y, 0)) for ek in e]
B = [sp.expand(ek.coeff(y, 1)) for ek in e]
out("B1 (S2) is linear in y", all(zero(e[k] - A[k] - y*B[k]) for k in range(3)))
S1n = sp.expand(126*S1)
minors = [sp.expand(A[i]*B[j] - A[j]*B[i]) for i, j in ((0, 1), (0, 2), (1, 2))]
g = sp.gcd(sp.gcd(minors[0], minors[1]), minors[2])
print("gcd of the three minors:", sp.factor(g), flush=True)

def admissible(u0, y0):
    nodes = [sp.Float(0), u0, 2*u0, y0, (3*u0 - 1)/2, sp.Float(1)]
    return min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) > sp.Float('1e-25')

survivors = []
if g == 0:
    out("B minors vanish identically (unexpected)", False)
else:
    for f, mult in sp.factor_list(g, u)[1]:
        roots = [r.evalf(60) for r in sp.Poly(f, u).real_roots()]
        ks = [k for k in range(3) if sp.rem(B[k], f, u) != 0]
        if not ks:
            print("factor", f, ": y not fixed by (S2); solving (S1) for y", flush=True)
            for u0 in roots:
                for y0 in sp.Poly(S1n.subs(u, u0), y).nroots(n=50, maxsteps=200):
                    if abs(sp.im(y0)) < sp.Float('1e-30') and admissible(u0, sp.re(y0)):
                        survivors.append((u0, sp.re(y0)))
            continue
        Yk = -A[ks[0]]/B[ks[0]]
        N = sp.expand(sp.numer(sp.together(S1n.subs(y, Yk))))
        hit = sp.rem(N, f, u) == 0
        print("factor", f, ": real roots", [sp.N(r, 15) for r in roots],
              "; (S1) holds on it:", hit, flush=True)
        if hit:
            for u0 in roots:
                y0 = Yk.subs(u, u0)
                if admissible(u0, y0):
                    survivors.append((u0, y0))

gb = sp.groebner([S1n] + e, y, u, order='lex')
print("Groebner basis (lex, y > u):", [sp.factor(p) for p in gb.exprs], flush=True)
if list(gb.exprs) == [1]:
    out("B2 Groebner basis is [1]: (S1), (S2) have no common root at all", len(survivors) == 0)
for sv in survivors:
    print("CANDIDATE (u, y) =", sp.N(sv[0], 30), sp.N(sv[1], 30), flush=True)
out("B3 pattern (iii): no admissible (u, y) solves (S1) and (S2) with distinct nodes 0,u,2u,y,n,1",
    len(survivors) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 73, 2026-12-11 15:56, 12 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BW were not given to me, so (X5-0) of L-W4 still waits for BU and pattern Z′ = {2,4,6} of L-α3Z still waits for BW.

- **R.** Lemma 72.1, Theorem 72A, Lemma 72.2 and Theorem 72B are re-derived and stand. The relation n = (3u − 1)/2, on which BW's verdict rests, is correct in all three splits. One line was missing in 72.1(a) and is supplied in section 2.
- **E, leaf L-α3Z, sub-leaf M = 0, |Z′| = 2, T = {2}: framed from scratch, and case (b) of 49C is cut to one residual (Theorem 73A).**
  - Frame (Lemma 73.1): the rows of 𝒩 that vanish on Z′ are exactly span(μ, cμ), with μ = b∘q. So the weighted stages with q = 0, together with stage 1, have pairwise distinct nodes and number at most five.
  - Case (b) is "Δ_2 vanishes on Z′". There μ sits on two nodes γ_1, γ_2, and each q-group G_k is either a **pair** (equal q, opposite weights) or a **triple** (three q-values).
  - **Both groups pairs: empty.** **Top stage in a triple and the other group a pair: empty.**
  - Residual **(X2b)**: (PT), one pair {g, h} and one triple, with Δ_2 = β(e_h − e_g), g ∈ {3, 4, f} and a_h − a_g = x·b∘q on the triple; or (TT), two triples. In both, fewer than two weighted q = 0 stages with node ≠ 1 lie above the second stage of every triple.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty except Z′ = {2,4,6}: 2 unknowns, 4 equations, BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | **empty except (X2b)** | **73.1, 73.2, 73A** |
| L-α3Z, M = 0, \|Z′\| = 2, case (a); Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C, 73.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 72.1 (a)–(d), 72A, 72.2 with the fold (★), 72B (a)–(d).
- **[PROOF, given 13A and the (α3) data D_4 = span(e_2, q, cq), q_12 = 0]** Lemma 73.1: the frame for T = {2}, |Z′| = 2, valid in cases (a) and (b).
- **[PROOF, given 73.1 and dim N_5 = 2, N_5 ⊂ 𝒩 from 49A]** Lemma 73.2: (b) ⇔ N_5 = 𝒩_0 ⇔ Δ_2|Z′ = 0; then μ sits on exactly two nodes, e ∈ {3, 4, f}, each group is a pair or a triple, and (|U_0|, n_1, n_2) ∈ {(5,2,2), (4,2,3), (4,3,2), (3,3,3)}. This re-proves 49C(b), which I could not see.
- **[PROOF, given 73.2, Lemma 56.1, Fang's Lemma 6]** Theorem 73A (statement in 3.3).
- **[CONJECTURE]** (X2b) is empty. The instrument is the eigen-row method of 57.1/64A applied to k = a_h − a_g in (PT).

**Where 12 stages is used.** In dim 𝒩 = 3 and |U| = 9: 𝒩_0 has dimension 2, so each group carries at most one row orthogonal to (1, q).

**Resting on.** Hand proofs, cited and not visible to me:
- 13A (dim 𝒩 = 3);
- the (α3) data for T = {2}: D_4 = span(e_2, q, cq), c_4 = c_5 = 2u, the stage f with q_f ≠ 0 (31.1);
- 49A: dim N_5 = 2, N_5 ⊂ 𝒩, q_12 = 0;
- Lemma 56.1 (Script BH ran);
- Fang's Lemma 6.

**"New".** 73.1, 73.2 and 73A are not in the sources named in the brief.

**Agenda.**
- R: settled through 72B. Session 73's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress.
  - L-W4 is empty except (X5-0), which waits for BU.
  - L-α3Z, M = 0, |Z′| = 3 is empty except pattern {2,4,6}, which waits for BW.
  - L-α3Z, M = 0, |Z′| = 2, case (b) is empty except (X2b).
  - Open: case (a); Z = {1,2}; |Z′| = 4 to 6; the M = 1 sub-leaves; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about eight sessions after this one).
- 74: (X2b), then case (a) with 73.1.
- 75: |Z′| = 4 to 6 and Z = {1,2}.
- 76–77: L-L2, L-K, L-M1m3.
- 78: F. 79: G in full, with H's ledger. 80–81: buffer and final G.

**Where session 74 should start.**
1. Referee 73.1, 73.2 and 73A (short). The point to check hardest is 𝒩_0 = span(μ, cμ), because everything else follows from it.
2. (PT). Here 𝒩 = span(ε, k, ν) with ε = e_g − e_h and k = a_h − a_g = xμ^{(2)}, which sits on one node γ_2.
   - Row h has no entry in any U_0-column above g, so U_0-columns see only U_0-rows and the two lower rows of the triple.
   - Write the column identity (I) of 3.3 at the two highest weighted U_0-stages r_1 > r_2 when t_2 > r_2.
   - The ℓ-lemma gives Ψ′ = c_λℓ on (t − 1)P_1, hence 1 − γ_2 = (2/3)(1 − c_{r_1}) when t_2 < r_1.
   - Then use kA ∈ 𝒩, as in 57.1.
3. (TT): N_6 = ℝΔ_2 with Δ_2 alive on all six triple stages. Start from Δ_2A ∈ N_5 at the U_0-columns.
4. Case (a): N_5 = span(μ, ν′) with ν′ alive on Z′, and U_0 is still rigid by 73.1.

```json
{"session": 73, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with two zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2,e}): framed from scratch and case (b) of 49C cut to one residual (hand proofs). Lemma 73.1: the rows of N_4^0 vanishing on Z' are exactly span(mu, c*mu), mu = b*q, q = A e_2; hence the weighted stages with q = 0 together with stage 1 have pairwise distinct nodes and are at most five. Lemma 73.2: case (b) is exactly 'Delta_2 vanishes on Z'' = 'N_5 = span(mu, c*mu)'; then mu sits on two nodes, e is one of 3, 4, f, and each q-group is a pair (equal q, opposite weights) or a triple (three q-values), stage counts (5,2,2), (4,2,3), (4,3,2), (3,3,3). Theorem 73A: both groups pairs is empty (pair rows cancel modulo N_4^0, one-functional fold, top-two argument with Lemma 56.1); a triple containing the top stage with the other group a pair is empty (Delta_2 annihilates q*q); residual (X2b): one pair {g,h} and one triple with Delta_2 = beta(e_h - e_g), g in {3,4,f}, a_h - a_g = x b*q on the triple, or two triples, and fewer than two weighted q = 0 stages above the second stage of every triple. Session 72 (72.1, 72A, 72.2, 72B) refereed, stands; n = (3u-1)/2 confirmed. (X5-0) of L-W4 waits for Script BU, pattern Z' = {2,4,6} for Script BW. Nothing run; Script BX checks the algebra.",
 "status": {"R": "settled through 72B; 73.1, 73.2, 73A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0: |Z'| = 3 empty except pattern {2,4,6} (Script BW pending), |Z'| = 2 case (b) empty except residual (X2b), case (a), Z = {1,2} and |Z'| = 4..6 open; open: M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: residual (X2b) (pair-triple with the eigen-row k = a_h - a_g, then two triples), then case (a) of M = 0, |Z'| = 2 with the frame 73.1",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 72.1 [CHECKED].**
- (a) dim E_5 = 10 and π_5 ≤ 1 give dim D_5 ≤ 5. Row 5 has a_53 = 4u/3 and a_54 = u/3, with (Ac⁴ − c⁵/5)_5 = 4u⁵/15. I recomputed all three.
  - *Missing line, supplied.* dim D_5 = 5 forces π_5 = 1, so cD(c) ∈ D_5. It is not in span(e_2, q·P_2(c)), because at stage 12 q_12 = 0 while D(1) = 1/126. Only then does stage 5 give η·2uD(2u) = 4u⁵/15, hence D(2u) ≠ 0.
- (b) X(v) has interpretation zero: the derivative of ∫∫p + ∫tp − t∫p vanishes. X(v)_7 = (c_6 − c_7)a_76π(c_6). The coordinates vanish in the order η (stage 5), α (stage 2), w (stages 3, 4, 6).
- (c), (d) The 3×3 determinant is 2u³(q_5 − q_4). The right sides for c_7 = 0, 2u, u are those of rows 1, 5, 3. (S1) follows from yG_0(y) − G_1(y) = ν_5·yD(y).

**Theorem 72A [CHECKED].** (R0) holds: ∫t(t − 1)r² < 0. No a*_K reaches a column of M_4, and only a*_{M_4} can reach M_3. So (TT) applies with H_1 = M_4, H_2 = M_3.

**Lemma 72.2 [CHECKED].** Integration by parts: ∫φP = ∫Φp, since Φ(1) = 0 = P(0). The degrees are 2 + 6 and 3 + 5.

**Theorem 72B [CHECKED], with the hardest look at (b).**
- (★) on (t − 1)P_1 reads BΓ = βW²/2 and BΓ² = βW³/3. So Γ = 2W/3, and with γ = u this is n = (3u − 1)/2.
- B_{KN} = 0 for K ≠ G in each split:
  - (3,1,0): no off-G stage lies above the single stage of N.
  - |G| = 3: Δ_2 kills q∘q and θ·q² ≠ 0, so Δ_2 ∝ ε. Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0 puts 11 in the pair. εA ∈ N_5 vanishes in column 11, so a_11 − a_j ∈ ℝθ, and rows 11 and j agree off G. This gives B_{NN} = 0 in (2,2,0) and b_11a_{11,p} = 0 in (2,1,1).
- N is heavy: a light value can only be 0, by (R0).
- The input "G has at least three q-values" is 71A(2), which session 72 checked and I cannot see.

No error found.

## 3. Work

**Setting.** 12 stages, order 9, D(1), c_12 = 1. M = 0, m = 1, T = supp τ = {2}, Z′ = {2, e}.
- x = c_2, u = c_3, q = Ae_2, μ = b∘q.
- D_4 = span(e_2, q, cq), q_12 = 0, c_4 = c_5 = 2u.
- q ≠ 0 at stages 3, 4, f, on the three distinct nodes u, 2u, c_f.
- 𝒩 = rows of N_4 vanishing at stage 12 (dim 3). 𝒬 = cubics vanishing at 1.
- U = the nine stages of {1, …, 11} off Z′. U_q = U-stages with q ≠ 0; all are weighted. U_0 = U ∖ U_q, which contains stage 1.
- 𝒩_0 = rows of 𝒩 vanishing on Z′.
- Δ_φ(i) = Σ_t b_tφ(c_t)a_{ti} − b_iI_{c_i}(φ), with I_w(φ) = ∫_w^1φ. Δ_φ ∈ 𝒩 for φ ∈ 𝒬, and Δ_2 = Δ_{t−1}.

The case Z′ = T = {2, t} is not treated here. 49C puts it in case (a).

### 3.1 Lemma 73.1 (frame) [PROOF, given 13A and the (α3) data]

**(a) 𝒩_0 = span(μ, cμ), of dimension 2, and 𝒩_0 = {ρ supported on U : ρ kills P_4(c), q, cq}.**
- μ and cμ kill E_4, because the pairings b·(q∘v) and b·(c∘q∘v) have degree ≤ 8 and interpretation 0. They vanish on Z′ and at stage 12.
- They are independent: at most one of 3, 4, f has zero weight, so q is nonzero on weighted stages at two distinct nodes.
- dim 𝒩_0 ≤ 2. Suppose not; then 𝒩 vanishes on Z′. κ_4 = b∘K(c) − e_1 also vanishes there, so N_4 does, and e_e ∈ E_4 = P_4(c) ⊕ D_4.
  - Write e_e = p(c) + αe_2 + (β + γc)q. Pairing with b∘r(c), deg r ≤ 4, gives ∫pr = 0, so p = 0.
  - On weighted stages (β + γc_i)q_i = 0 at two distinct nodes, so β = γ = 0 and e_e = αe_2. Contradiction.
- The second description holds because E_4 = P_4(c) + span(e_2, q, cq) and e_2 is supported on Z′. ∎

**(b) U_0 has pairwise distinct nodes and |U_0| ≤ 5.** A row on U_0 that kills P_4(c) also kills q and cq, so it lies in 𝒩_0. Every element (α + βc)∘μ of 𝒩_0 is supported on U_q, so the row is zero. ∎

**(c) U has at least five node values.** Otherwise the rows on U killing P_4(c) have dimension ≥ 5, and 𝒩_0 has dimension ≥ 3. ∎

**(d)** Let h be the highest U-stage with c_h ≠ 1. Then Δ_φ(h) = −b_hI_{c_h}(φ), and Δ_2(h) = b_h(1 − c_h)²/2 ≠ 0.
- Every weighted stage above h has node 1, where φ vanishes.
- h is weighted, since otherwise U would have at most two node values. ∎

### 3.2 Lemma 73.2 (case (b)) [PROOF, given 73.1 and 49A]

**(a) Dichotomy.** N_5 is 2-dimensional, lies in 𝒩 and contains μ. So either N_5 = 𝒩_0, or N_5 ∩ 𝒩_0 = ℝμ. The first holds iff Δ_2 vanishes on Z′.
- If Δ_2|Z′ = 0 and N_5 ≠ 𝒩_0, then Δ_2 = αμ with α ≠ 0.
- Then cΔ_2 ∈ N_5 gives cμ ∈ N_5, so N_5 = 𝒩_0 after all. ∎

Call N_5 = 𝒩_0 **case (b)**. It matches 49C(b).

**(b) In case (b), μ sits on exactly two node values γ_1 ≠ γ_2.**
- Δ_2, cΔ_2 and c²Δ_2 kill E_4 (Lemma 8), and vanish at stage 12 and on Z′. So they lie in 𝒩_0 = {(α + βc)μ}.
- Write Δ_2 = (α + βc)μ ≠ 0, and suppose μ meets three node values, so μ, cμ, c²μ are independent.
  - If β ≠ 0, cΔ_2 ∉ span(μ, cμ).
  - If β = 0, c²Δ_2 ∉ span(μ, cμ). ∎

Consequences:
- e ∈ {3, 4, f}, because q ≠ 0 on three nodes at 3, 4, f.
- N_5 = span(μ^{(1)}, μ^{(2)}), with μ^{(k)} the part of μ at node γ_k, on the group G_k = U_q ∩ {c = γ_k}.
- μ^{(k)} kills 1 and q on G_k. Killing q comes from μ·q = μ·cq = 0 and γ_1 ≠ γ_2.

**(c) Each G_k is a pair or a triple.** A row on G_k orthogonal to (1, q) kills P(c), q and cq, so it lies in 𝒩_0. Being supported on G_k, it is a multiple of μ^{(k)}. So these rows form a line, spanned by μ^{(k)}, whose entries are all nonzero. Let n_k = |G_k|.
- If q is constant on G_k: n_k − 1 = 1. So G_k = {g, h} with q_g = q_h and b_g = −b_h. Call this a **pair**.
- If q is not constant: n_k − 2 = 1. With only two q-values the line would be spanned by a difference of two stages, so the third entry of μ^{(k)} would vanish. So there are three distinct q-values. Call this a **triple**.

**(d) Counts.** 9 = |U_0| + n_1 + n_2 with |U_0| ≤ 5, so (|U_0|, n_1, n_2) ∈ {(5,2,2), (4,2,3), (4,3,2), (3,3,3)}.

**(e)** By 73.1(d), Δ_2(h) ≠ 0 and Δ_2 ∈ N_5 is supported on U_q. So h ∈ U_q; name its group G_1. Then Δ_2 = α_1μ^{(1)} + α_2μ^{(2)} with α_1 ≠ 0. ∎

### 3.3 Theorem 73A [PROOF, given 73.2, Lemma 56.1, Fang's Lemma 6]

**Statement.** In case (b):
1. If both groups are pairs, no method exists.
2. If G_1 (the group of h) is a triple and G_2 is a pair, no method exists.
3. If G_1 = {g, h} is a pair and G_2 = {t_1 < t_2 < t_3} is a triple (PT):
   - Δ_2 = β(e_h − e_g);
   - g ∈ {3, 4, f} ∖ {e};
   - G_2 lies below h;
   - a_h − a_g = x·μ^{(2)} with x ≠ 0. So rows h and g agree off the three columns of G_2.
4. In every pattern: if two weighted U_0-stages with node ≠ 1 lie above the second stage of every triple, no method exists.

**Residual (X2b):** (PT) or (TT) (two triples), with fewer than two weighted U_0-stages of node ≠ 1 above the second stage of some triple.

**Identity (I).** For a pair, μ^{(k)}A = q̄_k(b_ga_g + b_ha_h) ∈ 𝒩, because N_5A ⊂ N_4 and column 12 of A is zero. For a triple, μ^{(k)}A = Σ b_tq_ta_t ∈ 𝒩, so

 Σ_{G_k} b_ta_t ≡ R_k := b_{t_1}(1 − q_{t_1}/q_{t_3})a_{t_1} + b_{t_2}(1 − q_{t_2}/q_{t_3})a_{t_2} (mod 𝒩).

R_k lives on columns < t_2. Substituting into Δ_φ ∈ 𝒩 (stage 12 drops, since φ(1) = 0) gives, for every φ ∈ 𝒬,

 **(I)** Σ_{j∈U_0} b_jφ(c_j)a_j + Σ_{triples} φ(γ_k)R_k − b∘I_c(φ) ∈ 𝒩 = 𝒩_0 ⊕ ℝν.

𝒩_0 vanishes on U_0. So at a column i ∈ U_0 the left side equals ν_iΨ(φ), with one functional Ψ on 𝒬.

**Proof of 4, and of 1.**
- Let r_1 > r_2 be the two highest weighted U_0-stages with node ≠ 1, both above every t_2.
- Column r_1: a U_0-row above r_1 can only be the U_0-stage at node 1, whose coefficient φ(1) is zero. R_k does not reach r_1. So −b_{r_1}I_{c_{r_1}} = ν_{r_1}Ψ, hence Ψ = κI_{c_{r_1}} with κ ≠ 0.
- Column r_2: b_{r_1}a_{r_1r_2}δ_{c_{r_1}} − b_{r_2}I_{c_{r_2}} = ν_{r_2}κI_{c_{r_1}}.
- The nodes c_{r_1} ≠ c_{r_2} are both ≠ 1 (73.1(b)) and b_{r_2} ≠ 0. This contradicts the independence of δ_w, I_w, I_y on 𝒬 (Lemma 56.1).
- In (5,2,2) there are no triples. U_0 has four weighted stages on distinct nodes, at most one at node 1. So r_1 and r_2 exist. ∎

**Proof of 2 and 3.**
- Δ_2 kills q∘q, which has degree 6.
- On a pair, μ^{(k)}·q² = q̄³(b_g + b_h) = 0.
- On a triple, μ^{(k)}·q² ≠ 0: a nonzero vector on three points with distinct q-values cannot be orthogonal to 1, q and q².
- So 0 = Δ_2·q² = α_1μ^{(1)}·q² + α_2μ^{(2)}·q², with α_1 ≠ 0.
  - G_1 a triple and G_2 a pair is impossible. This is item 2.
  - In (PT), α_2 = 0 and Δ_2 = β(e_h − e_g).
- Then k := a_h − a_g = (e_h − e_g)A lies in N_6A ⊂ N_5 = span(e_h − e_g, μ^{(2)}). Since k vanishes in column h, k = xμ^{(2)}.
- x ≠ 0, else rows g and h are equal (Fang's Lemma 6). Since k vanishes in columns ≥ h, the triple lies below h.
- G_1 contains one of the two weighted stages of {3, 4, f}. It is not h: otherwise the weighted node values would lie in {0, u, 2u, c_f, 1}, and (R0) of session 72 forbids a five-node rule through 0 and 1. So it is g. ∎

**Remarks.**
- In (3,3,3), U has exactly five node values, and none of them is 1 by (R0). The weighted U_0-stages are exactly p_1 > p_2. So (TT) survives only if some triple has its two upper stages above p_2.
- In (PT), row h has no entry in any U_0-column above g. Evaluating (I) is therefore explicit.
- [PROOF] If e = 3 and stage 5 ∈ U_q, then G(2u) ⊇ {4, 5} with q_4 ≠ q_5. Otherwise rows 4 and 5 would be equal: the system for (a_53 − a_43, a_54) has determinant 2u³. So G(2u) is a triple with t_2 = 5, and item 4 closes that sub-pattern whenever two weighted U_0-stages of node ≠ 1 exist. That is always so in (PT).

### 3.4 Remark [SKETCH]: D_5 and D_6 in case (b)

- D_5 = span(e_2, e_e, q^{(1)}, q^{(2)}, cD(c)), with q^{(k)} = q·1_{G_k}. Indeed c^jq = γ_1^jq^{(1)} + γ_2^jq^{(2)} + c_e^jq_ee_e on three distinct values, and dim D_5 = 5 (49A).
- So every weighted U_0-stage has stage order 4, and Ac⁴ − c⁵/5 = ν_5·cD(c) there.
- With a triple present, D_6 = D_5 ⊕ ℝc²D(c) ⊕ ℝq∘q has dimension 7, π_6 = 3 and N_6 = ℝΔ_2. I did not check every independence step.

## 4. Computations to run

**Script BX (session 73).**

*Purpose.* It checks the algebra used in section 3 and decides nothing; the proofs are by hand. It checks:
- the ℓ-lemma identity;
- the two determinants behind "δ, I independent";
- the rows-4/5 determinant;
- the Vandermonde fact for triples;
- Δ_2(h);
- the elimination giving R_k;
- on random rational data, the counting of Lemma 73.2(c),(d). The rows on U killing P_4(c), q, cq must form a 2-dimensional space supported on the q-groups in the four admissible patterns. In three control patterns they must not.

*Confirms.* ALL PASS.

*Refutes.* A FAIL in B reopens Lemma 73.2(c),(d). A FAIL in A reopens the corresponding step of 73A.

*Expected time.* A few seconds.

```python
import sympy as sp, random

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, s, W, Y, Gm, u = sp.symbols('t s W Y Gm u')
R = sp.Rational

# ---------- A: identities ----------
a = sp.symbols('a0:6'); f = sp.symbols('f0:3')
def lhs(pdeg, phideg):
    p = sum(a[i]*s**i for i in range(pdeg + 1))
    phi = (s - 1)*sum(f[i]*s**i for i in range(phideg))
    P = sp.integrate(p, (s, 0, t))
    Phi = sp.integrate(phi, (s, t, 1))
    return sp.expand(sp.integrate(sp.expand(phi.subs(s, t)*P - Phi*p.subs(s, t)), (t, 0, 1)))
out("A1 l-lemma: int phi P = int Phi p (deg phi <= 2, deg p <= 5; cubic phi, deg p <= 4)",
    lhs(5, 2) == 0 and lhs(4, 3) == 0)

d2 = sp.Matrix([[Gm, Gm**2/2], [Gm**2, Gm**3/3]]).det()
out("A2 delta_g, I_g independent on (t-1)P_1: det = -Gm^4/6", sp.simplify(d2 + Gm**4/6) == 0)

M3 = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Y**2/2, Y**3/3, Y**4/4]])
r = sp.simplify(M3.det()/(W**4*Y**2*(Y - W)**2))
out("A3 Lemma 56.1: det(delta_w, I_w, I_y) = const W^4 Y^2 (Y-W)^2, const != 0",
    r.is_number and r != 0)

out("A4 rows 4/5 at equal q: det [[u,2u],[u^2,4u^2]] = 2u^3",
    sp.expand(sp.Matrix([[u, 2*u], [u**2, 4*u**2]]).det() - 2*u**3) == 0)

q1, q2, q3 = sp.symbols('q1 q2 q3')
w = sp.Matrix([q2 - q3, q3 - q1, q1 - q2])
ortho = sp.expand(sum(w)) == 0 and sp.expand(w[0]*q1 + w[1]*q2 + w[2]*q3) == 0
val = sp.factor(w[0]*q1**2 + w[1]*q2**2 + w[2]*q3**2)
out("A5 triple: w orthogonal to (1,q) has w.q^2 = +-(q1-q2)(q2-q3)(q3-q1)",
    ortho and sp.expand(val**2 - ((q1 - q2)*(q2 - q3)*(q3 - q1))**2) == 0)

bh, ch = sp.symbols('bh ch')
out("A6 Delta_2(h) = b_h (1-c_h)^2/2 under D(1)",
    sp.expand(bh*(1 - ch) - bh*(1 - ch**2)/2 - bh*(1 - ch)**2/2) == 0)

b1, b2, b3 = sp.symbols('b1 b2 b3')
coef = [b1 - b1*q1/q3, b2 - b2*q2/q3, b3 - b3*q3/q3]
out("A7 virtual row: top coefficient 0, lower ones b_t(1 - q_t/q_3)",
    sp.simplify(coef[2]) == 0 and sp.simplify(coef[0] - b1*(1 - q1/q3)) == 0
    and sp.simplify(coef[1] - b2*(1 - q2/q3)) == 0)

bg, bhh, qg, qh = sp.symbols('bg bhh qg qh')
sol = sp.solve([bg*qg + bhh*qh, bg*qg**2 + bhh*qh**2], [bhh, qh], dict=True)
good = [S for S in sol if sp.simplify(S[qh]) != 0]
out("A8 pair: b q orthogonal to (1,q) with q != 0 forces q_h = q_g, b_h = -b_g",
    len(good) == 1 and sp.simplify(good[0][qh] - qg) == 0 and sp.simplify(good[0][bhh] + bg) == 0)

# ---------- B: counting of Lemma 73.2 on random rational data ----------
def rnd(rng, used):
    while True:
        v = R(rng.randint(-40, 40), rng.randint(1, 9))
        if v not in used and v != 0:
            used.add(v)
            return v

def build(n0, groups, rng, repeat_u0=False, bad_pair=False):
    used = set()
    stages = [(R(0), R(0))]                      # stage 1: node 0, q = 0
    for i in range(n0 - 1):
        stages.append((rnd(rng, used), R(0)))
    if repeat_u0:
        stages[-1] = (stages[-2][0], R(0))
    first_pair = True
    for n in groups:
        g = rnd(rng, used)
        if n == 2:
            qq = rnd(rng, set())
            q_second = qq + 1 if (bad_pair and first_pair) else qq
            stages += [(g, qq), (g, q_second)]
            first_pair = False
        else:
            qs = set()
            stages += [(g, rnd(rng, qs)) for _ in range(n)]
    return stages

def nullinfo(stages, n0):
    cols = len(stages)
    rows = [[st[0]**j for st in stages] for j in range(5)]
    rows.append([st[1] for st in stages])
    rows.append([st[0]*st[1] for st in stages])
    ns = sp.Matrix(rows).nullspace()
    on_groups = all(all(v[i] == 0 for i in range(n0)) for v in ns)
    return len(ns), on_groups, cols

for pat in [(5, (2, 2)), (4, (2, 3)), (4, (3, 2)), (3, (3, 3))]:
    res = []
    for seed in (1, 2, 3):
        rng = random.Random(1000*seed + 7*pat[0] + sum(pat[1]))
        dim, og, cols = nullinfo(build(pat[0], pat[1], rng), pat[0])
        res.append(cols == 9 and dim == 2 and og)
    out("B1 pattern %s: rows on U killing P_4(c), q, cq are 2-dim and live on the q-groups" % (pat,),
        all(res))

rng = random.Random(11)
dim, og, cols = nullinfo(build(5, (2, 2), rng, repeat_u0=True), 5)
out("B2 control: two U_0 stages at one node give a row alive on U_0", cols == 9 and not og)
rng = random.Random(12)
dim, og, cols = nullinfo(build(3, (4, 2), rng), 3)
out("B3 control: a group of four q-values gives dimension 3", cols == 9 and dim == 3)
rng = random.Random(13)
dim, og, cols = nullinfo(build(5, (2, 2), rng, bad_pair=True), 5)
out("B4 control: a pair with unequal q gives a row alive on U_0", cols == 9 and not og)
rng = random.Random(14)
dim, og, cols = nullinfo(build(6, (2, 1), rng), 6)
out("B5 control: six stages with q = 0 give a row alive on U_0", cols == 9 and not og)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 74, 2026-12-11 16:09, 13 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BX were not given to me, so (X5-0) of L-W4 still waits for BU and pattern Z′ = {2,4,6} of L-α3Z for BW.

- **R.** Lemmas 73.1 and 73.2 and Theorem 73A are re-derived and stand, with one wording precision (section 2).
- **E, leaf L-α3Z, sub-leaf M = 0, |Z′| = 2, T = {2}, case (b): the residual (X2b) is cut to one stage order.**
  - **(PT), one pair and one triple, is empty** (Theorem 74A, hand proof).
  - **(TT), two triples, is empty unless the two highest stages of U are the top stages of the two triples** (Theorem 74B, hand proof). That order is the new residual **(X2b′)**.
- **Tool (Lemma 74.1, triple lemma).** If a triple's two upper columns see above them only the triple's top stage and at most one heavy stage P between, the level-5 identities and the relation μA ∈ 𝒩 give 5/6 = 4/3. These are the constants of session 56's cross-check.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty except Z′ = {2,4,6}: BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | **empty except (X2b′)** | 73.1, 73.2, 73A, **74.1, 74A, 74B** |
| L-α3Z, M = 0: \|Z′\| = 2 case (a); Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C, 73.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 73.1 (a)–(d), 73.2 (a)–(e), 73A items 1–4.
- **[PROOF]** Lemma 74.1 (triple lemma), given D(1) and dim 𝒩 = 3 (13A).
- **[PROOF, given 73.2, 73A, 74.1]** Theorem 74A: (PT) is empty.
- **[PROOF, given 73.1, 73.2, 73A item 4, 74.1]** Theorem 74B: in (TT), with h the highest stage of U, the second-highest stage of U is the top stage of the other triple.
- **[CONJECTURE]** (X2b′) is empty. The instruments are the two relations μ^{(k)}A ∈ 𝒩 and the difference trick of 74B step (2d).

**Residual (X2b′), precisely.** M = 0, T = {2}, Z′ = {2, e}, e ∈ {3, 4, f}.
- U_0 = {1, p_1, p_2}.
- G_1 = {a_1 < a_2 < h} and G_2 = {t_1 < t_2 < t_3} are triples, each with three q-values.
- U has the five distinct node values 0, γ_1, γ_2, c_{p_1}, c_{p_2}, none equal to 1.
- The two highest stages of U are h > t_3.
- p_1 and p_2 do not both lie above both second stages a_2 and t_2 (73A item 4).

**Where 12 stages is used.** In dim 𝒩 = 3: the complement of N_5 in 𝒩 is one row N′, so one heavy column fixes the eigen constant ω.

**Resting on.** Hand proofs, cited and not visible to me:
- 13A;
- the (α3) data for T = {2};
- 49A: dim N_5 = 2 and N_5 ⊂ 𝒩;
- Lemma 56.1 (Script BH ran);
- Fang's Lemma 6;
- (R0): no rule of degree 8 on five nodes contains 0 and 1.

**"New".** 74.1, 74A and 74B are not in the sources named in the brief.

**Agenda.**
- R: settled through 73A. Session 74's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress.
  - L-W4: empty except (X5-0), BU pending.
  - L-α3Z, M = 0: |Z′| = 3 empty except {2,4,6}, BW pending; |Z′| = 2 case (b) empty except (X2b′).
  - Open: case (a); Z = {1,2}; |Z′| = 4 to 6; the M = 1 sub-leaves; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 79.

**Plan** (about seven sessions after this one).
- 75: (X2b′), then case (a).
- 76: |Z′| = 4 to 6 and Z = {1,2}.
- 77: L-L2, L-K, L-M1m3.
- 78: F.
- 79: G in full, with H's ledger.
- 80: buffer and final G.

**Where session 75 should start.**
1. Referee 74.1, 74A and 74B. The points to check hardest are the column bookkeeping in 74A (the pair's mass is b_hψ(H)k in every column) and step (2b) of 74B (the dead row).
2. (X2b′), with the notation of 3.1. Normalize N′ = G(s³) + (H⁴/(4q_h))μ^{(1)}, so N′_h = 0. Column h then gives μ^{(1)}A = α″μ^{(2)} + ωN′ and μ^{(2)}A = c_2μ^{(2)} + ω_2N′.
   - Column t_3 sees only h, with mass B at H. This gives α_2, ξ_2 and N′_{t_3} = BH³ − b_{t_3}Γ⁴/4 in terms of B, and c_2q_{t_3}b_{t_3} = −ω_2N′_{t_3}.
   - The third-highest stage of U is a_2, t_2 or p_1. In each branch, subtract ρ times the upper column of the same triple, as in (2d). The three differences (s, s², eigen relation) are linear in two masses.
   - If ω_2 = 0, then μ^{(2)} is dead, a_{t_3,j} = 0 for j ≥ t_2, and 74.1 applies to G_1.
3. Case (a): N_5 = span(μ, ν′) with ν′ alive on Z′; U_0 is rigid by 73.1.

```json
{"session": 74, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with two zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2,e}), case (b): the residual (X2b) is cut to one stage order (hand proofs). Triple lemma 74.1: for a triple t_1 < t_2 < t_3 at one node with mu = b*q in N_5, if columns t_3, t_2 see above them only t_3 and at most one heavy q = 0 stage P between, the identities for Delta_2, Delta_3 in N_5 give q_{t_2} = q_{t_3} (no P), or with P force 1 - gamma = (2/3)(1 - c_P) and then mu A in N_4^0 gives 5/6 = 4/3. Theorem 74A: the pair-triple pattern (PT) is empty; the pair {g,h} contributes b_h psi(H) k with k = a_h - a_g in N_5 to every column, so it is transparent and 74.1 applies to the triple. Theorem 74B: with two triples (TT) no method exists unless the two highest stages off Z' are the top stages of the two triples: second-highest = second stage of the top triple falls to 74.1; second-highest = a q = 0 stage p_1 makes the lower triple's row dead, then 74.1 or a three-point collinearity (2 Gamma - 3H)^2 = 0 puts the lower triple on the node of p_1, against five distinct nodes. New residual (X2b'): two triples with tops at the two highest stages. Session 73 (73.1, 73.2, 73A) refereed, stands. (X5-0) of L-W4 waits for Script BU, pattern Z' = {2,4,6} for Script BW. Nothing run; Script BY checks the algebra.",
 "status": {"R": "settled through 73A; 74.1, 74A, 74B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0: |Z'| = 3 empty except pattern {2,4,6} (Script BW pending), |Z'| = 2 case (b) empty except residual (X2b') (two triples, tops at the two highest stages), case (a), Z = {1,2} and |Z'| = 4..6 open; open: M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: residual (X2b') (two triples, top stages h > t_3: columns t_3 and the third-highest stage with the two eigen relations), then case (a) of M = 0, |Z'| = 2",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 73.1 [CHECKED].**
- (a) μ and cμ kill E_4 (degrees 7 and 8, interpretation 0), and vanish on Z′ and at stage 12. N_4 = 𝒩 ⊕ ℝκ_4, and κ_4 vanishes on Z′. So if 𝒩 vanished on Z′, e_e would lie in E_4. I re-derived the contradiction: p = 0 by pairing with b∘r(c), then β = γ = 0 from two weighted nodes with q ≠ 0.
- (b), (c) A row on U_0 killing P_4(c) lies in 𝒩_0, which is supported on U_q.
- (d) Δ_2 = Δ_{t−1}: bCA − bA + b(1−c)²/2 = bCA − b(1−c²)/2 under D(1). Correct.

**Lemma 73.2 [CHECKED].**
- (a) uses cΔ_2 ∈ N_5.
- (b) uses c²Δ_2 ∈ N_4.
- (c) The rows on G_k orthogonal to (1, q) form the line ℝμ^{(k)}, all of whose entries are nonzero. This gives "pair or triple".
- (e) h ∈ U_q.

**Theorem 73A [CHECKED].**
- Identity (I): N_5A ⊂ N_4 and column 12 of A is zero. R_k lives on columns < t_2.
- Item 4: column r_1 gives Ψ ∝ I_{c_{r_1}}; column r_2 then contradicts Lemma 56.1.
- Items 2, 3: Δ_2·q² = 0, with μ^{(k)}·q² = 0 on a pair and ≠ 0 on a triple. g ∈ {3, 4, f} by (R0).

**Precision, no consequence.** In item 4 and in the definition of (X2b), "weighted U_0-stages with node ≠ 1" must exclude stage 1. Its row is zero and it lies above nothing, so nothing changes. Below, V := the stages of U_0 ∖ {1} with node ≠ 1.

No error found.

## 3. Work

### 3.1 Notation

Setting of session 73: D(1), c_12 = 1, M = 0, T = {2}, Z′ = {2, e}, case (b), N_5 = 𝒩_0 = span(μ^{(1)}, μ^{(2)}).

- s = 1 − t, W_i = 1 − c_i, J_W(ψ) = ∫_0^W ψ.
- For a polynomial ψ, the row G(ψ) has entries G_j(ψ) = Σ_t b_tψ(W_t)a_{tj} − b_jJ_{W_j}(ψ). It is Δ_φ with φ(t) = ψ(1 − t).
- **(F) [CHECKED]** G(1) = 0. G(ψ) ∈ 𝒩 for deg ψ ≤ 3, G(ψ) ∈ N_5 for deg ψ ≤ 2, and G(s) = −Δ_2. Rows with zero weight or node 1 contribute nothing when ψ(0) = 0.
- A column j "sees" a weighted stage t > j with W_t ≠ 0 through its mass b_ta_{tj} at the point W_t.

### 3.2 Lemma 74.1 (triple lemma) [PROOF, given D(1) and dim 𝒩 = 3]

**Data.**
- G = {t_1 < t_2 < t_3}: weighted stages at one node γ ≠ 1, with Γ = 1 − γ.
- μ = Σ_G b_tθ_te_t ∈ N_5, with θ_{t_3} ≠ 0 and ρ := θ_{t_2}/θ_{t_3} ≠ 1.
- 𝒩_0 = ℝμ ⊕ ℝε′ ⊂ 𝒩, with ε′ vanishing at t_2 and t_3.
- A linear map G̃ from {ψ : deg ψ ≤ 3, ψ(0) = 0} to 𝒩, with G̃(s), G̃(s²) ∈ 𝒩_0.
- 𝒞 = {t_2, t_3} (case I), or 𝒞 = {t_2, P, t_3} with t_2 < P < t_3, b_P ≠ 0, W := W_P ≠ 0 and 𝒩_0 vanishing at P (case II).
- For j ∈ 𝒞: G̃_j(ψ) = Σ_{t∈𝒞, t>j} b_ta_{tj}ψ(W_t) − b_jJ_{W_j}(ψ).

**Claim.** This is impossible.

**Proof.** Write G̃(s) = a_1μ + (·)ε′ and G̃(s²) = a_2μ + (·)ε′. Put β_2 = b_{t_2}, A_3 = b_{t_3}a_{t_3t_2}, A_P = b_Pa_{Pt_2}, σ = b_{t_3}a_{t_3P}.

- *Column t_3.* Nothing of 𝒞 lies above it. So a_1θ_{t_3} = −Γ²/2 and a_2θ_{t_3} = −Γ³/3.
- *Case I, column t_2.*
  - A_3Γ − β_2Γ²/2 = −ρβ_2Γ²/2.
  - A_3Γ² − β_2Γ³/3 = −ρβ_2Γ³/3.
  - The first gives A_3 = (1−ρ)β_2Γ/2. The second then leaves (1−ρ)β_2Γ³/6 = 0. Contradiction.
- *Case II, column P.* 𝒩_0 vanishes there, so σΓ = b_PW²/2 and σΓ² = b_PW³/3. Hence **Γ = 2W/3** and σ = 3b_PW/4.
- *Case II, column t_2.*
  - A_3Γ + A_PW = (1−ρ)β_2Γ²/2.
  - A_3Γ² + A_PW² = (1−ρ)β_2Γ³/3.
  - With W = 3Γ/2: A_P = −(2/9)(1−ρ)β_2Γ and **A_3 = (5/6)(1−ρ)β_2Γ**.
- *Third level.* Put N′ = G̃(s³) ∈ 𝒩.
  - N′_P = σΓ³ − b_PW⁴/4 = −(3/32)b_PWΓ³ ≠ 0. So 𝒩 = 𝒩_0 ⊕ ℝN′.
  - N′_{t_3} = −b_{t_3}Γ⁴/4.
  - N′_{t_2} = A_3Γ³ + A_PW³ − β_2Γ⁴/4 = β_2Γ⁴[(1−ρ)/12 − 1/4].
- *Eigen relation.* μ ∈ N_5 gives μA ∈ 𝒩, so μA = αε′ + α′μ + ωN′. On 𝒞 the row ε′ vanishes.
  - Column P: θ_{t_3}σ = ωN′_P, so ω = −8θ_{t_3}/Γ³.
  - Column t_3: 0 = α′b_{t_3}θ_{t_3} + ωN′_{t_3}, so α′ = −2Γ.
  - Column t_2: θ_{t_3}A_3 = α′β_2ρθ_{t_3} + ωN′_{t_2} = θ_{t_3}β_2Γ[−2ρ − (2/3)(1−ρ) + 2] = **(4/3)(1−ρ)β_2Γθ_{t_3}**.
- So 5/6 = 4/3. Contradiction. ∎

Replacing N′ by N′ + λμ changes α′ and nothing else.

### 3.3 Theorem 74A [PROOF, given 73.2, 73A, 74.1]

**Statement.** Pattern (PT) admits no method.

**Data (73A item 3).** G_1 = {g, h} with b_g = −b_h and q_g = q_h. G_2 = {t_1 < t_2 < t_3} lies below h. k = a_h − a_g = xμ^{(2)} with x ≠ 0. ε = e_g − e_h and N_5 = span(ε, k). H = W_h ≠ 0. G(s) = (b_hH²/2)ε, because G_h(s) = −b_hH²/2.

**Proof.**
- *The pair is transparent.* In every column j the pair contributes ψ(H)(b_ga_{gj} + b_ha_{hj}) = b_hψ(H)k_j, whatever the position of g. So G̃(ψ) := G(ψ) − b_hψ(H)k lies in 𝒩, and in N_5 for deg ψ ≤ 2. In G̃ only the triple and V carry mass.
- By 73A item 4 we may assume that at most one stage P of V lies above t_2.
- *Step 0: P is not above t_3.* Otherwise column P of G(s) reads −b_PW_P²/2 = 0. The pair's mass b_hk_P is zero, and no triple or V stage lies above P.
- *Γ ≠ 0.* Column t_3 of G(s) reads b_hHxb_{t_3}q_{t_3} − b_{t_3}Γ²/2 = 0, and the first term is nonzero.
- *Apply 74.1* with G = G_2, θ = q, ε′ = ε, 𝒩_0 = N_5 and this G̃.
  - Columns t_3 and t_2 see, in G̃, only t_3 and P. Column P sees only t_3.
  - ρ ≠ 1 because the triple has three q-values.
  - 𝒞 = {t_2, t_3} if no P exists; 𝒞 = {t_2, P, t_3} otherwise.
- Both cases are contradictory. ∎

**Corollary.** Case (b) of this sub-leaf is (TT) alone.

### 3.4 Theorem 74B [PROOF, given 73.1, 73.2, 73A item 4, 74.1]

**Setting (TT).** G_1 = {a_1 < a_2 < h} at H and G_2 = {t_1 < t_2 < t_3} at Γ. U_0 = {1, p_1, p_2} with p_1 > p_2 weighted.
- By 73.1(c) the five node values 0, γ_1, γ_2, c_{p_1}, c_{p_2} of U are distinct. None is 1: otherwise the weighted nodes are five values containing 0 and 1, or only four.
- So h is the highest stage of U, V = {p_1, p_2}, and all of H, Γ, W_1, W_2 are nonzero.
- ρ_k = the ratio of the q-values of the second and top stages of G_k; ρ_k ≠ 1.

**Statement.** No method exists unless the second-highest stage v of U is t_3.

**Proof.** v is a_2, t_3 or p_1.

**(1) v = a_2.** Columns h and a_2 see only h. 74.1, case I, with G = G_1, G̃ = G and ε′ = μ^{(2)}, gives a contradiction.

**(2) v = p_1.**

- **(2a)** Column p_1 sees only h. As in 74.1: H = 2W_1/3 and σ = b_ha_{h,p_1} = 3b_{p_1}W_1/4.
  - Put N′ = G(s³) + (H⁴/(4q_h))μ^{(1)}. Then N′_h = 0 and N′_{p_1} = −(3/32)b_{p_1}W_1H³ ≠ 0.
  - So 𝒩 = N_5 ⊕ ℝN′.
- **(2b) The lower triple is dead.** Write μ^{(2)}A = c_1μ^{(1)} + c_2μ^{(2)} + ω_2N′. The left side vanishes in columns p_1, h and t_3.
  - Column p_1 gives ω_2 = 0. Column h gives c_1 = 0. Column t_3 gives c_2 = 0.
  - So μ^{(2)}A = 0, and a_{t_3,j} = 0 for every j ≥ t_2.
- **(2c) a_2 > t_2.**
  - If p_2 > a_2, both p's lie above both second stages, and 73A item 4 applies.
  - If p_2 < a_2, column a_2 sees h, p_1 and t_3, the last with entry 0. Column p_1 sees h. 74.1, case II, with 𝒞 = {a_2, p_1, h}, gives a contradiction.
- **(2d) a_2 < t_2.** Then p_2 < t_2 by 73A item 4. Columns t_3 and t_2 see only h and p_1, since a_{t_3t_2} = 0.
  - Column h gives μ^{(1)}A = α″μ^{(2)} + ωN′. Column p_1 gives ω = −8q_h/H³.
  - For j ∈ {t_3, t_2} let B_j and C_j be the masses of h and p_1 divided by b_j. Then
    - B_jH + C_jW_1 − Γ²/2 = α_2q_j;
    - B_jH² + C_jW_1² − Γ³/3 = ξ_2q_j;
    - q_hB_j = α″q_j + ω(B_jH³ + C_jW_1³ − Γ⁴/4).
  - Subtract ρ_2 times the equations of t_3 from those of t_2. With D_B = B_{t_2} − ρ_2B_{t_3}, D_C likewise and W_1 = 3H/2:
    - D_B + (3/2)D_C = (1−ρ_2)Γ²/(2H);
    - D_B + (9/4)D_C = (1−ρ_2)Γ³/(3H²);
    - D_B + 3D_C = 2(1−ρ_2)Γ⁴/(9H³).
  - The abscissae 3/2, 9/4, 3 are equally spaced, so the right sides satisfy v_1 + v_3 = 2v_2. With g = Γ/H this is g²(2g − 3)² = 0.
  - Hence Γ = 3H/2 = W_1, that is γ_2 = c_{p_1}. This contradicts the five distinct node values.

So v = t_3. ∎

### 3.5 The residual (X2b′) [frame; nothing claimed beyond the STATE]

- Column t_3 sees only h, with mass B at H. So α_2q_{t_3}b_{t_3} = BH − b_{t_3}Γ²/2 and ξ_2q_{t_3}b_{t_3} = BH² − b_{t_3}Γ³/3.
- B ≠ 0 [PROOF]. Otherwise α_2 ≠ 0 forces q_{t_3} = −Γ²/(2α_2). Column h gives q_h = −H²/(2α_1). Then Δ_2·q² = 0 and the exact values of ξ_1, ξ_2 are further constraints, to be used.
- The third-highest stage of U is a_2, t_2 or p_1. I give no count: the tree was not written out.

## 4. Computations to run

**Script BY (session 74).**

*Purpose.* It checks the algebra of Lemma 74.1 (both cases and the independence of the normalization of N′), the translation used in Theorem 74A, and the collinearity step (2d) of Theorem 74B. It decides nothing; the proofs are by hand.

*Confirms.* ALL PASS.

*Refutes.* A FAIL in C reopens 74.1, and with it 74A and steps (1), (2c) of 74B. A FAIL in P reopens 74A. A FAIL in T reopens step (2d).

*Expected time.* A few seconds.

```python
import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

R = sp.Rational
G, W, H, rho, b2, b3, bP, th3, lam = sp.symbols('G W H rho b2 b3 bP th3 lam', nonzero=True)
A3, AP, sg, al = sp.symbols('A3 AP sg al')

# ---------- C: Lemma 74.1 ----------
a1 = -G**2/(2*th3)          # column t3, psi = s
a2 = -G**3/(3*th3)          # column t3, psi = s^2

# case I
e1 = A3*G - b2*G**2/2 - a1*b2*rho*th3
e2 = A3*G**2 - b2*G**3/3 - a2*b2*rho*th3
A3I = sp.solve(e1, A3)[0]
out("C1 case I: remaining equation is (1-rho) b2 G^3/6 = 0",
    sp.simplify(e2.subs(A3, A3I) - (1 - rho)*b2*G**3/6) == 0)

# case II, column P
sgv = bP*W**2/(2*G)
r = sp.expand((sg*G**2 - bP*W**3/3).subs(sg, sgv))
out("C2 column P: residual = bP W^2 (3G - 2W)/6, hence G = 2W/3",
    sp.simplify(r - bP*W**2*(3*G - 2*W)/6) == 0)
Wv = 3*G/2
sgv = sp.simplify(sgv.subs(W, Wv))
out("C3 sigma = 3 bP W/4", sp.simplify(sgv - 3*bP*Wv/4) == 0)

# case II, column t2
f1 = A3*G + AP*Wv - b2*G**2/2 - a1*b2*rho*th3
f2 = A3*G**2 + AP*Wv**2 - b2*G**3/3 - a2*b2*rho*th3
s2 = sp.solve([f1, f2], [A3, AP], dict=True)[0]
out("C4 A3 = (5/6)(1-rho) b2 G and AP = -(2/9)(1-rho) b2 G",
    sp.simplify(s2[A3] - R(5, 6)*(1 - rho)*b2*G) == 0
    and sp.simplify(s2[AP] + R(2, 9)*(1 - rho)*b2*G) == 0)

# third level; lam = freedom N' -> N' + lam*mu
NP = sgv*G**3 - bP*Wv**4/4
N3 = -b3*G**4/4 + lam*b3*th3
N2 = s2[A3]*G**3 + s2[AP]*Wv**3 - b2*G**4/4 + lam*b2*rho*th3
out("C5 N'_P = -(3/32) bP W G^3 (nonzero)", sp.simplify(NP + R(3, 32)*bP*Wv*G**3) == 0)
om = sp.simplify(th3*sgv/NP)
out("C6 omega = -8 theta_3 / G^3", sp.simplify(om + 8*th3/G**3) == 0)
alv = sp.solve(al*b3*th3 + om*N3, al)[0]
out("C7 alpha' = -2G at lam = 0", sp.simplify(alv.subs(lam, 0) + 2*G) == 0)
rhs = sp.simplify(alv*b2*rho*th3 + om*N2)
out("C8 eigen relation at t2: right side = (4/3)(1-rho) b2 G theta_3, independent of lam",
    sp.simplify(rhs - R(4, 3)*(1 - rho)*b2*G*th3) == 0)
gap = sp.simplify(th3*s2[A3] - rhs)
out("C9 case II: gap = -(1/2)(1-rho) b2 G theta_3 (5/6 against 4/3)",
    sp.simplify(gap + (1 - rho)*b2*G*th3/2) == 0)

# ---------- P: Theorem 74A, the pair is transparent ----------
bh, x, q3, xi = sp.symbols('bh x q3 xi', nonzero=True)
xv = sp.solve(bh*x*b3*q3*H - b3*G**2/2, x)[0]            # column t3 of G(s) = (bh H^2/2) eps
xiv = sp.solve(bh*x*b3*q3*H**2 - b3*G**3/3 - xi*x*b3*q3, xi)[0].subs(x, xv)
out("P1 G~(s) = G(s) - bh H k has mu-coefficient a1 with a1 q3 = -G^2/2",
    sp.simplify(-bh*H*xv*q3 + G**2/2) == 0)
out("P2 G~(s^2) = G(s^2) - bh H^2 k has mu-coefficient a2 with a2 q3 = -G^3/3",
    sp.simplify((xiv - bh*H**2)*xv*q3 + G**3/3) == 0)
out("P3 x is nonzero exactly when G is nonzero: x = G^2/(2 bh q3 H)",
    sp.simplify(xv - G**2/(2*bh*q3*H)) == 0)

# ---------- T: Theorem 74B, step (2d) ----------
DB, DC, thh = sp.symbols('DB DC thh')
W1 = 3*H/2
omT = -8*thh/H**3
r1 = DB*H + DC*W1 - (1 - rho)*G**2/2
r2 = DB*H**2 + DC*W1**2 - (1 - rho)*G**3/3
r3 = thh*DB - omT*(DB*H**3 + DC*W1**3 - (1 - rho)*G**4/4)
sT = sp.solve([r1, r2], [DB, DC], dict=True)[0]
res = sp.factor(sp.simplify(r3.subs(sT)))
target = (1 - rho)*G**2*(2*G - 3*H)**2
ratio = sp.simplify(res/target)
out("T1 difference system: residual = const * thh (1-rho) G^2 (2G-3H)^2 / H^3, const != 0",
    sp.simplify(ratio*H**3/thh).is_number and sp.simplify(ratio*H**3/thh) != 0)
g = sp.symbols('g')
M = sp.Matrix([[1, R(3, 2), g**2/2], [1, R(9, 4), g**3/3], [1, 3, 2*g**4/9]])
d = sp.factor(M.det())
c = sp.simplify(d/(g**2*(2*g - 3)**2))
out("T2 collinearity determinant = const * g^2 (2g-3)^2, const != 0", c.is_number and c != 0)
sgT = sp.symbols('sgT')
NpT = (R(3, 4)*bP*W1)*H**3 - bP*W1**4/4
out("T3 (2a): N'_{p1} = -(3/32) b W1 H^3 and omega = -8 thh/H^3",
    sp.simplify(NpT + R(3, 32)*bP*W1*H**3) == 0
    and sp.simplify(thh*R(3, 4)*bP*W1/NpT - omT) == 0)

# ---------- I: independence used through 73A item 4 (variable s) ----------
Y = sp.symbols('Y', nonzero=True)
M3 = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Y**2/2, Y**3/3, Y**4/4]])
c3 = sp.simplify(M3.det()/(W**4*Y**2*(Y - W)**2))
out("I1 delta_W, J_W, J_Y independent on s*P_2: det = const W^4 Y^2 (Y-W)^2, const != 0",
    c3.is_number and c3 != 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 75, 2026-12-11 16:23, 14 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BY were not given to me, so (X5-0) of L-W4 still waits for BU and pattern Z′ = {2,4,6} of L-α3Z for BW.

- **R.** Lemma 74.1 and Theorems 74A, 74B are re-derived constant by constant and stand. One label in session 74's frame 3.5 is wrong ("B ≠ 0 [PROOF]" is not a proof); nothing rests on it.
- **E, leaf L-α3Z, sub-leaf M = 0, |Z′| = 2, T = {2}, case (b): the residual (X2b′) is empty (Theorem 75A, hand proof).** With 73A, 74A and 74B, case (b) is empty.
- **Tool (Lemma 75.2, two-top fold).** When the two highest stages of U are the tops of the two triples, 𝒩 has a row N′ vanishing at both tops. Every lower column then obeys one reduced identity with a single functional Φ. The third-highest column forces Φ ∝ J_W, and the fourth or fifth column contradicts the independence of δ_W, J_W, J_Y.
- The proof uses no node arithmetic, no quadrature, and neither Δ_2A ∈ N_5 nor Δ_2·q² = 0.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty except Z′ = {2,4,6}: BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | **empty: proof** | 73.1, 73.2, 73A, 74.1, 74A, 74B, **75.1, 75.2, 75A** |
| L-α3Z, M = 0, \|Z′\| = 2, case (a) (Z′ = {2,e} with Δ_2(e) ≠ 0; Z′ = T = {2,t}) | open: framed (3.5) | 49C, 73.1 |
| L-α3Z, M = 0: Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** Lemma 74.1 (both cases, all constants), Theorem 74A, Theorem 74B (steps 1, 2a to 2d).
- **[ERROR, no consequence]** Session 74, 3.5: "B ≠ 0 [PROOF]" gives no contradiction for B = 0. It is a remark, not a proof. 75A does not use B ≠ 0.
- **[PROOF, given 73.1]** Lemma 75.1: in (TT) the five node values of U are distinct and none is 1.
- **[PROOF, given 13A, 73.2]** Lemma 75.2: the reduced identity (I′).
- **[PROOF, given 75.1, 75.2]** Theorem 75A: (X2b′) is empty.
- **[CHECKED]** The frame of case (a) for T = {2} (49C(a)), re-derived from 73.1 and 49A (3.5).

**Where 12 stages is used.** In dim 𝒩 = 3: after the two triple rows, one row N′ is left, so one functional Φ. At 13 stages dim 𝒩 = 4 and two functionals remain.

**Resting on.** Hand proofs, cited and not visible to me:
- 13A (dim 𝒩 = 3);
- the (α3) data for T = {2};
- 49A (dim N_5 = 2, N_5 ⊂ 𝒩);
- 73.1 (rows of 𝒩 vanishing on Z′ are span(μ, cμ));
- 73.2 (in (TT): N_5 = span(μ^{(1)}, μ^{(2)}), three distinct nonzero q-values per triple);
- (R0): no rule of degree 8 on five nodes contains 0 and 1 (Script BL ran).

Script BH confirmed the determinant of Lemma 56.1; I recomputed its s-variable form by hand (3.3).

**"New".** 75.2 and 75A are not in the sources named in the brief.

**Agenda.**
- R: settled through 74B. Session 75's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress.
  - L-W4: empty except (X5-0), BU pending.
  - L-α3Z, M = 0: |Z′| = 3 empty except {2,4,6}, BW pending; |Z′| = 2 case (b) empty.
  - Open: case (a); Z = {1,2}; |Z′| = 4 to 6; the M = 1 sub-leaves; L-L2; L-K; L-M1m3.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 80.

**Plan** (about six sessions after this one).
- 76: case (a) of M = 0, |Z′| = 2.
- 77: |Z′| = 4 to 6 and Z = {1,2}.
- 78: L-L2, L-K, L-M1m3.
- 79: F.
- 80: G in full, with H's ledger.
- 81: buffer and final G.

**Where session 76 should start.**
1. Referee 75.1, 75.2, 75A. Check hardest the cancellation of the δ_H term in (I′) for columns in G_2 (it uses e/q_h = B/(b_{t_3}q_{t_3})), and the claim that the fifth-highest stage of U exists and is weighted.
2. Case (a) with T = {2}, Z′ = {2, e}, from the frame of 3.5: N_5 = span(μ, Δ_2), 𝒩 = span(μ, cμ, Δ_2), (c − c_e)Δ_2 = κμ, Δ_2(e) ≠ 0.
   - For κ ≠ 0, every weighted stage with q = 0 and node ≠ c_e is a non-carrier of all of 𝒩, so its column reads Σ m_tδ_{W_t} = b_jJ_{W_j} on 𝒮. Count these stages (at most four besides stage 1, by 73.1) and run the top-two argument on the two highest of them.
   - For κ = 0, Δ_2 sits on the node of e; Lemma 42.1 and the dead-Δ_2 lemma of session 67 are the instruments.
3. Then Z′ = T = {2, t}.

```json
{"session": 75, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with two zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2,e}), case (b): the residual (X2b') (two triples, tops at the two highest stages off Z') is empty by hand proof (Theorem 75A), so case (b) is empty (with 73A, 74A, 74B). Tool (Lemma 75.2, two-top fold): N_4^0 has a row N' vanishing at both tops h > t_3; with mu^(2)A = w_2 N', mu^(1)A = e mu^(2) + w_1 N', every lower column j obeys N'_j Phi + R1_j delta_H + R2_j delta_Gamma + sum over q = 0 stages above of m delta_W = btilde_j J_{W_j} on cubics vanishing at 0, with one functional Phi and btilde_j != 0. The third-highest stage v gives Phi proportional to J_{W_v}; the fourth must share the node of v (so v is the second stage of a triple and the fourth its first), and the fifth contradicts the independence of delta_W, J_W, J_Y. No node arithmetic, no quadrature, no use of Delta_2 A in N_5. Session 74 (74.1, 74A, 74B) refereed, stands; its side remark 'B != 0 [PROOF]' is not a proof (no consequence). Frame of case (a) re-derived: N_5 = span(mu, Delta_2), (c - c_e) Delta_2 = kappa mu. (X5-0) of L-W4 waits for Script BU, pattern Z' = {2,4,6} for Script BW. Nothing run; Script BZ checks the algebra and tests the raw column systems by Groebner bases.",
 "status": {"R": "settled through 74B; 75.1, 75.2, 75A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0: |Z'| = 3 empty except pattern {2,4,6} (Script BW pending), |Z'| = 2 with T = {2} case (b) empty (75A), case (a), Z = {1,2} and |Z'| = 4..6 open; open: M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 80", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: case (a) of M = 0, |Z'| = 2 (N_5 = span(mu, Delta_2), (c - c_e) Delta_2 = kappa mu; non-carrier columns of the q = 0 stages), then Z' = T = {2,t}",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 74.1 [CHECKED].**
- *Case I.* Column t_3 gives a_1θ_{t_3} = −Γ²/2 and a_2θ_{t_3} = −Γ³/3. Column t_2 gives A_3 = (1−ρ)β_2Γ/2 and then (1−ρ)β_2Γ³/6 = 0. Contradiction.
- *Case II.*
  - Column P: σΓ = b_PW²/2 and σΓ² = b_PW³/3, so Γ = 2W/3 and σ = 3b_PW/4.
  - Column t_2 with W = 3Γ/2: A_3 + (3/2)A_P = (1−ρ)β_2Γ/2 and A_3 + (9/4)A_P = (1−ρ)β_2Γ/3. Hence A_P = −(2/9)(1−ρ)β_2Γ and A_3 = (5/6)(1−ρ)β_2Γ.
  - N′_P = b_PWΓ³(3/4 − 27/32) = −(3/32)b_PWΓ³. N′_{t_2} = β_2Γ⁴[(1−ρ)(5/6 − 3/4) − 1/4].
  - ω = −8θ_{t_3}/Γ³ and α′ = −2Γ. Column t_2 of the eigen relation: θ_{t_3}β_2Γ[−2ρ + 2 − (2/3)(1−ρ)] = (4/3)(1−ρ)β_2Γθ_{t_3}.
  - So 5/6 = 4/3. Contradiction.

**Theorem 74A [CHECKED].**
- The pair's mass in column j is b_hψ(H)k_j also when g < j < h, because then a_{gj} = 0 and k_j = a_{hj}.
- Step 0 holds whether P lies between t_3 and h or above h.
- Column t_3 of G(s) gives x = Γ²/(2b_hq_{t_3}H), so Γ ≠ 0.
- After translation by b_hψ(H)k, the hypotheses of 74.1 hold with ε′ = e_g − e_h.

**Theorem 74B [CHECKED].**
- (1) Case I of 74.1 with ε′ = μ^{(2)}.
- (2a) N′_h = 0 and N′_{p_1} = −(3/32)b_{p_1}W_1H³.
- (2b) Columns p_1, h, t_3 give ω_2 = c_1 = c_2 = 0.
- (2c) 𝒞 = {a_2, p_1, h}, with the entry a_{t_3,a_2} = 0.
- (2d) The three difference equations have right sides g²/2, g³/3, 2g⁴/9 (times (1−ρ_2)H) at the abscissae 3/2, 9/4, 3. Collinearity is 9 + 4g² = 12g, that is (2g − 3)² = 0.

**[ERROR, no consequence]** In 3.5, "B ≠ 0 [PROOF]" lists consequences of B = 0 and ends with "to be used". No contradiction is derived, so this is a remark. No theorem of session 74 uses it, and 75A below does not.

## 3. Work

### 3.1 Setting and notation

D(1), c_12 = 1, M = 0, T = {2}, Z′ = {2, e}, case (b), pattern (TT) of session 73.

- U = the nine stages below 12 off Z′. U_0 = {1, p_1, p_2} (q = 0), with p_1 > p_2.
- G_1 = {a_1 < a_2 < h} at node γ_1 and G_2 = {t_1 < t_2 < t_3} at node γ_2: weighted stages, with three distinct nonzero q-values in each.
- H = 1 − γ_1, Γ = 1 − γ_2, W_j = 1 − c_j.
- μ^{(k)} = Σ_{G_k} b_tq_te_t, and N_5 = span(μ^{(1)}, μ^{(2)}) ⊂ 𝒩 (73.2).
- 𝒮 = {ψ : deg ψ ≤ 3, ψ(0) = 0}. δ_W(ψ) = ψ(W) and J_W(ψ) = ∫_0^W ψ are functionals on 𝒮.
- G(ψ) ∈ 𝒩 for ψ ∈ 𝒮, with G_j(ψ) = Σ_{t>j} m_{tj}ψ(W_t) − b_jJ_{W_j}(ψ) and m_{tj} = b_ta_{tj}. The sum runs over the stages t ∈ U above j: stage 12 has W = 0, and Z′ has zero weight.
- **(X2b′):** the two highest stages of U are h > t_3.

### 3.2 Lemma 75.1 (node separation) [PROOF, given 73.1 and (R0)]

**Statement.** In (TT) the node values 0, γ_1, γ_2, c_{p_1}, c_{p_2} are pairwise distinct and none is 1.

**Proof.**
- Let ρ be a row supported on stages of U at one node value, with Σρ = 0 and ρ·q = 0. It kills P_4(c), e_2, q and cq, hence E_4. It vanishes at stage 12 and on Z′. By 73.1, ρ ∈ span(μ^{(1)}, μ^{(2)}).
- If a stage of U_0 shared a node with G_k, that node group would have four stages and a space of such rows of dimension ≥ 2. Its rows would lie in the line ℝμ^{(k)}. Contradiction.
- If two stages of U_0 shared a node, their difference would be such a row and would vanish on U_0. Contradiction.
- γ_1 ≠ γ_2 by 73.2.
- If one of the four values were 1, the weighted node values would be five containing 0 and 1 (b_1 ≠ 0), against (R0), or at most four (b_1 = 0). ∎

### 3.3 Lemma 75.2 (two-top fold) [PROOF, given 13A and 73.2]

**Setting.** (X2b′). Put B = b_ha_{h,t_3}.

**(a) The row N′.** The map 𝒩 → ℝ², ρ ↦ (ρ_h, ρ_{t_3}), sends μ^{(1)} to (b_hq_h, 0) and μ^{(2)} to (0, b_{t_3}q_{t_3}). Since dim 𝒩 = 3, its kernel is a line ℝN′, and 𝒩 = span(μ^{(1)}, μ^{(2)}, N′).

**(b) Coordinates of G.** Write G(ψ) = λ_1(ψ)μ^{(1)} + λ_2(ψ)μ^{(2)} + Λ(ψ)N′.
- Column h sees nothing: λ_1 = −J_H/q_h.
- Column t_3 sees only h: λ_2 = (Bδ_H − b_{t_3}J_Γ)/(b_{t_3}q_{t_3}).
- Λ is some functional on 𝒮. Nothing about it is needed.

**(c) Eigen relations.** μ^{(k)} ∈ N_5, so μ^{(k)}A kills E_4 and has zero entry in column 12. Hence μ^{(k)}A ∈ 𝒩.
- μ^{(2)}A vanishes in columns h and t_3: **μ^{(2)}A = ω_2N′**.
- μ^{(1)}A vanishes in column h and equals q_hB in column t_3: **μ^{(1)}A = eμ^{(2)} + ω_1N′**, with e = q_hB/(b_{t_3}q_{t_3}).

Column by column, for j ∈ U:
- (E1) Σ_{t∈G_1, t>j} q_tm_{tj} = eμ^{(2)}_j + ω_1N′_j;
- (E2) Σ_{t∈G_2, t>j} q_tm_{tj} = ω_2N′_j.

**(d) Reduced identity.** Put
- Φ = (ω_1/q_h)δ_H + (ω_2/q_{t_3})δ_Γ − Λ;
- R¹_j = Σ_{t∈G_1, j<t<h} (1 − q_t/q_h)m_{tj}, and R²_j likewise with t_3;
- β̃_j = b_j for j ∈ U_0, b_j(1 − q_j/q_h) for j ∈ G_1, b_j(1 − q_j/q_{t_3}) for j ∈ G_2.

**Claim.** For every weighted j ∈ U below t_3,

  **(I′)  N′_jΦ + R¹_jδ_H + R²_jδ_Γ + Σ_{p∈U_0, p>j} m_{pj}δ_{W_p} = β̃_jJ_{W_j}  on 𝒮,**

and β̃_j ≠ 0.

**Proof.**
- In column j of G, split each mass of a G_1-stage as m = (q_t/q_h)m + (1 − q_t/q_h)m. By (E1) the first parts sum to (eμ^{(2)}_j + ω_1N′_j)/q_h. The same split on G_2 with (E2) gives ω_2N′_j/q_{t_3}.
- The right side of column j is −(μ^{(1)}_j/q_h)J_H + μ^{(2)}_j(Bδ_H − b_{t_3}J_Γ)/(b_{t_3}q_{t_3}) + N′_jΛ.
- The two δ_H terms carrying μ^{(2)}_j cancel, because e/q_h = B/(b_{t_3}q_{t_3}).
- The J-terms combine to β̃_jJ_{W_j}, since W_j = H on G_1 and W_j = Γ on G_2.
- β̃_j ≠ 0 because each triple has three distinct q-values and every stage of U other than 1 is weighted. ∎

**(e) Independence [CHECKED by hand].** In the basis s, s², s³ of 𝒮,

  det(δ_W, J_W, J_Y) = −W⁴Y²(Y − W)²/24.

So δ_W, J_W, J_Y are independent for W ≠ Y, both nonzero. This is Lemma 56.1 in the variable s.

### 3.4 Theorem 75A [PROOF, given 75.1, 75.2]

**Statement.** The residual (X2b′) admits no method. Hence case (b) of the sub-leaf M = 0, T = {2}, Z′ = {2, e} is empty.

**Proof.** Let v > v′ > v″ be the third, fourth and fifth highest stages of U. U has nine stages and stage 1 is its lowest, so all three are weighted. By 75.1 their W-values are nonzero, and two stages of U share a node only inside one triple.

- **Column v.** Only h and t_3 lie above v, so R¹_v = R²_v = 0 and no U_0-stage lies above. (I′) reads N′_vΦ = β̃_vJ_{W_v}. The right side is nonzero, so N′_v ≠ 0 and **Φ = κ_vJ_{W_v}** with κ_v ≠ 0.
- **Column v′.** Above v′ lie h, t_3 and v. The only extra term is x·δ_{W_v}, where x = m_{v,v′} times a factor. So
  N′_{v′}κ_vJ_{W_v} + xδ_{W_v} = β̃_{v′}J_{W_{v′}}.
  If W_{v′} ≠ W_v, (e) forces β̃_{v′} = 0, a contradiction. So c_{v′} = c_v, and v, v′ lie in one triple G_k. Hence v is its second stage and v′ its first. In particular v ≠ p_1.
- **Column v″.** Above v″ lie h, t_3, v, v′: all of G_k and the top of the other triple. No U_0-stage lies above, and the R-term of the other triple is empty. So
  N′_{v″}κ_vJ_{W_v} + R^k_{v″}δ_{W_v} = β̃_{v″}J_{W_{v″}}.
  G_k has only three stages, so v″ ∉ G_k and W_{v″} ≠ W_v. By (e), β̃_{v″} = 0. Contradiction.

So (X2b′) is empty. Session 73's (X2b) was "(PT) or (TT)". 74A empties (PT), 74B reduces (TT) to (X2b′), and 73A covers the other patterns. So case (b) is empty. ∎

**Remarks.**
- The proof never uses Δ_2A ∈ N_5, Δ_2·q² = 0, G(s) ∈ N_5 or the position of e. A zero-weight stage carries no mass.
- A dead lower triple (ω_2 = 0) needs no separate treatment: Φ is then −Λ plus a δ_H term, and the same three columns apply.
- Side computation, not used [PROOF]: Δ_2 = d_1μ^{(1)} + d_2μ^{(2)} with d_1 = H²/(2q_h) and d_1m_1 + d_2m_2 = 0, where m_k = Σ_{G_k} b_tq_t³ ≠ 0. Then Δ_2A ∈ N_5 gives ω_1/m_1 = ω_2/m_2 and Δ_2A = d_1eμ^{(2)}.

### 3.5 Frame of case (a), T = {2}, Z′ = {2, e} [CHECKED: 49C(a) re-derived from 73.1, 73.2, 49A]

- Δ_2(2) = 0 because e_2 ∈ E_2. Case (a) is "Δ_2 does not vanish on Z′" (73.2), so **Δ_2(e) ≠ 0**.
- 𝒩_0 := span(μ, cμ) is the set of rows of 𝒩 vanishing on Z′ (73.1). Δ_2 ∉ 𝒩_0, so **𝒩 = span(μ, cμ, Δ_2)**.
- N_5 is 2-dimensional (49A) and contains Δ_2 and μ. So **N_5 = span(μ, Δ_2)** and cμ ∉ N_5.
- (c − c_e)Δ_2 lies in N_5 and vanishes on Z′. So **(c − c_e)Δ_2 = κμ**.
- If κ ≠ 0: on a weighted stage i with c_i ≠ c_e, Δ_2(i) = κb_iq_i/(c_i − c_e). A weighted stage with q = 0 off the node c_e carries no row of 𝒩, and its column reads Σ_{t>j} m_{tj}δ_{W_t} = b_jJ_{W_j} on 𝒮.
- If κ = 0: Δ_2 sits on the node of e.

Nothing is claimed beyond this frame.

## 4. Computations to run

**Script BZ (session 75).**

*Purpose.* It checks:
- the determinant of 75.2(e);
- the reduced identity (I′) symbolically, for the three column types;
- the linear-algebra steps of 75A;
- independently of the reduction, the raw column systems (identity plus (E1), (E2), with Λ, ω_1, ω_2, N′ and all masses unknown) at rational sample data. A Gröbner basis equal to [1] is expected for every stage order that 75A excludes. The order (a_2, a_1), which the proof allows, serves as a control with a basis different from [1].

It decides nothing; the proof is by hand.

*Confirms.* ALL PASS.

*Refutes.* A FAIL in B reopens 75.2. A FAIL in C or D reopens 75A at the stage order named. A FAIL of the control D0 means the raw test has no power.

*Expected time.* Seconds; under two minutes if the Gröbner bases are slow.

```python
import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

R = sp.Rational
def dl(W):                      # delta_W on the basis s, s^2, s^3
    return sp.Matrix([[W, W**2, W**3]])
def J(W):                       # J_W = int_0^W
    return sp.Matrix([[W**2/2, W**3/3, W**4/4]])

H, Gm, W, Y, Wp = sp.symbols('H Gm W Y Wp', nonzero=True)

# ---------- A: independence ----------
d = sp.Matrix.vstack(dl(W), J(W), J(Y)).det()
out("A1 det(delta_W, J_W, J_Y) = -W^4 Y^2 (Y-W)^2/24",
    sp.simplify(d + W**4*Y**2*(Y - W)**2/24) == 0)
m2 = sp.Matrix([[H, H**2], [H**2/2, H**3/3]]).det()
out("A2 delta_H, J_H independent (minor = -H^4/6)", sp.simplify(m2 + H**4/6) == 0)

# ---------- B: the reduced identity (I') ----------
qh, q3, b3, B, w1, w2, N, L1, L2, L3 = sp.symbols('qh q3 b3 B w1 w2 N L1 L2 L3')
mh, ma, m3, mt, mp, qa, qt, bj, qj = sp.symbols('mh ma m3 mt mp qa qt bj qj')
lam1 = -J(H)/qh
lam2 = (B*dl(H) - b3*J(Gm))/(b3*q3)
Lam = sp.Matrix([[L1, L2, L3]])
e = qh*B/(b3*q3)
Phi = (w1/qh)*dl(H) + (w2/q3)*dl(Gm) - Lam
out("B0 column t3 fixes lambda_2",
    (B*dl(H) - b3*J(Gm) - lam2*b3*q3).applyfunc(sp.simplify) == sp.zeros(1, 3))
for typ in ('U0', 'G1', 'G2'):
    if typ == 'U0':
        mu1, mu2, Wj, bt = 0, 0, W, bj
    elif typ == 'G1':
        mu1, mu2, Wj, bt = bj*qj, 0, H, bj*(1 - qj/qh)
    else:
        mu1, mu2, Wj, bt = 0, bj*qj, Gm, bj*(1 - qj/q3)
    sol = sp.solve([qh*mh + qa*ma - e*mu2 - w1*N, q3*m3 + qt*mt - w2*N], [mh, m3], dict=True)[0]
    I = (mh + ma)*dl(H) + (m3 + mt)*dl(Gm) + mp*dl(Wp) - bj*J(Wj) - (mu1*lam1 + mu2*lam2 + N*Lam)
    Ip = N*Phi + (1 - qa/qh)*ma*dl(H) + (1 - qt/q3)*mt*dl(Gm) + mp*dl(Wp) - bt*J(Wj)
    diff = (I.subs(sol) - Ip).applyfunc(sp.simplify)
    out("B reduced identity (I'), column of type " + typ, diff == sp.zeros(1, 3))

# ---------- C: the linear steps of Theorem 75A ----------
x1, x2, x3 = sp.symbols('x1 x2 x3')
s1 = sp.solve(list(x1*J(W) + x2*dl(W) - x3*J(Y)), [x1, x2, x3], dict=True)
out("C1 other node: x1 J_W + x2 delta_W = x3 J_Y forces x3 = 0",
    len(s1) == 1 and all(sp.simplify(s1[0].get(v, v)) == 0 for v in (x1, x2, x3)))
s2 = sp.solve(list(x1*J(H) + x2*dl(H) - x3*J(H)), [x1, x2], dict=True)
out("C2 same node: forces x2 = 0, x1 = x3 (no contradiction)",
    len(s2) == 1 and sp.simplify(s2[0][x2]) == 0 and sp.simplify(s2[0][x1] - x3) == 0)

# ---------- D: raw column systems at sample data ----------
Hn, Gn, W1n, W2n = R(1, 3), R(1, 2), R(3, 5), R(4, 5)
qhn, q3n, b3n, Bn = sp.Integer(1), sp.Integer(1), R(1, 5), R(2, 3)
lam1n = -J(Hn)/qhn
lam2n = (Bn*dl(Hn) - b3n*J(Gn))/(b3n*q3n)
en = qhn*Bn/(b3n*q3n)
# name: (group, q, W, b)
spec = {'h': (1, qhn, Hn, None), 't3': (2, q3n, Gn, None),
        'p1': (0, 0, W1n, R(1, 7)), 'p2': (0, 0, W2n, R(1, 9)),
        'a2': (1, 2, Hn, R(1, 11)), 'a1': (1, 3, Hn, R(1, 13)),
        't2': (2, R(5, 2), Gn, R(1, 6)), 't1': (2, R(-1, 2), Gn, R(1, 8))}

def system(order, N0):
    L = sp.symbols('L1:4'); w = sp.symbols('w1:3')
    LamN = sp.Matrix([list(L)])
    eqs, unk, first = [], list(L) + list(w), []
    for k, name in enumerate(order):
        g, qj_, Wj, bj_ = spec[name]
        Nj = N0 if k == 0 else sp.Symbol('n%d' % k)
        if k > 0:
            unk.append(Nj)
        mu1 = bj_*qj_ if g == 1 else 0
        mu2 = bj_*qj_ if g == 2 else 0
        row = -bj_*J(Wj) - mu1*lam1n - mu2*lam2n - Nj*LamN
        e1 = -en*mu2 - w[0]*Nj
        e2 = -w[1]*Nj
        for i, t in enumerate(['h', 't3'] + order[:k]):
            gt, qt_, Wt, _ = spec[t]
            m = sp.Symbol('m%d_%d' % (k, i))
            unk.append(m)
            if k == 0:
                first.append(m)
            row = row + m*dl(Wt)
            if gt == 1:
                e1 += qt_*m
            if gt == 2:
                e2 += qt_*m
        eqs += [sp.expand(z) for z in list(row) + [e1, e2]]
    return eqs, unk, first

def empty(order):
    eq0, _, first = system(order, sp.Integer(0))
    z = sp.linsolve(eq0[:5], first) == sp.S.EmptySet       # N'_v = 0 is impossible
    eq1, unk, _ = system(order, sp.Integer(1))             # scale N'_v = 1
    Gb = sp.groebner(eq1, *unk, order='grevlex')
    return z, list(Gb.exprs) == [sp.Integer(1)]

z, g = empty(['a2', 'a1'])
out("D0 control: order (a2, a1) alone is consistent", z and not g)
for order in (['p1', 'p2'], ['p1', 'a2'], ['p1', 't2'],
              ['a2', 't2'], ['a2', 'p1'], ['t2', 'a2'], ['t2', 'p1'],
              ['a2', 'a1', 't2'], ['a2', 'a1', 'p1'],
              ['t2', 't1', 'a2'], ['t2', 't1', 'p1']):
    z, g = empty(order)
    out("D raw system empty for the order h, t3, " + ", ".join(order), z and g)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 76, 2026-12-11 16:39, 16 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to BZ were not given to me, so (X5-0) of L-W4 still waits for BU and pattern Z′ = {2,4,6} of L-α3Z for BW.

- **R.** Lemmas 75.1, 75.2 and Theorem 75A are re-derived and stand, including the two points session 75 flagged (the δ_H cancellation and the fifth-highest stage).
- **E, leaf L-α3Z, sub-leaf M = 0, T = {2}, Z′ = {2, e}, case (a) (Δ_2(e) ≠ 0).** Not closed. This session cuts it and reduces one part to a rigid top (hand proofs).
  - **Lemma 76.1 (node count).** μ = b∘q sits on exactly 2, exactly 4, or at least 7 node values. With at least 3, every node carries at most two stages of U, and two stages of U at one node have different q.
  - **Lemma 76.2.** If κ = 0 and μ sits on at least three node values (sub-leaf **(a0)**), then Δ_2 = d(e_e − e_g): e is a zero-weight copy of a weighted stage g on E_6. Further g > e, c_g ≠ 1, and g = 11, or g = 10 with stage 11 at node 1 and q_11 = 0.
  - **Theorem 76A.** In (a0), with j_1 > j_2 > j_3 the three highest visible classes below g: c_{j_2} = c_{j_3} = 2c_{j_1} − 1, q_{j_2} = −4q_{j_1} ≠ q_{j_3}, and the top entries are explicit. Every other arrangement of the three is impossible. This is residual **(Xa0)**.
- The column system is that of 57A/64A with every class heavy. Its determinant is 9W(W − V)(Y − V)² and its constants are q = −4, p = 4W, α = 1, θ = W³/4, the values Scripts BI and BJ confirmed for 57A.
- A fourth class is not obstructed by the columns (3.6), so (Xa0) needs another instrument.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty except Z′ = {2,4,6}: BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | empty: proof | 73.1–75A |
| same, case (a), κ = 0, μ on ≥ 3 nodes (a0) | **rigid top, residual (Xa0)** | **76.1, 76.2, 76.3, 76A** |
| same, case (a): κ = 0 with μ on two nodes; κ ≠ 0 | open: framed (3.6) | 49C, 73.1, 76.1 |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. (Xa0) is a rigid configuration and has not been tested as a candidate.

**Established this session.**
- **[CHECKED]** 75.1, 75.2 (a) to (e), 75A.
- **[PROOF, given 73.1 and the order conditions b·(c^k q²) = 0 for k ≤ 2]** Lemma 76.1.
- **[PROOF, given 49A, 73.1, Fang's Lemma 6]** Lemma 76.2.
- **[PROOF]** Lemma 76.3: the class identities (F_j) and (E_j), uniform in the position of e.
- **[PROOF, given 76.1 to 76.3]** Theorem 76A.

**Where 12 stages is used.** In dim 𝒩 = 3 and dim N_5 = 2. After ε and k, one functional z = ϑℓ is left.

**Resting on.** Hand proofs, cited and not visible to me:
- 13A (dim 𝒩 = 3);
- the (α3) data D_4 = span(e_2, q, cq);
- 49A (dim N_5 = 2, N_5 ⊂ 𝒩, μ ∈ N_5, q_12 = 0);
- 73.1 (rows of 𝒩 vanishing on Z′ are span(μ, cμ));
- Fang's Lemma 6 (no equal rows).

**"New".** 76.1, 76.2 and 76A are not in the sources named in the brief.

**Agenda.**
- R: settled through 75A. Session 76's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged.
- G: sessions 61 + 62 with this table. Reissue in session 80.

**Plan** (about five sessions after this one).
- 77: referee 76; case (a) with μ on two nodes, by the pair and triple method of 73 to 75; κ ≠ 0 with zero node sums.
- 78: counts for L-L2, L-K, L-M1m3.
- 79: F.
- 80: G in full, with H's ledger.
- 81: buffer and final G.

**Where session 77 should start.**
1. Referee 76.3 and 76A. Check hardest:
   - the uniform form of (F_j) when e lies above j (the term b_g a_{e,j} δ_X);
   - the reduction to (3′), (4′);
   - the use of (Sep) at V = W and V = Y.
2. (Xa0): the columns leave a fourth class free, with q_{j_4}/q_{j_1} = −U²(U − 2W)/W³. Use the rows next: stages e and g agree on E_6, Aq = θ(c − u)q, and for μ on four nodes the pair relations b_iq_i + b_jq_j = 0.
3. κ = 0 with μ on two nodes: 𝒩 = span(μ^{(γ)}, μ^{(γ′)}, Δ_2), all single-node rows with zero sums, but μ^{(γ)} ∉ N_5. So 75.2 does not apply as it stands.
4. κ ≠ 0: at most one stage of U at node c_e, with q = 0. Either Δ_2 has at least 8 node values (then at least 7 weighted q ≠ 0 stages and q is a cubic of the node), or all node sums vanish and Δ_2(g_0) = −Δ_2(e).

```json
{"session": 76, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with two zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2,e}), case (a) (Delta_2(e) != 0): cut and partly reduced by hand proof, not closed. Lemma 76.1: mu = b*q sits on exactly 2, exactly 4 or at least 7 node values; with at least 3, every node has at most two stages off Z', with different q. Lemma 76.2: if kappa = 0 (Delta_2 on the node of e) and mu is on at least three nodes, then Delta_2 = d(e_e - e_g), e is a zero-weight copy of a weighted stage g on E_6, g > e, c_g != 1, and g = 11, or g = 10 with stage 11 at node 1 and q_11 = 0. Theorem 76A: N_4^0 = span(eps, k, c*k) with k = a_g - a_e an eigen-row; treating e as a class of weight b_g, the three highest classes below g satisfy the 57A/64A column system with all classes heavy (determinant 9W(W-V)(Y-V)^2), so the only surviving top is c_{j2} = c_{j3} = 2 c_{j1} - 1 with q_{j2} = -4 q_{j1}, residual (Xa0); a fourth class is not obstructed by the columns. Open in case (a): (Xa0); kappa = 0 with mu on two nodes; kappa != 0; Z' = T. Session 75 (75.1, 75.2, 75A) refereed, stands. (X5-0) of L-W4 waits for Script BU, pattern Z' = {2,4,6} for Script BW. Nothing run; Script CA checks the algebra.",
 "status": {"R": "settled through 75A; 76.1, 76.2, 76.3, 76A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0: |Z'| = 3 empty except pattern {2,4,6} (Script BW pending); |Z'| = 2 with T = {2}: case (b) empty, case (a) open with kappa = 0 and mu on >= 3 nodes reduced to residual (Xa0) (76A); open: rest of case (a), Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; reissue in session 80", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 76; (Xa0) by rows; case (a) with mu on two nodes; kappa != 0 with zero node sums",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 75.1 [CHECKED].**
- A row on stages of U at one node, with zero sum and killing q, kills P(c), e_2, q, cq. So it kills E_4 = P_4(c) + D_4. It vanishes on Z′ and at stage 12, so it lies in span(μ^{(1)}, μ^{(2)}) by 73.1.
- Four stages at the node of G_k would give a 2-dimensional space of such rows inside ℝμ^{(k)}. Two U_0-stages at one node would give a nonzero such row vanishing on both triples.
- A node value 1 leaves at most five weighted node values, containing 0 and 1 if b_1 ≠ 0. That contradicts (R0), or degree 8 on four nodes.

**Lemma 75.2 [CHECKED].**
- (a), (b): column h sees no mass, since Z′ has zero weight and stage 12 has W = 0. Column t_3 sees only h.
- (c): a_1, a_2 < t_3, because t_3 is the second-highest stage of U. So (μ^{(1)}A)_{t_3} = q_hB and e = q_hB/(b_{t_3}q_{t_3}).
- (d), the flagged cancellation: the split of the G_1-masses gives (eμ^{(2)}_j/q_h)δ_H on the left. The coordinate λ_2 gives μ^{(2)}_jBδ_H/(b_{t_3}q_{t_3}) on the right. They are equal because e/q_h = B/(b_{t_3}q_{t_3}). The J-terms give β̃_j as stated.

**Theorem 75A [CHECKED].**
- The flagged point: U has nine stages and stage 1 is the lowest, so the fifth-highest stage v″ is not stage 1 and is weighted.
- Column v: R¹_v = R²_v = 0 and no U_0-stage lies above, so Φ = κ_vJ_{W_v} with κ_v ≠ 0.
- Column v′: the extra term is a multiple of δ_{W_v} whether v ∈ U_0, v = a_2 or v = t_2.
- Column v″: the triple of v, v′ is complete above v″, and the other triple shows only its top, whose R-term is empty. Independence of δ_W, J_W, J_Y gives β̃_{v″} = 0.

No error found.

## 3. Work

### 3.1 Setting and notation

D(1), c_12 = 1, M = 0, T = {2}, Z′ = {2, e}, case (a). The frame is session 75's 3.5, which I re-derived:
- Δ_2(e) ≠ 0;
- 𝒩 = span(μ, cμ, Δ_2);
- N_5 = span(μ, Δ_2);
- (c − c_e)Δ_2 = κμ.

Notation:
- U = the nine stages below 12 off Z′. For a node value n, U_n = stages of U at n.
- R_n = {rows ρ on U_n with Σρ = 0 and ρ·q = 0}.
- ν_μ = the number of node values carrying μ.
- γ = c_e, W_j = 1 − c_j, X = 1 − γ.
- 𝒮, δ_W, J_W and G(ψ) are as in session 75. ℓ(ψ) is the coefficient of s³.
- G(s) = −Δ_2, and G(s²) = Δ_3 − 2Δ_2 ∈ N_5.

### 3.2 Lemma 76.1 (node groups and node count) [PROOF, given 73.1]

**Statement.**
- (i) R_n ⊂ span(μ, cμ) for every n.
- (ii) If ν_μ ≥ 3, then R_n = 0 for every n. So |U_n| ≤ 2, two stages of U at one node have different q, and at most one stage of U has node 1 and q = 0.
- (iii) ν_μ ∈ {2, 4} or ν_μ ≥ 7. For ν_μ = 4, all eight weighted stages below 12 have q ≠ 0 and form four node pairs with b_iq_i + b_jq_j = 0.

**Proof.**
- (i) A row of R_n kills P(c), e_2, q and cq, so it kills E_4. It vanishes at stage 12 and on Z′. Apply 73.1.
- (ii) A row (α + βc)∘μ supported on one node forces α + βn′ = 0 at every other μ-node n′. With two such nodes, α = β = 0. The rest follows from dim R_n ≥ |U_n| − 2.
- (iii)
  - ν_μ ≥ 2, because μ and cμ are independent.
  - Suppose ν_μ ≤ 6. μ kills P_5(c), so every node sum of μ vanishes. Then every μ-node has at least two stages with q ≠ 0, so ν_μ ≤ 4.
  - Suppose ν_μ ∈ {3, 4}. By (ii) each μ-node is a pair {i, j} with q_i ≠ q_j and b_iq_i = −b_jq_j. The node sum of b∘q² is b_iq_i(q_i − q_j) ≠ 0.
  - b∘q² kills P_2(c), by the order conditions b·(c^kq²) = 0 for k ≤ 2. A row on three nodes that kills P_2 has zero node sums. So ν_μ = 4, and the eight stages are used up. ∎

### 3.3 Lemma 76.2 (the copy) [PROOF, given 49A, 73.1, Fang's Lemma 6]

**Setting (a0).** κ = 0 and ν_μ ≥ 3.

**Statement.**
- (i) Δ_2 = d(e_e − e_g) with g ∈ U_γ and q_g = q_e. So stages e and g agree on E_6.
- (ii) k := a_g − a_e ∈ N_5 and k = αμ + βΔ_2 with α ≠ 0. With ε = e_e − e_g: N_5 = span(ε, k) and 𝒩 = span(ε, k, ck).
- (iii) g > e and X ≠ 0. Either g = 11, or g = 10 with c_11 = 1 and q_11 = 0.

**Proof.**
- (i)
  - Δ_2 is supported on {e} ∪ U_γ, since Δ_2(2) = Δ_2(12) = 0. It kills 1, q and q∘q, all in E_6. By 76.1(ii), |U_γ| ≤ 2.
  - If |U_γ| = 1, the zero sum gives the pair.
  - If U_γ = {g, g′}, then q_g ≠ q_{g′}. A nonzero row killing 1, q, q² on three stages needs two equal q-values, so q_e = q_g say. Then d_{g′}(q_{g′} − q_g) = 0.
- (ii)
  - Δ_2A = −dk lies in N_5, because Δ_2 ∈ N_6.
  - If α = 0, then k ∝ ε. But k vanishes in column max(e, g) and ε does not. So k = 0 and rows e and g are equal at the same node, against Lemma 6.
  - ck = αcμ + βγΔ_2 is independent of μ and Δ_2.
- (iii)
  - Let m = max(e, g). By (ii), μ = (k − βΔ_2)/α vanishes above m. So every weighted stage above m carries no row of 𝒩.
  - Its column reads Σ_{t>j}m_{tj}δ_{W_t} = b_jJ_{W_j}. From the top down this gives W_11 = 0, then W_10 = 0. All such stages have node 1 and q = 0. By 76.1(ii) there is at most one, so m ≥ 10.
  - e ≠ 11, since D(1) gives Δ_2(11) = 0 when b_11 = 0.
  - If m = e = 10, then c_11 = 1 and Δ_2(10) = b_11(c_11 − 1)a_{11,10} = 0. Contradiction.
  - So m = g ∈ {10, 11}, and g is weighted. In both cases D(1) gives Δ_2(g) = b_gX²/2. Hence X ≠ 0 and d = −b_gX²/2. ∎

### 3.4 Lemma 76.3 (class identities) [PROOF, given 76.2]

**Classes.**
- The classes are the stages j with 3 ≤ j < g. The class of e has weight β_e := b_g, node γ and q-value q_e = q_g. Every other class has β_j = b_j.
- A class is *invisible* if it has node 1 and q = 0. There is at most one such stage in U, and for g = 10 it is stage 11. All other classes are *visible*.

**(a) k/β = αq.** For j ≠ e, k_j = αb_jq_j. Also k_g = 0 gives βd = αb_gq_g, so k_e = βd = αβ_eq_e. A visible class at node 1 therefore has k ≠ 0.

**(Sep).** Two classes at one node have different k/β. Equal values would put two stages of U at one node with equal q (the stage g itself, if one of the classes is e). That contradicts 76.1(ii).

**(b) Coordinates.** Write G(ψ) = xε + yk + z·ck.
- Column g gives x = b_gJ_X.
- G(s) = −Δ_2 = (b_gX²/2)ε gives y(s) = z(s) = 0.
- G(s²) ∈ N_5 gives z(s²) = 0. So z = ϑℓ.
- Put Ψ := y + z − b_gδ_X. Then Ψ(s) = −b_gX ≠ 0.

**(c) (F_j).** For every class j,

  Σ_{j<t<g} β_ta_{tj}δ_{W_t} − β_jJ_{W_j} = k_j(Ψ − W_jz)  on 𝒮,

where the sum runs over the classes t above j.

*Proof.*
- Stages above g have W = 0. Stage g sends b_ga_{g,j}δ_X, and a_{g,j} = k_j + a_{e,j}.
- For j > e, a_{e,j} = 0. For j < e, the term b_ga_{e,j}δ_X is the mass of the class e.
- The term b_gk_jδ_X moves to the right side, with y + c_jz = y + z − W_jz.
- For j = e: G_e = Σ_{t>e}m_{te}δ_{W_t} = b_gJ_X + (y + γz)k_e and a_{g,e} = k_e. This is the same form with W_e = X. ∎

**(d) (E_j).** kA ∈ 𝒩 vanishes in column g, so kA = (y′ + z′c)∘k. For every class j: Σ_{j<t<g}(k_t/β_t)·β_ta_{tj} = (y′ + z′c_j)k_j.

Invisible classes carry no mass (δ_0 = 0 on 𝒮) and have k = 0. So they drop out of every (F_j) and (E_j).

### 3.5 Theorem 76A [PROOF, given 76.1 to 76.3]

**Statement.** In (a0), let j_1 > j_2 > j_3 be the three highest visible classes below g, with W, Y, V their W-values. Then Y = V = 2W, that is

  **c_{j_2} = c_{j_3} = 2c_{j_1} − 1**, with **q_{j_2} = −4q_{j_1} ≠ q_{j_3}**.

Moreover z′ = 1, β_{j_1}a_{j_1j_2} = 4Wβ_{j_2}, and ϑ = −pW³/4 with p = β_{j_1}/k_{j_1} = 2b_gX/W².

There are at least seven visible classes, so j_1, j_2, j_3 exist.

**Proof.**

*Class j_1.*
- (F) reads −β_{j_1}J_W = k_{j_1}(Ψ − Wz).
- If W = 0, then k_{j_1}Ψ = 0 with Ψ ≠ 0, so k_{j_1} = 0. A visible class at node 1 has k ≠ 0. So W ≠ 0.
- Then k_{j_1} ≠ 0 and **Ψ = −pJ_W + Wϑℓ**. Evaluating at s gives p = 2b_gX/W².
- (E) gives y′ + z′c_j = z′(W − W_j).

*Class j_2.* Put M = β_{j_1}a_{j_1j_2}. (F) reads Mδ_W − β_{j_2}J_Y = k_{j_2}(−pJ_W + (W − Y)ϑℓ).
- If Y = 0: the components s, s² give k_{j_2}pW³/6 = 0, so k_{j_2} = 0. But j_2 is visible. Contradiction.
- If Y = W: δ_W and J_W are independent on span(s, s²), so β_{j_2} = pk_{j_2}. This contradicts (Sep).
- Otherwise, with D = 2Y − 3W, the components s, s², s³ give in turn
  - pk_{j_2} = −β_{j_2}Y²D/W³,
  - M = β_{j_2}Y²(Y − W)/W²,
  - k_{j_2}ϑ = β_{j_2}Y²(Y − W)/4.
- So D ≠ 0 and ϑ = −p(Y − W)W³/(4D). (E): M/p = z′(W − Y)k_{j_2} gives z′ = W/D.

*Class j_3.* The unknowns are a = β_{j_1}a_{j_1j_3}, b = β_{j_2}a_{j_2j_3}, β = β_{j_3} ≠ 0 and K = pk_{j_3}.
- (F): aδ_W + bδ_Y − βJ_V = −KJ_W − K(W − V)(Y − W)W³/(4D)·ℓ.
- (E): a − bY²D/W³ = KW(W − V)/D.
- Eliminate a, b. The combination s³ − (W + Y)s² + WYs of (F) gives

  (3′) βV²[3V² − 4(W + Y)V + 6WY] = (KW³/D)[4Y² − 5YW − 3VY + 3VW].

- Substituting a, b in (E) gives

  (4′) βV²[3WY − V(2Y − W)] = (KW³/D)[2Y² − YW − 3WV].

- The determinant of (3′), (4′) in (βV², KW³/D) is **9W(W − V)(Y − V)²**. Checks: it is cubic in V with leading coefficient −9W, it vanishes at V = W and at V = Y, and its value at V = 0 is 9W²Y².

Cases:
- V ∉ {0, W, Y}: β = 0. Contradiction.
- V = 0: the β-terms vanish. (3′) and (4′) give K·Y(4Y − 5W) = 0 and K·Y(2Y − W) = 0, so K = 0. But j_3 is visible at node 1. Contradiction.
- V = W: (4′) is W³(Y + W)(β − K) = 0 and (3′) is W³(2Y − W)(β − K) = 0. So K = β, that is k_{j_3}/β_{j_3} = k_{j_1}/β_{j_1}. This contradicts (Sep).
- V = Y: both equations are multiples of (2W − Y)[βY² + KW³/D] = 0. The second factor says k_{j_3}/β_{j_3} = k_{j_2}/β_{j_2}, against (Sep). So Y = 2W.

At Y = 2W: D = W, pk_{j_2} = −4β_{j_2}, M = 4Wβ_{j_2}, z′ = 1, ϑ = −pW³/4. By 76.3(a), q_{j_2} = −4q_{j_1}, and (Sep) gives q_{j_3} ≠ q_{j_2}. ∎

**Remarks.**
- No hypothesis is made on the position of e or on X. The class of e may be one of j_1, j_2, j_3. If it is j_2 or j_3, then γ = 2c_{j_1} − 1 and the other class at that node is the second stage of U_γ.
- This is the column system of 57A, 64A and 69B with all three top classes heavy. Appendix 4 confirms the same determinant and constants for 57A (Scripts BI, BJ).

### 3.6 What the columns leave, and what remains of case (a)

**Fourth class [PROOF].** In (Xa0), let j_4 have W-value U, weight β and K = pk_{j_4}.
- (F) reads aδ_W + Bδ_{2W} = βJ_U − KJ_W − K(W − U)(W³/4)ℓ, where B is the total mass from j_2 and j_3.
- Its solvability condition is (U − 2W)[βU²(U − 2W) + KW³] = 0.
- U = 2W would put three classes at one node, against 76.1(ii).
- So **q_{j_4}/q_{j_1} = −U²(U − 2W)/W³**, and a, B are determined. (E) then fixes the split of B, because q_{j_3} ≠ −4q_{j_1}.
- So a fourth class exists for every U, and from the fifth class on the column system is underdetermined. (Xa0) cannot be closed by columns alone.

**Sub-leaves of case (a), T = {2}.**
- (a0) κ = 0, ν_μ ≥ 3: residual (Xa0). Here ν_μ = 4 or ν_μ ≥ 7 (76.1).
- κ = 0, ν_μ = 2: 𝒩 is spanned by three single-node zero-sum rows; |U_γ| ≤ 3. Open.
- κ ≠ 0: 𝒩 = P_2(c)∘Δ_2. Weighted stages at node γ have q = 0, so |U_γ| ≤ 1 [PROOF, from μ = (c − γ)Δ_2/κ and 73.1]. Open.

Nothing is claimed for the last two beyond these frames.

## 4. Computations to run

**Script CA (session 76).**

*Purpose.* It checks the algebra of Theorem 76A and of 3.6:
- the solution of column j_2, with the eigen relation;
- the 4×4 system of column j_3: its determinant is a V-free factor times V²(W − V)(Y − V)²;
- the special cases V = 0, V = W, V = Y, and the rank 2 at Y = V = 2W;
- the constants at Y = 2W;
- the fourth-class condition.

It decides nothing; the proof is by hand.

*Confirms.* ALL PASS.

*Refutes.* A FAIL in A or B reopens 76A at the case named. A FAIL in C withdraws the fourth-class remark only.

*Expected time.* Seconds.

```python
import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

W, Y, V, U, p, b2 = sp.symbols('W Y V U p b2', nonzero=True)
be, K = sp.symbols('be K')
def dl(w): return sp.Matrix([[w, w**2, w**3]])
def J(w):  return sp.Matrix([[w**2/2, w**3/3, w**4/4]])
ell = sp.Matrix([[0, 0, 1]])
D = 2*Y - 3*W

# ---------- A: column j2 ----------
M  = b2*Y**2*(Y - W)/W**2
k2 = -b2*Y**2*D/(p*W**3)
th = -p*(Y - W)*W**3/(4*D)
zp = W/D
r = (M*dl(W) - b2*J(Y) - k2*(-p*J(W) + (W - Y)*th*ell)).applyfunc(sp.simplify)
out("A1 column j2: (F) holds with M, k2, theta as stated", r == sp.zeros(1, 3))
out("A2 column j2: (E) gives z' = W/(2Y-3W)", sp.simplify(M/p - zp*(W - Y)*k2) == 0)
out("A3 uniqueness: det(delta_W, J_W, ell) = -W^4/6",
    sp.simplify(sp.Matrix.vstack(dl(W), J(W), ell).det() + W**4/6) == 0)
out("A4 Y = 0 or Y = W: minor of (delta_W, J_W) on s, s^2 is -W^4/6",
    sp.simplify(sp.Matrix([[W, W**2], [W**2/2, W**3/3]]).det() + W**4/6) == 0)

# ---------- B: column j3, unknowns (a, b, beta, K) ----------
def S(Vv, Yv=Y):
    Dv = 2*Yv - 3*W
    thp = -(Yv - W)*W**3/(4*Dv)                     # theta / p
    rows = [[dl(W)[i], dl(Yv)[i], -J(Vv)[i], J(W)[i] - (W - Vv)*thp*ell[i]] for i in range(3)]
    rows.append([1, -Yv**2*Dv/W**3, 0, -W*(W - Vv)/Dv])
    return sp.Matrix(rows)

det = sp.factor(S(V).det())
cof = sp.simplify(det/(V**2*(W - V)*(Y - V)**2))
print("   det =", det, flush=True)
out("B1 det = (V-free, nonzero) * V^2 (W-V)(Y-V)^2",
    sp.simplify(sp.diff(cof, V)) == 0 and cof != 0)
S0 = S(sp.Integer(0)).extract([0, 1, 2, 3], [0, 1, 3])
out("B2 V = 0: the system in (a, b, K) has rank 3, so K = 0", S0.rank() == 3)
ns = S(W).nullspace()
out("B3 V = W: one solution line, with K = beta",
    len(ns) == 1 and sp.simplify(ns[0][3] - ns[0][2]) == 0)
ns = S(Y).nullspace()
out("B4 V = Y (Y != 2W): one solution line, K/beta = -Y^2(2Y-3W)/W^3",
    len(ns) == 1 and sp.simplify(ns[0][3]/ns[0][2] + Y**2*D/W**3) == 0)
out("B5 Y = V = 2W: rank 2", S(2*W, 2*W).rank() == 2)
vals = [(k2*p/b2).subs(Y, 2*W) + 4, M.subs(Y, 2*W) - 4*W*b2,
        zp.subs(Y, 2*W) - 1, (th/p).subs(Y, 2*W) + W**3/4]
out("B6 constants at Y = 2W: p*k2 = -4*b2, M = 4*W*b2, z' = 1, theta = -p*W^3/4",
    all(sp.simplify(v) == 0 for v in vals))
x1, x2 = sp.symbols('x1 x2')
e3 = sp.expand(sp.Matrix([[x1, x2]]).dot(sp.Matrix([
    -(3*V**2 - 4*(W + Y)*V + 6*W*Y), 4*Y**2 - 5*Y*W - 3*V*Y + 3*V*W])))
e4 = sp.expand(sp.Matrix([[x1, x2]]).dot(sp.Matrix([
    3*W*Y - V*(2*Y - W), -(2*Y**2 - Y*W - 3*W*V)])))
d2 = sp.Matrix([[e3.coeff(x1), e3.coeff(x2)], [e4.coeff(x1), e4.coeff(x2)]]).det()
out("B7 determinant of (3'), (4') = +-9 W (W-V)(Y-V)^2",
    sp.simplify(d2**2 - (9*W*(W - V)*(Y - V)**2)**2) == 0)

# ---------- C: fourth class at Y = V = 2W ----------
c4 = sp.Matrix.vstack(dl(W), dl(2*W),
                      be*J(U) - K*J(W) - K*(W - U)*W**3/4*ell).det()
q4 = sp.simplify(c4/((U - 2*W)*(be*U**2*(U - 2*W) + K*W**3)))
out("C1 solvability: (U-2W)(beta U^2 (U-2W) + K W^3) = 0",
    q4.free_symbols <= {W} and q4 != 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 77, 2026-12-11 16:53, 15 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to CA were not given to me, so (X5-0) of L-W4 still waits for BU and pattern Z′ = {2,4,6} of L-α3Z for BW.

- **R.** Lemmas 76.1 to 76.3 and Theorem 76A are re-derived and stand.
- **E, leaf L-α3Z, sub-leaf M = 0, T = {2}, Z′ = {2, e}, case (a), part (a0)** (κ = 0 and μ = b∘q on at least three node values). The residual (Xa0) of session 76 is reduced to two finite node systems, each five equations in two unknowns (Theorem 77A). Script CB decides them, and I do not know its outcome.
  - **μ on seven or more node values: empty by hand proof.** The eight weighted stages 3..11 other than e would allow one node coincidence. The twin {4, 5} is one, and 76A's c_9 = c_8 is a second.
  - **μ on four node values, b_1 = 0: empty by hand proof.** The weighted nodes are the right-Radau nodes, and 76A needs two roots of D in ratio 2:1 (excluded by Script BM).
  - **μ on four node values, b_1 ≠ 0.** Here g = 11 and the classes 3..10 form four node pairs. Only two stage orders survive:
    - Case 1: nodes u {3,7}, 2u {4,5}, N {6,10}, 2N − 1 {8,9};
    - Case 2: nodes u {3,10}, 2u {4,5}, y {6,7}, 2u − 1 {8,9}.
  - In each case the six values 0, the four nodes and 1 carry a degree-8 rule (three equations), and two further closed tests hold, one of them free of the weights.
- **Tool (row–column duality).** Rows fix q at the lowest free stage: q_6/q_3 = g(c_6) with g(t) = −t²(t − 2u)/u³. Columns fix q at the highest free class: q_7/q_10 = f(1 − c_7) with f(s) = −s²(s − 2W)/W³. The entry a_76 is then computed twice, from row 7 and from column 6.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty except Z′ = {2,4,6}: BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | empty: proof | 73.1–75A |
| same, case (a), part (a0), μ on ≥ 7 nodes | **empty: proof** | 76.1–76A, 77.1, 77A |
| same, (a0), μ on 4 nodes | **b_1 = 0 empty; b_1 ≠ 0: two node systems, 5 equations in 2 unknowns, Script CB** | 77A; BM |
| same, case (a): κ = 0 with μ on two nodes; κ ≠ 0 | open: framed | 49C, 73.1, 76.1, 77.1 |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. If Script CB reports a survivor, that node set is a candidate structure in (a0).

**Established this session.**
- **[CHECKED]** 76.1, 76.2, 76.3, 76A.
- **[PROOF, given c_4 = 2c_3 from 27A]** Lemma 77.1, rows only: Aq = (u − c)q; c_5 = 2u with q_5 ≠ q_4; the row equation (E_0) of session 54 holds for T = {2} whatever the weights; c_6 = 2u, or c_6 ∉ {0, u, 2u} and x·q_6 = P(c_6).
- **[PROOF, given 76.1–76A, 77.1, Scripts BL and BM]** Theorem 77A (i) to (iv).
- **[NEEDS COMPUTATION]** Script CB: the two node systems.

**Where 12 stages is used.** Through dim 𝒩 = 3 and dim N_5 = 2 (in 76A), and in the count "eight weighted stages below 12 off stage 1".

**Resting on.** Hand proofs, cited and not visible to me:
- 13A;
- 27A (c_4 = 2c_3 in shape (α3)), the only (α3) fact I could not re-derive;
- 49A;
- 73.1;
- Fang's Lemma 6.

**"New".** 77.1(d) and 77A are not in the sources named in the brief.

**Agenda.**
- R: settled through 76A. Session 77's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged.
- G: stands as sessions 61 + 62 with this table. I move the full reissue to session 79, because the remaining budget is an estimate.

**Plan** (about four sessions after this one).
- 78: referee 77; case (a) with κ = 0 and μ on two nodes, using 77.1.
- 79: G in full, with H's ledger.
- 80: case (a) with κ ≠ 0, or F.
- 81: buffer and final corrections to G.

**Where session 78 should start.**
1. Referee 77.1 and 77A. Check hardest:
   - the two computations of a_76;
   - the pair bookkeeping when e belongs to a pair;
   - the exclusion of nodes 0 and 1.
2. κ = 0 with μ on two nodes **[SKETCH]**.
   - Each node piece μ^{(i)} lies in 𝒩, so it kills q. Each q-group is then a pair (equal q, opposite weights) or a triple (three q-values), as in 73.2.
   - If stages 3, 4, 5 are weighted, the μ-nodes are u and 2u. By 77.1(d) a weighted stage 6 sits at 2u, giving the triple {4, 5, 6}, and stage 3 needs a partner at u.
   - Then use the folds of sessions 73 to 75.
3. κ ≠ 0: 𝒩 = P_2(c)∘Δ_2. This is the L-α branch (S) with one more zero-weight carrier.

```json
{"session": 77, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with two zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2,e}), case (a), part (a0) (Delta_2 on the node of e, mu = b*q on at least three nodes): the residual (Xa0) is reduced to two finite node systems, five equations in two unknowns each (Theorem 77A; Script CB decides, outcome unknown). Hand proofs: mu on seven or more nodes is empty (the eight weighted stages allow one node coincidence, but the twin {4,5} and 76A's c_9 = c_8 are two); mu on four nodes with b_1 = 0 is empty (right-Radau nodes with two roots of the Radau quartic in ratio 2:1, excluded by Script BM); with b_1 != 0, g = 11 and the classes 3..10 form four node pairs in one of two orders: nodes u{3,7}, 2u{4,5}, N{6,10}, 2N-1{8,9}, or u{3,10}, 2u{4,5}, y{6,7}, 2u-1{8,9}. Tool: row-column duality: rows give q_6/q_3 = -c_6^2(c_6-2u)/u^3 (Lemma 77.1, rows only, given c_4 = 2c_3), columns give q_7/q_10 = -s^2(s-2W)/W^3 at s = 1-c_7, and a_76 computed from row 7 and from column 6 gives a closed test; with the node sums of b*q^2 this yields the weight-free equations N^2 - 4uN + u^2 + 2N - 1 = 0 (case 1) and 2y^2 - 4uy + 2u - 1 = 0 (case 2), on top of the three degree-8 quadrature equations and one weighted test. Session 76 (76.1, 76.2, 76.3, 76A) refereed, stands. Open in case (a): mu on two nodes; kappa != 0; Z' = T. (X5-0) of L-W4 waits for Script BU, pattern Z' = {2,4,6} for Script BW. Nothing run.",
 "status": {"R": "settled through 76A; 77.1, 77A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0: |Z'| = 3 empty except pattern {2,4,6} (Script BW pending); |Z'| = 2 with T = {2}: case (b) empty; case (a) part (a0) empty for mu on >= 7 nodes and for b_1 = 0, reduced to two node systems for mu on 4 nodes with b_1 != 0 (Script CB pending); open: case (a) with mu on two nodes, kappa != 0, Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; full reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 77; case (a) with kappa = 0 and mu on two nodes (pairs and triples, with 77.1); then G in session 79",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 76.1 [CHECKED].**
- (i) A zero-sum row on one node group of U that kills q kills P(c), e_2, q and cq, so it kills E_4. It vanishes on Z′ and at stage 12, so 73.1 applies.
- (ii) (α + βc)∘μ on one node vanishes at two other μ-nodes, so α = β = 0.
- (iii) With ν_μ ≤ 6 the node sums of μ vanish, so each μ-node has two stages and ν_μ ≤ 4. For ν_μ ∈ {3, 4} the node sums of b∘q² are b_iq_i(q_i − q_j) ≠ 0, and b∘q² kills P_2(c), so ν_μ = 4.

**Lemma 76.2 [CHECKED].**
- One step was silent: Δ_2(2) = 0, which holds because e_2 ∈ D_3 ⊂ E_6.
- From D(1), Δ_2(11) = b_11X²/2 for g = 11. For g = 10 with c_11 = 1, Δ_2(10) = b_10X²/2.
- The exclusions e = 11 and m = e = 10 are correct.

**Lemma 76.3 [CHECKED].** I recomputed G(s) = −Δ_2 and G(s²) = Δ_3 − 2Δ_2, where the polynomial part cancels identically.
- For j < e the term b_ga_{e,j}δ_X is exactly the mass of the class e with weight b_g.
- For j = e, a_{g,e} = k_e and x = b_gJ_X give the same form with W_e = X.

**Theorem 76A [CHECKED].**
- Column j_2: the three components give pk_{j_2} = −β_{j_2}Y²D/W³, M = β_{j_2}Y²(Y − W)/W² and k_{j_2}ϑ = β_{j_2}Y²(Y − W)/4. The residual of the s³ component is −β_{j_2}Y²(Y − W)²/4.
- (3′) re-derived from ψ = s(s − W)(s − Y): J_V(ψ) = V²[3V² − 4(W + Y)V + 6WY]/12 and J_W(ψ) = W³(2Y − W)/12.
- The special cases V = 0, V = W, V = Y were recomputed and agree.
- The determinant 9W(W − V)(Y − V)² is the identity "n_1h − gm" that Script BJ confirmed for 57A (Appendix 4).
- The fourth-class condition was recomputed with ψ = s(s − W)(s − 2W): J_U(ψ) = U²(U − 2W)²/4 and J_W(ψ) = W⁴/4.

No error found.

## 3. Work

### 3.1 Setting

- D(1), c_12 = 1, M = 0, T = {2}, Z′ = {2, e}, case (a), part (a0): κ = 0 and ν_μ ≥ 3.
- Notation of session 76: U, classes, β_j, k, (Sep), (F_j), (E_j), W_j = 1 − c_j.
- x = c_2, u = c_3, Y = x·q, P(t) = −t²(t − 2u)/(2u), π(t) = t(t − u)(t − 2u).
- Normalized q-value of a class: Q_j := pk_j/β_j = pα·q_j, so Q_{j_1} = 1. Since Y_3 = u²/2, Y_j = (u²/(2r))Q_j with r := Q_3.
- f(s) = −s²(s − 2W)/W³ and g(t) = −t²(t − 2u)/u³ = P(t)/P(u).

### 3.2 Lemma 77.1 (rows 3 to 7, rows only) [PROOF, given c_4 = 2u from 27A]

Assume T = {2}, D_3 = span(e_2, q), D_4 = span(e_2, q, cq), q_3q_4 ≠ 0, u ≠ 0 and c_4 = 2u.

**(a) Aq = (u − c)q off stage 2.**
- Aq ∈ D_4 and (Aq)_3 = a_32q_2 = 0, so Aq = λ(c − u)q.
- Stage order at stages 3 and 4, with v = c_4, gives q_3 = u²/(2x), Y_4 = v²(3u − 2v)/(2u) and a_43 = v²(v − u)/u².
- Row 4 of Aq then reads (v − u)[u − λ(3u − 2v)] = 0. At v = 2u this gives λ = −1, Y_4 = −2u² and a_43 = 4u.

**(b) c_5 = 2u and q_5 ≠ q_4.** Write w = c_5 and Y = Y_5.
- The three equations Ac = c²/2, Ac² − c³/3 = x(x − 2u/3)q and (a) give (2u − w)(2Y − w²) = 0.
- On the branch Y = w²/2 the level-4 equation Ac³ − c⁴/4 = (x³ − u²x + uxc/2)q gives −(w²/4)(w − u)(w − 2u) = 0. Its coefficients are fixed by rows 3 and 4.
- w = 0 gives a zero row. w = u gives a_53 = a_54 = 0, so row 5 = row 3. Both contradict Lemma 6. Hence w = 2u.
- At w = 2u, a_54 = u/3 + Y_5/(6u). It vanishes exactly when Y_5 = Y_4, and then row 5 = row 4. So q_5 ≠ q_4.

**(c) (E_0).** For every stage i ≥ 3: Σ_{j≥6} a_ijπ(c_j) = (u/2)(c_i − 2u)(Y_i − P(c_i)).
- Aπ(c) − G_0(c) ∈ D_4 with G_0 = t²(t − 2u)²/4. The polynomial π kills the nodes of the columns 1, 3, 4, 5, and column 2 gives a multiple of q.
- Rows 4 and 5 (q_4 ≠ q_5) and row 3 fix the q-part as (ux/2)(c − 2u)q.
- This is session 54's equation. The proof uses no weight.

**(d) Stage 6.** Either c_6 = 2u, or c_6 ∉ {0, u, 2u} and Y_6 = P(c_6) ≠ 0.
- Row 6 has an empty left side in (E_0), so c_6 ≠ 2u gives Y_6 = P(c_6).
- At c_6 = u the row equations give Y_6 = Y_3, a_63 = 0 and a_64 + a_65 = 0. Then (a) gives a_64q_4 + a_65q_5 = 0, so row 6 = row 3.
- At c_6 = 0 the same computation gives a zero row. ∎

### 3.3 Theorem 77A [PROOF of the reduction; the decision NEEDS COMPUTATION, Script CB]

**Statement.** In (a0):
- (i) ν_μ ≥ 7 is impossible.
- (ii) ν_μ = 4 with b_1 = 0 is impossible.
- (iii) If ν_μ = 4 and b_1 ≠ 0, then g = 11. The classes 3..10 form four node pairs with β_iQ_i + β_{i′}Q_{i′} = 0, and one of the following holds.
  - **Case 1:** c_3 = c_7 = u, c_4 = c_5 = 2u, c_6 = c_10 = N, c_8 = c_9 = 2N − 1.
  - **Case 2:** c_3 = c_10 = u, c_4 = c_5 = 2u, c_6 = c_7 = y, c_8 = c_9 = 2u − 1.
- (iv) In both cases the six values 0, n_1, …, n_4, 1 are distinct and carry a rule of degree 8 with all six node sums B_n nonzero. With Π_4 = ∏(t − n_i), π as in 3.1 and ψ(s) = s(s − W)(s − 2W):
  - (Qd) ∫_0^1 t^{k+1}(t − 1)Π_4(t) dt = 0 for k = 0, 1, 2;
  - Case 1 (W = 1 − N, U = 1 − u): (T2) B_N·W⁴·π(N) = B_u·u⁴·ψ(U), and (T3) N² − 4uN + u² + 2N − 1 = 0;
  - Case 2 (W = 1 − u, U = 1 − y): (T2′) 2y² − 4uy + 2u − 1 = 0, and (T1) B_y·f(U)·g(y)·Π_4′(y) = B_u·Π_4′(u).

So if neither system has an admissible real solution, (a0) is empty.

**Proof.**

*(i).*
- By 76.1(ii), μ-nodes are counted on the eight weighted stages U∖{1}. With ν_μ ≥ 7 at most one pair of them shares a node.
- If g = 10, stage 11 has q = 0, so the other seven stages have distinct nodes. But by 77.1(b), either {4, 5} are two of them at one node, or e ∈ {4, 5} and stage 10 shares the node 2u with the other twin. So g = 11.
- One coincidence is present: {4, 5}, or {11, the other twin} if e ∈ {4, 5}. So ν_μ = 7 and every stage at a simple node has q ≠ 0.
- An invisible class can then only be 4 or 5, so j_1, j_2, j_3 = 10, 9, 8, and 76A gives c_9 = c_8.
- If 8 and 9 are both real stages, this is a second coincidence. If e ∈ {8, 9}, then c_11 = c_e, and stage 11 with the other one is a second coincidence. Contradiction.

*Frame for ν_μ = 4.*
- By 76.1(iii) the eight weighted stages have q ≠ 0 and form four node pairs. So g = 11 (g = 10 needs q_11 = 0), and all classes 3..10 are visible.
- In class terms the pair at γ is {e, g′}, with β_e = b_11 and q_e = q_11. So the classes form four node pairs with β_iQ_i + β_{i′}Q_{i′} = 0, each with the node sum B_n of the real weights.
- The node sum of b∘q² is S_n = −B_nq_iq_{i′}, provided B_n ≠ 0. These sums kill P_2 on four nodes, so S_n = σ/Π_4′(n) with σ ≠ 0.
- No pair node is 0, because U_0 would have three stages. No pair node is 1, because the weighted node values would then be at most five and would contain 1, and also 0 if b_1 ≠ 0 (Script BL, or four nodes).

*(ii).* With b_1 = 0 the weighted node values are the four pair nodes and 1. A degree-8 rule on five nodes containing 1 is the right-Radau rule, so 1 − n_i are the roots of D (Script BL). By 76A, W and 2W are two of them. Script BM gives Res(D(t), D(2t)) ≠ 0. Contradiction.

*(iii).*
- {4, 5} is a pair (77.1(b)) and {8, 9} is a pair (76A). So class 10 pairs with 3, 6 or 7.
- Class 7 is the fourth class. If it sat at W-value W, 76's condition would give Q_7 = f(W) = 1 = Q_10, against (Sep). So 10 pairs with 3 or 6.
- By 77.1(d), c_6 ≠ u. (This also follows from Y_6 = P(u) = Y_3, against (Sep).) And c_6 ≠ 2u, because that node is full.
- So either {10, 6}, {7, 3} (Case 1) or {10, 3}, {7, 6} (Case 2).
- In both cases Q_7 = f(U) with U = W_7 (76, 3.6), and Q_6 = g(c_6)·r (77.1(d)).

*(iv), the rule.* If a node sum B_n vanished, a degree-8 rule would live on at most five node values containing 0 and 1 with nonzero weights b_1 and b_12, which is impossible (Script BL). So the six node sums are nonzero and the node polynomial t(t − 1)Π_4 is orthogonal to P_2. This is (Qd).

*(iv), Case 1.*
- Node sums of b∘q²: S_N = −B_N·g(N)r and S_u = −B_u·r·f(U). Hence (T1) B_N g(N)Π_4′(N) = B_u f(U)Π_4′(u).
- Column 6 (class 6 at W-value W): (F_6) reads aδ_W + Bδ_{2W} + m_7δ_U − β_6J_W = −K_6J_W. Applying ψ gives m_7ψ(U) = β_6(1 − Q_6)W⁴/4 = B_NW⁴/4, by the pair relation of {6, 10}.
- With m_7 = β_7a_76 and β_7 = B_ur/(r − Q_7): a_76 = B_NW⁴(r − Q_7)/(4B_u r ψ(U)).
- Row 7 (node u) in (E_0): a_76π(N) = −(u²/2)(Y_7 − Y_3), so a_76 = u⁴(r − Q_7)/(4rπ(N)).
- r ≠ Q_7 by (Sep). Equating the two values gives (T2).
- Dividing (T1) by (T2), with g/π = −N/(u³(N − u)), f/ψ = −U/(W³(U − W)) and U − W = N − u, gives uNΠ_4′(N) = UWΠ_4′(u). After cancelling u(1 − N)(N − u) this is (T3).

*(iv), Case 2.*
- Node sums: S_u = −B_ur and S_y = −B_y·g(y)r·f(U). This is (T1).
- Column 6 (class 6 at W-value U, class 7 above it at the same node): (F_6) applied to ψ gives m_7U(U − W) = (W³β_6/4)(Q_6 − Q_7).
- Row 7 in (E_0): a_76π(y) = (u/2)(y − 2u)(Y_7 − Y_6), so a_76 = u³(Q_7 − Q_6)/(4r·y(y − u)).
- The pair {6, 7} gives β_6/β_7 = −f(U)/(g(y)r), and Q_6 ≠ Q_7 by (Sep). Equating gives y(y − 2u)(U − W) = U(U − 2W)(y − u).
- With U − W = u − y this is y(y − 2u) + (1 − y)(2u − 1 − y) = 0, which is (T2′). ∎

**Count (a count, not a proof).** Each case has two unknown nodes and five equations: three from (Qd), one weight-free, one with weights.

**[CONJECTURE]** Neither system has an admissible solution, so (a0) is empty.

### 3.4 Remarks

- **Duality.** The reflection t ↦ 1 − t exchanges g and f, the row equation (E_0) and the folded column identity, the bottom twin {4, 5} at 2u (q_4 = −4q_3) and the top twin {9, 8} at W-value 2W (q_9 = −4q_10). Case 2 is mapped to itself. Whether this is known is for the mathematician to say.
- **What (i) uses.** Only that two forced same-node pairs are distinct. So in every sub-leaf where 76A's top holds, ν_μ ≥ 7 is excluded by 77.1(b).
- **Position of e.** Nothing in 77A depends on it; the classes absorb it.

## 4. Computations to run

**Script CB (session 77).**

*Purpose.*
- Part A checks the algebra of Lemma 77.1 (rows 5 and 6).
- Part B checks the two weight-free reductions of 77A(iv).
- Part C decides the two node systems. It eliminates u between each quadrature equation and the weight-free equation by exact resultants and takes their exact gcd. If the gcd is constant, the system has no solution at all. Otherwise it lists every real solution at 40 digits, applies admissibility (six distinct nodes, six nonzero weights) and evaluates the weighted test.

*Confirms.* ALL PASS: both cases have no admissible node set passing every test, so part (a0) is empty (given 77A).

*Refutes.*
- A FAIL in A or B reopens the lemma named.
- A FAIL in C with a printed survivor means that node set is a candidate structure in (a0). It is to be followed up by columns 5 to 3 and rows 7 to 10.

*Expected time.* Under one minute.

```python
import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve

mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

x, u, v, w, y, Y, a3, a4, s, t = sp.symbols('x u v w y Y a3 a4 s t')
R = sp.Rational

# ---------- A: Lemma 77.1, rows 5 and 6 ----------
e1 = Y + u*a3 + 2*u*a4 - w**2/2
e2 = u**2*a3 + 4*u**2*a4 - w**3/3 + R(2, 3)*u*Y
e3 = u**2*a3 - 4*u**2*a4 - 2*(u - w)*Y
so = sp.solve([e2, e3], [a3, a4], dict=True)[0]
out("A1 row 5: (2u-w)(2Y-w^2) = 0",
    sp.simplify(4*u*e1.subs(so) - (2*u - w)*(2*Y - w**2)) == 0)
e4 = (u**3*a3 + 8*u**3*a4 - w**4/4 - u*(w - 2*u)*Y/2).subs(so)
out("A2 branch Y = w^2/2: level 4 gives -(w^2/4)(w-u)(w-2u)",
    sp.simplify(e4.subs(Y, w**2/2) + w**2*(w - u)*(w - 2*u)/4) == 0)
out("A3 at w = 2u level 4 holds for every Y; a_54 = u/3 + Y/(6u)",
    sp.simplify(e4.subs(w, 2*u)) == 0 and
    sp.simplify(so[a4].subs(w, 2*u) - u/3 - Y/(6*u)) == 0)
f1 = Y + u*a3 + 2*u*s - y**2/2
f2 = u**2*a3 + 4*u**2*s - y**3/3 + R(2, 3)*u*Y
f4 = u**3*a3 + 8*u**3*s - y**4/4 - u*(y - 2*u)*Y/2
s6 = sp.solve([f1, f2, f4], [Y, a3, s], dict=True)[0]
out("A4 row 6: Y_6 = P(y) = -y^2(y-2u)/(2u)",
    sp.simplify(s6[Y] + y**2*(y - 2*u)/(2*u)) == 0)
out("A5 c_6 = u copies row 3; c_6 = 0 is a zero row",
    all(sp.simplify(z) == 0 for z in
        [s6[Y].subs(y, u) - u**2/2, s6[a3].subs(y, u), s6[s].subs(y, u),
         s6[Y].subs(y, 0), s6[a3].subs(y, 0), s6[s].subs(y, 0)]))

# ---------- B: weight-free reductions ----------
wf1 = v**2 - 4*u*v + u**2 + 2*v - 1          # case 1, v = N
wf2 = 2*v**2 - 4*u*v + 2*u - 1               # case 2, v = y
P1 = (t - u)*(t - 2*u)*(t - v)*(t - 2*v + 1)
d1u, d1v = sp.diff(P1, t).subs(t, u), sp.diff(P1, t).subs(t, v)
out("B1 case 1: UW Pi'(u) - uN Pi'(N) = -u(1-N)(N-u) * wf1",
    sp.expand((1 - u)*(1 - v)*d1u - u*v*d1v + u*(1 - v)*(v - u)*wf1) == 0)
U2, W2 = 1 - v, 1 - u
out("B2 case 2: y(y-2u)(U-W) - U(U-2W)(y-u) = -(y-u) * wf2",
    sp.expand(v*(v - 2*u)*(U2 - W2) - U2*(U2 - 2*W2)*(v - u) + (v - u)*wf2) == 0)

# ---------- C: the two node systems ----------
def mom(n4):
    om = sp.expand(t*(t - 1)*sp.prod([t - n for n in n4]))
    return [sp.expand(sp.integrate(om*t**k, (t, 0, 1))) for k in range(3)]

def weights(nd):
    V = matrix(6, 6); r = matrix(6, 1)
    for k in range(6):
        r[k] = mpf(1)/(k + 1)
        for i in range(6):
            V[k, i] = nd[i]**k
    return lu_solve(V, r)

def wt1(nd, B):                               # (T2) of case 1
    uu, N = nd[1], nd[3]
    return (B[3]*(1 - N)**4*N*(N - uu)*(N - 2*uu),
            B[1]*uu**4*(1 - uu)*(N - uu)*(2*N - 1 - uu))

def wt2(nd, B):                               # (T1) of case 2
    uu, yy = nd[1], nd[3]
    f = -(1 - yy)**2*(2*uu - 1 - yy)/(1 - uu)**3
    g = -yy**2*(yy - 2*uu)/uu**3
    return (B[3]*f*g*(yy - uu)*(yy - 2*uu)*(yy - 2*uu + 1),
            B[1]*(-uu)*(uu - yy)*(1 - uu))

def case(name, n4, wf, wtest):
    ms = mom(n4)
    rs = [sp.Poly(sp.resultant(m, wf, u), v, domain='QQ') for m in ms]
    g = sp.gcd(sp.gcd(rs[0], rs[1]), rs[2])
    print("  " + name + ": degrees of the resultants", [r.degree() for r in rs],
          "; degree of their gcd", g.degree(), flush=True)
    if g.is_zero:
        out(name + ": elimination degenerate (treat by hand)", False); return
    adm = surv = 0
    if g.degree() > 0:
        print("  gcd =", sp.factor(g.as_expr()), flush=True)
        for vr in sp.Poly(g.sqf_part(), v).nroots(n=40, maxsteps=500):
            if abs(sp.im(vr)) > 1e-25: continue
            vv = sp.re(vr)
            for ur in sp.Poly(wf.subs(v, vv), u).nroots(n=40, maxsteps=500):
                if abs(sp.im(ur)) > 1e-25: continue
                uu = sp.re(ur)
                if max(abs(sp.N(m.subs({u: uu, v: vv}), 40)) for m in ms) > 1e-20:
                    continue
                nd = [mpf(0)] + [mpf(str(sp.N(n.subs({u: uu, v: vv}), 45)))
                                 for n in n4] + [mpf(1)]
                gap = min(abs(nd[i] - nd[j]) for i in range(6) for j in range(i))
                if gap < 1e-12:
                    print("  solution with coinciding nodes dropped:", nd, flush=True)
                    continue
                B = weights(nd)
                if min(abs(B[i]) for i in range(6)) < 1e-12:
                    print("  solution with a zero node sum dropped:", nd, flush=True)
                    continue
                adm += 1
                l, r_ = wtest(nd, B)
                rel = abs(l - r_)/(abs(l) + abs(r_))
                print("  admissible node set", [mp.nstr(z, 15) for z in nd],
                      "weighted test: relative gap", mp.nstr(rel, 8), flush=True)
                if rel < mpf(10)**(-15):
                    surv += 1
                    print("  SURVIVOR (candidate structure)", flush=True)
    print("  " + name + ": admissible solutions of (Qd) + weight-free test:", adm,
          "; survivors of the weighted test:", surv, flush=True)
    out(name + ": no admissible node set satisfies (Qd), the weight-free test"
        " and the weighted test", surv == 0)

case("C1 case 1 (u{3,7}, 2u{4,5}, N{6,10}, 2N-1{8,9})",
     [u, 2*u, v, 2*v - 1], wf1, wt1)
case("C2 case 2 (u{3,10}, 2u{4,5}, y{6,7}, 2u-1{8,9})",
     [u, 2*u, v, 2*u - 1], wf2, wt2)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 78, 2026-12-11 17:10, 16 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to CB were not given to me, so three sub-leaves still wait for their scripts: (X5-0) of L-W4 for BU, pattern Z′ = {2,4,6} of L-α3Z for BW, and the two node systems of 77A for CB.

- **R.** Lemma 77.1 and Theorem 77A are re-derived constant by constant and stand.
- **E, leaf L-α3Z, sub-leaf M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a)** (Δ_2(e) ≠ 0; (c − γ)Δ_2 = κμ with γ = c_e, μ = b∘q, q = Ae_2). Three hand proofs, valid for every κ:
  - **Theorem 78A: stage 6 is not at node 2u.** So c_6 ∉ {0, u, 2u} and x·q_6 = P(c_6) ≠ 0. If c_6 = 2u, rows 4, 5, 6 lie on one affine line, which gives a dead row ρ_0 on {4, 5, 6}. A dead zero-sum single-node row off supp τ lies in N_5 (Lemma 78.1), and ρ_0 ∉ N_6. But N_5 = span(μ, Δ_2) has no room for it.
  - **Theorem 78B: μ on exactly two node values is impossible.** Stages 3, 4, 6 carry q ≠ 0 at three distinct nodes, so e ∈ {3, 4, 6} and γ is not a μ-node. Then 𝒩 is spanned by three single-node rows, and the rows at node γ force q_e = 0, a contradiction. This closes session 77's open item "κ = 0 with μ on two nodes", and the same for κ ≠ 0.
  - **Proposition 78C: for κ ≠ 0 with μ on four node values, c_e = 0.** Then 7 ≤ e ≤ 10, Δ_2 = d(e_e − e_1) + κμ/c, q_e ≠ 0, and the eight weighted stages form four node pairs {3, i}, {4, 5}, {6, i′}, {i″, i‴}. This is residual (Xaκ4), not closed.
- **Case (a) after this session:** μ sits on 4 or at least 7 node values (76.1 with 78B).
  - κ = 0: empty except 77A's two node systems (Script CB).
  - κ ≠ 0: (Xaκ4), and μ on at least 7 nodes; both open.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 | empty except (X5-0): closed test, BU pending | 44–50, 56–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty except Z′ = {2,4,6}: BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | empty: proof | 73.1–75A |
| same, case (a), μ on two nodes (any κ) | **empty: proof** | 78A, 78B |
| same, case (a), κ = 0, μ on ≥ 7 nodes | empty: proof | 76A, 77A(i) |
| same, case (a), κ = 0, μ on 4 nodes | b_1 = 0 empty; b_1 ≠ 0: two node systems, CB pending | 77A; BM |
| same, case (a), κ ≠ 0, μ on 4 nodes | **open: residual (Xaκ4), c_e = 0** | 78C |
| same, case (a), κ ≠ 0, μ on ≥ 7 nodes | open: framed (L-α branch (S) with carrier e) | 49C, 78A |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 77.1 (a)–(d); 77A (i)–(iv), including both computations of a_76 in both cases, and the formulas inside Script CB.
- **[PROOF]** Lemma 78.1, for any explicit tableau: a row with zero sum, on stages of one node off supp τ, with ρA = 0, lies in N_5. It lies in N_6 exactly when it also kills the products of two degree-3 vectors A(w).
- **[PROOF, given c_4 = 2c_3 from 27A]** Lemma 78.2, rows only: if c_6 = 2u, then a_65 = 0, rows 4, 5, 6 are affine in Y_i = x·q_i, and ρ_0 = (Y_5−Y_6)e_4 + (Y_6−Y_4)e_5 + (Y_4−Y_5)e_6 is dead, with ρ_0 ∈ N_5 ∖ N_6.
- **[PROOF, given dim N_5 = 2 and q_12 = 0 (49A), 49.1, 13A]** Theorems 78A and 78B.
- **[PROOF, given 76.1]** Proposition 78C.

**Where 12 stages is used.** Through dim N_5 = 2 and dim 𝒩 = 3.

**Resting on.** Hand proofs, cited and not visible to me:
- 27A (c_4 = 2c_3);
- 49A (dim N_5 = 2, q_12 = 0);
- 13A;
- 49.1;
- Fang's Lemma 6.

Script CC checks the algebra of 78.1, 78.2 and 78C. It decides nothing.

**"New".** 78.1, 78.2, 78A and 78B are not in the sources named in the brief.

**Agenda.**
- R: settled through 77A. Session 78's statements are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged.
- G: stands as sessions 61 + 62 with this table. The full reissue is session 79.

**Plan** (about three sessions after this one).
- 79: G in full, including H's ledger and a short referee of 78A and 78B.
- 80: (Xaκ4), or F.
- 81: buffer and final corrections to G.

**Where session 79 should start.** Write G. Its table is the one above. Ledger additions: Scripts BN to CC unrun; pending decisions BU, BW, CB.

**Where the E work should resume (session 80).**
1. (Xaκ4): κ ≠ 0, four pair nodes, e at node 0 with 7 ≤ e ≤ 10.
   - 𝒩 = P_2(c)∘Δ_2, so every column reads F_j = w_φ(c_j)Δ_2(j), with a quadratic w_φ fixed by the three top columns.
   - The node class {1, e} folds without remainder: Σ_t b_tφ(c_t)(a_t1 + a_te) = b_1∫_0^1φ.
   - Rows give q_6/q_3 = g(c_6) (77.1(d), now unconditional by 78A) and (E_0) at stage e: Σ_{6≤j<e} a_ejπ(c_j) = −u²·x·q_e.
2. Test 78.1 and 78.2 on the other T = {2} sub-leaves (Z = {1,2}; |Z′| = 4, 5, 6). Wherever c_6 = 2u, the row ρ_0 is a dead element of N_5 ∖ N_6 on {4, 5, 6}.

```json
{"session": 78, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with two zero-weight stages besides stage 1 (T = supp tau = {2}, Z' = {2,e}), case (a) (Delta_2(e) != 0, (c - c_e) Delta_2 = kappa mu, mu = b*q): mu on exactly two node values is impossible for every kappa (Theorems 78A, 78B, hand proofs), which closes session 77's open item 'kappa = 0 with mu on two nodes'. Tool (Lemma 78.1, any explicit tableau): a zero-sum row on stages of one node off supp tau with rho A = 0 lies in N_5. Rows only (Lemma 78.2): if stage 6 sits at node 2u = c_4 = c_5 then a_65 = 0 and rows 4, 5, 6 are affine in x*q_i, so rho_0 = (Y_5-Y_6)e_4 + (Y_6-Y_4)e_5 + (Y_4-Y_5)e_6 is dead, in N_5 and not in N_6; since N_5 = span(mu, Delta_2), case (a) forces c_6 off {0,u,2u} with x q_6 = P(c_6) != 0 (78A). Then stages 3, 4, 6 carry q != 0 at three nodes, so with two mu-nodes e is one of 3, 4, 6 and c_e is not a mu-node; N_4^0 is spanned by three single-node rows and the rows at node c_e force q_e = 0, contradiction (78B). Proposition 78C: for kappa != 0 with mu on four nodes, c_e = 0, 7 <= e <= 10, Delta_2 = d(e_e - e_1) + kappa mu/c, residual (Xak4). Session 77 (77.1, 77A, formulas of Script CB) refereed, stands. Open in case (a): kappa = 0 on four nodes (Script CB); kappa != 0 on four nodes (Xak4) and on >= 7 nodes; Z' = T. (X5-0) of L-W4 waits for Script BU, pattern Z' = {2,4,6} for Script BW. Nothing run; Script CC checks the algebra.",
 "status": {"R": "settled through 77A; 78.1, 78.2, 78A, 78B, 78C unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (Script BU pending); L-alpha3Z with M = 0: |Z'| = 3 empty except pattern {2,4,6} (Script BW pending); |Z'| = 2 with T = {2}: case (b) empty; case (a): mu on two nodes empty (78B), kappa = 0 empty except two node systems (Script CB pending), kappa != 0 open as (Xak4) and mu on >= 7 nodes; open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as sessions 61 + 62 with this session's table; full reissue in session 79", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "G: full synthesis in session 79 (with a short referee of 78A, 78B); then E: residual (Xak4), or F",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 77.1 [CHECKED].** I recomputed every constant.
- (a) Stage order at stages 3 and 4 gives q_3 = u²/(2x), Y_4 = v²(3u − 2v)/(2u) and a_43 = v²(v − u)/u². Row 4 of Aq = λ(c − u)q is (v − u)[u − λ(3u − 2v)] = 0, so λ = −1 at v = 2u.
- (b) Solving the Ac² and Aq equations of row 5 for a_53, a_54 and substituting gives 4u·(stage order 2) = (2u − w)(2Y − w²). On Y = w²/2 the level-4 equation is −(w²/4)(w − u)(w − 2u). At w = 2u it holds for all Y, and a_54 = u/3 + Y_5/(6u).
- (c) G_0 = t²(t − 2u)²/4 = −(u/2)(t − 2u)P(t). Rows 3, 4, 5 fix the q-part as (ux/2)(c − 2u)q.
- (d) Both exclusions (c_6 = u copies row 3, c_6 = 0 is a zero row) are correct.

**Theorem 77A [CHECKED].** The frame of 76A is not visible to me, so I rebuilt it.
- With ε = e_e − e_11, k = a_11 − a_e and 𝒩 = span(ε, k, c∘k): Ψ_0 = b_11J_X from column 11, and Ψ_2 = ϑℓ because Δ_φ ∈ N_5 for quadratic φ.
- Column j_1 gives Θ_1 = Wϑℓ − (β_{j_1}/k_{j_1})J_W.
- Column j_2 gives Q_9/Q_10 = −Y²(2Y − 3W)/W³, β_10a_{10,9} = β_9Y²(Y − W)/W², k_9ϑ = β_9Y²(Y − W)/4 and α = W/(2Y − 3W). These agree with 57A(a).
- At Y = 2W: Q_9 = −4 and ϑ = −pW³/4. The fourth-class condition is Q = f(U), from J_U(ψ) = U²(U − 2W)²/4 and J_W(ψ) = W⁴/4.
- (i), (ii), (iii): the coincidence count, the right-Radau argument and the exclusion of the pair {7, 10} (f(W) = 1 against (Sep)) are correct. When e belongs to a pair, β_e = b_11 and q_e = q_11 make the class sums equal the real node sums.
- (iv), Case 1: both values of a_76 re-derived, and (T1)/(T2) reduces to N(N − 2u) = (1 − u)(u − 2N + 1), which is (T3).
- (iv), Case 2: U²(U − 2W)² = f(U)W³(2W − U) gives m_7U(U − W) = (W³β_6/4)(Q_6 − Q_7). With row 7 and the pair relation this is y(y − 2u) + (1 − y)(2u − 1 − y) = 0, which is (T2′).
- Script CB: wt1 and wt2 code (T2) and (T1) correctly, with B[1] = B_u and B[3] the weight at N or y. The leading coefficient of wf2 in u vanishes only at y = 1/2, where wf2 = −1/2, so the elimination loses nothing.

No error found. 77.1(d)'s first alternative (c_6 = 2u) is removed in case (a) by Theorem 78A below; 77A never used it.

## 3. Work

### 3.1 Setting and cited facts

D(1), c_12 = 1, M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a): Δ_2(e) ≠ 0.

Notation: x = c_2, u = c_3, q = Ae_2, Y = x·q, μ = b∘q, γ = c_e, P(t) = −t²(t − 2u)/(2u).

Cited:
- **C1** (27A, 77.1). c_4 = c_5 = 2u, q_3 = u²/(2x), Y_4 = −2u², Y_5 ≠ Y_4, Aq = (u − c)q off stage 2. Also Ac² − c³/3 = x(x − 2u/3)q and Ac³ − c⁴/4 = (x³ − u²x + uxc/2)q off stage 2. D_4 = span(e_2, q, cq).
- **C2** (49A). dim N_5 = 2 and q_12 = 0. Hence μ, cμ ∈ 𝒩 and μ ∈ N_5.
- **C3** (13A). dim 𝒩 = 3.
- **C4** (49.1). rank(N_4|_{Z′}) = dim W_4 − 1.

Three consequences **[PROOF]**:
- **N_5 = span(μ, Δ_2).** Both lie in N_5, and μ_e = 0 ≠ Δ_2(e).
- **(c − γ)Δ_2 = κμ.** cΔ_2 ∈ N_5, and the coefficient of Δ_2 is read at stage e.
- **μ sits on at least two node values.** Δ_2 ∈ N_4 is alive on Z′, so by C4 dim W_4 = 2, and W_4 = span(q, cq) on the weighted stages.

### 3.2 Lemma 78.1 (a dead single-node row lies in N_5) [PROOF]

**Statement.** In any explicit tableau, let ρ be a row with (i) support on stages sharing one node n, none of them in supp τ; (ii) Σρ = 0; (iii) ρA = 0. Then ρ ∈ N_5. Moreover ρ ∈ N_6 if and only if ρ·(A(w_1)∘A(w_2)) = 0 for all w_1, w_2 ∈ {c², Ac}.

**Proof.** E_j is spanned by the monomials c^k∘A(w_1)∘…∘A(w_r), where each w_i is an expression of degree ≥ 1 and the total degree is ≤ j. Each factor A(w_i) has degree ≥ 2.
- r = 0: ρ·c^k = n^kΣρ = 0.
- r = 1: ρ·(c^k∘A(w)) = n^k·ρA·w = 0.
- r ≥ 2 with degree ≤ 5: the factor degrees are (2, 2) or (2, 3). The only factor of degree 2 is Ac, which equals n²/2 on supp ρ because τ = 0 there. So the pairing is a multiple of Σρ or of ρA·w, and vanishes.
- Degree 6: the same reduction kills every monomial that has a factor Ac or has r ≤ 1. What remains is A(w_1)∘A(w_2) with deg w_i = 2. ∎

### 3.3 Lemma 78.2 (three rows at node 2u) [PROOF, given C1]

**Statement.** If c_6 = 2u, then:
- a_65 = 0;
- for i = 4, 5, 6: a_i5 = 0, a_i4 = u/3 + Y_i/(6u), a_i3 = 4u/3 − 4Y_i/(3u), a_i2 = Y_i/x;
- Y_4, Y_5, Y_6 are pairwise distinct;
- ρ_0 := (Y_5 − Y_6)e_4 + (Y_6 − Y_4)e_5 + (Y_4 − Y_5)e_6 has all entries nonzero, Σρ_0 = 0, ρ_0·q = 0, ρ_0A = 0, and ρ_0 ∈ N_5 ∖ N_6.

**Proof.** Write s = a_64 + a_65 and Y = Y_6.
- The Ac² equation of row 6 is a_63 + 4s = 8u/3 − 2Y/(3u). The level-4 equation is a_63 + 8s = 4u. So s = u/3 + Y/(6u) and a_63 = 4u/3 − 4Y/(3u). The stage-order-2 equation is then an identity.
- The Aq equation, times x, is a_63u²/2 − 2u²a_64 + a_65Y_5 = −uY. After substitution it reads a_65(Y_5 + 2u²) = 0. Since Y_5 ≠ Y_4 = −2u², a_65 = 0.
- Row 4 is the member Y = −2u² of this family (a_43 = 4u, a_44 = 0). Row 5 is the member Y = Y_5 (77.1(b)).
- So rows 4, 5, 6 are one affine function of Y_i. Two equal values of Y would give two equal rows, against Lemma 6.
- The coefficients of ρ_0 satisfy Σλ_i = 0 and Σλ_iY_i = 0, so ρ_0A = 0 and ρ_0·q = 0. By Lemma 78.1, ρ_0 ∈ N_5.
- Off stage 2, A(c²) and A(Ac) are polynomials in c plus multiples of q. So ρ_0 on products of two such vectors is a multiple of Σλ_iY_i² = −(Y_4 − Y_5)(Y_5 − Y_6)(Y_6 − Y_4) ≠ 0. For A(c²)∘A(c²) the multiple is (x − 2u/3)² ≠ 0 unless x = 2u/3. In that exceptional case use A(Ac)∘A(Ac), whose multiple is (x/2 − u/3 + τ_2/x)² = (u/3)², with τ_2 = −x²/2. So ρ_0 ∉ N_6. ∎

### 3.4 Theorem 78A (case (a): stage 6 is not at 2u) [PROOF, given C1, C2, C4]

**Statement.** In case (a), for every κ: c_6 ∉ {0, u, 2u} and x·q_6 = P(c_6) ≠ 0.

**Proof.** By 77.1(d) it suffices to exclude c_6 = 2u. Assume it.
- By Lemma 78.2, ρ_0 ∈ N_5, so ρ_0 = aμ + bΔ_2.
- Since Δ_2 ∈ N_6 and ρ_0 ∉ N_6, a ≠ 0.
- μ has a carrier i off node 2u (3.1). There 0 = aμ_i + bΔ_2(i), so b ≠ 0 and Δ_2 = −(a/b)μ at every stage outside {4, 5, 6}.
- If e ∉ {4, 5, 6}, then Δ_2(e) = −(a/b)μ_e = 0, a contradiction. So e ∈ {4, 5, 6} and γ = 2u.
- At a carrier i off node 2u, (c − 2u)Δ_2 = κμ gives κ = −(a/b)(c_i − 2u) ≠ 0.
- With κ ≠ 0, the same identity on node 2u gives μ = 0 there. So the two weighted stages among 4, 5, 6 have q = 0, against the distinctness of Y_4, Y_5, Y_6. ∎

### 3.5 Theorem 78B (case (a): μ is not on exactly two nodes) [PROOF, given 78A, C1–C3]

**Statement.** In case (a), for every κ, μ does not sit on exactly two node values.

**Proof.** Assume μ sits on exactly n_1, n_2.

*Step 1: e ∈ {3, 4, 6}, and γ ∉ {n_1, n_2}.* By C1 and 78A, stages 3, 4, 6 have q ≠ 0 at the three distinct nodes u, 2u, c_6. If all three were weighted, μ would sit on three nodes. So e is one of them, and the other two carry μ at n_1 and n_2. Then γ = c_e is the third node.

*Step 2: 𝒩 is spanned by three single-node rows.* The node pieces μ^{(1)}, μ^{(2)} are combinations of μ and cμ, so they lie in 𝒩 (C2). Put Δ^γ := Δ_2 − κ(μ^{(1)}/(n_1 − γ) + μ^{(2)}/(n_2 − γ)). By (c − γ)Δ_2 = κμ this is the part of Δ_2 on node γ. It lies in 𝒩, and Δ^γ(e) = Δ_2(e) ≠ 0. So 𝒩 = span(μ^{(1)}, μ^{(2)}, Δ^γ) by C3.

*Step 3: the rows at node γ.* Let S be the set of stages ≤ 11 at node γ other than stage 2, and R the rows on S with zero sum that kill q.
- Each ρ ∈ R kills P(c), e_2, q and cq, hence E_4, and vanishes at stage 12. So ρ ∈ 𝒩. It is supported on node γ, so by Step 2, R ⊆ ℝΔ^γ.
- Δ^γ kills e_2 ∈ E_4, so Δ^γ(2) = 0 and Δ^γ is supported on S. It has zero sum, so S ∖ {e} ≠ ∅.
- Every stage of S ∖ {e} is stage 1 or a weighted stage with μ = 0. So q = 0 on S ∖ {e}.
- dim R ≥ |S| − 2, so |S| ≤ 3. If S = {e, p, p′}, then e_p − e_{p′} ∈ R is not a multiple of Δ^γ. So S = {e, g} and Δ^γ = d(e_e − e_g).
- Δ^γ·q = 0 gives q_e = q_g = 0.

By Step 1, q_e ≠ 0. Contradiction. ∎

**Cross-check [SKETCH].** Before finding 78A I closed the sub-cases "κ = 0, e ≥ 7" by a different route. Each weighted stage p off supp 𝒩 with c_p ≠ 1 needs two node values ≠ 1 above it, because I_y is not a multiple of one δ_w on 𝒬. With G_{2u} = {4, 5, 6} only node u is available above stage 6. The two routes agree.

### 3.6 Proposition 78C (κ ≠ 0, μ on four nodes) [PROOF, given 76.1, 77.1]

**Statement.** In case (a) with κ ≠ 0 and μ on four node values n_1, …, n_4:
- (i) the eight weighted stages 3..11 other than e form four node pairs, with zero node sums of μ and different q inside each pair; no pair node is 0 or γ;
- (ii) γ = 0, Δ_2(1) = −Δ_2(e) =: −d, and Δ_2 = d(e_e − e_1) + κμ/c;
- (iii) 7 ≤ e ≤ 10; stages 3 to 6 are weighted; {4, 5} is the pair at 2u; stages 3 and 6 sit at u and at N = c_6 ∉ {0, u, 2u}, with q_6/q_3 = P(N)/P(u), and their partners lie in 7..11;
- (iv) d·q_e = κσ/Π_4(0) ≠ 0, where the node sums of b∘q² are σ/Π_4′(n).

**Proof.**
- (i) is 76.1(iii). μ = 0 on node γ because κ ≠ 0.
- (ii) Δ_2 kills c^j for j ≤ 6 and sits on at most six node values (the pair nodes, γ and 0), so its node sums vanish. At node γ the only stages with Δ_2 ≠ 0 can be e and, if γ = 0, stage 1. Since Δ_2(e) ≠ 0, γ = 0.
- (iii) Stages 3, 4, 5 are not at node 0. c_6 = 0 is a zero row (77.1(d)). e = 11 gives Δ_2(e) = b_12a_{12,11} = Δ_1(e) = 0. The rest is 78A and (i).
- (iv) Δ_2·q = 0 reads d·q_e + κΣ_n S_n/n = 0, and Σ_n 1/(nΠ_4′(n)) = −1/Π_4(0). ∎

**Count for (Xaκ4) (a count, not a proof).** The unknown nodes are u, N and n_4. The equations known so far:
- the degree-8 rule on 0, u, 2u, N, n_4, 1 (three equations if b_1 ≠ 0);
- the relation q_6/q_3 = g(N);
- the column identities, not yet written.

I make no conjecture.

## 4. Computations to run

**Script CC (session 78).**

*Purpose.* It checks algebra only; the proofs are by hand.
- Part A: Lemma 78.2. Row 6 at node 2u (a_65(Y_5 + 2u²) = 0, the affine family, row 4 as its member Y = −2u²) and the Vandermonde value of ρ_0 on q².
- Part B: Lemma 78.1 on synthetic exact tableaux. Rows 5, 6, 7 share a node, have τ = 0, and row 7 is an affine combination of rows 5 and 6. The dead row must kill every expression monomial of degree ≤ 5 (1 + 1 + 2 + 5 + 14 + 42 of them) and must not kill A(c²)∘A(c²).
- Part C: the partial-fraction identity of 78C(iv).

*Confirms.* ALL PASS.

*Refutes.* A FAIL in A reopens 78.2 and so 78A and 78B. A FAIL in B reopens 78.1. A FAIL in C reopens 78C(iv) only.

*Expected time.* A few seconds.

```python
import sympy as sp
from fractions import Fraction as Fr
import random

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

R = sp.Rational
u, Y, Y4, Y5, Y6, a3, a4, a5 = sp.symbols('u Y Y4 Y5 Y6 a3 a4 a5')

# ---------- A: Lemma 78.2, row 6 at node 2u ----------
e1 = Y + u*a3 + 2*u*(a4 + a5) - 2*u**2                       # stage order 2
e2 = u**2*a3 + 4*u**2*(a4 + a5) - R(8, 3)*u**3 + R(2, 3)*u*Y  # A c^2
e3 = u**2*a3/2 - 2*u**2*a4 + a5*Y5 + u*Y                      # x*(Aq - (u-c)q)
e4 = u**3*a3 + 8*u**3*(a4 + a5) - 4*u**4                      # level 4
so = sp.solve([e2, e4], [a3, a4], dict=True)[0]
out("A1 stage order 2 is implied by the A c^2 and level-4 equations",
    sp.simplify(e1.subs(so)) == 0)
out("A2 the Aq equation reduces to a_65 (Y_5 + 2u^2) = 0",
    sp.simplify(e3.subs(so) - a5*(Y5 + 2*u**2)) == 0)
r3 = so[a3].subs(a5, 0); r4 = so[a4].subs(a5, 0)
out("A3 family: a_i3 = 4u/3 - 4Y/(3u), a_i4 = u/3 + Y/(6u)",
    sp.simplify(r3 - (4*u/3 - 4*Y/(3*u))) == 0 and
    sp.simplify(r4 - (u/3 + Y/(6*u))) == 0)
out("A4 row 4 is the member Y = -2u^2 (a_43 = 4u, a_44 = 0)",
    sp.simplify(r3.subs(Y, -2*u**2) - 4*u) == 0 and
    sp.simplify(r4.subs(Y, -2*u**2)) == 0)
lam = [Y5 - Y6, Y6 - Y4, Y4 - Y5]; Ys = [Y4, Y5, Y6]
out("A5 rho_0: zero sum, kills Y, and rho_0.(Y^2) = -(Y4-Y5)(Y5-Y6)(Y6-Y4)",
    sp.expand(sum(lam)) == 0 and
    sp.expand(sum(l*y for l, y in zip(lam, Ys))) == 0 and
    sp.expand(sum(l*y**2 for l, y in zip(lam, Ys))
              + (Y4 - Y5)*(Y5 - Y6)*(Y6 - Y4)) == 0)

# ---------- B: Lemma 78.1 on synthetic exact tableaux ----------
def matvec(A, v):
    return [sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(v))]
def had(p, q_):
    return [a*b for a, b in zip(p, q_)]
def dot(p, q_):
    return sum(a*b for a, b in zip(p, q_))

def synth(seed):
    rnd = random.Random(seed)
    def r():
        while True:
            val = Fr(rnd.randint(-9, 9), rnd.randint(1, 9))
            if val != 0:
                return val
    s = 8
    A = [[Fr(0)]*s for _ in range(s)]
    A[1][0] = r()
    for i in (2, 3):
        for j in range(i):
            A[i][j] = r()
    c = [sum(A[i]) for i in range(4)]
    n = r()
    for i in (4, 5):
        A[i][2] = r(); A[i][3] = r()
        A[i][1] = (n*n/2 - A[i][2]*c[2] - A[i][3]*c[3])/c[1]
        A[i][0] = n - A[i][1] - A[i][2] - A[i][3]
    while True:
        al = r()
        if al != 1:
            break
    be = 1 - al
    for j in range(4):
        A[6][j] = al*A[4][j] + be*A[5][j]
    for j in range(7):
        A[7][j] = r()
    rho = [Fr(0)]*s
    rho[4] = al; rho[5] = be; rho[6] = Fr(-1)
    return A, rho, n

for seed in (1, 2, 3):
    A, rho, n = synth(seed)
    s = len(A)
    one = [Fr(1)]*s
    c = matvec(A, one)
    tau = [x - y*y/2 for x, y in zip(matvec(A, c), c)]
    pre = (c[4] == c[5] == c[6] == n and tau[4] == tau[5] == tau[6] == 0
           and sum(rho) == 0
           and all(sum(rho[i]*A[i][j] for i in range(s)) == 0 for j in range(s))
           and A[4] != A[5])
    out("B%d.0 preconditions: one node, tau = 0, zero sum, rho A = 0" % seed, pre)
    M = {0: [one]}; Fd = {}
    for d in range(1, 7):
        Fd[d] = [matvec(A, w) for w in M[d - 1]]
        M[d] = [had(xv, yv) for f in range(1, d + 1)
                for xv in Fd[f] for yv in M[d - f]]
    cnt = sum(len(M[d]) for d in range(6))
    bad = sum(1 for d in range(6) for vec in M[d] if dot(rho, vec) != 0)
    print("  seed", seed, ": monomials of degree <= 5:", cnt,
          "; not killed:", bad, flush=True)
    out("B%d.1 rho kills every expression of degree <= 5" % seed, bad == 0)
    Ac2 = matvec(A, had(c, c))
    v6 = dot(rho, had(Ac2, Ac2))
    alive6 = sum(1 for vec in M[6] if dot(rho, vec) != 0)
    print("  degree 6: rho.(A c^2)^2 =", v6, "; monomials not killed:", alive6,
          "of", len(M[6]), flush=True)
    out("B%d.2 rho does not kill A(c^2)*A(c^2) (so rho is not in N_6)" % seed,
        v6 != 0)

# ---------- C: Proposition 78C(iv) ----------
n1, n2, n3, n4, t = sp.symbols('n1 n2 n3 n4 t')
Pi = (t - n1)*(t - n2)*(t - n3)*(t - n4)
dPi = sp.diff(Pi, t)
tot = sum(1/(nn*dPi.subs(t, nn)) for nn in (n1, n2, n3, n4)) + 1/Pi.subs(t, 0)
out("C1 sum_n 1/(n Pi'(n)) = -1/Pi(0)", sp.simplify(tot) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 79, 2026-12-11 17:16, 7 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to CC (sessions 63 to 78) were not given to me, so three sub-leaves still wait for their scripts: (X5-0) of L-W4 for BU, pattern Z′ = {2,4,6} of L-α3Z for BW, and the two node systems of 77A for CB.

- **R.** Session 78 (78.1, 78.2, 78A, 78B, 78C) is re-derived line by line and stands. One simplification: in 78.2 the proof of ρ_0 ∉ N_6 needs no exceptional case.
- **G.** The synthesis is reissued in full (3.2 to 3.6).
- **E, leaf L-α3Z, residual (Xaκ4)** (M = 0, T = {2}, Z′ = {2, e}, case (a), κ ≠ 0, μ on four nodes, c_e = 0):
  - **Proposition 79.1:** with b_1 = 0 it is empty. The five weighted nodes are right-Radau nodes and contain u and 2u, so D would have roots ξ and 2ξ − 1. It has none, by BL's root table with margin 0.03; Script CD certifies this by a resultant.
  - **Proposition 79.2:** with b_1 ≠ 0 the node sets are finite. The six nodes 0, u, 2u, N, n_4, 1 carry a degree-8 rule exactly when a 3×3 determinant in u (degree ≤ 6) vanishes, and then N + n_4 and N·n_4 are rational in u. Script CD lists the sets.
  - **Lemma 79.3:** the column frame for the next step.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof (distinct nodes: any c_12) | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation, except (X5-0): closed test, BU pending | 43–52, 55–70; AY, AZ, BD, BI, BM |
| L-α3Z, M = 0, \|Z′\| = 3 | empty: proof, except Z′ = {2,4,6}: 2 unknowns, 4 equations, BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | empty: proof | 73.1–75A |
| same, case (a), μ on two nodes | empty: proof | 78A, 78B |
| same, case (a), κ = 0 | empty: proof, except two node systems (5 equations, 2 unknowns each), CB pending | 76A, 77A; BM |
| same, case (a), κ ≠ 0, μ on 4 nodes (Xaκ4) | **b_1 = 0 empty (79.1; CD)**; b_1 ≠ 0 open: finitely many node sets (79.2), columns not yet run | 78C, 79.1–79.3 |
| same, case (a), κ ≠ 0, μ on 7 nodes | open: framed | 49C, 78A |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty: proof + exact computation | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 78.1, 78.2, 78A, 78B, 78C.
- **[PROOF, given 78C, BL's root table]** Proposition 79.1.
- **[PROOF, given 78C, BL]** Proposition 79.2 (the reduction; the list **[NEEDS COMPUTATION]**, Script CD).
- **[PROOF, given 78C, 49A, 13A]** Lemma 79.3: in (Xaκ4), 𝒩 = P_2(c)∘Δ_2 and w_φ(c_11) = −c_11·I_{c_11}(φ)/(κq_11) on 𝒬.

**Resting on.** Hand proofs cited and not visible to me: 27A, 49A, 13A, 49.1, 76.1, Fang's Lemma 6. BL's outputs (Appendix 4).

**Agenda.**
- R: settled through session 78.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: reissued here in full. The final session should reissue the table with corrections.

**Plan** (about two sessions after this one).
- 80: (Xaκ4) with b_1 ≠ 0, from 79.3.
- 81: final table and corrections to G.

**Where session 80 should start.** (Xaκ4), b_1 ≠ 0. Setting: e at node 0 with 7 ≤ e ≤ 10; weighted pairs {3, i}, {4, 5}, {6, i′}, {i″, i‴} at u, 2u, N, n_4; Δ_2 = d(e_e − e_1) + κμ/c.
1. Column j reads F_j(φ) = w_φ(c_j)·Δ_2(j) on 𝒬, with w_φ a quadratic. Column 11 fixes w_φ(c_11) (79.3). Columns 10 and 9 fix w_φ at two further node values, or at 0 if one of them is e.
2. Every further column is then one relation among δ and I functionals on the three-dimensional 𝒬, the same mechanism as 57A and 64A. The class {1, e} folds: Σ_t b_tφ(c_t)(a_t1 + a_te) = b_1∫_0^1 φ.
3. The rows give q_6/q_3 = P(N)/P(u) and, at stage e, Σ_{6≤j<e} a_ejπ(c_j) = −u²·x·q_e.
4. Script CD's node list (if given) reduces all of this to finitely many numerical tests.

```json
{"session": 79, "item": "R+G+E",
 "verdict": "Synthesis G reissued in full (master table, open leaves with reduced systems and counts, what non-existence for c_12 = 1 still needs, what c_12 != 1 needs, ledger). Session 78 (78.1, 78.2, 78A, 78B, 78C) refereed, stands. New in leaf L-alpha3Z, sub-leaf M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0, mu on four nodes (residual (Xak4), e at node 0): with b_1 = 0 it is empty (Proposition 79.1: the five weighted nodes are right-Radau and contain u and 2u, so the Radau quartic D would have roots xi and 2 xi - 1; it has none by the root table of Script BL, margin 0.03; Script CD certifies Res(D(t), D(2t-1)) != 0); with b_1 != 0 the six nodes 0, u, 2u, N, n_4, 1 must carry a degree-8 rule, which is one 3x3 determinant in u of degree <= 6 with N + n_4 and N n_4 rational in u (Proposition 79.2; Script CD lists the node sets), and N_4^0 = P_2(c)*Delta_2 with the top column explicit (Lemma 79.3). Open for c_12 = 1: (X5-0) of L-W4 (Script BU), pattern Z' = {2,4,6} (Script BW), 77A's two node systems (Script CB), (Xak4) with b_1 != 0, kappa != 0 with mu on seven nodes, Z' = T, Z = {1,2}, |Z'| = 4..6, the M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 78", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (BU pending); L-alpha3Z, M = 0: |Z'| = 3 empty except {2,4,6} (BW pending); |Z'| = 2, T = {2}: case (b) empty, case (a) empty for kappa = 0 except two node systems (CB pending), kappa != 0: (Xak4) empty for b_1 = 0 (79.1, CD), open for b_1 != 0 (finite node sets, 79.2), mu on seven nodes open; open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3 (m >= 4)", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "reissued in full this session; final table in session 81", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: (Xak4) with b_1 != 0 from Lemma 79.3; then the final table (G)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 78.1 [CHECKED].** An expression monomial is c^k∘A(w_1)∘…∘A(w_r) with deg w_i ≥ 1.
- For r ≤ 1 the pairing with ρ is a multiple of Σρ or of ρA·w.
- For r ≥ 2 and degree ≤ 5 the factor degrees are (2,2) or (2,3). The only factor of degree 2 is Ac, which is n²/2 on supp ρ, so the monomial reduces to r ≤ 1.
- At degree 6 the only monomials that do not reduce are A(w_1)∘A(w_2) with w_i ∈ {c², Ac}.

**Lemma 78.2 [CHECKED].** I rebuilt the constants of C1 from D_3 = span(e_2, q) and D_4 = span(e_2, q, cq) at stages 3 and 4.
- Ac² − c³/3 = x(x − 2u/3)q, and Ac³ − c⁴/4 = (x³ − u²x + uxc/2)q. The second takes the values x³ − u²x/2 at stage 3 and x³ at stage 4.
- Row 6 at node 2u: a_63 + 4s = 8u/3 − 2Y/(3u) and a_63 + 8s = 4u. So s = u/3 + Y/(6u) and a_63 = 4u/3 − 4Y/(3u). Stage order 2 is then an identity.
- The Aq equation becomes a_65(Y_5 + 2u²) = 0.
- Row 4 is the member Y = −2u², and row 5 is the member Y = Y_5.
- Σλ_iY_i² = −(Y_4−Y_5)(Y_5−Y_6)(Y_6−Y_4), tested at (0, 1, 2): −2 on both sides.
- **Simplification.** A(Ac) = c³/6 + (β/2 + τ_2)q off stage 2, with β = x(x − 2u/3) and τ_2 = −x²/2. So β/2 + τ_2 = −ux/3 for every x, and ρ_0·(A(Ac)∘A(Ac)) = (u/3)²Σλ_iY_i² ≠ 0 always. The case split on x = 2u/3 is unnecessary.

**Theorem 78A [CHECKED].**
- The alternative "c_6 = 2u or Y_6 = P(c_6)" is row 6 of (E_0), which has an empty left side: (c_6 − 2u)(Y_6 − P(c_6)) = 0. I re-derived (E_0) from the two formulas above.
- c_6 = u gives a_63 = s = 0 and a_65(q_5 − q_4) = 0, so row 6 copies row 3. c_6 = 0 gives a zero row.
- The chain a ≠ 0, b ≠ 0, e ∈ {4,5,6}, κ ≠ 0, μ = 0 on node 2u is correct. Δ_2 ∈ N_6 holds by Lemma 8, and the two stages of {4,5,6} other than e are weighted because Z′ = {2, e}.

**Theorem 78B [CHECKED].**
- Step 2: off node γ, Δ_2 = κμ/(c − γ), so Δ^γ is the node-γ part of Δ_2. It vanishes at stage 12 because Δ_2(12) = 0 when c_12 = 1.
- Step 3 uses E_4 = P_4(c) + D_4, which is correct.
- The sub-case e = 4 is covered: stage 5 then lies in S with q_5 = 0, and S = {4, 5} gives q_4 = 0.
- The case S = {e} gives Δ^γ(e) = 0 by the zero sum.

**Proposition 78C [CHECKED, given 76.1].**
- Δ_2(2) = 0 because e_2 ∈ D_2. At node γ only e and stage 1 can carry Δ_2. Δ_2 sits on at most six node values and kills seven powers, so γ = 0.
- q∘q has degree 6, so b∘q² kills only P_2(c), and its four node sums are σ/Π_4′(n).
- σ ≠ 0: otherwise b_iq_i(q_i − q_j) = 0 in a pair, against "different q".

No error found.

## 3. Work

### 3.1 Residual (Xaκ4): three statements

Setting: 78C. The weighted stages are 3..11 without e, and stage 12, and stage 1 if b_1 ≠ 0. The pair nodes are u, 2u, N = c_6 and n_4, pairwise distinct, none of them 0.

**Proposition 79.1 [PROOF, given 78C and BL's root table; Script CD certifies exactly].** In (Xaκ4), b_1 ≠ 0.

*Proof.* Let b_1 = 0.
- The weighted node values are the four pair nodes and 1. No pair node equals 1: four node values cannot carry a rule of degree 8, since ∫ω² > 0 for the quartic node polynomial ω.
- So there are five node values, 1 among them, with node polynomial (t − 1)p(t). Exactness to degree 8 makes (t − 1)p orthogonal to P_3, so p(t) = D(1 − t). BL confirms q(t) = D(1 − t).
- Hence ξ = 1 − u and 2ξ − 1 = 1 − 2u are both roots of D.
- BL's roots are 0.139760, 0.416410, 0.723157, 0.942896. The values 2ξ − 1 are −0.720, −0.167, 0.446314, 0.885792.
- D > 0 on t ≤ 0, because D(−s) has positive coefficients.
- The other two values are at distance 0.030 and 0.057 from the nearest root. ∎

**Proposition 79.2 [PROOF of the reduction; the list NEEDS COMPUTATION].** In (Xaκ4) with b_1 ≠ 0:
- The weighted node values are the six distinct values 0, u, 2u, N, n_4, 1. A pair node at 1 would give a five-node rule of degree 8 containing 0 and 1, which does not exist (BL).
- A rule on six distinct nodes is exact to degree 8 exactly when its node polynomial ω is orthogonal to P_2.
- Write ω = g(t)(t² − e_1t + e_2) with g = t(t − 1)(t − u)(t − 2u), and m_j(u) = ∫_0^1 g·t^j dt, which is quadratic in u.
- The conditions are m_{k+2} − e_1m_{k+1} + e_2m_k = 0 for k = 0, 1, 2. They are linear in (e_1, e_2) = (N + n_4, N·n_4).
- So det[m_{i−j+2}]_{i,j=0..2} = 0, a polynomial condition on u of degree ≤ 6. Then e_1, e_2 are rational in u where the 2×2 minor m_0m_2 − m_1² ≠ 0.

**[CONJECTURE]** The determinant is, up to trivial factors, the sextic of Script AX (session 46), whose system also asked for a degree-8 six-node rule with nodes p and 2p. Its real roots were 0.298178850128 and 0.809039266804. Script CD prints the comparison. I cannot see session 46's system, so this is a guess.

**Lemma 79.3 [PROOF, given 78C, C2, C3].** In (Xaκ4):
- 𝒩 = P_2(c)∘Δ_2. Indeed cΔ_2 = κμ and c²Δ_2 = κcμ lie in 𝒩, Δ_2 sits on at least four node values, and dim 𝒩 = 3.
- For a cubic φ put Δ_φ = Σ_r φ_rΔ_{r+1}. Then Δ_φ ∈ N_4 and it vanishes at stage 12, so Δ_φ = w_φ(c)∘Δ_2 with w_φ ∈ P_2. Also w_φ ∈ P_1 for deg φ ≤ 2, and w_{t−1} = 1.
- For φ ∈ 𝒬, column 11 reads −b_11I_{c_11}(φ) = w_φ(c_11)·κb_11q_11/c_11. Stage 11 is weighted because e ≤ 10, and q_11 ≠ 0 because every weighted stage of 3..11 is a carrier. So w_φ(c_11) = −c_11·I_{c_11}(φ)/(κq_11). ∎

**Count for (Xaκ4), b_1 ≠ 0 (a count, not a proof).**
- Unknowns: finitely many node sets, with e ∈ {7, …, 10} and the partner pattern.
- Tests per set: q_6/q_3 = P(N)/P(u) against the column value, as in 77A's duality, and one relation per column below the top three.

### 3.2 Synthesis G: what is established

**Any c_12.**
1. Theorem S, Corollary 1, Theorem D (second reader).
2. Lemmas 58.1 and 58.2, and Theorem 58A (the excluded rows with z large).
3. 8E; 14.1; 49.1: |Z′| + 2 dim W_4 ≤ 6.
4. 59A: c_12 = 1 ⇔ D(1) up to gauge.
5. Lock 58B.

**With c_12 = 1.**
6. The flag: dim D_2..D_4 = 1, 2, 3 (13A), and dim D_5 ≤ 5 (42B).
7. Structure by m:
   - m = 1 is shape (α3), with c_4 = 2c_3;
   - m = 2 has T ⊇ {2,3,4,5};
   - m = 3 never occurs (69A);
   - m ≥ 4 has τ = Q(c) on T, and stage 5 or 6 lies in T (67B).
8. Tools:
   - node-group rules (32.1, 33A), column lemma, second-node lemma;
   - two-column lemma 45.1, pair lock 50.2, seven-node lock 40A;
   - folding 56A, the one-functional fold 66.1 and the two-functional fold 67.2;
   - eigen-row 57.1, off-T lemma 60.2;
   - commutator defect 63.1;
   - weighted fold 71.1, triple lemma 74.1, two-top fold 75.2;
   - row-column duality 77.1;
   - dead single-node row 78.1.
9. Closed chains:
   - M = 2: 15A → 21A.
   - M = 1, z = 0, 1: 24A → 40A, and 53A.
   - L-α: 34A → 42A → 54.1, 54.2 → 63A.
   - L-W4: 43–52 and 55–70, all except (X5-0).
   - L-α3Z with M = 0: |Z′| = 3 by 71A and 72A; |Z′| = 2 case (b) by 73A → 75A; case (a) with μ on two nodes by 78B; case (a) with κ = 0 off four nodes by 76A and 77A(i); (Xaκ4) with b_1 = 0 by 79.1.

### 3.3 Synthesis G: open leaves for c_12 = 1, with reduced systems and counts

**Reduced to a deciding script (outcome unknown to me).**
- **(X5-0)** (L-W4, b_1 = 0, z = 6, T = Z′ on five nodes, c_11 = 0).
  - By 70C the system is the folded system of 57A's leaf: six-node degree-8 rules containing 0, 1 − 2W, 1 − W, 1, with the tests T0 to T3.
  - Script BU decides it from scratch.
  - Script BI (run) found no survivor on 57A's four node sets. I cannot see 70C's proof, so I do not claim that BI's verdict transfers, although 70C's wording suggests it.
- **L-α3Z, M = 0, Z′ = {2,4,6}** (72B).
  - Unknowns u, y.
  - Equations: 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²), and three quadrature equations linear in y for the nodes 0, u, 2u, y, (3u − 1)/2, 1.
  - Count: 2 unknowns, 4 equations. Script BW.
- **L-α3Z, M = 0, Z′ = {2, e}, case (a), κ = 0, μ on four nodes, b_1 ≠ 0** (77A).
  - Case 1: node pairs u{3,7}, 2u{4,5}, N{6,10}, 2N − 1{8,9}, with N² − 4uN + u² + 2N − 1 = 0.
  - Case 2: node pairs u{3,10}, 2u{4,5}, y{6,7}, 2u − 1{8,9}, with 2y² − 4uy + 2u − 1 = 0.
  - Each has three more quadrature equations and one weighted test. Count: 2 unknowns, 5 equations. Script CB.

**Framed with a finite node list, not closed.**
- **(Xaκ4), b_1 ≠ 0:** see 3.1.

**Framed, with no count.**
- **Case (a), κ ≠ 0, μ on seven nodes.** The eight weighted stages have the twin {4,5} as their only coincidence. e ≥ 6, 𝒩 = P_2(c)∘Δ_2, and Δ_2 = κμ/(c − γ) off node γ. This is L-α's branch (S) with one extra carrier e. 36's support lock and 40A are the instruments.
- **Z′ = T = {2, t}** (49C(a), second form): γ = c_2 and Δ_2(2) = −Δ_2(t).
- **M = 0, Z = {1, 2}:** shape (α) with b_1 = 0. It needs 34A–42A and 63A re-read for uses of b_1 ≠ 0.
- **M = 0, |Z′| = 4, 5, 6 with m = 1:** dim W_4 ≤ 1, and {2,3,4,f} ⊂ Z′ when W_4 = 0. 78.2 gives a dead row in N_5 ∖ N_6 wherever c_6 = 2u.
- **M = 1, m = 1:** |Z′| = 2, where Z′ is two of {3,4,f} and T = S; |Z′| = 3, 4, where {3,4,f} ⊂ Z′ and η = y·1_S.
- **L-L2** (M = 1, m = 2, z = 2): on the bound of 49.1, N_5 = span(b∘τ, b∘τ²).
- **L-K** (M = 1, m = 2): z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}.
- **L-M1m3** (M = 1, m ≥ 4): S is one cancelling pair, or |S| ≤ 3 with 12 ∈ S.

No leaf is a candidate. Every reduced system is overdetermined.

### 3.4 Synthesis G: what a complete proof of non-existence for c_12 = 1 still needs

1. **Four script outcomes:**
   - BU: no survivor.
   - BW: no common solution.
   - CB: no survivor in either case.
   - CD, part A: the resultant is nonzero.
2. **The open leaves of 3.3 closed:** (Xaκ4) with b_1 ≠ 0; κ ≠ 0 on seven nodes; Z′ = T; Z = {1,2}; |Z′| = 4..6; the two M = 1, m = 1 groups; L-L2; L-K; L-M1m3.
3. **External statements proved or checked:**
   - Fang's Theorem 2: M ≤ 2 for z ≤ 1, and the pair structure of M = 2;
   - strict growth (Theorem 1), where 13A and 42B use it;
   - Fang's Lemma 6 and Butcher's bound (no equal rows, b_12 ≠ 0, every "unused stage" step).
4. **The algebra scripts BN to CC run** (16 scripts; 13 of them check algebra only).
5. **An independent reading of the hand proofs of sessions 4 to 79.** Only Theorem S, Corollary 1 and Theorem D have had a second reader. Priority:
   - 13A, 42B, 49.1 and 59A, which every row uses;
   - 69A, which removes m = 3 everywhere;
   - 27A and 49A, on which all of L-α3Z rests;
   - then the chains of 3.2, item 9.

### 3.5 Synthesis G: what the case c_12 ≠ 1 needs

Unchanged since session 61 (its 3.5); no session of this run worked on it.

**Known.**
- Δ_1(12) ≠ 0 and dim E_7 ≤ 11.
- Either Δ_1 sits on at least nine node values, or a lower stage shares the node c_12 and carries Δ_1. The second always holds for M = 1, 2.
- Under the lock 58B: dim D_4 = 3, N_4 = Δ_1P_3(c), and M ∈ {0} ∪ {≥ 3}.
- The column identities hold on cubics with zero mean over [c_12, 1].
- A pair {j, 12} folds to an 11-stage method of order 9 − ν.

**Needed.**
1. dim D_4 = 3 off the lock. The squeeze gives only ≤ 4.
2. Rows M = 1, 2 through the fold, with the lost order conditions written out.
3. Row M = 0 under the lock, on the model of Theorem D.
4. Fang's Theorem 3(4).

No count exists. The tools 56A, 66.1, 67.2 and 78.1 use D(1) only through "Δ_φ vanishes at stage 12", which 59C(c) replaces by the zero-mean condition. They should transfer **[SKETCH]**.

### 3.6 Synthesis G: ledger, pending scripts, reading order, picture

**Ledger.**
- External, unchecked: Fang's Theorems 1 (growth), 2, 4 and Lemma 6; Butcher's bound.
- Second reader: Theorem S, Corollary 1, Theorem D.
- Algebra machine-checked (Appendix 4): sessions 3 to 62. Exact decisions run: (P2) by AD–AF, AY, AZ, BD, BF (refuted 54's conjecture; superseded by 63A), BI, BL, BM.
- Hand proofs, each read once by the following session (the same model): everything else, including all of sessions 63 to 79.
- Unrun: BN to CC, and CD.

**Pending scripts.**

| Script | Session | Decides or checks | If it fails |
|---|---|---|---|
| BU | 70 | (X5-0): the tests T0–T3 on each node set | a survivor ⇒ candidate in L-W4 |
| BW | 72 | Z′ = {2,4,6}: four equations in (u, y) | a common root ⇒ candidate |
| CB | 77 | 77A's two node systems | a survivor ⇒ candidate |
| CD | 79 | Res(D(t), D(2t − 1)) ≠ 0; the node list of (Xaκ4) | resultant 0 ⇒ 79.1 open again |
| BN–BT, BV, BX–CA, CC | 63–78 | algebra inside 63A, 64A, 65A–C, 66A, 67A, 68A, 69A–B, 71A, 73A, 74A–B, 75A, 76A, 78.1–78C | the named theorem is open again |

**Reading order for a referee.**
1. 59A, 13A, 42B, 49.1, 69A.
2. 58.1 → 58A.
3. M = 2.
4. 27A → 40A, 53A.
5. 34A → 42A, 54.1, 54.2, 63A.
6. L-W4: 43–44, 45.1, 56A, 57.1, 60.1–60.2, 64A–70C.
7. L-α3Z: 49A–C, 71–78.

**Picture.**
- For c_12 = 1 the flag (1, 2, 3, ≤ 5) is one below every known 13-stage method at each level.
- Every closed leaf closed the same way: 𝒩 (dimension 3) is forced onto pair differences, node measures or P_2(c)∘Δ_2, and the top columns then contradict the independence of point and integral functionals on cubics, or a quadrature count.
- The fifth run closed L-α, closed L-W4 up to one scripted residual, and closed about two thirds of L-α3Z with M = 0.
- What remains is L-α3Z's zero-weight-rich corners and the three small M = 1 leaves.
- **[CONJECTURE]** BU, BW and CB come out empty, and no 12-stage method with c_12 = 1 exists. The evidence is the uniform mechanism and the overdetermination counts, not a proof. I make no conjecture for c_12 ≠ 1.

## 4. Computations to run

**Script CD (session 79).**

*Purpose.*
- Part A certifies Proposition 79.1: Res(D(t), D(2t − 1)) ≠ 0, the uniqueness of the right-Radau quartic, and the numerical margins.
- Part B carries out Proposition 79.2. It builds the 3×3 determinant in u, lists its real roots, solves for N + n_4 and N·n_4, and prints every real six-node set 0, u, 2u, N, n_4, 1 with its weights and its degree-8 residual. It also prints AX's two roots for comparison.

*Confirms.* ALL PASS.

*Refutes.*
- A FAIL in A1 reopens 79.1.
- A FAIL in B1 (determinant identically zero) means the node sets are not finite, and 79.2's count is wrong.
- The node list itself is information for session 80, not a verdict.
- A line "INSPECT" marks a root where the 2×2 minor vanishes and must be treated by hand.

*Expected time.* A few seconds.

```python
import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve, sqrt as msqrt

mp.dps = 40
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# ---------- A: Proposition 79.1 ----------
res = sp.resultant(D, sp.expand(D.subs(t, 2*t - 1)), t)
print("Res(D(t), D(2t-1)) =", res, flush=True)
out("A1 Res(D(t), D(2t-1)) != 0 (no root xi of D with 2 xi - 1 a root)", res != 0)
a = sp.symbols('a0:4')
p = t**4 + a[3]*t**3 + a[2]*t**2 + a[1]*t + a[0]
eqs = [sp.integrate(sp.expand((t - 1)*p*t**k), (t, 0, 1)) for k in range(4)]
sol = sp.solve(eqs, list(a), dict=True)
out("A2 the monic quartic p with (t-1)p orthogonal to P_3 is unique and equals D(1-t)",
    len(sol) == 1 and sp.expand(p.subs(sol[0]) - D.subs(t, 1 - t)) == 0)
xis = [r.evalf(30) for r in sp.real_roots(sp.Poly(126*D, t))]
out("A3 D has four real roots", len(xis) == 4)
vals = []
for xi in xis:
    v = D.subs(t, 2*xi - 1).evalf(20)
    vals.append(v)
    print("  xi =", xi, "  2xi-1 =", (2*xi - 1).evalf(12), "  D(2xi-1) =", v, flush=True)
out("A4 |D(2 xi - 1)| > 1e-4 at every root xi", all(abs(v) > 1e-4 for v in vals))

# ---------- B: Proposition 79.2, node sets of (Xak4) with b_1 != 0 ----------
g = t*(t - 1)*(t - u)*(t - 2*u)
m = [sp.expand(sp.integrate(sp.expand(g*t**j), (t, 0, 1))) for j in range(5)]
H = sp.Matrix([[m[2], m[1], m[0]], [m[3], m[2], m[1]], [m[4], m[3], m[2]]])
detH = sp.factor(sp.expand(H.det()))
print("determinant in u:", detH, flush=True)
num = sp.expand(sp.numer(sp.together(detH)))
nonzero = (num != 0)
out("B1 the determinant is not identically zero", nonzero)
sets = 0
resid_ok = True
if nonzero:
    pol = sp.Poly(num, u)
    print("  degree in u:", pol.degree(), flush=True)
    sq = sp.Poly(sp.sqf_part(num), u)
    roots = [r.evalf(40) for r in sp.real_roots(sq)]
    print("  real roots u:", [sp.N(r, 15) for r in roots], flush=True)
    print("  for comparison, AX (session 46): 0.298178850128, 0.809039266804",
          flush=True)
    for u0s in roots:
        u0 = mpf(str(u0s))
        if abs(u0) < mpf(10)**(-30):
            print("  u = 0: excluded (c_3 = 0)", flush=True)
            continue
        mm = [mpf(str(sp.N(mj.subs(u, u0s), 40))) for mj in m]
        d2 = mm[0]*mm[2] - mm[1]**2
        if abs(d2) < mpf(10)**(-25):
            print("  u =", mp.nstr(u0, 15),
                  ": 2x2 minor vanishes, e1, e2 not unique: INSPECT", flush=True)
            resid_ok = False
            continue
        e1 = (mm[0]*mm[3] - mm[1]*mm[2])/d2
        e2 = (mm[1]*mm[3] - mm[2]**2)/d2
        r3 = mm[4] - e1*mm[3] + e2*mm[2]
        disc = e1**2 - 4*e2
        print("  u =", mp.nstr(u0, 15), " e1 =", mp.nstr(e1, 15), " e2 =",
              mp.nstr(e2, 15), " third equation:", mp.nstr(r3, 3),
              " disc =", mp.nstr(disc, 6), flush=True)
        if abs(r3) > mpf(10)**(-25):
            resid_ok = False
        if disc < 0:
            print("    N, n_4 complex: not admissible", flush=True)
            continue
        N1 = (e1 + msqrt(disc))/2
        N2 = (e1 - msqrt(disc))/2
        nodes = [mpf(0), u0, 2*u0, N1, N2, mpf(1)]
        dmin = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
        if dmin < mpf(10)**(-20):
            print("    two nodes coincide: not admissible; nodes:",
                  [mp.nstr(nn, 12) for nn in nodes], flush=True)
            continue
        V = matrix(6, 6)
        rhs = matrix(6, 1)
        for k in range(6):
            rhs[k] = mpf(1)/(k + 1)
            for i in range(6):
                V[k, i] = nodes[i]**k
        w = lu_solve(V, rhs)
        rmax = max(abs(sum(w[i]*nodes[i]**k for i in range(6)) - mpf(1)/(k + 1))
                   for k in range(6, 9))
        if rmax > mpf(10)**(-25):
            resid_ok = False
        sets += 1
        print("    NODE SET", sets, ": nodes 0, u, 2u, N, n_4, 1 =",
              [mp.nstr(nn, 15) for nn in nodes], flush=True)
        print("      weights =", [mp.nstr(w[i], 12) for i in range(6)],
              "; degree 6..8 residual:", mp.nstr(rmax, 3), flush=True)
        print("      (either of the last two interior nodes may be c_6)",
              flush=True)
    out("B2 every listed root satisfies the third equation and every node set "
        "is exact to degree 8", resid_ok)
print("number of real admissible node sets for (Xak4), b_1 != 0:", sets, flush=True)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 80, 2026-12-11 17:27, 11 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to CD were not given to me, so (X5-0) (BU), Z′ = {2,4,6} (BW) and 77A's two node systems (CB) still wait for their scripts.

- **R.** Session 79 (79.1, 79.2, 79.3) is re-derived and stands.
- **E, leaf L-α3Z, residual (Xaκ4) with b_1 ≠ 0** (M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a), κ ≠ 0, μ = b∘q on four nodes, e at node 0). It is reduced by hand proof to a closed, weight-free node test (Theorem 80A): three unknown nodes against four equations. Script CE decides it; I do not know its outcome.
  - **Lemma 80.1:** D(2u) ≠ 0 is forced by rows 4 and 5. The commutator defect X(v) vanishes, so (E_0), (E2), (E_1) hold in every row ≥ 6, with ν = 2u⁴/(15D(2u)).
  - **Theorem 80A:** q_e ≠ 0 and e ∈ {8, 9, 10}. Stage 7 has exactly two possible places:
    - (I) at the node N of stage 6, with a_76 ≠ 0. Then 8u⁴D(N) = D(2u)N²(3N² − 15uN + 20u²), the equation of 38C.
    - (II) at the fourth pair node n_4, with a_76 = 0 and x·q_7 = P(n_4). Then one quintic Θ vanishes at 0, u, 2u, N, n_4, which is one equation on (u, N, n_4).
    - In both cases the six nodes 0, u, 2u, N, n_4, 1 must also carry a degree-8 rule (79.2: three equations).
  - **Proposition 80.2** (columns, for use if a node set survives): κq_11 = c_11(1 − c_11)²/2; all six rule weights are nonzero; the partner of stage 11 has a weighted stage at another node strictly between them.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof (distinct nodes: any c_12) | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation, except (X5-0): closed test, BU pending | 43–52, 55–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty: proof, except Z′ = {2,4,6}: 2 unknowns, 4 equations, BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, \|Z′\| = 2, T = {2}, case (b) | empty: proof | 73.1–75A |
| same, case (a), μ on two nodes | empty: proof | 78A, 78B |
| same, case (a), κ = 0 | empty: proof, except two node systems, CB pending | 76A, 77A |
| same, case (a), κ ≠ 0, μ on 4 nodes (Xaκ4) | b_1 = 0 empty (79.1; CD). **b_1 ≠ 0: closed node test, 3 unknowns, 4 equations, CE pending** | 78C, 79.1–79.3, 80.1, 80A |
| same, case (a), κ ≠ 0, μ on 7 nodes | open: framed | 49C, 78A |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty: proof + exact computation | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 79.1, 79.2, 79.3.
- **[PROOF, given 78C, 49A, 31A, 8E]** Lemma 80.1.
- **[PROOF, given 78C, 80.1]** Theorem 80A (the reduction). The decision **[NEEDS COMPUTATION]**, Script CE.
- **[PROOF, given 78C, 79.3, BL]** Proposition 80.2.
- **[CONJECTURE]** No node set passes; (Xaκ4) is empty. The only evidence is the count (overdetermined by one).

**Resting on.** Cited and not visible to me: 13A, 27A, 31A (dim D_5 = 5 for m = 1), 49A (dim N_5 = 2), 8E, 76.1, 78A, 78C, Fang's Lemma 6. I re-proved the part of 76.1 used here ("at most two stages per node off Z′, with different q") in 3.1.

**Agenda.**
- R: settled through session 79.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 79's 3.2 to 3.6 stand with two changes: (Xaκ4) with b_1 ≠ 0 moves from "framed with a finite node list" to "reduced to a deciding script", and CE joins the pending scripts (BU, BW, CB, CD, CE).

**Where session 81 should start.**
1. Reissue the final table. If the outputs of BU, BW, CB, CD, CE are given, enter them.
2. If CE reports a survivor, use the columns from 80.2. In case (I), row 8 fixes c_8 as the fifth root of Θ_I, exactly as in 54A(i). In case (II), row 8 is the first row with a non-empty left side.
3. If time remains, treat κ ≠ 0 with μ on seven nodes. Lemma 80.1 holds there verbatim (it uses only stages 2 to 6), so (E_0), (E2), (E_1) are available and row 7 gives "a_76 = 0 or c_7 = c_6".

```json
{"session": 80, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0, mu = b*q on four nodes (residual (Xak4), e at node 0), with b_1 != 0: reduced by hand proof to a closed weight-free node test, three unknown nodes against four equations (Theorem 80A; Script CE decides, outcome unknown). Lemma 80.1: rows 4, 5 force D(2u) != 0 (G_1(2u) = -4u^5/15), the commutator defect X(pi(c) - pi(x)e_2) vanishes, so the row equations (E_0), (E2), (E_1) hold with nu = 2u^4/(15 D(2u)). Hence q_e != 0, e is 8, 9 or 10, and stage 7 is either (I) at the node N of stage 6 with a_76 != 0, which forces 38C's equation 8u^4 D(N) = D(2u) N^2 (3N^2 - 15uN + 20u^2), or (II) at the fourth pair node n_4 with a_76 = 0 and x q_7 = P(n_4), which forces one quintic to vanish at 0, u, 2u, N, n_4 (a collinearity of three explicit points); in both cases the nodes 0, u, 2u, N, n_4, 1 must carry a degree-8 rule (three more equations). Columns (Proposition 80.2): kappa q_11 = c_11 (1-c_11)^2/2, all six rule weights nonzero, the partner of stage 11 is separated from it by a weighted stage at another node. Session 79 (79.1, 79.2, 79.3) refereed, stands. Open for c_12 = 1: (X5-0) (BU), Z' = {2,4,6} (BW), 77A's node systems (CB), (Xak4) with b_1 != 0 (CE), kappa != 0 with mu on seven nodes, Z' = T, Z = {1,2}, |Z'| = 4..6, the M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 79", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (BU pending); L-alpha3Z, M = 0: |Z'| = 3 empty except {2,4,6} (BW pending); |Z'| = 2, T = {2}: case (b) empty, case (a) empty for mu on two nodes, for kappa = 0 except two node systems (CB pending), (Xak4) empty for b_1 = 0 (CD) and reduced to a closed node test for b_1 != 0 (80A, CE pending); open: kappa != 0 with mu on seven nodes, Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "session 79's synthesis stands with the two changes named in this STATE; final table in session 81", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "G: final table with script outcomes if given; then E: kappa != 0 with mu on seven nodes, starting from Lemma 80.1",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 79.1 [CHECKED].**
- With b_1 = 0 the weighted node values are the four pair nodes and 1. Four values cannot carry a degree-8 rule, so no pair node equals 1.
- The node polynomial (t − 1)p(t) is orthogonal to P_3. The Gram matrix of the weight 1 − t is positive definite, so p is unique, and p(t) = D(1 − t) by reflection of "tD(t) ⊥ P_3".
- Stages 3 and 4 are weighted at u and 2u, so ξ = 1 − u and 2ξ − 1 are roots of D.
- I recomputed 2ξ − 1 at BL's four roots: −0.72048, −0.16718, 0.446314, 0.885792. D(−s) has positive coefficients, and the last two values are 0.0299 and 0.0571 away from the nearest roots.

**Proposition 79.2 [CHECKED].**
- Six distinct nodes give a degree-8 rule exactly when ω ⊥ P_2.
- With ω = g·(t² − e_1t + e_2), the conditions are m_{k+2} − e_1m_{k+1} + e_2m_k = 0 for k = 0, 1, 2.
- Cramer's rule on the first two gives e_1 = (m_0m_3 − m_1m_2)/(m_0m_2 − m_1²) and e_2 = (m_1m_3 − m_2²)/(m_0m_2 − m_1²), as in Script CD.
- The index pattern of the 3×3 determinant in CD is correct.

**Lemma 79.3 [CHECKED], with one sharpening.**
- Taking φ = t − 1 (w_φ = 1) in column 11 gives κq_11/c_11 = (1 − c_11)²/2.
- This agrees with the direct value Δ_2(11) = b_11(1 − c_11)²/2 from D(1), which is BM's identity.
- So q_11 is explicit, and w_φ(c_11) = −2I_{c_11}(φ)/(1 − c_11)².

No error found.

## 3. Work

### 3.1 Setting and standing facts

The setting is (Xaκ4) with b_1 ≠ 0 (78C, 79.2).
- x = c_2, u = c_3, c_4 = c_5 = 2u, N = c_6 ∉ {0, u, 2u}.
- q = Ae_2 and Y = x·q, with Y_3 = u²/2, Y_4 = −2u², Y_6 = P(N), where P(t) = −t²(t − 2u)/(2u).
- D_3 = span(e_2, q) and D_4 = span(e_2, q, cq).
- Z′ = {2, e} with c_e = 0.
- The eight weighted stages of 3..11 form four pairs at the distinct nodes u, 2u, N, n_4, none of them 0 or 1.
- Δ_2 = d(e_e − e_1) + κμ/c with d ≠ 0, and 𝒩 = P_2(c)∘Δ_2.
- Notation: π(t) = t(t − u)(t − 2u), G_m(t) = ∫_0^t s^mπ(s) ds.

**Fact 1 [PROOF]** (the part of 76.1 used here). Two weighted stages i, j ≤ 11 at one node have q_i ≠ q_j.
- Otherwise e_i − e_j kills P_4(c) + D_4 = E_4 and vanishes at stage 12, so it lies in 𝒩.
- Then e_i − e_j = w(c)Δ_2 with w ∈ P_2 vanishing at the three other pair nodes and at 0, so w = 0.
- The same argument excludes three weighted stages at one node.

**Fact 2 [PROOF].** q_e ≠ 0.
- Otherwise e_e − e_1 kills E_4 and lies in 𝒩.
- Then e_e − e_1 = w(c)Δ_2 with w vanishing at the four pair nodes, so w = 0.

**Fact 3 [PROOF].** μ kills P_5(c) and sits on four node values, so b_iq_i + b_jq_j = 0 in each pair, and Δ_2 takes opposite values on the two stages of each pair.

### 3.2 Lemma 80.1 (level 5 on the rows)

**Statement [PROOF, given 31A, 49A, 8E].**
- (a) D_5 = span(e_2, q·P_2(c), cD(c)), of dimension 5.
- (b) D(2u) ≠ 0.
- (c) For v = π(c) − π(x)e_2, the commutator defect X(v) = A(Av + c∘v) − c∘Av vanishes.
- (d) For every row i ≠ 2, with sums over columns j ≥ 6 and ζ_i = (u/2)(c_i − 2u)(Y_i − P(c_i)):
  - (E_0) Σ a_ijπ(c_j) = ζ_i;
  - (E2) Σ a_ij(ζ_j + (c_j − c_i)π(c_j)) = 0;
  - (E_1) Σ a_ijc_jπ(c_j) = G_1(c_i) + (c_i − 2u)λ(c_i)Y_i + ν·c_iD(c_i), with λ linear and ν = 2u⁴/(15D(2u)).

**Proof.**

*(a).*
- dim D_5 = 5 (31A) and dim N_5 = 2 (49A), so dim E_5 = 10. By 8E, π_5 = 1: some p(c) with deg p ≤ 5 is a defect.
- Then p(0) = 0 and ∫p·t^k = 0 for k ≤ 3, so p ∝ tD(t).
- The vectors e_2, q, cq, c²q are independent, because q ≠ 0 at four node values.
- cD(c) is independent of them at stage 12, where q_12 = 0 and D(1) ≠ 0.

*(E_0).*
- Stages 3 and 4 give Ac² − c³/3 = x(x − 2u/3)q and Ac³ − c⁴/4 = (x³ − u²x + uxc/2)q off stage 2. I recomputed both, with a_43 = 4u.
- π(c) vanishes at stages 1, 3, 4, 5 and equals π(x) at stage 2. So Σ_{j≥6}a_ijπ(c_j) = G_0(c_i) + (u/2)(c_i − 2u)Y_i.
- G_0 = t²(t − 2u)²/4 = −(u/2)(t − 2u)P(t).

*(E_1) and (b).*
- A(cπ(c)) − G_1(c) ∈ D_5. Column 2 contributes xπ(x)q.
- So Σ_{j≥6}a_ijc_jπ(c_j) = G_1(c_i) + w_1(c_i)q_i + νc_iD(c_i) off stage 2, with w_1 ∈ P_2.
- Rows 4 and 5 have empty left sides and q_4 ≠ q_5. So w_1(2u) = 0 and G_1(2u) + 2uνD(2u) = 0.
- G_1(2u) = u⁵(32/5 − 12 + 16/3) = −4u⁵/15 ≠ 0. Hence D(2u) ≠ 0 and ν = 2u⁴/(15D(2u)).
- Write w_1 = x(t − 2u)λ(t).

*(c).*
- v ∈ E_3 vanishes on stages 1 to 5, so X(v) ∈ D_5 vanishes on stages 1 to 6 (Lemma 63.1; I re-derived its three properties).
- Write X(v) = γe_2 + w(c)q + αcD(c).
- Stages 4 and 5 give w(2u) = 0 and αD(2u) = 0, so α = 0 by (b).
- Stages 3 and 6 give w(u) = w(N) = 0, so w = 0. Stage 2 gives γ = 0.

*(E2).* Av = ζ by (E_0), so X(v) = 0 is A(ζ + c∘v) = c∘ζ. ∎

The lemma uses only stages 2 to 6, q_4 ≠ q_5, q_3q_6 ≠ 0, N ∉ {0, u, 2u} and q_12 = 0. It therefore also holds in the open sub-leaf "κ ≠ 0, μ on seven nodes".

### 3.3 Theorem 80A (stage 7 and the node test)

**Statement [PROOF, given 78C, 80.1; the decision NEEDS COMPUTATION].** In (Xaκ4) with b_1 ≠ 0:
- (a) e ∈ {8, 9, 10}.
- (b) Exactly one of the following holds.
  - **(I)** c_7 = N and a_76 ≠ 0. Then
    **8u⁴D(N) = D(2u)·N²(3N² − 15uN + 20u²).**
  - **(II)** c_7 = n_4, a_76 = 0 and Y_7 = P(n_4). Then the quintic Θ(t) = G_1(t) + (t − 2u)λ(t)P(t) + νtD(t) vanishes at 0, u, 2u, N, n_4. Equivalently, with R(t) = 2u[G_1(t) + νtD(t)]/(t²(t − 2u)²), the three points (u, R(u)), (N, R(N)), (n_4, R(n_4)) are collinear.
- (c) In both cases (u, N, n_4) also satisfies the three quadrature equations of 79.2. So there are three unknowns and four equations.

**Proof.**

*Row 7 of (E2).* The only column is 6 and ζ_6 = 0, so a_76(N − c_7)π(N) = 0 with π(N) ≠ 0. Hence a_76 = 0 or c_7 = N.

*(a).* If e = 7 then c_7 = 0 ≠ N, so a_76 = 0. Row 7 of (E_0) gives 0 = ζ_7 = −u²Y_7, so q_e = 0, against Fact 2.

*(b), the alternative.* Stage 7 is weighted, at a pair node.
- If a_76 = 0, (E_0) gives (c_7 − 2u)(Y_7 − P(c_7)) = 0.
  - c_7 = 2u would be a third weighted stage at 2u (Fact 1).
  - c_7 = u gives Y_7 = u²/2 = Y_3 (Fact 1).
  - c_7 = N gives Y_7 = Y_6 (Fact 1).
  - So c_7 = n_4 and Y_7 = P(n_4).
- If c_7 = N, then a_76 ≠ 0 by the same line.

*(I).*
- Rows 6 and 7 of (E_1) differ by a_76Nπ(N) = x(N − 2u)λ(N)(q_7 − q_6).
- N times row 7 of (E_0) is a_76Nπ(N) = (ux/2)N(N − 2u)(q_7 − q_6).
- Since q_7 ≠ q_6, λ(N) = uN/2.
- Row 6 of (E_1) is then G_1(N) − N³(N − 2u)²/4 + νND(N) = 0.
- G_1(N) − N³(N − 2u)²/4 = −(N³/60)(3N² − 15uN + 20u²). Inserting ν gives the stated equation.

*(II).*
- Rows 3, 6, 7 of (E_1) have zero left sides: row 7 because a_76 = 0.
- Their stages have Y = P(c). So Θ(u) = Θ(N) = Θ(n_4) = 0.
- Θ(2u) = 0 by the choice of ν, and Θ(0) = 0.
- P ≠ 0 at u, N, n_4, so the three equations read λ(t) = R(t) at three distinct points, and λ is linear. ∎

**Remarks.**
- In (II), Θ = θ·ω(t)/(t − 1), with ω the node polynomial of the rule.
- In (I), the equation is the one stages 6 and 7 produced in (X1-67). There it met K_3(y, 2u) = 0; here it meets the six-node rule.
- N is the node of stage 6. Either interior node of a set from Script CD may play that role, so test (I) is applied to both.

**Count (a count, not a proof).** 79.2 leaves finitely many node sets. Each must pass one of three scalar tests: (I) with N, (I) with n_4, or (II).

### 3.4 Proposition 80.2 (columns at the top)

**Statement [PROOF, given 79.3, Fact 3, BL].** In (Xaκ4) with b_1 ≠ 0, write y_1 = c_11, W_1 = 1 − y_1, and let p_1 be the partner of stage 11.
- (i) κq_11 = y_1W_1²/2, and w_φ(y_1) = −2I_{y_1}(φ)/W_1² on 𝒬.
- (ii) The six rule weights β at 0, u, 2u, N, n_4, 1 are nonzero.
- (iii) For φ ∈ 𝒬: Σ_{p_1<t≤11} b_ta_{t,p_1}φ(c_t) = β_{y_1}I_{y_1}(φ). Hence a weighted stage at a node other than y_1 lies strictly between p_1 and 11. In particular p_1 ≤ 9, and (p_1, e) ≠ (9, 10).

**Proof.**
- (i) is section 2.
- (ii) A zero weight at a pair node gives a five-node degree-8 rule containing 0 and 1 (BL: none). At 0 and 1 the weights are b_1 and b_12.
- (iii) Column p_1 reads Σ b_ta_{t,p_1}φ(c_t) − b_{p_1}I_{y_1}(φ) = w_φ(y_1)Δ_2(p_1) = −w_φ(y_1)Δ_2(11) = b_11I_{y_1}(φ).
  - If only stage 11 contributed, I_{y_1} would be a multiple of δ_{y_1}.
  - But φ = (t − 1)(t − y_1) has φ(y_1) = 0 and I_{y_1}(φ) = −W_1³/6 ≠ 0. ∎

**For the continuation [SKETCH].** With one further node n between p_1 and 11, (iii) forces 1 − n = W_1/2, or a_{11,p_1} = 0 with a second condition. This comes from ∫_y^1(t − 1)(t − n_1)(t − n_2) = −(W²/12)(6V_1V_2 − 4(V_1 + V_2)W + 3W²), which is BM's integral.

### 3.5 Changes to the synthesis of session 79

- **3.3 there:** (Xaκ4) with b_1 ≠ 0 moves to "reduced to a deciding script": unknowns u, N, n_4; equations: three quadrature equations and one of the tests (I), (II). Script CE.
- **3.4 there, item 1:** five script outcomes are needed instead of four: BU, BW, CB, CD part A, and CE (no node set passes).
- **3.6 there:** CE joins the pending scripts. If it reports a survivor, that node set is a candidate structure in L-α3Z and the columns of 3.4 are the next test.
- Everything else in session 79's 3.2 to 3.6 stands.

## 4. Computations to run

**Script CE (session 80).**

*Purpose.*
- Part A checks the algebra of Lemma 80.1, Theorem 80A and Proposition 80.2.
- Part B decides Theorem 80A. It rebuilds the node sets of 79.2 from scratch. On every real admissible set it evaluates, at 50 digits, test (I) for both interior nodes and test (II). It also prints an exact gcd certificate for test (I).

*Confirms.* ALL PASS: the algebra holds and no node set passes any test, so (Xaκ4) with b_1 ≠ 0 is empty (given 78C, 80.1, 80A).

*Refutes.*
- A FAIL in part A reopens the named statement.
- A line "SURVIVOR" in part B (and FAIL B3) names a node set and a case that pass the row test. This is a candidate to be continued with the columns, not an error.
- A line "INSPECT" marks a degenerate root that must be treated by hand.

*Expected time.* Under one minute.

```python
import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve, sqrt as msqrt

mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s, x, Y, W, V1, V2, v = sp.symbols('t u s x Y W V1 V2 v')
R = sp.Rational
def Dq(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def pi_(z): return z*(z - u)*(z - 2*u)
def P(z): return -z**2*(z - 2*u)/(2*u)
G0 = sp.integrate(sp.expand(pi_(t)), (t, 0, s))
G1 = sp.integrate(sp.expand(t*pi_(t)), (t, 0, s))

# ---------- A: algebra of 80.1, 80A, 80.2 ----------
q3, q4, a43 = u**2/(2*x), -2*u**2/x, 4*u
k2 = x*(x - 2*u/3)
def xi(z): return x**3 - u**2*x + u*x*z/2
chk = [q3*x - u**2/2, q4*x + a43*u - 2*u**2,
       q3*x**2 - u**3/3 - k2*q3, q4*x**2 + a43*u**2 - (2*u)**3/3 - k2*q4,
       q3*x**3 - u**4/4 - xi(u)*q3, q4*x**3 + a43*u**3 - (2*u)**4/4 - xi(2*u)*q4]
out("A1 rows 3,4: A c^2 - c^3/3 = x(x-2u/3) q, A c^3 - c^4/4 = (x^3-u^2 x+uxc/2) q",
    all(sp.simplify(e) == 0 for e in chk))
lhs = G0 + (xi(s) - 3*u*k2 - pi_(x))*Y/x
rhs = (u/2)*(s - 2*u)*(Y - P(s))
out("A2 (E_0): sum_{j>=6} a_ij pi(c_j) = (u/2)(c-2u)(Y-P(c))", sp.simplify(lhs - rhs) == 0)
out("A3 G_1(2u) = -4u^5/15 and P(u) = u^2/2",
    sp.simplify(G1.subs(s, 2*u) + 4*u**5/15) == 0 and sp.simplify(P(u) - u**2/2) == 0)
nu = 2*u**4/(15*Dq(2*u))
FI = 8*u**4*Dq(s) - Dq(2*u)*s**2*(3*s**2 - 15*u*s + 20*u**2)
caseI = G1 + (u/2)*s*(s - 2*u)*P(s) + nu*s*Dq(s)
out("A4 case (I): row 6 of (E_1) with lambda(N) = uN/2 equals N*F_I/(60 D(2u))",
    sp.simplify(caseI - s*FI/(60*Dq(2*u))) == 0)
Theta0 = sp.simplify((G1 + nu*s*Dq(s)).subs(s, 2*u))
out("A5 Theta(2u) = 0 by the choice of nu", Theta0 == 0)
I2 = sp.integrate(sp.expand(-v*(W - v)), (v, 0, W))
I3 = sp.integrate(sp.expand(-v*(V1 - v)*(V2 - v)), (v, 0, W))
out("A6 I_y((t-1)(t-y)) = -W^3/6; I_y((t-1)(t-n1)(t-n2)) = -(W^2/12)(6V1V2-4(V1+V2)W+3W^2)",
    sp.simplify(I2 + W**3/6) == 0 and
    sp.simplify(I3 + W**2*(6*V1*V2 - 4*(V1 + V2)*W + 3*W**2)/12) == 0)

# ---------- B: node sets (79.2) and the tests of Theorem 80A ----------
g = t*(t - 1)*(t - u)*(t - 2*u)
m = [sp.expand(sp.integrate(sp.expand(g*t**j), (t, 0, 1))) for j in range(5)]
H = sp.Matrix([[m[2], m[1], m[0]], [m[3], m[2], m[1]], [m[4], m[3], m[2]]])
num = sp.expand(sp.numer(sp.together(sp.expand(H.det()))))
out("B1 the quadrature determinant in u is not identically zero", num != 0)
print("determinant:", sp.factor(num), flush=True)
d2 = sp.expand(m[0]*m[2] - m[1]**2)
q2 = sp.expand(d2*s**2 - (m[0]*m[3] - m[1]*m[2])*s + (m[1]*m[3] - m[2]**2))
resI = sp.resultant(sp.expand(FI), q2, s)
gI = sp.gcd(sp.Poly(resI, u), sp.Poly(num, u))
print("exact: gcd(Res_s(F_I, node quadratic), determinant) =", sp.factor(gI.as_expr()),
      " (roots of this gcd are the only possible case-(I) survivors)", flush=True)

def Dn(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
def G1n(z, a): return z**5/5 - 3*a*z**4/4 + 2*a**2*z**3/3
def TI(a, Nn): return 8*a**4*Dn(Nn) - Dn(2*a)*Nn**2*(3*Nn**2 - 15*a*Nn + 20*a**2)
def Rf(z, a):
    nun = 2*a**4/(15*Dn(2*a))
    return 2*a*(G1n(z, a) + nun*z*Dn(z))/(z**2*(z - 2*a)**2)
def TII(a, n1, n2):
    return (n1 - a)*(Rf(n2, a) - Rf(a, a)) - (n2 - a)*(Rf(n1, a) - Rf(a, a))

tol = mpf(10)**(-25)
sets, survivors, clean = 0, 0, True
if num != 0:
    roots = sp.real_roots(sp.Poly(sp.sqf_part(num), u))
    print("real roots u:", [sp.N(r, 15) for r in roots], flush=True)
    for r in roots:
        u0 = mpf(str(sp.N(r, 60)))
        if abs(u0) < tol or abs(2*u0 - 1) < tol or abs(u0 - 1) < tol:
            print("  u =", mp.nstr(u0, 12), ": u, 2u collide with 0 or 1, excluded", flush=True)
            continue
        mm = [mpf(str(sp.N(mj.subs(u, r), 60))) for mj in m]
        dd = mm[0]*mm[2] - mm[1]**2
        if abs(dd) < tol:
            print("  u =", mp.nstr(u0, 15), ": 2x2 minor vanishes: INSPECT", flush=True)
            clean = False
            continue
        e1 = (mm[0]*mm[3] - mm[1]*mm[2])/dd
        e2 = (mm[1]*mm[3] - mm[2]**2)/dd
        disc = e1**2 - 4*e2
        if disc < 0:
            print("  u =", mp.nstr(u0, 15), ": N, n_4 complex, not admissible", flush=True)
            continue
        n1, n2 = (e1 + msqrt(disc))/2, (e1 - msqrt(disc))/2
        nodes = [mpf(0), u0, 2*u0, n1, n2, mpf(1)]
        if min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) < tol:
            print("  u =", mp.nstr(u0, 15), ": two nodes coincide, not admissible:",
                  [mp.nstr(z, 12) for z in nodes], flush=True)
            continue
        V = matrix(6, 6); rhsv = matrix(6, 1)
        for k in range(6):
            rhsv[k] = mpf(1)/(k + 1)
            for i in range(6):
                V[k, i] = nodes[i]**k
        w = lu_solve(V, rhsv)
        rmax = max(abs(sum(w[i]*nodes[i]**k for i in range(6)) - mpf(1)/(k + 1))
                   for k in range(6, 9))
        sets += 1
        print("  NODE SET", sets, ": 0, u, 2u, n1, n2, 1 =", [mp.nstr(z, 15) for z in nodes],
              flush=True)
        print("    weights:", [mp.nstr(w[i], 10) for i in range(6)], " degree-8 residual:",
              mp.nstr(rmax, 3), " D(2u) =", mp.nstr(Dn(2*u0), 10), flush=True)
        if rmax > tol or abs(Dn(2*u0)) < tol or min(abs(w[i]) for i in range(6)) < tol:
            print("    rule residual, D(2u) or a weight is zero: INSPECT", flush=True)
            clean = False
        tests = [("(I) with N = n1", TI(u0, n1)), ("(I) with N = n2", TI(u0, n2)),
                 ("(II)", TII(u0, n1, n2))]
        for name, val in tests:
            hit = abs(val) < tol
            print("    test", name, "=", mp.nstr(val, 12), " SURVIVOR" if hit else "", flush=True)
            if hit:
                survivors += 1
out("B2 no degenerate root or node set needs inspection", clean)
print("admissible real node sets:", sets, "; surviving (set, case) combinations:", survivors,
      flush=True)
out("B3 no node set passes test (I) or test (II): (Xak4) with b_1 != 0 is empty", survivors == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 81, 2026-12-11 17:33, 6 min -->

## 1. STATE

**Headline.** Nothing was run. Appendix 4 covers the scripts of sessions 1 to 62 only; the outputs of Scripts BN to CE (sessions 63 to 80) were not given to me, so the five deciding scripts BU, BW, CB, CD, CE are still pending. I could see only session 80's reply in full; the synthesis below is compiled from the verdict lines of sessions 63 to 79 and session 80's table.

- **R.** Session 80 (Lemma 80.1, Theorem 80A, Proposition 80.2, the formulas of Script CE) is re-derived and stands.
- **G.** The final synthesis is in 3.2 to 3.6, self-contained.
- **E, leaf L-α3Z, sub-leaf (Xaκ7)** (M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a), κ ≠ 0, μ = b∘q on at least seven node values). New Proposition 81.1 frames it by hand proof; it is not closed.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (Theorem D's row and L-α) | empty: proof (distinct nodes: any c_12) | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation, except (X5-0) (b_1 = 0, z = 6, five τ-nodes, c_11 = 0): closed test, BU pending | 43–52, 55–70; AY, AZ, BD, BI, BM |
| L-α3Z, M = 0, \|Z′\| = 3 | empty: proof, except Z′ = {2,4,6}: 2 unknowns, 4 equations, BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A |
| same, case (a), μ on two nodes | empty: proof | 78A, 78B |
| same, case (a), κ = 0 | empty: proof, except two node systems (2 unknowns, 5 equations each), CB pending | 76A, 77A |
| same, case (a), κ ≠ 0, μ on 4 nodes (Xaκ4) | b_1 = 0 empty (79.1; CD pending for its resultant). b_1 ≠ 0: 3 unknowns, 4 equations, CE pending | 78C, 79.1–80A |
| same, case (a), κ ≠ 0, μ on ≥ 7 nodes (Xaκ7) | **open: rows 6 to 8 rigid, b-side form of q (81.1)** | 80.1, 81.1 |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty: proof + exact computation | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4 (69A); z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 80.1 (a)–(d), 80A (a)–(c), 80.2 (i)–(iii), and the Cramer and collinearity formulas in Script CE. No error. One harmless slip: v = π(c) − π(x)e_2 lies in E_2, not only E_3.
- **[PROOF, given 80.1, 13A, the (α3) data and the definition of the sub-leaf]** Proposition 81.1, in (Xaκ7):
  - (a) e ≠ 5; if e = 4 then q_5 = 0. Apart from the twin {4, 5}, the weighted stages of 3..11 have pairwise distinct nodes, different from 2u and γ = c_e, with q ≠ 0.
  - (b) a_76 = 0, x·q_7 = P(c_7), and 0, u, 2u, c_6, c_7 are five distinct numbers.
  - (c) The quintic Θ of 80A(II) has exactly these five roots. So (u, c_6, c_7) satisfies the collinearity equation of 80A(II): one equation on three nodes.
  - (d) Row 8: (c_8 − 2u)(u·c_8/2 − λ(c_8))·ρ_8 = Θ(c_8), with ρ = Y − P(c). So off the roots of Θ, Y_8 is an explicit function of c_8, ρ_8 ≠ 0, and a_86, a_87 are explicit and nonzero.
  - (e) b-side: q_5e_4 − q_4e_5 = b∘U(c) + v(c)∘Δ_2 + εe_1 with v(γ) = 0, U(1) = 0 and v = (t − γ)v_1, v_1 ≠ 0. On every weighted stage of 3..11 other than 4, 5: U(c_i) + κ·v_1(c_i)·q_i = 0. So q is a quartic over a linear function of the node.
- **[CONJECTURE]** BU, BW, CB, CD, CE come out "empty". The evidence is the counts (each system is overdetermined) and, for BU, the note in 3.3.

**Resting on.** Cited and not visible to me: 13A, 27A, 31A, 49A, 8E, 76.1, 78A, 78C, Fang's Lemma 6, and all STATEs of sessions 63 to 79.

**Agenda.**
- R: settled through session 80.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: final text in 3.2 to 3.6.

**Where a further session should start.**
1. Enter the outputs of BN to CF. A "SURVIVOR" in BU, BW, CB or CE is a candidate structure; continue it with the columns (80.2 for CE).
2. (Xaκ7) from 81.1: combine (e) with the rows. xU + κv_1P vanishes at the nodes of the weighted stages among 3, 6, 7, and (d) gives its value at c_8. This is the L-α analysis (sessions 34 to 36) with the root of ℓ pinned at γ.
3. Then Z′ = T = {2, t}, and Z = {1, 2} by re-reading 34A–42A, 54, 63A for uses of b_1 ≠ 0.

```json
{"session": 81, "item": "R+G+E",
 "verdict": "Final synthesis G reissued in full (master table, open leaves with reduced systems and counts, what non-existence for c_12 = 1 still needs, what c_12 != 1 needs, ledger, pending scripts BN-CF). Session 80 (80.1, 80A, 80.2, formulas of Script CE) refereed, stands. New in leaf L-alpha3Z, sub-leaf M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0, mu = b*q on at least seven nodes (Xak7): framed by hand proof (Proposition 81.1), not closed. e != 5; apart from the twin {4,5} the weighted stages of 3..11 have distinct nodes with q != 0; row 7 is rigid (a_76 = 0, x q_7 = P(c_7)); the quintic Theta of 80A(II) has exactly the roots 0, u, 2u, c_6, c_7 (one equation on u, c_6, c_7); row 8 gives (c_8-2u)(u c_8/2 - lambda(c_8))(Y_8 - P(c_8)) = Theta(c_8); the twin functional gives U(c_i) + kappa v_1(c_i) q_i = 0 on the simple weighted stages (q = quartic over linear in the node, U(1) = 0). Open for c_12 = 1: (X5-0) of L-W4 (BU), Z' = {2,4,6} (BW), 77A's node systems (CB), (Xak4) with b_1 != 0 (CE), (Xak7), Z' = T, Z = {1,2}, |Z'| = 4..6, the M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run; Script CF checks the algebra of 81.1.",
 "status": {"R": "settled through session 80", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (BU pending); L-alpha3Z, M = 0: |Z'| = 3 empty except {2,4,6} (BW pending); Z' = {2,e}: case (b) empty, case (a) empty for mu on two nodes, kappa = 0 down to two node systems (CB pending), (Xak4) empty for b_1 = 0 (CD pending) and a closed node test for b_1 != 0 (CE pending), (Xak7) framed (81.1); open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "settled for this run: final synthesis in session 81, sections 3.2-3.6", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "enter the outputs of BN-CF; then E: (Xak7) from Proposition 81.1 (b-side lock), then Z' = T and Z = {1,2}",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 80.1 [CHECKED].**
- Rows 3 and 4 (a_43 = 4u, Y_3 = u²/2, Y_4 = −2u²) give Ac² − c³/3 = x(x − 2u/3)q and Ac³ − c⁴/4 = (x³ − u²x + uxc/2)q. I verified both at stages 3 and 4.
- The q-coefficient of Aπ(c) − π(x)q is (ux/2)(c − 2u), and G_0 = t²(t − 2u)²/4 = −(u/2)(t − 2u)P. So (E_0) holds.
- G_1(2u) = u⁵(96 − 180 + 80)/15 = −4u⁵/15, so D(2u) ≠ 0 and ν = 2u⁴/(15D(2u)).
- X(v) has interpretation zero identically (differentiate ∫(∫f + tf) − t∫f). It vanishes on stages 1 to 6, and its three coordinates die at stages 4, 5 (twin, q_4 ≠ q_5), 3, 6 and 2.

**Theorem 80A [CHECKED].**
- Row 7 of (E2) is a_76(N − c_7)π(N) = 0.
- In (I), the difference of rows 6 and 7 of (E_1) against N times (E_0) gives λ(N) = uN/2. Then G_1(N) − N³(N − 2u)²/4 = −(N³/60)(3N² − 15uN + 20u²), which I recomputed coefficient by coefficient, and 38C's equation follows.
- In (II), the three exclusions c_7 ∈ {2u, u, N} are each one use of Fact 1.
- Fact 1 is sound: w ∈ P_2 has the four roots "three other pair nodes and 0".

**Proposition 80.2 [CHECKED].** Columns p_1 and 11 add to Σ b_t·a_{t,p_1}·φ(c_t) = (b_{p_1} + b_11)·I_{y_1}(φ). Stage e contributes nothing since b_e = 0.

**Script CE [CHECKED].** The moment recurrences, the Cramer formulas for e_1, e_2 and the collinearity test match 79.2 and 80A.

No error found.

## 3. Work

### 3.1 Proposition 81.1: the frame of (Xaκ7)

**Setting.** M = 0, T = {2}, shape (α3): x = c_2, u = c_3, c_4 = c_5 = 2u, q = Ae_2, Y = xq, D_4 = span(e_2, q, cq), q_12 = 0, q_4 ≠ q_5. Z′ = {2, e} with e ≥ 3, γ = c_e, Δ_2(e) ≠ 0, (c − γ)∘Δ_2 = κμ with κ ≠ 0. μ = b∘q is nonzero on at least seven node values. W = {3, …, 11} ∖ {e} is the set of eight weighted stages below 12 other than stage 1. By 78A, c_6 ∉ {0, u, 2u}. P, π, G_1, ν, λ, ζ are as in 80.1; ρ = Y − P(c).

Two consequences of the setting: μ vanishes at every stage with node γ, and Δ_2(i) = κμ_i/(c_i − γ) ≠ 0 wherever μ_i ≠ 0. So Δ_2 sits on at least three node values and 𝒩 = P_2(c)∘Δ_2 (13A, Theorem S(i)).

**(a) [PROOF].**
- e = 5 gives γ = 2u and μ_4 = b_4q_4 ≠ 0 at node γ: impossible.
- e = 4 gives γ = 2u and μ_5 = 0, so q_5 = 0. Then μ lives on the seven stages 3, 6, …, 11, which need seven distinct nodes, none equal to 2u.
- e ∉ {4, 5}: stages 4, 5 ∈ W share 2u, so W has at most seven node values. Hence it has exactly seven, every stage of W other than 5 has q ≠ 0, and no node of W equals γ.
- In all cases: a stage i ∈ W ∖ {4, 5} has q_i ≠ 0, c_i ∉ {2u, γ}, c_i ≠ c_j for j ∈ W ∖ {i}, and c_i ≠ u unless i = 3.

**(b) [PROOF].** Lemma 80.1 applies (it uses stages 2 to 6 only).
- Row 7 of (E2): a_76(c_6 − c_7)π(c_6) = 0. If c_7 = c_6, then either 6, 7 ∈ W share a node, or one of them is e and the other is a W-stage at node γ. Both contradict (a). So a_76 = 0.
- Row 7 of (E_0): (c_7 − 2u)ρ_7 = 0. If c_7 = 2u, then 7 ∈ W contradicts (a), and e = 7 puts the μ-stage 4 at node γ. So Y_7 = P(c_7).
- c_7 = u: 7 ∈ W contradicts (a); e = 7 puts the μ-stage 3 at node γ.
- c_7 = 0: then q_7 = 0. This is impossible for 7 ∈ W. For e = 7, e_7 − e_1 kills P_4(c) and D_4, so it lies in 𝒩 and equals w(c)∘Δ_2. Then w vanishes at seven μ-nodes, so w = 0: contradiction.

**(c) [PROOF].** Rows 3, 6, 7 of (E_1) have zero left sides, and their stages have Y = P(c). So Θ(t) = G_1 + (t − 2u)λP + νtD vanishes at u, c_6, c_7. It also vanishes at 0, and at 2u by the choice of ν. Θ is not zero, because Θ′(0) = νD(0) = 5ν/126 ≠ 0, and deg Θ ≤ 5. So Θ = θ·t(t − u)(t − 2u)(t − c_6)(t − c_7) with θ ≠ 0. Since Θ = (t − 2u)P·(λ − R) with R as in 80A(II), the points (u, R(u)), (c_6, R(c_6)), (c_7, R(c_7)) are collinear.

**(d) [PROOF].** In row 8 the columns are 6 and 7, with ζ_6 = ζ_7 = 0.
- (E2) gives Σ a_8j·c_j·π(c_j) = c_8·ζ_8.
- (E_1) gives c_8·ζ_8 = Θ(c_8) + (c_8 − 2u)λ(c_8)ρ_8.
- Hence (c_8 − 2u)(u·c_8/2 − λ(c_8))·ρ_8 = Θ(c_8).
- With (E_0): a_86·π(c_6) = ζ_8(c_7 − c_8)/(c_7 − c_6) and a_87·π(c_7) = ζ_8(c_8 − c_6)/(c_7 − c_6).
- By (a) and (b), c_8 is not u, 2u, c_6 or c_7, whether 8 ∈ W or e = 8 (γ is not a μ-node). So Θ(c_8) ≠ 0 unless c_8 = 0, and c_8 = 0 forces λ(0) = 0, because ρ_8 = Y_8 ≠ 0 there (for e = 8 by the argument of (b)).

**(e) [PROOF].**
- Ann(D_4) has dimension 9 and contains b∘P_4(c), 𝒩 and e_1. These are independent: in a relation b∘U(c) + w(c)∘Δ_2 + εe_1 = 0, pairing with c·p(c), deg p ≤ 3, gives tU ⊥ P_3, so U = kD. Stage 12 gives k = 0. Then w = 0 and ε = 0.
- Λ = q_5e_4 − q_4e_5 kills e_2, q, cq. So Λ = b∘U(c) + v(c)∘Δ_2 + εe_1 with deg U ≤ 4 and deg v ≤ 2.
- Stage e gives v(γ)Δ_2(e) = 0, also for e = 4, where Λ_4 = q_5 = 0. Stage 12 gives U(1) = 0.
- At i ∈ W ∖ {4, 5}: b_iU(c_i) + v(c_i)·κ·b_iq_i/(c_i − γ) = 0, which is the stated relation.
- If v_1 = 0, then U vanishes at five simple nodes and at 1, so U = 0 and Λ = εe_1. That is false at stage 5. ∎

**Count (a count, not a proof).** Rows up to 7 leave u, c_6, c_7 with one equation. No count for the whole sub-leaf.

### 3.2 Synthesis G: what is established

**Any c_12.** Theorem S, Corollary 1, Theorem D (second reader). 58.1, 58.2, 58A. 8E. 14.1. 49.1 (|Z′| + 2 dim W_4 ≤ 6). 59A (c_12 = 1 ⇔ D(1) up to gauge). Lock 58B.

**With c_12 = 1.**
- Flag: dim D_2..D_4 = 1, 2, 3 (13A) and dim D_5 ≤ 5 (42B).
- Structure by m: m = 1 is shape (α3); m = 2 has D_4 = span(τ_a, τ_b, τ²); m ≥ 3 has τ = Q(c) on T, and then m ≥ 4 (69A, rows 1 to 6 only).
- Closed chains:
  - rows M = 2 (15A → 21A);
  - M = 1 with z = 0, 1 (24A → 40A; 53A);
  - L-α (34A → 42A → 54.1, 54.2 → 63A);
  - L-W4 (43 → 52; 55A → 57A; 60A → 62A; 64A → 70B);
  - L-α3Z with M = 0: |Z′| = 3 (71A, 72A); Z′ = {2, e} case (b) (73A → 75A); case (a) on two nodes (78A, 78B).
- Tools of the fifth run:
  - commutator defect (63.1); Δ_2 kills τ³ (65.1);
  - one-functional fold (66.1), two-functional fold with eigen relation (67.2), weighted fold with a virtual row (71.1);
  - ℓ-lemma (72.1), triple lemma (74.1), two-top fold (75.2);
  - row–column duality (77.1), dead-row lemma (78.1);
  - level-5 row equations (E_0), (E2), (E_1) for every m = 1 leaf with q_4 ≠ q_5 and q_3q_6 ≠ 0 (80.1).

### 3.3 Synthesis G: open leaves for c_12 = 1, with reduced systems and counts

**Reduced to a deciding script (finite systems).**

| Leaf | Unknowns | Equations | Script |
|---|---|---|---|
| (X5-0): L-W4, b_1 = 0, z = 6, five τ-nodes, c_11 = 0 | node sets of six-node degree-8 rules containing 0, 1 − 2W, 1 − W, 1 (finitely many) | four tests T0 to T3 per set | BU |
| L-α3Z, M = 0, Z′ = {2,4,6} | u, y | 38C's equation and three quadrature equations (linear in y) | BW |
| Z′ = {2,e}, case (a), κ = 0, μ on four nodes | two nodes, in each of two stage orders | five each | CB |
| (Xaκ4), b_1 = 0 | none | Res(D(t), D(2t − 1)) ≠ 0 | CD |
| (Xaκ4), b_1 ≠ 0 | u, N, n_4 | three quadrature equations and one of the tests (I), (II) | CE |

Note on BU: session 70 states that (X5-0) has the node sets and tests of 57A's leaf. Script BI (Appendix 4) evaluated T0 to T3 on those four node sets and none vanished (smallest 3.0e-4). I cannot see 70C's proof of the identification, so BU, which works from scratch, remains the decision.

**Framed, no finite system yet.**
- **(Xaκ7):** 81.1. Rows 6 to 8 rigid; one node equation; q = quartic/linear on simple stages.
- **Z′ = T = {2, t}** (49C(a) with γ = c_2 and Δ_2(2) = −Δ_2(t)). No count.
- **Z = {1, 2}:** (α) with b_1 = 0. Open until 34A–42A, 54.1, 54.2 and 63A are read for uses of b_1 ≠ 0.
- **M = 0, |Z′| = 4, 5, 6:** dim W_4 ≤ 1; {2, 3, 4, f} ⊂ Z′ when W_4 = 0. No count.
- **M = 1, m = 1:** |Z′| = 2 (Z′ two of {3, 4, f}, T = S) and |Z′| = 3, 4 ({3, 4, f} ⊂ Z′, η = y·1_S on J). No count.
- **L-L2** (M = 1, m = 2, z = 2): five τ-values on S, six weighted nodes, N_5 = span(b∘τ, b∘τ²). No count.
- **L-K** (M = 1, m = 2): one cancelling pair; z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}. No count.
- **L-M1m3** (M = 1, m ≥ 4, z ≥ 2). No count.

No open leaf has a candidate structure.

### 3.4 Synthesis G: what non-existence for c_12 = 1 still needs

1. **Five decisions:** BU, BW, CB, CE report no survivor, and CD's resultant is nonzero. The algebra checks BN to CC and CF must also print ALL PASS.
2. **Eight groups of leaves closed:** (Xaκ7); Z′ = T; Z = {1, 2}; M = 0 with |Z′| = 4, 5, 6; M = 1 with m = 1 and z ≥ 2; L-L2; L-K; L-M1m3.
3. **External statements proved or checked:** Fang's Theorem 2 (M ≤ 2 when z ≤ 1; the M = 2 pair structure); strict growth; Fang's Lemma 6; Butcher's bound (1985).
4. **An independent reading** of the hand proofs of sessions 4 to 81. Only Theorem S, Corollary 1 and Theorem D have had a second reader. Priority:
   - 59A, 13A, 42B, 49.1, 69A, because every row uses them;
   - then 63A and 67A to 70B, which closed whole leaves in this run and whose scripts are unrun.

### 3.5 Synthesis G: what the case c_12 ≠ 1 needs

Unchanged since session 59; nothing in sessions 63 to 81 touches it.

**Known.** Δ_1(12) ≠ 0 and dim E_7 ≤ 11. Either Δ_1 sits on at least nine node values, or a lower stage shares the node c_12 and carries Δ_1; the latter always holds in rows M = 1, 2. Under the lock 58B: dim D_4 = 3, N_4 = Δ_1P_3(c), and M ∈ {0} ∪ {≥ 3}. Column identities hold on cubics with zero mean over [c_12, 1]. A pair {j, 12} folds to an 11-stage method of order 9 − ν.

**Needed.**
1. The analogue of 13A off the lock; the squeeze gives only dim D_4 ≤ 4 there.
2. Rows M = 1, 2 through the fold.
3. Row M = 0 under the lock, on the model of Theorem D.
4. Fang's Theorem 3(4).

Which row-only results transfer was not audited. Statements such as 69A, 67A, 78.2 and 80.1 are proved from rows given dim D_4 = 3, D_5 and 13A, and 13A itself needs c_12 = 1. No count. I make no conjecture.

### 3.6 Synthesis G: ledger, pending scripts, picture

**Ledger.**
- External, unchecked: Fang's Theorems 1 (growth), 2, 4 and Lemma 6; Butcher's bound.
- Second reader: Theorem S, Corollary 1, Theorem D.
- Algebra machine-checked: sessions 3 to 62 (Appendix 4). Exact decisions: (P2), AY, AZ, BD, BI, with BL and BM for their facts. Script BF refuted a conjecture, and 63A then closed that case by hand.
- Hand proofs read once by the same model: everything else.
- Unrun: the scripts of sessions 63 to 81.

**Pending scripts.**

| Scripts | Sessions | Role |
|---|---|---|
| BN, BO, BP, BQ, BR, BS, BT | 63–69 | algebra of 63A, 64A, 65A–C, 66A, 67A/67.2, 68A, 69A–C |
| **BU** | 70 | **decides (X5-0)** |
| BV | 71 | algebra of 71.1, 71A |
| **BW** | 72 | **decides Z′ = {2,4,6}** |
| BX, BY, BZ, CA | 73–76 | algebra of 73A, 74.1–74B, 75A (with Gröbner tests), 76A |
| **CB** | 77 | **decides 77A's two node systems** |
| CC | 78 | algebra of 78.2, 78A–C |
| **CD** | 79 | **Res(D(t), D(2t − 1)) ≠ 0; node sets of 79.2** |
| **CE** | 80 | **decides (Xaκ4) with b_1 ≠ 0** |
| CF | 81 | algebra of 81.1 |

**Picture.**
- For c_12 = 1 the M = 0 half of the table is now empty or reduced to five finite tests, except for the L-α3Z sub-leaves with m = 1 listed in 3.3.
- Every closure used the same mechanism: 𝒩 (dimension 3) is forced onto pair differences, an eigen-row or P_2(c)∘Δ_2, and the top columns or the first rows then contradict the independence of point and integral functionals, or a quadrature count.
- The three small M = 1 leaves and the case c_12 ≠ 1 were not worked on in this run.
- **[CONJECTURE]** No 12-stage method of order 9 with c_12 = 1 exists. The evidence is the uniform mechanism and the overdetermined counts, not a proof.

## 4. Computations to run

**Script CF (session 81).**

*Purpose.* Checks the algebra of Proposition 81.1: the properties of Θ used in (c), the identity Θ = (t − 2u)P(λ − R), the equivalence of "Θ vanishes at u, c_6, c_7" with the collinearity test, the row-8 relation and closed forms of (d), and the orthogonality facts used in (e). It decides nothing.

*Confirms.* ALL PASS. *Refutes.* A FAIL reopens the named part of 81.1.

*Expected time.* Under 30 seconds.

```python
import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, l0, l1, c6, c7, c8, Y8, a86, a87 = sp.symbols('t u l0 l1 c6 c7 c8 Y8 a86 a87')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def pi_(z): return z*(z - u)*(z - 2*u)
def P(z): return -z**2*(z - 2*u)/(2*u)
def G1(z): return z**5/5 - 3*u*z**4/4 + 2*u**2*z**3/3
nu = 2*u**4/(15*D(2*u))
def lam(z): return l0 + l1*z
def Theta(z): return G1(z) + (z - 2*u)*lam(z)*P(z) + nu*z*D(z)
def Rf(z): return 2*u*(G1(z) + nu*z*D(z))/(z**2*(z - 2*u)**2)

out("F1 G_1' = t*pi(t)", sp.expand(sp.diff(G1(t), t) - t*pi_(t)) == 0)
num = sp.numer(sp.together(Theta(t)))
out("F2 Theta(0) = Theta(2u) = 0, Theta'(0) = 5 nu/126, deg Theta <= 5",
    sp.simplify(Theta(0)) == 0 and sp.simplify(Theta(2*u)) == 0 and
    sp.simplify(sp.diff(Theta(t), t).subs(t, 0) - 5*nu/126) == 0 and
    sp.Poly(sp.expand(num), t).degree() <= 5)
out("F3 Theta = (t-2u) P (lambda - R)",
    sp.simplify(Theta(t) - (t - 2*u)*P(t)*(lam(t) - Rf(t))) == 0)
sol = sp.solve([lam(u) - Rf(u), lam(c6) - Rf(c6)], [l0, l1], dict=True)[0]
coll = (c6 - u)*(Rf(c7) - Rf(u)) - (c7 - u)*(Rf(c6) - Rf(u))
out("F4 with lambda through (u,R(u)),(c6,R(c6)): (c6-u)(lambda(c7)-R(c7)) = -collinearity",
    sp.simplify((lam(c7) - Rf(c7)).subs(sol)*(c6 - u) + coll) == 0)

z8 = (u/2)*(c8 - 2*u)*(Y8 - P(c8))
s8 = sp.solve([a86*pi_(c6) + a87*pi_(c7) - z8,
               a86*(c6 - c8)*pi_(c6) + a87*(c7 - c8)*pi_(c7)], [a86, a87], dict=True)[0]
A6, A7 = s8[a86], s8[a87]
out("F5 row 8: a_86 pi(c6) = zeta_8 (c7-c8)/(c7-c6), a_87 pi(c7) = zeta_8 (c8-c6)/(c7-c6)",
    sp.simplify(A6*pi_(c6) - z8*(c7 - c8)/(c7 - c6)) == 0 and
    sp.simplify(A7*pi_(c7) - z8*(c8 - c6)/(c7 - c6)) == 0)
lhs = A6*c6*pi_(c6) + A7*c7*pi_(c7) - (G1(c8) + (c8 - 2*u)*lam(c8)*Y8 + nu*c8*D(c8))
rhs = (c8 - 2*u)*(u*c8/2 - lam(c8))*(Y8 - P(c8)) - Theta(c8)
out("F6 row 8 of (E_1): residual = (c8-2u)(u c8/2 - lambda(c8)) rho_8 - Theta(c8)",
    sp.simplify(lhs - rhs) == 0)
orth = [sp.integrate(sp.expand(t*D(t)*t**k), (t, 0, 1)) for k in range(4)]
out("F7 tD orthogonal to P_3, D(1) = 1/126, D(0) = 5/126",
    all(o == 0 for o in orth) and D(1) == R(1, 126) and D(0) == R(5, 126))
out("F8 P(u) = u^2/2 (row 3 has Y = P(c)) and P(0) = P(2u) = 0",
    sp.simplify(P(u) - u**2/2) == 0 and P(0) == 0 and sp.simplify(P(2*u)) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 82, 2026-12-11 17:47, 13 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BN to CF (sessions 63 to 81) were not given to me, so the deciding scripts BU, BW, CB, CD, CE are still pending. Of sessions 63 to 81 I could see only session 81's reply in full.

- **R.** Proposition 81.1 is re-derived and stands.
- **E, leaf L-α3Z, sub-leaves (Xaκ7) and (Xaκ4)** (M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a), κ ≠ 0). New general Lemma 82.1 (twin-weight identity): the twin functional fixes b_1 as a function of u = c_3 alone,
  **b_1 = D(1 − 2u) / (5·(5D(1 − 2u) − D(2u)))**.
  It reproduces session 53's condition (b_1 = 0 ⇔ D(1 − 2u) = 0) and session 2's (b_1 = 1/25 ⇔ D(2u) = 0).
- **(Xaκ7):** not closed. The twin functional there contains exactly this one node equation; everything else in 81.1(e) is the node-sum form of μ (Proposition 82.2).
- **(Xaκ4), b_1 ≠ 0:** the same identity is a fifth equation on the three nodes (Corollary 82.3). Script CG decides this sub-leaf from scratch with it; its outcome is unknown.
- **G.** Session 81's synthesis (3.2 to 3.6) stands, with the amendments of 3.4 below.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 (Theorem D's row and L-α) | empty: proof (distinct nodes: any c_12) | Theorem D; 34A–42A, 54.1, 54.2, 63A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation, except (X5-0): closed test, BU pending | 43–52, 55–70 |
| L-α3Z, M = 0, \|Z′\| = 3 | empty: proof, except Z′ = {2,4,6}: 2 unknowns, 4 equations, BW pending | 71A, 72A, 72B |
| L-α3Z, M = 0, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A |
| same, case (a), μ on two nodes | empty: proof | 78A, 78B |
| same, case (a), κ = 0 | empty: proof, except two node systems (2 unknowns, 5 equations each), CB pending | 76A, 77A |
| same, (Xaκ4), κ ≠ 0, μ on 4 nodes | b_1 = 0: empty (79.1; CD pending). b_1 ≠ 0: **3 unknowns, 5 equations; CE and CG pending** | 78C–80A, 82.1, 82.3 |
| same, (Xaκ7), κ ≠ 0, μ on 7 nodes | **open: rows 6 to 8 rigid (81.1); b-side = one node equation (82.2); 7 unknowns, 6 equations before the level-6 rows** | 80.1, 81.1, 82.2 |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty: proof + exact computation | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4 (69A); z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **[CHECKED]** 81.1 (a) to (e). No error. One sharpening: in (e), v(c)∘Δ_2 = κ·v_1(c)∘μ on every stage, so the twin identity does not involve γ = c_e.
- **[PROOF]** Lemma 82.1 (any 12-stage order-9 method with D(1)). Let Λ be a row on stages at one node a with Λ·1 = δ ≠ 0, and Λ = b∘U(c) + ρ + εe_1 with deg U ≤ 4, ρ annihilating P_4(c), ρ_1 = ρ_12 = 0. Then U = δ·[K_4(·, a) − 126·D(1 − a)·K], ε = 126·δ·D(1 − a), 5D(1 − a) ≠ D(a), and b_1 is given by the formula above with a in place of 2u. Here K_4 is the Legendre kernel of P_4 on [0, 1] and K = K_4(·, 0) = 630·D.
- **[PROOF, given 81.1, 80.1, 13A]** Proposition 82.2, in (Xaκ7):
  - (a) e ≤ 10; stage 11 is weighted, c_11 ≠ 1 and κ·q_11 = (c_11 − γ)(1 − c_11)²/2.
  - (b) Δ_2(1) = 0 unless γ = 0. Δ_2 sits on exactly eight node values (the seven μ-nodes and γ), with node sums κm_0/Π_8′.
  - (c) b_1 = B(u), the formula above; D(2u) ≠ 0, so b_1 ≠ 1/25.
  - (d) On the simple weighted stages, x·q_i = ϑ/(b_i·Π_7′(c_i)), with one scalar ϑ. So b_i·Π_7′(c_i)·P(c_i) takes the same value at the weighted stages among 3, 6, 7. The polynomial v_1 is determined: κm_0·v_1(c_i) = −b_i·U(c_i)·Π_7′(c_i).
  - (e) If b_1 = 0, then u = (1 − ξ)/2 with D(ξ) = 0: four values.
- **[PROOF, given 79.3, 80.1 and that stage 1 is the only weighted stage at node 0 (76.1, 78C; not visible to me)]** Corollary 82.3: in (Xaκ4) with b_1 ≠ 0, the weight at node 0 of the six-node rule on 0, u, 2u, N, n_4, 1 equals B(u).
- **[CONJECTURE]** No node set of (Xaκ4) passes (B1) together with test (I) or (II); Script CG decides.

**Where 12 stages is used.** In 82.1 only through the representation of Λ, that is, through dim 𝒩 = 3 (13A).

**Resting on.** Hand proofs. Cited and not visible to me: 13A, 76.1, 78A, 78C, 79.3, 80.1, and the STATEs of sessions 63 to 80.

**Agenda.**
- R: settled through session 81.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's text stands with 3.4 below.

**Where a further session should start.**
1. Enter the outputs of BN to CG. A "SURVIVOR" in BU, BW, CB, CE or CG is a candidate structure.
2. (Xaκ7): derive the level-6 row equations for rows 9 and 10 (the analogues of 54A's (E_2) and (F_1)) with Y_i = ϑ/(b_iΠ_7′(c_i)). With 82.2 this should give a finite node system. For b_1 = 0, u is already one of four values.
3. Try Lemma 82.1 in the other m = 1 sub-leaves (Z′ = T; Z = {1, 2}; M = 1 with m = 1). It applies wherever the 𝒩-part of the twin functional vanishes at stage 1.

```json
{"session": 82, "item": "R+E+G",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0. Session 81 (Proposition 81.1) refereed, stands. New Lemma 82.1 (twin-weight identity, hand proof, D(1)): if the twin functional has the form b*U(c) + rho + eps e_1 with rho annihilating quartics and vanishing at stages 1 and 12, then U = delta [K_4(.,a) - 126 D(1-a) K] (Legendre kernel) and b_1 = D(1-2u)/(5(5D(1-2u) - D(2u))), a = 2u; it reproduces session 53's condition (b_1 = 0 iff D(1-2u) = 0) and b_1 = 1/25 iff D(2u) = 0. (Xak7) (mu on seven nodes): not closed; Proposition 82.2: e <= 10, kappa q_11 = (c_11 - c_e)(1-c_11)^2/2, Delta_2 on exactly eight node values, the twin functional is equivalent to the single node equation b_1 = B(u) plus the node-sum form x q_i = theta/(b_i Pi_7'(c_i)), so b_i Pi_7'(c_i) P(c_i) is equal at the weighted stages among 3, 6, 7; count 7 unknowns against 6 equations before the level-6 rows; with b_1 = 0, u takes four values. (Xak4) with b_1 != 0: the rule weight at node 0 must equal B(u), a fifth equation on three nodes (Corollary 82.3); Script CG decides it from scratch together with tests (I), (II), outcome unknown. Synthesis G of session 81 stands with these amendments. Open for c_12 = 1: (X5-0) (BU), Z' = {2,4,6} (BW), 77A's node systems (CB), (Xak4) with b_1 != 0 (CE, CG), (Xak7), Z' = T, Z = {1,2}, |Z'| = 4..6, the M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 81", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A)", "E": "in progress: L-W4 empty except (X5-0) (BU pending); L-alpha3Z, M = 0: |Z'| = 3 empty except {2,4,6} (BW pending); Z' = {2,e}: case (b) empty, case (a) empty for mu on two nodes, kappa = 0 down to two node systems (CB pending), (Xak4) empty for b_1 = 0 (CD pending) and 3 unknowns against 5 equations for b_1 != 0 (CE, CG pending), (Xak7) framed with b-side reduced to one node equation (81.1, 82.2); open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "settled for this run: synthesis in session 81 (3.2-3.6), amended in session 82 (3.4)", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "enter the outputs of BN-CG; then E: level-6 rows 9, 10 of (Xak7) with 82.2; then Lemma 82.1 in Z' = T, Z = {1,2} and the M = 1, m = 1 sub-leaves",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 81.1 [CHECKED].**
- (a) μ vanishes at stages 1, 2, 12 and at node γ, so it lives on W. For e = 5 the stage 4 (q_4 = −2u²/x ≠ 0) would be a μ-stage at node γ. For e = 4, q_5 = 0 and seven simple stages remain. Otherwise W has at most seven node values, so each carries μ and the six stages off {4, 5} are simple.
- (b) Row 7 of (E2) minus c_7 times (E_0) is a_76(c_6 − c_7)π(c_6) = 0, with ζ_6 = 0 by 78A. The exclusions c_7 ∈ {c_6, 2u, u, 0} each contradict (a). For c_7 = 0 with e = 7, the row e_7 − e_1 kills E_4 = P_4(c) + D_4, so it lies in 𝒩 = P_2(c)∘Δ_2 and its quadratic has seven roots.
- (c) Θ(0) = Θ(2u) = 0, Θ′(0) = 5ν/126 ≠ 0, and Θ = (t − 2u)P(λ − R).
- (d) (E2) and (E_1) in row 8 with ζ_6 = ζ_7 = 0 give the stated relation.
- (e) The independence of b∘P_4(c), 𝒩, e_1 is the squeeze argument: tU ⊥ P_3 gives U = kD, and stage 12 gives k = 0.

No error. Two additions, used below. First, (c − γ)∘Δ_2 = κμ and v = (t − γ)v_1 give v(c)∘Δ_2 = κ·v_1(c)∘μ at every stage (at stage e both sides vanish). So (e) reads b_i·(U(c_i) + κ·v_1(c_i)·q_i) = Λ_i − ε·δ_{i1} on all stages. Second, e = 11 is impossible (82.2(a)).

## 3. Work

### 3.1 Lemma 82.1 (twin-weight identity) [PROOF]

**Setting.** 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0. K_4(t, s) = Σ_{k≤4} (2k+1)·P_k*(t)·P_k*(s) is the reproducing kernel of P_4 in L²[0, 1], with P_k* the shifted Legendre polynomials. K = 630·D.

**Facts.**
- K_4(·, 0) = K. The quartic K_4(·, 0) satisfies ∫K_4(t, 0)·t·h = 0 for h ∈ P_3, so it is a multiple of D (Appendix 2), and K_4(0, 0) = Σ(2k+1) = 25 = 630·D(0).
- K_4(1, 0) = 1 − 3 + 5 − 7 + 9 = 5.
- K_4(1, a) = K(1 − a), by the reflection t → 1 − t.

**Statement.** Let Λ be a row supported on stages with node a, with Λ·1 = δ ≠ 0, and Λ = b∘U(c) + ρ + εe_1, where deg U ≤ 4, ρ·c^k = 0 for k ≤ 4, and ρ_1 = ρ_12 = 0. Then
- U = δ·K_4(·, a) − ε·K and ε = δ·K(1 − a)/5 = 126·δ·D(1 − a);
- b_1·(K(a) − 5K(1 − a)) = −K(1 − a)/5, the bracket is nonzero, and b_1 = D(1 − a)/(5(5D(1 − a) − D(a))).

**Proof.**
- Pair with g(c), g ∈ P_4. The left side is δ·g(a). On the right, b·(Ug)(c) = ∫_0^1 Ug since deg Ug ≤ 8, ρ gives 0, and e_1 gives ε·g(0). So ∫Ug = δ·g(a) − ε·g(0) on P_4, and U ∈ P_4 is the stated combination of kernels.
- Stage 12: b_12·U(1) = 0, so δ·K(1 − a) = 5ε.
- Stage 1 (a ≠ 0, since Λ kills e_1-supported... Λ_1 = 0 as Λ sits at node a on stages other than 1): b_1·U(0) + ε = 0, with U(0) = δ·K(a) − 25ε = δ·(K(a) − 5K(1 − a)).
- If the bracket vanished, then ε = 0, so D(1 − a) = 0 and then D(a) = 0. But D is irreducible over ℚ (Script BL), so a common root of D(t) and D(1 − t) would make these monic quartics equal, and their t³-coefficients are −20/9 and −16/9. ∎

**Consequences.** b_1 = 0 ⇔ D(1 − a) = 0, which is the condition of Theorem 53A. b_1 = 1/25 ⇔ D(a) = 0, the Radau weight of session 2.

### 3.2 Proposition 82.2: (Xaκ7) [PROOF, given 81.1, 80.1, 13A]

Setting and notation as in 81.1. Π_7 is the monic polynomial of the seven μ-nodes; m_0 is the constant with μ node sums m_0/Π_7′ (μ kills P_5(c) on seven node values); δq = q_5 − q_4; ϑ = x·m_0.

**(a)** For a zero-weight stage at position 11, D(1) gives Δ_1(11) = b_12·a_{12,11} = 0, so Δ_2(11) = b_12·a_{12,11} = 0. Since Δ_2(e) ≠ 0, e ≤ 10. Then stage 11 is weighted and simple, with q_11 ≠ 0. D(1) gives b_12·a_{12,11} = b_11(1 − c_11), so Δ_2(11) = b_11(1 − c_11)²/2. With (c_11 − γ)Δ_2(11) = κ·b_11·q_11 this is the stated value, and c_11 ≠ 1.

**(b)** Stage 1 of (c − γ)∘Δ_2 = κμ reads −γ·Δ_2(1) = 0. So Δ_2 lives on the seven μ-nodes and on γ (if γ = 0, stage 1 joins the class of e). Δ_2 kills P_6(c), so on these eight node values its node sums are p_0/Π_8′ with Π_8 = (t − γ)Π_7, and p_0 = κm_0 by comparison at a μ-node. In particular the node sum at γ is κm_0/Π_7(γ) ≠ 0.

**(c)** Apply Lemma 82.1 to Λ = q_5e_4 − q_4e_5 at a = 2u, with δ = δq ≠ 0 and ρ = v(c)∘Δ_2 ∈ 𝒩. ρ_12 = 0, and ρ_1 = v(0)Δ_2(1) = 0 by (b) (if γ = 0, then v(0) = v(γ) = 0). D(2u) ≠ 0 by 80.1.

**(d)** At a simple weighted stage, μ_i = m_0/Π_7′(c_i), so x·q_i = ϑ/(b_iΠ_7′(c_i)). Stages 3, 6, 7 have x·q = P(c) (row 3; 78A; 81.1(b)). The twin identity at stage i is b_iU(c_i) + κ·v_1(c_i)·μ_i = 0, which gives v_1.

**(e)** From (c) and Lemma 82.1. ∎

**Remark: the twin functional contains nothing beyond (c) [SKETCH].**
- For g ∈ P_4, Σ b_iU(c_i)g(c_i) over the weighted stages other than 1 and 12 equals ∫Ug − b_1U(0)g(0) = δq·g(2u) − (ε + b_1U(0))·g(0).
- So the measure with masses β_nU(n) − δq·[n = 2u] at the seven μ-nodes and ε + b_1U(0) at 0 kills P_4. On eight nodes it therefore has masses p(n)/(tΠ_7)′(n) with a quadratic p.
- The twin identity requires p(n) = −κm_0·n·v_1(n) at seven nodes, hence identically. This holds for a linear v_1 exactly when p(0) = 0, which is (c).
- The individual equations at stages 4 and 5 then determine b_4, b_5 and q_5.

Hence 81.1(e)'s "quartic over linear" form of q is the node-sum form of μ, and (c) is the only node equation the b-side contributes at this level.

**Count (a count, not a proof), for e ∈ {9, 10}.**
- Unknowns: u, c_6, c_7, c_8, the two other weighted nodes among 9 to 11, and ϑ: seven.
- Equations: (c); three values of b·Π_7′·P at stages 3, 6, 7; the collinearity of 81.1(c); row 8 of 81.1(d) with Y_8 = ϑ/(b_8Π_7′(c_8)): six.
- γ and q_e enter none of them.
- The level-6 equations of rows 9 and 10 are missing. By the model of 54A they give two and one further equations.

### 3.3 Corollary 82.3: (Xaκ4) with b_1 ≠ 0 [PROOF, given 79.3, 80.1, 76.1, 78C]

In (Xaκ4), γ = c_e = 0, 𝒩 = P_2(c)∘Δ_2 (79.3), and q_4 ≠ q_5 at node 2u with D_4 = span(e_2, q, cq) (80.1). The proof of 81.1(e) uses only these, so Λ = b∘U(c) + v(c)∘Δ_2 + εe_1 with v(0) = 0 (stage e, where Λ_e = 0 and Δ_2(e) ≠ 0). So ρ_1 = 0 and Lemma 82.1 applies: b_1 = B(u).

μ vanishes at node 0, and by 76.1 a second weighted stage at a node carries a different q. So stage 1 is the only weighted stage at node 0, and b_1 is the weight at 0 of the degree-8 rule on 0, u, 2u, N, n_4, 1.

So the three nodes satisfy five equations: three for the rule, test (I) or (II) of 80A, and **β_0(u, N, n_4) = D(1 − 2u)/(5(5D(1 − 2u) − D(2u)))**. ∎

### 3.4 Amendments to session 81's synthesis G

- **3.3 of session 81, table of finite systems.** The row "(Xaκ4), b_1 ≠ 0" becomes: u, N, n_4; three quadrature equations, one of the tests (I), (II), and (B1); Scripts CE and CG.
- **3.3, framed leaves.** (Xaκ7) gains 82.2: the b-side is one node equation, the count is 7 against 6 before the level-6 rows, and for b_1 = 0 the node u takes four values.
- **3.4, item 1.** Six decisions instead of five: BU, BW, CB, CE and CG report no survivor, and CD's resultant is nonzero. The algebra checks BN to CC and CF must print ALL PASS.
- **3.4, item 2.** Unchanged: eight groups of leaves remain to be closed.
- **3.5** (c_12 ≠ 1) and **3.6** (ledger). Unchanged, with CG added to the pending scripts.
- **A lead for the unworked m = 1 leaves.** Lemma 82.1 needs only that the 𝒩-part of the twin functional vanishes at stage 1. Where it applies, it ties b_1 to u before any row is used.

## 4. Computations to run

**Script CG (session 82).**

*Purpose.*
- Part A checks the algebra of Lemma 82.1 exactly.
- Part B checks the measure statement of the remark in 3.2 on a synthetic exact node set.
- Part C decides (Xaκ4) with b_1 ≠ 0 from scratch: it lists the node sets of six-node degree-8 rules on 0, u, 2u, N, n_4, 1 and evaluates test (I) in both labelings, test (II), and the new test (B1).

*Confirms.* ALL PASS: the algebra holds, and no admissible node set passes (B1) together with (I) or (II), so (Xaκ4) with b_1 ≠ 0 is empty, given 78C to 80A and 82.3. The RESULT line reports separately whether any set passes (I) or (II) alone, which is Script CE's question.

*Refutes.* A FAIL in A or B reopens 82.1 or the remark. A "SURVIVOR" line in C is a candidate structure: continue with the columns of 80.2.

*Expected time.* Under one minute.

```python
import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve, sqrt as msqrt

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, a, u = sp.symbols('t a u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K(z): return 630*D(z)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))

# ---- Part A: Lemma 82.1
out("A1 K4(t,0) = 630 D(t), K(0) = 25, K(1) = 5",
    sp.expand(K4(t, 0) - K(t)) == 0 and K(0) == 25 and K(1) == 5)
out("A2 K4(1,a) = K(1-a)", sp.expand(K4(1, a) - K(1 - a)) == 0)
eps = sp.expand(K(1 - a)/5)
U = sp.expand(K4(t, a) - eps*K(t))
out("A3 U(1) = 0", sp.expand(U.subs(t, 1)) == 0)
out("A4 int U t^k = a^k - eps[k=0], k = 0..4",
    all(sp.expand(sp.integrate(U*t**k, (t, 0, 1)) - a**k + (eps if k == 0 else 0)) == 0
        for k in range(5)))
U0 = sp.expand(U.subs(t, 0))
B = D(1 - a)/(5*(5*D(1 - a) - D(a)))
out("A5 U(0) = K(a) - 5K(1-a) and B*U(0) = -eps",
    sp.expand(U0 - K(a) + 5*K(1 - a)) == 0 and sp.simplify(B*U0 + eps) == 0)
g = sp.gcd(sp.Poly(D(t), t), sp.Poly(sp.expand(D(1 - t)), t))
out("A6 gcd(D(t), D(1-t)) = 1", g.degree() == 0)

# ---- Part B: synthetic node set, exact
a0 = R(2, 5)
seven = [a0, R(1, 7), R(3, 11), R(5, 9), R(7, 10), R(9, 13), R(11, 12)]
nine = [sp.Integer(0)] + seven + [sp.Integer(1)]
def lagw(n):
    L = sp.Integer(1)
    for m in nine:
        if m != n:
            L = L*(t - m)/(n - m)
    return sp.integrate(sp.expand(L), (t, 0, 1))
beta = {n: lagw(n) for n in nine}
Ua, epsa = U.subs(a, a0), eps.subs(a, a0)
Pi7 = sp.Integer(1)
for n in seven:
    Pi7 = Pi7*(t - n)
dPi7 = sp.diff(sp.expand(Pi7), t)
pv = [(n, n*dPi7.subs(t, n)*(beta[n]*Ua.subs(t, n) - (1 if n == a0 else 0))) for n in seven]
p = sp.expand(sp.interpolate(pv[:3], t))
out("B1 the seven values n*Pi7'(n)*mass_n lie on one quadratic p",
    all(sp.simplify(p.subs(t, n) - val) == 0 for n, val in pv))
out("B2 p(0) = Pi7(0)*(eps + beta_0 U(0))",
    sp.simplify(p.subs(t, 0) - Pi7.subs(t, 0)*(epsa + beta[sp.Integer(0)]*Ua.subs(t, 0))) == 0)

# ---- Part C: (Xak4) with b_1 != 0
base = t*(t - 1)*(t - u)*(t - 2*u)
Mat = sp.Matrix(3, 3, lambda k, j: sp.integrate(sp.expand(base*t**(k + 2 - j)), (t, 0, 1)))
pol = sp.Poly(sp.numer(sp.together(Mat.det())), u)
out("C0 eliminant in u is not identically zero", not pol.is_zero)
print("eliminant:", sp.factor(pol.as_expr()), flush=True)
sq = sp.Poly(sp.sqf_part(pol.as_expr()), u)
fM = sp.lambdify(u, Mat, 'mpmath')
def Dn(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
def Bn(uu): return Dn(1 - 2*uu)/(5*(5*Dn(1 - 2*uu) - Dn(2*uu)))
def Rn(z, uu):
    nu = 2*uu**4/(15*Dn(2*uu))
    G1 = z**5/5 - 3*uu*z**4/4 + 2*uu**2*z**3/3
    return 2*uu*(G1 + nu*z*Dn(z))/(z**2*(z - 2*uu)**2)
tol = mpf('1e-25')
nsets = surv_rows = surv_all = 0
exact_ok = True
for r in sq.nroots(n=50, maxsteps=500):
    if abs(sp.im(r)) > sp.Float('1e-30'):
        continue
    u0 = mpf(str(sp.re(r)))
    if min(abs(u0), abs(2*u0 - 1), abs(u0 - 1)) < mpf('1e-15'):
        continue
    M = fM(u0)
    e1 = e2 = None
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d2 = M[i, 2]*M[j, 1] - M[i, 1]*M[j, 2]
        if abs(d2) > tol:
            e1 = (M[i, 2]*M[j, 0] - M[i, 0]*M[j, 2])/d2
            e2 = (M[i, 1]*M[j, 0] - M[i, 0]*M[j, 1])/d2
            break
    if e1 is None:
        print("u =", mp.nstr(u0, 20), ": degenerate linear system, inspect by hand", flush=True)
        exact_ok = False
        continue
    disc = e1*e1 - 4*e2
    if disc <= tol:
        print("u =", mp.nstr(u0, 20), ": N, n_4 not real and distinct (disc =", mp.nstr(disc, 8), ")", flush=True)
        continue
    N1, N2 = (e1 + msqrt(disc))/2, (e1 - msqrt(disc))/2
    nodes = [mpf(0), u0, 2*u0, N1, N2, mpf(1)]
    if min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) < mpf('1e-15'):
        print("u =", mp.nstr(u0, 20), ": two nodes coincide", flush=True)
        continue
    if abs(Dn(2*u0)) < tol:
        print("u =", mp.nstr(u0, 20), ": D(2u) = 0, excluded by 80.1", flush=True)
        continue
    V, rhs = matrix(6, 6), matrix(6, 1)
    for k in range(6):
        rhs[k] = mpf(1)/(k + 1)
        for i in range(6):
            V[k, i] = nodes[i]**k
    w = lu_solve(V, rhs)
    res = max(abs(sum(w[i]*nodes[i]**k for i in range(6)) - mpf(1)/(k + 1)) for k in (6, 7, 8))
    exact_ok = exact_ok and res < mpf('1e-40')
    nsets += 1
    def tI(N): return 8*u0**4*Dn(N) - Dn(2*u0)*N**2*(3*N**2 - 15*u0*N + 20*u0**2)
    tII = (N1 - u0)*(Rn(N2, u0) - Rn(u0, u0)) - (N2 - u0)*(Rn(N1, u0) - Rn(u0, u0))
    tB = w[0] - Bn(u0)
    rows = min(abs(tI(N1)), abs(tI(N2)), abs(tII)) < tol
    wnz = min(abs(w[i]) for i in range(6)) > tol
    print("node set: u =", mp.nstr(u0, 25), " N, n_4 =", mp.nstr(N1, 25), mp.nstr(N2, 25), flush=True)
    print("   weights:", [mp.nstr(w[i], 12) for i in range(6)], " exactness residual:", mp.nstr(res, 5), flush=True)
    print("   (I) N=N1:", mp.nstr(tI(N1), 12), " (I) N=N2:", mp.nstr(tI(N2), 12),
          " (II):", mp.nstr(tII, 12), " (B1) beta_0 - B(u):", mp.nstr(tB, 12), flush=True)
    if rows and wnz:
        surv_rows += 1
    if rows and wnz and abs(tB) < tol:
        surv_all += 1
        print("   SURVIVOR: passes (I) or (II) and (B1)", flush=True)
print("RESULT: admissible node sets:", nsets, "; passing (I) or (II) alone:", surv_rows,
      "; passing (I) or (II) and (B1):", surv_all, flush=True)
out("C1 every listed node set is a rule exact to degree 8 (no degenerate case)", exact_ok and nsets > 0)
out("C2 no admissible node set passes [(I) or (II)] together with (B1)", surv_all == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```
