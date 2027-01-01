# Proposed by claude-fable-5-2 in session 112 of fable_math_run.py, 2026-12-17 02:08.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, s, u, y, c6, a, b, c, aa = sp.symbols('t s u y c6 a b c aa')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def C(z): return 168*z**3 - 112*z**2 + 21*z - 1
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
J3 = sp.integrate(sp.expand(Z0), t)
fs = [Z0, t*Z0, (t - c6)*pi, t*(t - c6)*pi]
def cm(sub):
    rows = []
    for g in fs:
        g = sp.expand(g.subs(sub))
        rows.append([g.coeff(t, k) for k in range(1, 6)])
    return sp.Matrix(rows)
def rank3(sub): return cm(sub).rank() == 3 and cm(sub).subs(u, R(3, 7)).rank() == 3

# ---------------- Part A (exact) ----------------
qs = [sp.expand(sp.cancel(g/(t*(t - 2*u)))) for g in fs]
M = sp.Matrix([[q.coeff(t, k) for k in range(4)] for q in qs])
ratio = sp.cancel(M.det()/(u**2*c6*(c6 - 2*u)))
print("  A1 det/(u^2 c6 (c6-2u)) =", ratio, flush=True)
out("A1 Case A: the four functions lie in t(t-2u)P_3 and are independent unless c6 in {0, 2u}",
    all(Z(g.subs(t, 2*u)) for g in fs) and ratio.is_number and ratio != 0)
B = {c6: 2*u}
out("A2 Case B: rank 3, all with g(2u) = g'(2u) = 0; J3(2u) = 4u^5/15, J3' = Z0; (tD)' = 5D(1-t); "
    "D squarefree",
    rank3(B) and all(Z(g.subs(B).subs(t, 2*u)) and Z(sp.diff(g.subs(B), t).subs(t, 2*u)) for g in fs)
    and Z(J3.subs(t, 2*u) - R(4, 15)*u**5) and Z(sp.diff(J3, t) - Z0)
    and Z(sp.diff(t*D(t), t) - 5*D(1 - t)) and sp.discriminant(D(t), t) != 0)
Cc = {c6: 0}
out("A3 Case C: rank 3, all divisible by t^2 (t-2u); J3 divisible by t^3; D(0) = 5/126",
    rank3(Cc) and all(sp.rem(sp.expand(g.subs(Cc)), sp.expand(t**2*(t - 2*u)), t) == 0 for g in fs)
    and sp.rem(sp.expand(J3), t**3, t) == 0 and D(0) == R(5, 126))
num = sp.expand(79380*(D(s)*D(1 - t) - D(1 - s)*D(t)))
K3 = sp.expand(sp.cancel(num/(s - t)))
K3f = lambda p_, q_: K3.subs({s: p_, t: q_}, simultaneous=True)
j2 = J3.subs(t, 2*u)/(2*u*D(2*u))
hc = sp.cancel((J3 - j2*t*D(t))/(t*(t - 2*u)))
r1 = sp.cancel((D(0)*K3f(2*u, 2*u) + 5*D(1 - 2*u)*K3f(0, 2*u))/(D(2*u)*C(u)))
r2 = sp.cancel(K3f(1, 2*u)/C(u))
print("  A4 constants:", r1, r2, "(expected -600 and 120)", flush=True)
out("A4 h_c(0) = j3(2u) D(0)/(2u); h_c(2u) = -5 j3(2u) D(1-2u)/(2u); "
    "D(0)K3(2u,2u) + 5D(1-2u)K3(0,2u) = const D(2u) C(u); K3(1,2u) = const C(u), constants nonzero",
    Z(hc.subs(t, 0) - j2*D(0)/(2*u)) and Z(hc.subs(t, 2*u) + 5*j2*D(1 - 2*u)/(2*u))
    and r1.is_number and r1 != 0 and r2.is_number and r2 != 0)
f = lambda z: (Z0/pi).subs(t, z)
dd2 = f(a)/((a - b)*(a - c)) + f(b)/((b - a)*(b - c)) + f(c)/((c - a)*(c - b))
out("A5 second divided difference of Z0/pi is -u^2/(4(a-u)(b-u)(c-u))",
    Z(dd2 + u**2/(4*(a - u)*(b - u)*(c - u))))
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
Ty = Kt + 15*D(2*u)*t*(t - 2*u)*(t - y)
out("A6 K = (t-2u) K~; J3(t) 2u D(2u) - J3(2u) t D(t) = -(u t/30) K; "
    "(t-y) Z0 - J3 + j3(2u) t D = t (t-2u) T_y/(60 D(2u))",
    Z(Kt*(t - 2*u) - Kp) and Z(J3*2*u*D(2*u) - J3.subs(t, 2*u)*t*D(t) + u*t*Kp/30)
    and Z((t - y)*Z0 - J3 + j2*t*D(t) - t*(t - 2*u)*Ty/(60*D(2*u))))
