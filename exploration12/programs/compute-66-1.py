# Proposed by claude-fable-5-2 in session 66 of fable_math_run.py, 2026-12-11 14:13.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

X, W, Y = sp.symbols('X W Y')
def dl(x): return sp.Matrix([[x, x**2, x**3]])            # delta at node 1-x on Q, basis (1-t)^j
def In(x): return sp.Matrix([[x**2/2, x**3/3, x**4/4]])   # integral from 1-x to 1
def same(a, b): return sp.simplify(a - b) == 0

# (I4)
d4 = sp.factor(sp.Matrix.vstack(dl(W), In(W), In(Y)).det())
print("  det(delta_W, I_W, I_Y) =", d4, flush=True)
out("(I4) det = -W^4 Y^2 (Y-W)^2/24", same(d4, -W**4*Y**2*(Y - W)**2/24))

# (I1) at equal nodes: delta_X and I_X independent
out("(I1) delta_X, I_X independent (minor -X^4/6)",
    same(dl(X)[0]*In(X)[1] - dl(X)[1]*In(X)[0], -X**4/6))

# Case B, m = 3: X*Delta_{phi_1} - Delta_{phi_2}
out("Case B: X*I_X(phi_1) - I_X(phi_2) = X^3/6 and the delta-parts cancel",
    same(X*In(X)[0] - In(X)[1], X**3/6) and same(X*dl(X)[0] - dl(X)[1], 0))

# stage-10 values
b11, b10, a = sp.symbols('b11 b10 a')
beta = b11*X**2/2
out("Delta_2(10) = 0 (weighted) gives a_{11,10} = b10 W^2/(2 b11 X)",
    same(sp.solve(sp.Eq(-b11*X*a + b10*W**2/2, 0), a)[0], b10*W**2/(2*b11*X)))
out("Delta_2(e) = -beta with e = 10 gives a_{11,e} = X/2",
    same(sp.solve(sp.Eq(-b11*X*a, -beta), a)[0], X/2))

random.seed(66)
def rnd(lo=-9, hi=9, den=7):
    while True:
        v = R(random.randint(lo, hi), random.randint(1, den))
        if v != 0:
            return v
def distinct(n, avoid=()):
    s = []
    while len(s) < n:
        v = rnd()
        if v not in s and v not in avoid:
            s.append(v)
    return s

# a row killing P_4 on six distinct nodes is one-dimensional and nowhere zero
good = True
for _ in range(3):
    xs = distinct(6)
    ns = sp.Matrix(5, 6, lambda i, j: xs[j]**i).nullspace()
    good = good and len(ns) == 1 and all(v != 0 for v in ns[0])
out("six nodes, moments 0..4: null space of dimension 1, no zero entry", good)

# chi_j = 1/(tau_j Pi'(c_j)): moments of chi*tau
good = True
for _ in range(3):
    c = distinct(3); tau = distinct(3)
    chi = [1/(tau[j]*sp.prod([c[j] - c[l] for l in range(3) if l != j])) for j in range(3)]
    m = [sum(chi[j]*tau[j]*c[j]**k for j in range(3)) for k in range(3)]
    good = good and m == [0, 0, 1]
out("66B(b): sum chi tau c^k = 0, 0, 1 for k = 0, 1, 2", good)

# dependency of four deltas on Q: one-dimensional, no zero entry
good = True
for _ in range(3):
    xs = distinct(4)
    ns = sp.Matrix(3, 4, lambda i, j: xs[j]**(i + 1)).nullspace()
    good = good and len(ns) == 1 and all(v != 0 for v in ns[0])
out("66B(b): four deltas on Q have one dependency, no zero entry", good)

# Lemma 66.1: fold bookkeeping on exact random data
def fold_test(seed):
    random.seed(seed)
    classes = [[1], [2], [3], [4, 5], [6, 11], [7, 9], [8], [10]]
    wst = {4: 11, 5: 9, 6: 8, 7: 10}                 # class index -> weighted stage
    nodes = distinct(len(classes), avoid=(R(1),))
    cnode = {}
    for q, K in enumerate(classes):
        for i in K:
            cnode[i] = nodes[q]
    b = {i: R(0) for i in range(1, 12)}
    for q, w in wst.items():
        b[w] = rnd()
    b[1] = rnd()
    A = {i: {j: (rnd() if j < i else R(0)) for j in range(1, 12)} for i in range(1, 12)}
    eta = {j: (rnd() if j <= 5 else R(0)) for j in range(1, 12)}
    zeta = {j: R(0) for j in range(1, 12)}
    zz = rnd(); zeta[4] = zz; zeta[5] = -zz          # zero class sums
    xL = {4: rnd(), 5: rnd(), 6: R(0), 7: R(0)}
    mu = {q: min(classes[q]) for q in wst}
    for q in (4, 5):
        w, m0 = wst[q], mu[q]
        for j in range(1, 12):
            A[w][j] = A[m0][j] + xL[q]*eta[j] + (zeta[j] if q == 4 else R(0))
    lower = all(A[i][j] == 0 for i in range(1, 12) for j in range(i, 12))
    def dv(i): return dl(1 - cnode[i])
    def iv(i): return In(1 - cnode[i])
    ghat = [sum(eta[i] for i in K) for K in classes]
    Psi_part = sum((b[wst[q]]*xL[q]*dv(wst[q]) for q in wst), sp.zeros(1, 3))
    ok = lower
    F = []
    for qK, K in enumerate(classes):
        lhs = sp.zeros(1, 3)
        for i in K:
            lhs += sum((b[wst[q]]*A[wst[q]][i]*dv(wst[q]) for q in wst), sp.zeros(1, 3)) - b[i]*iv(i)
        FK = sum((b[wst[q]]*sum(A[mu[q]][i] for i in K)*dv(wst[q]) for q in wst), sp.zeros(1, 3)) \
             - sum(b[i] for i in K)*iv(K[0])
        F.append(FK)
        ok = ok and (lhs - FK - ghat[qK]*Psi_part) == sp.zeros(1, 3)
    # top two weighted classes by minimum: [10] (index 7), then [8] (index 6)
    ok = ok and F[7] == -b[10]*iv(10)
    ok = ok and F[6] == b[10]*A[10][8]*dv(10) - b[8]*iv(8)
    return ok
out("66.1: folded identity and triangularity, three seeds", all(fold_test(s) for s in (1, 2, 3)))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
