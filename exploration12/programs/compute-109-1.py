# Proposed by claude-fable-5-2 in session 109 of fable_math_run.py, 2026-12-17 01:27.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, lam = sp.symbols('t s u y lam')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------- Part A (exact) ----------------
pi3 = lambda z: z*(z - u)*(z - 2*u)
Z0 = sp.integrate(pi3(s), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
M1 = sp.integrate(s*pi3(s), (s, 0, t))
out("A1 int(t*pi) = t*Z0 - J3 (interpretation of X(v3) is zero); Z0 = t^2(t-2u)^2/4",
    Z(M1 - t*Z0 + J3) and Z(Z0 - t**2*(t - 2*u)**2/4))
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
qq, rr = sp.div(Kp, t - 2*u, t)
Kt = sp.expand(qq)
nu = -J3.subs(t, 2*u)/(2*u*D(2*u))
Om = J3 + nu*t*D(t)
out("A2 K = (t-2u)K~ and Omega = J3 + nu*t*D = -t*K/(60 D(2u))", Z(rr) and Z(Om + t*Kp/(60*D(2*u))))
T = sp.expand(Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam))
out("A3 (t-lam)Z0 - Omega = t(t-2u)T_lam/(60 D(2u)); T_lam(lam) = K~(u,lam)",
    Z(((t - lam)*Z0 - Om)*60*D(2*u) - t*(t - 2*u)*T) and Z(T.subs(t, lam) - Kt.subs(t, lam)))
J4a = sp.integrate(pi3(s)*(s - lam), (s, 0, t))
J4 = sp.integrate(J4a.subs(t, s), (s, 0, t))
e1 = 3*u + lam; e2 = 2*u**2 + 3*u*lam; e3 = 2*u**2*lam
out("A4 J4 = t^6/30 - e1 t^5/20 + e2 t^4/12 - e3 t^3/6",
    Z(J4 - (t**6/30 - e1*t**5/20 + e2*t**4/12 - e3*t**3/6)))

# ---------------- P_12 and the other non-trivial factors ----------------
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
fl = sp.factor_list(sp.resultant(G, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []; has12 = False
for f, e in fl[1]:
    d = sp.Poly(f, u).degree()
    triv = Z(f - u) or Z(f - quart) or Z(f + quart)
    print("  factor of degree %d, exponent %d%s" % (d, e, " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv:
        others.append(f); has12 = has12 or d == 12
out("P Res_y(G, K~) has a degree-12 factor besides u and 126 D(2u)", has12)

# ---------------- Part B (60 digits) ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fKt = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
def dd2(f, p):
    d1 = (f(p[1]) - f(p[0]))/(p[1] - p[0]); d2 = (f(p[2]) - f(p[1]))/(p[2] - p[1])
    return abs(d2 - d1)/(abs(d1) + abs(d2))
roots = []
for f in others:
    roots += [mp.mpf(str(sp.N(r, 70))) for r in sp.Poly(f, u).real_roots()]
rec = []; okB = True; lim = mp.mpf(10)**(-8)
for u0 in roots:
    try:
        a0 = 2*u0; D2 = Dm(a0)
        tw = sorted(mp.polyroots([g(u0) for g in cG], maxsteps=2000, extraprec=600),
                    key=lambda z: abs(fKt(u0, z)))
        y0 = tw[0]
        E1 = 3*u0 + y0; E2 = 2*u0**2 + 3*u0*y0; E3 = 2*u0**2*y0
        j4 = lambda z: (z**5/30 - E1*z**4/20 + E2*z**3/12 - E3*z**2/6)/Dm(z)
        good = abs(fKt(u0, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
        print("  u = %s: y = %s, D(2u) = %s, |K~(u,y)| = %s" % (mp.nstr(u0, 15), mp.nstr(y0, 15),
              mp.nstr(D2, 8), mp.nstr(abs(fKt(u0, y0)), 3)), flush=True)
        for n in tw[1:]:
            k = fKt(u0, n); sec = 15*D2*n*(n - a0)*(n - y0); Tn = k + sec
            relT = abs(Tn)/(abs(k) + abs(sec)); r4 = dd2(j4, [a0, y0, n])
            rec.append((u0, n, Tn))
            print("     n = %s: D(n) = %s, K~(u,n) = %s, second term = %s, T_y(n) = %s (rel %s), "
                  "rel dd j4[2u,y,n] = %s" % (mp.nstr(n, 15), mp.nstr(Dm(n), 6), mp.nstr(k, 6),
                  mp.nstr(sec, 6), mp.nstr(Tn, 8), mp.nstr(relT, 4), mp.nstr(r4, 6)), flush=True)
            good = good and relT > lim and r4 > lim and abs(Dm(n)) > lim and abs(k) > lim
        good = good and abs(Dm(y0)) > lim
    except Exception as ex:
        print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
    okB = okB and good
out("B at every real root (%d found): one twin y with K~(u,y) = 0, D != 0 at 2u, y and the other twins, and "
    "T_y(n) != 0, j4[2u,y,n] != 0 for both other twins n" % len(roots), len(roots) >= 2 and okB)

# ---------------- Part C: the hand values of session 109 ----------------
hand = [("0.232706", "0.156749", "0.00193"), ("0.232706", "0.799785", "-0.00521"),
        ("0.441617", "0.118164", "-0.00255"), ("0.441617", "0.644171", "-0.00632")]
okC = True
for uh, nh, Th in hand:
    m = [r for r in rec if abs(r[0] - mp.mpf(uh)) < 1e-4 and abs(r[1] - mp.mpf(nh)) < 1e-4]
    hit = len(m) == 1 and abs(m[0][2] - mp.mpf(Th)) < 3e-5
    print("  hand T_y(n) at u = %s, n = %s: %s; script: %s" % (uh, nh, Th,
          mp.nstr(m[0][2], 8) if len(m) == 1 else "no unique match"), flush=True)
    okC = okC and hit
out("C the four hand values of session 109 (3.4) agree to 3e-5", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C), orders (5,8,9), (5,8,10), (5,9,10)): Part A is "
      "exact; Parts B and C are numeric at 60 digits. B PASS means: off configuration (B1), Theorem 109A's six "
      "sub-cases fail at every real root of the non-trivial factors (b_1 != 0). Not tested: Lemma 109.2 and the "
      "case split of 109A (linear algebra on paper), the b_1 = 0 gcd (Script DH Part D), configuration (B1), "
      "and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
