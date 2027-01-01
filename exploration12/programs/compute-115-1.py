# Proposed by claude-fable-5-2 in session 115 of fable_math_run.py, 2026-12-17 02:49.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
from fractions import Fraction as F
import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def rnz():
    v = 0
    while v == 0: v = F(random.randint(-9, 9), random.randint(1, 7))
    return v
def gen(d, memo={}):
    if d in memo: return memo[d]
    res = set()
    def rec(rem, last, cur):
        if rem == 0:
            res.add(tuple(cur)); return
        for sz in range(1, rem + 1):
            for ch in gen(sz - 1):
                key = (sz, ch)
                if last is None or key <= last:
                    rec(rem - sz, key, cur + [ch])
    rec(d, None, [])
    memo[d] = sorted(res)
    return memo[d]
def val(e, A, n):
    v = [F(1)]*n
    for ch in e:
        u_ = val(ch, A, n)
        v = [v[i]*sum(A[i][j]*u_[j] for j in range(n)) for i in range(n)]
    return v
def weights(A, b, dmax=5):
    n = len(b)
    return [sum(b[i]*x for i, x in enumerate(val(e, A, n))) for d in range(dmax + 1) for e in gen(d)]
def rand_tab(n):
    A = [[rnz() if j < i else F(0) for j in range(n)] for i in range(n)]
    return A, [rnz() for _ in range(n)]
def d1_tab(s):
    while True:
        A, b = rand_tab(s)
        A[s-1] = [F(0)]*s
        c = [sum(A[i]) for i in range(s)]
        bs = sum(b[:s-1]) - 2*sum(b[j]*c[j] for j in range(s-1))
        if bs == 0: continue
        b[s-1] = bs
        for j in range(s-1):
            A[s-1][j] = (b[j]*(1 - c[j]) - sum(b[k]*A[k][j] for k in range(j+1, s-1)))/bs
        c[s-1] = sum(A[s-1])
        return A, b, c
out("C0 expression counts 1, 1, 2, 4, 9, 20 for degrees 0..5",
    [len(gen(d)) for d in range(6)] == [1, 1, 2, 4, 9, 20])
random.seed(115); ok1 = True
for trial in range(4):
    s = 8; A, b, c = d1_tab(s)
    Dl = lambda r, k: sum(b[i]*c[i]**(r-1)*A[i][k] for i in range(s)) - b[k]*(1 - c[k]**r)/r
    w = c[s-2]; d2 = [Dl(2, k) for k in range(s)]
    nu = [sum(d2[i]*A[i][k] for i in range(s)) for k in range(s)]
    ok1 = ok1 and c[s-1] == 1 and all(Dl(1, k) == 0 for k in range(s))
    ok1 = ok1 and all(d2[k] == b[k]*(1 - c[k])**2/2 - sum(b[l]*(1 - c[l])*A[l][k] for l in range(k+1, s))
                      for k in range(s))
    ok1 = ok1 and d2[s-1] == 0 and d2[s-2] == b[s-2]*(1 - w)**2/2
    ok1 = ok1 and Dl(3, s-2) == b[s-2]*(1 - w)**2*(2 + w)/3
    ok1 = ok1 and nu[s-1] == 0 and nu[s-2] == 0 and nu[s-3] == d2[s-2]*A[s-2][s-3]
out("C1 (U): D(1) holds, c_s = 1, column formula for Delta_2 at every stage, Delta_2(s) = 0, "
    "Delta_2(s-1) = b(1-w)^2/2, Delta_3(s-1) = b(1-w)^2(2+w)/3, nu(s) = nu(s-1) = 0, "
    "nu(s-2) = Delta_2(s-1) a_{s-1,s-2}", ok1)
ok2 = True
for (i, j) in [(0, 3), (2, 5), (1, 6), (3, 4)]:
    n = 8; A, b = rand_tab(n)
    A[j] = [A[i][k] if k < i else F(0) for k in range(n)]
    keep = [k for k in range(n) if k != j]
    A2 = [[A[k][l] + (A[k][j] if l == i else 0) for l in keep] for k in keep]
    b2 = [b[k] + (b[j] if k == i else 0) for k in keep]
    ok2 = ok2 and weights(A, b) == weights(A2, b2)
out("C2 merge: two equal rows i < j (i = 1 allowed: a zero row) give an (n-1)-stage tableau with the "
    "same b.phi for all 37 expressions of degree <= 5", ok2)
ok3 = True
for t in [2, 4, 6]:
    n = 8; A, b = rand_tab(n)
    b[t] = F(0)
    for k in range(n): A[k][t] = F(0)
    keep = [k for k in range(n) if k != t]
    ok3 = ok3 and weights(A, b) == weights([[A[k][l] for l in keep] for k in keep], [b[k] for k in keep])
out("C3 deletion: an unused zero-weight stage can be removed without changing any b.phi", ok3)
ok4 = True
for trial in range(3):
    n = 8; A, b = rand_tab(n); p, q = n - 3, n - 2
    A[q][p] = F(0)
    perm = list(range(n)); perm[p], perm[q] = q, p
    A2 = [[A[perm[k]][perm[l]] for l in range(n)] for k in range(n)]
    b2 = [b[perm[k]] for k in range(n)]
    expl = all(A2[k][l] == 0 for k in range(n) for l in range(k, n))
    ok4 = ok4 and expl and weights(A, b) == weights(A2, b2)
out("C4 swap: stages 10, 11 (here n-2, n-1) with a_{11,10} = 0 can be exchanged: explicit, same b.phi", ok4)
t, u = sp.symbols('t u')
lhs = sp.expand((3*t**2 - 15*u*t + 20*u**2)/60); q = sp.expand((t - 2*u)**2/4)
vals = [sp.simplify(lhs.coeff(t, k)/q.coeff(t, k)) for k in (2, 1, 0)]
out("C5 114B Case I-a: c (t-2u)^2/4 = (3t^2-15ut+20u^2)/60 needs c = 1/5, 1/4, 1/3 at t^2, t, 1",
    vals == [sp.Rational(1, 5), sp.Rational(1, 4), sp.Rational(1, 3)])
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N), coincident pair with top j <= 9): "
      "everything here is exact rational arithmetic. C0-C5 PASS confirms the identities (U) and the "
      "merge, deletion and swap steps used in Lemma 115.1, Theorem 115A and Remark 115.3. Not tested: "
      "the argument on tops in the 3-dimensional space N_4^0, the statement (W') (E_5-vectors are node "
      "functions on the weighted stages), the inputs 13A, 58.1, Theorem S, 31.1, 49C, and the open "
      "pieces (5-N'') (pair top 10, 11, 12) and (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
