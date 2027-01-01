# Notebook of the sixth Fable research run on order 9 with 12 stages (16 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md, 17 to 33 in ..\fable-12stage-2026-12-10\NOTEBOOK.md, 34 to 53 in ..\fable-12stage-2026-12-10-run3\NOTEBOOK.md, 54 to 62 in ..\fable-12stage-2026-12-11\NOTEBOOK.md and 63 to 82 in ..\fable-12stage-2026-12-11-run5\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the computations proposed in this run has been run.



---

<!-- session 83, 2026-12-16 09:01, 15 min -->

## 1. STATE

**Headline.** Nothing was run in this session. Appendix 4's outputs for BN to CG are entered below. One new hand reduction: the residual (Xaκ7) with c_e ≠ 0 comes down to three polynomial equations in two unknowns, decided by Script CH (outcome unknown).

- **R.** Lemma 82.1, Proposition 82.2 and Corollary 82.3 are re-derived and stand.
  - 82.1 needs one hypothesis stated: stages 1 and 12 lie outside supp Λ. The proof used this silently.
  - 82.3 is correct but adds nothing: on any six-node degree-8 rule containing 0, a and 1, the weight at 0 equals B(a/2) automatically (proof in section 2). This explains why CG found (B1) satisfied to 1e-51.
- **E, leaf L-α3Z, residual (Xaκ7)** (M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a), κ ≠ 0, μ = b∘q on seven nodes, γ = c_e).
  - **Lemma 83.1 (cubic lock) [PROOF, given 81.1, 82.2(b)].** There is a cubic Q with q_i = Q(c_i) on every simple weighted stage, and U + κ·v_1·Q ≡ 0 as polynomials. Here U is the explicit quartic of 82.1 and v_1 the linear factor of 81.1(e).
  - **Theorem 83A [PROOF, given 83.1, 81.1, 82.1].** If γ ≠ 0, then q_5 = 0 and q = Q(c) on all of stages 3, 4, 6, …, 11, the zero-weight stage e included. The proof uses Δ_2·(q∘q) = 0.
  - **Corollary 83B [PROOF, given 83A, 81.1(c)].** With Q̂ = Û/(t − σ) and Û = K_4(·, 2u) − 79380·D(1 − 2u)·D, the pair (u, σ) satisfies
    - (S1) Û(σ) = 0;
    - (S2) Q̂(2u) = −4·Q̂(u);
    - (S3) 126·(tD)′(2u)·Q̂(0) + 5·Q̂(2u) = 0;
    - with u ≠ 0, D(2u) ≠ 0, Û(2u) ≠ 0, Q̂(u) ≠ 0. The case of constant v_1 is "σ = ∞", with deg Û ≤ 3.
    - Then c_6 and c_7 are the two other roots of the cubic x·Q − P, and c_8 solves a linear equation.
  - **[NEEDS COMPUTATION]** Script CH decides the system. **[CONJECTURE]** It has no admissible solution; the only evidence is the count, three equations against two unknowns.
  - **Still open in (Xaκ7): γ = 0**, that is, e ∈ {8, 9, 10} at node 0, call it (Xaκ7-0). There (S1) and (S3) hold but (S2) is not proved, so a one-parameter family in u remains before rows 8 and above.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | **empty: proof + exact computation** | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | **empty** | 71A, 72A; BW |
| same, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A; BZ |
| same, case (a), μ on two nodes | empty: proof | 78A, 78B |
| same, case (a), κ = 0 | **empty** | 76A, 77A; CB |
| same, (Xaκ4) | **empty** | 78C–80A; CD, CE, CG |
| same, (Xaκ7), γ ≠ 0 | **2 unknowns, 3 equations; CH pending** | 81.1, 82.1, 82.2, 83.1, 83A, 83B |
| same, (Xaκ7-0), γ = 0 | open: (S1), (S3), the lock; one free parameter before row 8 | 83.1, 83B |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Also established.**
- **[CHECKED]** The row equations (E_0), (E2), (E_1) of 80.1 are re-derived from rows 3 to 5, with π, P, G_1, ν and R as in Script CG (section 3.1). Appendix 3 quotes them but does not show them.
- **[PROOF]** Remark 83.2: wherever cD(c) ∈ D_5, the vector I(c) with I(t) = ∫_0^t sD(s)ds lies in D_6. In (Xaκ7) this gives eight generators against dim D_6 ≤ 7.

**Where 12 stages is used.** Through dim 𝒩 = 3 (the twin functional) and dim N_5 = 2 (which makes cD(c) a defect).

**Resting on.** Cited and not visible to me: 13A, 27A, 31A, 42B, 49A, 76.1, 78A, 80.1 (I re-derived its formulas but not its proof that the commutator defect vanishes), and Fang's Lemma 6.

**Agenda.**
- R: settled through session 82.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with session 82's 3.4 and this table. Reissue planned for the last two sessions.

**Plan** (about 18 sessions left).
- 84: (Xaκ7-0); the lock in Z′ = T = {2, t}.
- 85–86: Z = {1, 2}; |Z′| = 4, 5, 6.
- 87–89: M = 1 with m = 1.
- 90–92: L-L2, L-K, L-M1m3.
- 93–95: F.
- 96–97: H.
- 98–99: G.

**Where session 84 should start.**
1. Referee 83.1 and 83A, hardest at the node-γ bookkeeping (which stages at node γ carry Δ_2) and the identity (★).
2. (Xaκ7-0): e at node 0 with q_e ≠ 0. Use (★), which reads κμ_4(q_4 − Q(2u))(q_4 − q_5)/(2u) + Δ_2(e)·q_e·(q_e − Q(0)) = 0, with row e of (E_0) (ζ_e = −u²·Y_e) and the fold of the class {1, e} from 79.
3. Carry the lock (Δ_2·(c^k q) = 0 for k ≤ 3, Δ_2·q² = 0) to Z′ = T and Z = {1, 2}.

```json
{"session": 83, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, residual (Xak7) (M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0, mu = b*q on seven nodes). Session 82 refereed: 82.1, 82.2, 82.3 stand (82.1 needs 'stages 1, 12 outside supp Lambda' stated; 82.3's condition (B1) is automatic on every six-node degree-8 rule containing 0, 2u, 1, which explains Script CG's finding). Appendix 4 entered: L-W4, |Z'| = 3, case (a) with kappa = 0, and (Xak4) are empty. New, hand proofs: Lemma 83.1 (cubic lock): q = Q(c) with Q a cubic on the simple weighted stages, and U + kappa v_1 Q = 0 identically, U the explicit quartic of 82.1; Theorem 83A: if c_e != 0 then q_5 = 0 and q = Q(c) on stages 3, 4, 6..11 (from Delta_2.(q*q) = 0); Corollary 83B: (u, sigma) with Qhat = Uhat/(t - sigma) must satisfy Uhat(sigma) = 0, Qhat(2u) = -4 Qhat(u), 126 (tD)'(2u) Qhat(0) + 5 Qhat(2u) = 0: three equations, two unknowns; Script CH decides (outcome unknown). Then c_6, c_7 are roots of an explicit cubic and c_8 of a linear equation. Remaining in (Xak7): c_e = 0 (e in {8,9,10}), residual (Xak7-0), where the second equation is not proved. Open for c_12 = 1: (Xak7) pending CH, (Xak7-0), Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 82", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty (BU); L-alpha3Z, M = 0: |Z'| = 3 empty (BW); Z' = {2,e}: case (b) empty, case (a) empty for kappa = 0 (CB) and for (Xak4) (CD, CE, CG); (Xak7) with c_e != 0 reduced to 3 equations in 2 unknowns (83B; CH pending); (Xak7-0) open; open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 83.1/83A; (Xak7-0); the cubic lock in Z' = T = {2,t} and Z = {1,2}",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 82.1 [CHECKED].**
- Pairing Λ with g(c), g ∈ P_4, gives ∫Ug = δ·g(a) − ε·g(0), so U = δ·K_4(·, a) − ε·K_4(·, 0).
- K_4(·, 0) is orthogonal to tP_3, so it is a multiple of D, and K_4(0, 0) = 25 = 630·D(0).
- K_4(1, 0) = 1 − 3 + 5 − 7 + 9 = 5, and K_4(1, a) = K(1 − a) by P_k*(1 − a) = (−1)^k·P_k*(a).
- Stage 12 gives δ·K(1 − a) = 5ε. Stage 1 gives b_1·δ·(K(a) − 5K(1 − a)) + ε = 0.
- The bracket is nonzero: D(1 − t) has t³-coefficient −16/9, not −20/9, and D is irreducible (BL).
- One precision: the two stage equations need Λ_1 = Λ_12 = 0, so stages 1 and 12 must lie outside supp Λ. This holds in every use (Λ sits on stages 4 and 5).

**Proposition 82.2 [CHECKED].**
- (a) For a zero-weight stage 11, D(1) gives a_{12,11} = 0 and Δ_2(11) = 0, so e ≤ 10. For the weighted stage 11, Δ_2(11) = b_11(1 − c_11)²/2.
- (b) γ·Δ_2(1) = 0. Δ_2 kills P_6(c) on eight node values, so its node sums are κm_0/Π_8′.
- (c), (d), (e) follow from 82.1 with ρ = v(c)∘Δ_2, ρ_1 = v(0)·Δ_2(1) = 0.
- The count in its remark is superseded by section 3 below: the conditions Δ_2·(c^k q) = 0 and Δ_2·(q∘q) = 0 were not used there.

**Corollary 82.3 [CHECKED], and why (B1) is automatic [PROOF].** Let β be the weights of a degree-8 rule on six nodes containing 0, a and 1. Take U as in 82.1 with δ = 1.
- For g ∈ P_4: Σ_n β_n·U(n)·g(n) = ∫Ug = g(a) − ε·g(0).
- So the measure with masses β_n·U(n) − [n = a] + ε·[n = 0] on six points kills P_4, and is k/ω′(n) for one constant k.
- At n = 1 its mass is β_1·U(1) = 0, so k = 0.
- At n = 0 this reads β_0·U(0) + ε = 0, which is β_0 = B(a/2).

So (B1) is implied by the three quadrature equations. The emptiness of (Xaκ4) rests on tests (I) and (II), as Appendix 4 says.

## 3. Work

Setting and notation as in 81.1 and 82.2: x = c_2, u = c_3, c_4 = c_5 = 2u, q = Ae_2, Y = x·q, γ = c_e, (c − γ)∘Δ_2 = κμ, κ ≠ 0. Π_7 is the node polynomial of the seven μ-nodes, with node sums of μ equal to m_0/Π_7′, m_0 ≠ 0, and Π_8 = (t − γ)Π_7. "Simple" means a stage of W other than 4 and 5.

### 3.1 The row equations, re-derived [CHECKED]

For a row i ≥ 3 write S(g) = Σ_{j ≥ 6} a_ij·g(c_j).
- **Rows 3 to 5.** With D_4 = span(e_2, q, cq):
  - Y_3 = u²/2, Y_4 = −2u², a_43 = 4u;
  - Aq = (u − c)q;
  - Ac² = c³/3 + (x − 2u/3)Y and Ac³ = c⁴/4 + (x² − u² + uc/2)Y on stages ≥ 3.
- **(E_0).** With π = t(t − u)(t − 2u) and P = t²(2u − t)/(2u): S(π) = ζ := (u/2)(c − 2u)(Y − P(c)).
- **(E2).** For v = π(c) − π(x)e_2 one has Av = ζ. The commutator defect X(v) = A(ζ + c∘v) − c∘ζ lies in D_5 and vanishes (80.1), so S(ζ) + S(tπ) = cζ.
- **(E_1).** With d_5 ∈ span(e_2, qP_2(c), cD(c)): S(tπ) = G_1(c) + ν·cD(c) + (c − 2u)λ(c)·Y, with G_1 = t⁵/5 − 3ut⁴/4 + 2u²t³/3 and λ linear.
  - Rows 4 and 5 (Y_4 ≠ Y_5, empty left sides) give G_1(2u) + 2uν·D(2u) = 0.
  - G_1(2u) = −4u⁵/15, so D(2u) ≠ 0 and ν = 2u⁴/(15D(2u)).

These agree with the formulas inside Script CG. Write N = G_1 + ν·tD and Θ = N + (t − 2u)λP.

### 3.2 Lemma 83.1 (cubic lock) [PROOF, given 81.1, 82.2(b)]

**Statement.** In (Xaκ7) there is a polynomial Q of degree ≤ 3 with:
- (a) q_i = Q(c_i) at every simple stage.
- (b) If e ≠ 4: μ_4q_4 + μ_5q_5 = (μ_4 + μ_5)·Q(2u).
- (c) Δ_2(e)·q_e = κm_0·Q(γ)/Π_7(γ).
- (d) U + κ·v_1·Q ≡ 0, with U and v_1 as in 81.1(e) and 82.1. So v_1 ≠ 0, Q ≠ 0, and Q = −U/(κv_1).

**Proof.**
- Δ_2 annihilates E_6, and c^k∘q ∈ E_{3+k}. So Σ_i Δ_2(i)·q_i·c_i^k = 0 for k ≤ 3.
- Off node γ, Δ_2(i) = κμ_i/(c_i − γ).
- At node γ the only stage with Δ_2(i)·q_i ≠ 0 is e:
  - stages 1, 2, 12 have q = 0;
  - no stage of W sits at γ when e ≠ 4 (81.1(a));
  - for e = 4, stage 5 has q_5 = 0.
- So the measure M with M_n = κ·(Σ_{c_i = n} μ_iq_i)/(n − γ) at the seven μ-nodes and M_γ = Δ_2(e)·q_e kills P_3 on eight points. Hence M = w/Π_8′ with deg w ≤ 3.
- At a simple node, M_n = κm_0·q_n/Π_8′(n). So q_n = Q(n) with Q = w/(κm_0). This is (a); (b) and (c) are M at 2u and at γ.
- (d): by 81.1(e), U(c_i) + κ·v_1(c_i)·q_i = 0 at the simple stages. There are six of them (seven if e = 4), with distinct nodes. So the polynomial U + κv_1Q, of degree ≤ 4, vanishes identically. U ≠ 0 because U(0) = δ·(K(2u) − 5K(1 − 2u)) ≠ 0 (82.1). ∎

### 3.3 Theorem 83A [PROOF, given 83.1, 82.2(b)]

**Statement.** In (Xaκ7) with γ ≠ 0: q_e = Q(γ), q_4 = Q(2u) and q_5 = 0. Hence q_i = Q(c_i) for every i ∈ {3, 4, 6, …, 11}, and U(2u) ≠ 0.

**Proof.**
- **Δ_2 at node γ.** Δ_2(2) = 0 because e_2 ∈ E_2. Δ_2(12) = 0. Δ_2(1) = 0 because γ ≠ 0 (82.2(b)).
- **Second moment.** q∘q ∈ E_6, so Σ_i Δ_2(i)·q_i² = 0. Also Σ_n Q(n)²/Π_8′(n) = 0 over the eight nodes, since deg Q² ≤ 6.
- **Case e ∉ {4, 5}.**
  - No W-stage is at γ, so Δ_2(e) is the whole node sum κm_0/Π_7(γ), and (c) gives q_e = Q(γ).
  - Subtracting the two sums, the simple nodes and γ cancel. With (b) and d_i = q_i − Q(2u) this leaves μ_4d_4² + μ_5d_5² = 0 and μ_4d_4 + μ_5d_5 = 0.
  - So **(★)** μ_4·d_4·(q_4 − q_5) = 0.
  - Since μ_4 ≠ 0 and q_4 ≠ q_5, d_4 = 0. Then μ_5d_5 = 0 with d_5 = q_5 − q_4 ≠ 0, so μ_5 = 0 and q_5 = 0.
- **Case e = 4.** q_5 = 0 by 81.1(a). The seven simple nodes cancel, leaving Δ_2(4)·q_4² = κm_0·Q(2u)²/Π_7(2u). By (c) the right side is Δ_2(4)·q_4·Q(2u). So q_4 = Q(2u).
- **U(2u) ≠ 0.** Stage 5 of the twin identity reads −q_4 = b_5·U(2u), since q_5 = 0 (and v(γ) = 0 when e = 4). ∎

**Where γ = 0 fails.** Stage 1 may then carry Δ_2, so (c) no longer gives q_e = Q(0), and (★) keeps the extra term Δ_2(e)·q_e·(q_e − Q(0)).

### 3.4 Corollary 83B: the system [PROOF, given 83A, 81.1(b), (c), 78A]

Let γ ≠ 0. Put Û = U/δ = K_4(·, 2u) − 79380·D(1 − 2u)·D. It depends on u alone, Û(1) = 0, and Û ≡ 0 at u = 0.

- **The cubic.** By 83.1(d), x·Q = k̂·Û/v̂ with v̂ = t − σ (so Û(σ) = 0), or v̂ = 1 with deg Û ≤ 3 ("σ = ∞"). This is **(S1)**.
- **(S2).** x·Q(u) = Y_3 = u²/2 and x·Q(2u) = Y_4 = −2u² give Q̂(2u) = −4·Q̂(u) for Q̂ = Û/v̂, with Q̂(u) ≠ 0.
- **Nodes 6 and 7.** Y_6 = P(c_6) (78A) and Y_7 = P(c_7) (81.1(b)), and both stages lie on the cubic.
  - So Ξ := x·Q − P vanishes at the distinct points u, c_6, c_7.
  - Ξ(2u) = −2u² ≠ 0, so Ξ has degree exactly 3.
  - **c_6 and c_7 are the roots of Ξ/(t − u).**
- **(S3).** By 81.1(c), Θ vanishes at 0, u, 2u, c_6, c_7 and deg Θ ≤ 5, so Θ = θ′·t(t − 2u)·Ξ with θ′ ≠ 0.
  - Divide by t(t − 2u). With W_0 = N/(t(t − 2u)), a cubic: W_0 − λ·t(t − 2u)/(2u) = θ′Ξ.
  - At t = 0 and t = 2u: W_0(0) = θ′·x·Q(0) and W_0(2u) = θ′·x·Q(2u).
  - W_0(0) = −5ν/(252u). W_0(2u) = ν·(tD)′(2u)/(2u), because G_1′ = t²(t − u)(t − 2u) vanishes at 2u.
  - Eliminating θ′: 126·(tD)′(2u)·Q̂(0) + 5·Q̂(2u) = 0. This does not use (S2).
  - With (S2) it reads x·Q(0) = 5u²/(63·(tD)′(2u)).
- **Row 8.** Stage 8 is on the cubic, so ρ_8 = Ξ(c_8) ≠ 0. Then 81.1(d) with Θ = θ′t(t − 2u)Ξ gives λ(c_8) = (u/2 − θ′)·c_8, where λ = 2u(W_0 − θ′Ξ)/(t(t − 2u)). This is one linear equation for c_8. ∎

**Count.** (u, σ): two unknowns, three equations. A solution fixes c_6, c_7, c_8, the cubic and ν. The remaining nodes then face the rows from 9 up, b_1 = B(u) and 82.2(a).

### 3.5 Remark 83.2 [PROOF for the membership; SKETCH for the rest]

- If cD(c) ∈ D_5, then A(cD(c)) ∈ D_6. Also A(cD(c)) = I(c) + (a combination of d_2, …, d_6). So I(c) ∈ D_6, with I(t) = ∫_0^t sD(s)ds.
- I vanishes at 0 and 1 and is orthogonal to P_2.
- In (Xaκ7), span(e_2, qP_3(c), cD(c), c²D(c), I(c)) has eight generators inside D_6, and dim D_6 ≤ 7 by Theorem S.
- The relation is c(c − 2u)·(κ·v_1(c)∘q + U(c)) ∈ ℝe_2, since t(t − 2u)U is orthogonal to P_2 and vanishes at 0 and 1.
- So the D_6 bound carries the same information as the twin functional. No new equation comes from it.

## 4. Computations to run

**Script CH (session 83).**

*Purpose.*
- Part A checks, exactly, the algebra used in 3.1 and 3.4: the properties of Û; N(2u) = 0 and the values W_0(0), W_0(2u); and, on a synthetic rational example, that (S3) makes Θ divisible by t(t − 2u)Ξ with a linear λ.
- Part C decides the system (S1), (S2), (S3) of Corollary 83B.
  - Exact: the resultants in σ and their gcd in ℚ[u]; the gcd test for σ = ∞.
  - 45 to 55 digits: the test of each real root of the gcd against all three equations and the admissibility conditions u ≠ 0, D(2u) ≠ 0, Û(2u) ≠ 0, (tD)′(2u) ≠ 0, Q̂(u) ≠ 0.

*Confirms.* ALL PASS: no admissible real (u, σ) exists, finite or infinite, so (Xaκ7) with c_e ≠ 0 is empty, given 81.1, 82.1, 83.1, 83A, 83B.

*Refutes.*
- A FAIL in Part A reopens 3.1 or 3.4.
- A FAIL in C0 means a resultant vanishes identically: the system is degenerate and must be re-read.
- A "SURVIVOR" line is a candidate (u, σ). The script prints its c_6 and c_7; continue with row 8 and b_1 = B(u).
- A FAIL in C1 with only inadmissible roots (the script prints the gcd) is to be inspected by hand.

*Expected time.* Under two minutes.

```python
import sympy as sp
from mpmath import mp, mpf

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s = sp.symbols('t u s')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))

# ---- Part A
a = 2*u
Uh = sp.expand(K4(t, a) - 126*D(1 - a)*630*D(t))
out("A1 Uhat(1) = 0 and Uhat = 0 at u = 0",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Uh.subs(u, 0)) == 0)
out("A2 int Uhat t^k = (2u)^k - 126 D(1-2u) [k=0], k = 0..4",
    all(sp.expand(sp.integrate(Uh*t**k, (t, 0, 1)) - a**k
                  + (126*D(1 - a) if k == 0 else 0)) == 0 for k in range(5)))
Ut = sp.expand(sp.cancel(Uh/u))
out("A2b Uhat/u is a polynomial", sp.Poly(Ut, t, u) is not None)

G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
nu = 2*u**4/(15*D(2*u))
N = G1 + nu*t*D(t)
tDp = sp.expand(sp.diff(t*D(t), t).subs(t, 2*u))
W0 = sp.cancel(N/(t*(t - 2*u)))
out("A3 N(2u) = 0, W0(0) = -5nu/(252u), W0(2u) = nu (tD)'(2u)/(2u)",
    sp.simplify(N.subs(t, 2*u)) == 0
    and sp.simplify(W0.subs(t, 0) + 5*nu/(252*u)) == 0
    and sp.simplify(W0.subs(t, 2*u) - nu*tDp/(2*u)) == 0)

# synthetic example: u = 1/3, a cubic xQ with xQ(u) = u^2/2 and (S3)
u0 = R(1, 3)
q0, q1 = sp.symbols('q0 q1')
xQ = q0 + q1*t + R(1, 2)*t**2 + t**3
W0n = sp.cancel(W0.subs(u, u0))
sol = sp.solve([xQ.subs(t, u0) - u0**2/2,
                W0n.subs(t, 0)*xQ.subs(t, 2*u0) - W0n.subs(t, 2*u0)*q0], [q0, q1], dict=True)[0]
xQn = xQ.subs(sol)
Pn = t**2*(2*u0 - t)/(2*u0)
Xi = sp.expand(xQn - Pn)
th = W0n.subs(t, 2*u0)/xQn.subs(t, 2*u0)
lam = sp.cancel(2*u0*(W0n - th*Xi)/(t*(t - 2*u0)))
Theta = sp.expand(N.subs(u, u0) + (t - 2*u0)*lam*Pn)
out("A4 (S3) => lambda linear, Theta = theta' t (t-2u) Xi, Xi(u) = 0",
    sp.Poly(lam, t).degree() <= 1
    and sp.expand(Theta - th*t*(t - 2*u0)*Xi) == 0 and Xi.subs(t, u0) == 0)

# ---- Part C: the system (S1), (S2), (S3)
E1 = sp.expand(Ut.subs(t, s))
Q = sp.expand(sp.cancel((Ut - E1)/(t - s)))
Q0, Qu, Q2 = [sp.expand(Q.subs(t, v)) for v in (0, u, 2*u)]
E2 = sp.expand(Q2 + 4*Qu)
E3 = sp.expand(126*tDp*Q0 + 5*Q2)
r12 = sp.Poly(sp.resultant(E1, E2, s), u)
r13 = sp.Poly(sp.resultant(E1, E3, s), u)
out("C0 the resultants in sigma are not identically zero", not r12.is_zero and not r13.is_zero)
g = sp.gcd(r12, r13)
print("degrees of r12, r13, gcd:", r12.degree(), r13.degree(), g.degree(), flush=True)
print("gcd (factored):", sp.factor(g.as_expr()), flush=True)

fE2 = sp.lambdify((s, u), E2, 'mpmath')
fE3 = sp.lambdify((s, u), E3, 'mpmath')
fQu = sp.lambdify((s, u), Qu, 'mpmath')
fU2 = sp.lambdify(u, sp.expand(Ut.subs(t, 2*u)), 'mpmath')
fD2 = sp.lambdify(u, D(2*u), 'mpmath')
ftD = sp.lambdify(u, tDp, 'mpmath')
tol, small = mpf('1e-25'), mpf('1e-18')
roots = []
if g.degree() > 0:
    for f, _ in sp.factor_list(g.as_expr(), u)[1]:
        for r in sp.Poly(f, u).real_roots():
            roots.append(mpf(str(sp.N(r, 55))))
cands = []
for uu in roots:
    adm_u = min(abs(uu), abs(fD2(uu)), abs(fU2(uu)), abs(ftD(uu))) > small
    uf = sp.Float(mp.nstr(uu, 55), 55)
    p1 = sp.Poly(E1.subs(u, uf), s)
    for sr in p1.nroots(n=45, maxsteps=500):
        if abs(sp.im(sr)) > sp.Float('1e-30'):
            continue
        ss = mpf(str(sp.re(sr)))
        v2, v3 = abs(fE2(ss, uu)), abs(fE3(ss, uu))
        adm = adm_u and abs(fQu(ss, uu)) > small
        print("u =", mp.nstr(uu, 20), " sigma =", mp.nstr(ss, 20), " |E2| =", mp.nstr(v2, 5),
              " |E3| =", mp.nstr(v3, 5), " admissible:", adm, flush=True)
        if max(v2, v3) < tol and adm:
            cands.append((uu, ss))
            sf = sp.Float(mp.nstr(ss, 50), 50)
            Qn = Q.subs({u: uf, s: sf})
            kh = uf**2/(2*Qn.subs(t, uf))
            Xin = sp.Poly(sp.expand(kh*Qn - t**2*(2*uf - t)/(2*uf)), t)
            print("   SURVIVOR: roots of Xi (u, c_6, c_7):", Xin.nroots(n=30), flush=True)

U4 = sp.Poly(Ut, t).coeff_monomial(t**4)
Ei2 = sp.expand(Ut.subs(t, 2*u) + 4*Ut.subs(t, u))
Ei3 = sp.expand(126*tDp*Ut.subs(t, 0) + 5*Ut.subs(t, 2*u))
ginf = sp.gcd(sp.gcd(sp.Poly(U4, u), sp.Poly(Ei2, u)), sp.Poly(Ei3, u))
print("sigma = infinity: gcd(U4, S2, S3) =", ginf.as_expr(), flush=True)
out("C1 sigma = infinity: the three polynomials in u have constant gcd (exact)", ginf.degree() == 0)
print("RESULT: real roots of the gcd:", len(roots), "; admissible (u, sigma) passing S1, S2, S3:",
      len(cands), " [gcd exact; root tests at 45-55 digits]", flush=True)
out("C2 no admissible real (u, sigma) with finite sigma satisfies (S1), (S2), (S3)", len(cands) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 84, 2026-12-16 09:14, 13 min -->

## 1. STATE

**Headline.** Nothing was run. One new hand result collapses the residual (Xaκ7) to one-variable equations in u = c_3: the root σ of session 83's system is forced to be 1. Script CI decides most of (Xaκ7) by exact gcds; its outcome is unknown.

- **R.** 83.1, 83A and 83B are re-derived and stand. One count in session 83 is wrong: in (Xaκ7-0) the equations (S1), (S3) are two equations in the two unknowns (u, σ), so no free parameter remains ([ERROR], no consequence).
- **E, leaf L-α3Z, residual (Xaκ7)** (M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a), κ ≠ 0, μ = b∘q on seven nodes, γ = c_e).
  - **Lemma 84.1 (quadrature lock) [PROOF].** If a defect w ∈ D_j equals Q(c) on every weighted stage outside a set X, with deg Q ≤ d, then ∫Qg = Σ_{i∈X} b_i(Q(c_i) − w_i)g(c_i) for deg g ≤ 8 − max(j, d).
  - **Theorem 84A [PROOF, given 83.1, 82.1].** In all of (Xaκ7), for every γ:
    - 2u ≠ 1, and Q is orthogonal to t(t − 1)(t − 2u)·P_2;
    - that space of cubics is one-dimensional for every u and contains Û/(t − 1);
    - so **Q = k·Q̂_1 with Q̂_1 = Û/(t − 1), and v_1 is a multiple of t − 1** (σ = 1);
    - (S1) is then automatic, and (S3) becomes E3(u) := 126·(tD)′(2u)·Q̂_1(0) + 5·Q̂_1(2u) = 0;
    - E3 is not the zero polynomial: E3(1/4) = −225/16 by hand.
  - **Corollary 84B [PROOF, given 83A, 84A].**
    - If γ ≠ 0, or γ = 0 with q_5 = 0: also E2(u) := Q̂_1(2u) + 4·Q̂_1(u) = 0. One unknown, two equations.
    - If γ = 0: q_5 = 0 ⇔ Δ_2(1) = 0, by the identity (★″) of 3.3.
    - If γ = 0 and e = 8: also E4(u) := (1 − 24u)·Q̂_1(0) − 2u·Q̂_1′(0) = 0. One unknown, two equations, for q_5 = 0 and q_5 ≠ 0 alike.
  - **Remaining residual (Xaκ7-0B):** γ = 0, q_5 ≠ 0, Δ_2(1) ≠ 0, e ∈ {9, 10}. u is a real root of E3 (finitely many), and c_6, c_7, c_8 are explicit in u. Proposition 84C frames the rest: two unknown nodes against two weight equations, then a linear system for the entries of A.
  - **[NEEDS COMPUTATION]** Script CI. **[CONJECTURE]** gcd(E2, E3) and gcd(E3, E4) are constant; the only evidence is the count.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A; BZ |
| same, case (a), μ on two nodes; κ = 0; (Xaκ4) | empty | 76A–80A; CB, CD, CE, CG |
| same, (Xaκ7), γ ≠ 0 | **1 unknown, 2 equations (E2, E3); CI pending (CH is the older form)** | 81.1–83B, 84A, 84B |
| same, (Xaκ7), γ = 0, q_5 = 0 | **the same two equations; CI pending** | 84B |
| same, (Xaκ7), γ = 0, e = 8 | **1 unknown, 2 equations (E3, E4); CI pending** | 81.1(d), 84B |
| same, (Xaκ7-0B): γ = 0, q_5 ≠ 0, e ∈ {9,10} | **open: finitely many u; nodes and A framed (84C)** | 84A–84C |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Where 12 stages is used.** Through dim 𝒩 = 3 (the twin functional of 81.1(e)) and dim N_5 = 2.

**Resting on.** Cited and not visible to me: 13A, 27A, 31A, 42B, 49A, 76.1, 78A, 80.1's proof that the commutator defect vanishes, and Fang's Lemma 6. Re-derived here: (E_0) and the part of (E_1) that 84A uses.

**Agenda.**
- R: settled through session 83.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with session 82's 3.4 and this table. Reissue in the last two sessions.

**Plan** (about 17 sessions left).
- 85: (Xaκ7-0B), by the deciding script of 84C; Lemma 84.1 in Z′ = T = {2, t}.
- 86–87: Z = {1, 2}; |Z′| = 4, 5, 6.
- 88–90: M = 1 with m = 1.
- 91–93: L-L2, L-K, L-M1m3.
- 94–96: F.
- 97: H.
- 98–99: G.

**Where session 85 should start.**
1. Referee 84.1 and 84A. Check hardest the dimension argument (rank 3 for every u) and the use of 83.1(a) at every simple weighted stage.
2. (Xaκ7-0B): write the script of 84C.
   - For each real root u of E3, solve the two weight equations (W0), (W1) for the two unknown simple nodes.
   - Take Y_5 from b_4 + b_5 = w_{2u}.
   - Test the linear system for a_ij (i ≥ 8, j ≥ 6): rows (E_0), (E2), (E_1), with the columns of D(1) and of Δ_2.
   - The column equations need a_i1, …, a_i5 written through a_ij with j ≥ 6; derive this first.
3. Try Lemma 84.1 with w = q in Z′ = T and in Z = {1, 2}: wherever q is a cubic of the node off a small set, the cubic is fixed by u alone.

```json
{"session": 84, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, residual (Xak7) (M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0, mu = b*q on seven nodes). Session 83 refereed: 83.1, 83A, 83B stand; one count wrong (in (Xak7-0) the equations (S1),(S3) leave no free parameter). New, hand proofs: Lemma 84.1 (quadrature lock): a defect equal to Q(c) on the weighted stages off a set X gives int Q g = sum over X of b_i (Q(c_i) - w_i) g(c_i). Theorem 84A: in all of (Xak7), 2u != 1, Q is orthogonal to t(t-1)(t-2u)P_2, that space is one-dimensional, so Q = k Uhat/(t-1) and sigma = 1: session 83's system collapses to polynomials in u alone, E3(u) = 0 always (E3(1/4) = -225/16, not identically zero) and E2(u) = 0 when c_e != 0 or (c_e = 0 and q_5 = 0). Corollary 84B: for c_e = 0, q_5 = 0 iff Delta_2(1) = 0; for e = 8 the extra equation E4(u) = (1-24u)Q1(0) - 2u Q1'(0) = 0. Script CI decides c_e != 0, (c_e = 0, q_5 = 0) and e = 8 by exact gcds and lists the real roots of E3 with c_6, c_7, c_8 (outcome unknown). Remaining in (Xak7): residual (Xak7-0B): c_e = 0, q_5 != 0, Delta_2(1) != 0, e in {9,10}, finitely many u; framed by Proposition 84C (two unknown nodes against two weight equations, then a linear system for A). Open for c_12 = 1: (Xak7) pending CI, (Xak7-0B), Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 83", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e}: case (b) empty, case (a) empty for kappa = 0 and (Xak4); (Xak7) reduced to univariate gcd tests (84A, 84B; CI pending) except (Xak7-0B) (c_e = 0, q_5 != 0, e in {9,10}), finitely many u, framed (84C); open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 84A; (Xak7-0B) by the deciding script of 84C; Lemma 84.1 in Z' = T = {2,t} and Z = {1,2}",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 83.1 [CHECKED].**
- Δ_2 kills c^k∘q for k ≤ 3 (degree ≤ 6).
- Off node γ, Δ_2(i) = κb_iq_i/(c_i − γ). At node γ only stage e has Δ_2·q ≠ 0: q_1 = q_2 = q_12 = 0, no W-stage sits at γ for e ≠ 4, and q_5 = 0 for e = 4.
- A measure on eight points that kills P_3 is w/Π_8′ with deg w ≤ 3, and b_iq_i = m_0/Π_7′(c_i) at a simple stage. This gives (a), (b), (c).
- (d): U + κv_1Q has degree ≤ 4 and at least six roots.

**Theorem 83A [CHECKED].**
- For γ ≠ 0 the node sum of Δ_2 at γ is Δ_2(e) alone, so q_e = Q(γ).
- Subtracting Σ Q²/Π_8′ = 0 from Δ_2·q² = 0 leaves μ_4d_4² + μ_5d_5² = 0 with μ_4d_4 + μ_5d_5 = 0, hence μ_4d_4(q_4 − q_5) = 0.
- μ_4 = b_4q_4 ≠ 0 because Y_4 = −2u². So d_4 = 0, then q_5 = 0.
- For e = 4 the argument uses only (c), not the node sum; this matters because Δ_2(5) is not fixed by (c − γ)Δ_2 = κμ there. Correct as written.

**Corollary 83B [CHECKED].**
- I re-derived (E_0) from Ac³ = c⁴/4 + (x² − u² + uc/2)Y, and the form of (E_1) from rows 3 to 7.
- I re-derived W_0(0) = −5ν/(252u) and W_0(2u) = ν(tD)′(2u)/(2u).
- (S3) does not use q_4 = Q(2u). It needs only Ξ ≢ 0, which holds whenever Q(0) ≠ 0.

**[ERROR], minor.** Session 83's STATE says that in (Xaκ7-0) "a one-parameter family in u remains". (S1) and (S3) are two equations in (u, σ), so the set is finite unless degenerate. Theorem 84A replaces the count.

**Script CH.** It stays valid. Its E1 has the factor s − 1 because Û(1) ≡ 0, so its resultants contain E2(1, u) and E3(1, u). By 84A every true solution has σ = 1, so CH and Part B of CI must agree.

## 3. Work

Notation as in 81.1, 82.1 and session 83. a = 2u; Û = K_4(·, a) − 79380·D(1 − a)·D. On P_4, ∫Ûg = g(a) − ε̂·g(0) with ε̂ = 126·D(1 − a). Û(1) = 0. U = δÛ with δ = q_5 − q_4 ≠ 0. Û(0) ≠ 0 in any configuration (82.1).

### 3.1 Lemma 84.1 (quadrature lock) [PROOF]

**Statement.** Let w ∈ D_j and let Q be a polynomial of degree ≤ d. Suppose w_i = Q(c_i) at every weighted stage outside a set X. Then for every g with deg g ≤ 8 − max(j, d):

∫_0^1 Qg = Σ_{i∈X} b_i·(Q(c_i) − w_i)·g(c_i).

**Proof.** b·(Qg)(c) = ∫Qg by the quadrature conditions, since deg Qg ≤ 8. b·(w∘g(c)) = 0, since w∘g(c) is a defect of degree ≤ 8. Subtract; the stages outside X cancel. ∎

**In (Xaκ7).** Take w = q ∈ D_3 and Q the cubic of 83.1. By 83.1(a) the weighted stages with q ≠ Q(c) lie in {1, 4, 5, 12}, and q_1 = q_12 = 0. So for every g ∈ P_5:

**(♦)** ∫Qg = b_1Q(0)·g(0) + b_12Q(1)·g(1) + β·g(2u), with β = −(b_4d_4 + b_5d_5) and d_i = q_i − Q(2u).

### 3.2 Theorem 84A [PROOF, given 83.1, 82.1]

**Statement.** In (Xaκ7), for every γ:
- (a) 2u ≠ 1.
- (b) Q = k·Q̂_1 with Q̂_1 = Û/(t − 1) and k ≠ 0, and v_1 = −δ(t − 1)/(κk).
- (c) E3(u) = 126·(tD)′(2u)·Q̂_1(0) + 5·Q̂_1(2u) = 0.

**Proof.**
- **(a).** If 2u = 1, (♦) gives ∫Q·t(t − 1)h = 0 for all h ∈ P_3. Taking h = Q gives ∫t(t − 1)Q² = 0, so Q = 0. That contradicts 83.1(d).
- **The space.** Put ω = t(t − 1)(t − 2u). By (♦), Q lies in 𝒞 = {cubics R with ∫Rωh = 0 for all h ∈ P_2}.
- **dim 𝒞 = 1 for every u.** dim 𝒞 ≥ 4 − 3 = 1. Equality fails only if some h ≠ 0 in P_2 has ωh ⊥ P_3. Then ωh = αP_4* + βP_5* (shifted Legendre polynomials). Its values at 0 and 1 are α − β and α + β, and both vanish. So α = β = 0 and h = 0.
- **Q̂_1 ∈ 𝒞.** Û(1) = 0, so Q̂_1 is a cubic. ∫Q̂_1ωh = ∫Û·t(t − 2u)h, and t(t − 2u)h has degree ≤ 4 and vanishes at 0 and 2u. So the integral is 0. Q̂_1 ≠ 0 because Û(0) ≠ 0.
- **(b).** Hence Q = kQ̂_1. Then 83.1(d) reads δÛ = −κv_1·kÛ/(t − 1), which gives v_1.
- **(c).** Q(0) = −kÛ(0) ≠ 0, so Ξ = xQ − P is not zero (P(0) = 0). Ξ vanishes at the distinct points u, c_6, c_7, so it has degree 3. Then Θ = θ′t(t − 2u)Ξ, and (S3) holds as in 83B. Insert Q = kQ̂_1. ∎

**Consistency with the twin functional [CHECKED].** Write g = g(1) + (t − 1)g_1. Then ∫Q̂_1g = ε̂·g(0) + g(2u)/(2u − 1) + g(1)·(∫Q̂_1 − 1/(2u − 1) − ε̂). Comparing with (♦):
- b_1 = −ε̂/Û(0) = B(u), which is 82.1 again;
- β = k/(2u − 1), which agrees with the twin identity at stages 4 and 5 (3.3);
- b_12·Q̂_1(1) = ∫Q̂_1 − 1/(2u − 1) − ε̂, with Q̂_1(1) = Û′(1). Call this value β_12(u).

**Hand value.** At u = 1/4: D(1/2) = 1/336, (tD)′(1/2) = 5/336, Û(0) = −15/2, Û(1/2) = 45/16 and Û(1/4) = 225/128. So E3(1/4) = −225/16 and E2(1/4) = −15. Neither polynomial is zero. Script CI re-checks both values.

### 3.3 Corollary 84B [PROOF, given 83.1, 83A, 84A, 81.1(d)]

**Twin identity at stages 4 and 5** (e ≠ 4). With g_0 = κv_1(2u) = (q_4 − q_5)(2u − 1)/k ≠ 0:

q_5 = b_4·g_0·d_4 and −q_4 = b_5·g_0·d_5.

So μ_4d_4 = q_4q_5/g_0, and 83.1(b) holds automatically.

**(i) γ ≠ 0.** By 83A, q_4 = Q(2u). With q_3 = Q(u), Y_3 = u²/2 and Y_4 = −2u² this gives E2(u) = 0. Admissibility: u ≠ 0, 2u ≠ 1, D(2u) ≠ 0, Û(0) ≠ 0, Q̂_1(u) ≠ 0, Q̂_1(2u) ≠ 0.

**(ii) γ = 0** (e ∈ {8, 9, 10}, q_e ≠ 0). The identity (★) of session 83 becomes

**(★″)** κk·q_4q_5/(2u(2u − 1)) + q_e·Q(0)·Δ_2(1) = 0.

- It follows from g_0 above, 83.1(c), and the node sum Δ_2(1) + Δ_2(e) = κm_0/Π_7(0). The last two give Δ_2(e)(q_e − Q(0)) = Q(0)Δ_2(1).
- Q(0) ≠ 0, q_e ≠ 0 and q_4 ≠ 0. So **q_5 = 0 ⇔ Δ_2(1) = 0.**
- If q_5 = 0: d_4 = 0 from the twin identity, so q_4 = Q(2u) and E2(u) = 0 as in (i). Also q_e = Q(0).
- If q_5 ≠ 0: only E3 holds so far. This is (Xaκ7-0B) when e ∈ {9, 10}.

**(iii) γ = 0 and e = 8.** 81.1(d) gives λ(0) = 0.
- λ = 2u·F/(t(t − 2u)) with F = W_0 − θ′Ξ, so λ(0) = −F′(0).
- θ′ = W_0(0)/Ξ(0), Ξ(0) = xQ(0) and Ξ′(0) = xQ′(0), because P(0) = P′(0) = 0.
- W_0(0) = −νD(0)/(2u) and W_0′(0) = −ν(D′(0) + D(0)/(2u))/(2u), with D(0) = 5/126 and D′(0) = −10/21.
- So W_0′(0)Q̂_1(0) − W_0(0)Q̂_1′(0) = −(5ν/(504u²))·E4(u), with E4 = (1 − 24u)·Q̂_1(0) − 2u·Q̂_1′(0).
- Hence E4(u) = 0 together with E3(u) = 0, whether or not q_5 = 0. ∎

### 3.4 Proposition 84C: the frame of (Xaκ7-0B) [PROOF for (a) to (c); count for (d)]

Let γ = 0, q_5 ≠ 0, e ∈ {9, 10}, and let u be a real root of E3.
- **(a)** k̂ = xk = u²/(2Q̂_1(u)), and Y = k̂Q̂_1(c) on the simple stages. c_6 and c_7 are the roots of Ξ/(t − u) with Ξ = k̂Q̂_1 − P. Stage 8 is simple and c_8 = λ_0/(u/2 − θ′ − λ_1), where λ = λ_0 + λ_1t (83B).
- **(b)** Let n_1, n_2 be the nodes of the two simple stages among 9, 10, 11. If neither is 1, the weighted node values are 0, u, 2u, c_6, c_7, c_8, n_1, n_2, 1. The weights w are those of the nine-point interpolatory rule, and
  - (W0) w_0 = B(u);
  - (W1) w_1 = β_12(u).
  - Conversely (W0), (W1) and β = k/(2u − 1) give b·(c^kq) = 0 for k ≤ 5, by (♦) read backwards. So the μ-conditions add nothing further.
- **(c)** Y_5 is fixed by b_4 + b_5 = w_{2u}, with b_4 and b_5 from the twin identity. κ/x is fixed by Δ_2(11) = b_11(1 − c_11)²/2. Then Δ_2(1), Δ_2(e) and Y_e follow from (★″), 83.1(c) and the node sum.
- **(d) Count.** Two unknowns (n_1, n_2) against two equations, so the node sets are finite per u. Then the entries a_ij with i ≥ 8, j ≥ 6 (20 unknowns) face 15 level-5 row equations and 12 column equations (D(1) and Δ_2 in columns 6 to 11). All are linear once the nodes, the weights and Y are fixed. This is a count, not a proof. The deciding script is session 85's task.

## 4. Computations to run

**Script CI (session 84).**

*Purpose.*
- Part A checks, exactly, the algebra of 84A and 84B: the properties of Û; the orthogonality of Q̂_1; rank 3 for every u (the four 3×3 minors have constant gcd); the formula for ∫Q̂_1g; the two hand values; the closed form of E4.
- Part B decides (Xaκ7) with γ ≠ 0, and with γ = 0 and q_5 = 0: gcd(E2, E3) in ℚ[u], exact. Real roots of the gcd are tested for admissibility at 55 digits.
- Part C decides γ = 0 with e = 8 through gcd(E3, E4), exact. It reports whether b_1 = 0 is possible (gcd of E3 with D(1 − 2u)). It lists every real root u of E3 with b_1, c_6, c_7, c_8 and |E2| for (Xaκ7-0B).

*Confirms.* ALL PASS means:
- (Xaκ7) is empty for γ ≠ 0;
- it is empty for γ = 0 with q_5 = 0;
- it is empty for γ = 0 with e = 8;
- given 81.1, 82.1, 83.1, 83A, 84A and 84B.

The "live" list is then the complete set of values of u for (Xaκ7-0B). If it is empty, (Xaκ7) is empty.

*Refutes.*
- A FAIL in A0 to A6 reopens 84A or 84B. A0 could also mean an arithmetic slip in my hand values; compare the printed numbers.
- A FAIL in B1 or C2 prints surviving values of u. They are candidates; continue with rows 8 and above.

*Expected time.* Under one minute.

```python
import sympy as sp
from functools import reduce
from mpmath import mp, mpf, sqrt as msqrt

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))
def I01(f): return sp.integrate(sp.expand(f), (t, 0, 1))

a = 2*u
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))

# ---- Part A
out("A1 Uhat(1) = 0; int Uhat t^k = (2u)^k - eps [k=0], k = 0..4",
    sp.expand(Uh.subs(t, 1)) == 0
    and all(sp.expand(I01(Uh*t**k) - a**k + (eps if k == 0 else 0)) == 0 for k in range(5)))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("A2 Q1 = Uhat/(t-1) is a polynomial of degree <= 3 in t",
    Q1.is_polynomial(t, u) and sp.expand(Q1*(t - 1) - Uh) == 0 and sp.Poly(Q1, t).degree() <= 3)
out("A3 Q1 is orthogonal to t(t-1)(t-2u) t^k, k = 0,1,2",
    all(sp.expand(I01(Q1*t*(t - 1)*(t - a)*t**k)) == 0 for k in range(3)))
M = sp.Matrix(3, 4, lambda k, j: I01(t*(t - 1)*(t - a)*t**(k + j)))
minors = [sp.Poly(sp.expand(M.extract([0, 1, 2], [j for j in range(4) if j != jj]).det()), u)
          for jj in range(4)]
gm = reduce(sp.gcd, minors)
print("gcd of the four 3x3 minors:", gm.as_expr(), flush=True)
out("A4 the moment matrix has rank 3 for every u (constant gcd)", gm.degree() == 0)
I0 = I01(Q1)
out("A5 int Q1 t^k = eps[k=0] + (2u)^k/(2u-1) + (int Q1 - 1/(2u-1) - eps), k = 0..5",
    all(sp.cancel(I01(Q1*t**k) - ((eps if k == 0 else 0) + a**k/(a - 1) + I0 - 1/(a - 1) - eps)) == 0
        for k in range(6)))

Q10, Q1u, Q12 = [sp.expand(Q1.subs(t, v)) for v in (0, u, a)]
Q1p0 = sp.expand(sp.diff(Q1, t).subs(t, 0))
tDp = sp.expand(sp.diff(t*D(t), t).subs(t, a))
E2 = sp.expand(Q12 + 4*Q1u)
E3 = sp.expand(126*tDp*Q10 + 5*Q12)
E4 = sp.expand((1 - 24*u)*Q10 - 2*u*Q1p0)
print("E2(1/4) =", E2.subs(u, R(1, 4)), "  E3(1/4) =", E3.subs(u, R(1, 4)), flush=True)
out("A0 hand values E2(1/4) = -15, E3(1/4) = -225/16",
    E2.subs(u, R(1, 4)) == -15 and E3.subs(u, R(1, 4)) == R(-225, 16))

G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
nu = 2*u**4/(15*D(a))
W0 = sp.cancel((G1 + nu*t*D(t))/(t*(t - a)))
W00, W0p0 = W0.subs(t, 0), sp.diff(W0, t).subs(t, 0)
out("A6 W0(0) = -5nu/(252u); W0'(0)Q1(0) - W0(0)Q1'(0) = -(5nu/(504u^2)) E4",
    sp.simplify(W00 + 5*nu/(252*u)) == 0
    and sp.simplify(W0p0*Q10 - W00*Q1p0 + 5*nu/(504*u**2)*E4) == 0)

# ---- Part B
def strip(p):
    P = sp.Poly(p, u)
    if P.is_zero:
        return P
    return P.terms_gcd()[1]
e2, e3, e4 = strip(E2), strip(E3), strip(E4)
out("B0 E2, E3, E4 are nonzero polynomials", not e2.is_zero and not e3.is_zero and not e4.is_zero)
for nm, p in (("E2", e2), ("E3", e3), ("E4", e4)):
    print(nm, "(powers of u removed): degree", p.degree(), ":", sp.factor(p.as_expr()), flush=True)

fQ1 = sp.lambdify((t, u), Q1, 'mpmath')
def Dm(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
small = mpf('1e-20')
def adm_base(uu):
    return min(abs(uu), abs(2*uu - 1), abs(Dm(2*uu)), abs(fQ1(0, uu)), abs(fQ1(uu, uu))) > small
def real_roots(P):
    rs = []
    if P.degree() > 0:
        for f, _ in sp.factor_list(P.as_expr(), u)[1]:
            if sp.Poly(f, u).degree() > 0:
                for r in sp.Poly(f, u).real_roots():
                    rs.append(mpf(str(sp.N(r, 55))))
    return rs

G23 = sp.gcd(e2, e3)
print("gcd(E2, E3):", G23.as_expr(), flush=True)
surv = [uu for uu in real_roots(G23) if adm_base(uu) and abs(fQ1(2*uu, uu)) > small]
for uu in surv:
    print("   SURVIVOR (c_e != 0, or c_e = 0 with q_5 = 0): u =", mp.nstr(uu, 30), flush=True)
out("B1 no admissible real u with E2 = E3 = 0 [gcd exact; admissibility at 55 digits]", len(surv) == 0)

# ---- Part C
gb = sp.gcd(e3, sp.Poly(sp.expand(126*D(1 - a)), u))
print("INFO: b_1 = 0 compatible with E3 = 0:", gb.degree() > 0, flush=True)
G34 = sp.gcd(e3, e4)
print("gcd(E3, E4):", G34.as_expr(), flush=True)
surv8 = [uu for uu in real_roots(G34) if adm_base(uu)]
for uu in surv8:
    print("   SURVIVOR (c_e = 0, e = 8): u =", mp.nstr(uu, 30), flush=True)
out("C2 no admissible real u with E3 = E4 = 0 [gcd exact; admissibility at 55 digits]", len(surv8) == 0)

cs = sp.Poly(Q1, t).all_coeffs()
cs = [sp.Integer(0)]*(4 - len(cs)) + cs
qc = [sp.lambdify(u, c, 'mpmath') for c in cs]
fE2 = sp.lambdify(u, e2.as_expr(), 'mpmath')
live = []
for uu in real_roots(e3):
    adm = adm_base(uu)
    print("root of E3: u =", mp.nstr(uu, 25), " admissible:", adm,
          " |E2| =", mp.nstr(abs(fE2(uu)), 5), flush=True)
    if not adm:
        continue
    q3, q2, q1, q0 = [mpf(f(uu)) for f in qc]
    b1 = 126*Dm(1 - 2*uu)/fQ1(0, uu)
    kh = uu**2/(2*fQ1(uu, uu))
    x3, x2, x1, x0 = kh*q3 + 1/(2*uu), kh*q2 - 1, kh*q1, kh*q0
    qa, qb = x3, x2 + x3*uu
    qcc = x1 + uu*qb
    rem1 = x0 + uu*qcc
    disc = qb**2 - 4*qa*qcc
    nuv = 2*uu**4/(15*Dm(2*uu))
    n = [mpf(1)/5 + nuv, -3*uu/4 - 20*nuv/9, 2*uu**2/3 + 5*nuv/3, -10*nuv/21, 5*nuv/126]
    w3 = n[0]; w2 = n[1] + 2*uu*w3; w1 = n[2] + 2*uu*w2; w0 = n[3] + 2*uu*w1
    rem2 = n[4] + 2*uu*w0
    th = w0/x0
    f3, f2, f1 = w3 - th*x3, w2 - th*x2, w1 - th*x1
    l1 = f3; l0 = f2 + 2*uu*f3; rem3 = f1 + 2*uu*l0
    lam1, lam0 = 2*uu*l1, 2*uu*l0
    den = uu/2 - th - lam1
    print("   b_1 = B(u) =", mp.nstr(b1, 20), " remainders (expect ~0):",
          mp.nstr(abs(rem1), 3), mp.nstr(abs(rem2), 3), mp.nstr(abs(rem3), 3),
          " lambda(0) =", mp.nstr(lam0, 12), flush=True)
    if disc <= small or abs(qa) <= small:
        print("   c_6, c_7 not real and distinct (disc =", mp.nstr(disc, 8), "): dead", flush=True)
        continue
    c6, c7 = (-qb - msqrt(disc))/(2*qa), (-qb + msqrt(disc))/(2*qa)
    bad67 = any(abs(cc - v) < mpf('1e-15') for cc in (c6, c7) for v in (0, uu, 2*uu))
    if abs(den) <= small:
        print("   c_6, c_7 =", mp.nstr(c6, 20), mp.nstr(c7, 20), "; no c_8: dead for e in {9,10}", flush=True)
        continue
    c8 = lam0/den
    bad8 = any(abs(c8 - v) < mpf('1e-15') for v in (0, uu, 2*uu, c6, c7))
    print("   c_6, c_7 =", mp.nstr(c6, 20), mp.nstr(c7, 20), " c_8 =", mp.nstr(c8, 20),
          " node clash:", bad67 or bad8, flush=True)
    if not (bad67 or bad8):
        live.append(uu)

print("RESULT B: admissible u for (c_e != 0) or (c_e = 0, q_5 = 0):", len(surv), flush=True)
print("RESULT C: admissible u for (c_e = 0, e = 8):", len(surv8), flush=True)
print("RESULT (Xak7-0B), e in {9,10}: live real roots of E3:", len(live),
      [mp.nstr(v, 20) for v in live], " [numbers at 55 digits; not a PASS/FAIL item]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 85, 2026-12-16 09:26, 12 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts CH and CI were not given to me, so the three univariate tests of session 84 are still pending. This session reduces the last residual of (Xaκ7), namely (Xaκ7-0B), to a finite linear consistency test, with every equation re-derived here from the row structure. Script CJ decides it.

- **R.** 84.1, 84A, 84B and both hand values are re-derived and stand. Two corrections to 84C, neither changing a conclusion:
  - the A-system has 18 unknowns, not 20, because 81.1(d) already fixes row 8;
  - a simple stage 9 or 10 at node 1 is not excluded by 81.1; it is treated here as variant (N1).
- **E, leaf L-α3Z, residual (Xaκ7-0B)** (M = 0, T = supp τ = {2}, Z′ = {2, e}, case (a), κ ≠ 0, μ = b∘q on seven nodes, c_e = 0, q_5 ≠ 0, e ∈ {9, 10}).
  - **Lemma 85.1 [PROOF, given D_4 = span(e_2, q, cq), D_5 = span(e_2, q∘P_2(c), cD(c)), q_4 ≠ q_5, q_6 ≠ 0, c_6 ∉ {u, 2u}].** The row equations (E_0), (E2), (E_1) hold in every row with explicit constants: P = t² − t³/(2u), ν = 2u⁴/(15D(2u)), λ linear with Θ(u) = 0 identically. I re-derived them from rows 3 to 6 without 80.1.
  - **Proposition 85.2 [PROOF, given 83.1, 84A].** For each real root u of E3 with E2(u) ≠ 0, every scalar of the configuration follows by linear equations:
    - s = n_1 + n_2 and p = n_1n_2 from a 2×2 linear system, which is (W0), (W1);
    - Y_5 from one linear equation;
    - Y_e = S_3/S_2, Δ_2(e) = −κ̂S_2/Y_e, Δ_2(1) = −Δ_2(e) − κ̂S_1, with S_k = Σ b_iY_i^k/c_i;
    - κ̂ = κ/x = c_11(1 − c_11)²/(2Y_11).
  - **Theorem 85A [PROOF of the reduction; the decision NEEDS COMPUTATION].** With these data the entries a_ij (9 ≤ i ≤ 12, 6 ≤ j < i) satisfy 24 linear equations in 18 unknowns: 12 row equations, and the columns 6 to 11 of D(1) and of Δ_2. (Xaκ7-0B) is empty unless this system is consistent for some real root u, some e ∈ {9, 10} and some assignment of n_1, n_2.
  - **Variant (N1)** (a simple stage at node 1): one unknown node against two equations; Script CJ tests it.
  - **Remark 85.3 [PROOF].** In (Xaκ7) with γ = 0, D_6 = span(e_2, q∘P_3(c), cD(c)∘P_1(c)) exactly. So "q∘q ∈ D_6" is equivalent to the four scalar conditions b·(c^k q²) = 0 (k ≤ 2) and Δ_2·q² = 0, which sessions 83 and 84 already used. It gives no new equation; do not count it again.
  - **[CONJECTURE]** No assignment is consistent. The only evidence is the surplus of 6 equations.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A; BZ |
| same, case (a): μ on two nodes; κ = 0; (Xaκ4) | empty | 76A–80A; CB, CD, CE, CG |
| same, (Xaκ7): γ ≠ 0; γ = 0 with q_5 = 0; γ = 0 with e = 8 | one unknown u, two equations each; **CI pending** | 81.1–84B |
| same, (Xaκ7-0B): γ = 0, q_5 ≠ 0, e ∈ {9,10} | **finite linear test, 18 unknowns, 24 equations per assignment; CJ pending** | 84A, 85.1, 85.2, 85A |
| L-α3Z, M = 0: Z′ = T = {2,t}; Z = {1,2}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me: 13A, 27A, 31A and 42B (dim D_5 = 5 and its basis), 49A, 76.1, 78A, 83.1 (the cubic lock), Fang's Lemma 6. Re-derived here: Y_4 = −2u², Aq = (u − c)∘q, the d_3 and d_4 relations, D(2u) ≠ 0 and ν, the vanishing of X(v), the three row equations, the twin identity, (♦).

**Agenda.**
- R: settled through session 84.
- A, B, C, D, D2: settled.
- E: in progress, as in the table. (Xaκ7) is now reduced to Scripts CI and CJ throughout.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table. Reissue in the last two sessions.

**Plan** (about 16 sessions left).
- 86: Z′ = T = {2, t} and Z = {1, 2}, starting from Lemma 84.1 and the twin functional.
- 87: |Z′| = 4, 5, 6.
- 88–90: M = 1 with m = 1.
- 91–93: L-L2, L-K, L-M1m3.
- 94–96: F.
- 97: H.
- 98–99: G.

**Where session 86 should start.**
1. Referee 85.1 and 85.2. Check hardest the constant h(t) = g(t) − x³ + 5u³/3 − 3u²t/2 in (E_1), and the linear equation for Y_5.
2. Z = {1, 2} (shape (α) with b_1 = 0). The twin functional gives D(1 − 2u) = 0, which is 82.1 with ε = 0. Lemma 84.1 with w = q then has X ⊂ {4, 5, 12}. Test whether Q = kQ̂_1 follows again, and write E3 with u restricted to the four roots of D(1 − 2u).
3. Z′ = T = {2, t}: count unknowns against equations first; then try 84.1 with γ = c_2.

```json
{"session": 85, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, residual (Xak7-0B) (M = 0, T = supp tau = {2}, Z' = {2,e}, case (a), kappa != 0, mu = b*q on seven nodes, c_e = 0, q_5 != 0, e in {9,10}). Session 84 refereed: 84.1, 84A, 84B and both hand values stand; 84C's count corrected (18 unknowns, not 20) and a missed variant (a simple stage at node 1) added. New, hand proofs: Lemma 85.1 re-derives the level-5 row equations (E_0), (E2), (E_1) from rows 3 to 6 with explicit constants (P = t^2 - t^3/(2u), nu = 2u^4/(15 D(2u)), Theta(u) = 0 identically). Proposition 85.2: for each real root u of E3 with E2(u) != 0 all scalars follow from linear equations (n_1 + n_2 and n_1 n_2 from a 2x2 system, Y_5 from one linear equation, Y_e, Delta_2(e), Delta_2(1) from three node sums). Theorem 85A: the entries a_ij (i = 9..12, j = 6..i-1) then satisfy 24 linear equations in 18 unknowns (12 row equations, columns 6..11 of D(1) and Delta_2); Script CJ decides consistency for every root, e and node assignment, and tests the node-1 variant (outcome unknown). Remark 85.3: D_6 is exact, so q*q in D_6 adds no equation beyond those already used. (Xak7) is now reduced throughout to Scripts CI and CJ. Open for c_12 = 1: (Xak7) pending CI and CJ, Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves of L-alpha3Z, L-L2, L-K, L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 84", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e}: case (b) empty, case (a) empty for kappa = 0 and (Xak4); (Xak7) reduced to univariate gcd tests (CI pending) and to a finite linear consistency test for (Xak7-0B) (85A; CJ pending); open: Z' = T, Z = {1,2}, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 85.1, 85.2; then Z = {1,2} and Z' = T = {2,t} with Lemma 84.1 and the twin functional",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 84.1 [CHECKED].** q = Ae_2 ∈ D_3, so q∘g(c) is a defect of degree ≤ 8 for deg g ≤ 5, and b kills it. Qg has degree ≤ 8, so the quadrature conditions apply. The weighted stages with q ≠ Q(c) lie in {1, 4, 5, 12}, which gives (♦).

**Theorem 84A [CHECKED].**
- (a): at 2u = 1, g = t(t − 1)Q gives ∫t(t − 1)Q² = 0, so Q = 0.
- dim 𝒞 = 1: ωh = αP_4* + βP_5* has the values α − β at 0 and α + β at 1, so h = 0. The argument does not depend on u.
- Q̂_1 ∈ 𝒞: t(t − 2u)h ∈ P_4 vanishes at 0 and 2u, and ∫Ûg = g(2u) − ε̂g(0).
- (c): I re-derived Θ/(t(t − 2u)) = W_0 − λt(t − 2u)/(2u)·(1/t)·t, that is W_0 − θ′Ξ = λt(t − 2u)/(2u). Its vanishing at 0 and 2u gives W_0(0)Q(2u) = W_0(2u)Q(0), with W_0(0) = −5ν/(252u) and W_0(2u) = ν(tD)′(2u)/(2u), because G_1′(2u) = 0. That is E3.

**Hand values [CHECKED].** At u = 1/4:
- D(1/2) = 1/336, D′(1/2) = 1/42, (tD)′(1/2) = 5/336, D(1/4) = −97/16128;
- K_4(1/2, 1/2) = 225/64 and K_4(1/4, 1/2) = 345/1024;
- Û(0) = −15/2, Û(1/2) = 45/16, Û(1/4) = 225/128;
- E3(1/4) = −225/16 and E2(1/4) = −15.

**Corollary 84B [CHECKED].** The twin identity at stages 4 and 5 follows from Λ = b∘δÛ(c) + κv_1(c)∘μ + εe_1 with κv_1 = −δ(t − 1)/k. E4 follows from λ(0) = −F′(0), D(0) = 5/126 and D′(0) = −10/21.

**Proposition 84C: two corrections.**
- The count "20 unknowns" includes a_86 and a_87, which 81.1(d) fixes. The system has 18 unknowns and 24 equations (3.3).
- "If neither is 1" hides a case. c_11 ≠ 1 holds, since Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0. A simple stage 9 or 10 at node 1 is not excluded by 81.1(a). (♦) is unchanged there, because that stage has q = Q(1). See 3.4.

## 3. Work

Notation as in session 84. a = 2u, Y = x·q, Ŷ = k̂Q̂_1 with k̂ = u²/(2Q̂_1(u)), π(t) = t(t − u)(t − 2u), G_1 = t⁵/5 − 3ut⁴/4 + 2u²t³/3.

### 3.1 Lemma 85.1: the row equations, re-derived [PROOF, given the bases of D_4 and D_5]

**Rows 3 to 5.** Off stage 2, with D_3 = span(e_2, q) and D_4 = span(e_2, q, cq):
- Ac = c²/2 and Ac² = c³/3 + (x − 2u/3)Y (stage 3 fixes the constant);
- a stage with columns 1 to 3 only has Y = 3c²/2 − c³/u, so Y_3 = u²/2, Y_4 = −2u² and a_43 = 4u;
- Aq = (u − c)∘q (stages 3 and 4);
- Ac³ = c⁴/4 + (x² − u² + uc/2)Y (stages 3 and 4);
- a_54 = (Y_5 − Y_4)/(6u); Y_5 stays free through level 4.

**(E_0).** v = π(c) − π(x)e_2 vanishes on stages 1 to 5. Then ζ := Av satisfies, off stage 2,

ζ = c²(c − 2u)²/4 + (u/2)(c − 2u)Y = (u/2)(c − 2u)(Y − P(c)), with P = t² − t³/(2u).

x cancels. ζ vanishes on stages 1 to 6.

**(E2).** X(v) = A(Av + c∘v) − c∘Av lies in D_5 and vanishes on stages 1 to 6. An element αe_2 + p_2(c)∘q + ν‴cD(c) of D_5 vanishing there has:
- p_2(2u) = 0 from stages 4 and 5 (q_4 ≠ q_5), and then ν‴ = 0 (D(2u) ≠ 0, below);
- p_2(u) = 0 from stage 3 and p_2(c_6) = 0 from stage 6, so p_2 = 0.

So X(v) = 0: Σ_{j≥6} a_ij(ζ_j + c_jπ(c_j)) = c_iζ_i in every row.

**(E_1).** Ac⁴ = c⁵/5 + g(c)Y + ν′cD(c) off stage 2, with g quadratic.
- Stage 5 minus stage 4: g(2u) = x³ + 4u³/3.
- Stage 4: 4u⁵/15 = 2uν′D(2u). So D(2u) ≠ 0 and ν′ = ν = 2u⁴/(15D(2u)).
- Applying A to c∘v: Σ_{j≥6} a_ij·c_jπ(c_j) = G_1(c_i) + νc_iD(c_i) + h(c_i)Y_i, with h = g − x³ + 5u³/3 − 3u²t/2.
- h(2u) = 0, so h = (t − 2u)λ with λ linear. Stage 3 gives λ(u) = 7u²/30 + 2νD(u)/u².
- Hence Θ := G_1 + νtD + (t − 2u)λP vanishes at u identically (G_1(u) = 7u⁵/60), and the right side is Θ(c_i) + (c_i − 2u)λ(c_i)(Y_i − P(c_i)).

The three equations are complete for the entries a_ij with j ≥ 6 at level ≤ 5. The entries a_i1, a_i3, a_i4, a_i5 are then fixed by the row sum, Ac, Ac² and Aq. ∎

### 3.2 Proposition 85.2: the scalars of (Xaκ7-0B) [PROOF, given 83.1, 84A]

Let u be a real root of E3 with E2(u) ≠ 0. Then d_4 ≠ 0, and the twin identity gives q_5 ≠ 0, so the configuration is (Xaκ7-0B) whenever γ = 0. If E2(u) = 0, then q_5 = 0 and Script CI decides.

**(a) Nodes c_6, c_7, c_8.** As in 84C(a): c_6, c_7 are the roots of Ξ/(t − u) with Ξ = Ŷ − P, and c_8 = λ_0/(u/2 − θ′ − λ_1).

**(b) Nodes n_1, n_2** (neither equal to 1). Put Π_5 = (t − u)(t − 2u)(t − c_6)(t − c_7)(t − c_8) and Π_7 = Π_5·(t² − st + p). The nine-node rule has w_0 = −∫(t − 1)Π_7/Π_7(0) and w_1 = ∫tΠ_7/Π_7(1). With J_k = ∫(t − 1)Π_5t^k, L_k = ∫tΠ_5t^k, B = ε̂/Q̂_1(0) and w_1* = (∫Q̂_1 − 1/(2u − 1) − ε̂)/Q̂_1(1):

- (W0): s·J_1 − p·(J_0 + B·Π_5(0)) = J_2;
- (W1): s·(L_1 − w_1*Π_5(1)) + p·(w_1*Π_5(1) − L_0) = L_2 − w_1*Π_5(1).

Both are linear in (s, p). n_1, n_2 must be real, distinct and different from the other nodes.

**(c) Y_5.** In Y-units the twin identity reads Y_5 = b_4(Y_4 − Y_5)(a − 1)(Y_4 − Ŷ_a)/k̂ and −Y_4 = b_5(Y_4 − Y_5)(a − 1)(Y_5 − Ŷ_a)/k̂, with Ŷ_a = Ŷ(2u). Adding,

b_4 + b_5 = −k̂(Y_5 + Y_4 − Ŷ_a)/((a − 1)(Y_4 − Ŷ_a)(Y_5 − Ŷ_a)) = w_a.

So Y_5 = (Ŷ_a − Y_4 + c_wŶ_a)/(1 + c_w) with c_w = w_a(a − 1)(Y_4 − Ŷ_a)/k̂. x cancels throughout.

**(d) Stage e and Δ_2.** Δ_2 = Δ_2(1)e_1 + Δ_2(e)e_e + κ̂·b∘Y/c elsewhere. Δ_2 kills 1, q and q∘q (degrees 0, 3, 6). With S_k = Σ b_iY_i^k/c_i over the stages 3, 4, 5 and the five simple stages:

Δ_2(1) + Δ_2(e) + κ̂S_1 = 0, Δ_2(e)Y_e + κ̂S_2 = 0, Δ_2(e)Y_e² + κ̂S_3 = 0.

So S_2S_3 ≠ 0, Y_e = S_3/S_2 and Δ_2(e) = −κ̂S_2²/S_3. Column 11 with D(1) gives Δ_2(11) = b_11(1 − c_11)²/2, hence κ̂. ∎

### 3.3 Theorem 85A: the linear test [PROOF of the reduction]

**Statement.** In (Xaκ7-0B) without a simple stage at node 1, let the data of 85.2 be given, with ζ_j = (u/2)(c_j − 2u)(Y_j − P(c_j)) for 6 ≤ j ≤ 12 (so ζ_e = −u²Y_e), a_76 = 0, and a_86, a_87 from 81.1(d). Then the 18 entries a_ij (9 ≤ i ≤ 12, 6 ≤ j < i) satisfy:

- for i = 9, …, 12 (12 equations):
  - Σ_j a_ijπ(c_j) = ζ_i;
  - Σ_j a_ij(ζ_j + c_jπ(c_j)) = c_iζ_i;
  - Σ_j a_ijc_jπ(c_j) = G_1(c_i) + νc_iD(c_i) + (c_i − 2u)λ(c_i)Y_i;
- for j = 6, …, 11 (12 equations):
  - Σ_{i>j} b_ia_ij = b_j(1 − c_j);
  - Σ_{i>j} b_ic_ia_ij = b_j(1 − c_j²)/2 + Δ_2(j), with Δ_2(j) = κ̂b_jY_j/c_j for j ≠ e.

**Proof.** The row equations are 85.1. The column equations are D(1) and the definition of Δ_2, with (c − γ)∘Δ_2 = κμ at γ = 0. All coefficients and right sides are fixed by 85.2. ∎

**Count.** Two values of e and two assignments of n_1, n_2 per root u; a surplus of 6 equations each time. Row e enters only its own three equations, because b_e = 0. For e = 10 the remaining rows are determined one after another: row 9 by its three equations, rows 11 and 12 by the columns, and then the six row equations of 11 and 12 are tests.

### 3.4 Variant (N1): a simple stage at node 1

Stage 11 keeps a node n, and the other simple stage of {9, 10} sits at 1. The eight weighted nodes 0, u, 2u, c_6, c_7, c_8, n, 1 must carry a degree-8 rule:

- ∫t(t − 1)Π_5(t − n) = 0, which is linear in n;
- w_0 = B(u) is then a test.

(♦) is unchanged. **[PROOF]** of the reduction: one unknown, two equations. Script CJ evaluates the test. If it passes, the A-system must be set up for that case; the script reports this as a FAIL line.

### 3.5 Remark 85.3 [PROOF]

In (Xaκ7) with γ = 0, the seven vectors e_2, c^kq (k ≤ 3), cD(c), c²D(c) are independent on stages 2 to 12. A relation p_3(c)q + ℓ(c)cD(c) = 0 off stage 2 gives:
- ℓ(1) = 0 at stage 12 and p_3(0) = 0 at stage e;
- p_3(2u) = 0 and ℓ(2u) = 0 at stages 4 and 5, so ℓ = 0;
- p_3 = 0, since it vanishes at six simple nodes where Q ≠ 0.

The squeeze gives dim D_6 ≤ 7, so D_6 is this span, and it equals the common kernel of b, b∘c, b∘c², Δ_2 on stages 2 to 12. Membership of q∘q is therefore equivalent to four scalar conditions that are already in use.

The same holds one level up: the eleven vectors e_2, c^kq (k ≤ 5), c^jD(c) (1 ≤ j ≤ 4) are dependent because b kills them all, which is (♦) again.

## 4. Computations to run

**Script CJ (session 85).**

*Purpose.* It decides (Xaκ7-0B) and variant (N1). For every real root u of E3 with E2(u) ≠ 0 it builds the data of 85.2 and tests the 24×18 system of 85A for e ∈ {9, 10} and both node assignments. It also tests w_0 = B(u) in (N1).

*What is exact and what is numerical.* E3 and its real roots are exact (sympy), then evaluated to 75 digits. Everything after that is arithmetic at 80 digits. "Dead" means an elimination residual above 1e-20; "survivor" means below 1e-40.

*Sanity lines.*
- J1 checks 85.1: Θ vanishes at u, c_6, c_7, and row 8 satisfies (E_1).
- J2 checks 85.2: the nine-node weights reproduce B(u) and w_1*, and b_4 + b_5 = w_a.

A FAIL in J1 or J2 means an error in my derivation, not a survivor.

*Confirms.* ALL PASS means (Xaκ7-0B) is empty, given 81.1, 83.1, 84A, 85.1, 85.2 and 85A. Together with ALL PASS of Script CI, (Xaκ7) is then empty.

*Refutes.* A FAIL in J3 or J4 prints the surviving u, e and assignment. That is a candidate configuration: continue with the level-6 row equations and columns 1 to 5.

*Expected time.* Under one minute.

```python
import sympy as sp
from mpmath import mp, mpf, sqrt as msqrt

mp.dps = 80
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))
a = 2*u
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("S0 Q1 = Uhat/(t-1) is a cubic in t",
    sp.expand(Q1*(t - 1) - Uh) == 0 and sp.Poly(Q1, t).degree() <= 3)
Q1c = [sp.Poly(Q1, t).coeff_monomial(t**k) for k in range(4)]
sub = lambda v: sp.expand(Q1.subs(t, v))
E2 = sp.expand(sub(a) + 4*sub(u))
E3 = sp.expand(126*sp.diff(t*D(t), t).subs(t, a)*sub(0) + 5*sub(a))
e3 = sp.Poly(E3, u)
out("S1 E3 is a nonzero polynomial; E3(1/4) = -225/16",
    (not e3.is_zero) and E3.subs(u, R(1, 4)) == R(-225, 16))
print("E3 degree:", e3.degree(), flush=True)

def q2m(r):
    r = sp.Rational(r)
    return mpf(int(r.p))/mpf(int(r.q))
def ev(expr, uu):
    s = mpf(0)
    for c in sp.Poly(expr, u).all_coeffs():
        s = s*uu + q2m(c)
    return s
def Dm(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
def pmul(p, q):
    r = [mpf(0)]*(len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x*y
    return r
def pval(p, z):
    s = mpf(0)
    for c in reversed(p):
        s = s*z + c
    return s
def pint(p): return sum(c/(k + 1) for k, c in enumerate(p))
def from_roots(rs):
    p = [mpf(1)]
    for r_ in rs:
        p = pmul(p, [-r_, mpf(1)])
    return p
def lag_weights(xs):
    ws = []
    for i in range(len(xs)):
        num = from_roots(xs[:i] + xs[i + 1:])
        ws.append(pint(num)/pval(num, xs[i]))
    return ws
def consistent(M, r):
    m, n = len(M), len(M[0])
    Aug = []
    for i in range(m):
        sc = max(abs(v) for v in M[i])
        if sc == 0:
            sc = mpf(1)
        Aug.append([v/sc for v in M[i]] + [r[i]/sc])
    rk = 0
    for k in range(min(m, n)):
        best, bi, bj = mpf(0), -1, -1
        for i in range(k, m):
            for j in range(k, n):
                if abs(Aug[i][j]) > best:
                    best, bi, bj = abs(Aug[i][j]), i, j
        if best < mpf('1e-45'):
            break
        Aug[k], Aug[bi] = Aug[bi], Aug[k]
        for row in Aug:
            row[k], row[bj] = row[bj], row[k]
        for i in range(k + 1, m):
            f = Aug[i][k]/Aug[k][k]
            if f != 0:
                for j in range(k, n + 1):
                    Aug[i][j] -= f*Aug[k][j]
        rk += 1
    res = max([abs(Aug[i][n]) for i in range(rk, m)] + [mpf(0)])
    return rk, res

small = mpf('1e-25'); tiny = mpf('1e-40')
sane1 = True; sane2 = True
surv = 0; inconcl = 0; survN1 = 0; tested = 0

roots = []
for f, _ in sp.factor_list(e3.as_expr(), u)[1]:
    pf = sp.Poly(f, u)
    if pf.degree() > 0:
        for r_ in pf.real_roots():
            roots.append(mpf(str(sp.N(r_, 75))))
print("real roots of E3:", [mp.nstr(v, 20) for v in roots], flush=True)

for uu in roots:
    print("u =", mp.nstr(uu, 30), flush=True)
    aa = 2*uu
    q = [ev(c, uu) for c in Q1c]
    Qv = lambda z: pval(q, z)
    if min(abs(uu), abs(aa - 1), abs(Dm(aa)), abs(Qv(0)), abs(Qv(uu))) < small:
        print("   inadmissible (u = 0, 2u = 1, D(2u) = 0, or Q1 vanishes at 0 or u)", flush=True)
        continue
    if abs(ev(E2, uu)) < small:
        print("   E2(u) = 0: this is the case q_5 = 0, decided by Script CI", flush=True)
        continue
    if abs(Qv(1)) < small:
        print("   Q1(1) = 0: b_12 not fixed; NOT DECIDED here", flush=True)
        inconcl += 1
        continue
    epsv = 126*Dm(1 - aa)
    B = epsv/Qv(0)
    kh = uu**2/(2*Qv(uu))
    Yh = [kh*c for c in q]
    P = [mpf(0), mpf(0), mpf(1), -1/(2*uu)]
    Yv = lambda z: pval(Yh, z)
    Pv = lambda z: pval(P, z)
    piv = lambda z: z*(z - uu)*(z - aa)
    x0, x1, x2, x3 = [Yh[k] - P[k] for k in range(4)]
    qa = x3; qb = x2 + x3*uu; qc = x1 + uu*qb
    disc = qb**2 - 4*qa*qc
    if abs(qa) < small or disc < small:
        print("   c_6, c_7 not real and distinct: dead", flush=True)
        continue
    c6 = (-qb - msqrt(disc))/(2*qa); c7 = (-qb + msqrt(disc))/(2*qa)
    nu = 2*uu**4/(15*Dm(aa))
    G1 = [0, 0, 0, 2*uu**2/3, -3*uu/4, mpf(1)/5]
    tD = [0, mpf(5)/126, -mpf(10)/21, mpf(5)/3, -mpf(20)/9, 1]
    Nn = [mpf(G1[k]) + nu*tD[k] for k in range(6)]
    w3 = Nn[5]; w2 = Nn[4] + aa*w3; w1 = Nn[3] + aa*w2; w0 = Nn[2] + aa*w1
    th = w0/x0
    f3, f2, f1 = w3 - th*x3, w2 - th*x2, w1 - th*x1
    l1 = f3; l0 = f2 + aa*f3
    lam = lambda z: aa*(l1*z + l0)
    Theta = lambda z: pval(Nn, z) + (z - aa)*lam(z)*Pv(z)
    den = uu/2 - th - aa*l1
    if abs(den) < small:
        print("   no c_8: dead", flush=True)
        continue
    c8 = aa*l0/den
    base = [mpf(0), uu, aa, c6, c7, c8]
    if min(abs(base[i] - base[j]) for i in range(6) for j in range(i)) < small or abs(c8 - 1) < small:
        print("   node clash among 0, u, 2u, c_6, c_7, c_8 (or c_8 = 1): dead", flush=True)
        continue
    z8 = (uu/2)*(c8 - aa)*(Yv(c8) - Pv(c8))
    s1 = max(abs(Theta(uu)), abs(Theta(c6)), abs(Theta(c7)),
             abs(pval(Nn, c8) + (c8 - aa)*lam(c8)*Yv(c8) - c8*z8))
    sane1 = sane1 and s1 < tiny
    print("   c_6, c_7, c_8 =", mp.nstr(c6, 20), mp.nstr(c7, 20), mp.nstr(c8, 20),
          " sanity J1:", mp.nstr(s1, 3), flush=True)
    w1T = (pint(q) - 1/(aa - 1) - epsv)/Qv(1)
    Pi5 = from_roots([uu, aa, c6, c7, c8])
    J = [pint(pmul(pmul([mpf(-1), mpf(1)], Pi5), [mpf(0)]*k + [mpf(1)])) for k in range(3)]
    L = [pint(pmul(pmul([mpf(0), mpf(1)], Pi5), [mpf(0)]*k + [mpf(1)])) for k in range(3)]
    P0, P1 = pval(Pi5, 0), pval(Pi5, 1)
    # variant (N1)
    nN = J[2 - 0] if False else None
    I1 = pint(pmul([mpf(0), mpf(-1), mpf(1)], Pi5))
    I2 = pint(pmul([mpf(0), mpf(0), mpf(-1), mpf(1)], Pi5))
    if abs(I1) > small:
        nn = I2/I1
        xs8 = [mpf(0), uu, aa, c6, c7, c8, nn, mpf(1)]
        if min(abs(xs8[i] - xs8[j]) for i in range(8) for j in range(i)) > small:
            gap = lag_weights(xs8)[0] - B
            print("   (N1): n =", mp.nstr(nn, 20), " w_0 - B(u) =", mp.nstr(gap, 10), flush=True)
            if abs(gap) < mpf('1e-20'):
                survN1 += 1
        else:
            print("   (N1): node clash: dead", flush=True)
    else:
        print("   (N1): no node n: dead", flush=True)
    # main case
    m11, m12, r1 = J[1], -(J[0] + B*P0), J[2]
    m21, m22, r2 = L[1] - w1T*P1, w1T*P1 - L[0], L[2] - w1T*P1
    det = m11*m22 - m12*m21
    if abs(det) < small:
        print("   (W0),(W1) singular: NOT DECIDED here", flush=True)
        inconcl += 1
        continue
    s_ = (r1*m22 - m12*r2)/det; p_ = (m11*r2 - r1*m21)/det
    d2 = s_**2 - 4*p_
    if d2 < small:
        print("   n_1, n_2 not real and distinct (disc =", mp.nstr(d2, 8), "): dead", flush=True)
        continue
    n1 = (s_ - msqrt(d2))/2; n2 = (s_ + msqrt(d2))/2
    xs = [mpf(0), uu, aa, c6, c7, c8, n1, n2, mpf(1)]
    if min(abs(xs[i] - xs[j]) for i in range(9) for j in range(i)) < small:
        print("   n_1, n_2 =", mp.nstr(n1, 20), mp.nstr(n2, 20), ": node clash: dead", flush=True)
        continue
    ws = lag_weights(xs)
    Y4 = -2*uu**2; Ya = Yv(aa)
    cw = ws[2]*(aa - 1)*(Y4 - Ya)/kh
    if abs(1 + cw) < small:
        print("   no Y_5: dead", flush=True)
        continue
    Y5 = (Ya - Y4 + cw*Ya)/(1 + cw)
    if min(abs(Y5), abs(Y5 - Y4), abs(Y5 - Ya)) < small or min(abs(w) for w in ws) < small:
        print("   degenerate (Y_5 in {0, Y_4, Yhat(2u)} or a zero rule weight): dead", flush=True)
        continue
    b4 = kh*Y5/((Y4 - Y5)*(aa - 1)*(Y4 - Ya))
    b5 = -kh*Y4/((Y4 - Y5)*(aa - 1)*(Y5 - Ya))
    s2 = max(abs(ws[0] - B), abs(ws[8] - w1T), abs(b4 + b5 - ws[2]))
    sane2 = sane2 and s2 < tiny
    print("   n_1, n_2 =", mp.nstr(n1, 20), mp.nstr(n2, 20), " Y_5 =", mp.nstr(Y5, 15),
          " weights:", [mp.nstr(w, 8) for w in ws], " sanity J2:", mp.nstr(s2, 3), flush=True)
    for e in (9, 10):
        tops = [s for s in (9, 10, 11) if s != e]
        for (i0, i1) in ((6, 7), (7, 6)):
            tested += 1
            c = {1: mpf(0), 3: uu, 4: aa, 5: aa, 6: c6, 7: c7, 8: c8, e: mpf(0),
                 tops[0]: xs[i0], tops[1]: xs[i1], 12: mpf(1)}
            b = {1: ws[0], 3: ws[1], 4: b4, 5: b5, 6: ws[3], 7: ws[4], 8: ws[5], e: mpf(0),
                 tops[0]: ws[i0], tops[1]: ws[i1], 12: ws[8]}
            simple = [3, 6, 7, 8] + tops
            Y = {i: Yv(c[i]) for i in simple}
            Y[4] = Y4; Y[5] = Y5; Y[12] = mpf(0)
            S = [sum(b[i]*Y[i]**k/c[i] for i in simple + [4, 5]) for k in (1, 2, 3)]
            tag = "   e = %d, c_%d = n_%d:" % (e, tops[0], i0 - 5)
            if abs(S[1]) < small or abs(S[2]) < small or abs(Y[11]) < small:
                print(tag, "S_2 S_3 = 0 or Y_11 = 0: dead", flush=True)
                continue
            Y[e] = S[2]/S[1]
            kap = c[11]*(1 - c[11])**2/(2*Y[11])
            D2 = {j: kap*b[j]*Y[j]/c[j] for j in range(6, 12) if j != e}
            D2[e] = -kap*S[1]/Y[e]
            D21 = -D2[e] - kap*S[0]
            zeta = {j: (uu/2)*(c[j] - aa)*(Y[j] - Pv(c[j])) for j in range(6, 13)}
            known = {(7, 6): mpf(0),
                     (8, 6): zeta[8]*(c7 - c8)/((c7 - c6)*piv(c6)),
                     (8, 7): zeta[8]*(c8 - c6)/((c7 - c6)*piv(c7))}
            idx = {}
            for i in range(9, 13):
                for j in range(6, i):
                    idx[(i, j)] = len(idx)
            M = []; rr = []
            for i in range(9, 13):
                rhs3 = (zeta[i], c[i]*zeta[i], pval(Nn, c[i]) + (c[i] - aa)*lam(c[i])*Y[i])
                for kind in range(3):
                    row = [mpf(0)]*18
                    for j in range(6, i):
                        pj = piv(c[j])
                        row[idx[(i, j)]] = (pj, zeta[j] + c[j]*pj, c[j]*pj)[kind]
                    M.append(row); rr.append(rhs3[kind])
            for j in range(6, 12):
                for kind in range(2):
                    row = [mpf(0)]*18
                    rhs = b[j]*(1 - c[j]) if kind == 0 else b[j]*(1 - c[j]**2)/2 + D2[j]
                    for i in range(j + 1, 13):
                        coef = b[i] if kind == 0 else b[i]*c[i]
                        if (i, j) in known:
                            rhs -= coef*known[(i, j)]
                        else:
                            row[idx[(i, j)]] = coef
                    M.append(row); rr.append(rhs)
            rk, res = consistent(M, rr)
            verdict = "dead" if res > mpf('1e-20') else ("SURVIVOR" if res < tiny else "INCONCLUSIVE")
            if verdict == "SURVIVOR":
                surv += 1
            if verdict == "INCONCLUSIVE":
                inconcl += 1
            print(tag, "Y_e =", mp.nstr(Y[e], 12), " Delta_2(1)/kappa^ =", mp.nstr(D21/kap, 12),
                  " rank", rk, " residual", mp.nstr(res, 6), "->", verdict, flush=True)

out("J1 row equations of 85.1 reproduce Theta(u) = Theta(c_6) = Theta(c_7) = 0 and row 8 [80 digits]", sane1)
out("J2 scalars of 85.2: w_0 = B(u), w_1 = w_1*, b_4 + b_5 = w_a [80 digits]", sane2)
out("J3 no (u, e, assignment) has a consistent 24x18 system [roots exact, test at 80 digits]",
    surv == 0 and inconcl == 0)
out("J4 variant (N1): w_0 = B(u) fails at every root [80 digits]", survN1 == 0)
print("RESULT: assignments tested:", tested, " survivors:", surv, " inconclusive:", inconcl,
      " (N1) survivors:", survN1, flush=True)
print("VERDICT: (Xak7-0B) is empty" if (ok_all and surv == 0 and inconcl == 0 and survN1 == 0)
      else "VERDICT: (Xak7-0B) NOT closed by this script", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

Note on the script: the line `nN = J[2 - 0] if False else None` is dead code and can be deleted; it has no effect.


---

<!-- session 86, 2026-12-16 09:42, 15 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH, CI or CJ. This session finds one identity, (tD)′ = 5·D(1 − t), and uses it twice: (Xaκ7) with b_1 = 0 is empty by hand, and the sub-leaf Z = {1, 2} of L-α3Z is cut by its rows into three pieces.

- **R.** Session 85 (85.1, 85.2, 85A, 85.3) is re-derived constant by constant and stands.
- **Lemma 86.1 [PROOF].** (tD(t))′ = 5·D(1 − t). So Θ′(2u) = 5ν·D(1 − 2u), and session 83's E3 equals 5(ε̂·Q̂_1(0) + Q̂_1(2u)) with ε̂ = 126·D(1 − 2u).
- **Lemma 86.2 (rows only) [PROOF, given the bases of D_4, D_5 and no equal rows].** In shape (α3) with T = {2}:
  - c_6 ∉ {0, u};
  - if c_6 ≠ 2u, then stage 7 is one of: regular (a_76 = 0, c_7 ∉ {0, u, 2u, c_6}, Y_7 = P(c_7)); at 2u on the affine line of rows 4, 5 (a_75 = a_76 = 0); or at c_6 with a_76 ≠ 0;
  - in the regular case D(1 − 2u) ≠ 0;
  - in the shared case y = c_6 satisfies 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²), the equation of 38C.
- **Theorem 86A [PROOF, given 81.1 and the twin identity]. (Xaκ7) with b_1 = 0 is empty.** In (Xaκ7) the rows are regular, so D(1 − 2u) ≠ 0, while the twin functional at stage 1 gives b_1·Û(0) = −ε̂. Scripts CI and CJ therefore only concern b_1 ≠ 0.
- **Leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}** (b_1 = b_2 = 0):
  - **Proposition 86.3 [PROOF, given 13A, 49A].** N_4 = 𝒩 ⊕ ℝκ_4. The twin functional is Λ = δ(b∘Û(c) + ε̂e_1) + n with n ∈ 𝒩 and n_1 = −δε̂. If D(1 − 2u) ≠ 0, the rows of 𝒩 vanishing at stage 1 are span(μ, cμ), and either (a) c∘Δ_2 = κμ with Δ_2(1) ≠ 0, or (b) N_5 = span(μ, cμ) with μ on exactly two node values. So stage 1 plays the part of the carrier e of 49C.
  - **Theorem 86B [PROOF, given dim N_5 = 2].** Exactly one of:
    - **(Z12-Reg):** rows 6, 7 regular. Then D(1 − 2u) ≠ 0 and case (a) holds. For κ ≠ 0 no weighted stage below 12 sits at node 0, and Δ_2 sits on node 0 and at least seven other node values.
    - **(Z12-R1):** c_6 = 2u.
    - **(Z12-R2):** c_7 = c_6 with a_76 ≠ 0 (the analogue of (X1-67)).

    Stage 7 at node 2u with c_6 ≠ 2u is impossible. If D(1 − 2u) = 0, only R1 and R2 remain, and R2 then has at most eight pairs (u, y), which Script CK lists.
  - **Lemma 86.4 (quadrature lock for b_1 = 0) [PROOF].** If q = Q(c) with Q a cubic on every weighted stage outside {4, 5, 12}, then D(1 − 2u) = 0 and Q = k·D(1 − t)/(t − 2u). So in (Z12-Reg) q is not a cubic of the node.
  - **[SKETCH]** In (Z12-Reg) with κ ≠ 0 and Δ_2 on exactly eight node values, the residue argument behind 83.1 forces q to be a cubic, which contradicts 86.4. Not written out (3.7).

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A; BZ |
| same, case (a): μ on two nodes; κ = 0; (Xaκ4) | empty | 76A–80A; CB, CD, CE, CG |
| same, (Xaκ7), b_1 = 0 | **empty: proof** | 81.1, 86.1, 86.2, 86A |
| same, (Xaκ7), b_1 ≠ 0 | univariate tests (CI pending); (Xaκ7-0B): 24 × 18 linear test (CJ pending) | 81.1–85A |
| L-α3Z, M = 0, Z = {1,2} | **cut into (Z12-Reg), (Z12-R1), (Z12-R2); all open, framed** | 86.2–86.4, 86B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me: 13A (dim 𝒩 = 3), 31A and 42B (dim D_5 = 5 and its basis), 49A (dim N_5 = 2, q_12 = 0), 81.1, Fang's Lemma 6. Re-proved here: 78.1 at level 5, the twin identity at stage 1, and the row data of 85.1.

**Agenda.**
- R: settled through session 85.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in the last two sessions.

**Plan** (about 15 sessions left).
- 87: (Z12-Reg) with κ ≠ 0 (3.7), then κ = 0.
- 88: (Z12-R1), (Z12-R2).
- 89: Z′ = T = {2, t}.
- 90: |Z′| = 4, 5, 6.
- 91–93: M = 1 with m = 1.
- 94–95: L-L2, L-K, L-M1m3.
- 96–97: F.
- 98: H.
- 99–100: G.

**Where session 87 should start.**
1. Referee 86.2 and 86B. Check hardest the N_5 argument that excludes the triple {4, 5, 7}.
2. (Z12-Reg), κ ≠ 0: write out 3.7. The delicate points are roots of v at a node, a double root of v, and Δ_2 on nine node values, where one root of v may be the root of the linear numerator L.
3. Try Lemma 86.2 on Z′ = T = {2, t} and |Z′| ≥ 4. It needs no weights.

```json
{"session": 86, "item": "R+E",
 "verdict": "Leaf L-alpha3Z. Session 85 refereed: 85.1, 85.2, 85A, 85.3 stand. New, hand proofs: Lemma 86.1: (tD)' = 5 D(1-t), so Theta'(2u) = 5 nu D(1-2u) and session 83's E3 = 5(eps Q1(0) + Q1(2u)) with eps = 126 D(1-2u). Lemma 86.2 (rows only, shape (alpha3), T = {2}): c_6 not in {0,u}; if c_6 != 2u, stage 7 is regular, or at 2u on the affine line of rows 4,5, or at c_6 with a_76 != 0; regular rows force D(1-2u) != 0; the shared-node case gives 38C's equation. Theorem 86A: residual (Xak7) with b_1 = 0 is empty (regular rows give D(1-2u) != 0, the twin functional at stage 1 gives b_1 Uhat(0) = -eps), so Scripts CI and CJ concern b_1 != 0 only. Sub-leaf M = 0, Z = {1,2}: Proposition 86.3 (frame: twin functional has N-part with value -delta*eps at stage 1; if D(1-2u) != 0 the dichotomy of 49C holds with stage 1 as carrier); Theorem 86B: exactly one of (Z12-Reg) regular rows, then D(1-2u) != 0 and c*Delta_2 = kappa*mu with Delta_2(1) != 0; (Z12-R1) c_6 = 2u; (Z12-R2) c_7 = c_6 with a_76 != 0; stage 7 at 2u with c_6 != 2u is impossible; if D(1-2u) = 0 only R1, R2 remain and R2 has at most eight pairs (u,y). Lemma 86.4 (quadrature lock for b_1 = 0): q a cubic of the node off {4,5,12} forces D(1-2u) = 0 and Q = k D(1-t)/(t-2u), so q is not a cubic in (Z12-Reg). Script CK checks the algebra and lists the R2 pairs (outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI and CJ; Z = {1,2} in three framed pieces; Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 85", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e}: case (b) empty, case (a) empty for kappa = 0, (Xak4), and (Xak7) with b_1 = 0 (86A); (Xak7) with b_1 != 0 reduced to Scripts CI and CJ (pending); Z = {1,2} cut into (Z12-Reg), (Z12-R1), (Z12-R2), all open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 86.2, 86B; then (Z12-Reg) with kappa != 0 by the residue lock of 3.7 against Lemma 86.4",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 85.1 [CHECKED].** From rows 3 to 5 I recomputed:
- Y_3 = u²/2, Y_4 = −2u², a_43 = 4u;
- a_54 = (Y_5 − Y_4)/(6u), a_53 = 4u/3 − 4Y_5/(3u);
- Ac² = c³/3 + (x − 2u/3)Y, Aq = (u − c)∘q, Ac³ = c⁴/4 + (x² − u² + uc/2)Y.

Then:
- **(E_0):** the Y-coefficient of Av is (u/2)(c − 2u) and the polynomial part is c²(c − 2u)²/4. So ζ = (u/2)(c − 2u)(Y − P(c)) with P = t² − t³/(2u).
- **(E_1), the constant h.** Stage 5 gives (Ac⁴)_5 = x³Y_5 + 20u⁵/3 + 4u³Y_5/3. Subtracting stage 4 gives g(2u) = x³ + 4u³/3. Stage 4 gives 4u⁵/15 = 2uνD(2u). The Y-coefficient of A(c∘v) is g − x³ + 5u³/3 − 3u²c/2, which vanishes at 2u. Stage 3 gives λ(u) = 7u²/30 + 2νD(u)/u², with G_1(u) = 7u⁵/60.
- **(E2):** X(v) has interpretation zero and vanishes on stages 1 to 6; the elimination is as stated.

**Proposition 85.2 [CHECKED].**
- The twin identity at stages 4 and 5 holds with xδ = Y_5 − Y_4.
- Adding gives b_4 + b_5 = −k̂(Y_5 + Y_4 − Ŷ_a)/((a − 1)(Y_4 − Ŷ_a)(Y_5 − Ŷ_a)), and the linear equation for Y_5 follows.
- b_1 = ε̂/Q̂_1(0) follows from stage 1 of the twin functional (re-derived in 3.3).
- (d) uses Δ_2·1 = Δ_2·q = Δ_2·q² = 0 and Δ_2(11) = b_11(1 − c_11)²/2.

**Theorem 85A [CHECKED].** 18 unknowns, 24 equations. No error found. By 86A below, the filter "Q̂_1(0) = 0" in Script CJ can never fire, and b_1 ≠ 0 is now proved there.

## 3. Work

Notation as in session 85: a = 2u, Y = x·q, P = t² − t³/(2u), G_1 = t⁵/5 − 3ut⁴/4 + 2u²t³/3, ν = 2u⁴/(15D(2u)), Θ = G_1 + νtD + (t − 2u)λP, π = t(t − u)(t − 2u), K = 630·D, Û = K_4(t, a) − ε̂K(t), ε̂ = 126·D(1 − a), Q̂_1 = Û/(t − 1).

### 3.1 Lemma 86.1 [PROOF]

**(tD(t))′ = 5·D(1 − t).** Both sides expand to 5t⁴ − (80/9)t³ + 5t² − (20/21)t + 5/126. (It is the Legendre fact that the derivative of the left Radau polynomial is a multiple of the right Radau quartic.)

Consequences:
- (i) G_1′(2u) = 0 and P(2u) = 0, so **Θ′(2u) = 5ν·D(1 − 2u)**, for every λ.
- (ii) E3 = 126(tD)′(2u)·Q̂_1(0) + 5Q̂_1(2u) = **5(ε̂·Q̂_1(0) + Q̂_1(2u))**. Modulo D(1 − 2u) this is 5K_4(a, a)/(a − 1), which is not zero. So E3 and D(1 − 2u) have no common root.

Check against session 84 at u = 1/4: ε̂ = 3/8, Q̂_1(0) = 15/2, Q̂_1(1/2) = −45/8, and 5(45/16 − 90/16) = −225/16. ∎

### 3.2 Lemma 86.2: the rows at a Radau root [PROOF]

**Setting.** Shape (α3), T = {2}, D_4 = span(e_2, q, cq), D_5 = span(e_2, q∘P_2(c), cD(c)), no two equal rows (so Y_4 ≠ Y_5). No weights are used.

**(o) Determinacy.** For a row i with a_ij = 0 for j ≥ 6, the equations Ac = c²/2, Ac² = c³/3 + (x − 2u/3)Y and Aq = (u − c)q are

u·a_i3 + 2u(a_i4 + a_i5) = c_i²/2 − Y_i, u²a_i3 + 4u²(a_i4 + a_i5) = c_i³/3 − 2uY_i/3, (u²/2)a_i3 + Y_4a_i4 + Y_5a_i5 = (u − c_i)Y_i.

The determinant is 2u³(Y_5 − Y_4) ≠ 0. So such a row is determined by (c_i, Y_i). In particular:
- (c, Y) = (0, 0) gives row 1;
- (u, u²/2) gives row 3;
- c_i = 2u gives a_i5 = 0, a_i4 = (Y_i − Y_4)/(6u), a_i3 = 4u/3 − 4Y_i/(3u). This is affine in Y_i and passes through rows 4 and 5.

**(a) c_6 ∉ {0, u}.** Row 6 of (E_0) is (c_6 − 2u)(Y_6 − P(c_6)) = 0. If c_6 = 0, then Y_6 = 0 and row 6 = row 1. If c_6 = u, then Y_6 = u²/2 and row 6 = row 3. Both are excluded.

**(b)** Let c_6 ≠ 2u. Then Y_6 = P(c_6) ≠ 0, and row 6 of (E_1) gives Θ(c_6) = 0. (E2) holds, since q_6 ≠ 0 and c_6 ∉ {u, 2u}. Rows 7 of (E_0) and (E2) give a_76·π(c_6)·(c_6 − c_7) = 0.

- **a_76 = 0.** Then ζ_7 = 0, and (E_1) gives Θ(c_7) = 0.
  - If c_7 = 2u, row 7 is on the affine line by (o).
  - Otherwise Y_7 = P(c_7). The values c_7 = 0, u, c_6 give row 7 = row 1, 3, 6 by (o), which is excluded. So c_7 ∉ {0, u, 2u, c_6}: the **regular** case.
- **a_76 ≠ 0.** Then c_7 = c_6 =: y, and ζ_7 = a_76π(y) ≠ 0. Row 7 of (E_1) reads a_76·y·π(y) = 2λ(y)ζ_7/u, so λ(y) = uy/2. Putting this into Θ(y) = 0 gives y³(−y²/20 + uy/4 − u²/3) + νyD(y) = 0, that is

  **(H1)** 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²).

**(c)** In the regular case Θ vanishes at the five distinct points 0, u, 2u, c_6, c_7. Θ ≠ 0, because Θ′(0) = 5ν/126, and deg Θ ≤ 5. So 2u is a simple root, and by 86.1(i) **D(1 − 2u) ≠ 0**.

**(d)** (H1) always has the root y = 2u, and ∂_y(H1) at 2u equals 20u³·D(1 − 2u). So if D(1 − 2u) = 0, then (H1)/(y − 2u)² is a quadratic in y, with at most two roots for each of the four values of u. ∎

### 3.3 Theorem 86A: (Xaκ7) with b_1 = 0 is empty [PROOF, given 81.1]

- By 78A and 81.1(a), (b): c_6 ∉ {0, u, 2u}, a_76 = 0 and c_7 ∉ {0, u, 2u, c_6}. So the rows are regular, and D(1 − 2u) ≠ 0 by 86.2(c).
- The twin functional (81.1(e)) is Λ = b∘U(c) + v(c)∘Δ_2 + εe_1 with v(γ) = 0.
  - Pairing with c·p(c), deg p ≤ 3, and U(1) = 0 give U = δÛ with δ = q_5 − q_4 ≠ 0.
  - Pairing with 1 gives ε = δε̂, because ∫Û = 1 − ε̂.
- At stage 1: (c_1 − γ)Δ_2(1) = κb_1q_1 = 0. So Δ_2(1) = 0 if γ ≠ 0, and v(0) = 0 if γ = 0. Either way the middle term vanishes at stage 1, and **b_1·Û(0) = −ε̂**.
- So b_1 = 0 would give D(1 − 2u) = 0. Contradiction. ∎

This covers every part of (Xaκ7): γ ≠ 0, γ = 0, and (Xaκ7-0B).

### 3.4 Proposition 86.3: the frame of Z = {1, 2} [PROOF, given 13A, 49A]

**Setting.** M = 0, T = {2}, b_1 = b_2 = 0, every other weight nonzero, D(1). μ = b∘q, with μ_3 ≠ 0, μ_4 ≠ 0 and μ_12 = 0.

**(a)** κ_4 = b∘K(c) − e_1 lies in N_4: it kills P_4(c), because ∫K = 1 and tK ⊥ P_3, and it kills D_4. Its value at stage 12 is 5b_12 ≠ 0. So N_4 = 𝒩 ⊕ ℝκ_4. By 49.1 every row of N_4 vanishes at stage 2.

**(b)** Ann(D_4) = b∘P_4(c) ⊕ 𝒩 ⊕ ℝe_1; the proof of 81.1(e) does not use b_1. As in 3.3, Λ = q_5e_4 − q_4e_5 = δ(b∘Û(c) + ε̂e_1) + n with n ∈ 𝒩. Stage 1 gives **n_1 = −δε̂**.

**(c)** Let D(1 − 2u) ≠ 0, and let 𝒩_0 be the rows of 𝒩 that vanish at stage 1.
- n ∉ 𝒩_0, so dim 𝒩_0 = 2.
- μ and cμ lie in 𝒩_0, and μ sits on the two nodes u and 2u at least. So 𝒩_0 = span(μ, cμ).
- N_5 has dimension 2 and contains μ, Δ_2 and cΔ_2.
  - If Δ_2(1) ≠ 0: N_5 = span(μ, Δ_2), and cΔ_2 ∈ N_5 ∩ 𝒩_0 = ℝμ. This is **(a): c∘Δ_2 = κμ.**
  - If Δ_2(1) = 0: Δ_2 = (α + βc)∘μ. In both sub-cases (β ≠ 0, or β = 0) cμ ∈ N_5 and c²μ ∈ 𝒩_0. So **(b): N_5 = span(μ, cμ)**, and μ sits on exactly two node values with zero node sums. ∎

### 3.5 Theorem 86B: the row split of Z = {1, 2} [PROOF, given dim N_5 = 2]

**Lemma 78.1 at level 5, re-proved.** Let ρ have zero sum and ρA = 0, and sit on stages of one node off stage 2. An expression of degree ≤ 5 is a product of factors A(w). At most one factor has degree ≥ 3, and the others (c, and Ac = c²/2) are constant on supp ρ. So ρ ∈ N_5.

**(i) A triple at 2u.** Let stages 4, 5, j (j = 6 or 7) lie on the affine line of 86.2(o); Y_j ∉ {Y_4, Y_5}, or rows coincide.
- ρ_0 = (Y_5 − Y_j)e_4 + (Y_j − Y_4)e_5 + (Y_4 − Y_5)e_j has zero sum and ρ_0A = 0, so ρ_0 ∈ N_5.
- μ_3 ≠ 0, so N_5 = span(μ, ρ_0), and Δ_2 = αμ + βρ_0.
- **α = 0.** Then Δ_2 vanishes above stage j. Going down from column 11, D(1) gives Δ_2(i) = b_i(1 − c_i)²/2 while all higher stages sit at node 1. So every stage above j sits at node 1. The weighted nodes are then at most u, 2u, c_6, 1: too few for degree 8.
- **α ≠ 0.** Then (c − 2u)∘μ ∈ N_5, and stage 3 gives (c − 2u)∘μ = −uμ + λ′ρ_0. So μ_i = 0 at every stage i outside the triple with c_i ≠ u.
  - For j = 7 with c_6 ≠ 2u: μ_6 = 0, but Y_6 = P(c_6) ≠ 0. **So stage 7 at 2u with c_6 ≠ 2u is impossible.**
  - For j = 6: μ sits on node u and on {4, 5, 6}, with zero node sums.

**(ii)** By 86.2 and (i), exactly one of (Z12-Reg), (Z12-R1), (Z12-R2) holds.

**(iii) In (Z12-Reg):**
- D(1 − 2u) ≠ 0 by 86.2(c).
- μ_3, μ_4, μ_6 are nonzero at three nodes, so case (b) of 86.3 is out. So c∘Δ_2 = κμ with Δ_2(1) ≠ 0.
- For κ ≠ 0: the node sums of Δ_2 kill P_6 and are not all zero, so Δ_2 sits on at least eight node values and 𝒩 = P_2(c)∘Δ_2.
- A weighted stage i ≤ 11 at node 0 would have q_i = 0. Then e_i − e_1 ∈ 𝒩 would equal w(c)∘Δ_2 with w vanishing at seven nodes. So there is none.

**(iv)** If D(1 − 2u) = 0, (Z12-Reg) is out, and (Z12-R2) has finitely many pairs (u, y) by 86.2(d). ∎

### 3.6 Lemma 86.4: the quadrature lock for b_1 = 0 [PROOF]

**Statement.** In Z = {1, 2}, let q_i = Q(c_i) with Q a cubic at every weighted stage i ∉ {4, 5, 12}. Then D(1 − 2u) = 0 and Q = k·D(1 − t)/(t − 2u).

**Proof.**
- For deg g ≤ 5, b kills q∘g(c). Since b_1 = 0 and q_12 = 0, Lemma 84.1 gives ∫Qg = b_12Q(1)g(1) + [b_4(Q(a) − q_4) + b_5(Q(a) − q_5)]g(a).
- With g = (t − 1)(t − a)h, h ∈ P_3: the quintic Q(t)(t − 1)(t − a) is orthogonal to P_3 and vanishes at 1.
- So it is a multiple of P_5* − P_4*, which is a multiple of (t − 1)D(1 − t). Hence Q(t)(t − a) = k·D(1 − t).
- Q ≠ 0 because q_3 ≠ 0. ∎

Having b_1 = 0 gives one more condition than 84A had, and that condition is D(1 − 2u) = 0. In (Z12-Reg) such a cubic cannot exist.

### 3.7 Lead for (Z12-Reg), κ ≠ 0 [SKETCH]

- The twin functional at the weighted stages i ∉ {4, 5, 12} reads c_i·Û(c_i) + κ′v(c_i)q_i = 0, with deg v ≤ 2 and v(0) ≠ 0.
- Δ_2·(q∘c^k) = 0 for k ≤ 3 gives Σ_{i≥3} b_iq_i²c_i^{k−1} = 0.
- Let Δ_2 sit on 0 and on N ∈ {7, 8} other nodes ν_j. Its node sums are L(ν_j)/(ν_jΠ_N′(ν_j)) with deg L ≤ N − 7.
- A residue count for L·Û·t^k/(v·Π_N), k ≤ 3, then leaves a measure on the roots of v and the node 2u that kills P_3. So L(ρ)Û(ρ) = 0 at each root ρ of v.
- For N = 7, v divides Û, q is a cubic of the node, and 86.4 gives a contradiction.
- Open: N = 8, where one root may belong to L; a root of v at a node; a double root of v.

## 4. Computations to run

**Script CK (session 86).**

*Purpose.* It checks the algebra of 86.1, 86.2 and 86.4, and lists the pairs (u, y) of (Z12-R2) with D(1 − 2u) = 0. It decides no leaf.

*Exact or numerical.* K1 to K13 are exact (sympy). The candidate list is computed at 60 digits from exact roots.

*Confirms.* ALL PASS confirms the identities used in 86.1, 86.2, 86A (K4, K5: E3 has no common root with D(1 − 2u)) and 86.4 (K13).

*Refutes.* A FAIL in K1, K6 or K12 refutes 86.2(c), (d) and with them 86A and 86B(iv). The RESULT line is information for session 88, not a test.

*Expected time.* A few seconds.

```python
import sympy as sp
from mpmath import mp, mpf, sqrt as msqrt

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, y, l0, l1, Yi, Y5 = sp.symbols('t u y l0 l1 Yi Y5')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
a = 2*u

out("K1 (tD)' = 5 D(1-t)  [86.1]", sp.expand(sp.diff(t*D(t), t) - 5*D(1 - t)) == 0)

def K4(p, q):
    return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("K2 Q1 = Uhat/(t-1) is a polynomial", sp.expand(Q1*(t - 1) - Uh) == 0)
E3 = sp.expand(126*sp.diff(t*D(t), t).subs(t, a)*Q1.subs(t, 0) + 5*Q1.subs(t, a))
out("K3 E3 = 5(eps*Q1(0) + Q1(2u))  [86.1(ii)]",
    sp.expand(E3 - 5*(eps*Q1.subs(t, 0) + Q1.subs(t, a))) == 0)
pR = sp.Poly(sp.expand(D(1 - a)), u)
out("K4 gcd(E3, D(1-2u)) = 1  [exact]", sp.gcd(sp.Poly(E3, u), pR).degree() == 0)
out("K5 (2u-1)E3 = 5 K4(2u,2u) mod D(1-2u)",
    sp.rem(sp.Poly(sp.expand(E3*(a - 1) - 5*K4(a, a)), u), pR).is_zero)

nu = 2*u**4/(15*D(a))
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
P = t**2 - t**3/(2*u)
Th = G1 + nu*t*D(t) + (t - a)*(l0 + l1*t)*P
out("K6 Theta(0) = Theta(2u) = 0, Theta'(0) = 5nu/126, Theta'(2u) = 5 nu D(1-2u)",
    sp.simplify(Th.subs(t, 0)) == 0 and sp.simplify(Th.subs(t, a)) == 0
    and sp.simplify(sp.diff(Th, t).subs(t, 0) - 5*nu/126) == 0
    and sp.simplify(sp.diff(Th, t).subs(t, a) - 5*nu*D(1 - a)) == 0)
lam_u = 7*u**2/30 + 2*nu*D(u)/u**2
out("K7 Theta(u) = 0 when lambda(u) = 7u^2/30 + 2 nu D(u)/u^2",
    sp.simplify(Th.subs(t, u).subs(l0, lam_u - l1*u)) == 0)

Y4 = -2*u**2
M = sp.Matrix([[u, a, a], [u**2, 4*u**2, 4*u**2], [u**2/2, Y4, Y5]])
out("K8 determinant of the row system = 2u^3 (Y5 - Y4)", sp.expand(M.det() - 2*u**3*(Y5 - Y4)) == 0)
def row(c, Yv):
    rhs = sp.Matrix([c**2/2 - Yv, c**3/3 - 2*u*Yv/3, (u - c)*Yv])
    return [sp.simplify(v) for v in M.LUsolve(rhs)]
r2 = row(a, Yi)
out("K9 node 2u: a_i5 = 0, a_i4 = (Y_i + 2u^2)/(6u), a_i3 = 4u/3 - 4Y_i/(3u)",
    sp.simplify(r2[2]) == 0 and sp.simplify(r2[1] - (Yi + 2*u**2)/(6*u)) == 0
    and sp.simplify(r2[0] - (4*u/3 - 4*Yi/(3*u))) == 0)
out("K10 (c,Y) = (u, u^2/2) gives row 3 and (0,0) gives the zero row",
    all(sp.simplify(v) == 0 for v in row(u, u**2/2))
    and all(sp.simplify(v) == 0 for v in row(sp.Integer(0), sp.Integer(0))))

H1 = sp.expand(8*u**4*D(y) - D(a)*y**2*(3*y**2 - 15*u*y + 20*u**2))
Thy = G1.subs(t, y) + nu*y*D(y) + (y - a)*(u*y/2)*P.subs(t, y)
out("K11 Theta(y) with lambda(y) = u y/2 equals y*H1/(60 D(2u))  [(H1) = 38C's equation]",
    sp.simplify(Thy*60*D(a)/y - H1) == 0)
out("K12 H1(2u) = 0 and dH1/dy(2u) = 20 u^3 D(1-2u)",
    sp.expand(H1.subs(y, a)) == 0
    and sp.expand(sp.diff(H1, y).subs(y, a) - 20*u**3*D(1 - a)) == 0)

s = sp.symbols('s')
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*(t - 1)*(t - s), (t, 0, 1)))
ratio = sp.cancel(G.det()/D(1 - s))
out("K13 det of the form (Q,h) -> int Q h (t-1)(t-s) on cubics is a nonzero constant times D(1-s)  [86.4]",
    ratio.is_number and ratio != 0)

def q2m(r):
    r = sp.Rational(r)
    return mpf(int(r.p))/mpf(int(r.q))
def ev(expr, uu):
    v = mpf(0)
    for c in sp.Poly(expr, u).all_coeffs():
        v = v*uu + q2m(c)
    return v
rts = pR.real_roots()
out("K14 D(1-2u) has four real roots", len(rts) == 4)
hc = sp.Poly(H1, y).all_coeffs()
dbl = (len(hc) == 5)
cand = 0
for r_ in rts:
    uu = mpf(str(sp.N(r_, 58)))
    aa = 2*uu
    h4, h3, h2, h1, h0 = [ev(c, uu) for c in hc]
    q2 = h4
    q1 = h3 + 2*aa*q2
    q0 = h2 + 2*aa*q1 - aa**2*q2
    rem = max(abs(h1 - (-2*aa*q0 + aa**2*q1)), abs(h0 - aa**2*q0))
    dbl = dbl and rem < mpf('1e-45')
    disc = q1**2 - 4*q2*q0
    line = "u = " + mp.nstr(uu, 25) + "  (2u = " + mp.nstr(aa, 15) + ", D(2u) = " + mp.nstr(ev(D(a), uu), 10) + ")"
    if abs(q2) < mpf('1e-40'):
        print(line, " quadratic degenerates: inspect by hand", flush=True)
        continue
    if disc < 0:
        print(line, " no real y (disc = " + mp.nstr(disc, 8) + ")", flush=True)
        continue
    for yy in ((-q1 - msqrt(disc))/(2*q2), (-q1 + msqrt(disc))/(2*q2)):
        adm = min(abs(yy), abs(yy - uu), abs(yy - aa)) > mpf('1e-30')
        cand += 1 if adm else 0
        print(line, " y = " + mp.nstr(yy, 25), " admissible (y not in {0,u,2u}):", adm, flush=True)
out("K15 at every root of D(1-2u), y = 2u is a double root of H1  [60 digits]", dbl)
print("RESULT: (Z12-R2) with D(1-2u) = 0 has", cand,
      "candidate pairs (u, y) [roots exact, values at 60 digits]; this is a list, not a decision", flush=True)
print("VERDICT: algebra of 86.1, 86.2, 86.4 confirmed; no leaf is decided by this script" if ok_all
      else "VERDICT: an identity failed; see the FAIL lines", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 87, 2026-12-16 09:58, 16 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH, CI, CJ or CK. This session works on leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}, piece (Z12-Reg) with κ ≠ 0. It is not closed: a hand proof cuts it to three explicit residuals.

- **R.** Session 86 (86.1, 86.2, 86.3, 86B, 86.4) is re-derived and stands. One scope remark: 86B(i), which excludes the triple {4, 5, 7}, uses b_6 ≠ 0. So 86.2 is weight-free, but 86B(i) is not.
- **Lemma 87.1 (rational lock) [PROOF].** In (Z12-Reg) with κ ≠ 0, let n ∈ {7, 8} be the number of node values of stages 3 to 11, L the numerator of the node sums of Δ_2 (deg L ≤ n − 7), and v the quadratic of the twin functional. Then v divides L·Û, and deg(tÛ) − deg v ≤ n − 4 − deg L. This writes out session 86's sketch 3.7, including its three "delicate points" (a root of v at a node, a double root, a root shared with L) and the case deg v < 2.
- **Lemma 87.2 (deviation) [PROOF].** Where ℓ·q equals a polynomial Q of the node (ℓ = 1, or ℓ = t − σ with L = l·ℓ), the deviations d_i = ℓ(c_i)q_i − Q(c_i) have zero Δ_2-weighted sum at every node. So d_i = 0 at every simple stage with q_i ≠ 0.
- **Theorem 87A [PROOF, given 86B, 81.1(e)'s independence, 85.1's row data].** (Z12-Reg) with κ ≠ 0 is empty except:
  - **(Z12-σ):** n = 8 and v = v_2(t − 1)(t − σ) with L = l(t − σ), or v = v_1(t − 1) with L constant (σ = ∞). Then (c_i − σ)·q_i = k·c_i·Q̂_1(c_i) on stages 3, 6, …, 11 (for σ = ∞: q_i = k·c_i·Q̂_1(c_i)), with Q̂_1 = Û/(t − 1).
  - **(Z12-d):** n = 8, v = v_2(t − σ)², L = l(t − σ), and σ is the node of a stage i_0 ≥ 8 with q_{i_0} = 0 and Û(σ) = 0.
  - **(Z12-7):** n = 7; a stage j ≥ 8 shares the node ρ of one of the stages 3, 6, 7, and v = v_2(t − ρ)(t − 1), Û(ρ) = 0.

  Two devices close everything else:
  - the cubic x·q = P(c) of rows 3, 6, 7 cannot equal −δx·tÛ/(κv), because Û = k·t(t − 2u)·v contradicts ∫tÛp = 2u·p(2u);
  - a polynomial of degree ≤ 5 vanishing at 0 and 2u and orthogonal to P_3 would force D(2u) = 0.
- **Proposition 87B [PROOF of the reduction; the list NEEDS COMPUTATION].** In (Z12-σ) the nodes c_6, c_7 are the roots of an explicit quadratic in (u, σ), and rows 6, 7 give one equation F(u, σ) = 0. For σ = ∞ this is a univariate equation E_∞(u) = 0. Script CL lists its admissible real roots (outcome unknown).

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A; BZ |
| same, case (a): μ on two nodes; κ = 0; (Xaκ4) | empty | 76A–80A; CB, CD, CE, CG |
| same, (Xaκ7), b_1 = 0 | empty: proof | 81.1, 86.1, 86.2, 86A |
| same, (Xaκ7), b_1 ≠ 0 | univariate tests (CI pending); (Xaκ7-0B): 24 × 18 linear test (CJ pending) | 81.1–85A |
| L-α3Z, M = 0, Z = {1,2}, (Z12-Reg), κ ≠ 0 | **empty except (Z12-σ), (Z12-d), (Z12-7)** | 86B, 87.1, 87.2, 87A |
| same, (Z12-Reg) with κ = 0; (Z12-R1); (Z12-R2) | open: framed | 86.3, 86B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. (Z12-σ) is a consistent-looking rational shape for q (the quadrature lock is automatic there), so it is the place to watch. It has not been tested as a candidate.

**Resting on.** Cited and not visible to me: 13A, 49A (dim N_5 = 2, μ ∈ N_5, q_12 = 0), 31A and 42B (the basis of D_5 behind the row equations), 80.1 (D(2u) ≠ 0 and the row equations), Fang's Lemma 6. Re-proved here: the twin identity and the facts on Û (3.1).

**Agenda.**
- R: settled through session 86.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in the last two sessions.

**Plan** (about 14 sessions left).
- 88: (Z12-σ) by rows 6 to 8 and the weights; (Z12-Reg) with κ = 0.
- 89: (Z12-R1), (Z12-R2), (Z12-d), (Z12-7).
- 90: Z′ = T = {2, t}.
- 91: |Z′| = 4, 5, 6.
- 92–93: M = 1 with m = 1.
- 94–95: L-L2, L-K, L-M1m3.
- 96–97: F.
- 98: H.
- 99–100: G.

**Where session 88 should start.**
1. Referee 87.1. Check hardest the step "V divides H − h locally", and the count deg V = deg v + 1 when v has roots at nodes.
2. (Z12-σ): unknowns u and σ. Use F(u, σ) = 0 from 87B, then row 8 as in 81.1(d). The weights follow from b_i = K(c_i − σ)²/(Q̂_1(c_i)Π′(c_i)) on stages 3, 6, …, 11 **[SKETCH]**, and the nine quadrature conditions are the test.
3. (Z12-Reg), κ = 0: Δ_2 sits on node 0, so a weighted stage g at node 0 has Δ_2(g) = −Δ_2(1). Follow 76.2 and 76A.

```json
{"session": 87, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-Reg) with kappa != 0: not closed, cut by hand proof to three residuals. Session 86 refereed: 86.1, 86.2, 86.3, 86B, 86.4 stand (scope remark: 86B(i) uses b_6 != 0, so only 86.2 is weight-free). New, hand proofs: Lemma 87.1 (rational lock): with n in {7,8} the number of node values of stages 3..11, L the numerator of the node sums of Delta_2 and v the quadratic of the twin functional, v divides L*Uhat and deg(t*Uhat) - deg v <= n - 4 - deg L (residue argument, uniform in roots of v at nodes, double roots, deg v < 2). Lemma 87.2: deviations from the polynomial form have zero Delta_2-weighted node sums. Theorem 87A: (Z12-Reg), kappa != 0 is empty except (Z12-sigma): n = 8, v = v2 (t-1)(t-sigma) with L = l (t-sigma), sigma = infinity allowed, where (c - sigma) q = k c Q1(c) on stages 3,6..11 with Q1 = Uhat/(t-1); (Z12-d): n = 8, v = v2 (t-sigma)^2 with sigma the node of a stage i0 >= 8 having q = 0; (Z12-7): n = 7, a stage j >= 8 at the node rho of one of stages 3,6,7 and v = v2 (t-rho)(t-1). Closing devices: x q = P(c) on rows 3,6,7 is incompatible with Uhat = k t (t-2u) v, and a quintic vanishing at 0 and 2u orthogonal to cubics forces D(2u) = 0. Proposition 87B: in (Z12-sigma) rows 6,7 give c_6, c_7 as roots of an explicit quadratic and one equation F(u,sigma) = 0, univariate E_inf(u) = 0 for sigma = infinity; Script CL checks the lock on synthetic data and lists the admissible roots of E_inf (outcome unknown; a list, not a decision). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI and CJ; Z = {1,2}: (Z12-sigma), (Z12-d), (Z12-7), (Z12-Reg) with kappa = 0, (Z12-R1), (Z12-R2); Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure; (Z12-sigma) is a consistent-looking shape, not yet tested. Nothing run.",
 "status": {"R": "settled through session 86", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e}: case (b) empty, case (a) empty for kappa = 0, (Xak4), and (Xak7) with b_1 = 0; (Xak7) with b_1 != 0 reduced to Scripts CI and CJ (pending); Z = {1,2}: (Z12-Reg) with kappa != 0 cut to (Z12-sigma), (Z12-d), (Z12-7) (87A); (Z12-Reg) with kappa = 0, (Z12-R1), (Z12-R2) open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 87.1; then (Z12-sigma) by rows 6-8 and the weight formula; then (Z12-Reg) with kappa = 0",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 86.1 [CHECKED].** Both sides expand to 5t⁴ − (80/9)t³ + 5t² − (20/21)t + 5/126; I recomputed the five coefficients of 5·D(1 − t).

**Lemma 86.2 [CHECKED].**
- (o): the determinant is 2u³(Y_5 − Y_4). At c_i = 2u, I solved the system again: a_i5 = 0, a_i4 = (Y_i + 2u²)/(6u), a_i3 = 4u/3 − 4Y_i/(3u).
- (a) to (c) follow as written.
- (d): ∂_y(H1) at y = 2u is 8u⁴D′(2u) + 4u³D(2u) = 4u³·(tD)′(2u) = 20u³·D(1 − 2u).

**Theorem 86B [CHECKED], with one scope remark.**
- (i): ρ_0 has zero sum, and ρ_0A = 0 because rows 4, 5, j are affine in Y. The level-5 form of 78.1 holds, since a product of degree ≤ 5 has at most one factor of degree ≥ 3.
- N_5 = span(μ, ρ_0), and both sub-cases (α = 0, α ≠ 0) are correct.
- **Scope.** The exclusion of the triple {4, 5, 7} ends with "μ_6 = 0 but Y_6 ≠ 0", which needs b_6 ≠ 0. It holds in Z = {1, 2}. It does not transfer to patterns where stage 6 may have zero weight (Z′ = T, |Z′| ≥ 4). Session 86's remark "86.2 needs no weights" is right for 86.2 only.

**Proposition 86.3, Lemma 86.4 [CHECKED].** No error.

## 3. Work

### 3.1 Setting and facts

(Z12-Reg) with κ ≠ 0: M = 0, T = {2}, b_1 = b_2 = 0, rows 6, 7 regular, c∘Δ_2 = κμ, Δ_2(1) ≠ 0. Write a = 2u, 𝒮 = {3, 6, …, 11} (all weighted), R(t) = −δ·tÛ(t)/(κ·v(t)).

- **(F1) Twin functional.** Λ = q_5e_4 − q_4e_5 = δ(b∘Û(c) + ε̂e_1) + v(c)∘Δ_2 with deg v ≤ 2 (86.3(b), and 𝒩 = P_2(c)∘Δ_2 by 86B(iii)). Stage 1 gives v(0)·Δ_2(1) = −δε̂ ≠ 0, so v(0) ≠ 0.
- **(F2)** No stage 3 to 11 sits at node 0 (86B(iii)). Δ_2(i) = κb_iq_i/c_i for 3 ≤ i ≤ 11, and Δ_2(2) = Δ_2(12) = 0.
- **(T)** For i ∈ 𝒮: κ·v(c_i)·q_i = −δ·c_i·Û(c_i). So q_i = R(c_i) where v(c_i) ≠ 0, and Û(c_i) = 0 where v(c_i) = 0.
- **(F3)** Û(1) = 0 and ∫_0^1 tÛp = a·p(a) for p ∈ P_3 (pair Λ with c·p(c)). So Û ≠ 0, and tÛ ⊥ (t − a)P_2.
- **(F4)** S(g) := Σ_{i=3}^{11} Δ_2(i)·q_i·g(c_i) = 0 for g ∈ P_3, because Δ_2 kills q∘c^k ∈ E_6 for k ≤ 3.
- **(F5) Node sums.** Let ν_0 = 0 and ν_1, …, ν_n be the node values of stages 3 to 11, with Π = Π_j(t − ν_j). The node sums s_j of Δ_2 kill P_6 and s_0 ≠ 0. So n ∈ {7, 8} and s_j = L(ν_j)/Π′(ν_j) with deg L ≤ n − 7, L(0) ≠ 0. Write Φ(f) = Σ_j s_jf(ν_j); Φ(p) = 0 when deg(Lp) ≤ n − 1.
  - For n = 8 the nodes u, a, c_6, …, c_11 are distinct.
  - For n = 7, L is constant, every s_j ≠ 0, and there is exactly one coincidence.
- **(F6) Rows.** x·q_i = P(c_i) = c_i²(1 − c_i/(2u)) at i = 3, 6, 7. The nodes u, c_6, c_7 are distinct and outside {0, a}. D(a) ≠ 0 (85.1).

### 3.2 Lemma 87.1 (rational lock) [PROOF]

**Statement.** (a) v divides L·Û. (b) deg(tÛ) − deg v ≤ n − 4 − deg L.

**Proof.** Let d = deg v.
- **Bad nodes.** B = {a} ∪ {ν_j, j ≥ 1 : v(ν_j) = 0}. A node p ∈ B ∖ {a} carries a stage of 𝒮, so Û(p) = 0 by (T).
- Put π = Π_{p ∈ B∖{a}}(t − p), v = π·v°, Û = π·Û°, E = (t − a)π, V = v°·E. Then deg V = d + 1.
- At a node outside B every stage is in 𝒮 with q = R(node). So S(g) = Σ_{ν_j ∉ B} s_jR(ν_j)g(ν_j) + Σ_{p ∈ B} θ_pg(p), with θ_p = Σ_{c_i = p} Δ_2(i)q_i.
- **The rational function.** F_g = L·R·g/Π = H·g/V, with H = −(δ/κ)·L·Û°/Π_good and Π_good the product over the nodes outside B.
  - H is analytic at the roots of V.
  - F_g is regular at 0, because R(0) = 0.
  - Its poles are the good nodes, with residue s_jR(ν_j)g(ν_j), and the roots of V.
- **Residue theorem.** The numerator of F_g has degree ≤ (n − 7) + 4 − |B| + 1 + deg g, and the denominator has degree d − |B| + 1 + n. So the residues sum to zero for deg g ≤ d + 1.
- With (F4), for g ∈ P_d: Σ_{V(ρ)=0} Res_ρ(Hg/V) = Σ_{p∈B} θ_pg(p) = Σ_{V(ρ)=0} Res_ρ(hg/V), where h = Σ_{p∈B} θ_p·V/(t − p) is a polynomial divisible by v°.
- **Nondegeneracy.** If G is analytic at the roots of V and Σ Res(Gg/V) = 0 for all g ∈ P_{deg V − 1}, then G/V is analytic there.
  - Replace G by its Hermite remainder G_0 modulo V (deg G_0 < deg V).
  - If G_0 ≠ 0 has degree e, the test g = t^{deg V − 1 − e} gives the residue sum lc(G_0)/lc(V) ≠ 0.
- So V divides H − h locally. Since v° | V and v° | h, v° divides H locally, that is v° | L·Û°. Hence v | L·Û. This is (a).
- **(b).** Now Σ_{V(ρ)=0} Res F_g = Σ θ_pg(p) for every polynomial g, so S(g) = −Res_∞F_g. By (F4) the Laurent coefficients of t^{−1}, …, t^{−4} of F_1 at ∞ vanish. F_1 has order deg L + deg R − n − 1 ≤ −3 there, so this order is ≤ −5. ∎

**Consequence (two cases).**
- **(A)** v | Û. Then Q := R is a polynomial with Q(0) = 0 and deg Q ≤ n − 4 − deg L. That is 3, except 4 when n = 8 and L is constant.
- **(B)** v ∤ Û. Then n = 8, L = l(t − σ), v = (t − σ)v′ with v′ | Û, and Q_4 := (t − σ)R = −δtÛ/(κv′) is a polynomial of degree ≤ 4 with Q_4(0) = 0.

### 3.3 Lemma 87.2 (deviation) [PROOF]

Let ℓ = 1 and Q as in (A), or ℓ = t − σ and Q = Q_4 as in (B). Put d_i = ℓ(c_i)q_i − Q(c_i) for 3 ≤ i ≤ 11.

- d_i = 0 at every stage of 𝒮 with v(c_i) ≠ 0.
- For g with deg(ℓg) ≤ 3: Σ_i Δ_2(i)·d_i·g(c_i) = S(ℓg) − Φ(Qg) = 0. Here Φ(Qg) = 0 since deg(LQg) ≤ n − 1 (case A: g ∈ P_3; case B: g ∈ P_2), and the term at node 0 vanishes with Q(0).
- The sum lives on a and the node-roots of v. In (B) a stage at node σ has Δ_2 = 0, because L(σ) = 0. So there are at most 3 points in (A) and 2 in (B), and each node sum Σ_{c_i = p} Δ_2(i)d_i vanishes.
- **Hence d_i = 0 at every stage of 𝒮 that is alone at its node and has q_i ≠ 0.** ∎

### 3.4 Two closing devices [PROOF]

**(P)** If q_i = Q(c_i) at i = 3, 6, 7 with Q = R a polynomial of degree ≤ 3, there is a contradiction.
- xQ − P is a cubic vanishing at 0, u, c_6, c_7, so xQ = P.
- Then Û = k·t(t − a)·v with k = κ/(2uδx) ≠ 0.
- (F3) with p = (t − a)v gives k·∫t²(t − a)²v² = 0, so v = 0. This contradicts v(0) ≠ 0.

**(Rad)** Let Ξ ≠ 0 have degree ≤ 5, Ξ(0) = Ξ(a) = 0 and Ξ ⊥ P_3. Then Ξ = k·tD(t) (the fact of Appendix 2, section 1), so D(a) = 0. This contradicts (F6).

Also used: for w of degree ≤ 1, (t − 1)P_2 + w·P_2 = P_3 exactly when w(1) ≠ 0.

### 3.5 Theorem 87A [PROOF]

**Quadrature lock** (84.1 in this setting). For h with deg(ℓh) ≤ 5 and deg(Qh) ≤ 8: ∫Qh = −Σ_{i≥3} b_id_ih(c_i). It uses b·(q∘ℓ(c)h(c)) = 0, the degree-8 rule and b_1 = b_2 = 0; stage 12 counts as a deviation at node 1.

**n = 8, case (A), deg Q ≤ 3.** Stages 3, 6, 7 are simple with q ≠ 0, so d_i = 0 there by 87.2. (P) gives a contradiction.

**n = 8, case (A), deg Q = 4.** Then L is constant and deg v ≤ 1.
- Every s_j ≠ 0, so every stage of 𝒮 is simple with q ≠ 0, and q = Q(c) on all of 𝒮.
- Lock with h = (t − a)(t − 1)h_2: Q(t − a) ⊥ (t − 1)P_2.
- (F3) with vQ = −(δ/κ)tÛ: Q(t − a) ⊥ v·P_2.
- If v(1) ≠ 0, then Ξ = Q(t − a) ⊥ P_3, and (Rad) gives a contradiction.
- So v = v_1(t − 1) and q = k·c·Q̂_1(c) on 𝒮. This is **(Z12-σ) with σ = ∞**.

**n = 8, case (B), σ not the node of a stage of 𝒮.**
- By 87.2 the only deviations are at stages 4, 5, 12. A stage at node 1 with v′(1) = 0 is simple with Δ_2 ≠ 0.
- Lock: Q_4(t − a) ⊥ (t − 1)P_2. (F3): Q_4(t − a) ⊥ v′·P_2.
- If v′(1) ≠ 0, (Rad) gives a contradiction.
- So v = v_2(t − σ)(t − 1) and (c_i − σ)q_i = k·c_iQ̂_1(c_i) on 𝒮. This is **(Z12-σ)**.

**n = 8, case (B), σ = c_{i_0} with i_0 ∈ 𝒮.**
- s = 0 there, so q_{i_0} = 0 and i_0 ≥ 8. Û(σ) = 0 by (T).
- v′(σ) ≠ 0 would give v | Û, which is case (A). So v = v_2(t − σ)². This is **(Z12-d)**.
- Here the lock gives only Q_4(t − a)(t − σ) ⊥ P_2, which (F3) already implies.

**n = 7.** L is constant, so case (A) holds with deg Q ≤ 3, and every node sum is nonzero.
- If the coincidence is a stage j at node a (then j ≥ 8), or a pair that avoids stages 3, 6, 7, or a pair at a node with v ≠ 0, then q = Q(c) at 3, 6, 7 and (P) closes it.
- Otherwise i ∈ {3, 6, 7} and j ≥ 8 share a node ρ with v(ρ) = 0 and v = (t − ρ)v′.
  - Other deviations vanish by 87.2.
  - Lock: Q(t − a)(t − ρ) ⊥ (t − 1)P_2. (F3): Q(t − a)(t − ρ) ⊥ v′·P_2.
  - If v′(1) ≠ 0 or v′ is constant, (Rad) applies, because Ξ = Q(t − a)(t − ρ) has degree ≤ 5.
  - So v = v_2(t − ρ)(t − 1). This is **(Z12-7)**. ∎

**Remark.** In (Z12-σ) the quadrature lock reduces to tÛ ⊥ (t − a)P_2, which holds identically. So the scalar conditions used so far do not obstruct (Z12-σ); rows 6 and above must decide it.

### 3.6 Proposition 87B: (Z12-σ) at rows 6, 7 [PROOF of the reduction]

- (F6) and the shape of q give, at t = u, c_6, c_7: κ″·Q̂_1(t) = t(1 − t/(2u))(t − σ), with κ″ = xk. For σ = ∞: κ″·Q̂_1(t) = t(1 − t/(2u)).
- For σ = ∞:
  - G(t) = κ″Q̂_1(t) − t + t²/(2u) is a cubic vanishing at u, c_6, c_7. G = 0 would give xQ = P, excluded by (P).
  - So κ″ = u/(2Q̂_1(u)), and c_6, c_7 are the two roots of G_q = G/(t − u).
- By 81.1(c) (rows only), Θ = Θ_0 + λ_1(t − u)(t − a)P vanishes at c_6 and c_7, where Θ_0 has λ ≡ λ(u). Eliminating λ_1 from the two remainders modulo G_q gives one polynomial equation **E_∞(u) = 0**.
- For finite σ the same steps give a quartic identity, a quadratic for c_6, c_7 with coefficients in (u, σ), and one equation F(u, σ) = 0.

**[NEEDS COMPUTATION]** The admissible real roots of E_∞: Script CL.

## 4. Computations to run

**Script CL (session 87).**

*Purpose.* Part A checks the facts (F3) and (Rad). Part B tests Lemma 87.1 on exact synthetic data: nine rational nodes, node sums L/Π′, and eight choices of (L, Û, v). Part C computes E_∞(u) of 87B and lists its admissible real roots with c_6, c_7.

*Exact or numerical.* Parts A and B are exact. In Part C the polynomial E_∞ and the root isolation are exact; c_6, c_7 are evaluated at 40 digits.

*Confirms.* ALL PASS confirms the algebra of 3.1, 3.2 and 3.4. In Part B the measure reduces to a point mass at a (rank ≤ 1) exactly in the four cases where both clauses of 87.1 hold, and not (rank 2) in the four where one fails.

*Refutes.* A FAIL in L4 refutes 87.1 as stated. A FAIL in L1 to L3 refutes (F3) or (Rad), and with them 87A. The RESULT line of Part C is a list for session 88, not a decision; an empty list would close (Z12-σ) with σ = ∞.

*Expected time.* Parts A and B: seconds. Part C: probably under three minutes; the exact root isolation is the slow step.

```python
import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
a = 2*u
def K4(p, q):
    return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))

# ---- Part A: facts (F3) and (Rad)
out("L1 Uhat(1) = 0", sp.expand(Uh.subs(t, 1)) == 0)
out("L2 int t*Uhat*t^k = (2u)^(k+1) for k <= 3, and int Uhat = 1 - eps",
    all(sp.expand(sp.integrate(Uh*t**(k + 1), (t, 0, 1)) - a**(k + 1)) == 0 for k in range(4))
    and sp.expand(sp.integrate(Uh, (t, 0, 1)) - 1 + eps) == 0)
M = sp.Matrix(4, 5, lambda k, j: sp.integrate(t**(j + 1 + k), (t, 0, 1)))
out("L3 quintics vanishing at 0 and orthogonal to P_3 form a line spanned by t*D",
    M.rank() == 4 and all(sp.integrate(t*D(t)*t**k, (t, 0, 1)) == 0 for k in range(4)))

# ---- Part B: Lemma 87.1 on synthetic exact data (n = 8)
nodes = [R(0), R(1, 3), R(1, 7), R(2, 5), R(3, 5), R(5, 7), R(4, 5), R(8, 9), R(10, 11)]
a0 = nodes[1]
Pi = sp.Poly(sp.prod([t - n for n in nodes]), t)
dPi = Pi.diff(t)
def lock_rank(L, U, v):
    m = [R(0)]*4
    for n in nodes[2:]:
        w = sp.sympify(L).subs(t, n)*n*U.subs(t, n)/(v.subs(t, n)*dPi.eval(n))
        m = [m[k] + w*n**k for k in range(4)]
    return sp.Matrix([m, [a0**k for k in range(4)]]).rank()
c3 = t**3 - t + 2
v2 = (t - 3)*(2*t + 1)
tests = [("A: v | U, deg R = 3, L linear", t - 2, v2*(t**2 + t + 3), v2, 1),
         ("B: L, v share the root 3, v/(t-3) | U", t - 3, (2*t + 1)*c3, v2, 1),
         ("B2: v = (t-3)^2, L = t-3, U simple zero at 3", t - 3, (t - 3)*c3, (t - 3)**2, 1),
         ("C: L constant, v linear, deg R = 4", 1, (t - 3)*c3, t - 3, 1),
         ("N1: generic U", t - 2, t**4 + t + 1, v2, 2),
         ("N2: v | U but deg R = 4 with L linear", t - 2, (t - 3)*c3, t - 3, 2),
         ("N3: one root of v not in L*U", t - 2, (2*t + 1)*c3, v2, 2),
         ("N4: double root of v, simple zero of U", t - 2, (t - 3)*c3, (t - 3)**2, 2)]
good = True
for name, L, U, v, want in tests:
    r = lock_rank(L, U, v)
    hit = (r <= 1) if want == 1 else (r == 2)
    good = good and hit
    print("   ", name, ": rank", r, "(expected", "<= 1" if want == 1 else "2", ")", flush=True)
out("L4 Lemma 87.1: point mass at a exactly when v | L*U and deg R <= n-4-deg L  [exact]", good)

# ---- Part C: E_inf(u) of Proposition 87B (sigma = infinity)
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
Q1u = sp.expand(Q1.subs(t, u))
Gn = sp.expand(u**2*Q1 - Q1u*t*(2*u - t))          # = 2u*Q1(u)*G(t)
Gq, rG = sp.div(Gn, t - u, t)
Gq = sp.expand(Gq)
out("L5 G(u) = 0 and G/(t-u) is a quadratic in t", sp.expand(rG) == 0 and sp.degree(Gq, t) == 2)
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t)
                + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))   # 60u D(2u) Theta_0
Th1 = sp.expand((t - u)*(t - a)*(2*u*t**2 - t**3))                       # 2u (t-u)(t-2u) P
out("L6 Theta_0(u) = 0 identically", sp.expand(Th0.subs(t, u)) == 0)
r0 = sp.Poly(sp.prem(Th0, Gq, t), t)
r1 = sp.Poly(sp.prem(Th1, Gq, t), t)
E = sp.Poly(sp.expand(r0.coeff_monomial(1)*r1.coeff_monomial(t)
                      - r0.coeff_monomial(t)*r1.coeff_monomial(1)), u)
print("    raw degree of E_inf in u:", E.degree(), flush=True)
gc = sp.Poly(Gq, t).all_coeffs()
cand = 0
if E.is_zero:
    print("RESULT: E_inf vanishes identically: rows 6, 7 do not constrain u (inspect by hand)", flush=True)
else:
    for f in (u, D2, gc[0], Q1u, D(1 - a)):
        fp = sp.Poly(sp.expand(f), u)
        while True:
            g = sp.gcd(E, fp)
            if g.degree() <= 0:
                break
            E = sp.quo(E, g)
    Es = E.sqf_part()
    print("    degree after removing the factors u, D(2u), lc(Gq), Q1(u), D(1-2u):", Es.degree(), flush=True)
    ivs = Es.intervals(eps=R(1, 10**30))
    print("    number of real roots:", len(ivs), flush=True)
    for (lo, hi), _ in ivs:
        u0 = (lo + hi)/2
        g2, g1, g0 = [sp.N(c.subs(u, u0), 40) for c in gc]
        disc = g1**2 - 4*g2*g0
        if disc <= 0:
            print("    u =", sp.N(u0, 20), ": c_6, c_7 not real and distinct", flush=True)
            continue
        c6 = (-g1 - sp.sqrt(disc))/(2*g2)
        c7 = (-g1 + sp.sqrt(disc))/(2*g2)
        uu = sp.N(u0, 40)
        adm = all(min(abs(c), abs(c - uu), abs(c - 2*uu)) > sp.Float('1e-15') for c in (c6, c7))
        cand += 1 if adm else 0
        print("    u =", sp.N(u0, 20), " c_6, c_7 =", sp.N(c6, 20), sp.N(c7, 20),
              " admissible (real, distinct, not in {0,u,2u}):", adm, flush=True)
    print("RESULT: (Z12-sigma) with sigma = infinity has", cand,
          "admissible roots u of E_inf [E_inf and isolation exact; c_6, c_7 at 40 digits];",
          "a list for session 88, not a decision (0 would close this sub-case)", flush=True)
print("VERDICT: algebra of 87.1 and of the closing devices confirmed [exact]; no leaf is decided" if ok_all
      else "VERDICT: an identity failed; see the FAIL lines", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 88, 2026-12-16 10:13, 16 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH to CL. This session works on leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}, piece (Z12-Reg) with κ ≠ 0, residual **(Z12-σ)**. It is not closed. Hand proofs reduce its scalar part to one unknown, u, and Script CM decides the sub-case σ = ∞ (outcome unknown).

- **R.** Lemma 87.1 is re-derived, including the two points session 87 flagged, and stands. Lemma 87.2 and the n = 8 cases of Theorem 87A, which define (Z12-σ), are re-derived and stand. I read the n = 7 case and did not re-derive it; nothing here uses it.
- **Lemma 88.1 (rows 6 to 8) [PROOF, given 86B, 81.1(c),(d), 85.1].**
  - c_6, c_7 are the two further roots of an explicit cubic G_σ.
  - The condition from rows 6 and 7 is F(u, σ) = F_0(u) + σF_1(u) = 0. It is **linear in σ**, and F_1 is session 87's E_∞ up to sign. So σ = −F_0(u)/F_1(u), and σ = ∞ exactly when F_1(u) = 0.
  - Row 8 is a linear equation for c_8.
- **Lemma 88.2 (weights) [PROOF].**
  - b_i = K(c_i − σ)²/(Q̂_1(c_i)Π′(c_i)) on stages 3, 6, …, 11, with K = ε̂·2u·Π_𝒮(0)/σ².
  - The quadrature conditions are equivalent to a six-point rule on {0, 2u, 1} and the roots of Q̂_1. Its node polynomial is orthogonal to P_2 automatically.
  - What remains is three linear equations for E(t) = (t − c_9)(t − c_10)(t − c_11), plus the values of b_4 + b_5 and b_12.
  - The twin functional at stage 1 is the weight condition at node 0, by the identity ∫(t − 2u)Û = 2u·ε̂. So it gives no equation.
- **Lemma 88.3 (node 2u) [PROOF].**
  - The twin functional at stages 4, 5 gives b_4, b_5.
  - Δ_2·(q∘q) = 0 gives Y_4Y_5 in closed form.
  - The node sum of Δ_2 at 2u and the weight condition at 2u are one and the same test T.
- **Theorem 88A [PROOF of the reduction; the decision NEEDS COMPUTATION].** Outside an explicit degenerate set, every scalar of (Z12-σ) is a function of u, and one equation T(u) = 0 remains. For σ = ∞ there are two equations, F_1(u) = 0 and T(u) = 0, in one unknown. Script CM decides this, with F_1 and its root isolation exact and T at 50 digits. For finite σ, CM lists the sign changes of T on a grid; that is a list, not a decision.
- **Count, not a proof.** At each surviving u, rows 9 to 12 and columns 6 to 11 of D(1) and Δ_2 give 24 linear equations for 18 entries and κ/x, as in 85A.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}, case (b) | empty: proof | 73.1–75A; BZ |
| same, case (a): μ on two nodes; κ = 0; (Xaκ4) | empty | 76A–80A; CB, CD, CE, CG |
| same, (Xaκ7), b_1 = 0 | empty: proof | 81.1, 86.1, 86.2, 86A |
| same, (Xaκ7), b_1 ≠ 0 | univariate tests (CI pending); 24 × 18 linear test (CJ pending) | 81.1–85A |
| Z = {1,2}, (Z12-Reg), κ ≠ 0: **(Z12-σ), σ = ∞** | **two equations in u; CM pending** | 87A, 88.1–88A |
| same: **(Z12-σ), σ finite** | **σ = σ(u), one equation T(u) = 0; then a linear test (not yet written)** | 87A, 88.1–88A |
| same: (Z12-d), (Z12-7) | open: framed | 87A |
| Z = {1,2}: (Z12-Reg) with κ = 0; (Z12-R1); (Z12-R2) | open: framed | 86.3, 86B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. For finite σ the scalar system of (Z12-σ) is square (one unknown, one equation). So scalar candidates are likely to exist there, and the 24 × 19 linear test must decide them. This is the place to watch.

**Resting on.** Cited and not visible to me: 13A, 49A, 80.1 (X(v) = 0, hence (E2)), 86B (rows 6, 7 regular; D(1 − 2u) ≠ 0; no stage 3 to 11 at node 0), Fang's Lemma 6. Re-derived here from rows 3 to 5: Y_4 = −2u², (E_0), and the form of (E_1) with ν and λ(u) (3.1).

**Agenda.**
- R: settled through session 87 (its n = 7 case read, not re-derived).
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in the last two sessions.

**Plan** (about 13 sessions left).
- 89: the deciding script for finite σ (scan of T, then the linear test), and (Z12-Reg) with κ = 0.
- 90: (Z12-d), (Z12-7), (Z12-R1), (Z12-R2).
- 91: Z′ = T.
- 92: |Z′| = 4, 5, 6.
- 93–94: M = 1 with m = 1.
- 95–96: L-L2, L-K, L-M1m3.
- 97: F.
- 98: H.
- 99–100: G.

**Where session 89 should start.**
1. Referee 88.2 and 88.3. Check hardest the step "(5) with (T1) gives Y_4Y_5", and the residue at σ.
2. Finite σ: write the linear test of 85A for (Z12-σ). Its unknowns are a_ij (i = 9..12, 6 ≤ j < i) and κ/x. Its equations are (E_0), (E2), (E_1) in rows 9 to 12 (Y_12 = 0) and columns 6 to 11 of D(1) and of c∘Δ_2 = κμ. Put it behind the scan of Script CM, which is self-contained and can be copied.
3. (Z12-Reg), κ = 0: Δ_2 sits on node 0; follow 76.2 and 76A.

```json
{"session": 88, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-Reg) with kappa != 0, residual (Z12-sigma): not closed; its scalar part is reduced by hand proof to one unknown u. Session 87 refereed: 87.1 (both flagged points), 87.2 and the n = 8 cases of 87A stand; the n = 7 case was read, not re-derived. New, hand proofs: Lemma 88.1: c_6, c_7 are the further roots of an explicit cubic G_sigma; the rows-6,7 condition F(u,sigma) = F_0(u) + sigma F_1(u) is linear in sigma (F_1 = session 87's E_inf up to sign), so sigma = -F_0/F_1 and sigma = infinity iff F_1(u) = 0; row 8 is a linear equation for c_8. Lemma 88.2: b_i = K (c_i - sigma)^2/(Q1(c_i) Pi'(c_i)) on stages 3,6..11 with K = eps*2u*Pi_S(0)/sigma^2; quadrature is a six-point rule on {0, 2u, 1, roots of Q1} whose node polynomial is automatically orthogonal to P_2, leaving three linear equations for (t-c_9)(t-c_10)(t-c_11); the twin functional at stage 1 is the weight condition at node 0 (identity), no equation. Lemma 88.3: twin at stages 4,5 gives b_4, b_5; Delta_2.(q*q) = 0 gives Y_4 Y_5 in closed form; the Delta_2 node sum at 2u and the weight condition at 2u are one test T. Theorem 88A: outside an explicit degenerate set all scalars are functions of u and one equation T(u) = 0 remains; for sigma = infinity two equations F_1(u) = 0, T(u) = 0 in one unknown, decided by Script CM (F_1 and root isolation exact, T at 50 digits; outcome unknown); for finite sigma CM lists sign changes of T on a grid (a list, not a decision), and a 24 x 19 linear test per candidate is still to be written. Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI and CJ; Z = {1,2}: (Z12-sigma) pending CM and the linear test, (Z12-d), (Z12-7), (Z12-Reg) with kappa = 0, (Z12-R1), (Z12-R2); Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure; finite-sigma (Z12-sigma) has a square scalar system and is the place to watch. Nothing run.",
 "status": {"R": "settled through session 87 (n = 7 case of 87A read only)", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (Scripts CI, CJ pending); Z = {1,2}: (Z12-sigma) reduced to one unknown (88A), sigma = infinity decided by Script CM (pending), finite sigma needs the linear test; (Z12-d), (Z12-7), (Z12-Reg) with kappa = 0, (Z12-R1), (Z12-R2) open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 88.2, 88.3; write the linear test for finite sigma in (Z12-sigma); then (Z12-Reg) with kappa = 0",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 87.1 [CHECKED].** I re-derived both points session 87 flagged, and the rest of the proof.

- **The count deg V = deg v + 1.** π takes each node-root of v other than a once, and v° = v/π keeps the remaining multiplicity. With E = (t − a)π, V = v°E has degree d + 1 in every configuration, including v(a) = 0 and a double root of v at a node.
- **Degrees in the residue theorem.** F_g = Hg/V with H = −(δ/κ)LÛ°/Π_good. The numerator has degree ≤ (n − 7) + (4 − |B| + 1) + deg g and the denominator has degree d + 1 + n − |B|. So the residues sum to zero exactly for deg g ≤ d + 1. The pole at 0 cancels because R(0) = 0 and v(0) ≠ 0.
- **"V divides H − h locally".** Take the Hermite remainder G_0 of H − h modulo V. The function G_0g/V has poles only at the roots of V. If G_0 ≠ 0 has degree e, the test g = t^{d−e} gives the residue sum lc(G_0)/lc(V) ≠ 0. So G_0 = 0. Since v° divides V and h, and Π_good is a unit at the roots of v°, v° divides LÛ°, hence v | LÛ.
- **(b).** S(g) = −Res_∞F_g for every g. F_1 has order ≤ −3 at ∞, and its coefficients of t^{−1}, …, t^{−4} vanish, so the order is ≤ −5.

**Lemma 87.2 and Theorem 87A for n = 8 [CHECKED].** In case (B) with σ off the nodes of 𝒮, the lock gives Q_4(t − a) ⊥ (t − 1)P_2 and (F3) gives Q_4(t − a) ⊥ v′P_2. With v′(1) ≠ 0 these span P_3, and (Rad) applies. So v′ = const·(t − 1). The case σ = ∞ is the same with deg v ≤ 1.

**Proposition 87B: one precision, no error.** For finite σ the identity at u, c_6, c_7 is a cubic (G_σ below), not a quartic. The resulting equation F(u, σ) is linear in σ (Lemma 88.1(b)), which session 87 did not notice.

## 3. Work

### 3.1 Setting and row data

(Z12-σ) is as in session 87; write a = 2u, 𝒮 = {3, 6, …, 11}, Q̂_1 = Û/(t − 1) with leading coefficient q̂.

- The nodes u, a, c_6, …, c_11 are distinct and nonzero.
- (c_i − σ)q_i = k·c_i·Q̂_1(c_i) on 𝒮, with σ ∉ {0} ∪ {c_i : i ∈ 𝒮}. For σ = ∞: q_i = k·c_i·Q̂_1(c_i).
- v = v_2(t − 1)(t − σ) and L = l(t − σ), with κv_2k = −δ. For σ = ∞: v = v_1(t − 1), L = l.
- Put κ″ = xk and Y = xq. Then Q̂_1(c_i) ≠ 0 on 𝒮, because q_i = 0 would give s_i = 0 and so c_i = σ.

**Rows 3 to 5 [CHECKED, from the order conditions].**
- Y_3 = u²/2 and Y_4 = −2u²; Y_5 is free.
- (Ac³)_i = c_i⁴/4 + (x³ − xu² + xuc_i/2)q_i.
- With π = t(t − u)(t − a) and ζ_i = Σ_{j≥6} a_ijπ(c_j), this gives (E_0): ζ_i = (u/2)(c_i − a)ρ_i, where ρ = Y − P(c) and P = t² − t³/(2u).
- (E_1) reads Σ_{j≥6} a_ij·c_j·π(c_j) = Θ(c_i) + (c_i − a)λ(c_i)ρ_i, with Θ = G_1 + (t − a)λP + νtD. Stages 4, 5 give ν = 2u⁴/(15D(a)). Stage 3 gives λ(u) = u²(7D(a) + 8D(u))/(30D(a)). The slope λ_1 is a free constant of the method.

**a ≠ 1 [PROOF].** The quadrature lock (87A) with h = (t − 1)p, p ∈ P_3, would give ∫tÛp = 0 if a = 1, against (F3).

### 3.2 Lemma 88.1 (rows 6 to 8) [PROOF]

Let G_σ(t) = κ″Q̂_1(t) − t(1 − t/(2u))(t − σ). For σ = ∞, let G_∞ = κ″Q̂_1 − t(1 − t/(2u)).

**(a)** For i ∈ 𝒮: ρ_i = c_i·G_σ(c_i)/(c_i − σ), and ρ_i = c_i·G_∞(c_i) for σ = ∞.
- Rows 3, 6, 7 have ρ = 0, so G_σ vanishes at u, c_6, c_7.
- G_σ ≠ 0. Otherwise Û = const·t(t − a)·v, and (F3) with p = (t − a)v gives ∫t²(t − a)²v² = 0.
- So G_σ = g_3(t − u)(t − c_6)(t − c_7) with g_3 ≠ 0, and κ″ = u(u − σ)/(2Q̂_1(u)). For σ = ∞, κ″ = u/(2Q̂_1(u)).

**(b)** By 81.1(c), Θ = θ·t(t − u)(t − a)(t − c_6)(t − c_7) with θ ≠ 0.
- Write Θ = Θ_0 + λ_1(t − u)(t − a)P with Θ_0(u) = 0. Then Ω_0 = Θ_0/(t(t − u)(t − a)) is a quadratic in t depending on u only.
- Ω_0 − λ_1·t(t − a)/(2u) = θ·G_σ/(g_3(t − u)).
- So the three quadratics Ω_0, t(t − a) and Γ_σ = 2uQ̂_1(u)·G_σ/(t − u) are dependent: F(u, σ) := det[Ω_0; t(t − a); Γ_σ] = 0.
- Γ_σ·(t − u) = u²(u − σ)Q̂_1(t) − Q̂_1(u)·t(2u − t)(t − σ) is affine in σ. Hence **F = F_0(u) + σF_1(u)**.
- The coefficient of σ is −(the Γ of σ = ∞), so F_1 = ∓E_∞.
- Therefore σ = ∞ requires F_1(u) = 0, and finite σ with F_1(u) ≠ 0 requires σ = −F_0(u)/F_1(u).
- If F_0(u) = F_1(u) = 0, σ is not determined by rows 6 and 7. That happens at finitely many u, unless the two polynomials share a factor.

**(c)** Row 8 (81.1(d)): (c_8 − a)(uc_8/2 − λ(c_8))ρ_8 = Θ(c_8). Insert (a) and the product form of Θ. The factor c_8(c_8 − u)(c_8 − a)(c_8 − c_6)(c_8 − c_7) is nonzero and cancels:

  g_3·(u·c_8/2 − λ(c_8)) = θ·(c_8 − σ); for σ = ∞ the right side is θ.

This is linear in c_8, since λ(t) = λ(u) + λ_1(t − u). It determines c_8 unless both coefficients vanish. ∎

### 3.3 Lemma 88.2 (weights) [PROOF]

Let Π = t(t − a)Π_𝒮 and Π_𝒮 = Π_{i∈𝒮}(t − c_i) = Π_4·E, with Π_4 = (t − u)(t − c_6)(t − c_7)(t − c_8).

**(a)** On 𝒮 every stage is simple, so Δ_2(i) = l(c_i − σ)/Π′(c_i) = κb_iq_i/c_i. Hence b_i = K(c_i − σ)²/(Q̂_1(c_i)Π′(c_i)) with K = l/(κk).

**(b)** The twin functional at stage 1 gives v(0)Δ_2(1) = −δε̂, with Δ_2(1) = −lσ/Π′(0), v(0) = v_2σ and Π′(0) = −aΠ_𝒮(0). So K = ε̂·a·Π_𝒮(0)/σ². For σ = ∞ (after rescaling K by σ²): K = ε̂·a·Π_𝒮(0).

**(c)** Assume Q̂_1 has simple roots r_1, r_2, r_3 outside {0, a, 1}.
- For g ∈ P_8 the function K(t − σ)²g/(Q̂_1Π) has residue sum zero. So Σ_𝒮 b_ig(c_i) is minus the residues at 0, a and the r_j.
- The quadrature conditions then say that a six-point rule on {0, a, 1, r_1, r_2, r_3} is exact on P_8.
- Its node polynomial is ω = t(t − a)Û, and ω ⊥ P_2 is (F3). So the rule is the interpolatory one, with weights W(ρ)/ω′(ρ), W(ρ) = ∫ω/(t − ρ).
- Comparing weights:
  - at 0: W(0) = ∫(t − a)Û = aε̂, which is (b) again. This is an identity, so stage 1 adds no equation;
  - at each r_j: **Π_𝒮(r_j)·W(r_j) + K(r_j − σ)²(r_j − 1) = 0**. With (b), these are three linear equations for the three coefficients of E;
  - at a: **(b_4 + b_5)·Q̂_1(a) = K(a − σ)²/Π′(a) − 1/(1 − a)** (W2);
  - at 1: b_12·Q̂_1(1) = ∫t(t − a)Q̂_1/(1 − a). ∎

### 3.4 Lemma 88.3 (node a) [PROOF]

Let f = a − σ (f = 1 for σ = ∞) and D_i = f·Y_i − κ″·a·Q̂_1(a) for i = 4, 5.

**(a)** The twin functional at stages 4 and 5, with κv_2k = −δ and Û(a) = (a − 1)Q̂_1(a), gives
  b_4·D_4 = κ″aY_5/((1 − a)(Y_5 − Y_4)) and b_5·D_5 = −κ″aY_4/((1 − a)(Y_5 − Y_4)).
Hence b_4Y_4D_4 + b_5Y_5D_5 = 0 and b_4D_4 + b_5D_5 = κ″a/(1 − a).

**(b)** Δ_2·(q∘q) = 0 holds because q∘q ∈ E_6.
- On 𝒮 the sum is l·ΣQ_4(c_i)²/((c_i − σ)Π′(c_i)), with Q_4 = k·t·Q̂_1.
- The function Q_4²/((t − σ)Π) has residue sum zero and no pole at 0. So this sum equals −s_a·R_a² − l·Q_4(σ)²/Π(σ), where R_a = Q_4(a)/f and s_a is the node sum at a.
- Use s_a = Δ_2(4) + Δ_2(5) (T1) and the first identity of (a). The left side becomes −δ·Δ_2(4)(q_4 − R_a) = −κk·q_4q_5/((1 − a)f).
- Hence **Y_4Y_5 = K·κ″²·(1 − a)·σ·Q̂_1(σ)²/Π_𝒮(σ)**. For σ = ∞: Y_4Y_5 = K·κ″²·q̂²·(1 − a).
- With Y_4 = −2u² this fixes Y_5.
- For σ = ∞, Y_5 ≠ 0. So D_4 ≠ 0, and D_5 ≠ 0 because Y_4 ≠ 0.

**(c)** (T1) reads (b_4Y_4 + b_5Y_5)/a = K·κ″·f/Π′(a). By the second identity of (a), f·(T1) − κ″·(W2) vanishes identically. So (T1) and (W2) are one test:

  **T := (b_4 + b_5)·Q̂_1(a) − K·f²/Π′(a) + 1/(1 − a) = 0.** ∎

### 3.5 Theorem 88A [PROOF of the reduction]

Let 𝔇 be the degenerate set:
- Q̂_1 has a multiple root or a root in {0, a, 1};
- the 3 × 3 system of 88.2(c) is singular;
- the row-8 equation is void;
- F_0(u) = F_1(u) = 0;
- σ = a.

Outside 𝔇, in (Z12-σ):
1. σ = −F_0(u)/F_1(u), or F_1(u) = 0 and σ = ∞.
2. κ″, c_6, c_7, λ_1, θ, c_8 follow from 88.1.
3. E, and with it c_9, c_10, c_11 and K, follow from 88.2. The three roots of E must be real, distinct and different from 0, u, a, c_6, c_7, c_8.
4. Y_5, b_4, b_5 follow from 88.3.
5. T(u) = 0 must hold.

**Counts.** These are counts, not proofs.
- Finite σ: one unknown, one equation.
- σ = ∞: one unknown, two equations.
- The column equation κq_11 = c_11(1 − c_11)²/2 only fixes κ/x.
- Not yet used: rows 9 to 12 at level 5 (12 equations) and columns 6 to 11 of D(1) and of c∘Δ_2 = κμ (12 equations), against 18 entries and κ/x.

**[NEEDS COMPUTATION]** Script CM decides σ = ∞.

## 4. Computations to run

**Script CM (session 88).**

*Purpose.*
- Part A checks the identities behind 88.1 and 88.2: Û(1) = 0, (F3), ∫(t − a)Û = aε̂, the divisibility of Θ_0, and the linearity of F in σ. It also tests the six-point reduction at two arbitrary points, where the nine quadrature sums must vanish, and the identity f·T1 = κ″·T.
- Part B decides (Z12-σ) with σ = ∞: for each real root u of F_1 it builds all nodes and evaluates T.
- Part C scans finite σ = −F_0/F_1 for sign changes of T on u ∈ (−2, 2).

*Exact or numerical.* Part A is exact, except A5 (40 digits or better). In Part B, F_1 and the root isolation are exact; nodes and T are at 50 digits. Part C is numerical and limited to its grid.

*Confirms.* ALL PASS confirms the algebra. "RESULT B … survivors: 0" means (Z12-σ) with σ = ∞ is empty outside 𝔇; the printed column rsep shows the distance from 𝔇.

*Refutes.* A FAIL in A5 refutes 88.2 or 88.3(c) as stated. A survivor in B is a scalar candidate, to be tested by the linear system of rows 9 to 12. LIST C is a list for the finite-σ linear test, not a decision.

*Expected time.* Under two minutes; Part C dominates.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s = sp.symbols('t u s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("A1 Uhat(1) = 0, Q1 = Uhat/(t-1)", sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Q1*(t - 1) - Uh) == 0)
out("A2 int t*Uhat*t^k = (2u)^(k+1) for k <= 3; int (t-2u)*Uhat = 2u*eps",
    all(sp.expand(sp.integrate(Uh*t**(k + 1), (t, 0, 1)) - a**(k + 1)) == 0 for k in range(4))
    and sp.expand(sp.integrate((t - a)*Uh, (t, 0, 1)) - a*eps) == 0)
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
out("A3 Theta_0 = t(t-u)(t-2u)*Omega_0, Omega_0 a quadratic in t",
    sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0 and Om.is_polynomial(t, u) and sp.degree(Om, t) <= 2)
Q1u = sp.expand(Q1.subs(t, u))
Gn = sp.expand(u**2*(u - s)*Q1 - Q1u*t*(2*u - t)*(t - s))
Gq = sp.expand(sp.cancel(Gn/(t - u)))
co = lambda e: [sp.Poly(e, t).coeff_monomial(t**k) for k in (2, 1, 0)]
Fd = sp.Poly(sp.expand(sp.Matrix([co(Om), [1, -a, 0], co(Gq)]).det()), s)
out("A4 F(u,sigma) has degree <= 1 in sigma", Fd.degree() <= 1)
F1 = sp.expand(Fd.coeff_monomial(s)); F0 = sp.expand(Fd.coeff_monomial(1))

fU = sp.lambdify(u, sp.Poly(Uh, t).all_coeffs(), 'mpmath')
fOm = sp.lambdify(u, co(Om), 'mpmath')
pv = mp.polyval
def pdl(c, r):
    q = [c[0]]
    for x in c[1:]: q.append(x + r*q[-1])
    return q[:-1]
def pm(p, q):
    o = [mp.mpf(0)]*(len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): o[i + j] = o[i + j] + x*y
    return o
def pint(c):
    n = len(c)
    return sum(x/(n - i) for i, x in enumerate(c))

def cand(u0, sg):                      # sg = None means sigma = infinity
    inf = sg is None; a0 = 2*u0
    Uc = fU(u0); Q = pdl(Uc, 1)
    Qu, Qa, eh, d2 = pv(Q, u0), pv(Q, a0), 126*Dn(1 - a0), Dn(a0)
    if inf:
        kap = u0/(2*Qu); G = [kap*Q[0], kap*Q[1] + 1/(2*u0), kap*Q[2] - 1, kap*Q[3]]
    else:
        kap = u0*(u0 - sg)/(2*Qu)
        G = [kap*Q[0] + 1/(2*u0), kap*Q[1] - 1 - sg/(2*u0), kap*Q[2] + sg, kap*Q[3]]
    g3 = G[0]; g = pdl(G, u0)
    rt = mp.sqrt(g[1]**2 - 4*g[0]*g[2])
    c6, c7 = (-g[1] - rt)/(2*g[0]), (-g[1] + rt)/(2*g[0])
    O = [w/(60*u0*d2) for w in fOm(u0)]
    th = O[2]/(c6*c7); l1 = 2*u0*(O[0] - th); lu = u0**2*(7*d2 + 8*Dn(u0))/(30*d2)
    resF = O[1] + l1 + th*(c6 + c7)
    if inf: c8 = (th + g3*(lu - l1*u0))/(g3*(u0/2 - l1))
    else:   c8 = (g3*(lu - l1*u0) - th*sg)/(g3*(u0/2 - l1) - th)
    P4 = pm(pm([1, -u0], [1, -c6]), pm([1, -c7], [1, -c8]))
    om = pm([1, -a0, 0], Uc); P40 = pv(P4, 0)
    rs = mp.polyroots(Q, maxsteps=500, extraprec=300)
    M = mp.matrix(3, 3); rhs = mp.matrix(3, 1)
    for i, r in enumerate(rs):
        w = pv(P4, r)*pint(pdl(om, r))
        kf = eh*a0*P40*(r - 1)*(1 if inf else ((r - sg)/sg)**2)
        M[i, 0] = w*r**2; M[i, 1] = w*r; M[i, 2] = w + kf; rhs[i] = -w*r**3
    p = mp.lu_solve(M, rhs)
    E = [mp.mpf(1), p[0], p[1], p[2]]
    Kc = eh*a0*P40*p[2]*(1 if inf else 1/sg**2)
    PS = pm(P4, E); dPa = a0*pv(PS, a0); Y4 = -2*u0**2
    if inf: Y5 = Kc*kap**2*Q[0]**2*(1 - a0)/Y4; f = 1
    else:   Y5 = Kc*kap**2*(1 - a0)*sg*pv(Q, sg)**2/(pv(PS, sg)*Y4); f = a0 - sg
    A_ = kap*a0*Qa
    b4 = kap*a0*Y5/((1 - a0)*(Y5 - Y4)*(f*Y4 - A_))
    b5 = -kap*a0*Y4/((1 - a0)*(Y5 - Y4)*(f*Y5 - A_))
    T = (b4 + b5)*Qa - Kc*f**2/dPa + 1/(1 - a0)
    T1 = (b4*Y4 + b5*Y5)/a0 - Kc*kap*f/dPa
    nd = [u0, c6, c7, c8] + list(mp.polyroots(E, maxsteps=500, extraprec=300))
    dPS = [x*(len(PS) - 1 - i) for i, x in enumerate(PS[:-1])]
    bs = [Kc*(1 if inf else (c - sg)**2)/(pv(Q, c)*c*(c - a0)*pv(dPS, c)) for c in nd]
    ba = (Kc*f**2/dPa - 1/(1 - a0))/Qa
    b1 = pint(pm(Q, [1, -a0, 0]))/((1 - a0)*pv(Q, 1))
    qerr = max(abs(sum(b*c**j for b, c in zip(bs, nd)) + ba*a0**j + b1 - mp.mpf(1)/(j + 1)) for j in range(9))
    allp = [mp.mpf(0), a0] + nd
    real = max(abs(mp.im(c)) for c in nd) < mp.mpf('1e-25')
    sep = min(abs(x - y) for i, x in enumerate(allp) for y in allp[i + 1:])
    spec = list(rs) + [mp.mpf(0), a0, mp.mpf(1)]
    rsep = min(abs(x - y) for i, x in enumerate(spec) for y in spec[i + 1:])
    return dict(nd=nd, T=T, cons=abs(T1*f - kap*T), resF=abs(resF), qerr=qerr,
                adm=bool(real and sep > mp.mpf('1e-10')), rsep=rsep)

good = True
for sg in (None, mp.mpf('0.7')):
    c = cand(mp.mpf('0.3'), sg)
    print("    test point u = 0.3, sigma =", sg, ": quadrature error", mp.nstr(c['qerr'], 5),
          " |f*T1 - kappa''*T| =", mp.nstr(c['cons'], 5), flush=True)
    good = good and c['qerr'] < mp.mpf('1e-25') and c['cons'] < mp.mpf('1e-25')
out("A5 six-point reduction (88.2) reproduces the nine quadrature conditions; f*T1 = kappa''*T (88.3c)", good)

# ---- Part B: sigma = infinity
tiny = mp.mpf('1e-20'); surv = 0; nroot = 0
F1p = sp.Poly(F1, u)
print("    degree of F1 (= E_inf up to sign):", F1p.degree(), flush=True)
if F1p.is_zero:
    surv = -1
    print("RESULT B: F1 vanishes identically; rows 6, 7 do not fix u for sigma = infinity (inspect by hand)", flush=True)
else:
    for r in sorted(set(F1p.real_roots()), key=lambda z: sp.N(z)):
        u0 = mp.mpf(str(sp.N(r, 60)))
        Qu0 = pv(pdl(fU(u0), 1), u0)
        if min(abs(u0), abs(1 - 2*u0), abs(Dn(2*u0)), abs(Dn(1 - 2*u0)), abs(Qu0)) < tiny:
            print("    u =", mp.nstr(u0, 20), ": excluded (u = 0, 2u = 1, D(2u) = 0, D(1-2u) = 0 or Q1(u) = 0)", flush=True)
            continue
        nroot += 1
        try:
            c = cand(u0, None)
            hit = c['adm'] and abs(c['T']) < tiny
            surv += 1 if hit else 0
            print("    u =", mp.nstr(u0, 20), " nodes c_6..c_8, roots of E:", [mp.nstr(z, 12) for z in c['nd'][1:]],
                  " admissible:", c['adm'], " |T| =", mp.nstr(abs(c['T']), 8), " resF =", mp.nstr(c['resF'], 3),
                  " rsep =", mp.nstr(c['rsep'], 3), " F0(u) =", mp.nstr(sp.N(F0.subs(u, r), 15), 5),
                  " SURVIVES" if hit else " dead", flush=True)
        except Exception as ex:
            surv += 1
            print("    u =", mp.nstr(u0, 20), ": evaluation failed (", repr(ex), "); counted as survivor, inspect by hand", flush=True)
    print("RESULT B: (Z12-sigma) with sigma = infinity:", nroot, "real roots u of F1 tested; survivors:", surv,
          "[F1 and root isolation exact; nodes and T at 50 digits].",
          "EMPTY outside the degenerate set" if surv == 0 else "NOT decided: see the survivor lines", flush=True)

# ---- Part C: finite sigma = -F0/F1, sign changes of T (a list, not a decision)
try:
    mp.mp.dps = 30
    fs = sp.lambdify(u, -F0/F1, 'mpmath')
    Tf = lambda x: mp.re(cand(x, fs(x))['T'])
    N = 2400; prev = None; found = []
    for i in range(N):
        x = mp.mpf(-2) + mp.mpf(4)*i/N + mp.mpf(1)/7919
        try: v = Tf(x)
        except Exception:
            prev = None; continue
        if prev is not None and v*prev[1] < 0:
            try:
                z = mp.findroot(Tf, (prev[0], x), solver='illinois', tol=1e-22, maxsteps=80)
                c = cand(z, fs(z))
                if prev[0] <= z <= x and abs(c['T']) < mp.mpf('1e-15'):
                    found.append((z, fs(z), c['adm']))
                    print("    u =", mp.nstr(z, 18), " sigma =", mp.nstr(fs(z), 18), " nodes:",
                          [mp.nstr(w, 10) for w in c['nd'][1:]], " admissible:", c['adm'], flush=True)
            except Exception:
                pass
        prev = (x, v)
    print("LIST C: finite sigma:", len(found), "roots of T on the grid u in (-2, 2), of which",
          sum(1 for w in found if w[2]), "admissible [numerical, grid-limited; a list for the linear test, not a decision]", flush=True)
except Exception as ex:
    print("LIST C: scan failed (", repr(ex), "); no list", flush=True)

print("VERDICT: algebra of 88.1-88.3 confirmed [exact, A5 numerical]; see RESULT B for sigma = infinity" if ok_all
      else "VERDICT: an identity failed; see the FAIL lines", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 89, 2026-12-16 10:29, 16 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH to CM. This session works on leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}, piece (Z12-Reg). Neither part is closed; both are now reduced further.

- **R.** Lemmas 88.1, 88.2, 88.3 are re-derived and stand. One addition: b·(c^k q∘q) = 0 (k ≤ 2) and Δ_2·q = 0 all reduce to one equation, which follows from 88.3(a) and (T1). So they add no scalar equation in (Z12-σ).
- **(Z12-σ), κ ≠ 0: Proposition 89.1 [PROOF, given 80.1 and the form of (E_1)].** At a scalar candidate (u, σ), the entries a_ij (i = 9..12, 6 ≤ j < i) and κ/x satisfy 24 linear equations in 19 unknowns. Script CN applies this test to every root of T it finds, for finite σ and σ = ∞. Finite σ is found by a grid scan, so the result there is a list, not a decision. With CM and CN, (Z12-σ) is reduced to scripts.
- **(Z12-Reg), κ = 0: Proposition 89.2 [PROOF, given 13A, 49A, 86B].** Here a weighted stage at node 0 is forced. With G the stages 3..11 at node 0:
  - |G| is 1 or 2.
  - If G = {g}: g = 11, q_11 = 0, Δ_2 = (b_11/2)(e_11 − e_1), row 11 of A equals α·b∘q with α ≠ 0, and b_11 = ε̂/Q̂_1(0).
  - μ = b∘q then sits on exactly four nodes (residual **(Z12-κ0-4)**) or exactly seven (**(Z12-κ0-7)**).
- **Theorem 89B [PROOF of the reduction; the decision NEEDS COMPUTATION].** In (Z12-κ0-4), u, c_6, c_7 are the three roots of Q̂_1, and the cubics (t − u)Ω_0, t(t − 2u)(t − u), Q̂_1 are linearly dependent. That is four polynomial equations in u alone. Script CO decides it by an exact gcd.
- **[SKETCH]** In (Z12-κ0-7), b·(c^k q∘q) = 0 forces q = k′Q̂_1(c) on stages 3, 6, …, 10. Then rows 6 and 7 give one equation in u, and node 2u gives a second.
- **Open in κ = 0:** |G| = 2, residual **(Z12-κ0-G2)**; no result.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: case (b); case (a) with μ on two nodes, κ = 0, (Xaκ4) | empty | 73.1–80A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 = 0 | empty: proof | 81.1, 86A |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}, (Z12-Reg), κ ≠ 0: (Z12-σ) | **reduced to scripts: CM (σ = ∞), CN (scan + linear test); pending** | 87A, 88A, 89.1 |
| same: (Z12-d), (Z12-7) | open: framed | 87A |
| Z = {1,2}, (Z12-Reg), κ = 0: **(Z12-κ0-4)** | **four equations in u; CO pending (exact)** | 89.2, 89B |
| same: **(Z12-κ0-7)** | open: two equations in u [SKETCH] | 89.2 |
| same: **(Z12-κ0-G2)** | open | 89.2(b) |
| Z = {1,2}: (Z12-R1), (Z12-R2) | open: framed | 86B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. Two places to watch:
- finite-σ (Z12-σ), whose scalar system is square;
- (Z12-κ0-4), whose scalar quadrature is consistent by identity, so only the row condition can exclude it.

**Resting on.** Cited and not visible to me:
- 13A (dim 𝒩 = 3);
- 49A (dim N_5 = 2, μ ∈ N_5, q_12 = 0);
- 80.1 and 31A (D_5 = span(e_2, q·P_2(c), c·D(c)));
- 86B (in (Z12-Reg): rows 6, 7 regular, D(1 − 2u) ≠ 0, c∘Δ_2 = κμ with Δ_2(1) ≠ 0);
- Fang's Lemma 6.

Re-derived here: (E_0), (E2), the constants ν and λ(u) of (E_1), and the frame of the twin functional for b_1 = 0.

**Agenda.**
- R: settled through session 88.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in the last two sessions.

**Plan** (about 12 sessions left).
- 90: (Z12-κ0-7) in full, with its script; (Z12-κ0-G2).
- 91: (Z12-d), (Z12-7), (Z12-R1), (Z12-R2).
- 92: Z′ = T.
- 93: |Z′| = 4, 5, 6.
- 94–95: M = 1 with m = 1.
- 96–97: L-L2, L-K, L-M1m3.
- 98: F and H.
- 99–100: G.

**Where session 90 should start.**
1. Referee 89.2(b),(c) and 89B. Check hardest the class lemma at node 0, and the step "a five-node rule would contain 0 and 1".
2. (Z12-κ0-7): prove the sketch of 3.5, including the degenerate cases v_1 = 0 and σ′ = 2u. Then write the two univariate equations and the script, on the model of CM Part B.
3. (Z12-κ0-G2): Δ_2 = d_g e_g + d_g′ e_g′ − (d_g + d_g′)e_1 with d_g q_g + d_g′ q_g′ = 0 and q_g ≠ q_g′. Start from Δ_2A = αμ + βΔ_2 and the columns above the top of Δ_2.

```json
{"session": 89, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-Reg). Session 88 refereed: 88.1, 88.2, 88.3 stand; b.(c^k q*q) = 0 and Delta_2.q = 0 add no scalar equation in (Z12-sigma). New, hand proofs. Proposition 89.1 (kappa != 0, residual (Z12-sigma)): at each scalar candidate (u, sigma) the entries a_ij (i = 9..12, j = 6..i-1) and kappa/x satisfy 24 linear equations in 19 unknowns (rows 9-12 of (E_0), (E2), (E_1); columns 6-11 of D(1) and of c*Delta_2 = kappa*mu); Script CN scans T for finite sigma and applies the test, also at sigma = infinity (outcome unknown; finite sigma is grid-limited, a list not a decision). Proposition 89.2 (kappa = 0): a weighted stage at node 0 is forced; the set G of such stages has one or two elements; if G = {g} then g = 11, q_11 = 0, Delta_2 = (b_11/2)(e_11 - e_1), row 11 of A equals alpha*b*q with alpha != 0, b_11 = eps/Q1(0), and mu = b*q sits on exactly four or exactly seven nodes. Theorem 89B (four nodes, residual (Z12-k0-4)): the twin functional forces u, c_6, c_7 to be the three roots of Q1 = Uhat/(t-1), the scalar quadrature is then consistent by identity, and rows 3, 6, 7 force the cubics (t-u)*Omega_0, t(t-2u)(t-u), Q1 to be linearly dependent: four polynomial equations in u alone, decided exactly by Script CO (gcd; outcome unknown). Sketch for seven nodes (Z12-k0-7): q = k'*Q1(c), two univariate equations. Open in kappa = 0: (Z12-k0-7), and G with two stages (Z12-k0-G2). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2}: (Z12-sigma) pending CM, CN; (Z12-k0-4) pending CO; (Z12-k0-7), (Z12-k0-G2), (Z12-d), (Z12-7), (Z12-R1), (Z12-R2); Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 88", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2}: (Z12-sigma) reduced to Scripts CM, CN (pending); (Z12-Reg) kappa = 0 framed (89.2), its four-node part reduced to Script CO (pending), seven-node part sketched, two-stage part open; (Z12-d), (Z12-7), (Z12-R1), (Z12-R2) open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 89.2, 89B; (Z12-Reg) with kappa = 0: seven-node part in full with its script, then the two-stage part",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 88.1 [CHECKED].**
- ρ_i = c_i·G_σ(c_i)/(c_i − σ) follows from Y_i = κ″c_iQ̂_1(c_i)/(c_i − σ) and P = t² − t³/(2u).
- G_σ ≠ 0: otherwise Û ∝ t(t − a)v, and (F3) with p = (t − a)(t − 1)(t − σ) gives ∫t²(t − a)²(t − 1)²(t − σ)² = 0.
- Γ_σ·(t − u) is affine in σ, so F is.
- Row 8: inserting ρ_8 and the product form of Θ gives g_3(u·c_8/2 − λ(c_8)) = θ(c_8 − σ). I matched this, and the relations θ = Ω_0(0)/(c_6c_7) and λ_1 = 2u(Ω_0[t²] − θ), with the formulas in Script CM.

**Lemma 88.2 [CHECKED].**
- b_i = K(c_i − σ)²/(Q̂_1(c_i)Π′(c_i)), with K = l/(κk).
- Stage 1 gives l·v_2·σ² = δε̂Π′(0), hence K = ε̂aΠ_𝒮(0)/σ².
- The degrees in the residue theorem are 10 against 12.
- The six-point weights are W(ρ)/ω′(ρ) with ω = t(t − a)Û. At 0 the comparison is the identity ∫(t − a)Û = aε̂. At a it is (W2), because W(a) = ∫tÛ = a and ω′(a) = a(a − 1)Q̂_1(a).

**Lemma 88.3 [CHECKED],** including the two points flagged.
- (a) follows from Λ_4 = q_5, Λ_5 = −q_4, δ = q_5 − q_4 and v(a) = v_2(a − 1)f.
- (b) The residue at σ of Q_4²/((t − σ)Π) is Q_4(σ)²/Π(σ), and Π(σ) = −σ·f·Π_𝒮(σ). With b_4Y_4D_4 + b_5Y_5D_5 = 0, the node-a part collapses to −δΔ_2(4)(q_4 − R_a) = −κk·q_4q_5/((1 − a)f). The closed form of Y_4Y_5 follows, and so does the limit σ = ∞.
- (c) f·(T1) − κ″·T = 0 identically.
- Δ_2(2) = b·(c∘q) = 0, so stage 2 never enters a node sum, even if x is a node.

**Addition [PROOF].** On 𝒮, b_iq_i² = Kk²c_i²Q̂_1(c_i)/Π′(c_i). The function t^{k+2}Q̂_1/Π has no pole at 0. So for k = −1, 0, 1, 2 the conditions Δ_2·q = 0 and b·(c^k q∘q) = 0 all read b_4Y_4² + b_5Y_5² = Kκ″²a²Q̂_1(a)/Π′(a). For f ≠ 0 this follows from 88.3(a) and (T1). No new equation; this agrees with Remark 85.3.

## 3. Work

### 3.1 Proposition 89.1: the linear test for (Z12-σ)

Notation is that of session 88: a = 2u, π = t(t − u)(t − a), P = t² − t³/(2u), ρ = Y − P(c), ζ_i = Σ_{j≥6} a_ijπ(c_j).

**Row equations [PROOF].** For every stage i ≠ 2:
- **(E_0)** ζ_i = (u/2)(c_i − a)ρ_i.
  - Proof: Σ_j a_ijπ(c_j) = q_iπ(x) + ζ_i, because π vanishes at the nodes of stages 1, 3, 4, 5.
  - Insert (Ac)_i = c_i²/2, (Ac²)_i = c_i³/3 + (x² − 2xu/3)q_i and (Ac³)_i = c_i⁴/4 + (x³ − xu² + xuc_i/2)q_i.
  - This gives ζ_i = c_i²(c_i − a)²/4 + (u/2)(c_i − a)Y_i, which is the claim.
- **(E2)** Σ_{j≥6} a_ij(ζ_j + c_jπ(c_j)) = c_iζ_i.
  - Proof: v = π(c) − π(x)e_2 vanishes on stages 1 to 5, and Av = ζ.
  - X(v) = A(Av + c∘v) − c∘Av lies in D_5 (63.1) and vanishes on stages ≤ 6.
  - In D_5 = span(e_2, q·P_2(c), c·D(c)), stages 4 and 5 (same node, q_4 ≠ q_5) kill the coefficient of cD(c), because D(a) ≠ 0, and give the quadratic a root at a. Stages 3 and 6 give it roots at u and c_6. So X(v) = 0.
- **(E_1)** Σ_{j≥6} a_ijc_jπ(c_j) = Θ(c_i) + (c_i − a)λ(c_i)ρ_i, with Θ = G_1 + (t − a)λP + νtD and λ linear (85.1, cited).
  - I re-derived the constants. G_1(a) = −4u⁵/15 gives ν = 2u⁴/(15D(a)), and shows D(a) ≠ 0. G_1(u) = 7u⁵/60 gives λ(u) = u²(7D(a) + 8D(u))/(30D(a)).

**Statement [PROOF].** Let (u, σ) be a scalar solution of 88A, with stages 9, 10, 11 at the roots of E in some order. Then:
- a_76 = 0, a_86 = ζ_8(c_7 − c_8)/((c_7 − c_6)π(c_6)), a_87 = ζ_8(c_8 − c_6)/((c_7 − c_6)π(c_7)) (81.1(d)).
- The 18 entries a_ij (i = 9..12, 6 ≤ j < i) and the scalar κ/x satisfy:
  - (E_0), (E2), (E_1) in rows 9 to 12, with Y_12 = 0: 12 equations;
  - Σ_{i>j} b_ia_ij = b_j(1 − c_j) for j = 6..11: 6 equations;
  - Σ_{i>j} b_ic_ia_ij − b_j(1 − c_j²)/2 = (κ/x)·b_jY_j/c_j for j = 6..11: 6 equations.

All coefficients are known functions of (u, σ). The last group is column j of c∘Δ_2 = κμ. ∎

**Not used.** Columns 2 to 5 (they need a_i1, …, a_i5) and the conditions of level 6 to 8. So a consistent system is a candidate, not a method.

### 3.2 Setting for κ = 0

(Z12-Reg) with κ = 0, as cited from 86B:
- b_1 = b_2 = 0 and b_i ≠ 0 for i ≥ 3;
- shape (α3) with Y_3 = u²/2, Y_4 = −2u², q_4 ≠ q_5;
- rows 6, 7 regular: c_6 ∉ {0, u, 2u}, a_76 = 0, Y_6 = P(c_6), Y_7 = P(c_7);
- D(1 − 2u) ≠ 0;
- c∘Δ_2 = 0 and Δ_2(1) ≠ 0.

Also 𝒩 has dimension 3, and N_5 = span(μ, Δ_2) has dimension 2 with μ = b∘q ∈ N_5 (49A).

**Twin functional [CHECKED for b_1 = 0].**
- b∘P_4(c), 𝒩 and e_1 are independent and span Ann(D_4). So Λ = q_5e_4 − q_4e_5 = δ·b∘Û(c) + ρ + εe_1 with ρ ∈ 𝒩.
- Pairing with c·p(c) gives δ = q_5 − q_4 and ∫tÛp = a·p(a) on P_3. Stage 12 gives Û(1) = 0.
- Pairing with 1 gives ε = δε̂. Stage 1 gives ρ_1 = −δε̂.

### 3.3 Proposition 89.2 (frame for κ = 0)

Let G = {i ∈ {3, …, 11} : c_i = 0}.

**(a) [PROOF]** 𝒩 = span(μ, cμ, Δ_2).
- μ and cμ lie in b∘D_4 ⊂ 𝒩.
- They vanish at stage 1 and are independent: stages 3 and 4 have μ ≠ 0 at nodes u ≠ 2u.
- Δ_2 ∈ 𝒩 has Δ_2(1) ≠ 0.

**(b) Class lemma [PROOF].** Let ρ be a row on stages of one node value y, vanishing at stages 2 and 12, with Σρ_i = 0 and Σρ_iq_i = 0. Then ρ = 0 if y ≠ 0, and ρ ∈ ℝΔ_2 if y = 0.
- Proof: ρ kills P_4(c), e_2, q, cq, so ρ ∈ 𝒩 and ρ = (α + βc)∘μ + γΔ_2.
- Stages 3, 4, 6 have μ ≠ 0 and Δ_2 = 0, at three distinct nodes. At least two of them lie off the class, so α = β = 0.
- For y ≠ 0, stage 1 gives γ = 0.

Consequences:
- (i) A node y ≠ 0 carries at most two of the stages 3 to 11, and two such stages have different q.
- (ii) Δ_2 lives on {1} ∪ G, because c∘Δ_2 = 0 and Δ_2(2) = 0, and it kills 1 and q. So the rows on {1} ∪ G that kill 1 and q form exactly ℝΔ_2. Hence **|G| ∈ {1, 2}**.
- For G = {g}: q_g = 0 and Δ_2 = d(e_g − e_1).
- For |G| = 2: Δ_2(1) ≠ 0 forces q_g ≠ q_g′.

**(c) [PROOF]** Let G = {g}.
- Δ_2 ∈ N_6 gives (Av)_g = 0 for v ∈ E_5, so the row a_g lies in N_5: a_g = αμ + βd(e_g − e_1).
- The entry at g gives β = 0. If α = 0, row g would equal row 1, against Lemma 6. So **a_g = α·b∘q with α ≠ 0**, and q_j = 0 for every j ≥ g.
- For a cubic φ, Δ_φ = bφ(C)A − b∘∫_c^1φ lies in 𝒩, so it vanishes at every stage j > g.
  - If g ≤ 10, column 11 gives ∫_{c_11}^1φ = 0 on 𝒬 = (t − 1)P_2, so c_11 = 1.
  - If g ≤ 9, column 10 gives c_10 = 1 in the same way. Then e_10 − e_11 contradicts (b).
  - So g ≥ 10.
- **g = 10 is impossible.**
  - μ sits on stages 3 to 9, on at most six nodes, and μ·c^k = 0 for k ≤ 5. So all its node sums vanish.
  - Stage 7 has c_7 ≠ 0 (G = {10}); c_7 ≠ 2u (else q_7 = 0 and stages 4, 5, 7 contradict (b)); c_7 ≠ u and c_7 ≠ c_6 (else q_7 equals q_3 or q_6, against (i)).
  - So stages 3, 6, 7 have q ≠ 0 at three distinct nodes and each needs a partner. Only stages 8 and 9 are free.
- **So g = 11.** Columns 11 of D(1) and Δ_2 give d = b_11/2.

**(d) [PROOF]** For g = 11, μ sits on stages 3 to 10.
- **Four nodes.** If μ has at most six nodes, all node sums vanish, and the count of (c) puts stages 8, 9, 10 at u, c_6, c_7, one each, with q ≠ 0 different from the partner's. μ sits on exactly u, 2u, c_6, c_7.
- **Seven nodes.** Otherwise stages 3, 6, …, 10 are simple with q ≠ 0, and b_iq_i = m/Π_7′(c_i) with m ≠ 0.

**(e) [PROOF]** Write ρ = (v_0 + v_1c)∘μ + v_2Δ_2.
- Stage 1: v_2d = δε̂.
- Stage 11: δb_11Û(0) + v_2d = 0, so **b_11 = ε̂/Q̂_1(0)**, where Q̂_1 = Û/(t − 1).
- Stages i ∈ {3, 6, …, 10}: δÛ(c_i) + (v_0 + v_1c_i)q_i = 0. ∎

### 3.4 Theorem 89B: (Z12-κ0-4)

**Statement.** In the four-node case of 89.2(d):
1. v_0 = v_1 = 0, and u, c_6, c_7 are the three roots of Q̂_1, distinct, real and different from 1; 2u ≠ 1.
2. The six-point rule on {0, 2u, 1, u, c_6, c_7} holds by identity. Its node polynomial is t(t − a)Û ⊥ P_2, and its weights at 0 and at 2u are those forced by the twin functional.
3. The cubics (t − u)Ω_0(t), t(t − a)(t − u), Q̂_1(t) are linearly dependent, with Ω_0 = Θ_0/(t(t − u)(t − a)) as in 88.1.

**Proof [PROOF].**
- (1) Each of the nodes u, c_6, c_7 carries two stages with different q. Subtracting the two equations of 89.2(e) gives v_0 + v_1y = 0 and Û(y) = 0 at three distinct y. So v_0 = v_1 = 0.
  - If one of the three were 1, the weighted node values would be five, containing 0 and 1. A degree-8 rule needs at least five node values, so all five would be used. Its node polynomial t(t − 1)r would be orthogonal to P_3, and p = r gives ∫t(1 − t)r² = 0. Contradiction.
  - So the three are the roots of Q̂_1.
  - At stage 4, Λ_4 = q_5 = δb_4Û(a). If a = 1 this gives q_5 = 0 and likewise q_4 = 0. Contradiction.
- (2) Stages 4, 5 give b_4 + b_5 = 1/Û(a), which is the interpolatory weight W(a)/ω′(a), with W(a) = ∫tÛ = a. At 0 the weight is b_11 (88.2(c)). The other weights are free pair sums.
- (3) Rows 3, 6, 7 of (E_1) have zero left sides and ρ = 0. So Θ vanishes at 0, u, a, c_6, c_7, and Θ′(0) = 5ν/126 ≠ 0. Hence Θ = θ′·t(t − a)Q̂_1 with θ′ ≠ 0.
  - Θ = Θ_0 + λ_1(t − u)(t − a)P, and (t − u)(t − a)P = −t²(t − u)(t − a)²/(2u).
  - Dividing by t(t − a): (t − u)Ω_0 − (λ_1/2u)·t(t − a)(t − u) = θ′Q̂_1. ∎

**Count.** The 3 × 4 coefficient matrix must have rank ≤ 2: four minors in ℚ[u], one unknown. At t = u the dependence gives Q̂_1(u) = 0, so statement 1 is contained in statement 3.

**[NEEDS COMPUTATION]** Script CO computes the gcd of the four minors. **[CONJECTURE]** It is trivial apart from the excluded factors u, 2u − 1, D(2u), D(1 − 2u); the only evidence is the count.

### 3.5 (Z12-κ0-7) [SKETCH]

- On stages 3, 6, …, 10: q_i = −δÛ(c_i)/v(c_i) and b_iq_i = m/Π_7′(c_i).
- The conditions b·(c^k q∘q) = 0 for k = 0, 1, 2 become residues of Ût^k/(vΠ_7) at 2u and at the root σ′ of v. For σ′ ≠ 2u they force Û(σ′) = 0, so q is a cubic Q of the node.
- The quadrature lock (84.1) with X = {4, 5, 11, 12} gives Q ⊥ t(t − 1)(t − a)P_2. So Q = k′Q̂_1 and σ′ = 1.
- Rows 3, 6, 7: x·k′·Q̂_1 − P vanishes at u, c_6, c_7. The product form of Θ then gives one equation in u, and node 2u gives a second.
- The cases v_1 = 0 and σ′ = 2u are not treated.

## 4. Computations to run

**Script CO (session 89): decides (Z12-κ0-4).**

*Purpose.* It computes the four 3 × 3 minors of Theorem 89B(3) and their gcd in ℚ[u], and removes the excluded factors. Everything is exact.

*Confirms.* "RESULT: (Z12-k0-4) EMPTY" means the gcd is constant after removal of the excluded factors.

*Refutes.* A non-constant remainder with a real root is a scalar candidate. The script lists it with the roots of Q̂_1, and the sub-leaf is not decided.

*Expected time.* A few seconds.

```python
import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("A1 Uhat(1) = 0; int t*Uhat*t^k = a^(k+1) for k <= 3; int (t-a)*Uhat = a*eps",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Q1*(t - 1) - Uh) == 0
    and all(sp.expand(sp.integrate(Uh*t**(k + 1), (t, 0, 1)) - a**(k + 1)) == 0 for k in range(4))
    and sp.expand(sp.integrate((t - a)*Uh, (t, 0, 1)) - a*eps) == 0)
out("A2 weight at 2u: W(a)/omega'(a) = 1/Uhat(a), i.e. omega'(a) = a*Uhat(a)",
    sp.expand(sp.diff(t*(t - a)*Uh, t).subs(t, a) - a*Uh.subs(t, a)) == 0)
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
out("A3 G1(2u) = -4u^5/15, G1(u) = 7u^5/60",
    sp.expand(G1.subs(t, a) + 4*u**5/15) == 0 and sp.expand(G1.subs(t, u) - 7*u**5/60) == 0)
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
out("A4 Theta_0 = t(t-u)(t-2u)*Omega_0 with Omega_0 a quadratic in t",
    sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0 and sp.Poly(Om, t).degree() <= 2)
c3 = lambda e: [sp.Poly(sp.expand(e), t).coeff_monomial(t**k) for k in (3, 2, 1, 0)]
M = sp.Matrix([c3((t - u)*Om), c3(t*(t - a)*(t - u)), c3(Q1)])
mins = [sp.Poly(sp.expand(M[:, [j for j in range(4) if j != k]].det()), u) for k in range(4)]
print("    degrees of the four minors in u:", [m.degree() for m in mins], flush=True)
g = sp.Poly(0, u)
for m in mins: g = sp.gcd(g, m)
if g.is_zero:
    print("RESULT: all four minors vanish identically; (Z12-k0-4) NOT decided (inspect by hand)", flush=True)
else:
    print("    gcd of the minors:", sp.factor(g.as_expr()), flush=True)
    for f in (u, 2*u - 1, sp.expand(126*D(a)), sp.expand(126*D(1 - a))):
        fp = sp.Poly(f, u)
        while g.degree() >= fp.degree():
            q, r = sp.div(g, fp)
            if not r.is_zero: break
            g = q
    print("    after removing u, 2u-1, D(2u), D(1-2u):", sp.factor(g.as_expr()), flush=True)
    rr = sorted(set(g.real_roots()), key=lambda z: sp.N(z)) if g.degree() > 0 else []
    for r in rr:
        qr = sp.Poly(Q1.subs(u, sp.N(r, 40)), t).nroots(n=30)
        print("    real root u =", sp.N(r, 25), " roots of Q1:", qr, flush=True)
    if not rr:
        print("RESULT: (Z12-k0-4) EMPTY: the four minors have no common real root outside the excluded set [exact]", flush=True)
    else:
        print("RESULT: (Z12-k0-4) NOT decided:", len(rr), "common real root(s); candidates listed above [gcd exact]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Script CN (session 89): the linear test for (Z12-σ).**

*Purpose.*
- Part A checks the setup, the elimination routine on synthetic consistent and inconsistent systems, and the row-8 identity of 88.1(c) through the test's own formulas.
- Part B, for σ = ∞: at each real root of F_1 with an admissible node set and |T| < 1e-12, it runs the 24 × 19 test of 89.1 for all six orders of stages 9, 10, 11.
- Part C, for finite σ = −F_0/F_1: it scans u ∈ (−2, 2) for roots of T and runs the same test at each admissible root.

*Exact or numerical.* The setup is exact. Everything else is at 30 digits. Part C is limited to its grid.

*Confirms.* "survivors: 0" in B and C means no scalar candidate found passes the linear test. For C this is a list-based result, not a proof.

*Refutes.* A survivor (inconsistency < 1e-8) is a candidate structure, to be completed with columns 2 to 5 and the level-6 conditions.

*Expected time.* About 3 minutes; the scan dominates.

```python
import sympy as sp, mpmath as mp, itertools
mp.mp.dps = 30
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s = sp.symbols('t u s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
Uh = sp.expand(K4(t, a) - 126*D(1 - a)*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
Gq = sp.expand(sp.cancel(sp.expand(u**2*(u - s)*Q1 - Q1.subs(t, u)*t*(2*u - t)*(t - s))/(t - u)))
co = lambda e: [sp.Poly(e, t).coeff_monomial(t**k) for k in (2, 1, 0)]
Fd = sp.Poly(sp.expand(sp.Matrix([co(Om), [1, -a, 0], co(Gq)]).det()), s)
F1 = sp.expand(Fd.coeff_monomial(s)); F0 = sp.expand(Fd.coeff_monomial(1))
out("A0 Uhat(1) = 0, Theta_0 divisible by t(t-u)(t-2u), F of degree <= 1 in sigma",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0 and Fd.degree() <= 1)

fU = sp.lambdify(u, sp.Poly(Uh, t).all_coeffs(), 'mpmath')
fOm = sp.lambdify(u, co(Om), 'mpmath')
pv = mp.polyval
def pdl(c, r):
    q = [c[0]]
    for x in c[1:]: q.append(x + r*q[-1])
    return q[:-1]
def pm(p, q):
    o = [mp.mpf(0)]*(len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): o[i + j] = o[i + j] + x*y
    return o
def pint(c):
    n = len(c)
    return sum(x/(n - i) for i, x in enumerate(c))

def cand(u0, sg):                      # as in Script CM; sg = None means sigma = infinity
    inf = sg is None; a0 = 2*u0
    Uc = fU(u0); Q = pdl(Uc, 1)
    Qu, Qa, eh, d2 = pv(Q, u0), pv(Q, a0), 126*Dn(1 - a0), Dn(a0)
    if inf:
        kap = u0/(2*Qu); G = [kap*Q[0], kap*Q[1] + 1/(2*u0), kap*Q[2] - 1, kap*Q[3]]
    else:
        kap = u0*(u0 - sg)/(2*Qu)
        G = [kap*Q[0] + 1/(2*u0), kap*Q[1] - 1 - sg/(2*u0), kap*Q[2] + sg, kap*Q[3]]
    g3 = G[0]; g = pdl(G, u0)
    rt = mp.sqrt(g[1]**2 - 4*g[0]*g[2])
    c6, c7 = (-g[1] - rt)/(2*g[0]), (-g[1] + rt)/(2*g[0])
    O = [w/(60*u0*d2) for w in fOm(u0)]
    th = O[2]/(c6*c7); l1 = 2*u0*(O[0] - th); lu = u0**2*(7*d2 + 8*Dn(u0))/(30*d2)
    if inf: c8 = (th + g3*(lu - l1*u0))/(g3*(u0/2 - l1))
    else:   c8 = (g3*(lu - l1*u0) - th*sg)/(g3*(u0/2 - l1) - th)
    P4 = pm(pm([1, -u0], [1, -c6]), pm([1, -c7], [1, -c8]))
    om = pm([1, -a0, 0], Uc); P40 = pv(P4, 0)
    rs = mp.polyroots(Q, maxsteps=500, extraprec=300)
    M = mp.matrix(3, 3); rhs = mp.matrix(3, 1)
    for i, r in enumerate(rs):
        w = pv(P4, r)*pint(pdl(om, r))
        kf = eh*a0*P40*(r - 1)*(1 if inf else ((r - sg)/sg)**2)
        M[i, 0] = w*r**2; M[i, 1] = w*r; M[i, 2] = w + kf; rhs[i] = -w*r**3
    p = mp.lu_solve(M, rhs)
    E = [mp.mpf(1), p[0], p[1], p[2]]
    Kc = eh*a0*P40*p[2]*(1 if inf else 1/sg**2)
    PS = pm(P4, E); dPa = a0*pv(PS, a0); Y4 = -2*u0**2
    if inf: Y5 = Kc*kap**2*Q[0]**2*(1 - a0)/Y4; f = 1
    else:   Y5 = Kc*kap**2*(1 - a0)*sg*pv(Q, sg)**2/(pv(PS, sg)*Y4); f = a0 - sg
    A_ = kap*a0*Qa
    b4 = kap*a0*Y5/((1 - a0)*(Y5 - Y4)*(f*Y4 - A_))
    b5 = -kap*a0*Y4/((1 - a0)*(Y5 - Y4)*(f*Y5 - A_))
    T = (b4 + b5)*Qa - Kc*f**2/dPa + 1/(1 - a0)
    nd = [u0, c6, c7, c8] + list(mp.polyroots(E, maxsteps=500, extraprec=300))
    dPS = [x*(len(PS) - 1 - i) for i, x in enumerate(PS[:-1])]
    bs = [Kc*(1 if inf else (c - sg)**2)/(pv(Q, c)*c*(c - a0)*pv(dPS, c)) for c in nd]
    b12 = pint(pm(Q, [1, -a0, 0]))/((1 - a0)*pv(Q, 1))
    allp = [mp.mpf(0), a0] + nd
    real = max(abs(mp.im(c)) for c in nd) < mp.mpf('1e-18')
    sep = min(abs(x - y) for i, x in enumerate(allp) for y in allp[i + 1:])
    return dict(nd=nd, bs=bs, b12=b12, kap=kap, Q=Q, th=th, l1=l1, lu=lu, T=T,
                adm=bool(real and sep > mp.mpf('1e-10')))

def elim(rows, n):                     # rank of the coefficient part, and the inconsistency of [A | r]
    Mx = []
    for r in rows:
        sc = max(abs(x) for x in r[:n])
        Mx.append([x/sc for x in r] if sc > 0 else list(r))
    rk = 0; tol = mp.mpf('1e-12')
    for col in range(n):
        if rk >= len(Mx): break
        p = max(range(rk, len(Mx)), key=lambda i: abs(Mx[i][col]))
        if abs(Mx[p][col]) < tol: continue
        Mx[rk], Mx[p] = Mx[p], Mx[rk]
        for i in range(rk + 1, len(Mx)):
            fct = Mx[i][col]/Mx[rk][col]
            Mx[i] = [x - fct*y for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk, max([abs(r[n]) for r in Mx[rk:]] + [mp.mpf(0)])

def lintest(c, u0, sg, perm):          # Proposition 89.1
    a0 = 2*u0; nd, bs, kap, Q = c['nd'], c['bs'], c['kap'], c['Q']
    idx = {6: 1, 7: 2, 8: 3, 9: 4 + perm[0], 10: 4 + perm[1], 11: 4 + perm[2]}
    cs = {j: nd[idx[j]] for j in idx}; cs[12] = mp.mpf(1)
    bw = {j: bs[idx[j]] for j in idx}; bw[12] = c['b12']
    Yv = {j: kap*cs[j]*pv(Q, cs[j])/(1 if sg is None else cs[j] - sg) for j in idx}; Yv[12] = mp.mpf(0)
    P = lambda z: z**2 - z**3/(2*u0)
    pi = lambda z: z*(z - u0)*(z - a0)
    rho = {j: Yv[j] - P(cs[j]) for j in range(6, 13)}
    rho[6] = mp.mpf(0); rho[7] = mp.mpf(0)
    zeta = {j: u0/2*(cs[j] - a0)*rho[j] for j in range(6, 13)}
    Th = lambda z: c['th']*z*(z - u0)*(z - a0)*(z - cs[6])*(z - cs[7])
    lam = lambda z: c['lu'] + c['l1']*(z - u0)
    known = {(7, 6): mp.mpf(0),
             (8, 6): zeta[8]*(cs[7] - cs[8])/((cs[7] - cs[6])*pi(cs[6])),
             (8, 7): zeta[8]*(cs[8] - cs[6])/((cs[7] - cs[6])*pi(cs[7]))}
    r8 = (known[(8, 6)]*cs[6]*pi(cs[6]) + known[(8, 7)]*cs[7]*pi(cs[7])
          - Th(cs[8]) - (cs[8] - a0)*lam(cs[8])*rho[8])
    var = {}
    for i in range(9, 13):
        for j in range(6, i): var[(i, j)] = len(var)
    n = len(var) + 1                   # the last unknown is kappa/x
    rows = []
    for i in range(9, 13):
        eqs = ([pi(cs[j]) for j in range(6, i)], zeta[i]), \
              ([cs[j]*pi(cs[j]) for j in range(6, i)], Th(cs[i]) + (cs[i] - a0)*lam(cs[i])*rho[i]), \
              ([zeta[j] + cs[j]*pi(cs[j]) for j in range(6, i)], cs[i]*zeta[i])
        for wl, rh in eqs:
            r = [mp.mpf(0)]*(n + 1)
            for k, j in enumerate(range(6, i)): r[var[(i, j)]] = wl[k]
            r[n] = rh; rows.append(r)
    for j in range(6, 12):
        for k in (0, 1):
            r = [mp.mpf(0)]*(n + 1)
            rh = bw[j]*(1 - cs[j]) if k == 0 else bw[j]*(1 - cs[j]**2)/2
            for i in range(j + 1, 13):
                w = bw[i]*(cs[i] if k else 1)
                if (i, j) in known: rh = rh - w*known[(i, j)]
                else: r[var[(i, j)]] = w
            if k: r[n - 1] = -bw[j]*Yv[j]/cs[j]
            r[n] = rh; rows.append(r)
    rk, inc = elim(rows, n)
    return rk, inc, abs(r8)

def best(c, u0, sg):
    res = [lintest(c, u0, sg, p) + (p,) for p in itertools.permutations(range(3))]
    return min(res, key=lambda z: z[1])

# ---- Part A: self-tests
Am = [[mp.sin(19*i + 7*j + 1) for j in range(19)] for i in range(24)]
z0 = [mp.cos(3*j + 2) for j in range(19)]
good = [row + [sum(x*y for x, y in zip(row, z0))] for row in Am]
bad = [list(r) for r in good]; bad[5][19] = bad[5][19] + 1
rg, ig = elim(good, 19); rb, ib = elim(bad, 19)
out("A1 elimination: consistent 24x19 system has rank 19 and inconsistency ~ 0; perturbed one is detected",
    rg == 19 and ig < mp.mpf('1e-20') and ib > mp.mpf('1e-6'))
okr = True
for sg in (None, mp.mpf('0.7')):
    c = cand(mp.mpf('0.3'), sg)
    rk, inc, r8 = lintest(c, mp.mpf('0.3'), sg, (0, 1, 2))
    print("    test point u = 0.3, sigma =", sg, ": row-8 residual", mp.nstr(r8, 5), " rank", rk, flush=True)
    okr = okr and r8 < mp.mpf('1e-18')
out("A2 row 8 with the explicit a_86, a_87 satisfies (E_1) (88.1(c)) in the test's own formulas", okr)

surv = 0; tested = 0
def report(tag, u0, sg, c):
    global surv, tested
    tested += 1
    rk, inc, r8, p = best(c, u0, sg)
    hit = inc < mp.mpf('1e-8')
    surv += 1 if hit else 0
    print("   ", tag, "u =", mp.nstr(u0, 18), " sigma =", "inf" if sg is None else mp.nstr(sg, 18),
          " nodes c_6..c_11:", [mp.nstr(mp.re(w), 10) for w in c['nd'][1:]], " best order of 9,10,11:", p,
          " rank:", rk, " inconsistency:", mp.nstr(inc, 6), " SURVIVES" if hit else " dead", flush=True)

# ---- Part B: sigma = infinity
F1p = sp.Poly(F1, u)
if F1p.is_zero:
    print("    F1 vanishes identically; Part B skipped (inspect by hand)", flush=True)
else:
    for r in sorted(set(F1p.real_roots()), key=lambda z: sp.N(z)):
        u0 = mp.mpf(str(sp.N(r, 40)))
        try:
            c = cand(u0, None)
            if c['adm'] and abs(c['T']) < mp.mpf('1e-12'): report("B:", u0, None, c)
        except Exception as ex:
            print("    B: u =", mp.nstr(u0, 18), ": evaluation failed (", repr(ex), ")", flush=True)
nB = tested; sB = surv
print("RESULT B: sigma = infinity: scalar candidates (admissible, |T| < 1e-12):", nB, "; survivors of the linear test:", sB,
      "[F1 exact; the rest at 30 digits]", flush=True)

# ---- Part C: finite sigma = -F0/F1
nroots = 0
try:
    fs = sp.lambdify(u, -F0/F1, 'mpmath')
    Tf = lambda x: mp.re(cand(x, fs(x))['T'])
    N = 3200; prev = None
    for i in range(N):
        x = mp.mpf(-2) + mp.mpf(4)*i/N + mp.mpf(1)/7919
        try: v = Tf(x)
        except Exception:
            prev = None; continue
        if prev is not None and v*prev[1] < 0:
            try:
                z = mp.findroot(Tf, (prev[0], x), solver='illinois', tol=1e-22, maxsteps=80)
                c = cand(z, fs(z))
                if prev[0] <= z <= x and abs(c['T']) < mp.mpf('1e-15'):
                    nroots += 1
                    if c['adm']: report("C:", z, fs(z), c)
                    else: print("    C: u =", mp.nstr(z, 18), ": root of T, node set not admissible", flush=True)
            except Exception:
                pass
        prev = (x, v)
    print("RESULT C: finite sigma: roots of T on the grid u in (-2, 2):", nroots, "; admissible:", tested - nB,
          "; survivors of the linear test:", surv - sB, "[numerical, grid-limited: a list, not a decision]", flush=True)
except Exception as ex:
    print("RESULT C: scan failed (", repr(ex), "); no list", flush=True)

print("VERDICT: (Z12-sigma):", "no scalar candidate found passes the 24 x 19 linear test" if surv == 0
      else str(surv) + " candidate(s) pass the linear test: see the SURVIVES lines",
      "[setup exact; candidates and test at 30 digits; finite sigma limited to the grid]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 90, 2026-12-16 10:40, 11 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH to CO. This session works on leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}, piece (Z12-Reg) with κ = 0. That part is now reduced entirely to two scripts: CO (session 89, four μ-nodes) and CP (this session, seven μ-nodes).

- **R.** 89.2 (a) to (e) and Theorem 89B are re-derived and stand. One **[ERROR]** in session 89's sketch 3.5: "node 2u gives a second equation" is false. The weight condition at 2u is an identity (Lemma 90.2(c)), so the scalar system of the seven-node case has one equation, not two. No theorem is affected.
- **Lemma 90.1 [PROOF].** |G| = 2 collapses. Δ_2·q = 0 and Δ_2·(q∘q) = 0 force q_g q_g′ = 0, and then G = {g, 11} with q_11 = 0, q_g ≠ 0, 8 ≤ g ≤ 10, Δ_2 = (b_11/2)(e_11 − e_1), row 11 = α·b∘q, and μ on exactly seven nodes. So (Z12-κ0-G2) is the seven-node case with one simple stage at node 0, and it needs no separate treatment.
- **Theorem 90A [PROOF].** In the seven-node case (stage 11 at node 0 with q_11 = 0; stages 3, 6, …, 10 simple, node 0 allowed among stages 8 to 10):
  - q = k′·Q̂_1(c) on stages 3, 6, …, 10, with v = v_1(t − 1) and 2u ≠ 1. The cases v_1 = 0, σ′ = 2u and σ′ at a node are treated.
  - Rows 3, 6, 7 give one equation F_0(u) = 0. F_0 is the σ-free coefficient of session 88's F = F_0 + σF_1: the case is formally "σ = 0".
  - Row 8 fixes c_8 by a linear equation.
- **Lemma 90.2 [PROOF].** The quadrature conditions reduce to three linear equations for (t − c_9)(t − c_10) and m. The weight conditions at 0, 2u and 1 hold by identity or by definition. Y_5 follows from one linear-fractional equation. So every scalar is a function of u, with the single equation F_0(u) = 0.
- **Proposition 90.3 [PROOF].** At each candidate, 19 unknowns satisfy 34 linear equations:
  - the unknowns are the 13 entries a_ij (i = 9, 10, 12; 6 ≤ j < i), α, four constants of Δ_3 and Δ_4, and one constant of μA;
  - the equations are rows 9, 10, 12 of (E_0), (E2), (E_1), columns 6 to 11 of D(1), columns 6 to 10 of Δ_2, Δ_3, Δ_4, and columns 6 to 9 of μA = ω(c − c_10)∘μ.

  Script CP decides: F_0 and its real roots exactly, the scalars and the test at 40 digits.
- **[CONJECTURE]** CP finds no survivor. The only evidence is the count (34 against 19).

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: case (b); case (a) with μ on two nodes, κ = 0, (Xaκ4) | empty | 73.1–80A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 = 0 | empty: proof | 81.1, 86A |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}, (Z12-Reg), κ ≠ 0: (Z12-σ) | reduced to scripts (CM, CN pending; finite σ grid-limited) | 87A, 88A, 89.1 |
| same: (Z12-d), (Z12-7) | open: framed | 87A |
| Z = {1,2}, (Z12-Reg), κ = 0, four μ-nodes | four equations in u; CO pending (exact) | 89.2, 89B |
| same, seven μ-nodes, **including \|G\| = 2** | **one equation in u, then a 34 × 19 linear test; CP pending** | 89.2, 90.1–90.3 |
| Z = {1,2}: (Z12-R1), (Z12-R2) | open: framed | 86B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. Places to watch: finite-σ (Z12-σ), and the seven-node κ = 0 case, whose scalar system is square (one equation, one unknown), so only the linear test can exclude its candidates.

**Resting on.** Cited and not visible to me:
- 13A (dim 𝒩 = 3);
- 49A (dim N_5 = 2, μ ∈ N_5, q_12 = 0);
- 80.1/85.1 and 31A (D_5 = span(e_2, q·P_2(c), c·D(c)), hence (E_0), (E2), (E_1));
- 86B (in (Z12-Reg): rows 6, 7 regular, D(1 − 2u) ≠ 0);
- Fang's Lemma 6.

Re-derived here: the twin functional for b_1 = 0, the constants of Θ, the quadrature lock 84.1, and the one-dimensionality used in 84A.

**Agenda.**
- R: settled through session 89.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in the last two sessions.

**Plan** (about 11 sessions left).
- 91: (Z12-d), (Z12-7), (Z12-R1), (Z12-R2).
- 92: Z′ = T.
- 93: |Z′| = 4, 5, 6.
- 94–95: M = 1 with m = 1.
- 96–97: L-L2, L-K, L-M1m3.
- 98: F and H.
- 99–100: G.

**Where session 91 should start.**
1. Referee 90.1 (short), then 90A's three sub-cases for the root of v and the identity (W_a) of 90.2(c).
2. (Z12-R1): c_6 = 2u gives the dead row ρ_0 on {4, 5, 6} in N_5 ∖ N_6 (78.1, 78.2). Here N_5 = span(μ, Δ_2), so ρ_0 = αμ + βΔ_2. Stage 3 has μ ≠ 0 off {4, 5, 6}, so check first whether the support argument of 78A closes R1 at once.
3. (Z12-d) and (Z12-7): try the device of 90.1 (Δ_2·q = Δ_2·(q∘q) = 0 on a node class) and the lock 84.1.

```json
{"session": 90, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-Reg) with kappa = 0: reduced entirely to two scripts (CO from session 89, CP new). Session 89 refereed: 89.2 and 89B stand; one error in its sketch 3.5 (the weight condition at node 2u is an identity, not a second equation). New, hand proofs. Lemma 90.1: the two-stage case |G| = 2 collapses, because Delta_2.q = 0 and Delta_2.(q*q) = 0 force q_g q_g' = 0, so G = {g, 11} with q_11 = 0, Delta_2 = (b_11/2)(e_11 - e_1), row 11 = alpha b*q, mu on exactly seven nodes: it is the seven-node case with a simple stage at node 0, and (Z12-k0-G2) disappears as a separate residual. Theorem 90A (seven nodes): q = k' Q1(c) on stages 3,6..10 with Q1 = Uhat/(t-1), v = v_1 (t-1), 2u != 1 (all sub-cases for the root of v treated); rows 3,6,7 give one equation F_0(u) = 0, where F_0 is the sigma-free coefficient of session 88's F (the case is formally sigma = 0); row 8 gives c_8 linearly. Lemma 90.2: quadrature reduces to three linear equations for (t-c_9)(t-c_10) and m; the weight conditions at 0, 2u, 1 are identities or definitions; Y_5 from one linear-fractional equation; so the scalar system is one equation in one unknown. Proposition 90.3: at each candidate 19 unknowns (13 entries of rows 9, 10, 12, alpha, four constants of Delta_3, Delta_4, one of mu A) satisfy 34 linear equations. Script CP decides (F_0 and its real roots exact, scalars and test at 40 digits; outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2}: (Z12-sigma) pending CM, CN; kappa = 0 pending CO, CP; (Z12-d), (Z12-7), (Z12-R1), (Z12-R2) open; Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 89", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2}: (Z12-sigma) reduced to CM, CN (pending); (Z12-Reg) with kappa = 0 reduced to CO and CP (pending), its two-stage part absorbed (90.1); (Z12-d), (Z12-7), (Z12-R1), (Z12-R2) open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for the last two sessions", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 90.1-90.3; then (Z12-R1), (Z12-R2), (Z12-d), (Z12-7)",
 "all_settled": false}
```

## 2. Check of the previous session

**89.2 [CHECKED].**
- (a) μ and cμ lie in b∘D_4 ⊂ 𝒩 and vanish at stage 1; Δ_2(1) ≠ 0.
- (b) A zero-sum row on one node class that kills q and vanishes at stages 2 and 12 kills P_4(c) + D_4 = E_4, so it lies in 𝒩. Two of the stages 3, 4, 6 lie off the class (μ ≠ 0, Δ_2 = 0, distinct nodes), which gives α = β = 0. Consequences (i) and (ii) follow. For |G| = 2 the constraint matrix has rank 2 unless q_g = q_g′ = 0, and q_g = q_g′ ≠ 0 would give the row e_g − e_g′ with zero entry at stage 1.
- (c) Δ_2 = d(e_g − e_1) ∈ N_6 gives a_g ∈ N_5 = span(μ, Δ_2). The entry at g kills β, and Lemma 6 gives α ≠ 0. Columns j > g see no row of 𝒩, so c_11 = 1 if g ≤ 10 and c_10 = 1 if g ≤ 9. For g = 10 the partner count fails (three stages need partners, two are free). Columns 11 of D(1) and Δ_2 give d = b_11 − b_11/2.
- (d), (e) Re-derived, including ε = δε̂ (from ∫Û = 1 − ε̂ and ∫D = 1/630) and b_11Q̂_1(0) = ε̂.

**89B [CHECKED].**
- v = 0 follows from three nodes with two different q each.
- "Five nodes containing 0 and 1" is correct for any rule with at most five node values: ω = t(t − 1)r with deg r ≤ 3 would be orthogonal to P_3, and p = r contradicts that.
- Θ(0) = Θ(a) = 0 with ν = 2u⁴/(15D(a)), and λ(u) = u²(7D(a) + 8D(u))/(30D(a)).
- (t − u)(t − a)P = −t²(t − u)(t − a)²/(2u).
- Script CO's Th0 equals 60uD(a)·Θ_0 term by term.

**[ERROR] 89's sketch 3.5,** last step: "node 2u gives a second [equation]". The weight condition at 2u follows from the twin equations at stages 4, 5 and the μ node sum at 2u (90.2(c)). The first equation, from rows 3, 6, 7, stands.

## 3. Work

Setting and notation are those of 89's 3.2:
- a = 2u, b_1 = b_2 = 0, Y = xq, P = t² − t³/(2u);
- Λ = q_5e_4 − q_4e_5 = δ·b∘Û(c) + (v_0 + v_1c)∘μ + v_2Δ_2 + δε̂e_1, with δ = q_5 − q_4;
- Û = (t − 1)Q̂_1, ∫tÛp = a·p(a) on P_3, ε̂ = 126D(1 − a) ≠ 0;
- G = the stages 3..11 at node 0.

### 3.1 Lemma 90.1: |G| = 2 collapses [PROOF]

Let G = {g, g′} with g < g′, so Δ_2 = d_ge_g + d_g′e_g′ − (d_g + d_g′)e_1 with d_g + d_g′ ≠ 0 and q_g ≠ q_g′ (89.2(b)).
- q ∈ E_3 and q∘q ∈ E_6, and Δ_2 ∈ N_6. So d_gq_g + d_g′q_g′ = 0 and d_gq_g² + d_g′q_g′² = 0. The determinant is q_gq_g′(q_g′ − q_g), hence **q_gq_g′ = 0**.
- q_g = 0 gives d_g′ = 0 and Δ_2 = d(e_g − e_1). As in 89.2(c), a_g = αμ with α ≠ 0, so a_{g,g′} = 0 gives q_g′ = 0. Contradiction.
- So q_g′ = 0, q_g ≠ 0, d_g = 0 and Δ_2 = d(e_g′ − e_1). Then a_g′ = α·b∘q with α ≠ 0, and q_j = 0 for j ≥ g′. The column argument of 89.2(c) gives g′ ≥ 10.
- g′ = 10 is impossible: μ would sit on stages 3..9, on at most six nodes, with zero node sums, but stage g is alone at node 0 with b_gq_g ≠ 0.
- So g′ = 11. With six nodes the same contradiction arises, so μ sits on exactly seven nodes: stages 3, 6, …, 10 are simple and one of them is g at node 0.
- g = 7 is impossible, since Y_7 = P(0) = 0. So g ∈ {8, 9, 10}.
- At stage g the twin reads δÛ(0) + v(0)q_g = 0, the same form as at the other simple stages. ∎

So from here on: Δ_2 = (b_11/2)(e_11 − e_1), q_11 = 0, a_11 = α·b∘q, b_11 = ε̂/Q̂_1(0), and 𝒮 = {3, 6, 7, 8, 9, 10} are simple stages with q ≠ 0 at six distinct nodes ≠ a. Node 0 is allowed for stages 8, 9, 10. Write Π_𝒮 = Π_{i∈𝒮}(t − c_i), so b_iq_i = m/((c_i − a)Π_𝒮′(c_i)) on 𝒮 and b_4q_4 + b_5q_5 = m/Π_𝒮(a), with m ≠ 0.

### 3.2 Theorem 90A: the cubic lock and the row equation [PROOF]

**Step 0.** v = v_0 + v_1t is not zero, since otherwise Û would vanish at six nodes. Multiplying the twin equations at stages 4 and 5 by q_4 and q_5 and adding:

(Q1) v(a)(b_4q_4² + b_5q_5²) = −δmÛ(a)/Π_𝒮(a).

If v(a) = 0, then Û(a) = 0, and the twin gives q_5 = q_4 = 0. So **v(a) ≠ 0**.

**Step 1: q = Q(c) on 𝒮, with Q a polynomial of degree ≤ 3 and vQ = −δÛ.** Use b·(c^k q∘q) = 0 for k ≤ 2, that is Σ_𝒮 μ_ic_i^kq_i + a^k(b_4q_4² + b_5q_5²) = 0.
- *v_1 ≠ 0, root σ′ not a node of 𝒮.* Then q_i = −δÛ(c_i)/(v_1(c_i − σ′)). The residues of t^kÛ/((t − σ′)(t − a)Π_𝒮) sum to zero (degrees ≤ 6 against 8). With (Q1) the terms at a cancel. What is left is σ′^kÛ(σ′) = 0, so Û(σ′) = 0.
- *v_1 ≠ 0, σ′ = c_{i_0}.* The twin gives Û(σ′) = 0, so Q = −δÛ/v is a cubic and q = Q(c) on 𝒮 ∖ {i_0}. The residues of t^kQ/((t − a)Π_𝒮) and (Q1) leave μ_{i_0}σ′^k(q_{i_0} − Q(σ′)) = 0. So q_{i_0} = Q(σ′).
- *v_1 = 0.* q = Q_4(c) with Q_4 = −δÛ/v_0. For k = 2 the residue sum is the leading coefficient of Q_4, which must vanish: deg Û ≤ 3.

**Step 2: Q = k′Q̂_1.** Quadrature lock: b·(q∘g(c)) = 0 for deg g ≤ 5, and q = Q(c) on the weighted stages off {4, 5, 11, 12}. So ∫Qg = 0 for g ∈ t(t − 1)(t − a)P_2.
- Q̂_1 lies in this orthogonal complement, because ∫t(t − a)pÛ = 0.
- The complement is one-dimensional. Otherwise some t(t − 1)(t − a)p ≠ 0 would be orthogonal to P_3. It would be a combination of the shifted Legendre polynomials P_4*, P_5*, whose values (1, 1) and (−1, 1) at 0 and 1 are independent.

So Q = k′Q̂_1 with k′ ≠ 0, and **v = −(δ/k′)(t − 1)**. In particular v_1 ≠ 0, σ′ = 1 and, by Step 0, **2u ≠ 1**.

**Step 3: rows 3, 6, 7.** Put κ″ = xk′. Rows 3, 6, 7 are regular, so G := κ″Q̂_1 − P vanishes at u, c_6, c_7.
- κ″ = u²/(2Q̂_1(u)).
- G ≠ 0: otherwise Û ∝ t²(t − a)(t − 1), and p = (t − a)(t − 1) gives ∫t³(t − a)²(t − 1)² = 0.
- So G = g_3(t − u)(t − c_6)(t − c_7).
- As in 89B(3), Θ = θ·t(t − u)(t − a)(t − c_6)(t − c_7) = t(t − u)(t − a)[Ω_0 − (λ_1/2u)t(t − a)]. Hence Ω_0 − (λ_1/2u)·t(t − a) = (θ/g_3)·G/(t − u).

Three coefficients against two free constants:

**F_0(u) := det[Ω_0 ; t(t − a) ; (u³Q̂_1 − Q̂_1(u)t²(2u − t))/(t − u)] = 0.**

This is session 88's F(u, σ) at σ = 0.

**Step 4: row 8.** ρ_8 = G(c_8), and (E_0), (E2), (E_1) give (c_8 − a)(u·c_8/2 − λ(c_8))ρ_8 = Θ(c_8), as in 81.1(d). Dividing out the common factors: g_3(u·c_8/2 − λ(c_8)) = θ·c_8. This is linear in c_8, and it is valid at c_8 = 0 too. ∎

### 3.3 Lemma 90.2: the scalar system [PROOF]

Let M = m/k′, so b_i = M/(Q̂_1(c_i)(c_i − a)Π_𝒮′(c_i)) on 𝒮. Assume Q̂_1 has three simple roots r_j with Q̂_1(a)Q̂_1(1) ≠ 0; the script flags the contrary.

**(a)** For deg f ≤ 8 the residues of f/(Q̂_1(t − a)Π_𝒮) sum to zero (8 against 10). So Σ_𝒮 b_if(c_i) is a combination of f(a) and f(r_j), and the rule is a six-point rule on {0, a, 1, r_1, r_2, r_3}. Its node polynomial t(t − a)Û is orthogonal to P_2 by identity. So the rule is exact to degree 8 exactly when its six weights are the interpolatory ones, W_6(ρ)/ω_6′(ρ) with ω_6 = t(t − a)Û and W_6(ρ) = ∫ω_6/(t − ρ).

**(b) At r_j:** Π_𝒮(r_j)W_6(r_j) + M·r_j(r_j − 1) = 0 for j = 1, 2, 3. With Π_𝒮 = (t − u)(t − c_6)(t − c_7)(t − c_8)·(t² + e_1t + e_0), these are three linear equations for (e_1, e_0, M).

**(c) At 0, 1, a.**
- At 0: b_11 = ε̂/Q̂_1(0) equals W_6(0)/ω_6′(0), because ∫(t − a)Û = aε̂. This is an identity.
- At 1: this defines b_12 = ∫t(t − a)Q̂_1/((1 − a)Q̂_1(1)).
- At a: (W_a) (b_4 + b_5)Q̂_1(a) − M/Π_𝒮(a) = 1/(a − 1).
- With R_a = k′Q̂_1(a), the twin gives b_4 = q_5/(v_1(a − 1)(q_4 − R_a)) and b_5 = −q_4/(v_1(a − 1)(q_5 − R_a)), where v_1 = −δ/k′.
- Hence b_4 + b_5 = −k′(q_4 + q_5 − R_a)/((a − 1)(q_4 − R_a)(q_5 − R_a)) and b_4q_4 + b_5q_5 = −k′q_4q_5/((a − 1)(q_4 − R_a)(q_5 − R_a)).
- Inserting these and the node sum b_4q_4 + b_5q_5 = m/Π_𝒮(a), the left side of (W_a) is [q_4q_5 − R_a(q_4 + q_5 − R_a)]/((a − 1)(q_4 − R_a)(q_5 − R_a)) = 1/(a − 1). **(W_a) is an identity.**

**(d)** The node sum at a is the only equation for Y_5: −Y_4Y_5Π_𝒮(a) = M(a − 1)(Y_4 − A)(Y_5 − A), with A = κ″Q̂_1(a) and Y_4 = −2u².

**(e)** With q = Q(c) on 𝒮, the conditions b·(c^k q∘q) = 0 reduce to b_4q_4(q_4 − R_a) + b_5q_5(q_5 − R_a) = 0, which the twin gives. Δ_2·(q∘q) = 0 is trivial. ∎

**Count.** One unknown u and one equation F_0(u) = 0; everything else follows. This is a count, not a proof of solvability.

### 3.4 Proposition 90.3: the linear test [PROOF]

Row 11 = α·b∘q satisfies (E_0), (E2), (E_1) automatically, because μ ∈ N_5 kills π(c), cπ(c) and ζ. The rows of 𝒩 = span(μ, cμ, Δ_2), restricted to stages 6..10, are (w_0 + w_1c)∘μ. Therefore:
- Δ_3 = (w⁰₂ + w¹₂c)∘μ and Δ_4 = (w⁰₃ + w¹₃c)∘μ on columns 6..10.
- μA ∈ 𝒩, since μ ∈ N_5. Column 11 gives no Δ_2 part (q_12 = 0), and column 10 gives a root at c_10 (q_11 = q_12 = 0). So μA = ω(c − c_10)∘μ on columns 6..10.

**The system.**
- Unknowns: a_ij for i ∈ {9, 10, 12}, 6 ≤ j < i (13 of them), α′ = α/x, w⁰₂, w¹₂, w⁰₃, w¹₃ and ω. That is 19.
- Equations:
  - rows 9, 10, 12 of (E_0), (E2), (E_1): 9;
  - columns 6..11 of D(1): 6;
  - columns 6..10 of Δ_2 = 0, of Δ_3 and of Δ_4: 15;
  - columns 6..9 of μA: 4.

  That is 34.
- Known entries: a_76 = 0 and a_86, a_87 (81.1(d)).

Columns 2 to 5 and the conditions of levels 6 to 8 are not used, so a consistent system would be a candidate, not a method. ∎

## 4. Computations to run

**Script CP (session 90): decides the seven-node case of (Z12-Reg), κ = 0, including |G| = 2.**

*Purpose.*
- Part A checks the identities of 90A and 90.2 exactly. At a test value of u it also checks numerically that the constructed weights form a degree-8 rule, and that row 8 satisfies (E_1) through the test's own formulas.
- Part B computes F_0 ∈ ℚ[u] and its real roots exactly. At each root it builds the scalars at 40 digits, checks admissibility (real distinct nodes, nonzero weights) and runs the 34 × 19 test for both orders of stages 9, 10.

*Confirms.* "RESULT: (Z12-k0-7) EMPTY": no admissible root of F_0 passes the linear test and no root is degenerate.

*Refutes.* A SURVIVES line (inconsistency < 1e-10) is a candidate structure. A DEGENERATE line or F_0 ≡ 0 leaves the case undecided.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 40
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
Q1u = sp.expand(Q1.subs(t, u))
G7 = sp.expand(sp.cancel(sp.expand(u**3*Q1 - Q1u*t**2*(2*u - t))/(t - u)))
co = lambda e: [sp.Poly(e, t).coeff_monomial(t**k) for k in (2, 1, 0)]
F0 = sp.expand(sp.Matrix([co(Om), [1, -a, 0], co(G7)]).det())
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
out("A0 Uhat(1) = 0; Theta_0 = t(t-u)(t-2u)*Omega_0; (t-u) divides u^3*Q1 - Q1(u)*t^2*(2u-t)",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0
    and sp.expand(G7*(t - u) - u**3*Q1 + Q1u*t**2*(2*u - t)) == 0)
out("A1 Q1 orthogonal to t(t-1)(t-a)P_2; int (t-a)(t-1)Q1 = a*eps; int t(t-1)Q1 = a",
    all(sp.expand(I01(Q1*t*(t - 1)*(t - a)*t**k)) == 0 for k in range(3))
    and sp.expand(I01((t - a)*(t - 1)*Q1) - a*eps) == 0 and sp.expand(I01(t*(t - 1)*Q1) - a) == 0)
L4, L5 = sp.legendre(4, 2*t - 1), sp.legendre(5, 2*t - 1)
out("A2 no quintic orthogonal to P_3 vanishes at 0 and 1 (the complement in 90A Step 2 is one-dimensional)",
    L4.subs(t, 0)*L5.subs(t, 1) - L4.subs(t, 1)*L5.subs(t, 0) != 0)

fU = sp.lambdify(u, sp.Poly(Uh, t).all_coeffs(), 'mpmath')
fOm = sp.lambdify(u, co(Om), 'mpmath')
pv = mp.polyval
def pdl(c, r):
    q = [c[0]]
    for x in c[1:]: q.append(x + r*q[-1])
    return q[:-1]
def pm(p, q):
    o = [mp.mpf(0)]*(len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): o[i + j] = o[i + j] + x*y
    return o
def pint(c):
    n = len(c)
    return sum(x/(n - i) for i, x in enumerate(c))
cl = lambda z: mp.re(z) if abs(mp.im(z)) < mp.mpf('1e-28') else z

def cand(u0):
    a0 = 2*u0; Uc = fU(u0); Q = pdl(Uc, 1)
    Qu, Qa, Qone, Q0 = pv(Q, u0), pv(Q, a0), pv(Q, 1), pv(Q, 0)
    eh, d2 = 126*Dn(1 - a0), Dn(a0)
    kap = u0**2/(2*Qu)
    G = [kap*Q[0] + 1/(2*u0), kap*Q[1] - 1, kap*Q[2], kap*Q[3]]
    g3 = G[0]; g = pdl(G, u0)
    rt = mp.sqrt(g[1]**2 - 4*g[0]*g[2])
    c6, c7 = cl((-g[1] - rt)/(2*g[0])), cl((-g[1] + rt)/(2*g[0]))
    O = [w/(60*u0*d2) for w in fOm(u0)]
    th = O[2]/(c6*c7); l1 = 2*u0*(O[0] - th); lu = u0**2*(7*d2 + 8*Dn(u0))/(30*d2)
    den8 = g3*(u0/2 - l1) - th
    c8 = cl(g3*(lu - l1*u0)/den8)
    P4 = pm(pm([1, -u0], [1, -c6]), pm([1, -c7], [1, -c8]))
    om = pm([1, -a0, 0], Uc)
    rs = mp.polyroots(Q, maxsteps=500, extraprec=400)
    Mx = mp.matrix(3, 3); rhs = mp.matrix(3, 1)
    for i, r in enumerate(rs):
        w = pv(P4, r)*pint(pdl(om, r))
        Mx[i, 0] = w*r; Mx[i, 1] = w; Mx[i, 2] = r*(r - 1); rhs[i] = -w*r**2
    p = mp.lu_solve(Mx, rhs)
    e1, e0, Mm = cl(p[0]), cl(p[1]), cl(p[2])
    PS = pm(P4, [1, e1, e0])
    nd = [u0, c6, c7, c8] + [cl(z) for z in mp.polyroots([1, e1, e0], maxsteps=500, extraprec=400)]
    dPS = [x*(len(PS) - 1 - i) for i, x in enumerate(PS[:-1])]
    bs = [Mm/(pv(Q, c)*(c - a0)*pv(dPS, c)) for c in nd]
    b11 = eh/Q0
    b12 = pint(pm(Q, [1, -a0, 0]))/((1 - a0)*Qone)
    Ba = (1/(a0 - 1) + Mm/pv(PS, a0))/Qa
    Y4 = -2*u0**2; A_ = kap*Qa
    Y5 = Mm*(a0 - 1)*(Y4 - A_)*A_/(Y4*pv(PS, a0) + Mm*(a0 - 1)*(Y4 - A_))
    mom = max(abs(sum(b*c**k for b, c in zip(bs, nd)) + Ba*a0**k + (b11 if k == 0 else 0) + b12
                  - mp.mpf(1)/(k + 1)) for k in range(9))
    allp = [a0] + nd
    real = max(abs(mp.im(c)) for c in nd) < mp.mpf('1e-25')
    sep = min(abs(x - y) for i, x in enumerate(allp) for y in allp[i + 1:])
    wts = bs + [b11, b12, Ba]
    adm = bool(real and sep > mp.mpf('1e-12') and min(abs(c6), abs(c7)) > mp.mpf('1e-12')
               and all(mp.mpf('1e-25') < abs(w) < mp.mpf('1e25') for w in wts))
    dg = min(abs(Qa), abs(Qone), abs(den8), abs(g3),
             min(abs(x - y) for i, x in enumerate(rs) for y in rs[i + 1:]))
    return dict(nd=nd, bs=bs, b11=b11, b12=b12, kap=kap, Q=Q, th=th, l1=l1, lu=lu, Y5=Y5, Y4=Y4,
                mom=mom, adm=adm, degen=bool(dg < mp.mpf('1e-18')), zero=min(abs(c) for c in nd[3:]))

def elim(rows, n):
    Mx = []
    for r in rows:
        sc = max(abs(x) for x in r[:n])
        Mx.append([x/sc for x in r] if sc > 0 else list(r))
    rk = 0; tol = mp.mpf('1e-15')
    for col in range(n):
        if rk >= len(Mx): break
        p = max(range(rk, len(Mx)), key=lambda i: abs(Mx[i][col]))
        if abs(Mx[p][col]) < tol: continue
        Mx[rk], Mx[p] = Mx[p], Mx[rk]
        for i in range(rk + 1, len(Mx)):
            f = Mx[i][col]/Mx[rk][col]
            Mx[i] = [x - f*y for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk, max([abs(r[n]) for r in Mx[rk:]] + [mp.mpf(0)])

def lintest(c, u0, perm):               # Proposition 90.3: 34 equations, 19 unknowns
    a0 = 2*u0; nd, bs, kap, Q = c['nd'], c['bs'], c['kap'], c['Q']
    idx = {6: 1, 7: 2, 8: 3, 9: 4 + perm[0], 10: 4 + perm[1]}
    cs = {j: nd[idx[j]] for j in idx}; cs[11] = mp.mpf(0); cs[12] = mp.mpf(1)
    bw = {j: bs[idx[j]] for j in idx}; bw[11] = c['b11']; bw[12] = c['b12']
    Yv = {j: kap*pv(Q, cs[j]) for j in idx}; Yv[11] = mp.mpf(0); Yv[12] = mp.mpf(0)
    P = lambda z: z**2 - z**3/(2*u0)
    pi = lambda z: z*(z - u0)*(z - a0)
    rho = {j: Yv[j] - P(cs[j]) for j in range(6, 13)}; rho[6] = mp.mpf(0); rho[7] = mp.mpf(0)
    zeta = {j: u0/2*(cs[j] - a0)*rho[j] for j in range(6, 13)}
    Th = lambda z: c['th']*z*(z - u0)*(z - a0)*(z - cs[6])*(z - cs[7])
    lam = lambda z: c['lu'] + c['l1']*(z - u0)
    known = {(7, 6): mp.mpf(0),
             (8, 6): zeta[8]*(cs[7] - cs[8])/((cs[7] - cs[6])*pi(cs[6])),
             (8, 7): zeta[8]*(cs[8] - cs[6])/((cs[7] - cs[6])*pi(cs[7]))}
    r8 = abs(known[(8, 6)]*cs[6]*pi(cs[6]) + known[(8, 7)]*cs[7]*pi(cs[7])
             - Th(cs[8]) - (cs[8] - a0)*lam(cs[8])*rho[8])
    var = {}
    for i in (9, 10, 12):
        for j in range(6, i): var[(i, j)] = len(var)
    iA = len(var); n = iA + 6           # iA: alpha'; iA+1..iA+4: Delta_3, Delta_4 constants; iA+5: omega
    rows = []
    for i in (9, 10, 12):
        js = list(range(6, i))
        for wl, rh in (([pi(cs[j]) for j in js], zeta[i]),
                       ([cs[j]*pi(cs[j]) for j in js], Th(cs[i]) + (cs[i] - a0)*lam(cs[i])*rho[i]),
                       ([zeta[j] + cs[j]*pi(cs[j]) for j in js], cs[i]*zeta[i])):
            r = [mp.mpf(0)]*(n + 1)
            for k, j in enumerate(js): r[var[(i, j)]] = wl[k]
            r[n] = rh; rows.append(r)
    def col(j, wf, rhs, extra=()):
        r = [mp.mpf(0)]*(n + 1); r[n] = rhs
        for i in range(j + 1, 13):
            w = wf(i)
            if (i, j) in known: r[n] = r[n] - w*known[(i, j)]
            elif i == 11: r[iA] = r[iA] + w*bw[j]*Yv[j]
            else: r[var[(i, j)]] = r[var[(i, j)]] + w
        for k, val in extra: r[k] = r[k] + val
        rows.append(r)
    for j in range(6, 12): col(j, lambda i: bw[i], bw[j]*(1 - cs[j]))
    for j in range(6, 11):
        mj = bw[j]*Yv[j]
        col(j, lambda i: bw[i]*cs[i], bw[j]*(1 - cs[j]**2)/2)
        col(j, lambda i: bw[i]*cs[i]**2, bw[j]*(1 - cs[j]**3)/3, ((iA + 1, -mj), (iA + 2, -mj*cs[j])))
        col(j, lambda i: bw[i]*cs[i]**3, bw[j]*(1 - cs[j]**4)/4, ((iA + 3, -mj), (iA + 4, -mj*cs[j])))
    for j in range(6, 10):
        col(j, lambda i: bw[i]*Yv[i], mp.mpf(0), ((iA + 5, -(cs[j] - cs[10])*bw[j]*Yv[j]),))
    rk, inc = elim(rows, n)
    return rk, inc, r8, len(rows), n

# ---- Part A (numerical self-tests)
Am = [[mp.sin(19*i + 7*j + 1) for j in range(19)] for i in range(34)]
z0 = [mp.cos(3*j + 2) for j in range(19)]
good = [row + [sum(x*y for x, y in zip(row, z0))] for row in Am]
bad = [list(r) for r in good]; bad[5][19] = bad[5][19] + 1
rg, ig = elim(good, 19); rb, ib = elim(bad, 19)
out("A3 elimination: consistent 34x19 system has rank 19, inconsistency ~ 0; a perturbed one is detected",
    rg == 19 and ig < mp.mpf('1e-25') and ib > mp.mpf('1e-6'))
ct = cand(mp.mpf('0.3'))
rk, inc, r8, nr, nn = lintest(ct, mp.mpf('0.3'), (0, 1))
print("    test point u = 0.3: moment residual", mp.nstr(ct['mom'], 5), " row-8 residual", mp.nstr(r8, 5),
      " system", nr, "x", nn, flush=True)
out("A4 at u = 0.3 the constructed weights give a rule exact to degree 8 (Lemma 90.2)", ct['mom'] < mp.mpf('1e-25'))
out("A5 row 8 with the explicit a_86, a_87 satisfies (E_1); the system is 34 x 19",
    r8 < mp.mpf('1e-25') and nr == 34 and nn == 19)

# ---- Part B
surv = und = tested = 0
F0p = sp.Poly(F0, u)
if F0p.is_zero:
    und = 1
    print("    F_0 vanishes identically: no scalar equation (inspect by hand)", flush=True)
else:
    print("    F_0: degree", F0p.degree(), " factors:", sp.factor(F0), flush=True)
    roots = []
    for f, _ in sp.factor_list(F0)[1]:
        fp = sp.Poly(f, u)
        if fp.degree() > 0: roots += fp.real_roots()
    for r in sorted(set(roots), key=lambda z: sp.N(z)):
        u0 = mp.mpf(str(sp.N(r, 60)))
        if abs(u0) < mp.mpf('1e-30'):
            print("    u = 0: excluded", flush=True); continue
        q1u = pv(pdl(fU(u0), 1), u0)
        if min(abs(2*u0 - 1), abs(Dn(2*u0)), abs(Dn(1 - 2*u0)), abs(q1u)) < mp.mpf('1e-25'):
            print("    u =", mp.nstr(u0, 20), ": excluded (2u = 1, D(2u) = 0, D(1-2u) = 0 or Q1(u) = 0)", flush=True)
            continue
        try: c = cand(u0)
        except Exception as ex:
            und += 1
            print("    u =", mp.nstr(u0, 20), ": DEGENERATE, evaluation failed (", repr(ex), ")", flush=True); continue
        if c['degen']:
            und += 1
            print("    u =", mp.nstr(u0, 20), ": DEGENERATE (Q1 root at 2u or 1, multiple root, or row 8 singular)", flush=True)
            continue
        info = [mp.nstr(mp.re(w), 12) for w in c['nd'][1:]]
        if not c['adm']:
            print("    u =", mp.nstr(u0, 20), " nodes c_6..c_10:", info, ": not admissible (complex or repeated node, or zero weight)", flush=True)
            continue
        tested += 1
        res = [lintest(c, u0, p) + (p,) for p in ((0, 1), (1, 0))]
        rk, inc, r8, nr, nn, p = min(res, key=lambda z: z[1])
        hit = inc < mp.mpf('1e-10'); surv += 1 if hit else 0
        print("    u =", mp.nstr(u0, 20), " nodes c_6..c_10:", info, " Y_5 =", mp.nstr(c['Y5'], 12),
              " moment residual:", mp.nstr(c['mom'], 3), " node 0 among stages 8-10:", bool(c['zero'] < mp.mpf('1e-15')),
              " best order of 9,10:", p, " rank:", rk, " inconsistency:", mp.nstr(inc, 6),
              " SURVIVES" if hit else " dead", flush=True)
if surv == 0 and und == 0:
    print("RESULT: (Z12-k0-7) EMPTY (including |G| = 2): admissible roots of F_0 tested:", tested,
          "; none passes the 34 x 19 test [F_0 and its real roots exact; scalars and test at 40 digits]", flush=True)
else:
    print("RESULT: (Z12-k0-7) NOT decided: survivors", surv, "; degenerate or undecided roots", und,
          "[F_0 and its real roots exact; scalars and test at 40 digits]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 91, 2026-12-16 10:56, 16 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH to CP. This session treats the two non-regular pieces of leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}.

- **R [CHECKED].** Session 90 stands: 90.1, Steps 0 to 2 of 90A and the identity (W_a) of 90.2 were re-derived. Steps 3 and 4 of 90A and the count of 90.3 were read, not re-derived.
- **Theorem 91A [PROOF]: (Z12-R1) (c_6 = 2u) is empty.**
  - Rows 4, 5, 6 lie on one affine line, which gives a dead row ρ_0 on {4, 5, 6} with ρ_0 ∈ N_5 ∖ N_6 (Lemma 91.1; this re-proves 78.1 and 78.2).
  - dim N_5 ≤ 2 (Lemma 91.2, proved here without 31A, 42B or 49A).
  - So N_5 = span(μ, ρ_0), which forces μ onto the nodes u and 2u. But the first stage f off {0, u, 2u} is weighted and has q_f ≠ 0.
- **Lemma 91.3 (double twin) [PROOF, given 13A and q_12 = 0 from 49A].** If some row of 𝒩 is nonzero at stage 1 and two stages i < j of {3, 6, …, 11} share a node ρ ≠ 0, then q_i ≠ q_j. The second twin functional q_j e_i − q_i e_j gives a second equation, so Û_a(ρ) = 0 and Û_ρ(a) = 0, where a = 2u and Û_s = K_4(·, s) − 79380·D(1 − s)·D.
- **Proposition 91B [PROOF of the reduction; decision NEEDS COMPUTATION].** (Z12-R2) (c_6 = c_7 = y, a_76 ≠ 0) is reduced to Script CQ.
  - If D(1 − 2u) ≠ 0 or D(1 − y) ≠ 0: three polynomial equations (S1), (Sd), (S2) in (u, y). (S2) is 38C's equation, re-derived.
  - Otherwise 1 − 2u and 1 − y are two different roots of D and (S2) must hold: twelve pairs.
- **Proposition 91C [PROOF; decision NEEDS COMPUTATION].** In (Z12-Reg), a stage j ≥ 8 at the node u of stage 3 needs two polynomial equations in u alone. This is (Z12-7) with ρ = u; CQ decides it by an exact gcd. For ρ = c_6 or c_7 the pair (u, ρ) satisfies (S1), (Sd); CQ lists the real pairs.
- **Remark 91.4 [PROOF].** The two twins together give no third equation: the cofactors of Û_a and Û_ρ are both orthogonal to P_2 for the weight t(t − 1)(t − a)(t − ρ).
- **[CONJECTURE]** CQ finds no survivor. The only evidence is the count (three equations in two unknowns, two in one).

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: case (b); case (a) with μ on two nodes, κ = 0, (Xaκ4); (Xaκ7) with b_1 = 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}, (Z12-Reg), κ ≠ 0: (Z12-σ) | reduced to scripts (CM, CN pending; finite σ grid-limited) | 87A, 88A, 89.1 |
| same: (Z12-7) with ρ = u | **two equations in u; CQ pending (exact)** | 91.3, 91C |
| same: (Z12-7) with ρ = c_6, c_7; (Z12-d) | open: framed | 87A, 91C |
| Z = {1,2}, (Z12-Reg), κ = 0 | reduced to scripts (CO, CP pending) | 89.2, 89B, 90.1–90.3 |
| Z = {1,2}, (Z12-R1) | **empty: proof** | 91.1, 91.2, 91A |
| Z = {1,2}, (Z12-R2) | **three equations in (u, y), or twelve pairs; CQ pending** | 91.3, 91B; 80.1 |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me:
- the (α3) data: D_3 = span(e_2, q), D_4 = span(e_2, q, cq), c_4 = c_5 = 2c_3, q_4 ≠ q_5 (24A, 27A);
- 86B: the three pieces, and D(1 − 2u) ≠ 0 in (Z12-Reg);
- 13A (dim 𝒩 = 3) and q_12 = 0 (49A), used in 91.3 only;
- 80.1/85.1: (E_1), ν = 2u⁴/(15D(2u)) and D(2u) ≠ 0, used for (S2) only;
- Fang's Lemma 6; 58.1.

Theorem 91A uses only the first item, Lemma 6 and 58.1.

**Agenda.**
- R: settled through session 90.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in sessions 99 and 100, or earlier if the meter runs short.

**Plan** (about 10 sessions left).
- 92: (Z12-d) and (Z12-7) with ρ = c_6, c_7. This needs 87.1's rational lock, whose statement I cannot see, so re-prove it first.
- 93: Z′ = T = {2, t}.
- 94: |Z′| = 4, 5, 6.
- 95–96: M = 1 with m = 1.
- 97: L-L2, L-K, L-M1m3.
- 98: F and H.
- 99–100: G.

**Where session 92 should start.**
1. Referee 91.1 to 91A. Check hardest: the use of f in 91.2, and α ≠ 0 in 91A.
2. Referee 91.3, especially the uniqueness of the twin decomposition and the step "ρ′ is proportional to μ on {4, 5}".
3. (Z12-7), ρ = c_6: from 91.4, v′/(t − a) ∝ v/(t − ρ). If v = v_2(t − ρ)(t − 1) (87A, not visible), then q ∝ c·R_a(c) on the simple stages with R_a = Û_a/((t − 1)(t − ρ)). Rows 3 and 7 then give P(u)·c_7·R_a(c_7) = P(c_7)·u·R_a(u), with c_7 the fifth root of Θ. That is a third equation in (u, ρ) [SKETCH].
4. Try the double twin in Z′ = T = {2, t} and in the M = 1 sub-leaves, wherever two node classes carry twin pairs.

```json
{"session": 91, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}: the two non-regular pieces. Session 90 refereed (90.1, 90A Steps 0-2, identity (W_a) re-derived; Steps 3-4 and 90.3 read): stands. New, hand proofs. Theorem 91A: (Z12-R1) (c_6 = 2u) is empty: rows 4,5,6 lie on one affine line, the dead row rho_0 on {4,5,6} lies in N_5 but not in N_6 (Lemma 91.1, re-proving 78.1/78.2), dim N_5 <= 2 (Lemma 91.2, proved from dim D_5 >= 5 and one polynomial defect, without 31A/42B/49A), so N_5 = span(mu, rho_0) and Delta_2 in N_6 forces mu = b*q onto nodes u and 2u, contradicting q_f != 0 at the first stage f off {0,u,2u}. Lemma 91.3 (double twin): if a row of N is alive at stage 1 and two stages of {3,6..11} share a node rho != 0, they have different q and the second twin functional gives Uhat_a(rho) = 0 and Uhat_rho(a) = 0 (a = 2u, Uhat_s = K_4(.,s) - 79380 D(1-s) D). Proposition 91B: (Z12-R2) (c_6 = c_7 = y, a_76 != 0) reduces to three polynomial equations in (u,y) (the two twin equations and 38C's equation, re-derived), or, if D(1-2u) = D(1-y) = 0, to 38C's equation at twelve pairs; Script CQ decides (exact gcd of resultants, real roots tested at 70 digits; outcome unknown). Proposition 91C: in (Z12-Reg) a stage sharing the node u of stage 3 needs two univariate equations ((Z12-7) with rho = u; CQ decides by exact gcd); for rho = c_6, c_7 CQ lists the real pairs (u,rho) (a list, not a decision). Remark 91.4: the two twins give no third equation (hidden proportionality of the cofactors). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2}: (Z12-sigma) pending CM, CN; kappa = 0 pending CO, CP; (Z12-R2) and (Z12-7) with rho = u pending CQ; (Z12-d), (Z12-7) with rho = c_6, c_7 open; Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 90", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2}: (Z12-R1) empty (91A); (Z12-R2) reduced to CQ; (Z12-sigma) reduced to CM, CN; kappa = 0 reduced to CO, CP; (Z12-7) with rho = u reduced to CQ; (Z12-d) and (Z12-7) with rho = c_6, c_7 open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 91.1-91C; then (Z12-d) and (Z12-7) with rho = c_6, c_7 (re-prove the lock 87.1 first)",
 "all_settled": false}
```

## 2. Check of the previous session

**90.1 [CHECKED].**
- Δ_2·q = Δ_2·(q∘q) = 0 on G = {g, g′} has determinant q_g q_g′(q_g′ − q_g).
- q_g = q_g′ is impossible: e_g − e_g′ would lie in 𝒩 and vanish at stage 1, so it would be (α + βc)∘μ. Stages 3 and 4 have μ ≠ 0 off node 0, so α = β = 0.
- q_g = 0 gives Δ_2 = d(e_g − e_1) and a_g = αμ + βΔ_2. The entry at g gives β = 0, Lemma 6 gives α ≠ 0, and the entry at g′ gives q_g′ = 0: contradiction.
- So q_g′ = 0. Then g′ = 10 fails on the node sum at 0, and g′ = 11 forces exactly seven μ-nodes.

**90A, Steps 0 to 2 [CHECKED].**
- (Q1) is the two twin equations weighted by q_4, q_5 and added.
- The residue count is right: degree ≤ 6 over degree 8.
- The complement of t(t − 1)(t − a)P_2 is one-dimensional, because (P_4*, P_5*) take the values (1, 1) at 1 and (1, −1) at 0.

**90.2(c) [CHECKED].**
- The twin gives q_5 = b_4(a − 1)v_1(q_4 − R_a) and −q_4 = b_5(a − 1)v_1(q_5 − R_a).
- The left side of (W_a) is then (q_4 − R_a)(q_5 − R_a)/((a − 1)(q_4 − R_a)(q_5 − R_a)) = 1/(a − 1).
- The six-point weight at a is W_6(a)/ω_6′(a) = 1/((a − 1)Q̂_1(a)), which agrees.

Steps 3, 4 and Proposition 90.3 were read only. No error found.

## 3. Work

### 3.0 Setting, and the row equations re-derived

**Setting.** D(1), c_12 = 1, b_1 = b_2 = 0, b_i ≠ 0 for i ≥ 3. τ = τ_2e_2, x = c_2, u = c_3, a = 2u = c_4 = c_5. q = Ae_2, Y = xq, μ = b∘q, q_4 ≠ q_5. D_3 = span(e_2, q), D_4 = span(e_2, q, cq). P = t² − t³/(2u), π = t(t − u)(t − a).

**[CHECKED] The constants, from stages 2, 3, 4.**
- Ac² − c³/3 = −(x³/3)e_2 + (x² − 2xu/3)q.
- Aq = (u − c)∘q.
- Ac³ − c⁴/4 = −(x⁴/4)e_2 + (x³ − xu² + xuc/2)∘q.
- Y_3 = u²/2, Y_4 = −2u², a_43 = 4u.

**Row equations.** For every row i ≥ 3, with sums over j ≥ 3:

- (1) Σ a_ij c_j = c_i²/2 − Y_i
- (2) Σ a_ij c_j² = c_i³/3 − (2u/3)Y_i
- (3) Σ a_ij Y_j = (u − c_i)Y_i
- (4) Σ a_ij c_j³ = c_i⁴/4 + (u c_i/2 − u²)Y_i

The combination (4) − 3u·(2) + 2u²·(1) is

**(E_0)** Σ a_ij π(c_j) = (u/2)(c_i − a)(Y_i − P(c_i)).

**The stage f.** Let f be the first stage ≥ 6 with c_f ∉ {0, u, a}.
- The node sums of b form a rule exact to degree 8, so at least five nodes have nonzero sums. Stage 12 supplies one of them, so f ≤ 11 exists.
- Row f of (E_0) has zero left side, so Y_f = P(c_f) ≠ 0.

### 3.1 Lemma 91.1: three rows at node 2u [PROOF]

Let c_6 = a.

**(a)** For i ∈ {4, 5, 6}, (1) and (2) give a_i3 = (4u/3)(1 − Y_i/u²) and a_i4 + a_i5 = (2u² + Y_i)/(6u). Then (4) holds, and (3) reduces to a_65(Y_5 − Y_4) = 0, so a_65 = 0. Hence a_i = a_4 + (Y_i − Y_4)w with one fixed row w.

**(b)** Y_4, Y_5, Y_6 are pairwise different, since equal values give equal rows (Lemma 6). So ρ_0 = (Y_5 − Y_6)e_4 + (Y_6 − Y_4)e_5 + (Y_4 − Y_5)e_6 has three nonzero entries, zero sum, and ρ_0A = 0.

**(c)** ρ_0 ∈ N_5. E_5 is spanned by products of factors A(w).
- On supp ρ_0 the factors c and A(c) = c²/2 are constant.
- A product of degree ≤ 5 has at most one further factor, because two factors A(w), A(w′) with deg w, deg w′ ≥ 1 and neither w nor w′ in E_1 need degree 6.
- So ρ_0·(product) is a constant times ρ_0·1 or ρ_0A·w, which is zero.

**(d)** ρ_0 ∉ N_6. On the line, A(Ac)_i = 4u³/3 − (u/3)Y_i. So ρ_0·(A(Ac)∘A(Ac)) = (u²/9)Σρ_0(i)Y_i² = −(u²/9)(Y_4 − Y_5)(Y_5 − Y_6)(Y_6 − Y_4) ≠ 0. ∎

### 3.2 Lemma 91.2: dim N_5 ≤ 2 [PROOF]

This holds whenever f exists, with or without c_6 = a.

- **dim D_5 ≥ 5.**
  - q is nonzero at stages 3, 4, f, on three distinct nodes. So e_2, q, cq, c²q are independent.
  - d_5 = Ac⁴ − c⁵/5 equals (x³ + 4u³/3)Y_i + 4u⁵/15 at i = 4, 5.
  - On {4, 5} the four vectors above are multiples of (Y_4, Y_5), and (1, 1) is not, so d_5 is a fifth independent defect.
- **At most one polynomial defect.** A defect p(c) with deg p ≤ 5 has p(0) = 0 and ∫pg = 0 for g ∈ P_3, so p ∝ tD.
- **dim P_5(c) = 6.** The twelve stages have at least six node values. Otherwise 0 and 1 would both be nodes of a five-node rule of degree 8, and ω = t(t − 1)r with ω ⊥ P_3 gives ∫t(1 − t)r² = 0.

So dim E_5 ≥ 5 + 6 − 1 = 10 and dim N_5 ≤ 2. ∎

### 3.3 Theorem 91A: (Z12-R1) is empty [PROOF]

Let c_6 = a.
- μ ∈ N_5, since q is a defect of degree 3. μ_3 ≠ 0 = ρ_0(3). With 91.1(c) and 91.2: **N_5 = span(μ, ρ_0)**.
- Δ_2 ∈ N_6 ⊂ N_5 and Δ_2 ≠ 0 (58.1), so Δ_2 = αμ + βρ_0. By 91.1(d), α ≠ 0.
- c∘Δ_2 ∈ N_5 and c∘ρ_0 = aρ_0, so c∘μ ∈ N_5: c∘μ = α′μ + β′ρ_0.
- Stage 3 gives α′ = u. Hence (c − u)∘μ = β′ρ_0 is supported on {4, 5, 6}.
- At stage f: (c_f − u)b_f q_f = 0. But c_f ≠ u, b_f ≠ 0 and q_f ≠ 0. Contradiction. ∎

Scope: the proof uses b_3 ≠ 0 and b_f ≠ 0, so it does not transfer as it stands to the sub-leaves with 3 or f in Z′.

### 3.4 Lemma 91.3: the double twin [PROOF, given 13A and q_12 = 0]

Assume μ is nonzero on three node values and some row of 𝒩 is nonzero at stage 1.

**(i) The frame.**
- 𝒩 = span(μ, cμ, ν) with ν(1) ≠ 0, so the rows of 𝒩 vanishing at stage 1 are span(μ, cμ).
- cΔ_2 and c²Δ_2 are such rows. Comparing them on three μ-nodes gives **c∘Δ_2 = κμ**.
- Δ_2(1) = 0 would give Δ_2 = (γ_0 + γ_1c)∘μ, and then γ_0 = γ_1 = κ = 0 and Δ_2 = 0. So Δ_2(1) ≠ 0 and 𝒩 = span(μ, cμ, Δ_2).
- At every stage with c ≠ 0, each row of 𝒩 is (a function of the node)·μ.

**(ii) Twins.** For a node s carrying two stages i < j off {1, 2, 12} with q_i ≠ q_j, the row Λ_s = q_j e_i − q_i e_j kills D_4. As in 81.1(e), Λ_s = (q_j − q_i)·b∘Û_s(c) + ρ_s + ε_s e_1 uniquely, with ρ_s ∈ 𝒩 and Û_s = K_4(t, s) − 126D(1 − s)·630D(t). Indeed ∫tÛ_s p = s·p(s) on P_3, and Û_s(1) = 0 because K_4(1, s) = 630D(1 − s). At stage 1, ρ_s(1) = −(q_j − q_i)·126D(1 − s).

**(iii) Different q.** Two stages i < j of {3, 6, …, 11} at one node ρ ≠ 0 have q_i ≠ q_j. Otherwise e_i − e_j lies in 𝒩 and vanishes at stage 1, so it is (α + βc)∘μ. Two μ-nodes other than ρ then give α = β = 0.

**(iv) Two equations.**
- Λ_a vanishes at i and j: (q_5 − q_4)Û_a(ρ) + w·q_k = 0 for k = i, j, with one constant w. So **Û_a(ρ) = 0**.
- Λ_ρ vanishes at stages 4 and 5, and q_4 ≠ q_5. So **Û_ρ(a) = 0**. ∎

By (ii), the hypothesis "a row alive at stage 1" holds as soon as D(1 − a) ≠ 0 or D(1 − ρ) ≠ 0.

In polynomial form, with y for ρ:
- (S1) K_4(y, a) = 79380·D(1 − a)·D(y);
- (Sd) D(1 − a)D(y) = D(1 − y)D(a).

Trivial factors, checked by the script: u divides (S1), because Û_0 ≡ 0; y − 1 divides (S1); y − a divides (Sd).

### 3.5 Proposition 91B: (Z12-R2) [PROOF of the reduction]

Let c_6 = c_7 = y ∉ {0, u, a} with a_76 ≠ 0.
- Row 6 of (E_0) gives Y_6 = P(y) ≠ 0. Row 7 gives a_76π(y) = (u/2)(y − a)ρ_7, so ρ_7 ≠ 0 and q_7 ≠ q_6. Hence μ sits on the three nodes u, a, y.
- **(S2), given (E_1) of 80.1.** Row 6 gives Θ(y) = 0. Row 7 gives a_76·yπ(y) = (y − a)λ(y)ρ_7, so λ(y) = uy/2. Inserting this, G_1(y) − y³(y − a)²/4 + νyD(y) = 0, that is

  **(S2) 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²)**,

  which is 38C's equation. It has the trivial root y = 2u.
- **Main case:** D(1 − a) ≠ 0 or D(1 − y) ≠ 0. Lemma 91.3 applies with ρ = y, so (S1), (Sd), (S2) hold: three equations, two unknowns. The branch y = 1 is included: there (S1) is void and (Sd), (S2) are two equations in u.
- **Double-Radau case:** D(1 − a) = D(1 − y) = 0. Then 1 − a and 1 − y are different roots of D and (S2) must hold: twelve pairs.

Script CQ decides both. ∎

### 3.6 Proposition 91C and Remark 91.4

**Proposition 91C [PROOF].** In (Z12-Reg), D(1 − a) ≠ 0 (86B) and μ sits on u, a, c_6, so 91.3 applies to every shared node ρ ≠ 0 among stages 3, 6, …, 11.
- If stage j ≥ 8 sits at node u: C_1(u) := (S1)/u at y = u and C_2(u) := (Sd)/(y − a) at y = u both vanish. A constant gcd excludes this configuration, which is (Z12-7) with ρ = u.
- If j sits at c_6 or c_7: (u, ρ) is a real solution of (S1), (Sd). ∎

**Remark 91.4 [PROOF].** Let R_a = Û_a/((t − 1)(t − ρ)) and R_ρ = Û_ρ/((t − 1)(t − a)), with ρ ≠ 1.
- Putting p = (t − a)g and p = (t − ρ)g in the reproducing identities: both are orthogonal to P_2 for the weight t(t − 1)(t − a)(t − ρ).
- So R_a ∝ R_ρ whenever that kernel is one-dimensional.
- Consequently the identity δ_aÛ_a·v_ρ ≡ δ_ρÛ_ρ·v_a, which holds when five simple stages remain (eight roots, degree ≤ 6), gives only v_ρ/(t − a) ∝ v_a/(t − ρ).

A third equation for (Z12-7) must come from the rows (STATE, start point 3).

## 4. Computations to run

**Script CQ (session 91): decides (Z12-R2) and (Z12-7) with ρ = u; lists the pairs (u, ρ) for (Z12-7).**

*Purpose.*
- Part A checks the identities used in 3.0 to 3.5 exactly: K_4(1, t) = 630D(1 − t); the reproducing property of Û_s; the trivial factors; the derivation of (S2); the affine line of 91.1 with A(Ac) and d_5; and (E_0).
- Part B forms the three resultants in y of (S1)/u, (Sd)/(y − a), (S2)/(y − a), takes their gcd in ℚ[u] exactly, and tests each real root at 70 digits. It also takes the exact gcd for the double-Radau case and evaluates (S2) at the twelve pairs.
- Part C takes gcd(C_1, C_2) exactly and lists the real solutions of (S1), (Sd).

*Confirms.* B1, B2 and C1 print PASS:
- B1: no admissible real common solution. This is exact if the gcd has no real root, otherwise decided at 70 digits.
- B2: the gcd with D(1 − 2u) is constant.
- C1: gcd(C_1, C_2) has no real root u ≠ 0.

*Refutes.* A SURVIVES line is a candidate pair (u, y) for (Z12-R2). FAIL at C1 lists values of u at which a stage may share the node of stage 3. A resultant that vanishes identically leaves the case undecided.

*Expected time.* Under two minutes.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, y, t, x, Y, s = sp.symbols('u y t x Y s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return K4(z, n) - 79380*D(1 - n)*D(z)       # twin quartic of node n, evaluated at z
a = 2*u
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
z0 = lambda e: sp.cancel(e) == 0

# ---- Part A: identities
out("A1 K4(1,t) = 630 D(1-t) and K4(0,t) = 630 D(t)",
    sp.expand(K4(1, t) - 630*D(1 - t)) == 0 and sp.expand(K4(0, t) - 630*D(t)) == 0)
out("A2 Uh_s(1) = 0 and int t^(k+1) Uh_s = s^(k+1) for k = 0..3",
    sp.expand(Uh(1, s)) == 0 and all(sp.expand(I01(t**(k + 1)*Uh(t, s)) - s**(k + 1)) == 0 for k in range(4)))
S1 = sp.expand(Uh(y, a)); S3 = sp.expand(Uh(a, y))
S2 = sp.expand(8*u**4*D(y) - D(a)*y**2*(3*y**2 - 15*u*y + 20*u**2))
out("A3 trivial factors: u | S1, (y-1) | S1, (y-2u) | S2, (y-2u) | S3-S1",
    sp.expand(S1.subs(u, 0)) == 0 and sp.expand(S1.subs(y, 1)) == 0
    and sp.expand(S2.subs(y, a)) == 0 and sp.expand((S3 - S1).subs(y, a)) == 0)
P_ = y**2 - y**3/(2*u); G1 = y**5/5 - 3*u*y**4/4 + 2*u**2*y**3/3; nu = 2*u**4/(15*D(a))
out("A4 Theta(y) with lambda(y) = u*y/2 equals y*S2/(60 D(2u))  (38C's equation)",
    z0(60*D(a)*(G1 + (y - a)*(u*y/2)*P_ + nu*y*D(y)) - y*S2))
a2 = Y/x; a3 = R(4, 3)*u*(1 - Y/u**2); a4 = (2*u**2 + Y)/(6*u)
out("A5 a row at node 2u on stages 2,3,4 satisfies (1),(2),(3),(4) for every Y (affine line of 91.1)",
    z0(a2*x + a3*u + a4*a - a**2/2) and z0(a2*x**2 + a3*u**2 + a4*a**2 - a**3/3 - (x**2 - 2*x*u/3)*a2)
    and z0(a3*u**2/(2*x) + a4*(-2*u**2/x) + u*Y/x)
    and z0(a2*x**3 + a3*u**3 + a4*a**3 - a**4/4 - (x**3 - x*u**2 + x*u*a/2)*a2))
Y4, Y5, Y6 = sp.symbols('Y4 Y5 Y6')
out("A6 on the line: A(Ac) = 4u^3/3 - u*Y/3; d_5 = (x^3 + 4u^3/3)*Y + 4u^5/15; sum rho_0*Y^2 = -(Y4-Y5)(Y5-Y6)(Y6-Y4)",
    z0(a3*u**2/2 + a4*a**2/2 - (4*u**3/3 - u*Y/3))
    and z0(a2*x**4 + a3*u**4 + a4*a**4 - a**5/5 - ((x**3 + 4*u**3/3)*Y + 4*u**5/15))
    and sp.expand(Y4**2*(Y5 - Y6) + Y5**2*(Y6 - Y4) + Y6**2*(Y4 - Y5) + (Y4 - Y5)*(Y5 - Y6)*(Y6 - Y4)) == 0)
out("A7 (E_0): (4) - 3u*(2) + 2u^2*(1) has right side (u/2)(t-2u)(Y - P(t))",
    z0(t**4/4 + (u*t/2 - u**2)*Y - 3*u*(t**3/3 - 2*u*Y/3) + 2*u**2*(t**2/2 - Y)
       - (u/2)*(t - a)*(Y - t**2 + t**3/(2*u))))

# ---- Part B: (Z12-R2)
S1r = sp.cancel(S1/u); Sd = sp.cancel((S3 - S1)/(79380*(y - a))); S2r = sp.cancel(S2/(y - a))
def ZZ(e, *g): return sp.Poly(sp.expand(e), *g).clear_denoms(convert=True)[1]
P1, Pd, P2 = ZZ(S1r, y, u), ZZ(Sd, y, u), ZZ(S2r, y, u)
def res(A_, B_): return sp.Poly(sp.resultant(A_.as_expr(), B_.as_expr(), y), u)
g1, g2, g3 = res(P1, Pd), res(P1, P2), res(Pd, P2)
print("    degrees in u of Res(S1,Sd), Res(S1,S2), Res(Sd,S2):", g1.degree(), g2.degree(), g3.degree(), flush=True)
def ycoef(P): return [sp.Poly(c, u) for c in sp.Poly(P.as_expr(), y).all_coeffs()]
C1c, Cdc, C2c = ycoef(P1), ycoef(Pd), ycoef(P2)
def at(cl, u0): return [sum((mp.mpf(int(k))*u0**int(m[0]) for m, k in c.terms()), mp.mpf(0)) for c in cl]
def resid(c, y0):
    n = len(c) - 1
    tm = [v*y0**(n - i) for i, v in enumerate(c)]
    sc = sum(abs(v) for v in tm)
    return abs(sum(tm))/sc if sc > 0 else mp.mpf(0)
def realy(c):
    m = max(abs(v) for v in c)
    if m == 0: return None
    while len(c) > 1 and abs(c[0]) < m*mp.mpf(10)**(-50): c = c[1:]
    if len(c) < 2: return []
    rts = mp.polyroots(c, maxsteps=2000, extraprec=800)
    return [mp.re(r) for r in rts if abs(mp.im(r)) < mp.mpf(10)**(-25)*(1 + abs(r))]
def realroots(g):
    rs = []
    if g.is_zero or g.degree() < 1: return rs
    for f, _ in sp.factor_list(g.as_expr())[1]:
        fp = sp.Poly(f, u)
        if fp.degree() > 0: rs += [mp.mpf(str(sp.N(r, 80))) for r in fp.real_roots()]
    return sorted(set(rs))
tiny = mp.mpf(10)**(-18)
def pairs(u0):                       # real y with S1r = Sd = 0 at u0, and the normalised |S2r| there
    ys = realy(at(C1c, u0))
    if ys is None: ys = realy(at(Cdc, u0)) or []
    return [(y0, resid(at(C2c, u0), y0)) for y0 in ys
            if resid(at(Cdc, u0), y0) < tiny and resid(at(C1c, u0), y0) < tiny]
surv = und = 0
if g1.is_zero or g2.is_zero or g3.is_zero:
    und = 1
    print("    a resultant vanishes identically: common component, inspect by hand", flush=True)
else:
    Gc = sp.gcd(sp.gcd(g1, g2), g3)
    print("    gcd of the three resultants:", sp.factor(Gc.as_expr()), flush=True)
    for u0 in realroots(Gc):
        if abs(u0) < tiny or abs(Dn(2*u0)) < tiny:
            print("    u =", mp.nstr(u0, 20), ": excluded (u = 0 or D(2u) = 0)", flush=True); continue
        for y0, r2 in pairs(u0):
            adm = min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0)) > tiny
            hit = adm and r2 < tiny; surv += 1 if hit else 0
            print("    u =", mp.nstr(u0, 20), " y =", mp.nstr(y0, 20), " |S2| normalised:", mp.nstr(r2, 5),
                  " SURVIVES" if hit else (" dead" if adm else " not admissible"), flush=True)
out("B1 (Z12-R2), main case: S1 = Sd = S2 = 0 has no admissible real solution", surv == 0 and und == 0)
Rdd = res(ZZ(D(1 - y), y, u), P2); gdd = sp.gcd(Rdd, ZZ(D(1 - a), u))
xi = [mp.re(r) for r in mp.polyroots([mp.mpf(1), -mp.mpf(20)/9, mp.mpf(5)/3, -mp.mpf(10)/21, mp.mpf(5)/126],
                                     maxsteps=500, extraprec=300)]
mn = min(resid(at(C2c, (1 - p)/2), 1 - q) for i, p in enumerate(xi) for j, q in enumerate(xi) if i != j)
print("    double-Radau case: degree of gcd(Res_y(D(1-y), S2/(y-2u)), D(1-2u)) =", gdd.degree(),
      "; smallest normalised |S2| over the 12 pairs:", mp.nstr(mn, 5), flush=True)
out("B2 (Z12-R2), case D(1-2u) = D(1-y) = 0: 38C's equation fails at every pair", gdd.degree() == 0 and mn > tiny)

# ---- Part C: a shared node in (Z12-Reg)
gC = sp.gcd(ZZ(S1r.subs(y, u), u), ZZ(Sd.subs(y, u), u))
badC = [r for r in realroots(gC) if abs(r) > tiny]
print("    gcd(C_1, C_2):", sp.factor(gC.as_expr()), " real nonzero roots:", [mp.nstr(r, 15) for r in badC], flush=True)
out("C1 (Z12-7) with rho = u: C_1(u) = C_2(u) = 0 has no real root u != 0", len(badC) == 0)
cnt = 0
for u0 in realroots(g1):
    if abs(u0) < tiny: continue
    for y0, r2 in pairs(u0):
        if min(abs(y0), abs(y0 - 2*u0)) < tiny: continue
        cnt += 1
        print("    LIST (u, rho) with S1 = Sd = 0: u =", mp.nstr(u0, 18), " rho =", mp.nstr(y0, 18),
              " D(1-2u) =", mp.nstr(Dn(1 - 2*u0), 5), " D(2u) =", mp.nstr(Dn(2*u0), 5),
              " |S2| normalised:", mp.nstr(r2, 5), flush=True)
print("    real pairs listed:", cnt, " (for (Z12-7) with rho = c_6 or c_7: a list, not a decision)", flush=True)

if surv == 0 and und == 0 and gdd.degree() == 0 and mn > tiny:
    print("RESULT: (Z12-R2) EMPTY [resultants, gcds and root isolation exact; common roots tested at 70 digits]", flush=True)
else:
    print("RESULT: (Z12-R2) NOT decided: survivors", surv, "; undecided", und, "; double-Radau gcd degree", gdd.degree(), flush=True)
print("RESULT: (Z12-7) with rho = u", "EMPTY [exact gcd]" if len(badC) == 0 else "NOT decided: see the roots above", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 92, 2026-12-16 11:09, 13 min -->

## 1. STATE

**Headline.** Nothing was run; I was given no output of Scripts CH to CQ. This session treats leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}, piece (Z12-Reg) with κ ≠ 0, in the case where the stages 1, 3, …, 11 have at most eight node values.

- **R [CHECKED].** Session 91 stands: 3.0, 91.1, 91.2, 91A and 91.3 were re-derived line by line. The six-node remark in 91.2 is not needed.
- **Lemma 92.1 [CHECKED, given D(2u) ≠ 0 from 80.1].** The level-5 row equation is re-derived from rows 3, 4, 5 with all constants. Θ vanishes at 0, u, 2u identically, and c_6, c_7 are the two further roots.
- **Lemma 92.2 (node-sum locks) [PROOF].** Let N be the number of node values of stages 1, 3, …, 11.
  - N ≤ 7 is impossible.
  - N = 8: Δ_2 has node sums L/Π′ with L a nonzero constant, and q = c·Γ_1(c) with Γ_1 a quadratic at every stage alone at its node.
  - N = 9: δ_a·L·Û_a ≡ −κ·v_a·Γ_3 with deg L ≤ 1 and deg Γ_3 ≤ 3. This is 87.1 again, by a shorter route.
- **Theorem 92A [PROOF].** For N = 8 the only configuration is (Z12-7): a pair {i, j} at a node ρ ∉ {0, 2u, 1} with i ∈ {3, 6, 7} and j ≥ 8. There 2u ≠ 1, v_a = v_2(t − ρ)(t − 1) and Γ_1 ∝ R_a = Û_a/((t − 1)(t − ρ)).
  - Impossible: a third stage at 2u; a pair inside {8, …, 11}; a stage of 3..11 at node 0; ρ = 1; 2u = 1; a root of Γ_1 at 1.
  - The tools are two sign devices: ∫t²(t − a)²v_a² > 0 and ∫t(1 − t)(…)² > 0.
  - This re-proves the n = 7 part of 87A, which session 88 had only read.
- **Proposition 92B [PROOF of the reduction; decision NEEDS COMPUTATION].** (Z12-7) with ρ = c_6 or c_7 needs four polynomial conditions on (u, ρ): (S1), (Sd) of 91.3, the row equation (S3), and the proportionality (S4) R_a ∝ R_ρ. Script CR decides (outcome unknown).
- **[CONJECTURE]** CR finds no survivor. The only evidence is the count.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}, (Z12-Reg), κ ≠ 0, N ≤ 7 | **empty: proof** | 92.2 |
| same, N = 8: all but (Z12-7) | **empty: proof** | 92A |
| same, (Z12-7), ρ = u | two equations in u; CQ pending (exact) | 91C |
| same, (Z12-7), ρ = c_6, c_7 | **four conditions on (u, ρ); CR pending** | 92A, 92B |
| same, N = 9: (Z12-σ) | reduced to scripts (CM, CN pending; finite σ grid-limited) | 87A, 88A, 89.1 |
| same, N = 9: (Z12-d) | open: framed | 87A, 92.2(c) |
| Z = {1,2}, (Z12-Reg), κ = 0 | reduced to scripts (CO, CP pending) | 89.2, 89B, 90.1–90.3 |
| Z = {1,2}, (Z12-R1) | empty: proof | 91A |
| Z = {1,2}, (Z12-R2) | three equations in (u, y), or twelve pairs; CQ pending | 91B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me:
- the (α3) data (24A, 27A);
- 86B: the definition of (Z12-Reg), with D(1 − 2u) ≠ 0 and rows 6, 7 regular;
- 13A and q_12 = 0 (49A), through 91.3;
- 80.1: D(2u) ≠ 0, which only (S3) needs. I tried to re-derive it and could not.

Everything else in 92.1 to 92B is proved here.

**Agenda.**
- R: settled through session 91.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in sessions 99 and 100, or earlier if the meter runs short.

**Plan** (about 9 sessions left).
- 93: N = 9 by 92.2(c): frame (Z12-d), and replace CN's grid for finite σ by an exact elimination.
- 94: Z′ = T = {2, t}.
- 95: |Z′| = 4, 5, 6.
- 96–97: M = 1 with m = 1.
- 98: counts for L-L2, L-K, L-M1m3; notes on F and H.
- 99–100: G.

**Where session 93 should start.**
1. Referee 92.2 and 92A. Check hardest: the root counts of Ψ, the degrees in the three sign arguments, and N ≤ 7.
2. N = 9. From 92.2(c): L(c)·q = c·Γ_3(c) and b·Γ_3(c) = L(c)²/(κΠ′(c)) at alone stages, and L(t)·t(2u − t)/(2u) − x·Γ_3(t) vanishes at u, c_6, c_7.
   - (Z12-σ): v_a = v_2(t − 1)(t − σ), L = l(t − σ), Γ_3 ∝ Û_a/(t − 1).
   - (Z12-d): Û_a(σ) = 0, v_a = v_2(t − σ)², Γ_3 = (t − 1)Γ_2 with Γ_2 ∝ Û_a/((t − 1)(t − σ)). Then q ∝ c(c − 1)Γ_2(c)/(c − σ), and Γ_2 is orthogonal to P_2 for the weight t(t − 1)(t − a)(t − σ). Rows 3, 6, 7 and Θ give one further equation in (u, σ) [SKETCH: a square scalar system; a third equation must come from row 8 or from the two remaining quadrature conditions].
3. Try the cubic lock and the sign devices in Z′ = T = {2, t}.

```json
{"session": 92, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-Reg) with kappa != 0, case of at most eight node values on stages 1,3..11. Session 91 refereed: 3.0, 91.1, 91.2, 91A, 91.3 re-derived, stand (the six-node remark in 91.2 is redundant). New, hand proofs. Lemma 92.1: the level-5 row equation re-derived from rows 3-5 with constants nu = 2u^4/(15 D(2u)), lambda(u) = 7u^2/30 + 2 nu D(u)/u^2; Theta vanishes at 0, u, 2u identically (D(2u) != 0 cited from 80.1, not re-derived). Lemma 92.2 (node-sum locks): N = number of node values of stages 1,3..11; N <= 7 impossible; N = 8: Delta_2 node sums L/Pi' with L a nonzero constant and q = c Gamma_1(c), Gamma_1 quadratic, on stages alone at their node; N = 9: delta_a L Uhat_a = -kappa v_a Gamma_3 (87.1 re-proved by a shorter route). Theorem 92A: for N = 8 only (Z12-7) survives (a pair {i,j} at a node rho not in {0, 2u, 1}, i in {3,6,7}, j >= 8), with 2u != 1, v_a = v_2 (t-rho)(t-1), Gamma_1 proportional to R_a = Uhat_a/((t-1)(t-rho)); a third stage at 2u, a pair inside 8..11, a stage at node 0, rho = 1, 2u = 1 and Gamma_1(1) = 0 are all impossible by two sign devices; this re-proves the n = 7 part of 87A, which had only been read. Proposition 92B: (Z12-7) with rho = c_6 or c_7 needs four polynomial conditions on (u, rho): (S1), (Sd) of 91.3, the row equation (S3) u^2 R_a(r) = r(2u-r) R_a(u) with r the fifth root of Theta (rational in u, rho), and (S4) R_a proportional to R_rho; Script CR decides (resultant and root isolation exact, tests at 70 digits; outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2}: (Z12-sigma) pending CM, CN; kappa = 0 pending CO, CP; (Z12-R2) and (Z12-7) with rho = u pending CQ; (Z12-7) with rho = c_6, c_7 pending CR; (Z12-d) open, framed by 92.2(c); Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 91", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2}: (Z12-R1) empty; (Z12-Reg) kappa != 0 with at most eight node values empty except (Z12-7), which is reduced to CQ (rho = u) and CR (rho = c_6, c_7); (Z12-R2) reduced to CQ; (Z12-sigma) reduced to CM, CN; kappa = 0 reduced to CO, CP; (Z12-d) open; open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 92.2, 92A; then N = 9: (Z12-d) and an exact elimination for finite-sigma (Z12-sigma), from 92.2(c)",
 "all_settled": false}
```

## 2. Check of the previous session

**3.0 [CHECKED].** The four defect identities hold at stages 3 and 4 with Y_3 = u²/2, Y_4 = −2u², a_43 = 4u. (E_0) is (4) − 3u·(2) + 2u²·(1): the right side is c²(c − 2u)²/4 + (u/2)(c − 2u)Y.

**91.1 [CHECKED].**
- (a) With p = a_i3 and s = a_i4 + a_i5: p + 2s = 2u − Y_i/u and p + 4s = 8u/3 − 2Y_i/(3u), which give the stated values. (3) reduces to a_i5(Y_5 − Y_4) = 0.
- (c) A factor A(w) with w ∉ E_1 has degree ≥ 3, so a product of degree ≤ 5 contains at most one. The other factors, c and A(c) = c²/2 off stage 2, are constant on {4, 5, 6}.
- (d) A(Ac)_i = c_i³/6 − (u/3)Y_i for i ≥ 3. The cross terms vanish because Σρ_0 = Σρ_0Y = 0.

**91.2 [CHECKED], with a simplification.**
- d_5 = (x³ + 4u³/3)Y_i + 4u⁵/15 on stages 4, 5.
- π_5 = dim{p ∈ P_5 : p(c) ∈ D_5}. This already counts polynomials whose vector is zero, and every such p satisfies p(0) = 0 and p ⊥ P_3. So π_5 ≤ 1 and dim E_5 = dim D_5 + 6 − π_5 ≥ 10. The remark "dim P_5(c) = 6" is not needed.
- The flagged point holds: f exists, q_f ≠ 0, and b_f ≠ 0 because Z = {1, 2}.

**91A [CHECKED].** α ≠ 0 because ρ_0 ∉ N_6. In (Z12-R1), f ≥ 7 lies outside supp ρ_0.

**91.3 [CHECKED].**
- Uniqueness of the decomposition: Ann(D_4) = b∘P_4(c) ⊕ 𝒩 ⊕ ℝe_1 has dimension 5 + 3 + 1 = 9.
- Pairing with 1 gives ε_s = (q_j − q_i)·126D(1 − s), since ∫Û_s = 1 − 126D(1 − s). With b_1 = 0 this is the stated ρ_s(1).
- (iv): on stages with c ≠ 0 every row of 𝒩 is a node function times μ, so ρ_a(k) = w·b_k·q_k.

No error found.

## 3. Work

### 3.0 Setting

(Z12-Reg) with κ ≠ 0, as in session 91's 3.0, with:
- c∘Δ_2 = κμ, Δ_2(1) ≠ 0, 𝒩 = P_2(c)∘Δ_2;
- D(1 − a) ≠ 0 with a = 2u; D(2u) ≠ 0 (80.1);
- rows 6, 7 regular: Y_k = P(c_k) for k = 3, 6, 7, and a_76 = 0.

The nodes u, c_6, c_7 are distinct and outside {0, 2u}. A regular stage 7 at 0, u or c_6 has the row of stage 1, 3 or 6 by (1) to (4), against Lemma 6.

**Twin.** Λ_a = q_5e_4 − q_4e_5 = δ_a·b∘Û_a(c) + v_a(c)∘Δ_2 + εe_1 with δ_a = q_5 − q_4 ≠ 0 and deg v_a ≤ 2 (91.3). At a stage k ∈ {3, 6, …, 11} with c_k ≠ 0, multiplying by c_k/b_k:

**(T_k)** δ_a·c_k·Û_a(c_k) + κ·v_a(c_k)·q_k = 0.

Stage 1 gives v_a(0)Δ_2(1) = −δ_a·126D(1 − a) ≠ 0. Also ∫tÛ_a p = a·p(a) for p ∈ P_3, so Û_a ≢ 0.

Call a stage of {3, 6, …, 11} *alone* if no other stage of 3..11 has its node. N is the number of node values of stages 1, 3, …, 11, and Π is their node polynomial.

### 3.1 Lemma 92.1: the level-5 row equation [CHECKED, given D(2u) ≠ 0]

- N_5 ⊇ span(Δ_2, cΔ_2), so dim E_5 ≤ 10. With 91.2: dim D_5 = 5 and π_5 = 1. Hence D_5 = span(e_2, qP_2(c), d_5) and cD(c) ∈ D_5.
- Write cD(c) = α_0e_2 + β(c)∘q + γd_5. Stages 4, 5 give γ·4u⁵/15 = 2uD(2u), so γ = 1/ν with ν = 2u⁴/(15D(2u)).
- For rows i ≥ 3, with sums over j ≥ 3:

  (6) Σ a_ij c_j⁴ = c_i⁵/5 + ν·c_iD(c_i) + η(c_i)Y_i, with η a quadratic.

  Stages 4, 5 give η(2u) = 4u³/3. Stage 3 gives η(u) = −2u³/5 − 2νD(u)/u.
- (6) − 3u·(4) + 2u²·(2), with η − 3u²t/2 + 5u³/3 = (t − 2u)λ(t):

  **(E_1′)** Σ a_ij·c_jπ(c_j) = G_1(c_i) + ν·c_iD(c_i) + (c_i − 2u)λ(c_i)Y_i.

  Here G_1 = t⁵/5 − 3ut⁴/4 + 2u²t³/3 and λ(t) = λ(u) + λ_1(t − u), with λ(u) = 7u²/30 + 2νD(u)/u² and λ_1 free.
- Θ = G_1 + νtD + (t − 2u)λP vanishes at 0, at u (7u⁵/60 − 7u⁵/60) and at 2u (−4u⁵/15 + 4u⁵/15).
- Rows 6 and 7 have zero left sides (a_76 = 0), so Θ(c_6) = Θ(c_7) = 0. Θ′(0) = νD(0) ≠ 0, so Θ = θ·t(t − u)(t − 2u)(t − c_6)(t − c_7) with θ ≠ 0.

These are 81.1(c)'s statements with the constants of 85.1.

### 3.2 Lemma 92.2: node-sum locks [PROOF]

Δ_2 lives on stages 1, 3, …, 11: Δ_2(2) = b·(cq) = 0 and Δ_2(12) = 0. It kills c^m for m ≤ 6 and c^m∘q for m ≤ 3 (Lemma 8).

**(a) N ≤ 7 is impossible.** Then every node sum of Δ_2 vanishes.
- If one of the stages 3, 6, 7 is alone, its Δ_2 is 0, so its q is 0. But Y = P(c) ≠ 0 there.
- Otherwise each of u, c_6, c_7 is shared. By 91.3(iii) and (T_k) at two stages with different q, v_a vanishes at all three, so v_a ≡ 0. That contradicts v_a(0)Δ_2(1) ≠ 0.

**(b) N = 8.**
- The node sums are L/Π′(y) with L a constant, and L ≠ 0 as in (a).
- No stage of 3..11 sits at node 0. For N = 8 the stages 3..11 have at least seven node values, so there is at most one coincidence besides {4, 5}. So either N = 8 forces none at node 0 directly, or the stages 3, 6, 7 are all alone and Step 2 of 3.3 applies verbatim (Γ(0) = 0 because q = 0 at node 0; Ψ has seven roots).
- Let F(y) = (Π′(y)/L)·Σ_{k at y} Δ_2(k)q_k. The four conditions Δ_2·(c^m q) = 0 say F = Γ(y) on the eight nodes with deg Γ ≤ 3.
- Γ(0) = 0, so Γ = tΓ_1. At an alone stage q_k = c_kΓ_1(c_k); this also holds at node 1, since Δ_2(12) = 0.
- From Δ_2(k) = κb_kq_k/c_k, at every alone stage:

  **(W)** b_k·Γ_1(c_k) = C/Π′(c_k), with C = L/κ ≠ 0.
- Ψ := δ_a·tÛ_a + κ·v_a·Γ has degree ≤ 5 and vanishes at 0 and at every alone node, by (T_k).

**(c) N = 9.** All seven stages 3, 6, …, 11 are alone and off node 0.
- The node sums are L(y)/Π′(y) with deg L ≤ 1 and L ≢ 0.
- L(c_k)q_k = Γ_4(c_k) with deg Γ_4 ≤ 4 and Γ_4(0) = 0.
- (T_k) times L(c_k) says that δ_a·tÛ_aL + κ·v_aΓ_4 vanishes at the seven alone nodes and at 0. At a root of L on a node, Δ_2(k) = 0 forces q_k = 0 and Û_a(c_k) = 0. Its degree is ≤ 6, so with Γ_4 = tΓ_3:

  **δ_a·L·Û_a ≡ −κ·v_a·Γ_3.** ∎

### 3.3 Theorem 92A: N = 8 leaves only (Z12-7) [PROOF]

Let N = 8. The stages 3..11 have seven node values, none equal to 0. So besides {4, 5} there is exactly one coincidence: (i) a stage k ≥ 8 at 2u, or (ii) a pair {i, j} at a node ρ ∉ {0, 2u}.

**Step 1: Ψ ≡ 0.**
- In (i) there are six alone stages, so Ψ has seven roots.
- In (ii), (T_i) and (T_j) with q_i ≠ q_j (91.3(iii)) give Û_a(ρ) = v_a(ρ) = 0. So Ψ vanishes at 0, ρ and five alone nodes.
- Hence δ_aÛ_a = −κ·v_a·Γ_1, with v_a ≠ 0 and Γ_1 ≠ 0.

**Step 2: one of 3, 6, 7 is in the pair.**
- Otherwise xΓ − P is a cubic vanishing at 0, u, c_6, c_7, so Γ_1 = t(2u − t)/(2ux) and Û_a = k·t(t − a)·v_a.
- Put p = (t − a)v_a ∈ P_3 in ∫tÛ_a p = a·p(a): k∫t²(t − a)²v_a² = 0, so Û_a ≡ 0. Contradiction.
- So (i) is impossible, and in (ii) i ∈ {3, 6, 7} and j ≥ 8.

**Step 3: the quadrature identity.** For h ∈ P_6, by (W) and Σ_{nodes of Π} h/Π′ = 0:

**(∗)** ∫Γ_1h = c_0h(0) + c_ah(a) + c_ρh(ρ) + c_1h(1).

**Step 4: ρ ≠ 1 and 2u ≠ 1.**
- If ρ = 1, put h = t(t − 1)(t − a)²Γ_1 (degree ≤ 6): ∫t(t − 1)(t − a)²Γ_1² = 0, impossible.
- If a = 1, put h = t(t − 1)(t − ρ)²Γ_1 in the same way.

**Step 5: Γ_1(1) ≠ 0.** Suppose Γ_1 = (t − 1)m.
- No stage of 3..11 sits at node 1: an alone one would contradict (W).
- With Π_1 = (t − 1)Π, (W) reads b_k·m(c_k) = C/Π_1′(c_k).
- So ∫mh is a combination of h(0), h(a), h(ρ), h(1) for h ∈ P_7.
- h = t(t − 1)(t − a)²(t − ρ)²m has degree ≤ 7, which gives ∫t(t − 1)(t − a)²(t − ρ)²m² = 0. Impossible.

**Step 6: the form.**
- Û_a(1) = 0 and Γ_1(1) ≠ 0 give v_a(1) = 0. With v_a(ρ) = 0: v_a = v_2(t − ρ)(t − 1).
- Then **Γ_1 = g·R_a** with R_a = Û_a/((t − 1)(t − ρ)) and g = −δ_a/(κv_2) ≠ 0.
- The second twin Λ_ρ = q_je_i − q_ie_j gives in the same way Û_ρ(a) = 0 and Γ_1 = g′·R_ρ with R_ρ = Û_ρ/((t − 1)(t − a)). Here Ψ_ρ vanishes at 0, a and the five alone nodes. ∎

### 3.4 Proposition 92B: (Z12-7) with ρ = c_6 or c_7 [PROOF of the reduction]

Let {ρ, r} = {c_6, c_7} with ρ the shared node. Stage 3 and the stage at r are alone and regular.

- **(S1)** Û_a(ρ) = 0 and **(Sd)** D(1 − a)D(ρ) = D(1 − ρ)D(a), from 91.3.
- **The node r.**
  - Θ = Θ_0 + λ_1(t − u)(t − 2u)P with Θ_0 = G_1 + νtD + (t − 2u)λ(u)P.
  - H = Θ_0/(t(t − u)(t − 2u)) is a quadratic depending on u alone, and H = θ(t − ρ)(t − r) + λ̃·t(t − 2u).
  - So N(t) = ρ(ρ − 2u)H(t) − H(ρ)·t(t − 2u) = ρ(ρ − 2u)θ(t − ρ)(t − r).
  - Hence r = N(0)/(ρ·n_2), with n_2 the leading coefficient of N: r is rational in (u, ρ).
- **(S3).** x·g·c·R_a(c) = P(c) at c = u and c = r. Eliminating xg:

  **u²·R_a(r) = r(2u − r)·R_a(u)**, with R_a(u) ≠ 0.
- **(S4).** R_a ∝ R_ρ. By 91.4 this is automatic when a certain kernel is one-dimensional; it is a necessary condition in every case.

That is four conditions on two unknowns. Admissibility:
- u ≠ 0, 2u ≠ 1, D(2u) ≠ 0, D(1 − 2u) ≠ 0;
- ρ ∉ {0, u, 2u, 1};
- r ∉ {0, u, 2u, ρ}, and r finite.

For ρ = u the same theorem applies with both of c_6, c_7 alone; 91C's two univariate equations (Script CQ) already decide it. ∎

**Count.** (Z12-7): two unknowns, four conditions.

## 4. Computations to run

**Script CR (session 92): decides (Z12-7) with ρ = c_6 or c_7.**

*Purpose.*
- Part A checks exactly: the properties of Û_s; the constants of 92.1 (Θ_0 at 0, u, 2u; (6) at stages 3, 4, 5; the combination (E_1′)); that H is a quadratic; and the identity for N.
- Part B removes the trivial factors u and y − 1 from (S1) and y − 2u from (Sd), forms Res_y exactly, isolates its real roots exactly, and finds the real common roots y = ρ. At each admissible pair it evaluates (S3) and (S4) at 70 digits.

*Confirms.* B1 prints PASS: no admissible real pair satisfies (S3) and (S4). The resultant and the root isolation are exact; the tests are at 70 digits.

*Refutes.* A SURVIVES line is a candidate (u, ρ, r) for (Z12-7); the next test would then be row 8 and the two remaining quadrature conditions. A resultant that vanishes identically, or a pair with D(2u) = 0, leaves the case undecided.

*Expected time.* Under two minutes.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, y, t, s, l1, Yv = sp.symbols('u y t s l1 Y'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return K4(z, n) - 79380*D(1 - n)*D(z)      # twin quartic of node n, evaluated at z
a = 2*u
z0 = lambda e: sp.cancel(sp.together(e)) == 0
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))

# ---- Part A: identities
out("A1 Uh_s(1) = 0, Uh_0 = 0, int t^(k+1) Uh_s = s^(k+1) for k = 0..3",
    sp.expand(Uh(1, s)) == 0 and sp.expand(Uh(t, 0)) == 0
    and all(sp.expand(I01(t**(k + 1)*Uh(t, s)) - s**(k + 1)) == 0 for k in range(4)))
nu = 2*u**4/(15*D(a)); lam_u = R(7, 30)*u**2 + 2*nu*D(u)/u**2
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3; P = t**2 - t**3/(2*u)
Th0 = G1 + nu*t*D(t) + (t - a)*lam_u*P
out("A2 Theta_0 vanishes at 0, u, 2u", all(z0(Th0.subs(t, v)) for v in (0, u, a)))
H = sp.cancel(sp.together(Th0/(t*(t - u)*(t - a)))); Hn, Hd = sp.fraction(H); HP = sp.Poly(Hn, t)
out("A3 H = Theta_0/(t(t-u)(t-2u)) is a quadratic in t", HP.degree() == 2 and not Hd.has(t))
lam_t = lam_u + l1*(t - u)
eta = (t - a)*lam_t + R(3, 2)*u**2*t - R(5, 3)*u**3
row3 = u**5/5 + nu*u*D(u) + eta.subs(t, u)*u**2/2
row45 = R(4, 3)*u*(1 - Yv/u**2)*u**4 + (2*u**2 + Yv)/(6*u)*a**4 - (a**5/5 + nu*a*D(a) + eta.subs(t, a)*Yv)
out("A4 (6) holds at stage 3 and on stages 4, 5 for every Y and every lambda_1", z0(row3) and z0(row45))
rhs = (t**5/5 + nu*t*D(t) + eta*Yv) - 3*u*(t**4/4 + (u*t/2 - u**2)*Yv) + 2*u**2*(t**3/3 - 2*u*Yv/3)
out("A5 (6) - 3u(4) + 2u^2(2) has right side G_1 + nu t D + (t-2u) lambda Y", z0(rhs - (G1 + nu*t*D(t) + (t - a)*lam_t*Yv)))
th, lt, r_, rho = sp.symbols('th lt r rho')
Hg = th*(t - rho)*(t - r_) + lt*t*(t - a)
out("A6 N(t) = rho(rho-2u)H(t) - H(rho)t(t-2u) = rho(rho-2u) theta (t-rho)(t-r)",
    sp.expand(rho*(rho - a)*Hg - Hg.subs(t, rho)*t*(t - a) - rho*(rho - a)*th*(t - rho)*(t - r_)) == 0)

# ---- Part B: the decision
S1 = sp.expand(Uh(y, a)); S1b = sp.expand(Uh(a, y))
S1r = sp.cancel(S1/(u*(y - 1))); Sd = sp.cancel((S1b - S1)/(79380*(y - a)))
out("B0 trivial factors u, (y-1) of (S1) and (y-2u) of (Sd) removed exactly",
    sp.expand(S1r*u*(y - 1) - S1) == 0 and sp.expand(Sd*79380*(y - a) - (S1b - S1)) == 0)
def ZZ(e, *g): return sp.Poly(sp.expand(e), *g).clear_denoms(convert=True)[1]
P1, Pd = ZZ(S1r, y, u), ZZ(Sd, y, u)
g1 = sp.Poly(sp.resultant(P1.as_expr(), Pd.as_expr(), y), u)
print("    degree in u of Res_y(S1, Sd):", g1.degree(), flush=True)
def lam(v, e): return sp.lambdify(v, e, 'mpmath')
def ycoef(Pp): return [lam(u, c) for c in sp.Poly(Pp.as_expr(), y).all_coeffs()]
def tco(e, v, n):
    cs = sp.Poly(sp.expand(e), t).all_coeffs(); cs = [sp.Integer(0)]*(n - len(cs)) + cs
    return [lam(v, c) for c in cs]
C1c, Cdc = ycoef(P1), ycoef(Pd)
UA, UR = tco(Uh(t, a), u, 5), tco(Uh(t, y), y, 5)
HC = [lam(u, sp.cancel(c/Hd)) for c in ([sp.Integer(0)]*(3 - len(HP.all_coeffs())) + HP.all_coeffs())]
def at(fl, v): return [mp.mpf(f(v)) for f in fl]
def pv(c, z):
    v = mp.mpf(0)
    for k in c: v = v*z + k
    return v
def pabs(c, z):
    v = mp.mpf(0)
    for k in c: v = v*abs(z) + abs(k)
    return v
def resid(c, z):
    sc = pabs(c, z)
    return abs(pv(c, z))/sc if sc > 0 else mp.mpf(0)
def deflate(c, r):
    q = [c[0]]
    for v in c[1:]: q.append(v + r*q[-1])
    return q[:-1], q[-1]
tiny = mp.mpf(10)**(-18)
def realy(c):
    m = max(abs(v) for v in c)
    if m == 0: return None
    while len(c) > 1 and abs(c[0]) < m*mp.mpf(10)**(-50): c = c[1:]
    if len(c) < 2: return []
    rts = mp.polyroots(c, maxsteps=2000, extraprec=800)
    return [mp.re(r) for r in rts if abs(mp.im(r)) < mp.mpf(10)**(-25)*(1 + abs(r))]
def realroots(g):
    rs = []
    if g.is_zero or g.degree() < 1: return rs
    for f, _ in sp.factor_list(g.as_expr())[1]:
        fp = sp.Poly(f, u)
        if fp.degree() > 0: rs += [mp.mpf(str(sp.N(r, 80))) for r in fp.real_roots()]
    return sorted(set(rs))
def pairs(u0):
    ys = realy(at(C1c, u0))
    if ys is None: ys = realy(at(Cdc, u0)) or []
    return [y0 for y0 in ys if resid(at(Cdc, u0), y0) < tiny and resid(at(C1c, u0), y0) < tiny]
def test(u0, y0):
    a0 = 2*u0
    q1, _ = deflate(at(UA, u0), mp.mpf(1)); Ra, _ = deflate(q1, y0)       # R_a = Uh_a/((t-1)(t-rho))
    q2, _ = deflate(at(UR, y0), mp.mpf(1)); Rr, _ = deflate(q2, a0)       # R_rho = Uh_rho/((t-1)(t-2u))
    h2, h1, h0 = at(HC, u0)
    Hr = (h2*y0 + h1)*y0 + h0; w = y0*(y0 - a0)
    n2 = w*h2 - Hr
    if abs(n2) < tiny*(abs(w*h2) + abs(Hr)): return None                  # Theta has no fifth root
    r = w*h0/(n2*y0)
    A_, B_ = u0**2*pv(Ra, r), r*(a0 - r)*pv(Ra, u0)
    sc = u0**2*pabs(Ra, r) + abs(r*(a0 - r))*pabs(Ra, u0)
    s3 = abs(A_ - B_)/sc if sc > 0 else mp.mpf(0)
    cr = max(abs(Ra[i]*Rr[j] - Ra[j]*Rr[i]) for i in range(3) for j in range(i + 1, 3))
    nr = sum(abs(v) for v in Ra)*sum(abs(v) for v in Rr)
    s4 = cr/nr if nr > 0 else mp.mpf(0)
    return r, s3, s4, resid(Ra, u0)
surv = und = cnt = 0
if g1.is_zero:
    und = 1; print("    Res_y(S1, Sd) vanishes identically: common component, inspect by hand", flush=True)
else:
    for u0 in realroots(g1):
        if abs(u0) < tiny: continue
        for y0 in pairs(u0):
            if min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0), abs(y0 - 1)) < tiny: continue
            cnt += 1; tag = "u = " + mp.nstr(u0, 18) + "  rho = " + mp.nstr(y0, 18)
            if abs(Dn(2*u0)) < tiny:
                und += 1; print("    " + tag + " : D(2u) = 0, excluded only by 80.1 (UNDECIDED here)", flush=True); continue
            if abs(Dn(1 - 2*u0)) < tiny or abs(2*u0 - 1) < tiny:
                print("    " + tag + " : not admissible (D(1-2u) = 0 or 2u = 1)", flush=True); continue
            res = test(u0, y0)
            if res is None:
                print("    " + tag + " : dead (no fifth root of Theta)", flush=True); continue
            r, s3, s4, rau = res
            adm = min(abs(r), abs(r - u0), abs(r - 2*u0), abs(r - y0)) > tiny and rau > tiny
            hit = adm and s3 < tiny and s4 < tiny; surv += 1 if hit else 0
            print("    " + tag + "  r = " + mp.nstr(r, 18) + "  |S3| = " + mp.nstr(s3, 5) + "  |S4| = " + mp.nstr(s4, 5)
                  + ("  SURVIVES" if hit else ("  dead" if adm else "  not admissible (r at a forbidden node or R_a(u) = 0)")), flush=True)
print("    real pairs (u, rho) with S1 = Sd = 0, rho not in {0, u, 2u, 1}:", cnt, flush=True)
out("B1 (Z12-7) with rho = c_6 or c_7: no admissible real pair satisfies (S3) and (S4)", surv == 0 and und == 0)
if surv == 0 and und == 0:
    print("RESULT: (Z12-7) with rho = c_6 or c_7 EMPTY [resultant and root isolation exact; (S3), (S4) tested at 70 digits]", flush=True)
else:
    print("RESULT: (Z12-7) with rho = c_6 or c_7 NOT decided: survivors", surv, "; undecided", und, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 93, 2026-12-16 11:23, 14 min -->

## 1. STATE

**Headline.** Nothing was run, and I was given no output of Scripts CH to CR. This session treats leaf L-α3Z, sub-leaf M = 0, Z = {1, 2}, piece (Z12-Reg) with κ ≠ 0, in the case N = 9 (stages 1, 3, …, 11 on nine node values).

- **R [CHECKED].** Session 92 stands: 92.2 (a) to (c), 92A Steps 1 to 6 and the formulas of 92B were re-derived.
- **Theorem 93A [PROOF].** For N = 9:
  - (a) ∫Γ_3·h = c_0h(0) + c_ah(2u) + c_1h(1) for every h ∈ P_5;
  - (b) 2u ≠ 1;
  - (c) Γ_3 = g·Q1 with Q1 = Û_a/(t − 1) and g ≠ 0, and v_a = −(δ_a/(κg))·(t − 1)·L. So every N = 9 configuration has the form of (Z12-σ), with σ the root of L (σ = ∞ if L is constant);
  - (d) if L(1) = 0, no stage of 3..11 sits at node 1.
- **Corollary 93B [PROOF]. (Z12-d) is empty.** A double root of v_a forces σ = 1 by (c), and (d) forbids its stage at node 1. This rests on the description of (Z12-d) in the verdict of session 87 and the STATE of session 92; I cannot see 87A itself.
- **Proposition 93C [PROOF of the reduction; decision NEEDS COMPUTATION].** The node variant, a stage i_0 ≥ 8 at the finite root σ of L, was not treated separately before. There Y_5 = 0 and stage 4 has the polynomial-form value. That leaves three polynomial equations in (u, σ), two of them linear in σ. Script CS decides by one exact gcd in u (outcome unknown).
- **[CONJECTURE]** CS finds no survivor. The only evidence is the count (two unknowns, three equations).
- **Not achieved.** The exact elimination planned for finite σ in the generic (Z12-σ). There T(u) = 0 is one equation in one unknown, with σ = −F_0/F_1, c_8 and the cubic of c_9, c_10, c_11 nested inside it. I did not derive a closed numerator, so finite σ stays grid-limited (CN). [SKETCH] Only symmetric functions of the nodes enter, so T is rational in u and could be recovered by exact evaluation at rational points and rational reconstruction; this is not written.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}, (Z12-Reg), κ ≠ 0, N ≤ 7 | empty: proof | 92.2 |
| same, N = 8: all but (Z12-7) | empty: proof | 92A |
| same, (Z12-7), ρ = u | two equations in u; CQ pending | 91C |
| same, (Z12-7), ρ = c_6, c_7 | four conditions on (u, ρ); CR pending | 92B |
| same, N = 9: (Z12-d) | **empty: proof** | 93A, 93B |
| same, N = 9: a stage at the root σ of L | **three equations in (u, σ); CS pending (exact gcd)** | 93A, 93C |
| same, N = 9: generic (Z12-σ) | reduced to scripts (CM, CN pending; finite σ grid-limited) | 87A, 88A, 89.1, 93A |
| Z = {1,2}, (Z12-Reg), κ = 0 | reduced to scripts (CO, CP pending) | 89.2, 89B, 90.1–90.3 |
| Z = {1,2}, (Z12-R1) | empty: proof | 91A |
| Z = {1,2}, (Z12-R2) | three equations in (u, y), or twelve pairs; CQ pending | 91B |
| L-α3Z, M = 0: Z′ = T = {2,t}; \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me:
- the (α3) data (24A, 27A);
- 86B, the definition of (Z12-Reg);
- 91.3, the twin decomposition;
- 80.1, D(2u) ≠ 0, which only equation (N2) needs;
- the definition of (Z12-d) in 87A.

93A needs only 92.2(c), the order conditions and the facts about D in the squeeze note.

**Agenda.**
- R: settled through session 92.
- A, B, C, D, D2: settled.
- E: in progress, as in the table. Z = {1, 2} is now reduced to scripts throughout; the generic finite-σ part of (Z12-σ) is a grid-limited list, not a decision.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in sessions 99 and 100.

**Plan** (about 8 sessions left).
- 94: Z′ = T = {2, t}.
- 95: |Z′| = 4, 5, 6.
- 96–97: M = 1 with m = 1.
- 98: counts for L-L2, L-K, L-M1m3; notes on F and H.
- 99–100: G.
- 101: buffer.

**Where session 94 should start.**
1. Referee 93A and 93C. Check hardest: the degree counts (h ∈ P_5 in (a), h ∈ P_6 in (d), deg t²Γ_2² = 6 in 93C) and the node list of Π_σ.
2. Z′ = T = {2, t}, from 49C(a): γ = c_2, Δ_2(2) = −Δ_2(t) ≠ 0, (c − c_2)∘Δ_2 = κμ with μ = b∘η and η = A·1_T. Try, in this order:
   - the node-sum lock of 92.2 on the weighted stages;
   - the quadrature identity of 93A(a), which gives Γ ∝ Û/(t − 1) whenever the exceptional nodes are 0, 2u, 1;
   - the two-moment device of 93C (Δ_2·η and Δ_2·η² at the twin pair).

   Start with a count of unknowns against equations.

```json
{"session": 93, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-Reg) with kappa != 0, case N = 9 (nine node values on stages 1,3..11). Session 92 refereed: 92.2, 92A, 92B stand. New, hand proofs. Theorem 93A: for N = 9, (a) int Gamma_3 h = c_0 h(0) + c_a h(2u) + c_1 h(1) for h in P_5; (b) 2u != 1; (c) the cubics orthogonal to t(t-1)(t-2u)P_2 form a line, so Gamma_3 = g Q1 with Q1 = Uhat_a/(t-1), and v_a is proportional to (t-1)L: every N = 9 configuration has the (Z12-sigma) form, sigma the root of L; (d) if L(1) = 0 no stage of 3..11 sits at node 1 (a quadratic orthogonal to t(t-2u)(t-1)P_3 would be a multiple of D/((t-1)(t-2u)), impossible since D(1) != 0). Corollary 93B: (Z12-d) is empty (a double root of v_a forces sigma = 1 with a stage at node 1); this uses the description of (Z12-d) in the verdict of session 87 and the STATE of session 92, since 87A is not visible. Proposition 93C (node variant, not separated before: a stage i0 >= 8 at the finite root sigma of L): Delta_2.q = 0 and Delta_2.(q*q) = 0 force Y_5 = 0 and the polynomial-form value at stage 4, so (N1) Q1(sigma) = 0, (N2) F_0(u) + sigma F_1(u) = 0 (rows 3,6,7), (N3) (u - sigma) Q1(2u) + 2(2u - sigma) Q1(u) = 0: three equations in two unknowns, two linear in sigma; Script CS decides by one exact gcd in u (outcome unknown). Not achieved: an exact elimination for the generic finite-sigma part of (Z12-sigma), which stays grid-limited (CN). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2}: generic (Z12-sigma) pending CM, CN; node variant pending CS; kappa = 0 pending CO, CP; (Z12-R2) and (Z12-7) pending CQ, CR; Z' = T; |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 92", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2}: (Z12-R1) and (Z12-d) empty by proof, everything else reduced to scripts CM, CN, CO, CP, CQ, CR, CS (finite-sigma (Z12-sigma) only as a grid-limited list); open: Z' = T, |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 93A, 93C; then Z' = T = {2,t} with the node-sum lock, the quadrature identity of 93A and the two-moment device of 93C",
 "all_settled": false}
```

## 2. Check of the previous session

**92.2 [CHECKED].**
- (a) With N ≤ 7 the seven conditions Δ_2·c^m = 0 (m ≤ 6) force zero node sums. An alone stage among 3, 6, 7 would have Δ_2 = 0, so q = 0, against Y = P(c) ≠ 0. If none is alone, (T_k) at two stages with different q gives v_a = 0 at u, c_6, c_7, so v_a ≡ 0, against v_a(0)Δ_2(1) ≠ 0.
- (b) The node-0 exclusion is roundabout but correct. A stage k_0 ≥ 8 at node 0 has q = 0, so Γ(0) = 0 still holds. Then 3, 6, 7 and three more stages are alone, Ψ (degree ≤ 5) has seven roots, and Step 2 gives the contradiction. (W) and the root list of Ψ are right.
- (c) The polynomial δ_a·tÛ_aL + κ·v_aΓ_4 has degree ≤ 6 and eight roots (0 and seven alone nodes).

**92A [CHECKED].**
- Step 1: seven roots in both cases (0 and six alone; or 0, ρ and five alone).
- Step 2: xΓ − P is a cubic with four roots, so Û_a = k·t(t − a)·v_a. Then p = (t − a)v_a ∈ P_3 gives k∫t²(t − a)²v_a² = 0.
- Steps 4 and 5: the test polynomials have degree 6 and 7, within P_6 and P_7. In Step 5, node 1 carries no stage of 3..11 because ρ ≠ 1, a ≠ 1, and an alone stage there contradicts (W).
- Step 6: stands.

**92B [CHECKED].** N(t) = ρ(ρ − 2u)θ(t − ρ)(t − r) follows from H(ρ) = λ̃·ρ(ρ − 2u). (S3) is the ratio of x·g·c·R_a(c) = P(c) at c = r and c = u.

I also re-derived the constants of 92.1 (γ = 1/ν from stages 4, 5; η(2u), η(u), λ(u)); they agree. No error found.

## 3. Work

### 3.0 Setting

(Z12-Reg) with κ ≠ 0 and N = 9, as in session 92's 3.0, with a = 2u. All seven stages 3, 6, …, 11 are alone and off node 0. Π is the node polynomial of the nine nodes 0, a, c_3, c_6, …, c_11. From 92.2(c), with deg L ≤ 1, L(0) ≠ 0 and deg Γ_3 ≤ 3:

- **(L1)** Δ_2(k) = L(c_k)/Π′(c_k) at alone stages, and Δ_2(4) + Δ_2(5) = L(a)/Π′(a).
- **(L2)** L(c_k)·q_k = c_k·Γ_3(c_k) at alone stages.
- **(L3)** δ_a·L·Û_a ≡ −κ·v_a·Γ_3.
- **(L4)** b_k·Γ_3(c_k) = L(c_k)²/(κΠ′(c_k)) at alone stages. At a root of L both sides vanish.

Q1 := Û_a/(t − 1) is a cubic, since Û_a(1) = 0. From ∫tÛ_a·p = a·p(a) for p ∈ P_3:

**(O)** ∫Q1·t(t − 1)(t − a)·p = 0 for p ∈ P_2.

Γ_3 ≢ 0 by (L3), because δ_a ≠ 0, L ≢ 0 and Û_a ≢ 0. Since L(c_k) = 0 gives Δ_2(k) = 0 and q_k = 0, while Y = P(c) ≠ 0 on rows 3, 6, 7, L has no root at u, c_6, c_7.

### 3.1 Theorem 93A [PROOF]

**(a) For h ∈ P_5: ∫Γ_3·h = c_0h(0) + c_ah(a) + c_1h(1).**
- Γ_3·h has degree ≤ 8 and b_1 = b_2 = 0, so ∫Γ_3h = Σ_{k≥3} b_kΓ_3(c_k)h(c_k).
- By (L4) the alone stages contribute (1/κ)·Σ L²h/Π′.
- L²h has degree ≤ 7 = 9 − 2, so the sum of L²h/Π′ over all nine nodes is zero. The alone part is therefore minus the terms at 0 and a.
- Stages 4, 5 add (b_4 + b_5)Γ_3(a)h(a), and stage 12 adds b_12Γ_3(1)h(1).
- If an alone stage sits at node 1, its term is of the form const·h(1) as well. ∎

**(b) 2u ≠ 1.** If a = 1, the right side of (a) is c_0h(0) + c′h(1). Take h = t(t − 1)Γ_3 ∈ P_5. Then ∫t(t − 1)Γ_3² = 0, so Γ_3 ≡ 0: contradiction. ∎

**(c) Γ_3 = g·Q1 and v_a = −(δ_a/(κg))·(t − 1)·L.**
- Let V = {Γ ∈ P_3 : ∫Γ·t(t − 1)(t − a)·p = 0 for all p ∈ P_2}.
- Γ_3 ∈ V, by (a) with h = t(t − 1)(t − a)p. Q1 ∈ V, by (O).
- dim V = 1. V is the kernel of a 3×4 moment matrix. If its rank were ≤ 2, a nonzero p ∈ P_2 would satisfy ∫t(t − 1)(t − a)p·t^i = 0 for i ≤ 3. Then t·[(t − 1)(t − a)p] is orthogonal to P_3 with a bracket of degree ≤ 4, so (t − 1)(t − a)p = kD (squeeze note, section 1). At t = 1 this gives kD(1) = 0, so k = 0 and p = 0.
- Hence Γ_3 = g·Q1 with g ≠ 0. Insert in (L3): δ_a·L·(t − 1)·Q1 = −κg·v_a·Q1, and Q1 ≢ 0. ∎

**(d) If L(1) = 0, no stage of 3..11 sits at node 1.**
- Suppose L = l(t − 1) and stage i_0 has c_{i_0} = 1. By (L2), Γ_3(1) = 0, so Q1 = (t − 1)Γ_2 with Γ_2 ≢ 0 a quadratic.
- Write Π = (t − 1)Π_1. Π_1 has eight simple roots: 0, a and six alone nodes.
- For alone k ≠ i_0, (L4) gives b_kΓ_2(c_k) = (l²/(κg))/Π_1′(c_k).
- For h ∈ P_6, Γ_2h has degree ≤ 8 and the sum of h/Π_1′ over the eight roots is zero. So ∫Γ_2h = c_0′h(0) + c_a′h(a) + c_1′h(1); node 1 carries stages i_0 and 12.
- Take h = t(t − a)(t − 1)p with p ∈ P_3. Then t·[(t − a)(t − 1)Γ_2] is orthogonal to P_3, so (t − a)(t − 1)Γ_2 = kD. At t = 1, k = 0, so Γ_2 ≡ 0: contradiction. ∎

**Consequences.** With σ the root of L (σ = ∞ if L is constant; σ ∉ {0, u, c_6, c_7}):
- v_a = v_2(t − 1)(t − σ);
- (c − σ)·q = (g/l)·c·Q1(c) at every alone stage;
- b_k = L(c_k)²/(κg·Q1(c_k)·Π′(c_k)) where L(c_k) ≠ 0.

This is the form of (Z12-σ), now for all of N = 9 without a case split.

### 3.2 Corollary 93B: (Z12-d) is empty [PROOF, given the description of (Z12-d)]

(Z12-d) is the N = 9 configuration with v_a = v_2(t − σ′)², where σ′ is the node of a stage i_0 ≥ 8 with q_{i_0} = 0.
- By 93A(c), v_a = v_2(t − 1)(t − σ). A double root forces σ′ = σ = 1, so L(1) = 0 and stage i_0 sits at node 1.
- 93A(d) excludes this. ∎

Session 92 expected Γ_3 = (t − 1)Γ_2 with a second free parameter σ in this case. The quadrature identity (a), which had not been applied here, removes that freedom.

### 3.3 Lemma 93.1: the rows-3, 6, 7 equation [CHECKED, re-derived]

Put k′ = x·g/l, so that Y_k = k′·c_k·Q1(c_k)/(c_k − σ) at alone stages with c_k ≠ σ.
- Row 3 (Y_3 = u²/2) gives Q1(u) ≠ 0 and k′ = u(u − σ)/(2Q1(u)).
- Y = P(c) = c²(2u − c)/(2u) at stages 3, 6, 7 says that the cubic

  G_σ(t) = u²(u − σ)Q1(t) − Q1(u)·t(2u − t)(t − σ)

  vanishes at u, c_6, c_7.
- G_σ ≢ 0. Otherwise Û_a = k·t(t − a)·v_a, and the sign device of 92A Step 2 applies.
- So G_σ/(t − u) = A_0(t) + σA_1(t) = ω(t − c_6)(t − c_7) with ω ≠ 0, where A_0 = [u³Q1(t) − Q1(u)t²(2u − t)]/(t − u) and A_1 = [−u²Q1(t) + Q1(u)t(2u − t)]/(t − u).
- By 92.1, H − λ̃·t(t − 2u) = θ(t − c_6)(t − c_7) with θ ≠ 0.
- Hence A_0 + σA_1, H and t(t − 2u) are linearly dependent:

  **F(u, σ) = F_0(u) + σF_1(u) = 0**, with F_i = det[A_i; H; t(t − 2u)] on coefficient rows.

This is 88.1's statement; for σ = ∞ it reads F_1(u) = 0.

### 3.4 Proposition 93C: the node variant [PROOF of the reduction]

**Setting.** L = l(t − σ) with σ finite, and a stage i_0 has c_{i_0} = σ.
- i_0 ≥ 8, by 3.0.
- σ ≠ 1, by 93A(d).
- σ ∉ {0, a}: L(0) ≠ 0, and i_0 is alone.
- Δ_2(i_0) = 0, q_{i_0} = 0, and by (L2):

  **(N1)** Q1(σ) = 0.

Write Q1 = (t − σ)Γ_2 and Π = (t − σ)Π_σ. Π_σ has eight simple roots: 0, a and the six alone nodes other than σ. For alone k ≠ i_0:
- Δ_2(k) = l/Π_σ′(c_k);
- Y_k = k′·c_k·Γ_2(c_k).

Also Δ_2(4) + Δ_2(5) = l/Π_σ′(a). Put Y* = k′·a·Γ_2(a).

**Two moments.** Δ_2 kills q and q∘q (degrees 3 and 6; Lemma 8). Δ_2 vanishes at stages 2, 12 and i_0, and Y_1 = 0.
- The polynomials l·k′·t·Γ_2 and l·k′²·t²·Γ_2² have degree 3 and 6, both ≤ 8 − 2, and vanish at 0.
- So the sums over the six alone stages equal minus the terms at node a:

  Σ_alone Δ_2Y = −Y*·(Δ_2(4) + Δ_2(5)) and Σ_alone Δ_2Y² = −Y*²·(Δ_2(4) + Δ_2(5)).
- Therefore

  (✱✱) Δ_2(4)(Y_4 − Y*) + Δ_2(5)(Y_5 − Y*) = 0,

  (✱) Δ_2(4)(Y_4² − Y*²) + Δ_2(5)(Y_5² − Y*²) = 0.
- (✱) − (Y_5 + Y*)·(✱✱) gives Δ_2(4)(Y_4 − Y*)(Y_4 − Y_5) = 0.
- Y_4 ≠ Y_5. Δ_2(4) = κb_4q_4/a ≠ 0, because Y_4 = −2u² (row 4) and b_4 ≠ 0. So **Y_4 = Y***.
- Then (✱✱) gives Δ_2(5)(Y_5 − Y*) = 0 with Y_5 ≠ Y*. So Δ_2(5) = 0 and **Y_5 = 0**.

**The third equation.** −2u² = k′·2u·Q1(2u)/(2u − σ) with k′ from row 3:

**(N3)** (u − σ)·Q1(2u) + 2(2u − σ)·Q1(u) = 0.

It is linear in σ: σ·den = num with den = Q1(2u) + 2Q1(u) and num = u(Q1(2u) + 4Q1(u)). If den = 0 then num = 0, so Q1(u) = 0, which is excluded. So σ = num/den.

**(N2)** F_0(u) + σF_1(u) = 0, from 93.1. Stages 3, 6, 7 are alone with c ≠ σ.

**Reduction.** Substituting σ = num/den:
- n_1(u) = den³·Q1(num/den) = 0;
- n_2(u) = F_0·den + F_1·num = 0.

These are two univariate equations. Admissibility:
- u ≠ 0, 2u ≠ 1, D(2u) ≠ 0, D(1 − 2u) ≠ 0;
- σ ∉ {0, u, 2u, 1};
- c_6, c_7 real, distinct and outside {0, u, 2u, σ}. ∎

**Count.** Two unknowns (u, σ), three equations (N1), (N2), (N3).

**Remark.** For the generic (Z12-σ), with no stage at σ, (✱✱) holds unchanged. (✱) gets the extra residue l·k′²σ²Q1(σ)²/Π(σ) on its right side, which is 88.3's closed form for Y_4Y_5. The node variant is the case where this residue is 0/0. I cannot see whether 88A's "explicit degenerate set" contained it.

## 4. Computations to run

**Script CS (session 93): algebra of 93A, and the decision of the node variant (93C).**

*Purpose.*
- Part A checks exactly:
  - the properties of Û_s, including ∫Û_s(t − s)p = 126·s·D(1 − s)·p(0);
  - Q1 ∈ V;
  - the moment matrix of the weight t(t − 1)(t − s) on P_2 × P_3 has rank 3 for every s (gcd of its 3×3 minors is constant). This is the algebraic core of 93A(c) and 93A(d);
  - the constants of 92.1 used in H;
  - A_0, A_1 are quadratics;
  - the identity behind (✱), (✱✱);
  - row 4.
- Part B forms n_1 and n_2 exactly, takes their gcd in ℚ[u], isolates its real roots exactly and tests admissibility at 60 digits.

*Confirms.* B1 prints PASS: the gcd has no admissible real root. If the gcd is constant, the verdict is exact throughout.

*Refutes.* A SURVIVES line is a candidate (u, σ, c_6, c_7) for the node variant; the next tests would be row 8 (if i_0 = 8) and the quadrature weights. If n_1 and n_2 both vanish identically, the case is undecided.

*Expected time.* Under one minute.

```python
import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, t, s = sp.symbols('u t s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return sp.expand(K4(z, n) - 79380*D(1 - n)*D(z))
a = 2*u
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
z0 = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part A: identities
Us = Uh(t, s)
out("A1 Uh_s(1) = 0; int t^(k+1) Uh_s = s^(k+1); int Uh_s (t-s) t^k = 126 s D(1-s) [k = 0], k = 0..3",
    sp.expand(Us.subs(t, 1)) == 0
    and all(sp.expand(I01(t**(k + 1)*Us) - s**(k + 1)) == 0 for k in range(4))
    and all(sp.expand(I01(Us*(t - s)*t**k) - (126*s*D(1 - s) if k == 0 else 0)) == 0 for k in range(4)))
Ua = Uh(t, a)
Q1 = sp.expand(sp.cancel(Ua/(t - 1)))
out("A2 Q1 = Uh_a/(t-1) is a cubic in t, orthogonal to t(t-1)(t-2u)P_2",
    Q1.is_polynomial(t, u) and sp.expand(Q1*(t - 1) - Ua) == 0 and sp.Poly(Q1, t).degree() <= 3
    and all(sp.expand(I01(Q1*t*(t - 1)*(t - a)*t**j)) == 0 for j in range(3)))
w = t*(t - 1)*(t - s)
M = sp.Matrix(3, 4, lambda j, i: I01(w*t**(i + j)))
g3 = sp.Poly(0, s)
for k in range(4):
    g3 = sp.gcd(g3, sp.Poly(sp.expand(M.extract([0, 1, 2], [c for c in range(4) if c != k]).det()), s))
out("A3 moment matrix of t(t-1)(t-s) on P_2 x P_3 has rank 3 for every s (gcd of 3x3 minors constant)",
    (not g3.is_zero) and g3.degree() == 0)
nu = 2*u**4/(15*D(a)); lam_u = R(7, 30)*u**2 + 2*nu*D(u)/u**2
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3; P = t**2 - t**3/(2*u)
Th0 = G1 + nu*t*D(t) + (t - a)*lam_u*P
H = sp.cancel(sp.together(Th0/(t*(t - u)*(t - a)))); Hn, Hd = sp.fraction(H)
out("A4 Theta_0 vanishes at 0, u, 2u; H = Theta_0/(t(t-u)(t-2u)) is a quadratic in t",
    all(z0(Th0.subs(t, v)) for v in (0, u, a)) and sp.Poly(Hn, t).degree() == 2 and not Hd.has(t))
Q1u = sp.expand(Q1.subs(t, u)); Q1a = sp.expand(Q1.subs(t, a))
A0 = sp.cancel((u**3*Q1 - Q1u*t**2*(2*u - t))/(t - u))
A1 = sp.cancel((-u**2*Q1 + Q1u*t*(2*u - t))/(t - u))
okA5 = A0.is_polynomial(t, u) and A1.is_polynomial(t, u) and sp.Poly(A0, t).degree() <= 2 and sp.Poly(A1, t).degree() <= 2
out("A5 G_sigma/(t-u) = A_0 + sigma A_1 with A_0, A_1 polynomial, degree <= 2 in t", okA5)
d4, d5, y4, y5, ys = sp.symbols('d4 d5 y4 y5 ys')
e1 = d4*(y4 - ys) + d5*(y5 - ys); e2 = d4*(y4**2 - ys**2) + d5*(y5**2 - ys**2)
out("A6 (*) - (Y5+Y*)(**) = Delta_2(4)(Y4-Y*)(Y4-Y5)", sp.expand(e2 - (y5 + ys)*e1 - d4*(y4 - ys)*(y4 - y5)) == 0)
Yv, a43 = sp.symbols('Y a43')
sol = sp.solve([Yv + a43*u - 2*u**2, a43*u**2 - (8*u**3/3 - 2*u*Yv/3)], [Yv, a43], dict=True)[0]
out("A7 row 4: Y_4 = -2u^2, a_43 = 4u; P(u) = u^2/2",
    z0(sol[Yv] + 2*u**2) and z0(sol[a43] - 4*u) and z0(P.subs(t, u) - u**2/2))

# ---- Part B: the decision of the node variant
def co3(e):
    cs = sp.Poly(sp.expand(e), t).all_coeffs()
    return [sp.Integer(0)]*(3 - len(cs)) + cs
surv = 0; und = 0; cnt = 0; exact = False
if okA5:
    Brow = [sp.Integer(1), -2*u, sp.Integer(0)]
    F0 = sp.expand(sp.Matrix([co3(A0), co3(Hn), Brow]).det())
    F1 = sp.expand(sp.Matrix([co3(A1), co3(Hn), Brow]).det())
    den = sp.expand(Q1a + 2*Q1u); num = sp.expand(u*(Q1a + 4*Q1u))
    c3 = sp.Poly(Q1, t).all_coeffs(); c3 = [sp.Integer(0)]*(4 - len(c3)) + c3
    n1 = sp.Poly(sp.expand(sum(c3[k]*num**(3 - k)*den**k for k in range(4))), u)
    n2 = sp.Poly(sp.expand(F0*den + F1*num), u)
    g = sp.gcd(n1, n2)
    print("    degrees in u: F_0", sp.Poly(F0, u).degree(), " F_1", sp.Poly(F1, u).degree(),
          " n_1", n1.degree(), " n_2", n2.degree(), " gcd", g.degree(), flush=True)
    tol = sp.Float('1e-30', 60)
    def ev(e, u0): return sp.N(sp.sympify(e).subs(u, u0), 60)
    if g.is_zero:
        und = 1; print("    n_1 and n_2 vanish identically: undecided, inspect by hand", flush=True)
    elif g.degree() == 0:
        exact = True
    else:
        print("    gcd =", sp.factor(g.as_expr()), flush=True)
        rs = []
        for f, _ in sp.factor_list(g.as_expr())[1]:
            fp = sp.Poly(f, u)
            if fp.degree() > 0: rs += [sp.N(r, 80) for r in fp.real_roots()]
        for u0 in sorted(set(rs)):
            cnt += 1; tag = "    u = " + str(sp.N(u0, 20))
            if abs(u0) < tol or abs(2*u0 - 1) < tol or abs(ev(D(2*u), u0)) < tol or abs(ev(D(1 - 2*u), u0)) < tol:
                print(tag + " : not admissible (u = 0, 2u = 1, D(2u) = 0 or D(1-2u) = 0)", flush=True); continue
            d0 = ev(den, u0)
            if abs(d0) < tol:
                print(tag + " : not admissible (den = 0, so Q1(u) = 0)", flush=True); continue
            s0 = ev(num, u0)/d0
            if min(abs(s0), abs(s0 - u0), abs(s0 - 2*u0), abs(s0 - 1)) < tol:
                print(tag + "  sigma = " + str(sp.N(s0, 20)) + " : not admissible (sigma in {0, u, 2u, 1})", flush=True); continue
            qa = [ev(x_, u0) + s0*ev(y_, u0) for x_, y_ in zip(co3(A0), co3(A1))]
            sc = max(abs(v) for v in qa)
            if sc == 0 or abs(qa[0]) < tol*sc:
                print(tag + " : not admissible (no quadratic for c_6, c_7)", flush=True); continue
            disc = (qa[1]**2 - 4*qa[0]*qa[2])/sc**2
            if disc <= tol:
                print(tag + " : not admissible (c_6, c_7 not real and distinct)", flush=True); continue
            r1 = (-qa[1] + sc*sp.sqrt(disc))/(2*qa[0]); r2 = (-qa[1] - sc*sp.sqrt(disc))/(2*qa[0])
            if min(abs(r - v) for r in (r1, r2) for v in (0, u0, 2*u0, s0)) < tol:
                print(tag + " : not admissible (c_6 or c_7 at 0, u, 2u or sigma)", flush=True); continue
            surv += 1
            print(tag + "  sigma = " + str(sp.N(s0, 20)) + "  c_6, c_7 = " + str(sp.N(r1, 20)) + ", " + str(sp.N(r2, 20))
                  + "  SURVIVES (N1), (N2), (N3)", flush=True)
        print("    real roots of the gcd:", cnt, flush=True)
else:
    und = 1
out("B1 node variant of (Z12-sigma): gcd(n_1, n_2) has no admissible real root", surv == 0 and und == 0)
if surv == 0 and und == 0:
    print("RESULT: node variant (a stage at the root sigma of L) EMPTY ["
          + ("gcd constant: exact throughout" if exact else "gcd and root isolation exact; admissibility at 60 digits") + "]", flush=True)
else:
    print("RESULT: node variant NOT decided: survivors", surv, "; undecided", und, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 94, 2026-12-16 11:35, 12 min -->

## 1. STATE

**Headline.** Nothing was run, and I was given no output of Scripts CH to CS. This session treats leaf **L-α3Z, sub-leaf M = 0, Z′ = T = supp τ = {2, t}** (both τ-stages have zero weight; b_1 is free), which no session had worked on.

- **R [CHECKED].** Session 93 stands: 93A (a) to (d), 93B and 93C were re-derived, including the three degree counts and the node list of Π_σ that it flagged.
- **Lemma 94.1 [PROOF, given 13A, 49.1, 49A, 27A, the (α3) data].** Frame, with x = c_2, η = A·1_T, μ = b∘η:
  - 𝒩 = span(μ, cμ, Δ_2), Δ_2(2) = −Δ_2(t) = d ≠ 0, and (c − x)∘Δ_2 = κμ;
  - t ≤ 10;
  - two stages off T ∪ {12} at one node have different η.
- **Lemma 94.2 (twin functional, uniform in κ) [PROOF].** If a second weighted stage j sits at node 2u, then η_j·e_4 − η_4·e_j = b∘[δ·Û_a(c) + (α + βc)∘η] + ε·e_1, with a = 2u, δ = η_j − η_4 ≠ 0 and ε = 126·δ·D(1 − 2u). The component along Δ_2 is killed at stage 2. At stage 1 this gives b_1·Û_a(0) = −126·D(1 − 2u).
- **Theorem 94A [PROOF].** Either (Z) all node sums of μ vanish, or (S) κ = 0 and c_2 = 2u. In (Z):
  - α = β = 0, and every weighted node other than 0 and 2u is a root of the quartic Û_a;
  - b_1 = 0 is impossible (right Radau rule and CD's resultant);
  - for b_1 ≠ 0 the weighted nodes are exactly 0, u, 2u, 1, n_1, n_2 and carry a six-node rule of degree 8. These are the node sets of 79.2 (two real ones, by CD).
- **Proposition 94B [PROOF of the reduction, given that the level-5 row equations of 80.1/81.1 hold on rows below t; decision NEEDS COMPUTATION].** In (Z) with t ∈ {8, 9, 10}, rows 6 and 7 force test (I) at y ∈ {n_1, n_2, 1} or test (II) for a pair from {n_1, n_2, 1}. CE and CG report that (I) at n_1, n_2 and (II) for {n_1, n_2} fail at both node sets. The three variants with node 1 are new. Script CT decides all six exactly (outcome unknown).
- **[CONJECTURE]** CT finds no survivor. The only evidence is the count: three unknowns (u, n_1, n_2) against three quadrature equations and one test.
- **Not closed.**
  - (XT-low): branch (Z), b_1 ≠ 0, t ∈ {5, 6, 7}. The node sets are the same finite list; row t enters rows 6 to 8, and the row test is not derived.
  - (XT-S): κ = 0, c_2 = 2u, μ with nonzero node sums on at least seven nodes.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0 | reduced to scripts (CO, CP, CQ, CR, CS pending) | 89–93 |
| Z = {1,2}: generic (Z12-σ) | scripts CM, CN pending; finite σ grid-limited | 87A–89.1, 93A |
| **Z′ = T = {2,t}: branch (Z), b_1 = 0** | **empty: proof** | 94A; CD |
| **same, (Z), b_1 ≠ 0, t ≥ 8** | **three unknowns, four equations; CT pending (exact)** | 94A, 94B |
| **same, (Z), b_1 ≠ 0, t ≤ 7 (XT-low)** | **open: two node sets, row test missing** | 94A |
| **same, (S): κ = 0, c_2 = 2u (XT-S)** | **open: framed** | 94A |
| L-α3Z, M = 0, \|Z′\| = 4, 5, 6 | open: framed | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me:
- 13A (dim 𝒩 = 3);
- the (α3) data: D_4 = span(1_T, η, cη), η_3η_4 ≠ 0, η_f ≠ 0, c_4 = 2u;
- 27A: stage 5 is the twin of stage 4 or lies in T, and a T-stage at position 5 or 6 forces c_2 = 2u. Its verdict line is cut at exactly this point, and I read it as c_2 = c_4 = 2c_3;
- 49A (dim N_5 = 2, μ ∈ N_5 ⊂ 𝒩, η_12 = 0);
- 80.1 with 85.1 and 81.1(b), (c): the row equations and Θ;
- 86.2 and 38C: the equation of test (I).

The transport of the row equations to rows below t is argued in 3.4 and is the weakest link of this session.

**Agenda.**
- R: settled through session 93.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 58 and 59.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in sessions 99 and 100.

**Plan** (about 7 sessions left).
- 95: referee 94; (XT-low) and (XT-S); try the twin-root device of 94A on |Z′| = 4, 5, 6.
- 96: M = 1 with m = 1.
- 97: counts for L-L2, L-K, L-M1m3.
- 98: notes on F and H.
- 99–100: G.
- 101: buffer.

**Where session 95 should start.**
1. Referee 94.1, 94.2 and 94A. Check hardest: the independence in 94.2, the count in 94A Step 1 when t = 5, and the transport in 94B.
2. (XT-low), t = 7. Row 7 minus row 2 satisfies the homogeneous row equations with Y = x·η_t, because the coefficient of 1_T is fixed at stage 2 where η_2 = 0. Row 8 then reads a_86·π(c_6) = ζ_8 and a_87·a_76 = (c_8 − c_6)·a_86. Add the top columns: Δ_2(11) = b_11(1 − c_11)²/2.
3. (XT-S). Δ_2 = d(e_2 − e_t) + d′(e_4 − e_5) on node 2u; Δ_2·η = 0 and Δ_2·η² = 0 give η_t = η_4 + η_5.

```json
{"session": 94, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z' = T = supp tau = {2,t} (first work on it). Session 93 refereed: 93A, 93B, 93C stand. New, hand proofs (given 13A, 49.1, 49A, 27A, the (alpha3) data). Lemma 94.1 (frame): N = span(mu, c*mu, Delta_2) with mu = b*eta, eta = A 1_T; Delta_2(2) = -Delta_2(t) != 0; (c - c_2) Delta_2 = kappa mu; t <= 10; two stages off T and 12 at one node have different eta. Lemma 94.2 (twin functional, uniform in kappa): eta_j e_4 - eta_4 e_j = b*[delta Uhat_a(c) + (alpha + beta c) eta] + eps e_1 with a = 2u; the Delta_2 component dies at stage 2; b_1 Uhat_a(0) = -126 D(1-2u). Theorem 94A: either (Z) all node sums of mu vanish, or (S) kappa = 0 and c_2 = 2u; kappa != 0 always gives (Z) (Delta_2 would need nonzero node sums on eight nodes). In (Z): alpha = beta = 0, every weighted node other than 0, 2u is a root of the quartic Uhat_a, b_1 = 0 is impossible (right Radau, Res(D(t), D(2t-1)) != 0), and for b_1 != 0 the weighted nodes are exactly 0, u, 2u, 1, n_1, n_2 with a degree-8 rule: the two real node sets of 79.2/CD. Proposition 94B: for t in {8,9,10} rows 6, 7 force test (I) at y in {n_1, n_2, 1} or test (II) for a pair from {n_1, n_2, 1}; CE and CG report failure for the variants without node 1; Script CT decides all six exactly (outcome unknown); this rests on transporting the level-5 row equations of 80.1/81.1 to rows below t. Open in Z' = T: (XT-low): branch (Z), b_1 != 0, t in {5,6,7}; (XT-S): kappa = 0, c_2 = 2u, mu on at least seven nodes. Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited); Z' = T pending CT plus (XT-low), (XT-S); |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 93", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite-sigma (Z12-sigma) grid-limited); Z' = T: branch (Z) with b_1 = 0 empty, with b_1 != 0 and t >= 8 reduced to Script CT, open residuals (XT-low) and (XT-S); open: |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 94; (XT-low) with t = 7 and (XT-S); then the twin-root device of 94A on |Z'| = 4, 5, 6",
 "all_settled": false}
```

## 2. Check of the previous session

**93A [CHECKED].**
- (L4) follows from (L2) and c_kΔ_2(k) = κb_kq_k, with c_k ≠ 0.
- (a): L²h has degree ≤ 7 = 9 − 2, so its divided sum over the nine roots of Π vanishes. Stages 4, 5, 12 and a possible alone stage at node 1 give point terms at 2u and 1.
- (b): h = t(t − 1)Γ_3 has degree 5 and t(t − 1) ≤ 0 on [0, 1].
- (c): a rank drop of the 3×4 moment matrix gives p ∈ P_2 with t·[(t − 1)(t − a)p] ⊥ P_3. The bracket is then kD, and D(1) ≠ 0 gives k = 0. Q1 ∈ V because (t − a)p vanishes at a.
- (d): Π_1 has eight roots, h ∈ P_6 = P_{8−2}, and the test polynomial t(t − a)(t − 1)p with p ∈ P_3 has degree 6.

**93B [CHECKED]**, given the description of (Z12-d).

**93C [CHECKED].**
- t·Γ_2 and t²·Γ_2² have degrees 3 and 6, both ≤ 8 − 2, and Π_σ has the eight roots 0, a and six alone nodes.
- The elimination (✱) − (Y_5 + Y*)(✱✱) is right.
- Δ_2(4) ≠ 0 uses c∘Δ_2 = κμ and b_4 ≠ 0.
- (N3) follows from Y* = −2u² with k′ = u(u − σ)/(2Q1(u)).

No error found.

## 3. Work

### 3.0 Setting

12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows, dim D_4 = 3, dim 𝒩 = 3. Shape (α3) with T = supp τ = {2, t}, c_t = c_2 = x, b_2 = b_t = 0, and all of 3, …, 12 other than t weighted.

- u = c_3, c_4 = 2u =: a, and 3, 4 ∉ T.
- η = A·1_T, μ = b∘η, D_4 = span(1_T, η, cη).
- η_3η_4 ≠ 0 and η_f ≠ 0, where f is the first stage off T with node outside {0, u, 2u}.
- η_1 = η_2 = 0, and η_12 = 0 (49A).
- X_w is the set of weighted stages at node x, and W_8 = {3, …, 11} ∖ {t}.
- μ kills P_5(c), since η is a defect of degree 3. μ vanishes at stages 1, 2, t, 12.
- Û_a(t) = K_4(t, a) − 79380·D(1 − a)·D(t), where K_4 is the reproducing kernel of P_4 on [0, 1].

### 3.1 Lemma 94.1 (frame) [PROOF, given the cited facts]

**(a) 𝒩 = span(μ, cμ, ν) with ν_2 = −ν_t ≠ 0.**
- N_4 = 𝒩 ⊕ ℝκ_4, and κ_4 = b∘K(c) − e_1 vanishes on Z′. By 49.1, rank(𝒩|_{Z′}) = 2 − 3 + 2 = 1.
- 1_T ∈ E_2, so every row ρ of 𝒩 has ρ_2 + ρ_t = 0.
- μ and cμ lie in 𝒩 (they are b∘D_4 and η_12 = 0), vanish on Z′, and are independent because μ_3μ_4 ≠ 0 at the nodes u ≠ 2u. ∎

**(b) ν = Δ_2, and (c − x)∘Δ_2 = κμ.**
- N_5 has dimension 2, lies in 𝒩, and contains μ, Δ_2 and cΔ_2.
- Suppose cμ ∈ N_5. Then N_5 = span(μ, cμ) and Δ_2 = (α′ + β′c)μ.
  - If β′ ≠ 0, then c²μ ∈ span(μ, cμ), so μ sits on at most two nodes. That contradicts μ_3μ_4μ_f ≠ 0.
  - If β′ = 0, then Δ_2, cΔ_2, c²Δ_2 are independent rows of 𝒩 that vanish on Z′, against (a).
- So cμ ∉ N_5. The row (c − x)Δ_2 ∈ N_5 vanishes on Z′, so it is κμ.
- If Δ_2 vanished on Z′, then Δ_2 = α′μ and cμ ∈ N_5. So d := Δ_2(2) = −Δ_2(t) ≠ 0. ∎

**(c) t ≤ 10.** If t = 11, then Δ_2(11) = b_12·a_{12,11}, and D(1) at column 11 gives b_12·a_{12,11} = b_11(1 − c_11) = 0. That contradicts d ≠ 0. ∎

**(d) Distinct η.** Let i ≠ j be stages off T ∪ {12} at one node with η_i = η_j. Then e_i − e_j kills E_4 = P_4(c) + D_4, so e_i − e_j = (α′ + β′c)μ + γΔ_2.
- Stage 2 gives γd = 0.
- α′ + β′c then vanishes at every μ-stage outside {i, j}, and i, j share a node. Of the three μ-stages 3, 4, f, on three distinct nodes, at least two lie on nodes other than that of i, j. So α′ = β′ = 0: contradiction. ∎

**(e) If κ = 0 and Δ_2 = d(e_2 − e_t), then μ vanishes at and above t.**
- Stages 2 and t agree on E_6, so ρ := a_t − a_2 kills E_5.
- ρ ≠ 0 (Fang's Lemma 6), and ρ ∈ N_5 = span(μ, Δ_2).
- ρ_t = 0, so ρ = α′μ with α′ ≠ 0, and ρ is supported below t. ∎

### 3.2 Lemma 94.2 (twin functional) [PROOF]

Let j ≠ 4 be a weighted stage with c_j = 2u. It is off T, so δ := η_j − η_4 ≠ 0 by 94.1(d). Put Λ = η_j·e_4 − η_4·e_j, which kills 1_T, η and cη.

**Decomposition.** Ann(D_4) has dimension 9 and contains b∘P_4(c), span(μ, cμ, Δ_2) and e_1. These are independent. In a relation b∘U(c) + (α + βc)μ + γΔ_2 + εe_1 = 0:
- stage 2 gives γ = 0;
- pairing with c·p(c), p ∈ P_3, kills the μ-term (degree ≤ 5) and e_1, so tU ⊥ P_3 and U = kD;
- stage 12 gives k = 0;
- stages 3 and 4 then give α = β = 0, and ε = 0.

So Λ = b∘U(c) + (α + βc)∘μ + γΔ_2 + εe_1, and stage 2 gives **γ = 0**.

**U.**
- For p ∈ P_4: δp(2u) = Λ·p(c) = ∫Up + εp(0). Hence U = δK_4(·, 2u) − εK_4(·, 0).
- Stage 12 gives U(1) = 0. With K_4(1, 0) = 5 and K_4(1, s) = 630·D(1 − s): ε = 126·δ·D(1 − 2u), and **U = δ·Û_a**.
- Stage 1: b_1U(0) + ε = 0, that is

  **(B0)** b_1·Û_a(0) = −126·D(1 − 2u), with Û_a(0) = 630·D(2u) − 3150·D(1 − 2u).

**Stagewise.**
- **(R)** At a weighted stage i ∉ {1, 4, j, 12}: δ·Û_a(c_i) + (α + βc_i)·η_i = 0.
- **(T4)** b_4[δÛ_a(2u) + (α + 2uβ)η_4] = η_j, and b_j[δÛ_a(2u) + (α + 2uβ)η_j] = −η_4.
- For p ∈ P_3: ∫tÛ_a·p = 2u·p(2u). ∎

### 3.3 Theorem 94A [PROOF]

**Step 1: (Z) or (S).** μ kills P_5(c). So either all node sums of μ vanish (Z), or at least seven nodes carry a nonzero node sum.

*κ ≠ 0 gives (Z).*
- Weighted stages at node x have η = 0, and Δ_2 = κμ/(c − x) off node x. Δ_2 vanishes at stage 1, since x·Δ_2(1) = −κμ_1 = 0.
- Δ_2 kills P_6(c), which is seven conditions. If (Z) fails, Δ_2 has nonzero node sums on at least eight nodes. The candidates are x and the nodes of W_8 ∖ X_w.
- If X_w = ∅, the sum at x is d − d = 0, so all eight stages of W_8 sit on distinct nodes.
- If X_w ≠ ∅, then |X_w| = 1 and the other seven stages sit on distinct nodes.
- In both cases stages 4 and 5 cannot share a node, so t = 5 (27A), so x = 2u (27A). Then 4 ∈ X_w with η_4 ≠ 0: contradiction.

*κ = 0 without (Z) gives x = 2u.*
- If t = 5, then x = 2u by 27A.
- If t ≥ 6, stages 4 and 5 share 2u, so W_8 has exactly seven nodes and all its stages other than 4, 5 are alone.
- Δ_2 sits on node x. If Δ_2 = d(e_2 − e_t), then by 94.1(e) μ sits on stages 3, …, t − 1. With t ≤ 10 these have at most six nodes, so (Z) holds: contradiction.
- So Δ_2 is alive on at least two stages of X_w. Hence X_w = {4, 5} and x = 2u. ∎

**Step 2: in (Z), α = β = 0.**
- Stage 3 has a partner i at node u with μ_i ≠ 0. Stage 4 has a partner j at 2u, which is the twin of 94.2. Stage f has a partner at c_f.
- The partner i is weighted and not in {1, 4, j, 12}, and η_i ≠ η_3. So (R) at 3 and at i gives α + βu = 0 and Û_a(u) = 0.
- The same at c_f ≠ u gives α + βc_f = 0. So α = β = 0. ∎

**Step 3: weighted nodes in (Z).**
- (R) gives Û_a(c_i) = 0 at every weighted stage i ∉ {1, 4, j, 12}.
- (T4) gives b_4 = η_j/(δÛ_a(2u)) and b_j = −η_4/(δÛ_a(2u)). So Û_a(2u) ≠ 0, and no third weighted stage sits at 2u.
- Û_a(1) = 0, and Û_a ≢ 0.
- So the weighted nodes lie in {0, 2u} ∪ roots(Û_a). There are at most six, and they include u, 2u and 1. ∎

**Step 4: b_1 = 0 is impossible in (Z).**
- No weighted stage sits at node 0. Otherwise 0 is a root and at most five nodes remain, among them 0 and 1. A five-node rule of degree 8 containing 0 has node polynomial tD, and D(1) ≠ 0.
- So at most five weighted nodes carry a rule of degree 8, and 1 is one of them. The node polynomial is (t − 1)·D(1 − t) (BL).
- Hence D(1 − u) = D(1 − 2u) = 0. With ξ = 1 − u, both ξ and 2ξ − 1 are roots of D, against Res(D(t), D(2t − 1)) ≠ 0 (CD).
- This agrees with (B0), which gives D(1 − 2u) = 0 when b_1 = 0. ∎

**Step 5: b_1 ≠ 0 in (Z).**
- Five nodes containing 0 and 1 are impossible, as in Step 4. So there are exactly six weighted nodes 0, u, 2u, 1, n_1, n_2, all distinct, with Û_a = k(t − 1)(t − u)(t − n_1)(t − n_2).
- The node polynomial ω_6 = t(t − 1)(t − u)(t − 2u)(t² − st + p) must be orthogonal to P_2. That is three linear equations for (s, p): the 3×3 determinant of 79.2 vanishes, and s, p are rational in u.
- Conversely, on such a node set the form of Û_a is automatic. Ũ = ω_6/(t(t − 2u)) satisfies ∫tŨp = const·p(2u) on P_3, so Ũ − const′·Û_a is a multiple of D that vanishes at 1. So Steps 2 and 3 add no equation beyond the rule; Script CT checks this (B4).
- The stages of W_8 sit on u (at least two), 2u (exactly two), c_f (at least two), and the rest of {1, n_1, n_2}. ∎

**Count for (Z), b_1 ≠ 0.** Unknowns u, n_1, n_2; three quadrature equations; one more equation is needed. This is the situation of (Xaκ4).

### 3.4 Proposition 94B: the row test for t ∈ {8, 9, 10}

**Transport [SKETCH; to be refereed].** dim E_5 = 12 − dim N_5 = 10 and dim D_5 = 5 (31A, 42B). So exactly one polynomial of degree ≤ 5 is a defect, and it is c·D(c). At stage 12, D(1) ≠ 0 while η and 1_T vanish, so D_5 = span(1_T, η, cη, c²η, cD(c)). This is the T = {2} form with e_2 → 1_T and q → η. On stages below t, 1_T restricts to e_2 and η_i = a_i2. So every relation used in 80.1, 85.1 and 81.1(b), (c) for rows 3 to 7 holds here verbatim when t ≥ 8. I could not see those proofs, and I assume that they use only such relations.

**Reduction [PROOF, given the transport].** Let t ≥ 8 in (Z) with b_1 ≠ 0. Then 5 is the twin (27A), and stages 6, 7 are weighted and sit in {u, 1, n_1, n_2}.
- Row 6 of (E_0): Y_6 = P(c_6), with Y = xη and P = t² − t³/(2u). If c_6 = u, then η_6 = η_3, against 94.1(d). So c_6 ∈ {1, n_1, n_2} and f = 6.
- Row 7 of (E2): a_76(c_6 − c_7)π(c_6) = 0.
  - If a_76 = 0, then Y_7 = P(c_7). So c_7 ≠ u and c_7 ≠ c_6, again by 94.1(d). By 81.1(c), Θ vanishes at 0, u, 2u, c_6, c_7. This is **test (II)**: H, t(t − 2u) and (t − c_6)(t − c_7) are linearly dependent, with H = Θ_0/(t(t − u)(t − 2u)).
  - If a_76 ≠ 0, then c_7 = c_6 =: y. This is **test (I)**: 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²) (38C, 80A).
- So one of six conditions must hold on the node set: (I) at y ∈ {n_1, n_2, 1}, or (II) for {n_1, n_2}, {n_1, 1}, {n_2, 1}. ∎

By Appendix 4, CE and CG found that (I) at n_1, n_2 and (II) for {n_1, n_2} fail at both real node sets. The three conditions with node 1 could not occur in (Xaκ4) and are new.

### 3.5 The residuals

- **(XT-low).** Branch (Z), b_1 ≠ 0, t ∈ {5, 6, 7}. Steps 1 to 5 hold, so the node set is one of the two real sets. For t ∈ {5, 6}, x = 2u, and for t = 5 the twin is a stage j ≥ 6. The rows need the equations of row t.
- **(XT-S).** κ = 0 and x = 2u.
  - For t ≥ 6: Δ_2 = d(e_2 − e_t) + d′(e_4 − e_5) with d′ ≠ 0, and the six stages of W_8 ∖ {4, 5} are alone with μ_i = m_0/Π_7′(c_i).
  - (R) reads δÛ_a(c_i) + (α + βc_i)η_i = 0 on them.
  - Δ_2·η = 0 and Δ_2·η² = 0 give η_t = η_4 + η_5 and d·η_t = d′(η_4 − η_5).
  - No count yet.

## 4. Computations to run

**Script CT (session 94): algebra of 94.2 and 94A, and the decision of branch (Z) with b_1 ≠ 0 and t ≥ 8 (94B).**

*Purpose.*
- Part A checks the kernel facts of 94.2, the resultant of Step 4, and Θ_0.
- Part B forms the six-node determinant, compares it with CD's sextic, checks that Û_a is automatically proportional to (t − 1)(t − u)(t² − st + p) on its roots (B4), and applies the six tests of 94B.

*Confirms.* B5 prints PASS: no admissible real node set passes any of the six tests. If the four gcds are constant, the verdict is exact throughout.

*Refutes.* A SURVIVES line is a candidate node set for Z′ = T with t ≥ 8. The next step would be rows 8 to 11 and the columns. A FAIL of B1 or B4 means that 94A Step 5 is wrong.

*Expected time.* Under one minute.

```python
import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, t, s, p = sp.symbols('u t s p'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x_, y_): return sum((2*k + 1)*sp.legendre(k, 2*x_ - 1)*sp.legendre(k, 2*y_ - 1) for k in range(5))
def Uh(z, n): return sp.expand(K4(z, n) - 79380*D(1 - n)*D(z))
a = 2*u
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
z0 = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part A: identities of 94.2 and 94A
Ua = Uh(t, a)
out("A1 K4(t,0) = 630 D(t); K4(1,s) = 630 D(1-s); Uh_a(1) = 0; Uh_a(0) = 630 D(2u) - 3150 D(1-2u)",
    sp.expand(K4(t, 0) - 630*D(t)) == 0 and sp.expand(K4(1, u) - 630*D(1 - u)) == 0
    and sp.expand(Ua.subs(t, 1)) == 0
    and sp.expand(Ua.subs(t, 0) - 630*D(a) + 3150*D(1 - a)) == 0)
out("A2 int Uh_a t^k = (2u)^k - 126 D(1-2u)[k = 0], k = 0..4",
    all(sp.expand(I01(Ua*t**k) - a**k + (126*D(1 - a) if k == 0 else 0)) == 0 for k in range(5)))
res = sp.resultant(sp.Poly(126*D(t), t), sp.Poly(sp.expand(126*D(2*t - 1)), t))
print("    Res(126 D(t), 126 D(2t-1)) =", res, flush=True)
out("A3 Res(D(t), D(2t-1)) != 0 (Step 4: b_1 = 0 impossible)", res != 0)
nu = 2*u**4/(15*D(a)); lam_u = R(7, 30)*u**2 + 2*nu*D(u)/u**2
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3; P = t**2 - t**3/(2*u)
Th0 = G1 + nu*t*D(t) + (t - a)*lam_u*P
H = sp.cancel(sp.together(Th0/(t*(t - u)*(t - a)))); Hn, Hd = sp.fraction(H)
out("A4 Theta_0 vanishes at 0, u, 2u; H is a quadratic in t",
    all(z0(Th0.subs(t, v)) for v in (0, u, a)) and sp.Poly(Hn, t).degree() == 2 and not Hd.has(t))

# ---- Part B: node sets and the six tests
def co3(e):
    cs = sp.Poly(sp.expand(e), t).all_coeffs()
    return [sp.Integer(0)]*(3 - len(cs)) + cs
W = t*(t - 1)*(t - u)*(t - a)
m = [sp.expand(I01(W*t**k)) for k in range(5)]
detp = sp.Poly(sp.expand(sp.Matrix(3, 3, lambda k, i: m[k + 2 - i]).det()), u)
def strip(Pp):
    for f in (sp.Poly(u, u), sp.Poly(u - 1, u), sp.Poly(2*u - 1, u)):
        while Pp.degree() > 0:
            q_, r_ = sp.div(Pp, f)
            if r_.is_zero: Pp = q_
            else: break
    return Pp
Rp = strip(detp)
SCD = sp.Poly(4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5, u)
print("    six-node determinant:", sp.factor(detp.as_expr()), flush=True)
out("B1 determinant, stripped of u, u-1, 2u-1, is CD's sextic up to a constant",
    Rp.degree() == 6 and sp.rem(SCD, Rp).is_zero)
dd = sp.expand(m[0]*m[2] - m[1]**2)
s0 = sp.cancel((m[0]*m[3] - m[1]*m[2])/dd); p0 = sp.cancel((m[1]*m[3] - m[2]**2)/dd)
def npoly(e):
    n_, d_ = sp.fraction(sp.cancel(sp.together(e)))
    return sp.Poly(sp.expand(n_), u), sp.Poly(sp.expand(d_), u)
def gdeg(Pp): return -1 if Pp.is_zero else sp.gcd(Pp, Rp).degree()
out("B2 s, p well defined on the sextic (2x2 minor coprime to it); D(2u) coprime to it",
    gdeg(sp.Poly(dd, u)) == 0 and gdeg(sp.Poly(sp.expand(126*D(a)), u)) == 0)
out("B3 s, p satisfy the first two orthogonality equations identically",
    z0(m[2] - s0*m[1] + p0*m[0]) and z0(m[3] - s0*m[2] + p0*m[1]))
lead = sp.Poly(Ua, t).LC()
diff = sp.Poly(sp.expand(Ua - lead*(t - 1)*(t - u)*(t**2 - s*t + p)), t)
okB4 = all(sp.rem(npoly(cf.subs({s: s0, p: p0}))[0], Rp).is_zero for cf in diff.all_coeffs())
out("B4 on the sextic, Uh_a = lead (t-1)(t-u)(t^2 - s t + p): Steps 2, 3 add no equation", okB4)

F = sp.expand(8*u**4*D(t) - D(a)*t**2*(3*t**2 - 15*u*t + 20*u**2))
quad = t**2 - s*t + p
Hrow = co3(Hn)
gt = sp.expand(Hn.subs(t, 1)*t*(t - a) - Hn*(1 - a))
gtil = sp.cancel(gt/(t - 1))
tests = {
 "(I) at n_1 or n_2": sp.resultant(F, quad, t),
 "(I) at node 1": F.subs(t, 1),
 "(II) for {n_1, n_2}": sp.Matrix([Hrow, [1, -a, 0], [1, -s, p]]).det(),
 "(II) for {n_i, 1}": sp.resultant(sp.expand(gtil), quad, t),
}
exact = sp.Poly(gtil, t).degree() >= 1 if gtil.has(t) else False
und = 0
for name, e in tests.items():
    n_, d_ = npoly(sp.sympify(e).subs({s: s0, p: p0}))
    g1 = gdeg(n_); g2 = gdeg(d_)
    print("    test", name, ": degree of gcd(numerator, sextic) =", g1,
          "; denominator coprime:", g2 == 0, flush=True)
    if g1 == -1: und += 1
    if g1 != 0 or g2 != 0: exact = False

tol = sp.Float('1e-40', 70); surv = 0; nsets = 0
for r in Rp.real_roots():
    u0 = sp.N(r, 80)
    sv = sp.N(s0.subs(u, u0), 70); pv = sp.N(p0.subs(u, u0), 70)
    disc = sv**2 - 4*pv
    tag = "    u = " + str(sp.N(u0, 20))
    if disc <= tol:
        print(tag + " : not admissible (n_1, n_2 not real and distinct)", flush=True); continue
    n1 = (sv + sp.sqrt(disc))/2; n2 = (sv - sp.sqrt(disc))/2
    if (min(abs(n - v) for n in (n1, n2) for v in (0, u0, 2*u0, 1)) < tol
            or abs(u0) < tol or abs(2*u0 - 1) < tol or abs(u0 - 1) < tol):
        print(tag + " : not admissible (coincident nodes)", flush=True); continue
    nsets += 1
    print(tag + "  n_1 = " + str(sp.N(n1, 20)) + "  n_2 = " + str(sp.N(n2, 20)), flush=True)
    Hc = [sp.N(c_.subs(u, u0), 70) for c_ in Hrow]; sc = max(abs(c_) for c_ in Hc)
    vals = {}
    for nm, y in (("n_1", n1), ("n_2", n2), ("1", sp.Integer(1))):
        vals["(I) at " + nm] = sp.N(F.subs({u: u0, t: y}), 60)
    for nm, (y1, y2) in (("{n_1,n_2}", (n1, n2)), ("{n_1,1}", (n1, 1)), ("{n_2,1}", (n2, 1))):
        vals["(II) for " + nm] = sp.N(sp.Matrix([Hc, [1, -2*u0, 0], [1, -(y1 + y2), y1*y2]]).det()/sc, 60)
    for k_, v_ in vals.items():
        hit = abs(v_) < tol
        surv += int(hit)
        print("       " + k_ + " : " + str(sp.N(v_, 12)) + ("   SURVIVES" if hit else ""), flush=True)
print("    admissible real node sets:", nsets, flush=True)
out("B5 branch (Z), b_1 != 0, t >= 8: no admissible node set passes any of the six tests",
    surv == 0 and und == 0)
if surv == 0 and und == 0:
    print("RESULT: Z' = T, branch (Z), b_1 != 0, t in {8,9,10} EMPTY ["
          + ("all gcds constant: exact throughout" if exact
             else "sextic and root isolation exact; test values at 60 digits") + "]", flush=True)
else:
    print("RESULT: NOT decided: survivors", surv, "; identically vanishing tests", und, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 95, 2026-12-16 11:49, 14 min -->

## 1. STATE

**Headline.** Nothing was run, and I was given no output of Scripts CH to CT. One new general tool, which closes a whole sub-leaf by hand.

- **R [CHECKED].** Session 94 (94.1, 94.2, 94A) stands, with three small gaps filled in section 2. 94B was not re-derived and is no longer needed.
- **Lemma 95.1 (deleting a zero-weight stage) [PROOF].** Any explicit method of order ≥ p. Let b_t = 0 and let ρ be a row with top at t.
  - (a) If ρ kills E_{p−3} and (bA)_t = 0, then stage t can be removed: A − (Ae_t)ρᵀ with stage t deleted is an explicit (s−1)-stage method of order ≥ p.
  - (b) The same if ρ kills only E_{p−4} and also (bCA)_t = (bAA)_t = 0.
  - (c) With no condition on column t if ρ kills E_{p−2}; and for any b_t if ρ kills E_{p−1}.

  This is Lemma 59.1's gauge move, one level lower, applied to a zero-weight stage instead of stage s.
- **Theorem 95A (zero-weight tops) [PROOF, given Butcher's bound: no 11-stage method of order 9].** For a 12-stage method of order 9:
  - (i) any c_12: N_8 = 0, and every nonzero row of N_7 has its top at a weighted stage;
  - (ii) with D(1): every nonzero row of N_6 has its top at a weighted stage. So top(Δ_2) is weighted, and no zero-weight stage agrees on E_6 with a combination of lower stages;
  - (iii) with D(1): a zero-weight stage t with Δ_2(t) = 0 is not the top of a row of N_5.
- **Corollary 95.2 [PROOF, given Butcher's bound].** Fang's Lemma 6 (no two equal rows, c_2 ≠ 0, b_12 ≠ 0) follows from 95.1(c). This is item H.
- **Theorem 95B [PROOF, given 13A, 49.1, 49A, the (α3) data].** Leaf L-α3Z, sub-leaf M = 0, **Z′ = T = supp τ = {2, t}, is empty.** Δ_2 kills 1_T∘E_4, so stages 2 and t agree on E_4. The frame 94.1 then forces Δ_2 = d(e_2 − e_t) with d ≠ 0. That is a row of N_6 with top at the zero-weight stage t, against 95A(ii).
  - Branches (Z) and (S) of 94A, the residuals (XT-low) and (XT-S), and Script CT as a decision all fall away. CT remains a check of 94A's algebra only.
- **Lead 95.3 [PROOF of the frame].** In any m = 1 leaf with T = {2, t} and Δ_2(t) ≠ 0: e_2 − e_t ∈ 𝒩 and Δ_2 = d(e_2 − e_t) + ρ, where ρ vanishes on T and sits on at most two node values with zero node sums. If b_t = 0, then ρ ≠ 0 and top(Δ_2) > t.
- **Script CU** tests 95.1 (a) and (b) exactly on small tableaux. Its outcome is unknown to me.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0 | reduced to scripts (CO, CP, CQ, CR, CS pending) | 89–93 |
| Z = {1,2}: generic (Z12-σ) | scripts CM, CN pending; finite σ grid-limited | 87A–89.1, 93A |
| **Z′ = T = {2,t}** | **empty: proof** | **94.1, 95A, 95B; Butcher's bound** |
| L-α3Z, M = 0, \|Z′\| = 4, 5, 6 | open: framed (49A–C; 95.3 where T = {2,t}) | 49A–C |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; only Theorem D's row and the 58A rows are empty; new: N_7 has weighted tops (95A(i)) | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.**
- External: Butcher's bound (already in the ledger). An in-project alternative for 95A(ii) exists: the reduced 11-stage method has D(1) and dim D_4 = 3, against "dim D_4 ≤ s − 9" (session 13's general-s form, which I cannot see).
- Cited and not visible to me: 13A; 49.1; 49A (η_12 = 0); the (α3) data (D_4 = span(1_T, η, cη), η_3η_4η_f ≠ 0 at three distinct nodes); 58.1 (Δ_2 ∈ N_6).
- 95B does not use 27A, dim N_5 = 2, the row equations, or any script.

**Agenda.**
- R: settled through session 94. Session 95 is unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F: unchanged, plus 95A(i).
- H: Fang's Lemma 6 is now proved from Butcher's bound.
- G: session 81's synthesis with 82's 3.4 and this table; reissue in sessions 99 and 100.

**Plan** (about 6 sessions left).
- 96: referee 95.1, 95A, 95B; M = 0 with |Z′| = 4, 5, 6, starting from 95.3 and 95A.
- 97: M = 1 with m = 1.
- 98: L-L2, L-K, L-M1m3 (counts, and 95A on zero-weight τ-stages).
- 99–100: G, including notes on F and H.
- 101: buffer.

**Where session 96 should start.**
1. Referee 95.1. Check hardest: the list of degree-(p−1) expressions in (a) and (b); explicitness of A − uρᵀ; that the deleted stage feeds nothing.
2. Referee 95B: d ≠ 0 (94.1(b)), and "rows of 𝒩 vanishing on Z′ = span(μ, cμ)".
3. |Z′| ≥ 4 with T = {2, t}: by 95.3, Δ_2 = dε + ρ. Use (c − x)ρ ∈ N_5, 49.1's rank on Z′, and 95A(iii) on the other zero-weight stages.
4. Look through the open leaves for rows of N_6 that are not of the form b∘w (pair differences, Δ_2, Δ_2A-type rows) and locate their tops.

```json
{"session": 95, "item": "R+E+H",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, Z' = T = supp tau = {2,t}: empty by hand proof (Theorem 95B), which supersedes branches (Z), (S), residuals (XT-low), (XT-S) and Script CT of session 94. Session 94 refereed: 94.1, 94.2, 94A stand (three small gaps filled); 94B not re-derived and no longer needed. New general tool, Lemma 95.1 (deleting a zero-weight stage; Lemma 59.1's gauge one level lower): if b_t = 0, (bA)_t = 0 and a row rho with top t annihilates E_{p-3}, then A - (A e_t) rho^T with stage t deleted is an explicit (s-1)-stage method of order >= p; variants for E_{p-4} with (bCA)_t = (bAA)_t = 0, for E_{p-2} with no column condition, and for E_{p-1} with any weight. Theorem 95A (given Butcher's bound, no 11-stage method of order 9): for 12 stages and order 9, N_8 = 0 and N_7 has weighted tops (any c_12); with D(1) every nonzero row of N_6 has its top at a weighted stage, so top(Delta_2) is weighted and no zero-weight stage agrees on E_6 with a combination of lower stages. Corollary: Fang's Lemma 6 follows from Butcher's bound. Proof of 95B: tau is a multiple of 1_T, Delta_2 kills 1_T*E_4, so e_2 - e_t lies in N; with N = span(mu, c mu, Delta_2) this forces Delta_2 = d(e_2 - e_t), d != 0, a row of N_6 with zero-weight top. Lead 95.3 for T = {2,t} inside larger Z'. Script CU tests 95.1 exactly on small tableaux (outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited); |Z'| = 4..6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 94", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite-sigma (Z12-sigma) grid-limited); Z' = T empty (95B); open: |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C); new: N_7 has weighted tops (95A)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 8, five excluded rows (58A) and now Fang's Lemma 6 (95.2, from Butcher's bound) proved; M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 95.1, 95A, 95B; then M = 0 with |Z'| = 4, 5, 6 from 95.3 and 95A",
 "all_settled": false}
```

## 2. Check of the previous session

**94.1 [CHECKED].**
- (a): rank(𝒩|_{Z′}) = 2 − 3 + 2 = 1 (49.1; κ_4 vanishes on Z′). μ and cμ lie in 𝒩 and vanish on Z′, so the rows of 𝒩 vanishing on Z′ are exactly span(μ, cμ).
- (b): d ≠ 0 needs less than session 94 used. If Δ_2 vanished on Z′, then Δ_2, cΔ_2, c²Δ_2 ∈ span(μ, cμ) with μ on three nodes, which forces Δ_2 = 0. No use of dim N_5 = 2.
- (c), (d), (e): correct. (d) with i = 1 also shows that no stage off T ∪ {12} other than stage 1 has node 0 and η = 0.

**94.2 [CHECKED].** Independence, γ = 0, ε = 126·δ·D(1 − 2u), 79380 = 126·630 and Û_a(0) are right.
- *Gap filled:* Λ_12 = 0 needs j ≠ 12. In branch (Z) the partner has μ_j ≠ 0, so j ≤ 11. Then 2u ≠ 1, because stage 12 would be a third weighted stage at 2u with Û_a(1) = 0 ≠ Û_a(2u).

**94A [CHECKED], Steps 1 to 5.**
- *Gap filled (Step 5):* "the six nodes carry a degree-8 rule" assumes that all six node totals are nonzero. If one vanishes, a five-node rule remains. With 0 and 1 present, the node polynomial is tD and D(1) ≠ 0. Without 0, it is the right Radau rule with nodes u and 2u (CD's resultant). Without 1, it is the left Radau rule with u and 2u (BM's resultant). All three are excluded.
- *Gap filled (Step 4):* u = 1 would need D(−1) = 0, which is false.

**94B.** Not re-derived. It depends on a transport of 80.1 that I cannot see, and Theorem 95B makes it unnecessary.

**One missed consequence (the seed of this session).** In 3.5 session 94 used Δ_2·η = Δ_2·η² = 0 and got η_t = η_4 + η_5 ≠ 0. But 1_T∘η = η_t·e_t lies in E_5, so Δ_2 gives d·η_t = 0. Hence η_t = 0 and (XT-S) with t ≥ 6 was already contradictory. The same pairing with all of E_4 gives Theorem 95B.

## 3. Work

### 3.0 Notation

- An expression of degree d ≥ 1 is a product of *primes* Aψ whose degrees add up to d (c = A·1 is the prime of degree 1).
- top(ρ) is the largest index with ρ ≠ 0. N_j = Ann(E_j).
- For a matrix B, φ^B denotes the expression φ built with B in place of A.

### 3.1 Lemma 95.1 (deleting a zero-weight stage) [PROOF]

Let (A, b) be explicit with s stages and order ≥ p. Let ρ be a row with top t, ρ_t = 1, ρ·1 = 0. Put u = Ae_t (column t) and B = A − uρᵀ.

**Three facts.**
- B is strictly lower triangular: u_i ρ_j ≠ 0 needs i > t ≥ j.
- B·1 = c.
- Be_t = 0.

**(a)** Let b_t = 0, ρ ∈ N_{p−3} and b·u = 0. Then b·φ^B = b·φ for every expression of degree ≤ p − 1.

*Proof.*
- Bψ = Aψ − (ρ·ψ)u, so by induction φ^B = φ for degree ≤ p − 2.
- A non-prime expression of degree p − 1 is a product of primes of degree ≤ p − 2, so it is unchanged.
- A prime Aχ with deg χ = p − 1 − 1 = p − 2 has χ^B = χ, so (Aχ)^B = Aχ − (ρ·χ)u, and b·u = 0. ∎

**(b)** Let b_t = 0, ρ ∈ N_{p−4} and b·u = (b∘c)·u = (bA)·u = 0. Then the same conclusion holds.

*Proof.*
- φ^B = φ for degree ≤ p − 3.
- Degree p − 2: a prime Aψ (deg ψ = p − 3) becomes Aψ − (ρ·ψ)u. Non-primes are unchanged. b·u = 0.
- Degree p − 1, three types:
  - products of primes of degree ≤ p − 3: unchanged;
  - c∘Aψ with deg ψ = p − 3: the change is −(ρ·ψ)·c∘u, and (b∘c)·u = 0;
  - a prime Aχ with deg χ = p − 2: χ^B = χ − εu, with ε = ρ·ψ if χ = Aψ and ε = 0 otherwise. Then (Aχ)^B = Aχ − ε·Au − (ρ·χ^B)·u, and b·Au = (bA)·u = 0, b·u = 0. ∎

**(c)** If b_t = 0 and ρ ∈ N_{p−2}, the conclusion holds with no condition on u: every expression of degree ≤ p − 1 is unchanged. If ρ ∈ N_{p−1} and b_t is arbitrary, it holds with the weights b − b_t·ρ.

**Deletion.** In (B, b), or (B, b − b_tρ), column t is zero and the weight at t is zero. So stage t feeds nothing, and the expression vectors of the tableau without stage t are the restrictions. The result is an explicit (s − 1)-stage method of order ≥ p. Under D(1), b·u = (bA)_t = b_t(1 − c_t) = 0. Also (b∘c)·u = Δ_2(t), and (bA)·u = (b∘(1 − c))·u = −Δ_2(t).

### 3.2 Theorem 95A and Corollary 95.2 [PROOF, given Butcher's bound]

Let (A, b) have 12 stages and order 9. An 11-stage explicit method of order 9 does not exist (Butcher 1985, as quoted in the brief). So by 95.1 with p = 9:

- **(i)** N_8 = 0 (95.1(c), second part), and no nonzero row of N_7 has its top at a zero-weight stage (first part). No D(1) is needed.
- **(ii)** With D(1): no nonzero row of N_6 has its top at a zero-weight stage (95.1(a)). In particular:
  - top(Δ_2) is a weighted stage;
  - if b_t = 0, the point functional of stage t on E_6 is not a combination of those of stages 1 to t − 1. So no zero-weight stage is a copy on E_6 of a lower stage.
- **(iii)** With D(1): if b_t = 0 and Δ_2(t) = 0, no row of N_5 has top t (95.1(b)).

**Corollary 95.2 (Fang's Lemma 6).**
- Two equal rows i < t have equal values of every prime, so e_t − e_i ∈ N_8 = 0, which is absurd.
- c_2 = 0 gives e_2 − e_1 ∈ N_8.
- b_12 = 0: stage 12 has zero weight and an empty column, so it can be deleted. ∎

**Remarks.**
- In 76.2 the zero-weight copy e of the weighted stage g must lie below g; this now follows from (ii) directly.
- **[SKETCH]** A level-4 version should hold when also Δ_3(t) = (Δ_2A)(t) = ((b∘τ)A)(t) = 0. I have not written out all types of degree-8 expressions; do not use it yet.
- At 13 stages the lemma is a possible mechanism, not an obstruction: a 13-stage method of order 9 with D(1) and a row of N_6 with zero-weight top would yield a 12-stage method. The stored 13-stage sets have dim E_6 = 12, so N_6 = span(Δ_2). In the project's family the zero weights are stages 2, 3, 4, which cannot be top(Δ_2). No candidate arises from the stored data.

### 3.3 Theorem 95B: Z′ = T = {2, t} is empty [PROOF, given the cited facts]

**Setting** (as in session 94's 3.0): D(1), c_12 = 1, dim 𝒩 = 3, shape (α3), T = supp τ = {2, t}, b_2 = b_t = 0, η = A·1_T, μ = b∘η ∈ 𝒩, x = c_2. μ is nonzero at stages 3, 4, f, which sit on three distinct nodes.

**Step 1.** τ is supported on T and lies in D_4 = span(1_T, η, cη). At stages 3 and 4 (nodes u ≠ 2u, η ≠ 0) the η-part must vanish, so τ = τ_2·1_T and 1_T ∈ E_2.

**Step 2.** For v ∈ E_4 the vector 1_T∘v lies in E_6, and Δ_2 kills E_6 (58.1). With d = Δ_2(2) = −Δ_2(t) ≠ 0 (94.1(b)):

  0 = Δ_2·(1_T∘v) = d(v_2 − v_t).

So ε := e_2 − e_t kills E_4. It vanishes at stage 12, so ε ∈ 𝒩. (For v = η this gives η_t = 0.)

**Step 3.** Put ρ = Δ_2 − dε. Then ρ, cρ = cΔ_2 − xdε and c²ρ = c²Δ_2 − x²dε lie in 𝒩, because c^kΔ_2 ∈ N_{6−k} vanishes at stage 12. All three vanish on Z′. By 94.1(a) they lie in span(μ, cμ).
- Write ρ = (α + βc)μ. Since μ, cμ, c²μ are independent (three nodes), cρ ∈ span(μ, cμ) gives β = 0.
- Then c²ρ = αc²μ gives α = 0.

So **Δ_2 = d(e_2 − e_t)**.

**Step 4.** Δ_2 is a nonzero row of N_6 with top t and b_t = 0. This contradicts Theorem 95A(ii). ∎

Explicitly: stages 2 and t agree on E_6, so adding column t of A to column 2 and deleting stage t gives an explicit 11-stage method with D(1) and order 9.

**What the proof does not use.** b_1, the value of t, κ, 27A, dim N_5 = 2, any row equation, any script.

### 3.4 Lead 95.3: T = {2, t} in other leaves [PROOF of the frame]

Let D(1) hold, dim 𝒩 = 3, m = 1 with τ = τ_2·1_T and T = {2, t} (any weights, any Z′). Then Δ_2(2) + Δ_2(t) = 0. Suppose d = Δ_2(2) ≠ 0.

- Step 2 above gives ε = e_2 − e_t ∈ 𝒩.
- ρ = Δ_2 − dε, cρ, c²ρ lie in 𝒩 and vanish on T, while ε does not. So dim span(ρ, cρ, c²ρ) ≤ 2, and ρ sits on at most two node values.
- ρ kills 1 and c, so its node sums vanish.
- (c − x)ρ = (c − x)Δ_2 ∈ N_5.
- If b_t = 0, then ρ ≠ 0 and top(Δ_2) = top(ρ) > t is weighted (95A(ii)).

This is where the sub-cases T = {2, t} of M = 0 with |Z′| = 4, 5, 6 should start. The case d = 0 (Δ_2 vanishing on T) is separate.

**For the case c_12 ≠ 1 (item F).** 95A(i) holds there. δ = Δ_1 is defined modulo rows of N_7 vanishing at stage 12 (59C(d)); every such row has a weighted top.

## 4. Computations to run

**Script CU (session 95): exact test of Lemma 95.1 (a) and (b).**

*Purpose.* The lemma says that the elementary weights of order ≤ p are the same for a tableau and for its reduction A − uρᵀ. The script builds the situation in reverse. From a base method of order p it inserts a zero-weight stage t with an arbitrary row, chooses ρ so that it kills E_{p−3} (level a) or E_{p−4} (level b), and fills column t subject to b·u = 0 (level a) or b·u = (b∘c)·u = (bA)·u = 0 (level b). It then checks by all trees that the larger tableau still has order p.
- Bases: RK4 (p = 4), Nyström's and Fehlberg's six-stage methods of order 5, coefficients from memory.
- A base whose order check fails is reported as SKIP, not as FAIL.
- A control violates ρ·c = 0 and reports whether the order breaks. This line is informational.

*Confirms.* ALL PASS, with at least the RK4 block and one order-5 block not skipped.

*Refutes.* A FAIL on an "unfolded tableau has order p" line means that Lemma 95.1 is wrong as stated. Theorems 95A and 95B would then fall.

*Not tested.* The theorems themselves: no 12-stage data exist.

*Expected time.* A few seconds.

```python
import sympy as sp, random
x = sp.Symbol('x'); R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

def expressions(A, n, maxdeg):
    one = sp.ones(n, 1)
    full = {0: [(one, sp.Integer(1))]}; primes = {}
    for d in range(1, maxdeg + 1):
        primes[d] = [(A*v, sp.integrate(P, x)) for (v, P) in full[d - 1]]
        res = []
        def rec(rem, kmax, imax, vec, pol):
            if rem == 0:
                res.append((vec, pol)); return
            for k in range(min(rem, kmax), 0, -1):
                lim = imax if k == kmax else len(primes[k]) - 1
                for i in range(lim, -1, -1):
                    w, Q = primes[k][i]
                    rec(rem - k, k, i, vec.multiply_elementwise(w), sp.expand(pol*Q))
        rec(d, d, len(primes[d]) - 1, one, sp.Integer(1))
        full[d] = res
    return full

def order_ok(A, b, n, p):
    full = expressions(A, n, p - 1)
    return all((b.T*v)[0] == sp.integrate(P, (x, 0, 1)) for d in range(p) for (v, P) in full[d])

def mk(rows, b):
    n = len(b); A = sp.zeros(n, n)
    for i, r in enumerate(rows):
        for j, v in enumerate(r): A[i + 1, j] = R(v)
    return A, sp.Matrix([R(v) for v in b])

def unfold(A0, b0, p, t, level, seed):
    s = A0.shape[0]; T = t - 1; rnd = random.Random(seed)
    r = [R(rnd.randint(1, 5), rnd.randint(2, 7)) for _ in range(T)]
    At = sp.zeros(t, t)
    for i in range(T):
        for j in range(i): At[i, j] = A0[i, j]
    for j in range(T): At[T, j] = r[j]
    jd = p - 3 if level == 'a' else p - 4
    full = expressions(At, t, jd)
    vecs = [v for d in range(jd + 1) for (v, P) in full[d]]
    lam = sp.symbols('l0:%d' % T)
    sol = sp.linsolve([sum(lam[j]*v[j] for j in range(T)) - v[T] for v in vecs], lam)
    if sol == sp.EmptySet: return None
    lamv = [e.subs({l: 0 for l in lam}) for e in list(sol)[0]]
    c0 = A0*sp.ones(s, 1); bA = (b0.T*A0)
    conds = [[b0[i] for i in range(T, s)]]
    if level == 'b':
        conds += [[b0[i]*c0[i] for i in range(T, s)], [bA[i] for i in range(T, s)]]
    ns = sp.Matrix(conds).nullspace()
    if not ns: return None
    alpha = sum(ns[1:], ns[0])
    n = s + 1; A1 = sp.zeros(n, n); new = lambda j: j if j < T else j + 1
    for i in range(s):
        for j in range(i): A1[new(i), new(j)] = A0[i, j]
    for j in range(T): A1[T, j] = r[j]
    for k, i in enumerate(range(T, s)):
        A1[new(i), T] = alpha[k]
        for j in range(T): A1[new(i), j] -= lamv[j]*alpha[k]
    b1 = sp.zeros(n, 1)
    for i in range(s): b1[new(i)] = b0[i]
    rho = sp.zeros(n, 1); rho[T] = 1
    for j in range(T): rho[j] = -lamv[j]
    return A1, b1, rho, T, jd

ran = 0
def run(name, A0, b0, p, t, level, seed=1):
    global ran
    s = A0.shape[0]
    if not order_ok(A0, b0, s, p):
        print("SKIP " + name + ": base tableau fails order %d (coefficients mistyped?)" % p, flush=True); return
    U = unfold(A0, b0, p, t, level, seed)
    if U is None:
        print("SKIP " + name + ": no nontrivial unfolding", flush=True); return
    A1, b1, rho, T, jd = U; n = s + 1; ran += 1
    E = expressions(A1, n, jd)
    out(name + ": rho kills E_%d, top at the zero-weight stage, column nonzero" % jd,
        all((rho.T*v)[0] == 0 for d in range(jd + 1) for (v, P) in E[d])
        and b1[T] == 0 and any(A1[i, T] != 0 for i in range(n)))
    out(name + ": unfolded %d-stage tableau has order %d" % (n, p), order_ok(A1, b1, n, p))
    u = A1[:, T]; B = A1 - u*rho.T; keep = [i for i in range(n) if i != T]
    out(name + ": A - u rho^T has empty column t and reduces to the base tableau",
        B.extract(keep, keep) == A0 and all(B[i, T] == 0 for i in range(n)))
    rho2 = rho.copy(); rho2[0] -= R(1, 3); rho2[1] += R(1, 3)
    broke = not order_ok(A1 + u*(rho2 - rho).T, b1, n, p)
    print("INFO " + name + ": control with rho.c != 0 " +
          ("loses order (as expected)" if broke else "keeps order (unexpected, look)"), flush=True)

cnt = [len(v) for v in expressions(sp.zeros(3, 3), 3, 4).values()]
out("tree counts for degrees 0..4 are 1, 1, 2, 4, 9", cnt == [1, 1, 2, 4, 9])

RK4 = mk([['1/2'], ['0', '1/2'], ['0', '0', '1']], ['1/6', '1/3', '1/3', '1/6'])
NYS = mk([['1/3'], ['4/25', '6/25'], ['1/4', '-3', '15/4'], ['2/27', '10/9', '-50/81', '8/81'],
          ['2/25', '12/25', '2/15', '8/75', '0']],
         ['23/192', '0', '125/192', '0', '-27/64', '125/192'])
FEH = mk([['1/4'], ['3/32', '9/32'], ['1932/2197', '-7200/2197', '7296/2197'],
          ['439/216', '-8', '3680/513', '-845/4104'],
          ['-8/27', '2', '-3544/2565', '1859/4104', '-11/40']],
         ['16/135', '0', '6656/12825', '28561/56430', '-9/50', '2/55'])

run("RK4, level (a), p = 4, new stage 3", RK4[0], RK4[1], 4, 3, 'a')
for nm, (A0, b0) in (("Nystrom", NYS), ("Fehlberg", FEH)):
    for seed in (1, 2):
        run(nm + ", level (a), p = 5, new stage 5, seed %d" % seed, A0, b0, 5, 5, 'a', seed)
        run(nm + ", level (b), p = 5, new stage 3, seed %d" % seed, A0, b0, 5, 3, 'b', seed)
out("at least the RK4 block and one order-5 block were actually run", ran >= 2)
print("blocks run:", ran, "(exact rational arithmetic throughout)", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 96, 2026-12-16 12:05, 15 min -->

## 1. STATE

**Headline.** Nothing was run, and I was given no output of Scripts CH to CU. Session 95 is refereed and stands. One general lemma is now proved in full, and the largest remaining sub-leaf of L-α3Z is framed but not closed.

- **R [CHECKED].** Lemma 95.1 (a), (b), (c), Theorem 95A, Corollary 95.2 and Theorem 95B stand.
- **Lemma 96.1 (deletion at depth j) [PROOF].** Any explicit method of order ≥ p. Let b_t = 0, and let ρ have top t and kill E_{p−2−j}, with 1 ≤ j ≤ p/2. If every context row r of degree ≤ j − 1 has (rA)_t = 0, stage t can be deleted without loss of order.
  - It contains 95.1 (a) and (b) as j = 1, 2.
  - It turns session 95's level-4 sketch into a proof (j = 3).
  - It needs no D(1).
- **Theorem 96A (the ladder) [PROOF, given Butcher's bound].** 12 stages, order 9, D(1), b_t = 0, σ = b∘τ.
  - (1) t is not the top of a row of N_6.
  - (2) If Δ_2(t) = 0, t is not the top of a row of N_5.
  - (3) If Δ_2(t) = Δ_3(t) = (Δ_2A)(t) = (σA)(t) = 0, t is not the top of a row of N_4.
  - Since Δ_3, Δ_2A, σA ∈ N_5: a zero-weight top of 𝒩 is a stage where N_5 is alive.
- **Proposition 96.2 [PROOF, given 13A, 49A, 49C, the (α3) data].** Frame of the sub-leaves M = 0, W_4 = 0 (|Z′| = 4, 5, 6).
  - General part: D_4 lives on Z′; R, the rows on U = {1..11} ∖ Z′ killing quartics, is exactly the set of rows of 𝒩 vanishing on Z′; dim R = 6 − |Z′|; 𝒩|_{Z′} = Ann_{Z′}(D_4).
  - Sub-leaf **(B4)**, |Z′| = 4: Z′ = {2, 3, 4, f}, T = {2}, and N_5 = R.
    - The seven stages of U sit on exactly five node values, and stages of U at one node agree on E_5.
    - No stage of U has node 1. The weighted nodes form a six-node rule, or the right Radau rule.
    - Δ_φ ∈ R for every quadratic φ.
    - f ≤ 8, and stage 11 shares its node with a lower stage of U.
    - If stage 10 is alone at its node, c_11 = (1 + 2c_10)/3.
  - This is the frame that session 43's verdict states for L-W4 with z = 4, with the τ-stages replaced by {2, 3, 4, f}.
- **Proposition 96.3 [PROOF, given 49.1, 49A, 49C, 95A].** Sub-leaf **(A4-T)**: M = 0, dim W_4 = 1, Z′ = {2, t, g_1, g_2} with T = {2, t}. Then Δ_2 = d(e_2 − e_t) + αμ with α ≠ 0, and μ = b∘η sits on weighted stages of one node γ with zero sum. If d ≠ 0, stages 2 and t agree on E_5. Not closed.
- **Script CV** tests Lemma 96.1 exactly for j = 1, 2, 3. Its outcome is unknown to me.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0 | reduced to scripts (CO–CS pending) | 89–93 |
| Z = {1,2}: generic (Z12-σ) | CM, CN pending; finite σ grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| **\|Z′\| = 4, W_4 = 0 (B4)** | **open: framed (96.2); same frame as L-W4, z = 4** | 96.2 |
| **\|Z′\| = 4, dim W_4 = 1, T = {2,t} (A4-T)** | **open: framed (96.3)** | 96.3 |
| \|Z′\| = 4, dim W_4 = 1, T = {2}; \|Z′\| = 5, 6 | open: 49C and 96.2 (general part) only | 49C, 96.2 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty; N_7 has weighted tops (95A(i)) | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure. (B4) is the 12-stage counterpart of the known 13-stage families with zero weights at stages 2, 3, 4, and it is the place to watch.

**Resting on.**
- External: Butcher's bound, for 96A and for 96.3's α ≠ 0.
- Cited and not visible to me: 13A; 49A (dim N_5 = 2, η_12 = 0, μ ∈ N_5); 49C (which stages have zero weight); the (α3) data; 58.1.
- 96.2 does not use 27A. Its use of 49.1 is replaced by a direct argument.

**Agenda.**
- R: settled through session 95. Session 96 is unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F: unchanged. Lemma 96.1 holds without D(1), with the general context rows.
- H: unchanged since session 95.
- G: session 81's synthesis with 82's 3.4 and this table. Reissue in sessions 99 and 100.

**Plan** (about 5 sessions left).
- 97: (B4) columns.
- 98: M = 1 with m = 1, and counts for L-L2, L-K, L-M1m3, using 96A on zero-weight τ-stages.
- 99–100: G in full.
- 101: buffer.

**Where session 97 should start, (B4).**
1. Referee 96.1 (the "at most one changed prime" step) and 96.2 (b), (c), (e).
2. U has class sizes (3,1,1,1,1) or (2,2,1,1,1), with stage 1 in the class at node 0 and stage 11 in a class of size ≥ 2. Let j be the partner of stage 11. Then ε = e_11 − e_j ∈ N_5 and k = a_11 − a_j ∈ 𝒩.
3. Write Δ_φ = Φ(φ)θ̃ + R-part for cubics, where Φ kills P_2. A weighted stage i alone at its node gives Σ_{t>i} b_t a_ti δ_{c_t} − b_i I_{c_i} = θ̃_iΦ. Two such stages with only the nodes c_11 and 1 above them contradict det(δ_w, δ_1, I_w, I_y) ≠ 0 (Script AS).
4. Fold each class (the method of Theorem 56A) and run the two-column argument of 44A and 45.1. Their verdict lines say that they use stages 8 to 12 only, but I cannot see their proofs, so re-prove them. Expect the Radau relation c_11 = (1 + 2c_10)/3 and a finite list of six-node rules, as in BG and BI.

```json
{"session": 96, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaves M = 0 with |Z'| = 4, 5, 6: framed, not closed. Session 95 refereed: 95.1, 95A, 95.2, 95B stand. New Lemma 96.1 (deletion at depth j, hand proof, any s, no D(1)): if b_t = 0, rho has top t and kills E_{p-2-j} (1 <= j <= p/2), and (rA)_t = 0 for every context row r of degree <= j-1, then stage t can be deleted without loss of order; it contains 95.1(a),(b) and proves session 95's level-4 sketch. Theorem 96A (12 stages, order 9, D(1), given Butcher's bound): a zero-weight stage t is not the top of a row of N_6; not of N_5 if Delta_2(t) = 0; not of N_4 if Delta_2, Delta_3, Delta_2 A and (b*tau)A vanish at t; so a zero-weight top of N_4 is a stage where N_5 is alive. Proposition 96.2 (frame of W_4 = 0): D_4 lives on Z', the rows R on U = {1..11} minus Z' killing quartics are the rows of N_4^0 vanishing on Z', dim R = 6 - |Z'|; for |Z'| = 4 (sub-leaf (B4)): Z' = {2,3,4,f}, T = {2}, N_5 = R, the seven stages of U sit on exactly five node values and agree on E_5 within a node, no weighted stage below 12 at node 1, Delta_phi in R for quadratics, f <= 8, stage 11 shares its node with a lower stage, and a lone stage 10 forces c_11 = (1 + 2 c_10)/3; this is the frame of L-W4 with z = 4 (sessions 43-44), whose column argument should transfer but must be re-proved. Proposition 96.3 (sub-leaf (A4-T): dim W_4 = 1, Z' = {2,t,g_1,g_2}, T = {2,t}): Delta_2 = d(e_2 - e_t) + alpha mu with alpha != 0, mu on one weighted node with zero sum; if d != 0 stages 2 and t agree on E_5. Script CV tests 96.1 exactly for j = 1, 2, 3 (outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited); (B4), (A4-T), |Z'| = 4 with dim W_4 = 1 and T = {2}, |Z'| = 5, 6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 95", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty (95B); (B4) and (A4-T) framed (96.2, 96.3); open: rest of |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C, 95A(i)); Lemma 96.1 available without D(1)", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: (B4) columns (classes of U, fold, two-column argument re-proved); then M = 1 with m = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 95.1 [CHECKED].**
- B = A − uρᵀ is strictly lower triangular, because u_iρ_j ≠ 0 needs i > t ≥ j. Also B·1 = c and Be_t = 0.
- (a) and (b): the lists of degree-(p−1) expressions are complete. Two changed primes in one product would need degree ≥ 2(p − 2), which is more than p − 1.
- One step is used silently in (b): ρ·χ^B = ρ·χ. It holds because χ^B − χ is a multiple of u, and u vanishes on stages ≤ t.
- (c), second part: with the weights b − b_tρ the new weight at t is zero, and b·φ is unchanged because ρ kills E_{p−1}.
- Deletion: column t of B is zero and the weight at t is zero, so the remaining stages form an explicit tableau with the same row sums and the same b·φ.

Lemma 96.1 below re-proves (a) and (b) by one induction.

**Theorem 95A, Corollary 95.2 [CHECKED].** Under D(1), (bA)_t = b_t(1 − c_t) = 0, (b∘c)·u = Δ_2(t) and (bA)·u = −Δ_2(t). The three parts of 95.2 are right.

**Theorem 95B [CHECKED].**
- Step 1: τ ∈ D_4 = span(1_T, η, cη) vanishes at stages 3 and 4, where η ≠ 0 at the nodes u ≠ 2u. So the η-part is zero.
- Step 2: 1_T∘E_4 ⊂ E_6, and Δ_2(2) + Δ_2(t) = 0 from v = 1.
- d ≠ 0: the rows of 𝒩 vanishing on Z′ are span(μ, cμ) (rank 1 on Z′ by 49.1). Here μ and cμ lie in 𝒩 because η∘c^k∘E_4 has degree ≤ 8 and η_12 = 0. A Δ_2 inside that span would be zero.
- Step 3: c_t = x, so c^kρ = c^kΔ_2 − x^k dε.
- Step 4 is 95A(ii).

No error. Lead 95.3 is also correct.

## 3. Work

### 3.1 Lemma 96.1 (deletion at depth j) [PROOF]

**Setting.** (A, b) is explicit with s stages. ρ is a row with top t, ρ_t = 1 and ρ ∈ N_k for some k ≥ 0. Put u = Ae_t and B = A − uρᵀ, so that Bv = Av − (ρ·v)u.

**Context rows.** 𝓡_0 = ℝb. 𝓡_m is spanned by the rows r∘w (r ∈ 𝓡_{m−d}, w an expression of degree d ≤ m) and r′A (r′ ∈ 𝓡_{m−1}).

**Dual spaces.** 𝒰_m = 0 for m < 0. For m ≥ 0 the 𝒰_m are the smallest increasing spaces with u ∈ 𝒰_0, w∘𝒰_m ⊂ 𝒰_{m+deg w} and A𝒰_m ⊂ 𝒰_{m+1}.

- (F1) Every vector of 𝒰_m vanishes on stages ≤ t, so ρ·𝒰_m = 0.
- (F2) b·𝒰_m = 0 if and only if r·u = 0 for all r ∈ 𝓡_m. This follows from b·(w∘v) = (b∘w)·v and b·(Av) = (bA)·v by induction.

**Claim.** For every expression φ of degree d ≤ 2k + 3: φ^B − φ ∈ 𝒰_{d−k−2}.

*Proof, by induction on d.*
- *A prime Aχ.* Put δ = χ^B − χ ∈ 𝒰_{d−k−3}. Then (Aχ)^B = Bχ^B = Aχ + Aδ − (ρ·χ)u, using (F1). Aδ ∈ 𝒰_{d−k−2}. If d − 1 ≤ k then ρ·χ = 0. Otherwise d − k − 2 ≥ 0 and u ∈ 𝒰_{d−k−2}.
- *A product of n ≥ 2 primes of degrees d_i.* A prime of degree ≤ k + 1 is unchanged, by the claim. Two primes of degree ≥ k + 2 would need d ≥ 2k + 4. So at most one prime changes, say by δ_1 ∈ 𝒰_{d_1−k−2}, and φ^B − φ = δ_1∘(the others) ∈ 𝒰_{d−k−2}. ∎

**Lemma 96.1.** Let 1 ≤ j ≤ k + 2 and r·u = 0 for all r ∈ 𝓡_{j−1}. Then b·φ^B = b·φ for every expression of degree ≤ k + 1 + j. Consequently:

> If (A, b) has order ≥ p, b_t = 0, ρ ∈ N_{p−2−j} has top t, 1 ≤ j ≤ p/2, and (rA)_t = 0 for all r ∈ 𝓡_{j−1}, then B with stage t deleted is an explicit (s−1)-stage method of order ≥ p.

*Proof.* Take k = p − 2 − j. Then j ≤ k + 2 and k + 1 + j = p − 1 ≤ 2k + 3. Apply the claim and (F2). Deletion is as in 95.1. ∎

**The conditions under D(1) with b_t = 0.** Write σ = b∘τ.
- 𝓡_1 = b∘P_1(c), because bA = b∘(1 − c).
- 𝓡_2 = b∘P_2(c) + ℝσ + ℝΔ_2, because b∘Ac = σ + b∘c²/2, (b∘c)A = Δ_2 + b∘(1 − c²)/2, and bAA is a combination of these.
- (b∘c^{r−1})A at stage t equals Δ_r(t).

| j | ρ kills (p = 9) | conditions at column t |
|---|---|---|
| 1 | E_6 | none |
| 2 | E_5 | Δ_2(t) = 0 |
| 3 | E_4 | Δ_2(t) = Δ_3(t) = (Δ_2A)(t) = (σA)(t) = 0 |

**[SKETCH]** j = 4 (ρ kills E_3) adds Δ_4, (cΔ_2)A, Δ_3A, Δ_2AA, σAA, (b∘cτ)A and (b∘d)A for d ∈ D_3. I did not double-check this list, and nothing uses it.

### 3.2 Theorem 96A (the ladder) [PROOF, given Butcher's bound]

Let (A, b) have 12 stages, order 9 and D(1), and let b_t = 0. No 11-stage method of order 9 exists, so Lemma 96.1 gives (1), (2), (3) of the STATE.

**Corollary.**
- Δ_2 ∈ N_6 and Δ_3 ∈ N_5 (58.1).
- Δ_2A ∈ N_5 (module remark).
- σ ∈ N_6, because τ∘E_6 consists of defects of degree ≤ 8. So σA ∈ N_5.

Hence:
- a zero-weight top of a row of N_5 is a stage with Δ_2 ≠ 0;
- a zero-weight top of a row of N_4 is a stage where some row of N_5 is nonzero. For t < 12 the rows of N_4 with top t are rows of 𝒩.

**Remark.** In the generic position of the W_4 = 0 leaves the zero-weight stages are 2, 3, 4, f. These are pivots of E_4, so 96A gives no contradiction there. It bites on zero-weight stages that lie high: τ-stages of the M = 1 leaves, and the extra stages of |Z′| = 5, 6.

### 3.3 Proposition 96.2: the frame of M = 0, W_4 = 0 [PROOF, given the cited facts]

**Setting.** D(1), c_12 = 1, dim 𝒩 = 3 (13A), shape (α3), M = 0, W_4 = 0. By 49C, {2, 3, 4, f} ⊂ Z′ and |Z′| ≤ 6. Put U = {1, …, 11} ∖ Z′, and let R be the rows on U that kill P_4(c).

**(a) General part.** D_4 is supported on Z′. R is exactly the set of rows of 𝒩 vanishing on Z′. 𝒩|_{Z′} = Ann_{Z′}(D_4), so dim R = 6 − |Z′| = |U| − 5 and U has at least five node values.

*Proof.*
- E_4 = P_4(c) + D_4, and D_4 vanishes off Z′. So a row on U lies in N_4 if and only if it kills P_4(c). This gives the first two statements.
- 𝒩|_{Z′} ⊂ Ann_{Z′}(D_4) is clear. For the converse, let ν ∈ Ann_{Z′}(D_4).
  - The stages off Z′ carry a degree-8 rule, so they have at least five node values. Hence there is a row r on U ∪ {12} with r·p(c) = −ν·p(c) for all p ∈ P_4, and ν + r ∈ N_4.
  - κ_4 = b∘K(c) − e_1 lies in N_4, vanishes on Z′, and has κ_4(12) = 5b_12 ≠ 0. Subtracting a multiple of κ_4 puts ν + r into 𝒩.
- Then 3 = dim R + (|Z′| − 3). Also dim R = |U| − min(5, number of nodes of U). ∎

**(b) (B4): |Z′| = 4.** T ⊂ Z′ and 3, 4, f ∉ T, so T = {2}, Z′ = {2, 3, 4, f} and η = q = Ae_2. Then:
- N_5 = R;
- the seven stages of U sit on exactly five node values;
- R is the space of all single-node zero-sum rows on U;
- two stages of U at one node agree on E_5.

*Proof.*
- Ann_{Z′}(D_4) = ℝθ, with θ_2 = 0 and θ_iq_i = λ/Π′(c_i) on {3, 4, f}. These are three distinct nodes with q ≠ 0, so θ is alive at all three.
- For ν ∈ N_5 both ν|_{Z′} and (cν)|_{Z′} kill D_4, because c∘D_4 ⊂ E_5. Both are multiples of θ, which forces ν|_{Z′} = 0.
- So N_5 ⊂ R, and both have dimension 2 (49A; (a)).
- R = N_5 kills P_5(c). So P_5 and P_4 have the same rank on U, and U has exactly five node values.
- The rows on U killing all polynomials are the single-node zero-sum rows, of dimension 7 − 5 = 2. ∎

**(c) Quadrature.** No stage of U has node 1. The total weight at every nonzero node of U is nonzero. The weighted nodes form a six-node rule (the five nodes of U and 1), or the total at node 0 vanishes and they form the right Radau rule.

*Proof.* The weighted stages lie in U ∪ {12}.
- If 1 were a node of U, the rule would live on the five nodes of U, including 0 and 1, with all totals nonzero. A five-node rule of degree 8 cannot contain both (BL).
- So the support lies in five nodes of U plus the node 1. At most one total can vanish.
- If one vanishes, the five remaining nodes contain 1, so they form the right Radau rule, which does not contain 0. The vanishing total is therefore the one at node 0. ∎

**(d) Columns.** For a cubic φ put Δ_φ = (b∘φ(c))A − b∘I(φ)(c), with I(φ)(y) = ∫_y^1 φ. Then Δ_φ ∈ 𝒩 = R ⊕ ℝθ̃. Since Δ_2, Δ_3 ∈ N_5 = R, we get Δ_φ ∈ R for deg φ ≤ 2. So the θ̃-coefficient Φ(φ) kills P_2. At a stage i of U alone at its node, Δ_2(i) = Δ_3(i) = 0, and Δ_φ(i) = Φ(φ)θ̃_i for cubics.

**(e) The top.** f ≤ 8, so stages 9, 10, 11 are weighted. Stage 11 shares its node with a lower stage of U. If stage 10 is alone at its node, then a_{11,10} ≠ 0 and c_11 = (1 + 2c_10)/3.

*Proof.*
- D(1) at column 11 gives b_12a_{12,11} = b_11(1 − c_11). So Δ_2(11) = b_11(1 − c_11)²/2, which is nonzero whenever stage 11 is weighted, by (c).
- Stages 5, …, f − 1 have nodes in {0, u, 2u}, by the definition of f. With stage 1 they give at most three node values, so stages f + 1, …, 11 supply at least two more. Hence f ≤ 9.
- If f = 9, stages 10 and 11 are each alone at a node, and Δ_2(11) = 0 by (d). This contradicts the first point. So f ≤ 8, and stage 11 is not alone.
- Stage 10 alone: D(1) at column 10 gives b_12a_{12,10} + b_11a_{11,10} = b_10(1 − c_10). Then
  - Δ_2(10) = b_10(1 − c_10)²/2 − b_11(1 − c_11)a_{11,10} = 0,
  - Δ_3(10) = b_10(1 − c_10)²(2 + c_10)/3 − b_11(1 − c_11²)a_{11,10} = 0.

  Dividing gives 1 + c_11 = 2(2 + c_10)/3. ∎

**Comparison.** Session 43's verdict gives the same frame for L-W4 with z = 4: N_5 = R on the seven stages off T below stage 12, R invariant under multiplication by c, six weighted node values. Sessions 44 and 45 closed that leaf by columns, with hypotheses on stages 8 to 12 only according to the verdict of 45.1.

**[CONJECTURE]** The same column argument closes (B4) for f ≤ 7. I cannot see 44A or 45.1, so this is a lead, not a result.

**|Z′| = 5, 6.** Only (a) is proved. For |Z′| = 6, R = 0: U is stage 1 and four weighted stages on five distinct nodes, and every nonzero row of 𝒩 is alive on Z′. By 96A, a zero-weight top of 𝒩 needs N_5 alive there.

### 3.4 Proposition 96.3: (A4-T) [PROOF, given the cited facts]

**Setting.** D(1), M = 0, shape (α3), dim W_4 = 1, |Z′| = 4, T = {2, t}. By 49C, two of {3, 4, f} have zero weight, say g_1 and g_2, and the third, g_3, is weighted. So Z′ = {2, t, g_1, g_2}. Put x = c_2, η = A1_T, μ = b∘η, ε = e_2 − e_t.

**Statement.**
- (a) η|_J sits on the one node γ = c_{g_3}. μ ≠ 0 has zero sum there, and the rows of 𝒩 vanishing on Z′ are ℝμ.
- (b) Δ_2 = dε + αμ with d = Δ_2(2) = −Δ_2(t) and α ≠ 0.
- (c) If d ≠ 0, then ε ∈ N_5 and N_5 = span(ε, μ).
- (d) Off T, Δ_2 sits on weighted stages of the node γ with zero sum. The highest weighted stage below 12 has node γ or node 1.

*Proof.*
- (a) dim W_4 = 1 puts η|_J on one node, and η_{g_3} ≠ 0. 49.1 gives rank(𝒩|_{Z′}) = 2, with κ_4 handled as in 96.2(a).
- (b)
  - As in 95B, τ = τ_2·1_T. So d(v_2 − v_t) = 0 for v ∈ E_4, and Δ_2(t)η_t = 0 from 1_T∘η = η_te_t ∈ E_5.
  - So Δ_2∘η vanishes on T. It kills P_2(c) and lives on the three distinct nodes c_{g_1}, c_{g_2}, γ, so its node sums vanish. Hence Δ_2(g_1) = Δ_2(g_2) = 0.
  - If d ≠ 0 then ε ∈ 𝒩. In both cases Δ_2 − dε lies in 𝒩 and vanishes on Z′, so it equals αμ.
  - If α = 0, then Δ_2 = dε ≠ 0 has zero-weight top t, against 96A(1).
- (c) μ ∈ N_5 (49A), so dε = Δ_2 − αμ ∈ N_5.
- (d) follows from (b) and from Δ_2(k_1) = b_{k_1}(1 − c_{k_1})²/2 at the highest weighted stage k_1 below 12. ∎

**Next for (A4-T).** With d ≠ 0, stage t is a zero-weight top of N_5 and Δ_2(t) ≠ 0, as 96A(2) allows. The columns off the node γ see only the third row of 𝒩, so the argument of 3.3(d) and (e) applies there.

## 4. Computations to run

**Script CV (session 96): exact test of Lemma 96.1 for j = 1, 2, 3.**

*Purpose.* The lemma is an identity that needs no order conditions. For a random explicit tableau the script:
- builds ρ with top t killing E_k;
- chooses weights with b_t = 0 and r·u = 0 for every context row of degree ≤ j − 1 (these conditions are linear in b);
- checks b·φ^B = b·φ for all expressions of degree ≤ k + 1 + j;
- checks that deleting stage t changes nothing.

Two INFO lines show that the degree bound and the column conditions matter.

*Confirms.* ALL PASS with all seven blocks run.

*Refutes.* A FAIL on a "b.phi^B = b.phi" line refutes Lemma 96.1 at that depth. For j = 3 this removes 96A(3); for j = 1, 2 it removes 95A and 95B.

*Not tested.* Theorem 96A itself and Propositions 96.2 and 96.3: no 12-stage data exist.

*Expected time.* Under a minute, in exact rational arithmetic throughout.

```python
import sympy as sp, random
R = sp.Rational
ok_all = True; ran = 0
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

def full_lists(A, n, maxdeg):
    one = sp.ones(n, 1)
    full = {0: [one]}; primes = {}
    for d in range(1, maxdeg + 1):
        primes[d] = [A*v for v in full[d - 1]]
        res = []
        def rec(rem, kmax, imax, vec):
            if rem == 0:
                res.append(vec); return
            for k in range(min(rem, kmax), 0, -1):
                lim = imax if k == kmax else len(primes[k]) - 1
                for i in range(lim, -1, -1):
                    rec(rem - k, k, i, vec.multiply_elementwise(primes[k][i]))
        rec(d, d, len(primes[d]) - 1, one)
        full[d] = res
    return full

def contexts(A, b, full, jm):
    prow = {0: [b]}; rows = []
    for d in range(jm + 1):
        cur = [pr.multiply_elementwise(w.T) for dp in range(d + 1)
               for pr in prow[dp] for w in full[d - dp]]
        rows += cur
        prow[d + 1] = [r*A for r in cur]
    return rows

def pair(r, v): return (r*v)[0]

def test(k, j, t, s, seed):
    global ran
    name = "k=%d j=%d t=%d s=%d seed=%d" % (k, j, t, s, seed)
    rnd = random.Random(seed); T = t - 1; dmax = k + 1 + j
    rr = lambda: R(rnd.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]), rnd.randint(2, 6))
    A = sp.zeros(s, s)
    for i in range(1, s):
        for l in range(i): A[i, l] = rr()
    FA = full_lists(A, s, dmax + 1)
    vecs = [v for d in range(k + 1) for v in FA[d]]
    if len(vecs) != T:
        print("SKIP " + name + ": t - 1 must equal the number of expressions of degree <= k", flush=True); return
    M = sp.Matrix([[v[l] for l in range(T)] for v in vecs])
    if M.det() == 0:
        print("SKIP " + name + ": singular draw", flush=True); return
    lam = M.LUsolve(sp.Matrix([v[T] for v in vecs]))
    rho = sp.zeros(s, 1); rho[T] = 1
    for l in range(T): rho[l] = -lam[l]
    u = A[:, T]; B = A - u*rho.T; one = sp.ones(s, 1)
    out(name + ": rho has top t and kills E_k; B explicit, B1 = c, column t of B zero",
        all(pair(rho.T, v) == 0 for v in vecs)
        and all(B[i, l] == 0 for i in range(s) for l in range(i, s))
        and B*one == A*one and all(B[i, T] == 0 for i in range(s)))
    cols = []
    for l in range(t, s):
        e = sp.zeros(1, s); e[l] = 1
        cols.append([pair(r, u) for r in contexts(A, e, FA, j - 1)])
    ns = sp.Matrix(cols).T.nullspace()
    if not ns:
        print("SKIP " + name + ": no weight vector satisfies the column conditions", flush=True); return
    tail = sp.zeros(s - t, 1)
    for v in ns: tail += rr()*v
    b = sp.zeros(1, s)
    for l in range(T): b[l] = rr()
    for i, l in enumerate(range(t, s)): b[l] = tail[i]
    ctx = contexts(A, b, FA, j - 1)
    out(name + ": b_t = 0, tail nonzero, r.u = 0 for all %d context rows of degree <= %d" % (len(ctx), j - 1),
        b[T] == 0 and any(x != 0 for x in tail) and all(pair(r, u) == 0 for r in ctx))
    FB = full_lists(B, s, dmax + 1)
    changed = sum(1 for d in range(dmax + 1) for x, y in zip(FA[d], FB[d]) if x != y)
    same = all(pair(b, x) == pair(b, y) for d in range(dmax + 1) for x, y in zip(FA[d], FB[d]))
    out(name + ": b.phi^B = b.phi for all expressions of degree <= %d (%d change as vectors)" % (dmax, changed),
        same and changed > 0)
    keep = [i for i in range(s) if i != T]
    B2 = B.extract(keep, keep); b2 = b.extract([0], keep)
    F2 = full_lists(B2, s - 1, dmax)
    out(name + ": deleting stage t leaves every b.phi of degree <= %d unchanged" % dmax,
        all(pair(b2, x) == pair(b, y) for d in range(dmax + 1) for x, y in zip(F2[d], FB[d])))
    over = sum(1 for x, y in zip(FA[dmax + 1], FB[dmax + 1]) if pair(b, x) != pair(b, y))
    print("INFO " + name + ": at degree %d, %d pairings differ (bound sharp if > 0)" % (dmax + 1, over), flush=True)
    b3 = b.copy()
    for l in range(t, s): b3[l] = rr()
    bad = sum(1 for d in range(dmax + 1) for x, y in zip(FA[d], FB[d]) if pair(b3, x) != pair(b3, y))
    print("INFO " + name + ": control with a random tail, %d pairings differ (conditions needed if > 0)" % bad, flush=True)
    ran += 1

cnt = [len(v) for v in full_lists(sp.zeros(2, 2), 2, 6).values()]
out("expression counts for degrees 0..6 are 1, 1, 2, 4, 9, 20, 48", cnt == [1, 1, 2, 4, 9, 20, 48])
test(1, 1, 3, 6, 1)      # depth 1: 95.1(a)
test(1, 2, 3, 8, 1)      # depth 2: 95.1(b)
test(2, 2, 5, 10, 1)
test(1, 3, 3, 13, 1)     # depth 3: the level-4 statement of 96A(3)
test(1, 3, 3, 13, 2)
test(2, 3, 5, 15, 1)
test(2, 3, 5, 15, 2)
out("all seven blocks were actually run", ran == 7)
print("blocks run:", ran, "(exact rational arithmetic throughout)", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 97, 2026-12-16 12:27, 23 min -->

## 1. STATE

**Headline.** Nothing was run, and I was given no output of Scripts CH to CV. Session 96 is refereed and stands. Sub-leaf **(B4)** of L-α3Z (M = 0, W_4 = 0, |Z′| = 4) is reduced by hand proof to a finite node system (N4): four unknown nodes against five polynomial equations. Script CW decides it; I do not know its outcome.

- **R [CHECKED].** Lemma 96.1, Theorem 96A and Proposition 96.2 (a) to (e) are re-derived. Proposition 96.3 was read, not re-derived.
- **Lemma 97.1 [PROOF, given 96.2].** In (B4), every weighted stage i (and stage 1) satisfies:
  - a_i2 = 0, a_i·c^k = c_i^{k+1}/(k+1) for k ≤ 3, and a_i·q = 0;
  - every defect of degree 5 equals a constant times c∘D(c) there.
- **Theorem 97A (bottom of (B4)) [PROOF, given 96.2, c_4 = 2u from 27A, no identical stages from 95.2].**
  - Z′ = {2, 3, 4, 6}; c_5 = 2u with row 5 = (u/3, 0, 4u/3, u/3); D(2u) ≠ 0.
  - c_7 = c_6 = y, with a_76 ≠ 0 and 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²). This is 38C's equation.
  - c_8 = r ∉ {0, 2u, y}, where r is a root of an explicit quadratic Ξ_2(·; u, y).
  - Proved on the way: a stage 5 off T has its node in {0, u, 2u} for every weight (direct computation), so f = 5 never occurs in a T = {2} leaf.
- **Theorem 97B (top of (B4)) [PROOF, given 96.2, 95.2].**
  - N_6 = {ε ∈ R : εA ∈ R}.
  - 𝒩 = R ⊕ ℝ(a_10 − a_i), where {i, 10} lie in one class of U.
  - Stage 10 is not alone at its node, and {10, 11} is not a full class.
  - So either (T): a triple {i_1, 10, 11} with i_1 ≤ 8, stage 9 simple and c_11 = (1 + 2c_9)/3; or (PP): two pairs {j, 11} and {i, 10}.
  - Δ_2A = Δ_2(11)·a_{11,10}·(e_10 − e_i).
  - With 97A, the fifth node value n of U is c_9.
- **Corollary 97C [PROOF].** The nodes 0, 2u, y, r, n, 1 are distinct and N(t) = t(t − 2u)(t − y)(t − r)(t − n)(t − 1) is orthogonal to P_2. With the two row equations this is (N4): unknowns u, y, r, n against five equations. It holds for b_1 = 0 as well.
- **[CONJECTURE]** (N4) has no admissible real solution. The only evidence is the count.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| same, Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| same, (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0 | reduced to scripts (CO–CS pending) | 89–93 |
| Z = {1,2}: generic (Z12-σ) | CM, CN pending; finite σ grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| **\|Z′\| = 4, W_4 = 0 (B4)** | **reduced to a deciding script: 4 unknowns, 5 equations (CW pending)** | 96.2, 97.1, 97A, 97C |
| \|Z′\| = 4, dim W_4 = 1, T = {2,t} (A4-T) | open: framed | 96.3 |
| \|Z′\| = 4, dim W_4 = 1, T = {2}; \|Z′\| = 5, 6 | open: 49C, 96.2(a); lead 3.5 | 49C, 96.2 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty | 58B, 59A, 59C, 95A(i) |

No leaf has produced a 12-stage method or a candidate structure. (B4) is the 12-stage counterpart of the 13-stage families with zero weights at stages 2, 3, 4; if CW reports a survivor, treat it as a candidate (3.4).

**Resting on.**
- Cited and not visible to me: 13A; 49A (dim N_5 = 2); 49C; 27A (c_4 = 2u); the (α3) data D_4 = span(e_2, q, cq) with q_3q_4 ≠ 0.
- 95.2 (no identical stages; Butcher's bound) and BL (no five-node rule of degree 8 through 0 and 1).
- 97A does not use 80.1, 81.1 or 86.2: the level-5 row equations are re-derived in 3.2 in the form (B4) needs.

**Agenda.**
- R: settled through session 96. Session 97 is unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged.
- G: session 81's synthesis with 82's 3.4 and this table. Reissue in sessions 99 and 100.

**Plan** (about 4 sessions after this one).
- 98: |Z′| = 5, 6 by the method of 97A (lead 3.5); counts for the M = 1 leaves.
- 99–100: G in full.
- 101: buffer.

**Where session 98 should start.**
1. Referee 97A: the stage-5 elimination of Step 1, the three constants ±λ of Step 4, and the three identical-row cases in rows 7 and 8.
2. |Z′| = 5, 6 with W_4 = 0. Lemma 97.1(a) holds verbatim. Stage 5 has its node in {0, u, 2u}; if weighted it is the twin. What is missing is control of the degree-5 defects on the weighted stages (97.1(b) used N_5 = R). Start with |Z′| = 5: dim R = 1, so U has six stages on five nodes.
3. If CW's output is given and reports a survivor, apply 97B: in (T), n = (3w − 1)/2 for a node w ∈ {0, 2u, y, r}.

```json
{"session": 97, "item": "R+E",
 "verdict": "Leaf L-alpha3Z, sub-leaf (B4) (M = 0, W_4 = 0, four zero weights besides stage 1): reduced by hand proof to a finite node system (N4), four unknowns against five polynomial equations; Script CW decides it (exact gcd of two eliminants, 60-digit tests at its real roots; outcome unknown). Session 96 refereed: 96.1, 96A, 96.2 stand (96.3 read only). New, hand proofs. Lemma 97.1: weighted rows are exact to degree 4, have a_i2 = 0 and a_i.q = 0, and every degree-5 defect is a multiple of c*D(c) on the weighted stages. Theorem 97A (bottom): a stage 5 off T has node in {0,u,2u} (any weight), so Z' = {2,3,4,6}; stage 5 is the twin at 2u; D(2u) != 0; stage 7 sits at the node y of stage 6 with a_76 != 0 and 38C's equation 8u^4 D(y) = D(2u) y^2 (3y^2 - 15uy + 20u^2); stage 8 sits at a new node r, a root of an explicit quadratic in r with coefficients in (u,y). Theorem 97B (top): N_6 = {eps in R: eps A in R}; N = R + R(a_10 - a_i) with {i,10} in one class; stage 10 is not alone at its node and {10,11} is not a full class; either a triple {i_1,10,11} with stage 9 simple and c_11 = (1 + 2 c_9)/3, or two pairs {j,11},{i,10}; Delta_2 A = Delta_2(11) a_{11,10} (e_10 - e_i); the fifth node of U is c_9. Corollary 97C: nodes 0, 2u, y, r, n, 1 distinct with node polynomial orthogonal to P_2 (three equations, also for b_1 = 0). Open for c_12 = 1: (B4) pending CW; (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited); (A4-T); |Z'| = 4 with dim W_4 = 1 and T = {2}; |Z'| = 5, 6; M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 96", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty (95B); (B4) reduced to Script CW (97A, 97C); open: (A4-T), rest of |Z'| = 4..6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C, 95A(i))", "G": "stands as session 81 (3.2-3.6) + session 82 (3.4) + this table; reissue planned for sessions 99-100", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: |Z'| = 5, 6 by the method of 97A; then G in sessions 99-100",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 96.1 [CHECKED].**
- The induction stands. For a prime Aχ: (Aχ)^B = Aχ + Aδ − (ρ·χ)u, because ρ·δ = 0 by (F1).
- For a product, two changed primes would need degree ≥ 2k + 4, so at most one changes.
- (F2) is used in the form "r·v = 0 for r ∈ 𝓡_a, v ∈ 𝒰_c, a + c ≤ m", by induction on the construction of v.
- One small gap: 𝓡_m must be taken increasing in m by definition.
- The table of column conditions for j = 1, 2, 3 under D(1) is right.

**Theorem 96A [CHECKED].** It follows from 96.1 and Butcher's bound.

**Proposition 96.2 [CHECKED].**
- (a) The restriction 𝒩 → Ann_{Z′}(D_4) is onto, by the κ_4 correction, with kernel R.
- (b) ν|_{Z′} and (cν)|_{Z′} are both multiples of θ, which is alive at three distinct nodes, so ν|_{Z′} = 0.
- (c) The Radau argument is right.
- (e) Both displayed values of Δ_2(10) and Δ_3(10) are right, and so is c_11 = (1 + 2c_10)/3.

Theorem 97A below sharpens (e) from f ≤ 8 to f = 6. Theorem 97B shows that the "stage 10 alone" case of (e) never occurs.

## 3. Work

**Setting (B4).** D(1), c_12 = 1, M = 0, W_4 = 0, Z′ = {2, 3, 4, f}, T = {2}. x = c_2, u = c_3, c_4 = 2u, q = Ae_2, Y = xq. D_4 = span(e_2, q, cq) lives on Z′. U = {1, …, 11} ∖ Z′. R = N_5 is the space of single-node zero-sum rows on U, and U has exactly five node values (96.2). "Weighted stage" below means a stage of U ∪ {12} other than stage 1.

### 3.1 Lemma 97.1 [PROOF, given 96.2]

**(a)** For i ∈ U ∪ {12}: a_i2 = 0, a_i·c^k = c_i^{k+1}/(k+1) for k ≤ 3, and a_i·q = 0.

*Proof.* q, Ac^k − c^{k+1}/(k+1) and Aq are defects of degree ≤ 4, and D_4 vanishes off Z′. ∎

**(b)** For every d ∈ D_5 there is a constant λ_d with d_i = λ_d·c_iD(c_i) on U ∪ {12}.

*Proof.*
- Stages of U at one node agree on E_5, so d = g(c) on U ∪ {12} with g(0) = 0.
- The order conditions b·(d∘p(c)) = 0 for p ∈ P_3 say that the measure Σ_z B_z g(z)δ_z kills P_3. It sits on the four nonzero nodes of U and on 1, and B_z is the total weight at z.
- Measures on five nodes killing P_3 form a line.
- The measure B_z·zD(z) lies on that line and is nonzero: ∫tDp = 0 for p ∈ P_3, D(1) ≠ 0 and B_1 = b_12 ≠ 0. ∎

### 3.2 Theorem 97A (bottom of (B4)) [PROOF]

**Step 1: a stage 5 off T has c_5 ∈ {0, u, 2u}, whatever its weight.**
- Rows 3 and 4 give Y_3 = u²/2, a_43 = 4u, Y_4 = −2u², Aq = (u − c)q, and Ac³ − c⁴/4 = (x² − u² + uc/2)Y on stages ≥ 3.
- Let c_5 = v ≠ 2u. Stage 5 must satisfy:
  - τ_5 = 0;
  - the d_3 relation (2u/3)Y_5 + a_53u² + 4u²a_54 = v³/3;
  - the two relations above.
- The first three are linear in (a_53, a_54, Y_5) and give Y_5 = v²/2.
- The fourth then leaves the residual −v²(v − u)(v − 2u)/4.
- So v ∈ {0, u, 2u}. Hence f ≥ 6 and stage 5 is weighted.

**Step 2: stage 5.** Its columns are 1, 3, 4. With c_5 = γu, the moments k = 1, 2 fix a_53 and a_54, and k = 3 leaves −γ²(γ − 2)²u⁴/4.
- γ = 0 gives the zero row, identical to stage 1.
- So c_5 = 2u, with a_53 = 4u/3, a_54 = u/3, a_51 = u/3.
- a_5·q = (u/3)(4q_3 + q_4) = 0 holds by Step 1.

**Step 3: f = 6.** A weighted stage 6 with node in {0, u, 2u} satisfies the same moment equations with a_64 + a_65 in place of a_54, and a_63q_3 + a_64q_4 = 0. It is the zero row or row 5. Both are excluded by 95.2. Write y = c_6 ∉ {0, u, 2u}.

**Step 4: three reduced row equations.** Put π(t) = t(t − u)(t − 2u) and v = π(c) − π(x)e_2, which vanishes on stages 1 to 5. Put ζ = Av, which vanishes on stages 1 to 6. Then:
- F_a(t) := ∫_0^t π = t²(t − 2u)²/4;
- ζ − F_a(c) ∈ D_4, so ζ_j = F_a(c_j) on weighted stages.

The vectors Ac⁴, A(c∘v) and Aζ have degree 5, with interpretations t⁵/5, ∫sπ and ∫F_a. By 97.1(b) their defects on weighted stages are multiples of cD(c). Stage 5 fixes the constants: the values there are 4u⁵/15, +4u⁵/15 and −4u⁵/15. So D(2u) ≠ 0, and with λ = 2u⁴/(15D(2u)) the constants are λ, λ, −λ.

Let F_d(t) = ∫_0^t F_a − λtD(t). Integration by parts gives ∫_0^t sπ = tF_a − ∫_0^t F_a. So for every weighted i ≥ 7:

- (E-a) Σ_{j≥6} a_ij·π(c_j) = F_a(c_i);
- (E-b) Σ_{j≥6} a_ij·c_jπ(c_j) = c_iF_a(c_i) − F_d(c_i);
- (E-d) Σ_{j≥7} a_ij·F_a(c_j) = F_d(c_i).

F_d vanishes at 0 and at 2u.

**Step 5: row 7.**
- (E-d) gives F_d(c_7) = 0.
- (E-a) and (E-b) give a_76π(y) = F_a(c_7) and (y − c_7)F_a(c_7) = 0.
- If F_a(c_7) = 0, then c_7 ∈ {0, 2u} and a_76 = 0. The moments and a_7·q = 0 then make row 7 the zero row or row 5: excluded.
- So c_7 = y, a_76 = y(y − 2u)/(4(y − u)) ≠ 0 and F_d(y) = 0. Since 120D(2u)F_d(y) = −2y·[8u⁴D(y) − D(2u)y²(3y² − 15uy + 20u²)], this is 38C's equation.

**Step 6: row 8.** Columns 6 and 7 are both at y.
- (a_86 + a_87)π(y) = F_a(c_8); a_87F_a(y) = F_d(c_8); and Ξ(c_8) = 0 with Ξ(t) = (t − y)F_a(t) − F_d(t).
- Ξ vanishes at 0, 2u, y.
- c_8 = 0 gives the zero row. c_8 = 2u gives a_86 = a_87 = 0 and row 5. c_8 = y gives a_87 = 0, a_86 = a_76 and row 7. All are excluded.
- So c_8 = r ∉ {0, 2u, y} with Ξ_2(r) = 0, where Ξ_2 = Ξ/(t(t − 2u)(t − y)) is a quadratic. ∎

**Remark.** Rows 9 to 12 have at least as many free entries as (E-a), (E-b), (E-d) have equations. The bottom gives nothing more at this level.

### 3.3 Theorem 97B (top of (B4)) [PROOF]

**(a) N_6 = {ε ∈ R : εA ∈ R}.** For ε ∈ R, a product of at least two primes of total degree 6 has factors in E_5. These are constant on the classes of U, so ε kills the product. For a prime, ε·Aχ = (εA)·χ.

**(b) The third row of 𝒩.**
- R has exactly two tops, 11 and i′ < 11. The rows with top i′ are multiples of ε′ = e_{i′} − e_i, with i, i′ in one class.
- ε′A ∈ 𝒩 has top below i′. If it lay in R it would be 0, and stages i and i′ would be identical: excluded by 95.2.
- So 𝒩 = R ⊕ ℝk′ with k′ = a_{i′} − a_i.
- For a cubic φ, Δ_φ = Φ(φ)k′ + (a row of R). Φ kills P_2, because Δ_1 = 0 and Δ_2, Δ_3 ∈ R.

**(c) Stage 10 is not alone at its node.**
- If it were, then i′ ≤ 9 and k′_10 = 0, so Δ_φ(10) = 0 for all cubics: α δ_1 + β δ_w − b_10·I_{c_10} = 0 on P_3, with w = c_11.
- Take φ = (t − 1)(t − w)ℓ(t) with ℓ linear. I_{c_10}(φ) = 0 for all ℓ would need w = (1 + 2c_10)/3 and w = (1 + c_10)/2, so c_10 = 1.
- Hence b_10 = 0: contradiction.

**(d) {10, 11} is not a full class.** The class sum on P_2, evaluated at (t − 1)(t − w), gives (b_10 + b_11)(1 − w)³/6 = 0. This contradicts 96.2(c).

**(e) Two shapes.** Stages 10 and 11 both lie in classes of size ≥ 2 (96.2(e) and (c) above), so i′ = 10.
- **(T)** A triple {i_1, 10, 11} at w.
  - The argument of (d) excludes i_1 = 9. So i_1 ≤ 8 and stage 9 is simple.
  - Its column on P_2 gives ∫_{c_9}^1 (t − 1)(t − w) = 0, that is w = (1 + 2c_9)/3.
  - Here Δ_2A ≠ 0. Otherwise Δ_2 would kill E_8: all of R sits on one node, so multiplication by expressions of degree ≤ 5 acts by scalars. That contradicts N_8 = 0 (95A).
- **(PP)** Pairs {j, 11} and {i, 10} at different nodes.

**(f)** Δ_2A ∈ N_5 = R has top ≤ 10, so Δ_2A = g(e_10 − e_i) with g = Δ_2(11)·a_{11,10}.

**(g) With 97A.** U = {1, 5, 7, 8, 9, 10, 11} carries the four distinct nodes 0, 2u, y, r and one more, n. In (T), i_1 ∈ {1, 5, 7, 8} and stage 9 is simple. In (PP), the stages of {1, 5, 7, 8, 9} outside {i, j} are simple. In both, n = c_9. ∎

### 3.4 Corollary 97C: the system (N4) [PROOF]

Every weighted stage has its node in {0, 2u, y, r, n, 1}. For p ∈ P_2, ∫Np = Σ b_iN(c_i)p(c_i) = 0. So a (B4) method gives real numbers u, y, r, n with:

1. F_d(y) = 0 (38C's equation), with u ≠ 0, D(2u) ≠ 0, y ∉ {0, u, 2u};
2. Ξ_2(r) = 0, with r ∉ {0, 2u, y};
3. ∫_0^1 N(t)·t^k dt = 0 for k = 0, 1, 2, with n ∉ {0, 2u, y, r, 1} and 1 ∉ {2u, y, r} (96.2(c)).

**Elimination.** Put M = N/(t − n) and m_k = ∫Mt^k. Item 3 says m_{k+1} = n·m_k for k = 0, 1, 2.
- m_0 = 0 would force m_1 = m_2 = m_3 = 0, a five-node rule of degree 8 through 0 and 1, which BL excludes.
- So item 3 is equivalent to m_0 ≠ 0, m_1² = m_0m_2, m_1m_2 = m_0m_3 and n = m_1/m_0.

That leaves four equations in (u, y, r).

**Count.** Four unknowns, five equations. The same system covers b_1 = 0 (right Radau), because N ⊥ P_2 holds there too.

**If CW reports a survivor.** Not used so far:
- the top (97B): in (T), n = (3w − 1)/2 with w ∈ {0, 2u, y, r};
- rows 9 to 12 and the columns;
- all node totals other than the one at 0 nonzero.

A survivor is a candidate node set and should be reported as such.

### 3.5 Lead for |Z′| = 5, 6 and for dim W_4 = 1 with T = {2} [SKETCH]

- Step 1 of 97A uses only T = {2}, c_4 = 2u and D_4 = span(e_2, q, cq). So in every such leaf stage 5 has its node in {0, u, 2u}.
- Where W_4 = 0, Lemma 97.1(a) holds. A weighted stage 5 is the twin, and a weighted stage 6 with node in {0, u, 2u} is impossible.
- Steps 4 to 6 need 97.1(b). For |Z′| = 5, 6 this must be replaced by a description of W_5; I have not done it.

## 4. Computations to run

**Script CW (session 97): decides (N4), and with it leaf (B4).**

*Purpose.*
- Part A checks the algebra of Theorem 97A: stage 4, the stage-5 elimination, the twin, the constants, 38C's equation, and the row-8 factorization.
- Part B eliminates r and then y from {E1, E2, A1} and from {E1, E2, A2}, with a = 2u. It takes the exact gcd of the two eliminants in a. At every real root of the gcd it tests all conditions of (N4) at 60 digits.

*Confirms.* ALL PASS with line B2: no admissible real solution, so (B4) is empty (given 96.2, 97A, 97C). If the gcd is constant, the decision is exact.

*Refutes.* A FAIL on B2 with SURVIVOR lines refutes the conjecture; each survivor is a candidate node set (u, y, r, n). A FAIL on B1 means that an eliminant vanishes identically (a possible one-parameter family); it must not be read as "empty". A FAIL in Part A refutes the corresponding step of 97A.

*Exact or numerical.* Part A, the eliminants and their gcd are exact. The tests at the real roots of the gcd are 60-digit numbers.

*Expected time.* Under 3 minutes. The two nested resultants dominate; the univariate eliminants have degree at most about 96.

```python
import sympy as sp, mpmath as mp, time
T0 = time.time()
R = sp.Rational
a, y, r, t, s, u, v, x, gm = sp.symbols('a y r t s u v x gm')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------- Part A: algebra of Theorem 97A ----------------
p3, p4, a43, Y4, be, g0, d0, a53, a54, Y5 = sp.symbols('p3 p4 a43 Y4 be g0 d0 a53 a54 Y5')
so = sp.solve([p3*u + 2*u*p4 - gm**2*u**2/2, p3*u**2 + 4*u**2*p4 - gm**3*u**3/3], [p3, p4], dict=True)[0]
out("A1 weighted row on columns 1,3,4 at node gm*u: third moment leaves -gm^2 (gm-2)^2 u^4/4",
    sp.simplify(so[p3]*u**3 + 8*u**3*so[p4] - gm**4*u**4/4 + gm**2*(gm - 2)**2*u**4/4) == 0)
Y3 = u**2/2
s4 = sp.solve([Y4 + a43*u - 2*u**2, R(2, 3)*u*Y4 + a43*u**2 - R(8, 3)*u**3], [a43, Y4], dict=True)[0]
bev = sp.solve(s4[a43]*Y3 - be*u*s4[Y4], be)[0]
gd = sp.solve([x**2*Y3 - u**4/4 - (g0 + d0*u)*Y3,
               x**2*s4[Y4] + s4[a43]*u**3 - 4*u**4 - (g0 + 2*u*d0)*s4[Y4]], [g0, d0], dict=True)[0]
out("A2 stage 4: a43 = 4u, Y4 = -2u^2, Aq = (u-c)q, d4 = (x^2 - u^2 + u c/2) Y",
    sp.simplify(s4[a43] - 4*u) == 0 and sp.simplify(s4[Y4] + 2*u**2) == 0 and bev == -1
    and sp.simplify(gd[g0] - x**2 + u**2) == 0 and sp.simplify(gd[d0] - u/2) == 0)
s5 = sp.solve([Y5 + a53*u + 2*u*a54 - v**2/2,
               R(2, 3)*u*Y5 + a53*u**2 + 4*u**2*a54 - v**3/3,
               a53*Y3 + a54*s4[Y4] - bev*(v - u)*Y5], [a53, a54, Y5], dict=True)[0]
res5 = x**2*s5[Y5] + s5[a53]*u**3 + 8*u**3*s5[a54] - v**4/4 - (gd[g0] + gd[d0]*v)*s5[Y5]
out("A3 stage 5 off T at node v: Y5 = v^2/2 and the d4 residual is -v^2 (v-u)(v-2u)/4",
    sp.simplify(s5[Y5] - v**2/2) == 0 and sp.simplify(res5 + v**2*(v - u)*(v - 2*u)/4) == 0)
Da = D(a)                                   # a = 2u
def Gd(z): return Da*(6*z**5 - 15*a*z**4 + 10*a**2*z**3) - a**4*z*D(z)   # 120 D(a) F_d
pis = s*(s - a/2)*(s - a)
Fa = sp.integrate(pis, (s, 0, t))
IFa = sp.integrate(Fa.subs(t, s), (s, 0, t))
out("A4 F_a = t^2 (t-a)^2/4; 120 D(a) F_d = G_d; the three stage-5 values are a^5/120, -a^5/120, a^5/120",
    sp.expand(Fa - t**2*(t - a)**2/4) == 0
    and sp.expand(120*Da*IFa - a**4*t*D(t) - Gd(t)) == 0
    and sp.expand(IFa.subs(t, a) - a**5/120) == 0
    and sp.expand(sp.integrate(s*pis, (s, 0, a)) + a**5/120) == 0
    and sp.expand(R(4, 3)*(a/2)**5 + R(1, 3)*(a/2)*a**4 - a**5/5 - a**5/120) == 0)
C3t, rem = sp.div(sp.expand(Gd(t)), sp.expand(t*(t - a)), t)
c38 = 8*(a/2)**4*D(y) - Da*y**2*(3*y**2 - 15*(a/2)*y + 20*(a/2)**2)
E1 = sp.expand(C3t.subs(t, y))
Q = sp.cancel((C3t.subs(t, r) - E1)/(r - y))
E2 = sp.expand(30*Da*r*(r - a) - Q)
H = 30*Da*(r - y)*r**2*(r - a)**2 - Gd(r)
out("A5 G_d divisible by t(t-a); G_d(y) = -2y*(38C); row-8 equation = r(r-a)((r-y)E2 - E1)",
    sp.expand(rem) == 0 and sp.expand(Gd(y) + 2*y*c38) == 0
    and sp.expand(H - r*(r - a)*((r - y)*E2 - E1)) == 0)

# ---------------- Part B: the system (N4) ----------------
M = t*(t - 1)*(t - a)*(t - y)*(t - r)
m = [sp.expand(sp.integrate(sp.expand(M*t**k), (t, 0, 1))) for k in range(4)]
A1 = sp.expand(m[1]**2 - m[0]*m[2]); A2 = sp.expand(m[1]*m[2] - m[0]*m[3])
def ip(e, *gens): return sp.Poly(sp.expand(e), *gens, domain='QQ').clear_denoms(convert=True)[1]
PE2 = ip(E2, r, a, y)
R1 = PE2.resultant(ip(A1, r, a, y)); R2 = PE2.resultant(ip(A2, r, a, y))
print("INFO r eliminated after %.1f s" % (time.time() - T0), flush=True)
PE1 = ip(E1, y, a)
S1 = sp.Poly(R1.as_expr(), y, a).resultant(PE1)
S2 = sp.Poly(R2.as_expr(), y, a).resultant(PE1)
S1 = sp.Poly(S1.as_expr(), a); S2 = sp.Poly(S2.as_expr(), a)
print("INFO y eliminated after %.1f s" % (time.time() - T0), flush=True)
nondeg = (not S1.is_zero) and (not S2.is_zero)
out("B1 both eliminants in a are nonzero polynomials (degrees %s, %s)" % (S1.degree(), S2.degree()), nondeg)
surv = []; tested = 0; best = None; trouble = False
if nondeg:
    g = sp.gcd(S1, S2)
    print("INFO degree of the exact gcd of the two eliminants:", g.degree(), flush=True)
    facs = sp.factor_list(g.as_expr())[1] if g.degree() > 0 else []
    mp.mp.dps = 60
    tol = mp.mpf(10)**(-20); eps = mp.mpf(10)**(-25)
    tom = lambda z: mp.mpf(str(sp.N(z, 70)))
    Dm = sp.lambdify(a, Da, 'mpmath')
    E1c = [sp.lambdify(a, c, 'mpmath') for c in sp.Poly(E1, y).all_coeffs()]
    E2c = [sp.lambdify((a, y), c, 'mpmath') for c in sp.Poly(E2, r).all_coeffs()]
    mf = [sp.lambdify((a, y, r), e, 'mpmath') for e in m]
    def rroots(cs):
        global trouble
        cs = [mp.mpf(c) for c in cs]
        big = max(abs(c) for c in cs)
        if big == 0:
            trouble = True; print("   WARN identically zero polynomial", flush=True); return []
        while cs and abs(cs[0]) <= big*mp.mpf(10)**(-40): cs = cs[1:]
        if len(cs) < 2: return []
        try:
            zs = mp.polyroots(cs, maxsteps=2000, extraprec=600)
        except Exception as ex:
            trouble = True; print("   WARN polyroots failed:", ex, flush=True); return []
        return [z.real for z in zs if abs(z.imag) < eps*(1 + abs(z))]
    for f, mult in facs:
        pf = sp.Poly(f, a)
        if pf.degree() < 1: continue
        rts = list(set(sp```python
        # (continuation: this line replaces the cut line "rts = list(set(sp"; same indentation)
        rts = list(set(sp.real_roots(pf, multiple=True)))
        print("INFO gcd factor of degree %d, multiplicity %d, %d real roots"
              % (pf.degree(), mult, len(rts)), flush=True)
        for rt in rts:
            a0 = tom(rt)
            if abs(a0) < tol or abs(a0 - 1) < tol or abs(Dm(a0)) < tol:
                print("   skip a = %s (u = 0, or 2u = 1, or D(2u) = 0)" % mp.nstr(a0, 20), flush=True)
                continue
            for y0 in rroots([c(a0) for c in E1c]):
                if min(abs(y0), abs(y0 - a0/2), abs(y0 - a0), abs(y0 - 1)) < tol:
                    continue
                for r0 in rroots([c(a0, y0) for c in E2c]):
                    if min(abs(r0), abs(r0 - a0), abs(r0 - y0), abs(r0 - 1)) < tol:
                        continue
                    mm = [mp.mpf(h(a0, y0, r0)) for h in mf]
                    tested += 1
                    sc = max(abs(mm[1]**2 - mm[0]*mm[2]), abs(mm[1]*mm[2] - mm[0]*mm[3])) \
                         / (1 + sum(abs(z) for z in mm))**2
                    best = sc if best is None else min(best, sc)
                    print("   tested a = %s, y = %s, r = %s: scaled residual %s"
                          % (mp.nstr(a0, 15), mp.nstr(y0, 15), mp.nstr(r0, 15), mp.nstr(sc, 5)), flush=True)
                    if sc >= mp.mpf(10)**(-25):
                        if sc < mp.mpf(10)**(-12):
                            trouble = True
                            print("   WARN near miss: neither clearly zero nor clearly nonzero", flush=True)
                        continue
                    if abs(mm[0]) < tol:
                        # m0 = 0 forces m1 = m2 = m3 = 0: M orthogonal to P_3, n would be free
                        print("   DEGENERATE m0 = 0 (moments %s)" % [mp.nstr(z, 5) for z in mm], flush=True)
                        surv.append((a0, y0, r0, None))
                        continue
                    n0 = mm[1]/mm[0]
                    if min(abs(n0), abs(n0 - a0), abs(n0 - y0), abs(n0 - r0), abs(n0 - 1)) < tol:
                        print("   rejected: n = %s coincides with another node" % mp.nstr(n0, 15), flush=True)
                        continue
                    surv.append((a0, y0, r0, n0))
print("INFO triples (a, y, r) tested: %d; smallest scaled residual: %s"
      % (tested, "none" if best is None else mp.nstr(best, 5)), flush=True)
for (a0, y0, r0, n0) in surv:
    if n0 is None:
        print("SURVIVOR (degenerate, n free) u = %s, y = %s, r = %s"
              % (mp.nstr(a0/2, 30), mp.nstr(y0, 30), mp.nstr(r0, 30)), flush=True)
    else:
        print("SURVIVOR u = %s, y = %s, r = %s, n = %s"
              % (mp.nstr(a0/2, 30), mp.nstr(y0, 30), mp.nstr(r0, 30), mp.nstr(n0, 30)), flush=True)
        print("   shape (T) test, 3w - 1 - 2n for w in (0, 2u, y, r):",
              [mp.nstr(3*w - 1 - 2*n0, 10) for w in (mp.mpf(0), a0, y0, r0)], flush=True)
out("B2 no admissible real solution of (N4): leaf (B4) is empty", nondeg and len(surv) == 0 and not trouble)
print("VERDICT: the eliminants and their gcd are exact; the tests at the real roots of the gcd "
      "are 60-digit numerics. A FAIL on B1 means a possible one-parameter family, not emptiness. "
      "A SURVIVOR is a candidate node set only, not a method.", flush=True)
print("run time %.1f s" % (time.time() - T0), flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Notes on Script CW.**

- **One case added in the script.** In Corollary 97C I stated (N4) with m_0 ≠ 0. If m_0 = 0, the three moment equations force m_1 = m_2 = m_3 = 0 and leave n free. [PROOF] In that case M = t(t − 1)(t − 2u)(t − y)(t − r) is orthogonal to P_3, so {2u, y, r} are the interior Lobatto nodes 1/2, (1 ± √(3/7))/2. I did not exclude this by hand. The script therefore reports it as a "DEGENERATE" survivor instead of dropping it. [NEEDS COMPUTATION]
- **What a pass means.** ALL PASS means lines A1–A5 confirm the algebra of Theorem 97A, and B1–B2 say (N4) has no admissible real solution. Then (B4) is empty, given 96.2, 97.1, 97A and 97C.
- **What a failure means.**
  - A FAIL on A1–A5 is an error in Theorem 97A, and Part B should then be disregarded.
  - A FAIL on B1 means an eliminant vanished identically. That is a common factor or a possible one-parameter family, and nothing follows about emptiness.
  - A FAIL on B2 with SURVIVOR lines gives candidate node sets. The column conditions of Theorem 97B ((T) or (PP), and 97B(f)) would then have to be applied to them in session 98.
  - A FAIL on B2 with a WARN line means the numerics were inconclusive at some root. The printed triple should be sent back.
- **What to send back.** The whole output, in particular the INFO lines (degrees of the eliminants, degree of the gcd, number of triples tested, smallest residual).
- **Run time.** Expected under 3 minutes; the two nested resultants dominate. If the elimination of y exceeds 10 minutes, send back the output up to the last INFO line. The cheaper route would then be to substitute rational values of a and use the gcd of the specialised eliminants. [NEEDS COMPUTATION]

No outcome of this script is known. The (B4) row of the master table stays at "reduced to a deciding script (CW pending)".


---

<!-- session 98, 2026-12-16 12:39, 12 min -->

## 1. STATE

**Headline.** Nothing was run, and I was given no output of Scripts CH to CW. Session 97 is refereed and stands, with one slip and one small gap, neither of consequence. New: Proposition 98.1, a frame for the sub-leaf |Z′| = 6 of L-α3Z (not closed). Synthesis G is reissued in sections 3.2 to 3.6, in case the run ends early.

- **R [CHECKED].** 97.1, 97A (Steps 1 to 6, every constant) and 97B (a) to (g), 97C.
  - Slip in 97B(c): the second value is w = (1 + 3c_10)/4, not (1 + c_10)/2. The conclusion c_10 = 1 is unchanged.
  - Gap in 97.1(b): it needs every node total B_z ≠ 0 at the nonzero nodes. This holds (section 2).
- **Proposition 98.1 [PROOF, given 13A, 49A, 49C, the (α3) data, Butcher's bound, BL].** M = 0, c_12 = 1, D(1), |Z′| = 6, any T. Then W_4 = 0 and:
  - (a) stages 1, w_1 < w_2 < w_3 < w_4 (the weighted stages below 12) and 12 sit on six distinct nodes;
  - (b) with X_0 = Z′ ∖ {2, 3, 4}, the restriction 𝒩 → ℝ^{X_0} is an isomorphism;
  - (c) every degree-5 defect is a multiple of c∘D(c) on the weighted stages;
  - (d) w_4 = 11, Δ_2(11) = b_11(1 − w)²/2 ≠ 0 with w = c_11, and w_3 is a top of 𝒩, carried by Δ_φ* with φ* = (t − 1)(t − w)(t − (1 + w)/2);
  - (e) at most one zero-weight stage lies above w_3, so w_3 ∈ {9, 10};
  - (f) if w_3 = 9: a_{11,10} ≠ 0, the tops of 𝒩 are {11, 10, 9}, 𝒩 = span(Δ_2, Δ_3, Δ_4), N_5 = span(Δ_2, Δ_3), Δ_2A = (3/2)Δ_3 − (2 + w)Δ_2, and (c − w)Δ_2 = (3(w − c_10)/(1 − w))·(Δ_3 − (2(2 + w)/3)Δ_2).
- No count and no finite system for |Z′| = 6 yet.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| Z′ = {2,e}: all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| (Xaκ7), b_1 ≠ 0 | reduced to scripts (CI, CJ pending) | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0, σ = ∞ | reduced to scripts (CM, CO–CS pending) | 89–93 |
| Z = {1,2}: generic (Z12-σ), finite σ | open: square scalar system; CN is grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| \|Z′\| = 4, W_4 = 0 (B4) | reduced to a deciding script (CW pending) | 96.2, 97.1, 97A–C |
| \|Z′\| = 4, dim W_4 = 1: (A4-T), and T = {2} | open: framed | 49C, 96.3 |
| \|Z′\| = 5 (W_4 = 0) | open: dim R = 1 only | 49C, 96.2(a) |
| **\|Z′\| = 6 (W_4 = 0)** | **open: framed** | **98.1** |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty | 58B, 59A, 59C, 95A(i) |

No leaf has produced a 12-stage method or a candidate structure.

**Resting on.** Cited and not visible to me: 13A, 49A (dim N_5 = 2), 49C, the (α3) data (D_4 = span(1_T, η, cη), η_3η_4 ≠ 0, 3, 4 ∉ T). I re-proved the part of 96.2(a) that 98.1 needs.

**Agenda.**
- R: settled through session 97. Session 98 (98.1) is unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged.
- G: reissued here (3.2 to 3.6, with this table). The last session should correct it.

**Plan** (about two sessions after this one).
- 99: referee 98.1; continue |Z′| = 6 from 98.1(f), or enter script outputs if they are given.
- 100: final corrections to G.

**Where session 99 should start.**
1. Referee 98.1, hardest at (b) (the dimension formula) and (e) (the deletion of the top zero-weight stage).
2. |Z′| = 6 with w_3 = 9. If c_10 ≠ w and (c − c_10)ν_1 ≠ 0, then 𝒩 = P_2(c)∘Δ_2 [SKETCH]. For T = {2} this gives Δ_2(2) = 0, the row Δ_2∘q on {3, 4, f, g, 10} kills P_3(c), and Δ_2·(q∘q) = 0 makes q a cubic of the node there when the five nodes are distinct. Next, apply the row equations (E-a), (E-b) of 97A to the weighted rows.
3. |Z′| = 6 with w_3 = 10: the third top is not located.

```json
{"session": 98, "item": "R+E+G",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with six zero weights besides stage 1 (|Z'| = 6, W_4 = 0): framed by hand proof, not closed; synthesis G reissued. Session 97 refereed: 97.1, 97A, 97B, 97C stand (slip in 97B(c): the second value is w = (1+3c_10)/4, conclusion unchanged; gap in 97.1(b) filled: all node totals at nonzero nodes are nonzero). New Proposition 98.1 (any T): (a) stages 1, the four weighted stages w_1<w_2<w_3<w_4 below 12, and 12 sit on six distinct nodes; (b) N restricted to the three zero-weight stages X_0 = Z' minus {2,3,4} is an isomorphism (general formula dim N|_X = |X| - dim(D_4 intersect R^X)); (c) every degree-5 defect is a multiple of c*D(c) on the weighted stages; (d) w_4 = 11, Delta_2(11) = b_11 (1-w)^2/2 != 0, and w_3 is a top of N, carried by Delta_phi* with phi* = (t-1)(t-w)(t-(1+w)/2), value b_{w_3} (v-1)^2 (v-w)^2/4; (e) at most one zero-weight stage lies above w_3, so w_3 is 9 or 10 (the top zero-weight stage must be used by stage 11, else it can be deleted; then all Delta_phi are proportional on those stages, against (b)); (f) if w_3 = 9: a_{11,10} != 0, tops of N are 11, 10, 9, N = span(Delta_2, Delta_3, Delta_4), N_5 = span(Delta_2, Delta_3), Delta_2 A = (3/2) Delta_3 - (2+w) Delta_2 and (c-w) Delta_2 is an explicit multiple of Delta_3 - (2(2+w)/3) Delta_2. Script CX checks the algebra (outcome unknown). Synthesis G: master table, chains for every empty leaf, open leaves with reduced systems and pending scripts CI-CW, what non-existence for c_12 = 1 still needs, what c_12 != 1 needs, ledger. Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited, needs an exact elimination); (B4) pending CW; |Z'| = 4 with dim W_4 = 1; |Z'| = 5; |Z'| = 6 (framed); M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled through session 97", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty; (B4) reduced to CW; |Z'| = 6 framed (98.1); open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, 6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C, 95A(i))", "G": "reissued in this session (3.2-3.6 and the master table); final corrections planned for the last session", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: referee 98.1 and continue |Z'| = 6 from 98.1(f); then final corrections to G",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 97.1 [CHECKED, one gap filled].**
- (a) stands.
- (b) concludes g(z) = λ·zD(z) from B_z·g(z) = λ·B_z·zD(z), so it needs B_z ≠ 0 at every nonzero node.
- This holds. The weights B_z form a rule of degree 8 on the six nodes of U ∪ {12}.
  - If b_1 ≠ 0 and some other total vanished, five nodes including 0 and 1 would carry degree 8. BL excludes that.
  - If b_1 = 0, the five remaining totals are all needed, since degree 8 needs five nodes.

**Theorem 97A [CHECKED].** I recomputed every step.
- Stage 4: a_43 = 4u, Y_4 = −2u², Aq = (u − c)q, d_4 = (x² − u² + uc/2)Y.
- Step 1: the linear system gives Y_5(2v − 4u) = v²(v − 2u), and the residual is −v²(v − u)(v − 2u)/4.
- Step 2: the residual is −γ²(γ − 2)²u⁴/4, and row 5 = (u/3, 0, 4u/3, u/3).
- Step 4: the three stage-5 values are 4u⁵/15, 4u⁵/15, −4u⁵/15, and F_d(2u) = 0.
- Step 5: 120D(2u)F_d(y) = −2y·[38C].
- Step 6: Ξ vanishes at 0, 2u, y, and the three identical-row cases hold (a_8·q = 0 fixes a_84 once a_87 = 0).
- One remark: the leading coefficient of Ξ is 1/5 + λ, so Ξ_2 can drop to degree 1. Script CW's root finder strips leading zeros, so this is harmless.

**Theorem 97B [CHECKED, one slip].**
- In (c), with ω = 1 − w and h = 1 − c_10: ℓ = 1 gives ω = 2h/3, and ℓ = t − 1 gives ω = 3h/4. So the second value is w = (1 + 3c_10)/4, not (1 + c_10)/2. Both conditions still force h = 0, so the conclusion stands.
- (a), (b), (d) to (g) stand. In (b), stage 11 lies in a class of size ≥ 2 because Δ_2 ∈ N_6 ⊂ R and Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0.

**Corollary 97C and Script CW [CHECKED as text].** The script printed in session 97 is split by a continuation marker at the line `rts = list(set(sp`. Whoever runs it must join the two halves there and delete the inserted fence and comment line.

## 3. Work

### 3.1 Proposition 98.1: the frame of |Z′| = 6

**Setting.** 12 stages, order 9, D(1), c_12 = 1, M = 0, m = 1, |Z′| = 6. By 49.1, W_4 = 0, so D_4 = span(1_T, η, cη) lives on Z′, with T ⊂ Z′ and {2, 3, 4, f} ⊂ Z′ (49C). J = {w_1 < w_2 < w_3 < w_4} ∪ {12} is the set of weighted stages other than stage 1, and U = {1, w_1, …, w_4}. For a cubic φ, Δ_φ = (b∘φ(c))A − b∘∫_c^1 φ; it lies in 𝒩, and Δ_φ = 0 for constant φ.

**(a) [PROOF]** 𝒩 → Ann_{Z′}(D_4) is an isomorphism, and U ∪ {12} has six distinct nodes.
- Onto. Let θ on Z′ kill D_4. The weighted nodes carry degree 8, so U ∪ {12} has at least five node values. Hence a row ρ on U ∪ {12} exists with θ + ρ killing P_4(c), and so E_4.
- κ_4 = b∘K(c) − e_1 lies in N_4, lives on U ∪ {12}, and κ_4(12) = 5b_12 ≠ 0. Subtracting a multiple of it makes the row vanish at stage 12.
- Both spaces have dimension 3 (13A; 6 − 3), so the map is injective. Then no row on U kills P_4(c), and U has five distinct nodes.
- A stage of U at node 1 would leave five weighted nodes including 0 and 1 (b_1 ≠ 0; excluded by BL) or four (b_1 = 0). ∎

**(b) [PROOF]** For X ⊂ Z′, dim(𝒩|_X) = |X| − dim(D_4 ∩ ℝ^X).
- Let V = D_4 ⊂ ℝ^{Z′}. The kernel of V^⊥ → ℝ^X is the annihilator of V|_{Z′∖X} inside ℝ^{Z′∖X}. Its dimension is |Z′| − |X| − 3 + dim(V ∩ ℝ^X).
- For X ⊂ X_0 = Z′ ∖ {2, 3, 4}: a vector α1_T + (β + γc)η vanishing at stages 3, 4 has β = γ = 0, since η_3η_4 ≠ 0 and u ≠ 2u. Vanishing at stage 2 then gives α = 0.
- So 𝒩|_X has dimension |X|, and 𝒩 → ℝ^{X_0} is an isomorphism. ∎

**(c) [PROOF]** For d ∈ D_5 the row b∘d on the five stages of J kills P_3(c). The nodes are distinct and nonzero, so such rows form a line, spanned by b∘c∘D(c) (nonzero at stage 12). Hence d = λ_d·cD(c) on J. Also every defect of degree ≤ 4 vanishes on J. ∎

**(d) [PROOF]**
- If b_11 = 0, D(1) at column 11 gives a_{12,11} = 0. Stage 11 is then unused and unweighted, and deleting it contradicts Butcher's bound. So w_4 = 11.
- Put w = c_11 ≠ 1, k = w_3, v = c_k. With b_12·a_{12,11} = b_11(1 − w):
  - Δ_φ(11) = b_11[(1 − w)φ(1) − ∫_w^1 φ], so Δ_2(11) = b_11(1 − w)²/2.
  - Let H = Z′ ∩ (k, 11). For j ∈ H only stages 11 and 12 carry weight above j, and φ = 1 gives b_11a_{11,j} + b_12a_{12,j} = 0. So Δ_φ(j) = b_11·a_{11,j}·(φ(w) − φ(1)).
  - Δ_φ(k) = b_11a_{11,k}φ(w) + b_12a_{12,k}φ(1) − b_k∫_v^1 φ.
- For φ* = (t − 1)(t − w)(t − (1 + w)/2): φ*(w) = φ*(1) = 0 and ∫_v^1 φ* = −(v − 1)²(v − w)²/4.
- So ν* := Δ_φ* vanishes at 11, 12 and on H, and ν*(k) = b_k(v − 1)²(v − w)²/4 ≠ 0 by (a). Its top is w_3. ∎

**(e) [PROOF]** Let H ≠ ∅ and h = max H.
- If a_{11,h} = 0, then a_{12,h} = 0 as well. Stage h is unused and unweighted: deletion, contradiction.
- Let φ_1 = (t − 1)(t − (1 + 2w)/3) and ν_1 := Δ_{φ_1} = Δ_3 − (2(2 + w)/3)Δ_2 ∈ N_5. Then ∫_w^1 φ_1 = 0 = φ_1(1), so ν_1(11) = 0, and ν_1(j) = b_11a_{11,j}(1 − w)²/3 on H. Its top is h.
- Δ_2, ν_1, ν* have tops 11 > h > w_3, so they span 𝒩.
- On H every one of them is a multiple of (a_{11,j})_j, so dim 𝒩|_H ≤ 1. By (b) it equals |H|. Hence |H| ≤ 1. ∎

**(f) [PROOF]** Let w_3 = 9, so H = {10}.
- The spans are those of (e), and N_5 = span(Δ_2, ν_1) because dim N_5 = 2 (49A).
- Δ_2A ∈ N_5 vanishes at 11, so it is a multiple of ν_1. At stage 10: Δ_2(11)a_{11,10} = (3/2)ν_1(10). So Δ_2A = (3/2)ν_1.
- (c − w)Δ_2 ∈ N_5 vanishes at 11. At stage 10: (c_10 − w)·b_11a_{11,10}(w − 1) = θ′·b_11a_{11,10}(1 − w)²/3, so θ′ = 3(w − c_10)/(1 − w).
- Rows of 𝒩 with top below 10 are multiples of ν*, so (c − c_10)ν_1 = γν* and ν_1A = γ′ν*. ∎

**Remarks.**
- If c_10 ≠ w, then Δ_3 is a linear function of c times Δ_2 off node w. Together with Δ_2A ∈ span(Δ_2, Δ_3), this is the pattern the squeeze note records for the 13-stage families. It is not a contradiction.
- (e) leaves Z′ = {2, 3, 4, f, g, 10} with weighted {w_1, w_2, 9, 11}, or w_3 = 10 with all of X_0 below 10.
- For |Z′| = 5 the same proof of (a) gives dim R = 1: either the six stages of U have distinct nodes, or U has one equal-node pair. (b) holds with dim 𝒩|_{X_0} = 2. Not analysed further.

### 3.2 Synthesis G: the chains behind every empty row (for a write-up)

**Foundations (any c_12 unless marked).**
- Theorem S and Corollary 1 (Appendix 2).
- 58.1 (Fang's Lemma 8), 58.2 (Lemma 5), 58A.
- 8E; 14.1.
- 49.1.
- 59.1 → 59A (c_12 = 1 ⇒ a D(1) twin); BK.
- 95.1 → 95A, 95.2 (Fang's Lemma 6 from Butcher's bound); 96.1 → 96A.
- With D(1): 13A (= 17A; second reader), 42.1 → 42B, 31A, 49A–C.

**Rows, c_12 = 1.**
1. **M = 0, z = 1.**
   - Distinct nodes: Theorem D (session 3; any c_12).
   - Repeated node, L-α: sessions 4–8 (configuration (α), 5A, 5B, 7A, 8C) → 34A, 36A, 38C, 39A, 40B, 41A, 42A → 54.1, 54.2, 54A → 63.1, 63A. Scripts AJ–AR, AN, BC, BF, BN.
2. **M = 0, z = 2, W_3 = 0.** 9B, 10A–C, 12A, 12D; second proof 13B.
3. **M = 2.** 15A, 18C, 19A, 20A, 21A, given Fang's Theorem 2.
4. **M = 1.**
   - z = 0: 24A, 26A, 27A, 27B, 28A–29C, 30A, 31A, 32A, 40A; AD–AF.
   - z = 1: 49B, 53A; BE.
   - m = 2: 21, 22A, 22C, 23 → L-L2, L-K.
   - m ≥ 3: 20B, 67B, 69A.
5. **L-W4.**
   - z = 4: 43, 44A, 44B.
   - z = 5: 45.1, 45A, 45B, 47A (AX, AY), 48A, 50A.
   - z = 6 with T = Z: 48B (AZ), 52.1 (BD).
   - Zero-weight stages off T: 55A–56B, 57.1, 57A (BI), 65.1, 65A–C, 66A.
   - b_1 = 0: 60A (BL), 61.1, 62A (BM), 64A, 64B.
   - Three and four τ-stages: 67A, 68A, 69A–C.
   - Five τ-stages with z = 6: 70A–C, BU.
6. **L-α3Z, M = 0.**
   - |Z′| = 3: 71.1, 71A, 72.1, 72A; BW.
   - Z′ = {2, e}, case (b): 73.1, 73A, 74.1, 74A, 74B, 75.2, 75A; BZ.
   - Case (a), κ = 0 and two nodes: 76.1, 76A, 77A (CB), 78.1, 78.2, 78A, 78B.
   - (Xaκ4): 78C, 79.1 (CD), 80.1, 80A (CE), 82.1–82.3 (CG).
   - (Xaκ7) with b_1 = 0: 81.1, 86.1, 86.2, 86A.
   - Z′ = T: 94.1, 95A, 95B.
   - Z = {1, 2}, the parts closed by proof: 86.2, 86B, 87.1, 91.1, 91.2, 91A, 92.2, 92A, 93A, 93B.

### 3.3 Synthesis G: open leaves for c_12 = 1

**Reduced to scripts (outputs not given).**

| Leaf | Reduced system | Script | Kind |
|---|---|---|---|
| (Xaκ7), b_1 ≠ 0, c_e ≠ 0 or q_5 = 0 or e = 8 | E3(u) = 0 with E2 or E4: two equations, one unknown | CI | exact gcd |
| (Xaκ7-0B) | per real root u of E3: 24 linear equations, 18 unknowns | CJ | high precision |
| (Z12-σ), σ = ∞ | F_1(u) = 0, T(u) = 0 | CM | F_1 exact, T at 50 digits |
| (Z12-σ), finite σ | T(u) = 0 with σ = −F_0/F_1, then 24 × 19 linear test | CN | **grid-limited: a list, not a decision** |
| (Z12-σ), node variant | (N1), (N2), (N3): three equations in (u, σ) | CS | exact gcd |
| (Z12-k0-4) | four polynomial equations in u | CO | exact gcd |
| (Z12-k0-7) | F_0(u) = 0, then 34 linear equations, 19 unknowns | CP | roots exact, test at 40 digits |
| (Z12-R2); (Z12-7), ρ = u | three equations in (u, y); two in u | CQ | exact |
| (Z12-7), ρ = c_6, c_7 | four conditions on (u, ρ) | CR | resultant exact, tests at 70 digits |
| (B4) | (N4): five equations in u, y, r, n | CW | gcd exact, tests at 60 digits |

Algebra checks only: CK, CL, CU, CV and CX (this session). CH and CT are superseded by 84A and 95B.

**Framed, no finite system.**
- **Generic (Z12-σ), finite σ.** One equation T(u) = 0 in one unknown; an exact form of T has not been written. This is the only open piece where the scalar count is square.
- **|Z′| = 4, dim W_4 = 1.** (A4-T): Δ_2 = d(e_2 − e_t) + αμ (96.3). T = {2}: 49C only.
- **|Z′| = 5.** dim R = 1; stage 5 sits at 2u (97A Step 1, weight-free).
- **|Z′| = 6.** 98.1.
- **M = 1, m = 1.** |Z′| = 2 and |Z′| = 3, 4 (49B). No count.
- **L-L2, L-K, L-M1m3.** Frames as in session 81's 3.3. No session of this run worked on them.

No open leaf has a candidate structure.

### 3.4 Synthesis G: what non-existence for c_12 = 1 still needs

1. **Decisions.** CI, CJ, CM, CO, CP, CQ, CR, CS and CW must report no survivor. CK, CL, CU, CV and CX must print ALL PASS.
2. **One exact elimination:** generic finite-σ (Z12-σ). CN alone cannot close it.
3. **Seven groups of leaves closed:** |Z′| = 4 with dim W_4 = 1; |Z′| = 5; |Z′| = 6; M = 1 with m = 1 and z ≥ 2; L-L2; L-K; L-M1m3.
4. **External statements.** Fang's Theorem 2 (M ≤ 2 for z ≤ 1; the M = 2 pair structure) and strict growth. Butcher's bound now carries 95A, 95.2, 96A, 95B and 98.1(d), (e).
5. **An independent reading.** Second-read so far: Theorem S, Corollary 1, Theorem D, 13A with 14.1, 58.1, 59.1, 59A. Priority next: 42B, 31A, 49.1, 49A–C, 69A, 95.1, 96.1; then 63A and 67A–70B; then sessions 83–97, whose only reader was the following session.

### 3.5 Synthesis G: what the case c_12 ≠ 1 needs

Unchanged since session 59, except 95A(i): N_8 = 0 and N_7 has weighted tops for any c_12.

**Known.** Δ_1(12) ≠ 0; dim E_7 ≤ 11; the two alternatives of 59C(b); the fold 59C(e); the lock 58B. The squeeze is one weaker at j = 4 (correction 8).

**Needed.**
1. An analogue of 13A off the lock.
2. Rows M = 1, 2 through the fold.
3. Row M = 0 under the lock.
4. Fang's Theorem 3(4).
5. An audit of which row-only results transfer: 27A, 31A, 69A, 78.2, 86.2, 97A Step 1.

Nothing in this run touched it. I make no conjecture.

### 3.6 Synthesis G: ledger and picture

**Ledger.**
- External, unchecked: Fang's Theorems 1 (growth), 2, 4; Butcher's bound.
- Second reader (ChatGPT check): the sixteen statements of files A, B, C.
- Machine-checked algebra and exact decisions: sessions 1–82 (Appendix 4).
- Hand proofs read once by the same model: everything else through session 97.
- Unread: 98.1.
- Unrun: CH–CX.

**Picture.**
- This run closed by proof: Z′ = T, (Xaκ7) with b_1 = 0, and four pieces of Z = {1, 2}. It reduced (Xaκ7) with b_1 ≠ 0, most of Z = {1, 2}, and (B4) to scripts.
- It did not reach the M = 1 leaves or c_12 ≠ 1, and it left |Z′| = 5, 6 framed only.
- The leaves with many zero weights behave like L-W4 with z = 6, which took sessions 55 to 70.
- **[CONJECTURE]** No 12-stage method of order 9 with c_12 = 1 exists. The evidence is the overdetermined counts wherever a count exists. Two places have no such evidence: finite-σ (Z12-σ), whose scalar system is square, and |Z′| = 6, where 98.1(f) reproduces the 13-stage pattern without contradiction.

## 4. Computations to run

**Script CX (session 98): algebra of Proposition 98.1 and of the correction to 97B(c).**

*Purpose.* It checks:
- the integral of φ*;
- the properties of φ_1;
- the top values Δ_2(11), Δ_3(11), and the ratio 3/2;
- the two integral conditions of 97B(c);
- the dimension statement 98.1(b) on random rational data, for T = {2} and T = {2, t}.

*Confirms.* ALL PASS. *Refutes.* A FAIL on X1 to X3 refutes 98.1(d) to (f); on X4, my correction of 97B(c); on X5, 98.1(b).

*Exact or numerical.* All exact. It decides no leaf. *Expected time.* Under 5 seconds.

```python
import sympy as sp, random
R = sp.Rational
t, v, w, c, b11, a = sp.symbols('t v w c b11 a')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

phis = (t - 1)*(t - w)*(t - (1 + w)/2)
out("X1 int_v^1 phi* = -(v-1)^2 (v-w)^2/4; phi*(w) = phi*(1) = 0",
    sp.expand(sp.integrate(phis, (t, v, 1)) + (v - 1)**2*(v - w)**2/4) == 0
    and sp.expand(phis.subs(t, w)) == 0 and sp.expand(phis.subs(t, 1)) == 0)

phi1 = (t - 1)*(t - (1 + 2*w)/3)
out("X2 phi_1: int_w^1 phi_1 = 0, phi_1(1) = 0, phi_1(w) = (1-w)^2/3, phi_1 = t^2 - (2(2+w)/3) t + const",
    sp.expand(sp.integrate(phi1, (t, w, 1))) == 0 and phi1.subs(t, 1) == 0
    and sp.expand(phi1.subs(t, w) - (1 - w)**2/3) == 0
    and sp.expand(phi1 - (t**2 - R(2, 3)*(2 + w)*t + (1 + 2*w)/3)) == 0)

D2_11 = b11*(1 - w) - b11*(1 - w**2)/2          # uses b12 a_{12,11} = b11 (1-w)
D3_11 = b11*(1 - w) - b11*(1 - w**3)/3
D2_j = b11*a*(w - 1); D3_j = b11*a*(w**2 - 1)    # zero-weight stage j above w_3, a = a_{11,j}
nu1_j = D3_j - R(2, 3)*(2 + w)*D2_j
thp = 3*(w - c)/(1 - w)                          # c = c_10
out("X3 Delta_2(11) = b11 (1-w)^2/2; nu_1(11) = 0; nu_1(j) = b11 a (1-w)^2/3; "
    "Delta_2(11) a = (3/2) nu_1(j); (c_10 - w) Delta_2(10) = theta' nu_1(10)",
    sp.expand(D2_11 - b11*(1 - w)**2/2) == 0
    and sp.expand(D3_11 - R(2, 3)*(2 + w)*D2_11) == 0
    and sp.expand(nu1_j - b11*a*(1 - w)**2/3) == 0
    and sp.expand(D2_11*a - R(3, 2)*nu1_j) == 0
    and sp.simplify((c - w)*D2_j - thp*nu1_j) == 0)

I0 = sp.integrate((t - 1)*(t - w), (t, c, 1))
I1 = sp.integrate((t - 1)**2*(t - w), (t, c, 1))
out("X4 97B(c): int_c^1 (t-1)(t-w) = 0 iff w = (1+2c)/3; int_c^1 (t-1)^2 (t-w) = 0 iff w = (1+3c)/4 (for c != 1)",
    sp.expand(I0.subs(w, (1 + 2*c)/3)) == 0 and sp.expand(I1.subs(w, (1 + 3*c)/4)) == 0
    and sp.simplify(I1.subs(w, (1 + c)/2)) != 0
    and sp.factor(sp.resultant(sp.cancel(I0/(1 - c)**2), sp.cancel(I1/(1 - c)**3), w)).subs(c, R(1, 3)) != 0)

random.seed(98)
def rq():
    while True:
        z = R(random.randint(-9, 9), random.randint(1, 7))
        if z != 0:
            return z
good = True
for trial in range(8):
    u = rq()
    for variant in (0, 1):                       # 0: T = {2}; 1: T = {2, t}, t the last stage of Z'
        nodes = [rq(), u, 2*u, rq(), rq(), rq()] # stages 2, 3, 4, f, g, g'
        ind = [1, 0, 0, 0, 0, 0]
        if variant == 1:
            ind = [1, 0, 0, 0, 0, 1]; nodes[5] = nodes[0]
        eta = [0] + [rq() for _ in range(5)]     # eta_2 = 0, eta_3 eta_4 != 0
        V = sp.Matrix([ind, eta, [nodes[i]*eta[i] for i in range(6)]])
        ns = V.nullspace()
        Nm = sp.Matrix.hstack(*ns).T             # rows: Ann_{Z'}(D_4)
        good = good and V.rank() == 3 and len(ns) == 3 \
            and Nm[:, 3:6].rank() == 3 and Nm[:, 4:6].rank() == 2 and Nm[:, 5:6].rank() == 1
out("X5 98.1(b): Ann_{Z'}(D_4) restricted to X_0 = {f, g, g'} has rank 3, to two of them rank 2 "
    "(8 random rational cases, T = {2} and T = {2,t})", good)

print("VERDICT: all checks exact; this script checks algebra only and decides no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Script CW (session 97).** It is unchanged and still decides (B4); before running it, join it at the split line as described in section 2.


---

<!-- session 99, 2026-12-16 12:48, 9 min -->

## 1. STATE

**Headline.** Nothing was run, and no output of Scripts CH to CX was given to me. Session 98 is refereed and stands. New: Proposition 99.1 cuts the sub-leaf |Z′| = 6 of L-α3Z into a spread branch (6-S) and a concentrated branch (6-C); neither is closed. Synthesis G is carried in compact form in 3.3 to 3.6, so that session 100 can correct it without session 98's text.

- **R [CHECKED].** Proposition 98.1 (a) to (f), every constant.
- **Proposition 99.1 [PROOF, given 13A, 49C, 31.1, the (α3) data, 98.1(a)].** Setting: 12 stages, order 9, D(1), c_12 = 1, M = 0, m = 1, |Z′| = 6, any T. Write Z′ = {2, 3, 4, f, g, g′}, Y = Z′ ∖ {2}, η = A1_T, w = c_11. Exactly one of the following holds.
  - **(6-S) spread.** Y sits on five distinct nodes and Δ_2η ≠ 0 at all five stages. Then:
    - T = {2} and Δ_2(2) = 0;
    - Δ_2(i)η_i = κ/Π_Y′(c_i) on Y with κ ≠ 0, and η = Q(c) on Y with Q a polynomial of degree ≤ 3;
    - 𝒩 = P_2(c)∘Δ_2, Δ_3 = (linear in c)·Δ_2 and Δ_2A = β(c − w)Δ_2.

    This is the 13-stage pattern of the squeeze note with c_11 in the place of c_12.
  - **(6-C) concentrated.** All node sums of Δ_2∘η vanish. Then Δ_2 is carried by the node values in {c_g, c_g′}, with zero node sums; w is one of them, and a zero-weight stage at node w carries Δ_2.
- **Corollary 99.2 [PROOF]** (w_3 = 9, so g′ = 10). With v = c_9:
  - (R9′): b_11·a_{11,10}·a_{10,9}·(1 − w) = b_9(1 − v)²(w − v)/2, so a_{10,9} ≠ 0;
  - (R9): 2b_11·a_{11,9}·(1 − w)²(v − c_10) = b_9(1 − v)²(v − w)(1 + 2c_10 − 3w);
  - in (6-S): c_10 ≠ w, Δ_2(9) ≠ 0, v ∉ {w, c_10}, and ν* is a nonzero multiple of (c − w)(c − c_10)Δ_2;
  - in (6-C): either (C1) c_10 = w and Δ_2 sits on node w alone, or (C2) c_g = w ≠ c_10, Δ_2 sits on {w, c_10}, ν_1 sits on node c_10, and **w = (1 + 2v)/3**.
- No finite system for |Z′| = 6 yet. In (6-S) the dimension counts are met with equality (Remark 99.3), so only the row equations can decide it.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| Z′ = {2,e}, all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 86A; BZ, CB, CD, CE, CG |
| (Xaκ7), b_1 ≠ 0 | reduced to scripts, CI and CJ pending | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0, σ = ∞ | reduced to scripts, CM and CO–CS pending | 89–93 |
| Z = {1,2}: generic (Z12-σ), finite σ | open: square scalar system; CN is grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| \|Z′\| = 4, W_4 = 0 (B4) | reduced to a deciding script, CW pending | 96.2, 97.1, 97A–C |
| \|Z′\| = 4, dim W_4 = 1 | open: framed | 49C, 96.3 |
| \|Z′\| = 5 | open: dim R = 1 only | 49C, 96.2(a) |
| **\|Z′\| = 6** | **open: branches (6-S), (6-C); tops for w_3 = 9** | **98.1, 99.1, 99.2** |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty | 58B, 59A, 59C, 95A(i) |

No leaf has produced a 12-stage method. (6-S) is a consistent-looking shape; it has not been tested as a candidate.

**Resting on.** Cited and not visible to me: 13A, 49A (dim N_5 = 2), 49C ({2, 3, 4, f} ⊂ Z′), 31.1 (η_f ≠ 0), the (α3) data (η_3η_4 ≠ 0; 3, 4 ∉ T; u ≠ 0). I re-prove "τ is a multiple of 1_T" in 3.1.

**Agenda.**
- R: settled through session 98. Session 99 (99.1, 99.2) is unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged since sessions 59 and 95.
- G: issued in compact final form in 3.3 to 3.6 with the table above. Session 98's 3.2 to 3.6 remain the long form.

**Where session 100 should start.**
1. Referee 99.1. Check hardest the step "(c − c_g)(c − c_g′)Δ_2 vanishes on Z′, hence is zero", which uses the injectivity of 98.1(a), and the exclusion of T ≠ {2} in (6-S).
2. Correct G (3.3 to 3.6), and enter script outputs if they are given.
3. If room remains, work on (6-C) with w_3 = 9, case (C2). Its two single-node rows of N_5 are ρ′ at node w with top 11 and ρ at node c_10 with top 10, with ρA + ρ′A = −((1 − w)/2)ρ. This is the frame of 12A and 75.2, so try the two-top fold on columns w_2 and w_1.
4. (6-S) needs the level-5 row equations of 80.1 and 97A, applied to the weighted rows w_1, w_2, 9 with q = Q(c) on Y.

```json
{"session": 99, "item": "R+E+G",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0 with six zero weights besides stage 1 (|Z'| = 6, W_4 = 0): cut into two branches by hand proof, not closed; synthesis G issued in compact final form. Session 98 refereed: 98.1 (a)-(f) stand. New Proposition 99.1 (any T, any w_3; Z' = {2,3,4,f,g,g'}, Y = Z' minus {2}, eta = A 1_T): the row Delta_2*eta lives on Y and kills cubics, so exactly one of: (6-S) Y on five distinct nodes with Delta_2*eta nonzero at all five; then T = {2}, Delta_2(2) = 0, Delta_2(i) eta_i = kappa/Pi_Y'(c_i), eta = Q(c) on Y with deg Q <= 3 (from Delta_2.(eta*eta) = 0), N = P_2(c)*Delta_2, Delta_3 = (linear in c) Delta_2 and Delta_2 A = beta (c - c_11) Delta_2: the 13-stage pattern of the squeeze note one stage lower, with every dimension bound met with equality (Remark 99.3), so not excluded by counts; or (6-C) all node sums of Delta_2*eta vanish; then Delta_2 is carried by the node values of g, g' only (injectivity of N on Z'), with zero node sums, c_11 is one of them and a zero-weight stage at the node of stage 11 carries Delta_2. Corollary 99.2 (w_3 = 9, g' = 10): a_{10,9} != 0 with b_11 a_{11,10} a_{10,9} (1-w) = b_9 (1-v)^2 (w-v)/2; relation (R9) fixes a_{11,9}; in (6-S) c_10 != w, Delta_2(9) != 0 and nu* is a multiple of (c-w)(c-c_10) Delta_2; in (6-C) either (C1) c_10 = w with Delta_2 on node w alone, or (C2) c_g = w != c_10 with Delta_2 on {w, c_10} and w = (1+2v)/3 (w = c_11, v = c_9). Script CY checks the algebra (outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited, needs an exact elimination); (B4) pending CW; |Z'| = 4 with dim W_4 = 1; |Z'| = 5; |Z'| = 6 in branches (6-S), (6-C); M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No 12-stage method found; (6-S) is a consistent-looking shape, untested. Nothing run.",
 "status": {"R": "settled through session 98", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty; (B4) reduced to CW; |Z'| = 6 cut into (6-S), (6-C) (98.1, 99.1, 99.2); open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, 6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C, 95A(i))", "G": "issued in compact final form in this session (3.3-3.6 and the master table); session 98's 3.2-3.6 are the long form", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "G: final corrections; then E: referee 99.1 and continue (6-C), case (C2), by the two-top fold",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 98.1 [CHECKED].** I re-derived each part from the setting.

- **(a)** E_4 = P_4(c) + D_4, and D_4 vanishes off Z′. So for θ on Z′ killing D_4, five moment conditions on U ∪ {12} give ρ, and κ_4 (with κ_4(12) = 5b_12) clears stage 12.
  - Both spaces have dimension 3, so the kernel is zero. The kernel is the set of rows on U killing P_4(c), so U has five distinct nodes.
  - This also covers b_1 = 0 with a weighted stage at node 0: U would then have four node values.
- **(b)** The kernel count is right: |Z′| − |X| − 3 + dim(V ∩ ℝ^X). It uses u ≠ 0 and η_3η_4 ≠ 0.
- **(c)** Rows on five distinct nonzero nodes killing P_3 form a line, and b∘cD(c) is on it, with a nonzero entry at stage 12.
- **(d)** An antiderivative of φ* is ((t − 1)(t − w))²/4, which gives the stated integral. Δ_φ(12) = 0 for every φ. Δ_2(11) = b_11(1 − w)²/2.
- **(e)** H is the whole interval of stages between w_3 and 11, so max H = 10, and above stage 10 only stages 11 and 12 exist.
  - ∫_w^1 φ_1 = (1 − w)²[(1 − w)/3 − (1 − w)/3] = 0 and φ_1(w) = (1 − w)²/3.
  - H ⊂ X_0, because w_3 ≥ 7.
- **(f)** The ratio 3/2, the value θ′ = 3(w − c_10)/(1 − w), and the memberships cν_1, ν_1A ∈ 𝒩 hold.

**Session 98's sketch for w_3 = 9** is confirmed and made precise by 99.1: it is branch (6-S). The sketch missed the other branch.

**Script CX [CHECKED as text].** Its five checks match the formulas above.

## 3. Work

### 3.1 Proposition 99.1: the dichotomy for |Z′| = 6

**Setting.** As in 98.1. Z′ = {2, 3, 4, f, g, g′}, where f is the first stage off T with node outside {0, u, 2u}, and η_f ≠ 0 (31.1). T ⊂ {2, g, g′}, since T ⊂ Z′ and 3, 4, f ∉ T. Y = Z′ ∖ {2}.

**Step 0 [PROOF]: τ = τ_2·1_T.**
- Suppose τ is not a multiple of 1_T. τ and τ∘τ are then independent vectors on T.
- Aτ and c∘Aτ are independent of them and of each other: at stages 3, 4 ∉ T they take the values (Aτ)_3·(1, u) and (Aτ)_4·(1, 2u), with (Aτ)_3(Aτ)_4 ≠ 0.
- That gives dim D_4 ≥ 4, against 13A.
- So 1_T ∈ D_2 and η = A1_T ∈ D_3. Since W_4 = 0, η vanishes off Z′. Also η_2 = 0, so η lives on Y.

**Step 1 [PROOF]: the row λ := Δ_2∘η.** c^kη has degree k + 3, and Δ_2 kills E_6. So λ, a row on the five stages of Y, kills P_3(c).
- If Y has at most four node values, every node sum of λ vanishes (Vandermonde).
- If Y has five distinct nodes, the solutions form the line spanned by (1/Π_Y′(c_i))_i. So λ = 0, or λ_i ≠ 0 at all five stages.

This gives exactly two cases: (6-S), five distinct nodes and λ ≠ 0; or (6-C), all node sums of λ vanish.

**Step 2 [PROOF]: branch (6-S).**
- λ_i = κ/Π_Y′(c_i) with κ ≠ 0, so Δ_2(i) ≠ 0 and η_i ≠ 0 on Y.
- Δ_2|_Y is nonzero on five distinct nodes, so Δ_2, cΔ_2, c²Δ_2 are independent. They lie in 𝒩 (dimension 3), so 𝒩 = P_2(c)∘Δ_2.
- T = {2}. Suppose g ∈ T.
  - Then g′ ∉ T, because the five nodes are distinct.
  - Δ_2 kills τ∘E_4, so ρ_T := 1_T∘Δ_2 lies in N_4. It vanishes at stage 12, so ρ_T = ω(c)∘Δ_2 with ω a quadratic.
  - ρ_T vanishes at 3, 4, f, g′, where Δ_2 ≠ 0, and these are four distinct nodes. So ω = 0, while ρ_T(g) = Δ_2(g) ≠ 0. Contradiction.
- Δ_2·τ = 0 then gives Δ_2(2) = 0.
- η∘η has degree 6, so 0 = Δ_2·(η∘η) = κ·Σ_Y η_i/Π_Y′(c_i). This is the fourth divided difference of η on the five nodes. So η = Q(c) on Y with deg Q ≤ 3.
- N_5 has dimension 2 and contains Δ_2 and cΔ_2, so N_5 = P_1(c)∘Δ_2. It contains Δ_3 and Δ_2A. Since (Δ_2A)(11) = 0 and Δ_2(11) ≠ 0, Δ_2A = β(c − w)Δ_2. ∎

**Step 3 [PROOF]: branch (6-C).**
- Let x ∈ {3, 4, f} with Δ_2(x) ≠ 0. Then λ_x ≠ 0, so another stage of Y at node c_x carries λ. Stages 3, 4, f have distinct nodes, so that stage is g or g′, and c_x ∈ {c_g, c_g′}.
- Δ_2·τ = 0 gives Σ_T Δ_2 = 0. If Δ_2(2) ≠ 0, then T ≠ {2}, and c_2 is the node of g or g′.
- So every stage of Z′ carrying Δ_2 has its node in {c_g, c_g′}.
- The row (c − c_g)(c − c_g′)Δ_2 lies in 𝒩 and vanishes on Z′. By 98.1(a), 𝒩 → ℝ^{Z′} is injective, so the row is zero: Δ_2 sits on the node values c_g, c_g′.
- Δ_2 kills P_6(c) and has at most two node values, so its node sums vanish. Δ_2(11) ≠ 0 gives w ∈ {c_g, c_g′}.
- Stage 11 is the only weighted stage at node w (98.1(a)), so the zero-weight stages at node w carry total −Δ_2(11) ≠ 0. ∎

**Remark 99.3 (counts in (6-S), not a proof of anything).** The vectors e_2, q∘P_k(c) on Y, and c∘D(c)∘P_{k−1}(c) give 7, 9, 10 independent vectors in D_6, D_7, D_8, provided c∘D(c) is a full degree-5 defect, as session 8 states for (α). These are the squeeze bounds for s = 12. So (6-S) meets the squeeze with equality at levels 6 to 8, as the 13-stage families do one stage higher. No dimension count excludes it.

### 3.2 Corollary 99.2: the tops for w_3 = 9

Here g′ = 10, H = {10}, v = c_9. From 98.1(f): cΔ_2 = wΔ_2 + θ′ν_1, (c − c_10)ν_1 = γν*, Δ_2A = (3/2)ν_1.

**Values at stage 9 [PROOF].** Stage 10 has zero weight, so D(1) at column 9 gives b_12a_{12,9} = b_9(1 − v) − b_11a_{11,9}. Then:
- Δ_2(9) = b_11a_{11,9}(w − 1) + b_9(1 − v)²/2;
- ν_1(9) = b_11a_{11,9}(1 − w)²/3 − b_9(1 − v)²(w − v)/3, using ∫_v^1 φ_1 = (1 − v)²(w − v)/3.

**(R9′) [PROOF].** (Δ_2A)(9) = Δ_2(10)a_{10,9} + Δ_2(11)a_{11,9}, with Δ_2(10) = b_11a_{11,10}(w − 1). Setting this equal to (3/2)ν_1(9), the a_{11,9} terms cancel and (R9′) is left. Its right side is nonzero, since v ≠ 1 and v ≠ w.

**(R9) [PROOF].** (v − w)Δ_2(9) = θ′ν_1(9), multiplied by 2(1 − w), is (R9).

**(6-S) [PROOF].** 𝒩 = P_2(c)∘Δ_2 has dimension 3, so θ′γ ≠ 0 and (c − w)(c − c_10)Δ_2 = θ′γν*. Hence c_10 ≠ w, and ν*(9) ≠ 0 gives Δ_2(9) ≠ 0 and v ∉ {w, c_10}.

**(6-C) [PROOF].** The carrier nodes lie in {c_g, c_10} and include w; c_10 is a carrier node, since Δ_2(10) ≠ 0.
- (C1) c_10 = w. Then θ′ = 0 and (c − w)Δ_2 = 0.
- (C2) c_10 ≠ w. Then c_g = w, and ν_1 = (c − w)Δ_2/θ′ sits on node c_10.
  - If v ≠ c_10, then Δ_2(9) = ν_1(9) = 0. Eliminating a_{11,9} gives b_9(1 − v)²(1 + 2v − 3w)/6 = 0.
  - If v = c_10, (R9) gives 1 + 2c_10 − 3w = 0.
  - In both cases w = (1 + 2v)/3. ∎

**Lead [SKETCH] for (C2).** ρ′ = 1_{node w}∘Δ_2 and ρ = 1_{node c_10}∘Δ_2 are zero-sum single-node rows of N_5, with tops 11 and 10. Also 𝒩 = span(ρ′, ρ, ν*) and ρA + ρ′A = −((1 − w)/2)ρ. At a weighted column j with c_j ∉ {w, c_10}, the column identity on 𝒬 = (t − 1)P_2 reads

b_9a_{9j}δ_v + b_11a_{11,j}δ_w − b_jI_{c_j} = (ν*(j)/ν*(9))·(b_11a_{11,9}δ_w − b_9I_v).

This is one relation among four functionals on a three-dimensional space, the mechanism of 56A and 75.2.

### 3.3 Synthesis G: chains behind the empty rows

**Foundations.** Theorem S and Corollary 1; 58.1, 58.2, 58A; 8E; 14.1; 49.1; 59.1 → 59A; 95.1 → 95A, 95.2; 96.1 → 96A. With D(1): 13A (= 17A), 42.1 → 42B, 31A, 49A–C.

**Rows, c_12 = 1.**
1. **M = 0, z = 1.** Theorem D. L-α: sessions 4–8 → 34A, 36A, 38C, 39A, 40B, 41A, 42A → 54.1, 54.2, 54A → 63.1, 63A. Scripts AJ–AR, AN, BC, BF, BN.
2. **M = 0, z = 2, W_3 = 0.** 9B, 10A–C, 12A, 12D; second proof 13B.
3. **M = 2.** 15A, 18C, 19A, 20A, 21A, given Fang's Theorem 2.
4. **M = 1.**
   - z = 0: 24A, 26A, 27A, 27B, 28A–29C, 30A, 31A, 32A, 40A; AD–AF.
   - z = 1: 49B, 53A; BE.
   - m = 2: 21, 22A, 22C, 23.
   - m ≥ 3: 20B, 67B, 69A.
5. **L-W4.**
   - z = 4: 43, 44A, 44B.
   - z = 5: 45.1, 45A, 45B, 47A, 48A, 50A; AX, AY.
   - z = 6 with T = Z: 48B, 52.1; AZ, BD.
   - Zero-weight stages off T: 55A–56B, 57.1, 57A, 65.1, 65A–C, 66A; BI.
   - b_1 = 0: 60A, 61.1, 62A, 64A, 64B; BL, BM.
   - Three and four τ-stages: 67A, 68A, 69A–C.
   - Five τ-stages with z = 6: 70A–C; BU.
6. **L-α3Z, M = 0.**
   - |Z′| = 3: 71.1, 71A, 72.1, 72A; BW.
   - Z′ = {2, e}, case (b): 73.1, 73A, 74.1, 74A, 74B, 75.2, 75A; BZ.
   - Case (a), κ = 0 and two nodes: 76.1, 76A, 77A, 78.1, 78.2, 78A, 78B; CB.
   - (Xaκ4): 78C, 79.1, 80.1, 80A, 82.1–82.3; CD, CE, CG.
   - (Xaκ7) with b_1 = 0: 81.1, 86.1, 86.2, 86A.
   - Z′ = T: 94.1, 95A, 95B.
   - Z = {1, 2}, the parts closed by proof: 86.2, 86B, 87.1, 91.1, 91.2, 91A, 92.2, 92A, 93A, 93B.

### 3.4 Synthesis G: open leaves for c_12 = 1

**Reduced to scripts (no output given).**

| Leaf | Reduced system | Script | Kind |
|---|---|---|---|
| (Xaκ7), b_1 ≠ 0: c_e ≠ 0, or q_5 = 0, or e = 8 | E3(u) = 0 with E2 or E4 | CI | exact gcd |
| (Xaκ7-0B) | per real root u: 24 linear equations, 18 unknowns | CJ | high precision |
| (Z12-σ), σ = ∞ | F_1(u) = 0, T(u) = 0 | CM | F_1 exact, T at 50 digits |
| (Z12-σ), finite σ | T(u) = 0, then a 24 × 19 linear test | CN | **grid-limited: a list, not a decision** |
| (Z12-σ), node variant | three equations in (u, σ) | CS | exact gcd |
| (Z12-k0-4); (Z12-k0-7) | four equations in u; F_0(u) = 0 then 34 × 19 | CO; CP | exact; roots exact, test at 40 digits |
| (Z12-R2); (Z12-7) | polynomial conditions on (u, y), (u, ρ) | CQ, CR | exact, tests at 70 digits |
| (B4) | five equations in u, y, r, n | CW | gcd exact, tests at 60 digits |

- Algebra checks only: CK, CL, CU, CV, CX, CY.
- Superseded: CH (by 84A) and CT (by 95B).
- CW must be joined at its split line `rts = list(set(sp` before it is run.

**Framed, no finite system.**
- Generic (Z12-σ), finite σ: one equation T(u) = 0 in one unknown; no exact form of T is written.
- |Z′| = 4 with dim W_4 = 1: (A4-T) (96.3), and T = {2} (49C only).
- |Z′| = 5: dim R = 1.
- |Z′| = 6: (6-S) and (6-C) of 99.1. For w_3 = 9 the tops are known (98.1(f), 99.2). For w_3 = 10 the third top is not located.
- M = 1, m = 1, z ≥ 2 (49B); L-L2; L-K; L-M1m3: frames as in session 81's 3.3. This run did not work on them.

### 3.5 Synthesis G: what is still needed

**For non-existence with c_12 = 1.**
1. The nine decisions CI, CJ, CM, CO, CP, CQ, CR, CS, CW report no survivor, and the six algebra checks print ALL PASS.
2. One exact elimination for the generic finite-σ part of (Z12-σ).
3. Seven groups of leaves closed: |Z′| = 4 with dim W_4 = 1; |Z′| = 5; |Z′| = 6; M = 1 with m = 1 and z ≥ 2; L-L2; L-K; L-M1m3.
4. External statements proved or checked: Fang's Theorem 2 (M ≤ 2 for z ≤ 1; the M = 2 pair structure), strict growth, Butcher's bound (it now carries 95A, 95.2, 95B, 96A, 98.1).
5. An independent reading.
   - Second-read so far: Theorem S, Corollary 1, Theorem D, 13A with 14.1, 58.1, 59.1, 59A.
   - Next: 42B, 31A, 49.1, 49A–C, 69A, 95.1, 96.1.
   - Then 63A and 67A–70B.
   - Then sessions 83 to 99.

**For c_12 ≠ 1.** Unchanged since session 59, plus 95A(i).
- Known: Δ_1(12) ≠ 0; dim E_7 ≤ 11; the alternatives of 59C(b); the fold 59C(e); the lock 58B; the squeeze one weaker at j = 4.
- Needed:
  - an analogue of 13A off the lock;
  - rows M = 1, 2 through the fold;
  - row M = 0 under the lock;
  - Fang's Theorem 3(4);
  - an audit of which row-only results transfer (27A, 31A, 69A, 78.2, 86.2, 97A Step 1).
- This run did not touch it.

### 3.6 Synthesis G: ledger and picture

**Ledger.**
- External, unchecked: Fang's Theorems 1, 2, 4; Butcher's bound.
- Second reader: the sixteen statements of files A, B, C.
- Machine-checked: sessions 1 to 82 (Appendix 4).
- Hand proofs read once by the same model: sessions 83 to 98.
- Unread: 99.1, 99.2.
- Unrun: CH to CY.

**Picture.**
- This run closed by proof: Z′ = T, (Xaκ7) with b_1 = 0, and four pieces of Z = {1, 2}.
- It reduced (Xaκ7) with b_1 ≠ 0, most of Z = {1, 2}, and (B4) to scripts, and it framed |Z′| = 6.
- It did not reach the M = 1 leaves or the case c_12 ≠ 1.
- **[CONJECTURE]** No 12-stage method of order 9 with c_12 = 1 exists. The evidence is the overdetermined counts where a count exists.
- Two places lack that evidence: finite-σ (Z12-σ), whose scalar system is square, and (6-S), which reproduces the 13-stage pattern and meets every dimension bound with equality. If a 12-stage method exists with c_12 = 1, these are the places to look. Neither has been tested with an explicit ansatz.

## 4. Computations to run

**Script CY (session 99): algebra of Proposition 99.1 and Corollary 99.2.**

*Purpose.* It checks:
- the stage-9 values of Δ_2 and ν_1, and ∫_v^1 φ_1;
- the relations (R9) and (R9′);
- the elimination that gives w = (1 + 2v)/3 in (C2);
- the two linear-algebra facts of Step 1: on five distinct nodes the rows killing P_3 form the line 1/Π′; with one repeated node they are the pair difference;
- the divided-difference fact of Step 2.

*Confirms.* ALL PASS. *Refutes.* A FAIL on Y1 to Y4 refutes 99.2; on Y5 or Y6, Steps 1 and 2 of 99.1.

*Exact or numerical.* All exact. It decides no leaf. *Expected time.* Under 5 seconds.

```python
import sympy as sp, random
R = sp.Rational
t, v, w, c, b9, b11, a119, a1110, a109 = sp.symbols('t v w c b9 b11 a119 a1110 a109')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

phi1 = (t - 1)*(t - (1 + 2*w)/3)
I1 = sp.integrate(phi1, (t, v, 1))
out("Y1 int_v^1 phi_1 = (1-v)^2 (w-v)/3", sp.expand(I1 - (1 - v)**2*(w - v)/3) == 0)

b12a129 = b9*(1 - v) - b11*a119                       # D(1) at column 9, b_10 = 0
D2_9 = b11*a119*w + b12a129 - b9*(1 - v**2)/2
nu1_9 = b11*a119*phi1.subs(t, w) + b12a129*phi1.subs(t, 1) - b9*I1
out("Y2 Delta_2(9) = b11 a119 (w-1) + b9 (1-v)^2/2; nu_1(9) = b11 a119 (1-w)^2/3 - b9 (1-v)^2 (w-v)/3",
    sp.expand(D2_9 - (b11*a119*(w - 1) + b9*(1 - v)**2/2)) == 0
    and sp.expand(nu1_9 - (b11*a119*(1 - w)**2/3 - b9*(1 - v)**2*(w - v)/3)) == 0)

thp = 3*(w - c)/(1 - w)                               # c = c_10
r9 = sp.together(2*(1 - w)*((v - w)*D2_9 - thp*nu1_9)
                 + 2*b11*a119*(1 - w)**2*(v - c) - b9*(1 - v)**2*(v - w)*(1 + 2*c - 3*w))
D2_10 = b11*a1110*(w - 1); D2_11 = b11*(1 - w)**2/2
r9p = D2_10*a109 + D2_11*a119 - R(3, 2)*nu1_9 \
      - (-b11*a1110*a109*(1 - w) + b9*(1 - v)**2*(w - v)/2)
out("Y3 (R9) and (R9') are the stage-9 entries of (c-w)Delta_2 = theta' nu_1 and Delta_2 A = (3/2) nu_1",
    sp.simplify(r9) == 0 and sp.expand(r9p) == 0)

sol = sp.solve(sp.Eq(D2_9, 0), a119)[0]
out("Y4 Delta_2(9) = 0 and nu_1(9) = 0 force b9 (1-v)^2 (1+2v-3w)/6 = 0",
    sp.simplify(nu1_9.subs(a119, sol) - b9*(1 - v)**2*(1 + 2*v - 3*w)/6) == 0)

random.seed(99)
def distinct(n):
    s = set()
    while len(s) < n:
        s.add(R(random.randint(-12, 12), random.randint(1, 7)))
    return list(s)
good5, good6 = True, True
for trial in range(6):
    nd = distinct(5)
    V = sp.Matrix(4, 5, lambda k, i: nd[i]**k)
    ns = V.nullspace()
    piprime = [sp.prod([nd[i] - nd[j] for j in range(5) if j != i]) for i in range(5)]
    lam = sp.Matrix([1/p for p in piprime])
    co = [R(random.randint(-5, 5)) for _ in range(4)]
    Q = lambda z: co[0] + co[1]*z + co[2]*z**2 + co[3]*z**3
    good5 = good5 and len(ns) == 1 and V*lam == sp.zeros(4, 1) \
        and sum(Q(nd[i])/piprime[i] for i in range(5)) == 0 \
        and sum(nd[i]**4/piprime[i] for i in range(5)) == 1
    nd4 = distinct(4); nodes = nd4 + [nd4[random.randint(0, 3)]]
    j = nd4.index(nodes[4])
    V2 = sp.Matrix(4, 5, lambda k, i: nodes[i]**k)
    ns2 = V2.nullspace()
    pair = sp.zeros(5, 1); pair[j] = 1; pair[4] = -1
    good6 = good6 and len(ns2) == 1 and V2*pair == sp.zeros(4, 1)
out("Y5 five distinct nodes: rows killing P_3 are the line 1/Pi'; sum Q/Pi' = 0 for cubics, = 1 for t^4", good5)
out("Y6 five stages on four node values: rows killing P_3 are the pair difference (all node sums zero)", good6)

print("VERDICT: all checks exact; this script checks algebra only and decides no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Scripts CI to CX** are unchanged and still pending. The ones that decide leaves are listed in 3.4.


---

<!-- session 100, 2026-12-16 12:55, 6 min -->

## 1. STATE

**Headline.** Nothing was run, and no output of Scripts CH to CY was given to me. This is probably the last session of the run, so it issues the final synthesis G (3.2 to 3.5, with the master table below). Session 99 is refereed and stands. One new piece of mathematics fixes the bottom of branch (6-S).

- **R [CHECKED].** Proposition 99.1 (Steps 0 to 3) and Corollary 99.2 (every constant) are re-derived. No error.
- **Lemma 100.1 [PROOF, given c_4 = 2c_3 (27A), dim D_3 = 2, dim D_4 = 3, no equal rows].** In shape (α3), a stage 5 outside T = supp τ has c_5 = 2u, and row 5 is a one-parameter family in Y = x·q_5:
  - a_53 = 4u/3 − 4Y/(3u) and a_54 = u/3 + Y/(6u);
  - Y = 0 is Simpson's rule on (0, u, 2u), and Y = −2u² is row 4.

  This re-proves the stage-5 part of 27A and sharpens Step 1 of 97A (node 2u, not "in {0, u, 2u}").
- **Corollary 100.2 [PROOF, given 99.1, 98.1(a)].** In branch (6-S) of |Z′| = 6:
  - stage 5 is weighted (w_1 = 5), at node 2u, with the Simpson row (u/3, 0, 4u/3, u/3);
  - stage 6 is f, has zero weight, sits at a new node y ∉ {0, u, 2u}, and x·q_6 = P(y) with P = t² − t³/(2u);
  - the cubic Q of 99.1 has x·Q(u) = u²/2, x·Q(2u) = −2u², x·Q(y) = P(y);
  - stages 7 to 10 are g, g′, w_2, w_3 in one of five orders (w_3 ∈ {9, 10} by 98.1(e)).
- (6-S) is still open, and no count of unknowns against equations exists for it.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| Z′ = {2,e}, all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 82.3, 86A; BZ, CB, CD, CE, CG |
| (Xaκ7), b_1 ≠ 0 | reduced to scripts; CI, CJ pending | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0, σ = ∞ | reduced to scripts; CM, CO–CS pending | 89–93 |
| Z = {1,2}: generic (Z12-σ), finite σ | open: square scalar system; CN is grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| \|Z′\| = 4, W_4 = 0 (B4) | reduced to a deciding script; CW pending | 96.2, 97.1, 97A–C |
| \|Z′\| = 4, dim W_4 = 1 | open: framed | 49C, 96.3 |
| \|Z′\| = 5 | open: dim R = 1 only | 49C, 96.2(a) |
| \|Z′\| = 6 | open: (6-S) with stages 1 to 6 fixed; (6-C) with cases (C1), (C2) for w_3 = 9 | 98.1, 99.1, 99.2, **100.1, 100.2** |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty | 58B, 59A, 59C, 95A(i) |

No leaf has produced a 12-stage method. Two shapes are not overdetermined by any count made so far, and neither has been tested: finite-σ (Z12-σ) and (6-S).

**Resting on.** Cited and not visible to me: 13A, 24A (d_3 relation), 27A (c_4 = 2c_3), 31.1, 49A, 49C, Fang's Lemma 6 (also 95.2, from Butcher's bound).

**Agenda.**
- R: settled through session 99. 100.1 and 100.2 are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F: open. This run did not work on c_12 ≠ 1.
- G: issued here in final form.
- H: in progress. Lemmas 5, 6, 8 and the 58A rows are proved; Fang's Theorem 2 and strict growth are still external.

**Where the next run should start.**
1. Run Scripts CI to CZ, then enter the nine decisions (3.3).
2. Write an exact elimination for finite-σ (Z12-σ): T(u) = 0 in closed form.
3. (6-S): apply the level-5 row equations to rows 7 to 10 with the bottom of 100.2. If no contradiction appears quickly, treat it as a candidate: write the ansatz and a search script (item 7 of the brief).
4. (6-C), case (C2): the two-top fold (lead in session 99's 3.2).
5. Then the M = 1 leaves and c_12 ≠ 1, which six runs have left almost untouched.

```json
{"session": 100, "item": "R+E+G",
 "verdict": "Final synthesis G issued (master table, chains, open leaves with reduced systems, pending scripts CI-CZ, what non-existence for c_12 = 1 and the case c_12 != 1 still need, ledger). Session 99 refereed: 99.1 and 99.2 stand. New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-S), hand proofs: Lemma 100.1 (shape (alpha3), rows only, given c_4 = 2c_3): a stage 5 off supp tau sits at node 2u, with a_53 = 4u/3 - 4Y/(3u), a_54 = u/3 + Y/(6u), Y = x q_5 (nodes 0 and u give rows equal to rows 1 and 3); Corollary 100.2: in (6-S) stage 5 is the first weighted stage, at node 2u with the Simpson row (u/3, 0, 4u/3, u/3); stage 6 is f with zero weight at a new node y and x q_6 = y^2 - y^3/(2u); the cubic Q is fixed at u, 2u, y; five stage orders remain for stages 7-10. (6-S) not closed and not counted. Script CZ checks the algebra (outcome unknown). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited, needs an exact elimination); (B4) pending CW; |Z'| = 4 with dim W_4 = 1; |Z'| = 5; |Z'| = 6 in branches (6-S), (6-C); M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No 12-stage method found; finite-sigma (Z12-sigma) and (6-S) are consistent-looking shapes, untested. Nothing run.",
 "status": {"R": "settled through session 99; 100.1, 100.2 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty; (B4) reduced to CW; |Z'| = 6 cut into (6-S) (stages 1-6 fixed, 100.2) and (6-C); open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, 6, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 = 1 reduced to D(1) (59A); c_12 != 1 framed only (58B, 59C, 95A(i))", "G": "issued in final form in this session (STATE table and 3.2-3.5)", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: run CI-CZ; exact elimination for finite-sigma (Z12-sigma); (6-S) rows 7-10 at level 5, as a candidate if it does not close; then (6-C) case (C2)",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 99.1 [CHECKED].**

- **Step 0.** With T ⊂ {2, g, g′} and g > 4, (Aτ)_3 = a_32τ_2 and (Aτ)_4 = a_42τ_2. If τ were not a multiple of 1_T, the vectors τ, τ∘τ (on T) and Aτ, c∘Aτ (determinant (Aτ)_3(Aτ)_4·u ≠ 0 at stages 3, 4) would be four independent elements of D_4. So τ = τ_2·1_T.
- **Step 1.** c^kη has degree k + 3 ≤ 6 for k ≤ 3, and η lives on Y. So λ = Δ_2∘η is a row on five stages killing P_3(c).
  - On five distinct nodes the solutions are the multiples of 1/Π_Y′, all of whose entries are nonzero.
  - On fewer node values, all node sums vanish.
  - The case "five nodes and λ = 0" falls into (6-C).
- **Step 2, T = {2}.** If g ∈ T then g′ ∉ T, by distinct nodes. The row 1_T∘Δ_2 kills E_4 (τ∘E_4 ⊂ E_6) and vanishes at stage 12, so it equals ω(c)∘Δ_2 with ω quadratic. ω vanishes at the four distinct nodes of 3, 4, f, g′, where Δ_2 ≠ 0, so ω = 0. But the row is Δ_2(g) ≠ 0 at g. The step is correct.
- **Step 2, the cubic.** Δ_2·(η∘η) = κΣ_Y η_i/Π_Y′(c_i) is κ times the fourth divided difference of η. Correct.
- **Step 3, the flagged step.** (c − c_g)(c − c_g′)Δ_2 kills E_4 and vanishes at stage 12, because Δ_2(12) = 0 under D(1) with c_12 = 1. So it lies in 𝒩. It vanishes on Z′:
  - at 3, 4, f because a nonzero Δ_2 there forces a second λ-carrier at the same node, which can only be g or g′ (η_3η_4η_f ≠ 0, three distinct nodes);
  - at 2 because Σ_TΔ_2 = 0 and T sits on one node;
  - at g, g′ trivially.

  The kernel of 𝒩 → ℝ^{Z′} is the set of rows on U killing P_4(c), which is R = 0 for |Z′| = 6. So the row is zero. Correct.
- **Zero node sums and w ∈ {c_g, c_g′}.** Δ_2 kills P_6(c) on at most two node values, and Δ_2(11) = b_11(1 − w)²/2 ≠ 0 (re-derived from D(1) at column 11).

**Corollary 99.2 [CHECKED].** I recomputed:
- Δ_2(9) and ν_1(9) from D(1) at column 9 with b_10 = 0;
- ∫_w^1 φ_1 = 0, φ_1(w) = (1 − w)²/3, ∫_v^1 φ_1 = (1 − v)²(w − v)/3;
- (R9′) from (Δ_2A)(9) = (3/2)ν_1(9), where the a_{11,9} terms cancel;
- (R9) from (v − w)Δ_2(9) = θ′ν_1(9);
- in (C2), the elimination to b_9(1 − v)²(1 + 2v − 3w)/6 = 0, and the case v = c_10 through (R9).

All hold, given 98.1(f).

**Script CY [CHECKED as text].** Its formulas are those above.

## 3. Work

### 3.1 Lemma 100.1 and Corollary 100.2: the bottom of (6-S)

**Setting.** Shape (α3): x = c_2, u = c_3 ≠ 0, c_4 = 2u (27A), T ∩ {1, …, 4} = {2}, q = Ae_2. D_3 = span(e_2, q) and D_4 = span(e_2, q, cq). Write Y_i = x·q_i.

**Constants from rows 2 to 4 [PROOF].**
- τ_3 = 0 gives q_3 = u²/(2x).
- d_3 = Ac² − c³/3 = αe_2 + βq. Stage 2 gives α = −x³/3, and stage 3 gives β = x² − 2xu/3.
- Row 4: (Ac)_4 = 2u² and d_3(4) = βq_4 give Y_4 = −2u² and a_43 = 4u. So q_4 = −4q_3.
- Aq ∈ D_4 with (Aq)_2 = (Aq)_3 = 0, so Aq = γ(c − u)q. Stage 4 gives 4u·q_3 = γu·q_4, so γ = −1.
- d_4 = Ac³ − c⁴/4 = −(x⁴/4)e_2 + (δ_1 + δ_2c)q. Stage 3 gives δ_1 + δ_2u = x³ − xu²/2, and stage 4 gives δ_1 + 2uδ_2 = x³. So δ_2 = xu/2 and δ_1 = x³ − xu².

**Lemma 100.1 [PROOF].** Let stage 5 ∉ T, with node y and Y = x·a_52. Its four conditions are:

1. τ_5 = 0: Y + u·a_53 + 2u·a_54 = y²/2.
2. d_3(5) = βq_5: u²a_53 + 4u²a_54 = y³/3 − (2u/3)Y.
3. (Aq)_5 = (u − y)q_5: a_53 − 4a_54 = 2(u − y)Y/u².
4. d_4(5) = (δ_1 + δ_2y)q_5: u³(a_53 + 8a_54) = y⁴/4 − (u² − uy/2)Y.

From (1) and (2): a_54 = y³/(6u²) − y²/(4u) + Y/(6u) and a_53 = y²/u − y³/(3u²) − 4Y/(3u). Substituting:

- (3) becomes (2u − y)(y² − 2Y) = 0;
- (4) becomes (2u − y)(y²(2u − y) − 2uY) = 0.

If y ≠ 2u, then Y = y²/2 and Y = P(y) = y² − y³/(2u), so y²(u − y) = 0.
- y = 0 gives Y = a_53 = a_54 = 0: row 5 is the zero row, equal to row 1.
- y = u gives Y = u²/2 and a_53 = a_54 = 0: row 5 equals row 3.

Both are excluded, since no two rows are equal. So y = 2u, with Y free and a_53 = 4u/3 − 4Y/(3u), a_54 = u/3 + Y/(6u). ∎

The same algebra applies to any later stage i ∉ T whose columns below it are 2, 3 and stages at node 2u (with s = Σ a_ij over the columns at 2u in place of a_54). Equation (4) does not see how s is split, so it gives c_i = 2u or Y_i = P(c_i).

**Corollary 100.2 [PROOF].** In (6-S): T = {2}, Y = {3, 4, f, g, g′} sits on five distinct nodes with q ≠ 0 there, and q = 0 on weighted stages (W_4 = 0).

- **Stage 5.** c_5 = 2u = c_4 by 100.1, so 5 ∉ Y. Hence stage 5 is weighted, q_5 = 0, and row 5 is the Simpson row.
- **Stage 6.** Its columns are 2, 3 and {4, 5} at 2u, so c_6 = 2u or Y_6 = P(c_6).
  - If stage 6 is weighted, Y_6 = 0, so c_6 ∈ {0, 2u}. Those are the nodes of the weighted stages 1 and 5, against 98.1(a).
  - So 6 ∈ Y. Then c_6 ∉ {u, 2u} by distinctness, and Y_6 = P(c_6) ≠ 0 excludes c_6 = 0.
  - Hence 6 = f, with y = c_6 ∉ {0, u, 2u} and x·q_6 = P(y) = y²(2u − y)/(2u).
- **Row 6** is fixed by y: a_63 and s = a_64 + a_65 as in 100.1, and a_64 from a_63 − 4a_64 = 2(u − y)P(y)/u² (q_5 = 0).
- **The cubic.** q = Q(c) on Y gives the three stated values of Q. Note that P(2u) = 0 ≠ −2u², so Q ≠ P/x.
- **Stage orders.** Stages 7 to 10 are g, g′, w_2, w_3 with at most one zero-weight stage above w_3: (w_2, g, w_3, g′), (g, w_2, w_3, g′), (w_2, g, g′, w_3), (g, w_2, g′, w_3), (g, g′, w_2, w_3). ∎

**Remark (for (6-C) and |Z′| = 4, 5).** By 100.1, whenever T = {2}, stage 5 sits at node 2u, weighted or not.

### 3.2 Synthesis G: the chains behind the empty rows

**Foundations.** Theorem S and Corollary 1; 58.1, 58.2, 58A; 8E; 14.1; 49.1; 59.1 → 59A; 95.1 → 95A, 95.2; 96.1 → 96A. With D(1): 13A (= 17A), 42.1 → 42B, 31A, 49A–C.

**Rows, c_12 = 1.**
1. **M = 0, z = 1.** Theorem D. L-α: sessions 4–8 → 34A, 36A, 38C, 39A, 40B, 41A, 42A → 54.1, 54.2, 54A → 63.1, 63A. Scripts AJ–AR, AN, BC, BF, BN.
2. **M = 0, z = 2, W_3 = 0.** 9B, 10A–C, 12A, 12D; second proof 13B.
3. **M = 2.** 15A, 18C, 19A, 20A, 21A, given Fang's Theorem 2.
4. **M = 1.**
   - z = 0: 24A, 26A, 27A, 27B, 28A–29C, 30A, 31A, 32A, 40A; AD–AF.
   - z = 1: 49B, 53A; BE.
   - m = 2: 21, 22A, 22C, 23.
   - m ≥ 3: 20B, 67B, 69A.
5. **L-W4.**
   - z = 4: 43, 44A, 44B.
   - z = 5: 45.1, 45A, 45B, 47A, 48A, 50A; AX, AY.
   - z = 6 with T = Z: 48B, 52.1; AZ, BD.
   - Zero-weight stages off T: 55A–56B, 57.1, 57A, 65.1, 65A–C, 66A; BI.
   - b_1 = 0: 60A, 61.1, 62A, 64A, 64B; BL, BM.
   - Three and four τ-stages: 67A, 68A, 69A–C.
   - Five τ-stages with z = 6: 70A–C; BU.
6. **L-α3Z, M = 0.**
   - |Z′| = 3: 71.1, 71A, 72.1, 72A; BW.
   - Z′ = {2, e}, case (b): 73.1, 73A, 74.1, 74A, 74B, 75.2, 75A; BZ.
   - Case (a), κ = 0 and two nodes: 76.1, 76A, 77A, 78.1, 78.2, 78A, 78B; CB.
   - (Xaκ4): 78C, 79.1, 80.1, 80A, 82.1–82.3; CD, CE, CG.
   - (Xaκ7) with b_1 = 0: 81.1, 86.1, 86.2, 86A.
   - Z′ = T: 94.1, 95A, 95B.
   - Z = {1, 2}, the parts closed by proof: 86.2, 86B, 87.1, 91.1, 91.2, 91A, 92.2, 92A, 93A, 93B.

### 3.3 Synthesis G: open leaves for c_12 = 1

**Reduced to scripts (no output given).**

| Leaf | Reduced system | Script | Kind |
|---|---|---|---|
| (Xaκ7), b_1 ≠ 0: c_e ≠ 0, or q_5 = 0, or e = 8 | E3(u) = 0 with E2 or E4 | CI | exact gcd |
| (Xaκ7-0B) | per real root u: 24 linear equations, 18 unknowns | CJ | high precision |
| (Z12-σ), σ = ∞ | F_1(u) = 0, T(u) = 0 | CM | F_1 exact, T at 50 digits |
| (Z12-σ), finite σ | T(u) = 0, then a 24 × 19 linear test | CN | **grid-limited: a list, not a decision** |
| (Z12-σ), node variant | three equations in (u, σ) | CS | exact gcd |
| (Z12-k0-4); (Z12-k0-7) | four equations in u; F_0(u) = 0 then 34 × 19 | CO; CP | exact; roots exact, test at 40 digits |
| (Z12-R2); (Z12-7) | polynomial conditions on (u, y), (u, ρ) | CQ, CR | exact, tests at 70 digits |
| (B4) | five equations in u, y, r, n | CW | gcd exact, tests at 60 digits |

- Algebra checks only: CK, CL, CU, CV, CX, CY, CZ.
- Superseded: CH (by 84A) and CT (by 95B).
- CW must be joined at its split line `rts = list(set(sp` before it is run.

**Framed, no finite system.**
- **Generic (Z12-σ), finite σ.** One equation T(u) = 0 in one unknown, then an overdetermined linear test. No exact form of T is written.
- **|Z′| = 4 with dim W_4 = 1.** (A4-T) (96.3), and T = {2} (49C only). Stage 5 is at 2u by 100.1.
- **|Z′| = 5.** dim R = 1. Nothing more.
- **|Z′| = 6, branch (6-S).** Stages 1 to 6 are fixed up to (x, u, y) by 100.2. 𝒩 = P_2(c)∘Δ_2, Δ_2A = β(c − w)Δ_2, q = Q(c) on Y. Five stage orders. Unknown nodes: y, c_g, c_g′, c_{w_2}, c_{w_3}, w.
- **|Z′| = 6, branch (6-C).** Δ_2 on the nodes of g, g′ with zero sums. For w_3 = 9: (C1) c_10 = w, or (C2) c_g = w ≠ c_10 with w = (1 + 2c_9)/3. For w_3 = 10 the third top is not located.
- **M = 1, m = 1, z ≥ 2** (49B); **L-L2**; **L-K**; **L-M1m3.** Frames as in session 81's 3.3 (Appendix 3, Part A). This run did not work on them.

### 3.4 Synthesis G: what is still needed

**For non-existence with c_12 = 1.**
1. The nine decisions CI, CJ, CM, CO, CP, CQ, CR, CS, CW report no survivor, and the seven algebra checks print ALL PASS.
2. One exact elimination for the generic finite-σ part of (Z12-σ).
3. Seven groups of leaves closed: |Z′| = 4 with dim W_4 = 1; |Z′| = 5; |Z′| = 6; M = 1 with m = 1 and z ≥ 2; L-L2; L-K; L-M1m3.
4. External statements proved or checked:
   - Fang's Theorem 2 (M ≤ 2 for z ≤ 1; the M = 2 pair structure);
   - strict growth (it gives dim D_3 = 2);
   - Butcher's bound, which now carries 95A, 95.2, 95B, 96A and 98.1.
5. An independent reading.
   - Second-read so far: the sixteen statements of files A, B, C (Theorem S, Corollary 1, Theorem D, 13A with 14.1, 58.1, 59.1, 59A).
   - Next: 42B, 31A, 49.1, 49A–C, 69A, 95.1, 96.1.
   - Then 63A and 67A–70B.
   - Then sessions 83 to 100.

**For c_12 ≠ 1.** Unchanged since session 59, plus 95A(i) (N_8 = 0 and N_7 has weighted tops).
- Known: Δ_1(12) ≠ 0; dim E_7 ≤ 11; the alternatives of 59C(b); the fold 59C(e); the lock 58B; the squeeze one weaker at j = 4 (correction 8).
- Needed:
  - an analogue of 13A off the lock;
  - rows M = 1, 2 through the fold;
  - row M = 0 under the lock;
  - Fang's Theorem 3(4);
  - an audit of which row-only results transfer (27A, 31A, 69A, 78.2, 86.2, 97A Step 1, 100.1).

  100.1 transfers as soon as D_3 = span(e_2, q) and D_4 = span(e_2, q, cq) hold; its proof uses no column condition.

### 3.5 Synthesis G: ledger and picture

**Ledger.**
- External, unchecked: Fang's Theorems 1, 2, 4; Butcher's bound.
- Second reader (ChatGPT check): files A, B, C.
- Algebra machine-checked, and finite decisions made: sessions 1 to 82 (Appendix 4).
- Hand proofs read once by the same model: sessions 83 to 99.
- Unread: 100.1, 100.2.
- Unrun: CH to CZ.

**Picture.**
- This run (sessions 83 to 100) closed by proof: Z′ = T, (Xaκ7) with b_1 = 0, and four pieces of Z = {1, 2}.
- It reduced to scripts: (Xaκ7) with b_1 ≠ 0, most of Z = {1, 2}, and (B4).
- It framed |Z′| = 6.
- General tools it added: the deletion lemmas 95.1 and 96.1, and Theorems 95A and 96A (zero-weight stages are not tops of N_6).
- It did not reach the M = 1 leaves or the case c_12 ≠ 1.
- **[CONJECTURE]** No 12-stage method of order 9 with c_12 = 1 exists. The evidence is the overdetermined counts where a count exists.
- Two places lack that evidence:
  - finite-σ (Z12-σ), whose scalar system is square, though a 24 × 19 linear test follows it;
  - (6-S), which reproduces the 13-stage pattern one stage lower and meets the squeeze with equality.

  If a method with c_12 = 1 exists, these are the places to look. Neither has been tested with an explicit ansatz.

## 4. Computations to run

**Script CZ (session 100): algebra of Lemma 100.1 and Corollary 100.2.**

*Purpose.* It builds rows 1 to 5 symbolically and checks:
- the constants α, β, γ = −1, δ_1, δ_2 on all five stages (Z1);
- the two factorizations of the stage-5 conditions (Z2);
- the degenerate rows at y = 0 and y = u (Z3);
- the Simpson row and row 4 inside the family at y = 2u (Z4);
- the stage-6 statements Y = P(y), and y ∈ {0, 2u} for a weighted stage (Z5).

*Confirms.* ALL PASS. *Refutes.* A FAIL on Z1 to Z4 refutes 100.1; on Z5, the stage-6 step of 100.2.

*Exact or numerical.* All exact (symbolic). It decides no leaf. *Expected time.* Under 10 seconds.

```python
import sympy as sp
x, u, y, Y, a53, a54 = sp.symbols('x u y Y a53 a54')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(e) == 0

q3 = u**2/(2*x); q4 = -2*u**2/x
beta = x**2 - 2*x*u/3
d1 = x**3 - x*u**2; d2 = x*u/2

def build(c5, a52, r53, r54):
    A = sp.zeros(5, 5)
    A[1, 0] = x
    A[2, 1] = q3; A[2, 0] = u - q3
    A[3, 1] = q4; A[3, 2] = 4*u; A[3, 0] = 2*u - q4 - 4*u
    A[4, 1] = a52; A[4, 2] = r53; A[4, 3] = r54; A[4, 0] = c5 - a52 - r53 - r54
    c = sp.Matrix([0, x, u, 2*u, c5])
    return A, c

def residuals(A, c):
    one = sp.ones(5, 1); e2 = sp.Matrix([0, 1, 0, 0, 0])
    pw = lambda k: c.applyfunc(lambda t: t**k)
    q = A*e2
    r = [A*one - c,
         A*c - pw(2)/2 + (x**2/2)*e2,
         A*pw(2) - pw(3)/3 + (x**3/3)*e2 - beta*q,
         A*q - (u*one - c).multiply_elementwise(q),
         A*pw(3) - pw(4)/4 + (x**4/4)*e2 - (d1*one + d2*c).multiply_elementwise(q)]
    return all(zero(v[i]) for v in r for i in range(5))

# Z1: rows 1..5 with c5 = 2u and the one-parameter row 5
A, c = build(2*u, Y/x, 4*u/3 - 4*Y/(3*u), u/3 + Y/(6*u))
out("Z1 rows 1-5 (c5 = 2u, Y free): tau = -(x^2/2)e2, d3 = alpha e2 + beta q, Aq = (u-c)q, d4 = -(x^4/4)e2 + (d1 + d2 c)q",
    residuals(A, c))

# Z2: general node y at stage 5
e1 = Y + u*a53 + 2*u*a54 - y**2/2
e2_ = x*Y + u**2*a53 + 4*u**2*a54 - y**3/3 - beta*Y/x
sol = sp.solve([e1, e2_], [a53, a54], dict=True)[0]
e3 = (a53*q3 + a54*q4 - (u - y)*Y/x).subs(sol)
e4 = (x**2*Y + u**3*a53 + 8*u**3*a54 - y**4/4 - (d1 + d2*y)*Y/x).subs(sol)
out("Z2 (3) = (2u-y)(y^2-2Y)/(2x); (4) = -(2u-y)(y^2(2u-y)-2uY)/4",
    zero(e3 - (2*u - y)*(y**2 - 2*Y)/(2*x))
    and zero(e4 + (2*u - y)*(y**2*(2*u - y) - 2*u*Y)/4)
    and zero(sol[a53] - (y**2/u - y**3/(3*u**2) - 4*Y/(3*u)))
    and zero(sol[a54] - (y**3/(6*u**2) - y**2/(4*u) + Y/(6*u))))

# Z3: off 2u, Y = y^2/2 and (4) leave y in {0, u}; both give a repeated row
e4s = sp.factor(e4.subs(Y, y**2/2))
ok3 = zero(e4s + (2*u - y)*y**2*(u - y)/4)
r0 = [sol[a53].subs({Y: 0, y: 0}), sol[a54].subs({Y: 0, y: 0})]
ru = [sol[a53].subs({Y: u**2/2, y: u}), sol[a54].subs({Y: u**2/2, y: u})]
ok3 = ok3 and all(zero(v) for v in r0 + ru) and zero((u**2/2)/x - q3)
out("Z3 y != 2u forces y^2 (u - y) = 0; y = 0 is the zero row (row 1), y = u is row 3", ok3)

# Z4: the family at y = 2u contains Simpson (Y = 0) and row 4 (Y = -2u^2)
s53 = sol[a53].subs(y, 2*u); s54 = sol[a54].subs(y, 2*u)
ok4 = zero(s53 - (4*u/3 - 4*Y/(3*u))) and zero(s54 - (u/3 + Y/(6*u)))
ok4 = ok4 and zero(s53.subs(Y, 0) - 4*u/3) and zero(s54.subs(Y, 0) - u/3) \
      and zero(2*u - 4*u/3 - u/3 - u/3)
ok4 = ok4 and zero(s53.subs(Y, -2*u**2) - 4*u) and zero(s54.subs(Y, -2*u**2))
out("Z4 at y = 2u: a53 = 4u/3 - 4Y/(3u), a54 = u/3 + Y/(6u); Y = 0 Simpson (u/3, 0, 4u/3, u/3); Y = -2u^2 is row 4", ok4)

# Z5: stage 6 (a54 plays the role of s = a64 + a65): Y = P(y) off 2u; weighted (Y = 0) forces y in {0, 2u}
P = y**2 - y**3/(2*u)
ok5 = zero(e4.subs(Y, P)) and zero(e4.subs(Y, 0) + y**2*(2*u - y)**2/4) \
      and zero(P - y**2*(2*u - y)/(2*u))
out("Z5 stage 6: (4) vanishes at Y = P(y) = y^2 - y^3/(2u); with Y = 0 it is -y^2 (2u-y)^2/4", ok5)

print("VERDICT: all checks exact (symbolic); this script checks algebra only and decides no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Scripts CI to CY** are unchanged and still pending. The ones that decide leaves are listed in 3.3.


---

<!-- session 101, 2026-12-16 13:05, 11 min -->

## 1. STATE

**Headline.** Nothing was run, and no output of Scripts CH to CZ was given to me. Session 100 is refereed and stands. One new piece: in branch (6-S) the level-5 row system is derived from scratch, and it gives a finite weighted-node system in four of the five stage orders. Synthesis G is session 100's 3.2 to 3.5 with the amendments in 3.4 below; the master table here is the current one.

- **R [CHECKED].** Lemma 100.1 and Corollary 100.2, every constant; Script CZ as text.
- **Lemma 101.1 [PROOF, given 98.1(a), 99.1, 100.2].** In (6-S) the rows i ≥ 3 satisfy, on the columns j ≥ 6, exactly two equations up to level 5, (E_0) and (E2). Weighted rows satisfy a third, (E_1w), with ν = 2u⁴/(15D(2u)) and D(2u) ≠ 0. The level-5 identity behind (E2) is x·A(cq) + (5/(2u))·d̃_5 = (c² − 2u²)·x·q off stage 2.
- **Theorem 101A [PROOF, given 101.1].** Let w_2 be the second weighted stage and v_2 its node. If w_2 ∈ {7, 8} (four of the five orders of 100.2), then K̃(u, v_2) = 0, where K(u, v) = 8u⁴D(v) − D(2u)v²(3v² − 15uv + 20u²) = (v − 2u)·K̃(u, v) is 38C's polynomial. If w_2 = 7, then c_7 = c_6 and a_76 = y(y − 2u)/(4(y − u)). If w_2 = 8, stage 7 is regular (a_76 = 0, x·q_7 = P(c_7)).
- **Corollary 101B [PROOF for the reduction; the outcomes NEED COMPUTATION, Script DA].** For w_2 ≤ 8:
  - b_1 = 0: 2u and v_2 are two different right-Radau nodes 1 − ξ, so K̃ must vanish at one of 12 explicit pairs. DA decides this.
  - b_1 ≠ 0: (u, v_2) is a common zero of K̃ and a 3×3 determinant F(u, v_2); then v_3 and w are the roots of an explicit quadratic. Four equations in four unknown nodes. DA lists the admissible node sets. This is a list, not a decision.
- **Still open in (6-S):** the order (g, g′, w_2, w_3), where K(u, v_2) = 0 is equivalent to a_98 = 0; and, for w_2 ≤ 8 with b_1 ≠ 0, the rows 9 to 12 at each listed node set.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| Z′ = {2,e}, all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 82.3, 86A; BZ, CB, CD, CE, CG |
| (Xaκ7), b_1 ≠ 0 | reduced to scripts; CI, CJ pending | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0, σ = ∞ | reduced to scripts; CM, CO–CS pending | 89–93 |
| Z = {1,2}: generic (Z12-σ), finite σ | open: square scalar system; CN is grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| \|Z′\| = 4, W_4 = 0 (B4) | reduced to a deciding script; CW pending | 96.2, 97.1, 97A–C |
| \|Z′\| = 4, dim W_4 = 1 | open: framed | 49C, 96.3, 100.1 |
| \|Z′\| = 5 | open: dim R = 1 only | 49C, 96.2(a), 100.1 |
| \|Z′\| = 6, (6-S), w_2 ≤ 8, b_1 = 0 | **reduced to a deciding script; DA pending** | 100.2, **101.1, 101A, 101B** |
| \|Z′\| = 6, (6-S), w_2 ≤ 8, b_1 ≠ 0 | **finite weighted-node system (4 equations, 4 unknowns); DA lists; rows 9–12 open** | same |
| \|Z′\| = 6, (6-S), w_2 = 9 | open: framed | 100.2, 101.1 |
| \|Z′\| = 6, (6-C) | open: (C1), (C2) for w_3 = 9 | 98.1, 99.1, 99.2 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty | 58B, 59A, 59C, 95A(i) |

No leaf has produced a 12-stage method. Two shapes remain untested as candidates: finite-σ (Z12-σ), and (6-S), now with a finite weighted-node system in four of its five orders.

**Resting on.** Cited and not visible to me: 13A, 24A, 27A, 98.1(a) (re-derived only in its use), 99.1 (refereed in session 100), Fang's Lemma 6. I re-proved here the part of 98.1(c) that 101.1 needs. I did not use 80.1, 85.1 or 92.1; my constants ν and λ(u) agree with those their verdict lines quote.

**Agenda.**
- R: settled through session 100. 101.1, 101A and 101B are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F: open. This run did not work on c_12 ≠ 1.
- G: issued in session 100; amended in 3.4 here.
- H: in progress. Fang's Theorem 2 and strict growth are still external.

**Where the next run should start.**
1. Run CI to CZ and DA, and enter the decisions.
2. (6-S), w_2 ≤ 8, b_1 ≠ 0: at each node set DA lists, impose 98.1(d) and, for w_3 = 9, 99.2's (R9) on rows 9 to 11. In the order with w_2 = 7 everything below stage 8 is then numeric. If a set survives, write the full ansatz (item 7 of the brief).
3. (6-S), w_2 = 9: rows 8 to 10 from 101.1, starting with θc_8 = m(u·c_8/2 − λ(c_8)) from 3.3.
4. An exact elimination for finite-σ (Z12-σ).
5. Then (6-C), the M = 1 leaves and c_12 ≠ 1.

```json
{"session": 101, "item": "R+E+G",
 "verdict": "Leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-S). Session 100 refereed: 100.1, 100.2 stand. New, hand proofs: Lemma 101.1 derives the complete level-5 row system of (6-S) from scratch: D(2u) != 0, d_5 = nu c D(c) on weighted stages with nu = 2u^4/(15 D(2u)), D_5 = span(e_2, q P_2(c), d_5), the identity x A(cq) + (5/(2u)) d~_5 = (c^2 - 2u^2) x q off stage 2, and on the columns j >= 6 exactly the two equations (E_0), (E2) per row plus a third (E_1w) on weighted rows (and (E_1) with a linear lambda on zero-weight rows). Theorem 101A: if the second weighted stage w_2 is stage 7 or 8 (four of the five stage orders), its node v_2 satisfies 38C's equation K(u, v_2) = 8u^4 D(v_2) - D(2u) v_2^2 (3 v_2^2 - 15 u v_2 + 20 u^2) = 0 with the trivial factor v_2 - 2u removed; w_2 = 7 sits at the node of stage 6 with a_76 = y(y-2u)/(4(y-u)); for w_2 = 8 stage 7 is regular. In general c_i K(u, c_i) = -60 D(2u) sum_{j>=7} a_ij zeta_j on weighted rows. Corollary 101B: for w_2 <= 8 the weighted nodes 0, 2u, v_2, v_3, w, 1 satisfy four equations in four unknowns when b_1 != 0 (Script DA lists the real admissible sets; a list, not a decision), and for b_1 = 0 the pair (2u, v_2) must be one of 12 pairs of right-Radau nodes with K~ = 0 (DA decides: exact gcd certificate plus 50-digit values; outcome unknown). Open in (6-S): order (g, g', w_2, w_3), and rows 9-12 at the listed node sets. Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited, needs an exact elimination); (B4) pending CW; |Z'| = 4 with dim W_4 = 1; |Z'| = 5; |Z'| = 6 in (6-S) (pending DA, then rows 9-12) and (6-C); M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No 12-stage method found; finite-sigma (Z12-sigma) and (6-S) are untested candidate shapes. Nothing run.",
 "status": {"R": "settled through session 100; 101.1, 101A, 101B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty; (B4) reduced to CW; |Z'| = 6: (6-S) with w_2 <= 8 reduced to a finite weighted-node system (DA), w_2 = 9 and (6-C) framed; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 = 1 reduced to D(1) (59A); c_12 != 1 framed only (58B, 59C, 95A(i))", "G": "issued in session 100 (3.2-3.5); amended in session 101 (STATE table and 3.4)", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: run CI-CZ and DA; (6-S) rows 9-12 at DA's node sets (candidate ansatz if one survives); (6-S) with w_2 = 9; exact elimination for finite-sigma (Z12-sigma)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 100.1 [CHECKED].** I recomputed from rows 2 to 4:
- q_3 = u²/(2x), β = x² − 2xu/3, Y_4 = −2u², a_43 = 4u, γ = −1, δ_2 = xu/2, δ_1 = x³ − xu².
- For stage 5 at node y with Y = x·a_52, the four conditions give a_53 and a_54 as stated.
- Condition (3) reduces to (2u − y)(y² − 2Y) = 0, and condition (4) to (2u − y)(y²(2u − y) − 2uY) = 0.
- Off 2u this forces y²(u − y) = 0. Then y = 0 gives the zero row and y = u gives row 3.

The proof uses τ, Aτ and D_4 only on stages 1 to 5, so later T-stages do not disturb it.

**Corollary 100.2 [CHECKED].**
- Stage 5 lies off Y, because Y has five distinct nodes and stage 4 already holds 2u. So it is weighted, q_5 = 0, and its row is (u/3, 0, 4u/3, u/3).
- For stage 6, conditions (1), (2), (4) see only s = a_64 + a_65, so c_6 = 2u or Y_6 = P(c_6).
- A weighted stage 6 would have Y_6 = 0 and node 0 or 2u, against 98.1(a). So 6 ∈ Y at a new node y, with Y_6 = P(y) ≠ 0.
- The five orders follow from 98.1(e).

No error. Script CZ's formulas are those above.

## 3. Work

### 3.1 Lemma 101.1: the row system of (6-S) through level 5

**Setting.** Branch (6-S) as fixed by 100.2: T = {2}; Y = {3, 4, 6, g, g′} on five distinct nodes u, 2u, y, z, z′ with q ≠ 0 there; weighted stages 1 (if b_1 ≠ 0), 5, w_2, w_3, 11, 12 on six distinct nodes 0, 2u, v_2, v_3, w, 1; q = 0 on weighted stages.

**Notation.**
- Y_i = x·q_i, P(t) = t² − t³/(2u), ρ_i = Y_i − P(c_i).
- π(t) = t(t − u)(t − 2u), ζ_i = (u/2)(c_i − 2u)ρ_i.
- G_1(t) = t⁵/5 − 3ut⁴/4 + 2u²t³/3, so G_1′ = tπ.
- H(t) = G_1(t) + ν·t·D(t).
- d̃_5 = Σ_{j≥3} a_·j c_j⁴ − c⁵/5.

On a weighted stage ρ = −P(c), so ζ_i = c_i²(c_i − 2u)²/4. Also ζ_3 = ζ_4 = ζ_5 = ζ_6 = 0.

**(a) Rows at level ≤ 4 [PROOF].** For i ≥ 3, with the constants of 100.1 and column 2 moved to the right:
- (R1) Σ_{j≥3} a_ij c_j = c_i²/2 − Y_i;
- (R2) Σ_{j≥3} a_ij c_j² = c_i³/3 − (2u/3)Y_i;
- (R3) Σ_{j≥3} a_ij c_j³ = c_i⁴/4 − (u² − u·c_i/2)Y_i;
- (RQ) Σ_{j≥3} a_ij Y_j = (u − c_i)Y_i.

These are τ_i = 0, d_3 = βq, d_4 = (δ_1 + δ_2c)q and Aq = (u − c)q, using β − x² = −2xu/3 and δ_1 + δ_2c − x³ = −x(u² − uc/2).

**(b) D_5 [PROOF].**
- A defect w ∈ D_5 vanishes at stage 1 and has b·(c^k w) = 0 for k ≤ 3. On the five weighted stages with distinct nonzero nodes this leaves a line.
- c·D(c) lies on that line, because ∫t^{k+1}D = 0 for k ≤ 3 and the rule is exact to degree 8. It is nonzero there, since D has four roots and there are five nodes. So every w ∈ D_5 is a multiple of c·D(c) on the weighted stages.
- For d_5 = Ac⁴ − c⁵/5 the Simpson row gives d_5(5) = 20u⁵/3 − 32u⁵/5 = 4u⁵/15. Hence **D(2u) ≠ 0** and d_5 = ν·c·D(c) on weighted stages, with ν = 2u⁴/(15D(2u)).
- e_2, q, cq, c²q, d_5 are independent: stage 5 isolates d_5; stages 3, 4, 6 (three nodes, q ≠ 0) isolate the quadratic; stage 2 isolates e_2.
- Δ_2 and c∘Δ_2 lie in N_5 and are independent, because Δ_2 ≠ 0 on Y by 99.1. So dim L_5 ≥ 2, and Theorem S gives dim D_5 ≤ 5.
- Hence D_5 = span(e_2, q·P_2(c), d_5).

**(c) The level-5 identity [PROOF].** x·A(cq) ∈ D_5, so off stage 2 it equals k·d̃_5 + w(c)·Y with w a quadratic; the term x³Y of d_5 is absorbed in w.
- Stage 3: 0 = −k·u⁵/5 + w(u)·u²/2.
- Stage 4: 2u⁴ = −12k·u⁵/5 − 2u²·w(2u).
- Stage 5 (Y_5 = 0): −2u⁴/3 = 4k·u⁵/15. So k = −5/(2u), w(u) = −u², w(2u) = 2u².
- Row 6 is explicit from (R1), (R2), (RQ) with Y_6 = P(y):
  - a_63 = y²(y − u)/(3u²);
  - a_64 = y²(y − u)(7u − 3y)/(12u³);
  - a_65 = y²(y − u)(y − 2u)/(4u³).
- Then x·A(cq)_6 + (5/(2u))d̃_5(6) = y²(y − u)(2u + y) − y⁵/(2u) = (y² − 2u²)P(y). So w(y) = y² − 2u².
- The quadratic t² − 2u² matches all three values. Hence, for every i ≥ 3:

  **(L5)** Σ_{j≥3} a_ij (c_jY_j + (5/(2u))c_j⁴) = c_i⁵/(2u) + (c_i² − 2u²)Y_i.

A(E_4) adds only Ac⁴ and A(cq) to the lower levels. Ac⁴ defines d_5, so (L5) is the only new row equation at level 5.

**(d) The equations on the top columns [PROOF].** The column vectors of stages 3, 4, 5 in (R1), (R2), (R3), (RQ), (L5) have rank 3, so two combinations are free of them.
- π(c)-combination of (R1) to (R3):

  **(E_0)** Σ_{j≥6} a_ij π(c_j) = ζ_i.
- (L5) − 2u·(RQ) − 8·(R3) + 6u·(R2): the column function is (c − 2u)Y + (5/(2u))c⁴ − 8c³ + 6uc² = (2/u)(ζ + cπ(c)), which vanishes at stages 3, 4, 5. The right side is c(c − 2u)ρ = (2/u)c·ζ. So

  **(E2)** Σ_{j≥7} a_ij ζ_j + Σ_{j≥6} a_ij c_jπ(c_j) = c_iζ_i.
- On a weighted row a_i2 = 0 and d_5 = ν·c·D(c). The tπ(t)-combination with (R3), (R2) gives

  **(E_1w)** Σ_{j≥6} a_ij c_jπ(c_j) = H(c_i).
- (E2) and (E_1w) together, with H(t) − t³(t − 2u)²/4 = t·K(u, t)/(60D(2u)):

  **(W)** c_i·K(u, c_i) = −60·D(2u)·Σ_{j≥7} a_ij ζ_j for every weighted row i.

**(e) Zero-weight rows [PROOF].**
- dim E_5 ≤ 10, since dim N_5 ≥ 2. P_5(c) has dimension 6 and D_5 has dimension 5, so some nonzero p(c) with deg p ≤ 5 lies in D_5.
- p(0) = 0 and ∫t^k p = 0 for k ≤ 3, so p is a multiple of tD(t). So c·D(c) ∈ D_5, and by (b) d̃_5 = ν·c·D(c) + λ̃(c)·Y off stage 2, with λ̃ a quadratic.
- The tπ-combination gives

  **(E_1)** Σ_{j≥6} a_ij c_jπ(c_j) = Θ(c_i) + (2/u)λ(c_i)ζ_i, with Θ = H + (t − 2u)·λ·P.
- Row 4 shows the Y-coefficient vanishes at 2u, which is why it factors as (t − 2u)λ with λ linear.
- Row 3 gives Θ(u) = 0, that is λ(u) = 7u²/30 + 2νD(u)/u². Row 6 gives Θ(y) = 0, which fixes λ(y).
- Θ(0) = Θ(2u) = 0 identically, and Θ′(0) = 5ν/126 ≠ 0. ∎

### 3.2 Theorem 101A and Corollary 101B

**Theorem 101A [PROOF].** In (6-S):

**(i) Stage 7 weighted (w_2 = 7).**
- ζ_7 = c_7²(c_7 − 2u)²/4 ≠ 0, because c_7 ∉ {0, 2u} by distinct weighted nodes.
- (E_0) gives a_76π(y) = ζ_7, so a_76 ≠ 0.
- (E2) gives a_76·y·π(y) = c_7ζ_7, so c_7 = y.
- (W) has an empty sum, so K(u, y) = 0. This is 38C's equation, and a_76 = y(y − 2u)/(4(y − u)).

**(ii) Stage 7 in Y (7 = g).**
- (E_0) and (E2) give a_76π(y)(y − c_7) = 0, and c_7 ≠ y on Y. So a_76 = 0, ζ_7 = 0, and Y_7 = P(z) since z ≠ 2u.
- (E_1) gives Θ(z) = 0. So Θ = θ·t(t − u)(t − 2u)(t − y)(t − z) with 2θu²yz = 5ν/126: z is the fifth root of a quintic fixed by (u, y).
- x·Q = P + m(t − u)(t − y)(t − z) with m·u(2u − y)(2u − z) = −2u². So ρ_{g′} ≠ 0.

**(iii) w_2 = 8.** Then 7 = g and ζ_6 = ζ_7 = 0, so (W) gives c_8·K(u, c_8) = 0, hence K(u, v_2) = 0.

**(iv)** K(u, 2u) = 8u⁴D(2u) − D(2u)·4u²·2u² = 0, so K = (v − 2u)K̃ with K̃ a cubic in v. Since v_2 ≠ 2u, K̃(u, v_2) = 0 in (i) and (iii).

**(v) w_2 = 9** (order g, g′, w_2, w_3). (W) reads c_9·K(u, c_9) = −60D(2u)·a_98·ζ_8 with ζ_8 ≠ 0. So K(u, v_2) = 0 exactly when a_98 = 0. ∎

**Corollary 101B [PROOF of the reduction].** Let w_2 ∈ {7, 8}.

- **b_1 = 0.** The five nodes 2u, v_2, v_3, w, 1 carry a rule of degree 8, so they are 1 and the four numbers 1 − ξ with D(ξ) = 0 (BL: the right Radau polynomial is D(1 − t)). So 2u = 1 − ξ_a and v_2 = 1 − ξ_b with a ≠ b, and K̃((1 − ξ_a)/2, 1 − ξ_b) = 0 for one of 12 ordered pairs.
- **b_1 ≠ 0.** The six nodes carry a rule of degree 8 exactly when N(t) = M(t)(t² − σ_1t + σ_2) is orthogonal to P_2, where M = t(t − 1)(t − 2u)(t − v_2). With I_k = ∫_0^1 M·t^k:
  - F(u, v_2) = det[I_{k+2}, −I_{k+1}, I_k]_{k=0,1,2} = 0;
  - σ_1 = (I_0I_3 − I_1I_2)/(I_0I_2 − I_1²) and σ_2 = (I_1I_3 − I_2²)/(I_0I_2 − I_1²);
  - v_3 and w are the roots of t² − σ_1t + σ_2.

  With K̃(u, v_2) = 0 this is two equations in (u, v_2). Admissible: real distinct nodes, D(2u) ≠ 0, nonzero weights at the five nonzero nodes.

**[NEEDS COMPUTATION]** Script DA: whether any of the 12 pairs passes, and the list for b_1 ≠ 0.

**Count (a count, not a proof).** In (6-S) with w_2 ≤ 8 and b_1 ≠ 0, the weighted nodes have 4 unknowns and 4 equations. For w_2 = 7 the bottom (stages 1 to 7) is then fixed up to x. For w_2 = 8, y stays free and z is a root of Θ. No count yet for rows 9 to 12.

### 3.3 Leads, not proved further

- **Row 8 = g′ (order g, g′, w_2, w_3) [PROOF given 3.1].** The columns are 6 and 7 with ζ = 0. (E2) and (E_1) give Θ(c_8) = (c_8 − (2/u)λ(c_8))ζ_8. Dividing by (c_8 − u)(c_8 − 2u)(c_8 − y)(c_8 − z) ≠ 0 leaves θ·c_8 = m(u·c_8/2 − λ(c_8)), which is linear in c_8.
- **Row 8 = g with w_2 = 7.** (E2) gives a_87ζ_7 = (z − y)ζ_8, and (E_1) gives Θ(z) = (y − (2/u)λ(z))ζ_8, with λ(y) = uy/2 by (i).
- **Comparison with (B4).** 97A found the same bottom (stage 7 at the node of stage 6 with 38C's equation) plus one more node equation. Here that extra equation is absent, so (6-S) is one equation less constrained at this depth.

### 3.4 Amendments to synthesis G (session 100, 3.2 to 3.5)

- **3.2, chains.** Add under "L-α3Z, M = 0": |Z′| = 6, frame only: 98.1 → 99.1, 99.2 → 100.1, 100.2 → 101.1, 101A, 101B.
- **3.3, reduced to scripts.** Add: (6-S), w_2 ≤ 8, b_1 = 0: 12 pairs; DA Part B; exact gcd and 50 digits. Add: (6-S), w_2 ≤ 8, b_1 ≠ 0: two equations in (u, v_2); DA Part C; a list.
- **3.3, framed.** (6-S) is now: order (g, g′, w_2, w_3) with 3.3's row-8 equation, and rows 9 to 12 at DA's node sets.
- **3.4, needs.** Decisions are now CI, CJ, CM, CO, CP, CQ, CR, CS, CW and DA Part B. The algebra checks are CK, CL, CU, CV, CX, CY, CZ and DA Part A.
- **3.5, ledger.** Unread: 101.1, 101A, 101B. Unrun: CH to CZ, DA.
- **For c_12 ≠ 1.** 101.1 (a), (c), (d) are row-only once D_5 = span(e_2, q·P_2(c), d_5) and the bottom of 100.2 hold. Parts (b) and (e) use Theorem S and so need D(1).
- Everything else in session 100's synthesis stands unchanged.

## 4. Computations to run

**Script DA (session 101).**

*Purpose.*
- Part A checks the algebra of 101.1 and 101A exactly: rows 3 to 6 against (R1), (R2), (R3), (RQ), (L5); the combination giving (E_0) and (E2); K = (v − 2u)K̃; and the identity behind (W).
- Part B decides (6-S) with w_2 ≤ 8 and b_1 = 0: K̃ at the 12 right-Radau pairs, with an exact gcd certificate.
- Part C lists the admissible weighted node sets for b_1 ≠ 0.

*Confirms / refutes.*
- A FAIL in Part A refutes 101.1 or 101A.
- Part B PASS means that sub-case is empty. FAIL means a pair survives and must be carried to rows 8 to 12.
- Part C makes no claim about the list: an empty list would close (6-S) with w_2 ≤ 8, and a non-empty list is the input for the next step.

*Exact or numerical.* Part A is exact. In Part B the gcd is exact and the 12 values are 50-digit numbers. In Part C the eliminant is exact and its roots and the node sets are 50-digit numbers.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, u, v, s, y, c, Y = sp.symbols('t u v s y c Y')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.simplify(sp.together(sp.sympify(e))) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def pi_(z): return z*(z - u)*(z - 2*u)
def P(z): return z**2 - z**3/(2*u)
nu = 2*u**4/(15*D(2*u))

# ---------------- Part A: algebra of 101.1 and 101A (exact) ----------------
cols = [(u, u**2/2), (2*u, -2*u**2), (2*u, sp.Integer(0))]      # (c_j, Y_j), j = 3, 4, 5
def rowres(a, ci, Yi):
    S = lambda f: sum(sp.sympify(aj)*f(cj, Yj) for aj, (cj, Yj) in zip(a, cols))
    return [S(lambda cj, Yj: cj) - ci**2/2 + Yi,
            S(lambda cj, Yj: cj**2) - ci**3/3 + 2*u*Yi/3,
            S(lambda cj, Yj: cj**3) - ci**4/4 + (u**2 - u*ci/2)*Yi,
            S(lambda cj, Yj: Yj) - (u - ci)*Yi,
            S(lambda cj, Yj: cj*Yj + 5*cj**4/(2*u)) - ci**5/(2*u) - (ci**2 - 2*u**2)*Yi]
rows = {3: ([0, 0, 0], u, u**2/2),
        4: ([4*u, 0, 0], 2*u, -2*u**2),
        5: ([4*u/3, u/3, 0], 2*u, sp.Integer(0)),
        6: ([y**2*(y - u)/(3*u**2), y**2*(y - u)*(7*u - 3*y)/(12*u**3),
             y**2*(y - u)*(y - 2*u)/(4*u**3)], y, P(y))}
out("A1 rows 3,4,5,6 satisfy (R1),(R2),(R3),(RQ),(L5) with w = c^2 - 2u^2",
    all(Z(e) for k in rows for e in rowres(*rows[k])))

zeta = (u/2)*(c - 2*u)*(Y - P(c))
Psi = c*Y + 5*c**4/(2*u) - 2*u*Y - 8*c**3 + 6*u*c**2
rhs = (c**5/(2*u) + (c**2 - 2*u**2)*Y) - 2*u*(u - c)*Y \
      - 8*(c**4/4 - (u**2 - u*c/2)*Y) + 6*u*(c**3/3 - 2*u*Y/3)
e0 = (c**4/4 - (u**2 - u*c/2)*Y) - 3*u*(c**3/3 - 2*u*Y/3) + 2*u**2*(c**2/2 - Y) - zeta
out("A2 (E_0) from (R1)-(R3); (L5)-2u(RQ)-8(R3)+6u(R2) is (E2) times 2/u",
    Z(e0) and Z(Psi - (2/u)*(zeta + c*pi_(c))) and Z(rhs - (2/u)*c*zeta))

K = sp.expand(8*u**4*D(v) - D(2*u)*v**2*(3*v**2 - 15*u*v + 20*u**2))
Kq, Kr = sp.div(sp.Poly(K, v), sp.Poly(v - 2*u, v))
Kt = sp.expand(Kq.as_expr())
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
H = G1 + nu*t*D(t)
out("A3 K = (v-2u) K~; H - t^3 (t-2u)^2/4 = t K(u,t)/(60 D(2u)); H(2u) = 0; G1' = t pi",
    Kr.is_zero and Z(H - t**3*(t - 2*u)**2/4 - t*K.subs(v, t)/(60*D(2*u)))
    and Z(H.subs(t, 2*u)) and Z(sp.diff(G1, t) - t*pi_(t)))
lam_u = 7*u**2/30 + 2*nu*D(u)/u**2
out("A4 Theta(u) = 0 with lambda(u) = 7u^2/30 + 2 nu D(u)/u^2",
    Z(H.subs(t, u) + (u - 2*u)*lam_u*P(u)))

# ---------------- Part B: b_1 = 0, w_2 <= 8 (decision) ----------------
Dp = sp.Poly(126*D(s), s)
rts = Dp.nroots(n=55)
realD = all(abs(sp.im(r)) < 1e-45 for r in rts)
rts = [sp.re(r) for r in rts]
vals = []
for i, a in enumerate(rts):
    for j, b_ in enumerate(rts):
        if i != j:
            val = abs(Kt.subs({u: (1 - a)/2, v: 1 - b_}).evalf(50))
            vals.append(val)
            print("  pair (xi_%d, xi_%d): |K~| = %s" % (i + 1, j + 1, sp.N(val, 12)), flush=True)
mB = min(vals)
Rs = sp.resultant(sp.expand(Kt.subs({u: (1 - s)/2, v: 1 - t})), sp.expand(126*D(t)), t)
gB = sp.gcd(sp.Poly(Rs, s), Dp)
print("  exact: degree of gcd(Res_t(K~, D(t)), D(s)) =", gB.degree(), flush=True)
print("  smallest |K~| over the 12 pairs (50 digits):", sp.N(mB, 15), flush=True)
out("B  no pair of distinct right-Radau nodes (2u, v_2) satisfies K~ = 0", realD and mB > 1e-20)
print("  B exact certificate (gcd of degree 0):", "yes" if gB.degree() == 0 else
      "no: gcd nontrivial, rely on the 50-digit values above", flush=True)

# ---------------- Part C: b_1 != 0, w_2 <= 8 (list) ----------------
M = t*(t - 1)*(t - 2*u)*(t - v)
I = [sp.integrate(sp.expand(M*t**k), (t, 0, 1)) for k in range(5)]
F = sp.expand(sp.Matrix([[I[k + 2], -I[k + 1], I[k]] for k in range(3)]).det())
res = sp.Poly(sp.resultant(F, Kt, v), u)
found = []
if res.is_zero:
    out("C0 F and K~ have no common component", False)
else:
    out("C0 F and K~ have no common component (finitely many (u, v_2))", True)
    sq = res.sqf_part()
    print("  eliminant in u: degree", sq.degree(), "; factor degrees",
          [f.degree() for f, _ in sq.factor_list()[1]], flush=True)
    ur = [sp.re(r) for r in sq.nroots(n=50, maxsteps=2000) if abs(sp.im(r)) < 1e-35]
    for u0 in ur:
        if abs(u0) < 1e-25 or abs(D(2*u0)) < 1e-25:
            continue
        for v0 in sp.Poly(Kt.subs(u, u0), v).nroots(n=50, maxsteps=2000):
            if abs(sp.im(v0)) > 1e-30:
                continue
            v0 = sp.re(v0)
            if abs(F.subs({u: u0, v: v0})) > 1e-25:
                continue
            Iv = [mp.mpf(str(sp.N(Ik.subs({u: u0, v: v0}), 50))) for Ik in I]
            d = Iv[0]*Iv[2] - Iv[1]**2
            if abs(d) < mp.mpf(10)**(-30):
                print("  u = %s, v_2 = %s: degenerate 2x2 system, treat by hand"
                      % (sp.N(u0, 15), sp.N(v0, 15)), flush=True)
                continue
            s1 = (Iv[0]*Iv[3] - Iv[1]*Iv[2])/d
            s2 = (Iv[1]*Iv[3] - Iv[2]**2)/d
            disc = s1**2 - 4*s2
            if disc <= 0:
                print("  u = %s, v_2 = %s: v_3, w not real and distinct"
                      % (sp.N(u0, 15), sp.N(v0, 15)), flush=True)
                continue
            n1 = (s1 - mp.sqrt(disc))/2; n2 = (s1 + mp.sqrt(disc))/2
            nodes = [mp.mpf(0), 2*mp.mpf(str(u0)), mp.mpf(str(v0)), n1, n2, mp.mpf(1)]
            gap = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
            V = mp.matrix(6, 6); rh = mp.matrix(6, 1)
            for k in range(6):
                rh[k] = mp.mpf(1)/(k + 1)
                for j in range(6):
                    V[k, j] = nodes[j]**k
            w = mp.lu_solve(V, rh) if gap > mp.mpf(10)**(-12) else None
            adm = w is not None
            if adm:
                ex = max(abs(sum(w[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1))
                         for k in (6, 7, 8))
                adm = ex < mp.mpf(10)**(-30) and all(abs(w[j]) > mp.mpf(10)**(-20) for j in range(1, 6))
            print("  u = %s, v_2 = %s, {v_3, w} = {%s, %s}: %s"
                  % (mp.nstr(nodes[1]/2, 15), mp.nstr(nodes[2], 15), mp.nstr(n1, 15), mp.nstr(n2, 15),
                     "ADMISSIBLE, weights " + str([mp.nstr(w[j], 10) for j in range(6)]) if adm
                     else "not admissible (coincident nodes, a zero weight, or not degree 8)"), flush=True)
            if adm:
                found.append(nodes)
    print("LIST (Part C, 50-digit numbers from an exact eliminant): %d admissible weighted node set(s) "
          "0, 2u, v_2, v_3, w, 1 for (6-S) with w_2 <= 8 and b_1 != 0. This is a list, not a decision."
          % len(found), flush=True)

print("VERDICT: Part A exact (algebra of 101.1, 101A). Part B decides (6-S), w_2 <= 8, b_1 = 0: "
      + ("EMPTY" if (realD and mB > 1e-20) else "A PAIR SURVIVES")
      + " (gcd exact, values at 50 digits). Part C lists node sets and decides nothing.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Scripts CI to CZ** are unchanged and still pending. Session 100's 3.3 lists which of them decide leaves. CW must be joined at its split line before it is run.


---

<!-- session 102, 2026-12-16 13:12, 7 min -->

## 1. STATE

**Headline.** Nothing was run, and no output of Scripts CH to DA was given to me. Session 101 is refereed and stands. One new piece in branch (6-S), and synthesis G is reissued in full in 3.2 to 3.6 as the run's closing synthesis.

- **R [CHECKED].** Lemma 101.1 (a) to (e), Theorem 101A (i) to (v) and Corollary 101B, constant by constant (section 2).
- **Lemma 102.1 [PROOF].** (tD)′ = 5D(1 − t). For the quintic Θ of 101.1(e), with any linear λ: Θ′(0) = 5ν/126 and Θ′(2u) = 5ν·D(1 − 2u).
- **Theorem 102A [PROOF, given 101.1, 101A].** In (6-S) with stage 7 of zero weight (w_2 ∈ {8, 9}), with ε = 126·D(1 − 2u):
  - (2u − y)(2u − z) = ε·y·z, so ε ≠ 0 and z = 2u(2u − y)/(2u − y + εy);
  - b_1 ≠ 0.

  So **(6-S) with b_1 = 0 is empty except for w_2 = 7**, which Script DA Part B decides. For w_2 = 7 with b_1 = 0, Θ must have a double root at 2u.
- **Lemma 102.2 and Corollary 102B [PROOF].** A degree-8 rule on six distinct nodes 0, a, n_1, n_2, n_3, 1 has (t − 1)(t − n_1)(t − n_2)(t − n_3) proportional to Û_a = K_4(·, a) − 79380·D(1 − a)·D. In (6-S) the weighted nodes v_2, v_3, w are therefore the roots of the cubic Q1_u = Û_{2u}/(t − 1), functions of u alone.
  - For w_2 ≤ 8 one univariate equation E(u) = Res_t(Q1_u, K̃(u, ·)) = 0 remains. Script DB lists its admissible roots. This is a list, not a decision.
  - For w_2 = 9 every node is a function of (u, y).

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are the same case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | Theorem D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| L-W4 (M = 0, m ≥ 2) | empty: proof + exact computation | 43–52, 55–70; BU |
| L-α3Z, M = 0, \|Z′\| = 3 | empty | 71A, 72A; BW |
| Z′ = {2,e}, all but (Xaκ7) with b_1 ≠ 0 | empty | 73.1–80A, 82.3, 86A; BZ, CB, CD, CE, CG |
| (Xaκ7), b_1 ≠ 0 | reduced to deciding scripts; CI, CJ pending | 81.1–85A |
| Z = {1,2}: (Z12-R1), (Z12-d), N ≤ 7, N = 8 off (Z12-7) | empty: proof | 91A, 92.2, 92A, 93B |
| Z = {1,2}: (Z12-7), (Z12-R2), node variant, κ = 0, σ = ∞ | reduced to deciding scripts; CM, CO–CS pending | 89–93 |
| Z = {1,2}: generic (Z12-σ), finite σ | open: one equation T(u) = 0, then a 24 × 19 linear test; CN is grid-limited | 87A–89.1, 93A |
| Z′ = T = {2,t} | empty: proof | 94.1, 95A, 95B; Butcher's bound |
| \|Z′\| = 4, W_4 = 0 (B4) | reduced to a deciding script; CW pending | 96.2, 97.1, 97A–C |
| \|Z′\| = 4, dim W_4 = 1 | open: framed | 49C, 96.3, 100.1 |
| \|Z′\| = 5 | open: dim R = 1 only | 49C, 96.2(a), 100.1 |
| \|Z′\| = 6, (6-S), b_1 = 0, w_2 ≥ 8 | **empty: proof** | 101.1, **102.1, 102A** |
| \|Z′\| = 6, (6-S), b_1 = 0, w_2 = 7 | reduced to a deciding script; DA Part B pending | 101A, 101B |
| \|Z′\| = 6, (6-S), b_1 ≠ 0, w_2 ≤ 8 | **one univariate equation E(u) = 0** (DB, DA Part C list); rows 9–12 open | 101A, **102.2, 102B** |
| \|Z′\| = 6, (6-S), b_1 ≠ 0, w_2 = 9 | open: nodes are functions of (u, y); rows 9–12 not written | 101.1, 102A, 102B |
| \|Z′\| = 6, (6-C) | open: (C1), (C2) for w_3 = 9; w_3 = 10 unframed | 98.1, 99.1, 99.2 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | m ≥ 4; z = 2 with 12 ∉ S empty; rest open | 20B, 67B, 69A |
| any row, c_12 ≠ 1 | open; Theorem D's row and the 58A rows empty | 58B, 59A, 59C, 95A(i) |

No leaf has produced a 12-stage method. Two shapes are untested candidates: finite-σ (Z12-σ), and (6-S) with b_1 ≠ 0.

**Resting on.** Cited and not visible to me: 13A, 24A, 27A, 98.1, 99.1, 100.2. I re-derived 86.1's identity and the twin-weight identity (82.1 and 91.3's Û_a) inside 102.2.

**Agenda.**
- R: settled through session 101. 102.1, 102A, 102.2 and 102B are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F: open. This run did not work on c_12 ≠ 1.
- G: reissued here in full (3.2 to 3.6).
- H: in progress. Fang's Theorem 2 and strict growth are external. Fang's Lemma 6 follows from Butcher's bound (95.2).

**Where the next session or run should start.**
1. Run CI to DB and enter the decisions (list in 3.4).
2. (6-S), b_1 ≠ 0, w_2 = 7, at each u from DB. Everything below stage 8 is numeric. Row 8 = g then has (E_0), (E2), (E_1) in a_86, a_87, z, Y_8; Y_8 = x·Q(z); and Θ(z) = (y − (2/u)λ(z))ζ_8. Add 98.1(d) and 99.2 for the top.
3. An exact elimination for finite-σ (Z12-σ).
4. (6-C), |Z′| = 4 and 5, the M = 1 leaves, then c_12 ≠ 1.

```json
{"session": 102, "item": "R+E+G",
 "verdict": "Final synthesis G reissued in full (master table, chains, open leaves with reduced systems, pending scripts CH-DB, what non-existence for c_12 = 1 and the case c_12 != 1 still need, ledger). Session 101 refereed: 101.1, 101A, 101B stand, every constant re-derived. New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-S), hand proofs: Lemma 102.1: (tD)' = 5 D(1-t), and for the quintic Theta of 101.1(e) Theta'(0) = 5 nu/126, Theta'(2u) = 5 nu D(1-2u) for every linear lambda. Theorem 102A: if stage 7 has zero weight (w_2 = 8 or 9) then (2u-y)(2u-z) = eps y z with eps = 126 D(1-2u), so z = 2u(2u-y)/(2u-y+eps y) in closed form and b_1 != 0 (b_1 = 0 would make 2u a right-Radau node, eps = 0, z = 2u); hence (6-S) with b_1 = 0 is empty except w_2 = 7, which Script DA Part B decides (there Theta needs a double root at 2u). Lemma 102.2: on any six-node degree-8 rule with nodes 0, a, n_1, n_2, n_3, 1 the quartic (t-1)(t-n_1)(t-n_2)(t-n_3) is proportional to Uhat_a = K_4(.,a) - 79380 D(1-a) D, and b_1 Uhat_a(0) = -126 D(1-a). Corollary 102B: in (6-S) the weighted nodes v_2, v_3, w are the roots of Q1_u = Uhat_2u/(t-1), functions of u alone; for w_2 <= 8 one univariate equation E(u) = Res_t(Q1_u, K~(u,.)) = 0 remains (Script DB lists its admissible real roots: a list, not a decision; outcome unknown); for w_2 = 9 all nodes are functions of (u, y). Open for c_12 = 1: (Xak7) with b_1 != 0 pending CI, CJ; Z = {1,2} pending CM-CS (finite-sigma (Z12-sigma) grid-limited, needs an exact elimination); (B4) pending CW; |Z'| = 4 with dim W_4 = 1; |Z'| = 5; |Z'| = 6: (6-S) with b_1 = 0, w_2 = 7 pending DA, (6-S) with b_1 != 0 (rows 9-12 open), (6-C); M = 1 sub-leaves of L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: c_12 != 1. No 12-stage method found; finite-sigma (Z12-sigma) and (6-S) with b_1 != 0 are untested candidate shapes. Nothing run.",
 "status": {"R": "settled through session 101; 102.1, 102A, 102.2, 102B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: L-W4 empty; L-alpha3Z, M = 0: |Z'| = 3 empty; Z' = {2,e} empty except (Xak7) with b_1 != 0 (CI, CJ pending); Z = {1,2} reduced to scripts CM-CS (finite sigma grid-limited); Z' = T empty; (B4) reduced to CW; |Z'| = 6: (6-S) with b_1 = 0 empty except w_2 = 7 (DA pending), (6-S) with b_1 != 0 reduced to one univariate node equation for w_2 <= 8 (DB list) with rows 9-12 open, (6-C) framed; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 = 1 reduced to D(1) (59A); c_12 != 1 framed only (58B, 59C, 95A(i))", "G": "reissued in full in session 102 (STATE table and 3.2-3.6)", "H": "in progress: Lemmas 5, 6, 8 and five excluded rows proved (58A, 95.2); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: run CH-DB and enter decisions; (6-S) with b_1 != 0, rows 8-12 at DB's roots (write the candidate ansatz if one survives); exact elimination for finite-sigma (Z12-sigma)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 101.1 [CHECKED].** Recomputed from rows 2 to 6.
- (R1), (R2), (R3), (RQ) follow from τ = 0, d_3 = βq, d_4 = (δ_1 + δ_2c)q and Aq = (u − c)q with β − x² = −2xu/3 and δ_1 + δ_2c − x³ = −x(u² − uc/2). They hold at rows 3, 4, 5 and at row 6 with the stated a_63, a_64, a_65; row 6 has four conditions on three entries, and they are consistent.
- d_5(5) = 20u⁵/3 − 32u⁵/5 = 4u⁵/15, so ν = 2u⁴/(15D(2u)).
- (L5): rows 3, 4, 5 give k = −5/(2u), w(u) = −u², w(2u) = 2u². Row 6 gives y²(y − u)(y + 2u) − y⁵/(2u) = (y² − 2u²)P(y).
- (E_0): the right side c²(c − 2u)²/4 + (u/2)(c − 2u)Y equals ζ.
- (E2): the column function equals (2/u)(ζ + cπ(c)) and the right side equals (2/u)cζ.
- (W): H − t³(t − 2u)²/4 = −t⁵/20 + ut⁴/4 − u²t³/3 + νtD = tK(u, t)/(60D(2u)).
- (e): dim(P_5(c) + D_5) ≤ dim E_5 ≤ 10 gives a polynomial defect, which must be a multiple of cD(c). H(2u) = (96 − 180 + 80 + 4)u⁵/15 = 0, so the Y-coefficient factors as (t − 2u)λ. λ(u) = 2H(u)/u³ = 7u²/30 + 2νD(u)/u².

**Theorem 101A [CHECKED].** Cases (i), (ii), (iii) and (v) follow from (E_0), (E2), (W) as written. K(u, 2u) = 8u⁴D(2u) − D(2u)·4u²·2u² = 0. In (ii), z ≠ 0 because Y_7 = P(z) ≠ 0. The five orders: w_3 = 10 gives w_2 ∈ {7, 8, 9}; w_3 = 9 gives w_2 ∈ {7, 8}.

**Corollary 101B [CHECKED].** With b_1 = 0 the node polynomial is (t − 1)r(t) with r orthogonal to P_3 for the weight 1 − t, so r is a multiple of D(1 − t).

No error. One remark: 101B's system in (u, v_2) is replaced by one equation in u (102B below).

## 3. Work

### 3.1 New in (6-S)

**Lemma 102.1 [PROOF].**
- (tD)′ = 5t⁴ − (80/9)t³ + 5t² − (20/21)t + 5/126. Expanding 5D(1 − t) gives the coefficients 5, −80/9, 5, −20/21, 5/126. This is 86.1, re-derived.
- Θ = H + (t − 2u)λP with H = G_1 + νtD, G_1′ = tπ and P = t² − t³/(2u). P has a double root at 0 and P(2u) = 0, so the λ-term has zero derivative at 0 and at 2u.
- Hence Θ′(0) = νD(0) = 5ν/126 and Θ′(2u) = 2u·π(2u) + ν(tD)′(2u) = 5ν·D(1 − 2u). ∎

**Theorem 102A [PROOF, given 101.1(e), 101A(ii)].** Let ε = 126·D(1 − 2u).

(a) Let stage 7 lie in Y (7 = g). By 101A(ii), Θ = θ·t(t − u)(t − 2u)(t − y)(t − z) with five distinct roots. So Θ′(0) = 2θu²yz and Θ′(2u) = 2θu²(2u − y)(2u − z). Dividing and using 102.1 gives

  (2u − y)(2u − z) = ε·y·z.

The left side is not zero, so ε ≠ 0, and z = 2u(2u − y)/(2u − y + εy).

(b) If b_1 = 0, the five weighted nodes 2u, v_2, v_3, w, 1 carry a degree-8 rule, so 2u = 1 − ξ with D(ξ) = 0 (101B) and ε = 0. This contradicts (a). So b_1 = 0 forces w_2 = 7.

(c) For w_2 = 7, Θ vanishes at 0, u, 2u, y (rows 3 and 6) and has a fifth root r with (2u − y)(2u − r) = ε·y·r. If b_1 = 0 then r = 2u. ∎

**Lemma 102.2 [PROOF].** Let a rule be exact to degree 8 on distinct nodes 0, a, n_1, n_2, n_3, 1, with weight β_0 at 0 (possibly zero) and β_a ≠ 0 at a. Let U be the quartic that vanishes at 1, n_1, n_2, n_3 with β_aU(a) = 1.
- For k ≤ 4, ∫U·t^k = a^k + β_0U(0)δ_{k0}.
- So V = U − K_4(·, a) has ∫V·t^k = 0 for k = 1, …, 4. Then tV ⊥ P_3 and V = κD.
- U(1) = 0 with K_4(1, a) = 630·D(1 − a) and D(1) = 1/126 gives κ = −79380·D(1 − a). So U = Û_a.
- ∫U = 1 + κ/630, so β_0·Û_a(0) = −126·D(1 − a). ∎

**Corollary 102B [PROOF].** In (6-S) take a = 2u and β_a = b_5.
- v_2, v_3, w are the three roots of Q1_u = Û_{2u}/(t − 1), and b_1·Û_{2u}(0) = −ε.
- For w_2 ∈ {7, 8}, 101A gives K̃(u, v_2) = 0, so **E(u) := Res_t(Q1_u(t), K̃(u, t)) = 0**. This is one equation in one unknown and replaces the pair (F, K̃) of 101B.
- For w_2 = 9 (stages 7, 8, 9, 10 = g, g′, w_2, w_3): z comes from 102A(a), c_8 from the linear equation of 101's 3.3, and the weighted nodes from u. So every node is a function of (u, y).

**Count (a count, not a proof).**
- w_2 = 7: the nodes of stages 1 to 7 and all weighted nodes are fixed by a root u of E.
- w_2 = 8: the weighted nodes are fixed by a root of E; y is free and z = z(u, y).
- w_2 = 9: two free parameters, u and y.
- Rows 9 to 12 and the columns are not counted.

### 3.2 Synthesis G: what is established, with chains

**Any c_12.**
- Theorem S, Corollary 1, Theorem D (session 3).
- 58.1 (Fang's Lemma 8), 58.2 (Lemma 5), 58A (excluded rows), lock 58B.
- 8E, 14.1, 49.1.
- 59.1 → 59A (c_12 = 1 gives a D(1) twin).
- 95.1, 96.1 (deleting a zero-weight stage) → 95A(i), 95.2 (Lemma 6 from Butcher's bound).

**With c_12 = 1 (D(1) by 59A).** Flag: 13A = 17A (dim D_4 = 3, dim 𝒩 = 3) and 42B (dim D_5 ≤ 5).

| Empty leaf | Chain |
|---|---|
| M = 2, z = 2, 3 | Fang Thm 2 → 15A, 16, 18C, 19A, 20A, 21A |
| M = 0, z = 1, distinct nodes | Theorem D |
| M = 0, z = 1, repeated node (L-α) | 4, 5A, 5B, 7A → 34A, 35, 36A, 37 → 38C, 39A, 40B, 41A, 42.1, 42A → 54.1, 54.2 → 63.1, 63A; AJ–AR, AN, BC, BF, BN |
| M = 0, z = 2, W_3 = 0 | 10.1–11 → 12A, 12D; 13B |
| M = 1, z = 0 | 24A, 26A, 27A, 27B → 28A–29A, 31A, 32A → 40A; AD–AF |
| M = 1, z = 1 | 49.1, 49B → 53A; BE |
| M = 1, m = 2 off L-L2, L-K | 21, 22A, 22C, 23 |
| L-M1m3 with m = 3, or z = 2 with 12 ∉ S | 20B, 67B, 69A |
| L-W4, z = 4 | 43, 44A, 44B; AS, AV |
| L-W4, z = 5 | 45.1, 45A, 45B, 46, 47A, 48A, 50A; AX, AY, BB |
| L-W4, z = 6 (b_1 ≠ 0), z = 7 (b_1 = 0) | 48B, 52.1; 55A, 56A, 56B; 57.1, 57A; 60A, 61.1, 62A; 64A–70B; AZ, BD, BG–BI, BL, BM, BO–BU |
| L-α3Z, \|Z′\| = 3 | 49C → 71.1, 71.2, 71A → 72.1, 72A; BV, BW |
| Z′ = {2,e}, case (b) | 73.1, 73A → 74.1, 74A, 74B → 75.2, 75A; BX–BZ |
| Z′ = {2,e}, case (a), κ = 0 | 76.1–76A → 77.1, 77A; 78.1, 78.2, 78A, 78B; CA–CC |
| (Xaκ4) | 78C → 79.1–79.3 → 80.1, 80A → 82.1–82.3; CD, CE, CG |
| (Xaκ7), b_1 = 0 | 81.1, 82.2 → 86.1, 86.2, 86A |
| Z = {1,2}: R1, (Z12-d), N ≤ 8 off (Z12-7) | 86.2, 86.3, 86B → 91.1, 91.2, 91A; 87.1, 92.2, 92A; 93A, 93B |
| Z′ = T = {2,t} | 94.1 → 95.1, 95A, 95B; Butcher's bound |
| (6-S), b_1 = 0, w_2 ≥ 8 | 98.1, 99.1 → 100.1, 100.2 → 101.1, 101A → 102.1, 102A |

### 3.3 Synthesis G: open leaves for c_12 = 1

**Reduced to a deciding script (pending).**

| Leaf | Reduced system | Script |
|---|---|---|
| (Xaκ7), b_1 ≠ 0: c_e ≠ 0; c_e = 0 with q_5 = 0; e = 8 | E3(u) = 0 with E2 or E4: two polynomials in u | CI |
| (Xaκ7-0B): c_e = 0, q_5 ≠ 0, e ∈ {9, 10} | at each root of E3: 24 linear equations, 18 unknowns | CJ |
| (Z12-σ), σ = ∞ | F_1(u) = 0 and T(u) = 0 | CM |
| (Z12-k0-4) | four polynomial equations in u | CO |
| κ = 0, seven nodes | F_0(u) = 0, then 34 linear equations, 19 unknowns | CP |
| (Z12-R2); (Z12-7), ρ = u | three equations in (u, y); two in u | CQ |
| (Z12-7), ρ = c_6 or c_7 | four conditions on (u, ρ) | CR |
| (Z12-σ), node variant | (N1), (N2), (N3) in (u, σ) | CS |
| (B4) | system (N4): five equations, four unknowns | CW |
| (6-S), b_1 = 0, w_2 = 7 | K̃ at 12 right-Radau pairs | DA Part B |

**Finite or one-parameter, not decided.**
- **(Z12-σ), finite σ** (87A, 88A, 89.1): every scalar is a function of u and one equation T(u) = 0 remains, then a 24 × 19 linear test. CN scans a grid. An exact eliminant is still needed.
- **(6-S), b_1 ≠ 0, w_2 ≤ 8:** E(u) = 0 (102B); DB and DA Part C list the node sets; rows 9 to 12 are open.
- **(6-S), b_1 ≠ 0, w_2 = 9:** nodes are functions of (u, y); rows 9 to 12 are open.

**Framed only.**
- **(6-C):** Δ_2 on the nodes of g, g′ with zero sums (99.1); (C1) and (C2) for w_3 = 9 (99.2).
- **|Z′| = 4, dim W_4 = 1:** T = {2} with Z′ = {2} ∪ three stages, or (A4-T) (96.3).
- **|Z′| = 5:** W_4 = 0, dim R = 1, {2, 3, 4, f} ⊂ Z′.
- **M = 1, m = 1, z ≥ 2:** |Z′| = 2 (two of {3, 4, f}, T = S), or |Z′| = 3, 4 ({3, 4, f} ⊂ Z′) (49B).
- **L-L2** (M = 1, m = 2, z = 2); **L-K** (z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}); **L-M1m3** (m ≥ 4, z ≥ 2).

No count exists for the framed leaves. The tools not yet tried on them are 95.1 and 96A (zero-weight tops), 100.1 (stage 5), 101.1 (the level-5 system) and 102.2 (weighted nodes from one node).

### 3.4 Synthesis G: what non-existence for c_12 = 1 still needs

1. **Ten decisions:** CI, CJ, CM, CO, CP, CQ, CR, CS, CW and DA Part B, each reporting no survivor.
   - Algebra checks: CK, CL, CU, CV, CX, CY, CZ, DA Part A, DB Parts A and B.
   - CH is superseded by CI, and CT by 95B.
   - CN and DB Part C are lists.
2. **Three reductions finished:** finite-σ (Z12-σ), and (6-S) with b_1 ≠ 0 in both sub-cases.
3. **Seven framed groups closed:** (6-C); |Z′| = 4 with dim W_4 = 1; |Z′| = 5; M = 1 with m = 1 and z ≥ 2; L-L2; L-K; L-M1m3.
4. **External statements proved or checked:** Fang's Theorem 2 (M ≤ 2 for z ≤ 1; the pair structure for M = 2), strict growth (dim D_3 = 2), Butcher's bound (1985).
5. **An independent reading of the hand proofs.**
   - Read by a second model: Theorem S, Corollary 1, 58.1, 59.1, 59A, 17A and 14.1. Theorem D was read by Claude Opus 5.5.
   - Priority for the rest: 42B, 49.1, 49A to 49C, 69A, 95.1, 95A, 96A, then the chains of 3.2 in table order.

### 3.5 Synthesis G: what the case c_12 ≠ 1 needs

Unchanged since session 59, apart from 95A(i) (N_8 = 0 and N_7 has weighted tops, any c_12) and the deletion lemmas 95.1 and 96.1, which need no D(1).

**Known.**
- Δ_1(12) ≠ 0 and dim E_7 ≤ 11.
- Either Δ_1 sits on at least nine node values, or a lower stage shares c_12 and carries Δ_1. The second always holds in rows M = 1, 2.
- Under the lock 58B: dim D_4 = 3 and M ∈ {0} ∪ {≥ 3}.
- A pair {j, 12} folds to an 11-stage method of order 9 − ν.
- The squeeze is one weaker at j = 4 (correction 8).

**Needed.**
1. An analogue of 13A off the lock.
2. Rows M = 1, 2 through the fold.
3. Row M = 0 under the lock, on the model of Theorem D.
4. Fang's Theorem 3(4).
5. An audit of which row-only results transfer. Candidates: 27A, 69A, 78.2, 86.2, 100.1, 101.1(a), (c), (d).

I make no conjecture for this case.

### 3.6 Synthesis G: ledger and picture

- **External, unchecked:** Fang's Theorems 1 (growth) and 2; Butcher's bound.
- **Second model's reading:** the sixteen statements of brief section 3.
- **Scripts run (sessions 1 to 82):** all algebra passes. Exact decisions: (P2), AY, AZ, BD, BI, BN, BU, BW, CB, CD, CE, CG.
- **Scripts unrun (this run):** CH to DB, 21 scripts.
- **Hand proofs read once by the same model:** sessions 4 to 101, except the second-read items.
- **Unread:** 102.1, 102A, 102.2, 102B.

**Picture.**
- For c_12 = 1 the table is empty except for one leaf family, L-α3Z, and three small M = 1 leaves.
- Inside L-α3Z, every sub-leaf with at most three zero weights besides stage 1 is empty or sits on a deciding script, except finite-σ (Z12-σ).
- The branch (6-S) meets every dimension bound with equality (99.3). It now has a finite weighted-node system and is the first place where a candidate could appear.
- **[CONJECTURE]** No 12-stage method of order 9 with c_12 = 1 exists. The evidence is the overdetermined counts and the uniform outcome of the twelve decisions run so far. It is not a proof.

## 4. Computations to run

**Script DB (session 102).**

*Purpose.*
- Part A checks 102.1 and the closed form of z in 102A exactly.
- Part B checks 102.2 exactly: K_4(t, 0) = 630D(t), K_4(1, a) = 630D(1 − a), Û_a(1) = 0, the moments of Û_a, and t(t − a)Û_a ⊥ P_2.
- Part C forms E(u) = Res_t(Q1_u, K̃(u, ·)) exactly and lists, for each real root, the weighted node set 0, 2u, v_2, v_3, w, 1 with its weights and ε.

*Confirms / refutes.*
- A FAIL in Part A or B refutes 102.1 or 102.2.
- Part C claims nothing about the list. An empty list would close (6-S) with w_2 ≤ 8. A non-empty list is the input for rows 8 to 12. Its node sets should agree with DA Part C's.

*Exact or numerical.* Parts A and B are exact. In Part C the eliminant and the root isolation are exact; the nodes and weights are 45-digit numbers.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 50
t, u, a, y, l0, l1 = sp.symbols('t u a y l0 l1')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
I = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))

# ---------------- Part A: Lemma 102.1, Theorem 102A (exact) ----------------
nu = 2*u**4/(15*D(2*u))
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th = G1 + nu*t*D(t) + (t - 2*u)*(l0 + l1*t)*(t**2 - t**3/(2*u))
dTh = sp.diff(Th, t)
out("A1 (tD)' = 5 D(1-t)", Z(sp.diff(t*D(t), t) - 5*D(1 - t)))
out("A2 Theta'(0) = 5 nu/126 and Theta'(2u) = 5 nu D(1-2u) for every linear lambda",
    Z(dTh.subs(t, 0) - 5*nu/126) and Z(dTh.subs(t, 2*u) - 5*nu*D(1 - 2*u)))
eps = 126*D(1 - 2*u)
zc = 2*u*(2*u - y)/(2*u - y + eps*y)
out("A3 z = 2u(2u-y)/(2u-y+eps y) solves (2u-y)(2u-z) = eps y z",
    Z((2*u - y)*(2*u - zc) - eps*y*zc))

# ---------------- Part B: Lemma 102.2 (exact) ----------------
Hinv = sp.Matrix(5, 5, lambda i, j: R(1, i + j + 1)).inv()
K4 = sp.expand(sum(Hinv[i, j]*t**i*a**j for i in range(5) for j in range(5)))
out("B1 K4(t,0) = 630 D(t) and K4(1,a) = 630 D(1-a)",
    Z(K4.subs(a, 0) - 630*D(t)) and Z(K4.subs(t, 1) - 630*D(1 - a)))
Uh = sp.expand(K4 - 79380*D(1 - a)*D(t))
out("B2 Uhat_a(1) = 0; int Uhat_a = 1 - 126 D(1-a); int Uhat_a t^k = a^k (k=1..4); t(t-a)Uhat_a orthogonal to P_2",
    Z(Uh.subs(t, 1)) and Z(I(Uh) - 1 + 126*D(1 - a))
    and all(Z(I(Uh*t**k) - a**k) for k in range(1, 5))
    and all(Z(I(t*(t - a)*Uh*t**k)) for k in range(3)))

# ---------------- Part C: the univariate eliminant E(u) and the list ----------------
Ua = sp.expand(Uh.subs(a, 2*u))
Q1, r1 = sp.div(sp.Poly(Ua, t), sp.Poly(t - 1, t))
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt, r2 = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
out("C0 exact divisions: (t-1) | Uhat_2u and (t-2u) | K", r1.is_zero and r2.is_zero)
Q1e, Kte = Q1.as_expr(), Kt.as_expr()
E = sp.Poly(sp.expand(sp.resultant(Q1e, Kte, t)), u)
found = 0
if E.is_zero:
    out("C1 E(u) is not identically zero", False)
else:
    out("C1 E(u) is not identically zero", True)
    fl = sp.factor_list(E.as_expr())[1]
    print("  E(u): degree", E.degree(), "; factor degrees",
          [(sp.Poly(f, u).degree(), m) for f, m in fl], flush=True)
    roots = []
    for f, m in fl:
        for r in sp.real_roots(sp.Poly(f, u)):
            roots.append(r.evalf(45))
    print("  real roots of E:", [sp.N(r, 15) for r in roots], flush=True)
    for u0 in roots:
        if abs(u0) < 1e-30 or abs(D(2*u0)) < 1e-30:
            print("  u = %s: excluded (u = 0 or D(2u) = 0)" % sp.N(u0, 15), flush=True)
            continue
        q = sp.Poly(Q1e.subs(u, u0), t)
        rts = q.nroots(n=45, maxsteps=2000)
        if q.degree() < 3 or any(abs(sp.im(r)) > 1e-30 for r in rts):
            print("  u = %s: Q1 has degree < 3 or non-real roots; not admissible" % sp.N(u0, 15), flush=True)
            continue
        rts = [sp.re(r) for r in rts]
        kv = [abs(Kte.subs({u: u0, t: r})) for r in rts]
        i2 = min(range(3), key=lambda i: kv[i])
        if kv[i2] > 1e-25:
            print("  u = %s: no root of Q1 with K~ = 0 (|K~| = %s)" % (sp.N(u0, 15), sp.N(kv[i2], 6)), flush=True)
            continue
        nodes = [mp.mpf(0), 2*mp.mpf(str(u0)), mp.mpf(str(rts[i2]))] + \
                [mp.mpf(str(rts[i])) for i in range(3) if i != i2] + [mp.mpf(1)]
        gap = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
        if gap < mp.mpf(10)**(-15):
            print("  u = %s: coincident nodes; not admissible" % sp.N(u0, 15), flush=True)
            continue
        V = mp.matrix(6, 6); rh = mp.matrix(6, 1)
        for k in range(6):
            rh[k] = mp.mpf(1)/(k + 1)
            for j in range(6):
                V[k, j] = nodes[j]**k
        w = mp.lu_solve(V, rh)
        ex = max(abs(sum(w[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1)) for k in (6, 7, 8))
        e0 = 126*D(1 - 2*u0)
        adm = ex < mp.mpf(10)**(-30) and all(abs(w[j]) > mp.mpf(10)**(-20) for j in range(1, 6))
        print("  u = %s: v_2 = %s, {v_3, w} = {%s, %s}, eps = %s, weights %s, degree-8 defect %s: %s"
              % (sp.N(u0, 15), mp.nstr(nodes[2], 15), mp.nstr(nodes[3], 15), mp.nstr(nodes[4], 15),
                 sp.N(e0, 12), [mp.nstr(w[j], 10) for j in range(6)], mp.nstr(ex, 3),
                 ("ADMISSIBLE" + (" (b_1 = 0)" if abs(w[0]) < mp.mpf(10)**(-20) else " (b_1 != 0)")) if adm
                 else "not admissible"), flush=True)
        found += 1 if adm else 0
    print("LIST (Part C; exact eliminant and root isolation, 45-digit nodes): %d admissible weighted node "
          "set(s) for (6-S) with w_2 <= 8. A list, not a decision; compare with DA Part C." % found, flush=True)
print("VERDICT: Parts A, B exact (102.1, 102A's closed form, 102.2). Part C decides nothing: "
      "%d node set(s) to carry to rows 8-12." % found, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Scripts CH to DA** are unchanged and still pending. Section 3.4 lists which of them decide leaves. CW must be joined at its split line before it is run.
