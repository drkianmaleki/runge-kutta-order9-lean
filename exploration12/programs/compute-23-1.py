# Proposed by claude-fable-5-2 in session 23 of fable_math_run.py, 2026-12-10 10:08.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

t, x, y, s, b, g = sp.symbols('t x y s b g')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# Part 1: Fact N and N'
rts = sp.real_roots(sp.Poly(D, t))
assert len(rts) == 4 and all(0 < sp.N(r) < 1 for r in rts)
print('roots of D:', [sp.N(r, 8) for r in rts])
res1 = sp.resultant(D, D.subs(t, (3*t - 1)/2), t)   # x, y both roots, y = (3x-1)/2
res2 = sp.resultant(D, D.subs(t, 3*t/2), t)         # two roots with ratio 3/2
print('resultant N :', res1)
print('resultant N\':', res2)
assert res1 != 0 and res2 != 0
assert D.subs(t, R(1, 3)) != 0      # y = 0  <->  x = 1/3
assert D.subs(t, R(-1, 2)) != 0     # x = 0  ->   y = -1/2
P = sp.expand(126*D)
signs = [(q, sp.sign(P.subs(t, q))) for q in
         (R(13, 100), R(15, 100), R(41, 100), R(42, 100),
          R(72, 100), R(73, 100), R(94, 100), R(95, 100))]
print('sign table:', signs)
assert [sg for _, sg in signs] == [1, -1, -1, 1, 1, -1, -1, 1]
print('Part 1 OK')

# Part 2: Lemma 23.1
G = lambda r, z: (1 - z) - (1 - z**r)/r
e2 = (x - 1)*s + b*G(2, y)
e3 = (x**2 - 1)*s + b*G(3, y)
e4 = (x**3 - 1)*s + b*G(4, y)
s0 = sp.solve(e2, s)[0]
rel = sp.factor(sp.simplify(e3.subs(s, s0)))
print('Delta_3(k_1) after Delta_2(k_1) = 0:', rel)
assert sp.simplify(rel - b*(1 - y)**2*(2*y + 1 - 3*x)/6) == 0
x0 = (2*y + 1)/3
d4 = sp.simplify(e4.subs(s, s0).subs(x, x0))
assert sp.simplify(d4 - b*(1 - y)**4/36) == 0
print('Part 2 OK')

# Part 3: Proposition 23C(d) through the column quadrature
I = lambda f, z: sp.integrate(f, (t, z, 1))
f2 = (t - g)*(t - 1)
f3 = (t - g)*(t - 1)**2
sol = sp.solve(sp.Eq(I(f2, y), 0), g)
print('gamma from I_y((t-gamma)(t-1)) = 0:', sol)
assert len(sol) == 1 and sp.simplify(sol[0] - (2*y + 1)/3) == 0
assert sp.simplify(-I(f3, y).subs(g, sol[0]) - (1 - y)**4/36) == 0
print('Part 3 OK')