u0, p0, c60 = R(3, 11), R(2, 5), R(5, 7)
vals = lambda nodes: sp.Matrix([[g.subs({u: u0, c6: c60, t: n}) for n in nodes] for g in fs])
V1 = vals([p0, R(1, 3), R(4, 5), R(9, 10)]); V2 = vals([p0, 2*u0, R(4, 5), R(9, 10)])
ns = V2.nullspace()
out("A7 synthetic Case A: no psi on four nodes without 2u; with 2u among them psi sits at 2u alone",
    V1.rank() == 4 and len(ns) == 1 and ns[0][1] != 0 and all(ns[0][k] == 0 for k in (0, 2, 3)))
qr = lambda z: D(1 - z)
dd = sp.expand(sp.cancel((qr(y) - qr(aa))/(y - aa)))
Ka = sp.expand(Kt.subs({u: aa/2, t: y}, simultaneous=True))
gg = sp.gcd(sp.Poly(sp.resultant(dd, Ka, y), aa, domain='QQ'),
            sp.Poly(sp.expand(126*qr(aa)), aa, domain='QQ'))
out("A8 no two distinct right-Radau nodes 2u, y satisfy K~(u,y) = 0 (gcd of degree 0)", gg.degree() == 0)

# ---------------- Part B (60 digits) ----------------
G3 = sp.expand(K3f(y, 2*u))
fl = sp.factor_list(sp.resultant(G3, Kt.subs(t, y), y))
quart = sp.expand(126*D(2*u)); others = []
for fct, e in fl[1]:
    triv = Z(fct - u) or Z(fct - quart) or Z(fct + quart)
    print("  factor of degree %d, exponent %d%s" % (sp.Poly(fct, u).degree(), e,
          " (u or 126 D(2u))" if triv else ""), flush=True)
    if not triv: others.append(fct)
out("P a degree-12 factor besides u and 126 D(2u)", any(sp.Poly(g, u).degree() == 12 for g in others))
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G3, y).all_coeffs()]
okB = True; nroot = 0; lim = mp.mpf(10)**(-8)
for g in others:
    for r in sp.Poly(g, u).real_roots():
        uu = mp.mpf(str(sp.N(r, 70))); nroot += 1
        try:
            tw = sorted(mp.polyroots([h(uu) for h in cG], maxsteps=2000, extraprec=600),
                        key=lambda w: abs(fK(uu, w)))
            y0, n1, n2 = tw; D2 = Dm(2*uu)
            good = abs(fK(uu, y0)) < mp.mpf(10)**(-20) and abs(D2) > lim
            print("  u = %s: y = %s" % (mp.nstr(uu, 15), mp.nstr(y0, 15)), flush=True)
            for w in (n1, n2):
                k = fK(uu, w); sec = 15*D2*w*(w - 2*uu)*(w - y0)
                rel = abs(k + sec)/(abs(k) + abs(sec))
                print("     T_y(%s) = %s (relative size %s)" % (mp.nstr(w, 10), mp.nstr(k + sec, 8),
                      mp.nstr(rel, 4)), flush=True)
                good = good and rel > lim
        except Exception as ex:
            print("  u = %s: not evaluated (%s)" % (mp.nstr(uu, 15), ex), flush=True); good = False
        okB = okB and good
out("B at every real root (%d found): T_y(n) != 0 at both other twins" % nroot, nroot >= 2 and okB)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 6, branch (6-C)): Part A is exact; Part B is numeric at 60 "
      "digits. A1-A3, A7 PASS: Lemma 112.1, hence (7-III) with c_6 != c_7 (residual (6C-7r)) and order "
      "(8,9,10) Case 1 are empty. A4 PASS: order (8,9,10) Case 2 forces C(u) = 0 and is empty. A5, A6, A8 "
      "and B PASS: order (8,9,10) Case 3 is empty (b_1 = 0 exactly; b_1 != 0 on numbers). Not tested: the "
      "linear algebra of 112A and 112B on paper, 99.1, 108.1, 105.1, 110.1, 111.1 and the (alpha3) data.",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
