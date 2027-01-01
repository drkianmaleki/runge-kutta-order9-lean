# Notebook of the fourth Fable research run on order 9 with 12 stages (11 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md, 17 to 33 in ..\fable-12stage-2026-12-10\NOTEBOOK.md and 34 to 53 in ..\fable-12stage-2026-12-10-run3\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the computations proposed in this run has been run.



---

<!-- session 54, 2026-12-11 10:43, 25 min -->

## 1. STATE

**Headline.** Nothing was run.
- **R:** Theorem 53A was refereed in all ten steps and stands. Its input "the zero weight is b_1" is Theorem 49B, not 49C; I re-proved it together with Lemma 49.1.
- **D2:** the residual (X1-67) is reduced, at each of its two pairs (u, y), to one test with no free unknown. Rows 8 and 9 are rigid: level 5 forces c_8 = c*, and the two level-6 row equations force c_9 = c** and c_9 = c‴. All three are explicit rational functions of (u, y). The pair survives only if c** = c‴. Script BF evaluates this; I do not know its outcome.

**Master table** (12 stages, order 9, D(1) unless said; updated with Appendix 4).

| Row | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, also without D(1) | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty: proof, except (X1-67) at two pairs; each pair now one exact test (BF) | 34A–42A; AN, BC (run); 54A |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4 | empty: proof | 44A, 44B |
| L-W4, z = 5, b_1 ≠ 0 | empty: proof + exact computation | 45A, 45B, 47A + AY, 48A, 50A |
| L-W4, z = 6, b_1 ≠ 0, T = Z | empty: proof + exact computation | 48B + AZ; 51.1, 52.1 + BD |
| L-W4, z = 6 with a zero-weight stage off T; b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0 | empty: proof + exact computation | 27A–32A, 40A; AD–AF |
| M = 1, z = 1 | empty: proof (53A, refereed; BE run) | 53A; 49B |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; only Theorem D's row empty | 30F, 31D, 49.1 |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **Theorem 53A [CHECKED]**, steps 1–10, given C1–C5 and C7. In case N one has k = 11, so rows 3–7 see only the T-stage 2 and C7 applies exactly as run in Scripts H, I.
- **Lemma 49.1 [CHECKED]**, re-proved from 8E at level 4.
- **C6 [PROOF, given C1, C3, C4, 42B]:** in row M = 1, z = 1 the zero weight is b_1.
- **Lemma 54.1 [PROOF, given the frame F1–F5 of 3.1].** In (X1-67), Y = x·q equals Ŷ(c) on stages 3, 8, 9, 10, 11, with Ŷ(t) = u·t·k(t)/(2k(u)) and k = K_3(t, 2u)/(t − y) made monic. It reproduces AN's third root n to five digits at pair 2 by hand.
- **Lemma 54.2 [PROOF, given F1–F5, Theorem S, cD(c) ∈ D_5 (session 8)].** D_5 = span(e_2, q·P_2(c), cD(c)) and D_6 = span(e_2, q·P_3(c), cD(c), c²D(c)), of dimensions 5 and 7.
- **Row equations [PROOF]:** (E_0), (E2), (E_1) at level 5, which are sessions 7–8's [CHECKED], including 38C's repeat-node equation; new at level 6: (E_2) and (F_1). The unknown pair parameter ρ_7 cancels from all of them.
- **Theorem 54A [PROOF of the reduction; decision NEEDS COMPUTATION, Script BF].** c_8 = c*, and c_9 = c** = c‴.
- **Remark 54.3 [PROOF].** The b-side test from dim D_8 ≤ 10 is an identity and decides nothing.
- **[CONJECTURE]** c** ≠ c‴ at both pairs, so L-α is empty under D(1).

**Resting on.** 54A cites the (X1-67) frame of sessions 5, 37, 38 (F1–F5), which I see only as statements. Everything else in it is derived in 3.2–3.5. BF checks every claimed root of the three polynomials numerically, which tests the derivations as well as the decision.

**Where 12 stages is used.** In dim D_5 ≤ 5 and dim D_6 ≤ 7 (Theorem S), and in the frame.

**Agenda.**
- R: settled.
- A, B, C, D: settled.
- D2: reduced to the exact test of BF. If a pair survives, row 10 is next (3.6).
- E, F, H: open as in the table.
- G: stands as session 52's 3.2–3.4 with session 53's 3.4 and this table. Reissue in the last two sessions.

**Plan** (17 sessions left).
- 55: L-W4, z = 6 with a zero-weight stage off T.
- 56–57: L-W4 with b_1 = 0.
- 58–60: L-α3Z.
- 61–62: L-L2, L-K, L-M1m3.
- 63–66: F.
- 67–68: H.
- 69–70: G.

**Where session 55 should start.**
1. Read 3.5 and BF as a referee: the constants of (E_2) and (F_1), and the claimed roots.
2. BF's output cannot arrive during the run. So go to item E: L-W4, z = 6 with a zero-weight stage off T, by session 52's lead (52.1 (a)–(c) with "weighted" replaced by "off T").
3. Optional: evaluate c** and c‴ at pair 2 by hand to four digits, labelled as hand arithmetic.

```json
{"session": 54, "item": "R+D2",
 "verdict": "R: Theorem 53A refereed in all ten steps, stands (its input 'zero weight is b_1' is 49B, re-proved here with Lemma 49.1). D2, leaf L-alpha, residual (X1-67): at each of the two pairs (u,y) rows 8 and 9 are rigid. On simple stages x*q = u t k(t)/(2k(u)) with k = K_3(t,2u)/(t-y); D_5 and D_6 are exactly span(e_2, q P_2(c), cD(c)) and span(e_2, q P_3(c), cD(c), c^2 D(c)); level 5 forces c_8 = c*, the two level-6 row equations (from A c^5 and A(c^2 q)) force c_9 = c** and c_9 = c''', all explicit in (u,y), the pair parameter cancels. A pair survives only if c** = c'''; Script BF decides at 60 and 100 digits and checks every claimed root; outcome unknown. If both fail, L-alpha is empty under D(1). The level-8 b-side test is an identity. Nothing run.",
 "status": {"R": "settled: 53A stands", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) reduced at each of its two pairs to the exact test c** = c''' (Script BF); row 10 next if a pair survives", "E": "in progress: open are L-W4 (z = 6 with a zero-weight stage off supp tau; b_1 = 0), L-alpha3Z, L-L2, L-K, L-M1m3", "F": "open: 30F, 31D, 49.1", "G": "stands (session 52 + 53 + this table); reissue in sessions 69-70", "H": "open"},
 "next": "E: L-W4, z = 6 with a zero-weight stage off supp tau; first referee 3.5 and Script BF",
 "all_settled": false}
```

## 2. Check of the previous session

**Theorem 53A [CHECKED].** I re-derived every step from C1–C7.

- **Steps 1–2.**
  - The three sums vanish by the order conditions of degrees 2, 5, 8.
  - ∫D = 1/630 and D ⊥ tP_3 give κ_4 ∈ N_4; κ_4(1) = −1 because b_1 = 0.
  - dim N_4 = 12 − (3 + 5) = 4. ✓
- **Step 3.**
  - A row λ on T with Σλ = Σλq = 0 lies in N_4 and vanishes at stage 1, so λ = b∘(γ1_T + f(c)q).
  - Stages 3, 4 give f(u) = f(2u) = 0, so λ ∈ ℝ·b∘1_T and |T| ≤ 3.
  - |T| = 1 contradicts Σ_T b = 0. |T| = 3 is excluded by e_i − e_i′ or by the Vandermonde argument. ✓
- **Step 4.** (c − a)Δ_2 = β(c − a)μ ∈ N_5 vanishes on T, so β ≠ 0 would put μ on one node. The column identity Δ_2(ℓ) = b_ℓ(1 − c_ℓ)²/2 is correct, and ℓ = 2 is impossible. ✓
- **Step 5.** The entry at stage k kills α′. Then a_k − a_2 ∝ μ gives q_j = 0 above k, and 𝒩 = b∘D_4. ✓
- **Steps 6–7.**
  - The count 5 + 3 = 8 and the independence are right.
  - L_5 − L_4 = 252(t − 1)D(1 − t) is right.
  - D(1 − 2u) = 0 puts u in (0, 1/2), so 1 ∉ {u, 2u}. ✓
- **Steps 8–9.** At most seven node values on stages 3..k−1. In case Z, the stage f of C4 is neither 3 nor i′ and has node ≠ 2u, so f̂(c_f)q_f ≠ 0. ✓
- **Step 10.**
  - k = 11, so the hypotheses of C7 hold and its rows are those of T = {2}.
  - Q(0) = −c_0D(1)/(2u) ≠ 0, so γ ≠ 0.
  - The ratio −126τ̂D′(1 − τ̂) and Φ are as stated; Φ has leading coefficient −15. ✓
- **3.3.** Eisenstein at 5 holds. Appendix 4 (BE) confirms the algebra.

**Label [ERROR, no consequence].** "49C" in C6 and in session 52's table should read 49B.

**Lemma 49.1 [CHECKED].**
- The restriction of N_4 = Ann(E_4) to Z′ is the annihilator of E_4 ∩ ℝ^{Z′}.
- A vector p(c) + d of E_4 that vanishes on J ∪ {1} has ∫p·r = 0 for deg r ≤ 4, so p = 0. Hence E_4 ∩ ℝ^{Z′} = ker(D_4 → W_4), and the rank is |Z′| − dim D_4 + dim W_4.
- The kernel of the restriction contains b∘D_4 (dimension dim W_4) and κ_4. These are independent unless b_1 = 1/25 and K(c) ∈ W_4.
- dim N_4 = s − 5 − dim D_4 then gives |Z′| + 2 dim W_4 ≤ s − 6. ✓

**C6 [PROOF, given C1, C3, C4, 42B].** Let Z = {e} with e ≥ 2.
- At least two of the stages 3, 4, f are weighted. There η ≠ 0 at distinct nodes, and S ≠ ∅, so no nonzero α1_T + (β + β′c)η vanishes on J. Hence dim W_4 = 3.
- Then the rank is 1 and the kernel has dimension 3 = dim b∘D_4, so κ_4 ∈ b∘D_4 and K(c) ∈ W_4.
- But σ = b∘1_T and μ = b∘η are independent in N_5 (a weighted stage among 3, 4). By 42B, N_5 = span(Δ_2, cΔ_2, Δ_2A), and these rows vanish at stage 12. So D_4 vanishes at stage 12, while K(1) = 5. Contradiction. ∎

## 3. Work

### 3.1 The frame of (X1-67), cited

M = 0, Z = {2}, D(1), x = c_2, u = c_3, a = c_4 = c_5 = 2u, q = Ae_2, Y = x·q.

- **F1** (sessions 4, 5). D_3 = span(e_2, q), D_4 = span(e_2, q, cq), Aq = (u − c)q, Y_3 = u²/2, Y_4 = −2u², q_4 ≠ q_5, and q_12 = 0.
- **F2** (37, 38). Stages 1, 3, …, 11 have the eight distinct node values 0, u, a, y, c_8, …, c_11, none equal to 1. Δ_2 has node sums p_0/Π_8′ ≠ 0 on them.
- **F3** (38C). c_6 = c_7 = y, a_76 ≠ 0, ρ_6 = 0 ≠ ρ_7, with ρ = Y − P(c) and P = −t²(t − a)/(2u).
- **F4** (5B, 38.2, 38.3). Λ = q_5e_4 − q_4e_5 = b∘U(c) + v(c)Δ_2 + εe_1, with U = (t − 1)U_3, U_3 ∝ K_3(·, a), U_3(y) = 0, v = c_v(t − 1)(t − y).
- **F5** (session 8). cD(c) ∈ D_5.

At both pairs D(a) ≠ 0 (Appendix 4). The second pair equation then gives D(y) ≠ 0, because 3y² − 15uy + 20u² has negative discriminant.

Notation: π = t(t − u)(t − a); G_m(t) = ∫_0^t s^mπ(s) ds; "simple stages" are 3, 8, 9, 10, 11.

### 3.2 Lemma 54.1 (the b-side cubic) [PROOF, given F1–F4]

Write U_3 = e_U(t − y)k(t), with k a monic quadratic.

- At a simple stage, Λ_i = 0 gives ω_i = Δ_2(i)/b_i = −U(c_i)/v(c_i) = −E·k(c_i), with E = e_U/c_v. So k(c_i) ≠ 0.
- μ = b∘q kills P_5(c) and lives on the seven nodes u, a, y, c_8, …, c_11. Its node sums are m_0/Π_7′, with Π_8 = tΠ_7.
- Hence q_i = μ_i/b_i = θ·c_ik(c_i) on simple stages. Stage 3 fixes xθ = u/(2k(u)).

So **Y_i = Ŷ(c_i)** with Ŷ(t) = u·t·k(t)/(2k(u)), and ρ = Ŷ − P = e·t(t − u)(t − n) there, with n = u·k(0)/(u² + k(u)).

Check by hand at pair 2: the roots of k are ≈ 0.64417 and 0.11817, giving n ≈ 0.25956. AN has 0.2595574.

### 3.3 Lemma 54.2 (D_5 and D_6) [PROOF, given F1, F2, F5, Theorem S]

**Statement.** D_5 = span(e_2, q, cq, c²q, cD(c)), of dimension 5, and D_6 = span(e_2, q·P_3(c), cD(c), c²D(c)), of dimension 7.

**Proof.** 
- *Containment.* It follows from F1, F5 and the frame inclusions c∘D_j ⊆ D_{j+1}.
- *Upper bounds.* Theorem S gives dim D_5 ≤ 5, because Δ_2 and cΔ_2 are independent (F2), and dim D_6 ≤ 7.
- *Independence in D_6.* Suppose γe_2 + w(c)q + αcD(c) + βc²D(c) = 0 with deg w ≤ 3.
  - Stage 12 has q_12 = 0 and D(1) = 1/126 ≠ 0, so β = −α.
  - Stages 4 and 5 share the node a and have q_4 ≠ q_5, so w(a) = 0. Then αa(1−a)D(a) = 0, so α = 0.
  - By Lemma 54.1, q_i = θc_ik(c_i) vanishes on at most two of the five simple stages. So w has the root a and at least three further roots, hence w = 0. Then γ = 0.
- The same argument with deg w ≤ 2 gives D_5. ∎

### 3.4 Row equations

In all of these i ≥ 6 and the sums run over columns j ≥ 6. Put G_m(t) = t^{m+4}/(m+4) − 3u·t^{m+3}/(m+3) + 2u²·t^{m+2}/(m+2), the antiderivative of t^mπ(t).

**Origin [PROOF, given Lemma 54.2].**
- A(c^mπ(c)) − G_m(c) ∈ D_{m+4}. Since π kills the nodes 0, u, a, the columns 1, 3, 4, 5 drop out. Column 2 contributes a multiple of q, which is absorbed into the q-part of D_{m+4}.
- (c−u)(c−a)q ∈ D_5, so A((c−u)(c−a)q) ∈ D_6.
- Rows 4 and 5 have empty left sides and q_4 ≠ q_5. This forces each q-coefficient to vanish at a and fixes the D-part at a.

**The equations.**
- **(E_0)** [CHECKED] Σ a_ijπ(c_j) = ζ_i = (u/2)(c_i−a)(Y_i − P(c_i)).
- **(E2)** [CHECKED] Σ a_ij(ζ_j + c_jπ(c_j)) = c_iζ_i.
- **(E_1)** [CHECKED] Σ a_ijc_jπ(c_j) = H(c_i), where H(t) = G_1(t) + (t−a)(λ_0+λ_1t)Y + ν_5tD(t).
  - ν_5 = −G_1(a)/(aD(a)) = 2u⁴/(15D(a)).
  - Row 3 gives λ_0+λ_1u = 7u²/30 + 2ν_5D(u)/u².
  - Rows 6 and 7 give λ_0+λ_1y = uy/2, and row 6 is 8u⁴D(y) = D(2u)y²(3y²−15uy+20u²), which is 38C's equation.
- **(E_2)** [PROOF] Σ a_ijc_j²π(c_j) = G_2(c_i) + w_2(c_i)Y_i + h_2(c_i)c_iD(c_i), with w_2 cubic and h_2 linear.
  - Rows 4, 5: w_2(a) = 0 and h_2(a) = −G_2(a)/(aD(a)).
  - Rows 6, 7: w_2(y) = (u/2)y²(y−a) and h_2(y) = −[G_2(y) + w_2(y)P(y)]/(yD(y)).
  - Row 3: w_2(u) = −2[G_2(u) + h_2(u)uD(u)]/u².
- **(F_1)** [PROOF] Σ a_ij(c_j−u)(c_j−a)Y_j = w_b(c_i)Y_i + η(c_i−a)c_iD(c_i), with w_b cubic.
  - Rows 4, 5: w_b(a) = 0.
  - Rows 6, 7: w_b(y) = −y(y−a)²/4 and η = −y²(y−a)²/(8uD(y)). This uses a_76π(y) = ζ_7 and P(y)/y = −y(y−a)/(2u).
  - Row 3: w_b(u) = 2ηD(u).

In every row-7 step the unknown ρ_7 cancels.

### 3.5 Theorem 54A [PROOF of the reduction; the decision NEEDS COMPUTATION, Script BF]

Fix one of the two pairs. In the polynomials below, Y is replaced by Ŷ(t) (Lemma 54.1) and ζ(t) = (u/2)(t−a)(Ŷ(t)−P(t)).

**(i) Row 8 fixes c_8.**
- Row 8 has only the columns 6 and 7, so (E_0) and (E_1) give H(c_8) = yζ(c_8).
- Ξ_1 := H − yζ is a quintic vanishing at 0, u, a, y. The root a comes from ν_5, the root u from row 3, and the root y from row 6.
- Since c_8 is none of these (F2), c_8 = c*, the fifth root.

**(ii) Row 9 with (E_2) fixes c_9.**
- (E_0) and (E_1) give a_98π(c_8) = Ap := (H − yζ)/(c_8−y) and σ_9π(y) = Sp := (c_8ζ − H)/(c_8−y), where σ_9 = a_96 + a_97.
- Substituting in (E_2) gives Ξ_2(c_9) = 0, with Ξ_2 := G_2 + w_2Ŷ + h_2·tD − (y+c_8)H + yc_8ζ.
- The value w_2(c_8) is fixed by row 8: w_2(c_8) = [y²ζ(c_8) − G_2(c_8) − h_2(c_8)c_8D(c_8)]/Ŷ(c_8).
- Ξ_2 is a sextic vanishing at 0, u, a, y, c_8. At y one uses H(y) = yζ(y) and the definition of h_2(y). So c_9 = c**, the sixth root.

**(iii) Row 9 with (F_1) fixes c_9 again.**
- (E2) in row 8 gives a_87ζ_7 = (c_8−y)ζ(c_8). Hence the left side of (F_1) in row 8 is LHS_8 = (ζ(c_8)/(2u))·[−y(y−a) + 4(c_8−y)(y−u)], and w_b(c_8) = [LHS_8 − η(c_8−a)c_8D(c_8)]/Ŷ(c_8).
- (E2) in row 9 gives a_97ζ_7 = c_9ζ_9 − H(c_9) − (ζ(c_8)/π(c_8))·Ap. Hence
  LHS_9 = −(y(y−a)/(2u))·Sp + (2(y−u)/u)·[tζ − H − (ζ(c_8)/π(c_8))Ap] + ((c_8−u)(c_8−a)Ŷ(c_8)/π(c_8))·Ap.
- Ψ := LHS_9 − w_bŶ − η(t−a)tD is a sextic vanishing at 0, u, a, y, c_8. At c_8, Ap = 0 and Sp = ζ(c_8), so LHS_9 = LHS_8. So c_9 = c‴, the sixth root.

**(iv) Conclusion.** The pair survives row 9 only if c** = c‴ and the common value differs from 0, u, a, y, 1 and c*. A vanishing leading coefficient or a root that coincides with a node also kills the pair.

The two tests are independent, because (E_2) and (F_1) are the two level-6 directions c⁵ and c²q beyond level 5.

If both pairs fail, (X1-67) is empty and leaf L-α is empty under D(1), given F1–F5 from sessions 34–42.

[CONJECTURE] c** ≠ c‴ at both pairs. I have no numerical evidence beyond a three-digit hand value c* ≈ −0.107 at pair 2, which is itself unverified.

### 3.6 Remark 54.3 and the continuation

**Remark 54.3 [PROOF].** Let r range over the four roots a, y, r_3, r_4 of W = (t−a)(t−y)k, and put J(r) = ∫_0^1 t(1−t)W(t)/(t−r) dt.
- The quadrature conditions on the b-side, combined with the dependency forced by dim D_8 ≤ 10, reduce to "D(r)J(r) takes the same value at all four roots".
- This is an identity. The numbers λ_r = J(r)/W′(r) are the interior weights of the 6-node Lobatto-type rule. For g ∈ P_2, Σλ_rD(r)g(r) = ∫t(1−t)Dg = 0, since Dg has degree ≤ 6 and vanishes against the weight. So (λ_rD(r)) annihilates P_2 on four points and is therefore proportional to 1/W′(r).
- So this b-side test decides nothing. Later sessions should not use it as a test.

**If a pair survives [SKETCH].**
- Row 10 has the unknowns σ_10, a_{10,7}ρ_7, a_{10,8}, a_{10,9} and the five equations (E_0), (E_1), (E_2), (E2), (F_1). That leaves one condition on c_10.
- The level-7 equation (E_3), using D_7 = span(e_2, qP_4(c), cD(c)P_2(c)), tests row 10 again and then row 11.
- The b-side is then overdetermined.

## 4. Computations to run

### Script BF

**Purpose.** Decide Theorem 54A at both pairs, and validate the reconstruction (Lemma 54.1, the row equations, Remark 54.3) against Appendix 4.

