# Proposed by claude-fable-5-2 in session 9 of fable_math_run.py, 2026-12-09 12:33.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import numpy as np
import sympy as sp

# ---------- Part 1: exact constants ----------
t = sp.Symbol('t')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
print('int D =', sp.integrate(D, (t, 0, 1)))
print('reproducing residuals (expect five zeros):',
      [sp.integrate(K*t**k, (t, 0, 1)) - (1 if k == 0 else 0) for k in range(5)])
print('K(0), K(1) =', K.subs(t, 0), K.subs(t, 1))

# ---------- Part 2: dual profile ----------
def rank(M, tol=1e-9):
    if M.size == 0:
        return 0
    sv = np.linalg.svd(M, compute_uv=False)
    return int((sv > tol*max(sv[0], 1e-300)).sum())

def profile(A, b, c, jmax=8, tol=1e-9):
    A = np.array(A, float); b = np.array(b, float); c = np.array(c, float)
    s = len(b)
    # G[k]: elementary expressions of degree k as (vector, coef), interpretation = coef*t^k
    G = [[(np.ones(s), 1.0)]]
    for k in range(1, jmax + 1):
        cur = []
        for a in range(1, k + 1):
            for (v, cv) in G[a - 1]:
                Av, cA = A @ v, cv/a
                for (w, cw) in G[k - a]:
                    cur.append((Av*w, cA*cw))
        G.append(cur)
    E, Dm, N5 = [], [], None
    for j in range(jmax + 1):
        E += [v for (v, cv) in G[j]]
        Dm += [v - cv*c**j for (v, cv) in G[j]]
        ME, MD = np.array(E).T, np.array(Dm).T
        dE, dD = rank(ME, tol), rank(MD, tol)
        U = np.linalg.svd(ME)[0]
        N = U[:, dE:].T                      # rows spanning N_j
        line = 'j=%d  dimE=%d  dimD=%d  pi=%d  n=%d' % (j, dE, dD, dD + j + 1 - dE, s - dE)
        if j == 4 and N.shape[0] > 0:
            line += '  | rows of N_4 vanishing at last stage: %d' % (N.shape[0] - rank(N[:, -1:], tol))
        if j == 5 and N.shape[0] > 0:
            line += '  | rows of N_5 killed by A: %d' % (N.shape[0] - rank(N @ A, tol))
        print(line)

if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    profile(d['A'], d['b'], d['c'])
else:
    A4 = [[0, 0, 0, 0], [.5, 0, 0, 0], [0, .5, 0, 0], [0, 0, 1, 0]]
    profile(A4, [1/6, 1/3, 1/3, 1/6], [0, .5, .5, 1], jmax=3)
