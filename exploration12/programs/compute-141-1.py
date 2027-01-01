# Proposed by claude-fable-5-2 in session 141 of fable_math_run.py, 2026-12-17 11:31.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, itertools, time
T0 = time.time(); ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + "  [%.0fs]" % (time.time() - T0), flush=True)
R = sp.Rational
s, t, p, q, w, y = sp.symbols('s t p q w y')
k2, k1, k0, nn, al, be = sp.symbols('k2 k1 k0 nn al be')
b10, bk, b11, gam, R10, Rk, a = sp.symbols('b10 bk b11 gam R10 Rk a')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Dt = lambda z: D(1 - z)
J = lambda z: z**3 - R(12, 7)*z**2 + R(6, 7)*z - R(4, 35)
# ---------------- Part A
G2 = lambda z: (1 - z)**2/2
G3 = lambda z: (1 - z)**2*(2 + z)/3
r10 = sp.solve(b11*(gam - 1)*R10 + b10*G2(y), R10)[0]
be3 = (b11*(gam**2 - 1)*r10 + b10*G3(y))/r10
sol = sp.solve([b11*(gam - 1)*Rk + b10*(y - 1)*a + bk*G2(w),
                b11*(gam**2 - 1)*Rk + b10*(y**2 - 1)*a + bk*G3(w) - be3*Rk], [Rk, a], dict=True)[0]
out("A1 (141.1) a_{10,u3} = b_u3 (1-w)^2 (y-w) / (b_10 (1-y)^2)",
    sp.simplify(sol[a] - bk*(1 - w)**2*(y - w)/(b10*(1 - y)**2)) == 0)
Piy = y*(y - p)*(y - q)*(y - w); Piw = w*(w - p)*(w - q)*(w - y)
ratio = D(y)*(y - 1)*Piy/(D(w)*(w - 1)*Piw)
out("A2 (141.2) a_{10,u3} w(w-p)(w-q) = -y(y-p)(y-q)(y-w)(1-w)D(y)/((1-y)D(w)) with the weights of 140.2",
    sp.cancel(ratio*(1 - w)**2*(y - w)/(1 - y)**2*w*(w - p)*(w - q) + Piy*(1 - w)*D(y)/((1 - y)*D(w))) == 0)
# ---------------- Part B: the eight equations
Qf = lambda z: k2*z**2 + k1*z + k0
Z0 = lambda z: sp.integrate(sp.expand(s*Qf(s)), (s, 0, z))
Z1 = lambda z: sp.integrate(sp.expand(s**2*Qf(s)), (s, 0, z))
Z2 = lambda z: sp.integrate(sp.expand(s*(s - p)*(s - q)*Qf(s)), (s, 0, z))
E = [Z0(p), Z1(p) + nn*p*D(p), p*Z0(q) - Z1(q) - nn*q*D(q),
     Qf(y)*(1 - y)**2*D(w) - Qf(w)*(1 - w)*(1 + 2*w - 3*y)*D(y)]
E += [Z2(z) + al*z*D(z) + be*z*J(z) for z in (p, q, w)]
E += [(1 - y)*D(w)*(Z2(y) + al*y*D(y) + be*y*J(y)) + Piy*(1 - w)*D(y)*Qf(w)]
gp = (p, q, w, y); unk5 = (k2, k1, k0, al, be); unk6 = (k2, k1, k0, nn, al, be)
prow = lambda e: [sp.Poly(sp.expand(158760*sp.diff(e, u)), *gp) for u in unk5]
def pdet(M):
    if len(M) == 1:
        return M[0][0]
    tot = sp.Poly(0, *gp)
    for j, e in enumerate(M[0]):
        if not e.is_zero:
            sub = pdet([r[:j] + r[j + 1:] for r in M[1:]])
            tot = tot + (e*sub if j % 2 == 0 else -(e*sub))
    return tot
def strip(F, facs):
    F = F.clear_denoms(convert=True)[1]
    for fc in facs:
        fc = sp.Poly(fc, *F.gens)
        while not F.is_zero:
            qq, rr = F.div(fc)
            if not rr.is_zero:
                break
            F = qq
    return F
triv = [p, q, w, y, p - q, p - w, q - w, p - y, q - y, w - y, w - 1, y - 1]
DI = strip(pdet([prow(E[i]) for i in (0, 3, 4, 5, 6)]), triv)
print("    Delta_I built   [%.0fs]" % (time.time() - T0), flush=True)
DII = strip(pdet([prow(E[i]) for i in (0, 4, 5, 6, 7)]), triv)
out("B1 Delta_I and Delta_II are nonzero polynomials", not DI.is_zero and not DII.is_zero)
print("    degrees in (p,q,w,y):", DI.degree_list(), DII.degree_list(), flush=True)
# ---------------- the class of p and the norm over the six orderings
Nst = sp.cancel((D(s)*Dt(t) - Dt(s)*D(t))/(s - t))
Ni = sp.Poly(Nst, s, t).clear_denoms(convert=True)[1].as_expr()
NN = lambda u_, v_: sp.expand(Ni.subs({s: u_, t: v_}, simultaneous=True))
KQe = NN(q, p)
c3, c2, c1 = [sp.Poly(KQe, q).nth(j) for j in (3, 2, 1)]
KWe = sp.expand(c3*(w**2 + w*q + q**2) + c2*(w + q) + c1)
def red(F, main):
    gens = (q, w, p) if main == q else (w, q, p)
    return strip(sp.Poly(F.as_expr(), *gens).prem(sp.Poly(KQe if main == q else KWe, *gens)), [c3])