```python
import mpmath as mp

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# polynomials: coefficient lists, highest degree first
def padd(p, q):
    n = max(len(p), len(q))
    p = [mp.mpf(0)]*(n-len(p)) + list(p)
    q = [mp.mpf(0)]*(n-len(q)) + list(q)
    return [x+z for x, z in zip(p, q)]
def psc(c, p): return [c*x for x in p]
def psub(p, q): return padd(p, psc(-1, q))
def pmul(p, q):
    r = [mp.mpf(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, z in enumerate(q): r[i+j] += x*z
    return r
def pv(p, x):
    r = mp.mpf(0)
    for c in p: r = r*x + c
    return r
def defl(p, r):
    out = [p[0]]
    for c in p[1:]: out.append(c + out[-1]*r)
    return out[:-1], out[-1]
def strip(p, roots):
    res = mp.mpf(0)
    for r in roots:
        p, rem = defl(p, r); res += abs(rem)
    return p, res
def lag(xs, ys):
    tot = [mp.mpf(0)]
    for i, xi in enumerate(xs):
        num = [mp.mpf(1)]; den = mp.mpf(1)
        for j, xj in enumerate(xs):
            if j != i: num = pmul(num, [1, -xj]); den *= (xi - xj)
        tot = padd(tot, psc(ys[i]/den, num))
    return tot
def size(p): return sum(abs(c) for c in p)

def pipeline(u0, y0, b12_tab, n_tab, dps, tag):
    mp.mp.dps = dps
    q = mp.mpf
    tol = q(10)**(-(dps-20))
    Dc = [q(1), -q(20)/9, q(5)/3, -q(10)/21, q(5)/126]
    D = lambda t: pv(Dc, t)
    G = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4):
            G[i, j] = q(1)/(i+j+2) - q(1)/(i+j+3)
    Gi = mp.inverse(G)
    K3 = lambda s, t: sum(Gi[i, j]*s**i*t**j for i in range(4) for j in range(4))
    F2 = lambda u, y: 8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)
    sol = mp.findroot(lambda u, y: (K3(y, 2*u), F2(u, y)), (q(u0), q(y0)), tol=tol)
    u, y = sol[0], sol[1]; a = 2*u
    check(tag+' (u,y) agree with Appendix 4',
          abs(u-q(u0)) < 1e-12 and abs(y-q(y0)) < 1e-12)
    C = 168*u**3 - 112*u**2 + 21*u - 1
    check(tag+' K3(1,2u) = 120 C(u)', abs(K3(1, a) - 120*C) < tol)
    check(tag+' b12 agrees with Appendix 4',
          abs(-21*D(a)/(20*(1-a)*C) - q(b12_tab)) < 1e-9)
    cub = [sum(Gi[i, j]*a**j for j in range(4)) for i in (3, 2, 1, 0)]
    quo, rem = defl(cub, y)
    check(tag+' (t-y) divides K3(t,2u)', abs(rem) < tol*size(cub))
    k = psc(1/quo[0], quo)                       # monic quadratic
    t1 = [q(1), q(0)]
    Yh = psc(u/(2*pv(k, u)), pmul(k, t1))        # Lemma 54.1
    P = [-1/(2*u), q(1), q(0), q(0)]
    rho = psub(Yh, P)
    lin, res = strip(rho, [0, u])
    check(tag+' rho = e t (t-u)(t-n)', res < tol*size(rho))
    check(tag+' n agrees with Appendix 4', abs(-lin[1]/lin[0] - q(n_tab)) < 1e-9)
    zeta = psc(u/2, pmul([1, -a], rho))
    # Remark 54.3
    W = pmul(pmul([1, -a], [1, -y]), k)
    sq = mp.sqrt(k[1]**2 - 4*k[2])
    vals = []
    for r in [a, y, (-k[1]+sq)/2, (-k[1]-sq)/2]:
        cq, _ = defl(W, r)
        J = sum(cq[i]*(q(1)/(5-i) - q(1)/(6-i)) for i in range(4))
        vals.append(pv(Dc, r)*J)
    check(tag+' Remark 54.3: D(r)J(r) equal on the four roots of W',
          max(abs(v-vals[0]) for v in vals) < tol)
    # level 5: row 8
    Gm = lambda m: [q(1)/(m+4), -3*u/(m+3), 2*u**2/(m+2)] + [q(0)]*(m+2)
    tD = pmul(Dc, t1)
    G1, G2 = Gm(1), Gm(2)
    nu5 = -pv(G1, a)/(a*D(a))
    Lu = -2*(pv(G1, u) + nu5*u*D(u))/(u**2*(u-a))
    Ly = u*y/2
    lam1 = (Ly-Lu)/(y-u); lam0 = Lu - lam1*u
    H = padd(padd(G1, pmul(pmul([1, -a], [lam1, lam0]), Yh)), psc(nu5, tD))
    Xi1 = psub(H, psc(y, zeta))
    lin, res = strip(Xi1, [0, u, a, y])
    check(tag+' Xi1 vanishes at 0,u,a,y', res < tol*size(Xi1))
    check(tag+' Xi1 has degree 5', abs(lin[0]) > 1e-12)
    c8 = -lin[1]/lin[0]
    Y8, z8, pi8 = pv(Yh, c8), pv(zeta, c8), c8*(c8-u)*(c8-a)
    check(tag+' Yhat(c*) and pi(c*) nonzero', abs(Y8) > 1e-12 and abs(pi8) > 1e-12)
    # level 6, (E_2)
    h2a = -pv(G2, a)/(a*D(a))
    w2y = u*y**2*(y-a)/2
    h2y = -(pv(G2, y) + w2y*pv(P, y))/(y*D(y))
    h2 = lag([a, y], [h2a, h2y])
    w2u = -2*(pv(G2, u) + pv(h2, u)*u*D(u))/u**2
    w2c = (y**2*z8 - pv(G2, c8) - pv(h2, c8)*c8*D(c8))/Y8
    w2 = lag([a, y, u, c8], [0, w2y, w2u, w2c])
    Xi2 = padd(padd(G2, pmul(w2, Yh)), pmul(h2, tD))
    Xi2 = padd(Xi2, padd(psc(-(y+c8), H), psc(y*c8, zeta)))
    lin, res = strip(Xi2, [0, u, a, y, c8])
    check(tag+' Xi2 vanishes at 0,u,a,y,c*', res < tol*size(Xi2))
    check(tag+' Xi2 has degree 6', abs(lin[0]) > 1e-12)
    c2 = -lin[1]/lin[0]
    # level 6, (F_1)
    eta = -y**2*(y-a)**2/(8*u*D(y))
    wby = -y*(y-a)**2/4
    wbu = 2*eta*D(u)
    L8 = z8/(2*u)*(-y*(y-a) + 4*(c8-y)*(y-u))
    wbc = (L8 - eta*(c8-a)*c8*D(c8))/Y8
    wb = lag([a, y, u, c8], [0, wby, wbu, wbc])
    Ap = psc(1/(c8-y), psub(H, psc(y, zeta)))
    Sp = psc(1/(c8-y), psub(psc(c8, zeta), H))
    T1 = psc(-y*(y-a)/(2*u), Sp)
    T2 = psc(2*(y-u)/u, psub(psub(pmul(zeta, t1), H), psc(z8/pi8, Ap)))
    T3 = psc((c8-u)*(c8-a)*Y8/pi8, Ap)
    Psi = psub(padd(padd(T1, T2), T3),
               padd(pmul(wb, Yh), psc(eta, pmul([1, -a], tD))))
    lin, res = strip(Psi, [0, u, a, y, c8])
    check(tag+' Psi vanishes at 0,u,a,y,c*', res < tol*size(Psi))
    check(tag+' Psi has degree 6', abs(lin[0]) > 1e-12)
    c3 = -lin[1]/lin[0]
    return c8, c2, c3, u, y, pv(k, c8), pv(k, c2)

PAIRS = [('0.232705638291241', '1.33618959076265', '0.06307800709', '2.63332220506'),
         ('0.441617116131536', '0.358927336423818', '0.03310541792', '0.259557357653')]
for idx, pr in enumerate(PAIRS, 1):
    lo = pipeline(*pr, 60, 'pair %d dps 60:' % idx)
    hi = pipeline(*pr, 100, 'pair %d dps 100:' % idx)
    mp.mp.dps = 100
    check('pair %d: roots stable between dps 60 and dps 100' % idx,
          max(abs(lo[j]-hi[j]) for j in range(3)) < mp.mpf(10)**(-30))
    c8, c2, c3, u, y, k8, k2 = hi
    print('pair %d: c*   =' % idx, mp.nstr(c8, 30), flush=True)
    print('pair %d: c**  =' % idx, mp.nstr(c2, 30), flush=True)
    print("pair %d: c''' =" % idx, mp.nstr(c3, 30), flush=True)
    print('pair %d: k(c*), k(c**) =' % idx, mp.nstr(k8, 12), mp.nstr(k2, 12), flush=True)
    nodes = [mp.mpf(0), u, 2*u, y, mp.mpf(1), c8, c2]
    sep = min(abs(nodes[i]-nodes[j]) for i in range(7) for j in range(i))
    print('pair %d: min node distance in {0,u,2u,y,1,c*,c**} =' % idx,
          mp.nstr(sep, 12), flush=True)
    diff = abs(c2 - c3)
    verdict = 'EMPTY (row 9 inconsistent)' if diff > mp.mpf(10)**(-20) else \
              'SURVIVES row 9 (go to row 10)'
    print("RESULT pair %d: |c** - c'''| = %s ; %s" % (idx, mp.nstr(diff, 12), verdict),
          flush=True)
print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** Every line is PASS and the script ends with ALL PASS. That means:
- the reconstruction reproduces Appendix 4's (u, y, b_12, n) at both pairs;
- Ξ_1, Ξ_2 and Ψ have the claimed roots, so the constants of 3.4–3.5 are implemented consistently;
- Remark 54.3 holds numerically.

**Decision.** The PASS lines validate the algebra. The decision is in the RESULT lines.
- `EMPTY` at both pairs: (X1-67) is empty, so L-α is empty under D(1) and D2 is settled.
- `SURVIVES` at a pair: that pair passes row 9. Check its minimum node distance; a value near 0 also kills it. Otherwise continue with row 10 as in 3.6.

**Refuting outcomes.**
- A FAIL in a "vanishes at" line: an error in my row equations (E_2) or (F_1) or their constants.
- A FAIL in "n agrees": Lemma 54.1 differs from session 38's parametrisation.
- A FAIL in "degree": the pair dies by degeneration. Report it.

**Expected run time.** A few seconds.


---

<!-- session 55, 2026-12-11 10:58, 15 min -->

## 1. STATE

**Headline.** Nothing was run.
- **Check:** session 54's row equations and Theorem 54A stand; I re-derived every constant and every claimed root. D2 still waits for Script BF.
- **E, leaf L-W4, z = 6, b_1 ≠ 0, with a zero-weight stage off T = supp τ:** framed, not closed. Write Z = T ⊔ Z_0. Every stage of Z_0 turns out to be a zero-weight copy of a weighted stage.
  - |T| = 4: N_5 is spanned by two pair differences, and exactly three top shapes survive (Theorem 55B). In two of them the weighted nodes lie in a finite list that Script BG computes.
  - |T| = 5: one stage e copies stage 11 up to degree 6 (Proposition 55C).
- The residual (X6), two T-stages with the same node and the same τ, is not treated.

**Master table** (12 stages, order 9, D(1) unless said).

| Row | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, also without D(1) | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty except (X1-67) at two pairs; each pair is one exact test | 34A–42A; AN, BC; 54A (checked); BF pending |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0; z = 6 with b_1 ≠ 0 and T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅ | **open: framed.** \|T\| = 4 (Sep): shapes (S-a), (S-b), (S-c). \|T\| = 5 (Sep): single twin {e, 11}. (X6): open | 55A–C |
| L-W4, b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; only Theorem D's row is empty | 30F, 31D, 49.1 |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.** Setting: L-W4, z = 6, b_1 ≠ 0, Z = T ⊔ Z_0 with Z_0 ≠ ∅; J′ = weighted stages below 12; 𝒩 = rows of N_4 vanishing at stage 12; R_0 = rows supported off T that kill P_4(c). (Sep) means the pairs (c_t, τ_t), t ∈ T, are distinct.
- **Session 54 [CHECKED]:** Lemma 54.1, (E_0), (E_1), (E_2), (F_1) with all constants, and the root lists of Ξ_1, Ξ_2, Ψ. (E2) is re-proved from Lemma 54.2. One wording precision, no error.
- **Theorem 55A [PROOF, given D_4 ⊂ ℝ^T of dimension 3 (13A, 13C, 21, 22A), Fang's Lemma 6, Butcher's bound].**
  - (a) |T| ∈ {4, 5}. The six weighted stages 1, k_4 < k_3 < k_2 < 11, 12 have distinct nodes 0, y_4, y_3, y_2, y_1, 1, and (Qd) holds.
  - (b) 𝒩 ∩ R_0 → ℝ^{Z_0} and 𝒩/(𝒩 ∩ R_0) → Ann_T(D_4) are isomorphisms.
  - (c) Under (Sep): Δ_2 vanishes on T and has zero node sums. Some e ∈ Z_0 has c_e = c_11 and Δ_2(e) ≠ 0. Stage 10 is weighted or lies in Z_0.
  - (d) Under (Sep): dim span(Δ_2, cΔ_2, Δ_2A) ≥ 2, proved directly here without 42B.
- **Theorem 55B [PROOF, given 55A, Theorem S with its module remark, 8E].** Let |T| = 4 with (Sep), which is automatic for m = 2.
  - N_5 = 𝒩 ∩ R_0 = span(e_e − e_w, e_e′ − e_w′), with Z_0 = {e, e′} and w, w′ ∈ J′.
  - E_5 is exactly the set of vectors that agree on these pairs. N_6 = ℝΔ_2.
  - Three top shapes remain:
    - **(S-a)** pairs {e, 11} and {10, w}: stage 10 is a zero-weight copy of a weighted stage w ≤ 9;
    - **(S-b)** pairs {e, 11} and {e′, 10}: stage 10 is weighted;
    - **(S-c)** the triple {e, 10, 11} at node y_1: stage 10 has zero weight.
  - In (S-c), and in (S-a) with w ≠ k_2: y_2 = (3y_1 − 1)/2. With (Qd) this leaves finitely many node sets **[NEEDS COMPUTATION: Script BG lists them]**.
- **Proposition 55C [PROOF, same inputs].** Let |T| = 5 with (Sep), Z_0 = {e}. Then Δ_2 = λ(e_e − e_11), c_e = c_11, rows e and 11 agree on E_6, and N_5 = span(e_e − e_11, a_11 − a_e).
- **No count** of unknowns against equations for the shapes: T-nodes and τ still enter through the third row of 𝒩.

**Where 12 stages is used.** In dim 𝒩 = 3 against |Z| = 6 (equality in Lemma 49.1), in six weighted stages for the Radau lock, and in Butcher's bound.

**Resting on.** Hand proofs of this session; cited and not rebuilt: 13A, the m = 2 structure (21, 22A), Theorem S's module remark, 8E. Script BG checks the identities and lists nodes; it decides nothing unless its list is empty.

**Agenda.**
- R, A, B, C, D: settled.
- D2: unchanged; BF pending.
- E: in progress. New frame above. Open: its shapes and (X6); L-W4 with b_1 = 0; L-α3Z; L-L2; L-K; L-M1m3.
- F, H: open, not yet started in this run.
- G: stands as session 52 + 53 + this table; reissue in session 61.

**Plan** (7 sessions after this one, if the estimate holds).
- 56: shapes (S-a), (S-b), (S-c).
- 57: L-W4 with b_1 = 0. The proof of 55A(b) transfers: with b_1 = 0 the kernel row κ_4 lives on J ∪ {1}.
- 58: L-α3Z, first sub-leaf, or the small M = 1 leaves.
- 59: F. 60: H. 61: G. 62: buffer and final corrections to G.

**Where session 56 should start.** Shape (S-c), then (S-b).
1. 𝒩 = span(ε_1, ε_2, θ̃), where θ̃ is the lift of θ ∈ Ann_T(D_4) that vanishes on Z_0. For m = 4, θ̃ acts on P_4 through J′ as the two-point functional Σ_g p(g)/(Q′(g)Π_T(g)) over the roots g of Q (residue sum; not written out here).
2. Write the column identity Δ_φ(i) = Σ_{t>i} b_t φ(c_t) a_ti − b_i ∫_{c_i}^1 φ for φ ∈ 𝒬 at the columns 10, e, k_2, k_3. The coefficient of θ̃ is ϑ_0 times the leading coefficient of φ/(t − 1).
3. Use N_6 = {ρ ∈ N_5 : ρA ∈ N_5} = ℝΔ_2, and relation (★) of 3.3 column by column from 10 downward.
4. Model: Proposition 43C → 44A (z = 4) had the same two shapes with weighted copies.

```json
{"session": 55, "item": "R+E",
 "verdict": "Check: session 54's row equations (E_0),(E2),(E_1),(E_2),(F_1) and Theorem 54A re-derived constant by constant, stand; BF still decides (X1-67). E, leaf L-W4, z = 6, b_1 != 0 with zero-weight stages Z_0 off T = supp tau: framed by hand proof, not closed. N_4^0 maps isomorphically onto Ann_T(D_4) + R^{Z_0}; if (c,tau) separates T then Delta_2 vanishes on T with zero node sums, so some e in Z_0 is a zero-weight copy of stage 11. |T| = 4: N_5 = span of two pair differences (each Z_0 stage copies a weighted stage on E_5), N_6 = R Delta_2, three top shapes (S-a),(S-b),(S-c); in (S-c) and part of (S-a) y_2 = (3 y_1 - 1)/2, finitely many node sets (Script BG lists them). |T| = 5: single twin {e,11} agreeing on E_6, N_5 = span(e_e - e_11, a_11 - a_e). Residual (X6) (two T-stages with equal node and tau) open. Nothing run.",
 "status": {"R": "settled: 53A stands; 54A checked", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: L-W4 z = 6, b_1 != 0, Z_0 nonempty framed (55A-C: shapes S-a, S-b, S-c; single twin for |T| = 5; residual X6); open also L-W4 with b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "open: 30F, 31D, 49.1", "G": "stands (session 52 + 53 + this table); reissue in session 61", "H": "open"},
 "next": "E: shapes (S-c), (S-b), (S-a) of L-W4 z = 6 by column identities with N_4^0 = span(eps_1, eps_2, theta~)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 54.1 [CHECKED].**
- μ = b∘q kills P_5(c) and lives on seven node values, so its node sums are m_0/Π_7′.
- Δ_2 kills P_6(c) on eight node values, so its node sums are p_0/Π_8′, with Π_8′(c_i) = c_iΠ_7′(c_i).
- With ω_i = −E·k(c_i) this gives q_i = θ c_i k(c_i) on the simple stages. Stage 3 fixes xθ = u/(2k(u)). ✓

**(E_0) [CHECKED].** The frame values Y_3 = u²/2, Y_4 = −2u², a_43 = 4u and κ = x² − 2xu/3 follow from stages 3 and 4. Then Σ_{j≥6} a_ij π(c_j) = G_0(c_i) + (α + βc_i)q_i with G_0 = t²(t − a)²/4. Row 3 and rows 4, 5 give (α + βt)q = (u/2)(t − a)Y, hence ζ = (u/2)(c − a)(Y − P(c)). ✓

**(E2) [CHECKED, by a new short argument from Lemma 54.2].**
- ζ vanishes on stages 1..6, and cζ − Aζ − A(cπ(c)) has interpretation zero. So cζ − Ãζ − Ã(cπ) = w(c)q + νcD(c) off stage 2, with deg w ≤ 2.
- Rows 4, 5 give w(a) = 0 and ν = 0, because D(a) ≠ 0. Row 3 gives w(u) = 0.
- Rows 6, 7 give w(y) = 0: the left side of row 7 is y(ζ_7 − a_76π(y)) = 0, and q_6 = P(y)/x ≠ 0.
- So w = 0. This needs y ∉ {0, a}, which F2 gives.

**(E_1), (E_2), (F_1) [CHECKED], every constant.**
- G_1(a) = −4u⁵/15, so ν_5 = 2u⁴/(15D(a)). G_1(u) = 7u⁵/60 gives the row-3 value.
- Rows 7 minus 6 give λ_0 + λ_1y = uy/2. Row 6 becomes 8u⁴D(y) = D(a)y²(3y² − 15uy + 20u²).
- w_2(y) = (u/2)y²(y − a), and h_2(a), h_2(y), w_2(u) are as stated.
- With a_76 = uρ_7/(2y(y − u)): w_b(y) = −y(y − a)²/4, η = −y²(y − a)²/(8uD(y)), w_b(u) = 2ηD(u). ✓

**Theorem 54A [CHECKED].**
- Ap, Sp, the combination (y + c_8)H − yc_8ζ, a_87ζ_7 = (c_8 − y)ζ(c_8), LHS_8 and LHS_9 are as stated.
- All claimed roots of Ξ_1, Ξ_2, Ψ hold. At t = y both sides reduce to the same multiple of ρ̂(y) = Ŷ(y) − P(y).

**Wording precision, no consequence.** The root y of Ξ_1 does not come "from row 6". H carries Ŷ(y), not Y_6 = P(y). The root comes from λ_0 + λ_1y = uy/2, that is, from rows 6 and 7 together. The same holds for Ξ_2 and Ψ.

**Script BF, read as code.** The synthetic division, the Lagrange interpolation, the trailing zeros of G_m and the moment weights 1/(5−i) − 1/(6−i) are right. I found no bug. Its outcome is unknown to me.

## 3. Work

### 3.1 Setting and inputs

12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no two equal rows (Fang's Lemma 6). Leaf L-W4: M = 0, m ≥ 2. Here z = 6, b_1 ≠ 0, Z = T ⊔ Z_0, Z_0 ≠ ∅.

**Cited.**
- (I1) dim D_4 = 3 and D_4 ⊂ ℝ^T.
  - For m ≥ 3: D_4 = τ·P_2(c), with {2, 3, 4} ⊂ T on distinct nodes and τ = Q(c) on T, deg Q ≤ 2.
  - For m = 2: T ⊇ {2, 3, 4, 5} and D_4 = span(τ_a, τ_b, τ²), with two τ-values per node.
- (I2) Theorem S with its module remark, and 8E: dim E_j = dim D_j + j + 1 − π_j.

So |T| ≥ 4 and every stage off T agrees with the polynomial interpretation on E_4.

**Notation.**
- 𝒬 = cubics vanishing at 1.
- For a cubic φ: Δ_φ(i) = Σ_t b_t φ(c_t) a_ti − b_i ∫_{c_i}^1 φ. With D(1), Δ_φ ∈ 𝒩, Δ_{t−1} = Δ_2, and Δ_{(t−1)(t−y)} = Δ_3 − (1 + y)Δ_2.
- κ_4 = b∘K(c) − e_1 ∈ N_4, with K = 630·D and κ_4(12) = 5b_12.

### 3.2 Theorem 55A (frame) [PROOF]

**(a) Nodes.**
- |T| ∈ {4, 5} because T ⊊ Z ⊂ {2..11}.
- If the six weighted stages used at most five node values, the quadrature of degree 8 would be a five-node rule. A cancelling group would leave at most four stages for five nodes, so the five nodes have nonzero totals and include 0 and 1. Then Π_5 = t·u(t) is orthogonal to P_3, so u ∝ D. But D(1) ≠ 0. So the six nodes are distinct.
- (Qd): Π_4 = Π(t − y_l) is orthogonal to P_2 for the weight t(1 − t).
- If b_11 = 0, D(1) at column 11 gives a_{12,11} = 0, so stage 11 is unused and can be deleted, against Butcher. So k_1 = 11.

**(b) Structure of 𝒩.**
- E_4 = P_4(c) ⊕ D_4 has dimension 8, so dim N_4 = 4 and dim 𝒩 = 3.
- R_0 lives on J ∪ Z_0, which has at least six node values, so dim R_0 = 1 + |Z_0|. Its members vanishing on Z_0 form ℝκ_4.
- κ_4 ∉ 𝒩, so 𝒩 ∩ R_0 has dimension |Z_0| and maps isomorphically onto ℝ^{Z_0}.
- 𝒩/(𝒩 ∩ R_0) injects into Ann_T(D_4), of dimension |T| − 3 = 3 − |Z_0|. So it is onto.
- Write ρ_e ∈ 𝒩 ∩ R_0 for the row with ρ_e|_{Z_0} = e_e.

**(c) Δ_2 under (Sep).**
- Δ_2 kills E_6.
  - For m ≥ 3: Δ_2∘τ kills P_4(c) on at most five distinct T-nodes, so Δ_2|_T = 0.
  - For m = 2: Σ_{T_g}Δ_2τ^j = 0 for j = 1, 2 on each node group (from τ^j and cτ^j), and Σ_TΔ_2τ³ = 0. The groups have sizes (2,2) or (3,2) with distinct nonzero τ-values, so Δ_2|_T = 0.
- Hence Δ_2 ∈ 𝒩 ∩ R_0. It lives on Z_0 ∪ J′, with at most seven node values, and kills P_6(c). So all its node sums vanish.
- D(1) gives Δ_2(11) = b_11(1 − y_1)²/2 ≠ 0. So a stage e ∈ Z_0 sits at node y_1 with Δ_2(e) ≠ 0.
- If stage 10 has zero weight, deletion gives a_{11,10} ≠ 0, and Δ_2(10) = −b_11 a_{11,10}(1 − y_1) ≠ 0. So 10 ∉ T, and c_10 is a weighted node other than 1.

**(d) dim span(Δ_2, cΔ_2, Δ_2A) ≥ 2 under (Sep).**
- If Δ_2 meets two node values, cΔ_2 is independent of Δ_2.
- Otherwise Δ_2 lives on stages at node y_1. Suppose Δ_2A = βΔ_2. The entry at stage 11 gives β = 0.
- A weighted stage 10 has Δ_2(10) = 0, so b_11a_{11,10}(1 − y_1) = b_10(1 − y_2)²/2 ≠ 0. With (c), a_{11,10} ≠ 0 in every case.
- Column 10 of Δ_2A = 0 reads Δ_2(11)a_{11,10} = 0. Contradiction. ∎

### 3.3 Theorem 55B (|T| = 4 with (Sep)) [PROOF, given 55A, (I1), (I2)]

**Step 1: ℝ^T ⊂ D_5.**
- For m = 4: τ·P_3(c) on four distinct nodes is all of ℝ^T.
- For m = 2: τ, cτ, τ², cτ² give τ and τ² on each group of two, and the two τ-values are distinct.

So every row of N_5 vanishes on T.

**Step 2: N_5 = 𝒩 ∩ R_0.**
- By 55A(d) and Theorem S with its module remark, dim D_5 ≤ 5.
- 8E gives n_5 = 6 − dim D_5 + π_5.
  - If dim D_5 = 4, then D_5 = ℝ^T, π_5 = 0 and n_5 = 2.
  - If dim D_5 = 5, then n_5 = 1 + π_5 ≥ 2 forces π_5 = 1 and n_5 = 2.
- So N_5 = span(Δ_2, cΔ_2, Δ_2A). These rows vanish at stage 12 and on T, so N_5 ⊂ 𝒩 ∩ R_0, which also has dimension 2.

**Step 3: pairs.**
- ρ_e ∈ N_5 kills P_5(c) and lives on {e} ∪ J′, which has at most six node values. So its node sums vanish.
- ρ_e(e) = 1, so c_e = y_w for some w ∈ J′, and ρ_e = e_e − e_w. In particular c_e ≠ 1.
- The same holds for e′. Write ε_1 = e_e − e_w and ε_2 = e_e′ − e_w′.
- E_5 = Ann(N_5) is the algebra of vectors that agree on the pairs.

**Step 4: N_6 = ℝΔ_2.**
- E_5 is closed under products, so E_6 = E_5 + A(E_5) and N_6 = {ρ ∈ N_5 : ρA ∈ N_5}.
- Suppose N_6 = N_5. Then rows in one class differ by an element of N_5, so they have equal sums over every class.
- The quotient method by classes is explicit when the classes are ordered by their smallest member. It has 10 stages and order 9, against Butcher. This is Lemma 43.3's argument.
- Since Δ_2 ∈ N_6, N_6 = ℝΔ_2.

**Step 5: shapes.** By 55A(c), 11 ∈ {w, w′}; say w = 11. Put λ_1 = −Δ_2(11) ≠ 0 and Δ_2 = λ_1ε_1 + λ_2ε_2. Then

  (★) λ_1(a_e − a_11) + λ_2(a_e′ − a_w′) = Δ_2A ∈ N_5, with (Δ_2A)(11) = 0 and (Δ_2A)(10) = Δ_2(11)·a_{11,10}.

- *Case w′ ≠ 11.* The entry at 11 gives Δ_2A = βε_2.
  - 10 = e: then (Δ_2A)(10) ≠ 0 by deletion, but ε_2(e) = 0. Impossible.
  - 10 weighted and 10 ≠ w′: Δ_2(10) = 0 forces a_{11,10} ≠ 0, so (Δ_2A)(10) ≠ 0 = βε_2(10). Impossible.
  - Left: 10 = e′, which is **(S-a)** with β ≠ 0 ≠ λ_2; or 10 = w′, which is **(S-b)**.
- *Case w′ = 11.* Δ_2A = β(e_e − e_e′). A weighted stage 10 is impossible as before, so 10 ∈ {e, e′}: **(S-c)**.

**Step 6: second node.**
- If k_2 lies in no pair, Δ_2(k_2) = Δ_3(k_2) = 0, because both rows lie in N_5.
- The column identity at k_2 for φ = (t − 1)(t − y_1) has no point term, so ∫_{y_2}^1 (t − 1)(t − y_1) dt = 0.
- That integral equals (1 − y_2)²(2(1 − y_2) − 3(1 − y_1))/6, hence y_2 = (3y_1 − 1)/2.
- k_2 is unpaired in (S-c), and in (S-a) when w ≠ k_2.
- With (Qd), which is three linear equations on the coefficients of Π_4, the eliminant in y_1 has degree at most 6 after removing y_1 − 1. Script BG lists the node sets. ∎

**Remarks.**
- These are the shapes of Proposition 43C (z = 4), with one member of each pair carrying zero weight.
- In (S-c), Δ_3 − (1 + y_1)Δ_2 = −(b_11(1 − y_1)³/6)·ε_1 **[PROOF]**: the left side lies in N_5, vanishes at stage 10 by column 10, and equals b_11(1 − y_1)³/6 at stage 11.
- In (S-a) with w = 1, stage 10 would be a copy of stage 1 on E_5, with c_10 = 0. I have not excluded it.

### 3.4 Proposition 55C (|T| = 5 with (Sep)) [PROOF]

- Z_0 = {e}, and 𝒩 ∩ R_0 = ℝρ_e contains Δ_2. By 55A(c), ρ_e = ε := e_e − e_11 and Δ_2 = λε.
- So ε ∈ N_6: rows e and 11 agree on E_6.
- k := a_11 − a_e is nonzero (no equal rows) and lies in N_5 ∩ 𝒩. It is independent of ε, since k(11) = 0.
- D_5 ∩ ℝ^T has dimension at least 4: it contains τP_3(c) for m = 5, and τ_a, τ_b, τ_a², τ_b² for m = 2.
- The count of Step 2 gives n_5 = 2, so N_5 = span(ε, k).
- For m = 5: k|_T = κ/(τΠ_T′) with κ ≠ 0. Otherwise k ∈ 𝒩 ∩ R_0 = ℝε, which forces k = 0. So 𝒩 = span(ε, k, ck).
- If stage 10 has zero weight, then 10 = e and a_{11,10} = (1 − y_1)/2. ∎

This is session 46's merged form for (W5-a), with the weight of the copy set to zero. Session 47's closure used seven weighted stages, so it does not transfer as it stands **[CONJECTURE: a column argument of the same kind closes it]**.

### 3.5 What is left in this sub-leaf

- (S-a), (S-b), (S-c): rigid, with no count.
- |T| = 5 with (Sep): the single twin.
- (X6): (Sep) fails. Then e_t − e_t′ ∈ 𝒩 for two T-stages. This occurs only for m = 3 with |T| = 4; for m ∈ {3, 4} with |T| = 5; or for m = 2 with |T| = 5 and a repeated τ-value on the triple.

## 4. Computations to run

### Script BG

**Purpose.**
1. Check the identities used in 3.2–3.4.
2. List the weighted node sets allowed by (Qd) together with y_2 = (3y_1 − 1)/2 (Theorem 55B, Step 6).

```python
import sympy as sp
import mpmath as mp

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, y1, y2, e1, e2, e3, e4 = sp.symbols('t y1 y2 e1 e2 e3 e4')
R = sp.Rational

# ---- 1. identities of 3.2-3.4
s1, s2 = 1 - y1, 1 - y2
I2 = sp.integrate((t-1)*(t-y1), (t, y2, 1))
check('int_{y2}^1 (t-1)(t-y1) = (1-y2)^2 (2(1-y2) - 3(1-y1))/6',
      sp.expand(I2 - s2**2*(2*s2 - 3*s1)/6) == 0)
I1 = sp.integrate((t-1)*(t-y1), (t, y1, 1))
check('int_{y1}^1 (t-1)(t-y1) = -(1-y1)^3/6', sp.expand(I1 + s1**3/6) == 0)
check('Delta_2(11)/b_11 = (1-y1)^2/2',
      sp.expand((1-y1) - (1-y1**2)/2 - (1-y1)**2/2) == 0)
check('Delta_3(11)/b_11 = (1-y1)^2 (2+y1)/3',
      sp.expand((1-y1) - (1-y1**3)/3 - (1-y1)**2*(2+y1)/3) == 0)
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
check('kappa_4: int K t^k = delta_{k0} (k <= 4), K(1) = 5',
      [sp.integrate(K*t**k, (t, 0, 1)) for k in range(5)] == [1, 0, 0, 0, 0]
      and K.subs(t, 1) == 5)
check('int K t^5 != 0', sp.integrate(K*t**5, (t, 0, 1)) != 0)

# ---- 2. (Qd) and the second-node relation
Pi4 = t**4 - e1*t**3 + e2*t**2 - e3*t + e4
eqs = [sp.integrate(t*(1-t)*t**j*Pi4, (t, 0, 1)) for j in range(3)]
sol = sp.solve(eqs, [e2, e3, e4], dict=True)
check('(Qd) leaves a one-parameter family of quartics', len(sol) == 1)
Pi = sp.expand(Pi4.subs(sol[0]))
PA = sp.Poly(Pi, e1)
check('the family is linear in e1', PA.degree() == 1)
Bc, A0 = PA.all_coeffs()                       # Pi = Bc*e1 + A0
ev = lambda ex, v: sp.expand(ex.subs(t, v))
yy = (3*y1 - 1)/2
det = sp.expand(ev(A0, y1)*ev(Bc, yy) - ev(A0, yy)*ev(Bc, y1))
qpoly, rem = sp.div(sp.Poly(det, y1), sp.Poly(y1 - 1, y1))
check('(y1 - 1) divides the eliminant', rem.is_zero)
print('eliminant/(y1-1) =', sp.factor(qpoly.as_expr()), flush=True)
print('degree:', qpoly.degree(), flush=True)

mp.mp.dps = 50
roots = sp.real_roots(qpoly)
print('number of real roots y1:', len(roots), flush=True)
admissible = 0
seen = []
for r in roots:
    rv = mp.mpf(sp.N(r, 50))
    if any(abs(rv - s) < mp.mpf(10)**(-30) for s in seen):
        continue
    seen.append(rv)
    Bv = mp.mpf(sp.N(ev(Bc, r), 50)); Av = mp.mpf(sp.N(ev(A0, r), 50))
    if abs(Bv) < mp.mpf(10)**(-30):
        print('y1 =', mp.nstr(rv, 20), ': degenerate (coefficient of e1 vanishes)', flush=True)
        continue
    e1v = -Av/Bv
    coeffs = [mp.mpf(sp.N(c, 50)) for c in sp.Poly(Pi.subs(e1, sp.Float(str(e1v), 50)), t).all_coeffs()]
    rts = mp.polyroots(coeffs, maxsteps=500, extraprec=400)
    y2v = (3*rv - 1)/2
    hit1 = min(abs(z - rv) for z in rts); hit2 = min(abs(z - y2v) for z in rts)
    check('y1 = %s: y1 and (3y1-1)/2 are roots of Pi_4' % mp.nstr(rv, 12),
          hit1 < mp.mpf(10)**(-25) and hit2 < mp.mpf(10)**(-25))
    real = all(abs(mp.im(z)) < mp.mpf(10)**(-25) for z in rts)
    nodes = [mp.mpf(0)] + sorted(mp.re(z) for z in rts) + [mp.mpf(1)]
    sep = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
    print('  interior nodes:', [mp.nstr(z, 20) for z in rts], flush=True)
    if not real or sep < mp.mpf(10)**(-20):
        print('  NOT admissible (complex or coinciding nodes)', flush=True)
        continue
    V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
    for k in range(6):
        rhs[k] = mp.mpf(1)/(k + 1)
        for j in range(6):
            V[k, j] = nodes[j]**k
    w = mp.lu_solve(V, rhs)
    err = max(abs(sum(w[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1))
              for k in (6, 7, 8))
    check('  rule on these six nodes is exact to degree 8', err < mp.mpf(10)**(-25))
    print('  nodes  :', [mp.nstr(z, 15) for z in nodes], flush=True)
    print('  weights:', [mp.nstr(w[j], 15) for j in range(6)], flush=True)
    if min(abs(w[j]) for j in range(6)) > mp.mpf(10)**(-20):
        admissible += 1
        print('  ADMISSIBLE: y1 = %s, y2 = %s' % (mp.nstr(rv, 20), mp.nstr(y2v, 20)), flush=True)
    else:
        print('  NOT admissible (a zero weight)', flush=True)
print('RESULT: %d admissible node sets with y2 = (3 y1 - 1)/2' % admissible, flush=True)
print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** Every line is PASS and the script ends with ALL PASS. That confirms the identities of 3.2–3.4 and that (Qd) is a one-parameter linear family.

**Decision content.** The RESULT line is data for session 56.
- If it reports 0 admissible sets, shapes (S-c) and (S-a) with w ≠ k_2 are empty.
- Otherwise each listed set fixes all six weighted nodes and weights in those shapes. The next test is the column identity at k_3 and the rows.

**Refuting outcomes.**
- A FAIL in an identity line: an error in 55A(c) or in Step 6.
- A FAIL in "one-parameter family" or "linear in e1": my reading of (Qd) is wrong.

**Expected running time.** A few seconds.


---

<!-- session 56, 2026-12-11 11:14, 16 min -->

## 1. STATE

**Headline.** Nothing was run.
- **E, leaf L-W4, z = 6, b_1 ≠ 0, Z = T ⊔ Z_0 with Z_0 ≠ ∅, |T| = 4 with (Sep): empty, by hand proof (Theorem 56B).** All three shapes (S-a), (S-b), (S-c) of Theorem 55B fall to one argument. Script BG's node list is no longer needed for this sub-leaf.
- **New tool: folding (Theorem 56A).** When stages fall into classes that agree on E_5, summing the column identity over each class gives a column identity for the quotient by classes. In that identity 𝒩 is replaced by its fold. If the fold of 𝒩 is one-dimensional, the two top classes give a contradiction through three functionals on cubics (Lemma 56.1).
- **|T| = 5 with (Sep), m = 5:** the folded system is written down, and stages 9 and 10 are shown to lie off T (Proposition 56C). Not closed.
- Check: session 55's 55A and 55B Steps 1–3, on which this rests, are re-derived with no error.

**Master table** (12 stages, order 9, D(1) unless said).

| Row | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, also without D(1) | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty except (X1-67) at two pairs; each pair is one exact test | 34A–42A; AN, BC; 54A; BF pending |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0; z = 6 with b_1 ≠ 0 and T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 4, (Sep) | **empty: proof** | 55A, 55B Steps 1–3, 56A, 56B |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 5, (Sep) | open: single twin {e, 11}; folded system (56C) | 55C, 56C |
| L-W4, z = 6, b_1 ≠ 0, (X6) | open | — |
| L-W4, b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; only Theorem D's row is empty | 30F, 31D, 49.1 |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.** Notation: 𝒬 = cubics vanishing at 1; δ_w and I_y(φ) = ∫_y^1 φ are functionals on 𝒬; ℓ(φ) = coefficient of t³; 𝒩 = rows of N_4 vanishing at stage 12.
- **Session 55 [CHECKED]:** 55A (a)–(d) and 55B Steps 1–3. Steps 5 and 6 are superseded.
- **Lemma 56.1 [PROOF].** For w ≠ y, both ≠ 1, the functionals δ_w, I_w, I_y are independent on 𝒬; so are δ_w, I_w, ℓ.
- **Theorem 56A (folding) [PROOF; D(1) and order 9 only].** Take a partition of the stages 1..11 into equal-node classes such that every weighted row differs from the row of its class minimum by an element of 𝒩. Then the class sums of Δ_φ satisfy an explicit, triangular column identity (3.3). If the fold of 𝒩 is ℝθ̂, then for every class K
  - (R_K): Σ_{L>K} β_L â_{LK} δ_{c_L} − β_K I_{c_K} = θ̂_K Ψ on 𝒬, with one functional Ψ independent of K.
- **Theorem 56B [PROOF, given 55A, 55B Steps 1–3].** L-W4, z = 6, b_1 ≠ 0, |T| = 4, (Sep): empty.
- **Hand cross-check [PROOF].** In (S-c) with e = 8, a direct computation without folding gives a_{11,8} + a_{11,10} = 5(1 − y_1)/6 from the columns and 4(1 − y_1)/3 from the rows.
- **Remark [PROOF, given 43A, 43.2].** The same argument closes the main case of z = 4 (44A's leaf) independently.
- **Proposition 56C [PROOF, given 55C].** For |T| = 5, m = 5: F_K = k̂_K(Ψ_1 + c_K ϑ_0 ℓ) for every class K; stages 9 and 10 are off T; ϑ_0 ≠ 0 and k̂_9 ≠ 0.

**Where 12 stages is used.** In dim 𝒩 = 3. With |Z_0| = 2 pair differences inside 𝒩, the fold is one-dimensional. At 13 stages dim 𝒩 = 4 and the fold has dimension at least 2, so nothing is forced.

**Resting on.** Hand proofs. Cited and not rebuilt: 13A, the structure of D_4 for m = 2 and m ≥ 3 (13C, 21, 22A), Theorem S with its module remark, 8E, Fang's Lemma 6, Butcher's bound. Script BH checks Lemma 56.1, the cross-check constants, and the folding algebra on synthetic exact data. It decides nothing: the proof is by hand.

**Agenda.**
- R, A, B, C, D: settled.
- D2: unchanged; Script BF pending.
- E: in progress. Open: z = 6 with Z_0 ≠ ∅ for |T| = 5 and for (X6); L-W4 with b_1 = 0; L-α3Z; L-L2; L-K; L-M1m3.
- F, H: open, not started in this run.
- G: stands as session 52 + 53 + this table.

**Plan** (about 15 sessions after this one).
- 57: |T| = 5 from 56C, then (X6).
- 58–59: L-W4 with b_1 = 0. Folding applies wherever N_5 is made of pair differences.
- 60–61: L-α3Z. 62: L-L2, L-K, L-M1m3.
- 63–65: F. 66–67: H. 68: G.
- 69–71: buffer, D2 follow-up, final G.

**Where session 57 should start.** |T| = 5, m = 5, from 56C.
1. Stages 10 and 9 are off T with nodes w_1 ≠ w_2 (each is k_2, k_3 or e). (R_10) and (R_9) express Ψ_1 and ϑ_0ℓ through δ_{w_1}, I_{w_1}, I_{w_2}.
2. On (t − 1)P_1 every F_K equals k̂_K·G, with G(t − 1) = b_11(1 − y_1).
3. Stage 8 in T fixes c_8 by one equation. Stage 8 off T gives a relation among δ_{w_1}, δ_{w_2}, I_{w_1}, I_{w_2}, I_{w_3}.
4. Then the T-columns: k̂_t = κ/(τ_t Π_T′(c_t)), and each T-column with exactly two off-T classes above it gives a node equation.
5. Target: a finite node system, as in 46–47.
6. For m = 2 with |T| = 5, the fold is span(k̂, θ̂²), with k vanishing on the τ-pair.

```json
{"session": 56, "item": "E",
 "verdict": "Leaf L-W4, z = 6, b_1 != 0, zero-weight stages Z_0 off T = supp tau, |T| = 4 with (Sep): empty by hand proof (Theorem 56B); all three shapes (S-a),(S-b),(S-c) of 55B fall together and Script BG's node list is no longer needed. Tool (Theorem 56A, folding): if stages fall into equal-node classes whose weighted rows agree modulo N_4^0, the class sums of the column identity Delta_phi give a triangular identity for the quotient, with N_4^0 replaced by its fold; here the fold is one-dimensional, so the two top classes give beta_K I_{c_K} in span(delta, I) at another node, impossible since delta_w, I_w, I_y are independent on cubics vanishing at 1 (Lemma 56.1). Independent hand cross-check in (S-c), e = 8: 5/6 against 4/3. Same argument re-proves the main case of z = 4. |T| = 5, m = 5: folded system written, stages 9 and 10 off T (56C), not closed. (X6) open. Nothing run.",
 "status": {"R": "settled: 53A stands; 54A, 55A, 55B Steps 1-3 checked", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: L-W4 z = 6, b_1 != 0, Z_0 nonempty: |T| = 4 (Sep) empty (56B); |T| = 5 (Sep) framed with folded system (56C); (X6) open; open also L-W4 with b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "open: 30F, 31D, 49.1", "G": "stands (session 52 + 53 + this table); reissue in session 68", "H": "open"},
 "next": "E: L-W4 z = 6, |T| = 5 with (Sep) from the folded system of 56C (stage 8, then the T-columns), then (X6)",
 "all_settled": false}
```

## 2. Check of the previous session

Setting: L-W4, z = 6, b_1 ≠ 0, Z = T ⊔ Z_0, Z_0 ≠ ∅.

**55A(b) [CHECKED].**
- E_4 = P_4(c) ⊕ D_4 has dimension 8, since π_4 = 0. So dim N_4 = 4. κ_4(12) = 5b_12 ≠ 0, so dim 𝒩 = 3.
- R_0 lives on 6 + |Z_0| stages with at least six node values, so dim R_0 = 1 + |Z_0|. Its members vanishing on Z_0 form ℝκ_4, which is not in 𝒩.
- Hence 𝒩 ∩ R_0 ≅ ℝ^{Z_0}. Restriction to T maps 𝒩/(𝒩 ∩ R_0) into Ann_T(D_4), and the dimensions agree. ✓

**55A(c) [CHECKED].**
- For m = 4: τc^k ∈ E_6 for k ≤ 4, on four distinct T-nodes, so Δ_2|_T = 0.
- For m = 2: τ, cτ, τ², cτ² give Σ_g Δ_2τ = Σ_g Δ_2τ² = 0 on each group of two with distinct nonzero τ.
- Then Δ_2 lives on Z_0 ∪ J′, with at most seven node values, and kills P_6(c). So its node sums vanish. Δ_2(11) = b_11(1 − y_1)²/2 ≠ 0. ✓

**55B Steps 1–3 [CHECKED].**
- ℝ^T ⊂ D_5.
- n_5 = 6 − dim D_5 + π_5 = 2 in both cases. This uses dim D_5 ≤ 5 (Theorem S with its module remark) and 55A(d).
- N_5 = 𝒩 ∩ R_0.
- Each ρ_e kills P_5(c) on at most six node values, so ρ_e = e_e − e_w with w ∈ J′.
- Consequences used below: 𝒩 = span(ε_1, ε_2, θ̃), where θ̃ vanishes on Z_0 and θ̃|_T = θ. Stages in a pair agree on E_5, so their rows differ by an element of 𝒩.
- θ has full support on T:
  - for m = 4, θ_t ∝ 1/(τ_t Π_T′(c_t));
  - for m = 2, θ = (α/τ_1, −α/τ_2, β/τ_3, −β/τ_4) with α(τ_1 − τ_2) + β(τ_3 − τ_4) = 0, so α and β are both nonzero.

**Steps 4–6.** Not used below. Step 6's relation y_2 = (3y_1 − 1)/2 in (S-c) is re-derived in 3.5. I found no error. Session 55 left "(S-a) with w = 1" open; 56B covers it.

## 3. Work

### 3.1 Notation

- 12 stages, order 9, D(1), c_12 = 1.
- For φ ∈ 𝒬 the row Δ_φ = (b∘φ(c))A − b∘Φ(c), with Φ = ∫_t^1 φ, lies in 𝒩. Its entry at column j is

  Δ_φ(j) = Σ_{t>j} b_t φ(c_t) a_tj − b_j I_{c_j}(φ).

  Stage 12 contributes nothing, because φ(1) = 0.
- A *partition* is a partition of the stages 1..11 into classes of equal node.
- For a class K: r(K) = min K, β_K = Σ_{j∈K} b_j, c_K is its node, and K < L means r(K) < r(L).
- The *fold* of a row ρ is ρ̂(K) = Σ_{j∈K} ρ(j).
- â_{LK} = Σ_{j∈K} a_{r(L),j}. It is zero unless K < L.

### 3.2 Lemma 56.1 (three functionals) [PROOF]

Let w ≠ 1, y ≠ 1, W = 1 − w, Y = 1 − y.

- Put φ_a = (t − 1)(t − w) and φ_b = tφ_a. Both are killed by δ_w. With t = 1 − x, φ_a = x² − Wx, and:
  - I_y(φ_a) = Y²(2Y − 3W)/6;
  - I_y(φ_b) = Y²(2Y − 3W)/6 − Y³(3Y − 4W)/12;
  - I_w(φ_a) = −W³/6;
  - I_w(φ_b) = −W³/6 + W⁴/12.
- The determinant is I_w(φ_a)I_y(φ_b) − I_w(φ_b)I_y(φ_a) = W³Y²(Y − W)²/24.
- For y ≠ w it is nonzero, so I_w and I_y are independent on ker δ_w. Since δ_w(t − 1) = −W ≠ 0, the three functionals δ_w, I_w, I_y are independent on 𝒬.
- ℓ(φ_a) = 0, ℓ(φ_b) = 1 and I_w(φ_a) ≠ 0. So δ_w, I_w, ℓ are independent.
- In particular I_w ∉ ℝδ_w, and I_y ≠ 0 on 𝒬. ∎

### 3.3 Theorem 56A (folding) [PROOF]

**Hypothesis (H).** For every weighted stage t ≤ 11, the row n_t := a_{r[t]} − a_t lies in 𝒩, where r[t] is the minimum of the class of t.

**Statement.** For every φ ∈ 𝒬 and every class K,

  Δ̂_φ(K) = Σ_{L>K} β_L φ(c_L) â_{LK} − β_K I_{c_K}(φ) − Σ_t b_t φ(c_t) n̂_t(K).

If the fold of 𝒩 is ℝθ̂, write n̂_t = W_t θ̂ and Δ̂_φ = ϑ(φ)θ̂. Then

  (R_K): F_K := Σ_{L>K} β_L â_{LK} δ_{c_L} − β_K I_{c_K} = θ̂_K Ψ on 𝒬, with Ψ = ϑ + Σ_t b_t W_t δ_{c_t}.

**Proof.**
- Sum the column formula over j ∈ K: Δ̂_φ(K) = Σ_t b_t φ(c_t) Σ_{j∈K} a_tj − β_K I_{c_K}(φ).
- Replace a_t by a_{r[t]} − n_t. The stages of a class share a node, so the first part is Σ_L β_L φ(c_L) â_{LK}.
- â_{LK} involves a_{r(L),j} with j ≥ r(K). It vanishes unless r(K) < r(L). ∎

Zero-weight rows never enter, so (H) asks nothing of them. The identity is that of an explicit quotient "method" on the classes with weights β.

### 3.4 Theorem 56B [PROOF, given 55A, 55B Steps 1–3, (I1)]

**Statement.** There is no 12-stage method of order 9 with D(1), M = 0, m ≥ 2, z = 6, b_1 ≠ 0, Z = T ⊔ Z_0, |T| = 4 and (Sep).

**Proof.**

*Classes.* Z_0 = {e, e′}, with ε_1 = e_e − e_w, ε_2 = e_e′ − e_w′, and w, w′ ∈ J′.
- Take the classes generated by the pairs: {e, w} and {e′, w′}, or the triple {e, e′, w} if w = w′. All other stages are singletons.
- (H) holds, because paired stages agree on E_5 ⊇ A·E_4.
- The fold kills ε_1 and ε_2. So the fold of 𝒩 is ℝθ̂, and θ̂ ≠ 0 because θ̂ = θ on T.

*The classes with minimum ≥ 2.*
- Four *T-classes*: singletons with β = 0 and θ̂ = θ_t ≠ 0.
- Four *off-T classes*: those containing k_4, k_3, k_2, 11. Each has exactly one weighted stage, so β ≠ 0. Their nodes y_4, y_3, y_2, y_1 are distinct and differ from 1 (55A(a)).
- Every stage of Z_0 lies in a pair, so there are no others.

Let K_1 > K_2 be the two classes with the largest minima. (R_{K_1}) reads −β_1 I_{c_1} = θ̂_1 Ψ.

*Case 1: K_1 is a T-class.*
- Then Ψ = 0.
- Let K be the highest off-T class. Every class above it is a T-class, so (R_K) reads β_K I_{c_K} = 0. This contradicts Lemma 56.1.

*Case 2: K_1 is an off-T class.*
- Then θ̂_1 ≠ 0 and Ψ = −(β_1/θ̂_1) I_{c_1}. (R_{K_2}) reads

  β_1 â_{12} δ_{c_1} − β_2 I_{c_2} + (θ̂_2 β_1/θ̂_1) I_{c_1} = 0.

- If K_2 is a T-class: β_2 = 0 and θ̂_2 ≠ 0, so I_{c_1} ∈ ℝδ_{c_1}. This contradicts Lemma 56.1.
- If K_2 is an off-T class: c_2 ≠ c_1, and Lemma 56.1 forces β_2 = 0. Contradiction. ∎

The proof does not use Steps 4–6 of 55B, the shapes, or the second-node relation. (X6) is outside its reach: there N_5 = 𝒩 ∩ R_0 is not available.

### 3.5 Independent cross-check in (S-c), e = 8 [PROOF]

This derivation does not use folding. Shape (S-c): Z_0 = {e, 10} at node y_1, ε_1 = e_e − e_11, ε_2 = e_10 − e_11. Write Δ_φ = αε_1 + βε_2 + ϑθ̃ and s = 1 − y_1.

**The form of ϑ.** Δ_2 and Δ_3 lie in N_5, so ϑ = ϑ_0ℓ.

**Stage 9 is k_2.**
- If e = 9: columns 9, 10, 11 give b_11 I_{y_1} + θ̃_11 ϑ ∈ ℝδ_{y_1}. This fails on (t − 1)(t − y_1).
- So stage 9 is k_2 or lies in T. Wherever k_2 sits, column k_2 reads b_11 a_{11,k_2} δ_{y_1} − b_{k_2} I_{y_2} = θ̃_{k_2} ϑ_0 ℓ, and Lemma 56.1 forces ϑ_0 ≠ 0.
- If 9 ∈ T: column 9 gives θ_9 ϑ_0 ℓ ∈ ℝδ_{y_1}, which is false. So k_2 = 9.

**Column 9.** b_11 a_{11,9} δ_{y_1} − b_9 I_{y_2} = θ̃_9 ϑ_0 ℓ. It gives:
- y_2 = (3y_1 − 1)/2;
- a_{11,9} = 9b_9 s/(8b_11);
- θ̃_9 ϑ_0 = −b_9 I_{y_2}(t(t − 1)(t − y_1)) = 9b_9 s⁴/64.

**Columns 8, 10, 11, with e = 8.** b_9 a_98 δ_{y_2} + b_11(a_{11,8} + a_{11,10}) δ_{y_1} = b_11 I_{y_1} + θ̃_11 ϑ_0 ℓ.
- On (t − 1)(t − y_2): I_{y_1} = −5s³/12 and δ_{y_1} = −s²/2, so a_{11,8} + a_{11,10} = 5s/6.
- On (t − 1)(t − y_1)(t − y_2): I_{y_1} = −s⁴/6, so θ̃_11 ϑ_0 = b_11 s⁴/6.

**Rows.** a_8 − a_11 ∈ 𝒩 equals Xε_1 + Yε_2 + Wθ̃.
- Its entries at 8, 10, 9, 11 are −a_{11,8} = X, −a_{11,10} = Y, −a_{11,9} = Wθ̃_9, and 0 = −X − Y + Wθ̃_11.
- So a_{11,8} + a_{11,10} = a_{11,9} θ̃_11/θ̃_9 = (9b_9 s/(8b_11))·(64b_11/(54b_9)) = 4s/3.

5/6 ≠ 4/3. This agrees with θ̃_9·(R_8) − θ̃_11·(R_9) of 3.4. ∎

### 3.6 Remark: z = 4 again [PROOF, given 43A and Lemma 43.2 as stated in session 43's STATE]

In the main case of z = 4:
- 𝒩 = R ⊕ ℝθ̃, and R is the space of zero-sum rows on the groups.
- Stages of a group agree on E_5.
- The four groups off node 0 have distinct nodes ≠ 1 and nonzero total weight.

So the hypotheses used in 3.4 hold with classes = groups, and the proof of 56B applies word for word. This is consistent with 44A, whose proof I cannot see. The residual (X) of 43.1 is not covered here.

### 3.7 Proposition 56C (|T| = 5, m = 5) [PROOF, given 55C]

**Data from 55C.** Z_0 = {e}, c_e = y_1, ε = e_e − e_11, Δ_2 = λε, k = a_11 − a_e ∈ N_5, 𝒩 = span(ε, k, ck), and k_t = κ/(τ_t Π_T′(c_t)) ≠ 0 on T.

**Folded system.**
- Classes: {e, 11} and singletons. (H) holds with n_11 = −k.
- The fold of 𝒩 is span(k̂, c∘k̂), with k̂_e = a_{11,e} and k̂_j = k(j) otherwise.
- Write Δ_φ = αε + ϑ_1 k + ϑ_2 ck. Theorem 56A gives, for every class K (stages 1..10, with e standing for {e, 11} and β_e = b_11):

  (R_K): F_K = k̂_K (Ψ_1 + c_K Ψ_2), with Ψ_1 = ϑ_1 − b_11 δ_{y_1} and Ψ_2 = ϑ_2.

- Δ_2 and Δ_3 lie in N_5 = span(ε, k), so Ψ_2 = ϑ_0ℓ.
- On (t − 1)P_1: F_K = k̂_K G, with G(t − 1) = b_11(1 − y_1).

**Stage 10.** By 55A(c) it is off T, so β_10 ≠ 0. Let w_1 be its node. (R_10) reads −β_10 I_{w_1} = k̂_10(Ψ_1 + w_1ϑ_0ℓ). So k̂_10 ≠ 0.

**Stage 9 is off T.**
- If 9 ∈ T, (R_9) reads β_10 â_{10,9} δ_{w_1} + (k̂_9β_10/k̂_10) I_{w_1} − k̂_9(c_9 − w_1)ϑ_0ℓ = 0.
- By Lemma 56.1 (δ_w, I_w, ℓ independent), k̂_9 = 0. This contradicts k ≠ 0 on T.

**Stage 9 with node w_2 ≠ w_1.** (R_9) reads

  β_9 I_{w_2} = β_10 â_{10,9} δ_{w_1} + (k̂_9β_10/k̂_10) I_{w_1} − k̂_9(w_2 − w_1)ϑ_0ℓ.

Since β_9 ≠ 0, Lemma 56.1 gives k̂_9 ≠ 0 and ϑ_0 ≠ 0. ∎

So T ⊂ {2, …, 8}, and exactly two of the stages 5..8 are off T. I give no count yet.

### 3.8 What is left in "z = 6, b_1 ≠ 0, Z_0 ≠ ∅"

- |T| = 5 with (Sep): m = 5 from 56C; m = 2 with τ-groups (3, 2).
- (X6): two T-stages with equal node and equal τ.

## 4. Computations to run

### Script BH

**Purpose.**
1. Lemma 56.1: both determinants, symbolically.
2. The constants of 3.5: 9/8, 9/64, 5/6, 1/6, and the gap 5/6 − 4/3 = −1/2.
3. The folding identity of Theorem 56A on synthetic exact rational data, in the three shapes and in a z = 4-like pattern. The data satisfy (H) by construction and satisfy no order condition. The check is of the algebra only.

```python
import sympy as sp
import random
from fractions import Fraction as Fr

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, w, y, y1, b9, b11 = sp.symbols('t w y y1 b9 b11')
basis = [(t - 1)*t**k for k in range(3)]
dl = lambda f, a: sp.expand(sp.expand(f).subs(t, a))
In = lambda f, a: sp.expand(sp.integrate(sp.expand(f), (t, a, 1)))
lead = lambda f: sp.Poly(sp.expand(f), t).coeff_monomial(t**3)

# ---- 1. Lemma 56.1
M = sp.Matrix([[dl(f, w) for f in basis], [In(f, w) for f in basis], [In(f, y) for f in basis]])
det = sp.factor(M.det())
print('det(delta_w, I_w, I_y) on Q =', det, flush=True)
r1 = sp.cancel(det/((1 - w)**4*(1 - y)**2*(y - w)**2))
check('det = const*(1-w)^4 (1-y)^2 (y-w)^2, const != 0', r1.is_number and r1 != 0)
M2 = sp.Matrix([[dl(f, w) for f in basis], [In(f, w) for f in basis], [lead(f) for f in basis]])
d2 = sp.factor(M2.det())
r2 = sp.cancel(d2/(1 - w)**4)
check('det(delta_w, I_w, lead) = const*(1-w)^4, const != 0', r2.is_number and r2 != 0)
fa = (t - 1)*(t - w)
check('I_w((t-1)(t-w)) = -(1-w)^3/6', sp.expand(In(fa, w) + (1 - w)**3/6) == 0)
check('I_y(t-1) = -(1-y)^2/2', sp.expand(In(t - 1, y) + (1 - y)**2/2) == 0)

# ---- 2. constants of 3.5 (shape (S-c), e = 8)
A9, S, C, Th9, Th11 = sp.symbols('A9 S C Th9 Th11')
y2 = (3*y1 - 1)/2
s1 = 1 - y1
eq9 = [sp.expand(b11*A9*dl(f, y1) - b9*In(f, y2) - Th9*lead(f)) for f in basis]
sol9 = sp.solve(eq9, [A9, Th9], dict=True)
check('column 9 is solvable when y2 = (3 y1 - 1)/2', len(sol9) == 1)
eq8 = [sp.expand(b9*C*dl(f, y2) + b11*S*dl(f, y1) - b11*In(f, y1) - Th11*lead(f)) for f in basis]
sol8 = sp.solve(eq8, [C, S, Th11], dict=True)
check('columns 8+10+11 are solvable', len(sol8) == 1)
if len(sol9) == 1 and len(sol8) == 1:
    a9, th9 = sol9[0][A9], sol9[0][Th9]
    s_, th11 = sol8[0][S], sol8[0][Th11]
    check('a_{11,9} = 9 b9 (1-y1)/(8 b11)', sp.simplify(a9 - 9*b9*s1/(8*b11)) == 0)
    check('theta_9 vartheta_0 = 9 b9 (1-y1)^4/64', sp.simplify(th9 - 9*b9*s1**4/64) == 0)
    check('a_{11,8}+a_{11,10} = 5(1-y1)/6 from the columns', sp.simplify(s_ - 5*s1/6) == 0)
    check('theta_11 vartheta_0 = b11 (1-y1)^4/6', sp.simplify(th11 - b11*s1**4/6) == 0)
    gap = sp.simplify(s_ - a9*th11/th9)
    print('columns minus rows =', gap, flush=True)
    check('row value is 4(1-y1)/3, gap = -(1-y1)/2 != 0', sp.simplify(gap + s1/2) == 0)

# ---- 3. folding identity on synthetic exact data
def phi(k, x):  return (x - 1)*x**k
def Iphi(k, x): return (1 - x**(k + 2))/Fr(k + 2) - (1 - x**(k + 1))/Fr(k + 1)
def rnd(rng):
    v = Fr(0)
    while v == 0:
        v = Fr(rng.randint(-9, 9), rng.randint(1, 7))
    return v

def fold_test(name, groups, T, weighted, seed):
    rng = random.Random(seed)
    cls = {i: [i] for i in range(1, 12)}
    for g in groups:
        for i in g: cls.pop(i, None)
        cls[min(g)] = sorted(g)
    mins = sorted(cls)
    mn = {i: r for r in mins for i in cls[r]}
    node, used = {}, {Fr(1)}
    for r in mins:
        v = Fr(0) if r == 1 else rnd(rng)
        while v in used: v = rnd(rng)
        used.add(v)
        for i in cls[r]: node[i] = v
    node[12] = Fr(1)
    b = {i: (rnd(rng) if i in weighted else Fr(0)) for i in range(1, 13)}
    th = {i: (rnd(rng) if (i in T or i in weighted) and i != 12 else Fr(0)) for i in range(1, 13)}
    nonmin = [i for i in range(1, 12) if mn[i] != i]
    A = {i: {j: Fr(0) for j in range(1, 13)} for i in range(1, 13)}
    Wc = {}
    for i in range(1, 13):
        if i <= 11 and mn[i] != i and i in weighted:
            r = mn[i]; Wc[i] = rnd(rng)
            n = {j: Wc[i]*th[j] for j in range(1, 13)}      # n = W*theta + pair differences
            for m_ in nonmin:
                x = -Wc[i]*th[m_] if m_ >= i else rnd(rng)
                n[m_] += x; n[mn[m_]] -= x
            for j in range(1, 13): A[i][j] = A[r][j] - n[j]  # a_t = a_min - n_t
        else:
            for j in range(1, i): A[i][j] = rnd(rng)
    check(name + ': synthetic tableau is strictly lower triangular',
          all(A[i][j] == 0 for i in range(1, 13) for j in range(i, 13)))
    beta = {r: sum(b[i] for i in cls[r]) for r in mins}
    thh = {r: sum(th[i] for i in cls[r]) for r in mins}
    good = True
    for k in range(3):
        Delta = {j: sum(b[i]*phi(k, node[i])*A[i][j] for i in range(1, 13)) - b[j]*Iphi(k, node[j])
                 for j in range(1, 12)}
        Wsum = sum(b[i]*Wc[i]*phi(k, node[i]) for i in Wc)
        for K in mins:
            lhs = sum(Delta[j] for j in cls[K])
            rhs = sum(beta[L]*phi(k, node[L])*sum(A[L][j] for j in cls[K]) for L in mins if L > K) \
                  - beta[K]*Iphi(k, node[K]) - thh[K]*Wsum
            good = good and (lhs == rhs)
    check(name + ': fold(Delta_phi)(K) equals the folded column formula, all classes, 3 cubics', good)

T4 = {2, 3, 4, 5}
for seed in (1, 2, 3):
    fold_test('(S-b) seed %d' % seed, [[6, 11], [7, 10]], T4, {1, 8, 9, 10, 11, 12}, seed)
    fold_test('(S-c) seed %d' % seed, [[8, 10, 11]], T4, {1, 6, 7, 9, 11, 12}, seed)
    fold_test('(S-a) seed %d' % seed, [[6, 11], [8, 10]], T4, {1, 7, 8, 9, 11, 12}, seed)
    fold_test('z=4-like seed %d' % seed, [[6, 11], [7, 10]], T4, {1, 6, 7, 8, 9, 10, 11, 12}, seed)

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** Every line is PASS and the script ends with ALL PASS. I expect the first determinant to be ±(1−w)⁴(1−y)²(y−w)²/24 and the second ±(1−w)⁴/6. That confirms Lemma 56.1, the constants of 3.5 and the folding algebra of Theorem 56A.

**Refuting outcomes.**
- A FAIL in part 1: Lemma 56.1 is wrong, and Theorem 56B falls with it.
- A FAIL in part 2: an arithmetic slip in 3.5. The cross-check is lost, but 56B does not depend on it.
- A FAIL in a "fold" line: the folded identity (R_K) is wrong, and 56B and 56C fall.
- A FAIL in a "lower triangular" line: a bug in the synthetic builder, not in the mathematics.

**Decision content.** None. Theorem 56B is a hand proof.

**Expected running time.** A few seconds.


---

<!-- session 57, 2026-12-11 11:30, 15 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BF, BG and BH (sessions 54 to 56) were not given to me.

- **E, leaf L-W4, z = 6, b_1 ≠ 0, Z = T ⊔ {e}, |T| = 5 on five distinct nodes (m = 5): reduced by hand to one rigid configuration and a closed test (Theorem 57A).** Script BI decides it; I do not know its outcome.
- **New tool (Lemma 57.1).** The row k = a_11 − a_e is a left eigen-row of A up to a linear factor: kA = α(c − c_10)∘k. This adds one scalar equation per column to the folded column identities of 56A, which alone left the top undetermined.
- **Stage 8 cannot be off T.** Columns 10, 9, 8 together with Lemma 57.1 give the identity 9W(W − V)(Y − V)² = 0, where W, Y, V are 1 minus the nodes of stages 10, 9, 8. This is impossible for distinct nodes.
- **So stage 8 ∈ T, stage 7 is off T, c_9 = 2c_10 − 1 and c_8 = c_9.** Everything at the top is then explicit: α = 1, k̂_9/k̂_10 = −4β_9/β_10, k̂_7 in closed form.
- **Closed test.** Three unknowns (c_10, c_7, and the node w_4 of the lowest off-T stage) satisfy the three quadrature equations (Qd), so finitely many node sets are expected. Each must then pass four further scalar tests T0 to T3 (3.7).

**Master table** (12 stages, order 9, D(1) unless said).

| Row | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, also without D(1) | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty except (X1-67) at two pairs; one exact test each | 34A–42A; AN, BC; 54A; BF pending |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5 with b_1 ≠ 0; z = 6 with b_1 ≠ 0 and T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 4, (Sep) | empty: proof | 55A, 55B, 56A, 56B |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 5, m = 5 | **one rigid configuration; closed test, Script BI** | 55C, 56C, 57A |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 2; (X6) | open | — |
| L-W4, b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; only Theorem D's row is empty | 30F, 31D, 49.1 |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.** Setting and notation are in 3.1.

- **Session 56 [CHECKED]:** Lemma 56.1 (all six integrals recomputed), the folded identity (R_K) for the pair {e, 11} re-derived from the raw column formula, Theorem 56B both cases, and Proposition 56C. No error.
- **Lemma 57.1 [PROOF, given k ∈ N_5 and 𝒩 = span(ε, k, ck) from 55C].** kA = α(c − c_10)∘k on every column.
- **Lemma 57.2 [PROOF].** On the five off-T classes 1, p_4, p_3, 9, 10: k̂_j·Q(c_j) = μ/Π_5′(c_j), with τ = Q(c) on T and Π_5 = t·∏(t − w_i).
- **Lemma 57.3 [PROOF].** For an off-T stage i ≤ 10: Σ a_it·c_t·Q(c_t) over the off-T stages t < i equals ∫_0^{c_i} tQ. For the lowest off-T stage this is ∫_0^{w_4} tQ = 0.
- **Theorem 57A [PROOF, given 55C, 56A, 56C].**
  - (a) Top two columns: q = −Y²(2Y − 3W)/W³, p = Y²(Y − W)/W², α = W/(2Y − 3W), ϑ̃ = (Y − W)W³/(4(2Y − 3W)).
  - (b) A T-stage with only the classes 9 and 10 off T above it has one forced node v*. So at most one such stage exists, and p_3 ≥ 7.
  - (c) Stage 8 off T is impossible.
  - (d) So 8 ∈ T, p_3 = 7, Y = 2W, c_8 = c_9, α = 1, q = −4, ϑ̃ = W³/4, and σk̂_7 = β_3V²(2W − V)/W³ ≠ 0.
  - (e) All of â_{10,9}, â_{10,7}, â_{9,7}, Q (up to scale), k̂_{p_4} and the three entries of column p_4 in rows 7, 9, 10 are explicit. Column p_4 then has no free unknown.
- **Count (a count, not a proof).** Four unknown nodes; equations: (Qd) 3, Y = 2W 1, tests 4. Overdetermined by four.
- **[CONJECTURE]** The test fails at every admissible node set, so this sub-leaf is empty.

**Where 12 stages is used.** Through dim 𝒩 = 3 and the data of 55C. No stored tableau has W_4 = 0, so nothing here can be calibrated at 13 stages.

**Resting on.** Hand proofs. Cited and not rebuilt: 13A; 13C (D_4 = τP_2(c) on T for m ≥ 3); 55A; 55C (Δ_2 = λε, N_5 = span(ε, k), 𝒩 = span(ε, k, ck), k ≠ 0 on T). Script BI checks the algebra of 57A symbolically and decides the closed test at 60 digits.

**Agenda.**
- R, A, B, C, D: settled.
- D2: unchanged; BF pending.
- E: in progress. Open: z = 6 with |T| = 5 and m = 2; (X6); L-W4 with b_1 = 0; L-α3Z; L-L2; L-K; L-M1m3.
- F, H: open, not started in this run.
- G: stands as session 52 + 53 + this table.

**Plan** (about 14 sessions after this one).
- 58: |T| = 5 with m = 2, then (X6).
- 59–60: L-W4 with b_1 = 0.
- 61–62: L-α3Z. 63: L-L2, L-K, L-M1m3.
- 64–66: F. 67–68: H. 69: G. 70–71: buffer and final G.

**Where session 58 should start.** |T| = 5, m = 2 (τ-groups 3 + 2).
1. Rebuild 55C's frame for m = 2: which rows span 𝒩, and whether a twin {e, 11} with k = a_11 − a_e ∈ N_5 exists. I could not see 55C's m = 2 part.
2. Lemma 57.1 holds whenever k ∈ N_5 and k_10 ≠ 0. Run columns 10, 9, 8 with it. The stage-8 identity of 3.5 used only that the fold relation at the top three classes has the form k̂_K(Ψ_1 + c_Kϑ_0ℓ).
3. For (X6): two T-stages with equal node and equal τ agree on E_4. Their difference lies in 𝒩 and kills D_4, so folding (56A) applies to that pair.

```json
{"session": 57, "item": "E",
 "verdict": "Leaf L-W4, z = 6, b_1 != 0, one zero-weight stage e off T = supp tau, |T| = 5 on five distinct nodes: reduced by hand proof to one rigid configuration with a closed test (Theorem 57A; Script BI decides, outcome unknown). Tool (Lemma 57.1): k = a_11 - a_e is a left eigen-row up to a linear factor, kA = alpha (c - c_10) k, one extra equation per column on top of the folded identities of 56A. Columns 10, 9, 8 then give 9 W (W-V)(Y-V)^2 = 0 if stage 8 is off T (W, Y, V = 1 minus the nodes of stages 10, 9, 8): impossible. So stage 8 is in T, stage 7 off T, c_9 = 2 c_10 - 1, c_8 = c_9, alpha = 1, and Q (tau = Q(c) on T), the top entries and column p_4 are explicit. Test: (Qd) plus Y = 2W give finitely many node sets, each must pass four scalar tests. Session 56 checked, no error. |T| = 5 with m = 2 and (X6) open. Nothing run.",
 "status": {"R": "settled: 53A stands; 54A, 55A, 55B, 56A-C checked", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: L-W4 z = 6, b_1 != 0, Z_0 nonempty: |T| = 4 (Sep) empty (56B); |T| = 5, m = 5 reduced to closed test (57A, Script BI); |T| = 5 with m = 2 and (X6) open; open also L-W4 with b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "open: 30F, 31D, 49.1", "G": "stands (session 52 + 53 + this table); reissue in session 69", "H": "open"},
 "next": "E: L-W4 z = 6, |T| = 5 with m = 2 (rebuild the frame, then columns 10, 9, 8 with Lemma 57.1), then (X6)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 56.1 [CHECKED].** With x = 1 − t, φ_a = x² − Wx and φ_b = (1 − x)φ_a, I recomputed:
- I_y(φ_a) = Y²(2Y − 3W)/6 and I_w(φ_a) = −W³/6;
- I_y(φ_b) = I_y(φ_a) − Y³(3Y − 4W)/12 and I_w(φ_b) = −W³/6 + W⁴/12.

The determinant W³Y²(Y − W)²/24 follows. Also I_y ∉ ℝδ_w for y ≠ w: that would need 2Y = 3W and 3Y = 4W together.

**Theorem 56A [CHECKED] for the pair {e, 11}.** I re-derived it from the raw formula Δ_φ(j) = Σ_{t>j} b_tφ(c_t)a_tj − b_jI_{c_j}(φ).
- Column 11 gives the ε-coefficient of Δ_φ as b_11·I_{y_1}(φ).
- Substituting a_11 = a_e + k in the other columns gives (R_K) with Ψ_1 = ϑ_1 − b_11δ_{y_1}, for column e as well.

**Theorem 56B [CHECKED].** Both cases hold. The step "θ̂_1 ≠ 0" in Case 2 follows from β_1I_{c_1} ≠ 0.

**Proposition 56C [CHECKED], with one replacement.** "Stage 10 is off T" does not need 55A(c). If 10 ∈ T, (R_10) reads 0 = k̂_10(Ψ_1 + c_10ϑ_0ℓ). On t − 1 the right side is k̂_10·b_11(1 − y_1) ≠ 0.

No error found.

## 3. Work

### 3.1 Setting, quotient, notation

12 stages, order 9, D(1), M = 0, z = 6, b_1 ≠ 0, Z = T ⊔ {e}, |T| = 5 with five distinct T-nodes.

**From 55C (cited).**
- c_e = c_11 = y_1 and ε = e_e − e_11 with Δ_2 = λε.
- k = a_11 − a_e ∈ N_5, N_5 = span(ε, k) and 𝒩 = span(ε, k, ck).
- k_t = κ/(τ_tΠ_T′(c_t)) ≠ 0 on T.

**From 13C (cited).** D_4 = τ·P_2(c), supported on T. So every stage off T has stage order 4, and τ² ∈ D_4 gives τ = Q(c) on T with deg Q ≤ 2.

**Quotient.** The classes are the stages 1..10, with stage e standing for {e, 11}.
- Weights: β_e = b_11, β_j = b_j otherwise. So β = 0 exactly on T.
- k̂_j = k_j for j ≤ 10, with k̂_e = a_{11,e}. The quotient rows are the actual rows a_1..a_10.
- The four *off-T classes* sit at positions 10 > 9 > p_3 > p_4 (56C). Their nodes w_1, w_2, w_3, w_4 are y_1..y_4 in some order: distinct, and none is 0 or 1. Their weights β_1..β_4 are the quadrature weights at those nodes.
- W = 1 − w_1, Y = 1 − w_2, V = 1 − c_8 or 1 − w_3 as stated.

**Folded identities (56C), on 𝒬.** For every class j:

  (R_j): Σ_{L>j} β_L a_{Lj} δ_{c_L} − β_j I_{c_j} = k̂_j (Ψ_1 + c_jϑ_0ℓ), with Ψ_1(t − 1) = b_11(1 − y_1).

**Test cubics.** φ_a = (t − 1)(t − w_1) and ω = (t − 1)(t − w_1)(t − w_2), with ℓ(ω) = 1 and ℓ(φ_a) = 0. For a node with 1 − node = U:
- I(φ_a) = U²(2U − 3W)/6;
- I(ω) = U²(−3U² + 4(W + Y)U − 6WY)/12;
- I(t − 1) = −U²/2.

In particular I_{w_1}(ω) = W³(W − 2Y)/12.

### 3.2 Lemma 57.1 (left eigen-row) [PROOF]

**Statement.** There is a constant α with kA = α(c − c_10)∘k on every column. In quotient form, for every class j:

  (K_j): Σ_{L>j} k̂_L a_{Lj} = α(c_j − w_1) k̂_j.

**Proof.**
- k kills E_5 ⊇ A·E_4, so kA kills E_4. Column 12 of A is zero, so kA ∈ 𝒩. Write kA = a_0ε + a_1k + a_2ck.
- k_11 = k_12 = 0, so (kA)_11 = 0. The right side at column 11 is −a_0. Hence a_0 = 0.
- (kA)_10 = 0, and k̂_10 ≠ 0 (56C). Hence a_1 + a_2c_10 = 0. Put α = a_2.
- The sum Σ_{i>j} k_ia_ij runs over i ≤ 10, which are the quotient rows. ∎

### 3.3 Lemmas 57.2 and 57.3 [PROOF]

**Lemma 57.2.** k̂_j Q(c_j) = μ/Π_5′(c_j) on the off-T classes 1, p_4, p_3, 9, 10, with one constant μ.

*Proof.*
- k kills P_5(c). So Σ_j k_jQ(c_j)r(c_j) = 0 for every cubic r.
- The T-part is κΣ_T r(c_t)/Π_T′(c_t) = 0, by five distinct nodes.
- So the row (k̂_jQ(c_j)) on the five off-T classes kills cubics on five distinct nodes 0, w_4, w_3, w_2, w_1. ∎

**Lemma 57.3.** For an off-T stage i ≤ 10: Σ_{t<i, t∉T, t≥2} a_it c_tQ(c_t) = ∫_0^{c_i} tQ(t)dt.

*Proof.*
- Stage order 4 at i gives Σ_{t<i} a_it c_tQ(c_t) = ∫_0^{c_i} tQ.
- The T-part equals (A(cτ))_i. A(cτ) ∈ D_4 is supported on T, so it vanishes at i.
- Stage 1 contributes nothing. ∎

For i = p_4 the left sum is empty, since every stage below p_4 is stage 1 or in T. So ∫_0^{w_4} tQ = 0.

### 3.4 Theorem 57A(a): columns 10 and 9 [PROOF]

Put σ = β_1/k̂_10 and Ψ^{(c)} = Ψ_1 + cϑ_0ℓ.

- (R_10) gives Ψ^{(w_1)} = −σI_{w_1}. Hence Ψ^{(c)} = σ[−I_{w_1} + (c − w_1)ϑ̃ℓ], with ϑ̃ = ϑ_0/σ.
- (R_9), divided by β_2, reads pδ_{w_1} + qI_{w_1} − I_{w_2} − rℓ = 0, with
  - p = β_1a_{10,9}/β_2,
  - q = k̂_9β_1/(k̂_10β_2),
  - r = k̂_9(w_2 − w_1)ϑ_0/β_2.
- On φ_a: q = −Y²(2Y − 3W)/W³.
- On t − 1: p = Y²(Y − W)/W².
- On φ_b: r = Y²(Y − W)²/4.
- r ≠ 0, so k̂_9 ≠ 0, q ≠ 0 and 2Y ≠ 3W.
- (K_9) reads k̂_10a_{10,9} = α(w_2 − w_1)k̂_9. So α(w_2 − w_1) = p/q and **α = W/(2Y − 3W)**.
- ϑ̃ = r/(q(w_2 − w_1)) = **(Y − W)W³/(4(2Y − 3W))**.

So Ψ^{(c)}/σ, α and k̂_9/k̂_10 are explicit in (w_1, w_2). ∎

### 3.5 Theorem 57A(b), (c): stage 8 [PROOF]

**(b) A T-stage j whose only off-T classes above are 9 and 10.**
- β_j = 0, so (R_j) on ω reads 0 = k̂_jΨ^{(c_j)}(ω), and k̂_j ≠ 0.
- So c_j − w_1 = I_{w_1}(ω)/ϑ̃, that is c_j = v* := w_1 + (W − 2Y)(2Y − 3W)/(3(Y − W)).
- T-nodes are distinct, so at most one such stage exists. T ⊂ {2..8}, so p_3 ≥ 7.

**(c) Stage 8 off T (p_3 = 8, node w_3, V = 1 − w_3, β_3 ≠ 0).**

Unknowns: X_1 = β_1a_{10,8}, X_2 = β_2a_{9,8} and K = σk̂_8. Since k̂_10 = β_1/σ and k̂_9 = qβ_2/σ:
- (R_8): X_1δ_{w_1} + X_2δ_{w_2} − β_3I_{w_3} = K[−I_{w_1} + (W − V)ϑ̃ℓ];
- (K_8): X_1 + qX_2 = α(W − V)K.

Evaluate (R_8) on ω, φ_a and t − 1:
- (ω): β_3V²·g·(2Y − 3W) = KW³·n_1, with
  - g = −3V² + 4(W + Y)V − 6WY,
  - n_1 = −4Y² + 5WY + 3VY − 3VW.
- (φ_a): X_2Y(Y − W) − β_3V²(2V − 3W)/6 = KW³/6.
- (t − 1): −X_1W − X_2Y + β_3V²/2 = KW²/2.

Eliminate X_1 and X_2 from the last two and (K_8), using q − Y/W = −Y(2Y − W)(Y − W)/W³:
- (**): β_3V²·h·(2Y − 3W) = KW³·m, with
  - h = 3YW + WV − 2YV,
  - m = 2Y² − WY − 3WV.

Put u = β_3V²(2Y − 3W) ≠ 0. The two relations ug = (KW³)n_1 and uh = (KW³)m force gm − n_1h = 0. Expanding both products (twelve terms each):

  **n_1h − gm = 9W(W − V)(Y − V)².**

- I checked this at (W, Y, V) = (1, 2, 3): −9 − 9 = −18. And at (2, 1, 3): −18 − 54 = −72.
- At (1, 2, 3) I also solved the four equations directly: (ω) gives K = −9, the other three give K = 9.
- W ≠ 0, V ≠ W and V ≠ Y, so stage 8 is not off T.

The argument is homogeneous in (u, K), so no sub-case such as k̂_8 = 0 or I_{w_3}(ω) = 0 is left over. ∎

### 3.6 Theorem 57A(d): the rigid top [PROOF]

By (b) and (c): 8 ∈ T and p_3 = 7.

**Stage 8.** Here β_3 is replaced by 0 and V = 1 − c_8.
- K ≠ 0, so the relations of 3.5 become n_1 = 0 and m = 0.
- Eliminating V gives (2Y − 3W)(Y − 2W) = 0. So **Y = 2W, that is c_9 = 2c_10 − 1**.
- Then V = Y: **c_8 = c_9**.
- This agrees with (b): v* = w_1 − W = w_2.
- Constants: α = 1, q = −4, p = 4W, ϑ̃ = W³/4.

**Stage 7** (off T, node w_3, V = 1 − w_3).
- (R_7) has only the classes 9 and 10 with β ≠ 0 above it, since class 8 has β = 0.
- (ω): with Y = 2W, g = −3(V − 2W)² and n_1 = 3W(V − 2W). So σk̂_7 = β_3V²(2W − V)/W³ ≠ 0.
- (φ_a) and (t − 1) then give X_2 = β_2a_{9,7} and X_1 = β_1a_{10,7}.
- (K_7) contains the unknown a_{8,7} and gives nothing.

By Lemma 57.2, μ ≠ 0, and Q(w_i) ∝ 1/(κ_iw_iΠ_4′(w_i)) for i = 1, 2, 3, with κ = (β_1, −4β_2, β_3V²(2W − V)/W³) and Π_4 = ∏(t − w_i). This fixes Q up to scale. ∎

### 3.7 Theorem 57A(e): the closed test [PROOF of the reduction; emptiness NEEDS COMPUTATION, Script BI]

**Unknowns.** w_1, w_3, w_4, with w_2 = 2w_1 − 1.

**Node equations.**
- (Qd): ∫_0^1 t^{i+1}(1 − t)Π_4(t)dt = 0 for i = 0, 1, 2. This is degree-8 exactness on the six distinct weighted nodes 0, w_1..w_4, 1.
- (Qd) is linear in the elementary symmetric functions, so Π_4 = A(t) + sB(t) with s = Σw_i.
- Then A(w_1)B(2w_1 − 1) − A(2w_1 − 1)B(w_1) = 0 is one polynomial in w_1 of degree at most 7, with the trivial root w_1 = 1.

**Tests at each real solution, for both assignments of (w_3, w_4).**
- **T0:** ∫_0^{w_4} tQ = 0 (Lemma 57.3 at p_4).
- **T1 to T3:** (R_{p_4}) on a basis of 𝒬. Every term is known:
  - a_{7,p_4}, a_{9,p_4}, a_{10,p_4} come from Lemma 57.3 at rows 7, 9, 10. This uses a_{10,9} = 4Wβ_2/β_1 and the stage-7 values X_1, X_2.
  - σk̂_{p_4} = 1/(Q(w_4)w_4Π_4′(w_4)), in the scale where κ_iQ(w_i)w_iΠ_4′(w_i) = 1.
  - T-classes above p_4 have β = 0 and do not enter.
- A node set is admissible only if the six nodes are real and distinct, all six weights are nonzero, and Q(w_4) ≠ 0.

Whether p_4 is 5 or 6 does not affect the test.

**[CONJECTURE]** No admissible node set passes. If one does, it is a candidate. The next conditions for it are Q | κΠ_5 + μΠ_T (which follows from k·1 = k·c = 0) and the T-columns.

### 3.8 What is left in "z = 6, b_1 ≠ 0, Z_0 ≠ ∅"

- |T| = 5, m = 5: Script BI.
- |T| = 5, m = 2.
- (X6).

## 4. Computations to run

### Script BI

**Purpose.**
1. Symbolic check of 3.4: the (R_9) solution, α and ϑ̃.
2. Symbolic check of 3.5(c): the 4×4 determinant of the stage-8 system is (v − w_1)(v − w_2)² times factors that cannot vanish.
3. Symbolic check of 3.5(b) and 3.6: v*, and the T-stage condition Y = 2W with v* = w_2.
4. Decision: list the real node sets of 3.7 and evaluate T0 to T3 at 60 digits.

```python
import sympy as sp
import mpmath as mp
from itertools import combinations

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, w1, w2, v, s = sp.symbols('t w1 w2 v s')
W, Y = 1 - w1, 1 - w2
basis = [t - 1, t*(t - 1), t**2*(t - 1)]
dl = lambda f, a: sp.expand(f).subs(t, a)
In = lambda f, a: sp.integrate(sp.expand(f), (t, a, 1))
lead = lambda f: sp.Poly(sp.expand(f), t).coeff_monomial(t**3)
q = -Y**2*(2*Y - 3*W)/W**3
p = Y**2*(Y - W)/W**2
r = Y**2*(Y - W)**2/4
al = W/(2*Y - 3*W)
th = (Y - W)*W**3/(4*(2*Y - 3*W))
Psi = lambda c, f: -In(f, w1) + (c - w1)*th*lead(f)
allowed = [w1 - 1, w2 - 1, v - 1, w1 - w2, 3*w1 - 2*w2 - 1]

def only_allowed(expr):
    expr = sp.factor(sp.together(expr))
    if expr == 0:
        return False
    num, den = sp.fraction(expr)
    for part in (num, den):
        for f, m_ in sp.factor_list(part)[1]:
            if not any(sp.expand(f - a) == 0 or sp.expand(f + a) == 0 for a in allowed):
                return False
    return True

# ---- 1. columns 10 and 9
check('(R_9): p*delta_w1 + q*I_w1 - I_w2 - r*lead = 0 on Q',
      all(sp.simplify(p*dl(f, w1) + q*In(f, w1) - In(f, w2) - r*lead(f)) == 0 for f in basis))
check('alpha = p/(q (w2-w1)) and theta = r/(q (w2-w1))',
      sp.simplify(al - p/(q*(w2 - w1))) == 0 and sp.simplify(th - r/(q*(w2 - w1))) == 0)

# ---- 2. stage 8 off T: unknowns (X1, X2, beta3, K)
M4 = sp.Matrix([[dl(f, w1), dl(f, w2), -In(f, v), -Psi(v, f)] for f in basis]
               + [[1, q, 0, -al*(v - w1)]])
d4 = sp.factor(sp.together(M4.det()))
print('det(stage 8 off T) =', d4, flush=True)
check('det = (v-w1)(v-w2)^2 * (factors nonzero for distinct nodes, 2Y != 3W)',
      only_allowed(d4/((v - w1)*(v - w2)**2)))

# ---- 3. stage 8 in T: unknowns (X1, X2, K)
M3 = sp.Matrix([[dl(f, w1), dl(f, w2), -Psi(v, f)] for f in basis])
D123 = sp.together(M3.det())
vs = sp.solve(sp.numer(D123), v)
check('the omega-equation fixes one node v*', len(vs) == 1)
vstar = vs[0]
check('v* - w1 = (W-2Y)(2Y-3W)/(3(Y-W))',
      sp.simplify(vstar - w1 - (W - 2*Y)*(2*Y - 3*W)/(3*(Y - W))) == 0)
MK = sp.Matrix.vstack(M3[0:2, :], sp.Matrix([[1, q, -al*(v - w1)]]))
dK = sp.factor(sp.together(MK.det().subs(v, vstar)))
print('K-minor at v* =', dK, flush=True)
check('K-minor = (2 w1 - w2 - 1) * nonvanishing factors, i.e. Y = 2W', only_allowed(dK/(2*w1 - w2 - 1)))
check('at Y = 2W: v* = w2', sp.simplify(vstar.subs(w2, 2*w1 - 1) - (2*w1 - 1)) == 0)
sub = {w2: 2*w1 - 1}
check('at Y = 2W: alpha = 1, q = -4, p = 4W, theta = W^3/4',
      sp.simplify(al.subs(sub) - 1) == 0 and sp.simplify(q.subs(sub) + 4) == 0
      and sp.simplify(p.subs(sub) - 4*(1 - w1)) == 0 and sp.simplify(th.subs(sub) - (1 - w1)**3/4) == 0)

# ---- 4. the closed test
mp.mp.dps = 60
e2, e3, e4 = sp.symbols('e2 e3 e4')
Pi4 = t**4 - s*t**3 + e2*t**2 - e3*t + e4
sol = sp.solve([sp.integrate(sp.expand(t**(i + 1)*(1 - t)*Pi4), (t, 0, 1)) for i in range(3)],
               [e2, e3, e4], dict=True)[0]
Pi4s = sp.expand(Pi4.subs(sol))
P2 = Pi4s.subs(s, 2)
check('(Qd) family: the member s = 2 is symmetric (Lobatto)', sp.expand(P2 - P2.subs(t, 1 - t)) == 0)
Bp = sp.expand(sp.diff(Pi4s, s)); Ap = sp.expand(Pi4s - s*Bp)
Rw = sp.expand(Ap.subs(t, w1)*Bp.subs(t, 2*w1 - 1) - Ap.subs(t, 2*w1 - 1)*Bp.subs(t, w1))
print('eliminant in w1:', sp.factor(Rw), flush=True)
check('eliminant is not identically zero', Rw != 0)
Rred = sp.Poly(Rw, w1)
while Rred.degree() > 0 and Rred.eval(1) == 0:
    Rred = sp.div(Rred, sp.Poly(w1 - 1, w1))[0]
roots = sorted(set(sp.real_roots(Rred)), key=lambda z: sp.N(z))
print('real roots w1 (other than 1):', [sp.N(z, 15) for z in roots], flush=True)

mq = lambda x: mp.mpf(sp.Rational(x).p)/mp.mpf(sp.Rational(x).q)
Ac = [mq(c) for c in sp.Poly(Ap, t).all_coeffs()]
Bc = [mq(c) for c in sp.Poly(Bp, t).all_coeffs()]
Bc = [mp.mpf(0)]*(5 - len(Bc)) + Bc
ph = lambda k, x: x**k*(x - 1)
Iph = lambda k, x: (1 - x**(k + 2))/(k + 2) - (1 - x**(k + 1))/(k + 1)
ld = lambda k: 1 if k == 2 else 0
tiny = mp.mpf(10)**(-25)
nadm, nsurv = 0, 0

for rt in roots:
    x1 = mp.mpf(str(sp.N(rt, 80)))
    Bv = mp.polyval(Bc, x1)
    if abs(Bv) < tiny:
        print('w1 = %s: B(w1) = 0, treat by hand' % mp.nstr(x1, 15), flush=True)
        check('no degenerate root', False); continue
    s0 = -mp.polyval(Ac, x1)/Bv
    x2 = 2*x1 - 1
    co = [a + s0*b for a, b in zip(Ac, Bc)]
    for rr in (x1, x2):                       # synthetic division
        nc = [co[0]]
        for c in co[1:-1]:
            nc.append(c + rr*nc[-1])
        rem = co[-1] + rr*nc[-1]
        check('w1 = %s: %s is a root of Pi_4' % (mp.nstr(x1, 12), mp.nstr(rr, 12)), abs(rem) < mp.mpf(10)**(-40))
        co = nc
    disc = co[1]**2 - 4*co[0]*co[2]
    if disc < 0:
        print('w1 = %s: the other two nodes are complex, not admissible' % mp.nstr(x1, 15), flush=True)
        continue
    ra = (-co[1] + mp.sqrt(disc))/(2*co[0]); rb = (-co[1] - mp.sqrt(disc))/(2*co[0])
    for (x3, x4) in ((ra, rb), (rb, ra)):
        xs = [x1, x2, x3, x4]
        nodes = [mp.mpf(0)] + xs + [mp.mpf(1)]
        if min(abs(a - b) for a, b in combinations(nodes, 2)) < tiny:
            print('nodes', [mp.nstr(x, 12) for x in xs], ': coincident nodes, not admissible', flush=True)
            continue
        Vm = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
        for k in range(6):
            rhs[k] = mp.mpf(1)/(k + 1)
            for j in range(6):
                Vm[k, j] = nodes[j]**k
        bw = mp.lu_solve(Vm, rhs)
        res8 = max(abs(sum(bw[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1)) for k in (6, 7, 8))
        check('nodes %s: rule exact to degree 8' % [mp.nstr(x, 10) for x in xs], res8 < mp.mpf(10)**(-40))
        if min(abs(bw[j]) for j in range(6)) < tiny:
            print('   a weight vanishes, not admissible', flush=True); continue
        nadm += 1
        be = [bw[1], bw[2], bw[3], bw[4]]
        Wn, Yn, Vn = 1 - x1, 1 - x2, 1 - x3
        qn = -Yn**2*(2*Yn - 3*Wn)/Wn**3
        pn = Yn**2*(Yn - Wn)/Wn**2
        thn = (Yn - Wn)*Wn**3/(4*(2*Yn - 3*Wn))
        PsiN = lambda c, k: -Iph(k, x1) + (c - x1)*thn*ld(k)
        M7 = mp.matrix(3, 3); r7 = mp.matrix(3, 1)
        for k in range(3):
            M7[k, 0] = ph(k, x1); M7[k, 1] = ph(k, x2); M7[k, 2] = -PsiN(x3, k)
            r7[k] = be[2]*Iph(k, x3)
        X1, X2, K7 = mp.lu_solve(M7, r7)
        check('   sigma*k_7 = beta_3 V^2 (2W - V)/W^3',
              abs(K7 - be[2]*Vn**2*(2*Wn - Vn)/Wn**3) < mp.mpf(10)**(-35)*(1 + abs(K7)))
        dP = lambda i: mp.fprod(xs[i] - xs[j] for j in range(4) if j != i)
        kap = [be[0], qn*be[1], K7]
        Qv = [1/(kap[i]*xs[i]*dP(i)) for i in range(3)]
        MQ = mp.matrix(3, 3); rQ = mp.matrix(3, 1)
        for i in range(3):
            rQ[i] = Qv[i]
            for j in range(3):
                MQ[i, j] = xs[i]**j
        c0, c1, c2 = mp.lu_solve(MQ, rQ)
        Qf = lambda x: c0 + c1*x + c2*x**2
        IQ = lambda x: c0*x**2/2 + c1*x**3/3 + c2*x**4/4
        qs = max(abs(c0), abs(c1), abs(c2))
        T0 = IQ(x4)/qs
        Q4 = Qf(x4)
        if abs(Q4)/qs < tiny:
            print('   Q(w4) = 0: contradicts Lemma 57.2, node set dead; T0 =', mp.nstr(T0, 12), flush=True)
            continue
        kap4 = 1/(Q4*x4*dP(3))
        a109 = pn*be[1]/be[0]; a107 = X1/be[0]; a97 = X2/be[1]
        den = x4*Q4
        a7 = IQ(x3)/den
        a9 = (IQ(x2) - a97*x3*Qf(x3))/den
        a10 = (IQ(x1) - a107*x3*Qf(x3) - a109*x2*Qf(x2))/den
        Ts = [T0] + [be[0]*a10*ph(k, x1) + be[1]*a9*ph(k, x2) + be[2]*a7*ph(k, x3)
                     - be[3]*Iph(k, x4) - kap4*PsiN(x4, k) for k in range(3)]
        print('   nodes w1..w4 =', [mp.nstr(x, 15) for x in xs], flush=True)
        print('   weights b1, beta1..4, b12 =', [mp.nstr(bw[j], 10) for j in range(6)], flush=True)
        print('   tests T0..T3 =', [mp.nstr(T, 12) for T in Ts], flush=True)
        if max(abs(T) for T in Ts) < mp.mpf(10)**(-20):
            nsurv += 1
            print('   SURVIVOR: candidate node set', flush=True)

print('admissible node sets: %d, survivors: %d' % (nadm, nsurv), flush=True)
check('no admissible node set passes T0..T3 (sub-leaf |T| = 5, m = 5 empty)', nsurv == 0)
print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** Every line is PASS and the script ends with ALL PASS.
- Parts 1 to 3 confirm the algebra of Theorem 57A(a) to (d).
- Part 4 with "survivors: 0" means the sub-leaf L-W4, z = 6, b_1 ≠ 0, |T| = 5, m = 5 is empty, given 55C, 56C and 57A.

**Refuting or other outcomes.**
- A FAIL in parts 1 to 3: an algebra slip in 3.4 to 3.6. Theorem 57A must then be redone before part 4 means anything.
- A FAIL only on the last line, with a "SURVIVOR" printed: the mathematics is not refuted. It is a candidate node set for 3.7, and my conjecture is wrong.
- "eliminant is identically zero" or a "degenerate root": the finiteness claim fails, and the case needs a hand treatment.
- A FAIL on a "sigma*k_7" line: the closed form of 3.6 is wrong. The tests are unaffected, because they use the solved value.

**Expected running time.** A few seconds. The 4×4 symbolic determinant may take up to a minute.


---

<!-- session 58, 2026-12-11 11:45, 15 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BF, BG, BH and BI were not given to me, so the leaves they decide stay "pending".

**Change of order, and why.** Session 57 pointed to "L-W4, z = 6, |T| = 5, m = 2". That sub-leaf needs the m = 2 part of 55C, which I cannot see, and it would cost a session to rebuild. About six sessions remain and items F and H had not been touched in this run, so this session does H and F.

- **H: five "excluded" rows no longer rest on Fang (Theorem 58A).** Fang's Lemma 8 and Lemma 5 are re-proved in full. From them: z ≤ 7; M = 0 ⇒ z ≥ 1; M ≥ 1 ⇒ z ≤ 5; M = 2 ⇒ z ≤ 3; M ≥ 3 ⇒ z ≤ 1. None of this uses D(1).
- **H: what still rests on Fang.** M ≥ 3 with z ≤ 1; M = 2 with z ≤ 1; the pair structure for M = 2; strict growth of D_j.
- **F: a lock for spread Δ_1 (Theorem 58B).** Write δ = Δ_1 ≠ 0. If δ is carried by at least four node values, then dim D_4 = 3, N_4 = δ·P_3(c), and **c_12 ≠ 1**. There is a cubic v with b∘K(c) − e_1 = v(c)∘δ, where K = 630·D.
- **F: consequences (Corollary 58C).**
  - c_12 = 1 with δ ≠ 0 puts δ on at most three node values, with zero node sums.
  - Under the lock, M = 0 or M ≥ 3. So in rows M = 1 and M = 2, δ sits on at most three node values with zero node sums.
  - Under the lock with M = 0: a weighted stage i ≥ 2 with δ_i = 0 sits on a Radau node, and a zero-weight stage carries δ only at a root of v.

**Master table** (12 stages, order 9, D(1) unless said).

| Row | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | **excluded: proof (new), no D(1) needed** | 58A |
| M ≥ 3, z ≤ 1; M = 2, z ≤ 1 | excluded | Fang Thms 2, 4 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 (pair structure) |
| M = 0, z = 1, distinct weighted nodes | empty: proof, also without D(1) | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty except (X1-67) at two pairs | 34A–42A, 54A; BF pending |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5, b_1 ≠ 0; z = 6, b_1 ≠ 0, T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 4, (Sep) | empty: proof | 55A–56B |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 5 | one rigid configuration; closed test | 57A; BI pending |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 2; (X6) | open | — |
| L-W4, b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| any row, Δ_1 ≠ 0 (L-F) | open; cut into (F-lock) and (F-III) | 58B, 58C; 30F, 31D |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **Session 57 [CHECKED]:** 57.1, 57.2, 57.3 and Theorem 57A(a) to (d) re-derived constant by constant, with no error. I did not re-derive the assembly of the tests T1 to T3 in 3.7.
- **Lemma 49.1 [CHECKED]:** re-proved, because 58A(e) and 58B use it.
- **Proposition 58.1 [PROOF]** (Fang's Lemma 8; any s).
- **Proposition 58.2 [PROOF]** (Fang's Lemma 5 with the signature count; any s).
- **Theorem 58A [PROOF]** (no D(1)).
- **Theorem 58B [PROOF, given dim D_4 ≥ 3]** (the lock).
- **Corollary 58C [PROOF; for exactly four node values it also needs E_5 ≠ E_4].**
- **Proposition 58D [PROOF, given 58A(e) outside its exception].** If δ has a nonzero node sum and M ≥ 1, then M ≥ 8 and δ = μ·b∘(c − ρ) off stage 1 and off three Radau nodes, with ρ the fourth. This sits in a row Fang excludes. It gives no contradiction at this level.

**L-F after this session.**
- **(F-lock):** δ on at least four node values. Then c_12 ≠ 1, N_4 = δP_3(c), and M = 0 (given Fang's M ≤ 2).
- **(F-III):** δ on at most three node values, all node sums zero. This holds all of c_12 = 1 and all of rows M = 1, 2. Each single-node piece of δ lies in N_5.

**Where 12 stages is used.** In dim N_4 = 7 − dim D_4 ≤ 4. For general s the lock needs dim D_4 = s − 9. Every stored 13-stage tableau has D(1), so nothing can be calibrated.

**Resting on.** Hand proofs. Cited and not rebuilt:
- dim D_4 ≥ 3 (session 14's low-stage rank lemma, or Fang's Theorem 1);
- E_5 ≠ E_4 (Fang's Theorem 1), used only when δ has exactly four node values;
- c_2 ≠ 0, no equal rows, b_12 ≠ 0 (Fang's Lemma 6).

**Agenda.**
- R, A, B, C, D: settled.
- D2: unchanged, BF pending.
- E: unchanged from session 57, BI pending.
- F: in progress (58B, 58C).
- H: in progress (58.1, 58.2, 58A).
- G: stands as sessions 52 + 53 + this table.

**Plan** (about five sessions after this one).
- 59: F, the concentrated case (F-III).
- 60: E, L-W4 with b_1 = 0 (the twin-functional lead).
- 61: E, either |T| = 5 with m = 2, or L-α3Z.
- 62: G, the full synthesis.
- 63: buffer and final corrections to G.

**Where session 59 should start: (F-III).**
1. Let δ live on ν ≤ 3 node values. By Lagrange interpolation in c, each single-node piece δ^(n) lies in N_{8−ν} ⊂ N_5 and has zero sum.
2. If c_12 ≠ 1: δ_12 = −b_12(1 − c_12) ≠ 0, so another stage shares node c_12 and carries δ. If the piece is a pair {j, 12}, rows 12 and j agree on E_5 and a_12 − a_j ∈ N_4. Try the folding of 56A and the gauge lemma 16D.
3. If c_12 = 1: let k ≤ 11 be the top carrier. Its piece ρ has ρA ∈ N_4 with a lower top. Run the lifting lemma of session 10.
4. Target: in which rows the pieces cannot exist. That is the brief's question "where is D(1) forced".

```json
{"session": 58, "item": "H+F",
 "verdict": "H: Fang's Lemma 8 and Lemma 5 re-proved; with them the excluded rows M = 0 with z = 0 or z >= 8, M = 1 with z >= 6, M = 2 with z >= 4 and M >= 3 with z >= 2 are proved without Fang and without D(1) (Theorem 58A); still resting on Fang: M >= 3 or M = 2 with z <= 1, the M = 2 pair structure, strict growth. F, leaf L-F (Delta_1 != 0): lock (Theorem 58B): if Delta_1 is carried by at least four node values then dim D_4 = 3, N_4 = Delta_1 P_3(c), b*K(c) - e_1 = v(c) Delta_1 with a cubic v (K = 630 D, Radau quartic), and c_12 != 1. Hence c_12 = 1 with Delta_1 != 0 forces Delta_1 onto at most three node values with zero node sums; under the lock M = 0 or M >= 3, so in rows M = 1, 2 Delta_1 is concentrated on at most three node values. Session 57 checked (57.1-57.3, 57A a-d), no error. Nothing run; BF, BI outcomes unknown.",
 "status": {"R": "settled: 53A stands; 54A-57A checked", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: L-W4 z = 6, b_1 != 0, |T| = 5, m = 5 reduced to a closed test (Script BI pending); open: |T| = 5 with m = 2, (X6), L-W4 with b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: L-F cut into (F-lock) with c_12 != 1, N_4 = Delta_1 P_3(c), M = 0, and (F-III) Delta_1 on at most three node values (58B, 58C)", "G": "stands (session 52 + 53 + this table); reissue in session 62", "H": "in progress: Lemma 8, Lemma 5 and five excluded rows proved (58.1, 58.2, 58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "F: (F-III), Delta_1 on at most three node values: single-node pieces in N_5, split by c_12 = 1 or not",
 "all_settled": false}
```

## 2. Check of the previous session

**Columns 10 and 9 [CHECKED].** With x = 1 − t I recomputed I_U(φ_a) = U²(2U − 3W)/6, I_U(ω) = U²(−3U² + 4(W + Y)U − 6WY)/12 and I_U(t − 1) = −U²/2. From (R_9):
- on φ_a: q = −Y²(2Y − 3W)/W³;
- on t − 1: p = Y²(Y − W)/W²;
- on tφ_a: r = (Y²/12)(3W² − 6WY + 3Y²) = Y²(Y − W)²/4.

Then α = p/(q(W − Y)) = W/(2Y − 3W) and ϑ̃ = (Y − W)W³/(4(2Y − 3W)).

**Lemma 57.1 [CHECKED].** kA kills E_4 and vanishes at column 12, so kA ∈ 𝒩. Column 11 gives a_0 = 0, because k_11 = k_12 = 0 and ε_11 = −1. Column 10 gives a_1 + a_2c_10 = 0. If e = 10 the ε-term is already gone, and k_10 = a_{11,10} = k̂_e, so the quotient form is unaffected.

**Stage 8 [CHECKED].** I re-derived both relations from the raw equations.
- On ω: the bracket −(W − 2Y)(2Y − 3W) + 3(W − V)(Y − W) equals −n_1.
- Elimination: q − Y/W = −Y(2Y − W)(Y − W)/W³. The β_3-terms collect to β_3V²h/(3W³). The K-terms collect to Km/(3(2Y − 3W)).
- The identity n_1h − gm = 9W(W − V)(Y − V)²: both sides vanish at V = W and at V = Y, where I factored all four polynomials. The V³ coefficient is −9W on both sides. At (W, Y, V) = (1, 3, 2) both sides equal −9.
- With β_3 = 0: m = 0 gives V = Y(2Y − W)/(3W), and then n_1 = Y(2Y − 3W)(Y − 2W)/W. So Y = 2W and V = Y.
- Stage 7 at Y = 2W: g = −3(V − 2W)², n_1 = 3W(V − 2W), so σk̂_7 = β_3V²(2W − V)/W³.

**Lemmas 57.2 and 57.3 [CHECKED].** In 57.3 the T-part is (A(cτ))_i, and A(cτ) ∈ D_4 is supported on T.

No error found. Script BJ part 5 repeats the stage-8 algebra exactly.

## 3. Work

### 3.1 Fang's Lemma 8 and Lemma 5

**Proposition 58.1 [PROOF]** (any s, order ≥ 9).
- (a) Δ_r annihilates E_{8−r} for 1 ≤ r ≤ 7.
- (b) Δ_1 and Δ_2 are not both zero.

*Proof.*
- (a) Take an expression v of degree ≤ 8 − r with interpretation V. Then Δ_r·v = b·(c^{r−1}∘Av) − (1/r)b·v + (1/r)b·(c^r∘v). All three vectors have degree ≤ 8, so the order conditions turn this into ∫t^{r−1}(∫_0^t V) − (1/r)∫V + (1/r)∫t^rV. Integration by parts gives ∫t^{r−1}∫_0^tV = (1/r)∫V − (1/r)∫t^rV. The sum is zero.
- (b) Suppose both vanish. Let k be the highest stage with b_k ≠ 0 and c_k ≠ 1. It exists, since b·1 = 1 and b·c = 1/2. Every weighted stage j > k has c_j = 1. So Δ_1(k) − Δ_2(k) = Σ_{j>k} b_j(1 − c_j)a_jk − b_k(1 − c_k)²/2 = −b_k(1 − c_k)²/2 ≠ 0. ∎

**Proposition 58.2 [PROOF]** (any s). Let n_+ and n_− count the positive and negative weights. Then dim W_4 ≤ min(n_−, n_+ − 5), so 2 dim W_4 ≤ |J| − 5.

*Proof.*
- On ℝ^J put ⟨x, y⟩ = Σ_J b_ix_iy_i. It is nondegenerate with signature (n_+, n_−).
- P = P_4(c)|_J has ⟨p, p⟩ = ∫p² > 0, so P is 5-dimensional and positive definite. P^⊥ has signature (n_+ − 5, n_−).
- For u, u′ ∈ D_4 and deg p ≤ 4, the vectors u∘u′ and u∘p(c) are defects of degree ≤ 8. So W_4 is totally isotropic and lies in P^⊥.
- An isotropic subspace of a space of signature (a, b) has dimension ≤ min(a, b). ∎

### 3.2 Theorem 58A: excluded rows without Fang [PROOF]

**Setting.** 12 stages, order 9, c_2 ≠ 0. No D(1).

**Statement.**
- (a) The weighted stages use at least five node values, so z ≤ 7.
- (b) M = 0 forces b_2 = 0, so z ≥ 1.
- (c) M ≥ 1 forces z ≤ 5.
- (d) M = 2 forces z ≤ 3.
- (e) M ≥ 3 forces dim W_4 = 3, W_4 = τP_2(c)|_J, τ = Q(c) on S with deg Q ≤ 2, at least three negative weights, and z ≤ 1. If z = 1, then Z = {1}, or b_1 = 1/25 with K(c)|_J ∈ W_4.
- (f) If M ≤ 7, then Σ b_iτ_i over the stages of S at each defect abscissa is zero.

**Proof.**
- (a) A rule on four nodes cannot be exact to degree 8: the square of its node polynomial has zero sum and positive integral.
- (b) τ_2 = −c_2²/2 ≠ 0.
- (c) τ|_J ≠ 0 lies in W_4. By 58.2, |J| ≥ 7.
- (d) τ and cτ are independent on two nodes, so dim W_4 ≥ 2 and |J| ≥ 9.
- (e) τ, cτ, c²τ are independent on S, so dim W_4 ≥ 3. By 58.2, |J| ≥ 11 and dim W_4 ≤ 3. Then τ²|_J ∈ τP_2(c)|_J gives τ = Q(c) on S. By Lemma 49.1, |Z′| + 6 ≤ 6 outside the exception.
- (f) b·(τ∘c^k) = 0 for k ≤ 6, and a Vandermonde matrix on at most seven nodes is invertible. ∎

**Lemma 49.1 [CHECKED].** Put J_1 = J ∪ {1}.
- E_4 = P_4(c) ⊕ D_4. On J_1 the sum stays direct: if p(c) = u on J, then ∫p² = b·(p(c)∘u) = 0. So dim E_4|_{J_1} = 5 + dim W_4.
- The rows of N_4 supported on J_1 form a space of dimension s − |Z′| − 5 − dim W_4. Since dim N_4 = s − 5 − dim D_4, the rank formula follows.
- These rows contain b∘D_4 and κ_4 = b∘K(c) − e_1. The bound follows unless κ_4 ∈ b∘D_4.

**What 58A does not give.** M ≤ 2 itself. For M ≥ 3 what is left is 11 or 12 weighted stages with τ = Q(c) on S. I looked at stages 2 to 4 there and found no contradiction from them alone, because the conditions bring as many unknown polynomials as equations.

### 3.3 Theorem 58B: the lock for spread Δ_1 [PROOF]

**Setting F.** 12 stages, order 9, no equal rows, b_12 ≠ 0, δ := Δ_1 ≠ 0. By 58.1, c^m∘δ ∈ N_{7−m}. A *δ-node* is a node value at which some stage has δ_i ≠ 0, and ν_δ is their number. Recall ∫K = 1, K(0) = 25, K(1) = 5, and κ_4 ∈ N_4.

**Statement.** Let ν_δ ≥ 4 and dim D_4 ≥ 3. Then:
- (a) dim D_4 = 3 and N_4 = δ∘P_3(c), with dimension 4. Each row of N_4 is w(c)∘δ with a unique w ∈ P_3.
- (b) There is v ∈ P_3 with b_iK(c_i) = v(c_i)δ_i for i ≥ 2, and 25b_1 − 1 = v(0)δ_1.
- (c) c_12 ≠ 1, δ_12 ≠ 0 and v(c_12)(1 − c_12) = −K(c_12).
- (d) For every u ∈ D_4, b∘u = w_u(c)∘δ with w_u ∈ P_3. For every cubic φ, Δ_φ = H_φ(c)∘δ with H_φ ∈ P_3.
- (e) A weighted stage i ≥ 2 with δ_i = 0 has K(c_i) = 0. A zero-weight stage i ≥ 2 with δ_i ≠ 0 has v(c_i) = 0, and w_u(c_i) = 0 for every u ∈ D_4.

**Proof.**
- (a) The rows δ, cδ, c²δ, c³δ lie in N_4 and are independent on four δ-nodes. Also dim N_4 = 12 − dim E_4 = 7 − dim D_4 ≤ 4.
- (b) κ_4 ∈ N_4.
- (c) δ_12 = −b_12(1 − c_12), since column 12 of A is zero. So (b) at stage 12 reads K(c_12) = −v(c_12)(1 − c_12). At c_12 = 1 this would say 5 = 0.
- (d) b∘u kills E_4, because u∘E_4 ⊂ D_8. Δ_φ is a combination of Δ_1, …, Δ_4, and these kill E_4.
- (e) Read (b) and (d) at stage i. ∎

**Remarks.**
- v = 0 is possible only if b_1 = 1/25 and every weighted stage i ≥ 2 sits on a Radau node. Then (c) says c_12 is a Radau node.
- The proof does not use the squeeze. The squeeze relation u = kD of Appendix 2, "Without D(1)", is (b) restricted to stages ≥ 2.
- Column 12 of Δ_φ = H_φ(c)∘δ gives H_φ(c_12) = (1/(1 − c_12))∫_{c_12}^1 φ. The map H is triangular: H_1 = 1, and if δ has at least five node values then deg H_{t^k} ≤ k.

### 3.4 Corollary 58C [PROOF]

**Statement.** Setting F with dim D_4 ≥ 3.
- (i) If c_12 = 1, then ν_δ ≤ 3 and every node sum of δ is zero.
- (ii) Let ν_δ ≥ 5, or ν_δ = 4 and E_5 ≠ E_4. Then b∘τ = w_τ(c)∘δ with deg w_τ ≤ 1, and either M = 0 or M ≥ ν_δ − 1 ≥ 3.
- (iii) Hence in rows M = 1 and M = 2 (with E_5 ≠ E_4): ν_δ ≤ 3 and all node sums of δ vanish.
- (iv) Under the lock with M = 0: T ⊂ Z′ and (e) of 58B applies.

**Proof.**
- (i) By 58B(c). The node measure of δ kills P_7 ⊃ P_2, and it sits on at most three points.
- (ii), ν_δ ≥ 5. b∘c^kτ ∈ N_{6−k} ⊂ N_4 for k = 0, 1, 2. So w_τ, cw_τ and c²w_τ all agree on the δ-nodes with members of P_3. A polynomial of degree ≤ 4 that agrees with a cubic on five points equals it. Applying this twice gives deg w_τ ≤ 1.
- (ii), ν_δ = 4. N_5 ⊇ δP_2(c) and N_5 ≠ N_4, so N_5 = δP_2(c). Then b∘τ and b∘cτ lie in N_5, so w_τ and cw_τ lie in P_2 modulo a cubic identity on four points.
- (ii), the count. Let w_τ ≠ 0 with root ξ. At stage 1, τ_1 = 0 gives w_τ(0)δ_1 = 0, so if δ_1 ≠ 0 then ξ = 0. At a δ-node n ≠ ξ, every stage carrying δ is a stage i ≥ 2 with b_iτ_i = w_τ(n)δ_i ≠ 0, so it lies in S. That gives ν_δ − 1 defect abscissae.
- (iii) and (iv) follow. ∎

**Reading.** Rows M = 1 and M = 2 hold L-L2, L-K, L-M1m3 and the M = 1 part of L-α3Z. In all of them, without D(1), Δ_1 can only be concentrated. The spread case lives in rows M = 0 (given Fang's M ≤ 2), with c_12 ≠ 1.

### 3.5 Proposition 58D: nonzero node sums with M ≥ 1 [PROOF, given 58A(e) outside its exception]

**Statement.** Let δ have a nonzero node sum and let M ≥ 1. Then:
- M ≥ 8;
- there are a Radau node ρ and μ ≠ 0 with δ_i = μ·b_i(c_i − ρ) for every stage i ≥ 2 off the other three Radau nodes ρ_2, ρ_3, ρ_4;
- the remainder ε = δ − μ·b∘(c − ρ) lives on stage 1 and on stages at ρ_2, ρ_3, ρ_4. Its node sums are −μω_j(ρ_j − ρ), with ω_j the Radau weights. In particular δ_1 = μρ(1/25 − b_1).

**Proof.**
- The node measure of δ kills P_7 and is nonzero, so ν_δ ≥ 9. By 58C(ii), M ≥ 8.
- By 58A(e): τ = Q(c) on S, b∘D_4 = w_τP_2(c)δ, and N_4 = b∘D_4 ⊕ ℝκ_4. So v ∉ w_τP_2, that is v(ξ) ≠ 0.
- On S: τ_i v(c_i) = λ(c_i − ξ)K(c_i), with w_τ = λ(t − ξ). On eight nodes this is the polynomial identity Qv = λ(t − ξ)K.
- Since v(ξ) ≠ 0, Q = λ′(t − ξ)(t − ρ) with K(ρ) = 0, and v = (λ/λ′)K/(t − ρ). Then δ_i/b_i = K(c_i)/v(c_i) = μ(c_i − ρ) with μ = λ′/λ, wherever v(c_i) ≠ 0.
- ε kills t^k with value −μ∫(t − ρ)t^k for k ≤ 7. The five-node Radau rule represents (t − ρ)dt on P_7 by the four nodes 0, ρ_2, ρ_3, ρ_4. ∎

**Comment.** This is a "D(1) with a slope": bA = b∘((1 − μρ) − (1 − μ)c) off the Radau nodes. It is consistent with every condition I tested. It lies in a row that Fang's Theorem 2 excludes, so I record it and do not pursue it.

### 3.6 Remaining sessions

Session 59 does F in the concentrated case, session 60 does L-W4 with b_1 = 0, session 61 does one more E piece, and session 62 reissues G in full. The finite checks BF and BI stay "pending" in G unless their outputs arrive.

## 4. Computations to run

### Script BJ

**Purpose.** Exact checks of the facts used in 3.1 to 3.5, and a second check of session 57's stage-8 algebra.
1. Radau facts: ∫K = 1, K(0) = 25, K(1) = 5, tD ⊥ P_3, four real roots in (0, 1).
2. The integration by parts of 58.1, and a toy case of Lemma 8 at order 3 with Δ_1 ≠ 0.
3. The bounds on polynomial defects: 0, 1, 3, 5, 7 for j = 4..8.
4. The Radau representation of (t − ρ)dt used in 58D, at 50 digits.
5. Session 57: n_1h − gm = 9W(W − V)(Y − V)², the elimination, and the values at Y = 2W.

```python
import sympy as sp
import mpmath as mp

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t = sp.symbols('t')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
I01 = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))

# 1. Radau facts
check('int K = 1, K(0) = 25, K(1) = 5',
      I01(K) == 1 and K.subs(t, 0) == 25 and K.subs(t, 1) == 5)
check('t*D is orthogonal to P_3', all(I01(t*D*t**k) == 0 for k in range(4)))
check('t*D is not orthogonal to t^4', I01(t*D*t**4) != 0)
rts = sp.real_roots(sp.Poly(126*D, t))
check('D has four real roots, all in (0,1)',
      len(rts) == 4 and all(0 < sp.N(r, 30) < 1 for r in rts))

# 2. Lemma 8: integration by parts, and a toy case at order 3
ok = True
for r in range(1, 8):
    for n in range(0, 9 - r):
        lhs = I01(t**(r - 1)*t**(n + 1)/(n + 1))
        rhs = R(1, r)*(R(1, n + 1) - R(1, n + r + 1))
        ok = ok and (lhs == rhs)
check('int t^(r-1) int_0^t V = (1/r)(int V - int t^r V) on monomials', ok)

u, v = sp.symbols('u v')
b2 = (3*v - 2)/(6*u*(v - u)); b3 = (2 - 3*u)/(6*v*(v - u)); b1 = 1 - b2 - b3
a32 = v*(v - u)/(u*(2 - 3*u))
A = sp.Matrix([[0, 0, 0], [u, 0, 0], [v - a32, a32, 0]])
b = sp.Matrix([[b1, b2, b3]]); c = sp.Matrix([0, u, v]); one = sp.Matrix([1, 1, 1])
c2 = c.multiply_elementwise(c)
z0 = lambda e: sp.simplify(e) == 0
check('toy: three-stage family has order 3',
      z0((b*one)[0] - 1) and z0((b*c)[0] - R(1, 2)) and z0((b*c2)[0] - R(1, 3))
      and z0((b*A*c)[0] - R(1, 6)))
D1 = b*A - sp.Matrix([[b[i]*(1 - c[i]) for i in range(3)]])
D2 = sp.Matrix([[b[i]*c[i] for i in range(3)]])*A \
     - sp.Matrix([[b[i]*(1 - c[i]**2)/2 for i in range(3)]])
check('toy: Delta_1 kills 1 and c; Delta_2 kills 1',
      z0((D1*one)[0]) and z0((D1*c)[0]) and z0((D2*one)[0]))
check('toy: Delta_1 != 0 at (u, v) = (1/3, 2/3)',
      any(sp.simplify(e.subs({u: R(1, 3), v: R(2, 3)})) != 0 for e in D1))

# 3. polynomial defects: p in P_j, p(0) = 0, p orthogonal to P_(8-j)
dims = []
for j in range(4, 9):
    rows = [[R(1, i + k + 1) for i in range(1, j + 1)] for k in range(0, 9 - j)]
    dims.append(j - sp.Matrix(rows).rank())
print('bounds on pi_4..pi_8:', dims, flush=True)
check('pi_j <= 0, 1, 3, 5, 7 for j = 4..8', dims == [0, 1, 3, 5, 7])

# 4. Radau rule and the measure (t - rho) dt
mp.mp.dps = 50
nodes = [mp.mpf(0)] + [mp.mpf(str(sp.N(r, 60))) for r in rts]
V = mp.matrix(5, 5); rhs = mp.matrix(5, 1)
for k in range(5):
    rhs[k] = mp.mpf(1)/(k + 1)
    for j in range(5):
        V[k, j] = nodes[j]**k
om = mp.lu_solve(V, rhs)
tol = mp.mpf(10)**(-40)
check('Radau: weight at 0 is 1/25, all weights positive',
      abs(om[0] - mp.mpf(1)/25) < tol and all(om[j] > 0 for j in range(5)))
check('Radau: exact to degree 8',
      max(abs(sum(om[j]*nodes[j]**k for j in range(5)) - mp.mpf(1)/(k + 1))
          for k in range(9)) < tol)
ok = True
for a in range(1, 5):
    rho = nodes[a]
    for k in range(8):
        lhs = sum(om[j]*(nodes[j] - rho)*nodes[j]**k for j in range(5) if j != a)
        ok = ok and abs(lhs - (mp.mpf(1)/(k + 2) - rho/(k + 1))) < tol
check('(t - rho) dt on P_7 is carried by the other four Radau nodes, for each rho', ok)

# 5. session 57, stage 8
W, Y, Vv = sp.symbols('W Y V')
n1 = -4*Y**2 + 5*W*Y + 3*Vv*Y - 3*Vv*W
h = 3*Y*W + W*Vv - 2*Y*Vv
g = -3*Vv**2 + 4*(W + Y)*Vv - 6*W*Y
m = 2*Y**2 - W*Y - 3*W*Vv
check('n1*h - g*m = 9 W (W - V) (Y - V)^2',
      sp.expand(n1*h - g*m - 9*W*(W - Vv)*(Y - Vv)**2) == 0)
Vs = sp.solve(m, Vv)[0]
check('m = 0 gives n1 = Y (2Y - 3W)(Y - 2W)/W',
      sp.simplify(n1.subs(Vv, Vs) - Y*(2*Y - 3*W)*(Y - 2*W)/W) == 0)
check('at Y = 2W: V = Y', sp.simplify(Vs.subs(Y, 2*W) - 2*W) == 0)
check('at Y = 2W: g = -3 (V - 2W)^2 and n1 = 3 W (V - 2W)',
      sp.expand(g.subs(Y, 2*W) + 3*(Vv - 2*W)**2) == 0
      and sp.expand(n1.subs(Y, 2*W) - 3*W*(Vv - 2*W)) == 0)

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** Every line is PASS and the script ends with ALL PASS. This confirms the constants used in 58.1, 58B and 58D, and the stage-8 algebra of 57A(c) and (d).

**Refuting outcomes.**
- A FAIL in part 1 or 4: a wrong Radau constant. 58B(c) uses only K(1) ≠ 0, and 58D uses part 4.
- A FAIL in part 2: the proof of 58.1(a) has a slip.
- A FAIL in part 5: 57A(c) or (d) is wrong, and Script BI's part 4 then means nothing.

The script does not test Theorems 58A and 58B themselves. They are linear-algebra arguments, and no stored tableau has Δ_1 ≠ 0.

**Expected running time.** A few seconds.


---

<!-- session 59, 2026-12-11 11:59, 14 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BF, BG, BH, BI and BJ were not given to me, so the leaves they decide stay "pending".

**Main result: half of L-F reduces to the D(1) analysis (Theorem 59A).**
- Let a 12-stage method of order 9 have c_12 = 1 and δ := Δ_1 ≠ 0.
- Replace row 12 of A by a_12 − δ/b_12.
- The new tableau is explicit and has the same b, the same c, the same rows 1 to 11 and the same expression vectors of degree ≤ 8. So it has order 9, the same E_j, D_j, W_j, N_j, and the same M, z, m and leaf.
- It satisfies D(1).

So every leaf that is empty under D(1) is empty for all methods with c_12 = 1, and D(1) itself forces c_12 = 1. **Leaf L-F is exactly the case c_12 ≠ 1.** Session 58's plan step 3 (concentrated δ with c_12 = 1) needs no work.

**Answer to the brief's question "in which rows is D(1) forced".** D(1) is never forced as such: where c_12 = 1 and N_7 has a nonzero row vanishing at stage 12, there are gauge copies without D(1). The right question is in which rows c_12 = 1 is forced. Partial answer (Proposition 59C): c_12 ≠ 1 needs either a lower stage that shares the node c_12 and carries δ, or δ on at least nine node values (session 58's lock).

**Master table** (12 stages, order 9). "c_12 = 1" replaces "D(1)" throughout, by 59A.

| Row | Status when c_12 = 1 | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3, z ≤ 1; M = 2, z ≤ 1 | excluded | Fang Thms 2, 4 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty except (X1-67) at two pairs | 34A–42A, 54A; BF pending |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5, b_1 ≠ 0; z = 6, b_1 ≠ 0, T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 4, (Sep) | empty: proof | 55A–56B |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 5 | one rigid configuration; closed test | 57A; BI pending |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 2; (X6) | open | — |
| L-W4, b_1 = 0 | open | 44.3, 49.1 |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| **any row, c_12 ≠ 1 (L-F)** | open; only Theorem D's row is empty | 58B, 58C, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **Session 58 [CHECKED]:** 58.1, 58.2, 58A (a) to (f), 58B (a) to (e), 58C (i) and (ii). No error. 58C(i) is now superseded by 59A. I did not re-derive 58D.
- **Lemma 59.1 (gauge) [PROOF]** (any s, any order p ≥ 2). If ρ ∈ Ann(E_{p−2}) and u vanishes at and below the top of ρ, then A + uρᵀ has the same c, the same expressions of degree ≤ p − 1 and the same order.
- **Theorem 59A (normalization) [PROOF]** (any s, p ≥ 2, b_s ≠ 0, c_s = 1).
- **Corollary 59B [PROOF]:** transfer of every D(1) result to c_12 = 1, and L-F = {c_12 ≠ 1}.
- **Proposition 59C [PROOF; item (b) for rows M = 1, 2 rests on 58C]:** the frame of c_12 ≠ 1. With w = c_12:
  - (a) δ_12 = −b_12(1 − w) ≠ 0; N_7 ≠ 0, e_12 ∉ E_7, dim E_7 ≤ 11.
  - (b) Either δ sits on at least nine node values, or a stage j ≤ 11 has c_j = w and δ_j ≠ 0. In rows M = 1 and M = 2 the second holds.
  - (c) With φ̄ the mean of φ on [w, 1], Δ_φ − φ̄δ vanishes at stage 12. The D(1) column identities hold with 𝒬 replaced by 𝒬_w = {cubics with ∫_w^1 φ = 0}. N_4 = 𝒩 ⊕ ℝδ and dim 𝒩 = 6 − dim D_4 ≤ 3.
  - (d) δ is defined only modulo the rows of N_7 vanishing at stage 12.
  - (e) Fold: if the carriers of δ at node w are a pair {j, 12} and δ sits on ν ≤ 3 node values, then stages 1 to 11 with weights b + b_12(e_j − e_12) form an 11-stage method of order 9 − ν with Δ̃_1 = δ − δ^(w) − b_12(a_12 − a_j).

**What "transfer" means exactly.** A statement proved for 12-stage order-9 methods with D(1) holds for every method with c_12 = 1 if it speaks only of b, c, rows 1 to 11 of A, E_j, D_j, W_j, N_j (j ≤ 8), or of non-existence. A statement about Δ_r (r ≥ 2) holds for Δ_r − Δ_1. A statement about row 12 holds for a_12 − Δ_1/b_12.

**Where 12 stages is used.** Nowhere in 59.1 and 59A. In 59C only through dim N_4 ≤ 4.

**Resting on.** Hand proofs. 59A uses only Lemma 8 (re-proved in 58.1) and b_12 ≠ 0 (Fang's Lemma 6; one line from Butcher's bound, given in 3.2). 59C(c) uses dim D_4 ≥ 3 (session 14, or Fang's Theorem 1). Script BK tests 59.1 and 59A exactly on random tableaux of orders 3, 4 and 5.

**"New".** 59A is not in the sources named in the brief. Whether it is classical is for the mathematician to say.

**Agenda.**
- R, A, B, C, D: settled.
- D2: unchanged, BF pending.
- E: unchanged from session 57, BI pending.
- F: c_12 = 1 settled by reduction (59A). c_12 ≠ 1 is open and framed (58B, 58C, 59C).
- H: as in session 58.
- G: stands as sessions 52 + 53 + this table; reissue in session 62.

**Plan** (about four sessions after this one).
- 60: E, L-W4 with b_1 = 0.
- 61: F with c_12 ≠ 1 (fold and 𝒬_w), or one more E piece.
- 62: G in full.
- 63: buffer and corrections.

**Where session 60 should start (L-W4, b_1 = 0).**
1. With b_1 = 0 and c_12 = 1, five weighted node values are possible only as the right Radau rule [SKETCH]: the node polynomial (t − 1)q(t) must be orthogonal to cubics, so q is the quartic orthogonal for the weight 1 − t, and the nodes are 1 − ρ_i. This matches session 53's D(1 − 2u) = 0.
2. Then follow session 53's twin-functional lead, starting with M = 0, Z = {1, 2}.

**Where the F work should start (c_12 ≠ 1).**
1. Is dim 𝒩 = 3 here, that is, does 13A survive with 𝒬_w in place of 𝒬?
2. The fold of 59C(e) with ν = 1: an 11-stage order-8 method with Δ̃_1 = −b_12(a_12 − a_j) ∈ N_6.

```json
{"session": 59, "item": "F",
 "verdict": "Leaf L-F: the half c_12 = 1 is reduced to the D(1) analysis (Theorem 59A, hand proof, any s and any order): if c_s = 1 and b_s != 0, replacing row s of A by a_s - Delta_1/b_s gives an explicit method with the same b, c, rows 1..s-1, the same expression vectors of degree <= p-1, hence the same order, the same E_j, D_j and leaf, and with D(1). So every leaf empty under D(1) is empty for all methods with c_12 = 1, and L-F is exactly c_12 != 1. Frame of c_12 != 1 (Proposition 59C): Delta_1(12) != 0, dim E_7 <= 11, either Delta_1 on >= 9 node values or a lower stage shares the node c_12 and carries Delta_1 (always in rows M = 1, 2); column identities hold on cubics with zero mean over [c_12, 1]; a pair {j,12} folds to an 11-stage method of order 9 - nu. Session 58 checked, no error. Nothing run; Script BK tests 59A exactly on random tableaux.",
 "status": {"R": "settled: 53A stands; 54A-58C checked", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: L-W4 z = 6, b_1 != 0, |T| = 5, m = 5 reduced to a closed test (Script BI pending); open: |T| = 5 with m = 2, (X6), L-W4 with b_1 = 0, L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 settled by reduction to D(1) (59A); c_12 != 1 open, framed (58B, 58C, 59C)", "G": "stands (session 52 + 53 + this table); reissue in session 62", "H": "in progress: Lemma 8, Lemma 5 and five excluded rows proved (58.1, 58.2, 58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "E: L-W4 with b_1 = 0 (right-Radau count, then session 53's twin functional); then F with c_12 != 1",
 "all_settled": false}
```

## 2. Check of the previous session

**58.1 [CHECKED].**
- (a) Δ_r·v = b·(c^{r−1}∘Av) − (1/r)b·v + (1/r)b·(c^r∘v). For deg v ≤ 8 − r all three vectors have degree ≤ 8. With F = ∫_0^t V, integration by parts gives ∫t^{r−1}F = (1/r)∫V − (1/r)∫t^rV, so the sum is zero.
- (b) Let k be the top weighted stage off node 1. Then Δ_1(k) − Δ_2(k) = Σ_{j>k} b_j(1 − c_j)a_jk − b_k(1 − c_k)(1 − (1 + c_k)/2). The sum is empty of nonzero terms, and what is left is −b_k(1 − c_k)²/2 ≠ 0.

**58.2 [CHECKED].** For u, u′ ∈ D_4 and deg p ≤ 4, the vectors u∘u′ and u∘p(c) are defects of degree ≤ 8. So W_4 is isotropic and lies in P^⊥, which has signature (n_+ − 5, n_−).

**58A [CHECKED].**
- (c), (d), (e): τ|_J, then τ and cτ, then τ, cτ and c²τ are independent members of W_4. With 2 dim W_4 ≤ |J| − 5 this gives |J| ≥ 7, 9, 11.
- (e): τ² ∈ D_4, so τ²|_J ∈ τP_2(c)|_J and τ = Q(c) on S.
- (f): b·(τ∘c^k) = 0 for k ≤ 6 is a Vandermonde system on M ≤ 7 nodes.

**58B [CHECKED].**
- dim N_4 = 7 − dim D_4 ≤ 4, because π_4 = 0.
- The four rows c^mδ lie in N_4, and a cubic with four roots is zero, so N_4 = δP_3(c).
- At stage 12, δ_12 = −b_12(1 − c_12), and b_12K(c_12) = v(c_12)δ_12. At c_12 = 1 this reads 5b_12 = 0.
- (e) is (b) read at one stage.

**58C(ii) [CHECKED].** For ν_δ ≥ 5: tw_τ and t²w_τ agree with cubics on five points, so deg w_τ ≤ 1. Every δ-node other than the root of w_τ carries a stage i ≥ 2 with b_iτ_i ≠ 0, which gives M ≥ ν_δ − 1.

**58C(i).** It is correct. Theorem 59A below shows more: c_12 = 1 with δ ≠ 0 is a gauge copy of a D(1) method. No error found.

## 3. Work

### 3.1 Lemma 59.1: the gauge [PROOF]

**Setting.** (A, b, c) is explicit with s stages and order p ≥ 2. E_j is the span of the expression vectors of degree ≤ j. For a nonzero row ρ, top(ρ) is the highest stage where ρ is nonzero.

**Statement.** Let ρ ∈ Ann(E_{p−2}), and let u be a column vector with u_i = 0 for i ≤ top(ρ). Put A′ = A + uρᵀ. Then:
- (a) A′ is strictly lower triangular and A′1 = c.
- (b) Every expression of degree ≤ p − 1 has the same value for A′ as for A. So (A′, b, c) has order ≥ p, and the spaces E_j and D_j for j ≤ p − 1 are unchanged.
- (c) For every polynomial φ, Δ′_φ = Δ_φ + (b·(φ(c)∘u))ρ. Here Δ_φ = (b∘φ(c))A − b∘Φ(c) with Φ(t) = ∫_t^1 φ.

**Proof.**
- (a) The entry u_iρ_j is nonzero only if i > top(ρ) ≥ j. Since 1 ∈ E_0 ⊂ E_{p−2} (this is where p ≥ 2 is used), ρ·1 = 0 and A′1 = A1.
- (b) Induction on the degree. An expression of degree n ≤ p − 1 is a product of factors A(v_l) with deg v_l ≤ n − 1 ≤ p − 2. By induction each v_l is unchanged, so it lies in E_{p−2}. Then A′v_l = Av_l + u(ρ·v_l) = Av_l. The order conditions of order ≤ p are b·v = ∫(interpretation) for expressions of degree ≤ p − 1, and b is unchanged.
- (c) (b∘φ(c))A′ = (b∘φ(c))A + ((b∘φ(c))·u)ρ. ∎

**Remark.** At 12 stages and order 9 the gauge space is N_7 = Ann(E_7). In every leaf where the notebook proved N_7 = 0 (for example 43A(e)), the method is rigid in this sense.

### 3.2 Theorem 59A: normalization to D(1) [PROOF]

**Statement.** Let (A, b, c) be explicit with s stages and order p ≥ 2, with b_s ≠ 0 and c_s = 1. Put δ = Δ_1 = bA − b∘(1 − c), and let A′ be A with row s replaced by a_s − δ/b_s. Then:
- (a) (A′, b, c) is explicit and has order ≥ p. It has the same b, the same c, the same rows 1 to s − 1, and the same expression vectors of degree ≤ p − 1.
- (b) (A′, b, c) satisfies D(1).
- (c) Δ′_r = Δ_r − δ for every r. In general Δ′_φ = Δ_φ − φ(1)δ.
- (d) Conversely, the methods with c_s = 1 that share (b, c, rows 1 to s − 1) and all expressions of degree ≤ p − 1 with a given D(1) method are exactly A′ + e_sρᵀ/b_s with ρ ∈ Ann(E_{p−2}) and ρ_s = 0. Such a method has Δ_1 = ρ.

**Proof.**
- δ ∈ Ann(E_{p−2}). This is 58.1(a) with r = 1: for deg v ≤ p − 2 the three vectors Av, v and c∘v have degree ≤ p − 1.
- δ_s = −b_s(1 − c_s) = 0, because column s of A is zero. So top(δ) < s when δ ≠ 0.
- Apply Lemma 59.1 with ρ = δ and u = −e_s/b_s. This gives (a).
- By 59.1(c) with φ = 1, Δ′_1 = δ + (b·u)δ = δ − δ = 0. This gives (b).
- By 59.1(c) again, (b·(φ(c)∘u)) = −φ(c_s) = −φ(1). This gives (c).
- (d) If A = A′ + e_sρᵀ/b_s, then bA = bA′ + ρ, so Δ_1 = ρ. The row ρ must kill E_{p−2} by Lemma 8 and has ρ_s = 0. Conversely, Lemma 59.1 applies to every such ρ. ∎

**The input b_12 ≠ 0** [PROOF, given Butcher's bound]. If b_12 = 0, stage 12 is used by no stage and by no weight. Deleting it leaves an 11-stage method of order 9, which Butcher's bound forbids.

**Where one might doubt the proof.** Only in the claim that order p is equivalent to the conditions on expressions of degree ≤ p − 1. This is the definition used throughout the notebook and in Fang's paper. Script BK tests the whole statement on rooted trees, without the expression language.

### 3.3 Corollary 59B: what the normalization does to the case analysis [PROOF]

**(i) Transfer.** Let 𝒞 be a class of 12-stage order-9 methods defined by conditions on b, c, rows 1 to 11 of A, and the spaces E_j, D_j, W_j, N_j for j ≤ 8. If 𝒞 contains no method with D(1), it contains no method with c_12 = 1.

*Proof.* A member with c_12 = 1 normalizes to a member with D(1), by 59A(a) and (b). ∎

Every row of Fang's table and every leaf of the notebook is such a class:
- M, z, S, B, T = supp τ and m depend on b, c and τ ∈ E_2;
- dim W_4 and dim D_j depend on E_j and D_j;
- the shapes (α), (α3) and the node patterns are conditions on c and on rows 2 to 6 of A.

**(ii) The general theorems.** Theorem S, Corollary 1, 13A (dim D_4 = 3), 42B (dim D_5 ≤ 5) and 43.3 hold for every 12-stage order-9 method with c_12 = 1, with Δ_r read as Δ_r − Δ_1. In particular the squeeze dim L_j + dim D_j ≤ j + 2 needs c_12 = 1 only.

**(iii) The remaining case.** D(1) with b_12 ≠ 0 gives c_12 = 1 (squeeze note, first line of the proof of Theorem S). So:
- a method with D(1) exists ⇔ a method with c_12 = 1 exists;
- L-F, the case that needs separate work, is exactly c_12 ≠ 1.

**(iv) Consistency with session 58.** The lock 58B needs c_12 ≠ 1, so it lies wholly in the remaining case. Under c_12 = 1, Δ_1 is a row of N_7 vanishing at stage 12. It then sits on at most three node values, because 𝒩 has dimension 3 by 13A applied to the normalized method. This is 58C(i) again.

**A complete proof of non-existence now needs:**
1. every row of the master table empty for c_12 = 1 (the D(1) programme, as before);
2. the case c_12 ≠ 1.

### 3.4 Proposition 59C: the frame of c_12 ≠ 1

**Setting F′.** 12 stages, order 9, w := c_12 ≠ 1, δ = Δ_1. A δ-node is a node value at which some stage carries δ, and ν_δ is their number.

**(a) [PROOF]** δ_12 = −b_12(1 − w) ≠ 0, and Δ_φ(12) = −b_12∫_w^1 φ for every polynomial φ. Since δ ∈ N_7: N_7 ≠ 0, dim E_7 ≤ 11, and e_12 ∉ E_7.

*Proof.* Column 12 of A is zero. If e_12 ∈ E_7, then δ·e_12 = δ_12 = 0. ∎

**(b) [PROOF; the last sentence given 58C(ii) and E_5 ≠ E_4]** If ν_δ ≤ 8, all node sums of δ vanish, so some stage j ≤ 11 has c_j = w and δ_j ≠ 0. If no lower stage shares the node w, then ν_δ ≥ 9, the lock 58B holds, and M = 0 or M ≥ 8. In rows M = 1 and M = 2 we have ν_δ ≤ 3, so the node w is repeated.

*Proof.* δ kills 1, c, …, c⁷. On at most eight node values the Vandermonde matrix forces every node sum to vanish. The sum at node w contains δ_12 ≠ 0. ∎

**(c) [PROOF, given dim D_4 ≥ 3]** Put 𝒩 = {ρ ∈ N_4 : ρ_12 = 0}. Then N_4 = 𝒩 ⊕ ℝδ and dim 𝒩 = 6 − dim D_4 ≤ 3. For a cubic φ let φ̄ = (1 − w)^{−1}∫_w^1 φ. Then Δ_φ − φ̄δ ∈ 𝒩. On the 3-dimensional space 𝒬_w = {φ ∈ P_3 : ∫_w^1 φ = 0}, the map φ ↦ Δ_φ goes into 𝒩, and for every column i

Δ_φ(i) = Σ_{t>i} b_tφ(c_t)a_ti − b_i∫_{c_i}^1 φ.

*Proof.* Δ_φ is linear in φ, Δ_1 = δ, and Δ_φ ∈ N_4 for cubics. Evaluate at stage 12 with (a). ∎

*Reading.* This is the D(1) frame with two changes. The space 𝒬 (cubics vanishing at 1) becomes 𝒬_w, and for w → 1 the mean φ̄ tends to φ(1). The sum over t now includes t = 12, with the factor φ(w). The top arguments of the notebook used that stage 12 drops out of the column identity; here it does not. Whether dim 𝒩 = 3 (the analogue of 13A) is open.

**(d) [PROOF]** Let N_7⁰ = {ρ ∈ N_7 : ρ_12 = 0}. Then N_7 = N_7⁰ ⊕ ℝδ, and for every ρ ∈ N_7⁰ the method A + λe_12ρᵀ is gauge-equivalent with Δ_1 = δ + λb_12ρ. So only the class of δ modulo N_7⁰ is an invariant.

*Proof.* Lemma 59.1 with u = λe_12, which is allowed because top(ρ) < 12. ∎

**(e) Fold [PROOF]** Let δ sit on ν ≤ 3 node values, and let the carriers of δ at node w be exactly {j, 12}. Put ε = e_j − e_12 and k = a_12 − a_j. Then:
- ε ∈ N_{8−ν} and k ∈ N_{7−ν}, with k ≠ 0;
- (bA)_j = (b_j + b_12)(1 − w);
- stages 1 to 11 with the weights b̃ = b + b_12ε form an explicit 11-stage method of order ≥ 9 − ν, with Δ̃_1 = δ − δ^(w) − b_12k.

For ν = 1 this is an 11-stage method of order 8, the minimal stage number, with Δ̃_1 = −b_12k.

*Proof.*
- The piece δ^(w) = L(c)∘δ, with L the Lagrange polynomial of degree ν − 1, lies in N_{8−ν}. It has zero sum, so δ^(w) = b_12(1 − w)ε.
- k = −εA lies in N_{7−ν}, and k ≠ 0 because no two rows are equal (Fang's Lemma 6).
- δ_j = b_12(1 − w) is the second item.
- b̃_12 = 0, and b̃·v = b·v for v ∈ E_{8−ν}.
- b̃A − b̃∘(1 − c) = δ + b_12(a_j − a_12) − b_12(1 − w)ε. ∎

**Comment on (e).** It turns the pair case of c_12 ≠ 1 into a question about methods one stage and one or more orders lower that lack D(1). I record it as a lead and have not followed it.

### 3.5 A caution from order 5 [recollection, tested by Script BK part 2]

Minimal-stage methods with c_s ≠ 1 exist at lower order. Nyström's 6-stage method of order 5, as I remember its coefficients, has c_6 = 4/5. So no general principle can remove the case c_12 ≠ 1, and it has to be treated by the structure of order 9 at 12 stages. Script BK checks the remembered coefficients and prints its Δ_1. If the coefficients are wrong, the script says so and the remark falls; nothing else depends on it.

### 3.6 Remaining sessions

Session 60 does L-W4 with b_1 = 0. Session 61 does c_12 ≠ 1, or one more E piece. Session 62 reissues G in full, with "c_12 = 1" in place of "D(1)" and with L-F defined as c_12 ≠ 1. Session 63 is the buffer.

## 4. Computations to run

### Script BK

**Purpose.**
1. An exact test of Lemma 59.1 and Theorem 59A on random rational tableaux, independent of the expression language. It works with rooted trees, the stage vectors g(t) and the conditions b·g(t) = 1/γ(t).
   - For p = 3, 4, 5 it draws a random explicit A with s = (number of trees of order ≤ p) + 1 stages and c_s = 1, and solves the order conditions for b with b_s = 1/7.
   - It checks Δ_1 ≠ 0, Δ_1(s) = 0, and that Δ_1 kills g(t) for |t| ≤ p − 1.
   - It normalizes row s and checks: same c, same g(t) for |t| ≤ p, order p, and D(1).
   - It prints how many trees of order p + 1 change (information only).
2. Information only: Nyström's 6-stage method of order 5 with c_6 = 4/5, as remembered.

```python
import random
import sympy as sp

R = sp.Rational
OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# rooted trees as nested tuples of children, in a canonical order
TR = {1: [()]}
def forests(m, mk):
    if m == 0:
        yield ()
        return
    for size in range(min(m, mk[0]), 0, -1):
        lst = TR[size]
        top = len(lst) - 1 if size < mk[0] else min(mk[1], len(lst) - 1)
        for idx in range(top, -1, -1):
            for rest in forests(m - size, (size, idx)):
                yield (lst[idx],) + rest
for n in range(2, 7):
    TR[n] = list(forests(n - 1, (n - 1, 10**9)))
check('tree counts 1, 1, 2, 4, 9, 20',
      [len(TR[n]) for n in range(1, 7)] == [1, 1, 2, 4, 9, 20])

def tsize(t):
    return 1 + sum(tsize(ch) for ch in t)
def tgamma(t):
    g = tsize(t)
    for ch in t:
        g *= tgamma(ch)
    return g
def matvec(A, v):
    return [sum((A[i][j]*v[j] for j in range(i)), R(0)) for i in range(len(A))]
def gvec(t, A):
    v = [R(1)]*len(A)
    for ch in t:
        w = matvec(A, gvec(ch, A))
        v = [v[i]*w[i] for i in range(len(A))]
    return v
def dot(x, y):
    return sum((x[i]*y[i] for i in range(len(x))), R(0))
def delta1(A, b, c):
    s = len(A)
    return [sum((b[i]*A[i][j] for i in range(s)), R(0)) - b[j]*(1 - c[j])
            for j in range(s)]
def has_order(A, b, p):
    return all(dot(b, gvec(t, A)) == R(1, tgamma(t))
               for n in range(1, p + 1) for t in TR[n])

def trial(p, seed):
    rnd = random.Random(seed)
    trees = [t for n in range(1, p + 1) for t in TR[n]]
    s = len(trees) + 1
    found = False
    for attempt in range(50):
        A = [[R(0)]*s for _ in range(s)]
        for i in range(1, s):
            for j in range(i):
                A[i][j] = R(rnd.randint(-4, 4), rnd.randint(1, 4))
        A[s-1][0] += 1 - sum(A[s-1])
        c = [sum(A[i]) for i in range(s)]
        G = [gvec(t, A) for t in trees]
        M = sp.Matrix(G + [[R(0)]*(s - 1) + [R(1)]])
        rhs = sp.Matrix([R(1, tgamma(t)) for t in trees] + [R(1, 7)])
        if M.rank() < s:
            continue
        b = list(M.LUsolve(rhs))
        d = delta1(A, b, c)
        if any(x != 0 for x in d):
            found = True
            break
    tag = 'p=%d, s=%d, seed=%d: ' % (p, s, seed)
    check(tag + 'a tableau with Delta_1 != 0 was drawn', found)
    if not found:
        return
    check(tag + 'c_s = 1, b_s != 0, order p',
          c[-1] == 1 and b[-1] != 0 and has_order(A, b, p))
    check(tag + 'Delta_1(s) = 0', d[-1] == 0)
    low = [t for n in range(1, p) for t in TR[n]]
    check(tag + 'Delta_1 kills g(t) for |t| <= p-1 (Lemma 8)',
          all(dot(d, gvec(t, A)) == 0 for t in low))
    A2 = [row[:] for row in A]
    for j in range(s):
        A2[s-1][j] = A[s-1][j] - d[j]/b[-1]
    check(tag + 'normalized tableau is explicit with the same c',
          A2[s-1][s-1] == 0 and [sum(r) for r in A2] == c)
    check(tag + 'g(t) unchanged for |t| <= p',
          all(gvec(t, A2) == gvec(t, A) for t in trees))
    check(tag + 'normalized tableau has order p', has_order(A2, b, p))
    check(tag + 'normalized tableau has D(1)',
          all(x == 0 for x in delta1(A2, b, c)))
    if p + 1 <= 6:
        ch = sum(1 for t in TR[p + 1] if gvec(t, A2) != gvec(t, A))
        print('INFO  ' + tag + 'trees of order p+1 whose g changes: %d of %d'
              % (ch, len(TR[p + 1])), flush=True)

for p in (3, 4, 5):
    for seed in (1, 2):
        trial(p, seed)

# part 2 (information only): Nystrom's 6-stage method of order 5, as remembered
A = [[R(0)]*6 for _ in range(6)]
A[1][0] = R(1, 3)
A[2][0], A[2][1] = R(4, 25), R(6, 25)
A[3][0], A[3][1], A[3][2] = R(1, 4), R(-3), R(15, 4)
A[4][0], A[4][1], A[4][2], A[4][3] = R(2, 27), R(10, 9), R(-50, 81), R(8, 81)
A[5][0], A[5][1], A[5][2], A[5][3] = R(2, 25), R(12, 25), R(2, 15), R(8, 75)
b = [R(23, 192), R(0), R(125, 192), R(0), R(-27, 64), R(125, 192)]
c = [sum(r) for r in A]
if has_order(A, b, 5):
    d = delta1(A, b, c)
    print('INFO  Nystrom: order 5 confirmed, c =', c, flush=True)
    print('INFO  Nystrom: Delta_1 =', d, flush=True)
    print('INFO  Nystrom: c_6 != 1 and Delta_1(6) != 0:',
          c[-1] != 1 and d[-1] != 0, flush=True)
else:
    print('INFO  Nystrom: remembered coefficients do not give order 5; part skipped',
          flush=True)

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** Every line of part 1 is PASS and the script ends with ALL PASS. This confirms Lemma 59.1 and Theorem 59A at orders 3, 4 and 5 on six random tableaux, in exact arithmetic and with the tree form of the order conditions.

**Refuting outcomes.**
- A FAIL on "Delta_1 kills g(t)": the proof of 58.1(a), or my use of it at general p, is wrong.
- A FAIL on "g(t) unchanged" or on "normalized tableau has order p": Lemma 59.1(b) is wrong, and with it Corollary 59B and the redefinition of L-F.
- A FAIL on "normalized tableau has D(1)": 59A(b) is wrong.
- A FAIL on "a tableau with Delta_1 != 0 was drawn": the test was vacuous and must be rerun with other seeds. It refutes nothing.

Part 2 prints INFO lines only. If it reports "part skipped", the remark of 3.5 has no support and should be dropped from G.

The script does not test Proposition 59C. No stored tableau has c_s ≠ 1, and its proofs are short linear algebra.

**Expected running time.** Under one minute. The largest case has s = 18 with exact rationals.


---

<!-- session 60, 2026-12-11 12:11, 12 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BF, BG, BH, BI, BJ and BK were not given to me, so the leaves they decide stay "pending".

**Main result (Theorem 60A): leaf L-W4 with b_1 = 0, z = 7, and every zero-weight stage other than stage 1 in T = supp τ, is empty.**
- The proof is by hand, uniform in m, and rests on two exact facts about the Radau quartic D that Script BL certifies.
- z = 7 means five weighted stages. Their nodes are then the right-Radau nodes 1 and 1 − ξ with D(ξ) = 0; b_1 = 0, M = 0 and W_4 = 0 follow.
- The top weighted node is a root of the quadratic Q (τ = Q(c) on T for m ≥ 3; Q = the T-node polynomial for m ≤ 2).
- The second weighted node is a root of Q too, unless two roots of D are in ratio 3 : 2, which is false.
- Then Δ_2, Δ_3, Δ_4 all vanish at the third weighted stage, which forces 3h² − 4(a + b)h + 6ab = 0 for three distinct roots a, b, h of D. This is false; the smallest value among the 12 cases is −0.0073 by my hand evaluation.
- The same argument reproduces the shape of 48B (Q = γ(t − y_1)(t − y_2) and (E3)) for b_1 ≠ 0, which I take as a consistency check.

**Master table** (12 stages, order 9, c_12 = 1; by 59A this is the same as D(1)).

| Row | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3, z ≤ 1; M = 2, z ≤ 1 | excluded | Fang Thms 2, 4 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty except (X1-67) at two pairs | 34A–42A, 54A; BF pending |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | open: framed | 49A–C |
| L-W4, z = 4; z = 5, b_1 ≠ 0; z = 6, b_1 ≠ 0, T = Z | empty: proof + exact computation | 44–52; AY, AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 4, (Sep) | empty: proof | 55A–56B |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 5 | one rigid configuration; closed test | 57A; BI pending |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5, m = 2; (X6) | open | — |
| **L-W4, b_1 = 0, z = 7, Z = {1} ∪ T** | **empty: proof + two exact facts** | 60A; BL pending |
| L-W4, b_1 = 0: z = 7 with Z_0 ≠ ∅; z = 5, 6 | open: framed | 60.1–60.3, 60B |
| M = 1, z = 0; M = 1, z = 1 | empty | 27A–32A, 40A, AD–AF; 53A |
| M = 1, z ≥ 2, m = 1 | open: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | open except z = 2 with 12 ∉ S | 20B |
| any row, c_12 ≠ 1 (L-F) | open; only Theorem D's row is empty | 58B, 58C, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session** (12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0).
- **Session 59 [CHECKED]:** 59.1 (a)–(c), 59A (a)–(c), 59C (a), (b), (c), (e). No error.
- **Lemma 60.1 [PROOF].** z = 7 forces the five weighted nodes to be 1 and 1 − ξ_i (D(ξ_i) = 0), pairwise distinct. Hence b_1 = 0, no weighted stage at node 0, M = 0, W_4 = 0 and dim W_j ≤ j − 4.
- **Lemma 60.2 (off-T lemma) [PROOF; for m ≥ 3 given 13A].** There is a nonzero Q of degree ≤ 2 such that, for every ρ ∈ N_n with ρ_12 Q(1) = 0, the row ρ∘Q(c) restricted to the stages off T kills c^j for j ≤ n − 2.
- **Lemma 60.3 (top three columns) [PROOF].** With k_3 < k_2 < k_1 the top weighted stages below 12, at nodes y_3, y_2, y_1:
  - (i) Δ_2(k_1) = b_{k_1}(1 − y_1)²/2 ≠ 0.
  - (ii) Δ_2(k_2) = Δ_3(k_2) = 0 forces 2(1 − y_2) = 3(1 − y_1).
  - (iii) Δ_2 = Δ_3 = Δ_4 = 0 at k_3 forces (E3): ∫_{y_3}^1 (t − 1)(t − y_1)(t − y_2) dt = 0.
- **Theorem 60A [PROOF, given 13A for m ≥ 3 and the exact facts (R1), (R2); NEEDS COMPUTATION for their exact certificate, Script BL].**
- **Proposition 60B [PROOF]:** the frame of what is left of z = 7.

**Where 12 stages is used.** In z = 7 ⇔ five weighted stages, and in 13A (dim D_4 = 3) for m ≥ 3.

**Resting on.** Hand proofs. 60A uses Lemma 8 (re-proved in 58.1), 13A (two hand proofs, sessions 13 and 17), and (R1), (R2). By 59A it holds for every method with c_12 = 1.

**Agenda.**
- R, A, B, C, D: settled.
- D2: unchanged; BF pending.
- E: in progress. New: L-W4 with b_1 = 0, z = 7, Z = {1} ∪ T is empty.
- F: unchanged (59A; c_12 ≠ 1 open, framed by 58B, 58C, 59C).
- H: unchanged (58.1, 58.2, 58A).
- G: stands as session 52 + session 53's 3.4 + the table above. **Reissue in session 61.**

**Plan** (about two sessions left).
- 61: G in full. Use the table above, the verdict lines of sessions 54 to 60, session 52's 3.2–3.4, "c_12 = 1" in place of "D(1)", and L-F = {c_12 ≠ 1}. I move G one session earlier than session 59 planned, because the budget estimate is uncertain.
- 62: buffer. One more E piece (below), and corrections to G.

**Where the next E piece should start (z = 7, Z_0 = Z′∖T ≠ ∅).**
1. By 60B, either a Z_0-stage has a node outside {0, y_1, …, y_4}, or the node sums of Δ_2∘Q(c) vanish on the five values. In the second case, either Q(y_1) = 0 or a Z_0-stage at node y_1 cancels Δ_2(k_1). The latter is session 55's "zero-weight copy of stage 11".
2. Then fold as in 56A. The weighted nodes are fixed numbers here, so every closed test is a finite evaluation.
3. For z = 5, 6 with b_1 = 0: the chain 45–50, with one weighted node fewer and no integral term in column 1. I could not see those proofs.

```json
{"session": 60, "item": "E",
 "verdict": "Leaf L-W4 with b_1 = 0: the sub-leaf z = 7 with every zero-weight stage other than stage 1 in T = supp tau is empty (Theorem 60A, hand proof, uniform in m; Script BL certifies its two exact facts, outcome unknown). z = 7 forces the five weighted nodes to be the right-Radau nodes 1 and 1 - xi (D(xi) = 0), hence b_1 = 0, M = 0, W_4 = 0. Off-T lemma: Delta_r * Q(c) on the stages off T kills c^j for j <= 6 - r, with tau = Q(c) on T (m >= 3) or Q the T-node polynomial (m <= 2). So the top weighted node is a root of Q; the second is too unless two roots of D are in ratio 3:2 (false); then Delta_2, Delta_3, Delta_4 vanish at the third weighted stage, forcing 3h^2 - 4(a+b)h + 6ab = 0 on three distinct roots of D (false; smallest value -0.0073 by hand). Open in L-W4 with b_1 = 0: z = 7 with a zero-weight stage off T, and z = 5, 6. Session 59 checked, no error. Nothing run.",
 "status": {"R": "settled: 53A stands; 54A-59C checked", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: L-W4 b_1 = 0, z = 7, Z = {1} + T empty (60A; BL pending); open: L-W4 b_1 = 0 with z = 7 and Z_0 nonempty or z = 5, 6; L-W4 z = 6, b_1 != 0, |T| = 5 (BI pending for m = 5; m = 2 and (X6) open); L-alpha3Z, L-L2, L-K, L-M1m3", "F": "in progress: c_12 = 1 settled by reduction to D(1) (59A); c_12 != 1 open, framed (58B, 58C, 59C)", "G": "stands (session 52 + 53 + the table of session 60); reissue in session 61", "H": "in progress: Lemma 8, Lemma 5 and five excluded rows proved (58.1, 58.2, 58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "G: reissue the synthesis in full in session 61; session 62 is the buffer (z = 7 with a zero-weight stage off T, from 60B)",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 59.1 [CHECKED].** Let ρ ∈ Ann(E_{p−2}) and u_i = 0 for i ≤ top(ρ).
- (a) u_iρ_j ≠ 0 needs i > top(ρ) ≥ j, so A′ = A + uρᵀ is strictly lower triangular. Since ρ·1 = 0, A′1 = c.
- (b) An expression of degree n ≤ p − 1 is a product of factors 1 or A(v_l), with Σ(1 + deg v_l) = n, so deg v_l ≤ p − 2. By induction v_l is unchanged and lies in E_{p−2}, so A′v_l = Av_l + u(ρ·v_l) = Av_l.
- (c) is one line.

**Theorem 59A [CHECKED].**
- δ = Δ_1 kills E_{p−2}: for deg v ≤ p − 2, δ·v = b·Av − b·v + b·(c∘v) = ∫F − ∫V + ∫tV with F = ∫_0^t V, and ∫_0^1 F = ∫V − ∫tV.
- δ_s = (bA)_s − b_s(1 − c_s) = 0.
- With u = −e_s/b_s: Δ′_1 = δ + (b·u)δ = 0, and Δ′_φ = Δ_φ − φ(1)δ.

**Proposition 59C [CHECKED], items (a), (b), (c), (e).**
- (a) δ_12 = −b_12(1 − w).
- (b) δ ∈ N_7 kills 1, …, c⁷, so on at most eight node values all node sums vanish.
- (c) dim N_4 = 12 − (dim D_4 + 5), and δ_12 ≠ 0 splits off one dimension.
- (e) b̃A − b̃∘(1 − c) = δ + b_12(a_j − a_12) − b_12(1 − w)ε, and δ^(w) = b_12(1 − w)ε.
- I did not re-derive (d) beyond noting that it is 59.1 with u = λe_12.

No error. Corollary 59B is used below: Theorem 60A is proved under D(1) and holds for every method with c_12 = 1.

## 3. Work

### 3.0 Setting

- 12 stages, order 9, D(1), so c_12 = 1 and b_12 ≠ 0.
- J = weighted stages, J′ = J∖{12}, Z′ = zero-weight stages other than stage 1.
- T = supp τ, m = number of node values on T, Z_0 = Z′∖T.
- N_n = Ann(E_n).
- For a polynomial φ: Δ_φ = (b∘φ(c))A − b∘Φ(c) with Φ(t) = ∫_t^1 φ. So Δ_{t^{r−1}} = Δ_r, Δ_1 = 0 and Δ_r ∈ N_{8−r} (Lemma 8).
- Column form: Δ_φ(i) = Σ_{t>i} b_t φ(c_t) a_{ti} − b_i ∫_{c_i}^1 φ.
- 𝒬 = cubics vanishing at 1.
- ξ_1 < ξ_2 < ξ_3 < ξ_4 are the roots of D: 0.139760, 0.416410, 0.723157, 0.942896.

### 3.1 Lemma 60.1: five weighted stages [PROOF]

**Statement.** Let z = 7, so |J| = 5. Then:
- (a) the weighted nodes are pairwise distinct and equal {1, 1 − ξ_1, …, 1 − ξ_4};
- (b) b_1 = 0, and no weighted stage has node 0;
- (c) M = 0, W_4 = 0, and dim W_j ≤ j − 4 for 5 ≤ j ≤ 8.

**Proof.**
- Let Π be the monic polynomial of the n distinct weighted node values. Then Σ b_iΠ(c_i)p(c_i) = 0 = ∫Πp for deg p ≤ 8 − n.
- For n ≤ 4, p = Π gives ∫Π² = 0. So n = 5 and the five nodes are distinct.
- Node 1 is weighted, so Π = (t − 1)q with q a monic quartic and ∫(1 − t)q p = 0 for all cubics p.
- So q is the monic orthogonal quartic for the weight 1 − t. Reflecting t → 1 − t and using the first fact of section 1 of the squeeze note, q(t) = D(1 − t). This is (a).
- (b) D(1) = 1/126 ≠ 0, so 0 is not a node.
- (c) For w ∈ D_j the vector w∘p(c) is a defect of degree ≤ 8 when deg p ≤ 8 − j, so b∘w kills P_{8−j} on five distinct nodes. For j ≤ 4 this gives w|_J = 0. For j ≥ 5 it leaves dimension 5 − (9 − j). ∎

**Remark.** So "z = 7" and "b_1 = 0 with five weighted stages" are the same case, and T ⊂ Z′ always holds there. This agrees with Lemma 44.3 (z ≥ 7 is impossible for b_1 ≠ 0) and with session 53's D(1 − 2u) = 0.

### 3.2 Lemma 60.2: the off-T lemma [PROOF; for m ≥ 3 given 13A]

**Statement.** Assume T ∩ J = ∅. Define Q as follows:
- m ≥ 3: the polynomial of degree ≤ 2 with τ = Q(c) on T;
- m ≤ 2: Q = ∏(t − x) over the node values x of T.

Then for every ρ ∈ N_n (n ≤ 8), Σ_{k ∉ T} ρ_k Q(c_k) c_k^j = 0 for 0 ≤ j ≤ n − 2.

**Proof.**
- m ≥ 3. By 13A, dim D_4 = 3. The vectors τ, cτ, c²τ lie in D_4 and are independent, because τ ≠ 0 on T and T has at least three node values. So D_4 = τP_2(c). The vector τ² is a defect of degree 4, so τ² = q(c)∘τ and τ = q(c) on T; put Q = q.
  - The vector c^j(Q(c) − τ) lies in E_{j+2}, vanishes on T and equals c^jQ(c) off T.
  - ρ kills it for j + 2 ≤ n.
- m ≤ 2. Q(c) vanishes on T, and c^jQ(c) ∈ E_{j+2}. ∎

**Use.** For ρ = Δ_r the term at stage 12 is zero, because Δ_r(12) = 0. So Δ_r∘Q(c), restricted to U := {1} ∪ J′ ∪ Z_0, kills P_{6−r} for r = 2, 3, 4.

### 3.3 Lemma 60.3: the top three weighted columns [PROOF]

**Statement.** Let k_3 < k_2 < k_1 be the three highest weighted stages below 12, with nodes y_3, y_2, y_1 ≠ 1, and let no other stage above k_3 be weighted. Then:
- (i) Δ_2(k_1) = b_{k_1}(1 − y_1)²/2 ≠ 0.
- (ii) If Δ_2(k_2) = Δ_3(k_2) = 0, then 2(1 − y_2) = 3(1 − y_1).
- (iii) If Δ_2, Δ_3, Δ_4 all vanish at k_3, then (E3) holds: ∫_{y_3}^1 (t − 1)(t − y_1)(t − y_2) dt = 0. With a = 1 − y_1, b = 1 − y_2, h = 1 − y_3 this reads 3h² − 4(a + b)h + 6ab = 0.

**Proof.** Zero-weight stages drop out of the column form. For φ ∈ 𝒬 the stage-12 term drops as well.
- (i) Take φ = t − 1. Then Δ_φ = Δ_2 − Δ_1 = Δ_2, and Δ_2(k_1) = −b_{k_1}∫_{y_1}^1 (t − 1).
- (ii) Put X = b_{k_1}a_{k_1k_2} and B = b_{k_2}.
  - φ = t − 1: X(y_1 − 1) + B(1 − y_2)²/2 = 0.
  - φ = t² − 1: X(y_1² − 1) + B(1 − y_2)²(y_2 + 2)/3 = 0.
  - The second minus (y_1 + 1) times the first is B(1 − y_2)²(2y_2 − 3y_1 + 1)/6 = 0.
- (iii) Then Δ_φ(k_3) = 0 for every φ ∈ 𝒬, that is, b_{k_1}a_{k_1k_3}φ(y_1) + b_{k_2}a_{k_2k_3}φ(y_2) = b_{k_3}∫_{y_3}^1 φ.
  - Take φ_0 = (t − 1)(t − y_1)(t − y_2). The left side is 0 and b_{k_3} ≠ 0.
  - With s = 1 − t: ∫_{y_3}^1 φ_0 = −∫_0^h s(a − s)(b − s) ds = −(h²/12)(6ab − 4(a + b)h + 3h²). ∎

Item (ii) is session 23's second-node lemma, re-proved.

### 3.4 Two exact facts about D

- **(R1)** No two roots of D are in ratio 3 : 2.
- **(R2)** For distinct roots a, b, h of D, G := 3h² − 4(a + b)h + 6ab ≠ 0.

**Evidence [my hand arithmetic, 6 digits; the exact certificate NEEDS COMPUTATION, Script BL].**
- (R1): the ratios of the roots are 1.304, 1.737, 2.264, 2.979, 5.17, 6.75.
- (R2): the 12 values of G are as follows.

| {a, b} | G at the two other roots |
|---|---|
| {ξ_1, ξ_2} | G(ξ_3) = 0.3093, G(ξ_4) = 0.9187 |
| {ξ_1, ξ_3} | G(ξ_2) = −0.3107, G(ξ_4) = 0.0190 |
| {ξ_1, ξ_4} | G(ξ_2) = −0.4924, G(ξ_3) = −0.7722 |
| {ξ_2, ξ_3} | G(ξ_1) = 1.2283, G(ξ_4) = 0.1760 |
| {ξ_2, ξ_4} | G(ξ_1) = 1.6545, G(ξ_3) = −0.0073 |
| {ξ_3, ξ_4} | G(ξ_1) = 3.2184, G(ξ_2) = 1.8363 |

The smallest in absolute value is −0.0073, far above my arithmetic error of about 1e-6. It is still small, so the exact check matters.

### 3.5 Theorem 60A [PROOF, given 13A for m ≥ 3, (R1), (R2)]

**Statement.** No 12-stage method of order 9 with c_12 = 1 has z = 7 and Z = {1} ∪ T. In words: five weighted stages, and every zero-weight stage other than stage 1 in supp τ. This holds for every m. For m ≥ 2 it is the sub-leaf "L-W4, b_1 = 0, z = 7, T = Z′".

**Proof.** Normalize to D(1) by 59A.

1. By 60.1 the weighted stages are k_4 < k_3 < k_2 < k_1 < 12, with nodes y_i = 1 − (a root of D), pairwise distinct, in (0, 1). Also T ∩ J = ∅.
2. The stages off T other than 12 are U = {1, k_4, k_3, k_2, k_1}, with the five distinct nodes 0, y_4, …, y_1.
3. *Level 6.* By 60.2, Δ_2∘Q(c) on U kills P_4. The 5 × 5 Vandermonde matrix gives Δ_2(k)Q(c_k) = 0 for k ∈ U. By 60.3(i), **Q(y_1) = 0**.
4. *Level 5.* Δ_3∘Q(c) on U kills P_3, and its entry at k_1 is zero by step 3. Four distinct nodes remain, so Δ_3(k)Q(c_k) = 0 for k ∈ {1, k_4, k_3, k_2}.
5. Suppose Q(y_2) ≠ 0. Then Δ_2(k_2) = Δ_3(k_2) = 0 by steps 3 and 4. By 60.3(ii), (1 − y_2)/(1 − y_1) = 3/2 is a ratio of two roots of D, against (R1). So **Q(y_2) = 0**.
6. Q ≠ 0 has degree ≤ 2 and the two distinct roots y_1, y_2. So Q = γ(t − y_1)(t − y_2), and Q(y_3), Q(y_4), Q(0) ≠ 0. For m = 1, Q has degree 1 and this is already a contradiction.
7. *Level 4.* Δ_4∘Q(c) on U kills P_2, with zero entries at k_1 and k_2. Three distinct nodes remain, so Δ_4(k)Q(c_k) = 0 for k ∈ {1, k_4, k_3}.
8. By steps 3, 4, 7 and Q(y_3) ≠ 0, the rows Δ_2, Δ_3, Δ_4 all vanish at k_3. By 60.3(iii), (E3) holds with a = 1 − y_1, b = 1 − y_2, h = 1 − y_3 distinct roots of D, against (R2). ∎

**Remarks.**
- The count is tight at each level: 5 conditions on 5 nodes, then 4 on 4, then 3 on 3. With one more off-T node (Z_0 ≠ ∅, or b_1 ≠ 0 with six weighted stages) each step leaves one free constant. This is why 48B needed a script and why sessions 55–57 were long.
- Dropping (R1) and (R2), steps 3 to 8 are valid whenever U has five distinct nodes. For b_1 ≠ 0, z = 6, T = Z they give Q = γ(t − y_1)(t − y_2) and (E3), unless 2(1 − y_2) = 3(1 − y_1). That is the shape of 48B and of 52.1's split (d1)/(d2) **[CHECKED against the visible STATEs of sessions 48 and 52; I did not see their proofs]**.
- The proof does not use T's node pattern, 22A, 13C, dim 𝒩 = 3 or Lemma 49.1.
- The condition (E4) of 48B (from row k_4) is not needed.

### 3.6 Proposition 60B: what is left of z = 7 [PROOF]

Let z = 7 and c_12 = 1. Then:
- (a) Z_0 ≠ ∅ (60A). For m ≥ 2, |T| ∈ {4, 5} and |Z_0| ∈ {2, 1}. For m = 1 the case is L-α3Z with |Z′| = 6.
- (b) b_11 ≠ 0. Otherwise D(1) at column 11 gives a_{12,11} = 0, and deleting stage 11 leaves an 11-stage method of order 9.
- (c) Each of k_1, k_2, k_3 carries a row of span(Δ_2, Δ_3, Δ_4). This is 60.3 with (R1), (R2), and it holds for every T and Z_0.
- (d) For r = 2, 3, 4, the node sums of Δ_r∘Q(c) over U = {1} ∪ J′ ∪ Z_0 kill P_{6−r} (60.2). So one of the following holds:
  - some Z_0-stage has a node outside {0, y_1, …, y_4};
  - Q(y_1) = 0;
  - a Z_0-stage at node y_1 carries Δ_2, with node sum −Δ_2(k_1).

**L-W4 with b_1 = 0 in general [PROOF of the range].** T ⊂ Z′ and |T| ≥ 4 give z ≥ 5. Lemma 49.1 gives |Z′| ≤ 6. So z ∈ {5, 6, 7}.

**[SKETCH]** The case (b_1 = 0, z) has the same Z′, the same T and the same 𝒩 as (b_1 ≠ 0, z − 1). There are two differences: one weighted node value fewer, and no integral term in column 1. For z = 6 the six weighted stages have either six node values, or the five right-Radau values with one weighted pair. I give no count for z = 5, 6.

## 4. Computations to run

### Script BL

**Purpose.** The exact certificate for Theorem 60A.
1. Lemma 60.1: the monic quartic q with ∫(t − 1) q t^k = 0 for k ≤ 3 is unique and equals D(1 − t). No five-node rule of degree 8 contains both 0 and 1.
2. D is irreducible, with four roots in (0, 1).
3. The algebra of Lemma 60.3: the three column formulas.
4. (R1): Res_t(D(t), D(3t/2)) ≠ 0.
5. (R2), exactly.
   - Let g be the fourth root. Then a + b = 20/9 − g − h and ab = 5/3 − (g + h)(a + b) − gh, so G is a polynomial in (g, h).
   - The script computes R(h) = Res_g(G, D(g)) and checks gcd(R, D) = 1.
   - Since D is irreducible, this proves G ≠ 0 at all roots.
6. A 50-digit table of the 12 values of G, of the root ratios, and (information only) of 48B's (E4).

```python
import itertools
import sympy as sp
from mpmath import mp, mpf

R = sp.Rational
OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, g, h, y1, y2, y3, X, B = sp.symbols('t g h y1 y2 y3 X B')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# 1. right Radau (Lemma 60.1)
q3, q2, q1, q0 = sp.symbols('q3 q2 q1 q0')
q = t**4 + q3*t**3 + q2*t**2 + q1*t + q0
eqs = [sp.integrate((t - 1)*q*t**k, (t, 0, 1)) for k in range(4)]
M = sp.Matrix([[sp.diff(e, v) for v in (q3, q2, q1, q0)] for e in eqs])
check('1a the system for q is nonsingular', M.det() != 0)
sol = sp.solve(eqs, [q3, q2, q1, q0], dict=True)[0]
check('1b q(t) = D(1 - t)',
      sp.expand(q.subs(sol) - D.subs(t, 1 - t)) == 0)
r2, r1, r0 = sp.symbols('r2 r1 r0')
r = t**3 + r2*t**2 + r1*t + r0
eqs2 = [sp.integrate(t*(t - 1)*r*t**k, (t, 0, 1)) for k in range(4)]
check('1c no five-node rule of degree 8 contains both 0 and 1',
      sp.linsolve(eqs2, [r2, r1, r0]) == sp.EmptySet)

# 2. D irreducible with four roots in (0,1)
PD = sp.Poly(126*D, t, domain='QQ')
check('2a 126 D is irreducible over Q', PD.is_irreducible)
check('2b D has four real roots in (0,1)', PD.count_roots(0, 1) == 4)

# 3. algebra of Lemma 60.3
check('3a -int_{y1}^1 (t-1) = (1-y1)^2/2',
      sp.expand(-sp.integrate(t - 1, (t, y1, 1)) - (1 - y1)**2/2) == 0)
e1 = X*(y1 - 1) - B*sp.integrate(t - 1, (t, y2, 1))
e2 = X*(y1**2 - 1) - B*sp.integrate(t**2 - 1, (t, y2, 1))
check('3b second-node relation',
      sp.expand(e2 - (y1 + 1)*e1 - B*(1 - y2)**2*(2*y2 - 3*y1 + 1)/6) == 0)
aa, bb, hh = 1 - y1, 1 - y2, 1 - y3
I3 = sp.integrate((t - 1)*(t - y1)*(t - y2), (t, y3, 1))
check('3c (E3) in the form 3h^2 - 4(a+b)h + 6ab',
      sp.expand(I3 + hh**2*(6*aa*bb - 4*(aa + bb)*hh + 3*hh**2)/12) == 0)

# 4. (R1)
res1 = sp.resultant(D, D.subs(t, R(3, 2)*t), t)
print('INFO  Res(D(t), D(3t/2)) =', res1, flush=True)
check('4  (R1): no two roots of D in ratio 3:2', res1 != 0)

# 5. (R2), exact
E1, E2 = R(20, 9), R(5, 3)
s = E1 - g - h
p = E2 - (g + h)*s - g*h
G = sp.expand(3*h**2 - 4*s*h + 6*p)
Rh = sp.Poly(sp.resultant(G, D.subs(t, g), g), h, domain='QQ')
gc = sp.gcd(Rh, sp.Poly(126*D.subs(t, h), h, domain='QQ'))
print('INFO  deg Res_g(G, D(g)) =', Rh.degree(), ' gcd with D:', gc.as_expr(),
      flush=True)
check('5  (R2): G != 0 on all roots (gcd is constant)', gc.degree() == 0)

# 6. tables at 50 digits
mp.dps = 50
xi = sorted(mpf(sp.N(rt, 60)) for rt in sp.Poly(D, t).nroots(n=60))
print('INFO  roots of D:', [mp.nstr(x, 15) for x in xi], flush=True)
rat = [xi[j]/xi[i] for i in range(4) for j in range(4) if i != j]
print('INFO  min |ratio - 3/2| = ',
      mp.nstr(min(abs(x - mpf(3)/2) for x in rat), 10), flush=True)
vals = []
for (i, j) in itertools.combinations(range(4), 2):
    for k in range(4):
        if k in (i, j):
            continue
        a_, b_, h_ = xi[i], xi[j], xi[k]
        Gv = 3*h_**2 - 4*(a_ + b_)*h_ + 6*a_*b_
        l = [n for n in range(4) if n not in (i, j, k)][0]
        ya, yb, y4 = 1 - a_, 1 - b_, 1 - xi[l]
        E4 = 6*ya*yb - 4*(ya + yb)*y4 + 3*y4**2
        vals.append(abs(Gv))
        print('INFO  {a,b} = xi%d,xi%d  h = xi%d  G = %s   (E4) = %s'
              % (i + 1, j + 1, k + 1, mp.nstr(Gv, 12), mp.nstr(E4, 12)),
              flush=True)
print('INFO  min |G| =', mp.nstr(min(vals), 12), flush=True)
check('6  numeric: min |G| > 1e-6 over the 12 cases', min(vals) > mpf('1e-6'))

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
```

**Confirming outcome.** ALL PASS. Then (R1) and (R2) hold exactly, and Theorem 60A is a complete proof given 13A. I expect min |G| ≈ 0.0073, at {a, b} = {ξ_2, ξ_4}, h = ξ_3.

**Refuting outcomes.**
- FAIL in 1b or 1c: Lemma 60.1 is wrong, and with it the whole of section 3.
- FAIL in 3a–3c: a formula of Lemma 60.3 is wrong.
- FAIL in 4: two roots of D are in ratio 3 : 2. Step 5 of 60A then leaves the branch Q(y_2) ≠ 0 open at that node pair.
- FAIL in 5 with PASS in 6: the gcd is caught by the spurious term g = h. The table of part 6 then decides, and 60A stands on high-precision evidence only.
- FAIL in 5 and in 6: (E3) holds at a triple of Radau nodes. The sub-leaf then survives at that ordering of the nodes; the next test is 48B's (E4), printed in the table.

**Expected running time.** A few seconds.


---

<!-- session 61, 2026-12-11 12:15, 4 min -->

## 1. STATE

**Headline.** Nothing was run. The outputs of Scripts BF to BL were not given to me, so every leaf they decide stays "pending". This session does three things:
- it referees Theorem 60A, which stands (section 2);
- it adds a small extension, Corollary 61.1 (section 3.1);
- it reissues the synthesis G in full: the master table here, the rest in 3.2 to 3.6.

**Master table** (12 stages, order 9, b_12 ≠ 0). By Theorem 59A, "c_12 = 1" and "D(1)" are the same case. T = supp τ, m = number of node values on T, Z′ = zero-weight stages other than stage 1, Z_0 = Z′∖T.

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 for the pair structure |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D (second reader, algebra run) |
| M = 0, z = 1, repeated node (L-α) | empty: proof, except (X1-67) at two algebraic pairs | 34A–42A, 54A; **BF pending** |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | **open**: framed, eight sub-leaves | 49A–C |
| L-W4 (M = 0, m ≥ 2), z = 4 | empty: proof | 44A, 44B |
| L-W4, z = 5, b_1 ≠ 0 | empty: proof + exact computation | 45A, 45B, 47A, 48A, 50A; AY |
| L-W4, z = 6, b_1 ≠ 0, T = Z | empty: proof + exact computation | 48B, 51.1, 52.1; AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, Z_0 ≠ ∅, \|T\| = 4, (Sep) | empty: proof | 55A–56B |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5 on five nodes | one rigid configuration, closed test | 57A; **BI pending** |
| L-W4, z = 6, b_1 ≠ 0: \|T\| = 5 with m = 2; (X6) | **open**, no count | — |
| L-W4, b_1 = 0, z = 7, every Z_0-stage at node 0 or y_4 | empty: proof + two exact facts | 60A, 61.1; **BL pending** |
| L-W4, b_1 = 0: z = 7 otherwise; z = 5, 6 | **open**: framed | 60.1–60.3, 60B |
| M = 1, z = 0 | empty: proof + exact computation | 27A–32A, 40A; AD–AF |
| M = 1, z = 1 | empty: proof | 53A (refereed in 54); BE |
| M = 1, z ≥ 2, m = 1 | **open**: framed | 49B |
| M = 1, m = 2 | empty except L-L2 (z = 2), L-K (z = 3, 4; z = 5 with b_1 ∈ {0, 1/25}) | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest **open** | 20B |
| any row, c_12 ≠ 1 (L-F) | **open**; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session.**
- **Theorem 60A [CHECKED]:** Lemmas 60.1, 60.2, 60.3 and all eight steps re-derived, and the two smallest values of G recomputed by hand. No error.
- **Theorem 59A [CHECKED again]** in four lines, because the whole table now rests on it.
- **Corollary 61.1 [PROOF, given 13A for m ≥ 3 and (R1), (R2) of session 60].** With c_12 = 1 and z = 7, no method exists in which every stage of Z_0 has its node in {0, y_4}, where y_4 is the node of the lowest weighted stage. The case Z_0 = ∅ is 60A. What is left of z = 7 is a Z_0-stage at y_1, y_2, y_3, at 1, or at a sixth node value.
- **Synthesis G [reissued]:** 3.2 established; 3.3 open leaves with reduced systems and counts; 3.4 what non-existence for c_12 = 1 still needs; 3.5 what c_12 ≠ 1 needs; 3.6 ledger, pending scripts, reading order, picture.

**What the fourth run (sessions 54 to 61) changed.**
- (X1-67) is now one exact equality c** = c‴ at each of two algebraic points (54A).
- Row M = 1, z = 1 is confirmed empty (53A refereed).
- L-W4 with z = 6, b_1 ≠ 0 and a zero-weight stage off T: |T| = 4 is empty, and |T| = 5 on five nodes is one rigid configuration.
- L-W4 with b_1 = 0: z = 7 is empty unless a Z_0-stage sits off {0, y_4}.
- H: Fang's Lemmas 5 and 8 are re-proved, and five excluded rows are proved without Fang (58A).
- F: every method with c_12 = 1 reduces to D(1) (59A), so L-F is exactly c_12 ≠ 1, framed by 58B and 59C.

**Resting on.** Hand proofs by one model, each read once by the next session. The scripts of sessions 1 to 53 all passed (Appendix 4). The scripts of sessions 54 to 60 are unrun. Still external: Fang's Theorem 2, strict growth (Theorem 1), and Butcher's bound.

**Agenda.**
- R, A, B, C, D: settled.
- D2: in progress; one script (BF) from closed or candidate.
- E: in progress, as in the table.
- F: half settled (c_12 = 1); c_12 ≠ 1 open.
- H: in progress.
- G: settled for this run by this reply.

**Where a next run should start.**
1. Run BF, BI and BL, then BG, BH, BJ and BK. If BF finds c** = c‴ at a pair, that pair is a candidate structure: build rows 10 to 12 from session 54's closed forms before anything else.
2. z = 7 with a Z_0-stage off {0, y_4}. The weighted nodes are known numbers, so each sub-case is a finite evaluation. Start with a Z_0-stage at y_1 that cancels Δ_2(11), session 55's "zero-weight copy of stage 11".
3. L-α3Z with M = 0, Z = {1, 2}: re-read 34A–42A and 54A for uses of b_1 ≠ 0.
4. (X6), then L-W4 with |T| = 5, m = 2.
5. L-L2, L-K and L-M1m3, which no session has worked on beyond their frames.
6. L-F from 3.5.

```json
{"session": 61, "item": "G+R+E",
 "verdict": "Synthesis G reissued in full (master table, open leaves with reduced systems and counts, what non-existence for c_12 = 1 still needs, what c_12 != 1 needs, ledger, pending scripts). Theorem 60A refereed, stands. New Corollary 61.1 (leaf L-W4, b_1 = 0, z = 7): empty whenever every zero-weight stage off supp tau has node 0 or the node of the lowest weighted stage (same proof as 60A, given the exact facts (R1), (R2); Script BL pending). Open for c_12 = 1: (X1-67) (one exact test at two pairs, BF pending); L-W4 with z = 6, b_1 != 0, |T| = 5 (BI pending for five nodes; m = 2 and (X6) open); L-W4 with b_1 = 0 (z = 7 with a zero-weight stage off supp tau at y_1, y_2, y_3, 1 or a sixth node; z = 5, 6); L-alpha3Z; L-L2; L-K; L-M1m3. Open otherwise: L-F = c_12 != 1. No candidate structure. Nothing run.",
 "status": {"R": "settled: 53A-60A checked, no error", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: open are L-W4 z = 6, b_1 != 0, |T| = 5 (BI pending; m = 2, (X6)); L-W4 b_1 = 0 (z = 7 residual after 61.1; z = 5, 6); L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "settled for this run: reissued in session 61", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "run BF, BI, BL; then z = 7 with a zero-weight stage off supp tau at a weighted node (finite evaluations), then L-alpha3Z with Z = {1,2}",
 "all_settled": false}
```

## 2. Check of the previous session

**Lemma 60.1 [CHECKED].**
- Let Π be the monic polynomial of the n distinct weighted node values. If n ≤ 4, the quadrature conditions give ∫Π² = Σ b_iΠ(c_i)² = 0, which is impossible. So n = 5 and the five weighted nodes are distinct.
- Node 1 is weighted, so Π = (t − 1)q with ∫(1 − t)q·p = 0 for all cubics p.
- Reflect t → 1 − s. Then s·q(1 − s) is orthogonal to cubics, so by the first fact of section 1 of the squeeze note q(1 − s) = D(s).
- D(1) = 1/126 ≠ 0 excludes node 0, hence b_1 = 0.
- For w ∈ D_j with j ≤ 4, the row b∘w kills P_4 on five distinct nodes, so w = 0 on J. Hence W_4 = 0 and M = 0.

**Lemma 60.2 [CHECKED].**
- m ≥ 3. The vectors τ, cτ, c²τ are independent in D_4, and dim D_4 = 3 by 13A. The vector τ² is a defect of degree 4, so τ² = Q(c)∘τ and τ = Q(c) on T, with Q ≠ 0.
- The vector c^j(Q(c) − τ) lies in E_{j+2}, vanishes on T and equals c^jQ(c) off T.
- m ≤ 2 is immediate.
- The hypothesis "T ∩ J = ∅" in the statement is not used in the proof.

**Lemma 60.3 [CHECKED].** I recomputed the three integrals.
- −∫_{y_1}^1 (t − 1) = (1 − y_1)²/2.
- −∫_{y_2}^1 (t² − 1) = (1 − y_2)²(y_2 + 2)/3, and the combination is B(1 − y_2)²(2y_2 − 3y_1 + 1)/6.
- With s = 1 − t: ∫_{y_3}^1 (t − 1)(t − y_1)(t − y_2) = −(h²/12)(6ab − 4(a + b)h + 3h²).

**Theorem 60A [CHECKED], steps 1 to 8.**
- The counts are exact: 5 conditions on 5 node values, then 4 on 4, then 3 on 3.
- Step 5 uses 60.3(ii) at k_2, which needs only that the weighted stages above k_2 are k_1 and 12. This holds.
- (R1): the six root ratios are 1.304, 1.737, 2.264, 2.979, 5.17 and 6.75.
- (R2): I recomputed the two smallest |G|.
  - {ξ_2, ξ_4}, h = ξ_3: 1.568868 − 3.931965 + 2.355788 = −0.00731.
  - {ξ_1, ξ_3}, h = ξ_4: 2.667159 − 3.254570 + 0.606411 = +0.0190.

  Both agree with session 60. The exact certificate is still Script BL.
- The node order y_1, y_2, y_3 is not assumed, and all 12 assignments are covered by the table.

**Theorem 59A [CHECKED again].** Put δ = Δ_1.
- δ·1 = 2b·c − 1 = 0, and δ_s = 0 − b_s(1 − c_s) = 0.
- Replace row s of A by a_s − δ/b_s. Lemma 8 says δ kills E_7, so every expression of degree ≤ 8 is unchanged.
- The new Δ_1 is δ − (b_s/b_s)δ = 0.

No error found.

## 3. Work

### 3.1 Corollary 61.1 [PROOF, given 13A for m ≥ 3 and (R1), (R2)]

**Statement.** Let c_12 = 1 and z = 7. By 60.1 the weighted stages are k_4 < k_3 < k_2 < k_1 < 12, at nodes y_i = 1 − (a root of D). If every stage of Z_0 has its node in {0, y_4}, no such method exists.

**Proof.** Normalize to D(1) by 59A.
- U = {1} ∪ J′ ∪ Z_0 has exactly the five node values 0, y_4, y_3, y_2, y_1. The classes of y_1, y_2, y_3 are the single stages k_1, k_2, k_3.
- *Level 6.* By 60.2, Δ_2∘Q(c) on U kills P_4, so its five node sums vanish. At y_1 this gives Δ_2(k_1)Q(y_1) = 0, so Q(y_1) = 0 by 60.3(i). At y_2 and y_3 it gives Δ_2(k_i)Q(y_i) = 0.
- *Level 5.* Δ_3∘Q(c) kills P_3 and vanishes at node y_1. Four node values remain, so Δ_3(k_i)Q(y_i) = 0 for i = 2, 3.
- If Q(y_2) ≠ 0, 60.3(ii) contradicts (R1). So Q = γ(t − y_1)(t − y_2), and Q(y_3) ≠ 0. For m = 1, Q has degree 1, which is already a contradiction.
- *Level 4.* Δ_4∘Q(c) kills P_2 on the three remaining node values, so Δ_4(k_3) = 0.
- Hence Δ_2, Δ_3, Δ_4 vanish at k_3, and 60.3(iii) contradicts (R2).

Zero-weight stages never enter the column forms of 60.3. ∎

**Remaining in z = 7.** A Z_0-stage at y_1, y_2 or y_3, at node 1, or at a sixth node value. For m ≥ 2, |Z_0| ≤ 2. By 60B(b), stage 11 is weighted, so every Z_0-stage lies below k_1 = 11.

### 3.2 Synthesis G: what is established

**Any c_12, any M.**
1. Theorem S, Corollary 1, Theorem D. Read by a second reader.
2. Fang's Lemma 8 and Lemma 5, re-proved (58.1, 58.2). Theorem 58A proves the excluded rows of the table's first line.
3. Theorem 8E: dim E_j = dim D_j + (j + 1) − π_j. Low-stage rank lemma 14.1.
4. Lemma 49.1: |Z′| + 2 dim W_4 ≤ s − 6. The exception is b_1 = 1/25 with K(c) ∈ W_4, where the bound is s − 5.
5. Theorem 59A: if c_s = 1, replacing row s by a_s − Δ_1/b_s gives D(1) with the same b, c, E_j, D_j and order.
6. Lock 58B: if Δ_1 is carried by at least four node values, then dim D_4 = 3, N_4 = Δ_1P_3(c), b∘K(c) − e_1 = v(c)Δ_1 and c_12 ≠ 1.

**With c_12 = 1 (equivalently D(1)).**
7. Theorem 13A: dim D_2, D_3, D_4 = 1, 2, 3, and dim 𝒩 = 3. Theorem 42B: dim D_5 ≤ 5, with (dim D_5, π_5, n_5) ∈ {(4,0,2), (4,1,3), (5,1,2)}.
8. Structure by m:
   - m = 1 is shape (α3), with c_4 = 2c_3 and dim D_5 = 5;
   - m = 2 has D_4 = span(τ_a, τ_b, τ²) on T ⊇ {2,3,4,5};
   - m ≥ 3 has τ = Q(c) on T, with {2,3,4} ⊂ T.
9. Tools:
   - node-group rules 32.1 and 33A, column lemma 13.1, second-node lemma (23, 60.3);
   - two-column lemma 45.1, pair lock 50.2, seven-node lock 40A, kernel identity (35);
   - folding 56A, eigen-row lemma 57.1, off-T lemma 60.2.
10. Closed chains:
    - rows M = 2: 15A → 21A;
    - M = 1, z = 0: 24A → 32A → 40A;
    - M = 1, z = 1: 49B → 53A;
    - L-α: 34A → 42A → 54A;
    - L-W4: 43 → 44 (z = 4), 45 → 50A (z = 5), 48B, 51.1 and 52.1 (z = 6, T = Z), 55A → 56B (|T| = 4), 57A, 60A, 61.1.

### 3.3 Synthesis G: the open leaves for c_12 = 1, with reduced systems and counts

- **(X1-67)** (L-α; stages 6 and 7 share a node y).
  - Two algebraic pairs (u, y), roots of one degree-12 factor: (0.232706, 1.336190) and (0.441617, 0.358927).
  - At each pair, rows 8 and 9 are rigid: level 5 fixes c_8 = c*, and the two level-6 row equations fix c_9 = c** and c_9 = c‴ (54A).
  - **Count:** no free unknown and one equation per pair. Script BF decides.
  - If c** = c‴ at a pair, that pair is a **candidate structure**, the only place in the analysis where one could appear from a pending script.
- **L-W4, z = 6, b_1 ≠ 0, Z_0 = {e}, |T| = 5 on five nodes** (57A).
  - Stage 8 ∈ T, stage 7 ∉ T, c_9 = 2c_10 − 1, c_8 = c_9, α = 1.
  - Q, the top entries and one column are explicit.
  - **Count:** (Qd) plus Y = 2W leave finitely many node sets, with four scalar tests on each. Script BI decides.
- **L-W4, z = 6, b_1 ≠ 0: |T| = 5 with m = 2; residual (X6)** (two T-stages with equal node and equal τ).
  - Frame (55A): 𝒩 ≅ Ann_T(D_4) ⊕ ℝ^{Z_0}, and some e ∈ Z_0 is a zero-weight copy of stage 11.
  - No count.
- **L-W4, b_1 = 0** (z ∈ {5, 6, 7} by 49.1).
  - z = 7: the weighted nodes are 1 and 1 − ξ_i. Open only with a Z_0-stage at y_1, y_2, y_3, at 1 or at a sixth value (61.1). Each sub-case is a finite evaluation once the fold of 56A is written. No count yet.
  - z = 5, 6: same Z′, T and 𝒩 as (b_1 ≠ 0, z − 1), with one weighted node value fewer and no integral term in column 1 **[SKETCH, 60B]**. No count.
- **L-α3Z** (m = 1 with zero weights). Common to all sub-leaves: N_5 = span(Δ_2, cΔ_2, Δ_2A) ∋ b∘1_T, b∘η; (dim D_5, π_5, n_5) = (5, 1, 2); rows obey (E1), (E2), (T6), 29B. No count for any of them.
  - M = 0, Z = {1, 2}: this is (α) with b_1 = 0. Open until 34A–42A and 54A are read for b_1 ≠ 0.
  - M = 0, |Z′| = 2: either (c − γ)Δ_2 = κ·b∘η, or N_5 = span(μ, cμ) on two node values.
  - M = 0, |Z′| = 3: T = {2}, stage 5 is the twin, μ sits on one node.
  - M = 0, |Z′| = 4, 5, 6: dim W_4 ≤ 1, and {2, 3, 4, f} ⊂ Z′ when W_4 = 0.
  - M = 1, |Z′| = 2: Z′ is two of {3, 4, f}, and T = S.
  - M = 1, |Z′| = 3, 4: {3, 4, f} ⊂ Z′, and η = y·1_S on J.
- **L-L2** (M = 1, m = 2, z = 2): five distinct τ-values on S, six weighted nodes, stages 10, 11 ∈ S, N_5 = span(b∘τ, b∘τ²), second node (3γ − 1)/2. It sits exactly on the bound of 49.1. No count.
- **L-K** (M = 1, m = 2): one cancelling pair; z ∈ {3, 4}, or z = 5 with b_1 ∈ {0, 1/25}. No count.
- **L-M1m3** (M = 1, m ≥ 3, z ≥ 2): S is one cancelling pair in N_6 (12 ∉ S, z ≥ 3), or |S| ≤ 3 with 12 ∈ S. No count.

I give no count where none was derived.

### 3.4 Synthesis G: what a complete proof of non-existence for c_12 = 1 still needs

1. **Three script outcomes.**
   - BF: c** ≠ c‴ at both pairs.
   - BI: every node set fails a test.
   - BL: ALL PASS.
2. **Six groups of leaves closed** (3.3): L-W4 with z = 6, b_1 ≠ 0, |T| = 5; L-W4 with b_1 = 0; L-α3Z; L-L2; L-K; L-M1m3.
3. **Three external statements proved or checked.**
   - Fang's Theorem 2: M ≤ 2, and for M = 2 the two cancelling pairs with z ∈ {2, 3}.
   - Strict growth of D_2, …, D_8 (Fang's Theorem 1), where 13A and 42B use it.
   - Butcher's bound (1985), which is used for Fang's Lemma 6 (deletion and merging of stages), for Lemma 43.3 and for every "unused stage" step.
4. **An independent reading** of the hand proofs of sessions 4 to 61.
   - Only Theorem S, Corollary 1 and Theorem D have had a second reader.
   - The scripts check algebra, not the arguments.
   - Priority: 13A, 42B and 59A, because every row uses them; then the chains of 3.2, item 10.
5. **The earlier closures re-read for b_1 = 0** where their statements carry "b_1 ≠ 0": L-W4 with z = 5, 6, and L-α for Z = {1, 2}.

### 3.5 Synthesis G: what the case c_12 ≠ 1 (L-F) needs

**Known.**
- Rows closed for any c_12: Theorem D's row and the 58A rows.
- Δ_1(12) = −b_12(1 − c_12) ≠ 0, and dim E_7 ≤ 11 (59C).
- Either Δ_1 sits on at least nine node values, or a lower stage j shares the node c_12 and carries Δ_1. The second holds in every row with M = 1 or 2.
- If Δ_1 is carried by at least four node values, the lock 58B gives N_4 = Δ_1P_3(c) and M ∈ {0} ∪ {≥ 3}.
- The column identities hold on cubics with zero mean over [c_12, 1].
- A pair {j, 12} folds to an 11-stage method of order 9 − ν.

**Needed.**
1. The analogue of 13A (dim D_4 = 3) off the lock, where Δ_1 sits on at most three node values with zero node sums. The squeeze with r = 1 gives only dim D_4 ≤ 4 there.
2. Rows M = 1, 2: the pair {j, 12} with the fold. Butcher's bound forces ν ≥ 1. The order conditions that the fold loses are the system to write **[SKETCH; not started]**.
3. Row M = 0 under the lock: Δ_1 plays the role Δ_2 has in L-α, with numerators of degree ≤ 3. The method of Theorem D (rows 3 to 5) is the model.
4. Fang's Theorem 3(4), whose extreme case forces D(1). It has not been examined.

No count is available. This half of the question is the least developed.

### 3.6 Synthesis G: ledger, pending scripts, reading order, picture

**Ledger.**
- External, unchecked: Fang's Theorems 1 (growth), 2 and 4; Butcher's bound.
- Second reader: Theorem S, Corollary 1, Theorem D.
- Algebra machine-checked (Appendix 4): sessions 3 to 53. Exact decisions: (P2), AY, AZ, BD.
- Hand proofs, read once by the same model: everything else.
- Unrun: the scripts of sessions 54 to 60.

**Pending scripts.**

| Script | Session | Decides or checks | If it fails |
|---|---|---|---|
| BF | 54 | (X1-67): c** = c‴ at the two pairs | equality ⇒ candidate structure in L-α |
| BG | 55 | node list for (S-a), (S-c) | superseded by 56B; information only |
| BH | 56 | algebra of 56A, 56.1 (not visible to me) | 56B open again |
| BI | 57 | \|T\| = 5 on five nodes: four tests per node set | a surviving node set ⇒ candidate |
| BJ | 58 | algebra of 58A, 58B (not visible to me) | 58A or 58B open again |
| BK | 59 | 59A on random tableaux, exactly | the reduction c_12 = 1 ⇒ D(1) fails, and the table loses "any method with c_12 = 1" |
| BL | 60 | (R1), (R2), Lemma 60.1 | 60A and 61.1 open at one node ordering |

**Reading order for a referee.**
1. 59A, 13A (session 17's form), 42B, 49.1.
2. 58.1, 58.2, 58A.
3. The M = 2 chain.
4. 27A → 32A → 40A, then 53A.
5. 34A → 42A → 54A.
6. 43 → 44A; 45.1; 46 → 47A; 48A; 50.1 → 50A; 51.1 → 52.1; 55A → 56B; 57.1 → 57A; 60.1 → 60A → 61.1.

**Picture.**
- For c_12 = 1 a 12-stage method has the flag dim D_2..D_4 = 1, 2, 3 and dim D_5 ≤ 5. This is one below every known 13-stage method at each level.
- Every closed leaf closed the same way. The three-dimensional space 𝒩 is forced onto pair differences or node measures. The column identities at the top two or three weighted stages then contradict a quadrature count, or the independence of point and integral functionals on cubics.
- The fourth run added two reductions that shorten such arguments: folding equal-node classes (56A) and the off-T lemma (60.2).
- What remains for c_12 = 1 is in two groups:
  - leaves with many zero weights: L-W4 with |Z′| = 6, and L-α3Z;
  - three small M = 1 leaves that were never worked on.
- No surviving leaf has a candidate structure. The one place where a pending script could produce one is (X1-67).
- **[CONJECTURE]** BF, BI and BL come out "empty", and no 12-stage method with c_12 = 1 exists. The evidence is the uniform mechanism above, not a proof.
- For c_12 ≠ 1 I make no conjecture.

## 4. Computations to run

None new. Corollary 61.1 uses only the two exact facts (R1) and (R2), which Script BL (session 60) certifies; if BL prints ALL PASS, Theorem 60A and Corollary 61.1 are complete given 13A. The seven scripts BF to BL are still to be run; the table in 3.6 says what each outcome would mean.


---

<!-- session 62, 2026-12-11 12:25, 10 min -->

## 1. STATE

**Headline.** Nothing was run, and the outputs of Scripts BF to BL were not given to me, so every leaf they decide stays "pending". This session:
- referees Corollary 61.1, which stands;
- proves that in L-W4 with b_1 = 0 and z = 7, a zero-weight stage off T at the node of stage 11 is forced, apart from one m = 2 configuration (Lemma 62.1, Theorem 62A). This empties every case left by 61.1 that has no such stage;
- records a lead for what remains of z = 7 (3.4), which is not a proof;
- reissues the synthesis G in compact form (3.5), so this reply can stand alone.

**Master table** (12 stages, order 9, b_12 ≠ 0). By 59A, "c_12 = 1" and "D(1)" are the same case. T = supp τ, m = number of node values on T, Z′ = zero-weight stages other than stage 1, Z_0 = Z′∖T.

| Row / leaf | Status | Rests on |
|---|---|---|
| M = 0, z = 0 or ≥ 8; M = 1, z ≥ 6; M = 2, z ≥ 4; M ≥ 3, z ≥ 2 | excluded: proof, any c_12 | 58A |
| M ≥ 3 or M = 2, with z ≤ 1 | excluded | Fang Thm 2 (unchecked) |
| M = 2, z = 2, 3 | empty: proof | 15A–21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | empty: proof, any c_12 | Theorem D |
| M = 0, z = 1, repeated node (L-α) | empty: proof, except (X1-67) at two algebraic pairs | 34A–42A, 54A; **BF pending** |
| M = 0, z = 2, W_3 = 0 | empty: two proofs | 12D, 13B |
| M = 0, z = 2..7, m = 1 (L-α3Z) | **open**: framed | 49A–C |
| L-W4 (M = 0, m ≥ 2), z = 4 | empty: proof | 44A, 44B |
| L-W4, z = 5, b_1 ≠ 0 | empty: proof + exact computation | 45A–50A; AY |
| L-W4, z = 6, b_1 ≠ 0, T = Z | empty: proof + exact computation | 48B, 51.1, 52.1; AZ, BD |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 4, (Sep) | empty: proof | 55A–56B |
| L-W4, z = 6, b_1 ≠ 0, \|T\| = 5 on five nodes | one rigid configuration, closed test | 57A; **BI pending** |
| L-W4, z = 6, b_1 ≠ 0: \|T\| = 5 with m = 2; (X6) | **open** | — |
| L-W4, b_1 = 0, z = 7, no Z_0-stage at node c_11 | **empty: proof** (new), except (X_1) | 60A, 61.1, 62A; **BL pending** |
| L-W4, b_1 = 0, z = 7, a Z_0-stage at c_11: (7-I), (7-II); (X_1) | **open**: framed | 62A, 62B |
| L-W4, b_1 = 0, z = 5, 6 | **open** | 60B |
| M = 1, z = 0 | empty: proof + exact computation | 27A–32A, 40A; AD–AF |
| M = 1, z = 1 | empty: proof | 53A; BE |
| M = 1, z ≥ 2, m = 1 | **open**: framed | 49B |
| M = 1, m = 2 | empty except L-L2, L-K | 22C, 23, 49 |
| M = 1, m ≥ 3 (L-M1m3) | z = 2 with 12 ∉ S empty; rest **open** | 20B |
| any row, c_12 ≠ 1 (L-F) | **open**; only Theorem D's row and the 58A rows are empty | 58B, 59A, 59C |

No leaf has produced a 12-stage method or a candidate structure.

**Established this session** (setting Σ7: c_12 = 1, z = 7, hence b_1 = 0; x_j = 1 − y_j are the roots of D).
- **Corollary 61.1 [CHECKED].** No error.
- **Lemma 62.1 [PROOF, given 13A for m ≥ 3 and session 21's "two τ-values per class" for m = 2].** If Z_0 ≠ ∅, the sums of Δ_2 over the T-stages at each node vanish. The only exception is an m = 2 triple with three τ-values, whose sum is κ/(τ_1τ_2τ_3). Hence the node sums of Δ_2 over U′ = {1} ∪ J′ ∪ Z_0 vanish too.
- **Theorem 62A [PROOF].** In Σ7 with m ≥ 2 and Z_0 ≠ ∅, the set E_1 of Z_0-stages at node y_1 = c_11 is not empty, and Σ_{e∈E_1} Δ_2(e) = −b_11x_1²/2. The only exception is (X_1): m = 2, |T| = 5, the triple of T at node c_11 with three τ-values and κ ≠ 0.
- **Proposition 62B [PROOF].** In (7-I) (|T| = 5 on five distinct nodes, Z_0 = {e}):
  - Δ_2 = β(e_11 − e_e), and stages e and 11 agree on E_6;
  - k = a_11 − a_e ∈ N_5 is nonzero;
  - stage 10 is off T; it is k_2 or e, and a_{11,10} = x_1/2 if e = 10;
  - Δ_3(k_2) = b_{k_2}x_2²(3x_1 − 2x_2)/6 ≠ 0;
  - kA = α(c − c_p)k with p = top(k), provided k meets two node values.
- **Lead 62C [CONJECTURE, with sketch].** Σ7 has the same stage pattern as "z = 6, b_1 ≠ 0": five weighted stages above stage 1. If the proofs of 56B and 57A use neither b_1 ≠ 0 nor column 1, then:
  - (7-II) with separated T is empty;
  - (7-I) on five nodes needs 1 − c_9 = 2(1 − c_10) with both sides roots of D, which fails (the root ratios are 1.304, 1.737, 2.264, 2.979, 5.17, 6.75).
  
  I could not see those proofs, so this is not claimed.

**What the fourth run (sessions 54 to 62) changed.**
- D2: (X1-67) is one exact equality at each of two pairs (54A).
- E: row M = 1, z = 1 is empty (53A refereed).
- E: L-W4 with z = 6 and b_1 ≠ 0 is down to BI, the case m = 2 with |T| = 5, and (X6).
- E: L-W4 with z = 7 is down to "a zero-weight copy of stage 11".
- H: Fang's Lemmas 5 and 8 and five excluded rows are proved (58A).
- F: c_12 = 1 reduces to D(1) (59A), so L-F is exactly c_12 ≠ 1 (58B, 59C).

**Resting on.** Hand proofs by one model, each read once by the next session; 62.1 to 62B are unread. The scripts of sessions 54 to 62 are unrun. External: Fang's Theorem 2, strict growth, Butcher's bound.

**Agenda.**
- R, A, B, C, D: settled.
- D2: one script (BF) from closed or candidate.
- E: in progress, as in the table.
- F: c_12 ≠ 1 open.
- H: in progress.
- G: settled for this run (session 61's 3.2–3.6, amended by 3.5 here).

**Where a next run should start.**
1. Run BF, BI, BL and BM, then BG, BH, BJ, BK.
2. Read 56A–56B and 57.1–57A with b_1 = 0 in mind, to turn 62C into a proof or a refutation. This is the shortest route to "z = 7 empty in L-W4" up to (X_1) and (X6).
3. L-α3Z with Z = {1, 2}: read 34A–42A and 54A for uses of b_1 ≠ 0.
4. (X6), then |T| = 5 with m = 2; these now cover z = 6 and z = 7 together.
5. L-L2, L-K, L-M1m3.
6. L-F from 3.5.

```json
{"session": 62, "item": "R+E+G",
 "verdict": "Leaf L-W4 with b_1 = 0, z = 7: Corollary 61.1 refereed, stands. New Lemma 62.1 and Theorem 62A (hand proof): if a zero-weight stage lies off T = supp tau, the node sums of Delta_2 vanish on T and off T, so a zero-weight off-T stage at the node of stage 11 is forced, with total Delta_2 equal to -b_11 (1-c_11)^2/2; one exception (X_1): m = 2, |T| = 5, the tau-triple at node c_11 with three tau-values. So z = 7 is empty unless such a copy of stage 11 exists; what is left is (7-I) (|T| = 5, one copy e, Delta_2 = beta(e_11 - e_e), eigen-row k = a_11 - a_e), (7-II) (|T| = 4) and (X_1). Lead, not proved: the stage pattern equals that of z = 6, b_1 != 0, and 57A's relation 1 - c_9 = 2(1 - c_10) would need two roots of the Radau quartic in ratio 2:1, which do not exist (Script BM certifies the exact facts). Synthesis G reissued compactly. No candidate structure. Nothing run; BF, BI, BL outcomes unknown.",
 "status": {"R": "settled: 53A-61.1 checked, no error; 62.1-62B unread", "A": "settled: empty for c_12 = 1", "B": "settled: empty for c_12 = 1", "C": "settled: empty for c_12 = 1", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: (X1-67) is the exact test c** = c''' at two pairs (Script BF pending)", "E": "in progress: open are L-W4 z = 6, b_1 != 0, |T| = 5 (BI pending; m = 2, (X6)); L-W4 b_1 = 0 (z = 7: (7-I), (7-II), (X_1); z = 5, 6); L-alpha3Z; L-L2; L-K; L-M1m3", "F": "in progress: c_12 = 1 reduced to D(1) (59A); c_12 != 1 open, framed (58B, 59C)", "G": "settled for this run: session 61's synthesis, amended in session 62's 3.5", "H": "in progress: Lemmas 5, 8 and five excluded rows proved (58A); M <= 2 for z <= 1, the M = 2 pair structure and strict growth still rest on Fang"},
 "next": "run BF, BI, BL, BM; then read 56A-57A for uses of b_1 != 0 (lead 62C), then L-alpha3Z with Z = {1,2}",
 "all_settled": false}
```

## 2. Check of the previous session

**Corollary 61.1 [CHECKED].** I re-derived it from Lemmas 60.1 to 60.3.

- *Column form.* With D(1), for i < 12 and φ a polynomial of degree ≤ 7 with φ(1) = 0, put Δ_φ(i) = Σ_{t∈J′, t>i} b_tφ(c_t)a_{ti} − b_i∫_{c_i}^1 φ. Then Δ_r = Δ_φ for φ = t^{r−1} − 1, because ∫_c^1 (t^{r−1} − 1) = (1 − c^r)/r − (1 − c) and stage 12 contributes φ(1) = 0. Zero-weight stages never enter the sum. This is what makes 60.3 insensitive to Z_0.
- *60.3(i).* Δ_2(k_1) = b_{k_1}x_1²/2 ≠ 0.
- *60.3(ii).* If Δ_2(k_2) = 0, then b_{k_1}a_{k_1,k_2} = b_{k_2}x_2²/(2x_1) and Δ_3(k_2) = b_{k_2}x_2²(3x_1 − 2x_2)/6. This vanishes only for x_2/x_1 = 3/2, which (R1) excludes.
- *60.3(iii).* With s = 1 − t, ∫_{y_3}^1 (t − 1)(t − y_1)(t − y_2) = −(h²/12)(6ab − 4(a + b)h + 3h²).
- *The three levels.* On five node values, Δ_2∘Q kills P_4; on four, Δ_3∘Q kills P_3; on three, Δ_4∘Q kills P_2. Each count is exactly a Vandermonde system. The argument needs only that the classes of y_1, y_2, y_3 in U′ are single stages. A Z_0-stage at 0 or y_4 does not disturb it.
- *"Stage 11 is weighted" (60B(b)), re-proved.* If b_11 = 0, D(1) at column 11 gives b_12a_{12,11} = 0. Stage 11 is then unused and can be deleted, against Butcher's bound.
- *"|Z_0| ≤ 2 for m ≥ 2".* |T| ≥ 4 in both structure cases, and |Z′| = 6.

No error. One remark: for m ≥ 2 the level-6 step of 61.1 does not need Q at all (Lemma 62.1 below), and this gives more.

**Session 61's synthesis.** I compared the table with the verdict lines of sessions 53 to 60 and found no discrepancy.

## 3. Work

### 3.1 Setting Σ7

- 12 stages, order 9, c_12 = 1, normalized to D(1) by 59A; z = 7.
- By 60.1 the weighted stages are k_4 < k_3 < k_2 < k_1 = 11 < 12, at distinct nodes y_j = 1 − x_j and 1, with {x_j} the roots of D.
- b_1 = 0, W_4 = 0, M = 0 and T ⊂ Z′, with |Z′| = 6.
- The leaf is L-W4, so m ≥ 2.
- U′ = {1} ∪ {k_4, …, k_1} ∪ Z_0 has 5 + |Z_0| = 11 − |T| stages. The case Z_0 = ∅ is 60A.
- S_2(v) is the sum of Δ_2 over the stages of U′ at node v. E_1 is the set of Z_0-stages at node y_1.

### 3.2 Lemma 62.1 [PROOF]

**Statement.** In Σ7 with Z_0 ≠ ∅:

(a) If m ≥ 3, then Σ_{t∈T, c_t=v} Δ_2(t) = 0 for every v.

(b) If m = 2, the same holds for each node class of T on which τ takes at most two values. On a class with exactly three values τ_1, τ_2, τ_3, the sums s_i of Δ_2 over the stages with τ = τ_i are s_i = κ/(τ_iΠ′(τ_i)), where Π = ∏(t − τ_i), and the class sum is κ/(τ_1τ_2τ_3).

(c) S_2(v) = 0 for every node value v of U′. The only exception is case (X): m = 2, |T| = 5, a three-valued triple with κ ≠ 0 whose node g is also a node of U′. Then S_2(v) = 0 for v ≠ g, and S_2(g) = −κ/(τ_1τ_2τ_3).

**Proof.**

(a) Δ_2 kills E_6 (Lemma 8, re-proved in session 58).
- For m ≥ 3, τ = Q(c) on T with Q(c_t) ≠ 0 (60.2, given 13A).
- The vector c^jτ lies in E_{j+2}, so Σ_T Δ_2(t)Q(c_t)c_t^j = 0 for j ≤ 4.
- Z_0 ≠ ∅ gives |T| ≤ 5, so T has at most five node values. The Vandermonde matrix gives Q(v)·(class sum) = 0.

(b) Let the T-nodes be g ≠ h.
- τ_g := (c − h)τ/(g − h) is τ restricted to the class of g. It lies in E_3, and τ_g² = τ_g∘τ lies in E_5.
- So Σ s_iτ_i = Σ s_iτ_i² = 0 over the distinct values τ_i ≠ 0 of the class.
- Two values: the determinant τ_1τ_2(τ_2 − τ_1) is nonzero, so s = 0.
- Three values: the solution space is a line, spanned by 1/(τ_iΠ′(τ_i)), since Σ τ_i^p/Π′(τ_i) = 0 for p = 0, 1. Its sum is −1/Π(0) = 1/(τ_1τ_2τ_3), by partial fractions of 1/(tΠ(t)).
- Four values cannot occur. |T| ≤ 5, and each class holds two of the stages 2..5 with different τ (sessions 21 and 22A, quoted), so the class sizes are (2,2) or (3,2).

(c) Δ_2 kills c^j for j ≤ 6 and vanishes at stage 12.
- When all T-class sums vanish, Σ_{U′} Δ_2(i)c_i^j = 0 for j ≤ 6. U′ has at most seven stages, so every node sum vanishes.
- Otherwise |T| = 5 and |U′| = 6. The measure σ_gδ_g + Σ_v S_2(v)δ_v sits on at most seven points and kills P_6, so it is zero. If g is not a node of U′, this gives σ_g = 0, hence κ = 0, a contradiction. If g is a node of U′, the combined sum at g vanishes. ∎

### 3.3 Theorem 62A [PROOF]

**Statement.** In Σ7 with m ≥ 2 and Z_0 ≠ ∅, outside the configuration (X_1) := (X) with g = y_1:

(a) E_1 ≠ ∅ and Σ_{e∈E_1} Δ_2(e) = −b_11x_1²/2 ≠ 0. So some zero-weight off-T stage e at node c_11 is used by a weighted stage k_j with e < k_j ≤ 11.

(b) Δ_2(k_j) = 0 for each j ≥ 2 whose node class in U′ is the single stage k_j (and y_j ≠ g in case (X)). Likewise Δ_2(1) = 0 if no Z_0-stage has node 0.

**Proof.** S_2(y_1) = 0 by 62.1(c), and S_2(y_1) = Δ_2(11) + Σ_{E_1} Δ_2(e) with Δ_2(11) = b_11x_1²/2 ≠ 0. For a zero-weight e, Δ_2(e) = −Σ_{k_j>e} b_{k_j}x_ja_{k_j,e}. Part (b) is 62.1(c) at a single-stage class. ∎

**Consequences.**
- Every case left by 61.1 without a Z_0-stage at y_1 is empty outside (X_1): Z_0-stages only at y_2, y_3, at node 1, or at a sixth value. Given 60.1 and 13A, this half needs neither (R1) nor (R2).
- Consistency: 61.1's own hypothesis (Z_0-nodes in {0, y_4}) is a special case of "E_1 = ∅", so 61.1 follows from 62A for m ≥ 2 outside (X_1). 61.1 is still needed in (X_1) and for m = 1.
- **What is left of z = 7 in L-W4:**
  - **(7-I)** |T| = 5, Z_0 = {e}, c_e = c_11. Then Δ_2(e) = −Δ_2(11) and Δ_2 vanishes at 1, k_4, k_3, k_2.
  - **(7-II)** |T| = 4, Z_0 = {e, e′}, c_e = c_11, e′ unrestricted.
  - **(X_1)** as defined.

  (X6), two T-stages with equal node and equal τ, can occur inside (7-I) and (7-II).

### 3.4 Proposition 62B [PROOF] and lead 62C

**Proposition 62B.** In (7-I) with T on five distinct nodes, put β = b_11x_1²/2.

(a) Δ_2 = β(e_11 − e_e). So ε = e_e − e_11 ∈ N_6, stages e and 11 agree on E_6, and k := a_11 − a_e ∈ N_5 with k ≠ 0.

(b) Stage 10 is off T. It is k_2, or it is e with a_{11,10} = x_1/2.

(c) For every φ of degree ≤ 7 with φ(1) = 0: Δ_φ(k_2) = b_{k_2}[φ(y_1)x_2²/(2x_1) − ∫_{y_2}^1 φ]. In particular Δ_3(k_2) = b_{k_2}x_2²(3x_1 − 2x_2)/6 ≠ 0.

(d) If k meets at least two node values, then 𝒩 = span(ε, k, ck) and kA = α(c − c_p)k, with p the top stage of k.

**Proof.**

(a) The proof of 62.1(a) on five distinct T-nodes gives Δ_2 = 0 on T, stage by stage. On U′ the classes are single stages except {e, 11}, so 62A gives the form of Δ_2. Because ε kills E_6, the row εA = −k kills E_5. If k = 0, rows e and 11 would be equal, against Fang's Lemma 6.

(b) Suppose b_10 = 0. D(1) at column 10 reads b_11a_{11,10} + b_12a_{12,10} = 0. If a_{11,10} = 0, stage 10 is unused, against Butcher's bound. So Δ_2(10) = −b_11x_1a_{11,10} ≠ 0, and by (a) stage 10 = e with a_{11,10} = x_1/2. A T-stage has Δ_2 = 0, so stage 10 ∉ T.

(c) Only stages 11 and 12 are weighted above k_2, so Δ_φ(k_2) = b_11φ(y_1)a_{11,k_2} − b_{k_2}∫_{y_2}^1 φ. Then Δ_2(k_2) = 0 fixes b_11a_{11,k_2} = b_{k_2}x_2²/(2x_1). Non-vanishing of Δ_3(k_2) is (R1).

(d) The row ck kills E_4, because c·E_4 ⊂ E_5. The rows ε, k, ck lie in 𝒩. They are independent: ε is the only one alive at stage 11, and k meets two node values. The row kA kills E_4 and vanishes at stages 11 and 12, so kA = α_0ε + (α_1 + α_2c)k. Stage 11 gives α_0 = 0, and stage p gives α_1 + α_2c_p = 0. ∎

Part (d) is session 57's Lemma 57.1 re-proved in Σ7. No step uses b_1.

**Lead 62C [CONJECTURE, with sketch].**
- *Dictionary.* Σ7 and "z = 6, b_1 ≠ 0" have the same stage pattern: stage 1, six zero-weight stages, four weighted interior stages and stage 12. The frames also match: 𝒩 ≅ Ann_T(D_4) ⊕ ℝ^{Z_0} (re-derived here, since a row of N_4 on {1} ∪ J is a multiple of κ_4), a zero-weight copy of stage 11, and the eigen-row. The differences are column 1, which has no integral term, and the node equations, which are right-Radau instead of (Qd).
- *Sketch.* By session 57's verdict, columns 10, 9, 8 with the eigen-row relation force stage 8 ∈ T, stages 7, 9, 10 off T, and 1 − c_9 = 2(1 − c_10). In Σ7 the off-T stages among 2..10 are e and k_2, k_3, k_4, so 1 − c_9 and 1 − c_10 are roots of D. Their ratio is 1 or lies in {1.304, 1.737, 2.264, 2.979, 5.17, 6.75} up to inversion, never 2. Script BM certifies Res(D(t), D(2t)) ≠ 0.
- *What must be checked.* That 57.2–57A(a–d) use only columns ≥ 8 and D(1), and that 56A–56B (for (7-II) with separated T) do not use b_1 ≠ 0. I could not see either proof. If both transfer, z = 7 in L-W4 is empty up to (X_1), (X6) and the case m = 2 with |T| = 5.

### 3.5 Synthesis G, compact reissue (amends session 61's 3.3 to 3.6)

**Open leaves for c_12 = 1.**

1. **(X1-67).** Two algebraic pairs (u, y); one equality c** = c‴ per pair (54A; Script BF). Equality would be a candidate structure.
2. **L-W4, z = 6, b_1 ≠ 0.**
   - |T| = 5 on five nodes: one rigid configuration, four scalar tests per node set (57A; Script BI).
   - |T| = 5 with m = 2, and (X6): no count.
3. **L-W4, b_1 = 0.**
   - z = 7: (7-I), (7-II), (X_1) of 3.3, with the right-Radau nodes known. Lead 62C.
   - z = 5, 6: same frames as (b_1 ≠ 0, z − 1) [SKETCH, 60B]. No count.
4. **L-α3Z** (m = 1 with zero weights): eight sub-leaves (49B, 49C). The first is M = 0, Z = {1, 2}, which is (α) with b_1 = 0. No count.
5. **L-L2, L-K, L-M1m3:** frames only (session 52's 3.3). No count.

**A proof of non-existence for c_12 = 1 still needs:**
- the outcomes of BF, BI, BL and BM, all "empty" or "pass";
- leaves 2 to 5 closed;
- Fang's Theorem 2, strict growth and Butcher's bound proved or checked;
- an independent reading of sessions 4 to 62, first of 59A, 13A, 42B and 49.1;
- the closures stated with b_1 ≠ 0 re-read for b_1 = 0.

**The case c_12 ≠ 1 (L-F).** As in session 61's 3.5.
- Known:
  - Δ_1(12) ≠ 0 and dim E_7 ≤ 11;
  - the lock 58B, when Δ_1 meets four or more node values;
  - a lower stage sharing the node c_12 in rows M = 1, 2;
  - the fold of a pair {j, 12} to an 11-stage method of lower order.
- Needed:
  - the analogue of 13A off the lock;
  - the fold system for rows M = 1, 2;
  - row M = 0 under the lock, by Theorem D's method;
  - Fang's Theorem 3(4).
- No count is available. This is the least developed part.

**Ledger.**
- Second reader: Theorem S, Corollary 1, Theorem D.
- Algebra machine-checked: sessions 3 to 53.
- Exact decisions: (P2), AY, AZ, BD.
- Hand proofs read once: everything else through 61.1.
- Unread: 62.1, 62A, 62B.
- Unrun: BF, BG, BH, BI, BJ, BK, BL, BM.

**Picture.** Unchanged from session 61.
- For c_12 = 1 the flag is dim D_2..D_4 = 1, 2, 3 and dim D_5 ≤ 5.
- Every closed leaf closed because 𝒩 is forced onto pair differences or node measures, and the top columns then contradict a quadrature count.
- This session's result fits the pattern. With many zero weights, Δ_2 can survive only as a difference "stage 11 minus a zero-weight copy".
- No candidate structure exists. (X1-67) remains the one place where a pending script could produce one.
- **[CONJECTURE]** No 12-stage method with c_12 = 1 exists. For c_12 ≠ 1 I make no conjecture.

## 4. Computations to run

**Script BM (session 62).**
- **Purpose.** It certifies the exact facts used in section 2, in 62.1(b), in 62B(b), (c) and in lead 62C:
  - D has four roots in (0, 1), and no two are in ratio 2:1 or 3:2 (resultants);
  - the column forms of 60.3 and 62B(c);
  - the three-value sum identity;
  - a numerical table of the root ratios and of G = 3h² − 4(a + b)h + 6ab. The exact certificate for G is Script BL.
- **Confirms.** Every line PASS, then ALL PASS.
- **Refutes.**
  - A FAIL on "ratio 2:1" removes the contradiction in lead 62C.
  - A FAIL on "ratio 3:2" reopens 60A, 61.1 and 62B(c).
  - A FAIL on the identities means an algebra slip in 62.1 or 62B.
- **Expected time.** Under 10 seconds.

```python
import sympy as sp
from sympy import Rational as R
import mpmath as mp
import itertools

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, x1, x2, h, a, b11, bk, A, B = sp.symbols('t x1 x2 h a b11 bk A B')
T1, T2, T3 = sp.symbols('T1 T2 T3')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# 1. roots of D
out("D has four real roots in (0,1)", sp.Poly(D, t).count_roots(0, 1) == 4)
r2 = sp.resultant(D, D.subs(t, 2*t), t)
r32 = sp.resultant(D.subs(t, 2*t), D.subs(t, 3*t), t)
print("Res(D(t),D(2t)) =", r2, flush=True)
print("Res(D(2t),D(3t)) =", r32, flush=True)
out("no two roots of D in ratio 2:1 (lead 62C)", r2 != 0)
out("no two roots of D in ratio 3:2 (R1)", r32 != 0)

# 2. column forms
I = lambda phi, y: sp.integrate(phi, (t, y, 1))
y1, y2 = 1 - x1, 1 - x2
out("Delta_2(11) = b11 x1^2/2",
    sp.expand(-b11*I(t - 1, y1) - b11*x1**2/2) == 0)
d2 = b11*(y1 - 1)*a - bk*I(t - 1, y2)
asol = sp.solve(d2, a)[0]
out("Delta_2(k2)=0 gives b11*a = bk x2^2/(2 x1)",
    sp.simplify(b11*asol - bk*x2**2/(2*x1)) == 0)
d3 = (b11*(y1**2 - 1)*a - bk*I(t**2 - 1, y2)).subs(a, asol)
out("then Delta_3(k2) = bk x2^2 (3 x1 - 2 x2)/6",
    sp.simplify(d3 - bk*x2**2*(3*x1 - 2*x2)/6) == 0)
phi = (t - 1)*(t - (1 - A))*(t - (1 - B))
out("third-stage integral = -(h^2/12)(6AB - 4(A+B)h + 3h^2)",
    sp.expand(I(phi, 1 - h) + h**2*(6*A*B - 4*(A + B)*h + 3*h**2)/12) == 0)
ae = sp.solve(b11*(y1 - 1)*a + b11*x1**2/2, a)[0]
out("zero-weight copy above k2: a_{11,e} = x1/2", sp.simplify(ae - x1/2) == 0)

# 3. three-value identity of Lemma 62.1(b)
P = (t - T1)*(t - T2)*(t - T3)
dP = sp.diff(P, t)
w = [1/(Ti*dP.subs(t, Ti)) for Ti in (T1, T2, T3)]
out("sum s_i tau_i = 0", sp.simplify(sum(wi*Ti for wi, Ti in zip(w, (T1, T2, T3)))) == 0)
out("sum s_i tau_i^2 = 0", sp.simplify(sum(wi*Ti**2 for wi, Ti in zip(w, (T1, T2, T3)))) == 0)
out("sum s_i = 1/(tau1 tau2 tau3)", sp.simplify(sum(w) - 1/(T1*T2*T3)) == 0)

# 4. numerical table (sanity only; Script BL is the exact certificate for G)
mp.mp.dps = 50
xi = sorted(mp.polyroots([mp.mpf(1), -mp.mpf(20)/9, mp.mpf(5)/3,
                          -mp.mpf(10)/21, mp.mpf(5)/126], maxsteps=200, extraprec=200),
            key=lambda z: z.real)
xi = [z.real for z in xi]
print("roots of D:", [mp.nstr(z, 15) for z in xi], flush=True)
ratios = sorted(xi[j]/xi[i] for i in range(4) for j in range(4) if j > i)
print("ratios:", [mp.nstr(r, 8) for r in ratios], flush=True)
out("numeric: every ratio differs from 2 and 3/2 by more than 0.1",
    min(min(abs(r - 2), abs(r - mp.mpf(3)/2)) for r in ratios) > mp.mpf('0.1'))
gmin = None
for hh in range(4):
    for (i, j) in itertools.combinations([q for q in range(4) if q != hh], 2):
        G = 3*xi[hh]**2 - 4*(xi[i] + xi[j])*xi[hh] + 6*xi[i]*xi[j]
        print("  h=xi_%d, {a,b}={xi_%d,xi_%d}: G = %s" % (hh+1, i+1, j+1, mp.nstr(G, 10)), flush=True)
        gmin = abs(G) if gmin is None else min(gmin, abs(G))
out("numeric: min |G| over the 12 assignments > 1e-3 (R2)", gmin > mp.mpf('1e-3'))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
```

Script BM does not test Lemma 62.1(a), (c) or Theorem 62A, which are Vandermonde arguments. No 12-stage or stored 13-stage tableau has W_4 = 0, so they cannot be calibrated on data. They rest on the proofs in 3.2 and 3.3.
