# Proposed by claude-fable-5-2 in session 140 of fable_math_run.py, 2026-12-17 11:20.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, itertools, time
T0 = time.time(); ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + "  [%.0fs]" % (time.time() - T0), flush=True)
R = sp.Rational
t, s, x, p, q, w, y, lam = sp.symbols('t s x p q w y lam')
k2, k1, k0 = sp.symbols('k2 k1 k0')
b10, bk, b11, gam, R10, Rk, a = sp.symbols('b10 bk b11 gam R10 Rk a')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Dt = lambda z: D(1 - z)
J = lambda z: z**3 - R(12, 7)*z**2 + R(6, 7)*z - R(4, 35)
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
# ---------------- Part A: identities
f = sp.symbols('f1:6'); F5 = sum(f[i]*t**(i + 1) for i in range(5))
MK = sp.Matrix([[sp.expand(I01(t**k*F5)).coeff(fi) for fi in f] for k in range(3)])
out("A1 tD _|_ P_3, tJ _|_ P_2, and K_5 = {f in P_5: f(0)=0, f _|_ P_2} has dimension 2",
    all(I01(t**(k + 1)*D(t)) == 0 for k in range(4))
    and all(I01(t**(k + 1)*J(t)) == 0 for k in range(3)) and MK.rank() == 3)
Nst = sp.cancel((D(s)*Dt(t) - Dt(s)*D(t))/(s - t))
N = lambda u_, v_: sp.expand(Nst.subs({s: u_, t: v_}, simultaneous=True))
c0 = sp.expand(I01(t*(1 - t)*N(t, x)))
m = lambda z: (1 - lam)*D(z) + lam*Dt(z)
Ix = -I01(t*(1 - t)*sp.cancel((m(t) - m(x))/(t - x)))
print("    c0 =", c0, flush=True)
out("A2 int t(1-t)N(t,x) dt = c0 (nonzero constant); I(x) D(x) = lam c0 mod m_lam(x); N symmetric",
    c0.is_number and c0 != 0
    and sp.rem(sp.expand(Ix*D(x) - lam*c0), sp.expand(m(x)), x) == 0
    and sp.expand(N(p, q) - N(q, p)) == 0)
G2 = lambda z: (1 - z)**2/2
G3 = lambda z: (1 - z)**2*(2 + z)/3
r10 = sp.solve(b11*(gam - 1)*R10 + b10*G2(y), R10)[0]
be3 = (b11*(gam**2 - 1)*r10 + b10*G3(y))/r10
sol = sp.solve([b11*(gam - 1)*Rk + b10*(y - 1)*a + bk*G2(w),
                b11*(gam**2 - 1)*Rk + b10*(y**2 - 1)*a + bk*G3(w) - be3*Rk], [Rk, a], dict=True)[0]
out("A3 columns 10, u_3: R(u_3)/R(10) = b_u3 (1-w)^2 (1+2w-3y) / (b_10 (1-y)^3)",
    sp.simplify(sol[Rk]/r10 - bk*(1 - w)**2*(1 + 2*w - 3*y)/(b10*(1 - y)**3)) == 0)
Qf = lambda z: k2*z**2 + k1*z + k0
Z0 = lambda z: sp.integrate(sp.expand(s*Qf(s)), (s, 0, z))
Z1 = lambda z: sp.integrate(sp.expand(s**2*Qf(s)), (s, 0, z))
Z2 = lambda z: sp.integrate(sp.expand(s*(s - p)*(s - q)*Qf(s)), (s, 0, z))
qa = {k2: 1, k1: -R(6, 5)*p, k0: R(3, 10)*p**2}
out("A4 n = 0: Q = t^2 - 6pt/5 + 3p^2/10 and pZ(q) - Z_1(q) = -q^2 (q-p)^2 (4q-3p)/20 (137A)",
    sp.expand(Z0(p).subs(qa)) == 0 and sp.expand(Z1(p).subs(qa)) == 0
    and sp.expand((p*Z0(q) - Z1(q)).subs(qa) + q**2*(q - p)**2*(4*q - 3*p)/20) == 0)
# ---------------- Part B: the four linear forms and the two determinants
cv = lambda e: [sp.expand(e).coeff(k) for k in (k2, k1, k0)]
L1 = cv(Z0(p))
L2 = cv(q*D(q)*Z1(p) + p*D(p)*(p*Z0(q) - Z1(q)))
L3 = cv(Qf(y)*(1 - y)**2*D(w) - Qf(w)*(1 - w)*(1 + 2*w - 3*y)*D(y))
L4 = cv(sp.Matrix([[Z2(z), z*D(z), z*J(z)] for z in (p, q, w)]).det())
def strip(F, gens, facs):
    F = sp.Poly(sp.expand(F), *gens).clear_denoms(convert=True)[1]
    for fc in facs:
        fc = sp.Poly(fc, *gens)
        while not F.is_zero:
            qq, rr = F.div(fc)
            if not rr.is_zero:
                break
            F = qq
    return F
