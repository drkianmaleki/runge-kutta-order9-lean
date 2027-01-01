# Proposed by claude-fable-5-2 in session 163 of fable_math_run.py, 2026-12-27 23:48.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, numpy as np, mpmath as mp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, a, b, s, g_, d_ = sp.symbols('t a b s g d')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dt = sp.expand(D.subs(t, 1 - t))
C = sp.expand((t - R(1, 2))*(t**2 - t + R(1, 7)))
N = sp.expand(D + R(20, 9)*C)
m = N - s*C
# ---------- Part A: identities ----------
rep("A1 D(1-t) = D + (4/9)C; N = t^4 - (5/3)t^2 + (20/21)t - 5/42",
    sp.expand(Dt - D - R(4, 9)*C) == 0 and sp.expand(N - (t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42))) == 0)
e1f = (2*a - 3*g_)*(3*d_ - 2*a) - a**2/2
e2f = (3*d_ - 2*b - 1)*(1 + 2*b - 3*g_) - (1 - b)**2/2
E1p = 3*a**2 - 4*(g_ + d_)*a + 6*g_*d_
E2p = 1 + 2*b + 3*b**2 - 2*(g_ + d_) - 4*(g_ + d_)*b + 6*g_*d_
rep("A2 e1 = -(3/2)(E1) and e2 = -(3/2)(E2)",
    sp.expand(e1f + R(3, 2)*E1p) == 0 and sp.expand(e2f + R(3, 2)*E2p) == 0)
tab = {R(16, 9): [.0571, .2768, .5836, .8602], R(2): [.1175, .3574, .6426, .8825],
       R(20, 9): [.1398, .4164, .7232, .9429], R(7, 3): [.1456, .4339, .7539, 1.0],
       R(5, 3): [0.0, .2461, .5662, .8544]}
good = True
for sv, want in tab.items():
    got = sorted(float(sp.re(r)) for r in sp.Poly(m.subs(s, sv), t).nroots(n=20))
    good = good and max(abs(x - y) for x, y in zip(got, want)) < 1.01e-4
rep("A3 root table of 3.1 (five levels, four digits)", good)
# ---------- Part B: grid tests of 163.1, 163A (cases 5, 6), 163.3 ----------
e1n = lambda g, d, x: (2*x - 3*g)*(3*d - 2*x) - x*x/2
e2n = lambda g, d, y: (3*d - 2*y - 1)*(1 + 2*y - 3*g) - (1 - y)**2/2
Nc = np.array([float(v) for v in sp.Poly(N, t).all_coeffs()])
Cc = np.array([0.0] + [float(v) for v in sp.Poly(C, t).all_coeffs()])
zeta = sorted(float(sp.re(r)) for r in sp.Poly(Dt, t).nroots(n=20))
slots = case5 = case6 = True; mx1, mn2, at1, at2 = -1e9, 1e9, None, None
for th in np.linspace(-1.5, 1.5, 3000):
    sv = 16/9 + np.tan(th)
    rts = np.roots(Nc - sv*Cc)
    if np.max(np.abs(rts.imag)) > 1e-7: slots = False; continue
    r = np.sort(rts.real)
    inner = [x for x in r if zeta[0] < x < zeta[3]]
    if len(inner) != 3 or any(sum(zeta[i] < x < zeta[i + 1] for x in inner) != 1 for i in range(3)): slots = False
    if r[2] >= 2*r[1] and 2*r[2] >= 1 + r[1]: case5 = False
    f = e1n if sv > 16/9 else e2n            # s > 16/9 is level c < 1
    if min(f(r[0], r[3], r[1]), f(r[0], r[3], r[2])) <= 0: case6 = False
    v1, v2 = e1n(r[0], r[2], r[3]), e2n(r[0], r[2], r[1])     # L_II: (gamma, b, delta, a) sorted
    if v1 > mx1: mx1, at1 = v1, sv
    if v2 < mn2: mn2, at2 = v2, sv
rep("B0 163.1: four real roots, one in each gap of D(1-t) (grid)", slots)
rep("B1 163A case 5: (iii) or (iv) fails for T = {rho2, rho3} (grid)", case5)
rep("B2 163A case 6: e1 > 0 (c < 1) resp. e2 > 0 (c > 1) for T = {rho1, rho4} (grid)", case6)
rep("B3 163.3: e1 < 0 and e2 > 0 on L_II (grid)", mx1 < 0 and mn2 > 0,
    "max e1 = %.5f at s = %.4f; min e2 = %.5f at s = %.4f" % (mx1, at1, mn2, at2))
