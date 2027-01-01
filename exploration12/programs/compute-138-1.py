# Proposed by claude-fable-5-2 in session 138 of fable_math_run.py, 2026-12-17 10:47.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, g, x, p, q, e1, e2, sg, pp, b = sp.symbols('t g x p q e1 e2 sg pp b')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
I0 = lambda f, up: sp.integrate(sp.expand(f), (t, 0, up))
Zf = lambda u: u**4/4 - sg*u**3/3 + pp*u**2/2
Z1f = lambda u: u**5/5 - sg*u**4/4 + pp*u**3/3
ZZf = lambda u: u**5/20 - sg*u**4/12 + pp*u**3/6
W = t*(t**2 - sg*t + pp)
# A: algebra
out("A1 Z, Z1, ZZ are the integrals of W, tW, Z, and ZZ + Z1 = tZ",
    sp.expand(I0(W, x) - Zf(x)) == 0 and sp.expand(I0(t*W, x) - Z1f(x)) == 0
    and sp.expand(I0(Zf(t), x) - ZZf(x)) == 0 and sp.expand(ZZf(x) + Z1f(x) - x*Zf(x)) == 0)
X = b*(1 - q)**2/(2*(1 - p))
out("A2 link 138.1(e): Delta_3(k2) = b(1-y')^2 (1+2y'-3y1)/6 once Delta_2(k2) = 0",
    sp.simplify((p**2 - 1)*X + b*(1 - q)**2*(2 + q)/3 - b*(1 - q)**2*(1 + 2*q - 3*p)/6) == 0)
def row(ex):
    P_ = sp.Poly(sp.expand(ex), sg, pp)
    return [P_.coeff_monomial(1), P_.coeff_monomial(sg), P_.coeff_monomial(pp)]
E1 = lambda P_: sp.expand(Zf(P_)/P_**2)
E2 = lambda P_, Q_: sp.expand(sp.cancel((Z1f(P_)*Q_*D(Q_) + P_*D(P_)*(P_*Zf(Q_) - Z1f(Q_)))/(P_*Q_)))
E3 = lambda P_, Q_: sp.expand(sp.cancel((ZZf(P_)*Q_*D(Q_) - ZZf(Q_)*P_*D(P_))/(P_*Q_)))
sub = {sg: R(6, 5)*x, pp: R(3, 10)*x**2}
out("A3 control: e1(x) and e2(x, 3x/4) vanish at sigma = 6x/5, pi = 3x^2/10 (137.1(c))",
    sp.expand(E1(x).subs(sub)) == 0 and sp.expand(E2(x, R(3, 4)*x).subs(sub)) == 0)
r1, r2, r3 = row(E1(p)), row(E2(p, q)), row(E3(p, q))
Det3 = sp.expand(sp.Matrix([r1, r2, r3]).det())
DetI = sp.expand(sp.Matrix([r1, r2, [g**2, -g, 1]]).det())
Ups = p**3*(3*p - 5*q)*D(q) - q**3*(3*q - 5*p)*D(p)
ratio = sp.cancel(Det3/(q*D(p)*(p - q)**2*Ups))
print("    Det3 / (q D(p) (p-q)^2 Upsilon) =", ratio, " (hand value 1/1440)", flush=True)
out("A4 Det3 is a nonzero constant times q D(p) (p-q)^2 Upsilon(p,q); DetI not identically zero",
    ratio.is_number and ratio != 0 and DetI != 0)
# B: Delta_L, its core, the quadratic of the two extra nodes
yy = (3*g - 1)/2
om = t*(t - 1)*(t - g)*(t - yy)*(t**2 - e1*t + e2)
rows = []
for k in range(3):
    Pk = sp.Poly(I0(om*t**k, 1), e1, e2)
    rows.append([Pk.coeff_monomial(1), Pk.coeff_monomial(e1), Pk.coeff_monomial(e2)])
detL = sp.expand(sp.Matrix(rows).det())
fl = sp.factor_list(detL, g)[1]
excl = [g, g - 1, g - R(1, 3)]
core = sp.Poly(sp.prod([f for f, m_ in fl if sp.Poly(f, g).monic().as_expr() not in excl]), g)
BG = sp.Poly(7938*g**6 - 27783*g**5 + 39438*g**4 - 28917*g**3 + 11473*g**2 - 2310*g + 181, g)
print("    Delta_L factors:", fl, flush=True)
print("    core of Delta_L:", core.as_expr(), flush=True)
print("    INFO core equals the sextic of BD/BG up to a constant:",
      core.degree() == 6 and sp.rem(core, BG).is_zero, flush=True)
