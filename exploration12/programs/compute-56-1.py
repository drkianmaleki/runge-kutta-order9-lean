# Proposed by claude-fable-5-2 in session 56 of fable_math_run.py, 2026-12-11 11:14.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import random
from fractions import Fraction as Fr

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, w, y, y1, b9, b11 = sp.symbols('t w y y1 b9 b11')
basis = [(t - 1)*t**k for k in range(3)]
dl = lambda f, a: sp.expand(sp.expand(f).subs(t, a))
In = lambda f, a: sp.expand(sp.integrate(sp.expand(f), (t, a, 1)))
lead = lambda f: sp.Poly(sp.expand(f), t).coeff_monomial(t**3)

# ---- 1. Lemma 56.1
M = sp.Matrix([[dl(f, w) for f in basis], [In(f, w) for f in basis], [In(f, y) for f in basis]])
det = sp.factor(M.det())
print('det(delta_w, I_w, I_y) on Q =', det, flush=True)
r1 = sp.cancel(det/((1 - w)**4*(1 - y)**2*(y - w)**2))
check('det = const*(1-w)^4 (1-y)^2 (y-w)^2, const != 0', r1.is_number and r1 != 0)
M2 = sp.Matrix([[dl(f, w) for f in basis], [In(f, w) for f in basis], [lead(f) for f in basis]])
d2 = sp.factor(M2.det())
r2 = sp.cancel(d2/(1 - w)**4)
check('det(delta_w, I_w, lead) = const*(1-w)^4, const != 0', r2.is_number and r2 != 0)
fa = (t - 1)*(t - w)
check('I_w((t-1)(t-w)) = -(1-w)^3/6', sp.expand(In(fa, w) + (1 - w)**3/6) == 0)
check('I_y(t-1) = -(1-y)^2/2', sp.expand(In(t - 1, y) + (1 - y)**2/2) == 0)

# ---- 2. constants of 3.5 (shape (S-c), e = 8)
A9, S, C, Th9, Th11 = sp.symbols('A9 S C Th9 Th11')
y2 = (3*y1 - 1)/2
s1 = 1 - y1
eq9 = [sp.expand(b11*A9*dl(f, y1) - b9*In(f, y2) - Th9*lead(f)) for f in basis]
sol9 = sp.solve(eq9, [A9, Th9], dict=True)
check('column 9 is solvable when y2 = (3 y1 - 1)/2', len(sol9) == 1)
eq8 = [sp.expand(b9*C*dl(f, y2) + b11*S*dl(f, y1) - b11*In(f, y1) - Th11*lead(f)) for f in basis]
sol8 = sp.solve(eq8, [C, S, Th11], dict=True)
check('columns 8+10+11 are solvable', len(sol8) == 1)
if len(sol9) == 1 and len(sol8) == 1:
    a9, th9 = sol9[0][A9], sol9[0][Th9]
    s_, th11 = sol8[0][S], sol8[0][Th11]
    check('a_{11,9} = 9 b9 (1-y1)/(8 b11)', sp.simplify(a9 - 9*b9*s1/(8*b11)) == 0)
    check('theta_9 vartheta_0 = 9 b9 (1-y1)^4/64', sp.simplify(th9 - 9*b9*s1**4/64) == 0)
    check('a_{11,8}+a_{11,10} = 5(1-y1)/6 from the columns', sp.simplify(s_ - 5*s1/6) == 0)
    check('theta_11 vartheta_0 = b11 (1-y1)^4/6', sp.simplify(th11 - b11*s1**4/6) == 0)
    gap = sp.simplify(s_ - a9*th11/th9)
    print('columns minus rows =', gap, flush=True)
    check('row value is 4(1-y1)/3, gap = -(1-y1)/2 != 0', sp.simplify(gap + s1/2) == 0)

# ---- 3. folding identity on synthetic exact data
def phi(k, x):  return (x - 1)*x**k
def Iphi(k, x): return (1 - x**(k + 2))/Fr(k + 2) - (1 - x**(k + 1))/Fr(k + 1)
def rnd(rng):
    v = Fr(0)
    while v == 0:
        v = Fr(rng.randint(-9, 9), rng.randint(1, 7))
    return v

def fold_test(name, groups, T, weighted, seed):
    rng = random.Random(seed)
    cls = {i: [i] for i in range(1, 12)}
    for g in groups:
        for i in g: cls.pop(i, None)
        cls[min(g)] = sorted(g)
    mins = sorted(cls)
    mn = {i: r for r in mins for i in cls[r]}
    node, used = {}, {Fr(1)}
    for r in mins:
        v = Fr(0) if r == 1 else rnd(rng)
        while v in used: v = rnd(rng)
        used.add(v)
        for i in cls[r]: node[i] = v
    node[12] = Fr(1)
    b = {i: (rnd(rng) if i in weighted else Fr(0)) for i in range(1, 13)}
    th = {i: (rnd(rng) if (i in T or i in weighted) and i != 12 else Fr(0)) for i in range(1, 13)}
    nonmin = [i for i in range(1, 12) if mn[i] != i]
    A = {i: {j: Fr(0) for j in range(1, 13)} for i in range(1, 13)}
    Wc = {}
    for i in range(1, 13):
        if i <= 11 and mn[i] != i and i in weighted:
            r = mn[i]; Wc[i] = rnd(rng)
            n = {j: Wc[i]*th[j] for j in range(1, 13)}      # n = W*theta + pair differences
            for m_ in nonmin:
                x = -Wc[i]*th[m_] if m_ >= i else rnd(rng)
                n[m_] += x; n[mn[m_]] -= x
            for j in range(1, 13): A[i][j] = A[r][j] - n[j]  # a_t = a_min - n_t
        else:
            for j in range(1, i): A[i][j] = rnd(rng)
    check(name + ': synthetic tableau is strictly lower triangular',
          all(A[i][j] == 0 for i in range(1, 13) for j in range(i, 13)))
    beta = {r: sum(b[i] for i in cls[r]) for r in mins}
    thh = {r: sum(th[i] for i in cls[r]) for r in mins}
    good = True
    for k in range(3):
        Delta = {j: sum(b[i]*phi(k, node[i])*A[i][j] for i in range(1, 13)) - b[j]*Iphi(k, node[j])
                 for j in range(1, 12)}
        Wsum = sum(b[i]*Wc[i]*phi(k, node[i]) for i in Wc)
        for K in mins:
            lhs = sum(Delta[j] for j in cls[K])
            rhs = sum(beta[L]*phi(k, node[L])*sum(A[L][j] for j in cls[K]) for L in mins if L > K) \
                  - beta[K]*Iphi(k, node[K]) - thh[K]*Wsum
            good = good and (lhs == rhs)
    check(name + ': fold(Delta_phi)(K) equals the folded column formula, all classes, 3 cubics', good)

T4 = {2, 3, 4, 5}
for seed in (1, 2, 3):
    fold_test('(S-b) seed %d' % seed, [[6, 11], [7, 10]], T4, {1, 8, 9, 10, 11, 12}, seed)
    fold_test('(S-c) seed %d' % seed, [[8, 10, 11]], T4, {1, 6, 7, 9, 11, 12}, seed)
    fold_test('(S-a) seed %d' % seed, [[6, 11], [8, 10]], T4, {1, 7, 8, 9, 11, 12}, seed)
    fold_test('z=4-like seed %d' % seed, [[6, 11], [7, 10]], T4, {1, 6, 7, 8, 9, 10, 11, 12}, seed)

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
