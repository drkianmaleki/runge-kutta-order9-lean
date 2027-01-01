# Proposed by claude-fable-5-2 in session 16 of fable_math_run.py, 2026-12-09 14:18.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
from fractions import Fraction as F
from functools import lru_cache
import sympy as sp

@lru_cache(None)
def forests(m):
    # multisets of rooted trees with m vertices in all; a tree is the sorted tuple of its
    # children, so the trees with n vertices are forests(n - 1)
    if m == 0:
        return ((),)
    out = set()
    for k in range(1, m + 1):
        for t in forests(k - 1):
            for f in forests(m - k):
                out.add(tuple(sorted(f + (t,))))
    return tuple(sorted(out))

def make_phi(A):
    s = len(A); memo = {}
    def phi(t):
        if t not in memo:
            v = [F(1)]*s
            for ch in t:
                w = phi(ch)
                v = [v[i]*sum(A[i][j]*w[j] for j in range(i)) for i in range(s)]
            memo[t] = v
        return memo[t]
    return phi

def null_vec(rows, rnd):
    M = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in r] for r in rows])
    ns = M.nullspace()
    assert ns, 'no null vector: use more base stages'
    v = sp.zeros(M.cols, 1)
    for n in ns:
        v += rnd.randint(1, 3)*n
    return [F(int(x.p), int(x.q)) for x in v]

def test(k, nb, nmax, seed):
    rnd = random.Random(seed)
    rq = lambda: F(rnd.randint(-4, 4), rnd.randint(1, 3))
    s = nb + 2
    A = [[F(0)]*s for _ in range(s)]
    for i in range(1, nb):
        for j in range(i):
            A[i][j] = rq()
    phi0 = make_phi([row[:nb] for row in A[:nb]])
    low = [t for n in range(1, k + 2) for t in forests(n - 1)]      # spans E_k
    R = null_vec([phi0(t) for t in low], rnd)                        # R annihilates E_k
    delta = null_vec([phi0(()), phi0(((),))], rnd)                   # delta.1 = delta.c = 0
    r = [rq() for _ in range(nb)]
    B2 = F(3, 7)
    b = [rq() for _ in range(nb)] + [-B2, B2]
    A1 = [row[:] for row in A]
    for j in range(nb):
        A1[nb][j] = r[j]
        A1[nb + 1][j] = r[j] + R[j]
    A2 = [row[:] for row in A1]
    for i in (nb, nb + 1):
        for j in range(nb):
            A2[i][j] += delta[j]
    p1, p2 = make_phi(A1), make_phi(A2)
    for n in range(1, nmax + 1):
        bad = 0
        for t in forests(n - 1):
            w1 = sum(b[i]*p1(t)[i] for i in range(s))
            w2 = sum(b[i]*p2(t)[i] for i in range(s))
            bad += (w1 != w2)
        print('k=%d  vertices=%2d  trees=%4d  changed weights=%d' % (k, n, len(forests(n - 1)), bad))

print('tree counts (expect 1 1 2 4 9 20 48 115 286 719):', [len(forests(n - 1)) for n in range(1, 11)])
test(1, 6, 7, 1)      # expect 0 changed up to 6 vertices, > 0 at 7
test(4, 19, 10, 2)    # expect 0 changed up to 9 vertices, > 0 at 10
