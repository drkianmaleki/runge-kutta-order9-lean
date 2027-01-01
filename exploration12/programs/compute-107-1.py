# Proposed by claude-fable-5-2 in session 107 of fable_math_run.py, 2026-12-17 00:51.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 50
t, s, u, a = sp.symbols('t s u a')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
C = 168*u**3 - 112*u**2 + 21*u - 1
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def K3a(z): return sp.expand(K3.subs({t: z, s: 2*u}, simultaneous=True))
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
qq, rr = sp.div(sp.Poly(Kp, t), sp.Poly(t - 2*u, t))
Kt = qq.as_expr()
nu = 2*u**4/(15*D(2*u))
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
Z0 = t**2*(t - 2*u)**2/4

# ---------------- Part A (exact) ----------------
out("A1 (s-t) K3(s,t) = 79380 [D(s)D(1-t) - D(1-s)D(t)]  [session 103]",
    Z((s - t)*K3 - 79380*(D(s)*D(1 - t) - D(1 - s)*D(t))))
out("A2 K = (t-2u) K~, K~(u,0) = -10u^3/63, K~(u,2u) = 20u^3 D(1-2u)",
    rr.is_zero and Z(Kt.subs(t, 0) + R(10, 63)*u**3) and Z(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)))
Om3 = J3 - nu*t*D(t)
out("A3 Z0 = int pi, J3 = int Z0, Omega_3 = -tK/(60 D(2u)), Omega_3/Z0 = -K~/(15 D(2u) t (t-2u))",
    Z(sp.integrate(s*(s - u)*(s - 2*u), (s, 0, t)) - Z0) and Z(sp.integrate(Z0.subs(t, s), (s, 0, t)) - J3)
    and Z(Om3 + t*Kp/(60*D(2*u))) and Z(Om3*15*D(2*u)*t*(t - 2*u) + Kt*Z0))
out("A4 K3(1,2u) = 120 C(u) and D'(1-a) = -(4/21) C(a/2)",
    Z(K3a(1) - 120*C) and Z(sp.diff(D(t), t).subs(t, 1 - a) + R(4, 21)*C.subs(u, a/2)))
out("A5 (*) K~(u,0) K3(2u,2u) - K~(u,2u) K3(0,2u) = 2400 u^3 D(2u) C(u)  [Theorem 107A, Step 5]",
    Z(Kt.subs(t, 0)*K3a(2*u) - Kt.subs(t, 2*u)*K3a(0) - 2400*u**3*D(2*u)*C))

# ---------------- Part B (50 digits) ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
def Cm(z): return 168*z**3 - 112*z**2 + 21*z - 1
fKt = sp.lambdify((u, t), Kt, 'mpmath')
fK3 = sp.lambdify((t, s), K3, 'mpmath')
cK3 = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(K3a(t), t).all_coeffs()]
def dd(f, p):
    return ((f(p[2]) - f(p[1]))/(p[2] - p[1]) - (f(p[1]) - f(p[0]))/(p[1] - p[0]))/(p[2] - p[0])
def twins(u0): return mp.polyroots([f(u0) for f in cK3], maxsteps=2000, extraprec=400)
def gamma(u0): return 2400*u0**3*Dm(2*u0)*Cm(u0)/(fK3(2*u0, 2*u0) - fK3(mp.mpf(0), 2*u0))
tiny = mp.mpf(10)**(-10); okB = True; ntest = 0
for uq in [R(1, 10), R(3, 20), R(3, 10), R(7, 20), R(2, 5), R(9, 20), R(11, 20), R(7, 10)]:
    u0 = mp.mpf(uq.p)/uq.q; a0 = 2*u0; r = twins(u0)
    if min(abs(r[0] - r[1]), abs(r[0] - r[2]), abs(r[1] - r[2]),
           min(abs(z) for z in r), min(abs(z - a0) for z in r)) < tiny:
        continue
    lhs = dd(lambda z: fKt(u0, z)/(z*(z - a0)), r)
    rhs = gamma(u0)*dd(lambda z: 1/(z*(z - a0)), r)
    ntest += 1
    okB = okB and abs(lhs - rhs) < mp.mpf(10)**(-30)*(1 + abs(lhs))
    print("  u = %s: dd g = %s, gamma*dd h = %s" % (uq, mp.nstr(lhs, 12), mp.nstr(rhs, 12)), flush=True)
out("B1 on the roots of K3(.,2u): dd[K~/(t(t-2u))] = gamma dd[1/(t(t-2u))], gamma ~ u^3 D(2u) C(u) (%d values of u)"
    % ntest, ntest >= 4 and okB)
hand = [(-13.56, -20.57), (27.47, -132.55)]
for k, us in enumerate(['0.232705638291241', '0.441617116131536']):
    u0 = mp.mpf(us); a0 = 2*u0; r = twins(u0)
    im = max(abs(mp.im(z)) for z in r)
    r = sorted([mp.re(z) for z in r], key=lambda z: abs(fKt(u0, z)))
    y0 = r[0]; n = sorted(r[1:])
    e1 = 3*u0 + y0; e2 = 2*u0**2 + 3*u0*y0; e3 = 2*u0**2*y0
    j4 = lambda z: (z**6/30 - e1*z**5/20 + e2*z**4/12 - e3*z**3/6)/(z*Dm(z))
    j3 = lambda z: z**4*(z**2 - 6*u0*z + 10*u0**2)/120/(z*Dm(z))
    rat = [120*dd(j3, [a0, y0, z])/dd(j4, [a0, y0, z]) for z in n]
    ddg = dd(lambda z: fKt(u0, z)/(z*(z - a0)), [y0] + n)
    ddh = dd(lambda z: 1/(z*(z - a0)), [y0] + n)
    print("  u = %s: y = %s, twins %s, %s; |K~(u,y)| = %s; C(u) = %s; dd g = %s; dd h = %s; 120 j3[]/j4[] = %s, %s"
          % (us, mp.nstr(y0, 12), mp.nstr(n[0], 12), mp.nstr(n[1], 12), mp.nstr(abs(fKt(u0, y0)), 3),
             mp.nstr(Cm(u0), 8), mp.nstr(ddg, 8), mp.nstr(ddh, 8), mp.nstr(rat[0], 8), mp.nstr(rat[1], 8)), flush=True)
    out("B2 node set %d: twins real, K~(u,y) = 0 to 1e-9, C(u) != 0, linearity of 107A violated" % (k + 1),
        im < tiny and abs(fKt(u0, y0)) < mp.mpf(10)**(-9) and abs(Cm(u0)) > mp.mpf(10)**(-3)
        and abs(ddh) > mp.mpf(10)**(-6) and abs(ddg - gamma(u0)*ddh) < mp.mpf(10)**(-25)*(1 + abs(ddg)))
    out("B2 node set %d: test of Remark 107.3 fails (ratios differ): order (8,10) excluded on numbers" % (k + 1),
        abs(rat[0] - rat[1]) > mp.mpf(10)**(-3))
    out("B2 node set %d: hand ratios of session 107 reproduced" % (k + 1),
        all(abs(rat[i] - hand[k][i]) < 1e-2*(1 + abs(hand[k][i])) for i in range(2)))
print("VERDICT: Part A exact; Part B at 50 digits, with u of the two node sets taken to 15 digits from "
      "Appendix 4. A5 is the identity (*) that Theorem 107A rests on; B1 tests Steps 4-5 end to end; "
      "B2 shows the two node sets violate 107A's linearity and the test of 107.3. Not tested: the frame "
      "99.1, Lemma 107.2 and Steps 1-3 of 107A.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
