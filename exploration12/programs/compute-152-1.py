# Proposed by claude-fable-5-2 in session 152 of fable_math_run.py, 2026-12-17 13:27.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

# Script EW (session 152): identities of 152.1-152.3 and the root facts of 152B. Exact (sympy).
import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name, flush=True)

t, s, u, x, y, c, b, X = sp.symbols('t s u x y c b X')
D = t**4 - sp.Rational(20, 9)*t**3 + sp.Rational(5, 3)*t**2 - sp.Rational(10, 21)*t + sp.Rational(5, 126)
P = sp.expand(126*D)
K = 630*D

# A: Lemma 152.1
pi_ = s*(s - u)*(s - 2*u)
Z0 = sp.integrate(pi_, (s, 0, t))
H0 = sp.integrate(s*pi_, (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
check("A1 H_0 = t^5/5 - 3u t^4/4 + 2u^2 t^3/3",
      sp.expand(H0 - (t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3)) == 0)
check("A2 H_0(2u) = -4u^5/15 (nonzero)", sp.expand(H0.subs(t, 2*u) + 4*u**5/15) == 0)
check("A3 J_3 + H_0 = t Z_0 (X(v3) has interpretation 0)", sp.expand(J3 + H0 - t*Z0) == 0)

# A4: the 3:2 link of 152.2(c)
raw2 = (b*(1 - c) - X) + y*X - b*(1 - c**2)/2
raw3 = (b*(1 - c) - X) + y**2*X - b*(1 - c**3)/3
check("A4a Delta_2(k_2) = b(1-c)^2/2 - (1-y)X", sp.expand(raw2 - (b*(1 - c)**2/2 - (1 - y)*X)) == 0)
check("A4b Delta_3(k_2) = b(1-c)^2(2+c)/3 - (1-y^2)X",
      sp.expand(raw3 - (b*(1 - c)**2*(2 + c)/3 - (1 - y**2)*X)) == 0)
check("A4c Delta_3 - (1+y)Delta_2 = b(1-c)^2(1+2c-3y)/6",
      sp.expand(raw3 - (1 + y)*raw2 - b*(1 - c)**2*(1 + 2*c - 3*y)/6) == 0)

# B: root facts (exact)
Pp = sp.Poly(P, t)
check("B1 D has four real roots, all in (0,1)", Pp.count_roots(0, 1) == 4 and Pp.count_roots() == 4)
r1 = sp.resultant(P, sp.expand(81*P.subs(t, (1 + 2*t)/3)), t)
check("B2 no roots xi, xi' of D with 3 xi' = 1 + 2 xi (resultant != 0)", r1 != 0)
check("B3 D(1/3) != 0 and D(-1/2) != 0 (node 0 in the link)",
      D.subs(t, sp.Rational(1, 3)) != 0 and D.subs(t, -sp.Rational(1, 2)) != 0)
r2 = sp.resultant(P, sp.expand(81*P.subs(t, (2 + 4*t)/3)), t)
check("B4 no roots xi, xi' of D with 3 xi' = 2 + 4 xi (resultant != 0): Step 6 of 152B", r2 != 0)

# C: Lemma 152.3, with x = 2u a root of D (reduce modulo D(x))
Dx = D.subs(t, x)
D1 = sp.quo(D, t - x, t)
check("C0 D = (t-x) D_1 + D(x)", sp.expand((t - x)*D1 + Dx - D) == 0)
K1 = 630*D1
M = sp.expand(-1 - x*sp.integrate(K1, (t, 0, 1)))
g = sp.gcd(sp.Poly(M, x), sp.Poly(sp.expand(126*Dx), x))
check("C1 m_1 != 0 at every root x of D: gcd(-1 - x int K_1, D(x)) = 1", g.degree() == 0)
S2 = sp.expand(sp.integrate(D1**2*(t - x), (t, 0, 1)) + x*D1.subs(t, 0)**2/25)
check("C2 isotropy condition at q = t - x is an identity modulo D(x)", sp.rem(S2, Dx, x) == 0)
check("C3 int t (t-x) D_1 t^k = 0 modulo D(x), k <= 3",
      all(sp.rem(sp.expand(sp.integrate(t*(t - x)*D1*t**k, (t, 0, 1))), Dx, x) == 0 for k in range(4)))
check("C4 int D D_1 = D_1(0)/630",
      sp.expand(sp.integrate(D*D1, (t, 0, 1)) - D1.subs(t, 0)/630) == 0)
Phi = u**4*D - D.subs(t, u)*t**2*(t - 2*u)**2
check("C5 Phi(u) = 0 and Phi(2u) = u^4 D(2u)",
      sp.expand(Phi.subs(t, u)) == 0 and sp.expand(Phi.subs(t, 2*u) - u**4*D.subs(t, 2*u)) == 0)
lam, a = sp.symbols('lam a')
l1 = -1260*a*D.subs(t, u)/u**3
E_lam = 630*D.subs(t, lam)/(l1*(lam - 2*u))
eta_f = -lam**2*(lam - 2*u)/(2*a*u)
num = sp.numer(sp.together(E_lam - eta_f))
check("C6 E(lam) = eta_f is Phi(lam) = 0 (up to a nonzero factor)",
      sp.rem(sp.expand(num), sp.expand(Phi.subs(t, lam)), lam) == 0)

print("ALL PASS" if ok else "SOME FAIL", flush=True)
print("Verdict: exact identities and exact root facts (B1-B4 hold at every root of D, real or complex).", flush=True)
print("Not tested: the hand arguments of 152A and 152B and the (alpha3) data.", flush=True)
