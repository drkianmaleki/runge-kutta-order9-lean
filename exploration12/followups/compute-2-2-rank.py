#!/usr/bin/env python3
"""compute-2-2-rank.py -- the three ranks that compute-2-2.py was written to print, and why that program does not finish.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

compute-2-2.py (session 2) sets up 36 equations in 33 unknowns, draws three random rational points, and prints the
rank of the Jacobian matrix at each point, with the words "(expected 33)". In December 2026 it printed its first
three lines and did not finish: not in 10 minutes, and not in a second try that was still running after 21 minutes.
On 1 January 2027 it was started once more, and the project stopped it after the measurement of Part 2 below.

Why it does not finish.  Its last line calls sympy's Matrix.rank() on a 36 by 33 matrix of rational numbers. In
sympy 1.14.0 that method (_rank in sympy/matrices/reductions.py) eliminates with normalize_last=True and
normalize=False: the row operation is  row <- pivot*row - entry*pivot_row , and no row is divided by its pivot.
The numerators and denominators then grow from step to step, and the time with them. Part 2 measures both.

What this program does.
  Part 1.  The same equations (lines 4 to 24 of compute-2-2.py, unchanged), the same seed, and so the same three
           points. At each point the rank is computed exactly, in three ways that share no code:
             (a) sympy's DomainMatrix over the rational numbers;
             (b) Gaussian elimination with Python's own fractions, dividing by the pivot;
             (c) Gaussian elimination modulo the prime 2^61 - 1, with integers only.
           (c) can come out too small but never too large: a minor that is not zero modulo the prime is not zero.
           The matrix has 33 columns, so a rank of 33 modulo the prime proves that the rank is 33.
  Part 2.  For the first point: the elimination that Matrix.rank() uses, done with Python's own fractions for 20 of
           the 33 steps, with the size of the largest entry after each step; and the time that sympy's own
           Matrix.rank() takes on the first 18 to 22 columns of the matrix.

Not tested: what session 2 concludes from these ranks.

Run:  python compute-2-2-rank.py      (about a minute; needs sympy)
"""
import random, time
from fractions import Fraction

import sympy as sp

ok = True


def check(name, cond):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name, flush=True)


# ---------------------------------------------------------------- lines 4 to 24 of compute-2-2.py, unchanged
x = sp.Symbol('x'); R = sp.Rational
cs = sp.symbols('c2:9')                                  # c2,...,c8
c2 = cs[0]; node = {i: cs[i-2] for i in range(3, 9)}; c3 = node[3]
consts = sp.symbols('t0 t1 t2 ga ep be s0 s1 d0 d1 d2')
t0, t1, t2, ga, ep, be, s0, s1, d0, d1, d2 = consts
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
t = t0 + t1*x + t2*x**2
kap = c2**2 - 2*c2*c3/3
def Theta(a, b):
    Ahat = sum(a[k]*x**(k+2)/(k+2) for k in range(4))
    G = a[1]*kap + a[2]*(ga + ep*x) + a[3]*(d0 + d1*x + d2*x**2) + (x - c3)*(b[0]*be + b[1]*(s0 + s1*x))
    return t*Ahat + x*D*(G - c2*sum(a[k]*c2**k for k in range(4)))
basis = [([1,0,0,0],[0,0]), ([0,1,0,0],[0,0]), ([0,0,1,0],[0,0]),
         ([0,0,0,1],[0,0]), ([0,0,0,0],[1,0]), ([0,0,0,0],[0,1])]
N  = [sum(a[k]*x**k for k in range(4))*t + (b[0] + b[1]*x)*D for a, b in basis]
Th = [Theta(a, b) for a, b in basis]
m = {(i, j): sp.Symbol('m_%d_%d' % (i, j)) for i in range(4, 9) for j in range(3, i)}
eqs = [Th[k].subs(x, node[i]) - sum(m[i, j]*N[k].subs(x, node[j]) for j in range(3, i))
       for i in range(3, 9) for k in range(6)]
unk = list(cs) + list(consts) + list(m.values())
print(len(eqs), "equations,", len(unk), "unknowns")
# ---------------------------------------------------------------- end of the unchanged lines

J = sp.Matrix(eqs).jacobian(unk)            # line 28 of compute-2-2.py


def rank_domain_matrix(Jn):
    """(a) sympy's DomainMatrix over the rational numbers."""
    from sympy import QQ
    from sympy.polys.matrices import DomainMatrix
    return DomainMatrix.from_Matrix(Jn).convert_to(QQ).rank()