DB = strip(sp.Matrix([L1, L2, L4]).det(), (p, q, w), [p, q, w, p - q, p - w, q - w])
DA = strip(sp.Matrix([L1, L2, L3]).det(), (p, q, w, y), [p, q, w - y])
print("    degrees of Det_B in (p,q,w):", DB.degree_list(),
      "  of Det_A in (p,q,w,y):", DA.degree_list(), flush=True)
out("B0 Det_A and Det_B are nonzero polynomials", not DB.is_zero and not DA.is_zero)
Ni = sp.Poly(Nst, s, t).clear_denoms(convert=True)[1].as_expr()
NN = lambda u_, v_: sp.expand(Ni.subs({s: u_, t: v_}, simultaneous=True))
Kq = sp.Poly(NN(q, p), q)
c3, c2 = Kq.all_coeffs()[:2]
Kw2 = sp.cancel((NN(w, p) - NN(q, p))/(w - q))
PA = sp.Poly(DA.as_expr(), y); dy = PA.degree(); num = -c2 - c3*(q + w)
FA = sp.expand(sum(cf*num**j*c3**(dy - j) for (j,), cf in PA.terms()))
FB = DB.as_expr()
elim = lambda F: sp.Poly(sp.resultant(sp.resultant(F, Kw2, w), Kq.as_expr(), q), p)
NB = elim(FB); print("    eliminant of Det_B: degree", NB.degree(), " [%.0fs]" % (time.time() - T0), flush=True)
NA = elim(FA); print("    eliminant of Det_A: degree", NA.degree(), " [%.0fs]" % (time.time() - T0), flush=True)
out("B1 both eliminants are nonzero (if FAIL: the conditions are dependent on the twin curve; split by hand)",
    not NB.is_zero and not NA.is_zero)
g = sp.Poly(sp.gcd(NB, NA), p)
for big in [p, p - 1, 126*D(p), c3, NN(0, p), NN(1, p)]:
    for ff, _ in sp.factor_list(sp.expand(big), p)[1]:
        ff = sp.Poly(ff, p)
        while g.degree() > 0:
            qq, rr = g.div(ff)
            if not rr.is_zero:
                break
            g = qq
print("    gcd of the eliminants after removing excluded factors: degree", g.degree(), flush=True)
surv, exact = [], g.degree() <= 0
if not exact:
    print("    its factors:", [(sp.Poly(ff, p).degree(), mlt) for ff, mlt in sp.factor_list(g.as_expr(), p)[1]], flush=True)
    mp.mp.dps = 60
    rows = sp.lambdify((p, q, w, y), [L1, L2, L3, L4], 'mpmath')
    kc = [sp.lambdify(p, cf, 'mpmath') for cf in Kq.all_coeffs()]
    tiny = mp.mpf(10)**(-30)
    for rt in sorted(set(g.real_roots())):
        P = mp.mpf(str(sp.N(rt, 70)))
        cls = mp.polyroots([fn(P) for fn in kc], maxsteps=500, extraprec=400)
        if max(abs(mp.im(z)) for z in cls) > tiny:
            print("    p = %s: class not real, skipped" % mp.nstr(P, 15), flush=True); continue
        cls = [mp.re(z) for z in cls]
        allpts = [P] + cls + [mp.mpf(0), mp.mpf(1)]
        if min(abs(u_ - v_) for u_, v_ in itertools.combinations(allpts, 2)) < tiny:
            print("    p = %s: nodes not distinct, skipped" % mp.nstr(P, 15), flush=True); continue
        for Qn, Wn, Yn in itertools.permutations(cls):
            r = [[v_/max([abs(u_) for u_ in row] + [tiny**2]) for v_ in row] for row in rows(P, Qn, Wn, Yn)]
            dA = mp.det(mp.matrix([r[0], r[1], r[2]])); dB = mp.det(mp.matrix([r[0], r[1], r[3]]))
            print("    (p,q,w,y) = (%s, %s, %s, %s): |DetA| = %s, |DetB| = %s" % (
                mp.nstr(P, 12), mp.nstr(Qn, 12), mp.nstr(Wn, 12), mp.nstr(Yn, 12),
                mp.nstr(abs(dA), 5), mp.nstr(abs(dB), 5)), flush=True)
            if abs(dA) < mp.mpf(10)**(-25) and abs(dB) < mp.mpf(10)**(-25):
                surv.append((P, Qn, Wn, Yn, D(P)/(D(P) - Dt(P))))
for sv in surv:
    print("    SURVIVOR (p,q,w,y,lam):", [mp.nstr(z, 30) for z in sv], flush=True)
out("C1 no ordered twin quadruple (p,q,w,y) satisfies Det_A = Det_B = 0: residual (I5) is empty, given 140A",
    len(surv) == 0)
print("VERDICT: Part A exact. Part B: " + ("EXACT (the gcd of the two eliminants is constant after removing "
      "the excluded factors p, p-1, D(p), D~(p)-D(p), N(0,p), N(1,p))." if exact else
      "exact elimination and exact real-root isolation, then 60-digit tests of all 6 orderings at each real root.")
      + " Covers b_1 != 0 and b_1 = 0 (lam = 1) and all patterns (r,t). Not tested: the frame (I5) "
      "(139.2) and Lemmas 140.1-140.4 beyond A1-A4.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
