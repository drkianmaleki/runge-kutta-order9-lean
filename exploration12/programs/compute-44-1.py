# Proposed by claude-fable-5-2 in session 44 of fable_math_run.py, 2026-12-10 17:00.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(sp.expand(e))) == 0
t, x, y, w, v = sp.symbols('t x y w v')
q = sp.symbols('q1:5')
phi = lambda z: sum(q[k]*z**k for k in range(4))
I = lambda z: sp.integrate(phi(t), (t, z, 1))

# Part 1: Lemma 44.1
m = (1 + w)/2
phi0 = (t - 1)*(t - w)*(t - m)
check('kernel cubic: integral over [w,1] is 0', Z(sp.integrate(phi0, (t, w, 1))))
check('integral of (t-1)(t-w) over [w,1] = -(1-w)^3/6',
      Z(sp.integrate((t - 1)*(t - w), (t, w, 1)) + (1 - w)**3/6))
check('F(y) = -(1-y)^2 (y-w)^2/4',
      Z(sp.integrate(phi0, (t, y, 1)) + (1 - y)**2*(y - w)**2/4))
basis = [sp.Integer(1), t, t**2, t**3]
ev = lambda z: [sp.sympify(p).subs(t, z) for p in basis]
In = lambda z: [sp.integrate(p, (t, z, 1)) for p in basis]
M = sp.Matrix([ev(w), ev(1), In(w), In(y)])
check('det(delta_w, delta_1, I_w, I_y) = (1-w)^4 (1-y)^2 (y-w)^2/24',
      Z(M.det() - (1 - w)**4*(1 - y)**2*(y - w)**2/24))

# Part 2: Steps 2 and 3 in the nine configurations
al, be, nu = sp.symbols('alpha beta nu')
b = {i: sp.Symbol('b%d' % i) for i in range(8, 13)}
a = {(i, l): sp.Symbol('a%d_%d' % (i, l)) for l in range(8, 12) for i in range(l + 1, 13)}
node = {'s8': v, 's9': w, 'X': x, 'Y': y}
def run(name, lab):
    c = {i: node[lab[i]] for i in range(8, 12)}
    c[12] = sp.Integer(1)
    K = lambda j: [i for i in range(8, 12) if lab[i] == lab[j]]
    K9, K8 = K(9), K(8)
    r = next((i for i in (8, 9) if lab[i] == lab[10]), None)
    d2 = {11: al, 10: be, 9: sp.Integer(0)}
    if lab[9] == lab[10]:
        d2[9] = -be
    elif lab[9] == lab[11]:
        d2[9] = -al
    As = lambda i, KK: sum((a[(i, l)] for l in KK if l < i), sp.Integer(0))
    B = lambda KK: sum(b[i] for i in KK)
    rho = lambda KK: As(10, KK) - (As(r, KK) if r else 0)
    S = lambda KK: (sum(b[i]*phi(c[i])*As(i, KK) for i in range(9, 13))
                    - sum(b[i]*I(c[i]) for i in KK) - q[3]*nu*rho(KK))
    Zs = lambda KK: sum(d2[i]*As(i, KK) for i in (9, 10, 11))
    Lam = b[10]*phi(c[10]) - b[11]*be/al*phi(x) - nu*q[3]
    p9 = As(10, K9)*Lam + b[12]*As(12, K9)*phi(1) - B(K9)*I(c[9])
    p8 = (B(K9)*a[(9, 8)]*phi(c[9]) + rho(K8)*Lam
          + b[12]*As(12, K8)*phi(1) - B(K8)*I(c[8]))
    check(name + ': class K9 = %s has the form (K9)' % K9,
          Z(S(K9) - p9 - b[11]*phi(x)/al*Zs(K9)))
    check(name + ': class K8 = %s has the form (K8)' % K8,
          Z(S(K8) - p8 - b[11]*phi(x)/al*Zs(K8)))
configs = [
    ('Sh-T, p<=7',          {8: 's8', 9: 's9', 10: 'X', 11: 'X'}),
    ('Sh-T, p=8',           {8: 'X',  9: 's9', 10: 'X', 11: 'X'}),
    ('Sh-P, p,r<=7',        {8: 's8', 9: 's9', 10: 'Y', 11: 'X'}),
    ('Sh-P, r=8',           {8: 'Y',  9: 's9', 10: 'Y', 11: 'X'}),
    ('Sh-P, p=8',           {8: 'X',  9: 's9', 10: 'Y', 11: 'X'}),
    ('Sh-P, r=9, 8 single', {8: 's8', 9: 'Y',  10: 'Y', 11: 'X'}),
    ('Sh-P, r=9, p=8',      {8: 'X',  9: 'Y',  10: 'Y', 11: 'X'}),
    ('Sh-P, p=9, 8 single', {8: 's8', 9: 'X',  10: 'Y', 11: 'X'}),
    ('Sh-P, p=9, r=8',      {8: 'Y',  9: 'X',  10: 'Y', 11: 'X'}),
]
for name, lab in configs:
    run(name, lab)

# Part 3: hand cross-check, (Sh-T) with p <= 7
h = 1 - x
w0 = (3*x - 1)/2
e0 = x + h/4
cub = (t - 1)*(t - w0)*(t - e0)
check('cross-check: Lambda kills (t-1)(t-w)(t-e), e = x + h/4',
      Z(cub.subs(t, x) - h**3/8))
check('cross-check: e is the midpoint of [w, 1]', Z(e0 - (1 + w0)/2))
check('cross-check: Delta_4(9)/b_9 = 9 h^4/64',
      Z(-sp.integrate((t - 1)*(t - x)**2, (t, w0, 1)) - 9*h**4/64))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
