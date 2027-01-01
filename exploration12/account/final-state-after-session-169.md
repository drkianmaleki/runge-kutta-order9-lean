# STATE after session 169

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
