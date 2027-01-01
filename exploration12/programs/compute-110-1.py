# Proposed by claude-fable-5-2 in session 110 of fable_math_run.py, 2026-12-17 01:38.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, a, y, c6, c7 = sp.symbols('t s u a y c6 c7')
n = sp.symbols('n1:4'); zz = sp.symbols('z1:4'); oo = sp.symbols('o1:4')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(x): return x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
def C(x): return 168*x**3 - 112*x**2 + 21*x - 1

# ---------------- Part A (exact) ----------------
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
out("A1 K = (t-2u)K~ (polynomial); K~(u,0) = -10u^3/63; K~(u,2u) = 20u^3 D(1-2u)",
    Kt.is_polynomial(t, u) and Z(Kt*(t - 2*u) - Kp) and Z(Kt.subs(t, 0) + R(10, 63)*u**3)
    and Z(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)))
num = sp.expand(79380*(D(s)*D(1 - t) - D(1 - s)*D(t)))
K3 = sp.expand(sp.cancel(num/(s - t)))
k3 = lambda p, q: sp.expand(K3.subs({s: p, t: q}, simultaneous=True))
out("A2 K_3 polynomial; K_3(1,2u) = 120 C(u); 126 D(1-a) K_3(0,a) + K_3(a,a) = -15120 D(a) C(a/2)",
    K3.is_polynomial(s, t) and Z(K3*(s - t) - num) and Z(k3(1, 2*u) - 120*C(u))
    and Z(126*D(1 - a)*k3(0, a) + k3(a, a) + 15120*D(a)*C(a/2)))
star = sp.expand(Kt.subs(t, 0)*k3(2*u, 2*u) - Kt.subs(t, 2*u)*k3(0, 2*u))
out("A3 (*) K~(u,0)K_3(2u,2u) - K~(u,2u)K_3(0,2u) = 2400 u^3 D(2u) C(u)",
    Z(star - 2400*u**3*D(2*u)*C(u)))
g = t*(t - 2*u)
def cdet(Rp):
    rows = [sp.Poly(sp.expand(p), t).all_coeffs() for p in (g, t*g, Kt, Rp)]
    return sp.Matrix([[0]*(4 - len(r)) + r for r in rows]).det()
d1 = sp.expand(cdet(k3(t, 2*u)))
out("A4 (b_1 != 0) coefficient det of [t(t-2u), t^2(t-2u), K~, K_3(.,2u)] = +-(*)/(2u): "
    "dependent on the twins only if C(u) = 0 or D(2u) = 0", Z((2*u*d1)**2 - star**2) and not Z(d1))
R0 = sp.expand(sp.cancel((D(1 - t) - D(1 - 2*u))/(t - 2*u)))
d0 = sp.together(sp.expand(cdet(R0)))
g0 = sp.gcd(sp.Poly(sp.expand(sp.numer(d0)), u), sp.Poly(sp.expand(126*D(1 - 2*u)), u))
out("A5 (b_1 = 0) the same det with R = D(1-t)/(t-2u) is coprime to D(1-2u): gcd degree 0",
    R0.is_polynomial(t, u) and g0.degree() == 0)
f = lambda x: x*(x - 2*u)/(4*(x - u))
Pp = lambda i: sp.prod([n[i] - n[j] for j in range(3) if j != i])
out("A6 second divided difference of Z0/pi = t(t-2u)/(4(t-u)) is -u^2/(4 prod(n_i-u))",
    Z(sum(f(n[i])/Pp(i) for i in range(3)) + u**2/(4*sp.prod([x - u for x in n]))))
M = sp.Matrix([[(n[i] - c7)*zz[i] for i in range(3)], [oo[i] for i in range(3)],
               [(n[i] - c6)*zz[i] - oo[i] for i in range(3)]])
M2 = sp.Matrix([[zz[i] for i in range(3)], [n[i]*zz[i] for i in range(3)], [oo[i] for i in range(3)]])
out("A7 det[F1;F2;F3] = -(c6-c7) det[Z0; t Z0; Omega]", Z(M.det() + (c6 - c7)*M2.det()))

# ---------------- Part B (60 digits): T_y(n) at every real root ----------------
G3 = k3(y, 2*u)
fl = sp.factor_list(sp.resultant(G3, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []
for fct, e in fl[1]:
    triv = Z(fct - u) or Z(fct - quart) or Z(fct + quart)
    print("  factor of degree %d, exponent %d%s" % (sp.Poly(fct, u).degree(), e,
          " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv: others.append(fct)
out("P a degree-12 factor besides u and 126 D(2u)", any(sp.Poly(q, u).degree() == 12 for q in others))
def Dm(x): return x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2 - mp.mpf(10)/21*x + mp.mpf(5)/126
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G3, y).all_coeffs()]
okB = True; nroot = 0; lim = mp.mpf(10)**(-8)
for q in others:
    for r in sp.Poly(q, u).real_roots():
        u0 = mp.mpf(str(sp.N(r, 70))); nroot += 1
        try:
            tw = sorted(mp.polyroots([h(u0) for h in cG], maxsteps=2000, extraprec=600),
                        key=lambda w: abs(fK(u0, w)))
            y0 = tw[0]; D2 = Dm(2*u0)
            good = abs(fK(u0, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
            print("  u = %s: y = %s, D(2u) = %s" % (mp.nstr(u0, 15), mp.nstr(y0, 15), mp.nstr(D2, 8)), flush=True)
            for w in tw[1:]:
                k = fK(u0, w); sec = 15*D2*w*(w - 2*u0)*(w - y0); rel = abs(k + sec)/(abs(k) + abs(sec))
                print("     n = %s: T_y(n) = %s (relative size %s)" % (mp.nstr(w, 15), mp.nstr(k + sec, 8),
                      mp.nstr(rel, 4)), flush=True)
                good = good and rel > lim
        except Exception as ex:
            print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
        okB = okB and good
out("B at every real root (%d found): T_y(n) != 0 at both other twins n" % nroot, nroot >= 2 and okB)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C), stage 5 weighted: configuration (B1) and order "
      "(5,7,10)): Part A is exact; Part B is numeric at 60 digits. A4, A5 PASS: (B1) with c_6 != c_7 is empty "
      "by Theorem 110A (b_1 != 0 and b_1 = 0). A6 PASS: (B1) with c_6 = c_7 off the nodes lambda, u is empty. "
      "B PASS: the remaining sub-case of 110A and Proposition 110B fail at every real root. Not tested: the "
      "linear algebra of 110.1 and 110A Steps 1-3 (on paper), 99.1, the frame 108.1, the right-Radau gcd of "
      "Appendix 4 section 6, and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