def rank_fractions(F):
    """(b) Gaussian elimination with Python's fractions; each pivot row is divided by its pivot."""
    M = [row[:] for row in F]
    rows, cols, r = len(M), len(M[0]), 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][c]
        M[r] = [e / pv for e in M[r]]
        for i in range(r + 1, rows):
            v = M[i][c]
            if v != 0:
                M[i] = [M[i][j] - v*M[r][j] for j in range(cols)]
        r += 1
    return r


P = 2**61 - 1                                # a prime


def rank_mod_p(F):
    """(c) Gaussian elimination modulo the prime P, with integers only. No denominator may be divisible by P."""
    assert all(e.denominator % P != 0 for row in F for e in row)
    M = [[e.numerator * pow(e.denominator, -1, P) % P for e in row] for row in F]
    rows, cols, r = len(M), len(M[0]), 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = pow(M[r][c], -1, P)
        M[r] = [e * inv % P for e in M[r]]
        for i in range(r + 1, rows):
            v = M[i][c]
            if v != 0:
                M[i] = [(M[i][j] - v*M[r][j]) % P for j in range(cols)]
        r += 1
    return r


# ---------------------------------------------------------------- Part 1: the three ranks
print("== Part 1: the rank of the Jacobian matrix at the three points of compute-2-2.py, computed exactly")
random.seed(7)                               # line 29 of compute-2-2.py
first = None
for trial in range(3):                       # lines 30 and 31 of compute-2-2.py
    pt = {u: R(random.randint(-40, 40), random.randint(7, 23)) + R(1, 29) for u in unk}
    Jn = J.subs(pt)
    assert all(e.is_Rational for e in Jn)
    F = [[Fraction(int(e.p), int(e.q)) for e in Jn.row(i)] for i in range(Jn.rows)]
    if first is None:
        first = (Jn, F)
    ra, rb, rc = rank_domain_matrix(Jn), rank_fractions(F), rank_mod_p(F)
    print("trial", trial, "Jacobian rank:", ra, "(expected 33)")
    check("trial %d: rank 33 in all three ways: (a) DomainMatrix over Q %d, (b) own elimination with fractions %d, "
          "(c) modulo 2^61 - 1 %d" % (trial, ra, rb, rc), ra == rb == rc == 33)

# ---------------------------------------------------------------- Part 2: why Matrix.rank() does not finish
print("== Part 2: the elimination that sympy's Matrix.rank() uses, on the matrix of trial 0")
Jn, F = first
size = lambda e: max(e.numerator.bit_length(), e.denominator.bit_length())
start = max(size(e) for row in F for e in row)
print("  the matrix: %d by %d, %d of its %d entries are not zero; the largest numerator or denominator has %d bits"
      % (Jn.rows, Jn.cols, sum(1 for row in F for e in row if e != 0), Jn.rows * Jn.cols, start))
M = [row[:] for row in F]
rows, cols, r, sizes = len(M), len(M[0]), 0, []
for c in range(cols):
    if r == 20:
        break
    p = next((i for i in range(r, rows) if M[i][c] != 0), None)
    if p is None:
        continue
    M[r], M[p] = M[p], M[r]
    pv = M[r][c]
    for i in range(r + 1, rows):
        v = M[i][c]
        if v != 0:
            M[i] = [pv*M[i][j] - v*M[r][j] for j in range(cols)]      # row <- pivot*row - entry*pivot_row
    r += 1
    sizes.append(max(size(e) for row in M[r:] for e in row))
    print("  after step %2d of 33: the largest numerator or denominator below the pivot rows has %d bits" % (r, sizes[-1]))
check("Part 2: after 20 of the 33 steps the largest entry is more than 1000 times as long as at the start "
      "(%d bits, from %d)" % (sizes[-1], start), len(sizes) == 20 and sizes[-1] > 1000 * start)
print("  sympy's own Matrix.rank() on the first k columns of the same matrix (the times depend on the computer):")
times = []
for k in range(18, 23):
    T = time.time()
    rk = Jn[:, :k].rank()
    times.append(time.time() - T)
    print("  INFO k = %d: rank %d, %.2f s%s" % (k, rk, times[-1],
          "" if len(times) == 1 else ", %.1f times the time for k = %d" % (times[-1] / times[-2], k - 1)), flush=True)
    check("Part 2: Matrix.rank() of the first %d columns is %d" % (k, k), rk == k)

print("Exact: Part 1 (rational numbers, and integers modulo a prime) and the sizes in Part 2. The times in Part 2 are measurements.")
print("ALL PASS" if ok else "SOME FAIL", flush=True)
