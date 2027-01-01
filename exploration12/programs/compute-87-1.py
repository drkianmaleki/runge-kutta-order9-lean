# Proposed by claude-fable-5-2 in session 87 of fable_math_run.py, 2026-12-16 09:58.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
a = 2*u
def K4(p, q):
    return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))

# ---- Part A: facts (F3) and (Rad)
out("L1 Uhat(1) = 0", sp.expand(Uh.subs(t, 1)) == 0)
out("L2 int t*Uhat*t^k = (2u)^(k+1) for k <= 3, and int Uhat = 1 - eps",
    all(sp.expand(sp.integrate(Uh*t**(k + 1), (t, 0, 1)) - a**(k + 1)) == 0 for k in range(4))
    and sp.expand(sp.integrate(Uh, (t, 0, 1)) - 1 + eps) == 0)
M = sp.Matrix(4, 5, lambda k, j: sp.integrate(t**(j + 1 + k), (t, 0, 1)))
out("L3 quintics vanishing at 0 and orthogonal to P_3 form a line spanned by t*D",
    M.rank() == 4 and all(sp.integrate(t*D(t)*t**k, (t, 0, 1)) == 0 for k in range(4)))

# ---- Part B: Lemma 87.1 on synthetic exact data (n = 8)
nodes = [R(0), R(1, 3), R(1, 7), R(2, 5), R(3, 5), R(5, 7), R(4, 5), R(8, 9), R(10, 11)]
a0 = nodes[1]
Pi = sp.Poly(sp.prod([t - n for n in nodes]), t)
dPi = Pi.diff(t)
def lock_rank(L, U, v):
    m = [R(0)]*4
    for n in nodes[2:]:
        w = sp.sympify(L).subs(t, n)*n*U.subs(t, n)/(v.subs(t, n)*dPi.eval(n))
        m = [m[k] + w*n**k for k in range(4)]
    return sp.Matrix([m, [a0**k for k in range(4)]]).rank()
c3 = t**3 - t + 2
v2 = (t - 3)*(2*t + 1)
tests = [("A: v | U, deg R = 3, L linear", t - 2, v2*(t**2 + t + 3), v2, 1),
         ("B: L, v share the root 3, v/(t-3) | U", t - 3, (2*t + 1)*c3, v2, 1),
         ("B2: v = (t-3)^2, L = t-3, U simple zero at 3", t - 3, (t - 3)*c3, (t - 3)**2, 1),
         ("C: L constant, v linear, deg R = 4", 1, (t - 3)*c3, t - 3, 1),
         ("N1: generic U", t - 2, t**4 + t + 1, v2, 2),
         ("N2: v | U but deg R = 4 with L linear", t - 2, (t - 3)*c3, t - 3, 2),
         ("N3: one root of v not in L*U", t - 2, (2*t + 1)*c3, v2, 2),
         ("N4: double root of v, simple zero of U", t - 2, (t - 3)*c3, (t - 3)**2, 2)]
good = True
for name, L, U, v, want in tests:
    r = lock_rank(L, U, v)
    hit = (r <= 1) if want == 1 else (r == 2)
    good = good and hit
    print("   ", name, ": rank", r, "(expected", "<= 1" if want == 1 else "2", ")", flush=True)
out("L4 Lemma 87.1: point mass at a exactly when v | L*U and deg R <= n-4-deg L  [exact]", good)

# ---- Part C: E_inf(u) of Proposition 87B (sigma = infinity)
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
Q1u = sp.expand(Q1.subs(t, u))
Gn = sp.expand(u**2*Q1 - Q1u*t*(2*u - t))          # = 2u*Q1(u)*G(t)
Gq, rG = sp.div(Gn, t - u, t)
Gq = sp.expand(Gq)
out("L5 G(u) = 0 and G/(t-u) is a quadratic in t", sp.expand(rG) == 0 and sp.degree(Gq, t) == 2)
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t)
                + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))   # 60u D(2u) Theta_0
Th1 = sp.expand((t - u)*(t - a)*(2*u*t**2 - t**3))                       # 2u (t-u)(t-2u) P
out("L6 Theta_0(u) = 0 identically", sp.expand(Th0.subs(t, u)) == 0)
r0 = sp.Poly(sp.prem(Th0, Gq, t), t)
r1 = sp.Poly(sp.prem(Th1, Gq, t), t)
E = sp.Poly(sp.expand(r0.coeff_monomial(1)*r1.coeff_monomial(t)
                      - r0.coeff_monomial(t)*r1.coeff_monomial(1)), u)
print("    raw degree of E_inf in u:", E.degree(), flush=True)
gc = sp.Poly(Gq, t).all_coeffs()
cand = 0
if E.is_zero:
    print("RESULT: E_inf vanishes identically: rows 6, 7 do not constrain u (inspect by hand)", flush=True)
else:
    for f in (u, D2, gc[0], Q1u, D(1 - a)):
        fp = sp.Poly(sp.expand(f), u)
        while True:
            g = sp.gcd(E, fp)
            if g.degree() <= 0:
                break
            E = sp.quo(E, g)
    Es = E.sqf_part()
    print("    degree after removing the factors u, D(2u), lc(Gq), Q1(u), D(1-2u):", Es.degree(), flush=True)
    ivs = Es.intervals(eps=R(1, 10**30))
    print("    number of real roots:", len(ivs), flush=True)
    for (lo, hi), _ in ivs:
        u0 = (lo + hi)/2
        g2, g1, g0 = [sp.N(c.subs(u, u0), 40) for c in gc]
        disc = g1**2 - 4*g2*g0
        if disc <= 0:
            print("    u =", sp.N(u0, 20), ": c_6, c_7 not real and distinct", flush=True)
            continue
        c6 = (-g1 - sp.sqrt(disc))/(2*g2)
        c7 = (-g1 + sp.sqrt(disc))/(2*g2)
        uu = sp.N(u0, 40)
        adm = all(min(abs(c), abs(c - uu), abs(c - 2*uu)) > sp.Float('1e-15') for c in (c6, c7))
        cand += 1 if adm else 0
        print("    u =", sp.N(u0, 20), " c_6, c_7 =", sp.N(c6, 20), sp.N(c7, 20),
              " admissible (real, distinct, not in {0,u,2u}):", adm, flush=True)
    print("RESULT: (Z12-sigma) with sigma = infinity has", cand,
          "admissible roots u of E_inf [E_inf and isolation exact; c_6, c_7 at 40 digits];",
          "a list for session 88, not a decision (0 would close this sub-case)", flush=True)
print("VERDICT: algebra of 87.1 and of the closing devices confirmed [exact]; no leaf is decided" if ok_all
      else "VERDICT: an identity failed; see the FAIL lines", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
