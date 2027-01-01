# Proposed by claude-fable-5-2 in session 48 of fable_math_run.py, 2026-12-10 18:03.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
t, w, y, a0 = sp.symbols('t w y a0')
e1, e2, y3, y4 = sp.symbols('e1 e2 y3 y4')
R = sp.Rational

# ---------- A: functionals on cubics vanishing at 1
om, p = 1 - w, 1 - y
I1 = sp.integrate(sp.expand((t - 1)*(t - w)), (t, y, 1))
I2 = sp.integrate(sp.expand((t - 1)*(t - w)**2), (t, y, 1))
check('A1 I_y((t-1)(t-w)) = -p^2 (3 om - 2p)/6',
      sp.expand(I1 + p**2*(3*om - 2*p)/6) == 0)
check('A2 I_y((t-1)(t-w)^2) = -p^2 (6 om^2 - 8 om p + 3 p^2)/12',
      sp.expand(I2 + p**2*(6*om**2 - 8*om*p + 3*p**2)/12) == 0)
check('A3 6X^2 - 8X + 3 has negative discriminant',
      sp.discriminant(6*t**2 - 8*t + 3, t) < 0)
random.seed(48)
good = True
for _ in range(3):
    xs = []
    while len(xs) < 8:
        v = R(random.randint(-40, 40), random.randint(1, 9))
        if v not in xs:
            xs.append(v)
    V = sp.Matrix(7, 8, lambda i, j: xs[j]**i)
    ns = V.nullspace()
    dP = [sp.prod([xs[i] - xs[l] for l in range(8) if l != i]) for i in range(8)]
    good = good and len(ns) == 1 and len({ns[0][i]*dP[i] for i in range(8)}) == 1
check('A4 eight nodes, degree <= 6 killed: the row is a multiple of 1/Pi\'', good)

# ---------- B: the closed test of Theorem 48B
quad = t**2 - e1*t + e2
F4 = 3*y4**2 - 4*e1*y4 + 6*e2
F3 = 3*y3**2 - 4*e1*y3 + 6*e2 + 2*y3 + 1 - 2*e1
E4i = sp.integrate(sp.expand(t*quad), (t, 0, y4))
E3i = sp.integrate(sp.expand((1 - t)*quad), (t, y3, 1))
check('B1 (E4) = y4^2 F4/12', sp.expand(E4i - y4**2*F4/12) == 0)
check('B2 (E3) = (1-y3)^2 F3/12', sp.expand(E3i - (1 - y3)**2*F3/12) == 0)
zq = 2*t - 1
quart = 21*zq**4 + 7*a0*zq**3 - 14*zq**2 - 3*a0*zq + 1
check('B3 the quartic pi_4 + a0 pi_3 is orthogonal to quadratics for t(1-t)',
      all(sp.expand(sp.integrate(sp.expand(t**(k + 1)*(1 - t)*quart), (t, 0, 1))) == 0
          for k in range(3)))
Ok = [sp.expand(sp.integrate(sp.expand(t**(k + 1)*(1 - t)*quad*(t - y3)*(t - y4)),
                             (t, 0, 1))) for k in range(3)]
den = 4*y3 + 2 - 4*y4
e1s = (3*y3**2 + 2*y3 + 1 - 3*y4**2)/den
e2s = (4*y4*e1s - 3*y4**2)/6
check('B4 (e1, e2) solved from (E3), (E4)',
      sp.cancel(F3.subs({e1: e1s, e2: e2s})) == 0
      and sp.cancel(F4.subs({e1: e1s, e2: e2s})) == 0)
N = []
for k in range(3):
    num, d_ = sp.fraction(sp.cancel(sp.together(Ok[k].subs({e1: e1s, e2: e2s}))))
    num = sp.Poly(sp.expand(num), y3, y4)
    N.append(num.primitive()[1])
    print('   N%d: total degree %d, %d terms' % (k, N[k].total_degree(),
          len(N[k].terms())), flush=True)

