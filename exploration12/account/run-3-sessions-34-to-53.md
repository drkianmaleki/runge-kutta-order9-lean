# Notebook of the third Fable research run on order 9 with 12 stages (10 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md and sessions 17 to 33 in ..\fable-12stage-2026-12-10\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the computations proposed in this run has been run.



---

<!-- session 34, 2026-12-10 14:43, 12 min -->

## 1. STATE

**Headline.** Nothing was run. **Generic (S1) of leaf L-α is empty**, by a hand proof; Script AJ (below) re-checks all its algebra exactly. Both candidates of Appendix 4 fail a new condition on u alone, U_3(2u) = −4·U_3(u). It comes from the order condition Δ_2·(q∘q) = 0, which, as far as the STATEs I can see show, no earlier session used.

**Established this session** (configuration (α): M = 0, b_2 = 0 only, c_4 = c_5 = 2u, D(1), branch (S); notation of sessions 5–8).

- **Session 33 [CHECKED]**: Lemma 33.1, Theorem 33A, Proposition 33B. No error.
- **Lemma 34.1 (twin lemma) [PROOF]**. Assume (G1) (the ten weighted node values are distinct) and Δ_{2,1} = 0 (sub-branch (S1)). Then:
  - there is a cubic Q with q_i = Q(c_i) on the seven simple stages and at stage 4;
  - q_5 = 0, so a_52 = 0, Y_5 = 0, and row 5 is Simpson's rule on [0, 2u];
  - Δ_{2,5} = 0 and Δ_{2,4} ≠ 0.

  The proof uses only node forms and the order conditions Δ_2·q² = 0 and b·(q²c^k) = 0 for k ≤ 2. It does not need (G2), (G3) or Theorem 6A.
- **Corollary 34.2 [PROOF]**. If rows 6 and 7 are polynomial rows (Corollary 7B), then x·Q(t) = P(t) + k(t − u)(t − c_6)(t − c_7) with k·u(2u − c_6)(2u − c_7) = −2u².
- **Theorem 6A in (S1) [CHECKED]**. I re-proved gcd(v, U_3) = 1 under (G2) by a short argument (3.3). With (G3) this gives Q = C·U_3.
- **Proposition 34.3 [PROOF, hand algebra; Script AJ]**. C(u) = N(4u − 1)/8 with N(z) = 21z³ + 7z² − 7z − 1, and π_4 − 2π_3 = (z − 1)N(z). So C(u) = 0 ⟺ K_3(1, 2u) = 0 ⟺ U_3(1) = 0. At the candidates the curve q = C·U_3(c) also passes through stage 12.
- **Theorem 34A [PROOF, given 5B, 7B, 8C, 8G and the identity T = −126·u·C(u)·D(2u) of Appendix 4]**. Generic (S1) is empty.
  - The condition is U_3(2u) + 4U_3(u) = 0.
  - Modulo C it reduces to 147u² − 76u + 8 = 0.
  - C is an irreducible cubic (rational-root test, 3.4), so the two have no common root.
  - Hand values of U_3(2u)/U_3(u): +0.657 at u_1 and −5.841 at u_3. The required value is −4.
- **Proposition 34.4 [PROOF]**. In generic (S0):
  - S = c_6 + c_7 and Π = c_6c_7 are rational functions of u, from a 2 × 2 linear system (Z0), (T6);
  - Δ_2·q² = 0 gives one new equation (Y0), which fixes Y_5 and shows q_5 ≠ 0.

  So in (S0) the first seven stages form a one-parameter family in u, and u is not confined by them.
- **Lemma 34.5 (interpolation principle) [PROOF]** and a **lead for L-P1 [SKETCH]**. In (P1) the order conditions b·(q²c^k) = 0 force q on the six simple stages to be interpolated by a cubic Q. With 28B this gives U = −f·Q identically, so f is a constant times (t − r) with r a root of U. That removes one unknown and should confine u to finitely many values through (T6). I cannot see 28B's proof, so sign conventions must be checked first.

**What this session changed.**
- D2, generic (S1): two candidates → empty.
- The exceptional cases (X2), (X3) inside (S1) keep the conclusions of Lemma 34.1 (q_5 = 0, cubic Q) as long as (G1) holds.
- (S0): explicit first-stage data and one new equation.

**Where 12 stages is used.** Only through (α) and Theorem 5B (a_{12,2} = 0, Λ representable). Khashin's 13-stage family has no twin, so nothing here touches it.

**Resting on what.**
- Lemma 34.1: 5B (a_{12,2} = 0) and Fang's Lemma 8.
- Theorem 34A: also Corollary 7B, Theorem 8C (algebra machine-checked by Scripts H and I; re-derived by session 28), and Script I's exact identity for T.

**Agenda.**
- D2: in progress. Generic (S1) empty. Open: (S0); (X1)–(X3); branch (C).
- E: unchanged (seven leaves), with one lead for L-P1.
- F: unchanged.
- G: stands as sessions 32 and 33 wrote it; rewrite due before the run ends.

**Plan** (about 17 sessions left).
- 35: (S0).
- 36: (X1)–(X3) and branch (C).
- 37–38: L-P1 with the lead.
- 39–42: L-W4, level 5.
- 43: L-α3Z.
- 44–46: L-L2, L-K, L-M1m3, L-F.
- 47–48: G.
- Rest: buffer.

**Where session 35 should start: generic (S0).**
1. Data: S(u), Π(u) from (Z0), (T6); then p(t) up to scale from F_0; then c_8 from 8D with Y_8 = −xE·c_8U_3(c_8)/p(c_8).
2. Closing conditions to try, in this order:
   - (a) column 11: ω_11 = (1 − c_11)²/2, with the four quadrature conditions on P_3 (3.5 lists the unknowns);
   - (b) level 6 at row 9 (session 8's item 2);
   - (c) Proposition 33B(e), (f) at stage 1, where Δ_{2,1} ≠ 0.
3. First question: does (Z0) with (T6) admit real c_6, c_7 for real u? The script of session 35 should print the discriminant S² − 4Π as a function of u.

```json
{"session": 34, "item": "D2",
 "verdict": "Leaf L-alpha, generic (S1), is empty (hand proof; Script AJ re-checks the algebra exactly). New twin lemma from the order conditions Delta_2.(q*q) = 0 and b.(q*q*c^k) = 0: in (S1) with distinct weighted nodes, q is a cubic Q of the node on the simple stages and at stage 4, while stage 5 has q_5 = 0 and Delta_2 = 0. With Theorem 6A (re-derived) Q = C U_3, so U_3(2u) = -4 U_3(u); modulo C(u) = 168u^3-112u^2+21u-1 this is 147u^2-76u+8 = 0, coprime to the irreducible C, so both candidates of Appendix 4 fail (ratios +0.657 and -5.841 instead of -4). Also: C(u)=0 iff U_3(1)=0; in (S0) c_6+c_7 and c_6c_7 are rational in u and one new equation fixes Y_5; lead for L-P1 (U = -fQ). Session 33 re-derived, no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: leaf L-alpha; branch (T) empty; generic (S1) empty (hand proof, Script AJ pending); open: (S0), (X1)-(X3), branch (C)", "E": "in progress: seven open leaves L-P1, L-alpha3Z, L-W4, L-L2, L-K, L-M1m3 (and L-alpha under D2); lead for L-P1 (U = -fQ)", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten at the end of this run"},
 "next": "D2: generic (S0) with (Z0), (T6), (Y0)", "all_settled": false}
```

## 2. Check of the previous session

**[CHECKED] Lemma 33.1.** Let v ∈ E_3 be supported at node x, with interpretation p of degree ≤ 3 and σ = b·v. For m ≤ 5 the product v∘c^m has degree ≤ 8, so ∫p·t^m = σx^m. Take r = (t − x)²p, of degree ≤ 5. Then ∫(t − x)²p² = 0, so p = 0 and σ = 0.

**[CHECKED] Theorem 33A.**
- For v ∈ E_4 ∩ ℝ^Γ, Lemma 32.1 gives v = σK_4(x, c) + w with w ∈ D_4.
- K_4(·, 0) is orthogonal to t·P_3, so it is a multiple of D; K_4(0, 0) = 25 = 630·D(0).
- Under (h1), stage 1 gives σ·630·D(x) = 0. Under (h2), stage 12 gives σ·630·D(1 − x) = 0, by reflection.
- So σ = 0 and v ∈ D_4 ∩ ℝ^Γ = 0. Since E_4 = Ann(N_4), the restriction N_4 → ℝ^Γ is onto.
- Last sentence: D(1) ≠ 0 covers x = 0 and x = 1. Otherwise D(x) and D(1 − x) have no common root (Script AH).

**[CHECKED] Proposition 33B.**
- A member α·e_2 + (β + γc)q of D_4 supported on weighted stages at one node has α = 0 (stage 2), then β + γc = 0 (q meets three node values).
- q_12 = 0 gives (h2) where needed.
- On a node group, the rows c^kΔ_2 are proportional, so rank(N_4|_Γ) ≤ 2. Parts (b)–(f) follow.

**Consistency with this session.** Lemma 34.1 gives Δ_{2,5} = 0 ≠ Δ_{2,4}, which agrees with 33B(c) (ω_4 ≠ ω_5).

No error found.

## 3. Work

### 3.1 Setting and node forms

Configuration (α), D(1), branch (S), 12 stages. Quoted facts:

- q = Ae_2, with q_1 = q_2 = 0, q_3 = u²/(2x), q_4 = −2u²/x ≠ 0, q_5 = Y/x, δ = q_5 − q_4 ≠ 0 (sessions 4, 7).
- q_12 = 0 (Theorem 5B).
- Only b_2 vanishes. (G1): the node values 0, u, τ = 2u, c_6, …, c_11, 1 are distinct.
- Π_8 = (t − u)(t − τ)∏_{6..11}(t − c_i), and I = {3, 6, …, 11}.

For a row ρ write ρ̄(y) for the sum of ρ over the stages at node y. **[CHECKED]**

- (N1) Δ_2 vanishes at stages 2 and 12 and kills c^k for k ≤ 6. On the nine nodes 0, u, τ, c_6, …, c_11: Δ̄_2 = p/(tΠ_8)′ with deg p ≤ 1.
- (N2) σ = Δ_2∘q lives on stages 3..11 and kills c^k for k ≤ 3: σ̄ = κ_3/Π_8′ with deg κ_3 ≤ 3.
- (N3) μ = b∘q lives on stages 3..11 and kills c^k for k ≤ 5: μ̄ = p_μ/Π_8′ with deg p_μ ≤ 1.

Two order conditions, since q ∈ D_3 and q∘q ∈ D_6:

- (O1) Δ_2·(q∘q) = 0, by Fang's Lemma 8 (Δ_2 annihilates E_6). I re-derived that lemma for r = 2 by integration by parts.
- (O2) b·(q∘q∘c^k) = 0 for k = 0, 1, 2.

A fact used repeatedly: if deg F ≤ 6, then Σ F(y)/Π_8′(y) over the eight roots y of Π_8 is 0.

### 3.2 The twin lemma

**Lemma 34.1 [PROOF].** Assume (G1) and Δ_{2,1} = 0, with Δ_2 ≠ 0. Then p = p_1t with p_1 ≠ 0, and with Q = κ_3/p_1:

- (a) Δ_{2,i} = p_1/Π_8′(c_i) ≠ 0 and q_i = Q(c_i) for i ∈ I;
- (b) Δ_{2,5} = 0, q_5 = 0, Δ_{2,4} = p_1/Π_8′(τ) and q_4 = Q(τ).

*Proof.*
(a) p(0) = 0 gives Δ̄_2(y) = p_1/Π_8′(y) at the eight nonzero nodes. At a simple stage, σ_i = Δ_{2,i}q_i = κ_3(c_i)/Π_8′(c_i).

(b) Write Δ_j = Δ_{2,j} and w = Q(τ).
- (N1), (N2) at the twin: Δ_4 + Δ_5 = p_1/Π_8′(τ) and Δ_4q_4 + Δ_5q_5 = p_1w/Π_8′(τ). So
  (I) Δ_4(q_4 − w) + Δ_5(q_5 − w) = 0.
- (O1): Σ_I Δ_iq_i² = p_1Σ_I Q(c_i)²/Π_8′(c_i) = −p_1w²/Π_8′(τ), because deg Q² ≤ 6. So
  (II) Δ_4(q_4² − w²) + Δ_5(q_5² − w²) = 0.
- (II) minus (q_5 + w)·(I) gives Δ_4(q_4 − w)(q_4 − q_5) = 0. So Δ_4(q_4 − w) = 0, and then Δ_5(q_5 − w) = 0.
- Δ_4 + Δ_5 ≠ 0 and q_4 ≠ q_5. So exactly one twin stage j has Δ_j ≠ 0 and q_j = w, and the other, j′, has Δ_{j′} = 0.
- (O2) with (N3): on I, b_iq_i² = p_μ(c_i)Q(c_i)/Π_8′(c_i), and deg(p_μQt^k) ≤ 6 for k ≤ 2. So b_4q_4² + b_5q_5² = w(b_4q_4 + b_5q_5), that is
  (III) b_4q_4(q_4 − w) + b_5q_5(q_5 − w) = 0.
- With q_j = w, (III) reads b_{j′}q_{j′}(q_{j′} − q_j) = 0, so q_{j′} = 0.
- Since q_4 ≠ 0, j′ = 5 and j = 4. ∎

**Corollary 34.2 [PROOF].** Under Lemma 34.1 with polynomial rows 3, 6, 7 (Y_i = P(c_i), Corollary 7B):
- the cubic xQ − P vanishes at u, c_6, c_7, so xQ = P + k(t − u)(t − c_6)(t − c_7);
- at t = 2u, P(2u) = 0 and xQ(2u) = Y_4 = −2u², so
  (K) k·u(2u − c_6)(2u − c_7) = −2u².

**Remark.** Lemma 34.1 holds in the exceptional sub-cases (X2) and (X3) of (S1) too. Only (X1) breaks (G1).

### 3.3 Theorem 6A in (S1), re-derived

**[CHECKED]** Multiply Λ = δU(c)b + v(c)Δ_2 (Theorem 5B) by q and take node sums. Then vκ_3 + δp_μU vanishes at eight nodes and has degree ≤ 5, so vκ_3 = −δp_μ(t − 1)U_3.

**gcd(v, U_3) = 1 under (G2) [PROOF].**
- Let r be a common root, possibly complex. Write v = (t − r)v_1 and U = (t − r)(t − 1)U_2 with deg U_2 ≤ 2.
- By (G2) no simple node equals r. So the row Λ′ = δ(c − 1)U_2(c)b + v_1(c)Δ_2 vanishes off the twin, and Λ′ = Λ/(τ − r) there. Here U(τ) ≠ 0 by Lemma 6.1.
- Apply Λ′ to c(c − τ)g(c) with deg g ≤ 3. The Δ_2 part sees degree ≤ 6 and vanishes; the twin part vanishes; the b part is a degree-8 quadrature.
- So ∫t(t − 1)(t − τ)U_2·g = 0 for all cubics g. Take g = (t − τ)·conj(U_2): ∫t(t − 1)(t − τ)²|U_2|² = 0, so U_2 = 0. Contradiction.

Hence U_3 divides κ_3. Under (G3), deg U_3 = 3, so κ_3 = −E·U_3 and Q = C·U_3 with C = −E/p_1. E ≠ 0, since κ_3 = 0 would give p_μ = 0 and b_3q_3 = 0.

### 3.4 Generic (S1) is empty

Notation of session 7: z = 2t − 1, π_3(z) = 7z³ − 3z, π_4(z) = 21z⁴ − 14z² + 1. By Christoffel–Darboux, U_3(t) is proportional to [π_4(z)π_3(s) − π_3(z)π_4(s)]/(z − s), with s = 4u − 1.

**Proposition 34.3 [PROOF].** Put N(z) = 21z³ + 7z² − 7z − 1.
- π_4(z) − 2π_3(z) = (z − 1)N(z), by expansion.
- N(4u − 1) = 8·C(u), by expansion.
- π_3(1) = 4 and π_4(1) = 8, so K_3(1, 2u) is proportional to N(s), that is to C(u).

So C(u) = 0 ⟺ U_3(1) = 0.

**Theorem 34A [PROOF].** Generic (S1) is empty: (α), D(1), branch (S), (G1)–(G3), Δ_{2,1} = 0.

*Proof.*
1. By Lemma 34.1 and 3.3, q = C·U_3(c) at stages 3 and 4. So U_3(2u)/U_3(u) = q_4/q_3 = −4. Call this (V).
2. By 7B, 7C and 8C, T(u) = 0, and T = −126·u·C(u)·D(2u) (Appendix 4). u ≠ 0 and D(2u) ≠ 0 (8G, 33B), so C(u) = 0.
3. On C(u) = 0 we have π_4(s) = 2π_3(s) and π_3(s) ≠ 0, since consecutive orthogonal polynomials share no root. So U_3(t) ∝ (z − 1)N(z)/(z − s), with N(s) = 0.
4. With a = 2u − 1: a − 1 = 2(u − 1), a − s = −2u, s − 1 = 2(2u − 1). Condition (V) becomes
   2(u − 1)·N(2u − 1) = u(2u − 1)·N′(4u − 1).
5. N(2u − 1) = 4(42u³ − 56u² + 21u − 2) and N′(4u − 1) = 14(72u² − 32u + 3).
6. Right side minus left side = 2(840u⁴ − 560u³ − 42u² + 71u − 8) ≡ 2(−147u² + 76u − 8) modulo C.
7. C is irreducible over ℚ. A rational root is 1/q with q an integer and q³ − 21q² + 112q − 168 = 0. Modulo 7 this forces 7 | q; with q = 7m it becomes 49m³ − 147m² + 112m − 24 = 0, impossible modulo 7.
8. A nonzero quadratic shares no root with an irreducible cubic. So (V) fails at every root of C. ∎

**Hand numerics, as a check.**
- At u_3 the formula of step 3 reproduces Script I's c_6 and c_7: the ratio P/U_3 is 2.16538, 2.16546, 2.16536 at u, c_6, c_7.
- U_3(2u)/U_3(u) = −5.841 at u_3 and +0.657 at u_1.
- −147u² + 76u − 8 = −0.239 at u_3 and −3.247 at u_1.

### 3.5 Generic (S0): data and one new equation

In (S0): p = p_0 + p_1t with p_0 ≠ 0, p_μ = ℓ_1p, and q_i = −E·c_iU_3(c_i)/p(c_i) on I (Theorem 6A).

**Proposition 34.4 [PROOF].**

(a) By Theorem 7C, F_0 = 2u·xE·U_3(t) − t(t − 2u)p(t) = λ(t − u)(t − c_6)(t − c_7). Evaluate at t = 0 and t = 2u and eliminate λ/(xE):

- (Z0) U_3(0)·(4u² − 2uS + Π) + U_3(2u)·Π = 0, with S = c_6 + c_7 and Π = c_6c_7.

With (T6), 2u − S = 2Π(63τ³ − 112τ² + 63τ − 12), this is a linear system for (S, Π). So S and Π are rational functions of u.

(b) Put Q = tκ_3/p, a rational function, and w = Q(τ). (I) holds as before. In (O1) the sum over I now has a pole at r_0 = −p_0/p_1. A residue count gives

- (II′) Δ_4(q_4 − w)(q_4 − q_5) = R_0, with R_0 = r_0κ_3(r_0)²/(p_1Π_8(r_0)).

For p_1 = 0 replace R_0 by −k_3²/p_0, with k_3 the leading coefficient of κ_3.

(c) The row identity μ = ℓ(c)Δ_2 of Theorem 5B at the twin, with Λ, gives q_4q_5 = v(τ)Δ_4(q_4 − w). So

- (Y0) q_4q_5 = −v(τ)R_0/δ.

Since gcd(p, U_3) = 1 (Lemma 6.4, quoted), R_0 ≠ 0 and q_5 ≠ 0 in (S0). (O2) is automatic in (S). ∎

**Unknowns left in (S0) after (a)–(c):** u, c_9, c_10, c_11, the scale of p, ℓ_1, b_12. Y_5 is fixed by (Y0) and c_8 by row 8.

**Equations left:** four quadrature conditions on P_3 (the other five are automatic, by session 6's argument, which I re-derived); ω_11 = (1 − c_11)²/2; rows 9–12.

### 3.6 Interpolation principle, and a lead for L-P1

**Lemma 34.5 [PROOF].** Let μ = b∘q have node sums p_μ/Π_n′ on n distinct nodes, with q a function of the node there. Then b·(q²c^k) = 0 for k ≤ 2 holds iff p_μ·q is interpolated on these nodes by a polynomial of degree ≤ n − 4. At a multiple node, use the effective value Σbq²/Σbq.

*Proof.* Σ g(y)y^k/Π_n′(y) = 0 for k ≤ 2 iff the interpolant of g has degree ≤ n − 4. ∎

**Lead for L-P1 [SKETCH].**
- In (P1), μ lives on the seven distinct nodes u, 2u, c_6, …, c_10 and kills degree ≤ 5, so p_μ is a constant.
- Hence q = Q(c) with Q a cubic on the six simple stages.
- Theorem 28B gives U(c_i) + f(c_i)q_i = 0 there. The polynomial U + fQ has degree ≤ 4 and six roots, so U = −f·Q.
- Therefore f is a constant times (t − r) with r a root of U = (1 − t)V, and Q = −U/f.
- If r = 1, then Q ∝ K_3(t, 2u). This is the same curve as in L-α (S1), so rows 6, 7 and (T6) give C(u) = 0, since D(2u) ≠ 0 there too.
- The twin relation is automatic in (P1), so (V) does not transfer.

To verify next: 28B's signs, and that the seven nodes are distinct in (P1).

## 4. Computations to run

**Script AJ.**

*Purpose.* An exact check of 3.4: the kernel, the Christoffel–Darboux form, Proposition 34.3, a rebuild of T(u), the gcd of the new condition with C, and my hand reduction.

*Confirming outcome.* ALL PASS, with printed ratios near +0.657 at u ≈ 0.07279 and −5.841 at u ≈ 0.37695.

*Refuting outcome.* A FAIL on "gcd(V, C) = 1" would mean a candidate survives (V), and Theorem 34A's step 8 is wrong. A FAIL only on "T = const·u^k·C·D(2u)" would mean my rebuild of Script I's T differs from the original. Theorem 34A would then rest on Appendix 4's identity alone.

*Expected time.* Under one minute.

```python
import sympy as sp

t, s, u, z = sp.symbols('t s u z')
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# Part 1: reproducing kernel of the cubics in L2([0,1], t(1-t)dt)
w = t*(1 - t)
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*w, (t, 0, 1)))
Gi = G.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
for k in range(4):
    val = sp.integrate(sp.expand(w*K3*t**k), (t, 0, 1))
    check('reproducing property, k=%d' % k, sp.expand(val - s**k) == 0)

def p3(y):
    return 7*(2*y - 1)**3 - 3*(2*y - 1)
def p4(y):
    return 21*(2*y - 1)**4 - 14*(2*y - 1)**2 + 1
kap = sp.cancel(K3*(t - s)/sp.expand(p4(t)*p3(s) - p3(t)*p4(s)))
check('Christoffel-Darboux form, constant %s' % kap, kap.is_number and kap != 0)

# Part 2: Proposition 34.3
C = 168*u**3 - 112*u**2 + 21*u - 1
D4 = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5      # 126*D(2u)
N = 21*z**3 + 7*z**2 - 7*z - 1
check('pi4 - 2 pi3 = (z-1) N',
      sp.expand(21*z**4 - 14*z**2 + 1 - 2*(7*z**3 - 3*z) - (z - 1)*N) == 0)
check('N(4u-1) = 8 C(u)', sp.expand(N.subs(z, 4*u - 1) - 8*C) == 0)
r = sp.cancel(sp.expand(K3.subs({t: 1, s: 2*u}))/C)
check('K3(1,2u) = const*C(u), const %s' % r, r.is_number and r != 0)
check('C irreducible over Q', sp.Poly(C, u, domain='QQ').is_irreducible)

# Part 3: rebuild T(u) of generic (S1) (Theorem 7C and relation (T6))
K = sp.expand(K3.subs(s, 2*u))            # K3(t, 2u)
U3 = sp.expand(-2*u*K)
P = -t**2*(t - 2*u)/(2*u)
F1 = sp.expand(2*u*(U3.subs(t, u)*P - P.subs(t, u)*U3))
qq, rr = sp.div(sp.Poly(F1, t), sp.Poly(t - u, t))
check('F1 vanishes at t = u', rr.is_zero)
co = qq.all_coeffs()
check('F1/(t-u) is a quadratic in t', len(co) == 3)
q2, q1, q0 = co
S, Pr, tau = -q1/q2, q0/q2, 2*u
T6 = sp.together(tau - S - 2*Pr*(63*tau**3 - 112*tau**2 + 63*tau - 12))
Tnum = sp.expand(sp.numer(T6))
print('T numerator =', sp.factor(Tnum), flush=True)
check('C divides T', sp.rem(Tnum, C, u) == 0)
num, den = sp.fraction(sp.cancel(Tnum/(C*D4)))
check('T = const * u^k * C(u) * D(2u)',
      den.is_number and len(sp.Poly(num, u).terms()) == 1)

# Part 4: the new condition (V): U3(2u) + 4 U3(u) = 0
V = sp.expand(K.subs(t, 2*u) + 4*K.subs(t, u))
print('V(u) =', sp.factor(V), flush=True)
g = sp.gcd(sp.Poly(V, u), sp.Poly(C, u))
check('gcd(V, C) = 1  (generic (S1) empty)', g.degree() == 0)
res = sp.resultant(V, C, u)
check('resultant(V, C) = %s is nonzero' % res, res != 0)
print('gcd(V, T) =', sp.factor(sp.gcd(V, Tnum)), ' (information only)', flush=True)

# Part 5: the hand reduction of section 3.4
W2 = sp.expand(2*(u - 1)*N.subs(z, 2*u - 1)
               - u*(2*u - 1)*sp.diff(N, z).subs(z, 4*u - 1))
check('W2 = -2(840u^4-560u^3-42u^2+71u-8)',
      sp.expand(W2 + 2*(840*u**4 - 560*u**3 - 42*u**2 + 71*u - 8)) == 0)
check('W2 mod C = 294u^2 - 152u + 16',
      sp.expand(sp.rem(W2, C, u) - (294*u**2 - 152*u + 16)) == 0)
check('u*V + 4*kap*pi3(4u-1)*W2 = 0 mod C',
      sp.rem(sp.expand(u*V + 4*kap*p3(2*u)*W2), C, u) == 0)

# Part 6: numerics at the roots of C
for rt in sp.Poly(C, u).nroots(n=30):
    rt = sp.re(rt)
    ratio = (U3.subs({t: 2*rt, u: rt})/U3.subs({t: rt, u: rt})).evalf(15)
    print('u = %s   U3(2u)/U3(u) = %s   (needed: -4)' % (sp.N(rt, 12), ratio), flush=True)
    check('ratio differs from -4 at u = %s' % sp.N(rt, 8), abs(ratio + 4) > 1e-3)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

*What it does not check.* Lemma 34.1 and the argument of 3.3 are hand proofs. They use (O1), the node forms and Theorem 5B, and no script tests them. No 12-stage tableau exists to test them on. The known 13-stage sets have no twin.


---

<!-- session 35, 2026-12-10 14:57, 14 min -->

## 1. STATE

**Headline.** Nothing was run. **Generic (S) of leaf L-α is empty in both sub-branches, (S1) and (S0)**, by a short hand proof. It replaces session 34's plan for (S0), which rested on a wrong statement (34.4(a), see section 2). Script AK re-checks the algebra exactly.

The proof has two parts (τ = 2u; K_3 is the reproducing kernel of the cubics for the weight t(1−t)):

- **Stage-12 lemma.** Since v = c_v(t − 1)p_μ (Theorem 6A), the row Λ/(c − 1) exists. It gives K_3(1, τ) ≠ 0, that is C(u) ≠ 0, and b_12 = −21·D(2u)/(20(1 − 2u)C(u)).
- **Kernel identity.** K_3(0, τ)·(tD)′(τ) + D(0)·K_3(τ, τ) = −5·K_3(1, τ)·D(τ). Polynomial rows 3, 6, 7 with (T6) make the left side vanish in (S1) and in (S0) alike. So C(u)·D(2u) = 0.

Together they give D(2u) = 0 and then b_12 = 0, which is impossible.

**Established this session** (configuration (α): M = 0, b_2 = 0 only, c_4 = c_5 = 2u, D(1), branch (S), 12 stages; notation of sessions 5–8 and 34).

- **Session 34 [CHECKED]**: Lemma 34.1, Corollary 34.2, the gcd argument of 3.3, Proposition 34.3, Theorem 34A (all eight steps recomputed).
- **[ERROR] Proposition 34.4(a)** and its conclusion "in (S0) u is not confined by the first seven stages". Under (T6) the system (Z0), (T6) is nonsingular exactly when C(u)D(2u) ≠ 0, and its unique solution is then the inadmissible S = 2u, Π = 0. So (Z0) with (T6) is a condition on u alone.
- **Lemma 35.1 (kernel identities) [PROOF; Script AK]**:
  - (K0) τK_3(0, τ) = 630D(τ) − 3150D(1 − τ), so K_3(0, τ) = −60(42τ³ − 70τ² + 35τ − 5);
  - (K1) K_3(1, τ) = 60(42τ³ − 56τ² + 21τ − 2) = 120·C(u);
  - (KR) ∫_0^1 K_3(t, τ)·t(t − τ)dt = −126·D(τ);
  - (KZ) K_3(0, τ)(tD)′(τ) + D(0)K_3(τ, τ) = −5K_3(1, τ)D(τ) = −600·C(u)·D(2u).

  (KZ) is the reason for the factorisation T(u) = −126·u·C(u)·D(2u) that Script I found. The hand identity and the machine result agree.
- **Lemma 35.2 (stage 12) [PROOF, given 5B, Lemma 6.1 and v(1) = 0]**. Under (G1), if v(1) = 0, then:
  - ∫U_3 t^k dt = τ^k/(τ − 1) + U_3(1)·b_12 for k = 1, …, 5;
  - U_3(1) ≠ 0, so C(u) ≠ 0;
  - b_12·(1 − τ)·K_3(1, τ) = −126·D(τ), so D(2u) ≠ 0.
- **Theorem 35A [PROOF, given 5B, 6A (re-derived in session 34), 7B, 8C]**. Under (G1)–(G3), branch (S) is empty. The proof never uses whether Δ_{2,1} vanishes. It needs only (G1), κ_3 = −E·U_3 and v = c_v(t − 1)p_μ, so it also covers the part of (X2) where κ_3 is a constant multiple of U_3.
- **Second proof of Theorem 34A.** For (S1) the new route uses neither Lemma 34.1 nor Appendix 4's T. Session 34's route through (V) remains valid.
- **Tools for the exceptional cases [PROOF]**, under (G1) alone:
  - (Zκ) κ_3(0)·(tD)′(τ) + D(0)·κ_3(τ) = 0;
  - v·κ_3 = −δ·p_μ·(t − 1)·U_3;
  - a common root of v and U_3 is a simple node, by session 34's 3.3.
- **Observation [PROOF of the arithmetic]**. In (X2), sub-case κ_3 = −e(t − 1)U_3, condition (Zκ) reads 5K_3(1, τ)D(τ) + D(0)τK_3(τ, τ) = 0. It holds at u = 1/4 (both sides equal 3/32 after scaling). So the point u = 1/4, c_4 = c_5 = 1/2 passes this test and is a candidate for session 36.
- **L-P1 lead sharpened [SKETCH]**. With U = −f·Q (session 34's 3.6) and f = c_f(t − r):
  - r = 1 is empty, by the argument of Lemma 35.2 transferred to (P1);
  - otherwise r is an explicit rational function of τ, and K_3(r(τ), τ) = 0 is a single univariate equation for u.

  Script AK prints this polynomial and its real roots, for information.

**What this session changed.**
- D2: generic (S0) went from open to empty. Open in L-α: (X1) node coincidences, (X2) u ∈ {1/4, (1 ± √(3/7))/4}, (X3) U(c_i) = 0 at a simple stage, and branch (C).
- Session 34's "(S0) is a one-parameter family in u" is withdrawn.
- The equation (Y0) of 34.4(c) is no longer needed under (G1)–(G3).

**Where 12 stages is used.** Only through (α) and Theorem 5B (Λ representable, a_{12,2} = 0). Khashin's 13-stage family has no twin, so nothing here applies to it.

**Resting on what.**
- Theorem 35A: 5B, Lemma 6.1 (U = τ(1 − t)K_3(t, τ), re-derived here), 6A (re-derived in session 34 and re-read here), 7B and 8C (algebra machine-checked by Scripts H and I; re-derived in session 28), and b_12 ≠ 0.
- No script tests the argument itself.

**Agenda.**
- D2: in progress. Generic (S) empty. Open: (X1)–(X3), (C).
- E: unchanged (L-P1, L-α3Z, L-W4, L-L2, L-K, L-M1m3), with a sharper lead for L-P1.
- F: unchanged.
- G: stands as sessions 32 and 33 wrote it; rewrite due before the run ends.

**Plan** (about 18 sessions left).
- 36: (X2), (X3) under (G1), then (X1).
- 37: branch (C).
- 38–39: L-P1.
- 40–43: L-W4, level 5.
- 44: L-α3Z.
- 45–47: L-L2, L-K, L-M1m3, L-F.
- 48–49: G.
- Rest: buffer.

**Where session 36 should start.**
1. (X2) with (G1), (G2). There deg U_3 = 2, U_3 divides κ_3, κ_3 = −E_1(t)U_3 and v·E_1 = δp_μ(t − 1). Three sub-cases:
   - E_1 constant: empty by Theorem 35A.
   - (a) E_1 = e(t − 1), v = (δ/e)p_μ. Test (Zκ) at the three values of u; u = 1/4 passes. Then use Lemma 34.1 if Δ_{2,1} = 0, and row 8.
   - (b) E_1 ∝ p_μ, v = c(t − 1). Lemma 35.2 applies and gives b_12, and (Zκ) fixes the root of p_μ.
2. (X3): a simple stage with U(c_i) = 0 has v(c_i) = 0 or Δ_{2,i} = 0. Split by which holds, and use the common-root statement above.
3. (X1): start from Proposition 33B (no triple node; a double node is not a Radau root).

```json
{"session": 35, "item": "D2",
 "verdict": "Leaf L-alpha: generic (S) is empty in both sub-branches (S1) and (S0) (hand proof; Script AK re-checks the algebra). Stage-12 lemma: since v = c_v (t-1) p_mu, the row Lambda/(c-1) gives K_3(1,2u) != 0, i.e. C(u) != 0, and b_12 = -21 D(2u)/(20 (1-2u) C(u)). Kernel identity K_3(0,tau)(tD)'(tau) + D(0)K_3(tau,tau) = -5 K_3(1,tau) D(tau) = -600 C(u) D(2u) (tau = 2u), proved by hand; it explains Script I's T(u). Polynomial rows 3,6,7 with (T6) make the left side vanish in (S1) and (S0) alike, so D(2u) = 0 and b_12 = 0, impossible. Error found in session 34's Proposition 34.4(a): the system (Z0),(T6) does not give c_6+c_7, c_6c_7 as functions of u, it is a condition on u alone. Session 34's Lemma 34.1 and Theorem 34A re-derived, no error. Left in L-alpha: (X1)-(X3) and branch (C); in (X2) the point u = 1/4 passes the first test. L-P1 lead sharpened to one univariate equation (sketch). Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: leaf L-alpha; branch (T) empty; generic (S) empty, both (S1) and (S0) (hand proofs, Scripts AJ and AK pending); open: (X1)-(X3), branch (C)", "E": "in progress: open leaves L-P1, L-alpha3Z, L-W4, L-L2, L-K, L-M1m3 (and L-alpha under D2); L-P1 lead: U = -fQ, sub-case r = 1 empty (sketch), else one univariate equation", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten at the end of this run"},
 "next": "D2: exceptional cases (X2), (X3) under (G1), starting with (X2)(a) at u = 1/4; then (X1), then branch (C)", "all_settled": false}
```

## 2. Check of the previous session

**[CHECKED] Lemma 34.1.**
- Node forms (N1)–(N3): Δ_2 vanishes at stages 2 and 12 and kills c^k for k ≤ 6. σ = Δ_2∘q and μ = b∘q live on stages 3..11 and kill c^k for k ≤ 3 and k ≤ 5.
- With p = p_1t: (I) and (II) hold, and (II) − (q_5 + w)(I) = Δ_4(q_4 − w)(q_4 − q_5).
- (III) follows from (O2) because deg(p_μQt^k) ≤ 6.
- Hence q_5 = 0 and Δ_{2,5} = 0. Row 5 is Simpson's rule: a_51, a_53, a_54 = u/3, 4u/3, u/3.

**[CHECKED] Theorem 34A.** I recomputed:
- π_4 − 2π_3 = (z − 1)N(z) and N(4u − 1) = 8C(u);
- N(2u − 1) = 4(42u³ − 56u² + 21u − 2) and N′(4u − 1) = 14(72u² − 32u + 3);
- the difference 2(840u⁴ − 560u³ − 42u² + 71u − 8) ≡ 2(−147u² + 76u − 8) modulo C;
- the irreducibility of C modulo 7.

No error.

**[CHECKED] 3.3 of session 34** (gcd(v, U_3) = 1 under (G2)). The argument is correct, and it also covers the root r = 1. There no simple node equals r by (G1), and Λ′ vanishes at stage 12 as well.

**A consequence session 34 missed.** Theorem 6A gives v(1) = 0. The gcd statement then gives U_3(1) ≠ 0. Proposition 34.3 says U_3(1) = 0 ⟺ C(u) = 0. So C(u) ≠ 0 in generic (S). Session 34 proved all three statements, but did not put them together. Section 3 does.

**[ERROR] Proposition 34.4(a).** It claims that (Z0), (T6) is a linear system that gives S = c_6 + c_7 and Π = c_6c_7 as rational functions of u.
- (T6) is equivalent to D(0)(τ − c_6)(τ − c_7) = Π·(tD)′(τ). I checked the expansion: (tD)′(τ) − D(0) = (5τ/126)·2(63τ³ − 112τ² + 63τ − 12).
- Substituted into (Z0), this gives Π·[U_3(0)(tD)′(τ) + D(0)U_3(τ)] = 0.
- The determinant of the 2 × 2 system is a nonzero multiple of that bracket, hence of τ·C(u)·D(2u) by (KZ).
- When the determinant is nonzero, the unique solution is S = 2u, Π = 0, which is inadmissible.

So the system confines u and leaves one of S, Π free. The sentence "u is not confined by them" is wrong.

**34.4(b), (c).** I re-derived that (O2) is automatic in (S0): b∘q² = ℓ_1·c∘σ, and σ kills degree ≤ 3. I did not re-derive the residue formula for R_0. It is not needed under (G1)–(G3) any more.

## 3. Work

### 3.1 Setting and quoted facts

Configuration (α), D(1), branch (S), 12 stages; τ = 2u.

- **Twin functional** (Theorem 5B). On stages 2..12, Λ = q_5e_4 − q_4e_5 = δ·U(c)∘b + v(c)∘Δ_2 with deg v ≤ 2.
- **The quartic U [CHECKED]**. Applying Λ to c^k (k = 1..4) and reading stage 12 gives ∫U t^k = τ^k and U(1) = 0. Hence U = τ(1 − t)K_3(t, τ) and U_3 = U/(t − 1) = −τK_3(t, τ), as in Lemma 6.1.
- **(G1)**: the node values 0, u, τ, c_6, …, c_11, 1 are distinct. (G2): U(c_i) ≠ 0 on the simple stages. (G3): deg U_3 = 3.
- **Theorem 6A**, re-derived in session 34 under (G1)–(G3): κ_3 = −E·U_3 with E ≠ 0, and v = c_v(t − 1)p_μ with c_v = δ/E.
- **Node forms.** On a simple stage, σ_i = Δ_{2,i}q_i = κ_3(c_i)/Π_8′(c_i) and Δ_{2,i} = p(c_i)/(c_iΠ_8′(c_i)). So

  (Q) q_i·p(c_i) = c_i·κ_3(c_i) for i ∈ I,

  with no division, in (S1) and (S0) alike.

### 3.2 Kernel identities

**Lemma 35.1 [PROOF].** With D the Radau quartic (D(0) = 5/126, D(1) = 1/126, ∫_0^1 D = 1/630):

**(K0)** τK_3(0, τ) = 630D(τ) − 3150D(1 − τ).

*Proof.*
- The right side vanishes at τ = 0, so R(τ) = [630D(τ) − 3150D(1 − τ)]/τ is a cubic.
- For a cubic g, ∫(1 − τ)D(1 − τ)g = 0, by reflection of "tD(t) is orthogonal to cubics".
- (1 − τ)g(τ) = g(0) + τ·(cubic), so 630∫(1 − τ)D(τ)g = 630·g(0)·∫D = g(0).
- So ∫τ(1 − τ)R·g = g(0) for all cubics g, which characterises K_3(0, ·).
- Expanding with D(1 − τ) = τ⁴ − (16/9)τ³ + τ² − (4/21)τ + 1/126 gives K_3(0, τ) = −60(42τ³ − 70τ² + 35τ − 5). ∎

**(K1)** K_3(1, τ) = K_3(0, 1 − τ) = 60(42τ³ − 56τ² + 21τ − 2) = 120·C(u).

**(KR)** ∫_0^1 K_3(t, τ)·t(t − τ) dt = −126·D(τ).

*Proof.*
- Put G(τ) = ∫ t·K_3(t, τ)dt, a cubic in τ.
- For a cubic g, ∫τ(1 − τ)G(τ)g(τ)dτ = ∫ t·g(t)dt, by the reproducing property in τ.
- So τ·[(1 − τ)G(τ) − 1] is orthogonal to all cubics. The bracket is a quartic, so it equals k·D(τ). At τ = 1 it is −1, so k = −126.
- t(t − τ) = −t(1 − t) + (1 − τ)t, so the integral equals −1 + (1 − τ)G(τ). ∎

**(KZ)** K_3(0, τ)·(tD)′(τ) + D(0)·K_3(τ, τ) = −5·K_3(1, τ)·D(τ).

*Proof.* Use the Christoffel–Darboux form of session 34, K_3 = (15/4)·[π_4(z)π_3(s) − π_3(z)π_4(s)]/(z − s) with z = 2t − 1 and s = 2τ − 1. The constant 15/4 follows from K_3(0, 0) = 300.
- K_3(τ, τ) = (15/4)(147s⁶ − 91s⁴ + 21s² + 3) = 60(5 + 70ν + 350ν² + 588ν³), with ν = τ(τ − 1).
- After multiplying by 126/60, the claim reads
  −(42τ³ − 70τ² + 35τ − 5)(630τ⁴ − 1120τ³ + 630τ² − 120τ + 5) + 5(5 + 70ν + 350ν² + 588ν³) = −5(42τ³ − 56τ² + 21τ − 2)(126τ⁴ − 280τ³ + 210τ² − 60τ + 5).
- I expanded both sides. All eight coefficients agree: −26460, 94080, −135730, 102060, −42700, 9800, −1125, 50. ∎

**Checks.**
- K_3(1/2, 1/2) = 11.25 from the formula, and 6 + 21/4 from the orthonormal polynomials.
- (K0) reproduces Appendix 4's exact identity 25(∫U − 1) − U(0) = −630D(2u).
- (KZ) reproduces the factor C(u)·D(2u) of Script I's T(u).

### 3.3 The stage-12 lemma

**Lemma 35.2 [PROOF].** Assume (G1) and v = (t − 1)v_1 with deg v_1 ≤ 1. Then:

- (a) ∫U_3 t^k dt = τ^k/(τ − 1) + U_3(1)·b_12 for k = 1, …, 5;
- (b) U_3(1) ≠ 0, that is C(u) ≠ 0;
- (c) b_12·(1 − τ)·K_3(1, τ) = −126·D(τ). In particular D(2u) ≠ 0, and b_12 = −21D(2u)/(20(1 − 2u)C(u)).

*Proof.* On stages 2..12 put Λ* = δ·U_3(c)∘b + v_1(c)∘Δ_2.

- For i ≤ 11 with c_i ≠ 1, Λ*_i = Λ_i/(c_i − 1).
- By (G1) this covers stages 3..11. So Λ* vanishes on the simple stages, and Λ*_4 + Λ*_5 = δ/(τ − 1).
- Λ*_2 = 0, because b_2 = 0 and Δ_{2,2} = 0.
- Λ*_12 = δ·U_3(1)·b_12, because Δ_{2,12} = 0.

(a) Pair Λ* with c^k for 1 ≤ k ≤ 5. Stage 1 contributes nothing.
- The b-part is a quadrature of degree 3 + k ≤ 8, so it equals δ∫U_3t^k.
- The Δ_2-part is Δ_2 applied to a polynomial of degree 1 + k ≤ 6, so it is 0.
- Stage by stage, the pairing is δτ^k/(τ − 1) + δU_3(1)b_12. Divide by δ ≠ 0.

(b) Suppose U_3(1) = 0, and write U_3 = (t − 1)U_2.
- Every t(t − τ)g(t) with g a cubic is a combination Σa_kt^k (k = 1..5) with Σa_kτ^k = 0.
- So (a) gives ∫U_3·t(t − τ)g = 0 for all cubics g.
- Take g = (t − τ)U_2: ∫t(t − 1)(t − τ)²U_2² = 0, so U_2 = 0 and U = 0.
- This contradicts ∫U·t = τ ≠ 0.

(c) From (a), k = 2 minus τ·(k = 1): ∫U_3·t(t − τ) = U_3(1)b_12(1 − τ). Insert U_3 = −τK_3(·, τ) and (KR). Then b_12 ≠ 0, τ ≠ 1 and (b) give D(τ) ≠ 0. ∎

**Remark.** The interpolatory weights of Theorem 6A give (c) again, by a pure quadrature route. Σ_i b_iU_3(c_i)c_i(c_i − τ) over all stages reduces to the stage-12 term, because Σ_I (p·p_μ)(c_i)/Π_7′(c_i) = 0. The two routes agree.

### 3.4 Generic (S) is empty

**Theorem 35A [PROOF].** In (α) with D(1), branch (S), under (G1)–(G3): no 12-stage method of order 9 exists. More generally, the same holds under (G1) whenever κ_3 = −E·U_3 with E ≠ 0 and v = c_v(t − 1)p_μ.

*Proof.*
1. By Corollary 7B, rows 6 and 7 are polynomial rows: Y_i = P(c_i) for i = 3, 6, 7, with P = −t²(t − 2u)/(2u). The node hypotheses are part of (G1).
2. Multiply (Q) by x. The polynomial F(t) = 2u·x·κ_3(t) + t(t − 2u)p(t) has degree ≤ 3 and vanishes at the distinct points u, c_6, c_7. So F = λ(t − u)(t − c_6)(t − c_7), where λ may be 0.
3. At t = 0 and t = 2u: 2ux·κ_3(0) = −λuΠ and 2ux·κ_3(τ) = λu(τ − c_6)(τ − c_7). Eliminating λ gives

   (Z0) κ_3(0)(τ − c_6)(τ − c_7) + κ_3(τ)·Π = 0.

   This uses neither p(0) = 0 nor p(0) ≠ 0.
4. (T6) (Theorem 8C) reads D(0)(τ − c_6)(τ − c_7) = Π·(tD)′(τ). Since Π ≠ 0,

   (Zκ) κ_3(0)·(tD)′(τ) + D(0)·κ_3(τ) = 0.
5. With κ_3 = −E·U_3 = Eτ·K_3(·, τ) and (KZ): K_3(1, τ)·D(τ) = 0.
6. Lemma 35.2(b) gives K_3(1, τ) ≠ 0, so D(τ) = 0. Lemma 35.2(c) then gives b_12 = 0, which contradicts b_12 ≠ 0. ∎

**Remarks.**
- Steps 1–4 hold under (G1) alone. They are the tool for (X2) and (X3).
- In (S1), step 5 is Script I's T(u) = 0. So Theorem 34A has a second proof, without Lemma 34.1.
- Pure algebra confirms that step 6 cannot be evaded. C does not divide 126D(2u): the remainder is −(28/3)u² + 4u − 1/3.

### 3.5 The exceptional cases: what survives, and one candidate

Under (G1) in branch (S), with no use of (G2), (G3):
- v·κ_3 = −δ·p_μ·(t − 1)·U_3 (session 34's 3.3, first paragraph);
- (Zκ);
- Lemma 35.2 whenever v(1) = 0, and κ_3(1) = 0 whenever v(1) ≠ 0;
- a common root of v and U_3 is a simple node.

**(X2) with (G2).** U_3 divides κ_3, and deg U_3 = 2, so κ_3 = −E_1(t)·U_3 and v·E_1 = δ·p_μ·(t − 1).
- E_1 constant: empty, by Theorem 35A.
- (a) E_1 = e(t − 1), v = (δ/e)p_μ. With (KZ), (Zκ) becomes

  X_a(τ) := 5K_3(1, τ)D(τ) + D(0)·τ·K_3(τ, τ) = 0.

  **[PROOF of the arithmetic]** At τ = 1/2: K_3(1, 1/2) = −15, D(1/2) = 3/1008, K_3(1/2, 1/2) = 45/4. So X_a = −225/1008 + 225/1008 = 0. The value u = 1/4 passes. Script AK tests the other two values.
- (b) E_1 ∝ p_μ, v = c(t − 1). Lemma 35.2 applies, and (Zκ) fixes the root of p_μ.

### 3.6 Lead for L-P1, sharpened

**[SKETCH]**, given Theorem 28B and session 34's 3.6. In (P1), U = −f·Q, with Q the cubic that carries q on the six simple stages, and f = c_f(t − r).

- Steps 2–4 of Theorem 35A transfer to (P1), with Y = −(2/a)Q on rows 3, 6, 7. They give Q(0)(tD)′(τ) + D(0)Q(τ) = 0, where Q ∝ (t − 1)K_3(t, τ)/(t − r).
- **r = 1 is empty**, assuming 2u ≠ 1.
  - The row Λ* = b∘(U_3(c) + c_f q) vanishes on the simple stages.
  - Stages 2 and 11 cancel in every pairing with c^k, because b_11 = −b_2 and they share the node a.
  - Stage 12 gives b_12U_3(1), and μ = b∘q kills degree ≤ 5.
  - So Lemma 35.2(a)–(c) hold. Step 5 gives C(u)D(2u) = 0, and then b_12 = 0.
- **r ≠ 1.** Then K_3(r, τ) = 0, and the condition above is linear in r:

  r = τ·[5K_3(1, τ)D(τ) + D(0)K_3(τ, τ)] / [5K_3(1, τ)D(τ) + D(0)·τ·K_3(τ, τ)].

  So u is a root of the univariate polynomial Z_P(τ) = numerator of K_3(r(τ), τ), of degree at most 27.

To verify in sessions 38–39: 28B's hypotheses, that the seven nodes of μ are distinct, and the case deg f = 0.

## 4. Computations to run

**Script AK.**

*Purpose.* Exact check of the following:
- Lemma 35.1 (K0, K1, KR, KZ);
- the equivalence of the two forms of (T6);
- the degenerate 2 × 2 system of session 34's 34.4(a);
- gcd(C(u), D(2u)) = 1;
- the consistency identities behind Lemma 35.2(a);
- the (X2)(a) test polynomial X_a.

For information it also prints the univariate polynomial Z_P of 3.6 and its real roots.

*Confirming outcome.* ALL PASS. The line "34.4(a) system" must print the solution S = T, Pi = 0.

*Refuting outcomes.*
- FAIL on (KZ): step 5 of Theorem 35A is wrong.
- FAIL on (KR): Lemma 35.2(c) is wrong. Parts (a), (b) and Theorem 34A would stand.
- FAIL on "X_a(1/2) = 0": the observation of 3.5 is wrong; no theorem is affected.

*Not checked.* The arguments of Lemma 35.2 and Theorem 35A, which rest on Theorems 5B, 6A, 7B and 8C.

*Expected time.* Under two minutes.

```python
import sympy as sp

t, T, u, S, Pi, c6, c7 = sp.symbols('t T u S Pi c6 c7')
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# Part 1: reproducing kernel of the cubics in L2([0,1], t(1-t)dt)
w = t*(1 - t)
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*w, (t, 0, 1)))
Gi = G.inv()
def K(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
for k in range(4):
    val = sp.integrate(sp.expand(w*K(t, T)*t**k), (t, 0, 1))
    check('reproducing property, k=%d' % k, sp.expand(val - T**k) == 0)

D = T**4 - R(20, 9)*T**3 + R(5, 3)*T**2 - R(10, 21)*T + R(5, 126)
D0 = R(5, 126)
tDp = sp.expand(sp.diff(T*D, T))
C = 168*u**3 - 112*u**2 + 21*u - 1
K0, K1, KTT = K(0, T), K(1, T), K(T, T)
nu = T*(T - 1)

# Part 2: Lemma 35.1
check('(K0) K3(0,T) = -60(42T^3-70T^2+35T-5)',
      sp.expand(K0 + 60*(42*T**3 - 70*T**2 + 35*T - 5)) == 0)
check('(K0) T*K3(0,T) = 630 D(T) - 3150 D(1-T)',
      sp.expand(T*K0 - 630*D + 3150*D.subs(T, 1 - T)) == 0)
check('(K1) K3(1,T) = 60(42T^3-56T^2+21T-2)',
      sp.expand(K1 - 60*(42*T**3 - 56*T**2 + 21*T - 2)) == 0)
check('(K1) K3(1,2u) = 120 C(u)', sp.expand(K1.subs(T, 2*u) - 120*C) == 0)
check('K3(T,T) = 60(5+70nu+350nu^2+588nu^3)',
      sp.expand(KTT - 60*(5 + 70*nu + 350*nu**2 + 588*nu**3)) == 0)
G3 = sp.integrate(sp.expand(t*K(t, T)), (t, 0, 1))
check('(KR) (1-T) int t K3 - 1 = -126 D(T)',
      sp.expand((1 - T)*G3 - 1 + 126*D) == 0)
I2 = sp.integrate(sp.expand(K(t, T)*t*(t - T)), (t, 0, 1))
check('(KR) int K3 t (t-T) = -126 D(T)', sp.expand(I2 + 126*D) == 0)
KZ = sp.expand(K0*tDp + D0*KTT + 5*K1*D)
check('(KZ) K3(0,T)(tD)\'(T) + D(0)K3(T,T) = -5 K3(1,T) D(T)', KZ == 0)
check('(KZ) in u: left side = -600 C(u) D(2u)',
      sp.expand((K0*tDp + D0*KTT).subs(T, 2*u) + 600*C*D.subs(T, 2*u)) == 0)

# Part 3: (T6) in its two forms
m = 63*T**3 - 112*T**2 + 63*T - 12
lhs = D0*(T - c6)*(T - c7) - c6*c7*tDp
rhs = D0*T*(T - c6 - c7 - 2*c6*c7*m)
check('(T6): D(0)(T-c6)(T-c7) - c6c7 (tD)\' = (5T/126)(T-c6-c7-2c6c7 m)',
      sp.expand(lhs - rhs) == 0)

# Part 4: the 2x2 system of session 34, Proposition 34.4(a)
U30, U3T = -T*K0, -T*KTT              # U_3 = -T*K3(., T), T = 2u
eqZ0 = U30*(T**2 - T*S + Pi) + U3T*Pi
eqT6 = T - S - 2*Pi*m
J = sp.Matrix([[sp.diff(eqZ0, S), sp.diff(eqZ0, Pi)],
               [sp.diff(eqT6, S), sp.diff(eqT6, Pi)]])
ratio = sp.cancel(J.det()/(T*K1*D))
print('det of the (S,Pi) system / (T*K3(1,T)*D(T)) =', ratio, flush=True)
check('34.4(a): determinant = const * T * K3(1,T) * D(T)',
      ratio.is_number and ratio != 0)
sol = sp.solve([eqZ0, eqT6], [S, Pi], dict=True)
print('34.4(a) system, generic solution:', sol, flush=True)
check('34.4(a) system: unique generic solution is S = T, Pi = 0',
      len(sol) == 1 and sp.simplify(sol[0][S] - T) == 0
      and sp.simplify(sol[0][Pi]) == 0)

# Part 5: coprimality, and the identities behind Lemma 35.2(a)
g = sp.gcd(sp.Poly(C, u), sp.Poly(sp.expand(126*D.subs(T, 2*u)), u))
check('gcd(C(u), D(2u)) = 1', g.degree() == 0)
check('C irreducible over Q', sp.Poly(C, u, domain='QQ').is_irreducible)
U3 = sp.expand(-T*K(t, T))
for k in range(1, 5):
    val = sp.integrate(sp.expand(U3*(t**(k + 1) - t**k)), (t, 0, 1))
    check('int U3 (t^%d - t^%d) = T^%d' % (k + 1, k, k),
          sp.expand(val - T**k) == 0)
b12 = sp.cancel(-126*D/((1 - T)*K1))
print('b_12 as a function of T = 2u:', sp.factor(b12), flush=True)
check('b_12 = -21 D(2u)/(20 (1-2u) C(u))',
      sp.cancel(b12.subs(T, 2*u) + 21*D.subs(T, 2*u)/(20*(1 - 2*u)*C)) == 0)

# Part 6: (X2), sub-case (a)
Xa = sp.expand(5*K1*D + D0*T*KTT)
print('X_a(T) =', sp.factor(Xa), flush=True)
check('X_a(1/2) = 0  (u = 1/4 passes)', Xa.subs(T, R(1, 2)) == 0)
g2 = sp.gcd(sp.Poly(Xa, T), sp.Poly(7*T**2 - 7*T + 1, T))
print('gcd(X_a, 7T^2-7T+1) has degree', g2.degree(),
      ' (0: the other two (X2) values fail in sub-case (a))', flush=True)

# Part 7 (information only): the univariate polynomial of the L-P1 lead
num_r = sp.expand(T*(5*K1*D + D0*KTT))
den_r = sp.expand(5*K1*D + D0*T*KTT)
check('r - 1 = 5 (T-1) K3(1,T) D(T) / den',
      sp.expand(num_r - den_r - 5*(T - 1)*K1*D) == 0)
ZP = sp.expand(sum(Gi[i, j]*num_r**i*den_r**(3 - i)*T**j
                   for i in range(4) for j in range(4)))
ZPp = sp.Poly(ZP, T)
print('Z_P: degree', ZPp.degree(), flush=True)
try:
    cont, facs = sp.factor_list(ZP, T)
    for f, mult in facs:
        fp = sp.Poly(f, T)
        rts = [sp.N(r, 15) for r in fp.real_roots()]
        print('  factor of degree %d, multiplicity %d, real roots T = 2u: %s'
              % (fp.degree(), mult, rts), flush=True)
        for r0 in rts:
            dv = den_r.subs(T, r0)
            if abs(dv) > 1e-12:
                print('     T = %s  u = %s  r = %s'
                      % (r0, r0/2, sp.N(num_r.subs(T, r0)/dv, 12)), flush=True)
except Exception as e:
    print('  factorisation of Z_P skipped:', e, flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

*Optional check for whoever has the run folder.* Script G's second try (session 6) stored numerical roots of the b-side system in (S1). On each of them b_12 should equal −21·D(2u)/(20(1 − 2u)C(u)), by Lemma 35.2(c). I do not know the output format, so I give no script for this.


---

<!-- session 36, 2026-12-10 15:11, 14 min -->

## 1. STATE

**Headline.** Nothing was run. **Branch (S) of leaf L-α is empty under (G1) alone** (Theorem 36A, hand proof). The exceptional cases (X2) and (X3) are both gone, and the genericity hypotheses (G2), (G3) are no longer needed anywhere. In L-α only (X1) (a further node coincidence among weighted stages) and branch (C) remain.

The new tool is a **support lock** for the quadrature rule b:

- On the simple stages the weights are b_i = G(c_i)/Π_8′(c_i), with one rational function G = −vp/(δtU) = p·p_μ/(tκ_3).
- By residues, Σ b_iφ(c_i) collapses to a rule supported on 0, 1, τ = 2u and roots of U_3 at which κ_3 vanishes.
- A rule exact to degree 8 with nodes 0 and 1 needs four more nodes. So κ_3 must vanish at every root of U_3.
- Hence κ_3 = −E·U_3 and v = c_v(t − 1)p_μ, which is the form Theorem 35A already excludes.

**Established this session** (configuration (α): M = 0, b_2 = 0 only, c_4 = c_5 = 2u, D(1), branch (S), 12 stages; notation of sessions 5–8, 34, 35).

- **Session 35 [CHECKED]**: Lemma 35.2 (a)–(c), Theorem 35A steps 1–6, and (KZ) at τ = 1/2 (both sides 225/1008). No error.
- **Remark on session 35's observation [PROOF of the arithmetic]**: X_a(τ) vanishes at all three (X2) values, not only at u = 1/4. At the roots of 7τ² − 7τ + 1 one has K_3(1, τ) = 60τ, K_3(τ, τ) = 180/7, D(τ) = −1/294. So (Zκ) was no test in sub-case (a). Prediction for Script AK: its line "gcd(X_a, 7T^2-7T+1)" prints degree 2. This is now moot.
- **Lemma 36.1 (rational weights) [PROOF, given 5B and the node forms of Lemma 6.2]**. Under (G1): G has no pole at the eight nodes u, τ, c_6, …, c_11, and b_i = G(c_i)/Π_8′(c_i) on every simple stage except those with U(c_i) = κ_3(c_i) = 0.
- **Lemma 36.2 (support lock) [PROOF]**. Under (G1), for every polynomial φ with deg φ ≤ 10 + deg U_3 − deg(vp), ∫_0^1 φ = R(φ), where R is supported on {0, 1} ∪ T. Here T consists of τ and of roots ρ ∉ {0, 1} of U_3 with κ_3(ρ) = 0. R uses φ′(0) or φ′(1) only if G has a double pole there.
- **Theorem 36A [PROOF, given 5B, 6.2, 6.3, 7B, 8C, Lemma 35.1 (KZ), Lemma 35.2, Theorem 35A]**. In (α) with D(1), branch (S), under (G1): no 12-stage method of order 9. All of deg U_3 ∈ {2, 3}, U_3(0) = 0, U_3(1) = 0, and simple stages on roots of U are covered.
- **Corollary 36.3 [PROOF]**. Lemma 6.4 and Theorem 6A are recovered without (G2), (G3). Sessions 34 and 35's (S1)/(S0) split is not needed.
- **Proposition 36B [PROOF, given 33B "the two stages of a double node have different Δ_2/b"]**, first step of (X1). In branch (S), if two weighted stages among 3, 6, …, 11 share a node y, then U_3(y) = 0 and v(y) = 0. So there are at most two such double nodes, each on a root of K_3(·, 2u).
- **L-P1 [SKETCH]**. The lock transfers: there μ = b∘q has a constant numerator on seven nodes, and b_i = −p_μ f(c_i)/(U(c_i)Π_7′(c_i)). A root of f that is a root of V = K_3(·, 2u) must be a simple node. This constrains session 35's "r ≠ 1" lead.

**What this session changed.**
- D2: (X2), (X3) went from open to empty. Open in L-α: (X1) and branch (C).
- Session 35's plan items 1 and 2 are settled; its (X2) sub-cases (a), (b) and the "candidate u = 1/4" are superseded.
- The proof of generic (S) is now: 5B → node forms → lock (36.1, 36.2) → 35A. Session 34's Lemma 34.1 is not used. It remains a valid second route in (S1).

**Where 12 stages is used.** Only through (α) and Theorem 5B (Λ representable by b and Δ_2). Khashin's 13-stage family has no twin, so nothing here applies to it.

**Resting on what.** Theorem 36A is a hand proof, and it is stronger than I expected. The next session should referee three points first:
- Lemma 36.1(a), no pole at a node;
- the degree range in Lemma 36.2;
- that Theorem 35A's proof really uses only (G1), κ_3 = −E·U_3 and v = c_v(t − 1)p_μ. I re-read it this session and found it so.

Script AL checks the auxiliary algebra only: root structure of K_3, the residue identity, the Lobatto facts.

**Agenda.**
- D2: in progress. Branch (T) empty (31A). Branch (S) empty under (G1) (34A, 35A, 36A). Open: (X1), (C).
- E: unchanged (L-P1, L-α3Z, L-W4, L-L2, L-K, L-M1m3); one new constraint for L-P1 (sketch).
- F: unchanged.
- G: stands as sessions 32 and 33 wrote it; rewrite due before the run ends.

**Plan** (about 17 sessions left).
- 37: referee 36A; (X1) of L-α.
- 38: branch (C).
- 39–40: L-P1.
- 41–44: L-W4, level 5.
- 45: L-α3Z.
- 46–47: L-L2, L-K, L-M1m3, L-F.
- 48–49: G.
- Rest: buffer.

**Where session 37 should start.**
1. Referee Theorem 36A (the three points above).
2. (X1), with Proposition 33B (no triple weighted node; a double node is not a Radau root). Four kinds of coincidence:
   - (d) two of the stages 3, 6, …, 11 at one node y. By 36B, y is a common root of U_3 and v. Redo Lemmas 36.1 and 36.2 with node sums at y: the lock then allows T ∋ y with free weight, so count again. Write a second functional e_i − (b_i/b_i′)e_i′ in Ann(D_4)-form if q_i/b-ratios allow, as Λ was.
   - (a) a stage at node 0. Then Δ_2 has node sums at 0, and the numerator p changes role.
   - (b) a stage i ≤ 11 at node 1. Then v(1)Δ_{2,i} = 0, and Lemma 35.2 gets an extra term.
   - (c) is the case y = u of (d).
3. Then branch (C) from Proposition 5D.

```json
{"session": 36, "item": "D2",
 "verdict": "Leaf L-alpha: branch (S) is empty under (G1) alone, i.e. whenever the weighted nodes 0, u, 2u, c_6..c_11, 1 are distinct (Theorem 36A, hand proof). Exceptional cases (X2) (deg U_3 = 2) and (X3) (a simple stage on a root of U) are empty, and hypotheses (G2), (G3) are no longer needed. Tool: support lock. On simple stages b_i = G(c_i)/Pi_8'(c_i) with G = -vp/(delta t U) = p p_mu/(t kappa_3); by residues the quadrature rule b collapses to a rule on {0, 1, 2u} and the roots of U_3 where kappa_3 vanishes; exactness to degree 8 (degree 7 in (X2)) forces kappa_3 to vanish at every root of U_3, so kappa_3 = -E U_3 and v = c_v (t-1) p_mu, the form Theorem 35A excludes. Session 35 re-derived, no error; its test X_a vanishes at all three (X2) values (moot now). First step for (X1): two weighted stages among 3, 6..11 sharing a node y force U_3(y) = v(y) = 0 (given 33B). Left in L-alpha: (X1) and branch (C). Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: leaf L-alpha; branch (T) empty; branch (S) empty under (G1) (hand proofs 34A, 35A, 36A; Scripts AJ, AK, AL pending); open: (X1) node coincidences, branch (C)", "E": "in progress: open leaves L-P1, L-alpha3Z, L-W4, L-L2, L-K, L-M1m3 (and L-alpha under D2); L-P1: lead of session 35 plus a lock constraint (sketch)", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten at the end of this run"},
 "next": "D2: referee Theorem 36A, then (X1) starting from Proposition 36B, then branch (C)", "all_settled": false}
```

## 2. Check of the previous session

**[CHECKED] Lemma 35.2.** Λ* = δU_3(c)∘b + v_1(c)∘Δ_2 on stages 2..12.
- Stage 2: b_2 = 0, and Δ_{2,2} = b·(cq) = 0 because cq ∈ D_4.
- Stage 12: Λ*_12 = δU_3(1)b_12.
- Pairing with c^k, 1 ≤ k ≤ 5: the b-part has degree 3 + k ≤ 8, the Δ_2-part 1 + k ≤ 6. So (a) holds.
- Consistency: (a) at k + 1 minus (a) at k gives ∫U t^k = τ^k.
- (b): the integrand t(t − 1)(t − τ)²U_2² has one sign. This step does not use (G3).
- (c): follows from (KR).

**[CHECKED] Theorem 35A.**
- Step 2: (Q) and Y_i = P(c_i) give 2ux·κ_3(c_i) + c_i(c_i − 2u)p(c_i) = 0 at i = 3, 6, 7.
- Steps 3–4: recomputed.
- Step 5: (KZ) spot-checked at τ = 1/2. K_3(0, ½) = −15, (tD)′(½) = 5/336, K_3(½, ½) = 45/4, K_3(1, ½) = −15, D(½) = 3/1008. Both sides equal 225/1008.
- The proof uses only (G1), κ_3 = −E·U_3 (E ≠ 0) and v = c_v(t − 1)p_μ, whatever deg U_3 is. Theorem 36A relies on exactly this.

**[CHECKED, extended] 3.5 of session 35.** X_a(½) = 0. At the other two (X2) values, τ² = τ − 1/7, so:
- K_3(1, τ) = 60τ;
- K_3(τ, τ) = 180/7 (ν = −1/7);
- D(τ) = −1/294.

Then X_a = τ(−300/294 + 900/882) = 0. All three values pass, so (Zκ) carries no information in sub-case (a). Session 35 did not claim otherwise; it left these two values to Script AK.

No error found in session 35.

## 3. Work

### 3.1 Setting and quoted facts

(α), D(1), branch (S), 12 stages, **(G1)**: the node values 0, u, τ = 2u, c_6, …, c_11, 1 are pairwise distinct. I = {3, 6, …, 11}; Π_8 = (t − u)(t − τ)∏_{i=6}^{11}(t − c_i).

- **(5B)** On stages 2..12: Λ = q_5e_4 − q_4e_5 = δ·U(c)∘b + v(c)∘Δ_2, with deg v ≤ 2, U = (t − 1)U_3 and U_3 = −τK_3(t, τ).
  - U(τ) ≠ 0.
  - For real τ, (t − τ)K_3(t, τ) ∝ π_4(z)π_3(s) − π_3(z)π_4(s) is quasi-orthogonal, so the roots of U_3 are real and simple.
  - deg U_3 = 3, unless π_3(2τ − 1) = 0 (case (X2)). Then deg U_3 = 2 and its roots are the two other roots of π_3(2t − 1), in (0, 1).
- **Node forms** (Lemma 6.2, re-derived). Stage 2 carries nothing (b_2 = Δ_{2,2} = q_2 = 0), and q_12 = 0 by 5B. For i ∈ I:
  - Δ_{2,i} = p(c_i)/(c_iΠ_8′(c_i)), deg p ≤ 1;
  - b_iq_i = p_μ(c_i)/Π_8′(c_i), deg p_μ ≤ 1;
  - Δ_{2,i}q_i = κ_3(c_i)/Π_8′(c_i), deg κ_3 ≤ 3.

  At τ the same expressions give the sums over stages 4 and 5. None of p, p_μ, κ_3 is zero.
- **(F1)** (Lemma 6.3, re-derived): v·κ_3 = −δ·p_μ·U as polynomials.

For i ∈ I, Λ_i = 0 and the node forms give

- (A) δ·c_iU(c_i)Π_8′(c_i)·b_i = −(vp)(c_i);
- (B′) c_iκ_3(c_i)Π_8′(c_i)·b_i = (p·p_μ)(c_i). This is b_iq_iΠ_8′ = p_μ times p(c_i), with q_ip(c_i) = c_iκ_3(c_i).

### 3.2 Rational weights

Put **G = −vp/(δtU) = p·p_μ/(tκ_3)**. The two forms agree by (F1). Write G = N/W in lowest terms; W divides t(t − 1)U_3.

**Lemma 36.1 [PROOF].** Under (G1):

- (a) G has no pole at any root of Π_8.
- (b) For i ∈ I, b_i = G(c_i)/Π_8′(c_i), unless U(c_i) = 0 = κ_3(c_i). Call these stages *undetermined*, the set J_u.
- (c) A pole ρ ∉ {0, 1} of G is a root of U_3 and of κ_3. A double pole at 0 forces U_3(0) = 0 = κ_3(0). A double pole at 1 forces U_3(1) = 0 and (t − 1)² | κ_3.

*Proof.*
(a) At a simple node c_i with U(c_i) ≠ 0 the first form is finite. If U(c_i) = 0, then c_i is a simple root of tU (U_3 is squarefree, c_i ∉ {0, 1}), and (vp)(c_i) = 0 by (A). At τ, U(τ) ≠ 0.

(b) If U(c_i) ≠ 0, use (A) and the first form. If κ_3(c_i) ≠ 0, use (B′) and the second form.

(c) Poles of the first form lie in {0, 1} ∪ roots(U_3), with order ≤ 1 off {0, 1}. Poles of the second form off 0 lie on roots of κ_3. At 0 the second form has order ≤ 1 + ord_0κ_3, and at 1 order ≤ ord_1κ_3. The first form has order 2 at 0 or 1 only if U_3 vanishes there. ∎

### 3.3 The support lock

**Fact L [PROOF].** Let R(φ) = Σ_{n∈S} (α_nφ(n) + β_nφ′(n)), with β_n = 0 for n ∉ {0, 1}. Let m_0, m_1 ∈ {1, 2} be 2 where β ≠ 0 and 1 otherwise, and let T = S∖{0, 1}. If R(φ) = ∫_0^1φ for all φ of degree ≤ d, then m_0 + m_1 + 2|T| > d.

*Proof.* Otherwise φ* = t^{m_0}(1 − t)^{m_1}∏_T(t − n)² has degree ≤ d and R(φ*) = 0, while φ* ≥ 0 on [0, 1] and is not zero. ∎

**Lemma 36.2 [PROOF].** Under (G1), put d = min(8, 10 + deg U_3 − deg(vp)). For deg φ ≤ d,

∫_0^1 φ = b_1φ(0) + b_12φ(1) + β_τφ(τ) + Σ_{j∈J_u} β_jφ(c_j) − Σ_{poles ω of G} Res_{t=ω}[Gφ/Π_8].

So Fact L applies with T = {τ} ∪ {poles of G off 0, 1} ∪ {c_j : j ∈ J_u}. Every element of T∖{τ} is a root ρ ∉ {0, 1} of U_3 with κ_3(ρ) = 0. Also m_0 = 2 (m_1 = 2) only if G has a double pole at 0 (at 1).

*Proof.*
- Quadrature: ∫φ = Σ_i b_iφ(c_i) for deg φ ≤ 8, with b_2 = 0.
- By 36.1(b), Σ_{i∈I} b_iφ(c_i) = Σ_{all eight nodes n} (Gφ)(n)/Π_8′(n) + corrections at τ and on J_u.
- The eight-node sum is the sum of the residues of Gφ/Π_8 at the roots of Π_8. These are simple poles, by 36.1(a).
- deg(Nφ) − deg(WΠ_8) = deg(vp) − 2 − deg U_3 + deg φ − 8 ≤ −2 exactly when deg φ ≤ 10 + deg U_3 − deg(vp). Then all residues sum to zero.
- A residue at a pole of order m involves φ, …, φ^{(m−1)} there.
- The description of T is 36.1(c) and the definition of J_u. ∎

**Calibration.** In the 6A-form (κ_3 = −E·U_3, deg U_3 = 3), T = {τ} ∪ roots(U_3) and the rule is the six-node interpolatory rule. Its nodal polynomial t(t − τ)(t − 1)U_3 is orthogonal to quadratics by Lemma 6.1, so the rule exists. The lock also gives gcd(p·p_μ, U_3) = 1 off the nodes, which is session 6's Lemma 6.4.

### 3.4 Branch (S) is empty under (G1)

**Theorem 36A [PROOF].** In (α) with D(1), branch (S), under (G1), no 12-stage method of order 9 exists.

*Proof.* I show U_3 | κ_3 with constant quotient. Then (F1) gives v = (δ/E)(t − 1)p_μ, and Theorem 35A (second clause, checked in section 2) gives the contradiction.

Note that T∖{τ} ⊂ roots(U_3)∖{0, 1}, and τ is not a root of U_3.

**Case I: deg U_3 = 3.** Since deg(vp) ≤ 3, d = 8.

- *G has at most simple poles at 0 and 1.* Fact L needs 2 + 2|T| > 8, so |T| ≥ 4. Hence U_3 has three roots off {0, 1}, all in T, and κ_3 vanishes at all three. With deg κ_3 ≤ 3 and κ_3 ≠ 0: κ_3 = −E·U_3.
- *Double pole at 0* (so U_3(0) = 0, and then U_3(1) ≠ 0). Fact L needs 3 + 2|T| > 8, so |T| ≥ 3 and both other roots of U_3 are in T. By 36.1(c), κ_3(0) = 0. Again κ_3 = −E·U_3.
  - The two cubics K_3(0, τ) and K_3(1, τ) have no common root: their difference is 60(−14τ² + 14τ − 3), and its roots are not roots of 42τ³ − 56τ² + 21τ − 2. Script AL checks the resultant.
- *Double pole at 1* (so U_3(1) = 0). Again both other roots of U_3 lie in T and are roots of κ_3. By 36.1(c), (t − 1)² | κ_3. Then deg κ_3 ≥ 4, which is impossible.

**Case II: deg U_3 = 2 (this is (X2)).** The roots of U_3 lie in (0, 1), so all poles are simple, and |T| ≤ 3.

- If deg(vp) ≤ 2, then d = 8 and Fact L needs 2 + 2|T| > 8, which is impossible.
- So deg v = 2, deg p = 1, and d = 7. Fact L needs 2 + 2|T| > 7, so |T| = 3 and κ_3 vanishes at both roots of U_3.
- Hence κ_3 = −E_1(t)U_3 with deg E_1 ≤ 1. (F1) gives v·E_1 = δ·p_μ·(t − 1). Since deg v = 2, E_1 is a nonzero constant.

In every surviving sub-case κ_3 = −E·U_3 with E ≠ 0 constant, and v = (δ/E)(t − 1)p_μ. Theorem 35A: rows 3, 6, 7 and (T6) give (Zκ); (KZ) gives K_3(1, τ)D(τ) = 0; Lemma 35.2 gives K_3(1, τ) ≠ 0 and then b_12 = 0. Contradiction. ∎

**Remarks.**
- (X3) is covered. A simple stage with U(c_j) = 0 is either undetermined (κ_3(c_j) = 0) or makes |T| too small. Nothing in the proof asks which.
- In (X2) the five points 0, 1 and the roots of π_3(2t − 1) are the five-point Gauss–Lobatto nodes, because π_3 ∝ P_4′. Their rule has degree 7, not 8, which is the content of Case II.
- **Corollary 36.3 [PROOF].** Under (G1) alone: κ_3 = −E·U_3, v = c_v(t − 1)p_μ, C(u) ≠ 0, D(2u) ≠ 0. These are Theorem 6A's conclusions and Lemma 35.2's, before the final contradiction.

### 3.5 First step for (X1)

**Proposition 36B [PROOF, given Proposition 33B: the two stages of a double weighted node have different Δ_2/b].** In branch (S), let i ≠ i′ in {3, 6, …, 11} share a node y. Then U_3(y) = 0 and v(y) = 0.

*Proof.* Λ_i = Λ_i′ = 0 reads δU(y)b_k + v(y)Δ_{2,k} = 0 for k = i, i′.
- If U(y) ≠ 0, then v(y) ≠ 0 and Δ_{2,k}/b_k = −δU(y)/v(y) for both, against 33B.
- So U(y) = 0, and y ≠ 1 gives U_3(y) = 0.
- If v(y) ≠ 0, both Δ_{2,k} vanish, again equal ratios. So v(y) = 0. ∎

Consequences:
- At most two such double nodes, since deg v ≤ 2.
- Each is a root of K_3(·, 2u).
- By session 34's 3.3 (re-read in session 35), a common root of v and U_3 is always a node, so this is consistent.

The hypothesis of 33B used here is that the node group carries no D_4-vector. That holds, because q is nonzero on at least two node values off any such group (stages 3, 4, 6).

### 3.6 Note for L-P1

**[SKETCH]**, given 28B. In (P1), μ = b∘q lives on stages 3..10, on seven distinct nodes, and kills degree ≤ 5. So b_iq_i = m/Π_7′(c_i) with a constant m. With U(c_i) + f(c_i)q_i = 0: b_i = −m·f(c_i)/(U(c_i)Π_7′(c_i)) where U(c_i) ≠ 0.

The lock applies. Stages 2 and 11 cancel in the quadrature (b_11 = −b_2, same node). So T = {2u} ∪ {roots ρ of V = K_3(·, 2u) with f(ρ) ≠ 0, or undetermined nodes}, and |T| ≥ 4 is needed. Hence **a root of f that is a root of V must be a simple node c_j with U(c_j) = 0.**

Session 35's lead for r ≠ 1 has K_3(r, 2u) = 0, so there r = c_j for a simple stage j, with q_j free. To verify in sessions 39–40: the degree range (deg f ≤ 1 gives d = 8), and whether U = −f·Q survives when r is a node.

## 4. Computations to run

**Script AL.**

*Purpose.* Exact check of the auxiliary facts behind Lemmas 36.1, 36.2 and Theorem 36A:
1. the Christoffel–Darboux form of K_3, and that its leading coefficient in t is a constant times π_3(2τ − 1);
2. K_3(·, τ) is squarefree for every real τ (the discriminant has no real root), and K_3(τ, τ) > 0;
3. K_3(0, τ) and K_3(1, τ) have no common root;
4. Lemma 6.1's orthogonality, which is why the six-node rule exists;
5. in (X2), the roots of U_3 are the other two roots of π_3(2t − 1), and the five-point Lobatto rule is exact to degree 7 but not 8;
6. X_a is divisible by (2T − 1)(7T² − 7T + 1) (section 2);
7. the residue identity used in Lemma 36.2, with its exact degree range, on random rational data.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.*
- FAIL in part 2: Lemma 36.1(a) needs a separate argument at a double root.
- FAIL in part 3: one more sub-case in Case I, both U_3(0) = 0 and U_3(1) = 0.
- FAIL in part 5: Case II's description of the roots is wrong. The lock itself needs only that they avoid 0 and 1.
- FAIL in part 7: the degree range of Lemma 36.2 is wrong.

*Not checked.* The argument of Theorem 36A, Theorem 5B, the node forms, Theorem 35A.

*Expected time.* Under one minute.

```python
import random
from fractions import Fraction
import sympy as sp

t, T = sp.symbols('t T')
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# reproducing kernel of the cubics in L2([0,1], t(1-t)dt)
w = t*(1 - t)
Gm = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*w, (t, 0, 1)))
Gi = Gm.inv()
def K(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
KtT = K(t, T)
z, s = 2*t - 1, 2*T - 1
pi3 = lambda y: y*(7*y**2 - 3)
pi4 = lambda y: 21*y**4 - 14*y**2 + 1

# Part 1
check('Christoffel-Darboux: (8/15)(t-T) K3 = pi4(z)pi3(s) - pi3(z)pi4(s)',
      sp.expand(R(8, 15)*(t - T)*KtT - (pi4(z)*pi3(s) - pi3(z)*pi4(s))) == 0)
lc = sp.Poly(KtT, t).coeff_monomial(t**3)
ratio = sp.cancel(lc/sp.expand(pi3(s)))
print('lc_t K3 / pi3(2T-1) =', ratio, flush=True)
check('leading coefficient of K3 in t = const * pi3(2T-1)',
      ratio.is_number and ratio != 0)

# Part 2
disc = sp.Poly(sp.discriminant(KtT, t), T)
print('disc_t K3(t,T): degree', disc.degree(), flush=True)
check('disc_t K3(t,T) has no real root (K3(.,T) squarefree for real T)',
      disc.count_roots() == 0)
check('disc_t K3(t,T) > 0 at T = 0', disc.eval(0) > 0)
KTT = sp.Poly(K(T, T), T)
check('K3(T,T) has no real root', KTT.count_roots() == 0)

# Part 3
K0, K1 = K(0, T), K(1, T)
res = sp.resultant(K0, K1, T)
print('resultant(K3(0,T), K3(1,T)) =', res, flush=True)
check('K3(0,T) and K3(1,T) have no common root', res != 0)

# Part 4: Lemma 6.1 (the six-node rule exists)
U3 = sp.expand(-T*KtT)
for k in range(3):
    val = sp.integrate(sp.expand(t*(t - T)*(t - 1)*U3*t**k), (t, 0, 1))
    check('int t(t-T)(t-1) U3 t^%d = 0' % k, sp.expand(val) == 0)

# Part 5: case (X2)
check('T = 1/2: K3(t,1/2) is a multiple of 7z^2 - 3',
      sp.rem(KtT.subs(T, R(1, 2)), sp.expand(7*z**2 - 3), t) == 0
      and sp.degree(KtT.subs(T, R(1, 2)), t) == 2)
for sgn in (1, -1):
    s0 = sgn*sp.sqrt(21)/7
    T0 = (1 + s0)/2
    Kx = sp.expand(KtT.subs(T, T0))
    c3 = sp.simplify(sp.Poly(Kx, t).coeff_monomial(t**3))
    v1 = sp.simplify(Kx.subs(t, R(1, 2)))
    v2 = sp.simplify(sp.expand(Kx.subs(t, (1 - s0)/2)))
    check('s = %+d*sqrt(3/7): deg_t K3 = 2 and roots t = 1/2, (1-s)/2' % sgn,
          c3 == 0 and v1 == 0 and v2 == 0)
for k in range(4):
    val = sp.integrate(sp.expand(t*(1 - t)*pi3(z)*t**k), (t, 0, 1))
    if k < 3:
        check('int t(1-t) pi3(2t-1) t^%d = 0' % k, val == 0)
    else:
        check('int t(1-t) pi3(2t-1) t^3 != 0 (no five-node rule of degree 8)',
              val != 0)
lob = lambda k: 2*R(49, 90)*R(3, 7)**(k//2) + 2*R(1, 10) + (R(32, 45) if k == 0 else 0)
for k in (0, 2, 4, 6):
    check('Lobatto(5) exact on z^%d' % k, lob(k) == R(2, k + 1))
check('Lobatto(5) not exact on z^8', lob(8) != R(2, 9))

# Part 6: X_a of session 35
D = T**4 - R(20, 9)*T**3 + R(5, 3)*T**2 - R(10, 21)*T + R(5, 126)
Xa = sp.expand(5*K1*D + R(5, 126)*T*K(T, T))
check('X_a divisible by (2T-1)(7T^2-7T+1)',
      sp.rem(Xa, sp.expand((2*T - 1)*(7*T**2 - 7*T + 1)), T) == 0)
print('X_a =', sp.factor(Xa), flush=True)

# Part 7: residue identity behind Lemma 36.2
def residue_test(m, seed):
    rnd = random.Random(seed)
    pts = set()
    while len(pts) < 8 + m:
        pts.add(Fraction(rnd.randint(-40, 40), rnd.randint(1, 9)))
    pts = sorted(pts)
    def dprod(r):
        out = Fraction(1)
        for q in pts:
            if q != r:
                out *= (r - q)
        return out
    res = []
    for deg in (m + 6, m + 7):
        co = [Fraction(rnd.randint(-9, 9)) for _ in range(deg)] + [Fraction(rnd.randint(1, 9))]
        f = lambda x: sum(c*x**k for k, c in enumerate(co))
        S = sum(f(r)/dprod(r) for r in pts)
        res.append((S, co[-1]))
    return res
allgood = True
for m in (4, 5):
    for seed in range(1, 6):
        (S0, _), (S1, lead) = residue_test(m, 100*m + seed)
        allgood = allgood and S0 == 0 and S1 == lead
check('sum of f/Pi*\' over 8+m points: 0 for deg f = m+6, lc(f) for deg f = m+7 (m = 4, 5)',
      allgood)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 37, 2026-12-10 15:22, 11 min -->

## 1. STATE

**Headline.** Nothing was run. Theorem 36A passes the referee read, with one misprint in a degree formula that has no consequence and one hypothesis that must now be made explicit. Leaf L-α is not closed, but three pieces of it are now empty (hand proofs):

- **All of L-α is empty whenever the nodes 0, u, 2u, c_6, …, c_11 are pairwise distinct** (ν = 9 below). This covers (G1) and the coincidence "(b) alone" (one stage j ≤ 11 at node 1), in branch (S) and in branch (C).
- **Spread case with one double node inside stages 8..11 is empty** (Theorem 37B). It needs no lock: three polynomial rows force κ ∝ t(t − 2u), against (F1).
- **ν ≤ 7 forces every node sum of Δ_2 to vanish** (Lemma 37.1). So the remainder of (X1) merges with branch (C) into one "zero-node-sum" sub-leaf (Z).

Notation as in sessions 5–8 and 34–36. New: N_Δ = set of node values of stages 1, 3, …, 11, with ν = |N_Δ| and Π_Δ its nodal polynomial. N_μ = node values of stages 3..11, with ν_μ = |N_μ| and Π_μ. ε = 1 if no stage i ≥ 3 has node 0, else ε = 0, so ν_μ = ν − ε. "Simple" means alone at its node among stages 1, 3, …, 11.

**Established this session** (configuration (α): M = 0, b_2 = 0 only, c_4 = c_5 = τ = 2u, D(1), 12 stages).

- **Session 36 [CHECKED], one misprint [ERROR, minor].** The degree range of Lemma 36.2 is deg φ ≤ 8 + deg U_3 − deg(vp), not 10 + deg U_3 − deg(vp). Both cases of Theorem 36A use the correct values (d = 8, and d = 7 in (X2)), so the theorem stands. The fact "K_3(0, τ), K_3(1, τ) have no common root" is not needed.
- **Caveat on Theorem 5B [made explicit].** The form Λ = δU(c)∘b + v(c)∘Δ_2 needs c^kΔ_2 (k ≤ 2) to span 𝒩, that is, Δ_2 on at least three node values. By Lemma 28.1, Λ = δU(c)∘b + n with n ∈ 𝒩 always holds. Under (G1) the caveat is harmless. In (X1) it matters. Proposition 36B needs the same hypothesis.
- **Lemma 37.1 (node-sum forms without (G1)) [PROOF].**
  - The node sums of Δ_2, μ, σ are p/Π_Δ′, p_μ/Π_μ′, κ/Π_μ′, with deg p ≤ ν − 8, deg p_μ ≤ ν_μ − 7, deg κ ≤ ν_μ − 5.
  - In branch (S): ℓ·p = t^ε·p_μ.
  - If Δ_2 meets at least three node values: (F1) v·κ = −δ·p_μ·U.
  - ν ≤ 7 gives p = 0.
- **Lemma 37.2 (top) [PROOF].** The last stage m with c_m ≠ 1 has Δ_{2,m} = b_m(1 − c_m)²/2 ≠ 0. This re-proves the first sentence of Proposition 5D.
- **Corollary 37.3 [PROOF].** If ν = 9, then p ≠ 0, Δ_2 meets at least eight node values, and branch (C) is impossible.
- **Theorem 37A [PROOF, given 5B, 7B, 8C, (KZ), (KR)].** Coincidence (b) alone, branch (S): empty. The lock still gives κ_3 = −E·U_3 and K_3(1, τ) ≠ 0. The stage at node 1 contributes nothing to the stage-12 identity. Session 35's chain then gives D(τ) = 0 and b_12 = 0.
- **Theorem 37B [PROOF, given 5B, 7B, 33B "no triple weighted node"].** ν = 8, p ≠ 0, no stage i ≥ 3 at node 0, the double node formed by two stages of {8, …, 11}: empty. A further stage at node 1 is allowed.
- **Proposition 37C [PROOF].** In branch (S) with p = 0 (forced when ν ≤ 7):
  - Δ_2 = Σ λ_y(e_i − e_i′) over double nodes of stages 1, 3, …, 11;
  - q = 0 on every simple stage;
  - stage 3 has a partner at node u, stage 6 lies in a double node, and so does the last stage with node ≠ 1.

**What this session changed.** L-α now has two sub-leaves, both with ν ≤ 8:
- **(X1-spread)**: ν = 8 and p = p_0 ≠ 0, with exactly one coincidence among stages 1, 3, …, 11 besides the twin. Open: (a) a stage k ≥ 3 at node 0; (d′) a double node that involves stage 3, 6 or 7.
- **(Z)**: all node sums of Δ_2 vanish. This holds branch (C) and every ν ≤ 7.

**Where 12 stages is used.** Through (α), Theorem 13A (dim 𝒩 = 3) and Theorem 5B, as before.

**Resting on what.** Hand proofs. Inputs I cannot see in full and rebuilt only in part: 5B (rebuilt from Lemma 28.1), 7B and 8C (quoted), (KZ) (spot-checked at τ = 1/2 by session 36), (KR) (spot-checked here at τ = 1/2 for k = 1, 2), 33B. Script AM checks (KZ), (KR), the corrected degree range and the small identities.

**Agenda.**
- D2: in progress. L-α is empty for ν = 9, and for ν = 8 spread with the pair in {8..11}. Open: (X1-spread)(a), (d′), and (Z).
- E, F: unchanged.
- G: stands as written in sessions 32 and 33; rewrite due in sessions 49–50.

**Plan** (about 16 sessions left).
- 38: (X1-spread) (a) and (d′).
- 39: (Z), including branch (C).
- 40–41: L-P1.
- 42–45: L-W4, level 5.
- 46: L-α3Z.
- 47–48: L-L2, L-K, L-M1m3, L-F.
- 49–50: G.
- Rest: buffer.

If (Z) or (d′) needs more than one session each, I stop D2 after session 39 and record the reduced systems in G.

**Where session 38 should start.**
1. **(a), spread.** Stage k at node 0, ε = 0, ν_μ = 8. Data from Lemma 37.1: p = p_0, p_μ = ℓp_0, q_i = κ(c_i)/p_0 on simple stages with κ a cubic, and vκ = −δp_0ℓ(t − 1)U_3.
   - For k ≥ 8, rows 3, 6, 7 give xκ/p_0 = P + e(t − u)(t − c_6)(t − c_7). With (T6) this gives D(0)κ(τ) + (tD)′(τ)κ(0) = 0.
   - The lock (unchanged: every root of U_3 off {0, 1} must lie in T) says a root of U_3 that is a root of v is a simple node.
   - Split by the roots of v. The form v ∝ (t − 1)ℓ gives κ ∝ U_3 and dies by 35A's chain [SKETCH]. The forms with v(ρ) = 0 at a simple node ρ are the real work.
   - Then k ∈ {6, 7}.
2. **(d′), spread.** Pairs (7, k), (6, k), (3, k) with k ≥ 8, then (6, 7), (3, 6), (3, 7). Here ℓ = ℓ_1t, p_μ is constant, κ is quadratic, v = c(t − y)(t − r) and κ = κ_0(t − r_3)(t − r_4), with {r, r_3, r_4} = {1} ∪ (roots of U_3 other than y). Two simple polynomial rows give xκ/p_0 + t(t − 2u)/(2u) = e(t − n_1)(t − n_2). For (7, k) I count four equations (K_3(c_7, τ) = 0, (T6), κ(r_3) = κ(r_4) = 0) in u, c_6, c_7, e, so finitely many candidates are expected. Write that elimination as a script.
3. **(Z)** in session 39. Start from 37C and Lemma 28.1 (Λ = δU∘b + n). The model is Theorem 29A, the concentrated half of L-P1.

```json
{"session": 37, "item": "D2",
 "verdict": "Leaf L-alpha: Theorem 36A refereed, stands (one misprint: the lock's degree range is 8 + deg U_3 - deg(vp); 5B's form of Lambda needs Delta_2 on >= 3 node values, automatic under (G1)). New: node-sum forms without (G1) (deg p <= nu-8, deg p_mu <= nu_mu-7, deg kappa <= nu_mu-5, l p = t^eps p_mu, v kappa = -delta p_mu U), nu = number of node values of stages 1,3..11. L-alpha is empty whenever 0, u, 2u, c_6..c_11 are pairwise distinct (nu = 9): branch (C) by the top lemma, branch (S) by 36A and, with a stage at node 1, by Theorem 37A (lock still gives kappa_3 = -E U_3 and K_3(1,2u) != 0; the node-1 stage drops out of the stage-12 identity). Theorem 37B: spread Delta_2 with one double node inside stages 8..11 is empty (three polynomial rows force kappa ~ t(t-2u), against v kappa ~ (t-1)U_3). nu <= 7 forces all node sums of Delta_2 to vanish; with branch (C) this is one sub-leaf (Z). Left in L-alpha: spread nu = 8 with a stage at node 0 or a double node involving stage 3, 6 or 7; and (Z). Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: leaf L-alpha empty for nu = 9 (hand proofs 34A-37A; Scripts AJ, AK, AL, AM pending) and for spread nu = 8 with the pair in stages 8..11 (37B); open: spread nu = 8 cases (a), (d'), and zero-node-sum sub-leaf (Z) containing branch (C)", "E": "in progress: open leaves L-P1, L-alpha3Z, L-W4, L-L2, L-K, L-M1m3 (and L-alpha under D2)", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten in sessions 49-50"},
 "next": "D2: (X1-spread) cases (a) and (d') from Lemma 37.1 and the lock, then (Z) in session 39", "all_settled": false}
```

## 2. Check of the previous session

**Point 1, Lemma 36.1(a) [CHECKED].** At a simple node c_i with U(c_i) = 0, relation (A) gives (vp)(c_i) = 0. The root c_i of tU is simple because c_i ∉ {0, 1} and U_3 is squarefree (Script AL part 2). At τ, U(τ) = −τ(τ − 1)K_3(τ, τ) ≠ 0. So G is finite at every root of Π_8.

**Point 2, the degree range [ERROR, minor].** The proof of Lemma 36.2 writes

deg(Nφ) − deg(WΠ_8) = deg(vp) − 2 − deg U_3 + deg φ − 8 ≤ −2 "exactly when deg φ ≤ 10 + deg U_3 − deg(vp)".

The inequality is equivalent to **deg φ ≤ 8 + deg U_3 − deg(vp)**, so d = min(8, 8 + deg U_3 − deg(vp)).

- Case I (deg U_3 = 3, deg(vp) ≤ 3) has d = 8, as used.
- Case II (deg U_3 = 2) has d = 8 for deg(vp) ≤ 2 and d = 7 for deg(vp) = 3, as used. With the misprinted formula d would be 8 there, and the text's "d = 7" would not follow.

The theorem is unaffected. The calibration agrees: in the 6A-form deg G = −2, and the six-node rule has degree exactly 8.

**Fact L and Case I [CHECKED].** φ* needs T real. It is, since U_3 has real roots for real τ. In the sub-case "double pole at 0", if also U_3(1) = 0 then |T| ≤ 2 and 2 + 2 + 4 = 8 is not > 8. So the no-common-root fact is unnecessary.

**Point 3, what Theorem 35A uses [CHECKED, rebuilt].**
- Rows 3, 6, 7 are polynomial, and q_ip(c_i) = c_iκ_3(c_i). So F = −2uxE·U_3 + t(t − 2u)p vanishes at u, c_6, c_7.
- F ≠ 0, because U_3(τ) ≠ 0. So F = k(t − u)(t − c_6)(t − c_7).
- Evaluating at 0 and at τ: U_3(τ)c_6c_7 = −U_3(0)(τ − c_6)(τ − c_7).
- With (T6): D(0)U_3(τ) + (tD)′(τ)U_3(0) = 0. This is (Zκ).
- With (KZ): K_3(1, τ)D(τ) = 0.
- Stage-12 identity: with v = (t − 1)v_1 and Λ* = δU_3(c)∘b + v_1(c)∘Δ_2, pairing with c^k (1 ≤ k ≤ 5) gives U_3(1)b_12 = ∫U_3t^k − τ^k/(τ − 1).
- **(KR)**: the right side equals 126τD(τ)/(1 − τ). I checked this at τ = 1/2, where U_3 = (15/8)(7z² − 3). For k = 1: −5/8 + 1 = 3/8. For k = 2: −1/8 + 1/2 = 3/8. And 126·D(1/2) = 3/8.

Only (G1), κ_3 = −E·U_3 and v = c_v(t − 1)p_μ enter. Confirmed.

**Hypothesis to make explicit.** Theorem 5B's form of Λ needs Δ_2 on at least three node values (section 3.1). Under (G1) in branch (S), p ≠ 0 with deg p ≤ 1, so Δ_2 has nonzero sums on at least eight nodes. Theorem 36A is safe. Proposition 36B should carry the hypothesis.

## 3. Work

### 3.1 Node-sum forms without (G1)

**Facts used.**
- D_4 = span(e_2, q, cq).
- 𝒩 is 3-dimensional (13A).
- On stages 2..12, Ann(D_4) = {b∘W(c) + n : deg W ≤ 4, n ∈ 𝒩}, a direct sum (Lemma 28.1; the proof is step (ii) of Theorem S with n in place of the Δ-rows).
- N_5 is 2-dimensional (8A) and contains Δ_2, cΔ_2, μ.
- **Branch (S)** means Δ_2 meets at least two node values. Then N_5 = span(Δ_2, cΔ_2), so μ = ℓ(c)∘Δ_2 on all stages with ℓ ≠ 0 of degree ≤ 1. Hence q_12 = 0 and ℓ(0)Δ_{2,1} = 0.
- **(S3)**: if Δ_2 meets at least three node values, then 𝒩 = span(c^kΔ_2, k ≤ 2) and Λ = δU(c)∘b + v(c)∘Δ_2 on stages 2..12, with U = (t − 1)U_3 and U_3 = −τK_3(t, τ).
- Supports: Δ_2 lives on stages 1, 3, …, 11; μ and σ = Δ_2∘q live on stages 3..11.

**Lemma 37.1 [PROOF].** Write Δ(n), μ(n), σ(n) for the node sums.

- (a) Δ(n) = p(n)/Π_Δ′(n) with deg p ≤ ν − 8. μ(n) = p_μ(n)/Π_μ′(n) with deg p_μ ≤ ν_μ − 7. σ(n) = κ(n)/Π_μ′(n) with deg κ ≤ ν_μ − 5. In particular **ν ≤ 7 gives p = 0**, and ν = 8 gives p constant.
- (b) In branch (S): ℓ·p = t^ε·p_μ.
- (c) Under (S3): v·κ = −δ·p_μ·U.

*Proof.*
(a) A row on n distinct nodes that kills 1, …, c^a has node sums (numerator of degree ≤ n − a − 2)/Π′. Use a = 6, 5, 3: Δ_2 kills E_6, μ kills c^k for k ≤ 5, σ kills c^k for k ≤ 3.

(b) Node sums of μ = ℓ(c)Δ_2, with μ_1 = 0 = ℓ(0)Δ_{2,1}, give ℓ(n)Δ(n) = μ(n) on N_Δ, where μ(0) := 0 if ε = 1. Since Π_Δ = t^εΠ_μ, the polynomial ℓp − t^εp_μ vanishes on N_Δ. Its degree is ≤ ν − 7 < ν.

(c) Stage-wise, v(c)σ + δU(c)μ = Λ∘q = q_4q_5(e_4 − e_5), which has zero node sums. So vκ + δp_μU vanishes on N_μ. Its degree is ≤ ν_μ − 3. ∎

**Lemma 37.2 (top) [PROOF].** By (T) of session 13, Δ_{2,i} = Σ_{l>i} b_l(c_l − 1)a_li + b_i(1 − c_i)²/2. If m is the last stage with c_m ≠ 1, the sum is empty of nonzero terms, so Δ_{2,m} = b_m(1 − c_m)²/2 ≠ 0. ∎

**Corollary 37.3 [PROOF].** Let ν = 9: the values 0, u, τ, c_6, …, c_11 are pairwise distinct, and one of them may be 1. Then:
- p ≠ 0;
- Δ_2 has nonzero node sums on at least eight nodes, so (S3) holds;
- branch (C) does not occur.

*Proof.* If p = 0, the only double node of stages 1, 3, …, 11 is the twin, so Δ_2 = λ(e_4 − e_5). By Lemma 37.2 stage 5 is then the last stage with node ≠ 1, so c_6 = … = c_11 = 1, against distinctness. So p ≠ 0 with deg p ≤ 1. ∎

Consequence: **under (G1), L-α is empty outright** (Theorem 36A and this corollary).

### 3.2 Coincidence (b) alone

**Setting (b).** ν = 9 and c_j = 1 for one j ∈ I = {3, 6, …, 11}. Then τ ≠ 1 by distinctness. The polynomials Π_8, p, p_μ, κ_3 and relations (A), (B′), (F1), t·p_μ = ℓ·p are exactly as under (G1), with 1 now a root of Π_8. G = −vp/(δtU) = p·p_μ/(tκ_3).

**Lemma 37.4 (lock with a stage at node 1) [PROOF].** In setting (b): κ_3 = −E·U_3 with E ≠ 0 constant, v = (δ/E)(t − 1)p_μ, and U_3(1) ≠ 0.

*Proof.*
- (A) at stage j gives (vp)(1) = 0, since U(1) = 0. So in the first form G has a pole at 1 of order ≤ [U_3(1) = 0], and Gφ/Π_8 has a pole of order ≤ 1 + [U_3(1) = 0].
- Lemma 36.1(a), (b) hold at the other nodes as before. At j, (B′) gives b_j = G(1)/Π_8′(1) if κ_3(1) ≠ 0.
- The residue argument of Lemma 36.2 is unchanged. So ∫φ = R(φ) for deg φ ≤ d = min(8, 8 + deg U_3 − deg(vp)), with R on {0, 1} ∪ T and T ⊂ {τ} ∪ {roots ρ ∉ {0, 1} of U_3 with κ_3(ρ) = 0}.
- **Claim:** m_1 = 2 forces (t − 1)² | κ_3. Indeed m_1 = 2 means G has a pole at 1. The second form then gives κ_3(1) = 0, so σ_j = Δ_{2,j}q_j = 0. Then p(1) = 0 or q_j = 0, and q_j = 0 gives p_μ(1) = 0. So (p·p_μ)(1) = 0, and a pole of p·p_μ/(tκ_3) at 1 needs ord_1κ_3 ≥ 2.

Case deg U_3 = 3, d = 8. Fact L needs m_0 + m_1 + 2|T| ≥ 9.
- m_0 = m_1 = 1: |T| = 4, so κ_3 vanishes at three roots of U_3 off {0, 1}, and κ_3 = −E·U_3.
- m_0 = 2 (then U_3(0) = 0 = κ_3(0)), m_1 = 1: both other roots lie in T and off {0, 1}. Again κ_3 = −E·U_3.
- m_1 = 2, m_0 = 1: both roots of U_3 other than 1 lie in T, so deg κ_3 ≥ 2 + 2. Impossible.
- m_1 = 2, m_0 = 2: |T| ≤ 2 and 4 + 4 = 8. Impossible.

In the surviving sub-cases, U_3(1) = 0 would leave at most two roots off {0, 1}; with m_1 = 1 Fact L fails. So U_3(1) ≠ 0.

Case deg U_3 = 2. The roots lie in (0, 1), m_0 = m_1 = 1, and Case II of Theorem 36A applies verbatim.

Finally (F1) gives v = (δ/E)(t − 1)p_μ. ∎

**Theorem 37A [PROOF, given 5B, 7B, 8C, (KZ), (KR)].** In (α) with D(1), branch (S), setting (b): no 12-stage method of order 9.

*Proof.*
1. Rows 3, 6, 7 are polynomial rows, since the hypotheses of 7B and 8C are distinctness statements. Step 3 of section 2 gives (Zκ), and (KZ) gives K_3(1, τ)D(τ) = 0. By Lemma 37.4, K_3(1, τ) ≠ 0. So D(τ) = 0.
2. Put Λ* = δU_3(c)∘b + (δ/E)p_μ(c)∘Δ_2 on stages 2..12, so (c − 1)Λ* = Λ.
   - Off node 1, Λ* vanishes except at stages 4 and 5, where it is q_5/(τ − 1) and −q_4/(τ − 1).
   - At stage 12, Λ* = δU_3(1)b_12.
   - At stage j, Λ*_j = δ[U_3(1)b_j + p_μ(1)p(1)/(E·Π_8′(1))]. By (B′), b_j = −(p·p_μ)(1)/(E·U_3(1)Π_8′(1)). So **Λ*_j = 0**.
3. Pair Λ* with c. Then δ∫tU_3 = δτ/(τ − 1) + δU_3(1)b_12. By (KR), U_3(1)b_12 = 126τD(τ)/(1 − τ) = 0. So b_12 = 0, a contradiction. ∎

**Corollary 37.5 [PROOF].** L-α is empty when ν = 9 (Corollary 37.3, Theorems 36A and 37A).

### 3.3 A double node inside stages 8..11

**Theorem 37B [PROOF, given 5B in the form (S3), 7B, and 33B "no three weighted stages share a node"].** Let ν = 8 with p ≠ 0. Suppose no stage i ≥ 3 has node 0, and the one double node {i, i′} besides the twin has i, i′ ∈ {8, …, 11}. A further stage at node 1 is allowed. Then no 12-stage method of order 9 exists.

*Proof.*
- p = p_0 is a nonzero constant, so Δ_2 has nonzero sums on all eight nodes and (S3) holds.
- Π_Δ = tΠ_μ and ε = 1. So ℓp_0 = t·p_μ, with p_μ a constant, nonzero because ℓ ≠ 0.
- On a simple stage i ≥ 3: Δ_{2,i} = p_0/(c_iΠ_μ′(c_i)) and σ_i = κ(c_i)/Π_μ′(c_i). So q_i = c_iκ(c_i)/p_0, with deg κ ≤ 2.
- Stages 3, 6, 7 are simple, with distinct nonzero nodes, and c_6, c_7 ≠ 2u. By 7B, x·q_i = P(c_i) = −c_i²(c_i − 2u)/(2u).
- So the quadratic xκ/p_0 + t(t − 2u)/(2u) vanishes at u, c_6, c_7. It is zero: **κ = −(p_0/(2ux))·t(t − 2u)**.
- (F1): v·κ = −δp_μ(t − 1)U_3, and the right side is not zero. At t = τ the left side vanishes. So (τ − 1)U_3(τ) = 0.
- U_3(τ) = −τK_3(τ, τ) ≠ 0. So τ = 1, and stages 4, 5, 12 share node 1, against 33B. ∎

**Remark.** The proof does not use the lock, the degree of U_3, or 36B.

**Why the other single coincidences resist [SKETCH].**
- In (a), κ is a cubic. Three polynomial rows leave one constant e, and v is not pinned by (F1) alone.
- In (d′), only two of the stages 3, 6, 7 are simple, and one constant survives.

In both, the lock and (F1) list finitely many shapes of v (STATE, items 1 and 2).

### 3.4 Zero node sums

**Proposition 37C [PROOF].** In branch (S), let p = 0. This is forced when ν ≤ 7. Then:

- (a) Δ_2 = Σ λ_y(e_i − e_i′) over double nodes {i, i′} of stages 1, 3, …, 11, with at least two λ_y ≠ 0.
- (b) q_i = 0 on every simple stage i ≥ 3.
- (c) Stage 3 has a partner k ≥ 6 with c_k = u, and ℓ(u)λ_u ≠ 0.
- (d) Stage 6 lies in a double node.
- (e) The last stage m with c_m ≠ 1 lies in a double node, with λ = ±b_m(1 − c_m)²/2.

*Proof.*
(a) Zero node sums, and at most two weighted stages per node (33B).

(b) On a simple stage Δ_{2,i} = 0, so b_iq_i = ℓ(c_i)Δ_{2,i} = 0.

(c) q_3 = u²/(2x) ≠ 0, and stages 4, 5 are not at node u.

(d) Three cases.
- c_6 = 0: paired with stage 1.
- c_6 = u: it is the partner of stage 3.
- Otherwise q_6 = P(c_6)/x ≠ 0 (Lemma 31.1; c_6 ≠ 2u by 33B), so (b) applies.

(e) Lemma 37.2 and (b). ∎

**Sub-leaf (Z).** All node sums of Δ_2 vanish. It consists of:
- branch (C), where one λ_y ≠ 0;
- branch (S) with p = 0.

If Δ_2 meets exactly two node values, Λ = δU(c)∘b + n with n ∈ 𝒩 = span(Δ_2, cΔ_2, n_3), and n_3 is not yet identified. If it meets three or more, (S3) holds: simple stages sit on roots of U_3, and by 36B so do the double nodes among stages 3, 6, …, 11. Then the weighted nodes lie in {0, 1, τ} ∪ roots(U_3), which is the six-node rule of Lemma 6.1.

(Z) is the L-α counterpart of the half (P2) of L-P1, which fell to one exact gcd computation.

## 4. Computations to run

**Script AM.**

*Purpose.* Exact check of the algebra behind section 2 and Theorems 37A, 37B:
1. (KR): ∫U_3t^k − τ^k/(τ − 1) = 126τD(τ)/(1 − τ) for k = 1..5;
2. (KZ), and K_3(1, τ) = 120·C(τ/2);
3. the step "F vanishes at u, c_6, c_7" plus (T6) gives (Zκ);
4. the corrected degree range 8 + deg U_3 − deg(vp), by residue sums over random rational points;
5. the cancellation Λ*_j = 0 of Theorem 37A;
6. the quadratic identity of Theorem 37B, and K_3(τ, τ) without a real root.

It also prints, with no claim attached, the factorisation and real roots of K_3(u, 2u), which is the condition "stage 3 on a root of U_3" needed in (Z) and in the pair (3, k).

*Confirming outcome.* ALL PASS.

*Refuting outcomes.*
- FAIL in part 1 or 2: Theorem 37A, and Theorem 35A, lose their last step.
- FAIL in part 4: the degree range is wrong again, and Case II of 36A must be redone.
- FAIL in part 3, 5 or 6: an algebra slip in the step named.

*Not checked.* The arguments themselves, Theorem 5B, 7B, 8C, 33B.

*Expected time.* Under one minute.

```python
import random
from fractions import Fraction
import sympy as sp

t, T = sp.symbols('t T')
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# reproducing kernel of the cubics in L2([0,1], t(1-t)dt)
w = t*(1 - t)
Gm = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*w, (t, 0, 1)))
Gi = Gm.inv()
def K(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
KtT = K(t, T)
U3 = sp.expand(-T*KtT)
def D(y):
    return y**4 - R(20, 9)*y**3 + R(5, 3)*y**2 - R(10, 21)*y + R(5, 126)
tDp = sp.diff(T*D(T), T)

# Part 1: (KR)
for k in range(1, 6):
    val = sp.integrate(sp.expand(U3*t**k), (t, 0, 1))
    diff = sp.cancel(sp.together(val - T**k/(T - 1) - 126*T*D(T)/(1 - T)))
    check('(KR) k=%d: int U3 t^k - T^k/(T-1) = 126 T D(T)/(1-T)' % k, diff == 0)

# Part 2: (KZ) and K3(1,T) = 120 C(T/2)
K0, K1, KTT = K(0, T), K(1, T), K(T, T)
check('(KZ): K3(0,T)(tD)\'(T) + D(0)K3(T,T) = -5 K3(1,T) D(T)',
      sp.expand(K0*tDp + R(5, 126)*KTT + 5*K1*D(T)) == 0)
u = sp.symbols('u')
C = 168*u**3 - 112*u**2 + 21*u - 1
check('K3(1,T) = 120 C(T/2)', sp.expand(K1 - 120*C.subs(u, T/2)) == 0)

# Part 3: F = k(t-u)(t-w6)(t-w7), F(0), F(2u) as multiples of U3, plus (T6)
k_, x, E, w6, w7 = sp.symbols('k x E w6 w7')
F = k_*(t - u)*(t - w6)*(t - w7)
U30 = sp.cancel(F.subs(t, 0)/(-2*u*x*E))
U3t = sp.cancel(F.subs(t, 2*u)/(-2*u*x*E))
tDp2 = tDp.subs(T, 2*u)
combo = R(5, 126)*U3t + tDp2*U30
T6res = R(5, 126)*(1 - 2*u/w6)*(1 - 2*u/w7) - tDp2
check('(Zkappa) residual = -(k w6 w7/(2xE)) * (T6) residual',
      sp.cancel(sp.together(combo + k_*w6*w7*T6res/(2*x*E))) == 0)
T6b = (2*u - w6 - w7) - 2*w6*w7*(63*(2*u)**3 - 112*(2*u)**2 + 63*(2*u) - 12)
check('the two forms of (T6) agree up to a nonzero factor',
      sp.cancel(sp.together(T6res*w6*w7 - R(5, 126)*2*u*T6b)) == 0)

# Part 4: corrected degree range of Lemma 36.2
def res_sum(wdeg, a, seed):
    rnd = random.Random(seed)
    pts = set()
    while len(pts) < wdeg:
        pts.add(Fraction(rnd.randint(-60, 60), rnd.randint(1, 11)))
    pts = sorted(pts)
    co = [Fraction(rnd.randint(-9, 9)) for _ in range(a)] + [Fraction(rnd.randint(1, 9))]
    tot = Fraction(0)
    for r in pts:
        d = Fraction(1)
        for q_ in pts:
            if q_ != r:
                d *= (r - q_)
        tot += sum(c*r**j for j, c in enumerate(co))/d
    return tot, co[-1]
good = True
for dU in (2, 3):
    for dv in (2, 3):
        wdeg = 8 + 2 + dU                # Pi_8 * t * (t-1) * U_3
        dphi = 8 + dU - dv               # claimed maximal degree of phi
        for seed in range(1, 4):
            s0, _ = res_sum(wdeg, dv + dphi, 1000*dU + 100*dv + seed)
            s1, lead = res_sum(wdeg, dv + dphi + 1, 1000*dU + 100*dv + seed)
            good = good and s0 == 0 and s1 == lead and lead != 0
        print('deg U3 = %d, deg(vp) = %d: residues sum to 0 up to deg phi = %d'
              % (dU, dv, dphi), flush=True)
check('degree range is 8 + deg U3 - deg(vp) (sum 0 there, leading coeff one above)', good)

# Part 5: cancellation at the node-1 stage (Theorem 37A)
pp, U31, Pi1 = sp.symbols('pp U31 Pi1')
bj = -pp/(E*U31*Pi1)
check('Lambda*_j = 0: U3(1) b_j + (1/E) p_mu(1) p(1)/Pi\'(1) = 0',
      sp.cancel(U31*bj + pp/(E*Pi1)) == 0)

# Part 6: Theorem 37B
p0, cc = sp.symbols('p0 c')
kap = -(p0/(2*u*x))*t*(t - 2*u)
P = -t**2*(t - 2*u)/(2*u)
check('q = c kappa(c)/p0 with kappa = -(p0/(2ux)) t(t-2u) gives x q = P(c)',
      sp.cancel((x*t*kap/p0 - P)) == 0)
check('K3(T,T) has no real root (so U3(tau) != 0 for tau != 0)',
      sp.Poly(KTT, T).count_roots() == 0)

# Exploratory print (no claim): stage 3 on a root of U_3, i.e. K3(u, 2u) = 0
S = sp.Poly(sp.expand(K(u, 2*u)), u)
print('K3(u,2u) =', sp.factor(S.as_expr()), flush=True)
print('real roots of K3(u,2u):', [sp.N(r, 12) for r in S.real_roots()], flush=True)
print('gcd with C(u):', sp.gcd(S, sp.Poly(C, u)), flush=True)
print('gcd with D(2u):', sp.gcd(S, sp.Poly(sp.expand(D(2*u)), u)), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 38, 2026-12-10 15:35, 13 min -->

## 1. STATE

**Headline.** Nothing was run. Leaf L-α is not closed, but the spread case with ν = 8 is now empty except for one double node: stages 6 and 7 sharing a node. The proofs are by hand; Script AN re-checks their algebra and lists the finitely many candidates of the surviving pair.

Notation as in sessions 5–8 and 34–37: configuration (α) has M = 0, b_2 = 0 only, c_4 = c_5 = τ = 2u, D(1), 12 stages. Also Y = x·q, ρ = Y − P(c), π = t(t−u)(t−2u), ν, Π_μ, p, p_μ, κ, ℓ, v, (F1), U = (t−1)U_3 and U_3 = −τK_3(t, τ).

**Established this session.**

- **Session 37 [CHECKED].** Lemma 37.1, Lemma 37.2, Theorem 37B and the node-1 cancellation of Theorem 37A are re-derived, with no error. One refinement: the root list for v, κ in its start note 2 allows κ(1) = 0, which the lock excludes (Lemma 38.3).
- **Lemma 38.1 (rows) [PROOF; given (R5), which I checked on rows 3–5 only].** (E1) and (E2) hold on every weighted row with no hypothesis on c_6. Consequences: c_6 ≠ 0, and c_7 = 0 forces c_6 = u. Otherwise the row is zero and equals row 1.
- **Lemma 38.2 (double node) [PROOF, given Lemma 13.2].** In branch (S) with p ≠ 0, let stages i, i′ of {3, 6, …, 11} share a node y ≠ 1. Then Δ_2/b differs at i and i′, U_3(y) = v(y) = 0, and κ(y) ≠ 0. If ℓ(y) ≠ 0, then q_i ≠ q_i′.
- **Lemma 38.3 (lock for ν = 8) [PROOF, same residue argument as 36.2].**
  - Case (a), a stage k ≥ 8 at node 0: κ = −E·U_3 and v ∝ (t−1)ℓ.
  - Case (d′), a double node y ≠ 0 among stages 3, 6, …, 11: κ = −E·U_3/(t−y) and v = c_v(t−1)(t−y).
  - Both hold for deg U_3 = 3 and deg U_3 = 2.
- **Theorem 38A [PROOF, given 5B in form (S3), 8C, (KZ), (KR), 33B "no triple"].** Case (a) is empty. For k = 6, 7 this is Lemma 38.1. For k ≥ 8, rows 3, 6, 7 are simple polynomial rows, so (T6) gives (Zκ) and (KZ) gives K_3(1, τ)D(τ) = 0. The stage-12 identity K_3(1, τ)·b_12·(1−τ) = −126·D(τ) then forces C(u) = 0 and D(2u) = 0 together, and these two polynomials are coprime.
- **Theorem 38B [PROOF, same inputs].** In case (d′):
  - pairs (3, 6) and (3, 7) are empty, because the two stages would have equal q;
  - pairs (j, k) with j ∈ {3, 6, 7} and k ≥ 8 are empty. The cubic F = −(xE/p_0)U_3 + (t−y)t(t−2u)/(2u) vanishes at u, c_6, c_7, so (Zκ) holds again and the proof of 38A ends it.
- **Proposition 38C [PROOF of the reduction].** For the pair (6, 7), with c_6 = c_7 = y, a_76 ≠ 0, ρ_6 = 0 and ρ_7 ≠ 0, the pair (u, y) satisfies two polynomial equations:
  - K_3(y, 2u) = 0;
  - 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²).

  The second is 29B's repeat-node condition, re-derived here from the sixth row equation. Candidates are finite if the resultant is nonzero **[NEEDS COMPUTATION: Script AN]**.

**What this session changed.** With 36A, 37A and 37B, L-α now has two sub-leaves:

- **(X1-67):** spread Δ_2, ν = 8, the pair (6, 7). The data are explicit: κ = −E·U_3/(t−y), v = c_v(t−1)(t−y), ρ_i = e·c_i(c_i−u)(c_i−n) on stages 8..11, and f̃ is fixed by f̃(y) = λ(−y²/4 − 5uy/4 + 13u²/6). Row 8 then gives one polynomial equation for c_8 [SKETCH, 3.6].
- **(Z):** all node sums of Δ_2 vanish. This holds branch (C) and every ν ≤ 7.

**Where 12 stages is used.** Through (α), Theorem 13A (dim 𝒩 = 3) and Theorem 5B, as before.

**Resting on what.** Hand proofs. Quoted and not rebuilt: (R5), the x·g formula of 8B (checked here at stages 3, 4, 5), (T6), (KZ), (KR), Lemma 13.2, 33B "no three weighted stages share a node", and the squarefreeness of U_3 (Script AL).

**Agenda.**
- D2: in progress. L-α is empty for spread Δ_2 with ν ≥ 8, except (X1-67). (Z) is open.
- E, F: unchanged.
- G: stands as in sessions 32 and 33; rewrite due in sessions 49–50.

**Plan** (about 15 sessions left).
- 39: (Z), including branch (C). Record (X1-67) with its reduced system, and stop D2 there unless (Z) closes.
- 40–41: L-P1.
- 42–45: L-W4, level 5.
- 46: L-α3Z.
- 47–48: L-L2, L-K, L-M1m3, L-F.
- 49–50: G.

**Where session 39 should start.**
1. (Z). Start from Proposition 37C and Lemma 28.1 (Λ = δU∘b + n). Lemma 38.1 applies as it stands. When Δ_2 meets at least three node values, Lemma 38.2(b) needs a replacement for "p ≠ 0": e_i − e_i′ = w(c)Δ_2 is now possible, so the pair rule must come from 33A directly. The model is Theorem 29A.
2. (X1-67), only if Script AN's output is supplied. If no admissible real (u, y) exists, the sub-leaf is empty. Otherwise use the row-8 equation of 3.6.

```json
{"session": 38, "item": "D2",
 "verdict": "Leaf L-alpha: the spread case with nu = 8 is empty except one double node (stages 6 and 7 sharing a node). Hand proofs: rows (E1),(E2) hold with no hypothesis on c_6, so a stage 6 or 7 at node 0 is a zero row; the lock at nu = 8 forces kappa = -E U_3 (a stage k >= 8 at node 0) or kappa = -E U_3/(t-y), v ~ (t-1)(t-y) (double node y); in both, three polynomial rows on u, c_6, c_7 with (T6) give K_3(1,2u) D(2u) = 0, and the stage-12 identity K_3(1,2u) b_12 (1-2u) = -126 D(2u) then needs C(u) = D(2u) = 0, coprime polynomials. Pairs (3,6), (3,7) die because both stages would have equal q. Pair (6,7): reduced to K_3(y,2u) = 0 and 8u^4 D(y) = D(2u) y^2 (3y^2-15uy+20u^2), finitely many (u,y) expected (Script AN). Left in L-alpha: pair (6,7) and the zero-node-sum sub-leaf (Z). Session 37 re-derived, no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: leaf L-alpha empty for spread Delta_2 with nu >= 8 except the pair (6,7) (hand proofs 34A-38B; Scripts AJ-AN pending); open: sub-leaf (X1-67) with two equations in (u,y), and zero-node-sum sub-leaf (Z) containing branch (C)", "E": "in progress: open leaves L-P1, L-alpha3Z, L-W4, L-L2, L-K, L-M1m3 (and L-alpha under D2)", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten in sessions 49-50"},
 "next": "D2: sub-leaf (Z) from 37C, 28.1 and Lemma 38.1; (X1-67) only if Script AN's output is supplied; then L-P1", "all_settled": false}
```

## 2. Check of the previous session

**Lemma 37.1 [CHECKED].**
- (a) The Lagrange-numerator degrees are ν − 8, ν_μ − 7 and ν_μ − 5.
- (b) ℓp − t^ε p_μ vanishes on ν nodes and has degree ≤ ν − 7.
- (c) Node sums of v(c)σ + δU(c)μ = Λ∘q vanish on N_μ. The degree is ≤ 5 < 8 in case (a) and ≤ 4 < 7 in case (d′).

**Theorem 37B [CHECKED].** With ε = 1 and ν_μ = 7: p_μ is a nonzero constant, ℓ = (p_μ/p_0)t, and q_i = c_iκ(c_i)/p_0 on simple stages because Π_Δ′(c_i) = c_iΠ_μ′(c_i). Three simple polynomial rows give κ = −(p_0/(2ux))t(t−2u). Then (F1) at τ gives (τ−1)U_3(τ) = 0, so τ = 1, against 33B. The rows 6, 7 it needs follow from (E1), (E2), re-derived in 3.1.

**Theorem 37A, node-1 cancellation [CHECKED, in the general form used below].** If v = (t−1)v_1 and a simple stage j ≤ 11 has node 1, then Λ*_j = δU_3(1)b_j + v_1(1)Δ_{2,j} = 0. I recomputed this in both settings of this session (3.4, 3.5).

**Refinement, not an error.** Session 37's start note 2 lists {r, r_3, r_4} = {1} ∪ (roots of U_3 other than y) without saying which root v takes. The lock decides it: κ(1) ≠ 0 and v(1) = 0.

## 3. Work

### 3.1 Rows

Remove column 2 with Y_i = x·a_i2. On every weighted row i, with sums over 3 ≤ j < i:

- (S0) Σ a_ij c_j = c_i²/2 − Y_i
- (S1) Σ a_ij c_j² = c_i³/3 − (2u/3)Y_i
- (S2) Σ a_ij Y_j = (u − c_i)Y_i
- (S3) Σ a_ij c_j³ = c_i⁴/4 + (u c_i/2 − u²)Y_i
- (S4) Σ a_ij c_j⁴ + (2u/5)Σ a_ij c_jY_j = c_i⁵/5 + (2u/5)(c_i² − 2u²)Y_i

They come from stage order 2, d_3, Aq = (u−c)q, d_4 = (x³ − xu² + (xu/2)c)q − (x⁴/4)e_2 and (R5). I fixed the d_4 constants from rows 3, 4 and checked row 5. I checked (S4) on rows 3, 4, 5 by hand. **[CHECKED]**

**Lemma 38.1 [PROOF, given (S0)–(S4)].** For every weighted row i ≥ 3, with ζ_i = Σ_{6≤j<i} a_ijπ(c_j):

- (E1) ζ_i = (u/2)(c_i − 2u)ρ_i;
- (E2) Σ_{6≤j<i} a_ij[(c_j − c_i)π(c_j) + ζ_j] = 0;
- (i) c_6 ≠ 0;
- (ii) if c_7 = 0, then c_6 = u.

*Proof.*
(E1) is S3 − 3u·S1 + 2u²·S0, since π vanishes at u and 2u and c²(c−2u)²/4 = −(u/2)(c−2u)P(c).

(E2). Since ρ_3 = 0 and c_4 = c_5 = 2u, Σ_{j≥3}a_ij(c_j − 2u)ρ_j = (2/u)Σ_{j≥6}a_ijζ_j. Expand Y_j = P(c_j) + ρ_j and use S4, S2. Then (E2) equals (5/4)S4 − u²S2 − (4u + c_i)S3 + (3u² + 3uc_i)S1 − 2u²c_i·S0 in residual form. The constant terms cancel; I checked the polynomial part and the Y_i part separately.

(i) Let c_6 = 0. (E1) gives ρ_6 = 0, so Y_6 = 0. S0 and S1 give a_63 = 0 and a_64 + a_65 = 0. S2 gives a_64(Y_4 − Y_5) = 0, and Y_5 ≠ Y_4 because δ ≠ 0. So row 6 is zero and equals row 1, which is impossible.

(ii) Let c_7 = 0 and c_6 ∉ {u, 2u}. (E2) gives a_76c_6π(c_6) = 0, so a_76 = 0. (E1) gives Y_7 = 0. Then row 7 is zero as in (i). The value c_6 = 2u is excluded in (S) by 33B. ∎

Also from (E1), (E2): ρ_6 = 0 whenever c_6 ≠ 2u. And ρ_7 = 0 whenever c_7 ∉ {c_6, 2u} and c_6 ≠ 2u; a_76 = 0 is then forced only if c_6 ≠ u.

### 3.2 Double nodes

**Lemma 38.2 [PROOF, given Lemma 13.2].** Work in branch (S) with ν ≥ 8 and p ≠ 0. Let i ≠ i′ in {3, 6, …, 11} share a node y ≠ 1. Then:

- (a) Δ_{2,i}/b_i ≠ Δ_{2,i′}/b_i′;
- (b) U_3(y) = v(y) = 0 and κ(y) ≠ 0;
- (c) if ℓ(y) ≠ 0, then q_i ≠ q_i′.

*Proof.*
(a) 𝒩 = {w(c)∘Δ_2 : deg w ≤ 2}. Equal ratios for Δ_2 give equal ratios for all of 𝒩. Lemma 13.2 then puts e_i − e_i′ in 𝒩, so e_i − e_i′ = w(c)Δ_2. Its node sums w(n)p(n)/Π_Δ′(n) vanish on at least eight nodes, and deg p ≤ 1, so w = 0. Contradiction.

(b) Λ_i = Λ_i′ = 0 reads δU(y)b + v(y)Δ_2 = 0 at both stages. If U(y) ≠ 0, the ratios are both −δU(y)/v(y), against (a). So U(y) = 0, hence U_3(y) = 0. The node sum of Δ_2 at y is nonzero, so v(y) = 0. U_3 is squarefree and y ≠ 1, so (F1) allows only a simple root at y when p_μ(y) ≠ 0. In (d′) p_μ is a nonzero constant, so κ(y) ≠ 0.

(c) b_iq_i = ℓ(y)Δ_{2,i}. ∎

### 3.3 The lock at ν = 8

**Fact L (session 36) [CHECKED].** Let a functional be supported on real nodes, with order m_0 at 0, order m_1 at 1 and order 1 at the points of a set T ⊂ ℝ∖{0, 1}. If it equals ∫_0^1 on polynomials of degree ≤ d, then m_0 + m_1 + 2|T| ≥ d + 1. The test polynomial is t^{m_0}(1−t)^{m_1}Π_T(t−ρ)².

**Lemma 38.3 [PROOF].** Let ν = 8 and p = p_0 ≠ 0. Then Δ_2 has nonzero sums on eight nodes, so (S3) holds.

**(a) A stage k ≥ 8 at node 0.** Here ε = 0, p_μ = p_0ℓ, deg κ ≤ 3, and q_i = κ(c_i)/p_0 on simple stages.
- Stages 3, 6, 7 are simple polynomial rows, so (x/p_0)κ = P + e·N with N = (t−u)(t−c_6)(t−c_7).
- If κ(0) = 0, then e = 0 and κ(τ) = 0. (F1) at τ gives ℓ(τ)(τ−1)U_3(τ) = 0. But ℓ(τ) ≠ 0 because μ_4 = b_4q_4 ≠ 0, τ ≠ 1 by 33B, and U_3(τ) ≠ 0. So **κ(0) ≠ 0**.
- On simple stages and at stage k, b_i = G(c_i)/Π_μ′(c_i) with G = p_0²ℓ/κ = −p_0v/(δU). The exceptions are roots of U_3 where κ vanishes.
- Residues: Gφ/Π_μ = O(t^{−2}) for deg φ ≤ d = min(8, 7 + deg U_3 − deg v).
- So ∫φ = R(φ) for deg φ ≤ d. R is supported on {0, 1, τ} ∪ T′, where T′ is the set of roots of U_3 off {0, 1} at which κ vanishes. m_0 = 1 because G is finite at 0.
- m_1 ≥ 2 forces (t−1)² | κ. With a stage at node 1 this is the claim in Lemma 37.4; without one it is the pole order of G. Then |T′| ≤ 1 and the count is ≤ 1 + 2 + 2 + 2 = 7 < d + 1. So m_1 = 1 and 2|T′| ≥ d − 3.
- deg U_3 = 3: d = 8 and |T′| = 3, so κ = −E·U_3.
- deg U_3 = 2: |T′| ≤ 2 forces d = 7, deg v = 2 and U_3 | κ. (F1) then gives κ = −E·U_3.
- In both, v = (δp_0/E)(t−1)ℓ and U_3(1) ≠ 0.

**(d′) A double node {i, i′} ⊂ {3, 6, …, 11} at y, with no stage i ≥ 3 at node 0.** Here y ∉ {0, 1, τ} by 33B, ε = 1, p_μ is a nonzero constant, ℓ = ℓ_1t, deg κ ≤ 2, and q_i = c_iκ(c_i)/p_0 on simple stages.
- G = p_0p_μ/(tκ) = −p_0v/(δtU), and Π_μ has degree 7, so again d = min(8, 7 + deg U_3 − deg v).
- R is supported on {0, 1, τ, y} ∪ T′. m_0 = 1 + ord_0κ.
- m_1 = 1 unless κ ∝ (t−1)². A simple stage j at node 1 has μ_j ≠ 0, so κ(1) ≠ 0 there.
- By 38.2(b), v(y) = 0 and y ∉ T′.
- Need m_0 + m_1 + 4 + 2|T′| ≥ d + 1.
- deg U_3 = 3: (F1) gives deg v = deg κ = 2 and d = 8.
  - κ ∝ (t−1)² gives 7.
  - κ(1) = 0 simple gives at most 1 + 1 + 4 + 2 = 8.
  - κ ∝ t² contradicts squarefreeness.
  - Left: both roots of κ are roots of U_3. One of them may be 0, where m_0 = 2 replaces a T′ point.

  So κ = −E·U_3/(t−ρ) and v ∝ (t−1)(t−ρ), and v(y) = 0 gives ρ = y.
- deg U_3 = 2: deg v + deg κ = 3.
  - deg κ = 2 gives v ∝ (t−y) and κ ∝ (t−1)(t−ρ_a), with d = 8 and count ≤ 8. This fails.
  - deg κ = 1 gives d = 7. The choice κ ∝ (t−1) has count 6. The choice κ ∝ (t−ρ_a) has count 8 and passes.

  Again κ = −E·U_3/(t−y) and v = c_v(t−1)(t−y). ∎

### 3.4 A stage at node 0

**Theorem 38A [PROOF, given 5B/(S3), 8C, (KZ), (KR), 33B].** In (α) with D(1), let ν = 8, p ≠ 0, and let a stage k ≥ 3 have node 0. Then no 12-stage method of order 9 exists.

*Proof.*
k ∈ {3, 4, 5} is impossible because u ≠ 0. k = 6, 7 is Lemma 38.1; for k = 7 the value c_6 = u would be a second coincidence. Let k ≥ 8.

1. By Lemma 38.3(a), κ = −E·U_3 and (x/p_0)κ = P + e·N. P vanishes at 0 and τ. So U_3(τ)/U_3(0) = N(τ)/N(0) = −(τ−c_6)(τ−c_7)/(c_6c_7).
2. Rows 6, 7 are polynomial with distinct nodes outside {0, u, 2u}, so (T6) holds: D(0)(τ−c_6)(τ−c_7) = (tD)′(τ)c_6c_7. Hence (Zκ): D(0)U_3(τ) + (tD)′(τ)U_3(0) = 0. By (KZ), **K_3(1, τ)·D(τ) = 0**.
3. Stage 12. Put v_1 = (δp_0/E)ℓ and Λ* = δU_3(c)∘b + v_1(c)∘Δ_2, so (c−1)Λ* = Λ on stages 2..12.
   - At a simple stage j ≤ 11 with node 1: q_j = −E·U_3(1)/p_0 and b_jq_j = ℓ(1)p_0/Π_μ′(1). So U_3(1)b_j = −ℓ(1)p_0²/(E·Π_μ′(1)) = −v_1(1)Δ_{2,j}/δ, and Λ*_j = 0.
   - Pairing Λ* with c, where stages 1 and k drop out: δ∫tU_3 = δτ/(τ−1) + δU_3(1)b_12.
   - By (KR): U_3(1)b_12 = 126τD(τ)/(1−τ), that is **K_3(1, τ)·b_12·(1−τ) = −126·D(τ)**.
4. Since b_12 ≠ 0 and τ ≠ 1, steps 2 and 3 give K_3(1, τ) = D(τ) = 0. That is C(u) = 0 and D(2u) = 0, since K_3(1, τ) = 120C(u). C is irreducible, and 2016u⁴ − 2240u³ + 840u² − 120u + 5 is not C·(12u − 5): the u³ coefficients are −2184 and −2240. So the two are coprime. Contradiction. ∎

### 3.5 A double node involving stage 3, 6 or 7

**Theorem 38B [PROOF, same inputs and Lemma 38.2].** In (α) with D(1), let ν = 8, p ≠ 0, with no stage i ≥ 3 at node 0, and let the double node be {i, i′} ≠ {6, 7} with i ∈ {3, 6, 7}. Then no 12-stage method of order 9 exists.

*Proof.*
*Pairs (3, 6) and (3, 7).* For (3, 6): ρ_6 = 0, so Y_6 = P(u) = Y_3. For (3, 7): c_6 ∉ {0, u, 2u} and c_7 = u ≠ c_6, so ρ_7 = 0 and Y_7 = Y_3. In both, the two stages have equal q, and ℓ(u) = ℓ_1u ≠ 0. This contradicts Lemma 38.2(c).

*Pairs (j, k), j ∈ {3, 6, 7}, k ≥ 8.* Then u, c_6, c_7 are distinct, c_6, c_7 ∉ {0, 2u}, and rows 3, 6, 7 have ρ = 0. So (T6) holds. Two of the stages 3, 6, 7 are simple, with nodes n_1, n_2, and y is the third of {u, c_6, c_7}.

- By Lemma 38.3(d′), κ = −E·U_3/(t−y).
- On a simple polynomial stage, (x/p_0)κ(n) = −n(n−2u)/(2u).
- So F(t) = −(xE/p_0)U_3(t) + (t−y)t(t−2u)/(2u) vanishes at n_1, n_2. It also vanishes at y, because U_3(y) = 0.
- F(τ) = −(xE/p_0)U_3(τ) ≠ 0, so F = e·N with e ≠ 0.
- Hence U_3(τ)/U_3(0) = N(τ)/N(0), and steps 2 to 4 of Theorem 38A apply with v_1 = c_v(t−y) and c_vE = δp_μ.
- At the pair, Λ*_i = δU_3(y)b_i + v_1(y)Δ_{2,i} = 0.
- At a simple node-1 stage j: b_j = −p_0p_μ(1−y)/(E·U_3(1)Π_μ′(1)) and Δ_{2,j} = p_0/Π_μ′(1), so Λ*_j = 0. ∎

**Corollary 38.4 [PROOF].** With 37B, 38A and 38B: in L-α with Δ_2 spread and ν = 8, the only surviving coincidence is c_6 = c_7.

### 3.6 The pair (6, 7)

**Proposition 38C [PROOF of the reduction].** Let c_6 = c_7 = y, the only coincidence. Then:

- (a) ρ_6 = 0, ρ_7 ≠ 0, and a_76π(y) = (u/2)(y−2u)ρ_7 ≠ 0.
- (b) K_3(y, 2u) = 0, κ = −E·U_3/(t−y) and v = c_v(t−1)(t−y).
- (c) 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²).
- (d) F = −(xE/p_0)U_3 + (t−y)t(t−2u)/(2u) = e(t−y)(t−u)(t−n), and on stages 8..11, ρ_i = e·c_i(c_i−u)(c_i−n).

*Proof.*
(a) Lemma 38.1 and Lemma 38.2(c).

(b) Lemma 38.2(b) and Lemma 38.3(d′).

(c) The sixth row equation (8B) reads cD(c) = f̃(c)Y − λ·x g, with λ = 3D(2u)/u³ and x g_i = Γ(c_i) + (c_i² − 15uc_i/4 + 13u²/6)ρ_i − (5/(2u))M_i. I re-derived λ, f̃(u) = 2D(u)/u and f̃(2u) = −4u²λ/3 from stages 3, 4, 5, and the x·g formula agrees with direct values there. f̃ keeps one free coefficient.
- Row 6: yD(y) = f̃(y)P(y) − λΓ(y).
- Row 7 minus row 6, with M_7 = y·a_76π(y) and ρ_7 ≠ 0: f̃(y) = λ(−y²/4 − 5uy/4 + 13u²/6).
- Substituting: D(y) = λ·y²(3y² − 15uy + 20u²)/(24u), which is (c).

(d) As in Theorem 38B, with one simple polynomial stage (stage 3). ∎

**Remarks.**
- (c) is 29B's repeat-node condition, which is an independent check of the algebra.
- The quadratic 3y² − 15uy + 20u² has no real root. So D(y) = 0 iff D(2u) = 0, which 8G excludes, in line with 33B.
- No relation (T6) is available here, so the chain of 38A does not start.

**Row 8 [SKETCH].** f̃ is fixed by (c)'s second line. With a = a_86 + a_87:
- (E1) gives a·π(y) = (u/2)(c_8−2u)ρ_8;
- (E2) gives a_87;
- the sixth equation becomes one polynomial equation in c_8 with coefficients in (u, y).

So each candidate (u, y) carries finitely many c_8. Rows 9–11 do not close without the column side.

## 4. Computations to run

**Script AN.**

*Purpose.*
1. Exact check of 3.1: rows 3, 4, 5 satisfy (S0)–(S4), and (E1), (E2) are the stated combinations.
2. The zero-row determinants of Lemma 38.1.
3. gcd(C(u), D(2u)) = 1.
4. The identity behind 38C(c) and the twin value of the x·g formula.
5. The resultant in y of K_3(y, 2u) and 8u⁴D(y) − D(2u)y²(3y² − 15uy + 20u²), its real roots, and the table of candidates (u, y) with the third root n of F.

*Confirming outcome.* ALL PASS. This includes "resultant not identically zero", which makes the candidate set of (X1-67) finite. If the table shows no admissible row, (X1-67) is empty and all of spread ν = 8 is empty.

*Refuting outcomes.*
- FAIL in part 1: Lemma 38.1 falls, and Theorems 38A, 38B lose rows 6, 7.
- FAIL in part 2: the cases k = 6, 7 of 38A are open.
- FAIL in part 3: step 4 of 38A fails.
- FAIL in part 4: 38C(c) is wrong.

*Not checked.* The lock argument, Lemma 13.2, 33B, (KZ), (KR) (Script AM), and (R5) beyond rows 3–5.

*Expected time.* Under two minutes.

```python
import sympy as sp
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

u, y, t, Y, c, Yi = sp.symbols('u y t Y c Yi')
a3, a4, a5, a6, a7, a8 = sp.symbols('a3:9')
w6, w7, w8, Y6, Y7, Y8 = sp.symbols('w6 w7 w8 Y6 Y7 Y8')
def P(s): return -s**2*(s - 2*u)/(2*u)
def pi_(s): return s*(s - u)*(s - 2*u)
def Gam(s): return s**2*(s - u)*(s - R(13, 6)*u)
def zero(e): return sp.cancel(sp.together(sp.sympify(e))) == 0

def resid(cols, cc, yy):
    T = lambda k: sum(a*cj**k for a, cj, Yj in cols)
    TY = sum(a*Yj for a, cj, Yj in cols)
    TcY = sum(a*cj*Yj for a, cj, Yj in cols)
    r0 = T(1) - (cc**2/2 - yy)
    r1 = T(2) - (cc**3/3 - 2*u*yy/3)
    r2 = TY - (u - cc)*yy
    r3 = T(3) - (cc**4/4 + (u*cc/2 - u**2)*yy)
    r4 = T(4) + R(2, 5)*u*TcY - (cc**5/5 + R(2, 5)*u*(cc**2 - 2*u**2)*yy)
    return [r0, r1, r2, r3, r4]

# ---- Part 1: rows 3,4,5 and the identities (E1), (E2)
check('row 3 satisfies (S0)-(S4)', all(zero(r) for r in resid([], u, u**2/2)))
check('row 4 satisfies (S0)-(S4)',
      all(zero(r) for r in resid([(4*u, u, u**2/2)], 2*u, -2*u**2)))
row5 = [(4*(u**2 - Y)/(3*u), u, u**2/2), ((Y + 2*u**2)/(6*u), 2*u, -2*u**2)]
check('row 5 satisfies (S0)-(S4)', all(zero(r) for r in resid(row5, 2*u, Y)))

base = [(a3, u, u**2/2), (a4, 2*u, -2*u**2), (a5, 2*u, Y)]
later = [(a6, w6, Y6), (a7, w7, Y7), (a8, w8, Y8)]
r0, r1, r2, r3, r4 = resid(base + later, c, Yi)
zeta = lambda cj, Yj: u/2*(cj - 2*u)*(Yj - P(cj))
E1 = sum(a*pi_(cj) for a, cj, Yj in later) - u/2*(c - 2*u)*(Yi - P(c))
E2 = sum(a*((cj - c)*pi_(cj) + zeta(cj, Yj)) for a, cj, Yj in later)
check('(E1) = S3 - 3u S1 + 2u^2 S0', zero(E1 - (r3 - 3*u*r1 + 2*u**2*r0)))
check('(E2) = (5/4)S4 - u^2 S2 - (4u+c)S3 + (3u^2+3uc)S1 - 2u^2 c S0',
      zero(E2 - (R(5, 4)*r4 - u**2*r2 - (4*u + c)*r3
                 + (3*u**2 + 3*u*c)*r1 - 2*u**2*c*r0)))

# ---- Part 2: zero rows at node 0 (Lemma 38.1)
def only_factors(expr, allowed):
    num, den = sp.fraction(sp.together(sp.factor(expr)))
    if sp.expand(num) == 0:
        return False
    for f, m in sp.factor_list(num)[1]:
        if not any(sp.expand(f - g) == 0 or sp.expand(f + g) == 0 for g in allowed):
            print('   unexpected factor:', f, flush=True)
            return False
    return True

rs = resid(base, 0, Yi)[:2] + [resid(base, 0, Yi)[2], resid(base, 0, Yi)[3]]
vs = [a3, a4, a5, Yi]
M6 = sp.Matrix([[sp.diff(r, v) for v in vs] for r in rs])
hom6 = all(zero(r.subs({v: 0 for v in vs})) for r in rs)
d6 = sp.factor(M6.det())
print('det (stage 6 at node 0):', d6, flush=True)
check('stage 6 at node 0: homogeneous system, det has only factors u, Y+2u^2',
      hom6 and only_factors(d6, [u, Y + 2*u**2]))

cols7 = base + [(a6, w6, P(w6))]
rs7 = resid(cols7, 0, Yi)
vs7 = [a3, a4, a5, a6, Yi]
M7 = sp.Matrix([[sp.diff(r, v) for v in vs7] for r in rs7])
hom7 = all(zero(r.subs({v: 0 for v in vs7})) for r in rs7)
d7 = sp.factor(M7.det())
print('det (stage 7 at node 0):', d7, flush=True)
check('stage 7 at node 0: det has only factors u, Y+2u^2, w6, w6-u, w6-2u',
      hom7 and only_factors(d7, [u, Y + 2*u**2, w6, w6 - u, w6 - 2*u]))

# ---- Part 3: kernel, C(u), D(2u)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
def K3(a_, b_):
    return sp.expand(sum(Gi[i, j]*a_**i*b_**j for i in range(4) for j in range(4)))
def Dq(s):
    return s**4 - R(20, 9)*s**3 + R(5, 3)*s**2 - R(10, 21)*s + R(5, 126)
C = 168*u**3 - 112*u**2 + 21*u - 1
check('K3(1,2u) = 120 C(u)', sp.expand(K3(1, 2*u) - 120*C) == 0)
check('gcd(C(u), D(2u)) = 1',
      sp.gcd(sp.Poly(C, u), sp.Poly(sp.expand(Dq(2*u)), u)).degree() == 0)
check('C irreducible over Q', sp.Poly(C, u).is_irreducible)

# ---- Part 4: algebra of Proposition 38C(c)
Rq = -y**2/4 - R(5, 4)*u*y + R(13, 6)*u**2
check('R(y)P(y) - Gamma(y) = y^3 (3y^2 - 15uy + 20u^2)/(24u)',
      zero(Rq*P(y) - Gam(y) - y**3*(3*y**2 - 15*u*y + 20*u**2)/(24*u)))
check('x g formula at stage 5: Gamma(2u) + (-4u^2/3) Y = -2u^4/3 - 4u^2 Y/3',
      zero(Gam(2*u) + ((2*u)**2 - R(15, 4)*u*2*u + R(13, 6)*u**2)*Y
           - (-R(2, 3)*u**4 - R(4, 3)*u**2*Y)))
check('R(2u) = -4u^2/3 (twin consistency)', zero(Rq.subs(y, 2*u) + R(4, 3)*u**2))

# ---- Part 5: candidates of the pair (6,7)
Ky = K3(y, 2*u)
G1 = sp.expand(8*u**4*Dq(y) - Dq(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
res = sp.Poly(sp.resultant(Ky, G1, y), u)
check('resultant in y of K3(y,2u) and (c) is not identically zero', not res.is_zero)
print('degree of the resultant in u:', res.degree(), flush=True)
U3 = sp.expand(-2*u*K3(t, 2*u))
cands = []
for f, m in res.factor_list()[1]:
    nr = f.count_roots()
    print('factor of degree %d, multiplicity %d, real roots %d' % (f.degree(), m, nr),
          flush=True)
    if nr == 0:
        continue
    for r in f.real_roots():
        u0 = sp.N(r, 40)
        if abs(u0) < sp.Float('1e-25'):
            continue
        kyp = sp.Poly(Ky.subs(u, u0), y)
        if kyp.degree() < 1:
            continue
        for y0 in kyp.nroots(n=30, maxsteps=200):
            if abs(sp.im(y0)) > sp.Float('1e-18'):
                continue
            y0 = sp.re(y0)
            if abs(G1.subs({u: u0, y: y0})) < sp.Float('1e-15'):
                cands.append((u0, y0))
print('candidates (u, y), with D(2u), K3(1,2u), third root n of F, admissible flag:',
      flush=True)
for u0, y0 in cands:
    adm = all(abs(y0 - z) > sp.Float('1e-12') for z in (0, u0, 2*u0, 1)) \
          and abs(2*u0 - 1) > sp.Float('1e-12') and abs(Dq(2*u0)) > sp.Float('1e-12')
    U3n = sp.Poly(U3.subs(u, u0), t)
    U3u = U3n.eval(u0)
    nn = None
    if abs(U3u) > sp.Float('1e-20'):
        EE = -u0*(u0 - y0)/(2*U3u)
        Fp = sp.Poly(sp.expand(-EE*U3n.as_expr() + (t - y0)*t*(t - 2*u0)/(2*u0)), t)
        co = Fp.all_coeffs()
        if len(co) == 4 and abs(co[0]) > sp.Float('1e-20'):
            nn = -co[1]/co[0] - y0 - u0
    print('  u = %s  y = %s  D(2u) = %s  K3(1,2u) = %s  n = %s  admissible = %s'
          % (sp.N(u0, 14), sp.N(y0, 14), sp.N(Dq(2*u0), 6),
             sp.N(K3(1, 2*u0), 6), None if nn is None else sp.N(nn, 12), adm),
          flush=True)
print('number of candidates:', len(cands), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 39, 2026-12-10 15:46, 11 min -->

## 1. STATE

**Headline.** Nothing was run. Sub-leaf (Z) of L-α (all node sums of Δ_2 vanish) is now reduced to branch (C), where Δ_2 sits on one node value. Theorem 39A, a hand proof: in configuration (α) with D(1), if Δ_2 is nonzero on at least two node values, its node sums cannot all vanish. Together with 36A to 38B, spread Δ_2 is empty except sub-leaf (X1-67). L-α is therefore (X1-67) plus (C), and (C) is framed in Proposition 39B.

Notation as in sessions 5–8 and 34–38. Configuration (α): M = 0, b_2 = 0 only, x = c_2, u = c_3, c_4 = c_5 = τ = 2u, c_12 = 1, D(1), 12 stages. Also:
- q = Ae_2, Y = xq, μ = b∘q, σ = Δ_2∘q, δ = q_5 − q_4 ≠ 0, Λ = q_5e_4 − q_4e_5;
- P(t) = −t²(t−2u)/(2u), U(t) = τ(1−t)K_3(t, τ);
- 𝒩 = rows of N_4 vanishing at stage 12 (dim 3), κ_4 = b∘K(c) − e_1 with K = 630·D;
- "carrier" = stage with Δ_2 ≠ 0; m = last stage with node ≠ 1.

**Established this session.**

- **Session 38 [CHECKED].** (E1), Lemma 38.1(i), Lemma 38.2(a), the coprimality step of 38A, and the whole algebra of 38C(c) are re-derived, with no error.
- **Lemma 39.1 (node-group rule) [PROOF].** Let Γ ⊂ {3, …, 12} be stages sharing a node. If w ∈ ℝ^Γ satisfies ρ·w = 0 for all ρ ∈ 𝒩 and b·w = 0, then w = 0. This re-proves, from visible facts, the part of 33A/33B that I need.
- **Lemma 39.2 [PROOF, given dim N_5 = 2 (8A, 31A) and (E1)].** If Δ_2 is nonzero on two node values, then:
  - μ = ℓ(c)Δ_2 on all 12 stages, with deg ℓ ≤ 1;
  - stages 3, 4 and the first stage f ≥ 6 with c_f ∉ {0, u, 2u} are carriers, so Δ_2 meets three node values;
  - 𝒩 = {w(c)Δ_2 : deg w ≤ 2}.

  So "Δ_2 on exactly two node values" never occurs.
- **Theorem 39A [PROOF, given 13A, 8A/31A, (E1)].** In (α) with D(1), if Δ_2 is nonzero on at least two node values, not all node sums of Δ_2 vanish. Steps:
  - the node group at 2u is exactly {4, 5} and 2u ≠ 1 (Lemma 39.1);
  - the node sum of σ at 2u is −Δ_{2,4}·δ ≠ 0;
  - node sums of Λ∘q = δU(c)μ + v(c)σ give v(y)σ_y = 0 at every node, and σ kills 1 and c, so v ≡ 0;
  - then stages 3, 6, …, 11 sit on the at most four roots of U, and σ needs two carriers on each of four node values: eight stages out of seven.
- **Corollary 39.3 [PROOF, given 36A, 37A, 37B, 38A, 38B].** L-α with Δ_2 on at least two node values is empty except (X1-67). Reason: ν ≤ 7 forces zero node sums (37), ν = 9 is 36A/37A, and ν = 8 with p ≠ 0 is 37B/38A/38B/38C.
- **Proposition 39B (frame of (C)) [PROOF].** Let Δ_2 sit on one node value λ. Then:
  - (a) λ = c_m, with at least two carriers and zero sum.
  - (b) N_5 = span(Δ_2, μ), Δ_3 = α_3Δ_2 + β_3μ, Δ_2A = αΔ_2 + βμ.
  - (c) *Live case*, (β, β_3) ≠ (0, 0):
    - q = 0 after stage m, and 𝒩 = span(Δ_2, μ, c∘μ);
    - Λ = b∘(δU(c) + g(c)q) + α_ΛΔ_2 with g linear, so **δU(c_i) + g(c_i)q_i = 0 on every non-carrier i ≥ 3 other than 4, 5**;
    - off λ at most two stages of {3..12} share a node, and then with different q;
    - at such a double node other than the twin, g(y) = U(y) = 0;
    - at λ there are at most three stages;
    - with exactly two carriers j < m: q_j = q_m and b_j + b_m ≠ 0.
  - (d) *Dead case*, β = β_3 = 0:
    - Δ_2A = 0 and Δ_3 = (2(2+λ)/3)Δ_2;
    - at least three carriers;
    - the highest stage with node outside {1, λ} has node (3λ − 1)/2.

**What this session changed.** L-α has two sub-leaves left:

- **(X1-67)**: spread Δ_2, ν = 8, c_6 = c_7 = y, with K_3(y, 2u) = 0 and 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²). Script AN (pending) lists the candidates.
- **(C)**: Proposition 39B. Its live case has the same shape as L-P1: twin, concentrated Δ_2, 𝒩 = span(Δ_2, μ, cμ), closed form q = −δU/g, polynomial rows 3, 6, 7 with (T6).

**Where 12 stages is used.** In dim 𝒩 = 3 (13A) and dim N_5 = 2 (8A). At 13 stages 𝒩 has dimension at least 3 and D_4 has dimension 4, so Lemma 39.1's last step has no counterpart.

**Resting on what.** Hand proofs. Quoted and not rebuilt:
- 13A;
- dim D_5 = 5 and dim E_5 = 10 (8A, 31A);
- rows 3–5 and (E1) (checked here and in AN);
- Corollary 39.3 also rests on 36A–38B.

Not used: the lock, (KZ), (KR), 33A, Lemma 13.2.

**Agenda.**
- D2: in progress. L-α is (X1-67) plus (C).
- E: open leaves unchanged; (C) should be treated with L-P1.
- F: unchanged.
- G: stands as in sessions 32 and 33; rewrite planned for sessions 51–52.

**Plan** (about 15 sessions after this one).
- 40–41: (C) live and L-P1 together, then (C) dead.
- 42–45: L-W4 at level 5.
- 46–47: L-α3Z.
- 48–50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53–54: buffer, and (X1-67) if Script AN's output arrives.

**Where session 40 should start.**
1. (C) live. Put W(t) = xδU(t) + g(t)P(t), of degree ≤ 4. Every simple non-carrier polynomial stage (stage 3, the stage f, and stage 7 when Corollary 7B applies) is a root of W. W has three free constants (xδ, g_0, g_1), so three such roots give det[U(n), P(n), nP(n)] = 0 over n ∈ {u, c_6, c_7}. With (T6) that is two equations in (u, c_6, c_7). Then decide where λ sits: by 39B(c) the carrier group has two or three stages and contains m. First test λ = 2u (carriers among 4, 5, m) and λ = u.
2. Transfer to L-P1: the same W with U, f of 28B.
3. (C) dead: Σ_{Car} Δ_{2,l}A_l = 0 with at least three carriers at λ, and second node (3λ − 1)/2.

```json
{"session": 39, "item": "D2",
 "verdict": "Leaf L-alpha: sub-leaf (Z) (all node sums of Delta_2 vanish) is empty unless Delta_2 sits on one node value (branch (C)). Theorem 39A, hand proof: if Delta_2 meets two node values then mu = l(c) Delta_2 makes stages 3, 4 and the first stage off {0,u,2u} carriers, so N_4^0 = w(c) Delta_2; a node-group rule (re-proved here) makes the group at 2u exactly the twin; node sums of Lambda*q = delta U mu + v sigma give v sigma_y = 0, sigma kills 1 and c while its twin sum is -Delta_2(4) delta != 0, so v = 0; then stages 3,6..11 lie on the <= 4 roots of U and sigma needs two carriers on each of four node values, eight stages out of seven. With 36A-38B: L-alpha with spread Delta_2 is empty except the pair (6,7) (Script AN pending). Branch (C) framed: N_5 = span(Delta_2, mu); live case has N_4^0 = span(Delta_2, mu, c mu) and the closed form delta U(c_i) + g(c_i) q_i = 0 on non-carriers (same shape as L-P1); dead case has >= 3 carriers with dependent rows and second node (3 lambda - 1)/2. Session 38 re-derived, no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: leaf L-alpha reduced to sub-leaf (X1-67) (two equations in (u,y), Script AN pending) and branch (C) (Proposition 39B; live case has the L-P1 shape); everything else in L-alpha empty by hand proofs 34A-39A (Scripts AJ-AO pending)", "E": "in progress: open leaves L-P1, L-alpha3Z, L-W4, L-L2, L-K, L-M1m3 (and L-alpha under D2)", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten in sessions 51-52"},
 "next": "D2+E: branch (C) live together with L-P1 (quartic W = x delta U + g P vanishing on the polynomial rows, with (T6)); then (C) dead; then L-W4", "all_settled": false}
```

## 2. Check of the previous session

**(E1) [CHECKED].** S3 − 3u·S1 + 2u²·S0 has left side Σ a_ijπ(c_j), which is ζ_i because π(u) = π(2u) = 0. The right side is c⁴/4 − uc³ + u²c² + (u/2)(c − 2u)Y = (u/2)(c − 2u)(Y − P(c)), since c²(c − 2u)²/4 = −(u/2)(c − 2u)P(c).

**Lemma 38.1(i) [CHECKED].** With c_6 = 0: ρ_6 = 0 gives Y_6 = 0. (S0), (S1) give a_63 = 0 and a_64 + a_65 = 0. (S2) gives a_64(Y_4 − Y_5) = 0. So row 6 is zero.

**Lemma 38.2(a) [CHECKED].** e_i − e_i′ = w(c)Δ_2 has zero node sums, so w·p vanishes on at least eight nodes with degree ≤ 3.

**Theorem 38A, step 4 [CHECKED].** (168u³ − 112u² + 21u − 1)(12u − 5) has u³-coefficient −2184, not −2240, so C does not divide 126·D(2u).

**Proposition 38C(c) [CHECKED].**
- (y − 2u)(y²/4 + 5uy/4 − 13u²/6) = y³/4 + 3uy²/4 − 14u²y/3 + 13u³/3.
- Hence R(y)P(y) − Γ(y) = y³(3y² − 15uy + 20u²)/(24u).
- Row 7 minus row 6, with M_7 = y(u/2)(y − 2u)ρ_7, gives f̃(y) = λ(−y²/4 − 5uy/4 + 13u²/6).
- With λ = 3D(2u)/u³ this is (c).

**Not re-derived.** The lock counts of Lemma 38.3 beyond case (a) with deg U_3 = 3, which I recounted (2|T′| ≥ 5). Theorem 39A below does not use them.

**Comment on the start note.** Session 38 said the pair rule in (Z) "must come from 33A directly". Lemma 39.1 does that with a proof visible here.

## 3. Work

### 3.1 Standing facts, each re-derived

All in (α) with D(1).

- **(F1) [CHECKED].** κ_4 ∈ N_4 and κ_4(12) = 5b_12 ≠ 0, so N_4 = 𝒩 ⊕ ℝκ_4. Reason: tK(t) is orthogonal to cubics and K(0) = 25, so ∫Kp = p(0) for quartics p; and K(1) = 5.
- **(F2) [CHECKED].** Every w ∈ E_4 is φ(c) + d, with φ a polynomial of degree ≤ 4 and d ∈ D_4. For deg p ≤ 4, b·(w∘p(c)) = ∫φp.
- **(F3) [CHECKED].** q_3 = u²/(2x) ≠ 0 and q_4 = −2u²/x ≠ 0, from (S0), (S1) on row 4. δ ≠ 0, because Y_5 = −2u² makes row 5 equal to row 4.
- **(F4) three-node closure [CHECKED, from (E1)].** Let f be the first stage ≥ 6 with c_f ∉ {0, u, 2u}. It exists, because the quadrature needs five weighted node values and 0, u, 2u, 1 are four. Then ζ_f = 0, so Y_f = P(c_f) ≠ 0. So q is nonzero on the three node values u, 2u, c_f.
- **(F5) [CHECKED].** D_4 ∩ ℝ^Γ = 0 for every node group Γ ⊂ {3, …, 12}. An element of D_4 off stage 2 is f(c)q with f linear, and by (F4) it is nonzero on two node values unless f = 0.
- **(F6) Lemma 28.1 for Λ [CHECKED].** On stages 2..12 the annihilator of D_4 is span(b c^k, k ≤ 4) ⊕ 𝒩.
  - Dimension: 5 + 3 = 11 − 3.
  - Independence: a relation b∘w(c) + n = 0 paired with c·p(c), deg p ≤ 3, gives w = kD, and stage 12 gives k = 0.
  - Λ kills e_2, q, cq, so Λ = δU_Λ(c)∘b + n.
  - Pairing with c·p(c) gives ∫tU_Λp = τp(τ), and stage 12 gives U_Λ(1) = 0. So U_Λ = U = τ(1 − t)K_3(t, τ).
- **(F7) [CHECKED].** σ kills c^j for j ≤ 3, because q∘c^j has degree 3 + j ≤ 6. Also σ_1 = σ_2 = σ_12 = 0.
- **(F8) top identity [CHECKED].** With D(1), Δ_{r,i} = Σ_{l>i} b_l(c_l^{r−1} − 1)a_li + b_iG_r(c_i). For r = 2 the last term is b_i(1 − c_i)²/2.

### 3.2 The node-group rule

**Lemma 39.1 [PROOF].** Let Γ ⊂ {3, …, 12} be a set of stages with a common node y. Let w ∈ ℝ^Γ have ρ·w = 0 for all ρ ∈ 𝒩, and b·w = 0. Then w = 0.

*Proof.*
1. κ_4·w = K(y)(b·w) − w_1 = 0. By (F1), w is orthogonal to N_4, so w ∈ E_4.
2. By (F2), for deg p ≤ 4: ∫φp = b·(w∘p(c)) = p(y)(b·w) = 0. So φ = 0 and w ∈ D_4.
3. By (F5), w = 0. ∎

**Corollary [PROOF].** Suppose 𝒩 = {w(c)Δ_2}. Then:
- no three stages of {3, …, 12} share a node;
- two that share a node have (Δ_{2,i}, Δ_{2,i′}) not proportional to (b_i, b_i′).

In particular 2u ≠ 1, and at most one stage ≤ 11 has node 1.

*Proof.* On Γ the conditions are two linear equations: Δ_2·w = 0 and b·w = 0. ∎

### 3.3 Two node values force three

**Lemma 39.2 [PROOF, given dim N_5 = 2].** Let Δ_2 be nonzero on at least two node values. Then:
- (a) μ = ℓ(c)∘Δ_2 on all twelve stages, with deg ℓ ≤ 1;
- (b) stages 3, 4 and f are carriers;
- (c) 𝒩 = {w(c)Δ_2 : deg w ≤ 2};
- (d) ℓ(0)Δ_{2,1} = 0.

*Proof.*
(a) Δ_2, cΔ_2 and μ lie in N_5. For μ: b·(q∘v) = 0 for v ∈ E_5, since the degree is 8 and the interpretation is 0. Δ_2 and cΔ_2 are independent, and dim N_5 = 2.

(b) μ is nonzero at 3, 4, f by (F3), (F4).

(c) By (b), Δ_2, cΔ_2, c²Δ_2 are independent members of 𝒩, which has dimension 3.

(d) Stage 1 of (a), since μ_1 = 0. ∎

### 3.4 Theorem 39A

**Theorem 39A [PROOF, given 13A, dim N_5 = 2, (E1)].** In (α) with D(1) at 12 stages, let Δ_2 be nonzero on at least two node values. Then the node sums of Δ_2 do not all vanish.

*Proof.* Suppose all node sums vanish. Write σ_y, μ_y for node sums over the stages at node y.

1. *The twin group.* By Lemma 39.2(c) and the Corollary, the stages of {3..12} at node 2u are exactly 4 and 5, and 2u ≠ 1. Stage 4 is a carrier, so Δ_{2,5} = −Δ_{2,4} =: −d ≠ 0. Hence σ_{2u} = d(q_4 − q_5) = −dδ ≠ 0.

2. *Node sums of Λ∘q.* By (F6) and Lemma 39.2(c), Λ = δU(c)∘b + v(c)∘Δ_2 on stages 2..12, with deg v ≤ 2. Multiplying by q:

   δU(c)∘μ + v(c)∘σ = q_4q_5(e_4 − e_5) on stages 2..12.

   The right side has zero sum at every node. For μ:
   - at y ≠ 0, μ_y = ℓ(y)·(node sum of Δ_2) = 0;
   - at y = 0 the stages ≥ 2 give −ℓ(0)Δ_{2,1} = 0 by Lemma 39.2(d).

   Stage 1 adds nothing to σ_y. Therefore **v(y)σ_y = 0 for every node value y**.

3. *v ≡ 0.* If v ≢ 0, the σ_y are supported on at most two node values. By (F7), σ kills 1 and c, so all σ_y = 0, against step 1.

4. *Seven stages.* With v ≡ 0, Λ_i = δU(c_i)b_i = 0 for i ∈ {3, 6, …, 11}. So these seven stages have nodes in the root set R of U, and |R| ≤ 4. At the twin, Λ_5 = −q_4 ≠ 0 gives U(2u) ≠ 0, so 2u ∉ R.

5. *Count.* The σ_y live on {2u} ∪ R, at most five node values, and kill 1, c, c², c³. On four or fewer node values that forces σ = 0. So |R| = 4 and σ_y ≠ 0 at each y ∈ R. For y ∈ R:
   - a carrier with q ≠ 0 sits at y among the stages 3, 6, …, 11, because stages 1, 2, 12 contribute nothing to σ;
   - if y ≠ 0, the zero node sum of Δ_2 needs a second carrier at y, again among 3, 6, …, 11;
   - if y = 0, a carrier k with q_k ≠ 0 has ℓ(0) ≠ 0, so Δ_{2,1} = 0 by Lemma 39.2(d), and again a second carrier among 3, 6, …, 11 is needed.

   That is eight stages among seven. Contradiction. ∎

**Remarks.**
- The proof uses neither the lock nor any kernel identity. Step 2 is Lemma 6.3 read on node sums.
- Step 1 is where the twin matters: its two stages have opposite Δ_2 and different q.
- The mechanism is one the 13-stage sets cannot test: no known set has dim D_4 = 3.

**Corollary 39.3 [PROOF, given sessions 36–38].** Let Δ_2 meet at least two node values, and let ν be the number of node values of the stages 1, 3, …, 11.
- If ν ≤ 7, all node sums vanish (Vandermonde on moments 0..6): empty by 39A.
- If ν ≥ 8 with all node sums zero: empty by 39A.
- If ν = 9 with p ≠ 0: empty by 36A, 37A.
- If ν = 8 with p ≠ 0: empty by 37B, 38A, 38B, except (X1-67).

### 3.5 Branch (C)

**Proposition 39B [PROOF].** Let Δ_2 be nonzero on one node value λ only.

(a) By (F8), Δ_{2,m} = b_m(1 − c_m)²/2 ≠ 0, so λ = c_m. Δ_2 kills 1, so there is a second carrier j < m. Stages after m have Δ_2 = Δ_3 = Δ_4 = 0.

(b) μ meets three node values, so N_5 = span(Δ_2, μ). Δ_3 and Δ_2A lie in N_5. (Δ_2A)_i = 0 for i ≥ m, so αΔ_{2,m} + βμ_m = 0, and βμ_i = β_3μ_i = 0 for i > m.

(c) *Live case, (β, β_3) ≠ (0, 0).*
- q_i = 0 for i > m; in particular q_12 = 0.
- Then μ and c∘μ lie in 𝒩. They are independent of Δ_2, because f(c)μ meets two node values for f ≠ 0. So 𝒩 = span(Δ_2, μ, c∘μ).
- By (F6), Λ = b∘(δU(c) + g(c)q) + α_ΛΔ_2 with g linear. On a non-carrier i ≥ 3 other than 4, 5: δU(c_i) + g(c_i)q_i = 0.
- Lemma 39.1 on a node group Γ at y ≠ λ: the conditions are μ·w = 0 and b·w = 0. So |Γ| ≤ 2, and on a double node q_i ≠ q_i′. The closed form at both stages of a double node other than the twin gives g(y) = 0 and U(y) = 0.
- At λ there are three conditions, so |Γ| ≤ 3.
- With carriers {j, m} only: Δ_2·q = 0 gives q_j = q_m. Then w = (1, 1) satisfies Δ_2·w = 0, and μ·w = q_m(b·w). So Lemma 39.1 forces b_j + b_m ≠ 0.

(d) *Dead case, β = β_3 = 0.*
- α = 0 by (b), so Δ_2A = 0, that is Σ_{Car} Δ_{2,l}A_l = 0. Two carriers would have equal rows, so there are at least three.
- Δ_3 = α_3Δ_2, and stage m gives α_3 = 2(2 + λ)/3.
- Let i be the highest stage with node outside {1, λ}, and S = Σ_{l>i, c_l=λ} b_la_li. (F8) with Δ_{2,i} = Δ_{3,i} = 0 reads (λ − 1)S + b_i(1 − c_i)²/2 = 0 and (λ² − 1)S + b_i(1 − c_i)²(2 + c_i)/3 = 0. Eliminating S gives c_i = (3λ − 1)/2. ∎

**The live case and L-P1 [SKETCH].** In both leaves:
- N_5 is spanned by a concentrated Δ_2 and μ;
- 𝒩 = span(Δ_2, μ, cμ);
- off the carriers q = −δU/g;
- rows 3, 6, 7 are polynomial with (T6), where Corollary 7B applies.

So W(t) = xδU(t) + g(t)P(t) vanishes at every simple non-carrier polynomial stage. W(2u) = xδU(2u) ≠ 0, so W ≢ 0. Three such roots give det[U(n), P(n), nP(n)]_{n = u, c_6, c_7} = 0. I have not expanded this determinant. It is the first computation of session 40.

**Count for (C) live [a count, not a proof].**
- Unknowns: u, λ, g (2), Y_5, and the nodes c_6..c_11 minus the coincidences forced at λ.
- Equations: the closed form on each non-carrier (up to seven), (T6), the row-8 formula of 8D/29B, and the quadrature on the aggregated nodes.

I give no number until the position of λ is fixed.

## 4. Computations to run

**Script AO.**

*Purpose.* Exact check of the algebra used in section 3:
1. (F1): ∫K·t^k = δ_{k0} for k ≤ 4, K(0) = 25, K(1) = 5.
2. (F6): ∫t·U·t^k = τ^{k+1} for k ≤ 3, U(1) = 0, deg U ≤ 4, and K_3(τ, τ) has no real root, so U(τ) ≠ 0 for τ ∉ {0, 1}.
3. (F3): row 4 gives Y_4 = −2u² and a_43 = 4u; row 5 equals row 4 exactly at Y = −2u².
4. Step 5 of Theorem 39A: on five nodes the moment equations 0..3 have the null vector 1/Π′, all entries nonzero, and every 4 × 4 minor is a Vandermonde determinant.
5. (F8), and the second node (3λ − 1)/2 of 39B(d).
6. P vanishes only at 0 and 2u.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.*
- FAIL in part 1 or 2: Lemma 39.1 or the form of Λ falls.
- FAIL in part 3: step 1 of 39A loses δ ≠ 0 or q_4 ≠ 0.
- FAIL in part 4: step 5 falls.
- FAIL in part 5: 39B(d) is wrong.

*Not checked.* The logic of 39.1, 39.2 and 39A; 13A; dim N_5 = 2; sessions 36–38.

*Expected time.* Under one minute.

```python
import sympy as sp
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, tau, u, Y, lam, ci, S, bb = sp.symbols('t tau u Y lam ci S bb')

# ---- Part 1: (F1) K = 630 D reproduces evaluation at 0 on quartics
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
check('int_0^1 K t^k = delta_{k0} for k <= 4',
      all(sp.integrate(sp.expand(K*t**k), (t, 0, 1)) == (1 if k == 0 else 0)
          for k in range(5)))
check('K(0) = 25 and K(1) = 5', K.subs(t, 0) == 25 and K.subs(t, 1) == 5)

# ---- Part 2: (F6) U = tau (1-t) K3(t,tau)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
def K3(a_, b_):
    return sp.expand(sum(Gi[i, j]*a_**i*b_**j for i in range(4) for j in range(4)))
U = sp.expand(tau*(1 - t)*K3(t, tau))
check('int_0^1 t U t^k = tau^(k+1) for k <= 3',
      all(sp.expand(sp.integrate(sp.expand(t*U*t**k), (t, 0, 1)) - tau**(k + 1)) == 0
          for k in range(4)))
check('U(1) = 0 and deg_t U <= 4',
      sp.expand(U.subs(t, 1)) == 0 and sp.Poly(U, t).degree() <= 4)
Kd = sp.Poly(K3(tau, tau), tau)
print('K3(tau,tau) =', Kd.as_expr(), flush=True)
check('K3(tau,tau) has no real root (so U(tau) != 0 for tau not in {0,1})',
      Kd.count_roots() == 0)

# ---- Part 3: (F3) rows 4 and 5
a43, Y4 = sp.symbols('a43 Y4')
sol = sp.solve([a43*u - ((2*u)**2/2 - Y4),
                a43*u**2 - ((2*u)**3/3 - R(2, 3)*u*Y4)], [a43, Y4], dict=True)[0]
check('row 4: Y4 = -2u^2 and a43 = 4u',
      sp.simplify(sol[Y4] + 2*u**2) == 0 and sp.simplify(sol[a43] - 4*u) == 0)
a53 = 4*(u**2 - Y)/(3*u)
a54 = (Y + 2*u**2)/(6*u)
check('row 5 equals row 4 exactly at Y = -2u^2',
      sp.solve(sp.Eq(a54, 0), Y) == [-2*u**2]
      and sp.simplify(a53.subs(Y, -2*u**2) - 4*u) == 0)

# ---- Part 4: moments 0..3 on five nodes
ys = sp.symbols('y0:5')
V = sp.Matrix(4, 5, lambda k, j: ys[j]**k)
nv = sp.Matrix([1/sp.prod([ys[j] - ys[l] for l in range(5) if l != j])
                for j in range(5)])
check("moments 0..3 on five nodes: 1/Pi' is a null vector (all entries nonzero)",
      all(sp.cancel(sp.together(e)) == 0 for e in (V*nv)))
good = True
for j in range(5):
    cols = [l for l in range(5) if l != j]
    dj = sp.expand(V[:, cols].det())
    vd = sp.expand(sp.prod([ys[cols[b_]] - ys[cols[a_]]
                            for a_ in range(4) for b_ in range(a_ + 1, 4)]))
    good = good and sp.expand(dj - vd) == 0
check('every 4x4 minor is a Vandermonde determinant (rank 4 on distinct nodes)', good)

# ---- Part 5: top identity and the second node of 39B(d)
n = 4
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = sp.Symbol('a%d%d' % (i + 1, j + 1))
c = A*sp.ones(n, 1)
b = sp.Matrix(1, n, sp.symbols('b1:%d' % (n + 1)))
good = True
for i in range(n):
    d1 = sum(b[l]*A[l, i] for l in range(n)) - b[i]*(1 - c[i])
    d2 = sum(b[l]*c[l]*A[l, i] for l in range(n)) - b[i]*(1 - c[i]**2)/2
    top = sum(b[l]*(c[l] - 1)*A[l, i] for l in range(n)) + b[i]*(1 - c[i])**2/2
    good = good and sp.expand(d2 - top - d1) == 0
check('Delta_2 = sum b_l (c_l - 1) a_li + b_i (1 - c_i)^2/2 + Delta_1 (generic s = 4)',
      good)
e2 = (lam - 1)*S + bb*(1 - ci)**2/2
e3 = (lam**2 - 1)*S + bb*(1 - ci)**2*(2 + ci)/3
S0 = sp.solve(e2, S)[0]
res = sp.cancel(sp.together(e3.subs(S, S0)))
check('second node: residual = bb (1-ci)^2 (2 ci - 3 lam + 1)/6',
      sp.expand(res - bb*(1 - ci)**2*(2*ci - 3*lam + 1)/6) == 0)

# ---- Part 6: P vanishes only at 0 and 2u
Pp = sp.Poly(sp.expand(-t**2*(t - 2*u)), t)
check('P(t) = -t^2 (t - 2u)/(2u) vanishes only at 0 and 2u',
      set(sp.roots(Pp).keys()) == {sp.Integer(0), 2*u})

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 40, 2026-12-10 16:02, 16 min -->

## 1. STATE

**Headline.** Nothing was run. Two hand proofs close leaf L-P1 and the main part of branch (C) of L-α; both rest on earlier hand proofs listed under "Resting on what".

- **Theorem 40A: leaf L-P1 is empty.** With Appendix 4 ((P2) empty) and 27A–32A, the row M = 1, z = 0 has no member under D(1).
- **Theorem 40B: branch (C) live of L-α is empty unless all node sums of μ = b∘q vanish.**
- **Proposition 40C:** in the remaining live case (Z′), g ≡ 0; for λ ∉ {0, 2u} the stages 3, 6, …, 11 sit on the three roots of K_3(·, 2u) in the pattern 3 + 2 + 2, with K_3(u, 2u) = 0.

The tool is a **seven-node lock** (Lemma 40.1). When μ has nonzero node sums on exactly seven node values, three things follow:
- q is a cubic Q of the node there;
- the quadrature conditions force Q = c·K_3(·, 2u), and give B′(1 − 2u)K_3(1, 2u) = −126·D(2u);
- rows 3, 6, 7 with (T6) give K_3(1, 2u)·D(2u) = 0.

Together these need C(u) = D(2u) = 0, and the two polynomials are coprime. Session 39's quartic W is identically zero in this case, so its determinant test is not needed.

Notation: sessions 5–8, 28, 39. I write θ = 2u for the twin node, because τ is the defect in L-P1. D is the Radau quartic, C(u) = 168u³ − 112u² + 21u − 1, P(t) = −t²(t − 2u)/(2u), and K_3 is the reproducing kernel of the cubics in L²([0,1], t(1−t)dt).

**Established this session.**

- **Session 39 [CHECKED]:** Lemmas 39.1, 39.2, Theorem 39A (all five steps), Proposition 39B(b)–(d). One edge case is unaddressed, with no consequence for 39A (section 2).
- **Kernel facts (K1)–(K4) [PROOF; Script AP re-checks them exactly].**
  - (K1) A cubic orthogonal to quadratics for the weight t(1−t)(t−θ) is a multiple of K_3(·, θ).
  - (K2) ∫_0^1 t(t − θ)K_3(t, θ)dt = −126·D(θ).
  - (K3) K_3(1, θ) = 120·C(θ/2).
  - (K4) K_3(0, θ)(tD)′(θ) + D(0)K_3(θ, θ) + 5K_3(1, θ)D(θ) = 0. Session 35 stated this; its proof is not visible to me, so I prove it again.
- **Lemma 40.1 (seven-node lock) [PROOF].** Statement in 3.2.
- **Theorem 40A [PROOF, given the structure of leaf (P): 27B, 28A, 28C, 32A].** (P1) is empty.
- **Theorem 40B [PROOF, given 39B(c), 38.1(i), 7B, 8C].** In (α) with D(1), branch (C) live: all node sums of μ vanish.
- **Proposition 40C [PROOF].** In (C) live with all node sums of μ zero: g ≡ 0. If λ ∉ {0, 2u}:
  - Λ = δ·b∘U(c) on stages 2..12, and m = 11;
  - the seven stages 3, 6, …, 11 sit on the three real roots of K_3(·, 2u): three at λ, two at each of the others;
  - u is one of these roots.

**What this session changed.**

- Leaf L-P1 is closed. Seven leaves remain open: L-α, L-α3Z, L-W4, L-L2, L-K, L-M1m3 and L-F.
- L-α is now:
  - (X1-67), pending Script AN;
  - (C) live (Z′): the rigid shape of 40C, plus the residual positions λ ∈ {0, 2u};
  - (C) dead: Proposition 39B(d).

**Where 12 stages is used.** Only through the inputs: dim 𝒩 = 3, the twin, and q = 0 at the top stages, which puts μ on seven nodes. No known 13-stage set has a twin, so nothing here can be tested on them.

**Resting on what.**
- 40A: hand proofs 27B, 28A, 32A (T = {2, 11}, b_11 = −b_2, q = 0 off stages 3..10), 28C (rows 6, 7, (T6)), the (P1)/(P2) dichotomy, and (P2) empty (29A, 29B, Scripts AD–AF).
- 40B and 40C: 13A, 8A/31A, 39B, 38.1(i), 7B, 8C.
- Script AP checks the kernel identities, the coprimality and the end-to-end algebra. It does not check the logic.

**Agenda.**
- D2: in progress. L-α = (X1-67) + (C) live (Z′) + (C) dead.
- E: in progress. L-P1 settled as empty (hand proof). Open: L-α3Z, L-W4, L-L2, L-K, L-M1m3.
- F: unchanged.
- G: rewrite in sessions 51–52. Its table must now show the row M = 1, z = 0 as "empty: proof plus exact computation".

**Plan** (about 14 sessions after this one).
- 41: (C) live (Z′) and (C) dead.
- 42–45: L-W4 at level 5.
- 46–47: L-α3Z; try Lemma 40.1 there first, since it needs only rows and quadrature.
- 48–50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53–54: buffer, and (X1-67).

**Where session 41 should start.**
1. (Z′) with λ ∉ {0, 2u}. Lead [SKETCH]: if c_6 ≠ c_7 and neither is u, then u, c_6, c_7 are the three roots of K_3(·, θ). So K_3(θ, θ)/K_3(0, θ) = −(1 − θ/c_6)(1 − θ/c_7), and (T6) with (K4) gives K_3(1, θ)D(θ) = 0. A root of K_3(·, θ) at 1 would put three stages at node 1, so D(2u) = 0. Test this against K_3(u, 2u) = 0 (Script AP prints the resultant). The cases c_6 = u, c_7 = u and c_6 = c_7 go through q_6 = q_3, Corollary 7B and 38C.
2. (Z′) with λ = 2u (carriers among 4, 5, 11) and λ = 0.
3. (C) dead: at least three carriers with Σ Δ_{2,l}A_l = 0, and second node (3λ − 1)/2.

```json
{"session": 40, "item": "D2+E",
 "verdict": "Leaf L-P1 is empty, so row M=1, z=0 is empty under D(1) (hand proof, given 27A-32A and Scripts AD-AF); leaf L-alpha: branch (C) live is empty unless all node sums of b*q vanish. Tool: seven-node lock. If b*q has nonzero node sums on exactly seven node values then q is a cubic Q of the node there; the quadrature conditions applied to Q*r (deg r <= 5) leave only the nodes 0, 2u, 1, which forces Q = c K_3(.,2u) and b_12 (1-2u) K_3(1,2u) = -126 D(2u); polynomial rows 3, 6, 7 with (T6) and the kernel identity give K_3(1,2u) D(2u) = 0; so C(u) = D(2u) = 0, coprime polynomials. Kernel identity and the integral identity proved by hand. Remaining live case (all node sums of b*q zero): g = 0, and for lambda not in {0,2u} the stages 3,6..11 sit 3+2+2 on the three roots of K_3(.,2u) with K_3(u,2u) = 0. Left in L-alpha: this rigid shape, lambda in {0,2u}, (C) dead, and the pair (6,7). Session 39 re-derived, one unaddressed edge case (lambda = 0), no error in 39A. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) (Script AN pending), (C) live with all node sums of b*q zero (rigid 3+2+2 shape, Proposition 40C; lambda in {0,2u} residual) and (C) dead (39B(d))", "E": "in progress: L-P1 settled empty (Theorem 40A, hand proof; Script AP pending), so row M=1, z=0 is empty under D(1); open leaves L-alpha3Z, L-W4, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten in sessions 51-52 with L-P1 closed"},
 "next": "D2: (C) live with zero node sums (roots of K_3(.,2u), (T6), (K4)), then lambda in {0,2u}, then (C) dead; then L-W4",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 39A [CHECKED].**
- Step 1. With 𝒩 = {w(c)Δ_2}, Lemma 39.1 leaves two conditions on a node group, so no three stages of {3..12} share a node. The group at 2u is {4, 5}, and σ_{2u} = −Δ_{2,4}δ ≠ 0.
- Step 2. The node sums of Λ∘q vanish, and μ_y = ℓ(y)·(node sum of Δ_2) = 0; at y = 0 this uses ℓ(0)Δ_{2,1} = 0. So v(y)σ_y = 0.
- Step 3. σ kills 1 and c, so v ≡ 0.
- Steps 4–5. σ kills 1, …, c³ on at most five node values, so all five carry it. Each root of U then needs two carriers among the seven stages 3, 6, …, 11. For the root y = 1 the second carrier cannot be stage 12, so the count of eight stands.

**Lemma 39.1, Lemma 39.2, Proposition 39B(b)–(d) [CHECKED].** In particular q = 0 after m, 𝒩 = span(Δ_2, μ, cμ), and the elimination giving (3λ − 1)/2.

**Gap, minor, in 39B(c).** The clause "exactly two carriers j < m: q_j = q_m and b_j + b_m ≠ 0" assumes both carriers lie in {3..12}. If λ = 0, stage 1 may be a carrier. Then e_1 − e_m kills E_6, so q_m = 0, and the weight clause has no proof. 39A does not use this clause. Theorem 40B below treats λ = 0 separately.

**Session 39's start note.** The quartic W = xδU + gP has more than four roots in the spread case, so W ≡ 0 (3.4).

## 3. Work

### 3.1 Kernel facts

K_3(t, θ) is the cubic in t with ∫t(1−t)K_3(t, θ)p(t)dt = p(θ) for every cubic p. Write k_0 = K_3(·, 0) and k_1 = K_3(·, 1).

**(K1) [PROOF].** Let Q be a cubic with ∫t(1−t)(t−θ)Q·s = 0 for every quadratic s. For a cubic p write p = p(θ) + (t−θ)s. Then ∫t(1−t)Qp = p(θ)·∫t(1−t)Q. So Q represents a multiple of evaluation at θ, and Q = c·K_3(·, θ). K_3(·, θ) itself has the property, because (t−θ)s vanishes at θ.

**(K2) [PROOF].** D(1) = 1/126, so 1 − 126D(t) = (1−t)E(t) with E a cubic. The reproducing property gives E(θ) = ∫tK_3(t, θ)(1 − 126D(t))dt = ∫tK_3(t, θ)dt, because tD is orthogonal to cubics. Hence (1−θ)∫tK_3 = 1 − 126D(θ). Since t(t−θ) = (1−θ)t − t(1−t),

J(θ) := ∫t(t−θ)K_3(t, θ)dt = (1−θ)∫tK_3 − 1 = −126·D(θ).

**(K3) [PROOF].** k_1 is the cubic orthogonal to quadratics for the weight θ(1−θ)² with ∫θ(1−θ)k_1 = 1. For c(θ) = 21θ³ − 28θ² + (21/2)θ − 1 the three moments are zero:
- 21/105 − 28/60 + 21/60 − 1/12 = 0;
- 21/168 − 28/105 + 21/120 − 1/30 = 0;
- 21/252 − 28/168 + 1/10 − 1/60 = 0.

And ∫θ(1−θ)c = 21/30 − 28/20 + 7/8 − 1/6 = 1/120. So K_3(1, θ) = 120·c(θ) = 120·C(θ/2).

**(K4) [PROOF].**

*Step 1: (θ²k_0)′ = −5θk_1.* The left side over θ is the cubic 2k_0 + θk_0′. For a quadratic s, integration by parts gives ∫(1−θ)²s·(θ²k_0)′ = −∫θ²(1−θ)k_0·[(1−θ)s′ − 2s] = 0, because k_0 is orthogonal to quadratics for θ²(1−θ). So (θ²k_0)′/θ = γk_1. The constant is γ = ∫(1−θ)(θ²k_0)′ = ∫θ²k_0 = J(0) = −126D(0) = −5.

*Step 2.* Let p_3, p_4 be the orthogonal polynomials for t(1−t), and 𝒬 = span(p_3, p_4), the quartics orthogonal to quadratics.
- Evaluation at (0, 1) is injective on 𝒬: an element t(1−t)e with e quadratic is orthogonal to e, so e = 0.
- D ∈ 𝒬, since ∫t(1−t)D·s = ∫(tD)·(1−t)s = 0.
- Christoffel–Darboux: (z−θ)K_3(z, θ) = c·E_z(θ) with E_z = p_4(z)p_3 − p_3(z)p_4. So K_3(0, θ) = −cE_0/θ, K_3(1, θ) = cE_1/(1−θ), and K_3(θ, θ) = c(p_4′p_3 − p_4p_3′).

Put w = E_1(0) = −E_0(1) ≠ 0. A direct expansion gives E_0′E_1 − E_0E_1′ = −w(p_4′p_3 − p_4p_3′). From D(0) = 5D(1): D = D(1)·X/w with X = 5E_1 − E_0. Substituting, the left side of (K4) times w/(cD(1)) equals

−(E_0/θ)(X + θX′) − 5(E_0′E_1 − E_0E_1′) + 5E_1X/(1−θ) = −X·[(θE_0)′/θ − 5E_1/(1−θ)].

The bracket is −(1/c)[(θ²k_0)′/θ + 5k_1] = 0 by Step 1. ∎

Spot check at θ = 1: (tD)′(1) = 25/126, K_3(0, 1) = −120, K_3(1, 1) = 300, and −120·25 + 5·300 + 5·300 = 0.

**(K5) [PROOF].** C(u) and D(2u) have no common root. C is irreducible (Appendix 4). The only linear cofactor matching the leading and constant terms of 126·D(2u) is 12u − 5, and C·(12u − 5) has u³-coefficient −2184, not −2240.

### 3.2 The seven-node lock

**Lemma 40.1 [PROOF].** Take a 12-stage tableau of order 9 with b_12 ≠ 0 and c_12 = 1, and a vector q ∈ D_3. Put μ = b∘q and θ = 2u with u ≠ 0. Assume:

- (H1) The stages with q ≠ 0 have their nodes among seven distinct values, θ among them, and the node sums μ_y are not all zero.
- (H2) For the cubic Q of step 2 put β_y = Σ_{c_i=y} b_i(Q(y) − q_i). Then β_y = 0 for every node value y ∉ {0, θ, 1}, and β_1 = b_12Q(1).
- (H3) Stages 3, 6, 7 have pairwise distinct nodes u, c_6, c_7 with c_6c_7 ≠ 0, and q_i = Q(c_i) = ϰP(c_i) there with a constant ϰ ≠ 0. Relation (T6) holds: D(0)(1 − θ/c_6)(1 − θ/c_7) = (tD)′(θ).

Then there is no such tableau.

*Proof.*
1. μ kills c^k for k ≤ 5 (order conditions of degree ≤ 8). On seven nodes with product Π this gives μ_y = κ/Π′(y) with κ ≠ 0. So all seven node sums are nonzero.
2. μ kills q∘c^k for k ≤ 2. Put M_y = Σ_{c_i=y} μ_iq_i and h(y) = M_y/μ_y. Then Σ_y h(y)y^k/Π′(y) = 0 for k = 0, 1, 2. The sum Σ_y F(y)/Π′(y) is the t⁶-coefficient of F when deg F ≤ 6, so the interpolant Q of h has degree ≤ 3. So M_y = Q(y)μ_y, and q_i = Q(c_i) at a stage alone on its node.
3. *Lock.* For deg r ≤ 5 the quadrature conditions give ∫Qr = Σ_y Q(y)r(y)Σ_{c_i=y}b_i. Subtracting Σ_y μ_yr(y) = 0 and using (H2):

   ∫_0^1 Q·r dt = β_0 r(0) + β_θ r(θ) + b_12Q(1)r(1).

4. Take r = t(t−θ)(t−1)s with s quadratic: the right side is zero, so Q = c_Q·K_3(·, θ) by (K1). c_Q ≠ 0, because q_3 = ϰP(u) ≠ 0.
5. Take r = t(t−θ): by (K2), b_12(1−θ)K_3(1, θ) = −126·D(θ).
6. G = Q − ϰP is a cubic vanishing at u, c_6, c_7, so G = k(t−u)(t−c_6)(t−c_7). Since P(0) = P(θ) = 0:
   - c_QK_3(0, θ) = −k·u·c_6c_7;
   - c_QK_3(θ, θ) = k·u(θ−c_6)(θ−c_7).

   K_3(θ, θ) > 0, so k ≠ 0 and K_3(θ, θ)/K_3(0, θ) = −(1 − θ/c_6)(1 − θ/c_7). With (T6): D(0)K_3(θ, θ) + K_3(0, θ)(tD)′(θ) = 0. By (K4), K_3(1, θ)·D(θ) = 0.
7. If K_3(1, θ) = 0, step 5 gives D(θ) = 0. If D(θ) = 0, then θ ≠ 1, and step 5 with b_12 ≠ 0 gives K_3(1, θ) = 0. Either way C(u) = 0 by (K3) and D(2u) = 0, against (K5). ∎

### 3.3 Leaf L-P1

**Theorem 40A [PROOF, given 27B, 28A, 28C, 32A].** Leaf (P1) is empty.

*Proof.* The data of (P1), from the synthesis 3.5 and the STATEs of sessions 28 and 31:
- all b_i ≠ 0; T = {2, 11} at one node a, with b_11 = −b_2;
- q = Aτ vanishes at stages 1, 2, 11, 12;
- the node sums of μ are nonzero on the seven distinct nodes u, θ, c_6, …, c_10;
- Y = −(2/a)q equals P(c) at stages 3, 6, 7, and (T6) holds (28C).

(H1) holds. For (H2):
- stages 3, 6, …, 10 are alone on their nodes among the stages with q ≠ 0, so q_i = Q(c_i);
- stages 2 and 11 have q = 0 and b_2 + b_11 = 0, so they add nothing to any β_y;
- at node 1, stage 12 has q = 0, and a stage of 6..9 there would add 0; so β_1 = b_12Q(1).

For (H3): ϰ = −a/2, and c_6c_7 ≠ 0 because P(c_i) = Y_i ≠ 0. Lemma 40.1 applies. ∎

**Corollary 40.2 [given 27A–32A and Scripts AD, AE, AF].** Under D(1) the row M = 1, z = 0 of Fang's table is empty.

### 3.4 Branch (C) live of L-α

Setting: configuration (α), D(1), Δ_2 on one node value λ = c_m, live case of 39B(c). So q = 0 after stage m, and b_i ≠ 0 for i ≠ 2.

**Theorem 40B [PROOF, given 39B(c), 38.1(i), 7B, 8C].** In (C) live all node sums of μ vanish.

*Proof.* Suppose not. Then μ has nonzero sums on at least seven node values (moments 0..5). The stages with q ≠ 0 lie in {3, …, m}.

*Counting.* Δ_2 has at least two carriers, all at node λ.
- If two of them lie in {3, …, m}, these stages have at most (m − 2) − 2 ≤ 7 node values.
- Otherwise λ = 0 and the carriers are stages 1 and m. Then e_1 − e_m kills E_6, so q_m = 0, and again at most seven node values remain.

So m = 11, and u, θ, c_6, …, c_10 are pairwise distinct. Stage 11 is in one of three positions:
- (i) it shares the node λ ∉ {0, θ} with exactly one stage j ∈ {3, 6, …, 10};
- (ii) λ = θ;
- (iii) λ = 0.

(H1) holds.

*(H2).*
- A stage of {3, 6, …, 10} alone on its node has q_i = Q(c_i).
- Stage 2 has b_2 = 0.
- In (i) the carriers are exactly j and 11, with Δ_{2,j} = −Δ_{2,11}. Δ_2·q = 0 gives q_j = q_11, so Q(λ) = q_j and β_λ = 0.
- In (ii) and (iii) the node λ is one of the exempt nodes 0, θ.
- At node 1 there is stage 12 with q = 0, and at most one stage ≤ 10, alone on its node among the stages with q ≠ 0. So β_1 = b_12Q(1).

*(H3).*
- Row 6 is polynomial, because (E1) with ζ_6 = 0 and c_6 ≠ θ gives ρ_6 = 0.
- c_6 ≠ 0 by 38.1(i): a stage 6 at node 0 is a zero row.
- Row 7 is polynomial by Corollary 7B, because c_7 ∉ {c_6, θ}.
- c_7 ≠ 0 by 38.1(i).
- q_i = Q(c_i) at i = 3, 6, 7: such a stage is alone on its node, or it is j in (i). A stage j at node 0 has j ≥ 8.
- (T6) is Theorem 8C, and ϰ = 1/x.

Lemma 40.1 gives the contradiction. ∎

**Remark [PROOF].** In the excluded situation δU + gQ vanishes on at least five nodes, so δU ≡ −gQ and g ∝ (1 − t). This is the form "U = −fQ" that session 34 named as a lead.

**Proposition 40C [PROOF].** In (C) live let all node sums of μ vanish. Call this case (Z′).

(a) g ≡ 0.

(b) If λ ∉ {0, 2u}: Λ = δ·b∘U(c) on stages 2..12; m = 11; the stages 3, 6, …, 11 lie on the three real roots of K_3(·, 2u), three at λ and two at each of the other roots; K_3(u, 2u) = 0.

*Proof.*
(a) By 39B(c), Λ∘q = δU(c)μ + g(c)(μ∘q) + α_Λ(Δ_2∘q) on stages 2..12. The left side is q_4q_5(e_4 − e_5), with zero node sums. The node sums of μ vanish. Δ_2∘q sits on λ with total Δ_2·q = 0. So g(y)M_y = 0 at every node, with M_y the node sum of μ∘q.

Let y ≠ λ carry a stage with q ≠ 0. By 39B(c) its group has at most two stages, with different q. μ_y = 0 makes it exactly two stages i, i′ with q ≠ 0, and M_y = b_iq_i(q_i − q_i′) ≠ 0. So g(y) = 0. The nodes u, 2u and c_f carry q ≠ 0, and at most one of them is λ. So the linear g has two roots.

(b) By (a), Λ = δb∘U(c) + α_ΛΔ_2.
- *U(λ) = 0 and α_Λ = 0.* Suppose U(λ) ≠ 0. Then Δ_{2,i} = κ′b_i with κ′ ≠ 0 on the group Γ_λ ⊂ {3..11}. Lemma 39.1 leaves only the two conditions b·w = 0 and μ·w = 0 on ℝ^{Γ_λ}. That excludes |Γ_λ| = 3, and for |Γ_λ| = 2 it contradicts q_j = q_m. So U(λ) = 0, and then α_Λ = 0.
- So U(c_i) = 0 for i ∈ {3, 6, …, 11}, while U(2u) ≠ 0 because Λ_5 ≠ 0.
- μ∘q kills 1, c, c², and M_{2u} ≠ 0, so M_y ≠ 0 on at least three further node values. Each of these is a root of U.
- Node 1 is not among them: it would need two stages with q ≠ 0 besides stage 12.
- So they are the three roots of K_3(·, 2u). λ is a root of U other than 1, so it is one of the three.
- M_λ ≠ 0 needs |Γ_λ| = 3: for two stages, q_j = q_m and b_j + b_m ≠ 0 give q = 0 on Γ_λ.
- The other two roots carry two stages each. The total is seven, which is all of 3, 6, …, 11. Stage 3 sits at u. ∎

## 4. Computations to run

**Script AP.**

*Purpose.* Exact check of (K1)–(K5), the equivalence of the two forms of (T6), the end-to-end algebra of step 6 of Lemma 40.1, and the divided-difference facts of steps 1–3. It also prints two resultants for session 41's lead.

*Confirming outcome.* ALL PASS. The INFO lines are data for session 41, not tests.

*Refuting outcomes.*
- FAIL in (K1), (K2), (K4) or (K5): Lemma 40.1 falls, and with it 40A and 40B.
- FAIL in the end-to-end line: step 6 is wrong.

*Not checked.* The hypotheses (H1)–(H3) in the two leaves, and the earlier hand proofs behind them.

*Expected time.* Under one minute.

```python
import sympy as sp, random
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, s, u, c6, c7 = sp.symbols('t s u c6 c7')
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def C(z): return 168*z**3 - 112*z**2 + 21*z - 1
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
def K3(a, b):
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
def I01(f): return sp.integrate(sp.expand(f), (t, 0, 1))
K = K3(t, s)

# ---- (K1)
check('reproducing: int t(1-t) K3(t,s) t^k = s^k, k <= 3',
      all(sp.expand(I01(t*(1 - t)*K*t**k) - s**k) == 0 for k in range(4)))
Mq = sp.Matrix(3, 4, lambda k, j: I01(t*(1 - t)*(t - s)*t**(j + k)))
kv = sp.Matrix([K.coeff(t, j) for j in range(4)])
check('(K1) K3(.,s) is orthogonal to quadratics for t(1-t)(t-s)',
      all(sp.expand(e) == 0 for e in Mq*kv))
minors = [sp.expand(Mq[:, [l for l in range(4) if l != j]].det()) for j in range(4)]
g = sp.gcd_list(minors)
check('(K1) the four 3x3 minors have constant gcd (rank 3 for every s)',
      sp.Poly(g, s).degree() == 0 and g != 0)

# ---- (K2)
m1 = I01(t*K)
check('(1-s) int t K3 = 1 - 126 D(s)', sp.expand((1 - s)*m1 - 1 + 126*D(s)) == 0)
check('(K2) int t(t-s) K3(t,s) dt = -126 D(s)',
      sp.expand(I01(t*(t - s)*K) + 126*D(s)) == 0)

# ---- (K3), Step 1, (K4)
check('(K3) K3(1,s) = 120 C(s/2)', sp.expand(K3(1, s) - 120*C(s/2)) == 0)
check("Step 1: d/ds [s^2 K3(s,0)] = -5 s K3(s,1)",
      sp.expand(sp.diff(s**2*K3(s, 0), s) + 5*s*K3(s, 1)) == 0)
tDp = sp.diff(s*D(s), s)
check("(K4) K3(0,s)(tD)'(s) + D(0)K3(s,s) + 5 K3(1,s)D(s) = 0",
      sp.expand(K3(0, s)*tDp + D(0)*K3(s, s) + 5*K3(1, s)*D(s)) == 0)
check('K3(s,s) has no real root', sp.Poly(K3(s, s), s).count_roots() == 0)

# ---- (K5)
res = sp.resultant(C(u), sp.expand(126*D(2*u)), u)
print('resultant(C(u), 126 D(2u)) =', res, flush=True)
check('(K5) C(u) and D(2u) are coprime', res != 0)
check('D(1) = 1/126 and D(0) = 5/126', D(1) == R(1, 126) and D(0) == R(5, 126))

# ---- (T6): two forms
th = 2*u
T6a = (th - c6 - c7) - 2*c6*c7*(63*th**3 - 112*th**2 + 63*th - 12)
T6b = D(0)*(c6 - th)*(c7 - th) - c6*c7*tDp.subs(s, th)
check('(T6): the two forms agree up to the factor 5*theta/126',
      sp.expand(R(5, 126)*th*T6a - T6b) == 0)

# ---- end-to-end: rows 3, 6, 7 with Q = const*K3 and (T6)
P = -t**2*(t - th)/(2*u)
Gc = sp.expand(sp.together(P.subs(t, u)*K3(t, th) - K3(u, th)*P))
q2, rem = sp.div(sp.Poly(Gc, t), sp.Poly(t - u, t))
check('the cubic P(u)K3(t,2u) - K3(u,2u)P(t) vanishes at t = u', rem.is_zero)
T = D(0)*q2.eval(th) - q2.eval(0)*tDp.subs(s, th)
check('end-to-end: (T6) on its roots c6, c7 equals -300 u C(u) D(2u)',
      sp.cancel(sp.together(T + 300*u*C(u)*D(th))) == 0)

# ---- divided differences on seven nodes (steps 1-3 of Lemma 40.1)
random.seed(40)
done = 0
good = True
while done < 5:
    ys = [R(random.randint(-30, 30), random.randint(1, 9)) for _ in range(7)]
    if len(set(ys)) < 7:
        continue
    Qc = [R(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)]
    Qf = lambda z: sum(Qc[k]*z**k for k in range(4))
    if any(Qf(y) == 0 for y in ys):
        continue
    dP = [sp.prod([ys[j] - ys[l] for l in range(7) if l != j]) for j in range(7)]
    good = good and all(sum(ys[j]**k/dP[j] for j in range(7)) == 0 for k in range(6))
    good = good and all(sum(Qf(ys[j])*ys[j]**k/dP[j] for j in range(7)) == 0
                        for k in range(3))
    V = sp.Matrix(3, 7, lambda k, j: ys[j]**k/dP[j])
    good = good and V.rank() == 3
    rc = [R(random.randint(-9, 9)) for _ in range(6)]
    rf = lambda z: sum(rc[k]*z**k for k in range(6))
    lockv = sum((1/(Qf(ys[j])*dP[j]))*Qf(ys[j])*rf(ys[j]) for j in range(1, 7)) \
            + rf(ys[0])/dP[0]
    good = good and lockv == 0
    done += 1
check('seven nodes: moments 0..5 of 1/Pi vanish; cubic values fill the kernel '
      '(dim 4 = 7 - 3); lock sum', good)

# ---- INFO for session 41 (not tests)
K6 = sp.factor(K3(u, 2*u))
print('INFO  K3(u,2u) =', K6, flush=True)
print('INFO  real roots of K3(u,2u):',
      [sp.N(r_, 12) for r_ in sp.Poly(K3(u, 2*u), u).real_roots()], flush=True)
print('INFO  resultant(K3(u,2u), 189u^3-196u^2+63u-6) =',
      sp.resultant(K3(u, 2*u), 189*u**3 - 196*u**2 + 63*u - 6, u), flush=True)
print('INFO  resultant(K3(u,2u), 126 D(2u)) =',
      sp.resultant(K3(u, 2*u), sp.expand(126*D(2*u)), u), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 41, 2026-12-10 16:17, 15 min -->

## 1. STATE

**Headline.** Nothing was run. Branch (C) of leaf L-α is empty except one sharply framed residual (C†).

- **Theorem 41A.** In (α) with D(1) and Δ_2 on one node value λ = c_m: if q vanishes at every stage after m, there is no tableau. This covers all of "(C) live", including the positions λ ∈ {0, 2u} that session 40 left open, and the part of "(C) dead" with q = 0 after m.
- **Proposition 41B.** The residual (C†) is: some stage after m (at node 1) has q ≠ 0. Then Δ_2A = 0, Δ_3 = (2(2+λ)/3)·Δ_2, and the highest stage off {λ, 1} has node (3λ − 1)/2.

The proof of 41A is uniform in λ and has two cases.
- **Case A (c_6 ≠ c_7).** u, c_6, c_7 are the three roots of K_3(·, θ), with θ = 2u. Then (T6) and (K4) give K_3(1, θ)·D(θ) = 0. The quadrature identity b_12(1 − θ)K_3(1, θ) = −126·D(θ) gives K_3(1, θ)·D(θ) ≠ 0. This is a complete hand proof.
- **Case B (c_6 = c_7 = w).** The system is K_3(u, 2u) = K_3(w, 2u) = 0 with 8u⁴D(w) = D(2u)w²(3w² − 15uw + 20u²). It is the (P2) system of sessions 29–30. Appendix 4's table for Script AF shows the third equation fails at both real roots u ≈ 0.29818, 0.80904 of K_3(u, 2u). I re-computed two of its four entries by hand (+6.69e−4 and −6.42e−4). I cannot see the code of AE and AF, so Script AQ redoes the test as an exact gcd.

**Established this session.**

- **Session 40 [CHECKED]:** Lemma 40.1 (all seven steps), (K2), (K3), (K5), Theorems 40A, 40B, Proposition 40C; (K4) spot-checked at θ = 1/2. No error. One observation: 40B and 40C use "live" only through "q = 0 after m".
- **Rows re-derived by hand [CHECKED]:** (E1) and (E2) for row 7; the constants of d_4; λ_8 = −3D(2u)/u³ of 8B; relation (T6); the pair equation of 29B(d), called (Q) below; (R5) at rows 4 and 5.
- **Lemma 41.1 [PROOF, rows only].** In (α), a row i ≥ 6 with a_ij = 0 for j ≥ 6 and c_i ≠ 2u is unique: it has Y_i = P(c_i), it is the zero row at node 0, and it is row 3 at node u. Hence:
  - c_6 ∉ {0, u};
  - if c_6 ≠ 2u and c_7 ∉ {c_6, 2u}, then a_76 = 0 and c_7 ∉ {0, u};
  - if c_7 = c_6 ≠ 2u, then a_76 ≠ 0, ρ_7 ≠ 0 and (Q) holds.
- **Lemma 41.2 [PROOF, rows only].** f̃(2u) = −4D(2u)/u, and Φ(t) = tD − f̃P + (3D(2u)/u³)Γ = t(t − u)(t − 2u)L(t), with L(0) = D(0)/(2u²) and L(2u) = (tD)′(2u)/(2u²). (T6) says that the roots of L are c_6 and c_7.
- **Theorem 41A [PROOF, given 13A, 8A/31A, 33A, 28.1, 40B, and the exact computation of Case B].**
- **Proposition 41B [PROOF].**
- **Reality [PROOF].** K_3(u, 2u) > 0 for u ≤ 0 and for u ≥ 1, so its real roots lie in (0, 1). Jacobi form: K_3(t, s) = 6 + 30zz′ + (21/4)(5z² − 1)(5z′² − 1) + (45/4)(7z³ − 3z)(7z′³ − 3z′), with z = 2t − 1 and z′ = 2s − 1.

**What this session changed.** L-α is now two residuals:
- (X1-67): Δ_2 spread, stages 6 and 7 sharing a node (Script AN pending);
- (C†): Δ_2 on one node, Δ_2A = 0, a_{j,2} ≠ 0 at a node-1 stage j.

**Where 12 stages is used.** Only through the inputs: dim 𝒩 = 3, the twin, and the 2-dimensional N_5.

**Resting on what.**
- Hand proofs: 13A, 8A/31A (dim D_5 = 5, cD(c) ∈ D_5), 5C ((R5)), 33A (node-group rank), 28.1, 40B.
- 39B(c) is not visible to me. I re-proved every fact of it that I use (3.2).
- Case B rests on Appendix 4's AF table, or on Script AQ.

**Agenda.**
- D2: in progress, L-α = (X1-67) + (C†).
- E: L-P1 closed in session 40; open leaves L-α3Z, L-W4, L-L2, L-K, L-M1m3.
- F: unchanged.
- G: sessions 51–52.

**Plan** (13 sessions after this one).
- 42: (C†), one session only.
- 43–46: L-W4 at level 5.
- 47–48: L-α3Z; Lemmas 40.1, 41.1 and 41.2 are rows-and-quadrature and should transfer.
- 49–50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53–54: buffer, and (X1-67) with AN's output.

**Where session 42 should start: (C†).**
1. 𝒩 contains Δ_2, (c − 1)μ, Δ_4 and μA; its dimension is 3. By 41B, Δ_4 is nonzero at k_1, the highest stage off {λ, 1}. Decide whether 𝒩 = span(Δ_2, (c − 1)μ, Δ_4). If every row of 𝒩 vanishes on the node-1 group, 33A gives m = 11 and q_12 ≠ 0.
2. Λ = δ·b∘U(c) + n with n ∈ 𝒩 and U = θ(1 − t)K_3(t, θ); this needs only n_12 = 0. Take node sums of Λ∘q as in 40C(a).
3. Δ_2A = 0 on columns j ≥ j′, the second-highest carrier, gives a_mj = 0. Combine with the column identity at k_1, where c_{k_1} = (3λ − 1)/2, and with Lemma 41.1 for rows 6 and 7.

```json
{"session": 41, "item": "D2",
 "verdict": "Leaf L-alpha: branch (C) (Delta_2 on one node value lambda = c_m) is empty whenever q = A e_2 vanishes after stage m; this covers all of (C) live, including lambda in {0,2u}, and part of (C) dead. Hand proof, uniform in lambda: zero node sums of b*q (40B) put stages 3,6..11 on {lambda} and the roots of K_3(.,2u); if c_6 != c_7 then u, c_6, c_7 are the three roots, (T6) with the kernel identity gives K_3(1,2u) D(2u) = 0, while quadrature gives b_12 (1-2u) K_3(1,2u) = -126 D(2u) with K_3(1,2u) != 0; if c_6 = c_7 = w the system K_3(u,2u) = K_3(w,2u) = 0, 8u^4 D(w) = D(2u) w^2 (3w^2-15uw+20u^2) is the (P2) system, empty by Appendix 4's AF table (two entries re-computed by hand; Script AQ re-checks by exact gcd). Rows-only lemma: a row supported on columns 1..5 is unique at its node (zero row at node 0, row 3 at node u), so c_6 is not in {0,u}. (E1), (E2), (T6), 29B(d) re-derived by hand. Residual (C-dagger): Delta_2 A = 0 with q != 0 at a node-1 stage; then Delta_3 = (2(2+lambda)/3) Delta_2 and second node (3 lambda - 1)/2. Left in L-alpha: (C-dagger) and the spread pair (6,7) (Script AN). Session 40 re-derived, no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) (spread Delta_2, stages 6,7 sharing a node; Script AN pending) and (C-dagger) (Delta_2 on one node, Delta_2 A = 0, q != 0 at a node-1 stage; Proposition 41B)", "E": "in progress: L-P1 empty (Theorem 40A; Script AP pending); open leaves L-alpha3Z, L-W4, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten in sessions 51-52"},
 "next": "D2: (C-dagger), one session; then L-W4 at level 5",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 40.1 [CHECKED].**
- Steps 1–2: divided differences on seven nodes.
- Step 3: the sum over nodes must include nodes where q ≡ 0. (H2) covers them, and in 40A the pair {2, 11} contributes b_2 + b_11 = 0.
- Step 4 uses (K1), step 5 uses (K2).
- Step 6: re-derived, including (T6) from scratch (Lemma 41.2 below).
- Step 7 and (K5): the u³-coefficient of C·(12u − 5) is −1344 − 840 = −2184 ≠ −2240.

**(K2), (K3) [CHECKED].** I recomputed the three moments of 21θ³ − 28θ² + (21/2)θ − 1 and its normalisation 1/120. The Jacobi form gives K_3(1, 1) = 300 and K_3(0, 1) = −120.

**(K4) [CHECKED at one more point].** At θ = 1/2: K_3(0, ½) = K_3(1, ½) = −15, K_3(½, ½) = 45/4, D(½) = 0.002976, (tD)′(½) = 0.014881. The sum is −0.22321 + 0.44643 − 0.22321 = 0 to five digits. I did not redo the general proof; Script AP tests it.

**Theorems 40A, 40B, Proposition 40C [CHECKED].** In 40B the count, the three positions of stage 11 and (H2), (H3) stand. In 40C(a) the argument needs two nodes ≠ λ carrying q ≠ 0; among u, 2u, c_f at most one is λ, so it holds for every λ.

**Observation (no error).** 40B and 40C use "live" only through "q = 0 after m". Section 3.2 makes this explicit, and it enlarges what they exclude.

## 3. Work

Setting: configuration (α), D(1). x = c_2, u = c_3, θ = 2u = c_4 = c_5, Y_i = x·q_i, q = Ae_2, μ = b∘q. Y_3 = u²/2, Y_4 = −2u², δ = q_5 − q_4 ≠ 0. P, π, Γ as in sessions 7–8, and ρ_i = Y_i − P(c_i).

### 3.1 Rows

**Row relations [CHECKED].** On every stage i ≥ 3:
- (R1) Ac = c²/2.
- (R2) Ac² = c³/3 + (x² − 2xu/3)q.
- (R3) Ac³ = c⁴/4 + (x³ − xu² + xuc/2)q. The constants come from stages 3 and 4: γ + εu = x³ − xu²/2 and γ + 2εu = x³.
- (R4) Aq = (u − c)q.
- (R5) of 5C. I verified it by hand at rows 4 and 5.

**(E1), (E2) for a row with one entry a_6 beyond column 5 [CHECKED].** Let the row have node c, entries Y/x, a_3, a_4, a_5 and a_6 at node w = c_6, with Y_6 = P(w). Put s = a_4 + a_5. Then (R1)–(R3) read

- ua_3 + 2us = c²/2 − Y − wa_6,
- u²a_3 + 4u²s = c³/3 − (2u/3)Y − w²a_6,
- u³a_3 + 8u³s = c⁴/4 + (uc/2 − u²)Y − w³a_6.

The third left side is 3u times the second minus 2u² times the first. That gives

(E1) (u/2)(c − 2u)(Y − P(c)) = a_6·π(w).

Substituting a_3, s and (R4) into (R5), all terms collect to −2u(c − 2u)(c + 4u)(Y − P(c)) + 4a_6π(w)(w + 4u) = 0. With (E1) this is

(E2) a_6·π(w)·(w − c) = 0.

**Lemma 41.1 [PROOF].**

*Uniqueness.* Take a_6 = 0 and c ≠ 2u. (E1) gives Y = P(c). The first two equations give a_3 and s, since u ≠ 0. (R4) with a_4 + a_5 = s and δ ≠ 0 gives a_5. The row sum gives a_1.

*Node 0.* Y = 0, a_3 = s = 0, a_5 = 0: the zero row, equal to row 1.

*Node u.* Y = u²/2. u²a_3 = u·u² − u³/3 − (4u/3)(u²/2) = 0 and 2u²s = u³/3 − u³/2 + u³/6 = 0. (R4) gives a_4q_4 + a_5q_5 = 0, so a_4 = a_5 = 0. The row is row 3.

Equal rows are impossible (Fang's Lemma 6; Butcher's bound). Row 6 has no entry beyond column 5, so c_6 ∉ {0, u}, and Y_6 = P(c_6) if c_6 ≠ 2u.

*Row 7, with c_6 ∉ {0, u, 2u} and c_7 ≠ 2u.*
- If c_7 ≠ c_6: (E2) gives a_76 = 0, so row 7 is of the unique type, Y_7 = P(c_7) and c_7 ∉ {0, u}.
- If c_7 = c_6 = w: a_76 = 0 would make row 7 equal to row 6. So a_76 ≠ 0, and (E1) gives ρ_7 ≠ 0. ∎

**Lemma 41.2 [PROOF].** By 8A/31A, cD(c) ∈ D_5 = span(e_2, q, cq, c²q, g) with g = A(cq). So on stages ≠ 2, c_iD(c_i) = f̃(c_i)Y_i + λ_8·x·g_i, with f̃ quadratic.

*The twin.* x·g_4 = 2u⁴ and x·g_5 = −(2u²/3)(u² + 2Y_5). Subtracting the two twin equations gives f̃(θ) = (4u²/3)λ_8. Stage 4 then gives λ_8 = −3D(θ)/u³ and f̃(θ) = −4D(θ)/u.

*A row of the unique type at node t.* Here x·g = Γ(t), computed from the formulas above. So Φ(t) := tD(t) − f̃(t)P(t) + (3D(θ)/u³)Γ(t) vanishes at t.
- Φ(0) = 0 and Φ(u) = 0 (stage 3).
- Φ(θ) = 2uD(θ) − 2uD(θ) = 0, because Γ(θ) = −2u⁴/3.
- Φ′(θ) = (tD)′(θ) − 8D(θ) + 8D(θ) = (tD)′(θ), because P′(θ) = −2u and Γ′(θ) = 8u³/3.
- (Φ/t)(0) = D(0).

So Φ = t(t − u)(t − θ)L with deg L ≤ 2, L(0) = D(0)/(2u²) and L(θ) = (tD)′(θ)/(2u²).

*(T6).* If rows 6 and 7 are of the unique type at distinct nodes outside {0, u, θ}, then L = L(0)(1 − t/c_6)(1 − t/c_7), and evaluating at θ gives (T6).

*(Q).* Let c_7 = c_6 = w. With (E1), x·g_7 = Γ(w) + ρ_7h(w), where h(t) = −t²/4 − 5ut/4 + 13u²/6. Subtracting the equations of stages 6 and 7 and dividing by ρ_7 ≠ 0 gives f̃(w) = (3D(θ)/u³)h(w). Stage 6 then gives wD(w) = (3D(θ)/u³)(hP − Γ)(w) = D(θ)w³(3w² − 15uw + 20u²)/(8u⁴). So

(Q) 8u⁴D(w) = D(2u)·w²(3w² − 15uw + 20u²). ∎

### 3.2 Branch (C): the facts used

Let Δ_2 sit on one node value λ. Let m be the last stage with node ≠ 1. By the top identity Δ_{2,m} = b_m(1 − λ)²/2 ≠ 0, so λ = c_m. Assume **(H): q_j = 0 for every j > m.** All of the following are [PROOF] given the cited inputs.

- **(F0)** N_5 = span(Δ_2, μ), by 8A. Under (H), μ_12 = 0, so 𝒩 = span(Δ_2, μ, cμ): μ meets the three node values u, θ, c_f and Δ_2 meets one, so the three rows are independent, and dim 𝒩 = 3 by 13A.
- **(F1)** Λ = q_5e_4 − q_4e_5 = δ·b∘U(c) + g(c)μ + α_ΛΔ_2 on stages 2..12, with deg g ≤ 1 (Lemma 28.1). U = θ(1 − t)K_3(t, θ): testing on c·r(c) with r cubic gives ∫tUr = θr(θ), and stage 12 gives U(1) = 0.
- **(F2)** (33A) A node group Γ ⊂ {3..12} at a node y ≠ λ has at most two stages, and two stages have different q, because N_4 restricted to Γ is spanned by b and μ. With zero node sums of μ, a group is either a pair with both q ≠ 0 and M_y := Σμ_iq_i ≠ 0, or one stage with q = 0. The group at node 1 is {12}.
- **(F3)** (40B) Under (H) all node sums of μ vanish. (40C(a)) Then g ≡ 0.
- **(F4)** So U(c_i) = 0 for every i ∈ {3, 6, …, 11} with c_i ≠ λ, and c_i ≠ 1. Such a stage lies on a root of K_3(·, θ).
- **(F5)** If λ ∉ {0, θ} then K_3(λ, θ) = 0. Otherwise Δ_2 = κ′b on Γ_λ with κ′ ≠ 0; a group of three is against 33A; a group of two has b_j + b_m = 0 and q_j = q_m, against 33A; a single carrier needs stage 1, so λ = 0.
- **(F6)** No stage other than 4, 5 sits at θ unless λ = θ; then Γ_θ = {4, 5, m} with m ≥ 8.

### 3.3 Theorem 41A

**Theorem 41A.** In (α) with D(1), branch (C), hypothesis (H): no tableau exists.

*Proof.* By (F6) and Lemma 41.1, c_6 ∉ {0, u, θ}, and Y_6 = P(c_6) ≠ 0. If c_6 ≠ λ, (F4) puts c_6 on a root of K_3(·, θ). If c_6 = λ, then λ ∉ {0, θ} and (F5) does the same. The same argument gives K_3(u, θ) = 0.

By (F4)–(F6) every weighted stage has its node in {0, θ, 1} ∪ {roots of K_3(·, θ)}. Applying quadrature to t(t − θ)K_3(t, θ), of degree 5, and (K2):

(★) b_12(1 − θ)K_3(1, θ) = −126·D(θ).

**Case A: c_7 ≠ c_6.** By Lemma 41.1, row 7 is of the unique type, c_7 ∉ {0, u, θ} and Y_7 ≠ 0. As for stage 6, c_7 is a root of K_3(·, θ). So K_3(t, θ) = k(t − u)(t − c_6)(t − c_7) with k ≠ 0, and none of the three roots is 1. Hence K_3(1, θ) ≠ 0 and K_3(0, θ) ≠ 0, and K_3(θ, θ)/K_3(0, θ) = −(1 − θ/c_6)(1 − θ/c_7). With (T6): D(0)K_3(θ, θ) + K_3(0, θ)(tD)′(θ) = 0. By (K4), K_3(1, θ)D(θ) = 0, so D(θ) = 0. Then (★) gives θ = 1, but D(1) = 1/126. Contradiction.

**Case B: c_7 = c_6 = w.** Then w ∉ {0, u, θ}, K_3(u, 2u) = K_3(w, 2u) = 0, and (Q) holds by Lemma 41.1.

- u is real, and K_3(u, 2u) > 0 for u ≤ 0 and for u ≥ 1. In the Jacobi form with z = 2u − 1 and z′ = 4u − 1, all four terms are positive when z, z′ ≤ −1, and when z ≥ 1, z′ ≥ 3. So 0 < u < 1.
- **[NEEDS COMPUTATION, reported in Appendix 4]** K_3(u, 2u) is, up to a constant, session 30's sextic Q6. Its roots in (0, 1) are u ≈ 0.29818 and 0.80904. I located sign changes in (0.25, 0.30) and (0.80, 0.81), and K_3(0.08022, 0.59636) ≈ 0.001.
- At these u the other two roots x of K_3(·, 2u) have E(u, x) := 8u⁴D(x) − D(2u)x²(3x² − 15ux + 20u²) equal to +6.69e−4, −6.42e−4, and −0.318, −1.928 (AF's table). I recomputed the first two by hand: 0.000702 − 0.000033 and −0.000228 − 0.000415.

So (Q) fails. Script AQ replaces this by gcd(K_3(u, 2u), Res_w) = 1, without the restriction to real roots. ∎

**Remark.** The 3 + 2 + 2 pattern of 40C(b) is not needed.

### 3.4 The residual (C†)

**Proposition 41B [PROOF].** In (α) with D(1), branch (C), let some stage j > m have q_j ≠ 0. Then:

(a) Δ_2A = 0. The carriers other than stage 1 have dependent rows, at least three of them if λ ≠ 0.

(b) Δ_3 = (2(2 + λ)/3)·Δ_2, and Δ_3A = 0.

(c) Let k_1 be the highest stage with node y ∉ {λ, 1}. Then y = (3λ − 1)/2 and Δ_4(k_1) = b_{k_1}(1 − y)²(1 − λ)²/16 ≠ 0.

*Proof.*
(a) Δ_2A ∈ N_5, so Δ_2A = ρ′Δ_2 + σ′μ. No carrier lies above m, so (Δ_2A)_i = 0 for i ≥ m. At i = j this gives σ′μ_j = 0, so σ′ = 0. At i = m it gives ρ′ = 0. Two carriers with zero sum would have equal rows.

(b) Δ_3 ∈ N_5, so Δ_3 = αΔ_2 + βμ. At a node-1 stage the column identity gives Δ_{3,j} = 0, so β = 0. At stage m, α = G_3(λ)/G_2(λ).

(c) Above k_1 all stages are at λ or 1. With S = Σ_{l>k_1, c_l=λ} b_la_{l,k_1}, the column identity gives Δ_r(k_1) = (λ^{r−1} − 1)S + b_{k_1}G_r(y). From Δ_2(k_1) = 0, S = b_{k_1}(1 − y)²/(2(1 − λ)). Then Δ_3(k_1) = b_{k_1}(1 − y)²(1 + 2y − 3λ)/6 = 0 gives y. Finally Δ_4(k_1) = b_{k_1}(1 − y)²[(1 + y)² − 2λ − 2λ²]/4, and the bracket is (1 − λ)²/4. ∎

**Corollary 41C.** L-α = (X1-67) ∪ (C†).

## 4. Computations to run

**Script AQ.**

*Purpose.* Exact check of:
- the Jacobi form, (K2), (K4);
- rows 3–5 against (R1)–(R5);
- (E1), (E2), Lemma 41.1, Lemma 41.2, and the derivation of (Q);
- Case B: the real roots of K_3(u, 2u) and the gcd test.

*Confirming outcome.* ALL PASS. The decisive line is "Case B: gcd is constant".

*Refuting outcomes.*
- FAIL in the gcd line: Case B has an algebraic solution. The printed table then shows whether it is real. If it is, Theorem 41A is open in Case B.
- FAIL in a row line: 3.1 is wrong, and Cases A and B must be redone.
- FAIL in "two real roots": only the citation of AF's table is affected.

*Not checked.* (F0)–(F6) and the earlier hand proofs behind them.

*Expected time.* Under two minutes.

```python
import sympy as sp
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, s, u, w, x, c, Y5, rho, kap = sp.symbols('t s u w x c Y5 rho kappa')
a2, a3, a4, a5, a6 = sp.symbols('a2 a3 a4 a5 a6')
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def P(z): return -z**2*(z - 2*u)/(2*u)
def Gam(z): return z**2*(z - u)*(z - R(13, 6)*u)
def pi(z): return z*(z - u)*(z - 2*u)
Z = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part 1: kernel
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
def K3(a, b):
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
def KJ(a, b):
    z, zp = 2*a - 1, 2*b - 1
    return 6 + 30*z*zp + R(21, 4)*(5*z**2 - 1)*(5*zp**2 - 1) \
        + R(45, 4)*(7*z**3 - 3*z)*(7*zp**3 - 3*zp)
check('Jacobi form of K3', sp.expand(K3(t, s) - KJ(t, s)) == 0)
I01 = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))
check('(K2)', sp.expand(I01(t*(t - s)*K3(t, s)) + 126*D(s)) == 0)
tDp = sp.diff(s*D(s), s)
check('(K4)', sp.expand(K3(0, s)*tDp + D(0)*K3(s, s) + 5*K3(1, s)*D(s)) == 0)

# ---- Part 2: rows
q3, q4, q5 = u**2/(2*x), -2*u**2/x, Y5/x
def rels(row, cn, cs, qs):
    q = row.get(2, 0)
    A = lambda k: sum(v*cs[j]**k for j, v in row.items())
    g = sum(v*cs[j]*qs[j] for j, v in row.items())
    Aq = sum(v*qs[j] for j, v in row.items())
    return [A(1) - cn**2/2,
            A(2) - cn**3/3 - (x**2 - 2*x*u/3)*q,
            A(3) - cn**4/4 - (x**3 - x*u**2 + x*u*cn/2)*q,
            Aq - (u - cn)*q,
            A(4) - cn**5/5 - (x**4 + 2*x*u*(cn**2 - 2*u**2)/5)*q + 2*x*u*g/5], g
cs = {2: x, 3: u, 4: 2*u, 5: 2*u, 6: w}
qs = {2: 0, 3: q3, 4: q4, 5: q5, 6: P(w)/x}
row3 = {2: q3}
row4 = {2: q4, 3: 4*u}
row5 = {2: q5, 3: 4*(u**2 - Y5)/(3*u), 4: (Y5 + 2*u**2)/(6*u)}
for nm, rw, cn in (('3', row3, u), ('4', row4, 2*u), ('5', row5, 2*u)):
    check('row %s satisfies (R1)-(R5)' % nm, all(Z(e) for e in rels(rw, cn, cs, qs)[0]))
g4, g5 = rels(row4, 2*u, cs, qs)[1], rels(row5, 2*u, cs, qs)[1]

row = {2: a2, 3: a3, 4: a4, 5: a5, 6: a6}
r, g7 = rels(row, c, cs, qs)
sol = sp.solve([r[0], r[1], r[3]], [a3, a4, a5], dict=True)[0]
e3 = sp.cancel(sp.together(r[2].subs(sol)))
E1 = (u/2)*(c - 2*u)*(x*a2 - P(c)) - a6*pi(w)
k1 = sp.cancel(e3/E1)
print('INFO  (R3)/(E1) =', k1, flush=True)
check('(E1): (R3) is a nonzero constant times (E1)', k1.free_symbols == set() and k1 != 0)
a2s = sp.solve(E1, a2)[0]
e5 = sp.cancel(sp.together(r[4].subs(sol).subs(a2, a2s)))
k2 = sp.cancel(e5/(a6*pi(w)*(w - c)))
print('INFO  (R5)/(a6 pi(w)(w-c)) =', k2, flush=True)
check('(E2): (R5) is a nonzero constant times a6*pi(w)*(w-c)',
      k2.free_symbols == set() and k2 != 0)
gp = sp.cancel(sp.together((x*g7).subs(sol).subs(a6, 0).subs(a2, P(c)/x)))
check('unique-type row: x g = Gamma(c)', Z(gp - Gam(c)))
for nm, cn in (('u', u), ('0', sp.Integer(0))):
    rr = [e.subs(a6, 0).subs(c, cn) for e in r[:4]]
    so = sp.solve(rr, [a2, a3, a4, a5], dict=True)[0]
    target = {a2: q3 if nm == 'u' else 0, a3: 0, a4: 0, a5: 0}
    check('Lemma 41.1: row at node %s' % nm, all(Z(so[k] - target[k]) for k in target))

h = -w**2/4 - 5*u*w/4 + R(13, 6)*u**2
sub = {c: w, a2: (P(w) + rho)/x, a6: (u/2)*(w - 2*u)*rho/pi(w)}
rp = [e.subs(sub) for e in r]
gpair = g7.subs(sub)
solp = sp.solve([rp[0], rp[1], rp[3]], [a3, a4, a5], dict=True)[0]
check('pair row: (R3) and (R5) hold', Z(rp[2].subs(solp)) and Z(rp[4].subs(solp)))
check('pair row: x g = Gamma(w) + rho h(w)', Z((x*gpair).subs(solp) - Gam(w) - rho*h))
check('(Q): 3(hP - Gamma)/u^3 = w^3(3w^2-15uw+20u^2)/(8u^4)',
      Z(3*(h*P(w) - Gam(w))/u**3 - w**3*(3*w**2 - 15*u*w + 20*u**2)/(8*u**4)))

F, lam = sp.symbols('F lam')
tw = sp.solve([2*u*D(2*u) - F*(x*q4) - lam*x*g4,
               2*u*D(2*u) - F*(x*q5) - lam*x*g5], [F, lam], dict=True)[0]
check('twin: lambda_8 = -3D(2u)/u^3, f(2u) = -4D(2u)/u',
      Z(tw[lam] + 3*D(2*u)/u**3) and Z(tw[F] + 4*D(2*u)/u))
F0 = -4*D(2*u)/u
ft = F0 + (t - 2*u)*((F0 - 2*D(u)/u)/u + kap*(t - u))
Phi = t*D(t) - ft*P(t) + (3*D(2*u)/u**3)*Gam(t)
check('Phi vanishes at 0, u, 2u',
      Z(Phi.subs(t, 0)) and Z(Phi.subs(t, u)) and Z(Phi.subs(t, 2*u)))
L = sp.cancel(sp.together(Phi/(t*(t - u)*(t - 2*u))))
num, den = sp.fraction(L)
check('L is a polynomial in t of degree <= 2',
      t not in den.free_symbols and sp.Poly(num, t).degree() <= 2)
check("L(0) = D(0)/(2u^2), L(2u) = (tD)'(2u)/(2u^2)",
      Z(L.subs(t, 0) - D(0)/(2*u**2)) and
      Z(L.subs(t, 2*u) - tDp.subs(s, 2*u)/(2*u**2)))

# ---- Part 3: Case B
F6 = sp.Poly(K3(u, 2*u), u)
print('INFO  K3(u,2u) =', sp.factor(F6.as_expr()), flush=True)
rts = F6.real_roots()
print('INFO  real roots:', [sp.N(z_, 12) for z_ in rts], flush=True)
check('K3(u,2u) has exactly two distinct real roots, both in (0,1)',
      len(set(rts)) == 2 and all(0 < sp.N(z_) < 1 for z_ in rts))
G = sp.cancel((K3(w, 2*u) - K3(u, 2*u))/(w - u))
check('G = (K3(w,2u)-K3(u,2u))/(w-u) is a polynomial', sp.fraction(G)[1] == 1)
Q = sp.expand(8*u**4*D(w) - D(2*u)*w**2*(3*w**2 - 15*u*w + 20*u**2))
Q1 = sp.cancel(Q/(w - 2*u))
check('Q vanishes at the spurious root w = 2u', sp.fraction(Q1)[1] == 1)
S = sp.resultant(sp.expand(G), sp.expand(Q1), w)
gg = sp.gcd(F6, sp.Poly(S, u))
print('INFO  degree in u of Res_w(G,Q1):', sp.Poly(S, u).degree(), flush=True)
print('INFO  gcd(K3(u,2u), Res_w) =', gg.as_expr(), flush=True)
check('Case B: gcd is constant (no common solution of K3(u,2u), G, Q)',
      gg.degree() == 0 and S != 0)
gx = sp.gcd(F6, sp.Poly(189*u**3 - 196*u**2 + 63*u - 6, u))
check('gcd(K3(u,2u), 189u^3-196u^2+63u-6) is constant', gx.degree() == 0)
for z_ in sorted(set(rts), key=lambda v: sp.N(v)):
    un = sp.N(z_, 30)
    for wr in sp.Poly(sp.expand(G).subs(u, un), w).nroots(n=20):
        print('INFO  u = %s  w = %s  E = %s' %
              (sp.N(un, 8), sp.N(wr, 8), sp.N(Q.subs({u: un, w: wr}), 6)), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 42, 2026-12-10 16:29, 13 min -->

## 1. STATE

**Headline.** Nothing was run. Branch (C) of leaf L-α is now empty, given Theorem 41A, so L-α is the single residual (X1-67), whose Script AN is pending. The tool is a general lemma that uses D(1) only, and it also gives a level-5 analogue of Theorem 13A.

- **Lemma 42.1 (dead single-node Δ_2).** In any explicit tableau with D(1): if Δ_2 vanishes at every stage whose node differs from λ, and Δ_2A = 0, then every weighted stage has its node in {λ, 1}. No order condition is used.
- **Theorem 42A.** The residual (C†) of session 41 is empty. There Δ_2 sits on one node value and Δ_2A = 0 (41B(a)), but stages 1, 3, 4 are weighted with the distinct nodes 0, u, 2u.
- **Theorem 42B (level 5).** For an explicit s-stage method of order 9 with D(1): dim span(Δ_2, cΔ_2, Δ_2A) ≥ 2, hence n_5 = dim Ann(E_5) ≥ 2 and dim D_5 ≤ s − 8 + π_5 ≤ s − 7. This is the level-5 statement session 14 conjectured. The known 13-stage sets attain it (dim D_5 = 6, n_5 = 2).
- **At 12 stages with D(1), every row and leaf:** (dim D_5, π_5, n_5) ∈ {(4,0,2), (4,1,3), (5,1,2)}. If dim D_5 = 5, then c·D(c) ∈ D_5.
- **All m = 1 leaves, in particular L-α3Z:** the triple is (5,1,2). The alternatives (5,0,1) and (6,1,1) of session 31 are excluded.

**Established this session.**

- **Session 41 [CHECKED]:** Proposition 41B (a), (b), (c) in full; (E1) from the three row equations; the logic of Case A; (K4) at θ = 1 (both sides −1500/126); the Jacobi values K_3(1,1) = 300 and K_3(0,1) = −120. No error. Not re-derived: (F3), which is 40B and 40C(a), and the Case B computation (Script AQ).
- **Lemma G [PROOF]** (configuration (α), D(1)): on a node group Γ that contains neither stage 1 nor stage 2, the rows of 𝒩 and b span ℝ^Γ. This re-proves, inside (α), the rank rule that session 41's (F2) and (F5) take from 33A, whose proof I cannot see.
- **Lemma 42.1 [PROOF]; Theorem 42A [PROOF, given 8A/31A (dim N_5 = 2) and Theorem 41A]; Theorem 42B [PROOF, given Theorem 8E]; Corollaries 42C, 42D [PROOF, given 13A, Fang's Theorem 1 (strict growth), 31A].**
- Session 17 lists a "dead-Δ_2 lemma" among its by-products. Its statement is not visible to me, so Lemma 42.1 is proved here from scratch and may overlap with it.

**What this session changed.**

- L-α = (X1-67) only: Δ_2 spread, stages 6 and 7 sharing a node y, with K_3(y, 2u) = 0 and 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²). These are two equations in (u, y), so a third is needed. Script AN's output or one hand session decides it.
- The question in session 13's STATE, "is dim L_5 = 1 impossible?", is answered yes, once L_5 includes Δ_2A (Appendix 2's module remark allows this).
- L-W4 and the small M = 1 leaves now start level 5 from a three-entry list instead of a raw count.

**Where 12 stages is used.** Lemma 42.1 and Theorem 42B: nowhere (any s). Corollary 42C: in n_5 = 6 − dim D_5 + π_5 and in dim D_4 = 3.

**Resting on what.**

- Theorem 42A: hand proofs of 8A/31A and 41A. 41A rests on 13A, 28.1, 33A (now Lemma G), 40B, and the Case B computation (Appendix 4's AF table, or Script AQ).
- Theorem 42B: Theorem 8E (hand proof, session 8) and the elementary fact that Δ_2 annihilates E_6.
- Script AR below checks the algebra of 42.1 by exact elimination on six stage patterns.

**Agenda.**

- D2: in progress, L-α = (X1-67).
- E: L-P1 closed (session 40). Open: L-W4, L-α3Z, L-L2, L-K, L-M1m3, each now with Corollary 42C.
- F: unchanged.
- G: sessions 51–52.

**Plan** (12 sessions after this one).

- 43–46: L-W4 at level 5.
- 47–48: L-α3Z, now with dim D_5 = 5, c·D(c) ∈ D_5 and n_5 = 2 forced.
- 49–50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53–54: buffer and (X1-67).

**Where session 43 should start: L-W4, z = 4, T = Z = {2, 3, 4, 5}.**

1. In L-W4, b∘D_4 = 0, so N_5 has no "b∘w" rows, and N_5 ⊇ span(Δ_2, cΔ_2, Δ_3, Δ_2A) with n_5 ∈ {2, 3}. Split by the number ν of node values that carry Δ_2 (over all stages).
   - ν = 1: by 42.1, Δ_2A ∉ ℝΔ_2. If n_5 = 2, then N_5 = span(Δ_2, Δ_2A) and Δ_3 lies in it. Run the top-down induction of 3.2 on Δ_2A.
   - ν ≥ 2 and n_5 = 2: N_5 = span(Δ_2, cΔ_2), Δ_3 = ℓ_3(c)Δ_2 and Δ_2A = β(c − c_t)Δ_2 with t = top(Δ_2). This is the 13-stage equality pattern. The 12-stage difference must come from 𝒩 = span(c^kΔ_2, k ≤ 2) when ν ≥ 3, together with stage order 4 on the eight weighted stages.
   - n_5 = 3: then π_5 = 1 and dim D_5 = 4.
2. Row side: D_5 ⊇ D_4 + c·D_4 + A·D_4 + ℝd_5, with at most two new dimensions. Write which of c³τ, A(c²τ), d_5 are new for the node patterns (a,b,b,a) and (a,b,a,b).
3. Use 33C for the zero-weight stages off T (none when z = 4 and T = Z).

```json
{"session": 42, "item": "D2",
 "verdict": "Leaf L-alpha: residual (C-dagger) is empty, so branch (C) is empty (given Theorem 41A) and L-alpha is the single residual (X1-67) (spread Delta_2, stages 6,7 sharing a node; Script AN pending). Tool, hand proof, D(1) only, any s: Lemma 42.1, if Delta_2 sits on one node value lambda and Delta_2 A = 0 then every weighted stage has node lambda or 1 (top-down induction: column identity gives Delta_2(l) = b_l (1-lambda)^2/2 at node-lambda stages above the highest weighted stage k off {lambda,1}; then column k gives b_k (1-c_k)^2 = 0). Theorem 42B (level-5 analogue of 13A, any s, order 9, D(1)): span(Delta_2, c Delta_2, Delta_2 A) has dimension >= 2, so n_5 >= 2 and dim D_5 <= s-7 (attained by the known 13-stage sets). At 12 stages with D(1), all leaves: (dim D_5, pi_5, n_5) in {(4,0,2),(4,1,3),(5,1,2)}; every m=1 leaf (L-alpha3Z) has (5,1,2). Session 41 re-derived (41B, (E1), Case A logic, (K4) at theta=1), no error; node-group rank rule re-proved inside (alpha). Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (spread Delta_2, stages 6,7 sharing a node; Script AN pending); branch (C) empty (41A, 42A)", "E": "in progress: L-P1 empty (Theorem 40A); open leaves L-W4, L-alpha3Z, L-L2, L-K, L-M1m3, all with the level-5 list of Corollary 42C", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); to be rewritten in sessions 51-52"},
 "next": "E: L-W4 at level 5, z = 4, T = Z = {2,3,4,5}, starting from Corollary 42C",
 "all_settled": false}
```

## 2. Check of the previous session

Setting: configuration (α), D(1). Δ_2 sits on one node value λ, and m is the last stage with node ≠ 1.

**Column identity [CHECKED].** Subtracting D(1) from the definition of Δ_r gives, for r ≥ 2,

(T) Δ_r(i) = Σ_{l>i} b_l (c_l^{r−1} − 1) a_li + b_i G_r(c_i),

with G_2 = (1−x)²/2, G_3 = (1−x)²(2+x)/3 and G_4 = (1−x)²(3+2x+x²)/4. I verified it by hand on the classical RK4 tableau, which has D(1): Δ_2 = (0, −1/24, 1/24, 0), and (T) gives Δ_2(2) = −(1/2)(1/6) + 1/24 = −1/24.

**Proposition 41B [CHECKED].**
- (a) Δ_2A ∈ N_5 = span(Δ_2, μ). It vanishes at every stage i ≥ m. A stage j > m with q_j ≠ 0 kills the μ-coefficient, and stage m kills the Δ_2-coefficient.
- (b) Δ_3 = αΔ_2 + βμ. By (T), Δ_3 vanishes at node-1 stages above m, so β = 0, and stage m gives α = G_3(λ)/G_2(λ) = 2(2+λ)/3.
- (c) S = b_{k_1}(1−y)²/(2(1−λ)). Then Δ_3(k_1) = b_{k_1}(1−y)²(1+2y−3λ)/6, and the bracket of Δ_4(k_1) is (1+y)² − 2λ − 2λ² = (1−λ)²/4 at y = (3λ−1)/2.

**(E1) [CHECKED].** 3u·(second equation) − 2u²·(first) gives c⁴/4 − uc³ + u²c² + (u/2)(c − 2u)Y = a_6π(w). The left side is (u/2)(c − 2u)(Y − P(c)).

**Case A of Theorem 41A [CHECKED].** K_3(θ,θ)/K_3(0,θ) = −(1 − θ/c_6)(1 − θ/c_7). With (T6) and (K4) this gives K_3(1,θ)D(θ) = 0. (K4) at θ = 1: −120·(25/126) + (5/126)·300 = −1500/126 = −5·300/126.

**Observation.** Session 41's planned step 3 (a_{mj} = 0 from Δ_2A = 0, combined with column k_1) already contains the contradiction. 41B(c) used Δ_3(k_1) = 0 but never used Δ_2A = 0 at column k_1. Section 3.2 does that.

**Lemma G [PROOF].** In (α) with D(1), let Γ be a set of stages sharing a node, with 1, 2 ∉ Γ. Let v be supported on Γ with b·v = 0 and ρ·v = 0 for all ρ ∈ 𝒩. Then v = 0.

*Proof.*
- Ann(𝒩) = E_4 ⊕ ℝe_12: it contains both, its dimension is dim E_4 + 1, and e_12 ∉ E_4 because κ_4(12) = 5b_12 ≠ 0.
- So v = e + βe_12 with e ∈ E_4. Then κ_4·v = K(y)·(b·v) = 0 and κ_4·e = 0, so β = 0.
- Now v ∈ E_4 has interpretation V with ∫pV = b·(p(c)∘v) = p(y)·(b·v) = 0 for deg p ≤ 4, so V = 0 and v ∈ D_4 = span(e_2, q, cq).
- q is nonzero on the three node values u, 2u, c_f (31.1), and Γ covers at most one of them. So the (q, cq)-part of v vanishes, and v_2 = 0 removes e_2. ∎

Hence |Γ| ≤ 4, and two stages of Γ with equal ρ/b for all ρ ∈ 𝒩 cannot exist. This is what (F2) and (F5) of session 41 need.

## 3. Work

### 3.1 Notation

An explicit tableau (A, b, c) with s stages. Δ_r = bC^{r−1}A − b∘(1 − c^r)/r. "Weighted" means b_i ≠ 0. D(1) is Δ_1 = 0. N_j = Ann(E_j) and n_j = dim N_j. For a row ρ, (ρA)_j = Σ_{l>j} ρ_l a_lj.

### 3.2 The dead single-node lemma

**Lemma 42.1 [PROOF].** Let an explicit tableau satisfy D(1). Suppose Δ_2 vanishes at every stage whose node differs from λ, and Δ_2A = 0. Then every weighted stage has its node in {λ, 1}.

*Proof.* Suppose not, and let k be the highest weighted stage with node y ∉ {λ, 1}. Every stage above k is either weighted with node in {λ, 1}, or has zero weight.

*Case λ = 1.* Identity (T) at k reads Δ_2(k) = Σ_{l>k} b_l(c_l − 1)a_lk + b_kG_2(y). Each term of the sum is zero, because b_l = 0 or c_l = 1. So Δ_2(k) = b_k(1−y)²/2 ≠ 0, although y ≠ λ. Contradiction.

*Case λ ≠ 1.* For a stage l above k with node λ put S_l = Σ_{t>l, c_t=λ} b_t a_tl.

Claim: Δ_2(l) = b_l(1−λ)²/2 for every such l. The proof is by downward induction on l.
- In (T) at l, the stages t > l with zero weight or node 1 contribute nothing. So Δ_2(l) = (λ − 1)S_l + b_lG_2(λ).
- Δ_2A = 0 at column l reads Σ_{t>l} Δ_2(t)a_tl = 0. Only node-λ stages t carry Δ_2, and for them the induction hypothesis gives Δ_2(t) = b_tG_2(λ). So G_2(λ)·S_l = 0, hence S_l = 0, and the claim follows.
- The base is the highest node-λ stage, where the sums are empty.

Now column k. With S = Σ_{t>k, c_t=λ} b_t a_tk:
- Δ_2A = 0 and the claim give G_2(λ)·S = 0, so S = 0;
- (T) and Δ_2(k) = 0 (since y ≠ λ) give (λ − 1)S + b_k(1−y)²/2 = 0.

So b_k(1 − y)² = 0, a contradiction. ∎

**Remarks.**
- The lemma covers Δ_2 = 0: D(1) and D(2) together put all weighted nodes at 1, the classical obstruction.
- Zero-weight stages above k may have any node; they drop out of (T).
- On RK4, Δ_2 sits on node 1/2 and Δ_2A = (−1/48, 1/48, 0, 0) ≠ 0, as the lemma requires, since node 0 is weighted.

### 3.3 Theorem 42A: (C†) is empty

**Theorem 42A [PROOF, given dim N_5 = 2 (8A/31A)].** In configuration (α) with D(1), let Δ_2 sit on one node value and let some stage after m have q ≠ 0. Then no tableau exists.

*Proof.* By 41B(a), re-derived in section 2, Δ_2A = 0. Lemma 42.1 puts every weighted node in {λ, 1}. But stages 1, 3, 4 are weighted (only b_2 = 0) with nodes 0, u, 2u, which are three distinct values because u ≠ 0. ∎

**Corollary [PROOF, given Theorems 41A, 39A, 36A–38B].** Branch (C) of L-α is empty: Theorem 41A covers "q = 0 after m", and Theorem 42A covers the rest. So L-α = (X1-67).

### 3.4 Theorem 42B: the level-5 analogue of 13A

**Theorem 42B [PROOF, given Theorem 8E].** Let an explicit s-stage method have order 9 and D(1). Then:

(a) dim span(Δ_2, cΔ_2, Δ_2A) ≥ 2;

(b) n_5 ≥ 2, that is dim E_5 ≤ s − 2;

(c) dim D_5 ≤ s − 8 + π_5 ≤ s − 7. If dim D_5 = s − 7, then π_5 = 1, c·D(c) ∈ D_5 and n_5 = 2.

*Proof.*
(a) Suppose the span has dimension ≤ 1.
- If Δ_2 = 0, Lemma 42.1 applies with any λ.
- Otherwise cΔ_2 = λΔ_2, so Δ_2 sits on the single node value λ, and Δ_2A = βΔ_2. At t = top(Δ_2) the row Δ_2A vanishes, because its entry there sums over stages above t. So β = 0.
- In both cases Lemma 42.1 puts the weighted nodes in {λ, 1}. Then Σ b_i(c_i − λ)²(c_i − 1)² = 0, while the quadrature conditions of degree 4 make it a positive integral.

(b) Δ_2 annihilates E_6: for v of degree ≤ 6, both b·(c∘Av) and b·((1−c²)/2∘v) are order conditions, and they agree after one integration by parts. Since c∘E_5 ⊂ E_6 and A·E_5 ⊂ E_6, the three rows lie in N_5.

(c) Theorem 8E gives dim E_5 = dim D_5 + 6 − π_5 with π_5 ≤ 1, and the only candidate polynomial is t·D(t). ∎

**Calibration.**
- The known 13-stage sets have dim D_5 = 6 = s − 7, π_5 = 1 and n_5 = 2: equality.
- Appendix 4 reports for the 28 stored 13-stage tableaux that n_5 = 2 and that no row of N_5 is killed by A. Both agree with (a) and (b).
- At 11 stages (c) gives dim D_5 ≤ 4. Strict growth from dim D_4 ≥ 3 allows that, so (c) alone does not reproduce Butcher's bound; it is 13A's dim D_4 ≤ 2 that does.

**Corollary 42C [PROOF, given 13A and Fang's Theorem 1 (strict growth)].** At 12 stages with D(1), in every row of the table: dim D_5 ∈ {4, 5}, and (dim D_5, π_5, n_5) ∈ {(4,0,2), (4,1,3), (5,1,2)}.

*Proof.* n_5 = 6 − dim D_5 + π_5 ≥ 2, and dim D_5 > dim D_4 = 3. ∎

**Corollary 42D [PROOF, given 31A].** In shape (α3), which is all of m = 1 and so includes L-α3Z, with D(1): dim D_5 = 5, c·D(c) ∈ D_5 and n_5 = 2. If Δ_2 sits on one node value, then N_5 = span(Δ_2, Δ_2A).

*Proof.* 31A gives dim D_5 ≥ 5, and Corollary 42C leaves (5,1,2). For the last clause, Lemma 42.1 makes Δ_2 and Δ_2A independent. ∎

**Corollary 42E [PROOF].** With D(1), any s: if Δ_2 sits on one node value, then Δ_2A ∉ ℝΔ_2. In particular a two-carrier Δ_2 (third-set shape) has Δ_2A = Δ_2(i)·(A_i − A_i′) ≠ 0 with top below both carriers.

### 3.5 What 42C says for L-W4 [SKETCH, for session 43]

In L-W4 every vector of D_4 vanishes on the weighted stages, so b∘D_3 = b∘D_4 = 0. The known rows of N_5 are then Δ_2, cΔ_2, Δ_3, Δ_2A, and n_5 ∈ {2, 3}.

- **n_5 = 2, Δ_2 on ν ≥ 2 node values.** N_5 = span(Δ_2, cΔ_2), so Δ_3 = ℓ_3(c)Δ_2 and Δ_2A = β(c − c_t)Δ_2 with t = top(Δ_2). If ν ≥ 3, then 𝒩 = span(Δ_2, cΔ_2, c²Δ_2), so Δ_4 = w_4(c)Δ_2, and Δ_2A², Δ_2CA and Δ_3A are (degree ≤ 2)×Δ_2. This is the equality pattern of the 13-stage families with one dimension fewer in 𝒩. The test to write is the top-down recursion of 3.2 with these multipliers, on the eight weighted stages of stage order 4.
- **n_5 = 2, ν = 1.** N_5 = span(Δ_2, Δ_2A), and Δ_3 = αΔ_2 + α′Δ_2A.
- **n_5 = 3.** Then dim D_5 = 4 and c·D(c) ∈ D_5. Since D_5 ⊇ D_4 + c·D_4, this forces strong relations on T.

I have not proved that these three cases are exhaustive in a usable form. That is the first task of session 43.

## 4. Computations to run

**Script AR.**

*Purpose.* Exact check of:
- the factorisations of G_2, G_3, G_4, the constant (λ−1)²/3, and the two values of 41B(c);
- the column identity (T) on a generic 6-stage tableau, for r = 2, 3, 4;
- the RK4 example;
- Lemma 42.1 by elimination. For six patterns of stages above k (node-λ stages weighted or not, zero-weight stages at other nodes, weighted node-1 stages) and random rational weights and nodes, the system {D(1) at every column, Δ_2 = 0 off node λ, Δ_2A = 0 at every column} in the unknown entries a_ij must have no solution. As a control, the same system without the equation (Δ_2A)_k = 0 must be solvable.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.*
- A FAIL in a "Lemma 42.1" line means the lemma is false for that pattern, and Theorems 42A and 42B are open.
- A FAIL in a "control" line only means the test has less power than intended.
- A FAIL in Part 1 or Part 2 means (T) or 41B is wrong.

*Not checked.* The inputs 8A/31A, 8E, 41A, and the step from 42.1 to 42B.

*Expected time.* Under one minute.

```python
import sympy as sp, random
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part 1: constants
x, y, lam = sp.symbols('x y lam')
def G(r, z): return (1 - z) - (1 - z**r)/sp.Integer(r)
check('G2 = (1-x)^2/2', Z(G(2, x) - (1 - x)**2/2))
check('G3 = (1-x)^2(2+x)/3', Z(G(3, x) - (1 - x)**2*(2 + x)/3))
check('G4 = (1-x)^2(3+2x+x^2)/4', Z(G(4, x) - (1 - x)**2*(3 + 2*x + x**2)/4))
al = 2*(2 + lam)/3
check('alpha = G3(lam)/G2(lam)', Z(al - G(3, lam)/G(2, lam)))
check('u3 - alpha*u2 = (lam-1)^2/3', Z((lam**2 - 1) - al*(lam - 1) - (lam - 1)**2/3))
S = (1 - y)**2/(2*(1 - lam))
check('41B(c): Delta_3(k1)/b = (1-y)^2(1+2y-3lam)/6',
      Z((lam**2 - 1)*S + G(3, y) - (1 - y)**2*(1 + 2*y - 3*lam)/6))
y0 = (3*lam - 1)/2
check('41B(c): Delta_4(k1)/b = (1-y)^2(1-lam)^2/16 at y = (3lam-1)/2',
      Z(((lam**3 - 1)*S + G(4, y) - (1 - y)**2*(1 - lam)**2/16).subs(y, y0)))

# ---- Part 2: column identity (T), generic 6 stages
n = 6
b = sp.symbols('b1:%d' % (n + 1)); c = sp.symbols('c1:%d' % (n + 1))
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = sp.Symbol('a_%d_%d' % (i + 1, j + 1))
def Delta(r, j):
    return sum(b[i]*c[i]**(r - 1)*A[i, j] for i in range(n)) - b[j]*(1 - c[j]**r)/sp.Integer(r)
good = True
for r in (2, 3, 4):
    for j in range(n):
        rhs = sum(b[l]*(c[l]**(r - 1) - 1)*A[l, j] for l in range(j + 1, n)) + b[j]*G(r, c[j])
        good = good and Z(Delta(r, j) - Delta(1, j) - rhs)
check('(T): Delta_r - Delta_1 = b(C^(r-1)-I)A - b*G_r(c), r = 2,3,4', good)

# ---- Part 3: RK4
bb = [R(1, 6), R(1, 3), R(1, 3), R(1, 6)]
cc = [sp.Integer(0), R(1, 2), R(1, 2), sp.Integer(1)]
AA = sp.zeros(4, 4); AA[1, 0] = R(1, 2); AA[2, 1] = R(1, 2); AA[3, 2] = 1
d1 = [sum(bb[i]*AA[i, j] for i in range(4)) - bb[j]*(1 - cc[j]) for j in range(4)]
d2 = [sum(bb[i]*cc[i]*AA[i, j] for i in range(4)) - bb[j]*(1 - cc[j]**2)/2 for j in range(4)]
d2A = [sum(d2[i]*AA[i, j] for i in range(4)) for j in range(4)]
check('RK4: D(1) holds and Delta_2 = (0,-1/24,1/24,0)',
      all(e == 0 for e in d1) and d2 == [0, R(-1, 24), R(1, 24), 0])
check('RK4: Delta_2 A = (-1/48,1/48,0,0), not dead', d2A == [R(-1, 48), R(1, 48), 0, 0])

# ---- Part 4: Lemma 42.1 by elimination
def rnd_rat(rnd, avoid):
    while True:
        v = R(rnd.randint(-12, 12), rnd.randint(2, 13))
        if all(v != w for w in avoid):
            return v

def lemma_test(types, seed, with_last=True):
    rnd = random.Random(seed)
    one, zero = sp.Integer(1), sp.Integer(0)
    lamv = rnd_rat(rnd, [one])
    yv = rnd_rat(rnd, [one, lamv])
    cs, bs = [], []
    for tp in types:
        if tp == 'k':
            cs.append(yv); bs.append(rnd_rat(rnd, [zero]))
        elif tp == 'L':
            cs.append(lamv); bs.append(rnd_rat(rnd, [zero]))
        elif tp == 'L0':
            cs.append(lamv); bs.append(zero)
        elif tp == 'G':
            cs.append(rnd_rat(rnd, [one, lamv])); bs.append(zero)
        elif tp == 'O':
            cs.append(one); bs.append(rnd_rat(rnd, [zero]))
    m = len(types)
    a = {(i, j): sp.Symbol('a_%d_%d' % (i, j)) for i in range(m) for j in range(i)}
    syms = [a[k] for k in sorted(a)]
    d2 = [sp.sympify(sum(bs[i]*cs[i]*a[(i, j)] for i in range(j + 1, m))
                     - bs[j]*(1 - cs[j]**2)/2) for j in range(m)]
    lin = [sp.sympify(sum(bs[i]*a[(i, j)] for i in range(j + 1, m)) - bs[j]*(1 - cs[j]))
           for j in range(m)]
    lin += [d2[j] for j in range(m) if cs[j] != lamv]
    lin = [sp.expand(e) for e in lin]
    lin = [e for e in lin if e != 0]
    if any(e.is_number for e in lin):
        return 'inconsistent'
    quad = [sp.sympify(sum(d2[i]*a[(i, j)] for i in range(j + 1, m)))
            for j in range(0 if with_last else 1, m)]
    sol = sp.linsolve(lin, syms)
    if sol == sp.S.EmptySet:
        return 'inconsistent'
    tup = list(sol)[0]
    sub = dict(zip(syms, tup))
    polys = [sp.expand(q.subs(sub)) for q in quad]
    nz = [p for p in polys if p != 0]
    if any(p.is_number for p in nz):
        return 'inconsistent'
    if not nz:
        return 'consistent'
    free = sorted(set().union(*[p.free_symbols for p in nz]), key=str)
    Gb = sp.groebner(nz, *free, order='grevlex')
    triv = any(sp.sympify(g).is_number and g != 0 for g in Gb.exprs)
    return 'inconsistent' if triv else 'consistent'

patterns = [['k', 'L', 'O'],
            ['k', 'L', 'L', 'O'],
            ['k', 'L', 'G', 'L', 'O'],
            ['k', 'L', 'O', 'L', 'O'],
            ['k', 'L', 'L', 'L', 'O', 'O'],
            ['k', 'L0', 'L', 'G', 'L', 'O']]
for pat in patterns:
    for seed in (1, 2):
        r1 = lemma_test(pat, seed, True)
        r2 = lemma_test(pat, seed, False)
        check('Lemma 42.1, pattern %s, seed %d: full system has no solution'
              % ('-'.join(pat), seed), r1 == 'inconsistent')
        check('control, pattern %s, seed %d: solvable without (Delta_2 A)_k = 0'
              % ('-'.join(pat), seed), r2 == 'consistent')

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 43, 2026-12-10 16:43, 14 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. Sub-leaf **L-W4 with z = 4** (so T = Z, four stages, T = {2,3,4,5} or {2,3,4,6}) is not closed, but its levels 5 to 7 are now fully determined in the main case. It is a concentrated shape: Δ_2 sits on one or two repeated weighted nodes, the eight weighted stages use exactly six node values, and two explicit top shapes remain.

Notation. J is the set of weighted stages and J′ = J∖{12} (seven stages). D_4 is a hyperplane of ℝ^T, and θ spans its annihilator in (ℝ^T)*. R is the space of rows supported on J′ that kill 1, c, …, c⁴. A *group* is a set of stages of J′ sharing a node, and G* is the union of the groups with more than one stage. "Main case" means θ is not supported on one node value.

**Established this session** (12 stages, order 9, D(1), M = 0, z = 4, m ≥ 2, main case).

- **Session 42 [CHECKED]:** identity (T), Lemma 42.1, Theorem 42B (a) to (c). No error.
- **Lemma 43.1 [PROOF].** θ has full support for m = 2 (given two τ-values per node), and for m ≥ 3 with four distinct T-nodes. Otherwise θ = e_i − e_i′, where stage i′ ∈ {5, 6} copies a stage i ≤ 4 on E_4: residual **(X)**.
- **Lemma 43.2 [PROOF].** The weighted stages use at least six node values. If they use exactly six, every interior node has nonzero total weight.
- **Lemma 43.3 (reduction) [PROOF, given Butcher's bound].** If some E_j is closed under products and E_{j+1} = E_j, the method collapses to an explicit method with dim E_j stages and the same order. So this cannot happen with dim E_j ≤ 11.
- **Theorem 43A [PROOF, given 13A, W_4 = 0 (22B/14B), Lemma 42.1, Theorem 8E].**
  - (a) Every row of N_5 vanishes on T. In particular Δ_2, Δ_3 and Δ_2A do.
  - (b) N_5 = R, n_5 = 2, and R is C-invariant. Hence stages 1, 6..11 (or 1, 5, 7..11) use exactly five node values, none equal to 1. Node 1 occurs at stage 12 only. The group sizes are (2,2,1,1,1) or (3,1,1,1,1).
  - (c) E_5 is the set of vectors constant on each group. Stages of one group agree on every expression of degree ≤ 5.
  - (d) Δ_2 and Δ_3 are sums of zero-sum rows on the groups, so Δ_2 sits on at most two node values. Stage 11 lies in a group.
  - (e) N_6 = ℝΔ_2 and N_7 = 0, so dim E_5, E_6, E_7 = 10, 11, 12.
- **Proposition 43B [PROOF].** W_5 ≠ 0, without Fang's Theorem 1. So dim D_5 = 5, π_5 = 1 and D_5 = ℝ^T ⊕ ℝ·cD(c). On every weighted stage, d_5 = κ_5·c_iD(c_i), and the row restricted to T is σ_iθ + c_iD(c_i)κ̃ with one fixed row κ̃. N_6 = {ρ ∈ R : ρ·σ = 0}.
- **Proposition 43C [PROOF].** Stage 10 lies in a group. No group is a top block: {10, 11} and {9, 10, 11} are impossible. Two shapes are left:
  - **(Sh-P)** pairs {p, 11} and {r, 10}, with p, r ≤ 9, at different nodes;
  - **(Sh-T)** a triple {p, 10, 11} with p ≤ 8. There a_{11,10} ≠ 0, Δ_2A = Δ_2(11)·a_{11,10}·(e_10 − e_p), R = span(Δ_2, Δ_3), c_9 = (3c_11 − 1)/2 and Δ_4(9) ≠ 0.

**What this session changed.**

- Session 42's three-way split for L-W4 collapses at z = 4: "Δ_2 on ≥ 3 node values" and "n_5 = 3" do not occur.
- **Amendment for G.** Session 32's sentence "no concentrated shape survives" is wrong for L-W4 with z = 4. This sub-leaf is concentrated, third-set-like one level lower: the stages of a group agree to degree 5, not 6. 13B(a) is unaffected, because the concentration here does not come from dim D_4 ≥ 4.
- The level-5 and level-6 requirements for a member are explicit (3.6).

**Where 12 stages is used.** In dim D_4 = 3 (13A), in |J′| = 7 (so dim R = 2 and C-invariance is forced), and in Butcher's bound (Lemma 43.3). With 13 stages and the same hypotheses dim R = 3, and nothing is forced. No stored tableau satisfies the hypotheses (all have z = 3 and W_4 ≠ 0), so nothing here can be calibrated on them.

**Resting on what.**

- Hand proofs of 13A and Lemma 42.1, and Theorem 8E.
- W_4 = 0 for M = 0, m ≥ 2 (14B, 22B; not visible to me, quoted from the STATEs of sessions 14 and 22).
- "Two τ-values per node" for m = 2 (session 21's verdict). I re-derived it except in the corner c_3 = c_4 = 0, a_43 = 0 of pattern (a,b,b,a).
- Session 33's 33C and its "raw count" are not visible to me and are not used.
- Script AS checks the algebra only.

**Agenda.**

- D2: unchanged. L-α = (X1-67), Script AN pending.
- E:
  - L-W4, z = 4, main case: reduced to (Sh-P) and (Sh-T).
  - L-W4, residual (X) and z ≥ 5: open.
  - L-α3Z, L-L2, L-K, L-M1m3: open.
- F: unchanged.
- G: sessions 51–52.

**Plan** (11 sessions after this one).

- 44–45: (Sh-T), then (Sh-P).
- 46: (X) and z ≥ 5.
- 47–48: L-α3Z.
- 49–50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53: buffer and (X1-67).

**Where session 44 should start: (Sh-T), with T = {2,3,4,5}.**

1. Use the row system (W) of 3.6 on rows 6, 7, 8: all vectors I(c_i) − Σ_l a_il V(c_l) lie in the plane span(m, n′) ⊂ ℝ⁴, with n′-coefficient c_iD(c_i).
2. For a single stage l, column l of the group rows satisfies a_il = σ_iS_l + h_l (i ∈ g). Combine this with Δ_2(l) = Δ_3(l) = 0 and (Δ_2A)(l) = 0, going down from l = 9. For l = 9 this already gives the node (3c_11 − 1)/2.
3. Target: at the next single stage below 9, the three column equations and the same second-node computation force a second node relation. Together with the one-parameter family of the four interior nodes (3.6), this should be finite or empty.

```json
{"session": 43, "item": "E",
 "verdict": "Leaf L-W4, sub-leaf z = 4 (T = Z, four stages), main case (theta, the annihilator of D_4 in R^T, not on one node): hand proof that every row of N_5 vanishes on T, N_5 = R = rows on the seven weighted stages below stage 12 killing quartics, and R is C-invariant; hence exactly six weighted node values, node 1 only at stage 12, groups (2,2,1,1,1) or (3,1,1,1,1), stages of a group agree on E_5, Delta_2 and Delta_3 are zero-sum rows on the groups (concentrated shape), dim E_5, E_6, E_7 = 10, 11, 12 (reduction principle plus Butcher), N_6 = R Delta_2, N_7 = 0. W_5 != 0 proved without Fang (rows 6,7), so dim D_5 = 5, D_5 = R^T + R cD(c), rows on T are sigma_i theta + c_i D(c_i) kappa. Stage 10 lies in a group and no group is a top block; two shapes left: (Sh-P) pairs {p,11},{r,10}; (Sh-T) triple {p,10,11}, p <= 8, with c_9 = (3 c_11 - 1)/2. Residual (X): stage 5 or 6 copies a lower T-stage on E_4. Session 42 re-derived (Lemma 42.1, Theorem 42B), no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 with z = 4, main case, reduced to shapes (Sh-P), (Sh-T) (Theorem 43A, Propositions 43B, 43C); open: these two shapes, residual (X), L-W4 with z >= 5, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); amendment noted (L-W4 z = 4 is a concentrated shape); rewrite in sessions 51-52"},
 "next": "E: L-W4, z = 4, shape (Sh-T) then (Sh-P): rows 6-8 through system (W), columns top-down from stage 9",
 "all_settled": false}
```

## 2. Check of the previous session

**(T) [CHECKED].** Subtract D(1) at column i from the definition of Δ_2(i):

Δ_2(i) = Σ_{l>i} b_l(c_l − 1)a_li + b_i[(1 − c_i) − (1 − c_i²)/2] = Σ_{l>i} b_l(c_l − 1)a_li + b_i(1 − c_i)²/2.

The same subtraction gives G_3 = (1−x)²(2+x)/3 and G_4 = (1−x)²(3+2x+x²)/4.

**Lemma 42.1 [CHECKED].** Let k be the highest weighted stage with node y ∉ {λ, 1}.

- *λ = 1.* Every term of the sum in (T) at k has b_l = 0 or c_l = 1. So Δ_2(k) = b_k(1−y)²/2 ≠ 0, although y ≠ λ.
- *λ ≠ 1.* For a node-λ stage l above k, (T) reads Δ_2(l) = (λ − 1)S_l + b_lG_2(λ), with S_l = Σ_{t>l, c_t=λ} b_t a_tl. Zero-weight and node-1 stages drop out.
  - Column l of Δ_2A = 0 involves only node-λ stages t > l, since Δ_2 vanishes elsewhere by hypothesis.
  - Downward induction: Δ_2(t) = b_tG_2(λ) for those t. So G_2(λ)S_l = 0, hence S_l = 0 and Δ_2(l) = b_lG_2(λ).
  - The same two steps at column k give S = 0 and then b_k(1−y)² = 0. Contradiction.

The induction runs over all node-λ stages above k, weighted or not. I found no gap.

**Theorem 42B [CHECKED].**
- (a) If the span has dimension ≤ 1, then either Δ_2 = 0, or cΔ_2 = λΔ_2 and Δ_2A = βΔ_2. In the second case β = 0, because Δ_2A vanishes at top(Δ_2). Lemma 42.1 then puts the weighted nodes in {λ, 1}, against Σ b_i(c_i − λ)²(c_i − 1)² = ∫ > 0.
- (b) Δ_2 kills E_6 (Lemma 8), c∘E_5 ⊂ E_6 and A·E_5 ⊂ E_6.
- (c) This is arithmetic from 8E.

**Remark.** Corollary 42C uses strict growth (Fang's Theorem 1). In the sub-leaf treated below, I obtain the triple (5,1,2) without it.

## 3. Work

### 3.1 Setting

12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no two equal rows, dim D_4 = 3 (13A). Leaf L-W4: M = 0, m ≥ 2, W_4 = 0, T ⊂ Z. Take z = 4.

- By 14B and 22A, |T| ≥ 4, so T = Z, and T is {2,3,4,5} or {2,3,4,6}. The second occurs only for m ≥ 3.
- J has eight stages and contains stages 1, 10, 11, 12.
- D_4 ⊂ ℝ^T (it vanishes on J, and Z = T). Its dimension is 3, so its annihilator in (ℝ^T)* is a line ℝθ.
- E_4 = P_4(c) ⊕ D_4. A row supported on J that kills 1, …, c⁴ therefore lies in N_4. In particular R ⊂ 𝒩, and R = {ρ ∈ 𝒩 : ρ|_T = 0}.

### 3.2 Three lemmas

**Lemma 43.1 [PROOF].**
- *m ≥ 3.* D_4 = span(τ, cτ, c²τ) with τ nonzero on T (13C). So θ∘τ kills quadratics on the nodes of T.
  - With four distinct nodes, θ_j = k/(τ_jΠ_T′(c_j)): full support.
  - With three node values, θ∘τ has zero node sums, so θ lives on the two stages sharing a node. Since τ = Q(c), θ = e_i − e_i′, and i′ ∈ {5, 6} because c_2, c_3, c_4 are distinct.
- *m = 2.* D_4 = span(τ1_{T_a}, τ1_{T_b}, τ²), with T_a = {i, i′} and T_b = {k, k′}.
  - Solving gives θ_iτ_i = −θ_i′τ_i′ = α and θ_kτ_k = −θ_k′τ_k′ = β, with α(τ_i − τ_i′) + β(τ_k − τ_k′) = 0.
  - If both differences are nonzero, θ has full support on two node values.
  - Session 21's verdict states both are nonzero. My re-derivation: Lemma 22.1 covers the group of stage 4. If stage 5 has the node and τ of r′ ∈ {2, 3}, it agrees with r′ on E_4, so Σ_{j=2}^{4} a_5j(v_j − v_1) equals the same sum for row r′, for all v ∈ E_3. The vectors c, c², Ac have determinant ab(b − a)((Ac)_4 − (Ac)_3) on stages 2..4 in pattern (a,b,b,a). So row 5 = row 2 unless c_3 = 0, and then A(Ac) repairs the rank unless a_43 = 0. Pattern (a,b,a,b) is similar and has no exception. ∎

In the main case D_4 is not c-invariant, so D_4 + c·D_4 = ℝ^T ⊂ D_5.

**Lemma 43.2 [PROOF].** Let V be the set of node values on J; 0, 1 ∈ V.
- If |V| ≤ 5, put g = Π_{x∈V∖{0,1}}(t − x). Then p = t(t−1)g² has degree ≤ 8 and vanishes on V, so 0 = Σ b_ip(c_i) = ∫p < 0. Hence |V| ≥ 6, and J′ uses at least five node values.
- If |V| = 6 and the total weight B_x vanishes at an interior node x, use g = Π_{V∖{0,1,x}}. The same contradiction follows. ∎

**Lemma 43.3 [PROOF, given Butcher (1985)].** Let E_j be closed under ∘, and let E_{j+1} = E_j.
- E_j is the set of vectors constant on the classes of a partition, and A·1_K ∈ E_j for every class K.
- So Σ_{l∈K} a_il depends only on the class I of i. Call it A*_{IK}, and put b*_K = Σ_K b_l.
- By induction over trees, every stage value of the original method is the class value of the reduced one, and b·Φ = b*·Φ*.
- Order the classes by their least member. Taking i = min I shows A*_{IK} = 0 unless min K < min I, so the reduced method is explicit.
- With dim E_j ≤ 11 classes and order 9, this contradicts Butcher's bound. ∎

### 3.3 Theorem 43A

**(a) [PROOF].** Let ρ ∈ N_5. Then ρ ∈ N_4, so ρ|_T = λθ. Also ρ kills c∘D_4, so λ(c∘θ) kills D_4 and λ(c∘θ) ∈ ℝθ. In the main case c∘θ ∉ ℝθ, so λ = 0. Δ_2 ∈ N_6, Δ_3 ∈ N_5 and Δ_2A ∈ N_5 by Lemma 8.

**(b) [PROOF].**
1. By 43.2, J′ uses ν′ ≥ 5 node values, so dim R = 7 − 5 = 2.
2. Put R_5 = N_5 ∩ 𝒩. By (a), R_5 ⊂ R. It contains Δ_2, cΔ_2 and Δ_2A, which vanish at stage 12 and on T. By Theorem 42B(a) they span at least two dimensions. Hence R_5 = R ⊂ N_5.
3. For ρ ∈ R ⊂ N_5: cρ ∈ N_4, and it is supported on J′, so cρ ∈ R. R is C-invariant.
4. A C-invariant space of rows is the direct sum of its node-group components. Each component lies in R, so it has zero sum. Hence R lies in the zero-sum single-group rows, a space of dimension 7 − ν′. So 2 ≤ 7 − ν′, hence ν′ = 5, and R is that space.
5. |V| ≥ 6 and ν′ = 5 force node 1 off J′.
6. N_5 = R. Let ρ ∈ N_5. Then (c − 1)ρ ∈ N_4 vanishes on T and at stage 12, so it lies in R. On each group (node x ≠ 1), ρ has zero sum, and ρ vanishes at single stages. So ρ = r + ρ_12e_12 with r ∈ R, and ρ·1 = 0 gives ρ_12 = 0. ∎

**(c), (d) [PROOF].** E_5 = Ann(N_5) = Ann(R). Δ_2, Δ_3 ∈ N_5 = R. Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0 by (T), so stage 11 lies in a group. ∎

**(e) [PROOF].**
- E_5 is closed under ∘, so E_6 = E_5 + A·E_5 and N_6 = {ρ ∈ R : ρA ∈ R} ∋ Δ_2.
- If N_6 = R, then E_6 = E_5 with ten classes, against Lemma 43.3. So N_6 = ℝΔ_2.
- E_7 = E_6 + A·E_6 + c∘E_6, so Δ_2 ∈ N_7 needs cΔ_2 ∈ ℝΔ_2 and Δ_2A ∈ ℝΔ_2. Then Δ_2 is on one node and Δ_2A = 0 (top). Lemma 42.1 puts the weighted nodes in {λ, 1}, against six node values. So N_7 = 0. ∎

By 8E: dim D_5 = 4 + π_5, dim D_6 = 4 + π_6 ≤ 7, dim D_7 = 4 + π_7 ≤ 9.

### 3.4 Proposition 43B

**[PROOF].** D_5 ⊇ ℝ^T and dim D_5 = 4 + π_5. If π_5 = 1, then c·D(c) ∈ D_5 and D_5 = ℝ^T ⊕ ℝ·cD(c), because D(1) ≠ 0 keeps cD(c) out of ℝ^T. Suppose instead π_5 = 0, so W_5 = 0.

For i ∈ J and v ∈ E_4, (Av)_i is then the interpreted integral. So a_i|_T = σ_iθ and a_i·c^k = c_i^{k+1}/(k+1) for k ≤ 4. Put m_k = θ·c^k|_T.

- *T = {2,3,4,6}.* a_56 = 0 and θ_6 ≠ 0 give σ_5 = 0. So row 5 = a_51e_1, then c_5²/2 = 0 and row 5 is the zero row, equal to row 1.
- *T = {2,3,4,5}.* Put u = c_6.
  - σ_6 ≠ 0, for the same reason.
  - u ≠ 0. Otherwise m_1 = … = m_4 = 0. With four distinct nodes this puts θ on node 0. For m = 2 it gives zero node sums of θ, hence θ_i(τ_i − τ_i′) = 0. Both contradict full support.
  - Row 6 gives m_k = u^{k+1}/((k+1)σ_6). Row 7, with s = σ_7/σ_6, a′ = a_76/u and t = c_7/u, reads s + (k+1)a′ = t^{k+1} for k = 1..4.
  - So a′ = t³ − t² = t⁴ − t³, hence t²(t−1)² = 0.
  - t = 1 gives a′ = 0 and s = 1, so row 7 = row 6. t = 0 gives a zero row 7. Both are equal rows. ∎

So π_5 = 1. For w ∈ D_4, Aw ∈ D_5 gives (Aw)_i = κ(w)·c_iD(c_i) on J. Hence a_i|_T = σ_iθ + c_iD(c_i)κ̃. For ρ ∈ R, (ρA)|_T = (ρ·σ)θ, since ρ kills functions of the node. So N_6 = ker(ρ ↦ ρ·σ).

### 3.5 Proposition 43C

Put x = c_11.

**Stage 10 lies in a group [PROOF].** If not, Δ_2(10) = 0 and (T) give b_11(x − 1)a_{11,10} + b_10(1 − c_10)²/2 = 0, so a_{11,10} ≠ 0. But Δ_2A ∈ R vanishes at stage 10, and (Δ_2A)(10) = Δ_2(11)a_{11,10}. Contradiction.

**No top block [PROOF].** Let g be {10, 11} or {9, 10, 11}. Stage 1 ∉ g, so x ≠ 0.
- Δ_r has zero sum on g for r = 2, 3. Summing (T) over g, only stages of g contribute: (x^{r−1} − 1)Σ′ + B_gG_r(x) = 0, where Σ′ is the weighted sum of the entries inside g.
- The 2×2 determinant is −(x−1)⁴/6 ≠ 0, so B_g = 0. This contradicts Lemma 43.2. ∎

So the groups are (Sh-P) or (Sh-T).

**In (Sh-T) [PROOF].**
- Δ_2A ∈ R has entry 0 at stage 11, so Δ_2A = Δ_2(11)a_{11,10}(e_10 − e_p). It is nonzero by Lemma 42.1, so a_{11,10} ≠ 0.
- If Δ_3 = αΔ_2, stages 11 and 10 give b_11a_{11,10}(x − 1)²/3 = 0. So Δ_3 ∉ ℝΔ_2 and R = span(Δ_2, Δ_3).
- Stage 9 is single. Put w = c_9 and X = b_11a_{11,9} + b_10a_{10,9}. Then Δ_2(9) = Δ_3(9) = 0 read (x^{r−1} − 1)X + b_9G_r(w) = 0, so G_3(w) = (x + 1)G_2(w), that is w = (3x − 1)/2.
- Then Δ_4(9) = b_9(1 − w)²(1 − x)²/16 ≠ 0, so Δ_4|_T ≠ 0. ∎

**In (Sh-P) [PROOF].** Δ_2A = Δ_2(11)a_{11,10}(e_10 − e_r). If Δ_2 vanishes on {r, 10}, then a_{11,10} ≠ 0.

### 3.6 What a member needs at levels 5 and 6

- **Quadrature.** The nodes are 0, x_1..x_4, 1, with Π(t − x_k) orthogonal to quadratics for the weight t(1 − t). This is a one-parameter family.
- **Rows** [PROOF from 43B]. Put I(t) = (t^{k+1}/(k+1))_{k=1..4} and V(t) = (t^k)_{k=1..4}. There are two fixed vectors m, n′ ∈ ℝ⁴, the moments of θ and of κ̃ (the latter shifted by κ_5 in the last entry), with

  (W) I(c_i) − Σ_{l∈J, 1<l<i} a_ilV(c_l) = σ_im + c_iD(c_i)n′ for every i ∈ J.

  Stages of a group have equal left sides up to (σ_i − σ_i′)m.
- **Level 6.** σ is not constant on the groups, and Δ_2·σ = 0.
- **Columns.** D(1). Δ_2 and Δ_3 vanish at single stages and on T. Δ_2A ∈ R.

I give no count of unknowns against equations. The group equalities are not yet written as independent equations.

**[CONJECTURE]** (Sh-T) is empty, because c_9 = (3c_11 − 1)/2 and one more second-node relation overdetermine the one-parameter node family.

## 4. Computations to run

**Script AS.**

*Purpose.* Exact check of the algebra used above:
- the top-block determinant, the second-node relation and the value of Δ_4(9);
- the elimination of rows 6, 7 in Proposition 43B;
- dim R = 2, and R being C-invariant exactly for five node values (step 4 of 43A(b)), on four group patterns;
- Lemma 43.3 on a blown-up random explicit tableau: class-constant stage values up to degree 5, and equal b-pairings;
- the formulas for θ in Lemma 43.1 and the rank determinant.

*Confirming outcome.* ALL PASS.

*Refuting outcomes.* A FAIL in the "R" lines breaks Theorem 43A(b). A FAIL in the "rows 6,7" line breaks Proposition 43B. A FAIL in the top-block or second-node lines breaks Proposition 43C.

*Not checked.* The logic of 43A, and the inputs 13A, 14B, 22A/22B, 8E.

*Expected time.* Under 30 seconds.

```python
import sympy as sp, random
from fractions import Fraction as Fr
Rt = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(e)) == 0
x, w, b11, t = sp.symbols('x w b11 t')
def G(r, z): return (1 - z) - (1 - z**r)/sp.Integer(r)

# Part 1: Proposition 43C
M = sp.Matrix([[(x - 1)*b11, G(2, x)], [(x**2 - 1)*b11, G(3, x)]])
check('top block: det = -b11 (x-1)^4/6', Z(M.det() + b11*(x - 1)**4/6))
check('second node: G3(w)-(x+1)G2(w) = (1-w)^2 (1+2w-3x)/6',
      Z(G(3, w) - (x + 1)*G(2, w) - (1 - w)**2*(1 + 2*w - 3*x)/6))
w0 = (3*x - 1)/2
check('Delta_4(9)/b_9 = (1-w)^2 (1-x)^2/16 at w = (3x-1)/2',
      Z((G(4, w) - (1 + x + x**2)*G(2, w) - (1 - w)**2*(1 - x)**2/16).subs(w, w0)))
check('Delta_3 = alpha Delta_2 at stage 10: x+1-2(2+x)/3 = (x-1)/3',
      Z(x + 1 - 2*(2 + x)/3 - (x - 1)/3))

# Part 2: Proposition 43B, rows 6 and 7
a_ = t**3 - t**2
s_ = t**2 - 2*a_
r3 = sp.expand(s_ + 4*a_ - t**4); r4 = sp.expand(s_ + 5*a_ - t**5)
check('rows 6,7: k=2 holds identically', Z(s_ + 3*a_ - t**3))
check('rows 6,7: gcd of the k=3,4 residuals is t^2 (t-1)^2',
      Z(sp.gcd(r3, r4) - t**2*(t - 1)**2) or Z(sp.gcd(r3, r4) + t**2*(t - 1)**2))
check('rows 6,7: t=0 gives (s,a)=(0,0), t=1 gives (1,0)',
      (s_.subs(t, 0), a_.subs(t, 0), s_.subs(t, 1), a_.subs(t, 1)) == (0, 0, 1, 0))

# Part 3: the space R
rnd = random.Random(43)
def nodes(k):
    out = []
    while len(out) < k:
        v = Rt(rnd.randint(-9, 9), rnd.randint(2, 11))
        if v != 1 and v not in out:
            out.append(v)
    return out
for sizes in [(3, 1, 1, 1, 1), (2, 2, 1, 1, 1), (2, 1, 1, 1, 1, 1), (1,)*7]:
    nd = nodes(len(sizes))
    c = [nd[g] for g, mlt in enumerate(sizes) for _ in range(mlt)]
    V = sp.Matrix(5, 7, lambda k, i: c[i]**k)
    ns = V.nullspace()
    Rm = sp.Matrix.hstack(*ns).T
    inv = sp.Matrix.vstack(Rm, Rm*sp.diag(*c)).rank() == Rm.rank()
    check('R, pattern %s: dim = 2' % (sizes,), len(ns) == 2)
    check('R, pattern %s: C-invariant iff five node values' % (sizes,),
          inv == (len(sizes) == 5))

# Part 4: Lemma 43.3 on a blown-up tableau
cls = [0, 1, 2, 3, 2, 3, 4]; n, nc = 7, 5
def fr(): return Fr(rnd.randint(-5, 5), rnd.randint(1, 4))
As = [[fr() if K < I else Fr(0) for K in range(nc)] for I in range(nc)]
bs = [fr() for _ in range(nc)]
A = [[Fr(0)]*n for _ in range(n)]
for i in range(n):
    for K in range(nc):
        L = [j for j in range(i) if cls[j] == K]
        if not L:
            continue
        parts = [fr() for _ in L[:-1]]
        parts.append(As[cls[i]][K] - sum(parts, Fr(0)))
        for j, p in zip(L, parts):
            A[i][j] = p
b = [Fr(0)]*n
for K in range(nc):
    L = [j for j in range(n) if cls[j] == K]
    parts = [fr() for _ in L[:-1]]
    parts.append(bs[K] - sum(parts, Fr(0)))
    for j, p in zip(L, parts):
        b[j] = p
def gen(Am, N, maxd):
    Vd = {0: [[Fr(1)]*N]}
    for d in range(1, maxd + 1):
        new = [[sum((Am[i][j]*v[j] for j in range(N)), Fr(0)) for i in range(N)]
               for v in Vd[d - 1]]
        for p in range(1, d//2 + 1):
            for v in Vd[p]:
                for u in Vd[d - p]:
                    new.append([v[i]*u[i] for i in range(N)])
        Vd[d] = new
    return [v for d in range(maxd + 1) for v in Vd[d]]
E = gen(A, n, 5); Es = gen(As, nc, 5)
print('expressions generated:', len(E), flush=True)
check('reduction: stage values are class-constant and equal the reduced ones',
      len(E) == len(Es) and all(v[i] == vs[cls[i]] for v, vs in zip(E, Es) for i in range(n)))
check('reduction: b.v = b*.v* for every expression',
      all(sum((b[i]*v[i] for i in range(n)), Fr(0)) ==
          sum((bs[K]*vs[K] for K in range(nc)), Fr(0)) for v, vs in zip(E, Es)))

# Part 5: Lemma 43.1
t1, t2, t3, t4 = sp.symbols('t1:5')
th = sp.Matrix([[(t3 - t4)/t1, -(t3 - t4)/t2, -(t1 - t2)/t3, (t1 - t2)/t4]])
D4 = sp.Matrix([[t1, t2, 0, 0], [0, 0, t3, t4], [t1**2, t2**2, t3**2, t4**2]])
check('m = 2: theta kills D_4 and D_4 has rank 3',
      all(Z(e) for e in (D4*th.T)) and D4.rank() == 3)
cs = sp.symbols('c1:5')
th3 = [1/((t1, t2, t3, t4)[j]*sp.prod([cs[j] - cs[l] for l in range(4) if l != j]))
       for j in range(4)]
check('m >= 3: theta_j = 1/(tau_j Pi\'(c_j)) kills tau, c tau, c^2 tau',
      all(Z(sum(th3[j]*(t1, t2, t3, t4)[j]*cs[j]**k for j in range(4))) for k in range(3)))
pa, pb, pp, pq = sp.symbols('pa pb pp pq')
check('rank on stages 2,3,4: det = ab(b-a)(q-p)',
      Z(sp.Matrix([[pa, pb, pb], [pa**2, pb**2, pb**2], [0, pp, pq]]).det()
        - pa*pb*(pb - pa)*(pq - pp)))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 44, 2026-12-10 17:00, 17 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. **Sub-leaf L-W4 with z = 4 is empty**, in the main case (Theorem 44A) and in the residual (X) (Proposition 44B). Session 43's shapes (Sh-T) and (Sh-P) die by one uniform argument on the columns of stages 8 and 9. The proof is about a page, has not been refereed, and Script AV checks its algebra only.

**The tool.** For a cubic φ = q_1 + q_2t + q_3t² + q_4t³ put Δ_φ = q_2Δ_2 + q_3Δ_3 + q_4Δ_4 and I_y(φ) = ∫_y^1 φ. With D(1),

Δ_φ(i) = Σ_{t>i} b_t φ(c_t) a_ti − b_i I_{c_i}(φ).

On cubics the four functionals δ_w, δ_1, I_w, I_y are independent for w ≠ 1 and y ∉ {w, 1} (Lemma 44.1). In the leaf, the classes of stages 9 and 8 give two functional identities whose left sides lie in span(Λ, δ_1) and span(δ_{c_9}, Λ, δ_1), with one fixed functional Λ. The lemma then forces the total weight at the node of stage 8 to vanish.

**Established this session** (12 stages, order 9, D(1), M = 0, m ≥ 2, z = 4, so T = Z has four stages).

- **Session 43 [CHECKED]:** Lemmas 43.1 to 43.3, Theorem 43A, Propositions 43B, 43C. No error.
- **Lemma 44.1 [PROOF].** The kernel cubic of δ_w, δ_1, I_w is (t−1)(t−w)(t−(1+w)/2), and its I_y is −(1−y)²(y−w)²/4.
- **Lemma 44.2 [PROOF].** Class sums: for a set K of stages, Σ_{i∈K} Δ_φ(i) = Σ_t b_t φ(c_t) A*_{tK} − Σ_{i∈K} b_i I_{c_i}(φ), with A*_{tK} = Σ_{i∈K} a_ti.
- **Theorem 44A [PROOF, given 13A, 42B(a), 43A(b) steps 1–5, the first two claims of 43C, 43.2].** The main case (θ not on one node value) is empty: nine configurations, one argument.
- **Proposition 44B [PROOF, given 13A, 13C, 14.3, 22A, 42B(a)].** Residual (X) is empty.
  - If θ ∈ N_5, rows i and i′ are equal, or row 5 is a zero row.
  - If θ ∉ N_5, R is C-invariant and the argument of 44A runs with ν = 0.
- **Lemma 44.3 [PROOF].** In L-W4 with b_1 ≠ 0 and any z: the sequence 0 → R → 𝒩 → Ann(D_4) ⊂ (ℝ^Z)* → 0 is exact, with dimensions 6 − z, 3, z − 3. So z ≤ 6. R is the space of rows on the weighted stages below 12 that kill quartics.

**What this session changed.**

- L-W4 is now open only for z ≥ 5: z ∈ {5, 6} with b_1 ≠ 0, and the sub-case b_1 = 0.
- Session 43's amendment for G is withdrawn: its concentrated shape at z = 4 is empty.
- Theorem 44A does not use Proposition 43B, Lemma 43.3 (Butcher), the row system (W), or "two τ-values per node". The dichotomy main case / (X) is by the support of θ alone, so the corner of pattern (a,b,b,a) left open in session 43 is covered.

**Where 12 stages is used.** In dim 𝒩 = 3 (13A), which makes 𝒩/R one-dimensional, and in |J′| = 7, which makes dim R = 2 and forces R to be C-invariant. No stored tableau satisfies the hypotheses (all have z = 3 and W_4 ≠ 0), so nothing can be calibrated on them.

**Resting on what.**

- Hand proofs of 13A, 42.1/42B(a) and 43A(b), 43C, 43.2, all re-read here.
- W_4 = 0 for M = 0, m ≥ 2 (14B, 22A/22B) and τ = Q(c) on T for m ≥ 3 (13C), quoted from the STATEs.
- No statement of Fang beyond Lemma 6 (no equal rows) and Lemma 8.

**Agenda.**

- D2: unchanged. L-α = (X1-67), Script AN pending.
- E:
  - L-P1: empty (40A).
  - L-W4, z = 4: **empty (44A, 44B)**.
  - L-W4, z ≥ 5: open, framed by Lemma 44.3.
  - L-α3Z, L-L2, L-K, L-M1m3: open.
- F: unchanged.
- G: sessions 51–52.

**Plan** (10 sessions after this one).

- 45: referee 44A; L-W4 with z = 5.
- 46: L-W4 with z = 6, and b_1 = 0.
- 47–48: L-α3Z.
- 49–50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53: buffer and (X1-67).

**Where session 45 should start: L-W4 with z = 5, b_1 ≠ 0.**

1. By Lemma 44.3, dim R = 1 and 𝒩 maps onto the 2-dimensional Ann(D_4). J′ has six stages. Either it has five node values and R = ℝ(e_j − e_j′), two weighted stages agreeing on E_4; or it has six distinct nodes and R is the full-support Lagrange row.
2. N_5 ∩ 𝒩 has dimension ≥ 2 (42B(a)) and contains Δ_2, cΔ_2, Δ_3, Δ_2A. Decide which rows of Ann(D_4) are restrictions of N_5-rows. Session 43's step (a) is the model: λ ∈ Ann(D_4) lifts to N_5 only if c∘λ ∈ Ann(D_4).
3. Then run the two-column test of 3.4 on stages 8 to 11, all weighted because Z ⊂ {1, …, 7}. It needs Δ_2 and Δ_3 with zero class sums on J′, and Δ_4 equal to one fixed row difference modulo such rows. If 𝒩 restricted to J′ is too large for that, the first extra row is the object to compute.

```json
{"session": 44, "item": "E",
 "verdict": "Leaf L-W4, sub-leaf z = 4, is empty (hand proof, Theorem 44A and Proposition 44B; Script AV checks the algebra). Tool: with D(1), Delta_phi(i) = sum_t b_t phi(c_t) a_ti - b_i int_{c_i}^1 phi for cubics phi, and on cubics the functionals delta_w, delta_1, I_w, I_y are independent (kernel cubic (t-1)(t-w)(t-(1+w)/2), I_y of it = -(1-y)^2 (y-w)^2/4). In the main case N_4^0 = R + R(a_10 - a_r) with r the lower partner of stage 10, so Delta_4 = nu (a_10 - a_r) mod R; with Delta_2 A in R the class sums over the classes of stages 9 and 8 read u Lambda + A delta_1 = B_9 I_{c_9} and C delta_{c_9} + d Lambda + A' delta_1 = B_8 I_{c_8} in all nine configurations of shapes (Sh-T), (Sh-P), which forces the total weight B_8 at the node of stage 8 to vanish, against the six-node quadrature lemma. Residual (X) (stage 5 or 6 copies a lower T-stage on E_4): if theta is in N_5 two rows coincide or row 5 is zero; if not, R is C-invariant and the same argument runs with nu = 0. Lemma 44.3: in L-W4 with b_1 != 0, 0 -> R -> N_4^0 -> Ann(D_4) -> 0 is exact with dims 6-z, 3, z-3, so z <= 6. Session 43 re-derived, no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 with z = 4 empty (44A, 44B); open: L-W4 with z = 5, 6 (framed by Lemma 44.3) and b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); session 43's amendment withdrawn; rewrite in sessions 51-52"},
 "next": "E: referee Theorem 44A, then L-W4 with z = 5 (Lemma 44.3 frame, two-column test on stages 8-11)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 43.2 [CHECKED].** With |V| ≤ 5, p = t(t−1)g² has degree ≤ 8, vanishes on V, and ∫p < 0. With |V| = 6 and B_x = 0 at an interior x, drop x from g. Stage 1 is weighted because Z = T.

**Theorem 43A(a), (b) [CHECKED].**
- E_4 = P_4(c) ⊕ D_4 with D_4 ⊂ ℝ^T, so every ρ ∈ N_4 has ρ|_T ∈ ℝθ.
- For ρ ∈ N_5, ρ kills c∘D_4, so λ(c∘θ) ∈ ℝθ, and λ = 0 in the main case.
- dim R = 7 − 5 = 2.
- Δ_2, cΔ_2, Δ_2A lie in N_5 ∩ 𝒩 ⊂ R and span ≥ 2 dimensions (42B(a), re-read: top entry of Δ_2A is 0, then Lemma 42.1). So N_5 ∩ 𝒩 = R.
- cR ⊂ R, hence five node values on J′, node 1 only at stage 12, and R is the space of zero-class-sum rows.
- Step 6 (N_5 = R) holds.

**43A(e), Lemma 43.3, Proposition 43B [CHECKED].**
- The reduced method is explicit (order the classes by least member) and has 10 stages.
- In 43B, rows 6 and 7 give a′ = t³ − t² = t⁴ − t³, so t²(t−1)² = 0 and two rows coincide.
- These are correct. They are not used below.

**Proposition 43C [CHECKED].**
- Stage 10 single would give a_{11,10} ≠ 0 from Δ_2(10) = 0, against (Δ_2A)(10) = Δ_2(11)a_{11,10} = 0.
- Top block: (x^{r−1} − 1)Σ′ + B_gG_r(x) = 0 for r = 2, 3 has determinant −(x−1)⁴/6, so B_g = 0, against 43.2.
- So the shapes are (Sh-P) and (Sh-T) with p ≤ 8.

**Remark.** In both shapes the lower group member may be stage 1 (node 0), where 43.2 says nothing. That is harmless below: the two classes used contain stage 8 or 9 and not stage 1. Session 43's conjectured route for (Sh-T), through the row system (W), turns out not to be needed.

## 3. Work

### 3.1 Setting

12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows, dim 𝒩 = 3 (13A). M = 0, m ≥ 2, z = 4, so T = Z is {2,3,4,5} or {2,3,4,6}. J′ is the set of weighted stages below 12; it contains 8, 9, 10, 11. θ spans Ann(D_4) in (ℝ^T)*. R is the space of rows on J′ killing 1, …, c⁴; dim R = 2 and R ⊂ 𝒩.

A *class* is a maximal set of stages of J′ sharing a node; B_K is its weight sum. For a set K of stages, A*_{tK} = Σ_{i∈K} a_ti.

### 3.2 Two lemmas

**Lemma 44.1 [PROOF].** Let w ≠ 1 and y ∉ {w, 1}. On the 4-dimensional space of cubics, δ_w, δ_1, I_w, I_y are independent.

*Proof.* A cubic killed by δ_w and δ_1 is (t−1)(t−w)ℓ with ℓ of degree ≤ 1. Put m = (1+w)/2. Then ∫_w^1 (t−1)(t−w)(t−m) = 0 by symmetry, and ∫_w^1 (t−1)(t−w) = −(1−w)³/6 ≠ 0. So I_w kills it only if ℓ(m) = 0. The common kernel is spanned by φ_0 = (t−1)(t−w)(t−m).

Put F(y) = I_y(φ_0). Then F′ = −φ_0, and the derivative of −(1−y)²(y−w)²/4 is −(y−1)(y−w)(y−m). Both vanish at y = 1. So F(y) = −(1−y)²(y−w)²/4 ≠ 0. ∎

(The determinant in the basis 1, t, t², t³ is (1−w)⁴(1−y)²(y−w)²/24.)

**Lemma 44.2 [PROOF].** With D(1), for every cubic φ and stage i: Δ_φ(i) = Σ_{t>i} b_t φ(c_t) a_ti − b_i I_{c_i}(φ). Hence Σ_{i∈K} Δ_φ(i) = Σ_t b_t φ(c_t) A*_{tK} − Σ_{i∈K} b_i I_{c_i}(φ).

*Proof.* Δ_r(i) = Σ_t b_t c_t^{r−1} a_ti − b_i ∫_{c_i}^1 t^{r−1}. Add q_r times this for r = 1..4; the r = 1 term is q_1Δ_1 = 0. ∎

### 3.3 The frame in the main case

From 43A(b) and 43C, re-checked in section 2:
- J′ has five classes, none at node 1.
- R is the space of rows on J′ with zero class sums; R = N_5 ∩ 𝒩 ∋ Δ_2, Δ_3, Δ_2A.
- Stages 10 and 11 lie in groups, with no top block. So the classes K_9 of stage 9 and K_8 of stage 8 are different, and each is a single stage or contains stage 10 or 11.

Notation: x = c_11, α = Δ_2(11) = b_11(1−x)²/2 ≠ 0, β = Δ_2(10). Let r ≤ 9 be the lower partner of stage 10, and p ≤ 9 that of stage 11. In (Sh-T), p = r ≤ 8. On stages 9, 10, 11, Δ_2 = γe_9 + βe_10 + αe_11 with γ = −β if r = 9, γ = −α if p = 9 ≠ r, and γ = 0 if stage 9 is single.

**Step 1 [PROOF]. 𝒩 = R ⊕ ℝρ with ρ = a_10 − a_r.**
- e_10 − e_r ∈ R ⊂ N_5, so ρ kills E_4. It vanishes at stage 12, so ρ ∈ 𝒩.
- ρ has zero entries at columns 10 and 11. A row of R with those two entries zero is zero, in both shapes. So ρ ∈ R would give equal rows 10 and r.
- dim 𝒩 = 3 and dim R = 2.

So Δ_4 = r′ + νρ with r′ ∈ R and some number ν. For every cubic φ, the row Δ_φ − q_4νρ lies in R and has zero class sums.

**Step 2 [PROOF]. Class K_9.** Stages contributing to its columns are 10, 11, 12. Put u = A*_{10,K_9} and u′ = A*_{11,K_9}.
- A*_{r,K_9} = A*_{p,K_9} = 0, because p, r ≤ 9.
- The class sum of Δ_2A ∈ R gives αu′ + βu = 0.
- The class sum of ρ is u.

Lemma 44.2 gives, for all cubics,

(K9) u·Λ + A_9·δ_1 = B_{K_9}·I_{c_9}, with Λ = b_10δ_{c_10} − (b_11β/α)δ_x − νq_4

and A_9 = b_12A*_{12,K_9}. Λ depends only on global constants.

**Step 3 [PROOF]. Class K_8.** Contributing stages are 9, 10, 11, 12. Put u = A*_{10,K_8} and u′ = A*_{11,K_8}; note A*_{9,K_8} = a_98. Three cases.
- *Stage 9 single.* αu′ + βu = 0 and the ρ-sum is u. The left side is b_9a_98δ_{c_9} + uΛ + A′δ_1.
- *r = 9* (so c_9 = c_10). Put d = u − a_98. Then αu′ + βd = 0 and the ρ-sum is d. The left side is (b_9 + b_10)a_98δ_{c_9} + dΛ + A′δ_1.
- *p = 9 ≠ r* (so c_9 = x). Then α(u′ − a_98) + βu = 0 and the ρ-sum is u. The left side is (b_9 + b_11)a_98δ_x + uΛ + A′δ_1.

In all three cases

(K8) B_{K_9}a_98·δ_{c_9} + d·Λ + A′·δ_1 = B_{K_8}·I_{c_8} on cubics.

This holds whether K_8 is {8}, {8,10}, {8,11} or {8,10,11}. The entry a_{11,10} sits inside u′ when 10 ∈ K_8.

### 3.4 Theorem 44A

**Theorem 44A [PROOF].** The main case of L-W4 with z = 4 is empty.

*Proof.* K_8 and K_9 do not contain stage 1, so their nodes are interior. Hence B_{K_8} ≠ 0 and B_{K_9} ≠ 0 (43.2, or b ≠ 0 for a single stage). Also c_9 ≠ 1, c_8 ≠ 1 and c_8 ≠ c_9.

Take a nonzero cubic φ_0 killed by δ_{c_9}, Λ and δ_1.
- (K9) gives B_{K_9}I_{c_9}(φ_0) = 0, so I_{c_9}(φ_0) = 0.
- By Lemma 44.1 with w = c_9, φ_0 is a multiple of the kernel cubic, and I_{c_8}(φ_0) ≠ 0.
- (K8) gives B_{K_8}I_{c_8}(φ_0) = 0, so B_{K_8} = 0. Contradiction. ∎

**Cross-check by hand, (Sh-T) with p ≤ 7 [CHECKED].** Put h = 1 − x.
- Column 9 alone gives c_9 = (3x−1)/2 (session 43) and Δ_4(9) = 9b_9h⁴/64.
- Then Λ = k(δ_x − (h³/8)q_4), and the cubic killed by δ_{c_9}, δ_1, Λ is (t−1)(t−c_9)(t−e) with e = x + h/4.
- That is the midpoint of [c_9, 1], as Lemma 44.1 predicts. Column 8 then forces c_8 ∈ {c_9, 1}.

### 3.5 Proposition 44B: residual (X)

In (X), θ is supported on one node value.
- For m ≥ 3 this is the case of three node values on T. θ∘τ kills 1, c, c², so it has zero node sums; τ = Q(c) on T (13C). So θ = e_i − e_i′ with c_i = c_i′.
- For m = 2, θ on the group {i, i′} gives θ_iτ_i + θ_i′τ_i′ = 0 and θ_iτ_i² + θ_i′τ_i′² = 0. So τ_i = τ_i′ and again θ = e_i − e_i′.

Take i < i′. D_4 = {w ∈ ℝ^T : w_i = w_i′}, so θ ∈ N_4 and θ ∈ 𝒩. Since θ ∉ R, **𝒩 = R ⊕ ℝθ**.

**Case A: θ ∈ N_5 [PROOF].**
- a_i − a_i′ kills E_4 and vanishes at stage 12, so a_i − a_i′ = r + λθ with r ∈ R.
- At column i′ the left side is 0 and the right side is −λ. So λ = 0, and a_i − a_i′ = r is supported on J′ ∩ {1, …, i′−1}.
- *T = {2,3,4,5}.* That set is {1}. A row r_1e_1 killing 1 is zero, so rows i and i′ are equal. Contradiction.
- *T = {2,3,4,6}* (m ≥ 3 by 22A, i′ = 6). The set is {1, 5}. Either r = 0, or c_5 = 0 and e_5 − e_1 ∈ R ⊂ N_4.
  - In the second case row 5, supported on stages 1 to 4, kills E_3 ∋ 1, c, c², c³, τ.
  - c_2, c_3, c_4 are distinct (14.3). If none is 0, row 5 is zero.
  - If c_j = 0, row 5 = κ(e_j − e_1) and κτ_j = 0 with τ_j ≠ 0.
  - Either way row 5 equals row 1. Contradiction.

**Case B: θ ∉ N_5 [PROOF].**
- The projection 𝒩 → R along θ is injective on N_5 ∩ 𝒩, which has dimension ≥ 2 (42B(a)). So every element of R is the J′-part of a row ρ ∈ N_5 ∩ 𝒩.
- cρ ∈ 𝒩, and cθ = c_iθ, so c·(J′-part) ∈ 𝒩 with zero T-part, hence in R. So R is C-invariant.
- Steps 4 and 5 of 43A(b) apply: five classes, none at node 1, and R is the space of zero-class-sum rows.
- The J′-parts of Δ_2, Δ_3, Δ_4, Δ_2A all lie in R.
- 43C's two arguments use only these class sums and 43.2, so the shapes are (Sh-P) and (Sh-T).
- Steps 2 and 3 of 3.3 hold with ν = 0. The T-stages do not enter columns 8 and 9, because T ⊂ {2, …, 6}.
- The proof of Theorem 44A gives B_{K_8} = 0. Contradiction. ∎

**Corollary 44C [PROOF, given the inputs listed in the STATE].** L-W4 has no member with z = 4.

### 3.6 Lemma 44.3: the frame for z ≥ 5

**Lemma 44.3 [PROOF].** In L-W4 (M = 0, m ≥ 2, W_4 = 0, D(1)) with b_1 ≠ 0, let J′ be the set of weighted stages below 12 and R the space of rows on J′ killing quartics. Then restriction to Z gives an exact sequence 0 → R → 𝒩 → Ann(D_4) → 0, with dim R = 6 − z and dim Ann(D_4) = z − 3. In particular z ≤ 6.

*Proof.*
- D_4 ⊂ ℝ^Z, so the restriction of a row of N_4 to Z lies in Ann(D_4), of dimension z − 3.
- A row of 𝒩 vanishing on Z is supported on J′ and kills P_4(c), so it lies in R. Conversely R ⊂ 𝒩.
- By 43.2, J′ has at least five node values, so |J′| = 11 − z ≥ 5 and dim R = 11 − z − 5.
- 3 = dim 𝒩 ≤ (6 − z) + (z − 3) = 3, so the restriction is onto. ∎

**[SKETCH] What it gives.**
- z = 5: R is one row. It is e_j − e_j′ if J′ has five node values, or the Lagrange row 1/Π′(c_i) on six distinct nodes.
- z = 6: R = 0, the five stages of J′ have distinct nodes, and every row of 𝒩 is determined by its Z-part.
- In both, stages 8 to 11 are weighted if b_1 ≠ 0, so Lemma 44.2 applies to their columns.

## 4. Computations to run

**Script AV.**

*Purpose.* Exact check of the algebra of section 3:
- Lemma 44.1: the kernel cubic, F(y), and the 4 × 4 determinant.
- Steps 2 and 3 of 3.3: in each of the nine configurations, the class sums of Δ_φ − q_4νρ over K_9 and K_8, built from Lemma 44.2 with symbolic entries a_ti, equal the unified forms (K9), (K8) plus (b_11φ(x)/α) times the class sum of Δ_2A.
- The hand cross-check of (Sh-T) with p ≤ 7.

*Confirming outcome.* ALL PASS (23 lines).

*Refuting outcomes.* A FAIL in Part 1 breaks Lemma 44.1. A FAIL in a "class K9/K8" line breaks Theorem 44A in that configuration.

*Not checked.* The frame (13A, 43A(b), 43C, 43.2), Step 1, and Proposition 44B's Case A.

*Expected time.* Under 20 seconds.

```python
import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(sp.expand(e))) == 0
t, x, y, w, v = sp.symbols('t x y w v')
q = sp.symbols('q1:5')
phi = lambda z: sum(q[k]*z**k for k in range(4))
I = lambda z: sp.integrate(phi(t), (t, z, 1))

# Part 1: Lemma 44.1
m = (1 + w)/2
phi0 = (t - 1)*(t - w)*(t - m)
check('kernel cubic: integral over [w,1] is 0', Z(sp.integrate(phi0, (t, w, 1))))
check('integral of (t-1)(t-w) over [w,1] = -(1-w)^3/6',
      Z(sp.integrate((t - 1)*(t - w), (t, w, 1)) + (1 - w)**3/6))
check('F(y) = -(1-y)^2 (y-w)^2/4',
      Z(sp.integrate(phi0, (t, y, 1)) + (1 - y)**2*(y - w)**2/4))
basis = [sp.Integer(1), t, t**2, t**3]
ev = lambda z: [sp.sympify(p).subs(t, z) for p in basis]
In = lambda z: [sp.integrate(p, (t, z, 1)) for p in basis]
M = sp.Matrix([ev(w), ev(1), In(w), In(y)])
check('det(delta_w, delta_1, I_w, I_y) = (1-w)^4 (1-y)^2 (y-w)^2/24',
      Z(M.det() - (1 - w)**4*(1 - y)**2*(y - w)**2/24))

# Part 2: Steps 2 and 3 in the nine configurations
al, be, nu = sp.symbols('alpha beta nu')
b = {i: sp.Symbol('b%d' % i) for i in range(8, 13)}
a = {(i, l): sp.Symbol('a%d_%d' % (i, l)) for l in range(8, 12) for i in range(l + 1, 13)}
node = {'s8': v, 's9': w, 'X': x, 'Y': y}
def run(name, lab):
    c = {i: node[lab[i]] for i in range(8, 12)}
    c[12] = sp.Integer(1)
    K = lambda j: [i for i in range(8, 12) if lab[i] == lab[j]]
    K9, K8 = K(9), K(8)
    r = next((i for i in (8, 9) if lab[i] == lab[10]), None)
    d2 = {11: al, 10: be, 9: sp.Integer(0)}
    if lab[9] == lab[10]:
        d2[9] = -be
    elif lab[9] == lab[11]:
        d2[9] = -al
    As = lambda i, KK: sum((a[(i, l)] for l in KK if l < i), sp.Integer(0))
    B = lambda KK: sum(b[i] for i in KK)
    rho = lambda KK: As(10, KK) - (As(r, KK) if r else 0)
    S = lambda KK: (sum(b[i]*phi(c[i])*As(i, KK) for i in range(9, 13))
                    - sum(b[i]*I(c[i]) for i in KK) - q[3]*nu*rho(KK))
    Zs = lambda KK: sum(d2[i]*As(i, KK) for i in (9, 10, 11))
    Lam = b[10]*phi(c[10]) - b[11]*be/al*phi(x) - nu*q[3]
    p9 = As(10, K9)*Lam + b[12]*As(12, K9)*phi(1) - B(K9)*I(c[9])
    p8 = (B(K9)*a[(9, 8)]*phi(c[9]) + rho(K8)*Lam
          + b[12]*As(12, K8)*phi(1) - B(K8)*I(c[8]))
    check(name + ': class K9 = %s has the form (K9)' % K9,
          Z(S(K9) - p9 - b[11]*phi(x)/al*Zs(K9)))
    check(name + ': class K8 = %s has the form (K8)' % K8,
          Z(S(K8) - p8 - b[11]*phi(x)/al*Zs(K8)))
configs = [
    ('Sh-T, p<=7',          {8: 's8', 9: 's9', 10: 'X', 11: 'X'}),
    ('Sh-T, p=8',           {8: 'X',  9: 's9', 10: 'X', 11: 'X'}),
    ('Sh-P, p,r<=7',        {8: 's8', 9: 's9', 10: 'Y', 11: 'X'}),
    ('Sh-P, r=8',           {8: 'Y',  9: 's9', 10: 'Y', 11: 'X'}),
    ('Sh-P, p=8',           {8: 'X',  9: 's9', 10: 'Y', 11: 'X'}),
    ('Sh-P, r=9, 8 single', {8: 's8', 9: 'Y',  10: 'Y', 11: 'X'}),
    ('Sh-P, r=9, p=8',      {8: 'X',  9: 'Y',  10: 'Y', 11: 'X'}),
    ('Sh-P, p=9, 8 single', {8: 's8', 9: 'X',  10: 'Y', 11: 'X'}),
    ('Sh-P, p=9, r=8',      {8: 'Y',  9: 'X',  10: 'Y', 11: 'X'}),
]
for name, lab in configs:
    run(name, lab)

# Part 3: hand cross-check, (Sh-T) with p <= 7
h = 1 - x
w0 = (3*x - 1)/2
e0 = x + h/4
cub = (t - 1)*(t - w0)*(t - e0)
check('cross-check: Lambda kills (t-1)(t-w)(t-e), e = x + h/4',
      Z(cub.subs(t, x) - h**3/8))
check('cross-check: e is the midpoint of [w, 1]', Z(e0 - (1 + w0)/2))
check('cross-check: Delta_4(9)/b_9 = 9 h^4/64',
      Z(-sp.integrate((t - 1)*(t - x)**2, (t, w0, 1)) - 9*h**4/64))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 45, 2026-12-10 17:10, 10 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. Leaf L-W4 with z = 5 and b_1 ≠ 0 is closed in two of its five sub-cases and framed in the other three.

- **Empty:** exactly four τ-stages plus one zero-weight stage off T (Theorem 45A).
- **Empty:** five τ-stages, two of which agree on E_4 in the way that makes them the only level-5 liftable direction (Theorem 45B).
- **Open:** three sub-leaves with |T| = 5, called (W5-a), (W5-b), (W5-c). (W5-a) is a rigid third-set-like shape and has not been refuted.

**The tool.** Session 44's argument on the columns of stages 8 and 9 is now one statement, Lemma 45.1, with hypotheses on stages 8 to 12 only. It does not need stages 8 to 11 to be weighted; it needs only the two class weights to be nonzero. Theorem 44A is the case ν free, and Proposition 44B(B) the case ν = 0.

**Established this session** (12 stages, order 9, D(1), M = 0, m ≥ 2, so W_4 = 0 and D_4 ⊂ ℝ^T).

- **Session 44 [CHECKED]:** Lemmas 44.1 to 44.3, Theorem 44A, Proposition 44B. No error in the theorems.
- **[ERROR, minor, in session 44's plan only]:** "stages 8 to 11 are all weighted because Z ⊂ {1, …, 7}" is unjustified for z = 5. T may contain a stage up to 10, and in Theorem 45B stage 10 is forced into T. Only b_11 ≠ 0 is automatic.
- **Lemma 45.1 (two-column lemma) [PROOF].** Statement in 3.2.
- **Lemma 45.2 (frame, z = 5, b_1 ≠ 0) [PROOF, given 13A, 42B(a), 43.2, 44.3].** Let Θ = Ann(D_4) ⊂ (ℝ^Z)* (dimension 2) and Θ_1 = {λ ∈ Θ : c∘λ ∈ Θ}. Every row of N_5 ∩ 𝒩 restricts into Θ_1. If dim Θ_1 = 1, then:
  - R = ℝ(e_j − e_j′) ⊂ N_5, with j < j′ two weighted stages that share a node and agree on E_5;
  - there are exactly six weighted node values, and node 1 occurs only at stage 12;
  - dim(N_5 ∩ 𝒩) = 2.
- **Theorem 45A [PROOF, given 13A, 13C, 14.3, 22A, 42B(a), 43.2].** z = 5, b_1 ≠ 0, |T| = 4 is empty. The fifth zero-weight stage e copies a weighted stage g on E_5, so J′ ∪ {e} has the class structure of z = 4, and Lemma 45.1 applies.
- **Theorem 45B [PROOF, same inputs].** z = 5, b_1 ≠ 0, Z = T, Θ_1 = ℝ(e_i − e_i′) is empty. This covers m ≥ 3 with exactly four node values on T, and m = 2 when two stages of the three-stage node group have equal τ. There stage 10 is forced to be the upper T-twin and stage 11 the upper weighted twin.
- **Proposition 45C [PROOF].** Data of the three open sub-leaves, in 3.5.

**What this session changed.** L-W4 with z = 5 and b_1 ≠ 0 is now open only when all five zero-weight stages lie in T, in three shapes:

- **(W5-a)** m ≥ 3, five distinct nodes on T. Then:
  - Δ_2 = α(e_11 − e_j): the D(2) defect sits on two weighted stages sharing a node, with opposite values;
  - e_j − e_11 ∈ N_6;
  - a_11 − a_j ∈ N_5 is nonzero at every stage of T;
  - 𝒩 = span(ε, ρ_1, cρ_1), and stage 10 is weighted.
- **(W5-b)** m ≥ 3, T on exactly three node values (Θ_1 = Θ).
- **(W5-c)** m = 2, three distinct τ-values on the three-stage group.

**Where 12 stages is used.** In dim 𝒩 = 3 and in |J′| = 6, which makes R one-dimensional. No stored tableau has W_4 = 0, so nothing can be calibrated.

**Resting on what.** Hand proofs of 13A, 42B(a), 43.2 and 44.1 to 44.3 (re-read); 13C, 14.3 and 22A quoted from STATEs; Butcher's bound for "an unused zero-weight stage is deletable". No statement of Fang beyond Lemmas 6 and 8.

**Agenda.**

- D2: unchanged. L-α = (X1-67), Script AN pending.
- E:
  - L-P1: empty (40A).
  - L-W4, z = 4: empty (44A, 44B).
  - L-W4, z = 5, b_1 ≠ 0: |T| = 4 empty (45A); pair sub-case of |T| = 5 empty (45B); (W5-a), (W5-b), (W5-c) open.
  - L-W4, z = 6 and b_1 = 0: open.
  - L-α3Z, L-L2, L-K, L-M1m3: open.
- F: unchanged.
- G: sessions 51 and 52.

**Plan** (8 sessions after this one).

- 46: (W5-a), then (W5-c) and (W5-b). Stop after one session and record what is left.
- 47: L-W4 with z = 6, and b_1 = 0.
- 48–49: L-α3Z.
- 50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53: buffer and (X1-67).

**Where session 46 should start: (W5-a).** Normalise ρ_1 = a_11 − a_j, so ρ_1(11) = 0 and ρ_1|_T = λ_1 has full support. Write Δ_3 = x_3ε + y_3ρ_1 and Δ_4 = x_4ε + y_4ρ_1 + w_4cρ_1, and put Ξ_c = y_3q_3 + (y_4 + w_4c)q_4 on cubics. For every stage i ∉ {j, 11}, Lemma 44.2 gives

Σ_{l>i} b_l a_li δ_{c_l} − b_i I_{c_i} = ρ_1(i)·Ξ_{c_i} on cubics.

1. Column 10 (if j ≠ 10): a_{11,10} ≠ 0, and the identity fixes y_3 and y_4 + w_4c_10 as functions of (x, c_10).
2. Column of the top T-stage t*: Σ_{l>t*} b_l a_{lt*} δ_{c_l} = λ_1(t*)Ξ_{c_t*}. A measure on the nodes above t* that kills 1 and t is prescribed on t² and t³.
3. ρ_1A ∈ 𝒩, and its entry at column 11 is 0, so ρ_1A ∈ span(ρ_1, (c − x)ρ_1).
4. j = 10: the pair {10, 11} is a top block for Δ_2 only; Δ_3 then gives y_3 a_{11,10} explicitly.

```json
{"session": 45, "item": "E",
 "verdict": "Leaf L-W4, z = 5, b_1 != 0: two of five sub-cases empty by hand proof, three framed. Two-column lemma (45.1, general form of session 44's argument, hypotheses on stages 8-12 only, zero weights allowed): if Delta_2, Delta_3, Delta_4 - nu(a_10 - a_r), Delta_2 A have zero sums over node sets K_9 (containing 9) and K_8 (containing 8) inside {8..11}, then one of the two class weights vanishes. Frame (45.2): rows of N_5 in N_4^0 restrict into Theta_1 = {lambda in Ann(D_4): c lambda in Ann(D_4)}; if dim Theta_1 = 1 then R = R(e_j - e_j') lies in N_5 (a weighted pair agreeing on E_5), six weighted node values. Theorem 45A: |T| = 4 (one zero-weight stage e off supp tau) is empty: e copies a weighted stage on E_5 and the z = 4 argument runs on J' + {e}. Theorem 45B: |T| = 5 with Theta_1 spanned by a pair difference (m >= 3 with four T-nodes; m = 2 with two equal tau in the triple) is empty: stage 10 is the upper T-twin, stage 11 the upper weighted twin, lemma 45.1 applies. Open: (W5-a) five distinct T-nodes, where Delta_2 = alpha(e_11 - e_j), e_j - e_11 in N_6, a_11 - a_j in N_5 with full support on T (third-set-like, not refuted); (W5-b) T on three node values; (W5-c) m = 2 with three tau-values on the triple. Session 44 re-derived, no error in its theorems; its plan's claim that stages 8-11 are weighted for z = 5 is unjustified. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 z = 4 empty (44A, 44B); L-W4 z = 5, b_1 != 0: |T| = 4 empty (45A), pair sub-case empty (45B), open (W5-a), (W5-b), (W5-c); open: L-W4 z = 6 and b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); rewrite in sessions 51-52"},
 "next": "E: L-W4 sub-leaf (W5-a) via the column identities with Xi_c (STATE, items 1-4), then (W5-c), (W5-b)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 44.1 [CHECKED].** A cubic killed by δ_w and δ_1 is (t−1)(t−w)ℓ. I_w kills it iff ℓ vanishes at (1+w)/2, by symmetry and ∫_w^1(t−1)(t−w) ≠ 0. F(y) = I_y(φ_0) and −(1−y)²(y−w)²/4 have the same derivative −φ_0(y) and both vanish at y = 1.

**Lemma 44.2 [CHECKED].** Δ_r(i) = Σ_t b_t c_t^{r−1} a_ti − b_i∫_{c_i}^1 t^{r−1} for r = 1..4, and Δ_1 = 0. The formula holds at zero-weight stages too. That is used below.

**Theorem 44A [CHECKED].** I re-derived it as Lemma 45.1 (section 3.2), with general K_9 and K_8.

- Step 1: ρ = a_10 − a_r kills E_4 because e_10 − e_r ∈ N_5. It vanishes at columns 10, 11 and 12. A zero-class-sum row with zero entries at 10 and 11 is zero in both shapes.
- Steps 2 and 3: the three cases for stage 9 are the three values Δ_2(9) ∈ {0, −β, −α}. In each, the coefficient functional of a_98 lies in B_{K_9}δ_{c_9} + ℝΛ.
- Final step: K_8 and K_9 do not contain stage 1, so the two class weights are nonzero by 43.2.

**Proposition 44B [CHECKED].**
- Case A: column i′ gives λ = 0. The difference of rows i and i′ is supported on J′ ∩ {1, …, i′−1} ⊂ {1, 5} and kills 1 and c. The only non-zero option is a multiple of e_5 − e_1 with c_5 = 0, which makes row 5 a zero row.
- Case B: projecting 𝒩 along θ is injective on N_5 ∩ 𝒩, and cθ = c_iθ, so R is C-invariant.
- For m = 2 with |T| = 4, (X) cannot occur at all, because τ_i ≠ τ_i′ on each node pair.

**Lemma 44.3 [CHECKED].** For z = 7 the set J′ has four stages, against the six weighted node values of 43.2. For z ≤ 6, dim R = 6 − z needs at least five node values on J′, which 43.2 gives.

**Remark.** The frame of 44A uses "stage 11 is weighted with c_11 ≠ 1" and "stages 8, 9, 10 are off T". Both hold for z = 4 because T ⊂ {2, …, 6}. They are not automatic for z ≥ 5 with |T| = 5; see the [ERROR] line in the STATE.

## 3. Work

### 3.1 Setting and frame

12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows, dim 𝒩 = 3 (13A). M = 0, m ≥ 2, b_1 ≠ 0, z = 5.

- T ⊂ Z, and D_4 ⊂ ℝ^T has dimension 3 (13C for m ≥ 3, 22A for m = 2).
- T ⊇ {2, 3, 4} and T meets {5, 6}; for m = 2, T ⊇ {2, 3, 4, 5}.
- J′ is the set of the six weighted stages below 12. R is the space of rows on J′ killing quartics.
- 𝒩⁵ := N_5 ∩ 𝒩. It contains Δ_2, cΔ_2, Δ_3, Δ_2A, and dim 𝒩⁵ ≥ 2 (42B(a)).
- res is restriction to Z. Θ = Ann(D_4) ⊂ (ℝ^Z)* has dimension 2, and 0 → R → 𝒩 → Θ → 0 is exact (44.3).

**Fact T11 [PROOF].** b_11 ≠ 0. If b_11 = 0, D(1) at column 11 gives a_{12,11} = 0, so stage 11 is unused and deletable, against Butcher. Likewise a zero-weight stage 10 has a_{11,10} ≠ 0, and then Δ_2(10) = b_11(c_11 − 1)a_{11,10}.

**Lemma 45.2 [PROOF].**
(a) res(𝒩⁵) ⊂ Θ_1 := {λ ∈ Θ : c∘λ ∈ Θ}.
(b) If dim Θ_1 = 1: R ⊂ N_5, dim 𝒩⁵ = 2, R = ℝε with ε = e_j − e_j′ and c_j = c_j′, the weighted node values are exactly six, and no stage of J′ has node 1.

*Proof.*
(a) A row of N_5 kills D_4 and c∘D_4.
(b) Step by step:
- res maps 𝒩⁵ (dimension ≥ 2) into a line, so 𝒩⁵ ∩ R ≠ 0.
- dim R = 1, so R ⊂ N_5 and dim 𝒩⁵ = 2.
- For r ∈ R the row c∘r kills E_4, vanishes at stage 12 and is supported on J′, so c∘r ∈ R. Hence R is spanned by a C-eigenvector: a row on one node value with zero sum.
- So J′ has five node values and one pair. By 43.2 there are at least six weighted node values, so node 1 is not on J′. ∎

**The five sub-cases.**
- |T| = 4, Z = T ∪ {e}: Θ = ℝθ ⊕ ℝe_e, with θ the annihilator of D_4 in ℝ^T. Θ_1 = ℝe_e in the main case (θ not on one node value). Θ_1 = Θ in case (X), where θ = e_i − e_i′.
- |T| = 5, m ≥ 3: Θ = {λ : λ∘τ kills P_2(c)} and Θ_1 = {λ : λ∘τ kills P_3(c)}, with τ = Q(c) on T. By the number of node values on T:
  - five: Θ_1 = ℝλ_1, with λ_1 of full support and cλ_1 ∉ Θ_1. This is **(W5-a)**.
  - four: Θ_1 = ℝ(e_i − e_i′) on the double node.
  - three: Θ_1 = Θ. This is **(W5-b)**.
- |T| = 5, m = 2: the groups have sizes 3 and 2, and D_4 = span(τ_a, τ_b, τ²). Θ_1 = {λ : λτ and λτ² have zero group sums}.
  - On the 2-group, the two stages are among 2..5 and have different τ (22.1), so λ = 0 there.
  - On the 3-group, two equal τ-values give Θ_1 = ℝ(e_i − e_i′).
  - Three distinct τ-values give a line of full support on the group. This is **(W5-c)**.

### 3.2 The two-column lemma

**Lemma 45.1 [PROOF].** Assume D(1), c_12 = 1, b_11 ≠ 0 and x = c_11 ≠ 1. Let K_9 be one of {9}, {9,10}, {9,11}, and K_8 = {8} ∪ S with S ⊂ {10, 11} ∖ K_9. Assume:
- the stages of each set share a node, w for K_9 and y for K_8, with w ≠ 1 and y ∉ {w, 1};
- r ≤ 9, ν ∈ ℝ, ρ = a_10 − a_r, and either ν = 0, or (r = 9 exactly when 10 ∈ K_9);
- the four rows Δ_2, Δ_3, Δ_4 − νρ, Δ_2A have zero sum over K_9 and over K_8.

Then B_{K_9}·B_{K_8} = 0, where B_K = Σ_{i∈K} b_i.

*Proof.* Put α = Δ_2(11) = b_11(1−x)²/2 ≠ 0 and β = Δ_2(10). On cubics φ = Σq_kt^{k−1} let Λ = b_10δ_{c_10} − (b_11β/α)δ_x − νq_4. For each of the two sets K, the row Δ_φ − q_4νρ has zero sum over K. By Lemma 44.2,

(∗) Σ_{t=9}^{12} b_tφ(c_t)A*_{tK} − B_K I_{c_K}(φ) − q_4ν(A*_{10,K} − A*_{r,K}) = 0,

and from Δ_2A, with Δ_2(12) = 0,

(∗∗) Δ_2(9)A*_{9,K} + βA*_{10,K} + αA*_{11,K} = 0.

*K = K_9.* A*_{9,K} = A*_{r,K} = 0. With u = A*_{10,K_9}, (∗∗) gives A*_{11,K_9} = −βu/α, and (∗) becomes

(K9) u·Λ + A_9·δ_1 = B_{K_9}·I_w.

*K = K_8.* Put a = a_98 = A*_{9,K_8} and u = A*_{10,K_8}. Then A*_{r,K_8} = a if r = 9, and 0 otherwise. (∗∗) gives A*_{11,K_8} = −(Δ_2(9)a + βu)/α, and (∗) becomes a·M + u·Λ + A′δ_1 = B_{K_8}I_y, with

M = b_9δ_w − (b_11Δ_2(9)/α)δ_x + [r = 9]νq_4.

The zero sum of Δ_2 over K_9 gives Δ_2(9):
- K_9 = {9}: Δ_2(9) = 0 and [r = 9]ν = 0, so M = b_9δ_w.
- K_9 = {9, 11}: w = x and Δ_2(9) = −α, so M = (b_9 + b_11)δ_w.
- K_9 = {9, 10}: w = c_10, Δ_2(9) = −β and [r = 9]ν = ν, so M = (b_9 + b_10)δ_w − Λ.

In all three,

(K8) B_{K_9}a·δ_w + d·Λ + A′·δ_1 = B_{K_8}·I_y.

*Conclusion.* Take a nonzero cubic φ_0 killed by δ_w, Λ and δ_1. If B_{K_9} ≠ 0, (K9) gives I_w(φ_0) = 0. By Lemma 44.1, φ_0 is a multiple of the kernel cubic and I_y(φ_0) ≠ 0. Then (K8) gives B_{K_8} = 0. ∎

**Top-block fact [PROOF, from 43C].** Let K be {10, 11} or {9, 10, 11}, all at node x ≠ 1. If Δ_2 and Δ_3 have zero sum over K, then B_K = 0. Indeed Σ_KΔ_r = (x^{r−1} − 1)Σ′ + B_KG_r(x) with Σ′ = Σ_{t∈K} b_tA*_{tK}, and the 2 × 2 determinant is −(x−1)⁴/6.

### 3.3 Theorem 45A: |T| = 4

**Theorem 45A [PROOF].** L-W4 with z = 5, b_1 ≠ 0 and |T| = 4 is empty.

Here T is {2,3,4,5} or {2,3,4,6}, and e ∉ T ∪ {1, 11} (Fact T11). Put J″ = J′ ∪ {e}, seven stages containing 7, …, 11.

**Main case** (θ not on one node value; this includes all of m = 2).

1. Θ_1 = ℝe_e, so Lemma 45.2(b) applies: R = ℝε ⊂ N_5 and 𝒩⁵ = ℝε ⊕ ℝρ_1, with ρ_1 = e_e + s and s on J′.
2. (c − c_e)ρ_1 = (c − c_e)s lies in 𝒩 and is supported on J′, so it lies in R. Modulo ε, s is therefore supported on the J′-stages at node c_e. Since ρ_1 kills 1, Σs = −1. So there is a weighted stage g with c_g = c_e, and ρ_1 ≡ e_e − e_g. **Stage e agrees with the weighted stage g on E_5.**
3. So 𝒩⁵ is the space of zero-class-sum rows on J″. J″ has five node classes, of sizes (2,2,1,1,1), or (3,1,1,1,1) if g ∈ {j, j′}. Every class contains a weighted stage and has an interior node or contains stage 1. By 43.2 (six node values), B_K ≠ 0 for every class not containing stage 1.
4. Shapes, as in 43C:
   - Stage 11 is weighted with c_11 ≠ 1, so Δ_2(11) ≠ 0 and stage 11 lies in a group.
   - Suppose stage 10 is weighted and single. Then Δ_2(10) = 0 forces a_{11,10} ≠ 0, and (Δ_2A)(10) = αa_{11,10} ≠ 0, against the zero class sum.
   - If stage 10 = e, it is grouped with g.
   - No group is a top block, by the top-block fact. For {10, 11} = {e, g}, B = b_11 ≠ 0.
   - So the groups are {p, 11}, {r, 10}, or {p, 10, 11} with p ≤ 8.
5. Let r be the lower partner of stage 10. Then ρ = a_10 − a_r ∈ 𝒩 has zero entries at columns 10 and 11. A zero-class-sum row with that property is zero, and rows 10 and r differ. So 𝒩 = 𝒩⁵ ⊕ ℝρ and Δ_4 − νρ ∈ 𝒩⁵.
6. Lemma 45.1 applies, with K_9 and K_8 the classes of stages 9 and 8 in J″.
   - Both lie in {8, …, 11} and differ.
   - r = 9 exactly when 10 ∈ K_9.
   - Their nodes are not 1 and not equal.
   - It gives B_{K_9}B_{K_8} = 0, against step 3. ∎

**Case (X)** (m ≥ 3, θ = e_i − e_i′ with i < i′ ≤ 6). θ ∈ 𝒩. Let ρ_e ∈ 𝒩 have res(ρ_e) = e_e, so 𝒩 = R ⊕ ℝθ ⊕ ℝρ_e.

*θ ∈ N_5.* a_i − a_i′ ∈ 𝒩; write it as r + λθ + μρ_e. Column i′ gives λ = 0.
- If e > i′, column e gives μ = 0. Then a_i − a_i′ ∈ R is supported on J′ ∩ {1, …, 5} ⊂ {1, 5}, and the argument of 44B(A) gives two equal rows.
- If e < i′, then e = 5, i′ = 6 and J′ ∩ {1, …, 5} = {1}. So a_i − a_6 = κe_1 + μe_5 kills 1 and c. Either it is zero, or c_5 = 0 and e_5 − e_1 ∈ N_4.
- In the last case row 5 kills E_3 on stages 1 to 4 with c_2, c_3, c_4 distinct (14.3) and τ ≠ 0 there. So row 5 is a zero row, equal to row 1.

*θ ∉ N_5.* Then 𝒩 = 𝒩⁵ ⊕ ℝθ, and cθ = c_iθ, so 𝒩 is C-invariant. Dropping the T-part maps 𝒩 onto a 2-dimensional C-invariant space R″ of rows on J″ killing quartics, with R″ ∩ ℝ^{J′} = R. So R is C-invariant, hence R = ℝε. The second eigen-row of R″ is e_e − e_g modulo ε, as in step 2. The J″-parts of Δ_2, Δ_3, Δ_4, Δ_2A have zero class sums. T ⊂ {2, …, 6} does not enter columns 8 to 11. Steps 3, 4 and 6 run with ν = 0. ∎

### 3.4 Theorem 45B: |T| = 5 with a T-twin

**Theorem 45B [PROOF].** L-W4 with z = 5, b_1 ≠ 0, Z = T and Θ_1 = ℝθ_1, θ_1 = e_i − e_i′ (i < i′ in T, c_i = c_i′), is empty.

*Proof.*
1. Lemma 45.2(b): R = ℝε and 𝒩⁵ = ℝε ⊕ ℝρ_1, with ρ_1 = θ_1 + s. As in 45A step 2, s is, modulo ε, supported on the J′-stages at node c_i. Now Σs = 0, and J′ has at most one stage or the pair there, so s ∈ ℝε. **Hence θ_1 ∈ N_5 and 𝒩⁵ = span(e_j − e_j′, e_i − e_i′).**
2. Stage 11 is weighted with c_11 ≠ 1, so Δ_2(11) = α ≠ 0 and j′ = 11.
3. Stage 10 is not weighted.
   - If 10 = j, the pair {10, 11} is a top block for Δ_2 and Δ_3, and B_x = 0, against 43.2.
   - If 10 ≠ j, then Δ_2(10) = 0 forces a_{11,10} ≠ 0, and (Δ_2A)(10) = αa_{11,10} ≠ 0, but rows of 𝒩⁵ vanish at 10.
4. So 10 ∈ T. Fact T11 gives Δ_2(10) ≠ 0, so i′ = 10. Then T = {2, 3, 4, f, 10} with f ∈ {5, 6}, and stages 7, 8, 9 are weighted.
5. ρ = a_10 − a_i ∈ 𝒩 has zero entries at columns 10 and 11. An element of 𝒩⁵ with that property is zero. So 𝒩 = 𝒩⁵ ⊕ ℝρ.
6. Lemma 45.1 applies, with K_9 = {9}, or {9, 11} if j = 9; K_8 = {8}, or {8, 11} if j = 8; and r = i ≤ 6.
   - Rows of 𝒩⁵ have zero sums over both sets.
   - 10 ∉ K_9 and r ≠ 9.
   - c_8 ≠ c_9 and neither is 1, because the only weighted pair is {j, 11}.
   - B_K is a single nonzero weight, or B_x ≠ 0 at an interior node (43.2).
   
   Contradiction. ∎

### 3.5 Proposition 45C: the open sub-leaves

**Proposition 45C [PROOF].** In (W5-a):
(a) Δ_2 = α(e_11 − e_j), with j ≤ 10 weighted and c_j = c_11.
(b) e_j − e_11 ∈ N_6.
(c) ρ_1 := a_11 − a_j ∈ 𝒩⁵, with ρ_1(11) = 0 and res(ρ_1) a nonzero multiple of λ_1. So a_{11,t} ≠ a_{j,t} for every t ∈ T.
(d) 𝒩 = span(ε, ρ_1, cρ_1).
(e) Stage 10 is weighted.

*Proof.*
(a) Write Δ_2 = xε + yρ_1′ with res(ρ_1′) = λ_1. Since cΔ_2 ∈ 𝒩⁵, y·cλ_1 ∈ ℝλ_1. λ_1∘τ is the Lagrange row on five distinct nodes, so cλ_1 ∉ ℝλ_1 and y = 0. Δ_2(11) ≠ 0 gives j′ = 11.
(b) Δ_2 ∈ N_6.
(c) By (b), ρ_1 kills E_5 and vanishes at stage 12. ρ_1 ≠ 0 (no equal rows) and ρ_1(11) = 0, so ρ_1 ∉ R and res(ρ_1) ≠ 0.
(d) cρ_1 ∈ 𝒩 and res(cρ_1) ∉ Θ_1.
(e) A zero-weight stage 10 would have Δ_2(10) ≠ 0 (Fact T11), against (a). ∎

**[SKETCH] (W5-c).** Θ_1 = ℝλ_1 on the three-stage group G, with σ = Σλ_1 ≠ 0 (Vandermonde in τ). As in 45A step 2, ρ_1 ≡ λ_1 − σe_g with g a weighted stage at the node of G. 𝒩⁵ is spanned by two single-node rows, one of which meets three zero-weight stages. Lemma 45.1 applies whenever g ∉ {8, 9} and G ∩ {8, 9} = ∅. The other positions need the columns of G.

**[SKETCH] (W5-b).** Θ_1 = Θ, so Lemma 45.2(b) is not available. T has five stages on three node values, and Θ is the space of λ with zero node sums of λτ, spanned by twin differences. Model: case (X) of 45A, split by which twin differences lie in N_5.

**Remark on (W5-a).** Its shape matches the 13-stage third set and the c6 = c12 set of the brief's §4: the D(2) defect on two stages sharing a node, with opposite values, agreeing to degree 6. It is the first such shape in this project not removed by Theorem 13A, because here dim D_4 = 3. **[CONJECTURE]** It is empty; the count in the STATE's items 1 to 4 is overdetermined, but I have not done it.

## 4. Computations to run

**Script AW.**

*Purpose.* Exact check of the algebra of Lemma 45.1 in all eight admissible (K_9, K_8) combinations, with symbolic entries a_ti, weights, α, β and ν:
- the class sums built from Lemma 44.2 equal the unified forms (K9) and (K8) plus (b_11φ(x)/α) times the class sum of Δ_2A;
- the 4 × 4 determinant of Lemma 44.1;
- the top-block determinant.

Zero weights are covered, because the b_i are free symbols.

*Confirming outcome.* ALL PASS (18 lines).

*Refuting outcomes.* A FAIL in a "K9/K8" line breaks Lemma 45.1 in that combination, and with it Theorems 44A, 45A and 45B wherever that combination occurs.

*Not checked.* The frames: Lemma 45.2, steps 1 to 5 of 45A and 45B, and case (X).

*Expected time.* Under 30 seconds.

```python
import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(sp.expand(e))) == 0
t, x, y, w, v = sp.symbols('t x y w v')
q = sp.symbols('q1:5')
phi = lambda z: sum(q[k]*z**k for k in range(4))
I = lambda z: sp.integrate(phi(t), (t, z, 1))
al, be, nu = sp.symbols('alpha beta nu')
b = {i: sp.Symbol('b%d' % i) for i in range(8, 13)}
a = {(i, l): sp.Symbol('a%d_%d' % (i, l)) for l in range(8, 12) for i in range(l + 1, 13)}

def run(K9, S8):
    K8 = [8] + S8
    c = {8: y, 9: w, 12: sp.Integer(1)}
    c[10] = w if 10 in K9 else (y if 10 in K8 else v)
    c[11] = w if 11 in K9 else (y if 11 in K8 else x)
    X = c[11]
    r9 = (10 in K9)                      # r = 9 exactly when 10 is in K9
    d2 = {11: al, 10: be}
    d2[9] = -sum((d2[i] for i in K9 if i > 9), sp.Integer(0))
    As = lambda i, KK: sum((a[(i, l)] for l in KK if l < i), sp.Integer(0))
    B = lambda KK: sum(b[i] for i in KK)
    rho = lambda KK: As(10, KK) - (As(9, KK) if r9 else 0)
    S = lambda KK, nd: (sum(b[i]*phi(c[i])*As(i, KK) for i in range(9, 13))
                        - B(KK)*I(nd) - q[3]*nu*rho(KK))
    Zs = lambda KK: sum(d2[i]*As(i, KK) for i in (9, 10, 11))
    Lam = b[10]*phi(c[10]) - b[11]*be/al*phi(X) - nu*q[3]
    p9 = As(10, K9)*Lam + b[12]*As(12, K9)*phi(1) - B(K9)*I(w)
    d = As(10, K8) - (a[(9, 8)] if 10 in K9 else 0)
    p8 = (B(K9)*a[(9, 8)]*phi(w) + d*Lam
          + b[12]*As(12, K8)*phi(1) - B(K8)*I(y))
    tag = 'K9=%s, K8=%s' % (K9, K8)
    check(tag + ': form (K9)', Z(S(K9, w) - p9 - b[11]*phi(X)/al*Zs(K9)))
    check(tag + ': form (K8)', Z(S(K8, y) - p8 - b[11]*phi(X)/al*Zs(K8)))

combos = [([9], []), ([9], [10]), ([9], [11]), ([9], [10, 11]),
          ([9, 10], []), ([9, 10], [11]),
          ([9, 11], []), ([9, 11], [10])]
for K9, S8 in combos:
    run(K9, S8)

# Lemma 44.1 determinant and the top-block determinant
basis = [sp.Integer(1), t, t**2, t**3]
ev = lambda z: [sp.sympify(p).subs(t, z) for p in basis]
In = lambda z: [sp.integrate(p, (t, z, 1)) for p in basis]
M = sp.Matrix([ev(w), ev(1), In(w), In(y)])
check('det(delta_w, delta_1, I_w, I_y) = (1-w)^4 (1-y)^2 (y-w)^2/24',
      Z(M.det() - (1 - w)**4*(1 - y)**2*(y - w)**2/24))
G = lambda r: (1 - x) - (1 - x**r)/r
TB = sp.Matrix([[x - 1, G(2)], [x**2 - 1, G(3)]])
check('top-block determinant = -(x-1)^4/6', Z(TB.det() + (x - 1)**4/6))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```


---

<!-- session 46, 2026-12-10 17:36, 26 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof unless labelled. Sub-leaf (W5-a) of L-W4 (z = 5, b_1 ≠ 0, five τ-stages on five distinct nodes) is not closed, but its top is now rigid (Theorem 46B):

- stages 9, 10, 11 are weighted and stage 8 is a τ-stage;
- c_8 = c_9 = 2c_10 − 1;
- T = {2, 3, 4, f, 8} with f ∈ {5, 6}, and the weighted stages are 1, f′, 7, 9, 10, 11, 12, with {f, f′} = {5, 6};
- the four interior weighted nodes are the roots of a quasi-orthogonal quartic containing 1 − c_10 and 2(1 − c_10) in the variable 1 − t. This is the node system of (P2) mirrored, so finitely many node sets (Corollary 46C; Script AX lists them).

**The tool: merged form (Theorem 46A).** In (W5-a), Δ_2 = α(e_11 − e_j) and 𝒩 = span(ε, k, ck), with ε = e_j − e_11 and k = a_11 − a_j. Move the weight of stage 11 onto stage j: b̂_j = b_j + b_11, b̂_i = b_i otherwise. Integrate the cubics once: 𝒬 = {Φ = (t−1)²·quadratic}, Φ_4 = leading coefficient. Then for every stage i ≤ 10 and every Φ ∈ 𝒬, with v = c_10 and a = a_{11,10} ≠ 0:

- (M_i) Σ_{i<l≤10} b̂_l a_li Φ′(c_l) + b̂_i Φ(c_i) = k(i)·[(b̂_10/a)Φ(v) + 4w_4(c_i − v)Φ_4];
- (K_i) Σ_{i<l≤10} k(l) a_li = s̃(c_i − v) k(i).

The right side of (M_i) involves only two unknown constants (w_4 and s̃), because dim 𝒩 = 3. That makes the columns 9 and 8 overdetermined.

**Established this session** (12 stages, order 9, D(1), M = 0, sub-leaf (W5-a)).

- **Session 45 [CHECKED]:** Lemmas 45.1, 45.2, Theorems 45A, 45B, Proposition 45C. No error; two small steps filled in (section 2).
- **Lemma 46.1 [PROOF].**
  - E_5 = P_5(c) ⊕ span(c^mτ, m ≤ 3) and N_5 = span(ε, k).
  - E_6 = ker ε, N_6 = ℝε, N_7 = 0.
  - On the weighted stages every defect of degree 5 is a multiple of c·D(c).
- **Theorem 46A [PROOF].** (M_i), (K_i) as above, with a ≠ 0.
- **Theorem 46B [PROOF; Script AX checks the algebra].** With p = 1 − c_10 and r = 1 − c_9:
  - (a) stage 9 is weighted, 3p ≠ 2r, s̃ = −p/(3p − 2r), k(9)b̂_10/(a b̂_9) = r²(3p − 2r)/p³;
  - (b) stage 8 is not weighted;
  - (c) 8 ∈ T forces r = 2p and c_8 = c_9. Then s̃ = 1, k(9) = −4a b̂_9/b̂_10, a_{10,9} = 4p b̂_9/b̂_10, a_98 = (p/12)·b̂_10 k(8)/(a b̂_9), a_{10,8} = −(2p/3)k(8)/a, w_4 = p³b̂_10/(4a).
- **Corollary 46C [PROOF of the reduction; the list NEEDS COMPUTATION].** The interior weighted nodes, written as s = 1 − t, are the four roots of π_4 + a_0π_3, quasi-orthogonal for the weight s(1 − s), and two of them are p and 2p. Hence Q(p) = 0 for one explicit sextic, and 0 < p < 1.
  - This is the system "quartic with roots u, 2u" of leaf (P2).
  - If the identification is right, Appendix 4's AF table gives p ≈ 0.29818 with companions 0.08022, 0.86458, and p ≈ 0.80904 with companions 0.16043, 0.47463.
  - That is an expectation, to be confirmed by Script AX part D.
- **Column 7 [PROOF].** It gives no condition: a_97 = b̂_7q²(q − p)/(12p²b̂_9) and k(7)b̂_10/a = b̂_7q²(2p − q)/p³, with q = 1 − c_7.

**What this session changed.** (W5-a) was "third-set-like, not refuted". It is now a candidate structure with:

- a fixed stage layout up to f ∈ {5, 6} and j ∈ {f′, 7, 9, 10};
- weighted nodes and weights from a finite list;
- explicit top entries.

Free: the T-nodes c_2, c_3, c_4, c_f and the rows below. Dimension counts at levels 5 to 7 are consistent (Lemma 46.1), so a kill needs the row side.

**Where 12 stages is used.** In dim 𝒩 = 3, which leaves only w_4 and s̃ on the right of (M_i). At 13 stages (third set) 𝒩 has a fourth row, and columns 9 and 8 are not rigid. No stored tableau has W_4 = 0, so nothing can be calibrated.

**Resting on.** Hand proofs of 13A, 42B(a), 44.2, 44.3, 45.2, 45C (re-read); 13C, 14.3, 22A quoted from STATEs; the classical fact that a quasi-orthogonal π_4 + aπ_3 has real simple roots, at most one outside the interval.

**Agenda.**

- D2: unchanged. L-α = (X1-67), Script AN pending.
- E:
  - L-P1 empty (40A). L-W4 z = 4 empty (44A, 44B).
  - L-W4 z = 5, b_1 ≠ 0: |T| = 4 and the pair sub-case empty (45A, 45B); (W5-a) reduced to the rigid top shape above; (W5-b), (W5-c) open, framed in session 45.
  - L-W4 z = 6 and b_1 = 0: open.
  - L-α3Z, L-L2, L-K, L-M1m3: open.
- F: unchanged.
- G: sessions 51 and 52.

**Plan** (7 sessions after this one).

- 47: (W5-a) row side; then (W5-c) if room.
- 48: L-W4 with z = 6, and b_1 = 0.
- 49: L-α3Z.
- 50: L-L2, L-K, L-M1m3, L-F.
- 51–52: G.
- 53: buffer and (X1-67).

**Where session 47 should start: the rows of (W5-a).**

1. For a weighted stage i ≥ 9, the T-part of row i satisfies a_it τ_t = (α_i + β_i c_t + γ_i c_t²)/Π_T′(c_t), because it kills τ and cτ on five distinct nodes. Also k(t)τ_t = κ/Π_T′(c_t), and γ_i = θ·c_i D(c_i) (Lemma 46.1).
2. Theorem 46B(c) fixes a_98 : a_{10,8} : k(8), which gives two linear relations among (α_9, β_9, γ_9), (α_10, β_10, γ_10) and κ at c = c_9.
3. Rows f′ and 7 have only {1} ∪ T below them. Row f′ = 5 has three T-entries against five equations; row 7 has four T-entries against five. With the nodes of Corollary 46C these are polynomial conditions on c_2, c_3, c_4, c_f and τ. Count them, then write the exact elimination.

```json
{"session": 46, "item": "E",
 "verdict": "Leaf L-W4, sub-leaf (W5-a) (z = 5, b_1 != 0, five tau-stages on distinct nodes): not closed, top made rigid by hand proof. Merged form: with eps = e_j - e_11, k = a_11 - a_j, N_4^0 = span(eps, k, ck), every column i <= 10 satisfies one identity on the 3-dim space Q = (t-1)^2 P_2 with only two free constants, plus kA = s(c - c_10)k. Consequences: stage 9 is weighted, stage 8 is a tau-stage, c_8 = c_9 = 2c_10 - 1, T = {2,3,4,f,8} (f = 5 or 6), entries a_98, a_{10,8}, a_{10,9}, k(9), s = 1 explicit; a weighted stage 8 is impossible (the column-8 system has determinant ~ (c_8 - c_9)^2). The four interior weighted nodes are roots of a quasi-orthogonal quartic for t(1-t) containing p and 2p in the variable 1-t (p = 1 - c_10): the (P2) node system mirrored, finitely many sets (expected two, Script AX). Also E_5 = P_5(c) + span(c^m tau, m<=3), N_5 = span(eps, k), N_6 = R eps, N_7 = 0; column 7 gives no condition. Open in (W5-a): the row side (stages 1-7). (W5-b), (W5-c) untouched. Session 45 re-derived, no error. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 z = 4 empty (44A, 44B); L-W4 z = 5, b_1 != 0: |T| = 4 and pair sub-case empty (45A, 45B), (W5-a) reduced to a rigid top shape with finitely many weighted node sets (46B, 46C), (W5-b), (W5-c) open; open: L-W4 z = 6 and b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); rewrite in sessions 51-52"},
 "next": "E: (W5-a) row side (STATE, items 1-3: Lagrange form of rows 9-11 on T, column-8 ratios, rows f' and 7), then (W5-c)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 45.1 [CHECKED].** I rebuilt (∗), (∗∗), (K9) and (K8) in the three cases K_9 = {9}, {9, 11}, {9, 10}.

- The hypothesis "ν = 0 or (r = 9 ⇔ 10 ∈ K_9)" is exactly what keeps the coefficient functional M of a_98 inside B_{K_9}δ_w + ℝΛ.
- The final step is Lemma 44.1: a cubic killed by δ_w, δ_1 and I_w is the kernel cubic, and I_y of it is −(1 − y)²(y − w)²/4.

**Lemma 45.2 [CHECKED].** One input, the number of weighted node values, was only cited (43.2), so I re-proved it.

*Six-node fact [PROOF].* Quadrature to degree 8 gives Σ_y B_y·y(1 − y)g(y) = ∫t(1 − t)g for deg g ≤ 6, summed over interior node values y with aggregated weights B_y. With at most three interior values carrying B_y ≠ 0, g = Π(t − y)² gives 0 on the left and a positive number on the right. So at least four interior node values have B_y ≠ 0.

In (W5-a) the five weighted stages among 2..11 contain the pair {j, 11}. Hence there are exactly four interior values, none is 0 or 1, and B_x = b_j + b_11 ≠ 0.

**Theorem 45A [CHECKED].** Step 2 has an unstated edge case: the pair node equals c_e. Then (c − c_e)s = με vanishes at that node, so μ = 0, and s sits on the node c_e anyway. Case (X) was read; no error.

**Theorem 45B [CHECKED],** steps 1 to 6. In step 6, r = i ≤ 6 and 10 ∉ K_9, so the hypothesis of 45.1 holds for every ν.

**Proposition 45C [CHECKED].**
- (a) uses that cλ_1 ∉ ℝλ_1 for a row of full support on five distinct nodes.
- (c) for u ∈ E_5, ε·Au = 0 because ε ∈ N_6.

## 3. Work

### 3.1 Setting and Lemma 46.1

(W5-a): 12 stages, order 9, D(1), M = 0, m ≥ 3, b_1 ≠ 0, z = 5, Z = T with five distinct nodes.

From 45C:
- Δ_2 = −αε, with ε = e_j − e_11, x = c_j = c_11, α = b_11(1 − x)²/2;
- k := a_11 − a_j ∈ N_5, with k(t) ≠ 0 for t ∈ T and k(11) = k(12) = 0;
- 𝒩 = span(ε, k, ck);
- stages 10 and 11 are weighted.

Notation: v = c_10, w = c_9, p = 1 − v, r = 1 − w, h = w − v = p − r.

**Lemma 46.1 [PROOF].**
(a) E_5 = F := P_5(c) ⊕ span(c^mτ, m ≤ 3), and N_5 = span(ε, k).
(b) E_6 = ker ε, N_6 = ℝε, N_7 = 0.
(c) W_5 ⊂ ℝ·c D(c).

*Proof.*
(a) F ⊂ E_5. Its dimension is 10: a polynomial of degree ≤ 5 that vanishes on the six weighted node values is zero, and the c^mτ are independent on five nodes. ε and k are independent rows of N_5, so dim E_5 ≤ 10.
(b) E_6 contains ℝ^T (the c^mτ with m ≤ 4) and all functions of the node on J (P_5(c)). That is 5 + 6 = 11 dimensions, inside ker ε. Finally k ∉ ℝε, so ε ∉ N_7.
(c) By Theorem 8E, 10 = dim D_5 + 6 − π_5, and D_5 ⊇ span(c^mτ, m ≤ 3). So either D_5 is that span and W_5 = 0, or π_5 = 1 and the extra defect is c·D(c). ∎

### 3.2 Theorem 46A: the merged form

Let P be the cubics with φ(1) = 0. For φ = Σ_{r=2}^4 q_r(t^{r−1} − 1), Lemma 44.2 and D(1) give, at every stage i,

Σ_{i<l≤11} b_l φ(c_l) a_li − b_i I_{c_i}(φ) = Δ_φ(i), with Δ_φ = Σ q_rΔ_r.

Write Δ_φ = x(φ)ε + (y(φ) + w_4q_4c)·k. Here Δ_2 ∝ ε, and Δ_3 ∈ N_5 ∩ 𝒩 = span(ε, k), so only Δ_4 has a ck-part.

- Column 11 gives x(φ) = b_11I_x(φ).
- For i ≤ 10 put a_{11,i} = k(i) + a_{j,i}. The term b_11φ(x)a_{j,i} joins b_jφ(x)a_{j,i} when i < j. The term b_11I_x joins b_jI_x when i = j. With ŷ(φ) = y(φ) − b_11φ(x):

Σ_{i<l≤10} b̂_l φ(c_l) a_li − b̂_i I_{c_i}(φ) = k(i)(ŷ(φ) + c_i w_4 q_4), for i ≤ 10.

- At i = 10 the sum is empty and k(10) = a_{11,10} =: a. So a(ŷ + v w_4q_4) = −b̂_10 I_v. Since b̂_10 ≠ 0 (it is b_10, or B_x if j = 10) and I_v ≠ 0 on P, a ≠ 0.

Now put Φ(t) = ∫_1^t φ ∈ 𝒬. Then φ(c) = Φ′(c), I_c(φ) = −Φ(c) and q_4 = 4Φ_4. This is (M_i).

For (K_i): k ∈ N_5 gives kA ∈ 𝒩, say kA = Pε + (Q + Rc)k. Column 11 gives P = 0, and column 10 gives (Q + Rv)a = 0. So kA = s̃(c − v)k. ∎

**Three functionals on 𝒬.** Write A = Φ(v), B = Φ′(v), E = Φ_4. They form a basis of 𝒬* (determinant ±p⁴). Taylor expansion at v, with Φ(1) = Φ′(1) = 0, gives for every node c, with h_c = c − v and r_c = 1 − c:

(Tay) Φ(c) = [r_c²(3p − 2r_c)/p³]·A + [h_c r_c²/p²]·B + h_c² r_c²·E.

### 3.3 Theorem 46B: columns 9 and 8

**Step 1: stage 9 is weighted.** Let 9 ∈ T. Then (M_9) reads b̂_10a_{10,9}·B = k(9)[(b̂_10/a)A + …E]. Independence of A, B, E gives a_{10,9} = 0 and then k(9) = 0, against 45C(c).

**Step 2: column 9.** Stage 9 is weighted, with w ∉ {v, 1} and b̂_9 ≠ 0. Use (K_9), a·a_{10,9} = s̃h·k(9), in (M_9):

b̂_9Φ(w) = k(9)·[(b̂_10/a)(A − s̃hB) + 4w_4hE].

Comparing with (Tay) at c = w, with λ := r²(3p − 2r)/p³:
- k(9)b̂_10/(a b̂_9) = λ;
- λ = 0 is impossible, so 3p ≠ 2r;
- s̃ = −p/D with D := 3p − 2r;
- 4w_4·a/b̂_10 = hp³/D.

So for every node c, the bracket of (M_i) is (b̂_10/a)·M̃_c − (b̂_10/a)s̃h_c·B-part, where

M̃_c := A + (h_c p/D)(B + hp²E), and M̃_w = Φ(w)/λ, M̃_v = Φ(v).

By (Tay), M̃_c is proportional to Φ(c) only for c ∈ {v, w}.

**Step 3: column 8 in reduced form.** Let y = c_8 and q = 1 − y. Eliminating a_{10,8} with (K_8), and with L := Φ′(w) − λΦ′(v):

(∗) a_98 b̂_9·L(Φ) + b̂_8Φ(y) = k(8)(b̂_10/a)·M̃_y(Φ).

Expanding Φ′(w) in A, B, E: L = −(2hr/p³)·[3A + (p + r)B − p³(2r − p)E].

**Step 4: the test function.** Let y ∉ {v, w} and Φ_0 = (t − 1)²(t − y)(t − v + p/2). Then:
- Φ_0(y) = 0.
- M̃_y(Φ_0) = 0. For Φ = (t − 1)²(t − y)ℓ, the condition M̃_y(Φ) = 0 reduces to 2(q − r)ℓ(v) = pℓ′(q − r).
- L(Φ_0) = −3r(q − r)(p − r) ≠ 0. Here Φ_0′(v) = p³/2 and Φ_0′(w) = −rD(q − r) + r²D/2 + r²(q − r).

So (∗) at Φ_0 gives a_98 = 0, and then b̂_8Φ(y) = k(8)(b̂_10/a)M̃_y.

- *Stage 8 weighted.* Its node is not v, w or 1, so Φ(y) and M̃_y are independent and b̂_8 = 0. Contradiction. **Stage 8 is not weighted.**
- *Stage 8 ∈ T, y ∉ {v, w}.* b̂_8 = 0 and M̃_y ≠ 0, so k(8) = 0. Contradiction.
- *Stage 8 ∈ T, y = v.* (∗) is a_98b̂_9L = k(8)(b̂_10/a)Φ(v). L ∝ A would need p + r = 0 and 2r = p. So a_98 = 0 and k(8) = 0. Contradiction.
- *Stage 8 ∈ T, y = w.* (∗) is a_98b̂_9L = (k(8)b̂_10/(aλ))Φ(w) with k(8) ≠ 0. So L ∝ Φ(w). Comparing the bracket of L with (Tay) gives 3ph = (p + r)D and (p + r)h = −p(2r − p). Each is r(r − 2p) = 0.

Hence **8 ∈ T, c_8 = c_9 and 1 − c_9 = 2(1 − c_10)**.

At r = 2p: D = −p, λ = −4, s̃ = 1 and L = (12/p)M̃_w = −(3/p)Φ(w). The entries of (c) follow from (∗) and (K_8), (K_9). ∎

**Independent check of step 4 [PROOF].** In the unknowns X = −(2hr/p³)a_98b̂_9, b̂_8 and k(8)b̂_10/a, the three coefficient equations of (∗) have determinant proportional to −3p(y − v)(q − r)², up to nonvanishing factors. I computed it with m = p − q; it is −3p(m − h)² after dividing by m. Script AX recomputes it from the raw system (M_8), (K_8).

**Layout.** T ⊇ {2, 3, 4}, T meets {5, 6}, |T| = 5 and 8 ∈ T. So T = {2, 3, 4, f, 8}, and stages f′, 7, 9, 10, 11 are weighted, with j ∈ {f′, 7, 9, 10}.

**Column 7 [PROOF].** Stage 7 is weighted, with q = 1 − c_7 ∉ {p, 2p}. In (M_7) the term of stage 8 has b̂_8 = 0, and (K_7) contains the free entry a_87. Comparing coefficients of A, B, E at r = 2p:
- k(7)b̂_10/a = b̂_7q²(2p − q)/p³;
- a_97 = b̂_7q²(q − p)/(12p²b̂_9);
- a_87 is fixed by the B-equation.

No condition arises.

### 3.4 Corollary 46C: the weighted nodes

By the six-node fact, the aggregated rule on {0, n_1, …, n_4, 1} is exact to degree 8. For deg g ≤ 2 apply it to t(1 − t)Π_4(t)g(t), where Π_4 = Π(t − n_i). The result is that Π_4 ⊥ P_2 for the weight t(1 − t). So Π_4 = π_4 + a_0π_3 with the Jacobi(1,1) polynomials π_3 = z(7z² − 3), π_4 = 21z⁴ − 14z² + 1, z = 2t − 1. The family is invariant under t ↦ 1 − t.

In s = 1 − t two of the roots are p and 2p (stages 10 and 9). Eliminating a_0:

Q(p) := [π_4(2p − 1)π_3(4p − 1) − π_3(2p − 1)π_4(4p − 1)]/p = 0, a sextic.

A quasi-orthogonal π_4 + a_0π_3 has four real simple roots, at most one outside (0, 1). Since p and 2p are both roots, 0 < p < 1.

This is the condition "quasi-orthogonal quartic with roots u and 2u" of Theorem 29A. **[NEEDS COMPUTATION]** Script AX part D lists the real roots, the other two nodes, the weights, and D(c_9).

**Remark.** The remaining two roots are the nodes of two of the stages f′, 7 and the pair, according to j. If j = 10 then x = v; if j = 9 then x = w = c_8. Nothing here decides j.

**[CONJECTURE]** (W5-a) is empty. Rows f′ and 7 are overdetermined once the weighted nodes are fixed (STATE, item 3), but I have not done the count.

## 4. Computations to run

**Script AX.**

*Purpose.* Exact check of the algebra of Theorem 46B, and the candidate list of Corollary 46C.

- A: (Tay) at c = w; the column-9 solution; independence of Φ′(v), Φ(v), Φ_4.
- B: the reduced form (∗); the test function Φ_0; the determinant of the raw column-8 system.
- C: L ∝ Φ(w) forces r = 2p; L is never ∝ Φ(v); the values at r = 2p.
- D: orthogonality of π_3, π_4; the sextic Q; for each real root its node set, weights and degree-8 residual.

*Confirming outcome.* ALL PASS. In B5 the only factor of the determinant that can vanish is (q − r).

*Refuting outcomes.*
- A FAIL in A or B breaks Theorem 46B at that step.
- A FAIL in C1 or C3 breaks the case y = w or y = v.
- A FAIL in D2 breaks the quadrature claim of 46C.
- The printed root list is information. If the roots in (0, 1) are not ≈ 0.29818 and 0.80904, only the identification with Appendix 4's table is wrong.

*Not checked.* Theorem 46A's derivation from Lemma 44.2, the frame (45C), and the six-node fact.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(e)) == 0
t, p, r, q, Zs, z = sp.symbols('t p r q Zs z')
q0, q1, q2 = sp.symbols('q0 q1 q2')
B7, B8, B9, B10, a = sp.symbols('B7 B8 B9 B10 a')
k7, k8, a97, a107, a98, a108 = sp.symbols('k7 k8 a97 a107 a98 a108')
v, w, y = 1 - p, 1 - r, 1 - q
h, D = p - r, 3*p - 2*r
Phi = (t - 1)**2*(q0 + q1*t + q2*t**2)
F = lambda x: Phi.subs(t, x)
dF = lambda x: sp.diff(Phi, t).subs(t, x)
co = lambda e: [sp.cancel(sp.diff(e, s)) for s in (q0, q1, q2)]
lam = r**2*D/p**3

# ---------- A: the basis (A, B, E), (Tay), column 9
Mabe = sp.Matrix([co(F(v)), co(dF(v)), co(q2)])
check('A1 A, B, E form a basis: det^2 = p^8', Z(Mabe.det()**2 - p**8))
Minv = Mabe.inv()
abe = lambda f: [sp.cancel(x) for x in (sp.Matrix([co(f)])*Minv)]
eq3 = lambda c1, c2: all(Z(x1 - x2) for x1, x2 in zip(c1, c2))
tay = lambda c: [(1 - c)**2*(3*p - 2*(1 - c))/p**3,
                 (c - v)*(1 - c)**2/p**2, (c - v)**2*(1 - c)**2]
check('A2 (Tay) at a general node', eq3(abe(F(y)), tay(y)))
st0 = -p/D
k90 = lam*a*B9/B10
w40 = h*p**3*B10/(4*a*D)
a1090 = st0*h*k90/a
e9 = B10*a1090*dF(v) + B9*F(w) - k90*(B10/a*F(v) + 4*w40*h*q2)
check('A3 column 9 is solved by the stated s, k(9), w_4, a_{10,9}',
      all(Z(c_) for c_ in co(e9)))

# ---------- B: column 8
Mt = lambda c: F(v) + (c - v)*p/D*(dF(v) + h*p**2*q2)
L = dF(w) - lam*dF(v)
Ltar = [-2*h*r/p**3*x for x in (3, p + r, -p**3*(2*r - p))]
check('B1 L in the basis (A, B, E)', eq3(abe(L), Ltar))
e8 = (B9*a98*dF(w) + B10*a108*dF(v) + B8*F(y)
      - k8*(B10/a*F(v) + 4*w40*(y - v)*q2))
K8 = k90*a98 + a*a108 - st0*(y - v)*k8
a108s = sp.solve(K8, a108)[0]
check('B2 reduced form (*) of column 8',
      Z(e8.subs(a108, a108s) - (a98*B9*L + B8*F(y) - k8*B10/a*Mt(y))))
check('B3 M~_w = Phi(w)/lambda', Z(Mt(w) - F(w)/lam))
sub0 = {q2: 1, q1: -(y + v - p/2), q0: y*(v - p/2)}
check('B4 Phi_0 kills Phi(y) and M~_y',
      Z(F(y).subs(sub0)) and Z(Mt(y).subs(sub0)))
check('B5 L(Phi_0) = -3 r (q - r)(p - r)',
      Z(L.subs(sub0) + 3*r*(q - r)*(p - r)))
rows = co(e8) + [K8]
unk = [a98, a108, k8, B8]
M8 = sp.Matrix([[sp.diff(e_, u) for u in unk] for e_ in rows])
num = sp.numer(sp.together(sp.cancel(M8.det())))
fl = sp.factor_list(num)[1]
allowed = [p, r, q, p - r, p - q, D, B9, B10, a]
good, mult = (num != 0), 0
for f, m_ in fl:
    if Z(f - (q - r)) or Z(f + (q - r)):
        mult = m_
    elif not any(Z(f - g) or Z(f + g) for g in allowed):
        good = False
        print('   unexpected factor:', f, flush=True)
check('B6 column-8 determinant: factors p, r, q, p-r, p-q, D, weights, '
      'and (q - r) with multiplicity %d' % mult, good and mult >= 1)

def minors(c1, c2):
    ms = [sp.expand(sp.numer(sp.together(c1[i]*c2[j] - c1[j]*c2[i])))
          for i, j in ((0, 1), (0, 2), (1, 2))]
    return [m_ for m_ in ms if m_ != 0]

G0 = sp.groebner(minors(abe(Mt(y)), abe(F(y)))
                 + [1 - Zs*p*q*D*(p - q)*(q - r)],
                 Zs, q, r, p, order='grevlex')
check('B7 M~_c prop. to Phi(c) only for c in {v, w}', G0.exprs == [1])

# ---------- C: the T-case, r = 2p
sat = 1 - Zs*p*r*(p - r)*D
G1 = sp.groebner(minors(abe(L), abe(Mt(y))) + [sat],
                 Zs, q, r, p, order='grevlex')
check('C1 L prop. to M~_y forces r = 2p and q = r',
      G1.contains(r - 2*p) and G1.contains(q - r))
G2 = sp.groebner(minors(abe(L), abe(F(w))) + [sat],
                 Zs, r, p, order='grevlex')
check('C2 L prop. to Phi(w) forces r = 2p', G2.contains(r - 2*p))
check('C3 at r = 2p: L = (12/p) M~_w = -(3/p) Phi(w), lambda = -4, s = 1',
      Z((L - 12/p*Mt(w)).subs(r, 2*p)) and Z((L + 3/p*F(w)).subs(r, 2*p))
      and Z(lam.subs(r, 2*p) + 4) and Z(st0.subs(r, 2*p) - 1))
G3 = sp.groebner(minors(abe(L), abe(F(v))) + [sat],
                 Zs, r, p, order='grevlex')
check('C4 L is never prop. to Phi(v)', G3.exprs == [1])
s2 = {r: 2*p, q: 2*p}
s8 = {a98: p*B10*k8/(12*a*B9), a108: -2*p*k8/(3*a), B8: 0}
check('C5 T-case solution of column 8, and a_{10,9}, w_4 at r = 2p',
      all(Z(c_.subs(s8).subs(s2)) for c_ in co(e8))
      and Z(K8.subs(s8).subs(s2))
      and Z(a1090.subs(s2) - 4*p*B9/B10)
      and Z(w40.subs(s2) - p**3*B10/(4*a)))
# column 7 (b^_8 = 0, so a_87 drops out; q is now 1 - c_7)
e7 = (B9*a97*dF(w) + B10*a107*dF(v) + B7*F(y)
      - k7*(B10/a*F(v) + 4*w40*(y - v)*q2)).subs(r, 2*p)
sol7 = sp.solve(co(e7), [a97, a107, k7], dict=True)
check('C6 column 7: one solution, with the stated k(7) and a_97',
      len(sol7) == 1
      and Z(sol7[0][k7]*B10/a - B7*q**2*(2*p - q)/p**3)
      and Z(sol7[0][a97] - B7*q**2*(q - p)/(12*p**2*B9)))

# ---------- D: the candidate node systems of Corollary 46C
mp.mp.dps = 40
pi3 = 7*z**3 - 3*z
pi4 = 21*z**4 - 14*z**2 + 1
wt = lambda f: sp.integrate(sp.expand((1 - z**2)*f), (z, -1, 1))
check('D1 pi_3, pi_4 orthogonal to lower degrees for the weight t(1-t)',
      all(wt(pi3*z**i) == 0 for i in range(3))
      and all(wt(pi4*z**i) == 0 for i in range(4)))
Np = sp.expand(pi4.subs(z, 2*p - 1)*pi3.subs(z, 4*p - 1)
               - pi3.subs(z, 2*p - 1)*pi4.subs(z, 4*p - 1))
Qp = sp.Poly(sp.cancel(Np/p), p)
check('D2 Q is a sextic in p', Np.subs(p, 0) == 0 and Qp.degree() == 6)
print('   Q(p) =', sp.factor(Qp.as_expr()), flush=True)

tol = mp.mpf(10)**(-25)
P3 = lambda x: 7*x**3 - 3*x
P4 = lambda x: 21*x**4 - 14*x**2 + 1
found = []
proots = mp.polyroots([mp.mpf(int(c_)) for c_ in Qp.all_coeffs()],
                      maxsteps=500, extraprec=400)
for rt in proots:
    if abs(mp.im(rt)) > tol:
        continue
    p0 = mp.re(rt)
    tag = '   p = ' + mp.nstr(p0, 12)
    if abs(P3(2*p0 - 1)) < tol:
        print(tag, ': pi_3 vanishes at the node, skipped', flush=True)
        continue
    a0 = -P4(2*p0 - 1)/P3(2*p0 - 1)
    try:
        zs = mp.polyroots([21, 7*a0, -14, -3*a0, 1],
                          maxsteps=500, extraprec=400)
    except Exception:
        print(tag, ': node polynomial has a multiple root, skipped', flush=True)
        continue
    if any(abs(mp.im(x)) > tol for x in zs):
        print(tag, ': complex companion nodes, not admissible', flush=True)
        continue
    sn = sorted((mp.re(x) + 1)/2 for x in zs)
    X = [mp.mpf(0)] + [1 - s_ for s_ in sn] + [mp.mpf(1)]
    if min(abs(X[i] - X[j]) for i in range(6) for j in range(i)) < mp.mpf(10)**(-10):
        print(tag, ': coincident nodes, not admissible', flush=True)
        continue
    V = mp.matrix(6, 6)
    for m_ in range(6):
        for i in range(6):
            V[m_, i] = X[i]**m_ if m_ else mp.mpf(1)
    Bw = mp.lu_solve(V, mp.matrix([mp.mpf(1)/(m_ + 1) for m_ in range(6)]))
    res = max(abs(sum(Bw[i]*X[i]**m_ for i in range(6)) - mp.mpf(1)/(m_ + 1))
              for m_ in (6, 7, 8))
    hit = (min(abs(s_ - p0) for s_ in sn) < mp.mpf(10)**(-15)
           and min(abs(s_ - 2*p0) for s_ in sn) < mp.mpf(10)**(-15))
    check('D3 p = %s: nodes contain p and 2p, quadrature exact to degree 8'
          % mp.nstr(p0, 12), hit and res < mp.mpf(10)**(-20))
    print('     s-nodes         :', [mp.nstr(s_, 12) for s_ in sn], flush=True)
    print('     t-nodes 0,..,1  :', [mp.nstr(x, 12) for x in X], flush=True)
    print('     weights         :', [mp.nstr(Bw[i], 12) for i in range(6)], flush=True)
    found.append(p0)
check('D4 the two candidates expected from the AF table occur (p = 0.29818, 0.80904)',
      all(any(abs(x - e_) < 1e-4 for x in found) for e_ in (0.29818, 0.80904)))
print('   real roots p with four real distinct nodes:',
      [mp.nstr(x, 15) for x in found], flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**How to read the output of Script AX.**

- **B6** is the check that carries Theorem 46B. The multiplicity it prints is expected to be 2; any "unexpected factor" line refutes the statement that a weighted stage 8 forces c_8 = c_9.
- **C1** is the general form of the T-case: it takes L ∝ M̃_y with y free and should return both r = 2p and c_8 = c_9. **C2** is the special case y = w, and **C4** follows from C1.
- **C6** is generic in q = 1 − c_7. At q = 2p (c_7 = c_9) the 3×3 system of column 7 is singular, so the solution is a one-parameter family rather than unique. "Column 7 gives no condition" still holds there, but uniqueness of k(7) and a_97 does not. [NEEDS COMPUTATION: none; to be treated by hand in session 47 with the row side.]
- **D** applies no range filter on p. It prints every real root of the sextic whose four nodes are real and distinct, with the six quadrature weights.
- **D4** tests an expectation, not a result: the two values come from Appendix 4's AF table. If p ≈ 0.80904 is confirmed, then s = 2p ≈ 1.618 and c_8 = c_9 = 1 − 2p ≈ −0.618 is negative. That is allowed for a tableau, but it should be stated in the synthesis.
- If D lists further real roots, they are new candidates and session 47 must carry them.
- A weight printed as zero at an interior node would contradict the six-node fact for that root and remove the candidate.

**What to send back.** Send the full printed output: the factorisation of Q(p), every `D3` block, and the final line.

No other computation is requested this session. Script AN (residual (X1-67) of L-α) is still pending from session 45 and is not repeated here.


---

<!-- session 47, 2026-12-10 17:50, 14 min -->

## 1. STATE

**Headline.** Nothing was run. Sub-leaf (W5-a) of L-W4 (z = 5, b_1 ≠ 0, five τ-stages on distinct nodes) is **empty, by a hand proof that ends in one closed test on the weighted nodes alone**. The test was evaluated by hand at the two expected node sets and fails in all four cases. Script AY decides it exactly for every root of the sextic, so it does not depend on Script AX's node list.

**The idea.** For m ≥ 3 the flag lemma gives τ = Q(c) on T with deg Q ≤ 2. Two facts then need no T-row at all:

- A weighted stage has stage order 4 and A(cτ) vanishes there, so ∫_0^{c_i} tQ(t)dt = Σ a_ij c_jQ(c_j) over the stages j off T. At the first weighted stage f′ after stage 1 the right side is empty.
- A row ρ ∈ N_5 kills Q(c)h(c) and h(c)τ for cubics h, so (ρ_iQ(c_i)) off T kills cubics. For ρ = k of session 46 this fixes Q up to scale from the known values k(7), k(9), k(10).

Together these give ∫_0^{c_f′} tQ = 0 with Q known: a condition on the node set only.

**Established this session** (12 stages, order 9, D(1)).

- **Session 46 [CHECKED]:** Theorem 46A, columns 9, 8 and 7 of Theorem 46B re-derived in a different normalisation, and Corollary 46C's reduction. No error; one moot caveat (section 2).
- **Lemma 47.1 (Q-lemma) [PROOF]** (L-W4, m ≥ 3, any z). With R(x) = ∫_0^x tQ(t)dt, for every weighted stage i:
  - R(c_i) = Σ_{j∉T, 1<j<i} a_ij c_jQ(c_j);
  - ∫_0^{c_i}Q = Σ_{j∉T, j<i} a_ij Q(c_j).
  
  If every stage between 1 and i lies in T, then R(c_i) = 0.
- **Lemma 47.2 [PROOF]** (same setting). For ρ ∈ N_5, Σ_{i∉T} ρ_iQ(c_i)h(c_i) = 0 for all cubics h. In (W5-a), with J′ = {1, f′, 7, 9, 10}: k(i)Q(c_i)Π′_{J′}(c_i) = ν ≠ 0 on J′, and Q has no root at a weighted node.
- **Lemma 47.3 [PROOF]** (Christoffel–Darboux). For the six-node rule of 46C, ∫_0^1 W(s)/(s − s_i)ds = C_0/π_3(2s_i − 1), with the same C_0 at every interior node.
- **Theorem 47A [PROOF of the reduction; the final non-vanishing NEEDS COMPUTATION, Script AY].** In (W5-a), with s = 1 − t, p = 1 − c_10, q = 1 − c_7, q′ = 1 − c_f′ and Q̃(s) = Q(1 − s):
  - Q̃(p) : Q̃(2p) : Q̃(q) = π_3(2p − 1) : −π_3(4p − 1)/2 : p²π_3(2q − 1)/(q(2p − q));
  - (T1) ∫_{q′}^1 (1 − s)Q̃(s)ds = 0.
  
  Here p is a root of the sextic of 46C and {q, q′} are the companion roots. Hand values of (T1) in the normalisation above: −0.0744, +0.2541 (p ≈ 0.29818) and +0.2271, −0.6059 (p ≈ 0.80904). None is near zero. **So (W5-a) is empty once Script AY confirms.**
- **By-products [PROOF, not needed for 47A].**
  - The T-columns of the weighted rows l ∈ {f′, 7, 9, 10} are quadratics X_l(c) with Σ_l X_l(c)·δ′_{c_l} = δ_v + p³(c − v)Φ_4 identically in c on 𝒬. Its c² coefficient is an order condition, so the T-columns alone give no contradiction.
  - Q·H_2 = νΠ_{T∖8} + κΠ_{J′∖9} with deg H_2 ≤ 2.

**What this changed.** L-W4 with z = 5, b_1 ≠ 0 is now down to (W5-b) and (W5-c). Lemmas 47.1 and 47.2 hold in every L-W4 leaf with m ≥ 3, so they are the tools for (W5-b) and for z = 6.

**Where 12 stages is used.** Only through session 46 (dim 𝒩 = 3 gives k(7), k(9), k(10)) and W_4 = 0. Lemmas 47.1 and 47.2 need only W_4 = 0 and D_4 = span(c^mτ). No stored tableau has W_4 = 0, so nothing can be calibrated.

**Resting on.** Hand proofs 13A, 13C (τ = Q(c)), 14B, 44.2, 45C, 46A, 46B, 46C (re-read here); Script AY for the last step.

**Agenda.**

- D2: unchanged. L-α = (X1-67), Script AN pending.
- E:
  - L-P1 empty (40A). L-W4 z = 4 empty (44A, 44B).
  - L-W4 z = 5, b_1 ≠ 0: |T| = 4 and the pair case empty (45A, 45B); (W5-a) empty (47A, Script AY); (W5-b), (W5-c) open.
  - L-W4 z = 6 and b_1 = 0: open.
  - L-α3Z, L-L2, L-K, L-M1m3: open.
- F: unchanged (30F, 31D).
- G: sessions 51 and 52.

**Plan** (5 sessions after this one).

- 48: L-W4 leftovers: (W5-b), then z = 6; record (W5-c) and b_1 = 0 as they stand.
- 49: L-α3Z (fourth row of N_4, then 33A).
- 50: L-L2, L-K, L-M1m3, L-F remarks.
- 51–52: G.

**Where session 48 should start.** I have session 45's verdict line for (W5-b) and (W5-c), not their frames; rebuild them.

1. **(W5-b)** (five T-stages on three node values, so m = 3). **[SKETCH]** Since τ = Q(c) and D_4 = span(c^mτ), two T-stages sharing a node agree on E_4 = P_4(c) + D_4. Their differences lie in 𝒩, and there are two independent ones (groups 2+2+1 or 3+1+1). By Lemma 44.3 (dims 1, 3, 2), 𝒩 = ℝ(e_j − e_j′) ⊕ these two. So Δ_2, Δ_3, Δ_4 and Δ_2A are zero-sum rows on node groups, and the two-column lemma 45.1 should apply to stages 8–11. Lemma 47.1 holds at the first weighted stage.
2. **z = 6** (b_1 ≠ 0): R = 0 and 𝒩 ≅ Ann(D_4) ⊂ ℝ^T (Lemma 44.3). There are six weighted stages on six distinct nodes, so the quasi-orthogonal quartic of 46C applies. Lemma 47.2 applies to Δ_3 and to every row of N_5.
3. If Script AY's output is available and some (T1) vanishes: the second closed test is (T2) of section 3.5.

```json
{"session": 47, "item": "E",
 "verdict": "Leaf L-W4, sub-leaf (W5-a) (z = 5, b_1 != 0, five tau-stages on distinct nodes) is empty (hand proof down to one closed test on the weighted nodes; the test fails in all four cases by hand evaluation; Script AY decides it exactly by a gcd with the sextic). Tools, valid in every L-W4 leaf with m >= 3: tau = Q(c) on supp tau with deg Q <= 2, so (i) at a weighted stage i, int_0^{c_i} tQ = sum over stages j off supp tau of a_ij c_j Q(c_j), which is 0 at the first weighted stage f'; (ii) for any row rho of N_5 the row rho_i Q(c_i) off supp tau kills cubics. In (W5-a), (ii) with k = a_11 - a_j and session 46's k(7), k(9), k(10) fixes Q up to scale: in s = 1-t, Q(p):Q(2p):Q(q) = pi_3(2p-1) : -pi_3(4p-1)/2 : p^2 pi_3(2q-1)/(q(2p-q)) (Christoffel-Darboux gives the weights), and (i) demands int_{q'}^1 (1-s)Q(s)ds = 0; hand values -0.074, +0.254 (p=0.29818) and +0.227, -0.606 (p=0.80904). Session 46 re-derived (merged form, columns 9, 8, 7), no error. Left in L-W4: (W5-b), (W5-c), z = 6, b_1 = 0. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 z = 4 empty (44A, 44B); L-W4 z = 5, b_1 != 0: |T| = 4, pair sub-case and (W5-a) empty (45A, 45B, 47A with Script AY), (W5-b), (W5-c) open; open: L-W4 z = 6 and b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); rewrite in sessions 51-52"},
 "next": "E: L-W4 leftovers, (W5-b) first (same-node tau-stages agree on E_4, so N_4^0 is spanned by pair differences; then lemma 45.1), then z = 6 with Lemmas 47.1, 47.2",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 46A [CHECKED].** From D(1), Σ_l b_lφ(c_l)a_li − b_i∫_{c_i}^1 φ = Δ_φ(i) for cubics φ with φ(1) = 0. Column 11 gives x(φ) = b_11 I_x(φ), and a_{11,i} = k(i) + a_{j,i} merges the weights. Column 10 gives ŷ(φ) = (b̂_10/a)Φ(v) − 4v w_4Φ_4. (K_i): kA ∈ 𝒩, and columns 11 and 10 leave s̃(c − v)k.

**Theorem 46B [CHECKED], in a different normalisation.** In the basis A = Φ(v), B = Φ′(v), E = Φ_4 of 𝒬*, for a node c with r_c = 1 − c:

(δ′) Φ′(c) = r_c·[6(r_c − p)/p³·A + (3r_c − 2p)/p²·B + 2(p − r_c)(2r_c − p)·E].

- *Column 9.* λ = r²(3p − 2r)/p³, s̃ = −p/(3p − 2r), 4w_4a/b̂_10 = hp³/(3p − 2r), as stated.
- *Column 8, weighted.* In the unknowns V = 2r(r − p)b̂_9a_98, β = b̂_8q², κ′ = k(8)b̂_10p³/a, after eliminating a_{10,8} by (K_8), the 3×3 determinant is −3p·(p − q)(q − r)², up to the factor −1/(3p − 2r). This agrees with session 46. So a weighted stage 8 has b̂_8 = 0, a contradiction.
- *Column 8 in T.* (M_8) alone gives 1 − c_8 as a function of (p, r). Adding (K_8) gives (p + r)(p − r) = −p(2r − p), that is r = 2p, and then c_8 = c_9.
- *Check at r = 2p:* (p/12)Φ′(w) − (2p/3)Φ′(v) = Φ(v) − p⁴Φ_4, from (δ′).
- *Column 7.* p⁴·(A-equation) + (E-equation) gives k(7)b̂_10/a = b̂_7q²(2p − q)/p³, and a_97 as stated.

**Remark.** Session 46's caveat "at q = 2p column 7 is singular" is moot. The weighted stages 7 and 9 are not the pair {j, 11}, so c_7 ≠ c_9.

**Corollary 46C [CHECKED]** as a reduction. Its node list is still an expectation. I re-checked the first set against the quartic 21z⁴ + 7a_0z³ − 14z² − 3a_0z + 1: with a_0 ≈ 0.96396 the root product is 0.047621 ≈ 1/21 and e_2 = −0.666678 ≈ −2/3.

## 3. Work

### 3.1 Setting

(W5-a): M = 0, z = 5, b_1 ≠ 0, Z = T = {2, 3, 4, f, 8} on five distinct nodes, f ∈ {5, 6}. The weighted stages are 1, f′, 7, 9, 10, 11, 12 with c_11 = c_j, j ∈ {f′, 7, 9, 10}.

From session 46: v = c_10 = 1 − p, c_8 = c_9 = 1 − 2p, k = a_11 − a_j ∈ N_5, a = k(10) ≠ 0, k(9) = −4ab̂_9/b̂_10, k(7) = (a/b̂_10)b̂_7q²(2p − q)/p³ with q = 1 − c_7. Put q′ = 1 − c_f′.

W_4 = 0, so each weighted stage i has Σ_j a_ij g(c_j) = ∫_0^{c_i}g for deg g ≤ 3.

By Lemma 13C (m ≥ 3), D_4 = span(τ, cτ, c²τ). Since τ∘τ ∈ D_4, τ_t = Q(c_t) on T with deg Q ≤ 2, and Q(c_t) ≠ 0 there.

### 3.2 Lemma 47.1 (Q-lemma) [PROOF]

Let i be weighted. A(cτ) ∈ D_4 vanishes on weighted stages, so Σ_{t∈T} a_it c_tQ(c_t) = 0. The polynomial tQ(t) is a cubic, so

∫_0^{c_i} tQ = Σ_{j<i} a_ij c_jQ(c_j) = Σ_{j∉T, 1<j<i} a_ij c_jQ(c_j).

Stage 1 drops out because c_1 = 0. The second identity is the same with Aτ ∈ D_3 and g = Q. ∎

In (W5-a) every stage between 1 and f′ lies in T (f′ = 5: stages 2, 3, 4; f′ = 6: stages 2 to 5). Hence

**(T1) R(c_f′) = ∫_0^{c_f′} tQ(t)dt = 0.**

For row 7: R(c_7) = a_{7f′}c_f′Q(c_f′).

### 3.3 Lemma 47.2 [PROOF]

Let ρ ∈ N_5 and h a cubic. Q(c)h(c) ∈ P_5(c) ⊂ E_5, and h(c)τ ∈ E_5 (degree ≤ 5). So

0 = Σ_i ρ_iQ(c_i)h(c_i) = Σ_{t∈T} ρ_tτ_th(c_t) + Σ_{i∉T} ρ_iQ(c_i)h(c_i),

and the first sum is ρ·(h(c)τ) = 0. ∎

*In (W5-a), ρ = k.* Off T, k lives on J′ = {1, f′, 7, 9, 10}, five distinct nodes 0, c_f′, c_7, c_9, c_10. A row on five distinct nodes that kills cubics is a multiple of 1/Π′_{J′}:

(k-Q) k(i)Q(c_i)Π′_{J′}(c_i) = ν for i ∈ J′.

If ν = 0, then Q vanishes at c_7, c_9, c_10, because k(7), k(9), k(10) ≠ 0 (q ≠ 2p). Three distinct roots give Q ≡ 0, a contradiction. So ν ≠ 0, and Q is the unique quadratic through three known values, up to the scale ν.

### 3.4 Lemma 47.3 and Theorem 47A

**Weights.** In s = 1 − t the six weighted nodes are 0, p, 2p, q, q′, 1. Let W(s) = s(s − 1)(s − p)(s − 2p)(s − q)(s − q′) and I_i = ∫_0^1 W/(s − s_i)ds. The interpolatory weight is b̂_i = I_i/(s_iΠ′_{J′}(c_i)), because the factor s_i − 0 belongs to stage 12 and the other four differences form Π′_{J′}(c_i).

**Lemma 47.3 [PROOF].** By 46C, Π_4 = W/(s(s − 1)) is proportional to π_4(z) + a_0π_3(z), z = 2s − 1. Christoffel–Darboux for the weight 1 − z²:

K_3(z, y) = const·[π_4(z)π_3(y) − π_3(z)π_4(y)]/(z − y).

At a root y = z_i, π_4(z_i) = −a_0π_3(z_i), so the bracket is π_3(z_i)·(π_4 + a_0π_3)(z). Hence Π_4(s)/(s − s_i) = const·K_3(z, z_i)/π_3(z_i). Integrating against the weight, with ∫wK_3(·, z_i) = 1, gives I_i = C_0/π_3(z_i). Also π_3(z_i) ≠ 0, since π_3 and π_4 have no common root. ∎

**Theorem 47A.** Insert k(10), k(9), k(7) and b̂_iΠ′_{J′}(c_i) = I_i/s_i into (k-Q). With ν′ = νb̂_10/a:

Q(c_10) = ν′p/I_10, Q(c_9) = −ν′p/(2I_9), Q(c_7) = ν′p³/(q(2p − q)I_7).

By Lemma 47.3, with Q̃(s) = Q(1 − s) and a common nonzero factor removed:

**Q̃(p) = π_3(2p − 1), Q̃(2p) = −π_3(4p − 1)/2, Q̃(q) = p²π_3(2q − 1)/(q(2p − q)).**

(T1) reads ∫_{q′}^1 (1 − s)Q̃(s)ds = 0. Everything in it is a function of the node set: p a root of the sextic, {q, q′} the companions in either order (which of them is stage 7). The pair index j does not enter. ∎

**Hand evaluation [NEEDS COMPUTATION: Script AY; the numbers below are hand arithmetic on 5-digit nodes].**

| p | c_7 | c_f′ | Q̃(p), Q̃(2p), Q̃(q) | Q(t) | (T1) |
|---|---|---|---|---|---|
| 0.29818 | 0.91978 | 0.13542 | 0.7506, 0.2640, −3.4867 | −11.960 + 46.764t − 40.827t² | −0.0744 |
| 0.29818 | 0.13542 | 0.91978 | 0.7506, 0.2640, −0.2018 | −0.4471 + 1.8364t − 0.1852t² | +0.2541 |
| 0.80904 | 0.83957 | 0.52537 | −0.2014, −35.782, −0.4346 | −5.0094 + 30.987t − 30.417t² | +0.2271 |
| 0.80904 | 0.52537 | 0.83957 | −0.2014, −35.782, +0.1825 | −4.1785 + 27.980t − 37.457t² | −0.6059 |

In row 1, Q < 0 on all of [0, c_f′], so the sign is certain. In the other rows the value is 12% to 50% of the largest term, far above the input error.

**Conclusion.** Given Script AY (or the table), **(W5-a) is empty.**

### 3.5 By-products, for the record

**(T2), the second closed test [PROOF].** (k-Q) at f′ gives k(f′). Column f′ of the merged form gives

k(f′)b̂_10/a = [b̂_f′q′²(2p − q′)² + 4b̂_7a_{7f′}·q(q − p)(2p − q)]/(p³(2p − q′)),

and row 7 gives a_{7f′} = R(c_7)/(c_f′Q(c_f′)). Together this is one more equation on the node set. It is needed only if (T1) vanishes somewhere.

**T-columns [PROOF].** For a weighted l ∈ {f′, 7, 9, 10}, a_ltτ_tΠ′_T(c_t) = N_l(c_t) with deg N_l ≤ 2 and leading coefficient θc_lD(c_l) (Lemma 46.1(c)); N_l vanishes at the T-nodes above l. With X_l = ab̂_lN_l/(κb̂_10), (M_t) for t ∈ T becomes the polynomial identity of the STATE. Its c² part is θΣ_l b̂_lc_lD(c_l)Φ′(c_l) = θ∫tD(t)Φ′ = 0, automatically. At c = c_8 it is session 46's column 8. The linear part leaves one free constant.

**Divisibility [PROOF].** k kills P_5(c), with k = ν/(QΠ′_{J′}) on J′ and κ/(QΠ′_T) on T. By residues this is equivalent to νΠ_T + κΠ_{J′} = Q·H with deg H ≤ 3. Both sides vanish at c_8 = c_9, which gives the form in the STATE.

## 4. Computations to run

**Script AY.**

*Purpose.* Decide (T1) of Theorem 47A.

- A: the identity (δ′), the column-8 check at r = 2p, column 7.
- B (mpmath, 50 digits; from raw definitions, not through Lemma 47.3): for every real root p of the sextic and both assignments of the companions, the six weights, k(7), k(9), k(10), Q by interpolation of (k-Q), and R(c_f′). It also checks Lemma 47.3 numerically and compares with the hand table.
- C (exact): the companion quadratic m_2(p, q) modulo the sextic, the numerator of (T1) reduced modulo m_2 and the sextic, its resultant with m_2, and the gcd with the sextic.

*Confirming outcome.* ALL PASS. C4 (gcd of degree 0) means (T1) fails at every root of the sextic, real or complex, for both assignments. Then (W5-a) is empty.

*Refuting outcomes.*
- A FAIL in A breaks my re-derivation of 46B.
- A FAIL in B2 breaks Lemma 47.3; B3 and C would then be the wrong test, and B1's raw value decides.
- A FAIL in B1 or C4 means (T1) holds at some node set: (W5-a) survives there, and (T2) is the next test.
- A FAIL in B3 alone means my hand arithmetic was off; it does not affect the theorem.
- A FAIL in C2 means a degenerate node set among the roots; read B for that root.

*Not checked.* Lemmas 47.1 and 47.2, and the frame of sessions 45 and 46.

*Expected time.* Under two minutes.

```python
import sympy as sp, mpmath as mp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Zr = lambda e: sp.cancel(sp.together(e)) == 0
p, q, r, t, s = sp.symbols('p q r t s')
e0, e1, e2 = sp.symbols('e0 e1 e2')
pi3 = lambda x: 7*x**3 - 3*x
pi4 = lambda x: 21*x**4 - 14*x**2 + 1

# ---------- A: identities behind 46B, re-derived
v = 1 - p
Phi = (t - 1)**2*(e0 + e1*(t - v) + e2*(t - v)**2)
dPhi = sp.diff(Phi, t)
Av, Bv, Ev = Phi.subs(t, v), dPhi.subs(t, v), e2
dc = dPhi.subs(t, 1 - r)
check('A1 (delta\') Phi\'(c) in the basis A, B, E',
      Zr(dc - r*(6*(r - p)/p**3*Av + (3*r - 2*p)/p**2*Bv
                 + 2*(p - r)*(2*r - p)*Ev)))
check('A2 column 8 at r = 2p: (p/12)Phi\'(w) - (2p/3)Phi\'(v) = Phi(v) - p^4 Phi_4',
      Zr(p/12*dc.subs(r, 2*p) - sp.Rational(2, 3)*p*Bv - (Av - p**4*Ev)))
B7, B9, K7, a97, U10 = sp.symbols('B7 B9 K7 a97 U10')
e7 = sp.expand(B9*a97*dc.subs(r, 2*p) + U10*Bv + B7*Phi.subs(t, 1 - q)
               - K7*(Av + p**3*(p - q)*Ev))
sol = sp.solve([sp.diff(e7, x_) for x_ in (e0, e1, e2)], [K7, a97, U10], dict=True)
check('A3 column 7: k(7) b10/a = b7 q^2 (2p-q)/p^3, a_97 as stated',
      len(sol) == 1 and Zr(sol[0][K7] - B7*q**2*(2*p - q)/p**3)
      and Zr(sol[0][a97] - B7*q**2*(q - p)/(12*p**2*B9)))

# ---------- the sextic
Np = sp.expand(pi4(2*p - 1)*pi3(4*p - 1) - pi3(2*p - 1)*pi4(4*p - 1))
Q6 = sp.Poly(sp.cancel(Np/p), p)
Q6e = Q6.as_expr()
check('S1 the node condition is a sextic in p', Q6.degree() == 6)
print('   sextic:', sp.factor(Q6e), flush=True)

# ---------- B: numerical test (T1) from raw definitions
mp.mp.dps = 50
tol = mp.mpf(10)**(-30)
hand = [(0.29818, 0.91978, -0.0744), (0.29818, 0.13542, 0.2541),
        (0.80904, 0.83957, 0.2271), (0.80904, 0.52537, -0.6059)]
ncases = 0
for rt in mp.polyroots([mp.mpf(int(c_)) for c_ in Q6.all_coeffs()],
                       maxsteps=500, extraprec=400):
    if abs(mp.im(rt)) > tol:
        continue
    p0 = mp.re(rt)
    tag = 'p = ' + mp.nstr(p0, 12)
    if abs(pi3(2*p0 - 1)) < tol:
        print('   ' + tag + ': pi_3 vanishes, skipped', flush=True); continue
    a0 = -pi4(2*p0 - 1)/pi3(2*p0 - 1)
    try:
        zs = mp.polyroots([21, 7*a0, -14, -3*a0, 1], maxsteps=500, extraprec=400)
    except Exception:
        print('   ' + tag + ': multiple node, skipped', flush=True); continue
    if any(abs(mp.im(x)) > tol for x in zs):
        print('   ' + tag + ': complex companions, not admissible', flush=True); continue
    sn = [(mp.re(x) + 1)/2 for x in zs]
    sn.remove(min(sn, key=lambda x: abs(x - p0)))
    sn.remove(min(sn, key=lambda x: abs(x - 2*p0)))
    for qv, qpv in ((sn[0], sn[1]), (sn[1], sn[0])):
        # stages 1, f', 7, 9, 10, 12
        X = [mp.mpf(0), 1 - qpv, 1 - qv, 1 - 2*p0, 1 - p0, mp.mpf(1)]
        if min(abs(X[i] - X[j]) for i in range(6) for j in range(i)) < mp.mpf(10)**(-12):
            print('   ' + tag + ': coincident nodes, not admissible', flush=True); continue
        V = mp.matrix(6, 6)
        for m_ in range(6):
            for i in range(6):
                V[m_, i] = X[i]**m_ if m_ else mp.mpf(1)
        Bw = mp.lu_solve(V, mp.matrix([mp.mpf(1)/(m_ + 1) for m_ in range(6)]))
        res = max(abs(sum(Bw[i]*X[i]**m_ for i in range(6)) - mp.mpf(1)/(m_ + 1))
                  for m_ in (6, 7, 8))
        dPi = lambda i: mp.fprod([X[i] - X[l] for l in range(5) if l != i])
        K = {2: Bw[2]*qv**2*(2*p0 - qv)/p0**3, 3: -4*Bw[3], 4: Bw[4]}
        Qv = {i: 1/(K[i]*dPi(i)) for i in (2, 3, 4)}
        M3 = mp.matrix([[1, X[i], X[i]**2] for i in (2, 3, 4)])
        cf = mp.lu_solve(M3, mp.matrix([Qv[i] for i in (2, 3, 4)]))
        L = X[1]
        R = cf[0]*L**2/2 + cf[1]*L**3/3 + cf[2]*L**4/4
        scale = abs(cf[0])*L**2/2 + abs(cf[1]*L**3)/3 + abs(cf[2])*L**4/4
        Vn = {4: pi3(2*p0 - 1), 3: -pi3(4*p0 - 1)/2,
              2: p0**2*pi3(2*qv - 1)/(qv*(2*p0 - qv))}
        rat = [Qv[i]/Vn[i] for i in (2, 3, 4)]
        Rn = R/rat[2]
        ncases += 1
        lab = tag + ', c_7 = ' + mp.nstr(X[2], 8) + ', c_f\' = ' + mp.nstr(X[1], 8)
        print('   ' + lab + ': (T1) = ' + mp.nstr(Rn, 12) + '  relative '
              + mp.nstr(R/scale, 6) + '  quadrature residual ' + mp.nstr(res, 3), flush=True)
        check('B1 (T1) is not zero at ' + lab,
              res < mp.mpf(10)**(-25) and abs(R/scale) > mp.mpf(10)**(-8))
        check('B2 Lemma 47.3: raw Q-values proportional to the pi_3 formula',
              max(abs(x/rat[0] - 1) for x in rat) < mp.mpf(10)**(-25))
        for hp, h7, hv in hand:
            if abs(p0 - hp) < 1e-4 and abs(X[2] - h7) < 1e-4:
                check('B3 hand value %.4f reproduced' % hv, abs(Rn - hv) < 2e-3)
check('B4 at least one admissible case was tested', ncases >= 1)

# ---------- C: exact decision by a gcd with the sextic
zp, z2, zq = 2*p - 1, 4*p - 1, 2*q - 1
Ppq = sp.expand(pi4(zq)*pi3(zp) - pi3(zq)*pi4(zp))
m3, r3 = sp.div(Ppq, q - p, q)
m2, r2 = sp.div(sp.expand(m3), q - 2*p, q)
m2 = sp.expand(m2)
check('C1 companions: quartic = (q-p)(q-2p) m2 modulo the sextic',
      sp.expand(r3) == 0 and sp.rem(sp.expand(r2), Q6e, p) == 0
      and sp.Poly(m2, q).degree() == 2)
cop = lambda e: sp.gcd(sp.Poly(sp.expand(e), p), Q6).degree() == 0
check('C2 nondegenerate at every root: pi_3 != 0, companions not in {0, 1, p, 2p}',
      cop(sp.Poly(m2, q).LC()) and cop(pi3(zp)) and cop(pi3(z2)) and cop(p)
      and all(cop(m2.subs(q, x_)) for x_ in (0, 1, p, 2*p)))
a0s = -pi4(zp)/pi3(zp)
qq = 2 - a0s/6 - 3*p - q
xs = [p, 2*p, q]
Vs = [pi3(zp), -pi3(z2)/2, p**2*pi3(zq)/(q*(2*p - q))]
Qt = sum(Vs[i]*sp.prod([(s - xs[l])/(xs[i] - xs[l]) for l in range(3) if l != i])
         for i in range(3))
L2 = sp.cancel(sp.diff(Qt, s, 2)/2)
L1 = sp.cancel(sp.diff(Qt, s).subs(s, 0))
L0 = sp.cancel(Qt.subs(s, 0))
F = lambda x_: L0*x_ + (L1 - L0)*x_**2/2 + (L2 - L1)*x_**3/3 - L2*x_**4/4
num, den = sp.fraction(sp.cancel(sp.together(F(1) - F(qq))))
num = sp.expand(num)
print('   numerator of (T1): degree', sp.Poly(num, q).degree(), 'in q,',
      sp.Poly(num, p).degree(), 'in p', flush=True)
R1 = sp.prem(num, m2, q)
cfs = [sp.rem(sp.expand(c_), Q6e, p) for c_ in sp.Poly(R1, q).all_coeffs()]
R1r = sp.expand(sum(c_*q**(len(cfs) - 1 - i) for i, c_ in enumerate(cfs)))
check('C3 (T1) is not identically zero on the node variety', R1r != 0)
G = sp.rem(sp.expand(sp.resultant(m2, R1r, q)), Q6e, p)
g = sp.gcd(sp.Poly(G, p), Q6)
print('   gcd with the sextic:', g.as_expr(), flush=True)
check('C4 (T1) fails at every root of the sextic, both assignments: gcd has degree 0',
      G != 0 and g.degree() == 0)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output: the factorised sextic, every `(T1) =` line, the gcd line and the final line. Script AX (session 46) and Script AN (session 38) are still pending; neither is needed for Theorem 47A.


---

<!-- session 48, 2026-12-10 18:03, 13 min -->

## 1. STATE

**Headline.** Nothing was run. Three results on leaf L-W4 (M = 0, z ≥ 4, m ≥ 2), all with b_1 ≠ 0:

- **(W5-b) is empty** by a short hand proof (Theorem 48A). There 𝒩 is spanned by three pair differences, so a weighted stage sees no row of 𝒩 and the column lemma 13.1 applies. The two-column lemma 45.1 is not needed.
- **z = 6 with T = Z and m ≥ 3 reduces to one closed test on the four interior weighted nodes** (Theorem 48B): five polynomial equations in four unknowns. Script AZ decides it exactly. I do not know its outcome.
- **(W5-c) is framed** (Proposition 48C): Δ_2 = α(e_j − e_j′) for a weighted pair, and k = a_j − a_j′ lives on the single node class of the τ-triple, whose node must be a weighted node.

**Setting.** 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows. dim D_4 = 3, and 𝒩 = rows of N_4 vanishing at stage 12 has dimension 3. T = supp τ ⊂ Z; W_4 = 0, so every stage off T has stage order 4. J′ = weighted stages below 12. 𝒬 = cubics vanishing at 1.

**Established this session.**

- **Session 47 [CHECKED]:** Lemmas 47.1, 47.2, 47.3 and the algebra of Theorem 47A. No error (section 2).
- **Fact F [PROOF].** For real w and y ≠ 1, the functional I_y(φ) = ∫_y^1 φ is not a multiple of δ_w on 𝒬. This is Lemma 13.1 for a single carrier node, re-proved.
- **Theorem 48A [PROOF, given 13A, 13C].** L-W4, z = 5, b_1 ≠ 0, T = Z on three node values: empty.
- **Theorem 48B [PROOF of the reduction; emptiness NEEDS COMPUTATION, Script AZ].** L-W4, z = 6, b_1 ≠ 0, T = Z, m ≥ 3. Let the weighted stages be 1, k_4 < k_3 < k_2 < k_1, 12 with nodes 0, y_4, y_3, y_2, y_1, 1. Then:
  - T has six distinct nodes, and τ = γ(c − y_1)(c − y_2) on T.
  - Δ_2 = λ/Π_8′(c) on the eight stages T ∪ {k_2, k_1} and zero elsewhere.
  - 𝒩 = span(Δ_2, cΔ_2, c²Δ_2), so stages 1, k_4, k_3 see no row of 𝒩.
  - The nodes satisfy three equations (Qd) (the quartic Π(t − y_i) is orthogonal to quadratics for the weight t(1 − t)), and:
    - (E3) ∫_{y_3}^1 (1 − t)(t − y_1)(t − y_2) dt = 0;
    - (E4) ∫_0^{y_4} t(t − y_1)(t − y_2) dt = 0.
- **Corollary [PROOF].** z = 6, b_1 ≠ 0, T = Z on at most five node values (m ≥ 3): empty, with no computation.
- **Proposition 48C [PROOF, given 22A].** (W5-c): z = 5, b_1 ≠ 0, m = 2, T = Z = triple at node x plus pair, with three τ-values on the triple.
  - Δ_2 vanishes on T, and Δ_2 = α·ε with ε = e_j − e_j′ ∈ N_6, a weighted pair at a node w.
  - k = εA = a_j − a_j′ ∈ N_5 is nonzero with (c − x)k = 0.
  - On the triple, k(t) = κ/(τ_tΠ′(τ_t)) with κ ≠ 0.
  - x is a weighted node: a weighted stage i_x at node x has k(i_x) = −κ/(τ_1τ_2τ_3) ≠ 0.
  - N_5 ∩ 𝒩 = span(ε, k).

**What this changed.** L-W4 with b_1 ≠ 0 is now:

| Sub-leaf | Status |
|---|---|
| z = 4 | empty (44A, 44B) |
| z = 5, \|T\| = 4 | empty (45A) |
| z = 5, pair case | empty (45B) |
| z = 5, (W5-a) | empty (47A; Script AY pending) |
| z = 5, (W5-b) | **empty (48A)** |
| z = 5, (W5-c) | open, framed (48C) |
| z = 6, T = Z, m ≥ 3 | **closed test (48B; Script AZ)** |
| z = 6, \|T\| ≤ 5 (W6-e) | open |
| z = 6, m = 2 (W6-m2) | open |
| z ≥ 7 | impossible (Lemma 44.3) |

L-W4 with b_1 = 0 is untouched.

**Where 12 stages is used.** Through dim 𝒩 = 3 only. No stored tableau has W_4 = 0, so nothing here can be calibrated at 13 stages.

**Resting on.** Hand proofs 13A, 13C (τ = Q(c) for m ≥ 3), 22A (m = 2), Butcher's bound; Script AZ for 48B.

**Agenda.**

- D2: unchanged. L-α is (X1-67) alone (Script AN pending).
- E: L-P1 empty (40A). L-W4 as in the table. L-α3Z, L-L2, L-K, L-M1m3 open.
- F: unchanged (30F, 31D).
- G: sessions 51 and 52.

**Plan** (four sessions after this one).

- 49: L-α3Z (fourth row of N_4, then 33A).
- 50: (W5-c) from 48C, then short remarks on L-L2, L-K, L-M1m3, L-F.
- 51–52: G.

**Where session 49 should start.** L-α3Z, as in the brief's item 4. All m = 1 leaves have (dim D_5, π_5, n_5) = (5, 1, 2) by 42B, and N_4 = 𝒩 ⊕ ℝκ_4. First find 𝒩 ∩ ℝ^Z, the rows supported on zero-weight stages. A weighted stage that sees no row of 𝒩 is impossible unless two node values ≠ 1 sit above it (Lemma 13.1). This is what closed (W5-b) here.

**Where session 50 should start**, for (W5-c):

1. Stage 11 = j by deletion (a zero-weight stage 11 is unused by D(1)).
2. Rows 11 and j′ of A differ only in columns of node x.
3. Δ_3 = α_3ε + β_3k, so Δ_2 and Δ_3 vanish at every weighted stage off nodes w and x.
4. The second-node lemma of session 23 then gives 3(1 − w) = 2(1 − y) at the highest weighted stage with node y ∉ {1, w, x}.
5. The third row of 𝒩 is the unknown; get it from column 10 as in 46A.

```json
{"session": 48, "item": "E",
 "verdict": "Leaf L-W4 (b_1 != 0): sub-leaf (W5-b) (z = 5, five tau-stages on three node values) is empty by a short hand proof: N_4^0 is spanned by three pair differences (two on supp tau, one weighted pair), so the highest other weighted stage sees no row of N_4^0 and has only one node value != 1 above it, against the column lemma 13.1. New, z = 6 with supp tau = Z and m >= 3: Delta_2 kills quartics times Q on the weighted stages, so Q vanishes at the top weighted node; a node count then forces six distinct tau-nodes, Q = gamma (t-y_1)(t-y_2) with y_1, y_2 the nodes of the two highest weighted stages, Delta_2 = lambda/Pi_8' on eight stages and N_4^0 = span(c^k Delta_2); the silent third weighted stage and the first weighted stage give two closed equations which, with quasi-orthogonality, are five equations in the four interior weighted nodes (Script AZ decides; outcome unknown). z = 6 with supp tau = Z on at most five node values is empty outright. (W5-c) framed: Delta_2 = alpha(e_j - e_j') in N_6, k = a_j - a_j' lives on the node class of the tau-triple, whose node is a weighted node. Session 47 re-derived, no error. Left in L-W4: (W5-c), z = 6 with a zero-weight stage off supp tau or m = 2, and b_1 = 0. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 with b_1 != 0: z = 4 empty, z = 5 empty except (W5-c) (framed, 48C; (W5-a) needs Script AY), z = 6 with supp tau = Z and m >= 3 reduced to a closed node test (48B, Script AZ), z = 6 other sub-cases open; L-W4 with b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3 open", "F": "in progress: Proposition 30F, Corollary 31D", "G": "written (sessions 32, 33); rewrite in sessions 51-52"},
 "next": "E: L-alpha3Z (rows of N_4^0 supported on zero-weight stages, then Lemma 13.1 and 33A); session 50: (W5-c) from Proposition 48C",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 47.1 [CHECKED].** At a weighted stage i, A(cτ) ∈ D_4 vanishes, so Σ_{t∈T} a_it c_tQ(c_t) = 0. Stage order 4 applied to the cubic tQ(t) gives ∫_0^{c_i} tQ = Σ_{j∉T, 1<j<i} a_ij c_jQ(c_j). In (W5-a) every stage between 1 and f′ lies in T for both placements of f, so (T1) holds.

**Lemma 47.2 [CHECKED].** For ρ ∈ N_5 and a cubic h, both Q(c)h(c) and h(c)τ lie in E_5. Their difference is supported off T, so (ρ_iQ(c_i)) off T kills cubics.

**Lemma 47.3 [CHECKED].** At a root z_i of π_4 + a_0π_3, the Christoffel–Darboux bracket is π_3(z_i)(π_4 + a_0π_3)(z). So Π_4(s)/(s − s_i) is a constant times K_3(·, z_i)/π_3(z_i), and integrating against the weight gives I_i = C_0/π_3(z_i).

**Theorem 47A [CHECKED, algebra only].** W′(s_i) = s_i·Π′_{J′}(c_i), since four sign changes cancel. Inserting session 46's k(10), k(9), k(7) into (k-Q) gives the three values Q̃(p) : Q̃(2p) : Q̃(q) as stated. I did not re-derive session 46's k-values; session 47 did. The four hand values of (T1) are unverified until Script AY runs.

No error found.

## 3. Work

### 3.1 Two tools

**Column identity [CHECKED, sessions 17, 44].** With D(1), for a cubic φ = Σ q_r t^{r−1} and every stage i:

Σ_{l>i} b_lφ(c_l)a_li − b_i∫_{c_i}^1 φ = Δ_φ(i), with Δ_φ = q_2Δ_2 + q_3Δ_3 + q_4Δ_4 ∈ 𝒩.

**Fact F [PROOF].** Let y ≠ 1 and w be real, p = 1 − y, ω = 1 − w. Take φ = (t − 1)(t − w)² ∈ 𝒬. Then δ_w(φ) = 0, and I_y(φ) = −p²(6ω² − 8ωp + 3p²)/12. The quadratic form has discriminant −8, so I_y(φ) ≠ 0. Hence I_y ∉ ℝδ_w on 𝒬. ∎

**Consequence (silent column).** Let k be weighted with c_k ≠ 1, with every row of 𝒩 zero at k. Then the weighted stages above k with node ≠ 1 cannot all share one node value. Otherwise the identity on 𝒬 reads m·δ_w = b_kI_{c_k}, which forces b_k = 0.

### 3.2 Theorem 48A: (W5-b) is empty [PROOF]

*Setting.* z = 5, b_1 ≠ 0, T = Z, five τ-stages on three node values.

**Step 1.** m = 3, so by 13C D_4 = span(τ, cτ, c²τ) and τ = Q(c) on T. Hence τ is constant on each node group of T, and D_4 is the space of vectors on T that are constant on the three groups.

**Step 2.** E_4 = P_4(c) + D_4. If t, t′ ∈ T share a node, e_t − e_t′ kills P_4(c) and D_4, and vanishes at stage 12. So it lies in 𝒩. These differences span 𝒩_T, the zero-group-sum rows on T, of dimension 5 − 3 = 2.

**Step 3.** The restriction 𝒩 → ℝ^T has image in Ann_T(D_4) = 𝒩_T, and 𝒩_T ⊂ 𝒩. So 𝒩 = R ⊕ 𝒩_T, where R is the space of rows on J′ killing quartics, and dim R = 1. J′ has six stages, so it has n′ ≥ 5 distinct nodes.

**Step 4: n′ = 5.** Suppose n′ = 6. Then R = ℝr with r nowhere zero on J′. Write Δ_2 = αr + n_T. Since Δ_2 ∈ N_6, cΔ_2 ∈ 𝒩, and c·n_T ∈ 𝒩_T. So αc·r ∈ ℝr, which on six distinct nodes forces α = 0. Then Δ_2 lives on T. But at the highest weighted stage k with c_k ≠ 1, Δ_2(k) = b_k(1 − c_k)²/2 ≠ 0. Contradiction.

So exactly two stages j′ < j of J′ share a node w, and 𝒩 = ℝ(e_j − e_j′) ⊕ 𝒩_T.

**Step 5.** J′ ∖ {j′, j} has four stages on distinct nodes, different from w. At most one of these nodes is 1 and at most one is stage 1 (or none, if j′ = 1). So there is a stage k ≠ 1 in this set with c_k ≠ 1; take the highest. Every weighted stage above k has node w or 1. Every row of 𝒩 vanishes at k. The silent-column consequence gives b_k = 0. Contradiction. ∎

*Why (W5-a) was harder.* There the lift of Ann_T(D_4) to 𝒩 has components on the weighted stages. Here it has none.

### 3.3 Theorem 48B: z = 6, T = Z, m ≥ 3

*Setting.* Z = T has six stages. The weighted stages are 1, k_4 < k_3 < k_2 < k_1, 12.

**Step 0 [PROOF].** The six weighted nodes are distinct. A rule exact to degree 8 has at least five support nodes. Five nodes containing 0 and 1 would give ∫t(1 − t)Π_3² = 0. So J′ has five distinct nodes 0, y_4, …, y_1, none equal to 1.

**Step 1 (Q-root) [PROOF].** τ = Q(c) on T, deg Q ≤ 2, Q ≠ 0 on T-nodes. For deg h ≤ 4, Q(c)h(c) and h(c)τ lie in E_6, and Δ_2 kills E_6. Their difference is supported off T, and Δ_2(12) = 0. So Σ_{i∈J′} Δ_2(i)Q(c_i)h(c_i) = 0 for all quartics h. On five distinct nodes this gives Δ_2(i)Q(c_i) = 0 on J′. Since Δ_2(k_1) = b_{k_1}(1 − y_1)²/2 ≠ 0, Q(y_1) = 0.

Let ℛ = {i ∈ J′: Q(c_i) = 0}, at most two stages. Δ_2 vanishes on J′ ∖ ℛ.

**Step 2 (node count) [PROOF].** Δ_2 kills P_6(c). Its measure sits on the nodes of ℛ and the T-nodes. These are disjoint, because Q ≠ 0 on T. If they number at most seven, every node sum vanishes, including Δ_2(k_1). So there are exactly eight:

- T has six distinct nodes;
- ℛ = {i_2, k_1}, and Q has two simple real roots, both nodes of J′;
- Δ_2 = λ/Π_8′(c) on S_8 = T ∪ ℛ, λ ≠ 0, nonzero at all eight stages.

**Corollary [PROOF].** If T = Z sits on at most five node values, this case is empty.

**Step 3 [PROOF].** Δ_2, cΔ_2, c²Δ_2 lie in 𝒩 and are independent on eight distinct nodes. So 𝒩 = span(c^kΔ_2, k ≤ 2), and every row of 𝒩 vanishes on J′ ∖ ℛ.

**Step 4 [PROOF].** Suppose i_2 ≠ k_2. Then k_2 is silent and only k_1 lies above it with node ≠ 1, against the silent-column consequence. So i_2 = k_2 and Q = γ(t − y_1)(t − y_2).

Now k_3 is silent, and above it the weighted nodes ≠ 1 are y_1, y_2. The column identity on 𝒬 reads S_1δ_{y_1} + S_2δ_{y_2} = b_{k_3}I_{y_3}. Apply it to φ = (t − 1)(t − y_1)(t − y_2). This gives (E3).

**Step 5 [PROOF].** Every stage between 1 and k_4 lies in T. Lemma 47.1 gives ∫_0^{y_4} tQ = 0, which is (E4).

**Closed forms.** With e_1 = y_1 + y_2 and e_2 = y_1y_2:

- (E4) 3y_4² − 4e_1y_4 + 6e_2 = 0;
- (E3) 3y_3² − 4e_1y_3 + 6e_2 + 2y_3 + 1 − 2e_1 = 0.

(E3) is (E4) after t → 1 − t. All five equations are linear in (e_1, e_2). Solving (E3), (E4) for (e_1, e_2) leaves three polynomial equations in (y_3, y_4).

**[NEEDS COMPUTATION: Script AZ.]** By count the system is overdetermined by one, so I expect no admissible solution. I have not solved it. At the symmetric node set (roots of π_4) rough hand arithmetic gave nonzero residuals of (E4) for every assignment; that is one point of a one-parameter family and proves nothing.

**If a node set survives.** The next tests are Δ_3 = (α + βc)Δ_2 compared at k_1 and k_2 through the top identities, and Δ_2A ∈ span(Δ_2, cΔ_2).

### 3.4 Proposition 48C: frame for (W5-c) [PROOF]

*Setting.* z = 5, b_1 ≠ 0, m = 2, T = Z = T_x ∪ T_x′. T_x is a triple at node x with three distinct τ-values τ_1, τ_2, τ_3. T_x′ is a pair with two distinct τ-values (22A). D_4 = span(τ·1_{T_x}, τ·1_{T_x′}, τ²).

**(a)** Δ_2 kills D_6, which contains τ·1_{T_x}, τ·1_{T_x′}, τ²·1_{T_x}, τ²·1_{T_x′} (from τ² and cτ²) and τ³. On the pair, two equations with determinant τ_sτ_s′(τ_s′ − τ_s) ≠ 0 give Δ_2 = 0. On the triple, Σθτ^k = 0 for k = 1, 2, 3 gives Δ_2 = 0. So Δ_2 lives on J′ and kills P_6(c). J′ has at least five distinct nodes (b_1 ≠ 0), so Δ_2 = α(e_j − e_j′) for a pair sharing a node w, and j is the top weighted stage with node ≠ 1. R = ℝε as in 3.2.

**(b)** ε ∈ N_6 gives k = εA ∈ N_5, with k(12) = 0. If k = 0, rows j and j′ are equal, so k ≠ 0. Also k(j) = 0, so k ∉ ℝε. Let Θ_1 = {θ ∈ Ann_T(D_4): cθ ∈ Ann_T(D_4)}. A θ in Θ_1 kills τ and τ² on each group separately. So Θ_1 = ℝθ_*, with θ_* = 1/(τ_tΠ′(τ_t)) on the triple and 0 on the pair. Every ρ ∈ N_5 ∩ 𝒩 restricts into Θ_1. So k|_T = κθ_*, and κ ≠ 0 because otherwise k ∈ R.

**(c)** (c − x)k ∈ 𝒩 is supported on J′, so it equals βε. At stage j, k(j) = 0 gives β = 0. So (c − x)k = 0.

**(d)** k kills the vector 1. Σ_t 1/(τ_tΠ′(τ_t)) = 1/(τ_1τ_2τ_3) by residues of 1/(zΠ(z − τ_t)). So the weighted stages at node x carry k-sum −κ/(τ_1τ_2τ_3) ≠ 0. Node x is a weighted node. If x = w, the carrier is j′ with k(j′) = a_{jj′}.

**(e)** For ρ ∈ N_5 ∩ 𝒩, ρ − (κ′/κ)k ∈ R. So N_5 ∩ 𝒩 = span(ε, k). ∎

### 3.5 What is left of L-W4

- (W5-c): 48C; the third row of 𝒩 is unknown.
- (W6-e): z = 6 with a zero-weight stage e off T. Step 1 then has six stages, and Δ_2Q(c) is ν/Π_6′ or a pair difference at c_e.
- (W6-m2): z = 6, m = 2. **[PROOF]** For T = Z, the argument of 48C(a) gives only this much: Δ_2 kills P_6(c), and its measure sits on at most seven node values, namely the five nodes of J′ and the two T-nodes. So Δ_2 vanishes at every weighted stage whose node is not a T-node, and the top weighted node is a T-node.
- b_1 = 0: untouched. The six-node count of Step 0 fails there.

## 4. Computations to run

**Script AZ.**

*Purpose.* Decide the closed test of Theorem 48B.

- A: Fact F, the second-node integral, and the 1/Π′ form of a measure on eight nodes killing degree ≤ 6.
- B: the closed forms (E3), (E4); the quasi-orthogonality conditions against the quartic 21z⁴ + 7a_0z³ − 14z² − 3a_0z + 1; elimination of (e_1, e_2); resultants in y_3 and y_4; an exact pair test at all real candidate points; the exceptional line y_4 = y_3 + 1/2.

*Confirming outcome.* ALL PASS. Line B6 then says that no real (y_3, y_4) solves the three eliminated equations with four distinct real nodes off {0, 1}. Then z = 6, b_1 ≠ 0, T = Z, m ≥ 3 is empty.

*Refuting outcomes.*
- A FAIL in A1–A3 breaks Fact F and with it Theorem 48A.
- A FAIL in B1–B3 means my closed forms are wrong; the script's own integrals then decide.
- A FAIL in B6 or B7 lists surviving node sets. The sub-leaf survives there, and the tests at the end of 3.3 come next.
- A FAIL in B5 (a vanishing resultant) means a common factor; the system must then be examined by hand.

*Not checked.* Steps 0–5 of Theorem 48B, Theorem 48A's argument, Proposition 48C.

*Expected time.* Under three minutes. This is a guess: the resultants are of two bivariate polynomials of total degree at most 5.

```python
import sympy as sp, random
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
t, w, y, a0 = sp.symbols('t w y a0')
e1, e2, y3, y4 = sp.symbols('e1 e2 y3 y4')
R = sp.Rational

# ---------- A: functionals on cubics vanishing at 1
om, p = 1 - w, 1 - y
I1 = sp.integrate(sp.expand((t - 1)*(t - w)), (t, y, 1))
I2 = sp.integrate(sp.expand((t - 1)*(t - w)**2), (t, y, 1))
check('A1 I_y((t-1)(t-w)) = -p^2 (3 om - 2p)/6',
      sp.expand(I1 + p**2*(3*om - 2*p)/6) == 0)
check('A2 I_y((t-1)(t-w)^2) = -p^2 (6 om^2 - 8 om p + 3 p^2)/12',
      sp.expand(I2 + p**2*(6*om**2 - 8*om*p + 3*p**2)/12) == 0)
check('A3 6X^2 - 8X + 3 has negative discriminant',
      sp.discriminant(6*t**2 - 8*t + 3, t) < 0)
random.seed(48)
good = True
for _ in range(3):
    xs = []
    while len(xs) < 8:
        v = R(random.randint(-40, 40), random.randint(1, 9))
        if v not in xs:
            xs.append(v)
    V = sp.Matrix(7, 8, lambda i, j: xs[j]**i)
    ns = V.nullspace()
    dP = [sp.prod([xs[i] - xs[l] for l in range(8) if l != i]) for i in range(8)]
    good = good and len(ns) == 1 and len({ns[0][i]*dP[i] for i in range(8)}) == 1
check('A4 eight nodes, degree <= 6 killed: the row is a multiple of 1/Pi\'', good)

# ---------- B: the closed test of Theorem 48B
quad = t**2 - e1*t + e2
F4 = 3*y4**2 - 4*e1*y4 + 6*e2
F3 = 3*y3**2 - 4*e1*y3 + 6*e2 + 2*y3 + 1 - 2*e1
E4i = sp.integrate(sp.expand(t*quad), (t, 0, y4))
E3i = sp.integrate(sp.expand((1 - t)*quad), (t, y3, 1))
check('B1 (E4) = y4^2 F4/12', sp.expand(E4i - y4**2*F4/12) == 0)
check('B2 (E3) = (1-y3)^2 F3/12', sp.expand(E3i - (1 - y3)**2*F3/12) == 0)
zq = 2*t - 1
quart = 21*zq**4 + 7*a0*zq**3 - 14*zq**2 - 3*a0*zq + 1
check('B3 the quartic pi_4 + a0 pi_3 is orthogonal to quadratics for t(1-t)',
      all(sp.expand(sp.integrate(sp.expand(t**(k + 1)*(1 - t)*quart), (t, 0, 1))) == 0
          for k in range(3)))
Ok = [sp.expand(sp.integrate(sp.expand(t**(k + 1)*(1 - t)*quad*(t - y3)*(t - y4)),
                             (t, 0, 1))) for k in range(3)]
den = 4*y3 + 2 - 4*y4
e1s = (3*y3**2 + 2*y3 + 1 - 3*y4**2)/den
e2s = (4*y4*e1s - 3*y4**2)/6
check('B4 (e1, e2) solved from (E3), (E4)',
      sp.cancel(F3.subs({e1: e1s, e2: e2s})) == 0
      and sp.cancel(F4.subs({e1: e1s, e2: e2s})) == 0)
N = []
for k in range(3):
    num, d_ = sp.fraction(sp.cancel(sp.together(Ok[k].subs({e1: e1s, e2: e2s}))))
    num = sp.Poly(sp.expand(num), y3, y4)
    N.append(num.primitive()[1])
    print('   N%d: total degree %d, %d terms' % (k, N[k].total_degree(),
          len(N[k].terms())), flush=True)

def elim(var, other):
    r1 = sp.resultant(N[0].as_expr(), N[1].as_expr(), var)
    r2 = sp.resultant(N[0].as_expr(), N[2].as_expr(), var)
    r3 = sp.resultant(N[1].as_expr(), N[2].as_expr(), var)
    g = sp.gcd(sp.gcd(sp.Poly(r1, other), sp.Poly(r2, other)), sp.Poly(r3, other))
    return g, (r1 != 0 and r2 != 0 and r3 != 0)
g4, nz4 = elim(y3, y4)
print('   eliminant in y4: degree', g4.degree(), ':', sp.factor(g4.as_expr()), flush=True)
g3, nz3 = elim(y4, y3)
print('   eliminant in y3: degree', g3.degree(), ':', sp.factor(g3.as_expr()), flush=True)
check('B5 no resultant vanishes identically', nz4 and nz3)

def real_roots_of(g, var):
    if g.is_zero or g.degree() <= 0:
        return []
    sq = sp.Poly(sp.sqf_part(g.as_expr()), var)
    return [sp.N(r_, 60) for r_ in sp.real_roots(sq)]
survivors = []
if nz4 and nz3:
    r3s, r4s = real_roots_of(g3, y3), real_roots_of(g4, y4)
    print('   real candidates: %d values of y3, %d values of y4'
          % (len(r3s), len(r4s)), flush=True)
    for a_ in r3s:
        for b_ in r4s:
            small = True
            for Nk in N:
                val = abs(sp.N(Nk.as_expr().subs({y3: a_, y4: b_}), 50))
                scale = sum(abs(c_)*abs(a_)**m_[0]*abs(b_)**m_[1]
                            for m_, c_ in Nk.terms())
                small = small and val < sp.Float(10)**(-30)*(scale + 1)
            if not small:
                continue
            dv = sp.N(den.subs({y3: a_, y4: b_}), 50)
            if abs(dv) < sp.Float(10)**(-25):
                print('   common zero on the line den = 0 (see B7):',
                      sp.N(a_, 12), sp.N(b_, 12), flush=True)
                continue
            E1 = sp.N(e1s.subs({y3: a_, y4: b_}), 50)
            E2 = sp.N(e2s.subs({y3: a_, y4: b_}), 50)
            disc = E1**2 - 4*E2
            adm = disc > sp.Float(10)**(-20)
            nodes = [a_, b_]
            if adm:
                nodes += [(E1 + sp.sqrt(disc))/2, (E1 - sp.sqrt(disc))/2]
                allv = nodes + [sp.Float(0), sp.Float(1)]
                adm = min(abs(allv[i] - allv[l]) for i in range(6)
                          for l in range(i)) > sp.Float(10)**(-15)
            print('   common real zero: y3 = %s, y4 = %s, e1 = %s, e2 = %s, admissible: %s'
                  % (sp.N(a_, 15), sp.N(b_, 15), sp.N(E1, 15), sp.N(E2, 15), adm),
                  flush=True)
            if adm:
                survivors.append([sp.N(x_, 15) for x_ in nodes])
for s_ in survivors:
    print('   SURVIVOR (y3, y4, y1, y2):', s_, flush=True)
check('B6 no admissible real node set off the exceptional line', nz4 and nz3
      and not survivors)

# exceptional line: den = 0 forces y3 = 1/4, y4 = 3/4, e1 free
sub = {y3: R(1, 4), y4: R(3, 4)}
check('B7a on den = 0 the numerator of e1 vanishes only at y3 = 1/4',
      sp.expand((3*y3**2 + 2*y3 + 1 - 3*y4**2).subs(y4, y3 + R(1, 2)) - (R(1, 4) - y3)) == 0)
e2x = (3*e1 - R(27, 16))/6
P = [sp.Poly(sp.expand(Ok[k].subs(sub).subs(e2, e2x)), e1) for k in range(3)]
g = sp.gcd(sp.gcd(P[0], P[1]), P[2])
print('   exceptional line, gcd in e1:', g.as_expr(), flush=True)
check('B7 exceptional line y3 = 1/4, y4 = 3/4: no common solution',
      (not g.is_zero) and g.degree() == 0)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output: the two factorised eliminants, every "common real zero" and "SURVIVOR" line, the gcd on the exceptional line, and the final line. Scripts AN (session 38), AX (session 46) and AY (session 47) are still pending. AY is needed for Theorem 47A; none of the three is needed for Theorems 48A and 48B.


---

<!-- session 49, 2026-12-10 18:16, 13 min -->

## 1. STATE

**Headline.** Nothing was run. One new general lemma, with consequences for leaf L-α3Z (shape (α3) with zero weights, which is all of m = 1) and smaller ones for L-K and item F.

- **Lemma 49.1 (zero-weight rank).** For any s-stage explicit method of order 9, with Z′ the zero-weight stages other than stage 1: rank(N_4|_{Z′}) = |Z′| − dim D_4 + dim W_4, and **|Z′| + 2 dim W_4 ≤ s − 6**. The one exception is b_1 = 1/25 with K(c) ∈ W_4 off stage 1, where the bound is s − 5. It needs no D(1), and it sharpens Fang's Lemma 5 by one when b_1 ≠ 0. Khashin's 13-stage family meets it with equality (1 + 6 = 7). At 12 stages the bound is 6.
- **Row M = 1, z = 1 under D(1): the zero weight is b_1** (Theorem 49B). The row is now "leaf (P) with b_1 = 0".
- **L-α3Z is cut by dim W_4 into a short list with rigid zero-weight positions** (Theorems 49B, 49C). The first new sub-leaf, M = 0 with |Z′| = 2, has an explicit 𝒩.

**Setting.** 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows; dim D_4 = 3. N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12 (dim 3). κ_4 = b∘K(c) − e_1 with K = 630·D. Shape (α3): T = supp τ on node a = c_2; stages 3, 4 ∉ T; u = c_3, c_4 = 2u. η = A1_T, with η_3 η_4 ≠ 0; D_4 = span(1_T, η, cη). μ = b∘η, σ = b∘1_T, S = T ∩ J. f = the first stage off T with node outside {0, u, 2u}, where η_f ≠ 0 (Lemma 31.1, quoted).

**Established this session.**

- **Session 48 [CHECKED]:** Fact F, Theorem 48A, Theorem 48B (Steps 0–5 and both closed forms), 48C(d). No error.
- **Lemma 42.1 and Theorem 42B [CHECKED]:** re-proved in section 2, because 49A rests on them.
- **Lemma 49.1 [PROOF]** (any s, no D(1)).
- **Theorem 49A [PROOF, given 31A, 42B, 8E].** In every m = 1 leaf with D(1):
  - N_5 = span(Δ_2, cΔ_2, Δ_2A) is 2-dimensional and lies in 𝒩;
  - N_5 contains Δ_3, σ and μ;
  - 12 ∉ T and η_12 = 0, so b∘D_4 ⊂ 𝒩 and the exception of 49.1 cannot occur: |Z′| + 2 dim W_4 ≤ 6.
- **Theorem 49B [PROOF]** (M = 1, m = 1, D(1)).
  - dim W_4 = 3 ⇔ Z′ = ∅.
  - Otherwise at most one of the stages 3, 4, f is weighted.
  - dim W_4 = 2 ⇒ Z′ is exactly two of {3, 4, f}, and every T-stage is weighted.
  - dim W_4 = 1 ⇒ {3, 4, f} ⊂ Z′, |Z′| ≤ 4, and η = y·1_S on J.
  - Hence z = 1 ⇒ Z = {1}; z = 2 ⇒ b_1 ≠ 0 and Z ⊂ {3, 4, f}; z ≤ 5.
- **Theorem 49C [PROOF]** (M = 0, m = 1, D(1)).
  - dim W_4 = 2 ⇒ |Z′| ≤ 2.
  - dim W_4 = 1 ⇒ |Z′| ∈ {3, 4} and two of {3, 4, f} have zero weight.
  - dim W_4 = 0 ⇒ {2, 3, 4, f} ⊂ Z′ and |Z′| ≤ 6.
  - For |Z′| = 2: 𝒩 = span(μ, cμ, ν), with ν the only row alive on Z′, and one of:
    - (a) **(c − γ)Δ_2 = κμ**, where γ is the node of the zero-weight carrier of Δ_2. That is γ = c_e with Δ_2(e) ≠ 0 if Z′ = {2, e}, e ∉ T; or γ = a with Δ_2(2) = −Δ_2(t) ≠ 0 if Z′ = T = {2, t}. For κ ≠ 0 this is the L-α branch (S) with the root of ℓ pinned at γ and 𝒩 = {w(c)Δ_2}. For κ = 0, Δ_2 sits on node γ.
    - (b) N_5 = span(μ, cμ), μ lives on exactly two node values with zero node sums, T = {2}, and exactly one of 3, 4, f has zero weight.
- **Corollaries [PROOF].**
  - L-K with z = 5 forces b_1 ∈ {0, 1/25}.
  - Without D(1), row M = 0, z = 1 has dim W_4 ≤ 2 unless b_1 = 1/25 with K(c) ∈ W_4. This is Corollary 3 of the squeeze note without D(1).
  - L-W4: |Z′| ≤ 6, which is Lemma 44.3 again, now also for b_1 = 0.

**What this changed: L-α3Z as a list** (D(1); Z′ = Z ∖ {1}).

| Sub-leaf | Data | Status |
|---|---|---|
| M = 0, Z = {1, 2} | (α) with b_1 = 0, dim W_4 = 2 | open: do sessions 34–42 use b_1 ≠ 0? |
| M = 0, \|Z′\| = 2 | dim W_4 = 2; 49C (a) or (b) | open, framed |
| M = 0, \|Z′\| = 3 | dim W_4 = 1; T = {2}; Z′ = {2} ∪ two of {3, 4, f}; stage 5 is the twin; μ on one node with zero sum | open; rows 6, 7 force a node coincidence [SKETCH] |
| M = 0, \|Z′\| = 4 | dim W_4 = 1 or 0 | open |
| M = 0, \|Z′\| = 5, 6 | W_4 = 0; 2, 3, 4, f ∈ Z | open |
| M = 1, z = 1 | Z = {1}; dim W_4 = 3 | leaf (P) with b_1 = 0: open |
| M = 1, \|Z′\| = 2 | dim W_4 = 2; Z′ = two of {3, 4, f}; T = S | open |
| M = 1, \|Z′\| = 3, 4 | dim W_4 = 1; {3, 4, f} ⊂ Z′ | open |

Excluded: M = 1 with |Z′| = 1 or |Z′| ≥ 5; M = 0 with |Z′| ≥ 7.

**Where 12 stages is used.** Only in the number 6 = s − 6. At 13 stages the bound is 7: Khashin's family attains it, the project's family has 3 + 2 = 5, and Moenius's has 4 + 2 = 6.

**Resting on.** Lemma 49.1 uses only Theorem 8E at level 4. Theorems 49A–C also use 31A, 31.1, the (α3) data (24A, 26A, 27A) and 42B, all hand proofs. I could not see whether L-α's and L-P1's closures need b_1 ≠ 0; the two "b_1 = 0" sub-leaves are open until that is read.

**Agenda.**

- D2: L-α is (X1-67) alone (Script AN pending).
- E:
  - L-P1 empty (40A).
  - L-W4 as in session 48's table.
  - L-α3Z as in the table above.
  - L-K: z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}.
  - L-L2 sits exactly on the bound (2 + 4 = 6).
  - L-M1m3: |Z′| ≤ 4 unless the exception.
- F: 30F, 31D, plus the corollary above.
- G: sessions 51–52.

**Plan** (three sessions left). 50: (W5-c) from Proposition 48C. If room, read 40A and 36A for the use of b_1 ≠ 0. 51–52: G.

**Where session 50 should start.** Session 48's five steps for (W5-c). For the synthesis, the first open point of each new sub-leaf is:

1. M = 0, |Z′| = 2, case (a), κ ≠ 0. The twin functional gives δU(c_i)b_i + v(c_i)Δ_2(i) = 0 off the twin, so v(γ) = 0. Run session 36's support lock with the extra carrier e.
2. M = 0, |Z′| = 3. T = {2}, so the row side is that of (α). List the coincidences c_6 = 2u, c_7 ∈ {c_6, 2u}.
3. M = 1, |Z′| = 2. N_5 ∋ σ, with σ ∈ N_6 and σA ∈ N_5.

```json
{"session": 49, "item": "E",
 "verdict": "Leaf L-alpha3Z cut down by a new general lemma (hand proof, no D(1), any s): with Z' the zero-weight stages other than stage 1, rank(N_4 restricted to Z') = |Z'| - dim D_4 + dim W_4 and |Z'| + 2 dim W_4 <= s - 6 (exception: b_1 = 1/25 with K(c) in W_4); Khashin's 13-stage family attains it, and it sharpens Fang's Lemma 5 by one. At 12 stages with D(1), m = 1: N_5 = span(Delta_2, c Delta_2, Delta_2 A) lies in N_4^0 and contains b*1_T and b*eta, so no exception. Row M=1, z=1: the zero weight is b_1 (leaf (P) with b_1 = 0); M=1, z>=2: at most one of stages 3, 4, f weighted, Z' = two of {3,4,f} (dim W_4 = 2) or contains {3,4,f} with |Z'| <= 4 (dim W_4 = 1). M=0: dim W_4 = 2 forces |Z'| <= 2, and for |Z'| = 2 either (c - gamma) Delta_2 = kappa b*eta with gamma the node of the zero-weight carrier (L-alpha branch (S) with the root of l pinned), or N_5 = span(mu, c mu) on two node values; dim W_4 = 1 forces |Z'| in {3,4}; W_4 = 0 forces 4 <= |Z'| <= 6. L-K with z = 5 needs b_1 in {0, 1/25}. No sub-leaf closed. Session 48 re-derived, no error. Nothing run; one script (exact part plus tableau harness) given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 with b_1 != 0 as in session 48 ((W5-c), z = 6 sub-cases open; Scripts AY, AZ pending); L-alpha3Z reduced to eight framed sub-leaves by dim W_4 (49B, 49C), none closed; L-K z = 5 needs b_1 in {0, 1/25}; L-L2, L-M1m3 open", "F": "in progress: 30F, 31D; Lemma 49.1 holds without D(1)", "G": "written (sessions 32, 33); rewrite in sessions 51-52"},
 "next": "E: (W5-c) from Proposition 48C; then G in sessions 51-52",
 "all_settled": false}
```

## 2. Check of the previous session

**Fact F [CHECKED].** With s = 1 − t, ω = 1 − w, p = 1 − y: ∫_y^1 (t − 1)(t − w)² dt = −∫_0^p s(ω − s)² ds = −p²(6ω² − 8ωp + 3p²)/12. The discriminant of 6X² − 8X + 3 is −8, so the integral is nonzero for p ≠ 0. The silent-column consequence follows, also when no stage with node ≠ 1 lies above k.

**Theorem 48A [CHECKED].**
- Step 1: D_4 is the space of vectors on T constant on the three node groups.
- Step 2: differences inside a group kill P_4(c) and D_4 and vanish at stage 12.
- Step 3: Ann_T(D_4) = 𝒩_T has dimension 2, so dim R = 1, and R = rows on the six stages of J′ killing quartics, which gives n′ ≥ 5.
- Step 4: Δ_2(k) = b_k(1 − c_k)²/2 at the top weighted stage with node ≠ 1. I re-derived this from D(1).
- Step 5: at least two of the four remaining stages are neither stage 1 nor at node 1. The argument also covers w = 1.

**Theorem 48B [CHECKED].**
- Step 0: five weighted nodes containing 0 and 1 contradict ∫t(1 − t)Π_3² > 0.
- Step 1: Q(c)h(c) − h(c)τ is supported off T and has degree ≤ 6.
- Step 2: the node sum at y_1 is Δ_2(k_1) alone.
- (E4): ∫_0^y t(t² − e_1t + e_2) = y²(3y² − 4e_1y + 6e_2)/12.
- (E3): I redid the substitution t → 1 − t; the stated form is right.

**Proposition 48C(d) [CHECKED]:** residues of 1/(zΠ(z − τ_t)).

**Lemma 42.1 and Theorem 42B [CHECKED, re-proved].** Let Δ_2 sit on one node value λ with Δ_2A = 0, and let k be the highest weighted stage with node ∉ {λ, 1}.

- D(1) gives, for every stage l: Δ_2(l) = Σ_{m>l} b_m(c_m − 1)a_ml + b_l(1 − c_l)²/2.
- Claim: Δ_2(l) = b_l(1 − c_l)²/2 for all l > k. Top-down induction: for m > l, b_m(c_m − 1) = −2Δ_2(m)/(1 − λ) at carriers, and b_m(c_m − 1) = 0 at non-carriers. So the sum is −(2/(1 − λ))(Δ_2A)(l) = 0.
- The same computation at k gives Δ_2(k) = b_k(1 − c_k)²/2 ≠ 0 with c_k ≠ λ. Contradiction.

So all weighted nodes lie in {λ, 1}, which is impossible. If span(Δ_2, cΔ_2, Δ_2A) had dimension 1, then Δ_2 would sit on one node and Δ_2A = βΔ_2; the top carrier gives β = 0, and 42.1 applies. So the dimension is ≥ 2. ∎

No error found.

## 3. Work

### 3.1 Lemma 49.1 (zero-weight rank) [PROOF]

*Statement.* Take an explicit s-stage method of order ≥ 9. Let Z′ be the stages i ≥ 2 with b_i = 0, J the weighted stages, and W_4 = D_4|_J. Then:

- (i) E_4 ∩ ℝ^{Z′} = D_4 ∩ ℝ^{Z′}, of dimension dim D_4 − dim W_4.
- (ii) rank(N_4|_{Z′}) = |Z′| − dim D_4 + dim W_4.
- (iii) |Z′| + 2 dim W_4 ≤ s − 6 + ε, where ε = 1 if κ_4 ∈ b∘W_4 and ε = 0 otherwise. ε = 1 needs b_1 = 1/25 and a w ∈ D_4 with w_i = K(c_i) at every weighted stage i ≠ 1.

*Proof.*

(i) Let v ∈ E_4 be supported on Z′, with interpretation p of degree ≤ 4. For deg h ≤ 4, the product h(c)∘v has degree ≤ 8, so b·(h(c)∘v) = ∫hp. The left side is zero because v lives on zero-weight stages. So p ⊥ P_4, p = 0, and v ∈ D_4. Defects vanish at stage 1, so D_4 ∩ ℝ^{Z′} is the kernel of D_4 → W_4.

(ii) E_4 = Ann(N_4). The annihilator of N_4|_{Z′} inside ℝ^{Z′} is E_4 ∩ ℝ^{Z′}.

(iii) dim E_4 = dim D_4 + 5 (Theorem 8E, π_4 = 0), so dim N_4 = s − 5 − dim D_4. The kernel of N_4 → ℝ^{Z′} contains two things:

- b∘W_4, of dimension dim W_4, because b·(w∘v) = 0 for w ∈ D_4 and v ∈ E_4;
- κ_4, which lies in N_4 because ∫Kp = p(0) for deg p ≤ 4, and which vanishes on Z′.

So rank ≤ s − 5 − dim D_4 − dim W_4 − 1 + ε. Combine with (ii); dim D_4 cancels. If κ_4 = b∘w, stage 1 gives 25b_1 − 1 = 0, and the weighted stages give w = K(c). ∎

*Remarks.*
- Fang's Lemma 5 reads z + 2 dim W_4 ≤ s − 5. The gain of one comes from κ_4, that is, from defects vanishing at stage 1.
- The exceptional case is self-consistent: Σ b_iK(c_i)² − b_1K(0)² = 25 − 25 = 0. It is the familiar b_1 = 1/25 lock.
- With D(1), κ_4(s) = 5b_s ≠ 0. So ε = 0 whenever every w ∈ D_4 vanishes at stage s.

*Calibration at 13 stages (bound 7), from the brief's table.*
- Khashin's family: 1 + 2·3 = 7, equality.
- The project's family: 3 + 2 = 5. Part (ii) predicts rank 3 − 4 + 1 = 0, so every row of N_4 vanishes on stages 2, 3, 4. This agrees with "D(2) defect lives on 9 stages" (13 minus stages 2, 3, 4, 13).
- Moenius's family: 4 + 2 = 6.

*Consequences at 12 stages (bound 6 + ε) [PROOF].*
- **Row M = 0, z = 1, no D(1):** dim W_4 ≤ 2 unless ε = 1.
- **Rows M = 2** (W_4 spanned by the two pair indicators, session 15): |Z′| ≤ 2 + ε. So z = 3 needs b_1 = 0 or b_1 = 1/25. This is consistent with Fang's "Radau rule if b_1 ≠ 0".
- **L-K** (W_4 = ℝ1_S): |Z′| ≤ 4 + ε, so z = 5 needs b_1 ∈ {0, 1/25}.
- **L-L2** (W_4 = span(τ, τ²)|_S): 2 + 4 = 6, exactly on the bound.
- **L-W4:** |Z′| ≤ 6.

### 3.2 Theorem 49A: the frame for m = 1 [PROOF, given 31A, 42B, 8E]

Let the tableau have shape (α3) and D(1).

1. dim D_5 ≥ 5 (31A) and dim D_5 ≤ 5 (42B). Theorem 8E gives n_5 = 12 − (11 − π_5) = 1 + π_5 ≤ 2. 42B gives n_5 ≥ 2. So n_5 = 2 and N_5 = span(Δ_2, cΔ_2, Δ_2A).
2. These three rows vanish at stage 12: Δ_2 by c_12 = 1 and D(1), and Δ_2A because A is strictly lower triangular. So N_5 ⊂ 𝒩.
3. Δ_3 ∈ N_5 (Lemma 8). b∘D_3 kills E_5, so σ = b∘1_T and μ = b∘η lie in N_5.
4. Hence σ(12) = μ(12) = 0, so 12 ∉ T and η_12 = 0. Every w ∈ D_4 vanishes at stage 12, so b∘D_4 ⊂ 𝒩 and ε = 0 in Lemma 49.1. ∎

**Carrier fact [PROOF, given 31.1].** Stages 3, 4, f lie off T, on three distinct nodes u, 2u, c_f, with η ≠ 0. Here η_3 = a_32 = u²/(2a), η_4 = a_42 = −2u²/a, and η_f = P(c_f)/a.

### 3.3 Theorem 49B: M = 1, m = 1 [PROOF]

Here S ≠ ∅ and W_4 = span(1_S, η_J, cη_J).

**Step 1.** If dim W_4 ≤ 2, there is a relation x·1_S + (y + y′c)η = 0 on J with (x, y, y′) ≠ 0. Since 1_S ≠ 0, (y, y′) ≠ 0. Off S, the weighted stages with η ≠ 0 lie on the single node −y/y′, or do not exist. By the carrier fact, at most one of 3, 4, f is weighted, so |Z′| ≥ 2.

**Step 2.** Lemma 49.1 with ε = 0 gives:
- dim W_4 = 3 ⇒ Z′ = ∅;
- dim W_4 = 2 ⇒ |Z′| ≤ 2. With Step 1, Z′ is exactly two of {3, 4, f}, and no T-stage has zero weight;
- dim W_4 = 1 ⇒ η_J ∈ ℝ1_S, so all of 3, 4, f have zero weight, and |Z′| ≤ 4.

Conversely, Z′ = ∅ forces dim W_4 = 3 by Step 1.

**Step 3 (rows of Fang's table).**
- z = 1. If the zero weight were at a stage e ≥ 2, then |Z′| = 1, which is neither 0 nor ≥ 2. So Z = {1} and dim W_4 = 3: all of stages 2..12 are weighted, and this is the setting of leaf (P) with b_1 = 0.
- z = 2. |Z′| = 1 is impossible, so b_1 ≠ 0 and Z is two of {3, 4, f}.
- z ≥ 6 is impossible. ∎

**Remark [PROOF].** σ ∈ N_6, because b∘τ kills E_6. So σA ∈ N_5. If σA = βσ, the top stage of S gives β = 0. For |S| = 2, σA = 0 would mean two equal rows. So for |S| = 2, N_5 = span(σ, σA).

### 3.4 Theorem 49C: M = 0, m = 1 [PROOF]

Here T ⊂ Z, σ = 0, W_4 = span(η_J, cη_J), and 2 ∈ Z′.

**Step 1.**
- dim W_4 = 2 ⇒ |Z′| ≤ 2 (Lemma 49.1).
- dim W_4 ≤ 1 ⇒ weighted η-carriers lie on at most one node ⇒ at least two of 3, 4, f lie in Z′ ⇒ |Z′| ≥ 3. The lemma gives |Z′| ≤ 4.
- dim W_4 = 0 ⇒ 3, 4, f ∈ Z′, so 4 ≤ |Z′| ≤ 6.

For |Z′| = 3 this forces T = {2}. Stage 5 is then the twin, by 27A.

**Step 2 (|Z′| = 2, so dim W_4 = 2).** μ and cμ are independent, lie in 𝒩, and vanish on Z. By 49.1(ii), rank(𝒩|_{Z′}) = 2 − 3 + 2 = 1. So 𝒩 = span(μ, cμ, ν), and the rows of 𝒩 vanishing on Z′ are exactly span(μ, cμ). Every row of 𝒩 kills 1_T. So either Z′ = T = {2, t} with ν(2) = −ν(t) ≠ 0, or Z′ = {2, e} with e ∉ T, ν(2) = 0 and ν(e) ≠ 0.

**Step 3, case (b): N_5 vanishes on Z′.** Then N_5 = span(μ, cμ). So c²μ ∈ c·N_5 ⊂ N_4; it vanishes at stage 12 and on Z′, hence c²μ ∈ span(μ, cμ). So μ lives on the two real roots of a quadratic, with zero node sums because μ kills P_5(c). Three carrier nodes u, 2u, c_f then force one of 3, 4, f into Z′, and T = {2}.

**Step 4, case (a): some ρ ∈ N_5 is nonzero on Z′.** Then N_5 = span(μ, ρ).

- cρ ∈ 𝒩, and 𝒩|_{Z′} is spanned by ρ|_{Z′}. So (c − γ)ρ = 0 on Z′, where γ is the node of the Z′-carriers: γ = a or γ = c_e.
- (c − γ)ρ ∈ 𝒩 vanishes on Z′, so (c − γ)ρ = (α_0 + α_1c)μ.
- Write Δ_2 = αμ + βρ. Then cΔ_2 = (α + βα_1)cμ + β(γρ + α_0μ) ∈ N_5. The rows of N_5 vanishing on Z′ are ℝμ, and cμ ∉ ℝμ. So α = −βα_1 and β ≠ 0.
- Hence (c − γ)Δ_2 = β(α_0 + α_1γ)μ = κμ, and Δ_2 ≠ 0 on Z′.

If κ ≠ 0: Δ_2 = κμ/(c − γ) off node γ, so Δ_2 meets at least three node values, 𝒩 = span(Δ_2, cΔ_2, c²Δ_2), and η = 0 at every weighted stage of node γ. If κ = 0: Δ_2 sits on node γ, and by 42B, N_5 = span(Δ_2, Δ_2A). ∎

**What (a) means.** For κ ≠ 0 this is branch (S) of L-α (session 5: μ = ℓ(c)Δ_2), with ℓ = (t − γ)/κ and one more Δ_2-carrier of zero weight at the root of ℓ. By Lemma 28.1 the twin functional Λ is b∘U(c) + v(c)Δ_2, when stage 5 is the twin. At the zero-weight carrier this gives v(γ) = 0, which agrees with Theorem 6A's form v ∝ (t − 1)p_μ. So there is no contradiction at this level, and sessions 36–38's support lock is the next tool. I have not run it. **[CONJECTURE]** It closes case (a) with κ ≠ 0 as it closed (S).

**|Z′| = 3 [SKETCH].** T = {2}, so rows 3–7 are those of (α). Under the hypotheses of Corollary 7B, stages 3, 4, 6, 7 carry η on four distinct nodes. Three of them would need zero weight, giving |Z′| ≥ 4. So |Z′| = 3 forces c_6 = 2u or c_7 ∈ {c_6, 2u}. This needs the exact hypotheses of 7B and 41B, which I quote from verdict lines only.

### 3.5 The two "b_1 = 0" sub-leaves

Row M = 0, z = 1 and row M = 1, z = 0 have b_1 ≠ 0 by definition. So Z = {1, 2} (M = 0) and Z = {1} (M = 1) are sub-leaves of L-α3Z. Their structure is that of L-α and of leaf (P): the same T, the same rows, dim W_4 = 2 and 3 respectively.

**[CONJECTURE]** The closures 34A–42A and 40A go through. In the locks the node 0 only loses its weight, and b_1 ≠ 1/25 holds trivially. But 28.2, 32A and 33B state pair rules "for weighted stages", and I cannot see their proofs. Session 50 or the synthesis should record this as open.

## 4. Computations to run

**Script BA.**

*Purpose.*
- A, exact: the facts on K used in Lemma 49.1.
- B, harness: Lemma 49.1 (ii), (iii) and κ_4 ∈ N_4 on every stored tableau, in double precision.

*Usage.* Pass tableau files (.npz with arrays A, b, c, or .json with keys A, b, c) or a directory as arguments. The loader is the only part that may need adapting to the project's file format.

*Confirming outcome.* ALL PASS. On the project's 13-stage tableaux I predict: Z′ = stages 2, 3, 4; dim D_4 = 4; dim W_4 = 1; rank(N_4|_{Z′}) = 0; and 5 ≤ 7. For the 14-stage tableaux I make no numerical prediction beyond the identity and the bound s − 6 = 8.

*Refuting outcome.* A FAIL in B2 or B3 on a tableau that passes the quadrature check refutes Lemma 49.1, and with it Theorems 49B and 49C. The exception (b_1 = 1/25) is reported separately.

*Not checked.* Theorems 49A–C, since no stored tableau has m = 1 at 12 stages.

*Expected time.* Under one minute.

```python
import sys, os, glob, json
import numpy as np, sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# ---------- A: exact facts on K = 630 D
t = sp.symbols('t'); R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
check('A1 int K t^k = delta_k0 for k <= 4',
      all(sp.integrate(sp.expand(K*t**k), (t, 0, 1)) == (1 if k == 0 else 0)
          for k in range(5)))
check('A2 K(0) = 25, K(1) = 5, int K^2 = 25',
      K.subs(t, 0) == 25 and K.subs(t, 1) == 5
      and sp.integrate(sp.expand(K*K), (t, 0, 1)) == 25)

# ---------- B: harness for Lemma 49.1
def num(x):
    return float(sp.Rational(str(x)))
def load(path):
    if path.endswith('.npz'):
        z = np.load(path)
        return np.array(z['A'], float), np.array(z['b'], float).ravel()
    if path.endswith('.json'):
        d = json.load(open(path))
        A = np.array([[num(e) for e in row] for row in d['A']])
        return A, np.array([num(e) for e in d['b']])
    return None
def rank(M, tol=1e-8):
    M = np.atleast_2d(np.array(M, float))
    if M.size == 0:
        return 0
    sv = np.linalg.svd(M, compute_uv=False)
    return int(np.sum(sv > tol*max(1.0, sv[0])))
def integ(p):
    return np.concatenate(([0.0], p/np.arange(1, len(p) + 1)))
def analyse(name, A, b):
    s = len(b); c = A.sum(axis=1)
    quad = max(abs(b @ c**k - 1.0/(k + 1)) for k in range(9))
    L = [[(np.ones(s), np.array([1.0]))]]
    for d in range(1, 5):
        cur = [(A @ v, integ(p)) for v, p in L[d - 1]]
        for i in range(1, d//2 + 1):
            for v, p in L[i]:
                for w, q in L[d - i]:
                    cur.append((v*w, np.convolve(p, q)))
        L.append(cur)
    allv = [x for lev in L for x in lev]
    E = np.array([v for v, p in allv])
    Dm = np.array([v - np.polynomial.polynomial.polyval(c, p) for v, p in allv])
    dE, dD = rank(E), rank(Dm)
    u_, sv, vt = np.linalg.svd(E, full_matrices=True)
    N4 = vt[dE:]
    Zp = [i for i in range(1, s) if abs(b[i]) < 1e-12]
    J = [i for i in range(s) if abs(b[i]) >= 1e-12]
    dW = rank(Dm[:, J])
    rN = rank(N4[:, Zp]) if Zp and len(N4) else 0
    Kc = 630*(c**4 - 20/9*c**3 + 5/3*c**2 - 10/21*c + 5/126)
    k4 = b*Kc; k4[0] -= 1.0
    print('%s: s=%d quad-residual=%.1e dimE4=%d dimD4=%d dimW4=%d Zprime=%s rank(N4|Z\')=%d'
          % (name, s, quad, dE, dD, dW, [i + 1 for i in Zp], rN), flush=True)
    if quad > 1e-8:
        print('   WARNING: weights do not satisfy the quadrature conditions; skipped',
              flush=True)
        return
    check('B1 %s: dim E4 = dim D4 + 5 and kappa_4 kills E4' % name,
          dE == dD + 5 and np.max(np.abs(E @ k4)) < 1e-8*max(1.0, np.max(np.abs(E))))
    check('B2 %s: rank(N4|Z\') = |Z\'| - dim D4 + dim W4' % name,
          rN == len(Zp) - dD + dW)
    bound = len(Zp) + 2*dW <= s - 6
    if not bound and abs(b[0] - 1/25) < 1e-10:
        print('   exception b_1 = 1/25: bound s - 5 applies', flush=True)
        bound = len(Zp) + 2*dW <= s - 5
    check('B3 %s: |Z\'| + 2 dim W4 = %d <= s - 6 = %d'
          % (name, len(Zp) + 2*dW, s - 6), bound)
paths = []
for a_ in sys.argv[1:]:
    if os.path.isdir(a_):
        paths += sorted(glob.glob(os.path.join(a_, '*.npz')))
        paths += sorted(glob.glob(os.path.join(a_, '*.json')))
    else:
        paths.append(a_)
count = 0
for p_ in paths:
    try:
        T = load(p_)
    except Exception as ex:
        print('could not read', p_, ':', ex, flush=True); T = None
    if T is not None:
        analyse(os.path.basename(p_), T[0], T[1]); count += 1
if count == 0:
    print('NO TABLEAU GIVEN: part B skipped (pass files or a directory as arguments)',
          flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output: one line per tableau with the dimensions, and the final line. Scripts AN (session 38), AX (46), AY (47) and AZ (48) are still pending. AY is needed for Theorem 47A and AZ for Theorem 48B; none of the four is needed for this session's results.


---

<!-- session 50, 2026-12-10 18:29, 13 min -->

## 1. STATE

**Headline.** Nothing was run. **Sub-leaf (W5-c) of L-W4 is empty** (Theorem 50A, hand proof; Script BB re-checks the algebra). With 45A, 45B, 47A (Script AY pending) and 48A, this makes **L-W4 with z = 5 and b_1 ≠ 0 empty**.

- I could not see session 48's reply, so its frame for (W5-c) is re-proved here from scratch (Proposition 50.1).
- The kill is a new lemma with hypotheses on stages 8–12 only (Lemma 50.2, "pair lock"). If Δ_2 = α(e_11 − e_j′) and k = a_11 − a_j′ lives on one node class, then j′ ∈ {8, 9, 10} and b_j′ + b_11 = 0.
- In (W5-c) a pair of zero total weight leaves a five-node rule containing 0 and 1, which cannot be exact to degree 8.

**Setting.** 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, dim D_4 = 3. 𝒩 = rows of N_4 = Ann(E_4) vanishing at stage 12 (dim 3, Theorem 13A). T = supp τ, and m = number of node values on T.

(W5-c) is: M = 0, b_1 ≠ 0, z = 5, m = 2, T = Z = {2, 3, 4, 5, t} with t ≥ 6. T has a triple at node g (containing t) with three distinct τ-values and a pair at node h with two distinct τ-values.

**Established this session.**

- **Session 49 [CHECKED]:** Lemma 49.1 (i)–(iii) and Theorem 49A re-derived, no error. The frame below agrees with 49.1(ii).
- **Fact I [PROOF; quoted by session 44, re-proved]:** for w ≠ 1 and y ∉ {1, w}, the functionals δ_w, I_w, I_y are independent on Φ = (t − 1)P_2.
- **Lemma Q [PROOF]:** a rule exact to degree 8 has at least five nodes of nonzero aggregated weight, and if exactly five, they do not include both 0 and 1.
- **Proposition 50.1 (frame of (W5-c)) [PROOF, given 13A, 22A, 42B, and session 21's "two τ-values per node", quoted].**
  - There are exactly six weighted node values. Node 1 occurs only at stage 12. One weighted pair {j′, 11} shares a node λ.
  - Δ_2 = αε with ε = e_11 − e_j′ ∈ N_6.
  - k = a_11 − a_j′ ∈ N_5 lives on the node class K_g and is nonzero on the whole triple.
  - N_5 ∩ 𝒩 = span(ε, k), and t ≤ 10.
- **Lemma 50.2 (pair lock) [PROOF].** Statement in 3.3.
- **Theorem 50A [PROOF].** (W5-c) is empty.

**L-W4 now** (M = 0, m ≥ 2, W_4 = 0, z ≥ 4; rebuilt from the verdict lines of sessions 43–48, whose replies I cannot see).

| Sub-leaf | Status |
|---|---|
| z = 4 | empty: proof (44A, 44B) |
| z = 5, b_1 ≠ 0, \|T\| = 4 | empty: proof (45A) |
| z = 5, b_1 ≠ 0, Θ_1 a pair difference | empty: proof (45B) |
| z = 5, b_1 ≠ 0, (W5-a) five distinct T-nodes | empty: proof down to one closed test (47A); Script AY decides |
| z = 5, b_1 ≠ 0, (W5-b) three T-node values | empty: proof (48A) |
| z = 5, b_1 ≠ 0, (W5-c) | **empty: proof (50A)** |
| z = 6, b_1 ≠ 0, T = Z, m ≥ 3, at most five τ-nodes | empty: proof (48B) |
| z = 6, b_1 ≠ 0, T = Z, six distinct τ-nodes | five closed equations in four nodes; Script AZ decides |
| z = 6, b_1 ≠ 0, a zero-weight stage off T, or m = 2 | open |
| b_1 = 0 (\|Z′\| ≤ 6, so z ≤ 7) | open |

**All leaves, for the synthesis** (with D(1)).

- Rows M = 2: empty (given Fang's Theorem 2).
- Corollary 2's case: empty.
- M = 0, z = 1, distinct weighted nodes: empty (Theorem D).
- L-P1, hence row M = 1, z = 0: empty (40A, given 27A–32A and Scripts AD–AF).
- L-α: empty except (X1-67), spread Δ_2 with stages 6 and 7 sharing a node; Script AN decides.
- L-W4: the table above.
- L-α3Z: eight framed sub-leaves (49B, 49C); none closed.
- L-L2: open.
- L-K: z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}.
- L-M1m3: open.
- L-F (no D(1)): 30F, 31D, 49.1.

No leaf has produced a 12-stage method.

**Resting on.** Hand proofs only for sessions 34–50; none of their scripts has been run. The deciding scripts are AN, AY and AZ. Fang's Theorems 1, 2, 4 are unchecked.

**Where 12 stages is used in 50A.** Twice:
- dim 𝒩 = 3 against a 2-dimensional Ann_T(D_4), which forces a coincidence among the six weighted stages below stage 12;
- six weighted node values, which leaves no room for a pair of total weight zero.

At 13 stages a zero-weight pair is harmless. The first step of Lemma 50.2 is the identity a_{s−1,j′}·b_{s−1}(λ − 1) = −(b_j′ + b_{s−1})(1 − λ)²/2 at the top pair. It could be tested on the third set and the c6 = c12 set, which are not stored as tableau files.

**Agenda.**
- D2: L-α is (X1-67) alone (Script AN).
- E: in progress as listed above.
- F: unchanged.
- G: sessions 51–52.

**Where session 51 should start.** Write G in full: the master table by row, the leaf list above with the L-W4 table, session 49's L-α3Z table, the dependency ledger, the script order (AN, AY, AZ first, then AV, AX, BA, BB and the rest of sessions 34–50), and the overall picture.

If room is left for mathematics, the lead is **[CONJECTURE]** that Lemma 50.2 also closes z = 6 with m = 2. Its hypotheses concern stages 8–12 only, and with two zero-weight stages above stage 5 the case "stage 9 or 10 has zero weight" is already excluded by the lemma's proof. What is missing is the frame (which rows span 𝒩).

```json
{"session": 50, "item": "E",
 "verdict": "Leaf L-W4, sub-leaf (W5-c) (z = 5, b_1 != 0, m = 2, three tau-values on the triple) is empty (hand proof; Script BB checks the algebra); with 45A, 45B, 47A (Script AY pending), 48A, L-W4 with z = 5 and b_1 != 0 is empty. Frame re-proved from scratch: six weighted node values, one weighted pair {j',11} at a node lambda, Delta_2 = alpha(e_11 - e_j') in N_6, k = a_11 - a_j' in N_5 living on the node class of the tau-triple, N_5 cap N_4^0 = span(eps, k). New pair-lock lemma (hypotheses on stages 8-12 only, any zero-weight pattern): from the column identities for (t-1)P_2 with N_4^0 = span(eps, k, kA) and the independence of delta_w, I_w, I_y, every top configuration of stages 8-10 is contradictory except j' in {8,9,10} with b_j' + b_11 = 0; a pair of zero total weight leaves a five-node rule containing 0 and 1, impossible at degree 8. Session 49 re-derived, no error. Left in L-W4: z = 6 (Script AZ for six distinct tau-nodes; a zero-weight stage off supp tau or m = 2 open) and b_1 = 0. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Script AN pending)", "E": "in progress: L-P1 empty (40A); L-W4 empty for z = 4 and for z = 5 with b_1 != 0 (50A; Script AY pending for W5-a), z = 6 and b_1 = 0 open (Script AZ pending); L-alpha3Z eight framed sub-leaves (49B, 49C), none closed; L-K, L-L2, L-M1m3 open", "F": "in progress: 30F, 31D, 49.1", "G": "written (sessions 32, 33); rewrite in sessions 51-52"},
 "next": "G: full synthesis in session 51, final in 52",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 49.1 [CHECKED].**

- (i) Let v ∈ E_4 be supported on Z′ with interpretation p. For deg h ≤ 4, b·(h(c)∘v) = ∫hp, and the left side is 0. So p ⊥ P_4, p = 0, and v ∈ D_4. A defect vanishing on J is supported on Z′, so the dimension is dim D_4 − dim W_4.
- (ii) The annihilator of N_4|_{Z′} inside ℝ^{Z′} is E_4 ∩ ℝ^{Z′}.
- (iii) dim N_4 = s − 5 − dim D_4. The kernel of N_4 → ℝ^{Z′} contains b∘W_4 and κ_4. Here κ_4 kills E_4 because ∫Kp = p(0) for deg p ≤ 4 and every v ∈ E_4 has v_1 = p(0). Combining with (ii) gives |Z′| + 2 dim W_4 ≤ s − 6 + ε.

**Theorem 49A [CHECKED].** n_5 = 2 from 31A, 42B and 8E. The three rows Δ_2, cΔ_2, Δ_2A vanish at stage 12. σ(12) = μ(12) = 0 gives 12 ∉ T and η_12 = 0.

**Theorems 49B, 49C [CHECKED, logic only].** Steps 1–3 of 49B and Steps 1–4 of 49C follow from 49.1, 49A and the carrier fact. I did not re-derive the carrier fact (31.1).

**Cross-check with this session.** In (W5-c), 49.1(ii) gives rank(N_4|_{Z′}) = 5 − 3 + 0 = 2. That is the surjection 𝒩 → Ann_T(D_4) of Proposition 50.1, obtained there independently.

No error found.

## 3. Work

### 3.1 Tools

**(CI) Column identity [PROOF].** With D(1), for every cubic φ = Σ q_r t^{r−1} and every stage i:

  Δ_φ(i) := Σ_{r≥2} q_r Δ_r(i) = Σ_{l>i} b_l φ(c_l) a_li − b_i I_{c_i}(φ), where I_x(φ) = ∫_x^1 φ.

This is the definition of Δ_r summed over r, with Δ_1 = 0. Δ_φ ∈ 𝒩, since Δ_2, Δ_3, Δ_4 kill E_4 and vanish at stage 12. For φ ∈ Φ = (t − 1)P_2 only weighted stages l with c_l ≠ 1 contribute.

**Fact I [PROOF].** Let w ≠ 1 and y ∉ {1, w}.
- The cubics killed by δ_1, δ_w, I_w are the multiples of κ = (t − 1)(t − w)(t − m) with m = (1 + w)/2. Indeed, with L = 1 − w, ∫_w^1 (t − 1)(t − w)(t − e) = −L⁴/12 + (e − w)L³/6.
- κ is odd about m, with antiderivative (t − m)⁴/4 − L²(t − m)²/8. So I_y(κ) = −((y − m)² − L²/4)²/4 = −(1 − y)²(y − w)²/4 ≠ 0.

So δ_w, I_w, I_y form a basis of Φ*. ∎

**Lemma Q [PROOF].** Let B_x be the aggregated weights and X = {x : B_x ≠ 0}.
- If |X| ≤ 4, take p = Π_X (t − x)², of degree ≤ 8. The rule gives 0 and the integral is positive.
- If |X| = 5 with 0, 1 ∈ X, take p = t(1 − t)Π(t − x)² over the other three. ∎

### 3.2 Proposition 50.1: the frame of (W5-c) [PROOF, given 13A, 22A, 42B; "σ_1 ≠ σ_2" quoted from session 21]

Notation.
- Triple t_1 < t_2 < t at node g, with τ-values τ_1, τ_2, τ_3 distinct and nonzero.
- Pair at node h ≠ g, with τ-values σ_1 ≠ σ_2.
- D_4 = span(τ1_g, τ1_h, τ²) ⊂ ℝ^T (22A).
- J″ = {6, …, 11} ∖ {t}; the weighted stages are J = {1} ∪ J″ ∪ {12}.
- θ on the triple: θ_i = 1/(τ_i Π_{l≠i}(τ_i − τ_l)). Divided differences give Σθ_iτ_i = Σθ_iτ_i² = 0, Σθ_iτ_i³ = 1 and Σθ_i = 1/(τ_1τ_2τ_3).

**Step 1 (nodes).**
- W_4 = 0, so E_4|_J = P_4(c)|_J.
- By Lemma Q, J has at least six node values. Otherwise all five carry weight and they include 0 and 1.
- Restriction 𝒩 → ℝ^T lands in Ann_T(D_4), of dimension 5 − 3 = 2. So its kernel R is nonzero.
- R is the space of rows on the six stages J ∖ {12} killing quartics. Those stages have at least five node values, so dim R = 1 and they have exactly five.

Hence there are six weighted node values, node 1 occurs only at stage 12, there is one coincidence {j′, j} in J ∖ {12}, and R = ℝε with ε = e_j − e_j′.

**Step 2 (Θ_1).** Let ρ ∈ N_5 ∩ 𝒩. Then cρ ∈ 𝒩, so λ = ρ|_T satisfies λ, cλ ∈ Ann_T(D_4).
- This gives Σ_g λτ = Σ_h λτ = 0 and, since g ≠ h, Σ_g λτ² = Σ_h λτ² = 0.
- On the pair, σ_1σ_2(σ_2 − σ_1) ≠ 0 forces λ = 0. On the triple, λ ∈ ℝθ.

So N_5 ∩ 𝒩 embeds in R ⊕ ℝθ. By 42B, span(Δ_2, cΔ_2, Δ_2A) ⊂ N_5 ∩ 𝒩 has dimension ≥ 2. Hence N_5 ∩ 𝒩 = span(ε, ψ) with ψ|_T = θ, and ε ∈ N_5.

**Step 3 (Δ_2).** Write Δ_2 = xε + yψ. The vector τ³ ∈ E_6 vanishes on J, and Δ_2 kills E_6. So 0 = yΣθ_iτ_i³ = y. Hence Δ_2 = αε with α ≠ 0, and ε ∈ N_6.

**Step 4 (top).** At the highest stage j_top of J″, (CI) with φ = t − 1 gives Δ_2(j_top) = b(1 − c)²/2 ≠ 0. So j = j_top.

**Step 5 (k).** k := εA = a_j − a_j′ ∈ N_5 ∩ 𝒩, and k ∉ ℝε by 42B.
- So k = ξε + yψ with y ≠ 0, and k(t) = yθ_3 ≠ 0. Hence t < j, so j = 11 and t ≤ 10.
- (c − g)k ∈ 𝒩 vanishes on T, so (c − g)k = ζε. Stage 11 gives ζ = 0. So k lives on K_g.

Therefore N_5 ∩ 𝒩 = span(ε, k) ∋ Δ_3, and k = 0 at weighted stages outside K_g. ∎

### 3.3 Lemma 50.2 (pair lock) [PROOF]

**Hypotheses.**
- (H1) 12 stages, order 9, D(1), dim 𝒩 = 3. Stage 11 is weighted with node λ ≠ 1.
- (H2) Δ_2 = αε with α ≠ 0 and ε = e_11 − e_j′, where j′ < 11 is weighted with c_j′ = λ. Also ε ∈ N_6 and N_5 ∩ 𝒩 = span(ε, k), with k = a_11 − a_j′.
- (H3) k is supported on one node class K_g.
- (H4) Each i ∈ {8, 9, 10} is either weighted with c_i ≠ 1, or has b_i = 0 and k(i) ≠ 0. The weighted stages among 8, …, 11 have pairwise distinct nodes, except c_j′ = c_11.

**Conclusion.** j′ ∈ {8, 9, 10} and B_λ := b_j′ + b_11 = 0.

**Two identities free of the third generator.** Put β_l = b_l(c_l − 1) and μ = (1 + 2λ)/3. For every stage i:

- (D2) Σ_{l>i} β_l a_li + b_i(1 − c_i)²/2 = αε(i), with α = b_11(1 − λ)²/2 from column 11.
- (D*) Σ_{l>i} β_l(c_l − μ)a_li − b_i(1 − c_i)²(λ − c_i)/3 = β_3 k(i).

(D*) is (CI) for φ* = (t − 1)(t − μ). Here Δ_{φ*} ∈ span(ε, k), I_x(φ*) = (1 − x)²(λ − x)/3, and column 11 with I_λ(φ*) = 0 and k(11) = 0 removes the ε-part.

**Stage 10.**
- If b_10 = 0: k(10) = a_{11,10} ≠ 0, but (D2) reads β_11 a_{11,10} = 0. Contradiction.
- If 10 is weighted, 10 ≠ j′ and k(10) = 0: a_{11,10} = 0 and (D2) reads b_10(1 − c_10)² = 0. Contradiction.
- If 10 = j′ and k(10) = a_{11,10} = 0: (D2) gives B_λ(1 − λ)²/2 = 0. This is the conclusion.
- Two cases remain: **(III)** 10 = j′ with k(10) ≠ 0, so g = λ; **(IV)** 10 ≠ j′ is weighted with k(10) ≠ 0, so g = c_10 ≠ λ.

In both, the cubic argument below uses (CI) on Φ with Δ_φ = α_φε + β_φk + γ_φ·kA. Column 11 gives α_φ = −b_11 I_λ(φ). Note kA ∈ 𝒩, kA(11) = kA(10) = 0 and kA(9) = k(10)a_{10,9}.

**Case (III).** (D*) at 10 gives β_3 = β_11(λ − μ) = b_11(1 − λ)²/3 ≠ 0.

- *Stage 9 with zero weight.* (D2) and (D*) at 9 give β_3k(9) = (λ − μ)·0, so k(9) = 0. Contradiction.
- *Stage 9 weighted.* Then c_9 ≠ λ, so k(9) = 0 and a_{11,9} = a_{10,9} =: x. (D2) gives B_λ(λ − 1)x = −b_9(1 − c_9)²/2, so x ≠ 0 and B_λ ≠ 0.
  - kA(9) = k(10)x ≠ 0 while ε(9) = k(9) = 0. So 𝒩 = span(ε, k, kA).
  - Columns 10 and 9 give β_φ = b_11φ(λ) − (B_λ/a_{11,10})I_λ(φ) and γ_φ = [B_λφ(λ) − (b_9/x)I_{c_9}(φ)]/a_{11,10}.
  - In column 8 the δ_λ-terms cancel, leaving on Φ:

    b_9a_98·δ_{c_9} − b_8·I_{c_8} + (B_λk(8)/a_{11,10})·I_λ + (b_9a_{10,8}/x)·I_{c_9} = 0.

  - If stage 8 is weighted, k(8) = 0 and Fact I (w = c_9, y = c_8) gives b_8 = 0. Contradiction.
  - If b_8 = 0, Fact I (w = c_9, y = λ) gives B_λk(8) = 0. Contradiction.

So case (III) is empty.

**Case (IV).** (D2) and (D*) at 10 give β_3 = β_11(3λ − 1 − 2g)/3.

- *Stage 9 with zero weight.* (D2) gives β_10a_{10,9} = −β_11k(9). Then (D*) gives β_3 = β_11(λ − g). Comparing, g = 1. Contradiction.
- *Stage 9 weighted, 9 ≠ j′.* Then k(9) = a_{11,9} = 0, and (D2) gives a_{10,9} ≠ 0. So 𝒩 = span(ε, k, kA), with β_φ = b_11φ(λ) − (b_10/k(10))I_g(φ) and γ_φ = [b_10φ(g) − (b_9/a_{10,9})I_{c_9}(φ)]/k(10). Column 8 leaves:

    b_11(a_{11,8} − k(8))·δ_λ + b_9a_98·δ_{c_9} − b_8·I_{c_8} + b_11ε(8)·I_λ + (b_10k(8)/k(10))·I_g + (b_9a_{10,8}/a_{10,9})·I_{c_9} = 0.

  - Stage 8 weighted, 8 ≠ j′: k(8) = a_{11,8} = 0 and ε(8) = 0, so b_8 = 0. Contradiction.
  - b_8 = 0: k(8) = a_{11,8}, so b_10k(8) = 0. Contradiction.
  - 8 = j′: k(8) = a_{11,8} = 0 and ε(8) = −1, so the I_λ-coefficient −(b_8 + b_11) vanishes. This is the conclusion.
- *9 = j′.* Then a_{11,9} = k(9) = 0, and (D2) gives β_10a_{10,9} = −B_λ(1 − λ)²/2. If B_λ = 0 we have the conclusion. Otherwise a_{10,9} ≠ 0, 𝒩 = span(ε, k, kA), β_φ is as above, γ_φ = [b_10φ(g) − (B_λ/a_{10,9})I_λ(φ)]/k(10), and column 8 leaves:

    B_λa_98·δ_λ − b_8·I_{c_8} + (b_10k(8)/k(10))·I_g + (B_λa_{10,8}/a_{10,9})·I_λ = 0.

  - Stage 8 weighted: k(8) = 0, so b_8 = 0. Contradiction.
  - b_8 = 0: Fact I (w = λ, y = g) gives b_10k(8) = 0. Contradiction.

Every use of Fact I has the form (δ_w, I_w, I_y) with y ≠ w. That holds by (H4), and by g ≠ λ in case (IV). ∎

### 3.4 Theorem 50A: (W5-c) is empty [PROOF, given 50.1, 50.2, Lemma Q]

Proposition 50.1 supplies (H1)–(H3). For (H4): each of the stages 8, 9, 10 lies in J″ or equals t. Stages of J″ are weighted with nodes ≠ 1, pairwise distinct apart from the pair. Stage t has zero weight and k(t) ≠ 0.

Lemma 50.2 then gives j′ ≥ 8 and B_λ = 0. Since j′ ≠ 1, stage 1 is the only weighted stage at node 0, so λ is an interior node. The nodes of nonzero aggregated weight are then at most 0, 1 and three interior ones, which contradicts Lemma Q. ∎

**Corollary 50B [PROOF, given 45A, 45B, 47A, 48A as stated in their verdict lines; 47A's last step needs Script AY].** L-W4 with z = 5 and b_1 ≠ 0 is empty. The cases are exhaustive:
- |T| = 4;
- |T| = 5 with m ≥ 3 on five, four or three node values;
- |T| = 5 with m = 2, where stages 2–5 sit two per node, so T is a triple plus a pair, and the triple has two or three τ-values.

**Remarks.**
1. Lemma 50.2 needs no hypothesis on the zero-weight pattern below stage 8, nor b_1 ≠ 0. Only the final step of 50A uses b_1 ≠ 0, through Lemma Q.
2. Dependence on unseen text: σ_1 ≠ σ_2 on the pair is session 21's statement "two different τ-values per node". If it failed, Θ_1 would be 2-dimensional and Step 2 would need redoing.
3. The second-node relations, c_9 = (3λ − 1)/2 in case (III) and c_9 = (3g − 1)/2 in case (IV), follow from (D2) and (D*) but are not needed.

## 4. Computations to run

**Script BB.**

*Purpose.* Exact symbolic check of the algebra of this session:
- A: Fact I, I_x(φ*), and the θ-sums.
- B: the constants β_3 of cases (III) and (IV).
- C: the three column-8 residual identities and the column-9 and column-10 normalisations, with a generic φ = (t − 1)(p_0 + p_1t + p_2t²).

*Confirming outcome.* ALL PASS. The printed determinant must be a nonzero constant times powers of (w − 1), (y − 1), (w − y).

*Refuting outcome.* A FAIL in A1/A2 refutes Fact I. A FAIL in C3, C6 or C8 refutes the corresponding case of Lemma 50.2, and with it Theorem 50A.

*Not checked.* The logical structure: the frame 50.1, the case split, and the uses of (H3) and (H4).

*Expected time.* Under 20 seconds.

```python
import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
def zero(e):
    return sp.cancel(sp.together(e)) == 0

t, p0, p1, p2 = sp.symbols('t p0 p1 p2')
phi = (t - 1)*(p0 + p1*t + p2*t**2)          # generic element of Phi
def ev(x):
    return phi.subs(t, x)
def I(x):
    return sp.integrate(sp.expand(phi), (t, x, 1))

# ---------- A: tools
w, y, lam, g, x = sp.symbols('w y lam g x')
kc = (t - 1)*(t - w)*(t - (1 + w)/2)
check('A1 kernel cubic: I_w = 0 and I_y = -(1-y)^2 (y-w)^2/4',
      zero(sp.integrate(sp.expand(kc), (t, w, 1)))
      and zero(sp.integrate(sp.expand(kc), (t, y, 1)) + (1 - y)**2*(y - w)**2/4))
basis = [(t - 1)*t**i for i in range(3)]
M = sp.Matrix([[f.subs(t, w) for f in basis],
               [sp.integrate(sp.expand(f), (t, w, 1)) for f in basis],
               [sp.integrate(sp.expand(f), (t, y, 1)) for f in basis]])
d = sp.factor(M.det())
print('det(delta_w, I_w, I_y on Phi) =', d, flush=True)
allowed = [w - 1, y - 1, w - y]
fl = sp.factor_list(d)[1]
check('A2 det nonzero with factors only (w-1), (y-1), (w-y)',
      d != 0 and all(any(sp.expand(f - a) == 0 or sp.expand(f + a) == 0
                         for a in allowed) for f, e in fl))
mu = (1 + 2*lam)/3
check('A3 I_x((t-1)(t-mu)) = (1-x)^2 (lam-x)/3',
      zero(sp.integrate(sp.expand((t - 1)*(t - mu)), (t, x, 1))
           - (1 - x)**2*(lam - x)/3))
T1, T2, T3 = sp.symbols('T1 T2 T3')
Ts = [T1, T2, T3]
th = [1/(Ts[i]*sp.prod([Ts[i] - Ts[l] for l in range(3) if l != i]))
      for i in range(3)]
sm = [sp.cancel(sp.together(sum(th[i]*Ts[i]**n for i in range(3))))
      for n in range(4)]
check('A4 theta sums: 1/(T1 T2 T3), 0, 0, 1',
      zero(sm[0] - 1/(T1*T2*T3)) and sm[1] == 0 and sm[2] == 0 and sm[3] == 1)

# ---------- B: constants from (D2), (D*)
b8, b9, b10, b11, k10 = sp.symbols('b8 b9 b10 b11 k10')
be11 = b11*(lam - 1)
b10s = sp.solve(be11*k10 + b10*(1 - g)**2/2, b10)[0]          # (D2) at 10, case IV
beta3 = sp.cancel((be11*(lam - mu)*k10 - b10s*(1 - g)**2*(lam - g)/3)/k10)
check('B1 case IV: beta_3 = beta_11 (3 lam - 1 - 2 g)/3',
      zero(beta3 - be11*(3*lam - 1 - 2*g)/3))
check('B2 case IV, stage 9 zero weight: beta_3 - beta_11 (lam - g) = beta_11 (g-1)/3',
      zero(beta3 - be11*(lam - g) - be11*(g - 1)/3))
check('B3 case III: beta_11 (lam - mu) = b11 (1-lam)^2/3',
      zero(be11*(lam - mu) - b11*(1 - lam)**2/3))

# ---------- C: cubic identities
c8, c9, a1110, xx, a118, a108, a98, a109, k8, eps8 = sp.symbols(
    'c8 c9 a1110 xx a118 a108 a98 a109 k8 eps8')
# case III (10 = j', g = lam); xx = a_{10,9} = a_{11,9}
Bl = b10 + b11
alpha = -b11*I(lam)
beta = b11*ev(lam) - Bl/a1110*I(lam)
gamma = (Bl*ev(lam) - b9/xx*I(c9))/a1110
check('C1 case III column 10',
      zero(b11*ev(lam)*a1110 - b10*I(lam) - (-alpha + beta*a1110)))
check('C2 case III column 9',
      zero(Bl*ev(lam)*xx - b9*I(c9) - gamma*a1110*xx))
lhs = b11*ev(lam)*a118 + b10*ev(lam)*a108 + b9*ev(c9)*a98 - b8*I(c8)
rhs = beta*(a118 - a108) + gamma*a1110*a108
claim = (b9*a98*ev(c9) - b8*I(c8) + Bl*(a118 - a108)/a1110*I(lam)
         + b9*a108/xx*I(c9))
check('C3 case III column 8 residual', zero(lhs - rhs - claim))
# case IV (10 = i_g, g = c_10), stage 9 weighted and not j'
beta = b11*ev(lam) - b10/k10*I(g)
gamma = (b10*ev(g) - b9/a109*I(c9))/k10
check('C4 case IV column 10', zero(b11*ev(lam)*k10 - b10*I(g) - beta*k10))
check('C5 case IV, 9 other: column 9',
      zero(b10*ev(g)*a109 - b9*I(c9) - gamma*k10*a109))
lhs = b11*ev(lam)*a118 + b10*ev(g)*a108 + b9*ev(c9)*a98 - b8*I(c8)
rhs = -b11*I(lam)*eps8 + beta*k8 + gamma*k10*a108
claim = (b11*ev(lam)*(a118 - k8) + b9*a98*ev(c9) - b8*I(c8)
         + b11*eps8*I(lam) + b10*k8/k10*I(g) + b9*a108/a109*I(c9))
check('C6 case IV, 9 other: column 8 residual', zero(lhs - rhs - claim))
# case IV, 9 = j' (c_9 = lam, a_{11,9} = 0)
Bq = b9 + b11
gamma = (b10*ev(g) - Bq/a109*I(lam))/k10
check('C7 case IV, 9 = j\': column 9',
      zero(b10*ev(g)*a109 - b9*I(lam) - (b11*I(lam) + gamma*k10*a109)))
lhs = b11*ev(lam)*a118 + b10*ev(g)*a108 + b9*ev(lam)*a98 - b8*I(c8)
rhs = beta*(a118 - a98) + gamma*k10*a108
claim = (Bq*a98*ev(lam) - b8*I(c8) + b10*(a118 - a98)/k10*I(g)
         + Bq*a108/a109*I(lam))
check('C8 case IV, 9 = j\': column 8 residual', zero(lhs - rhs - claim))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output, including the printed determinant. Still pending from earlier sessions: AN (38), AX (46), AY (47), AZ (48), BA (49), and the other scripts of sessions 34–45. AY is needed for Corollary 50B through 47A. None is needed for Theorem 50A itself.


---

<!-- session 51, 2026-12-10 18:35, 7 min -->

## 1. STATE

**Headline.** Nothing was run. This session writes item G in full (3.1–3.5) and referees session 50.

- **Theorem 50A stands [CHECKED]**: Fact I, Lemma Q, Proposition 50.1 and every case of Lemma 50.2 were re-derived (section 2).
- **[ERROR] in session 50's closing lead.** Lemma 50.2 cannot close "z = 6, m = 2" when T = Z. There the six weighted nodes are pairwise distinct (Lemma Q), so no weighted pair exists and hypothesis (H2) is void.
- **New, Proposition 51.1 [PROOF]**: the correct frame of that sub-leaf (3.3). By a count, its weighted node set is confined to finitely many values.
- **Script BC** (section 4) computes the finite candidate set of the last L-α residual (X1-67). I cannot see Script AN of session 38, so BC is self-contained.

**Master table** (12 stages, order 9, D(1) unless said; T = supp τ, m = number of node values on T, Z′ = zero-weight stages other than stage 1).

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A, 19A, 19B, 20A, 21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D (second reader; algebra run) |
| M = 0, z = 1, repeated node (L-α) | **empty: proof**, except residual (X1-67) | 34A–42A (hand only); Scripts AN, BC |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed (49B) | 26A, 27A, 31A, 42B, 49.1 |
| M = 0, z ≥ 4, m ≥ 2 (L-W4), z = 4 | **empty: proof** | 44A, 44B |
| L-W4, z = 5, b_1 ≠ 0 | **empty: proof**; (W5-a) needs Script AY | 45A, 45B, 47A, 48A, 50A |
| L-W4, z = 6, b_1 ≠ 0, T = Z, m ≥ 3 | at most five τ-nodes: **empty: proof** (48B); six τ-nodes: 5 equations in 4 nodes, Script AZ | 48 |
| L-W4, z = 6, b_1 ≠ 0, T = Z, m = 2 | open: frame 51.1 | this session |
| L-W4, z = 6 with a zero-weight stage off T; b_1 = 0 (z ≤ 7) | open | 44.3, 49.1 |
| M = 1, z = 0 | **empty: proof + exact computation** | 27A–32A, 40A (hand); AD–AF (run) |
| M = 1, z = 1 | open: the zero weight is b_1; leaf (P) with b_1 = 0 | 49C |
| M = 1, z ≥ 2, m = 1 | open: framed (49C) | 49C |
| M = 1, m = 2 | **empty** except L-L2 (z = 2) and L-K (z = 3, 4; z = 5 with b_1 ∈ {0, 1/25}) | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; Theorem D's row empty | 30F, 31D, 49.1 |

No leaf has produced a 12-stage method or a candidate structure.

**What this run (sessions 34–51) changed against session 33's table.**
- L-P1 closed, so row M = 1, z = 0 is empty.
- L-α reduced from five branches to one finite residual.
- L-W4 closed for z = 4 and for z = 5 with b_1 ≠ 0.
- Two new general statements: 42B (level-5 analogue of 13A, dim D_5 ≤ s − 7) and 49.1 (|Z′| + 2 dim W_4 ≤ s − 6).
- L-α3Z is framed, not closed. L-L2, L-K, L-M1m3 and L-F were not worked on.

**Resting on.**
- Hand proofs only for sessions 34–50, each read once by the following session (the same model). None of their scripts has been run.
- Deciding scripts: AN or BC (X1-67), AY (W5-a), AZ (z = 6, six τ-nodes).
- Fang's Theorems 1, 2, 4 are unchecked.

**Agenda.**
- R, A, B, C, D: settled.
- D2: L-α is (X1-67) alone.
- E: in progress, as in the table.
- F: unchanged.
- G: written here; final pass in session 52.

**Where session 52 should start.**
1. Reissue G with any correction to 3.1–3.5.
2. If room, either of two leads:
   - Row M = 1, z = 1. Re-read 27B–32A and 40A for uses of b_1 ≠ 0. **[CONJECTURE]** The seven-node lock of 40A does not need b_1 ≠ 0; the Radau-count steps of 28A and 32A do.
   - Sub-leaf z = 6, m = 2 from 51.1. Write the two finite node systems (d1), (d2) as a script, then test the first weighted row.

```json
{"session": 51, "item": "G",
 "verdict": "Synthesis G written in full: master table by row, open leaves with reduced systems and counts, ledger, script order. Session 50 refereed: Theorem 50A (L-W4 sub-leaf (W5-c) empty) stands, every case of the pair-lock lemma re-derived; one error in its closing lead: for z = 6 with supp tau = Z the six weighted nodes are pairwise distinct, so the pair lock has no pair to act on. New Proposition 51.1 (leaf L-W4, z = 6, b_1 != 0, m = 2, supp tau = Z): N_4^0 is isomorphic to Ann_T(D_4), N_5 cap N_4^0 = span(Delta_2, c Delta_2, Delta_2 A) has dimension 2, the top weighted node is a tau-node g, and either the next weighted node is (3g-1)/2 or it is the other tau-node h with int_{y_2}^1 (t-1)(t-g)(t-h) = 0; by a count the weighted node set is finite in both cases. Script BC computes the finite candidate set of the L-alpha residual (X1-67). Open under D(1): (X1-67), L-W4 (z = 6 remainder, b_1 = 0), L-alpha3Z, L-L2, L-K, L-M1m3; without D(1): L-F. No 12-stage candidate. Nothing run.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Scripts AN, BC pending)", "E": "in progress: L-P1 empty (40A); L-W4 empty for z = 4 and for z = 5 with b_1 != 0 (AY pending), z = 6 partly (AZ pending; frame 51.1 for m = 2), b_1 = 0 open; L-alpha3Z framed (49B, 49C), not closed; L-K, L-L2, L-M1m3 open", "F": "in progress: 30F, 31D, 49.1", "G": "written in full this session; final pass in session 52"},
 "next": "G: final pass in session 52; then row M = 1, z = 1 (b_1 = 0) or L-W4 z = 6, m = 2",
 "all_settled": false}
```

## 2. Check of the previous session

**Fact I [CHECKED].** With L = 1 − w, ∫_w^1 (t−1)(t−w)(t−e) dt = −L⁴/12 + (e−w)L³/6, which vanishes exactly at e = (1+w)/2. With s = t − m, κ = s³ − L²s/4, so I_y(κ) = −(s_y² − L²/4)²/4 and s_y² − L²/4 = (y−1)(y−w).

**Lemma Q [CHECKED].** Both test polynomials have degree at most 8, vanish on the nodes, and have positive integral.

**Proposition 50.1 [CHECKED].**
- Step 1: R is the space of rows on the six weighted stages below 12 that kill quartics. It is nonzero because dim 𝒩 = 3 > 2, so those stages have exactly five node values.
- Step 2: g ≠ h separates the τ²-conditions, the pair gives λ = 0, and 42B gives dimension exactly 2.
- Step 3: τ³ ∈ E_6 vanishes on J, and Σθ_iτ_i³ = 1.
- Step 4: (D2) at the highest weighted stage below 12.
- Step 5: k(t) ≠ 0 forces t < j, and (c − g)k ∈ R vanishes at stage 11.

**Lemma 50.2 [CHECKED].** I re-derived the following by hand.
- (D2) from D(1), and I_x(φ*) = (1 − x)²(λ − x)/3.
- The three immediate stage-10 cases.
- Case (III): β_3 = b_11(1 − λ)²/3; the zero-weight stage 9; β_φ, γ_φ from columns 10 and 9; the column-8 residual, including the cancellation of the δ_λ terms.
- Case (IV): β_3 = β_11(3λ − 1 − 2g)/3; the zero-weight stage 9, which gives g = 1; the sub-case 9 = j′, where β_10 a_{10,9} = −B_λ(1 − λ)²/2.

I did not expand the two column-8 residuals of case (IV) by hand. Script BB's lines C6 and C8 test exactly those.

**Theorem 50A [CHECKED].** With j′ ≥ 8, node 0 is carried by stage 1 alone, so λ ≠ 0. A pair of zero total weight then leaves at most five nodes carrying weight, among them 0 and 1, against Lemma Q.

**[ERROR] in the closing conjecture.** For z = 6, b_1 ≠ 0, T = Z there are six weighted stages. By Lemma Q their nodes are pairwise distinct (3.3(a)). So no pair {j′, 11} exists and Lemma 50.2 does not apply. The conjecture can only concern sub-leaves where a zero-weight stage lies off T. This does not affect Theorem 50A.

## 3. Work

### 3.1 Synthesis G: what is established (with D(1) unless said)

**General structure** (any zero-weight pattern).
1. Theorem S and Corollary 1. [second reader]
2. Theorem 13A: dim D_2, D_3, D_4 = 1, 2, 3 and dim 𝒩 = 3. Two hand proofs (13, 17). In general dim D_4 ≤ s − 9.
3. Theorem 42B: span(Δ_2, cΔ_2, Δ_2A) has dimension ≥ 2, so dim D_5 ≤ s − 7. At 12 stages (dim D_5, π_5, n_5) ∈ {(4,0,2), (4,1,3), (5,1,2)}.
4. Theorem 8E: dim E_j = dim D_j + j + 1 − π_j. No D(1) needed.
5. Lemma 14.1 (low-stage rank) and Lemma 49.1: |Z′| + 2 dim W_4 ≤ s − 6, with the exception b_1 = 1/25 and K(c) ∈ W_4. Neither needs D(1).
6. Structure by m:
   - m = 1 is shape (α3) with c_4 = 2c_3 and dim D_5 = 5 (24A, 26A, 27A, 31A).
   - m = 2 has D_4 = span(τ_a, τ_b, τ²) on T ⊇ {2,3,4,5} (22A).
   - m ≥ 3 has {2,3,4} ⊂ T with distinct nodes, 5 or 6 in T, and τ = Q(c) on T with deg Q ≤ 2 (13C, 14B).
7. Node-group rules 32.1, 33A; column lemma 13.1; second-node lemma (23); two-column lemma 45.1; pair lock 50.2.

**Closed rows and leaves.** See the STATE table. Chains:
- Rows M = 2: 15A → 19A → 19B → 20A → 21A.
- Row M = 1, z = 0: 24A → 26A → 27A, 27B → 28A, 28B → 29A, 29B → 31A → 32A → 40A, with Scripts AD–AF.
- L-α: 34A → 35A → 36A → 37A, 37B → 38 → 39A → 40B → 41A → 42A.
- L-W4: 43 → 44A, 44B (z = 4); 45A, 45B, 46 → 47A, 48A, 50A (z = 5); 48B (z = 6, in part).

### 3.2 Synthesis G: the open leaves, reduced systems and counts

**(X1-67)** (L-α; Δ_2 spread; stages 6, 7 share a node y, everything else distinct).
- Reduced by session 38 to two equations in (u, y): K_3(y, 2u) = 0 and 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²). The side conditions are y ∉ {0, u, 2u}, D(2u) ≠ 0 and C(u) ≠ 0.
- Count: 2 unknowns against 2 equations, so finitely many points. Script BC lists them.
- At each point, stages 1–7 and b_12 = −21D(2u)/(20(1 − 2u)C(u)) are explicit. The remaining b-side (session 6's forms with κ = −E·U_3/(t − y)) is overdetermined.
- If BC finds no admissible real pair, L-α is empty.

**L-W4, z = 6, b_1 ≠ 0.**
- T = Z, m ≥ 3, six distinct τ-nodes: 5 closed equations in the 4 interior weighted nodes (session 48). Script AZ decides.
- T = Z, m = 2: Proposition 51.1 below. By a count, finitely many weighted node sets. The row side is not written.
- A zero-weight stage off T (|T| ∈ {4, 5}): open. This is the only place where the tools of 45A and 50.2 could apply.

**L-W4, b_1 = 0** (|Z′| ≤ 6, so z ≤ 7). Lemma Q then allows five weighted node values. The proofs for z = 4, 5 use b_1 ≠ 0 through the six-node count, and their transfer is not examined. No count.

**L-α3Z** (m = 1 with zero weights; frames from the verdict of session 49, whose reply I cannot see).
- M = 0, dim W_4 = 2: |Z′| ≤ 2.
  - |Z′| = 1 with b_1 = 0 is (α) with b_1 = 0. Sessions 34–42 were not re-read for uses of b_1 ≠ 0.
  - |Z′| = 2: either (c − γ)Δ_2 = κ·b∘η (branch (S) of L-α with the root of ℓ pinned), or N_5 = span(μ, cμ) on two node values.
- M = 0, dim W_4 = 1: |Z′| ∈ {3, 4}.
- M = 0, W_4 = 0: 4 ≤ |Z′| ≤ 6.
- M = 1, z = 1: the zero weight is b_1; this is leaf (P) with b_1 = 0.
- M = 1, z ≥ 2: Z′ is two of {3, 4, f} (dim W_4 = 2), or contains {3, 4, f} with |Z′| ≤ 4 (dim W_4 = 1).
- Common to all: N_5 = span(Δ_2, cΔ_2, Δ_2A) ⊂ 𝒩 contains b∘1_T and b∘η; (dim D_5, π_5, n_5) = (5, 1, 2); rows obey (E1), (E2), (T6) and 29B.
- No count.

**L-L2** (M = 1, m = 2, z = 2). Five distinct τ-values on S, six weighted nodes, stages 10, 11 ∈ S, N_5 = span(b∘τ, b∘τ²), second node (3γ − 1)/2. Not worked on in this run.

**L-K** (M = 1, m = 2, one cancelling pair). z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}.

**L-M1m3** (M = 1, m ≥ 3, z ≥ 2). S is one cancelling pair in N_6 (12 ∉ S, z ≥ 3), or |S| ≤ 3 with 12 ∈ S.

**L-F** (Δ_1 ≠ 0).
- Δ_1 on at least three node values: m ≥ 2, dim D_3, D_4, D_5 = 2, 3, 4, N_5 = span(c^mΔ_1), cD(c) ∈ D_5.
- Otherwise Δ_1 sits on at most two node values with zero node sums. This is forced in rows M = 0, z ≤ 3 and M = 1, z = 0.
- 49.1 holds without D(1).

For L-α3Z, L-L2, L-K, L-M1m3, L-F and L-W4 with b_1 = 0 no count of unknowns against equations is available. I give none rather than invent one.

### 3.3 Proposition 51.1: frame of L-W4, z = 6, b_1 ≠ 0, m = 2, T = Z

**Setting.** M = 0. T = Z is six stages on two nodes g ≠ h, each class with at least two distinct nonzero τ-values (session 21, quoted). The weighted stages are 1, w_1 < … < w_4, 12, with nodes 0, y_1, …, y_4, 1. D_4 = span(τ1_g, τ1_h, τ²) ⊂ ℝ^T (22A).

**Statement [PROOF, given 13A, 22A, 42B, Lemma Q, Lemma 13.1].**
- (a) The six weighted nodes are pairwise distinct.
- (b) Restriction 𝒩 → Ann_T(D_4) is bijective. N_5 ∩ 𝒩 = span(Δ_2, cΔ_2, Δ_2A) has dimension exactly 2.
- (c) y_4 ∈ {g, h}; say y_4 = g. Every ρ ∈ N_5 ∩ 𝒩 vanishes at the weighted stages whose node is outside {g, h}.
- (d) Either (d1) h is not a weighted node, and then y_3 = (3g − 1)/2 with Δ_4(w_3) ≠ 0; or (d2) h = y_3, 𝒩 lives on T ∪ {w_3, w_4}, and ∫_{y_2}^1 (t − 1)(t − g)(t − h) dt = 0.

**Proof.**

(a) If two weighted stages shared a node, at most five node values would remain. By Lemma Q all five carry weight, and they include 0 (b_1 ≠ 0) and 1 (b_12 ≠ 0). Lemma Q forbids that.

(b) W_4 = 0, so E_4 restricted to the weighted stages is P_4(c). A row of 𝒩 vanishing on T lives on five stages with five distinct nodes and kills quartics, so it is 0. The map is injective, and both sides have dimension 3. For ρ ∈ N_5 ∩ 𝒩 both ρ|_T and cρ|_T kill D_4, so Σ_X ρτ = Σ_X ρτ² = 0 for X = g, h. These are four independent conditions on ℝ^T, leaving dimension 2. 42B gives dimension ≥ 2.

(c) For a row ρ with ρ(12) = 0, let ν_ρ be its node measure on X = {0, y_1, …, y_4, g, h}.
- Δ_2 kills c^k for k ≤ 6 and |X| ≤ 7, so ν_{Δ_2} = 0.
- By (D2) of session 50, Δ_2(w_4) = b(1 − y_4)²/2 ≠ 0, so y_4 ∈ {g, h}.
- Then |X| ≤ 6, and every ρ ∈ N_5 ∩ 𝒩 kills P_5(c), so ν_ρ = 0.

(d1) Δ_2 and Δ_3 lie in N_5 ∩ 𝒩 and vanish at w_3. The only weighted stage above w_3 with node ≠ 1 is w_4. Eliminating b_{w_4}(g − 1)a_{w_4,w_3} between the two column identities gives (2 + y_3)/3 = (1 + g)/2. Lemma 13.1 forbids Δ_4(w_3) = 0 as well.

(d2) Now |X| = 5, so ν_ρ = 0 for every ρ ∈ 𝒩, which kills P_4(c).
- If y_3 ≠ h (in particular if h = 0), all of 𝒩 vanishes at w_3 with one carrier node above, against Lemma 13.1. So h = y_3.
- At w_2 every Δ_φ vanishes. (CI) gives b_{w_2}I_{y_2} ∈ span(δ_g, δ_h, δ_1) on cubics. Apply it to (t − 1)(t − g)(t − h). ∎

**Count (a count, not a proof).** Exactness to degree 8 of the six-node rule on 0, y_1..y_4, 1 is three equations on the four interior nodes. In (d1) the fourth is y_3 = (3y_4 − 1)/2, with h free. In (d2) the fourth is the integral condition with g = y_4, h = y_3. So the weighted node set is expected to be finite in both, as in (W5-a). The τ-values, Θ_1 and the rows are not yet constrained.

### 3.4 Synthesis G: ledger, reading order, scripts

**Ledger.**
- *External, unchecked*: Fang's Theorem 1 (strict growth, used for dim D_4 ≥ 3), Theorem 2 (M ≤ 2 and the pair structure), Theorem 4 (z = 0 ⇒ M = 1), and the excluded rows of the table. Butcher's bound.
- *Second reader*: Theorem S, Corollary 1, Theorem D.
- *Algebra machine-checked* (Appendix 4): sessions 3–33; (P2) empty; T(u) of L-α.
- *Hand proofs read once, by the same model*: everything else. In particular 13A; the M = 2 chain; 27B–32A; and all of sessions 34–50.

**Reading order for a human referee.**
1. 13A in session 17's form, and 42B. Everything rests on them.
2. The M = 2 chain.
3. 27A → 32A → 40A (row M = 1, z = 0), with the kernel identity of session 35.
4. 34A → 42A (L-α).
5. 43 → 44A, then 45.1, 46 → 47A, 48A, 50.1 → 50.2 → 50A (L-W4).
6. 49.1.

**Script order.**
1. Deciding: BC (or AN); AY; AZ.
2. Checks of closed leaves: AP (40), AJ, AK (34, 35), AQ (41), AV (44), BB (50), AX (46), then the other scripts of sessions 36–49.
3. BA (49): harness on the stored tableaux.

**Tests on 13-stage data not yet possible.** The third set and the c6 = c12 set are not stored. They would calibrate 45.1, 50.2 and the top identity of session 50.

### 3.5 Synthesis G: the overall picture

Under D(1), a 12-stage method of order 9 has the minimal flag 1, 2, 3 and dim D_5 ≤ 5, one dimension below every known 13-stage method at each level.

- **Empty**:
  - the Khashin-like row M = 0, z = 1, apart from one finite residual;
  - Fang's Theorem 4 row M = 1, z = 0;
  - both rows M = 2;
  - Corollary 2's case;
  - the first two layers (z = 4, and z = 5 with b_1 ≠ 0) of the row that carries the 13-stage families with three or four zero weights.
- **The mechanism.** It was the same each time: 𝒩 has dimension 3 and is forced onto pair differences or node measures. The column identities at the top stages 8–11 then contradict either a quadrature count or the independence of δ_w, I_w, I_y on cubics.
- **Open under D(1), four kinds**:
  1. Finite checks: (X1-67); z = 6 with six τ-nodes; (W5-a)'s last test.
  2. L-W4 with z = 6 (m = 2, or a zero-weight stage off T) and with b_1 = 0.
  3. The twin shape with extra zero weights (L-α3Z), including the two "b_1 = 0" copies of closed leaves.
  4. The three small M = 1 leaves.
- **Without D(1)**: only Theorem D's row is closed.

**[CONJECTURE]** The finite checks come out empty, and the b_1 = 0 copies fall to the same locks. Nothing here indicates an answer for L-W4 with z = 6 or 7, where the weighted stages are few and the count is least overdetermined. If a 12-stage method with D(1) exists, this analysis leaves room for it only there or in L-α3Z.

## 4. Computations to run

**Script BC.**

*Purpose.* Exact resultant, then 60-digit pairing, for the residual (X1-67) of L-α:
- K_3(y, 2u) = 0;
- 8u⁴D(y) = D(2u)·y²(3y² − 15uy + 20u²).

Part A anchors the conventions: the reproducing property, K_3(1, 2u) = 120·C(u), and session 35's kernel identity.

*Confirming outcome.* The A-lines and B1 PASS. If the RESULT line reports no admissible pair, (X1-67) is empty given session 38's reduction, and L-α is empty under D(1). If pairs are listed, each is a candidate (u, y, b_12) for the next test.

*Refuting outcome.* A FAIL in A2 or A3 refutes the kernel facts used in sessions 35–41. A FAIL in B1 (resultant identically zero) means the two equations share a component and session 38's "finitely many" is wrong.

*Not checked.* Session 38's reduction itself.

*Expected time.* Under one minute.

```python
import sympy as sp
import mpmath as mp
mp.mp.dps = 60
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, s, u, y, tau = sp.symbols('t s u y tau')
R = sp.Rational
G = sp.Matrix(4, 4, lambda i, j: R(1, (i + j + 2)*(i + j + 3)))
Gi = G.inv()
K = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def D(x):
    return x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
C = 168*u**3 - 112*u**2 + 21*u - 1

# ---------- A: conventions
check('A1 K_3 reproduces cubics for the weight t(1-t)',
      all(sp.expand(sp.integrate(sp.expand(K*t**(k + 1)*(1 - t)), (t, 0, 1))
                    - s**k) == 0 for k in range(4)))
check('A2 K_3(1,2u) = 120 C(u)',
      sp.expand(K.subs({t: 1, s: 2*u}) - 120*C) == 0)
lhs = (K.subs({t: 0, s: tau})*sp.diff(tau*D(tau), tau)
       + D(0)*K.subs({t: tau, s: tau}, simultaneous=True)
       + 5*K.subs({t: 1, s: tau})*D(tau))
check('A3 kernel identity K(0,tau)(tD)\'(tau) + D(0)K(tau,tau) = -5 K(1,tau) D(tau)',
      sp.expand(lhs) == 0)

# ---------- B: the system of (X1-67)
e1 = sp.expand(K.subs({t: y, s: 2*u}, simultaneous=True))
e2 = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
n1 = sp.expand(sp.numer(sp.together(e1)))
n2 = sp.expand(sp.numer(sp.together(e2)))
res = sp.Poly(sp.resultant(n1, n2, y), u)
check('B1 resultant in y is not identically zero', not res.is_zero)
print('resultant degree in u:', res.degree(), flush=True)

def Dm(x):
    return (x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2
            - mp.mpf(10)/21*x + mp.mpf(5)/126)
def Cm(x):
    return 168*x**3 - 112*x**2 + 21*x - 1
c1 = [sp.lambdify(u, c, 'mpmath') for c in sp.Poly(n1, y).all_coeffs()]
f2 = sp.lambdify((u, y), n2, 'mpmath')
tiny = mp.mpf(10)**(-20)
admissible = []
if not res.is_zero:
    cont, facs = sp.factor_list(res.as_expr(), u)
    for f, e in facs:
        pf = sp.Poly(f, u)
        print('factor: degree', pf.degree(), 'multiplicity', e, ':',
              f if pf.degree() <= 6 else '(long)', flush=True)
        for r in pf.real_roots(radicals=False):
            u0 = mp.mpf(str(sp.N(r, 55)))
            cs = [c(u0) for c in c1]
            big = max(abs(c) for c in cs)
            while len(cs) > 1 and abs(cs[0]) < tiny*big:
                cs = cs[1:]
            if len(cs) < 2:
                print('  u = %s : equation 1 degenerate' % mp.nstr(u0, 15), flush=True)
                continue
            try:
                roots = mp.polyroots(cs, maxsteps=500, extraprec=300)
            except Exception as ex:
                print('  u = %s : polyroots failed (%s)' % (mp.nstr(u0, 15), ex), flush=True)
                continue
            found = False
            for yr in roots:
                if abs(mp.im(yr)) > mp.mpf(10)**(-25):
                    continue
                y0 = mp.re(yr)
                scale = max(1, abs(u0), abs(y0))**12
                if abs(f2(u0, y0)) > mp.mpf(10)**(-25)*scale:
                    continue
                found = True
                adm = (abs(u0) > tiny
                       and all(abs(y0 - v) > tiny for v in (0, u0, 2*u0, 1))
                       and abs(Dm(2*u0)) > tiny and abs(Cm(u0)) > tiny)
                line = '  u = %s  y = %s  D(2u) = %s  C(u) = %s' % (
                    mp.nstr(u0, 15), mp.nstr(y0, 15),
                    mp.nstr(Dm(2*u0), 6), mp.nstr(Cm(u0), 6))
                if adm and abs(1 - 2*u0) > tiny:
                    b12 = -21*Dm(2*u0)/(20*(1 - 2*u0)*Cm(u0))
                    line += '  b_12 = %s' % mp.nstr(b12, 10)
                print(line + ('  ADMISSIBLE' if adm else '  (excluded)'), flush=True)
                if adm:
                    admissible.append((u0, y0))
            if not found:
                print('  u = %s : no common real y' % mp.nstr(u0, 15), flush=True)
print('number of admissible real pairs (u, y):', len(admissible), flush=True)
if len(admissible) == 0:
    print('RESULT: no admissible pair; (X1-67) is empty given session 38', flush=True)
else:
    print('RESULT: candidate pairs remain; next test is the b-side', flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output of BC, and the outputs of the pending scripts in the order of 3.4: AN, AY, AZ first, then AP, AJ, AK, AQ, AV, BB, AX, then the rest of sessions 36–49, then BA.


---

<!-- session 52, 2026-12-10 18:44, 9 min -->

## 1. STATE

**Headline.** Nothing was run. This session does three things:
- it referees session 51: Proposition 51.1 stands, with one wording precision in its item (d);
- it reduces the sub-leaf "L-W4, z = 6, b_1 ≠ 0, m = 2, T = Z" to finite node systems, each overdetermined by two (Proposition 52.1), with Script BD to decide them;
- it reissues the synthesis G in compact, self-contained form (3.2 to 3.4).

**Master table** (12 stages, order 9, D(1) unless said; T = supp τ, m = number of node values on T, Z′ = zero-weight stages other than stage 1).

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A, 19A, 19B, 20A, 21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D (second reader; algebra run) |
| M = 0, z = 1, repeated node (L-α) | **empty: proof**, except finite residual (X1-67) | 34A–42A (hand only); Script BC or AN |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 26A, 27A, 31A, 42B, 49.1, 49B |
| L-W4 (M = 0, z ≥ 4, m ≥ 2), z = 4 | **empty: proof** | 44A, 44B |
| L-W4, z = 5, b_1 ≠ 0 | **empty: proof**; (W5-a) needs Script AY | 45A, 45B, 47A, 48A, 50A |
| L-W4, z = 6, b_1 ≠ 0, T = Z, m ≥ 3 | at most five τ-nodes: **empty: proof**; six τ-nodes: 5 equations in 4 nodes, Script AZ | 48B |
| L-W4, z = 6, b_1 ≠ 0, T = Z, m = 2 | open: finite systems (d1), (d2), each overdetermined by two; Script BD | 51.1, 52.1 |
| L-W4, z = 6 with a zero-weight stage off T; b_1 = 0 (z ≤ 7) | open | 44.3, 49.1 |
| M = 1, z = 0 | **empty: proof + exact computation** | 27A–32A, 40A (hand); AD–AF (run) |
| M = 1, z = 1 | open: the zero weight is b_1; leaf (P) with b_1 = 0 | 49C |
| M = 1, z ≥ 2, m = 1 | open: framed | 49C |
| M = 1, m = 2 | **empty** except L-L2 (z = 2) and L-K (z = 3, 4; z = 5 with b_1 ∈ {0, 1/25}) | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; only Theorem D's row is empty | 30F, 31D, 49.1 |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **Proposition 51.1 [CHECKED]**, items (a) to (d). In (d) the split is "(d1) h ∉ {0, y_1, y_2, y_3}" against "(d2) h ∈ that set, and then h = y_3"; h = 1 belongs to (d1).
- **Proposition 52.1 [PROOF, given 51.1, 13A, 22A, Butcher's bound]**, in the setting of 51.1, with Q(t) = (t − g)(t − h), R(y) = ∫_0^y tQ and S(y) = ∫_y^1 (t − 1)Q:
  - b_11 ≠ 0, so the top weighted stage below 12 is stage 11.
  - τ takes at least three values on T_g, and (|T_g|, |T_h|) ∈ {(3,3), (4,2)}.
  - The first weighted row gives R(y_1) = 0, that is 3y_1² − 4(g + h)y_1 + 6gh = 0.
  - For every ρ ∈ 𝒩, the row ρ_i Q(c_i) on the stages 1, w_1, w_2, w_3 kills quadratics.
  - In (d1): Δ_4(w_3) = b_{w_3}(1 − y_3)²(1 − g)²/16; Δ_4 is explicit at w_1, w_2; columns w_2 and w_1 give the closed tests (T1), (T2).
  - In (d2): S(y_2) = 0 (51.1), and b_{w_1} y_1 Q(y_1) S(y_1) = b_{w_2}(y_2 − 1) Q(y_2) R(y_2).
- **Count (a count, not a proof).**
  - (d1): 5 unknowns (four interior nodes and h) against 7 equations.
  - (d2): 4 unknowns against 6 equations.
- **[CONJECTURE]** both are empty; Script BD decides. Its outcome is unknown to me.

**What this run (sessions 34 to 52) changed against session 33's table.**
- Row M = 1, z = 0 is empty (L-P1 closed).
- L-α is down to one finite residual.
- L-W4 is closed for z = 4 and for z = 5 with b_1 ≠ 0, and reduced to finite checks for z = 6 with T = Z.
- New general statements: 42B (dim D_5 ≤ s − 7) and 49.1 (|Z′| + 2 dim W_4 ≤ s − 6).
- L-α3Z is framed only. L-L2, L-K, L-M1m3 and L-F were not worked on.

**Resting on.**
- Sessions 34 to 52 are hand proofs, each read once by the following session (the same model). None of their scripts has been run.
- Deciding scripts: BC or AN for (X1-67), AY for (W5-a), AZ for z = 6 with six τ-nodes, BD for z = 6 with m = 2.
- Fang's Theorems 1, 2 and 4 are unchecked.

**Agenda.**
- R, A, B, C, D: settled.
- D2: L-α is (X1-67) alone.
- E: in progress, as in the table.
- F: unchanged.
- G: final text in this reply.

**Where session 53 should start, if there is one.**
1. Reissue the table with any correction.
2. Then one of two leads:
   - Row M = 1, z = 1: re-read 27B–32A and 40A for uses of b_1 ≠ 0. I could not see those proofs this session, so session 51's conjecture on this is untested.
   - L-W4, z = 6 with a zero-weight stage off T: 52.1's first three items and 3.1(d) go through with "weighted" replaced by "off T" wherever the proofs use only stage order 4.

```json
{"session": 52, "item": "G+E",
 "verdict": "Final synthesis G reissued (master table, open leaves with reduced systems and counts, ledger, script order). Session 51 refereed: Proposition 51.1 stands (one wording precision in (d)). New Proposition 52.1, leaf L-W4, z = 6, b_1 != 0, m = 2, supp tau = Z: b_11 != 0; tau has >= 3 values on the class of the top tau-node g, class sizes (3,3) or (4,2); the first weighted row gives 3y_1^2 - 4(g+h)y_1 + 6gh = 0; rows of N_4^0 times (c-g)(c-h) kill quadratics on stages 1, w_1, w_2, w_3; in (d1) Delta_4 is explicit at the three lower weighted stages and columns w_2, w_1 give two closed tests; in (d2) one more closed equation. Both sub-cases are finite node systems overdetermined by two (count); Script BD decides, outcome unknown. Open under D(1): (X1-67), L-W4 (z = 6 remainder, b_1 = 0), L-alpha3Z, L-L2, L-K, L-M1m3; without D(1): L-F. No 12-stage candidate. Nothing run.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Scripts AN, BC pending)", "E": "in progress: L-P1 empty (40A); L-W4 empty for z = 4 and for z = 5 with b_1 != 0 (AY pending); z = 6 with supp tau = Z reduced to finite checks (AZ, BD pending); z = 6 with a zero-weight stage off supp tau and b_1 = 0 open; L-alpha3Z framed, not closed; L-K, L-L2, L-M1m3 open", "F": "in progress: 30F, 31D, 49.1", "G": "settled: final text in session 52 (table in STATE, 3.2-3.4)"},
 "next": "E: row M = 1, z = 1 (b_1 = 0), or L-W4 z = 6 with a zero-weight stage off supp tau; reissue the table if any script output arrives",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 51.1 [CHECKED].**

- **(a)** If two weighted stages shared a node, the weighted stages would have at most five node values, among them 0 and 1. A rule exact to degree 8 needs five nodes carrying weight, so all five would carry weight. Then t(1 − t)∏(t − x_i)², over the three interior nodes, has degree 8, vanishes on the nodes and has positive integral. Contradiction.
- **(b)** W_4 = 0 gives E_4 = P_4(c) on the weighted stages.
  - A row of 𝒩 that vanishes on T lives on five stages with distinct nodes and kills quartics, so it is 0. Both sides have dimension 3, so restriction is bijective.
  - For ρ ∈ N_5 ∩ 𝒩, the rows ρ and cρ kill D_4 = span(τ1_g, τ1_h, τ²). With g ≠ h this gives Σ_X ρτ = Σ_X ρτ² = 0 for X = g, h.
  - These four conditions are independent, because each class has two distinct nonzero τ-values. So the dimension is at most 2, and 42B gives at least 2.
- **(c)** Δ_2 kills c^k for k ≤ 6 on at most seven node values, so its node sums vanish.
  - The column identity at the top weighted stage w_4 below 12 gives Δ_2(w_4) = b_{w_4}(1 − y_4)²/2 ≠ 0, because only stage 12, at node 1, is weighted above it.
  - By (a) the class of y_4 among weighted stages is w_4 alone. So y_4 ∈ {g, h}.
  - Then at most six node values remain, and rows of N_5 ∩ 𝒩 kill P_5(c).
- **(d1)** Eliminating b_{w_4}(g − 1)a_{w_4,w_3} between the column identities for r = 2, 3 gives (2 + y_3)/3 = (1 + g)/2.
- **(d2)** Five node values and quartics give zero node sums for all of 𝒩. Lemma 13.1 at w_3 forces h = y_3. The identity (CI) at w_2, applied to (t − 1)(t − g)(t − h), gives the integral condition.

**Precision, not an error.** "(d1): h is not a weighted node" must read "h ∉ {0, y_1, y_2, y_3}". The value h = 1 falls under (d1), and its proof covers it because ρ(12) = 0.

**Synthesis 3.1–3.5 of session 51.** I re-read it against the verdict lines and found no inconsistency.

**Script BC.** I read it and found no defect. It does not test session 38's reduction, as it says.

## 3. Work

### 3.1 Proposition 52.1: L-W4, z = 6, b_1 ≠ 0, m = 2, T = Z

**Setting** (as in 51.1).
- T = Z is six stages on two nodes g ≠ h, with {2,3,4,5} ⊂ T, two per node and two distinct τ-values per node (21, 22A).
- The weighted stages are 1, w_1 < … < w_4, 12, with nodes 0, y_1, …, y_4, 1, and y_4 = g.
- Write B_i = b_{w_i}, Q(t) = (t − g)(t − h), R(y) = ∫_0^y tQ, S(y) = ∫_y^1 (t − 1)Q.
- (CI): for a cubic φ = Σ q_r t^{r−1}, Δ_φ(i) := Σ_{r≥2} q_r Δ_r(i) = Σ_{l>i} b_l φ(c_l) a_li − b_i ∫_{c_i}^1 φ. This is D(1) together with the definition of Δ_r.

**(a) [PROOF] b_11 ≠ 0, so w_4 = 11.**
- D(1) at column 11 reads b_12 a_{12,11} = b_11(1 − c_11).
- If b_11 = 0 then a_{12,11} = 0. Stage 11 is then used nowhere, and deleting it leaves an 11-stage method of order 9, against Butcher.
- In the same way, 10 ∈ T forces a_{11,10} ≠ 0.

**(b) [PROOF] τ takes at least three values on T_g, and (|T_g|, |T_h|) ∈ {(3,3), (4,2)}. In (d1), τ takes exactly two values on T_h.**
- By 51.1(b), the restriction of N_5 ∩ 𝒩 to T is all of Λ_g ⊕ Λ_h, where Λ_X = {λ on T_X : Σλτ = Σλτ² = 0} has dimension |T_X| − 2.
- The node sum at g gives Σ_{T_g} Δ_2 = −Δ_2(11) ≠ 0. So some λ ∈ Λ_g has nonzero sum, and 1 ∉ span(τ, τ²) on T_g.
- Two distinct nonzero values v_1, v_2 always admit αv + βv² = 1. So τ has at least three values on T_g, and |T_g| ≥ 3.
- In (d1), every λ ∈ Λ_h has zero sum. So 1 ∈ span(τ, τ²) on T_h, and τ has at most two values there.

**(c) [PROOF] R(y_1) = 0.**
- Row w_1 has entries only at stage 1 and on T.
- Stage order 4 gives α_g g^k + α_h h^k = y_1^{k+1}/(k + 1) for k = 1, 2, 3, with α_X the row mass on T_X.
- The 3 × 3 determinant is gh(h − g)·y_1²(3y_1² − 4(g + h)y_1 + 6gh)/12.
- y_1 ≠ 0 by 51.1(a), and gh = 0 is excluded by direct substitution.
- So 3y_1² − 4(g + h)y_1 + 6gh = 0. This is session 26's by-product, re-derived.

**(d) [PROOF] For ρ ∈ 𝒩: Σ_{i ∈ {1, w_1, w_2, w_3}} ρ_i Q(c_i) c_i^k = 0 for k = 0, 1, 2.**
- c^k Q(c) lies in E_4 and vanishes on T and at stage 11, and ρ(12) = 0.

**(e) [PROOF] Row identity.**
- At a weighted stage i, stage order 4 gives (A(cQ(c)))_i = R(c_i).
- The left side is the sum of a_ij c_j Q(c_j) over weighted j < i with node outside {0, g, h}.

**(f) Sub-case (d1)** (h ∉ {0, y_1, y_2, y_3}, y_3 = (3g − 1)/2) **[PROOF]**. Put Π(t) = t(t − y_1)(t − y_2)(t − y_3).
- Δ_2 and Δ_3 vanish at w_1, w_2, w_3 (51.1(c)). So Δ_φ(w_i) = q_4 Δ_4(w_i) for every cubic φ.
- (CI) at w_3 with φ = (t − 1)(t − g)t gives Δ_4(w_3) = B_3(1 − y_3)²(1 − g)²/16. This is nonzero, which re-proves 51.1's last clause.
- By (d) with four distinct nodes: Δ_4(i) Q(c_i) = κ/Π′(c_i) on 1, w_1, w_2, w_3, with κ = Δ_4(w_3) Q(y_3) Π′(y_3). So Δ_4(w_2) and Δ_4(w_1) are explicit.
- Column w_2 has two unknown entries, a_{w_3,w_2} and a_{11,w_2}, against three equations. With φ = (t − 1)(t − y_3)(t − g):
  **(T1)** Δ_4(w_2) + B_2 ∫_{y_2}^1 (t − 1)(t − y_3)(t − g) dt = 0.
- With φ = (t − 1)Q the same column gives a_{w_3,w_2} = (Δ_4(w_2) + B_2 S(y_2))/(B_3(y_3 − 1)Q(y_3)).
- By (e), a_{w_2,w_1} = R(y_2)/(y_1Q(y_1)) and a_{w_3,w_1} = (R(y_3) − a_{w_3,w_2} y_2 Q(y_2))/(y_1 Q(y_1)).
- Column w_1 with φ = (t − 1)Q:
  **(T2)** Δ_4(w_1) = B_2 a_{w_2,w_1}(y_2 − 1)Q(y_2) + B_3 a_{w_3,w_1}(y_3 − 1)Q(y_3) − B_1 S(y_1).

**(g) Sub-case (d2)** (h = y_3) **[PROOF]**.
- 𝒩 vanishes at w_1 and w_2, so every Δ_φ does.
- Column w_2 gives S(y_2) = 0 (51.1).
- Column w_1 with φ = (t − 1)Q gives B_1 S(y_1) = B_2 a_{w_2,w_1}(y_2 − 1)Q(y_2). With (e):
  **(T3)** B_1 y_1 Q(y_1) S(y_1) = B_2 (y_2 − 1) Q(y_2) R(y_2).

**(h) The reduced systems.** The weights are the interpolatory weights on 0, y_1..y_4, 1. Exactness to degree 8 says that ∏(t − y_i) is orthogonal to quadratics for the weight t(1 − t).
- **(d1).** The orthogonality with roots g and (3g − 1)/2 is one univariate P(g) = 0 of degree at most 6, a 3 × 3 Hankel determinant. The other two roots are y_1, y_2, in either order. (c) then gives h = y_1(4g − 3y_1)/(6g − 4y_1). What remains is (T1), (T2).
- **(d2).** R(y_1) = 0 and S(y_2) = 0 are linear in s = g + h, p = gh:
  s = (1 + 2y_2 + 3y_2² − 3y_1²)/(2(1 + 2y_2 − 2y_1)), p = (4sy_1 − 3y_1²)/6.
  The one degenerate point is (y_1, y_2) = (3/4, 1/4). The three orthogonality conditions are then three equations in (y_1, y_2), and (T3) is a fourth.

**Where 12 stages is used.** In dim 𝒩 = 3 (through 51.1), in Butcher's bound for (a), and in the count of six weighted stages.

### 3.2 Synthesis G: what is established (with D(1) unless said)

1. Theorem S and Corollary 1; Theorem D. Second reader.
2. Theorem 13A: dim D_2, D_3, D_4 = 1, 2, 3 and dim 𝒩 = 3; in general dim D_4 ≤ s − 9. Two hand proofs.
3. Theorem 42B: dim span(Δ_2, cΔ_2, Δ_2A) ≥ 2 and dim D_5 ≤ s − 7. At 12 stages (dim D_5, π_5, n_5) ∈ {(4,0,2), (4,1,3), (5,1,2)}.
4. Theorem 8E, Lemma 14.1 and Lemma 49.1 hold without D(1).
5. Structure by m:
   - m = 1 is shape (α3), with c_4 = 2c_3 and dim D_5 = 5;
   - m = 2 has D_4 = span(τ_a, τ_b, τ²) on T ⊇ {2,3,4,5};
   - m ≥ 3 has {2,3,4} ⊂ T with distinct nodes, 5 or 6 in T, and τ = Q(c) on T.
6. Tools: node-group rules 32.1 and 33A; column lemma 13.1; second-node lemma (23); two-column lemma 45.1; pair lock 50.2; seven-node lock (40A); kernel identity (35).
7. Closed chains:
   - rows M = 2: 15A → 21A;
   - row M = 1, z = 0: 24A → 32A → 40A, with Scripts AD–AF;
   - L-α: 34A → 42A;
   - L-W4: 43 → 44 for z = 4; 45 → 50A for z = 5; 48B for part of z = 6.

### 3.3 Synthesis G: open leaves, reduced systems, counts

- **(X1-67)** (L-α; stages 6 and 7 share a node y). Two equations in (u, y): K_3(y, 2u) = 0 and 8u⁴D(y) = D(2u)y²(3y² − 15uy + 20u²). Finitely many points; Script BC lists them. The b-side after that is overdetermined.
- **L-W4, z = 6, b_1 ≠ 0.**
  - T = Z, m ≥ 3, six τ-nodes: 5 equations in 4 nodes (Script AZ).
  - T = Z, m = 2: 51.1 and 52.1, with 7 against 5 in (d1) and 6 against 4 in (d2) (Script BD).
  - A zero-weight stage off T: open, no count.
- **L-W4, b_1 = 0** (z ≤ 7). Five weighted node values become possible. The transfer of 44–50 has not been examined. No count.
- **L-α3Z** (m = 1 with zero weights). No count.
  - M = 0, dim W_4 = 2: |Z′| ≤ 2. For |Z′| = 2, either (c − γ)Δ_2 = κ·b∘η, or N_5 = span(μ, cμ) on two node values.
  - M = 0, dim W_4 = 1: |Z′| ∈ {3, 4}. M = 0, W_4 = 0: 4 ≤ |Z′| ≤ 6.
  - M = 1, z = 1: leaf (P) with b_1 = 0.
  - M = 1, z ≥ 2: Z′ is two of {3, 4, f}, or contains {3, 4, f} with |Z′| ≤ 4.
  - Common to all: N_5 = span(Δ_2, cΔ_2, Δ_2A) ∋ b∘1_T, b∘η; (dim D_5, π_5, n_5) = (5, 1, 2); the rows obey (E1), (E2), (T6), 29B.
- **L-L2** (M = 1, m = 2, z = 2): five distinct τ-values on S, six weighted nodes, stages 10, 11 ∈ S, N_5 = span(b∘τ, b∘τ²), second node (3γ − 1)/2.
- **L-K** (M = 1, m = 2): one cancelling pair; z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}.
- **L-M1m3** (M = 1, m ≥ 3, z ≥ 2): S is one cancelling pair in N_6 (12 ∉ S, z ≥ 3), or |S| ≤ 3 with 12 ∈ S.
- **L-F** (Δ_1 ≠ 0).
  - Δ_1 on at least three node values: m ≥ 2, dim D_3..D_5 = 2, 3, 4, N_5 = span(c^mΔ_1), cD(c) ∈ D_5.
  - Otherwise Δ_1 sits on at most two node values with zero node sums. This is forced in rows M = 0, z ≤ 3 and M = 1, z = 0.

For the leaves marked "no count", and for L-L2, L-K, L-M1m3 and L-F, I give no count of unknowns against equations rather than invent one. No surviving leaf has a candidate structure, so there is no 12-stage ansatz to propose beyond these reduced systems.

### 3.4 Synthesis G: ledger, reading order, scripts, picture

**Ledger.**
- External and unchecked: Fang's Theorems 1, 2, 4 and the excluded rows; Butcher's bound.
- Second reader: Theorem S, Corollary 1, Theorem D.
- Algebra machine-checked (Appendix 4): sessions 3–33; (P2) empty; T(u) of L-α.
- Hand proofs read once by the same model: 13A, the M = 2 chain, 27B–32A, and all of sessions 34–52.

**Reading order for a referee.**
1. 13A (session 17's form) and 42B.
2. The M = 2 chain.
3. 27A → 32A → 40A, with the kernel identity.
4. 34A → 42A.
5. 43 → 44A; 45.1; 46 → 47A; 48A; 50.1 → 50A; 51.1 → 52.1.
6. 49.1.

**Script order.**
1. Deciding: BC (or AN), AY, AZ, BD.
2. Checks of closed leaves: AP, AJ, AK, AQ, AV, BB, AX, then the other scripts of sessions 36–49.
3. BA: harness on the stored tableaux.

**Picture.**
- Under D(1), a 12-stage method has the flag 1, 2, 3 and dim D_5 ≤ 5, one below every known 13-stage method at each level.
- Empty:
  - the Khashin-like row, up to one finite residual;
  - Fang's Theorem 4 row;
  - both rows M = 2;
  - Corollary 2's case;
  - L-W4 for z = 4 and for z = 5 with b_1 ≠ 0.
- The mechanism was the same each time. 𝒩 is three-dimensional and is forced onto pair differences or node measures. The column identities at the top stages then contradict a quadrature count or the independence of point and integral functionals on cubics.
- Open under D(1):
  - four finite checks;
  - L-W4 with a zero-weight stage off T or with b_1 = 0;
  - L-α3Z;
  - the three small M = 1 leaves.
- Without D(1), only Theorem D's row is closed.
- **[CONJECTURE]** The finite checks come out empty. If a 12-stage method with D(1) exists, this analysis leaves room for it only in L-W4 with z ≥ 6 or b_1 = 0, in L-α3Z, or in the small M = 1 leaves.

## 4. Computations to run

**Script BD.** [NEEDS COMPUTATION]

*Purpose.* Decide the two finite systems of 3.1(h).
- Part A checks the identities used: the first-row determinant, the closed forms of R and S, and the value of Δ_4(w_3).
- Part B lists the node sets of (d1) from the exact polynomial P(g), and evaluates (T1), (T2) at 50 digits.
- Part C eliminates (d2) exactly (resultants and a gcd), and evaluates (T3) on any survivor.

*Confirming outcome.*
- All A-lines PASS, and every "B-chk" line PASS. The B-chk line tests the automatic identity Δ_4(w_3) = −B_3 S(y_3), which anchors the sign conventions.
- "RESULT (d1): 0 survivors" and "RESULT (d2): 0 survivors". Then the sub-leaf z = 6, b_1 ≠ 0, m = 2, T = Z is empty, given 51.1 and 52.1.
- A (T1) or (T2) value far from zero at 50 digits is decisive.

*Refuting outcome.*
- A FAIL in A1–A4 refutes an identity of 3.1.
- A survivor is an explicit node set (g, h, y_1..y_4 and the weights). It is a candidate for the next test (rows w_1..w_3 and the τ-values), not a method.
- If a resultant in Part C is identically zero, the script prints the common factor, and (d2) needs a hand look.

*Not checked.* The arguments of 51.1 and 52.1.

*Expected time.* Under two minutes.

```python
import sympy as sp
import mpmath as mp
mp.mp.dps = 50
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
tiny = mp.mpf(10)**(-20)
t, g, h, y, y1, y2, s, p, e, sd = sp.symbols('t g h y y1 y2 s p e sd')
Rat = sp.Rational

# ---------- A: identities of 3.1
M = sp.Matrix([[g, h, y**2/2], [g**2, h**2, y**3/3], [g**3, h**3, y**4/4]])
check('A1 first-row determinant',
      sp.expand(M.det() - g*h*(h - g)*y**2*(3*y**2 - 4*(g + h)*y + 6*g*h)/12) == 0)
check('A2 R(y) closed form',
      sp.expand(sp.integrate(sp.expand(t*(t - g)*(t - h)), (t, 0, y))
                - y**2*(3*y**2 - 4*(g + h)*y + 6*g*h)/12) == 0)
check('A3 S(y) closed form',
      sp.expand(sp.integrate(sp.expand((t - 1)*(t**2 - s*t + p)), (t, y, 1))
                + (1 - y)**2*((1 + 2*y + 3*y**2) - 2*s*(1 + 2*y) + 6*p)/12) == 0)
y3 = (3*g - 1)/2
check('A4 int_{y3}^1 (t-1)(t-g)(t-e) = -(1-y3)^2 (1-g)^2/16 for every e',
      sp.expand(sp.integrate(sp.expand((t - 1)*(t - g)*(t - e)), (t, y3, 1))
                + (1 - y3)**2*(1 - g)**2/16) == 0)

def Rr(x, gg, hh):
    return x**2*(3*x**2 - 4*(gg + hh)*x + 6*gg*hh)/12
def Ss(x, s_, p_):
    return -(1 - x)**2*((1 + 2*x + 3*x**2) - 2*s_*(1 + 2*x) + 6*p_)/12
def weights(x):
    n = len(x)
    V = mp.matrix(n, n); rhs = mp.matrix(n, 1)
    for k in range(n):
        rhs[k] = mp.mpf(1)/(k + 1)
        for i in range(n):
            V[k, i] = mp.mpf(1) if k == 0 else x[i]**k
    return mp.lu_solve(V, rhs)
def distinct(x):
    return all(abs(x[i] - x[j]) > tiny for i in range(len(x)) for j in range(i))
def quad_res(x, b):
    return max(abs(sum(b[i]*x[i]**k for i in range(len(x))) - mp.mpf(1)/(k + 1))
               for k in (6, 7, 8))
def realroots(poly_expr, var):
    out = []
    for f, mult in sp.factor_list(poly_expr, var)[1]:
        pf = sp.Poly(f, var)
        print('  factor of degree', pf.degree(), 'multiplicity', mult, ':',
              f if pf.degree() <= 6 else '(long)', flush=True)
        for r in set(sp.real_roots(pf)):
            out.append(mp.mpf(str(sp.N(r, 45))))
    return sorted(out)

# ---------- B: sub-case (d1)
print('--- Part B: (d1)', flush=True)
Kq = sp.expand((t - g)*(t - y3))
m = {j: sp.integrate(sp.expand(t**j*(1 - t)*Kq), (t, 0, 1)) for j in range(1, 6)}
Hm = sp.Matrix([[m[3], m[2], m[1]], [m[4], m[3], m[2]], [m[5], m[4], m[3]]])
Pg = sp.Poly(sp.numer(sp.together(sp.expand(Hm.det()))), g)
check('B0 P(g) is not identically zero', not Pg.is_zero)
print('P(g) has degree', Pg.degree(), flush=True)
mf = {j: sp.lambdify(g, m[j], 'mpmath') for j in m}
surv1 = 0
for g0 in (realroots(Pg.as_expr(), g) if not Pg.is_zero else []):
    mm = {j: mf[j](g0) for j in mf}
    det = mm[1]*mm[3] - mm[2]**2
    if abs(det) < tiny:
        print('g = %s : degenerate 2x2 system, look by hand' % mp.nstr(g0, 15), flush=True)
        continue
    sig = (mm[1]*mm[4] - mm[2]*mm[3])/det
    pi_ = (mm[2]*mm[4] - mm[3]**2)/det
    disc = sig**2 - 4*pi_
    if disc < tiny:
        print('g = %s : y1, y2 not real and distinct' % mp.nstr(g0, 15), flush=True)
        continue
    r1 = (sig + mp.sqrt(disc))/2; r2 = (sig - mp.sqrt(disc))/2
    y3n = (3*g0 - 1)/2
    for (a1, a2) in ((r1, r2), (r2, r1)):
        tag = 'g = %s  y1 = %s  y2 = %s  y3 = %s' % (
            mp.nstr(g0, 12), mp.nstr(a1, 12), mp.nstr(a2, 12), mp.nstr(y3n, 12))
        x = [mp.mpf(0), a1, a2, y3n, g0, mp.mpf(1)]
        if not distinct(x):
            print(tag + '  (excluded: nodes coincide)', flush=True); continue
        if abs(6*g0 - 4*a1) < tiny:
            print(tag + '  (excluded: no h)', flush=True); continue
        h0 = a1*(4*g0 - 3*a1)/(6*g0 - 4*a1)
        if min(abs(h0 - v) for v in (0, a1, a2, y3n, g0)) < tiny:
            print(tag + '  h = %s (excluded: h is a lower weighted node or g)'
                  % mp.nstr(h0, 12), flush=True); continue
        b = weights(x)
        if min(abs(b[i]) for i in range(6)) < tiny:
            print(tag + '  (excluded: a zero weight)', flush=True); continue
        B1, B2, B3 = b[1], b[2], b[3]
        Q = lambda v: (v - g0)*(v - h0)
        z = [mp.mpf(0), a1, a2, y3n]
        dP = lambda i: mp.fprod(z[i] - z[j] for j in range(4) if j != i)
        kap = B3*(1 - y3n)**2*(1 - g0)**2/16*Q(y3n)*dP(3)
        D4 = lambda i: kap/(Q(z[i])*dP(i))
        sQ, pQ = g0 + h0, g0*h0
        chk = D4(3) + B3*Ss(y3n, sQ, pQ)
        check('B-chk Delta_4(w_3) = -B_3 S(y_3) at ' + tag,
              abs(chk) < mp.mpf(10)**(-30)*(abs(D4(3)) + 1))
        I2 = Ss(a2, y3n + g0, y3n*g0)
        T1 = D4(2) + B2*I2
        T1rel = T1/(abs(D4(2)) + abs(B2*I2))
        a32 = (D4(2) + B2*Ss(a2, sQ, pQ))/(B3*(y3n - 1)*Q(y3n))
        a21 = Rr(a2, g0, h0)/(a1*Q(a1))
        a31 = (Rr(y3n, g0, h0) - a32*a2*Q(a2))/(a1*Q(a1))
        rhs = (B2*a21*(a2 - 1)*Q(a2) + B3*a31*(y3n - 1)*Q(y3n)
               - B1*Ss(a1, sQ, pQ))
        T2rel = (D4(1) - rhs)/(abs(D4(1)) + abs(rhs))
        s_ok = abs(T1rel) < mp.mpf(10)**(-25) and abs(T2rel) < mp.mpf(10)**(-25)
        surv1 += int(s_ok)
        print(tag + '  h = %s  quad.res = %s  T1 = %s  T2 = %s  weights = %s  %s' % (
            mp.nstr(h0, 12), mp.nstr(quad_res(x, b), 3), mp.nstr(T1rel, 8),
            mp.nstr(T2rel, 8), [mp.nstr(b[i], 6) for i in range(6)],
            'SURVIVES' if s_ok else 'fails'), flush=True)
print('RESULT (d1): %d survivors' % surv1, flush=True)

# ---------- C: sub-case (d2)
print('--- Part C: (d2)', flush=True)
Osym = [sp.expand(sp.integrate(sp.expand(t**(k + 1)*(1 - t)*(t - y1)*(t - y2)
                                         *(t**2 - s*t + p)), (t, 0, 1)))
        for k in range(3)]
den = 2*(1 + 2*y2 - 2*y1)
sC = (1 + 2*y2 + 3*y2**2 - 3*y1**2)/den
pC = (4*sC*y1 - 3*y1**2)/6
N = [sp.expand(sp.numer(sp.together(o.subs({s: sC, p: pC})))) for o in Osym]
r01 = sp.Poly(sp.resultant(N[0], N[1], y2), y1)
r02 = sp.Poly(sp.resultant(N[0], N[2], y2), y1)
surv2 = 0
if r01.is_zero or r02.is_zero:
    print('a resultant vanishes identically; gcd(N0,N1,N2) =',
          sp.factor(sp.gcd(sp.gcd(N[0], N[1]), N[2])), flush=True)
    check('C0 resultants not identically zero', False)
else:
    check('C0 resultants not identically zero', True)
    Gc = sp.gcd(r01, r02)
    print('degrees of the resultants:', r01.degree(), r02.degree(),
          ' degree of their gcd:', Gc.degree(), flush=True)
    Nf = [sp.lambdify((y1, y2), n, 'mpmath') for n in N]
    c0 = [sp.lambdify(y1, c, 'mpmath') for c in sp.Poly(N[0], y2).all_coeffs()]
    roots1 = realroots(Gc.as_expr(), y1) if Gc.degree() > 0 else []
    for u0 in roots1:
        cs = [c(u0) for c in c0]
        big = max(abs(c) for c in cs)
        if big < tiny:
            print('y1 = %s : N0 vanishes identically in y2, look by hand'
                  % mp.nstr(u0, 15), flush=True)
            continue
        while len(cs) > 1 and abs(cs[0]) < tiny*big:
            cs = cs[1:]
        if len(cs) < 2:
            continue
        try:
            rts = mp.polyroots(cs, maxsteps=500, extraprec=300)
        except Exception as ex:
            print('y1 = %s : polyroots failed (%s)' % (mp.nstr(u0, 15), ex), flush=True)
            continue
        for yr in rts:
            if abs(mp.im(yr)) > mp.mpf(10)**(-25):
                continue
            v0 = mp.re(yr)
            scale = (1 + abs(u0) + abs(v0))**12
            if max(abs(Nf[1](u0, v0)), abs(Nf[2](u0, v0))) > mp.mpf(10)**(-20)*scale:
                continue
            dn = 2*(1 + 2*v0 - 2*u0)
            tag = 'y1 = %s  y2 = %s' % (mp.nstr(u0, 12), mp.nstr(v0, 12))
            if abs(dn) < tiny:
                print(tag + '  (degenerate denominator; see the last check)', flush=True)
                continue
            s0 = (1 + 2*v0 + 3*v0**2 - 3*u0**2)/dn
            p0 = (4*s0*u0 - 3*u0**2)/6
            dq = s0**2 - 4*p0
            if dq < tiny:
                print(tag + '  (excluded: g, h not real and distinct)', flush=True)
                continue
            g0 = (s0 + mp.sqrt(dq))/2; h0 = (s0 - mp.sqrt(dq))/2
            x = [mp.mpf(0), u0, v0, h0, g0, mp.mpf(1)]
            if not distinct(x):
                print(tag + '  g, h = %s, %s (excluded: nodes coincide)'
                      % (mp.nstr(g0, 12), mp.nstr(h0, 12)), flush=True)
                continue
            b = weights(x)
            Q = lambda w: (w - g0)*(w - h0)
            lhs = b[1]*u0*Q(u0)*Ss(u0, s0, p0)
            rhs = b[2]*(v0 - 1)*Q(v0)*Rr(v0, g0, h0)
            T3rel = (lhs - rhs)/(abs(lhs) + abs(rhs))
            s_ok = (abs(T3rel) < mp.mpf(10)**(-25)
                    and min(abs(b[i]) for i in range(6)) > tiny)
            surv2 += int(s_ok)
            print(tag + '  g, h = %s, %s  quad.res = %s  T3 = %s  weights = %s  %s' % (
                mp.nstr(g0, 12), mp.nstr(h0, 12), mp.nstr(quad_res(x, b), 3),
                mp.nstr(T3rel, 8), [mp.nstr(b[i], 6) for i in range(6)],
                'SURVIVES' if s_ok else 'fails'), flush=True)
# the degenerate point (y1, y2) = (3/4, 1/4), where p = s/2 - 9/32
Od = [sp.expand(o.subs({y1: Rat(3, 4), y2: Rat(1, 4)}).subs({p: sd/2 - Rat(9, 32), s: sd}))
      for o in Osym]
sol = sp.solve(Od[0], sd)
deg_sol = [v for v in sol if all(sp.simplify(o.subs(sd, v)) == 0 for o in Od[1:])]
if all(o == 0 for o in Od):
    print('degenerate point: all three conditions vanish identically, look by hand', flush=True)
    surv2 += 1
elif deg_sol:
    print('degenerate point (3/4, 1/4): solvable with s =', deg_sol, ' look by hand', flush=True)
    surv2 += 1
else:
    print('degenerate point (3/4, 1/4): no solution', flush=True)
print('RESULT (d2): %d survivors' % surv2, flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output of BD, and the outputs of the pending scripts in the order of 3.4: BC (or AN), AY, AZ, then AP, AJ, AK, AQ, AV, BB, AX, then the rest of sessions 36–49, then BA.


---

<!-- session 53, 2026-12-10 18:56, 12 min -->

## 1. STATE

**Headline.** Nothing was run. One new hand proof, **Theorem 53A: the row M = 1, z = 1 is empty under D(1)**. It has not been read by anyone and rests on cited results of sessions 13–49 that I could see only as statements. Session 52's Proposition 52.1 was refereed and stands. The synthesis G of session 52 (its 3.2–3.4) stands with the amendments in 3.4 below.

**How 53A goes.** With b_1 = 0 the quadrature has no node at 0, and this forces the twin node onto a right-Radau node:
- N_4 = b∘D_4 ⊕ ℝκ_4 gives |T| = 2 directly.
- The twin functional gives D(1 − 2u) = 0.
- If all node sums of b∘q vanish, then also D(1 − u) = 0.
- If not, the seven-node lock gives q = Q(c) with (t − 2u)Q ∝ D(1 − t), and rows 3, 6, 7 with (T6) give Φ(1 − 2u) = 0 for an explicit rational quartic Φ.
- 126·D is Eisenstein at 5, hence irreducible over ℚ. So each alternative would force a polynomial identity, which fails at one point.

**Master table** (12 stages, order 9, D(1) unless said; T = supp τ, m = node values on T).

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D (second reader; algebra run) |
| M = 0, z = 1, repeated node (L-α) | **empty: proof**, except finite residual (X1-67) | 34A–42A (hand); Script BC or AN |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 26A, 27A, 31A, 42B, 49 |
| L-W4, z = 4 | **empty: proof** | 44A, 44B |
| L-W4, z = 5, b_1 ≠ 0 | **empty: proof**; (W5-a) needs Script AY | 45A, 45B, 47A, 48A, 50A |
| L-W4, z = 6, b_1 ≠ 0, T = Z | m ≥ 3: Script AZ (5 equations, 4 nodes); m = 2: Script BD ((d1) 7 against 5, (d2) 6 against 4) | 48B, 51.1, 52.1 |
| L-W4, z = 6 with a zero-weight stage off T; b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0 | **empty: proof + exact computation** | 27A–32A, 40A; AD–AF (run) |
| M = 1, z = 1 | **empty: proof (new, 53A; hand, unread)** | 53A; cited inputs C1–C7 of 3.1 |
| M = 1, z ≥ 2, m = 1 | open: framed | 49C |
| M = 1, m = 2 | **empty** except L-L2 (z = 2), L-K (z = 3, 4; z = 5 with b_1 ∈ {0, 1/25}) | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; only Theorem D's row is empty | 30F, 31D |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **Proposition 52.1 [CHECKED]**, items (a)–(g). No error.
- **Theorem 53A [PROOF, given C1–C7].** No 12-stage method of order 9 with D(1) has M = 1 and exactly one zero weight.
- Inside it, each **[PROOF]**:
  - (i) |T| = 2, without a node-group argument;
  - (ii) D(1 − 2u) = 0 whenever b_1 = 0 in this shape;
  - (iii) 126·D is Eisenstein at 5;
  - (iv) Φ(ξ) = D(1−ξ) + (1−ξ)D′(1−ξ) + 5(1−ξ)D′(ξ) has no common root with D;
  - (v) D(ξ) and D(2ξ − 1) have no common root.
- Script BE re-checks the algebra of (ii)–(v) exactly and evaluates the final test at 50 digits.

**Resting on.**
- Sessions 34–53 are hand proofs. Sessions 34–52 were each read once by the following session (the same model); 53A is unread. None of their scripts has been run.
- 53A cites 13A, 20B/22A, 24A/26A/27A, 31.1, 42B, 49C and the row statements 7A/7B/8C/28C/38. I re-derived what the proof uses beyond these. I did not re-derive 49C ("the zero weight is b_1"), nor the row statements themselves; their algebra was run in Scripts H and I for T = {2}.
- Deciding scripts still pending: BC or AN (X1-67), AY (W5-a), AZ and BD (L-W4, z = 6).
- Fang's Theorems 1, 2, 4 are unchecked.

**Agenda.**
- R, A, B, C, D: settled.
- D2: L-α is (X1-67) alone.
- E: in progress, as in the table.
- F: unchanged.
- G: settled (session 52's text with 3.4 here).

**Where a next session should start.**
1. Referee 53A, steps 3, 5 and 9 first, and re-derive 49C.
2. Carry 53A's two tools to the neighbouring sub-leaves. For M = 0 with Z = {1, 2} (shape (α) with b_1 = 0), run the twin functional with n ∈ 𝒩 = span(c^kΔ_2); the term n_1 r(0) must be controlled. For M = 1, z ≥ 2, m = 1, step 3 gives |T ∩ J| = 2 whenever stages 3, 4 are weighted.
3. Reissue the table when script outputs arrive.

```json
{"session": 53, "item": "E+G",
 "verdict": "Row M = 1, z = 1 (leaf (P) with b_1 = 0) is empty under D(1): Theorem 53A, hand proof given the cited (alpha3) data, 31.1, 42B, 49C and the row statements 7A/7B/8C. With b_1 = 0: N_4 = b*D_4 + R kappa_4 forces |supp tau| = 2; the twin functional forces D(1-2u) = 0 (2u a right-Radau node); if all node sums of b*q vanish then also D(1-u) = 0; otherwise the seven-node lock gives q = Q(c) with (t-2u)Q ~ D(1-t), and rows 3, 6, 7 with (T6) give Phi(1-2u) = 0, Phi = D(1-x) + (1-x)D'(1-x) + 5(1-x)D'(x). 126 D is Eisenstein at 5, so each alternative would force a polynomial identity that fails at x = 1. Session 52 refereed: Proposition 52.1 stands. Synthesis G of session 52 stands with this amendment. Open under D(1): (X1-67), L-W4 (z = 6 remainder, b_1 = 0), L-alpha3Z, L-L2, L-K, L-M1m3; without D(1): L-F. No 12-stage candidate. Nothing run; one exact script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: L-alpha reduced to (X1-67) only (Scripts AN, BC pending)", "E": "in progress: rows M = 1 with z = 0 and z = 1 empty (40A, 53A); L-W4 empty for z = 4 and for z = 5 with b_1 != 0 (AY pending); z = 6 with supp tau = Z reduced to finite checks (AZ, BD pending); L-W4 with a zero-weight stage off supp tau or b_1 = 0, L-alpha3Z (M = 0 with m = 1; M = 1, z >= 2), L-K, L-L2, L-M1m3 open", "F": "in progress: 30F, 31D, 49.1", "G": "settled: session 52's 3.2-3.4 with session 53's table and 3.4"},
 "next": "R: referee Theorem 53A and re-derive 49C; then E: transfer the b_1 = 0 twin functional to M = 0 with Z = {1,2}",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 52.1 [CHECKED].** Setting: L-W4, z = 6, b_1 ≠ 0, m = 2, T = Z on nodes g ≠ h; weighted stages 1, w_1..w_4, 12; y_4 = g.

- **(a)** D(1) at column 11 reads b_12 a_{12,11} = b_11(1 − c_11). If b_11 = 0, stage 11 is unused and can be deleted, against Butcher. ✓
- **(b)** N_5 ∩ 𝒩 has dimension 2 and restricts injectively into Λ_g ⊕ Λ_h, of dimension (|T_g| − 2) + (|T_h| − 2) = 2, so onto. The zero node sum of Δ_2 at g, with Δ_2(11) ≠ 0, gives a λ ∈ Λ_g with nonzero sum. So 1 ∉ span(τ, τ²) on T_g, hence three τ-values there. ✓
- **(c)** I recomputed the determinant: (h − g)·gh·[y⁴/4 − (g + h)y³/3 + gh y²/2]. This is gh(h − g)R(y). For g = 0 the three equations give h = 2y/3 and h = 3y/4, so y = 0. ✓
- **(d), (e)** c^kQ(c) ∈ E_4 vanishes on T and at stage 11; stage order 4 gives A(cQ(c)) = R(c) on weighted stages. ✓
- **(f)** With s = 1 − t, G = 1 − g, E = 1 − e, w = 1 − y:
  ∫_y^1 (t−1)(t−g)(t−e) dt = −[GE w²/2 − (G+E)w³/3 + w⁴/4].
  This is free of E exactly when w = 3G/2, that is y = (3g − 1)/2, and then equals −w²G²/16. So Δ_4(w_3) = B_3(1 − y_3)²(1 − g)²/16. ✓
  (T1) and (T2) follow from (CI) with monic cubics vanishing at 1 and g, since Δ_2 and Δ_3 vanish at w_1, w_2, w_3. ✓
- **(g)** In (d2), Q(y_3) = 0 removes a_{w_3,w_2} from column w_2, giving S(y_2) = 0. Column w_1 with (e) gives (T3). ✓

**Script BD.** I read it and found no defect. Its B-chk line anchors the sign of Δ_4.

## 3. Work

### 3.1 Setting and cited inputs

12 stages, order 9, D(1), c_12 = 1, no two equal rows, M = 1, z = 1. Cited, not re-derived here:

- **C1** (13A): dim N_4 = 4, dim 𝒩 = 3, dim D_4 = 3.
- **C2** (20B, 22A): m = 1.
- **C3** (24A, 26A, 27A): shape (α3).
  - T = supp τ sits on node a = c_2 ≠ 1, and τ is constant on T. Stages 3, 4 ∉ T. u = c_3 ≠ 0, c_4 = 2u.
  - With q = Aτ and Y = −(2/a)q: Y_3 = u²/2 and Y_4 = −2u².
  - D_3 = span(1_T, q), D_4 = span(1_T, q, cq).
  - Stage 5 is the twin of stage 4 (c_5 = 2u, one parameter Y_5, and Y_5 = Y_4 only if rows 4 and 5 are equal) or lies in T.
- **C4** (31.1): the first stage off T with node outside {0, u, 2u} has q ≠ 0.
- **C5** (42B): n_5 = dim N_5 = 2 and c·D(c) ∈ D_5.
- **C6** (49C): the zero weight is b_1.
- **C7** (7A, 7B, 8C, 28C, 38; algebra run in Scripts H, I): rows only. Let stages 5, 6, 7 ∉ T, c_6 ∉ {u, 2u}, c_7 ∉ {u, 2u, c_6}, and dim D_5 = 5 with cD(c) ∈ D_5.
  - A stage 6 or 7 at node 0 is a zero row.
  - Otherwise Y_6 = P(c_6) and Y_7 = P(c_7), with P(t) = −t²(t − 2u)/(2u).
  - (T6) holds: D(0)(1 − τ̂/c_6)(1 − τ̂/c_7) = (tD)′(τ̂), with τ̂ = 2u.

Notation: μ = b∘q; κ_4 = b∘K(c) − e_1, K = 630D; L_k = shifted Legendre polynomials.

### 3.2 Theorem 53A

**Theorem 53A [PROOF, given C1–C7].** No such method exists.

**Step 1 (order conditions).** All stages 2..12 are weighted and 1 ∉ T. From b·τ = 0, b·(τ∘q) = 0, b·(τ∘q²) = 0 (degrees 2, 5, 8):

Σ_T b = Σ_T bq = Σ_T bq² = 0.

**Step 2 (N_4 and N_5).**
- b∘D_4 ⊂ N_4 has dimension 3. κ_4 ∈ N_4, because ∫K p = p(0) for deg p ≤ 4 (D ⊥ tP_3 and ∫D = 1/630). κ_4(1) = −1, while b∘D_4 vanishes at stage 1. So **N_4 = b∘D_4 ⊕ ℝκ_4**.
- b∘1_T and μ lie in N_5 and are independent (stage 3). By C5, **N_5 = span(b∘1_T, μ)**.

**Step 3 (|T| = 2).**
- Let λ be a row on T with Σλ = Σλq = 0. It kills P_4(c), 1_T, q and cq, hence E_4 = P_4(c) + D_4. So λ ∈ N_4.
- Its entry at stage 1 is 0, so λ = b∘w with w = γ1_T + f(c)q, deg f ≤ 1, and w vanishes off T. Stages 3 and 4 give f(u) = f(2u) = 0, so f = 0 and λ ∈ ℝ·b∘1_T.
- Such rows form a space of dimension at least |T| − 2, so |T| ≤ 3.
- If |T| = 3: two T-stages with equal q would give λ = e_i − e_{i′} ∈ ℝ·b∘1_T, which is false on three stages. So the q-values are distinct, and Step 1 (Vandermonde) gives b = 0 on T. Contradiction.
- So **T = {2, k}, b_k = −b_2, q_2 = q_k = 0**.

**Step 4 (Δ_2).**
- Δ_2 ∈ N_6 ⊂ N_5, so Δ_2 = αb∘1_T + βμ.
- (c − a)Δ_2 = β(c − a)μ ∈ N_5, and it vanishes on T. If β ≠ 0, then (c − a − γ″)μ = 0, which puts μ on one node value. But μ_3 and μ_4 are nonzero at u ≠ 2u. So β = 0 and α ≠ 0.
- At the last stage ℓ with c_ℓ ≠ 1 the column identity gives Δ_2(ℓ) = b_ℓ(1 − c_ℓ)²/2 ≠ 0. So ℓ = k: **all stages above k have node 1**.

**Step 5 (q above k).**
- Δ_2A = αb_k(a_k − a_2) ∈ N_5, where a_i is row i of A. Write it as α′b∘1_T + yμ.
- The entry at stage k gives α′ = 0. y = 0 would make rows k and 2 equal. The entries above k then give **q_j = 0 for j > k**.
- Hence b∘D_4 vanishes at stage 12, and **𝒩 = b∘D_4**.

**Step 6 (the twin).** If 5 ∈ T then k = 5, and the weighted stages off T have nodes in {u, 2u, 1}. Three nodes carrying weight cannot be exact to degree 8. So by C3 stage 5 is the twin, and δ := q_5 − q_4 ≠ 0.

**Step 7 (twin functional: D(1 − 2u) = 0).**
- Λ = q_5e_4 − q_4e_5 kills D_4. On stages 2..12 the rows killing D_4 form a space of dimension 8. It contains b∘U(c) (deg U ≤ 4) and 𝒩. These are independent: b∘U(c) + n = 0 applied to c^j gives ∫Ut^j = 0 for j ≤ 4, so U = 0.
- So Λ = b∘(U(c) + γ1_T + f(c)q) on stages 2..12.
- Apply to r(c), deg r ≤ 4. Since b_1 = 0 and n_1 = 0:
  **(∗) ∫_0^1 U r = δ·r(2u).**
- Stage 12 gives U(1) = 0, so U = (1 − t)V with deg V ≤ 3. r = 1 gives ∫U = δ ≠ 0.
- With r = (t − 2u)p, deg p ≤ 3: F = (1 − t)(t − 2u)V is a quintic orthogonal to P_3, so F = αL_4 + βL_5. F(1) = 0 gives F = β(L_5 − L_4) = 252β(t − 1)D(1 − t), from tD = (L_5 + L_4)/252 reflected.
- Hence **(t − 2u)V = −252β·D(1 − t), β ≠ 0, and D(1 − 2u) = 0**. In particular 2u ≠ 1 and u ≠ 1.
- At every stage i ≥ 2 off T other than 4, 5:
  **(∗∗) U(c_i) + f(c_i)q_i = 0.**

**Step 8 (dichotomy).** μ lives on stages 3..k−1, which have at most seven node values, and it kills P_5(c). So either all node sums of μ vanish (case Z), or exactly seven node values carry nonzero sums (case N).

**Step 9, case Z.**
- Stage 3 has μ_3 ≠ 0, so another stage i′ off T has node u and q_{i′} ≠ 0.
- By (∗∗), f(u)(q_3 − q_{i′}) = 0.
- Suppose q_{i′} = q_3. Then e_3 − e_{i′} kills E_4 and lies in 𝒩 = b∘D_4, so it equals b∘(f̂(c)q) with f̂(2u) = 0 and f̂(u) ≠ 0. Then q = 0 at every other stage off T with node ≠ 2u. Stage 12 has node 1 ∉ {0, u, 2u}, so C4 provides such a stage with q ≠ 0. Contradiction.
- So f(u) = 0, U(u) = 0, V(u) = 0, that is D(1 − u) = 0.
- With ξ = 1 − u: D(ξ) = 0 and D(2ξ − 1) = 0. By 3.3 this would force D(2ξ − 1) = 16D(ξ) identically. At ξ = 1 that reads D(1) = 16D(1), false. **Case Z is empty.**

**Step 10, case N.**
- Now k = 11, and u, 2u, c_6, …, c_10 are pairwise distinct. The node sums of μ are λ/Π′(x) with λ ≠ 0 (Π over the seven nodes). So q_i ≠ 0 on I = {3, 6, …, 10}.
- σ = μ∘q kills P_2(c), because b·(q²c^j) = 0 for j ≤ 2. Its node sums are κ(x)/Π′(x) with deg κ ≤ 3. So **q_i = Q(c_i) on I, with Q = κ/λ a cubic**.
- For deg r ≤ 5: b·(Q(c)r(c)) = ∫Qr (here b_1 = 0) and μ·r(c) = 0. Subtract. The terms of I vanish, T contributes (b_2 + b_11)Q(a)r(a) = 0, and
  ∫Qr = ω·r(2u) + b_12Q(1)·r(1).
- As in step 7, **(t − 2u)Q = c_0·D(1 − t) with c_0 ≠ 0**.
- By C7, c_6 and c_7 are nonzero (a zero row has q = 0), and Q = −(a/2)P at u, c_6, c_7. So
  Q + (a/2)P = γ(t − u)(t − c_6)(t − c_7).
- P vanishes at 0 and at 2u. So Q(0) = −γu c_6c_7 and Q(2u) = γu(2u − c_6)(2u − c_7), and
  (1 − τ̂/c_6)(1 − τ̂/c_7) = −Q(τ̂)/Q(0).
- From the closed form, Q(0) = −c_0D(1)/τ̂ and Q(τ̂) = −c_0D′(1 − τ̂), with D(1) = 1/126. So the product equals −126 τ̂ D′(1 − τ̂).
- (T6), with D(0) = 5/126, becomes −5τ̂D′(1 − τ̂) = D(τ̂) + τ̂D′(τ̂). With ξ = 1 − τ̂:
  **Φ(ξ) := D(1 − ξ) + (1 − ξ)D′(1 − ξ) + 5(1 − ξ)D′(ξ) = 0, where D(ξ) = 0.**
- By 3.3 this is impossible. **Case N is empty.** ∎

### 3.3 The arithmetic

**Lemma 53.1 [PROOF].** 126·D(t) = 126t⁴ − 280t³ + 210t² − 60t + 5 is irreducible over ℚ: 5 divides 280, 210, 60 and 5, does not divide 126, and 25 does not divide 5 (Eisenstein).

**Corollary [PROOF].** A rational quartic G vanishing at a root of D equals G_4·D, with G_4 its leading coefficient.
- Φ has leading coefficient 1 + 4 − 20 = −15, and Φ(1) = D(0) = 5/126 ≠ −15·D(1) = −15/126. So Φ has no common root with D.
- D(2ξ − 1) has leading coefficient 16 and equals D(1) at ξ = 1, not 16·D(1). So it has no common root with D.

Rough hand values at ξ_4 ≈ 0.9429 (four digits only): (tD)′(1 − ξ_4) ≈ 0 and 5(1 − ξ_4)D′(ξ_4) ≈ 0.027, so Φ ≈ 0.027. This agrees with the exact argument.

### 3.4 Remarks and amendments to the synthesis

- **Where 12 stages is used.** In dim N_4 = 4 (step 2), n_5 = 2 (steps 2, 4, 5) and the seven-node count (step 8). No known 13-stage set has m = 1 with M = 1, so 53A touches none of them.
- **Against 40A (z = 0).** There the residual rule has nodes 0, 2u, 1 and Q ∝ K_3(·, 2u), with u free until the stage-12 identity. Here the node 0 is missing, the rule is over-determined, and u is pinned to four values before any row is used. In case N both proofs end with the same ratio Q(2u)/Q(0) from rows 3, 6, 7 and (T6).
- **What 53A does not cover.** M = 1 with z ≥ 2, and every M = 0 leaf. For M = 0 with Z = {1, 2}, step 7 changes: 𝒩 is no longer b∘D_4, and (∗) acquires a term n_1 r(0).
- **Amendments to session 52's synthesis.**
  - In 3.2, item 7, add "row M = 1, z = 1: 49C → 53A".
  - In 3.3, delete the line "M = 1, z = 1: leaf (P) with b_1 = 0".
  - In 3.4, add 53A to the referee list after 40A, and Script BE to the checks of closed leaves.
- **Picture.** Fang's rows M = 2 and M = 1 with z ≤ 1 are now empty under D(1), and the row M = 0, z = 1 is empty up to one finite check. What remains needs at least two zero weights. **[CONJECTURE]** The four finite checks come out empty.

## 4. Computations to run

**Script BE.** [NEEDS COMPUTATION]

*Purpose.* Check the algebra of Theorem 53A:
- E1, E2: Eisenstein and irreducibility of 126·D.
- E3: the Legendre identities.
- E4: the determinant of system (∗) is a constant times D(1 − 2u).
- E5: the same for the lock (t − 2u)(t − 1)Q ⊥ P_3.
- E6: Φ has leading coefficient −15, Φ(1) = 5/126, and is coprime to D.
- E7: D(2ξ − 1) is coprime to D.
- E8: the two forms of (T6) agree.
- E9: at each real root ξ of D, with τ̂ = 1 − ξ, build Q, the nodes c_6, c_7 and the (T6) residual at 50 digits. It must equal −Φ(ξ), and be nonzero.

*Confirming outcome.* Every line PASS, and four E9 lines with residuals far from zero. Then the algebra of steps 7, 9 and 10 holds.

*Refuting outcome.* A FAIL in E4 or E5 refutes D(1 − 2u) = 0. A FAIL in E6 or E7, or a zero residual in E9, reopens the corresponding case with an explicit u.

*Not checked.* Steps 1–6 and 8, and the cited inputs C1–C7.

*Expected time.* Under one minute.

```python
import sympy as sp
import mpmath as mp
mp.mp.dps = 50
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, x, u, tau, c6, c7, dl = sp.symbols('t xi u tau c6 c7 dl')
R = sp.Rational
def D(s):
    return s**4 - R(20, 9)*s**3 + R(5, 3)*s**2 - R(10, 21)*s + R(5, 126)
def Dp(s):
    return 4*s**3 - R(20, 3)*s**2 + R(10, 3)*s - R(10, 21)

# E1, E2: Eisenstein at 5 and irreducibility
N = sp.Poly(sp.expand(126*D(t)), t)
co = [int(c) for c in N.all_coeffs()]
print('126 D =', N.as_expr(), flush=True)
check('E1 Eisenstein at p = 5',
      co[0] % 5 != 0 and all(c % 5 == 0 for c in co[1:]) and co[-1] % 25 != 0)
check('E2 sympy: 126 D irreducible over Q', N.is_irreducible)

# E3: Legendre identities
def L(k):
    return sp.expand(sp.legendre(k, 2*t - 1))
check('E3a L5 + L4 = 252 t D(t)', sp.expand(L(5) + L(4) - 252*t*D(t)) == 0)
check('E3b L5 - L4 = 252 (t-1) D(1-t)',
      sp.expand(L(5) - L(4) - 252*(t - 1)*D(1 - t)) == 0)

# E4: system (*)  int (1-t) V t^j = dl (2u)^j, j = 0..4, unknowns V (cubic), dl
v = sp.symbols('v0:4')
V = sum(v[i]*t**i for i in range(4))
eqs = [sp.expand(sp.integrate(sp.expand((1 - t)*V*t**j), (t, 0, 1)) - dl*(2*u)**j)
       for j in range(5)]
unk = list(v) + [dl]
M4 = sp.Matrix([[sp.diff(e, w) for w in unk] for e in eqs])
det4 = sp.expand(M4.det())
rat4 = sp.cancel(det4/sp.expand(D(1 - 2*u)))
print('E4 determinant / D(1-2u) =', rat4, flush=True)
check('E4 determinant of (*) is a nonzero constant times D(1-2u)',
      det4 != 0 and rat4.is_number)

# E5: lock  (t-2u)(t-1) Q  orthogonal to P_3, Q cubic
qq = sp.symbols('q0:4')
Q = sum(qq[i]*t**i for i in range(4))
eq5 = [sp.expand(sp.integrate(sp.expand((t - 2*u)*(t - 1)*Q*t**j), (t, 0, 1)))
       for j in range(4)]
M5 = sp.Matrix([[sp.diff(e, w) for w in qq] for e in eq5])
det5 = sp.expand(M5.det())
rat5 = sp.cancel(det5/sp.expand(D(1 - 2*u)))
print('E5 determinant / D(1-2u) =', rat5, flush=True)
check('E5 lock determinant is a nonzero constant times D(1-2u)',
      det5 != 0 and rat5.is_number)

# E6: Phi
Phi = sp.expand(D(1 - x) + (1 - x)*Dp(1 - x) + 5*(1 - x)*Dp(x))
PhiP = sp.Poly(Phi, x)
print('Phi =', Phi, flush=True)
check('E6a leading coefficient of Phi is -15', PhiP.LC() == -15)
check('E6b Phi(1) = 5/126', Phi.subs(x, 1) == R(5, 126))
res6 = sp.resultant(sp.expand(D(x)), Phi, x)
print('resultant(D, Phi) =', res6, flush=True)
check('E6c D and Phi coprime', res6 != 0)

# E7: D(xi) and D(2 xi - 1)
res7 = sp.resultant(sp.expand(D(x)), sp.expand(D(2*x - 1)), x)
print('resultant(D(xi), D(2xi-1)) =', res7, flush=True)
check('E7 D(xi) and D(2xi-1) coprime', res7 != 0)

# E8: two forms of (T6)
tD1 = sp.diff(sp.expand(tau*D(tau)), tau)
formA = D(0)*(1 - tau/c6)*(1 - tau/c7) - tD1
formB = (tau - c6 - c7) - 2*c6*c7*(63*tau**3 - 112*tau**2 + 63*tau - 12)
check('E8 (T6): formA * 126 c6 c7 / (5 tau) = formB',
      sp.simplify(sp.expand(formA*126*c6*c7/(5*tau)) - sp.expand(formB)) == 0)

# E9: numerical construction at the four roots
def Dm(s):
    return s**4 - mp.mpf(20)/9*s**3 + mp.mpf(5)/3*s**2 - mp.mpf(10)/21*s + mp.mpf(5)/126
def Dpm(s):
    return 4*s**3 - mp.mpf(20)/3*s**2 + mp.mpf(10)/3*s - mp.mpf(10)/21
def synth(co_, r):
    out = [co_[0]]
    for c in co_[1:]:
        out.append(c + out[-1]*r)
    return out[:-1], out[-1]
p = [mp.mpf(sp.Integer(c.p))/mp.mpf(sp.Integer(c.q))
     for c in sp.Poly(sp.expand(126*D(1 - t)), t).all_coeffs()]
roots = sorted(set(sp.real_roots(sp.Poly(sp.expand(126*D(x)), x))),
               key=lambda r: sp.N(r))
check('E9-0 D has four real roots', len(roots) == 4)
for r0 in roots:
    xi0 = mp.mpf(str(sp.N(r0, 60)))
    ta = 1 - xi0; u0 = ta/2
    eps = 126*Dm(1 - u0)/u0**4
    H = [p[0] - eps, p[1] + 2*eps*ta, p[2] - eps*ta**2, p[3], p[4]]
    q1, rem1 = synth(H, u0)
    q2, rem2 = synth(q1, ta)
    tag = 'xi = %s  2u = %s' % (mp.nstr(xi0, 12), mp.nstr(ta, 12))
    check('E9 divisibility by (t-u)(t-2u) at ' + tag,
          abs(rem1) < mp.mpf(10)**(-30) and abs(rem2) < mp.mpf(10)**(-30))
    check('E9 H(0) = 1, G2(0) = 1/(2u^2) at ' + tag,
          abs(H[4] - 1) < mp.mpf(10)**(-40)
          and abs(q2[2]*2*u0**2 - 1) < mp.mpf(10)**(-30))
    phi = Dm(1 - xi0) + (1 - xi0)*Dpm(1 - xi0) + 5*(1 - xi0)*Dpm(xi0)
    if abs(q2[0]) < mp.mpf(10)**(-30):
        print('   degenerate: leading coefficient 126 - eps = 0; Phi =',
              mp.nstr(phi, 15), flush=True)
        check('E9 Phi nonzero at ' + tag, abs(phi) > mp.mpf(10)**(-10))
        continue
    prod = q2[2]/q2[0]; summ = -q2[1]/q2[0]
    formA_n = (mp.mpf(5)/126)*(1 - ta*summ/prod + ta**2/prod) - (Dm(ta) + ta*Dpm(ta))
    formB_n = (ta - summ) - 2*prod*(63*ta**3 - 112*ta**2 + 63*ta - 12)
    print('   c6+c7 = %s  c6*c7 = %s  disc = %s' % (
        mp.nstr(summ, 15), mp.nstr(prod, 15), mp.nstr(summ**2 - 4*prod, 8)), flush=True)
    print('   (T6) residual, form A = %s ; form B = %s ; -Phi(xi) = %s' % (
        mp.nstr(formA_n, 15), mp.nstr(formB_n, 15), mp.nstr(-phi, 15)), flush=True)
    check('E9 residual equals -Phi(xi) at ' + tag,
          abs(formA_n + phi) < mp.mpf(10)**(-30))
    check('E9 residual is nonzero at ' + tag, abs(phi) > mp.mpf(10)**(-10))
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
```

**What to send back.** The full output of BE, then the pending scripts in session 52's order: BC (or AN), AY, AZ, BD, then AP, AJ, AK, AQ, AV, BB, AX, the rest of sessions 36–49, and BA.
