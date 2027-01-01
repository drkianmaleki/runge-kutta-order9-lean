# Proposed by claude-fable-5-2 in session 151 of fable_math_run.py, 2026-12-17 13:14.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

# Script EV (session 151): identities of Lemma 151.1 / 151.2. Exact (sympy).
import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name, flush=True)

t, s, u, a, lam = sp.symbols('t s u a lam')
D = t**4 - sp.Rational(20, 9)*t**3 + sp.Rational(5, 3)*t**2 - sp.Rational(10, 21)*t + sp.Rational(5, 126)
K = 630*D
# K reproduces evaluation at 0 on P_4; K(0)=25, K(1)=5; int K^2 = 25
check("K reproduces p(0) on P_4",
      all(sp.integrate(K*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5)))
check("K(0)=25, K(1)=5", K.subs(t, 0) == 25 and K.subs(t, 1) == 5)
check("int K^2 = 25 (isotropy identity with b_1 = 1/25)",
      sp.integrate(K**2, (t, 0, 1)) - 625*sp.Rational(1, 25) == 0)
check("tD orthogonal to P_3, not to t^4",
      all(sp.integrate(t*D*t**k, (t, 0, 1)) == 0 for k in range(4))
      and sp.integrate(t*D*t**4, (t, 0, 1)) != 0)
# quintics orthogonal to P_3 vanishing at 0 are multiples of tD
cs = sp.symbols('p0:6')
p = sum(cs[k]*t**k for k in range(6))
eqs = [sp.integrate(p*t**k, (t, 0, 1)) for k in range(4)] + [p.subs(t, 0)]
sol = sp.solve(eqs, cs[:5], dict=True)[0]
pp = sp.expand(p.subs(sol))
check("quintic orthogonal to P_3 with p(0)=0 is k*tD",
      sp.simplify(pp - sp.LC(sp.Poly(pp, t))*t*D) == 0)
# Z_0 and the coefficients of A v3
pi_ = s*(s - u)*(s - 2*u)
Z0 = sp.integrate(pi_, (s, 0, t))
check("Z_0 = t^2 (t-2u)^2 / 4", sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
check("Z_0(2u)=0, Z_0(u)=u^4/4",
      Z0.subs(t, 2*u) == 0 and sp.expand(Z0.subs(t, u) - u**4/4) == 0)
eta3 = u**2/(2*a); eta4 = -2*u**2/a
gam = sp.symbols('gam')
g_sol = sp.solve(sp.Eq(Z0.subs(t, u) + gam*(u - 2*u)*eta3, 0), gam)[0]
check("gamma = u^3/(4 eta_3) = a u / 2", sp.simplify(g_sol - a*u/2) == 0)
check("stage-4 equation holds with beta = -2u*gamma",
      sp.simplify(Z0.subs(t, 2*u) + g_sol*(2*u - 2*u)*eta4) == 0)
eta_f = sp.solve(sp.Eq(Z0.subs(t, lam) + g_sol*(lam - 2*u)*sp.Symbol('ef'), 0), sp.Symbol('ef'))[0]
check("eta_f = -lam^2 (lam-2u)/(2 a u), nonzero off {0,2u}",
      sp.simplify(eta_f + lam**2*(lam - 2*u)/(2*a*u)) == 0)
# J_3 for the next session
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
check("J_3 = t^3 (3t^2 - 15ut + 20u^2)/60",
      sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0)
check("J_3(u) = 2u^5/15, J_3(2u) = 4u^5/15",
      sp.expand(J3.subs(t, u) - 2*u**5/15) == 0 and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
# moments of b*eta on J' are identities: sum_{J'} b c^k K = 0 for k <= 4 with b_1 = 1/25
check("sum_{J'} b c^k K(c) = int t^k K - 25 b_1 [k=0] = 0, k <= 4",
      all(sp.integrate(t**k*K, (t, 0, 1)) - (1 if k == 0 else 0) == 0 for k in range(5)))
print("ALL PASS" if ok else "SOME FAIL", flush=True)
print("Verdict: identities only (exact). Theorem 151A is a hand proof and is not tested here.", flush=True)
