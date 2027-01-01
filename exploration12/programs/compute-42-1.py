# Proposed by claude-fable-5-2 in session 42 of fable_math_run.py, 2026-12-10 16:29.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part 1: constants
x, y, lam = sp.symbols('x y lam')
def G(r, z): return (1 - z) - (1 - z**r)/sp.Integer(r)
check('G2 = (1-x)^2/2', Z(G(2, x) - (1 - x)**2/2))
check('G3 = (1-x)^2(2+x)/3', Z(G(3, x) - (1 - x)**2*(2 + x)/3))
check('G4 = (1-x)^2(3+2x+x^2)/4', Z(G(4, x) - (1 - x)**2*(3 + 2*x + x**2)/4))
al = 2*(2 + lam)/3
check('alpha = G3(lam)/G2(lam)', Z(al - G(3, lam)/G(2, lam)))
check('u3 - alpha*u2 = (lam-1)^2/3', Z((lam**2 - 1) - al*(lam - 1) - (lam - 1)**2/3))
S = (1 - y)**2/(2*(1 - lam))
check('41B(c): Delta_3(k1)/b = (1-y)^2(1+2y-3lam)/6',
      Z((lam**2 - 1)*S + G(3, y) - (1 - y)**2*(1 + 2*y - 3*lam)/6))
y0 = (3*lam - 1)/2
check('41B(c): Delta_4(k1)/b = (1-y)^2(1-lam)^2/16 at y = (3lam-1)/2',
      Z(((lam**3 - 1)*S + G(4, y) - (1 - y)**2*(1 - lam)**2/16).subs(y, y0)))

# ---- Part 2: column identity (T), generic 6 stages
n = 6
b = sp.symbols('b1:%d' % (n + 1)); c = sp.symbols('c1:%d' % (n + 1))
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = sp.Symbol('a_%d_%d' % (i + 1, j + 1))
def Delta(r, j):
    return sum(b[i]*c[i]**(r - 1)*A[i, j] for i in range(n)) - b[j]*(1 - c[j]**r)/sp.Integer(r)
good = True
for r in (2, 3, 4):
    for j in range(n):
        rhs = sum(b[l]*(c[l]**(r - 1) - 1)*A[l, j] for l in range(j + 1, n)) + b[j]*G(r, c[j])
        good = good and Z(Delta(r, j) - Delta(1, j) - rhs)
check('(T): Delta_r - Delta_1 = b(C^(r-1)-I)A - b*G_r(c), r = 2,3,4', good)

# ---- Part 3: RK4
bb = [R(1, 6), R(1, 3), R(1, 3), R(1, 6)]
cc = [sp.Integer(0), R(1, 2), R(1, 2), sp.Integer(1)]
AA = sp.zeros(4, 4); AA[1, 0] = R(1, 2); AA[2, 1] = R(1, 2); AA[3, 2] = 1
d1 = [sum(bb[i]*AA[i, j] for i in range(4)) - bb[j]*(1 - cc[j]) for j in range(4)]
d2 = [sum(bb[i]*cc[i]*AA[i, j] for i in range(4)) - bb[j]*(1 - cc[j]**2)/2 for j in range(4)]
d2A = [sum(d2[i]*AA[i, j] for i in range(4)) for j in range(4)]
check('RK4: D(1) holds and Delta_2 = (0,-1/24,1/24,0)',
      all(e == 0 for e in d1) and d2 == [0, R(-1, 24), R(1, 24), 0])
check('RK4: Delta_2 A = (-1/48,1/48,0,0), not dead', d2A == [R(-1, 48), R(1, 48), 0, 0])

# ---- Part 4: Lemma 42.1 by elimination
def rnd_rat(rnd, avoid):
    while True:
        v = R(rnd.randint(-12, 12), rnd.randint(2, 13))
        if all(v != w for w in avoid):
            return v

def lemma_test(types, seed, with_last=True):
    rnd = random.Random(seed)
    one, zero = sp.Integer(1), sp.Integer(0)
    lamv = rnd_rat(rnd, [one])
    yv = rnd_rat(rnd, [one, lamv])
    cs, bs = [], []
    for tp in types:
        if tp == 'k':
            cs.append(yv); bs.append(rnd_rat(rnd, [zero]))
        elif tp == 'L':
            cs.append(lamv); bs.append(rnd_rat(rnd, [zero]))
        elif tp == 'L0':
            cs.append(lamv); bs.append(zero)
        elif tp == 'G':
            cs.append(rnd_rat(rnd, [one, lamv])); bs.append(zero)
        elif tp == 'O':
            cs.append(one); bs.append(rnd_rat(rnd, [zero]))
    m = len(types)
    a = {(i, j): sp.Symbol('a_%d_%d' % (i, j)) for i in range(m) for j in range(i)}
    syms = [a[k] for k in sorted(a)]
    d2 = [sp.sympify(sum(bs[i]*cs[i]*a[(i, j)] for i in range(j + 1, m))
                     - bs[j]*(1 - cs[j]**2)/2) for j in range(m)]
    lin = [sp.sympify(sum(bs[i]*a[(i, j)] for i in range(j + 1, m)) - bs[j]*(1 - cs[j]))
           for j in range(m)]
    lin += [d2[j] for j in range(m) if cs[j] != lamv]
    lin = [sp.expand(e) for e in lin]
    lin = [e for e in lin if e != 0]
    if any(e.is_number for e in lin):
        return 'inconsistent'
    quad = [sp.sympify(sum(d2[i]*a[(i, j)] for i in range(j + 1, m)))
            for j in range(0 if with_last else 1, m)]
    sol = sp.linsolve(lin, syms)
    if sol == sp.S.EmptySet:
        return 'inconsistent'
    tup = list(sol)[0]
    sub = dict(zip(syms, tup))
    polys = [sp.expand(q.subs(sub)) for q in quad]
    nz = [p for p in polys if p != 0]
    if any(p.is_number for p in nz):
        return 'inconsistent'
    if not nz:
        return 'consistent'
    free = sorted(set().union(*[p.free_symbols for p in nz]), key=str)
    Gb = sp.groebner(nz, *free, order='grevlex')
    triv = any(sp.sympify(g).is_number and g != 0 for g in Gb.exprs)
    return 'inconsistent' if triv else 'consistent'

patterns = [['k', 'L', 'O'],
            ['k', 'L', 'L', 'O'],
            ['k', 'L', 'G', 'L', 'O'],
            ['k', 'L', 'O', 'L', 'O'],
            ['k', 'L', 'L', 'L', 'O', 'O'],
            ['k', 'L0', 'L', 'G', 'L', 'O']]
for pat in patterns:
    for seed in (1, 2):
        r1 = lemma_test(pat, seed, True)
        r2 = lemma_test(pat, seed, False)
        check('Lemma 42.1, pattern %s, seed %d: full system has no solution'
              % ('-'.join(pat), seed), r1 == 'inconsistent')
        check('control, pattern %s, seed %d: solvable without (Delta_2 A)_k = 0'
              % ('-'.join(pat), seed), r2 == 'consistent')

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
