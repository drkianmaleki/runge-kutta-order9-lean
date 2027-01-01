# Proposed by claude-fable-5-2 in session 33 of fable_math_run.py, 2026-12-10 12:24.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import numpy as np
from numpy.polynomial import polynomial as P

TOL = 1e-8

def load(path):
    if path.endswith('.npz'):
        d = np.load(path)
    else:
        with open(path) as f:
            d = json.load(f)
    return np.array(d['A'], float), np.array(d['b'], float), np.array(d['c'], float)

def rk4():
    A = np.zeros((4, 4)); A[1, 0] = 0.5; A[2, 1] = 0.5; A[3, 2] = 1.0
    return A, np.array([1.0, 2.0, 2.0, 1.0]) / 6.0, np.array([0.0, 0.5, 0.5, 1.0])

def expressions(A, j):
    # spanning set of E_j: pairs (stage vector, coefficients of the interpretation)
    s = A.shape[0]
    G = {0: [(np.ones(s), np.array([1.0]))]}
    for d in range(1, j + 1):
        L = [(A @ v, P.polyint(p)) for v, p in G[d - 1]]
        for i in range(1, d // 2 + 1):
            L += [(v1 * v2, P.polymul(p1, p2)) for v1, p1 in G[i] for v2, p2 in G[d - i]]
        G[d] = L
    return [e for d in range(j + 1) for e in G[d]]

def rowspace(M):
    if M.shape[0] == 0:
        return np.zeros((0, M.shape[1]))
    u, sv, vt = np.linalg.svd(M, full_matrices=False)
    r = int((sv > TOL * max(sv[0], 1e-300)).sum())
    return vt[:r]

def left_null(M):
    # orthonormal rows y with y M = 0
    n = M.shape[0]
    if M.shape[1] == 0:
        return np.eye(n)
    u, sv, vt = np.linalg.svd(M, full_matrices=True)
    r = int((sv > TOL * max(sv[0], 1e-300)).sum()) if sv.size else 0
    return u[:, r:].T

def spaces(A, j):
    ex = expressions(A, j)
    V = np.array([v for v, p in ex])
    C = np.zeros((len(ex), j + 1))
    for k, (v, p) in enumerate(ex):
        C[k, :len(p)] = p
    return rowspace(V), rowspace(left_null(C) @ V)

def kernel(j, x, c):
    H = np.array([[1.0 / (i + k + 1) for k in range(j + 1)] for i in range(j + 1)])
    Gi = np.linalg.inv(H)
    return sum(Gi[i, k] * x**i * c**k for i in range(j + 1) for k in range(j + 1))

def dist(w, D):
    return float(np.linalg.norm(w - (w @ D.T) @ D)) if len(D) else float(np.linalg.norm(w))

def test(A, b, c, j, top):
    s = len(c)
    E, D = spaces(A, j)
    print('level %d: dim E = %d, dim D = %d, n = %d' % (j, len(E), len(D), s - len(E)))
    groups = []
    for i in np.argsort(c):
        if groups and abs(c[i] - c[groups[-1][0]]) < 1e-9:
            groups[-1].append(int(i))
        else:
            groups.append([int(i)])
    worst = 0.0
    for g in groups:
        comp = [i for i in range(s) if i not in g]
        Y = left_null(E[:, comp])
        x = c[g[0]]
        print('  node %.12f stages %s: dim(E cap R^Gamma) = %d, dim(D cap R^Gamma) = %d'
              % (x, [i + 1 for i in sorted(g)], len(Y), len(left_null(D[:, comp])) if len(D) else 0))
        for y in Y:
            v = y @ E
            sig = float(b @ v)
            if top:      # Lemma 32.1: v - sigma K_j(x, c) is a defect
                res = dist(v - sig * kernel(j, x, c), D)
            else:        # Lemma 33.1: v is a defect and sigma = 0
                res = max(dist(v, D), abs(sig))
            worst = max(worst, res)
            print('    sigma = %+.3e, v(1) = %+.3e, v(s) = %+.3e, residual = %.3e'
                  % (sig, v[0], v[-1], res))
    return worst

if __name__ == '__main__':
    if len(sys.argv) > 1:
        A, b, c = load(sys.argv[1])
        w = max(test(A, b, c, 4, True), test(A, b, c, 3, False))
    else:
        A, b, c = rk4()
        print('self-test on RK4 (level 1 only; vacuous as mathematics)')
        w = test(A, b, c, 1, True)
    print('worst residual: %.3e' % w)
    print('PASS' if w < 1e-6 else 'FAIL')
