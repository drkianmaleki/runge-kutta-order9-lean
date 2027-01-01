# Proposed by claude-fable-5-2 in session 10 of fable_math_run.py, 2026-12-09 12:45.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import numpy as np
import sympy as sp

# ---------- Part 1: top-carrier formulas (exact) ----------
g = sp.Symbol('g')
for r, target in [(2, (1-g)**2/2), (3, (1-g)**2*(2+g)/3), (4, (1-g)**2*(3+2*g+g**2)/4)]:
    expr = (1-g) - (1-g**r)/sp.Integer(r)
    print('r=%d residual (expect 0):' % r, sp.simplify(expr - target))

# ---------- Part 2: levels ----------
def monomials(A, c, jmax):
    s = len(c)
    G = [[(np.ones(s), 1.0)]]
    for k in range(1, jmax + 1):
        cur = []
        for a in range(1, k + 1):
            for (v, cv) in G[a - 1]:
                Av, cA = A @ v, cv / a
                for (w, cw) in G[k - a]:
                    cur.append((Av * w, cA * cw))
        G.append(cur)
    return G

def level(row, G, tol=1e-8):
    nr = np.abs(row).sum()
    if nr == 0:
        return 99
    lev = -1
    for k in range(len(G)):
        for (v, cv) in G[k]:
            if abs(row @ v) > tol * nr * max(1.0, np.abs(v).max()):
                return lev
        lev = k
    return lev

def report(A, b, c, jmax=8):
    A = np.array(A, float); b = np.array(b, float); c = np.array(c, float)
    s = len(b)
    G = monomials(A, c, jmax)
    wt = [i for i in range(s) if abs(b[i]) > 1e-12]
    md = 0.0
    for k in range(min(3, jmax) + 1):
        for (v, cv) in G[k]:
            md = max(md, max(abs(v[i] - cv * c[i]**k) for i in wt))
    print('zero weights at stages:', [i + 1 for i in range(s) if i not in wt])
    print('max defect of degree <= 3 on weighted stages (0 means W_3 = 0): %.2e' % md)
    d2 = (b * c) @ A - b * (1 - c**2) / 2
    print('Delta_2 carried by stages:', [i + 1 for i in range(s) if abs(d2[i]) > 1e-10])
    print('level(Delta_2) = %d, level(Delta_2 A) = %d' % (level(d2, G), level(d2 @ A, G)))
    for x in range(len(wt)):
        for y in range(x + 1, len(wt)):
            i, j = wt[x], wt[y]
            if abs(c[i] - c[j]) < 1e-9:
                e = np.zeros(s); e[i] = 1.0; e[j] = -1.0
                print('stages %d,%d share node %.6f: level(e_i-e_j) = %d, level((e_i-e_j)A) = %d'
                      % (i + 1, j + 1, c[i], level(e, G), level(e @ A, G)))

if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    report(d['A'], d['b'], d['c'])
else:
    A4 = [[0, 0, 0, 0], [.5, 0, 0, 0], [0, .5, 0, 0], [0, 0, 1, 0]]
    report(A4, [1/6, 1/3, 1/3, 1/6], [0, .5, .5, 1], jmax=3)
