# Proposed by claude-fable-5-2 in session 13 of fable_math_run.py, 2026-12-09 13:30.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import sympy as sp

R = sp.Rational
x, y, z = sp.symbols('x y z')

def u(t):
    return [t**(r - 1) - 1 for r in (2, 3, 4)]

def G(t):
    return [sp.expand((1 - t) - (1 - t**r)/R(r)) for r in (2, 3, 4)]

g = [R(1, 2), (2 + x)/3, (3 + 2*x + x**2)/4]
print('G_r - (1-x)^2 g_r (expect [0,0,0]):',
      [sp.simplify(G(x)[k] - (1 - x)**2*g[k]) for k in range(3)])
M = sp.Matrix([u(y), G(x)])
minors = [sp.factor(M[:, [i, j]].det()) for i, j in ((0, 1), (0, 2), (1, 2))]
print('2x2 minors of [u(y); G(x)]:', minors)
Gb = sp.groebner(minors + [(x - 1)*(y - 1)*z - 1], z, y, x, order='lex')
print('Fact U: Groebner basis with x != 1, y != 1 (expect [1]):', Gb.exprs)
print('y = x, first two components (expect -(x-1)^4/6):',
      sp.factor(sp.Matrix([u(x)[:2], G(x)[:2]]).det()))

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
        return int((sv > tol*max(1.0, sv[0])).sum())

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for a in range(1, deg):
            Ra = A @ E[a - 1]; Eb = E[deg - a]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))

    def Delta(r):
        return (b*c**(r - 1)) @ A - b*(1 - c**r)/r

    print('stages:', n, ' |Delta_1| (D(1), expect 0): %.2e' % np.abs(Delta(1)).max(),
          ' b_s = %.3e' % b[-1])
    rows_equal = [(i + 1, k + 1) for i in range(n) for k in range(i + 1, n)
                  if np.abs(A[i] - A[k]).max() < tol]
    print('pairs of equal rows of A (expect none):', rows_equal)

    D = {}
    for j in (2, 3, 4):
        T = np.array([(b*c**m) @ E[j] for m in range(j + 1)])
        D[j] = E[j] @ null_right(T)
        print('dim E_%d = %d, dim D_%d = %d' % (j, E[j].shape[1], j, D[j].shape[1]))
    E4 = E[4]
    print('max |w_1| over D_4 (expect 0): %.2e' % np.abs(D[4][0]).max())

    for r in (2, 3, 4):
        rhs = (b*(c**(r - 1) - 1)) @ A + b*((1 - c) - (1 - c**r)/r)
        print('(T) r=%d, max residual (expect 0): %.2e' % (r, np.abs(Delta(r) - rhs).max()))

    Kc = 630*(c**4 - 20/9*c**3 + 5/3*c**2 - 10/21*c + 5/126)
    kap = b*Kc; kap[0] -= 1.0
    print('kappa_4 . E_4 (expect 0): %.2e' % np.abs(kap @ E4).max())
    print('(star): max |(b o w) . E_4| over D_4 (expect 0): %.2e'
          % np.abs((b[:, None]*D[4]).T @ E4).max())

    U, sv, _ = np.linalg.svd(E4, full_matrices=True)
    N4 = U[:, E4.shape[1]:].T
    dimN0 = N4.shape[0] - (1 if np.abs(N4[:, -1]).max() > tol else 0)
    print('dim N_4 = %d, dim N_4^0 = %d  (Theorem 13A: >= 3;  s - 6 - dim D_4 = %d)'
          % (N4.shape[0], dimN0, n - 6 - D[4].shape[1]))
    L4 = np.array([Delta(2), Delta(2)*c, Delta(2)*c**2, Delta(3), Delta(3)*c, Delta(4)])
    print('dim L_4 = %d;  L_4 . E_4 (expect 0): %.2e' % (rank(L4), np.abs(L4 @ E4).max()))
    D2 = Delta(2)
    supp = [i + 1 for i in range(n) if abs(D2[i]) > tol]
    print('support of Delta_2:', supp, ' node values there:',
          sorted(set(round(float(c[i - 1]), 9) for i in supp)))