# ---------- Part C: exact decision of (E0), (E1), (E2) ----------
Na, Ca, Nb, Cb = N.subs(t, a), C.subs(t, a), N.subs(t, b), C.subs(t, b)
rep("C0 gcd(N, C) = 1", sp.gcd(sp.Poly(N, t), sp.Poly(C, t)).degree() == 0)
K = sp.expand(sp.cancel((Ca*Nb - Na*Cb)/(b - a)))
sa = Na/Ca; e1s = sa - a - b; e2s = (R(3, 2)*sa - R(5, 3)) - e1s*(a + b) - a*b
H1 = sp.expand(sp.numer(sp.together(3*a**2 - 4*e1s*a + 6*e2s)))
H2 = sp.expand(sp.numer(sp.together(1 + 2*b + 3*b**2 - 2*e1s - 4*e1s*b + 6*e2s)))
R1 = sp.Poly(sp.resultant(K, H1, b), a); R2 = sp.Poly(sp.resultant(K, H2, b), a)
R3 = sp.Poly(sp.resultant(H1, H2, b), a)
indep = not (R1.is_zero or R2.is_zero or R3.is_zero)
rep("C1 the three resultants are nonzero polynomials", indep, "degrees %s %s %s" % (R1.degree(), R2.degree(), R3.degree()))
excl = sp.Poly(a*(a - 1)*Ca*D.subs(t, a), a)
adm = lambda F: [f for f, k in F.factor_list()[1] if not excl.rem(f).is_zero]
G = sp.gcd(sp.gcd(R1, R2), R3) if indep else sp.Poly(0, a)
rest = adm(G) if indep else []
exact = indep and len(rest) == 0
mp.mp.dps = 50
def config(a0):      # roots of m at s = N(a0)/C(a0); labelling of a0 and of each possible b
    s0 = mp.mpf(sp.N(Na.subs(a, a0)/Ca.subs(a, a0), 50))
    co = [mp.mpf(sp.N(v, 50)) - s0*mp.mpf(sp.N(w, 50)) for v, w in zip(sp.Poly(N, t).all_coeffs(), [0] + sp.Poly(C, t).all_coeffs())]
    rr = sorted(mp.polyroots(co, maxsteps=500, extraprec=200), key=lambda z: mp.re(z))
    allreal = max(abs(mp.im(z)) for z in rr) < mp.mpf(10)**-30
    rr = [mp.re(z) for z in rr]; ia = min(range(4), key=lambda i: abs(rr[i] - a0))
    out = []
    for ib in range(4):
        if ib == ia: continue
        T = [rr[i] for i in range(4) if i not in (ia, ib)]
        out.append((ia + 1, ib + 1, e1n(T[0], T[1], rr[ia]), e2n(T[0], T[1], rr[ib])))
    return allreal, out
cands = []
for f in rest:
    for a0 in set(f.real_roots()):
        allreal, out = config(mp.mpf(sp.N(a0, 50)))
        for (pa, pb, v1, v2) in out:
            if abs(v1) < mp.mpf(10)**-30 and abs(v2) < mp.mpf(10)**-30: cands.append((sp.N(a0, 20), pa, pb))
rep("C2 no common solution of (E0), (E1), (E2)", indep and not cands,
    "gcd without admissible factor (exact)" if exact else "admissible gcd factors of degrees %s; candidates %s" % ([f.degree() for f in rest], cands))
# ---------- Part D: every real solution of (E0)+(E1), with its labelling ----------
inter = []; cnt = 0
if indep:
    for f in adm(R1):
        for a0 in set(f.real_roots()):
            allreal, out = config(mp.mpf(sp.N(a0, 50)))
            for (pa, pb, v1, v2) in out:
                if abs(v1) < mp.mpf(10)**-30:
                    cnt += 1
                    print("   (E1)-solution: a = %s, positions (a, b) = (%d, %d), e2 = %s, all roots real: %s"
                          % (mp.nstr(mp.mpf(sp.N(a0, 50)), 15), pa, pb, mp.nstr(v2, 12), allreal), flush=True)
                    if (pa, pb) in [(4, 2), (3, 1)]: inter.append((pa, pb))
rep("D1 no real solution of (E0)+(E1) is interlaced (L_II = (4,2), L_I = (3,1)), as 163.3 predicts",
    indep and not inter, "%d real solutions listed" % cnt)
if exact:
    print("VERDICT: EXACT: (E0), (E1), (E2) have no common solution, real or complex, with a not in {0, 1}, "
          "C(a) != 0, D(a) != 0: leaf (R-I) with 12 not in T and frame A are empty on the U-side.")
elif indep and not cands:
    print("VERDICT: NUMBERS (50 digits): the gcd has an admissible factor, but at its real roots no b satisfies "
          "(E1) and (E2) together. Not an exact certificate.")
else:
    print("VERDICT: NOT DECIDED or CANDIDATE: see C1, C2.")
print("NOT tested: the hand proofs of 163.1, 163A (B0-B2 are grid tests), and the frames of (R-I) and frame A.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
