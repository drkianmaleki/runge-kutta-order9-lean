# Proposed by claude-fable-5-2 in session 160 of fable_math_run.py, 2026-12-27 23:14.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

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