def elim(var, other):
    r1 = sp.resultant(N[0].as_expr(), N[1].as_expr(), var)
    r2 = sp.resultant(N[0].as_expr(), N[2].as_expr(), var)
    r3 = sp.resultant(N[1].as_expr(), N[2].as_expr(), var)
    g = sp.gcd(sp.gcd(sp.Poly(r1, other), sp.Poly(r2, other)), sp.Poly(r3, other))
    return g, (r1 != 0 and r2 != 0 and r3 != 0)
g4, nz4 = elim(y3, y4)
print('   eliminant in y4: degree', g4.degree(), ':', sp.factor(g4.as_expr()), flush=True)
g3, nz3 = elim(y4, y3)
print('   eliminant in y3: degree', g3.degree(), ':', sp.factor(g3.as_expr()), flush=True)
check('B5 no resultant vanishes identically', nz4 and nz3)

def real_roots_of(g, var):
    if g.is_zero or g.degree() <= 0:
        return []
    sq = sp.Poly(sp.sqf_part(g.as_expr()), var)
    return [sp.N(r_, 60) for r_ in sp.real_roots(sq)]
survivors = []
if nz4 and nz3:
    r3s, r4s = real_roots_of(g3, y3), real_roots_of(g4, y4)
    print('   real candidates: %d values of y3, %d values of y4'
          % (len(r3s), len(r4s)), flush=True)
    for a_ in r3s:
        for b_ in r4s:
            small = True
            for Nk in N:
                val = abs(sp.N(Nk.as_expr().subs({y3: a_, y4: b_}), 50))
                scale = sum(abs(c_)*abs(a_)**m_[0]*abs(b_)**m_[1]
                            for m_, c_ in Nk.terms())
                small = small and val < sp.Float(10)**(-30)*(scale + 1)
            if not small:
                continue
            dv = sp.N(den.subs({y3: a_, y4: b_}), 50)
            if abs(dv) < sp.Float(10)**(-25):
                print('   common zero on the line den = 0 (see B7):',
                      sp.N(a_, 12), sp.N(b_, 12), flush=True)
                continue
            E1 = sp.N(e1s.subs({y3: a_, y4: b_}), 50)
            E2 = sp.N(e2s.subs({y3: a_, y4: b_}), 50)
            disc = E1**2 - 4*E2
            adm = disc > sp.Float(10)**(-20)
            nodes = [a_, b_]
            if adm:
                nodes += [(E1 + sp.sqrt(disc))/2, (E1 - sp.sqrt(disc))/2]
                allv = nodes + [sp.Float(0), sp.Float(1)]
                adm = min(abs(allv[i] - allv[l]) for i in range(6)
                          for l in range(i)) > sp.Float(10)**(-15)
            print('   common real zero: y3 = %s, y4 = %s, e1 = %s, e2 = %s, admissible: %s'
                  % (sp.N(a_, 15), sp.N(b_, 15), sp.N(E1, 15), sp.N(E2, 15), adm),
                  flush=True)
            if adm:
                survivors.append([sp.N(x_, 15) for x_ in nodes])
for s_ in survivors:
    print('   SURVIVOR (y3, y4, y1, y2):', s_, flush=True)
check('B6 no admissible real node set off the exceptional line', nz4 and nz3
      and not survivors)

# exceptional line: den = 0 forces y3 = 1/4, y4 = 3/4, e1 free
sub = {y3: R(1, 4), y4: R(3, 4)}
check('B7a on den = 0 the numerator of e1 vanishes only at y3 = 1/4',
      sp.expand((3*y3**2 + 2*y3 + 1 - 3*y4**2).subs(y4, y3 + R(1, 2)) - (R(1, 4) - y3)) == 0)
e2x = (3*e1 - R(27, 16))/6
P = [sp.Poly(sp.expand(Ok[k].subs(sub).subs(e2, e2x)), e1) for k in range(3)]
g = sp.gcd(sp.gcd(P[0], P[1]), P[2])
print('   exceptional line, gcd in e1:', g.as_expr(), flush=True)
check('B7 exceptional line y3 = 1/4, y4 = 3/4: no common solution',
      (not g.is_zero) and g.degree() == 0)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
