# Proposed by claude-fable-5-2 in session 60 of fable_math_run.py, 2026-12-11 12:11.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools
import sympy as sp
from mpmath import mp, mpf

R = sp.Rational
OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, g, h, y1, y2, y3, X, B = sp.symbols('t g h y1 y2 y3 X B')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# 1. right Radau (Lemma 60.1)
q3, q2, q1, q0 = sp.symbols('q3 q2 q1 q0')
q = t**4 + q3*t**3 + q2*t**2 + q1*t + q0
eqs = [sp.integrate((t - 1)*q*t**k, (t, 0, 1)) for k in range(4)]
M = sp.Matrix([[sp.diff(e, v) for v in (q3, q2, q1, q0)] for e in eqs])
check('1a the system for q is nonsingular', M.det() != 0)
sol = sp.solve(eqs, [q3, q2, q1, q0], dict=True)[0]
check('1b q(t) = D(1 - t)',
      sp.expand(q.subs(sol) - D.subs(t, 1 - t)) == 0)
r2, r1, r0 = sp.symbols('r2 r1 r0')
r = t**3 + r2*t**2 + r1*t + r0
eqs2 = [sp.integrate(t*(t - 1)*r*t**k, (t, 0, 1)) for k in range(4)]
check('1c no five-node rule of degree 8 contains both 0 and 1',
      sp.linsolve(eqs2, [r2, r1, r0]) == sp.EmptySet)

# 2. D irreducible with four roots in (0,1)
PD = sp.Poly(126*D, t, domain='QQ')
check('2a 126 D is irreducible over Q', PD.is_irreducible)
check('2b D has four real roots in (0,1)', PD.count_roots(0, 1) == 4)

# 3. algebra of Lemma 60.3
check('3a -int_{y1}^1 (t-1) = (1-y1)^2/2',
      sp.expand(-sp.integrate(t - 1, (t, y1, 1)) - (1 - y1)**2/2) == 0)
e1 = X*(y1 - 1) - B*sp.integrate(t - 1, (t, y2, 1))
e2 = X*(y1**2 - 1) - B*sp.integrate(t**2 - 1, (t, y2, 1))
check('3b second-node relation',
      sp.expand(e2 - (y1 + 1)*e1 - B*(1 - y2)**2*(2*y2 - 3*y1 + 1)/6) == 0)
aa, bb, hh = 1 - y1, 1 - y2, 1 - y3
I3 = sp.integrate((t - 1)*(t - y1)*(t - y2), (t, y3, 1))
check('3c (E3) in the form 3h^2 - 4(a+b)h + 6ab',
      sp.expand(I3 + hh**2*(6*aa*bb - 4*(aa + bb)*hh + 3*hh**2)/12) == 0)

# 4. (R1)
res1 = sp.resultant(D, D.subs(t, R(3, 2)*t), t)
print('INFO  Res(D(t), D(3t/2)) =', res1, flush=True)
check('4  (R1): no two roots of D in ratio 3:2', res1 != 0)

# 5. (R2), exact
E1, E2 = R(20, 9), R(5, 3)
s = E1 - g - h
p = E2 - (g + h)*s - g*h
G = sp.expand(3*h**2 - 4*s*h + 6*p)
Rh = sp.Poly(sp.resultant(G, D.subs(t, g), g), h, domain='QQ')
gc = sp.gcd(Rh, sp.Poly(126*D.subs(t, h), h, domain='QQ'))
print('INFO  deg Res_g(G, D(g)) =', Rh.degree(), ' gcd with D:', gc.as_expr(),
      flush=True)
check('5  (R2): G != 0 on all roots (gcd is constant)', gc.degree() == 0)

# 6. tables at 50 digits
mp.dps = 50
xi = sorted(mpf(sp.N(rt, 60)) for rt in sp.Poly(D, t).nroots(n=60))
print('INFO  roots of D:', [mp.nstr(x, 15) for x in xi], flush=True)
rat = [xi[j]/xi[i] for i in range(4) for j in range(4) if i != j]
print('INFO  min |ratio - 3/2| = ',
      mp.nstr(min(abs(x - mpf(3)/2) for x in rat), 10), flush=True)
vals = []
for (i, j) in itertools.combinations(range(4), 2):
    for k in range(4):
        if k in (i, j):
            continue
        a_, b_, h_ = xi[i], xi[j], xi[k]
        Gv = 3*h_**2 - 4*(a_ + b_)*h_ + 6*a_*b_
        l = [n for n in range(4) if n not in (i, j, k)][0]
        ya, yb, y4 = 1 - a_, 1 - b_, 1 - xi[l]
        E4 = 6*ya*yb - 4*(ya + yb)*y4 + 3*y4**2
        vals.append(abs(Gv))
        print('INFO  {a,b} = xi%d,xi%d  h = xi%d  G = %s   (E4) = %s'
              % (i + 1, j + 1, k + 1, mp.nstr(Gv, 12), mp.nstr(E4, 12)),
              flush=True)
print('INFO  min |G| =', mp.nstr(min(vals), 12), flush=True)
check('6  numeric: min |G| > 1e-6 over the 12 cases', min(vals) > mpf('1e-6'))

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
