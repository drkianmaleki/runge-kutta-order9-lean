# Proposed by claude-fable-5-2 in session 55 of fable_math_run.py, 2026-12-11 10:58.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, y1, y2, e1, e2, e3, e4 = sp.symbols('t y1 y2 e1 e2 e3 e4')
R = sp.Rational

# ---- 1. identities of 3.2-3.4
s1, s2 = 1 - y1, 1 - y2
I2 = sp.integrate((t-1)*(t-y1), (t, y2, 1))
check('int_{y2}^1 (t-1)(t-y1) = (1-y2)^2 (2(1-y2) - 3(1-y1))/6',
      sp.expand(I2 - s2**2*(2*s2 - 3*s1)/6) == 0)
I1 = sp.integrate((t-1)*(t-y1), (t, y1, 1))
check('int_{y1}^1 (t-1)(t-y1) = -(1-y1)^3/6', sp.expand(I1 + s1**3/6) == 0)
check('Delta_2(11)/b_11 = (1-y1)^2/2',
      sp.expand((1-y1) - (1-y1**2)/2 - (1-y1)**2/2) == 0)
check('Delta_3(11)/b_11 = (1-y1)^2 (2+y1)/3',
      sp.expand((1-y1) - (1-y1**3)/3 - (1-y1)**2*(2+y1)/3) == 0)
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
check('kappa_4: int K t^k = delta_{k0} (k <= 4), K(1) = 5',
      [sp.integrate(K*t**k, (t, 0, 1)) for k in range(5)] == [1, 0, 0, 0, 0]
      and K.subs(t, 1) == 5)
check('int K t^5 != 0', sp.integrate(K*t**5, (t, 0, 1)) != 0)

# ---- 2. (Qd) and the second-node relation
Pi4 = t**4 - e1*t**3 + e2*t**2 - e3*t + e4
eqs = [sp.integrate(t*(1-t)*t**j*Pi4, (t, 0, 1)) for j in range(3)]
sol = sp.solve(eqs, [e2, e3, e4], dict=True)
check('(Qd) leaves a one-parameter family of quartics', len(sol) == 1)
Pi = sp.expand(Pi4.subs(sol[0]))
PA = sp.Poly(Pi, e1)
check('the family is linear in e1', PA.degree() == 1)
Bc, A0 = PA.all_coeffs()                       # Pi = Bc*e1 + A0
ev = lambda ex, v: sp.expand(ex.subs(t, v))
yy = (3*y1 - 1)/2
det = sp.expand(ev(A0, y1)*ev(Bc, yy) - ev(A0, yy)*ev(Bc, y1))
qpoly, rem = sp.div(sp.Poly(det, y1), sp.Poly(y1 - 1, y1))
check('(y1 - 1) divides the eliminant', rem.is_zero)
print('eliminant/(y1-1) =', sp.factor(qpoly.as_expr()), flush=True)
print('degree:', qpoly.degree(), flush=True)

mp.mp.dps = 50
roots = sp.real_roots(qpoly)
print('number of real roots y1:', len(roots), flush=True)
admissible = 0
seen = []
for r in roots:
    rv = mp.mpf(sp.N(r, 50))
    if any(abs(rv - s) < mp.mpf(10)**(-30) for s in seen):
        continue
    seen.append(rv)
    Bv = mp.mpf(sp.N(ev(Bc, r), 50)); Av = mp.mpf(sp.N(ev(A0, r), 50))
    if abs(Bv) < mp.mpf(10)**(-30):
        print('y1 =', mp.nstr(rv, 20), ': degenerate (coefficient of e1 vanishes)', flush=True)
        continue
    e1v = -Av/Bv
    coeffs = [mp.mpf(sp.N(c, 50)) for c in sp.Poly(Pi.subs(e1, sp.Float(str(e1v), 50)), t).all_coeffs()]
    rts = mp.polyroots(coeffs, maxsteps=500, extraprec=400)
    y2v = (3*rv - 1)/2
    hit1 = min(abs(z - rv) for z in rts); hit2 = min(abs(z - y2v) for z in rts)
    check('y1 = %s: y1 and (3y1-1)/2 are roots of Pi_4' % mp.nstr(rv, 12),
          hit1 < mp.mpf(10)**(-25) and hit2 < mp.mpf(10)**(-25))
    real = all(abs(mp.im(z)) < mp.mpf(10)**(-25) for z in rts)
    nodes = [mp.mpf(0)] + sorted(mp.re(z) for z in rts) + [mp.mpf(1)]
    sep = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
    print('  interior nodes:', [mp.nstr(z, 20) for z in rts], flush=True)
    if not real or sep < mp.mpf(10)**(-20):
        print('  NOT admissible (complex or coinciding nodes)', flush=True)
        continue
    V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
    for k in range(6):
        rhs[k] = mp.mpf(1)/(k + 1)
        for j in range(6):
            V[k, j] = nodes[j]**k
    w = mp.lu_solve(V, rhs)
    err = max(abs(sum(w[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1))
              for k in (6, 7, 8))
    check('  rule on these six nodes is exact to degree 8', err < mp.mpf(10)**(-25))
    print('  nodes  :', [mp.nstr(z, 15) for z in nodes], flush=True)
    print('  weights:', [mp.nstr(w[j], 15) for j in range(6)], flush=True)
    if min(abs(w[j]) for j in range(6)) > mp.mpf(10)**(-20):
        admissible += 1
        print('  ADMISSIBLE: y1 = %s, y2 = %s' % (mp.nstr(rv, 20), mp.nstr(y2v, 20)), flush=True)
    else:
        print('  NOT admissible (a zero weight)', flush=True)
print('RESULT: %d admissible node sets with y2 = (3 y1 - 1)/2' % admissible, flush=True)
print('ALL PASS' if OK else 'SOME FAIL', flush=True)
