# Proposed by claude-fable-5-2 in session 137 of fable_math_run.py, 2026-12-17 09:25.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, x, y, g, dl, x1, x2, e1, e2 = sp.symbols('t x y g dl x1 x2 e1 e2')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
PD = sp.Poly(sp.expand(126*D(t)), t)
I0 = lambda f, up: sp.integrate(f, (t, 0, up))
# A: Lemma 137.1(c)
p2 = t**2 - R(6, 5)*x*t + R(3, 10)*x**2
out("A1 t*p2 is orthogonal to 1 and t on [0,x]",
    sp.expand(I0(t*p2, x)) == 0 and sp.expand(I0(t**2*p2, x)) == 0)
out("A2 Gram determinant of (1,t) for weight t on [0,x] is x^6/72",
    sp.expand(I0(t, x)*I0(t**3, x) - I0(t**2, x)**2 - x**6/72) == 0)
out("A3 int_0^y t p2 (t-x) dt = y^2 (y-x)^2 (4y-3x)/20",
    sp.expand(I0(t*p2*(t - x), y) - y**2*(y - x)**2*(4*y - 3*x)/20) == 0)
# B: 137A, m = 2
F = sp.Poly(sp.expand(I0(t*(t - 1)*(t - dl)**2, x)), dl)
a2, a1, a0 = F.all_coeffs()
disc = sp.expand(a1**2 - 4*a2*a0)
out("B1 int_0^x t(t-1)(t-delta)^2 < 0 on 0<x<=1 for every real delta "
    "(leading coeff x^2(2x-3)/6, disc -x^6(3x^2-12x+10)/180, no root of 3x^2-12x+10 in [0,1])",
    sp.expand(a2 - x**2*(2*x - 3)/6) == 0
    and sp.expand(disc + x**6*(3*x**2 - 12*x + 10)/180) == 0
    and sp.Poly(3*x**2 - 12*x + 10, x).count_roots(0, 1) == 0)
# C: Radau facts
out("C1 D has four real roots, all in (0,1)", PD.count_roots() == 4 and PD.count_roots(0, 1) == 4)
r43 = sp.resultant(PD.as_expr(), sp.expand(126*D(R(3, 4)*t)), t)
print("    Res(126 D(t), 126 D(3t/4)) =", r43, flush=True)
out("C2 EXACT: no two roots of D are in ratio 4:3", r43 != 0)
iv = [(R(39, 400), R(9, 80)), (R(123, 400), R(63, 200)), (R(27, 50), R(219, 400)), (R(141, 200), R(57, 80))]
rt = [(R(13, 100), R(15, 100)), (R(41, 100), R(42, 100)), (R(72, 100), R(73, 100)), (R(94, 100), R(95, 100))]
out("C3 Fact N intervals hold one root each; the 3/4-images hold none",
    all(PD.count_roots(a, b) == 1 for a, b in rt) and all(PD.count_roots(a, b) == 0 for a, b in iv))
q = lambda z: D(1 - z)
out("C4 130.2(d): Res(q(t), q(3t/2)) != 0, D(1/3) = -13/3402, D(-1/2) != 0",
    sp.resultant(sp.expand(q(t)), sp.expand(q(R(3, 2)*t)), t) != 0
    and D(R(1, 3)) == R(-13, 3402) and D(R(-1, 2)) != 0)
# F: L-L2 (Proposition 137B)
yy = (3*g - 1)/2
om = t*(t - 1)*(t - g)*(t - yy)*(t**2 - e1*t + e2)
I = [sp.expand(I0(om*t**k, 1)) for k in range(3)]
rows = []
for k in range(3):
    Pk = sp.Poly(I[k], e1, e2)
    rows.append([Pk.coeff_monomial(1), Pk.coeff_monomial(e1), Pk.coeff_monomial(e2)])
