# Notebook of the second Fable research run on order 9 with 12 stages (10 December 2026)

Every reply of this run, in order, as the model wrote it; sessions 1 to 16 are in ..\fable-12stage-2026-12-09\NOTEBOOK.md. Nothing here has been checked by a second reader, and none of the proposed computations has been run.



---

<!-- session 17, 2026-12-10 08:27, 13 min -->

## 1. STATE

**Headline.** Item R is done: Theorem 13A is proved again from its statement alone, by a different and shorter route, and I found no gap. The inequality dim D_4 ≤ s − 9 itself needs neither Butcher's bound nor any statement of Fang. Nothing was run; everything below is a hand proof.

**Notation** (new this session; all under D(1), s stages, order ≥ 9, b_s ≠ 0, so c_s = 1):
- 𝒫 = cubics φ with φ(1) = 0, basis u_r = t^(r−1) − 1 (r = 2, 3, 4).
- Δ_φ = Σ q_r Δ_r for φ = Σ q_r u_r.
- On 𝒫: ev_η(φ) = φ(η) and I_y(φ) = ∫_y^1 φ.
- Column mass: S_η(i) = Σ b_l a_li over weighted l > i with c_l = η.
- **(CI)** Δ_φ(i) = Σ_{η≠1} S_η(i) ev_η(φ) − b_i I_{c_i}(φ), for every column i and every φ ∈ 𝒫.
- w_1 > w_2 > … are the weighted stages with node ≠ 1, and x_k = c_{w_k}.
- N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage s; κ_4 = b∘K(c) − e_1, K = 630·D.
- A carrier is a stage in the support of 𝒩.

**Established this session.**
- **Lemma 17.1 [PROOF]** (functionals on 𝒫).
  - (a) For y ≠ 1 and η ≠ 1: I_y ≠ 0 and I_y is not a multiple of ev_η.
  - (b) For x ≠ y, both ≠ 1: I_x, ev_x, I_y are independent (determinant (x−1)⁴(y−1)²(x−y)²/24).
  - (c) ev_y, ev_x, I_x are dependent only for y = x or y = (1+x)/2 (Simpson's rule).
- **Lemma 17.2 (top) [PROOF].** Δ_φ(i) = 0 for i > w_1; Δ_φ(w_1) = −b_{w_1} I_{x_1}(φ); Δ_2(w_1) ≠ 0. This contains Lemma N.
- **Lemma 17.3 (non-carrier column; session 13's Lemma 13.1) [PROOF].**
- **Lemma 17.4 (rank) [PROOF]** (any s). φ ↦ Δ_φ has rank ≥ 2 on 𝒫. So Δ_3 and Δ_4 are never both multiples of Δ_2, and a cubic φ_0 with Δ_{φ_0} = 0 (Remark 10C) is unique up to scale.
- **Lemma 17.5 (pair; session 13's Lemma 13.2) [PROOF].**
- **Lemma 17.6 (dead Δ_2) [PROOF]** (any s). If Δ_2 A = 0, the second-highest carrier of Δ_2 is w_2, a_{w_1,w_2} = 0 and Δ_φ(w_2) = −b_{w_2} I_{x_2}(φ).
- **Theorem 17A (= Theorem 13A) [PROOF].** An s-stage explicit method of order 9 with D(1), b_s ≠ 0 and no two equal rows of A has dim 𝒩 ≥ 3, that is dim D_4 ≤ s − 9.
  - The proof uses only the order conditions, D(1) and "no two equal rows".
  - The split is by dim(𝒩 ∩ N_5), not by the support of Δ_2 as in the first run. If 𝒩 ⊂ N_5, the matrix C acts diagonalisably on 𝒩. If not, Δ_2 is a dead single-node row.
- **Corollary 17B [PROOF, given Lemma 14.1 or Fang's Theorem 1 for dim D_4 ≥ 3, and Butcher's bound for irreducibility].** At 12 stages with D(1): dim D_4 = 3 and dim 𝒩 = 3. Nothing built on Theorem 13A in sessions 13 to 16 is affected.
- **Remark 17C [PROOF]** (12 stages, D(1), a frame for E2 and E3). Let d = dim(𝒩 ∩ N_5) ∈ {1, 2, 3}.
  - d = 3: 𝒩 is spanned by three single-node rows and A acts nilpotently on it.
  - d = 1: Δ_3 ∝ Δ_2, Δ_2 is a dead single-node row, x_2 = x_1, a_{w_1,w_2} = 0, and Δ_r/b agrees at w_1 and w_2 for r = 2, 3, 4.
- **Session 16 [CHECKED]:** Lemma 16.1, Theorem 16A, Corollary 16B(a), Lemmas 16D and 16F, Lemma 16H(a), (b), and the positions in Theorem 16E.
- **[ERROR, minor: unsupported clause]** In shape (III), "a_{11,10} = 0" is not derived anywhere in session 16's text. Lemma 16F covers only columns strictly between i_1 and w_1, and here 10 = i_1. Treat (III) as "(10, 11, 12) = (i_1, w_1 ∈ B, 12), p ≤ 9, a_{12,11} ≠ 0" until the clause is proved.

**Where 12 stages is used.** In dim 𝒩 = s − 6 − dim D_4 only. The proof forbids dim 𝒩 = 2 and uses the pair lemma on all of 𝒩. At 13 stages dim 𝒩 = 3 and neither case of the proof applies.

**Agenda status.**
- R: settled (second independent proof, weaker hypotheses).
- A, B, C, D: settled as before.
- D2: (α) open.
- E: in progress, unchanged:
  - rows M = 2 with D(1): shapes (I)–(IV) open, with the caveat on (III);
  - M = 0 with m ≥ 3 and m = 2: open;
  - M = 0 with m = 1, and rows M = 1: untouched.
- F: in progress, unchanged.
- G: open.

**Plan for the remaining sessions (about 17).** E1: sessions 18–20. E2: 21–23. D2: 24–25. E3: 26–29. F: 30–31. G: 32–33, earlier if the budget shrinks.

**Where the next session should start (E1, shape (I)).** Write everything in the (CI) calculus. In (I), with stages (9, 10, 11, 12) = (i_1, w_1 ∈ B, p, 12):
1. Column 10: Δ_φ(10) = −b_10 I_x(φ).
2. Column 9: Δ_φ(9) = b_10 a_{10,9} ev_x − B_1 I_{γ_1}.
3. Column j_2 (the top B-stage below 9, node y): b_10 a_{10,j_2} ev_x + B_1 R_1(j_2) ev_{γ_1} − b_{j_2} I_y = Δ_φ(j_2). Here Δ_2 and Δ_3 − (2(x+2)/3)Δ_2 vanish at j_2 if y ≠ x.
4. Use Lemma 17.1(c): the Simpson geometry γ_1 = (1+x)/2 is the only one where step 3 does not force R_1(j_2) and a_{10,j_2} outright.
5. Combine with the stage order 4 of stage 10 (its row annihilates D_3) and Lemma 16H(c).
6. Then shape (II) with d = dim(𝒩 ∩ N_5) from Remark 17C.

Pending scripts: I (session 8), M (12), N (13), P (14), Q (15), R (16), S (this session).

```json
{"session": 17, "item": "R", "verdict": "Theorem 13A re-proved from its statement alone by an independent, shorter route (column identity as functionals on cubics vanishing at 1; split by dim(N_4^0 ∩ N_5): C-invariant case via single-node rows and the two top members of the dead row's group, other case via a dead-Delta_2 lemma); no gap; the inequality dim D_4 <= s-9 needs neither Butcher nor Fang. By-products: Delta_2, Delta_3, Delta_4 always span >= 2 dimensions under D(1); dead-Delta_2 lemma. Session 16 re-derived, one unsupported clause (a_{11,10} = 0 in shape III). Nothing run; one exact script given.",
 "status": {"R": "settled: second independent proof of Theorem 13A, hypotheses weakened", "A": "settled: empty under D(1) (two proofs)", "B": "settled: empty under D(1) (two proofs)", "C": "settled: empty under D(1) (two proofs)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 with D(1) reduced to shapes (I)-(IV) (clause a_{11,10}=0 of (III) unproved), open; M=0 m>=3 and m=2 open; M=0 m=1 and rows M=1 untouched", "F": "in progress: unchanged", "G": "open"},
 "next": "E1", "all_settled": false}
```

## 2. Check of the previous session

Session 16's main claim is Theorem 16E (four top shapes in setting (C)), resting on Lemma 16.1, Theorem 16A, Corollary 16B and Lemmas 16D, 16F.

- **Lemma 16.1 [CHECKED].** Q_q(j*) = −b_{j*} I_{x*}(q) and Q_q(j**) = b_{j*} a_{j*,j**} ev_{x*}(q) − b_{j**} I_{y*}(q). These are independent by Lemma 17.1(b) below, whose determinant I recomputed.
- **Theorem 16A [CHECKED].**
  - (b), (c): μ maps 𝒫 into 𝒩|_off and has rank 2 at (j*, j**). Since ρ_1 restricts to 0 and dim 𝒩 ≤ 3, the kernel of the restriction is ℝρ_1.
  - (a), case w_1 = i_1: if 𝒩_0 = span(ρ_1, R_1), then Q_q|_off = ℓ(q) R_1|_off, and on ker ℓ (dimension ≥ 2) the rank-2 map vanishes, which is impossible. The independence of ρ_1 and R_1 follows from their tops.
  - (a), case w_1 ∈ B: this is Lemma 15.4(d).
- **Corollary 16B(a) [CHECKED].** Φ′ = −(κ_4 − B_1 K(γ_1)ρ_1 − 5B_2 ρ_2) lies in 𝒩 and Φ′(e) = −5b_e ≠ 0.
- **Lemma 16D [CHECKED].** If every child has at most 5 vertices, both products agree before and after the shift. Otherwise the other children are •, [•] or •• and their factors are c_12 and σ.
  - One detail in the consequence: δ′ must sit on two columns other than j with distinct nodes. Columns 1 and 2 work unless j = 2; then use column 1 and any column k ≠ 2 with c_k ≠ 0. j = 1 cannot occur, because stage 2 uses stage 1.
- **Lemma 16F [CHECKED],** including the sub-case j = p.
- **Lemma 16H(a), (b) [CHECKED].** Parts (c), (d) and Proposition 16G(c) were not re-derived.
- **Theorem 16E [CHECKED for the positions].** Class (U) and class (V) follow as written.
- **[ERROR, minor]** The clause "a_{11,10} = 0" in shape (III) has no derivation in the text. I tried three routes and none isolates a_{11,10}: D(1) at column 10, the decomposition of R_2 at column 10 (which has a free ρ_1-coefficient), and "row 11 annihilates D_3". The clause is not used in session 16's own arguments.

## 3. Work

### 3.0 Conventions and the standard facts, with their one-line proofs

An explicit s-stage tableau of order ≥ 9 with D(1) and b_s ≠ 0. D(1) at column s gives c_s = 1.

- **(F0) [PROOF]** There are at least five distinct weighted nodes. Otherwise a nonzero p of degree ≤ 4 vanishes on them, and Σ b_i p(c_i)² = ∫p² > 0 fails.
- **(F1) [PROOF]** Δ_r ∈ N_{8−r}. For v ∈ E_{8−r}, both b·(c^{r−1}∘Av) and b·((1−c^r)/r ∘ v) are order conditions, and both equal ∫_0^1 P_v(σ)(1−σ^r)/r dσ.
- **(F2) [PROOF]** N_{j+1}C ⊂ N_j and N_{j+1}A ⊂ N_j. For a row n with top stage T, (nA)(j) = 0 for j ≥ T.
- **(F3) [PROOF]** E_4 = P_4(c) ⊕ D_4 and dim P_4(c) = 5. If p(c) ∈ D_4 with deg p ≤ 4, then ∫p² = b·(p(c)∘p(c)) = 0. Hence dim N_4 = s − 5 − dim D_4.
- **(F4) [PROOF]** κ_4 ∈ N_4 and κ_4(s) = 5b_s ≠ 0. So dim 𝒩 = s − 6 − dim D_4. For w ∈ D_4: b∘w ∈ N_4, and **(★)** b∘w − (w_s/5)κ_4 ∈ 𝒩.

### 3.1 The column identity as an identity of functionals

For φ = Σ q_r u_r ∈ 𝒫, D(1) gives Δ_φ := Σ q_r Δ_r = b φ(C) A − b∘Φ(c), with Φ(y) = ∫_y^1 φ. Terms with b_l = 0 or c_l = 1 drop out, since φ(1) = 0. So

  **(CI)** Δ_φ(i) = Σ_{η≠1} S_η(i) φ(η) − b_i I_{c_i}(φ) for every column i.

Δ_φ ∈ 𝒩 by (F1), and Δ_φ(s) = 0.

**Lemma 17.1 [PROOF].**

(a) Take φ = (t−1)(t−η)². Then ev_η(φ) = 0, while I_y(φ) = ∫_y^1 (t−1)(t−η)² dt ≠ 0, because the integrand has the sign of t − 1 between y and 1.

(b) In the basis u_2, u_3, u_4:
- ev_x = (x−1)(1, x+1, x²+x+1);
- I_x = −(1−x)² g(x), with g(x) = (1/2, (2+x)/3, (3+2x+x²)/4).

Row reduction gives det[g(x); ũ(x); g(y)] = −(1−x)(x−y)²/24, with ũ(x) = (1, x+1, x²+x+1). The steps are g(x) − ½ũ(x) = (0, (1−x)/6, (1−x²)/4) and g(y) − g(x) = (y−x)(0, 1/3, (2+x+y)/4).

(c) det[ũ(y); ũ(x); g(x)] = (y−x)(1−x)(1+x−2y)/12. For y = (1+x)/2 the dependence is Simpson's rule: I_x = (1−x)[(2/3) ev_{(1+x)/2} + (1/6) ev_x] on 𝒫. ∎

**Lemma 17.2 (top) [PROOF].** By (F0), w_1 exists. For i > w_1, every weighted l > i has node 1, and b_i = 0 or c_i = 1; so (CI) gives Δ_φ(i) = 0. At w_1 the sum is empty, so Δ_φ(w_1) = −b_{w_1} I_{x_1}(φ). For φ = u_2 this is Δ_2(w_1) = b_{w_1}(1−x_1)²/2 ≠ 0. ∎

**Lemma 17.3 (non-carrier column) [PROOF].** Let i be weighted with c_i = y ≠ 1 and Δ_φ(i) = 0 for all φ ∈ 𝒫. Then S_η(i) ≠ 0 for at least two values η ≠ 1.

*Proof.* (CI) reads Σ_η S_η(i) ev_η = b_i I_y. With no nonzero mass, I_y = 0. With one, I_y ∈ ℝ ev_η. Both contradict Lemma 17.1(a). ∎

**Lemma 17.4 (rank) [PROOF].** The kernel of φ ↦ Δ_φ on 𝒫 has dimension ≤ 1.

*Proof.* Suppose the kernel K has dimension ≥ 2.
- By Lemma 17.2, I_{x_1} vanishes on K. Since I_{x_1} ≠ 0, K = ker I_{x_1}.
- By (F0) there is a largest weighted stage i with node y ∉ {1, x_1}. All weighted l > i have node 1 or x_1.
- (CI) on K gives S_{x_1}(i) ev_{x_1} − b_i I_y = 0 on ker I_{x_1}. So b_i I_y ∈ span(ev_{x_1}, I_{x_1}).
- This contradicts Lemma 17.1(b), since b_i ≠ 0. ∎

**Lemma 17.5 (pair) [PROOF].** Let i ≠ i′ be weighted, neither of them stage 1, with a common node ≠ 1. If ρ(i)/b_i = ρ(i′)/b_{i′} for all ρ ∈ 𝒩, then e_i − e_{i′} ∈ 𝒩.

*Proof.* For w ∈ D_4, apply the hypothesis to the row (★). The κ_4 terms are (w_s/5)K(c_i) at both stages (equal nodes, no e_1 term). So w_i = w_{i′}. Polynomials in c agree at i and i′ too. By (F3), e_i − e_{i′} annihilates E_4. It vanishes at stage s because c_i ≠ 1. ∎

**Lemma 17.6 (dead Δ_2) [PROOF]** (any s). Suppose Δ_2 A = 0. Let w′ be the second-highest stage of supp Δ_2; it exists because Δ_2·1 = 0, and the highest is w_1. Then w′ = w_2, a_{w_1,w_2} = 0, and Δ_φ(w_2) = −b_{w_2} I_{x_2}(φ) for all φ ∈ 𝒫.

*Proof.* Column j of Δ_2 A = 0, for w′ ≤ j < w_1, reads Δ_2(w_1) a_{w_1,j} = 0. So a_{w_1,j} = 0 for j ≥ w′. By (F0), w_2 exists.
- If w_2 > w′: Δ_2(w_2) = 0, but (CI) with φ = u_2 gives Δ_2(w_2) = b_{w_1}(x_1−1)a_{w_1,w_2} + b_{w_2}(1−x_2)²/2 = b_{w_2}(1−x_2)²/2 ≠ 0.
- If w_2 < w′: w′ has zero weight or node 1, and the only weighted stage above it with node ≠ 1 is w_1. So Δ_2(w′) = b_{w_1}(x_1−1)a_{w_1,w′} = 0, against w′ ∈ supp Δ_2.
- So w′ = w_2. Then (CI) at w_2, with a_{w_1,w_2} = 0, gives the formula. ∎

### 3.2 Theorem 17A (= Theorem 13A)

**Theorem 17A [PROOF].** Let an explicit s-stage method of order ≥ 9 satisfy D(1), b_s ≠ 0, and have no two equal rows of A. Then dim 𝒩 ≥ 3. Equivalently, dim D_4 ≤ s − 9.

*Proof.* By Lemma 17.4, {Δ_φ} ⊂ 𝒩 has dimension ≥ 2. Suppose dim 𝒩 = 2. Then 𝒩 = {Δ_φ : φ ∈ 𝒫}, and by Lemma 17.2 every row of 𝒩 vanishes above w_1.

One fact is used three times:

**(One-node)** 𝒩 is not supported on the stages of a single node value γ.
- By (F0) there is a largest weighted stage j with node y ∉ {1, γ}.
- It is a non-carrier, and every weighted stage above it has node 1 or γ.
- This contradicts Lemma 17.3.

By (F1), Δ_2 ∈ 𝒩 ∩ N_6 and Δ_3 ∈ 𝒩 ∩ N_5. By (F2), n ∈ 𝒩 ∩ N_5 implies nC, nA ∈ 𝒩. Split by dim(𝒩 ∩ N_5) ∈ {1, 2}.

**Case 1: 𝒩 ⊂ N_5.** Then 𝒩C ⊂ 𝒩 and 𝒩A ⊂ 𝒩.

- **Single-node rows.** Right multiplication by C is diagonal on the row space, so it is diagonalisable on the invariant plane 𝒩. Hence 𝒩 = span(ρ_1, ρ_2) with ρ_a supported on one node value γ_a.
- **Distinct nodes.** If γ_1 = γ_2, (One-node) is contradicted. So γ_1 ≠ γ_2 and the supports C_1, C_2 are disjoint.
- **The dead row.** Label so that top(ρ_1) < top(ρ_2). Every nonzero row of 𝒩 has top equal to top(ρ_1) or top(ρ_2). By (F2), ρ_1 A ∈ 𝒩 has top below top(ρ_1). So **ρ_1 A = 0**.
- **The functional α.** Write Δ_φ = α(φ)ρ_1 + β(φ)ρ_2, with α, β linear on 𝒫. At a stage i of C_1, Δ_φ(i) = α(φ)ρ_1(i).

*Step 1: the top non-carrier.* Let j* be the largest weighted stage with node ≠ 1 that is not a carrier.
- It exists: otherwise all weighted nodes lie in {γ_1, γ_2, 1}, against (F0).
- Every weighted stage above j* with node ≠ 1 is a carrier, so its node is γ_1 or γ_2.
- By Lemma 17.3: γ_1, γ_2 ≠ 1, S_{γ_1}(j*) ≠ 0 and S_{γ_2}(j*) ≠ 0.
- So some weighted l ∈ C_1 above j* has a_{l,j*} ≠ 0.
- Column j* of ρ_1 A = 0 reads Σ_{l∈C_1, l>j*} ρ_1(l) a_{l,j*} = 0. So a second member of C_1 lies above j*.

Let t > t′ be the two highest members of C_1 (any weights). Both are above j*, so t′ ≠ 1.

*Step 2: the two top members of C_1.* Column j of ρ_1 A = 0, for t′ ≤ j < t, gives a_{t,j} = 0. Above j* the weighted stages with node ≠ 1 lie in C_1 ∪ C_2. So (CI) gives:
- at t: S_{γ_2}(t) ev_{γ_2} − b_t I_{γ_1} = ρ_1(t) α;
- at t′: S_{γ_2}(t′) ev_{γ_2} − b_{t′} I_{γ_1} = ρ_1(t′) α. The only member of C_1 above t′ is t, and a_{t,t′} = 0.

Eliminating α:

  [ρ_1(t′)S_{γ_2}(t) − ρ_1(t)S_{γ_2}(t′)] ev_{γ_2} = [ρ_1(t′)b_t − ρ_1(t)b_{t′}] I_{γ_1}.

By Lemma 17.1(a) both brackets vanish. So ρ_1(t′) b_t = ρ_1(t) b_{t′}, with ρ_1(t), ρ_1(t′) ≠ 0. Either both weights are nonzero or both are zero.

*Step 3(i): b_t, b_{t′} ≠ 0.*
- Then ρ_1/b agrees at t and t′, and ρ_2 vanishes at both.
- By Lemma 17.5, e_t − e_{t′} ∈ 𝒩.
- This row sits on node γ_1, so it is a multiple of ρ_1.
- Hence (e_t − e_{t′})A = 0: rows t and t′ of A are equal. Contradiction.

*Step 3(ii): b_t = b_{t′} = 0.*
- The identity at t gives α = κ ev_{γ_2} with κ = S_{γ_2}(t)/ρ_1(t).
- Let i_0 be the highest weighted member of C_1 above j*. It exists by Step 1.
- The members of C_1 above i_0 have zero weight, so (CI) at i_0 reads S_{γ_2}(i_0) ev_{γ_2} − b_{i_0} I_{γ_1} = ρ_1(i_0) κ ev_{γ_2}.
- So b_{i_0} I_{γ_1} ∈ ℝ ev_{γ_2}, and Lemma 17.1(a) gives b_{i_0} = 0. Contradiction.

Case 1 is impossible.

**Case 2: 𝒩 ∩ N_5 = ℝΔ_2.**
- Δ_2 C ∈ 𝒩 ∩ N_5, so Δ_2 C = xΔ_2: Δ_2 sits on one node value x, and x = x_1 by Lemma 17.2.
- Δ_2 A ∈ 𝒩 ∩ N_5 has top below w_1 = top(Δ_2), so Δ_2 A = 0.
- By Lemma 17.6, the second-highest carrier of Δ_2 is w_2. So x_2 = x, and Δ_φ(w_2)/b_{w_2} = −I_x(φ) = Δ_φ(w_1)/b_{w_1} for all φ ∈ 𝒫.
- Since 𝒩 = {Δ_φ}, every ρ ∈ 𝒩 has ρ/b equal at w_1 and w_2.
- w_2 ≠ 1, because (F0) gives at least four weighted stages with node ≠ 1.
- By Lemma 17.5, ε := e_{w_1} − e_{w_2} ∈ 𝒩.
- If ε ∝ Δ_2, then εA = 0 and rows w_1, w_2 of A are equal. Contradiction.
- Otherwise 𝒩 = span(Δ_2, ε) is supported on node x, against (One-node).

Both cases are impossible, so dim 𝒩 ≥ 3. By (F4), dim D_4 = s − 6 − dim 𝒩 ≤ s − 9. ∎

**How this differs from session 13's proof, as far as the STATE shows it.**
- Session 13 reduced to shapes by the support of Δ_2 and worked "at the two highest members of each carrier group".
- Here the split is by dim(𝒩 ∩ N_5). That makes the single-node structure a one-line consequence of C-invariance.
- Only the group of the dead row is needed.
- Zero-weight carriers are handled without a separate case: Step 3(ii), and the branch w_2 < w′ of Lemma 17.6. Session 13 had flagged that treatment for a referee.
- I did not find any configuration in which the bound fails.

**What the proof uses.**
- The order conditions up to order 9: (F0), (F1), (F3), (F4).
- D(1).
- b_s ≠ 0.
- "No two equal rows", in Step 3(i) and in Case 2.
- No statement of Fang and no use of Butcher's bound.

**Corollary 17B [PROOF, given the lower bound dim D_4 ≥ 3 and Butcher's bound].** At 12 stages of order 9 with D(1): dim D_2, D_3, D_4 = 1, 2, 3, dim N_4 = 4 and dim 𝒩 = 3.
- Butcher's bound gives b_12 ≠ 0 and no equal rows, since otherwise the method reduces to 11 stages.
- Theorem 17A gives dim D_4 ≤ 3.
- dim D_4 ≥ 3 is Lemma 14.1 (stated in Appendix 3, checked by session 15, not re-proved here) or Fang's Theorem 1.

So every result of sessions 13 to 16 that cites Theorem 13A stands as stated.

**Sanity.**
- *13 stages.* dim 𝒩 = 3 in all known sets, so the hypothesis "dim 𝒩 = 2" is never met. The inequality reads dim D_4 ≤ 4 and is attained.
- *Third set.* There Δ_2 = δ(e_11 − e_12) with rows 11 and 12 different, so Δ_2 A ≠ 0. This is consistent with 𝒩 ∩ N_5 being more than ℝΔ_2: the brief reports that Δ_3 is spread and that L_5 has dimension 2.
- *11 stages.* The theorem gives dim D_4 ≤ 2, against dim D_4 ≥ 3. So no irreducible 11-stage method of order 9 has D(1), in line with Butcher.
- *Lemma 17.4 at 13 stages.* The known sets have dim L_4 = 3 with Δ_3 = (linear)·Δ_2 and Δ_4 = (quadratic)·Δ_2 on a spread Δ_2, so the rank is 3. Consistent.

### 3.3 A frame for the open rows

**Remark 17C [PROOF]** (12 stages, order 9, D(1), so dim 𝒩 = 3). Let d = dim(𝒩 ∩ N_5). Then 1 ≤ d ≤ 3, and 𝒩 ∩ N_5 contains:
- Δ_2, Δ_2 C, Δ_3, Δ_2 A;
- every b∘w with w ∈ D_3 and w_12 = 0;
- ((b∘τ)A), because b∘τ ∈ N_6.

The two extreme values:
- **d = 3.** 𝒩 is invariant under C and under A. So 𝒩 = span(ρ_1, ρ_2, ρ_3) with single-node rows, and A is nilpotent on 𝒩. The row of 𝒩 with the lowest top is dead.
- **d = 1.** By the first two lines of Case 2 and Lemma 17.6: Δ_3 = (2(2+x)/3)Δ_2; Δ_2 is a dead row on the node x = x_1 = x_2; a_{w_1,w_2} = 0; Δ_r(w_2)/b_{w_2} = Δ_r(w_1)/b_{w_1} for r = 2, 3, 4. Every w ∈ D_3 with w_12 = 0 vanishes on the weighted stages outside supp Δ_2. In particular (1−c)τ does, so τ vanishes on every weighted stage with node ∉ {1, x} (the defect abscissae lie in {x, 1}).

In setting (C) with w_1 ∈ B, Lemma 15.4(d) says d = 2.

**Remark 17D [SKETCH]** (how (CI) re-reads session 15). In rows M = 2, the decomposition (D) of session 16 is (CI) with the masses of the pairs written as B_a ev_{γ_a} R_a(j). Theorem 15A's determinant is Lemma 17.1(b). For the shapes (I) and (III), Lemma 17.1(c) singles out the Simpson geometry γ_1 = (1+x)/2. That is the only position of the pair node for which a column carrying masses at γ_1 and x can produce a multiple of I_x. It should be the first sub-case to isolate in E1.

## 4. Computations to run

### Script S: the functional lemmas and the top identity, exactly

**Purpose.**
1. Lemma 17.1: the two determinants, Simpson's identity, and the sign form of I_y((t−1)(t−η)²).
2. The identities G_r = (1−x)² g_r and I_x(u_r) = −G_r(x).
3. (CI) and Lemma 17.2 on a random rational tableau with D(1) imposed and two stages at node 1. No order conditions are needed; these are identities.

```python
import random
from fractions import Fraction as F
import sympy as sp

t, x, y, eta = sp.symbols('t x y eta')
u = [t**(r-1) - 1 for r in (2, 3, 4)]
I = lambda z: [sp.integrate(f, (t, z, 1)) for f in u]
ev = lambda z: [f.subs(t, z) for f in u]

# Part 1: G_r and I_x(u_r)
g = [sp.Rational(1, 2), (2 + x)/3, (3 + 2*x + x**2)/4]
for r, gr, Ir in zip((2, 3, 4), g, I(x)):
    G = (1 - x) - (1 - x**r)/r
    assert sp.expand(G - (1 - x)**2*gr) == 0
    assert sp.expand(Ir + G) == 0
print('Part 1 OK: G_r = (1-x)^2 g_r and I_x(u_r) = -G_r(x)')

# Part 2: Lemma 17.1
d_b = sp.Matrix([I(x), ev(x), I(y)]).det()
assert sp.expand(d_b - (x - 1)**4*(y - 1)**2*(x - y)**2/24) == 0
print('17.1(b) OK: det[I_x, ev_x, I_y] =', sp.factor(d_b))
d_c = sp.Matrix([ev(y), ev(x), I(x)]).det()
assert sp.expand(d_c - (y - 1)*(y - x)*(1 + x - 2*y)*(1 - x)**4/12) == 0
print('17.1(c) OK: det[ev_y, ev_x, I_x] =', sp.factor(d_c))
mid = (1 + x)/2
for k in range(3):
    assert sp.expand(I(x)[k] - (1 - x)*(sp.Rational(2, 3)*ev(mid)[k] + sp.Rational(1, 6)*ev(x)[k])) == 0
print('Simpson OK: I_x = (1-x)(2/3 ev_{(1+x)/2} + 1/6 ev_x) on cubics vanishing at 1')
J = sp.integrate((t - 1)*(t - eta)**2, (t, y, 1))
a, b = 1 - eta, 1 - y
assert sp.expand(J + b**2*(a**2/2 - sp.Rational(2, 3)*a*b + b**2/4)) == 0
assert sp.Rational(2, 3)**2 - 4*sp.Rational(1, 2)*sp.Rational(1, 4) < 0
print('17.1(a) OK: I_y((t-1)(t-eta)^2) = -(1-y)^2 * (positive definite form)')

# Part 3: (CI) and the top lemma on random tableaux with D(1); stages s-1 and s at node 1
def trial(seed, s=9):
    rnd = random.Random(seed)
    rq = lambda: F(rnd.randint(-5, 5), rnd.randint(1, 4))
    A = [[F(0)]*s for _ in range(s)]
    for i in range(1, s):
        for j in range(i):
            A[i][j] = rq()
    A[s-1][s-2] = F(0)
    for i in (s-2, s-1):                       # force node 1 on the last two stages
        A[i][0] += 1 - sum(A[i])
    c = [sum(row) for row in A]
    assert all(c[i] != 1 for i in range(s-2)) and c[s-2] == 1 and c[s-1] == 1
    b = [F(0)]*s
    b[s-1], b[s-2] = F(3, 5), F(-2, 7)
    for j in range(s-3, -1, -1):               # D(1): b_j (1-c_j) = sum_{i>j} b_i a_ij
        b[j] = sum(b[i]*A[i][j] for i in range(j+1, s))/(1 - c[j])
    assert all(sum(b[i]*A[i][j] for i in range(s)) == b[j]*(1 - c[j]) for j in range(s))
    w1 = max(i for i in range(s) if b[i] != 0 and c[i] != 1)
    for r in (2, 3, 4):
        Delta = [sum(b[i]*c[i]**(r-1)*A[i][j] for i in range(s)) - b[j]*(1 - c[j]**r)/r for j in range(s)]
        for j in range(s):
            G = (1 - c[j]) - (1 - c[j]**r)/r
            ci = sum(b[l]*(c[l]**(r-1) - 1)*A[l][j] for l in range(j+1, s)) + b[j]*G
            assert Delta[j] == ci, ('CI fails', seed, r, j)
        assert all(Delta[j] == 0 for j in range(w1+1, s)), ('top fails', seed, r)
        gr = {2: F(1, 2), 3: (2 + c[w1])/3, 4: (3 + 2*c[w1] + c[w1]**2)/4}[r]
        assert Delta[w1] == b[w1]*(1 - c[w1])**2*gr and Delta[w1] != 0 or r > 2
    return w1

print('Part 3 OK: (CI) and Lemma 17.2 on', len([trial(k) for k in range(20)]), 'random D(1) tableaux')
```

**Confirms.** Four "OK" lines for Parts 1 and 2, and "Part 3 OK … 20 random D(1) tableaux". Then Lemma 17.1, the identity (CI) and Lemma 17.2 are verified exactly. These are the algebraic inputs of Lemmas 17.3, 17.4, 17.6 and of Theorem 17A. The same determinant serves Theorem 15A and Lemma 16.1.

**Refutes.** Any failed assertion.
- A failure in 17.1(b) breaks Lemma 17.4, and with it "dim 𝒩 ≥ 2" and Theorem 15A's Step 3.
- A failure in 17.1(a) breaks Lemma 17.3 and Steps 2 and 3 of Case 1.
- A failure in Part 3 breaks (CI) itself.

**Not covered.** The logical structure of Theorem 17A (C-invariance, the dead row, the pair lemma) is a hand proof. It can only be tested on a tableau of order 9. Script N of session 13 does that on the 13-stage sets: dim 𝒩 = 3, and Lemma 17.5's conclusion on the two node-sharing stages of the third set.

**Still pending.** Scripts I (session 8), M (12), N (13), P (14), Q (15), R (16).


---

<!-- session 18, 2026-12-10 08:50, 23 min -->

and (II) of Theorem 16E are empty (by Corollary 18A′ they force z = 3 and b_1 ≠ 0).

*Proof.* By Lemma 18.2, B is the left Radau rule: stage 1, plus four stages whose nodes are the four roots of D. Let t_1 > t_2 > t_3 be the top three B-stages, with nodes x_1, x_2, x_3. These are distinct roots of D, so they lie in (0, 1). B-stages are not pair stages, so ρ_1 vanishes at them. From the definition of Q_φ:

- Q_φ(t_1) = −b_{t_1} I_{x_1}(φ),
- Q_φ(t_2) = b_{t_1} a_{t_1 t_2} ev_{x_1}(φ) − b_{t_2} I_{x_2}(φ),
- Q_φ(t_3) = b_{t_1} a_{t_1 t_3} ev_{x_1}(φ) + b_{t_2} a_{t_2 t_3} ev_{x_2}(φ) − b_{t_3} I_{x_3}(φ).

I go through the trichotomy of Proposition 18B.

**Case (A)**: Δ_2 ∈ ℝρ_1 and 𝒩 ∩ N_5 = span(ρ_1, R_1).

1. At every B-column j: Δ_2(j) = 0, Δ_3(j) = a_3 R_1(j), and R_2(j) = g R_1(j). The last holds because G = β_1R_1 + β_2R_2 ∈ 𝒩 ∩ N_5 and β_2 ≠ 0.
2. For quadratic φ (q_4 = 0), identity (E) becomes Q_φ(j) = R_1(j) Θ_A(φ), where Θ_A = a_3·(t²-coefficient) − B_1 ev_{γ_1} − B_2 g ev_1 is one fixed functional on P_2.
3. Column t_1: −b_{t_1} I_{x_1} = R_1(t_1) Θ_A. Since I_{x_1}(1) = 1 − x_1 ≠ 0, R_1(t_1) ≠ 0 and Θ_A is a multiple of I_{x_1}.
4. Column t_2: b_{t_1}a_{t_1t_2} ev_{x_1} − b_{t_2} I_{x_2} ∈ ℝ I_{x_1}. Since b_{t_2} ≠ 0, I_{x_2} ∈ span(ev_{x_1}, I_{x_1}) on P_2.
5. This contradicts Lemma 18.1(a) with x = x_1, y = x_2.

**Case (B2)**: R_1 ∈ span(ρ_1, Δ_2), Δ_2 ∉ ℝρ_1, so 𝒩 ∩ N_5 = span(ρ_1, Δ_2).

1. At a B-column j with c_j ≠ θ: Δ_2(j) = 0, hence R_1(j) = 0, Δ_3(j) = 0 and G(j) = 0, so R_2(j) = 0.
2. Identity (E) then gives Q_φ(j) = q_4 Δ_4(j). In particular Q_φ(j) = 0 for every quadratic φ.
3. The nodes x_1, x_2 are distinct, so one of t_1, t_2 has node ≠ θ.
4. If it is t_1: φ = 1 gives −b_{t_1}(1 − x_1) = 0, which is false.
5. If it is t_2 (so θ = x_1): φ = (t − x_1)² gives −b_{t_2} ∫_{x_2}^{1} (t − x_1)² dt = 0, which is false because x_2 ≠ 1.

**Case (B1)**: 𝒩 ∩ N_5 = span(ρ_1, Δ_2). At every clean B-column (node ≠ θ), Q_φ(j) = R_1(j) Θ(φ) for all cubics φ, with the single functional Θ of Proposition 18B. Nodes on B are distinct, so at most one of t_1, t_2, t_3 is unclean.

- **(i) t_1 and t_2 clean.** Column t_1 gives R_1(t_1) ≠ 0 and Θ ∈ ℝ I_{x_1}. Column t_2 gives I_{x_2} ∈ span(ev_{x_1}, I_{x_1}) on P_3, hence on P_2. This contradicts Lemma 18.1(a).
- **(ii) t_1 unclean (θ = x_1), t_2 and t_3 clean.**
  - Column t_2: the functional b_{t_1}a_{t_1t_2} ev_{x_1} − b_{t_2} I_{x_2} is non-zero (test φ = (t − x_1)²). So R_1(t_2) ≠ 0 and Θ ∈ span(ev_{x_1}, I_{x_2}).
  - Column t_3: I_{x_3} ∈ span(ev_{x_1}, ev_{x_2}, I_{x_2}) on P_3, using b_{t_3} ≠ 0.
  - Lemma 18.1(b) with (x, y, w) = (x_1, x_2, x_3) gives h(x_1, x_2, x_3) = 0.
  - Write h = d(4d − 3L) + (2L − 3d)(w − y). If 2L = 3d then h = −d²/2 ≠ 0. Otherwise h = 0 means x_3 = w*(x_1, x_2).
  - x_3 is a root of D different from x_1 and x_2. Table T shows that w*(ξ_i, ξ_j) is never a third root. Contradiction.
- **(iii) t_2 unclean (θ = x_2), t_1 and t_3 clean.** Column t_1 gives Θ ∈ ℝ I_{x_1}. Column t_3 gives I_{x_3} ∈ span(ev_{x_1}, ev_{x_2}, I_{x_1}). Lemma 18.1(b) with (x, y, w) = (x_2, x_1, x_3) gives h(x_2, x_1, x_3) = 0, i.e. x_3 = w*(x_2, x_1). Table T excludes this as well.
- **(iv) t_3 unclean.** Then t_1 and t_2 are clean, which is (i).

All cases are contradictory. ∎

*What the proof rests on.* It uses Fang's Theorems 1 and 2 (through setting (C)), Theorems 13A/17A, 15A and 16E, Corollary 18A′, Lemma 18.2 and Proposition 18B. The only numerical ingredient is Table T, computed by hand; its smallest margin is 0.095, between w*(ξ_2, ξ_4) = 0.2350 and ξ_1 = 0.1398. Script T re-checks the table numerically and exactly. The statement "h ≠ 0 at all 24 ordered triples of distinct roots of D" is [CHECKED by hand] here, and its exact confirmation is [NEEDS COMPUTATION].

### 3.5 The same analysis without the Radau rule

**Proposition 18D [PROOF].** In setting (C), let t_1 > t_2 > t_3 be the top three B-stages, with nodes x_1, x_2, x_3, and suppose none of these nodes equals 1. Then alternative (B1) of Proposition 18B holds, and one of the following is true:

- θ = x_1 and h(x_1, x_2, x_3) = 0;
- θ = x_2 and h(x_2, x_1, x_3) = 0.

*Proof.* The proof of Theorem 18C used the Radau rule only at the final appeal to Table T. Cases (A), (B2) and (B1)(i),(iv) used only that the nodes are distinct and ≠ 1, that the weights are non-zero, and that |B| = 8 − z ≥ 3. Cases (B1)(ii),(iii) give the two equations. ∎

**Consequences for the rest of E1 [SKETCH].** By Corollary 18A′ and Theorem 18C, the surviving M = 2 configurations with D(1) are shapes (III) and (IV) with either z = 2 and b_1 ≠ 0, or z = 3 and b_1 = 0.

- In shape (III), θ = x_1 by Proposition 18B, so the equation is h(x_1, x_2, x_3) = 0 with x_1 = c_11.
- In both surviving layouts the B-nodes come from a family with one or two parameters (STATE), and Proposition 18D cuts it by one equation.
- A second equation should come from identity (E) at the fourth B-column, using the same functional Θ.
- A third should come from Remark 18E (m ≤ 3; D_4 spanned by single-node vectors), combined with the row method of Theorem 18A.

Session 19 should write these out for shape (III) first. I have not derived the fourth-column equation, so I claim nothing about it.

**Where 12 stages enters [PROOF].** The single functional Θ exists because dim(𝒩 ∩ N_5) = 2, which needs dim 𝒩 = 3 and n_5 ≤ 12 − 9 = 3. With 13 stages there is one more free row and one more unknown functional, the top-three-column argument closes nothing, and this is consistent with the known 13-stage methods.

## 4. Computations to run

**Script T.** Its four parts check:

1. t·D(t) is orthogonal to cubics on [0, 1] (Lemma 18.2).
2. The elimination −s²(s − 1)²/4 in Theorem 18A (= 14B).
3. The closed forms of Lemma 18.1(a) and (b).
4. Table T, numerically at 40 digits and exactly by resultants.

```python
import itertools
import sympy as sp
from mpmath import mp, polyroots

t, x, y, w, s, r, a = sp.symbols('t x y w s r a')
Dp = lambda z: 126*z**4 - 280*z**3 + 210*z**2 - 60*z + 5      # 126 * D

# Part 1: Radau quartic
assert all(sp.integrate(t*Dp(t)*t**k, (t, 0, 1)) == 0 for k in range(4))
print('Part 1 OK: t*D(t) orthogonal to cubics; D irreducible over Q:',
      sp.Poly(Dp(t), t).is_irreducible)

# Part 2: elimination in Theorem 18A (m >= 3) = Theorem 14B
sol = sp.solve([r/2 + a - s**2/2, r/3 + a - s**3/3], [r, a], dict=True)[0]
E3 = sp.factor((r/4 + a - s**4/4).subs(sol))
assert sp.expand(E3 + s**2*(s - 1)**2/4) == 0
print('Part 2 OK:', E3)

# Part 3: Lemma 18.1
ev = lambda z: [z**k for k in range(4)]
Iv = lambda z: [(1 - z**(k + 1))/sp.Integer(k + 1) for k in range(4)]
H = sp.Matrix([ev(x), ev(y), Iv(y), Iv(w)]).det()
print('factor(H) =', sp.factor(H))
h = 4*(x - y)**2 - 3*(x - y)*(1 + w - 2*y) + 2*(1 - y)*(w - y)
ratio = sp.cancel(H/((x - y)*(w - y)**2*(1 - y)**2*(1 - w)*h))
print('18.1(b): H / [(x-y)(w-y)^2(1-y)^2(1-w) h] =', ratio)
assert ratio.is_number and ratio != 0
H2 = sp.Matrix([ev(x)[:3], Iv(x)[:3], Iv(y)[:3]]).det()
assert sp.expand(H2 - (1 - x)**2*(1 - y)*(y - x)**2/6) == 0
print('18.1(a) OK')

# Part 4: Table T, numerically and exactly
mp.dps = 40
xi = sorted(z.real for z in polyroots([126, -280, 210, -60, 5],
                                      maxsteps=200, extraprec=200))
print('roots of D:', [mp.nstr(v, 10) for v in xi])
wstar = lambda X, Y: Y + (X - Y)*(3*(1 - Y) - 4*(X - Y))/(2*(1 - Y) - 3*(X - Y))
worst = None
for i, j in itertools.permutations(range(4), 2):
    ws = wstar(xi[i], xi[j])
    gap = min(abs(ws - xi[k]) for k in range(4) if k not in (i, j))
    print('x = xi_%d, y = xi_%d: w* = %s, gap = %s'
          % (i + 1, j + 1, mp.nstr(ws, 8), mp.nstr(gap, 6)))
    worst = gap if worst is None else min(worst, gap)
print('minimal gap:', mp.nstr(worst, 8))

D1 = sp.cancel((Dp(y) - Dp(x))/(y - x))          # other three roots, in y
D2 = sp.cancel((D1.subs(y, w) - D1)/(w - y))     # remaining two roots, in w
R1 = sp.resultant(sp.expand(h), sp.expand(D2), w)
R2 = sp.resultant(sp.expand(R1), sp.expand(D1), y)
g = sp.gcd(sp.Poly(R2, x), sp.Poly(Dp(x), x))
print('exact: degree of gcd(R2, D) =', g.degree())
assert g.degree() == 0 and worst > mp.mpf('0.05')
print('Part 4 OK: h != 0 at all 24 ordered triples of distinct Radau nodes')
```

**Confirming outcome.**

- Every assertion passes.
- Part 3 prints a non-zero rational constant for the ratio.
- Part 4 prints the twelve values of Table T (row ξ_1: 0.0206, −0.0781, −0.1340; row ξ_2: 0.5977, 0.2950, 0.2350; row ξ_3: −4.71, 1.0671, 0.6445; row ξ_4: 0.8763, 0.8700, 0.8240), a minimal gap near 0.095, and gcd degree 0.

This would confirm Lemma 18.1 and the finite check inside Theorem 18C.

**Refuting outcomes.**

- A failed ratio assertion means the closed form h of Lemma 18.1(b) is wrong. The printed `factor(H)` then shows the correct factor, and Table T must be redone with it.
- A gcd of positive degree, or a gap below 0.05, means some triple of Radau nodes satisfies h = 0. Cases (B1)(ii),(iii) of Theorem 18C would then be open for the triples (c_{t_1}, c_{t_2}, c_{t_3}) with zero gap in the printed list.
- A failure in Part 2 would hit Theorem 18A and, through Corollary 18A′, the reduction of shapes (I) and (II) to z = 3.

**Still pending from earlier sessions.** Scripts I, M, N, P, Q, R and S have not been reported back. In Script S the assertion on `d_c` must be changed to `d_c + (y - 1)*(y - x)*(1 + x - 2*y)*(1 - x)**4/12` (the sign slip of Lemma 17.1(c), section 2). The last assertion of its Part 3 is vacuous for r > 2 because of operator precedence, which is harmless.


---

<!-- session 19, 2026-12-10 09:05, 15 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. Shapes (I) and (II) of Theorem 16E are empty, and so is the whole sub-row "M = 2, z = 3, b_1 ≠ 0" under D(1), in all four shapes. Left in rows M = 2 with D(1): shapes (III) and (IV) with z = 2, or with z = 3 and b_1 = 0.

**Session 18's reply reached me cut.** Its STATE, its check and most of its work were missing; the "STATE written in session 18" above is session 17's. I saw only the last line of the statement of Theorem 18C, its proof, Proposition 18D and Script T. I rebuilt the statements that proof uses and re-proved them (section 2). The proofs of Theorem 18A and Corollary 18A′ are lost, so I replaced them by Theorem 19B.

**Notation** (setting (C) of session 16: 12 stages, order 9, D(1), M = 2, Fang's Theorem 2, P_2 = {p, 12} at node 1).
- P_1 = {i_1′ < i_1} at node γ_1 ≠ 1, weights ∓B_1; b_12 = B_2 = −b_p.
- ρ_1 = e_{i_1} − e_{i_1′}, ρ_2 = e_12 − e_p, R_a = ρ_a A, β_a = B_a τ_(a), G = β_1R_1 + β_2R_2 = (b∘τ)A.
- B = weighted stages with τ = 0 (distinct nodes), Z = zero-weight stages, z′ = |Z∖{1}|.
- T = supp τ (so T ⊂ Z ∪ P_1 ∪ P_2), m = number of node values on T.
- 𝒩 = rows of N_4 vanishing at stage 12 (dim 3); d = dim(𝒩 ∩ N_5).
- t_1 > t_2 > t_3 are the top three B-stages, with nodes x_1, x_2, x_3.
- On cubics: ev_x(φ) = φ(x), I_x(φ) = ∫_x^1 φ, coef_k = coefficient of t^k; φ = Σ_{r=1}^4 q_r t^{r−1}.
- Q_φ(j) = Σ_{i∈B, i>j} b_i a_ij φ(c_i) − b_j I_{c_j}(φ).
- h(x, y, w) = 4(x−y)² − 3(x−y)(1+w−2y) + 2(1−y)(w−y).
- φ_0 = (t − γ_1)(t − 1).

**Restored from session 18, each re-derived here.**
- **Identity (E) [PROOF].** At a B-column j, for every cubic φ: Q_φ(j) = Σ_{r=2}^4 q_r Δ_r(j) − B_1R_1(j)φ(γ_1) − B_2R_2(j)φ(1).
- **Proposition 18B [PROOF, given Lemmas 14.5(a), 15.4(a), Theorem 13A].** d = 2, and exactly one of:
  - (A) Δ_2 ∈ ℝρ_1 and 𝒩 ∩ N_5 = span(ρ_1, R_1);
  - (B2) 𝒩 ∩ N_5 = span(ρ_1, Δ_2) ∋ R_1;
  - (B1) 𝒩 ∩ N_5 = span(ρ_1, Δ_2) ∌ R_1.

  In (B): off P_1, Δ_2 lives on one node θ. In (B1): at every B-column with node ≠ θ ("clean"), Q_φ(j) = R_1(j)Θ(φ) for all cubics, with one functional Θ.
- **Lemma 18.1 [CHECKED by hand].**
  - (a) On quadratics, det(ev_x, I_x, I_y) = ±(1−x)²(1−y)(y−x)²/6.
  - (b) On cubics, det(ev_x, ev_y, I_y, I_w) = const·(x−y)(w−y)²(1−y)²(1−w)·h(x, y, w).
- **Table T [CHECKED by hand, 4 digits].** h ≠ 0 at all ordered triples of distinct roots of D; smallest margin 0.095.
- **Proposition 18D [CHECKED].** In (C), if x_1, x_2, x_3 ≠ 1, then (B1) holds and either θ = x_1 with h(x_1, x_2, x_3) = 0, or θ = x_2 with h(x_2, x_1, x_3) = 0.

**New this session.**
- **Theorem 19A [PROOF; hand numerics, Scripts T and U confirm].** Setting (C) with z = 3 and b_1 ≠ 0 is empty, in every shape. This is session 18's Theorem 18C; its proof never used shapes (I), (II). I added a case d = 3, so the theorem no longer needs Lemma 15.4(a).
- **Theorem 19B [PROOF, given Corollary 14.3, Theorem 14B, Lemmas 13C, 15.1, Fang's Theorem 2].** Shapes (I) and (II) force z = 3 and b_1 ≠ 0. This replaces the lost Corollary 18A′.
- **Corollary 19C [PROOF].** Shapes (I), (II) are empty. With Theorem 15A: no 12-stage method of order 9 with D(1) has M = 2, z = 3, b_1 ≠ 0.
- **Lemma 19.2 (Θ explicit) [PROOF].** In (B1), Θ = a_4·coef_3 − B_1(ev_{γ_1} − κ·ev_1) with κ = τ_(1)/τ_(2), and Θ(φ_0) = 0.
  - If θ = x_2 (possible only when w_1 = i_1, shape (IV)): γ_1 = (1 + 2x_1)/3 and τ_(2) = −3τ_(1).
  - If θ = x_1: b_{t_1} a_{t_1 t_2} (x_1 − γ_1)(x_1 − 1) = b_{t_2}(1 − x_2)²(3γ_1 − 1 − 2x_2)/6.
- **Remark [PROOF].** The fourth B-column gives no equation by itself. Session 18's expectation of one is withdrawn.
- **Lemma 19.4 (layout) [PROOF].** In shapes (III), (IV) with m ≥ 3 (surviving z): {2, 3, 4, e} = (Z∖{1}) ∪ {i_1′, p} with e ∈ {5, 6} and c_2, c_3, c_4 distinct; every other stage in 5..i_1 − 1 is a B-stage; t_2 = 9, t_3 = 8.
- **Lemmas 19.3, 19.5 [PROOF]:** two tools for E2 (section 3.6).

**Where 12 stages is used.** In dim 𝒩 = 3 (Theorem 13A) and in the low-stage counts of Theorem 14B. At 13 stages dim 𝒩 = 4, the single functional Θ becomes two, and nothing here applies.

**Dependencies not checked in this project.** Fang's Theorem 2 and Lemma 6. Scripts I, M, N, P, Q, R, S, T have not been reported back.

**Agenda status.**
- R, A, B, C, D: settled as before. D2: (α) open.
- E, rows M = 2 with D(1): open only in shapes (III), (IV) with z = 2 (b_1 ≠ 0) or z = 3, b_1 = 0. There (B1) holds if x_1, x_2, x_3 ≠ 1, with one equation h = 0 and Lemma 19.2. For m ≥ 3 the layout is Lemma 19.4; m = 2 is not analysed. Script U part 4 lists the finitely many candidate B-node sets for z = 3, b_1 = 0. I park E1 here as a reduced system.
- E, rows M = 1: untouched, two seed lemmas. Rows M = 0 with z ≥ 2: open as in session 14.
- F: unchanged. G: open.

**Plan for the remaining sessions (about 9).** 20–21: E2. 22–23: E3. 24: D2 and the E1 remainder, as explicit systems with scripts. 25: F. 26: G, complete draft. 27 on: buffer and repairs.

**Where session 20 should start (E2, M = 1 with D(1)).**
1. Sub-case m ≥ 3. By Lemma 19.5, σ = b·1_S ∈ N_6 has zero sum, and all defects of degree ≤ 4 vanish on B = J∖S. Write (E′): Q_φ(j) = Δ_φ(j) − φ(γ)(σA)(j) for j ∉ S.
2. Split by d and by whether Δ_2 ∈ ℝσ. In the branch 𝒩 ∩ N_5 = span(σ, σA), Lemma 19.3 gives a contradiction once the two top B-stages have distinct nodes ≠ 1. That distinctness must be proved or taken from Fang's Theorem 4.
3. In the other branches, copy (B1)/(B2). Then m = 2 and m = 1.

```json
{"session": 19, "item": "E1", "verdict": "Session 18's reply arrived truncated (STATE lost); its visible part (proof of Theorem 18C, Proposition 18D) re-derived with the statements it uses rebuilt and re-proved, no error. New: Theorem 19A, rows M=2 with z=3 and b_1 != 0 are empty under D(1) in every top shape (18C's proof never used the shape; a d=3 case added so Lemma 15.4(a) is not needed); Theorem 19B, shapes (I),(II) force z=3 and b_1 != 0 (row method, replaces the lost Corollary 18A'); hence shapes (I),(II) are empty. Left in rows M=2: shapes (III),(IV) with z=2 or (z=3, b_1=0), with one node equation h=0, the explicit functional Theta (theta=x_2 forces gamma_1=(1+2x_1)/3 and tau_(2)=-3tau_(1)) and the stage layout for m>=3. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 with D(1): shapes (I),(II) and all of z=3,b_1!=0 empty (proof); shapes (III),(IV) with z=2 or z=3,b_1=0 open, reduced; rows M=1 untouched (two seed lemmas); M=0 m>=3 and m=2 open", "F": "in progress: unchanged", "G": "open"},
 "next": "E2", "all_settled": false}
```

## 2. Check of the previous session

**What I had.** The tail of session 18: the last line of the statement of Theorem 18C, its proof, Proposition 18D with its consequences, and Script T. I did not see Lemma 18.1, Lemma 18.2, Theorem 18A, Corollary 18A′, Proposition 18B, Remark 18E or Table T as stated. I rebuilt them from how the proof uses them and from Script T.

**Identity (E) [CHECKED].** With D(1), for φ = Σ q_r t^{r−1} and any column j, Σ_i b_iφ(c_i)a_ij − b_j I_{c_j}(φ) = Σ_{r≥2} q_rΔ_r(j). This is the definition of Δ_r, since ∫_{c_j}^1 t^{r−1} = (1 − c_j^r)/r. Splitting the weighted stages into B, P_1, P_2 gives the pair terms B_1φ(γ_1)R_1(j) and B_2φ(1)R_2(j).

**Proposition 18B [CHECKED, proof rebuilt].**
- ρ_1 ∈ N_5 ∩ 𝒩 by Lemma 14.5(a). Δ_2 ∈ N_6 and Δ_3 ∈ N_5 vanish at stage 12 because c_12 = 1.
- b∘τ = β_1ρ_1 + β_2ρ_2 lies in N_6 (τ∘v is a defect of degree ≤ 8 for v ∈ E_6), so G ∈ N_5 ∩ 𝒩.
- If Δ_2 = λρ_1, then λ ≠ 0 (Lemma N) and R_1 = Δ_2A/λ ∈ N_5. Also R_1 ∉ ℝρ_1: its top is below i_1, and R_1 ≠ 0 because rows i_1, i_1′ differ. So d ≥ 2 always, and d = 2 by Lemma 15.4(a).
- In (B): cΔ_2 ∈ N_5 ∩ 𝒩 = span(ρ_1, Δ_2), so (c_j − θ)Δ_2(j) = 0 off P_1.
- In (B1): 𝒩 = span(ρ_1, Δ_2, R_1). At a clean B-column: Δ_2 = Δ_3 = 0, Δ_4 = a_4R_1, and G = 0 gives R_2 = −(β_1/β_2)R_1. Then (E) reads Q_φ = R_1·Θ(φ) with Θ = a_4·coef_3 − B_1 ev_{γ_1} + (B_2β_1/β_2) ev_1.
- The formulas the proof uses in (A) and (B2) follow the same way.

**Lemma 18.1 [CHECKED by hand].**
- (b) The four functionals are dependent iff some φ = s(s − d)(α + βs) has ∫_0^L φ = ∫_0^v φ = 0, where s = t − y, d = x − y, L = 1 − y, v = w − y. The 2 × 2 determinant is L²v²(v − L)(4d² − 3d(L + v) + 2Lv)/24, and the last factor is h.
- (a) The same reduction gives (1−x)²(y−x)²(y−1)/6.

**Table T [CHECKED by hand].** With w*(X, Y) = Y + d(3L − 4d)/(2L − 3d) and ξ = 0.13976, 0.41641, 0.72316, 0.94290, I recomputed all twelve values:

| X \ Y | ξ_1 | ξ_2 | ξ_3 | ξ_4 |
|---|---|---|---|---|
| ξ_1 | – | 0.0206 | −0.0781 | −0.1340 |
| ξ_2 | 0.5977 | – | 0.2950 | 0.2350 |
| ξ_3 | −4.71 | 1.0671 | – | 0.6445 |
| ξ_4 | 0.8763 | 0.8700 | 0.8240 | – |

These agree with the values listed in Script T's confirming outcome. No denominator vanishes. The nearest approach to a third root is w*(ξ_2, ξ_4) = 0.2350 against ξ_1 = 0.1398.

**Theorem 18C, proof [CHECKED].** Cases (A), (B2), (B1)(i)–(iv) are correct as written, including the two test functions (1 and (t − x_1)²). Two observations:
1. The proof uses only "B carries the Radau rule", that is z = 3 and b_1 ≠ 0. It uses nothing of shapes (I), (II). So it proves more than it states (Theorem 19A).
2. It rests on d ≤ 2 (Lemma 15.4(a)). I could not re-derive that from the recorded statements. Theorem 19A adds the case d = 3 and no longer needs it.

**Proposition 18D [CHECKED].** Same remark on d ≤ 2.

**[ERROR, minor: an expectation, not a claim].** "A second equation should come from identity (E) at the fourth B-column." It does not. At t_4 the equation is c_41 ev_{x_1} + c_42 ev_{x_2} + c_43 ev_{x_3} − b_{t_4}I_{x_4} = r_4Θ. It has four free coefficients against a 4-dimensional dual space, so it is solvable for generic nodes. More equations must come from the rows, or from the explicit form of Θ (Lemma 19.2).

**Not checkable: Theorem 18A, Corollary 18A′, Remark 18E.** Their text is lost. The summary line "surviving: shapes (III), (IV) with z = 2, b_1 ≠ 0 or z = 3, b_1 = 0" agrees with Theorems 19A and 19B below.

## 3. Work

### 3.1 Theorem 19A

**Theorem 19A [PROOF].** In setting (C), z = 3 and b_1 ≠ 0 cannot both hold.

*Proof.*
1. By Fang's Theorem 2, B has 8 − z = 5 stages with distinct nodes, and its weights integrate degree ≤ 8. Stage 1 lies in B. So the node polynomial is t·q(t) with t·q orthogonal to cubics, hence q ∝ D. The nodes of t_1, t_2, t_3 are three distinct roots of D, all in (0, 1).
2. No B-stage lies above t_1, and only t_1 lies above t_2. So:
   - Q_φ(t_1) = −b_{t_1}I_{x_1};
   - Q_φ(t_2) = b_{t_1}a_{t_1t_2} ev_{x_1} − b_{t_2}I_{x_2};
   - Q_φ(t_3) = b_{t_1}a_{t_1t_3} ev_{x_1} + b_{t_2}a_{t_2t_3} ev_{x_2} − b_{t_3}I_{x_3}.
3. d ≥ 2 (section 2).

*Case d = 2: Proposition 18B's trichotomy.*
- (A): on quadratics Q_φ(j) = R_1(j)Θ_A(φ) at every B-column. Columns t_1, t_2 give I_{x_2} ∈ span(ev_{x_1}, I_{x_1}), against Lemma 18.1(a).
- (B2): at a clean B-column Q_φ = 0 on quadratics. One of t_1, t_2 is clean. Test φ = 1 at t_1, or φ = (t − x_1)² at t_2: contradiction.
- (B1), t_1 and t_2 clean: as (A).
- (B1), θ = x_1: columns t_2, t_3 give I_{x_3} ∈ span(ev_{x_1}, ev_{x_2}, I_{x_2}), so h(x_1, x_2, x_3) = 0.
- (B1), θ = x_2: columns t_1, t_3 give h(x_2, x_1, x_3) = 0.
- Table T excludes both equations at roots of D.

*Case d = 3 (new).*
1. Here 𝒩 ⊂ N_5, so 𝒩C ⊂ N_4 and 𝒩C vanishes at stage 12: 𝒩 is C-invariant.
2. C is diagonal, so 𝒩 is the direct sum of its single-node parts.
3. Restriction to the B-columns kills ρ_1, so its image has dimension ≤ 2 and is spanned by single-node pieces. B-nodes are distinct, so at most two B-columns carry any row of 𝒩.
4. At a B-column j carrying none: Δ_r(j) = 0, R_1(j) = 0 (R_1 ∈ 𝒩), G(j) = 0, hence R_2(j) = 0. By (E), Q_φ(j) = 0 for all cubics.
5. Let t_k be the first such column among t_1, t_2, t_3.
   - k = 1: I_{x_1} = 0, false.
   - k = 2: test (t − x_1)², false.
   - k = 3: I_{x_3} ∈ span(ev_{x_1}, ev_{x_2}) on cubics. Testing φ = (t − x_1)(t − x_2)ℓ for linear ℓ shows x_1, x_2 are the two Gauss nodes of [x_3, 1], so √3·|x_1 − x_2| = 1 − x_3.
6. For the roots of D, √3·|ξ_i − ξ_j| takes the values 0.479, 1.011, 1.391, 0.531, 0.912, 0.381, and 1 − ξ_k takes 0.860, 0.584, 0.277, 0.057. With k ∉ {i, j} the closest pair is 0.912 against 0.860. Contradiction. ∎

**Extension of Proposition 18D [PROOF].** Without Lemma 15.4(a), it gains a third alternative: d = 3 and x_1, x_2 are the Gauss nodes of [x_3, 1].

### 3.2 Theorem 19B

**Theorem 19B [PROOF].** In shapes (I) and (II) of Theorem 16E: z = 3 and b_1 ≠ 0.

*Proof.* In both shapes P_2 = {11, 12} and i_1 ∈ {9, 10}. Put V = T ∩ {2, …, 8}. Since T ⊂ Z ∪ P_1 ∪ P_2 and 1 ∉ T, V ⊂ (Z∖{1}) ∪ {i_1′}, so |V| ≤ z′ + 1. The flag holds (Theorem 13A), and m ≥ 2 because the pairs sit at two nodes.

*Case m ≥ 3.* Corollary 14.3 gives {2, 3, 4} ⊂ T, and Theorem 14B gives 5 ∈ T or 6 ∈ T. So |V| ≥ 4, z′ ≥ 3, hence z = 3 and 1 ∉ Z.

*Case m = 2.* Suppose the claim fails.
1. The node values on T are exactly γ_1 and 1. Corollary 14.3 gives 2, 3 ∈ T with c_3 ≠ c_2, and e ∈ T for some e ∈ {4, 5}. So |V| ≥ 3 and z′ ≥ 2.
2. Since "z = 3 and b_1 ≠ 0" fails and z ≤ 3, we get z′ = 2 and V = (Z∖{1}) ∪ {i_1′} = {2, 3, e}.
3. Every stage in {4, …, 8}∖{e} is then outside T, is not stage 1 and has nonzero weight. So it lies in B.
4. D_3 = span(τ, cτ) (Lemma 13C) = span(τ·1_{T_γ}, τ·1_{T_1}), where T_γ, T_1 are the two node groups of T. Each B-row has stage order 4 and annihilates D_3 (Lemma 15.1).
5. Stages 2 and 3 lie in different groups.

*Sub-case e = 5.* Stage 4 ∈ B. Annihilating both group vectors gives a_42τ_2 = 0 and a_43τ_3 = 0, so a_42 = a_43 = 0. Then (Ac)_4 = 0 = c_4²/2, so c_4 = 0 and row 4 equals row 1. This contradicts Lemma I.

*Sub-case e = 4.* Stage 5 ∈ B. Among stages 2, 3, 4 two (j, k) share a node η and the third, l, is alone in its group. So a_5l = 0, and for k′ = 1, 2, 3:

(Ac^{k′})_5 = (a_5j + a_5k)η^{k′} = c_5^{k′+1}/(k′+1).

The left sides m_1, m_2, m_3 satisfy m_1m_3 = m_2², so c_5⁶/8 = c_5⁶/9 and c_5 = 0.
- If z = 2: z′ = 2 gives b_1 ≠ 0, so stages 1 and 5 are two B-stages at node 0, against Fang's Theorem 2.
- If z = 3 and b_1 = 0: stage 6 ∈ B, and its moments are (a_6j + a_6k)η^{k′} + a_65·c_5^{k′}, of the same form because c_5 = 0. So c_6 = 0 = c_5, two B-stages at one node. ∎

**Corollary 19C [PROOF].** By Theorems 19B and 19A, shapes (I), (II) are empty. By Theorem 15A every M = 2 method with D(1) is in (C), so M = 2, z = 3, b_1 ≠ 0 is empty under D(1). What remains is shapes (III), (IV) with z = 2 (then b_1 ≠ 0 by Fang's Theorem 2) or z = 3, b_1 = 0.

*Reading as a referee.* Theorem 19B uses the statements of Corollary 14.3 and Theorem 14B as recorded in Appendix 3. I re-derived the elimination of 14B: two stages outside T above {2, 3, 4} have proportional T-parts, which gives s²(s − 1)² = 0. I did not re-derive 14.3. "Up to admissible reordering" is harmless, since the reordered tableau is again an explicit method with the same properties.

### 3.3 Lemma 19.2 (the functional Θ)

**Lemma 19.2 [PROOF].** In (C), alternative (B1), with κ = τ_(1)/τ_(2):

(a) Θ = a_4·coef_3 − B_1(ev_{γ_1} − κ·ev_1), and Θ(φ_0) = 0.

(b) If t_1 is clean, then γ_1 = (1 + 2x_1)/3, κ = −1/3 and a_4 ≠ 0.

(c) If θ = x_1 and t_2 is clean, then b_{t_1}a_{t_1t_2}(x_1 − γ_1)(x_1 − 1) = b_{t_2}(1 − x_2)²(3γ_1 − 1 − 2x_2)/6.

*Proof.*
(a) B_2β_1/β_2 = B_1τ_(1)/τ_(2). φ_0 is quadratic and vanishes at γ_1 and 1.

(b) Column t_1 gives Θ = k·I_{x_1} with k ≠ 0.
- I_x(φ_0) = (1 − x)²(3γ_1 − 1 − 2x)/6, so Θ(φ_0) = 0 forces 3γ_1 = 1 + 2x_1.
- Then I_{x_1} = (1 − x_1)(¾ ev_{γ_1} + ¼ ev_1) on quadratics; this is the two-point Radau rule of [x_1, 1] with a node at 1.
- Comparing coefficients: −B_1 = ¾k(1 − x_1) and B_1κ = ¼k(1 − x_1), so κ = −1/3.
- On (t − γ_1)²(t − 1): a_4 = −k(1 − x_1)⁴/36 ≠ 0.

(c) Column t_2 gives r_2Θ = b_{t_1}a_{t_1t_2} ev_{x_1} − b_{t_2}I_{x_2}. Apply it to φ_0. ∎

**Consequences.**
- In shape (III), w_1 = 11 ∈ B carries Δ_2, so θ = x_1 and (c) holds with t_1 = 11. If x_1 ≠ γ_1 it determines a_{11,t_2}. If x_1 = γ_1 it forces γ_1 = (1 + 2x_2)/3.
- The alternative θ = x_2 needs w_1 ∉ B, so it occurs only in shape (IV). There (b) adds two scalar equations to h(x_2, x_1, x_3) = 0: γ_1 = (1 + 2x_1)/3 and τ_(2) = −3τ_(1).

### 3.4 Lemma 19.4 (layout of shapes (III), (IV) for m ≥ 3)

**Lemma 19.4 [PROOF].** Take shape (III) or (IV) with z = 2, or with z = 3 and b_1 = 0, and m ≥ 3. Then:
- {2, 3, 4, e} = (Z∖{1}) ∪ {i_1′, p} for some e ∈ {5, 6}, all four in T;
- c_2, c_3, c_4 are distinct;
- every stage in {5, …, i_1 − 1}∖{e} is a B-stage;
- t_2 = 9, t_3 = 8, and t_1 = 11 in (III), t_1 = 10 in (IV);
- B-rows below i_1 use only stage 1, the four T-stages and lower B-stages.

*Proof.* T ∩ {2, …, i_1 − 1} ⊂ (Z∖{1}) ∪ {i_1′, p}, which has z′ + 2 = 4 elements. By Corollary 14.3 and Theorem 14B it contains {2, 3, 4} and 5 or 6, so equality holds. The other stages below i_1, apart from stage 1, are weighted with τ = 0. Counting: 5..9 minus e gives four B-stages in (III), and 5..10 minus e gives five in (IV), which matches |B| = 8 − z. ∎

**What is left of E1 [SKETCH].**
- For m ≥ 3 each B-row i has stage order 4 and annihilates τ and cτ on {2, 3, 4, e}: six linear conditions on the entries a_i1, a_i2, a_i3, a_i4, a_ie and a_ij (j ∈ B, j < i).
- The first B-row (stage 5 if e = 6, stage 6 if e = 5) has 4 resp. 5 unknowns against 6 equations.
- Together with h = 0 and Lemma 19.2 this is the reduced system to hand to exact elimination. I have not written it out.
- The case m = 2 in (III), (IV) is open. The row method of Theorem 19B applies there only where the stage after {2, 3, e} is a B-stage.
- If one of x_1, x_2, x_3 equals 1, Proposition 18D does not apply; that case is also open.

### 3.5 The family z = 3, b_1 = 0 [NEEDS COMPUTATION]

Here B has five distinct nodes, the roots of N_λ = P̃_5 + λP̃_4 (shifted Legendre polynomials, λ real), because degree-8 exactness makes the node polynomial orthogonal to cubics. Proposition 18D requires h(x, y, w) = 0 for an ordered triple of distinct roots of N_λ. Eliminating λ, y and w gives one polynomial R(x). If R ≢ 0, only finitely many B-node sets survive in this sub-row (given x_1, x_2, x_3 ≠ 1). Script U part 4 computes R and lists them.

### 3.6 Two tools for E2

**Lemma 19.3 (two columns) [PROOF].** Assume D(1). Let j_1 > j_2 be weighted stages with nodes x_1 ≠ x_2, both ≠ 1. Let Σ be a set of stages containing every weighted stage i > j_2, i ≠ j_1, with a_{ij_1} ≠ 0 or a_{ij_2} ≠ 0. Define Q^Σ_φ(j) as Q_φ(j) with the sum over i ∉ Σ. Then there is no functional Θ on quadratics with Q^Σ_φ(j_k) = r_kΘ(φ) for k = 1, 2.

*Proof.* Q^Σ(j_1) = −b_{j_1}I_{x_1} ≠ 0, so Θ ∝ I_{x_1}. Then Q^Σ(j_2) = b_{j_1}a_{j_1j_2} ev_{x_1} − b_{j_2}I_{x_2} ∈ ℝI_{x_1}, against Lemma 18.1(a). ∎

**Lemma 19.5 [PROOF, given Lemma 13C].** Take 12 stages, D(1), M = 1 with weighted defect node γ, S the weighted stages with τ ≠ 0, and m ≥ 3. Then:
- τ is constant on S;
- σ = Σ_{i∈S} b_ie_i has zero sum and lies in N_6;
- every defect of degree ≤ 4 vanishes on the weighted stages outside S.

*Proof.* By Lemma 13C, D_4 = {f(c)τ: deg f ≤ 2} and τ = Q(c) on supp τ, so τ = Q(γ) on S. Then b∘τ = Q(γ)σ. b∘τ ∈ N_6, and Σ_S b_iτ_i = 0 (Fang's Theorem 2), which gives the zero sum. D_4 is supported on T, and T meets the weighted stages in S. ∎

**How they combine [SKETCH].** For j ∉ S, (E′) reads Q_φ(j) = Δ_φ(j) − φ(γ)(σA)(j). If 𝒩 ∩ N_5 = span(σ, σA), then on quadratics Q_φ(j) = (σA)(j)·Θ(φ) with Θ = β_2 coef_1 + β_3 coef_2 − ev_γ, and Lemma 19.3 applies to the two top weighted stages outside S. Session 20 must check the hypotheses (distinct nodes, γ ≠ 1, stage 12 ∉ S) and treat the other branches.

## 4. Computations to run

**Script U.** It checks the algebra of this session and computes the candidate node sets of section 3.5.
- Part 1: Lemma 19.2.
- Part 2: the moment identity of Theorem 19B.
- Part 3: the Gauss case (d = 3) of Theorem 19A at the Radau nodes.
- Part 4: the family z = 3, b_1 = 0.

```python
import itertools
import sympy as sp
from mpmath import mp, polyroots

t, x, y, w, g, c = sp.symbols('t x y w g c')

# Part 1: Lemma 19.2
I0 = sp.integrate((t - g)*(t - 1), (t, x, 1))
assert sp.expand(I0 - (1 - x)**2*(3*g - 1 - 2*x)/6) == 0
gs = (1 + 2*x)/3
for k in range(3):
    lhs = sp.integrate(t**k, (t, x, 1))
    rhs = (1 - x)*(sp.Rational(3, 4)*gs**k + sp.Rational(1, 4))
    assert sp.expand(lhs - rhs) == 0
assert sp.expand(sp.integrate((t - gs)**2*(t - 1), (t, x, 1)) + (1 - x)**4/36) == 0
print('Part 1 OK')

# Part 2: m1*m3 = m2^2 forces c = 0
assert sp.expand((c**2/2)*(c**4/4) - (c**3/3)**2 - c**6/72) == 0
print('Part 2 OK')

# Part 3: no two Radau nodes are the Gauss nodes of [third, 1]
mp.dps = 40
xi = sorted(z.real for z in polyroots([126, -280, 210, -60, 5],
                                      maxsteps=200, extraprec=200))
worst = None
for i, j in itertools.combinations(range(4), 2):
    for k in range(4):
        if k in (i, j):
            continue
        e1 = abs(xi[i] + xi[j] - 1 - xi[k])
        e2 = abs((xi[i] - xi[j])**2 - (1 - xi[k])**2/3)
        m_ = max(e1, e2)
        print('pair (%d,%d), third %d: sum defect %s, width defect %s'
              % (i + 1, j + 1, k + 1, mp.nstr(e1, 6), mp.nstr(e2, 6)))
        worst = m_ if worst is None else min(worst, m_)
assert worst > mp.mpf('0.01')
print('Part 3 OK, minimal defect', mp.nstr(worst, 6))

# Part 4: z = 3, b_1 = 0.  B-nodes = roots of N = P5 + lam*P4 (shifted Legendre).
P4 = sp.expand(sp.legendre(4, 2*t - 1))
P5 = sp.expand(sp.legendre(5, 2*t - 1))
def dd1(f):
    return sp.cancel((f.subs(t, y) - f.subs(t, x))/(y - x))
def dd2(f):
    f1 = dd1(f)
    return sp.cancel((f1.subs(y, w) - f1)/(w - y))
F = sp.expand(dd1(P5)*P4.subs(t, x) - dd1(P4)*P5.subs(t, x))
E0 = sp.expand(dd2(P5)*P4.subs(t, x) - dd2(P4)*P5.subs(t, x))
d, L = x - y, 1 - y
wst = y + d*(3*L - 4*d)/(2*L - 3*d)
E = sp.expand(sp.numer(sp.together(E0.subs(w, wst))))
R = sp.Poly(sp.resultant(E, F, y), x)
print('deg R =', R.degree(), '; R identically zero:', R.is_zero)
assert not R.is_zero
P4x = sp.Poly(P4.subs(t, x), x)
while sp.gcd(R, P4x).degree() > 0:          # drop the spurious branch lam = infinity
    R = sp.quo(R, sp.gcd(R, P4x))
Rsf = sp.quo(R, sp.gcd(R, R.diff(x)))
print('squarefree part: degree', Rsf.degree(), ', real roots', Rsf.count_roots())
found = 0
for x0 in Rsf.nroots(n=40, maxsteps=500):
    if abs(sp.im(x0)) > 1e-25:
        continue
    x0 = sp.re(x0)
    for y0 in sp.Poly(F.subs(x, x0), y).nroots(n=40, maxsteps=500):
        if abs(sp.im(y0)) > 1e-25:
            continue
        y0 = sp.re(y0)
        scale = sum(abs(cf) for cf in sp.Poly(E.subs(x, x0), y).all_coeffs())
        if abs(E.subs({x: x0, y: y0})) > 1e-20*scale:
            continue
        w0 = wst.subs({x: x0, y: y0})
        lam0 = -P5.subs(t, x0)/P4.subs(t, x0)
        N0 = sp.Poly(P5 + lam0*P4, t)
        chk = max(abs(N0.eval(v)) for v in (x0, y0, w0))
        nodes = [sp.re(r) for r in N0.nroots(n=20)]
        found += 1
        print('lam = %s; theta-node %s, other top node %s, third %s; residual %s'
              % (sp.N(lam0, 12), sp.N(x0, 12), sp.N(y0, 12), sp.N(w0, 12), sp.N(chk, 3)))
        print('     all five nodes:', [sp.N(v, 10) for v in sorted(nodes)])
print('Part 4: number of real candidate triples =', found)
```

**Confirming outcome.**
- Parts 1 and 2: all assertions pass (Lemma 19.2(b), (c) and the step c_5 = 0 of Theorem 19B).
- Part 3: minimal defect well above 0.01. I expect about 0.15, with the near miss ξ_2 + ξ_3 − 1 ≈ ξ_1 − 1.9·10⁻⁴ visible in the "sum defect" of pair (2,3), third 1, and harmless because its width defect is about 0.15. This confirms the d = 3 case of Theorem 19A.
- Part 4: "R identically zero: False". Then the sub-row z = 3, b_1 = 0 of M = 2 (with x_1, x_2, x_3 ≠ 1) has finitely many admissible B-node sets, and the printed list is the input for the row system of section 3.4.

**Refuting or changing outcomes.**
- A failure in Part 1 hits Lemma 19.2 only.
- A failure in Part 2 hits the m = 2 half of Theorem 19B, and with it "shapes (I), (II) empty" for z = 2 and for z = 3, b_1 = 0.
- A Part 3 defect near zero would reopen the d = 3 case of Theorem 19A, which would then rest on Lemma 15.4(a) again.
- In Part 4, R ≡ 0 would mean that h = 0 holds on a whole component of the family, so Proposition 18D would not cut it. An empty list would mean the sub-row is empty when x_1, x_2, x_3 ≠ 1.
- If `sp.resultant` is too slow in Part 4, compute the same resultant with python-flint (`fmpq_mpoly`) or by evaluation and interpolation in x. The polynomials E and F are printed-size objects of degree below 12 in y.

**Still pending.** Scripts I, M, N, P, Q, R, S (with the correction noted by session 18) and T. Script T is the exact confirmation of Table T, on which Theorem 19A rests.


---

<!-- session 20, 2026-12-10 09:23, 18 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. One new tool, the measure lemma for m ≥ 3, closes the m ≥ 3 half of what was left of rows M = 2: **no 12-stage method of order 9 with D(1) has M = 2 and m ≥ 3** (Theorem 20A). Rows M = 2 with D(1) are now open only for m = 2. For rows M = 1 with m ≥ 3 the same tool gives z ≥ 2 and reduces S to a single cancelling pair when stage 12 ∉ S (Theorem 20B); it does not close them.

**Notation.**
- Setting throughout: 12 stages, order 9, D(1), so c_12 = 1. The flag dim D_2, D_3, D_4 = 1, 2, 3 holds (Theorem 13A with Lemma 14.1).
- N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12 (dim 3).
- T = supp τ over all stages; m = number of node values on T; U = complement of T (stage 1 ∈ U).
- A stage has *type* T or U. n_U = number of node values on U.
- For a row ρ: μ_T(ρ) = Σ_{i∈T} ρ_i δ_{c_i}, μ_U(ρ) likewise, μ = μ_T + μ_U (measures on node values).
- A *coincidence row* has μ_T = μ_U = 0: zero sum on every group of stages with the same node and type.
- u(x) = (x−1, x²−1, x³−1); G(x) = (G_2, G_3, G_4)(x) with G_r(x) = (1−x) − (1−x^r)/r.
- Top identity (T), at a weighted column j, r = 2, 3, 4: Δ_r(j) = Σ_{l>j} b_l u_r(c_l) a_lj + b_j G_r(c_j).
- Rows M = 2: session 19's notation (P_1, P_2 = {p, 12}, ρ_a, R_a, B_a, β_a, κ = τ_(1)/τ_(2), G = (b∘τ)A, B, Z, z′ = |Z∖{1}|, Q_φ(j), identity (E), h).
- Rows M = 1: S = weighted stages with τ ≠ 0 (node γ); B′ = other weighted stages; σ = Σ_S b_i e_i.

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A (re-proved in session 17); Lemma 14.1, Theorems 14A, 14B; Theorems 15A, 16A, 16E; Theorems 19A, 19B, Corollary 19C, Lemmas 19.2, 19.4.

**Established this session.**
- **Session 19 [CHECKED]:** identity (E), Lemma 18.1(a), (b) (both determinants recomputed), Theorem 19A (case d = 3 and its numbers), Theorem 19B (both cases), Lemma 19.2, Lemma 19.4.
- **[ERROR, in a sketch]** Session 19's "How they combine" (its 3.6) applies Lemma 19.3 with Σ = S when stage 12 ∉ S. Then stage 12 is a weighted stage outside Σ that may use both columns, so the lemma's hypothesis fails. No theorem depends on it.
- **Lemma 20.1 (measure lemma) [PROOF].** Flag and m ≥ 3, any M:
  - D_4 = {f(c)τ : deg f ≤ 2}, τ = Q(c) on T with deg Q ≤ 2, E_4 = P_4(c) ⊕ D_4.
  - ρ ∈ N_4 iff μ(ρ) ⟂ P_4 and Q·μ_T(ρ) ⟂ P_2.
  - ρ ∈ N_{4+k} implies μ(ρ) ⟂ P_{4+k} and Q·μ_T(ρ) ⟂ P_{2+k}. So μ_T(ρ) = 0 if m ≤ 3 + k, and then μ_U(ρ) = 0 if n_U ≤ 5 + k.
  - Every coincidence row lies in N_4.
- **Theorem 20A [PROOF, given Fang's Theorem 2 and Lemma 6, Theorems 13A, 14B, 15A, 16E, Corollary 19C].** Rows M = 2 with D(1) and m ≥ 3 are empty, for z = 2 and for z = 3, b_1 = 0, in shapes (III) and (IV).
- **Theorem 20B [PROOF, given Theorems 13A, 14B, Corollary 14.3].** Rows M = 1 with D(1) and m ≥ 3:
  - (a) at least two of the stages 2, 3, 4 have zero weight, so z ≥ 2. Hence rows M = 1 with z = 0 or 1 have m ≤ 2.
  - (b) If 12 ∉ S: S = {i′ < i} is one pair with b_i = −b_i′, and ρ = e_i − e_i′ ∈ N_6.
  - (c) If 12 ∈ S: γ = 1 and |S| ≤ 3.
  - (d) z = 2 with 12 ∉ S is empty.
- **Corollary 20C [PROOF].** Flag, 3 ≤ m ≤ 5, any M: Δ_2 is a coincidence row. The top weighted stage w_1 with node ≠ 1 has a partner below it with the same node and type, carrying Δ_2.

**Where 12 stages is used.** In dim D_4 = 3 (which makes D_4 = {f(c)τ}), in dim 𝒩 = 3, and in Theorem 15A. At 13 stages dim D_4 = 4: our 8-parameter family has T = {2, 3, 4}, m = 3, and a fourth defect d_4 outside {f(c)τ}, so Lemma 20.1 does not apply to it.

**Dependencies not checked in this project.** Fang's Theorem 2 and Lemma 6. Theorem 20A rests through Corollary 19C on Table T (hand numerics; Script T pending). Scripts I, M, N, P, Q, R, S, T, U have not been reported back.

**Agenda status.**
- R, A, B, C, D: settled. D2: (α) open.
- E1 (rows M = 2 with D(1)): empty for m ≥ 3. Open: m = 2 in shapes (III), (IV), with z = 2 or z = 3, b_1 = 0.
- E2 (rows M = 1 with D(1)): m ≥ 3 reduced. Open there: the single pair with 12 ∉ S and z ∈ {3, 4, 5}; 12 ∈ S with |S| ∈ {2, 3}. m ≤ 2 (which contains all of z = 0, 1) untouched.
- E3 (M = 0, z ≥ 2): for 3 ≤ m ≤ 5 Corollary 20C applies; otherwise as session 14 left it.
- F: unchanged. G: open.

**Plan (about 14 sessions left).** 21: E1 with m = 2. 22: E2, single pair and 12 ∈ S. 23: E3 with m ≥ 3. 24–25: m = 2 and m = 1 across M = 0, 1 (includes Fang's Theorem 4 row). 26: D2 as an explicit system. 27: F. 28: G, complete draft. Then buffer.

**Where session 21 should start (E1, m = 2).** Shapes (III), (IV), z′ = 2, T-nodes exactly γ_1 and 1.
1. D_3 = span(τ1_{T_γ}, τ1_{T_1}); T∩{2, …, i_1−1} ⊂ Z′ ∪ {i_1′, p} contains {2, 3, e} with e ∈ {4, 5}.
2. Split by Lemma 14.4. If D_4 ⊂ ℝ^T: D_4 vanishes on U, so every U-row with μ_U ⟂ P_4 lies in N_4. Write the m = 2 version of Lemma 20.1 with D_4 = D_3 ⊕ ℝw, and redo Steps 1–4 of Theorem 20A.
3. If τ is constant on each group: both pair differences and same-node differences on T lie in N_4; count against dim 𝒩 = 3.
4. Use the row method of Theorem 19B where the stage after {2, 3, e} is a B-stage.

```json
{"session": 20, "item": "E1+E2", "verdict": "Session 19 re-derived, no error in its theorems; one gap in its E2 sketch (Lemma 19.3 does not apply when stage 12 is outside S). New: measure lemma for m>=3 (N_4 is described by node measures on supp tau and off it; rows of N_{4+k} have zero node sums when the node counts are small). Theorem 20A: rows M=2 with D(1) and m>=3 are empty (z=2 and z=3,b_1=0, shapes III and IV), so rows M=2 are open only for m=2. Theorem 20B, rows M=1 with m>=3: z>=2 (so z=0,1 have m<=2); S is one cancelling pair in N_6 if stage 12 is not in S, |S|<=3 if it is; z=2 with 12 not in S is empty. Corollary 20C: for 3<=m<=5 (any M) Delta_2 is a coincidence row. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 with D(1) empty for m>=3 (proof), open for m=2 in shapes (III),(IV); rows M=1 with m>=3 reduced to one cancelling pair (12 not in S, z>=3) or 12 in S with |S|<=3, m<=2 untouched; M=0 m>=3: Delta_2 is a coincidence row for m<=5, otherwise open", "F": "in progress: unchanged", "G": "open"},
 "next": "E1 (m = 2), then E2", "all_settled": false}
```

## 2. Check of the previous session

**Identity (E) [CHECKED].** With D(1) and φ = Σ q_r t^{r−1}: Σ_i b_i φ(c_i) a_ij − b_j I_{c_j}(φ) = Σ_{r≥2} q_r Δ_r(j), by the definition of Δ_r. Splitting the weighted stages into B, P_1, P_2 gives Q_φ(j) = Σ q_r Δ_r(j) − B_1 φ(γ_1) R_1(j) − B_2 φ(1) R_2(j).

**Lemma 18.1 [CHECKED, recomputed].**
- (a) In the basis 1, s, s² with s = t − x, L = 1 − x, δ = y − x: det(ev_x, I_x, I_y) = L²δ²(L − δ)/6 = (1−x)²(y−x)²(1−y)/6.
- (b) On the cubics s(s − d)(α + βs) (s = t − y, d = x − y, L = 1 − y, v = w − y), the 2 × 2 determinant of (∫_0^L, ∫_0^v) is L²v²(v − L)[4d² − 3d(L + v) + 2Lv]/24. The bracket is h(x, y, w).
- I need h(0, y, w) = y + yw + 2w below; expanding h confirms it.

**Theorem 19A, case d = 3 [CHECKED].** 𝒩 ⊂ N_5 makes 𝒩 invariant under C, hence a sum of single-node rows, and at most two B-columns carry it. The three sub-cases k = 1, 2, 3 are right. I recomputed the six values of √3·|ξ_i − ξ_j| (0.479, 1.011, 1.391, 0.531, 0.912, 0.381) and the four of 1 − ξ_k (0.860, 0.584, 0.277, 0.057): no match.

**Theorem 19B [CHECKED].**
- Case m ≥ 3 is a count.
- Case m = 2, sub-case e = 5: a_42 = a_43 = 0 gives c_4 = 0 and row 4 = row 1.
- Sub-case e = 4: m_1 m_3 = m_2² gives c_5⁶/8 = c_5⁶/9, so c_5 = 0; then stage 1 or stage 6 gives two B-stages at node 0.

**Lemmas 19.2 and 19.4 [CHECKED].** I_x(φ_0) = (1−x)²(3γ_1 − 1 − 2x)/6 (substitute s = 1 − t). In 19.4, shapes (III), (IV) have p < i_1 and i_1 ≥ 10, so T∩{2, …, i_1−1} ⊂ Z′ ∪ {i_1′, p} has four elements and must equal {2, 3, 4, e}.

**[ERROR, in a sketch]: section 3.6, "How they combine".** Lemma 19.3 needs Σ to contain every weighted stage above j_2 that uses j_1 or j_2. With Σ = S and 12 ∉ S, stage 12 is weighted, lies outside Σ, and nothing forces a_{12,j_1} = a_{12,j_2} = 0. The terms b_12 a_{12,j} ev_1 then enter, and three functionals on quadratics no longer suffice. The repair is to work on cubics vanishing at 1, which is the (u, G) form of the top identity used in 3.3 below. Lemma 19.3 itself is correct as stated.

**Two remarks.**
- In Lemma 19.5 the cancellation Σ_S b_i τ_i = 0 needs no theorem of Fang: it is b·τ = 0.
- In Proposition 18D, "θ = x_k" has to be read as "Δ_2(t_k) ≠ 0". The derivation at a "clean" column uses only Δ_2(j) = 0.

## 3. Work

### 3.1 The measure lemma

**Lemma 20.1 [PROOF].** Assume the flag and m ≥ 3 (any M).

(a) D_4 = {f(c)τ : deg f ≤ 2}; there is Q of degree ≤ 2 with τ_i = Q(c_i) for i ∈ T; E_4 = P_4(c) ⊕ D_4.

(b) ρ ∈ N_4 iff ∫p dμ(ρ) = 0 for deg p ≤ 4 and ∫p Q dμ_T(ρ) = 0 for deg p ≤ 2.

(c) If ρ ∈ N_{4+k} (0 ≤ k ≤ 4), then μ(ρ) ⟂ P_{4+k} and Q·μ_T(ρ) ⟂ P_{2+k}. Hence:
- μ_T(ρ) = 0 when m ≤ 3 + k;
- if also n_U ≤ 5 + k, then μ_U(ρ) = 0 and ρ is a coincidence row.

(d) Every coincidence row lies in N_4. In particular e_i − e_i′ ∈ N_4 for two stages with the same node and the same type.

*Proof.*
(a) τ, cτ, c²τ are defects of degree ≤ 4 and are independent, because τ ≠ 0 on three node values. With dim D_4 = 3 they span D_4. τ∘τ ∈ D_4, so τ² = Q(c)τ, and τ = Q(c) on T. Every expression is its interpretation at c plus a defect, so E_4 = P_4(c) + D_4. The sum is direct: p(c) ∈ D_4 with deg p ≤ 4 gives ∫_0^1 p t^k = 0 for k ≤ 4, so p = 0.

(b) ρ·c^k = ∫t^k dμ(ρ), and ρ·(c^k τ) = Σ_{i∈T} ρ_i c_i^k Q(c_i) = ∫t^k Q dμ_T(ρ).

(c) c^l v ∈ E_{4+l} for v ∈ E_4, so ρ kills c^{l+j} (j ≤ 4) and c^{l+j}τ (j ≤ 2) for l ≤ k. A nonzero signed measure that annihilates P_d has at least d + 2 support points. Q(c_i) = τ_i ≠ 0 at every T-node, so Q·μ_T = 0 forces μ_T = 0. Then μ_U = μ ⟂ P_{4+k}.

(d) follows from (b). ∎

### 3.2 Theorem 20A: rows M = 2 with m ≥ 3

**Theorem 20A [PROOF].** No 12-stage method of order 9 with D(1) has M = 2 and m ≥ 3.

*Step 0 (layout).* By Theorem 15A we are in setting (C). By Theorem 16E and Corollary 19C the shape is (III) or (IV), with z = 2 or (z = 3, b_1 = 0). By Lemma 19.4:
- z′ = 2 and {2, 3, 4, e} = Z′ ∪ {i_1′, p} with e ∈ {5, 6};
- T = {2, 3, 4, e, i_1, 12}, with at most four node values (two from Z′, γ_1, 1), so m ≤ 4;
- U = B if z = 2 (then b_1 ≠ 0), and U = B ∪ {1} if z = 3;
- top B-stages: (III) t_1 = 11, t_2 = 9, t_3 = 8, with 10 = i_1; (IV) t_1 = 10, t_2 = 9, t_3 = 8, with 11 = i_1.

B-nodes are pairwise distinct (Fang's Theorem 2), so n_U ≤ 6.

*Step 1 (rows of N_5 are coincidence rows).* By Lemma 20.1(c) with k = 1: m ≤ 4 and n_U ≤ 6, so every ρ′ ∈ N_5 has μ_T = μ_U = 0. Hence ρ′(j) = 0 at every B-column j, with one possible exception: for z = 3, a B-stage β_0 with c_{β_0} = 0, where ρ′(β_0) = −ρ′(1).

Call a B-column *clean* if Δ_2, Δ_3 and G vanish there. All three lie in N_5 ∩ 𝒩. So every B-column is clean, except possibly β_0.

*Step 2 (quadratics at a clean column).* G(j) = 0 gives B_2 R_2(j) = −B_1 κ R_1(j). By (E), for every quadratic φ,

Q_φ(j) = −B_1 R_1(j) Θ_0(φ), with Θ_0 = ev_{γ_1} − κ ev_1 ≠ 0 (γ_1 ≠ 1).

*Step 3 (the two top B-columns of shape (IV) are not both clean).* Suppose columns 10 and 9 are clean in shape (IV). Nodes x_1 = c_10, x_2 = c_9.
- If x_1 = 1: Q_φ(10) = −b_10 I_1 = 0, so R_1(10) = 0, then R_2(10) = 0. Since i_1′, p ≤ 6, this says a_{11,10} = a_{12,10} = 0: stage 10 is unused. Move it to the last position (Lemma 16C). The reordered method is an explicit 12-stage method of order 9 with D(1) and M = 2 whose last stage is a B-stage. This contradicts Theorem 15A.
- If x_1 ≠ 1: Q_φ(10) = −b_10 I_{x_1} ≠ 0, so Θ_0 = k I_{x_1} on quadratics. Column 9 gives b_10 a_{10,9} ev_{x_1} − b_9 I_{x_2} ∈ ℝ I_{x_1}.
  - If x_2 ≠ 1, this contradicts Lemma 18.1(a) (x_1 ≠ x_2, both ≠ 1).
  - If x_2 = 1, then I_{x_2} = 0, and ev_{x_1}, I_{x_1} are independent. So a_{10,9} = 0 and R_1(9) = R_2(9) = 0. Stage 9 is unused, and Theorem 15A is contradicted as before.

*Step 4 (z = 2).* All B-columns are clean and Δ_2 vanishes on B.
- Shape (III): w_1 = 11 ∈ B, and (T) gives Δ_2(11) = b_11 G_2(c_11) ≠ 0. Contradiction.
- Shape (IV): Step 3. Contradiction.

*Step 5 (z = 3, b_1 = 0).* If no exceptional stage is involved at the two top B-columns, Step 3 (shape (IV)) or Step 4's argument (shape (III)) applies. So a row of N_5 ∩ 𝒩 is nonzero at some B-stage β_0 with node 0, and β_0 = 11 in (III), β_0 ∈ {10, 9} in (IV).

The node polynomial of B is orthogonal to cubics and vanishes at 0, so it is t·D(t). The B-nodes are 0 and the four roots of D; the others lie in (0, 1).

*Claim: 𝒩 = span(ρ_1, Δ_2, R_1) and N_5 ∩ 𝒩 = span(ρ_1, Δ_2).*
- Let j be the highest B-stage other than β_0; it is clean with node in (0, 1).
- If R_1 ∈ N_5, Step 1 gives R_1(j) = 0, so Q_φ(j) = 0 on quadratics.
- But Q_φ(j) is −b_j I_{c_j} (if j = t_1) or b_{β_0} a_{β_0 j} ev_0 − b_j I_{c_j} (if j = t_2). Neither vanishes on φ = t.
- So R_1 ∈ 𝒩∖N_5.
- Then Δ_2 ∉ ℝρ_1, since Δ_2 = λρ_1 would give R_1 = Δ_2 A/λ ∈ N_5.
- The claim follows from dim 𝒩 = 3.

*Cubics.* At a clean column: Δ_3(j) = 0, Δ_4(j) = a_4 R_1(j), and (E) gives Q_φ(j) = R_1(j) Θ(φ) for all cubics, with Θ = a_4 coef_3 − B_1(ev_{γ_1} − κ ev_1). Let y < 1 be the node of the higher and w that of the lower of the two highest clean B-stages; y, w ∈ (0, 1), y ≠ w.

- β_0 = t_1 (shape (III), or (IV) with β_0 = 10), clean columns t_2, t_3:
  - R_1(t_2)Θ = b_{t_1} a_{t_1 t_2} ev_0 − b_{t_2} I_y. The right side is not zero on cubics, so R_1(t_2) ≠ 0.
  - R_1(t_3)Θ = b_{t_1} a_{t_1 t_3} ev_0 + b_{t_2} a_{t_2 t_3} ev_y − b_{t_3} I_w.
  - Hence I_w ∈ span(ev_0, ev_y, I_y).
- β_0 = t_2 = 9 (shape (IV)), clean columns 10, 8:
  - R_1(10)Θ = −b_10 I_y.
  - R_1(8)Θ = b_10 a_{10,8} ev_y + b_9 a_{98} ev_0 − b_8 I_w.
  - Again I_w ∈ span(ev_0, ev_y, I_y).

By Lemma 18.1(b) with x = 0, this requires y·(w − y)²(1 − y)²(1 − w)·h(0, y, w) = 0. But h(0, y, w) = y + yw + 2w > 0. Contradiction. ∎

*Reading as a referee.*
- The proof uses Lemma 15.4(a) nowhere: d is never assumed, and the claim in Step 5 derives the structure it needs.
- It uses Fang's Theorem 2 for: B-nodes distinct, |B| = 8 − z, degree-8 exactness on B, pairs at two nodes.
- The weak point is the chain behind Step 0 (Theorems 16E, 19A, 19B), in particular Table T.

### 3.3 Rows M = 1 with m ≥ 3

Setting: M = 1, m ≥ 3. By Lemma 20.1, τ = Q(γ) on S, so Σ_S b_i = 0 (from b·τ = 0) and σ = (b∘τ)/Q(γ) ∈ N_6. The weights on B′ alone integrate degree ≤ 8, so B′ has at least five node values, at least four of them ≠ 1. Let j_1 > j_2 > j_3 be the three highest stages of B′ with node ≠ 1, with nodes x_1, x_2, x_3.

**Lemma 20.2 [PROOF].** det[u(x), G(x), G(y)] = ±(1−x)⁴(y−x)²(1−y)²/24. Also u(y), G(x) are independent for x, y ≠ 1 (Fact U).

*Proof.* Pair ℝ³ with the cubics vanishing at 1, φ = Σ_{r=2}^4 q_r(t^{r−1} − 1): ev_x(φ) = q·u(x) and I_x(φ) = −q·G(x). In the basis (s − L), s(s − L), s²(s − L), with s = t − x, L = 1 − x, δ = y − x, the determinant of (ev_x, I_x, I_y) is −L⁴δ²(δ − L)²/24. Fact U: proportionality forces y = (1 + 2x)/3 and then (x − 1)² = 0. ∎

**Theorem 20B [PROOF].**

(a) By Corollary 14.3, {2, 3, 4} ⊂ T with distinct nodes. T ⊂ Z ∪ S and S has one node, so at most one of the stages 2, 3, 4 lies in S. The other two have zero weight.

*Set-up for (b), (c).* For j ∈ B′ with node ≠ 1, (T) reads

V(j) := Δ(j) − (σA)(j) u(γ) = Σ_{l∈B′, l>j, c_l≠1} b_l a_lj u(c_l) + b_j G(c_j).

The stages of S contribute through σA, and node-1 stages contribute nothing. The rows Δ_r − u_r(γ)σA lie in 𝒩 (σA ∈ N_5 vanishes at stage 12). So the rank of the 3 × |B′_*| matrix [V(j)] is at most 3 − dim 𝒦, where 𝒦 is the space of rows of 𝒩 vanishing on the columns of B′ with node ≠ 1. Explicitly:
- V(j_1) = b_{j_1} G(x_1);
- V(j_2) = b_{j_1} a_{j_1 j_2} u(x_1) + b_{j_2} G(x_2);
- V(j_3) = b_{j_1} a_{j_1 j_3} u(x_1) + b_{j_2} a_{j_2 j_3} u(x_2) + b_{j_3} G(x_3).

(b) Let 12 ∉ S. Zero-sum rows on S are coincidence rows, lie in N_4 (Lemma 20.1(d)), vanish at 12, and vanish on B′. So dim 𝒦 ≥ |S| − 1.
- If x_1 ≠ x_2: V(j_1), V(j_2) are independent (Lemma 20.2), so dim 𝒦 ≤ 1 and |S| = 2.
- If x_1 = x_2: n = e_{j_1} − e_{j_2} ∈ 𝒩 is independent of the zero-sum rows on S, so |S| ≤ 3. If |S| = 3, then 𝒩 = (zero-sum rows on S) ⊕ ℝn vanishes at j_3, so V(j_3) = 0. This reads (…)u(x_1) + b_{j_3} G(x_3) = 0, against Fact U.

So S = {i′ < i}, b_i = −b_i′, and ρ = σ/b_i ∈ N_6.

(c) Let 12 ∈ S. Then γ = 1 and u(γ) = 0. The zero-sum rows on S∖{12} lie in 𝒦 (dimension |S| − 2). The same two cases give |S| − 2 ≤ 1.

(d) Let z = 2 and 12 ∉ S. Then |T∩Z| ≤ 2 and |S| = 2 force T = {2, 3, 4, e}, S = {i′, e} with i′ ∈ {2, 3, 4}, and m = 3. Also b_1 ≠ 0.
- R = ρA ∈ N_5 is supported on stages below e ≤ 6.
- By Lemma 20.1(c), μ_T(R) = 0. The stages 2, 3, 4 have distinct nodes and R(e) = 0, so R(2) = R(3) = R(4) = 0.
- μ(R) ⟂ P_5 with at most two support points, so μ_U(R) = 0.
- If e = 5, then R = R(1)e_1 = 0: rows e and i′ coincide, against Lemma I.
- If e = 6, then R = r(e_5 − e_1) with r ≠ 0 and c_5 = 0. Stage 5 ∈ U has stage order 4 and annihilates τ and cτ, so Σ_{j=2}^4 a_5j c_j^k = 0 (k = 1, 2, 3), Σ a_5j τ_j = 0 and Σ a_5j c_j τ_j = 0.
  - If c_2, c_3, c_4 are all nonzero, the first three give a_52 = a_53 = a_54 = 0.
  - If one of them vanishes, the other two entries vanish, and then the τ-equation kills the third.
  - Either way row 5 = row 1, against Lemma I. ∎

**Corollary 20C [PROOF].** Flag, 3 ≤ m ≤ 5, any M. Δ_2 ∈ N_6 gives Q·μ_T(Δ_2) ⟂ P_4, so μ_T(Δ_2) = 0, and then μ_U(Δ_2) ⟂ P_6. A nonzero such measure needs eight node values on U. Since |U| = 12 − |T| ≤ 8, this needs T = {2, 3, 4, e}, eight distinct U-nodes, and Δ_2 ≠ 0 at all eight U-stages. But then 12 ∈ U and Δ_2(12) = 0. So μ_U(Δ_2) = 0. By (T), Δ_2(w_1) ≠ 0 and Δ_2 vanishes above w_1, so the partner lies below. ∎

**What this gives where.**
- M = 1: m ≤ z′ + 1, so Corollary 20C covers every z ≤ 4.
- M = 0: T ⊂ Z, so w_1 ∈ U. Its partner is another weighted stage at the same node, or a zero-weight stage with τ = 0 at that node. With distinct weighted nodes and Z ⊂ T there is none, so that sub-case of E3 is empty for 3 ≤ m ≤ 5 [PROOF, given the flag].
- 12 ∈ S [SKETCH]: Φ = κ_4 − 5σ = Σ_{j∈B′} b_j K(c_j)e_j − e_1 is an explicit row of 𝒩 supported on B′ ∪ {1}. For z = 2 the layout is S = {i′, e, 12} at node 1, U = B′ (seven stages), m = 3, every row of N_4 has zero node sums on T, and B′ has at most six node values. Not closed.
- Single pair, 12 ∉ S, z ≥ 3 [SKETCH]: 𝒩 ∋ ρ, R = ρA ∈ N_5, RA, RC. If x_1 ≠ x_2 then 𝒦 = ℝρ exactly. R is a coincidence row when m ≤ 4 and at most six U-nodes lie below i. This is the analogue of setting (C) with one pair; the rank of 𝒩 on B′ is 2, not 1, so Theorem 15A's ending does not apply.

## 4. Computations to run

**Script V.** It checks the determinants and eliminations used in sections 2 and 3.

```python
import sympy as sp

x, y, w, t, s, p, q = sp.symbols('x y w t s p q')

def u(z):
    return sp.Matrix([z**k - 1 for k in (1, 2, 3)])

def G(z):
    return sp.Matrix([(1 - z) - (1 - z**r) / sp.Integer(r) for r in (2, 3, 4)])

def ev(z, n):
    return sp.Matrix([z**k for k in range(n)])

def I(z, n):
    return sp.Matrix([(1 - z**(k + 1)) / sp.Integer(k + 1) for k in range(n)])

# Part 1: Lemma 20.2
d1 = sp.Matrix.hstack(u(x), G(x), G(y)).det()
q1 = sp.cancel(d1 / ((1 - x)**4 * (y - x)**2 * (1 - y)**2))
print('det[u(x),G(x),G(y)] / ((1-x)^4 (y-x)^2 (1-y)^2) =', q1)
assert q1.is_number and q1 != 0
M = sp.Matrix.hstack(u(y), G(x))
m01 = sp.factor(M.extract([0, 1], [0, 1]).det())
m02 = sp.factor(M.extract([0, 2], [0, 1]).det())
print('minors:', m01, '|', m02)
lin = sp.cancel(m01 / ((y - 1) * (x - 1)**2))
ysol = sp.solve(lin, y)
assert len(ysol) == 1 and sp.simplify(ysol[0] - (1 + 2 * x) / 3) == 0
r02 = sp.factor(sp.cancel(m02.subs(y, ysol[0])))
print('second minor on y=(1+2x)/3:', r02)
assert sp.cancel(r02 / (x - 1)**5).is_number and r02 != 0
print('Part 1 OK')

# Part 2: Lemma 18.1 (a), (b) and h(0, y, w)
da = sp.Matrix.hstack(ev(x, 3), I(x, 3), I(y, 3)).det()
qa = sp.cancel(da / ((1 - x)**2 * (1 - y) * (y - x)**2))
print('18.1(a) quotient:', qa)
assert qa.is_number and qa != 0
h = 4 * (x - y)**2 - 3 * (x - y) * (1 + w - 2 * y) + 2 * (1 - y) * (w - y)
db = sp.Matrix.hstack(ev(x, 4), ev(y, 4), I(y, 4), I(w, 4)).det()
qb = sp.cancel(db / ((x - y) * (w - y)**2 * (1 - y)**2 * (1 - w) * h))
print('18.1(b) quotient:', qb)
assert qb.is_number and qb != 0
assert sp.expand(h.subs(x, 0) - (y + y * w + 2 * w)) == 0
print('Part 2 OK')

# Part 3: five B-nodes with one node at 0 are the left Radau nodes
D = t**4 - sp.Rational(20, 9) * t**3 + sp.Rational(5, 3) * t**2 \
    - sp.Rational(10, 21) * t + sp.Rational(5, 126)
N = sp.expand(sp.legendre(5, 2 * t - 1) + sp.legendre(4, 2 * t - 1))
q3 = sp.cancel(N / (t * D))
print('(P5~ + P4~) / (t D) =', q3)
assert q3.is_number and q3 != 0
assert sp.Poly(D, t).count_roots(0, 1) == 4
print('Part 3 OK')

# Part 4: two consecutive U-rows after {2,3,4} (Theorem 14B's elimination)
sol = sp.solve([p / 2 + q - s**2 / 2, p / 3 + q - s**3 / 3], [p, q], dict=True)[0]
res = sp.factor((p / 4 + q - s**4 / 4).subs(sol))
print('residual:', res)
assert sp.cancel(res / (s**2 * (s - 1)**2)).is_number
print('Part 4 OK')

# Part 5: Theorem 20B(d), stage 5 with c_5 = 0
c2, c3, c4, a2, a3, a4, t2, t3, t4 = sp.symbols('c2 c3 c4 a2 a3 a4 t2 t3 t4')
V = sp.Matrix([[c2, c3, c4], [c2**2, c3**2, c4**2], [c2**3, c3**3, c4**3]])
dV = sp.factor(V.det())
print('moment determinant:', dV)
assert sp.cancel(dV / (c2 * c3 * c4 * (c2 - c3) * (c2 - c4) * (c3 - c4))).is_number
V0 = V.subs(c3, 0)
ns = V0.nullspace()
assert len(ns) == 1 and ns[0][0] == 0 and ns[0][2] == 0
print('Part 5 OK: with c3 = 0 the kernel is e_3, and a_53*tau_3 = 0 then kills it')
```

**Confirming outcome.** All five parts print OK:
- Part 1: the first quotient is ±1/24 and the second minor is a nonzero constant times (x − 1)⁵. This confirms Lemma 20.2 and Fact U, used in Theorem 20B(b), (c).
- Part 2: both quotients are nonzero constants and h(0, y, w) = y + yw + 2w. This confirms Steps 3 and 5 of Theorem 20A.
- Part 3: the quotient is 252 and D has four roots in (0, 1). This confirms the node set in Step 5.
- Part 4: the residual is a constant times s²(s − 1)².
- Part 5: confirms the last step of Theorem 20B(d).

**Refuting outcomes.**
- A failure in Part 1 reopens Theorem 20B(b), (c).
- A failure in Part 2 reopens Theorem 20A (Step 3 for 18.1(a), Step 5 for 18.1(b)) and session 19's Theorem 19A.
- A failure in Part 3 reopens Step 5 only.
- If the exponent in Part 1's second minor is not 5 but the quotient is still a pure power of (x − 1) times a nonzero constant, Fact U holds all the same: adjust the assertion.

**Still pending.** Scripts I, M, N, P, Q, R, S, T, U. Script T matters most now: Theorem 20A rests on Corollary 19C, which rests on Table T.


---

<!-- session 21, 2026-12-10 09:41, 17 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. Rows M = 2 with m = 2 are empty under D(1) (Theorem 21A). With Theorem 20A (m ≥ 3) this gives: **no 12-stage method of order 9 with D(1) has M = 2** (Corollary 21B, conditional on the statements listed under "Dependencies"). The proof of 21A does not use the top shapes (Theorems 16E, 19B) or Table T. Its tools are general lemmas for m = 2 (any M), which sessions on E2 and E3 can reuse.

**Notation.**
- Setting: 12 stages, order 9, D(1), so c_12 = 1. Flag: dim D_2, D_3, D_4 = 1, 2, 3 (Theorem 13A), and D_3 → ℝ^{2,3}, D_4 → ℝ^{2,3,4} are bijective (Theorem 14A).
- N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12 (dim 3).
- T = supp τ; m = number of node values on T; U = complement of T.
- For m = 2: a = c_2, b = c_3; T_a, T_b = stages of T at node a, b; τ_a = τ∘1_{T_a}, τ_b = τ∘1_{T_b}.
- Rows M = 2: P_1 = {i_1′ < i_1} at node γ_1, P_2 = {p, 12} at node 1, ρ_a, R_a = ρ_a A, B_a, β_a = B_a τ_(a), κ = τ_(1)/τ_(2), G = (b∘τ)A = β_1R_1 + β_2R_2, B = weighted stages with τ = 0, B* = B∖{1}, Z′ = zero-weight stages other than stage 1.
- For a column j ∈ B and a polynomial φ = Σ q_r t^{r−1}: Q_φ(j) = Σ_{i∈B, i>j} b_i a_ij φ(c_i) − b_j I_{c_j}(φ), with I_x(φ) = ∫_x^1 φ. Identity (E): Q_φ(j) = Σ_{r≥2} q_r Δ_r(j) − B_1φ(γ_1)R_1(j) − B_2φ(1)R_2(j).

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A; Lemma 14.1, Theorems 14A, 14B; Theorems 15A, 16A, 16E; Theorems 19A, 19B; Lemma 20.1, Theorems 20A, 20B, Corollary 20C.

**Established this session.**
- **Session 20 [CHECKED]:** Lemma 20.1, Theorem 20A (Steps 1–5 recomputed, including h(0, y, w) = y + yw + 2w), Lemma 20.2, Theorem 20B(a)–(d), Corollary 20C. No error; two remarks in section 2.
- **Lemma 21.0 [PROOF, given Fang's Theorem 2].** In rows M = 2 with |Z′| = 2: ρ_1, ρ_2 ∈ N_5 and every defect of degree ≤ 4 vanishes on B. This re-proves the part of Lemma 15.1 that is used.
- **Lemma 21.1 (m = 2 dichotomy, any M) [PROOF, given the flag].** a ≠ b, D_3 = span(τ_a, τ_b), and exactly one of:
  - **(a)** τ is constant on T_a and on T_b, so D_3 = span(1_{T_a}, 1_{T_b});
  - **(b)** D_4 = span(τ_a, τ_b, τ²) ⊂ ℝ^T.
- **Lemma 21.2 [PROOF].** Flag and m = 2: 4 ∈ T or 5 ∈ T. This is Corollary 14.3(c) for m = 2, which session 15 had not re-checked.
- **Lemma 21.3 (low rows in case (b), any M) [PROOF].** In (b):
  - {2, 3, 4, 5} ⊂ T, and the nodes of stages (2, 3, 4, 5) are (a, b, b, a) or (a, b, a, b);
  - τ takes two different values on each same-node couple;
  - every stage of U has stage order 4 and its row annihilates τ_a and τ_b.
- **Lemma 21.4 (case (a), any M) [PROOF].** If D_4 vanishes at stage i, then Σ_{j∈U, j<i} a_ij c_j^k = c_i^{k+1}/(k+1) for k = 0..3. If the U-stages below i have at most one nonzero node value, c_i = 0.
- **Lemma 21.5 [PROOF].** With the flag, a row of N_4 supported on stages {1, 2, 3, 4} is zero. Hence in rows M = 2, i_1 ≥ 6.
- **Theorem 21A [PROOF, given Fang's Theorem 2, Butcher's bound (no equal rows), Theorems 13A, 14A, 15A, 19A, Lemma 18.1(b)].** No 12-stage method of order 9 with D(1) has M = 2 and m = 2.
- **Corollary 21B [PROOF, given also Theorem 20A].** Rows M = 2 are empty under D(1).

**Dependencies not checked in this project.**
- Fang's Theorem 2, including the case-table statement that for z = 2 the six quadrature nodes include stage 1 (b_1 ≠ 0).
- Theorem 19A (z = 3, b_1 ≠ 0 empty) and Theorem 15A, used as stated.
- Theorem 20A rests on Theorems 16E, 19B and Table T (Script T not run). Theorem 21A does not.
- No script has been reported back.

**Where 12 stages is used.** In dim D_4 = 3 (the bijection D_4 → ℝ^{2,3,4}, on which Lemmas 21.1–21.3 rest), in dim 𝒩 = 3, and in Theorems 15A, 19A. At 13 stages dim D_4 = 4 and the dichotomy fails: a fourth defect need not be τ².

**Agenda status.**
- R, A, B, C, D: settled. D2: (α) open.
- E1 (rows M = 2 with D(1)): settled, empty (proofs: 15A, 19A, 20A, 21A).
- E2 (rows M = 1): m ≥ 3 reduced by Theorem 20B; m ≤ 2 open, now with Lemmas 21.1–21.4.
- E3 (M = 0, z ≥ 2): as before, plus Lemmas 21.1–21.4 for m = 2.
- F: unchanged. G: open.

**Plan (about 13 sessions left).** 22: E2 with m = 2. 23: E2 with m = 1 (Fang's Theorem 4 row) and the leftovers of 20B. 24: E3 with m ≥ 3. 25: E3 with m = 2, 1. 26: D2 as an explicit system. 27: F. 28: G, complete draft. Then buffer; one buffer session should redo the endgame of Theorem 20A in the shape-free way of 21A (Step 5 below), to remove the dependence on Table T.

**Where session 22 should start (E2, rows M = 1, m = 2).** S sits at node γ ∈ {a, b}, T ⊂ Z ∪ S, Σ_S b_iτ_i = 0.
1. Case (b) of Lemma 21.1. The couple at the node other than γ consists of two zero-weight stages among 2..5, so z ≥ 2; z = 0, 1 are in case (a) or have m = 1. Find w′ ∈ D_4 supported on few stages as in Step 4 of Theorem 21A, and compute N_5 ∩ 𝒩.
2. Case (a). τ is constant on S, so Σ_S b_i = 0 and σ = Σ_S b_i e_i ∈ N_6. Decide whether D_4 vanishes on the weighted stages outside S (isotropy of W_4 and b∘D_4 ⊂ N_4); if so, Lemma 21.4 puts the two lowest such stages at node 0 unless zero-weight U-stages lie below them.
3. Then m = 1: T has one node c_2, D_3 = span(τ, v) with v to be identified.

```json
{"session": 21, "item": "E1", "verdict": "Session 20 re-derived, no error. New: general lemmas for m=2 (any M, given dim D_4 = 3): either tau is constant on each of its two node groups, or D_4 = span(tau_a, tau_b, tau^2) lives on supp tau, stages 2-5 lie in supp tau with node pattern (a,b,b,a) or (a,b,a,b) and two different tau-values per node; stage 4 or 5 is in supp tau. Theorem 21A: rows M=2 with D(1) and m=2 are empty, without the top shapes (constant case: the two lowest tau=0 weighted stages both get node 0; other case: N_5 meets N_4^0 only in span(rho_1, e_beta0 - e_1), which Delta_2 != 0 and the cubic column quadrature contradict). With Theorem 20A: rows M=2 are empty under D(1), conditional on Fang's Theorem 2 and Theorems 15A, 19A. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 empty under D(1) (E1 settled; proofs 15A, 19A, 20A, 21A; scripts not run); rows M=1: m>=3 reduced (20B), m<=2 open with Lemmas 21.1-21.4; M=0, z>=2 open", "F": "in progress: unchanged", "G": "open"},
 "next": "E2 (m = 2, then m = 1)", "all_settled": false}
```

## 2. Check of the previous session

**Lemma 20.1 [CHECKED].**
- τ, cτ, c²τ are independent defects of degree ≤ 4 when m ≥ 3, so they span D_4; τ² ∈ D_4 gives τ = Q(c) on T.
- E_4 = P_4(c) ⊕ D_4: p(c) ∈ D_4 with deg p ≤ 4 gives ∫p t^k = 0 for k ≤ 4.
- (c) uses only c^l E_4 ⊂ E_{4+l} and the fact that a nonzero measure orthogonal to P_d has at least d + 2 support points.

**Theorem 20A [CHECKED], Steps 1–5 recomputed.**
- Step 1: m ≤ 4, n_U ≤ 6, k = 1.
- Step 2: G(j) = 0 gives B_2R_2(j) = −B_1κR_1(j), and (E) on quadratics gives Q_φ(j) = −B_1R_1(j)(φ(γ_1) − κφ(1)).
- Step 3: ev_x and I_x are independent on quadratics for x ≠ 1 (take φ = t − x). The unused-stage endings do contradict Theorem 15A after the move to the last position.
- Step 5: the claim and the cubic identity Q_φ(j) = R_1(j)Θ(φ) hold. I recomputed the 2 × 2 determinant behind Lemma 18.1(b): L²v²(v − L)[2Lv − 3d(L + v) + 4d²]/24, and h(0, y, w) = y + yw + 2w.

**Lemma 20.2, Theorem 20B, Corollary 20C [CHECKED].**
- The rank bound "rank [V(j)] ≤ 3 − dim 𝒦" is right: the three rows Δ_r − u_r(γ)σA lie in 𝒩.
- In (b), case x_1 = x_2, the row e_{j_1} − e_{j_2} vanishes at stage 12 because x_1 ≠ 1.
- In (d), c_2 and c_3 are nonzero, so only c_4 can vanish; the text covers that.

**Two remarks (no error).**
- Step 0 of Theorem 20A, and the statement "z = 2 (then b_1 ≠ 0)", rest on Fang's case table ("six distinct quadrature nodes including stage 1"). I use the same statement below and list it as a dependency.
- The endgame of Theorem 20A can be shortened: see Step 5 of Theorem 21A, which replaces Steps 3–4 (and their use of Lemma 16C and Theorem 15A) by "Δ_2 = λρ_1 forces R_1 ∈ N_5".

## 3. Work

### 3.1 Two preliminaries for rows M = 2

**Lemma 21.0 [PROOF, given Fang's Theorem 2].** Let M = 2 and |Z′| = 2. Then ρ_1, ρ_2 ∈ N_5, and every w ∈ D_4 vanishes on B.

*Proof.* b∘τ ∈ N_6 and (b∘τ)C ∈ N_5. The weighted stages with τ ≠ 0 are the pairs, so b∘τ = β_1ρ_1 + β_2ρ_2 and (b∘τ)C = γ_1β_1ρ_1 + β_2ρ_2. Since γ_1 ≠ 1 and β_a ≠ 0, both ρ_a lie in N_5.

Let w ∈ D_4. Then ρ_a·w = 0, so w is constant on each pair, and the opposite weights cancel in b·(c^k w) = 0 (k ≤ 4). What is left is Σ_{i∈B} b_i w_i c_i^k = 0 for k ≤ 4. Here w_1 = 0, and B* has five stages with distinct nodes (z = 2: B = {1} ∪ B*; z = 3, b_1 = 0: B = B*). The Vandermonde matrix gives b_i w_i = 0 on B*. ∎

So the stages of B have stage order 4 and their rows annihilate D_3 (since A·D_3 ⊂ D_4).

**Lemma 21.5 [PROOF, given the flag].** A row ρ ∈ N_4 supported on stages {1, 2, 3, 4} is zero. In rows M = 2, i_1 ≥ 6.

*Proof.* ρ annihilates D_4, whose restriction to {2, 3, 4} is all of ℝ³ and which vanishes at stage 1. So ρ = ρ(1)e_1, and ρ·1 = 0 gives ρ = 0. If i_1 ≤ 5, then R_1 = ρ_1A ∈ N_4 is supported on stages below 5, so R_1 = 0 and two rows of A coincide. ∎

### 3.2 General lemmas for m = 2 (any M)

Assume the flag and m = 2. Put a = c_2, b = c_3.

**Lemma 21.1 [PROOF].** a ≠ b, both nonzero; the T-nodes are a and b; D_3 = span(τ_a, τ_b). Exactly one of (a), (b) of the STATE holds.

*Proof.* τ and cτ lie in D_3 and are independent (two node values), so D_3 = span(τ, cτ) = span(τ_a, τ_b). Its rank on {2, 3} is 2, so τ_3 ≠ 0 and c_3 ≠ c_2. Now τ² ∈ D_4. If τ² ∈ D_3, then τ² = xτ on T_a and yτ on T_b, which is (a). Otherwise D_4 = D_3 ⊕ ℝτ², which is (b). ∎

**Relations used below.** For a stage i with node X ∈ {a, b}, whose earlier stages other than stage 1 lie in T, put A_i = Σ_{j<i, j∈T_a} a_ij and B_i = Σ_{j<i, j∈T_b} a_ij.
- (R1) τ_i = aA_i + bB_i − X²/2.
- (R2) d_3 = κ_aτ_a + κ_bτ_b with κ_a = 2a/3 (from stage 2). Hence, with τ_X = τ_2 for X = a and τ_3 for X = b:
  - b(b − a)B_i = (κ_X − a)(τ_i − τ_X) + [X = b]·0, that is B_i = k_X(τ_i − τ_X), with k_a = −a/(3b(b − a)) and k_b = (κ_b − a)/(b(b − a));
  - A_i = A_X + k′_X(τ_i − τ_X), with A_a = 0, A_b = a_32, k′_a = (2a/3 − b)/(a(a − b)), k′_b = (κ_b − b)/(a(a − b)).
  
  (Solve (R1) and the d_3 equation for A_i, B_i and subtract the same equations at stage 2 or 3.)
- (R3) Aτ ∈ D_3 vanishes at stage 2, so Aτ = α′τ_b. At stage 3: a_32τ_2 = α′τ_3.
- (R4) In case (b), put w = τ² − τ_2τ_a − τ_3τ_b ∈ D_4. It vanishes at stages 2, 3. Aτ_b ∈ D_4 also vanishes at stages 2, 3, so Aτ_b = z_b w.

**Lemma 21.2 [PROOF].** 4 ∈ T or 5 ∈ T.

*Proof.* Suppose τ_4 = τ_5 = 0.
1. An element of D_4 that vanishes at stage 4 lies in D_3 (match it at stages 2, 3 by an element of D_3, which vanishes at 4). So τ² ∈ D_3, case (a) holds, and D_3 = span(1_a, 1_b).
2. Let w ∈ D_4 with w(2) = w(3) = 0, w(4) = 1, and W = w(5). Comparing values at stages 2, 3, 4: A1_b = a_43 w and A1_a = a_32 1_b + a_42 w. At stage 5: a_53 = W a_43 and a_52 = W a_42.
3. Stage 4: a_42 a + a_43 b = c_4²/2 and a_42 a² + a_43 b² = c_4³/3 (τ and d_3 vanish there). If c_4 = 0 these give a_42 = a_43 = 0 and row 4 = row 1. So c_4 ≠ 0.
4. Stage 5, with X = c_5/c_4, p = W, q = a_54/c_4: the vanishing of τ and d_3 gives p/2 + q = X²/2 and p/3 + q = X³/3. Write d_4 = (element of D_3) + ωw; then d_4(5) = W d_4(4), which gives p/4 + q = X⁴/4.
5. Elimination: p = 3X² − 2X³, q = X³ − X², and the third equation leaves −X²(X − 1)²/4 = 0.
   - X = 0: W = 0, a_54 = 0, row 5 = row 1.
   - X = 1: W = 1, a_54 = 0, row 5 = row 4.
   
   Both contradict Lemma I. ∎

**Lemma 21.3 [PROOF].** Assume case (b). Then the three claims of the STATE hold.

*Proof.*
*U-stages.* D_4 ⊂ ℝ^T, so at a stage of U every expression of degree ≤ 4 equals its interpretation, and the row annihilates D_3.

*4 ∈ T.* D_4 → ℝ^{2,3,4} is onto. The determinant of (τ_a, τ_b, τ²) on stages 2, 3, 4 is τ_2τ_3τ_4(τ_4 − τ_3) if c_4 = b and τ_2τ_3τ_4(τ_4 − τ_2) if c_4 = a. So τ_4 differs from the τ of its same-node partner.

*5 ∈ T.* If 5 ∈ U, say with c_4 = b: a_52τ_2 = 0, a_53τ_3 + a_54τ_4 = 0, and (a_53 + a_54)b^k = c_5^{k+1}/(k + 1) for k = 1, 2, 3. The last three force c_5 = 0 (otherwise b = 2c_5/3 = 3c_5/4) and a_53 + a_54 = 0. With τ_3 ≠ τ_4, row 5 = row 1. The case c_4 = a is the same.

*Pattern (a, b, b, b) is impossible.* Put δ = τ_4 − τ_3 ≠ 0 and δ′ = τ_5 − τ_3.
- Stage 4: a_43 = k_bδ, a_42 = a_32 + k′_bδ. (R3) at stages 3 and 4 gives (E4): k′_bτ_2 + k_bτ_3 = α′. (R4): z_b = k_bτ_3/τ_4.
- Stage 5: a_53 + a_54 = k_bδ′, a_52 = a_32 + k′_bδ′. (R3) with (E4) leaves a_54δ = 0, so a_54 = 0. (R4) then reads k_bτ_3δ′(τ_4 − τ_5) = 0.
- δ′ = 0 gives row 5 = row 3; τ_5 = τ_4 gives row 5 = row 4.
- k_b = 0 means κ_b = a, which is b = 3a/2 (since (κ_b − a)τ_3 = b²(3a − 2b)/6). Then k′_b = 1/a and (E4) reads τ_2/a = a_32τ_2/τ_3, that is τ_3 = a·a_32, that is b = 0. Impossible.

*Pattern (a, b, a, a) is impossible.* Put δ_4 = τ_4 − τ_2 ≠ 0, δ_5 = τ_5 − τ_2.
- Stage 4: a_43 = k_aδ_4, a_42 = k′_aδ_4. (R3): a_42τ_2 + a_43τ_3 = 0, that is (E4′): k′_aτ_2 + k_aτ_3 = 0. (R4): z_bτ_4 = k_aτ_3 =: K ≠ 0.
- Stage 5: a_53 = k_aδ_5, a_52 + a_54 = k′_aδ_5. (R3) with (E4′) leaves a_54δ_4 = 0. (R4): Kδ_5(τ_4 − τ_5) = 0.
- δ_5 = 0 gives row 5 = row 2; τ_5 = τ_4 gives row 5 = row 4.

*Different τ in the couples.* In (a, b, b, a): τ_3 ≠ τ_4 was shown; if τ_5 = τ_2 then (R2) gives A_5 = B_5 = 0, (R3) gives a_53τ_3 + a_54τ_4 = 0, so a_53 = a_54 = 0 and row 5 = row 2. In (a, b, a, b): τ_2 ≠ τ_4; if τ_5 = τ_3 then a_53 = 0, a_52 + a_54 = a_32, and (R3) gives a_54(τ_4 − τ_2) = 0, so row 5 = row 3. ∎

*By-product [PROOF].* In pattern (a, b, a, b), (E4′) fixes row 3: τ_3 = b(2a − 3b)/2 and a_32 = b(a − b)/a.

**Lemma 21.4 [PROOF].** Assume case (a) and let D_4 vanish at stage i. Then the row of i annihilates 1_{T_a} and 1_{T_b}, so the T-stages contribute nothing to Σ_j a_ij c_j^k, and Σ_{j∈U, j<i} a_ij c_j^k = c_i^{k+1}/(k + 1) for k = 0, …, 3. If the U-stages below i have at most one nonzero node value ξ, with total mass μ, then μξ^k = c_i^{k+1}/(k + 1) for k = 1, 2, 3; c_i ≠ 0 would give ξ = 2c_i/3 = 3c_i/4. So c_i = 0. ∎

### 3.3 Theorem 21A

**Theorem 21A [PROOF].** No 12-stage method of order 9 with D(1) has M = 2 and m = 2.

*Step 0 (setting).*
- By Theorem 15A, stage 12 lies in a pair: P_2 = {p, 12} at node 1.
- By Fang's Theorem 2 (z = 2 has b_1 ≠ 0) and Theorem 19A (z = 3 with b_1 ≠ 0 is empty), |Z′| = 2 and |B*| = 5.
- T ⊂ Z′ ∪ P_1 ∪ P_2, and m = 2 means every T-stage has node γ_1 or 1, so {a, b} = {γ_1, 1}.
- By Lemma 21.5, i_1 ≥ 6, so T ∩ {2, …, 5} ⊂ Z′ ∪ {i_1′, p}.
- By Lemma 21.0, D_4 vanishes on B.

*Step 1 (Z′ meets T).* If Z′ ∩ T = ∅, then T ∩ {2, …, 5} ⊂ {i_1′, p} has at most two elements. It contains 2 and 3, so 4, 5 ∉ T, against Lemma 21.2.

*Step 2 (case (a) is empty).* Now U = {1} ∪ B* ∪ (Z′∖T), with at most one zero-weight stage ζ in Z′∖T. Let k_1 < k_2 be the two lowest stages of B*. By Lemma 21.4:
- the U-stages below k_1 are stage 1 and possibly ζ, so c_{k_1} = 0;
- the U-stages below k_2 are stage 1, k_1 (node 0) and possibly ζ, so c_{k_2} = 0.

Two stages of B at node 0 contradict Fang's Theorem 2. (For z = 2, stage 1 ∈ B and k_1 already suffice.)

*Step 3 (layout in case (b)).* By Lemma 21.3, {2, 3, 4, 5} ⊂ T, hence {2, 3, 4, 5} = Z′ ∪ {i_1′, p}. Two of these stages have node γ_1 and two have node 1, with different τ inside each couple. Since i_1′ has node γ_1 and p has node 1, the couples are {z_1, i_1′} and {z_2, p} with Z′ = {z_1, z_2}. Write t_1 = τ_{z_1} ≠ τ_(1) and t_2 = τ_{z_2} ≠ τ_(2). So
- T_γ = {z_1, i_1′, i_1} and T_1 = {z_2, p, 12};
- U = {1} ∪ B*, and B* = five of the stages 6, …, 11.

*Step 4 (N_5 ∩ 𝒩).* The vector w′ = τ² − τ_(1)τ_γ − τ_(2)τ_1 lies in D_4. It vanishes on both pairs, and w′ = x_1e_{z_1} + x_2e_{z_2} with x_i = t_i(t_i − τ_(i)) ≠ 0. Then c∘w′ = γ_1x_1e_{z_1} + x_2e_{z_2} ∈ E_5.

Let ρ ∈ N_5 with ρ(12) = 0.
- ρ·w′ = ρ·(c∘w′) = 0 and γ_1 ≠ 1 give ρ(z_1) = ρ(z_2) = 0.
- ρ·τ_γ = 0 gives ρ(i_1′) + ρ(i_1) = 0; ρ·τ_1 = 0 gives ρ(p) = 0.
- So the T-part of ρ has zero node sums, and μ_U(ρ) = μ(ρ) ⟂ P_5. U has six stages, so μ_U(ρ) = 0.
- The nodes of B* are distinct. For z = 2 the node of stage 1 differs from them too (stage 1 ∈ B). For z = 3 at most one stage β_0 ∈ B* has node 0.

Hence **N_5 ∩ 𝒩 ⊂ span(ρ_1, ε)**, where ε = e_{β_0} − e_1 if z = 3 and such a β_0 exists, and ε = 0 otherwise.

*Step 5 (endgame).* The rows Δ_2, Δ_3, G and Δ_2A lie in N_5 ∩ 𝒩, and Δ_2 ≠ 0: at the largest weighted stage w_1 with node ≠ 1, Δ_2(w_1) = b_{w_1}(1 − c_{w_1})²/2.

*Case ε = 0.* Δ_2 = λρ_1 with λ ≠ 0, so R_1 = Δ_2A/λ ∈ ℝρ_1. But R_1(i_1) = 0, so R_1 = 0: rows i_1 and i_1′ coincide, against Lemma I.

*Case ε ≠ 0* (z = 3, b_1 = 0, c_{β_0} = 0). The node polynomial of B is orthogonal to cubics and vanishes at 0, so it is t·D(t): the other four B-nodes are the roots of D, in (0, 1). Let j_y > j_w be the two highest stages of B* other than β_0, with nodes y ≠ w in (0, 1). Both columns are *clean*: every row of N_5 ∩ 𝒩 vanishes there, in particular Δ_2, Δ_3, G. At a clean column, G = 0 gives B_2R_2 = −B_1κR_1.

- *R_1 ∉ N_5.* Otherwise R_1 ∈ span(ρ_1, ε) and R_1(j_y) = 0, so by (E) Q_φ(j_y) = 0 for all quadratics φ. But the only possible B-stage above j_y is β_0, so Q_φ(j_y) = cφ(0) − b_{j_y}I_y(φ), and φ = t gives −b_{j_y}(1 − y²)/2 ≠ 0.
- *Structure.* If Δ_2 = λρ_1, then R_1 = Δ_2A/λ ∈ N_5, which was just excluded. So N_5 ∩ 𝒩 = span(ρ_1, Δ_2), and 𝒩 = span(ρ_1, Δ_2, R_1) because dim 𝒩 = 3.
- *Cubics.* Write Δ_4 = a_1ρ_1 + a_2Δ_2 + a_4R_1. At a clean column j, (E) gives for every cubic φ: Q_φ(j) = R_1(j)Θ(φ), with Θ = a_4·coef_3 − B_1(ev_{γ_1} − κ ev_1).
  - Column j_y: c·ev_0 − b_{j_y}I_y = R_1(j_y)Θ. The left side is not zero, so Θ ∈ span(ev_0, I_y).
  - Column j_w (B-stages above it: j_y and possibly β_0): c′ev_0 + c″ev_y − b_{j_w}I_w = R_1(j_w)Θ.
  - Hence I_w ∈ span(ev_0, ev_y, I_y) on cubics.
- By Lemma 18.1(b) at x = 0, det(ev_0, ev_y, I_y, I_w) is a nonzero constant times y(w − y)²(1 − y)²(1 − w)(y + yw + 2w), which is not zero for y ≠ w in (0, 1). Contradiction. ∎

**Corollary 21B [PROOF, given Theorems 20A and 21A].** In rows M = 2 the pairs sit at two nodes, so m ≥ 2. Theorem 21A covers m = 2 and Theorem 20A covers m ≥ 3. So no 12-stage method of order 9 with D(1) has M = 2.

*Reading as a referee.*
- Theorem 21A uses neither the top shapes nor Lemma 15.4, 16A, 16C. Theorem 15A enters only in Step 0.
- If z = 2 with b_1 = 0 were possible (against Fang's case table), then |Z′| = 1: case (b) is impossible by Step 3 (it needs two stages of Z′), and Step 2 closes case (a) provided D_4 vanishes on B, which is Lemma 15.1 as session 15 states it; my Lemma 21.0 does not cover that weight pattern.
- The weakest links of Corollary 21B are Theorem 19A and the chain behind Theorem 20A (Table T).
- 13-stage sanity: no known set has M = 2 or m = 2 with dim D_4 = 3, so nothing can be tested there; Lemmas 21.1–21.3 use dim D_4 = 3 at every step.

### 3.4 What the lemmas give for the other rows

- **M = 0, m = 2 [PROOF, given the flag].** T ⊂ Z. In case (b), b_2 = b_3 = b_4 = b_5 = 0, so z ≥ 4, W_4 = 0, and every weighted stage has stage order 4 with row orthogonal to τ_a and τ_b. In case (a), D_3 is spanned by two indicators of zero-weight stages.
- **M = 1, m = 2 [PROOF].** In case (b) the couple at the node other than γ consists of zero-weight stages, so z ≥ 2. Hence z = 0 and z = 1 fall under case (a) or m = 1.
- **A candidate strengthening [SKETCH].** Step 5's first move (Δ_2 = λρ forces ρA ∈ N_5 ∩ 𝒩) works whenever N_5 ∩ 𝒩 is spanned by one pair difference and rows on U; it should replace Steps 3–4 of Theorem 20A and of the single-pair case of Theorem 20B.

## 4. Computations to run

**Script W.** It checks the algebra of Lemmas 21.2 and 21.3, the elimination of Lemma 21.4, and the determinant of Step 5.

```python
import sympy as sp

a, b, a32, d, d5, a54 = sp.symbols('a b a32 d d5 a54')

# Part 1: Lemma 21.2 (stages 4, 5 outside supp tau)
c4, c5, W, q = sp.symbols('c4 c5 W q')
s = sp.solve([W*c4**2/2 + q*c4 - c5**2/2,
              W*c4**3/3 + q*c4**2 - c5**3/3], [W, q], dict=True)[0]
res = sp.factor((W*c4**4/4 + q*c4**3 - c5**4/4).subs(s))
print('Part 1 residual:', res)
assert sp.simplify(res + c5**2*(c5 - c4)**2/4) == 0
assert sp.simplify(s[W].subs(c5, c4) - 1) == 0
assert sp.simplify(s[q].subs(c5, c4)) == 0
assert sp.simplify(s[W].subs(c5, 0)) == 0 and sp.simplify(s[q].subs(c5, 0)) == 0
print('Part 1 OK')

# Part 2: Lemma 21.3, relations (R1)-(R4)
tau2 = -a**2/2
tau3 = a*a32 - b**2/2
kap_a = sp.Rational(2, 3)*a
kap_b = (a**2*a32 - b**3/3)/tau3
alpha = a32*tau2/tau3

def masses(X, tau, kap):
    A_, B_ = sp.symbols('A_ B_')
    sol = sp.solve([a*A_ + b*B_ - X**2/2 - tau,
                    a**2*A_ + b**2*B_ - X**3/3 - kap*tau], [A_, B_], dict=True)[0]
    return sp.cancel(sol[A_]), sp.cancel(sol[B_])

A2, B2 = masses(a, tau2, kap_a)
A3, B3 = masses(b, tau3, kap_b)
assert A2 == 0 and B2 == 0
assert sp.simplify(A3 - a32) == 0 and sp.simplify(B3) == 0

# pattern (a, b, b, b)
A4, B4 = masses(b, tau3 + d, kap_b)
tau4 = tau3 + d
k = sp.cancel(B4/d)
kp = sp.cancel((A4 - a32)/d)
assert d not in k.free_symbols and d not in kp.free_symbols
E4 = sp.cancel((A4*tau2 + B4*tau3 - alpha*tau4)/d)
assert sp.simplify(E4 - (kp*tau2 + k*tau3 - alpha)) == 0
zb = B4*tau3/(tau4*d)
A5, B5 = masses(b, tau3 + d5, kap_b)
tau5 = tau3 + d5
a52, a53 = A5, B5 - a54
R3 = a52*tau2 + a53*tau3 + a54*tau4 - alpha*tau5
assert sp.simplify(R3 - (d5*E4 + a54*d)) == 0
R4 = (a53*tau3 + a54*tau4 - zb*tau5*d5).subs(a54, 0)
assert sp.simplify(R4 - k*tau3*d5*(tau4 - tau5)/tau4) == 0
assert sp.simplify(k*b*(b - a)*tau3 - b**2*(3*a - 2*b)/6) == 0
E4deg = sp.simplify(E4.subs(b, 3*a/2) - (a*b**2/(4*tau3)).subs(b, 3*a/2))
assert E4deg == 0
print('Part 2a OK: pattern (a,b,b,b) forces row 5 = row 3 or row 4')

# pattern (a, b, a, a)
A4, B4 = masses(a, tau2 + d, kap_a)
tau4 = tau2 + d
E4p = sp.cancel((A4*tau2 + B4*tau3)/d)
assert d not in E4p.free_symbols
sol32 = sp.solve(sp.numer(sp.together(E4p)), a32)
print('row 3 in pattern (a,b,a,.): a32 =', sol32)
assert len(sol32) == 1 and sp.simplify(sol32[0] - b*(a - b)/a) == 0
K = sp.cancel(B4*tau3/d)
assert sp.simplify(K + a*tau3/(3*b*(b - a))) == 0
zb = K/tau4
A5, B5 = masses(a, tau2 + d5, kap_a)
tau5 = tau2 + d5
a53, a52 = B5, A5 - a54
R3 = a52*tau2 + a54*tau4 + a53*tau3
assert sp.simplify(R3 - (d5*E4p + a54*d)) == 0
R4 = a53*tau3 - zb*tau5*d5
assert sp.simplify(R4 - K*d5*(tau4 - tau5)/tau4) == 0
print('Part 2b OK: pattern (a,b,a,a) forces row 5 = row 2 or row 4')

# Part 3: Lemma 21.4, one nonzero node below a stage of order 4
c = sp.symbols('c')
assert sp.simplify((c**2/2)*(c**4/4) - (c**3/3)**2 - c**6/72) == 0
print('Part 3 OK')

# Part 4: Step 5, det(ev_0, ev_y, I_y, I_w) on cubics
y, w = sp.symbols('y w')
ev = lambda z: sp.Matrix([sp.Integer(1) if n == 0 else z**n for n in range(4)])
I = lambda z: sp.Matrix([(1 - z**(n + 1))/sp.Integer(n + 1) for n in range(4)])
det = sp.Matrix.hstack(ev(sp.Integer(0)), ev(y), I(y), I(w)).det()
quo = sp.cancel(det/(y*(w - y)**2*(1 - y)**2*(1 - w)*(y + y*w + 2*w)))
print('Part 4 quotient:', quo)
assert quo.is_number and quo != 0
print('Part 4 OK')
```

**Confirming outcome.** All parts print OK:
- Part 1: the residual is −c_5²(c_5 − c_4)²/4, which confirms Lemma 21.2.
- Part 2a, 2b: the identities R3 = δ′·E4 + a_54δ and R4 = kτ_3δ′(τ_4 − τ_5)/τ_4 (and their analogues) hold, k_b vanishes only at b = 3a/2 where E4 ≠ 0, and row 3 is a_32 = b(a − b)/a in pattern (a, b, a, ·). This confirms Lemma 21.3.
- Part 4: the quotient is a nonzero constant, which confirms the last line of Theorem 21A.

**Refuting outcomes.**
- A failed assertion in Part 1 reopens Lemma 21.2 and Step 1 of Theorem 21A.
- A failed assertion in Part 2 reopens Lemma 21.3, hence Steps 3–5.
- A failure in Part 4 reopens the case ε ≠ 0 of Step 5 and Step 5 of Theorem 20A.

**Still pending.** Scripts I, M, N, P, Q, R, S, T, U, V. For Corollary 21B the ones that matter are T (Table T, behind Theorem 20A) and V.


---

<!-- session 22, 2026-12-10 09:56, 16 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof.

- **Theorem 22A.** For m = 2 the "constant" alternative (a) of Lemma 21.1 never occurs, for any M. Stage 4 lies in T = supp τ, and τ_4 differs from τ at the stage of {2, 3} with the same node; if it did not, row 4 would equal row 2 or row 3. So m = 2 always means alternative (b): D_4 = span(τ_a, τ_b, τ²) ⊂ ℝ^T, with {2, 3, 4, 5} ⊂ T.
- **Consequences.** For M = 0, every m ≥ 2 has W_4 = 0 and z ≥ 4, so z ∈ {2, 3} forces m = 1. For M = 1, m = 2 forces z ≥ 2, so z ∈ {0, 1} forces m = 1. Step 2 of Theorem 21A is no longer needed.
- **Theorem 22C.** The row M = 1, m = 2, z = 2 with D(1) is empty except for two explicit leaves, (L1) and (L2) below.

**Notation.**
- Setting: 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no two equal rows (Lemma I). Flag: dim D_2, D_3, D_4 = 1, 2, 3, with D_3 → ℝ^{2,3} and D_4 → ℝ^{2,3,4} bijective.
- N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12 (dim 3).
- T = supp τ, U = its complement. For m = 2: a = c_2, b = c_3 (nodes), T_a, T_b, τ_a, τ_b as in session 21.
- Rows M = 1: S = weighted stages with τ ≠ 0, at node γ ∈ {a, b}; δ = the other node; B = weighted stages with τ = 0; n = number of distinct values of τ on S.
- ς_k = Σ_{i∈S} b_i τ_i^k e_i and σ = Σ_{i∈S} b_i e_i.
- Column identity (E″), for a cubic φ = Σ q_r t^{r−1}: Q_φ(j) := Σ_{i∈B, i>j} b_i φ(c_i) a_ij − b_j ∫_{c_j}^1 φ = Δ_φ(j) − φ(γ)(σA)(j), with Δ_φ = Σ_{r≥2} q_r Δ_r ∈ 𝒩.

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A; Lemma 14.1, Theorems 14A, 14B; Theorems 15A, 16A, 16E; 19A, 19B; 20A, 20B; Lemmas 21.0–21.5, Theorem 21A, Corollary 21B.

**Established this session.**
- **Session 21 [CHECKED]:** Lemmas 21.0–21.5 and Theorem 21A, Steps 0–5. No error.
- **Lemma 22.1 [PROOF, given dim D_3 = 2].** m = 2 and 4 ∈ T: τ_4 ≠ τ_r, where r ∈ {2, 3} has c_r = c_4.
- **Lemma 22.2 [PROOF, given the flag].** m = 2: 4 ∈ T.
- **Theorem 22A [PROOF, given the flag and Lemma I].** m = 2 implies alternative (b), hence all of Lemma 21.3.
- **Corollary 22B [PROOF].**
  - M = 0, m = 2: b_2 = … = b_5 = 0, z ≥ 4, W_4 = 0, and every weighted stage has stage order 4.
  - M = 1, m = 2: z ≥ 2.
  - With Theorem 14B and Theorem 20B(a), as stated: M = 0 with z ≤ 3, and M = 1 with z ≤ 1, have m = 1.
- **Lemma 22.3 [PROOF].** Rows M = 1: Σ_S b_i τ_i^k = 0 for k = 1..4. If n ≤ 4, every level set of τ on S has weight sum 0 and at least 2 stages. Also 2·dim W_4 ≤ |J| − 5 (Fang's Lemma 5, re-proved). So in M = 1, m = 2: n ≥ 2 gives z ∈ {2, 3}; n = 1 gives z ∈ {3, 4, 5}.
- **Lemma 22.4 [PROOF].** In alternative (b), a row ρ ∈ N_5 satisfies Σ_{T_X} ρ_i τ_i = Σ_{T_X} ρ_i τ_i² = 0 for X = a, b. If τ has exactly two values on T_X, the two level sums of ρ vanish.
- **Theorem 22C [PROOF, given Theorem 13A, Lemma I, Lemma 15.2].** M = 1, m = 2, z = 2 with D(1). Then S = T_γ, |S| ∈ {4, 5, 6}, and:
  - |S| = 6 is empty.
  - |S| = 5 with n = 2 (levels 2 + 3) is empty.
  - |S| = 4 (two pairs L_1, L_2 at node γ, opposite weights) with the six B-nodes pairwise distinct is empty.
  - Left: **(L1)** |S| = 4 and exactly two of the six B-stages share a node; **(L2)** |S| = 5 with five distinct τ-values (then Σ_S b_i ≠ 0).

**Dependencies not checked in this project.** Theorems 15A, 19A, 20A, 20B as stated; no script has been reported back. Theorems 22A and 22C use no statement of Fang: the cancellation Σ_S b_i τ_i = 0 is an order condition.

**Where 12 stages is used.**
- Theorem 22A: in dim D_4 = 3 (Lemma 22.2, through Lemma 21.2). Lemma 22.1 needs only dim D_3 = 2, which every known 13-stage set has; no data on a 13-stage set with m = 2 was given to me, so it is untested.
- Theorem 22C: in dim 𝒩 = 3, and in the count |U| = 10 − |S|.

**Agenda status.**
- R, A, B, C, D, E1: settled. D2: (α) open.
- E2 (rows M = 1):
  - m ≥ 3: reduced by Theorem 20B.
  - m = 2: alternative (a) gone; z = 2 down to leaves (L1), (L2); z = 3 (n ≥ 2) and z ∈ {3, 4, 5} (n = 1) open.
  - m = 1 (contains z = 0, 1, Fang's Theorem 4 row): untouched.
- E3 (M = 0, z ≥ 2): for every m ≥ 2 now W_4 = 0, z ≥ 4, stage order 4 on the weighted stages; z ∈ {2, 3} has m = 1. Open.
- F: unchanged. G: open.

**Plan (about 9 sessions left).**
- 23: E2, m = 2 remainder (L1, L2, z = 3, n = 1); stop after one session and record what is left.
- 24: E2, m = 1.
- 25: E3, m ≥ 2 (uniform now: T ⊂ Z, stage order 4 on J).
- 26: E3, m = 1.
- 27: D2 as an explicit system.
- 28: F.
- 29: G, complete draft.
- 30–31: buffer and G final.

**Where session 23 should start.**
1. (L1). Let j′ < j be the two B-stages sharing a node and ε = e_j − e_{j′}. Step A of Theorem 22C gives N_5 ⊂ span(ρ_1, ρ_2, ε), where ρ_v is the difference of the pair L_v. Run Steps B–D with ε added: Δ_2 ∈ N_6 is nonzero at the top weighted stage with node ≠ 1, so that stage is max S or j. The aggregated five-node rule on B is exact to degree 8.
2. (L2). If the U-nodes are distinct and differ from γ, then N_5 ⊂ span(ς_1, ς_2). Both vanish at no more than one stage of S, so γ ≠ 1 and 12 ∈ B. Decide between N_5 = ℝς_1 (then ς_1 A = 0 by tops, and Step D's comparison of Δ_2 = λς_1 at the two top stages of S applies) and N_5 = span(ς_1, ς_2).
3. z = 3 with n ≥ 2: the third zero weight is b_1, a T-stage at either node, or a U-stage. Lemma 22.4 still gives ρ = 0 on a two-level T_δ.

```json
{"session": 22, "item": "E2", "verdict": "Session 21 re-derived, no error. New: Theorem 22A, for m=2 (any M, given dim D_4 = 3 and no equal rows) the alternative 'tau constant on each node group' never occurs: stage 4 is in supp tau and tau_4 differs from tau at its same-node partner among stages 2,3, else row 4 equals row 2 or 3; so m=2 always gives D_4 = span(tau_a, tau_b, tau^2) on supp tau with stages 2-5 in supp tau. Consequences: M=0 with m>=2 has W_4=0 and z>=4 (z=2,3 force m=1); M=1 with m=2 has z>=2 (z=0,1 force m=1). Theorem 22C: row M=1, m=2, z=2 with D(1) is empty except two leaves (|S|=4 with two tau=0 weighted stages sharing a node; |S|=5 with five distinct tau-values). Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 empty under D(1) (E1 settled); rows M=1: m>=3 reduced (20B), m=2 case (a) empty (22A), z=2 reduced to two leaves (22C), z>=3 open, m=1 untouched; M=0, z>=2: m>=2 has W_4=0 and z>=4, open", "F": "in progress: unchanged", "G": "open"},
 "next": "E2 (m = 2 leaves L1, L2 and z = 3; then m = 1)", "all_settled": false}
```

## 2. Check of the previous session

**Lemma 21.1 [CHECKED].** τ and cτ are independent in D_3, so D_3 = span(τ_a, τ_b). Rank 2 on {2, 3} gives τ_3 ≠ 0 and c_3 ≠ c_2. τ² ∈ D_4 lies in D_3 (alternative (a)) or completes it (alternative (b)).

**Lemma 21.2 [CHECKED].** I recomputed the elimination: p = 3X² − 2X³, q = X³ − X², residual −X²(X − 1)²/4. The two roots give row 5 = row 1 and row 5 = row 4.

**Lemma 21.3 [CHECKED].**
- The determinant on stages 2, 3, 4 is τ_2 τ_3 τ_4 (τ_4 − τ_partner).
- The argument for 5 ∈ T uses b = 2c_5/3 = 3c_5/4.
- (R1)–(R4): I re-derived k_a = −a/(3b(b − a)) and k′_a = (2a/3 − b)/(a(a − b)).
- In pattern (a, b, a, ·), with a = 1, I recomputed τ_3 = b(2 − 3b)/2 and a_32 = b(1 − b). This agrees with the by-product.

**Lemmas 21.0, 21.4, 21.5 [CHECKED].**

**Theorem 21A [CHECKED], Steps 0–5.**
- Step 4: w′ is supported on {z_1, z_2}, and c∘w′ ∈ E_5 separates them because γ_1 ≠ 1. Then ρ(p) = 0 follows from ρ(z_2) = ρ(12) = 0. Six U-stages against P_5 give the claim.
- Step 5: Δ_2(w_1) = b_{w_1}(1 − c_{w_1})²/2 under D(1). The case ε = 0 ends with R_1(i_1) = 0.
- In the case ε ≠ 0, I did not recompute the 4 × 4 determinant; it is Script W, Part 4.

**Two remarks (no error).**
- Step 2 of Theorem 21A (alternative (a)) is superseded by Theorem 22A below, which removes it for every M without Lemma 21.4 or Fang's distinct-node statement.
- Lemma 21.3's remark "τ_4 differs from the τ of its partner" holds without assuming (b). That observation is Lemma 22.1, and it is what closes (a).

## 3. Work

### 3.1 Alternative (a) never occurs

Assume the flag, Lemma I and m = 2. By Lemma 21.1, a ≠ b are nonzero, D_3 = span(τ_a, τ_b), and d_3 = Ac² − c³/3 = κ_a τ_a + κ_b τ_b.

**Lemma 22.1 [PROOF; needs only D_3 = span(τ_a, τ_b) and Lemma I].** Let 4 ∈ T and let r ∈ {2, 3} be the stage with c_r = c_4. Then τ_4 ≠ τ_r.

*Proof.* Suppose τ_4 = τ_r. Then d_3(4) = κ τ_4 = κ τ_r = d_3(r) with the same κ, since the node is the same. So (Ac)_4 = (Ac)_r and (Ac²)_4 = (Ac²)_r. Row 4 has entries a_41, a_42, a_43 and (Ac^k)_4 = a_42 a^k + a_43 b^k.
- r = 3: (Ac^k)_3 = a_32 a^k. So a_42 a + a_43 b = a_32 a and a_42 a² + a_43 b² = a_32 a². Subtracting a times the first gives a_43 b(b − a) = 0. Hence a_43 = 0, a_42 = a_32, and a_41 = a_31 because c_4 = c_3. Row 4 = row 3.
- r = 2: (Ac^k)_2 = 0. So a_42 a + a_43 b = 0 and a_42 a² + a_43 b² = 0, which gives a_42 = a_43 = 0 and a_41 = a = a_21. Row 4 = row 2.

Both contradict Lemma I. ∎

**Lemma 22.2 [PROOF, given the flag].** 4 ∈ T.

*Proof.* Suppose 4 ∉ T.

1. D_3 vanishes at stage 4. An element of D_4 that vanishes at stage 4 lies in D_3: subtract the element of D_3 with the same values at stages 2, 3; the difference vanishes at 2, 3, 4, so it is 0. Now τ²(4) = 0, so τ² ∈ D_3. Hence τ is constant on T_a and on T_b, and D_3 = span(1_a, 1_b), the indicators of T_a, T_b.
2. Let w ∈ D_4 with w(2) = w(3) = 0, w(4) = 1, and W = w(5). Comparing values at stages 2, 3, 4 (stage 4 ∉ T) gives A1_a = a_32 1_b + a_42 w and A1_b = a_43 w.
3. Stage 4: τ_4 = d_3(4) = 0 gives a_42 a + a_43 b = c_4²/2 and a_42 a² + a_43 b² = c_4³/3. If c_4 = 0 then a_42 = a_43 = 0 and row 4 = row 1. So c_4 ≠ 0.
4. By Lemma 21.2, 5 ∈ T. Let r ∈ {2, 3} have c_r = c_5, and put θ = 1 if r = 3, θ = 0 if r = 2. Step 2 at stage 5 gives a_52 = θ a_32 + W a_42 and a_53 = W a_43.
5. By step 1, τ_5 = τ_r and d_3(5) = d_3(r), so (Ac^k)_5 = (Ac^k)_r = θ a_32 a^k for k = 1, 2. With step 3:
   - k = 1: W c_4²/2 + a_54 c_4 = 0;
   - k = 2: W c_4³/3 + a_54 c_4² = 0.
   
   Dividing by c_4 and c_4² and subtracting: W c_4/6 = 0. So W = 0 and a_54 = 0.
6. Then a_52 = θ a_32, a_53 = a_54 = 0 and c_5 = c_r, so row 5 = row r. This contradicts Lemma I. ∎

**Theorem 22A [PROOF, given the flag and Lemma I].** If m = 2, then τ is not constant on the node group of stage 4. So alternative (b) of Lemma 21.1 holds:
- D_4 = span(τ_a, τ_b, τ²) ⊂ ℝ^T;
- {2, 3, 4, 5} ⊂ T with node pattern (a, b, b, a) or (a, b, a, b), and two different τ-values in each same-node couple;
- every stage of U has stage order 4 and its row annihilates τ_a and τ_b.

*Proof.* By Lemma 22.2, 4 ∈ T. By Lemma 22.1, τ_4 ≠ τ_r, so (a) fails. Lemma 21.1 gives (b), and Lemma 21.3 gives the rest. ∎

*Referee notes.*
- The proof uses dim D_4 = 3 in step 1 of Lemma 22.2, in the existence of w, and inside Lemma 21.2. It uses dim D_3 = 2 everywhere.
- No order condition beyond the flag is used, and no weight. So the statement is about rows 2–5 only.
- Lemma 14.4's unproved exception ("c_3 = c_4 = 0") is covered: c_3 ≠ 0 by Lemma I.

### 3.2 Consequences for the case table

**Corollary 22B [PROOF].** Assume D(1), so the flag holds (Theorem 13A).

- **(i) M = 0, m = 2.** T ⊂ Z, so b_2 = b_3 = b_4 = b_5 = 0 and z ≥ 4. D_4 lives on T, so W_4 = 0. Every weighted stage lies in U and has stage order 4. This sharpens Corollary 13D for m = 2, which gave z ≥ 3 and dim W_4 ≤ 1.
- **(ii) M = 0, any m ≥ 2.** With Lemma 20.1 and Theorem 14B for m ≥ 3 (as stated): W_4 = 0 and z ≥ 4. So the rows M = 0, z = 2 and M = 0, z = 3 have m = 1, with τ supported on zero-weight stages at node c_2.
- **(iii) M = 1, m = 2.** The T-stages at the node δ ≠ γ are zero-weight stages. The couple of {2, 3, 4, 5} at node δ consists of two of them, so z ≥ 2. With Theorem 20B(a) (m ≥ 3 has z ≥ 2, as stated): the rows M = 1 with z = 0 or z = 1 have m = 1.
- **(iv) M = 2.** Step 2 of Theorem 21A is covered by Theorem 22A.

### 3.3 Tools for the rows M = 1

Rows M = 1: S ≠ ∅ at one node γ. For a defect v of degree ≤ 8, Σ_i b_i v_i = 0.

**Lemma 22.3 [PROOF].**

(a) τ^k is a defect of degree 2k, so Σ_S b_i τ_i^k = 0 for k = 1, …, 4. Let t_1, …, t_n be the distinct values of τ on S and β_v the weight sums of the level sets. Then Σ_v β_v t_v^k = 0 for k = 1..4. If n ≤ 4, the Vandermonde matrix gives every β_v = 0, so every level set has at least two stages and σ has sum 0.

(b) For v ∈ E_{8−2k}, τ^k∘v is a defect of degree ≤ 8. So ς_1 ∈ N_6 and ς_2 ∈ N_4.

(c) The form ⟨u, v⟩ = Σ_J b_i u_i v_i on ℝ^J is nondegenerate. It is positive definite on P_4(c)|_J, which has dimension 5 because there are at least five weighted nodes. W_4 is orthogonal to P_4(c)|_J and isotropic (products of two elements of D_4 are defects of degree 8). So W_4 is an isotropic subspace of the (|J| − 5)-dimensional orthogonal complement, on which the form is nondegenerate. Hence 2·dim W_4 ≤ |J| − 5.

(d) In M = 1, m = 2: W_4 = span(τ|_S, τ²|_S), of dimension 2 if n ≥ 2 and 1 if n = 1.
- n ≥ 2: |J| ≥ 9, so z ≤ 3; with Corollary 22B(iii), z ∈ {2, 3}.
- n = 1: the couple at node γ has two τ-values, so one of its stages has zero weight. Hence z ≥ 3, and |J| ≥ 7 gives z ≤ 5. ∎

**Lemma 22.4 [PROOF].** In alternative (b), E_5 contains τ_a, τ_b, τ_a² = τ_a∘τ and τ_b². So a row ρ ∈ N_5 has Σ_{T_X} ρ_i τ_i = Σ_{T_X} ρ_i τ_i² = 0 for X = a, b. If τ takes exactly two values t ≠ t′ on T_X, with level sums r, r′ of ρ, then tr + t′r′ = t²r + t′²r′ = 0, so r = r′ = 0. In particular, if T_X is a couple, ρ vanishes on it. ∎

**Identity (E″) [PROOF].** For a cubic φ = Σ_{r=1}^4 q_r t^{r−1}, D(1) gives Σ_r q_r Δ_r(j) = Σ_i b_i φ(c_i) a_ij − b_j ∫_{c_j}^1 φ, with Δ_1 = 0. The weighted stages are S (node γ) and B, so

Q_φ(j) = Δ_φ(j) − φ(γ)(σA)(j) for every column j.

**Fact F [PROOF].** On P_3^0 (cubics vanishing at 1), with basis (t − 1)^k, k = 1, 2, 3, and X = x − 1, Y = y − 1, the functionals ev_x, I_x, I_y (I_z = ∫_z^1) have determinant −X⁴Y²(X − Y)²/24. So for x ≠ 1, y ≠ 1, x ≠ y, I_y ∉ span(ev_1, ev_x, I_x) on cubics. This is the determinant of Theorem 15A, recomputed; Script X, Part 3.

**Top identity [PROOF].** With D(1), Δ_r(i) = Σ_{l>i} b_l (c_l^{r−1} − 1) a_li + b_i G_r(c_i), where G_2(x) = (1 − x)²/2. At the largest weighted stage w_1 with node ≠ 1, Δ_2(w_1) = b_{w_1}(1 − c_{w_1})²/2 ≠ 0.

### 3.4 The row M = 1, m = 2, z = 2

**Theorem 22C [PROOF, given Theorem 13A (dim 𝒩 = 3), Lemma I, b_12 ≠ 0, Lemma 15.2].** Let a 12-stage method of order 9 with D(1) have M = 1, m = 2 and z = 2. Then it is in leaf (L1) or leaf (L2) of the STATE.

*Step 0 (layout).*
- By Theorem 22A and Corollary 22B(iii), Z = {ζ_1, ζ_2} is the couple at node δ, with τ-values t′_1 ≠ t′_2. So b_1 ≠ 0, T_δ = Z, S = T_γ, and the couple {g_1, g_2} at node γ lies in S with τ_{g_1} ≠ τ_{g_2}. So n ≥ 2.
- {2, 3, 4, 5} = Z ∪ {g_1, g_2}, and the other S-stages are ≥ 6.
- U = {1} ∪ B* = B, all weighted with τ = 0, and |B| = 10 − |S|.
- The weighted nodes are γ and the nodes of B, and at least five are needed. So |B| ≥ 4 and |S| ≤ 6.
- By Lemma 22.3(a), n ≤ 4 forces level sets of size ≥ 2. So |S| = 4 means two pairs; |S| = 5 means levels 2 + 3 or n = 5; and |S| ≥ 4.

*Step 1 (|S| = 6 is empty).* |B| = 4, so there are at most five weighted nodes: exactly five, namely 0 (stage 1), γ and three more. A five-node rule exact to degree 8 with node 0 has node polynomial t·D(t), so no weighted node equals 1. But stage 12 is weighted with c_12 = 1.

*Step A (N_5 when |B| ≤ 6 and Σ_S b_i = 0).* Let ρ ∈ N_5.
- By Lemma 22.4, ρ(ζ_1) = ρ(ζ_2) = 0.
- If n = 2, the two level sums of ρ on S vanish, so the T-part of ρ has zero node sums.
- Then Σ_U ρ_i c_i^k = 0 for k ≤ 5. If the nodes of U are pairwise distinct (at most six stages), ρ vanishes on U.

So in that situation every row of N_5 is supported on S, with zero level sums.

*Step 2 (|S| = 5, levels 2 + 3, is empty).*
- Σ_S b_i = 0, so the five stages of B carry a rule exact to degree 8. Their nodes are distinct, and since stage 1 is one of them, they are 0 and the roots of D.
- So no B-stage has node 1, stage 12 ∈ S, and γ = 1.
- By Step A, Δ_2 ∈ N_6 ⊂ N_5 is supported on S.
- The top identity makes Δ_2 nonzero at w_1, which is a B-stage because S sits at node 1. Contradiction.

*Step 3 (|S| = 4 with distinct B-nodes is empty).* Now S = L_1 ∪ L_2 with L_v = {i_v′ < i_v}, τ = t_v on L_v, t_1 ≠ t_2, weights b_{i_v} = −b_{i_v′} = B_v. One stage of each L_v is in the couple, so i_v′ ≤ 5 < i_v; label i_1 < i_2. Put ρ_v = e_{i_v} − e_{i_v′} and 𝒫 = span(ρ_1, ρ_2). B has six stages; assume their nodes are pairwise distinct.

- *ρ_1, ρ_2 ∈ N_4.* ς_1 = B_1 t_1 ρ_1 + B_2 t_2 ρ_2 ∈ N_6 and ς_2 = B_1 t_1² ρ_1 + B_2 t_2² ρ_2 ∈ N_4, with t_1 ≠ t_2.
- *N_5 ⊂ 𝒫* by Step A.
- *γ ≠ 1 and 12 ∈ B.* Δ_2 ∈ N_5 is supported on S and nonzero at w_1, so w_1 ∈ S and γ ≠ 1. Hence ρ_1, ρ_2 ∈ 𝒩.

*Step B (N_5 ≠ 𝒫).* Suppose N_5 = 𝒫.
- R_v = ρ_v A lies in N_4 and vanishes at stage 12, so R_v ∈ 𝒩.
- R_1 ≠ 0 (Lemma I) and R_1 vanishes at all stages ≥ i_1, so R_1 ∉ 𝒫. Since dim 𝒩 = 3, 𝒩 = span(ρ_1, ρ_2, R_1).
- σA = B_1 R_1 + B_2 R_2 ∈ 𝒩, so by (E″), Q_φ ∈ 𝒩 for every cubic φ. On the B-columns, Q_φ(j) = ℓ(φ) R_1(j) with ℓ a linear functional on cubics.
- Let Φ_0 = ker ℓ, of dimension ≥ 3; then Q_φ(j) = 0 for φ ∈ Φ_0 and j ∈ B.
- Let j* > j** be the two highest stages of B* ∖ {12}, with nodes x, y. Then x, y, 1 are distinct, and the only B-stage above j* is 12.
- F_1 = b_12 a_{12,j*} ev_1 − b_{j*} I_x and F_2 = b_12 a_{12,j**} ev_1 + b_{j*} a_{j*,j**} ev_x − b_{j**} I_y both vanish on Φ_0.
- F_1 ≠ 0, so Φ_0 = ker F_1 and F_2 = λF_1. That puts I_y in span(ev_1, ev_x, I_x), against Fact F.

*Step C (a dead row).* N_6 ⊂ N_5 ⊊ 𝒫 and N_6 contains the nonzero rows Δ_2 and ς_1. So N_5 = N_6 = ℝς_1 and Δ_2 = λς_1 with λ ≠ 0. The row G = ς_1 A lies in N_5 = ℝς_1 and vanishes at i_2, where ς_1 does not. So ς_1 A = 0.

*Step D (contradiction).*
- Δ_2 = λς_1 is nonzero exactly on S, so w_1 = i_2. Every weighted stage above i_2 has node 1, and by distinctness that is stage 12 only. So i_2 = 11.
- For a column j with i_1 ≤ j ≤ 10, (ς_1 A)(j) = B_2 t_2 a_{11,j}, because the other three carriers are ≤ i_1 ≤ j. So a_{11,j} = 0.
- Let j* be the highest stage of B* ∖ {12}. If j* > i_1, the weighted stages above j* are 11 (with a_{11,j*} = 0) and 12 (node 1). The top identity then gives Δ_2(j*) = b_{j*}(1 − x)²/2 ≠ 0, but Δ_2 vanishes off S. So j* < i_1, that is, i_1 = 10.
- Stage 10: Δ_2(10) = b_11(γ − 1)a_{11,10} + B_1(1 − γ)²/2 = B_1(1 − γ)²/2. Stage 11: Δ_2(11) = B_2(1 − γ)²/2.
- Δ_2 = λς_1 reads λB_1 t_1 = B_1(1 − γ)²/2 and λB_2 t_2 = B_2(1 − γ)²/2. Hence t_1 = t_2, a contradiction. ∎

*What is left for z = 2.*
- **(L1)** |S| = 4 and two B-stages j′ < j share a node. The aggregated five-node rule on B is exact to degree 8, and Step A gives N_5 ⊂ 𝒫 ⊕ ℝ(e_j − e_{j′}).
- **(L2)** |S| = 5, n = 5. Then b_i ∝ 1/(τ_i ∏_{j≠i}(τ_i − τ_j)) on S, and Σ_S b_i ∝ 1/∏τ_i ≠ 0. B has five stages, and the weighted nodes are γ and at most five more.

*Referee notes.*
- Step B is the mechanism of Theorem 15A with both pairs at one node. It needs N_5 = 𝒫 only to put R_1, R_2 in 𝒩.
- Step D is new: a dead ς_1 with Δ_2 ∝ ς_1 forces equal τ on the two top carriers. It applies whenever Δ_2 = λ·Σ_S b_i τ_i e_i, ς_1 A = 0 and the two top S-stages are adjacent below the node-1 stages; (L2) and z = 3 should try it first.
- 13-stage sanity: no known 13-stage set has M = 1, so nothing can be tested. The proof uses dim 𝒩 = 3 in Step B; with dim 𝒩 = 4 only a 2-dimensional Φ_0 results and Fact F does not apply.

## 4. Computations to run

**Script X.** It checks the row algebra of Lemmas 22.1 and 22.2, the determinant of Fact F, the formulas of the top identity, and the weight sum in leaf (L2).

```python
import sympy as sp

a, b, e, p, r, W, a54, c4, x, y, t = sp.symbols('a b e p r W a54 c4 x y t')

# rows 2 and 3:  a = c_2, b = c_3, e = a_32
tau2 = -a**2/2
tau3 = a*e - b**2/2
d3_2 = -a**3/3
d3_3 = a**2*e - b**3/3

# Part 1: Lemma 22.1.  Stage 4 with the node and the tau of stage r.
# r = 3
s = sp.solve([p*a + r*b - b**2/2 - tau3,
              p*a**2 + r*b**2 - b**3/3 - d3_3], [p, r], dict=True)
assert len(s) == 1
assert sp.simplify(s[0][p] - e) == 0 and sp.simplify(s[0][r]) == 0
# r = 2
s = sp.solve([p*a + r*b - a**2/2 - tau2,
              p*a**2 + r*b**2 - a**3/3 - d3_2], [p, r], dict=True)
assert len(s) == 1
assert sp.simplify(s[0][p]) == 0 and sp.simplify(s[0][r]) == 0
print('Part 1 OK: tau_4 = tau_r forces row 4 = row r')

# Part 2: Lemma 22.2.  Stage 4 outside T (p = a_42, r = a_43), stage 5 in T.
s4 = sp.solve([p*a + r*b - c4**2/2,
               p*a**2 + r*b**2 - c4**3/3], [p, r], dict=True)[0]
for theta in (1, 0):          # theta = 1: c_5 = c_3 ; theta = 0: c_5 = c_2
    a52 = theta*e + p*W
    a53 = r*W
    eq1 = (a52*a + a53*b + a54*c4 - theta*e*a).subs(s4)
    eq2 = (a52*a**2 + a53*b**2 + a54*c4**2 - theta*e*a**2).subs(s4)
    assert sp.simplify(eq1 - (W*c4**2/2 + a54*c4)) == 0
    assert sp.simplify(eq2 - (W*c4**3/3 + a54*c4**2)) == 0
    s5 = sp.solve([eq1, eq2], [W, a54], dict=True)
    assert len(s5) == 1
    assert sp.simplify(s5[0][W]) == 0 and sp.simplify(s5[0][a54]) == 0
print('Part 2 OK: 4 outside T and 5 in T force row 5 = row r')

# Part 3: Fact F.  det(ev_x, I_x, I_y) on cubics vanishing at 1.
basis = [(t - 1), (t - 1)**2, (t - 1)**3]
ev = lambda z: [f.subs(t, z) for f in basis]
I = lambda z: [sp.integrate(f, (t, z, 1)) for f in basis]
det = sp.Matrix([ev(x), I(x), I(y)]).det()
quo = sp.cancel(det/((x - 1)**4*(y - 1)**2*(x - y)**2))
print('Part 3 quotient:', quo)
assert quo.is_number and quo != 0
print('Part 3 OK')

# Part 4: top identity, G_2 and G_3
G2 = (1 - x) - (1 - x**2)/2
G3 = (1 - x) - (1 - x**3)/3
assert sp.simplify(G2 - (1 - x)**2/2) == 0
assert sp.simplify(G3 - (1 - x)**2*(2 + x)/3) == 0
print('Part 4 OK')

# Part 5: leaf (L2).  Five distinct tau-values: the weight sum on S is not zero.
ts = sp.symbols('t1:6')
bs = [1/(ti*sp.prod([ti - tj for tj in ts if tj != ti])) for ti in ts]
for k in range(1, 5):
    assert sp.simplify(sum(bi*ti**k for bi, ti in zip(bs, ts))) == 0
tot = sp.simplify(sum(bs)*sp.prod(ts))
print('Part 5: (sum of weights) * (product of tau) =', tot)
assert tot.is_number and tot != 0
print('Part 5 OK')
```

**Confirming outcome.** All five parts print OK.
- Part 1: both solves are unique, with (a_42, a_43) = (a_32, 0) and (0, 0). This confirms Lemma 22.1.
- Part 2: the two stage-5 equations reduce to W c_4²/2 + a_54 c_4 and W c_4³/3 + a_54 c_4², with the unique solution W = a_54 = 0. This confirms Lemma 22.2, hence Theorem 22A.
- Part 3: the quotient is the constant −1/24, which confirms Fact F (Step B of Theorem 22C).
- Part 5: the product is 1, which confirms Σ_S b_i ≠ 0 in leaf (L2).

**Refuting outcomes.**
- A failed assertion in Part 1 or Part 2 reopens alternative (a) for m = 2, and with it Corollary 22B and Step 0 of Theorem 22C. Theorem 21A would then again need its own Step 2.
- A failure in Part 3 reopens Step B of Theorem 22C, and also Theorem 15A, which uses the same determinant.

**Still pending.** Scripts I, M, N, P, Q, R, S, T, U, V, W. For the rows M = 2 the ones that matter are T and W.


---

<!-- session 23, 2026-12-10 10:08, 12 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. The row M = 1, m = 2 with D(1) is now empty except for two explicit leaves:

- **(L2)** z = 2, |S| = 5 with five distinct τ-values. It is not closed, but it is now rigid (Proposition 23C).
- **(K)** "one cancelling pair": τ takes a single value on S and |S| = 2, with z ∈ {3, 4, 5}. Untouched.

Session 22's leaf (L1), all of z = 3 with n ≥ 2, and all of n = 1 with |S| ≥ 3 are empty. Each closure ends in an arithmetic fact about the Radau quartic (Fact N), proved by a sign table and to be certified by Script Y.

**Notation** (session 22's, plus):
- Setting: 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows. Flag dim D_2, D_3, D_4 = 1, 2, 3; 𝒩 = rows of N_4 vanishing at stage 12 (dim 3).
- m = 2, alternative (b) (Theorem 22A): T = supp τ = T_γ ∪ T_δ, U its complement; D_4 = span(τ_γ, τ_δ, τ²).
- Rows M = 1: S = weighted stages with τ ≠ 0 (node γ); B = weighted stages with τ = 0; n = number of τ-values on S; σ = Σ_S b_i e_i, ς_k = Σ_S b_i τ_i^k e_i.
- V = weighted stages with node ≠ 1; w_1 = max V. G_r(x) = (1 − x) − (1 − x^r)/r, so G_2 = (1 − x)²/2, G_3 = (1 − x)²(2 + x)/3, G_4 = (1 − x)²(3 + 2x + x²)/4.
- ξ_1 < … < ξ_4 are the roots of D. 𝒮_0 = rows supported on S with zero sum.
- "Top identity": Δ_r(k) = Σ_{l>k} b_l (c_l^{r−1} − 1) a_lk + b_k G_r(c_k).

**Established before** (unchanged): Theorem D; configuration (α); Theorems 8E, 9B; sessions 10–12; Theorem 13A (re-proved in session 17); Lemma 14.1, Theorems 14A, 14B; 15A, 16A, 16E; 19A, 19B; 20A, 20B; 21A; 22A, 22C.

**Established this session.**
- **Session 22 [CHECKED]:** Lemmas 22.1–22.4, Theorem 22A, Corollary 22B, Theorem 22C Steps 0–3 and A–D, Fact F. No error.
- **Lemma 23.0 (Radau lock) [PROOF].** With D(1) at 12 stages:
  - if b_1 ≠ 0, there are at least six distinct weighted nodes;
  - if exactly five, then b_1 = 0 and they are {1} ∪ {1 − ξ_i};
  - a set of weighted stages that carries the whole quadrature (degree 8) on exactly five nodes including 0 has nodes {0, ξ_1, …, ξ_4} and no stage at node 1.
- **Lemma 23.1 (second node) [PROOF; any s].** Let x = c_{w_1}, let k_1 be the largest stage of V with node ≠ x, and y = c_{k_1}. If Δ_2(k_1) = Δ_3(k_1) = 0, then 3(1 − x) = 2(1 − y) and Δ_4(k_1) = b_{k_1}(1 − y)⁴/36 ≠ 0.
- **Fact N [PROOF by a sign table; Script Y certifies].** No x ≠ y in {0, ξ_1, …, ξ_4} satisfy 3(1 − x) = 2(1 − y). No two roots of D satisfy ξ′ = 3ξ/2.
- **Lemma 23.2 [PROOF].** If k ∈ V, every weighted l > k has node 1 or lies in a set S′ at one node, and Σ_{S′} b_l a_lk = 0, then Δ_2(k) = b_k G_2(c_k) ≠ 0.
- **Theorem 23A [PROOF, given Fact N].** Leaf (L1) is empty.
- **Theorem 23B [PROOF, given Fact N, Theorem 13A].** M = 1, m = 2, z = 3, n ≥ 2 is empty, for every position of the third zero weight.
- **Proposition 23C [PROOF].** Leaf (L2) has:
  - six distinct weighted nodes, γ ≠ 1, 12 ∈ B, and stages 10 and 11 in S;
  - N_5 = span(ς_1, ς_2) and 𝒩 = span(ς_1, ς_2, Δ_4);
  - the highest B-stage below 12 at node (3γ − 1)/2;
  - ς_1 A = 0 on every B-column.
- **Theorem 23D [PROOF, given Fact N, Theorem 13A].** M = 1, m = 2, n = 1: empty unless |S| = 2. That is, z = 3 with |S| ∈ {3, 4} and z = 4 with |S| = 3 are empty.

**Dependencies not checked in this project.** Theorems 13A, 15A, 19A, 20A, 20B as stated; no script has been reported back. This session uses no statement of Fang.

**Where 12 stages is used.**
- In dim 𝒩 = 3, for the reused Step B of Theorem 22C.
- In the counts |J| = 12 − z.
- Lemmas 23.0, 23.1, 23.2 hold for any s with c_s = 1; they exclude nothing at 13 stages on their own. In the known 13-stage sets Δ_2 is spread or sits on node-sharing stages, so the hypothesis of 23.1 is not expected to hold there. No data was given to test it.

**Agenda status.**
- R, A, B, C, D, E1: settled. D2: (α) open.
- E2 (rows M = 1):
  - m = 2: open only in leaves (L2) and (K).
  - m ≥ 3: as reduced by Theorem 20B.
  - m = 1 (contains z = 0, 1): untouched.
- E3: for m ≥ 2, W_4 = 0 and z ≥ 4 (session 22); open.
- F: unchanged. G: open.

**Plan (about 9 sessions after this one).**
- 24: E2, m = 1.
- 25: E3, m ≥ 2.
- 26: E3, m = 1.
- 27: D2 as an explicit system.
- 28: F.
- 29: G draft.
- 30: the "single cancelling pair" leaves together: (K), Theorem 20B's leftover, and (L2).
- 31–32: buffer and G final.

**Where session 24 should start.** Rows M = 1 with m = 1: τ lives on one node a = c_2.
1. Rebuild the flag for m = 1: D_3 = span(τ, w_3) with cτ = aτ; stage 3 is either in T at node a or outside T.
2. Try the three tools of this session first:
   - the Radau lock, whenever the weights on S sum to zero;
   - Lemma 23.1 at the two top weighted nodes;
   - Lemma 23.2 for a dead row proportional to b.
3. For z = 0 (Fang's Theorem 4): S = T. If n ≤ 4, then Σ_S b = 0 and the other weighted stages carry the quadrature.

```json
{"session": 23, "item": "E2", "verdict": "Session 22 re-derived, no error. New tools: Radau lock (with D(1), b_1 != 0 forces >= 6 distinct weighted nodes; a full degree-8 rule on five nodes including 0 has no node 1), second-node lemma (if Delta_2, Delta_3 vanish at the highest weighted stage k_1 whose node y differs from 1 and from the node x of the top one, then 3(1-x) = 2(1-y) and Delta_4(k_1) != 0), and an arithmetic fact on the Radau quartic (no two of 0, xi_1..xi_4 are so related; sign-table proof, script given). Results for row M=1, m=2 with D(1): leaf (L1) empty; z=3 with n>=2 empty; n=1 empty unless S is a single cancelling pair. Left: (L2) z=2 with five distinct tau-values, now rigid (six weighted nodes, stages 10,11 in S, N_5 = span(b tau, b tau^2), second node (3 gamma - 1)/2), and (K) one cancelling pair with z = 3,4,5. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 empty under D(1); rows M=1: m=2 empty except leaves (L2) and (K), m>=3 reduced (20B), m=1 untouched; M=0, z>=2: m>=2 has W_4=0 and z>=4, open", "F": "in progress: unchanged", "G": "open"},
 "next": "E2 (m = 1)", "all_settled": false}
```

## 2. Check of the previous session

**Lemma 22.1 [CHECKED].** With D_3 = span(τ_a, τ_b), equal node and equal τ at stages 4 and r give (Ac^k)_4 = (Ac^k)_r for k = 1, 2.
- r = 3: a_43 b(b − a) = 0, so row 4 = row 3.
- r = 2: a_42 = a_43 = 0, so row 4 = row 2.

**Lemma 22.2 [CHECKED].** If 4 ∉ T, then τ² ∈ D_3 by the bijection D_4 → ℝ^{2,3,4}, so τ is constant on T_a and T_b. Comparing values at stages 2, 3, 4 gives A1_a = a_32 1_b + a_42 w and A1_b = a_43 w. At stage 5 the two equations are W c_4²/2 + a_54 c_4 = 0 and W c_4³/3 + a_54 c_4² = 0, hence W = a_54 = 0 and row 5 = row r. Correct.

**Theorem 22A, Corollary 22B [CHECKED].**

**Lemmas 22.3, 22.4 [CHECKED].** This includes the isotropy count 2·dim W_4 ≤ |J| − 5.

**Theorem 22C [CHECKED], all steps.**
- Fact F: I recomputed the 3 × 3 determinant; it is −X⁴Y²(X − Y)²/24.
- Step B: F_1 ≠ 0 because I_x is not a multiple of ev_1 on cubics.
- Step D: the three carriers other than stage 11 are ≤ i_1, so a_{11,j} = 0 for i_1 ≤ j ≤ 10; the comparison at stages 10 and 11 gives t_1 = t_2.

**Remarks (no error).**
- Steps 1 and 2 of Theorem 22C are instances of Lemma 23.0 below.
- In leaf (L2), session 22 left open whether the weighted nodes are distinct. They are (Proposition 23C(a)), so its conditional remark "if the U-nodes are distinct and differ from γ" always applies.

## 3. Work

### 3.1 Three tools

**Lemma 23.0 (Radau lock) [PROOF].** Let the method have D(1), so c_12 = 1 and b_12 ≠ 0.

(a) A quadrature exact to degree 8 needs five nodes with nonzero aggregated weight. If there are exactly five weighted nodes, their node polynomial ω is orthogonal to P_3 on [0, 1], and 1 is one of them (stage 12).
- If also b_1 ≠ 0, then 0 is one of them, ω = t·D(t), and D(1) ≠ 0 gives a contradiction. So b_1 ≠ 0 forces at least six distinct weighted nodes.
- If b_1 = 0, then ω(1) = 0 and reflection gives ω = ±(t − 1)·D(1 − t). The nodes are {1} ∪ {1 − ξ_i}, and 0 is not among them.

(b) Let B′ be a set of weighted stages with Σ_{B′} b_i c_i^k = 1/(k + 1) for k ≤ 8, on exactly five node values, one of them 0. Then the nodes are {0, ξ_1, …, ξ_4}, and no stage of B′ has node 1. ∎

In rows M = 1, (b) applies to B′ = B whenever Σ_S b_i = 0, that is, when n ≤ 4. It then gives 12 ∈ S and γ = 1.

**Lemma 23.1 (second node) [PROOF; any s with c_s = 1].** Let x = c_{w_1}, and let k_1 be the largest stage of V with node y ≠ x. Every weighted l > k_1 has node 1 or x. With s_x = Σ_{l>k_1, c_l=x} b_l a_{l,k_1}, the top identity reads

Δ_r(k_1) = (x^{r−1} − 1) s_x + b_{k_1} G_r(y), r = 2, 3, 4.

If Δ_2(k_1) = Δ_3(k_1) = 0:
- r = 2 gives s_x(x − 1) = −b_{k_1}(1 − y)²/2 ≠ 0.
- r = 3 then gives (x + 1)/2 = (2 + y)/3, that is 3x = 2y + 1, or 3(1 − x) = 2(1 − y).
- Substituting x = (2y + 1)/3 into r = 4: Δ_4(k_1) = b_{k_1}(1 − y)²[(3 + 2y + y²)/4 − (x² + x + 1)/2] = b_{k_1}(1 − y)⁴/36. ∎

(Script Y, Part 2.)

**Fact N [PROOF by a sign table; Script Y, Part 1 certifies exactly].** Let P = 126·D = 126t⁴ − 280t³ + 210t² − 60t + 5.

| t | 0.13 | 0.15 | 0.41 | 0.42 | 0.72 | 0.73 | 0.94 | 0.95 |
|---|---|---|---|---|---|---|---|---|
| P(t) | +0.1698 | −0.1562 | −0.0364 | +0.0201 | +0.0156 | −0.0340 | −0.0332 | +0.0878 |

So ξ_1 ∈ (0.13, 0.15), ξ_2 ∈ (0.41, 0.42), ξ_3 ∈ (0.72, 0.73), ξ_4 ∈ (0.94, 0.95), one root in each interval.

- **(N)** For x in {0, ξ_1, …, ξ_4}, the number (3x − 1)/2 is −1/2, negative, in (0.115, 0.13), in (0.58, 0.595), in (0.91, 0.925). None of these is 0 or lies in a root interval. So no x ≠ y in {0, ξ_i} has 3(1 − x) = 2(1 − y).
- **(N′)** 3ξ_i/2 lies in (0.195, 0.225), (0.615, 0.63), or above 1. So no two roots satisfy ξ′ = 3ξ/2. ∎

**Lemma 23.2 [PROOF].** Under its hypotheses the top identity is Δ_2(k) = (γ − 1)Σ_{S′} b_l a_lk + b_k G_2(c_k) = b_k(1 − c_k)²/2 ≠ 0. ∎

**Bookkeeping for N_5** (Step A of session 22, used throughout). Let ρ ∈ N_5 in alternative (b).
- (i) By Lemma 22.4, on a group T_X with at most two τ-values the level sums of ρ vanish. With three values, the three level sums form a one-parameter family.
- (ii) Σ_i ρ_i c_i^k = 0 for k ≤ 5. So if the stages where ρ may be nonzero sit on at most six node values, every node sum of ρ vanishes.

Δ_2 and Δ_3 lie in N_5, and Δ_2(w_1) = b_{w_1}G_2(c_{w_1}) ≠ 0.

### 3.2 Leaf (L1) is empty

**Theorem 23A [PROOF, given Fact N].** No method has M = 1, m = 2, z = 2, |S| = 4 and a repeated B-node.

*Proof.*
1. S is two pairs with opposite weights, so Σ_S b = 0 and B (six stages, stage 1 among them) carries the quadrature. A repeated node leaves exactly five node values, one double: j′ < j at node x.
2. By Lemma 23.0(b), the B-nodes are {0, ξ_i}. So 12 ∈ S, γ = 1 and V = B.
3. Let ρ ∈ N_5. By (i), ρ = 0 on Z = T_δ (a couple), and ρ has zero level sums on S = T_γ (n = 2). By (ii), on five node values, ρ|_B ∈ ℝ(e_j − e_{j′}).
4. Δ_2(w_1) ≠ 0 with w_1 ∈ B forces w_1 = j: if w_1 = j′, the later stage j ∈ V would contradict maximality.
5. Let k_1 = max(B ∖ {j, j′}), at node y ≠ x. Then Δ_2(k_1) = Δ_3(k_1) = 0, and Lemma 23.1 gives 3(1 − x) = 2(1 − y) with x ≠ y in {0, ξ_i}. This contradicts Fact N. ∎

### 3.3 z = 3 with at least two τ-values on S

**Theorem 23B [PROOF, given Fact N and Theorem 13A].** No method with D(1) has M = 1, m = 2, z = 3 and n ≥ 2.

*Layout.* Z contains the couple at node δ; let ζ_3 be the third zero-weight stage. |J| = 9 = |S| + |B|.
- If n ≤ 4: level sets have zero weight sums and at least two stages (Lemma 22.3(a)). So |S| ≥ 4, B carries the quadrature, |B| ≥ 5. Hence |S| = 4, n = 2, and |B| = 5 with distinct nodes. Call this **(P)**.
- If n ≥ 5: |S| ≥ 5, |B| ≤ 4, so there are at most five weighted nodes. By Lemma 23.0(a), b_1 = 0. So ζ_3 = stage 1, |S| = 5, n = 5, and the weighted nodes are {1} ∪ {1 − ξ_i}: γ and four distinct B-nodes. Call this **(Q)**.

*(P1): (P) with b_1 ≠ 0.* Then 1 ∈ B. By Lemma 23.0(b), the B-nodes are {0, ξ_i}, 12 ∈ S, γ = 1, V = B. Let ρ ∈ N_5 and x = c_{w_1}.
- **ζ_3 ∈ T_δ.** T_γ = S has two levels, so the node sum of ρ at 1 is zero. The remaining node values are δ and the five B-nodes, so all node sums vanish. Then ρ is zero on B except possibly at a B-stage of node δ. Δ_2(w_1) ≠ 0 forces δ = x. So Δ_2, Δ_3 vanish on B ∖ {w_1}; Lemma 23.1 and Fact N give a contradiction.
- **ζ_3 ∈ T_γ** (node 1, zero weight). ρ = 0 on the couple T_δ. The remaining node values are 1 and the five B-nodes: six. So ρ|_B = 0, against Δ_2(w_1) ≠ 0.
- **ζ_3 ∈ U**, at node η. ρ = 0 on T_δ and has zero level sums on S. On U = B ∪ {ζ_3} there are at most six node values. If η is not a B-node, ρ|_B = 0: contradiction. If η = c_k with k ∈ B, then ρ|_B ∈ ℝe_k, so k = w_1; Lemma 23.1 and Fact N give a contradiction.

*(P2): (P) with b_1 = 0.* Z = couple ∪ {1}, T_γ = S (two pairs L_v = {i_v′ ≤ 5 < i_v}), U = {1} ∪ B, and B is five stages in {6, …, 12} with distinct nodes. Let ρ ∈ N_5: ρ = 0 on T_δ, with zero level sums on S.
- **0 is not a B-node.** U has six node values, so ρ|_U = 0 and N_5 ⊂ 𝒫 = span(ρ_1, ρ_2). This is the situation of Steps B–D of Theorem 22C, with B one stage smaller. Those steps use only:
  - N_5 ⊂ 𝒫;
  - dim 𝒩 = 3;
  - every stage ≥ 6 weighted;
  - distinct B-nodes;
  - two B-stages below stage 12 (here there are four).

  They give t_1 = t_2, a contradiction.
- **c_k = 0 for some k ∈ B.** Lemma 23.0(b) applies to B: γ = 1, 12 ∈ S, V = B. By (ii), ρ|_U ∈ ℝ(e_k − e_1), so w_1 = k and x = 0. Lemma 23.1 gives y = −1/2, which is not a B-node.

*(Q).* T_γ = S, T_δ = the couple, U = {1} ∪ B. The node values of S, stage 1 and B are γ, 0 and four more, six in all, since 0 is not a weighted node. So for ρ ∈ N_5: ρ = 0 on U, Σ_S ρ = 0, and with Lemma 22.4, N_5 ⊂ span(ς_1, ς_2).
- If γ = 1, then 12 ∈ S and Δ_2 is supported at node 1, against Δ_2(w_1) ≠ 0. So γ ≠ 1, 12 ∈ B, w_1 = max S, x = γ.
- Let k_1 = max(B ∖ {12}). Δ_2(k_1) = Δ_3(k_1) = 0, so Lemma 23.1 gives 3(1 − γ) = 2(1 − y), with 1 − γ and 1 − y roots of D. This contradicts Fact N′. ∎

### 3.4 Leaf (L2), made rigid

**Proposition 23C [PROOF].** Let M = 1, m = 2, z = 2, |S| = 5, n = 5 (so b_1 ≠ 0, Z = the couple at δ, U = B with five stages). Then:

- **(a)** The six weighted nodes (γ and the five B-nodes) are pairwise distinct; γ ≠ 1; 12 ∈ B.
- **(b)** N_5 = span(ς_1, ς_2), so b∘τ² annihilates E_5; n_5 = 2 and dim D_5 = 4 + π_5.
- **(c)** Stages 10 and 11 lie in S, and w_1 = 11.
- **(d)** Let k_1 = max(B ∖ {12}) (so k_1 ≤ 9), at node y. Then y = (3γ − 1)/2, Δ_4(k_1) = b_{k_1}(1 − y)⁴/36, and 𝒩 = span(ς_1, ς_2, Δ_4).
- **(e)** (ς_1 A)(k) = 0 for every k ∈ B, and ς_1 A ∈ ℝ(ς_2 − τ_11 ς_1). On B-columns, every row of 𝒩 is a multiple of Δ_4.

*Proof.*

(a) With b_1 ≠ 0, Lemma 23.0(a) forbids exactly five weighted nodes; there are at most six. Bookkeeping then gives N_5 ⊂ span(ς_1, ς_2), as in (Q). γ = 1 is impossible as in (Q).

(c), first half. Δ_2 is supported on S, so w_1 = max S. All stages ≥ 6 are weighted, and only stage 12 has node 1, so w_1 = 11.

(e), first half. ς_1 ∈ N_6, so ς_1 A ∈ N_5 is supported on S and vanishes at stage 11.

(c), second half. If 10 ∈ B, then (ς_1 A)(10) = b_11 τ_11 a_{11,10} = 0. Lemma 23.2 with S′ = {11} gives Δ_2(10) ≠ 0, but Δ_2 vanishes on B. So 10 ∈ S.

(b) Suppose N_5 = ℝς_1. Then Δ_2 = λς_1 and ς_1 A = 0, so a_{11,10} = 0. The top identity at stages 10 and 11 gives λτ_10 = G_2(γ) = λτ_11, against n = 5. So N_5 = span(ς_1, ς_2).

(d) Δ_2 and Δ_3 vanish at k_1; apply Lemma 23.1 with x = γ. Δ_4 ∈ 𝒩 is nonzero at a B-stage, so it is independent of ς_1, ς_2, and dim 𝒩 = 3. ∎

*Not closed.* Data for a later session:
- S = {g_1, g_2, s_3, 10, 11}, with b_i ∝ 1/(τ_i ∏_{j≠i}(τ_i − τ_j)).
- For every cubic φ with φ(γ) = 0 and every B-column k: Σ_{i∈B, i>k} b_i φ(c_i) a_ik − b_k ∫_{c_k}^1 φ = q_4(φ) Δ_4(k), where q_4 is the leading coefficient.
- ς_2 A, Δ_2 A, Δ_3 A ∈ span(ς_1, ς_2, Δ_4), each vanishing at stages ≥ 11.
- The six nodes are 0, 1, γ, (3γ − 1)/2 and two more.

I found no contradiction among these at columns k_1 and the next B-column: each new column brings as many unknowns as equations.

### 3.5 One τ-value on S

**Theorem 23D [PROOF, given Fact N and Theorem 13A].** Let M = 1, m = 2, n = 1 (τ ≡ t_0 on S). Then |S| = 2.

*Layout.* Σ_S b = 0, so B carries the quadrature and has at least five node values. The couple at γ has two τ-values, so at least one of its stages, g′, has zero weight. With |S| ≥ 2 and |J| = |S| + |B|:
- z = 3 gives |S| ∈ {2, 3, 4};
- z = 4 gives |S| ∈ {2, 3};
- z = 5 gives |S| = 2.

On S, D_4 restricts to ℝ·1_S, so 𝒮_0 ⊂ N_4. Also σ = ς_1/t_0 ∈ N_6.

*Case z = 3.* Z = couple_δ ∪ {g′}, b_1 ≠ 0, T_γ = S ∪ {g′} (two levels), U = B. For ρ ∈ N_5: ρ = 0 on Z, Σ_S ρ = 0, and Σ_B ρ_i c_i^k = 0 for k ≤ 5.

- **|S| = 4, |B| = 5.** The B-nodes are distinct, so ρ|_B = 0. Lemma 23.0(b) gives γ = 1, so w_1 ∈ B and Δ_2(w_1) = 0: contradiction.
- **|S| = 3, |B| = 6, five B-nodes** (one double j′ < j). As in Theorem 23A: γ = 1, ρ|_B ∈ ℝ(e_j − e_{j′}), w_1 = j; Lemma 23.1 and Fact N.
- **|S| = 3, |B| = 6, six B-nodes.** ρ|_B = 0, so N_5 ⊂ 𝒮_0 (dimension 2). Δ_2 is supported on S, so γ ≠ 1, 12 ∈ B, 𝒮_0 ⊂ 𝒩, and w_1 = s_3 = max S. Write S = {s_1 < s_2 < s_3}.
  - *N_5 = 𝒮_0.* R = (e_{s_2} − e_{s_1})A ≠ 0 lies in 𝒩 and vanishes at s_2 and s_3, so R ∉ 𝒮_0 and 𝒩 = 𝒮_0 ⊕ ℝR. Also σA ∈ 𝒩. By (E″), Q_φ ∈ 𝒩 for every cubic φ, so Q_φ = ℓ(φ)R on the B-columns. The two highest stages of B ∖ {12} and Fact F give the contradiction of Step B of Theorem 22C.
  - *N_5 ≠ 𝒮_0.* Then N_5 = N_6 = ℝσ and Δ_2 = λσ. σA ∈ N_5 vanishes at s_3, so σA = 0. Let k_1 = max(B ∖ {12}) < s_3. The weighted stages above k_1 are in S or are stage 12, and (σA)(k_1) = 0. Lemma 23.2 gives Δ_2(k_1) ≠ 0, but Δ_2 = λσ vanishes on B.

*Case z = 4, |S| = 3, |B| = 5* (distinct B-nodes). Let ζ_4 be the fourth zero-weight stage.

- **b_1 ≠ 0.** Lemma 23.0(b): the B-nodes are {0, ξ_i}, γ = 1, 12 ∈ S, V = B.
  - ζ_4 ∈ T_δ, or ζ_4 ∈ U: exactly as the first and third bullets of (P1). T_γ = S ∪ {g′} has two levels, and the remaining node values are at most six. So ρ|_B ⊂ ℝe_{w_1}; Lemma 23.1 and Fact N.
  - ζ_4 ∈ T_γ: T_γ has at most three levels at node 1, T_δ is a couple, and the node values are 1 and five B-nodes. So ρ|_B = 0: contradiction.
- **b_1 = 0** (ζ_4 = stage 1). U = {1} ∪ B, with B inside {6, …, 12}.
  - If 0 is not a B-node: ρ|_U = 0 and N_5 ⊂ 𝒮_0. The argument of the six-node bullet above applies verbatim; B ∖ {12} has four stages.
  - If c_k = 0 with k ∈ B: Lemma 23.0(b) gives γ = 1, ρ|_U ∈ ℝ(e_k − e_1), w_1 = k, x = 0, and Lemma 23.1 gives y = −1/2: contradiction. ∎

**Leaf (K).** What remains for n = 1 is S = {g, s}: one pair at node γ with b_s = −b_g, τ_g = τ_s, and ρ_S = e_s − e_g ∈ N_6. Here z ∈ {3, 4, 5} and |B| = 10 − z. This has the shape of the M = 2 pairs and of Theorem 20B's "one cancelling pair"; they should be treated together.

### 3.6 Summary for the row M = 1, m = 2 (with D(1))

| z | n | |S| | status |
|---|---|---|---|
| 2 | 2 | 4 | empty (22C; 23A) |
| 2 | 2 | 5 | empty (22C) |
| 2 | 5 | 5 | **open: (L2)**, Proposition 23C |
| 2 | any | 6 | empty (22C) |
| 3 | ≥ 2 | 4, 5 | empty (23B) |
| 3 | 1 | 3, 4 | empty (23D) |
| 4 | 1 | 3 | empty (23D) |
| 3, 4, 5 | 1 | 2 | **open: (K)** |

All "empty" entries are hand proofs resting on Theorem 13A (dim 𝒩 = 3) and, from this session, on Fact N.

**Referee notes for the next reader.**
- Lemma 23.1 needs only the vanishing of Δ_2, Δ_3 at the single stage k_1.
- The Radau lock is used only where a set of stages provably carries the full quadrature.
- In (P2) and in Theorem 23D, I reuse Steps B–D of Theorem 22C with a smaller B; the hypotheses they need are listed in (P2).
- The sign table of Fact N is hand arithmetic; Script Y replaces it by resultants.

## 4. Computations to run

**Script Y.** It certifies Fact N exactly, checks the algebra of Lemma 23.1, and re-checks the integral form used in Proposition 23C(d).

```python
import sympy as sp

t, x, y, s, b, g = sp.symbols('t x y s b g')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# Part 1: Fact N and N'
rts = sp.real_roots(sp.Poly(D, t))
assert len(rts) == 4 and all(0 < sp.N(r) < 1 for r in rts)
print('roots of D:', [sp.N(r, 8) for r in rts])
res1 = sp.resultant(D, D.subs(t, (3*t - 1)/2), t)   # x, y both roots, y = (3x-1)/2
res2 = sp.resultant(D, D.subs(t, 3*t/2), t)         # two roots with ratio 3/2
print('resultant N :', res1)
print('resultant N\':', res2)
assert res1 != 0 and res2 != 0
assert D.subs(t, R(1, 3)) != 0      # y = 0  <->  x = 1/3
assert D.subs(t, R(-1, 2)) != 0     # x = 0  ->   y = -1/2
P = sp.expand(126*D)
signs = [(q, sp.sign(P.subs(t, q))) for q in
         (R(13, 100), R(15, 100), R(41, 100), R(42, 100),
          R(72, 100), R(73, 100), R(94, 100), R(95, 100))]
print('sign table:', signs)
assert [sg for _, sg in signs] == [1, -1, -1, 1, 1, -1, -1, 1]
print('Part 1 OK')

# Part 2: Lemma 23.1
G = lambda r, z: (1 - z) - (1 - z**r)/r
e2 = (x - 1)*s + b*G(2, y)
e3 = (x**2 - 1)*s + b*G(3, y)
e4 = (x**3 - 1)*s + b*G(4, y)
s0 = sp.solve(e2, s)[0]
rel = sp.factor(sp.simplify(e3.subs(s, s0)))
print('Delta_3(k_1) after Delta_2(k_1) = 0:', rel)
assert sp.simplify(rel - b*(1 - y)**2*(2*y + 1 - 3*x)/6) == 0
x0 = (2*y + 1)/3
d4 = sp.simplify(e4.subs(s, s0).subs(x, x0))
assert sp.simplify(d4 - b*(1 - y)**4/36) == 0
print('Part 2 OK')

# Part 3: Proposition 23C(d) through the column quadrature
I = lambda f, z: sp.integrate(f, (t, z, 1))
f2 = (t - g)*(t - 1)
f3 = (t - g)*(t - 1)**2
sol = sp.solve(sp.Eq(I(f2, y), 0), g)
print('gamma from I_y((t-gamma)(t-1)) = 0:', sol)
assert len(sol) == 1 and sp.simplify(sol[0] - (2*y + 1)/3) == 0
assert sp.simplify(-I(f3, y).subs(g, sol[0]) - (1 - y)**4/36) == 0
print('Part 3 OK')
```

**Confirming outcome.** All three parts print OK.
- Part 1: both resultants are nonzero rationals, D(1/3) ≠ 0, and the sign pattern is (+, −, −, +, +, −, −, +). This confirms Fact N, on which Theorems 23A, 23B and 23D rest.
- Part 2: the residual is b(1 − y)²(2y + 1 − 3x)/6, and Δ_4(k_1) = b(1 − y)⁴/36.
- Part 3: the same node relation and the same value come out of the column quadrature. This is an independent route to Proposition 23C(d).

**Refuting outcomes.**
- A zero resultant in Part 1 would reopen exactly the sub-cases that end with "Lemma 23.1 and Fact N": (L1), (P1) with ζ_3 ∈ T_δ or U, (Q), and the five-B-node sub-cases of Theorem 23D. It would also name the node pair to study.
- A failure in Part 2 would invalidate Lemma 23.1 and everything in section 3 that uses it.

**Still pending.** Scripts I, M, N, P, Q, R, S, T, U, V, W, X. For the rows M = 1 the ones that matter are X (session 22) and Y.


---

<!-- session 24, 2026-12-10 10:23, 15 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof or a labelled sketch. The row z = 0 (Fang's Theorem 4) is not closed. This session gives the structure of the case m = 1 (τ on one node a = c_2), for any M, and closes one branch of it.

- **Theorem 24A:** stages 2, 3, 4 split m = 1 into four shapes (β), (α1), (α2), (α3), each with explicit rows 3–4 and an explicit basis of D_4.
- **Theorem 24B:** a 3-dimensional W_4 carried by one node is impossible with D(1) at 12 stages. So shape (β) is empty whenever D_4 is injective on the weighted stages, in particular for z = 0.
- **The row z = 0 with D(1)** is reduced to three leaves (Proposition 24E). In the two leaves with n ≥ 2, the same counts appear as in session 22's row: (n, |S|) = (2, 4) or (5, 5).

**Notation** (sessions 13–23, plus):
- Setting: 12 stages, order 9, D(1), c_12 = 1, b_12 ≠ 0, no equal rows. Flag: dim D_2, D_3, D_4 = 1, 2, 3 (Theorem 13A), and D_4 → ℝ^{2,3,4} is bijective (Theorem 14A). 𝒩 = rows of N_4 vanishing at stage 12 (dim 3); dim N_4 = 4.
- m = 1: T = supp τ lies on node a = c_2. u = c_3, v = c_4, p = a_32, r = a_42, s = a_43.
- q = Aτ. S, B, n, ς_k = b∘τ^k as in session 23. N_x = stages with node x.
- ũ(x) = (1, x+1, x²+x+1), g(x) = (1/2, (2+x)/3, (3+2x+x²)/4). Top identity: Δ_r(k) = Σ_{l>k} b_l(c_l^{r−1} − 1)a_lk + b_k(1 − c_k)² g_r(c_k).

**Established before** (unchanged): Theorem D; configuration (α) of D2; Theorems 8E, 9B; sessions 10–12; Theorem 13A; 14.1, 14A, 14B; 15A, 16A, 16E; 19A, 19B; 20A, 20B; 21A; 22A, 22C; 23.0–23.2, 23A–23D.

**Established this session.**
- **Session 23 [CHECKED]:** Lemmas 23.0, 23.1, 23.2, Fact N (table entries recomputed), Theorem 23A's chain. No error.
- **Theorem 24A (m = 1, any M) [PROOF, given the flag and Theorem 14A].**
  - p ≠ 0 and D_3 = span(τ, q).
  - (R3): d_3 = (2a/3)τ + λq, with λ = −2/3 + 2u²(u − a)/(3pa²). For Khashin's shape this is Fang's formula in Theorem 3(3).
  - Exactly one of four shapes holds:
    - **(β)** s = 0. Then c_2 = c_3 = c_4 = a, Aq = 0, cq = aq, and D_4 = span(τ, q, τ²) lives on N_a.
    - **(α1)** s ≠ 0, 3 ∈ T. Then 4 ∉ T, v ∉ {0, a}, s = v²(v − a)/(2ap), r = v²(a + p − v)/(2ap), q_4 = v²(2v − 3a)/4, and D_4 = span(τ, τ², Aq). If v ≠ 3a/2, Aq lives on N_v. If v = 3a/2, q is a quadratic in τ.
    - **(α2)** s ≠ 0, 3 ∉ T, 4 ∈ T. Then u ∉ {0, a}, τ_4 − τ_2 = −su²/(2(u − a)) ≠ 0, Aq is a quadratic in τ, and D_4 = span(τ, τ², q°) with q° on N_u.
    - **(α3)** s ≠ 0, 3, 4 ∉ T. Then τ ≡ −a²/2 on T; 0, u, v are distinct; s = v²(v − u)/u², r = v²(3u − 2v)/(2au); D_4 = span(τ, q, Aq) and (c − u)q = θAq.
- **Theorem 24B [PROOF].** With D(1) at 12 stages: dim W_4 = 3 with W_4 carried by the weighted stages of one node is impossible.
- **Corollary 24C [PROOF].** Shape (β) with D_4 injective on the weighted stages is empty; in particular (β) with z = 0.
- **Proposition 24D [PROOF for v = 3u/2; otherwise given Lemma R (script-checked per the brief) and Lemma R⁺ (session 4, statement only)].** In (α3) with 5 ∉ T: c_4 = c_5 = 2c_3.
- **Calibration [CHECKED].** With T = {2} (the row M = 0, z = 1), (α3) and 24D give a_43 = 4u, a_42 = −2u²/a, c_4 = c_5 = 2c_3. This is session 4's configuration (α), reached without its proof.
- **Proposition 24E (row z = 0 with D(1)) [PROOF, given Fang's Theorem 2 for M = 1].** M = m = 1, S = T, and exactly one leaf holds:
  - **(Z1)** = (α1): 2, 3 ∈ S, 4 ∈ B, n ≥ 2.
  - **(Z2)** = (α2): 2, 4 ∈ S, 3 ∈ B, n ≥ 2.
  - **(Z3)** = (α3): 3, 4 ∈ B, n = 1, Σ_S b = 0, b|_S ∈ N_6; and if 5 ∈ B, then c_4 = c_5 = 2c_3.

  In (Z1) with v ≠ 3a/2 and in (Z2), let c* be the node of the third generator ω. If a ≠ 1 and c* ≠ 1:
  - 𝒩 = span(ς_1, ς_2, b∘ω);
  - (n, |S|) = (2, 4) or (5, 5);
  - N_{c*} is a pair with opposite weights and equal ω, or three stages.

**Where 12 stages is used.** Theorem 24A: only through dim D_4 = 3. Theorem 24B: through n_4 = dim W_4 + 1. Every known 13-stage set has dim D_4 = 4, so 24A's shapes do not apply to them, and 24B would need a 4-dimensional W_4 on one node, which none has. Only (R3) transfers (it needs dim D_3 = 2), and it agrees with Fang's formula for Khashin's shape.

**Dependencies not checked.** Theorems 13A and 14A as stated; Lemma R⁺; Fang's Theorem 2 (for "z = 0 ⇒ M = 1"). No script output has been reported back.

**Agenda status.**
- R, A, B, C, D, E1: settled.
- D2: (α) open; reached again by a second route (calibration above).
- E2: m = 2 open only in (L2), (K). m ≥ 3 as in 20B. m = 1: structure done; z = 0 reduced to (Z1)–(Z3); z ≥ 1 untouched beyond 24A–24C.
- E3: for M = 0 with m = 1, Theorem 24A applies with T ⊂ Z. Open.
- F: unchanged. G: open.

**Plan (8 sessions after this one).**
- 25: z = 0 leaves, and rows M = 1, m = 1, z ≥ 1.
- 26: E3.
- 27: D2 as an explicit system.
- 28: F.
- 29: G draft.
- 30: the pair leaves (K), (L2), 20B's leftover.
- 31: G final.
- 32: buffer.

**Where session 25 should start.**
1. (Z1)/(Z2) with (n, |S|) = (2, 4) or (5, 5). Run session 23's bookkeeping. N_5 ∩ 𝒩 lies in span(ς_1, ς_2, b∘ω) and contains Δ_2, Δ_3. Every stage with node outside {a, c*, 1} has Δ_2 = Δ_3 = Δ_4 = 0, so at the top such stage ∫_y^1 (t − a)(t − c*)(t − 1) dt = 0. Then use Lemmas 23.0–23.2 and Fact N.
2. The exceptional sub-cases a = 1, c* = 1, and v = 3a/2 in (Z1).
3. (Z3): one τ-level. Treat with (K) if |S| = 2; otherwise use the rows on S of N_4 (dimension |S| − dim span(1, q, Aq)|_S ≤ 3).
4. Script Z, Part 3, if its output is available: it tells which membership of stage 5 survives in each shape.

```json
{"session": 24, "item": "E2", "verdict": "Session 23 re-derived, no error. New, for m=1 (tau on one node a=c_2; any M, given dim D_4=3): D_3 = span(tau, A tau) with an explicit d_3 relation (matches Fang's Theorem 3(3) formula); stages 2-4 give four shapes: (beta) a_43=0, c_2=c_3=c_4, D_4=span(tau,q,tau^2) on node a; (alpha1) 3 in supp tau, 4 not, D_4=span(tau,tau^2,Aq); (alpha2) 4 in supp tau, 3 not, D_4=span(tau,tau^2,q0) with q0 on node c_3; (alpha3) 3,4 not in supp tau, tau constant on its support, and with stage 5 also outside c_4=c_5=2c_3 (session 4's twin, reproduced). Theorem 24B: a 3-dimensional W_4 on one node is impossible with D(1) at 12 stages, so (beta) is empty for z=0. Row z=0 with D(1) reduced to three leaves; in two of them (n,|S|) = (2,4) or (5,5). Not closed. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; scripts not run)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 empty under D(1); rows M=1: m=2 empty except leaves (L2),(K), m>=3 reduced (20B), m=1 structured (24A), z=0 reduced to leaves (Z1)-(Z3) with shape (beta) empty; M=0, z>=2 open (m=1 now has 24A)", "F": "in progress: unchanged", "G": "open"},
 "next": "E2 (z = 0 leaves, then m = 1 with z >= 1)", "all_settled": false}
```

## 2. Check of the previous session

**Lemma 23.1 [CHECKED].** With D(1), Δ_r(k) = Σ_{l>k} b_l(c_l^{r−1} − 1)a_lk + b_k G_r(c_k). At k_1 the weighted stages above have node 1 or x.
- r = 2 gives (x − 1)s_x = −b(1 − y)²/2.
- r = 3 then gives (x + 1)/2 = (2 + y)/3, that is 3x = 2y + 1.
- For r = 4, x² + x + 1 = (4y² + 10y + 13)/9, and (3 + 2y + y²)/4 − (4y² + 10y + 13)/18 = (1 − y)²/36. So Δ_4(k_1) = b(1 − y)⁴/36. Correct.

**Lemma 23.0 [CHECKED].** Five weighted nodes make the node polynomial orthogonal to P_3. With 0 and 1 both nodes it would be t·D(t) with D(1) = 0, which is false. Part (b) follows in the same way.

**Fact N [CHECKED].** I recomputed four table entries with P = 126·D:
- P(0.13) = 0.0360 − 0.6152 + 3.549 − 7.8 + 5 = +0.1698;
- P(0.15) = −0.1562;
- P(0.41) = −0.0364;
- P(0.42) = +0.0201.

With the brief's values ξ = 0.1398, 0.4164, 0.7232, 0.9429:
- (3ξ − 1)/2 = −0.290, 0.125, 0.585, 0.914, none a root or 0;
- 3ξ/2 = 0.210, 0.625, 1.08, 1.41, none a root.

**Lemma 23.2 and Theorem 23A [CHECKED].** The chain is: two zero-sum pairs, so B carries the quadrature; one double B-node, so exactly five B-nodes; Lemma 23.0(b) gives γ = 1 and V = B; rows of N_5 restricted to B lie in ℝ(e_j − e_j′); hence w_1 = j, and Δ_2, Δ_3 vanish at k_1; Lemma 23.1 against Fact N. Sound, given Lemma 22.4, whose proof I cannot see.

**Remark (no error).** Lemma 23.1's proof nowhere uses k_1 ≥ 2: it holds with k_1 = 1 when b_1 ≠ 0. Theorem 24B below uses the same top identity.

## 3. Work

Throughout: the setting and the flag of the STATE, and m = 1. Stages 2..5 have nodes a, u, v, w. Row 3 is (u − p, p) and row 4 is (v − r − s, r, s). Recall D_3 = span(τ, cτ, Aτ, d_3), and here cτ = aτ.

### 3.1 Theorem 24A: the structure of m = 1

**Step 1 [PROOF]: p ≠ 0 and D_3 = span(τ, q).**
- If p = 0, then τ_3 = −u²/2. Either 3 ∈ T, so u = a and row 3 = row 2; or τ_3 = 0, so u = 0 and row 3 = row 1.
- So q_2 = 0 and q_3 = pτ_2 = −pa²/2 ≠ 0, while τ_2 = −a²/2 ≠ 0. Hence τ, q are independent and span D_3.
- Write d_3 = μτ + λq. Stage 2 gives −a³/3 = μ(−a²/2), so μ = 2a/3. Stage 3 gives λ = −2/3 + 2u²(u − a)/(3pa²).
- If 3 ∈ T (u = a): λ = −2/3. If 3 ∉ T (p = u²/(2a)): λ = (4u − 6a)/(3a).
- Check against Fang: for τ = −(a²/2)e_2, this reads d_3 = (a² − 2au/3)·Ae_2 − (a³/3)e_2, which is the formula of Fang's Theorem 3(3).

**Step 2 [PROOF]: (R3) at stage 4.** Let E_4 = d_3(4) − μτ_4 − λq_4, with q_4 = rτ_2 + sτ_3. Direct expansion gives:
- 3 ∈ T: E_4 = (2/3)sap − v²(v − a)/3.
- 3 ∉ T: E_4 = [2ar(u − a) + su(3u − 2a) − v²(v − a)]/3.

**Step 3 [PROOF]: shape (β), s = 0.** Then (Aq)_4 = sq_3 = 0. Aq ∈ D_4 vanishes at stages 2, 3, 4, so Aq = 0 by Theorem 14A.
- 3 ∈ T: E_4 = 0 gives v ∈ {0, a}. If v = 0, then 4 ∉ T, τ_4 = ra = 0, and row 4 = row 1. So v = a.
- 3 ∉ T: 2ar(u − a) = v²(v − a).
  - If 4 ∉ T, then 2ar = v², so v²(u − v) = 0. v = 0 gives row 1; v = u gives r = p and row 4 = row 3.
  - So 4 ∈ T, v = a, and r(u − a) = 0. r = 0 gives row 4 = row 2, so u = a.

In both cases c_2 = c_3 = c_4 = a. Put x = (0, p, r) on stages 2, 3, 4; the three values are distinct, since no two rows are equal.
- There τ = a(x − a/2), q = τ_2x, τ² = a²(x − a/2)².
- det[τ; q; τ²] on {2, 3, 4} is (a⁶/4)·pr(r − p) ≠ 0, so D_4 = span(τ, q, τ²).
- cq − aq ∈ D_4 vanishes at 2, 3, 4, so cq = aq: q lives on N_a.
- So all of D_4 lives on N_a. ∎

**Step 4 [PROOF]: shapes (α), s ≠ 0.** The values of τ, q, Aq on {2, 3, 4} are (τ_2, τ_3, τ_4), (0, q_3, q_4), (0, 0, sq_3), a triangular array. So D_4 = span(τ, q, Aq). Expanding cq and τ² in this basis, with coefficients read off at stages 2, 3, 4, gives on all stages:

- (R4a) (c − u)q = θAq, with θ = (v − u)q_4/(sq_3);
- (R4b) τ² = τ_2τ + y_2q + y_3Aq, with y_2 = τ_3(τ_3 − τ_2)/q_3 and y_3 = (τ_4² − τ_2τ_4 − y_2q_4)/(sq_3).

*(α1): 3 ∈ T.*
- E_4 = 0 gives s = v²(v − a)/(2ap). So v ∉ {0, a}, 4 ∉ T, τ_4 = 0, and r = v²/(2a) − s = v²(a + p − v)/(2ap).
- By (R3), q = aτ − (3/2)d_3, so q_4 = −(3/2)(av²/2 − v³/3) = v²(2v − 3a)/4.
- τ_3 − τ_2 = pa ≠ 0, so y_2 = −2τ_3/a ≠ 0, and y_3 = −y_2q_4/(sq_3).
- Hence q ∈ span(τ, τ², Aq) and D_4 = span(τ, τ², Aq).
- If v ≠ 3a/2 (θ ≠ 0):
  - on T, (R4a) reads 0 = θAq, so Aq = 0 on T;
  - off T, (R4b) gives q = (q_4/(sq_3))Aq, and (R4a) then gives (c − v)Aq = 0.

  So Aq lives on N_v.
- If v = 3a/2: θ = 0 and y_3 = 0, so q = (τ² − τ_2τ)/y_2, carried by T. The support of Aq is not determined.

*(α2): 3 ∉ T, 4 ∈ T* (v = a, p = u²/(2a)).
- E_4 = 0 reads 2ar(u − a) + su(3u − 2a) = 0. If u = a this gives s = 0; so u ≠ a.
- Then r = −su(3u − 2a)/(2a(u − a)) and τ_4 − τ_2 = ra + su = −su²/(2(u − a)) ≠ 0.
- y_2 = 0 and y_3 = τ_4(τ_4 − τ_2)/(sq_3) ≠ 0, so Aq = (τ² − τ_2τ)/y_3 lives on T.
- (R4a) off T: (c − u)q = 0. On T: q = θ(τ² − τ_2τ)/(y_3(a − u)).
- So q = q° + (a quadratic in τ), with q° = q·1_{off T} ∈ D_4 carried by N_u and q°_3 = q_3 ≠ 0. D_4 = span(τ, τ², q°).

*(α3): 3, 4 ∉ T.*
- y_2 = y_3 = 0, so τ² = τ_2τ: τ ≡ τ_2 on T.
- τ_4 = 0 and E_4 = 0 are linear in (r, s), with solution s = v²(v − u)/u², r = v²(3u − 2v)/(2au).
- s ≠ 0 gives v ∉ {0, u}; u ≠ 0 by Step 1.

*Both 3, 4 ∈ T with s ≠ 0 is impossible:* (α1) forces 4 ∉ T. ∎

### 3.2 Theorem 24B: a three-dimensional W_4 on one node

**Theorem 24B [PROOF].** Assume D(1), 12 stages, dim D_4 = 3. Suppose D_4 is injective on the weighted stages (dim W_4 = 3) and every w ∈ D_4 vanishes at every weighted stage whose node differs from a. Then no such method exists.

*Proof.* For w ∈ D_4 and e ∈ E_4, w∘e is a defect of degree ≤ 8, so b∘w ∈ N_4. The space b∘D_4 is 3-dimensional and carried by the weighted stages of node a. Since dim N_4 = 4, N_4 = b∘D_4 ⊕ ℝν for some ν. Call a stage *off* if it is weighted with node ≠ a. On off stages every ρ ∈ N_4 equals m(ρ)ν. Apply this to Δ_2, Δ_3, Δ_4 ∈ N_4, with m = (m_2, m_3, m_4).

*Case a ≠ 1.* κ_4(12) = 5b_12 ≠ 0 and b∘D_4 vanishes at stage 12, so take ν = κ_4. Then Δ_r(12) = 0 gives m = 0: the three rows vanish on all off stages.
- Let j* be the largest weighted stage with node y ∉ {a, 1}. It exists, because a rule of degree 8 has at least five nodes.
- Weighted stages above j* have node a or 1. So 0 = (a − 1)s_a·ũ(a) + b_{j*}(1 − y)²·g(y).
- Components 1 and 2 give 3a = 2y + 1; component 3 then equals b_{j*}(1 − y)⁴/36 ≠ 0 (the computation of Lemma 23.1). Contradiction.

*Case a = 1.* Let w_1 be the largest weighted stage with node x ≠ 1, and k_1 the largest with node y ∉ {1, x}. Both are off stages.
- Δ(w_1) = b_{w_1}(1 − x)²g(x) ≠ 0, so m is a nonzero multiple of g(x).
- Δ(k_1) = (x − 1)s_x·ũ(x) + b_{k_1}(1 − y)²·g(y) ∈ ℝg(x).
- det[ũ(x); g(x); g(y)] = −(x − 1)(x − y)²/24 ≠ 0. I recomputed it; at (x, y) = (0, 2) it is 1/6. It is session 15's determinant. So b_{k_1}(1 − y)² = 0. Contradiction. ∎

**Corollary 24C [PROOF].** In shape (β), D_4 lives on N_a. If D_4 is injective on the weighted stages, Theorem 24B applies. For z = 0 every stage is weighted, so (β) is empty.

**Remark on z ≥ 1.** In (β), D_4 ≅ {quadratics in x} on stages 2, 3, 4. Hence a nonzero w ∈ D_4 vanishing on all weighted stages forces a zero weight among stages 2, 3, 4. With z = 1 it forces e_ζ ∈ D_4 for the zero-weight stage ζ ∈ {2, 3, 4}. For rows M = 1, (β) is therefore open only when some zero weight sits in {2, 3, 4} and dim W_4 ≤ 2. If n ≥ 2 this means q ∈ span(τ, τ²) on the weighted stages.

### 3.3 Proposition 24D: shape (α3) with stage 5 outside T

Let 3, 4, 5 ∉ T. Since τ_3 = τ_4 = 0, on stages 3, 4, 5 we have q_i = τ_2a_i2 and (Aq)_i = τ_2(A·Ae_2)_i. With q̂ = Ae_2, rows 3, 4, 5 satisfy:
- (Ac)_i = c_i²/2;
- (Ac²)_i = c_i³/3 + λτ_2q̂_i;
- (R4a);
- d_4 ∈ span(τ, q, Aq).

*If v ≠ 3u/2* (θ ≠ 0): Aq̂ = θ^{−1}(c − u)q̂ and d_4 ∈ span(q̂, cq̂) on these rows. These are the hypotheses of Lemma R, so 0, u, v, w are not pairwise distinct. Since 0, u, v are distinct, w ∈ {0, u, v}. Lemma R⁺ (session 4, statement only) leaves only c_4 = c_5 = 2c_3.

*If v = 3u/2* (θ = 0) **[PROOF]**. Then r = 0 and s = v²/(2u). Write d_4 = z_1τ + z_2q + z_3Aq with z_2τ_2 = a³ − au²/2 and z_3q_3 = u³ − v²u/2 = −u³/8. (R4a) at stage 5 is (w − u)a_52 = 0.
- **w ≠ u.** Then a_52 = 0. The two moment equations give a_53 = −w²(4w − 9u)/(6u²) and a_54 = 2w²(2w − 3u)/(9u²). The d_4 equation becomes (9u³/8)a_53 + (27u³/8)a_54 = w⁴/4, that is −(w²/4)(w − 3u/2)² = 0. w = 0 gives row 1; w = 3u/2 gives a_54 = 0, a_53 = 9u/8 = a_43, so row 5 = row 4.
- **w = u.** The three equations reduce to −4a·a_52 + 9u·a_54 = −2u² and −10a·a_52 + 27u·a_54 = −5u². So a_52 = u²/(2a) = p and a_54 = a_53 = 0: row 5 = row 3.

So v = 3u/2 is empty. ∎

**Calibration [CHECKED].** For T = {2} (row M = 0, z = 1) only (α3) can occur: (β), (α1), (α2) need 3 or 4 in T. With 24D: a_43 = (2u)²·u/u² = 4u, a_42 = 4u²(3u − 4u)/(2au) = −2u²/a, c_4 = c_5 = 2c_3. These are the values in session 4's STATE for configuration (α), obtained here from (R3) and Step 4 alone.

### 3.4 Proposition 24E: the row z = 0 with D(1)

**Reduction to m = 1 [PROOF, given Fang's Theorem 2].** With z = 0, stage 2 is weighted, so M ≥ 1. Fang's Theorem 2 gives M ≤ 2, and M = 2 only for z ∈ {2, 3}. So M = 1. Every stage is weighted, so T = S and m = 1.

**The leaves [PROOF].** By Theorem 24A and Corollary 24C, the shape is (α1), (α2) or (α3): leaves (Z1), (Z2), (Z3). Stages 3 and 4 are weighted, so each is in S or in B as stated in the STATE.

In (Z3), τ ≡ τ_2 on S. Then b·τ = 0 gives Σ_S b = 0. And ς_1 ∈ N_6 gives b|_S = ς_1/τ_2 ∈ N_6. If 5 ∈ B, Proposition 24D applies.

**The count in (Z1) with v ≠ 3a/2 and in (Z2) [PROOF].** Here D_4 = span(τ, τ²) ⊕ ℝω, with τ, τ² on S and ω on N_{c*} (c* = v or u; c* ≠ a, so N_{c*} ⊂ B). Assume a ≠ 1 and c* ≠ 1.

1. b∘D_4 vanishes at stage 12, so N_4 = b∘D_4 ⊕ ℝκ_4 and 𝒩 = span(ς_1, ς_2, b∘ω).
2. *Rows on S.* E_4 = P_4(c) ⊕ D_4 restricts to S as span(1, τ, τ²), of dimension min(n, 3). So the rows of N_4 carried by S have dimension |S| − min(n, 3). They lie in 𝒩 and are carried by S, so they form span(ς_1, ς_2), of dimension 2 (n ≥ 2, weights nonzero). Hence |S| = 2 + min(n, 3).
   - n = 2: |S| = 4, two levels of two stages with opposite weights.
   - n ≥ 3: |S| = 5. If n ≤ 4, the conditions Σ_S bτ^k = 0 (k ≤ 4) make every level sum vanish, so |S| ≥ 2n ≥ 6. So n = 5.
3. *Rows on N_{c*}.* E_4 restricts to span(1, ω). The rows of N_4 carried by N_{c*} form ℝ·b∘ω, of dimension 1. So |N_{c*}| = 1 + dim span(1, ω)|_{N_{c*}}. Either |N_{c*}| = 2 with ω constant and opposite weights (b·ω = 0), or |N_{c*}| = 3. ∎

**Consequences, for session 25.**
- Δ_r = α_rς_1 + β_rς_2 + γ_r·b∘ω. On N_{c*} the vector (Δ_2, Δ_3, Δ_4) is a multiple of γ. Off N_a ∪ N_{c*} it is 0.
- Let k be the largest stage with node y ∉ {a, c*, 1}. The top identity is a dependence among ũ(a), ũ(c*), g(y), equivalent to ∫_y^1 (t − a)(t − c*)(t − 1) dt = 0 **[SKETCH: the equivalence is the usual passage from the three rows to functionals on cubics; not written out]**.
- b_1 ≠ 0, so Lemma 23.0 gives at least six weighted nodes.
- For (n, |S|) = (2, 4): Σ_S b = 0, the eight B-stages carry the quadrature, and they include the group N_{c*} (whose weights sum to zero when it is a pair).

The picture is that of session 22's row (two couples, or five distinct τ-values), with N_{c*} in the role of the zero-weight couple; but here the group is weighted.

### 3.5 What this gives the other rows

- **M = 1, m = 1, z ≥ 1:** the four shapes hold verbatim, since Theorem 24A has no hypothesis on the weights. Zero weights enter only through which of the stages 2, 3, 4 and the ω-stages are weighted.
- **M = 0, m = 1 (item E3):** T ⊂ Z ∩ N_a.
  - (α1) puts stages 2, 3 in Z.
  - (α2) puts 2, 4 in Z.
  - (β) puts 2 and at least one of 3, 4 in Z, with D_4 on N_a.
  - (α3) is the Khashin-like shape; with 5 ∉ T it leads to the twin.

## 4. Computations to run

**Script Z.** Three parts.
- Part 1 checks the algebra of Theorem 24A: λ, E_4 in both cases, the forced values in (β), rows 4 of (α1)–(α3), q_4, τ_4 − τ_2.
- Part 2 checks the determinant and the independence used in Theorem 24B.
- Part 3 is the three-row test at stage 5, with a = 1 (the relations are homogeneous). For each shape and each membership of stage 5 it prints the compatibility conditions of (R3), (R4a), (R4b) and the d_4-relation.

```python
import sympy as sp
from itertools import combinations

a, u, v, w, p, r, s, x2, x3, x4, X, Y = sp.symbols('a u v w p r s x2 x3 x4 X Y')
R = sp.Rational
z = lambda e: sp.simplify(e) == 0

def rows(a_, u_, v_, w_, p_, r_, s_):
    c = sp.Matrix([0, a_, u_, v_, w_])
    A = sp.zeros(5, 5)
    A[1, 0] = a_
    A[2, 0], A[2, 1] = u_ - p_, p_
    A[3, 0], A[3, 1], A[3, 2] = v_ - r_ - s_, r_, s_
    A[4, 0], A[4, 1], A[4, 2], A[4, 3] = w_ - x2 - x3 - x4, x2, x3, x4
    pw = lambda k: c.applyfunc(lambda t: t**k)
    tau = A*c - pw(2)/2
    q = A*tau
    return tau, q, A*q, A*pw(2) - pw(3)/3, A*pw(3) - pw(4)/4   # index i = stage i+1

# ---------- Part 1: Theorem 24A ----------
tau, q, Aq, d3, d4 = rows(a, u, v, w, p, r, s)
mu = sp.cancel(d3[1]/tau[1]); assert z(mu - 2*a/3)
lam = sp.cancel((d3[2] - mu*tau[2])/q[2])
assert z(lam - (-R(2, 3) + 2*u**2*(u - a)/(3*p*a**2)))
E4 = sp.cancel(d3[3] - mu*tau[3] - lam*q[3])
inT, outT = {u: a}, {p: u**2/(2*a)}
assert z(E4.subs(inT) - (2*s*a*p - v**2*(v - a))/3)
assert z(E4.subs(outT) - (2*a*r*(u - a) + s*u*(3*u - 2*a) - v**2*(v - a))/3)
assert z(E4.subs(outT).subs({s: 0, r: v**2/(2*a)}) - v**2*(u - v)/3)       # beta, 4 not in T
sub = {u: a, v: a, s: 0}
M3 = sp.Matrix([[tau[i].subs(sub) for i in (1, 2, 3)],
                [q[i].subs(sub) for i in (1, 2, 3)],
                [(tau[i]**2).subs(sub) for i in (1, 2, 3)]])
ratio = sp.cancel(M3.det()/(a**6*p*r*(r - p)))
print('beta determinant / (a^6 p r (r-p)) =', ratio); assert ratio.is_number and ratio != 0
s1 = sp.solve([E4.subs(inT), tau[3].subs(inT)], [r, s], dict=True)[0]      # alpha1
assert z(s1[s] - v**2*(v - a)/(2*a*p)) and z(s1[r] - v**2*(a + p - v)/(2*a*p))
assert z(q[3].subs(inT).subs(s1) - v**2*(2*v - 3*a)/4)
e2 = E4.subs(outT).subs(v, a)                                               # alpha2
r2 = sp.solve(e2, r)[0]
assert z((tau[3] - tau[1]).subs(outT).subs(v, a).subs(r, r2) + s*u**2/(2*(u - a)))
s3 = sp.solve([E4.subs(outT), tau[3]], [r, s], dict=True)[0]                # alpha3
assert z(s3[s] - v**2*(v - u)/u**2) and z(s3[r] - v**2*(3*u - 2*v)/(2*a*u))
print('Part 1 OK')

# ---------- Part 2: Theorem 24B ----------
ut = lambda t: sp.Matrix([[1, t + 1, t**2 + t + 1]])
g = lambda t: sp.Matrix([[R(1, 2), (2 + t)/3, (3 + 2*t + t**2)/4]])
assert z(sp.Matrix.vstack(ut(X), g(X), g(Y)).det() + (X - 1)*(X - Y)**2/24)
m = sp.Matrix.vstack(ut(X), g(Y))
m01 = m.extract([0, 1], [0, 1]).det(); m02 = m.extract([0, 1], [0, 2]).det()
Xs = sp.solve(m01, X)[0]
assert z(Xs - (2*Y + 1)/3) and z(m02.subs(X, Xs) - (1 - Y)**2/36)
print('Part 2 OK')

# ---------- Part 3: three-row test at stage 5 (a = 1) ----------
one = sp.Integer(1)
shapes = {
 'alpha1': dict(u=one, p=p, v=v, r=v**2*(1 + p - v)/(2*p), s=v**2*(v - 1)/(2*p)),
 'alpha2': dict(u=u, p=u**2/2, v=one, r=-s*u*(3*u - 2)/(2*(u - 1)), s=s),
 'alpha3': dict(u=u, p=u**2/2, v=v, r=v**2*(3*u - 2*v)/(2*u), s=v**2*(v - u)/u**2),
}
def test(name, d, member, extra=None):
    ww = one if member == 'in' else w
    tau, q, Aq, d3, d4 = rows(one, d['u'], d['v'], ww, d['p'], d['r'], d['s'])
    mu = d3[1]/tau[1]; lam = (d3[2] - mu*tau[2])/q[2]
    assert z(d3[3] - mu*tau[3] - lam*q[3])
    th = (d['v'] - d['u'])*q[3]/Aq[3]
    y2 = (tau[2]**2 - tau[1]*tau[2])/q[2]
    y3 = (tau[3]**2 - tau[1]*tau[3] - y2*q[3])/Aq[3]
    z1 = d4[1]/tau[1]; z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    F1 = d3[4] - mu*tau[4] - lam*q[4]
    F2 = (ww - d['u'])*q[4] - th*Aq[4]
    F4 = d4[4] - z1*tau[4] - z2*q[4] - z3*Aq[4]
    num = lambda F: sp.expand(sp.numer(sp.together(F if extra is None else F.subs(extra))))
    print('---', name, 'stage 5', member, '' if extra is None else extra)
    if member == 'out':
        F3 = -y2*q[4] - y3*Aq[4]                       # tau_5 = 0 used
        L = []
        for F in (tau[4], F1, F2, F3, F4):
            n = num(F)
            if n == 0: continue
            P = sp.Poly(n, x2, x3, x4)
            assert P.total_degree() <= 1
            L.append([P.coeff_monomial(x2), P.coeff_monomial(x3), P.coeff_monomial(x4),
                      P.coeff_monomial(1)])
        Mx = sp.Matrix(L); print('equations:', Mx.rows)
        mins = [sp.factor(Mx.extract(list(cmb), [0, 1, 2, 3]).det())
                for cmb in combinations(range(Mx.rows), 4)]
        for mm in mins: print('  minor:', mm)
        if len(mins) > 1: print('  gcd of minors:', sp.factor(sp.gcd_list(mins)))
    else:
        F3 = tau[4]**2 - tau[1]*tau[4] - y2*q[4] - y3*Aq[4]
        Mx, rhs = sp.linear_eq_to_matrix([num(F1), num(F2), num(F4)], [x2, x3, x4])
        dd = sp.factor(Mx.det()); print('  det of linear part:', dd)
        if dd != 0:
            sol = Mx.LUsolve(rhs)
            F3s = F3 if extra is None else F3.subs(extra)
            res = sp.factor(sp.together(F3s.subs({x2: sol[0], x3: sol[1], x4: sol[2]})))
            print('  remaining condition (R4b):', res)
        else:
            print('  singular; rref:', sp.Matrix.hstack(Mx, rhs).applyfunc(sp.factor).rref())
for name, d in shapes.items():
    for member in ('out', 'in'):
        test(name, d, member)
test('alpha3', shapes['alpha3'], 'out', extra={v: 3*u/2})
print('Part 3 done')
```

**Confirming outcomes.**
- Parts 1 and 2 print OK. The β-determinant ratio is a nonzero constant; I expect 1/4.
- Part 3, alpha3/out: the single minor has no factor containing w other than powers of w, (w − u), (w − v). This is Lemma R together with the v = 3u/2 branch of Proposition 24D. The extra run with v = 3u/2 should give a nonzero multiple of w²(w − u)(2w − 3u)², up to powers of u.

**Refuting outcomes.**
- A failed assertion in Part 1 invalidates the corresponding formula of Theorem 24A. The shape split itself rests only on E_4 and on the β-determinant.
- A failure in Part 2 invalidates Theorem 24B.
- A further w-factor in alpha3/out would contradict Proposition 24D, or Lemma R.

**Exploratory outputs (no claim made).** The minors for alpha1/out and alpha2/out, and the "remaining condition" lines for stage 5 ∈ T. A nonzero constant, or factors that only repeat earlier rows, would close that membership pattern at stage 5. Session 25 should read these first.

**Still pending.** Scripts I, M, N, P, Q, R, S, T, U, V, W, X, Y. For the rows M = 1 the ones that matter are X, Y and Z.


---

<!-- session 25, 2026-12-10 10:50, 27 min -->

, the flag of Theorem 13A and the relations (R3), (R4a), (R4b) of Theorem 24A; neither b nor z enters. Hence both hold verbatim on rows M = 1, m = 1 with z ≥ 1. They also hold on rows M = 0 with m = 1 wherever the shapes of 24A are available; that 24A's proof goes through for M = 0 was not re-read this session **[NEEDS a referee pass in session 27, not a computation]**.

**Where 12 stages and D(1) enter.** Only in 3.4: the sizes of N_a and N_c*, and Lemma 25.2 through the quadrature conditions (order 9, with Fang's Theorem 2 for M = 1, unchecked by the project). For z ≥ 1 the count must be redone with zero-weight stages removed from supp μ but kept in the stage count. This is the first job of the z ≥ 1 part.

**Order for session 26.** (Z3), then (Z2°) with c_2 = 2, then (Z1°), then z ≥ 1.

## 4. Computations to run

**Script AA: exact check of Theorem 25A, Lemma 25.1 and the constants of Lemma 25.2.** Nothing below has been run.

*Purpose.* With c_2 = 1 (homogeneity), the script rebuilds stages 1–5 in shapes (α1) and (α2) and tests every step of 3.1–3.2 by exact linear algebra and Gröbner bases:

- **A(i), B(i):** stage 5 in T.
- **A(ii), B(ii):** stage 5 outside T at the second carrier node.
- **A(iii), B(iii):** stage 5 outside T at any other node.
- **C:** the determinant of Lemma 25.1 and the facts about the quartic D used in 3.4–3.5.

It takes the shapes of Theorem 24A as input and does not test them. It does not test the count of Theorem 25B, which is a pure argument.

For stages outside T, (R4b) is used in its linear form y_2 q + y_3 Aq = 0, which is valid because τ_5 = 0. Solvability of the five linear equations in (x_2, x_3, x_4) is then tested through the 4×4 minors of the augmented matrix.

```python
import sympy as sp
from itertools import combinations

p, s, u, v, w, x2, x3, x4, T, t, Dp = sp.symbols('p s u v w x2 x3 x4 T t Dp')
a_, c_ = sp.symbols('a c')
X = [x2, x3, x4]
R = sp.Rational
h = R(1, 2)
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def zero(M):
    return all(sp.simplify(e) == 0 for e in M)

def setup(u_, v_, w_, p_, r_, s_):
    # c_2 = 1; stage i has index i-1; row 5 = (w - x2 - x3 - x4, x2, x3, x4)
    c = sp.Matrix([0, 1, u_, v_, w_])
    A = sp.zeros(5, 5)
    A[1, 0] = 1
    A[2, 0], A[2, 1] = u_ - p_, p_
    A[3, 0], A[3, 1], A[3, 2] = v_ - r_ - s_, r_, s_
    A[4, 0], A[4, 1], A[4, 2], A[4, 3] = w_ - x2 - x3 - x4, x2, x3, x4
    pw = lambda k: c.applyfunc(lambda z: z**k)
    tau = A*c - pw(2)/2
    q = A*tau
    Aq = A*q
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    mu = d3[1]/tau[1]
    lam = (d3[2] - mu*tau[2])/q[2]
    assert sp.simplify(d3[3] - mu*tau[3] - lam*q[3]) == 0      # (R3) at stage 4
    th = (v_ - u_)*q[3]/Aq[3]
    y2 = (tau[2]**2 - tau[1]*tau[2])/q[2]
    y3 = (tau[3]**2 - tau[1]*tau[3] - y2*q[3])/Aq[3]
    z1 = d4[1]/tau[1]
    z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    return dict(
        tau=num(tau[4]), q=num(q[4]), Aq=num(Aq[4]), d3=num(d3[4]), d4=num(d4[4]),
        R3=num(d3[4] - mu*tau[4] - lam*q[4]),
        R4a=num((w_ - u_)*q[4] - th*Aq[4]),
        R4b=num(tau[4]**2 - tau[1]*tau[4] - y2*q[4] - y3*Aq[4]),
        R4bL=num(y2*q[4] + y3*Aq[4]),
        D4=num(d4[4] - z1*tau[4] - z2*q[4] - z3*Aq[4]))

def lin(F, keys):
    return sp.linear_eq_to_matrix([F[k] for k in keys], X)

def minors(M, k):
    return [num(M.extract(list(rr), list(cc)).det())
            for rr in combinations(range(M.rows), k)
            for cc in combinations(range(M.cols), k)]

def trivial(polys, nz, gens):
    # True iff the polys have no common zero where nz != 0
    polys = [e for e in polys if e != 0]
    if not polys:
        return False
    return sp.groebner(polys + [1 - T*nz], *gens, T, order='grevlex').exprs == [1]

# ---------- A: shape (alpha1): c_3 = 1, stage 3 in T, stage 4 off T at node v
r1 = v**2*(1 + p - v)/(2*p)
s1 = v**2*(v - 1)/(2*p)
nz1 = p*(2*p - 1)*v*(v - 1)*(2*v - 3)

F = setup(1, v, 1, p, r1, s1)                       # A(i): stage 5 at node 1
M, rhs = lin(F, ('R3', 'R4a', 'D4'))
check('A(i) homogeneous, x2 free', zero(rhs) and zero(M[:, 0]))
check('A(i) x3 = x4 = 0', trivial(minors(M[:, 1:], 2), nz1, [p, v]))
e = F['R4b'].subs({x3: 0, x4: 0})
check('A(i) then x2 in {0, p}',
      e != 0 and sp.simplify(sp.diff(sp.cancel(e/(x2*(x2 - p))), x2)) == 0)

F = setup(1, v, v, p, r1, s1)                       # A(ii): stage 5 off T at node v
M, rhs = lin(F, ('tau', 'R3', 'R4a', 'D4'))
check('A(ii) row 4 solves', zero(M*sp.Matrix([r1, s1, 0]) - rhs))
mins = minors(M, 3)
check('A(ii) rank 3 unless v = 2', trivial(mins, nz1*(v - 2), [p, v]))
check('A(ii) rank 2 at v = 2',
      zero([m.subs(v, 2) for m in mins]) and not zero(minors(M.subs(v, 2), 2)))
dl = sp.Matrix([1 - 2/p, 2/p, -h])
check('A(ii) kernel at v = 2', zero(M.subs(v, 2)*dl))

F = setup(1, 2, 2, p, 2 - 2/p, 2/p)                 # the one-parameter row 5
row5 = sp.Matrix([2 - 2/p, 2/p, 0]) + Dp*dl
sub = dict(zip(X, row5))
check('A family solves all relations',
      zero([F[k].subs(sub) for k in ('tau', 'R3', 'R4a', 'R4b', 'D4')]))
check('A family: D = -2/3 kills D_4 at stage 5',
      zero([F[k].subs(sub).subs(Dp, -R(2, 3)) for k in ('q', 'Aq', 'd3', 'd4')]))
check('A family: D_4 alive at stage 5 otherwise',
      sp.simplify(F['q'].subs(sub).subs(Dp, 1)) != 0)

F = setup(1, v, w, p, r1, s1)                       # A(iii): off T, any node w
M, rhs = lin(F, ('tau', 'R3', 'R4a', 'R4bL', 'D4'))
check('A(iii) no row for w not in {0, v}',
      trivial(minors(M.row_join(rhs), 4), nz1*w*(w - v), [w, p, v]))
check('A(iii) w = 0 gives the zero row',
      zero(rhs.subs(w, 0)) and trivial(minors(M.subs(w, 0), 3), nz1, [p, v]))

# ---------- B: shape (alpha2): stage 3 off T at node u, stage 4 in T (c_4 = 1)
p2 = u**2/2
r2 = -s*u*(3*u - 2)/(2*(u - 1))
nz2 = s*u*(u - 1)*(s*u**2 + u - 1)                  # last factor: tau_4 != 0

F = setup(u, 1, 1, p2, r2, s)                       # B(i): stage 5 at node 1
M, rhs = lin(F, ('R3', 'R4a', 'D4'))
check('B(i) homogeneous, row 4 in kernel', zero(rhs) and zero(M*sp.Matrix([r2, s, 0])))
check('B(i) rank 2 unless u = 1/2', trivial(minors(M, 2), nz2*(2*u - 1), [s, u]))
e = sp.expand(sp.cancel(F['R4b'].subs({x2: t*r2, x3: t*s, x4: 0})))
check('B(i) on the kernel line: t(t - 1)',
      e != 0 and sp.simplify(sp.diff(sp.cancel(e/(t*(t - 1))), t)) == 0)

F = setup(h, 1, 1, R(1, 8), -s/4, s)                # B(i) at u = 1/2
M, rhs = lin(F, ('R3', 'R4a', 'D4'))
check('B(i) u = 1/2: rank 1', zero(rhs) and zero(minors(M, 2)) and not zero(M))
rel = {x2: -x3/4 + (s - 1)*x4}
check('B(i) u = 1/2: the linear relation',
      zero([F[k].subs(rel) for k in ('R3', 'R4a', 'D4')]))
P, Q = x3/4, s*x4
conic = (P + Q - h)*(P + Q) - (2 - s)*(Q - 2*P)/8
ratio = sp.cancel(F['R4b'].subs(rel)/conic)
check('B(i) u = 1/2: the conic', ratio != 0 and not (ratio.free_symbols & {x3, x4}))
row = {x2: R(1, 6) - 1/(3*s), x3: R(2, 3), x4: 1/(3*s)}
check('B(iii) the row with D_4 = 0 at u = 1/2, w = 1',
      zero([F[k].subs(row) for k in ('tau', 'q', 'Aq', 'd3', 'd4')]))

F = setup(u, 1, u, p2, r2, s)                       # B(ii): stage 5 off T at node u
M, rhs = lin(F, ('tau', 'R3', 'Aq', 'D4'))
check('B(ii) row 3 solves', zero(M*sp.Matrix([p2, 0, 0]) - rhs))
check('B(ii) rank 3: row 5 = row 3', trivial(minors(M, 3), nz2, [s, u]))

F = setup(u, 1, w, p2, r2, s)                       # B(iii): off T, any node w
M, rhs = lin(F, ('tau', 'R3', 'R4a', 'R4bL', 'D4'))
mins = minors(M.row_join(rhs), 4)
check('B(iii) a row needs u = 1/2', trivial(mins, nz2*w*(w - u)*(2*u - 1), [w, s, u]))
check('B(iii) a row needs w = 1', trivial(mins, nz2*w*(w - u)*(w - 1), [w, s, u]))
check('B(iii) w = 0 gives the zero row',
      zero(rhs.subs(w, 0)) and trivial(minors(M.subs(w, 0), 3), nz2, [s, u]))

# ---------- C: Lemma 25.1 and the quartic of Lemma 25.2
det = sp.Matrix([[a_, c_, w**2/2], [a_**2, c_**2, w**3/3], [a_**3, c_**3, w**4/4]]).det()
quad = 3*w**2 - 4*(a_ + c_)*w + 6*a_*c_
check('C determinant of Lemma 25.1', sp.expand(det - a_*c_*(c_ - a_)*w**2*quad/12) == 0)
check('C quadratic is a square for c = 2a',
      sp.expand(quad.subs(c_, 2*a_) - 3*(w - 2*a_)**2) == 0)
K = sum((2*k + 1)*(-1)**k*sp.legendre(k, 2*t - 1) for k in range(5))
check('C kernel property of K',
      all(sp.integrate(K*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5)))
Dq = sp.Poly(sp.expand(K/630), t)
check('C quartic D: monic, K(0) = 25, K(1) = 5, D(1/2) = 1/336, D(2) != 0, 4 roots in (0,1)',
      Dq.LC() == 1 and Dq.eval(0) == R(25, 630) and Dq.eval(1) == R(5, 630)
      and Dq.eval(h) == R(1, 336) and Dq.eval(2) != 0 and Dq.count_roots(0, 1) == 4)

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* Every line prints PASS and the last line is `ALL PASS`.

*Refuting outcomes, by line.*

| Failing line | What it invalidates |
|---|---|
| A(i) | Step 1 of Theorem 25A(a) (stage 5 ∉ T) |
| A(ii) | Step 3 of 25A(a) (c_4 = 2c_2 and the one-parameter row 5) |
| "A family" lines | The explicit row 5 and the value D = −2a/3 |
| A(iii) | Step 2 of 25A(a) (c_5 = c_4) |
| B(i) | Step 3 of 25A(b), including the conic at u = a/2 |
| B(ii) | Step 1 of 25A(b) |
| B(iii) | Step 2 of 25A(b) (c_3 = a/2, c_5 = a) |
| C | Lemma 25.1, or the constants used in Lemma 25.2 and in the (Z2°) sketch |

A failure in 25A(a), 25A(b) or Lemma 25.1 removes the support of Theorem 25B for the corresponding leaf.

*One caveat on the (iii) lines.* A FAIL in A(iii) or B(iii) need not refute the theorem. The minors test is only a necessary condition for solvability, so it can also fail on a locus where the coefficient matrix drops rank. By hand, the rank is 3 on the whole admissible locus in both shapes **[PROOF, short: the τ, q, Aq rows have determinant p·v(2v−1)(v−1)/4 in (α1) and −s·u²(u−2)/8 in (α2), and the d_3, d_4 rows restore rank 3 at v = 1/2 and at u = 2]**. If a FAIL appears anyway, print the Gröbner basis and look at that locus first.

*Still pending from earlier sessions (not run, as far as the project record shows):* Scripts I, M, N, P, Q, R, S, T, U, V, W, X, Y, Z.


---

<!-- session 26, 2026-12-10 11:03, 13 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. Session 25's reply reached me without its STATE or its statements, only the end of its section 3 and Script AA. I rebuilt what Script AA tests and proved it by hand. One further step then closes three of the four m = 1 shapes of Theorem 24A:

- **Theorem 26A.** Given the flag (dim D_3 = 2, dim D_4 = 3) and no equal rows, the shapes (β), (α1), (α2) are empty, for every M and every z.
- So "τ on one node" always means shape (α3): stages 3, 4 ∉ supp τ, τ ≡ −c_2²/2 on its support, D_4 = span(τ, q, Aq).
- For the row z = 0 this leaves only the leaf (Z3).

**Notation** (sessions 13–24). 12 stages, order 9, D(1), no equal rows. Flag: dim D_2, D_3, D_4 = 1, 2, 3 (Theorem 13A with Fang's strict growth). T = supp τ, m = number of node values on T. For m = 1: a = c_2, u = c_3, v = c_4, p = a_32, r = a_42, s = a_43, q = Aτ. N_x = stages with node x. Q_{a,c}(w) = 3w² − 4(a + c)w + 6ac. A stage is *dead* if every element of D_4 vanishes there; a dead stage has stage order 4.

**Established before** (unchanged): Theorem D; configuration (α) of D2; 8E, 9B; sessions 10–12; 13A (re-proved in 17); 14.1, 14A, 14B; 15A, 16A, 16E; 19A, 19B; 20A, 20B; 21A; 22A, 22C; 23.0–23.2, 23A–23D; 24A, 24D.

**Session 25, reconstructed from Script AA and re-proved here [CHECKED].**
- 25A(a): in (α1), stage 5 is at node c_4, and c_4 = c_5 = 2c_2.
- 25A(b): in (α2), c_3 = c_2/2 and c_5 = c_2.
- Lemma 25.1: the determinant identity behind Lemma 26.1 below.
- Not visible, not checked: Theorem 25B and Lemma 25.2. Both are superseded by Theorem 26A.

**Established this session.**
- **Lemma 26.1 [PROOF].** A stage of stage order 4 whose row is supported on stages with nodes in {0, a, c} (a, c nonzero, distinct) has node 0 or a root of Q_{a,c}. The discriminant of Q_{a,c} is 8(2a − c)(a − 2c); for c = 2a the double root is c, for c = a/2 it is a. With only {0, a} below, the node is 0.
- **Lemma 26.2 (confinement) [PROOF].** If D_4 vanishes at every stage with node outside {a, c*}, and c* ∈ {2a, a/2} or c* = a, then every node lies in {0, a, c*}. No method of order ≥ 7 has that.
- **Theorem 26A [PROOF, given the flag and no equal rows among rows 1–5].** For m = 1:
  - (β) (s = 0) is empty. Its statement is re-proved here: s = 0 forces c_3 = c_4 = a and D_4 = span(τ, q, τ²) on N_a.
  - (α1) is empty. This includes the sub-case c_4 = 3a/2, which Script AA excludes by a nonvanishing factor.
  - (α2) is empty.
  - D(1), b and z enter only through the flag.
- **Corollary 26B [PROOF].** With D(1) at 12 stages, m = 1 forces (α3), in every row. In particular:
  - the row z = 0 is (Z3);
  - rows M = 1, m = 1, z ≥ 1 are (α3);
  - rows M = 0 with z = 2, 3 (which have m = 1 by 22A) are (α3) with T ⊂ Z and stages 3, 4 ∉ T;
  - Theorem 24B, Corollary 24C and the counts of 24E are no longer needed.
- **Proposition 26C [PROOF, given Theorem 22A as stated].** For m = 2 with support nodes a, b:
  - every stage outside supp τ has stage order 4;
  - b ∉ {2a, a/2};
  - the first stage outside supp τ after stage 1 has node 0 with zero node sums, or a root of Q_{a,b}; the second alternative needs b/a < 1/2 or b/a > 2.

**Where 12 stages is used.** Only in dim D_4 = 3. Every known 13-stage set has dim D_4 = 4, so none is touched. The reason the three shapes die is that D_4 sits on two nodes in the ratio 2 : 1, which is the one ratio at which stage order 4 creates no new node.

**Status table (draft for G; all under D(1) unless said).**

| Row | Status |
|---|---|
| M ≥ 3; M = 2 with z ∉ {2, 3}; M = 1 with z ≥ 6; M = 0 with z = 0 or z ≥ 8 | excluded by Fang |
| M = 2, z = 2, 3 | empty: proof (15A, 19A, 19B, 20A, 21A; given Fang's Theorem 2) |
| M = 0, z = 1, distinct weighted nodes | empty: proof (Theorem D, algebra checked, also without D(1)) |
| M = 0, z = 1, repeated node | open: configuration (α) = (α3) with T = {2}; reduced by sessions 5–8 to explicit systems (Script I) |
| M = 0, z = 2, W_3 = 0 | empty: proof (two proofs) |
| M = 0, z = 2, 3 | open: m = 1 forced, shape (α3) with T ⊂ Z |
| M = 0, z ≥ 4, m = 1 | open: shape (α3) |
| M = 0, z ≥ 4, m ≥ 2 | open: W_4 = 0, b_2 = b_3 = b_4 = 0; 14B for m ≥ 3, 22A and 26C for m = 2 |
| M = 1, z = 0 | open: only (Z3) = (α3) with τ constant on S, Σ_S b = 0 |
| M = 1, z = 1 | open: m = 1 forced, shape (α3) |
| M = 1, z ≥ 2, m = 1 | open: shape (α3) |
| M = 1, m = 2 | empty except leaves (L2) (z = 2) and (K) (one cancelling pair, z = 3, 4, 5); 26C applies |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S empty; rest open (20B) |
| any row, Δ_1 ≠ 0 | open (item F); Theorem D and Lemmas 15.1, 16D need no D(1) |

**Agenda status.** R, A, B, C, D, E1: settled. D2: open (configuration (α)). E2 and E3: every m = 1 case is now the single shape (α3); m = 2 and m ≥ 3 as in the table. F: unchanged. G: the table above is a first draft.

**Plan (five sessions after this one).** 27: shape (α3) for all rows at once. 28: M = 0 with m ≥ 2. 29: F, and D2 as one explicit system. 30: G. 31: buffer and G final.

**Where session 27 should start.** Shape (α3): τ = −(a²/2)1_T, so (Ac)_i = 0 on T; D_4 = span(1_T, q, Aq); (c − u)q = θ Aq; rows 3, 4 as in 24A.
1. Decide stage 5. If 5 ∉ T then c_4 = c_5 = 2c_3 (24D). If 5 ∈ T, row 5 has c_5 = a and (Ac)_5 = 0; write R3, R4a, R4b, D4 there as in section 3.3.
2. For z = 0: N_4 = b∘D_4 ⊕ ℝκ_4, so Δ_r/b = w_r + k_r K(c) off stage 1 with w_r ∈ D_4. Use the top identity at stage 11 and Lemma 13.1.
3. Look for the analogue of confinement: stages where q = Aq = 0 off T are dead. The relation (c − u)q = θAq limits where q can live once Aq is known.

```json
{"session": 26, "item": "E2+E3",
 "verdict": "Session 25 arrived without its STATE; its Theorem 25A and Lemma 25.1 were reconstructed from Script AA and re-proved by hand, no error. New: Theorem 26A, for tau on one node (m=1) the shapes (beta), (alpha1), (alpha2) of Theorem 24A are empty for every M and z, given only dim D_3 = 2, dim D_4 = 3 and distinct rows: in each, D_4 lives on nodes in ratio 2:1 (or on one node), stages elsewhere have stage order 4, and the determinant a c (c-a) w^2 (3w^2 - 4(a+c)w + 6ac)/12 confines every node to {0, a, c*}, impossible for order >= 7. So m=1 always means shape (alpha3); row z=0 is the single leaf (Z3). By-product for m=2: support nodes not in ratio 2:1, first stage off supp tau has node 0 or a root of 3w^2 - 4(a+b)w + 6ab. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 empty under D(1); every m=1 case reduced to shape (alpha3) (Theorem 26A); M=1 m=2 empty except leaves (L2),(K); M=1 m>=3 reduced (20B); M=0 m>=2 open with W_4=0", "F": "in progress: unchanged", "G": "in progress: draft status table in the STATE of session 26"},
 "next": "shape (alpha3) for all rows (E2/E3), then M=0 with m>=2", "all_settled": false}
```

## 2. Check of the previous session

**What I had.** Session 25's reply reached me from the last paragraph of its section 3 onward. From Script AA and its table of refuting outcomes the claims are:

- **25A(a)**, shape (α1): stage 5 ∉ T (step 1); c_5 = c_4 (step 2); c_4 = 2c_2, with a one-parameter row 5 (step 3).
- **25A(b)**, shape (α2): stage 5 at node c_3 duplicates row 3 (step 1); c_3 = a/2 and c_5 = a (steps 2, 3; at c_3 = a/2 the admissible rows 5 at node a form a conic).
- **Lemma 25.1**: det[(a, c, w²/2), (a², c², w³/3), (a³, c³, w⁴/4)] = a c (c − a) w² (3w² − 4(a + c)w + 6ac)/12.
- **Theorem 25B and Lemma 25.2**: not visible.

**[CHECKED] 25A(a), 25A(b), Lemma 25.1.** Sections 3.3 and 3.4 prove them by hand, from stages 2–4 only. I did not need, and did not check, the explicit one-parameter row 5 of (α1) or the conic of (α2).

**Two remarks on Script AA.**
1. Its factor nz1 contains (2v − 3), so the script leaves out the sub-case c_4 = 3a/2 of (α1). That sub-case is different in kind: q is then a quadratic in τ and Aq is a free generator. It is closed in 3.3, step 4.
2. Its tests A(iii) and B(iii) use the linear relations with τ_5 = 0. The hand proof below uses the stronger and simpler fact that stage 5 is dead at a new node. Both give the same conclusion.

**[NOT CHECKED] Theorem 25B, Lemma 25.2.** Session 25's closing paragraph suggests that 25B counted the sizes of N_a and N_{c*} for z = 0 and left sub-leaves "(Z1°)" and "(Z2°) with c_2 = 2". Theorem 26A makes that count unnecessary, for all z.

## 3. Work

### 3.0 Setting and the facts used

An explicit tableau with c_2 = a ≠ 0, rows 1–5 pairwise distinct, dim D_3 = 2, dim D_4 = 3, and T = supp τ on the node a (m = 1). No order condition is used until Lemma 26.2. Rows: row 3 = (u − p, p), row 4 = (v − r − s, r, s), row 5 = (·, x_2, x_3, x_4). τ_2 = −a²/2.

**Fact 0 [PROOF].** p ≠ 0 and D_3 = span(τ, q).
If p = 0, then τ_3 = −u²/2. So u = 0 (row 3 = row 1), or 3 ∈ T and u = a (row 3 = row 2). Hence p ≠ 0 and q_3 = pτ_2 ≠ 0 = q_2, so τ and q are independent.

**(R3) [PROOF].** d_3 = Ac² − c³/3 = (2a/3)τ + λq, with λ = −2/3 + 2u²(u − a)/(3pa²). Stage 2 gives the coefficient of τ; stage 3 gives λ.

**The four shapes are exhaustive [CHECKED against 24A].**
- If s ≠ 0 and 3 ∈ T, then u = a and λ = −2/3. (R3) at stage 4 with c_4 = a would give (r + s)a²/3 = −(2/3)(−(r + s)a²/2 + spa), that is sp = 0. So c_4 ≠ a and 4 ∉ T. This is (α1).
- If s ≠ 0, 3 ∉ T and 4 ∈ T, then u ≠ 0 (else τ_3 = pa ≠ 0). The same computation shows u ≠ a (it would give s = 0). This is (α2).
- Otherwise s = 0 (β), or s ≠ 0 with 3, 4 ∉ T (α3).

### 3.1 Two lemmas

**Lemma 26.1 [PROOF].** Let stage i have stage order 4, that is (Ac^k)_i = c_i^{k+1}/(k + 1) for k = 1, 2, 3, and let every stage j with a_ij ≠ 0 have node in {0, a, c}, with a, c nonzero and distinct. Put w = c_i. Then w = 0 or Q_{a,c}(w) = 0.

*Proof.* With m_a, m_c the sums of a_ij over the two node groups, m_a a^k + m_c c^k = w^{k+1}/(k + 1) for k = 1, 2, 3. Three equations in two unknowns need the 3 × 3 determinant to vanish. Taking a, c, w² out of the columns leaves

det[(1, 1, 1/2), (a, c, w/3), (a², c², w²/4)] = (c − a)(w²/4 − (a + c)w/3 + ac/2) = (c − a) Q_{a,c}(w)/12. ∎

- Disc Q_{a,c} = 16(a + c)² − 72ac = 8(2a − c)(a − 2c).
- Q_{a,2a} = 3(w − 2a)² and Q_{a,a/2} = 3(w − a)².
- If w ≠ 0: m_a = w²(2w − 3c)/(6a(a − c)) and m_c = w²(2w − 3a)/(6c(c − a)). If w = 0: m_a = m_c = 0.
- One-node version: if the row is supported on nodes {0, a}, then m_a a = w²/2, m_a a² = w³/3, m_a a³ = w⁴/4. For w ≠ 0 the first two give w = 3a/2 and the last two give w = 4a/3. So w = 0.

**Lemma 26.2 (confinement) [PROOF].** Suppose D_4 vanishes at every stage whose node is outside {a, c*}, where c* = a, or c* ∈ {2a, a/2}. Then every node lies in {0, a, c*}, and the method does not have order 7.

*Proof.* Induction on the stage index; stage 1 has node 0. Let the nodes of stages 1..i − 1 lie in {0, a, c*} and suppose c_i ∉ {a, c*}. Then τ, d_3, d_4 ∈ D_4 vanish at stage i, so stage i has stage order 4 with its row on nodes {0, a, c*}. By Lemma 26.1, c_i = 0 or c_i is the double root of Q, which is c* or a. So c_i = 0.

For the order: let ℓ be the monic polynomial with roots 0, a, c*, of degree ≤ 3. Then Σ b_i ℓ(c_i)² = 0, while order ≥ 7 would make it ∫_0^1 ℓ² > 0. ∎

The lemma needs no sign condition on the weights and no count of zero weights.

### 3.2 Shape (β) is empty [PROOF]

Let s = 0.

1. *r ≠ 0.* Otherwise row 4 = (v, 0, 0) and τ_4 = −v²/2, so v = 0 (row 1) or v = a (row 2).
2. *c_3 = c_4 = a.* (R3) at stages 3 and 4 gives the same λ. With s = 0 this reads u²(u − a)/p = v²(v − a)/r =: κ.
   - If κ ≠ 0, then u, v ∉ {0, a}, so 3, 4 ∉ T, p = u²/(2a) and r = v²/(2a). Then u − a = v − a, so u = v, p = r, and rows 3 and 4 coincide.
   - So κ = 0 and u, v ∈ {0, a}. If u = 0 then τ_3 = pa ≠ 0 puts stage 3 in T at node 0 ≠ a. So u = a, and likewise v = a.
3. *D_4 lives on N_a.* On stages 2, 3, 4, with ξ = (0, p, r) pairwise distinct: τ = aξ − a²/2, q = τ_2 ξ, and τ² is a quadratic in ξ with leading coefficient a². So τ, q, τ² are independent there and form a basis of D_4, and restriction to {2, 3, 4} is injective. The vector (c − a)q ∈ D_4 vanishes on {2, 3, 4}, so it is zero. Hence τ, τ² and q all live on N_a.
4. Lemma 26.2 with c* = a applies. ∎

### 3.3 Shape (α1) is empty [PROOF]

Here s ≠ 0, u = a, 3 ∈ T, c_4 = v ∉ {0, a}, τ_4 = 0.

**Data from stages 2–4.**
- τ_4 = 0 gives r + s = v²/(2a). (R3) at stage 4 with λ = −2/3 gives s = v²(v − a)/(2ap).
- τ = (−a²/2, pa − a²/2, 0); q = (0, −pa²/2, v²(2v − 3a)/4); Aq = (0, 0, −a v²(v − a)/4).
- These three are independent on {2, 3, 4}, so D_4 = span(τ, q, Aq). Reading coefficients off stages 2, 3, 4:
  - (R4a) (c − a)q = θ Aq, θ = −(2v − 3a)/a;
  - (R4b) τ² = τ_2 τ + y_2 q + y_3 Aq, y_2 = a − 2p ≠ 0, y_3 = (a − 2p)(2v − 3a)/(a(v − a));
  - (D4) d_4 = (a²/2)τ − a q + z_3 Aq, z_3 = (v − a)/a.

**Support.** Off N_a, τ = 0, so (R4b) and (R4a) give [y_2 θ + y_3(c − a)] q = 0. The bracket equals (a − 2p)(2v − 3a)(c − v)/(a(v − a)). So if v ≠ 3a/2, q and Aq = (c − a)q/θ vanish off N_a ∪ N_v: **D_4 lives on N_a ∪ N_v.** If v = 3a/2, then θ = y_3 = 0 and q = (τ² − τ_2τ)/y_2 lives on T.

**Step 1: stage 5 is not at node a.** Let c_5 = a, with τ_5 arbitrary, and put m = x_2 + x_3. Then τ_5 = ma + x_4 v − a²/2, q_5 = −ma²/2 + pa x_3, (Aq)_5 = −(pa²/2)x_3 + q_4 x_4. In (R3) and (D4) the terms in m and the constants cancel:

- (E1) 2pa x_3 + v(3v − 2a) x_4 = 0;
- (E2) θ·(Aq)_5 = 0, that is 2pa² x_3 − v²(2v − 3a) x_4 = 0 when v ≠ 3a/2;
- (E3) 2pa²(a + v) x_3 + v(−2v³ + 9av² − 3a²v − 2a³) x_4 = 0.

The determinants are det(E1, E2) = −4pav(v − a)(v + a) and det(E1, E3) = −4pav²(v − a)(v − 2a). They do not vanish together, and for v = 3a/2 the second is nonzero. So x_3 = x_4 = 0. Then (R4b) reads x_2 a(x_2 a − a²/2) + (a − 2p)x_2 a²/2 = a² x_2(x_2 − p) = 0, and row 5 equals row 2 or row 3. Contradiction.

**Step 2: stage 5 at node v forces v = 2a.** Let c_5 = v, so τ_5 = 0, and write row 5 = row 4 + (δ_2, δ_3, δ_4).
- τ gives δ_2 + δ_3 = −δ_4 v/a.
- (R3) gives δ_3 = −δ_4 v(3v − 2a)/(2pa).
- Then δq = −(3/2)δ_4 v(v − a) and δ(Aq) = δ_4 v(v² − a²)/2.
- (R4a) becomes (v − a)δq − θ δ(Aq) = δ_4 v²(v − a)(v − 2a)/a = 0.

If v ≠ 2a then δ = 0 and row 5 = row 4.

**Step 3: stage 5 is not dead at a new node (v ≠ 3a/2).** Let w = c_5 ∉ {a, v}; by the support statement stage 5 is dead.
- If w = 0, Lemma 26.1 gives x_2 + x_3 = x_4 = 0, then (Aq)_5 = x_3 q_3 = 0, and row 5 = row 1.
- If w ≠ 0, use m_a = x_2 + x_3 and m_v = x_4 from Lemma 26.1. Eliminating x_3 from q_5 = 0 and (Aq)_5 = 0 gives m_a a³ = m_v v²(2v − 3a). Inserting m_a, m_v: −a²(2w − 3v) = v(2v − 3a)(2w − 3a), so w = 3av/(2v − a). (v = a/2 would give 0 = 6av(a − v), impossible.) Then Q_{a,v}(w) = 0 becomes 9av − 4(a + v)(2v − a) + 2(2v − a)² = 3a(2a − v) = 0. So v = 2a and w = 2a = v, a contradiction.

**Step 4: the sub-case v = 3a/2.** By steps 1 and 2, stage 5 has a node w ∉ {a, v}. There τ_5 = 0, and q_5 = 0 because q lives on T. So d_3(5) = 0 by (R3), and (D4) reads d_4(5) = z_3 (Aq)_5 = z_3 q_3 x_3, with z_3 q_3 = −pa²/4.
- The first two moment equations give m_a = −w²(4w − 9a)/(6a²) and x_4 = 2w²(2w − 3a)/(9a²). q_5 = 0 gives x_3 = m_a a/(2p).
- (D4) becomes (9a³/8)m_a + (27a³/8)x_4 − w⁴/4 = −(w²/4)(w − 3a/2)² = 0.
- So w = v (excluded) or w = 0 (then row 5 = row 1). This sub-case is empty.

**Conclusion.** v = 2a, D_4 lives on N_a ∪ N_{2a}, and Lemma 26.2 with c* = 2a applies. ∎

### 3.4 Shape (α2) is empty [PROOF]

Here s ≠ 0, u ∉ {0, a}, τ_3 = 0, c_4 = a, τ_4 ≠ 0.

**Data from stages 2–4.**
- p = u²/(2a), λ = (4u − 6a)/(3a). (R3) at stage 4 gives r = −s u(3u − 2a)/(2a(u − a)).
- Δτ := τ_4 − τ_2 = −s u²/(2(u − a)) ≠ 0.
- τ = (−a²/2, 0, τ_4); q = (0, −u²a/4, −ra²/2); Aq = (0, 0, −s u²a/4). So D_4 = span(τ, q, Aq).
- (R4a) (c − u)q = θ Aq, θ = (3u − 2a)/u.
- (R4b) τ² = τ_2 τ + y_3 Aq, with y_2 = 0 and y_3 = 2τ_4/(a(u − a)) ≠ 0.
- (D4) d_4 = (a²/2)τ − ((2a² − u²)/a) q − ((u − a)/a) Aq.

**Support.** Aq = (τ² − τ_2τ)/y_3 lives on T ⊂ N_a. Off N_a, (R4a) gives (c − u)q = 0. So **D_4 lives on N_a ∪ N_u.**

**Step 1: stage 5 is not at node u.** There τ_5 = 0 and (Aq)_5 = 0. Write row 5 = row 3 + δ.
- τ gives δ_2 + δ_4 = −δ_3 u/a. (Aq)_5 = 0 gives δ_3 q_3 + δ_4 q_4 = 0.
- For r ≠ 0, this gives δq = −δ_3 u(u − a)(u − 2a)/(2(3u − 2a)).
- (R3): δ_3 u(u − a) = λ δq. For δ_3 ≠ 0 this reduces to 2u(u + a) = 0, so u = −a.
- (D4): δ_3 u(u² − a²) = −((2a² − u²)/a) δq. At u = −a the left side is 0 and the right side is not.
- So δ_3 = 0, then δ_4 = 0 and δ_2 = 0.
- If r = 0 (u = 2a/3), then q_4 = 0 gives δ_3 = 0 directly, and (R3) gives λ δ_4 Δτ = 0 with λ ≠ 0.

In both cases row 5 = row 3.

**Step 2: stage 5 is not dead at a new node.** Let w ∉ {a, u}.
- If w = 0, then x_2 + x_4 = x_3 = 0, q_5 = x_4 Δτ = 0, and row 5 = row 1.
- If w ≠ 0, the elimination of 3.3 step 3 with a and u interchanged gives a(3u − 2a)(2w − 3u) = u²(2w − 3a), so w = 3au/(2a − u). Then Q_{a,u}(w) = 0 becomes 3u(2u − a) = 0, so u = a/2 and w = a, which is excluded.
- If r = 0, then x_3 = 0 forces w = 3a/2, and Q_{a,2a/3}(3a/2) = 3a²/4 ≠ 0.

**Step 3: stage 5 at node a forces u = a/2.** Let c_5 = a, with τ_5 arbitrary, and put m = x_2 + x_4.
- (R3): (F1) (2a(u − a)/3) m + (u(3u − 2a)/3) x_3 − λΔτ x_4 = 0.
- (R4a): (F2) (a²(u − a)/2) m + (ua(3u − 2a)/4) x_3 + [s u²/2 − s a(3u − 2a)²/(4(u − a))] x_4 = 0.

The m and x_3 coefficients of (F2) are 3a/4 times those of (F1). The combination (3a/4)(F1) − (F2) is

s/(4(u − a)) · [(2u − 3a)u² − 2u²(u − a) + a(3u − 2a)²] · x_4 = s a (2u − a) x_4 = 0.

If u ≠ a/2 then x_4 = 0, and (F1) puts (x_2, x_3) on the line t·(r, s). Then τ_5 − τ_2 = tΔτ and (Aq)_5 = t(Aq)_4, and (R4b) gives tΔτ(τ_2 + tΔτ − τ_4) = t(t − 1)Δτ² = 0. So row 5 is row 2 or row 4.

**Conclusion.** u = a/2, D_4 lives on N_a ∪ N_{a/2}, and Lemma 26.2 with c* = a/2 applies. ∎

### 3.5 Theorem 26A and its consequences

**Theorem 26A [PROOF: 3.0–3.4].** Let an explicit method of order ≥ 7 have c_2 ≠ 0, rows 1–5 pairwise distinct, dim D_3 = 2, dim D_4 = 3 and τ supported on stages of node c_2. Then a_43 ≠ 0, stages 3 and 4 are outside supp τ, and the tableau is in shape (α3) of Theorem 24A.

**Corollary 26B [PROOF, given Theorem 13A, Fang's Theorem 1 for the flag, Butcher's bound for distinct rows].** At 12 stages with order 9 and D(1):
- (a) Row z = 0 (M = m = 1 by 24E, which rests on Fang's Theorem 2 and 22A): only (Z3) is left.
- (b) Rows M = 1 with m = 1 (all of z = 1; part of z ≥ 2): (α3).
- (c) Rows M = 0 with m = 1 (all of z = 1, 2, 3; part of z ≥ 4): (α3) with T ⊂ Z. For z = 1 this is configuration (α), by 24D.
- (d) The shapes of the 13-stage sets are not touched: the theorem needs dim D_4 = 3.

**Proposition 26C (m = 2) [PROOF, given Theorem 22A as stated].** Theorem 22A says D_4 = span(τ_a, τ_b, τ²) lives on supp τ, on nodes a ≠ b. Then:
- (a) Every stage outside supp τ is dead and has stage order 4.
- (b) b ∉ {2a, a/2}; otherwise Lemma 26.2 applies. Its proof only needs D_4 to vanish off N_a ∪ N_b.
- (c) Let i_0 ≥ 6 be the first stage after stage 1 outside supp τ (22A puts stages 2–5 in supp τ). Its row meets only nodes 0, a, b. So c_{i_0} = 0 with zero sums over N_a and N_b, or c_{i_0} is a real root of Q_{a,b}. The second alternative needs (2a − b)(a − 2b) > 0, that is b/a < 1/2 or b/a > 2.

This applies to the leaves (L2) and (K) and to M = 0 with m = 2. There every weighted stage has stage order 4, and the weighted nodes other than 0 start at a root of Q_{a,b}.

**Why (α3) is not closed by the same idea [remark].** In (α3) the relation (c − u)q = θAq links q and Aq without pinning their support. In configuration (α) for example, q is spread over at least seven nodes (session 1). A dead-stage argument needs the b-side there.

## 4. Computations to run

**Script AB: exact check of the algebra of sections 3.1–3.4.** Nothing below has been run.

*Purpose.* With c_2 = 1 it rebuilds stages 1–5 in shapes (α1) and (α2), derives the relations (R3), (R4a), (R4b), (D4) from stages 2–4, and tests each step of 3.3 and 3.4 by Gröbner bases with saturation, and Lemma 26.1 directly. `empty(polys, nz, gens)` is true iff the polynomials have no common zero with nz ≠ 0.

```python
import sympy as sp

p, s, u, v, w, x2, x3, x4, T, mm = sp.symbols('p s u v w x2 x3 x4 T mm')
a_, c_ = sp.symbols('a c')
R = sp.Rational
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def empty(polys, nz, gens):
    polys = [num(e) for e in polys]
    polys = [e for e in polys if e != 0]
    G = sp.groebner(polys + [num(1 - T*nz)], *gens, T, order='grevlex')
    return G.exprs == [1]

def setup(u_, v_, w_, p_, r_, s_):
    # c_2 = 1; stage i has index i-1; row 5 = (w - x2 - x3 - x4, x2, x3, x4)
    c = sp.Matrix([0, 1, u_, v_, w_])
    A = sp.zeros(5, 5)
    A[1, 0] = 1
    A[2, 0], A[2, 1] = u_ - p_, p_
    A[3, 0], A[3, 1], A[3, 2] = v_ - r_ - s_, r_, s_
    A[4, 0], A[4, 1], A[4, 2], A[4, 3] = w_ - x2 - x3 - x4, x2, x3, x4
    pw = lambda k: c.applyfunc(lambda z: z**k)
    tau = A*c - pw(2)/2
    q = A*tau
    Aq = A*q
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    mu = d3[1]/tau[1]
    lam = (d3[2] - mu*tau[2])/q[2]
    th = (v_ - u_)*q[3]/Aq[3]
    y2 = (tau[2]**2 - tau[1]*tau[2])/q[2]
    y3 = (tau[3]**2 - tau[1]*tau[3] - y2*q[3])/Aq[3]
    z1 = d4[1]/tau[1]
    z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    F = dict(tau=tau[4], q=q[4], Aq=Aq[4], d3=d3[4], d4=d4[4],
             R3=d3[4] - mu*tau[4] - lam*q[4],
             R4a=(w_ - u_)*q[4] - th*Aq[4],
             R4b=tau[4]**2 - tau[1]*tau[4] - y2*q[4] - y3*Aq[4],
             D4=d4[4] - z1*tau[4] - z2*q[4] - z3*Aq[4])
    G = dict(tau3=tau[2], tau4=tau[3], R3at4=d3[3] - mu*tau[3] - lam*q[3],
             th=th, y2=y2, y3=y3, z3=z3, lam=lam)
    return F, G

# ---------- Lemma 26.1
det = sp.Matrix([[a_, c_, w**2/2], [a_**2, c_**2, w**3/3], [a_**3, c_**3, w**4/4]]).det()
quad = 3*w**2 - 4*(a_ + c_)*w + 6*a_*c_
check('L26.1 determinant', sp.expand(det - a_*c_*(c_ - a_)*w**2*quad/12) == 0)
check('L26.1 discriminant', sp.expand(sp.discriminant(quad, w) - 8*(2*a_ - c_)*(a_ - 2*c_)) == 0)
check('L26.1 double roots', sp.expand(quad.subs(c_, 2*a_) - 3*(w - 2*a_)**2) == 0
      and sp.expand(quad.subs(c_, a_/2) - 3*(w - a_)**2) == 0)
check('L26.1 one node: w = 0',
      empty([mm*a_ - w**2/2, mm*a_**2 - w**3/3, mm*a_**3 - w**4/4], a_*w, [mm, a_, w]))

# ---------- shape (alpha1): c_3 = 1, stage 4 off T at node v
r1 = v**2*(1 + p - v)/(2*p)
s1 = v**2*(v - 1)/(2*p)
n1 = p*v*(v - 1)
g = [x2, x3, x4, p, v]

F, G = setup(1, v, 1, p, r1, s1)                      # stage 5 at node a = 1
check('a1 data: tau_4 = 0, R3 at stage 4', num(G['tau4']) == 0 and num(G['R3at4']) == 0)
check('a1 constants theta, y2, z3',
      sp.simplify(G['th'] + (2*v - 3)) == 0 and sp.simplify(G['y2'] - (1 - 2*p)) == 0
      and sp.simplify(G['z3'] - (v - 1)) == 0)
check('a1 support factor',
      sp.simplify(G['y2']*G['th'] + G['y3']*(c_ - 1) - (1 - 2*p)*(2*v - 3)*(c_ - v)/(v - 1)) == 0)
E = [F[k] for k in ('R3', 'R4a', 'D4', 'R4b')]
check('a1 step 1: x3 = 0', empty(E, n1*x3, g))
check('a1 step 1: x4 = 0', empty(E, n1*x4, g))
check('a1 step 1: x2 in {0, p}', empty(E, n1*x2*(x2 - p), g))

F, G = setup(1, v, v, p, r1, s1)                      # stage 5 at node v
E = [F[k] for k in ('tau', 'R3', 'R4a', 'D4')]
check('a1 step 2: x4 = 0 unless v = 2', empty(E, n1*(v - 2)*x4, g))
check('a1 step 2: x4 = 0 gives row 4',
      empty(E + [x4], n1*num(x3 - s1), g) and empty(E + [x4], n1*num(x2 - r1), g))

F, G = setup(1, v, w, p, r1, s1)                      # dead stage 5 at node w
E = [F[k] for k in ('tau', 'd3', 'd4', 'q', 'Aq')]
check('a1 step 3: no dead stage at w not in {0, v}', empty(E, n1*w*(w - v), g + [w]))
E0 = [e.subs(w, 0) for e in E]
check('a1 step 3: dead at node 0 is the zero row', all(empty(E0, n1*xx, g) for xx in (x2, x3, x4)))

v0 = R(3, 2)                                          # sub-case v = 3a/2
F, G = setup(1, v0, w, p, r1.subs(v, v0), s1.subs(v, v0))
check('a1 step 4: theta = y3 = 0 at v = 3/2', sp.simplify(G['th']) == 0 and sp.simplify(G['y3']) == 0)
E = [F[k] for k in ('tau', 'q', 'R3', 'D4')]
check('a1 step 4: no stage 5 at w not in {0, 3/2}', empty(E, p*w*(2*w - 3), [x2, x3, x4, p, w]))

# ---------- shape (alpha2): stage 3 off T at node u, stage 4 in T (c_4 = 1)
p2 = u**2/2
r2 = -s*u*(3*u - 2)/(2*(u - 1))
n2 = s*u*(u - 1)
g = [x2, x3, x4, s, u]

F, G = setup(u, 1, u, p2, r2, s)                      # stage 5 at node u
check('a2 data', num(G['tau3']) == 0 and num(G['R3at4']) == 0 and sp.simplify(G['y2']) == 0
      and sp.simplify(G['th'] - (3*u - 2)/u) == 0
      and sp.simplify(G['lam'] - (4*u - 6)/3) == 0
      and sp.simplify(G['y3'] - 2*G['tau4']/(u - 1)) == 0
      and sp.simplify(G['z3'] + (u - 1)) == 0)
E = [F[k] for k in ('tau', 'Aq', 'R3', 'D4')]
check('a2 step 1: row 5 = row 3',
      empty(E, n2*x3, g) and empty(E, n2*x4, g) and empty(E, n2*(2*x2 - u**2), g))

F, G = setup(u, 1, w, p2, r2, s)                      # dead stage 5 at node w
E = [F[k] for k in ('tau', 'd3', 'd4', 'q', 'Aq')]
check('a2 step 2: no dead stage at w not in {0, u, 1}', empty(E, n2*w*(w - u)*(w - 1), g + [w]))
E0 = [e.subs(w, 0) for e in E]
check('a2 step 2: dead at node 0 is the zero row', all(empty(E0, n2*xx, g) for xx in (x2, x3, x4)))

F, G = setup(u, 1, 1, p2, r2, s)                      # stage 5 at node a = 1
E = [F[k] for k in ('R3', 'R4a', 'D4', 'R4b')]
comb = sp.cancel(R(3, 4)*F['R3'] - F['R4a'])
check('a2 step 3: (3a/4) F1 - F2 = s (2u - 1) x4', sp.simplify(comb - s*(2*u - 1)*x4) == 0)
check('a2 step 3: x4 = 0 unless u = 1/2', empty(E, n2*(2*u - 1)*x4, g))
check('a2 step 3: then row 2 or row 4',
      empty(E + [x4], n2*x3*(x3 - s), g)
      and empty(E + [x4, x3], n2*x2, g)
      and empty(E + [x4, x3 - s], n2*num(x2 - r2), g))

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* Every line prints PASS and the last line is `ALL PASS`.

*Refuting outcomes.*

| Failing line | What it invalidates |
|---|---|
| L26.1 | Lemma 26.1, hence Lemma 26.2 and all of Theorem 26A |
| a1 data, constants, support | the relations of 3.3, or the statement that D_4 lives on N_a ∪ N_v |
| a1 step 1, 2, 3, 4 | the corresponding step of 3.3; a failure in step 2 or 3 removes c_4 = 2c_2 and the emptiness of (α1) |
| a2 data, step 1, 2, 3 | the corresponding part of 3.4, and the emptiness of (α2) |

*Caveat.* The sign in "(3a/4) F1 − F2" depends on how the script orients (R4a). If only that line fails while "x4 = 0 unless u = 1/2" passes, compare `comb` with −s(2u − 1)x4 before concluding anything.

*Not covered by the script.* Section 3.2 (shape (β)) is a short linear argument, and Lemma 26.2 is an induction; neither needs a computation.

*Still pending from earlier sessions:* Scripts I, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, AA. Script AA's lines A(i)–A(iii) and B(i)–B(iii) test the same facts as steps 1–3 here by a different route, so running both is a useful cross-check.


---

<!-- session 27, 2026-12-10 11:18, 15 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof. Shape (α3) is not closed, but two pieces are finished.

- **Theorem 27A (rows only).** In shape (α3), c_4 = 2c_3 in every row of the case table. Stage 5 is either the twin of stage 4 (outside T, c_5 = c_4), or lies in T, and then c_2 = c_4 = 2c_3 ("locked"). A T-stage at position 5 or 6 always forces the lock.
- **Theorem 27B (row M = 1, z = 0, generic branch).** If stages 5, 6 ∉ T and c_6 ≠ 2c_3, then T = {2, k}, where k is the last stage with node ≠ 1, and b_k = −b_2. The D(2) defect Δ_2 sits on those two stages only, row k is a·e_1 + y·(b∘q), and 𝒩 = b∘D_4. This is the two-stage shape of the 13-stage "third set", with stage 2 as one of the two stages. It is rigid, and it is not shown empty.

**Notation** (sessions 13–26). 12 stages, order 9, D(1), no equal rows. Flag: dim D_2, D_3, D_4 = 1, 2, 3 (Theorem 13A plus Fang's strict growth).
- T = supp τ, m = number of node values on T. Shape (α3), which is all of m = 1 by Theorem 26A: T ⊂ N_a with a = c_2; stages 3, 4 ∉ T; a_43 ≠ 0; τ = −(a²/2)·1_T; q = Aτ; D_4 = span(1_T, q, Aq).
- u = c_3, v = c_4. New: Y_i = a·Σ_{j∈T} a_ij, so q = −(a/2)Y; ε_i = 0 on T and 1 off T; Σ′ is a sum over columns j ∉ T; P(t) = −t²(t − 2u)/(2u).
- N_j = Ann(E_j), n_j = dim N_j; 𝒩 = rows of N_4 vanishing at stage 12 (dim 3); κ_4 = b∘K(c) − e_1, K = 630·D.
- G_r(x) = (1 − x) − (1 − x^r)/r; with D(1), Δ_r(i) = Σ_{l>i} b_l (c_l^{r−1} − 1) a_li + b_i G_r(c_i).

**Established before** (unchanged): Theorem D; 8E, 9B; 13A (re-proved in 17); 14.1, 14A, 14B; 15A, 16A, 16E; 19A, 19B; 20A, 20B; 21A; 22A, 22C; 23A–23D; 24A, 24D; 26.1, 26.2, 26A, 26C.

**Established this session.**
- **Session 26 [CHECKED]** (details in section 2): Lemmas 26.1, 26.2, the exhaustiveness of the four shapes, the data and support statements of (α1) and (α2), step 2 of (α1). No error.
- **Lemma 27.1 [PROOF].** In (α3) the level-4 relations are the row system (U1)–(U4) of section 3.1. The system contains a only through c_i = a at T-stages.
- **Theorem 27A [PROOF, given the flag and rows 1–6 distinct].** As in the headline, with all rows 5 and 6 explicit (section 3.2). For a non-T stage 6 with c_6 ≠ 2u, the row is unique and Y_6 = P(c_6).
- **Lemma 27.2 [PROOF, via Lemma 26.2].** If a ∈ {u, 2u}, then q is nonzero at a stage whose node is outside {u, 2u}.
- **Theorem 27B [PROOF, given Theorems 13A, 26A, Lemma N of session 4].** As in the headline. Also: a ≠ 1; q vanishes on T and at every stage ≥ k; dim D_5 = 5 and c·D(c) ∈ D_5; N_5 = span(b∘1_T, b∘q); N_6 = ℝΔ_2; N_7 = 0; Δ_3 and Δ_4 in closed form.
- **Corollary 27C [PROOF].** The row M = 1, z = 0 with D(1) is one of three leaves:
  - **(P)** the shape of Theorem 27B;
  - **(Zℓ)** locked: c_2 = c_4 = 2c_3 with stage 5 or 6 in T;
  - **(Zt)** stages 5, 6 ∉ T with c_4 = c_5 = c_6 = 2c_3.

**Where 12 stages is used.** In dim D_4 = 3 (27A), and in 27B through n_5 = 6 − dim D_5 + π_5 ≥ 2 and dim 𝒩 = 3. At 13 stages dim D_4 = 4 in every known set, so nothing here touches them.

**Status table (draft for G; under D(1) unless said).**

| Row | Status |
|---|---|
| M ≥ 3; M = 2 with z ∉ {2, 3}; M = 1 with z ≥ 6; M = 0 with z = 0 or z ≥ 8 | excluded by Fang |
| M = 2, z = 2, 3 | empty: proof (15A, 19A, 19B, 20A, 21A; given Fang's Theorem 2) |
| M = 0, z = 1, distinct weighted nodes | empty: proof (Theorem D; also without D(1)) |
| M = 0, z = 1, repeated node | open: configuration (α) = (α3) with T = {2}; systems of sessions 5–8 (Script I) |
| M = 0, z = 2, W_3 = 0 | empty: proof (two proofs) |
| M = 0, z = 2, 3 | open: m = 1 forced; (α3) with T ⊂ Z; Theorem 27A |
| M = 0, z ≥ 4, m = 1 | open: (α3); Theorem 27A |
| M = 0, z ≥ 4, m ≥ 2 | open: W_4 = 0, b_2 = b_3 = b_4 = 0; 14B (m ≥ 3), 22A and 26C (m = 2) |
| M = 1, z = 0 | open: leaves (P) (rigid), (Zℓ), (Zt) |
| M = 1, z ≥ 1, m = 1 | open: (α3); Theorem 27A |
| M = 1, m = 2 | empty except leaves (L2) (z = 2, five τ-values, six weighted nodes) and (K) (one cancelling pair, z = 3, 4, 5); 26C applies |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S empty; rest open (20B) |
| any row, Δ_1 ≠ 0 | open (item F); Theorem D and Lemmas 15.1, 16D need no D(1) |

**Agenda status.** R, A, B, C, D, E1: settled. D2: open (configuration (α)). E2, E3: in progress as in the table. F: unchanged. G: draft table above.

**Plan (four sessions left).** 28: carry the mechanism of 27B to (α3) with zero weights, and try leaf (P). 29: M = 0 with m ≥ 2, and F remarks. 30: G. 31: G final and buffer.

**Where session 28 should start.**
1. Leaf (P). Stages 3..k−1 satisfy the row theory of configuration (α) with e_2 replaced by 1_T: D_5 = span(1_T, q, cq, c²q, A(cq)) and c·D(c) ∈ D_5. So Corollary 7B and Theorems 8B–8D should apply to non-T rows 7 and 8. The new information is on the b-side: b∘q = (Δ_2 A)/(α b_k y) kills degree ≤ 5 and is carried by stages 3..k−1 only. Either it has seven distinct nodes (then k = 11 and q ≠ 0 at each of c_3, c_4, c_6, …, c_10), or all its node sums vanish. Count unknowns against equations in both.
2. (α3) with zero weights. The steps of 27B that divide by b_i need replacing: N_5 ⊇ b∘D_3 has dimension 2 only if q ≠ 0 on a weighted stage outside T and T has a weighted stage. For M = 0 (T ⊂ Z), b∘1_T = 0 and Δ_2 takes its place (sessions 5 and 9).
3. Leaves (Zℓ), (Zt): rows 5, 6 are explicit in section 3.2; find the replacement for Λ, which needs the twin {4, 5} outside T.

```json
{"session": 27, "item": "E2+E3",
 "verdict": "Session 26 re-derived (Lemmas 26.1, 26.2, data/support of (alpha1),(alpha2), one elimination), no error. New, shape (alpha3) (= all of m=1): Theorem 27A, rows only: c_4 = 2 c_3 always; stage 5 is the twin of stage 4 or lies in supp tau, and a supp-tau stage at position 5 or 6 forces c_2 = c_4 = 2 c_3; unified row system free of c_2. Theorem 27B, row M=1, z=0 with D(1), generic branch (stages 5,6 off supp tau, c_6 != 2 c_3): supp tau = {2,k} with k the last stage of node != 1, b_k = -b_2, Delta_2 on these two stages only, row k = a e_1 + y (b∘q), N_4^0 = b∘D_4, dim D_5 = 5, N_7 = 0; a rigid third-set-like shape, not shown empty. Row z=0 now has three leaves. Hand proofs, nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: configuration (alpha) open", "E": "in progress: rows M=2 empty under D(1); m=1 is shape (alpha3) with c_4 = 2c_3 (27A); row M=1 z=0 reduced to leaves (P), (Zl), (Zt) (27B); M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced (20B); M=0 m>=2 open with W_4=0", "F": "in progress: unchanged", "G": "in progress: draft status table in the STATE of session 27"},
 "next": "leaf (P) and (alpha3) with zero weights, then M=0 with m>=2, then G", "all_settled": false}
```

## 2. Check of the previous session

Session 26's main claim is Theorem 26A: for m = 1 the shapes (β), (α1), (α2) are empty, given the flag and distinct rows.

**[CHECKED] Lemma 26.1.** I recomputed the determinant: after taking a, c, w² out of the columns it is (c − a)(w²/4 − (a + c)w/3 + ac/2). The discriminant of Q_{a,c} is 16(a + c)² − 72ac = 8(2a − c)(a − 2c), and the two double-root cases are as stated.

**[CHECKED] Lemma 26.2.** The induction is sound: a stage with node outside {a, c*} is dead, so it has stage order 4 with its row on nodes {0, a, c*}, and Lemma 26.1 returns it to {0, a, c*}. The ending (Σ b ℓ(c)² = 0 against ∫ℓ² > 0, degree ≤ 6) is correct.

**[CHECKED] Section 3.0.** (R3), the value of λ, and the exhaustiveness of the four shapes.

**[CHECKED] Shape (α1).** I recomputed the data s = v²(v − a)/(2ap), q_4, (Aq)_4, y_2 = a − 2p, and the support bracket (a − 2p)(2v − 3a)(c − v)/(a(v − a)). I recomputed all of step 2: δ_3, δq, δ(Aq), and the factor δ_4 v²(v − a)(v − 2a)/a.

**[CHECKED] Shape (α2).** The data r = −s u(3u − 2a)/(2a(u − a)) and Δτ = −s u²/(2(u − a)).

**Read, not recomputed.** Steps 1, 3, 4 of (α1) and steps 1–3 of (α2). Their logic is sound; their algebra is what Script AB tests.

**No error found.** One remark: Theorem 26A's conclusion is used below in the form "s ≠ 0 and τ_3 = τ_4 = 0". The possibility c_3 = a with τ_3 = 0 (p = a/2) is part of (α3) and is covered by section 3.

## 3. Work

### 3.0 Setting and data of (α3)

An explicit tableau with a = c_2 ≠ 0, rows 1–6 pairwise distinct, dim D_3 = 2, dim D_4 = 3, T = supp τ ⊂ N_a, τ_3 = τ_4 = 0, s = a_43 ≠ 0. No order condition and no weight is used until section 3.3.

**Data [PROOF].** Write p = a_32, r = a_42.
- p ≠ 0 and u ≠ 0 (26, Fact 0), and τ_3 = 0 gives p = u²/(2a).
- (R3) is d_3 = (2a/3)τ + λq with λ = (4u − 6a)/(3a).
- τ_4 = 0 and (R3) at stage 4 give ra + su = v²/2 and 2ura + 3su² = v³. Hence s = v²(v − u)/u² and r = v²(3u − 2v)/(2au). So v ≠ 0 and v ≠ u.
- On stages 2, 3, 4: τ = (τ_2, 0, 0), q = τ_2(0, p, r), Aq = τ_2(0, 0, sp). These are independent, so D_4 = span(τ, q, Aq) and restriction to {2, 3, 4} is injective (Theorem 14A).
- τ² ∈ D_4 equals τ_2 τ on {2, 3, 4}, so τ = τ_2·1_T. Hence (Ac)_i = 0 on T.
- Reading (c − u)q and d_4 off stages 2, 3, 4 gives
  - (R4a) (c − u)q = θ·Aq with θ = (3u − 2v)/u;
  - (D4) d_4 = (a²/2)τ + ((u² − 2a²)/a)q + ((v − u)/a)Aq.

  For (D4) at stage 4: r a u²/2 + s u³ − v⁴/4 = −v²(v − u)²/4 and (Aq)_4 = −a v²(v − u)/4.

### 3.1 Lemma 27.1 (the row system)

**Lemma 27.1 [PROOF].** With Y_i = a·Σ_{j∈T} a_ij (so q = −(a/2)Y, Y_2 = 0, Y_3 = u²/2, Y_4 = v²(3u − 2v)/(2u)) and (AY)_i = Σ_j a_ij Y_j, every stage i satisfies

- (U1) Y_i + Σ′ a_ij c_j = ε_i c_i²/2
- (U2) (2u/3) Y_i + Σ′ a_ij c_j² = ε_i c_i³/3
- (U3) u (c_i − u) Y_i = (3u − 2v)(AY)_i
- (U4) (u²/2) Y_i + ((v − u)/2)(AY)_i + Σ′ a_ij c_j³ = ε_i c_i⁴/4

Conversely, these four with ε_i ∈ {0, 1} (and c_i = a when ε_i = 0) are all the level-4 conditions on row i.

*Proof.* Σ_j a_ij c_j^k = a^{k−1} Y_i + Σ′ a_ij c_j^k.
- (U1) is τ_i = ε_i·0 + (1 − ε_i)τ_2.
- (U2): d_3(i) = aY_i + Σ′ a_ij c_j² − c_i³/3 and λq_i = (a − 2u/3)Y_i. For i ∈ T the term (2a/3)τ_2 = −a³/3 cancels −c_i³/3.
- (U3) is (R4a).
- (U4) is (D4), where (a²/2)τ_2 = −a⁴/4 cancels on T.
- D_4 is generated by D_3, cD_3, AD_3, τ² and d_4, so there are no other level-4 conditions. ∎

The system is homogeneous (c ↦ c/u, A ↦ A/u, Y ↦ Y/u²). From here on **u = 1**, and for a row I write x_j for its entries.

### 3.2 Theorem 27A (stages 5 and 6)

**Theorem 27A [PROOF].** In (α3):
- (i) v = 2u. Hence θ = −1, Aq = (u − c)∘q, a_42 = −2u²/a, a_43 = 4u, Y_4 = −2u², and (U3), (U4) become (c_i − u)Y_i = −(AY)_i and (u/2)(2u − c_i)Y_i + Σ′ a_ij c_j³ = ε_i c_i⁴/4.
- (ii) Stage 5 is one of:
  - **(a) twin**: 5 ∉ T, c_5 = 2u, row 5 = (ψ/a, 4(1 − ψ)/3, (ψ + 2)/6) with ψ = Y_5 ≠ −2 (at u = 1);
  - **(b) locked**: 5 ∈ T, a = 2u, row 5 = (3ξ, −8ξ, ξ) with ξ ≠ 0.
- (iii) If stage 6 ∈ T, then a = 2u, a_65 = 0, and row 6 = (3η, −8η, η, 0).
- (iv) If stage 6 ∉ T with node w:
  - w ∉ {0, u};
  - for w ≠ 2u the row is unique, with Y_6 = P(w) ≠ 0;
  - for w = 2u, a_65 = 0 and (x_2, x_3, x_4) = (−1, 4, 0)·(2/a) + η(3, −8, 1)·(2/a)-normalised as in the proof.

*Proof of (i), (ii).* Stage 5 has columns 2, 3, 4, with Y = a x_2 and (AY)_5 = x_3/2 + x_4 v²(3 − 2v)/2.

**5 ∉ T, node w.**
- (U1), (U2) give x_3 = w²(w − 1) − v(3v − 2)x_4 and Y = w²(3 − 2w)/2 + 3v(v − 1)x_4.
- (U3) becomes w²(w − 1)(v − w) + v(v − 1)(3w + v − 2v²) x_4 = 0.
- (U4) becomes w²(w − 1)(v − w) − 2v²(v − 1)(v − 2) x_4 = 0.
- Their difference is 3v(v − 1)(w − v) x_4 = 0.
- If x_4 = 0, then w ∈ {0, 1, v} and row 5 equals row 1, 3 or 4 respectively.
- So w = v and x_4 ≠ 0, and then (U4) gives v = 2. With v = w = 2 the row is as stated; ψ = −2 is x_4 = 0.

**5 ∈ T (c_5 = a, ε = 0).**
- (U1), (U2) give x_3 = −v(3v − 2)x_4 and Y = 3v(v − 1)x_4, so (AY)_5 = −v(v² − 1)x_4.
- (U3) becomes v(v − 1)(3a + v − 2v²) x_4 = 0.
- (U4) becomes −v²(v − 1)(v − 2) x_4/2 = 0.
- If x_4 = 0, the row is (a, 0, 0, 0), which is row 2.
- So v = 2 and a = v(2v − 1)/3 = 2.

Either way v = 2u, which is (i). ∎

*Proof of (iii), (iv).* With v = 2, put m for the sum of the entries of row 6 in the non-T columns of node 2.

**Configuration (a)** (columns: 2 ∈ T; 3 at node 1; 4, 5 at node 2; Y_4 = −2, Y_5 = ψ; m = x_4 + x_5).
- (U1), (U2), (U4) are three linear equations in (Y, x_3, m) with rows (1, 1, 2), (2/3, 1, 4), ((2 − c_6)/2, 1, 8) and determinant 2 − c_6.
- *6 ∈ T, a ≠ 2:* Y = x_3 = m = 0. (U3) reads 0 = 2x_4 − ψx_5 = −(2 + ψ)x_5, so the row is row 2. Contradiction.
- *6 ∈ T, a = 2:* Y = 6m, x_3 = −8m, and (U3) gives (2 + ψ)x_5 = 0.
- *6 ∉ T, w ≠ 2:* the solution is Y = −w²(w − 2)/2 = P(w), x_3 = w²(w − 1)/3, m = w²(w − 1)/12. (U3) gives (ψ + 2)x_5 = w²(w − 1)(w − 2)/2. For w = 0 this is row 1 and for w = 1 it is row 3.
- *6 ∉ T, w = 2:* Y = 6m − 2, x_3 = 4 − 8m, and (U3) gives (2 + ψ)x_5 = 0.

**Configuration (b)** (a = 2; columns 2, 5 ∈ T with Y_5 = 6ξ; 3 at node 1; 4 at node 2; Y = 2(x_2 + x_5); m = x_4).
- The same three equations hold.
- (U3) gives 6ξx_5 = 0 for a stage at node 2, in T or not.
- For w ≠ 2 it gives 12ξx_5 = w²(w − 1)(w − 2), with Y = P(w). ∎

**Remarks.**
- [CHECKED] For T = {2} this is session 4's configuration (α): rows 3–5 and Proposition 6 agree with the formulas above.
- In the locked case every stage at node 2u among stages 2–6 has (x_2 + T-part, x_3, x_4) = ε(−1, 4, 0) + η(3, −8, 1), with ε = 0 on T and ε = 1 off T. The two kinds of stage at the node c_2 differ only by ε.
- Level 4 gives nothing more: rows 7, 8, … have more unknowns than (U1)–(U4).

**Lemma 27.2 [PROOF].** If a ∈ {u, 2u}, then q ≠ 0 at some stage with node outside {u, 2u}.
*Proof.* Otherwise D_4 = span(1_T, q, cq) vanishes at every stage with node outside {u, 2u} ⊇ {a}, and Lemma 26.2 confines all nodes to {0, u, 2u}. ∎

### 3.3 Theorem 27B (row M = 1, z = 0, generic branch)

**Setting.** 12 stages, order 9, D(1), every b_i ≠ 0, m = 1 (this is the whole row z = 0, by 24E and 26B). Hypothesis **(H)**: stages 5, 6 ∉ T and c_6 ≠ 2u. By Theorem 27A, stages 3, 4, 5, 6 are outside T with nodes u, 2u, 2u, c_6 pairwise distinct apart from the twin, and q_3, q_4, q_6 are nonzero.

**Theorem 27B [PROOF].** Under (H):
1. dim D_5 = 5, D_5 = span(1_T, q, cq, c²q, g) with g = A(cq), c·D(c) ∈ D_5, and N_5 = span(b∘1_T, b∘q).
2. Δ_2 = α·b∘1_T with α = (1 − a)²/2 ≠ 0. So D(2) holds on every column outside T. Also a ≠ 1, 12 ∉ T, and k := max T is the last stage with node ≠ 1.
3. q = 0 on T.
4. Δ_2 A = β′·b∘q with β′ ≠ 0; q_j = 0 for all j ≥ k; 𝒩 = b∘D_4.
5. T = {2, k} and b_k = −b_2.
6. Row k is a·e_1 + y·(b∘q) with y ≠ 0, and β′ = α b_k y.
7. Δ_3 = b∘(G_3(a)1_T + f_3 q) and Δ_4 = b∘(G_4(a)1_T + (f_40 + f_41 c)q).
8. N_6 = ℝΔ_2 and N_7 = 0.

*Proof.*

**Step 1.** Let Λ(w) = w_4 q_5 − w_5 q_4. Λ kills 1_T (4, 5 ∉ T) and every f(c)∘q (c_4 = c_5). From the rows of Theorem 27A, (A(cY))_4 = 2u⁴ and (A(cY))_5 = −2u²(u² + 2ψ)/3, so

Λ(g) = (a²/4)·(−(2u⁴/3)(ψ + 2u²)) ≠ 0.

Suppose x1_T + f(c)q + γg = 0 with deg f ≤ 2. Λ gives γ = 0; stage 2 gives x = 0 (q_2 = 0); stages 3, 4, 6 give f = 0. So dim D_5 ≥ 5.

For the upper bound:
- E_5 = P_5(c) + D_5, because an expression minus its interpretation at c is a defect.
- There are at least six distinct nodes. Otherwise the node polynomial t(t − 1)r(t), with r a cubic, would be orthogonal to cubics, and p = r contradicts that.
- A polynomial p of degree ≤ 5 with p(c) ∈ D_5 has p(0) = 0 and ∫p t^k = 0 for k ≤ 3, so p ∝ tD(t): π_5 ≤ 1.
- Hence n_5 = 6 − dim D_5 + π_5.
- b∘1_T ∈ N_6 and b∘q ∈ N_5 (products of defects, degree ≤ 8), and they are independent because all weights are nonzero. So n_5 ≥ 2.

Therefore dim D_5 ≤ 4 + π_5 ≤ 5, and equality holds throughout.

**Step 2.** Δ_2 ∈ N_6 ⊂ N_5 and cΔ_2 ∈ N_5. Write Δ_2 = b∘(α1_T + βq). Then cΔ_2 − aΔ_2 = βb∘(c − a)q ∈ N_5 forces β(c − a)q ∈ span(1_T, q), so β = 0. Lemma N gives α ≠ 0.
- c_12 = 1 and Δ_2(12) = 0, so 12 ∉ T.
- At the last stage k_0 with node ≠ 1, the top identity gives Δ_2(k_0) = b_{k_0}(1 − c_{k_0})²/2 ≠ 0. So k_0 ∈ T, a ≠ 1, α = (1 − a)²/2, and k_0 = max T.

**Step 3.** 1_T∘q ∈ D_5 (degree 2 + 3). Write it as x1_T + f(c)q + γg. Λ(1_T∘q) = 0 gives γ = 0; stages 3, 4, 6 (outside T) give f = 0; stage 2 gives x = 0.

**Step 4.** Δ_2 A ∈ N_5, so Δ_2 A = b∘(α′1_T + β′q), and (Δ_2A)(j) = αΣ_{t∈T, t>j} b_t a_tj.
- At j = k it vanishes, and q_k = 0, so α′ = 0.
- Let i* be the highest stage outside T with node ≠ 1 (stages 3, 4 show one exists). Every l > i* with c_l ≠ 1 is in T. So Δ_2(i*) = 0 reads (a − 1)Σ_{t∈T, t>i*} b_t a_{t i*} = −b_{i*}(1 − c_{i*})²/2 ≠ 0. Hence (Δ_2A)(i*) ≠ 0 and β′ ≠ 0.
- (Δ_2A)(j) = 0 for j ≥ k gives q_j = 0 there. In particular q_12 = 0.
- So the 3-dimensional space b∘D_4 vanishes at stage 12 and equals 𝒩.

**Step 5.** By step 3 every element x1_T + f(c)q of D_4 is constant on T. So two stages t, t′ ∈ T agree on E_4 = P_4(c) + D_4, and e_t − e_t′ ∈ 𝒩 = b∘D_4. Write e_t − e_t′ = b∘(x1_T + f(c)q) with deg f ≤ 1. Outside T, f(c)q = 0 at stages 3, 4, so f = 0, and e_t − e_t′ = x·b∘1_T. Hence T = {t, t′}. Since b·τ = 0 and b_2 ≠ 0, |T| ≥ 2. So T = {2, k} and b_k = −b_2.

**Step 6.** b∘1_T = b_k(e_k − e_2) ∈ N_6, so stages 2 and k agree on E_6. For v ∈ E_5, (Av)_k = (Av)_2 = a v_1. So A_k − a e_1 ∈ N_5, say x b∘1_T + y b∘q. Its entry at k is 0, so x = 0; y ≠ 0 because rows 2 and k differ. Then Δ_2 A = α b_k(A_k − A_2) = α b_k y·b∘q.

**Step 7.** Δ_3 ∈ N_5 ∩ 𝒩 and Δ_4 ∈ 𝒩 = b∘D_4. Their values at stage k are b_k G_r(a), and q_k = 0.

**Step 8.** N_6 C ⊂ N_5. If N_6 = N_5, then b∘cq ∈ span(b∘1_T, b∘q), which is false. So N_6 = ℝΔ_2. If N_7 ≠ 0, then N_7 = N_6 and Δ_2 A ∈ N_6 = ℝ b∘1_T. But Δ_2A = β′b∘q ≠ 0, which is not a multiple of b∘1_T. So N_7 = 0. ∎

**Consequences in leaf (P) [PROOF].**
- For l > k: c_l = 1, the stage is dead (stage order 4), and Y_l = 0 gives a_lk = −a_l2.
- At i*: y b_k(1 − a)q_{i*} = (1 − c_{i*})²/2 and f_3 q_{i*} = (1 − c_{i*})²(1 + 2c_{i*} − 3a)/6. So Δ_3 = (2(2 + a)/3)Δ_2 + νΔ_2A with ν = 2(1 + 2c_{i*} − 3a)/(3(1 − a)).
- μ = b∘q is carried by stages 3..k−1 and kills polynomials of degree ≤ 5. Either it meets seven distinct nodes (then k = 11 and q ≠ 0 at stage 3, at stage 4 or 5, and at stages 6..10), or all its node sums vanish (then stage 3 and stage 6 each have a same-node partner in supp q).
- Row k satisfies (U1)–(U4) and agreement on E_6 automatically: these are b·(c^n q) = 0, b·q² = 0 and b·(q∘Av) = 0. So no contradiction arises from row k alone.

**[CONJECTURE]** Leaf (P) is empty. The evidence is only that its row side on stages 3..k−1 is that of configuration (α), which sessions 5–8 found heavily constrained.

**Sanity at 13 stages.** In the third set Δ_2 = δ(e_11 − e_12) and dim D_4 = 4, so Theorem 27B's hypotheses (dim D_4 = 3, all weights nonzero) fail there. Step 1's count n_5 ≥ 2 ⇒ dim D_5 ≤ 5 becomes dim D_5 ≤ 6 at 13 stages, which the known sets attain.

### 3.4 Corollary 27C

**Corollary 27C [PROOF, given 24E and 26B for "row z = 0 is (α3)"].** A 12-stage method of order 9 with D(1) and all weights nonzero is in leaf (P), or has c_2 = c_4 = 2c_3 with stage 5 or 6 in T (Zℓ), or has stages 5, 6 ∉ T with c_4 = c_5 = c_6 = 2c_3 (Zt).

*Proof.* By Theorem 27A, either stage 5 or 6 is in T (then locked), or both are outside T. In the latter case (H) holds, unless c_6 = 2u. ∎

In (Zℓ), Lemma 27.2 says q meets a node outside {u, 2u}. In (Zt), rows 5 and 6 are both of the form (−1, 4, 0) + η(3, −8, 1) with different parameters, and a_65 = 0.

## 4. Computations to run

**Script AC: exact check of Theorem 27A and of Λ(g) in Theorem 27B.** Nothing below has been run.

*Purpose.* With c_3 = 1 it builds stages 1–6 of shape (α3), derives the relations (R3), (R4a), (D4) from stages 2–4, and tests each claim of section 3.2 by Gröbner bases with saturation. `empty(polys, nz, gens)` is true iff the polynomials have no common zero with nz ≠ 0.

```python
import sympy as sp

a, v, w, T, psi, xi = sp.symbols('a v w T psi xi')
x2, x3, x4, y2, y3, y4, y5 = sp.symbols('x2 x3 x4 y2 y3 y4 y5')
R = sp.Rational
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def empty(polys, nz, gens):
    polys = [num(e) for e in polys]
    polys = [e for e in polys if e != 0]
    G = sp.groebner(polys + [num(1 - T*nz)], *gens, T, order='grevlex')
    return G.exprs == [1]

def build(nodes, rows):
    # rows[i-1] = entries of stage i+1 in columns 2, 3, ...; column 1 from the row sum
    n = len(nodes)
    c = sp.Matrix(nodes)
    A = sp.zeros(n, n)
    for i in range(1, n):
        r = rows[i - 1]
        for j, e in enumerate(r):
            A[i, j + 1] = e
        A[i, 0] = nodes[i] - sum(r)
    pw = lambda k: c.applyfunc(lambda z: z**k)
    tau = A*c - pw(2)/2
    q = A*tau
    Aq = A*q
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    g = A*sp.Matrix([c[i]*q[i] for i in range(n)])
    mu = d3[1]/tau[1]
    lam = (d3[2] - mu*tau[2])/q[2]
    th = (c[3] - c[2])*q[3]/Aq[3]
    z1 = d4[1]/tau[1]
    z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    def rel(i, inT):
        t = tau[i] - tau[1] if inT else tau[i]
        return [t, d3[i] - mu*tau[i] - lam*q[i],
                (c[i] - c[2])*q[i] - th*Aq[i],
                d4[i] - z1*tau[i] - z2*q[i] - z3*Aq[i]]
    return dict(tau=tau, q=q, g=g, th=th, z3=z3, rel=rel)

# ---------- part 1: general v, stage 5
p3 = 1/(2*a)
r4 = v**2*(3 - 2*v)/(2*a)
s4 = v**2*(v - 1)
nz = a*v*(v - 1)
g5 = [x2, x3, x4, a, v, w]

B = build([0, a, 1, v, w], [[], [p3], [r4, s4], [x2, x3, x4]])
check('data: tau_3 = tau_4 = 0, R3 at stage 4, theta, z3',
      num(B['tau'][2]) == 0 and num(B['tau'][3]) == 0
      and all(num(e) == 0 for e in B['rel'](3, False))
      and sp.simplify(B['th'] - (3 - 2*v)) == 0
      and sp.simplify(B['z3'] - (v - 1)/a) == 0)
E = B['rel'](4, False)
check('5 off T: x4 (w - v) = 0', empty(E, nz*x4*(w - v), g5))
check('5 off T: x4 != 0 forces v = 2', empty(E, nz*x4*(v - 2), g5))
check('5 off T: x4 = 0 forces w in {0, 1, v}', empty(E + [x4], nz*w*(w - 1)*(w - v), g5))
for wv, t2, t3, nm in ((0, 0, 0, 'row 1'), (1, p3, 0, 'row 3'), (v, r4, s4, 'row 4')):
    E0 = [e.subs(w, wv) for e in E] + [x4]
    check('5 off T: x4 = 0 gives ' + nm,
          empty(E0, nz*num(x2 - t2), g5[:5]) and empty(E0, nz*num(x3 - t3), g5[:5]))

B = build([0, a, 1, v, a], [[], [p3], [r4, s4], [x2, x3, x4]])
E = B['rel'](4, True)
gT = [x2, x3, x4, a, v]
check('5 in T: x4 != 0 forces v = 2', empty(E, nz*x4*(v - 2), gT))
check('5 in T: x4 != 0 forces a = 2', empty(E, nz*x4*(a - 2), gT))
check('5 in T: x4 = 0 is row 2', empty(E + [x4], nz*x2, gT) and empty(E + [x4], nz*x3, gT))

# ---------- part 2: v = 2, configuration (a) (twin), stage 6
row5 = [psi/a, 4*(1 - psi)/3, (psi + 2)/6]
head = [[], [p3], [-2/a, 4], row5]
g6 = [y2, y3, y4, y5, a, psi]
n6 = a*(psi + 2)

B = build([0, a, 1, 2, 2, a], head + [[y2, y3, y4, y5]])
check('(a) row 5 satisfies the relations', all(num(e) == 0 for e in B['rel'](4, False)))
check('(a) Lambda(g) = -a^2 (psi + 2)/6',
      sp.simplify(B['g'][3]*B['q'][4] - B['g'][4]*B['q'][3] + a**2*(psi + 2)/6) == 0)
E = B['rel'](5, True)
check('(a) 6 in T forces a = 2', all(empty(E, n6*(a - 2)*yy, g6) for yy in (y2, y3, y4, y5)))
E2 = [e.subs(a, 2) for e in E]
check('(a) 6 in T, a = 2: row (3 eta, -8 eta, eta, 0)',
      all(empty(E2, (psi + 2)*f, [y2, y3, y4, y5, psi]) for f in (y5, y2 - 3*y4, y3 + 8*y4)))

B = build([0, a, 1, 2, 2, w], head + [[y2, y3, y4, y5]])
E = B['rel'](5, False)
check('(a) 6 off T, w != 2: Y_6 = P(w)',
      empty(E, n6*(w - 2)*(2*a*y2 + w**2*(w - 2)), g6 + [w]))
check('(a) 6 off T, w = 2: a_65 = 0', empty([e.subs(w, 2) for e in E], n6*y5, g6))

# ---------- part 3: configuration (b) (locked, a = 2, stage 5 in T), stage 6
headb = [[], [R(1, 4)], [-1, 4], [3*xi, -8*xi, xi]]
gb = [y2, y3, y4, y5, xi]
B = build([0, 2, 1, 2, 2, 2], headb + [[y2, y3, y4, y5]])
check('(b) row 5 satisfies the relations', all(num(e) == 0 for e in B['rel'](4, True)))
check('(b) 6 in T: a_65 = 0', empty(B['rel'](5, True), xi*y5, gb))
check('(b) 6 off T at node 2: a_65 = 0', empty(B['rel'](5, False), xi*y5, gb))
B = build([0, 2, 1, 2, 2, w], headb + [[y2, y3, y4, y5]])
E = B['rel'](5, False)
check('(b) 6 off T, w != 2: unique row',
      empty(E, xi*(w - 2)*(4*(y2 + y5) + w**2*(w - 2)), gb + [w])
      and empty(E, xi*(w - 2)*(12*xi*y5 - w**2*(w - 1)*(w - 2)), gb + [w]))

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* Every line prints PASS and the last line is `ALL PASS`.

*Refuting outcomes.*

| Failing line | What it invalidates |
|---|---|
| data | the formulas of section 3.0 (s, r, θ, z_3) |
| any "5 off T" line | Theorem 27A(i),(ii)(a): c_4 = 2c_3 and the twin |
| any "5 in T" line | Theorem 27A(ii)(b): the lock c_2 = c_4 = 2c_3 |
| (a) 6 in T | Theorem 27A(iii) |
| (a) 6 off T | Theorem 27A(iv), hence q_6 ≠ 0 in Theorem 27B |
| (a) Lambda(g) | step 1 of Theorem 27B (dim D_5 ≥ 5), hence all of 27B |
| any (b) line | the description of the locked rows; Theorems 27A(i),(ii) and 27B are unaffected |

*Not covered by the script.* Steps 2–8 of Theorem 27B are linear algebra on rows and need no computation. They rest on Theorem 13A (dim 𝒩 = 3) and on Lemma N.

*Still pending from earlier sessions:* Scripts I, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB. Script AB (session 26) should be run before Script AC, because Theorem 27A starts from Theorem 26A.


---

<!-- session 28, 2026-12-10 11:32, 14 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof unless labelled otherwise. Leaf (P) (row M = 1, z = 0, generic branch, with D(1)) is not closed, but it is now cut down to three sub-leaves.

- **Theorem 28A.** In (P) the second τ-stage is stage 11 (k = 10 is impossible), at most two of the stages 1, 3, …, 10 share a node, and c_10 ≠ 1.
- **Theorem 28B.** The twin functional Λ = q_5e_4 − q_4e_5 has a closed representation: one quartic U = (1 − t)V, where V is a reproducing kernel depending only on c_3, and one linear f, with U(c_i) + f(c_i)q_i = 0 on the simple stages. b_1 depends on c_3 alone.
- **Dichotomy.** Either (P1) b∘q is spread over seven distinct nodes, or (P2) all its node sums vanish. In (P2), f = 0 and stages 3, 6, …, 10 sit on the roots of U, two per node, so c_3 is confined to finitely many values.
- **Proposition 28C.** Sessions 5, 7 and 8's row statements ((R5), (E1), (E2), rigid row 7, relation (T6)) are re-derived by hand, rows only, so they hold in every (α3) tableau.
- **Corollary 28D.** Sub-leaf (P2a) (c_7 ≠ c_6) reduces to three exact gcd computations (Script AD).

**Notation** (sessions 13–27). 12 stages, order 9, D(1), no equal rows; dim D_2, D_3, D_4 = 1, 2, 3.
- T = supp τ; shape (α3) (all of m = 1): T on node a = c_2, stages 3, 4 ∉ T, τ = −(a²/2)1_T, q = Aτ, D_4 = span(1_T, q, cq), Aq = (u − c)q.
- u = c_3, τ̂ = 2u = c_4 (the twin node; "τ̂" avoids a clash with the defect τ).
- Y = −(2/a)q, G = A(cY), P(t) = −t²(t − 2u)/(2u), Γ(t) = t²(t − u)(t − 13u/6), π(t) = t(t − u)(t − 2u).
- ρ_i = Y_i − P(c_i); ζ_i = Σ_{6≤j<i} a_ij π(c_j).
- 𝒩 = rows of N_4 = Ann(E_4) vanishing at stage 12 (dim 3); μ = b∘q; G_r(x) = (1 − x) − (1 − x^r)/r.
- Leaf (P) (Theorem 27B): all b_i ≠ 0; stages 5, 6 ∉ T; c_6 ≠ 2u; T = {2, k}; b_k = −b_2; q = 0 on T and at stages ≥ k; stages above k have node 1; 𝒩 = b∘D_4; dim D_5 = 5; row k = a·e_1 + yμ.
- New: I = {3, 6, 7, 8, 9, 10}; δ = q_5 − q_4 ≠ 0; K_3(t, s) = reproducing kernel of the cubics in L²([0,1], t(1−t)dt); V(t) = δτ̂K_3(t, τ̂); U = (1 − t)V; ω = y·b_11(1 − a).

**Established before** (unchanged): Theorem D; 8E, 9B; 13A (re-proved in 17); 14.1, 14A, 14B; 15A, 16A, 16E; 19A, 19B; 20A, 20B; 21A; 22A, 22C; 23A–23D; 24A; 26A; 27A, 27B, 27C.

**Established this session.**
- **Session 27 [CHECKED]:** data of (α3), Lemma 27.1, both eliminations for stage 5, the polynomial row 6, Λ(g), steps 1–8 of Theorem 27B. No error.
- **Lemma 28.1 [PROOF]** (any 12-stage method of order 9 with D(1) and dim D_4 = 3): on stages 2..12 the rows annihilating D_4 are exactly b∘U(c) + n, deg U ≤ 4, n ∈ 𝒩, uniquely.
- **Lemma 28.2 [PROOF]** (leaf (P)): for stages off T other than stage 12 that share a node, the vectors (1, q_i) are independent. So at most two share a node, with different q.
- **Fact Rd [PROOF; exact check in Script AD]:** no two roots of the Radau quartic D are in ratio 2 : 1.
- **Theorem 28A [PROOF]**, **Theorem 28B [PROOF]**: as in the headline; details in 3.3–3.4.
- **Proposition 28C [PROOF; re-derives 5C, 7A, 7B, 8C].**
- **Corollary 28D [PROOF of the reduction; emptiness NEEDS COMPUTATION].**
- **Relation (Q9) [PROOF]:** q_9(1 − c_10)³ = q_10(1 − c_9)²(1 + 2c_9 − 3c_10), with q_10 ≠ 0.

**Where 12 stages is used.** In 𝒩 = b∘D_4 (dim 𝒩 = 3 = dim D_4) and in Lemma 28.1 (5 + 3 = 11 − 3). No known 13-stage set has dim D_4 = 3, so nothing here touches them.

**Status table (draft for G; under D(1) unless said).**

| Row | Status |
|---|---|
| M ≥ 3; M = 2, z ∉ {2, 3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded by Fang |
| M = 2, z = 2, 3 | empty: proof (15A, 19A, 19B, 20A, 21A; given Fang's Theorem 2) |
| M = 0, z = 1, distinct weighted nodes | empty: proof (Theorem D; also without D(1)) |
| M = 0, z = 1, repeated node | open: configuration (α) = (α3) with T = {2}; sessions 5–8; Prop. 28C re-derives its row side |
| M = 0, z = 2, W_3 = 0 | empty: two proofs |
| M = 0, z = 2, 3 | open: m = 1 forced; (α3) with T ⊂ Z; 27A |
| M = 0, z ≥ 4, m = 1 | open: (α3); 27A |
| M = 0, z ≥ 4, m ≥ 2 | open: W_4 = 0, b_2 = b_3 = b_4 = 0; 14B, 22A, 26C |
| M = 1, z = 0 | open: (P1) explicit overdetermined system; (P2a) Script AD; (P2b) finite node data; (Zℓ) c_2 = c_4 = 2c_3 with stage 5 or 6 in T; (Zt) c_4 = c_5 = c_6 = 2c_3 |
| M = 1, z ≥ 1, m = 1 | open: (α3); 27A |
| M = 1, m = 2 | empty except (L2) (z = 2, five τ-values) and (K) (one cancelling pair, z = 3, 4, 5) |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S empty; rest open (20B) |
| any row, Δ_1 ≠ 0 | open (item F); Theorem D, Lemmas 15.1, 16D need no D(1) |

**Agenda.** R, A, B, C, D, E1: settled. D2: open. E2, E3: in progress as in the table. F: unchanged. G: draft table above.

**Plan (three sessions left).** 29: (P2b), or the transfer of 28B to (α3) with zero weights; short F remarks. 30: G in full (table, ansätze with counts). 31: G final and buffer. If the meter shows fewer sessions, session 29 writes G.

**Where session 29 should start.**
1. (P2b): c_7 = c_6, a_76 ≠ 0. Stages 3, 6, …, 10 lie on roots of U, two per node. u is a root of K_3(u, 2u) or u = 1; c_6 is another root. One of 8, 9, 10 is at node u; stage 10 has q_10 ≠ 0, hence a partner. Use (E1), (E2) on rows 8–10 and (Q9); if c_10 = u and q_8 = q_9 = 0, then (Q9) gives c_9 ∈ {1, (3u − 1)/2}.
2. Zero weights. Lemma 28.1 and Proposition 28C hold as stated. Theorem 28B needs 𝒩 in closed form; for M = 0, 𝒩 ∋ Δ_2, cΔ_2, c²Δ_2 (sessions 5–6).
3. (Zℓ), (Zt): Proposition 28C's derivation needs a polynomial row 6; redo 3.5 with row 6 of twin type.

```json
{"session": 28, "item": "E2",
 "verdict": "Session 27 re-derived (data of (alpha3), row system, stage-5 eliminations, all eight steps of Theorem 27B), no error. New in leaf (P) (row M=1, z=0, generic branch, D(1)): the second tau-stage is stage 11 (stage 10 impossible: five-node Radau count plus 'no two Radau nodes in ratio 2:1'); at most two of the stages 1,3..10 share a node; c_10 != 1; twin functional in closed form (quartic U = (1-t) x reproducing kernel depending on c_3 only, linear f, U(c_i) + f(c_i) q_i = 0 on simple stages, b_1 a function of c_3). Dichotomy: (P1) b∘q spread on seven nodes, an explicit overdetermined system; (P2) all node sums zero, then f = 0 and stages 3,6..10 sit two per node on the roots of U (finitely many node sets); sub-leaf (P2a) reduced to three exact gcd computations (script). Sessions 5/7/8's row statements (R5), (E1), (E2), rigid row 7, (T6) re-derived by hand. Leaf (P) not closed. Nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: configuration (alpha) open; its row side re-derived (28C)", "E": "in progress: rows M=2 empty under D(1); row M=1 z=0 reduced to (P1), (P2a: script), (P2b), (Zl), (Zt); M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced (20B); M=0 m>=2 open with W_4=0; (alpha3) with zero weights open", "F": "in progress: unchanged", "G": "in progress: draft status table in the STATE of session 28"},
 "next": "(P2b) or zero-weight transfer of 28B, then G in session 30", "all_settled": false}
```

## 2. Check of the previous session

Session 27's main claims are Theorem 27A (c_4 = 2c_3; twin or lock) and Theorem 27B (the shape of leaf (P)).

**[CHECKED] Data of (α3).** From τ_3 = τ_4 = 0 and d_3 = (2a/3)τ + λq I recomputed p = u²/(2a), λ = (4u − 6a)/(3a), s = v²(v − u)/u², r = v²(3u − 2v)/(2au), θ = (3u − 2v)/u, and in (D4) the stage-4 value −v²(v − u)²/4 with (Aq)_4 = −av²(v − u)/4.

**[CHECKED] Lemma 27.1 and stage 5.** With u = 1 I recomputed both eliminations for 5 ∉ T:
- (U3): w²(w − 1)(v − w) + v(v − 1)(3w + v − 2v²)x_4 = 0;
- (U4): w²(w − 1)(v − w) − 2v²(v − 1)(v − 2)x_4 = 0;
- difference: 3v(v − 1)(w − v)x_4 = 0.

Hence w = v = 2. I also recomputed the polynomial row 6: Y = P(w), x_3 = w²(w − 1)/3, x_4 + x_5 = w²(w − 1)/12, (ψ + 2)x_5 = w²(w − 1)(w − 2)/2.

**[CHECKED] Theorem 27B.**
- Step 1: G_4 = 2, G_5 = −(2 + 4ψ)/3 at u = 1, so Λ(G) = −(2/3)(ψ + 2) ≠ 0.
- Steps 2–8: read line by line. Each is linear algebra on N_5 = span(b∘1_T, b∘q) and 𝒩, and each holds.

**Two remarks, no consequence.**
- Step 4's claim "b∘D_4 vanishes at stage 12" needs (Aq)_12 = 0; this holds because Aq = (u − c)q.
- The bound π_5 ≤ 1 needs no count of nodes: a polynomial of degree ≤ 5 vanishing on all nodes is itself a polynomial defect, covered by the same integral argument.

**Read, not recomputed:** Theorem 27A(iii) and the locked rows (configuration (b)).

## 3. Work

### 3.1 Lemma 28.1 (the annihilator of D_4)

**Lemma 28.1 [PROOF].** Take 12 stages, order 9, D(1) (so c_12 = 1, b_12 ≠ 0) and dim D_4 = 3. A row ρ on stages 2..12 annihilates D_4 iff ρ = b∘U(c) + n with deg U ≤ 4 and n ∈ 𝒩. The pair (U, n) is unique, and U(1) = ρ_12/b_12.

*Proof.*
- Both kinds annihilate D_4: b·(c^m w) = 0 for m ≤ 4 (order conditions), and 𝒩 ⊂ N_4.
- Suppose b∘U(c) + n = 0 on stages 2..12. Stage 12 gives U(1) = 0.
- Pair with c·p(c), deg p ≤ 3. This vector lies in E_4, so n kills it, and stage 1 contributes nothing. What is left is ∫_0^1 tU(t)p(t)dt = 0.
- So tU is orthogonal to cubics, hence U = kD, and U(1) = 0 gives k = 0. Then n = 0 on stages 2..12, and n·1 = 0 gives n_1 = 0.
- The sum is direct, of dimension 5 + 3 = 8 = 11 − dim D_4. ∎

In leaf (P), 𝒩 = b∘D_4. So **every row annihilating D_4 is b∘(U(c) + x·1_T + f(c)q) on stages 2..12, with deg U ≤ 4 and deg f ≤ 1.**

### 3.2 Lemma 28.2 (separation)

**Lemma 28.2 [PROOF].** In leaf (P), let S be a set of stages off T, not containing stage 12, sharing one node. Then the vectors (1, q_i), i ∈ S, are linearly independent. So |S| ≤ 2, and two such stages have different q.

*Proof.*
- Let ρ ≠ 0 be supported on S with ρ·1 = 0 and ρ·q = 0. Then ρ kills P_4(c) and D_4 = span(1_T, q, cq), hence E_4. Since ρ_12 = 0, ρ ∈ 𝒩 = b∘D_4.
- Write ρ = b∘(x1_T + f(c)q), deg f ≤ 1. Stage 2 gives x = 0, so f ≠ 0 and f(c_l)q_l = 0 for every l ∉ S.
- Stages 3, 4, 6 have q ≠ 0 and pairwise distinct nodes u, 2u, c_6 (Theorem 27A). At least two of them have a node different from that of S, so they are outside S. Then f has two roots, so f = 0. Contradiction. ∎

Consequences: none of the stages 6..10 has node 2u; at most one has node u; at most one of 7..10 has node c_6; at most one of 3..10 has node 0.

### 3.3 Theorem 28A (the second τ-stage is stage 11)

**Fact Rd [PROOF].** Put Q = 126D = 126t⁴ − 280t³ + 210t² − 60t + 5.
- Signs: Q(0), Q(1/8) > 0; Q(1/5), Q(1/4), Q(2/5) < 0; Q(9/20), Q(1/2) > 0; Q(4/5), Q(9/10) < 0; Q(1) = 1 > 0.
- So the four roots lie one each in (1/8, 1/5), (2/5, 9/20), (1/2, 4/5), (9/10, 1).
- Then 2ξ_1 ∈ (1/4, 2/5) and 2ξ_2 ∈ (4/5, 9/10), which contain no root, and 2ξ_3, 2ξ_4 > 1. ∎

**Theorem 28A [PROOF, given Theorem 27B].** In leaf (P), k = 11.

*Proof.*
- *k ≥ 10.* Two stages among k+1, …, 11 would share node 1, lie off T and have q = 0, against Lemma 28.2.
- *k = 10, step 1.* Stages 11 and 12 have node 1 and D_4 vanishes at both, so e_11 − e_12 annihilates D_4. By Lemma 28.1 it equals b∘(U(c) + w) with w ∈ D_4. Stages 11 and 12 give b_11U(1) = 1 and b_12U(1) = −1, so b_11 = −b_12.
- *Step 2.* μ lives on stages 3..9 and μ·c^n = 0 for n ≤ 5. These seven stages have at most six node values (4 and 5 share one), so every node sum of μ vanishes.
  - q_3 ≠ 0 gives a partner of stage 3 at node u. It is not 4, 5 (node 2u) or 6 (c_6 ≠ u), so it is in {7, 8, 9}.
  - q_6 ≠ 0 gives a partner at node c_6 in {7, 8, 9}.
  - Call ν the node of the third stage of {7, 8, 9}.
- *Step 3.* The weights at node a cancel on T and those at node 1 cancel on {11, 12}. So the aggregated quadrature measure is supported in {0, u, 2u, c_6, ν}.
- A rule exact to degree 8 needs five points. Five points including 0 force the node polynomial t·D(t). Then u and 2u are both roots of D, against Fact Rd. ∎

From here on k = 11: T = {2, 11}, b_11 = −b_2, row 11 = a·e_1 + yμ, a_{11,j} = y·b_j·q_j, and μ lives on stages 3..10.

### 3.4 Theorem 28B (the twin representation and the dichotomy)

**Theorem 28B [PROOF].** In leaf (P):

1. There are x ∈ ℝ and f with deg f ≤ 1 such that on stages 2..12
   Λ = q_5e_4 − q_4e_5 = b∘(U(c) + x·1_T + f(c)q), U = (1 − t)V, V = δτ̂K_3(·, τ̂).
   Explicitly:
   - U(c_i) + f(c_i)q_i = 0 for i ∈ I;
   - x = −U(a);
   - b_4(U(τ̂) + f(τ̂)q_4) = q_5 and b_5(U(τ̂) + f(τ̂)q_5) = −q_4.
2. V(τ̂) ≠ 0, and b_1U(0) = ∫_0^1 U − δ. So b_1 is a function of u alone when K_3(0, 2u) ≠ 0.
3. The polynomial t(1 − t)(t − τ̂)V(t) is orthogonal to quadratics. So the interpolatory rule on {0, τ̂, 1} ∪ roots(V) has degree 8 when these are six distinct real points.
4. Exactly one of the following holds.
   - **(P1) spread.** The nodes u, 2u, c_6, …, c_10 are pairwise distinct and every node sum of μ is κ/Π_7′(node) with κ ≠ 0, where Π_7 is their node polynomial. Then q_i ≠ 0 on I and f ≠ 0.
   - **(P2) concentrated.** Every node sum of μ vanishes. Then f = 0, U(c_i) = 0 for all i ∈ I, τ̂ ≠ 1, b_4 = q_5/U(τ̂) and b_5 = −q_4/U(τ̂).
5. c_10 ≠ 1, q_10 ≠ 0 and ω·q_10 = (1 − c_10)²/2.

*Proof.*

(1) Λ kills 1_T (4, 5 ∉ T) and f(c)q (c_4 = c_5), so Lemma 28.1 applies. Stage 12 gives U(1) = 0. For a cubic p, pair with c·p(c):
- left side: τ̂p(τ̂)δ;
- right side: ∫tUp + x(b_2 + b_11)a·p(a) + b·(f(c)c·p(c)q) = ∫tUp. The last term is a defect of degree ≤ 8.

So ∫t(1 − t)V·p = δτ̂p(τ̂) for all cubics p, which defines V. The listed equations are the entries at I, T and {4, 5}.

(2) V(τ̂) = δτ̂K_3(τ̂, τ̂) ≠ 0. Pairing with the vector 1: δ = Σ_{i≥2} b_iU(c_i) + 0 + b·(f(c)q) = ∫U − b_1U(0).

(3) For deg r ≤ 2, the reproducing property applied to (t − τ̂)r gives 0.

(4) μ lives on eight stages with at most seven node values and kills degree ≤ 5, so it is zero as a node measure or is the unique measure on exactly seven nodes.
- In (P1): if f = 0, U would vanish at six distinct nodes.
- In (P2): the partner j of stage 3 (node u, in {7, …, 10} ⊂ I) has q_j ≠ q_3 by Lemma 28.2. Then f(u)q_3 = −U(u) = f(u)q_j gives f(u) = 0. In the same way f(c_6) = 0, so f = 0.
- Then b_4U(τ̂) = q_5 and b_5U(τ̂) = −q_4 ≠ 0, so U(τ̂) ≠ 0 and τ̂ ≠ 1.

(5) Suppose c_10 = 1.
- Column 10 of Δ_2 = 0 reads b_11(a − 1)a_{11,10} = 0, so q_10 = 0. This is impossible in (P1).
- In (P2): stages 10 and 12 agree on E_4, so b_10 = −b_12, as in step 1 of 28A. A further stage j ≤ 9 at node 1 would have q_j ≠ 0 (Lemma 28.2) and node sum b_jq_j ≠ 0, which is excluded.
- So the aggregated weight at node 1 is zero, and the aggregated measure lives on {0, τ̂} ∪ (roots(V)∖{1}), at most five points. It is then the Radau rule, with {τ̂} ∪ roots(V) the four roots of D.
- u is a root of U. If u = 1, then τ̂ = 2 is not a root of D. Otherwise u and 2u are both roots of D, against Fact Rd.

So c_10 ≠ 1, and column 10 of Δ_2 = 0 gives ωq_10 = G_2(c_10). ∎

**Relation (Q9) [PROOF].** Columns 10 and 9 of the identities for Δ_2 = 0 and Δ_3 = b∘(G_3(a)1_T + f_3q), with a_{11,j} = y·b_j·q_j:
- column 10: ωq_10 = G_2(c_10) and f_3q_10 = G_3(c_10) − (1 + a)G_2(c_10);
- column 9: b_10(c_10 − 1)a_{10,9} − ωb_9q_9 + b_9G_2(c_9) = 0 and b_10(c_10² − 1)a_{10,9} − (1 + a)ωb_9q_9 + b_9G_3(c_9) = b_9f_3q_9.

Eliminating a_{10,9}, with θ = (c_10 − a)ω − f_3 and G_3(x) − (1 + y)G_2(x) = (1 − x)²(1 + 2x − 3y)/6:

θq_10 = −(1 − c_10)³/6, θq_9 = −(1 − c_9)²(1 + 2c_9 − 3c_10)/6.

Hence q_9(1 − c_10)³ = q_10(1 − c_9)²(1 + 2c_9 − 3c_10). The node a has dropped out. ∎

### 3.5 Proposition 28C (the row side, re-derived)

The setting uses rows only: an (α3) tableau (Theorem 27A: v = 2u), stages 5, 6 ∉ T, c_6 ∉ {0, u, 2u}, and dim D_5 = 5, so that D_5 = span(1_T, q, cq, c²q, g). I work at u = 1; the statements are homogeneous except (T6). Sums Σ run over the columns named.

**Proposition 28C [PROOF].**

(a) **(R5).** For every stage i ∉ T:
Σ_{j∉T} a_ij c_j⁴ + (2u/5)G_i − (2u/5)(c_i² − 2u²)Y_i = c_i⁵/5.

(b) **(E1), (E2).** Let i ≥ 7 be off T with all columns 6 ≤ j < i off T. Then
- (E1) ζ_i = (u/2)(c_i − 2u)ρ_i;
- (E2) Σ_{6≤j<i} a_ij[(c_j − c_i)π(c_j) + ζ_j] = 0.

(c) **Row 7** (7 ∉ T). If c_7 ∉ {c_6, 2u}, then a_76 = 0 and row 7 is the polynomial row R(c_7), so Y_7 = P(c_7), G_7 = Γ(c_7) and c_7 ∉ {0, u, c_6}. If c_7 = c_6, then a_76 ≠ 0 and ρ_7 ≠ 0.

(d) **(T6).** If c·D(c) ∈ D_5 and rows 6, 7 are polynomial rows, then, with τ̂ = 2u,
D(0)(1 − τ̂/c_6)(1 − τ̂/c_7) = (tD)′(τ̂), that is, τ̂ − c_6 − c_7 = 2c_6c_7(63τ̂³ − 112τ̂² + 63τ̂ − 12).

*Proof.*

(a) Write d_5 = λ_01_T + (ℓ_1 + ℓ_2c + ℓ_3c²)q + ℓ_4g. Off T this reads N_i := Σ′a_ij c_j⁴ − c_i⁵/5 = L(c_i)Y_i + ℓ̃G_i with L quadratic.
- Stage 3: N = −1/5, Y = 1/2, G = 0, so L(1) = −2/5.
- Stage 4: N = −12/5, Y = −2, G = 2.
- Stage 5: N = (4 + 20ψ)/15, Y = ψ, G = −(2 + 4ψ)/3.
- Stages 4 and 5 together give ℓ̃(ψ + 2)/3 = −(2ψ + 4)/15, so ℓ̃ = −2/5 and L(2) = 4/5.
- Stage 6 (polynomial row): N = 5w²(w − 1)/3 − w⁵/5 and G = w²(w − 1)(w − 13/6) = Γ(w). The identity N = (2/5)(w² − 2)P(w) − (2/5)Γ(w) holds identically in w, and P(w) ≠ 0. So L = (2/5)(c² − 2).

(b) Subtract from row i the polynomial row R(w), w = c_i, which satisfies (U1)–(U4) and (R5) identically. The deviations ρ, ξ (column 3), η_4, η_5 (η = η_4 + η_5) and the entries a_ij (j ≥ 6) satisfy:
- (H1) ρ + ξ + 2η + Σa_ijc_j = 0;
- (H2) (2/3)ρ + ξ + 4η + Σa_ijc_j² = 0;
- (H4) ((2 − w)/2)ρ + ξ + 8η + Σa_ijc_j³ = 0;
- (H3) (w − 1)ρ + ξ/2 − 2η_4 + ψη_5 + Σa_ijY_j = 0;
- (H5) ξ + 16η + Σa_ijc_j⁴ + (2/5)[ξ/2 − 4η_4 + 2ψη_5 + Σa_ijc_jY_j] − (2/5)(w² − 2)ρ = 0.

Then:
- (H4) − 3(H2) + 2(H1) is (E1).
- (H1), (H2) give η = ρ/6 − ½Σa_ijc_j(c_j − 1) and ξ = −(4/3)ρ + Σa_ijc_j(c_j − 2).
- Removing η_4, η_5 from (H5) by (H3) and substituting: Σa_ij[c_j⁴ − (36/5)c_j² + (32/5)c_j + (2/5)(c_j − 2)Y_j] = (2/5)(w + 4)(w − 2)ρ.
- With Y_j = P(c_j) + ρ_j, the bracket is (4/5)(c_j + 4)π(c_j) + (2/5)(c_j − 2)ρ_j. By (E1) the right side is (4/5)(w + 4)ζ_i, and (c_j − 2)ρ_j = 2ζ_j by (E1) at row j. This is (E2).

(c) ζ_6 = 0, so (E2) at row 7 is a_76(c_6 − c_7)π(c_6) = 0 with π(c_6) ≠ 0.
- If c_7 ≠ c_6: a_76 = 0, then (E1) gives ρ_7 = 0 (c_7 ≠ 2u), then ξ = η = 0, and (H3) gives (2 + ψ)η_5 = 0. So row 7 = R(c_7). R(0) is row 1 and R(u) is row 3.
- If c_7 = c_6 and a_76 = 0, the same steps give row 7 = row 6. So a_76 ≠ 0, and ρ_7 ≠ 0 by (E1).

(d) Off T, c_iD(c_i) = F(c_i)Y_i + κG_i with F quadratic.
- The twin gives F(τ̂)(Y_4 − Y_5) = κ(G_5 − G_4), hence F(τ̂) = (4u²/3)κ, and then κ = −3D(2u)/u³.
- Θ(t) = tD(t) − F(t)P(t) − κΓ(t) has degree ≤ 5 and vanishes at 0, u, c_6, c_7 (polynomial rows) and at τ̂ (because P(τ̂) = 0 and Γ(τ̂) = −2u⁴/3).
- So Θ = tH with H = D(0)(t − u)(t − τ̂)(t − c_6)(t − c_7)/(2u²c_6c_7), from Θ′(0) = D(0).
- Put S = (D − H)/t = −F(t)(t − τ̂)/(2u) + κ(t − u)(t − 13u/6). Differentiating at τ̂ and using F(τ̂) gives S′(τ̂) = uκ/6 = −2D(τ̂)/τ̂², which is τ̂H′(τ̂) = (tD)′(τ̂). ∎

**[CHECKED]** This reproduces session 5's Proposition 5C, session 7's Theorem 7A and Corollary 7B, and session 8's Γ, H, κ and Theorem 8C. Session 9's correction (the hypothesis c_7 ≠ 2c_3) is needed, in step (c).

In leaf (P), rows 3..10 are off T, c·D(c) ∈ D_5 and c_7 ≠ 2u (Lemma 28.2), so all of (a)–(d) apply there.

### 3.6 Corollary 28D (the three sub-leaves of (P))

**Corollary 28D [PROOF].**

**(P2) in general.**
- The six stages of I lie on roots of U = (1 − t)V, at most two per node, and every stage of I with q ≠ 0 has exactly one partner, with opposite μ.
- u is a root of U, so K_3(u, 2u) = 0 or u = 1. This gives finitely many values, and c_6 is another root.
- q_10 ≠ 0, so stage 10 has a partner.

**(P2a): c_7 ≠ c_6.**
- Row 7 is polynomial, q_7 ≠ 0, and the partners of 3, 6, 7 are the stages 8, 9, 10 in some order. So (c_8, c_9, c_10) is a permutation of (u, c_6, c_7), and u, c_6, c_7 are three distinct roots of U.
- (T6) holds. This leaves three cases, each a univariate system:
  - (A) u, c_6, c_7 are the three roots of V. Then K_3(τ̂/2, τ̂) = 0, and c_6 + c_7, c_6c_7 are rational in τ̂; insert them in (T6).
  - (B1) u = 1, τ̂ = 2; c_6, c_7 are two roots of K_3(·, 2); (T6) at τ̂ = 2.
  - (B2) one of c_6, c_7 equals 1. Then K_3(τ̂/2, τ̂) = 0, the other node is c′ = (τ̂ − 1)/(1 + 2g(τ̂)) with g = 63τ̂³ − 112τ̂² + 63τ̂ − 12, and K_3(c′, τ̂) = 0.
- **[NEEDS COMPUTATION, Script AD]**: (P2a) is empty iff none of the three systems has an admissible real solution. [CONJECTURE] It is empty.

**(P2b): c_7 = c_6.**
- a_76 ≠ 0, and {6, 7} is a pair.
- One of 8, 9, 10 is at node u.
- The other two either share a node, or are simple with q = 0. In the latter case stage 10 is the partner of stage 3, q_8 = q_9 = 0, and (Q9) gives c_9 = 1 or c_9 = (3u − 1)/2.
- Open.

**(P1).**
- The nodes u, 2u, c_6, …, c_10 are distinct, so row 7 is polynomial and (T6) holds.
- The quartic U(t) − (a/2)f(t)P(t) vanishes at u, c_6, c_7.
- q_i = −U(c_i)/f(c_i) and b_i = κ/(q_iΠ_7′(c_i)) on I.
- The weights are also the interpolatory weights on {0, u, 2u, c_6, …, c_10, 1}.
- (Q9) and Theorem 28B(2) hold. ∎

**Count for (P1) (a count, not a proof).** Unknowns: u, c_6, …, c_10, two coefficients of (a/2)f/δ, and κ/δ: nine. Equations: three (the quartic at u, c_6, c_7), (T6), six weight equations, (Q9), the b_1 equation: twelve. Rows 8–10 with (E1), (E2) and the sixth row equation come on top.

**Remark for item G.** If a member of (P1) existed, its ansatz would be: b_i ≠ 0 for all i; c_2 = c_11 = a; c_4 = c_5 = 2c_3; c_12 = 1; b_11 = −b_2; row 11 = a·e_1 + y(b∘q); D(1) everywhere and D(2) on all columns except 2 and 11; rows 3, 6, 7 polynomial.

### 3.7 What transfers to the other rows

- **Lemma 28.1** needs only D(1) and dim D_4 = 3. So in every row under D(1), a functional that kills D_4 is b∘U(c) + n.
- **Proposition 28C** is rows-only. It holds in (α3) for every M and z whenever stages 5, 6 are off T, c_6 ≠ 2u and dim D_5 = 5.
- **Theorem 28B** needs 𝒩 in closed form; this is the piece to redo with zero weights.

## 4. Computations to run

**Script AD: Fact Rd, the kernel K_3, and sub-leaf (P2a).** Nothing below has been run.

*Purpose.*
1. Check the hand identities of 3.5: the two polynomial identities behind (E2), (R5) on the polynomial row, and the two forms of (T6).
2. Check Fact Rd exactly, by the resultant of D(t) and D(2t).
3. Build K_3 and check its reproducing property.
4. Print the candidate values of u in (P2): the real roots of K_3(u, 2u).
5. Decide cases (A), (B1), (B2) of Corollary 28D.

```python
import sympy as sp

R = sp.Rational
t, s, tau, c6, c7, x, c = sp.symbols('t s tau c6 c7 x c')
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

# ---- 1. hand identities of section 3.5 (u = 1)
pi = c*(c - 1)*(c - 2)
check('E2 bracket', sp.expand(c**4 - R(36, 5)*c**2 + R(32, 5)*c
                              - R(1, 5)*c**2*(c - 2)**2 - R(4, 5)*(c + 4)*pi) == 0)
check('E2 rho coefficient', sp.expand(-R(16, 15) + R(8, 3) - R(2, 5)*(x**2 + 2*x - 4)
                                      + R(2, 5)*(x + 4)*(x - 2)) == 0)
P = -x**2*(x - 2)/2
Gam = x**2*(x - 1)*(x - R(13, 6))
check('R5 on the polynomial row', sp.expand(5*x**2*(x - 1)/3 - x**5/5
                                            - R(2, 5)*(x**2 - 2)*P + R(2, 5)*Gam) == 0)
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
g = 63*tau**3 - 112*tau**2 + 63*tau - 12
T6 = tau - c6 - c7 - 2*c6*c7*g
tDp = sp.diff(t*D, t).subs(t, tau)
check('T6 two forms', sp.expand(126*(D.subs(t, 0)*(c6 - tau)*(c7 - tau) - tDp*c6*c7)
                                - 5*tau*T6) == 0)

# ---- 2. Fact Rd
res = sp.resultant(D, D.subs(t, 2*t), t)
print('resultant of D(t), D(2t):', res)
check('Fact Rd: no two Radau nodes in ratio 2:1', res != 0)

# ---- 3. reproducing kernel of cubics for the weight t(1-t)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
check('K3 reproduces cubics',
      all(sp.expand(sp.integrate(sp.expand(t*(1 - t)*K3*t**n), (t, 0, 1)) - s**n) == 0
          for n in range(4)))

def V(z):
    return sp.expand(K3.subs({t: z, s: tau}, simultaneous=True))

# ---- 4. candidate values of u in (P2): K3(u, 2u) = 0
kA = num(V(tau/2))
print('K3(tau/2, tau) numerator:', sp.factor(kA))
realA = sp.Poly(kA, tau).real_roots()
print('real roots tau = 2u:', [sp.N(r, 12) for r in realA])

# ---- 5. cases of Corollary 28D
def report(name, gcdpoly, cand):
    d = sp.Poly(gcdpoly, tau).degree()
    print(name, ': gcd =', sp.factor(gcdpoly))
    if d <= 0:
        check(name + ' has no solution', True)
        return
    adm = []
    for r in sp.Poly(gcdpoly, tau).real_roots():
        vals = [sp.N(e.subs(tau, r), 30) for e in cand]
        print('   tau =', sp.N(r, 15), ' u, c6+c7 / c6, c6*c7 / c7 :', vals)
        adm.append(r)
    check(name + ' has no real solution (inspect printed candidates if FAIL)', len(adm) == 0)

# case (A): tau/2, c6, c7 are the three roots of V
Kt = sp.Poly(V(t), t)
k3, k2, k1, k0 = [Kt.coeff_monomial(t**n) for n in (3, 2, 1, 0)]
s6 = -k2/k3 - tau/2
p6 = -2*k0/(tau*k3)
EA = num(tau - s6 - 2*p6*g)
report('case (A)', sp.gcd(kA, EA), [tau/2, s6, p6])

# case (B2): one of c6, c7 equals 1; the other is c' = (tau-1)/(1+2g)
cp = (tau - 1)/(1 + 2*g)
EB = num(V(cp))
report('case (B2)', sp.gcd(kA, EB), [tau/2, cp, sp.Integer(1)])

# case (B1): u = 1, tau = 2; c6, c7 two distinct roots of K3(., 2)
Kb = lambda z: sp.expand(K3.subs({t: z, s: 2}, simultaneous=True))
quot = sp.cancel((Kb(c6) - Kb(c7))/(c6 - c7))
GB = sp.groebner([Kb(c6), sp.expand(quot), sp.expand(T6.subs(tau, 2))], c6, c7, order='lex')
print('case (B1) Groebner basis:', GB.exprs)
check('case (B1) has no solution', GB.exprs == [1])

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* Every line prints PASS and the last line is `ALL PASS`. Then sub-leaf (P2a) is empty, and leaf (P) is reduced to (P1) and (P2b).

*Refuting or qualifying outcomes.*

| Failing line | Meaning |
|---|---|
| E2 bracket, E2 rho coefficient, R5 | an algebra slip in Proposition 28C(a),(b), hence in row 7 and all of 3.6 |
| T6 two forms | only the second form of (T6) is wrong; the script's case tests use that form and must be redone |
| Fact Rd | Theorem 28A (k = 11) and Theorem 28B(5) lose their proof |
| K3 reproduces cubics | a bug in the script, not in the mathematics |
| case (A), (B1), (B2) | (P2a) is not empty by this argument alone; the printed τ̂, c_6, c_7 are then the finitely many candidate node sets |

For a printed candidate the admissibility conditions are: c_6, c_7 real and distinct, and neither in {0, u, 2u}.

*Not covered by the script.* Lemmas 28.1, 28.2 and Theorems 28A, 28B are linear algebra and node counts.

*Still pending:* Scripts I, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC. Scripts AB and AC should be run before AD, because leaf (P) rests on Theorems 26A and 27A. Script H (session 7) and Script I (session 8) test the statements re-derived in 3.5.


---

<!-- session 29, 2026-12-10 11:44, 12 min -->

## 1. STATE

**Headline.** Nothing was run; everything below is a hand proof unless labelled otherwise. Leaf (P) (row M = 1, z = 0, generic branch, D(1)) is not closed, but its concentrated half (P2) is now reduced to one exact gcd computation (Script AE), both sub-leaves at once.

- **Theorem 29A (pair structure of (P2)).** Stages 3..10 form four pairs at four distinct nonzero nodes X = {2u, u, x_3, x_4}. These nodes are mutually K_3-orthogonal, so ∏_X(t − x) is a quasi-orthogonal quartic Π_γ = Π_0 + γR for the weight t(1 − t). Hence 0 < u < 1. Session 28's cases (B1), (B2) are contained in its case (A). The alternative "two simple stages with q = 0" in (P2b) is empty. Stages 9, 10 never share a node, in all of (P).
- **Theorem 29B (repeat lemma, rows only).** If rows 6..i−1 are polynomial rows, row i has ρ_i·Ψ̃(c_i) = Θ(c_i); this is session 8's Theorem 8D, re-derived. If c_i repeats the node x of a polynomial row and ρ_i ≠ 0, then E(u, x) := 8u⁴D(x) − D(2u)x²(3x² − 15ux + 20u²) = 0.
- **Corollary 29C.** (P2) needs real (γ, u, x) with Π_γ(u) = Π_γ(2u) = Π_γ(x) = 0, x ∉ {0, 2u}, E(u, x) = 0. Here x = c_8 in (P2a) and x = c_6 in (P2b). This is three univariate conditions on u. [NEEDS COMPUTATION: Script AE.] [CONJECTURE] No solution exists, so (P) = (P1).

**Notation** (sessions 13–28; the next session sees only this reply).
- 12 stages, order 9, D(1), no equal rows; dim D_2, D_3, D_4 = 1, 2, 3 (Theorem 13A, re-proved in session 17).
- N_j = Ann(E_j); 𝒩 = rows of N_4 vanishing at stage 12 (dim 3).
- T = supp τ; m = number of node values on T.
- Shape (α3) (= all of m = 1, Theorems 24A, 26A): T on node a = c_2; stages 3, 4 ∉ T; τ = −(a²/2)1_T; q = Aτ; D_4 = span(1_T, q, cq); Aq = (u − c)q; u = c_3, c_4 = 2u =: τ̂ (27A).
- Y = −(2/a)q, G = A(cY), P(t) = −t²(t − 2u)/(2u), Γ(t) = t²(t − u)(t − 13u/6), π(t) = t(t − u)(t − 2u).
- ρ_i = Y_i − P(c_i); ζ_i = Σ_{6≤j<i} a_ij π(c_j); M_i = Σ_{6≤j<i} a_ij c_j π(c_j).
- A "polynomial row" has ρ = 0 and all entries a_ij with j ≥ 6 zero (rows 3, 4, 6 are such).
- Row equations off T (Σ′ over columns off T):
  - (U1) Y_i + Σ′a_ij c_j = c_i²/2;
  - (U2) (2u/3)Y_i + Σ′a_ij c_j² = c_i³/3;
  - (U4) (u(2u − c_i)/2)Y_i + Σ′a_ij c_j³ = c_i⁴/4;
  - (U3) Σ′a_ij Y_j = (u − c_i)Y_i;
  - (R5) Σ′a_ij c_j⁴ + (2u/5)G_i − (2u/5)(c_i² − 2u²)Y_i = c_i⁵/5 (needs dim D_5 = 5);
  - (E1) ζ_i = (u/2)(c_i − 2u)ρ_i; (E2) Σ_{6≤j<i} a_ij[(c_j − c_i)π(c_j) + ζ_j] = 0.
- Sixth equation (needs c·D(c) ∈ D_5): c_iD(c_i) = F(c_i)Y_i + κG_i off T, with F quadratic, κ = −3D(2u)/u³, F(2u) = 4u²κ/3.
- Leaf (P) (Theorems 27B, 28A): all b_i ≠ 0; T = {2, 11}; b_11 = −b_2; q = 0 on T and at stage 12; stages 5, 6 ∉ T; c_6 ∉ {0, u, 2u}; 𝒩 = b∘D_4; N_5 = span(b∘1_T, b∘q); dim D_5 = 5; c·D(c) ∈ D_5; row 11 = a·e_1 + y(b∘q); c_10 ≠ 1; q_10 ≠ 0.
- I = {3, 6, …, 10}; δ = q_5 − q_4 ≠ 0; K_3 = reproducing kernel of cubics for t(1 − t) on [0, 1].
- U = (1 − t)δτ̂K_3(t, τ̂); the twin functional is q_5e_4 − q_4e_5 = b∘(U(c) − U(a)1_T + f(c)q) on stages 2..12 (28B).
- (P1): b∘q spread on seven distinct nodes. (P2): all node sums of b∘q vanish; then f = 0, U(c_i) = 0 on I, τ̂ ≠ 1, b_4 = q_5/U(τ̂), b_5 = −q_4/U(τ̂). (P2a): c_7 ≠ c_6. (P2b): c_7 = c_6.
- New: Π_0 = t⁴ − 2t³ + (4/3)t² − t/3 + 1/42, R = (2t − 1)(7t² − 7t + 1)/4, Π_γ = Π_0 + γR.

**Established before** (unchanged): Theorem D; 8E, 9B; 13A; 14.1, 14A, 14B; 15A, 16A, 16E; 19A, 19B; 20A, 20B; 21A; 22A, 22C; 23A–23D; 24A; 26A; 27A, 27B; 28A, 28B, 28C, Lemmas 28.1, 28.2, relation (Q9).

**Status table (draft for G; under D(1) unless said).**

| Row | Status |
|---|---|
| M ≥ 3; M = 2, z ∉ {2, 3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded by Fang |
| M = 2, z = 2, 3 | empty: proof (15A, 19A, 19B, 20A, 21A; given Fang's Theorem 2) |
| M = 0, z = 1, distinct weighted nodes | empty: proof (Theorem D, also without D(1); algebra checked) |
| M = 0, z = 1, repeated node | open: configuration (α) = (α3) with T = {2}; sessions 5–8, 28C, 29B |
| M = 0, z = 2, W_3 = 0 | empty: two proofs |
| M = 0, z = 2, 3 | open: m = 1 forced (22A), so (α3) with T ⊂ Z |
| M = 0, z ≥ 4, m = 1 | open: (α3) |
| M = 0, z ≥ 4, m ≥ 2 | open: W_4 = 0, b_2 = b_3 = b_4 = 0 (14B, 22A) |
| M = 1, z = 0 | open: (P1) explicit overdetermined system; (P2) reduced to Script AE; (Zℓ) c_2 = c_4 = 2c_3 with stage 5 or 6 in T; (Zt) c_4 = c_5 = c_6 = 2c_3 |
| M = 1, z ≥ 1, m = 1 | open: (α3) |
| M = 1, m = 2 | empty except (L2) (z = 2, five τ-values) and (K) (one cancelling pair, z = 3, 4, 5) |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S empty; rest open (20B) |
| any row, Δ_1 ≠ 0 | open (item F); Theorem D, 8E, Lemmas 15.1, 16D need no D(1) |

**Agenda.** R, A, B, C, D, E1: settled. D2: open. E2, E3: in progress as in the table. F: unchanged. G: draft table above; material for the ansatz in 3.4.

**Plan (about three sessions left).** Session 30 writes G in full: the table, each open leaf with its reduced system, the ansätze with counts, the script priority list. Sessions 31 and 32 are for (Zℓ)/(Zt) or the zero-weight transfer, the F remarks, and the final G.

**Where session 30 should start.** Item G, from the table above and 3.4. For F, collect from Appendix 3: R-F (session 1), Lemma N (session 4), the remark of session 8, Corollary 9C, Lemma 15.1, Lemma 16D.

```json
{"session": 29, "item": "E2",
 "verdict": "Session 28 re-derived (Lemmas 28.1, 28.2, Theorems 28A, 28B, relation (Q9), the G-deviation formula of 28C), no error; its cases (B1),(B2) are not separate cases. New in leaf (P): Theorem 29A, in the concentrated half (P2) the stages 3..10 form four pairs on four mutually K_3-orthogonal nodes {2u,u,x3,x4} = roots of a quasi-orthogonal quartic Pi_0 + gamma R for the weight t(1-t), so 0<u<1; the 'simple stages with q=0' alternative is empty; stages 9,10 never share a node. Theorem 29B (rows only): after polynomial rows, rho_i Psi(c_i) = Theta(c_i) (session 8's row-8 formula re-derived), and a stage repeating the node x of a polynomial row with rho != 0 forces 8u^4 D(x) = D(2u) x^2 (3x^2 - 15ux + 20u^2). Hence all of (P2) reduces to one exact gcd computation (Script AE); conjecturally empty, leaving (P1). Nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "in progress: configuration (alpha) open; row side re-derived (28C, 29B)", "E": "in progress: rows M=2 empty under D(1); row M=1 z=0 reduced to (P1), (P2: Script AE), (Zl), (Zt); M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced (20B); M=0 m>=2 open with W_4=0; (alpha3) with zero weights open", "F": "in progress: unchanged", "G": "in progress: status table in the STATE of session 29, ansatz material in its section 3.4"},
 "next": "G", "all_settled": false}
```

## 2. Check of the previous session

Session 28's main claims are Theorem 28A (the second τ-stage is stage 11), Theorem 28B (the twin representation and the dichotomy (P1)/(P2)), and the reductions of 28C and 28D.

**[CHECKED] Lemma 28.1.** I redid the directness argument: stage 12 gives U(1) = 0, pairing with c·p(c) for cubics p gives tU ⟂ cubics, so U = kD, and D(1) ≠ 0 gives k = 0. The dimensions are 5 + 3 = 11 − 3.

**[CHECKED] Lemma 28.2.** A zero-sum row on S that kills q kills P_4(c) + D_4 = E_4 and vanishes at stage 12, so it is b∘(x1_T + f(c)q). Stage 2 gives x = 0. Two of the stages 3, 4, 6 lie off S with q ≠ 0 at distinct nodes, so f = 0.

**[CHECKED] Theorem 28A.** Read line by line: k ≥ 10 by Lemma 28.2; for k = 10, b_11 = −b_12, all node sums of b∘q vanish, the aggregated rule sits on {0, u, 2u, c_6, ν}, and the five-node Radau rule would need D(u) = D(2u) = 0. Fact Rd: the sign table is consistent with the root locations.

**[CHECKED] Theorem 28B (1), (2), (4), (5).** One implicit step in (5) is filled: ω = y·b_11(1 − a) ≠ 0, because y = 0 would make row 11 equal row 2, and a ≠ 1 because stage 11 is the last stage with node ≠ 1.

**[CHECKED] Relation (Q9).** I rebuilt both column identities from Δ_2 = 0 off T and Δ_3 = b∘(G_3(a)1_T + f_3q). The latter holds because Δ_3 ∈ 𝒩 ∩ N_5 = span(b∘1_T, b∘q). The elimination and the factorisation G_3(x) − (1 + y)G_2(x) = (1 − x)²(1 + 2x − 3y)/6 are correct.

**[CHECKED] Proposition 28C, in part.**
- (R5) on the polynomial row holds identically: both sides equal 5w²(w − 1)/3 − w⁵/5 at u = 1.
- From (H1)–(H3), (E1), (E2) I derived G_i − Γ(c_i) = (c_i² − 15uc_i/4 + 13u²/6)ρ_i − (5/(2u))M_i. This is the formula session 8 states in Theorem 8B, obtained here independently (3.2).
- Not recomputed: step (d), relation (T6).

**Remark on Corollary 28D (not an error).** Cases (B1) and (B2) are not separate. By Theorem 29A(c), u, c_6, c_7 are always the three roots of V, so only case (A) can occur. Script AD stays valid; its (B1), (B2) tests are redundant.

## 3. Work

### 3.1 Theorem 29A (the pair structure of (P2))

A *pair* is two stages i ≠ j off T, other than stage 12, sharing a node, with b_iq_i + b_jq_j = 0. By Lemma 28.2, q_i ≠ q_j, and then q_iq_j ≠ 0. Put σ = b_iq_i² + b_jq_j² = b_iq_i(q_i − q_j) ≠ 0.

**Theorem 29A [PROOF, given Theorems 27B, 28A, 28B].**

(a) In all of leaf (P): c_9 ≠ c_10.

In sub-case (P2):

(b) q_5 ≠ 0, and the stages 3, …, 10 form exactly four pairs, at four distinct nonzero nodes X = {2u, u, x_3, x_4}. So in (P2b) the alternative "two simple stages with q = 0" is empty, and (c_8, c_9, c_10) = (ν, ν, u) or (ν, u, ν), where ν is the fourth node.

(c) K_3(x, y) = 0 for all distinct x, y ∈ X. Equivalently ∏_{x∈X}(t − x) = Π_γ for one real γ.

(d) 0 < u < 1 and u ≠ 1/2. At most one node of X lies outside (0, 1); if u > 1/2 it is 2u.

(e) σ_x·Π_γ′(x) takes the same nonzero value at the four nodes of X.

*Proof.*

(a) Suppose c_9 = c_10 = x. Then x ≠ 1 (28B(5)), and (Q9) reads q_9(1 − x)³ = q_10(1 − x)³, so q_9 = q_10. Lemma 28.2 forbids this.

(b)
- b_4 = q_5/U(τ̂) and b_4 ≠ 0 give q_5 ≠ 0. The node sum of b∘q at τ̂ vanishes, so {4, 5} is a pair.
- Stages 3 and 6 have q ≠ 0 and zero node sums, so each lies in a pair (Lemma 28.2 allows at most two stages per node).
- The vector c^n∘q∘q is a defect of degree 6 + n, so b·(c^n q²) = 0 for n = 0, 1, 2.
- The node measure of b∘q² lives on the pair nodes, because a stage outside every pair has zero node sum, hence q = 0. Its mass at each pair node is σ ≠ 0. A measure with nonzero masses that kills 1, t, t² needs at least four points.
- Eight stages give at most four pairs, so there are exactly four, on four distinct nodes.
- No pair node is 0: stage 1 would be a third stage there, against Lemma 28.2.
- In (P2b) the pairs are {4, 5}, {3, j}, {6, 7} and the remaining two of {8, 9, 10}. By (a) these two are not {9, 10}.

(c) Let {i, j} be the pair at x ∈ X.
- Λ_x = q_je_i − q_ie_j kills 1_T, q and cq, so by Lemma 28.1 and 𝒩 = b∘D_4, on stages 2..12: Λ_x = b∘(U_x(c) + ξ1_T + f_x(c)q), deg U_x ≤ 4, deg f_x ≤ 1.
- Stage 12 gives U_x(1) = 0. Pairing with c·p(c) for cubics p gives ∫tU_xp = (q_j − q_i)x·p(x), exactly as in 28B(1). So U_x = (1 − t)(q_j − q_i)x·K_3(t, x).
- At another pair {i′, j′} at node y ∈ X: U_x(y) + f_x(y)q_{i′} = 0 = U_x(y) + f_x(y)q_{j′}. So f_x(y) = 0 and U_x(y) = 0.
- f_x has three roots, so f_x = 0. And (1 − y)K_3(y, x) = 0.
- If K_3(x, y) ≠ 0 for some x ≠ y, both orderings give x = y = 1, which is absurd. So K_3(x, y) = 0.
- The four functions K_3(·, x), x ∈ X, are then an orthogonal basis of the cubics for the weight t(1 − t). The rule Σ_X f(x)/K_3(x, x) is exact for products of two cubics, so ∏_X(t − x) is orthogonal to quadratics for that weight.
- The monic quartics with this property are Π_0 + γR, where Π_0 and R are the monic multiples of the degree-4 and degree-3 orthogonal polynomials. With z = 2t − 1 these are P_5′(z) and P_4′(z), which gives the stated Π_0 and R.

(d)
- Π_γ changes sign at least three times in (0, 1), so it has four simple real roots, at least three of them in (0, 1).
- u and 2u are both roots. If u ∉ (0, 1), then 2u ∈ (0, 1), so u ∈ (0, 1/2), a contradiction.
- u = 1/2 gives τ̂ = 1, excluded in (P2).

(e) The measure Σ_X σ_xδ_x kills 1, t, t² on four points, so σ_x = const/Π_γ′(x). ∎

**Consequences.**
- u ≠ 1 in (P2), so session 28's case (B1) is void.
- If c_6 or c_7 equals 1, then K_3(1, τ̂) = 0 as well, so case (B2) is a sub-case of (A).
- For each pair, b_i = −W_xq_j/(q_i − q_j), where W_x = b_i + b_j.

### 3.2 Theorem 29B (the repeat lemma; rows only)

**Setting.** An (α3) tableau; stages 5, 6 ∉ T; c_6 ∉ {0, u, 2u}; dim D_5 = 5; c·D(c) ∈ D_5. This holds in leaf (P), and in configuration (α) of row M = 0, z = 1 (Theorem 8A). Put

- Θ(t) = tD(t) − F(t)P(t) − κΓ(t);
- Ψ̃(t) = F(t) − κ(t²/4 + 5ut/4 − 13u²/6);
- E(u, x) = 8u⁴D(x) − D(2u)x²(3x² − 15ux + 20u²).

Θ vanishes at the node of every polynomial row. This is the sixth equation there, with Y = P and G = Γ; row 3 is the polynomial row at u.

**Theorem 29B [PROOF].** Let i ≥ 7 be off T, and let the rows 6, …, i − 1 be off T and polynomial. Then:

(a) M_i = c_iζ_i = (u/2)c_i(c_i − 2u)ρ_i.

(b) G_i = Γ(c_i) − (c_i²/4 + 5uc_i/4 − 13u²/6)ρ_i.

(c) ρ_i·Ψ̃(c_i) = Θ(c_i).

(d) If ρ_i ≠ 0 and c_i = x is the node of one of the polynomial rows 3, 6, …, i − 1, then E(u, x) = 0.

Also E(u, 2u) = 0 identically, and E(u, u) = 8u⁴(D(u) − D(2u)) = −(40u⁵/63)(189u³ − 196u² + 63u − 6).

*Proof.* I work at u = 1, as in 28C; (a) and (b) are homogeneous.

*The general deviation formula.* For a row i ≥ 7 off T with columns 6..i−1 off T, in the notation of 28C(b) (ρ, ξ, η_4, η_5 are the deviations from the polynomial row R(w), w = c_i):
- G_i − Γ(w) = ξ/2 − 4η_4 + 2ψη_5 + Σa_ijc_jY_j.
- (H3) gives −4η_4 + 2ψη_5 = −2(w − 1)ρ − ξ − 2Σa_ijY_j.
- (H1), (H2) give ξ = −(4/3)ρ + Σa_ijc_j(c_j − 2).
- Insert Y_j = P(c_j) + ρ_j, (c_j − 2)P(c_j) = −c_j²(c_j − 2)²/2 and (c_j − 2)ρ_j = 2ζ_j ((E1) at row j).
- Use −½c(c − 2)[1 + c(c − 2)] = −½(c − 1)π(c).
- Result: G_i − Γ(w) = (8/3 − 2w)ρ − ½M_i + ½ζ_i + 2Σa_ijζ_j.
- (E2) gives Σa_ijζ_j = wζ_i − M_i, and (E1) gives ζ_i = ½(w − 2)ρ.
- Hence **G_i − Γ(c_i) = (c_i² − 15uc_i/4 + 13u²/6)ρ_i − (5/(2u))M_i**, which is session 8's formula. [CHECKED]

(a) The rows j < i are polynomial, so ζ_j = 0, and (E2) reads Σa_ij(c_j − c_i)π(c_j) = 0, that is M_i = c_iζ_i. Then use (E1).

(b) Insert (a): w² − 15w/4 + 13/6 − (5/4)w(w − 2) = −w²/4 − 5w/4 + 13/6.

(c) The sixth equation at stage i is c_iD(c_i) = F(c_i)(P(c_i) + ρ_i) + κG_i. Insert (b).

(d) Θ(x) = 0 and ρ_i ≠ 0 give Ψ̃(x) = 0, so F(x) = κ(x²/4 + 5ux/4 − 13u²/6). Insert this in Θ(x) = 0:

xD(x) = κ[(x²/4 + 5ux/4 − 13u²/6)P(x) + Γ(x)] = −κx³(3x² − 15ux + 20u²)/(24u).

(At u = 1 the bracket is x²[−(x − 2)(x²/4 + 5x/4 − 13/6)/2 + (x − 1)(x − 13/6)] = x²(−x³/8 + 5x²/8 − 5x/6).) Divide by x ≠ 0 and insert κ = −3D(2u)/u³. ∎

**[CHECKED] against session 8.** Using F·P = tD − Θ − κΓ, one finds t(t − 2u)Ψ̃(t) = 2u(Θ/t − D) + (3D(2u)/(4u³))t²(t² − 5ut + 20u²/3). With Θ = tH (rows 6, 7 polynomial) this is exactly the Ψ of Theorem 8D, and (c) is its formula ρ_8 = c_8²(c_8 − 2u)H(c_8)/Ψ(c_8). Session 8 used it for c_8 off the polynomial nodes; (d) is the complementary case H(c_8) = 0.

**The case c_7 = c_6.** Take i = 7. By 28C(c), a_76 ≠ 0 and ρ_7 ≠ 0. So **c_7 = c_6 = w forces E(u, w) = 0**, in every tableau of the setting. For configuration (α) this is a new equation for its sub-case (X1).

### 3.3 Corollary 29C (the reduction of (P2))

**Corollary 29C [PROOF of the reduction; emptiness NEEDS COMPUTATION].** If (P2) is non-empty, there are real γ, u, x with

Π_γ(u) = Π_γ(2u) = Π_γ(x) = 0, x ∉ {0, 2u}, 0 < u < 1, E(u, x) = 0.

*Proof.*
- (P2a): rows 6, 7 are polynomial (28C(c)). By 29A(b), stage 8 is the partner of stage 3, 6 or 7, so c_8 = x ∈ {u, c_6, c_7} and q_8 differs from q of its partner. That partner is a polynomial stage, so ρ_8 ≠ 0. Theorem 29B(d) with i = 8 gives E(u, x) = 0.
- (P2b): Theorem 29B(d) with i = 7 and x = w = c_6.
- In both, x ∈ X∖{2u}, and X is the root set of Π_γ (29A(c)). ∎

**The computation.**
- Π_0 and R are coprime, so R(u) ≠ 0 at any solution and γ = −Π_0(u)/R(u).
- Then Π_γ(2u) = 0 is E_u(u) := Π_0(u)R(2u) − Π_0(2u)R(u) = 0. Its degree is 7 with the trivial root u = 0, so u has at most six values.
- Case x = u: also 189u³ − 196u² + 63u − 6 = 0.
- Case x ≠ u: x is a common root of Π_γ(x)/(x − u) and E(u, x)/(x − 2u).
- In (P2a), relation (T6) must hold as well. In terms of Π_γ it reads 2u·D(0)·Π_γ′(2u) = Π_γ(0)·(tD)′(2u), because (t − c_6)(t − c_7) = Π_γ(t)/((t − u)(t − 2u)). Script AE evaluates this too; it is the same test as case (A) of Script AD, written differently.

Each is one univariate gcd with E_u. [CONJECTURE] All are trivial; then (P2) is empty and leaf (P) is (P1).

### 3.4 Material for item G

**(P1), the surviving candidate structure in row M = 1, z = 0** (from 28B and 28D; restated because session 28's text will not be visible).

Ansatz:
- all b_i ≠ 0; c_2 = c_11 = a; c_4 = c_5 = 2u; c_12 = 1; b_11 = −b_2; the nodes u, 2u, c_6, …, c_10 distinct;
- row 2 = a·e_1; row 11 = a·e_1 + y(b∘q); rows 3, 4, 6, 7 polynomial, so a_76 = 0;
- D(1) on all columns; Δ_2 = 0 on all columns except 2 and 11;
- on I: q_i = −U(c_i)/f(c_i) and b_iq_i = κ′/Π_7′(c_i), with Π_7 the node polynomial of u, 2u, c_6, …, c_10 and f linear;
- the weights are the interpolatory weights on {0, u, 2u, c_6, …, c_10, 1}.

Known equations:
- the quartic U(t) − (a/2)f(t)P(t) vanishes at u, c_6, c_7;
- (T6): 2u − c_6 − c_7 = 2c_6c_7(63τ̂³ − 112τ̂² + 63τ̂ − 12), τ̂ = 2u;
- row 8: ρ_8 = Θ(c_8)/Ψ̃(c_8) (29B(c)), to be compared with q_8 = −U(c_8)/f(c_8);
- (Q9): q_9(1 − c_10)³ = q_10(1 − c_9)²(1 + 2c_9 − 3c_10);
- b_1U(0) = ∫U − δ;
- six weight equations on I.

Count (a count, not a proof): nine unknowns (u, c_6, …, c_10, two coefficients of f, κ′) against thirteen equations, before rows 9, 10 and the level-6 conditions. The scale a is free.

**What transfers.** Theorem 29B is rows-only: it holds in (α3) for every M and z under its setting. Theorem 29A(c) needs 𝒩 = b∘D_4, that is, leaf (P).

**Script priority for G.** Scripts AB, AC (Theorems 26A, 27A) come first, because every (α3) statement rests on them. Then AE (this session), AD (session 28), H and I (sessions 7, 8; they test what 28C and 29B re-derive). Then N, P, Q, R, S–AA. Still pending: I, M, N, P, Q, R, S, T, U, V, W, X, Y, Z, AA, AB, AC, AD, AE.

## 4. Computations to run

**Script AE: Theorem 29B from the row equations, the quartic Π_γ, and the decision for (P2).** Nothing below has been run.

*Purpose.*
1. Build rows 3–7 of an (α3) tableau with c_7 = c_6 = w from (U1)–(U4), with u, w, ψ, a_76 symbolic. Check that (R5) holds on rows 4–7, that a_76π(w) = (u/2)(w − 2u)ρ_7, that 29B(b) holds, and that the sixth equation at stage 7 equals −ρ_7·w·E(u, w)/(8u⁴P(w)).
2. Check that Π_0, R are the orthogonal polynomials for t(1 − t), and the Christoffel–Darboux form of K_3 (so "mutually K_3-orthogonal" means "roots of some Π_γ").
3. Compute E_u and the three gcds of Corollary 29C.

```python
import sympy as sp

R = sp.Rational
u, x, t, s, psi, w, a76 = sp.symbols('u x t s psi w a76')
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def zero(e):
    return sp.cancel(sp.together(e)) == 0

def D(z):
    return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

def P(z):
    return -z**2*(z - 2*u)/(2*u)

def Gam(z):
    return z**2*(z - u)*(z - R(13, 6)*u)

def E(z):
    return 8*u**4*D(z) - D(2*u)*z**2*(3*z**2 - 15*u*z + 20*u**2)

# ---------- 1. rows 3..7 (columns off T only; stage data = (node, Y, G))
def row(cn, Y, xs, prev):
    S = lambda f: sum(xj*f(cj, Yj) for xj, (cj, Yj, Gj) in zip(xs, prev))
    U1 = Y + S(lambda c, y: c) - cn**2/2
    U2 = 2*u/3*Y + S(lambda c, y: c**2) - cn**3/3
    U4 = u*(2*u - cn)/2*Y + S(lambda c, y: c**3) - cn**4/4
    U3 = S(lambda c, y: y) - (u - cn)*Y
    G = S(lambda c, y: c*y)
    R5 = S(lambda c, y: c**4) + 2*u/5*G - 2*u/5*(cn**2 - 2*u**2)*Y - cn**5/5
    return [U1, U2, U4, U3], R5, G

st3 = (u, u**2/2, sp.Integer(0))

Y4, x43 = sp.symbols('Y4 x43')
eqs, R5, G = row(2*u, Y4, [x43], [st3])
sol = sp.solve(eqs[:2], [Y4, x43], dict=True)[0]
check('row 4: Y4 = -2u^2, a43 = 4u', zero(sol[Y4] + 2*u**2) and zero(sol[x43] - 4*u))
check('row 4: U4, U3, R5', all(zero(e.subs(sol)) for e in eqs[2:] + [R5]))
st4 = (2*u, sol[Y4], sp.cancel(G.subs(sol)))

x53, x54 = sp.symbols('x53 x54')
Y5 = psi*u**2
eqs, R5, G = row(2*u, Y5, [x53, x54], [st3, st4])
sol = sp.solve(eqs[:2], [x53, x54], dict=True)[0]
check('row 5 (twin): U4, U3, R5', all(zero(e.subs(sol)) for e in eqs[2:] + [R5]))
st5 = (2*u, Y5, sp.cancel(G.subs(sol)))

Y6, x63, x64, x65 = sp.symbols('Y6 x63 x64 x65')
eqs, R5, G = row(w, Y6, [x63, x64, x65], [st3, st4, st5])
sol = sp.solve(eqs, [Y6, x63, x64, x65], dict=True)[0]
G6 = sp.cancel(G.subs(sol))
check('row 6: Y6 = P(w), G6 = Gamma(w), R5',
      zero(sol[Y6] - P(w)) and zero(G6 - Gam(w)) and zero(R5.subs(sol)))
st6 = (w, sol[Y6], G6)

Y7, x73, x74, x75 = sp.symbols('Y7 x73 x74 x75')
eqs, R5, G = row(w, Y7, [x73, x74, x75, a76], [st3, st4, st5, st6])
sol = sp.solve(eqs, [Y7, x73, x74, x75], dict=True)[0]
Y7v = sp.cancel(sol[Y7]); G7 = sp.cancel(G.subs(sol)); rho7 = sp.cancel(Y7v - P(w))
check('row 7 with c7 = c6: R5 holds for every a76', zero(R5.subs(sol)))
check('row 7: (E1) a76 pi(w) = (u/2)(w-2u) rho7',
      zero(a76*w*(w - u)*(w - 2*u) - u/2*(w - 2*u)*rho7))
check('29B(b): G7 - G6 = -(w^2/4 + 5uw/4 - 13u^2/6) rho7',
      zero(G7 - G6 + (w**2/4 + 5*u*w/4 - R(13, 6)*u**2)*rho7))

F2, kap = sp.symbols('F2 kap')
sol6 = sp.solve([2*u*D(2*u) - F2*st4[1] - kap*st4[2],
                 2*u*D(2*u) - F2*st5[1] - kap*st5[2]], [F2, kap], dict=True)[0]
kv = sp.cancel(sol6[kap])
check('kappa = -3 D(2u)/u^3 and F(2u) = 4u^2 kappa/3',
      zero(kv + 3*D(2*u)/u**3) and zero(sol6[F2] - 4*u**2*kv/3))
Fw = (w*D(w) - kv*Gam(w))/P(w)
res7 = w*D(w) - Fw*Y7v - kv*G7
check('29B(d): sixth equation at stage 7 = -rho7 w E(u,w)/(8u^4 P(w))',
      zero(res7 + rho7*w*E(w)/(8*u**4*P(w))))
check('E(u,2u) = 0 and E(u,u) = 8u^4 (D(u) - D(2u))',
      zero(E(2*u)) and zero(E(u) - 8*u**4*(D(u) - D(2*u))))

# ---------- 2. the quasi-orthogonal quartic
def Pi0(z):
    return z**4 - 2*z**3 + R(4, 3)*z**2 - z/3 + R(1, 42)

def Rq(z):
    return (2*z - 1)*(7*z**2 - 7*z + 1)/4

I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
check('Pi0 orthogonal to cubics, R to quadratics, weight t(1-t)',
      all(I01(t*(1 - t)*t**n*Pi0(t)) == 0 for n in range(4)) and
      all(I01(t*(1 - t)*t**n*Rq(t)) == 0 for n in range(3)))
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
ratio = sp.cancel(K3*(t - s)/(Pi0(t)*Rq(s) - Pi0(s)*Rq(t)))
check('Christoffel-Darboux: K3(t,s)(t-s) = const*(Pi0(t)R(s) - Pi0(s)R(t))',
      ratio.free_symbols == set() and ratio != 0)
check('Pi0 and R coprime',
      sp.gcd(sp.Poly(num(Pi0(t)), t), sp.Poly(num(Rq(t)), t)).degree() == 0)

# ---------- 3. the decision for (P2)
Eu = sp.Poly(num(Pi0(u)*Rq(2*u) - Pi0(2*u)*Rq(u)), u)
while Eu.eval(0) == 0:
    Eu = sp.Poly(sp.cancel(Eu.as_expr()/u), u)
print('E_u =', sp.factor(Eu.as_expr()))
print('real roots of E_u:', [sp.N(r, 15) for r in Eu.real_roots()])

gam = -Pi0(u)/Rq(u)
Pig = lambda z: Pi0(z) + gam*Rq(z)

def roots01(g):
    return [] if g.degree() <= 0 else [r for r in g.real_roots() if 0 < sp.N(r, 30) < 1]

# case x = u (stage 8 at node u in (P2a))
g1 = sp.gcd(Eu, sp.Poly(num(D(u) - D(2*u)), u))
print('gcd, case x = u :', sp.factor(g1.as_expr()))
check('(P2), repeated node x = u: no real u in (0,1)', len(roots01(g1)) == 0)

# case x != u: x a root of Pi_gamma(x)/(x-u) and of E(u,x)/(x-2u)
q1, r1 = sp.div(num(Pi0(x)*Rq(u) - Pi0(u)*Rq(x)), x - u, x)
q2, r2 = sp.div(num(E(x)), x - 2*u, x)
check('exact divisions', sp.expand(r1) == 0 and sp.expand(r2) == 0)
Res = sp.Poly(sp.resultant(sp.expand(q1), sp.expand(q2), x), u)
g2 = sp.gcd(Eu, Res)
print('gcd, case x != u:', sp.factor(g2.as_expr()))
cand = roots01(g2)
for r in cand:
    r40 = sp.N(r, 40)
    for xr in sp.Poly(sp.expand(q1).subs(u, r40), x).nroots(n=30):
        print('   u =', sp.N(r40, 15), ' x =', sp.N(xr, 15), ' 2u =', sp.N(2*r40, 15),
              ' |E/(x-2u)| =', sp.N(abs(sp.expand(q2).subs({u: r40, x: xr})), 8))
check('(P2), repeated node x != u: no real u in (0,1) (if FAIL inspect the lines above)',
      len(cand) == 0)

# information for (P2a): relation (T6) in terms of Pi_gamma (same test as Script AD, case (A))
T6n = num(2*u*D(0)*sp.diff(Pig(t), t).subs(t, 2*u)
          - Pig(0)*sp.diff(t*D(t), t).subs(t, 2*u))
g3 = sp.gcd(Eu, sp.Poly(T6n, u))
print('gcd with (T6):', sp.factor(g3.as_expr()),
      ' real roots in (0,1):', [sp.N(r, 15) for r in roots01(g3)])

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* Every line prints PASS and the last line is `ALL PASS`. Then Theorem 29B's algebra is confirmed, both gcds of Corollary 29C have no root in (0, 1), sub-case (P2) is empty, and leaf (P) is (P1).

*Refuting or qualifying outcomes.*

| Failing line | Meaning |
|---|---|
| row 4, row 5, row 6 | the row equations (U1)–(U4), (R5) as restated in the STATE are wrong; Proposition 28C and Theorem 29B must be re-read |
| row 7: R5 holds for every a76 | 28C(c) is wrong: a row 7 at node c_6 is not a one-parameter family |
| row 7: (E1), or 29B(b) | an algebra slip in 3.2; Theorem 29B(b)–(d) fall |
| kappa, or 29B(d) | the sixth equation or the form of E is wrong; Corollary 29C falls |
| Pi0 orthogonal, Christoffel–Darboux, coprime | the quartic Π_γ is misstated (Theorem 29A(c) in its second form); the K_3 form remains |
| repeated node x = u, or x ≠ u | (P2) is not empty by this argument; the printed u and x are the finitely many candidates |

For a printed candidate with x ≠ u, discard the root x = 2u of Π_γ(x)/(x − u). The script prints 2u beside each x for this. That root is spurious unless |E/(x − 2u)| is zero there, which happens only if (tD)′(2u) = 0. An admissible candidate has x real, x ∉ {0, u, 2u}, and |E/(x − 2u)| equal to zero. Then compare with the (T6) line: in (P2a) that gcd must vanish at the same u.

*Not covered by the script.* Theorem 29A(a), (b), (d), (e) and the proof of (c) are linear algebra, node counts and a sign-change count; they rest on Theorems 27B, 28A, 28B, which no script tests.


---

<!-- session 30, 2026-12-10 11:53, 9 min -->

## 1. STATE

**Headline.** Nothing was run. Item G is written in full: the master table below, the open leaves with their systems and ansätze in 3.3, the dependency ledger in 3.5 and the script order in 3.6. The question itself is not decided: under D(1) every finished row is empty and eight leaves remain open. Two new results came out of the session:

- **(P2) is decided by hand, up to one confirmation.** The condition Π_γ(u) = Π_γ(2u) = 0 is the explicit sextic Q6(u) = 0 (Lemma 30.1). The case "repeated node x = u" of Corollary 29C is empty by an exact argument (Theorem 30A). The case x ≠ u is empty by hand evaluation at the two roots of Q6 in (0, 1), which is a sketch; Script AF or AE settles it exactly.
- **Proposition 30F (item F, every row).** If Δ_1 ≠ 0 meets at least three node values, then dim D_4 = 3, dim D_5 = 4, c·D(c) ∈ D_5 and N_5 = span(Δ_1, cΔ_1, c²Δ_1). If it meets at most eight node values, each carrier of Δ_1 shares its node with another carrier.

**Established this session.**
- Session 29 **[CHECKED]**: Theorems 29A, 29B, Corollary 29C; one wording slip, no error (section 2).
- **Lemma 30.1 [PROOF, hand expansion; Script AF part 1]**: 42·(Π_0(u)R̃(2u) − Π_0(2u)R̃(u)) = −u·Q6(u), with R̃ = (2t − 1)(7t² − 7t + 1) and Q6 = 4704u⁶ − 10584u⁵ + 9212u⁴ − 3990u³ + 910u² − 105u + 5.
- **Theorem 30A [PROOF, given 30.1 and Corollary 29C]**: gcd(Q6, 189u³ − 196u² + 63u − 6) = 1. So in (P2a) stage 8 is not at node u.
- **[SKETCH: hand numerics; NEEDS COMPUTATION, Script AF]**: Q6 has two roots in (0, 1), u ≈ 0.2982 and u ≈ 0.8090, and E(u, x) ≠ 0 at the other two roots x of Π_γ for each. Then (P2) is empty and leaf (P) is (P1).
- **Proposition 30F [PROOF, given Theorem 8E and Fang's Theorem 1]** (3.4).
- **G [synthesis]**.

**Master table** (12 stages, order 9, D(1) unless said). T = supp τ, m = number of node values on T. Universal facts: dim D_2, D_3, D_4 = 1, 2, 3 (Theorem 13A, proved twice); m = 1 means shape (α3) (24A, 26A); m = 2 means D_4 lives on T ⊇ {2, 3, 4, 5} (22A); m ≥ 3 means {2, 3, 4} ⊂ T with distinct nodes and 5 ∈ T or 6 ∈ T (14B).

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2, 3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A, 19A, 19B, 20A, 21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D; determinant machine-checked |
| M = 0, z = 1, repeated node | open: configuration (α), leaf L-α | sessions 4–8, 29B |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2, 3 (W_3 ≠ 0) | open: m = 1 forced, leaf L-α3Z | 22A |
| M = 0, z = 4..7, m = 1 | open: L-α3Z | 26A |
| M = 0, z = 4..7, m ≥ 2 | open: W_4 = 0, b_2 = b_3 = b_4 = 0, leaf L-W4 | 14B, 22A |
| M = 1, z = 0 | (P2) **empty: hand numerics, AF pending**; open: (P1) explicit system; (Zℓ), (Zt) untouched | 27A, 27B, 28A, 28B, 29A–C, 30A |
| M = 1, z = 1 | open: m = 1 forced, L-α3Z | 20B, 22A |
| M = 1, z ≥ 2, m = 1 | open: L-α3Z | 26A |
| M = 1, m = 2 | **empty** except leaves (L2) (z = 2) and (K) (z = 3, 4, 5) | 22C, 23 |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open, L-M1m3 | 20B |
| any row, Δ_1 ≠ 0 | open; Proposition 30F splits it | 8E, 30F |

**Agenda.** R, A, B, C, D, E1: settled. D2: open (L-α). E2, E3: in progress as in the table. F: in progress (30F). G: written; to be updated by the last session.

**Plan for the two sessions left.**
- Session 32 sees only session 31's reply. **Session 31 must copy the master table, updated, into its STATE**, with the leaf list of 3.3 in one line each.
- Session 31, one piece of mathematics, in this order of preference:
  1. Leaves (Zt) and (Zℓ) of row M = 1, z = 0, rows only, from the system in 3.2. In (Zt), stage 6 is a second twin: Y_6 is free, a_65 = 0, and row 7 is the first test. In (Zℓ), a = 2u.
  2. Push 30F further in the spread case: show N_5 = span(c^mΔ_1) contradicts dim D_5 ≥ 5 wherever the latter is known.
- Session 32: final G.

```json
{"session": 30, "item": "G",
 "verdict": "Session 29 re-derived (29A a-e, 29B a-d, 29C), no error (one wording slip: R is not monic). Item G written in full: master table of all rows, eight open leaves with their reduced systems, ansaetze with counts, dependency ledger, script order. New: the (P2) condition Pi_gamma(u)=Pi_gamma(2u)=0 is the explicit sextic Q6(u)=0; the sub-case 'repeated node x=u' is empty exactly (gcd(Q6, 189u^3-196u^2+63u-6)=1 by Gauss's lemma); the sub-case x != u is empty by hand evaluation at the two roots u~0.2982, 0.8090 of Q6 in (0,1) (to be confirmed by Script AF/AE), so leaf (P) is (P1). Proposition 30F (item F, any row): if Delta_1 != 0 meets >= 3 node values then dim D_4 = 3, dim D_5 = 4, cD(c) in D_5, N_5 = span(c^m Delta_1); if it meets <= 8 node values its node sums vanish. Nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "open: configuration (alpha), leaf L-alpha", "E": "in progress: rows M=2 empty; M=1 z=0 reduced to (P1), (Zl), (Zt) with (P2) empty pending Script AF; M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced; M=0 m>=2 open with W_4=0; (alpha3) with zero weights open", "F": "in progress: Proposition 30F", "G": "written in session 30; final update due in the last session"},
 "next": "E2", "all_settled": false}
```

## 2. Check of the previous session

Session 29's claims are Theorem 29A (pair structure of (P2)), Theorem 29B (repeat lemma) and Corollary 29C (the reduction).

**[CHECKED] Theorem 29A.**
- (a) (Q9) at c_9 = c_10 = x ≠ 1 gives q_9 = q_10, which Lemma 28.2 forbids.
- (b) b·(c^n q∘q) = 0 for n ≤ 2, because q∘q is a defect of degree 6. The node measure of b∘q² sits on the pair nodes with masses σ = b_iq_i(q_i − q_j) ≠ 0. It is nonzero because stage 3 lies in a pair. A nonzero measure that kills 1, t, t² needs four points, and eight stages allow at most four pairs.
- (c) I redid the representation of Λ_x.
  - The pairing with c·p(c) uses b·(c^k q) = 0 for k ≤ 5 and b·(1_T c p(c)) = 0, both of degree ≤ 8.
  - Stage 12 gives U_x(1) = 0, so U_x = (1 − t)(q_j − q_i)x·K_3(t, x).
  - Vanishing at the other three pairs gives f_x = 0 and (1 − y)K_3(y, x) = 0. The exchange of x and y removes the factor 1 − y.
  - Orthogonality of ∏_X(t − x) to 1, t, t²: each ∏·t^k (k ≤ 2) is a product of two cubics, one of them vanishing on X.
- (d) Three sign changes in (0, 1) give four simple real roots with three in (0, 1). If u ∉ (0, 1) then 2u ∈ (0, 1), which is absurd.
- (e) Immediate from (b).

**[CHECKED] Theorem 29B.**
- (a) follows from (E2) with ζ_j = 0.
- (b) w² − 15w/4 + 13/6 − (5/4)w(w − 2) = −w²/4 − 5w/4 + 13/6.
- (d) At u = 1 the bracket is x²(−x³/8 + 5x²/8 − 5x/6) = −x³(3x² − 15x + 20)/24; I re-expanded it.
- E(u, 2u) = 0, because 3·4 − 30 + 20 = 2 and 4u²·2u² = 8u⁴.
- D(u) − D(2u) = −(5u/63)(189u³ − 196u² + 63u − 6), coefficient by coefficient.

**[CHECKED] Corollary 29C.** In (P2a) the nodes u, c_6, c_7 are three distinct members of X∖{2u}, so stages 8, 9, 10 are the partners of 3, 6, 7 and c_8 ∈ {u, c_6, c_7}. In (P2b), x = c_6 ≠ u.

**Wording slip (no consequence).** R = (2t − 1)(7t² − 7t + 1)/4 has leading coefficient 7/2, so it is not "monic". The family Π_0 + γR is the right one for any normalisation of R. Π_0 itself is correct: I recomputed it from 21z⁴ − 14z² + 1 with z = 2t − 1.

**Script AE, read through.** The residual at stage 7 is −ρ_7·Ψ̃(w), and Ψ̃(w) = w·E(u, w)/(8u⁴P(w)), which is what the script tests. I found no bug. Its output should begin with E_u equal to Q6 up to a constant.

## 3. Work

### 3.1 The decision of (P2)

Notation: Π_0 = t⁴ − 2t³ + (4/3)t² − t/3 + 1/42, R̃ = 14t³ − 21t² + 9t − 1 = 4R, C3 = 189u³ − 196u² + 63u − 6, E(u, x) as in 29B.

**Lemma 30.1 [PROOF by expansion; AF part 1].** Put A = 42Π_0(u) = 42u⁴ − 84u³ + 56u² − 14u + 1 and B = 42Π_0(2u) = 672u⁴ − 672u³ + 224u² − 28u + 1. With R̃(2u) = 112u³ − 84u² + 18u − 1:

- A·R̃(2u) = 4704u⁷ − 12936u⁶ + 14084u⁵ − 7826u⁴ + 2380u³ − 392u² + 32u − 1;
- B·R̃(u) = 9408u⁷ − 23520u⁶ + 23296u⁵ − 11816u⁴ + 3290u³ − 497u² + 37u − 1;
- the difference is −u·Q6(u).

Spot checks: at u = 1/2, 1, −1 both sides give 1/8, −152, 29510. So for u ≠ 0, a γ with Π_γ(u) = Π_γ(2u) = 0 exists iff **Q6(u) = 0**.

**Theorem 30A [PROOF, given Lemma 30.1].** Q6 and C3 have no common root. Hence the case x = u of Corollary 29C is empty: in (P2a) stage 8 is not the partner of stage 3.

*Proof.*
- C3 has no rational root. It is negative on u ≤ 1/7 (C3(1/7) = −22/49, C3′ > 0 there) and positive on u ≥ 1/2 (C3(1/2) = 1/8, C3′ > 0 there).
- The candidates p/q with p | 6, q | 189 strictly between are 2/9, 2/7, 1/3, 3/7, where C3 = 32/81, 20/49, 2/9, −6/49.
- So C3 is irreducible over ℚ, and a common root would give C3 | Q6.
- C3 is primitive, so by Gauss's lemma the quotient would be integral and 189 | 4704 = 2⁵·3·7². It does not. ∎

**The case x ≠ u [SKETCH: hand evaluation, about three significant digits].**
- Q6 at 0, 0.1, 0.2, 0.25, 0.29, 0.298, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8, 0.81, 0.9, 1 is 5, 0.430, 0.133, 0.078, 0.0127, 0.0003, −0.0027, −0.051, −0.045, −0.058, −0.25, −1.91, −4.80, −1.28, 0.151, 33.0, 152.
- So there are two sign changes in (0, 1), at u_a ≈ 0.2982 and u_b ≈ 0.8090. The local maximum near 0.4 is about −0.045.
- u_b is not (1 + √5)/4: Q6 ≡ −322u + 521/2 modulo 4u² − 2u − 1.
- At u_a: γ ≈ 0.0459, the other two roots of Π_γ are x ≈ 0.0803 and 0.8646, and E(u, x) ≈ +6.7·10⁻⁴ and −6.4·10⁻⁴. The two terms of E are of that same size, so these are not near-cancellations.
- At u_b: γ ≈ −0.3035, x ≈ 0.1604 and 0.4747, and E ≈ −0.32 and −1.93.

So no root of Q6 in (0, 1) satisfies Corollary 29C. **(P2) is empty and leaf (P) is (P1)**, pending the exact gcd (Script AF part 3, the same test as Script AE part 3).

### 3.2 Notation carried forward (for session 31)

- 𝒩 = rows of N_4 = Ann(E_4) that vanish at stage 12 (dim 3).
- Shape (α3) (= all of m = 1): T on node a = c_2; stages 3, 4 ∉ T; τ = −(a²/2)1_T; q = Aτ; D_4 = span(1_T, q, cq); Aq = (u − c)q; u = c_3, c_4 = 2u.
- Y = −(2/a)q, G = A(cY), P(t) = −t²(t − 2u)/(2u), Γ(t) = t²(t − u)(t − 13u/6), π(t) = t(t − u)(t − 2u), ρ_i = Y_i − P(c_i).
- Row system off T (Σ′ over columns off T):
  - (U1) Y_i + Σ′a_ij c_j = c_i²/2;
  - (U2) (2u/3)Y_i + Σ′a_ij c_j² = c_i³/3;
  - (U4) (u(2u − c_i)/2)Y_i + Σ′a_ij c_j³ = c_i⁴/4;
  - (U3) Σ′a_ij Y_j = (u − c_i)Y_i;
  - with dim D_5 = 5: (R5) Σ′a_ij c_j⁴ + (2u/5)G_i − (2u/5)(c_i² − 2u²)Y_i = c_i⁵/5;
  - with c·D(c) ∈ D_5: c_iD(c_i) = F(c_i)Y_i + κG_i, κ = −3D(2u)/u³, F quadratic, F(2u) = 4u²κ/3.
- Rows 3, 4: Y_3 = u²/2, Y_4 = −2u², a_43 = 4u.
- Twin row 5 (c_5 = 2u): Y_5 free.
- Polynomial rows (ρ = 0, no entries in columns ≥ 6): rows 3, 4, 6, and 7 when c_7 ∉ {c_6, 2u}.
- Repeat lemma 29B: after polynomial rows, a stage with ρ ≠ 0 at the node x of a polynomial row needs E(u, x) = 8u⁴D(x) − D(2u)x²(3x² − 15ux + 20u²) = 0.

### 3.3 Item G: the open leaves, with systems and ansätze

Counts are counts, not proofs. "Closed by" names the shortest known route.

**L-P1 (row M = 1, z = 0; the most explicit all-weights-nonzero candidate).**
- *Ansatz.*
  - All b_i ≠ 0; T = {2, 11}; c_2 = c_11 = a; b_11 = −b_2.
  - c_4 = c_5 = 2u; c_12 = 1; the nodes u, 2u, c_6, …, c_10 pairwise distinct, none 0 or 1.
  - Row 2 = a·e_1; row 11 = a·e_1 + y(b∘q).
  - Rows 3, 4, 6, 7 polynomial; row 5 the twin, with parameter Y_5.
  - D(1) on all columns; Δ_2 = 0 off columns 2 and 11; q_12 = 0.
- *Closed forms (28B).* On I = {3, 6, …, 10}: q_i = −U(c_i)/f(c_i) and b_iq_i = κ′/Π_7′(c_i), with U = (1 − t)δ·2u·K_3(t, 2u), f linear and Π_7 the node polynomial of u, 2u, c_6..c_10. The weights are interpolatory on {0, u, 2u, c_6..c_10, 1}.
- *Equations.*
  - U − (a/2)f·P vanishes at u, c_6, c_7.
  - (T6): 2u − c_6 − c_7 = 2c_6c_7(63τ̂³ − 112τ̂² + 63τ̂ − 12), τ̂ = 2u.
  - Row 8: ρ_8Ψ̃(c_8) = Θ(c_8), against q_8 = −U(c_8)/f(c_8).
  - (Q9): q_9(1 − c_10)³ = q_10(1 − c_9)²(1 + 2c_9 − 3c_10).
  - b_1U(0) = ∫U − δ, and six weight equations on I.
  - Rows 9, 10: three moment equations each, for 3 and 4 entries. Row 12 is fixed by D(1) and must satisfy (U1)–(U4), (U3), (R5) and the sixth equation.
- *Count.* About 12 unknowns (u, c_6..c_10, f, κ′, Y_5, y, one entry of row 10; the scale a is free) against about 20 equations before levels 6–8.
- *Closed by.* Exact elimination in the order (u, f, c_6, c_7) → c_8 → (c_9, c_10). The first block (three roots of the quartic plus (T6)) is four equations in five unknowns; row 8 and b_1 make it square.

**L-Zt, L-Zℓ (row M = 1, z = 0).** (Zt): c_4 = c_5 = c_6 = 2u. (Zℓ): c_2 = c_4 = 2c_3 with stage 5 or 6 in T. Only Theorem 27A is known. No ansatz beyond the row system of 3.2 and no count.

**L-α (row M = 0, z = 1; configuration (α) = (α3) with T = {2}, b_2 = 0).**
- *Ansatz.* c_4 = c_5 = 2u; rows 3–7 as in 3.2; dim D_5 = 5; c·D(c) ∈ D_5; x = c_2 is a free scale.
- *Branch (S)* (Δ_2 spread): b∘q = ℓ(c)Δ_2, a_{12,2} = 0, and q, Δ_2/b, b are rational in the node through the cubic U_3 (6A). Sub-branches (S1) (Δ_2(1) = 0) and (S0).
- *Generic (S1).* c_6, c_7 are functions of u; (T6) becomes one univariate T(u) = 0 (Script I, session 8); c_8 is then fixed. After that there are 8 unknowns (c_9, c_10 and six entries of rows 10–12) against 15 column conditions (the counts of sessions 7–8, not re-derived).
- *Other branches.*
  - (S0): the same with (T6) as an extra equation.
  - (C): Δ_2 on one node value.
  - (T): c_6 = 2u.
  - (X1)–(X3): exceptional positions of (S). New for (X1): c_7 = c_6 forces E(u, c_6) = 0 (29B).
- *Closed by.* Script I for (S1) (no admissible real root, or finitely many explicit 8-stage heads). The mechanism of 28B/29A (twin functionals at every repeated node) has not been tried on (C).

**L-α3Z ((α3) with zero weights: M = 0, z = 2..7, m = 1; M = 1, z ≥ 1, m = 1).**
- Row side as in 3.2 (27A: c_4 = 2c_3; stage 5 is the twin or in T; 29B).
- The column side has not been written: Theorem 27B assumes z = 0.
- For M = 0: T ⊂ Z, and W_4 = span(q, cq) on the weighted stages.
- No count.
- *Closed by.* Transferring steps 1–8 of 27B with 𝒩 ⊋ b∘D_4. The zero-weight stages contribute rows of 𝒩 that are invisible to b.

**L-W4 (M = 0, z = 4..7, m ≥ 2).**
- W_4 = 0: the at most eight weighted stages have stage order 4, and b_2 = b_3 = b_4 = 0.
- For m ≥ 3 there are three branches by membership of 5, 6 in T (session 14); for m = 2 the structure is that of 22A.
- 𝒩 (dim 3) contains Δ_2, cΔ_2, c²Δ_2, Δ_3, cΔ_3, Δ_4, Δ_2A. So Δ_2 meets at most three node values, and when exactly three, Δ_3 = (linear)Δ_2 and Δ_4 = (quadratic)Δ_2.
- This is the 12-stage counterpart of the 13-stage families with z = 3, 4, which have dim W_4 = 1; twelve stages demand dim W_4 = 0.
- *Ansatz.* Z ⊇ {2, 3, 4} ∪ {5 or 6}; stage order 4 on J; D(1).
- No count; level 5 is untouched.
- *Closed by.* A level-5 analogue of Theorem 13A (conjecture of session 14: dim D_5 ≤ 5).

**L-L2 (M = 1, m = 2, z = 2).** |S| = 5 with five distinct τ-values; six weighted nodes; stages 10, 11 ∈ S; N_5 = span(b∘τ, b∘τ²); second node (3γ − 1)/2 (session 23). Rigid, no count.

**L-K (M = 1, m = 2, z = 3, 4, 5).** S is a single cancelling pair (session 23). No further structure.

**L-M1m3 (M = 1, m ≥ 3, z ≥ 2).** If 12 ∉ S, S is one cancelling pair in N_6; if 12 ∈ S, |S| ≤ 3; z = 2 with 12 ∉ S is empty (20B). Stages 2, 3, 4 ∈ T with distinct nodes.

**L-F (Δ_1 ≠ 0).** See 3.4.

**Reading of the whole.** Under D(1) the surviving structures are of three kinds:
- τ on one node with the twin c_4 = c_5 = 2c_3 (L-P1, L-Zt, L-Zℓ, L-α, L-α3Z);
- stage order 4 on the weighted stages (L-W4);
- M = 1 with τ spread (L-L2, L-K, L-M1m3).

No leaf has produced a consistent candidate. L-P1 and L-α(S1) are the two with closed forms and are the right targets for exact elimination. A numerical search inside either ansatz is meaningful only after the closed forms are imposed.

### 3.4 Item F: Proposition 30F and the collected tools

**Proposition 30F [PROOF, given Theorem 8E (statement) and Fang's Theorem 1 (strict growth)].** Take 12 stages, order 9, Δ_1 ≠ 0, and let ν be the number of node values on supp Δ_1 (all stages). Then:

(a) n_j ≥ min(ν, 8 − j), so dim D_j ≤ 11 − j + π_j − min(ν, 8 − j) for 4 ≤ j ≤ 7.

(b) If ν ≥ 3: dim D_4 = 3, dim D_5 = 4, c·D(c) ∈ D_5 and N_5 = span(Δ_1, cΔ_1, c²Δ_1). Hence Δ_2, Δ_1A and every row b∘w (w ∈ D_3) equal (quadratic in c)×Δ_1, and D_3 vanishes at every weighted stage off supp Δ_1.

(c) If ν ≥ 4: N_4 = span(c^mΔ_1, m ≤ 3). So b_iK(c_i) − δ_{i1} = v(c_i)Δ_{1,i} on all stages (deg v ≤ 3, K = 630D), D_4 vanishes at every weighted stage off supp Δ_1, each such stage other than stage 1 has its node at a root of D, and b_1 = 1/25 if stage 1 ∉ supp Δ_1.

(d) If ν ≤ 8, all node sums of Δ_1 vanish, so every carrier of Δ_1 shares its node with another carrier.

*Proof.*
- Δ_1 annihilates E_7: for v ∈ E_7, b·Av and b·((1 − c)∘v) are both the integral of (1 − t)V. So c^mΔ_1 ∈ N_j for m ≤ 7 − j.
- A relation v(c)Δ_1 = 0 with deg v < ν forces v = 0, which gives (a) with n_j = 11 − j − dim D_j + π_j (Theorem 8E).
- (b): j = 5 and π_5 ≤ 1 give dim D_5 ≤ 4; strict growth gives dim D_5 ≥ 4 and then dim D_4 ≤ 3. Lemma 14.1 gives dim D_4 ≥ 3. So n_5 = 2 + π_5 ≥ 3 forces π_5 = 1 and n_5 = 3. The rows Δ_2 and b∘τ lie in N_6 ⊂ N_5, and Δ_1A and b∘D_3 lie in N_5 (Lemma 9.1, Theorem 8E).
- (c): n_4 = 7 − 3 = 4; κ_4 and b∘D_4 lie in N_4.
- (d): the node measure of Δ_1 kills 1, t, …, t⁷. ∎

**Consistency check.** In (α) with q on three node values, dim D_5 = 5 with or without D(1) (Theorem 8A). So (b) gives ν ≤ 2 there. Session 8 found ν = 1 by another route.

**What F now looks like.**
- *Spread, ν ≥ 3:* the flag is 1, 2, 3, 4, one dimension below every D(1) leaf at level 5. Any row where dim D_5 ≥ 5 is forced has no spread Δ_1.
- *Concentrated, ν ≤ 2:* Δ_1 sits on at most two node values with zero node sums.

**Tools that need no D(1).**
- Lemma N (session 4): Δ_1 and Δ_2 do not both vanish.
- Theorem D.
- Theorem 8E and Proposition 9D.
- Lemma 14.1 and Corollary 14.2.
- Lemma 15.1 and Lemma 14.5(a) (rows M = 2).
- Lemma 16D (gauge).
- The rows-only theorems 22A, 24A, 26A, 27A, 29B: they need dim D_4 = 3 and distinct rows, not D(1).

**Theorems that use D(1) essentially** (through c_12 = 1 and the top identities): 13A, 15A, 16A, 19–21, 23, 27B, 28, 29A.

### 3.5 Dependency ledger

- **External, unchecked.** The whole table rests on Fang's Theorem 2 (M ≤ 2, and the pair structure for M = 2) and on Fang's Theorem 1 (strict growth D_j ⊊ D_{j+1}). These are the two statements most worth an independent check.
- **External, replaced inside the project.** Lemma 6 → Lemma I (session 4, given Butcher 1985). Lemma 8 → the two-line integral argument. Theorem 3(1), (2) → Corollary 14.2.
- **Machine-checked.** Only the determinant of Lemma R (Theorem D).
- **Hand proofs read twice** (by the next session of the same model): everything else. Theorem 13A has two independent proofs (sessions 13, 17).
- **Weak points.**
  - Sessions 18 and 25 lost their STATE. 18C was re-proved in 19 (Theorem 19A), and 25A in 26.
  - Shape (III)'s clause a_{11,10} = 0 is unsupported (session 17). It is no longer needed, since 20A and 21A do not use the top shapes.
  - Rows M = 2 are closed by a chain of five theorems (15A, 19A, 19B, 20A, 21A). A single referee pass over that chain is the highest-value human check.

### 3.6 Script order (none run except the Lemma R check)

1. AF (below) and AE: decide (P2).
2. AB, AC: Theorems 26A, 27A, on which every (α3) statement rests.
3. I: decides generic (S1) of L-α.
4. AD: session 28's row algebra.
5. N, P: Theorem 13A and Lemma 14.1 on the 13-stage sets (calibration).
6. Q, R, S–AA, H, M; then the session 1–12 scripts, whose cases are closed.

## 4. Computations to run

**Script AF.** Purpose: confirm Lemma 30.1 and Theorem 30A exactly; count the roots of Q6 in (0, 1); decide the case x ≠ u by an exact gcd; print the numbers predicted in 3.1.

```python
import sympy as sp

R = sp.Rational
u, x = sp.symbols('u x')
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

D   = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Pi0 = lambda z: z**4 - 2*z**3 + R(4, 3)*z**2 - z/3 + R(1, 42)
Rt  = lambda z: (2*z - 1)*(7*z**2 - 7*z + 1)          # = 4 R
Q6  = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
C3  = 189*u**3 - 196*u**2 + 63*u - 6
E   = 8*u**4*D(x) - D(2*u)*x**2*(3*x**2 - 15*u*x + 20*u**2)

# part 1: Lemma 30.1 and the identities used in Theorem 30A
check('42(Pi0(u)R~(2u) - Pi0(2u)R~(u)) = -u Q6',
      sp.expand(42*(Pi0(u)*Rt(2*u) - Pi0(2*u)*Rt(u)) + u*Q6) == 0)
check('D(u) - D(2u) = -(5u/63) C3',
      sp.expand(D(u) - D(2*u) + R(5, 63)*u*C3) == 0)
check('E(u,u) = 8u^4 (D(u) - D(2u))',
      sp.expand(E.subs(x, u) - 8*u**4*(D(u) - D(2*u))) == 0)

# part 2: Theorem 30A and the real roots of Q6
P6, P3 = sp.Poly(Q6, u), sp.Poly(C3, u)
check('C3 irreducible over Q', P3.is_irreducible)
check('gcd(Q6, C3) = 1  (case x = u empty)', sp.gcd(P6, P3).degree() == 0)
nr = P6.count_roots(0, 1)
print('Q6 irreducible:', P6.is_irreducible, '; number of roots in (0,1):', nr)
check('Q6 has exactly two roots in (0,1)', nr == 2)

# part 3: case x != u
Pg = sp.expand(42*(Pi0(x)*Rt(u) - Pi0(u)*Rt(x)))      # = 42 R~(u) Pi_gamma(x)
q1, r1 = sp.div(Pg, x - u, x)
q2, r2 = sp.div(sp.expand(E), x - 2*u, x)
check('exact divisions', sp.expand(r1) == 0 and sp.expand(r2) == 0)
Res = sp.Poly(sp.resultant(q1, q2, x), u)
g = sp.gcd(P6, Res)
print('gcd(Q6, Res_x(Pi_gamma/(x-u), E/(x-2u))) =', sp.factor(g.as_expr()))
check('that gcd is 1  (case x != u empty)', g.degree() == 0)

# predicted numbers (section 3.1)
for r in P6.real_roots():
    rv = sp.N(r, 40)
    if not (0 < rv < 1):
        continue
    gam = -4*Pi0(rv)/Rt(rv)
    print('u =', sp.N(rv, 12), ' gamma =', sp.N(gam, 8), ' 2u =', sp.N(2*rv, 12))
    for xr in sp.Poly(sp.expand(q1.subs(u, rv)), x).nroots(n=30):
        print('    x =', sp.N(xr, 12), '  E(u,x) =', sp.N(E.subs({u: rv, x: xr}), 8))

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* `ALL PASS`. Predicted printout:

| u | γ | x (other than 2u) | E(u, x) |
|---|---|---|---|
| ≈ 0.2982 | ≈ 0.0459 | ≈ 0.0803, 0.8646 | ≈ +6.7e−4, −6.4e−4 |
| ≈ 0.8090 | ≈ −0.3035 | ≈ 0.1604, 0.4747 | ≈ −0.32, −1.93 |

At x = 2u the script prints E = 0, which is the spurious root. With `ALL PASS`, sub-case (P2) of row M = 1, z = 0 is empty and leaf (P) is (P1), given Theorems 27B, 28A, 28B, 29A, 29B, which no script tests.

*Refuting or qualifying outcomes.*

| Failing line | Meaning |
|---|---|
| first identity | my expansion of Q6 is wrong; Theorem 30A and the numbers of 3.1 fall; Script AE part 3 still decides (P2) |
| C3 irreducible, or gcd(Q6, C3) | Theorem 30A fails; the common roots are candidates for (P2a) with stage 8 at node u |
| two roots in (0, 1) | the sampling of 3.1 missed a root; harmless if the next check passes |
| the gcd with Res is not 1 | a root u of Q6 has E(u, x) = 0 at a further root x of Π_γ, or (tD)′(2u) = 0; inspect the printed table; a real u in (0, 1) with x ∉ {0, u, 2u} is a genuine candidate for (P2), to be tested against (T6) (last block of Script AE) |


---

<!-- session 31, 2026-12-10 12:07, 14 min -->

## 1. STATE

**Headline.** Nothing was run. One new rows-only result: **in shape (α3), which is all of m = 1, dim D_5 ≥ 5** (Theorem 31A). The proof is short and self-contained here, apart from the (α3) data of sessions 24–27. It rests on a "three-node closure" lemma: the first stage off T whose node is outside {0, u, 2u} has Y = P(c) ≠ 0, so q always meets three node values. Consequences:

- **Row M = 1, z = 0 with D(1), all three leaves (P), (Zt), (Zℓ):** dim D_5 = 5, c·D(c) ∈ D_5, N_5 = span(b∘1_T, b∘q), Δ_2 = ((1−a)²/2)·b∘1_T, a ≠ 1, and the last stage with node ≠ 1 lies in T. This is the level-5 backbone of Theorem 27B, now without its genericity hypotheses.
- **L-α:** sub-branch (T) ("q on two node values") is empty, so Theorem 8A holds in all of (α).
- **Item F:** a spread Δ_1 (at least three node values) forces m ≥ 2. In the rows where m = 1 is forced, Δ_1 ≠ 0 sits on at most two node values with zero node sums.
- **All (α3) leaves with D(1):** (dim D_5, π_5, n_5) ∈ {(5,1,2), (5,0,1), (6,1,1)}.

**Established this session.**
- Session 30 **[CHECKED]**: Lemma 30.1 (all coefficients), Theorem 30A, Proposition 30F. One scope error in its 3.2: (U3) must sum over all columns (section 2).
- **Lemma 31.1 [PROOF]**, **Theorem 31A [PROOF, given the (α3) data: 24A, 26A, 27A]**, **Corollaries 31B–31E [PROOF, given 8E, 30F, Fang's Theorems 1 and 4]**. Script AG checks the algebra.

**Master table** (12 stages, order 9, D(1) unless said; T = supp τ, m = number of node values on T). Universal: dim D_2, D_3, D_4 = 1, 2, 3 (13A, two proofs); m = 1 ⇒ shape (α3) and now dim D_5 ≥ 5; m = 2 ⇒ D_4 lives on T ⊇ {2,3,4,5} (22A); m ≥ 3 ⇒ {2,3,4} ⊂ T with distinct nodes and 5 or 6 ∈ T (14B).

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A, 19A, 19B, 20A, 21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D; determinant machine-checked |
| M = 0, z = 1, repeated node | open: (α), leaf L-α; branch (T) now empty | sessions 4–8, 29B, 31A |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2, 3 (W_3 ≠ 0) | open: m = 1 forced, L-α3Z | 22A |
| M = 0, z = 4..7, m = 1 | open: L-α3Z | 26A |
| M = 0, z = 4..7, m ≥ 2 | open: W_4 = 0, b_2 = b_3 = b_4 = 0, L-W4 | 14B, 22A |
| M = 1, z = 0 | (P2) **empty: hand numerics, Script AF pending**; open: (P1), (Zt), (Zℓ), all with the level-5 backbone | 27A–29C, 30A, 31C |
| M = 1, z = 1 | open: m = 1 forced, L-α3Z | 20B, 22A |
| M = 1, z ≥ 2, m = 1 | open: L-α3Z | 26A |
| M = 1, m = 2 | **empty** except leaves (L2) (z = 2), (K) (z = 3,4,5) | 22C, 23 |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open, L-M1m3 | 20B |
| any row, Δ_1 ≠ 0 | open: spread ⇒ m ≥ 2 and flag 1,2,3,4; else at most two node values | 30F, 31D |

**Open leaves, one line each** (details: session 30, section 3.3).
- **L-P1** (M=1, z=0): T = {2, 11}, twin c_4 = c_5 = 2u, closed forms q_i = −U(c_i)/f(c_i), interpolatory weights; about 12 unknowns against about 20 equations; close by exact elimination (u, f, c_6, c_7) → c_8 → (c_9, c_10).
- **L-Zt** (c_4 = c_5 = c_6 = 2u) and **L-Zℓ** (a = c_4 = 2u, stage 5 or 6 in T): rows 5–7 explicit (3.5); column side Σ_{l∈T} b_l a_li = y·b_i q_i off T (31C); no count yet.
- **L-α** (M=0, z=1): generic (S1) reduces to one univariate T(u) = 0 (Script I); (S0), (C), (X1)–(X3) open.
- **L-α3Z** ((α3) with zero weights): row side known; with D(1), n_5 ≤ 2 and dim D_5 ∈ {5, 6}; column side not written.
- **L-W4** (M=0, z ≥ 4, m ≥ 2): stage order 4 on at most 8 weighted stages; 𝒩 ∋ c^kΔ_2, Δ_3, cΔ_3, Δ_4, Δ_2A; level 5 untouched.
- **L-L2** (M=1, m=2, z=2): five distinct τ-values, six weighted nodes, stages 10, 11 ∈ S, N_5 = span(b∘τ, b∘τ²), second node (3γ−1)/2.
- **L-K** (M=1, m=2, z=3,4,5): S is one cancelling pair.
- **L-M1m3** (M=1, m ≥ 3, z ≥ 2): S is one pair in N_6, or |S| ≤ 3 with 12 ∈ S.
- **L-F** (Δ_1 ≠ 0): spread with m ≥ 2 (stages off T have stage order 4, and D_5 = D_4 ⊕ ℝ·cD(c)); or Δ_1 on at most two node values.

**Ledger** (unchanged from session 30, 3.5).
- External and unchecked: Fang's Theorems 1, 2, 4.
- Machine-checked: Lemma R only.
- Everything else: hand proofs read by the following session.
- Highest-value human check: the chain 15A–19A–19B–20A–21A.
- Script order: AF/AE, AG, AB, AC, I, AD, N, P, then the rest.

**Agenda.** R, A, B, C, D, E1: settled. D2: open (L-α, minus (T)). E2, E3: in progress as in the table. F: in progress (30F, 31D). G: written in session 30, table updated here; final text due next session.

**Next session (the last).** Final G from the table and leaf list above. If room for mathematics: transfer steps 2–8 of Theorem 27B to (Zℓ) from Corollary 31C; the first test is column 4 (stage 4 at node a, off T, q_4 ≠ 0).

```json
{"session": 31, "item": "E2+F",
 "verdict": "Session 30 re-derived (Lemma 30.1 coefficient by coefficient, Theorem 30A, Proposition 30F), no error in its theorems; one scope error in its notation block (U3 must include the T-columns). New, rows only: three-node closure lemma and Theorem 31A, in shape (alpha3) (= all of m=1) dim D_5 >= 5, because q is always nonzero on a third node and A(cq) is outside span(1_T, f(c)q) in both the twin and the non-twin case. Consequences: row M=1, z=0 with D(1) has dim D_5 = 5, cD(c) in D_5, N_5 = b∘D_3 and Delta_2 = ((1-a)^2/2) b∘1_T in all three leaves (P), (Zt), (Zl); branch (T) of configuration (alpha) is empty; with D(1) every m=1 leaf has (dim D_5, pi_5, n_5) in {(5,1,2),(5,0,1),(6,1,1)}; item F: Delta_1 on >= 3 node values forces m >= 2, so in rows M=0 z<=3 and M=1 z=0 a nonzero Delta_1 sits on at most two node values. Master table and leaf list updated for the final synthesis. Nothing run; one script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "open: configuration (alpha), leaf L-alpha; sub-branch (T) now empty", "E": "in progress: rows M=2 empty; M=1 z=0 reduced to (P1), (Zl), (Zt), all with dim D_5 = 5 and N_5 = b∘D_3, (P2) empty pending Script AF; M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced; M=0 m>=2 open with W_4=0; (alpha3) with zero weights open", "F": "in progress: Proposition 30F, Corollary 31D (spread Delta_1 forces m >= 2)", "G": "written in session 30, table updated in session 31; final text due in the last session"},
 "next": "G", "all_settled": false}
```

## 2. Check of the previous session

**[CHECKED] Lemma 30.1.** I expanded both products coefficient by coefficient.
- A·R̃(2u) = 4704u⁷ − 12936u⁶ + 14084u⁵ − 7826u⁴ + 2380u³ − 392u² + 32u − 1.
- B·R̃(u) = 9408u⁷ − 23520u⁶ + 23296u⁵ − 11816u⁴ + 3290u³ − 497u² + 37u − 1.
- The difference is −u·Q6(u) with Q6 as stated.

**[CHECKED] Theorem 30A.**
- C3′ = 567u² − 392u + 63 has roots near 0.254 and 0.437, so the monotonicity claims on u ≤ 1/7 and u ≥ 1/2 hold.
- The rational candidates strictly between 1/7 and 1/2 are exactly 2/9, 2/7, 1/3, 3/7, and C3 there is 32/81, 20/49, 2/9, −6/49. So C3 is irreducible.
- Gauss's lemma then needs 189 | 4704, which fails. A shorter ending: the constant terms would need 6 | 5.

**[CHECKED] Hand numerics for Q6**, at the sample points I recomputed: Q6(0.3) = −0.0027, Q6(0.4) = −0.045, Q6(0.5) = −1/4, Q6(0.8) = −1.285, Q6(1) = 152. The claim "exactly two roots in (0, 1)" remains a sketch: the sampling does not exclude a pair of roots near the local maximum at 0.4. Script AF's `count_roots` decides it.

**[CHECKED] Proposition 30F.**
- Δ_1 annihilates E_7, because (1 − c)∘v has degree ≤ 8.
- n_j = 11 − j − dim D_j + π_j follows from Theorem 8E, which I re-proved (E_j/D_j ≅ P_j/{p : p(c) ∈ D_j}).
- (b): n_5 ≥ 3 and π_5 ≤ 1 give dim D_5 ≤ 4; strict growth gives equality, and dim D_4 = 3.
- (c), (d): as written.

**[ERROR, scope only] Session 30, section 3.2, equation (U3).** It is written as Σ′a_ij Y_j = (u − c_i)Y_i with Σ′ over columns off T. The identity Aq = (u − c)q sums over all columns, and q vanishes at stage 2 but not necessarily at the other stages of T. In leaf (Zℓ), for example, Y_5 = 6ur ≠ 0 at a T-stage. So (U3) is correct as written only for rows whose T-columns other than column 2 are empty or carry q = 0, which is the situation in leaf (P). (U1), (U2), (U4) are correct for every row off T; I re-derived them in 3.1. No theorem of session 30 is affected.

## 3. Work

### 3.1 Shape (α3): the data, re-derived where used

**Data taken from 24A, 26A, 27A (statements).** m = 1 and dim D_3, D_4 = 2, 3, with distinct rows:
- T = supp τ lies on the node a = c_2, and 2 ∈ T, 3 ∉ T, 4 ∉ T.
- τ = −(a²/2)·1_T; q = Aτ; D_3 = span(1_T, q); D_4 = span(1_T, q, cq).
- u = c_3 ≠ 0 and c_4 = 2u.

Put Y_i = a·Σ_{j∈T} a_ij = −(2/a)q_i and P(t) = −t²(t − 2u)/(2u). Note q_1 = q_2 = 0.

**[CHECKED] Constants.**
- Row 3: a_32 = u²/(2a), Y_3 = u²/2.
- Stage 2 and stage 3 fix d_3 = Ac² − c³/3 = −(a³/3)1_T + κq with κ = −2 + 4u/(3a).
- Row 4 then gives Y_4 = −2u², a_43 = 4u.
- Stages 2, 3, 4 fix d_4 = Ac³ − c⁴/4 = −(a⁴/4)1_T + (β + γc)q with β = −2a + 2u²/a, γ = −u/a.
- Likewise Aq = (u − c)q on all stages.

**[CHECKED] Row system.** For every stage i ∉ T, with Σ′ over the columns j ∉ T:

- (U1) Y_i + Σ′a_ij c_j = c_i²/2;
- (U2) (2u/3)Y_i + Σ′a_ij c_j² = c_i³/3;
- (U4) (u(2u − c_i)/2)·Y_i + Σ′a_ij c_j³ = c_i⁴/4.

These three use only τ_i = 0 and the formulas for d_3, d_4. The T-columns enter through Y_i alone, because c = a on T.

### 3.2 The three-node closure

**Lemma 31.1 [PROOF].** In shape (α3), let i ∉ T be a stage such that every stage j < i with j ∉ T has c_j ∈ {0, u, 2u}. Then c_i = 2u or Y_i = P(c_i).

*Proof.* Put w = c_i, α = Σ a_ij over j ∉ T with c_j = u, and σ = Σ a_ij over j ∉ T with c_j = 2u. Then (U1), (U2), (U4) read

- Y + uα + 2uσ = w²/2,
- (2u/3)Y + u²α + 4u²σ = w³/3,
- (u(2u − w)/2)Y + u³α + 8u³σ = w⁴/4.

Take u·(first) − (second), then u·(second) − (third), and eliminate σ:

(u/2)(w − 2u)·Y = −w²(w − 2u)²/4.

For w ≠ 2u this is Y = P(w). The determinant of the system is u⁴(2u − w). ∎

By-product, used in 3.5: when w ≠ 2u, α = w²(w − u)/(3u²) and σ = w²(w − u)/(12u²).

**Corollary 31.2 [PROOF].** In shape (α3), for a method of order ≥ 9:
- (a) there is a first stage i_0 ∉ T with c_{i_0} ∉ {0, u, 2u}, and q_{i_0} = −(a/2)P(c_{i_0}) ≠ 0;
- (b) q is nonzero off T at three distinct node values u, 2u, c_{i_0};
- (c) 1_T, q, cq, c²q are linearly independent.

*Proof.*
- (a) If every stage off T had its node in {0, u, 2u}, all twelve nodes would lie in {0, u, 2u, a}. Then p = ∏(x − node)² over the distinct nodes has degree ≤ 8, Σ b_i p(c_i) = 0 and ∫p > 0, against the quadrature conditions. So i_0 exists, Lemma 31.1 applies to it, and P vanishes only at 0 and 2u.
- (b) Stages 3, 4, i_0.
- (c) A relation α1_T + f(c)q = 0 with deg f ≤ 2 gives f three roots, so f = 0 and then α = 0. ∎

### 3.3 Theorem 31A

**Theorem 31A [PROOF, given the data of 3.1].** In shape (α3), for a method of order ≥ 9 with distinct rows, the five vectors 1_T, q, cq, c²q, g = A(cq) are linearly independent defects of degree ≤ 5. Hence **dim D_5 ≥ 5**. More precisely, g ∉ F = ℝ1_T + {f(c)∘q : f a polynomial}.

*Proof.* All five are defects of degree ≤ 5, and the first four are independent by 31.2(c). It remains to show g ∉ F. I split by stage 5.

*Stage 5 ∉ T.* Lemma 31.1 with i = 5 (earlier off-T stages 1, 3, 4) gives c_5 = 2u or Y_5 = P(c_5).
- In the second case, α = a_53 and σ = a_54 have the by-product values. Row 5 of Aq = (u − c)q has no T-contribution (q_2 = 0) and reads a_53Y_3 + a_54Y_4 = (u − w)Y_5. The left side is w²(w − u)/6 − w²(w − u)/6 = 0, so w²(w − u)(w − 2u) = 0. Then w = 0 makes row 5 equal to row 1, and w = u makes it equal to row 3.
- So c_5 = 2u: the *twin*. There the three equations have rank 2 and give a_54 = (Y_5 + 2u²)/(6u) and a_53 = 4(u² − Y_5)/(3u) with Y_5 free. Y_5 ≠ −2u² = Y_4, since otherwise rows 4 and 5 coincide.
- Put G = A(cY), so g = −(a/2)G. Then G_4 = a_43·u·Y_3 = 2u⁴ and G_5 = a_53·u·Y_3 + a_54·2u·Y_4 = (2u²/3)(−u² − 2Y_5).
- The functional Λ(w) = Y_5w_4 − Y_4w_5 kills 1_T (stages 4, 5 ∉ T) and every f(c)∘q (same node, Y ∝ q). But Λ(G) = −(2u⁴/3)(Y_5 + 2u²) ≠ 0. So g ∉ F.

*Stage 5 ∈ T.* Then c_5 = a and τ_5 = −a²/2.
- Write r = a_54, p = a_53, Y_5 = a·a_52. The stage-5 entries of τ, d_3, d_4 give the homogeneous system Y_5 + up + 2ur = 0, (2u/3)Y_5 + u²p + 4u²r = 0, (u(2u − a)/2)Y_5 + u³p + 8u³r = 0.
- The first two give Y_5 = 6ur and p = −8r. The third becomes 3u²(2u − a)r = 0.
- r = 0 makes row 5 equal to row 2. So **a = 2u** and row 5 = row 2 + r·(4, 3, −8, 1, 0, …) with r ≠ 0. This re-derives the corresponding clause of 27A.
- Now q_2 = 0, q_4 = 2u³, q_5 = −6u²r, and g_2 = 0, g_4 = a_43·u·q_3 = −2u⁵, g_5 = a_53·u·q_3 + a_54·2u·q_4 = 8ru⁴.
- If g = α1_T + f(c)∘q, stage 2 gives α = 0 and stage 4 (node 2u, off T) gives f(2u) = −u². Stage 5 (node 2u, in T) would then need g_5 = 6ru⁴. But g_5 = 8ru⁴. So g ∉ F. ∎

**Where 12 stages is used.** Only through shape (α3) itself (dim D_4 = 3 with τ on one node). The lemma uses order 9 only for "at least five distinct nodes". Every known 13-stage set has dim D_4 = 4, so nothing is said about them.

### 3.4 Consequences

**Corollary 31B (level 5 for every m = 1 leaf) [PROOF, given 13A, 8E].** For 12 stages, order 9, D(1), m = 1:

(dim D_5, π_5, n_5) ∈ {(5, 1, 2), (5, 0, 1), (6, 1, 1)}.

So the rows Δ_2, cΔ_2, Δ_3, Δ_2A, b∘1_T, b∘q span at most 2 dimensions. If they span 2, then dim D_5 = 5, c·D(c) ∈ D_5 and N_5 is their span.

*Proof.* n_5 = 6 − dim D_5 + π_5 with π_5 ≤ 1. Δ_2 ≠ 0 (Lemma N) lies in N_6 ⊂ N_5, so n_5 ≥ 1. Theorem 31A gives dim D_5 ≥ 5. All the rows named lie in N_5: Lemma 9.1, and b∘D_3 ⊂ N_5 because w∘v is a defect of degree ≤ 8 for w ∈ D_3, v ∈ E_5. ∎

**Corollary 31C (row M = 1, z = 0, with D(1): all of (P), (Zt), (Zℓ)) [PROOF, given Fang's Theorem 4 for m = 1].** With all weights nonzero and D(1):

- (a) dim D_5 = 5, D_5 = span(1_T, q, cq, c²q, g), c·D(c) ∈ D_5, and **N_5 = span(b∘1_T, b∘q)**.
- (b) **Δ_2 = ((1 − a)²/2)·b∘1_T.** So a ≠ 1, the last stage k with node ≠ 1 lies in T, and for every stage i:
  Σ_{l>i} b_l(1 − c_l)a_li = b_i(1 − c_i)²/2 if i ∉ T, and = 0 if i ∈ T.
- (c) Δ_3 = b∘(α_3 1_T + β_3 q), and (b∘1_T)A = b∘(x1_T + yq), that is Σ_{l∈T} b_l a_li = b_i(x·1_T(i) + y·q_i) for every i.
- (d) Let j* be the last stage off T with node x* ≠ 1. Then y·q_{j*} = (1 − x*)²/(2(1 − a)), so y ≠ 0 and q_{j*} ≠ 0. Also β_3 = y(1 − a)(1 + 2x* − 3a)/3, x = −y·q_k, and q_i = 0 for every i > k.

*Proof.*
- (a) b∘1_T and b∘q are independent because no weight vanishes, so n_5 ≥ 2. Corollary 31B leaves only (5, 1, 2).
- (b) Δ_2 = b∘(α1_T + βq) and cΔ_2 = b∘(αa1_T + βcq) both lie in N_5. If β ≠ 0 then cq ∈ span(1_T, q), against dim D_4 = 3. With D(1), Δ_{2,i} = Σ_{l>i} b_l(c_l − 1)a_li + b_i(1 − c_i)²/2. At i = k the sum is empty in effect (c_l = 1 above k), so Δ_{2,k} ≠ 0, k ∈ T and α = (1 − a)²/2.
- (c) Δ_3 ∈ N_5. b∘τ ∈ N_6, so (b∘1_T)A ∈ N_5.
- (d) Above j* there are only T-stages (node a) and node-1 stages. Put S = Σ_{l∈T, l>j*} b_l a_{l j*}.
  - Δ_{2,j*} = 0 gives S = b_{j*}(1 − x*)²/(2(1 − a)), and (c) gives S = y·b_{j*}q_{j*}.
  - Δ_{3,j*} = (a² − 1)S + b_{j*}(1 − x*)²(2 + x*)/3 = β_3 b_{j*}q_{j*} gives β_3.
  - (c) at i = k gives x + y·q_k = 0, and at i > k gives y·q_i = 0. ∎

Session 27's Theorem 27B stated (a)–(c) for the generic branch only (stages 5, 6 off T, c_6 ≠ 2c_3). Here they hold in every leaf, by a proof I can see. The relation in (d) has the same form as session 28's (Q9).

**Corollary 31D (item F) [PROOF, given 30F and Fang's Theorem 1].** Let 12 stages, order 9, Δ_1 ≠ 0 meeting ν node values.
- (a) If ν ≥ 3 then m ≥ 2. Indeed 30F(b) gives dim D_3, D_4, D_5 = 2, 3, 4; with m = 1 the shape is (α3) (24A, 26A are rows-only) and Theorem 31A gives dim D_5 ≥ 5.
- (b) So ν ≤ 2, with zero node sums (30F(d)), in every row where the flag forces m = 1:
  - M = 0, z = 1 (T = {2});
  - M = 0, z = 2, 3 (m ≥ 2 needs z ≥ 4, by 14.2, 14B, 22A, all rows-only given the flag);
  - M = 1, z = 0 (Fang's Theorem 4);
  - M = 1, z = 1, if Theorem 20B's "m ≥ 3 ⇒ z ≥ 2" does not use D(1). I cannot see its proof, so this row is **[CONJECTURE]** here.
- (c) If ν ≥ 3 (so m ≥ 2): D_4 ⊂ ℝ^T (13C, 22A) and D_5 = D_4 ⊕ ℝ·cD(c). So every stage i ∉ T has stage order 4, and for every defect w of degree ≤ 5, w_i = μ(w)·c_iD(c_i). In particular (Ac⁴)_i = c_i⁵/5 + μ_5·c_iD(c_i).

**Corollary 31E (leaf L-α) [PROOF].** In configuration (α), q is nonzero on three node values. Session 5's sub-branch (T) is empty, and Theorem 8A (dim D_5 = 5, c·D(c) ∈ D_5, n_5 = 2, with or without D(1)) holds in all of (α).

### 3.5 The leaves (Zt) and (Zℓ): the rows, for the record

**[PROOF, from 3.1–3.3]**

- **(Zℓ), stage 5 ∈ T.** a = 2u. Rows 1–5 in the order (column 1, 2, 3, 4):
  - row 2 = (2u, 0, 0, 0);
  - row 3 = (3u/4, u/4, 0, 0);
  - row 4 = (−u, −u, 4u, 0);
  - row 5 = (2u + 4r, 3r, −8r, r) with r ≠ 0.
  
  Stage 4 has node a, lies off T and has q_4 = 2u³ ≠ 0. By 31C(b), column 4 must satisfy Σ_{l>4} b_l(1 − c_l)a_l4 = b_4(1 − 2u)²/2, and column 5 the same sum equal to 0.
- **(Zt).** Rows 5 and 6 are twins with parameters Y_5, Y_6 ∉ {−2u²}, Y_5 ≠ Y_6, and a_65 = 0. The last claim comes from row 6 of Aq = (u − c)q, which reduces to a_65(Y_5 + 2u²) = 0.
  
  If 7 ∉ T and c_7 ≠ 2u, then Y_7 = P(c_7) by Lemma 31.1. The entries a_74, a_75, a_76 are tied by their sum σ and by one equation from Aq, so one of them stays free. Row 7 is not rigid, unlike in leaf (P).

**Remark on item G.** No leaf gained a candidate. The three leaves of row M = 1, z = 0 now share one column-side frame (31C), so one argument in the style of 27B–28B could treat them together.

## 4. Computations to run

**Script AG.** Purpose: check exactly the algebra of 3.1–3.3 (the constants of (α3), the closure elimination, the twin row and Λ(G), the T-row at stage 5 with a = 2u, the two non-membership tests).

```python
import sympy as sp

R = sp.Rational
u, a, w, Y, al, sg, Y5, r, x2, x3, x4 = sp.symbols('u a w Y alpha sigma Y5 r x2 x3 x4')
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

def zero(M):
    return all(sp.simplify(e) == 0 for e in M)

kap = -2 + 4*u/(3*a)
bet = -2*a + 2*u**2/a
gam = -u/a

def head(c5, row5, aval=None):
    """5-stage head: nodes (0, a, u, 2u, c5); rows 2-4 of (alpha3); row5 = (a52, a53, a54)."""
    c = [0, a, u, 2*u, c5]
    A = sp.zeros(5, 5)
    A[1, 0] = a
    A[2, 1] = u**2/(2*a); A[2, 0] = u - A[2, 1]
    A[3, 1] = -2*u**2/a;  A[3, 2] = 4*u; A[3, 0] = 2*u - A[3, 1] - A[3, 2]
    A[4, 1], A[4, 2], A[4, 3] = row5
    A[4, 0] = c5 - sum(row5)
    if aval is not None:
        A = A.subs(a, aval); c = [sp.sympify(ci).subs(a, aval) for ci in c]
    return A, c

def vecs(A, c, T):
    n = len(c)
    pw = lambda k: sp.Matrix([ci**k for ci in c])
    tau = A*pw(1) - pw(2)/2
    q = A*tau
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    cq = sp.Matrix([c[i]*q[i] for i in range(n)])
    g = A*cq
    oneT = sp.Matrix([1 if i in T else 0 for i in range(n)])
    return tau, q, d3, d4, cq, g, oneT

# ---- part 1: constants of (alpha3) on the twin head (stage 5 off T, node 2u)
row5 = (Y5/a, 4*(u**2 - Y5)/(3*u), (Y5 + 2*u**2)/(6*u))
A, c = head(2*u, row5)
tau, q, d3, d4, cq, g, oneT = vecs(A, c, {1})
check('twin head: tau = -(a^2/2) 1_T', zero(tau + a**2/2*oneT))
check('twin head: d3 = -(a^3/3) 1_T + kappa q', zero(d3 + a**3/3*oneT - kap*q))
check('twin head: d4 = -(a^4/4) 1_T + (beta + gamma c) q',
      zero(d4 + a**4/4*oneT - sp.Matrix([(bet + gam*c[i])*q[i] for i in range(5)])))
check('twin head: A q = (u - c) q',
      zero(A*q - sp.Matrix([(u - c[i])*q[i] for i in range(5)])))
Lam = sp.factor(q[4]*g[3] - q[3]*g[4])
print('Lambda(g) on the twin =', Lam)
check('Lambda(g) = -a^2 u^4 (Y5 + 2u^2)/6',
      sp.simplify(Lam + a**2*u**4*(Y5 + 2*u**2)/6) == 0)

# ---- part 2: three-node closure (Lemma 31.1)
e1 = Y + u*al + 2*u*sg - w**2/2
e2 = R(2, 3)*u*Y + u**2*al + 4*u**2*sg - w**3/3
e4 = u*(2*u - w)/2*Y + u**3*al + 8*u**3*sg - w**4/4
Mx = sp.Matrix([[1, u, 2*u], [R(2, 3)*u, u**2, 4*u**2], [u*(2*u - w)/2, u**3, 8*u**3]])
check('closure determinant = u^4 (2u - w)', sp.expand(Mx.det() - u**4*(2*u - w)) == 0)
sol = sp.solve([e1, e2, e4], [Y, al, sg], dict=True)[0]
P = -w**2*(w - 2*u)/(2*u)
check('Y = P(w)', sp.simplify(sol[Y] - P) == 0)
check('alpha = w^2 (w-u)/(3u^2)', sp.simplify(sol[al] - w**2*(w - u)/(3*u**2)) == 0)
check('sigma = w^2 (w-u)/(12u^2)', sp.simplify(sol[sg] - w**2*(w - u)/(12*u**2)) == 0)
res = sp.factor(sol[al]*u**2/2 + sol[sg]*(-2*u**2) - (u - w)*sol[Y])
print('stage 5 off T, node w != 2u: residual of (Aq)_5 =', res)
check('that residual is w^2 (w-u)(w-2u)/(2u) up to sign',
      sp.simplify(res**2 - (w**2*(w - u)*(w - 2*u)/(2*u))**2) == 0)

# ---- part 3: stage 5 in T (node a): homogeneous system, a = 2u forced
A, c = head(a, (x2, x3, x4))
tau, q, d3, d4, cq, g, oneT = vecs(A, c, {1, 4})
eqs = [tau[4] + a**2/2,
       d3[4] + a**3/3 - kap*q[4],
       d4[4] + a**4/4 - (bet + gam*a)*q[4]]
J = sp.Matrix(eqs).jacobian([x2, x3, x4])
check('system for a T-stage at position 5 is homogeneous',
      all(sp.simplify(e.subs({x2: 0, x3: 0, x4: 0})) == 0 for e in eqs))
dJ = sp.factor(J.det())
print('its determinant =', dJ)
check('determinant vanishes iff a = 2u (a, u != 0)',
      sp.simplify(dJ.subs(a, 2*u)) == 0 and sp.simplify(sp.cancel(dJ/(a - 2*u))).subs({a: 1, u: 1}) != 0)

A, c = head(a, (3*r, -8*r, r), aval=2*u)
tau, q, d3, d4, cq, g, oneT = vecs(A, c, {1, 4})
k2, b2, g2 = [e.subs(a, 2*u) for e in (kap, bet, gam)]
check('T-row: tau_5 = -a^2/2', sp.simplify(tau[4] + 2*u**2) == 0)
check('T-row: d3 = -(a^3/3) 1_T + kappa q', zero(d3 + (2*u)**3/3*oneT - k2*q))
check('T-row: d4 = -(a^4/4) 1_T + (beta + gamma c) q',
      zero(d4 + (2*u)**4/4*oneT - sp.Matrix([(b2 + g2*c[i])*q[i] for i in range(5)])))
check('T-row: A q = (u - c) q',
      zero(A*q - sp.Matrix([(u - c[i])*q[i] for i in range(5)])))
check('T-row: g_2 = q_2 = 0', sp.simplify(g[1]) == 0 and sp.simplify(q[1]) == 0)
f2u = sp.simplify(g[3]/q[3])                 # forced value of f(2u) from stage 4
resid = sp.factor(g[4] - f2u*q[4])           # stage 5, with alpha = 0 from stage 2
print('T-row: f(2u) =', f2u, '; residual at stage 5 =', resid)
check('T-row: residual = 2 r u^4 (nonzero)', sp.simplify(resid - 2*r*u**4) == 0)

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* `ALL PASS`, with the printed values Λ(g) = −a²u⁴(Y5 + 2u²)/6, a determinant containing the factor (a − 2u), f(2u) = −u², and residual 2ru⁴. Together with the hand argument of 3.2–3.3 (five distinct nodes; three roots of a quadratic) this confirms Theorem 31A.

*Refuting or qualifying outcomes.*

| Failing line | Meaning |
|---|---|
| any "twin head" or "T-row" identity | my reconstruction of the (α3) constants κ, β, γ or of row 5 is wrong; Theorem 31A must be redone from the true constants |
| closure determinant, or Y = P(w) | Lemma 31.1 fails; 31.2 and every corollary of 3.4 fall with it |
| Λ(g) vanishes identically, or the T-row residual is 0 | g ∈ F in that case; Theorem 31A then holds only in the other case, and Corollaries 31B–31E must be restricted accordingly |
| the determinant has no factor (a − 2u) | the clause "a T-stage at position 5 forces a = 2u" (27A) is not reproduced; (Zℓ) must be re-examined |

Scripts AF and AE (session 30, session 29) remain the first to run; they decide (P2).


---

<!-- session 32, 2026-12-10 12:15, 8 min -->

## 1. STATE

**Headline.** Nothing was run. Session 31 re-derives without error. One new result, and the final synthesis (item G) is in 3.3–3.7.

**New: Theorem 32A [PROOF, given 13A, 8E, the (α3) data of 24A/26A/27A, 31A, 31C, Fang's Theorem 4].** In the row M = 1, z = 0 with D(1):

- T = supp τ = {2, k}, b_k = −b_2, a_k2 = 0, row k = a·e_1 + (y/b_k)(b∘q), and k ∈ {10, 11}.
- Every node value carries at most two stages off T, and a root of D carries at most one.
- b_1 ≠ 1/25, and D(2c_3) ≠ 0 when stage 5 is the twin of stage 4.
- **Leaves (Zt) and (Zℓ) are empty.** So this row is leaf (P) alone, that is (P1) once Script AF confirms that (P2) is empty.

The tool is a node-group principle (Lemma 32.1, any s): a vector of E_4 supported on one node group with zero b-sum is a defect. Combined with N_4 = b∘D_4 ⊕ ℝκ_4, it bounds every node group.

**Final master table** (12 stages, order 9, D(1) unless said; T = supp τ, m = number of node values on T).

Universal facts used throughout:
- dim D_2, D_3, D_4 = 1, 2, 3 (13A, re-proved in session 17).
- m = 1 ⇒ shape (α3) and dim D_5 ≥ 5.
- m = 2 ⇒ D_4 lives on T ⊇ {2, 3, 4, 5}.
- m ≥ 3 ⇒ {2, 3, 4} ⊂ T with distinct nodes, and 5 or 6 ∈ T.

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A, 19A, 19B, 20A, 21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D; determinant machine-checked |
| M = 0, z = 1, repeated node | open: leaf L-α (branch (T) empty) | sessions 4–8, 31E |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2, 3, W_3 ≠ 0 | open: m = 1 forced, L-α3Z | 22A |
| M = 0, z = 4..7, m = 1 | open: L-α3Z | 26A |
| M = 0, z = 4..7, m ≥ 2 | open: L-W4 | 14B, 22A |
| M = 1, z = 0 | (Zt), (Zℓ) **empty: proof** (32A); (P2) empty by hand numerics, Script AF pending; **open: L-P1 only** | 27A–31C, 32A; Fang Thm 4 |
| M = 1, z = 1 | open: m = 1 forced, L-α3Z | 20B, 22A |
| M = 1, z ≥ 2, m = 1 | open: L-α3Z | 26A |
| M = 1, m = 2 | **empty** except leaves L-L2 (z = 2) and L-K (z = 3, 4, 5) | 22C, 23 |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open, L-M1m3 | 20B |
| any row, Δ_1 ≠ 0 | open: L-F | 30F, 31D |

**Open leaves:** L-P1, L-α, L-α3Z, L-W4, L-L2, L-K, L-M1m3 with D(1), and L-F without it. Their reduced systems are in 3.4. No leaf has produced a candidate; each is overdetermined by count where a count exists.

**Ledger.**
- External, unchecked: Fang's Theorems 1, 2, 4.
- Machine-checked: Lemma R only.
- Everything else: hand proofs, each re-derived by the following session of the same model.
- No script has been run.

**Agenda.**
- R, A, B, C, D, E1: settled.
- D2: open (L-α).
- E2: in progress. Row M = 1, z = 0 is down to L-P1.
- E3: open (L-α3Z, L-W4).
- F: in progress (30F, 31D).
- G: **written** (sessions 30 and 31, final text here).

**If there is another session.** Apply the mechanism of 32A to L-α3Z and L-α: determine N_4 exactly, then use that N_4 restricted to any node group must be injective modulo D_4. In L-α branch (S), N_4 = span(κ_4, Δ_2, cΔ_2, c²Δ_2), so a node group has at most two stages, with distinct Δ_2/b (sketch in 3.2). Otherwise work on L-P1, as set out in 3.5.

```json
{"session": 32, "item": "E2+G",
 "verdict": "Session 31 re-derived (constants of (alpha3), closure lemma, Theorem 31A both cases, Corollaries 31B, 31C), no error. New: node-group principle (a vector of E_4 supported on one node group with zero b-sum is a defect) and Theorem 32A: in row M=1, z=0 with D(1), supp tau = {2,k} with b_k = -b_2, a_k2 = 0, k in {10,11}, row k explicit; every node value carries at most two stages off supp tau (at most one at a Radau node); b_1 != 1/25. Hence leaves (Zt) and (Zl) are empty and the row is leaf (P) alone, i.e. (P1) once Script AF confirms (P2) empty. Final synthesis G written: master table, eight open leaves with reduced systems, ansatz for (P1), dependency ledger, script order. Nothing run; one small script given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "open: configuration (alpha), leaf L-alpha; sub-branch (T) empty", "E": "in progress: rows M=2 empty; row M=1 z=0 reduced to the single leaf (P1) ((Zt),(Zl) empty by 32A; (P2) empty pending Script AF); M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced; M=0 m>=2 open with W_4=0; (alpha3) with zero weights open", "F": "in progress: Proposition 30F, Corollary 31D", "G": "settled: final synthesis written in session 32"},
 "next": "E3 (node-group principle on L-alpha3Z and L-alpha) or E2 (L-P1)", "all_settled": false}
```

## 2. Check of the previous session

**[CHECKED] The (α3) constants.** From τ = −(a²/2)1_T, q = Aτ and Y_i = −(2/a)q_i I recomputed:
- Y_3 = u²/2 and κ = −2 + 4u/(3a);
- Y_4 = −2u² and a_43 = 4u;
- β = −2a + 2u²/a and γ = −u/a;
- the row equations (U1), (U2), (U4).

All agree with session 31.

**[CHECKED] Lemma 31.1.** u·(U1) − (U2) and u·(U2) − (U4) give (u/3)Y − 2u²σ = uw²/2 − w³/3 and (uw/2 − u²/3)Y − 4u³σ = uw³/3 − w⁴/4. Eliminating σ gives (u/2)(w − 2u)Y = −w²(w − 2u)²/4. The by-products α = w²(w − u)/(3u²) and σ = w²(w − u)/(12u²) are correct.

**[CHECKED] Theorem 31A.**
- *Stage 5 off T, not the twin.* a_53Y_3 + a_54Y_4 = 0, so w²(w − u)(w − 2u) = 0. The roots w = 0 and w = u duplicate rows 1 and 3.
- *Twin.* a_54 = (Y_5 + 2u²)/(6u), a_53 = 4(u² − Y_5)/(3u), G_4 = 2u⁴, G_5 = (2u²/3)(−u² − 2Y_5), and Λ(G) = −(2u⁴/3)(Y_5 + 2u²) ≠ 0.
- *Stage 5 in T.* Y_5 = 6ur, p = −8r, and 3u²(2u − a)r = 0. With a = 2u: q_4 = 2u³, q_5 = −6u²r, g_4 = −2u⁵, g_5 = 8ru⁴, against the value 6ru⁴ that membership in F would need.

**[CHECKED] Corollaries 31B and 31C.**
- n_5 = 6 − dim D_5 + π_5 with π_5 ≤ 1 and dim D_5 ≥ 5.
- With no zero weight, b∘1_T and b∘q are independent in N_5, so n_5 = 2.
- cΔ_2 ∈ N_5 forces the q-coefficient of Δ_2 to vanish.
- The top identity at k gives Δ_2 = ((1 − a)²/2) b∘1_T.

One step left implicit in 31C(d): j* exists because stage 1 is off T with node 0. The formula y·q_{j*} = (1 − x*)²/(2(1 − a)) ≠ 0 then shows 3 ≤ j* < k. The clause "q_i = 0 for i > k" gives q_12 = 0, which section 3.1 uses.

No error found.

## 3. Work

### 3.1 The node-group principle and Theorem 32A

**Kernel facts [PROOF].** Let K_4(x, t) be the reproducing kernel of the polynomials of degree ≤ 4 in L²[0, 1].
- K_4(0, t) = K(t) = 630·D(t), with K(0) = 25 and K(1) = 5 (Lemma 15.2).
- By the reflection t ↦ 1 − t, K_4(x, 1) = K(1 − x).
- D(t) and D(1 − t) have no common root. With L_n the shifted Legendre polynomials, t·D(t) ∝ L_5 + L_4 and (1 − t)·D(1 − t) ∝ −L_5 + L_4. A common root would be a common root of L_4 and L_5, which does not exist.

Script AH checks the three facts.

**Lemma 32.1 (node-group principle) [PROOF; any s, order ≥ 9].** Let v ∈ E_4 be supported on stages that share one node x, and put σ = Σ b_i v_i. Then v − σ·K_4(x, c) ∈ D_4. In particular σ = 0 implies v ∈ D_4.

*Proof.* Write v as a combination of expressions of degree ≤ 4, with interpretation p of degree ≤ 4. For m ≤ 4 the order conditions give ∫ p·t^m = b·(v∘c^m) = x^m σ. So p = σ·K_4(x, ·), and v − p(c) has interpretation 0. ∎

**Setting (Z0).** 12 stages, order 9, D(1), no zero weight. By Fang's Theorem 4, M = 1 and τ lives on the node a = c_2, so m = 1 and the shape is (α3). Facts used:

- (F1) D_4 = span(1_T, q, cq), q_2 = 0, and q ≠ 0 at three stages off T with distinct nodes u, 2u, c_{i_0} (31.2).
- (F2) n_4 = 11 − 4 − 3 = 4 (8E, 13A).
- (F3) a ≠ 1, the last stage k with node ≠ 1 lies in T, q_i = 0 for i > k, and (b∘1_T)A = b∘(x·1_T + y·q) with y ≠ 0 (31C).

**Lemma 32.2 [PROOF].** In (Z0), N_4 = span(b∘1_T, b∘q, b∘cq, κ_4) and E_4 = Ann(N_4).

*Proof.* b∘D_4 ⊂ N_4 has dimension 3, since no weight vanishes. κ_4 ∈ N_4. Every row of b∘D_4 vanishes at stage 12, because 12 ∉ T and q_12 = 0, while κ_4(12) = 5b_12 ≠ 0. So the four rows are independent, and n_4 = 4. ∎

**Theorem 32A [PROOF, given (F1)–(F3)].** In (Z0):

- (a) T = {2, k}, b_k = −b_2, q_k = 0 (so a_k2 = 0), x = 0, and row k is a_k1 = a, a_kj = (y/b_k)·b_j q_j for j ≥ 2.
- (b) Every node value carries at most two stages off T. A root of D carries at most one. Two off-T stages with the same node have different q-values.
- (c) k ∈ {10, 11}.
- (d) b_1 ≠ 1/25. In leaf (P), D(2u) ≠ 0.
- (e) Leaves (Zt) and (Zℓ) are empty.

*Proof of (b).* Let Γ be the set of off-T stages at node x, with |Γ| ≥ 3. Two linear conditions on ℝ^Γ, namely Σ_Γ b_i q_i v_i = 0 and κ_4·v = 0, leave a nonzero v. All four rows of Lemma 32.2 kill it: b∘1_T because Γ ∩ T = ∅, and b∘cq because c = x on Γ. So v ∈ E_4. By Lemma 32.1, v = σK_4(x, c) + w with w ∈ D_4.

Defects vanish at stage 1, and w_12 = 0 by (F1) and (F3). Hence:
- if x ≠ 0, stage 1 gives σK(x) = 0;
- if x ≠ 1, stage 12 gives σK(1 − x) = 0.

For x ∉ {0, 1} the kernel facts give σ = 0. For x = 0, K(1) = 5 gives σ = 0. For x = 1, K(1) = 5 gives σ = 0.

So v = α1_T + (β + γc)q is supported on Γ. Stage 2 gives α = 0. Two of the three stages of (F1) have nodes ≠ x, so β = γ = 0 and v = 0, a contradiction.

If D(x) = 0 the condition κ_4·v = 0 is automatic, so |Γ| ≥ 2 already yields a nonzero v. If two stages of Γ had equal q, then v = e_i/b_i − e_i′/b_i′ would satisfy both conditions. ∎

*Proof of (a).* Let n = |T| and V = {v ∈ ℝ^T : Σ_T b_i v_i = 0, Σ_T b_i q_i v_i = 0}.
- V ⊂ E_4 by Lemma 32.2, since κ_4·v = K(a)Σ_T b_i v_i = 0.
- V ⊂ D_4 by Lemma 32.1 with σ = 0.
- A member of D_4 supported on T is a multiple of 1_T by (F1).

So n − 2 ≤ dim V ≤ 1, that is n ≤ 3.

The order conditions for 1_T, 1_T∘q and 1_T∘q∘q (degrees 2, 5, 8) give Σ_T b_i q_i^j = 0 for j = 0, 1, 2.
- n = 1 gives b_2 = 0, which is excluded.
- n = 3, T = {2, j, k}, q_2 = 0: b_j q_j = −b_k q_k and then b_k q_k(q_k − q_j) = 0.
  - If q_k = 0 then q = 0 on T and dim V = 2, a contradiction.
  - If q_j = q_k ≠ 0 then b_j = −b_k and b_2 = 0, a contradiction.
- So n = 2, b_k = −b_2 and q_k = 0.

Then (F3) at stage k gives x = −y·q_k = 0. Column j of (b∘1_T)A reads b_2 a_2j + b_k a_kj = y·b_j q_j, which gives the row. ∎

*Proof of (c), (d), (e).*
- (c) The stages k + 1, …, 12 all have node 1 and lie off T. By (b) there are at most two.
- (d) If b_1 = 1/25, then v = e_1 satisfies all four conditions, so e_1 = b_1K(c) + w, and stage 12 gives 5b_1 = 0. In (P), stages 4 and 5 share the node 2u off T, so 2u is not a root of D by (b).
- (e) (Zt) has three off-T stages (4, 5, 6) at node 2u, against (b). (Zℓ) has a T-stage at position 5 or 6, so k ≤ 6 by (a), against (c). ∎

**Consistency checks.**
- Row k: Σ_j a_kj = a + (y/b_k)Σ b_j q_j = a, and (Ac)_k = (y/b_k)Σ b_j q_j c_j = 0 = a²/2 + τ_k. Both use order conditions.
- Theorem 27B (generic branch) reported the same shape, and session 28 reported "at most two of the stages 1, 3..10 share a node" in leaf (P). Theorem 32A gives both in every leaf, by a proof visible here.

**Where 12 stages is used.** Through n_4 = 4 (dim D_4 = 3) and n_5 = 2 (dim D_5 = 5). At 13 stages no set with M = 1 is known. Lemma 32.1 itself holds for every s and can be tested on the 13-stage sets.

### 3.2 The same mechanism elsewhere [SKETCH]

In any leaf, E_4 = P_4(c) ⊕ D_4 = Ann(N_4). So the restriction of N_4 to a node group Γ has rank |Γ| − dim{members of E_4 supported on Γ}, and Lemma 32.1 controls the latter.

- **L-α, branch (S).** Session 5 gives Ann(D_4) = span(b c^m, m ≤ 4) ⊕ span(c^kΔ_2, k ≤ 2), and b∘q = ℓ(c)Δ_2. So 𝒩 = span(Δ_2, cΔ_2, c²Δ_2). On a node group away from stage 2, N_4 has rank ≤ 2. Expected conclusion: no three weighted stages share a node, and two that do have different Δ_2/b. This would prune sub-case (X1). Not written out.
- **L-α3Z.** With zero weights b∘D_4 is smaller, and the fourth row of N_4 has to be identified first (Δ_2, or a row on Z).

### 3.3 Synthesis G: what is established

**Proved inside the project** (hand proofs unless noted):

1. Theorem S (squeeze) and Corollary 1: read by a second reader.
2. Theorem D: Fang's main reduction case is empty, with or without D(1). Read by a second reader; determinant machine-checked.
3. Theorem 13A: with D(1), dim D_4 ≤ s − 9, so the flag is 1, 2, 3 at 12 stages. Two independent proofs (sessions 13 and 17).
4. Lemma 14.1: low-stage rank, no order condition needed.
5. Theorem 8E: dim E_j = dim D_j + j + 1 − π_j.
6. Rows M = 2 are empty under D(1): 15A, 19A, 19B, 20A, 21A, given Fang's Theorem 2.
7. Corollary 2's case is empty under D(1): 12D and 13B.
8. The structure theory by m:
   - m ≥ 3: 14B.
   - m = 2: 22A.
   - m = 1: only shape (α3) (24A, 26A), with c_4 = 2c_3 (27A) and dim D_5 ≥ 5 (31A).
9. Row M = 1, z = 0 under D(1): reduced to leaf (P) (32A), with (P2) empty up to Script AF (29A, 29B, 30A).
10. Row M = 1, m = 2: empty except L-L2 and L-K (22C, 23).

**Not established.** No case table row with a surviving leaf is closed. Nothing is proved without D(1) beyond Theorem D, 30F and 31D. No candidate 12-stage structure has appeared.

### 3.4 Synthesis G: the open leaves and their reduced systems

All with D(1) unless said.

**L-P1 (M = 1, z = 0).** The ansatz is in 3.5. Status: an explicit overdetermined system.

**L-α (M = 0, z = 1; c_4 = c_5 = 2c_3).**
- Rows 3–5 are explicit with one parameter Y, and Aq = (c_3 − c)q.
- dim D_5 = 5, c·D(c) ∈ D_5, and d_5 has a closed form.
- Rows i ≥ 6 obey (E1), (E2) of session 7 and the sixth equation of 8B. Rows 6 and 7 are polynomial, and row 8 has a closed form (8D).
- Branch (S), Δ_2 spread:
  - generic (S1): c_6, c_7, c_8 are functions of u, and u is a root of one univariate T(u) (Script I, never run);
  - (S0): the same with one more constant, plus (T6);
  - exceptional (X1)–(X3): open.
- Branch (C), Δ_2 on one node: framed only (5D).

**L-α3Z ((α3) with zero weights: M = 0, z ≥ 2; M = 1, z ≥ 1, m = 1).**
- Row side: 3.1 of session 31, with stage 5 the twin of stage 4 or in T.
- (dim D_5, π_5, n_5) ∈ {(5,1,2), (5,0,1), (6,1,1)}.
- Column side not written. First step: determine N_4 (3.2).

**L-W4 (M = 0, z ≥ 4, m ≥ 2).**
- b_2 = b_3 = b_4 = 0 and b_5 = 0 or b_6 = 0. W_4 = 0, so the ≤ 8 weighted stages have stage order 4.
- 𝒩 is 3-dimensional and contains c^kΔ_2 (k ≤ 2), Δ_3, cΔ_3, Δ_4, Δ_2A.
- For m ≥ 3 there are three branches by membership of stages 5, 6 in T, each with an explicit square system for rows 2–6 (session 14). For m = 2, stages 2–5 lie in T with node pattern (a,b,b,a) or (a,b,a,b).
- Level 5 is untouched. This is the 12-stage counterpart of the 13-stage families with z = 3 or 4. It is the least explored leaf and the most likely place for a method, if one exists.

**L-L2 (M = 1, m = 2, z = 2).** Five distinct τ-values, six weighted nodes, stages 10 and 11 in S, N_5 = span(b∘τ, b∘τ²), second node (3γ − 1)/2.

**L-K (M = 1, m = 2, z = 3, 4, 5).** S is a single cancelling pair.

**L-M1m3 (M = 1, m ≥ 3, z ≥ 2).** S is one cancelling pair lying in N_6 (12 ∉ S), or |S| ≤ 3 with 12 ∈ S. The sub-case z = 2 with 12 ∉ S is empty.

**L-F (Δ_1 ≠ 0, any row).**
- If Δ_1 meets ≥ 3 node values: m ≥ 2, dim D_3, D_4, D_5 = 2, 3, 4, N_5 = span(c^mΔ_1), D_5 = D_4 ⊕ ℝ·cD(c), and stages off T have stage order 4.
- Otherwise Δ_1 sits on ≤ 2 node values with zero node sums. That is forced in rows M = 0, z ≤ 3 and M = 1, z = 0.
- Row M = 0, z = 1 with distinct nodes is empty without D(1) (Theorem D).

### 3.5 Synthesis G: the ansatz for L-P1

**Stages.** 1 (node 0); 2 (node a, in T); 3 (node u); 4 and 5 (node 2u, the twin); 6–10 (nodes c_6..c_10, with c_6 ≠ 2u and c_10 ≠ 1); 11 (node a, in T); 12 (node 1).

**Constraints on the data.**
- No zero weight; b_11 = −b_2; b_1 ≠ 1/25.
- D(2u) ≠ 0; at most two off-T stages per node; none doubled at a root of D.
- D(1) holds.

**Rows** [PROOF for rows 2–5 and 11; rows 6–8 quoted from sessions 7, 8, 28, 29].
- a_21 = a.
- a_32 = u²/(2a).
- a_42 = −2u²/a, a_43 = 4u.
- a_52 = Y_5/a, a_53 = 4(u² − Y_5)/(3u), a_54 = (Y_5 + 2u²)/(6u), with Y_5 ≠ −2u².
- Row 6: Y_6 = P(c_6), with P(t) = −t²(t − 2u)/(2u).
- Row 7: a_76 = 0 and Y_7 = P(c_7).
- Relation (T6): 2u − c_6 − c_7 = 2c_6c_7(63τ³ − 112τ² + 63τ − 12), with τ = 2u.
- Row 8: ρ_8Ψ(c_8) = Θ(c_8) (29B).
- Rows 9, 10: (U1), (U2), (U4), Aq = (u − c)q, and the two level-5 equations, with Y_i prescribed below.
- Row 11: a_{11,1} = a, a_{11,2} = 0, a_{11,j} = (y/b_11)·b_j q_j.

**Columns.** For i ∉ T:
- Σ_{l>i} b_l(1 − c_l)a_li = b_i(1 − c_i)²/2;
- Δ_3 = b∘(α_3 1_T + β_3 q);
- Δ_4 = b∘(α_4 1_T + (β_4 + γ_4 c)q).

**Closed forms** (session 28, quoted). On the simple stages U(c_i) + f(c_i)q_i = 0, with U a quartic depending on u only and f linear. b_1 is a function of u. In (P1), b∘q is spread over seven nodes.

**Count** (session 30's count, not re-derived). About 12 unknowns (u, a, c_6..c_10, Y_5, f, y) against about 20 equations, with the remaining a_ij entering linearly.

**Route.** Exact elimination in the order (u, f, c_6, c_7) → c_8 → (c_9, c_10).

For the other leaves no count is available. I give none rather than invent one.

### 3.6 Synthesis G: reading order and script order

**For a human reader**, highest value first:
1. Theorem 13A in session 17's form. Everything rests on it.
2. The chain 15A → 19A → 19B → 20A → 21A (rows M = 2).
3. The chain 24A → 26A → 27A → 31A → 31C → 32A. Sessions 31 and 32 are self-contained given the (α3) data.
4. 22A, 22C, 23.

Fang's Theorems 1, 2, 4 must be checked independently; three rows of the table depend on them.

**Scripts**, none run, in order of value:
- AF and AE: decide (P2).
- AG (session 31) and AH (below).
- AB, AC.
- I: the univariate T(u) of L-α.
- AD, N, P.
- The rest.

Scripts J, K, L check statements superseded by 13A.

### 3.7 Synthesis G: the overall picture

Under D(1), a 12-stage method of order 9 must have the minimal flag dim D_2..D_4 = 1, 2, 3, one dimension below every known 13-stage method. No concentrated shape survives, whether third-set-like, a two-pair shape, or Corollary 2's case.

The survivors are of two kinds:
- "Twin" shapes with τ on one node (L-P1, L-α, L-α3Z), rigid through level 5 and reduced, or reducible, to small exact eliminations.
- Shapes with W_4 = 0 and at least four zero weights (L-W4), and the small M = 1 leaves, where level 5 has not been analysed.

**[CONJECTURE]** L-P1 and generic L-α are empty; their counts are heavily overdetermined. Nothing here suggests an answer for L-W4.

## 4. Computations to run

**Script AH.** Purpose: check the three kernel facts used in Theorem 32A.

```python
import sympy as sp

t, x = sp.symbols('t x')
R = sp.Rational
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D

# (i) K reproduces evaluation at 0 on polynomials of degree <= 4
check('int K t^m = 0^m for m <= 4',
      all(sp.integrate(K*t**m, (t, 0, 1)) == (1 if m == 0 else 0) for m in range(5)))
check('K(0) = 25, K(1) = 5', K.subs(t, 0) == 25 and K.subs(t, 1) == 5)

# (ii) full reproducing kernel of P_4 on [0,1] from the Hilbert matrix
G = sp.Matrix(5, 5, lambda i, j: R(1, i + j + 1))
Gi = G.inv()
K4 = sum(Gi[i, j]*x**i*t**j for i in range(5) for j in range(5))
check('K4 reproduces: int K4(x,t) t^m dt = x^m',
      all(sp.expand(sp.integrate(K4*t**m, (t, 0, 1)) - x**m) == 0 for m in range(5)))
check('K4(0,t) = 630 D(t)', sp.expand(K4.subs(x, 0) - K) == 0)
check('K4(x,1) = 630 D(1-x)', sp.expand(K4.subs(t, 1) - 630*D.subs(t, 1 - x)) == 0)

# (iii) D(t) and D(1-t) are coprime
D1 = sp.expand(D.subs(t, 1 - t))
g = sp.gcd(sp.Poly(D, t), sp.Poly(D1, t))
res = sp.resultant(D, D1, t)
print('gcd =', g.as_expr(), '; resultant =', res)
check('gcd(D(t), D(1-t)) = 1', g.degree() == 0 and res != 0)

# (iv) the Legendre form behind (iii): t D(t) is proportional to L5 + L4 (shifted Legendre)
L4 = sp.expand(sp.legendre(4, 2*t - 1))
L5 = sp.expand(sp.legendre(5, 2*t - 1))
check('t D(t) = (L5 + L4)/252', sp.expand(t*D - (L5 + L4)/252) == 0)

print('ALL PASS' if all(ok) else 'SOME FAIL')
```

*Confirming outcome.* `ALL PASS`. Together with the hand argument of 3.1 this confirms Theorem 32A(b)–(e).

*Refuting or qualifying outcomes.*

| Failing line | Meaning |
|---|---|
| (i) or (ii) | κ_4 or Lemma 32.1 is misstated. Theorem 32A must be redone. |
| (iii) | A node x with D(x) = D(1 − x) = 0 would escape part (b). Part (a), hence T = {2, k}, and the cases x ∈ {0, 1}, hence (c) and the emptiness of (Zℓ), are unaffected. (Zt) would survive only at such a value of 2u. |
| (iv) only | The stated constant 1/252 is wrong. The proof is unaffected if (iii) passes. |

**Further test, for whoever holds the 13-stage tableaux** (no script, since the data are not available to me). Lemma 32.1 holds for every s. For each node group Γ of a known 13-stage set, compute the vectors of E_4 supported on Γ with Σ b_i v_i = 0 and verify that each lies in D_4. A failure refutes Lemma 32.1.


---

<!-- session 33, 2026-12-10 12:24, 8 min -->

## 1. STATE

**Headline.** Nothing was run. Theorem 32A (session 32) re-derives without error; one clause of its part (b) needed one more line, supplied in section 2. New this session: the node-group argument of 32A in general form (Theorem 33A), with consequences in two open leaves (33B, 33C). No leaf was closed. Item G stands as session 32 wrote it (its 3.3–3.7), with the final table below and the amendments in 3.4.

**New this session.**

- **Lemma 33.1 [PROOF, any s].** A vector of E_3 supported on stages sharing one node lies in D_3.
- **Theorem 33A [PROOF, given 13A, 8E, Lemma 32.1].** 12 stages, order 9, D(1). Let Γ be a set of stages sharing a node x, with D_4 ∩ ℝ^Γ = 0. Assume (h1): 1 ∉ Γ and D(x) ≠ 0; or (h2): 12 ∉ Γ, D_4 vanishes at stage 12, and D(1 − x) ≠ 0. Then N_4 restricted to Γ has rank |Γ|. If D_4 vanishes at stage 12, this holds for every such Γ and every x.
- **Proposition 33B [PROOF, given the quoted statements of sessions 4, 5, 31].** Leaf L-α, branch (S):
  - no three weighted stages share a node;
  - two weighted stages sharing a node x ≠ 0 have D(x) ≠ 0 and different Δ_2/b;
  - a simple weighted stage at a root of D carries Δ_2;
  - in (S1), b_1 ≠ 1/25.

  So sub-case (X1) of session 6 consists of disjoint extra pairs only.
- **Corollary 33C [PROOF, given 13C, 22A].** Rows M = 0 with m ≥ 2 (leaf L-W4): N_4 has full rank on every node group off T = supp τ. Every zero-weight stage off T other than stage 1 carries a row of 𝒩. If Δ_2 meets at least three node values, the weighted stages obey the same pair rules as in 33B.

**Final master table** (12 stages, order 9, D(1) unless said; m = number of node values on T).

| Row of Fang's table | Status | Rests on |
|---|---|---|
| M ≥ 3; M = 2, z ∉ {2,3}; M = 1, z ≥ 6; M = 0, z = 0 or ≥ 8 | excluded | Fang Thms 1, 2 (unchecked) |
| M = 2, z = 2, 3 | **empty: proof** | 15A, 19A, 19B, 20A, 21A; Fang Thm 2 |
| M = 0, z = 1, distinct weighted nodes | **empty: proof**, also without D(1) | Theorem D; determinant machine-checked |
| M = 0, z = 1, repeated node | open: L-α; branch (T) empty; (S) pruned by 33B | sessions 4–8, 31, 33B |
| M = 0, z = 2, W_3 = 0 | **empty: two proofs** | 12D, 13B |
| M = 0, z = 2, 3, W_3 ≠ 0 | open: m = 1 forced, L-α3Z | 22A |
| M = 0, z = 4..7, m = 1 | open: L-α3Z | 26A |
| M = 0, z = 4..7, m ≥ 2 | open: L-W4 (33C) | 14B, 22A |
| M = 1, z = 0 | (Zt), (Zℓ) **empty: proof**; (P2) empty by hand numerics, Script AF pending; open: L-P1 | 27A–32A; Fang Thm 4 |
| M = 1, z = 1 | open: m = 1 forced, L-α3Z | 20B, 22A |
| M = 1, z ≥ 2, m = 1 | open: L-α3Z | 26A |
| M = 1, m = 2 | **empty** except L-L2 (z = 2), L-K (z = 3, 4, 5) | 22C, 23 |
| M = 1, m ≥ 3 | z ≥ 2; z = 2 with 12 ∉ S **empty**; rest open: L-M1m3 | 20B |
| any row, Δ_1 ≠ 0 | open: L-F | 30F, 31D |

**Universal facts under D(1).**
- dim D_2, D_3, D_4 = 1, 2, 3 (two proofs).
- m = 1 forces shape (α3) and dim D_5 ≥ 5.
- m = 2 forces D_4 ⊂ ℝ^T with {2, 3, 4, 5} ⊂ T.
- m ≥ 3 forces {2, 3, 4} ⊂ T and 5 or 6 ∈ T.
- N_4 = 𝒩 ⊕ ℝκ_4 with dim 𝒩 = 3.

**Open leaves (eight).** L-P1, L-α, L-α3Z, L-W4, L-L2, L-K, L-M1m3 with D(1); L-F without. Their reduced systems are in session 32's 3.4. No leaf has produced a candidate method. No row with a surviving leaf is closed.

**Ledger.**
- External, unchecked: Fang's Theorems 1, 2, 4.
- Machine-checked: Lemma R only.
- Everything else: hand proofs, each re-derived by the following session of the same model.
- Sessions 18 and 25 lost their STATE; their theorems were rebuilt by sessions 19 and 26.
- No script has been run.

**Agenda.**
- R, A, B, C, D, E1: settled.
- D2: open (L-α).
- E2: in progress (L-P1, L-L2, L-K, L-M1m3, L-α3Z).
- E3: open (L-α3Z, L-W4).
- F: in progress.
- G: written.

**Where a further session or run should start.**
1. Run the scripts: AF/AE (decides (P2)), I (the univariate T(u) of L-α), AH, AG, AI (below).
2. Have Fang's Theorems 1, 2, 4 and Theorem 13A (session 17's form) read by someone else.
3. L-W4, level 5: decide whether Δ_2 is spread (𝒩 = span(c^kΔ_2)) or concentrated, then use 33C. Start with z = 4, T = Z = {2, 3, 4, 5}.
4. L-α3Z: identify the fourth row of N_4, then apply 33A.

```json
{"session": 33, "item": "E3+G",
 "verdict": "Session 32 re-derived (Lemma 32.1, 32.2, Theorem 32A a-e, input F3 rebuilt), no error; one missing line in 32A(b) (pair containing stage 1) supplied. New: Lemma 33.1 (a vector of E_3 on one node group is a defect) and Theorem 33A (node-group rank: with D(1) at 12 stages, N_4 restricted to a node group carrying no D_4 vector has full rank). Consequences: in L-alpha branch (S) no three weighted stages share a node, a double node is not a Radau root and its two stages have different Delta_2/b, b_1 != 1/25 in (S1); in rows M=0 with m>=2 the same rules hold off supp tau when Delta_2 is spread, and every zero-weight stage off supp tau carries N_4^0. No leaf closed. Final table: rows M=2 and Corollary 2's case empty under D(1), Fang's main case empty; eight open leaves. Nothing run; one test harness given.",
 "status": {"R": "settled", "A": "settled: empty under D(1)", "B": "settled: empty under D(1)", "C": "settled: empty under D(1)", "D": "settled: empty (proof; algebra checked)", "D2": "open: leaf L-alpha; branch (T) empty; branch (S) pruned by 33B", "E": "in progress: rows M=2 empty; row M=1 z=0 reduced to leaf (P1) pending Script AF; M=1 m=2 empty except (L2),(K); M=1 m>=3 reduced; M=0 m>=2 (L-W4) and (alpha3) with zero weights open", "F": "in progress: Proposition 30F, Corollary 31D", "G": "settled: synthesis of session 32 with the final table and amendments of session 33"},
 "next": "run scripts AF, I, AH, AG, AI; then L-W4 at level 5", "all_settled": false}
```

## 2. Check of the previous session

**[CHECKED] Lemma 32.1.** Let v ∈ E_4 be supported at node x, with interpretation p of degree ≤ 4. The order conditions of degree ≤ 8 give ∫p·t^m = b·(v∘c^m) = σx^m for m ≤ 4. So p = σK_4(x, ·), and p is determined by v. Hence v − p(c) ∈ D_4.

**[CHECKED] Kernel facts.**
- K_4(x, 1) = K_4(1 − x, 0) = K(1 − x), by the reflection t ↦ 1 − t.
- t·D(t) ∝ L_5 + L_4 and (1 − t)·D(1 − t) ∝ L_4 − L_5. A common root would be a common root of L_4 and L_5, which does not exist.
- D(0) ≠ 0 and D(1) ≠ 0.

**[CHECKED] Input (F3), rebuilt from n_5 = 2.** I cannot see session 31's proof, so I rebuilt this input.
- b∘1_T and b∘q are independent in N_5, and n_5 = 6 − dim D_5 + π_5 ≤ 2. So N_5 = span(b∘1_T, b∘q).
- Δ_2 and cΔ_2 lie in N_5, and q meets three nodes, so Δ_2 = α·b∘1_T.
- At the last stage k with c_k ≠ 1, D(1) gives Δ_{2,k} = b_k(1 − c_k)²/2 ≠ 0. So k ∈ T and a ≠ 1.
- (b∘1_T)A ∈ N_5, so it equals b∘(x·1_T + y·q).
- Let j* be the last off-T stage with node x* ≠ 1. Let S_a be the mass of column j* at node a and S_1 its mass at node 1. Then S_a + S_1 = b_{j*}(1 − x*) and a·S_a + S_1 = b_{j*}(1 − x*²)/2.
- Hence y·q_{j*} = (1 − x*)²/(2(1 − a)) ≠ 0. So y ≠ 0, and q_j = 0 for j > k.

This agrees with session 32.

**[CHECKED] Lemma 32.2.** b∘D_4 is 3-dimensional and vanishes at stage 12, κ_4(12) = 5b_12 ≠ 0, and n_4 = 4.

**[CHECKED] Theorem 32A(a).**
- V ⊂ E_4 ∩ ℝ^T, and σ = 0 on V, so V ⊂ D_4 ∩ ℝ^T = ℝ·1_T. Hence |T| ≤ 3.
- The three conditions Σ_T b_i q_i^j = 0 (degrees 2, 5, 8) with q_2 = 0 exclude |T| = 1 and |T| = 3.
- So T = {2, k}, b_k = −b_2, q_k = 0.
- Column k of (b∘1_T)A gives x = 0. Column 1 gives a_k1 = a. Column j gives a_kj = (y/b_k)b_j q_j.

**[CHECKED] Theorem 32A(c), (d), (e).** All follow as written.

**[CHECKED, with one line added] Theorem 32A(b).** The main argument (|Γ| ≥ 3 leaves v ≠ 0, σ = 0 from stages 1 and 12, then v ∈ D_4 ∩ ℝ^Γ = 0) is correct. The clause "two off-T stages with the same node have different q" was proved with v = e_i/b_i − e_i′/b_i′. For the pair {1, i} at node 0 that vector fails, since κ_4·v = −1/b_1 ≠ 0. The fix: q_1 = 0, so equal q means q_i = 0. Then Σ_Γ b q v = 0 is void, the single condition κ_4·v = 0 leaves a nonzero v ∈ ℝ^Γ, and the main argument applies. The clause is not used in (c)–(e).

**Remark.** 32A rests on (F1), which is session 31's Theorem 31A. Session 32 re-derived it; its proof is not visible to me.

No error found.

## 3. Work

### 3.1 The node-group argument in general

**Lemma 33.1 [PROOF; any s, order ≥ 9].** If v ∈ E_3 is supported on stages sharing one node x, then v ∈ D_3 and Σ b_i v_i = 0.

*Proof.* Let p (degree ≤ 3) be the interpretation of a representation of v, and σ = Σ b_i v_i. For m ≤ 5 the order conditions give ∫p·t^m = σx^m. So ∫p·r = σ·r(x) for every r of degree ≤ 5. Take r = (t − x)²p. Then ∫(t − x)²p² = 0, so p = 0 and σ = ∫p = 0. ∎

At level 4 this choice of r has degree 6, which is why Lemma 32.1 keeps the term σK_4.

**Standing facts** (12 stages, order 9, D(1)).
- c_12 = 1, dim D_4 = 3 (13A), π_4 = 0, n_4 = 4 (8E).
- κ_4 ∈ N_4 with κ_4(12) = 5b_12 ≠ 0, so N_4 = 𝒩 ⊕ ℝκ_4 with dim 𝒩 = 3.
- E_4 = Ann(N_4).

**Theorem 33A (node-group rank) [PROOF].** Let Γ be a set of stages sharing a node x, such that no nonzero member of D_4 is supported in Γ. Assume one of:

- (h1) 1 ∉ Γ and D(x) ≠ 0;
- (h2) 12 ∉ Γ, every member of D_4 vanishes at stage 12, and D(1 − x) ≠ 0.

Then E_4 ∩ ℝ^Γ = 0. Equivalently, the restriction N_4 → ℝ^Γ is onto. In particular:

- (i) |Γ| ≤ 4.
- (ii) If 1 ∉ Γ, then κ_4|_Γ = K(x)·b|_Γ, so |Γ| ≤ 1 + rank(𝒩|_Γ).
- (iii) If moreover Γ consists of zero-weight stages, then 𝒩|_Γ has rank |Γ|.

If every member of D_4 vanishes at stage 12, then (h1) or (h2) holds for every Γ.

*Proof.* Let v ∈ E_4 ∩ ℝ^Γ. By Lemma 32.1, v = σK_4(x, c) + w with w ∈ D_4.
- Under (h1), stage 1 gives 0 = σK_4(x, 0) + 0 = σK(x), since defects vanish at stage 1. So σ = 0.
- Under (h2), stage 12 gives 0 = σK_4(x, 1) = σK(1 − x). So σ = 0.

Then v ∈ D_4 ∩ ℝ^Γ = 0. The annihilator of N_4|_Γ in ℝ^Γ is E_4 ∩ ℝ^Γ, which gives the rank statement.

For the last sentence, stages 1 and 12 never share a node.
- If x = 0, then 12 ∉ Γ and D(1) ≠ 0, so (h2) holds.
- If x = 1, then 1 ∉ Γ and D(1) ≠ 0, so (h1) holds.
- Otherwise 1, 12 ∉ Γ, and D(x), D(1 − x) are not both zero. ∎

**Where 12 stages is used.** Only in the description of N_4 (dim 𝒩 = 3). The statement E_4 ∩ ℝ^Γ = 0 holds for any s with c_s = 1, so it can be tested on the 13-stage sets (Script AI).

**What the theorem is.** It is a general form of the pair lemma 13.2. When at least five node values lie off Γ and off the support of D_4, the conclusion E_4 ∩ ℝ^Γ = 0 is elementary, since a quartic vanishing at five points is zero. Lemma 32.1 covers the remaining cases. The content is the dual statement: the explicit rows of N_4 must separate the stages of every node group.

### 3.2 Leaf L-α, branch (S)

**Setting.** M = 0, b_2 = 0 only, c_4 = c_5 = 2u, D(1), Δ_2 spread. Quoted facts:

- (Q1) D_4 = span(e_2, q, cq), q_2 = 0, and q ≠ 0 on at least three node values (session 4; branch (T) is empty by session 31).
- (Q2) On stages 2..12, Ann(D_4) = span(b c^m, m ≤ 4) ⊕ span(Δ_2, cΔ_2, c²Δ_2), of dimension 8 (Theorem 5B).
- (Q3) a_{12,2} = 0 (Theorem 5B).

**Proposition 33B [PROOF, given (Q1)–(Q3)].** Put ω_i = Δ_{2,i}/b_i.

- (a) N_4 = ℝκ_4 ⊕ span(Δ_2, cΔ_2, c²Δ_2).
- (b) No three weighted stages share a node.
- (c) If two weighted stages i ≠ i′ share a node x ≠ 0, then D(x) ≠ 0 and ω_i ≠ ω_i′. For the twin: D(2u) ≠ 0 and ω_4 ≠ ω_5.
- (d) A weighted stage i ≠ 1 that is alone at its node, with D(c_i) = 0, has Δ_{2,i} ≠ 0.
- (e) If stage 1 is alone at node 0, then (25b_1 − 1, Δ_{2,1}) ≠ (0, 0). In sub-branch (S1), where Δ_{2,1} = 0, b_1 ≠ 1/25.
- (f) If a stage i ≥ 3 has node 0, then (25b_1 − 1)Δ_{2,i} ≠ 25b_iΔ_{2,1}.

*Proof.*
(a) By (Q2) the three rows c^kΔ_2 are independent. They lie in N_4 and vanish at stage 12; κ_4 does not vanish there. n_4 = 4.

Hypotheses of 33A. Let Γ be a set of weighted stages at one node. A member α·e_2 + (β + γc)q of D_4 supported in Γ has α = 0 at stage 2. Then β + γc vanishes at two node values where q ≠ 0, so it is zero. By (Q3), q_12 = 0, so D_4 vanishes at stage 12. Theorem 33A applies to every such Γ.

On Γ the rows c^kΔ_2 are proportional to Δ_2|_Γ. So N_4|_Γ = span(κ_4|_Γ, Δ_2|_Γ) must have rank |Γ|.
- (b) Rank ≤ 2.
- (c) For 1 ∉ Γ = {i, i′} the two rows are K(x)(b_i, b_i′) and (Δ_{2,i}, Δ_{2,i′}).
- (d) Γ = {i}: the row (K(c_i)b_i, Δ_{2,i}) is nonzero.
- (e) Γ = {1}: κ_4(1) = 25b_1 − 1.
- (f) Γ = {1, i}: the 2 × 2 determinant. ∎

**Consistency.** D(2u) ≠ 0 in (S) is session 8's Corollary 8G, obtained there by a different route. Session 6's Corollary 6B gives b_1 = (∫U − 1)/U(0) in (S1). So (e) is the new node condition 25(∫U − 1) ≠ U(0) on u, to be added to Script I's candidate list.

**Effect on the exceptional sub-case (X1).** A "further node coincidence among the weighted stages" can only be a set of disjoint pairs, none at a root of D, each with two different values of ω. Triple nodes are excluded, and so are pairs with equal ω.

**Branch (C) [PROOF, weaker].** There Δ_2 sits on one node value λ and N_4 = span(κ_4, b∘q, b∘cq, Δ_2). These four rows are independent, because (β + γc)·b∘q cannot be supported on one node. Under (h1), a weighted node group off λ has at most two stages, with different q. A group at λ has at most three. I have no statement at roots of D, because q_12 = 0 is not known in (C).

### 3.3 Leaf L-W4 (M = 0, m ≥ 2)

**Corollary 33C [PROOF, given Lemma 13C for m ≥ 3 and Theorem 22A for m = 2].** Here D_4 ⊂ ℝ^T and T ⊂ Z, so D_4 vanishes on every weighted stage, in particular at stage 12, and b∘D_4 = 0. Let Γ be a set of stages off T sharing a node. Then:

- (a) N_4|_Γ has rank |Γ|. So at most four stages off T share a node.
- (b) Every zero-weight stage off T other than stage 1 carries some row of 𝒩. Zero-weight stages off T at one node (stage 1 excluded) number at most three, and 𝒩 separates them.
- (c) If two weighted stages i, i′ ≠ 1 share a node x and ρ_i/b_i = ρ_i′/b_i′ for every ρ ∈ 𝒩, this is a contradiction. If D(x) = 0, then 𝒩|_{i,i′} must have rank 2.
- (d) If Δ_2 meets at least three node values, then 𝒩 = span(Δ_2, cΔ_2, c²Δ_2) and conclusions (b)–(f) of 33B hold verbatim for the weighted stages. Moreover every zero-weight stage off T (other than stage 1) is alone at its node among the off-T stages, or shares it with exactly one weighted stage; and it has Δ_2 ≠ 0.

*Proof.* D_4 ∩ ℝ^Γ = 0 because Γ ∩ T = ∅. Theorem 33A applies to every Γ. (b) is (iii) with κ_4 = 0 on Z∖{1}. (c): the vector e_i/b_i − e_i′/b_i′ would be killed by N_4. (d): on Γ the rows of 𝒩 are multiples of Δ_2|_Γ, so rank(N_4|_Γ) ≤ 2, and ≤ 1 on zero-weight stages. ∎

**Reading.** The 13-stage families with z = 3 or 4 have a spread Δ_2 and one double weighted node (c_9 = c_10), with Δ_3, Δ_4 split in the same proportion as Δ_2. By (d), a 12-stage analogue may keep that double node only if the two stages have different Δ_2/b and the node is not a root of D. Script AI prints the corresponding quantities for the 13-stage sets.

### 3.4 Synthesis G: amendments to session 32's text

Session 32's sections 3.3–3.7 stand. Four additions:

1. **Leaf L-α.** Add the constraints of 33B to the branch (S) data: pairs only; D ≠ 0 at double nodes; ω distinct on each pair; b_1 ≠ 1/25 in (S1).

2. **Leaf L-W4, a minimal ansatz with a raw count [count only, not a proof].** Take z = 4, T = Z = {2, 3, 4, 5} with nodes c_2, c_3, c_4 distinct, b_1 ≠ 0, weighted stages 1, 6, …, 12, c_12 = 1.
   - Unknowns: 10 nodes, 8 weights, 55 entries a_ij with j ≥ 2. Total 73.
   - Structural equations of level ≤ 4:

     | Equations | Number |
     |---|---|
     | quadrature | 9 |
     | stage order 2–4 on rows 6–12 | 21 |
     | rows 6–12 annihilate τ and cτ | 14 |
     | D(1), net of one dependency | 10 |
     | Aτ and d_3 in span(τ, cτ) on T | 4 |
     | τ², A(cτ), d_4 in span(τ, cτ, c²τ) on T | 3 |
     | Total | 61 |

   - This leaves about 12 parameters. All order conditions through order 5 then hold. The conditions of orders 6–9 remain (469 trees, heavily dependent). I cannot count their rank by hand.
   - The count shows only that level ≤ 4 does not exhaust the freedom. The decisive step is a level-5 statement (the analogue of 13A: is dim D_5 ≤ 5, and which of Δ_2, Δ_3, Δ_2A span 𝒩).

3. **Reading order.** Add 32.1 → 33A after the chain ending in 32A. It is short and self-contained.

4. **Overall picture, unchanged.** Under D(1), every concentrated shape is excluded and every survivor has the minimal flag 1, 2, 3. The twin leaves (L-P1, L-α) are reduced to explicit eliminations, which Scripts AF and I begin. L-W4 is the leaf that inherits the structure of the known 13-stage families and is the least analysed. **[CONJECTURE]** L-P1 and generic L-α are empty. I have no evidence either way for L-W4.

## 4. Computations to run

**Script AI.** Purpose: test Lemma 32.1, Lemma 33.1 and the conclusion of Theorem 33A on any tableau of order ≥ 9, in particular the known 13-stage sets. Run it as `python ai.py tableau.json` (or `.npz`), where the file holds the keys "A", "b", "c". Without an argument it runs a self-test of the code path on the classical RK4 method at level 1; that self-test is vacuous as mathematics.

```python
import sys, json
import numpy as np
from numpy.polynomial import polynomial as P

TOL = 1e-8

def load(path):
    if path.endswith('.npz'):
        d = np.load(path)
    else:
        with open(path) as f:
            d = json.load(f)
    return np.array(d['A'], float), np.array(d['b'], float), np.array(d['c'], float)

def rk4():
    A = np.zeros((4, 4)); A[1, 0] = 0.5; A[2, 1] = 0.5; A[3, 2] = 1.0
    return A, np.array([1.0, 2.0, 2.0, 1.0]) / 6.0, np.array([0.0, 0.5, 0.5, 1.0])

def expressions(A, j):
    # spanning set of E_j: pairs (stage vector, coefficients of the interpretation)
    s = A.shape[0]
    G = {0: [(np.ones(s), np.array([1.0]))]}
    for d in range(1, j + 1):
        L = [(A @ v, P.polyint(p)) for v, p in G[d - 1]]
        for i in range(1, d // 2 + 1):
            L += [(v1 * v2, P.polymul(p1, p2)) for v1, p1 in G[i] for v2, p2 in G[d - i]]
        G[d] = L
    return [e for d in range(j + 1) for e in G[d]]

def rowspace(M):
    if M.shape[0] == 0:
        return np.zeros((0, M.shape[1]))
    u, sv, vt = np.linalg.svd(M, full_matrices=False)
    r = int((sv > TOL * max(sv[0], 1e-300)).sum())
    return vt[:r]

def left_null(M):
    # orthonormal rows y with y M = 0
    n = M.shape[0]
    if M.shape[1] == 0:
        return np.eye(n)
    u, sv, vt = np.linalg.svd(M, full_matrices=True)
    r = int((sv > TOL * max(sv[0], 1e-300)).sum()) if sv.size else 0
    return u[:, r:].T

def spaces(A, j):
    ex = expressions(A, j)
    V = np.array([v for v, p in ex])
    C = np.zeros((len(ex), j + 1))
    for k, (v, p) in enumerate(ex):
        C[k, :len(p)] = p
    return rowspace(V), rowspace(left_null(C) @ V)

def kernel(j, x, c):
    H = np.array([[1.0 / (i + k + 1) for k in range(j + 1)] for i in range(j + 1)])
    Gi = np.linalg.inv(H)
    return sum(Gi[i, k] * x**i * c**k for i in range(j + 1) for k in range(j + 1))

def dist(w, D):
    return float(np.linalg.norm(w - (w @ D.T) @ D)) if len(D) else float(np.linalg.norm(w))

def test(A, b, c, j, top):
    s = len(c)
    E, D = spaces(A, j)
    print('level %d: dim E = %d, dim D = %d, n = %d' % (j, len(E), len(D), s - len(E)))
    groups = []
    for i in np.argsort(c):
        if groups and abs(c[i] - c[groups[-1][0]]) < 1e-9:
            groups[-1].append(int(i))
        else:
            groups.append([int(i)])
    worst = 0.0
    for g in groups:
        comp = [i for i in range(s) if i not in g]
        Y = left_null(E[:, comp])
        x = c[g[0]]
        print('  node %.12f stages %s: dim(E cap R^Gamma) = %d, dim(D cap R^Gamma) = %d'
              % (x, [i + 1 for i in sorted(g)], len(Y), len(left_null(D[:, comp])) if len(D) else 0))
        for y in Y:
            v = y @ E
            sig = float(b @ v)
            if top:      # Lemma 32.1: v - sigma K_j(x, c) is a defect
                res = dist(v - sig * kernel(j, x, c), D)
            else:        # Lemma 33.1: v is a defect and sigma = 0
                res = max(dist(v, D), abs(sig))
            worst = max(worst, res)
            print('    sigma = %+.3e, v(1) = %+.3e, v(s) = %+.3e, residual = %.3e'
                  % (sig, v[0], v[-1], res))
    return worst

if __name__ == '__main__':
    if len(sys.argv) > 1:
        A, b, c = load(sys.argv[1])
        w = max(test(A, b, c, 4, True), test(A, b, c, 3, False))
    else:
        A, b, c = rk4()
        print('self-test on RK4 (level 1 only; vacuous as mathematics)')
        w = test(A, b, c, 1, True)
    print('worst residual: %.3e' % w)
    print('PASS' if w < 1e-6 else 'FAIL')
```

*What it computes.* For each node group Γ it finds the vectors of E_4 (and E_3) supported in Γ. For each such v it prints σ = Σ b_i v_i and the distance from v − σK_4(x, c) to D_4 (at level 3: the distance from v to D_3, and |σ|).

*Confirming outcome.* `PASS` on every 13-stage set.

*Refuting outcome.* A residual well above 1e-6 at a group where the printed dimensions are stable under a change of `TOL`. That refutes Lemma 32.1 (level 4) or Lemma 33.1 (level 3), and with them Theorems 32A and 33A.

*What else to read off.* Whether any known 13-stage set has a node group with dim(E cap R^Gamma) > 0. For a group with 1 ∉ Γ and D(x) ≠ 0, Theorem 33A predicts that this dimension equals dim(D cap R^Gamma). A larger value at such a group would refute 33A.

**Pending scripts, in order of value** (none run):
- AF and AE: decide (P2).
- I: the univariate T(u) of L-α; then test each root against 33B(e).
- AH: the kernel facts behind 32A and 33A.
- AG, AI.
- AB, AC, AD, N, P.
- The rest; J, K, L check statements superseded by 13A.
