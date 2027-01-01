# Proposed by claude-fable-5-2 in session 81 of fable_math_run.py, 2026-12-11 17:33.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, l0, l1, c6, c7, c8, Y8, a86, a87 = sp.symbols('t u l0 l1 c6 c7 c8 Y8 a86 a87')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def pi_(z): return z*(z - u)*(z - 2*u)
def P(z): return -z**2*(z - 2*u)/(2*u)
def G1(z): return z**5/5 - 3*u*z**4/4 + 2*u**2*z**3/3
nu = 2*u**4/(15*D(2*u))
def lam(z): return l0 + l1*z
def Theta(z): return G1(z) + (z - 2*u)*lam(z)*P(z) + nu*z*D(z)
def Rf(z): return 2*u*(G1(z) + nu*z*D(z))/(z**2*(z - 2*u)**2)

out("F1 G_1' = t*pi(t)", sp.expand(sp.diff(G1(t), t) - t*pi_(t)) == 0)
num = sp.numer(sp.together(Theta(t)))
out("F2 Theta(0) = Theta(2u) = 0, Theta'(0) = 5 nu/126, deg Theta <= 5",
    sp.simplify(Theta(0)) == 0 and sp.simplify(Theta(2*u)) == 0 and
    sp.simplify(sp.diff(Theta(t), t).subs(t, 0) - 5*nu/126) == 0 and
    sp.Poly(sp.expand(num), t).degree() <= 5)
out("F3 Theta = (t-2u) P (lambda - R)",
    sp.simplify(Theta(t) - (t - 2*u)*P(t)*(lam(t) - Rf(t))) == 0)
sol = sp.solve([lam(u) - Rf(u), lam(c6) - Rf(c6)], [l0, l1], dict=True)[0]
coll = (c6 - u)*(Rf(c7) - Rf(u)) - (c7 - u)*(Rf(c6) - Rf(u))
out("F4 with lambda through (u,R(u)),(c6,R(c6)): (c6-u)(lambda(c7)-R(c7)) = -collinearity",
    sp.simplify((lam(c7) - Rf(c7)).subs(sol)*(c6 - u) + coll) == 0)

z8 = (u/2)*(c8 - 2*u)*(Y8 - P(c8))
s8 = sp.solve([a86*pi_(c6) + a87*pi_(c7) - z8,
               a86*(c6 - c8)*pi_(c6) + a87*(c7 - c8)*pi_(c7)], [a86, a87], dict=True)[0]
A6, A7 = s8[a86], s8[a87]
out("F5 row 8: a_86 pi(c6) = zeta_8 (c7-c8)/(c7-c6), a_87 pi(c7) = zeta_8 (c8-c6)/(c7-c6)",
    sp.simplify(A6*pi_(c6) - z8*(c7 - c8)/(c7 - c6)) == 0 and
    sp.simplify(A7*pi_(c7) - z8*(c8 - c6)/(c7 - c6)) == 0)
lhs = A6*c6*pi_(c6) + A7*c7*pi_(c7) - (G1(c8) + (c8 - 2*u)*lam(c8)*Y8 + nu*c8*D(c8))
rhs = (c8 - 2*u)*(u*c8/2 - lam(c8))*(Y8 - P(c8)) - Theta(c8)
out("F6 row 8 of (E_1): residual = (c8-2u)(u c8/2 - lambda(c8)) rho_8 - Theta(c8)",
    sp.simplify(lhs - rhs) == 0)
orth = [sp.integrate(sp.expand(t*D(t)*t**k), (t, 0, 1)) for k in range(4)]
out("F7 tD orthogonal to P_3, D(1) = 1/126, D(0) = 5/126",
    all(o == 0 for o in orth) and D(1) == R(1, 126) and D(0) == R(5, 126))
out("F8 P(u) = u^2/2 (row 3 has Y = P(c)) and P(0) = P(2u) = 0",
    sp.simplify(P(u) - u**2/2) == 0 and P(0) == 0 and sp.simplify(P(2*u)) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
