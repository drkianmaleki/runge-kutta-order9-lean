# Proposed by claude-fable-5-2 in session 94 of fable_math_run.py, 2026-12-16 11:35.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, t, s, p = sp.symbols('u t s p'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x_, y_): return sum((2*k + 1)*sp.legendre(k, 2*x_ - 1)*sp.legendre(k, 2*y_ - 1) for k in range(5))
def Uh(z, n): return sp.expand(K4(z, n) - 79380*D(1 - n)*D(z))
a = 2*u
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
z0 = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part A: identities of 94.2 and 94A
Ua = Uh(t, a)
out("A1 K4(t,0) = 630 D(t); K4(1,s) = 630 D(1-s); Uh_a(1) = 0; Uh_a(0) = 630 D(2u) - 3150 D(1-2u)",
    sp.expand(K4(t, 0) - 630*D(t)) == 0 and sp.expand(K4(1, u) - 630*D(1 - u)) == 0
    and sp.expand(Ua.subs(t, 1)) == 0
    and sp.expand(Ua.subs(t, 0) - 630*D(a) + 3150*D(1 - a)) == 0)
out("A2 int Uh_a t^k = (2u)^k - 126 D(1-2u)[k = 0], k = 0..4",
    all(sp.expand(I01(Ua*t**k) - a**k + (126*D(1 - a) if k == 0 else 0)) == 0 for k in range(5)))
res = sp.resultant(sp.Poly(126*D(t), t), sp.Poly(sp.expand(126*D(2*t - 1)), t))
print("    Res(126 D(t), 126 D(2t-1)) =", res, flush=True)
out("A3 Res(D(t), D(2t-1)) != 0 (Step 4: b_1 = 0 impossible)", res != 0)
nu = 2*u**4/(15*D(a)); lam_u = R(7, 30)*u**2 + 2*nu*D(u)/u**2
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3; P = t**2 - t**3/(2*u)
Th0 = G1 + nu*t*D(t) + (t - a)*lam_u*P
H = sp.cancel(sp.together(Th0/(t*(t - u)*(t - a)))); Hn, Hd = sp.fraction(H)
out("A4 Theta_0 vanishes at 0, u, 2u; H is a quadratic in t",
    all(z0(Th0.subs(t, v)) for v in (0, u, a)) and sp.Poly(Hn, t).degree() == 2 and not Hd.has(t))

# ---- Part B: node sets and the six tests
def co3(e):
    cs = sp.Poly(sp.expand(e), t).all_coeffs()
    return [sp.Integer(0)]*(3 - len(cs)) + cs
W = t*(t - 1)*(t - u)*(t - a)
m = [sp.expand(I01(W*t**k)) for k in range(5)]
detp = sp.Poly(sp.expand(sp.Matrix(3, 3, lambda k, i: m[k + 2 - i]).det()), u)
def strip(Pp):
    for f in (sp.Poly(u, u), sp.Poly(u - 1, u), sp.Poly(2*u - 1, u)):
        while Pp.degree() > 0:
            q_, r_ = sp.div(Pp, f)
            if r_.is_zero: Pp = q_
            else: break
    return Pp
Rp = strip(detp)
SCD = sp.Poly(4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5, u)
print("    six-node determinant:", sp.factor(detp.as_expr()), flush=True)
out("B1 determinant, stripped of u, u-1, 2u-1, is CD's sextic up to a constant",
    Rp.degree() == 6 and sp.rem(SCD, Rp).is_zero)
dd = sp.expand(m[0]*m[2] - m[1]**2)
s0 = sp.cancel((m[0]*m[3] - m[1]*m[2])/dd); p0 = sp.cancel((m[1]*m[3] - m[2]**2)/dd)
def npoly(e):
    n_, d_ = sp.fraction(sp.cancel(sp.together(e)))
    return sp.Poly(sp.expand(n_), u), sp.Poly(sp.expand(d_), u)
def gdeg(Pp): return -1 if Pp.is_zero else sp.gcd(Pp, Rp).degree()
out("B2 s, p well defined on the sextic (2x2 minor coprime to it); D(2u) coprime to it",
    gdeg(sp.Poly(dd, u)) == 0 and gdeg(sp.Poly(sp.expand(126*D(a)), u)) == 0)
out("B3 s, p satisfy the first two orthogonality equations identically",
    z0(m[2] - s0*m[1] + p0*m[0]) and z0(m[3] - s0*m[2] + p0*m[1]))
