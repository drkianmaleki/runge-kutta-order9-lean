# Proposed by claude-fable-5-2 in session 108 of fable_math_run.py, 2026-12-17 01:16.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, aa = sp.symbols('t s u y aa')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------- Part A (exact) ----------------
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
ratio = sp.cancel(sp.expand(K3.subs({t: y, s: 2*u}, simultaneous=True))/G)
out("A1 K_3(y,2u) = const * G(u,y) of Appendix 4 section 6 (ratio = %s)" % ratio,
    ratio.is_number and ratio != 0)
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
qq, rr = sp.div(Kp, t - 2*u, t)
Kt = sp.expand(qq)
Z0 = sp.integrate(s*(s - u)*(s - 2*u), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
J31 = sp.integrate(J3.subs(t, s), (s, 0, t))
out("A2 K = (t-2u)K~; Z0 = t^2(t-2u)^2/4; J3(2u) = 4u^5/15; "
    "J3*2u*D(2u) - J3(2u)*t*D = -(u t/30)K; J3^(1) = t^4(t^2-6ut+10u^2)/120",
    Z(rr) and Z(Z0 - t**2*(t - 2*u)**2/4) and Z(J3.subs(t, 2*u) - R(4, 15)*u**5)
    and Z(J3*2*u*D(2*u) - J3.subs(t, 2*u)*t*D(t) + u*t*Kp/30)
    and Z(J31 - t**4*(t**2 - 6*u*t + 10*u**2)/120))
m_, c_ = sp.symbols('m_ c_')
sol = sp.solve(sp.Poly(4*(t - c_)*(t - u) - m_*t*(t - 2*u), t).all_coeffs(), [m_, c_, u], dict=True)
out("A3 Case I: 4(t-c7)(t-u) - mu*t(t-2u) == 0 forces u = 0 (solutions: %s)" % sol,
    len(sol) > 0 and all(sp.simplify(d.get(u, sp.Symbol('free'))) == 0 for d in sol))
fl = sp.factor_list(sp.resultant(G, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); P12 = None; others = []
for f, e in fl[1]:
    d = sp.Poly(f, u).degree()
    triv = Z(f - u) or Z(f - quart) or Z(f + quart)
    print("  factor of degree %d, exponent %d%s" % (d, e, " (u or 126 D(2u))" if triv else ""), flush=True)
    if triv: continue
    others.append(f)
    if d == 12: P12 = f
out("A4 Res_y(G, K~) has a degree-12 factor P_12 besides u and 126 D(2u)", P12 is not None)
if len(others) != 1:
    print("NOTE  %d non-trivial factors; Part B tests the real roots of all of them" % len(others), flush=True)

# ---------------- Part B (60 digits): every real root of the non-trivial factors ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fKt = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
def rel(f, p):
    d1 = (f(p[1]) - f(p[0]))/(p[1] - p[0]); d2 = (f(p[2]) - f(p[1]))/(p[2] - p[1])
    return abs(d2 - d1)/(abs(d1) + abs(d2))
roots = []
for f in others:
    roots += [mp.mpf(str(sp.N(r, 70))) for r in sp.Poly(f, u).real_roots()]
tiny = mp.mpf(10)**(-25); okB = True
for u0 in roots:
    try:
        a0 = 2*u0
        tw = sorted(mp.polyroots([g(u0) for g in cG], maxsteps=2000, extraprec=600),
                    key=lambda z: abs(fKt(u0, z)))
        y0 = tw[0]
        e1 = 3*u0 + y0; e2 = 2*u0**2 + 3*u0*y0; e3 = 2*u0**2*y0
        j3 = lambda z: z**3*(z**2 - 6*u0*z + 10*u0**2)/(120*Dm(z))
        j4 = lambda z: (z**5/30 - e1*z**4/20 + e2*z**3/12 - e3*z**2/6)/Dm(z)
        realtw = max(abs(mp.im(z)) for z in tw) < tiny
        kv = [abs(fKt(u0, z)) for z in tw]
        r3 = [rel(j3, [a0, y0, z]) for z in tw[1:]]; r4 = [rel(j4, [a0, y0, z]) for z in tw[1:]]
        print("  u = %s: y = %s, other twins %s, %s (all real: %s)" % (mp.nstr(u0, 15), mp.nstr(y0, 15),
              mp.nstr(tw[1], 15), mp.nstr(tw[2], 15), realtw), flush=True)
        print("     |K~| at twins = %s, %s, %s; rel dd j3 = %s, %s; rel dd j4 = %s, %s" % (mp.nstr(kv[0], 3),
              mp.nstr(kv[1], 3), mp.nstr(kv[2], 3), mp.nstr(r3[0], 6), mp.nstr(r3[1], 6),
              mp.nstr(r4[0], 6), mp.nstr(r4[1], 6)), flush=True)
        good = kv[0] < mp.mpf(10)**(-20) and kv[1] > mp.mpf(10)**(-8) and min(r3 + r4) > mp.mpf(10)**(-8)
    except Exception as ex:
        print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
    okB = okB and good
out("B at every real root (%d found): exactly one twin y with K~(u,y) = 0, and the second divided differences "
    "j_3[2u,y,n], j_4[2u,y,n] are nonzero for both other twins n" % len(roots), len(roots) >= 2 and okB)

# ---------------- Part D (exact): b_1 = 0 ----------------
q = lambda z: D(1 - z)
dq = sp.div(sp.expand(q(y) - q(aa)), y - aa, y, aa)[0]
r0 = sp.resultant(dq, sp.expand(Kt.subs({u: aa/2, t: y}, simultaneous=True)), y)
g0 = sp.gcd(sp.Poly(sp.together(r0).as_numer_denom()[0], aa), sp.Poly(sp.expand(126*q(aa)), aa))
out("D no two distinct right-Radau nodes 2u, y satisfy K~(u,y) = 0 (gcd degree %d)" % g0.degree(),
    g0.degree() == 0)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6): Parts A and D are exact; Part B is numeric at 60 digits and "
      "decides Theorem 108A for b_1 != 0 and the j_4 test of 106A/108B at every real root of the non-trivial "
      "factors of Res_y(G, K~). Not tested: Lemma 108.1, Cases I/II and Step 3 of 108A, Lemma 108.2, "
      "Remark 108.3 (linear algebra on paper), and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
