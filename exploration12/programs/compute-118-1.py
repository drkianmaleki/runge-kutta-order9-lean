# Proposed by claude-fable-5-2 in session 118 of fable_math_run.py, 2026-12-17 03:32.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mpm
mpm.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
u, y, t, s, a, c9, c10, x1, x2, x3, x4 = sp.symbols('u y t s a c9 c10 x1 x2 x3 x4')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi3 = t*(t - u)*(t - 2*u)
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
D2 = D(2*u)
K = sp.expand(8*u**4*D(t) - D2*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
I9 = sp.integrate((s - c10)*(s - 1), (s, c9, 1))
lin = (1 - c9**3)/3 - (1 + c10)*(1 - c9**2)/2 + c10*(1 - c9)
out("A1 int_c^1 (t-c10)(t-1) = -(1-c)^2 (3h10 - 2(1-c))/6 = the Delta_3, Delta_2, Delta_1 combination",
    sp.expand(I9 + (1 - c9)**2*(3*(1 - c10) - 2*(1 - c9))/6) == 0 and sp.expand(I9 - lin) == 0)
p4 = sp.integrate((s - y)*pi3.subs(t, s), (s, 0, t))
val = sp.expand(120*u*D2*p4 - 60*p4.subs(t, 2*u)*t*D(t))
out("A2 A v4 pinned at 2u equals t(t-2u)T_y(t)/(60 D(2u))",
    sp.expand(val - 2*u*t*(t - 2*u)*(Kt + 15*D2*t*(t - 2*u)*(t - y))) == 0)
out("B1 3t^2 - 15ut + 20u^2 has discriminant -15u^2; J_3(2u) = 4u^5/15",
    sp.expand(sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) + 15*u**2) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
xs = [x1, x2, x3, x4]
Pa = sp.prod([xk - a for xk in xs])
def dd3(f):
    return sum(f.subs(t, xs[k])/sp.prod([xs[k] - xs[j] for j in range(4) if j != k]) for k in range(4))
e1 = sp.expand(sp.numer(sp.together(dd3(1/(t - a)) + 1/Pa)))
e2 = sp.expand(sp.numer(sp.together(dd3(1/(t - a)**2) - sp.diff(-1/Pa, a))))
out("B2 dd3[1/(t-a)] = -1/prod(x_k - a), dd3[1/(t-a)^2] = d/da of it", e1 == 0 and e2 == 0)
N = t*(3*t**2 - 15*u*t + 20*u**2)
Dp2 = sp.diff(D(t), t).subs(t, 2*u)
okB3 = (sp.cancel(J3/Z0 - N/(15*(t - 2*u)**2)) == 0 and sp.expand(N.subs(t, 2*u) - 4*u**3) == 0
        and sp.expand(sp.diff(N, t).subs(t, 2*u) + 4*u**2) == 0
        and sp.expand((t*N).subs(t, 2*u) - 8*u**4) == 0
        and sp.expand(sp.diff(t*N, t).subs(t, 2*u) + 4*u**3) == 0)
gB = sp.gcd(sp.Poly(sp.expand(126*(D2 + u*Dp2)), u), sp.Poly(sp.expand(126*(D2 + 2*u*Dp2)), u))
print("   gcd(D(2u) + u D'(2u), D(2u) + 2u D'(2u)) has degree", gB.degree(), flush=True)
out("B3 J_3/Z_0 = N/(15(t-2u)^2) with its Taylor data; the two conditions of Case A have no common root",
    okB3 and gB.degree() == 0)
out("B4 Z_0/pi = (t-u)/4 - u^2/(4(t-u))", sp.cancel(Z0/pi3 - (t - u)/4 + u**2/(4*(t - u))) == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
fl = sp.factor_list(sp.numer(sp.together(sp.resultant(G, sp.expand(Kt.subs(t, y)), y))))
D2n = sp.Poly(126*D2, u); cands = []
for f, m in fl[1]:
    fp = sp.Poly(f, u)
    excl = D2n.rem(fp).is_zero or (fp.degree() == 1 and fp.eval(0) == 0)
    print("   factor of degree %d, multiplicity %d%s" % (fp.degree(), m, " (excluded)" if excl else ""),
          flush=True)
    if not excl: cands.append(fp)
out("E1 Res_y(G, K~) has exactly one non-excluded factor, of degree 12 (P_12)",
    len(cands) == 1 and cands[0].degree() == 12)
Gc = [sp.lambdify(u, sp.Poly(G, y).coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Kf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(u, D2, 'mpmath')
tiny = mpm.mpf(10)**(-40); nconf = 0; okW = okR = True
ns = lambda z: mpm.nstr(z, 10)
for fp in cands:
    for r in sp.real_roots(fp):
        u0 = mpm.mpf(str(sp.N(r, 68)))
        ys = mpm.polyroots([g(u0) for g in Gc], maxsteps=2000, extraprec=600)
        ys = sorted(ys, key=lambda z: abs(Kf(u0, z)))
        if abs(Kf(u0, ys[0])) > tiny or any(abs(mpm.im(z)) > tiny for z in ys):
            print(" u = %s: no real configuration (complex twin or no common root)" % ns(u0), flush=True)
            continue
        y0 = mpm.re(ys[0]); n1, n2 = sorted(mpm.re(z) for z in ys[1:]); nconf += 1
        nodes = [mpm.mpf(0), 2*u0, y0, n1, n2, mpm.mpf(1)]
        V = mpm.matrix(6, 6); rhs = mpm.matrix(6, 1)
        for m in range(6):
            rhs[m] = mpm.mpf(1)/(m + 1)
            for j in range(6): V[m, j] = nodes[j]**m
        B = mpm.lu_solve(V, rhs)
        dfc = max(abs(sum(B[j]*nodes[j]**m for j in range(6)) - mpm.mpf(1)/(m + 1)) for m in (6, 7, 8))
        okW = okW and dfc < tiny
        print(" u = %s, y = %s, twins %s, %s; weights there %s, %s; degree-8 defect %s" % (ns(u0),
              ns(y0), ns(n1), ns(n2), ns(B[3]), ns(B[4]), mpm.nstr(dfc, 3)), flush=True)
        T = lambda n: Kf(u0, n) + 15*Df(u0)*n*(n - 2*u0)*(n - y0)
        g = lambda n: n*(n - 2*u0)*T(n)
        for (i9, i10) in ((3, 4), (4, 3)):
            h9 = 1 - nodes[i9]; h10 = 1 - nodes[i10]
            L = B[i9]*h9**2*(3*h10 - 2*h9)*g(nodes[i9]); Rr = B[i10]*h10**3*g(nodes[i10])
            print("   (c9, c10) = (%s, %s): (R9) terms %s and %s, sum %s" % (ns(nodes[i9]),
                  ns(nodes[i10]), ns(L), ns(Rr), ns(L + Rr)), flush=True)
            okR = okR and abs(L + Rr) > mpm.mpf(10)**(-9)*(abs(L) + abs(Rr))
out("N0 the six-node rule on 0, 2u, y, n1, n2, 1 has degree 8 at each real configuration (60 digits)",
    okW and nconf > 0)
out("N1 test (R9) fails in both orders at every real configuration (%d found; 60 digits)" % nconf, okR)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5): A1-A2, B1-B4 and E1 are exact; N0-N1 are 60-digit "
      "numbers at every real root of P_12. With all PASS: the residual (5N-r) (order P1, g = 8, frame "
      "(b0), any i in {1,5,7,9}) is empty, given Lemma 118.1 and the frame of 116.3; the identities "
      "used in Theorem 118B (piece (5-R)) hold. Hand values to compare, (R9) terms: +1.798e-5, -3.31e-6 "
      "and -3.525e-5, -1.396e-5 at u = 0.232706; -2.375e-5, +1.214e-5 and +6.598e-5, +3.009e-5 at "
      "u = 0.441617. Not tested: the frame arguments (116.3, 118.2), the use of 27A, and the proof of "
      "118B itself, which are on paper.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
