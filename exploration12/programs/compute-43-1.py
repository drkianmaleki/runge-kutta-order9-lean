# Proposed by claude-fable-5-2 in session 43 of fable_math_run.py, 2026-12-10 16:43.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
from fractions import Fraction as Fr
Rt = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(e)) == 0
x, w, b11, t = sp.symbols('x w b11 t')
def G(r, z): return (1 - z) - (1 - z**r)/sp.Integer(r)

# Part 1: Proposition 43C
M = sp.Matrix([[(x - 1)*b11, G(2, x)], [(x**2 - 1)*b11, G(3, x)]])
check('top block: det = -b11 (x-1)^4/6', Z(M.det() + b11*(x - 1)**4/6))
check('second node: G3(w)-(x+1)G2(w) = (1-w)^2 (1+2w-3x)/6',
      Z(G(3, w) - (x + 1)*G(2, w) - (1 - w)**2*(1 + 2*w - 3*x)/6))
w0 = (3*x - 1)/2
check('Delta_4(9)/b_9 = (1-w)^2 (1-x)^2/16 at w = (3x-1)/2',
      Z((G(4, w) - (1 + x + x**2)*G(2, w) - (1 - w)**2*(1 - x)**2/16).subs(w, w0)))
check('Delta_3 = alpha Delta_2 at stage 10: x+1-2(2+x)/3 = (x-1)/3',
      Z(x + 1 - 2*(2 + x)/3 - (x - 1)/3))

# Part 2: Proposition 43B, rows 6 and 7
a_ = t**3 - t**2
s_ = t**2 - 2*a_
r3 = sp.expand(s_ + 4*a_ - t**4); r4 = sp.expand(s_ + 5*a_ - t**5)
check('rows 6,7: k=2 holds identically', Z(s_ + 3*a_ - t**3))
check('rows 6,7: gcd of the k=3,4 residuals is t^2 (t-1)^2',
      Z(sp.gcd(r3, r4) - t**2*(t - 1)**2) or Z(sp.gcd(r3, r4) + t**2*(t - 1)**2))
check('rows 6,7: t=0 gives (s,a)=(0,0), t=1 gives (1,0)',
      (s_.subs(t, 0), a_.subs(t, 0), s_.subs(t, 1), a_.subs(t, 1)) == (0, 0, 1, 0))

# Part 3: the space R
rnd = random.Random(43)
def nodes(k):
    out = []
    while len(out) < k:
        v = Rt(rnd.randint(-9, 9), rnd.randint(2, 11))
        if v != 1 and v not in out:
            out.append(v)
    return out
for sizes in [(3, 1, 1, 1, 1), (2, 2, 1, 1, 1), (2, 1, 1, 1, 1, 1), (1,)*7]:
    nd = nodes(len(sizes))
    c = [nd[g] for g, mlt in enumerate(sizes) for _ in range(mlt)]
    V = sp.Matrix(5, 7, lambda k, i: c[i]**k)
    ns = V.nullspace()
    Rm = sp.Matrix.hstack(*ns).T
    inv = sp.Matrix.vstack(Rm, Rm*sp.diag(*c)).rank() == Rm.rank()
    check('R, pattern %s: dim = 2' % (sizes,), len(ns) == 2)
    check('R, pattern %s: C-invariant iff five node values' % (sizes,),
          inv == (len(sizes) == 5))

# Part 4: Lemma 43.3 on a blown-up tableau
cls = [0, 1, 2, 3, 2, 3, 4]; n, nc = 7, 5
def fr(): return Fr(rnd.randint(-5, 5), rnd.randint(1, 4))
As = [[fr() if K < I else Fr(0) for K in range(nc)] for I in range(nc)]
bs = [fr() for _ in range(nc)]
A = [[Fr(0)]*n for _ in range(n)]
for i in range(n):
    for K in range(nc):
        L = [j for j in range(i) if cls[j] == K]
        if not L:
            continue
        parts = [fr() for _ in L[:-1]]
        parts.append(As[cls[i]][K] - sum(parts, Fr(0)))
        for j, p in zip(L, parts):
            A[i][j] = p
b = [Fr(0)]*n
for K in range(nc):
    L = [j for j in range(n) if cls[j] == K]
    parts = [fr() for _ in L[:-1]]
    parts.append(bs[K] - sum(parts, Fr(0)))
    for j, p in zip(L, parts):
        b[j] = p
def gen(Am, N, maxd):
    Vd = {0: [[Fr(1)]*N]}
    for d in range(1, maxd + 1):
        new = [[sum((Am[i][j]*v[j] for j in range(N)), Fr(0)) for i in range(N)]
               for v in Vd[d - 1]]
        for p in range(1, d//2 + 1):
            for v in Vd[p]:
                for u in Vd[d - p]:
                    new.append([v[i]*u[i] for i in range(N)])
        Vd[d] = new
    return [v for d in range(maxd + 1) for v in Vd[d]]
E = gen(A, n, 5); Es = gen(As, nc, 5)
print('expressions generated:', len(E), flush=True)
check('reduction: stage values are class-constant and equal the reduced ones',
      len(E) == len(Es) and all(v[i] == vs[cls[i]] for v, vs in zip(E, Es) for i in range(n)))
check('reduction: b.v = b*.v* for every expression',
      all(sum((b[i]*v[i] for i in range(n)), Fr(0)) ==
          sum((bs[K]*vs[K] for K in range(nc)), Fr(0)) for v, vs in zip(E, Es)))

# Part 5: Lemma 43.1
t1, t2, t3, t4 = sp.symbols('t1:5')
th = sp.Matrix([[(t3 - t4)/t1, -(t3 - t4)/t2, -(t1 - t2)/t3, (t1 - t2)/t4]])
D4 = sp.Matrix([[t1, t2, 0, 0], [0, 0, t3, t4], [t1**2, t2**2, t3**2, t4**2]])
check('m = 2: theta kills D_4 and D_4 has rank 3',
      all(Z(e) for e in (D4*th.T)) and D4.rank() == 3)
cs = sp.symbols('c1:5')
th3 = [1/((t1, t2, t3, t4)[j]*sp.prod([cs[j] - cs[l] for l in range(4) if l != j]))
       for j in range(4)]
check('m >= 3: theta_j = 1/(tau_j Pi\'(c_j)) kills tau, c tau, c^2 tau',
      all(Z(sum(th3[j]*(t1, t2, t3, t4)[j]*cs[j]**k for j in range(4))) for k in range(3)))
pa, pb, pp, pq = sp.symbols('pa pb pp pq')
check('rank on stages 2,3,4: det = ab(b-a)(q-p)',
      Z(sp.Matrix([[pa, pb, pb], [pa**2, pb**2, pb**2], [0, pp, pq]]).det()
        - pa*pb*(pb - pa)*(pq - pp)))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
