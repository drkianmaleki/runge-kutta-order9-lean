# Proposed by claude-fable-5-2 in session 93 of fable_math_run.py, 2026-12-16 11:23.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, t, s = sp.symbols('u t s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return sp.expand(K4(z, n) - 79380*D(1 - n)*D(z))
a = 2*u
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
z0 = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part A: identities
Us = Uh(t, s)
out("A1 Uh_s(1) = 0; int t^(k+1) Uh_s = s^(k+1); int Uh_s (t-s) t^k = 126 s D(1-s) [k = 0], k = 0..3",
    sp.expand(Us.subs(t, 1)) == 0
    and all(sp.expand(I01(t**(k + 1)*Us) - s**(k + 1)) == 0 for k in range(4))
    and all(sp.expand(I01(Us*(t - s)*t**k) - (126*s*D(1 - s) if k == 0 else 0)) == 0 for k in range(4)))
Ua = Uh(t, a)
Q1 = sp.expand(sp.cancel(Ua/(t - 1)))
out("A2 Q1 = Uh_a/(t-1) is a cubic in t, orthogonal to t(t-1)(t-2u)P_2",
    Q1.is_polynomial(t, u) and sp.expand(Q1*(t - 1) - Ua) == 0 and sp.Poly(Q1, t).degree() <= 3
    and all(sp.expand(I01(Q1*t*(t - 1)*(t - a)*t**j)) == 0 for j in range(3)))
w = t*(t - 1)*(t - s)
M = sp.Matrix(3, 4, lambda j, i: I01(w*t**(i + j)))
g3 = sp.Poly(0, s)
for k in range(4):
    g3 = sp.gcd(g3, sp.Poly(sp.expand(M.extract([0, 1, 2], [c for c in range(4) if c != k]).det()), s))
out("A3 moment matrix of t(t-1)(t-s) on P_2 x P_3 has rank 3 for every s (gcd of 3x3 minors constant)",
    (not g3.is_zero) and g3.degree() == 0)
nu = 2*u**4/(15*D(a)); lam_u = R(7, 30)*u**2 + 2*nu*D(u)/u**2
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3; P = t**2 - t**3/(2*u)
Th0 = G1 + nu*t*D(t) + (t - a)*lam_u*P
H = sp.cancel(sp.together(Th0/(t*(t - u)*(t - a)))); Hn, Hd = sp.fraction(H)
out("A4 Theta_0 vanishes at 0, u, 2u; H = Theta_0/(t(t-u)(t-2u)) is a quadratic in t",
    all(z0(Th0.subs(t, v)) for v in (0, u, a)) and sp.Poly(Hn, t).degree() == 2 and not Hd.has(t))
Q1u = sp.expand(Q1.subs(t, u)); Q1a = sp.expand(Q1.subs(t, a))
A0 = sp.cancel((u**3*Q1 - Q1u*t**2*(2*u - t))/(t - u))
A1 = sp.cancel((-u**2*Q1 + Q1u*t*(2*u - t))/(t - u))
okA5 = A0.is_polynomial(t, u) and A1.is_polynomial(t, u) and sp.Poly(A0, t).degree() <= 2 and sp.Poly(A1, t).degree() <= 2
out("A5 G_sigma/(t-u) = A_0 + sigma A_1 with A_0, A_1 polynomial, degree <= 2 in t", okA5)
d4, d5, y4, y5, ys = sp.symbols('d4 d5 y4 y5 ys')
e1 = d4*(y4 - ys) + d5*(y5 - ys); e2 = d4*(y4**2 - ys**2) + d5*(y5**2 - ys**2)
out("A6 (*) - (Y5+Y*)(**) = Delta_2(4)(Y4-Y*)(Y4-Y5)", sp.expand(e2 - (y5 + ys)*e1 - d4*(y4 - ys)*(y4 - y5)) == 0)
Yv, a43 = sp.symbols('Y a43')
sol = sp.solve([Yv + a43*u - 2*u**2, a43*u**2 - (8*u**3/3 - 2*u*Yv/3)], [Yv, a43], dict=True)[0]
out("A7 row 4: Y_4 = -2u^2, a_43 = 4u; P(u) = u^2/2",
    z0(sol[Yv] + 2*u**2) and z0(sol[a43] - 4*u) and z0(P.subs(t, u) - u**2/2))

# ---- Part B: the decision of the node variant
def co3(e):
    cs = sp.Poly(sp.expand(e), t).all_coeffs()
    return [sp.Integer(0)]*(3 - len(cs)) + cs
