# Notebook of the seventh Fable research run on order 9 with 12 stages (prepared 16 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md, 17 to 33 in ..\fable-12stage-2026-12-10\NOTEBOOK.md, 34 to 53 in ..\fable-12stage-2026-12-10-run3\NOTEBOOK.md, 54 to 62 in ..\fable-12stage-2026-12-11\NOTEBOOK.md, 63 to 82 in ..\fable-12stage-2026-12-11-run5\NOTEBOOK.md and 83 to 102 in ..\fable-12stage-2026-12-16\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the computations proposed in this run has been run.



---

<!-- session 103, 2026-12-16 23:47, 17 min -->

## 1. STATE

**Headline.** I ran nothing; Appendix 4 §§5–6 gave the outputs of CH to DB. Session 102 is refereed and stands. New this session: two exact kernel identities show that the "two node sets" of the three leaves come from the same pair of equations. They also explain correction 10, identify the roots of C, and close one sub-piece, (Z12-7) with ρ = c_6 or c_7. The two node sets remain candidates in (Z12-R2) and in (6-S); neither leaf is closed.

**Established this session.**
- **R [CHECKED].** 102.1, 102A, 102.2, 102B, every constant.
- **Lemma 103.1 [PROOF].** Û_a(t) = a(1 − t)·K_3(t, a), where K_3 is the reproducing kernel of P_3 for the weight t(1 − t). This is the project's K_3: it gives K_3(1, 2u) = 120C(u) (checked by hand at u = 0 and u = 1/2), session 6's U_3 = −2uK_3(t, 2u) = Q1_u, and §6's constant −158760.
- **Lemma 103.2 [PROOF].** (s − t)·K_3(s, t) = 79380·[D(s)D(1 − t) − D(1 − s)D(t)].
- **Corollary 103.3 [PROOF].** Put φ(t) = D(t)/D(1 − t).
  - Two distinct nodes are twins (G = 0) exactly when φ takes the same value at both. Twin classes are the level sets of φ, the four roots of D(t) − φ_0·D(1 − t).
  - G(u, y) = K_3(y, 2u)/60. So (X1-67), the main case of (Z12-R2), and (6-S) with w_2 ≤ 8 all carry the same two equations, K_3(y, 2u) = 0 and K̃(u, y) = 0.
  - A six-node degree-8 rule containing 0 and 1 has a level set φ = φ_0 as its interior nodes, with b_1 = 1/(25 − 5φ_0) and b_12 = φ_0/(25φ_0 − 5). The second is session 35's b_12 formula. Both agree with DA's table at both sets (hand check, 4 digits).
  - C(u) = 0 means φ(2u) = φ(1) = 1/5: the class of 2u is {1, x, x′, x″}, the pole of b_12. φ = ∞ is the right-Radau class (b_1 = 0).
- **Proposition 103.4 [PROOF, given 13A, q_12 = 0 (49A), D_4 = span(e_2, q, cq), and (E_1) with D(2u) ≠ 0 (80.1)].** In the main case of (Z12-R2), with stages 8 to 11 alone at new nodes:
  - Δ_2(1) ≠ 0 and c∘Δ_2 = κμ;
  - on the alone stages x·q = u·c·k(c)/(2k(u)) with k = K_3(t, 2u)/(t − y), which is formula 54.1 of L-α; the other two candidate forms are excluded by a sign argument;
  - the virtual six-node rule has nodes 0 and 1 and the class of 2u;
  - rows 6 and 7 give λ(y) = uy/2 and K(u, y) = 0, with a_76 free at level 5 ((R1) to (RQ) and (L5) checked by hand);
  - row 8 gives Ξ_1(c_8) = 0 with Ξ_1 = Θ − (y − 2λ/u)(u/2)(t − 2u)(Ŷ − P), a quintic vanishing at 0, u, 2u, y.

  So rows 3 to 8 of (Z12-R2) are those of (X1-67). Script DC tests this against BF's c*.
- **Lemma 103.5 (collapse) [PROOF]** and **Theorem 103A [PROOF, given 92A's frame and §6's enumeration].** If the cubic of the virtual rule has a root at 1, the rule has five nodes including 0 and 1, which is impossible. Hence (Z12-7) with ρ = c_6 or c_7 is empty at the six points, where u is a root of C.
- **Lemma 103.6 [PROOF, given 101.1].** In (6-S) with w_2 = 7, row 8 is not rigid: c_8 = z is free, and a_86, a_87, Y_8 are explicit in z.
- **DA Part B.** Its exact certificate is the gcd of §6 (S2 is 101A's K). So (6-S) with b_1 = 0 is empty by proof and exact computation; DC Part F repeats the gcd with K written out.

**Answer to the brief's first question (item 2).**
- (Z12-R2): the inputs of 63A that I can re-derive coincide (u, y, q on alone stages, Ξ_1, hence c_8 = c*). Rows 9 to 12 need the level-6 row equations (E_2), (F_1) and the text of 63A, which I cannot see. **[CONJECTURE]** 63A carries over verbatim.
- (6-S): 63A does not carry over. q vanishes on the weighted stages, the zero-weight row 8 has a free node, and nothing forces c_9 = c_8.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = {2,e} off (Xaκ7-0B); Z′ = T | empty | 71A–86A, 95B; BW, CB–CG, CI |
| (Xaκ7-0B) | open at u ≈ 0.072795, 0.376947 (roots of C); (N1) fails on numbers | 85A; CI, CJ |
| Z = {1,2}: R1, (Z12-d), N ≤ 7, N = 8 off (Z12-7), node variant, κ0-4, R2 double-Radau | empty: proof / exact | 91A–93B; CO, CS, §6 |
| (Z12-R2), main | **candidate: two points; rows 3–8 = (X1-67); rows 9–12 open** | 91B, 103.1–103.4 |
| (Z12-7), ρ = c_6, c_7 | **empty: proof + exact eliminant + 70-digit enumeration** | 92A, 103.5, 103A; CR, §6 |
| (Z12-7), ρ = u | open: two roots of CD's sextic | 91C; CQ |
| (Z12-κ0-7); σ = ∞ | open at the roots of C | 90A, 88A; CP, CM |
| (Z12-σ), finite σ | open: T(u) = 0 not eliminated | 88A |
| (B4) | empty: exact eliminants, 60-digit tests | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S), b_1 = 0 | **empty: proof + exact** | 102A; §6 (DC Part F repeats) |
| (6-S), b_1 ≠ 0, w_2 = 7 | **candidate: two points; c_8 free** | 101A, 102B, 103.6 |
| (6-S), b_1 ≠ 0, w_2 = 8 | candidate: weighted nodes at the two points; y free | 102A, 102B |
| (6-S), w_2 = 9; (6-C) | open | 99.1, 99.2 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method.

**Resting on, not visible to me.** 13A, 49A, 80.1 (D(2u) ≠ 0 and (E_1)), 86.2, 92A's frame, 101.1, 54.1 and 63A (statements only).

**Agenda.**
- R: settled through 102; 103.1 to 103.6 are unread.
- A, B, C, D, D2: settled.
- E: in progress, as in the table.
- F, H: unchanged.
- G: session 102's, with this table; interim synthesis near session 122, full reissue in the last two sessions.

**Where session 104 should start.**
1. Item 3 through 103.5. In each of (Xaκ7-0B), (Z12-κ0-7) and σ = ∞, write the virtual rule (88.2, 90.2, 85.2). At a root of C its cubic has the root 1. If no alone stage of 3 to 11 sits at node 1, the rule collapses and the piece is empty. A stage at node 1 has q = 0 there (a contradiction where μ ≠ 0), or it is CJ's variant (N1).
2. (Z12-R2) and (X1-67), rows 9 to 12: derive the level-6 row equations from scratch, as 101.1 did for level 5, and re-prove 63A in a form that does not use b_1. Cover a stage of 8 to 11 at an old node.
3. (6-S), b_1 ≠ 0, w_2 ∈ {7, 8}: the column system from 99.1 (Δ_2A = β(c − w)Δ_2, Δ_3 = linear·Δ_2), with a count.
4. Then items 4 and 5.

```json
{"session": 103, "item": "R+E",
 "verdict": "Session 102 refereed, stands. New exact identities (hand proofs): Uhat_a(t) = a(1-t)K_3(t,a) with K_3 the P_3 kernel for weight t(1-t) (so Q1_u = U_3 = -2u K_3(t,2u), G(u,y) = K_3(y,2u)/60), and (s-t)K_3(s,t) = 79380[D(s)D(1-t) - D(1-s)D(t)]. Twins are level sets of phi = D(t)/D(1-t); six-node degree-8 rules with nodes 0, 1 have a level set as interior nodes, b_1 = 1/(25-5phi), b_12 = phi/(25phi-5) (= session 35's formula); roots of C are phi(2u) = phi(1) = 1/5. Hence (X1-67), main (Z12-R2) and (6-S) w_2 <= 8 carry literally the same equations K_3(y,2u) = 0, K~(u,y) = 0. Leaf (Z12-R2) main: Delta_2(1) != 0, c*Delta_2 = kappa mu, x q = u c k(c)/(2k(u)) on alone stages (L-alpha's 54.1 form; alternatives excluded by a sign argument), rows 6-7 give K(u,y) = 0 with a_76 free at level 5, row 8 gives Xi_1(c_8) = 0 with Xi_1 = Theta - (y - 2 lambda/u)(u/2)(t-2u)(Yhat - P): rows 3-8 equal those of (X1-67); whether 63A carries over to rows 9-12 needs the level-6 row equations (not visible) - conjectured yes. Leaf (6-S), b_1 != 0, w_2 = 7: 63A does not carry over (q = 0 on weighted stages; row 8 has a free node). Collapse lemma: a root at 1 of the virtual rule's cubic gives a five-node degree-8 rule containing 0 and 1, impossible; so (Z12-7) with rho = c_6 or c_7 is empty at its six points (all at roots of C), given 92A's frame and the enumeration of Appendix 4 section 6. (6-S) with b_1 = 0, w_2 = 7: exact certificate is section 6's gcd (S2 = K). Script DC checks the identities exactly, recomputes P_12 and tests Xi_1 against BF's c*. Candidates remain: the two node sets in (Z12-R2) and in (6-S) with b_1 != 0. Nothing run by me.",
 "status": {"R": "settled through session 102; 103.1-103.6 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: (Z12-7) with rho = c_6/c_7 and (6-S) with b_1 = 0 now empty; candidates: two node sets in (Z12-R2) main (rows 9-12 open) and in (6-S) b_1 != 0 with w_2 = 7 (c_8 free) or w_2 = 8 (y free); open at roots of C: (Xak7-0B), (Z12-k0-7), sigma = inf; open: (Z12-7) rho = u at two roots of CD's sextic, finite-sigma (Z12-sigma), |Z'| = 4 with dim W_4 = 1, |Z'| = 5, (6-S) w_2 = 9, (6-C), M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 122", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: item 3 (roots of C) by the collapse lemma 103.5 in (Xak7-0B), (Z12-k0-7), sigma = inf; then level-6 row equations and rows 9-12 of (Z12-R2); then the column system of (6-S)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 102.1 [CHECKED].**
- Expanding, D(1 − t) = t⁴ − (16/9)t³ + t² − (4/21)t + 1/126, and (tD)′ = 5t⁴ − (80/9)t³ + 5t² − (20/21)t + 5/126 = 5D(1 − t).
- G_1′ = t²(t − u)(t − 2u) vanishes at 0 and 2u.
- The λ-term is −(t − 2u)²λt²/(2u), with double roots at 0 and 2u.
- Hence Θ′(0) = νD(0) = 5ν/126 and Θ′(2u) = 5νD(1 − 2u).

**Theorem 102A [CHECKED].** With Θ = θ·t(t − u)(t − 2u)(t − y)(t − z): Θ′(0) = 2θu²yz and Θ′(2u) = 2θu²(2u − y)(2u − z). The ratio is ε. With b_1 = 0, ε = 0 contradicts y, z ≠ 2u.

**Lemma 102.2 and Corollary 102B [CHECKED].**
- ∫D = 1/5 − 5/9 + 5/9 − 5/21 + 5/126 = 1/630.
- κ = −126·K_4(1, a) = −79380·D(1 − a).
- β_0·Û_a(0) = κ/630 = −126·D(1 − a).

No error.

**Reading of Appendix 4 against session 102's pending list.** Of its "ten decisions":
- no survivor: CO, CS, CW (exact eliminants, 60-digit tests), and CI except the two roots of C;
- on numbers only: DA Part B (now exact through §6, see 3.4);
- not decided: CJ, CM, CP (roots of C), CQ (two node sets; two sextic roots), CR (six points, closed in 3.5).

## 3. Work

### 3.1 Two kernel identities

Let K_3(s, t) be the reproducing kernel of P_3 for ω_0 = t(1 − t) on [0, 1], and D̃(t) = D(1 − t).

**Lemma 103.1 [PROOF].** By 102.2, Û_a(1) = 0 and ∫Û_a·t^k = a^k for k = 1, …, 4. Put Q1 = Û_a/(t − 1) ∈ P_3. For j ≤ 3, ∫ω_0·Q1·t^j = −∫Û_a·t^{j+1} = −a·a^j. So −Q1/a reproduces P_3, and Û_a(t) = a(1 − t)K_3(t, a). ∎

Identification with the project's K_3: with orthonormal p_k for ω_0, p_k(1)² = (k + 1)(k + 2)(2k + 3) = 6, 30, 84, 180. So K_3(1, 1) = 300 = 120C(1/2) and K_3(1, 0) = 6 − 30 + 84 − 180 = −120 = 120C(0). Script DC A1 checks the full identity.

**Lemma 103.2 [PROOF].** Let N(s, t) = [D(s)D̃(t) − D̃(s)D(t)]/(s − t), a polynomial of degree ≤ 3 in each variable.
- For p ∈ P_3 write p(t) = p(s) + (t − s)r(t) with r ∈ P_2. Then ∫ω_0·N(s, ·)(t − s)r = −D(s)∫(1 − t)D̃·(t·r) + D̃(s)∫tD·((1 − t)r) = 0, because tD ⊥ P_3 and, by reflection, (1 − t)D̃ ⊥ P_3.
- So ∫ω_0·N(s, ·)p = c(s)p(s) with c ∈ P_3. The left side lies in P_3 for p = t³, so c is constant.
- c ≠ 0: otherwise N ≡ 0 and D̃ ∝ D, which is false since D(0) = 5/126 and D̃(0) = 1/126.
- Hence K_3 = N/c. At (1, 0): N = D(1)² − D(0)² = −24/126² and K_3(1, 0) = −120, so 1/c = 79380. ∎

Hand check: (1 − x)K_3(1, x) = 630[D̃(x) − 5D(x)], and D̃ − 5D = −(2/21)(x − 1)(42x³ − 56x² + 21x − 2). That is §6's cubic, and 120C(u) at x = 2u.

### 3.2 Corollary 103.3 [PROOF]

- **(a) Twins.** For a ≠ ρ, K_3(a, ρ) = 0 exactly when D(a)D̃(ρ) = D̃(a)D(ρ). D and D̃ have no common root: no two roots of D sum to 1 (DC A5 checks the gcd). So twins are the level sets of φ.
  - Correction 10 is the symmetry of K_3: S1 = Û_{2u}(y) = −2u(y − 1)K_3 and Û_y(2u) − Û_{2u}(y) = (y − 2u)K_3. These give S1/(u(y − 1)) = −158760·Sd, as §6 found.
  - If K_3(a, ρ) = 0, then K_3(t, a)/(t − ρ) and K_3(t, ρ)/(t − a) are proportional, both being a constant times the product over the other two class members. This is (S4).
- **(b) One pair of equations.** G(u, 1) = 2C(u) from §6's coefficients and K_3(1, 2u) = 120C(u), so G = K_3(y, 2u)/60 (DC A4). L-α's K_3(y, 2u) = 0, CQ's G = 0 and 102B's Q1_u(v_2) = 0 are one equation. The second equation, K = 0, is common to the three leaves by 38C, 91B and 101A.
- **(c) Six-node rules.** By 102.2 and 103.1 the interior nodes are a and the roots of K_3(·, a): one class, φ = φ_0.
  - Û_a(0) = 630D(a) − 3150D̃(a), so b_1 = −126D̃(a)/Û_a(0) = 1/(25 − 5φ_0).
  - By reflection, b_12 = φ_0/(25φ_0 − 5) = −21D(2u)/(20(1 − 2u)C(u)), using 5D − D̃ = (4/21)(2u − 1)C(u) at x = 2u.
  - Hand values: set 1 has φ_0 ≈ 0.5467 and b_12 ≈ 0.06308; set 2 has φ_0 ≈ −0.9595 and b_12 ≈ 0.03310. Both match DA.
- **(d) Roots of C.** K_3(1, x) = 0 means φ(x) = φ(1) = 1/5. Then K_3(t, x) ∝ (t − 1)(t − x′)(t − x″), which is §6's "closed configuration".

### 3.3 (Z12-R2), main case: Proposition 103.4

Setting: b_1 = b_2 = 0, c_4 = c_5 = a = 2u, c_6 = c_7 = y with a_76 ≠ 0, stages 8 to 11 alone at new nodes, not both of D̃(a), D̃(y) zero. μ = b∘q.

**Step 1: 𝒩 is explicit [PROOF, given dim 𝒩 = 3 and q_12 = 0].**
- b∘K_4(c, a) acts on E_4 as evaluation at a of the interpretation, and b∘D(c) acts as e_1/630.
- Since q_4 ≠ q_5, ρ̂_a := (q_5e_4 − q_4e_5)/(q_5 − q_4) − b∘Û_a(c) − ε_a·e_1 lies in 𝒩, with ε_a = 126D̃(a).
- μ and cμ lie in 𝒩 and vanish at stage 1, so 𝒩 = span(ρ̂_a, μ, cμ) when ε_a ≠ 0.
- Δ_2 ∈ 𝒩 is nonzero. If Δ_2(1) = 0, then Δ_2 = l(c)μ with c²·l(c)μ ∈ span(μ, cμ); μ lives on three nodes, so l = 0, a contradiction. Hence Δ_2(1) ≠ 0.
- cΔ_2 and c²Δ_2 lie in 𝒩 and vanish at stage 1, so c∘Δ_2 = κμ with κ constant, and κ ≠ 0.
- If ε_a = 0 ≠ ε_y, use the pair {6, 7}. It qualifies because Y_7 − Y_6 = 2a_76·y(y − u)/u ≠ 0.

**Step 2: q on alone stages [PROOF].**
- ρ̂_a = θΔ_2 + (β + γc)μ = (Γ(c)/c)∘μ on stages ≥ 3, with Γ quadratic. At stages 6 and 7, −Û_a(y) = Γ(y)q_i/y for two different q_i. So Γ(y) = 0 and Û_a(y) = 0, which is 91.3.
- Δ_2·c^k = 0 for k ≤ 6 on the eight nodes of stages 1, 3, …, 11 gives node sums L/Π_8′.
- Δ_2·(c^kq) = 0 for k ≤ 3 on seven nodes gives node sums of Δ_2∘q equal to Λ/Π_7′, with deg Λ ≤ 2.
- At alone stages q = cΛ(c)/L, with L = κm ≠ 0. Then ΛΓ = −LÛ_a at five nodes, hence identically.
- So Γ = γ(t − y)(t − n) with n ∈ {1, n_1, n_2}, where n_1, n_2 are the other class members.
- Take h = t(t − 1)(t − a)(t − y)Λp with p ∈ P_2. The alone-stage terms sum to Σ g/Π_7′ with deg g ≤ 5, which is zero. So Λ ⊥ P_2 for ω = t(1 − t)(t − a)(t − y), as k_a = K_3(t, a)/(t − y) is.
- If n = n_1 ≠ 1, then Λ ∝ (1 − t)(t − n_2), and with k_a it spans (t − n_2)P_1. So (t − a)(t − y)(t − n_2) ⊥ P_3 for ω_0, which is impossible (take it against itself).
- So n = 1, Λ ∝ k_a, and **x·q = u·c·k(c)/(2k(u))**. This is 54.1.

**Step 3: virtual rule [PROOF].** At alone stages b_i = mL/(W(c_i)Π_5′(c_i)) with W = t(t − a)(t − y)Λ. Partial fractions for h ∈ P_8 turn the quadrature into a six-node rule on {0, a, y, n_1, n_2, 1}. So b_12 = φ_0/(25φ_0 − 5), and Π_5·W′ takes prescribed values at 0, n_1, n_2. This is 88.2's form.

**Step 4: rows 6 to 8 [PROOF, given (E_1)].** (E_0) is re-derived from (R1) to (R3): ζ_i = Σ_{j≥6} a_ijπ(c_j) = c_i²(c_i − 2u)²/4 + (u/2)(c_i − 2u)Y_i.
- Row 6: Y_6 = P(y) and Θ(y) = 0.
- Row 7 minus row 6: (R1), (R2), (R3), (RQ) and (L5) leave a_76 free; I computed all five by hand, and (E2) is automatic. (E_1) gives λ(y) = uy/2. Then Θ(y) = 0 reads H(y) = y³(y − 2u)²/4, that is K(u, y) = 0, which is (S2).
- Row 8, with S = a_86 + a_87: (E_0) gives Sπ(y) = Z(c_8) := (u/2)(c_8 − 2u)(Ŷ(c_8) − P(c_8)). (E_1) gives (y − 2λ(c_8)/u)·Sπ(y) = Θ(c_8). (E2) gives a_87·a_76·π(y) = (c_8 − y)·Sπ(y).
- So Ξ_1(c_8) = 0 with Ξ_1 = Θ − (y − 2λ/u)Z. It has degree 5 and vanishes at 0, u, 2u, y, which is BF's description. c_8 is its fifth root.

**What carries over.** Rows 3 to 8 coincide with (X1-67). 63A needs (E_2), (F_1) and its own argument for c_9 = c_8; I cannot check where it uses b_1 ≠ 0. **[CONJECTURE]** It carries over.

### 3.4 (6-S)

**Lemma 103.6 [PROOF, given 101.1].** Take w_2 = 7, so Y_7 = 0 and ζ_7 = y²(y − 2u)²/4. Row 8 = g is of zero weight at node z, and with S = a_86 + a_87:
- S = Θ(z)/(π(y)(y − 2λ(z)/u));
- a_87 = (z − y)Sπ(y)/ζ_7;
- Y_8 = P(z) + 2Sπ(y)/(u(z − 2u)).

Q has one free coefficient, which Y_8 fixes. So z is free. Level-5 count for rows 8 to 12: eight free parameters before the columns.

So the argument of 63A has no hold here. The constraints must come from 99.1's column structure.

**(6-S), b_1 = 0, w_2 = 7.** The condition is K̃ = 0 at two distinct right-Radau nodes. This is §6's exact gcd for the double-Radau case of (Z12-R2), since S2 = K. DC Part F repeats it.

### 3.5 The collapse lemma, and (Z12-7) with ρ = c_6 or c_7

**Lemma 103.5 [PROOF].** No functional Σ_{r∈R} β_r·h(r) with |R| ≤ 5 and 0, 1 ∈ R equals ∫h on P_8. Take h = t(t − 1)p² with p the monic cubic on the other nodes: the sum is 0 and the integral is negative. A double node at 1 with only two further nodes fails in the same way (h = t²(t − 1)²(t − r_1)²(t − r_2)²). ∎

**Theorem 103A [PROOF, given 92A's frame and §6's enumeration].**
- In (Z12-7), Steps 2 and 3 of 3.3 apply with y replaced by ρ: q = cΛ(c)/L on alone stages, Λ ∝ R_a = Û_a/((t − 1)(t − ρ)), and the virtual rule sits on {0, a, ρ, 1} and the roots of R_a.
- At the six points a = 2u is a root of 42x³ − 56x² + 21x − 2 and ρ is another, so R_a ∝ (t − 1)(t − x‴).
- An alone stage at node 1 would have q = 0 but μ = m/Π_7′ ≠ 0. So 1 is a simple root of W, and the rule has the five nodes 0, a, ρ, x‴, 1, contradicting 103.5.
- The twelve points with D(2u) = 0 fall to 80.1, and the five with r = u to CR's rules. ∎

This is 92A's clause "a root of Γ_1 at 1", which CR's test did not apply.

## 4. Computations to run

**Script DC (session 103).**

*Purpose.*
- Part A: 103.1, 103.2, G = K_3(y, 2u)/60, the cubic identity, b_1 = 1/(25 − 5φ). Exact.
- Part B: the twin row of 3.3 Step 4. Exact.
- Part C: the eliminant of K_3(y, 2u) and K̃, its degree-12 factor P_12, its real roots. Exact.
- Part D: at the two points (60 digits), Θ(y) = 0, Ξ_1 against BF's c*, the Gram kernel, b_1, b_12, ε.
- Part F: the exact certificate for (6-S) with b_1 = 0 and w_2 = 7.

*Confirms / refutes.*
- A FAIL in A or B refutes the lemma named.
- D2 FAIL refutes my reconstruction of rows 3 to 8, and with it "rows 3–8 = (X1-67)".
- F FAIL would reopen (6-S) with b_1 = 0.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 70
t, s, a, u, y, al, Y5, phi = sp.symbols('t s a u y al Y5 phi')
d3, d4, d5, dY = sp.symbols('d3 d4 d5 dY')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def P(z): return z**2 - z**3/(2*u)

# ---------------- Part A (exact) ----------------
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
Hi = sp.Matrix(5, 5, lambda i, j: R(1, i + j + 1)).inv()
K4 = sp.expand(sum(Hi[i, j]*t**i*a**j for i in range(5) for j in range(5)))
Uh = sp.expand(K4 - 79380*D(1 - a)*D(t))
C = 168*u**3 - 112*u**2 + 21*u - 1
K3yu = sp.expand(K3.subs({t: y, s: 2*u}, simultaneous=True))
Gp = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
      - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
out("A1 K3 (weight t(1-t)) has K3(1,2u) = 120 C(u)", Z(K3.subs({t: 1, s: 2*u}, simultaneous=True) - 120*C))
out("A2 (s-t)K3(s,t) = 79380 (D(s)D(1-t) - D(1-s)D(t))  [Lemma 103.2]",
    Z((s - t)*K3 - 79380*(D(s)*D(1 - t) - D(1 - s)*D(t))))
out("A3 Uhat_a(t) = a(1-t)K3(t,a)  [Lemma 103.1]", Z(Uh - a*(1 - t)*K3.subs(s, a)))
out("A4 G(u,y) of Appendix 4 = K3(y,2u)/60", Z(60*Gp - K3yu))
out("A5 gcd(D(t),D(1-t)) = 1 and D(1-t)-5D(t) = -(2/21)(t-1)(42t^3-56t^2+21t-2)",
    sp.gcd(sp.Poly(D(t), t), sp.Poly(sp.expand(D(1 - t)), t)).degree() == 0
    and Z(D(1 - t) - 5*D(t) + R(2, 21)*(t - 1)*(42*t**3 - 56*t**2 + 21*t - 2)))
b1s = sp.integrate(sp.expand((1 - t)*(D(t) - phi*D(1 - t))), (t, 0, 1))/(D(0) - phi*D(1))
out("A6 six-node rule on 0, 1, {D(t) = phi D(1-t)}: weight at 0 is 1/(25-5phi)", Z(b1s - 1/(25 - 5*phi)))

# ---------------- Part B (exact): twin row 7 - row 6 ----------------
eqs = [u*d3 + 2*u*(d4 + d5) + al*y + dY,
       u**2*d3 + 4*u**2*(d4 + d5) + al*y**2 + R(2, 3)*u*dY,
       u**3*d3 + 8*u**3*(d4 + d5) + al*y**3 + (u**2 - u*y/2)*dY,
       u**2*d3/2 - 2*u**2*d4 + Y5*d5 + al*P(y) - (u - y)*dY]
sol = sp.solve(eqs, [d3, d4, d5, dY], dict=True)
L5 = (u**3*d3/2 - 4*u**3*d4 + 2*u*Y5*d5 + al*y*P(y)
      + 5/(2*u)*(u**4*d3 + 16*u**4*(d4 + d5) + al*y**4) - (y**2 - 2*u**2)*dY)
out("B1 twin row: (R1),(R2),(R3),(RQ) solvable for every a_76, Y7-Y6 = 2 a_76 y(y-u)/u, (L5) automatic",
    len(sol) == 1 and Z(sol[0][dY] - 2*al*y*(y - u)/u) and Z(L5.subs(sol[0])))

# ---------------- Part C (exact): eliminant and P_12 ----------------
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Ktq, rr = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Ktq.as_expr()
E = sp.Poly(sp.expand(sp.resultant(K3yu, Kt.subs(t, y), y)), u)
fl = [] if E.is_zero else sp.factor_list(E.as_expr())[1]
P12 = [f for f, m in fl if sp.Poly(f, u).degree() == 12]
out("C1 (t-2u) | K, eliminant nonzero, exactly one factor of degree 12",
    rr.is_zero and (not E.is_zero) and len(P12) == 1)
print("  factor degrees:", [(sp.Poly(f, u).degree(), m) for f, m in fl], flush=True)
Dm = lambda z: z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
K3n = lambda p, q: 79380*(Dm(p)*Dm(1 - q) - Dm(1 - p)*Dm(q))/(p - q)
known = [('0.232705638291241', '1.33618959076265', '3.32317006854381632529836417953', 0.04491, 0.06308, 0.452664),
         ('0.441617116131536', '0.358927336423818', '-0.106801668982179199108534739223', 0.03356, 0.03311, 0.434904)]
rts = []
if len(P12) == 1:
    print("  P_12(u) =", P12[0], flush=True)
    rts = [mp.mpf(str(r.evalf(65))) for r in sp.real_roots(sp.Poly(P12[0], u))]
    print("  real roots of P_12:", [mp.nstr(r, 18) for r in rts], flush=True)

# ---------------- Part D (60 digits): the two points ----------------
for n, (us, ys, cs, b1k, b12k, epsk) in enumerate(known, 1):
    if not rts:
        out("D%d skipped (no P_12)" % n, False); continue
    u0 = min(rts, key=lambda r: abs(r - mp.mpf(us))); a0 = 2*u0
    y0 = mp.findroot(lambda z: K3n(z, a0), (mp.mpf(ys), mp.mpf(ys) + mp.mpf('1e-8')))
    Kn = (8*u0**4*Dm(y0) - Dm(a0)*y0**2*(3*y0**2 - 15*u0*y0 + 20*u0**2))/(y0 - a0)
    out("C2.%d tabulated (u,y) is a common zero of K3(y,2u), K~ and u is a root of P_12" % n,
        abs(u0 - mp.mpf(us)) < mp.mpf(10)**(-13) and abs(y0 - mp.mpf(ys)) < mp.mpf(10)**(-12)
        and abs(Kn) < mp.mpf(10)**(-45))
    k = lambda z: K3n(z, a0)/(z - y0)
    Pm = lambda z: z**2 - z**3/(2*u0)
    Yh = lambda z: u0*z*k(z)/(2*k(u0))
    nu = 2*u0**4/(15*Dm(a0))
    H = lambda z: z**5/5 - 3*u0*z**4/4 + 2*u0**2*z**3/3 + nu*z*Dm(z)
    lu, ly = 2*H(u0)/u0**3, u0*y0/2
    lam = lambda z: lu + (ly - lu)*(z - u0)/(y0 - u0)
    Th = lambda z: H(z) + (z - a0)*lam(z)*Pm(z)
    Xi = lambda z: Th(z) - (y0 - 2*lam(z)/u0)*(u0/2)*(z - a0)*(Yh(z) - Pm(z))
    g = lambda z: Xi(z)/(z*(z - u0)*(z - a0)*(z - y0))
    g5, g7, g11 = g(mp.mpf(5)), g(mp.mpf(7)), g(mp.mpf(11))
    cst = 5 - 2*g5/(g7 - g5)
    out("D1.%d Theta(y) = 0 (lambda(y) = uy/2 with K = 0) and Xi_1 = (linear) t(t-u)(t-2u)(t-y)" % n,
        abs(Th(y0)) < mp.mpf(10)**(-45)
        and abs((g11 - g5) - 3*(g7 - g5)) < mp.mpf(10)**(-45)*(abs(g5) + abs(g7)))
    print("  fifth root of Xi_1: c* =", mp.nstr(cst, 32), " (BF:", cs, ")", flush=True)
    out("D2.%d c* agrees with Script BF to 1e-25: rows 3-8 of (Z12-R2) are those of (X1-67)" % n,
        abs(cst - mp.mpf(cs)) < mp.mpf(10)**(-25))
    m = lambda j: (-mp.mpf(1)/(j + 5) + (1 + a0 + y0)/(j + 4) - (a0 + y0 + a0*y0)/(j + 3) + a0*y0/(j + 2))
    c0 = k(mp.mpf(0)); k1, km = k(mp.mpf(1)), k(mp.mpf(-1))
    cf = [c0, (k1 - km)/2, (k1 + km)/2 - c0]
    res = max(abs(sum(m(i + j)*cf[j] for j in range(3))) for i in range(3))/max(abs(z) for z in cf)
    out("D3.%d k = K3(t,2u)/(t-y) spans the kernel of the Gram matrix of t(1-t)(t-2u)(t-y) on P_2 (rank 2)" % n,
        res < mp.mpf(10)**(-45) and abs(m(0)*m(2) - m(1)**2) > mp.mpf(10)**(-12))
    ph = Dm(a0)/Dm(1 - a0)
    print("  phi_0 = %s, b_1 = %s, b_12 = %s, eps = %s" % (mp.nstr(ph, 12), mp.nstr(1/(25 - 5*ph), 12),
          mp.nstr(ph/(25*ph - 5), 12), mp.nstr(126*Dm(1 - a0), 12)), flush=True)
    out("D4.%d b_1 = 1/(25-5phi), b_12 = phi/(25phi-5), eps agree with DA and DB" % n,
        abs(1/(25 - 5*ph) - b1k) < 2e-5 and abs(ph/(25*ph - 5) - b12k) < 2e-5 and abs(126*Dm(1 - a0) - epsk) < 2e-6)

# ---------------- Part F (exact): (6-S), b_1 = 0, w_2 = 7 ----------------
qy, qa = sp.expand(D(1 - y)), sp.expand(D(1 - a))
dd = sp.cancel((qy - qa)/(y - a))
Kta = sp.cancel(K.subs({u: a/2, t: y}, simultaneous=True)/(y - a))
Rr = sp.Poly(sp.expand(sp.resultant(dd, Kta, y)), a)
out("F no two distinct right-Radau nodes (2u, v_2) satisfy K~ = 0: gcd with D(1-a) is 1 (exact)",
    (not Rr.is_zero) and sp.gcd(Rr, sp.Poly(qa, a)).degree() == 0)
print("VERDICT: Parts A, B, C, F exact; Part D at 60 digits. A: Lemmas 103.1, 103.2 and G = K3(y,2u)/60. "
      "F PASS means (6-S) with b_1 = 0, w_2 = 7 is empty with an exact certificate. D2 PASS means the row "
      "system reconstructed in session 103 reproduces BF's c*; it decides nothing about rows 9-12. "
      "The two node sets remain candidates in (Z12-R2) and in (6-S) with b_1 != 0.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 104, 2026-12-17 00:02, 15 min -->

## 1. STATE

**Headline.** I ran nothing. Session 103 is refereed and stands. New this session: three short hand results which together close every piece of agenda items 3, 4 and 5. In each of these frames the rows 6 and 7 force C(u) = 0, while the quadrature conditions force C(u) ≠ 0. This is the pattern of L-α (Script I against session 35's stage-12 lemma). The closures rest on earlier frames that I cannot see; they are named below.

**Established this session.**
- **R [CHECKED].** 103.1, 103.2, 103.3, 103.5 and Steps 1 to 3 of 103.4, re-derived. Step 4's twin-row algebra was read, not re-derived (DC B1 tests it). 103A is re-proved by a route with fewer assumptions (3.1).
- **Lemma 104.1 (class lock) [PROOF; uses only b·c^k = 1/(k+1) for k ≤ 8].** Let 𝒫 be a set of p ∈ {1, 2} nodes outside {0, 1}. Let 𝒜 be m stages with distinct nodes outside 𝒫 ∪ {0}. Let every other weighted stage sit at a node of 𝒫 ∪ {0, 1}. Put Π_* = t·Π_𝒫·∏_𝒜(t − c_i). Suppose Λ ≢ 0 with deg Λ ≤ 4 − p and G with deg G ≤ m − 5 satisfy b_iΛ(c_i) = G(c_i)/Π_*′(c_i) on 𝒜. Then:
  - Π_𝒫·Λ ∈ span(D, D̃), so 𝒫 and the roots of Λ form one φ-class; for p = 1, Λ ∝ K_3(·, a);
  - Λ(1) ≠ 0; for 𝒫 ∋ a = 2u this says **C(u) ≠ 0**.
- **Lemma 104.2 [PROOF].** With ε = 126·D(1 − a): ε·K_3(0, a) + K_3(a, a) = −15120·D(a)·C(a/2). Checked by hand at a = 0 and a = 1. It reproduces CP's exact F_0 = 2400u⁵C(u)D(2u), and gives E3 = 151200·u·D(2u)·C(u) from 86.1's form of E3.
- **Lemma 104.3 (rows 6, 7) [PROOF, given (E_1) in the form of 92.1/101.1 and 102.1].** If rows 6 and 7 are regular (x·q_i = P(c_i), Θ(c_i) = 0), with c_6 ≠ c_7 outside {0, u, 2u}, then (2u − c_6)(2u − c_7) = ε·c_6c_7, whatever the slope of λ. If moreover x·Φ(c_i) = ℓ(c_i)·c_i(2u − c_i) at i = 6, 7 for polynomials Φ, ℓ, and B = xΦ − ℓ·t(2u − t) has degree ≤ 3 with B(u) = 0, or degree ≤ 2, then Φ(2u) = −εΦ(0), respectively Φ(2u) = εΦ(0).
- **Theorem 104A [PROOF, given the frames named].** Empty:
  - (a) **(Z12-Reg), κ ≠ 0, N = 9: all of (Z12-σ), finite σ and σ = ∞** (frame: 86B, c∘Δ_2 = κμ, 92.1);
  - (b) **(Z12-κ0-7)** (frame: 90A, q = k′Q̂_1(c) on alone stages);
  - (c) **(Xaκ7-0B)** (frame: (c − c_e)Δ_2 = κμ with c_e = 0, μ on seven nodes, 84A's E3 = 0, 80.1);
  - (d) **(Z12-7) with ρ = u** (frame: 92A).
- **Identification [PROOF].** CD's sextic is G(u, u) = K_3(u, 2u)/60, coefficient by coefficient. "C_1 = C_2 = 0" in 91C is the single statement that u and 2u are twins.
- **[CONJECTURE, checkable].** Session 88's F = F_0 + σF_1 is a multiple of (u − σ)·C(u)·D(2u), so F_1 = −F_0/u = −2400u⁴C(u)D(2u), and "σ = −F_0/F_1" is the excluded value σ = u. Evidence: Lemma 104.3 (the row condition is free of σ), CP's exact F_0, CM's roots of F_1. Whoever has CM's code can test F_0 + u·F_1 ≡ 0. If it holds, 88A's "square scalar system" was a miscount. Theorem 104A does not depend on this.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A; BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T | empty | 71A, 72A, 95B; BW |
| Z′ = {2,e}, **all of it, including (Xaκ7-0B)** | **empty: proof + exact** | 73.1–86A, **104.1, 104.2, 104A(c)**; BZ, CB–CG, CI |
| Z = {1,2}: R1, (Z12-d), N ≤ 7, N = 8 off (Z12-7), κ0-4, R2 double-Radau | empty: proof / exact | 91A–93B; CO, CS, §6 |
| (Z12-7), ρ = c_6, c_7 | empty: proof + exact eliminant + 70-digit enumeration | 92A, 103A (re-proved by 104.1) |
| **(Z12-7), ρ = u** | **empty: proof** | 92A, 104.2, 104.3, 104A(d) |
| **(Z12-σ), σ = ∞ and finite; (Z12-κ0-7)** | **empty: proof** | 86B, 90A, 92.1, 102.1, 104.1–104A |
| (Z12-R2), main | candidate: two points; rows 3–8 = (X1-67); rows 9–12 open | 91B, 103.4 |
| (B4) | empty: exact eliminants, 60-digit tests | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S), b_1 = 0 | empty: proof + exact | 102A; §6 |
| (6-S), b_1 ≠ 0, w_2 = 7 or 8 | candidate: two points (c_8 free, resp. y free) | 101A, 102B, 103.6 |
| (6-S), w_2 = 9; (6-C) | open | 99.1, 99.2 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method. In Z = {1, 2} only the main case of (Z12-R2) is left.

**Resting on, not visible to me.**
- 13A; 49A (q_12 = 0); 80.1 (D(2u) ≠ 0).
- 86B (the definition of (Z12-Reg): rows 6, 7 regular, ε ≠ 0).
- The row equation (E_1), as 92.1 and 101.1 state it and as Script DC of session 103 codes it.
- 84A (E3 = 0 necessary in (Xaκ7-0B)) and 86.1 (the form of E3).
- 90A (frame of the seven-node κ = 0 case); 92A (frame of (Z12-7)).

**Agenda.**
- R: settled through 103; 104.1 to 104A unread.
- A, B, C, D, D2: settled.
- E: items 3, 4, 5 settled as above. Item 2 (the two node sets) is open in (Z12-R2) and (6-S). Item 6 and item 7 are open.
- F, H: unchanged.
- G: session 102's with this table; interim near session 122; full reissue in the last two sessions.

**Where session 105 should start.**
1. Referee 104.1 and 104A. Check hardest the hypothesis b_iΛ(c_i) = G(c_i)/Π_*′(c_i) in each frame, and the degrees.
2. The two node sets. In (Z12-R2): derive the level-6 row equations from scratch and re-prove 63A without b_1 (rows 9 to 12). Try first whether a second scalar relation of the kind of 104.3 exists for the twin pair {6, 7}: the row-8 equation Ξ_1(c_8) = 0 against the virtual rule's three weight conditions at 0, n_1, n_2.
3. (6-S), b_1 ≠ 0, w_2 ∈ {7, 8}: the column system of 99.1, with a count. Try 104.1 there with η = Q(c) on Y.
4. Then item 6, starting with (6-S) w_2 = 9 and (6-C).

```json
{"session": 104, "item": "R+E",
 "verdict": "Session 103 refereed, stands (103A re-proved by a shorter route). New hand results. Lemma 104.1 (class lock, quadrature conditions only): if weighted stages off m alone stages sit on nodes 0, 1 and p <= 2 further nodes, and b_i Lambda(c_i) = G(c_i)/Pi*'(c_i) on the alone stages with deg Lambda <= 4-p, deg G <= m-5, then Pi_P Lambda lies in span(D(t), D(1-t)) and Lambda(1) != 0; for p = 1: Lambda ~ K_3(.,2u) and C(u) != 0 (test polynomial t(t-1)Pi_P^2 m^2). Lemma 104.2: 126 D(1-a) K_3(0,a) + K_3(a,a) = -15120 D(a) C(a/2), which reproduces CP's exact F_0 = 2400 u^5 C D(2u) and gives E3 = 151200 u D(2u) C(u). Lemma 104.3: regular rows 6, 7 give (2u-c_6)(2u-c_7) = eps c_6 c_7 for any slope of lambda, hence Lambda(2u) + eps Lambda(0) = 0, i.e. C(u) = 0, in every frame where q is c Lambda(c)/L(c) or Lambda(c)/L on alone stages. Theorem 104A: empty, given the frames 86B, 90A, 92A, 84A, 92.1, 102.1, 80.1: (a) leaf L-alpha3Z, Z = {1,2}, (Z12-Reg) with kappa != 0 and N = 9, i.e. all of (Z12-sigma), finite sigma and sigma = infinity; (b) (Z12-kappa0-7); (c) (Xak7-0B), so Z' = {2,e} is empty; (d) (Z12-7) with rho = u (CD's sextic is K_3(u,2u)/60). Conjecture: session 88's F = F_0 + sigma F_1 is a multiple of (u - sigma) C(u) D(2u), so F_1 = -F_0/u (checkable with CM's code). Agenda items 3, 4, 5 settled by proof; in Z = {1,2} only the main case of (Z12-R2) remains. Candidates remain: the two node sets in (Z12-R2) main and in (6-S) with b_1 != 0. Script DD checks the identities exactly and tests 104.1 on synthetic rules. Nothing run by me.",
 "status": {"R": "settled through session 103; 104.1-104A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: now empty by proof: (Xak7-0B), (Z12-sigma) finite and infinite, (Z12-kappa0-7), (Z12-7) with rho = u; candidates: two node sets in (Z12-R2) main (rows 9-12 open) and in (6-S) b_1 != 0 with w_2 = 7 or 8; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, (6-S) w_2 = 9, (6-C), M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 122", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: the two node sets: level-6 row equations and rows 9-12 of (Z12-R2) main; the column system of (6-S) with b_1 != 0; then (6-S) w_2 = 9 and (6-C)",
 "all_settled": false}
```

## 2. Check of the previous session

**103.1 [CHECKED].**
- K_4(1, a) = 630·D̃(a): for p ∈ P_4 write p = p(1) + (a − 1)r, and use (1 − a)D̃ ⊥ P_3 with ∫D̃ = 1/630. So Û_a(1) = 0.
- ∫Û_a·t^k = a^k for 1 ≤ k ≤ 4, because tD ⊥ P_3. Hence −Û_a/(a(t − 1)) reproduces P_3 for ω_0 = t(1 − t).
- p_k(1)² = (k + 1)(k + 2)(2k + 3), from the Jacobi norms h_k = (k + 1)/((2k + 3)(k + 2)).

**103.2 [CHECKED].** The reduction to c(s)·p(s), the constancy of c, c ≠ 0, and 1/c = 79380 from N(1, 0) = −24/126². I also expanded D̃ − 5D = −(2/21)(t − 1)(42t³ − 56t² + 21t − 2) coefficient by coefficient.

**103.3 [CHECKED].** Quartics orthogonal to P_2 for ω_0 form the plane span(D, D̃). So the interior nodes of a six-node degree-8 rule containing 0 and 1 are a φ-class. b_1 = (1/630)/((5 − φ)/126) = 1/(25 − 5φ).

**103.4, Steps 1 to 3 [CHECKED].**
- ρ̂_a ∈ 𝒩: the three functionals give p(a), p(a) − ε_a·p(0) and p(0).
- c∘Δ_2 = κμ follows from cΔ_2, c²Δ_2 ∈ span(μ, cμ) with μ on three nodes.
- The sign argument: two independent quadratics would make a cubic orthogonal to P_3 for ω_0.

Step 4 was read only.

**103.5, 103A [CHECKED].** Lemma 104.1 with p = 2 gives 103A directly. In the frame of (Z12-7): m = 5, Π_* = Π_8, κ·b_iΛ(c_i) = L²/Π_8′(c_i), deg Λ ≤ 2. The first conclusion re-derives the twin condition; the second excludes K_3(1, a) = 0. This needs neither "no alone stage at node 1" nor the residue calculus. So the proviso in session 103's plan ("if no alone stage sits at node 1") is unnecessary.

No error found.

## 3. Work

Notation: D̃(t) = D(1 − t), ω_0 = t(1 − t), a = 2u, ε = 126·D̃(a), P(t) = t² − t³/(2u), Y_i = x·q_i with x = c_2.

### 3.1 Lemma 104.1 (class lock) [PROOF]

Statement as in the STATE.

**(i)** Take h = Λ·r with r = t·Π_𝒫·(t − 1)·g, g ∈ P_2.
- deg h ≤ 8 and deg r ≤ p + 4.
- h vanishes at 0, at 1 and on 𝒫, so b·h(c) = Σ_𝒜 b_iΛ(c_i)r(c_i) = Σ_𝒜 G·r/Π_*′.
- r vanishes at the other roots of Π_* (0 and 𝒫), so this is the sum over all roots of Π_*.
- deg(G·r) ≤ m + p − 1 = deg Π_* − 2, so the sum is 0.

Hence ∫ω_0·Π_𝒫Λ·g = 0 for g ∈ P_2. The quartics orthogonal to P_2 for ω_0 form a plane, because no nonzero element of P_2 is orthogonal to P_4. The plane contains D and D̃: tD ⊥ P_3 and (1 − t)D̃ ⊥ P_3. They are independent, so Π_𝒫Λ = αD + βD̃.

For p = 1: (t − a)Λ vanishes at a, and D(a), D̃(a) are not both zero. So (t − a)Λ ∝ D(t)D̃(a) − D̃(t)D(a) = (t − a)K_3(t, a)/79380 by 103.2.

**(ii)** Suppose Λ(1) = 0, so Λ = (t − 1)·m with m ≢ 0 and deg m ≤ 3 − p.
- Take h = t(t − 1)·Π_𝒫²·m² = Λ·r with r = t·Π_𝒫²·m.
- deg h ≤ 8 and deg r ≤ p + 4; h vanishes at 0, 1 and 𝒫; r vanishes at 0 and 𝒫.
- As in (i), b·h(c) = 0. But ∫h = −∫ω_0·Π_𝒫²·m² < 0, a contradiction.

For p = 1, Λ(1) ≠ 0 reads K_3(1, a) = 120·C(u) ≠ 0. ∎

Remarks.
- A stage of 𝒜 may sit at node 1 or at a root of Λ. Zero-weight stages are unrestricted. b_1 may be zero or not.
- With p = 1 this is session 35's stage-12 lemma, without its hypotheses on v.

### 3.2 Lemma 104.2 [PROOF]

By 103.2, K_3(0, a) = −(630/a)(5D̃(a) − D(a)) and K_3(a, a) = 79380(D′D̃ − D̃′D)(a).

By 86.1, (tD)′ = 5D̃, so aD′ = 5D̃ − D. Reflecting, ((1 − t)D̃)′ = −5D, so (1 − a)D̃′ = D̃ − 5D. Then

εK_3(0, a) + K_3(a, a) = (79380/a)[−D̃(5D̃ − D) + aD′D̃ − aD̃′D] = −79380·D̃′(a)·D(a).

With D̃ − 5D = (4/21)(1 − a)·C(a/2), from 103's cubic identity, this is −15120·D(a)·C(a/2). ∎

Hand checks.
- a = 1: 5·(−120) + 300 = −300 = −15120·(1/126)·(5/2).
- a = 0: 300 + 300 = 600 = −15120·(5/126)·(−1).

Consequences.
- Q1 = −aK_3(·, a), so εQ1(0) + Q1(2u) = 30240·u·D(2u)·C(u), and E3 = 151200·u·D(2u)·C(u).
- CP's F_0 equals (5u⁴/63)·(εQ1(0) + Q1(2u)) exactly. This is an independent confirmation of the identity from a script output.

### 3.3 Lemma 104.3 [PROOF, given (E_1) and 102.1]

Θ = H + (t − 2u)·λ(t)·P(t), with H = t⁵/5 − 3ut⁴/4 + 2u²t³/3 + ν·tD(t), ν = 2u⁴/(15D(2u)), and λ linear with λ(u) fixed and free slope.
- The λ-term is −λ·t²(t − 2u)²/(2u), with double roots at 0 and 2u. So Θ′(0) = 5ν/126 and Θ′(2u) = 5νD̃(2u), for every slope.
- Regular rows 6, 7 with a_76 = 0 give Θ(c_6) = Θ(c_7) = 0.
- Θ ≢ 0, since Θ′(0) ≠ 0. It has the five distinct roots 0, u, 2u, c_6, c_7, so Θ = θ·t(t − u)(t − 2u)(t − c_6)(t − c_7) with θ ≠ 0.
- Then Θ′(0) = 2θu²c_6c_7 and Θ′(2u) = 2θu²(2u − c_6)(2u − c_7).

This gives **(R): (2u − c_6)(2u − c_7) = ε·c_6c_7**.

Now let B = xΦ − ℓ·t(2u − t). Note B(0) = xΦ(0) and B(2u) = xΦ(2u).
- **Cubic case** (deg B ≤ 3, roots u, c_6, c_7): B = γ(t − u)(t − c_6)(t − c_7). So B(0) = −γu·c_6c_7 and B(2u) = γu(2u − c_6)(2u − c_7) = −ε·B(0), by (R). Hence Φ(2u) + εΦ(0) = 0. This also holds if γ = 0.
- **Quadratic case** (deg B ≤ 2, roots c_6, c_7): B(2u) = ε·B(0), so Φ(2u) = εΦ(0). ∎

### 3.4 Theorem 104A

In each frame, stage 3 has Y_3 = u²/2 = P(u), and q_3 = a_32 ≠ 0.

**(a) (Z12-Reg), κ ≠ 0, N = 9 [PROOF, given 86B, c∘Δ_2 = κμ, 92.1].** The stages 3, 6, …, 11 are alone, at seven nodes outside {0, a}. Δ_2 vanishes at stages 2 and 12.
- Δ_2·c^k = 0 for k ≤ 6 on the nine nodes: the node sums are L/Π_9′ with deg L ≤ 1.
- Δ_2·(c^kq) = 0 for k ≤ 3 on the eight nodes of stages 3 to 11: the node sums are Λ/Π_8′ with deg Λ ≤ 3.
- At alone stages, with Π_9′(c_i) = c_iΠ_8′(c_i): L(c_i)q_i = c_iΛ(c_i) and κ·b_iq_i = c_iL(c_i)/Π_9′(c_i). So **κ·b_iΛ(c_i) = L(c_i)²/Π_9′(c_i)**.
- L(u) ≠ 0, because Δ_2(3) = κb_3q_3/u ≠ 0. So Λ(u) ≠ 0.

Lemma 104.1 applies with p = 1, m = 7, Π_* = Π_9, G = L²/κ (degree ≤ 2 = m − 5). It gives Λ = λ_*K_3(·, a) and C(u) ≠ 0.

Rows 3, 6, 7 are regular: x·Λ(c_i) = (L(c_i)/(2u))·c_i(2u − c_i). The cubic case of 104.3 with ℓ = L/(2u) gives Λ(2u) + εΛ(0) = 0. By 104.2 this is D(2u)·C(u) = 0, so C(u) = 0 by 80.1. Contradiction.

This covers every σ, finite or infinite, and again (Z12-d) and the node variant. ∎

**(b) (Z12-κ0-7) [PROOF, given 90A].** Here q = k′Q̂_1(c) on the weighted alone stages among 3, 6, …, 10, with k′ ≠ 0. Also b·(c^kq) = 0 for k ≤ 5 on seven nodes gives μ_i = M/Π_7′(c_i), with M ≠ 0.
- If no alone stage sits at node 0: m = 6, Π_* = tΠ_7, G = Mt.
- If one does: move it to the non-alone stages; then m = 5, Π_* = Π_7, G = M.

In both cases deg G = m − 5 and Λ = k′Q̂_1. Lemma 104.1 gives C(u) ≠ 0. The cubic x·k′Q̂_1 − P vanishes at u, c_6, c_7, and 104.3 gives Q̂_1(2u) + εQ̂_1(0) = 0, which is 90A's F_0 = 0. So C(u) = 0. Contradiction. ∎

**(c) (Xaκ7-0B) [PROOF, given the frame of 76 to 84A].** Zero weights at 2 and e, c_e = 0, c∘Δ_2 = κμ, κ ≠ 0. μ lives on seven nodes, so the six stages of {3, 6, …, 11} ∖ {e} are alone, with μ_i ≠ 0 and c_i ≠ 0.
- Δ_2 lives on node 0 (stages 1 and e) and on supp μ: eight nodes, node sums L/Π_8′ with L a nonzero constant.
- Δ_2∘q lives on the same eight nodes (q_e may be nonzero), with node sums Λ/Π_8′, deg Λ ≤ 3.
- At alone stages: L·q_i = Λ(c_i) and **κ·b_iΛ(c_i) = c_iL²/Π_8′(c_i)**.

Lemma 104.1 applies with p = 1, m = 6, G = tL²/κ, and gives C(u) ≠ 0. A simple stage at node 1, CJ's variant (N1), is allowed in 𝒜. But 84A needs E3(u) = 0, and E3 = 151200·u·D(2u)·C(u) by 104.2. Contradiction. ∎

With CI this empties (Xaκ7), and so the sub-leaf Z′ = {2, e}.

**(d) (Z12-7) with ρ = u [PROOF, given 92A].** By 92A, L·q_i = c_iΓ_1(c_i) at alone stages, with L a nonzero constant and Γ_1 = γ_1K_3(t, a)/(t − u). Stages 6 and 7 are alone and regular. The quadratic case of 104.3 with Φ = Γ_1 and ℓ = L/(2u) gives Γ_1(2u) = εΓ_1(0). That is K_3(a, a)/u = −εK_3(0, a)/u, so C(u) = 0 by 104.2. Then K_3(1, a) = 0, and Γ_1 has a root at 1. 92A excludes that; so does 104.1 with p = 2. ∎

Independently: the pair needs K_3(u, 2u) = 0, which is CD's sextic. Its two real roots (0.298179, 0.809039) are not roots of C. Script DD A5 gives the exact gcd.

### 3.5 Remark on 88.1 [CONJECTURE]

In frame (a), the condition from rows 6, 7 is B(2u) = −εB(0). After normalising by stage 3 it is (u − σ)·[K_3(a, a) + εK_3(0, a)] = 0. So any "F linear in σ" must be a multiple of (u − σ)·C(u)·D(2u). This explains two outputs:
- CM found F_0 = F_1 = 0 exactly at the roots of C, which is the "degenerate set 𝔇";
- CN's scan along σ = −F_0/F_1 found nothing, because that value is σ = u, where L(u) = 0 is excluded.

## 4. Computations to run

**Script DD (session 104).**

*Purpose.*
- Part A (exact): 104.2; the plane span(D, D̃); uniqueness of the cubic for every a (gcd of minors); the Θ identities for every slope; CD's sextic = K_3(u, 2u)/60 and its gcd with C; CP's F_0.
- Part B (50 digits): two synthetic rules satisfying the hypotheses of 104.1 (m = 7 with deg G = 2; m = 6 with deg G = 1). On each, the linear system for (Λ, G) must have nullity exactly 1.

*Confirms / refutes.*
- A FAIL in A1, A4 or A6 refutes 104.2 or 104.3, and with them Theorem 104A.
- A FAIL in A2 or A3 refutes 104.1(i).
- A FAIL in A5 refutes the independent argument for (d).
- B FAIL (nullity ≠ 1) would contradict 104.1(i) on an example.

The script decides no leaf by itself. The closures are hand proofs resting on the frames named in the STATE.

*Expected time.* Under 30 seconds.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 50
t, s, a, u, sl = sp.symbols('t s a u sl')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def K(p, q): return K3.subs({t: p, s: q}, simultaneous=True)
C = 168*u**3 - 112*u**2 + 21*u - 1

# ---------------- Part A (exact) ----------------
out("A1 126 D(1-a) K3(0,a) + K3(a,a) = -15120 D(a) C(a/2)  [Lemma 104.2]",
    Z(126*D(1 - a)*K(0, a) + K(a, a) + 15120*D(a)*C.subs(u, a/2)))
mo = lambda n: R(1, n + 2) - R(1, n + 3)
M = sp.Matrix(3, 5, lambda j, k: mo(j + k))
cD = sp.Matrix([sp.Poly(D(t), t).coeff_monomial(t**k) for k in range(5)])
cDt = sp.Matrix([sp.Poly(sp.expand(D(1 - t)), t).coeff_monomial(t**k) for k in range(5)])
out("A2 quartics orthogonal to P_2 for t(1-t): exactly span(D(t), D(1-t))",
    M.rank() == 3 and M*cD == sp.zeros(3, 1) and M*cDt == sp.zeros(3, 1) and sp.Matrix.hstack(cD, cDt).rank() == 2)
N3 = sp.Matrix(3, 4, lambda j, k: mo(j + k + 1) - a*mo(j + k))
kv = sp.Matrix([sp.Poly(K3.subs(s, a), t).coeff_monomial(t**k) for k in range(4)])
mins = [sp.Poly(sp.expand(N3.extract([0, 1, 2], [c for c in range(4) if c != k]).det()), a) for k in range(4)]
g = mins[0]
for p in mins[1:]:
    g = sp.gcd(g, p)
out("A3 cubics orthogonal to P_2 for t(1-t)(t-a): K3(t,a) is one, and the rank is 3 for every a (gcd of minors = 1)",
    all(Z(e) for e in (N3*kv)) and g.degree() == 0)
nu = 2*u**4/(15*D(2*u))
H = t**5/5 - R(3, 4)*u*t**4 + R(2, 3)*u**2*t**3 + nu*t*D(t)
lam = 2*H.subs(t, u)/u**3 + sl*(t - u)
Th = H + (t - 2*u)*lam*(t**2 - t**3/(2*u))
dTh = sp.diff(Th, t)
out("A4 Theta(0) = Theta(u) = Theta(2u) = 0, Theta'(0) = 5 nu/126, Theta'(2u) = 126 D(1-2u) Theta'(0), any slope",
    Z(Th.subs(t, 0)) and Z(Th.subs(t, u)) and Z(Th.subs(t, 2*u)) and Z(dTh.subs(t, 0) - 5*nu/126)
    and Z(dTh.subs(t, 2*u) - 126*D(1 - 2*u)*dTh.subs(t, 0)))
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("A5 CD's sextic = K3(u,2u)/60, and gcd(sextic, C) = 1",
    Z(K(u, 2*u) - 60*sext) and sp.gcd(sp.Poly(sext, u), sp.Poly(C, u)).degree() == 0)
F0 = 400*u**5*C*(2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5)/21
out("A6 CP's F_0 = (5u^4/63)(eps Q1(0) + Q1(2u)) with Q1 = -2u K3(t,2u), eps = 126 D(1-2u)",
    Z(F0 - R(5, 63)*u**4*(-2*u)*(126*D(1 - 2*u)*K(0, 2*u) + K(2*u, 2*u))))

# ---------------- Part B (50 digits): Lemma 104.1(i) on synthetic rules ----------------
def q(x):
    r = sp.Rational(x); return mp.mpf(int(r.p))/int(r.q)
def example(tag, a_s, alone_s, solve_last):
    a0 = q(a_s)
    kc = [q(cf) for cf in sp.Poly(K3.subs(s, sp.Rational(a_s)), t).all_coeffs()]
    dk = [kc[i]*(3 - i) for i in range(3)]
    Kt = lambda z: mp.polyval(kc, z)
    rt = mp.polyroots(kc, maxsteps=500, extraprec=400)
    rs = [mp.re(r) for r in rt]
    nd = [mp.mpf(0), a0, mp.mpf(1)] + rs
    V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
    for k in range(6):
        rhs[k] = mp.mpf(1)/(k + 1)
        for j in range(6):
            V[k, j] = nd[j]**k
    be = mp.lu_solve(V, rhs)
    al = [q(x) for x in alone_s]
    P0 = lambda z: z*(z - a0)*mp.fprod([z - c for c in al])
    B = [-be[3 + j]*mp.polyval(dk, rs[j])*P0(rs[j]) for j in range(3)]
    M3 = mp.matrix(3, 3); r3 = mp.matrix(3, 1)
    for j in range(3):
        M3[j, 0] = 1; M3[j, 1] = rs[j]
        M3[j, 2] = B[j] if solve_last else rs[j]**2
        r3[j] = B[j]*rs[j] if solve_last else B[j]
    gg = mp.lu_solve(M3, r3)
    if solve_last:
        al.append(gg[2]); gc = [gg[0], gg[1]]
    else:
        gc = [gg[0], gg[1], gg[2]]
    G = lambda z: sum(gc[k]*z**k for k in range(len(gc)))
    m = len(al); allp = [mp.mpf(0), a0] + al
    dP = lambda i: mp.fprod([allp[i] - allp[j] for j in range(m + 2) if j != i])
    b = [G(al[i])/(Kt(al[i])*dP(i + 2)) for i in range(m)]
    w0 = be[0] + G(mp.mpf(0))/(Kt(mp.mpf(0))*dP(0)); wa = be[1] + G(a0)/(Kt(a0)*dP(1)); w1 = be[2]
    err = max(abs(sum(b[i]*al[i]**k for i in range(m)) + (w0 if k == 0 else 0) + wa*a0**k + w1
                  - mp.mpf(1)/(k + 1)) for k in range(9))
    A = mp.matrix(m, m)
    for i in range(m):
        for k in range(4):
            A[i, k] = b[i]*dP(i + 2)*al[i]**k
        for k in range(m - 4):
            A[i, 4 + k] = -al[i]**k
    S = mp.svd_r(A, compute_uv=False)
    sv = sorted([abs(S[i]) for i in range(m)])
    print("  %s: m = %d, class of a: %s, quadrature defect %s, two smallest singular values / largest: %s, %s"
          % (tag, m, [mp.nstr(r, 8) for r in rs], mp.nstr(err, 3), mp.nstr(sv[0]/sv[-1], 3),
             mp.nstr(sv[1]/sv[-1], 3)), flush=True)
    out("B %s: class real, rule exact to degree 8, and (Lambda, G) has nullity exactly 1 (Lambda ~ K3(.,a))" % tag,
        max(abs(mp.im(r)) for r in rt) < mp.mpf(10)**(-40) and err < mp.mpf(10)**(-30)
        and sv[0]/sv[-1] < mp.mpf(10)**(-30) and sv[1]/sv[-1] > mp.mpf(10)**(-20))
example("m=7, deg G=2", '3/10', ['1/7', '2/9', '3/8', '4/7', '5/8', '7/9', '8/9'], False)
example("m=6, deg G=1", '2/5', ['1/7', '2/9', '4/7', '5/8', '7/9'], True)
print("VERDICT: Part A exact, Part B at 50 digits. A1, A4, A6 are the identities behind Lemmas 104.2 and 104.3; "
      "A2, A3 and B support Lemma 104.1(i); A5 is the independent certificate for (Z12-7) with rho = u. "
      "The script decides no leaf: Theorem 104A is a hand proof resting on the frames 86B, 90A, 92A, 84A, 92.1, "
      "102.1, 80.1. Not tested here: the conjecture F_1 = -F_0/u for session 88's F (needs CM's F_1).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 105, 2026-12-17 00:18, 15 min -->

## 1. STATE

**Headline.** I ran nothing. Session 104 is refereed and stands, with one small gap filled. New: the main case of **(Z12-R2)** (leaf L-α3Z, M = 0, Z = {1, 2}) is empty by hand proof when κ ≠ 0, and reduced to one exact gcd when κ = 0. Theorem 63A's mechanism does carry over. It is a one-line identity, the "ladder" (Lemma 105.1), and its certificate is now by hand: rows 8 and 9 force Ξ_1 ≡ 0, which forces C(u) = 0, while the class lock gives C(u) ≠ 0. The proof does not use the two node sets at all.

**Established this session.**
- **R [CHECKED].** 104.1, 104.2, 104.3 and 104A(a) to (d), re-derived. Gap filled: 104.1 needs 𝒫 ∌ 1, and 2u = 1 is excluded by the same test polynomial (section 2).
- **Lemma 105.1 (ladder) [PROOF, any explicit tableau].** Put X(v) = A(Av + c∘v) − c∘Av. If v vanishes on stages 1..m, then X(v) vanishes on stages 1..m+1 and X(v)_{m+2} = a_{m+2,m+1}·v_{m+1}·(c_{m+1} − c_{m+2}). If v ∈ E_j, then X(v) ∈ D_{j+2}.
- **Lemma 105.2 (row system, from scratch) [PROOF, given the (α3) data, 103.4 Steps 1–2, the squeeze and q_12 = 0].** In (Z12-R2) main:
  - D_5 = span(e_2, q∘P_2(c), cD(c)) and D_6 = span(e_2, q∘P_3(c), cD(c)∘P_1(c)), each as the annihilator of explicit rows. This needs neither 31A, 80.1 nor session 8; D(2u) ≠ 0 comes out.
  - (E_0), (E_1), (E2) hold in every row i ≥ 6, with all constants.
  - Rows 6, 7 give Θ(y) = 0 and λ(y) = uy/2, which together are K(u, y) = 0; a_76 stays free; D(y) ≠ 0.
  - For every row i ≥ 8: ζ′_i := Σ_{j≥8} a_ij π_4(c_j) = Θ(c_i) + λ′(c_i − 2u)(c_i − y)(Y_i − P(c_i)), with π_4 = t(t − u)(t − 2u)(t − y).
- **Proposition 105.3 (κ-dichotomy) [PROOF, given 103.4 Steps 1–2].** In (Z12-R2) main:
  - κ ≠ 0 ⇒ N = 8, so stages 3, 8, 9, 10, 11 are alone, off {0, 2u, y};
  - κ = 0 ⇒ Δ_2 = δ(e_1 − e_j) with c_j = 0, q_j = 0, j ≥ 8; stage 3 has a partner at node u; and u, 2u, y are pairwise twins.
- **Theorem 105A [PROOF]. (Z12-R2) main with κ ≠ 0 is empty.** The ladder at level 6 gives a_98 = 0, so Ξ_1(c_8) = Ξ_1(c_9) = 0. Ξ_1/(t(t − 2u)(t − y)) is a quadratic with the three roots u, c_8, c_9, so Ξ_1 ≡ 0. Comparing Ξ_1′(0) and Ξ_1′(2u) gives εK_3(0, a) + K_3(a, a) = 0, hence C(u) = 0 by 104.2. Lemma 104.1 (p = 2) gives C(u) ≠ 0.
- **Proposition 105B [PROOF of the reduction; decision NEEDS COMPUTATION, Script DE A4].** (Z12-R2) main with κ = 0 needs K_3(u, 2u) = 0 (CD's sextic) together with G(u, y) = K̃(u, y) = 0. It is empty if gcd(sextic, Res_y(G, K̃)) = 1.
- **Remark 105.4 [PROOF, in the frame of L-α].** The same argument re-proves 63A for (X1-67) and replaces BN's numerical "Ξ_1 ≢ 0" by the hand certificate.
- **(6-S), b_1 ≠ 0 [SKETCH].** With w_2 = 7 and g = 8 the ladder at level 6 applies and gives a_98·(c_8 − c_9) = 0. Going further needs 101.1's formulas.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (re-proved, 105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c); BW, BZ, CB–CG, CI |
| Z = {1,2}: R1, (Z12-d), (Z12-σ), κ0-4, κ0-7, N ≤ 8 with (Z12-7), R2 double-Radau | empty: proof / exact | 91A–93B, 103A, 104A; CO, CS, §6 |
| **(Z12-R2) main, κ ≠ 0** | **empty: proof** | 103.4 Steps 1–2, 104.1, 104.2, **105.1–105A** |
| **(Z12-R2) main, κ = 0** | **one exact gcd; DE A4 pending** | **105.3, 105B** |
| (B4) | empty: exact eliminants, 60-digit tests | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S), b_1 = 0 | empty: proof + exact | 102A; §6 |
| (6-S), b_1 ≠ 0, w_2 = 7 or 8 | candidate: two node sets; ladder lead | 101A, 102B, 105.1 |
| (6-S), w_2 = 9; (6-C) | open | 99.1, 99.2 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method. If DE A4 passes, Z = {1, 2} is empty, and the two node sets survive only in (6-S) with b_1 ≠ 0.

**Resting on, not visible to me.**
- The (α3) data: c_4 = c_5 = 2c_3, q_4 ≠ q_5, D_4 = span(e_2, q, cq), Aq = (u − c)∘q (24A, 27A). I re-checked the constants of d_3 and d_4 on stages 3 to 5.
- 103.4 Steps 1–2: Δ_2(1) ≠ 0 and c∘Δ_2 = κμ in (Z12-R2) main (checked by session 104).
- dim N_4 = 4 (17A, ChatGPT-checked); q_12 = 0 (49A); 86.2 (c_6 ≠ 0).
- I did not see whether session 103 treated κ = 0 in (Z12-R2). 105.3 and 105B treat it here.

**Agenda.**
- R: settled through 104; 105.1 to 105B unread.
- A, B, C, D, D2: settled.
- E: item 2 is half done ((Z12-R2) closed up to one gcd; (6-S) open). Items 3, 4, 5 settled (104A). Items 6, 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 122; full reissue in the last two sessions.

**Plan** (about 27 sessions left).
- 106–107: (6-S) with b_1 ≠ 0.
- 108–109: (6-S) with w_2 = 9, and (6-C).
- 110–112: |Z′| = 4 with dim W_4 = 1, and |Z′| = 5.
- 113–116: M = 1 with m = 1.
- 117–120: L-L2, L-K, L-M1m3.
- 121–122: interim G.
- 123–128: F and H.
- 129–131: G.

**Where session 106 should start.**
1. Referee 105.2 (the annihilator description of D_5 and D_6, and the constants of ζ′), then 105.3's κ = 0 branch.
2. (6-S), b_1 ≠ 0, w_2 = 7: re-derive 101.1's (E_0), (E2), (E_1w) with D_6 = span(e_2, q∘P_3(c), d_5∘P_1(c)). Apply 105.1 with v = π_4(c) − π_4(x)e_2 to rows 9 and 10 in each of the three stage orders, then look for the analogue of "Ξ_1 ≡ 0 ⇒ C(u) = 0". Here the weighted stages have q = 0, so the test must come from (E_1w) and η = Q(c) on Y.
3. (6-S), w_2 = 8: the same with stage 7 regular; the ladder starts one level lower.

```json
{"session": 105, "item": "R+E",
 "verdict": "Session 104 refereed, stands (gap filled: 2u = 1 is excluded by the same test polynomial). New hand results, leaf L-alpha3Z, sub-leaf M = 0, Z = {1,2}, piece (Z12-R2) main. Lemma 105.1 (ladder, any explicit tableau): for v vanishing on stages <= m, X(v) = A(Av + c*v) - c*Av vanishes on stages <= m+1 and X(v)_{m+2} = a_{m+2,m+1} v_{m+1} (c_{m+1} - c_{m+2}); X(v) is a defect of degree j+2 for v in E_j. Lemma 105.2: D_5 = span(e_2, q P_2(c), cD(c)) and D_6 = span(e_2, q P_3(c), cD(c) P_1(c)) re-proved as annihilators (no 31A, 80.1 or session 8; D(2u) != 0 comes out); rows 6,7 give Theta(y) = 0 and lambda(y) = uy/2 (= K(u,y) = 0), a_76 free; zeta'_i = sum_{j>=8} a_ij pi_4(c_j) = Theta(c_i) + lambda'(c_i-2u)(c_i-y)(Y_i - P(c_i)). Proposition 105.3: kappa != 0 forces N = 8 (stages 3, 8..11 alone); kappa = 0 forces Delta_2 = delta(e_1 - e_j) with c_j = 0, q_j = 0, a partner of stage 3 at node u, and u, 2u, y pairwise twins. Theorem 105A (proof): (Z12-R2) main with kappa != 0 is empty: the level-6 ladder with v = pi_4(c) - pi_4(x) e_2 gives a_98 = 0, so Xi_1(c_8) = Xi_1(c_9) = 0, so Xi_1 == 0, so eps K_3(0,2u) + K_3(2u,2u) = 0, i.e. C(u) = 0 by 104.2, against C(u) != 0 from the class lock 104.1; no use of the two node sets. This is 63A's mechanism with a hand certificate, and it re-proves 63A for (X1-67). Proposition 105B: (Z12-R2) main with kappa = 0 is empty if gcd(K_3(u,2u)/60, Res_y(G, K~)) = 1 (Script DE A4, exact, pending). Script DE also rebuilds Xi_1 at the two points from P_12 and G and compares its fifth root with BF's c*. (6-S) with b_1 != 0: the ladder gives a_98 (c_8 - c_9) = 0 when w_2 = 7 and g = 8 (sketch); the two node sets remain candidates only there. Nothing run by me.",
 "status": {"R": "settled through session 104; 105.1-105B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (Z12-R2) main empty by proof for kappa != 0 and reduced to one exact gcd (DE A4) for kappa = 0, so Z = {1,2} is empty if DE A4 passes; candidates: two node sets in (6-S) with b_1 != 0, w_2 = 7 or 8; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, (6-S) w_2 = 9, (6-C), M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 122", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6-S) with b_1 != 0, w_2 = 7 then 8: 101.1's row system with D_6, the ladder 105.1 on rows 9, 10, and a C(u)-type certificate; then (6-S) w_2 = 9 and (6-C)",
 "all_settled": false}
```

## 2. Check of the previous session

**104.1 [CHECKED].**
- (i): deg h ≤ (4 − p) + (p + 4) = 8 and deg(G·r) ≤ m + p − 1 = deg Π_* − 2. A stage of 𝒜 at node 1 contributes nothing, since r(1) = 0. The plane is span(D, D̃), since D(0) = D̃(1) = 5/126 and D(1) = D̃(0) = 1/126.
- (ii): the degrees and the sign are right.
- **Gap, filled.** The lemma needs 𝒫 ∌ 1, and 104A(a) to (c) did not show 2u ≠ 1. If 2u = 1, take r = t(t − 1)g with g ∈ P_3. Then deg(G·r) is still ≤ deg Π_* − 2, so ∫ω_0·Λ·g = 0 for all g ∈ P_3 with deg Λ ≤ 3, and Λ = 0. So 2u = 1 is impossible in each frame.

**104.2 [CHECKED].**
- From 103.2 at s = 0: K_3(0, a) = −(630/a)(5D̃ − D)(a).
- With aD′ = 5D̃ − D and (1 − a)D̃′ = D̃ − 5D, the bracket collapses to −a·D̃′·D.
- D̃ − 5D = (4/21)(1 − a)·C(a/2); I checked this at t = 0 (−4/21 on both sides).

**104.3 [CHECKED].** Θ′(0) = νD(0). The polynomial part of H′(2u) is (16 − 24 + 8)u⁴ = 0, so Θ′(2u) = 5νD̃(2u). If the leading coefficient of Θ vanished, five distinct roots would give Θ ≡ 0, against Θ′(0) ≠ 0.

**104A [CHECKED].**
- (a): κ·b_iΛ(c_i) = L²/Π_9′(c_i) follows from L·q_i = c_iΛ(c_i) and κ·b_iq_i = c_iL/Π_9′(c_i). The degree count is right.
- (b), (c), (d): the same pattern, re-derived.

No error found. The conjecture F_1 = −F_0/u remains untested.

## 3. Work

Notation: a = 2u, x = c_2, Y_i = x·q_i, P = t² − t³/(2u), π = t(t − u)(t − 2u), π_4 = (t − y)·π, D̃(t) = D(1 − t), ε = 126·D̃(a), ω_0 = t(1 − t).

### 3.1 Lemma 105.1 (ladder) [PROOF]

Let v vanish on stages ≤ m.
- (Av)_i = Σ_{j>m} a_ij v_j vanishes for i ≤ m + 1, and (Av)_{m+2} = a_{m+2,m+1}·v_{m+1}.
- Av + c∘v vanishes on stages ≤ m, so A(Av + c∘v) vanishes on stages ≤ m + 1, and at stage m + 2 it equals a_{m+2,m+1}·c_{m+1}·v_{m+1}.

Subtracting c∘Av gives the formula.

If v ∈ E_j has interpretation p, then X(v) ∈ E_{j+2} has interpretation ∫_0^t(∫_0^s p + s·p(s))ds − t∫_0^t p = 0. ∎

At level 5, with v = π(c) − π(x)e_2 and m = 5, this is the known "a_76 = 0 unless c_7 = c_6".

### 3.2 Lemma 105.2 (the row system of (Z12-R2) main) [PROOF, given the frame]

Frame:
- b_1 = b_2 = 0; c_3 = u; c_4 = c_5 = 2u with q_4 ≠ q_5; c_6 = c_7 = y ∉ {0, u, 2u}; a_76 ≠ 0.
- Δ_2(1) ≠ 0 and c∘Δ_2 = κμ with μ = b∘q (103.4).
- Δ_2 vanishes at stage 2 (because b·(c∘q) = 0) and at stage 12; q_12 = 0.

**(a) D_5.**
- If κ ≠ 0, the rows b∘c^m (m ≤ 3), Δ_2, cΔ_2 are six independent rows on stages 2..12 (Theorem S, and Δ_2 is not a multiple of cΔ_2 there).
- If κ = 0, use μ instead of cΔ_2. It is independent of the others, because q_4 ≠ q_5 excludes μ = b∘p(c) + γΔ_2.
- All six annihilate D_5, so dim D_5 ≤ 5.
- The five vectors e_2, q, cq, c²q, cD(c) lie in the annihilator: ∫t^{m+1}D = 0 for m ≤ 3; Δ_2 kills polynomials of degree ≤ 6; and b·(q∘cD(c)) = 0.
- They are independent. A relation gives l·D(1) = 0 at stage 12, then p_2(2u) = 0 from q_4 ≠ q_5, and so on.

So D_5 ⊆ span(e_2, q∘P_2(c), cD(c)).

**(b) D_6.** In the same way D_6 ⊆ Ann(b, bc, bc², Δ_2) on stages 2..12. That annihilator has dimension 7 and equals span(e_2, q∘P_3(c), cD(c)∘P_1(c)). Independence: l(1) = 0 at stage 12, and l(2u)·D(2u) = 0 at stages 4, 5, using (c) below.

**(c) Rows i ≥ 3.**
- d_3 = (x² − 2xu/3)·q and d_4 = (x³ − u²x + (ux/2)·c)∘q on stages ≥ 3. I checked these on stages 3, 4, 5, with q_3 = u²/(2x), q_4 = −2u²/x and q_5 free.
- They give **(E_0)**: ζ_i := Σ_{j≥6} a_ij π(c_j) = (u/2)(c_i − 2u)(Y_i − P(c_i)).
- By (a), d_5 = ν′·cD(c) + (quadratic)(c)∘q on stages ≥ 3. So Σ_{j≥6} a_ij c_j π(c_j) = H_0(c_i) + ν′·c_iD(c_i) + ℓ_2(c_i)·Y_i, with H_0 = t⁵/5 − 3ut⁴/4 + 2u²t³/3.
- At stages 4 and 5 the left side is 0 and Y_4 ≠ Y_5. So ℓ_2(2u) = 0 and ν′·2u·D(2u) = −H_0(2u) = 4u⁵/15.
- **Hence D(2u) ≠ 0 and ν′ = ν = 2u⁴/(15D(2u)).**
- This is **(E_1)**: Σ_{j≥6} a_ij c_j π(c_j) = H(c_i) + (c_i − 2u)·λ(c_i)·Y_i, with λ linear and λ(u) = 2H(u)/u³.
- **(E2)** is X(π(c) − π(x)e_2) = 0. That defect lies in D_5 and vanishes on stages ≤ 6, and by (a) only 0 does.

**(d) Rows 6, 7.**
- Row 6: Y_6 = P(y) and Θ(y) = 0.
- Row 7: (E_0) gives a_76·π(y) = ζ_7. (E_1) gives a_76·y·π(y) = (y − 2u)·λ(y)·(Y_7 − P(y)) = (2λ(y)/u)·ζ_7. So **λ(y) = uy/2**. (E2) holds identically.
- Then Θ(y) = H(y) − y³(y − 2u)²/4 = y·K(u, y)/(60D(2u)), so K(u, y) = 0, which is 38C's equation.
- Since 3y² − 15uy + 20u² > 0, **D(y) ≠ 0**.
- Y_7 − P(y) = 2a_76·y(y − u)/u ≠ 0, so q_6 ≠ q_7.

**(e)** Write λ = uy/2 + λ′(t − y). Since π_4 = (t − y)π vanishes at stages 6 and 7, (E_1) − y·(E_0) gives, for every i ≥ 8,

ζ′_i := Σ_{j≥8} a_ij π_4(c_j) = Θ(c_i) + λ′(c_i − 2u)(c_i − y)(Y_i − P(c_i)),

and ζ′ = Av for v = π_4(c) − π_4(x)e_2 ∈ E_4, which vanishes on stages ≤ 7. ∎

### 3.3 Proposition 105.3 (κ-dichotomy) [PROOF, given 103.4 Steps 1–2]

Preliminaries.
- N_4 = span(μ, cμ, Δ_2, κ_4) with κ_4 = e_1 − 630·b∘D(c). The dimension is 4. Δ_2(1) ≠ 0 separates Δ_2 from μ and cμ, and κ_4(12) ≠ 0.
- So the rows of N_4 that vanish at stage 12 are span(μ, cμ, Δ_2).
- μ is nonzero at the three nodes u, 2u, y.

Suppose N ≤ 7. Then all node sums of Δ_2 vanish, so some stage j ≥ 8 has c_j = 0 and Δ_2(j) ≠ 0, and κ·b_jq_j = 0.

**κ ≠ 0.** Then q_j = 0, so e_1 − e_j kills E_4 and e_1 − e_j = γΔ_2 + (α + βc)∘μ with γ ≠ 0. Multiplying by c gives (γκ + αc + βc²)∘μ = 0, which puts μ on at most two nodes. Contradiction. So κ ≠ 0 ⇒ N = 8.

**κ = 0.** Δ_2 sits on node 0. A row of span(μ, cμ, Δ_2) supported on node 0 is a multiple of Δ_2. Let G_0 be the stages ≥ 8 at node 0. For g ∈ G_0 and v ∈ E_4, v_g − v_1 is a multiple of q_g.
- If all q_g ≠ 0: two stages g, g′ give Δ_2 ∝ (e_g − e_1)/q_g − (e_g′ − e_1)/q_g′. Then Δ_2·(q∘q) = 0 forces q_g = q_g′ and Δ_2(1) = 0. One stage gives Δ_2(g)·q_g = 0. Three stages give two independent rows. All are impossible.
- So some j has q_j = 0, and Δ_2 = δ(e_1 − e_j).
- μ then lives on stages {3, …, 11} ∖ {j}, at most six node values, and kills c^k for k ≤ 5. So all its node sums vanish, and stage 3 has a partner j′ at node u.
- q_3 ≠ q_j′: otherwise e_3 − e_j′ = (α + βc)∘μ, supported on node u, would force α + βc = 0.
- For each pair at ρ ∈ {u, 2u, y}: twin_ρ = b∘Û_ρ(c) + ε_ρe_1 + γ_ρΔ_2 + (α_ρ + β_ρc)∘μ. Evaluating at another pair, where Δ_2 = 0 and the two q-values differ, gives Û_ρ(ρ′) = 0.

So u, 2u, y are pairwise twins; in particular K_3(u, 2u) = 0. ∎

### 3.4 Theorem 105A [PROOF]

Let κ ≠ 0, so N = 8.

**Frame.**
- κ = 0 would give Δ_2 = δe_1 with δ = Δ_2·1 = 0. So κ ≠ 0 is consistent, and Δ_2 has node sums L/Π_8′.
- L ≠ 0, since otherwise q_3 = 0.
- Δ_2∘q has node sums Λ/Π_7′ with deg Λ ≤ 2.
- At alone stages: L·q_i = c_iΛ(c_i) and κ·b_iΛ(c_i) = L²/Π_8′(c_i).
- Lemma 104.1 with 𝒫 = {2u, y}, m = 5, G = L²/κ applies; 2u = 1 or y = 1 is excluded as in section 2. It gives Λ ∝ k := K_3(t, a)/(t − y) and **k(1) ≠ 0, so C(u) ≠ 0**.
- So Y_i = Ŷ(c_i) at i = 3, 8, …, 11, with Ŷ = u·t·k(t)/(2k(u)).

**Step 1.** X(v) ∈ D_6 vanishes on stages ≤ 8. By 105.2(b), an element β_0e_2 + p_3(c)∘q + l(c)∘cD(c) that vanishes on stages 2..8 has:
- l(2u) = l(y) = 0, from q_4 ≠ q_5, q_6 ≠ q_7, D(2u)·D(y) ≠ 0;
- p_3 = 0 at u, 2u, y, c_8, since q_8 ≠ 0 (because L ≠ 0).

So X(v) = 0.

**Step 2.** By 105.1 at row 9: a_98·π_4(c_8)·(c_8 − c_9) = 0, so a_98 = 0 and ζ′_9 = 0. Also ζ′_8 = 0. By 105.2(e), **Ξ_1(c_8) = Ξ_1(c_9) = 0**, where Ξ_1 = Θ + λ′(t − 2u)(t − y)(Ŷ − P).

**Step 3.** Ξ_1 has degree ≤ 5 and vanishes at 0, 2u, y and u. So Ξ_1/(t(t − 2u)(t − y)) is a quadratic with the three distinct roots u, c_8, c_9. Hence Ξ_1 ≡ 0.

**Step 4.** From Ξ_1 ≡ 0:
- Ξ_1′(0) = 0 reads 5ν/126 = −λ′·u²·y·k(0)/k(u);
- Ξ_1′(2u) = 0 reads 5ν·D̃(2u) = −λ′·u²·(2u − y)·k(2u)/k(u).

ν ≠ 0, so dividing: ε·y·k(0) = (2u − y)·k(2u). That is εK_3(0, a) + K_3(a, a) = 0. By 104.2 this is D(a)·C(u) = 0, so C(u) = 0. Contradiction. ∎

**Proposition 105B.** For κ = 0, 105.2(a), (c), (d) still hold, so K(u, y) = 0, and 105.3 gives K_3(y, 2u) = 0 and K_3(u, 2u) = 0. So u is a common root of CD's sextic and Res_y(G, K̃). Script DE A4 computes the gcd.

**Remark 105.4.** In (X1-67) (b_1 ≠ 0, frame of 54.1) Steps 1 to 4 are unchanged; 104.1 allows b_1 ≠ 0. This re-proves 63A. The factor (t − c*) in BN's Ξ_2 = r(t − c*)Ξ_1 is the alternative c_9 = c_8 of the ladder.

**Answer to agenda item 2, first question.** 63A carries over to (Z12-R2) main completely. In (6-S) the ladder step carries over when stage 8 is a zero-weight stage; the certificate does not, because Ŷ is not available on weighted stages.

## 4. Computations to run

**Script DE (session 105).**

*Purpose.*
- Part A (exact):
  - A1: the identity behind 105.2(d).
  - A2: the regular-row value Y = P(c), from the d_3 and d_4 constants.
  - A3: Res_y(G, K̃) and its degree-12 factor.
  - **A4: the gcd that decides (Z12-R2) main with κ = 0.**
- Part B (70 digits): at the admissible roots of P_12, rebuild Ξ_1 from 105.2 and compare its fifth root with BF's c*; check the certificate C(u) ≠ 0.
- Part C (exact): Lemma 105.1 on a random tableau.

*Confirms / refutes.*
- A4 PASS closes (Z12-R2) main with κ = 0, given 105.3. A4 FAIL leaves it open at the common roots, which the script prints.
- B PASS confirms that my row system reproduces session 54's Ξ_1. B FAIL does not refute Theorem 105A logically, but it signals a discrepancy in (E_1) that must be found first.
- A1, A2 or C FAIL refutes 105.2 or 105.1.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp, random
from sympy import Rational as R
mp.mp.dps = 70
t, s, u, y, x, c = sp.symbols('t s u y x c')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def K(p, q): return K3.subs({t: p, s: q}, simultaneous=True)
C = 168*u**3 - 112*u**2 + 21*u - 1
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
G = sp.expand(K(y, 2*u)/60)
Kp = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
nu = 2*u**4/(15*D(2*u))
H = t**5/5 - R(3, 4)*u*t**4 + R(2, 3)*u**2*t**3 + nu*t*D(t)

# ---------------- Part A (exact) ----------------
out("A1 H(y) - y^3 (y-2u)^2/4 = y K(u,y)/(60 D(2u))  [rows 6,7: Theta(y)=0 with lambda(y)=uy/2 is 38C]",
    Z(H.subs(t, y) - y**3*(y - 2*u)**2/4 - y*Kp/(60*D(2*u))))
a2, a3, ss = sp.symbols('a2 a3 ss')
sol = sp.solve([x*a2 + u*a3 + 2*u*ss - c**2/2,
                x**2*a2 + u**2*a3 + 4*u**2*ss - c**3/3 - (x**2 - 2*x*u/3)*a2,
                x**3*a2 + u**3*a3 + 8*u**3*ss - c**4/4 - (x**3 - u**2*x + u*x*c/2)*a2],
               [a2, a3, ss], dict=True)
out("A2 a row with empty tail has x q = c^2 - c^3/(2u)  [constants of d_3, d_4]",
    len(sol) == 1 and Z(x*sol[0][a2] - (c**2 - c**3/(2*u))))
qq, rr = sp.div(sp.Poly(Kp, y), sp.Poly(y - 2*u, y))
Kt = qq.as_expr()
fl = sp.factor_list(sp.resultant(G, Kt, y), u)
print("  Res_y(G, K~): (degree, multiplicity) of factors:",
      sorted((sp.Poly(f, u).degree(), m) for f, m in fl[1]), flush=True)
P12s = [f for f, m in fl[1] if sp.Poly(f, u).degree() == 12]
out("A3 (y-2u) divides K, and Res_y(G, K~) has exactly one factor of degree 12", rr.is_zero and len(P12s) == 1)
gdeg = max(sp.gcd(sp.Poly(f, u), sp.Poly(sext, u)).degree() for f, m in fl[1])
for f, m in fl[1]:
    gg = sp.gcd(sp.Poly(f, u), sp.Poly(sext, u))
    if gg.degree() > 0:
        print("  common factor with the sextic:", gg.as_expr(), " real roots:", sp.Poly(gg, u).real_roots(), flush=True)
out("A4 K3(u,2u) = 60*sextic and gcd(sextic, Res_y(G, K~)) = 1: (Z12-R2) main with kappa = 0 is EMPTY (exact)",
    Z(K(u, 2*u) - 60*sext) and gdeg == 0)

# ---------------- Part B (70 digits): Xi_1 at the points of P_12 ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fKt = sp.lambdify((u, y), Kt, 'mpmath'); fK3 = sp.lambdify((t, s), K3, 'mpmath'); fC = sp.lambdify(u, C, 'mpmath')
Gy = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
refs = [(mp.mpf('0.232705638291241'), mp.mpf('3.32317006854381632529836417953')),
        (mp.mpf('0.441617116131536'), mp.mpf('-0.106801668982179199108534739223'))]
matched = 0
tiny = mp.mpf(10)**(-40)
for r in (sp.Poly(P12s[0], u).real_roots() if len(P12s) == 1 else []):
    u0 = mp.mpf(str(sp.N(r, 80))); a0 = 2*u0
    ys = mp.polyroots([f(u0) for f in Gy], maxsteps=1000, extraprec=600)
    hit = [i for i in range(3) if abs(mp.im(ys[i])) < tiny and abs(fKt(u0, mp.re(ys[i]))) < tiny]
    if len(hit) != 1 or max(abs(mp.im(z)) for z in ys) > tiny:
        print("  u = %s: no real pair with a real class (skipped)" % mp.nstr(u0, 15), flush=True); continue
    y0 = mp.re(ys[hit[0]]); n1, n2 = [mp.re(ys[i]) for i in range(3) if i != hit[0]]
    nu0 = 2*u0**4/(15*Dm(a0))
    Hm = lambda z: z**5/5 - 3*u0*z**4/4 + 2*u0**2*z**3/3 + nu0*z*Dm(z)
    Pm = lambda z: z**2 - z**3/(2*u0)
    km = lambda z: (z - n1)*(z - n2)
    Ym = lambda z: u0*z*km(z)/(2*km(u0))
    sl = (u0*y0/2 - 2*Hm(u0)/u0**3)/(y0 - u0)
    Th = lambda z: Hm(z) + (z - a0)*(u0*y0/2 + sl*(z - y0))*Pm(z)
    Xi = lambda z: Th(z) + sl*(z - a0)*(z - y0)*(Ym(z) - Pm(z))
    Q2 = lambda z: Xi(z)/(z*(z - a0)*(z - y0))
    pts = [mp.mpf(-2), mp.mpf(-1), mp.mpf(3)]
    V = mp.matrix(3, 3); rh = mp.matrix(3, 1)
    for i, p in enumerate(pts):
        V[i, 0] = 1; V[i, 1] = p; V[i, 2] = p*p; rh[i] = Q2(p)
    q = mp.lu_solve(V, rh)
    qf = lambda z: q[0] + q[1]*z + q[2]*z*z
    e1 = max(abs(Xi(z)) for z in (mp.mpf(0), u0, a0, y0))
    e2 = max(abs(Q2(p) - qf(p)) for p in (mp.mpf(5), mp.mpf(-3)))
    cst = q[0]/(q[2]*u0)
    cert = 126*Dm(1 - a0)*fK3(mp.mpf(0), a0) + fK3(a0, a0)
    print("  u = %s, y = %s, class {%s, %s}, C(u) = %s, eps K3(0,a)+K3(a,a) = %s, lead of Xi_1 = %s, c* = %s"
          % (mp.nstr(u0, 15), mp.nstr(y0, 15), mp.nstr(n1, 12), mp.nstr(n2, 12), mp.nstr(fC(u0), 8),
             mp.nstr(cert, 8), mp.nstr(q[2], 8), mp.nstr(cst, 30)), flush=True)
    ok = (e1 < tiny and e2 < tiny and abs(qf(u0)) < tiny and abs(q[2]) > mp.mpf(10)**(-10)
          and abs(fC(u0)) > mp.mpf(10)**(-10) and abs(cert) > mp.mpf(10)**(-10))
    for ur, cr in refs:
        if abs(u0 - ur) < mp.mpf(10)**(-12):
            matched += 1
            ok = ok and abs(cst - cr) < mp.mpf(10)**(-25)
            print("    |c* - BF's c*| = %s" % mp.nstr(abs(cst - cr), 3), flush=True)
    out("B u = %s: Xi_1 has degree 5, roots 0, u, 2u, y, c*; Xi_1 not identically 0; C(u) != 0; c* agrees with BF"
        % mp.nstr(u0, 10), ok)
out("B both reference points (u = 0.232706, 0.441617) found among the real roots of P_12", matched == 2)

# ---------------- Part C (exact): Lemma 105.1 on a random explicit tableau ----------------
random.seed(105)
sN, m = 8, 4
A = sp.zeros(sN, sN)
for i in range(1, sN):
    for j in range(i):
        A[i, j] = R(random.randint(-9, 9), random.randint(1, 9))
A[m + 1, m] = R(3, 7)
cv = A*sp.ones(sN, 1)
v = sp.Matrix([0]*m + [R(random.randint(1, 9), random.randint(1, 9)) for _ in range(sN - m)])
Av = A*v
X = A*(Av + cv.multiply_elementwise(v)) - cv.multiply_elementwise(Av)
out("C ladder: X(v) = 0 on stages <= m+1 and X(v)_{m+2} = a_{m+2,m+1} v_{m+1} (c_{m+1} - c_{m+2})",
    all(X[i] == 0 for i in range(m + 1)) and X[m + 1] == A[m + 1, m]*v[m]*(cv[m] - cv[m + 1]) and X[m + 1] != 0)
print("VERDICT: Part A and Part C exact, Part B at 70 digits. A4 decides (Z12-R2) main with kappa = 0 "
      "(given Proposition 105.3). Theorem 105A (kappa != 0) is a hand proof; B only cross-checks its row system "
      "against BF's c* and shows the certificate C(u) != 0 at the two points. Not tested here: the frame 103.4 "
      "(Delta_2(1) != 0, c*Delta_2 = kappa mu) and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 106, 2026-12-17 00:33, 15 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC, DD or DE was given to me. Session 105 is refereed and stands. New: a short device, the *weighted test*, gives one scalar equation in the weighted nodes alone, with no row unknowns. With it **(6-S) with b_1 ≠ 0 and w_2 = 7** (leaf L-α3Z, M = 0, |Z′| = 6) is empty in all three positions of w_3, and so is **w_2 = 8 with w_3 = 9**. The reduction is a hand proof. The decision is a hand evaluation at the two node sets, to five digits with margins of order 1, and Script DF repeats it at 70 digits.

**Established this session.**
- **R [CHECKED].** 105.1; 105.2 (c), (d), (e); 105.3 for κ ≠ 0; 105A Steps 1 to 4. No error.
- **Lemma 106.1 (weighted defects) [PROOF, quadrature conditions only].** Let the weighted stages other than stage 1 be five stages on distinct nonzero nodes. Then W_4 = 0. For 5 ≤ j ≤ 8, every d ∈ D_j equals n(c)∘c∘D(c) on them, with deg n ≤ j − 5, provided D ≠ 0 at j − 4 or more of the five nodes.
- **Lemma 106.2 (shift) [PROOF, any explicit tableau].** If v vanishes on stages ≤ m, then A^r v vanishes on stages ≤ m + r.
- **The weighted test.** Take v ∈ E_k with interpretation p, vanishing on stages ≤ m. On the weighted stages, (A^r v)_i = p^{(r)}(c_i) + n(c_i)c_iD(c_i), where p^{(r)} is the r-fold integral of p and deg n ≤ k + r − 5. Each weighted stage ≤ m + r gives one linear equation for n. If there are more such stages than constants, a node equation follows.
- **Proposition 106.3 [PROOF, given 99.1's (6-S) data and the (α3) data].** In (6-S) with b_1 ≠ 0:
  - D(2u) ≠ 0, ν = 2u⁴/(15D(2u)), and J_3 − νtD = −tK(u, t)/(60D(2u)), where J_3 is the double integral of π;
  - w_2 = 7 gives c_6 = c_7 = y and K(u, y) = 0; w_2 = 8 gives K(u, y) = 0 with rows 6, 7 regular.

  This re-proves 101A from Lemma 106.1 and the level-5 ladder, without 101.1.
- **Theorem 106A [PROOF of the reduction].** Write j[·,·,·] for the second divided difference.
  - (b) If w_2 = 7, then for w_3 = 8, 9 or 10: **j_4[2u, y, v_3] = 0**, with j_4 = J_4/(tD), J_4″ = π_4 = t(t − u)(t − 2u)(t − y), J_4(0) = J_4′(0) = 0.
  - (c) If w_2 = 8 and w_3 = 9: **j_3[2u, y, v_3] = 0**, with j_3 = t³(t² − 6ut + 10u²)/(120D(t)).
- **Decision [hand evaluation here; NEEDS COMPUTATION to confirm, Script DF].** At both node sets and for both choices of v_3, neither equation holds; the table is in 3.4. So (6-S) with b_1 ≠ 0 is empty for w_2 = 7, and for w_2 = 8 with w_3 = 9, given DA, DB and Appendix 4 section 6 for the list of node sets.
- **Still open in (6-S):** w_2 = 8 with w_3 = 10 (if 100.2 allows this order; I cannot see 100.2), w_2 = 9, and (6-C).
- **(Z12-R2) main, κ = 0:** DE A4 is still pending. By hand, the sextic is coprime to the quartic factor, since 126·D(2u) is irreducible with four real roots and the sextic has two. So A4 can fail only at a common root with P_12. DF Part C tests the two real roots of the sextic numerically.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (re-proved, 105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c); BW, BZ, CB–CG, CI |
| Z = {1,2}: all but (Z12-R2) main with κ = 0 | empty: proof / exact | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending; DF Part C numeric) | 105.3, 105B |
| (B4) | empty: exact eliminants, 60-digit tests | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S), b_1 = 0 | empty: proof + exact | 102A; §6 |
| **(6-S), b_1 ≠ 0, w_2 = 7** | **empty: proof + hand values; DF pending** | 99.1, 103 (level-set rule), DA/DB, **106.1–106A** |
| **(6-S), b_1 ≠ 0, w_2 = 8, w_3 = 9** | **the same** | the same |
| (6-S), b_1 ≠ 0, w_2 = 8, w_3 = 10 | candidate: the two node sets | 101A, 106.3 |
| (6-S), w_2 = 9; (6-C) | open | 99.1, 99.2 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method.

**Resting on, not visible to me.**
- 99.1's (6-S) data: T = {2}, Y on five distinct nodes, Δ_2q ≠ 0 on Y.
- 100.2, the list of admissible stage orders.
- 102A and session 103: the interior nodes of a six-node degree-8 rule with nodes 0 and 1 are 2u and the roots of G(u, ·).
- The (α3) data, and the squeeze with correction 9.
- DA, DB and Appendix 4 section 6: exactly two admissible node sets.

**Agenda.**
- R: settled through 105; 106.1 to 106A unread.
- A, B, C, D, D2: settled.
- E: item 2 is nearly done (what is left: w_2 = 8 with w_3 = 10, and DE A4). Items 3, 4, 5 settled (104A). Items 6, 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 122.

**Plan** (about 26 sessions left).
- 107: (6-S), w_2 = 8 with w_3 = 10, and w_2 = 9.
- 108: (6-C).
- 109–111: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1, by the weighted test.
- 112–115: M = 1 with m = 1.
- 116–119: L-L2, L-K, L-M1m3.
- 120–121: interim G.
- 122–127: F and H.
- 128–131: G.

**Where session 107 should start.**
1. Referee 106.1 and 106A(b) for w_3 = 10 (the only place the D_6 basis is used), and recompute one row of the table in 3.4.
2. w_2 = 8, w_3 = 10 (stage 9 = g′). With v = π(c) − π(x)e_2: (A²v)_9 = a_98·Z_0(y) and (A³v)_10 = a_{10,9}·a_98·Z_0(y) = Ω^{(3)}(v_3), a known nonzero number at the two node sets. A second relation for a_{10,9}·a_98 is needed: try (E2) in rows 9 and 10, and the column relations Δ_2A = β(c − w)Δ_2 with l_3(c_10) = w + 1.
3. w_2 = 9: the nodes are a one-parameter family, with a_98ζ_8 = −y·K(u, y)/(60D(2u)). Write the tests for A^r v with the ladder at levels 5 and 6.
4. Use 106.1 in |Z′| = 5: six weighted stages there, so the space of W_j has dimension j − 3.

```json
{"session": 106, "item": "R+E",
 "verdict": "Session 105 refereed, stands. New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-S) with b_1 != 0. Lemma 106.1 (quadrature only): if the weighted stages other than stage 1 are five stages on distinct nonzero nodes, then W_4 = 0 and every defect of degree j (5 <= j <= 8) equals n(c) c D(c) on them with deg n <= j-5. Lemma 106.2: if v vanishes on stages <= m, A^r v vanishes on stages <= m+r. Weighted test: for v in E_k with interpretation p vanishing on stages <= m, (A^r v)_i = p^(r)(c_i) + n(c_i) c_i D(c_i) on weighted stages, so each weighted stage <= m+r is one linear equation for n. Proposition 106.3 re-proves 101A this way (D(2u) != 0; K(u,v_2) = 0; c_6 = c_7 if w_2 = 7). Theorem 106A (proof of the reduction): w_2 = 7 (w_3 = 8, 9 or 10) forces the second divided difference j_4[2u,y,v_3] = 0, j_4 = J_4/(tD), J_4'' = t(t-u)(t-2u)(t-y); w_2 = 8 with w_3 = 9 forces j_3[2u,y,v_3] = 0, j_3 = t^3(t^2-6ut+10u^2)/(120 D). Hand evaluation (5 digits) at both node sets and both choices of v_3: neither holds (deviations 0.29 to 0.89 for j_4; 6.7 to 118 for 120 j_3). So (6-S) with b_1 != 0 is empty for w_2 = 7 and for w_2 = 8 with w_3 = 9, given DA/DB's two node sets; Script DF confirms at 70 digits (pending). The two node sets remain candidates only in (6-S), w_2 = 8 with w_3 = 10 (if 100.2 allows that order). Open in (6-S): that order, w_2 = 9, (6-C). (Z12-R2) main with kappa = 0: DE A4 still pending; DF Part C cross-checks it numerically. Nothing run by me.",
 "status": {"R": "settled through session 105; 106.1-106A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (6-S) with b_1 != 0 empty for w_2 = 7 and for w_2 = 8 with w_3 = 9 (proof + hand values, DF pending); candidate: the two node sets in (6-S), w_2 = 8, w_3 = 10; (Z12-R2) main kappa = 0 awaits DE A4 / DF C; open: (6-S) w_2 = 9, (6-C), |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 122", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6-S) w_2 = 8 with w_3 = 10 (second relation for a_{10,9} a_98), then w_2 = 9 and (6-C); then the weighted test in |Z'| = 5",
 "all_settled": false}
```

## 2. Check of the previous session

**105.1 [CHECKED].** Both formulas, and the interpretation of X(v), which is 0.

**105.2 [CHECKED].**
- (c): I re-derived (E_0) from the d_3 and d_4 constants. The bracket is −u²x + (ux/2)c, and −(u/2)(c − 2u)P(c) = c²(c − 2u)²/4.
- (E2): an element β_0e_2 + p_2(c)∘q + l·cD(c) of D_5 that vanishes on stages 2 to 6 is zero. The reason is at stages 4 and 5: q_4 ≠ q_5 gives p_2(2u) = 0, then l·D(2u) = 0. Stage 12 is used only for the independence of the basis. The text of 105.2 runs the two together; the conclusion is right.
- (d), (e): re-derived. A useful form: with λ(y) = uy/2, Ξ_1 = Θ_w + λ′(t − 2u)(t − y)Ŷ, where Θ_w = ∫_0^t π_4 + νtD.

**105A [CHECKED].**
- Step 1: l(2u) = l(y) = 0, and p_3 has the four roots u, 2u, y, c_8.
- Step 3: Ξ_1(u) = 0 because λ(u) = 2H(u)/u³.
- Step 4: both derivatives re-derived. H_0′(2u) = 0, (tD)′ = 5D(1 − t), and the ratio gives εK_3(0, a) + K_3(a, a) = 0.

**105.3 [CHECKED for κ ≠ 0; read for κ = 0].** The step "(γκ + αc + βc²)∘μ = 0 puts μ on two nodes" is right, since γΔ_2(1) = 1.

**105B.** Its decision is Script DE A4, whose output I was not given.

## 3. Work

Notation: a = 2u, x = c_2, π = t(t − u)(t − 2u), Z_0 = ∫_0^t π = t²(t − 2u)²/4. Weighted stages: 1, 5, w_2, w_3 and two more, ending with stage 12. Their nodes are 0, 2u, y = v_2, v_3, w, 1, which are six distinct values because b_1 ≠ 0 (Radau lock, session 23).

### 3.1 Lemma 106.1 [PROOF]

Let d ∈ D_j. For k ≤ 8 − j, c^k∘d is a defect of degree ≤ 8, so b·(c^k∘d) = 0. Defects vanish at stage 1, so Σ b_ic_i^k d_i = 0 over the five stages.

These are 9 − j independent conditions on R⁵ (Vandermonde, b_i ≠ 0).
- For j = 4 there are five conditions, so d = 0 there.
- For j ≥ 5 the solution space has dimension j − 4. The vectors c^r∘c∘D(c), r ≤ j − 5, lie in it. Indeed k + r ≤ 3 and the degree is ≤ 8, so the sum is ∫t^{k+r}·tD = 0 (tD is orthogonal to P_3).
- They are independent when D ≠ 0 at j − 4 or more of the nodes. ∎

In (6-S): D(1) ≠ 0 and D(2u) ≠ 0 (3.2), which is enough for j ≤ 6.

### 3.2 Proposition 106.3 [PROOF]

Let v³ = π(c) − π(x)e_2. It lies in E_3, since τ = −(x²/2)e_2 because T = {2}. It vanishes on stages ≤ 5.

**Stage 5.** By 106.2, (A²v³)_5 = 0. By 106.1 with j = 5, (A²v³)_i = J_3(c_i) + ν″c_iD(c_i) on weighted stages, with J_3 = t⁵/20 − ut⁴/4 + u²t³/3. Since J_3(2u) = 4u⁵/15 ≠ 0, D(2u) ≠ 0 and ν″ = −ν.

**Ladder at level 5.**
- Δ_2 is nonzero on the five nodes of Y, so Δ_2 and cΔ_2 are independent on stages 2 to 12. The squeeze gives dim D_5 ≤ 5.
- The five vectors e_2, q, cq, c²q, d_5 are independent: d_5(5) ≠ 0, q = 0 on weighted stages, and q ≠ 0 on Y. So they span D_5.
- X(v³) ∈ D_5 vanishes on stages ≤ 6. The coefficient of d_5 is zero by stage 5. The quadratic vanishes at u, 2u, c_6. So X(v³) = 0.
- Row 7 of 105.1: a_76·π(c_6)·(c_6 − c_7) = 0.

**w_2 = 7.** W_4 = 0 gives a_76π(c_6) = (Av³)_7 = Z_0(c_7) ≠ 0, so c_6 = c_7 = y. Also (A²v³)_7 = 0, so J_3(y) = νyD(y), which is K(u, y) = 0. Hence D(y) ≠ 0.

**w_2 = 8.** c_6 ≠ c_7 (both in Y), so (Av³)_7 = 0. Then (A²v³)_8 = 0 and K(u, y) = 0. ∎

With 102A and session 103, K_3(y, 2u) = 0 as well. So u is a real root of P_12, and v_3 is one of the other two roots of G(u, ·).

### 3.3 Theorem 106A [PROOF]

**(b) w_2 = 7.** Let v⁴ = π_4(c) − π_4(x)e_2 ∈ E_4. It vanishes on stages ≤ 7. So Av⁴ vanishes on stages ≤ 8 and A²v⁴ on stages ≤ 9.

A²v⁴ ∈ E_6 has interpretation J_4 = t⁶/30 − e_1t⁵/20 + e_2t⁴/12 − e_3t³/6, with e_1 = 3u + y, e_2 = 2u² + 3uy, e_3 = 2u²y. By 106.1 with j = 6, on weighted stages

(A²v⁴)_i = Ω_4(c_i) := J_4(c_i) + n(c_i)c_iD(c_i), with n linear.

Stages 5 and 7 give Ω_4(2u) = Ω_4(y) = 0, which fixes n, because D(2u)D(y) ≠ 0.
- **w_3 = 8 or 9:** (A²v⁴)_{w_3} = 0, so Ω_4(v_3) = 0.
- **w_3 = 10** (stages 8, 9 in Y):
  - dim D_6 ≤ 7 by the squeeze (correction 9). The seven vectors e_2, q∘c^k (k ≤ 3), d_5, c∘d_5 are independent, since d_5 = νcD(c) on weighted stages, 2u ≠ 1, and q ≠ 0 on five nodes. So they span D_6.
  - X(v⁴) ∈ D_6 vanishes on stages ≤ 8. Stages 5 and 7 kill the linear factor of d_5. Stages 3, 4, 6, 8 give the cubic four roots. So X(v⁴) = 0.
  - By 105.1 at row 9, a_98·v_8·(c_8 − c_9) = 0 with c_8 ≠ c_9, so (Av⁴)_9 = a_98v_8 = 0.
  - Then (A²v⁴)_10 = 0 and Ω_4(v_3) = 0.

Dividing by tD(t): the points (t, j_4(t)) for t = 2u, y, v_3 are collinear. A closed value: J_4(2u) = −4u⁵y/15, so j_4(2u) = −νy.

**(c) w_2 = 8, w_3 = 9.** From 3.2, Av³ vanishes on stages ≤ 7, A²v³ on stages ≤ 8 and A³v³ on stages ≤ 9. A³v³ ∈ E_6 has interpretation t⁴(t² − 6ut + 10u²)/120. Stages 5 and 8 fix the linear n, and stage 9 gives the collinearity of j_3 at 2u, y, v_3. ∎

### 3.4 Hand evaluation at the two node sets

Arithmetic to 8 or 9 digits, results to about 5. Two checks passed on the way: j_4(2u) = −νy at both points, and ∫_0^yπ_4 + νyD(y) = 0 to 1e-8 at both points, which is K(u, y) = 0.

| point | t | D(t) | j_4(t) | 120·j_3(t) |
|---|---|---|---|---|
| u = 0.232706 | 2u | 0.00196388 | −0.26602 | 5.5596 |
| | y = 1.336190 | 0.2653211 | −0.06913 | 4.1477 |
| | 0.156749 | −0.0019643 | 0.16124 (line: −0.33582) | −0.6808 (line: 6.0601) |
| | 0.799785 | −0.0027749 | 0.63153 (line: −0.19042) | −11.889 (line: 5.0174) |
| u = 0.441617 | 2u | −0.0033147 | 0.54914 | −81.079 |
| | y = 0.358927 | −0.0026796 | 0.32443 | −19.466 |
| | 0.118164 | 0.0032136 | −0.06922 (line: 0.22124) | 0.8477 (line: 8.827) |
| | 0.644171 | 0.0027107 | −0.44286 (line: 0.44668) | 64.919 (line: −52.99) |

"Line" is the value at v_3 of the line through the first two rows. No entry is close to its line. So 106A(b) and (c) fail for both choices of v_3 at both points.

**Consequence.** (6-S) with b_1 ≠ 0 is empty for w_2 = 7 and for w_2 = 8 with w_3 = 9. Script DF repeats the table at 70 digits and tests every real root of P_12, not only the two listed.

### 3.5 What the device does not reach

- **w_2 = 8, w_3 = 10.** (A³v³)_10 = a_{10,9}·a_98·Z_0(y). The test becomes a formula for a_{10,9}a_98, not an equation.
- **w_2 = 9.** A^r v has r − 1 or more free constants against too few weighted stages. Row or column relations are needed.
- **A lead for other leaves.** With r weighted stages besides stage 1 on distinct nonzero nodes, the defects of degree j span a space of dimension ≤ r + j − 9 on them, containing P_{j−5}(c)·cD(c). For |Z′| = 5 (r = 6) this is one more dimension than polynomial multiples of cD(c) [SKETCH].

## 4. Computations to run

**Script DF (session 106).**

*Purpose.*
- Part A (exact): G of Appendix 4 against the kernel K_3; the identities of 3.2 and 3.3; Lemma 106.2 on a random tableau.
- Part B (70 digits): at every real root of P_12 with a real class, the two tests of Theorem 106A for both choices of v_3; the six-node rule; my hand table.
- Part C (70 digits): a cross-check of DE A4. At the real roots of the sextic, K(u, y) for the twins y of 2u other than u.

*Confirms / refutes.*
- B7 PASS confirms that (6-S) with b_1 ≠ 0, w_2 = 7 is empty. B89 PASS does the same for w_2 = 8, w_3 = 9. A FAIL there names the surviving point and v_3, which would be a candidate for item 10.
- "hand values" FAIL means an arithmetic slip in 3.4; the decision is then B7 and B89 alone.
- C PASS says (Z12-R2) main with κ = 0 is empty on numbers, given 105.3; the exact certificate stays DE A4.
- An A FAIL refutes the formula it names.

*Expected time.* Under one minute.

```python
import sympy as sp, mpmath as mp, random
from sympy import Rational as R
mp.mp.dps = 70
t, s, u, y = sp.symbols('t s u y')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
Kp = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
nu = 2*u**4/(15*D(2*u))
pi3 = s*(s - u)*(s - 2*u)
J3 = sp.integrate(sp.expand((t - s)*pi3), (s, 0, t))
J4 = sp.integrate(sp.expand((t - s)*pi3*(s - y)), (s, 0, t))
T3 = sp.integrate(sp.expand((t - s)**2*pi3/2), (s, 0, t))

# ---------------- Part A (exact) ----------------
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
out("A0 G = K3(y,2u)/60 and G(u,u) = sextic",
    Z(K3.subs({t: y, s: 2*u}, simultaneous=True) - 60*G) and Z(G.subs(y, u) - sext))
out("A1 J3(2u) = 4u^5/15 and J3 - nu t D = -t K(u,t)/(60 D(2u))  [106.3]",
    Z(J3.subs(t, 2*u) - R(4, 15)*u**5) and Z(J3 - nu*t*D(t) + t*Kp.subs(y, t)/(60*D(2*u))))
out("A2 J4(2u) = -4u^5 y/15 and triple integral of pi = t^4 (t^2 - 6ut + 10u^2)/120  [106A]",
    Z(J4.subs(t, 2*u) + R(4, 15)*u**5*y) and Z(T3 - t**4*(t**2 - 6*u*t + 10*u**2)/120))
random.seed(106)
sN, m = 9, 3
A = sp.zeros(sN, sN)
for i in range(1, sN):
    for j in range(i):
        A[i, j] = R(random.randint(-9, 9), random.randint(1, 9))
v = sp.Matrix([0]*m + [R(random.randint(1, 9), random.randint(1, 9)) for _ in range(sN - m)])
A2v = A*A*v; A3v = A*A2v
out("A3 shift: A^2 v = 0 on stages <= m+2 and A^3 v = 0 on stages <= m+3  [106.2]",
    all(A2v[i] == 0 for i in range(m + 2)) and all(A3v[i] == 0 for i in range(m + 3)))
qq, rr = sp.div(sp.Poly(Kp, y), sp.Poly(y - 2*u, y))
fl = sp.factor_list(sp.resultant(G, qq.as_expr(), y), u)
P12s = [f for f, mm in fl[1] if sp.Poly(f, u).degree() == 12]
out("A4 Res_y(G, K~) has exactly one factor of degree 12", rr.is_zero and len(P12s) == 1)

# ---------------- Part B (70 digits) ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fJ4 = sp.lambdify((u, y, t), J4, 'mpmath'); fT3 = sp.lambdify((u, t), T3, 'mpmath')
Gy = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
def krel(u0, z):
    p1 = 8*u0**4*Dm(z); p2 = Dm(2*u0)*z**2*(3*z**2 - 15*u0*z + 20*u0**2)
    return abs(p1 - p2)/(abs(p1) + abs(p2))
def omega(Jf, u0, y0, z):
    a0 = 2*u0
    nA = -Jf(a0)/(a0*Dm(a0)); nB = -Jf(y0)/(y0*Dm(y0))
    p1 = Jf(z); p2 = (nA + (nB - nA)*(z - a0)/(y0 - a0))*z*Dm(z)
    return abs(p1 + p2)/(abs(p1) + abs(p2))
hand = [(mp.mpf('0.232705638291241'), [-0.26602, -0.06913, 0.16124, 0.63153], [5.5596, 4.1477, -0.6808, -11.889]),
        (mp.mpf('0.441617116131536'), [0.54914, 0.32443, -0.06922, -0.44286], [-81.079, -19.466, 0.8477, 64.919])]
tiny = mp.mpf(10)**(-40); thr = mp.mpf(10)**(-12)
found = 0; nadm = 0; bad7 = 0; bad89 = 0
for r in (sp.Poly(P12s[0], u).real_roots() if len(P12s) == 1 else []):
    u0 = mp.mpf(str(sp.N(r, 80))); a0 = 2*u0
    ys = mp.polyroots([f(u0) for f in Gy], maxsteps=2000, extraprec=800)
    for i in range(3):
        if abs(mp.im(ys[i])) > tiny or krel(u0, mp.re(ys[i])) > tiny:
            continue
        y0 = mp.re(ys[i]); oth = [ys[k] for k in range(3) if k != i]
        if (max(abs(mp.im(z)) for z in oth) > tiny or min(abs(y0), abs(y0 - u0), abs(y0 - a0), abs(Dm(a0)),
                abs(Dm(y0)), abs(oth[0] - oth[1]), abs(oth[0] - y0), abs(oth[1] - y0)) < tiny):
            print("  u = %s, y = %s: class not real or nodes not distinct (not admissible)"
                  % (mp.nstr(u0, 15), mp.nstr(y0, 15)), flush=True)
            continue
        nadm += 1
        ns = sorted([mp.re(z) for z in oth])
        J4f = lambda z: fJ4(u0, y0, z)
        T3f = lambda z: fT3(u0, z)
        nodes = [mp.mpf(0), a0, y0] + ns + [mp.mpf(1)]
        V = mp.matrix(6, 6); rh = mp.matrix(6, 1)
        for k in range(6):
            rh[k] = mp.mpf(1)/(k + 1)
            for q in range(6):
                V[k, q] = nodes[q]**k
        b = mp.lu_solve(V, rh)
        dfc = max(abs(sum(b[q]*nodes[q]**k for q in range(6)) - mp.mpf(1)/(k + 1)) for k in range(6, 9))
        pts = [a0, y0] + ns
        j4 = [J4f(z)/(z*Dm(z)) for z in pts]; m3 = [120*T3f(z)/(z*Dm(z)) for z in pts]
        r7 = [omega(J4f, u0, y0, z) for z in ns]; r89 = [omega(T3f, u0, y0, z) for z in ns]
        print("  u = %s, y = %s, class {%s, %s}; degree-8 defect of the six-node rule %s"
              % (mp.nstr(u0, 15), mp.nstr(y0, 15), mp.nstr(ns[0], 12), mp.nstr(ns[1], 12), mp.nstr(dfc, 3)), flush=True)
        print("    weights:", [mp.nstr(b[q], 8) for q in range(6)], flush=True)
        print("    j_4 at 2u, y, n1, n2:", [mp.nstr(z, 8) for z in j4], flush=True)
        print("    120 j_3 at 2u, y, n1, n2:", [mp.nstr(z, 8) for z in m3], flush=True)
        print("    relative |Omega_4(v_3)| (w_2 = 7):", [mp.nstr(z, 5) for z in r7],
              " relative |Omega^(3)(v_3)| (w_2 = 8, w_3 = 9):", [mp.nstr(z, 5) for z in r89], flush=True)
        out("B rule at u = %s is exact to degree 8" % mp.nstr(u0, 10), dfc < tiny)
        bad7 += sum(1 for z in r7 if z < thr); bad89 += sum(1 for z in r89 if z < thr)
        for ur, h4, h3 in hand:
            if abs(u0 - ur) < mp.mpf(10)**(-12):
                found += 1
                okh = all(abs(j4[k] - h4[k]) < 1e-3*(1 + abs(h4[k])) and abs(m3[k] - h3[k]) < 1e-3*(1 + abs(h3[k]))
                          for k in range(4))
                out("B hand values of session 106 reproduced at u = %s" % mp.nstr(u0, 10), okh)
print("  admissible real points of P_12 (real class, distinct nodes):", nadm, flush=True)
out("B both reference points (u = 0.232706, 0.441617) found", found == 2)
out("B7 (6-S), b_1 != 0, w_2 = 7: Omega_4(v_3) != 0 at every admissible point, both v_3: EMPTY (70 digits)",
    nadm > 0 and bad7 == 0)
out("B89 (6-S), b_1 != 0, w_2 = 8, w_3 = 9: Omega^(3)(v_3) != 0 at every admissible point, both v_3: EMPTY (70 digits)",
    nadm > 0 and bad89 == 0)

# ---------------- Part C (70 digits): cross-check of DE A4 ----------------
nk = 0; badk = 0
for r in sp.Poly(sext, u).real_roots():
    u0 = mp.mpf(str(sp.N(r, 80))); nk += 1
    ys = mp.polyroots([f(u0) for f in Gy], maxsteps=2000, extraprec=800)
    near = [z for z in ys if abs(z - u0) < tiny]; rest = [z for z in ys if abs(z - u0) >= tiny]
    vals = [krel(u0, z) for z in rest]
    print("  sextic root u = %s: other twins of 2u: %s; relative |K(u,y)|: %s"
          % (mp.nstr(u0, 15), [mp.nstr(z, 12) for z in rest], [mp.nstr(z, 5) for z in vals]), flush=True)
    if len(near) != 1 or min(vals) < thr:
        badk += 1
out("C (Z12-R2) main, kappa = 0: K(u,y) != 0 at both real roots of the sextic, for every twin y (70 digits)",
    nk == 2 and badk == 0)
print("VERDICT: Part A exact; Parts B and C at 70 digits. B7 and B89 decide (6-S) with b_1 != 0 for w_2 = 7 "
      "(w_3 = 8, 9, 10) and for w_2 = 8 with w_3 = 9, given Theorem 106A and the level-set rule (102A, 103). "
      "C is a numerical cross-check of DE A4, not an exact certificate. Not tested here: the frame 99.1, "
      "the order list 100.2, the D_6 basis used for w_3 = 10.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 107, 2026-12-17 00:51, 19 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC, DD, DE or DF was given to me. Session 106 is refereed and stands; I recomputed its whole table 3.4 by hand, independently. New: in leaf L-α3Z, sub-leaf M = 0, |Z′| = 6, branch (6-S) with b_1 ≠ 0, **every stage order with w_2 ≥ 8 is empty by a hand proof** (Theorem 107A). This covers (w_2, w_3) = (8, 9), (8, 10) and (9, 10). It uses no node list and no numbers: the adjoint row Δ_2 forces K̃(u, ·) to be linear, after division by t(t − 2u), on the three twins of 2u, and that is C(u) = 0, which makes 1 a fourth root of K_3(·, 2u). With 106A (w_2 = 7), (6-S) is empty, and the two node sets are candidates nowhere.

**Established this session.**
- **R [CHECKED].** 106.1, 106.2, 106.3, 106A(b) (including the D_6 basis for w_3 = 10) and 106A(c). One gap filled: c_6 ≠ 0. All 24 numbers of table 3.4 (D, j_4, 120·j_3 at four points per node set) agree with my recomputation to five digits.
- **Lemma 107.1 (adjoint moments) [PROOF, order conditions only, D(1)].** If v ∈ E_k (k ≤ 6) vanishes on stages ≤ m, then Σ_{i=m+1}^{11} Δ_2(i)c_i^j v_i = 0 for 0 ≤ j ≤ 6 − k. If the stages m+1..11 lie on 8 − k distinct nodes, then Δ_2(i)v_i = M/Π′(c_i) there, with Π their node polynomial.
- **Lemma 107.2 (column 10) [PROOF, given Δ_2A = β(c − w)Δ_2 from 99.1].** In (6-S), Δ_2(10) ≠ 0; and if b_10 = 0, then c_10 ≠ w.
- **Theorem 107A [PROOF, given the (6-S) data of 99.1, the (α3) data, 106.1 and 106.3].** In (6-S) with b_1 ≠ 0, the second weighted stage after stage 5 cannot be stage 8 or 9.
- **Identity (★) [PROOF, given session 103's kernel identity; Script DG checks it exactly].** K̃(u, 0)·K_3(2u, 2u) − K̃(u, 2u)·K_3(0, 2u) = 2400u³·D(2u)·C(u). It contains 104.2, which I re-derived: 126D(1 − a)K_3(0, a) + K_3(a, a) = 79380·D(a)·D′(1 − a), and D′(1 − a) = −(4/21)C(a/2).
- **Remark 107.3 [PROOF of the test; numbers by hand].** A second, independent test for the order (8, 10): j_3[2u, y, n]/j_4[2u, y, n] must agree at n = v_3 and n = w. At the two node sets 120 times this ratio is −13.56 against −20.57, and 27.47 against −132.55. So (8, 10) also fails on numbers.
- **The orders.** Stage 6 has zero weight and stage 11 is weighted (3.1). So the six arrangements of {w_2, w_3} in {7, …, 10} are all covered, whichever one 100.2 (not visible to me) excludes.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c); BW, BZ, CB–CG, CI |
| Z = {1,2}: all but (Z12-R2) main with κ = 0 | empty: proof / exact | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending; DF Part C numeric) | 105.3, 105B |
| (B4) | empty: exact eliminants, 60-digit tests | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S), b_1 = 0 | empty: proof + exact | 102A; §6 |
| (6-S), b_1 ≠ 0, w_2 = 7 | empty: proof + hand values (two independent evaluations; DF pending) | 99.1, 106.1–106A, DA/DB |
| **(6-S), b_1 ≠ 0, w_2 = 8 or 9** | **empty: proof** | 99.1, 106.1, 106.3, **107.1, 107.2, 107A** |
| (6-C) | open | 99.1, 99.2 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method, and no candidate remains.

**Resting on, not visible to me.**
- 99.1's (6-S) data: T = {2}; Y on five distinct nodes with Δ_2 ≠ 0 and q ≠ 0 there; Δ_2A = β(c − w)Δ_2.
- The (α3) data: c_3 = u, c_4 = c_5 = 2u, D_4 = span(e_2, q, cq), q_4 ≠ 0.
- Session 103's identity (s − t)K_3(s, t) = 79380[D(s)D(1 − t) − D(1 − s)D(t)], which DC and DG check, and K_3(1, 2u) = 120C(u), which AK–AR checked.
- The squeeze with correction 9, and Proposition 58.1.

**Agenda.**
- R: settled through 106; 107.1 to 107A unread.
- A, B, C, D, D2: settled.
- E: item 2 is settled, with scripts pending (the two node sets are excluded in every leaf). Items 3, 4, 5 are settled (104A). Item 6: (6-S) empty; open are (6-C), |Z′| = 5, |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 122.

**Plan** (about 25 sessions left).
- 108: (6-C).
- 109–111: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1.
- 112–115: M = 1 with m = 1.
- 116–119: L-L2, L-K, L-M1m3.
- 120–121: interim G.
- 122–127: F and H.
- 128–131: G.

**Where session 108 should start.**
1. Referee 107A. Check hardest: the exclusion of c_z = w (Lemma 107.2), the step "R has degree ≤ 3 and three roots, so R = κK_3(·, 2u)", and (★).
2. Optional: a hand proof for w_2 = 7, to remove the numbers. The pinned relations there are Δ_2(i)π_4(c_i) = M/Π′(c_i) on stages 8..11 and the moments of A v⁴ on stages 9..11 (107.1 with v⁴ = π_4(c) − π_4(x)e_2).
3. (6-C): Δ_2 sits on at most two node values with zero node sums. Apply 107.1 to Av³ and A²v³ first; with zero node sums the pinned constant M must vanish, which should force weighted values Z_0 or Ω_3 to vanish.
4. |Z′| = 5: 106.1 with six weighted stages, then 107.1.

```json
{"session": 107, "item": "R+E",
 "verdict": "Session 106 refereed, stands (gap c_6 != 0 filled; all 24 numbers of its table 3.4 recomputed by hand, agree). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-S) with b_1 != 0: every stage order with w_2 >= 8, i.e. (w_2,w_3) = (8,9), (8,10), (9,10), is EMPTY BY HAND PROOF (Theorem 107A), no node list and no numbers. Tools: Lemma 107.1 (adjoint moments): for v in E_k vanishing on stages <= m, sum_{i>m} Delta_2(i) c_i^j v_i = 0 for j <= 6-k, so on 8-k distinct nodes Delta_2(i) v_i = M/Pi'(c_i). Lemma 107.2: column 10 of Delta_2 A = beta (c-w) Delta_2 gives Delta_2(10) != 0, and c_10 != w if b_10 = 0. Proof of 107A: with v3 = pi(c) - pi(x) e_2, pi = t(t-u)(t-2u), A v3 vanishes on stages <= 7 (a_76 = 0) and equals Z_0(c) = c^2 (c-2u)^2/4 on weighted stages; A^2 v3 vanishes on stages <= 8 and equals Omega_3(c) = -c K(u,c)/(60 D(2u)) on weighted stages; the pinned moments of both on stages 8..11 and 9..11 give Omega_3/Z_0 = linear on the three weighted nodes y, v_3, w (the twins of 2u, roots of K_3(.,2u)); hence K~(u,t) + 15 D(2u) t (t-2u) l(t) = kappa K_3(t,2u); t = 0 and t = 2u give K~(u,0) K_3(2u,2u) = K~(u,2u) K_3(0,2u), which by identity (*) = 2400 u^3 D(2u) C(u) forces C(u) = 0, so K_3(1,2u) = 120 C(u) = 0 and K_3(.,2u) has four roots y, v_3, w, 1: impossible. (*) contains 104.2, re-derived here: 126 D(1-a) K_3(0,a) + K_3(a,a) = 79380 D(a) D'(1-a), D'(1-a) = -(4/21) C(a/2). Stage 6 has zero weight and stage 11 is weighted, so with 106A (w_2 = 7: proof + hand values, DF pending) all six arrangements are covered and (6-S) is empty; the two node sets (u = 0.232706, 0.441617) are candidates nowhere. Second independent numeric test for (8,10): 120 j_3[2u,y,n]/j_4[2u,y,n] at n = v_3, w must agree; values -13.56 vs -20.57 and 27.47 vs -132.55. Script DG checks (*) and the identities exactly and the numbers at 50 digits. Open in L-alpha3Z: (6-C), |Z'| = 5, |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1; (Z12-R2) main kappa = 0 awaits DE A4. Nothing run by me.",
 "status": {"R": "settled through session 106; 107.1-107A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (6-S) empty (b_1 = 0: 102A + exact; b_1 != 0: w_2 >= 8 by proof 107A, w_2 = 7 by 106A + hand values, DF pending); no candidate remains; (Z12-R2) main kappa = 0 awaits DE A4 / DF C; open: (6-C), |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 122", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6-C) with the adjoint-moment lemma 107.1 and the weighted test; then |Z'| = 5; optional hand proof for (6-S) w_2 = 7",
 "all_settled": false}
```

## 2. Check of the previous session

**106.1 [CHECKED].** For d ∈ D_j the 9 − j conditions b·(c^k d) = 0 are independent on five distinct nodes. The vectors c^{r+1}D(c), r ≤ j − 5, solve them because the degree k + r + 5 is at most 8 and tD ⟂ P_3. They are independent when cD(c) ≠ 0 at j − 4 nodes.

**106.3 [CHECKED, one gap filled].** The proof divides by π(c_6), so it needs c_6 ≠ 0. That follows from the D_4 identity

Av³ = Z_0(c) + (xu/2)(c − 2u)∘q off stage 2,

which I re-derived from stages 3 and 4. At row 6 the left side is 0, so c_6 = 0 would give q_6 = 0, against q ≠ 0 on Y. The rest stands: D(2u) ≠ 0, ν, X(v³) = 0, a_76(c_6 − c_7) = 0, and K(u, y) = 0. Also D(y) ≠ 0 holds because 3y² − 15uy + 20u² has negative discriminant.

**106A [CHECKED].**
- (b), w_3 = 10. The seven vectors are independent (weighted stages 5 and 12 kill l; then five nodes of Y kill p_3), and dim D_6 ≤ 7. Stages 5, 7 and then 3, 4, 6, 8 give X(v⁴) = 0, and row 9 gives a_98·v_8 = 0 directly.
- (c). Stands. Theorem 107A below supersedes it for the orders with w_2 = 8.

**Table 3.4 [CHECKED].** I recomputed every entry with 9-digit arithmetic: D at the eight points, j_4 and 120·j_3 at the eight points, and the four lines. All agree with session 106 to the digits it printed, for example D(y) = 0.26532112, j_4(0.799785) = 0.631526 and 120·j_3(0.644171) = 64.9193. So the decision for w_2 = 7 rests on two independent hand evaluations. Script DF is still the confirmation.

## 3. Work

### 3.1 Setting

(6-S) with b_1 ≠ 0. Notation: a = 2u, x = c_2, π = t(t − u)(t − 2u), v³ = π(c) − π(x)e_2 ∈ E_3, Z_0 = t²(t − 2u)²/4, J_3 = t³(3t² − 15ut + 20u²)/60, K = (t − 2u)K̃.

- **Weighted stages.** Stage 5 is weighted, since it shares the node 2u with stage 4 ∈ Y. Stage 6 has zero weight: otherwise W_4 = 0 gives (Av³)_6 = Z_0(c_6), the shift gives 0, and c_6 ∈ {0, 2u} repeats a weighted node. Stage 11 is weighted: otherwise Δ_2(11) = b_12a_{12,11} = 0 by D(1), against Δ_2 ≠ 0 on Y. So the weighted stages are 1, 5, 11, 12 and two of {7, …, 10}, on six distinct nodes 0, 2u, y, v_3, w = c_11, 1 (Radau lock).
- **Twins [CHECKED from the quadrature conditions].** With N the node polynomial of 2u, y, v_3, w, the polynomial t(1 − t)N·p vanishes at all weighted nodes and has degree ≤ 8 for p ∈ P_2. So N ⟂ P_2 for the weight t(1 − t), N = p_4 + γp_3, and Christoffel–Darboux gives K_3(n, 2u) = 0 at n = y, v_3, w. Since K_3(2u, 2u) > 0, K_3(·, 2u) = κ_0(t − y)(t − v_3)(t − w) with κ_0 ≠ 0.
- **Adjoint row.** Δ_2(12) = 0 and Δ_2(11) = b_11(1 − w)²/2 ≠ 0.
- **Weighted values (106.1, 106.3).** On weighted stages Av³ = Z_0(c) and A²v³ = Ω_3(c), where Ω_3 = J_3 − νtD = −tK(u, t)/(60D(2u)). Hence

Ω_3/Z_0 = −K̃(u, t)/(15·D(2u)·t(t − 2u)).

### 3.2 Lemma 107.1 (adjoint moments) [PROOF]

c^j∘v ∈ E_{k+j} ⊂ E_6 for j ≤ 6 − k, and Δ_2 annihilates E_6 (Proposition 58.1). The sum runs over stages m+1..11 because v vanishes below and Δ_2(12) = 0. On n distinct nodes, 7 − k moment conditions leave the multiples of 1/Π′ when n = 8 − k, and only zero when n ≤ 7 − k. ∎

### 3.3 Lemma 107.2 (column 10) [PROOF, given 99.1]

Column 10 of Δ_2A = β(c − w)Δ_2 reads Δ_2(11)·a_{11,10} = β(c_10 − w)·Δ_2(10). With D(1) in column 10,

Δ_2(10) = b_10(1 − c_10)²/2 − b_11(1 − w)·a_{11,10}.

- b_10 ≠ 0: if Δ_2(10) = 0 then a_{11,10} = 0, so Δ_2(10) = b_10(1 − c_10)²/2 ≠ 0. Contradiction.
- b_10 = 0: Δ_2(10) ≠ 0 on Y, so a_{11,10} ≠ 0, so β(c_10 − w) ≠ 0. ∎

### 3.4 Theorem 107A [PROOF]

**Statement.** In (6-S) with b_1 ≠ 0, stage 7 is weighted. That is, the orders (8, 9), (8, 10) and (9, 10) are empty.

**Proof.** Suppose b_7 = 0. Then stages 6, 7 ∈ Y have different nodes, and 106.3 gives a_76 = 0. So Av³ vanishes on stages ≤ 7 and A²v³ on stages ≤ 8.

Among stages 8 to 11 exactly one, z, has zero weight (z = 10, 9, 8 in the three orders). The other three, the set W, carry the nodes y, v_3, w. Write Π_3 = (t − y)(t − v_3)(t − w).

*Step 1 (moments of Av³, k = 4).* By 107.1, Σ_{i=8}^{11} ξ_i c_i^j = 0 for j ≤ 2, with ξ_i = Δ_2(i)Z_0(c_i) on W and ξ_z = Δ_2(z)(Av³)_z. Here Z_0 ≠ 0 at y, v_3, w.
- If c_z equals the node of some i_0 ∈ W, the node sums vanish, so Δ_2 = 0 at the other two stages of W.
  - If stage 11 is one of them, this contradicts Δ_2(11) ≠ 0.
  - Otherwise c_z = w. For z = 10 this is excluded by 107.2. For z = 8 or 9, stage 10 is weighted with Δ_2(10) = 0, again against 107.2.
- So the four nodes are distinct and ξ_i = m′/((c_i − c_z)Π_3′(c_i)) on W. Here m′ ≠ 0, because ξ_11 ≠ 0.

*Step 2 (moments of A²v³, k = 5).* By 107.1, Σ_{i=9}^{11} μ_i c_i^j = 0 for j ≤ 1, with μ_i = Δ_2(i)(A²v³)_i.
- Order (9, 10): the three stages are W, so Δ_2(i)Ω_3(c_i) = m/Π_3′(c_i).
- Orders (8, ·): the stages are z and the two stages of W at v_3 and w, on three distinct nodes. So Δ_2(i)Ω_3(c_i)(c_i − c_z)Π_3′(c_i) = m(c_i − y) at those two. At stage 8 the shift gives Ω_3(y) = 0.

*Step 3 (division).* Dividing Step 2 by Step 1: there is a linear polynomial l, namely (m/m′)(t − c_8) or (m/m′)(t − y), with

Ω_3(n) = Z_0(n)·l(n) for n = y, v_3, w.

*Step 4 (the cubic).* By 3.1, R(t) := K̃(u, t) + 15D(2u)·t(t − 2u)·l(t) vanishes at y, v_3, w and has degree ≤ 3. So R = κ·K_3(·, 2u). At t = 0 and t = 2u the l-term drops out:

K̃(u, 0) = κK_3(0, 2u), K̃(u, 2u) = κK_3(2u, 2u).

Hence K̃(u, 0)K_3(2u, 2u) − K̃(u, 2u)K_3(0, 2u) = 0.

*Step 5 (identity (★)).*
- K̃(u, 0) = K(u, 0)/(−2u) = −10u³/63.
- K̃(u, 2u) = ∂_tK(u, 2u) = 4u³(tD)′(2u) = 20u³D(1 − 2u), by 86.1.
- From session 103's kernel identity: K_3(0, a) = −630(5D(1 − a) − D(a))/a and K_3(a, a) = 79380(D′(a)D(1 − a) + D′(1 − a)D(a)). With aD′(a) = 5D(1 − a) − D(a) this gives 126D(1 − a)K_3(0, a) + K_3(a, a) = 79380·D(a)·D′(1 − a).
- Expanding, D′(1 − a) = 4/21 − 2a + 16a²/3 − 4a³ = −(4/21)C(a/2).

So the left side of Step 4 equals 2400u³D(2u)C(u). Since u ≠ 0 and D(2u) ≠ 0, C(u) = 0.

*Step 6.* K_3(1, 2u) = 120C(u) = 0. Then K_3(·, 2u), of degree ≤ 3, has the four distinct roots y, v_3, w, 1 and vanishes identically, against K_3(2u, 2u) > 0. ∎

**Remarks.**
- The proof never uses the list of node sets. For the orders (8, ·) it does not use K̃(u, y) = 0 beyond Ω_3(y) = 0 at stage 8.
- The end is the same as in 104A and 105A: the configuration forces C(u) = 0, where node 1 becomes a twin of 2u.
- Step 1 shows that Δ_2 ≠ 0 on the weighted stages 8 to 11, and that the zero-weight stage among them sits off the three twins.

### 3.5 Remark 107.3: a second test for (8, 10) [PROOF of the test; hand numbers]

In the order (8, 10) the vector A³v³ vanishes on stages ≤ 9. So does A²v⁴ with v⁴ = (c − y)∘π(c) − (x − y)π(x)e_2, because (Av⁴)_8 = X(v³)_8 = 0. Both lie in E_6 and are fixed on weighted stages by their zeros at stages 5 and 8 (the weighted test of 106). Δ_2 annihilates both, and Δ_2(11) ≠ 0, so the 2 × 2 determinant of their values at stages 10 and 11 vanishes:

j_3[2u, y, v_3]·j_4[2u, y, w] = j_3[2u, y, w]·j_4[2u, y, v_3].

From the recomputed table, 120·j_3[·]/j_4[·] at the two remaining twins is:

| node set | at the smaller twin | at the larger twin |
|---|---|---|
| u = 0.232706 | −13.56 | −20.57 |
| u = 0.441617 | 27.47 | −132.55 |

The test fails at both sets. It is independent of 107A's Steps 1 to 6 and uses 107.1 only for k = 6.

### 3.6 What this leaves in (6-S)

Nothing is open. For w_2 = 7 the decision is 106A with hand values; the device of 3.4 does not close it, because only two of the stages 8 to 11 are weighted and the moments are not pinned.

## 4. Computations to run

**Script DG (session 107).**

*Purpose.*
- Part A (exact): the kernel identity of session 103; K̃ at 0 and 2u; Ω_3 and Ω_3/Z_0; K_3(1, 2u) = 120C(u); D′(1 − a); identity (★).
- Part B (50 digits): the end-to-end form of Steps 4 and 5, namely that the second divided difference of g = K̃/(t(t − 2u)) on the three roots of K_3(·, 2u) equals γ times that of 1/(t(t − 2u)), with γ = 2400u³D(2u)C(u)/(K_3(2u, 2u) − K_3(0, 2u)). Then, at the two node sets (u to 15 digits), C(u) ≠ 0 and the ratios of Remark 107.3.

*Confirms / refutes.*
- A FAIL in A1 to A5 refutes the formula it names. A5 is (★), on which 107A rests.
- B1 FAIL refutes Steps 4 and 5.
- B2 PASS confirms that the two node sets violate the linearity of 107A and the test of 107.3.
- "hand ratios" FAIL means an arithmetic slip in 3.5 only.
- Not tested: the frame 99.1, Lemma 107.2, and Steps 1 to 3, which are linear algebra on paper.

*Expected time.* Under 20 seconds.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 50
t, s, u, a = sp.symbols('t s u a')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
C = 168*u**3 - 112*u**2 + 21*u - 1
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def K3a(z): return sp.expand(K3.subs({t: z, s: 2*u}, simultaneous=True))
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
qq, rr = sp.div(sp.Poly(Kp, t), sp.Poly(t - 2*u, t))
Kt = qq.as_expr()
nu = 2*u**4/(15*D(2*u))
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
Z0 = t**2*(t - 2*u)**2/4

# ---------------- Part A (exact) ----------------
out("A1 (s-t) K3(s,t) = 79380 [D(s)D(1-t) - D(1-s)D(t)]  [session 103]",
    Z((s - t)*K3 - 79380*(D(s)*D(1 - t) - D(1 - s)*D(t))))
out("A2 K = (t-2u) K~, K~(u,0) = -10u^3/63, K~(u,2u) = 20u^3 D(1-2u)",
    rr.is_zero and Z(Kt.subs(t, 0) + R(10, 63)*u**3) and Z(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)))
Om3 = J3 - nu*t*D(t)
out("A3 Z0 = int pi, J3 = int Z0, Omega_3 = -tK/(60 D(2u)), Omega_3/Z0 = -K~/(15 D(2u) t (t-2u))",
    Z(sp.integrate(s*(s - u)*(s - 2*u), (s, 0, t)) - Z0) and Z(sp.integrate(Z0.subs(t, s), (s, 0, t)) - J3)
    and Z(Om3 + t*Kp/(60*D(2*u))) and Z(Om3*15*D(2*u)*t*(t - 2*u) + Kt*Z0))
out("A4 K3(1,2u) = 120 C(u) and D'(1-a) = -(4/21) C(a/2)",
    Z(K3a(1) - 120*C) and Z(sp.diff(D(t), t).subs(t, 1 - a) + R(4, 21)*C.subs(u, a/2)))
out("A5 (*) K~(u,0) K3(2u,2u) - K~(u,2u) K3(0,2u) = 2400 u^3 D(2u) C(u)  [Theorem 107A, Step 5]",
    Z(Kt.subs(t, 0)*K3a(2*u) - Kt.subs(t, 2*u)*K3a(0) - 2400*u**3*D(2*u)*C))

# ---------------- Part B (50 digits) ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
def Cm(z): return 168*z**3 - 112*z**2 + 21*z - 1
fKt = sp.lambdify((u, t), Kt, 'mpmath')
fK3 = sp.lambdify((t, s), K3, 'mpmath')
cK3 = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(K3a(t), t).all_coeffs()]
def dd(f, p):
    return ((f(p[2]) - f(p[1]))/(p[2] - p[1]) - (f(p[1]) - f(p[0]))/(p[1] - p[0]))/(p[2] - p[0])
def twins(u0): return mp.polyroots([f(u0) for f in cK3], maxsteps=2000, extraprec=400)
def gamma(u0): return 2400*u0**3*Dm(2*u0)*Cm(u0)/(fK3(2*u0, 2*u0) - fK3(mp.mpf(0), 2*u0))
tiny = mp.mpf(10)**(-10); okB = True; ntest = 0
for uq in [R(1, 10), R(3, 20), R(3, 10), R(7, 20), R(2, 5), R(9, 20), R(11, 20), R(7, 10)]:
    u0 = mp.mpf(uq.p)/uq.q; a0 = 2*u0; r = twins(u0)
    if min(abs(r[0] - r[1]), abs(r[0] - r[2]), abs(r[1] - r[2]),
           min(abs(z) for z in r), min(abs(z - a0) for z in r)) < tiny:
        continue
    lhs = dd(lambda z: fKt(u0, z)/(z*(z - a0)), r)
    rhs = gamma(u0)*dd(lambda z: 1/(z*(z - a0)), r)
    ntest += 1
    okB = okB and abs(lhs - rhs) < mp.mpf(10)**(-30)*(1 + abs(lhs))
    print("  u = %s: dd g = %s, gamma*dd h = %s" % (uq, mp.nstr(lhs, 12), mp.nstr(rhs, 12)), flush=True)
out("B1 on the roots of K3(.,2u): dd[K~/(t(t-2u))] = gamma dd[1/(t(t-2u))], gamma ~ u^3 D(2u) C(u) (%d values of u)"
    % ntest, ntest >= 4 and okB)
hand = [(-13.56, -20.57), (27.47, -132.55)]
for k, us in enumerate(['0.232705638291241', '0.441617116131536']):
    u0 = mp.mpf(us); a0 = 2*u0; r = twins(u0)
    im = max(abs(mp.im(z)) for z in r)
    r = sorted([mp.re(z) for z in r], key=lambda z: abs(fKt(u0, z)))
    y0 = r[0]; n = sorted(r[1:])
    e1 = 3*u0 + y0; e2 = 2*u0**2 + 3*u0*y0; e3 = 2*u0**2*y0
    j4 = lambda z: (z**6/30 - e1*z**5/20 + e2*z**4/12 - e3*z**3/6)/(z*Dm(z))
    j3 = lambda z: z**4*(z**2 - 6*u0*z + 10*u0**2)/120/(z*Dm(z))
    rat = [120*dd(j3, [a0, y0, z])/dd(j4, [a0, y0, z]) for z in n]
    ddg = dd(lambda z: fKt(u0, z)/(z*(z - a0)), [y0] + n)
    ddh = dd(lambda z: 1/(z*(z - a0)), [y0] + n)
    print("  u = %s: y = %s, twins %s, %s; |K~(u,y)| = %s; C(u) = %s; dd g = %s; dd h = %s; 120 j3[]/j4[] = %s, %s"
          % (us, mp.nstr(y0, 12), mp.nstr(n[0], 12), mp.nstr(n[1], 12), mp.nstr(abs(fKt(u0, y0)), 3),
             mp.nstr(Cm(u0), 8), mp.nstr(ddg, 8), mp.nstr(ddh, 8), mp.nstr(rat[0], 8), mp.nstr(rat[1], 8)), flush=True)
    out("B2 node set %d: twins real, K~(u,y) = 0 to 1e-9, C(u) != 0, linearity of 107A violated" % (k + 1),
        im < tiny and abs(fKt(u0, y0)) < mp.mpf(10)**(-9) and abs(Cm(u0)) > mp.mpf(10)**(-3)
        and abs(ddh) > mp.mpf(10)**(-6) and abs(ddg - gamma(u0)*ddh) < mp.mpf(10)**(-25)*(1 + abs(ddg)))
    out("B2 node set %d: test of Remark 107.3 fails (ratios differ): order (8,10) excluded on numbers" % (k + 1),
        abs(rat[0] - rat[1]) > mp.mpf(10)**(-3))
    out("B2 node set %d: hand ratios of session 107 reproduced" % (k + 1),
        all(abs(rat[i] - hand[k][i]) < 1e-2*(1 + abs(hand[k][i])) for i in range(2)))
print("VERDICT: Part A exact; Part B at 50 digits, with u of the two node sets taken to 15 digits from "
      "Appendix 4. A5 is the identity (*) that Theorem 107A rests on; B1 tests Steps 4-5 end to end; "
      "B2 shows the two node sets violate 107A's linearity and the test of 107.3. Not tested: the frame "
      "99.1, Lemma 107.2 and Steps 1-3 of 107A.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```


---

<!-- session 108, 2026-12-17 01:16, 25 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DG was given to me. Session 107 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 6: **stage 6 has zero weight in both branches, for every T and every b_1** (Theorem 108A). For b_1 = 0 this is exact, by the gcd of Appendix 4, section 6. For b_1 ≠ 0 it is a proof down to the two node sets plus session 106's j_3 test, which fails there on the hand values of sessions 106 and 107. Script DH re-decides it and tries an exact certificate. The branch (6-C) is now cut by the positions (w_1, w_2, w_3) of its weighted stages; it is not closed.

**Established this session.**
- **R [CHECKED].** 107.1, 107.2, 107A Steps 1 to 6, and identity (★) with every constant. One dependency made explicit: a_76 = 0 needs the basis of D_5 from 101.1.
- **Lemma 108.1 (frame, no branch assumed) [PROOF].** For |Z′| = 6 under D(1):
  - b_11 ≠ 0, Δ_2(11) = b_11(1 − w)²/2 ≠ 0 and Δ_2(12) = 0;
  - the five weighted stages after stage 1 lie on distinct nonzero nodes, and W_4 = 0;
  - defects of degree 5 and 6 equal n(c)·cD(c) on weighted stages, with deg n ≤ 0 and ≤ 1, also when b_1 = 0;
  - a row of N_4 that vanishes at stage 12 and on Z′ is zero.
- **Theorem 108A [PROOF of the reduction; decision by numbers for b_1 ≠ 0, exact for b_1 = 0].** If stage 6 were weighted, then c_6 = 2u, stages 5 and 7 have zero weight, and exactly one stage z of {8, 9, 10} has zero weight.
  - If c_z is not a weighted node, a quadratic gets three roots and u = 0: contradiction, by proof.
  - Otherwise c_z = w, and in all three orders K̃(u, y) = 0 and j_3[2u, y, n] = 0 for two weighted nodes y ≠ n off {0, 2u, 1}. These are the equations of 106A(c).
- **Corollary 108B [PROOF of the reduction; same numbers].** 106A's j_4 test for w_1 = 5, w_2 = 7, w_3 ∈ {8, 9} never used the branch, so these orders are empty in (6-C) too. For w_3 = 10 the test holds with n = w unless Δ_2(10) ≠ 0. For b_1 = 0 every order with w_2 = 7 is empty exactly.
- **Lemma 108.2 (class rows) [PROOF, given 99.1's (6-C) conclusion].** If Δ_2 sits on two node values, each node-class part of Δ_2 lies in N_5. The class of w is {11} ∪ S′ with S′ ≠ ∅ of zero weight. Every v ∈ E_5 that vanishes on S′ vanishes at stage 11. If S′ = {s′}, then stages s′ and 11 agree on E_5 and a_11 − a_s′ ∈ N_4.
- **Remark 108.3 [PROOF].** In (6-C) with weighted stages 8, 9, 10: w ∈ {c_7, 2u}.

**(6-C) by weighted positions (w_1, w_2, w_3) ⊂ {5, …, 10}.**

| Order | Status |
|---|---|
| (6, ·, ·) | empty: 108A |
| (5, 6, ·) | impossible: proof (3.1) |
| (5, 7, 8), (5, 7, 9) | empty: 108B (numbers; exact for b_1 = 0) |
| (5, 7, 10) | open only with Δ_2(10) ≠ 0 and b_1 ≠ 0 |
| (5, 8, 9), (5, 8, 10), (5, 9, 10) | open |
| (7, 8, 9), (7, 8, 10), (7, 9, 10) | open |
| (8, 9, 10) | open; w ∈ {c_7, 2u} |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S) | empty: proof (w_2 ≥ 8; b_1 = 0); proof + hand values (w_2 = 7, b_1 ≠ 0; DF pending) | 99.1, 102A, 106A, 107A |
| **(6-C), stage 6 weighted** | **empty: proof + numbers (exact for b_1 = 0); DH** | **108.1, 108A** |
| **(6-C), (5,7,8), (5,7,9)** | **empty: same** | **106A, 108B** |
| (6-C), other orders | open (table above) | 99.1, 108.2 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method, and no candidate remains.

**Resting on, not visible to me.**
- The (α3) data (24A, 27A): c_3 = u ≠ 0; c_4 = 2u; 3, 4 ∉ T; stage 5 is at node 2u, or lies in T with x = 2u.
- Proposition 58.1 (Δ_2 ∈ N_6) and Lemma 105.1 (ladder).
- For b_1 ≠ 0: that the real solutions of G = K̃ = 0 with D(2u) ≠ 0 are the roots of P_12 (§6), and session 106's table. DH recomputes both at every real root of P_12.
- For 108.2 and 108.3: 99.1's description of (6-C).

**Agenda.**
- R: settled through 107; 108.1 to 108B unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: (6-S) empty; (6-C) cut as above; open are |Z′| = 5, |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 23 sessions left).
- 109–110: (6-C), orders with w_1 = 5 and w_2 ≥ 8, then w_1 ≥ 7.
- 111–113: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1.
- 114–116: M = 1 with m = 1.
- 117–119: L-L2, L-K, L-M1m3.
- 120: interim G.
- 121–125: F and H.
- 126–130: G.

**Where session 109 should start.**
1. Referee 108A. Check hardest Case II (three node values force c_z = w) and the three sub-cases z = 8, 9, 10.
2. (6-C), w_1 = 5, w_2 ≥ 8. Stage 5 fixes ν, and X(v³) = 0 on weighted stages. By 108.2, each E_5-vector vanishing on S′ gives V(w) = 0. Try A²v³ (so K̃(u, w) = 0) and then A³v³, as in 108A.
3. (6-C), w_1 ≥ 7. The E_4-vector v* = (Av³)_7·(c − c_6)v³ − ((c − c_6)v³)_7·Av³ vanishes on stages ≤ 7. With Δ_2 nonzero on at most two weighted stages, its pinned constant must vanish, so p*(w) = 0.

```json
{"session": 108, "item": "R+E",
 "verdict": "Session 107 refereed, stands (107.1, 107.2, 107A Steps 1-6, identity (*) with all constants; dependency made explicit: a_76 = 0 needs the D_5 basis of 101.1). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, valid in both branches (6-S)/(6-C), any T, any b_1. Lemma 108.1 (frame, proof): b_11 != 0 (else a_{12,11} = 0 by D(1) and stage 11 can be deleted, against Butcher's bound); the five weighted stages after stage 1 sit on distinct nonzero nodes; W_4 = 0; degree-5 and degree-6 defects are n(c) c D(c) on weighted stages also for b_1 = 0; a row of N_4 vanishing at stage 12 and on Z' is zero. Theorem 108A: stage 6 has zero weight. Proof of the reduction: b_6 != 0 forces c_6 = 2u, b_5 = b_7 = 0 and one zero-weight stage z in {8,9,10}; with v3 = pi(c) - (pi(x)/tau_2) tau, the E_4-vectors A v3 and (c - c_7) v3 vanish on stages <= 7, and the Delta_2-moments (107.1) on stages 8..11 give: if c_z is not a weighted node, 4(t - c_7)(t - u) - mu t(t - 2u) has three roots, so u = 0, contradiction; otherwise c_z = w, Delta_2 = 0 at the other two weighted stages, and in each order (6,8,9), (6,8,10), (6,9,10) K~(u,y) = 0 and j_3[2u,y,n] = 0 for two weighted nodes y != n (the equations of 106A(c)). Decision: b_1 = 0 exact (section 6 gcd: no two right-Radau nodes satisfy K~); b_1 != 0 by the two node sets and session 106's j_3 values (deviations 6.7 to 118, recomputed in 107). Corollary 108B: 106A's j_4 test for (w_1,w_2,w_3) = (5,7,8), (5,7,9) is branch-free, so these orders are empty in (6-C) too; (5,7,10) is empty unless Delta_2(10) != 0. Lemma 108.2 (given 99.1): in (6-C) with Delta_2 on two node values each node-class part of Delta_2 lies in N_5; a single zero-weight twin s' of stage 11 agrees with it on E_5 and a_11 - a_s' lies in N_4. Remark 108.3: in (6-C) with weighted stages 8, 9, 10, w is c_7 or 2u. (6-C) is cut by weighted positions; open orders: (5,7,10) with Delta_2(10) != 0, (5,8,9), (5,8,10), (5,9,10), (7,8,9), (7,8,10), (7,9,10), (8,9,10). Script DH recomputes P_12, tests j_3 and j_4 at every real root at 60 digits, and tries an exact certificate modulo P_12. Nothing run by me.",
 "status": {"R": "settled through session 107; 108.1-108B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (6-S) empty; (6-C): stage 6 weighted empty (108A), orders (5,7,8), (5,7,9) empty (108B), eight orders open; (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6-C) orders with w_1 = 5 and w_2 >= 8 (class rows 108.2 with A^2 v3, A^3 v3), then w_1 >= 7; then |Z'| = 5",
 "all_settled": false}
```

## 2. Check of the previous session

**107.1 [CHECKED].** c^j∘v ∈ E_{k+j} ⊂ E_6 and Δ_2(12) = 0. On 8 − k distinct nodes, 7 − k moment conditions leave the multiples of 1/Π′.

**107.2 [CHECKED].** With D(1), Δ_2(i) = b_i(1 − c_i)²/2 − Σ_{i<j<12} b_j(1 − c_j)a_{ji}. I re-derived this; it gives both cases of the lemma.

**107A [CHECKED].**
- *Step 0.* a_76 = 0 comes from X(v³) ≡ 0. That needs D_5 = span(e_2, q∘P_2(c), d_5) on all stages (101.1), then stage 5 (β = 0) and stages 3, 4, 6 (q ≠ 0 on three nodes). Session 107 cites 106.3 for this; the dependency on 101.1 should be listed.
- *Steps 1 to 3.* All three orders re-derived. The zero-weight stage z cannot share a node with a weighted stage of 8..11, in each sub-case by Δ_2(11) ≠ 0 or by 107.2. The pinned forms and the linear l are (m/m′)(t − c_8) for (9, 10) and (m/m′)(t − y) for (8, ·).
- *Step 4.* Ω_3/Z_0 = −K̃/(15D(2u)t(t − 2u)) recomputed. R has degree ≤ 3 and three distinct roots; the elimination of κ also holds for κ = 0.
- *Step 5.* K̃(u, 0) = −10u³/63; K̃(u, 2u) = 4u³(tD)′(2u) = 20u³D(1 − 2u), using (tD)′ = 5D(1 − t), which I re-proved by orthogonality. D′(1 − a) = 4/21 − 2a + 16a²/3 − 4a³ = −(4/21)C(a/2). The constant is 10·79380·4/(63·21) = 2400.
- *Step 6.* Stands.

**Remark 107.3.** Read, not recomputed.

## 3. Work

### 3.1 Lemma 108.1 (frame for |Z′| = 6) [PROOF]

Setting: 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, and six zero weights among stages 2 to 12.

- **(a) b_11 ≠ 0.** If b_11 = 0, column 11 of D(1) gives b_12·a_{12,11} = 0. Then stage 11 has zero weight and no later row uses it. Deleting it leaves an 11-stage method of order 9, against Butcher's bound. Hence w = c_11 and Δ_2(11) = b_11(1 − w)²/2.
- **(b) Nodes.** The weighted stages form a rule exact to degree 8, so at least five node values carry nonzero node weight.
  - b_1 = 0: five stages, hence five distinct nodes. One is 1, so they are 1 and 1 − ξ with D(ξ) = 0; all are nonzero.
  - b_1 ≠ 0: six stages. If two shared a node, all five node weights would be nonzero and the rule would be the right-Radau rule, which has no node 0. So there are six distinct nodes, and w ≠ 1.
- **(c) Weighted values.** For d ∈ D_j, the conditions b·(c^k d) = 0 (k ≤ 8 − j) hold on five distinct nodes. So W_4 = 0. The vectors c^{r+1}D(c), r ≤ j − 5, solve them. For j = 5, 6 they are independent, because cD(c) ≠ 0 at two or more weighted nodes: D(1) ≠ 0, and D(t) ≢ D(1 − t). So a degree-5 defect is ν·cD(c) on weighted stages, and a degree-6 defect is n(c)·cD(c) with n linear.
- **(d) Injectivity.** A row of N_4 that vanishes on Z′ and at stage 12 is carried by stage 1 and four weighted stages, on five distinct nodes, and kills 1, c, …, c⁴. So it is zero. ∎

**Notation.** x = c_2, π = t(t − u)(t − 2u), and v³ = π(c) − (π(x)/τ_2)·τ ∈ E_3 with interpretation π. By the (α3) data v³ vanishes on stages ≤ 5: at stage 5 either c_5 = 2u, or 5 ∈ T and then x = 2u, π(x) = 0. On weighted stages v³ = π(c). Z_0 = ∫π = t²(t − 2u)²/4, J_3 = ∫Z_0, and J_3^{(1)} = ∫J_3 = t⁴(t² − 6ut + 10u²)/120.

**Low stages [PROOF].** Av³ vanishes on stages ≤ 6 and equals Z_0(c) on weighted stages.
- If b_6 ≠ 0, then Z_0(c_6) = 0, so c_6 = 2u.
- Stages 5 and 6 are not both weighted, since they would share the node 2u.
- If b_5 ≠ 0: A²v³ = J_3(c) + ν·cD(c) on weighted stages. Stage 5 gives D(2u) ≠ 0 and ν, because J_3(2u) = 4u⁵/15 ≠ 0. The cross-multiplied zero condition at a node t is K(u, t) = 0.

### 3.2 Theorem 108A [PROOF of the reduction]

**Statement.** In the setting of 108.1 with the (α3) data, b_6 = 0. This holds unconditionally if b_1 = 0. If b_1 ≠ 0 it holds given that the j_3 test fails at the real roots of P_12.

**Proof.** Suppose b_6 ≠ 0.

*Step 1.* c_6 = 2u and b_5 = 0. So v³ vanishes on stages ≤ 6 and Av³ on stages ≤ 7. If b_7 ≠ 0, then Z_0(c_7) = 0 and c_7 ∈ {0, 2u} repeats a weighted node or is zero. So b_7 = 0. The zero-weight stages are 2, 3, 4, 5, 7 and one z ∈ {8, 9, 10}. Let W be the three weighted stages of 8..11; their nodes are distinct and not in {0, 2u}, so Z_0 ≠ 0 there. Stage 6 fixes ν, and D(2u) ≠ 0.

*Step 2 (moments).* Q := Av³ and P := (c − c_7)∘v³ lie in E_4 and vanish on stages ≤ 7. By 107.1, Σ_{i=8}^{11} Δ_2(i)V_i c_i^j = 0 for j ≤ 2 and V ∈ {Q, P}. On W, Q = Z_0(c) and P = (c − c_7)π(c).

*Case I: c_z is not a node of W.* There are four distinct nodes, so Δ_2(i)V_i = M_V/Π_4′(c_i). M_Q ≠ 0 because Δ_2(11)Z_0(w) ≠ 0. Dividing on W:

4M_Q(n − c_7)(n − u) = M_P·n(n − 2u) at the three nodes n of W.

A quadratic with three roots vanishes identically. So M_P = 4M_Q, then c_7 = u, then c_7·u = 0, and u = 0. Contradiction.

*Case II: c_z is the node of some i_0 ∈ W.* Three node values and three moments force zero node sums. The two stages of W alone at their nodes have Δ_2(i)Z_0(c_i) = 0, so Δ_2(i) = 0 there. Since Δ_2(11) ≠ 0, i_0 = 11. So **c_z = w, and Δ_2 = 0 at the two weighted stages of {8, 9, 10}.**

*Step 3 (the three orders).* A²v³ ∈ E_5 vanishes on stages ≤ 8 and A³v³ ∈ E_6 on stages ≤ 9. On weighted stages A³v³ = J_3^{(1)}(c) + n(c)·cD(c) with n linear.
- z = 10 (weighted 8, 9). Stage 8 gives K(u, c_8) = 0. Stages 6, 8, 9 are zeros of A³v³.
- z = 9 (weighted 8, 10). Stage 8 gives K(u, c_8) = 0. Δ_2·A³v³ = Δ_2(10)(…) + Δ_2(11)(A³v³)_11 with Δ_2(10) = 0, so (A³v³)_11 = 0. The zeros are at 2u, c_8, w.
- z = 8 (weighted 9, 10). 107.1 for A²v³ on stages 9..11, with Δ_2(9) = Δ_2(10) = 0, gives (A²v³)_11 = 0, so K(u, w) = 0. In the same way (A³v³)_11 = 0. The zeros are at 2u, w, c_9.

In each order, with y the node where K vanishes and n the third zero:

K̃(u, y) = 0 and j_3[2u, y, n] = 0, with j_3 = J_3^{(1)}/(tD).

D ≠ 0 at y and n, because t² − 6ut + 10u² and 3t² − 15ut + 20u² have negative discriminants.

*Step 4 (decision).*
- b_1 = 0: 2u and y are distinct right-Radau nodes with K̃(u, y) = 0. Section 6 of Appendix 4 excludes this exactly (S2 = K, session 103). DH Part D recomputes that gcd.
- b_1 ≠ 0: the six weighted nodes are 0, 2u, y, n, n′, 1, so y, n, n′ are the roots of K_3(·, 2u) (107's 3.1). Then G(u, y) = 0 = K̃(u, y) with D(2u) ≠ 0, so P_12(u) = 0. At the two node sets, session 106's table gives j_3[2u, y, n] ≠ 0 for both choices of n (120·j_3 deviates by 6.7 to 118). ∎

**Remarks.**
- Case I needs no branch, no T and no weights beyond 108.1. It is the mechanism of 107A, one level lower.
- For b_1 ≠ 0 the decision is numeric. DH Part B tests every real root of P_12, and Part C tries an exact certificate.

### 3.3 Corollary 108B [PROOF of the reduction]

Let b_5 ≠ 0 and b_7 ≠ 0. X(v³) is a degree-5 defect that vanishes at stage 5, so it vanishes on weighted stages. By 105.1, X(v³)_7 = a_76·v³_6·(c_6 − c_7). Since (Av³)_7 = a_76·v³_6 = Z_0(c_7) ≠ 0, we get c_6 = c_7 =: y and K̃(u, y) = 0. Then v⁴ = (c − y)∘v³ vanishes on stages ≤ 7, and A²v⁴ ∈ E_6 vanishes on stages ≤ 9. It equals J_4(c) + n(c)·cD(c) on weighted stages, where J_4″ = t(t − u)(t − 2u)(t − y).
- w_3 ∈ {8, 9}: zeros at 2u, y, v_3 give j_4[2u, y, v_3] = 0. No branch property is used, so 106A's decision carries to (6-C).
- w_3 = 10: Δ_2·A²v⁴ = Δ_2(10)(A²v⁴)_10 + Δ_2(11)(A²v⁴)_11. If Δ_2(10) = 0, then j_4[2u, y, w] = 0, which fails on the same table. Open only if Δ_2(10) ≠ 0.
- b_1 = 0: K̃(u, y) = 0 on two right-Radau nodes is already impossible. ∎

### 3.4 Lemma 108.2 (class rows) [PROOF, given 99.1]

Hypothesis (99.1, branch (6-C)): Δ_2 is carried by stages at node values in a set Λ ∋ w with |Λ| ≤ 2, and its node sums vanish.

- **(a)** Let |Λ| = 2 and let δ_n be the part of Δ_2 at node n. For v ∈ E_5, Δ_2·v = 0 and Δ_2·(c∘v) = 0. These read δ_w·v + δ_λ·v = 0 and w·δ_w·v + λ·δ_λ·v = 0, so δ_w, δ_λ ∈ N_5. If |Λ| = 1, Δ_2 itself is a single-node row of N_6.
- **(b)** The class of w is {11} ∪ S′. The stages of S′ have zero weight, because weighted nodes are distinct and w ≠ 0. S′ ≠ ∅ because the node sum vanishes.
- **(c)** For v ∈ E_5: v_11 = Σ_{S′} θ_i v_i with Σθ_i = 1. If v vanishes on S′, then v_11 = 0. If S′ = {s′} is a single stage, then v_{s′} = v_11 for every v ∈ E_5, so stages s′ and 11 agree on E_5. For x ∈ E_4 we have Ax ∈ E_5, hence (Ax)_11 = (Ax)_{s′}, which says a_11 − a_{s′} ∈ N_4. ∎

### 3.5 Remark 108.3 (the order (8,9,10) in (6-C)) [PROOF, given 107.1 and 108.1]

Assume (6-C) with zero-weight stages 2..7, so stages 8, 9, 10, 11 are weighted at four distinct nonzero nodes (108.1).

- **Support of Δ_2.** Δ_2 is carried by at most two node values Λ ∋ w = c_11. Since the nodes of 8, 9, 10 are distinct, at most one of these stages, say stage s with node λ ≠ w, carries Δ_2.
- **Moments.** Let V ∈ E_5 vanish on stages ≤ 7. Lemma 107.1 with k = 5 gives the moments j = 0, 1:
  Δ_2(11)·V_11·w^j + Δ_2(s)·V_s·λ^j = 0 for j = 0, 1.
  Since λ ≠ w and Δ_2(11) ≠ 0, this forces V_11 = 0. If no stage s exists, j = 0 alone gives the same.
- **Choice of V.** Take V = (c − c_7)∘Av³. It lies in E_5, because Av³ ∈ E_4. It vanishes on stages ≤ 7, because Av³ vanishes on stages ≤ 6 and the factor kills stage 7. On weighted stages Av³ = Z_0(c) exactly, since the correction n has degree ≤ 3 + 1 − 5 < 0.
- **Conclusion.** V_11 = (w − c_7)·w²(w − 2u)²/4 = 0, and w ≠ 0, so **w ∈ {c_7, 2u}**. ∎

This is the restriction entered for (8,9,10) in the STATE table. The two sub-cases are not closed here:

- w = 2u puts stage 11 at the node of stage 4.
- w = c_7 makes stage 7 a zero-weight twin of stage 11, which is the situation of Lemma 108.2(c) with s′ = 7.

Both go to session 109 [NEEDS COMPUTATION or a further hand argument].

## 4. Computations to run

### Script DH (session 108)

**Purpose.**

- **Part A (exact)** checks the formulas used in 108A:
  - A1: K_3(y, 2u) is a constant multiple of G(u, y) from Appendix 4 §6.
  - A2: Z_0, J_3, J_3^{(1)} and the cross-multiplication identity J_3(t)·2uD(2u) − J_3(2u)·tD(t) = −(ut/30)K(u,t).
  - A3: the Case-I quadratic vanishes identically only if u = 0.
  - A4: Res_y(G, K̃) has a degree-12 factor besides u and 126·D(2u). Any further factor is printed and its real roots are also tested in Part B.
- **Part B (60 digits)** decides 108A for b_1 ≠ 0 and the j_4 test of 106A/108B. At every real root u of the non-trivial factors it finds the twin y with K̃(u,y) = 0, then requires K̃ ≠ 0 at the other two twins and a nonzero relative second divided difference of j_3 and of j_4 on (2u, y, n) for both other twins n.
- **Part D (exact)** re-derives the b_1 = 0 case: no two distinct right-Radau nodes 2u, y satisfy K̃(u,y) = 0.
- **Part C** (an exact certificate modulo P_12) is left out to keep the run time safe. Part B's verdict is therefore numeric.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, aa = sp.symbols('t s u y aa')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------- Part A (exact) ----------------
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
ratio = sp.cancel(sp.expand(K3.subs({t: y, s: 2*u}, simultaneous=True))/G)
out("A1 K_3(y,2u) = const * G(u,y) of Appendix 4 section 6 (ratio = %s)" % ratio,
    ratio.is_number and ratio != 0)
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
qq, rr = sp.div(Kp, t - 2*u, t)
Kt = sp.expand(qq)
Z0 = sp.integrate(s*(s - u)*(s - 2*u), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
J31 = sp.integrate(J3.subs(t, s), (s, 0, t))
out("A2 K = (t-2u)K~; Z0 = t^2(t-2u)^2/4; J3(2u) = 4u^5/15; "
    "J3*2u*D(2u) - J3(2u)*t*D = -(u t/30)K; J3^(1) = t^4(t^2-6ut+10u^2)/120",
    Z(rr) and Z(Z0 - t**2*(t - 2*u)**2/4) and Z(J3.subs(t, 2*u) - R(4, 15)*u**5)
    and Z(J3*2*u*D(2*u) - J3.subs(t, 2*u)*t*D(t) + u*t*Kp/30)
    and Z(J31 - t**4*(t**2 - 6*u*t + 10*u**2)/120))
m_, c_ = sp.symbols('m_ c_')
sol = sp.solve(sp.Poly(4*(t - c_)*(t - u) - m_*t*(t - 2*u), t).all_coeffs(), [m_, c_, u], dict=True)
out("A3 Case I: 4(t-c7)(t-u) - mu*t(t-2u) == 0 forces u = 0 (solutions: %s)" % sol,
    len(sol) > 0 and all(sp.simplify(d.get(u, sp.Symbol('free'))) == 0 for d in sol))
fl = sp.factor_list(sp.resultant(G, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); P12 = None; others = []
for f, e in fl[1]:
    d = sp.Poly(f, u).degree()
    triv = Z(f - u) or Z(f - quart) or Z(f + quart)
    print("  factor of degree %d, exponent %d%s" % (d, e, " (u or 126 D(2u))" if triv else ""), flush=True)
    if triv: continue
    others.append(f)
    if d == 12: P12 = f
out("A4 Res_y(G, K~) has a degree-12 factor P_12 besides u and 126 D(2u)", P12 is not None)
if len(others) != 1:
    print("NOTE  %d non-trivial factors; Part B tests the real roots of all of them" % len(others), flush=True)

# ---------------- Part B (60 digits): every real root of the non-trivial factors ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fKt = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
def rel(f, p):
    d1 = (f(p[1]) - f(p[0]))/(p[1] - p[0]); d2 = (f(p[2]) - f(p[1]))/(p[2] - p[1])
    return abs(d2 - d1)/(abs(d1) + abs(d2))
roots = []
for f in others:
    roots += [mp.mpf(str(sp.N(r, 70))) for r in sp.Poly(f, u).real_roots()]
tiny = mp.mpf(10)**(-25); okB = True
for u0 in roots:
    try:
        a0 = 2*u0
        tw = sorted(mp.polyroots([g(u0) for g in cG], maxsteps=2000, extraprec=600),
                    key=lambda z: abs(fKt(u0, z)))
        y0 = tw[0]
        e1 = 3*u0 + y0; e2 = 2*u0**2 + 3*u0*y0; e3 = 2*u0**2*y0
        j3 = lambda z: z**3*(z**2 - 6*u0*z + 10*u0**2)/(120*Dm(z))
        j4 = lambda z: (z**5/30 - e1*z**4/20 + e2*z**3/12 - e3*z**2/6)/Dm(z)
        realtw = max(abs(mp.im(z)) for z in tw) < tiny
        kv = [abs(fKt(u0, z)) for z in tw]
        r3 = [rel(j3, [a0, y0, z]) for z in tw[1:]]; r4 = [rel(j4, [a0, y0, z]) for z in tw[1:]]
        print("  u = %s: y = %s, other twins %s, %s (all real: %s)" % (mp.nstr(u0, 15), mp.nstr(y0, 15),
              mp.nstr(tw[1], 15), mp.nstr(tw[2], 15), realtw), flush=True)
        print("     |K~| at twins = %s, %s, %s; rel dd j3 = %s, %s; rel dd j4 = %s, %s" % (mp.nstr(kv[0], 3),
              mp.nstr(kv[1], 3), mp.nstr(kv[2], 3), mp.nstr(r3[0], 6), mp.nstr(r3[1], 6),
              mp.nstr(r4[0], 6), mp.nstr(r4[1], 6)), flush=True)
        good = kv[0] < mp.mpf(10)**(-20) and kv[1] > mp.mpf(10)**(-8) and min(r3 + r4) > mp.mpf(10)**(-8)
    except Exception as ex:
        print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
    okB = okB and good
out("B at every real root (%d found): exactly one twin y with K~(u,y) = 0, and the second divided differences "
    "j_3[2u,y,n], j_4[2u,y,n] are nonzero for both other twins n" % len(roots), len(roots) >= 2 and okB)

# ---------------- Part D (exact): b_1 = 0 ----------------
q = lambda z: D(1 - z)
dq = sp.div(sp.expand(q(y) - q(aa)), y - aa, y, aa)[0]
r0 = sp.resultant(dq, sp.expand(Kt.subs({u: aa/2, t: y}, simultaneous=True)), y)
g0 = sp.gcd(sp.Poly(sp.together(r0).as_numer_denom()[0], aa), sp.Poly(sp.expand(126*q(aa)), aa))
out("D no two distinct right-Radau nodes 2u, y satisfy K~(u,y) = 0 (gcd degree %d)" % g0.degree(),
    g0.degree() == 0)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6): Parts A and D are exact; Part B is numeric at 60 digits and "
      "decides Theorem 108A for b_1 != 0 and the j_4 test of 106A/108B at every real root of the non-trivial "
      "factors of Res_y(G, K~). Not tested: Lemma 108.1, Cases I/II and Step 3 of 108A, Lemma 108.2, "
      "Remark 108.3 (linear algebra on paper), and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**

- **A1–A3 FAIL** refutes the named formula. A1 is expected to print the ratio 60. A3 is expected to print the single solution μ = 4, c_7 = 0, u = 0.
- **A4 FAIL** means the factorisation recalled from Appendix 4 §6 is not what the script finds. Part B still runs on whatever non-trivial factors exist, and the factor degrees are printed.
- **B PASS** confirms 108A for b_1 ≠ 0 and the j_4 test of 106A/108B, numerically with a margin of 1e-8 at 60 digits. This holds at every real root, so no admissibility filter on u is relied on.
- **B FAIL** at some real root u means that root survives the j_3 or j_4 test, or has two twins on K̃ = 0, or could not be evaluated. Then 108A/108B are undecided at that u and it becomes a candidate to follow under item 10. The printed lines show which twin and which test.
- **D FAIL** would reopen the b_1 = 0 case of 108A.

**Expected values in Part B.** The two node sets u ≈ 0.232705638291241 (y ≈ 1.33618959076265) and u ≈ 0.441617116131536 (y ≈ 0.358927336423818) should appear among the printed roots [NEEDS COMPUTATION].

**Expected time.** Under 3 minutes. The resultant of two cubics in y and one degree-12 real-root isolation dominate.


---

<!-- session 109, 2026-12-17 01:27, 11 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DH was given to me. Session 108 is refereed and stands, with one small gap filled. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 6, branch (6-C): the three orders (w_1, w_2, w_3) = (5,8,9), (5,8,10), (5,9,10) are reduced to one configuration, (B1). Everything else in these orders is empty: exactly for b_1 = 0, and for b_1 ≠ 0 by a proof down to the two node sets plus hand numbers (four new values here, and session 106's j_4 table). Script DI re-decides the new values at 60 digits.

**Established this session.**
- **R [CHECKED].** 108.1, 108A (Cases I and II, the three sub-cases of Step 3), 108B, 108.2, 108.3. Gap filled in 108.1(c): for b_1 ≠ 0, D ≠ 0 at every interior weighted node (section 2).
- **Lemma 109.1 [PROOF, given 108.1 and Lemma 105.1].** Let b_5 ≠ 0. On weighted stages X(v³) = 0, A²v³ = Ω(c) with Ω(t) = −tK(u,t)/(60D(2u)), and A(c∘v³) = c∘Z_0(c) − Ω(c). If c_6 = c_7 = λ, then v⁴ = (c − λ)∘v³ vanishes on stages ≤ 7, Av⁴ ∈ E_5 vanishes on stages ≤ 8, and on weighted stages
  Av⁴ = c(c − 2u)·T_λ(c)/(60D(2u)), with **T_λ(t) = K̃(u,t) + 15D(2u)·t(t − 2u)(t − λ)**.
- **Lemma 109.2 (moment split) [PROOF, given 107.1 and "Δ_2 sits on at most two node values"].** Let S be the set of stages of 8..11 where Δ_2 ≠ 0, and let V ∈ E_5 vanish on stages ≤ 7. If S ∖ {11} has no stage at node w, then V_11 = 0. If a weighted s ∈ S ∖ {11} exists, then V_s = 0.
- **Theorem 109A [PROOF of the reduction; decision exact for b_1 = 0, by hand numbers for b_1 ≠ 0].** In (6-C) with b_5 ≠ 0 and b_6 = b_7 = 0, let z be the zero-weight stage of {8, 9, 10}. Then
  **(B1): c_z = w, Δ_2(z) ≠ 0, and Δ_2 = 0 at both weighted stages of {8, 9, 10}.**
  Every other configuration forces c_6 = c_7 = λ with K̃(u, λ) = 0, where λ is w or the node of a weighted stage of 8..10. For b_1 = 0 that is impossible (the exact gcd of Appendix 4, section 6). For b_1 ≠ 0 it puts (u, λ) at the two node sets with λ = y, and one more equation is then needed: T_y(n) = 0 or j_4[2u, y, n] = 0 at another twin n.
  - T_y(n) by hand (4 digits): +0.00193 and −0.00521 at set 1; −0.00255 and −0.00632 at set 2. None is zero.
  - j_4[2u, y, n] ≠ 0 is session 106's table (DF and DH pending).

**(6-C) by weighted positions.**

| Order | Status |
|---|---|
| (6, ·, ·); (5, 6, ·) | empty: 108A; 3.1 of session 108 |
| (5,7,8), (5,7,9) | empty: 108B (numbers; exact for b_1 = 0) |
| (5,7,10) | open only with Δ_2(10) ≠ 0 and b_1 ≠ 0 |
| (5,8,9), (5,8,10), (5,9,10) | **open only in (B1); the rest empty: 109A** |
| (7,8,9), (7,8,10), (7,9,10) | open |
| (8,9,10) | open; w ∈ {c_7, 2u} (108.3) |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S) | empty: proof (w_2 ≥ 8; b_1 = 0); proof + hand values (w_2 = 7, b_1 ≠ 0; DF pending) | 99.1, 102A, 106A, 107A |
| (6-C): stage 6 weighted; (5,7,8); (5,7,9) | empty: proof + numbers (exact for b_1 = 0); DH pending | 108.1, 108A, 108B |
| **(6-C): (5,8,9), (5,8,10), (5,9,10) off (B1)** | **empty: proof + hand numbers (exact for b_1 = 0); DI pending** | **109.1, 109.2, 109A; 106's table** |
| (6-C): (B1); (5,7,10) with Δ_2(10) ≠ 0; w_1 ≥ 7 | open | 99.1, 108.2, 108.3 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method, and no candidate remains. (B1) is a shape, not a candidate: stage z is a zero-weight partner of stage 11 at the same node.

**Resting on, not visible to me.**
- The (α3) data (24A, 27A): c_3 = u ≠ 0, c_4 = 2u; 3, 4 ∉ T; τ is a multiple of 1_T; stage 5 is at node 2u or in T with c_2 = 2u.
- Proposition 58.1 (Δ_2 ∈ N_6) and Lemma 105.1 (ladder).
- 99.1: in (6-C), Δ_2 sits on at most two node values. Nothing else of (6-C) is used.
- Session 103: for b_1 ≠ 0 the three weighted nodes off {0, 2u, 1} are the roots of K_3(·, 2u).
- Appendix 4, §6: the real solutions of G = K̃ = 0 with D(2u) ≠ 0 lie at roots of P_12, and the exact gcd for right-Radau pairs.
- Session 106's table of j_4[2u, y, n].

**Agenda.**
- R: settled through session 108; 109.1 to 109A unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: (6-S) empty; (6-C) as in the table; open are |Z′| = 5, |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 22 sessions left).
- 110: (B1) and (5,7,10).
- 111: (6-C) with w_1 ≥ 7.
- 112–114: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1.
- 115–116: M = 1 with m = 1.
- 117–119: L-L2, L-K, L-M1m3.
- 120: interim G.
- 121–125: F and H.
- 126–130: G.

**Where session 110 should start.**
1. Referee 109.2 and the six sub-cases of 109A (3.3). Check hardest the two uses of "the other weighted stage has Δ_2 = 0".
2. (B1). On stages 8..11, Δ_2 sits on {z, 11} only. So for every V ∈ E_6 that vanishes on stages ≤ 7, Δ_2(z)V_z + Δ_2(11)V_11 = 0; if V also vanishes at z, then V_11 = 0.
   - z = 8: A³v³ gives (A³v³)_11 = 0.
   - If no stage ≤ 7 at node w carries Δ_2, stages z and 11 agree on E_5 and a_11 − a_z ∈ N_4 (108.2(c)).
   - With two node values, the squeeze gives dim L_5 ≤ 2 (if dim D_5 ≥ 5, 31A), so Δ_2A is a multiple of the class row at the second node. Try the two-top fold of 12A and 75.2 on columns z and 7.
3. (5,7,10) with Δ_2(10) ≠ 0: Λ = {w, c_10}, with zero-weight partners among stages 8, 9. Apply 109.2 with V vanishing on stages ≤ 7 (v⁴, and (c − c_8)-multiples).
4. Then w_1 ≥ 7, starting from session 108's v*.

```json
{"session": 109, "item": "R+E",
 "verdict": "Session 108 refereed, stands (gap filled in 108.1(c): for b_1 != 0, D != 0 at every interior weighted node, else b_12 = 0). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-C), orders (w_1,w_2,w_3) = (5,8,9), (5,8,10), (5,9,10). Lemma 109.1 (given 108.1, 105.1): with b_5 != 0, on weighted stages X(v3) = 0, A^2 v3 = Omega(c) = -c K(u,c)/(60 D(2u)); if c_6 = c_7 = lambda then v4 = (c-lambda) v3 vanishes on stages <= 7, A v4 (in E_5) on stages <= 8, and A v4 = c(c-2u) T_lambda(c)/(60 D(2u)) on weighted stages, T_lambda(t) = K~(u,t) + 15 D(2u) t (t-2u)(t-lambda). Lemma 109.2 (moment split, uses only that Delta_2 sits on at most two node values): for V in E_5 vanishing on stages <= 7, V_11 = 0 unless a stage of 8..10 at node w carries Delta_2, and V_s = 0 at any weighted s in 8..10 carrying Delta_2. Theorem 109A: with z the zero-weight stage of {8,9,10}, the only surviving configuration is (B1): c_z = w, Delta_2(z) != 0, Delta_2 = 0 at both weighted stages of 8..10. Every other configuration forces c_6 = c_7 = lambda with K~(u,lambda) = 0, lambda = w or the node of a weighted stage: impossible exactly for b_1 = 0 (section 6 gcd on right-Radau pairs); for b_1 != 0 it is one of the two node sets with lambda = y, and each of the six sub-cases needs T_y(n) = 0 or j_4[2u,y,n] = 0 at another twin n. Hand values (4 digits): T_y(n) = +0.00193, -0.00521 (u = 0.232706; n = 0.156749, 0.799785) and -0.00255, -0.00632 (u = 0.441617; n = 0.118164, 0.644171); j_4 fails by session 106's table. Script DI checks the identities exactly and T_y(n), j_4 at every real root of P_12 at 60 digits. Open in (6-C): (B1) in the three orders; (5,7,10) with Delta_2(10) != 0; (7,8,9), (7,8,10), (7,9,10), (8,9,10). No candidate. Nothing run by me.",
 "status": {"R": "settled through session 108; 109.1-109A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (6-S) empty; (6-C): stage 6 weighted, (5,7,8), (5,7,9) empty (108A, 108B); (5,8,9), (5,8,10), (5,9,10) empty off (B1) (109A; DI pending); open in (6-C): (B1), (5,7,10) with Delta_2(10) != 0, four orders with w_1 >= 7; (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6-C), configuration (B1) and order (5,7,10); then the orders with w_1 >= 7; then |Z'| = 5",
 "all_settled": false}
```

## 2. Check of the previous session

**108.1 [CHECKED, one gap filled].**
- (a) b_11 = 0 gives b_12·a_{12,11} = 0 by column 11 of D(1). Stage 11 is then unused and unweighted, and deleting it contradicts Butcher's bound. Δ_2(11) = b_11(1 − w)²/2 follows from Δ_2(i) = b_i(1 − c_i)²/2 − Σ_{i<j<12} b_j(1 − c_j)a_{ji}, which I re-derived from D(1).
- (b) Re-derived. A repeated weighted node leaves five node values containing 0 and 1, which no degree-8 rule has.
- (c) **Gap.** For b_1 ≠ 0, session 108 says cD(c) ≠ 0 at two weighted nodes "because D(1) ≠ 0 and D(t) ≢ D(1 − t)". That does not exclude that all four interior nodes are roots of D. The fix: the weights of a six-node rule exact to degree 5 are unique. If D vanished at the four interior nodes, the left-Radau rule with weight 0 at node 1 would be that rule, so b_12 = 0. By session 103 the interior nodes form a level set of φ = D(t)/D(1 − t), so D ≠ 0 at every interior node. For b_1 = 0 the nodes are 1 and 1 − ξ, and D(1 − ξ) ≠ 0 because 126D is irreducible and D(t) ≠ D(1 − t).
- (d) Re-derived.

**108A [CHECKED].**
- Step 1: Z_0(c_6) = 0 gives c_6 = 2u, so b_5 = 0. Z_0(c_7) = 0 is impossible for a weighted stage 7.
- Case I: the three coefficients of 4M_Q(t − c_7)(t − u) − M_P·t(t − 2u) give M_P = 4M_Q, then c_7 = u, then c_7·u = 0.
- Case II: zero node sums on three node values. The two stages alone at their nodes have Δ_2·Z_0 = 0, so i_0 = 11.
- Step 3: all three sub-cases re-derived. D ≠ 0 at the zeros follows from the two negative discriminants.

**108B, 108.2, 108.3 [CHECKED].** 108.3 is the special case of Lemma 109.2 below.

## 3. Work

**Setting.** 12 stages, order 9, D(1), M = 0, |Z′| = 6, the (α3) data, the frame 108.1. Notation as in session 108: π = t(t − u)(t − 2u); v³ = π(c) − (π(x)/τ_2)τ; Z_0 = ∫π = t²(t − 2u)²/4; J_3 = ∫Z_0; K(u,t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃(u,t). "Twins" are the three roots of K_3(·, 2u).

In sections 3.1 to 3.3: **b_5 ≠ 0 and b_6 = b_7 = 0**. Then c_5 = 2u, the zero-weight stages are 2, 3, 4, 6, 7 and one z ∈ {8, 9, 10}, and the weighted stages of 8..11 have distinct nodes off {0, 2u, 1}.

### 3.1 Lemma 109.1 (weighted values) [PROOF]

**(a)** A²v³ ∈ E_5 vanishes on stages ≤ 7 and equals J_3(c) + ν·cD(c) on weighted stages. Stage 5 gives J_3(2u) + 2uνD(2u) = 0. Since J_3(2u) = 4u⁵/15 ≠ 0, D(2u) ≠ 0 and ν = −J_3(2u)/(2uD(2u)). The identity J_3(t)·2uD(2u) − J_3(2u)·tD(t) = −(ut/30)K(u,t) (DH A2) gives A²v³ = Ω(c) on weighted stages, with

Ω(t) = −tK(u,t)/(60D(2u)).

**(b)** X(v³) = A(Av³ + c∘v³) − c∘Av³ is a defect of degree 5 (105.1), so it equals ν_X·cD(c) on weighted stages. It vanishes at stage 5, where cD(c) ≠ 0, so ν_X = 0. Hence on weighted stages A(c∘v³) = c∘Z_0(c) − Ω(c).

**(c)** For any constant λ, A((c − λ)∘v³) = (c − λ)Z_0(c) − Ω(c) on weighted stages. Factoring,

(t − λ)Z_0(t) − Ω(t) = t(t − 2u)·T_λ(t)/(60D(2u)), T_λ(t) = K̃(u,t) + 15D(2u)·t(t − 2u)(t − λ),

and T_λ(λ) = K̃(u, λ).

**(d)** If c_6 = c_7 = λ, then v⁴ := (c − λ)∘v³ ∈ E_4 vanishes on stages ≤ 7. So Av⁴ ∈ E_5 vanishes on stages ≤ 8 and A²v⁴ ∈ E_6 on stages ≤ 9. On weighted stages A²v⁴ = J_4(c) + n(c)·cD(c), with n linear and J_4″ = π(t)(t − λ) (108.1(c)). ∎

### 3.2 Lemma 109.2 (moment split) [PROOF]

**Hypothesis.** Δ_2 is carried by stages at node values in a set Λ ∋ w with |Λ| ≤ 2 (99.1, branch (6-C)).

Let S be the set of stages of 8..11 with Δ_2 ≠ 0; 11 ∈ S. Let V ∈ E_5 vanish on stages ≤ 7. Lemma 107.1 with k = 5 gives Σ_{i=8}^{11} Δ_2(i)c_i^jV_i = 0 for j = 0, 1.

- **(a)** If no stage of S ∖ {11} is at node w, then S ∖ {11} sits on one node λ ≠ w or is empty. The two moments give Δ_2(11)V_11 = 0, so **V_11 = 0**.
- **(b)** A weighted s ∈ S ∖ {11} has c_s =: λ ≠ w. The stages of S at node λ are s, and z if c_z = λ; the stages of S at node w are 11, and z if c_z = w. So one of the two node sums is a single term. If c_z ≠ λ, then Δ_2(s)V_s = 0 and **V_s = 0**. If c_z = λ, the node-w sum is Δ_2(11)V_11 alone and (a) applies instead.
- **(c)** In either case, a weighted stage of {8, 9, 10} whose node is not in Λ has Δ_2 = 0. Since the nodes of weighted stages are distinct, at most one weighted stage of {8, 9, 10} is in S. ∎

**Four test vectors.** All lie in E_5 and vanish on stages ≤ 7:

| V | weighted value |
|---|---|
| V_1 = (c − c_7)∘Av³ | (c − c_7)Z_0(c) |
| V_2 = A²v³ | Ω(c) |
| V_3 = A((c − c_6)∘v³) | (c − c_6)Z_0(c) − Ω(c) |

Z_0 ≠ 0 at every weighted node of 8..11. So if V_1, V_2, V_3 all vanish at a weighted stage with node λ, then **c_6 = c_7 = λ and K̃(u, λ) = 0** (λ ≠ 2u).

### 3.3 Theorem 109A [PROOF of the reduction]

**Statement.** In the setting above with 99.1's hypothesis, either (B1) holds, or c_6 = c_7 = λ and K̃(u, λ) = 0 for the node λ of a weighted stage of 8..11, and then one of the equations (i) to (vi) below holds.

**Proof.** Split by S.

**Case I: no stage of S ∖ {11} at node w.** By 109.2(a) and the test vectors, c_6 = c_7 = w and K̃(u, w) = 0. Put λ = w in 109.1(d).
- (i) Orders (5,8,9) and (5,8,10). Stage 8 is weighted and Av⁴ vanishes there: **T_w(c_8) = 0**.
- (ii) Order (5,9,10) with Δ_2(10) = 0. A²v⁴ vanishes at stages 5 and 9. The moment j = 0 of 107.1 (k = 6) over stages 10, 11 gives (A²v⁴)_11 = 0. Three zeros of J_4 + n·cD with n linear: **j_4[2u, w, c_9] = 0**.
- (iii) Order (5,9,10) with Δ_2(10) ≠ 0. Then Λ = {w, c_10} and Δ_2(9) = 0. The moments j = 0, 1 of Av⁴ over stages 9..11 sit on two distinct nodes, so (Av⁴)_10 = 0: **T_w(c_10) = 0**.

**Case II: a stage of S ∖ {11} at node w.** It is z, since weighted nodes are distinct. So c_z = w and Δ_2(z) ≠ 0. If no weighted stage of {8, 9, 10} is in S, this is (B1). Otherwise let s be that stage, with node λ ≠ w. Since c_z = w ≠ λ, 109.2(b) gives V_s = 0 for the three test vectors: c_6 = c_7 = λ = c_s and K̃(u, λ) = 0. The other weighted stage of {8, 9, 10} has Δ_2 = 0 by 109.2(c).
- (iv) Order (5,8,9). A²v⁴ vanishes at the weighted stages 5, 8, 9, one of which is s: **j_4[2u, λ, n] = 0**, n the node of the other.
- (v) Order (5,8,10). If s = 10: Av⁴ vanishes at stage 8, **T_λ(c_8) = 0**. If s = 8: Δ_2(10) = 0, so (A²v⁴)_11 = 0 as in (ii), **j_4[2u, λ, w] = 0**.
- (vi) Order (5,9,10), z = 8. Av⁴ vanishes on stages ≤ 8. Over stages 9..11, Δ_2 sits on s (node λ) and 11 (node w). Two moments give (Av⁴)_11 = 0: **T_λ(w) = 0**. ∎

**Decision.**
- **b_1 = 0 [exact, given §6].** 2u and λ are distinct right-Radau nodes with K̃(u, λ) = 0. Appendix 4, §6, excludes this by an exact gcd; DH Part D recomputes it. So only (B1) remains.
- **b_1 ≠ 0 [numbers].** The weighted nodes are 0, 2u, three twins, 1, and λ is a twin with K̃(u, λ) = 0. So P_12(u) = 0 and λ = y at one of the two node sets. In (i) to (vi) the second argument is always another twin n. So each sub-case needs T_y(n) = 0 or j_4[2u, y, n] = 0. In the j_4 tests D ≠ 0 at the three nodes (section 2; the values of 3.4).
  - j_4[2u, y, n] ≠ 0 for both n at both sets: session 106's table (deviations 0.29 to 0.89), recomputed in session 107.
  - T_y(n) ≠ 0: the hand values of 3.4.

So off (B1) the three orders are empty.

**Remark.** The argument uses nothing of (6-C) beyond |Λ| ≤ 2. It does not use zero node sums, T, or the squeeze.

### 3.4 Hand values of T_y(n) [hand computation, about 4 digits; DI to confirm]

Inputs from Appendix 4: u, y, the other twins, and D(2u) = +0.00196388 and −0.0033147.

| u | y | n | D(n) | K̃(u,n) | 15D(2u)n(n−2u)(n−y) | T_y(n) |
|---|---|---|---|---|---|---|
| 0.232706 | 1.336190 | 0.156749 | −0.001964 | +0.000245 | +0.001681 | **+0.00193** |
| 0.232706 | 1.336190 | 0.799785 | −0.002775 | −0.000985 | −0.004226 | **−0.00521** |
| 0.441617 | 0.358927 | 0.118164 | +0.003214 | −0.001469 | −0.001082 | **−0.00255** |
| 0.441617 | 0.358927 | 0.644171 | +0.002710 | −0.008500 | +0.002184 | **−0.00632** |

- Control: with the same arithmetic, K(u, y) is 2·10⁻⁷ and 4·10⁻⁸ at the two sets, against terms of size 6·10⁻³ and 8·10⁻⁴.
- In three rows the two terms have the same sign, so those rows need only signs. In the fourth the ratio of the terms is about −3.9.

### 3.5 The survivor (B1), and what was not done

- **(B1) [open].** c_z = w, Δ_2(z) ≠ 0, and on stages 8..11 Δ_2 sits on {z, 11}. I found no contradiction. For V ∈ E_5 vanishing on stages ≤ 7 the node-w sum reads Δ_2(z)V_z + Δ_2(11)V_11 = 0. With the three test vectors this gives relations between (Av³)_z, X(v³)_z, (A²v³)_z and the weighted values at w, but no node equation.
- **Order (5,7,10) with Δ_2(10) ≠ 0:** not treated.
- **Orders with w_1 ≥ 7:** not treated. Lemma 109.2 has an analogue there, with v³ replaced by session 108's v*.

## 4. Computations to run

### Script DI (session 109)

**Purpose.**
- **Part A (exact):** the identities of 109.1.
  - A1: ∫tπ = tZ_0 − J_3 (the interpretation of X vanishes).
  - A2: Ω = −tK/(60D(2u)).
  - A3: (t − λ)Z_0 − Ω = t(t − 2u)T_λ/(60D(2u)), and T_λ(λ) = K̃(u, λ).
  - A4: J_4, with J_4″ = π(t)(t − λ), in the closed form the numeric part uses.
- **Part B (60 digits):** at every real root u of the non-trivial factors of Res_y(G, K̃), find the twins and the twin y with K̃(u, y) = 0. Then require T_y(n) ≠ 0 and j_4[2u, y, n] ≠ 0 for both other twins n, and D ≠ 0 at the nodes used.
- **Part C:** compares the four hand values of 3.4.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, lam = sp.symbols('t s u y lam')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------- Part A (exact) ----------------
pi3 = lambda z: z*(z - u)*(z - 2*u)
Z0 = sp.integrate(pi3(s), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
M1 = sp.integrate(s*pi3(s), (s, 0, t))
out("A1 int(t*pi) = t*Z0 - J3 (interpretation of X(v3) is zero); Z0 = t^2(t-2u)^2/4",
    Z(M1 - t*Z0 + J3) and Z(Z0 - t**2*(t - 2*u)**2/4))
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
qq, rr = sp.div(Kp, t - 2*u, t)
Kt = sp.expand(qq)
nu = -J3.subs(t, 2*u)/(2*u*D(2*u))
Om = J3 + nu*t*D(t)
out("A2 K = (t-2u)K~ and Omega = J3 + nu*t*D = -t*K/(60 D(2u))", Z(rr) and Z(Om + t*Kp/(60*D(2*u))))
T = sp.expand(Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam))
out("A3 (t-lam)Z0 - Omega = t(t-2u)T_lam/(60 D(2u)); T_lam(lam) = K~(u,lam)",
    Z(((t - lam)*Z0 - Om)*60*D(2*u) - t*(t - 2*u)*T) and Z(T.subs(t, lam) - Kt.subs(t, lam)))
J4a = sp.integrate(pi3(s)*(s - lam), (s, 0, t))
J4 = sp.integrate(J4a.subs(t, s), (s, 0, t))
e1 = 3*u + lam; e2 = 2*u**2 + 3*u*lam; e3 = 2*u**2*lam
out("A4 J4 = t^6/30 - e1 t^5/20 + e2 t^4/12 - e3 t^3/6",
    Z(J4 - (t**6/30 - e1*t**5/20 + e2*t**4/12 - e3*t**3/6)))

# ---------------- P_12 and the other non-trivial factors ----------------
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
fl = sp.factor_list(sp.resultant(G, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []; has12 = False
for f, e in fl[1]:
    d = sp.Poly(f, u).degree()
    triv = Z(f - u) or Z(f - quart) or Z(f + quart)
    print("  factor of degree %d, exponent %d%s" % (d, e, " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv:
        others.append(f); has12 = has12 or d == 12
out("P Res_y(G, K~) has a degree-12 factor besides u and 126 D(2u)", has12)

# ---------------- Part B (60 digits) ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fKt = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
def dd2(f, p):
    d1 = (f(p[1]) - f(p[0]))/(p[1] - p[0]); d2 = (f(p[2]) - f(p[1]))/(p[2] - p[1])
    return abs(d2 - d1)/(abs(d1) + abs(d2))
roots = []
for f in others:
    roots += [mp.mpf(str(sp.N(r, 70))) for r in sp.Poly(f, u).real_roots()]
rec = []; okB = True; lim = mp.mpf(10)**(-8)
for u0 in roots:
    try:
        a0 = 2*u0; D2 = Dm(a0)
        tw = sorted(mp.polyroots([g(u0) for g in cG], maxsteps=2000, extraprec=600),
                    key=lambda z: abs(fKt(u0, z)))
        y0 = tw[0]
        E1 = 3*u0 + y0; E2 = 2*u0**2 + 3*u0*y0; E3 = 2*u0**2*y0
        j4 = lambda z: (z**5/30 - E1*z**4/20 + E2*z**3/12 - E3*z**2/6)/Dm(z)
        good = abs(fKt(u0, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
        print("  u = %s: y = %s, D(2u) = %s, |K~(u,y)| = %s" % (mp.nstr(u0, 15), mp.nstr(y0, 15),
              mp.nstr(D2, 8), mp.nstr(abs(fKt(u0, y0)), 3)), flush=True)
        for n in tw[1:]:
            k = fKt(u0, n); sec = 15*D2*n*(n - a0)*(n - y0); Tn = k + sec
            relT = abs(Tn)/(abs(k) + abs(sec)); r4 = dd2(j4, [a0, y0, n])
            rec.append((u0, n, Tn))
            print("     n = %s: D(n) = %s, K~(u,n) = %s, second term = %s, T_y(n) = %s (rel %s), "
                  "rel dd j4[2u,y,n] = %s" % (mp.nstr(n, 15), mp.nstr(Dm(n), 6), mp.nstr(k, 6),
                  mp.nstr(sec, 6), mp.nstr(Tn, 8), mp.nstr(relT, 4), mp.nstr(r4, 6)), flush=True)
            good = good and relT > lim and r4 > lim and abs(Dm(n)) > lim and abs(k) > lim
        good = good and abs(Dm(y0)) > lim
    except Exception as ex:
        print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
    okB = okB and good
out("B at every real root (%d found): one twin y with K~(u,y) = 0, D != 0 at 2u, y and the other twins, and "
    "T_y(n) != 0, j4[2u,y,n] != 0 for both other twins n" % len(roots), len(roots) >= 2 and okB)

# ---------------- Part C: the hand values of session 109 ----------------
hand = [("0.232706", "0.156749", "0.00193"), ("0.232706", "0.799785", "-0.00521"),
        ("0.441617", "0.118164", "-0.00255"), ("0.441617", "0.644171", "-0.00632")]
okC = True
for uh, nh, Th in hand:
    m = [r for r in rec if abs(r[0] - mp.mpf(uh)) < 1e-4 and abs(r[1] - mp.mpf(nh)) < 1e-4]
    hit = len(m) == 1 and abs(m[0][2] - mp.mpf(Th)) < 3e-5
    print("  hand T_y(n) at u = %s, n = %s: %s; script: %s" % (uh, nh, Th,
          mp.nstr(m[0][2], 8) if len(m) == 1 else "no unique match"), flush=True)
    okC = okC and hit
out("C the four hand values of session 109 (3.4) agree to 3e-5", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C), orders (5,8,9), (5,8,10), (5,9,10)): Part A is "
      "exact; Parts B and C are numeric at 60 digits. B PASS means: off configuration (B1), Theorem 109A's six "
      "sub-cases fail at every real root of the non-trivial factors (b_1 != 0). Not tested: Lemma 109.2 and the "
      "case split of 109A (linear algebra on paper), the b_1 = 0 gcd (Script DH Part D), configuration (B1), "
      "and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 to A4 FAIL** refutes the named identity of Lemma 109.1.
- **P FAIL** means the factorisation recalled from Appendix 4, §6, is not reproduced. Part B still runs on the factors found.
- **B PASS** confirms the decision of 109A for b_1 ≠ 0 (numeric, margin 1e-8), including the j_4 values taken from session 106.
- **B FAIL** at a real root u: the printed line shows which of T_y(n), j_4, D(n), K̃(u, n) is small. That root then survives one of the sub-cases (i) to (vi) and must be followed under item 10 of the brief.
- **C FAIL** means my hand arithmetic in 3.4 is wrong in some row. The decision then rests on B alone.

**Expected time.** Under 3 minutes: one resultant of two cubics in y, one factorisation, and real-root isolation of a degree-12 polynomial.


---

<!-- session 110, 2026-12-17 01:38, 10 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DI was given to me. Session 109 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 6, branch (6-C): configuration (B1) and the order (5,7,10) are both closed, so **(6-C) with stage 5 weighted is empty**. Most of (B1) falls by a proof that uses no node list and no numbers. The rest comes down to the test T_y(n) ≠ 0 at the two node sets, which rests on session 109's hand values (Script DI pending; Script DJ below repeats it).

**Established this session.**
- **R [CHECKED].** 109.1 (every constant), 109.2, and the six sub-cases of 109A.
- **Lemma 110.1 (ν-test) [PROOF, any order, any branch].** ν = Δ_2A lies in N_5 and is carried by stages ≤ 10, with ν(10) = Δ_2(11)·a_{11,10} and b_11(1 − w)·a_{11,10} = b_10(1 − c_10)²/2 − Δ_2(10). So Σ_{m<i≤10} ν(i)V_i = 0 for every V ∈ E_5 that vanishes on stages ≤ m.
- **Theorem 110A [PROOF; one sub-case rests on numbers].** In the setting of 109A (b_5 ≠ 0, b_6 = b_7 = 0), (B1) is empty.
  - c_6 ≠ c_7: empty by proof, for any b_1. The three test vectors of 109.2 put a nonzero vector κ⃗ on the three weighted nodes n_1, n_2, n_3 off {0, 2u, 1}, orthogonal to (t − c_7)Z_0, Ω and (t − c_6)Z_0 − Ω. That forces R(2u) + 126·D(1 − 2u)·R(0) = 0 for the cubic R with roots n_1, n_2, n_3. For b_1 ≠ 0 this is C(u) = 0 by 104.2, and then K_3(·, 2u) has a fourth root at 1. For b_1 = 0 it reads R(2u) = 0. Both are impossible.
  - c_6 = c_7 = λ with no n_i in {λ, u}: empty by proof. The second divided difference of Z_0/π is −u²/(4Π(n_i − u)) ≠ 0.
  - c_6 = c_7 = λ otherwise: λ is the node attached to stage 10 and K̃(u, λ) = 0. For b_1 = 0 this is impossible (the exact gcd of Appendix 4, §6). For b_1 ≠ 0 it is one of the two node sets with λ = y, and then T_y(n) = 0 is needed at another twin n. That fails by session 109's four hand values.
- **Proposition 110B [PROOF of the reduction; decision by the same numbers].** Order (5,7,10) with Δ_2(10) ≠ 0 is empty. Here c_6 = c_7 = y and stages 9, 10, 11 sit on the two node values {c_10, w}; the moments of Av⁴ give T_y(c_10) = 0 or T_y(w) = 0.
- **Corollary 110C.** (6-C) with w_1 = 5 is empty. With 108A (stage 6 has zero weight), what remains of (6-C) is w_1 ≥ 7: the orders (7,8,9), (7,8,10), (7,9,10), (8,9,10).

**(6-C) by weighted positions.**

| Order | Status |
|---|---|
| (6,·,·); (5,6,·) | empty: 108A; session 108's 3.1 |
| (5,7,8), (5,7,9) | empty: 108B (numbers; exact for b_1 = 0) |
| (5,7,10) | **empty: 108B, 110B (numbers; exact for b_1 = 0)** |
| (5,8,9), (5,8,10), (5,9,10) | **empty: 109A, 110A (proof; numbers only for c_6 = c_7 at a node set)** |
| (7,8,9), (7,8,10), (7,9,10), (8,9,10) | open |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S) | empty: proof; proof + hand values for w_2 = 7, b_1 ≠ 0 (DF pending) | 99.1, 102A, 106A, 107A |
| **(6-C), w_1 ≤ 6** | **empty: proof + numbers (DH, DI, DJ pending); exact for b_1 = 0** | **99.1 (\|Λ\| ≤ 2), 108.1, 108A, 108B, 109.1, 109.2, 109A, 110.1, 110A, 110B; 104.2, 103, §6** |
| (6-C), w_1 ≥ 7 | open | 99.1, 108.2, 108.3 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

No leaf has produced a 12-stage method, and no candidate remains.

**Resting on, not visible to me.**
- The (α3) data (24A, 27A).
- Proposition 58.1 (Δ_2 ∈ N_6) and the ladder 105.1.
- 108.1: W_4 = 0, and defects of degree 5 are n·cD(c) on weighted stages.
- 99.1, used only as "Δ_2 sits on at most two node values", and only in 109A and 110B. Theorem 110A does not use it.
- Session 103: for b_1 ≠ 0 the weighted nodes off {0, 2u, 1} are the roots of K_3(·, 2u).
- 104.2 and K_3(1, 2u) = 120C(u); DJ re-checks both.
- Appendix 4, §6: the enumeration at P_12 and the right-Radau gcd.
- Session 109's hand values of T_y(n).

**Agenda.**
- R: settled through session 109; 110.1 to 110B unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: (6-S) empty; (6-C) empty for w_1 ≤ 6; open are (6-C) with w_1 ≥ 7, |Z′| = 5, |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 21 sessions left).
- 111: (6-C) with w_1 ≥ 7.
- 112–114: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1.
- 115–116: M = 1 with m = 1.
- 117–119: L-L2, L-K, L-M1m3.
- 120: interim G.
- 121–125: F and H.
- 126–130: G.

**Where session 111 should start.**
1. Referee 110A. Check hardest: κ⃗ ≠ 0 in each order, and the step "V_z = θV_11".
2. (6-C), w_1 ≥ 7. Stage 5 now has zero weight, so u is no longer tied to the weighted nodes n_1..n_4 (a level set of φ, or the four 1 − ξ). For w_1 = 7:
   - Av³ = Z_0(c) on weighted stages, so a_76·v³_6 = Z_0(c_7);
   - A²v³ = J_3(c) + ν·cD(c), where stage 7 fixes ν;
   - X(v³) = ν_X·cD(c), with ν_X·c_7D(c_7) = a_76·v³_6·(c_6 − c_7);
   - then apply 110.1 and the Δ_2-moments on stages 8..11, with the test vectors (c − c_7)∘Av³, A²v³ and A((c − c_6)∘v³), which vanish on stages ≤ 7 once the stage-7 conditions hold.
3. (8,9,10): w ∈ {c_7, 2u} (108.3), and the stages 8 to 11 are all weighted. Try the route of 107A (pinned moments on 8..11 and 9..11).

```json
{"session": 110, "item": "R+E",
 "verdict": "Session 109 refereed, stands (109.1 every constant, 109.2, the six sub-cases of 109A). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-C): every order with stage 5 weighted is now empty, so with 108A only w_1 >= 7 remains: (7,8,9), (7,8,10), (7,9,10), (8,9,10). Lemma 110.1 (nu-test, any order): nu = Delta_2 A lies in N_5, sits on stages <= 10, nu(10) = Delta_2(11) a_{11,10}, b_11 (1-w) a_{11,10} = b_10 (1-c_10)^2/2 - Delta_2(10); so sum_{m<i<=10} nu(i) V_i = 0 for V in E_5 vanishing on stages <= m. Theorem 110A: configuration (B1) (c_z = w, Delta_2(z) != 0, Delta_2 = 0 at both weighted stages of 8..10) is empty. Proof: Delta_2 in N_6 gives V_z = theta V_11 for V vanishing on stages <= 7; with nu(10) != 0 a nonzero vector on the three weighted nodes n_1,n_2,n_3 off {0,2u,1} is orthogonal to (t-c_7)Z_0, Omega, (t-c_6)Z_0 - Omega. If c_6 != c_7: a cubic beta K~(u,t) + 15 D(2u) t(t-2u) l(t) vanishes at the three nodes, so R(2u) + 126 D(1-2u) R(0) = 0 for the cubic R with these roots (K~(u,0) = -10u^3/63, K~(u,2u) = 20u^3 D(1-2u)); for b_1 != 0 this is C(u) = 0 by 104.2, giving K_3(.,2u) a fourth root at 1; for b_1 = 0 it is R(2u) = 0; both impossible - proof, no numbers, no node list. If c_6 = c_7 = lambda: v4 and c*v4 pin the vector; with no node in {lambda,u} the second divided difference of Z_0/pi is -u^2/(4 prod(n_i-u)) != 0, contradiction; otherwise lambda is the node attached to stage 10, K~(u,lambda) = 0 (b_1 = 0: impossible exactly by section 6; b_1 != 0: the two node sets with lambda = y) and T_y(n) = 0 at another twin n, which fails by session 109's hand values (DI pending). Proposition 110B: order (5,7,10) with Delta_2(10) != 0 is empty: c_6 = c_7 = y, stages 9,10,11 on the two node values {c_10,w}, moments of A v4 give T_y(c_10) = 0 or T_y(w) = 0, same numbers. 110A does not use 99.1; 109A and 110B use only 'Delta_2 on at most two node values'. Script DJ checks the identities and the two determinant criteria exactly and T_y(n) at every real root of P_12 at 60 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 109; 110.1, 110A, 110B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (6-S) empty; (6-C) empty for w_1 <= 6 (108A, 108B, 109A, 110A, 110B; numbers via DH, DI, DJ pending); open in (6-C): (7,8,9), (7,8,10), (7,9,10), (8,9,10); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6-C) with w_1 >= 7 (orders (7,8,9), (7,8,10), (7,9,10), (8,9,10)); then |Z'| = 5",
 "all_settled": false}
```

## 2. Check of the previous session

**109.1 [CHECKED].**
- Z_0 = ∫π = t²(t − 2u)²/4 and J_3 = t⁵/20 − ut⁴/4 + u²t³/3, so J_3(2u) = 4u⁵/15.
- Stage 5 gives D(2u) ≠ 0 and ν = −2u⁴/(15D(2u)). Expanding −tK/(60D(2u)) gives ν·tD(t) + J_3(t), so Ω is right.
- X(v³) has interpretation ∫(Z_0 + tπ) − tZ_0 = 0 (by parts). It vanishes on stages ≤ 6, so ν_X·2uD(2u) = 0 at stage 5.
- (t − λ)Z_0 − Ω = t(t − 2u)[15D(2u)t(t − 2u)(t − λ) + K̃]/(60D(2u)): re-derived.

**109.2 [CHECKED].** The two moments j = 0, 1 on at most two node values give zero node sums. In (b), the other weighted stage of {8, 9, 10} has its node outside {λ, w}, so it lies outside S. The node-λ sum is then Δ_2(s)V_s alone unless c_z = λ, and in that case the node-w sum is Δ_2(11)V_11 alone.

**109A [CHECKED].** All six sub-cases were re-derived.
- (ii) and (v, s = 8) use the single moment j = 0 of A²v⁴ ∈ E_6 over stages 10, 11 with Δ_2(10) = 0.
- (iii) and (vi) use two moments of Av⁴ over stages 9..11 on two distinct nodes.
- (iv) uses three weighted zeros of A²v⁴.

The two uses of "the other weighted stage has Δ_2 = 0" are 109.2(c), and they are correct. No error found.

## 3. Work

**Setting.** As in session 109: 12 stages, order 9, D(1), M = 0, |Z′| = 6, the (α3) data, the frame 108.1, b_5 ≠ 0. Notation:
- π = t(t − u)(t − 2u); v³ = π(c) − (π(x)/τ_2)τ; Z_0 = t²(t − 2u)²/4; Ω = −tK(u,t)/(60D(2u)); T_λ as in 109.1.
- n_1, n_2, n_3 are the nodes of the weighted stages other than 1, 5, 12, and R(t) = Π(t − n_i).
- For b_1 ≠ 0, R is a multiple of K_3(·, 2u) (session 103). For b_1 = 0, R = D(1 − t)/(t − 2u) and D(1 − 2u) = 0.

### 3.1 Lemma 110.1 (ν-test) [PROOF]

Put ν = Δ_2A.
- For V ∈ E_5, ν·V = Δ_2·(AV) = 0, because AV ∈ E_6 and Δ_2 ∈ N_6 (58.1). So ν ∈ N_5.
- ν(11) = ν(12) = 0, and ν(10) = Δ_2(11)·a_{11,10}, since Δ_2(12) = 0.
- From D(1), Δ_2(i) = b_i(1 − c_i)²/2 − Σ_{i<j<12} b_j(1 − c_j)a_{ji}. At i = 10 this is the stated formula for a_{11,10}; at i = 11 it gives Δ_2(11) = b_11(1 − w)²/2 ≠ 0. ∎

**Two exact values [PROOF].**
- K̃(u, 0) = K(u, 0)/(−2u) = −10u³/63.
- K̃(u, 2u) = ∂_tK(u, 2u) = 8u⁴D′(2u) + 4u³D(2u) = 4u³(tD)′(2u) = 20u³D(1 − 2u), by 86.1.

With them, identity (*) of session 107 is 104.2 times −10u³/63.

### 3.2 Theorem 110A: (B1) is empty

**Hypotheses.** b_5 ≠ 0, b_6 = b_7 = 0; z is the zero-weight stage of {8, 9, 10}; Δ_2(z) ≠ 0; Δ_2 = 0 at the two weighted stages s_1, s_2 of {8, 9, 10}. The condition c_z = w is not needed.

**Step 1 (stage z copies stage 11) [PROOF].** Let V ∈ E_6 vanish on stages ≤ 7. Then Δ_2·V = Δ_2(z)V_z + Δ_2(11)V_11 = 0, so V_z = θV_11 with θ = −Δ_2(11)/Δ_2(z) ≠ 0, the same θ for every such V.

**Step 2 (ν(10) ≠ 0) [PROOF].**
- If z = 10: b_10 = 0, so a_{11,10} = −Δ_2(10)/(b_11(1 − w)) ≠ 0.
- If z ≠ 10: Δ_2(10) = 0 and b_10 ≠ 0, so a_{11,10} = b_10(1 − c_10)²/(2b_11(1 − w)) ≠ 0.

**Step 3 (the vector κ⃗) [PROOF].** Let V ∈ E_5 vanish on stages ≤ 7, with weighted values F(c). By 110.1 and Step 1,

ν(s_1)F(c_{s_1}) + ν(s_2)F(c_{s_2}) + θν(z)F(w) = 0.

So κ⃗ = (ν(s_1), ν(s_2), θν(z)), attached to the distinct nodes (c_{s_1}, c_{s_2}, w) = (n_1, n_2, n_3), is orthogonal to (F(n_i)). By Step 2, κ⃗ ≠ 0, and its entry at stage 10 is nonzero.

The test vectors of 109.2 give F_1 = (t − c_7)Z_0, F_2 = Ω, F_3 = (t − c_6)Z_0 − Ω.

**Case c_6 ≠ c_7 [PROOF].**
- The three functions are dependent on the three nodes. So there are a linear ℓ and a scalar β, not both zero, such that ℓ(t)Z_0(t) + βΩ(t) vanishes at n_1, n_2, n_3. Here ℓ = α(t − c_7) + γ(t − c_6), and (α, γ) ↦ ℓ is injective because c_6 ≠ c_7.
- Divide by t(t − 2u)/(60D(2u)), which is nonzero at the nodes. The polynomial H(t) = 15D(2u)·t(t − 2u)·ℓ(t) − βK̃(u, t) has degree ≤ 3 and vanishes at the three nodes, so H = κR.
- If β = 0, then H(0) = 0 = κR(0), so κ = 0 and ℓ = 0: contradiction.
- So β ≠ 0. H(0) = −βK̃(u, 0) and H(2u) = −βK̃(u, 2u) give K̃(u, 0)R(2u) = K̃(u, 2u)R(0), that is,

  **R(2u) + 126·D(1 − 2u)·R(0) = 0.**

- b_1 ≠ 0: with R ∝ K_3(·, 2u) and 104.2, this is −15120·D(2u)·C(u) = 0. So C(u) = 0 and K_3(1, 2u) = 120C(u) = 0. The nonzero cubic K_3(·, 2u) would have the four roots n_1, n_2, n_3, 1: impossible.
- b_1 = 0: D(1 − 2u) = 0, so R(2u) = 0. But 2u is not among the n_i: impossible. ∎

**Case c_6 = c_7 = λ.** Now F_1 = F_2 + F_3, so the three functions give only two conditions. Add v⁴ = (c − λ)∘v³ ∈ E_4 and c∘v⁴ ∈ E_5, which vanish on stages ≤ 7. With m(t) = (t − λ)π(t), κ⃗ is orthogonal to m, t·m, (t − λ)Z_0 and Ω.

- **No n_i in {λ, u} [PROOF].** Then κ⃗_i·m(n_i) = M/R′(n_i) with M ≠ 0. Orthogonality to (t − λ)Z_0 gives M·(Z_0/π)[n_1, n_2, n_3] = 0. But Z_0/π = ((t − u) − u²/(t − u))/4, whose second divided difference is −u²/(4Π(n_i − u)) ≠ 0. Contradiction.
- **Some n_i in {λ, u} [PROOF of the reduction].**
  - The vector (κ⃗_i·m(n_i)) sits on at most two nodes with two zero moments, so it is zero. Hence κ⃗ sits on nodes in {λ, u}.
  - Orthogonality to (t − λ)Z_0 removes a node u ≠ λ, since Z_0(u) = u⁴/4. So κ⃗ = κe_{i_0} with n_{i_0} = λ.
  - Orthogonality to Ω gives K̃(u, λ) = 0.
  - Since the stage-10 entry of κ⃗ is nonzero, λ = c_10 if z ≠ 10, and λ = w if z = 10.
  - Now Av⁴ ∈ E_5 vanishes on stages ≤ 8 (109.1(d)).
    - Orders (5,8,9) and (5,8,10): stage 8 is weighted with c_8 ≠ λ, so T_λ(c_8) = 0.
    - Order (5,9,10): Δ_2·Av⁴ = Δ_2(11)(Av⁴)_11 = 0, so T_λ(w) = 0 with w ≠ λ.
  - **Decision.**
    - b_1 = 0: 2u and λ are distinct right-Radau nodes with K̃(u, λ) = 0. This is impossible, exactly (§6).
    - b_1 ≠ 0: (u, λ) is one of the two node sets with λ = y, and T_y(n) = 0 is needed at another twin n. Session 109's four hand values are all nonzero (+0.00193, −0.00521, −0.00255, −0.00632). **[numbers; DI and DJ pending]** ∎

### 3.3 Proposition 110B: order (5,7,10) with Δ_2(10) ≠ 0

Weighted stages 5, 7, 10, 11; b_1 ≠ 0 (108B).

- **c_6 = c_7 = y with K̃(u, y) = 0 [CHECKED, 106.3].** Stage 7 is weighted. A²v³ vanishes there, so Ω(c_7) = 0. A((c − c_6)∘v³) vanishes there, so (c_7 − c_6)Z_0(c_7) = 0. So this is one of the two node sets, and {c_10, w} are the other two twins.
- **The node values [PROOF, given |Λ| ≤ 2].** Δ_2(10) ≠ 0 and Δ_2(11) ≠ 0, so Λ = {c_10, w}. For stage 9: either Δ_2(9) = 0 or c_9 ∈ Λ.
- **The test [PROOF].** v⁴ = (c − y)∘v³ vanishes on stages ≤ 7 and Av⁴ ∈ E_5 on stages ≤ 8. By 107.1, Σ_{i=9}^{11} Δ_2(i)c_i^j(Av⁴)_i = 0 for j = 0, 1. The terms sit on the two node values c_10 ≠ w, so both node sums vanish, and at least one of them is a single term.
  - If c_9 = w and Δ_2(9) ≠ 0: T_y(c_10) = 0.
  - If c_9 = c_10 and Δ_2(9) ≠ 0: T_y(w) = 0.
  - If Δ_2(9) = 0: both.
- **Decision [numbers].** Each is T_y(n) = 0 at a twin n ≠ y, which fails by the same four values. ∎

### 3.4 Remarks

- **What 110A adds to 107A.** The condition R(2u) + 126·D(1 − 2u)·R(0) = 0 is 107A's "Ω/Z_0 is linear on the three weighted nodes". In 107A it came from pinned Δ_2-moments on weighted stages. Here it comes from ν = Δ_2A with one stage replaced by the copy relation V_z = θV_11. The same device should apply wherever Δ_2 sits on stage 11 and one zero-weight stage above stage 7.
- **Not done.** (6-C) with w_1 ≥ 7. There stage 5 has zero weight, the constant ν of A²v³ is no longer fixed by node 2u, and u is not a weighted node.

## 4. Computations to run

### Script DJ (session 110)

**Purpose.**
- **Part A (exact):**
  - A1: the two values of K̃.
  - A2: 104.2 and K_3(1, 2u) = 120C(u), with K_3 taken from session 103's formula.
  - A3: identity (*).
  - A4: the dependence criterion of 110A for b_1 ≠ 0. The coefficient determinant of [t(t − 2u), t²(t − 2u), K̃, K_3(·, 2u)] equals ±(*)/(2u).
  - A5: the same for b_1 = 0. The determinant with R = (D(1 − t) − D(1 − 2u))/(t − 2u) is coprime to D(1 − 2u).
  - A6: the divided difference of Z_0/π.
  - A7: det[F_1; F_2; F_3] = −(c_6 − c_7)·det[Z_0; tZ_0; Ω].
- **Part B (60 digits):** T_y(n) ≠ 0 at every real root of the non-trivial factors of Res_y(K_3(y, 2u), K̃(u, y)), for both other twins n. This is the one numeric input of 110A and 110B.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, a, y, c6, c7 = sp.symbols('t s u a y c6 c7')
n = sp.symbols('n1:4'); zz = sp.symbols('z1:4'); oo = sp.symbols('o1:4')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(x): return x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
def C(x): return 168*x**3 - 112*x**2 + 21*x - 1

# ---------------- Part A (exact) ----------------
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
out("A1 K = (t-2u)K~ (polynomial); K~(u,0) = -10u^3/63; K~(u,2u) = 20u^3 D(1-2u)",
    Kt.is_polynomial(t, u) and Z(Kt*(t - 2*u) - Kp) and Z(Kt.subs(t, 0) + R(10, 63)*u**3)
    and Z(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)))
num = sp.expand(79380*(D(s)*D(1 - t) - D(1 - s)*D(t)))
K3 = sp.expand(sp.cancel(num/(s - t)))
k3 = lambda p, q: sp.expand(K3.subs({s: p, t: q}, simultaneous=True))
out("A2 K_3 polynomial; K_3(1,2u) = 120 C(u); 126 D(1-a) K_3(0,a) + K_3(a,a) = -15120 D(a) C(a/2)",
    K3.is_polynomial(s, t) and Z(K3*(s - t) - num) and Z(k3(1, 2*u) - 120*C(u))
    and Z(126*D(1 - a)*k3(0, a) + k3(a, a) + 15120*D(a)*C(a/2)))
star = sp.expand(Kt.subs(t, 0)*k3(2*u, 2*u) - Kt.subs(t, 2*u)*k3(0, 2*u))
out("A3 (*) K~(u,0)K_3(2u,2u) - K~(u,2u)K_3(0,2u) = 2400 u^3 D(2u) C(u)",
    Z(star - 2400*u**3*D(2*u)*C(u)))
g = t*(t - 2*u)
def cdet(Rp):
    rows = [sp.Poly(sp.expand(p), t).all_coeffs() for p in (g, t*g, Kt, Rp)]
    return sp.Matrix([[0]*(4 - len(r)) + r for r in rows]).det()
d1 = sp.expand(cdet(k3(t, 2*u)))
out("A4 (b_1 != 0) coefficient det of [t(t-2u), t^2(t-2u), K~, K_3(.,2u)] = +-(*)/(2u): "
    "dependent on the twins only if C(u) = 0 or D(2u) = 0", Z((2*u*d1)**2 - star**2) and not Z(d1))
R0 = sp.expand(sp.cancel((D(1 - t) - D(1 - 2*u))/(t - 2*u)))
d0 = sp.together(sp.expand(cdet(R0)))
g0 = sp.gcd(sp.Poly(sp.expand(sp.numer(d0)), u), sp.Poly(sp.expand(126*D(1 - 2*u)), u))
out("A5 (b_1 = 0) the same det with R = D(1-t)/(t-2u) is coprime to D(1-2u): gcd degree 0",
    R0.is_polynomial(t, u) and g0.degree() == 0)
f = lambda x: x*(x - 2*u)/(4*(x - u))
Pp = lambda i: sp.prod([n[i] - n[j] for j in range(3) if j != i])
out("A6 second divided difference of Z0/pi = t(t-2u)/(4(t-u)) is -u^2/(4 prod(n_i-u))",
    Z(sum(f(n[i])/Pp(i) for i in range(3)) + u**2/(4*sp.prod([x - u for x in n]))))
M = sp.Matrix([[(n[i] - c7)*zz[i] for i in range(3)], [oo[i] for i in range(3)],
               [(n[i] - c6)*zz[i] - oo[i] for i in range(3)]])
M2 = sp.Matrix([[zz[i] for i in range(3)], [n[i]*zz[i] for i in range(3)], [oo[i] for i in range(3)]])
out("A7 det[F1;F2;F3] = -(c6-c7) det[Z0; t Z0; Omega]", Z(M.det() + (c6 - c7)*M2.det()))

# ---------------- Part B (60 digits): T_y(n) at every real root ----------------
G3 = k3(y, 2*u)
fl = sp.factor_list(sp.resultant(G3, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []
for fct, e in fl[1]:
    triv = Z(fct - u) or Z(fct - quart) or Z(fct + quart)
    print("  factor of degree %d, exponent %d%s" % (sp.Poly(fct, u).degree(), e,
          " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv: others.append(fct)
out("P a degree-12 factor besides u and 126 D(2u)", any(sp.Poly(q, u).degree() == 12 for q in others))
def Dm(x): return x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2 - mp.mpf(10)/21*x + mp.mpf(5)/126
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G3, y).all_coeffs()]
okB = True; nroot = 0; lim = mp.mpf(10)**(-8)
for q in others:
    for r in sp.Poly(q, u).real_roots():
        u0 = mp.mpf(str(sp.N(r, 70))); nroot += 1
        try:
            tw = sorted(mp.polyroots([h(u0) for h in cG], maxsteps=2000, extraprec=600),
                        key=lambda w: abs(fK(u0, w)))
            y0 = tw[0]; D2 = Dm(2*u0)
            good = abs(fK(u0, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
            print("  u = %s: y = %s, D(2u) = %s" % (mp.nstr(u0, 15), mp.nstr(y0, 15), mp.nstr(D2, 8)), flush=True)
            for w in tw[1:]:
                k = fK(u0, w); sec = 15*D2*w*(w - 2*u0)*(w - y0); rel = abs(k + sec)/(abs(k) + abs(sec))
                print("     n = %s: T_y(n) = %s (relative size %s)" % (mp.nstr(w, 15), mp.nstr(k + sec, 8),
                      mp.nstr(rel, 4)), flush=True)
                good = good and rel > lim
        except Exception as ex:
            print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
        okB = okB and good
out("B at every real root (%d found): T_y(n) != 0 at both other twins n" % nroot, nroot >= 2 and okB)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C), stage 5 weighted: configuration (B1) and order "
      "(5,7,10)): Part A is exact; Part B is numeric at 60 digits. A4, A5 PASS: (B1) with c_6 != c_7 is empty "
      "by Theorem 110A (b_1 != 0 and b_1 = 0). A6 PASS: (B1) with c_6 = c_7 off the nodes lambda, u is empty. "
      "B PASS: the remaining sub-case of 110A and Proposition 110B fail at every real root. Not tested: the "
      "linear algebra of 110.1 and 110A Steps 1-3 (on paper), 99.1, the frame 108.1, the right-Radau gcd of "
      "Appendix 4 section 6, and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 to A3 FAIL** refutes the named identity. A3 is session 107's (*).
- **A4 FAIL** refutes the criterion "dependent only if C(u)·D(2u) = 0" in the case c_6 ≠ c_7, b_1 ≠ 0. The proof of 110A would then have a wrong constant somewhere.
- **A5 FAIL** means that for b_1 = 0 some right-Radau node 2u allows the dependence. That node would have to be followed by hand.
- **A6, A7 FAIL** refutes the corresponding step of the case c_6 = c_7, or the reduction to c_6 ≠ c_7.
- **P FAIL** means the factorisation of Appendix 4, §6, is not reproduced. Part B still runs on the factors found.
- **B PASS** confirms the numeric input of 110A and 110B (margin 1e-8), and with it session 109's four hand values.
- **B FAIL** at a root u: that node set survives one sub-case and must be followed under item 10 of the brief.

**Expected time.** Under 2 minutes: one division of a bivariate polynomial, two 4 × 4 determinants, one resultant of two cubics in y, and the real roots of a degree-12 polynomial.


---

<!-- session 111, 2026-12-17 01:54, 17 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DJ was given to me. Session 110 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 6, branch (6-C): the three orders with w_1 = 7 are reduced by hand proof to one residual, **(6C-7r)**. In it u is a root of C(u) and c_6, c_7 satisfy one explicit relation. The order (8,9,10) was not treated. No candidate.

**Established this session.**
- **R [CHECKED].** 110.1, 110A (both cases, every constant), 110B.
- **Lemma 111.1 [PROOF, given dim D_4 = 3 and the (α3) data].** A zero-weight stage 5 sits at node 2u, so v³ vanishes on stages ≤ 5. If 5 ∈ T, then x = 2u.
- **Lemma 111.2 (test vectors, w_1 = 7) [PROOF, given 108.1, 105.1].** Four vectors of E_5 vanish on stages ≤ 7. Their values on weighted stages are (t − c_7)Z_0, J_3 − j_3(c_7)·tD, (c_6 − c_7)(z_0(c_7)·tD − Z_0) and (t − c_6)(t − c_7)π, where j_3 = J_3/(tD) and z_0 = Z_0/(tD).
- **Lemma 111.3 (vanishing lemma) [PROOF].** If every such vector vanishes at a weighted stage s ∈ {8, …, 11}, then c_s = 2u, c_6 = c_7 = y and K̃(u, y) = 0. For b_1 = 0 this is impossible (the exact gcd of Appendix 4, §6). For b_1 ≠ 0 it is one of the two node sets.
- **Lemma 111.4 (deletion) [PROOF].** If stage 10 has zero weight, then Δ_2(10) ≠ 0.
- **Theorem 111A [PROOF; two sub-cases rest on numbers for b_1 ≠ 0].** Let z be the zero-weight stage of {8, 9, 10}. Every configuration is empty except (7-III) with c_6 ≠ c_7, where (7-III) means: c_z = w, Δ_2(z) ≠ 0, and Δ_2 = 0 at both weighted stages of {8, 9, 10}.
  - (7-I), no stage of 8..10 at node w carries Δ_2: empty by proof for b_1 = 0 and for order (7,8,9). For b_1 ≠ 0 in orders (7,8,10) and (7,9,10) it needs T_y(n) ≠ 0, or one new determinant test. Both fail by hand values.
  - (7-II), z and a weighted stage of 8..10 carry Δ_2: empty by proof.
  - (7-III) with c_6 = c_7: empty by 110A's argument, with the same numbers at the two node sets.
- **Proposition 111B [PROOF].** In (7-III) with c_6 ≠ c_7:
  - the span 𝒮_0 of tD, Z_0, tZ_0, J_3 is the hyperplane {g ∈ tP_4 : g′(2u) = ε·g′(0)}, with ε = 126·D(1 − 2u);
  - it must contain t·R_4, with R_4 the polynomial of the four interior weighted nodes, and (t − c_6)(t − c_7)π;
  - the first gives D′(1 − 2u) = 0, that is **C(u) = 0**, for b_1 ≠ 0 and for b_1 = 0;
  - the second gives **(2u − c_6)(2u − c_7) = ε·c_6c_7**.
- **Remark 111.5 [PROOF, given 31A (dim D_5 ≥ 5, not visible) and Theorem S with its module remark].** In (6-C), if Δ_2 sits on two node values, then Δ_2A = β(c − w)∘Δ_2. Hence in (7-III) Δ_2 sits on node w alone.

**(6-C) by weighted positions.**

| Order | Status |
|---|---|
| w_1 ≤ 6 | empty: 108A, 108B, 109A, 110A, 110B (proof + numbers; exact for b_1 = 0) |
| (7,8,9), (7,8,10), (7,9,10): (7-I), (7-II), (7-III) with c_6 = c_7 | **empty: 111A (proof + numbers; exact for b_1 = 0)** |
| same: **(6C-7r)** = (7-III) with c_6 ≠ c_7 | **open: C(u) = 0, (2u − c_6)(2u − c_7) = ε·c_6c_7, Δ_2 on node w alone** |
| (8,9,10) | open |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| (6-S) | empty: proof; hand values for w_2 = 7, b_1 ≠ 0 (DF pending) | 99.1, 102A, 106A, 107A |
| (6-C), w_1 ≤ 6 | empty: proof + numbers (DH, DI, DJ pending) | 108A–110B |
| **(6-C), w_1 = 7, off (6C-7r)** | **empty: proof + numbers (DK pending)** | **99.1, 108.1, 105.1, 111.1–111A; 109.1; §6** |
| **(6C-7r)** | **open: reduced as above** | **111B, 111.5** |
| (6-C), (8,9,10) | open | 99.1, 108.3 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- The (α3) data: 3, 4 ∉ T; D_3 = span(1_T, η); D_4 = span(1_T, η, c∘η). I re-derived Y_3 = u²/2, a_43 = 4u, Y_4 = −2u², Aη = (u − c)∘η and the d_3, d_4 relations in rows 3 to 5.
- 13A; Fang's Lemma 6 (no equal rows); Butcher's bound.
- 99.1, in the form "Δ_2 is carried by node values in {c_6, c_z}".
- 108.1: W_4 = 0; degree-5 defects are n·cD(c) on weighted stages; the weighted nodes are distinct and nonzero.
- 105.1 (the ladder), 58.1 (Δ_2 ∈ N_6).
- Session 103: for b_1 ≠ 0 the interior weighted nodes form a level set of φ.
- 109.1: the identity for T_y, and session 109's four hand values of T_y(n).
- 31A, for Remark 111.5 only.

**Agenda.**
- R: settled through session 110; 111.1 to 111B unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: open are (6C-7r), order (8,9,10), |Z′| = 5, |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 20 sessions left).
- 112: (6C-7r) and order (8,9,10).
- 113–114: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1.
- 115–116: M = 1 with m = 1.
- 117–119: L-L2, L-K, L-M1m3.
- 120: interim G.
- 121–125: F and H.
- 126–130: G.

**Where session 112 should start.**
1. Referee 111.1 (the row-5 elimination), 111.3 and the hyperplane description in 111B.
2. (6C-7r). After adding a c_7-entry, κ⃗ becomes a functional ψ on the four interior nodes that kills the restriction of 𝒮_0, so it is known up to scale from (u, c_7). Further equations to try:
   - the top columns: Δ_3 − (2(2 + w)/3)Δ_2 = γ·Δ_2A, with γ = 2/3 if z = 10 and γ = 2(1 + 2c_10 − 3w)/(3(1 − w)) otherwise [computed at column 10 only];
   - a second vector [SKETCH, T = {2}]: v² = c(c − 2u) − (2/u)(c − 2u)∘Y − αe_2 lies in E_4, vanishes on stages ≤ 5 and equals t(t − 2u) on weighted stages;
   - if w ≠ c_6: V_z = θV_11 for every V ∈ E_4 that vanishes on stages ≤ 5.
3. Order (8,9,10). No stage of 8..10 has zero weight, so V_11 = 0 for every V ∈ E_5 vanishing on stages ≤ 7; (c − c_7)∘Av³ gives w ∈ {c_7, 2u}. With 111.5, two node values force Δ_2(10) ≠ 0 and V_10 = 0. The sub-case w = 2u = c_6 ≠ c_7 with Δ_2 = 0 on 8..10 falls to 110A's identity [SKETCH].

```json
{"session": 111, "item": "R+E",
 "verdict": "Session 110 refereed, stands (110.1, 110A both cases, 110B). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-C), orders with w_1 = 7, i.e. (7,8,9), (7,8,10), (7,9,10): reduced by hand proof to one residual (6C-7r). Lemma 111.1: a zero-weight stage 5 sits at node 2u (rows 3-5 with d_3, A eta, d_4; if 5 in T then x = 2u), so v3 = pi(c) - (pi(x)/tau_2) tau vanishes on stages <= 5. Lemma 111.2: with stage 7 weighted, four E_5-vectors vanish on stages <= 7, with weighted values (t-c_7)Z_0, J_3 - j_3(c_7) tD, (c_6-c_7)(z_0(c_7) tD - Z_0), (t-c_6)(t-c_7)pi (j_3 = J_3/(tD), z_0 = Z_0/(tD)). Lemma 111.3 (vanishing): if all vanish at a weighted stage s in 8..11 then c_s = 2u, c_6 = c_7 = y, K~(u,y) = 0 (b_1 = 0: impossible exactly, section 6; b_1 != 0: the two node sets). Lemma 111.4: a zero-weight stage 10 has Delta_2(10) != 0 (else deletable, Butcher). Theorem 111A, z = zero-weight stage of 8..10: (7-I) no stage of 8..10 at node w carries Delta_2: empty (proof for b_1 = 0 and for (7,8,9); for b_1 != 0 needs T_y(c_8) != 0, or for z = 8 the test (n'-u)(n'-2u)(n'-y)T_y(n'') != (n''-u)(n''-2u)(n''-y)T_y(n'), hand values 1.44e-4 vs -1.96e-4 and 3.77e-4 vs 3.5e-5); (7-II) z and a weighted stage carry: empty by proof; (7-III) c_z = w, Delta_2(z) != 0, Delta_2 = 0 at both weighted stages: with c_6 = c_7 empty by 110A's argument (numbers at the node sets). Proposition 111B: (7-III) with c_6 != c_7 forces span{tD, Z_0, tZ_0, J_3} = {g in tP_4: g'(2u) = eps g'(0)}, eps = 126 D(1-2u), to contain t R_4 (R_4 = polynomial of the four interior weighted nodes) and (t-c_6)(t-c_7)pi; hence D'(1-2u) = 0, i.e. C(u) = 0, and (2u-c_6)(2u-c_7) = eps c_6 c_7, for b_1 != 0 and b_1 = 0. Remark 111.5 (given 31A and the squeeze with module remark): in (6-C) with Delta_2 on two node values Delta_2 A = beta (c-w) Delta_2, so in (7-III) Delta_2 sits on node w alone. Residual (6C-7r) = (7-III), c_6 != c_7, u a root of C. Open in (6-C): (6C-7r) and order (8,9,10). Script DK checks the identities exactly and the numbers at every real root of P_12 at 60 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 110; 111.1-111B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: (6-S) empty; (6-C) empty for w_1 <= 6 and for w_1 = 7 off the residual (6C-7r) (numbers via DH-DK pending); open in (6-C): (6C-7r) (C(u) = 0, (2u-c_6)(2u-c_7) = eps c_6 c_7) and order (8,9,10); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, |Z'| = 5, M = 1 sub-leaves, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (6C-7r) and order (8,9,10) of (6-C); then |Z'| = 5",
 "all_settled": false}
```

## 2. Check of the previous session

**110.1 [CHECKED].** For V ∈ E_5, AV ∈ E_6 and Δ_2 ∈ N_6, so ν = Δ_2A ∈ N_5. From D(1) at column 10, b_11·a_{11,10} + b_12·a_{12,10} = b_10(1 − c_10), so Δ_2(10) = −b_11(1 − w)·a_{11,10} + b_10(1 − c_10)²/2. Column 11 gives Δ_2(11) = b_11(1 − w)²/2.

**110A [CHECKED].**
- Step 1: Δ_2(12) = 0, so Δ_2·V = Δ_2(z)V_z + Δ_2(11)V_11 for V vanishing on stages ≤ 7.
- Step 2: both sub-cases give a_{11,10} ≠ 0.
- Step 3: the stage-10 entry of κ⃗ is θν(10) if z = 10 and ν(10) otherwise. Both are nonzero.
- Case c_6 ≠ c_7:
  - (α, γ) ↦ ℓ is injective, so (ℓ, β) ≠ 0;
  - β = 0 gives κR(0) = 0, hence ℓ = 0;
  - the values at t = 0 and t = 2u give R(2u) + 126·D(1 − 2u)·R(0) = 0;
  - 104.2 turns this into C(u) = 0 for b_1 ≠ 0, and into R(2u) = 0 for b_1 = 0.
- Case c_6 = c_7: Z_0/π = (t − u)/4 − u²/(4(t − u)), so the second divided difference is −u²/(4Π(n_i − u)). The reduction to κ⃗ = κe at the node λ is right, also when λ is itself a weighted node.

No error. 110B: re-read, correct.

## 3. Work

**Setting.** 12 stages, order 9, D(1), M = 0, |Z′| = 6, branch (6-C), stages 5 and 6 of zero weight, stage 7 weighted. Then Z′ = {2, …, 6, z} with z ∈ {8, 9, 10}. The weighted stages are 7, s_1, s_2, 11, 12, on distinct nonzero nodes c_7, n_1, n_2, w, 1 (108.1).

Notation: π = t(t − u)(t − 2u); Z_0 = ∫π = t²(t − 2u)²/4; J_3 = ∫Z_0; j_3 = J_3/(tD); z_0 = Z_0/(tD); Y = x·η; ε = 126·D(1 − 2u).

**Fact [PROOF].** D ≠ 0 at every interior weighted node n. Take g = Π(t − n′) over the other three interior nodes. Then Σ b_i c_i D(c_i) g(c_i) = ∫tDg = 0. If D(n) = 0 this leaves b_12·D(1)·g(1) = 0, which is false.

### 3.1 Lemma 111.1 (stage 5) [PROOF]

On stages ≤ 5 the relations d_3 ∈ D_3, Aη ∈ D_4 and d_4 ∈ D_4 read as for T = {2}. Rows 3 and 4 give Y_3 = u²/2, a_43 = 4u, Y_4 = −2u², Aη = (u − c)∘η, d_3 = (x² − 2xu/3)η + …, and d_4 = (x³ − xu² + (xu/2)c)∘η + ….

Write s = c_5, Y = Y_5, α = a_53, β = a_54.

- **5 ∉ T.** The four relations are
  - (1) Y + uα + 2uβ = s²/2;
  - (2) (2u/3)Y + u²α + 4u²β = s³/3;
  - (3) u²α/2 − 2u²β = (u − s)Y;
  - (4) (u² − us/2)Y + u³α + 8u³β = s⁴/4.

  Solving (1), (2) for α, β turns (3) into (2u − s)(s²/2 − Y) = 0. With Y = s²/2, (4) becomes s²(s − u)(s − 2u) = 0. The roots s = 0 and s = u give a row equal to row 1 or row 3, which Lemma 6 excludes. So s = 2u.
- **5 ∈ T** (s = x, τ_5 = τ_2). (1) and (2) have right side 0, and (3) becomes (x − 2u)Y = 0. Y = 0 gives row 5 = row 2. So x = 2u.

In both cases c_5 = 2u and v³_5 = 0. ∎

### 3.2 Lemma 111.2 (test vectors) [PROOF]

v³ vanishes on stages ≤ 5, so Av³ ∈ E_4 vanishes on stages ≤ 6 and equals Z_0(c) on weighted stages. Stage 7 gives a_76·v³_6 = Z_0(c_7).

- V_b = (c − c_7)∘Av³, with weighted values (t − c_7)Z_0.
- V_c = A²v³, with weighted values J_3 + ν_1·tD. Stage 7 gives ν_1 = −j_3(c_7).
- V_X = X(v³) − (c_6 − c_7)Av³. By 105.1, X(v³) ∈ D_5 vanishes on stages ≤ 6 and X(v³)_7 = a_76·v³_6·(c_6 − c_7). So X(v³) = (c_6 − c_7)·z_0(c_7)·cD(c) on weighted stages, and V_X has weighted values (c_6 − c_7)(z_0(c_7)·tD − Z_0).
- V_a = (c − c_6)(c − c_7)∘v³, with weighted values (t − c_6)(t − c_7)π.

All four lie in E_5 and vanish on stages ≤ 7.

If c_6 = c_7 = λ, then v⁴ = (c − λ)∘v³ ∈ E_4 and c∘v⁴ ∈ E_5 also vanish on stages ≤ 7, and Av⁴ ∈ E_5 vanishes on stages ≤ 8 with weighted values (t − λ)Z_0 − J_3 + j_3(λ)·tD. ∎

### 3.3 Lemma 111.3 (vanishing lemma) [PROOF]

Let s ∈ {8, …, 11} be weighted with V_s = 0 for V_b, V_c, V_X.
- V_b: Z_0(c_s) = 0, so c_s = 2u.
- V_X: (c_6 − c_7)·z_0(c_7)·2u·D(2u) = 0. D(2u) ≠ 0 by the Fact, and z_0(c_7) ≠ 0 since c_7 ∉ {0, 2u}. So c_6 = c_7 = y.
- V_c: j_3(y) = j_3(2u). Since J_3(v)·2uD(2u) − J_3(2u)·vD(v) = −(uv/30)·K(u, v), this is K̃(u, y) = 0.

Then 2u and y are two interior weighted nodes.
- b_1 = 0: they are two right-Radau nodes with K̃ = 0, which §6 excludes exactly.
- b_1 ≠ 0: K_3(y, 2u) = 0 (session 103), so (u, y) is one of the two node sets, with further twins n′, n″. Also ν′ = j_3(y) = j_3(2u), so Av⁴ = c(c − 2u)T_y(c)/(60D(2u)) on weighted stages (109.1). ∎

### 3.4 Lemma 111.4 (deletion) [PROOF]

Let b_10 = 0 and Δ_2(10) = 0. Then 110.1 gives a_{11,10} = 0, and D(1) at column 10 gives a_{12,10} = 0. Stage 10 is used by no later stage and has no weight, so deleting it leaves an 11-stage method of order 9. That contradicts Butcher's bound. ∎

### 3.5 Theorem 111A

By 99.1, Δ_2 sits on at most two node values, both in {c_6, c_z}, and w is one of them. For V ∈ E_5 vanishing on stages ≤ 7, the moments j = 0, 1 of 107.1 over stages 8..11 make each node sum of Δ_2∘V vanish. Only stage z of 8..10 can sit at node w.

**(7-I): no stage of 8..10 at node w carries Δ_2 [PROOF + numbers].**
- V_11 = 0 for all such V. By 111.3, w = 2u and c_6 = c_7 = y; b_1 = 0 is impossible.
- Since w ≠ c_6, c_z = w and Δ_2(z) = 0.
- A weighted stage of 8..10 carrying Δ_2 would be alone at its node, and 111.3 would put it at 2u = w. So Δ_2 = 0 on 8..10.
- z = 10: contradicts 111.4. **Proof.**
- z = 9: stage 8 is weighted and (Av⁴)_8 = 0, so T_y(c_8) = 0 at a twin c_8 ∉ {2u, y}. This fails by session 109's four values.
- z = 8: c_8 = 2u and b_10 ≠ 0, so ν(10) ≠ 0. The vectors Av⁴ and (c − c_8)∘v⁴ lie in E_5 and vanish on stages ≤ 8. By 110.1 their values at the nodes n′, n″ of stages 9 and 10 are dependent:

  (n′ − u)(n′ − 2u)(n′ − y)·T_y(n″) = (n″ − u)(n″ − 2u)(n″ − y)·T_y(n′).

  **Hand values, from session 109's T_y (not run):**

  | u | left side | right side |
  |---|---|---|
  | 0.232706 | +1.44e-4 | −1.96e-4 |
  | 0.441617 | +3.77e-4 | +3.5e-5 |

  The test fails at both node sets.

**(7-II): c_z = w, Δ_2(z) ≠ 0, and a weighted s ∈ {8, 9, 10} carries Δ_2 [PROOF].** c_s is the second node value, so c_s = c_6, and s is the only stage of 8..11 there. Hence V_s = 0 for all V, and 111.3 gives c_6 = c_7. Then c_s = c_7: two weighted stages on one node, impossible.

**(7-III) with c_6 = c_7 = λ [PROOF + numbers].** Steps 1 to 3 of 110A hold verbatim. They give κ⃗ ≠ 0 on (n_1, n_2, w), with a nonzero entry at the node attached to stage 10, orthogonal to m = (t − λ)π, tm, (t − λ)Z_0 and J_3 − j_3(λ)·tD.
- No node in {u, 2u}: the second divided difference of Z_0/π is nonzero. Contradiction.
- Otherwise κ⃗ sits on the node 2u alone. It is attached to stage 10, and K̃(u, λ) = 0.
  - b_1 = 0: impossible (§6).
  - b_1 ≠ 0: a node set with y = λ. For z ∈ {9, 10}, (Av⁴)_8 = 0 gives T_y(c_8) = 0. For z = 8, Δ_2·Av⁴ = Δ_2(11)(Av⁴)_11 gives T_y(w) = 0. Both are at twins other than 2u and y, and fail by session 109's values. ∎

### 3.6 Proposition 111B: (7-III) with c_6 ≠ c_7 [PROOF]

**Step 1.** As in 110A, κ⃗ ≠ 0 on (n_1, n_2, w) is orthogonal to the four functions of 111.2. All four vanish at c_7. Add an entry κ_0 at c_7, chosen so that the functional ψ on N = {c_7, n_1, n_2, w} kills tD; this is possible because c_7D(c_7) ≠ 0. Since c_6 ≠ c_7, ψ then kills tD, Z_0, tZ_0, J_3 and F_a = (t − c_6)(t − c_7)π.

**Step 2.** Let 𝒮_0 = span(tD, Z_0, tZ_0, J_3) ⊂ tP_4.
- The four are independent: compare the orders of vanishing at 0, and note that (t − 2u)² and 3t² − 15ut + 20u² are not proportional.
- Each satisfies g′(2u) = ε·g′(0): (tD)′ = 5D(1 − t) by 86.1, and Z_0′ = π, (tZ_0)′ = Z_0 + tπ, J_3′ = Z_0 all vanish at 0 and at 2u.
- So 𝒮_0 = {g ∈ tP_4 : g′(2u) = ε·g′(0)}.

**Step 3.** Restriction of tP_4 to N has kernel R·tR_4. The image of 𝒮_0 + R·F_a lies in ker ψ, of dimension 3. Hence tR_4 ∈ 𝒮_0 and F_a ∈ 𝒮_0.

**Step 4.**
- R_4 is a multiple of D(t) − φ_0·D(1 − t), with φ_0 = φ(c_7) ≠ 0 (session 103), or R_4 = D(1 − t) if b_1 = 0. Since tD ∈ 𝒮_0, in both cases t·D(1 − t) ∈ 𝒮_0.
- For g = t·D(1 − t): g′(2u) − ε·g′(0) = −2u·D′(1 − 2u) = (8u/21)·C(u). So **C(u) = 0**.
- For g = F_a: g′(2u) − ε·g′(0) = 2u²[(2u − c_6)(2u − c_7) − ε·c_6c_7]. So **(2u − c_6)(2u − c_7) = ε·c_6c_7**. ∎

**Remark.** This is the relation of 104.3 and the cubic of 107A. In those leaves C(u) = 0 was a contradiction, because 2u was a weighted node. Here it is not, so the residual is real: three values of u and a one-parameter choice of c_7.

### 3.7 Remark 111.5 [PROOF, given 31A]

With dim D_5 ≥ 5, Theorem S with the module remark gives dim span(Δ_2, cΔ_2, Δ_3, Δ_2A) ≤ 2 on stages 2..12. If Δ_2 sits on two node values, Δ_2 and cΔ_2 span it, and ν(11) = 0 gives Δ_2A = β(c − w)∘Δ_2. In (7-III) that makes ν(10) = 0, against Step 2 of 110A. So Δ_2 sits on node w alone.

## 4. Computations to run

### Script DK (session 111)

**Purpose.**
- **Part A (exact):**
  - A1, A2: the row-5 eliminations of 111.1.
  - A3: the identity behind 111.3.
  - A4: the four generators satisfy g′(2u) = ε·g′(0) and are independent.
  - A5: the two values of 111B Step 4, and D′(1 − a) = −(4/21)C(a/2).
  - A6: 109.1's identity for T_y.
- **Part B (60 digits):** at every real root of the non-trivial factors of Res_y(K_3(y, 2u), K̃(u, y)), T_y(n) ≠ 0 at both other twins, and the determinant test of (7-I) with z = 8 fails.

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, Y, al, be, x, c6, c7 = sp.symbols('t s u y Y al be x c6 c7')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def C(z): return 168*z**3 - 112*z**2 + 21*z - 1

# ---------------- Part A (exact) ----------------
e1 = Y + u*al + 2*u*be
e2 = R(2, 3)*u*Y + u**2*al + 4*u**2*be
sol = sp.solve([e1 - s**2/2, e2 - s**3/3], [al, be], dict=True)[0]
r3 = sp.expand((u**2*al/2 - 2*u**2*be - (u - s)*Y).subs(sol))
r4 = sp.expand(((u**2 - u*s/2)*Y + u**3*al + 8*u**3*be - s**4/4).subs(sol))
out("A1 row 5 off T: (3) = (2u-s)(s^2/2-Y); (4) = 0 at s = 2u; (4) at Y = s^2/2 is -s^2(s-u)(s-2u)/4",
    Z(r3 - (2*u - s)*(s**2/2 - Y)) and Z(r4.subs(s, 2*u))
    and Z(r4.subs(Y, s**2/2) + s**2*(s - u)*(s - 2*u)/4))
sol2 = sp.solve([e1, e2], [al, be], dict=True)[0]
out("A2 row 5 in T: (3) = (x-2u) Y",
    Z((u**2*al/2 - 2*u**2*be - (u - x)*Y).subs(sol2) - (x - 2*u)*Y))
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
J3 = sp.integrate(sp.expand(Z0), t)
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
out("A3 Z0' = pi; J3(v) 2u D(2u) - J3(2u) v D(v) = -(u v/30) K(u,v); K = (t-2u) K~",
    Z(sp.diff(Z0, t) - pi) and Kt.is_polynomial(t, u) and Z(Kt*(t - 2*u) - Kp)
    and Z(J3*2*u*D(2*u) - J3.subs(t, 2*u)*t*D(t) + u*t*Kp/30))
eps = 126*D(1 - 2*u)
Phi = lambda g: sp.expand(sp.diff(g, t).subs(t, 2*u) - eps*sp.diff(g, t).subs(t, 0))
gens = [t*D(t), Z0, t*Z0, J3]
M = sp.Matrix([[sp.expand(g).coeff(t, k) for k in range(1, 6)] for g in gens])
out("A4 tD, Z0, tZ0, J3 satisfy g'(2u) = eps g'(0) and are independent (rank 4 in tP_4)",
    all(Z(Phi(g)) for g in gens) and M.rank() == 4)
out("A5 Phi(t D(1-t)) = -2u D'(1-2u) = (8u/21) C(u); Phi((t-c6)(t-c7)pi) = 2u^2[(2u-c6)(2u-c7) - eps c6 c7]; "
    "D'(1-a) = -(4/21) C(a/2)",
    Z(Phi(t*D(1 - t)) - R(8, 21)*u*C(u))
    and Z(Phi((t - c6)*(t - c7)*pi) - 2*u**2*((2*u - c6)*(2*u - c7) - eps*c6*c7))
    and Z(sp.diff(D(t), t).subs(t, 1 - x) + R(4, 21)*C(x/2)))
j2 = J3.subs(t, 2*u)/(2*u*D(2*u))
Ty = Kt + 15*D(2*u)*t*(t - 2*u)*(t - y)
out("A6 (t-y) Z0 - J3 + j_3(2u) t D = t (t-2u) T_y(t)/(60 D(2u))",
    Z((t - y)*Z0 - J3 + j2*t*D(t) - t*(t - 2*u)*Ty/(60*D(2*u))))

# ---------------- Part B (60 digits) ----------------
num = sp.expand(79380*(D(s)*D(1 - t) - D(1 - s)*D(t)))
K3 = sp.expand(sp.cancel(num/(s - t)))
G3 = sp.expand(K3.subs({s: y, t: 2*u}, simultaneous=True))
fl = sp.factor_list(sp.resultant(G3, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []
for fct, e in fl[1]:
    triv = Z(fct - u) or Z(fct - quart) or Z(fct + quart)
    print("  factor of degree %d, exponent %d%s" % (sp.Poly(fct, u).degree(), e,
          " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv: others.append(fct)
out("P a degree-12 factor besides u and 126 D(2u)", any(sp.Poly(q, u).degree() == 12 for q in others))
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G3, y).all_coeffs()]
okB = True; nroot = 0; lim = mp.mpf(10)**(-8)
for q in others:
    for r in sp.Poly(q, u).real_roots():
        u0 = mp.mpf(str(sp.N(r, 70))); nroot += 1
        try:
            tw = sorted(mp.polyroots([h(u0) for h in cG], maxsteps=2000, extraprec=600),
                        key=lambda w: abs(fK(u0, w)))
            y0, n1, n2 = tw; D2 = Dm(2*u0)
            T = lambda w: fK(u0, w) + 15*D2*w*(w - 2*u0)*(w - y0)
            good = abs(fK(u0, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
            print("  u = %s: y = %s, twins %s, %s" % (mp.nstr(u0, 15), mp.nstr(y0, 15),
                  mp.nstr(n1, 12), mp.nstr(n2, 12)), flush=True)
            for w in (n1, n2):
                k = fK(u0, w); sec = T(w) - k; rel = abs(T(w))/(abs(k) + abs(sec))
                print("     T_y(%s) = %s (relative size %s)" % (mp.nstr(w, 10), mp.nstr(T(w), 8),
                      mp.nstr(rel, 4)), flush=True)
                good = good and rel > lim
            L = (n1 - u0)*(n1 - 2*u0)*(n1 - y0)*T(n2); Rr = (n2 - u0)*(n2 - 2*u0)*(n2 - y0)*T(n1)
            rel = abs(L - Rr)/(abs(L) + abs(Rr))
            print("     z = 8 test: left %s, right %s (relative gap %s)" % (mp.nstr(L, 8), mp.nstr(Rr, 8),
                  mp.nstr(rel, 4)), flush=True)
            good = good and rel > lim
        except Exception as ex:
            print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
        okB = okB and good
out("B at every real root (%d found): T_y(n) != 0 at both other twins and the z = 8 test fails" % nroot,
    nroot >= 2 and okB)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C), orders with w_1 = 7): Part A is exact; Part B "
      "is numeric at 60 digits. A1, A2 PASS: a zero-weight stage 5 sits at node 2u. A3 PASS: the vanishing "
      "lemma 111.3. A4, A5 PASS: in (7-III) with c_6 != c_7, C(u) = 0 and (2u-c_6)(2u-c_7) = eps c_6 c_7 "
      "(Proposition 111B). B PASS: (7-I) with z = 8, 9 and (7-III) with c_6 = c_7 fail at every real root. "
      "NOT decided here: the residual (6C-7r) and the order (8,9,10). Not tested: the linear algebra of "
      "111.2, 111A and 111B Steps 1-3 (on paper), 99.1, 108.1, 31A, the right-Radau gcd of Appendix 4 "
      "section 6, and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 or A2 FAIL** refutes Lemma 111.1. Everything in this session then needs c_5 = 2u as an extra hypothesis.
- **A3 FAIL** refutes the last step of 111.3 (j_3(y) = j_3(2u) ⟺ K = 0).
- **A4 or A5 FAIL** refutes Proposition 111B: the hyperplane description, or one of its two conclusions.
- **A6 FAIL** refutes the T_y form of Av⁴, which is 109.1's.
- **P FAIL** means §6's factorisation is not reproduced. Part B still runs on the factors found.
- **B PASS** confirms the numeric input of 111A (margin 1e-8), including session 109's four values and the four hand values of the z = 8 test.
- **B FAIL** at a root u: that node set survives a sub-case of 111A and must be followed under item 10 of the brief.

**Expected time.** Under 2 minutes: one bivariate division, one resultant of two cubics in y, a 4 × 5 rank, and the real roots of a degree-12 polynomial.


---

<!-- session 112, 2026-12-17 02:08, 14 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DK was given to me. Session 111 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 6, branch (6-C):
- the residual **(6C-7r) is empty by hand proof**, with no numbers;
- the last order **(8,9,10) is empty**: by proof everywhere except one configuration at the two node sets with b_1 ≠ 0, which falls to session 109's four hand values of T_y(n).

So the sub-leaf |Z′| = 6 is empty, given the cited frames and the pending numeric scripts. No candidate.

**Established this session.**
- **R [CHECKED].** 111.1 (row-5 elimination, both cases), 111.2, 111.3, 111A (7-I) and (7-II), 111B Steps 1 to 4. No error. 111B's residual came from testing only with vectors that vanish on stages ≤ 7; the entry it adds at c_7 is in fact ν(7) (§2).
- **Lemma 112.1 (ψ-lemma) [PROOF].** Let N be the four interior weighted nodes, p ∈ N, c_6 ≠ p. No functional ψ on N with a nonzero entry off p kills all of Z_0, tZ_0, (t − c_6)π, t(t − c_6)π, J_3 − j_3(p)·tD and (c_6 − p)·z_0(p)·tD.
- **Theorem 112A [PROOF, given 99.1, 108.1, 105.1, 110.1, 111.1].** (7-III) with c_6 ≠ c_7 is empty. With 111A, every order with w_1 = 7 is empty. Remark 111.5, and so 31A, is no longer needed.
- **Theorem 112B [PROOF; one configuration rests on numbers for b_1 ≠ 0].** Order (8,9,10) is empty.
  - Δ_2 vanishes on stages 8, 9, 10: proof.
  - c_6 ≠ c_7 with stage 7 carrying Δ_2 at node w: empty by 112.1.
  - c_6 ≠ c_7 otherwise: w = 2u, and the three weighted nodes force C(u) = 0, hence a fourth root of K_3(·, 2u) (for b_1 = 0: a double root of D). Proof.
  - c_6 = c_7 = w: forces c_10 = 2u and K̃(u, w) = 0. For b_1 = 0 this is impossible exactly (Appendix 4, §6). For b_1 ≠ 0 it is a node set with y = w, and T_y(c_8) = 0 is needed at another twin; that fails by session 109's values.

**(6-C) by weighted positions.**

| Order | Status |
|---|---|
| w_1 ≤ 6 | empty: 108A–110B (proof + numbers; exact for b_1 = 0) |
| w_1 = 7 | empty: 111A, **112A** (proof + numbers; exact for b_1 = 0) |
| (8,9,10) | **empty: 112B (proof + numbers; exact for b_1 = 0)** |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1; \|Z′\| = 5 | open: framed | 49C, 96.3 |
| \|Z′\| = 6, (6-S) | empty: proof; hand values for w_2 = 7, b_1 ≠ 0 (DF pending) | 99.1, 102A, 106A, 107A |
| **\|Z′\| = 6, (6-C)** | **empty: proof; numbers at the two node sets for b_1 ≠ 0 (DH–DL pending)** | 99.1, 108.1, 105.1, 110.1, 111.1; 108A–111A, **112.1, 112A, 112B**; §6 |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- 99.1, only in this form: Δ_2 is carried by at most two node values, both in {c_6, c_z} (resp. {c_6, c_7}), and w is one of them.
- 108.1: W_4 = 0; degree-5 defects are const·cD(c) on weighted stages; the weighted nodes are distinct and nonzero; b_11 ≠ 0.
- 105.1 (ladder), 106.2, 58.1 (Δ_2 ∈ N_6), 110.1 (re-derived in §2).
- The (α3) data behind 111.1, in particular the d_4 relation.
- 104.2 and K_3(1, 2u) = 120C(u), session 103's kernel identity, 109.1's T_y identity: Script DL re-checks all four.
- Session 109's four hand values of T_y(n).

**Agenda.**
- R: settled through session 111; 112.1, 112A, 112B unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 settled (numbers pending); open are |Z′| = 5, |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 19 sessions left).
- 113–115: |Z′| = 5, and |Z′| = 4 with dim W_4 = 1.
- 116–117: M = 1 with m = 1.
- 118–120: L-L2, L-K, L-M1m3; interim G.
- 121–126: F and H.
- 127–131: G.

**Where session 113 should start.**
1. Referee 112.1 (the three spans), Step 0 of 112B and its case (ii).
2. |Z′| = 5. Lemma 49.1 gives W_4 = 0, and there are six weighted stages after stage 1. First re-prove the frame of 108.1 there: which defects of degree 5 and 6 survive on six weighted nodes, and b_11 ≠ 0. Then carry over the device of this session: test ν = Δ_2A against vectors of E_5 that vanish only up to the last low zero-weight stage, so that the functional keeps its entry at the first weighted stage. Count unknown nodes against the span conditions before choosing orders.
3. |Z′| = 4 with dim W_4 = 1: the same, with one weighted defect direction added (96.3, not visible; re-prove what is used).

```json
{"session": 112, "item": "R+E",
 "verdict": "Session 111 refereed, stands (111.1, 111.2, 111.3, 111A (7-I),(7-II), 111B); its residual (6C-7r) came from testing only with vectors vanishing on stages <= 7. New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 6, branch (6-C): the residual (6C-7r) is EMPTY BY HAND PROOF and the last order (8,9,10) is empty, so (6-C) and the whole sub-leaf |Z'| = 6 are empty (proof; numbers only at the two node sets for b_1 != 0; exact for b_1 = 0). Device: nu = Delta_2 A kills E_5, so for V in E_5 vanishing on stages <= 6 the functional psi = (nu(7), nu(8), nu(9), nu(10)) (with V_z = theta V_11 at the zero-weight twin of stage 11) kills the weighted values of Av3, c*Av3, (c-c_6)v3, c(c-c_6)v3, A^2 v3, X(v3), i.e. Z_0, tZ_0, g_6 = (t-c_6)pi, t g_6, J_3 - j_3(p) tD, (c_6-p) z_0(p) tD, p = pin node. Lemma 112.1 (psi-lemma): with c_6 != p and a nonzero entry of psi off p this is impossible: if c_6 not in {0,2u} the first four span t(t-2u)P_3, so psi = k ev_2u and the last function forces c_6 = p; if c_6 = 2u the kernel is {g'(2u) = 0}, forcing D(1-2u) = D'(1-2u) = 0; if c_6 = 0 then J_3(2u) = 4u^5/15 = 0 or psi sits at p. Theorem 112A: (7-III) with c_6 != c_7 is empty (p = c_7); with 111A all orders with w_1 = 7 are empty; Remark 111.5 and 31A no longer needed. Theorem 112B, order (8,9,10): Delta_2 = 0 on stages 8,9,10 (proof); c_6 != c_7 with stage 7 carrying Delta_2 at node w: empty by 112.1 (p = w); c_6 != c_7 otherwise: w = 2u and h_c(0)K_3(2u,2u) = h_c(2u)K_3(0,2u), i.e. C(u) = 0 by 104.2, giving K_3(.,2u) four roots c_8,c_9,c_10,1 (b_1 = 0: a double root of D) - proof; c_6 = c_7 = w: second divided difference of Z_0/pi forces c_10 = 2u and K~(u,w) = 0 (b_1 = 0: impossible exactly, section 6; b_1 != 0: node set with y = w), then (A v4)_8 = 0 needs T_y(c_8) = 0, which fails by session 109's hand values. Open in L-alpha3Z: |Z'| = 5, |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1; (Z12-R2) main kappa = 0 awaits DE A4. Script DL checks the spans, the identities and the section-6 gcd exactly and T_y(n) at every real root of P_12 at 60 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 111; 112.1, 112A, 112B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 empty ((6-S) and (6-C); numbers at the two node sets via DF, DH-DL pending); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 5, |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: |Z'| = 5, then |Z'| = 4 with dim W_4 = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**111.1 [CHECKED].** From (1), (2): 2u²β = s³/3 − us²/2 + uY/3 and u²α = us² − s³/3 − 4uY/3. Then (3) becomes (2u − s)(s²/2 − Y) = 0. With Y = s²/2, (4) is −(s²/4)(s − u)(s − 2u). At s = 0 the row is row 1; at s = u it is row 3 (α = β = 0, Y = u²/2). The d_4 relation behind (4) is taken from the (α3) data.

**111.3 [CHECKED].** c_7 ≠ 2u holds there because c_s = 2u is derived first and weighted nodes are distinct.

**111A (7-I), (7-II) and 111B [CHECKED].** The hyperplane description of 𝒮_0, Φ(t·D(1 − t)) = −2u·D′(1 − 2u) and Φ(F_a) are right. 111B needs no hypothesis on z_0(c_7), since its c_7-entry is chosen.

**What 111B missed [no error].** ν kills every V ∈ E_5, so for V vanishing only on stages ≤ 6 the term ν(7)V_7 appears, and stage 7 is weighted. The vectors (c − c_6)∘v³ and c(c − c_6)∘v³ are then available on their own, not only in the product with (c − c_7). They turn the residual into a contradiction (112A).

**110.1 [CHECKED again].** Δ_2(10) = −b_11(1 − w)a_{11,10} + b_10(1 − c_10)²/2, and ν(11) = ν(12) = 0.

## 3. Work

**Notation.** π = t(t − u)(t − 2u); Z_0 = ∫π = t²(t − 2u)²/4; J_3 = ∫Z_0 = t³(3t² − 15ut + 20u²)/60; j_3 = J_3/(tD); z_0 = Z_0/(tD); g_6 = (t − c_6)π. N is the set of the four interior weighted nodes and R_4 its monic polynomial. v³ = π(c) − (π(x)/τ_2)τ ∈ E_3 vanishes on stages ≤ 5 (111.1) and equals π(c) on weighted stages.

**Standing facts.**
- (F1) [PROOF, session 111] D(n) ≠ 0 for n ∈ N.
- (F2) [PROOF] D(1 − t) ∈ span(R_4, D). The polynomial t(1 − t)R_4·h vanishes at every weighted node, so ∫t(1 − t)R_4h = 0 for h ∈ P_2. The quartics with this property form a plane, spanned by D(t) and D(1 − t). So R_4 = αD + βD(1 − t). If β = 0, then Σb_ic_iR_4(c_i)h(c_i) = b_12D(1)h(1) would equal ∫tDh = 0 for h ∈ P_3, which is false.
- (F3) [PROOF] On weighted stages: Av³ = Z_0(c); A²v³ = J_3(c) + ν_1·cD(c); X(v³) = ν_X·cD(c) (W_4 = 0; 108.1; 105.1). Av³ and X(v³) vanish on stages ≤ 6, A²v³ on stages ≤ 7, and X(v³)_7 = (c_6 − c_7)(Av³)_7.
- (F4) (tD)′ = 5D(1 − t) (86.1); J_3(2u) = 4u⁵/15; J_3′(2u) = 0.

### 3.1 Lemma 112.1 (ψ-lemma) [PROOF]

**Statement.** Let p ∈ N, c_6 ≠ p, and let ψ = Σ_{n∈N} ψ_n·ev_n have ψ_{n*} ≠ 0 for some n* ≠ p. Then ψ does not kill all six of

Z_0, tZ_0, g_6, t·g_6, g_c = J_3 − j_3(p)·tD, ν_X·tD with ν_X = (c_6 − p)·z_0(p).

**Proof.** Suppose it does. Restriction tP_4 → ℝ^N is onto with kernel ℝ·tR_4. So H = {g ∈ tP_4 : ψ(g) = 0} is a hyperplane of tP_4 (dimension 4) containing tR_4.

*Case A: c_6 ∉ {0, 2u}.* The first four functions are t(t − 2u) times q_1, tq_1, q_2, tq_2, with q_1 = t(t − 2u)/4 and q_2 = (t − c_6)(t − u). These quadratics are coprime, so the four are independent and H = t(t − 2u)P_3.
- tR_4 ∈ H gives 2u ∈ N, and ψ is a multiple of ev_2u. So n* = 2u ≠ p.
- ν_X·tD ∈ H gives ν_X·2u·D(2u) = 0, hence ν_X = 0 by (F1).
- But c_6 ≠ p and Z_0(p) ≠ 0, since p ∉ {0, 2u}. Contradiction.

*Case B: c_6 = 2u.* Then p ≠ 2u and ν_X ≠ 0.
- The first four span t(t − 2u)²P_2, and tD, J_3 ∈ H.
- J_3(2u) ≠ 0 and J_3′(2u) = 0, so H = {g ∈ tP_4 : g′(2u) = 0}.
- tD ∈ H gives D(1 − 2u) = 0 by (F4).
- tR_4 ∈ H and (F2) give t·D(1 − t) ∈ H, so D(1 − 2u) − 2u·D′(1 − 2u) = 0.
- Then 1 − 2u is a double root of D, which has four distinct roots. Contradiction.

*Case C: c_6 = 0.* The first four span t²(t − 2u)P_2.
- If p ≠ 2u: ν_X ≠ 0, tD ∈ H, and tD has a simple zero at 0, so H = t²(t − 2u)P_2 ⊕ ℝ·tD. J_3 ∈ H has a triple zero at 0, so J_3 ∈ t²(t − 2u)P_2 and J_3(2u) = 0. False.
- If p = 2u: g_c vanishes at 2u and its t-coefficient −j_3(2u)D(0) is nonzero. So H = t(t − 2u)P_3 and ψ sits at 2u = p alone, against ψ_{n*} ≠ 0. ∎

### 3.2 Theorem 112A: (6C-7r) is empty [PROOF]

**Setting.** (6-C), stages 5, 6 of zero weight, stage 7 weighted, z the zero-weight stage of {8, 9, 10}. Configuration (7-III): c_z = w, Δ_2(z) ≠ 0, Δ_2 = 0 at the weighted stages s_1, s_2 of {8, 9, 10}. Assume c_6 ≠ c_7.

**Step 1.** Δ_2(7) = 0, since by 99.1 Δ_2 lives on the node values c_6 and w, and c_7 is neither. So for V ∈ E_6 vanishing on stages ≤ 6, Δ_2·V = Δ_2(z)V_z + Δ_2(11)V_11 = 0, that is V_z = θV_11 with θ ≠ 0.

**Step 2.** ν = Δ_2A ∈ N_5 sits on stages ≤ 10, and ν(10) = Δ_2(11)a_{11,10} ≠ 0 (110.1 and 110A Step 2). For V ∈ E_5 vanishing on stages ≤ 6,

ν(7)V_7 + ν(s_1)V_{s_1} + ν(s_2)V_{s_2} + θν(z)V_11 = 0.

So ψ = (ν(7), ν(s_1), ν(s_2), θν(z)) on (c_7, n_1, n_2, w) kills the weighted values of V. Its entry at the node attached to stage 10 is nonzero, and that node is not c_7.

**Step 3.** Take V = Av³, c∘Av³, (c − c_6)∘v³, c(c − c_6)∘v³, A²v³, X(v³). By (F3) their weighted values are Z_0, tZ_0, g_6, t·g_6, J_3 + ν_1·tD and ν_X·tD. Stage 7 is weighted, so (A²v³)_7 = 0 gives ν_1 = −j_3(c_7), and X(v³)_7 = (c_6 − c_7)Z_0(c_7) gives ν_X = (c_6 − c_7)z_0(c_7).

**Step 4.** Lemma 112.1 with p = c_7 gives a contradiction. ∎

With 111A, every order with w_1 = 7 is empty. The proof uses neither C(u) nor the level sets of φ.

### 3.3 Theorem 112B: order (8,9,10)

**Setting.** (6-C), stages 2 to 7 of zero weight, stages 8 to 12 weighted, N = {c_8, c_9, c_10, w}. By 99.1, Δ_2 lives on at most two node values, both in {c_6, c_7}, and w is one of them.

**Step 0: Δ_2 = 0 on stages 8, 9, 10 [PROOF].** Let s ∈ {8, 9, 10} carry Δ_2.
- c_s ≠ w, so {c_6, c_7} = {w, c_s} and c_6 ≠ c_7.
- For V ∈ E_5 vanishing on stages ≤ 7, Δ_2·V = Δ_2·(cV) = 0 give V_s = V_11 = 0.
- Take V_b = (c − c_7)∘Av³ and V_X = X(v³) − (c_6 − c_7)Av³, with weighted values (t − c_7)Z_0 and ν_X·tD − (c_6 − c_7)Z_0.
- Of the two nodes c_s and w, one is c_7. V_b at the other gives that it is 2u.
- V_X at 2u gives ν_X = 0 by (F1). V_X at c_7 then gives (c_6 − c_7)Z_0(c_7) = 0, which is false.

Hence a_{11,10} ≠ 0 and ν(10) ≠ 0 (110.1). For V ∈ E_5 vanishing on stages ≤ 7, V_11 = 0, and κ⃗ = (ν(8), ν(9), ν(10)) on (c_8, c_9, c_10) kills the weighted values.

**Case 1: c_6 ≠ c_7, c_7 = w and Δ_2(7) ≠ 0 [PROOF].**
- For V ∈ E_6 vanishing on stages ≤ 6, V_7 = θV_11 with θ = −Δ_2(11)/Δ_2(7) ≠ 0.
- So ψ = (ν(8), ν(9), ν(10), θν(7)) on (c_8, c_9, c_10, w) kills the weighted values of every V ∈ E_5 vanishing on stages ≤ 6.
- (A²v³)_7 = 0 gives ν_1 = −j_3(w).
- X(v³)_7 = (c_6 − w)(Av³)_7, read through θ, gives ν_X = (c_6 − w)z_0(w).
- Lemma 112.1 with p = w and n* = c_10 gives a contradiction.

**Case 2: c_6 ≠ c_7, and Δ_2(7) = 0 or c_7 ≠ w [PROOF].**
- For V ∈ E_5 vanishing on stages ≤ 6, the two moments give V_11 = 0. Av³ gives Z_0(w) = 0, so w = 2u.
- X(v³) gives ν_X = 0. Then V_X and V_b give that κ⃗ kills Z_0 and tZ_0. Z_0 ≠ 0 at c_8, c_9, c_10, so κ_i·Z_0(c_i) is a nonzero multiple of 1/R_3′(c_i), with R_3 = R_4/(t − 2u).
- A²v³ gives that κ⃗ kills g_c = J_3 − j_3(2u)·tD. Write g_c = t(t − 2u)h_c with h_c a cubic. The second divided difference of h_c/(t(t − 2u)) on the three nodes vanishes, so h_c = ℓ·t(t − 2u) + ρR_3 with ℓ linear.
- At t = 0 and t = 2u: h_c(0)R_3(2u) = h_c(2u)R_3(0), where h_c(0) = j_3(2u)D(0)/(2u) and h_c(2u) = −5j_3(2u)D(1 − 2u)/(2u).
- b_1 = 0: R_4 = D(1 − t), so D(1 − 2u) = 0 and h_c(2u) = 0. Then R_3(2u) = 0, a double root of D. Contradiction.
- b_1 ≠ 0: R_3 is a multiple of K_3(·, 2u) (session 103). The relation reads D(0)K_3(2u, 2u) + 5D(1 − 2u)K_3(0, 2u) = 0, which by 104.2 is −600·D(2u)·C(u) = 0. So C(u) = 0 and K_3(1, 2u) = 120C(u) = 0. The cubic K_3(·, 2u) then has four roots c_8, c_9, c_10, 1. Contradiction.

**Case 3: c_6 = c_7 = w =: λ [PROOF + numbers].**
- v⁴ = (c − λ)∘v³, c∘v⁴ and (c − λ)∘Av³ vanish on stages ≤ 7, so κ⃗ kills m = (t − λ)π, tm and (t − λ)Z_0.
- If no c_i lies in {u, 2u}: κ_i·m(c_i) kills 1, t and Z_0/π = (t − u)/4 − u²/(4(t − u)). The second divided difference of the last is −u²/(4Π(c_i − u)) ≠ 0. Contradiction.
- Otherwise κ⃗ sits on nodes in {u, 2u}. (t − λ)Z_0 is nonzero at u, so κ⃗ sits at 2u alone, and ν(10) ≠ 0 gives c_10 = 2u ≠ w.
- A²v³ gives g_c(2u) = 0 with p = w, that is j_3(w) = j_3(2u), that is K̃(u, w) = 0.
- b_1 = 0: w and 2u are two right-Radau nodes with K̃ = 0. Impossible exactly (§6).
- b_1 ≠ 0: K_3(w, 2u) = 0, so this is a node set with y = w. Av⁴ ∈ E_5 vanishes on stages ≤ 8; V_11 = 0 fixes its defect constant at j_3(2u), so on weighted stages Av⁴ = c(c − 2u)T_y(c)/(60D(2u)) (109.1). Stage 8 is weighted at a twin c_8 ∉ {2u, y}, so T_y(c_8) = 0.
- Session 109's hand values of T_y at the four (node set, twin) pairs are +0.00193, −0.00521, −0.00255, −0.00632. None vanishes. ∎

### 3.4 Consequence

(6-C) is empty in every order, and with (6-S) the sub-leaf |Z′| = 6 is empty. For b_1 = 0 nothing rests on numbers beyond the exact gcd of §6. For b_1 ≠ 0 the numeric inputs are, at the two node sets only: j_3 and j_4 (session 106), T_y(n) (session 109) and the z = 8 determinant (session 111).

## 4. Computations to run

### Script DL (session 112)

**Purpose.**
- **Part A (exact):**
  - A1 to A3: the three spans of Lemma 112.1.
  - A4: the two values of h_c, the identity that gives C(u) = 0, and K_3(1, 2u) = 120C(u).
  - A5: the divided difference of Z_0/π.
  - A6: the K and T_y identities.
  - A7: a synthetic test of Case A.
  - A8: the right-Radau gcd of §6.
- **Part B (60 digits):** T_y(n) ≠ 0 at both other twins, at every real root of the non-trivial factors of Res_y(K_3(y, 2u), K̃(u, y)).

```python
import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, c6, a, b, c, aa = sp.symbols('t s u y c6 a b c aa')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def C(z): return 168*z**3 - 112*z**2 + 21*z - 1
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
J3 = sp.integrate(sp.expand(Z0), t)
fs = [Z0, t*Z0, (t - c6)*pi, t*(t - c6)*pi]
def cm(sub):
    rows = []
    for g in fs:
        g = sp.expand(g.subs(sub))
        rows.append([g.coeff(t, k) for k in range(1, 6)])
    return sp.Matrix(rows)
def rank3(sub): return cm(sub).rank() == 3 and cm(sub).subs(u, R(3, 7)).rank() == 3

# ---------------- Part A (exact) ----------------
qs = [sp.expand(sp.cancel(g/(t*(t - 2*u)))) for g in fs]
M = sp.Matrix([[q.coeff(t, k) for k in range(4)] for q in qs])
ratio = sp.cancel(M.det()/(u**2*c6*(c6 - 2*u)))
print("  A1 det/(u^2 c6 (c6-2u)) =", ratio, flush=True)
out("A1 Case A: the four functions lie in t(t-2u)P_3 and are independent unless c6 in {0, 2u}",
    all(Z(g.subs(t, 2*u)) for g in fs) and ratio.is_number and ratio != 0)
B = {c6: 2*u}
out("A2 Case B: rank 3, all with g(2u) = g'(2u) = 0; J3(2u) = 4u^5/15, J3' = Z0; (tD)' = 5D(1-t); "
    "D squarefree",
    rank3(B) and all(Z(g.subs(B).subs(t, 2*u)) and Z(sp.diff(g.subs(B), t).subs(t, 2*u)) for g in fs)
    and Z(J3.subs(t, 2*u) - R(4, 15)*u**5) and Z(sp.diff(J3, t) - Z0)
    and Z(sp.diff(t*D(t), t) - 5*D(1 - t)) and sp.discriminant(D(t), t) != 0)
Cc = {c6: 0}
out("A3 Case C: rank 3, all divisible by t^2 (t-2u); J3 divisible by t^3; D(0) = 5/126",
    rank3(Cc) and all(sp.rem(sp.expand(g.subs(Cc)), sp.expand(t**2*(t - 2*u)), t) == 0 for g in fs)
    and sp.rem(sp.expand(J3), t**3, t) == 0 and D(0) == R(5, 126))
num = sp.expand(79380*(D(s)*D(1 - t) - D(1 - s)*D(t)))
K3 = sp.expand(sp.cancel(num/(s - t)))
K3f = lambda p_, q_: K3.subs({s: p_, t: q_}, simultaneous=True)
j2 = J3.subs(t, 2*u)/(2*u*D(2*u))
hc = sp.cancel((J3 - j2*t*D(t))/(t*(t - 2*u)))
r1 = sp.cancel((D(0)*K3f(2*u, 2*u) + 5*D(1 - 2*u)*K3f(0, 2*u))/(D(2*u)*C(u)))
r2 = sp.cancel(K3f(1, 2*u)/C(u))
print("  A4 constants:", r1, r2, "(expected -600 and 120)", flush=True)
out("A4 h_c(0) = j3(2u) D(0)/(2u); h_c(2u) = -5 j3(2u) D(1-2u)/(2u); "
    "D(0)K3(2u,2u) + 5D(1-2u)K3(0,2u) = const D(2u) C(u); K3(1,2u) = const C(u), constants nonzero",
    Z(hc.subs(t, 0) - j2*D(0)/(2*u)) and Z(hc.subs(t, 2*u) + 5*j2*D(1 - 2*u)/(2*u))
    and r1.is_number and r1 != 0 and r2.is_number and r2 != 0)
f = lambda z: (Z0/pi).subs(t, z)
dd2 = f(a)/((a - b)*(a - c)) + f(b)/((b - a)*(b - c)) + f(c)/((c - a)*(c - b))
out("A5 second divided difference of Z0/pi is -u^2/(4(a-u)(b-u)(c-u))",
    Z(dd2 + u**2/(4*(a - u)*(b - u)*(c - u))))
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
Ty = Kt + 15*D(2*u)*t*(t - 2*u)*(t - y)
out("A6 K = (t-2u) K~; J3(t) 2u D(2u) - J3(2u) t D(t) = -(u t/30) K; "
    "(t-y) Z0 - J3 + j3(2u) t D = t (t-2u) T_y/(60 D(2u))",
    Z(Kt*(t - 2*u) - Kp) and Z(J3*2*u*D(2*u) - J3.subs(t, 2*u)*t*D(t) + u*t*Kp/30)
    and Z((t - y)*Z0 - J3 + j2*t*D(t) - t*(t - 2*u)*Ty/(60*D(2*u))))
u0, p0, c60 = R(3, 11), R(2, 5), R(5, 7)
vals = lambda nodes: sp.Matrix([[g.subs({u: u0, c6: c60, t: n}) for n in nodes] for g in fs])
V1 = vals([p0, R(1, 3), R(4, 5), R(9, 10)]); V2 = vals([p0, 2*u0, R(4, 5), R(9, 10)])
ns = V2.nullspace()
out("A7 synthetic Case A: no psi on four nodes without 2u; with 2u among them psi sits at 2u alone",
    V1.rank() == 4 and len(ns) == 1 and ns[0][1] != 0 and all(ns[0][k] == 0 for k in (0, 2, 3)))
qr = lambda z: D(1 - z)
dd = sp.expand(sp.cancel((qr(y) - qr(aa))/(y - aa)))
Ka = sp.expand(Kt.subs({u: aa/2, t: y}, simultaneous=True))
gg = sp.gcd(sp.Poly(sp.resultant(dd, Ka, y), aa, domain='QQ'),
            sp.Poly(sp.expand(126*qr(aa)), aa, domain='QQ'))
out("A8 no two distinct right-Radau nodes 2u, y satisfy K~(u,y) = 0 (gcd of degree 0)", gg.degree() == 0)

# ---------------- Part B (60 digits) ----------------
G3 = sp.expand(K3f(y, 2*u))
fl = sp.factor_list(sp.resultant(G3, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []
for fct, e in fl[1]:
    triv = Z(fct - u) or Z(fct - quart) or Z(fct + quart)
    print("  factor of degree %d, exponent %d%s" % (sp.Poly(fct, u).degree(), e,
          " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv: others.append(fct)
out("P a degree-12 factor besides u and 126 D(2u)", any(sp.Poly(g, u).degree() == 12 for g in others))
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G3, y).all_coeffs()]
okB = True; nroot = 0; lim = mp.mpf(10)**(-8)
for g in others:
    for r in sp.Poly(g, u).real_roots():
        uu = mp.mpf(str(sp.N(r, 70))); nroot += 1
        try:
            tw = sorted(mp.polyroots([h(uu) for h in cG], maxsteps=2000, extraprec=600),
                        key=lambda w: abs(fK(uu, w)))
            y0, n1, n2 = tw; D2 = Dm(2*uu)
            good = abs(fK(uu, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
            print("  u = %s: y = %s" % (mp.nstr(uu, 15), mp.nstr(y0, 15)), flush=True)
            for w in (n1, n2):
                k = fK(uu, w); sec = 15*D2*w*(w - 2*uu)*(w - y0)
                rel = abs(k + sec)/(abs(k) + abs(sec))
                print("     T_y(%s) = %s (relative size %s)" % (mp.nstr(w, 10), mp.nstr(k + sec, 8),
                      mp.nstr(rel, 4)), flush=True)
                good = good and rel > lim
        except Exception as ex:
            print("  u = %s: not evaluated (%s)" % (mp.nstr(uu, 15), ex), flush=True); good = False
        okB = okB and good
out("B at every real root (%d found): T_y(n) != 0 at both other twins" % nroot, nroot >= 2 and okB)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C)): Part A is exact; Part B is numeric at 60 "
      "digits. A1-A3, A7 PASS: Lemma 112.1, hence (7-III) with c_6 != c_7 (residual (6C-7r)) and order "
      "(8,9,10) Case 1 are empty. A4 PASS: order (8,9,10) Case 2 forces C(u) = 0 and is empty. A5, A6, A8 "
      "and B PASS: order (8,9,10) Case 3 is empty (b_1 = 0 exactly; b_1 != 0 on numbers). Not tested: the "
      "linear algebra of 112A and 112B on paper, 99.1, 108.1, 105.1, 110.1, 111.1 and the (alpha3) data.",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1, A2, A3 or A7 FAIL** refutes the matching case of Lemma 112.1. Theorem 112A and Case 1 of 112B then fall back to session 111's residual.
- **A4 FAIL** refutes Case 2 of 112B. If only the constants differ from −600 and 120 but are nonzero, the test passes and the argument stands.
- **A5 or A6 FAIL** refutes the reduction in Case 3.
- **A8 FAIL** means §6's exact certificate is not reproduced; the b_1 = 0 parts of sessions 108 to 112 would then rest on DA's numbers.
- **P FAIL** means §6's factorisation is not reproduced; Part B still runs on the factors found.
- **B PASS** confirms session 109's four values (margin 1e-8). **B FAIL** at a root u means that node set survives Case 3 of 112B, and several sub-cases of 109A to 111A; follow it under item 10 of the brief.

**Expected time.** Under 2 minutes: two resultants of cubics in y, a few 4 × 5 ranks, and the real roots of a degree-12 polynomial.


---

<!-- session 113, 2026-12-17 02:27, 19 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DL was given to me. Session 112 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 5 (first work on it):
- Lemma 49.1 is re-proved with its exact exception, which cuts the sub-leaf into three pieces.
- **The main piece is empty by hand proof, with no numbers and no node list**: W_4 = 0 with the six weighted stages after stage 1 on distinct nonzero nodes (Theorem 113A). This rests on the cited inputs listed below, which I cannot see.
- Two residual pieces remain open, (5-N) and (5-R). No candidate.

**Established this session.**
- **R [CHECKED].** Lemma 112.1 (all three spans), Step 0 and Case 2 of 112B. No error.
- **Lemma 113.1 [PROOF]** (49.1 re-proved, any s, no D(1)). rank(N_4|Z′) = |Z′| − dim D_4 + dim W_4 and |Z′| + 2 dim W_4 ≤ s − 6, unless b_1 = 1/25 and D(c) restricted to the weighted stages J′ ⊂ {2..s} lies in W_4; then the bound is s − 5. For |Z′| = 5 this gives either **(5-0)** W_4 = 0, or **(5-R)** b_1 = 1/25 and W_4 = span(D(c)|J′).
- **Lemma 113.2 (frame of (5-0)) [PROOF, given the inputs below].** Z′ = {2,3,4} plus two stages of {5,…,10}; b_11 ≠ 0; on weighted stages E_4-vectors equal their interpretation; v³ vanishes on stages ≤ 5. Under **(D)** (the six stages of J′ on distinct nonzero nodes): Δ_2(11) ≠ 0 and W_5 = span(cD(c)|J′).
- **Proposition 113.3 (patterns) [PROOF].** Under (5-0) and (D), Z′ is one of
  - P1 = {2,3,4,6,g}, g ∈ {8,9,10}, with b_5 ≠ 0 and c_6 = c_7;
  - P2 = {2,3,4,6,7};
  - P3 = {2,3,4,5,7}, with c_6 = 2u;
  - P4 = {2,3,4,5,6}.

  This is 6 stage orders out of 15.
- **Lemma 113.4 (three-node ending) [PROOF].** On three distinct nodes off {0, 2u, λ}, no nonzero functional kills (t − λ)π, t(t − λ)π and (t − λ)Z_0.
- **Theorem 113A [PROOF, given 113.2].** P1, P2, P3 and P4 are empty. So (5-0) with (D) is empty, for b_1 = 0 and b_1 ≠ 0 alike.
- **Lemma 113.5 [PROOF, given D_4 = span(1_T, η, cη)].** In (5-R) the weighted stages are four simple stages at the Radau nodes, plus two stages k < 12 and 12 at node 1 with b_k = −b_12 and η_k = η_12 ≠ 0. I cannot see whether sessions 49 or 96 treated this exception, so I list it as open.

**Sub-leaf |Z′| = 5.**

| Piece | Status |
|---|---|
| (5-0) with (D) | **empty: proof** (113.1–113A) |
| (5-N): W_4 = 0, two weighted stages at one node, or a weighted stage ≥ 2 at node 0 | open: framed (113.2 (a)–(c)) |
| (5-R): b_1 = 1/25, W_4 = span(D(c)) | open: rigid description (113.5) |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1 | open: framed | 49C, 96.3 |
| **\|Z′\| = 5, (5-0) with (D)** | **empty: proof** | 13A, 31.1, 49A, 49C, 58.1, 105.1, (α3); **113.1–113A** |
| **\|Z′\| = 5: (5-N), (5-R)** | **open: framed** | 113.1, 113.2, 113.5 |
| \|Z′\| = 6 | empty: proof; numbers at the two node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- The (α3) data: u = c_3 ≠ 0, c_4 = c_5 = 2u, 3, 4 ∉ T, η_3η_4 ≠ 0, and 13A (dim D_4 = 3). Together they give D_4 = span(1_T, η, cη).
- 31.1 and 49C: the first stage f with node off {0, u, 2u} has η_f ≠ 0.
- 49A, used only as dim N_5 ≥ 2.
- 58.1 (Δ_2 ∈ N_6), 105.1 (ladder), Fang's Lemma 6, Butcher's bound, and BJ/BL: K_4(0,0) = 25 and no five-node rule of degree 8 contains both 0 and 1.

Re-derived here: 49.1, 8E at level 5, 107.1 and 110.1 in the form used.

**Agenda.**
- R: settled through session 112; 113.1 to 113.5 and 113A are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 settled (numbers pending); |Z′| = 5 main piece settled, (5-N) and (5-R) open; |Z′| = 4 with dim W_4 = 1 and M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 18 sessions left).
- 114: (5-N).
- 115: (5-R).
- 116–117: |Z′| = 4 with dim W_4 = 1.
- 118–119: M = 1 with m = 1.
- 120: interim G.
- 121–123: L-L2, L-K, L-M1m3.
- 124–127: F and H.
- 128–131: G.

**Where session 114 should start.**
1. Referee 113.3 and 113A. Check hardest: the residue step of P2(a), case (iv) of P1, and the inputs 49A, 31.1 and 49C in this sub-leaf.
2. (5-N). A coincidence leaves at most five nonzero weighted node values, so the node sums form a six-node or five-node rule as in |Z′| = 6: a level set of φ (session 103) or a Radau set. Go through 113.3 and 113A and mark each use of (D). The uses are:
   - distinct nodes in the moment steps;
   - c_i ≠ 2u for i ≥ 8;
   - w ≠ 1;
   - y ≠ u.

   Two weighted stages i < j at one node have e_i − e_j ∈ N_4, in 𝒩 if j ≠ 12. A weighted stage i at node 0 has its row a_i in 𝒩.
3. (5-R). Test with v³ as here. On weighted stages an E_4-vector is p(c) + θ(e_k + e_12). The low weighted stages (≤ 6) sit at 2u or at node 1.

```json
{"session": 113, "item": "R+E",
 "verdict": "Session 112 refereed, stands (112.1 three spans, 112B Step 0 and Case 2). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 5 (first work). Lemma 113.1 re-proves 49.1 with its exact exception: |Z'| + 2 dim W_4 <= s-6 unless b_1 = 1/25 and D(c) on the weighted stages lies in W_4; so |Z'| = 5 splits into (5-0) W_4 = 0 and (5-R) b_1 = 1/25, W_4 = span(D(c)). Frame 113.2 of (5-0): Z' = {2,3,4} plus two of 5..10, b_11 != 0, E_4-vectors exact on weighted stages, v3 = pi(c) - (pi(x)/tau_2) tau vanishes on stages <= 5; under (D) (six weighted stages after stage 1 on distinct nonzero nodes) Delta_2(11) != 0 and W_5 = span(cD(c)) (given 49A as dim N_5 >= 2, 31.1, 49C). Proposition 113.3: under (5-0),(D) only the patterns P1 = {2,3,4,6,g} (g = 8,9,10; b_5 != 0, c_6 = c_7), P2 = {2,3,4,6,7}, P3 = {2,3,4,5,7} (c_6 = 2u), P4 = {2,3,4,5,6} occur. Theorem 113A (hand proof, no numbers, any b_1): all four are empty, so (5-0) with (D) is empty. Tools: Delta_2-moments (107.1) and the nu-test (110.1) on vectors vanishing on stages <= 6 or <= 7; P4: Z_0 P_2 + (t-c_6) pi P_2 = t(t-2u) P_4 forces w = 2u and Delta_2 = 0 on 7..10, then nu kills t(t-2u) P_3 on four nodes; P3: a cubic kappa K~(u,t) + 15 D(2u) kappa' t (t-2u)(t-y) with four roots, K~(u,0) = -10u^3/63 != 0; P2: residues of K~/(t(t-2u) Pi_4) force K~(u,0) = 0, or (c_6 = c_7) the divided difference of Z_0/pi; P1: four cases by the node of the zero-weight stage g, the last (c_g = w) by the three-node ending 113.4. Open in |Z'| = 5: (5-N) (W_4 = 0 with a repeated weighted node or a weighted stage at node 0) and (5-R) (rigid: four simple stages at the Radau nodes, a pair k, 12 at node 1 with b_k = -b_12, eta_k = eta_12 != 0). Also open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3; (Z12-R2) main kappa = 0 awaits DE A4. Script DM checks the identities, spans, residues and divided differences exactly. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 112; 113.1-113.5, 113A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 empty (numbers at the two node sets via DF, DH-DL pending); |Z'| = 5 empty by proof in its main piece (W_4 = 0, distinct nonzero weighted nodes), open in (5-N) and (5-R); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (5-N), then (5-R), then |Z'| = 4 with dim W_4 = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 112.1 [CHECKED].** The restriction tP_4 → ℝ^N is onto with kernel ℝ·tR_4, so H is a hyperplane containing tR_4.
- *Case A.* The four functions are t(t − 2u)·{q_1, tq_1, q_2, tq_2}, and q_1, q_2 are coprime exactly when c_6 ∉ {0, 2u}. So H = t(t − 2u)P_3 and ψ is a multiple of ev_2u. Then ν_X·2u·D(2u) = 0, while z_0(p) ≠ 0 because p ≠ 2u. Right.
- *Case B.* The span is t(t − 2u)²P_2. J_3(2u) ≠ 0 and J_3′(2u) = Z_0(2u) = 0 give H = {g : g′(2u) = 0}. Then tD and t·D(1 − t) in H give D(1 − 2u) = D′(1 − 2u) = 0. (F2) is right: β = 0 would give b_12·D(1)·h(1) = 0.
- *Case C.* The span is t²(t − 2u)P_2, and the t-coefficient argument is right in both sub-cases.

**112B, Step 0 [CHECKED].** The nodes c_s and w are distinct, so both moments give V_s = V_11 = 0. V_b puts the node other than c_7 at 2u. V_X at 2u gives ν_X = 0, and V_X at c_7 gives (c_6 − c_7)Z_0(c_7) = 0, which is false.

**112B, Case 2 [CHECKED].** The residue form of h_c(0)R_3(2u) = h_c(2u)R_3(0) is right: the numerator has degree 3 and the denominator degree 5. I did not re-derive 104.2; Script DL checks it.

## 3. Work

**Notation.** J′ is the set of weighted stages in {2,…,12}. π = t(t − u)(t − 2u), Z_0 = ∫π = t²(t − 2u)²/4, J_3 = ∫Z_0 = t³(3t² − 15ut + 20u²)/60. K = (t − 2u)K̃ is 38C's polynomial, with K̃(u, 0) = −10u³/63. Ω = J_3 − j_3(2u)·tD = −tK(u,t)/(60D(2u)). v³ = π(c) − (π(x)/τ_2)τ. δ_i = Δ_2(i), w = c_11, ν = Δ_2A.

**Tools (re-derived).**
- **(M)** (107.1). For V ∈ E_k vanishing on stages ≤ m: Σ_{i=m+1}^{11} δ_i c_i^j V_i = 0 for j ≤ 6 − k. This holds because Δ_2 ∈ N_6 and Δ_2(12) = 0.
- **(N)** (110.1). ν ∈ N_5 vanishes at stages 11, 12; ν(10) = δ_11·a_{11,10}; and b_11(1 − w)a_{11,10} = b_10(1 − c_10)²/2 − δ_10, from column 10 of D(1).
- **(DD)**. Z_0/π = (t − u)/4 − u²/(4(t − u)). Its divided difference is −u²/(4Π(n_i − u)) on three nodes and +u²/(4Π(n_i − u)) on four. Neither is zero.
- **(L)** (105.1). If v vanishes on stages ≤ m, X(v) vanishes on stages ≤ m + 1 and X(v)_{m+2} = a_{m+2,m+1}·v_{m+1}·(c_{m+1} − c_{m+2}).

### 3.1 Lemma 113.1 [PROOF]

**Rank.** The rows of N_4 that vanish on Z′ are the rows on {1} ∪ J′ that kill E_4 there. E_4 restricted to {1} ∪ J′ is P_4(c) ⊕ W_4, of dimension 5 + dim W_4; J′ has at least five node values (see below). With dim N_4 = s − dim D_4 − 5 (8E, π_4 = 0), the rank formula follows.

**Bound.** For w, w′ ∈ D_4 and p ∈ P_4 the order conditions give Σ_{J′} b_i w_i w′_i = 0 and Σ_{J′} b_i w_i p(c_i) = 0. So W_4 is orthogonal to W_4 + P_4(c)|J′ for the nondegenerate form diag(b) on ℝ^{J′}.
- J′ has at least five node values. Otherwise the node sums form a degree-8 rule on at most five nodes containing both 0 and 1, which does not exist (BL).
- If w = p(c) on J′ with w ∈ W_4, then ∫pr = b_1 p(0) r(0) for all r ∈ P_4. So p = b_1 p(0) K_4(·, 0) and p(0)(1 − 25b_1) = 0. Hence p = 0, or b_1 = 1/25 and p is a multiple of K_4(·, 0) = 630D.
- Off the exception, 2 dim W_4 + 5 ≤ |J′| = s − 1 − |Z′|. In the exception the 5 becomes 4. ∎

### 3.2 Lemma 113.2 (frame of (5-0)) [PROOF, given the inputs]

(a) D_4 = span(1_T, η, cη) vanishes on J′, so η_3η_4 ≠ 0 puts 3, 4 in Z′. If b_11 = 0, then a_{12,11} = 0 by D(1), and stage 11 can be deleted, against Butcher's bound. So Z′ = {2,3,4} plus two stages of {5,…,10}.

(b) For V ∈ E_4 with interpretation p, V − p(c) ∈ D_4, so V = p(c) on weighted stages.

(c) v³ vanishes at stages 1, 3, 4, 5 because π vanishes at 0, u, 2u; at stage 2 by construction; and at stage 5 if 5 ∈ T, because then x = 2u. On weighted stages v³ = π(c).

(d) Under (D): δ_11 = b_12 a_{12,11} − b_11(1 − w²)/2 = b_11(1 − w)²/2 ≠ 0.

(e) Under (D): W_5 = span(cD(c)|J′).
- dim E_5 ≤ 10 by 49A, and dim E_5 = dim D_5 + 6 − π_5 with π_5 ≤ 1, so dim D_5 ≤ 5.
- 1_T, η, cη, c²η are independent, since η is nonzero at the three nodes u, 2u, c_f. They vanish on J′. So dim W_5 ≤ 1.
- One of the stages 5, 6, 7 is weighted. There (A²v³)_i = 0 while J_3(c_i) ≠ 0, since J_3 has no real root except 0. So W_5 ≠ 0.
- Hence dim D_5 = 5 and π_5 = 1, that is cD(c) ∈ D_5. It is nonzero at stage 12. ∎

So for V ∈ E_5 with interpretation p: V = p(c) + n_V·cD(c) on weighted stages.

### 3.3 Proposition 113.3 (patterns) [PROOF]

Assume (5-0) and (D). Av³ vanishes on stages ≤ 6 and equals Z_0(c) on weighted stages.
- Stages 5 and 6 are not both weighted: both would sit at 2u.
- **Stage 6 weighted.** Then c_6 = 2u and v³_6 = 0, so Av³ vanishes on stages ≤ 7. A weighted stage 7 would have Z_0(c_7) = 0, against (D). So Z′ = P3.
- **Stage 5 weighted.** (A²v³)_5 = 0 gives D(2u) ≠ 0 and A²v³ = Ω(c) on weighted stages. X(v³)_5 = 0 gives X(v³) = 0 on weighted stages. If stage 7 is weighted, (Av³)_7 = a_76 v³_6 = Z_0(c_7) ≠ 0, and by (L) X(v³)_7 = a_76 v³_6 (c_6 − c_7) = 0. So c_6 = c_7 =: y, and the remaining zero-weight stage is g ∈ {8, 9, 10}: P1. Also Ω(y) = 0, that is K̃(u, y) = 0; this is not used below. If stage 7 has zero weight: P2.
- **Stages 5, 6 of zero weight:** P4. ∎

### 3.4 Lemma 113.4 (three-node ending) [PROOF]

Let n_1, n_2, n_3 be distinct and off {0, 2u, λ}. Let ψ on them kill m_λ = (t − λ)π, t·m_λ and (t − λ)Z_0. Put θ_i = ψ_i·m_λ(n_i).
- If no n_i equals u: θ kills 1 and t, so θ_i = θ_0/Π_3′(n_i). The third condition is θ_0·(Z_0/π)[n_1, n_2, n_3] = 0, so θ_0 = 0 by (DD), and ψ = 0.
- If n_1 = u: θ_1 = 0, so θ_2 = θ_3 = 0 and ψ sits at u. The third condition is ψ_1(u − λ)u⁴/4 = 0 with λ ≠ n_1 = u, so ψ = 0. ∎

### 3.5 Theorem 113A [PROOF, given 113.2]

**P4** (weighted: 7,…,12).
1. v³_6 ≠ 0. Otherwise Av³ vanishes on stages ≤ 7, so c_7 = 2u; then v³_7 = 0 and Z_0(c_8) = 0, against (D). Hence c_6 ∉ {0, u, 2u}.
2. Av³ and (c − c_6)∘v³ lie in E_4 and vanish on stages ≤ 6, with weighted values Z_0 and g_6 = (t − c_6)π. By (M) with j ≤ 2, δ on stages 7..11 kills Z_0P_2 + g_6P_2 = t(t − 2u)·(q_1P_2 + q_2P_2) = t(t − 2u)P_4. Here q_1 = t(t − 2u)/4 and q_2 = (t − u)(t − c_6) are coprime. On five distinct nonzero nodes this forces δ_i = 0 unless c_i = 2u. Since δ_11 ≠ 0: w = 2u and δ_7 = … = δ_10 = 0.
3. By (N), a_{11,10} ≠ 0 and ν(10) ≠ 0. For V ∈ E_5 vanishing on stages ≤ 6, Σ_{i=7}^{10} ν(i)V_i = 0. With V = Av³, c∘Av³, (c − c_6)∘v³, c(c − c_6)∘v³, the row (ν(7), …, ν(10)) kills t(t − 2u)P_3 on four distinct nodes off {0, 2u}. So it is zero. Contradiction.

**P3** (weighted: 6 at 2u, and 8,…,12).
1. v³ vanishes on stages ≤ 6, Av³ on ≤ 7, A²v³ on ≤ 8. Stage 6 gives D(2u) ≠ 0 and A²v³ = Ω(c) on weighted stages. Stage 8 gives K̃(u, y) = 0 with y := c_8.
2. (M) for Av³, j ≤ 2: δ_i Z_0(c_i) = κ/Π_4′(c_i) on stages 8..11, and κ ≠ 0 because δ_11 Z_0(w) ≠ 0.
3. (M) for A²v³, j ≤ 1: δ_i Ω(c_i) = κ′/Π_3′(c_i) on stages 9..11.
4. Dividing: κΩ = κ′(t − y)Z_0 at c_9, c_10, c_11. So the cubic F = κK̃(u, t) + 15D(2u)κ′·t(t − 2u)(t − y) vanishes there, and at y. Four distinct roots give F ≡ 0, and F(0) = κK̃(u, 0) ≠ 0. Contradiction.

**P2** (weighted: 5 at 2u, and 8,…,12; so c_8, …, c_11 ∉ {0, 2u}).

*(a) c_6 ≠ c_7.*
- V_X = X(v³) − (c_6 − c_7)Av³ and V_a = (c − c_7)∘Av³ lie in E_5 and vanish on stages ≤ 7. Their weighted values are −(c_6 − c_7)Z_0 and (t − c_7)Z_0.
- (M) with j ≤ 1 gives δ_i Z_0(c_i) = κ/Π_4′(c_i) on stages 8..11, with κ ≠ 0.
- (M) for A²v³ gives Σ r(c_i)c_i^j/Π_4′(c_i) = 0 for j = 0, 1, with r = K̃(u, t)/(t(t − 2u)).
- The residues of K̃·t^j/(t(t − 2u)Π_4) sum to zero. For j = 1 this gives K̃(u, 2u) = 0; then j = 0 gives K̃(u, 0) = 0. Contradiction.

*(b) c_6 = c_7 = λ.*
- v⁴ = (c − λ)∘v³ ∈ E_4 and V_a = (c − λ)∘Av³ ∈ E_5 vanish on stages ≤ 7. (M) for v⁴ gives δ_i m_λ(c_i) = κ/Π_4′(c_i).
- If κ ≠ 0: Σ δ_i (V_a)_i = κ·(Z_0/π)[c_8, …, c_11] ≠ 0 by (DD). Contradiction.
- So κ = 0, and δ sits on stages S ⊂ {8,…,11} at nodes in {u, λ}, with 11 ∈ S. (M) for V_a with j ≤ 1 gives (c_i − λ)Z_0(c_i) = 0 on S. So S = {11}, w = λ and δ_10 = 0.
- Then ν(10) ≠ 0 by (N), and (ν(8), ν(9), ν(10)) kills m_λ, t·m_λ and (t − λ)Z_0 on nodes off {0, 2u, λ}. This contradicts 113.4.

**P1** (weighted: 5 at 2u, 7 at y = c_6, s_1 and s_2 in {8, 9, 10} at n_1 and n_2, 11, 12; zero-weight g).

v⁴ = (c − y)∘v³ and V_a = (c − y)∘Av³ vanish on stages ≤ 7. Put x_i = δ_i v⁴_i. Fact (★): (V_a)_11 = (w − y)Z_0(w) ≠ 0.

*(i) c_g ∉ {y, n_1, n_2, w}.* (M) for v⁴ gives x_i = κ/Π_4′(c_i) on four distinct nodes.
- If κ ≠ 0: put F_i = (V_a)_i/v⁴_i, which is (Z_0/π)(c_i) at weighted stages. (M) for V_a gives Σ F_i c_i^j/Π_4′(c_i) = 0 for j = 0, 1. The combination (j = 1) − c_g·(j = 0) is (Z_0/π)[n_1, n_2, w] = 0, against (DD).
- If κ = 0: x_11 = 0 gives π(w) = 0, so w = u, and δ_{s_1} = δ_{s_2} = 0. The two moments of V_a on {g, 11}, with c_g ≠ w, give (V_a)_11 = 0, against (★).

*(ii) c_g = y.* Then v⁴_g = (V_a)_g = 0. On the three nodes n_1, n_2, w, (M) for v⁴ gives x = 0, so w = u and δ_{s_i} = 0. Then (V_a)_11 = 0, against (★).

*(iii) c_g = n_1 (or n_2).* The node classes are {g, s_1}, {s_2}, {11}. (M) for v⁴ makes every class sum zero: w = u and δ_{s_2} = 0. The two moments of V_a on the classes n_1 and w give (V_a)_11 = 0, against (★).

*(iv) c_g = w.* The node classes are {s_1}, {s_2}, {g, 11}.
- (M) for v⁴: δ_{s_i} = 0 unless n_i = u.
- If δ_{s_1} ≠ 0 with n_1 = u: the moments of V_a on the classes u and w give δ_{s_1}(u − y)u⁴/4 = 0. This is false, since y ≠ n_1.
- So δ_{s_1} = δ_{s_2} = 0, and δ_g V_g + δ_11 V_11 = 0 for V ∈ E_6 vanishing on stages ≤ 7. By (★), δ_g ≠ 0, so V_g = θV_11 with θ ≠ 0.
- a_{11,10} ≠ 0 by (N): for g = 10 because δ_10 ≠ 0 = b_10, otherwise because δ_10 = 0 ≠ b_10.
- So ψ = (ν(s_1), ν(s_2), θν(g)) on (n_1, n_2, w) is nonzero and kills m_y, t·m_y and (t − y)Z_0. The nodes are off {0, 2u, y}. This contradicts 113.4. ∎

**Remark [PROOF].** P4, and P1 after its preliminaries, use only E_4-vectors and their products with c. P2(a) and P3 need W_5 = span(cD(c)). P1 and P2 need only dim W_5 ≤ 1, for ν_X = 0.

### 3.6 Lemma 113.5: the shape of (5-R) [PROOF, given D_4 = span(1_T, η, cη)]

dim W_4 = 1 makes η|J′ and cη|J′ dependent, so η|J′ sits on one node γ and W_4 = span(η|J′) = span(D(c)|J′).
- Hence D(c_i) = 0 at weighted stages off γ, and D(γ) ≠ 0. Stage 12 gives γ = 1.
- The weighted nodes lie in {0, ξ_1, …, ξ_4, 1}. A degree-8 rule on these six nodes is the Radau rule, so the node sum at 1 is zero.
- Six stages: one at each ξ_i, and k < 12 and 12 at node 1 with b_k = −b_12 and η_k = η_12 ≠ 0. All E_4-vectors agree at k and 12, so e_k − e_12 ∈ N_4.
- Stage 3 (η_3 ≠ 0) has zero weight unless k = 3 and u = 1. Stage 4 has zero weight unless k = 4 and 2u = 1. ∎

Not closed; see the STATE.

## 4. Computations to run

### Script DM (session 113)

**Purpose.** Exact checks of the algebra used in 113.1 to 113A:
- A1: J_3 and its real roots.
- A2: K̃, Ω, K̃(u, 0).
- A3: (DD) on three and four nodes.
- A4: the coprimality behind both span claims.
- A5: the residue identities of P2(a).
- A6: the cubic identity of P3.
- A7: K_4(·, 0) = 630D.
- A8: δ_11 and (N).
- A9: synthetic rank tests for P4.
- A10: the ladder (L) on a random tableau.
- A11: Lemma 113.4 on synthetic nodes.

```python
import sympy as sp, random
from sympy import Rational as R
t, u, y, c6, a, b, c, d, k1, k2 = sp.symbols('t u y c6 a b c d k1 k2')
w, b10, b11, b12, c10, a1110 = sp.symbols('w b10 b11 b12 c10 a1110')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
J3 = sp.integrate(sp.expand(Z0), t)
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
j2 = J3.subs(t, 2*u)/(2*u*D(2*u)); Om = J3 - j2*t*D(t)
quad = 3*t**2 - 15*u*t + 20*u**2
out("A1 J3 = t^3 (3t^2-15ut+20u^2)/60, quadratic has discriminant -15u^2, J3(2u) = 4u^5/15",
    Z(J3 - t**3*quad/60) and Z(sp.discriminant(quad, t) + 15*u**2) and Z(J3.subs(t, 2*u) - R(4, 15)*u**5))
out("A2 K = (t-2u) K~, K~ cubic in t, K~(u,0) = -10u^3/63, Omega = -t K/(60 D(2u))",
    Z(Kt*(t - 2*u) - Kp) and sp.degree(Kt, t) == 3 and Z(Kt.subs(t, 0) + R(10, 63)*u**3)
    and Z(Om + t*Kp/(60*D(2*u))))
f = lambda z: (Z0/pi).subs(t, z)
def dd(nodes):
    return sum(f(n)/sp.prod([n - m for m in nodes if m != n]) for n in nodes)
out("A3 divided differences of Z0/pi: -u^2/(4 prod) on three nodes, +u^2/(4 prod) on four",
    Z(dd([a, b, c]) + u**2/(4*(a - u)*(b - u)*(c - u)))
    and Z(dd([a, b, c, d]) - u**2/(4*(a - u)*(b - u)*(c - u)*(d - u))))
q1 = t*(t - 2*u); q2 = (t - u)*(t - c6)
res = sp.resultant(q1, q2, t)
def cmat(polys, n):
    return sp.Matrix([[sp.expand(p).coeff(t, k) for k in range(n)] for p in polys])
M3 = cmat([q1, t*q1, q2, t*q2], 4)
M5 = cmat([q1, t*q1, t**2*q1, q2, t*q2, t**2*q2], 5).subs({u: R(3, 11), c6: R(5, 7)})
out("A4 Res(q1,q2) = +-u^2 c6 (2u-c6); q1 P_1 + q2 P_1 = P_3 (det^2 = Res^2); q1 P_2 + q2 P_2 = P_4",
    Z(res**2 - (u**2*c6*(2*u - c6))**2) and Z(M3.det()**2 - res**2) and M5.rank() == 5)
okA5 = True
for nodes in ([R(1, 3), R(3, 5), R(4, 7), R(8, 9)], [R(-1, 4), R(2, 9), R(5, 6), R(7, 5)]):
    P4 = sp.prod([t - n for n in nodes]); dP = sp.diff(P4, t)
    r = Kt/(t*(t - 2*u))
    S = [sum((r*t**j/dP).subs(t, n) for n in nodes) for j in (0, 1)]
    okA5 = okA5 and Z(S[1] + Kt.subs(t, 2*u)/P4.subs(t, 2*u)) \
        and Z(S[0] - Kt.subs(t, 0)/(2*u*P4.subs(t, 0)) + Kt.subs(t, 2*u)/(2*u*P4.subs(t, 2*u)))
out("A5 P2(a): the two moment sums equal minus the residues at 0 and 2u (two rational node sets)", okA5)
F = k1*Kt + 15*D(2*u)*k2*t*(t - 2*u)*(t - y)
out("A6 P3: k1 Omega - k2 (t-y) Z0 = -t (t-2u) F/(60 D(2u)), F(0) = k1 K~(u,0)",
    Z(k1*Om - k2*(t - y)*Z0 + t*(t - 2*u)*F/(60*D(2*u))) and Z(F.subs(t, 0) - k1*Kt.subs(t, 0)))
out("A7 K_4(t,0) = 630 D(t): reproduces p(0) on P_4, and 630 D(0) = 25",
    all(sp.integrate(630*D(t)*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5))
    and 630*D(0) == 25)
a1211 = b11*(1 - w)/b12
a1210 = (b10*(1 - c10) - b11*a1110)/b12
out("A8 Delta_2(11) = b11 (1-w)^2/2; Delta_2(10) = -b11 (1-w) a_{11,10} + b10 (1-c10)^2/2",
    Z(b12*a1211 - b11*(1 - w**2)/2 - b11*(1 - w)**2/2)
    and Z(b11*w*a1110 + b12*a1210 - b10*(1 - c10**2)/2 + b11*(1 - w)*a1110 - b10*(1 - c10)**2/2))
u0, c60 = R(3, 11), R(5, 7); sub = {u: u0, c6: c60}
g6 = (t - c6)*pi
def vals(fs, nodes): return sp.Matrix([[g.subs(sub).subs(t, n) for n in nodes] for g in fs])
fs5 = [Z0*t**j for j in range(3)] + [g6*t**j for j in range(3)]
fs4 = [Z0*t**j for j in range(2)] + [g6*t**j for j in range(2)]
n5 = [R(1, 3), R(2, 5), R(4, 7), R(3, 4), R(8, 9)]; n5b = [R(1, 3), R(2, 5), R(4, 7), R(3, 4), 2*u0]
ns = vals(fs5, n5b).nullspace()
out("A9 P4: delta = 0 on five nodes off {0,2u}; with a node 2u delta sits there; nu = 0 on four nodes",
    vals(fs5, n5).rank() == 5 and len(ns) == 1 and all(ns[0][k] == 0 for k in range(4))
    and ns[0][4] != 0 and vals(fs4, n5[:4]).rank() == 4)
random.seed(113); okL = True
for trial in range(3):
    n = 8; A = sp.zeros(n, n)
    for i in range(n):
        for j in range(i): A[i, j] = R(random.randint(-9, 9), random.randint(1, 7))
    cv = A*sp.ones(n, 1); m = 3
    v = sp.Matrix([0]*m + [R(random.randint(1, 9), random.randint(1, 5)) for _ in range(n - m)])
    had = lambda p, q: sp.Matrix([p[i]*q[i] for i in range(n)])
    X = A*(A*v + had(cv, v)) - had(cv, A*v)
    okL = okL and all(X[i] == 0 for i in range(m + 1)) \
        and X[m + 1] == A[m + 1, m]*v[m]*(cv[m] - cv[m + 1])
out("A10 ladder (L): X(v) vanishes on stages <= m+1, X(v)_{m+2} = a_{m+2,m+1} v_{m+1} (c_{m+1}-c_{m+2})", okL)
lam0 = R(2, 3); okE = True
for nodes in ([R(1, 3), R(4, 7), R(8, 9)], [u0, R(4, 7), R(8, 9)]):
    fsE = [(t - lam0)*pi, t*(t - lam0)*pi, (t - lam0)*Z0]
    okE = okE and sp.Matrix([[g.subs(u, u0).subs(t, n) for n in nodes] for g in fsE]).rank() == 3
out("A11 Lemma 113.4 on synthetic nodes (without and with a node at u): only psi = 0", okE)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-0) with distinct nonzero weighted nodes): "
      "everything here is exact. A1-A11 PASS confirms the identities, spans, residues and divided "
      "differences used in Lemmas 113.1-113.4 and Theorem 113A (patterns P1-P4 empty). Not tested: the "
      "arguments on paper, the inputs 13A, 31.1, 49A, 49C, 58.1 and the (alpha3) data, and the open "
      "pieces (5-N) and (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 or A2 FAIL** refutes 113.2(e), 113.3 and the values K̃(u, 0), Ω used in P2(a) and P3.
- **A3 FAIL** refutes (DD), hence P2(b), P1 (i) and (iv), and 113.4.
- **A4 or A9 FAIL** refutes the span claims of P4. A4 also re-checks Case A of 112.1.
- **A5 FAIL** refutes P2(a). **A6 FAIL** refutes P3.
- **A7 FAIL** refutes the exception in 113.1.
- **A8 FAIL** refutes 113.2(d) and (N).
- **A10 FAIL** refutes (L) as used in 113.3 and P2(a).
- **A11 FAIL** refutes 113.4.

ALL PASS confirms the algebra only; the case logic of 113.3 and 113A is on paper.

**Expected time.** Under 1 minute. The heaviest step is A3, a rational identity in five symbols.


---

<!-- session 114, 2026-12-17 02:37, 10 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DM was given to me. Session 113 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 5, piece **(5-N)** (W_4 = 0, weighted nodes not distinct and nonzero):
- (5-N) is exactly "one coincidence" among stage 1 and the six weighted stages J′ (Lemma 114.1).
- Only ten stage orders can occur: session 113's P1 to P4, each now with one coincidence, and two new families Q1, Q2 (Lemma 114.2).
- **Q1, Q2, and P3 with stage 6 at node 0 are empty by hand proof**, with no numbers and no node list, for any b_1 (Theorems 114A, 114B).
- Not closed: the residual (5-N′) below, and (5-R). No candidate.

**Established this session.**
- **R [CHECKED].** 113.1, 113.3 and 113A re-derived: the residues of P2(a), all four cases of P1, P3 and P4. No error.
- **Lemma 114.1 [PROOF].** In (5-0) the seven stages {1} ∪ J′ have n = 6 or 7 node values; n = 5 is impossible. So (5-N) is n = 6: exactly one pair of these stages shares a node.
- **Lemma 114.2 (chain and orders) [PROOF, given c_5 = 2u from the (α3) data].** If v³ vanishes on stages ≤ m and stage m + 1 is weighted, then c_{m+1} ∈ {0, 2u} and v³ vanishes on stages ≤ m + 1. At most two stages of J′ lie on {0, 2u}, and two use up the coincidence. Hence Z′ is one of:
  - Q1 = {2,3,4,7,z}, z ∈ {8,9,10}, with stages 5, 6 weighted and c_6 ∈ {0, 2u};
  - Q2 = {2,3,4,5,8}, with stages 6, 7 weighted on {0, 2u};
  - P1′ = {2,3,4,6,g}; P2′ = {2,3,4,6,7}; P3′ = {2,3,4,5,7}, c_6 ∈ {0, 2u}; P4′ = {2,3,4,5,6}.
- **Lemma 114.3 (two-node ending) [PROOF].** On two distinct nodes off {0, 2u, λ}, no nonzero functional kills (t − λ)π, t(t − λ)π and (t − λ)Z_0.
- **Lemma 114.4 (𝒩-frame) [PROOF, given dim 𝒩 = 3 from 13A].** Let the coincident pair be i < j ≤ 9, ε = e_j − e_i, and let w ≠ 1 and a_{11,10} ≠ 0. Then 𝒩 = span(Δ_2, ν, ε), (c − c_10)ν ∈ ℝε and (c − w)(c − c_10)Δ_2 ∈ ℝε. So ν sits on node c_10 and on {i, j}.
- **Theorem 114A [PROOF].** Q1 and Q2 are empty.
- **Theorem 114B [PROOF, given dim N_5 ≥ 2 from 49A].** P3′ with c_6 = 0 is empty.

**Sub-leaf |Z′| = 5.**

| Piece | Status |
|---|---|
| (5-0) with (D) | empty: proof (113A) |
| (5-N): Q1, Q2, and P3′ with c_6 = 0 | **empty: proof** (114.1–114B) |
| (5-N′): P1′, P2′, P4′ with one coincidence; P3′ with c_6 = 2u and one further coincidence | open: framed (114.1, 114.2, 114.4) |
| (5-R): b_1 = 1/25, W_4 = span(D(c)) | open: rigid description (113.5) |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1 | open: framed | 49C, 96.3 |
| \|Z′\| = 5, (5-0) with (D) | empty: proof | 113.1–113A |
| **\|Z′\| = 5, (5-N): Q1, Q2, P3′ with c_6 = 0** | **empty: proof** | 13A, 49A, (α3), 58.1; **114.1–114B** |
| \|Z′\| = 5: (5-N′), (5-R) | open: framed | 113.5, 114.1–114.4 |
| \|Z′\| = 6 | empty: proof; numbers at the two node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- The (α3) data: u = c_3 ≠ 0, c_4 = c_5 = 2u, τ a multiple of 1_T. With 13A they give D_4 = span(1_T, η, cη), dim N_4 = 4 and dim 𝒩 = 3.
- 113.2(e)'s inputs, used here only as dim W_5 ≤ 1: 49A (dim N_5 ≥ 2), 31.1 and 49C.
- 58.1 (Δ_2 ∈ N_6) and Fang's Lemma 6.

Re-derived here: the ladder 105.1, π_5 ≤ 1, κ_4 ∈ N_4, and (M), (N) in the form used.

**Agenda.**
- R: settled through session 113. 114.1 to 114.4, 114A and 114B are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 settled (numbers pending); |Z′| = 5 open in (5-N′) and (5-R); |Z′| = 4 with dim W_4 = 1 and M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim near session 120.

**Plan** (about 17 sessions left).
- 115: (5-N′).
- 116: (5-R).
- 117–118: |Z′| = 4 with dim W_4 = 1.
- 119: M = 1 with m = 1.
- 120: interim G, then continue M = 1.
- 121–123: L-L2, L-K, L-M1m3.
- 124–126: F and H.
- 127–130: G.

**Where session 115 should start.**
1. Referee 114.1, 114.4 and 114B (Case I-a hardest: the two quintics G and H̃).
2. (5-N′). Split by the coincident pair {i, j}:
   - j ≤ 9, w ≠ 1, a_{11,10} ≠ 0: by 114.4, ν(k) = 0 for k ≤ 9 off node c_10 and off the pair. Test ν on Av³, c∘Av³, (c − c_6)∘v³. In P4′, ν kills t(t − 2u)P_3 on stages 7 to 10; in P3′ with c_6 = 2u, it kills Z_0 and tZ_0 on stages 8 to 10. Start with these two orders, where stages 8 to 11 are all weighted.
   - a_{11,10} = 0: then δ_10 = b_10(1 − c_10)²/2 by (N).
   - j ∈ {10, 11}: ε has top 10 or 11; redo 114.4 with the tops.
   - the pair {k, 12} at node 1: no pair row in 𝒩; for k = 11, δ_11 = 0.
   - P1′ with c_7 ∈ {0, 2u}: then v³ is nonzero only at stage 6 among stages ≤ 7, and Av³, X(v³) vanish on stages ≤ 7.
3. (5-R) as in session 113's note.

```json
{"session": 114, "item": "R+E",
 "verdict": "Session 113 refereed, stands (113.1, 113.3, 113A: residues of P2(a), the four cases of P1, P3, P4 re-derived). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 5, piece (5-N) (W_4 = 0, weighted nodes not distinct and nonzero), hand proofs, no numbers, any b_1. Lemma 114.1: kappa_4 = b*630D(c) - e_1 lies in N_4 and vanishes on Z', so five node values on {1} + J' would force the left Radau rule plus a zero-sum node 1, i.e. six values; hence (5-N) = exactly one coincidence among stage 1 and the six weighted stages. Lemma 114.2 (chain): if v3 vanishes on stages <= m and stage m+1 is weighted then c_{m+1} is 0 or 2u and v3 vanishes on stages <= m+1; so only ten stage orders occur: P1-P4 of session 113 (each with one coincidence) and two new families Q1 = {2,3,4,7,z} (z = 8,9,10; stages 5,6 weighted, c_6 in {0,2u}) and Q2 = {2,3,4,5,8} (stages 6,7 weighted on {0,2u}). Theorem 114A: Q1 and Q2 are empty (Q2: the Delta_2-moments of Av3 on stages 9,10,11 force Delta_2(11) = 0; Q1: ladder gives c_7 = c_8 or the same moment contradiction, then v4 = (c-c_8)v3 vanishes on stages <= 8 and the nu-test ends on two nodes by Lemma 114.3). Lemma 114.4 (N-frame, given dim N_4^0 = 3): with the coincident pair i < j <= 9, w != 1 and a_{11,10} != 0, N_4^0 = span(Delta_2, nu, e_j - e_i), so nu = Delta_2 A sits on node c_10 and on the pair. Theorem 114B: P3 = {2,3,4,5,7} with stage 6 weighted at node 0 is empty: if w != 2u the quintics kappa Omega_8 - kappa'(t-c_8)Z_0 and kappa z_0(c_8) tD - kappa Z_0 - kappa''(t-c_8)Z_0 are both multiples of t Pi_4, which puts J_3 in span(tD, Z_0, tZ_0), false (c_7 != c_8), or three nodes at u (c_7 = c_8); if w = 2u the N-frame gives nu(8) = nu(9) = 0 and nu(10) Z_0(c_10) = 0. Open in |Z'| = 5: (5-N') = P1, P2, P4 with one coincidence and P3 with c_6 = 2u and one further coincidence; (5-R). Also open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3; (Z12-R2) main kappa = 0 awaits DE A4. Script DN checks the identities exactly. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 113; 114.1-114.4, 114A, 114B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 empty (numbers at the two node sets via DF, DH-DL pending); |Z'| = 5 empty by proof for distinct nonzero weighted nodes and for the orders Q1, Q2 and P3 with c_6 = 0 of (5-N), open in (5-N') and (5-R); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim near session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (5-N') with the N-frame 114.4, then (5-R), then |Z'| = 4 with dim W_4 = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**113.1 [CHECKED].** The rank formula and the bound are right. J′ has at least five node values: with four, the node sums give a degree-8 rule on at most five nodes that must use both 0 and 1, and none exists.

**113.3 [CHECKED].** A weighted stage 6 has Z_0(c_6) = 0, so c_6 = 2u under (D). With stage 5 weighted and stage 7 weighted, (Av³)_7 = a_76v³_6 = Z_0(c_7) ≠ 0 and X(v³)_7 = a_76v³_6(c_6 − c_7) = 0, so c_6 = c_7. The list P1 to P4 is complete under (D).

**113A, P2(a) [CHECKED].** Ω/Z_0 = −K̃(u,t)/(15D(2u)·t(t − 2u)). The moment sums are the residue sums of K̃t^j/(t(t − 2u)Π_4) at the roots of Π_4. For j = 1 the degree is −2 and the only other pole is 2u, so K̃(u, 2u) = 0. For j = 0 the pole at 0 remains, so K̃(u, 0) = 0. But K̃(u, 0) = K(u, 0)/(−2u) = −10u³/63.

**113A, P1 [CHECKED].**
- (i): κ ≠ 0 makes v⁴_g ≠ 0, so F_g is defined. The combination (j = 1) − c_g(j = 0) is the divided difference of Z_0/π on n_1, n_2, w.
- (iv): after the v⁴-moments at most one δ_{s_i} survives, so V_a's two moments sit on two classes and both class sums vanish. θ ≠ 0, a_{11,10} ≠ 0 in both sub-cases, and 113.4 applies because n_1, n_2, w are off {0, 2u, y} by (D).

**113A, P3 and P4 [CHECKED].** In P4, q_1P_2 + q_2P_2 = P_4 because q_1, q_2 are coprime for c_6 ∉ {0, 2u}.

**Inputs.** I cannot see 49A, 31.1 or 49C. 113.2(e) uses them only for dim D_5 ≤ 5 and the independence of 1_T, η, cη, c²η. Its step "π_5 = 1 means cD(c) ∈ D_5" is right: a polynomial p of degree ≤ 5 with p(c) ∈ D_5 has p(0) = 0 and is orthogonal to P_3, so p is a multiple of tD.

## 3. Work

**Setting and notation.** As in session 113: (5-0), that is M = 0, |Z′| = 5, W_4 = 0, with D(1) and c_12 = 1. J′ is the set of the six weighted stages in {2,…,12}. π = t(t − u)(t − 2u), Z_0 = ∫π, J_3 = ∫Z_0, m_λ = (t − λ)π, z_0 = Z_0/(tD), j_3 = J_3/(tD). v³ = π(c) − (π(x)/τ_2)τ vanishes on T and on stages ≤ 5, and equals π(c) off T. δ_i = Δ_2(i), w = c_11, ν = Δ_2A. 𝒩 is the set of rows of N_4 that vanish at stage 12.

**Tools (from session 113, re-derived there).**
- **(M)** For V ∈ E_k vanishing on stages ≤ m: Σ_{i=m+1}^{11} δ_i c_i^j V_i = 0 for j ≤ 6 − k.
- **(N)** ν ∈ N_5 vanishes at stages 11, 12; ν(10) = δ_11 a_{11,10}; b_11(1 − w)a_{11,10} = b_10(1 − c_10)²/2 − δ_10. Also δ_11 = b_11(1 − w)²/2.
- **(L)** If v vanishes on stages ≤ m, then Av vanishes on stages ≤ m + 1, X(v) on stages ≤ m + 1, and X(v)_{m+2} = a_{m+2,m+1}v_{m+1}(c_{m+1} − c_{m+2}).
- **(W)** dim W_5 ≤ 1 (113.2(e), which does not use (D) for this). X(v³) ∈ D_5, because (tZ_0)′ = Z_0 + tπ. (A²v³ − J_3(c))|J′ ∈ W_5.

### 3.1 Lemma 114.1 (one coincidence) [PROOF]

Let n be the number of node values of the seven stages {1} ∪ J′.
- R, the rows of N_4 that vanish on Z′, has dimension 4 − rank(N_4|Z′) = 2 by 113.1, and is the set of rows on {1} ∪ J′ that kill P_4(c). So n ≥ 5.
- κ_4 = b∘630D(c) − e_1 lies in R. For V ∈ E_4 with interpretation p, b·(630D(c)∘V) = ∫K_4(·,0)p = p(0) = V_1.
- Suppose n = 5. Then every row of R has zero sums on each node class. For κ_4 this says: the weights at node 0 sum to 1/25; the sum is zero at node 1 (D(1) ≠ 0) and at every node γ with D(γ) ≠ 0. So the node sums form a degree-8 rule on {0, ξ_1, …, ξ_4}, which needs all five nodes. With node 1 (stage 12) that is six node values. Contradiction.

So n ∈ {6, 7}. n = 7 is (D); (5-N) is n = 6. ∎

Consequence: in (5-N) no two stages of J′ sit at node 0, and a stage of J′ at node 0 excludes every other coincidence.

### 3.2 Lemma 114.2 (chain and orders) [PROOF, given c_5 = 2u]

**Chain.** Let v³ vanish on stages ≤ m (m ≥ 5) and let stage m + 1 be weighted. Av³ ∈ E_4 vanishes on stages ≤ m + 1 and equals Z_0(c) on weighted stages. So c_{m+1} ∈ {0, 2u}, and v³_{m+1} = π(c_{m+1}) = 0.

**Count.** By 114.1 at most two stages of J′ lie on {0, 2u} (one at 0 and one at 2u, or two at 2u), and two use the coincidence. Then every other weighted stage is off {0, 2u}, and the weighted nodes above are distinct and nonzero.

**Orders.**
- Stage 5 weighted (at 2u):
  - stage 6 weighted: c_6 ∈ {0, 2u}; by the chain a weighted stage 7 would be a third stage on {0, 2u}. So Z′ = Q1.
  - stage 6 of zero weight: P1′ or P2′.
- Stage 5 of zero weight:
  - stages 6, 7 weighted: both on {0, 2u}, and stage 8 must have zero weight. Z′ = Q2.
  - stage 6 weighted, 7 not: P3′, c_6 ∈ {0, 2u}.
  - stage 6 of zero weight: P4′. ∎

In P4′, v³_6 ≠ 0 still holds: otherwise the chain puts c_7, c_8, c_9 on {0, 2u}.

### 3.3 Lemmas 114.3 and 114.4 [PROOF]

**114.3 (two-node ending).** Let n_1 ≠ n_2 be off {0, 2u, λ}, and let ψ kill m_λ, t·m_λ and (t − λ)Z_0 on them. Then ψ_i m_λ(n_i) kills 1 and t, so ψ_i m_λ(n_i) = 0. Hence ψ_i = 0 unless n_i = u, which holds for at most one i. For that i the third condition is ψ_i(u − λ)u⁴/4 = 0, so ψ = 0. ∎

**114.4 (𝒩-frame).** Let the coincident pair be i < j with j ≤ 9 (i = 1 allowed), ε = e_j − e_i, and let w ≠ 1 and a_{11,10} ≠ 0.
- ε ∈ 𝒩: E_4-vectors equal p(c) on weighted stages and at stage 1.
- dim 𝒩 = 3: dim N_4 = 12 − (dim D_4 + 5) = 4 and κ_4(12) = 5b_12 ≠ 0.
- Δ_2, ν, ε have tops 11, 10, j, so 𝒩 = span(Δ_2, ν, ε).
- c∘ν ∈ N_4 vanishes at stage 12, so cν = αΔ_2 + βν + γ′ε. Stage 11 gives α = 0, stage 10 gives β = c_10. So (c − c_10)ν = γ′ε.
- Likewise cΔ_2 = wΔ_2 + β_0ν + γ_0ε. Multiplying by (c − c_10) gives (c − w)(c − c_10)Δ_2 ∈ ℝε. ∎

So ν(k) = 0 at every stage k ∉ {i, j} with c_k ≠ c_10.

### 3.4 Theorem 114A: Q1 and Q2 are empty [PROOF]

**Q2** (weighted: 6, 7 on {0, 2u}; 9, 10, 11, 12 on distinct nodes off {0, 2u}).
- v³ vanishes on stages ≤ 7, so Av³ vanishes on stages ≤ 8.
- (M) with j ≤ 2 on stages 9, 10, 11 gives δ_iZ_0(c_i) = 0.
- But δ_11 ≠ 0, since w ≠ 1, and Z_0(w) ≠ 0. Contradiction.

**Q1, preliminaries** (weighted: 5 at 2u, 6 on {0, 2u}, two of {8, 9, 10}, 11, 12; the last four on distinct nodes off {0, 2u}).
- v³ vanishes on stages ≤ 6; Av³ and X(v³) on stages ≤ 7; A²v³ on stages ≤ 8.
- By (W), (A²v³ − J_3(c))|J′ is an element of W_5 with value −J_3(2u) = −4u⁵/15 ≠ 0 at stage 5.
- X(v³)|J′ ∈ W_5 vanishes at stage 5, so X(v³) = 0 on weighted stages.

**Q1 with z = 8** (weighted 9, 10, 11).
- *c_7 ≠ c_8.* V_X = X(v³) − (c_7 − c_8)Av³ and V_a = (c − c_8)∘Av³ lie in E_5 and vanish on stages ≤ 8, by (L). Their weighted values are −(c_7 − c_8)Z_0 and (t − c_8)Z_0. (M) with j ≤ 1 makes the moments 0, 1, 2 of δ_iZ_0(c_i) vanish on three distinct nodes. So δ_11Z_0(w) = 0. Contradiction.
- *c_7 = c_8 = λ.* v⁴ = (c − λ)∘v³ ∈ E_4 and V_a = (c − λ)∘Av³ ∈ E_5 vanish on stages ≤ 8.
  - (M) for v⁴: δ_im_λ(c_i) = 0 on stages 9, 10, 11. So δ sits there on stages S at nodes in {u, λ}, with 11 ∈ S.
  - (M) for V_a, two moments on at most two nodes: (c_i − λ)Z_0(c_i) = 0 on S. So S = {11}, w = λ, δ_9 = δ_10 = 0.
  - By (N), a_{11,10} ≠ 0 and ν(10) ≠ 0. The pair (ν(9), ν(10)) kills the values of v⁴, c∘v⁴, V_a at c_9, c_10, which are off {0, 2u, λ}. This contradicts 114.3.

**Q1 with z ∈ {9, 10}** (weighted 8, and s with {s, z} = {9, 10}, and 11).
- (Av³)_8 = a_87v³_7 = Z_0(c_8) ≠ 0 and X(v³)_8 = a_87v³_7(c_7 − c_8) = 0. So c_7 = c_8 =: y.
- v⁴ = (c − y)∘v³ and V_a = (c − y)∘Av³ vanish on stages ≤ 8. Fact (★): (V_a)_11 = (w − y)Z_0(w) ≠ 0.
- *c_z ∉ {c_s, w}.* (M) for v⁴ on three distinct nodes: δ_iv⁴_i = 0. So w = u and δ_s = 0. The two moments of V_a on {z, 11} give (V_a)_11 = 0, against (★).
- *c_z = c_s.* The class sums of δv⁴ vanish, so w = u. The two moments of V_a on the two classes give δ_11(V_a)_11 = 0, against (★).
- *c_z = w.* V_a on the classes {s}, {z, 11}: δ_s(c_s − y)Z_0(c_s) = 0, so δ_s = 0; and δ_z(V_a)_z + δ_11(V_a)_11 = 0, so δ_z ≠ 0. Hence V_z = θV_11 with θ ≠ 0 for V ∈ E_6 vanishing on stages ≤ 8. By (N), a_{11,10} ≠ 0: for z = 10 because δ_10 ≠ 0 = b_10, for z = 9 because δ_10 = 0 ≠ b_10. So ψ = (ν(s), θν(z)) on (c_s, w) is nonzero and kills the values of v⁴, c∘v⁴, V_a. The nodes are off {0, 2u, y}. This contradicts 114.3. ∎

The proof uses W_4 = 0, dim W_5 ≤ 1, (M), (N), (L) and the node statement of 114.2. It does not use the form of W_5.

### 3.5 Theorem 114B: P3′ with c_6 = 0 is empty [PROOF, given dim N_5 ≥ 2 and dim 𝒩 = 3]

Weighted: 6 at node 0, and 8, 9, 10, 11, 12 on distinct nonzero nodes. One of 8 to 11 may sit at 2u.

**Frame.**
- v³ vanishes on stages ≤ 6; Av³ and X(v³) on stages ≤ 7; A²v³ on stages ≤ 8.
- (Av³)_8 = a_87v³_7 = Z_0(c_8) and X(v³)_8 = (c_7 − c_8)Z_0(c_8).
- (A²v³ − J_3(c))_8 = −J_3(c_8) ≠ 0, because J_3 has no real root except 0. So W_5 ≠ 0, dim D_5 = 5, π_5 = 1, and W_5 = span(cD(c)|J′), as in 113.2(e).
- Stage 8 then gives D(c_8) ≠ 0 and A²v³ = Ω_8(c) on weighted stages, with Ω_8 = J_3 − j_3(c_8)·tD.
- (M) for Av³ with j ≤ 2: δ_iZ_0(c_i) = κ/Π_4′(c_i) on stages 8 to 11.

**Case I: κ ≠ 0.** Then δ_i ≠ 0 and c_i ≠ 2u for i = 8, …, 11.
- (M) for A²v³ with j ≤ 1 on stages 9 to 11: δ_iΩ_8(c_i) = κ′/Π_3′(c_i). So G = κΩ_8 − κ′(t − c_8)Z_0 vanishes at c_9, c_10, c_11, and at 0 and c_8. Its t-coefficient is −κj_3(c_8)D(0) ≠ 0. So G = g_0·tΠ_4 with g_0 ≠ 0.
- *I-a: c_7 ≠ c_8.* X(v³)|J′ = n_X cD(c), and stage 8 gives n_X = (c_7 − c_8)z_0(c_8). V_X = X(v³) − (c_7 − c_8)Av³ vanishes on stages ≤ 8, with weighted values (c_7 − c_8)(z_0(c_8)tD − Z_0).
  - (M) with j ≤ 1: H̃ = κz_0(c_8)tD − κZ_0 − κ″(t − c_8)Z_0 vanishes at c_9, c_10, c_11, 0 and c_8. Its t-coefficient is κz_0(c_8)D(0) ≠ 0. So H̃ = h_0·tΠ_4 with h_0 ≠ 0.
  - Hence G ∈ span(tD, Z_0, tZ_0), so J_3 ∈ span(tD, Z_0, tZ_0).
  - This is false. In a·tD + (b + ct)Z_0 = J_3 the t-coefficient gives a = 0 and the t²-coefficient gives b = 0. Then c(t − 2u)²/4 = (3t² − 15ut + 20u²)/60 needs c = 1/5 and c = 1/4. Contradiction.
- *I-b: c_7 = c_8 = λ.* v⁴ = (c − λ)∘v³ vanishes on stages ≤ 8. (M) with j ≤ 2 gives δ_im_λ(c_i) = 0 on stages 9, 10, 11, so c_9 = c_10 = c_11 = u. Contradiction.

**Case II: κ = 0.** Then w = 2u and δ_8 = δ_9 = δ_10 = 0.
- By (N), a_{11,10} ≠ 0, since b_10 ≠ 0 and c_10 ≠ 1.
- 114.4 applies with the pair {1, 6}. So ν(8) = ν(9) = 0, because c_8, c_9 ≠ c_10.
- Av³ ∈ E_5 vanishes on stages ≤ 7, so 0 = Σ_{i=8}^{10} ν(i)(Av³)_i = ν(10)Z_0(c_10). But c_10 ∉ {0, 2u}. Contradiction. ∎

**Remark [PROOF].** The Case II argument is general: under the hypotheses of 114.4, ν pairs to zero with every V ∈ E_5 vanishing on stages ≤ m, and ν is known off node c_10 and the pair. This is the tool proposed for (5-N′).

### 3.6 What remains of (5-N)

(5-N′): P1′, P2′ and P4′ with one coincidence anywhere, and P3′ with c_6 = 2u and one further coincidence (a pair among stages 8 to 12, or one of them at node 0 or at 2u). The STATE lists the split I propose.

## 4. Computations to run

### Script DN (session 114)

**Purpose.** Exact checks of the algebra used in 114.1 to 114B.
- B1: Z_0′ = π, J_3′ = Z_0, (tZ_0)′ = Z_0 + tπ; J_3(2u) and the only real root of J_3.
- B2: κ_4: 630D reproduces p(0) on P_4; 630D(0) = 25, 630D(1) = 5; D has four roots in (0, 1).
- B3: J_3 ∉ span(tD, Z_0, tZ_0).
- B4: the quintics G and H̃ of 114B vanish at 0 and c_8, with the stated t-coefficients.
- B5: the two-node ending 114.3.
- B6: δ_11 and (N).
- B7: the ladder (L) with m = 6 on random tableaux.
- B8: the three-node moment step of Q1 and Q2.

```python
import sympy as sp, random
from sympy import Rational as R
t, u, lam, c8, a, b, k, k1, k2 = sp.symbols('t u lam c8 a b k k1 k2')
w, b10, b11, b12, c10, a1110 = sp.symbols('w b10 b11 b12 c10 a1110')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
quad = 3*t**2 - 15*u*t + 20*u**2; J3 = t**3*quad/60
out("B1 Z0' = pi, J3' = Z0, (t Z0)' = Z0 + t pi, J3(2u) = 4u^5/15, disc(quad) = -15u^2",
    Z(sp.diff(Z0, t) - pi) and Z(sp.diff(J3, t) - Z0) and Z(sp.diff(t*Z0, t) - Z0 - t*pi)
    and Z(J3.subs(t, 2*u) - R(4, 15)*u**5) and Z(sp.discriminant(quad, t) + 15*u**2))
out("B2 kappa_4: int 630 D t^k = [k=0] (k<=4), 630 D(0) = 25, 630 D(1) = 5, D has 4 roots in (0,1)",
    all(sp.integrate(630*D(t)*t**j, (t, 0, 1)) == (1 if j == 0 else 0) for j in range(5))
    and 630*D(0) == 25 and 630*D(1) == 5
    and sp.Poly(126*D(t), t).count_roots(0, 1) == 4)
def crow(p): return [sp.expand(p).coeff(t, j) for j in range(1, 6)]
M = sp.Matrix([crow(t*D(t)), crow(Z0), crow(t*Z0), crow(J3)])
out("B3 J3 not in span(tD, Z0, tZ0): 4x4 minor on t^1..t^4 equals 5u^5/1512",
    Z(M[:, :4].det() - 5*u**5/1512))
j3 = J3.subs(t, c8)/(c8*D(c8)); z0 = Z0.subs(t, c8)/(c8*D(c8))
Om8 = J3 - j3*t*D(t)
G = k*Om8 - k1*(t - c8)*Z0
H = k*z0*t*D(t) - k*Z0 - k2*(t - c8)*Z0
out("B4 G, H vanish at 0 and c8; t-coefficients -k j3(c8) D(0) and k z0(c8) D(0)",
    Z(G.subs(t, 0)) and Z(G.subs(t, c8)) and Z(H.subs(t, 0)) and Z(H.subs(t, c8))
    and Z(sp.diff(G, t).subs(t, 0) + k*j3*R(5, 126))
    and Z(sp.diff(H, t).subs(t, 0) - k*z0*R(5, 126)))
m = (t - lam)*pi; f3 = (t - lam)*Z0
min12 = m.subs(t, a)*(b*m.subs(t, b)) - m.subs(t, b)*(a*m.subs(t, a))
min13u = m.subs(t, u)*f3.subs(t, b) - m.subs(t, b)*f3.subs(t, u)
out("B5 two-node ending: minor(m, t m) = m(a) m(b) (b-a); at a = u: m(u) = 0, minor(m, f3) = -m(b)(u-lam)u^4/4",
    Z(min12 - m.subs(t, a)*m.subs(t, b)*(b - a)) and Z(m.subs(t, u))
    and Z(min13u + m.subs(t, b)*(u - lam)*u**4/4))
a1211 = b11*(1 - w)/b12
a1210 = (b10*(1 - c10) - b11*a1110)/b12
out("B6 Delta_2(11) = b11 (1-w)^2/2; Delta_2(10) = -b11 (1-w) a_{11,10} + b10 (1-c10)^2/2",
    Z(b12*a1211 - b11*(1 - w**2)/2 - b11*(1 - w)**2/2)
    and Z(b11*w*a1110 + b12*a1210 - b10*(1 - c10**2)/2 + b11*(1 - w)*a1110 - b10*(1 - c10)**2/2))
random.seed(114); okL = True
for trial in range(3):
    n = 10; A = sp.zeros(n, n)
    for i in range(n):
        for j in range(i): A[i, j] = R(random.randint(-9, 9), random.randint(1, 7))
    cv = A*sp.ones(n, 1); mm = 6
    v = sp.Matrix([0]*mm + [R(random.randint(1, 9), random.randint(1, 5)) for _ in range(n - mm)])
    had = lambda p, q: sp.Matrix([p[i]*q[i] for i in range(n)])
    Av = A*v; X = A*(Av + had(cv, v)) - had(cv, Av)
    okL = okL and all(Av[i] == 0 for i in range(mm + 1)) and all(X[i] == 0 for i in range(mm + 1)) \
        and X[mm + 1] == A[mm + 1, mm]*v[mm]*(cv[mm] - cv[mm + 1]) and Av[mm + 1] == A[mm + 1, mm]*v[mm]
out("B7 ladder with m = 6: Av, X(v) vanish on stages <= 7; X_8 = a_87 v_7 (c_7 - c_8); (Av)_8 = a_87 v_7", okL)
u0 = R(3, 11); nodes = [R(1, 3), R(4, 7), R(8, 9)]
V3 = sp.Matrix([[(Z0*t**j).subs(u, u0).subs(t, nn) for nn in nodes] for j in range(3)])
out("B8 Z0, t Z0, t^2 Z0 have rank 3 on three distinct nodes off {0, 2u}", V3.rank() == 3)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N): orders Q1, Q2 and P3 with c_6 = 0): "
      "everything here is exact. B1-B8 PASS confirms the identities used in Lemmas 114.1, 114.3 and "
      "Theorems 114A, 114B. Not tested: the case logic on paper, Lemma 114.4 (linear algebra on the "
      "tops of three rows), the inputs 13A, 49A, 31.1, 49C, 58.1 and the (alpha3) data, and the open "
      "pieces (5-N') and (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **B1 FAIL** refutes (W) and the value at stage 5 used in Q1 and at stage 8 in 114B.
- **B2 FAIL** refutes κ_4 ∈ N_4 and so Lemma 114.1.
- **B3 or B4 FAIL** refutes Case I-a of 114B.
- **B5 FAIL** refutes 114.3, hence Q1.
- **B6 FAIL** refutes (N) and δ_11 ≠ 0, used throughout.
- **B7 FAIL** refutes (L) as used in Q1 and 114B.
- **B8 FAIL** refutes the moment step of Q2 and of Q1 with z = 8.

ALL PASS confirms the algebra only; the case logic of 114.2, 114A and 114B is on paper.

**Expected time.** Under 30 seconds.


---

<!-- session 115, 2026-12-17 02:49, 12 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DN was given to me. Session 114 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 5, piece (5-N):

- **Theorem 115A (proof, no orders, no numbers, any b_1).** A coincident pair {i, j} of stages of {1} ∪ J′ with j ≤ 9 is impossible.
- **Device.** The pair row ρ = a_j − a_i kills E_4, vanishes at stage 12 and has top below j. With Δ_2 (top 11) and ε = e_j − e_i (top j) it fills the 3-dimensional space 𝒩. So every row of 𝒩 with top ≤ 10 vanishes at stage 10, which makes stage 10 either a second coincidence or deletable.
- **Consequence.** 115A does not use the stage orders of 114.2. It re-proves 114A (Q1, Q2) and 114B (P3′ with c_6 = 0), whose pairs all have j ≤ 7. (5-N′) shrinks to the pairs with top j ∈ {10, 11, 12}.
- Not closed: those pairs, and (5-R). No candidate.

**Established this session.**
- **R [CHECKED].** 114.1, 114.2, 114.4 and 114B (Case I-a hardest) re-derived; 114A's Q2 re-derived, Q1 read. No error. Lemma 114.4 is correct, but by 115A its hypotheses never hold.
- **Lemma 115.1 (pair rows) [PROOF, given (W′) below].** For a coincident pair i < j ≤ 11: ε = e_j − e_i ∈ N_5; ρ = εA = a_j − a_i ∈ N_4, ρ(12) = 0, ρ ≠ 0 (Butcher's bound), top(ρ) < j.
- **(W′) [PROOF, given one cited fact].** Every V ∈ E_5 equals p(c) + n·cD(c) on {1} ∪ J′. Here dim D_5 ≤ 5 comes from Theorem S with its module remark, and dim N_5 ≥ 2 is proved directly, so 49A is no longer needed. Still cited: the fourth defect c²η ∉ D_4 (31.1, 49C).
- **Theorem 115A [PROOF].** As above.
- **Proposition 115.2 (frame for j = 10) [PROOF].** For a pair {i, 10}:
  - 𝒩 = span(Δ_2, ε, ρ), and rows of 𝒩 with top ≤ 9 are multiples of ρ;
  - either (S1) ν = βε and Δ_2 = Δ^w + δ_10·ε, with Δ^w a zero-sum row on node w (so a zero-weight stage at node w carries Δ_2);
  - or (S2) ρ ∈ N_5, ρA = 0 and ρ sits on one node value;
  - a_{10,9} = 0 forces c_9 = c_10.
- **Remark 115.3.** A pair {i, 10} with a_{11,10} = 0 is a pair {i, 11} after swapping stages 10 and 11.

**Sub-leaf |Z′| = 5.**

| Piece | Status |
|---|---|
| (5-0) with (D) | empty: proof (113A) |
| (5-N), pair with top j ≤ 9 (contains Q1, Q2, P3′ with c_6 = 0) | **empty: proof (115A; second proofs 114A, 114B)** |
| (5-N″): orders P1′ to P4′, pair with top j ∈ {10, 11, 12} | open: framed (115.1, 115.2) |
| (5-R): b_1 = 1/25, W_4 = span(D(c)) | open: rigid description (113.5) |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1 | open: framed | 49C, 96.3 |
| \|Z′\| = 5, (5-0) with (D) | empty: proof | 113.1–113A |
| **\|Z′\| = 5, (5-N), pair top ≤ 9** | **empty: proof** | 13A, Theorem S, 58.1, (α3), Butcher; **115.1, 115A** |
| \|Z′\| = 5: (5-N″), (5-R) | open: framed | 113.5, 114.1, 114.2, 115.2 |
| \|Z′\| = 6 | empty: proof; numbers at the two node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- 13A (dim D_4 = 3, so dim N_4 = 4 and dim 𝒩 = 3) and 58.1 (Δ_2 ∈ N_6); both are in the files the second model read.
- The (α3) data and 31.1/49C, used only for "1_T, η, cη, c²η are independent".
- 113.1 (W_4 = 0 in (5-0); b_11 ≠ 0 is re-proved in 3.1).
- Butcher's bound (11 stages cannot reach order 9).

**Agenda.**
- R: settled through session 114. 115.1, 115A and 115.2 are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 settled (numbers pending); |Z′| = 5 open in (5-N″) and (5-R); |Z′| = 4 with dim W_4 = 1 and M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim in session 120.

**Plan** (about 16 sessions left).
- 116: (5-N″), pairs with top 10 and top 11.
- 117: pairs with top 12; (5-R).
- 118–119: |Z′| = 4 with dim W_4 = 1.
- 120: interim G; start M = 1 with m = 1.
- 121–122: M = 1 with m = 1.
- 123–125: L-L2, L-K, L-M1m3.
- 126–127: F and H.
- 128–130: G.

**Where session 116 should start.**
1. Referee 115.1 and 115A. Check hardest: (W′), and "ρ ≠ 0" by merging two equal rows.
2. Pair {i, 10} with frame 115.2.
   - (S1): a zero-weight twin s of stage 11 carries Δ_2, and Δ^w kills E_5. For V ∈ E_5 vanishing on stages ≤ m, either s ≤ m and V_11 = 0, or V_s = θV_11. In P2′, P3′ and P4′ every zero-weight stage is ≤ 7, so V_11 = 0 for the vectors of sessions 111 to 113 (Av³, c∘Av³, A²v³, X(v³) and their pinned forms). That gives Z_0(w) = 0, so w = 2u, and then j_3(2u) = j_3(c_8)-type equations.
   - (S2): ρ is a dead single-node row in N_5 on stages ≤ 9; test it on the E_4-vectors vanishing on low stages.
3. Pair {i, 11}: 𝒩_10 = {r ∈ 𝒩 : r(11) = 0} has dimension 2 and contains ρ = a_11 − a_i, Δ′ = Δ_2 − δ_11ε ∈ N_5, cΔ′, c²Δ′, Δ′A and ν = Δ′A + δ_11ρ. So Δ′ sits on at most two node values. Δ′ = 0 is the 13-stage pattern of the "third set".
4. Pair {i, 12}: ε ∉ 𝒩, but ρ = a_12 − a_i ∈ 𝒩 with ρ(11) = b_11(1 − w)/b_12 for i ≤ 10; for i = 11, a_{12,11} = 0 and δ_10 = b_10(1 − c_10)²/2.
5. Try the pair-row device in (5-R) (pair {k, 12} at node 1; E_4-values are node functions there) and in |Z′| = 4 with dim W_4 = 1.

```json
{"session": 115, "item": "R+E",
 "verdict": "Session 114 refereed, stands (114.1, 114.2, 114.4, 114B re-derived; 114.4's hypotheses turn out never to hold). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 5, piece (5-N) (W_4 = 0, exactly one coincident pair {i,j}, i<j, among stage 1 and the six weighted stages J'), hand proofs, no numbers, no stage orders, any b_1. (W'): every E_5-vector is p(c) + n cD(c) on {1}+J' (dim D_5 <= 5 from Theorem S with module remark, dim N_5 >= 2 proved directly, so 49A is not needed; cited: c^2 eta not in D_4). Lemma 115.1 (pair rows): eps = e_j - e_i lies in N_5; rho = eps A = a_j - a_i lies in N_4, vanishes at stage 12, has top < j and is nonzero (two equal rows merge into an 11-stage method, against Butcher's bound). Theorem 115A: a pair with j <= 9 is impossible: Delta_2, eps, rho have tops 11, j, <j and span the 3-dim space N_4^0, so every row of N_4^0 with top <= 10 vanishes at stage 10; nu = Delta_2 A gives a_{11,10} = 0, (c-w)Delta_2 gives (c_10-w)Delta_2(10) = 0 with Delta_2(10) = b_10(1-c_10)^2/2; then stage 10 is a second coincidence (b_10 != 0) or an unused zero-weight stage (b_10 = 0, deletable, Butcher). This re-proves 114A (Q1, Q2) and 114B (P3' with c_6 = 0) without the orders. Proposition 115.2 (frame, pair {i,10}): N_4^0 = span(Delta_2, eps, rho); either (S1) nu = beta eps and Delta_2 = (zero-sum row on node w) + Delta_2(10) eps, so a zero-weight stage at node w carries Delta_2, or (S2) rho is a dead single-node row in N_5; a_{10,9} = 0 forces c_9 = c_10. Open in |Z'| = 5: (5-N'') = orders P1'-P4' with the pair's top j in {10,11,12}; (5-R). Also open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3; (Z12-R2) main kappa = 0 awaits DE A4. Script DO checks the D(1) identities, the merge, deletion and swap steps exactly. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 114; 115.1, 115A, 115.2 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 empty (numbers at the two node sets via DF, DH-DL pending); |Z'| = 5 empty by proof for distinct nonzero weighted nodes and for every coincident pair with top <= 9, open for pairs with top 10, 11, 12 and in (5-R); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim in session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (5-N'') pairs with top 10 and 11 (frame 115.2), then top 12 and (5-R), then |Z'| = 4 with dim W_4 = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**114.1 [CHECKED].**
- dim R = 4 − rank(N_4|Z′) = 2, and R is the set of rows on the seven stages {1} ∪ J′ that kill P_4(c). So 7 − min(5, n) = 2 and n ≥ 5.
- κ_4 ∈ R because 630D is the reproducing kernel of P_4 at 0.
- For n = 5 all class sums of κ_4 vanish. The classes with nonzero weight sum then lie in {0} ∪ {roots of D}. A degree-8 rule needs five of them, and node 1 is a sixth value. Contradiction.

**114.2 [CHECKED].** The chain is Z_0(c_{m+1}) = 0. Three stages of J′ on {0, 2u} would give n ≤ 5. The list of orders is complete.

**114.4 [CHECKED].** The top argument is right. But ε ∈ N_5 (see 3.1), so εA = a_j − a_i is a fourth row of 𝒩, with top below j. Under 114.4's hypotheses the tops 11, 10, j and top(εA) are four distinct tops in a 3-dimensional space. So the hypotheses are never satisfied. This is not an error: Case II of 114B derives a contradiction from true statements. It is the starting point of Theorem 115A.

**114B, Case I-a [CHECKED].**
- G and H̃ vanish at 0, c_8, c_9, c_10, c_11, five distinct nodes, and have degree ≤ 5.
- Their t-coefficients are −κj_3(c_8)D(0) and κz_0(c_8)D(0), both nonzero.
- So J_3 ∈ span(tD, Z_0, tZ_0). In a·tD + (b + ct)Z_0 = J_3: a = 0, b = 0, and then the coefficients of t², t, 1 need c = 1/5, 1/4, 1/3.
- Session 114 printed the first two values; any two suffice.

**114A [CHECKED for Q2; Q1 read].** Both orders have their pair at j ≤ 7, so 115A gives a second proof.

## 3. Work

**Setting.** (5-0): 12 stages, order 9, D(1), c_12 = 1, M = 0, |Z′| = 5, W_4 = 0.
- J′ is the set of the six weighted stages in {2, …, 12}; 12 ∈ J′.
- w = c_11, δ_k = Δ_2(k), ν = Δ_2A.
- 𝒩 = {r ∈ N_4 : r(12) = 0}, of dimension 3 (13A, and κ_4(12) = 5b_12 ≠ 0).
- By 114.1, in (5-N) exactly one pair i < j of {1} ∪ J′ shares a node. Write ε = e_j − e_i.

### 3.1 Tools

**(U) Column formula [PROOF].** Under D(1), for every k:

  δ_k = b_k(1 − c_k)²/2 − Σ_{l>k} b_l(1 − c_l)a_{lk}.

Proof: Δ_2(k) = Σ_l b_la_{lk} − Σ_l b_l(1 − c_l)a_{lk} − b_k(1 − c_k²)/2, and Σ_l b_la_{lk} = b_k(1 − c_k).

Consequences:
- δ_12 = 0 and δ_11 = b_11(1 − w)²/2.
- ν(11) = ν(12) = 0 and ν(10) = δ_11a_{11,10}.
- **Deletion.** If b_k = 0 and a_{lk} = 0 for k < l ≤ 11, then D(1) gives a_{12,k} = 0. Stage k is then unused and can be removed, leaving 11 stages of order 9, against Butcher's bound.
- In particular b_11 ≠ 0.

**(W′) [PROOF, given that 1_T, η, cη, c²η are independent].** Assume w ≠ 1 and (b_10 = 0 or c_10 ∉ {w, 1}).

*Step 1: Δ_2 and one of ν, (c − w)∘Δ_2 are independent on stages 2 to 12.*
- Both ν and (c − w)∘Δ_2 vanish at stage 11, where δ_11 ≠ 0.
- If both were multiples of Δ_2 they would be zero. Then a_{11,10} = 0, so δ_10 = b_10(1 − c_10)²/2 by (U), and (c_10 − w)δ_10 = 0.
- If b_10 ≠ 0 this gives c_10 ∈ {1, w}, which is excluded. If b_10 = 0, stage 10 is deletable.

*Step 2.*
- All three rows lie in N_5, so dim N_5 ≥ 2 and dim E_5 ≤ 10.
- All three lie in L_5 with the module remark. So Theorem S gives dim D_5 ≤ 5.
- D_5 contains the four independent defects 1_T, η, cη, c²η, which vanish on J′. So dim W_5 ≤ 1.
- If W_5 ≠ 0, then dim D_5 = 5 and π_5 = dim D_5 + 6 − dim E_5 ≥ 1.
- A polynomial defect of degree ≤ 5 is a multiple of tD. So cD(c) ∈ D_5. Its value at stage 12 is D(1) ≠ 0, so W_5 = span(cD(c)|J′).

Hence every V ∈ E_5 with interpretation p equals p(c) + n·cD(c) on J′, and p(0) at stage 1. ∎

In (5-N) the hypotheses hold whenever the pair is not {11, 12} or {10, 11}, and not {10, 12} with b_10 ≠ 0.

**Lemma 115.1 (pair rows) [PROOF, given (W′)].** Let i < j ≤ 11 be the coincident pair.
- (a) ε ∈ N_5.
- (b) ρ := εA = a_j − a_i lies in N_4, vanishes at stage 12, and vanishes at every stage ≥ j.
- (c) ρ ≠ 0.

*Proof.*
- (a) By (W′) an E_5-vector takes equal values at two stages of {1} ∪ J′ with the same node. For i = 1 the node is 0 and the term n·cD(c) vanishes.
- (b) For U ∈ E_4: ρ·U = (AU)_j − (AU)_i = 0 by (a), since AU ∈ E_5. Column 12 of A is zero, and the tableau is explicit.
- (c) If a_j = a_i, stages i and j compute the same stage value for every differential equation. Remove stage j, add column j to column i and b_j to b_i. The result is an explicit 11-stage method with the same output, so of order 9. This contradicts Butcher's bound. For i = 1 it is the case of a zero row j. ∎

### 3.2 Theorem 115A: no coincident pair with j ≤ 9 [PROOF]

**Statement.** In (5-N) the coincident pair {i, j} has j ≥ 10.

**Proof.** Suppose j ≤ 9.
- By 114.1 there is no other coincidence. So w ≠ 1, and if b_10 ≠ 0 then c_10 ∉ {w, 1}. Hence (W′) and 115.1 apply.

1. Δ_2 ∈ 𝒩 with top 11 (58.1; δ_11 ≠ 0). ε ∈ 𝒩 with top j. ρ ∈ 𝒩 is nonzero with top t_0 < j. The three tops are distinct, so 𝒩 = span(Δ_2, ε, ρ).
2. Let r ∈ 𝒩 with r(11) = 0. In r = αΔ_2 + βε + γρ, stage 11 gives α = 0. So r lives on stages ≤ j ≤ 9, and **r(10) = 0**.
3. Take r = ν (in N_5 ⊂ N_4, zero at stages 11 and 12). Then 0 = ν(10) = δ_11a_{11,10}, so a_{11,10} = 0.
4. Take r = (c − w)∘Δ_2 (in N_5, because Δ_2 ∈ N_6). Then (c_10 − w)δ_10 = 0. By (U) and step 3, δ_10 = b_10(1 − c_10)²/2.
5. If b_10 ≠ 0: c_10 ∈ {w, 1}, a second coincidence. If b_10 = 0: a_{11,10} = 0, so stage 10 is deletable by (U). Both are impossible. ∎

**Remarks.**
- The proof uses no stage order, no v³, and no value of b_1. Its inputs are 13A, 58.1, Theorem S, W_4 = 0, the independence of the four defects, and Butcher's bound.
- **Corollary 115B [PROOF].** In (5-N) the weighted stages ≤ 9 sit on distinct nonzero nodes, none equal to w, c_10 (if b_10 ≠ 0) or 1. In particular:
  - Q1 and Q2 are empty (pairs inside stages ≤ 7);
  - P3′ has c_6 = 2u (the pair {1, 6} is excluded);
  - in every order the pair is {i, 10}, {i, 11} or {i, 12}.
- **Consistency with 13 stages (calibration only).** The "third set" and the "c6 = c12 set" have their equal-node pair with top s − 1 = 12, the analogue of j = 11. The theorem's 13-stage analogue forbids only tops ≤ s − 3.

### 3.3 Proposition 115.2: the frame for a pair {i, 10} [PROOF]

Let the pair be {i, 10} with i ≤ 9. Then b_10 ≠ 0, c_10 = c_i, and w, c_10, 1 are distinct. (W′) and 115.1 apply. Write ε = e_10 − e_i and ρ = a_10 − a_i, with top t_0 ≤ 9.

**(a)** 𝒩 = span(Δ_2, ε, ρ), with tops 11, 10, t_0. Every row of 𝒩 with top ≤ 9 is a multiple of ρ.

**(b)** ν = βε + γρ with β = δ_11a_{11,10}, and (c − w)∘Δ_2 = β′ε + γ′ρ with β′ = (c_10 − w)δ_10.

**(c) (S2)** If γ ≠ 0 or γ′ ≠ 0, then:
- ρ ∈ N_5, because ν, (c − w)∘Δ_2 and ε lie in N_5.
- ρA ∈ 𝒩 has top < t_0, so ρA = 0 by (a).
- (c − c_10)∘ν = γ(c − c_10)∘ρ and (c − c_10)(c − w)∘Δ_2 = γ′(c − c_10)∘ρ lie in 𝒩 (c∘ν ∈ N_4, c²∘Δ_2 ∈ N_4) with top ≤ 9. So they are multiples of ρ, and (c − λ)∘ρ = 0 for one λ.
- So ρ is a dead row in N_5 on one node value, on stages ≤ 9, with zero sum.

**(d) (S1)** If γ = γ′ = 0, then ν = βε and Δ_2 = Δ^w + δ_10ε with Δ^w supported on stages at node w.
- Δ_2·1 = 0 gives ΣΔ^w = 0. Since δ_11 ≠ 0, some other stage s at node w has δ_s ≠ 0.
- That stage s has zero weight, because the weighted nodes other than the pair are distinct.
- Δ^w kills E_5 (E_6 if δ_10 = 0).

**(e)** If a_{10,9} = 0, then c_9 = c_10.
- Proof: then t_0 ≤ 8, so rows of 𝒩 with top ≤ 9 vanish at stage 9.
- For (c − c_10)∘ν and (c − c_10)(c − w)∘Δ_2 with c_9 ≠ c_10 this gives ν(9) = δ_11a_{11,9} = 0 and (c_9 − w)δ_9 = 0.
- By (U), δ_9 = b_9(1 − c_9)²/2. As in step 5 of 115A, stage 9 is then a second coincidence or deletable. ∎

**Remark 115.3 [PROOF].** If a_{11,10} = 0, swapping stages 10 and 11 gives an explicit tableau with the same properties. A pair {i, 10} with a_{11,10} = 0 and a pair {i, 11} with a_{11,10} = 0 are therefore the same case.

### 3.4 What remains of (5-N)

(5-N″): the orders P1′ = {2,3,4,6,g}, P2′ = {2,3,4,6,7}, P3′ = {2,3,4,5,7} with c_6 = 2u, and P4′ = {2,3,4,5,6}, each with the pair's top j ∈ {10, 11, 12}.

**[SKETCH]** For j = 10 in P2′, P3′, P4′, branch (S1) puts the carrying zero-weight twin of stage 11 at a stage ≤ 7. Every E_5-vector V vanishing on stages ≤ 7 then has V_11 = 0. This is far more than the moment tests of session 113 gave. The STATE lists the starting points.

## 4. Computations to run

### Script DO (session 115)

**Purpose.** Exact checks of the steps used in (U), 115.1(c), 115A and 115.3.
- C1: on random rational tableaux with D(1) and c_s = 1: the column formula (U) at every stage, Δ_2(s) = 0, Δ_2(s−1), Δ_3(s−1), ν(s) = ν(s−1) = 0, ν(s−2) = Δ_2(s−1)a_{s−1,s−2}.
- C2: merging two equal rows leaves every b·φ up to degree 5 unchanged (37 expressions).
- C3: deleting an unused zero-weight stage leaves them unchanged.
- C4: swapping two adjacent stages with a zero coupling leaves them unchanged and keeps the tableau explicit.
- C5: the three values of c in 114B, Case I-a.

```python
import random
from fractions import Fraction as F
import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def rnz():
    v = 0
    while v == 0: v = F(random.randint(-9, 9), random.randint(1, 7))
    return v
def gen(d, memo={}):
    if d in memo: return memo[d]
    res = set()
    def rec(rem, last, cur):
        if rem == 0:
            res.add(tuple(cur)); return
        for sz in range(1, rem + 1):
            for ch in gen(sz - 1):
                key = (sz, ch)
                if last is None or key <= last:
                    rec(rem - sz, key, cur + [ch])
    rec(d, None, [])
    memo[d] = sorted(res)
    return memo[d]
def val(e, A, n):
    v = [F(1)]*n
    for ch in e:
        u_ = val(ch, A, n)
        v = [v[i]*sum(A[i][j]*u_[j] for j in range(n)) for i in range(n)]
    return v
def weights(A, b, dmax=5):
    n = len(b)
    return [sum(b[i]*x for i, x in enumerate(val(e, A, n))) for d in range(dmax + 1) for e in gen(d)]
def rand_tab(n):
    A = [[rnz() if j < i else F(0) for j in range(n)] for i in range(n)]
    return A, [rnz() for _ in range(n)]
def d1_tab(s):
    while True:
        A, b = rand_tab(s)
        A[s-1] = [F(0)]*s
        c = [sum(A[i]) for i in range(s)]
        bs = sum(b[:s-1]) - 2*sum(b[j]*c[j] for j in range(s-1))
        if bs == 0: continue
        b[s-1] = bs
        for j in range(s-1):
            A[s-1][j] = (b[j]*(1 - c[j]) - sum(b[k]*A[k][j] for k in range(j+1, s-1)))/bs
        c[s-1] = sum(A[s-1])
        return A, b, c
out("C0 expression counts 1, 1, 2, 4, 9, 20 for degrees 0..5",
    [len(gen(d)) for d in range(6)] == [1, 1, 2, 4, 9, 20])
random.seed(115); ok1 = True
for trial in range(4):
    s = 8; A, b, c = d1_tab(s)
    Dl = lambda r, k: sum(b[i]*c[i]**(r-1)*A[i][k] for i in range(s)) - b[k]*(1 - c[k]**r)/r
    w = c[s-2]; d2 = [Dl(2, k) for k in range(s)]
    nu = [sum(d2[i]*A[i][k] for i in range(s)) for k in range(s)]
    ok1 = ok1 and c[s-1] == 1 and all(Dl(1, k) == 0 for k in range(s))
    ok1 = ok1 and all(d2[k] == b[k]*(1 - c[k])**2/2 - sum(b[l]*(1 - c[l])*A[l][k] for l in range(k+1, s))
                      for k in range(s))
    ok1 = ok1 and d2[s-1] == 0 and d2[s-2] == b[s-2]*(1 - w)**2/2
    ok1 = ok1 and Dl(3, s-2) == b[s-2]*(1 - w)**2*(2 + w)/3
    ok1 = ok1 and nu[s-1] == 0 and nu[s-2] == 0 and nu[s-3] == d2[s-2]*A[s-2][s-3]
out("C1 (U): D(1) holds, c_s = 1, column formula for Delta_2 at every stage, Delta_2(s) = 0, "
    "Delta_2(s-1) = b(1-w)^2/2, Delta_3(s-1) = b(1-w)^2(2+w)/3, nu(s) = nu(s-1) = 0, "
    "nu(s-2) = Delta_2(s-1) a_{s-1,s-2}", ok1)
ok2 = True
for (i, j) in [(0, 3), (2, 5), (1, 6), (3, 4)]:
    n = 8; A, b = rand_tab(n)
    A[j] = [A[i][k] if k < i else F(0) for k in range(n)]
    keep = [k for k in range(n) if k != j]
    A2 = [[A[k][l] + (A[k][j] if l == i else 0) for l in keep] for k in keep]
    b2 = [b[k] + (b[j] if k == i else 0) for k in keep]
    ok2 = ok2 and weights(A, b) == weights(A2, b2)
out("C2 merge: two equal rows i < j (i = 1 allowed: a zero row) give an (n-1)-stage tableau with the "
    "same b.phi for all 37 expressions of degree <= 5", ok2)
ok3 = True
for t in [2, 4, 6]:
    n = 8; A, b = rand_tab(n)
    b[t] = F(0)
    for k in range(n): A[k][t] = F(0)
    keep = [k for k in range(n) if k != t]
    ok3 = ok3 and weights(A, b) == weights([[A[k][l] for l in keep] for k in keep], [b[k] for k in keep])
out("C3 deletion: an unused zero-weight stage can be removed without changing any b.phi", ok3)
ok4 = True
for trial in range(3):
    n = 8; A, b = rand_tab(n); p, q = n - 3, n - 2
    A[q][p] = F(0)
    perm = list(range(n)); perm[p], perm[q] = q, p
    A2 = [[A[perm[k]][perm[l]] for l in range(n)] for k in range(n)]
    b2 = [b[perm[k]] for k in range(n)]
    expl = all(A2[k][l] == 0 for k in range(n) for l in range(k, n))
    ok4 = ok4 and expl and weights(A, b) == weights(A2, b2)
out("C4 swap: stages 10, 11 (here n-2, n-1) with a_{11,10} = 0 can be exchanged: explicit, same b.phi", ok4)
t, u = sp.symbols('t u')
lhs = sp.expand((3*t**2 - 15*u*t + 20*u**2)/60); q = sp.expand((t - 2*u)**2/4)
vals = [sp.simplify(lhs.coeff(t, k)/q.coeff(t, k)) for k in (2, 1, 0)]
out("C5 114B Case I-a: c (t-2u)^2/4 = (3t^2-15ut+20u^2)/60 needs c = 1/5, 1/4, 1/3 at t^2, t, 1",
    vals == [sp.Rational(1, 5), sp.Rational(1, 4), sp.Rational(1, 3)])
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N), coincident pair with top j <= 9): "
      "everything here is exact rational arithmetic. C0-C5 PASS confirms the identities (U) and the "
      "merge, deletion and swap steps used in Lemma 115.1, Theorem 115A and Remark 115.3. Not tested: "
      "the argument on tops in the 3-dimensional space N_4^0, the statement (W') (E_5-vectors are node "
      "functions on the weighted stages), the inputs 13A, 58.1, Theorem S, 31.1, 49C, and the open "
      "pieces (5-N'') (pair top 10, 11, 12) and (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **C1 FAIL** refutes (U), hence steps 3 to 5 of 115A and 115.2(e).
- **C2 FAIL** refutes "ρ ≠ 0" in 115.1(c).
- **C3 FAIL** refutes the deletion step, used for b_10 = 0 and for b_11 ≠ 0.
- **C4 FAIL** refutes Remark 115.3.
- **C5 FAIL** refutes the check of 114B, Case I-a.
- **C0 FAIL** means the expression generator is wrong and C2 to C4 prove nothing.

ALL PASS confirms the algebra and the three tableau operations only. The top count of 115A and the statement (W′) are on paper.

**Expected time.** Under 20 seconds.


---

<!-- session 116, 2026-12-17 03:03, 14 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DO was given to me. Session 115 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 5, piece (5-N):

- **A coincident pair with top 12 is impossible** (Theorem 116A). The proof is by hand; its last sub-case needs one exact fact about the Radau quartic, shown here by hand values and certified by Script DP.
- **The pair {10, 11} with a_{11,10} = 0 is impossible** (Theorem 116B, proof).
- **Device 1 (Lemma 116.1).** dim N_5 ≤ 2 in (5-0), from the four defects 1_T, η, cη, c²η. So three independent rows in N_5 are a contradiction, and wherever (W′) holds N_5 = span(Δ_2, one more row).
- **Device 2 (Lemma 116.2, merge).** Two same-node stages that agree on E_4 and are seen by the rest of the tableau only through b_jY_j + b_kY_k merge into one stage. That gives 11 stages of order 9, against Butcher's bound.
- Still open in (5-N): pairs {i, 10} and {i, 11} with i ≤ 9, and {10, 11} with a_{11,10} ≠ 0. Their frames are sharper now (Proposition 116.3). No candidate.

**Established this session.**
- **R [CHECKED].** (U), (W′), 115.1, 115A and 115.2 re-derived. No error. Branch (S2) of 115.2 never occurs (116.3(a)).
- **Lemma 116.1 [PROOF, given "1_T, η, cη, c²η independent"].** In (5-0): dim E_5 ≥ 10, so dim N_5 ≤ 2.
- **Lemma 116.2 (merge) [PROOF].** Statement in 3.2.
- **Theorem 116A [PROOF; one exact fact NEEDS COMPUTATION].** No pair {i, 12}.
  - i ≤ 9, and i = 10 with a_{11,10} ≠ 0: three independent rows in N_5.
  - i = 10 with a_{11,10} = 0, and i = 11: two unused stages at node 1. If their weights do not cancel, they merge. If they cancel, then b_1 = 1/25, the four interior weighted nodes are the roots of D, and the two highest satisfy 1 − c_{k_2} = (3/2)(1 − c_{k_1}). That needs two roots of q(y) = D(1 − y) in ratio 3 : 2, which do not exist: q(3y/2) = −0.0021, +0.0037, +0.0022 at the three smaller roots, and the fourth gives 3y/2 > 1.
- **Theorem 116B [PROOF].** No pair {10, 11} with a_{11,10} = 0 (merge; the class weight b_10 + b_11 cannot vanish).
- **Proposition 116.3 (frames) [PROOF].**
  - (a) Pair {i, 10}, i ≤ 9: N_5 = span(Δ_2, ε); ν = βε; (c − w)Δ_2 = β′ε; Δ_3 − (2(2 + w)/3)Δ_2 ∈ span(ε); (β, β′) ≠ (0, 0). (S2) is void.
  - (b) Pair {i, 11}, i ≤ 9: Δ_2 = δ_11ε + Δ′. Either Δ′ = 0, and then N_5 = span(ε, ρ) with ρ = a_11 − a_i of top 10 and b_10 ≠ 0. Or Δ′ is a zero-sum row on the node c_10 with Δ′(10) = δ_10 ≠ 0, and ν ∈ span(Δ′).
  - (c) Pair {10, 11} with a_{11,10} ≠ 0: every row of N_5 sits on node w.

**Sub-leaf |Z′| = 5.**

| Piece | Status |
|---|---|
| (5-0) with distinct nonzero weighted nodes | empty: proof (113A) |
| (5-N), pair top ≤ 9 | empty: proof (115A) |
| **(5-N), pair top 12** | **empty: proof; one exact resultant (DP pending; hand values given)** |
| **(5-N), pair {10, 11}, a_{11,10} = 0** | **empty: proof (116B)** |
| (5-N): pairs {i, 10}, {i, 11} with i ≤ 9; {10, 11} with a_{11,10} ≠ 0 | open: framed (116.3) |
| (5-R): b_1 = 1/25, W_4 = span(D(c)) | open: rigid description (113.5) |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1 | open: framed | 49C, 96.3 |
| \|Z′\| = 5 | as in the table above | 113.1–116B |
| \|Z′\| = 6 | empty: proof; numbers at the two node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- 13A, 58.1 and Theorem S with its module remark (all read by the second model).
- The independence of 1_T, η, cη, c²η (31.1, 49C).
- 113.1 (W_4 = 0 in (5-0)) and 114.1 (exactly one coincidence).
- Butcher's bound.
- The identity dim E_j = dim D_j + (j + 1) − π_j of session 8, re-derived in 3.1.
- BL's twelve-digit roots of D, for the hand values.

**Agenda.**
- R: settled through session 115. 116.1 to 116.3 are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 settled (numbers pending); |Z′| = 5 open as tabled; |Z′| = 4 with dim W_4 = 1 and M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim in session 120.

**Plan** (about 16 sessions left).
- 117: tops 10 and 11 (row side).
- 118: (5-R).
- 119–120: |Z′| = 4 with dim W_4 = 1; interim G in 120.
- 121–122: M = 1 with m = 1.
- 123–125: L-L2, L-K, L-M1m3.
- 126–127: F and H.
- 128 onward: G.

**Where session 117 should start.**
1. Referee 116.1, 116.2 and 116A. Check hardest: the merge when the pair is used by stage 12, and Case 3(b).
2. Pair {i, 10}. Δ^w = Δ_2 − δ_10ε is a zero-sum row of N_5 on node w with a zero-weight carrier. Its restriction to Z′ kills D_4.
   - [SKETCH, T = {2} only] With Z′ = {2, 3, 4, f, h} and η_3η_4η_f ≠ 0 on the distinct nodes u, 2u, c_f, a single-node row killing η must be nonzero at the fifth stage h. So c_h = w, and η_h = 0 or w ∈ {u, 2u, c_f}.
   - In P3′ and P4′, h = 5 sits at node 2u, so w = 2u. In P3′ that is a second coincidence with the weighted stage 6, so P3′ would be empty. In P4′, every V ∈ E_5 vanishing on stages ≤ 6 has V_11 = 0, which gives j_3(c_7) = j_3(2u).
   - Treat general T before relying on this.
3. Pair {i, 11} with Δ′ = 0: N_5 = span(ε, ρ), so cρ and ρA lie in 𝒩 and vanish at stage 11. Use the 2-dimensional 𝒩_10 of session 115's item 3.
4. Try the merge on (5-R). Its pair {k, 12} has b_k = −b_12, so the plain merge fails; Case 3(b)'s column argument may transfer.

```json
{"session": 116, "item": "R+E",
 "verdict": "Session 115 refereed, stands ((U), (W'), 115.1, 115A, 115.2 re-derived; branch (S2) of 115.2 turns out void). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 5, piece (5-N) (W_4 = 0, exactly one coincident pair among stage 1 and the six weighted stages), hand proofs, any b_1, no stage orders. Lemma 116.1: in (5-0) dim E_5 >= 10 (four defects 1_T, eta, c eta, c^2 eta; a polynomial defect tD adds a fifth), so dim N_5 <= 2; with (W') N_5 = span(Delta_2, one more row), and three independent rows in N_5 are a contradiction. Lemma 116.2 (merge, any explicit method of order p): two stages j<k with a_kj = 0, b_j+b_k != 0, a_k - a_j killing E_d (2d+3 >= p-1), which every other stage l uses only with a_lj : a_lk = b_j : b_k, merge into one stage (row (b_j a_j + b_k a_k)/(b_j+b_k), weight b_j+b_k) with the same order; at 12 stages, order 9, d = 3, this contradicts Butcher's bound. Theorem 116A: no pair {i,12}. i <= 9: Delta_2, one of nu, (c-w)Delta_2, and eps = e_12 - e_i are three independent rows of N_5. i = 10 with a_{11,10} != 0: Delta_2, nu, eps. i = 10 with a_{11,10} = 0 (then a_{12,10} = 0) and i = 11 (w = 1, a_{12,11} = 0): two unused stages at node 1 agreeing on E_4 (W_4 = 0), merge if their weights do not cancel; if they cancel then b_1 = 1/25, the interior weighted nodes are the four roots of D, Delta_2 sits on the node of the highest one k_1 and Delta_3 is a multiple of Delta_2 (else three rows), and columns k_1, k_2 give 1 - c_{k_2} = (3/2)(1 - c_{k_1}), i.e. two roots of q(y) = D(1-y) = y^4 - 16y^3/9 + y^2 - 4y/21 + 1/126 in ratio 3:2: none (hand values q(3y/2) = -0.0021, +0.0037, +0.0022 at the three smaller roots, 3y/2 > 1 at the fourth; exact resultant in Script DP). Theorem 116B: pair {10,11} with a_{11,10} = 0 is impossible (D(1) gives a_{12,10} : a_{12,11} = b_10 : b_11, merge; b_10 + b_11 = 0 would leave a five-node degree-8 rule containing node 1 and, if b_1 != 0, node 0). Proposition 116.3 (frames): pair {i,10}, i <= 9: N_5 = span(Delta_2, eps), nu = beta eps, (c-w)Delta_2 = beta' eps, (beta,beta') != (0,0), Delta_2 = (zero-sum row on node w with a zero-weight carrier) + Delta_2(10) eps, (S2) void; pair {i,11}, i <= 9: Delta_2 = Delta_2(11) eps + Delta', with Delta' = 0 (then N_5 = span(eps, a_11 - a_i), b_10 != 0, a_{11,10} != 0) or Delta' a zero-sum row on node c_10 with Delta'(10) = Delta_2(10) != 0 and nu in span(Delta'); pair {10,11} with a_{11,10} != 0: N_5 sits on node w. Open in |Z'| = 5: pairs {i,10}, {i,11} with i <= 9, {10,11} with a_{11,10} != 0; (5-R). Also open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3; (Z12-R2) main kappa = 0 awaits DE A4. Script DP checks the merge lemma on exact random tableaux (with controls), the Delta_3 column formula, and the resultant Res(q(y), q(3y/2)) != 0 exactly. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 115; 116.1, 116.2, 116A, 116B, 116.3 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 empty (numbers at the two node sets via DF, DH-DL pending); |Z'| = 5 empty by proof for distinct nonzero weighted nodes, for pairs with top <= 9, top 12 (one exact resultant, DP pending) and {10,11} uncoupled; open for pairs {i,10}, {i,11} (i <= 9), {10,11} coupled, and in (5-R); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim in session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (5-N) pairs with top 10 and 11 on the row side (frames 116.3; carrier at the fifth zero-weight stage), then (5-R), then |Z'| = 4 with dim W_4 = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**(U) [CHECKED].** With D(1), Σ_l b_lc_la_{lk} = b_k(1 − c_k) − Σ_{l>k} b_l(1 − c_l)a_{lk}. So δ_k = b_k(1 − c_k)²/2 − Σ_{l>k} b_l(1 − c_l)a_{lk}. The values δ_11, ν(10) and the deletion step follow. The same computation gives the companion used below:

  (U3) Δ_3(k) = 2δ_k − b_k(1 − c_k)³/3 + Σ_{l>k} b_l(1 − c_l)²a_{lk}.

**(W′) [CHECKED].**
- Step 1 uses its hypothesis only to exclude "ν = 0 and (c − w)Δ_2 = 0 on stages 2 to 12".
- Step 2 uses only that two rows of L_5 (with the module remark) are independent on stages 2 to 12.
- So Step 2 can be reused wherever a second row is found by other means. I do that below for the pairs {10, 12}, {11, 12} and {10, 11}.

**115.1 and 115A [CHECKED].** The tops 11, j and t_0 < j are distinct, and dim 𝒩 = 3. Steps 2 to 5 follow line by line. "ρ ≠ 0" by merging two equal rows is the case a_k − a_j = 0 of Lemma 116.2.

**115.2 [CHECKED], with one addition.** Parts (a), (b), (d) and (e) stand. Branch (S2) needs ρ ∈ N_5. By 116.1, N_5 = span(Δ_2, ε), whose rows with top ≤ 10 are multiples of ε. But ρ ≠ 0 has top ≤ 9. So (S2) never occurs. This is not an error in session 115.

## 3. Work

**Setting.** (5-0) and (5-N) as in sessions 113 to 115.
- 12 stages, order 9, D(1), c_12 = 1, M = 0, |Z′| = 5, W_4 = 0.
- J′ is the set of the six weighted stages in {2, …, 12}, and b_11 ≠ 0.
- In (5-N) exactly one pair of {1} ∪ J′ shares a node (114.1).
- w = c_11, δ_k = Δ_2(k), ν = Δ_2A.
- Since W_4 = 0, every vector of E_4 equals p(c) on {1} ∪ J′, with p its interpretation.

### 3.1 Lemma 116.1: dim N_5 ≤ 2 [PROOF, given the independence of 1_T, η, cη, c²η]

**The identity.** Let F_j be the formal expressions of degree ≤ j, with val: F_j → R^s and int: F_j → P_j (onto).
- E_j = val(F_j) and D_j = val(ker int).
- So E_j/D_j ≅ P_j/int(ker val), and dim E_j = dim D_j + (j + 1) − π_j.
- π_j is the dimension of {p ∈ P_j : p(c) ∈ D_j}.

**The bound.**
- A polynomial p with p(c) ∈ D_5 has p(0) = 0 and b·(c^k p(c)) = 0 for k ≤ 3. So p is a multiple of tD, and π_5 ≤ 1.
- D_5 contains the four independent defects 1_T, η, cη, c²η, which vanish on J′.
- If π_5 = 1, then cD(c) ∈ D_5. Its value D(1) ≠ 0 at stage 12 makes it a fifth independent defect.
- In both cases dim E_5 ≥ 10. ∎

**Consequence.** Wherever two independent rows of L_5 exist, (W′) holds and dim N_5 = 2 exactly. A third independent row of N_5 is a contradiction.

### 3.2 Lemma 116.2 (merge) [PROOF]

**Statement.** Let an explicit method have order ≥ p, and let j < k be stages with:
- (i) a_{kj} = 0;
- (ii) b_j + b_k ≠ 0;
- (iii) (a_k − a_j)·U = 0 for all U ∈ E_d, where 2d + 3 ≥ p − 1;
- (iv) every stage l ∉ {j, k} has a_{lj} = λ_lb_j and a_{lk} = λ_lb_k for some λ_l (λ_l = 0 if l uses neither).

Replace j and k by one stage with row ā = (b_ja_j + b_ka_k)/(b_j + b_k), weight b̄ = b_j + b_k and column entries λ_lb̄. The new explicit method has one stage fewer and order ≥ p.

**Proof.** By induction on the degree, for every expression W of degree ≤ p − 1:
- (α) W takes the same value in both methods at each stage l ∉ {j, k};
- (β) b_jW_j + b_kW_k = b̄W̄.

Details:
- For (α): (AU)_l = Σ_{others} a_{li}U_i + λ_l(b_jU_j + b_kU_k), and (β) holds for U.
- For (β): W = Π_r (AU_r) at the stage, and Σ_r (1 + deg U_r) ≤ p − 1 ≤ 2d + 3. Two factors with deg U_r ≥ d + 1 would need degree ≥ 2d + 4. So at most one factor has deg U_r > d.
- By (i) the rows a_j, a_k and ā involve only stages outside {j, k}. With (iii) and (α), every factor with deg U_r ≤ d has the common value ā·U_r at j, k and the merged stage.
- The one remaining factor enters linearly: b_j(a_j·U) + b_k(a_k·U) = b̄(ā·U).
- The order conditions b·W are then equal by (α) and (β). ∎

**Use.** With p = 9 and d = 3, condition (iii) is "e_k − e_j kills A·E_3". That holds for two stages of J′ at one node, because A·E_3 ⊂ E_4 and W_4 = 0. The merged method has 11 stages and order 9, against Butcher's bound.

### 3.3 Theorem 116A: no pair with top 12 [PROOF; one exact fact by hand values, Script DP]

Suppose the pair is {i, 12}, so c_i = 1 and b_i ≠ 0.

**Case 1: i ≤ 9.**
- Then w ≠ 1, and b_10 = 0 or c_10 ∉ {w, 1}. So (W′) holds.
- Some r ∈ {ν, (c − w)Δ_2} is nonzero with r(11) = r(12) = 0.
- By (W′), ε = e_12 − e_i ∈ N_5, with ε(12) = 1.
- Δ_2 (top 11, δ_12 = 0), r and ε are independent. That contradicts 116.1.

**Case 2: i = 10.**
- If a_{11,10} ≠ 0, then ν(10) = δ_11a_{11,10} ≠ 0. So Δ_2 and ν are independent, Step 2 of (W′) applies, and ε = e_12 − e_10 ∈ N_5. Three independent rows: contradiction.
- If a_{11,10} = 0, column 10 of D(1) gives b_12a_{12,10} = b_10(1 − c_10) = 0. Stage 10 is used by no stage. Move it to the last place: this is Case 3.

**Case 3: i = 11.** Here w = 1, and column 11 of D(1) gives a_{12,11} = 0. Stages 11 and 12 are used by no stage.

*(a) b_11 + b_12 ≠ 0.* Lemma 116.2 applies with λ_l = 0. Contradiction.

*(b) b_11 + b_12 = 0.*
- The class weights give a degree-8 rule on node 0 and the four interior weighted nodes, each carried by one stage. Four nodes cannot do this, so b_1 ≠ 0. The node polynomial t·R_4 is orthogonal to P_3, so R_4 = D.
- Let k_1 > k_2 be the two highest weighted stages below 11. Stages above them, up to 10, have zero weight, and c_11 = c_12 = 1.
- By (U) and (U3): δ_{k_1} = b_{k_1}(1 − c_{k_1})²/2 ≠ 0 and Δ_3(k_1) = aδ_{k_1}, with a = 2(2 + c_{k_1})/3.
- Put r_1 = (c − c_{k_1})Δ_2 and r_2 = Δ_3 − aΔ_2. Both lie in L_5 and in N_5, and vanish at stages k_1, 11 and 12.
- If one were nonzero on stages 2 to 12, it would be independent of Δ_2. Step 2 of (W′) would give ε = e_12 − e_11 ∈ N_5, a third independent row. So r_1 = r_2 = 0 there.
- Hence δ_{k_2} = 0 and Δ_3(k_2) = 0. By (U) and (U3), with only l = k_1 contributing:
  - b_{k_1}(1 − c_{k_1})a_{k_1k_2} = b_{k_2}(1 − c_{k_2})²/2;
  - b_{k_1}(1 − c_{k_1})²a_{k_1k_2} = b_{k_2}(1 − c_{k_2})³/3.
- So 1 − c_{k_2} = (3/2)(1 − c_{k_1}).
- Both numbers are roots of q(y) = D(1 − y) = y⁴ − (16/9)y³ + y² − (4/21)y + 1/126.

**Fact (R32) [NEEDS COMPUTATION for the exact certificate; hand values here].** q has no two roots in ratio 3 : 2. From BL's roots of D, the roots of q are y = 0.057104, 0.276843, 0.583590, 0.860240.

| 3y/2 | q(3y/2) |
|---|---|
| 0.085656 | −0.00211 |
| 0.415265 | +0.00371 |
| 0.875386 | +0.00216 |
| 1.290360 | outside (0, 1), where all roots lie |

So (b) is impossible, and the theorem follows. ∎

**Remark.** Case 3(b) is the second-node lemma of session 23 with left-Radau nodes. BL's (R1) is its right-Radau analogue.

### 3.4 Theorem 116B and Proposition 116.3

**Theorem 116B [PROOF].** The pair {10, 11} with a_{11,10} = 0 is impossible.
- Stages 10 and 11 are used only by stage 12. Columns 10 and 11 of D(1) give b_12a_{12,k} = b_k(1 − w) for k = 10, 11. So (iv) holds with λ_12 = (1 − w)/b_12.
- (i) holds, and (iii) holds by W_4 = 0.
- (ii): if b_10 + b_11 = 0, the other classes form a degree-8 rule on at most five nodes, among them node 1 with weight b_12 ≠ 0.
  - Without node 0 these are four nodes, which is impossible.
  - With node 0, the interior polynomial times (t − 1) would be D, but D(1) ≠ 0.
- So the merge applies: contradiction. ∎

**Proposition 116.3 [PROOF].**

*(a) Pair {i, 10}, i ≤ 9.*
- (W′) holds, and Δ_2 (top 11) and ε (top 10) span N_5 by 116.1.
- Rows of N_5 vanishing at stage 11 are multiples of ε. So ν = βε, (c − w)Δ_2 = β′ε, and Δ_3 − aΔ_2 = β″ε with a = 2(2 + w)/3.
- (β, β′) ≠ (0, 0) by Step 1 of (W′).
- The rest is 115.2(d); (S2) is void.

*(b) Pair {i, 11}, i ≤ 9.* (W′) holds and ε = e_11 − e_i ∈ N_5. Put Δ′ = Δ_2 − δ_11ε, with top ≤ 10.
- **If Δ′ = 0:**
  - ν = δ_11ρ with ρ = a_11 − a_i ≠ 0, so N_5 = span(ε, ρ).
  - δ_10 = 0 reads b_10(1 − c_10)²/2 = b_11(1 − w)a_{11,10}.
  - b_10 = 0 would make stage 10 deletable. So b_10 ≠ 0, a_{11,10} ≠ 0 and top(ρ) = 10.
- **If Δ′ ≠ 0:**
  - N_5 = span(ε, Δ′).
  - (c − w)Δ′ and ν lie in N_5 and vanish at stage 11, so they are multiples of Δ′. Hence Δ′ sits on one node and ν = β̃Δ′.
  - If Δ′(10) = δ_10 were 0, then ν(10) = 0, so a_{11,10} = 0 and δ_10 = b_10(1 − c_10)²/2. That gives b_10 = 0 and stage 10 deletable.
  - So Δ′(10) ≠ 0 and the node is c_10.

*(c) Pair {10, 11}, a_{11,10} ≠ 0.*
- ν(10) ≠ 0, so Δ_2 and ν span N_5, and ε = e_11 − e_10 ∈ N_5 by Step 2.
- (c − w)Δ_2 ∈ N_5 vanishes at stages 10 and 11, hence is 0.
- So Δ_2, and with it ν ∈ span(Δ_2, ε), sits on node w. ∎

**What remains of (5-N).** The three frames of 116.3. They carry no contradiction at the level of N_4 and N_5: the column equations at stages 8 to 10 are solvable with a_{11,10} free. The row side must decide, through the vectors v³, Av³, A²v³ of sessions 111 to 113 and the carrier at the fifth zero-weight stage (STATE, item 2).

## 4. Computations to run

### Script DP (session 116)

**Purpose.** Exact checks for 116.2, (U3), Case 3(b) and (R32).
- M1 to M4: the merge lemma on random rational tableaux, for a terminal pair and for a pair used by the last stage in ratio b_j : b_k, with d = 1 and d = 2. Every b·φ up to degree 2d + 3 must be unchanged. Control: at degree 2d + 4 some must change.
- C1: (U3) on random D(1) tableaux.
- C2: the two column equations force 3p_1 = 2p_2.
- Q1 to Q3: q(y) = D(1 − y), the facts on D, and Res(q(y), q(3y/2)) ≠ 0 exactly. Then a 30-digit table.

```python
import random
from fractions import Fraction as F
import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def rnz():
    v = 0
    while v == 0: v = F(random.randint(-9, 9), random.randint(1, 7))
    return v
def gen(d, memo={}):
    if d in memo: return memo[d]
    res = set()
    def rec(rem, last, cur):
        if rem == 0:
            res.add(tuple(cur)); return
        for sz in range(1, rem + 1):
            for ch in gen(sz - 1):
                key = (sz, ch)
                if last is None or key <= last:
                    rec(rem - sz, key, cur + [ch])
    rec(d, None, [])
    memo[d] = sorted(res)
    return memo[d]
def val(e, A, n):
    v = [F(1)]*n
    for ch in e:
        u_ = val(ch, A, n)
        v = [v[i]*sum(A[i][j]*u_[j] for j in range(i)) for i in range(n)]
    return v
def wts(A, b, degs):
    n = len(b)
    return [sum(b[i]*x for i, x in enumerate(val(e, A, n))) for d in degs for e in gen(d)]
def low(m):
    return [[rnz() if j < i else F(0) for j in range(m)] for i in range(m)]
def nullrow(A0, m, d):
    vecs = [val(e, A0, m) for k in range(d + 1) for e in gen(k)]
    M = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in v] for v in vecs])
    r = sp.zeros(m, 1)
    for z in M.nullspace(): r += random.randint(1, 5)*z
    return [F(int(sp.Rational(x).p), int(sp.Rational(x).q)) for x in r]
def build(d, m, used):
    A0 = low(m); rho = nullrow(A0, m, d)
    n = m + 2 + (1 if used else 0)
    A = [r + [F(0)]*(n - m) for r in A0]
    r1 = [rnz() for _ in range(m)]
    A.append(r1 + [F(0)]*(n - m))
    A.append([r1[j] + rho[j] for j in range(m)] + [F(0)]*(n - m))
    while True:
        b = [rnz() for _ in range(n)]
        if b[m] + b[m+1] != 0: break
    bb = b[m] + b[m+1]
    abar = [(b[m]*A[m][j] + b[m+1]*A[m+1][j])/bb for j in range(m)]
    A2 = [r + [F(0)]*(n - 1 - m) for r in A0] + [abar + [F(0)]*(n - 1 - m)]
    b2 = b[:m] + [bb]
    if used:
        lam = rnz(); r3 = [rnz() for _ in range(m)]
        A.append(r3 + [lam*b[m], lam*b[m+1], F(0)])
        A2.append(r3 + [lam*bb, F(0)])
        b2 = b2 + [b[m+2]]
    return A, b, A2, b2, any(x != 0 for x in rho)
out("C0 expression counts 1, 1, 2, 4, 9, 20, 48 for degrees 0..6",
    [len(gen(d)) for d in range(7)] == [1, 1, 2, 4, 9, 20, 48])
random.seed(116); num = 0
for d, m in [(1, 5), (2, 6)]:
    for used in (False, True):
        num += 1
        A, b, A2, b2, nz = build(d, m, used)
        same = wts(A, b, range(2*d + 4)) == wts(A2, b2, range(2*d + 4))
        ctrl = wts(A, b, [2*d + 4]) != wts(A2, b2, [2*d + 4])
        kind = "pair used by the last stage in ratio b_j:b_k" if used else "terminal pair"
        out("M%d merge, d = %d, %s: rho != 0, every b.phi of degree <= %d unchanged (%d -> %d stages); "
            "control: some b.phi of degree %d changes" % (num, d, kind, 2*d + 3, len(b), len(b2), 2*d + 4),
            nz and same and ctrl)
def d1_tab(s):
    while True:
        A = low(s); b = [rnz() for _ in range(s)]
        A[s-1] = [F(0)]*s
        c = [sum(A[i]) for i in range(s)]
        bs = sum(b[:s-1]) - 2*sum(b[j]*c[j] for j in range(s-1))
        if bs == 0: continue
        b[s-1] = bs
        for j in range(s-1):
            A[s-1][j] = (b[j]*(1 - c[j]) - sum(b[k]*A[k][j] for k in range(j+1, s-1)))/bs
        c[s-1] = sum(A[s-1])
        return A, b, c
ok1 = True
for trial in range(4):
    s = 8; A, b, c = d1_tab(s)
    Dl = lambda r, k: sum(b[i]*c[i]**(r-1)*A[i][k] for i in range(s)) - b[k]*(1 - c[k]**r)/r
    ok1 = ok1 and c[s-1] == 1 and all(Dl(1, k) == 0 for k in range(s))
    ok1 = ok1 and all(Dl(3, k) == 2*Dl(2, k) - b[k]*(1 - c[k])**3/3
                      + sum(b[l]*(1 - c[l])**2*A[l][k] for l in range(k+1, s)) for k in range(s))
out("C1 (U3): Delta_3(k) = 2 Delta_2(k) - b_k (1-c_k)^3/3 + sum_{l>k} b_l (1-c_l)^2 a_lk under D(1)", ok1)
p1, p2, B1, B2 = sp.symbols('p1 p2 B1 B2')
X = B2*p2**2/(2*B1*p1)
out("C2 second node: B1 p1 X = B2 p2^2/2 and B1 p1^2 X = B2 p2^3/3 force 3 p1 = 2 p2",
    sp.simplify(B1*p1**2*X - B2*p2**3/3 - B2*p2**2*(3*p1 - 2*p2)/6) == 0)
t, y = sp.symbols('t y'); R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
q = sp.expand(D.subs(t, 1 - y))
out("Q1 q(y) = D(1-y) = y^4 - 16y^3/9 + y^2 - 4y/21 + 1/126",
    sp.expand(q - (y**4 - R(16, 9)*y**3 + y**2 - R(4, 21)*y + R(1, 126))) == 0)
out("Q2 tD orthogonal to P_3 on [0,1], int D = 1/630, D(1) = 1/126",
    all(sp.integrate(t*D*t**k, (t, 0, 1)) == 0 for k in range(4))
    and sp.integrate(D, (t, 0, 1)) == R(1, 630) and D.subs(t, 1) == R(1, 126))
q32 = sp.expand(q.subs(y, R(3, 2)*y))
res = sp.resultant(126*q, 126*q32, y)
print("   Res_y(126 q(y), 126 q(3y/2)) =", res, flush=True)
out("Q3 (R32) exact: the resultant is nonzero and gcd(q(y), q(3y/2)) = 1, so no two roots of "
    "D(1-y) are in ratio 3:2", res != 0 and sp.degree(sp.gcd(sp.Poly(126*q, y), sp.Poly(126*q32, y))) == 0)
rts = sorted(sp.re(r) for r in sp.Poly(126*q, y).nroots(n=30))
print("   roots y of q:", [sp.N(r, 12) for r in rts], flush=True)
print("   q(3y/2):     ", [sp.N(q.subs(y, R(3, 2)*r), 6) for r in rts], flush=True)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N), coincident pair with top 12, and pair "
      "{10,11} with a_{11,10} = 0): everything above the root table is exact rational arithmetic; the "
      "root table is 30-digit numbers for comparison with the hand values -0.0021, +0.0037, +0.0022. "
      "M1-M4 PASS confirms the merge Lemma 116.2 in its two uses; C1, C2 PASS the column step of "
      "Theorem 116A Case 3(b); Q3 PASS certifies (R32) exactly, which closes Case 3(b). Not tested: "
      "Lemma 116.1 (dim N_5 <= 2), the three-row arguments, the statement (W'), the inputs 13A, 58.1, "
      "Theorem S, 31.1, 49C, 113.1, 114.1, and the open frames of Proposition 116.3.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **M1 or M2 FAIL** (unchanged part) refutes the merge for a terminal pair, hence Case 3(a) of 116A.
- **M3 or M4 FAIL** (unchanged part) refutes the merge for a used pair, hence 116B.
- A failing control alone means the test tableau was degenerate. It refutes nothing.
- **C1 or C2 FAIL** refutes the ratio 3 : 2 in Case 3(b).
- **Q3 FAIL** means two roots of D(1 − y) are in ratio 3 : 2. Then Case 3(b) stays open as a rigid residual: b_1 = 1/25, the pair at node 1 with cancelling weights.
- **C0, Q1 or Q2 FAIL** means the script's own setup is wrong.

ALL PASS confirms the two tableau operations and the exact fact only. The dimension count of 116.1 and the three-row arguments are on paper.

**Expected time.** Under one minute. The degree-8 control for d = 2 evaluates 286 expressions on 9 stages in exact fractions.


---

<!-- session 117, 2026-12-17 03:19, 16 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DP was given to me. Session 116 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 5, piece (5-N): every frame of 116.3 and every stage order is now empty except **one residual (5N-r)**: order P1 with g = 8, pair {i, 11}, Δ_2 = δ_11(e_11 − e_i), at the two node sets. Order P3 falls by proof alone. The other closures end at the known pair of equations K̃(u, y) = 0, K_3(y, 2u) = 0, so they are exact when the class weight at node 0 vanishes and rest on numbers at the two node sets otherwise. No candidate.

**Notation.**
- B_0 is the class weight at node 0.
- The six node values of {1} ∪ J′ are 0, 1 and four interior values.
- **(End)** for an interior value y ≠ 2u with 2u interior and K̃(u, y) = 0:
  - B_0 = 0 is impossible exactly (Appendix 4 §6: no two right-Radau nodes satisfy K̃);
  - B_0 ≠ 0 gives one of the two node sets, with interior values {2u, y, n_1, n_2}.

**Established this session.**
- **R [CHECKED].** 116.1, 116.2 (including use by stage 12), 116A (all cases), 116B.
- **Lemma 117.1 [PROOF, given (W′), W_4 = 0].** Weighted values of Av³, A²v³, A((c − c_6)v³), Av⁴ once a weighted node 2u pins the tD-term: Z_0, Ω = −tK(u,t)/(60D(2u)), (t − c_6)Z_0 − Ω, t(t − 2u)T_λ(t)/(60D(2u)).
- **Proposition 117.2 [PROOF + (End)], any frame.** In P1: c_6 = c_7 = y and K̃(u, y) = 0. P1 with g ∈ {9, 10} needs T_y(c_8) = 0 at another twin, so it is empty.
- **Theorem 117A [PROOF + (End)].** In the frames with a single-node row of N_5 having one weighted entry (pair {i, 10}; pair {i, 11} with Δ′ ≠ 0; pair {10, 11}):
  - P3 is impossible (proof);
  - P4, P2 and P1 with g = 8 each need T_y(n) = 0 at a twin n ∉ {y, 2u}.
- **Theorem 117B [PROOF + (End)].** Frame (b0) (pair {i, 11}, Δ′ = 0, ρ = a_11 − a_i ∈ N_5 with top 10):
  - P3 is impossible (proof);
  - P4 needs T_y(c_8) = 0;
  - P2 is impossible by proof if c_6 ≠ c_7 and a_76 ≠ 0; it needs T_y(c_8) = 0 if c_6 = c_7; if a_76 = 0 it needs the new test (N1) below.
- **Numbers [NEEDS COMPUTATION, Script DQ; hand values here].** All four T_y(n) recomputed from Appendix 4's nodes: +0.0019256, −0.0052105 (u = 0.232706) and −0.0025515, −0.0063191 (u = 0.441617). They agree with session 109. (N1) compares 0.02135 with 0.02298, and 0.00805 with −0.00988. The first margin is 7%, the thinnest so far.

**Sub-leaf |Z′| = 5.**

| Piece | Status |
|---|---|
| (5-0), distinct nonzero weighted nodes | empty: proof (113A) |
| (5-N), pair top ≤ 9; top 12; {10,11} with a_{11,10} = 0 | empty: proof (115A, 116A, 116B; DP pending for one resultant) |
| **(5-N), tops 10, 11: order P3** | **empty: proof (117A, 117B)** |
| **same: P4, P2, P1 with g ≥ 9; P1 with g = 8 off frame (b0)** | **empty: exact for B_0 = 0; numbers at the two node sets for B_0 ≠ 0 (DQ pending)** |
| **(5N-r): P1, g = 8, frame (b0), B_0 ≠ 0** | **open: finite system at the two node sets (3.5)** |
| (5-R): b_1 = 1/25, W_4 = span(D(c)) | open: rigid description (113.5) |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1 | open: framed | 49C, 96.3 |
| \|Z′\| = 5 | as tabled above | 113.1–117B |
| \|Z′\| = 6 | empty: proof; numbers at the node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- 111.1 and 113.2: a zero-weight stage 5 sits at 2u, and v³ vanishes on stages ≤ 5.
- 114.1 and 114.2: one coincidence; the orders P1 to P4, Q1, Q2.
- 115A, (W′), 116.3.
- 103: twins and right-Radau nodes.
- Appendix 4 §6: the exact gcd, and that P_12 has only the two admissible points. DQ re-tests every real root of P_12.

**Agenda.**
- R: settled through session 116. 117.1 to 117B are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 settled (numbers pending); |Z′| = 5 down to (5N-r) and (5-R); |Z′| = 4 with dim W_4 = 1 and M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim in session 120.

**Plan** (about 15 sessions left).
- 118: (5N-r), then (5-R).
- 119–120: |Z′| = 4 with dim W_4 = 1; interim G in 120.
- 121–122: M = 1 with m = 1.
- 123–125: L-L2, L-K, L-M1m3.
- 126–127: F and H.
- 128 onward: G.

**Where session 118 should start.**
1. Referee 117.1, 117A and 117B. Check hardest: P2 case (iii) and (N1), and the claim that every row r of Theorem 117A has exactly one weighted entry.
2. (5N-r), with the data of 3.5. Column 10 gives Δ_3 = aΔ_2 + λρ with λ = b_11(1 − w)(1 + 2c_10 − 3w)/3. Columns 9 and 8 of Δ_2 = 0 and of Δ_3 = λρ, with the known ratio ρ(9)/ρ(10) and the known class weights, are numeric tests for each of the four choices of i and the two orders of (c_9, c_10). Write them as a script. If one assignment survives, follow agenda item 10.
3. (5-R): try 116A Case 3(b)'s column argument on the pair {k, 12}.

```json
{"session": 117, "item": "R+E",
 "verdict": "Session 116 refereed, stands (116.1, 116.2, 116A, 116B). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 5, piece (5-N) with pair top 10 or 11: reduced to ONE residual (5N-r). Tools: for a row r of N_5, every V in E_5 vanishing on the zero-weight support of r is killed by r's weighted part. Lemma 117.1: with a weighted node 2u pinning the tD-term, weighted values are Av3 = Z_0, A^2 v3 = Omega = -tK(u,t)/(60D(2u)), A((c-c_6)v3) = (t-c_6)Z_0 - Omega, Av4 = t(t-2u)T_lam(t)/(60D(2u)). Proposition 117.2 (any frame): in order P1 = {2,3,4,6,g}, c_6 = c_7 = y and K~(u,y) = 0; g = 9, 10 needs T_y(c_8) = 0. Theorem 117A (frames of 116.3 with a single-node row having one weighted entry at node zeta: pair {i,10} (r = Delta_2 - delta_10 eps, zeta = w), pair {i,11} with Delta' != 0 (zeta = c_10), pair {10,11} (r = nu)): P3 impossible by proof (Z_0(zeta) = 0 forces a second coincidence); P4: zeta = 2u, c_6 = c_7 = y, K~(u,y) = 0, T_y(c_8) = 0; P2: c_6 = c_7 = zeta = y, K~(u,y) = 0, T_y(c_8) = 0; P1 g = 8: T_y(zeta) = 0. Theorem 117B (frame (b0): pair {i,11}, Delta_2 = delta_11(e_11 - e_i), rho = a_11 - a_i in N_5, top 10): P3 impossible by proof (psi = rho on stages 8,9,10 kills t(t-2u)P_3 or (t-c_7)-multiples on three nodes); P4: c_10 = 2u, then as 117A; P2: c_6 != c_7 with a_76 != 0 impossible by proof (second divided difference of (t-c_6)(t-u)/(t-2u) forces c_6 = 2u); c_6 = c_7 = y forces c_10 = y, K~(u,y) = 0, T_y(c_8) = 0; a_76 = 0 forces K~(u,c_8) = 0 and (N1): T_y(n1)(n2-y) n2(n2-2u) = T_y(n2)(n1-y) n1(n1-2u). Endings: class weight at node 0 zero: impossible exactly (section 6 gcd, right-Radau pairs); nonzero: the two node sets, where T_y(n) = +0.0019256, -0.0052105 (u = 0.232706) and -0.0025515, -0.0063191 (u = 0.441617), all four recomputed by hand here, and (N1) reads 0.02135 vs 0.02298 and 0.00805 vs -0.00988 (Script DQ, 60 digits, pending). Residual (5N-r): order P1 with g = 8 (Z' = {2,3,4,6,8}), pair {i,11} with i in {1,5,7,9}, Delta' = 0, class weight at 0 nonzero, at the two node sets: c_6 = c_7 = y, {c_9,c_10} = the other two twins, a_98 != 0, 8 not in T, rho(9)/rho(10) and c_8 fixed, lambda = b_11(1-w)(1+2c_10-3w)/3 in Delta_3 = a Delta_2 + lambda rho. Open in |Z'| = 5: (5N-r), (5-R). Also open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3; (Z12-R2) main kappa = 0 awaits DE A4. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 116; 117.1, 117.2, 117A, 117B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 empty (numbers at the two node sets, DF, DH-DL pending); |Z'| = 5: (5-0) and (5-N) empty except residual (5N-r) (P1, g = 8, pair {i,11}, Delta' = 0, at the two node sets), numbers via DQ pending; (5-R) open; (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim in session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: residual (5N-r) by the column equations 8, 9 of Delta_2 and Delta_3 at the two node sets (script), then (5-R), then |Z'| = 4 with dim W_4 = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**116.1 [CHECKED].**
- E_j/D_j ≅ P_j/int(ker val), and int(ker val) = {p : p(c) ∈ D_j}, in both directions.
- A polynomial defect of degree ≤ 5 vanishes at 0 and is orthogonal to P_3, so it is a multiple of tD.
- The four defects 1_T, η, cη, c²η vanish on J′ and cD(c) does not vanish at stage 12. So dim E_5 ≥ 10.

**116.2 [CHECKED].**
- The degree count is right: two factors AU_r with deg U_r ≥ d + 1 need degree 2d + 4.
- Explicitness, which session 116 did not spell out: a stage l strictly between j and k has λ_l b_k = a_{lk} = 0. So either λ_l = 0, and the merged stage goes to position k; or b_k = 0, and then ā = a_j and it goes to position j.
- Use by stage 12 in 116B: columns 10 and 11 of D(1) with a_{11,10} = 0 and c_10 = w give a_{12,k} = b_k(1 − w)/b_12. This is condition (iv).

**116A [CHECKED].**
- Case 2 with a_{11,10} = 0: moving stage 10 to the end keeps D(1) and explicitness.
- Case 3(b): from (U) and (U3), δ_{k_1} = b_{k_1}(1 − c_{k_1})²/2 and Δ_3(k_1) = (2(2 + c_{k_1})/3)δ_{k_1}. The two equations at k_2 divide to 1 − c_{k_2} = (3/2)(1 − c_{k_1}).
- I recomputed q(0.085656) = −0.002106.

**116B, 116.3 [CHECKED].** One sharpening to 116.3(b) with Δ′ ≠ 0: (c − w)Δ′ = (c − w)Δ_2 ∈ N_5, so the single-node claim holds as stated.

## 3. Work

### 3.0 Setting

(5-N) with the pair's top in {10, 11}; (W′) holds (116.3).
- **Orders (114.2, 115A).** P1 = {2,3,4,6,g} with g ∈ {8,9,10}; P2 = {2,3,4,6,7}; P3 = {2,3,4,5,7}; P4 = {2,3,4,5,6}.
- **v³** = π(c) − (π(x)/τ_2)τ with π = t(t − u)(t − 2u). It vanishes on stages ≤ 5 and on T, and c_5 = 2u. At a stage k ∉ T, v³_k = π(c_k).
- **Chain.** If v³ vanishes on stages ≤ m, then Av³ vanishes on stages ≤ m + 1, and a weighted stage m + 1 has Z_0(c_{m+1}) = 0.
- **Polynomials.** Z_0 = t²(t − 2u)²/4; J_3 = t³(3t² − 15ut + 20u²)/60; K(u,t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃(u,t); T_λ(t) = K̃(u,t) + 15D(2u)t(t − 2u)(t − λ).

**Node facts [PROOF].**
- {1} ∪ J′ has six node values: 0, 1 and four interior ones. Seven stages share one coincidence, and 116A excludes node 1 from it.
- No class weight at an interior value vanishes. Otherwise at most five nodes including 1 would carry a degree-8 rule, and with node 0 among them (t − 1) would divide D.
- D ≠ 0 at every interior value n. Otherwise the test polynomial tD(t)·Π(t − n′) over the other three interior values gives b_12 D(1)Π(1 − n′) = 0.
- If B_0 = 0, the interior values are right-Radau nodes. If B_0 ≠ 0, they are a twin set (103).

### 3.1 Lemma 117.1 (weighted values) [PROOF]

Let 2u be an interior value, and let V ∈ E_5 with interpretation p vanish at a weighted stage at node 2u. By (W′), V = p(c) − (p(2u)/(2uD(2u)))·cD(c) on {1} ∪ J′. Hence:
- Av³ = Z_0(c), since it lies in E_4 and W_4 = 0;
- A²v³ = Ω(c), with Ω = J_3 − (2u⁴/(15D(2u)))tD = −tK(u,t)/(60D(2u));
- with a = (c − c_6)v³: Aa = (c − c_6)Z_0(c) − Ω(c). The interpretation is (t − c_6)Z_0 − J_3 and Z_0(2u) = 0;
- with v⁴ = (c − λ)v³: Av⁴ = c(c − 2u)T_λ(c)/(60D(2u)).

Vanishing: Av³ and a on stages ≤ 6; A²v³ and Aa on stages ≤ 7. If (c_6 − λ)v³_6 = 0 and c_7 = λ, then v⁴ vanishes on stages ≤ 7 and Av⁴ on stages ≤ 8. ∎

### 3.2 Proposition 117.2 (order P1, any frame) [PROOF + (End)]

Stages 5 (node 2u) and 7 are weighted, and c_7 ∉ {0, 2u} by 115A.
- A²v³ and Aa vanish at stages 5 and 7. So Ω(c_7) = 0 and (c_7 − c_6)Z_0(c_7) = 0.
- Hence **c_6 = c_7 =: y and K̃(u, y) = 0.** By (End), B_0 ≠ 0 and we are at a node set.
- If g ∈ {9, 10}, stage 8 is weighted with c_8 ∉ {0, 2u, y} (115A), and (Av⁴)_8 = 0 gives T_y(c_8) = 0 at a twin n ∈ {n_1, n_2}. This fails by 3.5. ∎

### 3.3 Theorem 117A (rows with one weighted entry) [PROOF + (End)]

**Frames.** In three frames of 116.3 there is an r ∈ N_5 on one node value ζ with exactly one weighted entry r(s_0) ≠ 0; its other entries lie in H ⊂ Z′.
- Pair {i, 10}: r = Δ_2 − δ_10ε, s_0 = 11, ζ = w.
- Pair {i, 11} with Δ′ ≠ 0 and b_10 ≠ 0: r = Δ′, s_0 = 10, ζ = c_10.
- Pair {10, 11} with a_{11,10} ≠ 0: r = ν, s_0 = 10, ζ = w.

In each, s_0 is alone at its node among the weighted stages off the pair, so ζ is an interior value different from the node of any weighted stage ≤ 9. (Δ′ ≠ 0 with b_10 = 0 occurs only in P1 with g = 10, closed by 117.2.)

**Test.** A vector V ∈ E_5 vanishing on H has V(ζ) = 0.

**P3.** Stage 6 is weighted at 2u, so v³ vanishes on stages ≤ 6 and Av³ on stages ≤ 7 ⊇ Z′. Then Z_0(ζ) = 0, so ζ = 2u = c_6. That is a second coincidence. **Impossible.**

**P4.** Z′ = stages ≤ 6.
- Av³ gives ζ = 2u; so the pin of 117.1 is the node ζ.
- A²v³ and Aa vanish on stages ≤ 7, and c_7 ∉ {0, 2u}. As in 3.2: c_6 = c_7 = y and K̃(u, y) = 0.
- Av⁴ vanishes on stages ≤ 8, so T_y(c_8) = 0 with c_8 another twin. (End) and 3.5.

**P2.** Stage 5 pins; ζ ≠ 2u; H ⊂ {2, 3, 6, 7}.
- Av³ vanishes on stages ≤ 6: r_0 Z_0(ζ) + r_7(Av³)_7 = 0. So stage 7 lies in H and c_7 = ζ.
- A²v³ and Aa vanish on stages ≤ 7 ⊇ H: Ω(ζ) = 0 and (ζ − c_6)Z_0(ζ) = 0.
- So c_6 = c_7 = ζ = y and K̃(u, y) = 0; then (Av⁴)_8 = 0 gives T_y(c_8) = 0. (End) and 3.5.

**P1, g = 8.** Av⁴ vanishes on stages ≤ 8 ⊇ Z′, so T_y(ζ) = 0 with ζ a twin off {y, 2u}. Fails by 3.5. ∎

### 3.4 Theorem 117B (frame (b0)) [PROOF + (End)]

**Frame.** Pair {i, 11} with i ≤ 9, Δ_2 = δ_11ε, ρ = a_11 − a_i ∈ N_5, ρ(10) = a_{11,10} ≠ 0, b_10 ≠ 0. The stages 8, 9, 10 that are weighted sit on distinct interior values.

**Test.** For V ∈ E_5 vanishing on stages ≤ m, Σ_{m<k≤10} ρ(k)V_k = 0. Write ψ for ρ on the weighted stages above m.

**P3** (m = 7; nodes c_8, c_9, c_10 ∉ {0, 2u}).
- Av³, cAv³, (c − c_7)v³, c(c − c_7)v³ vanish on stages ≤ 7.
- Their values are t(t − 2u) times t(t − 2u)/4, t²(t − 2u)/4, (t − u)(t − c_7), t(t − u)(t − c_7).
- These four span P_3 if c_7 ∉ {0, 2u}, and (t − c_7)P_2 otherwise. Either way they give every function on the three nodes.
- So ψ = 0, against ρ(10) ≠ 0. **Impossible.**

**P4** (m = 6; nodes c_7, …, c_10 distinct and nonzero).
- c_6 ∈ {0, u, 2u} or 6 ∈ T gives v³_6 = 0, and the chain forces c_7 = 2u and then c_8 ∈ {0, 2u}: a pair with top 8.
- So the values of Av³, cAv³, a, ca span t(t − 2u)P_3. Hence ψ is a multiple of evaluation at a node equal to 2u, and c_10 = 2u, ρ(7) = ρ(8) = ρ(9) = 0.
- The test is now "V(2u) = 0", and the P4 argument of 3.3 applies verbatim: c_6 = c_7 = y, K̃(u, y) = 0, T_y(c_8) = 0.

**P2** (stage 5 pins; ψ on c_8, c_9, c_10 ∉ {0, 2u}; α := (Av³)_7 = a_76 v³_6). A²v³, Aa and (c − c_7)Av³ vanish on stages ≤ 7, so ψ kills Ω, (t − c_6)Z_0 and (t − c_7)Z_0.

- **(i) c_6 = c_7 = y.**
  - v⁴ vanishes on stages ≤ 7, so ψ kills (t − y)πP_1 and (t − y)Z_0.
  - If no node lies in {y, u}, ψ is a multiple of the second divided difference of f/((t − y)π). On (t − y)Z_0 that is the divided difference of t(t − 2u)/(4(t − u)), which equals −u²/(4Π(c_k − u)) ≠ 0.
  - So a node lies in {y, u} and ψ sits there. A coefficient at a node u is killed by (u − y)Z_0(u) ≠ 0 (if y = u the node is y anyway).
  - Hence c_10 = y, Ω(y) = 0, K̃(u, y) = 0, and (Av⁴)_8 = 0 gives T_y(c_8) = 0.
- **(ii) c_6 ≠ c_7, α ≠ 0.**
  - ψ kills Z_0 and tZ_0, so ψ is a multiple of the second divided difference of f/Z_0.
  - The vector αa − a_7Av³ and its product with c vanish on stages ≤ 7, so ψ kills t(t − c_6)π.
  - Now t(t − c_6)π/Z_0 = 4[t + u − c_6 + u(2u − c_6)/(t − 2u)], whose second divided difference is 4u(2u − c_6)/Π(c_k − 2u).
  - So c_6 = 2u, v³_6 = 0 and α = 0. **Impossible.**
- **(iii) c_6 ≠ c_7, α = 0.**
  - Av³ vanishes on stages ≤ 7 and A²v³ on stages ≤ 8, so Ω(c_8) = 0 and **K̃(u, c_8) = 0**.
  - ψ kills Z_0, tZ_0 and Ω, so the second divided difference of F = K̃(u,t)/(t(t − 2u)) at c_8, c_9, c_10 vanishes.
  - By (End), y = c_8 and {c_9, c_10} = {n_1, n_2}. Since F = T_y/(t(t − 2u)) − 15D(2u)(t − y) and T_y(y) = 0, this is

    **(N1)** T_y(n_1)(n_2 − y)/(n_1(n_1 − 2u)) = T_y(n_2)(n_1 − y)/(n_2(n_2 − 2u)). ∎

### 3.5 Hand values, and the residual

**Hand values [NEEDS COMPUTATION for 60 digits: Script DQ].** Recomputed here from Appendix 4's u, y, twins and D(2u).

| u | n | D(n) | K̃(u,n) | T_y(n) | (N1): left, right |
|---|---|---|---|---|---|
| 0.232706 | 0.156749 | −0.0019643 | +0.00024459 | +0.0019256 | 0.02135, 0.02298 |
| | 0.799785 | −0.0027749 | −0.00098472 | −0.0052105 | |
| 0.441617 | 0.118164 | +0.0032136 | −0.0014693 | −0.0025515 | 0.00805, −0.00988 |
| | 0.644171 | +0.0027107 | −0.0085031 | −0.0063191 | |

No T_y(n) vanishes and (N1) fails at both sets. The first (N1) margin is 7% of the scale.

**Residual (5N-r)** [PROOF of the description; not closed]. P1 with g = 8, frame (b0), B_0 ≠ 0, at a node set.
- c_6 = c_7 = y; {c_9, c_10} = {n_1, n_2}; w ∈ {0, 2u, y, c_9}.
- (Av⁴)_9 = a_98(c_8 − y)v³_8 = c_9(c_9 − 2u)T_y(c_9)/(60D(2u)) ≠ 0. So a_98 ≠ 0, 8 ∉ T and c_8 ∉ {0, u, 2u, y}.
- With g(t) = t(t − 2u)T_y(t): ρ(9)g(c_9) + ρ(10)g(c_10) = 0, so ρ(9) ≠ 0.
- (c − c_8)v⁴ vanishes on stages ≤ 8, which fixes c_8 linearly: (c_9 − c_8)(c_9 − y)π(c_9)g(c_10) = (c_10 − c_8)(c_10 − y)π(c_10)g(c_9).
- The other E_5-tests each bring one unknown value at stage 8, so level 5 does not decide.
- Column 10 [PROOF, from (U), (U3)]: Δ_3 = (2(2 + w)/3)Δ_2 + λρ with λ = b_11(1 − w)(1 + 2c_10 − 3w)/3. Columns 9 and 8 are the next tests (STATE, item 2).

## 4. Computations to run

### Script DQ (session 117)

**Purpose.**
- I1–I5: the identities of 117.1, the span determinant and the two divided differences of 117B (exact).
- E1: the §6 gcd for right-Radau pairs (exact).
- E2, E3: G against K_3, and P_12 recomputed (exact).
- N: T_y(n) and (N1) at every real root of P_12 (60 digits).

```python
import sympy as sp
import mpmath as mpm
mpm.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
u, y, t, s, c6, lam, a, x1, x2, x3 = sp.symbols('u y t s c6 lam a x1 x2 x3')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi3 = t*(t - u)*(t - 2*u)
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
D2 = D(2*u)
K = sp.expand(8*u**4*D(t) - D2*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
out("I1 Z_0' = pi, J_3' = Z_0, (t - 2u) divides K(u,t)",
    sp.expand(sp.diff(Z0, t) - pi3) == 0 and sp.expand(sp.diff(J3, t) - Z0) == 0 and Kr.is_zero)
Om60 = sp.expand(60*D2*J3 - 60*sp.cancel(J3.subs(t, 2*u)/(2*u))*t*D(t))
out("I2 Omega = J_3 - j_3(2u) t D = -t K(u,t)/(60 D(2u))", sp.expand(Om60 + t*K) == 0)
out("I3 (t-lam) Z_0 - Omega = t (t-2u) T_lam(t)/(60 D(2u))",
    sp.expand(60*D2*(t - lam)*Z0 - Om60 - t*(t - 2*u)*(Kt + 15*D2*t*(t - 2*u)*(t - lam))) == 0)
ps = [t*(t - 2*u)/4, t**2*(t - 2*u)/4, (t - u)*(t - c6), t*(t - u)*(t - c6)]
M = sp.Matrix([[sp.Poly(sp.expand(p), t).coeff_monomial(t**k) for k in range(4)] for p in ps])
rat = sp.cancel(M.det()/(u**2*c6*(c6 - 2*u)))
print("   det/(u^2 c6 (c6-2u)) =", rat, flush=True)
out("I4 Z_0, tZ_0, (t-c6)pi, t(t-c6)pi span t(t-2u)P_3 exactly when c6 is not 0 or 2u",
    rat.is_number and rat != 0)
xs = [x1, x2, x3]
def dd(f):
    return sum(f.subs(t, xs[k])/sp.prod([xs[k] - xs[j] for j in range(3) if j != k]) for k in range(3))
r1 = sp.cancel(dd((t - c6)*(t - u)/(t - 2*u))*sp.prod([xk - 2*u for xk in xs])/(u*(2*u - c6)))
r2 = sp.cancel(dd(t*(t - 2*u)/(4*(t - u)))*sp.prod([xk - u for xk in xs])/u**2)
print("   normalised divided differences:", r1, r2, flush=True)
out("I5 dd[(t-c6)(t-u)/(t-2u)] = u(2u-c6)/prod(x_k-2u) and dd[Z_0/pi] = -u^2/(4 prod(x_k-u))",
    r1 == 1 and r2 == -R(1, 4))
q = sp.expand(D(1 - y)); qa = sp.expand(D(1 - a))
dq = sp.expand(sp.cancel((q - qa)/(y - a)))
Ka = sp.expand(Kt.subs({u: a/2, t: y}, simultaneous=True))
re1 = sp.numer(sp.together(sp.resultant(dq, Ka, y)))
g1 = sp.gcd(sp.Poly(re1, a), sp.Poly(126*qa, a))
out("E1 exact: no two distinct right-Radau nodes 2u, y (D(1-2u) = D(1-y) = 0) satisfy K~(u,y) = 0",
    g1.degree() == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
K3 = sp.cancel(79380*(D(s)*D(1 - t) - D(1 - s)*D(t))/(s - t))
rg = sp.cancel(K3.subs({s: y, t: 2*u}, simultaneous=True)/G)
print("   K_3(y,2u)/G =", rg, flush=True)
out("E2 the twin equation K_3(y,2u) = 0 is G(u,y) = 0", rg.is_number and rg != 0)
fl = sp.factor_list(sp.numer(sp.together(sp.resultant(G, sp.expand(Kt.subs(t, y)), y))))
D2n = sp.Poly(126*D2, u); cands = []
for f, m in fl[1]:
    fp = sp.Poly(f, u)
    excl = D2n.rem(fp).is_zero or (fp.degree() == 1 and fp.eval(0) == 0)
    print("   factor of degree %d, multiplicity %d%s" % (fp.degree(), m,
          " (D(2u) = 0 or u = 0: excluded)" if excl else ""), flush=True)
    if not excl: cands.append(fp)
out("E3 Res_y(G, K~) has exactly one non-excluded factor, of degree 12 (P_12)",
    len(cands) == 1 and cands[0].degree() == 12)
Gc = [sp.lambdify(u, sp.Poly(G, y).coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Kf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(u, D2, 'mpmath')
tiny = mpm.mpf(10)**(-40); nconf = 0; okC = okT = okN = True
ns = lambda z: mpm.nstr(z, 12)
for fp in cands:
    for r in sp.real_roots(fp):
        u0 = mpm.mpf(str(sp.N(r, 68)))
        ys = mpm.polyroots([g(u0) for g in Gc], maxsteps=2000, extraprec=600)
        ys = sorted(ys, key=lambda z: abs(Kf(u0, z)))
        okC = okC and abs(Kf(u0, ys[0])) < tiny and abs(Kf(u0, ys[1])) > mpm.mpf(10)**(-20)
        print(" u = %s: common root y = %s, |K~| at the three roots of G: %s" % (ns(u0), ns(ys[0]),
              [mpm.nstr(abs(Kf(u0, z)), 5) for z in ys]), flush=True)
        if any(abs(mpm.im(z)) > tiny for z in ys):
            print("   a twin is not real: no real configuration at this root", flush=True); continue
        y0 = mpm.re(ys[0]); n1, n2 = sorted(mpm.re(z) for z in ys[1:]); nconf += 1
        T = lambda n: Kf(u0, n) + 15*Df(u0)*n*(n - 2*u0)*(n - y0)
        L = T(n1)*(n2 - y0)/(n1*(n1 - 2*u0)); Rr = T(n2)*(n1 - y0)/(n2*(n2 - 2*u0))
        print("   twins n1 = %s, n2 = %s, D(2u) = %s" % (ns(n1), ns(n2), ns(Df(u0))), flush=True)
        print("   T_y(n1) = %s, T_y(n2) = %s; (N1) left = %s, right = %s" % (ns(T(n1)), ns(T(n2)),
              ns(L), ns(Rr)), flush=True)
        okT = okT and min(abs(T(n1)), abs(T(n2))) > mpm.mpf(10)**(-12)
        okN = okN and abs(L - Rr) > mpm.mpf(10)**(-12)
out("N0 at each real root of P_12 exactly one root of G(u,.) is a root of K~(u,.) (60 digits)", okC)
out("N1 T_y(n) != 0 at both other twins, at every real configuration (%d found; 60 digits)" % nconf, okT)
out("N2 test (N1) fails at every real configuration (60 digits)", okN)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N), pair top 10 or 11): I1-I5 and E1-E3 are "
      "exact; N0-N2 are 60-digit numbers at every real root of P_12. With all PASS: orders P4, P2 and "
      "P1 with g = 9, 10 are empty in every frame of 116.3, and P1 with g = 8 is empty off frame (b0); "
      "E1 covers class weight zero at node 0, N1 and N2 cover the two node sets. Hand values to "
      "compare: T = +0.0019256, -0.0052105 and (N1) 0.02135 vs 0.02298 at u = 0.232706; T = -0.0025515, "
      "-0.0063191 and (N1) 0.00805 vs -0.00988 at u = 0.441617. Not tested: order P3 (proof only), "
      "the frames of 116.3, (W'), the stage orders of 114.2, the residual (5N-r) (P1, g = 8, frame "
      "(b0)), which stays open, and the piece (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **I2 or I3 FAIL:** Lemma 117.1 is wrong, and every ending "T_y(n) = 0" with it.
- **I4 FAIL:** the span step of 117B (P3, P4) is wrong.
- **I5 FAIL:** cases (i) and (ii) of P2 in 117B are wrong. A failure by a sign only (r1 = −1 or r2 = +1/4) leaves the argument intact, since only non-vanishing is used.
- **E1 FAIL:** the closures with class weight zero at node 0 lose their exact certificate.
- **E3 FAIL:** the candidate list is not what Appendix 4 §6 states; read the printed factor degrees.
- **N0 FAIL:** a real root of P_12 has two common roots y; that point needs separate treatment.
- **N1 FAIL:** some T_y(n) vanishes. Then P4, P2 (i), P1 (g ≥ 9) and the single-node frames reopen at that node set, and item 10 of the brief applies.
- **N2 FAIL:** (N1) holds at a node set. Then P2 case (iii) in frame (b0) reopens there as a candidate structure.

ALL PASS confirms the identities and the numbers only. The frame arguments are on paper, and (5N-r) and (5-R) stay open.

**Expected time.** Under 20 seconds: two small resultants, one factorisation of degree 24 to 30, and root polishing at 70 digits.


---

<!-- session 118, 2026-12-17 03:32, 13 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DQ was given to me. Session 117 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 5: both remaining pieces fall, so **the sub-leaf |Z′| = 5 is empty**.
- The residual **(5N-r)** is excluded by one test from column 9 that does not depend on how the pair splits its weight. The test is proved here; that it fails at the two node sets rests on my hand values (Script DR pending).
- The rigid piece **(5-R)** is empty by hand proof, with no numbers and no stage orders.

No candidate.

**Established this session.**
- **R [CHECKED].** 117.1, 117.2, 117A (all four orders, and the "one weighted entry" claim in each frame), 117B (P3, P4, P2 (i)–(iii)), and (N1) with its numbers.
- **Lemma 118.1 [PROOF, given frame (b0) of 116.3].** Pair {i, 11} with i ≤ 9, Δ_2 = δ_11ε, ρ = a_11 − a_i, N_5 = span(ε, ρ). With h_k = 1 − c_k, and B_9, B_10 the class weights at the nodes c_9, c_10:

  ρ(9) : ρ(10) = B_9 h_9²(3h_10 − 2h_9) : B_10 h_10³.

  This holds for every i ≤ 9, including i = 9, and b_11 does not enter.
- **Theorem 118A [PROOF of the reduction; decision NEEDS COMPUTATION, hand values here].** In (5N-r), with g(t) = t(t − 2u)T_y(t), the test is

  **(R9)** B_9h_9²(3h_10 − 2h_9)g(c_9) + B_10h_10³g(c_10) = 0.

  Hand values of the two terms:

  | u | (c_9, c_10) | first term | second term |
  |---|---|---|---|
  | 0.232706 | (0.156749, 0.799785) | +1.798e-5 | −3.31e-6 |
  | 0.232706 | (0.799785, 0.156749) | −3.525e-5 | −1.396e-5 |
  | 0.441617 | (0.118164, 0.644171) | −2.375e-5 | +1.214e-5 |
  | 0.441617 | (0.644171, 0.118164) | +6.598e-5 | +3.009e-5 |

  No sum vanishes. The thinnest case has terms of opposite sign with ratio 1.96. So (5N-r) is empty for all four i.
- **Lemma 118.2 [PROOF, given D_4 = span(1_T, η, cη), 113.1, 27A].** In (5-R):
  - the weighted stages are stage 1, four simple stages at the roots of D ("Radau stages"), and a pair {k, 12} at node 1 with b_k = −b_12 and η_k = η_12 ≠ 0;
  - e_12 − e_k ∈ N_5, and **every E_5-vector equals its interpretation at the four Radau stages**;
  - no Radau stage is ≤ 7, so the Radau stages are exactly 8, 9, 10, 11.
- **Theorem 118B [PROOF]. (5-R) is empty.** The Δ_2-moments of vectors vanishing on stages ≤ 7 make (Δ_2(8), …, Δ_2(11)) orthogonal to Z_0P_2 and J_3P_1 on the Radau nodes, or to (t − λ)πP_2, (t − λ)Z_0 and J_3P_1. Each case contradicts Δ_2(11) ≠ 0. The key identity is that D(2u) + uD′(2u) and D(2u) + 2uD′(2u) cannot both vanish.

**Sub-leaf |Z′| = 5.**

| Piece | Status |
|---|---|
| (5-0), distinct nonzero weighted nodes | empty: proof (113A) |
| (5-N), pair top ≤ 9; top 12; {10,11} with a_{11,10} = 0 | empty: proof (115A, 116A, 116B; DP pending for one resultant) |
| (5-N), tops 10, 11: order P3 | empty: proof (117A, 117B) |
| same: P4, P2, P1 off (5N-r) | empty: exact for B_0 = 0; numbers at the two node sets (DQ pending) |
| **(5N-r)** | **empty: proof + numbers at the two node sets (118.1, 118A; DR pending)** |
| **(5-R)** | **empty: proof (118.2, 118B)** |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4 with dim W_4 = 1 | open: framed | 49C, 96.3 |
| **\|Z′\| = 5** | **empty: proof; numbers at the two node sets (DQ, DR pending)** | 113.1–117B, **118.1–118B**; 27A |
| \|Z′\| = 6 | empty: proof; numbers at the node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- 27A: stage 5 is the twin of stage 4 (c_5 = 2u) or lies in T. I use it as "v³ vanishes on stages ≤ 5".
- The (α3) data: D_4 = span(1_T, η, cη), u ≠ 0.
- 113.1: the exception b_1 = 1/25 with dim W_4 = 1. I read its vector as K(c) = 630D(c) on J′ and 0 at stage 1.
- 116.1 and 116.3: N_5 = span(ε, ρ) in frame (b0).
- 49C: {2, 3, 4} ⊂ Z′.
- Appendix 4 §6: P_12 has only the two admissible points. DR re-tests every real root.

Re-derived here: the rigid description of (5-R), and Lemma 117.1's value of Av⁴.

**Agenda.**
- R: settled through session 117. 118.1 to 118B are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 and |Z′| = 5 settled (numbers pending); open: |Z′| = 4 with dim W_4 = 1, and M = 1 with m = 1. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table; interim in session 120.

**Plan** (about 14 sessions left).
- 119–120: |Z′| = 4 with dim W_4 = 1; interim G in 120.
- 121–122: M = 1 with m = 1.
- 123–125: L-L2, L-K, L-M1m3.
- 126–127: F and H.
- 128 onward: G.

**Where session 119 should start.**
1. Referee 118.1 (the row Γ) and 118B. Check hardest: the exactness of E_5 at the Radau stages (it uses b·(W∘η) = 0), and case B2.
2. |Z′| = 4 with dim W_4 = 1. Lemma 113.1 has no exception there (4 + 2 = 6). Start as in 118.2 [SKETCH]:
   - W_4 = span(η, cη) on J is one-dimensional, so η on J sits on one node value ζ.
   - b·(c^m η) = 0 and b·(η∘η) = 0 force a class at ζ with zero b-sum of η and of η².
   - Then prove exactness of E_4 (perhaps E_5) at the stages off ζ, and run the Δ_2-moments and the column-9 device of 118.1.

```json
{"session": 118, "item": "R+E",
 "verdict": "Session 117 refereed, stands (117.1, 117.2, 117A, 117B, (N1)). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 5: both remaining pieces closed, so |Z'| = 5 is EMPTY (proof; exact for class weight zero at node 0; numbers at the two node sets, DQ and DR pending). Lemma 118.1 (frame (b0): pair {i,11}, i <= 9, Delta_2 = delta_11 eps, rho = a_11 - a_i, N_5 = span(eps, rho)): the row Gamma = Delta_3 - (1+c_10) Delta_2 = sum_l b_l phi_2(c_l) a_lj - b_j int_{c_j}^1 phi_2, phi_2 = (t-c_10)(t-1), read at columns 11, 10, 9 gives rho(9) : rho(10) = B_9 h_9^2 (3h_10 - 2h_9) : B_10 h_10^3 (h = 1 - c, B = class weights), for every i including i = 9, independent of the split b_i, b_11. Theorem 118A: residual (5N-r) (order P1, g = 8, frame (b0)) needs (R9): B_9 h_9^2 (3h_10-2h_9) g(c_9) + B_10 h_10^3 g(c_10) = 0, g = t(t-2u)T_y(t); hand values of the two terms: +1.798e-5, -3.31e-6 and -3.525e-5, -1.396e-5 (u = 0.232706, two orders of c_9, c_10); -2.375e-5, +1.214e-5 and +6.598e-5, +3.009e-5 (u = 0.441617): no sum vanishes, so (5N-r) is empty (Script DR, 60 digits, pending). Lemma 118.2, piece (5-R) (b_1 = 1/25, W_4 spanned by K(c) on J'): weighted stages are stage 1, four simple stages at the roots of D, a pair {k,12} at node 1 with b_k = -b_12; e_12 - e_k in N_5 (from b.(W*eta) = 0); every E_5-vector is exact at the four Radau stages; A^2 v3 vanishes on stages <= 7 (27A: v3 vanishes on stages <= 5) and J_3 has no real root except 0, so the Radau stages are exactly 8..11. Theorem 118B: (5-R) is empty by hand proof: Delta_2-moments of vectors vanishing on stages <= 7 make (Delta_2(8..11)) orthogonal on the Radau nodes to Z_0 P_2 and J_3 P_1 (c_6 != c_7, or (Av3)_7 = 0), which needs D(2u) + u D'(2u) = D(2u) + 2u D'(2u) = 0, i.e. D(2u) = 0, or J_3(2u) = 0; or (c_6 = c_7 = lam, (Av3)_7 != 0) to (t-lam) pi P_2, (t-lam) Z_0, J_3 P_1, which needs u^2/(4D(u)) = 0 or a vector on two nodes killed by J_3 P_1; all against Delta_2(11) != 0. Open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 117; 118.1, 118A, 118.2, 118B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 and |Z'| = 5 empty (proof; numbers at the two node sets, DF, DH-DL, DQ, DR pending); (Z12-R2) main kappa = 0 awaits DE A4; open: |Z'| = 4 with dim W_4 = 1, M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim in session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: |Z'| = 4 with dim W_4 = 1, starting from the frame of 118.2 (eta on one node value among weighted stages, exactness off that node), then M = 1 with m = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**117.1 [CHECKED].**
- The interpretation of Av⁴ is ∫_0^t (s − y)π = (t − y)Z_0 − J_3.
- Pinning at 2u subtracts (−J_3(2u)/(2uD(2u)))·tD, with J_3(2u) = 4u⁵/15.
- The result is (t − y)Z_0 − Ω = t(t − 2u)T_y(t)/(60D(2u)).

**117.2 and 117A [CHECKED].**
- In each of the three frames the row r lies in N_5, because ε ∈ N_5 by (W′).
- Its only weighted entry is at s_0. A second weighted stage at the node ζ would be a second coincidence.
- P2: H ⊂ {2, 3, 6, 7}, since c_4 = 2u ≠ ζ. The step "7 ∈ H" uses Z_0(ζ) ≠ 0, which holds.

**117B [CHECKED].**
- P3: the four cubics span P_3 exactly when t(t − 2u) and (t − u)(t − c_7) are coprime, and span (t − c_7)P_2 otherwise.
- P2 (ii): (t − c_6)(t − u) = (t − 2u)(t + u − c_6) + u(2u − c_6).
- P2 (iii): Ω/Z_0 = −K̃/(15D(2u)t(t − 2u)), and (N1) follows because T_y(y) = 0.
- (N1) at u = 0.232706: 0.0019256·(−0.536405)/(−0.048383) = 0.021348, against (−0.0052105)(−1.179441)/0.267427 = 0.022980. Confirmed.

**T_y(n) [CHECKED].** I recomputed K̃ and T_y from D(n) at all four points: +0.0019256, −0.0052104, −0.0025515, −0.0063190.

## 3. Work

### 3.1 Lemma 118.1 (column 9 in frame (b0)) [PROOF]

**Setting.** D(1); pair {i, 11} with i ≤ 9 and w = c_11 = c_i ≠ 1; Δ_2 = δ_11ε with ε = e_11 − e_i; ρ = εA = a_11 − a_i with top 10; N_5 = span(ε, ρ) (116.1, 116.3); b_10 ≠ 0.

**The row Γ.** Let φ_2 = (t − c_10)(t − 1) and Γ = Δ_3 − (1 + c_10)Δ_2 + c_10Δ_1. Since Δ_1 = 0,

Γ(j) = Σ_l b_lφ_2(c_l)a_lj − b_j I(c_j), I(c) = ∫_c^1 φ_2 = −(1 − c)²(3h_10 − 2(1 − c))/6.

Γ ∈ N_5, so Γ = γε + λρ. Stages 10 and 12 drop out of the sum, because φ_2(c_10) = φ_2(1) = 0.

- **Column 11:** γ = Γ(11) = −b_11 I(w).
- **Column 10:** b_11φ_2(w)a_{11,10} − b_10I(c_10) = λa_{11,10}. With θ = b_11φ_2(w) − λ this is θa_{11,10} = b_10I(c_10) = −b_10h_10³/6 ≠ 0, so θ ≠ 0.
- **Column 9, i ≤ 8:** ε(9) = 0 and ρ(9) = a_{11,9}, so θa_{11,9} = b_9I(c_9).
- **Column 9, i = 9:** ε(9) = −1, so b_11φ_2(w)a_{11,9} − b_9I(w) = b_11I(w) + λa_{11,9}, that is θa_{11,9} = (b_9 + b_11)I(c_9).

In both cases θρ(9) = B_9I(c_9) and θρ(10) = B_10I(c_10), with B the class weights. ∎

### 3.2 Theorem 118A: (5N-r) is empty [PROOF + numbers]

**Setting (117, 3.5).** Z′ = {2, 3, 4, 6, 8}; c_5 = 2u; c_6 = c_7 = y; K̃(u, y) = 0; {c_9, c_10} = {n_1, n_2}; frame (b0) with i ∈ {1, 5, 7, 9}; B_0 ≠ 0.

**Reduction.**
- Av⁴ ∈ E_5 vanishes on stages ≤ 8, and ρ ∈ N_5 has top 10. So ρ(9)(Av⁴)_9 + ρ(10)(Av⁴)_10 = 0.
- By 117.1 (pin at the weighted stage 5), (Av⁴)_k = g(c_k)/(60D(2u)) with g = t(t − 2u)T_y(t).
- Lemma 118.1 turns this into (R9).
- B_9 and B_10 are weights of the unique six-node rule of degree 8 on {0, 2u, y, n_1, n_2, 1}.

**Numbers.** From Appendix 4's weights, which I matched to their nodes by the first moment:

| u | node n | B(n) | g(n) |
|---|---|---|---|
| 0.232706 | 0.156749 | 0.24992 | −9.3165e-5 |
| 0.232706 | 0.799785 | 0.29641 | −1.39343e-3 |
| 0.441617 | 0.118164 | 0.19021 | +2.3067e-4 |
| 0.441617 | 0.644171 | 0.27691 | +9.7313e-4 |

The four evaluations of (R9) are in the STATE. None vanishes: two have terms of equal sign, two have magnitude ratios 5.4 and 1.96. ∎

### 3.3 Lemma 118.2 (frame of (5-R)) [PROOF]

**Setting.** M = 0, m = 1, |Z′| = 5, b_1 = 1/25. W_4 is one-dimensional, spanned by w with w_i = K(c_i) on J′ and w_1 = 0, where K = 630D. D_4 = span(1_T, η, cη), and T contains no weighted stage.

**(a) Rigid description.**
- W_4 = span(η|_J, cη|_J). If η|_J = 0 then W_4 = 0. So η|_J = hw with h ≠ 0, and cη|_J = h′w.
- Then (c_i − h′/h)w_i = 0. So w sits on one node value ζ, and every other stage of J′ is at a root of D.
- K(1) = 5 and b_12 ≠ 0, so ζ = 1.
- b·d = 0 for the defect d behind w gives 5·(class weight at 1) = 0. So node 1 carries a second weighted stage k.
- The rule on {0} and the roots of D has degree 8, so it is the Radau rule: all four roots are occupied.
- J′ has six stages, so the Radau stages are simple and b_k = −b_12. Also η_k = η_12 = 5h ≠ 0, and η = 0 at the Radau stages.

**(b) Exactness.** Let W ∈ D_5.
- W∘η is a defect of degree 8, so b·(W∘η) = 0, that is 5h·b_12(W_12 − W_k) = 0. Hence W_k = W_12.
- b·(c^m W) = 0 for m ≤ 3 then reads Σ_Radau b_iξ_i^m W_i = 0. By Vandermonde, W_i = 0.

So every V ∈ E_5 equals its interpretation at the Radau stages, and so does c^jV. Also e_12 − e_k ∈ N_5.

**(c) Position.**
- v³ = π(c) − (π(x)/τ_2)τ vanishes on stages ≤ 4 and on T. By 27A, stage 5 lies in T or has c_5 = 2u. So v³ vanishes on stages ≤ 5.
- Then Av³ vanishes on stages ≤ 6 and A²v³ ∈ E_5 on stages ≤ 7.
- At a Radau stage, A²v³ = J_3(ξ) = ξ³(3ξ² − 15uξ + 20u²)/60. The quadratic has discriminant −15u² < 0, so J_3(ξ) ≠ 0.
- Hence no Radau stage is ≤ 7. The five weighted stages of 5..11 are k and four Radau stages, so **the Radau stages are 8, 9, 10, 11**, and k ∈ {5, 6, 7}. ∎

### 3.4 Theorem 118B: (5-R) is empty [PROOF]

**Moments.** Δ_2 ∈ N_6 and Δ_2(12) = 0. Write δ_i = Δ_2(i) for i = 8..11. Then δ_11 = b_11(1 − c_11)²/2 ≠ 0. For V ∈ E_6 vanishing on stages ≤ 7, Σ_{i=8}^{11} δ_iV_i = 0.

**Test vectors.** Let α = (Av³)_7, a = (c − c_6)v³ and a_7 = (c_7 − c_6)v³_7. These vanish on stages ≤ 7, with the following values at the Radau nodes (118.2(b)):

| Vector | Value | Multiples allowed |
|---|---|---|
| A²v³ | J_3 | P_1 |
| Aa | (t − c_6)Z_0 − J_3 | P_1 |
| (c − c_7)Av³ | (t − c_7)Z_0 | P_1 |
| αa − a_7Av³ | α(t − c_6)π − a_7Z_0 | P_2 |

So δ is orthogonal, on the four roots of D, to J_3P_1, (t − c_6)Z_0P_1, (t − c_7)Z_0P_1 and [α(t − c_6)π − a_7Z_0]P_2. Write dd3 for the third divided difference over the roots of D. Then dd3[1/(t − a)] = −1/D(a) and dd3[1/(t − a)²] = D′(a)/D(a)².

**Case A: δ ⊥ Z_0P_2.** This holds if c_6 ≠ c_7. It also holds if α = 0, since then Av³·P_2(c) vanishes on stages ≤ 7.
- *2u a root of D.* Z_0P_2 gives all functions on the other three nodes. So δ sits at the node 2u, and δ·J_3 = 0 gives J_3(2u) = 4u⁵/15 = 0. Contradiction.
- *2u not a root.* Then δ_iZ_0(ξ_i) = κ/D′(ξ_i) with κ ≠ 0, and dd3[J_3/Z_0] = dd3[tJ_3/Z_0] = 0. Now J_3/Z_0 = N(t)/(15(t − 2u)²) with N = t(3t² − 15ut + 20u²), N(2u) = 4u³, N′(2u) = −4u², (tN)(2u) = 8u⁴, (tN)′(2u) = −4u³. So

  dd3[J_3/Z_0] = 4u²[D(2u) + uD′(2u)]/(15D(2u)²), dd3[tJ_3/Z_0] = 4u³[D(2u) + 2uD′(2u)]/(15D(2u)²).

  Both vanish only if D′(2u) = 0 and D(2u) = 0. Contradiction.

**Case B: c_6 = c_7 = λ and α ≠ 0.** Then a_7 = 0 and δ ⊥ (t − λ)πP_2, (t − λ)Z_0, J_3P_1. Let S be the set of roots of D in {λ, u, 2u}.
- *S = ∅.* Then δ_i(ξ_i − λ)π(ξ_i) = κ/D′(ξ_i) with κ ≠ 0, and dd3[Z_0/π] = 0. But Z_0/π = (t − u)/4 − u²/(4(t − u)), so dd3 = u²/(4D(u)) ≠ 0. Contradiction.
- *S ≠ ∅.* (t − λ)πP_2 gives all functions off S, so δ sits on S. On S, (t − λ)Z_0 vanishes at λ and 2u and is nonzero at a node u ≠ λ. So δ sits on at most two nodes. J_3P_1 gives all functions on two nodes, since J_3 ≠ 0 there. So δ = 0. Contradiction.

Every case contradicts δ_11 ≠ 0. ∎

**Remark.** The proof uses D(1) only through Δ_2(12) = 0 and δ_11 ≠ 0, and 27A only for v³_5 = 0.

## 4. Computations to run

### Script DR (session 118)

**Purpose.**
- A1–A2 (exact): the integral I(c) of 118.1 and the weighted value of Av⁴.
- B1–B4 (exact): the identities of 118B.
- E1 (exact): P_12 recomputed.
- N (60 digits): the six-node weights and test (R9), in both orders, at every real root of P_12.

```python
import sympy as sp
import mpmath as mpm
mpm.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
u, y, t, s, a, c9, c10, x1, x2, x3, x4 = sp.symbols('u y t s a c9 c10 x1 x2 x3 x4')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi3 = t*(t - u)*(t - 2*u)
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
D2 = D(2*u)
K = sp.expand(8*u**4*D(t) - D2*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
I9 = sp.integrate((s - c10)*(s - 1), (s, c9, 1))
lin = (1 - c9**3)/3 - (1 + c10)*(1 - c9**2)/2 + c10*(1 - c9)
out("A1 int_c^1 (t-c10)(t-1) = -(1-c)^2 (3h10 - 2(1-c))/6 = the Delta_3, Delta_2, Delta_1 combination",
    sp.expand(I9 + (1 - c9)**2*(3*(1 - c10) - 2*(1 - c9))/6) == 0 and sp.expand(I9 - lin) == 0)
p4 = sp.integrate((s - y)*pi3.subs(t, s), (s, 0, t))
val = sp.expand(120*u*D2*p4 - 60*p4.subs(t, 2*u)*t*D(t))
out("A2 A v4 pinned at 2u equals t(t-2u)T_y(t)/(60 D(2u))",
    sp.expand(val - 2*u*t*(t - 2*u)*(Kt + 15*D2*t*(t - 2*u)*(t - y))) == 0)
out("B1 3t^2 - 15ut + 20u^2 has discriminant -15u^2; J_3(2u) = 4u^5/15",
    sp.expand(sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) + 15*u**2) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
xs = [x1, x2, x3, x4]
Pa = sp.prod([xk - a for xk in xs])
def dd3(f):
    return sum(f.subs(t, xs[k])/sp.prod([xs[k] - xs[j] for j in range(4) if j != k]) for k in range(4))
e1 = sp.expand(sp.numer(sp.together(dd3(1/(t - a)) + 1/Pa)))
e2 = sp.expand(sp.numer(sp.together(dd3(1/(t - a)**2) - sp.diff(-1/Pa, a))))
out("B2 dd3[1/(t-a)] = -1/prod(x_k - a), dd3[1/(t-a)^2] = d/da of it", e1 == 0 and e2 == 0)
N = t*(3*t**2 - 15*u*t + 20*u**2)
Dp2 = sp.diff(D(t), t).subs(t, 2*u)
okB3 = (sp.cancel(J3/Z0 - N/(15*(t - 2*u)**2)) == 0 and sp.expand(N.subs(t, 2*u) - 4*u**3) == 0
        and sp.expand(sp.diff(N, t).subs(t, 2*u) + 4*u**2) == 0
        and sp.expand((t*N).subs(t, 2*u) - 8*u**4) == 0
        and sp.expand(sp.diff(t*N, t).subs(t, 2*u) + 4*u**3) == 0)
gB = sp.gcd(sp.Poly(sp.expand(126*(D2 + u*Dp2)), u), sp.Poly(sp.expand(126*(D2 + 2*u*Dp2)), u))
print("   gcd(D(2u) + u D'(2u), D(2u) + 2u D'(2u)) has degree", gB.degree(), flush=True)
out("B3 J_3/Z_0 = N/(15(t-2u)^2) with its Taylor data; the two conditions of Case A have no common root",
    okB3 and gB.degree() == 0)
out("B4 Z_0/pi = (t-u)/4 - u^2/(4(t-u))", sp.cancel(Z0/pi3 - (t - u)/4 + u**2/(4*(t - u))) == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
fl = sp.factor_list(sp.numer(sp.together(sp.resultant(G, sp.expand(Kt.subs(t, y)), y))))
D2n = sp.Poly(126*D2, u); cands = []
for f, m in fl[1]:
    fp = sp.Poly(f, u)
    excl = D2n.rem(fp).is_zero or (fp.degree() == 1 and fp.eval(0) == 0)
    print("   factor of degree %d, multiplicity %d%s" % (fp.degree(), m, " (excluded)" if excl else ""),
          flush=True)
    if not excl: cands.append(fp)
out("E1 Res_y(G, K~) has exactly one non-excluded factor, of degree 12 (P_12)",
    len(cands) == 1 and cands[0].degree() == 12)
Gc = [sp.lambdify(u, sp.Poly(G, y).coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Kf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(u, D2, 'mpmath')
tiny = mpm.mpf(10)**(-40); nconf = 0; okW = okR = True
ns = lambda z: mpm.nstr(z, 10)
for fp in cands:
    for r in sp.real_roots(fp):
        u0 = mpm.mpf(str(sp.N(r, 68)))
        ys = mpm.polyroots([g(u0) for g in Gc], maxsteps=2000, extraprec=600)
        ys = sorted(ys, key=lambda z: abs(Kf(u0, z)))
        if abs(Kf(u0, ys[0])) > tiny or any(abs(mpm.im(z)) > tiny for z in ys):
            print(" u = %s: no real configuration (complex twin or no common root)" % ns(u0), flush=True)
            continue
        y0 = mpm.re(ys[0]); n1, n2 = sorted(mpm.re(z) for z in ys[1:]); nconf += 1
        nodes = [mpm.mpf(0), 2*u0, y0, n1, n2, mpm.mpf(1)]
        V = mpm.matrix(6, 6); rhs = mpm.matrix(6, 1)
        for m in range(6):
            rhs[m] = mpm.mpf(1)/(m + 1)
            for j in range(6): V[m, j] = nodes[j]**m
        B = mpm.lu_solve(V, rhs)
        dfc = max(abs(sum(B[j]*nodes[j]**m for j in range(6)) - mpm.mpf(1)/(m + 1)) for m in (6, 7, 8))
        okW = okW and dfc < tiny
        print(" u = %s, y = %s, twins %s, %s; weights there %s, %s; degree-8 defect %s" % (ns(u0),
              ns(y0), ns(n1), ns(n2), ns(B[3]), ns(B[4]), mpm.nstr(dfc, 3)), flush=True)
        T = lambda n: Kf(u0, n) + 15*Df(u0)*n*(n - 2*u0)*(n - y0)
        g = lambda n: n*(n - 2*u0)*T(n)
        for (i9, i10) in ((3, 4), (4, 3)):
            h9 = 1 - nodes[i9]; h10 = 1 - nodes[i10]
            L = B[i9]*h9**2*(3*h10 - 2*h9)*g(nodes[i9]); Rr = B[i10]*h10**3*g(nodes[i10])
            print("   (c9, c10) = (%s, %s): (R9) terms %s and %s, sum %s" % (ns(nodes[i9]),
                  ns(nodes[i10]), ns(L), ns(Rr), ns(L + Rr)), flush=True)
            okR = okR and abs(L + Rr) > mpm.mpf(10)**(-9)*(abs(L) + abs(Rr))
out("N0 the six-node rule on 0, 2u, y, n1, n2, 1 has degree 8 at each real configuration (60 digits)",
    okW and nconf > 0)
out("N1 test (R9) fails in both orders at every real configuration (%d found; 60 digits)" % nconf, okR)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5): A1-A2, B1-B4 and E1 are exact; N0-N1 are 60-digit "
      "numbers at every real root of P_12. With all PASS: the residual (5N-r) (order P1, g = 8, frame "
      "(b0), any i in {1,5,7,9}) is empty, given Lemma 118.1 and the frame of 116.3; the identities "
      "used in Theorem 118B (piece (5-R)) hold. Hand values to compare, (R9) terms: +1.798e-5, -3.31e-6 "
      "and -3.525e-5, -1.396e-5 at u = 0.232706; -2.375e-5, +1.214e-5 and +6.598e-5, +3.009e-5 at "
      "u = 0.441617. Not tested: the frame arguments (116.3, 118.2), the use of 27A, and the proof of "
      "118B itself, which are on paper.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 FAIL:** Lemma 118.1's ratio is wrong, and (R9) with it.
- **A2 FAIL:** the function g is wrong. This would also hit session 117's T_y endings.
- **B1–B4 FAIL:** the corresponding step of Theorem 118B is wrong. B3's gcd of degree > 0 would reopen Case A at its roots.
- **E1 FAIL:** the candidate list differs from Appendix 4 §6; read the printed factors.
- **N0 FAIL:** a real root of P_12 does not carry a degree-8 rule; check the twin assignment.
- **N1 FAIL:** (R9) holds for some order at a node set. Then (5N-r) is a candidate structure there and item 10 of the brief applies. The next tests would be column 8 and the equation for c_8 of 117's 3.5.

ALL PASS confirms the identities and the numbers only. The frames and the argument of 118B stay on paper.

**Expected time.** Under 30 seconds: one resultant with its factorisation, two symbolic divided differences in five variables, and 70-digit root polishing.


---

<!-- session 119, 2026-12-17 03:47, 15 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DR was given to me. Session 118 is refereed and stands, with one harmless slip. New: first work on leaf L-α3Z, sub-leaf M = 0, **|Z′| = 4 with dim W_4 = 1**. It is framed from scratch and cut into three frames A, B, C. Frame A is reduced by proof to the pair-type shape that sessions 116 and 117 treated for |Z′| = 5. Nothing is closed, and there is no candidate.

**Established this session.**
- **R [CHECKED].** 118.1 (the row Γ, columns 11, 10, 9, for i ≤ 8 and i = 9), 118A (two of the eight hand terms recomputed), 118.2(a),(b), and 118B (Cases A and B, both divided-difference formulas).
- **[ERROR, harmless] in 118.2(c).** "k ∈ {5, 6, 7}" rests on 49C, which needs W_4 = 0. In (5-R) one of the stages 3, 4 may be weighted, and then it is k. The correct statement is k ≤ 7. "The Radau stages are exactly 8..11" and Theorem 118B are unaffected.
- **Lemma 119.1 (frame) [PROOF, given D_4 = span(1_T, η, cη) of dimension 3 and the (α3) data].** Let H be the weighted stages with η ≠ 0.
  - H sits on one node ζ, |H| ≥ 2, Σ_H b_iη_i = Σ_H b_iη_i² = 0, and μ = b∘η ∈ N_5.
  - b_3b_4 = 0.
  - The rows of N_4 that vanish on Z′ form a 2-dimensional space containing κ_4 and μ. This re-proves 49.1 in the equality case.
  - If 12 ∉ H: dim N_5 ≤ 2; and if dim N_5 = 2, then E_5 = P_5(c) ⊕ span(1_T, η, cη, c²η).
- **Theorem 119A (Frame A: 11 ∉ H and 12 ∉ H) [PROOF, given 119.1, the merge lemma 116.2 and Butcher's bound].**
  - (i) w = c_11 ≠ 1.
  - (ii) N_5 = span(Δ_2, μ), (c − w)Δ_2 = β′μ and Δ_2A = βμ.
  - (iii) Δ_2 = Δ′ + γμ, where Δ′ is a zero-sum row on node w that is nonzero at some zero-weight stage e.
  - (iv) The weighted stages off H (the set S) sit on distinct nonzero nodes.
  - (v) **Stage 10 lies in H**, so ζ = c_10.
  - (vi) |H| is 2 or 3. If |H| = 2, H is a cancelling pair {k, 10} with e_10 − e_k ∈ N_5. If |H| = 3, the η-values are distinct, B_H ≠ 0 and ζ ∉ c(S).
  - (vii) N_4^0 = span(Δ_2, μ, σ) with top(σ) ≤ 9.
  - (viii) If ζ ≠ w: (1 − ζ)² = 2η_10(γ + 2β/(1 − w)). A single carrier e is a zero-weight twin of stage 11 on E_5.
- **Proposition 119.3 (Frame B: 11 ∈ H, 12 ∉ H) [PROOF].** With Δ″ = Δ_2 − γμ and Δ″(11) = 0, one of two things holds:
  - Δ_2 = γμ sits on H; or
  - N_5 = span(μ, Δ″), where Δ″ is a zero-sum row on one node with top ≤ 10 and a zero-weight carrier, and Δ_2A ∈ span(Δ″).

**Sub-leaf |Z′| = 4, dim W_4 = 1.**

| Frame | Status |
|---|---|
| A (11, 12 ∉ H) | reduced: 10 ∈ H, pair-type frame (119A); stage orders open |
| B (11 ∈ H, 12 ∉ H) | framed (119.3); open |
| C (12 ∈ H, so ζ = 1) | open, not framed; contains the Radau exception b_1 = 1/25 |

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2,e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1,2}: all but (Z12-R2) main, κ = 0 | empty | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| **\|Z′\| = 4 with dim W_4 = 1** | **open: frames A (reduced), B (framed), C** | **119.1, 119A, 119.3** |
| \|Z′\| = 5 | empty: proof; numbers at the two node sets (DQ, DR pending) | 113.1–118B |
| \|Z′\| = 6 | empty: proof; numbers at the node sets for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on, not visible to me.**
- The (α3) data: τ ∝ 1_T; D_4 = span(1_T, η, cη) of dimension 3 (13A, 24A, 27A); c_3 = u ≠ 0; c_4 = 2u; 3, 4 ∉ T; η_3η_4 ≠ 0.
- The merge lemma 116.2 (refereed in 117; DP pending).
- Butcher's bound.
- The fact that no five-node rule of degree 8 contains both 0 and 1 (BL).

I do not use 27A's statement on stage 5, 31.1, 49A, 49C or 31A; their uses are re-proved in 119.1.

**Agenda.**
- R: settled through session 118. 119.1, 119A and 119.3 are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 and |Z′| = 5 settled (numbers pending); |Z′| = 4 with dim W_4 = 1 in progress; M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: session 102's synthesis with this table. Interim short form in session 120.

**Plan** (about 13 sessions left). The open leaves cannot all be closed in this run; the synthesis must say so.
- 120: Frame A, stage orders; interim G.
- 121: Frame B.
- 122: Frame C.
- 123–124: M = 1 with m = 1.
- 125–127: counts and reductions for L-L2, L-K, L-M1m3.
- 128–129: F and H.
- 130–131: G in full.

**Where session 120 should start.**
1. Referee 119.1(b),(d) and 119A(iv),(v). Check hardest: "P_5(c) ∩ G = 0 when 12 ∉ H", and the step in (v) that uses (iv).
2. Frame A, stage orders. The weighted stages among 3..9 are four: |H| − 1 from H and 5 − |H| from S. Tools:
   - **(T1)** At S-stages E_4 is exact, and V ∈ E_5 equals p(c) + n·cD(c).
   - **(T2)** If v³ vanishes below a stage i ∈ S, then c_i = 2u; so at most one such stage exists. At i ∈ H: Z_0(ζ) + α_1(ζ − 2u)η_i = 0.
   - **(T3)** If ζ ≠ w and V ∈ E_5 vanishes on the zero-weight stages at node w, then V_11 = 0.
   - **(T4)** The Δ_2-moments (107.1) with Δ_2 on node w and H, and σ on stages ≤ 9.

   For |H| = 2 this is the frame "pair {k, 10}" of 116.3 with one more weighted stage. Run 117A's argument: test vectors Av³, A²v³, A((c − c_6)v³), Av⁴.

```json
{"session": 119, "item": "R+E",
 "verdict": "Session 118 refereed, stands (118.1, 118A, 118.2, 118B re-derived); one harmless slip: in (5-R) the node-1 partner k of stage 12 is only known to be <= 7 (49C needs W_4 = 0), the Radau stages are still 8..11. New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1 (first work): framed from scratch, not closed. Lemma 119.1: H = weighted stages with eta != 0 sits on one node zeta, |H| >= 2, sum_H b eta = sum_H b eta^2 = 0, mu = b*eta in N_5, b_3 b_4 = 0; rows of N_4 vanishing on Z' = span(kappa_4, mu) (49.1 re-proved in its equality case); off T, A v3 = Z_0(c) + alpha_1 (c-2u) eta with alpha_1 = u^3/(4 eta_3), so the first stage f off T with node outside {0,u,2u} has eta_f != 0 (no 27A, 31.1 needed); if 12 not in H then dim N_5 <= 2, and if dim N_5 = 2 then E_5 = P_5(c) + span(1_T, eta, c eta, c^2 eta) (no 31A, 49A). Three frames: A (11, 12 not in H), B (11 in H, 12 not in H), C (12 in H, zeta = 1). Theorem 119A (Frame A, proof, given the merge lemma 116.2 and Butcher's bound): w = c_11 != 1; N_5 = span(Delta_2, mu), (c-w)Delta_2 = beta' mu, Delta_2 A = beta mu; Delta_2 = Delta' + gamma mu with Delta' a zero-sum row on node w having a zero-weight carrier e; the weighted stages off H sit on distinct nonzero nodes; stage 10 lies in H (zeta = c_10); |H| = 2 (cancelling pair {k,10}, e_10 - e_k in N_5) or |H| = 3 (three distinct eta-values, class weight nonzero, zeta off the other weighted nodes); N_4^0 = span(Delta_2, mu, sigma) with top(sigma) <= 9; for zeta != w: (1-zeta)^2 = 2 eta_10 (gamma + 2 beta/(1-w)), and a single carrier e is a zero-weight twin of stage 11 on E_5. Proposition 119.3 (Frame B): Delta_2 = gamma mu on H, or N_5 = span(mu, Delta'') with Delta'' a zero-sum single-node row with top <= 10 and a zero-weight carrier. Frame A with |H| = 2 is the pair-{k,10} frame of 116.3 with one more weighted stage; its stage orders, Frame B and Frame C are open. Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4. Script DS checks the D(1) column formulas on exact random tableaux, the low-row identities and the dimension counts on a synthetic model. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 118 (one harmless slip in 118.2(c)); 119.1, 119A, 119.3 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 and |Z'| = 5 empty (proof; numbers at the two node sets, DF, DH-DL, DQ, DR pending); |Z'| = 4 with dim W_4 = 1 framed (Frame A reduced, B framed, C open); (Z12-R2) main kappa = 0 awaits DE A4; open: M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "session 102's synthesis with this session's master table; interim short form due in session 120", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: |Z'| = 4 with dim W_4 = 1, Frame A stage orders with tools (T1)-(T4), then Frames B and C; interim G in session 120",
 "all_settled": false}
```

## 2. Check of the previous session

**118.1 [CHECKED].**
- Γ = Δ_3 − (1 + c_10)Δ_2 + c_10Δ_1 has entries Σ_l b_lφ_2(c_l)a_lj − b_j∫_{c_j}^1φ_2 with φ_2 = (t − c_10)(t − 1), and Γ ∈ N_5.
- With s = 1 − t: I(c) = −h²(3h_10 − 2h)/6, where h = 1 − c.
- Column 11 gives γ = −b_11I(w). Column 10 gives θa_{11,10} = −b_10h_10³/6.
- Column 9 gives θa_{11,9} = b_9I(c_9) for i ≤ 8, since a_{i,9} = 0. For i = 9, ε(9) = −1 adds b_11I(w), giving (b_9 + b_11)I(w).

The ratio is as stated.

**118A [CHECKED].** The reduction holds: ρ ∈ N_5 has top 10 and Av⁴ vanishes on stages ≤ 8. I recomputed the first row of the table:
- h_9 = 0.843251, h_10 = 0.200215, 3h_10 − 2h_9 = −1.085857;
- first term 0.24992·0.711072·(−1.085857)·(−9.3165e-5) = +1.798e-5;
- second term 0.29641·0.0080258·(−1.39343e-3) = −3.315e-6.

**118.2 [CHECKED, with one slip].**
- (a) and (b) stand: W_k = W_12 comes from b·(W∘η) = 0, and then four moments on four simple Radau stages give W = 0 there.
- (c) **[ERROR, harmless]:** see the STATE. The count needs only "no Radau stage ≤ 7" and |J′| = 6, so the Radau stages are 8..11 wherever k is.

**118B [CHECKED].**
- The four test vectors vanish on stages ≤ 7 and have the stated Radau values. In particular ∫_0^t(s − c_6)π = (t − c_6)Z_0 − J_3.
- Case A: N(2u) = 4u³, N′(2u) = −4u², (tN)(2u) = 8u⁴, (tN)′(2u) = −4u³. The two divided differences are 4u²[D + uD′]/(15D²) and 4u³[D + 2uD′]/(15D²) at 2u. Both vanish only if D(2u) = 0.
- Case B: Z_0/π = (t − u)/4 − u²/(4(t − u)). For S ≠ ∅, δ ends on at most two nodes, where J_3P_1 separates.

## 3. Work

### 3.0 Setting and notation

**Leaf.** 12 stages, order 9, D(1), b_12 ≠ 0, M = 0, m = 1, |Z′| = 4, dim W_4 = 1.

**Cited.**
- τ is a multiple of 1_T, and T sits on the node x = c_2.
- D_4 = span(1_T, η, cη) has dimension 3, with η = A1_T.
- u = c_3 ≠ 0, c_4 = 2u, 3, 4 ∉ T, η_3η_4 ≠ 0.

**Notation.**
- J is the set of weighted stages, and J′ = J ∖ {1}. Here |J′| = 7.
- H = {i ∈ J : η_i ≠ 0}, and μ = b∘η.
- w = c_11.
- K = 630D and κ_4 = b∘K(c) − e_1.
- N_4^0 is the set of rows of N_4 that vanish at stage 12.
- π = t(t − u)(t − 2u), v³ = π(c) − (π(x)/τ_2)τ, and Z_0 = ∫_0^t π = t²(t − 2u)²/4.
- Δ_φ(j) = Σ_i b_iφ(c_i)a_ij − b_j∫_{c_j}^1 φ.

**Two facts used throughout.**
- T ⊂ Z′, because M = 0.
- b_11 ≠ 0. Otherwise D(1) gives a_{12,11} = 0, stage 11 is unused, and deleting it contradicts Butcher's bound.

### 3.1 Lemma 119.1 (frame) [PROOF]

**(a) The set H.**
- 1_T vanishes on J, so W_4 = span(η|_J, cη|_J). It has dimension 1, so η|_J ≠ 0 and cη|_J = ζη|_J. Hence H sits on one node ζ.
- b·η = 0 (degree 3) and b·(η∘η) = 0 (degree 6) give Σ_H b_iη_i = Σ_H b_iη_i² = 0. So |H| ≥ 2.
- For V ∈ E_5, η∘V is a defect of degree ≤ 8. So μ ∈ N_5.
- η_3η_4 ≠ 0 and u ≠ 2u, so stages 3 and 4 are not both weighted.
- If |H| = 2, then b_k = −b_k′ and η_k = η_k′.
- If |H| = 3, the η-values are all equal (then Σ_H b = 0) or pairwise distinct. Exactly two equal would force b_iη_i(η_i − η_j) = 0. In the distinct case b_iη_i = κ/Π_{j≠i}(η_i − η_j) and Σ_H b_iη_i³ = κ ≠ 0.

**(b) Rows vanishing on Z′.**
- E_4 = P_4(c) + D_4. If p(c) ∈ D_4 with deg p ≤ 4, then ∫pt^k = 0 for k ≤ 4, so p = 0. Hence dim E_4 = 8 and dim N_4 = 4.
- κ_4 ∈ N_4. For V ∈ E_4 with interpretation p, b·(K(c)V) = ∫Kp = p(0) = V_1.
- The annihilator of N_4|_{Z′} in ℝ^{Z′} is E_4 ∩ ℝ^{Z′}. Let V = p(c) + d be supported on Z′. Then ∫pt^k = b·(c^kV) = 0 for k ≤ 4, so p = 0 and V ∈ D_4 vanishes on J. Such V form span(1_T, (c − ζ)η), of dimension 2. The second vector is nonzero at stage 3 or 4.
- So N_4|_{Z′} has rank 2, and **the rows of N_4 vanishing on Z′ form a 2-dimensional space** containing κ_4 and μ.
- If 12 ∉ H: κ_4(12) = 5b_12 ≠ 0 = μ(12). So that space is span(κ_4, μ), dim N_4^0 = 3, and the rows of N_4^0 vanishing on Z′ are span(μ).

**(c) Low rows.**
- Av³ − Z_0(c) ∈ D_4 and (Av³)_3 = (Av³)_4 = 0. Stage 4 gives the coefficient α_1(c − 2u), and stage 3 gives α_1 = u³/(4η_3) ≠ 0. So off T:

  Av³ = Z_0(c) + α_1(c − 2u)η.

- Let f be the first stage off T with c_f ∉ {0, u, 2u}. It exists, because the weighted stages need five node values. v³ vanishes below f, so (Av³)_f = 0. Since Z_0(c_f) ≠ 0, **η_f ≠ 0**.
- So η takes nonzero values off T on three nodes u, 2u, c_f, and G = span(1_T, η, cη, c²η) has dimension 4.
- If v³ vanishes below a weighted stage i ∉ H, then Z_0(c_i) = 0, so c_i ∈ {0, 2u}.

**(d) Level 5, when 12 ∉ H.**
- G ⊂ D_5. If r(c) ∈ G with deg r ≤ 5, then r(c) is a defect, so ∫rt^k = 0 for k ≤ 3 and r(0) = 0. Hence r = κ·tD.
- On J, r(c) is a multiple of η, so κc_iD(c_i) = 0 for weighted i ∉ H. Stage 12 gives κD(1) = 0, so κ = 0.
- The stages have at least six node values: five with nonzero class weight, and one of 0, 1 besides, since no five-node rule of degree 8 contains both.
- So F = P_5(c) ⊕ G ⊂ E_5 has dimension 10, and **dim N_5 ≤ 2**.
- If dim N_5 = 2, then E_5 = F and N_5 = Ann(F). So:
  - every V ∈ E_5 is p̃(c) + q(c)η + α1_T, with p̃ = p + n·tD;
  - if two stages i, j ∉ T have c_i = c_j and η_i = η_j, then e_i − e_j ∈ N_5.

**(e)** Two weighted stages off H at one node agree on E_4, so their difference lies in N_4. ∎

### 3.2 Theorem 119A (Frame A: 11 ∉ H and 12 ∉ H) [PROOF]

**(i) w ≠ 1.**
- Let w = 1. By 119.1(e), e_12 − e_11 ∈ N_4, so a_12 − a_11 kills E_3. D(1) at column 11 gives a_{12,11} = 0.
- If b_11 + b_12 ≠ 0, Lemma 116.2 (d = 3) merges the two stages into an 11-stage method of order 9. Contradiction.
- If b_11 + b_12 = 0, write J′ = {11, 12} ∪ H ∪ R with |R| = 5 − |H|. The nodes with nonzero class weight lie among 0, the nodes of R, and ζ (only if |H| ≥ 3). That is at most 1 + (5 − |H|) + [|H| ≥ 3] ≤ 4 < 5. Contradiction.

**(ii) N_5.**
- Δ_2(11) = b_11(1 − w)²/2 ≠ 0 = μ(11), so N_5 = span(Δ_2, μ) by 119.1(d).
- (c − w)Δ_2 and ν = Δ_2A lie in N_5 and vanish at stage 11. So (c − w)Δ_2 = β′μ and Δ_2A = βμ.

**(iii) Δ′ and its carrier.**
- If ζ ≠ w, put γ = β′/(ζ − w). If ζ = w, reading (c − w)Δ_2 = β′μ on H gives β′ = 0; put γ = 0.
- Then Δ′ = Δ_2 − γμ satisfies (c − w)Δ′ = 0, Δ′ ∈ N_5 ∩ N_4^0, Δ′·1 = 0 and Δ′(11) ≠ 0.
- Δ′ ∉ span(μ). So by 119.1(b), Δ′ is nonzero at some zero-weight stage e with c_e = w.

**(iv) The nodes of S = J′ ∖ H.**
- Let i ≠ j be stages of S ∪ {1} at one node. Then e_i − e_j ∈ N_5 by 119.1(d), so e_i − e_j = aΔ_2 + bμ.
- If 11 ∉ {i, j}, then a = 0 and μ would be supported off H. Contradiction.
- If 11 ∈ {i, j}, then a ≠ 0 and Δ_2 is supported on weighted stages, against (iii).

So S sits on distinct nonzero nodes.

**(v) 10 ∈ H.** The two column formulas are
- ν(10) = Δ_2(11)a_{11,10};
- Δ_2(10) = b_10(1 − c_10)²/2 − b_11(1 − w)a_{11,10} (D(1) at column 10).

Suppose 10 ∉ H. Then μ(10) = 0, so a_{11,10} = 0.
- If b_10 = 0, D(1) gives a_{12,10} = 0 and stage 10 is unused. Contradiction.
- If b_10 ≠ 0, then 10 ∈ S and Δ_2(10) = Δ′(10) = b_10(1 − c_10)²/2. By (iv), c_10 ≠ w, so Δ′(10) = 0 and c_10 = 1 = c_12. That contradicts (iv).

**(vi) |H| ≤ 3.**
- |H| ≥ 4: the nodes with nonzero class weight lie in {0, ζ} ∪ c(S) with |S| ≤ 3. That is at most five, and five would contain 0 and 1. Contradiction.
- |H| = 2: H = {k, 10} with b_k = −b_10 and η_k = η_10, so e_10 − e_k ∈ N_5. The quadrature nodes are c(S) (five nodes, containing w and 1), and 0 if b_1 ≠ 0. For b_1 = 0 they are the right-Radau nodes.
- |H| = 3: |S| = 4. If B_H = 0 or ζ ∈ c(S), at most five nodes {0} ∪ c(S) remain, containing 0 and 1. So B_H ≠ 0 and ζ ∉ c(S). By 119.1(a) the three η-values are distinct and Σ_H b_iη_i³ ≠ 0.

**(vii) N_4^0.**
- Evaluation at stages (11, 10) maps N_4^0 onto ℝ²: Δ_2 goes to (≠ 0, ·) and μ to (0, b_10η_10).
- So the rows with top ≤ 9 form a line span(σ), and N_4^0 = span(Δ_2, μ, σ).
- σ|_{Z′} is independent of Δ_2|_{Z′}, because the rank on Z′ is 2.
- μA lies in span(σ). So does Δ_φ for every cubic φ with Δ_φ(10) = Δ_φ(11) = 0.

**(viii) The case ζ ≠ w.**
- Δ′(10) = 0, so Δ_2(10) = γb_10η_10. With ν(10) = βb_10η_10 and the two formulas of (v):

  (1 − ζ)² = 2η_10(γ + 2β/(1 − w)).

- η∘η ∈ E_6, so Σ_{c_e = w, b_e = 0} Δ′(e)η_e² + γΣ_H b_iη_i³ = 0.
- If the carrier e is the only zero-weight stage at node w, then:
  - Δ′ = Δ′(11)(e_11 − e_e);
  - η_e = 0 and e ∉ T, from Δ′·η = Δ′·1_T = 0;
  - **stage e agrees with stage 11 on E_5**, and a_11 − a_e ∈ N_4;
  - γΣ_H b_iη_i³ = 0, so γ = 0 when |H| = 3. ∎

**Remark 119.4.** For |H| = 2 with a single carrier, Frame A is the frame "pair {i, 10}" of 116.3: N_5 = span(Δ_2, ε), ν = βε, and Δ_2 is a zero-sum row on node w with a zero-weight carrier, plus a multiple of ε. The differences are η_k = η_10 ≠ 0 at the pair and one more weighted stage. Session 117's tests used W_4 = 0 only through exactness on weighted stages; here that holds on S ((T1) in the STATE). So 117A's argument should carry over, order by order **[CONJECTURE]**.

### 3.3 Proposition 119.3 (Frame B: 11 ∈ H, 12 ∉ H) [PROOF]

Here ζ = w and μ(11) ≠ 0. Put γ = Δ_2(11)/μ(11) and Δ″ = Δ_2 − γμ. Then Δ″ ∈ N_5 ∩ N_4^0 and Δ″(11) = 0.
- If Δ″ = 0: Δ_2 = γμ sits on H, and w ≠ 1 because Δ_2 ≠ 0.
- If Δ″ ≠ 0:
  - N_5 = span(μ, Δ″) by 119.1(d), and its rows vanishing at stage 11 are span(Δ″).
  - (c − w)Δ″ = (c − w)Δ_2 is such a row, so Δ″ sits on one node λ, with zero sum and top ≤ 10.
  - Δ_2A ∈ span(Δ″).
  - Δ″ ∉ span(μ), so by 119.1(b) it has a zero-weight carrier at node λ. ∎

## 4. Computations to run

### Script DS (session 119)

**Purpose.**
- A1–A4 (exact): the low-row identities of 119.1(c), the relation of 119A(viii), and the three-value identity of 119.1(a).
- B (exact, random D(1) tableaux): the column formulas used in 119A(ii), (v) and in 3.3.
- C (exact, synthetic model of Frame A): the dimension counts of 119.1(b),(d).

```python
import sympy as sp, random
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
u, x, t, s, e = sp.symbols('u x t s e')
pi3 = t*(t - u)*(t - 2*u)
Z0 = sp.integrate(pi3.subs(t, s), (s, 0, t))
eta3 = u**2/(2*x); al1 = u**3/(4*eta3)
out("A1 Z_0 = t^2 (t-2u)^2/4; stage 3 gives alpha_1 = u^3/(4 eta_3); Z_0(2u) = 0",
    sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0 and sp.simplify(Z0.subs(t, u) - al1*u*eta3) == 0
    and Z0.subs(t, 2*u) == 0)
sol = sp.solve(Z0 + al1*(t - 2*u)*e, e)[0]
out("A2 (A v3)_i = 0 off T gives x*eta_i = c^2 - c^3/(2u) (T = {2})",
    sp.simplify(x*sol - (t**2 - t**3/(2*u))) == 0)
b10, b11, w, z, be, ga, h = sp.symbols('b10 b11 w zeta beta gamma eta10')
a1110 = be*b10*h/(b11*(1 - w)**2/2)
d2_10 = b10*(1 - z)**2/2 - b11*(1 - w)*a1110
out("A3 nu(10) = beta mu(10) and Delta_2(10) = gamma mu(10) give (1-zeta)^2 = 2 eta_10 (gamma + 2 beta/(1-w))",
    sp.simplify((d2_10 - ga*b10*h)*2/b10 - ((1 - z)**2 - 2*h*(ga + 2*be/(1 - w)))) == 0)
h1, h2, h3, k = sp.symbols('h1 h2 h3 k')
hs = [h1, h2, h3]
m = [k/sp.prod([hs[i] - hs[j] for j in range(3) if j != i]) for i in range(3)]
out("A4 three distinct eta-values: sum b eta = sum b eta^2 = 0 force sum b eta^3 = k",
    sp.simplify(sum(m)) == 0 and sp.simplify(sum(m[i]*hs[i] for i in range(3))) == 0
    and sp.simplify(sum(m[i]*hs[i]**2 for i in range(3)) - k) == 0)
def d1tab(n, seed):
    rng = random.Random(seed)
    rnd = lambda: R(rng.randint(-9, 9), rng.randint(1, 7))
    while True:
        A = sp.zeros(n, n)
        for i in range(1, n - 1):
            for j in range(i): A[i, j] = rnd()
        c = [sum(A[i, j] for j in range(n)) for i in range(n)]
        b = [rnd() for _ in range(n)]
        if 0 in b[1:]: continue
        b[0] = b[-1] - sum(b[j]*(1 - 2*c[j]) for j in range(1, n - 1))
        for j in range(n - 1):
            A[n-1, j] = (b[j]*(1 - c[j]) - sum(b[i]*A[i, j] for i in range(j + 1, n - 1)))/b[-1]
        c[-1] = sum(A[n-1, j] for j in range(n))
        return A, b, c
okB = True
for seed in (1, 2, 3, 4):
    n = 7; A, b, c = d1tab(n, seed)
    Dl = lambda r: [sum(b[i]*c[i]**(r-1)*A[i, j] for i in range(n)) - b[j]*(1 - c[j]**r)/r for j in range(n)]
    d1, d2 = Dl(1), Dl(2)
    nu = [sum(d2[i]*A[i, j] for i in range(n)) for j in range(n)]
    p, q, r_ = n - 2, n - 3, n - 4          # "stage 11", "stage 10", "stage 9"
    good = (c[-1] == 1 and all(v == 0 for v in d1) and d2[n-1] == 0
            and d2[p] == b[p]*(1 - c[p])**2/2
            and d2[q] == b[q]*(1 - c[q])**2/2 - b[p]*(1 - c[p])*A[p, q]
            and d2[r_] == b[q]*(c[q] - 1)*A[q, r_] + b[p]*(c[p] - 1)*A[p, r_] + b[r_]*(1 - c[r_])**2/2
            and nu[q] == d2[p]*A[p, q])
    print("   seed %d: D(1) tableau with c_s = 1, column formulas %s" % (seed, good), flush=True)
    okB = okB and good
out("B D(1): Delta_2 at the last three columns below s, and nu(s-2) = Delta_2(s-1) a_{s-1,s-2} (4 seeds)", okB)
okC = True
for seed in (11, 12, 13):
    rng = random.Random(seed)
    while True:
        v = [R(rng.randint(1, 40), rng.randint(41, 60)) for _ in range(6)]
        xx, uu, s1, s2, zz, ww = v
        if len({0, xx, uu, 2*uu, s1, s2, zz, ww, 1}) == 9: break
    c = [0, xx, uu, 2*uu, 2*uu, s1, zz, ww, s2, zz, ww, 1]   # H = {7,10}, Z' = {2,3,4,8}, e = 8
    hv = R(rng.randint(1, 9), 7)
    eta = [0, 0, R(rng.randint(1, 9), 5), R(rng.randint(1, 9), 3), 0, 0, hv, 0, 0, hv, 0, 0]
    oneT = [1 if i == 1 else 0 for i in range(12)]
    col = lambda f: [f(i) for i in range(12)]
    E4 = sp.Matrix([col(lambda i, kk=kk: c[i]**kk) for kk in range(5)]
                   + [oneT, eta, col(lambda i: c[i]*eta[i])]).T
    F = sp.Matrix([col(lambda i, kk=kk: c[i]**kk) for kk in range(6)]
                  + [oneT] + [col(lambda i, kk=kk: c[i]**kk*eta[i]) for kk in range(3)]).T
    N4 = E4.T.nullspace(); N5 = F.T.nullspace()
    rkZ = sp.Matrix([[r[i] for i in (1, 2, 3, 7)] for r in N4]).rank()
    tw = sp.zeros(12, 1); tw[7] = 1; tw[10] = -1
    pr = sp.zeros(12, 1); pr[9] = 1; pr[6] = -1
    good = (E4.rank() == 8 and len(N4) == 4 and rkZ == 2 and F.rank() == 10 and len(N5) == 2
            and (F.T*tw).is_zero_matrix and (F.T*pr).is_zero_matrix)
    print("   seed %d: dim N_4 = %d, rank on Z' = %d, dim F = %d, dim N_5 = %d, twin and pair rows in N_5: %s"
          % (seed, len(N4), rkZ, F.rank(), len(N5), good), flush=True)
    okC = okC and good
out("C synthetic Frame-A model: dim N_4 = 4 with rank 2 on Z', dim F = 10, N_5 = Ann(F) of dimension 2", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1): all checks are exact. They cover the "
      "identities of Lemma 119.1(c), the relation of 119A(viii), the D(1) column formulas of 119A(v), "
      "and the dimension counts of 119.1(b),(d) on a synthetic node/eta pattern (not on a method). "
      "Not tested: the frame arguments of 119A and 119.3, the merge lemma 116.2 (Script DP) and the "
      "node counts, which are on paper. This script closes no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 or A2 FAIL:** the formula Av³ = Z_0(c) + α_1(c − 2u)η is wrong. Then η_f ≠ 0 and tool (T2) fall.
- **A3 FAIL:** the relation of 119A(viii) is wrong. Nothing else depends on it.
- **A4 FAIL:** the claim Σ_H b_iη_i³ ≠ 0 for |H| = 3 is wrong.
- **B FAIL:** a column formula is wrong. That would break 119A(v), "10 ∈ H".
- **C FAIL:** the counts of 119.1(b),(d) fail on the model. Read the printed dimensions.

ALL PASS confirms the algebra only.

**Expected time.** Under 10 seconds.


---

<!-- session 120, 2026-12-17 04:03, 16 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DS was given to me. Session 119 is refereed and stands. New: in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, **Frame A with |H| = 2 is empty** (Theorem 120A). Every stage order ends in a contradiction or in the known ending (E): K̃(u, y) = 0 on two weighted nodes 2u, y, and T_y(n) = 0 at a third. (E) is excluded exactly for b_1 = 0 and by the hand values of sessions 109 and 117 for b_1 ≠ 0. No candidate.

**Established this session.**
- **R [CHECKED].** 119.1 (a) to (e), 119A (i) to (viii) and 119.3 re-derived; no error.
- **Lemma 120.1 (tools, Frame A, |H| = 2) [PROOF, given 119.1, 119A].** Write H = {k, 10}, S = J′ ∖ H and P = Z′ ∪ {k}.
  - (a) On S-stages a vector V ∈ E_5 with interpretation p equals p(c) + n·cD(c), and E_4 is exact there. D ≠ 0 at every S-node.
  - (b) V_k = V_10 for V ∈ E_5.
  - (c) **Principle (P):** if V ∈ E_5 vanishes on P, then V_11 = 0. This holds for ζ = w as well.
  - (d) An S-stage below which v³ vanishes sits at node 2u.
  - (e) Stages 5..9 are two P-stages and three S-stages.
- **Theorem 120A [PROOF of the reduction; the ending (E) rests on section 6 (exact, b_1 = 0) and on numbers (b_1 ≠ 0)].** Frame A with |H| = 2 is empty. With p_1 < p_2 the P-stages in 5..9:
  - p_1 = 5 and p_2 ≥ 7: contradiction.
  - p_1 = 6, and p_1 = 5 with p_2 = 6: (E).
- **Open in Frame A:** |H| = 3 only (3.3 gives the start).

**Interim synthesis G (short form).** Master table: 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A.

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 pending) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1, Frame A, \|H\| = 2 | **empty: proof; numbers at the two node sets (DT)** | 119.1, 119A, **120.1, 120A** |
| same, Frame A, \|H\| = 3; Frames B, C | open (B framed: 119.3) | 119A, 119.3 |
| \|Z′\| = 5 | empty: proof; numbers (DQ, DR pending) | 113.1–118B |
| \|Z′\| = 6 | empty: proof; numbers for b_1 ≠ 0 (DF, DH–DL pending) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**What non-existence under D(1) (so for c_12 = 1) still needs.**
1. |Z′| = 4 with dim W_4 = 1: Frame A with |H| = 3; Frames B and C.
2. M = 1 with m = 1 and z ≥ 2.
3. L-L2, L-K, L-M1m3.
4. The gcd of 105B (DE A4).
5. The pending scripts DC to DT. Where a leaf ends on "numbers at the two node sets" (T_y(n), j_3, j_4, (N1), (R9)), an exact certificate modulo P_12.
6. Fang's Theorem 2 (the rows M ≥ 2 with z ≤ 1, the pair structure) and strict growth, or proofs of them.
7. A reading of the hand proofs by someone else: nothing after session 62 has been read by a second model or a person.

**What c_12 ≠ 1 needs.** Everything: only Theorem D's row and the 58A rows are empty. Start from 58B and 59C, with the weaker squeeze at j = 4 (correction 8).

**Resting on, not visible to me.**
- The (α3) data: τ ∝ 1_T; D_4 = span(1_T, η, cη) of dimension 3; c_3 = u ≠ 0; c_4 = 2u; 3, 4 ∉ T; η_3η_4 ≠ 0.
- 27A: stage 5 sits at node 2u or lies in T.
- 103's level-set description of six-node rules.
- Appendix 4, section 6: P_12, and the gcd for right-Radau pairs.
- The hand values T_y(n) of sessions 109 and 117.

**Agenda.**
- R: settled through session 119. 120.1 and 120A are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6 and |Z′| = 5 settled (numbers pending); |Z′| = 4 with dim W_4 = 1 in progress; M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: interim issued here; full reissue in sessions 130 and 131.

**Plan** (about 12 sessions left).
- 121: Frame A with |H| = 3.
- 122: Frame B.
- 123: Frame C.
- 124–125: M = 1 with m = 1.
- 126–127: counts and reductions for L-L2, L-K, L-M1m3.
- 128: F.
- 129: H.
- 130–131: G in full.

**Where session 121 should start.**
1. Referee 120.1(c) and the four cases of 120A. Check hardest the uniformity of (P) when ζ = w, and the case p_1 = 6, p_2 = 7.
2. Frame A, |H| = 3: follow 3.3.

```json
{"session": 120, "item": "R+E+G",
 "verdict": "Session 119 refereed, stands (119.1, 119A, 119.3 re-derived, no error). Interim synthesis G issued (short form). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame A (11, 12 not in H) with |H| = 2 (H = {k,10} a cancelling pair): EMPTY (Theorem 120A; proof down to the ending (E); (E) exact for b_1 = 0, numbers at the two node sets for b_1 != 0). Lemma 120.1 (S = weighted stages off H, P = Z' + {k}): E_5-vectors are p(c) + n cD(c) on S; V_k = V_10 on E_5; principle (P): V in E_5 vanishing on P has V_11 = 0 (Delta_2 is supported on Z', H and stage 11; uniform in zeta = w or not); an S-stage below which v3 vanishes sits at 2u; stages 5..9 are two P-stages p_1 < p_2 and three S-stages in every zero-weight pattern (3, 4 always in P). Proof of 120A: p_1 = 5 with p_2 >= 7 gives two S-stages at 2u or Z_0(w) = 0 with w != 2u: contradiction; p_1 = 6 (stage 5 in S at 2u) or p_1 = 5, p_2 = 6 (then w = 2u by (P)): v3_6 != 0, the tests A^2 v3, A((c-c_6)v3), (c-c_7)Av3, Av4 on the first S-stage above and (via (P)) on stage 11 give (E): two S-nodes 2u, y with K~(u,y) = 0, c_6 = y, and T_y(n) = 0 at a third S-node n. (E) is impossible exactly for b_1 = 0 (section 6 gcd on right-Radau pairs) and for b_1 != 0 is one of the two node sets, where T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 (sessions 109, 117). No stage-order list, no carrier analysis. Open in |Z'| = 4, dim W_4 = 1: Frame A with |H| = 3, Frames B, C. Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4. Script DT checks the identities exactly, recomputes Res_y(G, K~), tests T_y(n) at every real root at 60 digits and gives the exact right-Radau certificate. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 119; 120.1, 120A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6 and |Z'| = 5 empty (proof; numbers pending); |Z'| = 4 with dim W_4 = 1: Frame A with |H| = 2 empty (120A; DT pending), Frame A with |H| = 3 and Frames B, C open; (Z12-R2) main kappa = 0 awaits DE A4; open: M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form issued in session 120 (STATE table and lists); full reissue due in sessions 130-131", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: |Z'| = 4 with dim W_4 = 1, Frame A with |H| = 3 (start from 3.3), then Frames B and C",
 "all_settled": false}
```

## 2. Check of the previous session

**119.1 [CHECKED].**
- (a) W_4 = span(η|_J, cη|_J) has dimension 1, so H sits on one node ζ. The conditions b·η = 0 and b·(η∘η) = 0 (degrees 3 and 6) give the two sums. μ ∈ N_5 because η∘V is a defect of degree ≤ 8 for V ∈ E_5.
- (b) dim E_4 = 8, so dim N_4 = 4. A vector of E_4 supported on Z′ is a defect vanishing on J, so it lies in span(1_T, (c − ζ)η), which has dimension 2. Hence the rank on Z′ is 2. Also ∫D = 1/630, so κ_4 ∈ N_4 and κ_4(12) = 5b_12.
- (c) Stage 4 gives the factor (c − 2u). Stage 3 gives u⁴/4 = α_1·u·η_3.
- (d) If r(c) ∈ G with deg r ≤ 5, then r = κ·tD, and stage 12 gives κ = 0. The six node values are needed only for dim P_5(c) = 6. Session 119 says this implicitly.
- (e) Immediate.

**119A [CHECKED].**
- (i) Merge with d = 3 (2d + 3 ≥ 8); the count for b_11 + b_12 = 0 gives at most four nodes.
- (ii) Δ_2(11) = b_11(1 − w)²/2.
- (iii) Correct as written.
- (iv) In the case {i, j} = {1, 11} the difference e_11 − e_1 vanishes on Z′, while Δ_2 does not. The argument covers it.
- (v) Both column formulas re-derived from D(1).
- (vi), (vii), (viii) Correct as written.

**119.3 [CHECKED].**

No error found. One remark for later use: for |H| = 2, Δ′(k) + Δ′(10) = 0 only when ζ ≠ w. Principle (P) below avoids this.

## 3. Work

### 3.0 Setting

Frame A of session 119, with |H| = 2: 12 stages, order 9, D(1), M = 0, m = 1, |Z′| = 4, dim W_4 = 1, 11 ∉ H, 12 ∉ H.

From 119A:
- H = {k, 10} with b_k = −b_10 and η_k = η_10 = h ≠ 0, at node ζ.
- S = J′ ∖ H is five stages on distinct nonzero nodes, with 11, 12 ∈ S.
- N_5 = span(Δ_2, μ) and E_5 = P_5(c) ⊕ span(1_T, η, cη, c²η).
- Δ_2 = Δ′ + γμ with (c − w)Δ′ = 0.

Notation:
- π = t(t − u)(t − 2u), and v³ = π(c) − π(x)1_T. So v³ is zero on T and equals π(c) off T.
- Z_0 = t²(t − 2u)²/4 and J_3 = ∫_0^t Z_0 = t³(3t² − 15ut + 20u²)/60.
- K(u, t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃(u, t).
- ν = 2u⁴/(15D(2u)) and Ω = J_3 − ν·tD = −tK(u, t)/(60D(2u)).
- T_λ(t) = K̃(u, t) + 15D(2u)·t(t − 2u)(t − λ).
- P = Z′ ∪ {k}.

v³ vanishes on stages ≤ 5: stages 1 to 4 by the nodes, and stage 5 by 27A (c_5 = 2u or 5 ∈ T).

### 3.1 Lemma 120.1 (tools) [PROOF]

**(a) S-values.** Let V ∈ E_5 have interpretation p.
- Write V = r(c) + g with g ∈ span(1_T, η, cη, c²η). Then (r − p)(c) is a defect of degree ≤ 5, so r − p = n·tD.
- So on S-stages V_i = p(c_i) + n·c_iD(c_i). For V ∈ E_4, n = 0.
- D ≠ 0 at every S-node:
  - b_1 ≠ 0: the interior S-nodes form a level set of φ = D(t)/D(1 − t) with b_12 = φ/(25φ − 5) ≠ 0 (103).
  - b_1 = 0: they are roots of D(1 − t), which shares no root with D.
  - Node 1: D(1) = 1/126.

**(b) Twin.** Stages k and 10 lie off T, with the same node and the same η. Every vector of E_5 takes equal values on them: V_k = V_10.

**(c) Principle (P).** Δ_2 is supported on Z′ ∪ H ∪ {11}.
- Δ′ sits on node w, where the only S-stage is 11.
- γμ sits on H, and Δ_2(12) = 0.
- If V ∈ E_5 vanishes on P, then V_10 = V_k = 0 by (b). So 0 = Δ_2·V = Δ_2(11)V_11, and Δ_2(11) ≠ 0.

No hypothesis on ζ against w is used.

**(d) Chain.** Off T, Av³ = Z_0(c) + α_1(c − 2u)η (119.1(c)). If v³ vanishes below an S-stage i, then 0 = (Av³)_i = Z_0(c_i). Since c_i ≠ 0, c_i = 2u. S-nodes are distinct, so at most one S-stage has this property.

**(e) Count.** Stages 3..9 are three stages of Z′, the stage k, and three S-stages. Stages 3 and 4 have η ≠ 0, so each is zero-weight or equal to k: both lie in P. So stages 5..9 contain exactly two P-stages p_1 < p_2 and three S-stages. This holds in all three patterns: {3, 4} ⊂ Z′, k = 3, or k = 4.

**(f) Pinned values.** Let V ∈ E_5 vanish at an S-stage at node 2u. On S:
- V = A²v³ gives Ω(c).
- V = A((c − λ)v³) gives (c − λ)Z_0(c) − Ω(c) = c(c − 2u)T_λ(c)/(60D(2u)).

The pin: J_3(2u) = 4u⁵/15 gives n = ∓ν. ∎

### 3.2 Theorem 120A [PROOF of the reduction]

**Statement.** In Frame A with |H| = 2, one of the cases below occurs. Each ends in a contradiction or in

**(E):** two different S-stages sit at nodes 2u and y with K̃(u, y) = 0, and T_y(n) = 0 at the node n of a third S-stage, n ≠ 1.

**Proof.** S-stages before p_1 have v³ vanishing below them, so by 120.1(d) there is at most one, at node 2u. Hence p_1 ∈ {5, 6}.

**Case (a): p_1 = 6.** Stage 5 ∈ S with c_5 = 2u, so w ≠ 2u. Every V ∈ E_5 vanishing at stage 5 is pinned.

*v³_6 ≠ 0.* Suppose v³_6 = 0. Then Av³ vanishes on stages ≤ 7.
- If 7 ∈ S, then c_7 = 2u = c_5. Contradiction.
- So p_2 = 7. Av³ vanishes on P, and (P) gives Z_0(w) = 0, so w ∈ {0, 2u}. Contradiction.

So stage 6 is off T, and λ = c_6 ∉ {0, u, 2u}.

*(a1) p_2 = 7.* Stages 8 and 9 are in S.
- (c − c_7)Av³ ∈ E_5 vanishes on stages ≤ 7 ⊇ P. By (P), (w − c_7)Z_0(w) = 0, so c_7 = w.
- A²v³ vanishes on stages ≤ 7. By (P) and the pin, Ω(w) = 0, so K̃(u, w) = 0. Put y = w.
- A((c − λ)v³) vanishes on stages ≤ 7. By (P), (w − λ)Z_0(w) − Ω(w) = 0, so λ = w.
- v⁴ = (c − w)v³ vanishes on stages ≤ 7, so (Av⁴)_8 = 0, which is T_w(c_8) = 0.

This is (E) with nodes 2u (stage 5), y = w (stage 11) and n = c_8.

*(a2) p_2 ∈ {8, 9}.* Stage 7 ∈ S.
- (A²v³)_7 = 0 gives Ω(c_7) = 0. Put y = c_7; then K̃(u, y) = 0.
- (A((c − λ)v³))_7 = 0 gives (y − λ)Z_0(y) = 0, so λ = y.
- v⁴ = (c − y)v³ vanishes on stages ≤ 7, and Av⁴ on stages ≤ 8.
- If p_2 = 9: stage 8 ∈ S and T_y(c_8) = 0.
- If p_2 = 8: Av⁴ vanishes on P, so (P) gives T_y(w) = 0. Here w ∉ {0, 2u}.

Both are (E).

**Case (b): p_1 = 5.**

*(b1) p_2 = 6.* Stages 7, 8, 9 are in S, and P lies in the stages ≤ 6.
- Av³ vanishes on stages ≤ 6. By (P), Z_0(w) = 0, so **w = 2u**.
- If v³_6 = 0, then (Av³)_7 = 0 gives c_7 = 2u = w. Contradiction. So λ = c_6 ∉ {0, u, 2u}.
- Every V ∈ E_5 vanishing on stages ≤ 7 vanishes at stage 11 by (P). So it is pinned at 2u.
- Stage 7 then gives Ω(c_7) = 0 (put y = c_7) and λ = y, as in (a2).
- Av⁴ vanishes on stages ≤ 8, and at stage 11. So T_y(c_8) = 0.

This is (E) with nodes 2u (stage 11), y (stage 7) and n = c_8.

*(b2) p_2 ≥ 7.* Stage 6 ∈ S, so c_6 = 2u and v³ vanishes on stages ≤ 6. Av³ vanishes on stages ≤ 7.
- If p_2 ≥ 8: stage 7 ∈ S and c_7 = 2u = c_6. Contradiction.
- If p_2 = 7: (P) gives Z_0(w) = 0, so w = 2u = c_6. Contradiction. ∎

**Corollary 120B (Frame A with |H| = 2 is empty) [PROOF for b_1 = 0, given section 6; NEEDS COMPUTATION for b_1 ≠ 0, Script DT].**

- **b_1 = 0.** The S-nodes are 1 and the four roots of q(t) = D(1 − t). So 2u and y are two different roots of q with K̃(u, y) = 0. That is impossible by the exact gcd of Appendix 4, section 6.
- **b_1 ≠ 0.** The interior S-nodes are 2u and its three twins (103), so K_3(y, 2u) = 0 and K̃(u, y) = 0. With D(2u) ≠ 0 these give the roots of P_12, that is the two node sets, with n another twin. There T_y(n) is
  - +0.0019256 and −0.0052105 at u = 0.232706 (n = 0.156749, 0.799785);
  - −0.0025515 and −0.0063191 at u = 0.441617 (n = 0.118164, 0.644171).

  These are the hand values of session 109, recomputed in session 117. None vanishes. Script DT repeats the test at 60 digits.

**Remark 120.2.** The proof does not use the position of k, the carriers of Δ′, or whether T = {2}. Session 119's plan of stage orders for |H| = 2 is not needed.

### 3.3 Frame A with |H| = 3: where to start [SKETCH]

H = {k, k′, 10}, S = {s_1, s_2, 11, 12}, ζ ∉ c(S) ∪ {0}, so ζ ≠ w.

What carries over:
- 120.1(a), (d) and (f).
- A stronger principle **(P′)**: Δ′ is supported on Z′ ∪ {11}, so V ∈ E_5 vanishing on Z′ has V_11 = 0. No condition at H is needed.

What changes:
- (b) is replaced by V_i = A_V + B_Vη_i on H, with three distinct η-values. Av³ vanishes at an H-stage only if η_i = E(ζ) = −ζ²(ζ − 2u)/(4α_1), or ζ = 2u.
- Stages 5..9 are three P-stages and two S-stages (P = Z′ ∪ {k, k′}), and again p_1 ∈ {5, 6}.

The ending (E) needs the three nodes c_{s_1}, c_{s_2}, w to be 2u, y, n, so both low S-stages must be reached.

Sub-case tried here: p_1 = 6, v³_6 = 0, P-stages 6, 7, 8, s_2 = 9. It ends in Z_0(w) = 0 or in (E). I did not write it out, so it is unproved.

The hard sub-cases: stage 9 ∈ Z′ above the range where the test vectors vanish. Then (P′) cannot be applied, and a new test is needed. Candidates:
- column 9 (a zero-weight stage 9 with Δ′(9) = 0 has a_{10,9} = a_{11,9} = a_{12,9} = 0 when ζ ∉ {w, 1}, so it is deletable);
- the relation of 119A(viii).

## 4. Computations to run

### Script DT (session 120)

**Purpose.**
- A1–A3 (exact): the identities of 120.1(f).
- B (exact elimination, then 60 digits): Res_y(G, K̃), its real roots with D(2u) ≠ 0, and T_y(n) at every real common root y and every other real twin n. This is the ending (E) for b_1 ≠ 0.
- C (exact): no two distinct roots of q(t) = D(1 − t) satisfy K̃ = 0. This is the ending (E) for b_1 = 0.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, s, lam, a = sp.symbols('u y t s lam a')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi3 = t*(t - u)*(t - 2*u)
Z0 = sp.integrate(pi3.subs(t, s), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq_, rem = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Kq_.as_expr()
out("A1 (t - 2u) divides K(u,t); Z_0 = t^2 (t-2u)^2/4; J_3(2u) = 4u^5/15",
    rem.is_zero and sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
nu = 2*u**4/(15*D(2*u))
Om = J3 - nu*t*D(t)
out("A2 Omega = J_3 - nu tD = -t K(u,t)/(60 D(2u)), and Omega(2u) = 0",
    sp.simplify(Om + t*K/(60*D(2*u))) == 0 and sp.simplify(Om.subs(t, 2*u)) == 0)
T = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
V4 = sp.integrate((s - lam)*pi3.subs(t, s), (s, 0, t)) + nu*t*D(t)
out("A3 pinned A((c-lam)v3) = (t-lam) Z_0 - Omega = t (t-2u) T_lam(t)/(60 D(2u))",
    sp.simplify(V4 - ((t - lam)*Z0 - Om)) == 0
    and sp.simplify(V4 - t*(t - 2*u)*T/(60*D(2*u))) == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
Ky = sp.expand(Kt.subs(t, y))
Res = sp.resultant(G, Ky, y)
facs = sp.factor_list(Res)[1]
print("   Res_y(G, K~): factor degrees in u (with multiplicity): %s"
      % [(sp.Poly(f, u).degree(), m) for f, m in facs], flush=True)
out("B0 Res_y(G, K~) is not identically zero", sp.expand(Res) != 0)
fD = sp.lambdify(t, D(t), 'mpmath')
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), T, 'mpmath')
fG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30)
tested, okN, sets = 0, True, 0
for f, m in facs:
    for r in sp.real_roots(sp.Poly(f, u)):
        uu = mp.mpf(str(sp.N(r, 70)))
        if abs(fD(2*uu)) < tiny:
            print("   u = %s: D(2u) = 0, excluded" % mp.nstr(uu, 12), flush=True); continue
        cs = [g(uu) for g in fG]
        if abs(cs[0]) < tiny:
            print("   u = %s: G(u,.) drops degree, skipped (inspect)" % mp.nstr(uu, 12), flush=True)
            okN = False; continue
        rts = mp.polyroots(cs, maxsteps=500, extraprec=400)
        real = [mp.re(z) for z in rts if abs(mp.im(z)) < tiny]
        common = [z for z in real if abs(fK(uu, z)) < tiny]
        if not common:
            print("   u = %s: no real common root y of G and K~" % mp.nstr(uu, 12), flush=True); continue
        sets += 1
        for yy in common:
            others = [n for n in real if abs(n - yy) > tiny]
            print("   u = %s, y = %s, other real twins: %s"
                  % (mp.nstr(uu, 15), mp.nstr(yy, 15), [mp.nstr(n, 12) for n in others]), flush=True)
            for n in others:
                val = fT(uu, n, yy); tested += 1
                print("      T_y(n) at n = %s: %s" % (mp.nstr(n, 12), mp.nstr(val, 12)), flush=True)
                okN = okN and abs(val) > mp.mpf(10)**(-8)
print("   real u with a real common root: %d; values T_y(n) tested: %d" % (sets, tested), flush=True)
out("B ending (E), b_1 != 0: T_y(n) != 0 at every real point (expected: 2 points, 4 values "
    "+0.0019256, -0.0052105, -0.0025515, -0.0063191)", okN and tested >= 1)
q = lambda z: D(1 - z)
dd = sp.expand(sp.cancel((q(y) - q(a))/(y - a)))
Kq = sp.expand(Kt.subs({u: a/2, t: y}, simultaneous=True))
r1 = sp.resultant(dd, Kq, y)
g = sp.gcd(sp.Poly(r1, a), sp.Poly(sp.expand(q(a)), a))
print("   gcd degree: %d" % g.degree(), flush=True)
out("C ending (E), b_1 = 0: no two distinct roots a = 2u, y of D(1-t) satisfy K~(u,y) = 0 (exact gcd = 1)",
    g.degree() == 0)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame A with |H| = 2): A1-A3, B0 and C "
      "are exact; B is exact elimination followed by 60-digit evaluation at every real root. With "
      "ALL PASS the ending (E) of Theorem 120A is excluded for b_1 = 0 (exact) and for b_1 != 0 "
      "(numbers). The case reduction of 120A itself (principle (P), the chain, the four cases) is "
      "on paper and is not tested here.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1–A3 FAIL:** a formula of 120.1(f) is wrong. Then the reduction to (E) must be redone.
- **B0 FAIL:** G and K̃ share a factor. Split the case, as in CQ and CR.
- **B FAIL, or a printed |T_y(n)| below 1e-8:** the ending (E) survives at that point. That point is then a candidate for Frame A with |H| = 2, with nodes 0, 2u, y, n, the fourth twin and 1, and c_6 = y. Follow item 10 of the brief.
- **B prints other than two points:** read the list. A real root of P_12 with complex twins is not admissible.
- **C FAIL:** the b_1 = 0 half of 120B is not certified.

ALL PASS confirms Corollary 120B, given Theorem 120A.

**Expected time.** Under 30 seconds.


---

<!-- session 121, 2026-12-17 04:20, 17 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DT was given to me. Session 120 is refereed and stands. New: in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, **Frame A with |H| = 3 is empty** (Theorem 121A), so Frame A is empty. Every stage pattern ends in a contradiction or in one of two endings on the weighted nodes, (E) or (E2). Both endings are excluded exactly for b_1 = 0 and by numbers at the two node sets for b_1 ≠ 0. No candidate.

**Established this session.**
- **R [CHECKED].** 120.1 (a) to (f), the four cases of 120A, and 120B.
- **Lemma 121.1 (tools, Frame A, |H| = 3) [PROOF, given 119.1, 119A, 27A].**
  - (a) Global form: every V ∈ E_5 is R(c) + g(c)∘η + g_0·1_T with R ∈ P_5, g ∈ P_2.
  - (b) (K2): if ζ ≠ 2u, Av³ vanishes at no more than one H-stage.
  - (c) Δ′ = Δ_2 − γμ sits on the zero-weight stages at node w and on stage 11. Principle (P′): V ∈ E_5 vanishing on Z′ has V_11 = 0. Carrier conditions: Δ′·1 = Δ′·η = Δ′·1_T = 0.
  - (d) Chain: the first stage f with v³_f ≠ 0 has 6 ≤ f ≤ 8, lies in P, and at most one S-stage lies below it, at node 2u.
  - (e) Pin: in three situations X(v³) = 0, and stage f + 1 either has (Av³)_{f+1} = 0, or sits at node λ = c_f with K̃(u, λ) = 0.
- **Theorem 121A [PROOF of the reduction; endings exact for b_1 = 0 (section 6), numbers for b_1 ≠ 0].** Frame A with |H| = 3 is empty. The 14 shapes (s_1, s_2, f) each end in a contradiction, in (E), or in (E2):
  - **(E):** 2u and y are interior weighted nodes with K̃(u, y) = 0, and T_y(n) = 0 at a third one;
  - **(E2):** u, 2u and y are interior weighted nodes with K̃(u, y) = 0.
- **G(u, u) is CD's sextic** [PROOF, coefficient by coefficient]. So (E2) for b_1 ≠ 0 is the gcd of 105B (DE A4), which Script DU recomputes.

**Master table (short form; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A (105.4); BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4; also DU A2) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1, Frame A, \|H\| = 2 | empty: proof; numbers (DT) | 119.1, 119A, 120.1, 120A |
| same, Frame A, \|H\| = 3 | **empty: proof; numbers (DT, DU)** | 119.1, 119A, **121.1, 121A** |
| same, Frames B, C | open (B framed: 119.3) | 119.3 |
| \|Z′\| = 5 | empty: proof; numbers (DQ, DR) | 113.1–118B |
| \|Z′\| = 6 | empty: proof; numbers for b_1 ≠ 0 (DF, DH–DL) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**What non-existence under D(1) still needs.**
1. |Z′| = 4 with dim W_4 = 1: Frames B and C.
2. M = 1 with m = 1 and z ≥ 2; L-L2, L-K, L-M1m3.
3. The pending scripts DC to DU, and exact certificates modulo P_12 for the tests at the two node sets (T_y(n), j_3, j_4, (N1), (R9)).
4. Fang's Theorem 2 and strict growth, or proofs of them.
5. A reading by someone else: nothing after session 62 has been read by a second model or a person.

**What c_12 ≠ 1 needs.** Everything beyond Theorem D's row and the 58A rows (58B, 59C, correction 8).

**Resting on, not visible to me.**
- The (α3) data, and 27A (stage 5 sits at node 2u or lies in T).
- 119.1 and 119A, refereed in session 120.
- 103: the level-set description of six-node rules.
- 105.1: the ladder.
- Appendix 4, section 6: P_12, and the gcd for right-Radau pairs.
- The hand values T_y(n) of sessions 109 and 117.
- DA's table of twins.

**Agenda.**
- R: settled through session 120. 121.1 and 121A are unread.
- A, B, C, D, D2: settled.
- E: items 2 to 5 settled. Item 6: |Z′| = 6, |Z′| = 5 and Frame A of |Z′| = 4 settled (numbers pending); Frames B, C open; M = 1 with m = 1 open. Item 7 open.
- F, H: unchanged.
- G: interim in session 120; full reissue in sessions 130 and 131.

**Plan** (about 11 sessions left).
- 122: Frame B.
- 123: Frame C.
- 124–125: M = 1 with m = 1.
- 126–127: L-L2, L-K, L-M1m3.
- 128: F.
- 129: H.
- 130–131: G in full.

**Where session 122 should start.**
1. Referee 121.1(e), especially the step Ω(λ) = 0 in branch (i), and the carrier step in shape β3. Check the shape list of 121A against Part B of Script DU.
2. Frame B (11 ∈ H, 12 ∉ H, ζ = w): 121.1(a), (b), (d) carry over, since they need only dim N_5 = 2 and 12 ∉ H. Replace Δ′ by the row Δ″ of 119.3; see 3.4.

```json
{"session": 121, "item": "R+E",
 "verdict": "Session 120 refereed, stands (120.1, 120A all four cases, 120B). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame A (11, 12 not in H) with |H| = 3 (H = {k,k',10} at node zeta, three distinct eta-values): EMPTY (Theorem 121A; proof down to two endings; endings exact for b_1 = 0, numbers at the two node sets for b_1 != 0), so Frame A is empty. Lemma 121.1: (a) global form: every V in E_5 is R(c) + g(c)*eta + g_0 1_T, R in P_5, g in P_2 (R = p + n tD for interpretation p); (b) (K2): if zeta != 2u, Av3 vanishes at no more than one H-stage; (c) Delta' = Delta_2 - gamma mu sits on zero-weight stages at node w and stage 11, so V in E_5 vanishing on Z' has V_11 = 0 (P'), and Delta'.1 = Delta'.eta = Delta'.1_T = 0 (carrier conditions); (d) chain: first stage f with v3_f != 0 has 6 <= f <= 8, lies in P = Z' + {k,k'}, at most one S-stage below it, at node 2u; (e) pin (an S-stage at 2u below f, or w = 2u with Z' in stages <= f, or 4, 5 in H): X(v3) = 0, and stage f+1 has (Av3)_{f+1} = 0 or sits at node lam = c_f with K~(u,lam) = 0. Proof of 121A: 14 shapes (s_1, s_2, f); each ends in a contradiction or in (E): 2u, y interior weighted nodes with K~(u,y) = 0 and T_y(n) = 0 at a third, or (E2): u, 2u, y interior weighted nodes with K~(u,y) = 0. b_1 = 0: both impossible exactly (section 6 gcd on right-Radau pairs). b_1 != 0: the two node sets; (E) fails by T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 (sessions 109, 117); (E2) fails because u is not a twin of 2u there (distances 0.0760, 0.0827 from DA's table); exact form gcd(P_12, G(u,u)) = 1 with G(u,u) = CD's sextic (identity checked by hand; this is 105B's gcd). Open in |Z'| = 4, dim W_4 = 1: Frames B, C. Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script DU: exact gcd for (E2), 60-digit distances, and a mechanical enumeration of all stage patterns against the case tree. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 120; 121.1, 121A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, re-proved by 105.4; BN)", "E": "in progress: |Z'| = 6, |Z'| = 5 and Frame A of |Z'| = 4 with dim W_4 = 1 empty (proof; numbers pending: DF, DH-DL, DQ, DR, DT, DU); Frames B, C open; (Z12-R2) main kappa = 0 awaits DE A4 / DU A2; open: M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 120, table updated here; full reissue due in sessions 130-131", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: |Z'| = 4 with dim W_4 = 1, Frame B (start from 119.3 and 3.4 of session 121), then Frame C",
 "all_settled": false}
```

## 2. Check of the previous session

**120.1 [CHECKED].**
- (a) A polynomial vector r(c) that is a defect of degree ≤ 5 has r(0) = 0 and r/t orthogonal to P_3, so r = n·tD. For E_4 the degree forces n = 0.
- (c) Δ_2 = Δ′ + γμ is supported on Z′ ∪ H ∪ {11} also when ζ = w, because then Δ′ may meet H but nothing else new. With V_k = V_10 from (b), vanishing on P = Z′ ∪ {k} gives Δ_2·V = Δ_2(11)V_11.
- (f) (t − λ)Z_0 − Ω = t(t − 2u)T_λ(t)/(60D(2u)), re-derived from Ω = −tK/(60D(2u)) and K = (t − 2u)K̃.

**120A [CHECKED].**
- Case (a1), p_1 = 6, p_2 = 7: the three vectors (c − c_7)Av³, A²v³ and A((c − λ)v³) all vanish on stages ≤ 7 ⊇ P. (P) with the pin at stage 5 gives c_7 = w, Ω(w) = 0 and λ = w in turn. Then v⁴ vanishes on stages ≤ 7 and (Av⁴)_8 = 0.
- Cases (a2), (b1), (b2): re-derived. In (b1) the pin is at stage 11, through (P) and w = 2u.

**120B [CHECKED],** given section 6 and the hand values. No error found. 120 uses 27A for v³_5 = 0; so does this session.

## 3. Work

### 3.0 Setting

Frame A of session 119 with |H| = 3: 12 stages, order 9, D(1), M = 0, m = 1, |Z′| = 4, dim W_4 = 1.

From 119A:
- H = {k, k′, 10} at node ζ, with three distinct η-values.
- S = {s_1 < s_2, 11, 12} on distinct nonzero nodes σ_1, σ_2, w, 1, and ζ ∉ {0, σ_1, σ_2, w, 1}.
- N_5 = span(Δ_2, μ), E_5 = P_5(c) ⊕ span(1_T, η, cη, c²η), and (c − w)Δ_2 = β′μ.

P = Z′ ∪ {k, k′}. Stages 3 and 4 have η ≠ 0 and different nodes u, 2u, so both lie in P and at most one lies in H. Hence stages 5..9 are three P-stages and s_1, s_2.

𝒲 = {σ_1, σ_2, w, ζ} is the set of interior weighted nodes. For b_1 ≠ 0 it is a level set of φ = D(t)/D(1 − t) (103); for b_1 = 0 it is the root set of D(1 − t). D ≠ 0 on 𝒲 (as in 120.1(a)).

Notation of session 120: π, v³, Z_0, J_3, K, K̃, ν, Ω, T_λ, and α_1 = u³/(4η_3). Further v⁴ = (c − λ)∘v³, and X(v) = A(Av + c∘v) − c∘Av.

### 3.1 Lemma 121.1 (tools) [PROOF, given 119.1, 119A, 27A, 105.1]

**(a) Global form.** Every V ∈ E_5 is V = R(c) + g(c)∘η + g_0·1_T with R ∈ P_5 and g ∈ P_2.
- If V has interpretation p, then R = p + n·tD (120.1(a)). For V ∈ E_4: n = 0 and deg g ≤ 1.
- On S: V = R(c). On H: V_i = R(ζ) + g(ζ)η_i.
- So V vanishing at two H-stages has R(ζ) = g(ζ) = 0.
- Off T, Av³ = Z_0(c) + α_1(c − 2u)∘η (119.1(c)).

**(b) (K2).** At an H-stage, (Av³)_i = Z_0(ζ) + α_1(ζ − 2u)η_i. The η_i are distinct, so if ζ ≠ 2u, Av³ vanishes at no more than one H-stage.

**(c) The row Δ′.** Put γ = β′/(ζ − w) and Δ′ = Δ_2 − γμ ∈ N_5.
- Off H, (c − w)Δ_2 = 0. The only S-stage at node w is 11, and c_1 = 0 ≠ w. So Δ′ sits on E_w ∪ {11}, where E_w is the set of zero-weight stages at node w.
- Δ′(11) = b_11(1 − w)²/2 ≠ 0.
- **(P′):** if V ∈ E_5 vanishes on Z′, then V_11 = 0.
- **Carrier conditions:** Δ′·1 = Δ′·η = Δ′·1_T = 0. With η_11 = 0 these read Σ_{E_w}Δ′ = −Δ′(11) ≠ 0, Σ_{E_w}Δ′η = 0 and Σ_{E_w∩T}Δ′ = 0.

**(d) Chain.** v³ vanishes on stages ≤ 5 (27A). Let f be the first stage with v³_f ≠ 0, and λ = c_f ∉ {0, u, 2u}.
- An S-stage i below which v³ vanishes has Z_0(c_i) = 0, so c_i = 2u and v³_i = 0.
- So f is not an S-stage, at most one S-stage lies below f, f ≤ 8, and f ∈ P.
- (Av³)_f = 0 gives η_f = −Z_0(λ)/(α_1(λ − 2u)) ≠ 0.
- An H-stage below f has π(ζ) = 0, so ζ ∈ {u, 2u}. Stage 5 ∈ H forces ζ = 2u.

**(e) Pin.** Call the configuration *pinned* if D(2u) ≠ 0 and R_V(2u) = 0 for every V ∈ E_5 vanishing on stages ≤ f. This holds if
- (p1) an S-stage lies below f; or
- (p2) w = 2u and Z′ lies in the stages ≤ f, by (P′); or
- (p3) 4, 5 ∈ H, by (a).

In each case 2u ∈ 𝒲. When pinned, with g = f + 1:

1. **X(v³) = 0.** X = X(v³) is a defect of degree 5 that vanishes on stages ≤ f, with X_g = a_{gf}π(λ)(λ − c_g) (105.1). Write X = n·cD(c) + g_X(c)η + g_0·1_T. The pin gives n = 0. Stage 2 gives g_0 = 0. Stages 3, 4, f give g_X(u) = g_X(2u) = g_X(λ) = 0, so g_X = 0.
2. **Dichotomy.** (Av³)_g = a_{gf}π(λ). So either (ii) (Av³)_g = 0, or (i) c_g = λ.
3. **Pinned values on S.** A²v³ = Ω(c), and Av⁴ = (c − λ)Z_0(c) − Ω(c) = c(c − 2u)T_λ(c)/(60D(2u)). Both vanish on stages ≤ g.
4. **In branch (i), K̃(u, λ) = 0.** Write A²v³ = Ω(c) + g_1(c)η + g_{01}1_T; it vanishes at f and g.
   - If g ∈ S: Ω(λ) = 0 directly.
   - If g ∉ S ∪ T: (Av³)_g ≠ 0 = (Av³)_f at the same node, so η_g ≠ η_f. Then g_1(λ) = 0 and Ω(λ) = 0.
   - If g ∈ T: stage 2 gives g_{01} = −Ω(x), so g_1(λ)η_g = 0. Also (Av³)_g = α_1(x − 2u)η_g ≠ 0, so again Ω(λ) = 0.

   Since λ ∉ {0, 2u}, K̃(u, λ) = 0.
5. If g ∈ S, branch (i) holds, because Z_0(c_g) ≠ 0 (2u is another node of 𝒲). In branch (i), v⁴ vanishes on stages ≤ g and Av⁴ on stages ≤ g + 1. ∎

### 3.2 Theorem 121A [PROOF of the reduction]

**Statement.** In Frame A with |H| = 3 every configuration ends in a contradiction (✗), in (E) or in (E2), where y is the node named in each case.

**Case α: an S-stage s_1 lies below f.** Then c_{s_1} = 2u, ζ ≠ 2u, the configuration is pinned (p1), 4, 5 ∉ H, and by (b) at most one H-stage is ≤ f. Put g = f + 1.

*α1: s_2 = g.* Branch (i): c_f = σ_2 =: y and K̃(u, y) = 0. So f ∈ Z′, because ζ is not an S-node. Av⁴ vanishes on stages ≤ f + 2.
- f = 8: k and k′ lie among stage 3 and the two P-stages below 8, so two H-stages are ≤ f. ✗
- f = 7: the P-stages are one p < 7, then 7 and 9. So k′ = 9 and Z′ ⊂ stages ≤ 7. (P′) for Av⁴ gives T_y(w) = 0. **(E).**
- f = 6: s_1 = 5 and P = {6, 8, 9}, so H ∩ {3, …, 9} is {8, 9}, {3, 9} or {3, 8}.
  - First two: Z′ ⊂ stages ≤ 8, and (P′) for Av⁴ gives T_y(w) = 0. **(E).**
  - Last: ζ = u. **(E2).**

*α2: g ∈ P.* Three shapes:
- (A) (s_1, f, g, s_2) = (5, 6, 7, 8), with third P-stage z = 9;
- (B) (5, 6, 7, 9), with z = 8;
- (C) f = 7, g = 8, s_2 = 9, s_1 ∈ {5, 6}.

Branch (ii): Av³ vanishes on stages ≤ g, so at most one H-stage is ≤ g.
- (C): stage 3 and all P-stages are ≤ g. ✗
- (A), (B): z ∈ H and Z′ ⊂ stages ≤ g. (P′) for Av³ gives Z_0(w) = 0, so w = 2u = c_{s_1}. ✗

Branch (i): c_g = λ =: y and K̃(u, y) = 0.
- (C): at most one H-stage is ≤ 7, so 8 ∈ H, ζ = y, and Z′ ⊂ stages ≤ 7. Av⁴ vanishes on stages ≤ 9. (P′) gives T_y(w) = 0. **(E).**
- (A), (B) with f or g in H: ζ = y.
  - (A): (Av⁴)_8 = 0 gives T_y(σ_2) = 0. **(E).**
  - (B): Z′ ⊂ stages ≤ 8, and (P′) for Av⁴ gives T_y(w) = 0. **(E).**
- (A), (B) with f, g ∈ Z′: H ∩ {3, …, 9} = {3, z}, so ζ = u and Z′ ⊂ stages ≤ 7. (P′) for v⁴ gives (w − y)π(w) = 0. Since w ∉ {0, u, 2u}, w = y. **(E2).**

**Case β: no S-stage below f.** Then f = 6, or f = 7 with S ∩ {5, …, 9} = {8, 9}.

*β4: f = 7.* Z′ ⊂ stages ≤ 7 and Av³ vanishes there. (P′) gives w = 2u, so ζ ≠ 2u. But k, k′ ≤ 7 are two H-stages with Av³ = 0. ✗ by (b).

*β3: f = 6, s_1 = 8, s_2 = 9.* Z′ ⊂ stages ≤ 7.
- (Av³)_7 = 0: as β4. ✗
- (Av³)_7 ≠ 0 and 7 ∈ H:
  - Z′ ⊂ stages ≤ 6, and (P′) for Av³ gives w = 2u. So ζ ≠ 2u, and the configuration is pinned (p2).
  - By (e), c_7 = λ = ζ =: y and K̃(u, y) = 0.
  - (Av⁴)_8 = 0 gives T_y(σ_1) = 0. **(E).**
- (Av³)_7 ≠ 0 and 7 ∈ Z′:
  - k, k′ ≤ 6, so by (b) ζ = 2u and H = {4, 5, 10}. The configuration is pinned (p3).
  - By (e), c_7 = λ and K̃(u, λ) = 0. Z′ = {2, 3, 6, 7} and T ⊂ {2, 7}.
  - Carriers: stages 6 and 7 sit at λ and stage 3 at u.
    - If 7 ∈ T, then x = λ.
    - If T = {2}, then Δ′(2) = 0 by Δ′·1_T = 0.
    - So for w ≠ λ the row Δ′ meets Z′ at most at stage 3. Then Δ′·η = Δ′(3)η_3 = 0 forces Δ′(3) = 0, and Σ_{E_w}Δ′ = 0. ✗
  - Hence w = λ =: y. (Av⁴)_8 = 0 gives T_y(σ_1) = 0. **(E).**

*β1, β2: f = 6, s_1 = 7.* The third P-stage is z = 9 (then s_2 = 8) or z = 8 (then s_2 = 9). (Av³)_7 = Z_0(σ_1).
- σ_1 = 2u: ζ ≠ 2u and Av³ vanishes on stages ≤ 7.
  - z ∈ H: Z′ ⊂ stages ≤ 6, and (P′) gives w = 2u = σ_1. ✗
  - z ∈ Z′: two H-stages are ≤ 6. ✗
- σ_1 ≠ 2u and z ∈ H:
  - Z′ ⊂ stages ≤ 6, and (P′) gives w = 2u. So ζ ≠ 2u, and the configuration is pinned (p2).
  - By (e), σ_1 = λ =: y and K̃(u, y) = 0.
  - So 6 ∉ H, k = 3 and ζ = u. **(E2).**
- σ_1 ≠ 2u and z ∈ Z′:
  - k, k′ ≤ 6, so ζ = 2u and H = {4, 5, 10}. The configuration is pinned (p3).
  - σ_1 = λ =: y, K̃(u, y) = 0, and Av⁴ vanishes on stages ≤ 8.
  - z = 9: (Av⁴)_8 = 0 gives T_y(σ_2) = 0.
  - z = 8: Z′ = {2, 3, 6, 8}, and (P′) gives T_y(w) = 0.
  - **(E)** in both. ∎

### 3.3 The endings

**Corollary 121B (Frame A with |H| = 3 is empty) [PROOF for b_1 = 0, given section 6; NEEDS COMPUTATION for b_1 ≠ 0: DT, DU].**

- **b_1 = 0.** 2u and y are different roots of D(1 − t) with K̃(u, y) = 0. That is impossible by the exact gcd of Appendix 4, section 6. This covers (E) and (E2).
- **b_1 ≠ 0.** 𝒲 is 2u with its three twins, so K_3(y, 2u) = 0 = K̃(u, y) with D(2u) ≠ 0. These are the two node sets (section 6).
  - (E): T_y(n) at the two other twins is +0.0019256, −0.0052105 (u = 0.232706) and −0.0025515, −0.0063191 (u = 0.441617). These are the hand values of sessions 109 and 117. None vanishes.
  - (E2): u would be a twin of 2u. By DA's table the nearest twin is 0.156749 for u = 0.232706 and 0.358927 for u = 0.441617. The distances are 0.0760 and 0.0827.
  - Exact form of (E2): G(u, u) = 4704u⁶ − 10584u⁵ + 9212u⁴ − 3990u³ + 910u² − 105u + 5, which is CD's sextic. **[PROOF:** substitute y = u in G and collect: 4704; −7056 − 3528; 3024 + 5432 + 756; −336 − 2408 − 1204 − 42; 280 + 560 + 70; −70 − 35; 5.**]** So (E2) needs a common root of P_12 and the sextic. This is the gcd of 105B, and DU A2 computes it.

### 3.4 Frames B and C: what carries over [SKETCH]

- **Frame B** (11 ∈ H, 12 ∉ H, ζ = w). 121.1(a), (b), (d) and the pins (p1), (p3) use only dim N_5 = 2, 12 ∉ H and the low rows. If dim N_5 = 2 there, they carry over.
  - (P′) needs a row of N_5 with one weighted entry. By 119.3, either Δ_2 = γμ on H (no such row; then use columns 10 and 11 as in 119A(viii)), or Δ″ is a zero-sum row on one node with top ≤ 10 and a zero-weight carrier.
  - In the second case test with vectors vanishing on Z′, at the weighted stage of Δ″ if there is one.
- **Frame C** (12 ∈ H, ζ = 1). 119.1(e) does not give dim N_5 ≤ 2. Start by recomputing dim E_5.

## 4. Computations to run

### Script DU (session 121)

**Purpose.**
- A1 (exact): G(u, u) is CD's sextic.
- A2 (exact): no factor of Res_y(G, K̃), other than those dividing D(2u), shares a root with the sextic. This is the ending (E2) for b_1 ≠ 0, and also the gcd of 105B.
- A3 (60 digits): at every real u with a real common root, the distance from u to the nearest real twin of 2u.
- B (bookkeeping, exact): every pattern (positions of s_1, s_2; the two low H-stages; f) is assigned by the rules of 121.1 and the case tree of 121A to ✗, (E) or (E2). It checks that the tree omits no pattern. It does not check the mathematics of the rules.

```python
import itertools, sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t = sp.symbols('u y t')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("A1 G(u,u) = CD's sextic", sp.expand(G.subs(y, u) - sext) == 0)
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep, okA2 = [], sp.expand(Res) != 0
for fct, m in sp.factor_list(Res)[1]:
    pf = sp.Poly(fct, u)
    excl = sp.rem(Dq, pf).is_zero
    gd = sp.gcd(pf, sp.Poly(sext, u)).degree()
    print("   factor of degree %d (mult %d): divides D(2u): %s; gcd with sextic has degree %d"
          % (pf.degree(), m, excl, gd), flush=True)
    if not excl:
        keep.append(pf); okA2 = okA2 and gd == 0
out("A2 ending (E2), b_1 != 0, exact: gcd(P_12, G(u,u)) = 1 (also 105B's gcd)", okA2 and len(keep) >= 1)
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); okA3, pts = True, 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        cs = [cf(uu) for cf in cG]
        if abs(cs[0]) < tiny:
            print("   u = %s: G(u,.) drops degree (inspect)" % mp.nstr(uu, 12), flush=True)
            okA3 = False; continue
        rts = [mp.re(z) for z in mp.polyroots(cs, maxsteps=500, extraprec=400) if abs(mp.im(z)) < tiny]
        if not any(abs(fK(uu, z)) < tiny for z in rts):
            continue
        pts += 1; dmin = min(abs(z - uu) for z in rts)
        print("   u = %s: real twins of 2u: %s; min |twin - u| = %s"
              % (mp.nstr(uu, 15), [mp.nstr(z, 12) for z in rts], mp.nstr(dmin, 8)), flush=True)
        okA3 = okA3 and dmin > mp.mpf(10)**(-8)
out("A3 ending (E2), b_1 != 0, 60 digits: u is not a twin of 2u (expected 2 points, 0.0760 and 0.0827)",
    okA3 and pts >= 1)
ANY = {'u', '2u', 'lam', 'o'}
def decide(S, f, H):
    P = [i for i in range(5, 10) if i not in S]
    zmax = max([2] + [i for i in [3, 4] + P if i not in H])
    nb = sum(s < f for s in S)
    if nb == 2: return 'dead: two S-stages below f (chain)'
    lab = set(ANY)
    for h in H:
        lab &= ({'u'} if h == 3 else {'2u'} if h in (4, 5) else {'u', '2u'} if h < f
                else {'lam'} if h == f else ANY)
    if nb == 1: lab -= {'2u'}
    if sum(h <= f for h in H) >= 2: lab &= {'2u'}
    if not lab: return 'dead: node of H, or (K2)'
    g = f + 1
    if nb == 1:
        if S[1] == g:                                   # alpha1
            if f in H: return 'dead: c_f is an S-node'
            return '(E)' if zmax <= f + 2 else ('(E2)' if 3 in H else None)
        if not (sum(h <= g for h in H) >= 2 or zmax <= g): return None   # branch (ii) must die
        if g in H and 'lam' not in lab: return 'dead: branch (i) needs zeta = lam'
        if f in H or g in H:
            return '(E)' if (S[1] == g + 1 or zmax <= g + 1) else None
        return '(E2)' if (zmax <= g and 3 in H) else None
    if f == 7: return 'dead: w = 2u, then (K2)' if zmax <= 7 else None      # beta4
    if f != 6: return None
    if S == (8, 9):                                     # beta3
        if 7 in H: return '(E)' if 6 in H else 'dead: zeta = w, or zeta != lam'
        return '(E)' if H == {4, 5} else None
    z = max(P)                                          # beta1, beta2
    if z in H: return '(E2)' if 3 in H else 'dead: zeta = w, or sigma_1 = zeta'
    return '(E)' if H == {4, 5} else None
tally, bad, npat = {}, [], 0
for S in itertools.combinations(range(5, 10), 2):
    P = [i for i in range(5, 10) if i not in S]
    for Hh in itertools.combinations([3, 4] + P, 2):
        for f in [p for p in P if p >= 6]:
            npat += 1
            r = decide(S, f, set(Hh))
            if r is None: bad.append((S, f, Hh))
            else:
                key = r.split(':')[0]; tally[key] = tally.get(key, 0) + 1
print("   patterns: %d; endings: %s; unassigned: %s" % (npat, tally, bad), flush=True)
out("B every pattern (S-positions, low H-stages, f) is assigned to dead, (E) or (E2)", not bad)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame A with |H| = 3): A1, A2 exact; "
      "A3 at 60 digits after exact elimination; B is an exact enumeration that tests only the "
      "coverage of the case tree of Theorem 121A, not its rules. The ending (E) (T_y(n) != 0) is "
      "tested by Script DT, not here. With ALL PASS here and in DT, Corollary 121B holds given "
      "Theorem 121A.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 FAIL:** my hand expansion of G(u, u) is wrong. Then the exact form of (E2) must be restated; A3 still decides.
- **A2 FAIL:** P_12 and the sextic share a root. Then (E2), and the κ = 0 case of (Z12-R2) main (105B), survive at that root. If A3 passes, the shared root is not real or not admissible; inspect it.
- **A3 FAIL, or a distance below 1e-8:** u is a twin of 2u at a node set. Then (E2) survives there, and the shapes ending in (E2) are candidates (item 10 of the brief).
- **B FAIL:** the printed patterns are not covered by the case tree. Treat them by hand in the next session.

ALL PASS, with DT's ALL PASS, confirms Corollary 121B given Theorem 121A.

**Expected time.** Under 30 seconds.


---

<!-- session 122, 2026-12-17 04:33, 13 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DU was given to me. Session 121 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, **Frame B** (11 ∈ H, 12 ∉ H): framed from scratch and closed except two residuals, (BR1) and (BR2). The closure is by proof down to the ending (E), which is exact for b_1 = 0 and rests on the hand values of T_y(n) at the two node sets for b_1 ≠ 0. No candidate. This reply also carries the interim synthesis G in short form.

**Established this session.**
- **R [CHECKED].** 121.1(e) step 4 (Ω(λ) = 0 in branch (i)), the carrier step of shape β3, and the shape list of 121A.
- **Lemma 122.1 (frame of B) [PROOF, given 119.1].**
  - (a) w = 1 is Frame C after exchanging stages 11 and 12.
  - (b) |H| ∈ {2, 3}. The weighted stages S off H sit on distinct nonzero nodes. If |H| = 2: H = {k, 11}, η_k = η_11, b_k = −b_11. If |H| = 3: three distinct η-values, w off the S-nodes and 0, class weight nonzero.
  - (c) Branch **(B-I)**, Δ_2 ∈ span(μ): forces |H| = 2, Δ_2 = δ(e_11 − e_k), N_5 = span(ε, ρ) with ε = e_11 − e_k ∈ N_6, ρ = a_11 − a_k ≠ 0, and 10 ∉ Z′.
  - (d) Branch **(B-II)**: N_5 = span(μ, Δ″), Δ″ = Δ_2 − γμ a zero-sum row on one node θ with top ≤ 10 and a carrier in Z′ (119.3 re-proved). If 10 ∈ S or 10 ∈ Z′, then Δ″(10) ≠ 0 and θ = c_10.
  - (e) In both branches dim N_5 = 2, so the global form 121.1(a) holds; on S every V ∈ E_5 is p(c) + n·cD(c).
- **Lemma 122.2 (S-run) [PROOF].** If an S-stage lies below f (the first stage with v³_f ≠ 0) and stages f + 1, f + 2 are in S, then (E) holds. No row of N_5 is used.
- **Theorem 122A [PROOF of the reduction; endings as in 121B].** Frame B with w ≠ 1 is empty in every configuration except
  - **(BR1):** |H| = 2, branch (B-I), k ≤ 9, 10 ∈ S;
  - **(BR2):** |H| = 3, branch (B-II), 10 ∈ Z′ or 10 ∈ H;

  each only in the shapes P ∩ {5..9} = {5, 6}, {6, 7} with v³_6 ≠ 0, or {6, 8}.

**Interim synthesis G (short form; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A, 105A; BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A(c) |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A, 104A, 105A; CO, CS, §6 |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105.3, 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1, Frame A | empty: proof; numbers (DT, DU) | 119.1, 119A, 120A, 121A |
| same, Frame B off (BR1), (BR2) | **empty: proof; numbers (DV)** | 119.1, **122.1, 122.2, 122A** |
| same, (BR1), (BR2), Frame C | open | 122.1 |
| \|Z′\| = 5 | empty: proof; numbers (DQ, DR) | 113.1–118B |
| \|Z′\| = 6 | empty: proof; numbers (DF, DH–DL) | 99.1, 102A, 106A–112B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Changed since session 120's synthesis.** Frame A with |H| = 3 is empty (121A). Frame B is cut to (BR1), (BR2) (122A). Frame B with w = 1 is Frame C.

**Open leaves with their reduced systems.**
1. **(BR1).** Stages k, 11 agree on E_6, with opposite weights. ρ = a_11 − a_k ∈ N_5 has ρ(10) = b_10(1 − c_10)²/(2b_11(1 − w)) ≠ 0, and Δ_3 = (2(2 + w)/3)Δ_2 + λρ with λ = b_11(1 − w)(1 + 2c_10 − 3w)/3. The four interior S-nodes are 2u-twins or right-Radau nodes. This is the frame (b0) of 117B and 118.1; the tools are ρ-tests on vectors vanishing on stages ≤ 6 or ≤ 7.
2. **(BR2).** Δ″ gives no pin. The untapped information is Δ_2 ∈ N_6: γμ·V + Δ″·V = 0 for V ∈ E_6.
3. **Frame C** (12 ∈ H, ζ = 1): recompute dim E_5 first.
4. **(Z12-R2) main, κ = 0:** gcd(P_12, CD's sextic) = 1.
5. **M = 1 leaves and c_12 ≠ 1:** unframed beyond 49B, 22C, 20B, 58B, 59C.
6. **Numbers pending:** T_y(n), j_3, j_4, (N1), (R9) at the two node sets (DF to DV); exact certificates modulo P_12 are still wanted.
7. Fang's Theorem 2 and strict growth. Nothing after session 62 has been read by a second model or a person.

**Glossary to carry (older verdict lines are cut).**
- u = c_3, c_4 = 2u, x = c_2, T = supp τ, η = A1_T, μ = b∘η.
- H = weighted stages with η ≠ 0, on one node ζ. S = the other weighted stages besides stage 1. Frames: A (11, 12 ∉ H), B (11 ∈ H, 12 ∉ H), C (12 ∈ H).
- π = t(t − u)(t − 2u). v³ = π(c) off T and 0 on T; it vanishes on stages ≤ 5 (27A).
- Z_0 = t²(t − 2u)²/4 and J_3 = t³(3t² − 15ut + 20u²)/60.
- K(u, t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃.
- Ω = −tK/(60D(2u)) and T_λ(t) = K̃(u, t) + 15D(2u)t(t − 2u)(t − λ).
- v⁴ = (c − λ)v³ and X(v) = A(Av + cv) − cAv (ladder 105.1).
- Twins (session 103): K_3 is the P_3 kernel for the weight t(1 − t); G(u, y) = K_3(y, 2u)/60; K_3(1, 2u) = 120C(u). The twins of a are the level set of φ = D(t)/D(1 − t) through a. A six-node degree-8 rule containing 0 and 1 has a level set as interior nodes.
- The two node sets (K_3(y, 2u) = K̃(u, y) = 0, roots of P_12):
  - u = 0.232706: twins y = 1.336190, 0.156749, 0.799785; T_y(n) = +0.0019256, −0.0052105;
  - u = 0.441617: twins y = 0.358927, 0.118164, 0.644171; T_y(n) = −0.0025515, −0.0063191.
- **(E):** 2u, y interior weighted nodes with K̃(u, y) = 0 and T_y(n) = 0 at a third. **(E2):** u, 2u, y interior weighted nodes with K̃(u, y) = 0. For b_1 = 0 both are impossible exactly (Appendix 4, section 6).

**Agenda.** R: settled through 121; 122.1, 122.2, 122A unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim here; full reissue in the last two sessions.

**Plan** (about 9 sessions left): 123 (BR1); 124 (BR2) and Frame C; 125–126 M = 1 with m = 1; 127 L-L2, L-K, L-M1m3; 128 F and H; 129–130 G in full.

**Where session 123 should start.** Referee 122.1(b), (c) and the transfer in 122A(b). Then (BR1), shape {5, 6}: the vectors Av³, cAv³, v⁴, cv⁴, X(v³), A²v³ vanish on stages ≤ 6, and ρ on the S-stages 7 to 10 kills their values. Try the ψ-lemma 112.1 with ψ = ρ.

```json
{"session": 122, "item": "R+E+G",
 "verdict": "Session 121 refereed, stands (121.1(e) step 4, carrier step of beta3, shape list). Interim synthesis G issued (short form, with glossary). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame B (11 in H, 12 not in H; H = weighted stages with eta != 0, node w): closed except two residuals. Lemma 122.1 (given 119.1): (a) w = 1 is Frame C after exchanging stages 11, 12 (a_{12,11} = 0); (b) |H| in {2,3} (12 in S at node 1 and no five-node degree-8 rule contains 0 and 1), S = weighted stages off H on distinct nonzero nodes, |H| = 2: H = {k,11}, eta_k = eta_11, b_k = -b_11; |H| = 3: three distinct eta-values, w off the S-nodes; (c) branch (B-I) Delta_2 in span(mu): Delta_2.(eta*eta) = 0 gives sum_H b eta^3 = 0, so |H| = 2, Delta_2 = delta(e_11 - e_k), eps = e_11 - e_k in N_6, N_5 = span(eps, rho), rho = a_11 - a_k != 0 (else delete, Butcher), 10 not in Z'; (d) branch (B-II): (c-w)Delta_2 = beta Delta'', Delta'' = Delta_2 - gamma mu, gamma = (1-w)^2/(2 eta_11), a zero-sum row on one node theta, top <= 10, carrier in Z', N_5 = span(mu, Delta''); 10 in S or Z' gives Delta''(10) != 0, theta = c_10; (e) dim N_5 = 2 in both branches, global form 121.1(a) holds. Lemma 122.2 (S-run): an S-stage below f (first stage with v3_f != 0) and f+1, f+2 in S give ending (E) (2u, y, n interior weighted nodes, K~(u,y) = 0, T_y(n) = 0) with no row of N_5. Theorem 122A: empty (proof down to (E); (E) exact for b_1 = 0, hand values T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 at the two node sets for b_1 != 0): (a) |H| = 2 with 10 in Z' or 10 in H (four S-stages in 5..9); (b) branch (B-II) with 10 in S: Delta'' has one S-entry at stage 10, so V in E_5 vanishing on Z' (and k) has V_10 = 0; |H| = 2 by 120A's argument re-derived here, |H| = 3 by 121A verbatim with (11, w, Delta') replaced by (10, c_10, Delta''); (c) all shapes with an S-run. Residuals: (BR1) |H| = 2, branch (B-I), k <= 9, 10 in S; (BR2) |H| = 3, branch (B-II), 10 in Z' or H; each only for P-stages of 5..9 equal to {5,6}, {6,7} with v3_6 != 0, {6,8}. (BR1) is the frame (b0) of 117B/118.1: stages k, 11 agree on E_6, rho(10) != 0, Delta_3 = (2(2+w)/3) Delta_2 + lambda rho, lambda = b_11(1-w)(1+2c_10-3w)/3. Open in |Z'| = 4, dim W_4 = 1: (BR1), (BR2), Frame C. Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script DV: identities exact, (E) at 60 digits after exact elimination, right-Radau gcd exact, enumeration of Frame B patterns. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 121; 122.1, 122.2, 122A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: |Z'| = 6, |Z'| = 5, Frame A and Frame B off (BR1), (BR2) of |Z'| = 4 with dim W_4 = 1 empty (proof; numbers pending: DF, DH-DL, DQ, DR, DT, DU, DV); open: (BR1), (BR2), Frame C; (Z12-R2) main kappa = 0 awaits DE A4 / DU A2; M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form issued here; full reissue due in the last two sessions", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (BR1) (rho-tests, psi-lemma 112.1 with psi = rho on stages 7..10), then (BR2) and Frame C",
 "all_settled": false}
```

## 2. Check of the previous session

**121.1(e), step 4 [CHECKED].**
- A²v³ vanishes on stages ≤ f + 1, because Av³ vanishes on stages ≤ f.
- Write A²v³ = Ω(c) + g_1(c)η + g_{01}1_T, with the pin.
- If g = f + 1 ∈ S, then Ω(λ) = 0 directly.
- If g ∉ S ∪ T: f ∉ T because v³_f ≠ 0. Off T, Av³ = Z_0(c) + α_1(c − 2u)η and λ ≠ 2u, so (Av³)_g ≠ 0 = (Av³)_f at one node gives η_g ≠ η_f. Two equations then give g_1(λ) = Ω(λ) = 0.
- If g ∈ T: η_2 = 0 gives g_{01} = −Ω(x), and x = λ. So g_1(λ)η_g = 0. Also (Av³)_g = α_1(x − 2u)η_g ≠ 0, so g_1(λ) = 0. Stage f then gives Ω(λ) = 0.
- The step X(v³) = 0 needs 3, 4, f ∉ T and η_3η_4η_f ≠ 0. All hold: the (α3) data and 121.1(d).

**Shape β3, carrier step [CHECKED].** With H = {4, 5, 10} and Z′ = {2, 3, 6, 7}:
- stage 2 carries Δ′ only if T ≠ {2}, and then x = λ;
- stage 3 alone cannot carry, since Δ′·η = Δ′(3)η_3;
- so w ≠ λ leaves Σ_{E_w}Δ′ = 0, against −Δ′(11) ≠ 0.

**Shape list [CHECKED].** f ≤ 8, and f = 8 forces four P-stages in 5..9 unless an S-stage lies below. I re-walked cases α (α1 with f = 6, 7, 8; α2 shapes (A), (B), (C)) and β (f = 6 with s_1 = 7 or 8; f = 7). No pattern is missing.

No error found.

## 3. Work

### 3.0 Setting

Frame B of session 119: 12 stages, order 9, D(1), M = 0, m = 1, |Z′| = 4, dim W_4 = 1, 11 ∈ H, 12 ∉ H.

From 119.1 I use:
- H sits on one node w = c_11, |H| ≥ 2, and Σ_H bη = Σ_H bη² = 0;
- the rows of N_4 vanishing on Z′ are span(κ_4, μ), with κ_4 = 630·b∘D(c) − e_1 and κ_4(12) = 5b_12 ≠ 0;
- every V ∈ E_4 is p(w) + gη_i on H and p(c) on S and at stage 1;
- off T, Av³ = Z_0(c) + α_1(c − 2u)η;
- dim N_5 ≤ 2, and if it is 2 then E_5 = P_5(c) ⊕ span(1_T, η, cη, c²η).

The column identity under D(1) is Δ_2(j) = b_j(1 − c_j)²/2 − Σ_{i>j} b_i(1 − c_i)a_ij. So Δ_2(11) = b_11(1 − w)²/2.

### 3.1 Lemma 122.1 (frame of B) [PROOF, given 119.1]

**(a) w = 1.** D(1) at column 11 gives a_{12,11} = 0. Exchange the labels 11 and 12. The tableau stays explicit, with D(1), c_12 = 1 and b_12 ≠ 0, and now 12 ∈ H. That is Frame C. From here on w ≠ 1, so Δ_2(11) ≠ 0.

**(b) Sizes and nodes.**
- *No two S-stages share a node, and none sits at 0.* If i < j did, e_j − e_i ∈ N_4 vanishes on Z′.
  - For j ≠ 12 it lies in span(μ), which is impossible by support.
  - For j = 12 it equals aκ_4 + bμ with a ≠ 0. That forces b_1 = 1/25, b_i = −b_12 and D = 0 at every other S-node, leaving at most four effective nodes for a degree-8 rule.
- *|H| ≤ 3.* The effective nodes lie in {0} ∪ nodes(S) ∪ {w}, and 12 ∈ S. For |H| ≥ 4 there are at most five, and they contain 0 and 1 (or there are at most four if b_1 = 0). A five-node degree-8 rule containing 0 has D as its interior polynomial, and D(1) ≠ 0.
- *|H| = 2.* The two sums give η_k = η_11 and b_k = −b_11. The class H has weight zero. So the four interior S-nodes are the interior nodes of the rule: a level set of φ for b_1 ≠ 0, the roots of D(1 − t) for b_1 = 0.
- *|H| = 3.* The rows on H killing E_4 are those with Σr = Σrη = 0, and they lie in span(μ).
  - If η were constant, or two values coincided, this fails by dimension or support. So the three η-values are distinct.
  - A row on H ∪ {s}, with s an S-stage at node w or stage 1 when w = 0, would give dimension 2. So w is off the S-nodes and off 0.
  - The class weight is nonzero, else five nodes contain 0 and 1 (or four remain).
  - The interior weighted nodes are the three interior S-nodes and w.
- D ≠ 0 at every interior weighted node: Σ B_n·nD(n)r(n) = 0 for cubics r, on five nodes including 1, gives all entries nonzero or all zero, and B_1D(1) ≠ 0.

**(c) Branch (B-I): Δ_2 = γμ.**
- γ ≠ 0 by 58.1(b). Δ_2 kills η∘η ∈ E_6, so Σ_H bη³ = 0. With three distinct η-values the Vandermonde system gives b_iη_i = 0. So |H| = 2.
- Then Δ_2 = δε with ε = e_11 − e_k ∈ N_6 and δ = b_11(1 − w)²/2.
- ρ = εA ∈ N_5 has top ≤ 10. If ρ = 0, stages k and 11 have equal rows and equal nodes. Redirect a_{12,11} to column k and delete stage 11: an 11-stage method of order 9, against Butcher's bound. So N_5 = span(ε, ρ).
- 10 ∉ Z′: otherwise Δ_2(10) = −b_11(1 − w)a_{11,10} = 0, then a_{12,10} = 0 by D(1), and stage 10 is deletable.
- If 10 ∈ S: ρ(10) = a_{11,10} = b_10(1 − c_10)²/(2b_11(1 − w)) ≠ 0.

**(d) Branch (B-II): Δ_2 ∉ span(μ).**
- N_5 = span(μ, Δ_2). The row (c − w)Δ_2 lies in N_5 and vanishes at 11, so (c − w)Δ_2 = βΔ″ with Δ″ = Δ_2 − γμ and γ = (1 − w)²/(2η_11).
- Off node w, (c − w − β)Δ_2 = 0. On node w, βΔ″ = 0. So Δ″ sits on one node θ, with θ = w exactly when β = 0. It has zero sum and top ≤ 10.
- If Δ″ vanished on Z′ it would lie in span(κ_4, μ), hence in span(μ), hence be 0. So it has a carrier in Z′.
- ν = Δ_2A ∈ N_5 has top ≤ 10, so ν ∈ span(Δ″), and ν(10) = Δ_2(11)a_{11,10}.
- If 10 ∈ S: Δ″(10) = Δ_2(10). It is nonzero: if a_{11,10} ≠ 0 through ν, and if a_{11,10} = 0 because it equals b_10(1 − c_10)²/2. So θ = c_10 =: ω.
- If 10 ∈ Z′: Δ″(10) = −b_11(1 − w)a_{11,10} ≠ 0, else stage 10 is deletable. So θ = c_10.

**(e) Global form.** dim N_5 = 2 in both branches. So every V ∈ E_5 is R(c) + g(c)η + g_0·1_T with R ∈ P_5, g ∈ P_2. On S it equals R(c) with R = p + n·tD, where p is the interpretation: the quadrature conditions, with Σ_H bη = 0 and V_1 = R(0), give this. ∎

### 3.2 Lemma 122.2 (S-run) [PROOF, given 122.1(e), 27A, 105.1]

**Statement.** Let f be the first stage with v³_f ≠ 0, λ = c_f. Suppose an S-stage s_0 lies below f, and g = f + 1 and g + 1 are S-stages. Then (E) holds with 2u = c_{s_0}, y = c_g = λ and n = c_{g+1}.

**Proof.**
- (Av³)_{s_0} = Z_0(c_{s_0}) = 0, so c_{s_0} = 2u. Any V ∈ E_5 vanishing at s_0 has R_V(2u) = 0, and D(2u) ≠ 0.
- X = X(v³) vanishes on stages ≤ f and is n·cD(c) on S, so X = 0 on S. Hence X_g = a_{gf}π(λ)(λ − c_g) = 0.
- (Av³)_g = a_{gf}π(λ) = Z_0(c_g) ≠ 0, since c_g ∉ {0, 2u}. So c_g = λ =: y.
- A²v³ vanishes on stages ≤ g and equals Ω(c) on S. So Ω(y) = 0 and K̃(u, y) = 0.
- v⁴ = (c − y)v³ vanishes on stages ≤ g. So Av⁴ vanishes on stages ≤ g + 1, and on S it equals (c − y)Z_0 − Ω = c(c − 2u)T_y(c)/(60D(2u)). Hence T_y(c_{g+1}) = 0. ∎

### 3.3 Theorem 122A [PROOF of the reduction; endings: exact for b_1 = 0, NEEDS COMPUTATION for b_1 ≠ 0 (DV, DT)]

Write P = Z′ ∪ (H ∖ {11}) and PP = P ∩ {5, …, 9}. Stages 3 and 4 are in P.

**Chain** (as in 121.1(d)). f ≥ 6 and f ∈ P. At most one S-stage lies below f, at node 2u. If v³ vanishes on all of PP, two S-stages sit at 2u. ✗

**(a) |H| = 2 with 10 ∈ Z′, or with k = 10 (both branches).** Then PP = {p} and four S-stages lie in 5..9.
- p = 5: stages 6, 7 are both at 2u. ✗
- p ≥ 7: stages 5, 6 are both at 2u. ✗
- p = 6: f = 6 (else c_7 = 2u = c_5), and stages 7, 8 ∈ S. Lemma 122.2 gives **(E)**.

**(b) Branch (B-II) with 10 ∈ S.** By 122.1(d), Δ″ sits on node ω = c_10, with Δ″(10) ≠ 0 as its only S-entry.

*|H| = 3.* Δ″ sits on the zero-weight stages at ω and on stage 10, because ω ≠ w. The proof of Theorem 121A applies verbatim, with (stage 11, w, Δ′) replaced by (stage 10, ω, Δ″) and H = {k, k′, 11}. The four hypotheses it uses hold here:
- the global form (122.1(e));
- S on distinct nonzero nodes, with ζ off them (122.1(b));
- a row of N_5 with exactly one weighted entry, at an S-stage, and the carrier conditions Δ″·1 = Δ″·η = Δ″·1_T = 0;
- stages 5..9 are three P-stages and two S-stages, with the carried S-stage and the last H-stage above stage 9.

So every shape ends in ✗, (E) or (E2).

*|H| = 2.* Principle (P): if V ∈ E_5 vanishes on Z′ ∪ {k}, then V_10 = R_V(ω) = 0. This holds also when ω = w. Here PP = {p_1 < p_2}.
- (5, ≥ 8) and p_1 ≥ 7: two S-stages at 2u. ✗
- (5, 7): c_6 = 2u, and Av³ vanishes on stages ≤ 7 ⊇ P. (P) gives Z_0(ω) = 0, so ω = 2u = c_6. ✗
- (6, 9), and (6, 7) with v³_6 = 0: Lemma 122.2. **(E).**
- (6, 8): f = 6, stage 5 pins, and stage 7 ∈ S gives c_7 = y, K̃(u, y) = 0 as in 122.2. Av⁴ vanishes on stages ≤ 8 ⊇ P. (P) gives T_y(ω) = 0, since ω ∉ {0, 2u}. **(E).**
- (6, 7) with v³_6 ≠ 0: stage 5 pins, so X(v³) = 0 on S. The vectors (c − c_7)Av³, A²v³ and Av⁴ = (c − λ)Av³ − A²v³ + X vanish on stages ≤ 7 ⊇ P. (P) gives, in turn, c_7 = ω, Ω(ω) = 0 and λ = ω. With y = ω, v⁴ vanishes on stages ≤ 7, and (Av⁴)_8 = 0 gives T_y(c_8) = 0. **(E).**
- (5, 6): Av³ vanishes on P, so ω = 2u by (P), and every V vanishing on stages ≤ 6 is pinned. f = 6, else c_7 = 2u. Stage 7 ∈ S gives c_7 = λ = y and Ω(y) = 0. Stage 8 ∈ S gives T_y(c_8) = 0. **(E).**

**(c) The remaining configurations.** These are |H| = 2 in (B-I) with k ≤ 9 and 10 ∈ S, and |H| = 3 in (B-II) with 10 ∈ Z′ or 10 ∈ H. In each, |PP| = 2 and three S-stages lie in 5..9.
- The chain and Lemma 122.2 close (5, ≥ 8), p_1 ≥ 7, (5, 7), (6, 9), and (6, 7) with v³_6 = 0.
- What remains is {5, 6}, {6, 7} with v³_6 ≠ 0, and {6, 8}: the residuals (BR1) and (BR2).

**Endings.** As in 121B.
- b_1 = 0: 2u and y are distinct roots of D(1 − t) with K̃(u, y) = 0, which is impossible exactly (Appendix 4, section 6).
- b_1 ≠ 0: the interior weighted nodes are 2u and its twins, so this is one of the two node sets. T_y(n) ≠ 0 there by the four hand values; the last one, −0.0025515, I recomputed here from the formula. (E2) fails as in 121B. ∎

### 3.4 Remarks on the residuals [SKETCH]

- **(BR1)** is the 12-stage image of the "third set" shape of the squeeze note: Δ_2 on two stages with one node, which agree up to degree 6. Here η ≠ 0 on the pair. It may need the pattern work of 117B and 118A (the ρ-ratio from Γ = Δ_3 − (1 + c_10)Δ_2 at columns 11, 10, 9).
- **(BR2).** Given the global form, membership of Δ″ in N_5 is the three carrier conditions and nothing more. A pin must come from level 6, or from (K2) with the H-stages k, 10.

## 4. Computations to run

### Script DV (session 122)

**Purpose.**
- A (exact): Z_0, J_3, J_3(2u) = 4u⁵/15, Ω = −tK/(60D(2u)), and (t − λ)Z_0 − Ω = t(t − 2u)T_λ/(60D(2u)).
- B (exact elimination, then 60 digits): the ending (E) for b_1 ≠ 0. At every real root of the factors of Res_y(G, K̃) not dividing D(2u), T_y(n) at the other real twins.
- B0 (exact): the ending for b_1 = 0, the right-Radau gcd.
- C (bookkeeping, exact): every Frame B pattern (|H|, low H-stages, Z′, branch, f) is assigned by the rules of 122A. The open ones must be exactly (BR1) and (BR2). It tests the coverage of the case tree, not its rules.

```python
import itertools, sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, s, lam, a = sp.symbols('u y t s lam a')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = s*(s - u)*(s - 2*u)
Z0 = sp.integrate(pi, (s, 0, t)); J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
out("A1 Z_0 = t^2 (t-2u)^2/4", sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
out("A2 J_3 = t^3(3t^2-15ut+20u^2)/60, J_3(2u) = 4u^5/15",
    sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
Om60 = sp.expand(60*D(2*u)*J3 - 60*J3.subs(t, 2*u)/(2*u)*t*D(t))      # 60 D(2u) Omega
out("A3 60 D(2u) Omega = -t K(u,t)", sp.expand(Om60 + t*K) == 0)
Tl = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A4 (t-lam) Z_0 - Omega = t (t-2u) T_lam/(60 D(2u))",
    sp.expand(60*D(2*u)*(t - lam)*Z0 - Om60 - t*(t - 2*u)*Tl) == 0)
q = lambda z: D(1 - z)
dd = sp.cancel((q(y) - q(a))/(y - a))
S2 = sp.expand(Kt.subs({u: a/2, t: y}))
g0 = sp.gcd(sp.Poly(sp.resultant(dd, S2, y), a), sp.Poly(q(a), a))
out("B0 ending (E), b_1 = 0, exact: no two distinct right-Radau nodes 2u, y have K~(u,y) = 0",
    g0.degree() == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, m in sp.factor_list(Res)[1] if not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
fK = sp.lambdify((u, t), Kt, 'mpmath'); fT = sp.lambdify((u, t, lam), Tl, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); okB, pts = True, 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        rts = [mp.re(z) for z in mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
               if abs(mp.im(z)) < tiny]
        for yy in [z for z in rts if abs(fK(uu, z)) < tiny]:
            pts += 1
            vals = [fT(uu, n, yy) for n in rts if abs(n - yy) > tiny]
            print("   u = %s, y = %s: T_y(n) = %s" % (mp.nstr(uu, 12), mp.nstr(yy, 12),
                  [mp.nstr(v, 8) for v in vals]), flush=True)
            okB = okB and all(abs(v) > mp.mpf(10)**(-6) for v in vals)
out("B ending (E), b_1 != 0, 60 digits: T_y(n) != 0 (expected +0.0019256, -0.0052105; "
    "-0.0025515, -0.0063191)", okB and pts >= 1)
def classify(hs, lowH, Zp, br):
    P = set(Zp) | set(lowH)
    S = [i for i in range(5, 11) if i not in P]
    t10 = 'Z' if 10 in Zp else ('H' if 10 in lowH else 'S')
    if (hs == 3 and br == 'I') or (br == 'I' and t10 == 'Z'): return t10, []
    opened = []
    for f in [p for p in sorted(P) if 6 <= p <= 9]:
        nb = sum(1 for z in S if z < f)
        if nb >= 2: continue                               # two S-stages at 2u
        if nb == 1 and f + 1 in S and f + 2 in S: continue  # S-run: (E)
        if br == 'II' and t10 == 'S': continue              # principle: 122A(b)
        opened.append((tuple(p for p in sorted(P) if 5 <= p <= 9), f))
    return t10, opened
found, npat = set(), 0
for hs in (2, 3):
    for lowH in itertools.combinations(range(3, 11), hs - 1):
        if 3 in lowH and 4 in lowH: continue
        base = {2} | ({3, 4} - set(lowH))
        pool = [i for i in range(5, 11) if i not in lowH]
        for extra in itertools.combinations(pool, 4 - len(base)):
            for br in ('I', 'II'):
                npat += 1
                t10, op = classify(hs, lowH, base | set(extra), br)
                for PP, f in op: found.add((hs, br, t10, PP, f))
shapes = [((5, 6), 6), ((6, 7), 6), ((6, 8), 6)]
expect = {(2, 'I', 'S', PP, f) for PP, f in shapes} | {(3, 'II', x, PP, f) for PP, f in shapes
                                                       for x in ('Z', 'H')}
print("   patterns: %d; open (|H|, branch, type of stage 10, P in 5..9, f): %s"
      % (npat, sorted(found)), flush=True)
out("C open Frame B patterns are exactly (BR1), (BR2) in the three shapes", found == expect)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B): A and B0 exact; B at 60 "
      "digits after exact elimination; C is an exact enumeration that tests only the coverage of "
      "the case tree of Theorem 122A, not its rules ((E2) for |H| = 3 is Script DU A2/A3). With "
      "ALL PASS, Frame B with w != 1 is empty off (BR1), (BR2), given Theorem 122A and 121A.",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A FAIL:** a constant in Ω or T_λ is wrong, and Lemma 122.2 and the hand values must be redone.
- **B0 FAIL:** a right-Radau pair satisfies K̃ = 0, and (E) survives for b_1 = 0. This would contradict Appendix 4, section 6.
- **B FAIL:** some T_y(n) vanishes at a node set. Then the shapes ending in (E) are candidates (item 10 of the brief), here and in sessions 109 to 121.
- **C FAIL:** the printed patterns differ from (BR1), (BR2). Treat the difference by hand.

ALL PASS confirms Theorem 122A's coverage and its endings, given the hand proofs.

**Expected time.** Under one minute.


---

<!-- session 123, 2026-12-17 04:42, 9 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DV was given to me. Session 122 is refereed and stands, with one transfer checked only at the level of its hypotheses. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, Frame B:
- residual **(BR1) is empty**: two of its three shapes end in a contradiction or in the ending (E), the third in the weight test (R9);
- residual **(BR2) is empty in the shape {6, 8}**, by a new quadrature tool (top-moment lemma) and four hand values.

For b_1 = 0 both results are exact. For b_1 ≠ 0 they rest on hand numbers at the two node sets, which Script DW recomputes. No candidate.

**Established this session.**
- **R [CHECKED].** 122.1(b), (c) and the |H| = 2 list of 122A(b), re-derived. The |H| = 3 transfer of 122A(b) could not be read line by line (see section 2).
- **Lemma 123.1 (ρ-ratio) [PROOF].** In (BR1) with 9, 10 ∈ S: ρ(9) : ρ(10) = b_9h_9²(3h_10 − 2h_9) : b_10h_10³, with h = 1 − c. This re-proves 118.1 in the present frame.
- **Theorem 123A [PROOF of the reduction; endings as before].** (BR1) is empty.
  - Shape {5, 6}: the ψ-lemma with ψ = ρ on stages 7 to 10 forces c_10 = 2u, then (E).
  - Shape {6, 7}: if c_7 ≠ c_6, then C(u) = 0 for b_1 ≠ 0, or a repeated node for b_1 = 0, both impossible by proof. If c_7 = c_6, then (E).
  - Shape {6, 8}: K̃(u, y) = 0 with 2u, y interior weighted nodes, and (R9). The eight terms of (R9) were recomputed by hand and agree with session 118; no sum vanishes.
- **Lemma 123.2 (top moment) [PROOF].** Let V ∈ E_{8−d} have interpretation p, and let m be a polynomial of degree d that vanishes at the node of every weighted stage where V ≠ 0. Then ∫_0^1 p·m = 0.
- **Proposition 123B [PROOF of the reduction; hand values].** (BR2) in shape {6, 8} forces K̃(u, y) = 0 with 2u, y interior weighted nodes, and
  **(TM)** ∫_0^1 t(1 − t)³(t − u)(t − 2u)(t − y)(t + 1 − 2w) dt = 0, with w a third twin.
  Hand values of the integral: −8.35e-4 and +2.49e-4 (u = 0.232706; w = 0.156749, 0.799785); −9.66e-4 and +1.17e-4 (u = 0.441617; w = 0.118164, 0.644171). So this shape is empty. The proof uses no row of N_5.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A, 105A; BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A, 104A, 105A; CO, CS |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1: Frame A | empty: proof; numbers | 119.1–121A |
| same: Frame B off (BR1), (BR2) | empty: proof; numbers; \|H\| = 3 transfer unread | 122.1–122A |
| same: (BR1) | **empty: proof; numbers (DW)** | **123.1, 123A** |
| same: (BR2), shape {6, 8} | **empty: proof; numbers (DW)** | **123.2, 123B** |
| same: (BR2), shapes {5, 6}, {6, 7}; Frame C | open | 122.1, 123.2 |
| \|Z′\| = 5; \|Z′\| = 6 | empty: proof; numbers | 99.1–118B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Open, with the place to start.**
1. **(BR2), shapes {5, 6} and {6, 7}.** Here |H| = 3, H = {k, k′, 11} at node w, 10 ∈ Z′ ∪ H, and the S-stages in 5..9 are {7, 8, 9} or {5, 8, 9}. Tool: 123.2 with m = (t − w)(t − 1) on vectors of E_6 that vanish at the three S-stages; lead in 3.4.
2. **Frame C** (12 ∈ H, ζ = 1): recompute dim E_5 first; 123.2 with m = t − 1 may serve.
3. The |H| = 3 transfer of 122A(b): re-walk it.
4. (Z12-R2) main with κ = 0: gcd(P_12, CD's sextic) = 1.
5. M = 1 leaves, c_12 ≠ 1, Fang's Theorem 2 and strict growth.
6. Numbers pending: DF to DW.

**Glossary to carry.**
- u = c_3, c_4 = 2u, x = c_2, T = supp τ, η = A1_T, μ = b∘η.
- H = weighted stages with η ≠ 0, on one node ζ; S = the other weighted stages besides stage 1. Frames: A (11, 12 ∉ H), B (11 ∈ H), C (12 ∈ H).
- 119.1: Σ_H bη = Σ_H bη² = 0; every V ∈ E_5 equals p(c) + n·cD(c) on S (global form 121.1(a)).
- π = t(t − u)(t − 2u). v³ = π(c) off T and 0 on T; it lies in E_3 and vanishes on stages ≤ 5. f is the first stage with v³_f ≠ 0, λ = c_f, v⁴ = (c − λ)v³ ∈ E_4.
- Z_0 = t²(t − 2u)²/4 and J_3 = ∬π.
- K(u, t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃; K̃(u, 0) = −10u³/63 and K̃(u, 2u) = 20u³D(1 − 2u).
- Ω = −tK/(60D(2u)) and T_λ = K̃ + 15D(2u)t(t − 2u)(t − λ).
- X(v) = A(Av + cv) − cAv (ladder 105.1), and Av⁴ = (c − λ)Av³ − A²v³ + X(v³).
- Pin: an S-stage at 2u where V vanishes fixes n.
- Twins (session 103): K_3 is the P_3 kernel for the weight t(1 − t); G(u, y) = K_3(y, 2u)/60; K_3(1, 2u) = 120C(u). 104.2: 126D(1 − a)K_3(0, a) + K_3(a, a) = −15120D(a)C(a/2). For b_1 ≠ 0 the interior weighted nodes are 2u and its twins; for b_1 = 0 they are the roots of D(1 − t).
- The two node sets (roots of P_12, with DA's weights):
  - u = 0.232706, y = 1.336190, twins 0.156749 (weight 0.24992) and 0.799785 (0.29641); T_y = +0.0019256, −0.0052105;
  - u = 0.441617, y = 0.358927, twins 0.118164 (0.19021) and 0.644171 (0.27691); T_y = −0.0025515, −0.0063191.
- **(E):** 2u, y, n interior weighted nodes with K̃(u, y) = 0 and T_y(n) = 0. For b_1 = 0 it is impossible exactly (Appendix 4, section 6).

**Agenda.** R: settled through 122, except the transfer; 123.1 to 123B unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 9 sessions left): 124 (BR2) {5, 6}, {6, 7} and the transfer; 125 Frame C; 126–127 M = 1 with m = 1; 128 L-L2, L-K, L-M1m3; 129 F and H; 130–131 G in full.

**Where session 124 should start.** Referee 123A, hardest the case c_7 ≠ c_6 of shape {6, 7}, and 123B. Then 3.4.

```json
{"session": 123, "item": "R+E",
 "verdict": "Session 122 refereed, stands (122.1(b),(c) and the |H| = 2 list of 122A(b) re-derived; the |H| = 3 transfer of 122A(b) checked on hypotheses only, 121A's body not visible). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame B (11 in H): residual (BR1) (|H| = 2, H = {k,11}, Delta_2 = delta(e_11 - e_k), rho = a_11 - a_k in N_5, rho(10) != 0, 10 in S) is EMPTY (Theorem 123A; proof down to endings; exact for b_1 = 0, hand numbers at the two node sets for b_1 != 0). Shape {5,6} (P-stages of 5..9): psi = rho on S-stages 7..10 kills Z_0 P_1 + (t-lam) pi P_1 = t(t-2u) P_3, so c_10 = 2u and rho(7..9) = 0, pin, c_7 = lam = y, K~(u,y) = 0, T_y(c_8) = 0: (E). Shape {6,7}: stage 5 pins; c_7 != c_6: psi on c_8, c_9, c_10 kills Z_0, tZ_0, Omega, so by residues K~(u,0) Pi(2u) = K~(u,2u) Pi(0), i.e. Pi(2u) + 126 D(1-2u) Pi(0) = 0, which is C(u) = 0 by 104.2 (b_1 != 0; then K_3(.,2u) has a fourth root 1) or Pi(2u) = 0 (b_1 = 0): impossible by proof; c_7 = c_6 = lam: T_lam(c_8) = 0, lam = c_10 (second divided difference of Z_0/pi = -u^2/(4 prod(n_i - u)) != 0 otherwise), K~(u,lam) = 0: (E). Shape {6,8}: c_5 = 2u, c_7 = y, K~(u,y) = 0, and (R9): b_9 h_9^2 (3h_10 - 2h_9) g(c_9) + b_10 h_10^3 g(c_10) = 0, g = t(t-2u) T_y(t), from Lemma 123.1 (rho(9) : rho(10) = b_9 h_9^2 (3h_10-2h_9) : b_10 h_10^3, re-proving 118.1 via Gamma = Delta_3 - (1+c_10) Delta_2 at columns 10, 9); all eight terms recomputed by hand (+1.798e-5, -3.31e-6; -3.525e-5, -1.396e-5; -2.375e-5, +1.214e-5; +6.598e-5, +3.009e-5), no sum vanishes. Lemma 123.2 (top moment, quadrature only): V in E_{8-d} with interpretation p, m of degree d vanishing at the node of every weighted stage where V != 0, gives int_0^1 p m = 0. Proposition 123B: residual (BR2) (|H| = 3, 10 in Z' or H) in shape {6,8} is empty: c_5 = 2u, c_7 = y, K~(u,y) = 0, A^2 v4 in E_6 vanishes on stages <= 9 and the weighted stages above sit on nodes w, 1, so (TM): int_0^1 t(1-t)^3 (t-u)(t-2u)(t-y)(t+1-2w) dt = 0 with w a third twin; hand values -8.35e-4, +2.49e-4 (u = 0.232706; w = 0.156749, 0.799785), -9.66e-4, +1.17e-4 (u = 0.441617; w = 0.118164, 0.644171). Open in |Z'| = 4, dim W_4 = 1: (BR2) shapes {5,6}, {6,7}; Frame C; the |H| = 3 transfer of 122A(b) to re-walk. Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script DW: identities exact, right-Radau gcd exact, T_y, (R9), (TM) at 60 digits after exact elimination. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 122 except the |H| = 3 transfer of 122A(b) (hypotheses only); 123.1, 123A, 123.2, 123B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: |Z'| = 6, |Z'| = 5, Frame A, Frame B off (BR2), (BR1), and (BR2) in shape {6,8} empty (proof; numbers pending: DF, DH-DL, DQ, DR, DT-DW); open: (BR2) shapes {5,6}, {6,7}, Frame C; (Z12-R2) main kappa = 0 awaits DE A4 / DU A2; M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in the last two sessions", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (BR2) shapes {5,6}, {6,7} with the top-moment lemma 123.2 (lead in 3.4), re-walk the |H| = 3 transfer of 122A(b), then Frame C",
 "all_settled": false}
```

## 2. Check of the previous session

**122.1(b) [CHECKED].**
- |H| = 2: b_kη_k = −b_11η_11 and b_kη_k² = −b_11η_11² give η_k = η_11 and b_k = −b_11.
- An S-stage i at node 1: e_12 − e_i = aκ_4 (no μ-part, by support). So 25b_1 = 1, b_i = −b_12, and D = 0 at the other S-nodes. That leaves at most four effective nodes, which is impossible.
- An S-stage at node 0: e_i − e_1 ∈ N_4 vanishes on Z′ and at stage 12, so it is 0, which is impossible.
- |H| ≤ 3: otherwise at most five nodes, containing 0 and 1.

**122.1(c) [CHECKED].**
- Δ_2 = γμ kills η∘η ∈ E_6, so Σ_H bη³ = 0. With Σ_H bη = Σ_H bη² = 0 and three distinct η-values this forces bη = 0. So |H| = 2.
- ε = Δ_2/δ ∈ N_6 and ρ = εA ∈ N_5 by the module remark; the tops are 11 and ≤ 10.
- ρ(10) = a_{11,10} = b_10h_10²/(2b_11h_w) ≠ 0, from Δ_2(10) = 0.

**122A(b), |H| = 2 [CHECKED].** I re-walked (5, 6), (6, 7) and (6, 8). The arguments are those of 3.2 below with Δ″ in the place of ρ.

**122A(b), |H| = 3 (transfer of 121A) [CHECKED on hypotheses only].**
- The four hypotheses listed in session 122 hold. In particular ω ≠ w by 122.1(b), so Δ″ has exactly one weighted entry, at stage 10.
- I cannot see the body of 121A, so I could not re-walk its 14 shapes.
- One structural difference needs a look. In Frame A the last H-stage is stage 10, and row 11 may use it. Here the carried S-stage is stage 10, and it cannot use stage 11. Any step of 121A that evaluates a vector at stage 10 must be re-read.
- No error found; the transfer stays "unread" in the table.

## 3. Work

### 3.0 Setting

(BR1), from 122.1: 12 stages, order 9, D(1), M = 0, m = 1, |Z′| = 4, dim W_4 = 1.
- H = {k, 11} at node w ≠ 1, with k ≤ 9, η_k = η_11 and b_k = −b_11.
- Δ_2 = δ(e_11 − e_k). ρ = a_11 − a_k ∈ N_5 has top ≤ 10, and 10 ∈ S with ρ(10) ≠ 0.
- P = Z′ ∪ {k} = {2, 3, 4, p_1, p_2}.
- The S-stages are three of 5..9, stage 10 and stage 12, on distinct nonzero nodes. Their four interior nodes are the interior weighted nodes, and D ≠ 0 at each.
- On S every V ∈ E_5 is p(c) + n·cD(c).

**ρ-test.** If V ∈ E_5 vanishes on P and at stage 1, then Σ ρ(s)V_s = 0, summed over the S-stages s ≤ 10. This holds because ρ(11) = ρ(12) = 0.

Degrees: v³ ∈ E_3; v⁴, Av³ ∈ E_4; cv⁴, cAv³, A²v³, Av⁴, X(v³) ∈ E_5.

### 3.1 Lemma 123.1 (ρ-ratio) [PROOF]

**Statement.** In (BR1) with 9 ∈ S: ρ(9)·b_10h_10³ = ρ(10)·b_9h_9²(3h_10 − 2h_9), with h_i = 1 − c_i.

**Proof.** For a polynomial φ, put Δ_φ(j) = Σ_i b_iφ(c_i)a_ij − b_j∫_{c_j}^1 φ. Take φ_2 = (t − c_10)(t − 1). Then Γ := Δ_{φ_2} = Δ_3 − (1 + c_10)Δ_2 under D(1). Γ lies in N_5 = span(ε, ρ) with ε = e_11 − e_k, so Γ = αε + λρ.
- Column 10: only i = 11 contributes, because φ_2(1) = 0. So λρ(10) = b_11φ_2(w)ρ(10) + b_10h_10³/6.
- Column 9: φ_2(c_10) = 0 removes a_{10,9}, and ρ(9) = a_{11,9} because k < 9. So λρ(9) = b_11φ_2(w)ρ(9) + b_9h_9²(3h_10 − 2h_9)/6.

Here ∫_{c_10}^1 φ_2 = −h_10³/6 and ∫_{c_9}^1 φ_2 = −h_9²(3h_10 − 2h_9)/6. Eliminating λ − b_11φ_2(w) gives the claim. ∎

### 3.2 Theorem 123A: (BR1) is empty [PROOF of the reduction; endings: exact for b_1 = 0, numbers for b_1 ≠ 0]

By 122A(c) only three shapes of PP = {p_1, p_2} remain. In each, f = 6: otherwise two S-stages sit at 2u. Put λ = c_6; π(λ) ≠ 0.

**Shape {5, 6}** (S-stages 7, 8, 9, 10).
- The vectors Av³, cAv³, v⁴, cv⁴ vanish on stages ≤ 6, which contain P. Their S-values span Z_0P_1 + (t − λ)πP_1.
- This span is t(t − 2u)[t(t − 2u)P_1 ⊕ (t − u)(t − λ)P_1] = t(t − 2u)P_3. The sum is direct because λ, u ∉ {0, 2u}.
- ψ = (ρ(7), …, ρ(10)) kills it on four distinct nonzero nodes. If no node is 2u, then ψ = 0, against ρ(10) ≠ 0. So one node is 2u and ψ sits there: c_10 = 2u and ρ(7) = ρ(8) = ρ(9) = 0.
- X(v³) and A²v³ vanish on stages ≤ 6. The ρ-test gives X_10 = (A²v³)_10 = 0. This is the pin: X(v³) = 0 and A²v³ = Ω(c) on S.
- Stage 7 ∈ S: X_7 = a_76π(λ)(λ − c_7) = 0 and (Av³)_7 = a_76π(λ) = Z_0(c_7) ≠ 0. So c_7 = λ =: y. Then Ω(y) = 0, that is K̃(u, y) = 0.
- v⁴ vanishes on stages ≤ 7, so (Av⁴)_8 = 0, and T_y(c_8) = 0.
- This is **(E)** with 2u = c_10, y = c_7 and n = c_8.

**Shape {6, 7}** (S-stages 5, 8, 9, 10).
- Stage 5 gives c_5 = 2u and pins: X(v³) = 0 on S.
- The vectors (c − c_7)Av³, A²v³, Av⁴ and (c − λ)(c − c_7)v³ vanish on stages ≤ 7.
- So ψ = (ρ(8), ρ(9), ρ(10)), on the nodes n_1, n_2, n_3 ∉ {0, 2u}, kills (t − c_7)Z_0, (t − λ)Z_0, Ω and (t − λ)(t − c_7)π. Let Π = Π(t − n_i).

*Case c_7 ≠ λ.*
- ψ kills Z_0, tZ_0 and t(t − 2u)K̃. So ψ_i·n_i²(n_i − 2u)² is a multiple of 1/Π′(n_i), and Σ K̃(u, n_i)/(n_i(n_i − 2u)Π′(n_i)) = 0.
- The residues of K̃/(t(t − 2u)Π) sum to zero, because the numerator is cubic and the denominator quintic. So K̃(u, 0)Π(2u) = K̃(u, 2u)Π(0), that is
  Π(2u) + 126D(1 − 2u)Π(0) = 0.
- b_1 = 0: D(1 − 2u) = 0, so Π(2u) = 0 and a node is repeated. ✗
- b_1 ≠ 0: Π is a multiple of K_3(·, 2u). By 104.2, D(2u)C(u) = 0, so C(u) = 0 and K_3(1, 2u) = 0. The cubic K_3(·, 2u) then has the four roots n_1, n_2, n_3, 1. ✗
- No numbers and no node list are used.

*Case c_7 = λ.*
- v⁴ vanishes on stages ≤ 7, so (Av⁴)_8 = 0 and T_λ(c_8) = 0. Also ψ kills (t − λ)πP_1, (t − λ)Z_0 and Ω.
- If λ is not among the n_i: ψ̃ = ψ·(n − λ) ≠ 0 kills π, tπ and Z_0.
  - With no n_i at u, the second divided difference of Z_0/π = (t − u − u²/(t − u))/4 would vanish; it equals −u²/(4Π(n_i − u)) ≠ 0. ✗
  - With n_j = u, ψ̃ sits at u, and Z_0(u) = u⁴/4 ≠ 0. ✗
- So λ = n_s for one s. On the other two nodes ψ·(n − λ) kills πP_1 and Z_0, hence vanishes by the same two steps. So ψ sits at λ, s = 10, and Ω(λ) = 0.
- This is **(E)** with 2u = c_5, y = c_10 = λ and n = c_8.

**Shape {6, 8}** (S-stages 5, 7, 9, 10).
- As in Lemma 122.2: c_5 = 2u, c_7 = λ = y and K̃(u, y) = 0.
- b_1 = 0: 2u and y are distinct right-Radau nodes with K̃ = 0, which is impossible exactly.
- b_1 ≠ 0: this is one of the two node sets, and {c_9, c_10} are the other two twins.
- Av⁴ vanishes on stages ≤ 8 and equals g(c)/(60D(2u)) on S, with g = t(t − 2u)T_y. The ρ-test gives ρ(9)g(c_9) + ρ(10)g(c_10) = 0. With Lemma 123.1:
  **(R9)** b_9h_9²(3h_10 − 2h_9)g(c_9) + b_10h_10³g(c_10) = 0.
- Hand values of the two terms, recomputed here from DA's weights and the T_y values:

| u | (c_9, c_10) | first term | second term |
|---|---|---|---|
| 0.232706 | (0.156749, 0.799785) | +1.798e-5 | −3.31e-6 |
| 0.232706 | (0.799785, 0.156749) | −3.525e-5 | −1.396e-5 |
| 0.441617 | (0.118164, 0.644171) | −2.375e-5 | +1.214e-5 |
| 0.441617 | (0.644171, 0.118164) | +6.598e-5 | +3.009e-5 |

No sum vanishes. ✗

**Endings.** (E) is impossible exactly for b_1 = 0. For b_1 ≠ 0 it needs T_y(n) = 0 at a node set, and the four values are nonzero. ∎

### 3.3 Lemma 123.2 and Proposition 123B

**Lemma 123.2 (top moment) [PROOF].** Let V ∈ E_{8−d} have interpretation p, and let m have degree d and vanish at the node of every weighted stage where V ≠ 0. Then m(c)∘V has degree ≤ 8, so b·(m(c)∘V) = ∫_0^1 m·p. The left side is 0. ∎

**Proposition 123B [PROOF of the reduction; hand values].** (BR2) in shape {6, 8} is empty.
- Setting: H = {k, k′, 11} at node w, with class weight nonzero and w off the S-nodes; 10 ∈ Z′ ∪ H. The S-stages are 5, 7, 9, 12, and f = 6.
- As in 122.2: c_5 = 2u, c_7 = λ = y and K̃(u, y) = 0. This uses only the global form.
- b_1 = 0: impossible exactly.
- b_1 ≠ 0: this is a node set. The interior weighted nodes are 2u, y, c_9 and w, so w is one of the other two twins.
- v⁴ vanishes on stages ≤ 7, so A²v⁴ ∈ E_6 vanishes on stages ≤ 9. The weighted stages above 9 sit on the nodes w and 1.
- Lemma 123.2 with m = (t − w)(t − 1) gives ∫_0^1 P_4·m = 0, where P_4″ = (t − y)π and P_4(0) = P_4′(0) = 0.
- Integrate by parts twice with Q(t) = ∫_t^1 (s − t)m(s)ds = −(1 − t)³(1 + t − 2w)/12. The condition becomes (TM).
- With m_n = ∫t^{n+1}(1 − t)³ = 1/20, 1/60, 1/140, 1/280, 1/504 and the elementary symmetric functions of (u, 2u, y, 2w − 1), the integral is:

| u | w | integral |
|---|---|---|
| 0.232706 | 0.156749 | −8.35e-4 |
| 0.232706 | 0.799785 | +2.49e-4 |
| 0.441617 | 0.118164 | −9.66e-4 |
| 0.441617 | 0.644171 | +1.17e-4 |

The largest single term is about 0.016, so the two small values are 1 to 2 per cent of it. They stand well clear of the rounding of six-digit inputs, about 1e-7. ✗ ∎

### 3.4 Lead for (BR2), shapes {5, 6} and {6, 7} [SKETCH]

For V ∈ E_6 and m = (t − w)(t − 1): Σ_{s ∈ S, s ≤ 9} b_s·m(c_s)·V_s = ∫p_V·m − b_1·w·p_V(0). This is one relation per vector, with no row of N_5.

- **{6, 7}** (S-stages 5, 8, 9; stage 5 pins).
  - Each W ∈ {A²v³, (c − c_7)Av³, Av⁴, (c − λ)(c − c_7)v³} vanishes on stages ≤ 7 and has a known S-value polynomial R_W.
  - AW ∈ E_6 vanishes on stages ≤ 8, and (AW)_9 = a_98R_W(c_8).
  - So κ·R_W(c_8) = ∫(∫_0^t p_W)·m with κ = b_9m(c_9)a_98. That is four equations in κ, λ, c_7 at each u, with the nodes c_8, c_9, w the twins of 2u.
  - Eliminate κ and solve the 3 × 3 system. X(v⁴) gives a further relation.
- **{5, 6}** (S-stages 7, 8, 9; no pin). Stage 7 fixes n for A²v³ (D(c_7) ≠ 0). Then use the same four vectors one stage higher.
- If these systems turn out consistent at some real point, follow item 10 of the brief.

## 4. Computations to run

### Script DW (session 123)

**Purpose.**
- A (exact): the constants K̃(u, 0) and K̃(u, 2u); the span claim of shape {5, 6}; the residue identity; the divided difference of Z_0/π; the integrals of 123.1; the kernel identities (G, C, 104.2); the integration by parts behind (TM).
- B0 (exact): no two distinct right-Radau nodes satisfy K̃ = 0.
- B (exact elimination, then 60 digits): at every real root of the kept factor of Res_y(G, K̃) with three real twins, the weights, T_y(n), both orders of (R9) and both choices of (TM).

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, lam, a, w, c9, c10 = sp.symbols('u y t lam a w c9 c10')
n1, n2, n3, k0, k1, k2, k3 = sp.symbols('n1 n2 n3 k0 k1 k2 k3')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
C = lambda z: 168*z**3 - 112*z**2 + 21*z - 1
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = lambda z: z**2*(z - 2*u)**2/4
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
out("A1 K~(u,0) = -10u^3/63, K~(u,2u) = 20u^3 D(1-2u)",
    sp.expand(Kt.subs(t, 0) + 10*u**3/63) == 0
    and sp.expand(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)) == 0)
ps = [t*(t - 2*u), t**2*(t - 2*u), (t - u)*(t - lam), t*(t - u)*(t - lam)]
M4 = sp.Matrix([[sp.Poly(p, t).coeff_monomial(t**j) for j in range(4)] for p in ps])
ratio = sp.cancel(M4.det()/(u**2*lam*(lam - 2*u)))
out("A2 t(t-2u)P_1 + (t-u)(t-lam)P_1 = P_3: det = const u^2 lam (lam-2u), const = %s" % ratio,
    ratio.is_number and ratio != 0)
N = lambda z: k0 + k1*z + k2*z**2 + k3*z**3
Pi = lambda z: (z - n1)*(z - n2)*(z - n3)
dPi = {n1: (n1 - n2)*(n1 - n3), n2: (n2 - n1)*(n2 - n3), n3: (n3 - n1)*(n3 - n2)}
lhs = sum(N(n)/(n*(n - 2*u)*dPi[n]) for n in (n1, n2, n3))
out("A3 residues: sum N(n_i)/(n_i(n_i-2u)Pi'(n_i)) = (N(0)/Pi(0) - N(2u)/Pi(2u))/(2u)",
    sp.cancel(lhs - (N(0)/Pi(0) - N(2*u)/Pi(2*u))/(2*u)) == 0)
dd = sum(Z0(n)/(pi(n)*dPi[n]) for n in (n1, n2, n3))
out("A4 second divided difference of Z_0/pi = -u^2/(4 prod(n_i-u))",
    sp.cancel(dd + u**2/(4*(n1 - u)*(n2 - u)*(n3 - u))) == 0)
phi2 = (t - c10)*(t - 1)
out("A5 integrals of Lemma 123.1",
    sp.expand(sp.integrate(phi2, (t, c10, 1)) + (1 - c10)**3/6) == 0 and
    sp.expand(sp.integrate(phi2, (t, c9, 1)) + (1 - c9)**2*(3*(1 - c10) - 2*(1 - c9))/6) == 0)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = lambda p, q: sp.expand((sp.Matrix([[p**i for i in range(4)]])*Gm
                             * sp.Matrix([q**j for j in range(4)]))[0])
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
out("A6 K_3(y,2u) = 60 G; K_3(1,2u) = 120 C(u); 104.2",
    sp.expand(K3(y, 2*u) - 60*G) == 0 and sp.expand(K3(1, 2*u) - 120*C(u)) == 0 and
    sp.expand(126*D(1 - a)*K3(0, a) + K3(a, a) + 15120*D(a)*C(a/2)) == 0)
P4 = sp.integrate(sp.integrate(sp.expand((t - y)*pi(t)), (t, 0, t)), (t, 0, t))
TM = sp.integrate(sp.expand(t*(1 - t)**3*(t - u)*(t - 2*u)*(t - y)*(t + 1 - 2*w)), (t, 0, 1))
out("A7 int P_4 (t-w)(t-1) = -(1/12) int t(1-t)^3 (t-u)(t-2u)(t-y)(t+1-2w)",
    sp.expand(sp.integrate(sp.expand(P4*(t - w)*(t - 1)), (t, 0, 1)) + TM/12) == 0)
q = lambda z: D(1 - z)
ddq = sp.cancel((q(y) - q(a))/(y - a))
g0 = sp.gcd(sp.Poly(sp.resultant(ddq, sp.expand(Kt.subs({u: a/2, t: y})), y), a), sp.Poly(q(a), a))
out("B0 exact: no two distinct right-Radau nodes 2u, y with K~(u,y) = 0", g0.degree() == 0)
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam), 'mpmath')
fTM = sp.lambdify((u, y, w), TM, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); okT = okR = okM = okQ = True; pts = 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        if abs(uu) < tiny: continue
        rts = [mp.re(z) for z in mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
               if abs(mp.im(z)) < tiny]
        ys = [z for z in rts if abs(fK(uu, z)) < tiny]
        if len(rts) < 3 or not ys:
            print("   u = %s: not admissible (complex twins or no y)" % mp.nstr(uu, 12), flush=True)
            continue
        for yy in ys:
            tw = [n for n in rts if abs(n - yy) > tiny]
            nodes = [mp.mpf(0), 2*uu, yy, tw[0], tw[1], mp.mpf(1)]
            if min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) < tiny:
                print("   u = %s: repeated node, skipped" % mp.nstr(uu, 12), flush=True); continue
            pts += 1
            V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
            for j in range(6):
                rhs[j] = mp.mpf(1)/(j + 1)
                for i in range(6): V[j, i] = nodes[i]**j
            bw = mp.lu_solve(V, rhs)
            dfc = max(abs(sum(bw[i]*nodes[i]**j for i in range(6)) - mp.mpf(1)/(j + 1))
                      for j in (6, 7, 8))
            okQ = okQ and dfc < mp.mpf(10)**(-40)
            g = lambda n: n*(n - 2*uu)*fT(uu, n, yy)
            print("   u = %s, y = %s, twins %s, weights %s, degree-8 defect %s" % (mp.nstr(uu, 12),
                  mp.nstr(yy, 12), [mp.nstr(n, 9) for n in tw], [mp.nstr(bw[i], 6) for i in range(6)],
                  mp.nstr(dfc, 3)), flush=True)
            for n in tw:
                v = fT(uu, n, yy); okT = okT and abs(v) > mp.mpf(10)**(-6)
                print("      T_y(%s) = %s" % (mp.nstr(n, 9), mp.nstr(v, 8)), flush=True)
            for i9, i10 in ((3, 4), (4, 3)):
                h9, h10 = 1 - nodes[i9], 1 - nodes[i10]
                t1 = bw[i9]*h9**2*(3*h10 - 2*h9)*g(nodes[i9]); t2 = bw[i10]*h10**3*g(nodes[i10])
                okR = okR and abs(t1 + t2) > mp.mpf(10)**(-8)
                print("      (R9) c_9 = %s: terms %s, %s, sum %s" % (mp.nstr(nodes[i9], 9),
                      mp.nstr(t1, 5), mp.nstr(t2, 5), mp.nstr(t1 + t2, 5)), flush=True)
            for ww in tw:
                v = fTM(uu, yy, ww); okM = okM and abs(v) > mp.mpf(10)**(-8)
                print("      (TM) w = %s: %s" % (mp.nstr(ww, 9), mp.nstr(v, 6)), flush=True)
out("B1 node sets found, each a six-node rule exact to degree 8", pts >= 1 and okQ)
out("B2 ending (E): T_y(n) != 0 (expected +0.0019256, -0.0052105; -0.0025515, -0.0063191)", okT)
out("B3 (R9) fails in both orders (expected sums 1.47e-5, -4.92e-5; -1.16e-5, 9.61e-5)", okR)
out("B4 (TM) fails (expected -8.35e-4, 2.49e-4; -9.66e-4, 1.17e-4)", okM)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B): A and B0 exact; B1-B4 at "
      "60 digits after an exact elimination. With ALL PASS, residual (BR1) is empty (Theorem 123A) "
      "and residual (BR2) is empty in shape {6,8} (Proposition 123B), given the hand proofs. "
      "Not decided here: (BR2) in shapes {5,6}, {6,7}; Frame C.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 to A7 FAIL:** the named identity is wrong and the step of 3.1 to 3.3 that uses it must be redone. A3 with A1 and A6 carries the case c_7 ≠ c_6 of shape {6, 7}; A2 carries shape {5, 6}; A7 carries (TM).
- **B0 FAIL:** contradicts Appendix 4, section 6; the b_1 = 0 endings would be open.
- **B2 FAIL:** (E) survives at a node set. Then every shape ending in (E), here and in sessions 109 to 122, is a candidate (item 10 of the brief).
- **B3 FAIL:** (BR1) in shape {6, 8} is a candidate, with nodes c_5 = 2u, c_6 = c_7 = y and the printed order of c_9, c_10.
- **B4 FAIL:** (BR2) in shape {6, 8} is a candidate.
- If the printed values differ from the expected ones but stay nonzero, the conclusions hold and my hand arithmetic is corrected.

ALL PASS confirms the algebra and the endings of 123A and 123B, not the arguments around them.

**Expected time.** Under one minute.


---

<!-- session 124, 2026-12-17 04:54, 12 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DW was given to me. Session 123 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, Frame B, residual (BR2):
- **shape {6, 7} is empty** (Theorem 124A). One sub-case is decided by an exact gcd that is still pending (Script DX), with hand values 0.237 and −9.49 against 0.
- **shape {5, 6} is empty when c_7 = 2u** (Proposition 124B); the rest of {5, 6} is open.

For b_1 = 0 every step is exact. For b_1 ≠ 0 the endings rest on hand numbers. No candidate.

**Established this session.**
- **R [CHECKED].** 123A, shape {6, 7}, case c_7 ≠ c_6 (residue step re-derived). 123B: the kernel Q and one of the four (TM) values recomputed (+1.168e-4).
- **Lemma 124.1 (three-root rule) [PROOF, given the global form 121.1(a) and the (α3) data].** If stage 5 ∈ S sits at 2u and f = 6, a defect of degree 5 that vanishes on stages ≤ 6 is zero. In particular X(v³) = 0, so a_76(λ − c_7) = 0.
- **Lemma 124.2 (top ladder) [PROOF, quadrature only].** In (BR2) with 8, 9 ∈ S: for v ∈ E_4 vanishing on stages ≤ 7, a_98·v_8 = 0. This is the top-moment lemma 123.2 applied to X(v) ∈ D_6.
- **Lemma 124.3 (second node) [PROOF, given 122.1(d), (e)].** In (BR2) with 9 ∈ S, either
  - (i) Δ″(9) = 0, and then 1 + 2c_9 = 3w, which is impossible for b_1 = 0 by BL's resultant Res(D(t), D(3t/2)) ≠ 0; or
  - (ii) θ = c_9, and a stage of Z′ ∪ H with η ≠ 0 sits at node c_9.
- **Theorem 124A [PROOF of the reduction; endings as labelled].** (BR2), shape {6, 7}, is empty.
  - a_76 = 0: K̃(u, c_8) = K̃(u, c_9) = 0 at two twins of 2u. At the two node sets K̃(u, n) = +2.446e-4, −9.848e-4 and −1.4693e-3, −8.5032e-3 at the other twins.
  - a_76 ≠ 0: c_7 = λ, K̃(u, λ) = 0 and T_λ(c_8) = T_λ(c_9) = 0.
    - λ a weighted node: ending (E).
    - λ not a weighted node: impossible by proof for b_1 = 0. For b_1 ≠ 0 it forces w = u, H = {3, 10, 11}, G(u, u) = 0 (CD's sextic) and G(u, (3u − 1)/2) = 0. Hand values of the latter at u = 0.298179 and 0.809039: +0.237 and −9.49. **[NEEDS COMPUTATION: exact gcd, DX A3.]**
- **Proposition 124B [PROOF; same numbers].** (BR2), shape {5, 6}, with c_7 = 2u is empty.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A, 105A; BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A, 104A, 105A; CO, CS |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1: Frame A | empty: proof; numbers | 119.1–121A |
| same: Frame B off (BR2) | empty: proof; numbers; \|H\| = 3 transfer unread | 122.1–123A |
| same: (BR2), shape {6, 8} | empty: proof; numbers | 123.2, 123B |
| same: (BR2), shape {6, 7} | **empty: proof; numbers; one exact gcd pending (DX)** | **124.1–124.3, 124A** |
| same: (BR2), shape {5, 6}, c_7 = 2u | **empty: proof; numbers** | **124B** |
| same: (BR2), shape {5, 6}, c_7 ≠ 2u; Frame C | open | 124.2, 124.3 |
| \|Z′\| = 5; \|Z′\| = 6 | empty: proof; numbers | 99.1–118B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Open, with the place to start.**
1. **(BR2), shape {5, 6}, c_7 ≠ 2u** (S-stages 7, 8, 9; a_76 ≠ 0). Lead in 3.5.
2. **Frame C.** Recompute dim E_5; try 123.2 with m = t − 1 and the second-node computation at the highest S-stage.
3. The |H| = 3 transfer of 122A(b): not re-walked this session either.
4. (Z12-R2) main with κ = 0: gcd(P_12, CD's sextic) = 1.
5. M = 1 leaves, c_12 ≠ 1, Fang's Theorem 2 and strict growth.
6. Numbers pending: DF to DX.

**Glossary to carry** (session 123's, plus the following).
- (BR2): |H| = 3, H = {k, k′, 11} at node w off the S-nodes, class weight nonzero; S has three stages of 5..9 and stage 12; 10 ∈ Z′ ∪ H; N_5 = span(μ, Δ″) with Δ″ = Δ_2 − γμ a zero-sum row on one node θ, top ≤ 10, γ = (1 − w)²/(2η_11).
- Global form: V ∈ E_5 is R(c) + g(c)∘η + g_0·1_T with R = p + n·tD and g ∈ P_2; for V ∈ E_4, g ∈ P_1. Off T, Av³ = Z_0(c) + α_1(c − 2u)η with α_1 = u³/(4η_3).
- TM6: for V ∈ E_6 vanishing on stages ≤ 8, b_9·m(c_9)·V_9 = ∫_0^1 m·p_V with m = (t − w)(t − 1).
- Second node: Δ_2(9) = Δ_3(9) = 0 gives 1 + 2c_9 = 3w.
- T_λ has leading coefficient 8u⁴ + 12D(2u), and T_λ(2u) = −126D(1 − 2u)·T_λ(0), T_λ(0) = −10u³/63.
- At the node sets, 1 − c over the interior nodes is {0.534589, −0.336190, 0.843251, 0.200215} and {0.116766, 0.641073, 0.881836, 0.355829}. No two are in ratio 3 : 2.

**Agenda.** R: settled through 123, except the transfer; 124.1 to 124B unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 8 sessions left): 125 (BR2) {5, 6} and the transfer; 126 Frame C; 127–128 M = 1 with m = 1; 129 L-L2, L-K, L-M1m3; 130 F and H; 131–132 G in full.

**Where session 125 should start.** Referee 124.1 (use of η_3η_4 ≠ 0), the case 7 ∈ T in Step 3 of 124A, and 124.3. Then 3.5.

```json
{"session": 124, "item": "R+E",
 "verdict": "Session 123 refereed, stands (123A shape {6,7} residue step; 123B kernel and one (TM) value recomputed). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame B, residual (BR2) (|H| = 3, 10 in Z' or H): shape {6,7} is EMPTY (Theorem 124A) and shape {5,6} with c_7 = 2u is empty (Proposition 124B); proof down to endings, exact for b_1 = 0, hand numbers for b_1 != 0, one exact gcd pending (Script DX A3). Tools: Lemma 124.1 (three-root rule, from the global form V = R(c) + g(c) eta + g_0 1_T): with stage 5 in S at 2u and f = 6, a degree-5 defect vanishing on stages <= 6 is zero, so X(v3) = 0 and a_76 (lam - c_7) = 0. Lemma 124.2 (top ladder, quadrature only): top-moment 123.2 on X(v) in D_6, v in E_4 vanishing on stages <= 7, gives a_98 v_8 = 0. Lemma 124.3 (second node): if Delta''(9) = 0 then Delta_2(9) = Delta_3(9) = 0 and 1 + 2c_9 = 3w (impossible for b_1 = 0 by Res(D(t), D(3t/2)) != 0); otherwise theta = c_9 with a stage of Z' or H with eta != 0 at node c_9. Proof of 124A: a_76 = 0: Av3 vanishes on stages <= 7, so K~(u,c_8) = 0 and, by a_98 = 0, K~(u,c_9) = 0 at two twins of 2u; at the two node sets K~(u,n) = +2.446e-4, -9.848e-4; -1.4693e-3, -8.5032e-3 at the other twins. a_76 != 0: c_7 = lam, K~(u,lam) = 0, T_lam(c_8) = T_lam(c_9) = 0; lam in {c_8,c_9,w} is ending (E); otherwise T_lam = k(t-lam)(t-c_8)(t-c_9) and T_lam(2u) = -126 D(1-2u) T_lam(0) kills b_1 = 0 by proof, while b_1 != 0 forces Z' = {2,4,6,7}, H = {3,10,11}, w = u, G(u,u) = 0 (CD's sextic) and, by 124.3, G(u,(3u-1)/2) = 0, hand values +0.237 (u = 0.298179) and -9.49 (u = 0.809039). 124B: with c_7 = 2u stage 7 pins and the a_76 = 0 argument applies. Open in |Z'| = 4, dim W_4 = 1: (BR2) shape {5,6} with c_7 != 2u; Frame C; the |H| = 3 transfer of 122A(b) to re-walk. Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script DX: identities and the gcds exact (including a subresultant certificate that K~(u,.) and G(u,.) share only one root on P_12), numbers at 60 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 123 except the |H| = 3 transfer of 122A(b); 124.1, 124.2, 124.3, 124A, 124B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: |Z'| = 6, |Z'| = 5, Frame A, Frame B off (BR2), (BR1), (BR2) shapes {6,8}, {6,7} and {5,6} with c_7 = 2u empty (proof; numbers pending: DF, DH-DL, DQ, DR, DT-DX); open: (BR2) shape {5,6} with c_7 != 2u, Frame C; (Z12-R2) main kappa = 0 awaits DE A4 / DU A2; M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in the last two sessions", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (BR2) shape {5,6} with c_7 != 2u (lead in 3.5: second-node dichotomy 124.3 with the top ladder 124.2), re-walk the |H| = 3 transfer of 122A(b), then Frame C",
 "all_settled": false}
```

## 2. Check of the previous session

**123A, shape {6, 7}, case c_7 ≠ λ [CHECKED].**
- ψ = (ρ(8), ρ(9), ρ(10)) kills Z_0 and tZ_0, so ψ_i·Z_0(n_i) = κ/Π′(n_i) with κ ≠ 0.
- It kills Ω ∝ t(t − 2u)K̃, so Σ K̃(u, n_i)/(n_i(n_i − 2u)Π′(n_i)) = 0.
- The residues of K̃/(t(t − 2u)Π) sum to zero (numerator degree 3, denominator degree 5). That gives K̃(u, 0)Π(2u) = K̃(u, 2u)Π(0), and with the two constants, Π(2u) + 126D(1 − 2u)Π(0) = 0.
- For b_1 ≠ 0, Π ∝ K_3(·, 2u), and 104.2 gives C(u) = 0, a fourth root at 1. For b_1 = 0, Π(2u) = 0. Both ✗.

No gap. With Lemma 124.1 below, X(v³) = 0 holds identically there too, which agrees with the case split.

**123B [CHECKED].**
- With σ = s − t and a = 1 − t: Q(t) = ∫_0^a σ(σ − a)(σ + t − w)dσ = −a⁴/12 − (t − w)a³/6 = −(1 − t)³(1 + t − 2w)/12. ✓
- (TM) at u = 0.441617, w = 0.644171: the symmetric functions of (u, 2u, y, 2w − 1) are 1.972120, 1.351080, 0.389581, 0.040368. The integral is 1/504 − e_1/280 + e_2/140 − e_3/60 + e_4/20 = +1.168e-4. ✓

The reduction of 123B (c_5 = 2u, c_7 = y, A²v⁴ ∈ E_6 vanishing on stages ≤ 9) was re-walked; no error.

## 3. Work

### 3.0 Setting: (BR2), shape {6, 7}

- S = {5, 8, 9, 12}; P-stages 2, 3, 4, 6, 7, 10; H = {k, k′, 11} at node w.
- v³ vanishes on stages ≤ 5 and v³_6 = π(λ) ≠ 0, so λ ∉ {0, u, 2u} and 6 ∉ T.
- Stage 5: Av³ ∈ E_4 is exact on S, so Z_0(c_5) = 0 and c_5 = 2u. Hence w ≠ 2u and 4 ∉ H.
- The interior weighted nodes are 2u, c_8, c_9, w. For b_1 ≠ 0 the last three are the twins of 2u; for b_1 = 0 all four are roots of D(1 − t).
- Stage 6: 0 = (Av³)_6 = Z_0(λ) + α_1(λ − 2u)η_6, so η_6 = −λ²(λ − 2u)η_3/u³ ≠ 0.

### 3.1 Three lemmas

**Lemma 124.1 (three-root rule) [PROOF].** Let V ∈ D_5 vanish on stages ≤ 6. Then V = 0.

*Proof.* V = n·cD(c) + g(c)∘η + g_0·1_T with g ∈ P_2.
- Stage 5 (η_5 = 0): n·2uD(2u) = 0, so n = 0.
- Stages 3, 4, 6 are off T with η ≠ 0, so g(u) = g(2u) = g(λ) = 0. The three nodes are distinct, so g = 0.
- Stage 2 (η_2 = 0): g_0 = 0. ∎

*Consequence.* X(v³) ∈ D_5 vanishes on stages ≤ 6 (ladder 105.1), so X(v³) = 0. Its entry at stage 7 is a_76·π(λ)·(λ − c_7). Hence **a_76 = 0 or c_7 = λ**, whether or not 7 ∈ T. Also Av⁴ = (c − λ)Av³ − A²v³ exactly. On S, with the pin at stage 5: A²v³ = Ω(c) and Av⁴ = c(c − 2u)T_λ(c)/(60D(2u)).

**Lemma 124.2 (top ladder) [PROOF].** Let v ∈ E_4 vanish on stages ≤ 7. Then a_98·v_8 = 0.

*Proof.* X(v) ∈ D_6 vanishes on stages ≤ 8, and X(v)_9 = a_98·v_8·(c_8 − c_9). The weighted stages above 9 sit on the nodes w and 1. Lemma 123.2 with m = (t − w)(t − 1) and interpretation 0 gives b_9·m(c_9)·X(v)_9 = 0. Here b_9 ≠ 0, c_9 ∉ {w, 1} and c_8 ≠ c_9. ∎

The same holds in shape {5, 6} (S-stages 7, 8, 9).

**Lemma 124.3 (second node) [PROOF].** In (BR2) with 9 ∈ S:
- (i) if Δ″(9) = 0, then 1 + 2c_9 = 3w;
- (ii) otherwise θ = c_9, and supp Δ″ contains a stage of (Z′ ∪ H) ∖ {11} at node c_9 with η ≠ 0.

*Proof.* Δ_2 = Δ″ + γμ, and Δ_3 ∈ N_5 = span(μ, Δ″). Since μ(9) = 0, Δ″(9) = 0 gives Δ_2(9) = Δ_3(9) = 0.
- Put Σ = Σ_{h ∈ H, h > 9} b_h·a_{h,9} and h_9 = 1 − c_9. D(1) at column 9: Σ + b_12·a_{12,9} = b_9h_9.
- Then Δ_2(9) = (w − 1)Σ + b_9h_9²/2 and Δ_3(9) = (w² − 1)Σ + b_9h_9²(2 + c_9)/3.
- Eliminating Σ: Δ_3(9) = b_9h_9²(1 + 2c_9 − 3w)/6. This is (i).
- For (ii): Δ_2 kills η∘η ∈ E_6, so Δ″·η² = −γΣ_H bη³ ≠ 0 (122.1(c)). So Δ″ meets a stage with η ≠ 0; such stages lie in Z′ ∪ H, and Δ″(11) = 0. ∎

*Remark.* For b_1 = 0, (i) puts two roots of D in ratio 3 : 2, against BL's Res(D(t), D(3t/2)) ≠ 0.

### 3.2 Theorem 124A: (BR2) in shape {6, 7} is empty

**Step 1.** By 124.1, a_76 = 0 or c_7 = λ.

**Step 2 (a_76 = 0) [PROOF; ending numeric for b_1 ≠ 0].**
- (Av³)_7 = a_76π(λ) = 0, so Av³ ∈ E_4 vanishes on stages ≤ 7 and A²v³ on stages ≤ 8. Hence Ω(c_8) = 0, that is K̃(u, c_8) = 0.
- 124.2 with v = Av³, where v_8 = Z_0(c_8) ≠ 0: a_98 = 0. Then (A²v³)_9 = 0, so K̃(u, c_9) = 0.
- b_1 = 0: K̃ = 0 at a pair of distinct right-Radau nodes; impossible exactly (Appendix 4, section 6).
- b_1 ≠ 0: u is a root of P_12 and K̃(u, ·) must vanish at two twins. From K̃(u, n) = T_y(n) − 15D(2u)n(n − 2u)(n − y):

| u | n | 15D(2u)·n(n − 2u)(n − y) | K̃(u, n) |
|---|---|---|---|
| 0.232706 | 0.156749 | +0.0016810 | +2.446e-4 |
| 0.232706 | 0.799785 | −0.0042257 | −9.848e-4 |
| 0.441617 | 0.118164 | −0.0010822 | −1.4693e-3 |
| 0.441617 | 0.644171 | +0.0021841 | −8.5032e-3 |

The last value was also recomputed from the definition of K: −8.502e-3. No second twin is a root. ✗

**Step 3 (a_76 ≠ 0, c_7 = λ).**
- *R(λ) = 0 for every V ∈ E_5 vanishing on stages ≤ 7.*
  - If 7 ∉ T: a_76π(λ) = α_1(λ − 2u)(η_7 − η_6), so η_7 ≠ η_6; V_6 = V_7 = 0 gives g(λ) = 0 and R(λ) = 0.
  - If 7 ∈ T (so λ = x): stage 2 gives Z_0(x) + g_0 = 0 for Av³, hence (Av³)_7 = α_1(x − 2u)η_7 ≠ 0 and η_7 ≠ 0. Then V_2 = V_7 = 0 give g(x) = 0, and V_6 = 0 gives R(x) = 0.
- With V = A²v³: Ω(λ) = 0, so **K̃(u, λ) = 0** and T_λ(λ) = 0.
- v⁴ vanishes on stages ≤ 7, so (Av⁴)_8 = 0. By 124.2, a_98·v⁴_8 = 0, so (Av⁴)_9 = 0. Hence **T_λ(c_8) = T_λ(c_9) = 0**.

*Case λ ∈ {c_8, c_9, w}.* Then y = λ is an interior weighted node with K̃(u, y) = 0, and T_y vanishes at another twin. This is (E). ✗ (Exact for b_1 = 0; the four T_y values for b_1 ≠ 0.)

*Case λ ∉ {c_8, c_9, w}.* T_λ is a cubic with the distinct roots λ, c_8, c_9; it is not zero because T_λ(0) = −10u³/63.
- b_1 = 0 **[PROOF]**: T_λ(2u) = 20u³D(1 − 2u) = 0, so 2u ∈ {λ, c_8, c_9}. ✗
- b_1 ≠ 0:
  - Stages 6, 7 are not at node w, so both lie in Z′. Then H = {3, 10, 11} (4 ∉ H), **w = u**, Z′ = {2, 4, 6, 7}.
  - u is a twin of 2u: G(u, u) = 0, which is CD's sextic. Its real roots are u = 0.298179 and 0.809039.
  - Lemma 124.3(ii) is excluded: the stages of Z′ ∪ H with η ≠ 0 sit at u, 2u, λ (and η_2 = 0), none at c_9. So (i) holds: c_9 = (3u − 1)/2 must be a twin of 2u, that is **G(u, (3u − 1)/2) = 0**.
  - Hand values (coefficients of G(u, ·), checked by G(u, u) ≈ 0):

| u | G(u, y) | (3u − 1)/2 | G there |
|---|---|---|---|
| 0.298179 | −5.545y³ + 6.891y² − 1.947y + 0.1147 | −0.052732 | +0.237 |
| 0.809039 | 751.41y³ − 1085.12y² + 443.29y − 46.29 | 0.713559 | −9.49 |

  Neither vanishes. ✗ **[NEEDS COMPUTATION: gcd(G(u, u), G(u, (3u − 1)/2)) = 1, exact, DX A3.]**
  - Two independent tests are printed by DX Part C: the two values of λ from T_λ(c_8) = 0 and T_λ(c_9) = 0 with K̃(u, λ); and the λ fixed by (TM) for A²v⁴ with w = u. ∎

### 3.3 Proposition 124B: (BR2) in shape {5, 6} with c_7 = 2u is empty [PROOF; numbers of Step 2]

Here S = {7, 8, 9, 12} and f = 6.
- Stage 7 ∈ S: a_76π(λ) = (Av³)_7 = Z_0(2u) = 0, so a_76 = 0. Av³ vanishes on stages ≤ 7 and A²v³ on stages ≤ 8.
- Stage 7 pins A²v³: it equals Ω(c) on S. So K̃(u, c_8) = 0.
- 124.2 with v = Av³ gives a_98 = 0, hence K̃(u, c_9) = 0.
- 2u, c_8, c_9, w are the interior weighted nodes. The ending is that of Step 2. ∎

### 3.4 What the lemmas rest on

- 124.1: the global form 121.1(a) (dim N_5 = 2, 122.1(e)); η_3η_4 ≠ 0 and 3, 4 ∉ T; D(2u) ≠ 0 at an interior weighted node.
- 124.2: the quadrature conditions and the ladder 105.1 only.
- 124.3: N_5 = span(μ, Δ″) and the form of Δ″ (122.1(d)); Σ_H bη³ ≠ 0 (122.1(c)).
- 124A does not use "10 ∈ Z′ ∪ H" beyond 10 ∉ S.

### 3.5 Lead for (BR2), shape {5, 6}, c_7 ≠ 2u [SKETCH]

Here a_76 = Z_0(c_7)/π(λ) ≠ 0, and there is no pin unless 2u ∈ {c_8, c_9}.
- **Dichotomy 124.3 at stage 9.**
  - (i): 1 + 2c_9 = 3w, exact ✗ for b_1 = 0. For b_1 ≠ 0, c_9 and w are twins with 2(1 − c_9) = 3(1 − w). That is one equation in w, D((3w − 1)/2)·D(1 − w) = D(w)·D((3 − 3w)/2), with the trivial root w = 1. It leaves finitely many six-node rules, independent of u.
  - (ii): θ = c_9, and every V ∈ E_5 vanishing on Z′ and on the Z′-stages at node c_9 has V_9 = 0.
- **Column 8.** If also Δ″(8) = 0, the same computation gives b_9·a_98·(1 − c_9)(c_9 − w) = −b_8(1 − c_8)²(3w − 1 − 2c_8)/6. Under (i) the right side is ≠ 0, so a_98 ≠ 0. By 124.2 every v ∈ E_4 vanishing on stages ≤ 7 then vanishes at stage 8.
  - If c_7 = λ, this forces c_8 = u.
  - Otherwise Z_0/((t − λ)π) takes equal values at c_7 and c_8.
- Then W_0 = Av³ − θ*v⁴ (or v⁴) vanishes on stages ≤ 8, AW_0 ∈ E_5 on stages ≤ 9, and A²W_0 ∈ E_6 on stages ≤ 10, with one (TM) equation. On each rule of (i) this is a finite system in (u, λ).
- If it proves consistent at a real point, follow item 10 of the brief.

## 4. Computations to run

### Script DX (session 124)

**Purpose.**
- A (exact): the algebra of 124.3; the kernel Q; the constants of T_λ; BL's resultant; G(u, u) = CD's sextic and the gcd that decides the last case of 124A.
- B0, B1 (exact): no right-Radau pair with K̃ = 0; a subresultant certificate that on the kept factor of Res_y(G, K̃) the cubics G(u, ·) and K̃(u, ·) share only one root (Step 2 and 124B).
- B2 (60 digits): at each node set, K̃(u, n) and T_y(n) at the other twins.
- C (60 digits): at the real roots of CD's sextic, the three tests of the case w = u.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, lam, w, s, Sg, b9, c9 = sp.symbols('u y t lam w s Sg b9 c9')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
Tl = sp.expand(Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam))
h9 = 1 - c9
d2 = (w - 1)*Sg + b9*h9 - b9*(1 - c9**2)/2
d3 = (w**2 - 1)*Sg + b9*h9 - b9*(1 - c9**3)/3
Ssol = sp.solve(d2, Sg)[0]
out("A1 second node: Delta_2(9) = 0 gives Delta_3(9) = b9 (1-c9)^2 (1+2c9-3w)/6",
    sp.simplify(d3.subs(Sg, Ssol) - b9*h9**2*(1 + 2*c9 - 3*w)/6) == 0)
out("A2 kernel Q(t) = -(1-t)^3 (1+t-2w)/12",
    sp.expand(sp.integrate(sp.expand((s - t)*(s - w)*(s - 1)), (s, t, 1))
              + (1 - t)**3*(1 + t - 2*w)/12) == 0)
CD = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
Guu = sp.Poly(sp.expand(G.subs(y, u)), u)
G32 = sp.Poly(sp.expand(G.subs(y, (3*u - 1)/2)), u)
gA = sp.gcd(Guu, G32)
print("   G(u,u)/CD =", sp.cancel(Guu.as_expr()/CD), "; gcd degree", gA.degree(), flush=True)
out("A3 exact: G(u,u) = CD's sextic and gcd(G(u,u), G(u,(3u-1)/2)) = 1 (last case of 124A)",
    sp.cancel(Guu.as_expr()/CD).is_number and gA.degree() == 0)
out("A4 T_lam(0) = -10u^3/63, T_lam(2u) = -126 D(1-2u) T_lam(0), lead = 8u^4 + 12 D(2u)",
    sp.expand(Tl.subs(t, 0) + 10*u**3/63) == 0 and
    sp.expand(Tl.subs(t, 2*u) + 126*D(1 - 2*u)*Tl.subs(t, 0)) == 0 and
    sp.expand(sp.Poly(Tl, t).LC() - 8*u**4 - 12*D(2*u)) == 0)
r32 = sp.resultant(D(t), D(R(3, 2)*t), t)
out("A5 Res(D(t), D(3t/2)) != 0 (124.3(i) for b_1 = 0): %s" % r32, r32 != 0)
q = lambda z: D(1 - z)
a = sp.Symbol('a')
ddq = sp.cancel((q(y) - q(a))/(y - a))
g0 = sp.gcd(sp.Poly(sp.resultant(ddq, sp.expand(Kt.subs({u: a/2, t: y})), y), a), sp.Poly(q(a), a))
out("B0 exact: no two distinct right-Radau nodes 2u, y with K~(u,y) = 0", g0.degree() == 0)
Kty = sp.expand(Kt.subs(t, y))
Res = sp.resultant(G, Kty, y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
sub1 = [p for p in sp.subresultants(G, Kty, y) if sp.degree(p, y) == 1]
ok1 = len(sub1) == 1
if ok1:
    lc1 = sp.Poly(sp.fraction(sp.together(sp.Poly(sub1[0], y).LC()))[0], u)
    ok1 = all(sp.gcd(pf, lc1).degree() == 0 for pf in keep)
out("B1 exact: on the kept factor, G(u,.) and K~(u,.) share one root only (Step 2, 124B)", ok1)
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), Tl, 'mpmath')
fD = sp.lambdify(t, D(t), 'mpmath')
fG = sp.lambdify((u, y), G, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); tol = mp.mpf(10)**(-8)
def twins(uu):
    return mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
okK = okT = okH = True; pts = 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        rts = twins(uu)
        if abs(uu) < tiny or any(abs(mp.im(z)) > tiny for z in rts): continue
        rts = [mp.re(z) for z in rts]
        for yy in [z for z in rts if abs(fK(uu, z)) < tiny]:
            tw = [n for n in rts if abs(n - yy) > tiny]
            if len(tw) != 2: continue
            pts += 1
            print("   u = %s, y = %s" % (mp.nstr(uu, 12), mp.nstr(yy, 12)), flush=True)
            for n in tw:
                kv, tv = fK(uu, n), fT(uu, n, yy)
                okK = okK and abs(kv) > tol; okT = okT and abs(tv) > tol
                print("      twin %s: K~ = %s, T_y = %s" % (mp.nstr(n, 9), mp.nstr(kv, 8),
                      mp.nstr(tv, 8)), flush=True)
            hs = [1 - 2*uu, 1 - yy, 1 - tw[0], 1 - tw[1]]
            for i in range(4):
                for j in range(4):
                    if i != j: okH = okH and abs(2*hs[i] - 3*hs[j]) > tol
out("B2 node sets found; K~(u,n) != 0 at the other twins (expected 2.446e-4, -9.848e-4; "
    "-1.4693e-3, -8.5032e-3) and T_y(n) != 0", pts >= 1 and okK and okT)
out("B3 no two interior nodes of a node set have 1-c in ratio 3:2", okH)
okC = True
intg = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
base = t*(1 - t)**3*(t - u)*(t - 2*u)*(t + 1 - 2*u)
fL = sp.lambdify(u, intg(t*base)/intg(base), 'mpmath')
for r in sp.real_roots(sp.Poly(CD, u)):
    uu = mp.mpf(str(sp.N(r, 70)))
    rts = twins(uu)
    oth = [z for z in rts if abs(z - uu) > tiny]
    va = fG(uu, (3*uu - 1)/2)
    print("   CD root u = %s: G(u,(3u-1)/2) = %s; other twins %s" % (mp.nstr(uu, 12),
          mp.nstr(va, 8), [mp.nstr(z, 10) for z in oth]), flush=True)
    lsol = [z + fK(uu, z)/(15*fD(2*uu)*z*(z - 2*uu)) for z in oth]
    vb = [abs(lsol[0] - lsol[1]), abs(fK(uu, lsol[0]))]
    ltm = fL(uu)
    vc = [abs(ltm - lsol[0]), abs(fK(uu, ltm))]
    print("      lam from T_lam(c_8), T_lam(c_9): %s, %s; K~(u,lam) = %s; (TM) lam = %s, K~ = %s"
          % (mp.nstr(lsol[0], 10), mp.nstr(lsol[1], 10), mp.nstr(fK(uu, lsol[0]), 6),
             mp.nstr(ltm, 10), mp.nstr(fK(uu, ltm), 6)), flush=True)
    okC = okC and abs(va) > tol and max(vb) > tol and max(vc) > tol
out("C1 case w = u of 124A fails three independent tests (expected G = 0.237, -9.49)", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B, residual (BR2)): A, B0, B1 "
      "exact; B2, B3, C1 at 60 digits after exact elimination. With ALL PASS, shape {6,7} is "
      "empty (Theorem 124A) and shape {5,6} with c_7 = 2u is empty (Proposition 124B), given the "
      "hand proofs. Not decided here: shape {5,6} with c_7 != 2u; Frame C.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1, A2, A4 FAIL:** the named identity is wrong; redo 124.3 (A1), the (TM) kernel (A2) or the b_1 = 0 step of the last case (A4).
- **A3 FAIL:** if G(u, u) is not CD's sextic, session 121's identity is wrong. If the gcd is nontrivial, the case w = u of 124A survives the second-node test at a root of CD's sextic; then C1 decides, and if C1 also fails this is a candidate (item 10): Z′ = {2, 4, 6, 7}, H = {3, 10, 11}, w = u, c_6 = c_7 = λ.
- **A5, B0 FAIL:** contradict BL and Appendix 4, section 6.
- **B1 or B2 FAIL:** K̃(u, ·) vanishes at two twins at some root; then Step 2 of 124A and 124B are open there (a_76 = 0, a_98 = 0, c_5 or c_7 at 2u).
- **B3 FAIL:** only weakens the cross-check for 123B noted in the glossary; no theorem uses it.
- Printed values that differ from the expected ones but stay nonzero correct my hand arithmetic and leave the conclusions.

ALL PASS confirms the algebra and the endings of 124A and 124B, not the arguments around them.

**Expected time.** Under one minute.


---

<!-- session 125, 2026-12-17 05:04, 10 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DX was given to me. Session 124 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, Frame B, residual (BR2): **shape {5, 6} is empty** (Theorem 125A). With 123B (shape {6, 8}), 124A (shape {6, 7}) and 124B, **(BR2) is empty, and so is Frame B**, given the |H| = 3 transfer of 122A(b), which I still cannot read. For b_1 = 0 every step is exact. For b_1 ≠ 0 the endings rest on hand numbers, with one new exact gcd pending (Script DY A5). No candidate.

**Established this session.**
- **R [CHECKED].** 124.1, the case 7 ∈ T in Step 3 of 124A, 124.3 with all constants, and the last case of 124A (H = {3, 10, 11}, w = u).
- **Lemma 125.1 (no twins) [PROOF, given 122.1(c), (d), (e) as quoted in 124.3].** In (BR2), two different stages i, j ≠ 11 never have the same node, the same η and the same value of 1_T. Consequences: c_5 = 2u; η_4 ≠ η_5 if 5 ∉ T; x = 2u and η_5 ≠ 0 if 5 ∈ T.
- **Lemma 125.2 (virtual pin) [PROOF, given the global form and the form of Av³].** In (BR2) with 5 ∉ S, every V ∈ E_5 vanishing on stages 1, 2, 4, 5 has R(0) = R(2u) = 0 and g(2u) = 0. Hence, with no weighted stage at 2u:
  - D(2u) ≠ 0, and A²v³ = Ω(c) on S;
  - if v³_6 ≠ 0, then X(v³) = 0.
- **Theorem 125A [PROOF of the reduction; endings as labelled].** (BR2), shape {5, 6}, with c_7 ≠ 2u:
  - c_6 = c_7 = y, K̃(u, y) = 0, 6 ∈ Z′, and w ∈ {2u, u};
  - w = 2u: T_y(c_8) = 0, which is ending (E). ✗
  - w = u (H = {3, 10, 11}, Z′ = {2, 4, 5, 6}): either 2u ∈ {c_8, c_9}, which is ending (E2) ✗, or T_y = k(t − y)(t − c_8)(t − c_9) together with 1 + 2c_9 = 3u.
    - b_1 = 0: two roots of D in ratio 3 : 2, ✗ exactly (BL).
    - b_1 ≠ 0: the first condition is exactly G(u, 0) = 0 (2u is a twin of 0), so u ≈ 0.12305, 0.28306 or 0.42722; the second needs φ((3u − 1)/2) = φ(u) with φ = D(t)/D(1 − t). Hand values (φ(u), φ((3u − 1)/2)): (−0.700, +1.867), (−22.8, +2.99), (+0.126, +0.038). ✗ **[NEEDS COMPUTATION: exact gcd, DY A5.]**
- **Remark 125.3 (universal pin) [PROOF under the hypotheses of 125.1].** In every (B-II) configuration with c_5 = 2u, A²v³ = Ω(c) on S and D(2u) ≠ 0; if f ≥ 6, X(v³) vanishes on S. This removes the pin hypothesis of 121.1(e) and is the tool for re-walking the transfer.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A, 105A; BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A–105A; CO, CS |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1: Frame A | empty: proof; numbers | 119.1–121A |
| same: Frame B off (BR2) | empty: proof; numbers; \|H\| = 3 transfer unread | 122.1–123A |
| same: (BR2) | **empty: proof; numbers; exact gcds pending (DX A3, DY A5)** | 123B, 124A, 124B, **125.1, 125.2, 125A** |
| same: Frame C | open | 119.1 |
| \|Z′\| = 5; \|Z′\| = 6 | empty: proof; numbers | 99.1–118B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Open, with the place to start.**
1. **Frame C** (12 ∈ H, ζ = 1). Recompute dim N_5 and the global form first; then test whether 125.1 and 125.2 hold there.
2. **The transfer of 122A(b)** (branch (B-II), |H| = 3, 10 ∈ S). Re-prove it from 125.3: with the universal pin, each shape should end in (E) or (E2) by the S-run argument.
3. (Z12-R2) main with κ = 0: gcd(P_12, CD's sextic) = 1.
4. The M = 1 leaves, c_12 ≠ 1, Fang's Theorem 2 and strict growth.
5. Numbers pending: DF to DY.

**Glossary to carry.**
- π = t(t − u)(t − 2u); v³ = π(c) − π(x)·1_T; v⁴ = (c − λ)v³ with λ = c_6; Z_0 = t²(t − 2u)²/4; J_3 = ∫Z_0 = t³(3t² − 15ut + 20u²)/60.
- K(u, t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃; Ω = J_3 − ν·tD = −tK/(60D(2u)), ν = 2u⁴/(15D(2u)).
- T_λ = K̃ + 15D(2u)t(t − 2u)(t − λ); (t − λ)Z_0 − Ω = t(t − 2u)T_λ/(60D(2u)); T_λ(0) = −10u³/63; T_λ(2u) = −126D(1 − 2u)T_λ(0).
- Global form: V ∈ E_5 is R(c) + g(c)∘η + g_0·1_T, R = p + n·tD, g ∈ P_2. Av³ = Z_0(c) + α_1(c − 2u)∘η − Z_0(x)·1_T, α_1 = u³/(4η_3).
- H = weighted stages with η ≠ 0 (one node w); S = the other weighted stages after stage 1; P = Z′ ∪ (H ∖ {11}).
- Twins: nodes a ≠ b with φ(a) = φ(b), φ = D(t)/D(1 − t); equivalently G(a/2, b) = 0, G(u, y) = K_3(y, 2u)/60. For b_1 ≠ 0 the interior weighted nodes are pairwise twins; for b_1 = 0 they are the roots of D(1 − t).
- (E): 2u, y, n interior weighted nodes, K̃(u, y) = 0, T_y(n) = 0. (E2): u, 2u, y interior weighted nodes, K̃(u, y) = 0. Both are impossible exactly for b_1 = 0. For b_1 ≠ 0 they fail at the two node sets (u = 0.232706, 0.441617): T_y(n) = +0.0019256, −0.0052105, −0.0025515, −0.0063191, and u is no twin of 2u.
- Top ladder 124.2: a_98·v_8 = 0 for v ∈ E_4 vanishing on stages ≤ 7 (stages 8, 9 ∈ S, 10 ∉ S). Second node 124.3: Δ″(9) = 0 gives 1 + 2c_9 = 3w.

**Agenda.** R: settled through 124, except the transfer; 125.1 to 125A unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 7 sessions left): 126 Frame C; 127 the transfer by 125.3, and Frame C's rest; 128–129 M = 1 with m = 1, counts for L-L2, L-K, L-M1m3; 130 F and H; 131–132 G in full.

**Where session 126 should start.** Referee 125.1 (the step α = 0) and the case w = u of 125A (the relation Π_u(2u) + 126D(1 − 2u)Π_u(0) = 0 and its reduction to G(u, 0) = 0). Then Frame C.

```json
{"session": 125, "item": "R+E",
 "verdict": "Session 124 refereed, stands (124.1, the case 7 in T of 124A Step 3, 124.3 with constants, the case w = u of 124A). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame B, residual (BR2) (|H| = 3, 10 in Z' or H): shape {5,6} is EMPTY (Theorem 125A), so with 123B, 124A, 124B (BR2) is empty and Frame B is empty given the still unread |H| = 3 transfer of 122A(b). Proof down to endings; exact for b_1 = 0; hand numbers for b_1 != 0; one new exact gcd pending (Script DY A5). Tools: Lemma 125.1 (no twins): in (BR2) two stages i, j != 11 never share node, eta and 1_T (else e_i - e_j in N_5 = span(mu, Delta''), alpha = 0 at stage 11, and Delta''.eta^2 = 0 against -gamma sum_H b eta^3 != 0); hence c_5 = 2u, eta_4 != eta_5 if 5 not in T, x = 2u and eta_5 != 0 if 5 in T. Lemma 125.2 (virtual pin): with 5 not in S, every V in E_5 vanishing on stages 1,2,4,5 has R(0) = R(2u) = 0, g(2u) = 0; so D(2u) != 0 and A^2 v3 = Omega(c) on S with no weighted stage at 2u, and X(v3) = 0 when v3_6 != 0. Proof of 125A (c_7 != 2u; c_7 = 2u is 124B): X(v3) = 0 and a_76 != 0 give c_6 = c_7 = y, Omega(c_7) = 0 gives K~(u,y) = 0, so 6 in Z' and w in {2u,u}; v4 vanishes on stages <= 7, (Av4)_8 = 0 gives c_8 (c_8 - 2u) T_y(c_8) = 0. w = 2u: ending (E). w = u (H = {3,10,11}, Z' = {2,4,5,6}): c_8 or c_9 = 2u is ending (E2); otherwise the top ladder 124.2 gives a_98 = 0, T_y = k(t-y)(t-c_8)(t-c_9), and 124.3 gives 1 + 2c_9 = 3u; b_1 = 0: two roots of D in ratio 3:2, impossible exactly (BL); b_1 != 0: T_y(2u) = -126 D(1-2u) T_y(0) with the identity K_3(2u,u) + 126 D(1-2u) K_3(0,u) = (79380/u) D(1-u) (D(2u) - 5 D(1-2u)) and D(2u) - 5D(1-2u) = (4u/21) G(u,0) forces G(u,0) = 0 (2u a twin of 0; u = 0.12305, 0.28306, 0.42722), and (3u-1)/2 must be a twin of u: hand values (phi(u), phi((3u-1)/2)), phi = D(t)/D(1-t): (-0.700, +1.867), (-22.8, +2.99), (+0.126, +0.038), never equal. Remark 125.3 (universal pin): in every (B-II) configuration A^2 v3 = Omega(c) on S and X(v3) vanishes on S when f >= 6, with no pin hypothesis; tool for re-walking the transfer. Open in |Z'| = 4, dim W_4 = 1: Frame C; the transfer of 122A(b). Also open: M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script DY: identities and gcds exact, numbers at 60 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 124 except the |H| = 3 transfer of 122A(b); 125.1, 125.2, 125A, 125.3 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: |Z'| = 6, |Z'| = 5, Frame A, Frame B including (BR2) empty (proof; numbers and exact gcds pending: DF, DH-DL, DQ, DR, DT-DY; transfer of 122A(b) unread); open: Frame C; (Z12-R2) main kappa = 0 awaits DE A4 / DU A2; M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in sessions 131-132", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: Frame C (12 in H, zeta = 1): recompute dim N_5 and the global form, test 125.1 and 125.2 there; then re-prove the |H| = 3 transfer of 122A(b) with the universal pin 125.3",
 "all_settled": false}
```

## 2. Check of the previous session

**124.1 [CHECKED].** V = n·cD(c) + g(c)∘η + g_0·1_T ∈ D_5, vanishing on stages ≤ 6, in shape {6, 7}.
- Stage 5 ∈ S at 2u gives n·2uD(2u) = 0. D(2u) ≠ 0 because 2u is an interior weighted node: for b_1 ≠ 0 by 108.1(c); for b_1 = 0 because D(1 − 2u) = 0 and D(t), D(1 − t) have no common root (DY A6 certifies this).
- Stages 3, 4, 6 are off T with η ≠ 0, so g has three roots and is zero; stage 2 gives g_0 = 0. ✓

**124A, Step 3, case 7 ∈ T [CHECKED].** Then λ = c_7 = x. The global form of Av³ gives (Av³)_7 = α_1(x − 2u)η_7, and this equals a_76π(λ) ≠ 0, so η_7 ≠ 0. For V vanishing on stages ≤ 7: V_2 = R(x) + g_0 and V_7 = R(x) + g(x)η_7 + g_0 give g(x) = 0; V_6 = R(x) + g(x)η_6 gives R(x) = 0. ✓

**124.3 [CHECKED].** With Σ = Σ_{h ∈ H, h > 9} b_h·a_{h,9} and D(1) at column 9:
- Δ_2(9) = (w − 1)Σ + b_9h_9²/2 and Δ_3(9) = (w² − 1)Σ + b_9h_9²(2 + c_9)/3;
- eliminating Σ gives Δ_3(9) = b_9h_9²(1 + 2c_9 − 3w)/6. ✓
- (ii): Σ_H bη³ ≠ 0 holds because three distinct η-values with Σbη = Σbη² = Σbη³ = 0 would force bη = 0 on H. ✓

**124A, last case [CHECKED].** With P = {2, 3, 4, 6, 7, 10}, 4 ∉ H and 6, 7 ∈ Z′, the only pair is {3, 10}, so w = u. Alternative (ii) of 124.3 would need a stage at node c_9 among nodes u, 2u, λ; none exists. ✓

No error found. The hand values 0.237 and −9.49 were not recomputed.

## 3. Work

### 3.0 Setting: (BR2), shape {5, 6}

- S = {7, 8, 9, 12}; P = {2, 3, 4, 5, 6, 10}; H = {k, k′, 11} at node w, with {k, k′} ⊂ P and w ≠ 1.
- The S-nodes c_7, c_8, c_9 are distinct, nonzero, and different from w and 1.
- f = 6 (121.1(d): f ∈ P and 6 ≤ f ≤ 8). So v³ vanishes on stages ≤ 5, v³_6 = π(λ) ≠ 0, λ ∉ {0, u, 2u}, 6 ∉ T.
- Facts used from 122.1, as quoted in 124.3: N_5 = span(μ, Δ″); Δ″(11) = 0; Δ″·η² = −γΣ_H bη³ ≠ 0.

### 3.1 Lemma 125.1 (no twins) [PROOF]

**Statement.** Let i ≠ j be stages different from 11 with c_i = c_j, η_i = η_j and 1_T(i) = 1_T(j). This is impossible.

*Proof.* By the global form every V ∈ E_5 has V_i = V_j, so e_i − e_j ∈ N_5 and e_i − e_j = αμ + βΔ″. At stage 11 the left side is 0, μ(11) = b_11η_11 ≠ 0 and Δ″(11) = 0, so α = 0. Then Δ″ is a multiple of e_i − e_j, and Δ″·η² is a multiple of η_i² − η_j² = 0. This contradicts Δ″·η² ≠ 0. ∎

**Consequences.**
- (a) **c_5 = 2u.**
  - If 5 ∉ T: π(c_5) = 0 and (Av³)_5 = 0, that is Z_0(c_5) + α_1(c_5 − 2u)η_5 = 0. For c_5 = 0 this gives η_5 = 0, a twin of stage 1. For c_5 = u it gives η_5 = η_3, a twin of stage 3. Both ✗.
  - If 5 ∈ T: (Av³)_5 = α_1(x − 2u)η_5 = 0. η_5 = 0 would make stage 5 a twin of stage 2. So x = 2u.
- (b) If 5 ∉ T, then η_4 ≠ η_5 (both off T at node 2u).
- (c) If 5 ∈ T, then x = 2u and η_5 ≠ 0.

### 3.2 Lemma 125.2 (virtual pin) [PROOF]

**Statement.** Let V = R(c) + g(c)∘η + g_0·1_T ∈ E_5 vanish on stages 1, 2, 4, 5. Then R(0) = 0, R(2u) = 0 and g(2u) = 0. If V also vanishes at stages 3 and 6 and R = 0, then V = 0.

*Proof.*
- Stage 1: R(0) = 0.
- If 5 ∉ T: stages 4 and 5 give R(2u) + g(2u)η_4 = 0 = R(2u) + g(2u)η_5. By (b), g(2u) = 0 and R(2u) = 0.
- If 5 ∈ T: stages 2 and 5 give R(2u) + g_0 = 0 = R(2u) + g(2u)η_5 + g_0. By (c), g(2u) = 0, and stage 4 then gives R(2u) = 0.
- Last claim: with R = 0, stages 3 and 6 give g(u) = g(λ) = 0, since η_3 ≠ 0 and η_6 = −λ²(λ − 2u)η_3/u³ ≠ 0. So g = 0, and stage 2 gives g_0 = 0. ∎

**Corollary (i): D(2u) ≠ 0 and A²v³ = Ω(c) on S.** A²v³ vanishes on stages ≤ 7 and has R = J_3 + n·tD. R(2u) = 4u⁵/15 + n·2uD(2u) = 0 forces D(2u) ≠ 0 and n = −ν. So R = Ω.

**Corollary (ii): X(v³) = 0.** X(v³) ∈ D_5 vanishes on stages ≤ 6 (ladder 105.1) and has R = n·tD. R(2u) = 0 and D(2u) ≠ 0 give n = 0, so R = 0, and the last claim gives X(v³) = 0. Its entry at stage 7 is a_76·π(λ)·(λ − c_7), so **a_76(λ − c_7) = 0**.

**Corollary (iii).** Av⁴ = (c − λ)Av³ − A²v³ + X(v³) has R = (t − λ)Z_0 − Ω = t(t − 2u)T_λ/(60D(2u)).

No weighted stage at 2u is used anywhere.

### 3.3 Theorem 125A: (BR2) in shape {5, 6} is empty

The case c_7 = 2u is Proposition 124B. Let c_7 ≠ 2u.

**Step 1 [PROOF].** Stage 7 ∈ S: a_76π(λ) = (Av³)_7 = Z_0(c_7) ≠ 0, so a_76 ≠ 0. By (ii), **c_7 = λ =: y**. By (i), (A²v³)_7 = Ω(y) = 0, so K(u, y) = 0, and since y ≠ 2u, **K̃(u, y) = 0**.

**Step 2 [PROOF].** Stage 6 sits at the S-node y ≠ w, so 6 ∈ Z′. The pairs {k, k′} inside {3, 4, 5, 10} at one node are {4, 5}, {4, 10}, {5, 10} (w = 2u) and {3, 10} (w = u).

**Step 3 [PROOF].** v⁴ = (c − y)v³ vanishes on stages ≤ 7, so (Av⁴)_8 = 0. By (iii), c_8(c_8 − 2u)T_y(c_8) = 0.

**Case w = 2u.** c_8 ∉ {0, 2u}, so T_y(c_8) = 0. Then 2u, y, c_8 are interior weighted nodes with K̃(u, y) = 0 and T_y(c_8) = 0: ending (E). ✗ (Exact for b_1 = 0; the four T_y values for b_1 ≠ 0.)

**Case w = u.** H = {3, 10, 11}, Z′ = {2, 4, 5, 6}; the interior weighted nodes are u, y, c_8, c_9.
- If c_8 = 2u: u, 2u, y are interior weighted nodes with K̃(u, y) = 0: ending (E2). ✗
- Otherwise T_y(c_8) = 0. The top ladder 124.2 gives a_98·v⁴_8 = 0, and v⁴_8 = (c_8 − y)π(c_8) ≠ 0 because c_8 ∉ {0, u, 2u, y}. So a_98 = 0, (Av⁴)_9 = 0 and c_9(c_9 − 2u)T_y(c_9) = 0.
- If c_9 = 2u: ending (E2). ✗
- Otherwise T_y has the three distinct roots y, c_8, c_9, and T_y(0) ≠ 0. So **T_y = k·Π_u** with Π_u = (t − y)(t − c_8)(t − c_9), the node polynomial of the interior weighted nodes other than u.
- Second node (124.3) at stage 9: alternative (ii) needs a stage of Z′ ∪ H at node c_9 with η ≠ 0. Those stages sit at u, 2u, 2u, y, u, never at c_9. So (i) holds: **1 + 2c_9 = 3u**.

*b_1 = 0* **[PROOF, exact]**. 1 − u and 1 − c_9 = (3/2)(1 − u) are both roots of D. ✗ by BL's Res(D(t), D(3t/2)) ≠ 0.

(The relation T_y(2u) = −126D(1 − 2u)T_y(0) gives nothing here: with Π_u = D(1 − t)/(t − u) and D(1) = 1/126 it holds identically.)

*b_1 ≠ 0.* Π_u is a constant multiple of K_3(·, u), and K_3(0, u) ≠ 0. From T_y(2u) = −126D(1 − 2u)T_y(0):
- K_3(2u, u) + 126D(1 − 2u)K_3(0, u) = 0.
- **Identity [PROOF].** From (s − t)K_3(s, t) = 79380[D(s)D(1 − t) − D(1 − s)D(t)], with D(0) = 5/126 and D(1) = 1/126:
  - u·K_3(2u, u) = 79380[D(2u)D(1 − u) − D(1 − 2u)D(u)];
  - u·K_3(0, u) = −630[5D(1 − u) − D(u)];
  - since 126·630 = 79380, the sum is (79380/u)·D(1 − u)·[D(2u) − 5D(1 − 2u)].
- D(1 − u) ≠ 0: for b_1 ≠ 0 the node polynomial is αD(t) + βD(1 − t) with α ≠ 0, and D(t), D(1 − t) share no root.
- So D(2u) = 5D(1 − 2u), that is φ(2u) = φ(0): **2u is a twin of 0**. Exactly, D(2u) − 5D(1 − 2u) = (4u/21)·G(u, 0) with G(u, 0) = −336u³ + 280u² − 70u + 5.
- Roots (a = 2u, 42a³ − 70a² + 35a − 5 = 0; checked by D(a) = 5D(1 − a) at a = 0.24611): **u ≈ 0.12305, 0.28306, 0.42722**.
- Second node: (3u − 1)/2 must be a twin of u, that is φ((3u − 1)/2) = φ(u). Hand values, each D computed twice (by coefficients and by the four roots of D):

| u | D(u) | D(1 − u) | φ(u) | (3u − 1)/2 | φ there |
|---|---|---|---|---|---|
| 0.12305 | +0.0024118 | −0.0034433 | −0.700 | −0.31543 | 0.43535/0.23320 = +1.867 |
| 0.28306 | −0.0055490 | +0.0002438 | −22.8 | −0.07540 | 0.086051/0.028780 = +2.990 |
| 0.42722 | +0.0004740 | +0.0037686 | +0.126 | +0.14082 | −0.0001370/−0.0036273 = +0.038 |

No row has equal values. ✗ **[NEEDS COMPUTATION: gcd(G(u, 0), G(u/2, (3u − 1)/2)) = 1, exact, DY A5.]** The third row is the closest; D′ ≈ −0.13 near 0.1408, so an error of 2e-5 in the node moves φ by 0.001 at most.

So every case ends in a contradiction. ∎

**What 125A rests on.** The global form (121.1(a), 122.1(e)); the form of Av³ (119.1); f = 6 (121.1(d)); 122.1(c), (d) through 125.1 and 124.3; the ladder 105.1; 124.2; the twin structure of six-node rules (103A); the endings (E) and (E2) (120A, 121A).

### 3.4 Remark 125.3 (universal pin) [PROOF under the hypotheses of 125.1]

Lemma 125.1 uses only N_5 = span(μ, Δ″), Δ″(11) = 0 and Δ″·η² ≠ 0. So it holds in every (B-II) configuration with |H| = 3, also with 10 ∈ S. There:
- c_5 = 2u, whether stage 5 lies in P (by 125.1) or in S (by Z_0(c_5) = 0);
- A²v³ vanishes on stages ≤ 6, so R(2u) = 0 either by 125.2 or directly at an S-stage. Hence D(2u) ≠ 0 and A²v³ = Ω(c) on S **in every shape**;
- if f ≥ 6, X(v³) has R = 0, so X(v³) vanishes on S. If stage f + 1 ∈ S, then a_{f+1,f}(c_f − c_{f+1}) = 0.

This removes the pin hypothesis of 121.1(e). The S-run argument 122.2 then needs only two consecutive S-stages after f, not an S-stage at 2u below f.

## 4. Computations to run

### Script DY (session 125)

**Purpose.**
- A (exact): the identities of 125.2 and of the case w = u; the gcd that decides that case for b_1 ≠ 0; the two resultants.
- B (exact, then 60 digits): the endings (E) and (E2), from P_12 rebuilt as Res_y(G, K̃).
- C (60 digits): at the three roots of G(u, 0), φ(u) against φ((3u − 1)/2), and two further tests.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, lam, s, a = sp.symbols('u y t lam s a')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.expand(sp.fraction(sp.together(e))[0]) == 0
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
Tl = sp.expand(Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam))
Z0 = sp.integrate(sp.expand(s*(s - u)*(s - 2*u)), (s, 0, t))
J3 = sp.integrate(sp.expand(Z0.subs(t, s)), (s, 0, t))
Om = J3 - 2*u**4/(15*D(2*u))*t*D(t)
out("A1 Z_0, J_3(2u) = 4u^5/15, Omega = -tK/(60D(2u)), (t-lam)Z_0 - Omega = t(t-2u)T_lam/(60D(2u))",
    zero(Z0 - t**2*(t - 2*u)**2/4) and zero(J3.subs(t, 2*u) - 4*u**5/15)
    and zero(Om + t*K/(60*D(2*u)))
    and zero((t - lam)*Z0 - Om - t*(t - 2*u)*Tl/(60*D(2*u))))
out("A2 T_lam(0) = -10u^3/63 and T_lam(2u) = -126 D(1-2u) T_lam(0)",
    sp.expand(Tl.subs(t, 0) + 10*u**3/63) == 0 and
    sp.expand(Tl.subs(t, 2*u) + 126*D(1 - 2*u)*Tl.subs(t, 0)) == 0)
def K3(p, q_):
    return sp.cancel(79380*(D(p)*D(1 - q_) - D(1 - p)*D(q_))/(p - q_))
out("A3 K_3(y,2u) = 60 G(u,y)", zero(K3(y, 2*u) - 60*G))
lhs = K3(2*u, u) + 126*D(1 - 2*u)*K3(sp.Integer(0), u)
out("A4 K_3(2u,u) + 126 D(1-2u) K_3(0,u) = (79380/u) D(1-u) (D(2u) - 5D(1-2u)), "
    "and D(2u) - 5D(1-2u) = (4u/21) G(u,0)",
    zero(lhs - 79380*D(1 - u)*(D(2*u) - 5*D(1 - 2*u))/u) and
    zero(D(2*u) - 5*D(1 - 2*u) - R(4, 21)*u*G.subs(y, 0)))
G0 = sp.Poly(sp.expand(G.subs(y, 0)), u)
Gh = sp.Poly(sp.fraction(sp.together(G.subs({u: u/2, y: (3*u - 1)/2}, simultaneous=True)))[0], u)
g5 = sp.gcd(G0, Gh)
print("   G(u,0) =", G0.as_expr(), "; deg G(u/2,(3u-1)/2) =", Gh.degree(),
      "; gcd degree", g5.degree(), flush=True)
out("A5 exact: gcd(G(u,0), G(u/2,(3u-1)/2)) = 1 (125A, case w = u, b_1 != 0)", g5.degree() == 0)
r32 = sp.resultant(D(t), D(R(3, 2)*t), t); r11 = sp.resultant(D(t), D(1 - t), t)
out("A6 Res(D(t), D(3t/2)) != 0 and Res(D(t), D(1-t)) != 0", r32 != 0 and r11 != 0)
q = lambda z: D(1 - z)
ddq = sp.cancel((q(y) - q(a))/(y - a))
g0 = sp.gcd(sp.Poly(sp.resultant(ddq, sp.expand(Kt.subs({u: a/2, t: y})), y), a), sp.Poly(q(a), a))
out("B0 exact: no two distinct right-Radau nodes 2u, y with K~(u,y) = 0 ((E), (E2) for b_1 = 0)",
    g0.degree() == 0)
Kty = sp.expand(Kt.subs(t, y))
Res = sp.resultant(G, Kty, y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
Guu = sp.Poly(sp.expand(G.subs(y, u)), u)
out("B1 exact: gcd(kept factor, G(u,u)) = 1 (ending (E2) for b_1 != 0)",
    len(keep) >= 1 and all(sp.gcd(pf, Guu).degree() == 0 for pf in keep))
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), Tl, 'mpmath')
fD = sp.lambdify(t, D(t), 'mpmath')
phi = lambda z: fD(z)/fD(1 - z)
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
cGh = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(sp.expand(G.subs(u, u/2)), y).all_coeffs()]
tiny = mp.mpf(10)**(-30); tol = mp.mpf(10)**(-8)
okT = True; pts = 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        rts = mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
        if abs(uu) < tiny or any(abs(mp.im(z)) > tiny for z in rts): continue
        rts = [mp.re(z) for z in rts]
        for yy in [z for z in rts if abs(fK(uu, z)) < tiny]:
            tw = [n for n in rts if abs(n - yy) > tiny]
            if len(tw) != 2: continue
            pts += 1
            for n in tw:
                tv = fT(uu, n, yy); okT = okT and abs(tv) > tol
                print("   (E) u = %s, y = %s, twin %s: T_y = %s" % (mp.nstr(uu, 12),
                      mp.nstr(yy, 12), mp.nstr(n, 9), mp.nstr(tv, 8)), flush=True)
out("B2 ending (E) fails at every node set (expected T_y = 0.0019256, -0.0052105, -0.0025515, "
    "-0.0063191)", pts >= 1 and okT)
okC = True; nC = 0
for r in sp.real_roots(G0):
    uu = mp.mpf(str(sp.N(r, 70))); Y = (3*uu - 1)/2; nC += 1
    p1, p2 = phi(uu), phi(Y)
    tw = mp.polyroots([cf(uu) for cf in cGh], maxsteps=500, extraprec=400)
    kv = [abs(fK(uu, z)) for z in tw]
    i0 = kv.index(min(kv)); oth = [tw[i] for i in range(3) if i != i0]
    tv = [abs(fT(uu, z, tw[i0])) for z in oth]
    print("   G(u,0) root u = %s: phi(u) = %s, phi((3u-1)/2) = %s" % (mp.nstr(uu, 12),
          mp.nstr(p1, 8), mp.nstr(p2, 8)), flush=True)
    print("      twins of u: %s; min |K~(u,y)| over twins = %s; |T_y| at the other two: %s, %s"
          % ([mp.nstr(z, 8) for z in tw], mp.nstr(min(kv), 6), mp.nstr(tv[0], 6),
             mp.nstr(tv[1], 6)), flush=True)
    okC = okC and abs(p1 - p2) > tol
out("C1 case w = u, b_1 != 0: (3u-1)/2 is no twin of u at the three roots of G(u,0) "
    "(expected phi pairs (-0.700, 1.867), (-22.8, 2.99), (0.126, 0.038))", nC == 3 and okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B, residual (BR2), shape "
      "{5,6}): A1-A6, B0, B1 exact; B2, C1 at 60 digits after exact elimination. With ALL PASS, "
      "shape {5,6} is empty (Theorem 125A), given the hand proofs and 124B. The K~ and T_y lines "
      "under C1 are extra information, not part of the decision. Not decided here: Frame C; the "
      "|H| = 3 transfer of 122A(b).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1, A2 FAIL:** a constant of Ω or T_λ is wrong; redo 125.2(i), (iii).
- **A3 FAIL:** the normalisation G = K_3(y, 2u)/60 or the kernel formula of session 103 is wrong; the twin statements must be re-derived.
- **A4 FAIL:** the identity behind "2u is a twin of 0" is wrong; the case w = u for b_1 ≠ 0 is then open and must be redone from T_y = k·Π_u directly.
- **A5 FAIL (nontrivial gcd):** some root of G(u, 0) has (3u − 1)/2 as a twin of u. Then C1 shows which root, and the extra lines under C1 (K̃ at the twins, T_y at the other two) decide. If they also vanish there, this is a candidate (item 10): Z′ = {2, 4, 5, 6}, H = {3, 10, 11}, w = u, c_6 = c_7 = y.
- **A6, B0 FAIL:** contradict BL and Appendix 4, section 6.
- **B1 FAIL:** ending (E2) survives at a root of P_12 (u a twin of 2u); 121A and the sub-case c_8 or c_9 = 2u here are open there.
- **B2 FAIL:** ending (E) survives; every theorem since session 109 that ends in (E) is open at that node set.
- **C1 FAIL:** as A5.
- Printed φ values that differ from mine but stay unequal correct my hand arithmetic and leave the conclusion.

ALL PASS confirms the algebra and the endings of 125A, not the arguments around them.

**Expected time.** Under one minute.


---

<!-- session 126, 2026-12-17 05:18, 14 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DY was given to me. Session 125 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1: **Frame C (12 ∈ H, ζ = 1) is empty by hand proof** (Theorems 126A, 126B). The proof has no stage orders and no node sets, and one exact resultant in it is pending (Script DZ A5; hand values nonzero). So the sub-leaf |Z′| = 4 with dim W_4 = 1 is empty, given the |H| = 3 transfer of 122A(b) in Frame B, which is still unread. No candidate.

**Established this session.**
- **R [CHECKED].** 125.1 (the step α = 0), and the case w = u of 125A: both identities re-derived by hand.
- **Lemma 126.1 (dichotomy) [PROOF, given 119.1 and the (α3) data].** In Frame C exactly one of the following holds.
  - **(C-gen):** P_5(c) + span(1_T, η, cη, c²η) is a direct sum. Then dim E_5 = 10, N_5 = span(μ, Δ_2), and the global form V = R(c) + g(c)∘η + g_0·1_T holds with R = p + n·tD.
  - **(C-Rad):** c∘D(c) = G(c)∘η + G_0·1_T on all stages, with G ∈ P_2. Then:
    - all η_h on H are equal and Σ_H b = 0, so b|_H ∈ N_5;
    - the S-stages sit on 0 and the roots of D, and every root of D carries an S-stage;
    - dim E_5 ∈ {9, 10}.
- **Lemma 126.2 (dead Δ_2) [PROOF].** Whenever N_5 = span(μ, Δ_2):
  - Δ_2 sits on one node y = c_{k_1}, where k_1 is the highest weighted stage off node 1;
  - Δ_2A = 0 and Δ_3 = (2(2 + y)/3)·Δ_2;
  - the highest weighted stage k_2 with node ∉ {1, y} has 1 − c_{k_2} = (3/2)(1 − y).
- **Theorem 126A [PROOF, given 119.1, the (α3) data, Butcher's bound]. (C-gen) is empty.** The steps:
  - no twins: two stages with the same node, η and 1_T are the pair H = {k, 12} or nothing;
  - T = {2}, because η∘1_T ∈ E_5 forces η = 0 on T;
  - Δ_2 is carried by k_1 and by all three stages of Z′ ∖ {2}, at one node y ∈ {u, 2u};
  - then every stage with η ≠ 0 off T has its node in {u, 2u}, which contradicts the stage f of 119.1.
- **Theorem 126B [PROOF, given 126.1, 126.2 and 27A (v³ vanishes on stages ≤ 5); one exact fact NEEDS COMPUTATION]. (C-Rad) is empty.**
  - dim E_5 = 10: the 3 : 2 rule would need two roots of D(1 − y) in ratio 3 : 2, or D(1/3) = 0, or a node −1/2. ✗ (Res(q(y), q(3y/2)) ≠ 0 with q(y) = D(1 − y); D(1/3) = −13/3402.)
  - dim E_5 = 9: every E_5-vector is exact on S, so the Radau stages are 8 to 11, and the Δ_2-moments force Δ_2(8..11) = 0, against Δ_2(11) ≠ 0. ✗
- **Remark 126.3 [PROOF, given 125.1, 122.1(b), (e)].** In (BR2), T = {2}. The branches "5 ∈ T" of 125.1(c) and 125.2 are void; this is harmless.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A, 105A; BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A–105A; CO, CS |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1: Frame A | empty: proof; numbers | 119.1–121A |
| same: Frame B | empty: proof; numbers; \|H\| = 3 transfer of 122A(b) unread | 122.1–125A |
| same: **Frame C** | **empty: proof; one exact resultant pending (DZ A5)** | 119.1, **126.1, 126.2, 126A, 126B** |
| \|Z′\| = 5; \|Z′\| = 6 | empty: proof; numbers | 99.1–118B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Open, with the place to start.**
1. **The transfer of 122A(b)** (Frame B, branch (B-II), |H| = 3, 10 ∈ S). Re-prove it with 125.3 and with T = {2} (126.3). Try first whether 126A's carrier argument applies to Δ″, which is a single-node zero-sum row of N_5 with Δ″·η = 0 and Δ″·η² ≠ 0.
2. (Z12-R2) main with κ = 0: gcd(P_12, CD's sextic) = 1.
3. M = 1 with m = 1 (z ≥ 2); L-L2, L-K, L-M1m3.
4. c_12 ≠ 1; Fang's Theorem 2 and strict growth.
5. Numbers pending: DF to DZ.

**Glossary to carry** (as in session 125, plus the following).
- Frame C: H (weighted stages with η ≠ 0) at node 1, 12 ∈ H; S = the other weighted stages after stage 1.
- k_1 = highest weighted stage off node 1; Δ_2(k_1) = b_{k_1}(1 − y)²/2 and Δ_2 = 0 above k_1 (any D(1) method).
- 3 : 2 rule: Δ_2 on one node y and Δ_3 ∝ Δ_2 give 1 + 2c_{k_2} = 3y.
- Twins: stages with equal node, η and 1_T. If N_5 is spanned by μ and one row r with rA = 0 that vanishes at the top stage of H, twins are impossible (identical rows, Butcher).
- η∘1_T ∈ E_5: with the global form and n = 0 this gives η = 0 on T.

**Resting on (not visible to me).** 119.1 (H on one node; μ ∈ N_5; b_3b_4 = 0; Av³ = Z_0(c) + α_1(c − 2u)∘η off T; η_f ≠ 0); the (α3) data (24A, 27A: 3, 4 ∉ T, η_3η_4 ≠ 0, u ≠ 0, v³ = 0 on stages ≤ 5); 13A; 58.1; Butcher's bound. I re-prove "τ is a multiple of 1_T" in 3.1.

**Agenda.** R: settled through 125, except the transfer; 126.1 to 126B unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 7 sessions left): 127 the transfer; 128–129 M = 1 with m = 1, counts for L-L2, L-K, L-M1m3; 130 F and H; 131–132 G in full.

**Where session 127 should start.** Referee 126.1 (the relation p = k·tD), the no-twin step and the carrier count of 126A, and the two span claims of 126B. Then the transfer.

```json
{"session": 126, "item": "R+E",
 "verdict": "Session 125 refereed, stands (125.1 step alpha = 0; case w = u of 125A, both identities re-derived). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1: Frame C (12 in H, H at node 1) is EMPTY BY HAND PROOF, no stage orders, no node sets; one exact resultant pending (Script DZ A5). Lemma 126.1 (dichotomy): a relation p(c) + g(c) eta + g_0 1_T = 0 has p = k tD; (C-gen) k = 0 always: dim E_5 = 10, N_5 = span(mu, Delta_2), global form; (C-Rad) cD(c) = G(c) eta + G_0 1_T: eta equal on H, sum_H b = 0, b|_H in N_5, S-stages on 0 and the roots of D covering all four roots (left Radau rule), dim E_5 in {9,10}. Lemma 126.2: if N_5 = span(mu, Delta_2) then c Delta_2 and Delta_2 A vanish at stage 12, so Delta_2 sits on the node y of k_1 (highest weighted stage off node 1), Delta_2 A = 0, Delta_3 = (2(2+y)/3) Delta_2, and columns k_1, k_2 give 1 + 2c_{k_2} = 3y. Theorem 126A, (C-gen) empty: no twins (e_i - e_j in N_5 forces Delta_2 = beta(e_i - e_j), identical rows, merge, Butcher; only the pair H = {k,12} agrees); eta*1_T in E_5 with the global form gives n = 0, g = 0, eta = 0 on T, so T-stages are twins and T = {2}; S-stages on distinct nonzero nodes; carriers of Delta_2 are k_1 and zero-weight stages of Z' minus {2} with distinct nonzero eta, and sum d = -d_{k_1}, sum d eta = sum d eta^2 = 0 need all three, so Z' minus {2} sits at y in {u,2u} and stage 4 or 3 lies in H, i.e. 1 in {u,2u}; then no stage with eta != 0 off T has node outside {u,2u}, against the stage f of 119.1. Theorem 126B, (C-Rad) empty: dim E_5 = 10: 3:2 rule on S-nodes needs two roots of q(y) = D(1-y) in ratio 3:2 (Res(q(y), q(3y/2)) != 0; hand values -0.0021054, +0.0037134, +0.0021644), or D(1/3) = -13/3402 = 0, or a node -1/2; dim E_5 = 9: every E_5-vector is exact on S, A^2 v3 vanishes on stages <= 7 and J_3 has no nonzero real root, so the Radau stages are 8..11; Delta_2-moments of Av3, A^2 v3, A((c-c_6)v3), (c-c_7)Av3, v4 make d = Delta_2(8..11) orthogonal to t^2 P_4 (c_6 != c_7 or v3_6 = 0) or to t(t-lam)(t-2u)P_3 and J_3 P_1 (c_6 = c_7 = lam), so d = 0 against Delta_2(11) = b_11(1-c_11)^2/2 != 0. Remark 126.3: T = {2} also in (BR2). So |Z'| = 4 with dim W_4 = 1 is empty given the still unread |H| = 3 transfer of 122A(b). Open: that transfer; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2); M = 1 with m = 1, L-L2, L-K, L-M1m3, c_12 != 1. Script DZ: identities, spans, 3:2 algebra and resultant exact. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 125 except the |H| = 3 transfer of 122A(b); 126.1, 126.2, 126A, 126B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: |Z'| = 6, |Z'| = 5, |Z'| = 4 with dim W_4 = 1 (Frames A, B, C) empty (proof; numbers and exact gcds pending: DF, DH-DL, DQ, DR, DT-DZ; transfer of 122A(b) unread); (Z12-R2) main kappa = 0 awaits DE A4 / DU A2; open: M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in sessions 131-132", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: re-prove the |H| = 3 transfer of 122A(b) (Frame B, branch (B-II), 10 in S) with 125.3, T = {2} and the carrier argument of 126A applied to Delta''; then M = 1 with m = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**125.1 [CHECKED].** e_i − e_j ∈ N_5 = span(μ, Δ″) and i, j ≠ 11. At stage 11, μ(11) = b_11η_11 ≠ 0 and Δ″(11) = 0, so α = 0. Then Δ″ ∝ e_i − e_j and Δ″·η² ∝ η_i² − η_j² = 0, against Δ″·η² ≠ 0. ✓

**125A, case w = u, b_1 ≠ 0 [CHECKED].** From (s − t)K_3(s, t) = 79380[D(s)D(1 − t) − D(1 − s)D(t)], D(0) = 5/126, D(1) = 1/126:
- u·K_3(2u, u) = 79380[D(2u)D(1 − u) − D(1 − 2u)D(u)];
- u·K_3(0, u) = −630[5D(1 − u) − D(u)], and 126·630 = 79380;
- so u[K_3(2u, u) + 126D(1 − 2u)K_3(0, u)] = 79380·D(1 − u)[D(2u) − 5D(1 − 2u)]. ✓
- With a = 2u and D(1 − a) = a⁴ − 16a³/9 + a² − 4a/21 + 1/126: D(a) − 5D(1 − a) = a(−4a³ + 20a²/3 − 10a/3 + 10/21) = (4u/21)(−336u³ + 280u² − 70u + 5) = (4u/21)G(u, 0). ✓

The φ-values of the table were not recomputed. No error found.

## 3. Work

### 3.0 Setting

12 stages, order 9, D(1), c_12 = 1, M = 0, m = 1 (shape (α3)), |Z′| = 4, dim W_4 = 1.
- D_4 = span(1_T, η, cη) with η = A1_T; c_3 = u ≠ 0, c_4 = 2u; 3, 4 ∉ T; η_3η_4 ≠ 0.
- H = weighted stages with η ≠ 0, on one node; Σ_H bη = Σ_H bη² = 0; μ = b∘η ∈ N_5; b_3b_4 = 0.
- **Frame C:** 12 ∈ H, so H sits at node 1 and |H| ≥ 2.
- S = weighted stages after stage 1 off H; |S| + |H| = 7.

### 3.1 Lemma 126.1 (dichotomy)

**τ is a multiple of 1_T [PROOF].** τ² ∈ D_4, so τ² = ατ + (β + γc)∘Aτ. At stages 3 and 4 (off T, Aτ ≠ 0, nodes u ≠ 2u) this gives β = γ = 0. So τ = α on T.

**Relations [PROOF].** Let p(c) + g(c)∘η + g_0·1_T = 0 with p ∈ P_5, g ∈ P_2.
- Pair with b∘q(c), q ∈ P_3. The terms with η and 1_T are order conditions of degree ≤ 8 with interpretation 0, so ∫qp = 0. Stage 1 gives p(0) = 0.
- Hence p = t·r with r ⊥ P_3 and deg r ≤ 4, that is **p = k·tD**.
- If k = 0: g vanishes at three nodes carrying η ≠ 0 off T, so g = 0, then g_0 = 0. The three nodes are u, 2u, and either 1 (stage 12) or the node of the stage f of 119.1.

So the relations form a space of dimension 0 (C-gen) or 1 (C-Rad).

**(C-gen).** The sum has dimension 10, so dim N_5 ≤ 2. μ and Δ_2 lie in N_5 (Δ_2 ∈ N_6), Δ_2 ≠ 0 (58.1(b)), Δ_2(12) = 0 and μ(12) ≠ 0. So N_5 = span(μ, Δ_2) and E_5 is the sum. For V with interpretation p, the same pairing gives R = p + n·tD.

**(C-Rad).** Normalise to c∘D(c) = G(c)∘η + G_0·1_T.
- (a) At an S-stage, c_iD(c_i) = 0. So S sits on {0} ∪ roots(D), and no S-stage sits at node 1.
- (b) At h ∈ H, D(1) = G(1)η_h. So all η_h are equal, Σ_H b = 0, and b|_H ∝ μ ∈ N_5.
- (c) The weighted nodes with nonzero class weight lie in {0} ∪ roots(D). A rule on these five nodes that is exact on P_4 is the left Radau rule, so every root of D carries an S-stage.
- (d) dim E_5 ≥ 9 and dim N_5 ≥ 2, so dim E_5 ∈ {9, 10}. ∎

### 3.2 Lemma 126.2 (dead Δ_2) [PROOF]

Assume N_5 = span(μ, Δ_2). Let k_1 be the highest stage with b ≠ 0 and c ≠ 1, and y = c_{k_1}.

- **Top.** For i > k_1, every j ≥ i has b_j(1 − c_j) = 0. So D(1) gives Δ_2(i) = Σ_{j>i} b_ja_ji − 0 = b_i(1 − c_i) = 0. In the same way Δ_2(k_1) = b_{k_1}(1 − y)²/2 ≠ 0 and Δ_3(k_1) = b_{k_1}(1 − y)²(2 + y)/3.
- **One node, dead.** cΔ_2, Δ_2A and Δ_3 lie in N_5 and vanish at stage 12, so each is a multiple of Δ_2. At k_1: (c − y)Δ_2 = 0 and Δ_3 = (2(2 + y)/3)Δ_2. Δ_2A has a lower top than Δ_2, so Δ_2A = 0.
- **3 : 2 rule.** Let k_2 be the highest weighted stage with node ∉ {1, y}, c = c_{k_2}, h = 1 − c, b = b_{k_2}. Weighted stages above k_2 sit at 1 or y. Let Σ_y be the sum of b_ja_{j,k_2} over those at y. D(1), Δ_2(k_2) = 0 and Δ_3(k_2) = 0 give (y − 1)Σ_y = −bh²/2 and (y² − 1)Σ_y = −bh²(2 + c)/3. Hence 3(1 + y) = 2(2 + c), that is **1 + 2c_{k_2} = 3y**. ∎

### 3.3 Theorem 126A: (C-gen) is empty

**Step 1 (no twins) [PROOF].** Let i ≠ j have equal node, η and 1_T. By the global form e_i − e_j ∈ N_5, say αμ + βΔ_2.
- If 12 ∉ {i, j}: stage 12 gives α = 0, so Δ_2 = β⁻¹(e_i − e_j). Then Δ_2A = 0 gives a_i = a_j. Identical rows have equal stage values; merging them gives an 11-stage method of order 9, against Butcher's bound. ✗
- If j = 12: Δ_2(i) = 0 because c_i = 1 ≠ y. Stage i gives −1 = αb_iη_i, so i ∈ H; every other h ∈ H ∖ {12} gives 0 = αb_hη_h. So H = {i, 12}.

Consequences:
- (T1) The S-stages sit on distinct nonzero nodes (two at one node, or one at node 0 with stage 1, would be twins).
- (T2) If |H| ≥ 3, the η-values on H are pairwise distinct.

**Step 2 (T = {2}) [PROOF].** V = η∘1_T ∈ E_5 has interpretation 0, so V = n·cD(c) + g(c)∘η + g_0·1_T.
- On S, V = 0 = n·c_iD(c_i). If n ≠ 0, the S-nodes are distinct roots of D, so |S| ≤ 4 and |H| ≥ 3. By (T2), two distinct η_h satisfy nD(1) + g(1)η_h = 0, so nD(1) = 0. ✗ Hence n = 0.
- Off T, g(c_i)η_i = 0 at three nodes, so g = 0.
- On T, η = g_0. Since η_2 = 0, η = 0 on T. So the T-stages are pairwise twins, none of them 12, and by Step 1 **T = {2}**.

**Step 3 (carriers) [PROOF].** Write d_i = Δ_2(i). By 126.2, d lives on node y. Δ_2 ∈ N_6 kills 1, 1_T = e_2, η and η∘η.
- d_2 = 0.
- y ≠ 0, and k_1 is the only weighted carrier, by (T1).
- The other carriers form a set O ⊂ Z′ ∖ {2}. Their η-values are nonzero (else a twin of k_1) and pairwise distinct (else twins).
- Σ_O d_i = −d_{k_1} ≠ 0, Σ_O d_iη_i = 0, Σ_O d_iη_i² = 0. With e_i = d_iη_i ≠ 0 this is Σe_i = Σe_iη_i = 0 on distinct η_i, impossible for |O| ≤ 2 and O = ∅ is excluded. So |O| = 3: **all of Z′ ∖ {2} sits at node y and carries Δ_2**.

**Step 4 (contradiction) [PROOF].** By b_3b_4 = 0, Z′ contains 3 or 4, and not both (nodes u ≠ 2u).
- If 3 ∈ Z′: y = u; stage 4 is weighted with η_4 ≠ 0, so 4 ∈ H and 2u = 1.
- If 4 ∈ Z′: y = 2u; 3 ∈ H and u = 1.

In both cases every stage off T with η ≠ 0 lies in Z′ ∖ {2} (node y ∈ {u, 2u}) or in H (node 1 ∈ {u, 2u}). The weighted nodes take at least five values, so a first stage f ∉ T with c_f ∉ {0, u, 2u} exists, and by 119.1 η_f ≠ 0. ✗ ∎

### 3.4 Theorem 126B: (C-Rad) is empty

**Case dim E_5 = 10 [PROOF; exact resultant NEEDS COMPUTATION].** Then N_5 = span(μ, Δ_2) and 126.2 applies. k_1 and k_2 are S-stages (H is at node 1, and S covers four roots), with nodes in {0} ∪ roots(D) and 1 − c_{k_2} = (3/2)(1 − y).
- Both at roots of D: 1 − ξ and 1 − ξ′ are roots of q(y) = D(1 − y) in ratio 3 : 2. ✗ by Res(q(y), q(3y/2)) ≠ 0 (116A; DZ A5). Hand check: at the roots y = 0.057104, 0.276843, 0.583590 of q, the product form gives q(3y/2) = −0.0021054, +0.0037134, +0.0021644; at y = 0.860240, 3y/2 > 1.
- y = 0: c_{k_2} = −1/2, not a root of D and not 0. ✗
- c_{k_2} = 0: y = 1/3, and D(1/3) = (42 − 280 + 630 − 540 + 135)/3402 = −13/3402 ≠ 0. ✗

**Case dim E_5 = 9 [PROOF].** E_5 = P_5(c) + span(1_T, η, cη, c²η), so V = R(c) + g(c)∘η + g_0·1_T with R − p = n·tD as in 3.1. At an S-stage the node is a root of tD, so **V_i = p(c_i): every E_5-vector is exact on S**.

*Position of the Radau stages.* v³ vanishes on stages ≤ 5 (27A), so A²v³ ∈ E_5 vanishes on stages ≤ 7. At an S-stage i ≤ 7 this gives J_3(c_i) = 0. Since 3t² − 15ut + 20u² has discriminant −15u² < 0, c_i = 0. So the S-stages at roots of D lie in 8..11. They cover four roots, so they are exactly **8, 9, 10, 11**, on the four distinct roots ξ_l, and k_1 = 11.

*Moments.* Let d_l = Δ_2(l), l = 8..11; d_11 = b_11(1 − ξ_11)²/2 ≠ 0. For V ∈ E_5 vanishing on stages ≤ 7 and c^mV ∈ E_6, Δ_2·(c^mV) = 0 and Δ_2(12) = 0 give Σ_l d_lξ_l^m p_V(ξ_l) = 0. Test vectors:

| vector | vanishes on stages | p | m |
|---|---|---|---|
| A²v³ | ≤ 7 | J_3 | ≤ 1 |
| A((c − c_6)v³) | ≤ 7 | (t − c_6)Z_0 − J_3 | ≤ 1 |
| (c − c_7)Av³ | ≤ 7 | (t − c_7)Z_0 | ≤ 1 |
| Av³, if v³_6 = 0 and c_6 = c_7 | ≤ 7 | Z_0 | ≤ 2 |
| v⁴ = (c − λ)v³, if c_6 = c_7 = λ | ≤ 7 | (t − λ)π | ≤ 2 |

- **c_6 ≠ c_7, or v³_6 = 0 with c_6 = c_7.** d ⊥ Z_0P_2 + J_3P_1 on the four nodes (for c_6 ≠ c_7, (t − c_6)P_1 + (t − c_7)P_1 = P_2). With j = J_3/t², (t − 2u)²P_2 + jP_1 = P_4, because j(2u) = u³/15 ≠ 0 excludes a common element. So d ⊥ t²P_4, hence d_lξ_l² ⊥ P_3 on four distinct nodes and d = 0. ✗
- **c_6 = c_7 = λ, v³_6 ≠ 0.** d ⊥ (t − λ)πP_2 + (t − λ)Z_0P_1 = t(t − λ)(t − 2u)[(t − u)P_2 + t(t − 2u)P_1] = t(t − λ)(t − 2u)P_3 (the bracket is P_3 since t(t − 2u) is −u² ≠ 0 at t = u). So d lives on the stages with ξ_l ∈ {λ, 2u}, at most two. Then d ⊥ J_3P_1 on at most two distinct nodes gives d_lJ_3(ξ_l) = 0, so d = 0. ✗

Both cases contradict d_11 ≠ 0. ∎

**Corollary 126C.** Frame C is empty. With 119.1 to 125A, the sub-leaf |Z′| = 4 with dim W_4 = 1 is empty, given the transfer of 122A(b).

**What 126A and 126B rest on.** 119.1; the (α3) data; 13A; 58.1; 27A (in 126B only); Butcher's bound; Res(q(y), q(3y/2)) ≠ 0. Neither proof uses the endings (E), (E2), the two node sets, 49C or 31A.

### 3.5 Remark 126.3 [PROOF, given 125.1, 122.1(b), (e)]

In (BR2), V = η∘1_T = n·cD(c) + g(c)∘η + g_0·1_T. Stage 12 ∈ S at node 1 gives nD(1) = 0, so n = 0; then g = 0 and η = 0 on T. The T-stages are twins and none is 11, so by 125.1 T = {2}. The same holds wherever the global form, an S-stage at node 1 and a no-twin lemma are available.

## 4. Computations to run

### Script DZ (session 126)

**Purpose.** Exact checks of the algebra inside 126.2 and 126B: the interpretations Z_0 and J_3; the two span claims; the top values and the 3 : 2 rule; the resultant that closes the case dim E_5 = 10; D(1/3). Part C prints the hand values at 40 digits.

```python
import sympy as sp
t, u, y, c, s, lam = sp.symbols('t u y c s lam')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u)
Z0 = sp.expand(sp.integrate(pi.subs(t, s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
out("A1 Z_0 = t^2(t-2u)^2/4, J_3 = t^3(3t^2-15ut+20u^2)/60, disc = -15u^2, j(2u) = u^3/15",
    sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0
    and sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0
    and sp.expand(sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) + 15*u**2) == 0
    and sp.expand(sp.cancel(J3/t**2).subs(t, 2*u) - u**3/15) == 0)
out("A2 int_0^1 D = 1/630, D(0) = 5/126, D(1) = 1/126, tD orthogonal to P_3",
    sp.integrate(D(t), (t, 0, 1)) == R(1, 630) and D(0) == R(5, 126) and D(1) == R(1, 126)
    and all(sp.integrate(t**(k + 1)*D(t), (t, 0, 1)) == 0 for k in range(4)))
def cmat(polys, deg):
    return sp.Matrix([[sp.Poly(sp.expand(p), t).coeff_monomial(t**k) for k in range(deg + 1)]
                      for p in polys])
j = sp.cancel(60*J3/t**2)
d5 = sp.factor(cmat([(t - 2*u)**2, t*(t - 2*u)**2, t**2*(t - 2*u)**2, j, t*j], 4).det())
print("   det[(t-2u)^2 P_2 + j P_1] =", d5, flush=True)
out("A3 (t-2u)^2 P_2 + j P_1 = P_4 for u != 0 (det is a nonzero monomial in u)",
    d5 != 0 and len(sp.Poly(d5, u).terms()) == 1)
d4 = sp.factor(cmat([(t - u), t*(t - u), t**2*(t - u), t*(t - 2*u)], 3).det())
print("   det[(t-u) P_2 + t(t-2u)] =", d4, flush=True)
out("A4 (t-u) P_2 + t(t-2u) P_1 = P_3 for u != 0, hence "
    "(t-lam) pi P_2 + (t-lam) Z_0 P_1 = t(t-lam)(t-2u) P_3",
    d4 != 0 and len(sp.Poly(d4, u).terms()) == 1
    and sp.expand(pi - t*(t - 2*u)*(t - u)) == 0
    and sp.expand(4*Z0 - t*(t - 2*u)*t*(t - 2*u)) == 0)
top2 = (1 - y) - (1 - y**2)/2
top3 = (1 - y) - (1 - y**3)/3
out("A5 top values: Delta_2(k_1)/b = (1-y)^2/2, Delta_3(k_1)/Delta_2(k_1) = 2(2+y)/3",
    sp.expand(top2 - (1 - y)**2/2) == 0 and sp.cancel(top3/top2 - 2*(2 + y)/3) == 0)
M = sp.Matrix([[1, 1, 1 - c], [1, y, (1 - c**2)/2], [1, y**2, (1 - c**3)/3]])
dM = sp.factor(M.det())
print("   3:2 determinant =", dM, flush=True)
tgt = (y - 1)*(1 - c)**2*(1 + 2*c - 3*y)
out("A6 3:2 rule: D(1), Delta_2 = 0, Delta_3 = 0 at column k_2 are consistent iff 1 + 2c = 3y "
    "(given y != 1, c != 1)",
    sp.expand(6*dM - tgt) == 0 or sp.expand(6*dM + tgt) == 0)
q = sp.expand(D(1 - y))
res = sp.resultant(q, sp.expand(q.subs(y, R(3, 2)*y)), y)
print("   Res(q(y), q(3y/2)) =", res, "; D(1/3) =", D(R(1, 3)), "; D(-1/2) =", D(R(-1, 2)),
      flush=True)
out("A7 exact: no two roots of q(y) = D(1-y) in ratio 3:2; D(1/3) = -13/3402; D(-1/2) != 0",
    res != 0 and D(R(1, 3)) == R(-13, 3402) and D(R(-1, 2)) != 0)
out("A8 q(y) = y^4 - 16y^3/9 + y^2 - 4y/21 + 1/126",
    sp.expand(q - (y**4 - R(16, 9)*y**3 + y**2 - R(4, 21)*y + R(1, 126))) == 0)
rts = sp.real_roots(sp.Poly(126*q, y))
okC = len(rts) == 4
for r in rts:
    rv = sp.N(r, 40); val = sp.N(q.subs(y, R(3, 2)*r), 40)
    print("   root y = %s : q(3y/2) = %s" % (sp.N(rv, 12), sp.N(val, 10)), flush=True)
    okC = okC and abs(val) > R(1, 10**6)
out("C1 q(3y/2) != 0 at the four roots of q (expected -0.0021054, +0.0037134, +0.0021644 at "
    "the three smaller roots)", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame C): A1-A8 exact, C1 at 40 "
      "digits. With ALL PASS the algebra of Lemma 126.2 and Theorem 126B holds, and the case "
      "dim E_5 = 10 of (C-Rad) is closed exactly (A7). Theorem 126A ((C-gen)) is a hand proof "
      "with no computation; this script does not test its argument. Not decided here: the "
      "|H| = 3 transfer of 122A(b) in Frame B.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 FAIL:** an interpretation (Z_0, J_3) or the claim "J_3 has no nonzero real root" is wrong. Then the position of the Radau stages in 126B must be redone.
- **A2 FAIL:** contradicts BJ; the relation p = k·tD of 126.1 would be affected.
- **A3 FAIL:** the first moment case of 126B (d ⊥ t²P_4) is open.
- **A4 FAIL:** the second moment case of 126B (c_6 = c_7 = λ) is open.
- **A5, A6 FAIL:** the 3 : 2 rule of 126.2 is wrong; the case dim E_5 = 10 of (C-Rad) is open. 116A and 124.3 use the same algebra and would be affected.
- **A7 FAIL (zero resultant):** two roots of D(1 − y) are in ratio 3 : 2. Then the case dim E_5 = 10 of (C-Rad) survives at that pair and must be carried to rows, following item 10 of the brief. My hand values say this does not happen.
- **A8, C1 FAIL:** a slip in q or in the hand values; A7 decides.

ALL PASS confirms the identities, not the arguments around them. Theorem 126A has no computational part.

**Expected time.** A few seconds.


---

<!-- session 127, 2026-12-17 05:31, 13 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to DZ was given to me. Session 126 is refereed and stands. New, in leaf L-α3Z, sub-leaf M = 0, |Z′| = 4 with dim W_4 = 1, Frame B: **the |H| = 3 transfer of 122A(b) is replaced by a self-contained proof (Theorem 127A).** It does not use 121A. So Frame B is empty, and the whole sub-leaf |Z′| = 4 with dim W_4 = 1 is empty. This is a hand proof down to the ending (E), which is exact for b_1 = 0 and rests on hand numbers at the two node sets for b_1 ≠ 0. No candidate.

**Established this session.**
- **R [CHECKED].** 126.1 (the relation p = k·tD), the no-twin step and carrier count of 126A, the 3 : 2 algebra of 126.2, and both span claims of 126B.
- **Lemma 127.1 (frame) [PROOF, given 119.1, the (α3) data, 13A, 58.1].** In Frame B, branch (B-II), |H| = 3, 10 ∈ S:
  - dim N_5 = 2 and the global form V = R(c) + g(c)∘η + g_0·1_T holds on E_5;
  - Δ″ = Δ_2 − γμ sits on the node θ = c_10 alone, vanishes on H, and has Δ″(10) ≠ 0 and Δ″·η² ≠ 0;
  - no two stages other than 11 are twins (stage 1 included), and T = {2};
  - the S-nodes are distinct, nonzero and different from w, and Σ_H b ≠ 0;
  - **carriers:** at least two zero-weight stages O ⊂ Z′ ∖ {2} sit at the node of stage 10, with distinct nonzero η. This is 126A's carrier argument; here Δ″·η² ≠ 0, so it gives |O| ≥ 2, not 3.
- **Lemma 127.2 (rows) [PROOF].**
  - Av³ = Z_0(c) + α_1(c − 2u)∘η off stage 2.
  - Let f be the first stage with node outside {0, u, 2u}. The stages 4, …, f − 1 sit at 2u, and f ∈ Z′ ∪ H.
  - D(2u) ≠ 0 and X(v³) = 0, so a_{f+1,f}(c_{f+1} − λ) = 0 with λ = c_f.
  - On S: A²v³ = Ω(c), and A((c − λ)v³) = c(c − 2u)T_λ(c)/(60D(2u)).
- **Lemma 127.3 (six configurations) [PROOF].** Counting stage types against the carriers leaves six configurations, all with f = 6 (table in 3.3).
- **Theorem 127A [PROOF down to (E)].** In each configuration, rows 7 and 8 give a contradiction or the ending (E): 2u, y and n are three interior weighted nodes with K̃(u, y) = 0 and T_y(n) = 0.
  - b_1 = 0: (E) is impossible exactly (Appendix 4, section 6: the gcd on right-Radau pairs).
  - b_1 ≠ 0: (E) is one of the two node sets, where T_y(n) = +0.0019256, −0.0052105, −0.0025515, −0.0063191 (sessions 109, 117). Script EA re-tests this.
- **Remark 127.4 [SKETCH].** The proof uses only stages ≤ 9, the carrier S-stage and the H-node. It should re-prove 121A (Frame A, |H| = 3) after exchanging the roles of stages 10 and 11, provided γ ≠ 0 there. I do not claim this.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1 | empty: proof | D; 34A–42A, 54.1, 54.2, 63A, 105A; BN |
| M = 0, z = 2, W_3 = 0 | empty: proof | 12D, 13B |
| L-W4 | empty: proof + exact | 43–70; BU |
| L-α3Z: \|Z′\| = 3; Z′ = T; Z′ = {2, e} | empty: proof + exact | 71A–86A, 95B, 104A |
| Z = {1, 2}, all but (Z12-R2) main with κ = 0 | empty: proof + exact | 91A–93B, 103A–105A; CO, CS |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| (B4) | empty: exact + 60 digits | 97A–C; CW |
| \|Z′\| = 4, dim W_4 = 1: Frame A | empty: proof; numbers | 119.1–121A |
| same: **Frame B** | **empty: proof; numbers; transfer re-proved** | 122.1, 122A(a),(c), 123A–125A, **127.1–127A** |
| same: Frame C | empty: proof; one exact resultant pending (DZ) | 126.1–126B |
| \|Z′\| = 5; \|Z′\| = 6 | empty: proof; numbers | 99.1–118B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1: m = 1 with z ≥ 2; L-L2; L-K; L-M1m3 | open | 49B, 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

With this, **row M = 0 is empty for c_12 = 1** up to the pending items: the gcd of (Z12-R2) main with κ = 0, the numbers DF to EA, and Fang's statements.

**Open, with the place to start.**
1. M = 1 with m = 1 and z ≥ 2 (49B, not visible to me). Re-frame it from scratch with this session's tools: the global form on E_5, the no-twin lemma, the carrier count, and stage-type enumeration.
2. L-L2, L-K, L-M1m3: counts, and the same tools.
3. (Z12-R2) main with κ = 0: gcd(P_12, CD's sextic) = 1.
4. c_12 ≠ 1; Fang's Theorem 2 and strict growth.
5. Pending scripts: DF to DZ, and EA.

**Glossary to carry.**
- H = weighted stages with η ≠ 0, on one node. S = the other weighted stages after stage 1. Z′ = zero-weight stages other than stage 1.
- Global form: V = R(c) + g(c)∘η + g_0·1_T for V ∈ E_5, with R ∈ P_5, g ∈ P_2 and R = p + n·tD for interpretation p.
- Twins: stages with equal node, η and 1_T.
- Class rule: if V ∈ E_5 vanishes at two stages of one node with different η, then R and g vanish at that node, so V vanishes at every stage of that node.
- Regular: a stage off T with (Av³)_i = 0 and c_i ≠ 2u has η_i = −c_i²(c_i − 2u)/(4α_1).
- v³ = π(c) − (π(x)/τ_2)τ with π = t(t − u)(t − 2u); Z_0 = t²(t − 2u)²/4; J_3 = t³(3t² − 15ut + 20u²)/60.
- K(u, t) = 8u⁴D(t) − D(2u)t²(3t² − 15ut + 20u²) = (t − 2u)K̃(u, t); Ω = −tK(u, t)/(60D(2u)).
- T_λ(t) = K̃(u, t) + 15D(2u)·t(t − 2u)(t − λ).
- (E): 2u, y, n interior weighted nodes, K̃(u, y) = 0, T_y(n) = 0.

**Resting on (not visible to me).** 119.1 (H on one node; μ ∈ N_5; Σ_H bη = Σ_H bη² = 0; η_f ≠ 0 for general T); the (α3) data (24A, 27A: c_3 = u, c_4 = c_5 = 2u, 3, 4 ∉ T, η_3η_4 ≠ 0, D_4 = span(1_T, η, cη)); 13A; 58.1; 122.1(a) (w = 1 is Frame C); 122.1(c) and 122A(a), (c) with 123A to 125A for the other parts of Frame B. Everything else in 127.1 to 127A is proved here.

**Agenda.** R: settled through 126; 127.1 to 127A unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 6 sessions left): 128 M = 1 with m = 1; 129 L-L2, L-K, L-M1m3; 130 F and H; 131–132 G in full.

**Where session 128 should start.** Referee 127.1 (the step Δ″(10) ≠ 0 and the carrier count), 127.3 (the type count in cases A, B, C) and the table of 127A. Then M = 1 with m = 1.

```json
{"session": 127, "item": "R+E",
 "verdict": "Session 126 refereed, stands (126.1 relation p = k tD, no-twin and carrier steps of 126A, 3:2 algebra of 126.2, both span claims of 126B). New, leaf L-alpha3Z, sub-leaf M = 0, |Z'| = 4 with dim W_4 = 1, Frame B (11 in H), branch (B-II), |H| = 3, 10 in S: EMPTY by a self-contained proof (Theorem 127A) that replaces the unread transfer of 122A(b) and does not use 121A; so Frame B and the whole sub-leaf |Z'| = 4 with dim W_4 = 1 are empty (proof down to ending (E); (E) exact for b_1 = 0, hand numbers at the two node sets for b_1 != 0). Lemma 127.1 (frame, given 119.1, alpha3 data, 13A, 58.1): dim N_5 = 2 and global form V = R(c) + g(c) eta + g_0 1_T; Delta'' = Delta_2 - gamma mu sits on node theta = c_10, vanishes on H, Delta''(10) != 0 (else a_{11,10} = 0 and Delta_2(10) = b_10 (1-c_10)^2/2 != 0), Delta''.eta^2 = -gamma sum_H b eta^3 != 0; no twins among stages != 11 (stage 1 included); T = {2}; S-nodes distinct, nonzero, != w; carriers: O = zero-weight stages of Z' minus {2} at node c_10 with distinct nonzero eta, sum_O d = -d_10, sum_O d eta = 0, so |O| >= 2. Lemma 127.2 (rows): Av3 = Z_0(c) + alpha_1 (c-2u) eta off stage 2; f = first stage with node outside {0,u,2u}: stages 4..f-1 at 2u (node 0 or u would be twins of stage 1 or 3), f in Z' or H; D(2u) != 0; X(v3) = 0, so a_{f+1,f}(c_{f+1} - lam) = 0, lam = c_f; on S: A^2 v3 = Omega(c), A((c-lam)v3) = c(c-2u)T_lam(c)/(60 D(2u)). Lemma 127.3: type counting leaves six configurations, all with f = 6: A1 Z' = {2,3,4,5}, theta = 2u, 6 in H; A2 Z' = {2,4,5,6}, 3 in H (w = u), theta = 2u; B-i Z' = {2,3,6,z}, H = {4,5,11} (w = 2u), theta = u = c_z; B-ii Z' = {2,3,4,z}, 5 in S, 6 in H, theta = u = c_z; C-i Z' = {2,3,6,z}, H = {4,5,11}, theta = lam = c_z; C-ii Z' = {2,4,6,z}, 3 in H, 5 in S, theta = lam = c_z. Theorem 127A: in each, stage 7 is either impossible (S-stage forced to 2u or to w; a Z'/H-stage at node u a twin of stage 3) or sits at lam with a_76 != 0, Omega(lam) = 0, i.e. K~(u,lam) = 0 with lam and 2u weighted nodes; then A v4 vanishes on stages <= 8 and stage 8 (an S-stage, or a second stage of the class of stage 3) gives T_lam(n) = 0 at a third interior weighted node n: ending (E). (E): b_1 = 0 impossible exactly (Appendix 4 section 6 gcd on right-Radau pairs); b_1 != 0 the two node sets, T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 (sessions 109, 117). So row M = 0 is empty for c_12 = 1 up to pending items: (Z12-R2) main kappa = 0 gcd (DE A4 = DU A2), numbers DF-EA, Fang's statements. Open: M = 1 with m = 1 (z >= 2), L-L2, L-K, L-M1m3, c_12 != 1. Script EA: identities exact, mechanical enumeration of all type/node patterns against 127.3 and the case table, (E) at 60 digits after exact elimination. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 126; 127.1, 127.2, 127.3, 127A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: L-alpha3Z with M = 0 empty (proof; numbers and exact gcds pending: DF, DH-DL, DQ, DR, DT-DZ, EA) except (Z12-R2) main kappa = 0, which awaits DE A4 / DU A2; open: M = 1 with m = 1, L-L2, L-K, L-M1m3", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in sessions 131-132", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: M = 1 with m = 1 (z >= 2): re-frame from scratch with the global form, no-twin lemma, carrier count and type enumeration; then L-L2, L-K, L-M1m3",
 "all_settled": false}
```

## 2. Check of the previous session

**126.1 [CHECKED].** Pair a relation p(c) + g(c)∘η + g_0·1_T = 0 with b∘q(c), q ∈ P_3. The terms b·(c^jη) (degree ≤ 8) and b·(c^j1_T) vanish, so ∫qp = 0. Stage 1 gives p(0) = 0. Hence p = t·r with deg r ≤ 4 and r ⊥ P_3 for the weight t, so p = k·tD. ✓ The consequences (a) to (d) of (C-Rad) follow as written.

**126.2 [CHECKED].** With Σ_1 and Σ_y the column sums over the weighted stages at nodes 1 and y:
- (y − 1)Σ_y = b[(1 − c²)/2 − (1 − c)] = −bh²/2;
- (y² − 1)Σ_y = b[(1 − c³)/3 − (1 − c)] = −bh²(2 + c)/3;
- the ratio gives 3(1 + y) = 2(2 + c). ✓

**126A [CHECKED].**
- No twins: stage 12 forces α = 0, then Δ_2A = 0 gives equal rows. ✓
- Carriers: with e_i = d_iη_i ≠ 0, the equations Σe_i = Σe_iη_i = 0 on distinct η_i need |O| ≥ 3. ✓
- Step 4 is as written. ✓

**126B [CHECKED].**
- (t − 2u)²P_2 ∩ jP_1 = 0 because j(2u) = u³/15 ≠ 0, so the sum is P_4. ✓
- (t − u)P_2 + t(t − 2u)P_1 = P_3 because t(t − 2u) = −u² at t = u. ✓
- The vanishing ranges of the five test vectors are correct. ✓

No error found.

## 3. Work

### 3.0 Setting

12 stages, order 9, D(1), c_12 = 1, M = 0, m = 1, |Z′| = 4, dim W_4 = 1.
- Frame B: 11 ∈ H, 12 ∉ H, w = c_11 ≠ 1.
- |H| = 3: H = {k, k′, 11} with k < k′ ≤ 9.
- S = {s_1, s_2, 10, 12}, with s_1 < s_2 ≤ 9.
- Branch (B-II): Δ_2 ∉ span(μ), μ = b∘η.
- Stages 3 to 9 hold the three stages of Z′ ∖ {2}, the stages k, k′, and s_1, s_2.

Sub-case list of |H| = 3: by 122.1(c), (B-I) forces |H| = 2. The cases 10 ∈ Z′ ∪ H are (BR2), closed in 123B to 125A. So 10 ∈ S is all that remains.

### 3.1 Lemma 127.1 (frame) [PROOF]

**(a) Global form.**
- Let p(c) + g(c)∘η + g_0·1_T = 0. As in 126.1, p = k·tD.
- Stage 12 (node 1, η = 0, not in T) gives kD(1) = 0, so k = 0.
- Then g vanishes at u, 2u and the node of the stage f of 119.1, so g = 0 and g_0 = 0.
- So P_5(c) + span(1_T, η, cη, c²η) has dimension 10 and dim N_5 ≤ 2.
- μ and Δ_2 are independent in N_5. Hence N_5 = span(μ, Δ_2), E_5 is the sum, and R − p = n·tD by the pairing of 126.1.

**(b) Δ″.** Put γ = (1 − w)²/(2η_11) and Δ″ = Δ_2 − γμ.
- Δ_2(11) = b_11(1 − w)²/2 by column 11 of D(1), so Δ″(11) = 0 and N_5 = span(μ, Δ″).
- Δ_2A ∈ N_5 vanishes at 11, so Δ_2A = β_2Δ″.
- Suppose Δ″(10) = 0. Then Δ_2(11)·a_{11,10} = 0, so a_{11,10} = 0. Column 10 of D(1) then gives Δ_2(10) = b_10(1 − c_10)²/2 ≠ 0, and Δ″(10) = Δ_2(10) because η_10 = 0. ✗ So **Δ″(10) ≠ 0**.
- (c − w)Δ_2 ∈ N_5 vanishes at 11, so it equals βΔ″. If β = 0, Δ_2 and Δ″ sit on node w, against Δ″(10) ≠ 0 with c_10 ≠ w (see (e)). So β ≠ 0, and at k and k′ this gives Δ″ = 0.
- Then (c − w)Δ″ = βΔ″, so Δ″ sits on one node θ = c_10.
- Δ″·η² = Δ_2·η² − γΣ_H bη³ = −γΣ_H bη³ ≠ 0. Reason: the e_h = b_hη_h are nonzero with Σe_h = Σe_hη_h = 0 on three distinct η_h, so Σe_hη_h² ≠ 0.

**(c) No twins.** Let i ≠ j, both ≠ 11, have equal node, η and 1_T.
- By (a), e_i − e_j = αμ + βΔ″.
- Stage 11 gives α = 0, so Δ″ ∝ e_i − e_j.
- Then Δ″·η² ∝ η_i² − η_j² = 0. ✗

Stage 1 is included (η_1 = 0, node 0).

**(d) T = {2}.**
- V = η∘1_T ∈ E_5 has interpretation 0, so V = n·cD(c) + g(c)∘η + g_0·1_T.
- Stage 12 gives nD(1) = 0.
- Off T, g(c_i)η_i = 0 at three nodes, so g = 0.
- On T, η = g_0 = η_2 = 0. So the T-stages are twins and T = {2} by (c).

**(e) S and H.**
- Two S-stages at one node, or an S-stage at node 0, would be twins. So the S-nodes are distinct and nonzero.
- If w were an S-node, or Σ_H b = 0, the rule would have at most five node values containing 1 and, when b_1 ≠ 0, also 0.
  - With four nonzero nodes and b_1 = 0, degree 8 is impossible.
  - With five nodes containing 0 and 1, the cubic factor would be orthogonal to P_3 for the weight t(1 − t). ✗
- So w is no S-node, and Σ_H b ≠ 0.
- Three distinct η on H: two equal values with Σe_h = Σe_hη_h = 0 force e_11 = 0 or Σ_H b = 0. ✗

**(f) Carriers.** Write d_i = Δ″(i).
- Δ″ kills 1, e_2 and η. It sits on node θ, off H, and its only weighted carrier is stage 10, by (e).
- So d_2 = 0 and the other carriers form O ⊂ Z′ ∖ {2}.
- On O, η is nonzero (else a twin of stage 10) and pairwise distinct, by (c).
- Σ_O d_i = −d_10 ≠ 0 and Σ_O d_iη_i = 0 with nonzero terms. Hence **|O| ≥ 2**. ∎

### 3.2 Lemma 127.2 (rows) [PROOF]

Here η_i = a_{i2}, v³ = π(c) off stage 2, and v³ vanishes on stages ≤ 5 (the (α3) data: c_5 = 2u).

**(a) Av³.**
- E_4 = P_4(c) ⊕ span(e_2, η, cη), and for E_4 the pairing with b∘q(c), q ∈ P_4, gives R = p.
- So Av³ = Z_0(c) + (g_0′ + g_1′c)∘η off stage 2.
- Stage 4 gives g_0′ = −2u·g_1′. Stage 3 gives g_1′ = u³/(4η_3) = α_1.
- Hence a stage i ≥ 3 with (Av³)_i = 0 and c_i ≠ 2u is regular.

**(b) Chain.** Let f be the first stage ≥ 3 with node outside {0, u, 2u}. It exists and f ≥ 6.
- Av³ vanishes on stages ≤ f.
- A stage i with 5 < i < f at node 0 is regular with η_i = 0, a twin of stage 1. At node u it is a twin of stage 3. So **stages 4, …, f − 1 sit at 2u**.
- At f, Z_0(λ) ≠ 0 forces η_f ≠ 0, so f ∈ Z′ ∪ H.
- η_4 ≠ η_5 by 127.1(c).

**(c) Pin and commutator.**
- A²v³ ∈ E_5 vanishes on stages ≤ f + 1, in particular at stages 4 and 5. The class rule gives R(2u) = 0 with R = J_3 + n·tD.
- Since J_3(2u) = 4u⁵/15 ≠ 0, **D(2u) ≠ 0** and R = Ω.
- X(v³) = A(Av³ + c∘v³) − c∘Av³ has interpretation 0 and vanishes on stages ≤ f. So X = n·cD(c) + g(c)∘η + g_0e_2 with:
  - n = 0 and g(2u) = 0 from stages 4, 5;
  - g(u) = 0 from stage 3;
  - g(λ) = 0 from stage f.
- Hence g = 0, g_0 = 0 and **X(v³) = 0**.
- At stage f + 1 this reads a_{f+1,f}·π(λ)·(λ − c_{f+1}) = 0.

**(d) Second test vector.**
- A((c − λ)v³) vanishes on stages ≤ f + 1, and on stages ≤ f + 2 if c_{f+1} = λ.
- Its interpretation is (t − λ)Z_0 − J_3, pinned in the same way.
- So R = (t − λ)Z_0 − Ω = t(t − 2u)T_λ(t)/(60D(2u)). ∎

### 3.3 Lemma 127.3 (six configurations) [PROOF]

Facts used:
- stages 3 and 4 lie in Z′ ∪ H (η ≠ 0), and not both in H;
- a stage at an S-node other than its S-stage is in Z′;
- |Z′ ∖ {2}| = 3;
- the stages 4, …, f − 1 at 2u hold at most one S-stage.

**Case A: θ = 2u.** Then w ≠ 2u and 4, 5 ∈ Z′.
- **A1: 3 ∈ Z′.** Z′ = {2, 3, 4, 5}, so stage 6 cannot sit at 2u. Hence f = 6 ∈ H and w = λ.
- **A2: 3 ∈ H.** w = u.
  - If stage 6 sat at 2u, then Z′ = {2, 4, 5, 6} and f would be neither in Z′ nor in H (H sits at u). ✗
  - So f = 6 ∈ Z′.

**Case B: θ = u.** Then w ≠ u and 3 ∈ Z′.
- **B-i: 4 ∈ H.** w = 2u.
  - f ∉ H, so f ∈ Z′ with node λ ≠ u.
  - Hence O = {3, z} with c_z = u and z > f.
  - Stage 5 is neither in Z′ nor in S, so H = {4, 5, 11}.
  - Stage 6 cannot sit at 2u, so f = 6.
- **B-ii: 4 ∈ Z′.**
  - O = {3, z} with c_z = u.
  - f ∈ H, so w = λ.
  - Stage 5 is in S.
  - Stage 6 cannot sit at 2u, so f = 6.
- O ∌ 3 is impossible: then two stages of Z′ above f sit at u, f ∈ H, and stage 4 has no type.

**Case C: θ ∉ {u, 2u}.**
- O lies in stages ≥ f, so |O| = 2 and exactly one of 3, 4 is in Z′. The other is in H, so w ∈ {u, 2u}.
- So f ∈ Z′, f ∈ O and θ = λ.
- **C-i: 4 ∈ H.** Stage 5 ∈ H, H = {4, 5, 11}, f = 6.
- **C-ii: 3 ∈ H.** Stage 5 ∈ S, f = 6.

| | Z′ | H | w | θ = c_10 | stages 7, 8, 9 |
|---|---|---|---|---|---|
| A1 | 2, 3, 4, 5 | 6, k′, 11 | λ | 2u | k′, s_1, s_2 |
| A2 | 2, 4, 5, 6 | 3, k′, 11 | u | 2u | k′, s_1, s_2 |
| B-i | 2, 3, 6, z | 4, 5, 11 | 2u | u = c_z | z, s_1, s_2 |
| B-ii | 2, 3, 4, z | 6, k′, 11 | λ | u = c_z | z, k′, s_2 (5 ∈ S) |
| C-i | 2, 3, 6, z | 4, 5, 11 | 2u | λ = c_z | z, s_1, s_2 |
| C-ii | 2, 4, 6, z | 3, k′, 11 | u | λ = c_z | z, k′, s_2 (5 ∈ S) |

In every row 2u is a weighted node carried by a class other than those of stages 7 to 9: θ, w or c_5. ∎

### 3.4 Theorem 127A

**Statement.** Frame B, branch (B-II), |H| = 3, 10 ∈ S is empty.

**Proof [PROOF down to (E)].** Here f = 6. By 127.2(c), a_76 = 0 or c_7 = λ. Three rules decide stage 7.

- **(i) a_76 = 0 and 7 ∈ S.** Then Z_0(c_7) = 0, so c_7 = 2u. This is taken by another class. ✗
- **(ii) a_76 = 0 and 7 ∈ Z′ ∪ H at node u or λ.** Stage 7 is regular, so it is a twin of stage 3 or 6. ✗
- **(iii) c_7 = λ, and so a_76 ≠ 0.**
  - A²v³ vanishes at stage 7.
  - If 7 ∈ S, this is Ω(λ) = 0.
  - If 7 ∈ Z′ ∪ H, stages 6 and 7 share the node with different η, and the class rule gives Ω(λ) = 0.
  - So **K̃(u, λ) = 0**, with y = λ a weighted node.
  - By 127.2(d), A((c − λ)v³) vanishes on stages ≤ 8.
  - If 8 ∈ S, then T_λ(c_8) = 0, since c_8 ∉ {0, 2u}.
  - If stage 8 sits at node u with stage 3 (different η), the class rule gives T_λ(u) = 0, and u is a weighted node (w or θ).

| | stage 7 | outcome |
|---|---|---|
| A1 | s_1 | c_7 ≠ w = λ, then (i) ✗ |
| A1 | k′ | (iii); 8 = s_1: (E) with y = w, n = c_8 |
| A2 | k′ (node u) | (ii) ✗ |
| A2 | s_1 | (i) ✗, or (iii); 8 = s_2: (E); 8 = k′: T_λ(u) = 0, (E) with n = w |
| B-i | z (node u) | (ii) ✗ |
| B-i | s_1 | (i) ✗ (2u = w), or (iii); 8 = s_2: (E); 8 = z: (E) with n = θ = u |
| B-ii | z | (ii) ✗ |
| B-ii | s_2 | c_7 ≠ w = λ, then (i) ✗ (2u = c_5) |
| B-ii | k′ | (iii); 8 = s_2: (E); 8 = z: (E) with n = θ = u |
| C-i | s_1 | c_7 ≠ θ = λ, then (i) ✗ |
| C-i | z | (iii); 8 = s_1: (E) with y = θ |
| C-ii | k′ | (ii) ✗ |
| C-ii | s_2 | (i) ✗ |
| C-ii | z | (iii); 8 = s_2: (E); 8 = k′: (E) with n = w = u |

In every (E) the nodes 2u, y = λ and n are three different interior weighted nodes.

**Ending (E).** The weighted node values are 0 (if b_1 ≠ 0), 1, and c_{s_1}, c_{s_2}, θ, w, all with nonzero class weight.
- **b_1 = 0.** Five nodes with degree 8: the interior nodes are roots of q(y) = D(1 − y). K̃ vanishes at no ordered pair of distinct roots (Appendix 4, section 6, exact). ✗
- **b_1 ≠ 0.** The other three interior nodes are the roots of G(u, ·). With K̃(u, y) = 0 this gives P_12(u) = 0 and one of the two node sets. There T_y(n) ≠ 0 at both other twins: +0.0019256, −0.0052105 at u = 0.232706 and −0.0025515, −0.0063191 at u = 0.441617 (sessions 109, 117; Script EA Part C). ✗ ∎

**Corollary 127B.** Frame B is empty (122.1, 122A(a), (c), 123A to 125A, 127A). With Frame A (120A, 121A) and Frame C (126A, 126B), the sub-leaf |Z′| = 4 with dim W_4 = 1 is empty.

## 4. Computations to run

### Script EA (session 127)

**Purpose.**
- Part A: exact identities of 127.2.
- Part B: mechanical enumeration of all type and node patterns of stages 3 to 10 against the rules of 127.1 to 127.3, then rules (i) to (iii) on each survivor.
- Part C: the ending (E) at every real root of the exact eliminant, at 60 digits.

```python
import itertools, sympy as sp, mpmath as mp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, s, lam, x = sp.symbols('t u y s lam x')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u)
Z0 = sp.expand(sp.integrate(pi.subs(t, s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
Om = J3 - 2*u**4/(15*D(2*u))*t*D(t)
T = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A1 (t-2u) | K; Omega = J_3 - nu tD = -t(t-2u)K~/(60 D(2u)); J_3(2u) = 4u^5/15",
    Kr.is_zero and sp.cancel(sp.together(Om + t*(t - 2*u)*Kt/(60*D(2*u)))) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
out("A2 (t-lam) Z_0 - Omega = t(t-2u) T_lam/(60 D(2u)); T_lam(lam) = K~(u,lam)",
    sp.cancel(sp.together((t - lam)*Z0 - Om - t*(t - 2*u)*T/(60*D(2*u)))) == 0
    and sp.expand(T.subs(t, lam) - Kt.subs(t, lam)) == 0)
out("A3 X(v3) has interpretation 0; Z_0 = t^2 (t-2u)^2/4",
    sp.expand(sp.integrate((Z0 + t*pi).subs(t, s), (s, 0, t)) - t*Z0) == 0
    and sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
a32, a42, a43 = u**2/(2*x), -2*u**2/x, 4*u
out("A4 rows 3, 4: stage order, d_3 with kappa_3 = x^2 - 2ux/3, A eta = (u-c) eta, alpha_1 = ux/2",
    sp.simplify(a42*x + a43*u - 2*u**2) == 0
    and sp.simplify(a42*x**2 + a43*u**2 - 8*u**3/3 - (x**2 - 2*u*x/3)*a42) == 0
    and sp.simplify(a43*a32 + u*a42) == 0 and sp.simplify(u**3/(4*a32) - u*x/2) == 0)
# ---- Part B: enumeration
L = ['u', '2u', 'lam', 'a', 'b', 'c']
def canon(nd):
    first = []
    for z in nd:
        if z in ('a', 'b', 'c') and z not in first: first.append(z)
    return first == ['a', 'b', 'c'][:len(first)]
nds = [nd for nd in itertools.product(L, repeat=5) if canon(nd)]
def outcome(ty, node, w, Ss, f):
    if f != 6: return 'UNDECIDED'
    wn = {w} | {node[i] for i in Ss}
    n7, t7 = node[7], ty[7]
    if n7 == 'lam':
        if not ('lam' in wn and '2u' in wn): return 'UNDECIDED'
        n8, t8 = node[8], ty[8]
        if n8 in ('lam', '2u') or n8 not in wn: return 'UNDECIDED'
        if t8 == 'S' or any(node[i] == n8 for i in range(3, 8)): return 'E'
        return 'UNDECIDED'
    if t7 == 'S': return 'CONTRA' if n7 != '2u' else 'UNDECIDED'
    return 'CONTRA' if n7 == 'u' else 'UNDECIDED'
sigs, cnt, und = set(), {'CONTRA': 0, 'E': 0, 'UNDECIDED': 0}, []
for tp in sorted(set(itertools.permutations('ZZZHHSS'))):
    ty = dict(zip(range(3, 10), tp)); ty[10] = 'S'
    if ty[3] == 'S' or ty[4] == 'S': continue
    Hs = [i for i in range(3, 10) if ty[i] == 'H']
    Ss = [i for i in range(3, 11) if ty[i] == 'S']
    for nd in nds:
        node = {3: 'u', 4: '2u', 5: '2u'}; node.update(zip(range(6, 11), nd))
        if node[Hs[0]] != node[Hs[1]]: continue
        w = node[Hs[0]]; sn = [node[i] for i in Ss]
        if len(set(sn)) < 3 or w in sn: continue
        fs = [i for i in range(6, 10) if node[i] not in ('u', '2u')]
        if not fs: continue
        f = fs[0]
        if node[f] != 'lam' or ty[f] == 'S': continue
        if any(node[i] == 'u' for i in range(6, f)): continue
        O = [i for i in range(3, 10) if ty[i] == 'Z' and node[i] == node[10]]
        if len(O) < 2: continue
        sigs.add((f, ''.join(ty[i] for i in range(3, 7)), w, node[10]))
        o = outcome(ty, node, w, Ss, f); cnt[o] += 1
        if o == 'UNDECIDED': und.append((tp, nd))
expected = {(6, 'ZZZH', 'lam', '2u'), (6, 'HZZZ', 'u', '2u'), (6, 'ZHHZ', '2u', 'u'),
            (6, 'ZZSH', 'lam', 'u'), (6, 'ZHHZ', '2u', 'lam'), (6, 'HZSZ', 'u', 'lam')}
print("   configurations found:", sorted(sigs), flush=True)
print("   outcomes:", cnt, "; first undecided:", und[:5], flush=True)
out("B1 the surviving patterns are exactly the six configurations of Lemma 127.3 (all f = 6)",
    sigs == expected)
out("B2 every surviving pattern ends in a contradiction or in (E)",
    cnt['UNDECIDED'] == 0 and cnt['E'] > 0)
# ---- Part C: ending (E)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
quart = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5
res = sp.resultant(G, Kt.subs(t, y), y)
fl = sp.factor_list(res)[1]
print("   Res_y(G, K~): factor degrees", [(sp.degree(fc, u), m) for fc, m in fl], flush=True)
out("C0 126 D(2u) = quartic, and the eliminant is not identically zero",
    sp.expand(126*D(2*u) - quart) == 0 and res != 0)
mp.mp.dps = 60
Gp = sp.Poly(G, y); Ktf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(t, D(t), 'mpmath')
pairs, minT, us = 0, None, []
for fc, m in fl:
    if sp.degree(fc, u) < 1 or sp.rem(quart, fc, u) == 0: continue
    for r in sp.Poly(fc, u).real_roots():
        ur = mp.mpf(str(sp.N(r, 70)))
        ys = mp.polyroots([mp.mpf(str(sp.N(cf.subs(u, r), 70))) for cf in Gp.all_coeffs()],
                          maxsteps=500, extraprec=300)
        for i, yy in enumerate(ys):
            if abs(mp.im(yy)) > mp.mpf(10)**(-40): continue
            yy = mp.re(yy)
            if abs(Ktf(ur, yy)) > mp.mpf(10)**(-30): continue
            pairs += 1; us.append(ur)
            for j, n in enumerate(ys):
                if j == i: continue
                Tv = Ktf(ur, n) + 15*Df(2*ur)*n*(n - 2*ur)*(n - yy)
                print("   u = %s, y = %s, n = %s : T_y(n) = %s" % (mp.nstr(ur, 12),
                      mp.nstr(yy, 12), mp.nstr(n, 12), mp.nstr(Tv, 8)), flush=True)
                minT = abs(Tv) if minT is None else min(minT, abs(Tv))
known = all(any(abs(v - mp.mpf(k)) < mp.mpf(10)**(-10) for v in us)
            for k in ('0.232705638291241', '0.441617116131536'))
out("C1 (60 digits) both known node sets appear among the real common points of G and K~", known)
out("C2 (60 digits) T_y(n) != 0 at every other twin n, at every real common point "
    "(expected +0.0019256, -0.0052105; -0.0025515, -0.0063191)",
    pairs >= 2 and minT is not None and minT > mp.mpf(10)**(-6))
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B, branch (B-II), |H| = 3, "
      "10 in S): Part A exact; Part B a mechanical enumeration of the combinatorial rules of "
      "Lemmas 127.1-127.3 and of rules (i)-(iii) of Theorem 127A (it checks the case tree, not "
      "the lemmas); Part C exact elimination, then 60-digit numbers. With ALL PASS the sub-case "
      "is empty for b_1 != 0 on numbers (C2); for b_1 = 0 it rests on the exact gcd of "
      "Appendix 4 section 6, not recomputed here.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1, A2 FAIL:** the forms of Ω or T_λ in 127.2 are wrong, and (E) must be restated.
- **A3 FAIL:** X(v³) is not a defect, and the dichotomy at stage 7 fails.
- **A4 FAIL:** α_1 or the row data are wrong. Only constants are affected.
- **B1 FAIL:** Lemma 127.3 missed or over-counted a configuration. The printed list shows which.
- **B2 FAIL:** some pattern escapes rules (i) to (iii) and is printed. It would be a residual to treat by hand, and a candidate shape under item 10 of the brief.
- **C1 FAIL:** the eliminant or the root-finding differs from Appendix 4, section 6. Read the printed points.
- **C2 FAIL:** T_y(n) vanishes at some real common point. Then (E) is satisfiable there. Every theorem since session 109 that ends in (E) would be open at that point, and the point would be a candidate to carry to rows.

ALL PASS confirms the case tree and the numbers, not the arguments of 127.1 and 127.2.

**Expected time.** Under one minute; Part B loops over about half a million patterns.


---

<!-- session 128, 2026-12-17 05:49, 17 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to EA was given to me. Session 127 is refereed and stands. New: first work on row M = 1 with m = 1 and z ≥ 2, framed from scratch. The sub-leaf **(W1)** (dim W_4 = 1) with 12 ∉ T is cut by hand proof to one residual frame **(M1-P)**, and (M1-P) is closed in three of its six stage patterns. Not closed: three patterns of (M1-P), and two sub-leaves not yet touched. No candidate, but one pattern, (P3), has a square scalar count and is a place to watch.

**Established this session.**
- **R [CHECKED].** 127.1 (every step, including Δ″(10) ≠ 0 and the carrier count), 127.2, the type count of 127.3 in cases A, B, C, and all fourteen lines of the table of 127A.
- **Lemma 128.1 (frame, any z) [PROOF, given the (α3) data].** In M = 1, m = 1, with T = supp τ at node x and T_w its weighted stages:
  - ρ = b∘1_T is a nonzero row of N_6, Σ_{T_w} b = 0 and |T_w| ≥ 2;
  - off T, Av³ = Z_0(c) + α_1(c − 2u)∘η, so the first off-T stage f with node outside {0, u, 2u} has η_f ≠ 0;
  - with S the weighted stages off T other than stage 1: |S| ≥ 5, and |S| = 5 forces five distinct nonzero S-nodes.
- **Lemma 128.2 (trichotomy) [PROOF].** In (W1) with 12 ∉ T: Z′ ⊇ {3, 4, f}, dim E_5 ≥ 10, and one of three cases holds.
  - (N1): N_5 = span(Δ_2) = span(ρ).
  - (N2a): the global form holds on E_5, η is constant on T, and Δ_2 is a zero-sum row on T.
  - (N2b): the global form holds, T = {2, k} with b_k = −b_2, and N_5 = N_6 = span(e_k − e_2, Δ_2).
- **Lemma 128.3 (S-run) [PROOF; it re-proves 122.2, which I cannot see].**
- **Theorem 128A [PROOF down to (E)].** (N1) and (N2b) are empty with no numbers. (N2a) with |T| = 3 ends in (E). (N2a) with |T| = 2 is the residual (M1-P):
  - T = {2, 11}, b_11 = −b_2, x = w ≠ 1, Δ_2 = δ(e_11 − e_2);
  - N_5 = span(e_11 − e_2, ρ′) with ρ′ = a_11 − w·e_1;
  - 10 ∈ S and a_{11,10} ≠ 0.

  This is the frame (b0) of 117B, 118.1 and 123A, with the τ-pair as its pair.
- **Proposition 128B [PROOF down to (E) or (R9)].** In (M1-P), f ∈ {6, 7} and stages 5, …, f − 1 sit at 2u. Three patterns are empty, exactly for b_1 = 0 and on hand numbers at the two node sets for b_1 ≠ 0:
  - (Pb): {5, 6} = one S-stage and z, f = 7;
  - (Pc): Z′ = {3, 4, 6, 9};
  - (Pd): Z′ = {3, 4, 6, 8}, by (R9).
- **Open in (M1-P):**
  - (P3) Z′ = {3, 4, 6}. S has six stages, so the rule has seven nodes when b_1 ≠ 0. Then c_7 = y, K̃(u, y) = 0, T_y(c_8) = 0 and (R9): with the two quadrature conditions, five equations for five nodes **[SKETCH: a square count]**.
  - (P4a) Z′ = {3, 4, 5, 6} with 2u not an S-node.
  - (P4e) Z′ = {3, 4, 6, 7}, the shape {6, 7} of 123A; its transfer is not checked.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1; z = 2 with W_3 = 0; L-W4 | empty: proof + exact | D, 34A–63A, 105A; 12D, 13B; 43–70 |
| L-α3Z, M = 0, all sub-leaves but one | empty: proof; exact; numbers pending (DF–EA) | 71A–127A |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| **M = 1, m = 1, z ≥ 2: (W1), 12 ∉ T, off (M1-P)** | **empty: proof; numbers** | **128.1–128A** |
| **same: (M1-P), patterns (Pb), (Pc), (Pd)** | **empty: proof; numbers** | **128B; 118A numbers** |
| **same: (M1-P), patterns (P3), (P4a), (P4e)** | **open: reduced systems** | **128B** |
| M = 1, m = 1: (W1) with 12 ∈ T (x = 1); (W2) dim W_4 = 2 | open: not started | 128.1 |
| L-L2; L-K; L-M1m3 | open | 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Glossary added.**
- T_w = T ∩ J. S = weighted stages off T other than stage 1. Z′_o = zero-weight stages off T.
- (W1): η = κ on T_w and η = 0 on S. (W2): dim W_4 = 2.
- ε = e_11 − e_2, ρ′ = a_11 − w·e_1, h_j = 1 − c_j.
- (R9): b_9h_9²(3h_10 − 2h_9)g(c_9) + b_10h_10³g(c_10) = 0, with g = t(t − 2u)T_y(t).
- The rest is session 127's glossary: global form, class rule, v³, Z_0, J_3, K̃, Ω, T_λ, (E).

**Resting on (not visible to me).**
- The (α3) data for every m = 1 shape (24A, 27A): c_3 = u, c_4 = c_5 = 2u, 3, 4 ∉ T, η_3η_4 ≠ 0, τ = τ_2·1_T, D_4 = span(1_T, η, cη). I use it as session 127 lists it. **Session 129 should confirm that 27A states it for M = 1.**
- 113.1, used only for the list of sub-leaves.
- 103A: in a six-node rule with 0, 2u, 1, the other nodes are roots of G(u, ·).
- The numbers of sessions 109, 117 and 118.
- Butcher's bound; 58.1.

**Agenda.** R: settled through 127; 128.1 to 128B unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 5 sessions left): 129 (P3), (P4a), (P4e); 130 (W1) with x = 1 and (W2), then counts for L-L2, L-K, L-M1m3; 131 notes on F and H; 132–133 G in full.

**Where session 129 should start.**
1. Referee 128.2 (the step N_5 = N_6 in (N2b) and its carrier count) and 128A's column steps.
2. (P4e): stage 7 = z. If a_76 = 0, ψ = (a_{11,8}, a_{11,9}, a_{11,10}) kills Z_0, tZ_0, Ω and (t − λ)(t − c_7)π on c_8, c_9, c_10. If c_7 = λ, use the class rule and v⁴. This is 123A's shape {6, 7}, to be re-derived.
3. (P3) and (P4a): add the tests ρ′·V = 0 for V = c∘Av⁴ and (c − c_8)∘Av⁴ (degree 5 only if Av⁴ counts as degree 5: check), the row Δ_3 at column 8, and ε ∈ N_6 (stages 2 and 11 agree on E_6).

```json
{"session": 128, "item": "R+E",
 "verdict": "Session 127 refereed, stands (127.1 incl. Delta''(10) != 0 and carriers, 127.2, type count of 127.3, all 14 lines of 127A). New, row M = 1 with m = 1, z >= 2 (first work, framed from scratch; T = supp tau at node x, T_w = weighted T-stages, S = weighted off-T stages other than stage 1). Lemma 128.1 (any z, given the alpha3 data): rho = b*1_T is a nonzero row of N_6, sum_{T_w} b = 0, |T_w| >= 2; off T, A v3 = Z_0(c) + alpha_1 (c-2u) eta, so the first off-T stage f with node outside {0,u,2u} has eta_f != 0; |S| >= 5, and |S| = 5 forces five distinct nonzero S-nodes. Sub-leaves: (W1) dim W_4 = 1 (eta = kappa on T_w, 0 on S; Z' contains 3, 4, f) and (W2) dim W_4 = 2. Lemma 128.2, (W1) with 12 not in T: dim E_5 >= 10 and exactly one of (N1) N_5 = span(Delta_2) = span(rho); (N2a) global form on E_5, eta constant on T, Delta_2 a zero-sum row on T; (N2b) global form, T = {2,k}, b_k = -b_2, N_5 = N_6 = span(e_k - e_2, Delta_2). Theorem 128A: (N2b) empty by proof (E_6 = E_5, N_5 is A- and C-invariant, no off-T twins by merge + Butcher, the dead single-node row Delta' has at most two carriers with eta in {0, g(theta)}, so Delta'.1 = Delta'.eta = 0 kill it); (N1) empty by proof (|T_w| >= 3, counts force T = {2,10,11}, Z' = {3,4,f}, |S| = 5, rho A = 0, column 9 forces f = 9, impossible); (N2a) with |T| = 3: x = 1 impossible, else T = {2,10,11}, f = 6, S-run (Lemma 128.3, re-proving 122.2) gives ending (E) (exact for b_1 = 0; T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 at the two node sets); (N2a) with |T| = 2 is the residual (M1-P): T = {2,11}, b_11 = -b_2, x = w != 1, Delta_2 = delta(e_11 - e_2), N_5 = span(e_11 - e_2, rho'), rho' = a_11 - w e_1, 10 in S, a_{11,10} = b_10 h_10^2/(2 b_11 (1-w)) != 0, off-T twins only as a pair {i,10}; this is frame (b0) of 117B/118.1/123A with the tau-pair. Proposition 128B: in (M1-P) f in {6,7}, stages 5..f-1 at 2u; Delta_3 = a eps + lambda rho', lambda = b_11(1-w)(1+2c_10-3w)/3, a_{11,9} : a_{11,10} = b_9 h_9^2 (3h_10-2h_9) : b_10 h_10^3 (re-derived); patterns (Pb) {5,6} = {S,z}, f = 7 and (Pc) Z' = {3,4,6,9} end in (E); (Pd) Z' = {3,4,6,8} ends in (R9), whose eight terms (118A) have no vanishing sum. Open in (M1-P): (P3) Z' = {3,4,6} (seven-node rule for b_1 != 0; K~(u,y) = 0, T_y(c_8) = 0, (R9), two quadrature conditions: five equations, five nodes, a square count, sketch); (P4a) Z' = {3,4,5,6} with 2u not an S-node; (P4e) Z' = {3,4,6,7} (123A's shape {6,7}, transfer unchecked). Also open in M = 1, m = 1: (W1) with 12 in T (x = 1), (W2). Open elsewhere: L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script EB: column identities and S-run identities exact, right-Radau certificate exact, T_y(n) and (R9) at 60 digits after exact elimination. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 127; 128.1, 128.2, 128.3, 128A, 128B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: L-alpha3Z with M = 0 empty up to pending numbers/gcds (DF-EA) and (Z12-R2) main kappa = 0 (DE A4 / DU A2); M = 1, m = 1, z >= 2: (W1) with 12 not in T reduced to residual (M1-P) with patterns (P3), (P4a), (P4e) open; (W1) with x = 1 and (W2) not started; L-L2, L-K, L-M1m3 open", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in sessions 132-133", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: (M1-P) patterns (P4e), (P3), (P4a) with the rho'-tests, Delta_3 at column 8 and eps in N_6; then (W1) with x = 1 and (W2)",
 "all_settled": false}
```

## 2. Check of the previous session

**127.1 [CHECKED].**
- Column 11 of D(1) gives b_12a_{12,11} = b_11(1 − w), so Δ_2(11) = b_11(1 − w)²/2 and Δ″(11) = 0. ✓
- (Δ_2A)(11) = Δ_2(12)a_{12,11} = 0, so Δ_2A = β_2Δ″. ✓
- If Δ″(10) = 0 then a_{11,10} = 0, and columns 10 of D(1) and Δ_2 give Δ_2(10) = b_10(1 − c_10)²/2 ≠ 0 = Δ″(10). ✓
- (c − w)Δ_2 = βΔ″ with β ≠ 0, so Δ″ vanishes on H and sits on the node w + β = c_10. ✓
- Carriers: d_2 = 0 from Δ″·1_T; η ≠ 0 and distinct on O; Σ_O d = −d_10 ≠ 0 with Σ_O dη = 0 needs |O| ≥ 2. ✓

**127.2 [CHECKED].** A stage before f at node 0 or u is regular, hence a twin of stage 1 or 3. The pin R(2u) = 0 uses η_4 ≠ η_5 at two off-T stages. ✓

**127.3 [CHECKED].** I re-ran the count in cases A, B, C from the facts "stages 3, 4 ∈ Z′ ∪ H, not both in H", "|Z′ ∖ {2}| = 3" and "w is no S-node". The same six configurations result, all with f = 6. In B-i and C-i stage 5 must be in H because w = 2u is no S-node. ✓

**127A [CHECKED].** All fourteen lines.
- In each line with c_7 = λ, a_76 ≠ 0 follows from the no-twin lemma or from Z_0(λ) ≠ 0.
- The class rule at stages 6, 7, or at stages 3, 8, uses two stages with different η.
- 2u is carried by a class other than those of stages 7 to 9. ✓

No error found.

## 3. Work

### 3.0 Setting

12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0; M = 1, m = 1. T = supp τ sits on the node x = c_2, and T_w = T ∩ J ≠ ∅. η = A1_T, and v³ = π(c)∘(1 − 1_T). The (α3) data are cited (see "Resting on"). Every non-polynomial defect vanishes at stage 1.

Tools used repeatedly:
- **Merge.** Two stages with identical rows give an 11-stage method of the same order, against Butcher's bound.
- **Deletion.** A zero-weight stage that no later stage uses can be deleted, with the same contradiction.
- **Module.** N_6A ⊂ N_5 and N_6C ⊂ N_5.

### 3.1 Lemma 128.1 (frame) [PROOF]

**(a)** For V ∈ E_6, τ∘V is a defect of degree ≤ 8, so b·(1_T∘V) = 0. Hence ρ = b∘1_T ∈ N_6. V = 1 gives Σ_{T_w} b = 0, so |T_w| ≥ 2.

**(b)** E_4 = P_4(c) + span(1_T, η, cη). Pairing with b∘q(c), q ∈ P_4, shows that the polynomial part of V ∈ E_4 is its interpretation.
- So Av³ = Z_0(c) + (g_0 + g_1c)∘η + g_2·1_T.
- Rows 3 and 4 (v³ vanishes on stages ≤ 4) give g_1 = α_1 = u³/(4η_3) and g_0 = −2uα_1.
- If f is the first off-T stage with node outside {0, u, 2u}, then v³ vanishes below f and (Av³)_f = 0 with Z_0(c_f) ≠ 0. So η_f ≠ 0.
- f exists, else there are at most four node values.

**(c)** Nonzero class weights occur only at node 0 and at S-nodes, by (a).
- A degree-8 rule needs five nodes, and six if both 0 and 1 are nodes. For five nodes containing 0 and 1, the cubic factor would be orthogonal to itself for the weight t(1 − t).
- Stage 12 ∈ S when 12 ∉ T. Counting gives |S| ≥ 5, and |S| = 5 forces five distinct nonzero S-nodes. ∎

**Sub-leaves [given 113.1].** For z ≥ 2, dim W_4 ∈ {1, 2}.
- **(W1):** η = κ on T_w and η = 0 on S. Then b_3 = b_4 = b_f = 0, so Z′_o ⊇ {3, 4, f}.
- **(W2):** dim W_4 = 2.

### 3.2 Lemma 128.2 (trichotomy in (W1), 12 ∉ T) [PROOF]

**Independence.** Let p(c) + g(c)∘η + g_0·1_T + g_1·1_T∘η = 0 with p ∈ P_5, g ∈ P_2.
- Pair with b∘q(c), q ∈ P_3. The three defect terms have degree ≤ 8 and vanish, so p ⊥ P_3. Stage 1 gives p(0) = 0, so p = k·tD.
- Stage 12 (η_12 = 0, 12 ∉ T) gives kD(1) = 0, so k = 0.
- Stages 3, 4, f give g = 0. Then g_0 + g_1η = 0 on T.

So dim E_5 ≥ 10 and dim N_5 ≤ 2, with Δ_2, ρ ∈ N_6 ⊂ N_5.

**(N1): dim N_5 = 1.** Then ρ ∝ Δ_2.

**dim N_5 = 2.** Then E_5 = P_5(c) ⊕ span(1_T, η, cη, c²η), which is the global form.
- 1_T∘η ∈ E_5 forces η = κ on all of T.
- So the T-stages agree on E_5, and the zero-sum rows on T, Z_T, lie in N_5. Hence |T| ≤ 3.
- **(N2a):** Δ_2 ∈ Z_T.
- **(N2b):** otherwise |T| = 2, T = T_w = {2, k}, b_k = −b_2, N_5 = span(ε_k, Δ_2) with ε_k = e_k − e_2 ∝ ρ. Both lie in N_6, so N_5 = N_6 and E_6 = E_5. ∎

### 3.3 Lemma 128.3 (S-run) [PROOF]

**Hypotheses.**
- The global form on E_5.
- A pin: an S-stage at 2u below f, or two off-T stages at 2u with different η.
- Stages f + 1 and f + 2 in S, with nodes outside {0, 2u}.

**Claim.** D(2u) ≠ 0, c_{f+1} = λ = c_f, K̃(u, λ) = 0 and T_λ(c_{f+2}) = 0.

**Proof.**
- A²v³ vanishes on stages ≤ f + 1. The pin gives R(2u) = 0 for R = J_3 + n·tD. Since J_3(2u) = 4u⁵/15 ≠ 0, D(2u) ≠ 0 and R = Ω.
- X(v³) has interpretation 0 and vanishes on stages ≤ f. The pin gives n = 0 and g(2u) = 0. Stages 3 and f give g(u) = g(λ) = 0, and stage 2 gives g_0 = 0. So X(v³) = 0.
- At stage f + 1: a_{f+1,f}·π(λ)·(λ − c_{f+1}) = 0.
- (Av³)_{f+1} = a_{f+1,f}π(λ) = Z_0(c_{f+1}) ≠ 0, so c_{f+1} = λ and Ω(λ) = 0.
- A((c − λ)v³) vanishes on stages ≤ f + 2. It has R = (t − λ)Z_0 − Ω = t(t − 2u)T_λ/(60D(2u)), so T_λ(c_{f+2}) = 0. ∎

### 3.4 Theorem 128A

**Statement.** In (W1) with 12 ∉ T, only the frame (M1-P) remains.

**(N2b) is empty [PROOF].**
- *No off-T twins.* Let i < j be off T with equal node and η.
  - j = 12 is impossible, because N_5 vanishes at stage 12.
  - Otherwise e_j − e_i ∈ N_5, so N_5 = span(ε_k, e_j − e_i), with tops k ≠ j.
  - N_5A ⊂ N_5 and A lowers tops, so the row with the lower top is dead: a_j = a_i or a_k = a_2. Merge. ✗
  - So S ∪ {1} is at least six stages on distinct nodes.
- *The dead row.* Let t_0 < t_1 be the two tops of N_5.
  - If k = t_0 then ε_kA = 0. ✗
  - So some Δ′ ∈ N_5 has top t_0 < k, with Δ′A = 0 and Δ′C = θ_0Δ′. It is a single-node row.
- *Carriers.* Δ′(k) = 0, and Δ′·1_T = 0 gives Δ′(2) = 0. So the carriers are off T.
- *Values of η.* η∘η ∈ E_6 = E_5, so η² = R(c) + g(c)∘η + g_0·1_T. R vanishes at the six nodes of S ∪ {1}, so R = 0. Hence off T, η is 0 or g(c).
- *Conclusion.* By the no-twin step Δ′ has at most two carriers, one with η = 0 and one with η = g(θ_0) ≠ 0. Then Δ′·1 = Δ′·η = 0 give Δ′ = 0. ✗

**(N1) is empty [PROOF].**
- If T_w = {i, j}, then e_j − e_i ∈ N_6, and a_j − a_i ∈ N_5 = span(ρ) has top < j. So a_j = a_i. Merge. ✗
- So |T| ≥ 3. With |Z′_o| ≥ 3 and |S| ≥ 5 the count 1 + 3 + 3 + 5 = 12 is exact: T = T_w = {2, k, k′}, Z′ = {3, 4, f}, and S is five stages on distinct nonzero nodes.
- ρA ∈ N_5 has top below top(ρ), so **ρA = 0**.
- b_11 ≠ 0 (deletion). If 11 ∉ T, then Δ_2(11) = b_11(1 − w)²/2 = 0 puts two S-stages at node 1. ✗ So k′ = 11.
- If 10 ∉ T: (ρA)(10) = b_11a_{11,10} = 0. Columns 10 of D(1) and Δ_2 give b_10(1 − c_10)² = 0. Then either b_10 = 0 with a_{12,10} = 0 (deletion ✗), or c_10 = 1 ✗. So T = {2, 10, 11}.
- Column 9: (ρA)(9) = 0 removes rows 10 and 11 from D(1) and from Δ_2(9) = 0, leaving b_9(1 − c_9)² = 0. So b_9 = 0 and 9 = f.
- Then stages 5 to 8 are S-stages before f. By 128.1(b) each has Z_0(c) = 0. ✗

**(N2a) with |T| = 3 ends in (E) [PROOF down to (E)].** The count is exact again: Z′_o = {3, 4, f}, and S is five stages on distinct nonzero nodes. N_5 = Z_T.
- 11 ∈ T: otherwise w = 1, stages 11 and 12 are twins on E_5, and e_12 − e_11 ∈ Z_T. ✗
- x = 1 is impossible. Then Δ_2(11) = 0 and Δ_2 = δ(e_k − e_2).
  - If k ≠ 10, column 10 gives b_10(1 − c_10)² = 0, so 10 = f. ✗
  - If k = 10, then Δ_2(10) = b_10(1 − x) = 0. ✗
- x ≠ 1. If 10 ∉ T, then (Δ_2A)(10) = Δ_2(11)a_{11,10} = 0, and column 10 gives b_10 = 0 with stage 10 unused. ✗ So T = {2, 10, 11}.
- Stages 5 to 9 are f and four S-stages. An S-stage before f has Z_0(c) = 0, so it is stage 5 alone and f = 6.
- The S-run on stages 7, 8 (pin: stage 5) gives (E): 2u, y = c_7, n = c_8 with K̃(u, y) = 0 and T_y(n) = 0.
- **(E).**
  - b_1 = 0: the five S-nodes are right-Radau nodes, and K̃ vanishes at no pair of them (Appendix 4, section 6, exact). ✗
  - b_1 ≠ 0: a six-node rule 0, 2u, three twins, 1, so P_12(u) = 0. There T_y(n) = +0.0019256, −0.0052105, −0.0025515, −0.0063191. ✗ (numbers; Script EB)

**(N2a) with |T| = 2: the frame (M1-P) [PROOF].** T = T_w = {2, k}, ε_k ∈ N_6, and ρ′ = a_k − a_2 ∈ N_5 is nonzero (merge) with top < k. So N_5 = span(ε_k, ρ′).
- 11 ∈ T, as above (N_5 vanishes at stage 12). So k = 11, x = w, δ = b_11(1 − w)²/2 and w ≠ 1.
- Column 10 gives b_11(1 − w)a_{11,10} = b_10h_10²/2.
  - b_10 = 0 makes stage 10 unused. ✗
  - c_10 = 1 makes it a twin of stage 12. ✗
  - So **10 ∈ S and a_{11,10} ≠ 0**.
- Off-T twins i < j ≤ 10: e_j − e_i = βρ′ (stage 11 kills the ε-part). If j ≠ 10 then a_{11,10} = 0. ✗ So twins occur only as a pair {i, 10}. ∎

### 3.5 Proposition 128B (patterns of (M1-P))

**Columns [PROOF].** Δ_3 ∈ N_5, so Δ_3 = a·ε + λρ′.
- Columns 11 and 10 give a = b_11(1 − w)²(2 + w)/3 and λ = b_11(1 − w)(1 + 2c_10 − 3w)/3.
- If 9 ∈ S, eliminating a_{10,9} and a_{12,9} from D(1), Δ_2(9) = 0 and Δ_3(9) = λa_{11,9} gives a_{11,9} = b_9h_9²(3h_10 − 2h_9)/(2b_11(1 − w)h_10).
- Hence a_{11,9} : a_{11,10} = b_9h_9²(3h_10 − 2h_9) : b_10h_10³. This is 118.1, re-derived.

**Chain [PROOF].** A stage before f at node 0 or u is regular, hence a twin of stage 1 or 3 with top ≠ 10. ✗ So stages 5, …, f − 1 sit at 2u, pairwise non-twin: at most one S-stage and z. So f ∈ {6, 7}.

Patterns of stages 5 to 10 (10 ∈ S):

| | 5 | 6 | 7 | 8 | 9 | 10 | outcome |
|---|---|---|---|---|---|---|---|
| (P3) | S | f | S | S | S | S | open; seven nodes if b_1 ≠ 0 |
| (P4a) | z | f | S | S | S | S | (E) if some S-node is 2u; else open |
| (Pb) | S, z in either order | | f | S | S | S | S-run: (E) ✗ |
| (Pc) | S | f | S | S | z | S | S-run: (E) ✗ |
| (Pd) | S | f | S | z | S | S | (R9) ✗ |
| (P4e) | S | f | z | S | S | S | open (123A's shape {6, 7}) |

For |Z′| = 4, S has five stages on distinct nonzero nodes, so (E) is decided as in 3.4.

**(P4a) [PROOF].** The pin is the class rule at stages 4, 5. If c_7 = 2u, then a_76 = 0, X(v³)_8 = 0 gives c_8 = λ, and A((c − λ)v³) vanishes at stage 9. That is (E) with n = c_9.

**(Pd) [PROOF down to (R9)].**
- As in the S-run, c_7 = y = λ and K̃(u, y) = 0.
- v⁴ = (c − y)v³ vanishes on stages ≤ 7, and Av⁴ ∈ E_5 on stages ≤ 8 and at stage 1.
- ρ′·Av⁴ = 0 reads a_{11,9}g(c_9) + a_{11,10}g(c_10) = 0. With the column ratio this is (R9).
- b_1 = 0: 2u and y are right-Radau nodes. ✗ (exact)
- b_1 ≠ 0: c_9, c_10 are the other two twins. The two terms of (R9) are +1.798e-5, −3.31e-6 and −3.525e-5, −1.396e-5 at u = 0.232706, and −2.375e-5, +1.214e-5 and +6.598e-5, +3.009e-5 at u = 0.441617 (118A). No sum vanishes. ✗ (numbers; Script EB)

**(P3) [SKETCH].** The S-run and the test above give K̃(u, y) = 0, T_y(c_8) = 0 and (R9) for the nodes 2u, y, c_8, c_9, c_10. For b_1 ≠ 0 the seven-node rule adds two conditions: five equations, five unknowns. For b_1 = 0 there are six equations. This count is not a proof in either direction, and further tests are listed in the STATE.

## 4. Computations to run

### Script EB (session 128)

**Purpose.**
- Part A: exact identities of 128.3 and of the columns in 3.5.
- Part B: exact right-Radau certificate for (E) with b_1 = 0.
- Part C: T_y(n) and (R9) at every real common point of G and K̃, at 60 digits, with the six-node weights recomputed.

```python
import sympy as sp, mpmath as mp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, s, lam, a = sp.symbols('t u y s lam a')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u)
Z0 = sp.expand(sp.integrate(pi.subs(t, s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
Om = J3 - 2*u**4/(15*D(2*u))*t*D(t)
T = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A1 Omega(2u) = 0; Omega = -t(t-2u)K~/(60 D(2u)); J_3(2u) = 4u^5/15",
    Kr.is_zero and sp.cancel(sp.together(Om.subs(t, 2*u))) == 0
    and sp.cancel(sp.together(Om + t*(t - 2*u)*Kt/(60*D(2*u)))) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
I4 = sp.expand(sp.integrate(((s - lam)*pi.subs(t, s)), (s, 0, t)))
out("A2 interpretation of A((c-lam)v3) = (t-lam)Z_0 - J_3; pinned form t(t-2u)T_lam/(60 D(2u))",
    sp.expand(I4 - ((t - lam)*Z0 - J3)) == 0
    and sp.cancel(sp.together((t - lam)*Z0 - Om - t*(t - 2*u)*T/(60*D(2*u)))) == 0
    and sp.expand(T.subs(t, lam) - Kt.subs(t, lam)) == 0)
out("A3 X(v3) has interpretation 0",
    sp.expand(sp.integrate((Z0 + t*pi).subs(t, s), (s, 0, t)) - t*Z0) == 0)
b9, b10, b11, b12, w, c9, c10 = sp.symbols('b9 b10 b11 b12 w c9 c10')
a109, a119, a129, a1110, a1210 = sp.symbols('a109 a119 a129 a1110 a1210')
h9, h10 = 1 - c9, 1 - c10
s10 = sp.solve([b11*a1110 + b12*a1210 - b10*h10,
                b11*w*a1110 + b12*a1210 - b10*(1 - c10**2)/2], [a1110, a1210], dict=True)[0]
lamc = sp.simplify((b11*w**2*s10[a1110] + b12*s10[a1210] - b10*(1 - c10**3)/3)/s10[a1110])
out("A4 column 10: a_{11,10} = b_10 h_10^2/(2 b_11 (1-w)); lambda = b_11(1-w)(1+2c_10-3w)/3",
    sp.simplify(s10[a1110] - b10*h10**2/(2*b11*(1 - w))) == 0
    and sp.simplify(lamc - b11*(1 - w)*(1 + 2*c10 - 3*w)/3) == 0)
s9 = sp.solve([b10*a109 + b11*a119 + b12*a129 - b9*h9,
               b10*c10*a109 + b11*w*a119 + b12*a129 - b9*(1 - c9**2)/2,
               b10*c10**2*a109 + b11*w**2*a119 + b12*a129 - b9*(1 - c9**3)/3 - lamc*a119],
              [a109, a119, a129], dict=True)[0]
out("A5 column 9: a_{11,9} = b_9 h_9^2 (3h_10 - 2h_9)/(2 b_11 (1-w) h_10)",
    sp.simplify(s9[a119] - b9*h9**2*(3*h10 - 2*h9)/(2*b11*(1 - w)*h10)) == 0)
out("A6 Delta_3(11) = b_11 (1-w)^2 (2+w)/3",
    sp.simplify(b11*(1 - w) - b11*(1 - w**3)/3 - b11*(1 - w)**2*(2 + w)/3) == 0)
# ---- Part B: right-Radau certificate (b_1 = 0)
q = lambda z: sp.expand(D(1 - z))
dd = sp.cancel((q(y) - q(a))/(y - a))
resB = sp.resultant(sp.expand(dd), sp.expand(Kt.subs({u: a/2, t: y})), y)
gB = sp.gcd(sp.Poly(sp.numer(sp.together(resB)), a), sp.Poly(sp.expand(126*q(a)), a))
out("B1 (exact) no two distinct right-Radau nodes 2u, y satisfy K~(u,y) = 0", gB.degree() == 0)
# ---- Part C: T_y(n) and (R9) at the real common points of G and K~
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
quart = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5
res = sp.resultant(G, Kt.subs(t, y), y)
fl = sp.factor_list(res)[1]
print("   Res_y(G, K~): factor degrees", [(sp.degree(fc, u), m) for fc, m in fl], flush=True)
mp.mp.dps = 60
Gp = sp.Poly(G, y); Ktf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(t, D(t), 'mpmath')
pts, minT, minR, exact8, us = 0, None, None, True, []
for fc, m in fl:
    if sp.degree(fc, u) < 1 or sp.rem(quart, fc, u) == 0: continue
    for r in sp.Poly(fc, u).real_roots():
        ur = mp.mpf(str(sp.N(r, 70)))
        ys = mp.polyroots([mp.mpf(str(sp.N(cf.subs(u, r), 70))) for cf in Gp.all_coeffs()],
                          maxsteps=500, extraprec=300)
        if any(abs(mp.im(z)) > mp.mpf(10)**(-40) for z in ys): continue
        ys = [mp.re(z) for z in ys]
        for i, yy in enumerate(ys):
            if abs(Ktf(ur, yy)) > mp.mpf(10)**(-30): continue
            pts += 1; us.append(ur)
            n1, n2 = [ys[j] for j in range(3) if j != i]
            nodes = [mp.mpf(0), 2*ur, yy, n1, n2, mp.mpf(1)]
            V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
            for k in range(6):
                rhs[k] = mp.mpf(1)/(k + 1)
                for j in range(6): V[k, j] = nodes[j]**k
            wt = mp.lu_solve(V, rhs)
            for k in (6, 7, 8):
                if abs(sum(wt[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1)) > mp.mpf(10)**(-40):
                    exact8 = False
            Ty = lambda z: Ktf(ur, z) + 15*Df(2*ur)*z*(z - 2*ur)*(z - yy)
            g = lambda z: z*(z - 2*ur)*Ty(z)
            for n in (n1, n2):
                print("   u = %s, y = %s, n = %s : T_y(n) = %s" % (mp.nstr(ur, 12), mp.nstr(yy, 12),
                      mp.nstr(n, 12), mp.nstr(Ty(n), 8)), flush=True)
                minT = abs(Ty(n)) if minT is None else min(minT, abs(Ty(n)))
            for (i9, i10) in ((3, 4), (4, 3)):
                x9, x10 = nodes[i9], nodes[i10]; k9, k10 = 1 - x9, 1 - x10
                t1 = wt[i9]*k9**2*(3*k10 - 2*k9)*g(x9); t2 = wt[i10]*k10**3*g(x10)
                print("   (R9) c_9 = %s, c_10 = %s : terms %s, %s, sum %s" % (mp.nstr(x9, 8),
                      mp.nstr(x10, 8), mp.nstr(t1, 6), mp.nstr(t2, 6), mp.nstr(t1 + t2, 6)), flush=True)
                minR = abs(t1 + t2) if minR is None else min(minR, abs(t1 + t2))
known = all(any(abs(v - mp.mpf(k)) < mp.mpf(10)**(-10) for v in us)
            for k in ('0.232705638291241', '0.441617116131536'))
out("C1 (60 digits) both known node sets appear; each is a six-node rule exact to degree 8",
    known and exact8)
out("C2 (60 digits) T_y(n) != 0 at every other twin (expected +0.0019256, -0.0052105; "
    "-0.0025515, -0.0063191)", pts >= 2 and minT is not None and minT > mp.mpf(10)**(-6))
out("C3 (60 digits) (R9) fails in both orders at every point (expected sums about 1.47e-5, "
    "-4.92e-5, -1.16e-5, 9.61e-5)", minR is not None and minR > mp.mpf(10)**(-8))
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W1) with 12 not in T): Part A exact "
      "(identities of 128.3 and of the columns in 128B); Part B exact (ending (E) with b_1 = 0); "
      "Part C exact elimination, then 60-digit numbers (ending (E) and test (R9) with b_1 != 0). "
      "ALL PASS confirms the endings of 128A and of patterns (Pb), (Pc), (Pd) of 128B; it does "
      "not test the lemmas, and patterns (P3), (P4a), (P4e) are NOT decided by this script.",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 to A3 FAIL:** the S-run (128.3) has a wrong constant, and (E) must be restated.
- **A4 to A6 FAIL:** λ or the ratio behind (R9) is wrong, and pattern (Pd) is open again.
- **B1 FAIL:** (E) with b_1 = 0 is not excluded exactly. Every ending (E) since session 109 would be affected.
- **C1 FAIL:** the eliminant or the twin structure differs from Appendix 4, section 6.
- **C2 FAIL:** (E) is satisfiable at a real point, which would be a candidate to carry to rows.
- **C3 FAIL:** (R9) holds at a node set. Then (Pd), and 118A and 123A, are open there, and the point is a candidate.

**Expected time.** Under one minute.


---

<!-- session 129, 2026-12-17 06:00, 11 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to EB was given to me. Session 128 is refereed and stands. New: the three open patterns (P3), (P4a), (P4e) of the residual frame (M1-P) are closed, so **(M1-P) is empty**, and with 128A the sub-leaf **(W1) with 12 ∉ T** of row M = 1, m = 1, z ≥ 2 is empty. The proof needs no numbers except where it ends in (E), which is exact for b_1 = 0 and rests on the hand values of sessions 109 and 117 for b_1 ≠ 0. No candidate.

**Established this session.**
- **R [CHECKED].** 128.1, 128.2 (including N_5 = N_6 in (N2b) and its carrier count), 128.3, every column step of 128A, and 128B (chain, λ, the column ratio, patterns (Pb), (Pc), (Pd)). No error. Session 128's "square count" for (P3) was beside the point: it had used only one ρ′-test.
- **Principle (Ψ) [PROOF].** In (M1-P), ρ′ = a_11 − w·e_1 ∈ N_5. So for every V ∈ E_5 with V_1 = 0: Σ_{j=3}^{10} ψ_j V_j = 0, where ψ_j = a_{11,j} and ψ_10 ≠ 0.
- **Lemma 129.1 (four-node ψ-lemma) [PROOF].** In (M1-P) with f = 6, let c_7 = c_6 = λ, let stages 8, 9, 10 lie in S, and let λ, c_8, c_9, c_10 be pairwise distinct. Then c_10 ∈ {0, 2u}.
- **Lemma 129.2 (three-node criterion) [PROOF].**
  - (a) A nonzero vector on three distinct nodes n_i ∉ {0, 2u} that is orthogonal to Z_0, tZ_0 and Ω exists only if Π_3(2u) + 126·D(1 − 2u)·Π_3(0) = 0, where Π_3 = Π(t − n_i).
  - (b) Identity: K_3(a, a) + 126·D(1 − a)·K_3(0, a) = −15120·D(a)·C(a/2), and K_3(1, a) = 120·C(a/2). This re-proves the step cited as 104.2 since session 110.
- **Theorem 129A [PROOF down to (E)].** In (M1-P):
  - (P3) Z′ = {3, 4, 6}: empty by proof if stage 10 is alone at its node; if stage 10 is a twin, it ends in (E).
  - (P4a) Z′ = {3, 4, 5, 6}: empty by proof if 2u is not an S-node; otherwise (E).
  - (P4e) Z′ = {3, 4, 6, 7}: with a_76 = 0, empty by proof for every b_1; with a_76 ≠ 0, empty by proof unless λ = c_10, which ends in (E).
- **Consequence.** Row M = 1, m = 1, z ≥ 2, sub-leaf (W1) with 12 ∉ T: empty (128.1 to 128B, 129.1, 129.2, 129A; ending (E)).

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1; z = 2 with W_3 = 0; L-W4 | empty: proof + exact | D, 34A–63A, 105A; 12D, 13B; 43–70 |
| L-α3Z, M = 0, all sub-leaves but one | empty: proof; exact; numbers pending (DF–EA) | 71A–127A |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| **M = 1, m = 1, z ≥ 2: (W1) with 12 ∉ T** | **empty: proof; (E) exact for b_1 = 0, numbers for b_1 ≠ 0 (EB)** | **128.1–128B, 129.1–129A** |
| M = 1, m = 1: (W1) with 12 ∈ T (x = 1); (W2) dim W_4 = 2 | open: not started | 128.1 |
| L-L2; L-K; L-M1m3 | open | 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Glossary (unchanged from 127 and 128, plus).** ψ_j = a_{11,j}. ζ_7 = (Av³)_7 at a zero-weight stage 7. Π_3 = the monic cubic of the three S-nodes c_8, c_9, c_10. (E): 2u, y, n interior weighted nodes with K̃(u, y) = 0 and T_y(n) = 0.

**Resting on (not visible to me).**
- The (α3) data for m = 1 (24A, 27A): c_3 = u, c_4 = 2u, 3, 4 ∉ T, η_3η_4 ≠ 0, τ = τ_2·1_T, D_4 = span(1_T, η, cη), and c_5 = 2u when 5 ∉ T.
- 113.1, for the split into (W1) and (W2).
- 103A's kernel formula (s − t)K_3(s, t) = 79380[D(s)D(1 − t) − D(1 − s)D(t)]. Script EC checks it against the reproducing property.
- The numbers T_y(n) of sessions 109 and 117; Butcher's bound; 58.1.

**Agenda.** R: settled through 128; 129.1, 129.2, 129A unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in session 122; full reissue in the last two sessions.

**Plan** (about 4 sessions left).
- 130: (W1) with x = 1, and (W2).
- 131: counts for L-L2, L-K, L-M1m3; notes on F and H.
- 132–133: synthesis G in full.

**Where session 130 should start.**
1. Referee 129.1 (the case κ = 0) and the (P4e) case tree.
2. (W1) with 12 ∈ T, so x = c_2 = 1.
   - The independence step of 128.2 no longer kills k. So first prove the dichotomy of 126.1: either k = 0 always (dim E_5 = 10, the global form), or c·D(c) lies in span(η∘P_2(c), 1_T), and then the S-stages sit on roots of D.
   - Node 1 carries class weight Σ_{T_w} b = 0 unless an S-stage sits there. So count the node values first: at least five of them, 0 included only if b_1 ≠ 0.
   - Then try ρ = b∘1_T ∈ N_6, ρA ∈ N_5, and principle (Ψ) with ρA in the place of ρ′.
3. (W2): start from 113.1, which gives |Z′| + 2·dim W_4 ≤ 6 apart from its exception b_1 = 1/25, so |Z′| ≤ 2 off the exception.

```json
{"session": 129, "item": "R+E",
 "verdict": "Session 128 refereed, stands (128.1, 128.2 incl. N_5 = N_6 and the carrier count, 128.3, all column steps of 128A, 128B). New, row M = 1 with m = 1, z >= 2, sub-leaf (W1) with 12 not in T: the residual frame (M1-P) (T = {2,11}, b_11 = -b_2, N_5 = span(e_11 - e_2, rho'), rho' = a_11 - w e_1, 10 in S, a_{11,10} != 0) is EMPTY in all six patterns, so (W1) with 12 not in T is empty (proof down to ending (E); (E) exact for b_1 = 0, hand numbers T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 at the two node sets for b_1 != 0). Principle (Psi): for V in E_5 with V_1 = 0, sum_{j=3..10} psi_j V_j = 0, psi_j = a_{11,j}, psi_10 != 0. Lemma 129.1 (four-node psi-lemma): with f = 6, c_7 = c_6 = lam, stages 8,9,10 in S and lam, c_8, c_9, c_10 distinct, the tests q(c) v3 (q in P_2) and q_1(c) Av3 (q_1 in P_1) force c_10 in {0,2u}: weights psi_j pi(c_j) are kappa/Pi'(c_j); kappa != 0 needs the second divided difference of Z_0/pi at c_8,c_9,c_10, which is -u^2/(4 prod(c_j - u)) != 0, to vanish; kappa = 0 leaves psi only at nodes 0, 2u (Z_0 = t^2 (t-2u)^2/4). Lemma 129.2: a nonzero vector on three nodes orthogonal to Z_0, tZ_0, Omega needs Pi_3(2u) + 126 D(1-2u) Pi_3(0) = 0; identity K_3(a,a) + 126 D(1-a) K_3(0,a) = -15120 D(a) C(a/2) (from (tD)' = 5D(1-t)) and K_3(1,a) = 120 C(a/2), so for a six-node rule this forces C(u) = 0 and an S-node at 1, and for b_1 = 0 an S-node at 2u twice: impossible by proof (this re-proves the step cited as 104.2 in 110A, 112B, 123A). Theorem 129A: (P3) Z' = {3,4,6}: S-run gives c_7 = c_6 = y; stage 10 alone at its node is impossible by 129.1 (no numbers, any b_1); stage 10 a twin of 1, 5, 7, 8 or 9 leaves at most six node values and K~(u,y) = 0, T_y(c_8) = 0: ending (E). (P4a) Z' = {3,4,5,6}: c_7 = 2u is (E) (128B); c_7 = y: 129.1 forces c_10 = 2u, then T_y(c_8) = 0: (E). (P4e) Z' = {3,4,6,7}: a_76 = 0: psi on c_8,c_9,c_10 kills Z_0, tZ_0, Omega, impossible by 129.2 (no numbers); a_76 != 0: c_7 = lam, T_lam(c_8) = 0; lam off the S-nodes impossible by 129.1; lam an S-node forces lam = c_10, psi_8 = psi_9 = 0, Omega(lam) = 0: (E). Open in M = 1, m = 1: (W1) with 12 in T (x = 1), (W2) dim W_4 = 2. Open elsewhere: L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script EC: Z_0, the divided difference, the closed form of the 5x5 determinant of 129.1, the kernel identities of 129.2, the 3x3 determinant and the pattern list, all exact. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 128; 129.1, 129.2, 129A unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: L-alpha3Z with M = 0 empty up to pending numbers/gcds (DF-EB) and (Z12-R2) main kappa = 0 (DE A4 / DU A2); M = 1, m = 1, z >= 2: (W1) with 12 not in T empty (128A, 129A); (W1) with x = 1 and (W2) not started; L-L2, L-K, L-M1m3 open", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in sessions 132-133", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: row M = 1, m = 1, z >= 2: (W1) with 12 in T (x = 1) via the dichotomy of 126.1, then (W2) via 113.1",
 "all_settled": false}
```

## 2. Check of the previous session

**128.1 [CHECKED].** τ∘V is a defect of degree ≤ 8 for V ∈ E_6, so ρ = b∘1_T ∈ N_6. Av³ ∈ E_4 has interpretation Z_0, and rows 3, 4 fix α_1 = u³/(4η_3) and g_0 = −2uα_1. The node count in (c) is right.

**128.2 [CHECKED].**
- Independence. Pairing with b∘q(c), q ∈ P_3, keeps every term at degree ≤ 8 (1_T has degree 2, η degree 3), so p ⊥ P_3. With p(0) = 0 this gives p = k·tD. Stage 12 ∈ S gives k = 0, and stages 3, 4, f give g = 0. ✓
- 1_T∘η ∈ E_5 and the global form give η constant on T. It is in fact 0, since η_2 = 0. ✓
- In (N2b), both spanning rows ε_k ∝ ρ and Δ_2 lie in N_6 ⊂ N_5, so N_5 = N_6 and E_6 = E_5. ✓
- Carrier count. η² ∈ E_6 = E_5 has R = 0, because R vanishes at the six distinct nodes of S ∪ {1}. So off T, η ∈ {0, g(c)}. With no twins, Δ′ has at most two carriers, and Δ′·1 = Δ′·η = 0 kill it. ✓

**128A, column steps [CHECKED].**
- (N1): ρA = 0; column 10 gives b_10h_10² = 0; column 9 gives b_9h_9² = 0, so f = 9, against four S-stages below it. ✓
- (N2a), |T| = 3: for x = 1, Δ_2(10) = b_10(1 − c_10) by D(1), hence 0. For x ≠ 1, Δ_2A ∈ Z_T gives a_{11,10} = 0. ✓
- (M1-P): b_11(1 − w)a_{11,10} = b_10h_10²/2. Off-T twins are multiples of ρ′, so they have top 10. ✓

**128B [CHECKED].**
- a = b_11(1 − w)²(2 + w)/3 and λ = b_11(1 − w)(1 + 2c_10 − 3w)/3.
- Column 9: eliminating b_10a_{10,9} leaves x_11(1 − w)h_10/3 = b_9h_9²(3h_10 − 2h_9)/6 with x_11 = b_11a_{11,9}. That is the stated ratio. ✓
- Chain: a stage below f at node 0 or u has η = 0 or η = η_3, so it is a twin of stage 1 or 3 with top ≠ 10. ✓
- Patterns (Pb), (Pc), (Pd). ✓

No error found.

## 3. Work

### 3.0 Setting and principle (Ψ)

Frame (M1-P) of 128A: T = {2, 11}, b_11 = −b_2, ε = e_11 − e_2 ∈ N_6, ρ′ = εA = a_11 − w·e_1 ∈ N_5, 10 ∈ S, ψ_10 = a_{11,10} ≠ 0, and η = 0 on S ∪ T ∪ {1}. Off-T twins occur only as a pair {i, 10}.

**(Ψ) [PROOF].** ρ′ kills E_5. So Σ_{j=3}^{10} ψ_jV_j = 0 for V ∈ E_5 with V_1 = V_2 = 0.

Test vectors (degrees: c^k has degree k, v³ has 3, A adds 1):
- q(c)∘v³ with q ∈ P_2. Its value is π(c_j)q(c_j) off T, and 0 on stages ≤ 5.
- q_1(c)∘Av³ with q_1 ∈ P_1. Here Av³ = Z_0(c) on S, by 128.1(b) and η = 0, and Z_0 = t²(t − 2u)²/4.
- A²v³ and Av⁴, with v⁴ = (c − λ)v³. With a pin these are Ω(c) and c(c − 2u)T_λ(c)/(60D(2u)) on S (128.3).

### 3.1 Lemma 129.1 (four-node ψ-lemma) [PROOF]

**Statement.** In (M1-P) with f = 6, let c_7 = c_6 = λ (stage 7 in S or in Z′), let stages 8, 9, 10 lie in S, and let λ, c_8, c_9, c_10 be pairwise distinct. Then c_10 ∈ {0, 2u}.

**Proof.** Put β_λ = (ψ_6 + ψ_7)π(λ) and β_j = ψ_jπ(c_j) for j = 8, 9, 10.
- The tests q(c)∘v³ say that β kills P_2 on four distinct nodes. So β_n = κ/Π′(n), with Π the node polynomial of the four.
- The tests q_1(c)∘Av³ with q_1 = t − λ remove stage 7, whatever (Av³)_7 is. They give (★): Σ_{j=8}^{10} ψ_jZ_0(c_j)(c_j − λ) = 0.
- *κ ≠ 0.* Then every π(c_j) ≠ 0, ψ_j = κ/(π(c_j)Π′(c_j)), and (★) is κ·F[c_8, c_9, c_10] = 0 with F = Z_0/π = (t − u − u²/(t − u))/4. The second divided difference is F[n_1, n_2, n_3] = −u²/(4Π(n_i − u)) ≠ 0. ✗
- *κ = 0.* Then ψ_j ≠ 0 only if c_j ∈ {0, u, 2u}, and Z_0(c_j) ≠ 0 only if c_j ∉ {0, 2u}. So (★) has at most one term, the stage at node u: ψ_jZ_0(u)(u − λ) = 0, hence ψ_j = 0. So ψ_j = 0 whenever c_j ∉ {0, 2u}. Since ψ_10 ≠ 0, c_10 ∈ {0, 2u}. ∎

No pin, no weight and no quadrature condition is used. In closed form, the 5 × 5 determinant of the system has absolute value (u²/4)·π(λ)·Z_0(λ)·Π_j c_j(c_j − 2u)(c_j − λ)·V(c_8, c_9, c_10), with V the Vandermonde product (Script EC, A3).

### 3.2 Lemma 129.2 (three-node criterion) [PROOF]

**(a)** Let ψ ≠ 0 on distinct nodes n_1, n_2, n_3 ∉ {0, 2u} be orthogonal to Z_0, tZ_0, Ω. Then the second divided difference of Ω/Z_0 at the nodes vanishes.
- Ω/Z_0 = −K̃(u, t)/(15D(2u)·t(t − 2u)).
- By partial fractions the condition is K̃(u, 0)·Π(n_i − 2u) = K̃(u, 2u)·Πn_i.
- K̃(u, 0) = −10u³/63 and K̃(u, 2u) = 4u³·(tD)′(2u) = 20u³D(1 − 2u), by (tD)′ = 5D(1 − t).
- So the condition is Π_3(2u) + 126·D(1 − 2u)·Π_3(0) = 0. (C3)

**(b)** Put E = 126D and N(t) = E(t)E(1 − a) − E(1 − t)E(a). Then K_3(t, a) = 5N(t)/(t − a).
- K_3(a, a) = 5[E′(a)E(1 − a) + E′(1 − a)E(a)], with E′(1 − a) the derivative of E at 1 − a.
- K_3(0, a) = −5(5E(1 − a) − E(a))/a.
- The identity (tD)′ = 5D(1 − t) reads aE′(a) = 5E(1 − a) − E(a). I checked it coefficient by coefficient.
- So K_3(a, a) + E(1 − a)K_3(0, a) = 5E(a)E′(1 − a).
- E(1 − a) = 126a⁴ − 224a³ + 126a² − 24a + 1, so E′(1 − a) = −12(42a³ − 56a² + 21a − 2) = −24·C(a/2).
- Hence **K_3(a, a) + 126·D(1 − a)·K_3(0, a) = −15120·D(a)·C(a/2)**.
- Also (1 − a)K_3(1, a) = 5[E(1 − a) − 5E(a)] = 60(1 − a)(42a³ − 56a² + 21a − 2), so K_3(1, a) = 120·C(a/2).

**(c) Consequence.** Let the weighted node values be 0 (only if b_1 ≠ 0), 2u, n_1, n_2, n_3, 1, all distinct, with D(2u) ≠ 0. Then (C3) is impossible.
- b_1 ≠ 0: the cofactor Π_3 is orthogonal to (t − 2u)P_2 for the weight t(1 − t), so Π_3 ∝ K_3(·, 2u). By (b), (C3) gives C(u) = 0, hence Π_3(1) = 0: an interior node equal to 1. ✗
- b_1 = 0: the five nodes are the right-Radau nodes, so D(1 − t) = (t − 2u)Π_3(t). Then D(1 − 2u) = 0 and (C3) reads Π_3(2u) = 0. ✗ ∎

### 3.3 Theorem 129A: the three open patterns of (M1-P)

**(P3): Z′ = {3, 4, 6}, S = {5, 7, 8, 9, 10, 12}, f = 6 [PROOF down to (E)].**
- Stage 5 pins. The S-run 128.3 on stages 7, 8 gives c_7 = c_6 = y, K̃(u, y) = 0 and T_y(c_8) = 0.
- The S-stages 5, 7, 8, 9 are pairwise non-twin, so 2u, y, c_8, c_9 are distinct and nonzero.
- *Stage 10 not a twin.* Then c_10 ∉ {0, 2u, y, c_8, c_9}. Lemma 129.1 gives c_10 ∈ {0, 2u}. ✗ This uses no numbers and holds for any b_1, so the seven-node case is gone.
- *Stage 10 a twin of i ∈ {1, 5, 7, 8, 9}.* The weighted node values are then 0, 2u, y, c_8, c_9, 1 at most.
  - If the class weight at 0 vanishes, they are right-Radau nodes with K̃(u, y) = 0. ✗ (exact, Appendix 4, section 6)
  - Otherwise it is a six-node rule, so y, c_8, c_9 are the three roots of G(u, ·). A vanishing interior class weight would leave five nodes containing 0 and 1. ✗
  - So this is ending (E) with n = c_8. ✗ (numbers)

**(P4a): Z′ = {3, 4, 5, 6}, S = {7, 8, 9, 10, 12} on five distinct nonzero nodes [PROOF down to (E)].**
- The pin is the class rule at stages 4, 5 (η_4 ≠ η_5).
- c_7 = 2u is (E) by 128B.
- Otherwise c_7 = y and K̃(u, y) = 0. Lemma 129.1 gives c_10 ∈ {0, 2u}, so c_10 = 2u.
- v⁴ vanishes on stages ≤ 7, so (Av⁴)_8 = 0 and T_y(c_8) = 0. This is (E) with interior nodes 2u = c_10, y = c_7, n = c_8. ✗

**(P4e): Z′ = {3, 4, 6, 7}, S = {5, 8, 9, 10, 12} on five distinct nonzero nodes [PROOF down to (E)].** Stage 5 pins, so X(v³) = 0 and a_76·π(λ)·(λ − c_7) = 0.
- *(e2) a_76 = 0.*
  - Av³ vanishes on stages ≤ 7, so A²v³ vanishes on stages ≤ 8 and Ω(c_8) = 0.
  - (Ψ) with Av³, c∘Av³, A²v³: the vector (ψ_8, ψ_9, ψ_10) ≠ 0 is orthogonal on c_8, c_9, c_10 to Z_0, tZ_0, Ω.
  - Lemma 129.2(a), (c): impossible. ✗ No numbers, any b_1, any c_7.
- *(e1) a_76 ≠ 0.* Then c_7 = λ. v⁴ vanishes on stages ≤ 7, so T_λ(c_8) = 0.
  - *λ ∉ {c_8, c_9, c_10}.* Lemma 129.1 gives c_10 ∈ {0, 2u}. But c_10 ≠ 0, and c_10 ≠ 2u = c_5. ✗
  - *λ = c_s with s ∈ {8, 9, 10}.* The tests q(c)∘v³ on the three distinct nodes give ψ_jπ(c_j) = 0 for j ≠ s. Then (★) has at most one term, at node u, so ψ_j = 0 for both j ≠ s. Hence s = 10 and ψ_8 = ψ_9 = 0. (Ψ) with A²v³ gives ψ_10·Ω(λ) = 0, so K̃(u, λ) = 0. This is (E) with interior nodes 2u = c_5, y = c_10, n = c_8. ✗ ∎

### 3.4 Result

With 128A and the patterns (Pb), (Pc), (Pd) of 128B, every pattern of (M1-P) is excluded. So **(W1) with 12 ∉ T is empty**, with these grades of evidence:
- by proof: (N1), (N2b), (P3) with stage 10 alone, (P4a) without an S-node 2u, (P4e) with a_76 = 0;
- by ending (E), exact for b_1 = 0 and on numbers for b_1 ≠ 0 (Script EB, C2): the rest;
- by (R9) on numbers: (Pd) (Script EB, C3).

**Remark 129.3 [PROOF].** The tests ρ′·(c^kη) = 0 for k ≤ 2 give Σ_{j∈Z′} ψ_jη_jq(c_j) = 0 for q ∈ P_2. In (P3) this forces ψ_3 = ψ_4 = ψ_6 = 0. It was not needed here, but it is free in any frame with a row of N_5 of this kind.

## 4. Computations to run

### Script EC (session 129)

**Purpose.** Exact checks of the algebra of 129.1 and 129.2: Z_0, the divided difference, the closed form of the 5 × 5 determinant, the kernel identities, the 3 × 3 determinant, and the list of patterns of (M1-P). It does not test the lemmas' hypotheses or ending (E), which is Script EB.

```python
import sympy as sp, random, itertools
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, a, s, x = sp.symbols('t u y a s x')
n8, n9, n10 = sp.symbols('n8 n9 n10')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
C = lambda z: 168*z**3 - 112*z**2 + 21*z - 1
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = lambda z: z**2*(z - 2*u)**2/4
nodes = [n8, n9, n10]
V3 = (n9 - n8)*(n10 - n8)*(n10 - n9)
# ---- Part A: Lemma 129.1
out("A1 Z_0 = int_0^t pi = t^2 (t-2u)^2/4",
    sp.expand(sp.integrate(pi(s), (s, 0, t)) - Z0(t)) == 0)
dd2 = lambda f: (f(n8)/((n8 - n9)*(n8 - n10)) + f(n9)/((n9 - n8)*(n9 - n10))
                 + f(n10)/((n10 - n8)*(n10 - n9)))
out("A2 second divided difference of Z_0/pi at n8,n9,n10 = -u^2/(4 prod(n-u))",
    sp.cancel(sp.together(dd2(lambda z: Z0(z)/pi(z))
                          + u**2/(4*(n8 - u)*(n9 - u)*(n10 - u)))) == 0)
M = sp.Matrix([[pi(y)*y**k, pi(y)*y**k] + [pi(n)*n**k for n in nodes] for k in range(3)]
              + [[0, Z0(y)*y**k] + [Z0(n)*n**k for n in nodes] for k in range(2)])
pred = u**2/4*pi(y)*Z0(y)*sp.Mul(*[n*(n - 2*u)*(n - y) for n in nodes])*V3
d1 = sp.expand(M.subs(u, 1).det(method='berkowitz'))
p1 = sp.expand(pred.subs(u, 1))
okA3 = sp.expand(d1 - p1) == 0 or sp.expand(d1 + p1) == 0
random.seed(129)
for trial in range(3):
    v = random.sample(range(2, 60), 5)
    sub = {u: R(v[0], 7), y: R(v[1], 11), n8: R(v[2], 13), n9: R(v[3], 17), n10: R(v[4], 19)}
    dv, pv = M.subs(sub).det(), pred.subs(sub)
    okA3 = okA3 and pv != 0 and abs(dv) == abs(pv)
out("A3 5x5 determinant of 129.1 = +-(u^2/4) pi(y) Z_0(y) prod n(n-2u)(n-y) * Vandermonde "
    "(exact at u = 1, both sides homogeneous of degree 21; three exact points with u != 1)", okA3)
okA4 = True
for trial in range(3):
    v = random.sample(range(2, 60), 4)
    base = {u: R(v[0], 7), y: R(v[1], 11), n9: R(v[2], 13), n10: R(v[3], 17)}
    for n8v in (sp.Integer(0), 2*base[u]):
        sub = dict(base); sub[n8] = n8v
        Ms = M.subs(sub)
        ns = Ms.nullspace()
        okA4 = okA4 and Ms.rank() == 4 and len(ns) == 1 and ns[0][4] == 0 and ns[0][2] != 0
out("A4 with c_8 in {0, 2u} and c_10 not: rank 4, the kernel sits at stage 8, psi_10 = 0", okA4)
# ---- Part B: Lemma 129.2
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
out("B1 (tD)' = 5 D(1-t); K~(u,0) = -10u^3/63; K~(u,2u) = 20u^3 D(1-2u)",
    Kr.is_zero and sp.expand(sp.diff(t*D(t), t) - 5*D(1 - t)) == 0
    and sp.expand(Kt.subs(t, 0) + 10*u**3/63) == 0
    and sp.expand(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)) == 0)
K3 = sp.cancel(79380*(D(x)*D(1 - a) - D(1 - x)*D(a))/(x - a))
out("B2 K_3(x,a) is the reproducing kernel of P_3 for the weight x(1-x)",
    sp.Poly(K3, x).degree() == 3
    and all(sp.expand(sp.integrate(sp.expand(x*(1 - x)*K3*x**k), (x, 0, 1)) - a**k) == 0
            for k in range(4)))
out("B3 K_3(1,a) = 120 C(a/2); K_3(a,a) + 126 D(1-a) K_3(0,a) = -15120 D(a) C(a/2)",
    sp.expand(K3.subs(x, 1) - 120*C(a/2)) == 0
    and sp.expand(K3.subs(x, a) + 126*D(1 - a)*K3.subs(x, 0) + 15120*D(a)*C(a/2)) == 0)
J3 = lambda z: z**3*(3*z**2 - 15*u*z + 20*u**2)/60
Om = lambda z: J3(z) - 2*u**4/(15*D(2*u))*z*D(z)
out("B4 J_3 = int Z_0; Omega(2u) = 0; Omega = -t(t-2u) K~/(60 D(2u))",
    sp.expand(sp.integrate(Z0(s), (s, 0, t)) - J3(t)) == 0
    and sp.cancel(sp.together(Om(2*u))) == 0
    and sp.cancel(sp.together(Om(t) + t*(t - 2*u)*Kt/(60*D(2*u)))) == 0)
P3 = lambda z: sp.Mul(*[(z - n) for n in nodes])
det3 = sp.Matrix([[Z0(n), n*Z0(n), Om(n)] for n in nodes]).det()
rhs = u**2*sp.Mul(*[n*(n - 2*u) for n in nodes])*V3*(P3(2*u) + 126*D(1 - 2*u)*P3(0))
out("B5 det[Z_0, tZ_0, Omega] on three nodes = u^2 prod n(n-2u) * Vandermonde * "
    "(Pi_3(2u) + 126 D(1-2u) Pi_3(0)) / (12096 D(2u))",
    sp.cancel(sp.together(det3*12096*D(2*u) - rhs)) == 0)
# ---- Part C: the patterns of (M1-P) (stages 5..10, stage 10 in S, f in Z', one more z at most)
pats = set()
for k in (1, 2):
    for Zs in itertools.combinations(range(5, 10), k):
        for f in Zs:
            if f < 6: continue
            low = range(5, f)
            nS = sum(1 for j in low if j not in Zs)
            nZ = sum(1 for j in low if j in Zs)
            if nS <= 1 and nZ <= 1 and all(j in low or j > f for j in Zs if j != f):
                pats.add((f, Zs))
expected = {(6, (6,)), (6, (5, 6)), (7, (5, 7)), (7, (6, 7)), (6, (6, 7)), (6, (6, 8)), (6, (6, 9))}
print("   patterns (f, zero-weight stages of 5..9):", sorted(pats), flush=True)
out("C1 exactly the patterns (P3), (P4a), (Pb) in two orders, (P4e), (Pd), (Pc)", pats == expected)
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W1) with 12 not in T, frame (M1-P)): "
      "everything here is exact. ALL PASS confirms the algebra of Lemmas 129.1 and 129.2 "
      "and the pattern list; it does not test the hypotheses of the lemmas, and the endings "
      "(E) and (R9) are decided by Script EB (C2, C3), not here.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 to A3 FAIL:** Lemma 129.1 has a wrong constant. (P3) with stage 10 alone, (P4a) and (P4e)(e1) are open again.
- **A4 FAIL:** the κ = 0 case of 129.1 is wrong, and the same three pieces are open.
- **B1 to B3 FAIL:** the identity behind 129.2(b) is wrong. Then (P4e)(e2) is open, and so are the steps that cite 104.2 in 110A, 112B and 123A.
- **B4, B5 FAIL:** the criterion (C3) has a wrong constant; (P4e)(e2) is open.
- **C1 FAIL:** a pattern of (M1-P) was missed.
- **ALL PASS,** together with EB's C2 and C3: (W1) with 12 ∉ T is empty as stated.

**Expected time.** Under two minutes. The symbolic 5 × 5 determinant at u = 1 is the only heavy step.


---

<!-- session 130, 2026-12-17 06:10, 10 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to EC was given to me. Session 129 is refereed and stands. New: in row M = 1, m = 1, z ≥ 2, the sub-leaf **(W1) with 12 ∈ T** (so x = c_2 = 1) is **empty by hand proof**, with no stage orders and no node sets. Its only numerical input is that no two right-Radau abscissae are in ratio 3:2 (root separation 0.015; exact resultant in Script ED). So (W1) is empty. (W2) (dim W_4 = 2) is framed, not closed. No candidate.

**Established this session.**
- **R [CHECKED].** 129.1 (both cases of κ), 129.2 (a) to (c) with constants, and the case tree of (P4e). No error.
- **Lemma 130.0 [CHECKED, re-proved].** |Z′| + 2·dim W_4 ≤ 6, or ≤ 7 in the exception (b_1 = 1/25 and K(c) ∈ W_4 on the weighted stages other than stage 1, K = 630D).
- **Lemma 130.1 (frame) [PROOF].** In (W1) with 12 ∈ T: ρ = b∘1_T and Δ_2 are independent rows of N_6. Exactly one of the following holds.
  - (gen): the ten vectors c^k (k ≤ 5), 1_T, η, cη, c²η are independent. Then N_5 = N_6 = span(ρ, Δ_2) and E_6 = E_5.
  - (Rad): c·D(c) = G(c)∘η + G_0·1_T on all stages. Then the off-T weighted stages S sit on 0 and the roots of D, all four roots occur, and dim E_5 ∈ {9, 10}.
- **Lemma 130.2 [PROOF].** If N_5 = span(ρ, Δ_2), then:
  - Δ_2 sits on the node y of k_1, the highest weighted stage off node 1, and Δ_2A = 0;
  - Δ_3 = (2(2 + y)/3)·Δ_2;
  - 1 + 2c_{k_2} = 3y, where k_2 is the highest weighted stage below k_1 with node outside {1, y};
  - so the weighted stages off node 1 cannot all sit on {0} ∪ roots(D).
- **Theorem 130A [PROOF]: (gen) is empty.** There are no twins on E_5 except T_w = {k, 12}. Δ_2 needs three zero-weight carriers at node y with distinct nonzero η. With 3, 4, f that gives |Z′| ≥ 5, which forces the Radau exception with S on the roots of D, against 130.2.
- **Theorem 130B [PROOF]: (Rad) is empty.**
  - dim E_5 = 10: excluded by 130.2.
  - dim E_5 = 9: E_5-vectors are exact on S, so the four Radau stages are 8 to 11. The Δ_2-moments of vectors vanishing on stages ≤ 7 make d = Δ_2(8..11) orthogonal to t²P_4, or to t(t − λ)(t − 2u)P_3 and J_3P_1. Either way d = 0, against Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0.
- **Lemma 130.3 (frame of (W2)) [PROOF].** |Z′| ≤ 2 (3 in the exception). (c − ζ)η = α′·1_T on the weighted stages. The off-T weighted stages with η ≠ 0, called H_S, sit on the node ζ. In its generic branch N_5 = span(b∘1_T, b∘η) and Δ_2 = b∘(α1_T + βη).

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1; z = 2 with W_3 = 0; L-W4 | empty: proof + exact | D, 34A–63A, 105A; 12D, 13B; 43–70 |
| L-α3Z, M = 0, all sub-leaves but one | empty: proof; exact; numbers pending (DF–EA) | 71A–127A |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1, m = 1, z ≥ 2: (W1), 12 ∉ T | empty: proof; (E) on numbers for b_1 ≠ 0 (EB) | 128.1–129A |
| **same: (W1), 12 ∈ T** | **empty: proof; one exact resultant (ED A2)** | **130.0–130B** |
| same: (W2) dim W_4 = 2 | open: framed | 130.3 |
| L-L2; L-K; L-M1m3 | open | 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on (not visible to me).**
- The (α3) data for m = 1 (24A, 27A): c_3 = u, c_4 = 2u; 3, 4 ∉ T; η_3η_4 ≠ 0; τ = τ_2·1_T; D_4 = span(1_T, η, cη); c_5 = 2u when 5 ∉ T.
- 13A (dim D_4 = 3) and 58.1.
- 128.1(b): the first off-T stage f with node outside {0, u, 2u} has η_f ≠ 0. Session 129 re-checked it.
- Butcher's bound, for identical rows.

**Agenda.** R: settled through 129; 130.0 to 130.3, 130A and 130B are unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: interim in 122; due in full.

**Plan** (about 3 sessions left).
- 131: (W2), from 130.3.
- 132: synthesis G in full.
- 133: corrections to G; counts for L-L2, L-K, L-M1m3; notes on F and H.

The change from session 129's plan: (W2) takes session 131, and the counts move behind G, so that G is written even if the run stops early.

**Where session 131 should start.**
1. Referee 130.2 (the top formula, the 3:2 step) and 130A's carrier count.
2. (W2), generic branch: Δ_2 = b∘(α1_T + βη) vanishes on Z′, on stage 1 and on every weighted stage with η = 0 off T.
   - If β ≠ 0, then b∘η ∈ N_6, E_6 = E_5 and N_5 is A- and C-invariant. Use the argument of 130.2 on the rows b∘1_T and b∘η.
   - k_1 lies in T_w ∪ H_S. The weighted stages off T with η = 0 have Δ_2 = Δ_3 = 0, which is the 3:2 link whenever only one node besides 1 lies above them.
   - Twins on E_5 exist only inside T_w ∪ H_S.
3. (W2), Radau branch: weighted stages off T with η = 0 sit on 0 and the roots of D. Follow 130B.

```json
{"session": 130, "item": "R+E",
 "verdict": "Session 129 refereed, stands (129.1 both cases of kappa, 129.2 with constants, the (P4e) tree). New, row M = 1 with m = 1, z >= 2, sub-leaf (W1) with 12 in T (x = c_2 = 1; T = supp tau at node 1, T_w = weighted T-stages, S = weighted off-T stages, eta = A 1_T = kappa on T_w and 0 on S): EMPTY BY HAND PROOF, no stage orders, no node sets; one exact resultant pending (Script ED A2). So (W1) is empty (with 128A, 129A). Lemma 130.0 re-proves the count |Z'| + 2 dim W_4 <= 6, or <= 7 in the exception b_1 = 1/25 with K(c) in W_4. Lemma 130.1: rho = b*1_T and Delta_2 are independent rows of N_6 (rho(12) = b_12 != 0, Delta_2(12) = 0); a relation p(c) + g(c) eta + g_0 1_T = 0 has p = k tD; (gen) k = 0 always: dim E_5 = 10, N_5 = N_6 = span(rho, Delta_2), E_6 = E_5; (Rad) cD(c) = G(c) eta + G_0 1_T: S on 0 and the roots of D, all four roots occur, dim E_5 in {9,10}. Lemma 130.2: if N_5 = span(rho, Delta_2) then c*Delta_2 and Delta_2 A vanish at stage 12, so Delta_2 is a dead row on the node y of k_1 (highest weighted stage off node 1, Delta_2(k_1) = b (1-y)^2/2), Delta_3 = (2(2+y)/3) Delta_2, and the highest weighted stage k_2 below k_1 with node outside {1,y} has 1 + 2c_{k_2} = 3y; weighted stages off node 1 all on {0} + roots(D) is then impossible (D(1/3) = -13/3402, node -1/2, or two roots of q(t) = D(1-t) in ratio 3:2: none, root separation 0.015, Res(q(t), q(3t/2)) != 0). Theorem 130A, (gen) empty: twins on E_5 give e_i - e_j in span(rho, Delta_2), so T_w = {k,12} and no other twins (identical rows, Butcher); carriers of Delta_2 are k_1 and zero-weight stages O at node y with distinct nonzero eta; Delta_2.1 = Delta_2.eta = Delta_2.eta^2 = 0 need |O| >= 3; with 3, 4, f on three distinct nodes |Z'| >= 5, so the Radau exception holds (b_1 = 1/25, S on the roots of D), against 130.2. Theorem 130B, (Rad) empty: dim E_5 = 10 by 130.2; dim E_5 = 9: every E_5-vector is exact on S, A^2 v3 vanishes on stages <= 7 and J_3 has no nonzero real root, so the Radau stages are 8..11; Delta_2-moments of A^2 v3, (c-c_7)Av3, A((c-c_6)v3) and their c-multiples make d = Delta_2(8..11) orthogonal to span(J_3, tJ_3, Z_0, tZ_0, t^2 Z_0) = t^2 P_4 (c_6 != c_7 or v3_6 = 0) or to t(t-lam)(t-2u)P_3 and J_3 P_1 (c_6 = c_7 = lam), so d = 0 against Delta_2(11) = b_11 (1-c_11)^2/2 != 0. Lemma 130.3 frames (W2) (dim W_4 = 2): |Z'| <= 2 (3 in the exception), (c - zeta) eta = alpha' 1_T on weighted stages, off-T weighted stages with eta != 0 on one node zeta with sum b eta = 0, and in the generic branch N_5 = span(b*1_T, b*eta), Delta_2 = b*(alpha 1_T + beta eta). Open in M = 1, m = 1: (W2). Open elsewhere: L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). Script ED: resultant, D(1/3), the 3:2 algebra, the span claims and the D(1) column formulas on exact random tableaux. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 129; 130.0-130.3, 130A, 130B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: L-alpha3Z with M = 0 empty up to pending numbers/gcds (DF-EB) and (Z12-R2) main kappa = 0 (DE A4 / DU A2); M = 1, m = 1, z >= 2: (W1) empty (128A, 129A, 130A, 130B; ED A2 pending); (W2) framed (130.3); L-L2, L-K, L-M1m3 open", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in session 132", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "E: row M = 1, m = 1, z >= 2, sub-leaf (W2), from Lemma 130.3; then G in full in session 132",
 "all_settled": false}
```

## 2. Check of the previous session

**129.1 [CHECKED].**
- The tests q(c)∘v³ (q ∈ P_2) put β on four distinct nodes and make it kill P_2, so β_n = κ/Π′(n).
- The test (c − λ)∘Av³ removes stage 7 and gives (★): Σ_{j=8}^{10} ψ_jZ_0(c_j)(c_j − λ) = 0.
- κ ≠ 0: (★) is κ·F[c_8, c_9, c_10] with F = Z_0/π = (t − u − u²/(t − u))/4. The second divided difference is −u²/(4Π(c_j − u)) ≠ 0. ✓
- κ = 0: ψ_j ≠ 0 needs c_j ∈ {0, u, 2u}, and a nonzero term of (★) needs c_j ∉ {0, 2u}. So at most the stage at node u contributes, and Z_0(u)(u − λ) = u⁴(u − λ)/4 ≠ 0 forces its ψ to vanish. So ψ lives on nodes 0, 2u, and ψ_10 ≠ 0 gives c_10 ∈ {0, 2u}. ✓

**129.2 [CHECKED].**
- Ω/Z_0 = −K̃/(15D(2u)·t(t − 2u)), and the partial fractions give K̃(u, 2u)·Π_3(0) = K̃(u, 0)·Π_3(2u).
- K̃(u, 0) = −10u³/63.
- K̃(u, 2u) = 8u⁴D′(2u) + 4u³D(2u) = 4u³(tD)′(2u) = 20u³D(1 − 2u). I recomputed the derivative 12t³ − 45ut² + 40u²t at 2u; it is −4u³.
- So (C3) is as stated, and (c) follows in both weight cases.

**(P4e) tree [CHECKED].**
- X(v³)_7 = a_76·π(λ)·(λ − c_7).
- (e2): Av³ vanishes on stages ≤ 7, so the three tests are legitimate and 129.2 applies with nodes c_8, c_9, c_10 ∉ {0, 2u}.
- (e1), λ = c_s: β = 0 on three nodes, then (★) gives ψ_j = 0 for j ≠ s. So s = 10, Ω(λ) = 0 and T_λ(c_8) = 0, which is ending (E).

No error found.

## 3. Work

### 3.0 Setting and the count

Row M = 1, m = 1, z ≥ 2, sub-leaf (W1): dim W_4 = 1, so η = κ on T_w and η = 0 on S. Here 12 ∈ T, so x = c_2 = 1 and every T-stage sits at node 1. Stages 3, 4, f are off T with η ≠ 0, on the distinct nodes u, 2u, c_f; hence all three lie in Z′.

**Lemma 130.0 [PROOF].** Let J′ be the weighted stages other than stage 1.
- The annihilator of N_4|_{Z′} is the set of E_4-vectors supported on Z′. Such a vector has interpretation 0, because it pairs to zero with b∘q(c) for q ∈ P_4. So it is a defect vanishing on J′, and rank(N_4|_{Z′}) = |Z′| − dim D_4 + dim W_4.
- dim N_4 = 12 − (5 + dim D_4) = 4. So the rows of N_4 vanishing on Z′ form a space of dimension 7 − |Z′| − dim W_4.
- That space contains b∘D_4, of dimension dim W_4, and κ_4 = b∘K(c) − e_1.
- κ_4 ∈ b∘D_4 exactly when b_1 = 1/25 and K(c)|_{J′} ∈ W_4|_{J′}.
- Hence |Z′| + 2·dim W_4 ≤ 6, or ≤ 7 in that exception. ∎

In (W1) the exception means b_1 = 1/25 and K(c_i) = 0 on S: the S-stages sit on roots of D.

### 3.1 Lemma 130.1 (frame) [PROOF]

**(a) Rows.** ρ = b∘1_T ∈ N_6, since τ∘V is a defect of degree ≤ 8 for V ∈ E_6. Δ_2 ∈ N_6 and Δ_2 ≠ 0 (58.1). ρ(12) = b_12 ≠ 0 and Δ_2(12) = 0, so they are independent and dim E_5 ≤ 10.

**(b) Relations.** Let p(c) + g(c)∘η + g_0·1_T = 0 with p ∈ P_5 and g ∈ P_2.
- Pairing with b∘q(c), q ∈ P_3, keeps every term at degree ≤ 8, so p ⊥ P_3.
- Stage 1 gives p(0) = 0. So p = k·tD.
- If k = 0, stages 3, 4, f give g = 0, and then g_0 = 0.
- So the relations form a space of dimension at most 1.

**(c) Dichotomy.**
- (gen), no relation: dim E_5 = 10, N_5 = N_6 = span(ρ, Δ_2), E_6 = E_5. Every V ∈ E_5 is uniquely R(c) + g(c)∘η + g_0·1_T.
- (Rad), c·D(c) = G(c)∘η + G_0·1_T:
  - On S: c_iD(c_i) = 0.
  - D(1) ≠ 0, so no S-stage sits at node 1, and node 1 has class weight Σ_{T_w} b = 0.
  - A rule of degree 8 needs five nodes. So the weighted nodes are 0 and all four roots of D.
  - dim E_5 ≥ 9, hence dim E_5 ∈ {9, 10}. ∎

### 3.2 Lemma 130.2 (two rows) [PROOF]

Assume N_5 = span(ρ, Δ_2). Then N_5 = N_6, E_6 = E_5, and N_5 is closed under r ↦ rA and r ↦ c∘r.

**(a) Δ_2 is a dead single-node row.**
- c∘Δ_2 = αρ + βΔ_2. At stage 12 this reads 0 = αb_12, so (c − β)Δ_2 = 0.
- Δ_2A = α′ρ + β′Δ_2, and (Δ_2A)_12 = 0 gives α′ = 0. A is nilpotent, so β′ = 0.

**(b) The top of Δ_2.** Let k_1 be the highest weighted stage off node 1.
- For i ≥ k_1, every weighted j > i has c_j = 1. So D(1) gives Σ_{j>i} b_jc_ja_{ji} = b_i(1 − c_i), and Δ_2(i) = b_i(1 − c_i)²/2.
- This is 0 above k_1 and nonzero at k_1. So the node of Δ_2 is y = c_{k_1} ≠ 1.
- Δ_3 ∈ N_5 with Δ_3(12) = 0, so Δ_3 = aΔ_2. Column k_1 gives a = 2(2 + y)/3.

**(c) The 3:2 link.** Let k_2 be the highest weighted stage below k_1 with node c ∉ {1, y}, and put X = Σ_{j>k_2, c_j=y} b_ja_{j,k_2} and b = b_{k_2}.
- Δ_2(k_2) = b(1 − c)²/2 − (1 − y)X.
- Δ_3(k_2) = b(1 − c)²(2 + c)/3 − (1 − y²)X.
- Both vanish, so 0 = Δ_3 − (1 + y)Δ_2 = b(1 − c)²(1 + 2c − 3y)/6. Hence **1 + 2c_{k_2} = 3y**.

**(d) Radau nodes.** Suppose all weighted stages off node 1 sit on {0} ∪ roots(D), on at least two node values. Then k_2 exists and (c) fails in every case:
- c = 0 gives y = 1/3, but D(1/3) = (42 − 280 + 630 − 540 + 135)/3402 = −13/3402.
- y = 0 gives c = −1/2, and D has no negative root.
- Otherwise 1 − c = (3/2)(1 − y) with 1 − c and 1 − y roots of q(t) = D(1 − t). The roots are 0.057104, 0.276843, 0.583590, 0.860240 (from BL's roots of D). Their multiples by 3/2 are 0.085656, 0.415265, 0.875386, 1.29, and none is a root. The nearest miss is 0.0151. Exact form: Res(q(t), q(3t/2)) ≠ 0 (Script ED, A2). ∎

### 3.3 Theorem 130A: (gen) is empty [PROOF]

**Step 1, twins.** By the global form, e_i − e_j ∈ N_5 exactly when stages i, j share node, η and 1_T.
- N_5 = span(ρ, Δ_2), with ρ on T_w at node 1 and Δ_2 on node y ≠ 1.
- Twins at node 1 are a multiple of ρ. The stages of T_w are twins of one another, so T_w = {k, 12} and b_k = −b_12.
- Twins at node y would give Δ_2 ∝ e_i − e_j. Then Δ_2A = 0 says rows i and j are identical; merging them gives an 11-stage method of order 9. ✗
- Twins at any other node are impossible.
- In particular k_1 ∈ S, y ≠ 0 (else k_1 is a twin of stage 1), and k_1 is the only weighted stage at node y.

**Step 2, carriers.** Δ_2 = d_{k_1}e_{k_1} + Σ_{i∈O} d_ie_i, where O is the set of zero-weight stages at node y. They are off T, with pairwise distinct η, all nonzero (η = 0 would be a twin of k_1).
- 1, η and η∘η lie in E_6, and η_{k_1} = 0. So Σ_O d_i = −d_{k_1} ≠ 0, Σ_O d_iη_i = 0, Σ_O d_iη_i² = 0.
- For |O| ≤ 2 the last two equations force d = 0, because det[[η_1, η_2], [η_1², η_2²]] = η_1η_2(η_2 − η_1) ≠ 0. So |O| ≥ 3.

**Step 3, count.** O ⊂ Z′ sits on one node, and 3, 4, f ∈ Z′ sit on three distinct nodes. So |Z′| ≥ 5.
- By 130.0, |Z′| ≤ 4 off the exception. So the exception holds: b_1 = 1/25 and S sits on roots of D.
- Then the weighted stages off node 1 are stage 1 and S, on {0} ∪ roots(D). This contradicts 130.2(d). ∎

### 3.4 Theorem 130B: (Rad) is empty [PROOF]

**Case dim E_5 = 10.** Then N_5 = span(ρ, Δ_2). By 130.1(c) the weighted stages off node 1 sit on 0 and the four roots of D. This contradicts 130.2(d). ✗

**Case dim E_5 = 9.**

*Exactness.* E_5 is the span of the ten vectors. For V = R(c) + g(c)∘η + g_0·1_T with interpretation p, the pairing of 130.1(b) gives R − p = n·tD. So V_i = p(c_i) on S ∪ {1}.

*Position.* v³ = π(c) − π(1)·1_T vanishes on stages ≤ 5.
- So A²v³ vanishes on stages ≤ 7.
- On S it equals J_3(c) = c³(3c² − 15uc + 20u²)/60, whose quadratic factor has discriminant −15u² < 0.
- So no S-stage at a nonzero node lies below stage 8. The four roots of D need four stages, so stages 8, 9, 10, 11 are S-stages on the four roots.
- Δ_2(11) = b_11(1 − c_11)²/2 ≠ 0.

*Moments.* For V ∈ E_6 vanishing on stages ≤ 7: Σ_{i=8}^{11} d_iV_i = 0 with d_i = Δ_2(i). The test vectors are E_5-vectors, or E_5-vectors times c or c², so their values on stages 8 to 11 are their interpretations.

*(i) c_6 ≠ c_7, or v³_6 = 0.* Then d is orthogonal to the span W of J_3, tJ_3, Z_0, tZ_0, t²Z_0. The vectors behind this are:
- A²v³ and c∘A²v³, with values J_3 and tJ_3;
- if v³_6 = 0: Av³ vanishes on stages ≤ 7, so P_2(c)∘Av³ gives Z_0·P_2;
- if v³_6 ≠ 0 and c_6 ≠ c_7: (c − c_7)∘Av³ and A((c − c_6)v³), with values (t − c_7)Z_0 and (t − c_6)Z_0 − J_3, and their c-multiples. The second value comes from ∫sπ = tZ_0 − J_3.

W = t²P_4:
- after division by t², Z_0·P_2 is the space of multiples of (t − 2u)² in P_4;
- (α + βt)·t·(3t² − 15ut + 20u²) is divisible by (t − 2u)² only for α = β = 0.

On the roots of D the space t²P_4 has kernel span(t²D), so it restricts onto ℝ⁴. Hence d = 0. ✗

*(ii) c_6 = c_7 = λ and v³_6 ≠ 0.* Then (c − λ)v³ ∈ E_4 vanishes on stages ≤ 7.
- P_2(c)∘(c − λ)v³ gives (t − λ)π·P_2.
- P_1(c)∘(c − λ)Av³ gives (t − λ)Z_0·P_1.
- Together they span t(t − λ)(t − 2u)·[(t − u)P_2 + t(t − 2u)P_1] = t(t − λ)(t − 2u)·P_3, because t(t − 2u) is −u² at t = u.
- So d lives on the Radau nodes in {λ, 2u}, at most two of them.
- There d ⊥ J_3 and d ⊥ tJ_3 with J_3 ≠ 0. So d = 0. ✗ ∎

**Result.** (W1) with 12 ∈ T is empty. With 128A and 129A, (W1) is empty.

### 3.5 Lemma 130.3 (frame of (W2)) [PROOF]

Let dim W_4 = 2. Let H_S be the off-T weighted stages with η ≠ 0, and S_0 those with η = 0.

- **(a)** |Z′| ≤ 2, or |Z′| = 3 in the exception (130.0).
- **(b)** The restriction D_4 → W_4 has a one-dimensional kernel α1_T + (β + γc)∘η.
  - γ ≠ 0, since otherwise dim W_4 = 1. So (c − ζ)η = α′·1_T on the weighted stages.
  - H_S sits on node ζ.
  - If ζ ≠ x: η is constant on T_w and H_S ≠ ∅.
  - If ζ = x: α′ = 0.
  - At least one of the stages 3, 4 lies in Z′.
- **(c)** Isotropy (products of degree ≤ 8): Σ_{T_w} b = Σ_{T_w} bη = 0, Σ_{H_S} bη = 0, Σ_{T_w ∪ H_S} bη² = 0. For ζ ≠ x, H_S is a cancelling pair with equal η, or has at least three stages.
- **(d)** ρ = b∘1_T ∈ N_6 and μ = b∘η ∈ N_5 are independent. The relation analysis of 130.1(b) holds verbatim. So either:
  - (gen) N_5 = span(ρ, μ) and Δ_2 = b∘(α1_T + βη), which vanishes on Z′, on S_0 and at stage 1; or
  - (Rad) c·D(c) = G(c)∘η + G_0·1_T, and S_0 sits on 0 and roots of D.
- **(e)** In (gen): k_1 ∈ T_w ∪ H_S, with (1 − c_{k_1})²/2 = α1_T(k_1) + βη_{k_1}. If β ≠ 0, then μ ∈ N_6, E_6 = E_5 and N_5 is A- and C-invariant. ∎

## 4. Computations to run

### Script ED (session 130)

**Purpose.** Exact checks of the algebra of 130.2 and 130B: the resultant behind the 3:2 step, D(1/3), the column formulas (symbolically and on random exact D(1) tableaux), and the span claims. It does not test the arguments around them.

```python
import sympy as sp, random
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, s, u, y, c, b, X, c6, e1, e2 = sp.symbols('t s u y c b X c6 e1 e2')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
# ---- Part A: Lemma 130.2
q = sp.expand(D(1 - t))
out("A1 q(t) = D(1-t) = t^4 - 16t^3/9 + t^2 - 4t/21 + 1/126; D has four roots in (0,1)",
    sp.expand(q - (t**4 - R(16, 9)*t**3 + t**2 - R(4, 21)*t + R(1, 126))) == 0
    and sp.Poly(126*D(t), t).count_roots(0, 1) == 4)
res = sp.resultant(sp.Poly(126*q, t), sp.Poly(sp.expand(126*q.subs(t, R(3, 2)*t)), t))
print("   Res(126 q(t), 126 q(3t/2)) =", res, flush=True)
out("A2 no two roots of q in ratio 3:2 (resultant != 0); D(1/3) = -13/3402; D(-1/2) != 0",
    res != 0 and D(R(1, 3)) == R(-13, 3402) and D(R(-1, 2)) != 0)
d2 = b*(1 - c)**2/2 - (1 - y)*X
d3 = b*(1 - c)**2*(2 + c)/3 - (1 - y**2)*X
out("A3 Delta_3(k2) - (1+y) Delta_2(k2) = b(1-c)^2 (1+2c-3y)/6; Delta_3(k1) = (2(2+y)/3) Delta_2(k1)",
    sp.expand(d3 - (1 + y)*d2 - b*(1 - c)**2*(1 + 2*c - 3*y)/6) == 0
    and sp.expand(b*(1 - y) - b*(1 - y**3)/3 - R(2, 3)*(2 + y)*b*(1 - y)**2/2) == 0)
out("A4 carrier determinant det[[e1,e2],[e1^2,e2^2]] = e1 e2 (e2 - e1)",
    sp.expand(sp.Matrix([[e1, e2], [e1**2, e2**2]]).det() - e1*e2*(e2 - e1)) == 0)
def tableau(seed):
    random.seed(seed)
    n = 7
    A = sp.zeros(n, n)
    for i in range(1, n):
        for j in range(i):
            A[i, j] = R(random.randint(1, 9), random.randint(2, 9))
    A[6, 5] = 0
    for i in (5, 6):
        tot = sum(A[i, j] for j in range(i))
        for j in range(i):
            A[i, j] = A[i, j]/tot
    cc = [sum(A[i, j] for j in range(n)) for i in range(n)]
    if any(cc[j] == 1 for j in range(5)):
        return None
    bb = [sp.Integer(0)]*n
    bb[6], bb[5] = R(1, 3), R(2, 7)
    for j in range(4, -1, -1):
        bb[j] = sum(bb[i]*A[i, j] for i in range(j + 1, n))/(1 - cc[j])
    return A, bb, cc
okA5, done, seed = True, 0, 130
while done < 3:
    seed += 1
    T = tableau(seed)
    if T is None:
        continue
    A, bb, cc = T
    n = 7
    Dl = lambda r, i: sum(bb[j]*cc[j]**(r - 1)*A[j, i] for j in range(n)) - bb[i]*(1 - cc[i]**r)/r
    Xv, yv = bb[4]*A[4, 3], cc[4]
    okA5 = okA5 and all(Dl(1, i) == 0 for i in range(n))
    okA5 = okA5 and Dl(2, 6) == 0 and Dl(2, 5) == 0 and Dl(3, 6) == 0
    okA5 = okA5 and Dl(2, 4) == bb[4]*(1 - cc[4])**2/2
    okA5 = okA5 and Dl(3, 4) == bb[4]*(1 - cc[4])**2*(2 + cc[4])/3
    okA5 = okA5 and Dl(2, 3) == bb[3]*(1 - cc[3])**2/2 - (1 - yv)*Xv
    okA5 = okA5 and Dl(3, 3) == bb[3]*(1 - cc[3])**2*(2 + cc[3])/3 - (1 - yv**2)*Xv
    done += 1
out("A5 column formulas of 130.2(b),(c) on three exact random 7-stage D(1) tableaux "
    "(two top stages at node 1)", okA5)
# ---- Part B: Theorem 130B
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = sp.expand(sp.integrate(pi(s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
I4 = sp.expand(sp.integrate((s - c6)*pi(s), (s, 0, t)))
out("B1 Z_0 = t^2(t-2u)^2/4; J_3 = t^3(3t^2-15ut+20u^2)/60; int (s-c6) pi = (t-c6) Z_0 - J_3",
    sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0
    and sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0
    and sp.expand(I4 - (t - c6)*Z0 + J3) == 0)
out("B2 disc(3t^2 - 15ut + 20u^2) = -15u^2 (J_3 has no nonzero real root)",
    sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) == -15*u**2)
fam = [sp.expand(sp.cancel(f/t**2)) for f in (J3, t*J3, Z0, t*Z0, t**2*Z0)]
M5 = sp.Matrix([[sp.Poly(f, t).coeff_monomial(t**k) for k in range(5)] for f in fam])
d5 = sp.factor(M5.det())
print("   det of (J_3, tJ_3, Z_0, tZ_0, t^2 Z_0)/t^2 on P_4 =", d5, flush=True)
out("B3 span(J_3, tJ_3, Z_0, tZ_0, t^2 Z_0) = t^2 P_4 for u != 0 (det = nonzero const * u^6)",
    d5 != 0 and sp.simplify(d5/u**6).is_number)
rem = [sp.Poly(sp.rem(t**(2 + k), D(t), t), t) for k in range(5)]
M4 = sp.Matrix([[r.coeff_monomial(t**j) for j in range(4)] for r in rem])
out("B4 t^2 P_4 restricted to the four roots of D has rank 4", M4.rank() == 4)
g4 = [t - u, t*(t - u), t**2*(t - u), t*(t - 2*u)]
G4 = sp.Matrix([[sp.Poly(sp.expand(f), t).coeff_monomial(t**k) for k in range(4)] for f in g4])
out("B5 (t-u)P_2 + t(t-2u)P_1 = P_3 for u != 0 (det = u^2)", sp.expand(G4.det() - u**2) == 0)
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W1) with 12 in T): everything here is exact. "
      "ALL PASS confirms the resultant and D(1/3) used in Lemma 130.2(d), the column formulas of "
      "130.2(b),(c), and the span claims of Theorem 130B. It does not test the arguments of "
      "130.1, 130A, 130B themselves (dichotomy, twins, carrier count, position of the Radau stages).",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A2 FAIL** (resultant zero): two right-Radau abscissae are in ratio 3:2. Then 130.2(d) fails, and the exception step of 130A and the case dim E_5 = 10 of 130B are open. The same fact is used in 116A and 126B.
- **A3 or A5 FAIL:** the 3:2 link has a wrong constant, with the same consequence.
- **A1 or B2 FAIL:** the position step of 130B is unsupported.
- **B1, B3 or B4 FAIL:** case (i) of 130B is open.
- **B5 FAIL:** case (ii) of 130B is open.
- **A4 FAIL:** the carrier count of 130A is wrong.
- **ALL PASS:** the algebra of 130.2, 130A and 130B is as stated. With EB's C2 and C3 for (W1) with 12 ∉ T, the sub-leaf (W1) is empty as claimed.

**Expected time.** A few seconds.


---

<!-- session 131, 2026-12-17 06:25, 15 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to ED was given to me. Session 130 is refereed and stands. New, in row M = 1, m = 1, z ≥ 2, sub-leaf **(W2)** (dim W_4 = 2): the generic branch with ζ ≠ x is empty by hand proof except one residual (r1), which Script EE decides (outcome unknown). Still open in (W2): ζ = x (framed), |Z′| = 3, and the Radau branch. No candidate.

Notation: T = supp τ at node x; η = A1_T; ρ = b∘1_T; μ = b∘η; κ = (c − ζ)η − α′1_T is the D_4-vector vanishing on all weighted stages (130.3); H = weighted stages with η ≠ 0; S_0 = weighted off-T stages with η = 0; f = first off-T stage with node outside {0, u, 2u}.

**Established this session.**
- **R [CHECKED].** 130.2 (a) to (d) and the carrier count of 130A. No error.
- **Lemma 131.1 (Z′-lemma) [PROOF].** In (W2) with (gen) (N_5 = span(ρ, μ)):
  - every vector supported on Z′ lies in E_5 and has the form k·cD(c) + g(c)∘η + g_0·1_T;
  - those with k = 0 are exactly P_1(c)∘κ;
  - so |Z′| ∈ {2, 3}. If |Z′| = 2, then Z′ = supp κ is two of {3, 4, f}, the third lies in H, ζ is its node, stage 2 is weighted, α′ = 0 and T has no zero-weight stage. |Z′| = 3 needs a vector cD(c) + g(c)η + g_0·1_T supported on Z′, so S_0 sits on roots of D.
- **Lemma 131.2 (frame, ζ ≠ x, |Z′| = 2) [PROOF].** η = 0 on T; T = {2, k} with b_k = −b_2 and k ∈ {11, 12}; row k = x·e_1 + b′μ with b′ ≠ 0; H lies below k; S_0 sits on distinct nonzero nodes.
- **Theorem 131A [PROOF].** In that frame, k = 12 is empty, k = 11 with c_11 = 1 is empty, and Δ_2 ∉ span(ρ) is empty. What remains is the frame **(W2-P)**: T = {2, 11}, w = c_11 ≠ 1, Δ_2 = δ(e_11 − e_2), 12 ∈ S_0, 10 ∈ H, ζ = c_10 ≠ 1, |H| ∈ {2, 3}. The only numerical input is that no two roots of D(1 − t) are in ratio 3:2 (ED A2).
- **Theorem 131B [PROOF down to endings].** (W2-P) has eleven stage patterns. Two are impossible outright, seven end in (E), and one, (r2), ends in G(u, u) = G(u, (3u − 1)/2) = 0. All ten are empty: exact for b_1 = 0; for b_1 ≠ 0 on the hand numbers of sessions 109, 117 and 124 (one value recomputed here, +0.2374).
- **Residual (r1) [NEEDS COMPUTATION].** Z′ = {3, 4}, H = {6, 7, 10} at ζ, S_0 = {5, 8, 9, 12}.
  - b_1 = 0: empty exactly, by 1 + 2c_9 = 3ζ on right-Radau nodes (BL's resultant).
  - b_1 ≠ 0: ζ, c_8, c_9 are the three twins of 2u, with 3ζ = 1 + 2c_9, T_ζ(c_8) = 0 and the top moment (TM1). Three equations in the one unknown u.
- **Proposition 131.3 (frame of ζ = x, |Z′| = 2) [PROOF].** 12 ∈ S_0; stage 11 lies in T ∪ H at node w = x ≠ 1; N_5 sits on node w; 1 + 2c_{k_2} = 3w for the highest weighted stage k_2 < 11 off the nodes {1, w}.

**Master table (short; 12 stages, order 9; c_12 = 1 and D(1) are one case by 59A).**

| Row / leaf | Status | Rests on |
|---|---|---|
| 58A rows | excluded: proof, any c_12 | 58A |
| M ≥ 3, or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1; z = 2 with W_3 = 0; L-W4 | empty: proof + exact | D, 34A–63A, 105A; 12D, 13B; 43–70 |
| L-α3Z, M = 0, all sub-leaves but one | empty: proof; exact; numbers pending (DF–EA) | 71A–127A |
| (Z12-R2) main, κ = 0 | open: one exact gcd (DE A4 = DU A2) | 105B |
| M = 1: z = 0, 1 | empty | 27A–40A, 53A |
| M = 1, m = 1, z ≥ 2: (W1) | empty: proof; (E) on numbers for b_1 ≠ 0 (EB, ED) | 128.1–130B |
| **same: (W2), (gen), \|Z′\| = 2, ζ ≠ x** | **empty except (r1) with b_1 ≠ 0: Script EE pending** | **131.1–131B** |
| same: (W2), ζ = x | open: framed | 131.3 |
| same: (W2), \|Z′\| = 3; (W2), Radau branch | open | 130.3, 131.1 |
| L-L2; L-K; L-M1m3 | open | 22C, 20B |
| c_12 ≠ 1 | open | 58B, 59C |

**Resting on (not visible to me).**
- The (α3) data (24A, 27A): c_3 = u, c_4 = 2u; 3, 4 ∉ T; η_3η_4 ≠ 0; τ = τ_2·1_T; D_4 = span(1_T, η, cη); c_5 = 2u when 5 ∉ T.
- 13A; 58.1; 63.1/105.1 (the commutator defect X(v)).
- Session 103: the interior nodes of a six-node degree-8 rule containing 0 and 1 are 2u and the roots of G(u, ·).
- The exclusion of ending (E): Appendix 4, section 6, for b_1 = 0; the four values T_y(n) of sessions 109 and 117 for b_1 ≠ 0.
- Butcher's bound.

**Agenda.** R: settled through 130; session 131 is unread. A, B, C, D, D2: settled. E: in progress. F, H: unchanged. G: due in full next session.

**Where session 132 should start.**
1. Write synthesis G in full: the master table, the chains, the open list above, the pending scripts DC to EE.
2. If room remains, referee 131.1 (the kernel 𝒵_0 = P_1(c)∘κ) and 131.2 (row k).
3. Session 133: corrections to G. Then (W2) with ζ = x from 131.3: Δ_2 = b∘(α1_T + βη) on node w, twins as in 3.2, the v³-chain on S_0.

```json
{"session": 131, "item": "R+E",
 "verdict": "Session 130 refereed, stands (130.2 a-d, carrier count of 130A). New, row M = 1 with m = 1, z >= 2, sub-leaf (W2) (dim W_4 = 2; kappa = (c - zeta) eta - alpha' 1_T vanishes on weighted stages; H = weighted stages with eta != 0 at node zeta; S_0 = weighted off-T stages with eta = 0). Lemma 131.1 (Z'-lemma, generic branch N_5 = span(b*1_T, b*eta)): every vector supported on Z' lies in E_5 and equals k cD(c) + g(c) eta + g_0 1_T; those with k = 0 are P_1(c)*kappa; so |Z'| = 2 with Z' = supp kappa = two of {3,4,f}, the third in H at node zeta, stage 2 weighted, alpha' = 0, or |Z'| = 3 with S_0 on roots of D. Lemma 131.2 (zeta != x, |Z'| = 2): eta = 0 on T, T = {2,k}, b_k = -b_2, row k = x e_1 + b' mu (b' != 0, else identical rows), H below k, k in {11,12}, S_0 on distinct nonzero nodes. Theorem 131A (proof): k = 12 empty (Delta_2 = beta mu dead, |H| >= 4, five-node left Radau rule, 3:2 link against Res(q(t), q(3t/2)) != 0); k = 11 with w = 1 empty; beta != 0 empty; remaining frame (W2-P): T = {2,11}, w != 1, Delta_2 = delta(e_11 - e_2), 12 in S_0, 10 in H, zeta != 1, |H| in {2,3}. Theorem 131B: of the eleven stage patterns of (W2-P) two are impossible by proof, seven end in ending (E) (S-run with a pin at 2u or the virtual pin H = {4,5,10}; exact for b_1 = 0, hand values T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 for b_1 != 0), and (r2) (Z' = {4,6}, H = {3,7,10}) is empty by the column-9 link 1 + 2c_9 = 3u: b_1 = 0 by Res(D(t), D(3t/2)) != 0, b_1 != 0 by G(u,u) = 0 and G(u,(3u-1)/2) = +0.2374, -9.49. Residual (r1): Z' = {3,4}, H = {6,7,10}, S_0 = {5,8,9,12}; b_1 = 0 empty exactly; b_1 != 0: zeta, c_8, c_9 the three twins of 2u, 3 zeta = 1 + 2c_9, T_zeta(c_8) = 0 and the top moment (TM1): three equations in u, Script EE decides (exact resultants and gcd, 60-digit test; outcome unknown). Proposition 131.3 frames zeta = x: 12 in S_0, stage 11 in T or H at node w = x != 1, N_5 on node w, 1 + 2c_{k_2} = 3w. Open in (W2): (r1) pending EE, zeta = x, |Z'| = 3, Radau branch. Open elsewhere: L-L2, L-K, L-M1m3, c_12 != 1; (Z12-R2) main kappa = 0 awaits DE A4 (= DU A2). No candidate. Nothing run by me.",
 "status": {"R": "settled through session 130; 131.1-131.3, 131A, 131B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: L-alpha3Z with M = 0 empty up to pending numbers/gcds (DF-EB) and (Z12-R2) main kappa = 0; M = 1, m = 1, z >= 2: (W1) empty; (W2) generic with zeta != x empty except (r1) (Script EE); (W2) with zeta = x framed (131.3); (W2) with |Z'| = 3 and Radau branch open; L-L2, L-K, L-M1m3 open", "F": "open: c_12 != 1 framed only (58B, 59C)", "G": "interim short form in session 122; full reissue due in session 132", "H": "in progress: Fang's Theorem 2 and strict growth still external"},
 "next": "G: synthesis in full in session 132; then corrections and (W2) with zeta = x from 131.3",
 "all_settled": false}
```

## 2. Check of the previous session

**130.2 [CHECKED].**
- (a) N_5 = N_6 gives closure under r ↦ c∘r and r ↦ rA. Stage 12 kills the ρ-component each time, since ρ(12) = b_12 ≠ 0 and both rows vanish there. Nilpotency gives Δ_2A = 0.
- (b) Δ_3(k_1)/Δ_2(k_1) = [(1 − y) − (1 − y³)/3]/[(1 − y)²/2] = 2(2 + y)/3. ✓
- (c) Equivalent form: with Δ_1 = Δ_2 = Δ_3 = 0 at column k_2 and the weighted stages above on nodes {1, y}, ∫_c^1 (t − y)(t − 1)dt = −(1 − c)²(1 + 2c − 3y)/6 = 0. ✓
- (d) D(1/3) = (42 − 280 + 630 − 540 + 135)/3402 = −13/3402. ✓ The four values 3/2·(1 − ξ) miss the roots of D(1 − t) by at least 0.0151. ✓

**130A, carrier count [CHECKED].**
- Two zero-weight stages at node y with equal η would be twins. Then e_i − e_j ∝ Δ_2, against Δ_2(k_1) ≠ 0.
- A zero-weight stage at y with η = 0 is a twin of k_1, which gives identical rows.
- So the carriers have distinct nonzero η, and Σd = −d_{k_1} ≠ 0, Σdη = Σdη² = 0 need three of them.
- With 3, 4, f on three nodes, |Z′| ≥ 5 > 4, which forces the exception, and 130.2(d) applies. ✓

No error found.

## 3. Work

### 3.0 Setting

(W2): row M = 1, m = 1, z ≥ 2, D(1), c_12 = 1, dim W_4 = 2. From 130.3, re-derived:
- κ = (c − ζ)η − α′1_T vanishes on every weighted stage, and 1_T, η are independent there.
- Isotropy: Σ_T b = Σ_T bη = Σ_T bη² = 0 over weighted T-stages, and Σ bη = Σ bη² = 0 over H ∖ T.
- ρ ∈ N_6 and μ ∈ N_5.

**(gen)** means N_5 = span(ρ, μ). Then E_5 has the basis c^k (k ≤ 5), 1_T, η, cη, c²η, and every V ∈ E_5 is uniquely R(c) + g(c)∘η + g_0·1_T.

Pairing with b∘q(c), q ∈ P_3, gives R = p + n·tD for the interpretation p of V. So V = p(c) + n·cD(c) on S_0 ∪ {1}.

**Twins.** Two stages with equal (c, η, 1_T) agree on E_5, so e_i − e_j ∈ span(ρ, μ). Hence both are weighted and both lie in T ∪ H.

### 3.1 Lemma 131.1 (Z′-lemma) [PROOF]

Assume (gen).

**(a)** N_5 vanishes on Z′, and E_5 = Ann(N_5). So every vector V supported on Z′ lies in E_5.

**(b)** Write V = R(c) + g(c)η + g_0·1_T. For q ∈ P_3: 0 = b·(q(c)∘V) = ∫qR, because the other two terms are defects of degree ≤ 8. Also R(0) = V_1 = 0. So R = k·tD.

**(c)** Let 𝒵_0 be the set of such V with k = 0. Then V vanishes on the weighted stages.
- There cη = ζη + α′1_T and c²η = ζ²η + α′(ζ + x)1_T.
- So g(ζ) = 0. With g = (t − ζ)(a + bt), g_0 = −α′(a + bx).
- That is V = (a + bc)∘κ. Conversely P_1(c)∘κ is supported on supp κ ⊂ Z′.
- Hence 𝒵_0 = P_1(c)∘κ, and its codimension in ℝ^{Z′} is at most 1.

**(d)** κ_3 = (u − ζ)η_3, κ_4 = (2u − ζ)η_4, κ_f = (c_f − ζ)η_f.
- η_f ≠ 0, because 0 = (Av³)_f = Z_0(c_f) + α_1(c_f − 2u)η_f with Z_0(c_f) ≠ 0.
- The nodes u, 2u, c_f are distinct. So supp κ contains two stages on distinct nodes, and dim 𝒵_0 = 2.
- So |Z′| ∈ {2, 3}.

**(e)** If |Z′| = 2, then Z′ = supp κ.
- ζ is the node of exactly one of 3, 4, f. That stage is weighted and lies in H.
- Stage 2 is weighted and η_2 = 0, so κ_2 = −α′ = 0.
- T has no zero-weight stage, and (c − ζ)η = 0 at every stage outside Z′.
- Cases: **(G0)** Z′ = {3, 4}, ζ = c_f; **(G1)** Z′ = {4, f}, ζ = u; **(G2)** Z′ = {3, f}, ζ = 2u.

**(f)** If |Z′| = 3, some cD(c) + g(c)η + g_0·1_T is supported on Z′, so D = 0 on S_0. ∎

### 3.2 Lemma 131.2 (frame for ζ ≠ x, |Z′| = 2) [PROOF]

**(a)** κ = 0 on T gives η = 0 on T. So H is off T, and H ≠ ∅ by 131.1(e).

**(b)** All T-stages are twins. e_i − e_j = aρ + bμ must vanish on H, so b = 0 and T = {i, j}. Hence T = {2, k} and b_k = −b_2.

**(c)** In H: two stages with equal η are twins, and then H is exactly that pair with opposite weights. Otherwise the η-values are distinct and |H| ≥ 3.

**(d)** S_0 sits on distinct nonzero nodes: twins lie in T ∪ H, and stage 1 is the triple (0, 0, 0).

**(e)** ρA = b_2(x·e_1 − a_k) lies in N_5.
- Its value at stage k is 0, and μ(k) = 0. So it has no ρ-component: a_k = x·e_1 + b′μ.
- b′ = 0 would make rows 2 and k identical, which merges to 11 stages. ✗ (Butcher)
- So b′ ≠ 0, a_kj = b′b_jη_j on H, and H lies below k.

**(f)** k ≥ 11. Suppose k ≤ 10.
- Stage 12 ∈ S_0.
- Let k_1 be the highest weighted stage off node 1. Then Δ_2(k_1) = b(1 − c)²/2 ≠ 0, so k_1 ∈ T ∪ H.
- A weighted stage 11 would lie in S_0 off node 1 and be k_1. ✗
- A zero-weight stage 11 has a_{12,11} = 0 by D(1), so it is unused and deletable. ✗ ∎

### 3.3 Theorem 131A [PROOF]

Write Δ_2 = αρ + βμ.

**k = 12 (x = 1).**
- Δ_2(12) = 0 and μ(12) = 0 give α = 0. So μ ∈ N_6 and N_5 = N_6.
- μA ∈ N_5 vanishes at stage 12, so μA = 0.
- Δ_2·η² = 0 gives Σ_H bη³ = 0. With Σ_H bη = Σ_H bη² = 0 and 3.2(c): |H| = 2 or |H| ≥ 4.
- |H| = 2: μ ∝ e_i − e_j is dead, so the rows are identical. ✗
- |H| ≥ 4: |S_0| ≤ 11 − 2 − 2 − 4 = 3. The rule has at most the nodes 0, ζ and three S_0-nodes. Degree 8 needs five, so it is the left Radau rule.
- Let k_2 be the highest S_0-stage. Then Δ_2(k_2) = Δ_3(k_2) = 0 and the weighted stages above sit on {ζ, 1}. So 1 − c_{k_2} = (3/2)(1 − ζ), with both nodes roots of D. ✗ by 130.2(d).

**k = 11, w = 1.**
- Δ_2(11) = 0 gives α = 0. As above, μ is dead and |H| ≥ 4.
- Then at most five rule nodes, with 0 and 1 (stage 12) among them. ✗

**k = 11, w ≠ 1.**
- α = (1 − w)²/2 ≠ 0.
- *Stage 10 ∈ H.*
  - If b_10 = 0, then a_{11,10} = b′μ_10 = 0, and a_{12,10} = 0 by D(1): deletable. ✗
  - If 10 ∈ S_0, then a_{11,10} = 0 and Δ_2(10) = b_10(1 − c_10)²/2 = 0: a twin of stage 12. ✗
- *β = 0.* If β ≠ 0, then μ ∈ N_6, μA has top < 10 and vanishes at 11, so μ is dead, and Σ_H bη³ = 0. The two cases above give ✗ again.
- So Δ_2 = δ(e_11 − e_2). Column 10 gives (1 − ζ)²/2 = η_10·b_11(1 − w)·b′, so ζ ≠ 1.
- |H| ≥ 4 leaves at most five rule nodes with 0 and 1. ✗ So |H| ∈ {2, 3}.
- If |H| = 3, no S_0-stage sits at ζ and Σ_H b ≠ 0. Otherwise the rule has five nodes with 0 and 1, or four.

This is the frame (W2-P). In it the rule nodes are {0} ∪ S_0-nodes when |H| = 2, and {0, ζ} ∪ S_0-nodes when |H| = 3. That is six nodes with 0 and 1 if b_1 ≠ 0, and the five right-Radau nodes if b_1 = 0. ∎

### 3.4 Lemma 131.4 (pins and the S-run) [PROOF]

Let (W2-P) hold with f = 6, so v³ vanishes on stages ≤ 5. Then Av³, X(v³) vanish on stages ≤ 6 and A²v³ on stages ≤ 7.

**(a) Pin.** Suppose either stage 5 ∈ S_0 at 2u, or 4, 5 ∈ H at 2u with η_4 ≠ η_5.
- Every V ∈ E_5 vanishing at those stages has R(2u) = 0.
- So D(2u) ≠ 0, because J_3(2u) = 4u⁵/15.
- On S_0: X(v³) = 0, A²v³ = Ω(c) = −cK(u, c)/(60D(2u)), and Av⁴ = c(c − 2u)T_λ(c)/(60D(2u)) for v⁴ = (c − λ)v³ with λ = c_6.
- Here T_λ(t) = K̃(u, t) + 15D(2u)t(t − 2u)(t − λ). I checked this form on one hand value: T_y(0.118164) = −0.0025515 at u = 0.441617.

**(b) Stage 7 ∈ S_0.**
- X(v³)_7 = a_76π(λ)(λ − c_7) = 0.
- a_76 = 0 gives Z_0(c_7) = 0, so c_7 ∈ {0, 2u}.
- Otherwise c_7 = λ and Ω(λ) = 0, that is K̃(u, λ) = 0.

**(c)** If moreover v⁴ vanishes on stages ≤ m and stage m + 1 ∈ S_0, then T_λ(c_{m+1}) = 0. ∎

Ending **(E)**: 2u, y, n are interior rule nodes with K̃(u, y) = 0 and T_y(n) = 0. It is excluded exactly for b_1 = 0 and on the four hand values for b_1 ≠ 0.

### 3.5 Theorem 131B: the patterns of (W2-P) [PROOF down to endings]

Stages 5 to 9 lie in S_0 ∪ H ∪ {f}.

**(G0), Z′ = {3, 4}.**
- 5 ∈ S_0 at 2u, since ζ ≠ 2u.
- Stage 6 is not in S_0, since Z_0(c_6) = 0 would make it a twin. So 6 ∈ H.
- ζ = 0 would give (Av³)_6 = −2uα_1η_6 ≠ 0. So ζ ∉ {0, u, 2u} and f = 6.
- H = {6, 10}: 7, 8, 9 ∈ S_0. By 131.4(b), c_7 = ζ and K̃(u, ζ) = 0. By (c), T_ζ(c_8) = 0. **(E)**.
- H = {6, 8, 10} or {6, 9, 10}: 7 ∈ S_0 is forced to node ζ, against |H| = 3. ✗
- H = {6, 7, 10}: **(r1)**, see 3.6.

**(G1), Z′ = {4, f}, ζ = u.**
- 5 ∈ S_0 at 2u.
- Stage 6 in S_0 is a twin. Stage 6 in H has η_6 = u³/(4α_1) = η_3, a twin of stage 3, so H = {3, 6}, against 10 ∈ H. So f = 6.
- H = {3, 10} or {3, 9, 10}: 7, 8 ∈ S_0. **(E)**.
- H = {3, 8, 10}: c_7 = λ and K̃(u, λ) = 0. v³_8 = π(u) = 0, so v⁴ vanishes on stages ≤ 8 and T_λ(c_9) = 0. **(E)**.
- H = {3, 7, 10}: **(r2)**. Stage 9 ∈ S_0 has a_{11,9} = 0, and the weighted stages above it sit on u, w, 1. So Δ_2(9) = Δ_3(9) = 0 gives 1 + 2c_9 = 3u.
  - b_1 = 0: u and c_9 are right-Radau nodes, so two roots of D are in ratio 3:2. ✗ (BL, exact)
  - b_1 ≠ 0: u, c_9 are twins of 2u, so G(u, u) = 0 (CD's sextic) and G(u, (3u − 1)/2) = 0. The values are +0.2374 at u = 0.298179 (recomputed here) and −9.49 at u = 0.809039 (session 124). ✗

**(G2), Z′ = {3, f}, ζ = 2u.**
- Stage 6 in S_0 is a twin or sits at ζ.
- Stage 6 in H gives |H| = 3, which forces 5 ∈ H and then |H| = 4.
- So f = 6.
- 5 ∈ S_0: then |H| = 2 and 7, 8, 9 ∈ S_0. **(E)**.
- 5 ∈ H: H = {4, 5, 10}, the virtual pin of 131.4(a) holds, and 7, 8, 9 ∈ S_0. c_7 ∈ {0, 2u} is excluded. **(E)**, with 2u = ζ a rule node. ∎

### 3.6 The residual (r1) [PROOF of the reduction]

Z′ = {3, 4}, H = {6, 7, 10} at ζ, S_0 = {5, 8, 9, 12}, pin at stage 5. v⁴ = (c − ζ)v³ vanishes on stages ≤ 7.

- (i) T_ζ(c_8) = 0, by 131.4(c).
- (ii) 1 + 2c_9 = 3ζ, from column 9 as in (r2).
- (iii) (TM1): Av⁴ ∈ E_5 vanishes on stages ≤ 8 and at stage 11, the twin of stage 2. So b·(Av⁴∘m(c)) = 0 for m = (t − c_9)(t − ζ)(t − 1), that is ∫_0^1 [(t − ζ)Z_0 − J_3]·m dt = 0.
- b_1 = 0: (ii) on right-Radau nodes is impossible exactly.
- b_1 ≠ 0: ζ, c_8, c_9 are the three roots of G(u, ·). So G(u, y) = G(u, (1 + 2y)/3) = 0 with y = c_9, plus (i) and (iii). Script EE decides.

### 3.7 Proposition 131.3 (frame of ζ = x, |Z′| = 2) [PROOF]

α′ = 0, so T ∪ H sits at node x and N_5 lives on node x.
- Δ_2(k_1) ≠ 0 gives c_{k_1} = x ≠ 1.
- The weighted stages above k_1 are S_0-stages at node 1, hence stage 12 only.
- A zero-weight stage 11 is deletable. So k_1 = 11 and w = x.
- Δ_2, Δ_3 vanish on S_0 ∪ {1}. So 1 + 2c_{k_2} = 3w. ∎

## 4. Computations to run

### Script EE (session 131)

**Purpose.** Exact identities behind 131.4, 131A and (r2), and the decision of (r1) with b_1 ≠ 0. The resultants and gcd are exact; the final test at the real roots is at 60 digits.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, v, z, c = sp.symbols('t u y v z c')
R = sp.Rational
D = lambda x: x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
def G(U, Y):
    return (4704*U**3*Y**3 - 7056*U**3*Y**2 + 3024*U**3*Y - 336*U**3 - 3528*U**2*Y**3
            + 5432*U**2*Y**2 - 2408*U**2*Y + 280*U**2 + 756*U*Y**3 - 1204*U*Y**2
            + 560*U*Y - 70*U - 42*Y**3 + 70*Y**2 - 35*Y + 5)
K = sp.expand(8*u**4*D(v) - D(2*u)*v**2*(3*v**2 - 15*u*v + 20*u**2))
Kt, rem = sp.div(sp.Poly(K, v), sp.Poly(v - 2*u, v))
out("A1 (v - 2u) divides K(u,v)", rem.is_zero)
Kt = Kt.as_expr()
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
Tz = Kt.subs(v, t) + 15*D(2*u)*t*(t - 2*u)*(t - z)
Om60 = 60*D(2*u)*J3 - 8*u**4*t*D(t)          # 60 D(2u) Omega
out("A2 60D(2u)Omega = -tK(u,t), Omega(2u) = 0, 60D(2u)((t-z)Z_0 - Omega) = t(t-2u)T_z(t)",
    sp.expand(Om60 + t*K.subs(v, t)) == 0 and sp.expand(Om60.subs(t, 2*u)) == 0
    and sp.expand(60*D(2*u)*(t - z)*Z0 - Om60 - t*(t - 2*u)*Tz) == 0)
out("A3 int_c^1 (t-z)(t-1) dt = -(1-c)^2 (1+2c-3z)/6",
    sp.expand(sp.integrate((t - z)*(t - 1), (t, c, 1)) + (1 - c)**2*(1 + 2*c - 3*z)/6) == 0)
q = sp.expand(D(1 - t))
r1 = sp.resultant(sp.Poly(126*D(t), t), sp.Poly(sp.expand(126*D(R(3, 2)*t)), t))
r2 = sp.resultant(sp.Poly(126*q, t), sp.Poly(sp.expand(126*q.subs(t, R(3, 2)*t)), t))
out("A4 Res(D(t), D(3t/2)) != 0 and Res(q(t), q(3t/2)) != 0 (no 3:2 ratios; exact)", r1 != 0 and r2 != 0)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
g_r2 = sp.gcd(sp.Poly(sext, u), sp.Poly(sp.expand(8*G(u, (3*u - 1)/2)), u))
out("A5 (r2): G(u,u) = CD's sextic and gcd(G(u,u), G(u,(3u-1)/2)) = 1 (exact)",
    sp.expand(G(u, u) - sext) == 0 and g_r2.degree() == 0)
# ---- Part B: residual (r1), b_1 != 0.  y = c_9, zeta = (1+2y)/3, c_8 = third root of G(u,.)
zeta = (1 + 2*y)/3
PG = sp.Poly(G(u, y), y)
g3, g2 = PG.coeff_monomial(y**3), PG.coeff_monomial(y**2)
c8 = sp.cancel(-g2/g3 - y - zeta)
E1 = sp.expand(G(u, y))
E2 = sp.expand(27*G(u, zeta))
E3 = sp.numer(sp.together(Tz.subs({t: c8, z: zeta}, simultaneous=True)))
E4 = sp.numer(sp.together(sp.integrate(
    sp.expand(((t - zeta)*Z0 - J3)*(t - y)*(t - zeta)*(t - 1)), (t, 0, 1))))
R12 = sp.Poly(sp.resultant(E1, E2, y), u)
R13 = sp.Poly(sp.resultant(E1, sp.expand(E3), y), u)
R14 = sp.Poly(sp.resultant(E1, sp.expand(E4), y), u)
print("   deg R12, R13, R14 =", R12.degree(), R13.degree(), R14.degree(), flush=True)
out("B1 R12 = Res_y(G(u,y), G(u,(1+2y)/3)) is not identically zero", not R12.is_zero)
gg = sp.gcd(sp.gcd(R12, R13), R14)
print("   exact gcd(R12, R13, R14) =", sp.factor(gg.as_expr()), flush=True)
Gc = [sp.lambdify(u, PG.coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Ktf = sp.lambdify((u, v), Kt, 'mpmath')
E4f = sp.lambdify((u, y), E4, 'mpmath')
Dm = lambda x: x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2 - mp.mpf(10)/21*x + mp.mpf(5)/126
surv, cand, tol = 0, 0, mp.mpf(10)**(-25)
roots_u = sorted(set(sp.Poly(R12.as_expr(), u).real_roots()), key=lambda r: sp.N(r, 30)) if not R12.is_zero else []
for ru in roots_u:
    u0 = mp.mpf(str(sp.N(ru, 65)))
    try:
        ys = mp.polyroots([f(u0) for f in Gc], maxsteps=500, extraprec=400)
    except Exception as e:
        print("   u =", mp.nstr(u0, 15), "cubic not solved:", e, flush=True)
        continue
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            y0, z0, c80 = ys[i], ys[j], ys[3 - i - j]
            if abs(z0 - (1 + 2*y0)/3) > mp.mpf(10)**(-30):
                continue
            pts = [y0, z0, c80]
            real = all(abs(mp.im(p)) < mp.mpf(10)**(-30) for p in pts)
            pts = [mp.re(p) for p in pts]
            nodes = pts + [mp.mpf(0), mp.mpf(1), 2*u0]
            dist = min(abs(a - b) for k1, a in enumerate(nodes) for b in nodes[k1 + 1:])
            adm = real and dist > mp.mpf(10)**(-20) and abs(Dm(2*u0)) > mp.mpf(10)**(-20)
            if not adm:
                print("   u =", mp.nstr(u0, 15), "link holds but not admissible (complex, repeated node, "
                      "node at 0, 1 or 2u, or D(2u) = 0)", flush=True)
                continue
            cand += 1
            y0, z0, c80 = pts
            T = Ktf(u0, c80) + 15*Dm(2*u0)*c80*(c80 - 2*u0)*(c80 - z0)
            M = E4f(u0, y0)
            print("   candidate u =", mp.nstr(u0, 20), " c_9 =", mp.nstr(y0, 15), " zeta =", mp.nstr(z0, 15),
                  " c_8 =", mp.nstr(c80, 15), " T_zeta(c_8) =", mp.nstr(T, 8), " (TM1) =", mp.nstr(M, 8), flush=True)
            if abs(T) < tol and abs(M) < tol:
                surv += 1
print("   admissible points of the link 3 zeta = 1 + 2 c_9 on twins:", cand, " survivors:", surv, flush=True)
out("B2 (r1), b_1 != 0: no admissible point has T_zeta(c_8) = 0 and (TM1) = 0", surv == 0)
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W2), generic, zeta != x): A1-A5 exact; B1 and the "
      "gcd exact; B2 = exact root isolation of R12, then 60-digit values of T_zeta(c_8) and (TM1). "
      "ALL PASS: (r2) empty exactly (A4, A5), (r1) empty (b_1 = 0 exact by A4; b_1 != 0 on numbers unless "
      "the list is empty). A survivor in B2 is a CANDIDATE for (r1), not a method: follow item 10. "
      "Not tested: Lemmas 131.1, 131.2 and the pattern list of 131B.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 or A2 FAIL:** the form of T_λ in 131.4 is wrong. Then every (E) ending of 131B and equation (i) of (r1) must be redone.
- **A3 or A4 FAIL:** the 3:2 link, or its use, fails. Then k = 12 in 131A and the b_1 = 0 cases of (r1), (r2) are open.
- **A5 FAIL:** (r2) with b_1 ≠ 0 is not closed exactly. The hand values +0.2374 and −9.49 would have to be re-examined.
- **B1 FAIL:** the two twin conditions share a factor. Split by that factor before deciding.
- **B2 PASS with no candidate:** (r1) is empty, exact up to root isolation.
- **B2 PASS with candidates listed:** (r1) is empty on 60-digit numbers. The printed gcd tells whether an exact certificate exists.
- **B2 FAIL:** a candidate for (r1). The next step is the full ansatz of item 10 for Z′ = {3, 4}, T = {2, 11}, H = {6, 7, 10}.

**Expected time.** Under two minutes. The resultant R13 dominates.


---

<!-- session 132, 2026-12-17 06:32, 8 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to EE was given to me. Session 131 is refereed and stands. Synthesis G is issued in full in 3.2 to 3.6. One new piece: Proposition 132.1 turns the ending (E), on which every b_1 ≠ 0 closure since session 106 rests, into an exact gcd test. Script EF carries that test, the pending gcd of (Z12-R2) main with κ = 0, and the numbers for (R9) and (TM).

**Established this session.**
- **R [CHECKED].** Re-derived: 131.1 (a) to (e), 131.2 (a) to (f), the case k = 12 and the step "stage 10 ∈ H" of 131A, and pattern (G0) of 131B. Read only: (G1), (G2), the reduction 3.6 with (TM1), and 131.3.
- **[CHECKED] by hand.** T_y(0.118164) = −0.002552 at u = 0.441617, y = 0.358927, from K̃(u, n) = −0.0014695 and D(2u) = −0.0033147. It agrees with the −0.0025515 of sessions 109, 117 and 131.
- **Proposition 132.1 [PROOF of the reduction; NEEDS COMPUTATION, Script EF].** For b_1 ≠ 0, the endings (E), (E2) and (TM) fail at every root of P_12, real or complex, if four exact gcds with P_12 are 1.
- **G.** Reissued in full. The limits of what I could see are stated in 3.6.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A). "Hand numbers" means values computed by hand in the sessions named, whose scripts are not yet run.

| # | Row / leaf | Status |
|---|---|---|
| 1 | M = 0 with z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | empty: proof, any c_12 |
| 2 | M ≥ 3, or M = 2, with z ≤ 1 | excluded by Fang's Theorem 2 (unchecked) |
| 3 | M = 2, z = 2, 3 | empty: proof, given Fang's Theorem 2 |
| 4 | M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12; algebra checked |
| 5 | L-α (rest of M = 0, z = 1) | empty: proof + exact computation (run) |
| 6 | M = 0, z = 2, W_3 = 0 | empty: two proofs |
| 7 | L-W4 (M = 0, m ≥ 2) | empty: proof + computation (run) |
| 8 | L-α3Z, \|Z′\| = 3 | empty: proof + exact (run) |
| 9 | L-α3Z, Z′ = {2, e} | empty: proof + computation (run), except the roots of C: closed per sessions 103–104, not visible to me |
| 10 | L-α3Z, Z′ = T = {2, t} | empty: proof |
| 11 | L-α3Z, Z = {1, 2}, all but row 12 | empty: proof + computation (run); the pieces at the roots of C, ρ = u and finite σ are closed per sessions 103–105, not visible to me |
| 12 | (Z12-R2) main, κ = 0 | open: one exact gcd, gcd(P_12, G(u, u)) = 1 (EF C1) |
| 13 | \|Z′\| = 4, W_4 = 0 | empty: proof + CW (exact gcd, then 60 digits; run) |
| 14 | \|Z′\| = 4, dim W_4 = 1 | empty: proof to endings; b_1 = 0 exact; b_1 ≠ 0 hand numbers (EF) |
| 15 | \|Z′\| = 5 | empty: as row 14; (5-0) with (D) and (5-R) need no numbers |
| 16 | \|Z′\| = 6 | empty: as row 14; (6-S) with w_2 ≥ 8 by proof |
| 17 | M = 1, z = 0, 1 | empty: proof + exact (run) |
| 18 | M = 1, m = 1, z ≥ 2, (W1) | empty: proof to (E); x = 1 by proof alone |
| 19 | same, (W2), generic, \|Z′\| = 2, ζ ≠ x | empty except (r1) with b_1 ≠ 0: Script EE |
| 20 | same, (W2): ζ = x; \|Z′\| = 3; non-generic branch | open (ζ = x framed, 131.3) |
| 21 | M = 1, m = 2: L-L2, L-K | open |
| 22 | M = 1, m ≥ 3: L-M1m3 (m = 3; z ≥ 3 or 12 ∈ S) | open |
| 23 | any row, c_12 ≠ 1 | open; only rows 1 and 4 hold there |

No leaf has produced a 12-stage method or a candidate structure.

**Agenda.**
- R: settled through 131 (parts read only, as above). Session 132 is unread.
- A, B, C, D, D2: settled.
- E: in progress. Open: rows 12, 19 (r1), 20, 21, 22.
- F: open; no work in this run.
- G: issued in full here.
- H: unchanged. Fang's Theorem 2, strict growth and Lemma 6 are external.

**Where session 133 should start.**
1. Correct this synthesis, above all the row-9 and row-11 entries marked "not visible", if the text of sessions 103 to 105 is available.
2. If outputs of EE or EF are given, enter them. EF B2 and C1 change rows 12 and 14 to 19.
3. If room remains: (W2) with ζ = x from 131.3. There Δ_2 = b∘(α1_T + βη) on node w = x, with the link 1 + 2c_{k_2} = 3w.

```json
{"session": 132, "item": "R+G+E",
 "verdict": "Session 131 refereed, stands (131.1, 131.2, k = 12 and stage-10 step of 131A, pattern (G0) of 131B re-derived; (G1), (G2), (r1) reduction, 131.3 read). Synthesis G reissued in full: master table of 23 rows, chains per leaf, what non-existence under D(1) still needs, what c_12 != 1 needs, pending scripts DC-EF, and the limits of what was visible (the closures of the roots of C, of (Z12-7) with rho = u and of finite-sigma (Z12-sigma) are taken from the verdicts of sessions 112, 127 and the tables of 122, 131; their statements in sessions 103-105 were not visible). Status: every row with c_12 = 1 is empty by proof, run computation or hand numbers, except: (Z12-R2) main kappa = 0 (one exact gcd, gcd(P_12, G(u,u)) = 1), residual (r1) of (W2) with b_1 != 0 (Script EE), (W2) with zeta = x, (W2) with |Z'| = 3, (W2) non-generic branch, L-L2, L-K, L-M1m3; c_12 != 1 open. New Proposition 132.1 (exact certificate for the endings): on P_12 the common root of G(u,.) and K~(u,.) is y_0 = -s_0/s_1 (linear subresultant); with G_q = (G(u,t) - G(u,y))/(t - y) and N = Res_t(G_q, T_y), ending (E) with b_1 != 0 is impossible at every root of P_12, real or complex, if gcd(P_12, s_1) = 1 and gcd(P_12, s_1^d N(u, y_0)) = 1; the same device for (TM) of 123B; (E2) is gcd(P_12, G(u,u)) = 1 with G(u,u) = CD's sextic (identity checked by hand). Hand check: T_y(0.118164) = -0.002552 at u = 0.441617. Script EF: P_12 from Res_y(G, K~), the four gcds and the right-Radau certificate exact; T_y(n), (R9), (TM) at 60 digits against the hand values +0.0019256, -0.0052105, -0.0025515, -0.0063191. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 131 (131B (G1), (G2), (r1) reduction and 131.3 read only); session 132 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: open are (Z12-R2) main kappa = 0 (gcd, EF C1), (r1) of (W2) (EE), (W2) with zeta = x, (W2) with |Z'| = 3, (W2) non-generic, L-L2, L-K, L-M1m3; every b_1 != 0 closure since session 106 rests on hand numbers until EF runs", "F": "open: c_12 != 1 framed only (58B, 59C); no work in this run", "G": "reissued in full in session 132 (3.2-3.6)", "H": "in progress: Fang's Theorem 2, strict growth and Lemma 6 still external"},
 "next": "G corrections, script outputs if given, then (W2) with zeta = x from 131.3",
 "all_settled": false}
```

## 2. Check of the previous session

**131.1 [CHECKED].**
- (a), (b): a vector V supported on Z′ lies in Ann(N_5) = E_5. Pairing with b∘q(c), q ∈ P_3, kills g(c)η (degree ≤ 8) and 1_T, so ∫qR = 0. R(0) = V_1 = 0. Hence R = k·tD.
- (c): on weighted stages c²η = ζ²η + α′(ζ + x)1_T. With g = (t − ζ)(a + bt), the 1_T-coefficient is g_0 + α′(a + bx) = 0, so V = (a + bc)∘κ. ✓
- (d), (e): at most one of κ_3, κ_4, κ_f vanishes, and supp κ ⊂ Z′, so dim 𝒵_0 = 2 and |Z′| ∈ {2, 3}. For |Z′| = 2, stage 2 is weighted and κ_2 = −α′ = 0. ✓

**131.2 [CHECKED].**
- T-stages are twins and e_i − e_j ∈ span(ρ, μ) must vanish on H, so T = {2, k} with b_k = −b_2.
- ρA = b_2(x·e_1 − a_k) lies in N_5 and vanishes at stage k, where ρ(k) ≠ 0 = μ(k). So a_k = x·e_1 + b′μ.
- k ≤ 10 fails: Δ_2(k_1) = b(1 − c)²/2 ≠ 0 puts k_1 in T ∪ H, and stage 11 is then a twin of 12, a second k_1, or deletable.

**131A [CHECKED in part].**
- k = 12: α = 0 from stage 12, and μA = 0. Σ_H bη^k = 0 for k = 1, 2, 3 gives |H| = 2 (identical rows) or |H| ≥ 4. Then |S_0| ≤ 3, so at most five nodes, hence the left Radau rule. Column k_2 with φ = (t − ζ)(t − 1) gives 1 + 2c_{k_2} = 3ζ. ✓
- Stage 10 ∈ H: for 10 ∈ S_0, a_{11,10} = 0 and D(1) give Δ_2(10) = b_10(1 − c_10)²/2, which must vanish. ✓
- One remark: in k = 12 the class weight Σ_H b must be nonzero. Otherwise four nodes remain, which is impossible. This is implicit in 131A.

**131B, (G0) [CHECKED].** 6 = f follows at once from "6 ∈ H at node ζ = c_f", so the ζ = 0 remark is redundant. The two |H| = 3 patterns with 7 ∈ S_0 fail as stated.

No error found.

## 3. Work

### 3.1 Proposition 132.1: an exact certificate for the endings

**Notation.**
- K(u, v) = 8u⁴D(v) − D(2u)v²(3v² − 15uv + 20u²) = (v − 2u)K̃(u, v).
- T_λ(t) = K̃(u, t) + 15D(2u)·t(t − 2u)(t − λ).
- G(u, y) is the twin polynomial of Appendix 4, section 6.
- Res_y(G, K̃) = const·(126D(2u))³·P_12(u). I checked by hand that 126D(2u) = 2016u⁴ − 2240u³ + 840u² − 120u + 5.
- **(E):** 2u, y, n are distinct interior rule nodes with K̃(u, y) = 0 and T_y(n) = 0, where D(2u) ≠ 0.
- **(E2):** u, 2u, y are interior rule nodes with K̃(u, y) = 0.
- **(TM):** the top moment of 123B with w a third twin.

For b_1 ≠ 0 the interior nodes are 2u and the three roots of G(u, ·) (session 103, not visible to me; consistent with section 6).

**Statement [PROOF].** Let s_1(u)y + s_0(u) be the linear member of the subresultant chain of G(u, y) and K̃(u, y) in y. Let G_q(t) = (G(u, t) − G(u, y))/(t − y) and N(u, y) = Res_t(G_q, T_y). Suppose:
- (i) gcd(P_12, s_1) = 1;
- (ii) s_1^{deg G}·G(u, −s_0/s_1) ≡ 0 and the same for K̃, modulo P_12;
- (iii) gcd(P_12, s_1^d·N(u, −s_0/s_1)) = 1, with d = deg_y N.

Then (E) with b_1 ≠ 0 has no solution, real or complex.

**Proof.**
- (E) gives G(u, y) = K̃(u, y) = 0, so the resultant vanishes. D(2u) ≠ 0 leaves P_12(u) = 0.
- By (i) and (ii), y_0 = −s_0/s_1 is a common root at each root u of P_12. It is the only one: two common roots would make the linear subresultant vanish identically at u.
- n ≠ y is a root of G(u, ·), hence of G_q(u, y_0; ·).
- A nonzero formal resultant of G_q and T_y excludes a common root, whatever the leading coefficients are. (iii) says it is nonzero at every root of P_12. ∎

**The same device.**
- (TM): replace N by Res_w(G_q(w), TM(u, y, w)).
- (E2) is G(u, u) = 0 together with P_12(u) = 0. I checked the identity G(u, u) = 4704u⁶ − 10584u⁵ + 9212u⁴ − 3990u³ + 910u² − 105u + 5 coefficient by coefficient. So (E2) is gcd(P_12, CD's sextic) = 1, the pending gcd of 105B.
- Condition (i) also gives K̃(u, n) ≠ 0 at the other twins, which 124A used.
- (R9) involves the class weights; EF leaves it on numbers.

### 3.2 Chains, leaf by leaf (row numbers as in the STATE)

Scripts in italics are not yet run.

| Row | Chain (results; scripts) |
|---|---|
| 1 | 58.1, 58A |
| 2 | Fang Thm 2 |
| 3 | Fang Thm 2 (pair structure); 13A; 15A, 16, 18C, 19A, 20A, 21A |
| 4 | Lemma R, Theorem D (session 3); exact scripts of sessions 3, 4 |
| 5 | 4–8 (configuration (α)); 34A–36A; 37–42A; 38C, AN, BC; 54.1, 54.2, BF; 63.1, 63A, BN; 105A (not visible) |
| 6 | 10–12D; 13B |
| 7 | 43–48 (AV, AY, AZ); 50A; 52.1, BD; 55B–57A, BG, BI; 60A, BL; 61.1–66A; 67A; 68A, 69A; 70A, BU |
| 8 | 49.1, 49C; 71A, 72A; BW |
| 9 | 73.1–75A, BZ; 76.1, 76A; 77A, CB; 78A, 78B; 79.1, 80A, CD, CE, CG; 81.1, 82.1–82.3; 83.1, 84.1, 84A, CI; 86A; roots of C: sessions 103–104 (not visible), *DC, DD* |
| 10 | 94.1, 95.1, 95A, 95B; 96.1; CU, CV |
| 11 | 86.2, 86B; 87.1, 87A; 88A; 89B, CO; 90.1–90.3; 91A; 91.3; 92.2, 92A; 93A, 93B; CS; section 6 (double-Radau case); 103–105 (not visible), *DC–DE* |
| 12 | 105B; *DE A4 = DU A2 = EF C1* |
| 13 | 96.2, 97.1, 97A–C; CW |
| 14 | 113.1; 119.1; Frame A: 119A, 120.1, 120A, 121.1, 121A; Frame B: 122.1, 122.2, 122A, 123.1, 123.2, 123A, 123B, 124.1–124.3, 124A, 124B, 125.1, 125.2, 125A, 127.1–127.3, 127A; Frame C: 126.1, 126.2, 126A, 126B; *DS–EA, EF* |
| 15 | 113.1–113.3, 113A; 114.1, 114.2; 115.1, 115A; 116.1, 116.2, 116A, 116B, 116.3; 117.1, 117.2, 117A, 117B; 118.1, 118A, 118.2, 118B; *DM–DR, EF* |
| 16 | 98.1, 99.1, 99.2, 100.1, 100.2; (6-S): 101.1, 101A, 101B, 102A, DA, DB, section 6 device, 106.1, 106 (table 3.4), 107.1, 107.2, 107A; (6-C): 108.1, 108A, 109.1, 109.2, 109A, 110.1, 110A, 110B, 111.1–111.3, 111A, 111B, 112.1, 112A, 112B; *DF–DL, EF* |
| 17 | 24A, 26A, 27A, 27B, 28A–29C, AD–AF, 31A, 32A, 33A, 40A; 53A, BE |
| 18 | 128.1–128.3, 128A, 128B; 129.1, 129.2, 129A; 130.0–130.2, 130A, 130B; *EB–ED, EF* |
| 19 | 130.3; 131.1, 131.2, 131.4, 131A, 131B; *EE* |

**Tools shared by rows 14 to 19.** These should be written once in an outside write-up.
- The global form V = R(c) + g(c)∘η + g_0·1_T on E_5 (121.1, 127.1).
- The commutator defect X(v) and the ladder (63.1, 105.1).
- The Δ_2-moments (107.1) and the ν-test (110.1).
- The psi-lemmas (112.1, 129.1, 129.2).
- The merge lemma (116.2) with Butcher's bound.
- The column link 1 + 2c_{k_2} = 3y (118.1, 123.1, 126.2, 130.2).
- The top moment (123.2) and the top ladder (124.2).
- The S-run (122.2, 128.3, 131.4).
- The counting lemma |Z′| + 2 dim W_4 ≤ 6 with its Radau exception (49.1; re-proved in 113.1 and 130.0).

### 3.3 What a complete proof of non-existence under D(1) (hence for c_12 = 1) still needs

**(a) Open mathematics.**
1. (W2) with ζ = x: frame 131.3.
2. (W2) with |Z′| = 3: by 130.0 this needs b_1 = 1/25 and S_0 on the roots of D.
3. (W2), non-generic branch (dim N_5 ≥ 3, a relation with k·tD, k ≠ 0). [CONJECTURE] It closes like (C-Rad) of 126B and (Rad) of 130B, by the Δ_2-moments on the Radau stages 8 to 11. Not proved.
4. L-L2 and L-K (M = 1, m = 2): not touched in this run. The frames are 22C and 23 (not visible to me).
5. L-M1m3 with m = 3 and z ≥ 3 or 12 ∈ S: not touched (20B, 67B, 69A).

**(b) Computations.**
- None of this run's scripts DC to EF has been run. The deciding ones:
  - EF B1, B2, B3: the endings (E) and (TM), exact.
  - EF C1: row 12 and (E2).
  - EF E2: (R9) of 118A, 123A, 128B, on numbers.
  - EE: (r1).
  - DX A3 and DY A5: the gcds of 124A and 125A.
  - DP, DZ, ED: the resultant Res(q(t), q(3t/2)) ≠ 0.
- Still on numbers after EF: (R9); 106's table for (6-S) with w_2 = 7; CW's and BI's final 60-digit tests.
- The linear tests of CN and CP, which failed their own checks, are no longer used by any leaf, as far as the verdicts of sessions 103 to 105 show. Confirm this when their text is at hand.

**(c) External statements.**
- Fang's Theorem 2: M ≤ 2; the pair structure for M = 2; the rows M ≥ 3 and M = 2 with z ≤ 1.
- Strict growth (dim D_3 = 2), which 13A needs.
- Fang's Lemma 6. Its "no identical rows" is covered here by 116.2 with Butcher's bound; b_12 ≠ 0 and c_2 ≠ 0 are still cited.
- Butcher's bound (1985).

**(d) Reading.**
- A second model has read only 58.1, 59.1, 59A, Theorem S and 13A/17A.
- Everything else is read once, by the following session.
- The risk is concentrated in a few places:
  - the formula of T_λ, used in every (E) ending; it was re-derived in sessions 109, 117 and 131, and spot-checked here by one hand value;
  - the (α3) data (24A, 27A), cited by every leaf of rows 8 to 19;
  - the global form on E_5;
  - the stage-pattern enumerations of 121A, 127.3 and 131B, which EA and DU check mechanically once run.

### 3.4 What the case c_12 ≠ 1 needs

No work in this run.
- **What holds there.** Rows 1 and 4, for any c_12. Theorem 59A reduces c_12 = 1 to D(1).
- **A fact [PROOF].** For c_12 ≠ 1, Δ_1(12) = −b_12(1 − c_12) ≠ 0. So Δ_1 is a nonzero row of N_7 with top 12, and c^m∘Δ_1 ∈ N_{7−m}.
- **What is missing.**
  1. dim D_4 without D(1). 13A's proof uses D(1). The squeeze gives only dim L′_4 + dim D_4 ≤ 7 (correction 8).
  2. The column identities with the Δ_1-correction: Σ_j b_jφ(c_j)a_ji − b_i∫_{c_i}^1 φ is then a combination of Δ_r(i), r ≤ 4, with Δ_1 ≠ 0.
  3. A new case tree. The top arguments, the twins with stage 12 and every use of "node 1" change.
- **Starting points.** The lock 58B and the frame 59C (statements not visible to me), and Corollary 1 of the squeeze note with r = 1.

### 3.5 Pending scripts of this run

- DC to DE (sessions 103 to 105): the identities of 103A; 104.1, 104.2; the ladder 105.1; DE A4 is the gcd of row 12.
- DF to DL (106 to 112): |Z′| = 6. DF holds the 24 numbers of 106; DL holds T_y(n) at every real root.
- DM to DR (113 to 118): |Z′| = 5. DP holds the merge lemma and the 3:2 resultant; DQ and DR hold (N1) and (R9).
- DS to EA (119 to 127): |Z′| = 4 with dim W_4 = 1. DU and EA hold the pattern enumerations; DX and DY hold gcds.
- EB to EE (128 to 131): M = 1, m = 1. EE decides (r1).
- EF (132): below.

### 3.6 Limits of this synthesis

- Session 102's long form of G and the replies of sessions 103 to 130 were not visible to me. I had only their verdict lines, and those of 103 to 111 are cut.
- Rows 9, 11 and 12: I could not read how sessions 103 to 105 closed the roots of C(u), (Z12-7) with ρ = u, and finite-σ (Z12-σ). The entries rest on:
  - session 112's open list for L-α3Z, which no longer names these pieces;
  - session 127's verdict ("row M = 0 is empty for c_12 = 1 up to pending items");
  - session 131's table.
- Result numbers in 3.2 are taken from verdict lines. Where a session's verdict names no theorem (session 106, sessions 103 to 104), I give the session.

## 4. Computations to run

### Script EF (session 132)

**Purpose.** It checks:
- A: P_12 as the degree-12 factor of Res_y(G, K̃).
- B1 to B3: Proposition 132.1 for (E) and (TM), exact.
- C1: gcd(P_12, G(u, u)) = 1, exact. This is (E2) and row 12.
- D1: the right-Radau certificate of Appendix 4, section 6, for b_1 = 0, exact.
- E: 60-digit values of T_y(n), (R9) and (TM) at the admissible real roots, against the hand values.

```python
import sys
import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, v, w, a = sp.symbols('t u y v w a')
R = sp.Rational
D = lambda x: x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
def G(U, Y):
    return (4704*U**3*Y**3 - 7056*U**3*Y**2 + 3024*U**3*Y - 336*U**3 - 3528*U**2*Y**3
            + 5432*U**2*Y**2 - 2408*U**2*Y + 280*U**2 + 756*U*Y**3 - 1204*U*Y**2
            + 560*U*Y - 70*U - 42*Y**3 + 70*Y**2 - 35*Y + 5)
K = sp.expand(8*u**4*D(v) - D(2*u)*v**2*(3*v**2 - 15*u*v + 20*u**2))
Kq = sp.cancel(K/(v - 2*u))
out("A1 (v - 2u) divides K(u,v)", Kq.is_polynomial(u, v) and sp.expand(Kq*(v - 2*u) - K) == 0)
Kt = sp.expand(126*Kq)                                   # 126 * K~(u,v)
Gy, Ky = sp.expand(G(u, y)), Kt.subs(v, y)
Rs = sp.resultant(Gy, Ky, y)
const, facs = sp.factor_list(Rs, u)
quart = sp.Poly(sp.expand(126*D(2*u)), u, domain='QQ')
print("   Res_y(G, K~): (degree, multiplicity) of factors:",
      [(sp.Poly(f, u).degree(), m) for f, m in facs], flush=True)
big = [f for f, m in facs if sp.Poly(f, u).degree() == 12 and m == 1]
rest_ok = all(sp.Poly(f, u).degree() == 12 or quart.rem(sp.Poly(f, u, domain='QQ')).is_zero for f, m in facs)
out("A2 Res_y(G, K~) = const * (126 D(2u))^k * P_12 with one irreducible degree-12 factor", len(big) == 1 and rest_ok)
if len(big) != 1:
    print("VERDICT: P_12 not found; nothing decided.\nSOME FAIL", flush=True); sys.exit()
P12 = sp.Poly(big[0], u, domain='QQ')
lin = [p for p in sp.subresultants(Gy, Ky, y) if sp.Poly(p, y).degree() == 1]
if not lin:
    print("FAIL no linear subresultant; split the case by hand.\nSOME FAIL", flush=True); sys.exit()
LP = sp.Poly(lin[0], y)
S1 = sp.Poly(LP.coeff_monomial(y), u, domain='QQ'); S0 = sp.Poly(LP.coeff_monomial(1), u, domain='QQ')
def at_root(F):          # s1^d * F(u, -s0/s1) modulo P12, d = deg_y F
    cs = sp.Poly(sp.expand(F), y).all_coeffs()
    acc, pw = sp.Poly(0, u, domain='QQ'), sp.Poly(1, u, domain='QQ')
    for cf in cs:
        acc = (acc*(-S0) + sp.Poly(cf, u, domain='QQ')*pw).rem(P12)
        pw = (pw*S1).rem(P12)
    return acc
out("B1 gcd(P12, s1) = 1 and y0 = -s0/s1 is a common root of G(u,.), K~(u,.) mod P12 (exact)",
    sp.gcd(P12, S1).degree() == 0 and at_root(Gy).is_zero and at_root(Ky).is_zero)
Gq = sp.cancel((G(u, t) - G(u, y))/(t - y))
Gq_ok = Gq.is_polynomial(t, u, y) and sp.expand(Gq*(t - y) - G(u, t) + G(u, y)) == 0
Gq = sp.expand(Gq)
Ty = sp.expand(Kt.subs(v, t) + 15*126*D(2*u)*t*(t - 2*u)*(t - y))      # 126 * T_y(t)
N = sp.resultant(Gq, Ty, t)
out("B2 ending (E), b_1 != 0: gcd(P12, s1^d N(u,y0)) = 1, so T_y(n) != 0 at both other twins, "
    "at every root of P12 (exact)", Gq_ok and sp.gcd(P12, at_root(N)).degree() == 0)
TMp = sp.integrate(sp.expand(t*(1 - t)**3*(t - u)*(t - 2*u)*(t - y)*(t + 1 - 2*w)), (t, 0, 1))
TMn = sp.expand(sp.numer(sp.together(TMp)))
NT = sp.resultant(Gq.subs(t, w), TMn, w)
out("B3 (TM) of 123B: nonzero for both third twins w at every root of P12 (exact)",
    sp.gcd(P12, at_root(NT)).degree() == 0)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("C1 G(u,u) = CD's sextic and gcd(P12, G(u,u)) = 1: ending (E2); (Z12-R2) main kappa = 0 (exact)",
    sp.expand(G(u, u) - sext) == 0 and sp.gcd(P12, sp.Poly(sext, u, domain='QQ')).degree() == 0)
q = lambda x: sp.expand(D(1 - x))
dq = sp.cancel((q(y) - q(a))/(y - a))
RD = sp.resultant(sp.expand(dq), sp.expand(Ky.subs(u, a/2)), y)
gD = sp.gcd(sp.Poly(RD, a, domain='QQ'), sp.Poly(sp.expand(126*q(a)), a, domain='QQ'))
out("D1 b_1 = 0: no two distinct right-Radau nodes 2u, y have K~(u,y) = 0 (exact gcd = 1)",
    dq.is_polynomial(y, a) and gD.degree() == 0)
# ---- Part E: numbers at the admissible real roots of P12
Gc = [sp.lambdify(u, sp.Poly(Gy, y).coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Kf = sp.lambdify((u, v), Kt/126, 'mpmath')
TMf = sp.lambdify((u, y, w), TMp, 'mpmath')
Dm = lambda x: x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2 - mp.mpf(10)/21*x + mp.mpf(5)/126
hand = [mp.mpf('0.0019256'), mp.mpf('-0.0052105'), mp.mpf('-0.0025515'), mp.mpf('-0.0063191')]
Tv, adm, minR9, minTM, maxdef = [], 0, mp.inf, mp.inf, mp.mpf(0)
for ru in P12.real_roots():
    u0 = mp.mpf(str(sp.N(ru, 65)))
    ys = sorted(mp.polyroots([f(u0) for f in Gc], maxsteps=500, extraprec=400), key=lambda z_: abs(Kf(u0, z_)))
    X = [mp.mpf(0), 2*u0] + ys + [mp.mpf(1)]
    real = all(abs(mp.im(z_)) < mp.mpf(10)**(-40) for z_ in ys)
    dist = min(abs(p - r_) for i, p in enumerate(X) for r_ in X[i + 1:])
    if not real or dist < mp.mpf(10)**(-20):
        print("   u =", mp.nstr(u0, 15), ": not admissible (complex or repeated node)", flush=True); continue
    adm += 1
    X = [mp.re(x_) for x_ in X]; y0, ns = X[2], X[3:5]
    B = mp.lu_solve(mp.matrix([[x_**k for x_ in X] for k in range(6)]),
                    mp.matrix([mp.mpf(1)/(k + 1) for k in range(6)]))
    maxdef = max([maxdef] + [abs(sum(B[i]*X[i]**k for i in range(6)) - mp.mpf(1)/(k + 1)) for k in (6, 7, 8)])
    T = lambda n: Kf(u0, n) + 15*Dm(2*u0)*n*(n - 2*u0)*(n - y0)
    g = lambda n: n*(n - 2*u0)*T(n)
    Tv += [T(n) for n in ns]
    print("   u =", mp.nstr(u0, 18), " y =", mp.nstr(y0, 15), " twins n =", [mp.nstr(n, 12) for n in ns],
          " T_y(n) =", [mp.nstr(T(n), 8) for n in ns], flush=True)
    for i9, i10 in ((3, 4), (4, 3)):
        h9, h10 = 1 - X[i9], 1 - X[i10]
        t1, t2 = B[i9]*h9**2*(3*h10 - 2*h9)*g(X[i9]), B[i10]*h10**3*g(X[i10])
        minR9 = min(minR9, abs(t1 + t2))
        print("      (R9) c_9 =", mp.nstr(X[i9], 8), ": terms", mp.nstr(t1, 5), mp.nstr(t2, 5),
              " sum", mp.nstr(t1 + t2, 5), flush=True)
    for n in ns:
        minTM = min(minTM, abs(TMf(u0, y0, n)))
        print("      (TM) w =", mp.nstr(n, 8), ":", mp.nstr(TMf(u0, y0, n), 5), flush=True)
out("E1 two admissible node sets, rules exact to degree 8, the four hand values of T_y(n) reproduced",
    adm == 2 and len(Tv) == 4 and maxdef < mp.mpf(10)**(-40)
    and all(min(abs(T_ - h) for T_ in Tv) < mp.mpf('2e-7') for h in hand))
out("E2 (R9) and (TM) are nonzero at both node sets, both orders (60-digit numbers)",
    adm > 0 and minR9 > mp.mpf('1e-8') and minTM > mp.mpf('1e-8'))
print("VERDICT: A1, A2, B1-B3, C1, D1 are exact (they hold at all 12 roots of P_12, real or complex); "
      "E1, E2 are 60-digit numbers at the admissible real roots. ALL PASS: ending (E) is impossible "
      "(b_1 != 0 by B1, B2; b_1 = 0 by D1), (E2) and (Z12-R2) main kappa = 0 by C1, (TM) by B3, (R9) on "
      "numbers. Not tested: the hand proofs that reduce each leaf to these endings.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A1 or A2 FAIL:** K̃ or P_12 is not what section 6 states; nothing is decided.
- **B1 FAIL:** at a root of P_12 the two cubics share more than one root, or the linear subresultant is not their gcd. The step "the other twins are not roots of K̃" (124A) and Proposition 132.1 then need a split.
- **B2 PASS:** (E) with b_1 ≠ 0 is excluded exactly. Rows 14 to 19 then move from "hand numbers" to "exact" wherever (E) is the only ending.
- **B2 FAIL with E1 PASS:** the exact device or the script is wrong, not the leaves; the numbers stand, and the certificate is to be redone.
- **B3 PASS / C1 PASS:** (TM) of 123B and (E2) are excluded exactly; C1 closes row 12, given 105B.
- **C1 FAIL:** a root of P_12 has u as a twin of 2u. Row 12 and the (E2) endings of 121A reopen: follow item 10.
- **D1 FAIL:** contradicts the run reported in section 6; recheck the script.
- **E1 FAIL:** a hand value of T_y(n) is wrong. If some T_y(n) is 0 to working precision, every leaf ending in (E) reopens with that node set as a candidate.
- **E2 FAIL:** (R9) or (TM) vanishes at a node set; 118A, 123A, 123B and 128B's (Pd) reopen.

**Expected time.** Under two minutes; the resultant N in three variables dominates.


---

<!-- session 133, 2026-12-17 06:47, 14 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to EF was given to me. Session 132 is refereed and stands. New: sub-leaf (W2) of row M = 1, m = 1, z ≥ 2, in its generic branch with |Z′| = 2, is now empty down to the ending (E). That covers the case ζ = x (133A, 133B) and the residual (r1) of session 131 (133C, by a device session 131 did not use). No candidate.

**Established this session.**
- **R [CHECKED].** Proposition 132.1; the identities G(u, u) = CD's sextic and 126·D(2u); Script EF read as text.
- **Theorem 133A [PROOF, given the (α3) data, 131.1, 58.1, Butcher's bound].** Frame of (W2), generic, |Z′| = 2, ζ = x:
  - T = {2, 11}, b_11 = −b_2, η = 0 on T, x = w ≠ 1;
  - 12 ∈ S_0, 10 ∈ H, |H| ∈ {2, 3};
  - a_11 = x·e_1 + γμ with γ ≠ 0, and Δ_2 = δ(e_11 − e_2);
  - the stages of S_0 ∪ {1} sit on distinct nodes; for |H| = 3 the node x is off them;
  - c_5 = 2u, and 2u is an interior rule node.
- **Theorem 133B [PROOF down to (E)].** In that frame f = 6, and every one of the 60 stage patterns ends in a contradiction or in (E): 2u, y, n are interior rule nodes with K̃(u, y) = 0 and T_y(n) = 0. (E) is impossible exactly for b_1 = 0 (Appendix 4, section 6) and on hand numbers for b_1 ≠ 0 (EF B2 would make it exact).
- **Corollary 133C [PROOF, given 131's frame of (r1)].** In (r1) (ζ ≠ x, Z′ = {3, 4}, H = {6, 7, 10}), A²v3 vanishes at the two H-stages 6 and 7, which have different η. So Ω(ζ) = 0, that is K̃(u, ζ) = 0. With 131B's T_ζ(c_8) = 0 this is (E). Script EE becomes a cross-check and should find no solution.
- **Remark 133.1 [PROOF, given 131.1(b)].** (W2), generic, |Z′| = 3 needs 12 ∈ T ∪ H, so x = 1 or ζ = 1. For ζ = x it is impossible.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A). "Hand numbers" are values computed by hand in the sessions named; their scripts are not run.

| # | Row / leaf | Status | Chain |
|---|---|---|---|
| 1 | M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | empty: proof, any c_12 | 58.1, 58A |
| 2 | M ≥ 3, or M = 2, with z ≤ 1 | excluded by Fang Thm 2 (unchecked) | — |
| 3 | M = 2, z = 2, 3 | empty: proof, given Fang Thm 2 | 13A, 15A–21A |
| 4 | M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| 5 | L-α | empty: proof + exact (run) | 4–8, 34A–42A, 54.1, 54.2, 63A; AN, BC, BF, BN |
| 6 | M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| 7 | L-W4 | empty: proof + computation (run) | 43–52, 55–70; AY, AZ, BD, BG, BI, BL, BU |
| 8 | L-α3Z, \|Z′\| = 3 | empty | 49.1, 71A, 72A; BW |
| 9 | Z′ = {2, e} | empty; roots of C per 103–104 (not visible) | 73.1–86A; BZ, CB, CD, CE, CG, CI; DC, DD pending |
| 10 | Z′ = T = {2, t} | empty: proof | 94.1, 95A, 95B |
| 11 | Z = {1, 2}, except row 12 | empty; three pieces per 103–105 (not visible) | 86B–93B; CO, CS, section 6; DC–DE pending |
| 12 | (Z12-R2) main, κ = 0 | open: one exact gcd(P_12, G(u, u)) = 1 (EF C1) | 105B |
| 13 | \|Z′\| = 4, W_4 = 0 | empty: proof + CW | 96.2–97C |
| 14 | \|Z′\| = 4, dim W_4 = 1 | empty to endings; b_1 = 0 exact; b_1 ≠ 0 hand numbers | 119.1–127A |
| 15 | \|Z′\| = 5 | as row 14 | 113.1–118B |
| 16 | \|Z′\| = 6 | as row 14; w_2 = 7, b_1 = 0 on DA's numbers | 98.1–112B; DA, DB |
| 17 | M = 1, z = 0, 1 | empty: proof + exact (run) | 24A–33A, 40A, 53A; AD–AF, BE |
| 18 | M = 1, m = 1, z ≥ 2, (W1) | empty to (E) | 128.1–130B |
| 19 | same, (W2), generic, \|Z′\| = 2 | **empty to (E)** | 130.3, 131.1–131B; **133A–133C** |
| 20 | (W2): generic \|Z′\| = 3 (only x = 1 or ζ = 1); non-generic branch | open | 130.0, 131.1, 133.1 |
| 21 | M = 1, m = 2: L-L2, L-K | open | 22C, 23 |
| 22 | M = 1, m = 3: L-M1m3 (z ≥ 3 or 12 ∈ S) | open | 20B, 67B, 69A |
| 23 | any row, c_12 ≠ 1 | open; only rows 1 and 4 hold | 58B, 59C |

**Resting on, not visible to me.**
- The (α3) data (24A, 27A): τ = τ_2·1_T, c_3 = u, c_4 = 2u, c_5 = 2u when 5 ∉ T, η_3η_4 ≠ 0, D_4 = span(1_T, η, cη).
- 131.1 (re-derived in session 132) and 130.3: the generic branch and Z′ = two of {3, 4, f}.
- 63.1: X(v) ∈ D_{j+2}.
- Session 103: the interior nodes of a six-node rule with 0 and 1 are 2u and the roots of G(u, ·).
- Section 6's right-Radau gcd.

**Agenda.**
- R: settled through 132. Session 133 (133A–133C) is unread.
- A, B, C, D, D2: settled.
- E: in progress. Open: rows 12, 20, 21, 22.
- F: open; no work in this run.
- G: full form in session 132. Table here; ledger in 3.5.
- H: unchanged. Fang's Theorem 2, strict growth and Lemma 6 are external.

**Where session 134 should start.**
1. Referee 133A (hardest: the count |T| ≤ 3 and the step β = 0) and 133C (is η_6 ≠ η_7 in 131's frame?).
2. Reissue G in full from this table and 3.5.
3. If room remains: row 20 with x = 1, where b_1 = 1/25 and S_0 lies on roots of D.

```json
{"session": 133, "item": "R+E+G",
 "verdict": "Session 132 refereed, stands (132.1 re-derived; G(u,u) = CD's sextic and 126 D(2u) rechecked; EF read as text). New, row M = 1 with m = 1, z >= 2, sub-leaf (W2) (dim W_4 = 2), generic branch N_5 = span(b*1_T, b*eta), |Z'| = 2: EMPTY down to ending (E) (exact for b_1 = 0; hand numbers T_y(n) = +0.0019256, -0.0052105, -0.0025515, -0.0063191 at the two node sets for b_1 != 0, EF B2 pending). Theorem 133A (frame for zeta = x, proof): Delta_2 lives on node x, so x != 1 and 12 in S_0; no two stages outside T + H agree on E_5; moments sum_T b eta^k = 0 (k = 0,1,2) and the node count give T = {2,k}, eta = 0 on T; stages 11, 10 lie in T + H (deletion, Butcher); row k = x e_1 + gamma mu forces k = 11, 10 in H; Delta_2 = delta(e_11 - e_2) (beta mu A = 0; |H| = 2 identical rows, |H| = 3 sum_H b eta^3 != 0); |H| in {2,3}; for |H| = 3 x is off the S_0-nodes; c_5 = 2u gives a pin (5 in S_0) or a virtual pin (H = {4,5,10}). Theorem 133B: f = 6 in every case; patterns (7,8,9) = (S,S,.), (S,H,S), (H,S,S) end in (E) or in a twin of stage 3; the pattern H = {6,7,10} ends in (E) by the two-H-stage device: A^2 v3 vanishes at two H-stages with different eta, so Omega(x) = 0, K~(u,x) = 0. Corollary 133C: the same device closes residual (r1) of session 131 (zeta != x): K~(u,zeta) = 0 with T_zeta(c_8) = 0 is (E); Script EE becomes a cross-check. Remark 133.1: (W2) generic with |Z'| = 3 needs 12 in T + H (D(1) != 0), so x = 1 or zeta = 1. Open: (W2) |Z'| = 3 and non-generic branch; (Z12-R2) main kappa = 0 (EF C1); L-L2, L-K, L-M1m3; c_12 != 1. Script EG: identities, column formulas, H-sums exact; mechanical enumeration of the 60 patterns. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 132; session 133 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A, 105A; BN)", "E": "in progress: open are (Z12-R2) main kappa = 0 (gcd, EF C1), (W2) with |Z'| = 3 (x = 1 or zeta = 1 only), (W2) non-generic, L-L2, L-K, L-M1m3; every b_1 != 0 closure since session 106 rests on hand numbers until EF runs", "F": "open: c_12 != 1 framed only (58B, 59C); no work in this run", "G": "full form in session 132; table and ledger carried in session 133 (STATE, 3.5); reissue in session 134", "H": "in progress: Fang's Theorem 2, strict growth and Lemma 6 still external"},
 "next": "R (133A, 133C), then G in full; if room, (W2) with |Z'| = 3 and x = 1",
 "all_settled": false}
```

## 2. Check of the previous session

**Proposition 132.1 [CHECKED].**
- Both G(u, ·) and K̃(u, ·) are cubics in y. At a root u_0 of P_12 with D(2u_0) ≠ 0 the formal resultant vanishes.
- If both leading coefficients vanished at u_0, the Sylvester matrix would have a zero column and every formal subresultant would vanish. Condition (i), s_1(u_0) ≠ 0, excludes that.
- The linear subresultant is a combination aG + bK̃, so a common factor of degree ≥ 2 would force it to vanish. Hence the common root is unique.
- Condition (ii) tests directly that y_0 = −s_0/s_1 is that root, so nothing depends on the sign conventions of sympy's chain.
- A nonzero formal resultant of G_q and T_y excludes a common root, whatever the degrees: a common root r puts (r^k) in the kernel of the transposed Sylvester matrix. ✓
- If y_0 is a double root of G(u, ·), the third root is still a root of G_q. ✓

**Identities [CHECKED]**, coefficient by coefficient: G(u, u) = 4704u⁶ − 10584u⁵ + 9212u⁴ − 3990u³ + 910u² − 105u + 5, and 126·D(2u) = 2016u⁴ − 2240u³ + 840u² − 120u + 5.

**Script EF, as text.** The Horner step of `at_root` computes s_1^d·F(u, −s_0/s_1) correctly. Part E takes y as the root of G(u, ·) with the smallest |K̃|, as it should.

**One amendment.** 132's rows 19 and 20 change as in the table above. No error found.

## 3. Work

### 3.1 Setting and tools

(W2), generic branch, |Z′| = 2. Cited facts:
- **(F1)** The (α3) data. Also f, the first off-T stage with node outside {0, u, 2u}, has η_f ≠ 0.
- **(F2)** (c − ζ)∘η = 0 on weighted stages. H is the set of weighted off-T stages with η ≠ 0 (node ζ); S_0 is the set of weighted off-T stages with η = 0.
- **(F3)** N_5 = span(ρ, μ) with ρ = b∘1_T ∈ N_6 and μ = b∘η. Every V ∈ E_5 is R(c) + g(c)∘η + g_0·1_T with R ∈ P_5, g ∈ P_2, and R = p + n·tD, p the interpretation of V.
- **(F4)** Z′ is two of {3, 4, f}; the third, h, lies in H; stage 2 is weighted.

Tools, with v3 = π(c) − π(x)·1_T, π = t(t − u)(t − 2u), Z_0 = ∫_0^t π = t²(t − 2u)²/4:
- **(T0) [CHECKED]** Off T, Av3 = Z_0(c) + α_1(c − 2u)∘η with α_1 = u³/(4η_3). Proof: by the D_4 basis, Av3 = Z_0(c) + (a + bc)∘η off T, and (Av3)_3 = (Av3)_4 = 0 fix a and b.
- **(T1)** If v3 vanishes below stage i, then (Av3)_i = 0. For i ∈ S_0 this gives c_i = 2u (S_0-nodes are nonzero). For i ∈ H at x = u it gives η_i = η_3.
- **(T2) Pin.** If V ∈ E_5 vanishes at an S_0-stage at 2u, or at two H-stages at 2u with different η, then R(2u) = 0.
  - For V = A²v3 (p = ∫Z_0, with ∫_0^{2u} Z_0 = 4u⁵/15): D(2u) ≠ 0, and on S_0, A²v3 = Ω(c) = −c·K(u, c)/(60·D(2u)).
  - On S_0, A((c − λ)v3) = c(c − 2u)·T_λ(c)/(60·D(2u)). I rechecked both polynomial identities by hand.
- **(T3)** With a pin and f ≥ 6, X(v3) = 0. Proof: X(v3) ∈ D_5 has R = n′·tD, and the pin gives n′ = 0. It vanishes on stages ≤ f. Stage 2 gives g_0 = 0; stages 3, 4 and f give g(u) = g(2u) = g(c_f) = 0, so g = 0. Hence a_{f+1,f}·(c_{f+1} − λ) = 0, with λ = c_f.
- **(T4) Two-H-stage device.** If V ∈ E_5 vanishes at two H-stages with different η, then R(ζ) = 0 and g(ζ) = 0.

### 3.2 Theorem 133A (frame for ζ = x) [PROOF]

Write G = T ∪ H. All of G sits at node x.

1. **Δ_2 lives on G.** Δ_2 ∈ N_6 ⊂ N_5 = span(ρ, μ). The highest weighted stage k_1 with node ≠ 1 has Δ_2(k_1) = b(1 − c)²/2 ≠ 0, so k_1 ∈ G and x ≠ 1. Stage 12 is weighted at node 1, so 12 ∈ S_0.
2. **No twins outside G.** If stages i, j ∉ G agree on E_5, then e_i − e_j ∈ N_5, whose nonzero rows meet G: contradiction. On S_0 ∪ {1} every V ∈ E_5 is R(c), so these stages have distinct nodes.
3. **T = {2, k}.**
   - b·1_T, b·(1_T∘η) and b·(1_T∘η∘η) have degrees 2, 5, 8, so Σ_T bη^k = 0 for k = 0, 1, 2.
   - b·η = b·(η∘η) = 0 then give Σ_H bη = Σ_H bη² = 0, so |H| ≥ 2.
   - The rule nodes lie in {0, x} and the S_0-nodes. A degree-8 rule needs five nodes, six if it contains 0 and 1. So |S_0| ≥ 4 and |T| + |H| ≤ 5, hence |T| ≤ 3.
   - Two T-stages with equal η are twins. Their difference lies in N_5 and vanishes on H, so it is a multiple of ρ, and T is that pair.
   - |T| = 3 with distinct η contradicts the three moment equations (Vandermonde).
   - So T = {2, k}, η_k = η_2 = 0, b_k = −b_2.
4. **H.** Twins inside H give a multiple of μ, so |H| = 2: a pair with equal η and cancelling weights. Otherwise |H| = 3 with distinct η; then Σ_H b ≠ 0 and Σ_H bη³ ≠ 0 (EG C1), |S_0| = 4, and x is off the S_0-nodes. If x were an S_0-node, the rule would have at most four nodes, or five containing 0 and 1.
5. **Stages 11 and 10 lie in G.**
   - 11 ∈ Z′: D(1) gives a_{12,11} = 0, so stage 11 is unused with zero weight and can be deleted, against Butcher's bound.
   - 11 ∈ S_0: c_11 ≠ 1 by step 2, so 11 = k_1 ∈ G.
   - 10 ∉ G: (Δ_2A)(10) = Δ_2(11)·a_{11,10} = 0, so Δ_2(10) = b_10(1 − c_10)²/2 = 0. Then b_10 = 0 and a_{12,10} = 0, and stage 10 is deletable.
6. **Row k.** ρA = b_2(a_2 − a_k) ∈ N_5. At stage k, μ = 0 and ρ ≠ 0, so a_k = x·e_1 + γμ. γ = 0 gives rows 2 and k identical, which merge to 11 stages. So top(μ) < k, and since 10 or 11 lies in H: k = 11 and 10 ∈ H.
7. **β = 0.** Write Δ_2 = αρ + βμ. Then Δ_2A = −αb_2γμ + βμA ∈ N_5. μA has no entry at stages 10 and 11, so βμA = 0.
   - |H| = 2: β ≠ 0 gives a_10 = a_h, identical rows.
   - |H| = 3: Δ_2·(η∘η) = βΣ_H bη³ = 0.

   So Δ_2 = δ(e_11 − e_2), with δ = b_11(1 − x)²/2.
8. **Stage 5.** c_5 = 2u by (F1), and stage 5 is weighted since f ≠ 5. Either 5 ∈ S_0, or 5 ∈ H; in the latter case x = 2u, h = 4, H = {4, 5, 10} with η_4 ≠ η_5. Either way (T2) holds, and 2u is an interior rule node. ∎

Not needed below: Δ_2(10) = 0 gives a_{11,10} = b_10(1 − x)/(2b_11), and a stage 9 ∈ S_0 has 1 + 2c_9 = 3x (EG B1, B2).

### 3.3 Theorem 133B: the frame is empty down to (E) [PROOF]

**Step 1: f = 6.** A weighted stage i with 6 ≤ i < f has node in {0, u, 2u} and (Av3)_i = 0.
- i ∈ S_0: c_i = 2u by (T1). This repeats stage 5's node if 5 ∈ S_0, and equals x if 5 ∈ H. Both are excluded.
- i ∈ H: this needs |H| = 3 and x ∈ {u, 2u}. x = 2u with 5 ∈ S_0 puts x on an S_0-node. x = u gives η_i = η_3 with 3 = h ∈ H, twins in H.

**Step 2: the S-run.** Let stages 7 and 8 lie in S_0. Their nodes are not 0 or 2u.
- (Av3)_7 = a_76·π(λ) = Z_0(c_7) ≠ 0, so by (T3) c_7 = λ =: y.
- (A²v3)_7 = 0 gives Ω(y) = 0, so K̃(u, y) = 0.
- (c − y)v3 vanishes on stages ≤ 7, so A((c − y)v3) vanishes at stage 8: T_y(c_8) = 0.

This is (E) with the rule nodes 2u, y, c_8.

**Step 3: the patterns.**
- **|H| = 2** (5 ∈ S_0; stages 7, 8, 9 ∈ S_0): Step 2.
- **|H| = 3, H = {4, 5, 10}** (stages 7, 8, 9 ∈ S_0): Step 2.
- **|H| = 3, 5 ∈ S_0, H = {h, h′, 10}.** Then x ≠ 2u, so h = 3 (x = u) or h = 6 (x = λ), and h′ ∈ {7, 8, 9}.
  - h′ = 9: Step 2.
  - h′ = 8: as in Step 2, c_7 = y and K̃(u, y) = 0. So x ≠ y, hence h = 3 and v3_8 = π(u) = 0. Then (c − y)v3 vanishes on stages ≤ 8 and T_y(c_9) = 0: (E).
  - h′ = 7, h = 3: (T3) gives a_76 = 0, so (Av3)_7 = 0 and η_7 = η_3 by (T1): twins in H.
  - h′ = 7, h = 6: A²v3 vanishes at the H-stages 6 and 7. By (T4), Ω(x) = 0, so K̃(u, x) = 0. (c − x)v3 vanishes on stages ≤ 7, so T_x(c_8) = 0: (E) with y = x, a rule node since Σ_H b ≠ 0. ∎

**Ending (E).** For b_1 = 0 the nodes 2u and y are distinct interior right-Radau nodes with K̃(u, y) = 0, which is impossible exactly (section 6). For b_1 ≠ 0 the rule has six nodes with 0 and 1, so u is a root of P_12 and T_y(n) ≠ 0 on the hand values (sessions 109, 117, 132).

### 3.4 Corollary 133C and Remark 133.1

**Corollary 133C [PROOF, given 131A's frame].** In (r1): T = {2, 11}, Z′ = {3, 4}, H = {6, 7, 10} at ζ = c_6, S_0 = {5, 8, 9, 12}, c_5 = 2u, and (F3) holds.
- η_6 ≠ η_7, since otherwise e_6 − e_7 ∈ span(ρ, μ), and μ has three nonzero entries.
- v3 vanishes on stages ≤ 5, so A²v3 vanishes on stages ≤ 7. Stage 5 pins.
- By (T4), Ω(ζ) = 0, so K̃(u, ζ) = 0. With 131B's T_ζ(c_8) = 0 this is (E) with y = ζ and n = c_8.

So (r1) needs neither the link 3ζ = 1 + 2c_9 nor (TM1). **For the referee:** this rests on 131's frame of (r1), which I know only from its verdict line.

**Remark 133.1 [PROOF, given 131.1(b)].** For |Z′| = 3 some vector supported on Z′ equals k·cD(c) + g(c)∘η + g_0·1_T with k ≠ 0. It vanishes on S_0, so S_0-nodes are roots of D. D(1) = 1/126 ≠ 0, so 12 ∉ S_0. For ζ = x, step 1 of 133A gives 12 ∈ S_0, so that case is impossible. For ζ ≠ x it needs x = 1 or ζ = 1.

### 3.5 Ledger for the final synthesis

**Open mathematics under D(1).**
- Row 20: (W2), generic, |Z′| = 3 with x = 1 or ζ = 1 (b_1 = 1/25 by 130.0); (W2), non-generic. [CONJECTURE] Both close like (Rad) of 130B.
- Rows 21 and 22: untouched in this run.

**Computations.** None of this run's scripts DC to EG has been run. The deciding ones:
- EF B1, B2: (E), exact. EF B3: (TM), exact. EF C1: row 12 and (E2), exact. EF E2: (R9), on numbers.
- DX A3, DY A5: the gcds of 124A and 125A.
- DP, DZ, ED: Res(q(t), q(3t/2)) ≠ 0.
- EE: now a cross-check of 133C.

Still on numbers after EF: (R9); 106's table; the 60-digit ends of CW and BI; DA Part B.

**External.** Fang's Theorem 2 (M ≤ 2, the pair structure, rows 2 and 3); strict growth (13A); Lemma 6 (b_12 ≠ 0, c_2 ≠ 0); Butcher's bound.

**Reading.** A second model has read only 58.1, 59.1, 59A, Theorem S and 13A/17A. The risk sits in:
- the (α3) data, cited by rows 8 to 19;
- the global form (F3);
- the formula of T_λ, re-derived here;
- the pattern enumerations (DU, EA, EG).

**c_12 ≠ 1.** Rows 1 and 4 hold. Needed:
- dim D_4 without D(1) (the squeeze gives only dim L′_4 + dim D_4 ≤ 7);
- the column identities with Δ_1 ≠ 0;
- a new case tree, starting from 58B, 59C and Corollary 1 with r = 1.

## 4. Computations to run

### Script EG (session 133)

**Purpose.**
- A: the polynomial identities behind (T2).
- B: the column formulas of 133A.
- C: the H-sums of step 4.
- D: a mechanical enumeration of all 60 stage patterns of the frame, decided by the rules of 133B coded independently of the text.

```python
import itertools, sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, s, u, lam, x, c9 = sp.symbols('t s u lam x c9')
b9, b10, b11, b12, p, q = sp.symbols('b9 b10 b11 b12 p q')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = sp.integrate(pi(s), (s, 0, t))
out("A1 Z_0 = t^2 (t-2u)^2/4", sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
K = 8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2)
Kq = sp.cancel(K/(t - 2*u))
n0 = -2*u**4/(15*D(2*u))
Om = sp.integrate(Z0.subs(t, s), (s, 0, t)) + n0*t*D(t)
out("A2 pin: int Z_0 + n tD vanishes at 2u and equals -t K(u,t)/(60 D(2u))",
    sp.simplify(Om.subs(t, 2*u)) == 0 and sp.simplify(Om + t*K/(60*D(2*u))) == 0)
W = sp.integrate((s - lam)*pi(s), (s, 0, t)) - n0*t*D(t)
Tl = Kq + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A3 pin: int (s-lam) pi - n tD vanishes at 2u and equals t (t-2u) T_lam(t)/(60 D(2u))",
    sp.simplify(W.subs(t, 2*u)) == 0 and sp.simplify(W - t*(t - 2*u)*Tl/(60*D(2*u))) == 0)
out("A4 int_0^{2u} Z_0 = 4u^5/15 (nonzero, so the pin forces D(2u) != 0)",
    sp.simplify(sp.integrate(Z0, (t, 0, 2*u)) - 4*u**5/15) == 0)
# B: column 10 (stages above: 11 at node x, 12 at node 1); p = a_{11,10}, q = a_{12,10}
so = sp.solve([b11*p + b12*q - b10*(1 - x), x*b11*p + b12*q - b10*(1 - x**2)/2], [p, q], dict=True)[0]
d3 = x**2*b11*so[p] + b12*so[q] - b10*(1 - x**3)/3
out("B1 Delta_2(10) = 0: a_{11,10} = b10 (1-x)/(2 b11) and Delta_3(10) = b10 (1-x)^3/6",
    sp.simplify(so[p] - b10*(1 - x)/(2*b11)) == 0 and sp.simplify(d3 - b10*(1 - x)**3/6) == 0)
# column 9 in S_0 (stages above: 10, 11 at node x with a_{11,9} = 0, 12 at node 1); p = a_{10,9}, q = a_{12,9}
so = sp.solve([b10*p + b12*q - b9*(1 - c9), x*b10*p + b12*q - b9*(1 - c9**2)/2], [p, q], dict=True)[0]
d3 = x**2*b10*so[p] + b12*so[q] - b9*(1 - c9**3)/3
out("B2 column 9: Delta_2(9) = 0 leaves Delta_3(9) = b9 (1-c9)^2 (1 + 2 c9 - 3x)/6",
    sp.simplify(d3 - b9*(1 - c9)**2*(1 + 2*c9 - 3*x)/6) == 0)
# C: three H-stages with distinct nonzero eta
e1, e2, e3, g1, g2, g3 = sp.symbols('e1 e2 e3 g1 g2 g3')
so = sp.solve([g1*e1 + g2*e2 + g3*e3, g1*e1**2 + g2*e2**2 + g3*e3**2], [g2, g3], dict=True)[0]
S0 = (g1 + g2 + g3).subs(so); S3 = (g1*e1**3 + g2*e2**3 + g3*e3**3).subs(so)
out("C1 sum b eta = sum b eta^2 = 0 give sum b eta^3 = b1 e1 (e1-e2)(e1-e3) and sum b = that/(e1 e2 e3)",
    sp.simplify(S3 - g1*e1*(e1 - e2)*(e1 - e3)) == 0 and sp.simplify(S0 - g1*(e1 - e2)*(e1 - e3)/(e2*e3)) == 0)
# D: enumeration. Types of stages 3..9: Z (zero weight), H, S (= S_0). Stage 10 in H, T = {2,11}, c_5 = 2u.
def decide(nH, ty, f, h):
    xn = {3: 'u', 4: '2u'}.get(h, 'lam')              # node of H: u, 2u or lam = c_f
    if ty[5] == 'H' and xn != '2u': return 'X: stage 5 in H needs x = 2u'
    for i in range(6, f):                              # weighted stages below f: (A v3)_i = 0
        if ty[i] == 'H':
            if xn == 'lam': return 'X: H-stage below f at a low node'
            if xn == 'u': return 'X: twin of stage 3 in H'
    S2u = [i for i in range(5, f) if ty[i] == 'S']     # S_0-stages below f sit at 2u
    if len(S2u) > 1: return 'X: two S_0-stages at 2u'
    if nH == 3 and xn == '2u' and S2u: return 'X: x is an S_0-node'
    Hlow = [i for i in range(4, f) if ty[i] == 'H']
    if not (S2u or (xn == '2u' and len(Hlow) >= 2)): return 'NO PIN'
    g = f + 1
    if g > 9: return 'OPEN'
    if ty[g] == 'S':                                   # c_g = lam = y and K~(u,y) = 0
        if xn == 'lam' and nH == 3: return 'X: x is an S_0-node'
        k = g + 1
        while k <= 9 and ty[k] == 'H' and xn in ('u', '2u'): k += 1    # v3 vanishes at these stages
        return '(E)' if k <= 9 and ty[k] == 'S' else 'OPEN'
    if xn == 'u': return 'X: twin of stage 3 in H'     # stage g in H at u: a_gf = 0
    if xn == 'lam':                                    # H-stages f, g at x: K~(u,x) = 0
        return '(E)' if g + 1 <= 9 and ty[g + 1] == 'S' else 'OPEN'
    return 'OPEN'
tally, bad, total = {}, [], 0
for nH in (2, 3):
    for f in range(6, 10):
        for h in (3, 4, f):
            rest = [i for i in range(5, 10) if i != f]
            for extra in itertools.combinations(rest, nH - 2):
                ty = {i: 'S' for i in rest}
                ty.update({3: 'Z', 4: 'Z', f: 'Z'}); ty[h] = 'H'
                for i in extra: ty[i] = 'H'
                res = decide(nH, ty, f, h); total += 1
                tally[res] = tally.get(res, 0) + 1
                if res in ('OPEN', 'NO PIN'): bad.append((nH, f, h, extra))
                if res == '(E)': print("    (E): |H| =", nH, " f =", f, " h =", h, " extra H:", extra, flush=True)
for k_, v_ in sorted(tally.items()): print("   ", v_, "pattern(s):", k_, flush=True)
if bad: print("    undecided patterns:", bad, flush=True)
out("D1 all 60 patterns of the frame end in a contradiction or in ending (E); (E) only with f = 6",
    total == 60 and not bad and tally.get('(E)', 0) >= 1)
print("VERDICT: A, B, C are exact identities; D is a mechanical enumeration of the case tree of 133B. "
      "Not tested: the hand proofs of 133A (frame), the global form, the (alpha3) data, and ending (E) "
      "itself (Script EF B1, B2 and D1).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A2 or A3 FAIL:** the formula of Ω or of T_λ is wrong. Every (E) ending since session 109 would have to be re-read.
- **A4 FAIL:** the step "the pin forces D(2u) ≠ 0" fails.
- **B1 or B2 FAIL:** only the side remarks of 3.2 are affected; 133B does not use them.
- **C1 FAIL:** step 4 and the |H| = 3 half of step 7 of 133A are wrong.
- **D1 FAIL with an "undecided" list:** 133B missed those patterns, and row 19 reopens for them.
- **ALL PASS:** the algebra and the case tree of 133A and 133B are confirmed. Row 19 then rests on the hand proofs and on (E), that is on EF.

**Expected time.** Under 20 seconds.


---

<!-- session 134, 2026-12-17 06:54, 7 min -->

## 1. STATE

**Headline.** I ran nothing, and no output of Scripts DC to EG was given to me. Session 133 is refereed and stands. New: Theorem 134A closes the generic branch of (W2) with |Z′| = 3 by hand proof, for both x = 1 and ζ = 1. Synthesis G is reissued in full: the table is here, and the glossary, needs, c_12 ≠ 1, scripts and ledger are in 3.2 to 3.6. No leaf has produced a 12-stage method or a candidate.

**Established this session.**
- **R [CHECKED].** 133A (all eight steps, including the count |T| ≤ 3 and β = 0), every pattern of 133B, and 133C. For 133C, η_6 ≠ η_7 is re-proved in section 2.
- **Theorem 134A [PROOF, given 130.3, 131.1(b), the (α3) fact τ = τ_2·1_T, 58.1, Butcher's bound, and the roots of D to three digits].** Row M = 1, m = 1, z ≥ 2, sub-leaf (W2), generic branch N_5 = span(b∘1_T, b∘η), |Z′| = 3: empty. The proof uses no stage orders and no node sets.
- **Row 12 [remark].** On DA's run table, u lies 0.0760 and 0.0827 from the nearest twin of 2u at the two node sets, so G(u, u) ≠ 0 there. The exact gcd is in EF C1 and again in EH C3.

**Master table** (12 stages, order 9; c_12 = 1 and D(1) are one case by 59A). "Hand numbers" are values computed by hand in the sessions named; none of this run's scripts (DC to EH) has been run.

| # | Row / leaf | Status | Chain |
|---|---|---|---|
| 1 | M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | empty: proof, any c_12 | 58.1, 58A |
| 2 | M ≥ 3, or M = 2, with z ≤ 1 | excluded by Fang Thm 2 (unchecked) | — |
| 3 | M = 2, z = 2, 3 | empty: proof, given Fang Thm 2 | 13A, 15A–21A |
| 4 | M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| 5 | L-α | empty: proof + exact (run) | 4–8, 34A–42A, 54.1, 54.2, 63A; AN, BC, BF, BN |
| 6 | M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| 7 | L-W4 | empty: proof + computation (run; BI, BU end at 60 digits) | 43–52, 55–70; AY, AZ, BD, BG, BL |
| 8 | L-α3Z, \|Z′\| = 3 | empty: proof + exact (run) | 49.1, 71A, 72A; BW |
| 9 | Z′ = {2, e} | empty; roots of C per 103–104 (not visible to me) | 73.1–86A; BZ, CB, CD, CE, CG, CI |
| 10 | Z′ = T = {2, t} | empty: proof | 94.1, 95A, 95B |
| 11 | Z = {1, 2}, except row 12 | empty; three pieces per 103–105 (not visible to me) | 86B–93B; CO, CS, App. 4 §6 |
| 12 | (Z12-R2) main, κ = 0 | empty on run numbers (DA); exact gcd pending | 105B (not visible), 121 |
| 13 | \|Z′\| = 4, W_4 = 0 | empty: proof + CW (run, 60-digit end) | 96.2–97C |
| 14 | \|Z′\| = 4, dim W_4 = 1 | empty to endings; b_1 = 0 exact; b_1 ≠ 0 hand numbers | 119.1–127A |
| 15 | \|Z′\| = 5 | as row 14 | 113.1–118B |
| 16 | \|Z′\| = 6 | as row 14; w_2 = 7, b_1 = 0 on DA's numbers | 98.1–112B; DA, DB |
| 17 | M = 1, z = 0, 1 | empty: proof + exact (run) | 24A–33A, 40A, 53A; AD–AF, BE |
| 18 | M = 1, m = 1, z ≥ 2, (W1) | empty to (E) | 128.1–130B |
| 19 | (W2), generic, \|Z′\| = 2 | empty to (E) | 130.3, 131.1–131B, 133A–133C |
| 20a | (W2), generic, \|Z′\| = 3 | **empty: proof** | 131.1(b), **134A** |
| 20b | (W2), non-generic branch | open | 130.3 |
| 21 | M = 1, m = 2: L-L2, L-K | open | 22C, 23 |
| 22 | M = 1, m = 3: L-M1m3 (z ≥ 3 or 12 ∈ S) | open | 20B, 67B, 69A |
| 23 | any row, c_12 ≠ 1 | open; only rows 1 and 4 hold | 58B, 59C |

**Resting on, not visible to me.**
- 130.3: the frame of (W2) and the definition of its generic branch.
- 131.1(b): |Z′| = 3 puts the S_0-nodes on roots of D.
- The (α3) data (24A, 27A).
- Sessions 103 to 105: the closures of the roots of C, of (Z12-7) with ρ = u, of finite-σ (Z12-σ), and the statement of 105B.

**Agenda.**
- R: settled through session 133. Session 134 (134A) is unread.
- A, B, C, D, D2: settled.
- E: in progress. Open mathematics under D(1): rows 20b, 21, 22.
- F: open; no work in this run.
- G: reissued here in full.
- H: unchanged. Fang's Theorem 2, strict growth and Lemma 6 remain external.

**Where a later run should start.**
1. Run DC to EH. EF, EH, DX, DY, DP, DZ and ED carry the exact certificates (3.5).
2. Referee 134A.
3. Row 20b: state the non-generic branch of (W2) from 130.3, then try 134A's two-pair argument and 130B's Radau argument.
4. Rows 21 and 22, with the tools of this run (3.3).
5. Then F.

```json
{"session": 134, "item": "R+E+G",
 "verdict": "Session 133 refereed, stands (133A steps 1-8 incl. |T| <= 3 and beta = 0; all patterns of 133B; 133C with eta_6 != eta_7 re-proved). New, row M = 1 with m = 1, z >= 2, sub-leaf (W2) (dim W_4 = 2), generic branch N_5 = span(b*1_T, b*eta), |Z'| = 3: EMPTY BY HAND PROOF (Theorem 134A), no stage orders, no node sets. Proof: S_0-nodes are roots of D (131.1(b)), so 12 lies in T + H; the top weighted stage k_1 off node 1 carries Delta_2, so it lies in T + H too; hence one of the classes T_w, H sits at node 1 and the other at theta != 1. sum_T b = 0, and the measure b c D(c) kills P_3 and lives on node zeta alone, so zeta D(zeta) sum_H b = 0. The column of the top S_0-stage k_2 off theta (Delta_1 = Delta_2 = Delta_3 = 0, stages above on nodes 1, theta) gives 3 theta = 1 + 2 c_{k_2}; theta is then not a root of D (no root xi of D has (1+2xi)/3 a root; smallest distance 0.0101; exact resultant in EH A4) and theta != 0, so both class weights vanish, all four roots of D are S_0-nodes, and the count 8 = |T_w| + |H| + |S_0| forces two cancelling pairs with equal eta. Then N_5 is spanned by the two pair differences, Delta_2 = delta(e_{k_1} - e_{k_1'}) on the pair at theta, and Delta_2 A in N_5 with zero entries at stages 12 and k_1 gives two identical rows: merge, 11 stages, against Butcher's bound. Synthesis G reissued in full: master table of 24 rows, glossary of the endings, what non-existence under D(1) still needs, what c_12 != 1 needs, pending scripts DC-EH, ledger. Open mathematics under D(1): (W2) non-generic branch, L-L2, L-K, L-M1m3. Open computations: every b_1 != 0 closure since session 106 rests on hand numbers until EF runs; (Z12-R2) main kappa = 0 holds on DA's run numbers (distances 0.0760, 0.0827), exact gcd in EF C1 / EH C3. c_12 != 1 open. Script EH: column algebra and resultant exact, gcd(P_12, G(u,u)) exact, distances at 50 digits. No candidate. Nothing run by me.",
 "status": {"R": "settled through session 133; session 134 unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "settled: L-alpha empty for c_12 = 1 (63A; BN)", "E": "in progress: open are (W2) non-generic branch, L-L2, L-K, L-M1m3; pending exact certificates for the endings (EF), row 12 gcd (EF C1, EH C3); rows 9 and 11 rest on sessions 103-105, not visible in session 134", "F": "open: c_12 != 1 framed only (58B, 59C); no work in this run", "G": "reissued in full in session 134 (STATE table, 3.2-3.6)", "H": "in progress: Fang's Theorem 2, strict growth and Lemma 6 still external"},
 "next": "run DC-EH; referee 134A; then E: (W2) non-generic, L-L2, L-K, L-M1m3; then F",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 133A [CHECKED], step by step.**
- **Step 1.** The weighted stages above k_1 sit at node 1, so D(1) gives Δ_2(k_1) = b(1 − c)²/2 ≠ 0. The supports of ρ and μ lie in T ∪ H. ✓
- **Step 3 (the count).**
  - Stages 2 to 12 are |Z′| + |T| + |H| + |S_0| = 11 with |Z′| = 2. Every T-stage is weighted, because Z′ ⊂ {3, 4, f} lies off T.
  - The rule nodes lie in {0, x} and the S_0-nodes, with 1 among them. Five nodes are needed, six if 0 is a node, so |S_0| ≥ 4 in either case.
  - Hence |T| + |H| ≤ 5, and |H| ≥ 2 gives |T| ≤ 3. ✓
  - |T| = 1 is impossible (b_2 = 0). Equal η on two T-stages makes them twins, and the difference is a multiple of ρ because μ ≠ 0 on H. Three distinct η contradict the Vandermonde system. ✓
- **Step 6.** (a_k − x·e_1)(k) = 0 with μ(k) = 0 and ρ(k) ≠ 0 removes the ρ-part. γ = 0 gives identical rows 2 and k, which merge whatever their weights. ✓
- **Step 7 (β = 0).**
  - μA has no entries at stages 10 and 11, and a row of span(ρ, μ) vanishing there is zero, so βμA = 0. ✓
  - |H| = 2: μA = b_10η_10(a_10 − a_h). ✓
  - |H| = 3: Δ_2·(η∘η) = βΣ_H bη³, since η = 0 on T. ✓

**Theorem 133B [CHECKED].** Step 1 (f = 6), the S-run and the six pattern families were re-walked. In the family h = 6, h′ = 9 the S-run puts c_7 = λ = x on an S_0-node, which is already a contradiction; the conclusion is unchanged.

**Corollary 133C [CHECKED].**
- η_6 ≠ η_7: otherwise e_6 − e_7 ∈ span(ρ, μ). It vanishes on T, so it is a multiple of μ, which has three nonzero entries (stages 6, 7, 10).
- The rest needs only T = {2, 11}, H = {6, 7, 10}, 5 ∈ S_0 at 2u and the global form.
- ζ is a rule node because Σ_H b ≠ 0 for three distinct η-values. ✓

No error found.

## 3. Work

### 3.1 Theorem 134A: (W2), generic branch, |Z′| = 3 is empty [PROOF]

**Setting.** 12 stages, order 9, D(1), M = 1, m = 1. T = supp τ sits at node x, and T_w is its weighted part. η = A·1_T. Cited:
- **(F1)** τ = τ_2·1_T. So ρ = b∘1_T ∈ N_6, and b·1_T = b·(1_T∘η) = 0 (degrees 2 and 5).
- **(F2)** (130.3) The weighted off-T stages with η ≠ 0 form a set H at one node ζ. S_0 is the set of weighted off-T stages with η = 0.
- **(F3)** Generic branch: N_5 = span(ρ, μ), μ = b∘η.
- **(F4)** (131.1(b)) If |Z′| = 3, every S_0-node is a root of D.

**Proof.**

1. **Two classes.**
   - Stage 12 is weighted at node 1 and D(1) = 1/126 ≠ 0, so 12 ∉ S_0 and 12 ∈ T_w ∪ H.
   - Let k_1 be the highest weighted stage with node ≠ 1. As in 133A step 1, Δ_2(k_1) = b(1 − c)²/2 ≠ 0. Δ_2 ∈ N_6 ⊂ N_5 is supported in T_w ∪ H, so k_1 ∈ T_w ∪ H.
   - T sits at x and H at ζ. So one of the classes T_w, H sits at node 1 and contains 12; call it 𝒜. The other, ℬ, sits at a node θ ≠ 1 and contains k_1.

2. **Class weights.**
   - Σ_{T_w} b = 0 by (F1).
   - For p ∈ P_3, Σ_i b_i c_i D(c_i) p(c_i) = ∫_0^1 tD(t)p(t) dt = 0. The sum vanishes on stage 1, on S_0 (F4) and on T_w (zero class weight). What remains is ζD(ζ)p(ζ)Σ_H b, so
     **(★) ζ·D(ζ)·Σ_H b = 0.**
   - If 𝒜 = H, then ζ = 1 and (★) gives Σ_H b = 0. So Σ_𝒜 b = 0 in both cases, and the rule has no node 1. Its nodes lie in {0, θ} and the S_0-nodes.

3. **The 3:2 link.**
   - A degree-8 rule needs five nodes, so S_0 has stages on at least three nodes other than θ. Let k_2 be the highest weighted stage with node outside {1, θ}; k_2 ∈ S_0, with node ξ, a root of D.
   - The weighted stages above k_2 sit on nodes 1 and θ. Write P and Q for the sums of b_l·a_{l,k_2} over the two nodes, and h = 1 − ξ.
   - Δ_1(k_2) = 0 by D(1). Δ_2(k_2) = Δ_3(k_2) = 0 because Δ_2 and Δ_3 lie in N_5 (58.1) and k_2 ∉ T ∪ H. So
     P + Q = b·h, P + θQ = b(1 − ξ²)/2, P + θ²Q = b(1 − ξ³)/3.
   - The first two give Q(1 − θ) = b·h²/2 ≠ 0. The third then reads b·h²(1 + 2ξ − 3θ)/6 = 0. So **θ = (1 + 2ξ)/3**.

4. **θ is not a root of D, and θ ≠ 0.**
   - θ > 0 because ξ > 0.
   - With y = 1 − ξ and y′ = 1 − θ = 2y/3, D(θ) = 0 would need two roots of q(y) = D(1 − y) in ratio 3:2.
   - The roots of q are 0.05710, 0.27684, 0.58359, 0.86024 (BL's run output), and 2/3 of them are 0.03807, 0.18456, 0.38906, 0.57349. The smallest distance to a root is 0.0101, so there is no such pair. The exact form is in EH A4.

5. **Four Radau stages and two pairs.**
   - If ℬ = T_w, its class weight is zero by (F1). If ℬ = H, then (★) with ζ = θ, θ ≠ 0 and D(θ) ≠ 0 gives Σ_H b = 0.
   - So the rule nodes lie in {0} and the S_0-nodes, which are roots of D. Five nodes are needed, so all four roots of D are S_0-nodes and |S_0| ≥ 4.
   - Stages 2 to 12: 11 = |Z′| + |T_w| + |H| + |S_0| with |Z′| = 3. Both classes are non-empty with zero weight sum, so |T_w|, |H| ≥ 2. Hence |T_w| = |H| = 2 and |S_0| = 4.
   - (F1) gives Σ_{T_w} bη = 0, and b·η = 0 then gives Σ_H bη = 0. So in each pair the weights cancel and η is equal: η_T on T_w, and η_H ≠ 0 on H.
   - Write ε_T and ε_H for the two pair differences. Then ρ ∝ ε_T and μ = η_T·ρ + (b·η_H)·ε_H, so **N_5 = span(ε_T, ε_H)**.

6. **Identical rows.**
   - Δ_2(12) = 0, and 12 is in the pair 𝒜, so Δ_2 has no ε_𝒜-part: Δ_2 = δ·ε_ℬ = δ(e_{k_1} − e_{k_1′}) with δ ≠ 0.
   - Δ_2A = δ(a_{k_1} − a_{k_1′}) lies in N_5 by the module remark. It has zero entries at stage 12 and at stage k_1, and a row of span(ε_𝒜, ε_ℬ) with those two entries zero is zero.
   - So rows k_1 and k_1′ are identical, at the same node. The two stages merge and leave an 11-stage method of order 9, against Butcher's bound. ∎

**Remarks.**
- The proof does not use b_1 = 1/25, 130.0 or 133.1. The case H = ∅ falls in step 1.
- **For the referee.** Check that the generic branch of 130.3 is exactly (F3) with no further condition, and that 131.1(b) holds for every zero-weight pattern, including 2 ∈ Z′.

### 3.2 Synthesis G: glossary

- **Spaces.** E_j, D_j, W_j as in Appendix 1. N_j = Ann(E_j). Z′ is the set of zero-weight stages other than stage 1. T = supp τ, η = A·1_T (q = A·e_2 when T = {2}), μ = b∘η.
- **(α3).** The only shape for m = 1: c_3 = u, c_4 = 2u, D_4 = span(1_T, η, cη).
- **Low vectors.** π = t(t − u)(t − 2u), v3 = π(c) − π(x)·1_T, Z_0 = t²(t − 2u)²/4.
- **K, K̃.** K(u, v) = 8u⁴D(v) − D(2u)·v²(3v² − 15uv + 20u²) = (v − 2u)·K̃(u, v); this is 38C's polynomial.
- **T_λ.** T_λ(t) = K̃(u, t) + 15·D(2u)·t(t − 2u)(t − λ), as coded in EG A3.
- **G.** G(u, y) is the twin curve of Appendix 4, section 6. The interior nodes of a six-node degree-8 rule containing 0 and 1 are 2u and the three roots of G(u, ·) (session 103).
- **P_12.** The degree-12 factor of Res_y(G, K̃). Its two admissible real roots are the two node sets.
- **Endings.**
  - (E): 2u, y, n are interior rule nodes with K̃(u, y) = 0 and T_y(n) = 0.
  - (E2): u, 2u, y are interior rule nodes with K̃(u, y) = 0, which forces G(u, u) = 0.
  - (R9): B_9h_9²(3h_10 − 2h_9)·g(c_9) + B_10h_10³·g(c_10) = 0, with g = t(t − 2u)T_y(t) and h = 1 − c.
  - (TM): ∫_0^1 t(1 − t)³(t − u)(t − 2u)(t − y)(t + 1 − 2w) dt = 0.
- **How the endings are decided.**
  - b_1 = 0: 2u and y are distinct interior right-Radau nodes, which is impossible by the exact gcd of Appendix 4, section 6 (run).
  - b_1 ≠ 0: u is a root of P_12, and the tests fail on hand numbers. T_y(n) = +0.0019256, −0.0052105 at u ≈ 0.232706 and −0.0025515, −0.0063191 at u ≈ 0.441617. Proposition 132.1 gives the exact certificate (EF, not run).

### 3.3 Synthesis G: how the chains hang together

The table's last column gives the chain of each leaf. The inputs shared by the chains, for a single write-up, are:

1. **Foundations** (read by a second model): 58.1, 59.1, 59A (c_12 = 1 reduces to D(1)), Theorem S, 13A/17A (dim D_4 = 3).
2. **Structure of m = 1:** 24A to 27A (the (α3) data), 31A (dim D_5 ≥ 5), 49.1 = 113.1 = 130.0 (|Z′| + 2 dim W_4 ≤ 6 with the Radau exception).
3. **Tools:**
   - the commutator defect X(v) and the ladder (63.1, 105.1);
   - the merge lemma 116.2 and deletion (95.1, 96.1) with Butcher's bound;
   - the top-moment lemma 123.2;
   - the global form V = R(c) + g(c)∘η + g_0·1_T (121.1(a), 127.1);
   - the pin and the two-H-stage device (133, T2 to T4);
   - the 3:2 link (126.2, 130.2, 134A step 3).
4. **Endings:** (E), (E2), (R9), (TM), as in 3.2.

Rows 14 to 20a all have the same form: a frame from N_5, then stage patterns, then an ending.

### 3.4 Synthesis G: what a proof of non-existence under D(1) still needs

**(i) Mathematics.**
- Row 20b: (W2), non-generic branch. I cannot see its definition, so it has to be stated from 130.3 first. [CONJECTURE] It closes by 134A's argument or by the Radau argument of 130B.
- Row 21: L-L2 and L-K (M = 1, m = 2). Untouched since sessions 22 and 23.
- Row 22: L-M1m3 with z ≥ 3 or 12 ∈ S. Untouched since session 69.

**(ii) Computations**, in order of weight.
- EF B1, B2, B3: the exact certificates for (E) and (TM). Rows 14 to 19 depend on them for b_1 ≠ 0.
- EF C1 (again in EH C3): row 12 and (E2).
- (R9) (118A, 123A, 128B) and the table of 106: on numbers only, and no exact device has been written for them.
- DX A3, DY A5: the gcds of 124A and 125A.
- DP, DZ, ED, EH A4: the 3:2 resultants.
- DA Part B (row 16, w_2 = 7, b_1 = 0): run on numbers; the divided-difference device would make it exact.
- The 60-digit ends of BI, BU and CW.
- The mechanical pattern enumerations DU, EA, EG.

**(iii) External statements.** Fang's Theorem 2 (M ≤ 2 and the pair structure, for rows 2 and 3), strict growth (inside 13A), Lemma 6 (b_12 ≠ 0, c_2 ≠ 0, no identical rows), and Butcher's bound.

**(iv) Reading.** Everything since session 59 has been read once, by the following session of the same model. The weakest points are:
- the (α3) data, on which rows 8 to 20 rest;
- the global form;
- sessions 103 to 105 (rows 9, 11, 12), which no later session could see in full;
- the case trees of 121A, 127A and 131B.

Also: the linear tests of CN and CP failed their own rank checks. No row now leans on them, provided sessions 103 to 105 closed the roots of C without them; that needs confirming against their text.

### 3.5 Synthesis G: the case c_12 ≠ 1, and pending scripts

**c_12 ≠ 1.** Only rows 1 and 4 hold. Needed:
- dim D_4 without D(1): correction 8 gives only dim L′_4 + dim D_4 ≤ 7, and the exception is real;
- the column identities with Δ_1 ≠ 0;
- Corollary 1 with r = 1 (Δ_1 on at most three node values);
- a new case tree from the lock 58B and the frame 59C.

No work was done in this run.

**Pending scripts.** DC to EG from sessions 103 to 133, and EH below. None was run. Verdicts to enter first: EF, EH, DX, DY, DP/DZ/ED, EE (a cross-check; it should find no solution), and DU/EA/EG (enumerations).

### 3.6 Ledger of this run (sessions 103 to 134)

- **Closed by hand proof, no numbers:** (6-S) with w_2 ≥ 8 (107A); (6-C) (108A to 112B); the |Z′| = 5 pieces 115A, 116A, 116B, 118B; Frame C (126A, 126B); (W1) with x = 1 (130A, 130B); (N1) and (N2b) (128A); **(W2) generic with |Z′| = 3 (134A)**.
- **Closed down to endings:** |Z′| = 5 (117, 118A); |Z′| = 4 with dim W_4 = 1 (120A to 127A); (W1) with 12 ∉ T (128A, 129A); (W2) generic with |Z′| = 2 (131A, 131B, 133A to 133C).
- **No candidate.** The two node sets fail every ending, each time by margins of 10⁻³ relative to quantities of order 10⁻², not by near-misses.

## 4. Computations to run

### Script EH (session 134)

**Purpose.**
- A: the algebra of 134A — the tD-measure, the top column, the 3:2 link, and the exact statement that no root ξ of D has (1 + 2ξ)/3 a root of D.
- C: row 12 — P_12 rebuilt from Res_y(G, K̃), the exact gcd(P_12, G(u, u)), and the distance from u to the twins of 2u at every real root of P_12.

```python
import sympy as sp, mpmath as mp
mp.mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, u, y, th, c, b, P, Q = sp.symbols('t u y th c b P Q')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
out("A1 tD is orthogonal to P_3 on [0,1] and D(1) = 1/126",
    all(sp.integrate(t**(k + 1)*D(t), (t, 0, 1)) == 0 for k in range(4)) and D(1) == R(1, 126))
out("A2 top column: Delta_2(k_1) = b (1-c)^2/2",
    sp.expand(b*(1 - c) - b*(1 - c**2)/2 - b*(1 - c)**2/2) == 0)
so = sp.solve([P + Q - b*(1 - c), P + th*Q - b*(1 - c**2)/2], [P, Q], dict=True)[0]
d3 = so[P] + th**2*so[Q] - b*(1 - c**3)/3
out("A3 column k_2: Q (1-th) = b (1-c)^2/2 and Delta_3(k_2) = b (1-c)^2 (1 + 2c - 3 th)/6",
    sp.simplify(so[Q]*(1 - th) - b*(1 - c)**2/2) == 0 and
    sp.simplify(d3 - b*(1 - c)**2*(1 + 2*c - 3*th)/6) == 0)
D126 = sp.expand(126*D(t))
r1 = sp.resultant(D126, sp.expand(126*81*D((1 + 2*t)/3)), t)
print("    Res_t(126 D(t), 126*81 D((1+2t)/3)) =", r1, flush=True)
out("A4 exact: no root xi of D has (1 + 2 xi)/3 a root of D", r1 != 0)
rts = [z.evalf(30) for z in sp.real_roots(sp.Poly(D126, t))]
gap = min(abs((1 + 2*a)/3 - a2) for a in rts for a2 in rts)
print("    roots of D:", [sp.N(z, 12) for z in rts], " smallest |(1+2 xi)/3 - xi'| =", sp.N(gap, 8), flush=True)
out("A5 D has four real roots and the smallest distance is 0.0101 (hand value of 134A)",
    len(rts) == 4 and abs(gap - R(101, 10000)) < R(1, 10000))
# C: row 12 and ending (E2)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
K = sp.expand(126*(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)))
Kq = sp.cancel(K/(y - 2*u))
out("C0 (y - 2u) divides K, quotient K~ is a polynomial",
    Kq.is_polynomial(u, y) and sp.expand(Kq*(y - 2*u) - K) == 0)
fl = sp.factor_list(sp.resultant(G, Kq, y))[1]
print("    Res_y(G, K~): (degree, multiplicity) of the factors:", [(sp.degree(f, u), m) for f, m in fl], flush=True)
cand = [f for f, m in fl if sp.degree(f, u) == 12]
out("C1 Res_y(G, K~) has exactly one factor of degree 12 (P_12)", len(cand) == 1)
P12 = cand[0]
S6 = sp.expand(G.subs(y, u))
out("C2 G(u,u) = 4704u^6 - 10584u^5 + 9212u^4 - 3990u^3 + 910u^2 - 105u + 5 (CD's sextic)",
    sp.expand(S6 - (4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5)) == 0)
g = sp.gcd(sp.Poly(P12, u), sp.Poly(S6, u))
out("C3 EXACT: gcd(P_12, G(u,u)) = 1, so u is a twin of 2u at no root of P_12, real or complex",
    g.degree() == 0)
hits = {}
for (lo, hi), mult in sp.Poly(P12, u).intervals(eps=R(1, 10**40)):
    um = (lo + hi)/2
    u0 = mp.mpf(str(sp.N(um, 50)))
    cf = [mp.mpf(str(sp.N(cc.subs(u, um), 50))) for cc in sp.Poly(G, y).all_coeffs()]
    d = min(abs(r - u0) for r in mp.polyroots(cf, maxsteps=500, extraprec=300))
    print("    real root u =", mp.nstr(u0, 15), "  distance from u to the nearest root of G(u,.):",
          mp.nstr(d, 8), flush=True)
    for key in ('0.232706', '0.441617'):
        if abs(um - R(key)) < R(1, 10**5): hits[key] = d
out("C4 at the two node sets the distance is 0.0760 and 0.0827 (session 121's hand values, from DA's table)",
    len(hits) == 2 and abs(hits['0.232706'] - mp.mpf('0.0760')) < mp.mpf('0.0001')
    and abs(hits['0.441617'] - mp.mpf('0.0827')) < mp.mpf('0.0001'))
print("VERDICT: A1-A4 and C0-C3 are exact; A5 and C4 are numbers (30 and 50 digits). "
      "C3 decides ending (E2) and, by 105B as quoted in sessions 121 and 132, (Z12-R2) main with kappa = 0. "
      "Not tested: the hand proof of 134A (frame, count, identical rows) and the cited 130.3, 131.1(b).",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

**Outcomes that confirm or refute.**
- **A3 FAIL:** the 3:2 link is wrong, and with it step 3 of 134A and the same step in 126.2 and 130.2.
- **A4 FAIL (resultant zero):** a root of D could sit at θ. Step 4 of 134A fails and row 20a reopens, with θ a rule node.
- **A5 FAIL with A4 PASS:** only the hand value 0.0101 is off; the proof stands on A4.
- **C1 FAIL:** the factor pattern of the resultant differs from Appendix 4, section 6; read the printed degrees.
- **C3 FAIL (gcd of positive degree):** (E2) can hold at a root of P_12. Row 12 and the (E2) endings of 121A and 125A reopen at those roots.
- **C4 FAIL with C3 PASS:** the hand distances are off, but the exact statement holds.
- **ALL PASS:** the algebra of 134A is confirmed, and row 12 and (E2) have their exact certificate.

**Expected time.** Under 30 seconds (one resultant of two cubics in y, one factorisation of degree 24).
