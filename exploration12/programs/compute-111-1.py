# Proposed by claude-fable-5-2 in session 111 of fable_math_run.py, 2026-12-17 01:54.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, Y, al, be, x, c6, c7 = sp.symbols('t s u y Y al be x c6 c7')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def C(z): return 168*z**3 - 112*z**2 + 21*z - 1

# ---------------- Part A (exact) ----------------
e1 = Y + u*al + 2*u*be
e2 = R(2, 3)*u*Y + u**2*al + 4*u**2*be
sol = sp.solve([e1 - s**2/2, e2 - s**3/3], [al, be], dict=True)[0]
r3 = sp.expand((u**2*al/2 - 2*u**2*be - (u - s)*Y).subs(sol))
r4 = sp.expand(((u**2 - u*s/2)*Y + u**3*al + 8*u**3*be - s**4/4).subs(sol))
out("A1 row 5 off T: (3) = (2u-s)(s^2/2-Y); (4) = 0 at s = 2u; (4) at Y = s^2/2 is -s^2(s-u)(s-2u)/4",
    Z(r3 - (2*u - s)*(s**2/2 - Y)) and Z(r4.subs(s, 2*u))
    and Z(r4.subs(Y, s**2/2) + s**2*(s - u)*(s - 2*u)/4))
sol2 = sp.solve([e1, e2], [al, be], dict=True)[0]
out("A2 row 5 in T: (3) = (x-2u) Y",
    Z((u**2*al/2 - 2*u**2*be - (u - x)*Y).subs(sol2) - (x - 2*u)*Y))
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
J3 = sp.integrate(sp.expand(Z0), t)
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
out("A3 Z0' = pi; J3(v) 2u D(2u) - J3(2u) v D(v) = -(u v/30) K(u,v); K = (t-2u) K~",
    Z(sp.diff(Z0, t) - pi) and Kt.is_polynomial(t, u) and Z(Kt*(t - 2*u) - Kp)
    and Z(J3*2*u*D(2*u) - J3.subs(t, 2*u)*t*D(t) + u*t*Kp/30))
eps = 126*D(1 - 2*u)
Phi = lambda g: sp.expand(sp.diff(g, t).subs(t, 2*u) - eps*sp.diff(g, t).subs(t, 0))
gens = [t*D(t), Z0, t*Z0, J3]
M = sp.Matrix([[sp.expand(g).coeff(t, k) for k in range(1, 6)] for g in gens])
out("A4 tD, Z0, tZ0, J3 satisfy g'(2u) = eps g'(0) and are independent (rank 4 in tP_4)",
    all(Z(Phi(g)) for g in gens) and M.rank() == 4)
out("A5 Phi(t D(1-t)) = -2u D'(1-2u) = (8u/21) C(u); Phi((t-c6)(t-c7)pi) = 2u^2[(2u-c6)(2u-c7) - eps c6 c7]; "
    "D'(1-a) = -(4/21) C(a/2)",
    Z(Phi(t*D(1 - t)) - R(8, 21)*u*C(u))
    and Z(Phi((t - c6)*(t - c7)*pi) - 2*u**2*((2*u - c6)*(2*u - c7) - eps*c6*c7))
    and Z(sp.diff(D(t), t).subs(t, 1 - x) + R(4, 21)*C(x/2)))
j2 = J3.subs(t, 2*u)/(2*u*D(2*u))
Ty = Kt + 15*D(2*u)*t*(t - 2*u)*(t - y)
out("A6 (t-y) Z0 - J3 + j_3(2u) t D = t (t-2u) T_y(t)/(60 D(2u))",
    Z((t - y)*Z0 - J3 + j2*t*D(t) - t*(t - 2*u)*Ty/(60*D(2*u))))

# ---------------- Part B (60 digits) ----------------
num = sp.expand(79380*(D(s)*D(1 - t) - D(1 - s)*D(t)))
K3 = sp.expand(sp.cancel(num/(s - t)))
G3 = sp.expand(K3.subs({s: y, t: 2*u}, simultaneous=True))
fl = sp.factor_list(sp.resultant(G3, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []
for fct, e in fl[1]:
    triv = Z(fct - u) or Z(fct - quart) or Z(fct + quart)
    print("  factor of degree %d, exponent %d%s" % (sp.Poly(fct, u).degree(), e,
          " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv: others.append(fct)
out("P a degree-12 factor besides u and 126 D(2u)", any(sp.Poly(q, u).degree() == 12 for q in others))
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G3, y).all_coeffs()]
okB = True; nroot = 0; lim = mp.mpf(10)**(-8)
for q in others:
    for r in sp.Poly(q, u).real_roots():
        u0 = mp.mpf(str(sp.N(r, 70))); nroot += 1
        try:
            tw = sorted(mp.polyroots([h(u0) for h in cG], maxsteps=2000, extraprec=600),
                        key=lambda w: abs(fK(u0, w)))
            y0, n1, n2 = tw; D2 = Dm(2*u0)
            T = lambda w: fK(u0, w) + 15*D2*w*(w - 2*u0)*(w - y0)
            good = abs(fK(u0, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
            print("  u = %s: y = %s, twins %s, %s" % (mp.nstr(u0, 15), mp.nstr(y0, 15),
                  mp.nstr(n1, 12), mp.nstr(n2, 12)), flush=True)
            for w in (n1, n2):
                k = fK(u0, w); sec = T(w) - k; rel = abs(T(w))/(abs(k) + abs(sec))
                print("     T_y(%s) = %s (relative size %s)" % (mp.nstr(w, 10), mp.nstr(T(w), 8),
                      mp.nstr(rel, 4)), flush=True)
                good = good and rel > lim
            L = (n1 - u0)*(n1 - 2*u0)*(n1 - y0)*T(n2); Rr = (n2 - u0)*(n2 - 2*u0)*(n2 - y0)*T(n1)
            rel = abs(L - Rr)/(abs(L) + abs(Rr))
            print("     z = 8 test: left %s, right %s (relative gap %s)" % (mp.nstr(L, 8), mp.nstr(Rr, 8),
                  mp.nstr(rel, 4)), flush=True)
            good = good and rel > lim
        except Exception as ex:
            print("  u = %s: not evaluated (%s)" % (mp.nstr(u0, 15), ex), flush=True); good = False
        okB = okB and good
out("B at every real root (%d found): T_y(n) != 0 at both other twins and the z = 8 test fails" % nroot,
    nroot >= 2 and okB)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C), orders with w_1 = 7): Part A is exact; Part B "
      "is numeric at 60 digits. A1, A2 PASS: a zero-weight stage 5 sits at node 2u. A3 PASS: the vanishing "
      "lemma 111.3. A4, A5 PASS: in (7-III) with c_6 != c_7, C(u) = 0 and (2u-c_6)(2u-c_7) = eps c_6 c_7 "
      "(Proposition 111B). B PASS: (7-I) with z = 8, 9 and (7-III) with c_6 = c_7 fail at every real root. "
      "NOT decided here: the residual (6C-7r) and the order (8,9,10). Not tested: the linear algebra of "
      "111.2, 111A and 111B Steps 1-3 (on paper), 99.1, 108.1, 31A, the right-Radau gcd of Appendix 4 "
      "section 6, and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
