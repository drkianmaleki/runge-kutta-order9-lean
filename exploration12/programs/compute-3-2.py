# Proposed by claude-fable-5-2 in session 3 of fable_math_run.py, 2026-12-09 11:14.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
x, s, xi = sp.symbols('x s xi'); R = sp.Rational
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
I = sp.integrate((s*D.subs(x, s)), (s, 0, x))
print("(a) I - x^2 (x-1) D'/24 =", sp.expand(I - x**2*(x - 1)*sp.diff(D, x)/24))
print("int_0^1 D =", sp.integrate(D, (x, 0, 1)), "(expected 1/630)")
print("x D orthogonal to P_3:", [sp.integrate(x*D*x**k, (x, 0, 1)) for k in range(4)])
Lk = sp.cancel((D - D.subs(x, xi))/(x - xi))            # equals D/(x - xi_k) when D(xi_k) = 0
J = sp.integrate(sp.expand(x*Lk), (x, 0, 1))            # = w_k D'(xi_k) at a root xi_k
expr = sp.expand(xi*(1 - xi)*sp.diff(D, x).subs(x, xi)*J - R(1, 15876))
print("(b) remainder mod D(xi):", sp.rem(expr, D.subs(x, xi), xi))
