# Proposed by claude-fable-5-2 in session 19 of fable_math_run.py, 2026-12-10 09:05.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools
import sympy as sp
from mpmath import mp, polyroots

t, x, y, w, g, c = sp.symbols('t x y w g c')

# Part 1: Lemma 19.2
I0 = sp.integrate((t - g)*(t - 1), (t, x, 1))
assert sp.expand(I0 - (1 - x)**2*(3*g - 1 - 2*x)/6) == 0
gs = (1 + 2*x)/3
for k in range(3):
    lhs = sp.integrate(t**k, (t, x, 1))
    rhs = (1 - x)*(sp.Rational(3, 4)*gs**k + sp.Rational(1, 4))
    assert sp.expand(lhs - rhs) == 0
assert sp.expand(sp.integrate((t - gs)**2*(t - 1), (t, x, 1)) + (1 - x)**4/36) == 0
print('Part 1 OK')

# Part 2: m1*m3 = m2^2 forces c = 0
assert sp.expand((c**2/2)*(c**4/4) - (c**3/3)**2 - c**6/72) == 0
print('Part 2 OK')

# Part 3: no two Radau nodes are the Gauss nodes of [third, 1]
mp.dps = 40
xi = sorted(z.real for z in polyroots([126, -280, 210, -60, 5],
                                      maxsteps=200, extraprec=200))
worst = None
for i, j in itertools.combinations(range(4), 2):
    for k in range(4):
        if k in (i, j):
            continue
        e1 = abs(xi[i] + xi[j] - 1 - xi[k])
        e2 = abs((xi[i] - xi[j])**2 - (1 - xi[k])**2/3)
        m_ = max(e1, e2)
        print('pair (%d,%d), third %d: sum defect %s, width defect %s'
              % (i + 1, j + 1, k + 1, mp.nstr(e1, 6), mp.nstr(e2, 6)))
        worst = m_ if worst is None else min(worst, m_)
assert worst > mp.mpf('0.01')
print('Part 3 OK, minimal defect', mp.nstr(worst, 6))

# Part 4: z = 3, b_1 = 0.  B-nodes = roots of N = P5 + lam*P4 (shifted Legendre).
P4 = sp.expand(sp.legendre(4, 2*t - 1))
P5 = sp.expand(sp.legendre(5, 2*t - 1))
def dd1(f):
    return sp.cancel((f.subs(t, y) - f.subs(t, x))/(y - x))
def dd2(f):
    f1 = dd1(f)
    return sp.cancel((f1.subs(y, w) - f1)/(w - y))
F = sp.expand(dd1(P5)*P4.subs(t, x) - dd1(P4)*P5.subs(t, x))
E0 = sp.expand(dd2(P5)*P4.subs(t, x) - dd2(P4)*P5.subs(t, x))
d, L = x - y, 1 - y
wst = y + d*(3*L - 4*d)/(2*L - 3*d)
E = sp.expand(sp.numer(sp.together(E0.subs(w, wst))))
R = sp.Poly(sp.resultant(E, F, y), x)
print('deg R =', R.degree(), '; R identically zero:', R.is_zero)
assert not R.is_zero
P4x = sp.Poly(P4.subs(t, x), x)
while sp.gcd(R, P4x).degree() > 0:          # drop the spurious branch lam = infinity
    R = sp.quo(R, sp.gcd(R, P4x))
Rsf = sp.quo(R, sp.gcd(R, R.diff(x)))
print('squarefree part: degree', Rsf.degree(), ', real roots', Rsf.count_roots())
found = 0
for x0 in Rsf.nroots(n=40, maxsteps=500):
    if abs(sp.im(x0)) > 1e-25:
        continue
    x0 = sp.re(x0)
    for y0 in sp.Poly(F.subs(x, x0), y).nroots(n=40, maxsteps=500):
        if abs(sp.im(y0)) > 1e-25:
            continue
        y0 = sp.re(y0)
        scale = sum(abs(cf) for cf in sp.Poly(E.subs(x, x0), y).all_coeffs())
        if abs(E.subs({x: x0, y: y0})) > 1e-20*scale:
            continue
        w0 = wst.subs({x: x0, y: y0})
        lam0 = -P5.subs(t, x0)/P4.subs(t, x0)
        N0 = sp.Poly(P5 + lam0*P4, t)
        chk = max(abs(N0.eval(v)) for v in (x0, y0, w0))
        nodes = [sp.re(r) for r in N0.nroots(n=20)]
        found += 1
        print('lam = %s; theta-node %s, other top node %s, third %s; residual %s'
              % (sp.N(lam0, 12), sp.N(x0, 12), sp.N(y0, 12), sp.N(w0, 12), sp.N(chk, 3)))
        print('     all five nodes:', [sp.N(v, 10) for v in sorted(nodes)])
print('Part 4: number of real candidate triples =', found)