detL = sp.factor(sp.Matrix(rows).det())
print("    Delta_L(gamma) =", detL, flush=True)
fl = sp.factor_list(sp.numer(sp.together(detL)), g)[1]
excl = (g, g - 1, 3*g - 1)
core = sp.Poly(sp.prod([f for f, m_ in fl if sp.expand(f) not in excl]), g)
BG = sp.Poly(7938*g**6 - 27783*g**5 + 39438*g**4 - 28917*g**3 + 11473*g**2 - 2310*g + 181, g)
print("    core factor (roots gamma = 0, 1, 1/3 removed):", core.as_expr(), flush=True)
print("    INFO core equals the sextic of BD/BG up to a constant:",
      core.degree() == 6 and sp.rem(core, BG).is_zero, flush=True)
sol = sp.solve([I[0], I[1]], [e1, e2], dict=True)[0]
E1, E2 = sp.together(sol[e1]), sp.together(sol[e2])
minor = sp.numer(sp.together(rows[0][1]*rows[1][2] - rows[0][2]*rows[1][1]))
out("F1 the 2x2 minor used for (e1,e2) is coprime to the core factor",
    sp.gcd(sp.Poly(minor, g), core).degree() == 0)
dlx = (4*g*x1 - 3*x1**2)/(6*g - 4*x1)
Wp = t*(t - g)*(t - dl)
Z = lambda up: I0(Wp, up)
Z1 = lambda up: I0(t*Wp, up)
out("F2 delta = (4 g x1 - 3 x1^2)/(6 g - 4 x1) solves Z(x1) = 0", sp.simplify(Z(x1).subs(dl, dlx)) == 0)
TL = (Z1(x1)*x2*D(x2) - x1*D(x1)*(Z1(x2) - x1*Z(x2))).subs(dl, dlx)
NT = sp.numer(sp.together(TL))
K = sp.QQ.frac_field(g)
f = sp.Poly(sp.numer(sp.together(NT.subs(x2, E1 - x1))), x1, domain=K)
mq = sp.Poly(x1**2 - E1*x1 + E2, x1, domain=K)
r = f.rem(mq)
r1, r0 = r.coeff_monomial(x1), r.coeff_monomial(1)
Nprod = sp.Poly(sp.numer(sp.together(r0**2 + r0*r1*E1 + r1**2*E2)), g)
Gc = sp.gcd(Nprod, core)
print("    degree of the product test:", Nprod.degree(), "  gcd with core:", Gc.as_expr(), flush=True)
out("F3 EXACT: T_L(x1,x2)*T_L(x2,x1) is nonzero at every root of the core factor (L-L2 empty)",
    Gc.degree() == 0)
mp.mp.dps = 50
fT = sp.lambdify((g, x1, x2), TL, 'mpmath')
fE = sp.lambdify(g, (E1, E2), 'mpmath')
mn = mp.inf
try:
    for gr in core.nroots(n=50, maxsteps=500):
        gm = mp.mpc(str(sp.re(gr)), str(sp.im(gr)))
        a, b_ = fE(gm)
        sq = mp.sqrt(a*a - 4*b_)
        xa, xb = (a + sq)/2, (a - sq)/2
        v1, v2 = fT(gm, xa, xb), fT(gm, xb, xa)
        mn = min(mn, abs(v1), abs(v2))
        if abs(mp.im(gm)) < mp.mpf(10)**(-30):
            print("    real gamma =", mp.nstr(mp.re(gm), 15), " y =", mp.nstr((3*mp.re(gm) - 1)/2, 12),
                  " extra nodes:", mp.nstr(xa, 12), mp.nstr(xb, 12),
                  " T_L:", mp.nstr(v1, 8), mp.nstr(v2, 8), flush=True)
    out("F4 (50 digits) T_L nonzero in both orders at every root; smallest |T_L| = " + mp.nstr(mn, 5),
        mn > mp.mpf(10)**(-20))
except Exception as ex:
    print("    numeric listing skipped (" + type(ex).__name__ + "); F3 decides", flush=True)
print("VERDICT: A, B, C are exact identities and exact root counts behind 137.1(c) and 137A. "
      "F3 is an exact gcd certificate at every root of Delta_L's core factor, real or complex; "
      "F4 repeats it on 50-digit numbers. Not tested: Lemma 137.1 itself, the frame of L-L2 "
      "(22C, 23C, 136.1), Lemma 130.2, and the hand arguments of 137A.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
