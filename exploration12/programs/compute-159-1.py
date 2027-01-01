# Proposed by claude-fable-5-2 in session 159 of fable_math_run.py, 2026-12-27 23:01.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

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
