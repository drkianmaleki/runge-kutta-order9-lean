# Proposed by claude-fable-5-2 in session 32 of fable_math_run.py, 2026-12-10 12:15.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

t, x = sp.symbols('t x')
R = sp.Rational
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D

# (i) K reproduces evaluation at 0 on polynomials of degree <= 4
check('int K t^m = 0^m for m <= 4',
      all(sp.integrate(K*t**m, (t, 0, 1)) == (1 if m == 0 else 0) for m in range(5)))
check('K(0) = 25, K(1) = 5', K.subs(t, 0) == 25 and K.subs(t, 1) == 5)

# (ii) full reproducing kernel of P_4 on [0,1] from the Hilbert matrix
G = sp.Matrix(5, 5, lambda i, j: R(1, i + j + 1))
Gi = G.inv()
K4 = sum(Gi[i, j]*x**i*t**j for i in range(5) for j in range(5))
check('K4 reproduces: int K4(x,t) t^m dt = x^m',
      all(sp.expand(sp.integrate(K4*t**m, (t, 0, 1)) - x**m) == 0 for m in range(5)))
check('K4(0,t) = 630 D(t)', sp.expand(K4.subs(x, 0) - K) == 0)
check('K4(x,1) = 630 D(1-x)', sp.expand(K4.subs(t, 1) - 630*D.subs(t, 1 - x)) == 0)

# (iii) D(t) and D(1-t) are coprime
D1 = sp.expand(D.subs(t, 1 - t))
g = sp.gcd(sp.Poly(D, t), sp.Poly(D1, t))
res = sp.resultant(D, D1, t)
print('gcd =', g.as_expr(), '; resultant =', res)
check('gcd(D(t), D(1-t)) = 1', g.degree() == 0 and res != 0)

# (iv) the Legendre form behind (iii): t D(t) is proportional to L5 + L4 (shifted Legendre)
L4 = sp.expand(sp.legendre(4, 2*t - 1))
L5 = sp.expand(sp.legendre(5, 2*t - 1))
check('t D(t) = (L5 + L4)/252', sp.expand(t*D - (L5 + L4)/252) == 0)

print('ALL PASS' if all(ok) else 'SOME FAIL')
