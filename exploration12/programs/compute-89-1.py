# Proposed by claude-fable-5-2 in session 89 of fable_math_run.py, 2026-12-16 10:29.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("A1 Uhat(1) = 0; int t*Uhat*t^k = a^(k+1) for k <= 3; int (t-a)*Uhat = a*eps",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Q1*(t - 1) - Uh) == 0
    and all(sp.expand(sp.integrate(Uh*t**(k + 1), (t, 0, 1)) - a**(k + 1)) == 0 for k in range(4))
    and sp.expand(sp.integrate((t - a)*Uh, (t, 0, 1)) - a*eps) == 0)
out("A2 weight at 2u: W(a)/omega'(a) = 1/Uhat(a), i.e. omega'(a) = a*Uhat(a)",
    sp.expand(sp.diff(t*(t - a)*Uh, t).subs(t, a) - a*Uh.subs(t, a)) == 0)
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
out("A3 G1(2u) = -4u^5/15, G1(u) = 7u^5/60",
    sp.expand(G1.subs(t, a) + 4*u**5/15) == 0 and sp.expand(G1.subs(t, u) - 7*u**5/60) == 0)
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
out("A4 Theta_0 = t(t-u)(t-2u)*Omega_0 with Omega_0 a quadratic in t",
    sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0 and sp.Poly(Om, t).degree() <= 2)
c3 = lambda e: [sp.Poly(sp.expand(e), t).coeff_monomial(t**k) for k in (3, 2, 1, 0)]
M = sp.Matrix([c3((t - u)*Om), c3(t*(t - a)*(t - u)), c3(Q1)])
mins = [sp.Poly(sp.expand(M[:, [j for j in range(4) if j != k]].det()), u) for k in range(4)]
print("    degrees of the four minors in u:", [m.degree() for m in mins], flush=True)
g = sp.Poly(0, u)
for m in mins: g = sp.gcd(g, m)
if g.is_zero:
    print("RESULT: all four minors vanish identically; (Z12-k0-4) NOT decided (inspect by hand)", flush=True)
else:
    print("    gcd of the minors:", sp.factor(g.as_expr()), flush=True)
    for f in (u, 2*u - 1, sp.expand(126*D(a)), sp.expand(126*D(1 - a))):
        fp = sp.Poly(f, u)
        while g.degree() >= fp.degree():
            q, r = sp.div(g, fp)
            if not r.is_zero: break
            g = q
    print("    after removing u, 2u-1, D(2u), D(1-2u):", sp.factor(g.as_expr()), flush=True)
    rr = sorted(set(g.real_roots()), key=lambda z: sp.N(z)) if g.degree() > 0 else []
    for r in rr:
        qr = sp.Poly(Q1.subs(u, sp.N(r, 40)), t).nroots(n=30)
        print("    real root u =", sp.N(r, 25), " roots of Q1:", qr, flush=True)
    if not rr:
        print("RESULT: (Z12-k0-4) EMPTY: the four minors have no common real root outside the excluded set [exact]", flush=True)
    else:
        print("RESULT: (Z12-k0-4) NOT decided:", len(rr), "common real root(s); candidates listed above [gcd exact]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