surv = 0; und = 0; cnt = 0; exact = False
if okA5:
    Brow = [sp.Integer(1), -2*u, sp.Integer(0)]
    F0 = sp.expand(sp.Matrix([co3(A0), co3(Hn), Brow]).det())
    F1 = sp.expand(sp.Matrix([co3(A1), co3(Hn), Brow]).det())
    den = sp.expand(Q1a + 2*Q1u); num = sp.expand(u*(Q1a + 4*Q1u))
    c3 = sp.Poly(Q1, t).all_coeffs(); c3 = [sp.Integer(0)]*(4 - len(c3)) + c3
    n1 = sp.Poly(sp.expand(sum(c3[k]*num**(3 - k)*den**k for k in range(4))), u)
    n2 = sp.Poly(sp.expand(F0*den + F1*num), u)
    g = sp.gcd(n1, n2)
    print("    degrees in u: F_0", sp.Poly(F0, u).degree(), " F_1", sp.Poly(F1, u).degree(),
          " n_1", n1.degree(), " n_2", n2.degree(), " gcd", g.degree(), flush=True)
    tol = sp.Float('1e-30', 60)
    def ev(e, u0): return sp.N(sp.sympify(e).subs(u, u0), 60)
    if g.is_zero:
        und = 1; print("    n_1 and n_2 vanish identically: undecided, inspect by hand", flush=True)
    elif g.degree() == 0:
        exact = True
    else:
        print("    gcd =", sp.factor(g.as_expr()), flush=True)
        rs = []
        for f, _ in sp.factor_list(g.as_expr())[1]:
            fp = sp.Poly(f, u)
            if fp.degree() > 0: rs += [sp.N(r, 80) for r in fp.real_roots()]
        for u0 in sorted(set(rs)):
            cnt += 1; tag = "    u = " + str(sp.N(u0, 20))
            if abs(u0) < tol or abs(2*u0 - 1) < tol or abs(ev(D(2*u), u0)) < tol or abs(ev(D(1 - 2*u), u0)) < tol:
                print(tag + " : not admissible (u = 0, 2u = 1, D(2u) = 0 or D(1-2u) = 0)", flush=True); continue
            d0 = ev(den, u0)
            if abs(d0) < tol:
                print(tag + " : not admissible (den = 0, so Q1(u) = 0)", flush=True); continue
            s0 = ev(num, u0)/d0
            if min(abs(s0), abs(s0 - u0), abs(s0 - 2*u0), abs(s0 - 1)) < tol:
                print(tag + "  sigma = " + str(sp.N(s0, 20)) + " : not admissible (sigma in {0, u, 2u, 1})", flush=True); continue
            qa = [ev(x_, u0) + s0*ev(y_, u0) for x_, y_ in zip(co3(A0), co3(A1))]
            sc = max(abs(v) for v in qa)
            if sc == 0 or abs(qa[0]) < tol*sc:
                print(tag + " : not admissible (no quadratic for c_6, c_7)", flush=True); continue
            disc = (qa[1]**2 - 4*qa[0]*qa[2])/sc**2
            if disc <= tol:
                print(tag + " : not admissible (c_6, c_7 not real and distinct)", flush=True); continue
            r1 = (-qa[1] + sc*sp.sqrt(disc))/(2*qa[0]); r2 = (-qa[1] - sc*sp.sqrt(disc))/(2*qa[0])
            if min(abs(r - v) for r in (r1, r2) for v in (0, u0, 2*u0, s0)) < tol:
                print(tag + " : not admissible (c_6 or c_7 at 0, u, 2u or sigma)", flush=True); continue
            surv += 1
            print(tag + "  sigma = " + str(sp.N(s0, 20)) + "  c_6, c_7 = " + str(sp.N(r1, 20)) + ", " + str(sp.N(r2, 20))
                  + "  SURVIVES (N1), (N2), (N3)", flush=True)
        print("    real roots of the gcd:", cnt, flush=True)
else:
    und = 1
out("B1 node variant of (Z12-sigma): gcd(n_1, n_2) has no admissible real root", surv == 0 and und == 0)
if surv == 0 and und == 0:
    print("RESULT: node variant (a stage at the root sigma of L) EMPTY ["
          + ("gcd constant: exact throughout" if exact else "gcd and root isolation exact; admissibility at 60 digits") + "]", flush=True)
else:
    print("RESULT: node variant NOT decided: survivors", surv, "; undecided", und, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