lead = sp.Poly(Ua, t).LC()
diff = sp.Poly(sp.expand(Ua - lead*(t - 1)*(t - u)*(t**2 - s*t + p)), t)
okB4 = all(sp.rem(npoly(cf.subs({s: s0, p: p0}))[0], Rp).is_zero for cf in diff.all_coeffs())
out("B4 on the sextic, Uh_a = lead (t-1)(t-u)(t^2 - s t + p): Steps 2, 3 add no equation", okB4)

F = sp.expand(8*u**4*D(t) - D(a)*t**2*(3*t**2 - 15*u*t + 20*u**2))
quad = t**2 - s*t + p
Hrow = co3(Hn)
gt = sp.expand(Hn.subs(t, 1)*t*(t - a) - Hn*(1 - a))
gtil = sp.cancel(gt/(t - 1))
tests = {
 "(I) at n_1 or n_2": sp.resultant(F, quad, t),
 "(I) at node 1": F.subs(t, 1),
 "(II) for {n_1, n_2}": sp.Matrix([Hrow, [1, -a, 0], [1, -s, p]]).det(),
 "(II) for {n_i, 1}": sp.resultant(sp.expand(gtil), quad, t),
}
exact = sp.Poly(gtil, t).degree() >= 1 if gtil.has(t) else False
und = 0
for name, e in tests.items():
    n_, d_ = npoly(sp.sympify(e).subs({s: s0, p: p0}))
    g1 = gdeg(n_); g2 = gdeg(d_)
    print("    test", name, ": degree of gcd(numerator, sextic) =", g1,
          "; denominator coprime:", g2 == 0, flush=True)
    if g1 == -1: und += 1
    if g1 != 0 or g2 != 0: exact = False

tol = sp.Float('1e-40', 70); surv = 0; nsets = 0
for r in Rp.real_roots():
    u0 = sp.N(r, 80)
    sv = sp.N(s0.subs(u, u0), 70); pv = sp.N(p0.subs(u, u0), 70)
    disc = sv**2 - 4*pv
    tag = "    u = " + str(sp.N(u0, 20))
    if disc <= tol:
        print(tag + " : not admissible (n_1, n_2 not real and distinct)", flush=True); continue
    n1 = (sv + sp.sqrt(disc))/2; n2 = (sv - sp.sqrt(disc))/2
    if (min(abs(n - v) for n in (n1, n2) for v in (0, u0, 2*u0, 1)) < tol
            or abs(u0) < tol or abs(2*u0 - 1) < tol or abs(u0 - 1) < tol):
        print(tag + " : not admissible (coincident nodes)", flush=True); continue
    nsets += 1
    print(tag + "  n_1 = " + str(sp.N(n1, 20)) + "  n_2 = " + str(sp.N(n2, 20)), flush=True)
    Hc = [sp.N(c_.subs(u, u0), 70) for c_ in Hrow]; sc = max(abs(c_) for c_ in Hc)
    vals = {}
    for nm, y in (("n_1", n1), ("n_2", n2), ("1", sp.Integer(1))):
        vals["(I) at " + nm] = sp.N(F.subs({u: u0, t: y}), 60)
    for nm, (y1, y2) in (("{n_1,n_2}", (n1, n2)), ("{n_1,1}", (n1, 1)), ("{n_2,1}", (n2, 1))):
        vals["(II) for " + nm] = sp.N(sp.Matrix([Hc, [1, -2*u0, 0], [1, -(y1 + y2), y1*y2]]).det()/sc, 60)
    for k_, v_ in vals.items():
        hit = abs(v_) < tol
        surv += int(hit)
        print("       " + k_ + " : " + str(sp.N(v_, 12)) + ("   SURVIVES" if hit else ""), flush=True)
print("    admissible real node sets:", nsets, flush=True)
out("B5 branch (Z), b_1 != 0, t >= 8: no admissible node set passes any of the six tests",
    surv == 0 and und == 0)
if surv == 0 and und == 0:
    print("RESULT: Z' = T, branch (Z), b_1 != 0, t in {8,9,10} EMPTY ["
          + ("all gcds constant: exact throughout" if exact
             else "sextic and root isolation exact; test values at 60 digits") + "]", flush=True)
else:
    print("RESULT: NOT decided: survivors", surv, "; identically vanishing tests", und, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
