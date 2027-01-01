# Proposed by claude-fable-5-2 in session 2 of fable_math_run.py, 2026-12-09 10:55.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

from mpmath import mp, mpf, polyroots, matrix, lu_solve
import random
mp.dps = 40
Dc = [mpf(1), -mpf(20)/9, mpf(5)/3, -mpf(10)/21, mpf(5)/126]
def pv(co, x):
    r = mpf(0)
    for a in co: r = r*x + a
    return r
D  = lambda x: pv(Dc, x)
dD = lambda x: 4*x**3 - mpf(20)/3*x**2 + mpf(10)/3*x - mpf(10)/21
xi = sorted([r.real for r in polyroots(Dc, maxsteps=500, extraprec=300)])
V = matrix(4, 4)
for m in range(4):
    for k in range(4): V[m, k] = xi[k]**m
w = lu_solve(V, matrix([mpf(1)/(m+2) for m in range(4)]))
w = [w[k] for k in range(4)]
print("Gauss weights > 0:", all(x > 0 for x in w),
      " exact to degree 7:", max(abs(sum(w[k]*xi[k]**m for k in range(4)) - mpf(1)/(m+2)) for m in range(8)),
      " sum w/xi - 24/25:", abs(sum(w[k]/xi[k] for k in range(4)) - mpf(24)/25))
random.seed(11)
for branch in ("d1", "d2"):
    while True:
        nodes = sorted(set(mpf(random.randint(30, 970))/1000 for _ in range(9)))
        if len(nodes) == 9: break
    nodes = nodes + [mpf(1)]                       # c_3..c_11, c_12 = 1
    rnd = lambda: mpf(random.randint(-900, 900))/317 + mpf(1)/7
    nu = rnd()
    if branch == "d1":                             # t(0) = 0
        t1, t2, h0, h1, h2 = rnd(), rnd(), rnd(), rnd(), rnd()
        t = lambda x: x*(t1 + t2*x); h = lambda x: h0 + h1*x + h2*x*x
        P = lambda x: nu*(t1 + t2*x)*h(x)
    else:                                          # h(0) = 0
        t0, t1, t2, h1, h2 = rnd(), rnd(), rnd(), rnd(), rnd()
        t = lambda x: t0 + t1*x + t2*x*x; h = lambda x: x*(h1 + h2*x)
        P = lambda x: nu*t(x)*(h1 + h2*x)
    def prod_except(x, pts, skip=None):
        r = mpf(1)
        for j, y in enumerate(pts):
            if j != skip: r *= (x - y)
        return r
    Pi  = lambda x: prod_except(x, nodes)
    dPi = [prod_except(nodes[i], nodes, i) for i in range(10)]
    dpi = [prod_except(nodes[i], nodes[:9], i) for i in range(9)]
    q  = [c*D(c)/t(c) for c in nodes]
    mu = [P(nodes[i])/dPi[i] for i in range(10)]
    b  = [mu[i]/q[i] for i in range(10)]
    d2 = [nu*t(nodes[i])/(nodes[i]*dpi[i]) for i in range(9)]
    d2_1 = nu*t(mpf(0))/prod_except(mpf(0), nodes[:9])
    scale = max(abs(x) for x in mu + b + d2)
    C1 = max(abs(sum(mu[i]*nodes[i]**m for i in range(10))) for m in range(6))
    C2 = max(abs(sum(mu[i]*q[i]*nodes[i]**m for i in range(10))) for m in range(3))
    C3a = max(abs((d2_1 if k == 0 else 0) + sum(d2[i]*nodes[i]**k for i in range(9))) for k in range(7))
    C3b = max(abs(sum(d2[i]*q[i]*nodes[i]**m for i in range(9))) for m in range(4))
    C4 = max(abs((nodes[i]-1)*mu[i] - h(nodes[i])*d2[i]) for i in range(9))
    W  = [-P(x)*t(x)/(dD(x)*Pi(x)) for x in xi]
    C5 = max(abs(sum(b[i]*nodes[i]**(m+1) for i in range(10)) - sum(W[k]*xi[k]**m for k in range(4))) for m in range(8))
    C7 = abs(sum(b) + P(mpf(0))*t(mpf(0))/(D(mpf(0))*Pi(mpf(0))) - sum(W[k]/xi[k] for k in range(4)))
    print(branch, "scale %.2e" % float(scale), ["%.1e" % float(x/scale) for x in (C1, C2, C3a, C3b, C4, C5, C7)])
