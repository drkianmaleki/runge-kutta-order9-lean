# Proposed by claude-fable-5-2 in session 14 of fable_math_run.py, 2026-12-09 13:49.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json, itertools
import sympy as sp

def empty(eqs, nonzero, gens):
    zz = sp.Symbol('zz')
    G = sp.groebner(list(eqs) + [zz*sp.Mul(*nonzero) - 1], zz, *gens, order='grevlex')
    return G.exprs == [1]

# Part 1: Lemma 14.1, exceptional case (a43 = 0 already substituted)
c2, c3, c4, a32, a42, x, y = sp.symbols('c2 c3 c4 a32 a42 x y')
t2 = -c2**2/2
t3 = a32*c2 - c3**2/2
t4 = a42*c2 - c4**2/2
eqs1 = [a42 - y*a32, x*(c4 - c2), y*(c4 - c3),
        t4 - x*t2 - y*t3, t4**2 - x*t2**2 - y*t3**2]
eqs1 = [sp.expand(4*e) for e in eqs1]
alts1 = [[c3, a32],            # row 3 != row 1
         [c3 - c2, a32],       # row 3 != row 2
         [c4, a42],            # row 4 != row 1
         [c4 - c2, a42],       # row 4 != row 2
         [c4 - c3, a42 - a32]] # row 4 != row 3
res1 = [empty(eqs1, [c2] + list(ch), (x, y, a42, a32, c4, c3, c2))
        for ch in itertools.product(*alts1)]
print('Part 1: all 32 branches empty (expect True):', all(res1), len(res1))

# Part 2: Theorem 14B
P, R, X = sp.symbols('P R X')
sol = sp.solve([P/2 + R - X**2/2, P/3 + R - X**3/3], [P, R], dict=True)[0]
print('Part 2a: third equation (expect -X**2*(X - 1)**2/4):',
      sp.factor(sol[P]/4 + sol[R] - X**4/4))
m1, m2, m3, th5, c5, th6, a65, c6 = sp.symbols('m1 m2 m3 th5 c5 th6 a65 c6')
mm = {1: m1, 2: m2, 3: m3}
eqs2 = []
for k in (1, 2, 3):
    eqs2.append(sp.expand((k + 1)*(th5*mm[k]) - c5**(k + 1)))
    eqs2.append(sp.expand((k + 1)*(th6*mm[k] + a65*c5**k) - c6**(k + 1)))
alts2 = [[m1, m2],                      # nu has nonzero entries on three distinct nodes
         [th6, a65, c6],                # row 6 != row 1
         [th6 - th5, a65, c6 - c5]]     # row 6 != row 5
res2 = [empty(eqs2, [th5] + list(ch), (m1, m2, m3, th6, a65, c6, th5, c5))
        for ch in itertools.product(*alts2)]
print('Part 2b: all 18 branches empty (expect True):', all(res2), len(res2))

# Part 3: low-stage ranks on a stored tableau
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); c = np.array(d['c'], float)
    n = len(c); tol = 1e-8

    def basis(Mx):
        U, sv, _ = np.linalg.svd(Mx, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    def null_right(Mx):
        U, sv, Vt = np.linalg.svd(Mx)
        rk = int((sv > tol*max(1.0, sv[0])).sum()) if sv.size else 0
        return Vt[rk:].T

    def rank(Mx):
        sv = np.linalg.svd(Mx, compute_uv=False)
        return int((sv > tol*max(1.0, sv[0])).sum()) if sv.size else 0

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for a in range(1, deg):
            Ra = A @ E[a - 1]; Eb = E[deg - a]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))
    D = {}
    for j in (3, 4):
        Tm = np.array([(b*c**m) @ E[j] for m in range(j + 1)])
        D[j] = E[j] @ null_right(Tm)
    eq = [(i + 1, k + 1) for i in range(4) for k in range(i + 1, 4)
          if np.abs(A[i] - A[k]).max() < tol]
    print('stages:', n, ' c_2 = %.6f' % c[1], ' equal rows among 1..4 (expect none):', eq)
    print('dim D_3 = %d, rank on stages {2,3} = %d (expect 2)'
          % (D[3].shape[1], rank(D[3][[1, 2], :])))
    print('dim D_4 = %d, rank on stages {2,3,4} = %d (expect 3)'
          % (D[4].shape[1], rank(D[4][[1, 2, 3], :])))
    tau = A @ c - c**2/2
    T = [i + 1 for i in range(n) if abs(tau[i]) > tol]
    print('supp tau:', T, ' node values there:',
          sorted(set(round(float(c[i - 1]), 9) for i in T)))
