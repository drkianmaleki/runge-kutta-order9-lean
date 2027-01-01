# Proposed by claude-fable-5-2 in session 116 of fable_math_run.py, 2026-12-17 03:03.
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
        v = [v[i]*sum(A[i][j]*u_[j] for j in range(i)) for i in range(n)]
    return v
def wts(A, b, degs):
    n = len(b)
    return [sum(b[i]*x for i, x in enumerate(val(e, A, n))) for d in degs for e in gen(d)]
def low(m):
    return [[rnz() if j < i else F(0) for j in range(m)] for i in range(m)]
def nullrow(A0, m, d):
    vecs = [val(e, A0, m) for k in range(d + 1) for e in gen(k)]
    M = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in v] for v in vecs])
    r = sp.zeros(m, 1)
    for z in M.nullspace(): r += random.randint(1, 5)*z
    return [F(int(sp.Rational(x).p), int(sp.Rational(x).q)) for x in r]
def build(d, m, used):
    A0 = low(m); rho = nullrow(A0, m, d)
    n = m + 2 + (1 if used else 0)
    A = [r + [F(0)]*(n - m) for r in A0]
    r1 = [rnz() for _ in range(m)]
    A.append(r1 + [F(0)]*(n - m))
    A.append([r1[j] + rho[j] for j in range(m)] + [F(0)]*(n - m))
    while True:
        b = [rnz() for _ in range(n)]
        if b[m] + b[m+1] != 0: break
    bb = b[m] + b[m+1]
    abar = [(b[m]*A[m][j] + b[m+1]*A[m+1][j])/bb for j in range(m)]
    A2 = [r + [F(0)]*(n - 1 - m) for r in A0] + [abar + [F(0)]*(n - 1 - m)]
    b2 = b[:m] + [bb]
    if used:
        lam = rnz(); r3 = [rnz() for _ in range(m)]
        A.append(r3 + [lam*b[m], lam*b[m+1], F(0)])
        A2.append(r3 + [lam*bb, F(0)])
        b2 = b2 + [b[m+2]]
    return A, b, A2, b2, any(x != 0 for x in rho)
out("C0 expression counts 1, 1, 2, 4, 9, 20, 48 for degrees 0..6",
    [len(gen(d)) for d in range(7)] == [1, 1, 2, 4, 9, 20, 48])
random.seed(116); num = 0
for d, m in [(1, 5), (2, 6)]:
    for used in (False, True):
        num += 1
        A, b, A2, b2, nz = build(d, m, used)
        same = wts(A, b, range(2*d + 4)) == wts(A2, b2, range(2*d + 4))
        ctrl = wts(A, b, [2*d + 4]) != wts(A2, b2, [2*d + 4])
        kind = "pair used by the last stage in ratio b_j:b_k" if used else "terminal pair"
        out("M%d merge, d = %d, %s: rho != 0, every b.phi of degree <= %d unchanged (%d -> %d stages); "
            "control: some b.phi of degree %d changes" % (num, d, kind, 2*d + 3, len(b), len(b2), 2*d + 4),
            nz and same and ctrl)
def d1_tab(s):
    while True:
        A = low(s); b = [rnz() for _ in range(s)]
        A[s-1] = [F(0)]*s
        c = [sum(A[i]) for i in range(s)]
        bs = sum(b[:s-1]) - 2*sum(b[j]*c[j] for j in range(s-1))
        if bs == 0: continue
        b[s-1] = bs
        for j in range(s-1):
            A[s-1][j] = (b[j]*(1 - c[j]) - sum(b[k]*A[k][j] for k in range(j+1, s-1)))/bs
        c[s-1] = sum(A[s-1])
        return A, b, c
ok1 = True
for trial in range(4):
    s = 8; A, b, c = d1_tab(s)
    Dl = lambda r, k: sum(b[i]*c[i]**(r-1)*A[i][k] for i in range(s)) - b[k]*(1 - c[k]**r)/r
    ok1 = ok1 and c[s-1] == 1 and all(Dl(1, k) == 0 for k in range(s))
    ok1 = ok1 and all(Dl(3, k) == 2*Dl(2, k) - b[k]*(1 - c[k])**3/3
                      + sum(b[l]*(1 - c[l])**2*A[l][k] for l in range(k+1, s)) for k in range(s))
out("C1 (U3): Delta_3(k) = 2 Delta_2(k) - b_k (1-c_k)^3/3 + sum_{l>k} b_l (1-c_l)^2 a_lk under D(1)", ok1)
p1, p2, B1, B2 = sp.symbols('p1 p2 B1 B2')
X = B2*p2**2/(2*B1*p1)
out("C2 second node: B1 p1 X = B2 p2^2/2 and B1 p1^2 X = B2 p2^3/3 force 3 p1 = 2 p2",
    sp.simplify(B1*p1**2*X - B2*p2**3/3 - B2*p2**2*(3*p1 - 2*p2)/6) == 0)
t, y = sp.symbols('t y'); R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
q = sp.expand(D.subs(t, 1 - y))
out("Q1 q(y) = D(1-y) = y^4 - 16y^3/9 + y^2 - 4y/21 + 1/126",
    sp.expand(q - (y**4 - R(16, 9)*y**3 + y**2 - R(4, 21)*y + R(1, 126))) == 0)
out("Q2 tD orthogonal to P_3 on [0,1], int D = 1/630, D(1) = 1/126",
    all(sp.integrate(t*D*t**k, (t, 0, 1)) == 0 for k in range(4))
    and sp.integrate(D, (t, 0, 1)) == R(1, 630) and D.subs(t, 1) == R(1, 126))
q32 = sp.expand(q.subs(y, R(3, 2)*y))
res = sp.resultant(126*q, 126*q32, y)
print("   Res_y(126 q(y), 126 q(3y/2)) =", res, flush=True)
out("Q3 (R32) exact: the resultant is nonzero and gcd(q(y), q(3y/2)) = 1, so no two roots of "
    "D(1-y) are in ratio 3:2", res != 0 and sp.degree(sp.gcd(sp.Poly(126*q, y), sp.Poly(126*q32, y))) == 0)
rts = sorted(sp.re(r) for r in sp.Poly(126*q, y).nroots(n=30))
print("   roots y of q:", [sp.N(r, 12) for r in rts], flush=True)
print("   q(3y/2):     ", [sp.N(q.subs(y, R(3, 2)*r), 6) for r in rts], flush=True)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N), coincident pair with top 12, and pair "
      "{10,11} with a_{11,10} = 0): everything above the root table is exact rational arithmetic; the "
      "root table is 30-digit numbers for comparison with the hand values -0.0021, +0.0037, +0.0022. "
      "M1-M4 PASS confirms the merge Lemma 116.2 in its two uses; C1, C2 PASS the column step of "
      "Theorem 116A Case 3(b); Q3 PASS certifies (R32) exactly, which closes Case 3(b). Not tested: "
      "Lemma 116.1 (dim N_5 <= 2), the three-row arguments, the statement (W'), the inputs 13A, 58.1, "
      "Theorem S, 31.1, 49C, 113.1, 114.1, and the open frames of Proposition 116.3.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
