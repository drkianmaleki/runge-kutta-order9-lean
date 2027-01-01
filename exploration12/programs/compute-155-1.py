# Proposed by claude-fable-5-2 in session 155 of fable_math_run.py, 2026-12-27 21:58.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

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
