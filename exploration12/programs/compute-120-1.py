# Proposed by claude-fable-5-2 in session 120 of fable_math_run.py, 2026-12-17 04:03.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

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
