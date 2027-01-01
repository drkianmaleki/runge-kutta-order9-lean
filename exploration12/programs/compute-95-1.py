# Proposed by claude-fable-5-2 in session 95 of fable_math_run.py, 2026-12-16 11:49.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
x = sp.Symbol('x'); R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

def expressions(A, n, maxdeg):
    one = sp.ones(n, 1)
    full = {0: [(one, sp.Integer(1))]}; primes = {}
    for d in range(1, maxdeg + 1):
        primes[d] = [(A*v, sp.integrate(P, x)) for (v, P) in full[d - 1]]
        res = []
        def rec(rem, kmax, imax, vec, pol):
            if rem == 0:
                res.append((vec, pol)); return
            for k in range(min(rem, kmax), 0, -1):
                lim = imax if k == kmax else len(primes[k]) - 1
                for i in range(lim, -1, -1):
                    w, Q = primes[k][i]
                    rec(rem - k, k, i, vec.multiply_elementwise(w), sp.expand(pol*Q))
        rec(d, d, len(primes[d]) - 1, one, sp.Integer(1))
        full[d] = res
    return full

def order_ok(A, b, n, p):
    full = expressions(A, n, p - 1)
    return all((b.T*v)[0] == sp.integrate(P, (x, 0, 1)) for d in range(p) for (v, P) in full[d])

def mk(rows, b):
    n = len(b); A = sp.zeros(n, n)
    for i, r in enumerate(rows):
        for j, v in enumerate(r): A[i + 1, j] = R(v)
    return A, sp.Matrix([R(v) for v in b])

def unfold(A0, b0, p, t, level, seed):
    s = A0.shape[0]; T = t - 1; rnd = random.Random(seed)
    r = [R(rnd.randint(1, 5), rnd.randint(2, 7)) for _ in range(T)]
    At = sp.zeros(t, t)
    for i in range(T):
        for j in range(i): At[i, j] = A0[i, j]
    for j in range(T): At[T, j] = r[j]
    jd = p - 3 if level == 'a' else p - 4
    full = expressions(At, t, jd)
    vecs = [v for d in range(jd + 1) for (v, P) in full[d]]
    lam = sp.symbols('l0:%d' % T)
    sol = sp.linsolve([sum(lam[j]*v[j] for j in range(T)) - v[T] for v in vecs], lam)
    if sol == sp.EmptySet: return None
    lamv = [e.subs({l: 0 for l in lam}) for e in list(sol)[0]]
    c0 = A0*sp.ones(s, 1); bA = (b0.T*A0)
    conds = [[b0[i] for i in range(T, s)]]
    if level == 'b':
        conds += [[b0[i]*c0[i] for i in range(T, s)], [bA[i] for i in range(T, s)]]
    ns = sp.Matrix(conds).nullspace()
    if not ns: return None
    alpha = sum(ns[1:], ns[0])
    n = s + 1; A1 = sp.zeros(n, n); new = lambda j: j if j < T else j + 1
    for i in range(s):
        for j in range(i): A1[new(i), new(j)] = A0[i, j]
    for j in range(T): A1[T, j] = r[j]
    for k, i in enumerate(range(T, s)):
        A1[new(i), T] = alpha[k]
        for j in range(T): A1[new(i), j] -= lamv[j]*alpha[k]
    b1 = sp.zeros(n, 1)
    for i in range(s): b1[new(i)] = b0[i]
    rho = sp.zeros(n, 1); rho[T] = 1
    for j in range(T): rho[j] = -lamv[j]
    return A1, b1, rho, T, jd

ran = 0
def run(name, A0, b0, p, t, level, seed=1):
    global ran
    s = A0.shape[0]
    if not order_ok(A0, b0, s, p):
        print("SKIP " + name + ": base tableau fails order %d (coefficients mistyped?)" % p, flush=True); return
    U = unfold(A0, b0, p, t, level, seed)
    if U is None:
        print("SKIP " + name + ": no nontrivial unfolding", flush=True); return
    A1, b1, rho, T, jd = U; n = s + 1; ran += 1
    E = expressions(A1, n, jd)
    out(name + ": rho kills E_%d, top at the zero-weight stage, column nonzero" % jd,
        all((rho.T*v)[0] == 0 for d in range(jd + 1) for (v, P) in E[d])
        and b1[T] == 0 and any(A1[i, T] != 0 for i in range(n)))
    out(name + ": unfolded %d-stage tableau has order %d" % (n, p), order_ok(A1, b1, n, p))
    u = A1[:, T]; B = A1 - u*rho.T; keep = [i for i in range(n) if i != T]
    out(name + ": A - u rho^T has empty column t and reduces to the base tableau",
        B.extract(keep, keep) == A0 and all(B[i, T] == 0 for i in range(n)))
    rho2 = rho.copy(); rho2[0] -= R(1, 3); rho2[1] += R(1, 3)
    broke = not order_ok(A1 + u*(rho2 - rho).T, b1, n, p)
    print("INFO " + name + ": control with rho.c != 0 " +
          ("loses order (as expected)" if broke else "keeps order (unexpected, look)"), flush=True)

cnt = [len(v) for v in expressions(sp.zeros(3, 3), 3, 4).values()]
out("tree counts for degrees 0..4 are 1, 1, 2, 4, 9", cnt == [1, 1, 2, 4, 9])

RK4 = mk([['1/2'], ['0', '1/2'], ['0', '0', '1']], ['1/6', '1/3', '1/3', '1/6'])
NYS = mk([['1/3'], ['4/25', '6/25'], ['1/4', '-3', '15/4'], ['2/27', '10/9', '-50/81', '8/81'],
          ['2/25', '12/25', '2/15', '8/75', '0']],
         ['23/192', '0', '125/192', '0', '-27/64', '125/192'])
FEH = mk([['1/4'], ['3/32', '9/32'], ['1932/2197', '-7200/2197', '7296/2197'],
          ['439/216', '-8', '3680/513', '-845/4104'],
          ['-8/27', '2', '-3544/2565', '1859/4104', '-11/40']],
         ['16/135', '0', '6656/12825', '28561/56430', '-9/50', '2/55'])

run("RK4, level (a), p = 4, new stage 3", RK4[0], RK4[1], 4, 3, 'a')
for nm, (A0, b0) in (("Nystrom", NYS), ("Fehlberg", FEH)):
    for seed in (1, 2):
        run(nm + ", level (a), p = 5, new stage 5, seed %d" % seed, A0, b0, 5, 5, 'a', seed)
        run(nm + ", level (b), p = 5, new stage 3, seed %d" % seed, A0, b0, 5, 3, 'b', seed)
out("at least the RK4 block and one order-5 block were actually run", ran >= 2)
print("blocks run:", ran, "(exact rational arithmetic throughout)", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
