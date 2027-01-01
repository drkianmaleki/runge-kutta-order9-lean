# Proposed by claude-fable-5-2 in session 1 of fable_math_run.py, 2026-12-09 10:41.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json, numpy as np
def load(path):
    d = json.load(open(path))
    return np.array(d["A"], float), np.array(d["b"], float), np.array(d["c"], float)
A, b, c = load(sys.argv[1]); s = len(b)
q = A[:, 1].copy()
Delta = lambda r: (b * c**(r-1)) @ A - b * (1 - c**r) / r
D1, D2, D3, D4 = Delta(1), Delta(2), Delta(3), Delta(4)
def fit(target, rows, idx=None):
    M = np.array(rows).T
    if idx is not None: M, target = M[idx], target[idx]
    x, *_ = np.linalg.lstsq(M, target, rcond=None)
    return np.linalg.norm(M @ x - target) / max(np.linalg.norm(target), 1e-300), x
print("|Delta_1| =", np.linalg.norm(D1), " b_2 =", b[1], " q_s =", q[-1], " Delta_2[stage 1] =", D2[0])
r, x = fit(b*q, [c*D2]);                  print("K1  b∘q = alpha c Delta_2      rel.resid", r, "alpha", x)
r, x = fit(b*q, [D2, c*D2]);              print("K1' b∘q in span(D2, cD2)       rel.resid", r, "coef", x)
r, x = fit((c-1)*b*q, [D2, c*D2, c*c*D2]);print("L4  (c-1)b∘q = h(c)Delta_2     rel.resid", r, "h", x)
r, x = fit((b*q) @ A, [D2, c*D2, c*c*D2]);print("K2  (b∘q)A = v'(c)Delta_2      rel.resid", r, "v'", x)
r, x = fit(D2 @ A, [D2, c*D2]);           print("K3  Delta_2 A = lin*Delta_2    rel.resid", r, "root", -x[0]/x[1], "c_{s-1}", c[-2])
r, x = fit(D3, [D2, c*D2]);               print("K4  Delta_3 = lin*Delta_2      rel.resid", r)
r, x = fit(D4, [D2, c*D2, c*c*D2]);       print("K4  Delta_4 = quad*Delta_2     rel.resid", r)
w = np.abs(b) > 1e-12
r, x = fit(A @ q, [q, c*q], idx=w);       print("K5  Aq in span(q,cq) on J      rel.resid", r, "(expected NOT small at 13 stages)")
