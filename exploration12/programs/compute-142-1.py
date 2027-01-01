# Proposed by claude-fable-5-2 in session 142 of fable_math_run.py, 2026-12-17 11:43.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, time
from mpmath import iv
T0 = time.time(); ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + "  [%.0fs]" % (time.time() - T0), flush=True)
R = sp.Rational
u, y, t = sp.symbols('u y t')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
D2 = sp.expand(126*D(2*u))
K = sp.expand(126*(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)))
Kt, rK = sp.div(K, y - 2*u, y)
out("A1 (y-2u) divides K(u,y) = 8u^4 D(y) - D(2u) y^2 (3y^2-15uy+20u^2)", rK == 0)
fl = sp.factor_list(sp.resultant(G, Kt, y), u)[1]
big = [f for f, _ in fl if sp.degree(f, u) == 12]
out("A2 Res_y(G,K~) = const * P12 * (factors of 126 D(2u)); P12 irreducible of degree 12",
    len(big) == 1 and all(sp.rem(D2, f, u) == 0 for f, _ in fl if sp.degree(f, u) != 12))
if len(big) != 1:
    print("SOME FAIL", flush=True); raise SystemExit
P12 = big[0]
rd = lambda e: sp.rem(sp.expand(e), P12, u)
inv = lambda e: sp.invert(rd(e), P12, u)
lin = [h for h in sp.subresultants(G, Kt, y) if sp.degree(h, y) == 1][0]
s1, s0 = sp.Poly(lin, y).all_coeffs()
y0 = rd(-s0*inv(s1))
g3, g2, g1, g0 = sp.Poly(G, y).all_coeffs()
e1 = rd(g2*inv(g3) + y0); e0 = rd(g1*inv(g3) + e1*y0)
out("A3 y0 in K = Q[u]/P12 is a common root of G(u,.) and K~(u,.); G = g3 (t-y0)(t^2 + e1 t + e0) over K",
    rd(G.subs(y, y0)) == 0 and rd(Kt.subs(y, y0)) == 0 and rd(g0 + g3*e0*y0) == 0)
def normK(Phi):   # product of Phi(u,t) over the two other twins t, as an element of K
    cs = [rd(c_) for c_ in sp.Poly(sp.expand(Phi), t).all_coeffs()]
    while len(cs) > 2:
        l = cs[0]; cs = [rd(cs[1] - l*e1), rd(cs[2] - l*e0)] + cs[3:]
    A_, B_ = ([sp.Integer(0)] + cs)[-2:]
    return rd(B_**2 - A_*B_*e1 + A_**2*e0)
out("B0 self-test of normK: norm(t-2) g3 (2-y0) = G(u,2), and norm(G(u,t)) = 0",
    rd(normK(t - 2)*g3*(2 - y0) - G.subs(y, 2)) == 0 and normK(G.subs(y, t)) == 0)
TT = sp.expand(15*D2*t*(t - 2*u)*(t - y0) + Kt.subs(y, t))        # = 126 T_{y0}(t), Lemma 142.2
out("B1 norm(T_y) != 0 in K: T_y(n) != 0 at both other twins at EVERY root of P12 (ending (E), b_1 != 0)",
    normK(TT) != 0)
# HOOK: for (R9), (TM1), ...: write the condition as Phi(u, y0, t, tp) with tp = -e1 - t (the other twin),
#       then  out("(R9) exact", normK(Phi) != 0).
DPS = 120; iv.dps = DPS
Q_ = lambda r: iv.mpf(int(sp.Rational(r).p))/iv.mpf(int(sp.Rational(r).q))
def ev(e, U):
    v = iv.mpf(0)
    for c_ in sp.Poly(e, u).all_coeffs():
        v = v*U + Q_(c_)
    return v
def ev2(e, U, X):
    v = iv.mpf(0)
    for c_ in sp.Poly(e, t).all_coeffs():
        v = v*X + ev(c_, U)
    return v
sure = lambda x: bool(x.a > 0) or bool(x.b < 0)
near = lambda x, s_: bool(abs(x - Q_(R(s_))).b < 1e-6)
vals, good = [], True
for (lo, hi), _ in sp.Poly(P12, u).intervals(eps=R(1, 10**100)):
    U = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    E1, E0 = ev(e1, U), ev(e0, U); disc = E1**2 - 4*E0
    if bool(disc.b < 0):
        print("    u ~ %s: the other twins are not real" % sp.N(lo, 12), flush=True); continue
    if not bool(disc.a > 0):
        good = False; print("    u ~ %s: discriminant undecided" % sp.N(lo, 12), flush=True); continue
    for sg in (1, -1):
        n_ = (-E1 + sg*iv.sqrt(disc))/2
        v = ev2(TT, U, n_)/126
        vals.append(v); good = good and sure(v)
        iv.dps = 12
        print("    u ~ %s, twin n in %s: T_y(n) in %s" % (sp.N(lo, 12), n_, v), flush=True)
        iv.dps = DPS
out("C1 certified intervals: T_y(n) != 0 at every real root of P12 with real twins", good and len(vals) >= 4)
out("C2 EF's four values +0.0019256, -0.0052105, -0.0025515, -0.0063191 are reproduced (closed form 142.2)",
    all(any(near(v, s_) for v in vals) for s_ in ('0.0019256', '-0.0052105', '-0.0025515', '-0.0063191')))
CD = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
BI = 4704*u**6 - 17640*u**5 + 26852*u**4 - 21098*u**3 + 8932*u**2 - 1897*u + 152
BD = 7938*u**6 - 27783*u**5 + 39438*u**4 - 28917*u**3 + 11473*u**2 - 2310*u + 181
out("D1 BI's sextic is CD's reflected, BI(w) = CD(1-w), and G(u,u) = CD",
    sp.expand(BI - CD.subs(u, 1 - u)) == 0 and sp.expand(G.subs(y, u) - CD) == 0)
for nm, f in (("CD = G(u,u)", CD), ("BD/BG", BD)):
    print("INFO %s sextic: degrees of irreducible factors over Q %s, real roots %d" % (
        nm, [sp.degree(h, u) for h, _ in sp.factor_list(f, u)[1]], sp.Poly(f, u).count_roots()), flush=True)
print("VERDICT: A, B, D exact (B1 holds at all twelve roots of P12, real or complex). C: interval arithmetic, "
      "certified enclosures at the real roots. Not tested: (R9), (TM1), the table of 106, T0-T3 of BI/BU, (N4): "
      "their formulas are not available to this script (see HOOK).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
