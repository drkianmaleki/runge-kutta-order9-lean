# Proposed by claude-fable-5-2 in session 145 of fable_math_run.py, 2026-12-17 12:15.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

from fractions import Fraction as Fr
import random, time
T0 = time.time(); ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + "  [%.1fs]" % (time.time() - T0), flush=True)
def trees_upto(N):
    T = {1: [()]}
    for n in range(2, N + 1):
        S = set()
        def rec(rem, acc):
            if rem == 0:
                S.add(tuple(sorted(acc))); return
            for k in range(1, rem + 1):
                for t in T[k]:
                    rec(rem - k, acc + [t])
        rec(n - 1, [])
        T[n] = sorted(S)
    return T
TR = trees_upto(6)
out("A0 rooted trees with 1..6 vertices: 1, 1, 2, 4, 9, 20", [len(TR[n]) for n in range(1, 7)] == [1, 1, 2, 4, 9, 20])
def size(t): return 1 + sum(size(ch) for ch in t)
def kap(t):                      # interpretation of phi_t is kap(t) * x^(size-1)
    r = Fr(1)
    for ch in t: r *= kap(ch) / size(ch)
    return r
def phi(t, A, s, memo):
    if t in memo: return memo[t]
    v = [Fr(1)] * s
    for ch in t:
        w = phi(ch, A, s, memo)
        v = [v[i] * sum(A[i][j] * w[j] for j in range(i)) for i in range(s)]
    memo[t] = v; return v
def rref(M, ncol):
    M = [r[:] for r in M]; piv = []; r = 0
    for col in range(ncol):
        if r == len(M): break
        p = next((i for i in range(r, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        pv = M[r][col]; M[r] = [x / pv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col] != 0:
                f = M[i][col]; M[i] = [x - f * y for x, y in zip(M[i], M[r])]
        piv.append(col); r += 1
    return M[:r], piv
def defects(A, c, s, j):         # spanning set of D_j
    memo = {}; rows = []
    for n in range(1, j + 2):
        for t in TR[n]:
            v = phi(t, A, s, memo); k = kap(t)
            rows.append([v[i] - k * c[i] ** (n - 1) for i in range(s)])
    return rows
def rand_tab(rng, s, pool, pcopy):
    c = [Fr(0)]; A = [[Fr(0)] * s for _ in range(s)]
    for i in range(1, s):
        if i >= 2 and rng.random() < pcopy:
            k = rng.randrange(0, i); A[i] = A[k][:]; c.append(c[k])
        else:
            ci = rng.choice(pool)
            for j in range(1, i):
                A[i][j] = Fr(rng.randint(-3, 3), rng.randint(1, 3)) if rng.random() < 0.7 else Fr(0)
            A[i][0] = ci - sum(A[i][1:i]); c.append(ci)
    return A, c
def check(A, c, s):              # returns (ok, stagnations, stagnations with 1 <= dim < s-1)
    red = [rref(defects(A, c, s, j), s) for j in range(1, 6)]
    ok = True; nst = 0; nnt = 0
    for j in range(1, 5):
        R, piv = red[j - 1]; d = len(piv)
        if d != len(red[j][1]): continue
        nst += 1; nnt += (1 <= d < s - 1)
        for i in range(s):
            ok = ok and all(R[r][i] * (c[piv[r]] - c[i]) == 0 for r in range(d))      # step 3
            ok = ok and c[i] == sum(R[r][i] * c[piv[r]] for r in range(d))            # step 5, P(i)
            ok = ok and (c[i] == 0 or any(c[piv[r]] == c[i] for r in range(d)))       # step 6
        ok = ok and len({x for x in c if x != 0}) <= d
    return ok, nst, nnt
rng = random.Random(145)
pool1 = [Fr(k, 11) for k in range(1, 12)]
ok1 = True; st1 = 0
for _ in range(40):
    s = rng.randint(4, 7); A, c = rand_tab(rng, s, pool1, 0.0)
    o, a, b_ = check(A, c, s); ok1 = ok1 and o; st1 += a
out("A1 Lemma 145.1 on 40 random tableaux without copies (stagnations met: %d)" % st1, ok1)
pool2 = [Fr(0), Fr(1, 2), Fr(1, 3), Fr(1)]
ok2 = True; st2 = 0; nt2 = 0
for _ in range(150):
    s = rng.randint(5, 7); A, c = rand_tab(rng, s, pool2, 0.5)
    o, a, b_ = check(A, c, s); ok2 = ok2 and o; st2 += a; nt2 += b_
out("A2 Lemma 145.1 on 150 random tableaux with copied rows and repeated nodes (stagnations: %d)" % st2, ok2)
out("A3 the lemma was exercised: %d stagnations with 1 <= dim D_j < s-1" % nt2, nt2 > 0)
okB = True
for _ in range(20):
    s = 6; A, c = rand_tab(rng, s, pool1, 0.0)
    i = rng.randint(1, 3); j = rng.randint(i + 1, 4)
    A[j] = A[i][:]; c[j] = c[i]
    b = [Fr(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(s)]
    keep = [k for k in range(s) if k != j]
    A2 = [[A[k][l] + (A[k][j] if l == i else 0) for l in keep] for k in keep]
    b2 = [b[k] + (b[j] if k == i else 0) for k in keep]
    m1 = {}; m2 = {}
    for n in range(1, 7):
        for t in TR[n]:
            v = phi(t, A, s, m1); v2 = phi(t, A2, s - 1, m2)
            okB = okB and v[i] == v[j] and [v[k] for k in keep] == v2
            okB = okB and sum(x * y for x, y in zip(b, v)) == sum(x * y for x, y in zip(b2, v2))
out("B1 Lemma 145.3(ii): merging two identical rows keeps every expression vector and every b.phi_t "
    "(trees up to 6 vertices, 20 tableaux)", okB)
print("VERDICT: exact rational arithmetic throughout. A1-A3 test Lemma 145.1 at levels j = 1..4 on random "
      "tableaux (steps 3, 5, 6 of its proof and the node count); this is a test on examples, not a proof. "
      "B1 tests the merging step of Lemma 145.3. Not tested: Corollary 145.2 at 12 stages (no 12-stage "
      "method of order 9 is known), Butcher's bound, Fang's Theorem 2.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