def norm(F):
    Fy = sp.Poly(F.as_expr(), y); d = Fy.degree(); num = -c2 - c3*(q + w)
    F1 = sp.Poly(sum(cf*num**j*c3**(d - j) for (j,), cf in Fy.terms()), q, w, p)
    F3 = red(red(red(F1, q), w), q)
    Fw = sp.Poly(F3.as_expr(), w); P2 = lambda e: sp.Poly(e, q, p)
    a_, b_ = P2(Fw.nth(1)), P2(Fw.nth(0))
    G = P2(c3)*b_**2 - P2(c3*q + c2)*a_*b_ + P2(c3*q**2 + c2*q + c1)*a_**2
    E_ = sp.Poly(sp.resultant(red(G, q).as_expr(), KQe, q), p)
    return E_ if E_.is_zero else strip(E_, [c3]).primitive()[1]
t2 = sp.Poly(NN(2, p), p); ok = True
for v_ in (w, y):
    n_ = norm(sp.Poly(v_ - 2, *gp))
    ok = ok and n_.degree() == 2*t2.degree() and n_.rem(t2**2).is_zero
out("B0 self-test of the norm routine: norm(w-2), norm(y-2) are constant multiples of N(2,p)^2", ok)
N1 = norm(DI); print("    eliminant of Delta_I: degree", N1.degree(), " [%.0fs]" % (time.time() - T0), flush=True)
N2 = norm(DII); print("    eliminant of Delta_II: degree", N2.degree(), " [%.0fs]" % (time.time() - T0), flush=True)
out("B2 both eliminants are nonzero (if FAIL: a determinant vanishes on the twin curve; use other minors)",
    not N1.is_zero and not N2.is_zero)
g = sp.Poly(sp.gcd(N1, N2), p)
for big in [p, p - 1, 126*D(p), c3, NN(0, p), NN(1, p)]:
    for ff, _ in sp.factor_list(sp.expand(big), p)[1]:
        ff = sp.Poly(ff, p)
        while g.degree() > 0:
            qq, rr = g.div(ff)
            if not rr.is_zero:
                break
            g = qq
print("    gcd after removing excluded factors: degree", g.degree(), flush=True)
surv, exact = [], g.degree() <= 0
if not exact:
    print("    its factors:", [(sp.Poly(ff, p).degree(), m_) for ff, m_ in sp.factor_list(g.as_expr(), p)[1]], flush=True)
    mp.mp.dps = 60; tiny = mp.mpf(10)**(-30)
    M8 = sp.lambdify(gp, [[sp.expand(sp.diff(e, u)) for u in unk6] for e in E], 'mpmath')
    kc = [sp.lambdify(p, cf, 'mpmath') for cf in sp.Poly(KQe, q).all_coeffs()]
    for rt in sorted(set(g.real_roots())):
        P = mp.mpf(str(sp.N(rt, 70)))
        cls = mp.polyroots([fn(P) for fn in kc], maxsteps=500, extraprec=400)
        if max(abs(mp.im(z)) for z in cls) > tiny:
            print("    p = %s: class not real, skipped" % mp.nstr(P, 15), flush=True); continue
        cls = [mp.re(z) for z in cls]; pts = [P] + cls + [mp.mpf(0), mp.mpf(1)]
        if min(abs(u_ - v_) for u_, v_ in itertools.combinations(pts, 2)) < tiny:
            print("    p = %s: nodes not distinct, skipped" % mp.nstr(P, 15), flush=True); continue
        for Qn, Wn, Yn in itertools.permutations(cls):
            rows = [[v_/max([abs(u_) for u_ in row] + [tiny**2]) for v_ in row] for row in M8(P, Qn, Wn, Yn)]
            S_ = mp.svd_r(mp.matrix(rows), compute_uv=False)
            smin = min(abs(S_[i]) for i in range(6))
            print("    (p,q,w,y) = (%s, %s, %s, %s): smallest singular value of M_8 = %s" % (
                mp.nstr(P, 12), mp.nstr(Qn, 12), mp.nstr(Wn, 12), mp.nstr(Yn, 12), mp.nstr(smin, 5)), flush=True)
            if smin < mp.mpf(10)**(-25):
                surv.append((P, Qn, Wn, Yn, D(P)/(D(P) - Dt(P))))
for sv in surv:
    print("    SURVIVOR (p,q,w,y,lam):", [mp.nstr(z, 30) for z in sv], flush=True)
out("C1 no ordered twin quadruple (p,q,w,y) admits a solution of E1-E8: residual (I5) is empty, given 141A",
    len(surv) == 0)
print("VERDICT: Part A exact. Part B: " + ("EXACT (the eliminants of Delta_I and Delta_II are coprime after "
      "removing the excluded factors p, p-1, D(p), c3, N(0,p), N(1,p))." if exact else
      "exact elimination and exact real-root isolation, then a 60-digit rank test of the full 8x6 system, "
      "all 6 orderings at each real root.") + " Covers b_1 != 0 and b_1 = 0 (lam = 1) and all patterns (r,t). "
      "Not tested: the frame (I5) (139.2) and Lemmas 140.1-140.4, 141.1, 141.2 beyond A1, A2.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
