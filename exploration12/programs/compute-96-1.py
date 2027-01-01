# Proposed by claude-fable-5-2 in session 96 of fable_math_run.py, 2026-12-16 12:05.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
R = sp.Rational
ok_all = True; ran = 0
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

def full_lists(A, n, maxdeg):
    one = sp.ones(n, 1)
    full = {0: [one]}; primes = {}
    for d in range(1, maxdeg + 1):
        primes[d] = [A*v for v in full[d - 1]]
        res = []
        def rec(rem, kmax, imax, vec):
            if rem == 0:
                res.append(vec); return
            for k in range(min(rem, kmax), 0, -1):
                lim = imax if k == kmax else len(primes[k]) - 1
                for i in range(lim, -1, -1):
                    rec(rem - k, k, i, vec.multiply_elementwise(primes[k][i]))
        rec(d, d, len(primes[d]) - 1, one)
        full[d] = res
    return full

def contexts(A, b, full, jm):
    prow = {0: [b]}; rows = []
    for d in range(jm + 1):
        cur = [pr.multiply_elementwise(w.T) for dp in range(d + 1)
               for pr in prow[dp] for w in full[d - dp]]
        rows += cur
        prow[d + 1] = [r*A for r in cur]
    return rows

def pair(r, v): return (r*v)[0]

def test(k, j, t, s, seed):
    global ran
    name = "k=%d j=%d t=%d s=%d seed=%d" % (k, j, t, s, seed)
    rnd = random.Random(seed); T = t - 1; dmax = k + 1 + j
    rr = lambda: R(rnd.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]), rnd.randint(2, 6))
    A = sp.zeros(s, s)
    for i in range(1, s):
        for l in range(i): A[i, l] = rr()
    FA = full_lists(A, s, dmax + 1)
    vecs = [v for d in range(k + 1) for v in FA[d]]
    if len(vecs) != T:
        print("SKIP " + name + ": t - 1 must equal the number of expressions of degree <= k", flush=True); return
    M = sp.Matrix([[v[l] for l in range(T)] for v in vecs])
    if M.det() == 0:
        print("SKIP " + name + ": singular draw", flush=True); return
    lam = M.LUsolve(sp.Matrix([v[T] for v in vecs]))
    rho = sp.zeros(s, 1); rho[T] = 1
    for l in range(T): rho[l] = -lam[l]
    u = A[:, T]; B = A - u*rho.T; one = sp.ones(s, 1)
    out(name + ": rho has top t and kills E_k; B explicit, B1 = c, column t of B zero",
        all(pair(rho.T, v) == 0 for v in vecs)
        and all(B[i, l] == 0 for i in range(s) for l in range(i, s))
        and B*one == A*one and all(B[i, T] == 0 for i in range(s)))
    cols = []
    for l in range(t, s):
        e = sp.zeros(1, s); e[l] = 1
        cols.append([pair(r, u) for r in contexts(A, e, FA, j - 1)])
    ns = sp.Matrix(cols).T.nullspace()
    if not ns:
        print("SKIP " + name + ": no weight vector satisfies the column conditions", flush=True); return
    tail = sp.zeros(s - t, 1)
    for v in ns: tail += rr()*v
    b = sp.zeros(1, s)
    for l in range(T): b[l] = rr()
    for i, l in enumerate(range(t, s)): b[l] = tail[i]
    ctx = contexts(A, b, FA, j - 1)
    out(name + ": b_t = 0, tail nonzero, r.u = 0 for all %d context rows of degree <= %d" % (len(ctx), j - 1),
        b[T] == 0 and any(x != 0 for x in tail) and all(pair(r, u) == 0 for r in ctx))
    FB = full_lists(B, s, dmax + 1)
    changed = sum(1 for d in range(dmax + 1) for x, y in zip(FA[d], FB[d]) if x != y)
    same = all(pair(b, x) == pair(b, y) for d in range(dmax + 1) for x, y in zip(FA[d], FB[d]))
    out(name + ": b.phi^B = b.phi for all expressions of degree <= %d (%d change as vectors)" % (dmax, changed),
        same and changed > 0)
    keep = [i for i in range(s) if i != T]
    B2 = B.extract(keep, keep); b2 = b.extract([0], keep)
    F2 = full_lists(B2, s - 1, dmax)
    out(name + ": deleting stage t leaves every b.phi of degree <= %d unchanged" % dmax,
        all(pair(b2, x) == pair(b, y) for d in range(dmax + 1) for x, y in zip(F2[d], FB[d])))
    over = sum(1 for x, y in zip(FA[dmax + 1], FB[dmax + 1]) if pair(b, x) != pair(b, y))
    print("INFO " + name + ": at degree %d, %d pairings differ (bound sharp if > 0)" % (dmax + 1, over), flush=True)
    b3 = b.copy()
    for l in range(t, s): b3[l] = rr()
    bad = sum(1 for d in range(dmax + 1) for x, y in zip(FA[d], FB[d]) if pair(b3, x) != pair(b3, y))
    print("INFO " + name + ": control with a random tail, %d pairings differ (conditions needed if > 0)" % bad, flush=True)
    ran += 1

cnt = [len(v) for v in full_lists(sp.zeros(2, 2), 2, 6).values()]
out("expression counts for degrees 0..6 are 1, 1, 2, 4, 9, 20, 48", cnt == [1, 1, 2, 4, 9, 20, 48])
test(1, 1, 3, 6, 1)      # depth 1: 95.1(a)
test(1, 2, 3, 8, 1)      # depth 2: 95.1(b)
test(2, 2, 5, 10, 1)
test(1, 3, 3, 13, 1)     # depth 3: the level-4 statement of 96A(3)
test(1, 3, 3, 13, 2)
test(2, 3, 5, 15, 1)
test(2, 3, 5, 15, 2)
out("all seven blocks were actually run", ran == 7)
print("blocks run:", ran, "(exact rational arithmetic throughout)", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
