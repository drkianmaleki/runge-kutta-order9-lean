# Proposed by claude-fable-5-2 in session 12 of fable_math_run.py, 2026-12-09 13:17.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import sympy as sp

R = sp.Rational
# ---------- Part 1: algebra ----------
s4, s5, a54, g = sp.symbols('s4 s5 a54 g')
m1 = g**2/(2*s4); m2 = g**3/(3*s4)
sol = sp.solve([s5*m1 + a54*g, s5*m2 + a54*g**2], [s5, a54], dict=True)
print('L12.1 solutions (expect only s5 = a54 = 0):', sol)

S, T, bj, c, gam = sp.symbols('S T b_j c gamma')
st = sp.solve([S + T - bj*(1 - c), gam*S + T - bj*(1 - c**2)/2], [S, T], dict=True)[0]
print('T12C step 2, S =', sp.factor(st[S]), ' (expect b_j (1-c)^2 / (2 (1-gamma)))')

ga, gb, Xi, z = sp.symbols('gamma_a gamma_b Xi z')
gr = {r: sp.cancel(((1 - ga) - (1 - ga**r)/R(r))/(1 - ga)**2) for r in (2, 3, 4)}
print('g_r:', gr)
eqs = [S*(gb**(r - 1) - 1) - Xi*gr[r] for r in (2, 3, 4)]
G = sp.groebner(eqs + [Xi*(ga - 1)*z - 1], z, S, gb, Xi, ga, order='lex')
print('T12A step 4, Groebner basis with Xi != 0, gamma_a != 1 (expect [1]):', G.exprs)

# ---------- Part 2: calibration on a stored tableau ----------
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); cc = np.array(d['c'], float)
    n = len(cc); tol = 1e-8

    def basis(M):
        U, sv, _ = np.linalg.svd(M, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for a in range(1, deg):
            Ra = A @ E[a - 1]; Eb = E[deg - a]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))
    E4 = E[4]
    print('stages %d, dim E_4 = %d, dim N_4 = %d' % (n, E4.shape[1], n - E4.shape[1]))

    def Delta(r):
        return (b*cc**(r - 1)) @ A - b*(1 - cc**r)/r
    print('|Delta_1| =', np.abs(Delta(1)).max())
    Kc = 630*(cc**4 - 20/9*cc**3 + 5/3*cc**2 - 10/21*cc + 5/126)
    kap = b*Kc; kap[0] -= 1.0
    print('kappa_4 . E_4 (expect 0):', np.abs(kap @ E4).max())
    for r in (2, 3, 4):
        print('Delta_%d . E_4 (expect 0): %.2e, entry at last stage: %.2e'
              % (r, np.abs(Delta(r) @ E4).max(), abs(Delta(r)[-1])))
    d4 = A @ cc**3 - cc**4/4
    print('(b o d_4) . E_4 (expect 0):', np.abs((b*d4) @ E4).max())
    # N_4^0: rows of N_4 vanishing at the last stage
    U, sv, _ = np.linalg.svd(E4, full_matrices=True)
    N4 = U[:, E4.shape[1]:].T
    print('dim N_4^0 =', N4.shape[0] - (1 if np.abs(N4[:, -1]).max() > tol else 0))
    D2 = Delta(2); supp = [i + 1 for i in range(n) if abs(D2[i]) > tol]
    print('support of Delta_2 (1-based):', supp)
    print('nodes there:', [round(float(cc[i - 1]), 10) for i in supp])
    print('Delta_2 / b there:', [float(D2[i - 1]/b[i - 1]) if abs(b[i - 1]) > tol else None for i in supp])
    p = supp[-1] - 1
    print('nodes above p (expect all 1):', cc[p + 1:])
    gnum = {2: 0.5, 3: (2 + cc[p])/3, 4: (3 + 2*cc[p] + cc[p]**2)/4}
    for r in (2, 3, 4):
        print('top identity r=%d (expect 0): %.2e' % (r, Delta(r)[p] - b[p]*(1 - cc[p])**2*gnum[r]))
