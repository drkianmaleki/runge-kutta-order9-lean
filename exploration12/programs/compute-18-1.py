# Proposed by claude-fable-5-2 in session 18 of fable_math_run.py, 2026-12-10 08:50.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools
import sympy as sp
from mpmath import mp, polyroots

t, x, y, w, s, r, a = sp.symbols('t x y w s r a')
Dp = lambda z: 126*z**4 - 280*z**3 + 210*z**2 - 60*z + 5      # 126 * D

# Part 1: Radau quartic
assert all(sp.integrate(t*Dp(t)*t**k, (t, 0, 1)) == 0 for k in range(4))
print('Part 1 OK: t*D(t) orthogonal to cubics; D irreducible over Q:',
      sp.Poly(Dp(t), t).is_irreducible)

# Part 2: elimination in Theorem 18A (m >= 3) = Theorem 14B
sol = sp.solve([r/2 + a - s**2/2, r/3 + a - s**3/3], [r, a], dict=True)[0]
E3 = sp.factor((r/4 + a - s**4/4).subs(sol))
assert sp.expand(E3 + s**2*(s - 1)**2/4) == 0
print('Part 2 OK:', E3)

# Part 3: Lemma 18.1
ev = lambda z: [z**k for k in range(4)]
Iv = lambda z: [(1 - z**(k + 1))/sp.Integer(k + 1) for k in range(4)]
H = sp.Matrix([ev(x), ev(y), Iv(y), Iv(w)]).det()
print('factor(H) =', sp.factor(H))
h = 4*(x - y)**2 - 3*(x - y)*(1 + w - 2*y) + 2*(1 - y)*(w - y)
ratio = sp.cancel(H/((x - y)*(w - y)**2*(1 - y)**2*(1 - w)*h))
print('18.1(b): H / [(x-y)(w-y)^2(1-y)^2(1-w) h] =', ratio)
assert ratio.is_number and ratio != 0
H2 = sp.Matrix([ev(x)[:3], Iv(x)[:3], Iv(y)[:3]]).det()
assert sp.expand(H2 - (1 - x)**2*(1 - y)*(y - x)**2/6) == 0
print('18.1(a) OK')

# Part 4: Table T, numerically and exactly
mp.dps = 40
xi = sorted(z.real for z in polyroots([126, -280, 210, -60, 5],
                                      maxsteps=200, extraprec=200))
print('roots of D:', [mp.nstr(v, 10) for v in xi])
wstar = lambda X, Y: Y + (X - Y)*(3*(1 - Y) - 4*(X - Y))/(2*(1 - Y) - 3*(X - Y))
worst = None
for i, j in itertools.permutations(range(4), 2):
    ws = wstar(xi[i], xi[j])
    gap = min(abs(ws - xi[k]) for k in range(4) if k not in (i, j))
    print('x = xi_%d, y = xi_%d: w* = %s, gap = %s'
          % (i + 1, j + 1, mp.nstr(ws, 8), mp.nstr(gap, 6)))
    worst = gap if worst is None else min(worst, gap)
print('minimal gap:', mp.nstr(worst, 8))

D1 = sp.cancel((Dp(y) - Dp(x))/(y - x))          # other three roots, in y
D2 = sp.cancel((D1.subs(y, w) - D1)/(w - y))     # remaining two roots, in w
R1 = sp.resultant(sp.expand(h), sp.expand(D2), w)
R2 = sp.resultant(sp.expand(R1), sp.expand(D1), y)
g = sp.gcd(sp.Poly(R2, x), sp.Poly(Dp(x), x))
print('exact: degree of gcd(R2, D) =', g.degree())
assert g.degree() == 0 and worst > mp.mpf('0.05')
print('Part 4 OK: h != 0 at all 24 ordered triples of distinct Radau nodes')