minor = sp.expand(rows[0][1]*rows[1][2] - rows[0][2]*rows[1][1])
N1 = sp.expand(rows[0][2]*rows[1][0] - rows[0][0]*rows[1][2])   # e1 = N1/minor
N2 = sp.expand(rows[0][0]*rows[1][1] - rows[0][1]*rows[1][0])   # e2 = N2/minor
Qx = minor*x**2 - N1*x + N2
out("B1 core has positive degree; minor and discriminant of the node quadratic are coprime to it",
    core.degree() > 0 and sp.gcd(sp.Poly(minor, g), core).degree() == 0
    and sp.gcd(sp.Poly(sp.expand(N1**2 - 4*minor*N2), g), core).degree() == 0)
def redc(ex):      # reduce the g-coefficients modulo core
    P_ = sp.Poly(sp.expand(ex), x)
    return sp.Add(*[sp.rem(sp.Poly(c_, g), core).as_expr()*x**k for (k,), c_ in P_.terms()])
def norm_deg(F):   # degree of gcd(core, product of F over both roots x of Qx)
    r = sp.Poly(redc(F), x)
    while r.degree() >= 2:
        d, lc = r.degree(), r.LC()
        r = sp.Poly(redc(minor*r.as_expr() - lc*x**(d - 2)*Qx), x)
    ra, rb = r.coeff_monomial(x), r.coeff_monomial(1)
    nrm = sp.rem(sp.Poly(sp.expand(minor*rb**2 + rb*ra*N1 + ra**2*N2), g), core)
    return sp.gcd(nrm, core).degree()
def hom(F):        # minor^d * F(p = x, q = the other root of Qx)
    Pq = sp.Poly(F, q); d = Pq.degree()
    return sp.Add(*[c_.subs(p, x)*(N1 - minor*x)**k*minor**(d - k) for (k,), c_ in Pq.terms()])
out("D1 EXACT: DetI(xa,xb)*DetI(xb,xa) != 0 at every root of core (case (I) of L-K; L-L2)",
    norm_deg(hom(DetI)) == 0)
out("D2 EXACT: Det3 != 0 on (xa,xb) in both orders ((II), i = 8, 9)", norm_deg(hom(Det3)) == 0)
out("D3 EXACT: Det3(x,y1) != 0 and Det3(y1,x) != 0 for x = xa, xb ((II), i = 6, 7)",
    norm_deg(Det3.subs({p: x, q: g}, simultaneous=True)) == 0
    and norm_deg(Det3.subs({p: g, q: x}, simultaneous=True)) == 0)
# E: (II) with i = 1 (y1 = 0, c_9 = -1/2)
m0, m1, m2 = sp.symbols('m0 m1 m2')
mc = t**3 + m2*t**2 + m1*t + m0
sol = sp.solve([I0(t*(t - 1)*(t + R(1, 2))*mc*t**k, 1) for k in range(3)], [m0, m1, m2], dict=True)
mcs = mc.subs(sol[0]); mp_ = sp.Poly(mcs.subs(t, p), p)
print("    cubic m:", mcs, flush=True)
out("E1 the cubic m is unique and has three roots in (0,1)", len(sol) == 1 and mp_.count_roots(0, 1) == 3)
mdd = sp.cancel((mcs.subs(t, q) - mcs.subs(t, p))/(q - p))
Rm = sp.Poly(sp.resultant(mdd, Det3, q), p)
out("E2 EXACT: no ordered pair of distinct roots of m has Det3 = 0 ((II), i = 1)",
    sp.gcd(Rm, mp_).degree() == 0)
try:               # listing only, not a test
    for r_ in core.real_roots():
        gv = sp.N(r_, 25); mv = minor.subs(g, gv)
        xs = sp.Poly(x**2 - (N1.subs(g, gv)/mv)*x + N2.subs(g, gv)/mv, x).nroots(n=15)
        print("    y1 = %s, y' = %s, extra nodes %s" % (sp.N(gv, 12), sp.N((3*gv - 1)/2, 12), xs), flush=True)
except Exception as ex:
    print("    (listing skipped: %s)" % ex, flush=True)
print("VERDICT: A exact identities; D1-D3 exact gcd certificates at every root of the core of Delta_L, "
      "real or complex; E2 exact at every root of m. Not tested: Lemmas 138.1, 138.2, Theorem 138A and "
      "the frames they use (136A, 136B, 137.1, 130.0, the m = 2 frame of sessions 21, 22A).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
