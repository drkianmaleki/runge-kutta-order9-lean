# Proposed by claude-fable-5-2 in session 6 of fable_math_run.py, 2026-12-09 11:54.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import mpmath as mp, random
mp.mp.dps = 40

def run(branch, seed, tries=300):
    rnd = random.Random(seed)
    u = mp.mpf(rnd.uniform(0.05, 0.3)); tau = 2*u
    mid = [mp.mpf(z) for z in sorted(rnd.uniform(0.3, 0.95) for _ in range(4))]
    M = mp.matrix(5, 5); r = mp.matrix(5, 1)
    for i in range(4):
        for j in range(5):
            M[i, j] = mp.mpf(1)/(i + j + 2)
        r[i] = tau**(i + 1)
    for j in range(5):
        M[4, j] = 1
    k = mp.lu_solve(M, r)
    U = lambda s: sum(k[j]*s**j for j in range(5))
    U3 = lambda s: U(s)/(s - 1)
    kap0 = sum(k[j]/(j + 1) for j in range(5)) - 1
    Ik = lambda n: -mp.mpf(1)/((n + 3)*(n + 4)) + tau/((n + 2)*(n + 3))
    phi = lambda s: s*(s - tau)*(s - 1)

    def setup(c6, c11, a, b_, c_, E):
        nd = [u, c6] + mid + [c11]
        if branch == 'S1':
            p = lambda s: a*s
            pm = lambda s: b_ + c_*s
        else:
            p = lambda s: a + b_*s
            pm = lambda s: c_*(a + b_*s)
        d7 = [mp.fprod(nd[i] - nd[j] for j in range(7) if j != i) for i in range(7)]
        bw = [-p(n)*pm(n)/(E*n*U3(n)*(n - tau)*d7[i]) for i, n in enumerate(nd)]
        q = [-E*n*U3(n)/p(n) for n in nd]
        om = [-E*U3(n)/pm(n) for n in nd]
        return nd, p, pm, bw, q, om

    def F(*X):
        nd, p, pm, bw, q, om = setup(*X)
        c6, c11 = X[0], X[1]
        Q = [sum(bw[i]*phi(nd[i])*nd[i]**n for i in range(7)) - Ik(n) for n in range(3)]
        return Q + [om[6] - (1 - c11)**2/2, q[0] - u**2/2,
                    q[1] + c6**2*(c6 - 2*u)/(2*u)]

    for _ in range(tries):
        X0 = [rnd.uniform(0.2, 1.2), rnd.uniform(0.8, 1.2)] + [rnd.uniform(-2, 2) for _ in range(4)]
        try:
            X = mp.findroot(F, X0, tol=1e-28, maxsteps=80)
        except Exception:
            continue
        X = [X[i] for i in range(6)]
        nd, p, pm, bw, q, om = setup(*X)
        E = X[5]
        Qhi = [sum(bw[i]*phi(nd[i])*nd[i]**n for i in range(7)) - Ik(n) for n in range(3, 6)]
        V = mp.matrix([[1, 1, 1], [0, tau, 1], [0, tau**2, 1]])
        rhs = mp.matrix([mp.mpf(1)/(n + 1) - sum(bw[i]*nd[i]**n for i in range(7)) for n in range(3)])
        b1, bt, b12 = mp.lu_solve(V, rhs)
        quad = [sum(bw[i]*nd[i]**n for i in range(7)) + bt*tau**n + b12 - mp.mpf(1)/(n + 1)
                for n in range(3, 9)]
        P7 = lambda s: mp.fprod(s - m for m in nd)
        id1 = b1*U(0) - pm(0)*p(0)/(E*(-tau*P7(0))) - kap0
        id2 = bt*U(tau) - 1 + (tau - 1)*pm(tau)*p(tau)/(E*tau*P7(tau))
        print(branch, "seed", seed, "u =", mp.nstr(u, 8), "mid =", [mp.nstr(z, 6) for z in mid])
        print("  c6, c11, constants:", [mp.nstr(z, 12) for z in X])
        print("  Q3..Q5:", [mp.nstr(abs(z), 3) for z in Qhi])
        print("  quadrature 3..8:", [mp.nstr(abs(z), 3) for z in quad])
        print("  Cor 6B:", mp.nstr(abs(id1), 3), mp.nstr(abs(id2), 3))
        print("  b1, b4+b5, b12:", mp.nstr(b1, 12), mp.nstr(bt, 12), mp.nstr(b12, 12))
        return
    print(branch, "seed", seed, ": no root found in", tries, "tries")

for br in ('S1', 'S0'):
    for sd in range(1, 6):
        run(br, sd)
