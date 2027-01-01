# Proposed by claude-fable-5-2 in session 129 of fable_math_run.py, 2026-12-17 06:00.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random, itertools
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, a, s, x = sp.symbols('t u y a s x')
n8, n9, n10 = sp.symbols('n8 n9 n10')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
C = lambda z: 168*z**3 - 112*z**2 + 21*z - 1
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = lambda z: z**2*(z - 2*u)**2/4
nodes = [n8, n9, n10]
V3 = (n9 - n8)*(n10 - n8)*(n10 - n9)
# ---- Part A: Lemma 129.1
out("A1 Z_0 = int_0^t pi = t^2 (t-2u)^2/4",
    sp.expand(sp.integrate(pi(s), (s, 0, t)) - Z0(t)) == 0)
dd2 = lambda f: (f(n8)/((n8 - n9)*(n8 - n10)) + f(n9)/((n9 - n8)*(n9 - n10))
                 + f(n10)/((n10 - n8)*(n10 - n9)))
out("A2 second divided difference of Z_0/pi at n8,n9,n10 = -u^2/(4 prod(n-u))",
    sp.cancel(sp.together(dd2(lambda z: Z0(z)/pi(z))
                          + u**2/(4*(n8 - u)*(n9 - u)*(n10 - u)))) == 0)
M = sp.Matrix([[pi(y)*y**k, pi(y)*y**k] + [pi(n)*n**k for n in nodes] for k in range(3)]
              + [[0, Z0(y)*y**k] + [Z0(n)*n**k for n in nodes] for k in range(2)])
pred = u**2/4*pi(y)*Z0(y)*sp.Mul(*[n*(n - 2*u)*(n - y) for n in nodes])*V3
d1 = sp.expand(M.subs(u, 1).det(method='berkowitz'))
p1 = sp.expand(pred.subs(u, 1))
okA3 = sp.expand(d1 - p1) == 0 or sp.expand(d1 + p1) == 0
random.seed(129)
for trial in range(3):
    v = random.sample(range(2, 60), 5)
    sub = {u: R(v[0], 7), y: R(v[1], 11), n8: R(v[2], 13), n9: R(v[3], 17), n10: R(v[4], 19)}
    dv, pv = M.subs(sub).det(), pred.subs(sub)
    okA3 = okA3 and pv != 0 and abs(dv) == abs(pv)
out("A3 5x5 determinant of 129.1 = +-(u^2/4) pi(y) Z_0(y) prod n(n-2u)(n-y) * Vandermonde "
    "(exact at u = 1, both sides homogeneous of degree 21; three exact points with u != 1)", okA3)
okA4 = True
for trial in range(3):
    v = random.sample(range(2, 60), 4)
    base = {u: R(v[0], 7), y: R(v[1], 11), n9: R(v[2], 13), n10: R(v[3], 17)}
    for n8v in (sp.Integer(0), 2*base[u]):
        sub = dict(base); sub[n8] = n8v
        Ms = M.subs(sub)
        ns = Ms.nullspace()
        okA4 = okA4 and Ms.rank() == 4 and len(ns) == 1 and ns[0][4] == 0 and ns[0][2] != 0
out("A4 with c_8 in {0, 2u} and c_10 not: rank 4, the kernel sits at stage 8, psi_10 = 0", okA4)
# ---- Part B: Lemma 129.2
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
out("B1 (tD)' = 5 D(1-t); K~(u,0) = -10u^3/63; K~(u,2u) = 20u^3 D(1-2u)",
    Kr.is_zero and sp.expand(sp.diff(t*D(t), t) - 5*D(1 - t)) == 0
    and sp.expand(Kt.subs(t, 0) + 10*u**3/63) == 0
    and sp.expand(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)) == 0)
K3 = sp.cancel(79380*(D(x)*D(1 - a) - D(1 - x)*D(a))/(x - a))
out("B2 K_3(x,a) is the reproducing kernel of P_3 for the weight x(1-x)",
    sp.Poly(K3, x).degree() == 3
    and all(sp.expand(sp.integrate(sp.expand(x*(1 - x)*K3*x**k), (x, 0, 1)) - a**k) == 0
            for k in range(4)))
out("B3 K_3(1,a) = 120 C(a/2); K_3(a,a) + 126 D(1-a) K_3(0,a) = -15120 D(a) C(a/2)",
    sp.expand(K3.subs(x, 1) - 120*C(a/2)) == 0
    and sp.expand(K3.subs(x, a) + 126*D(1 - a)*K3.subs(x, 0) + 15120*D(a)*C(a/2)) == 0)
J3 = lambda z: z**3*(3*z**2 - 15*u*z + 20*u**2)/60
Om = lambda z: J3(z) - 2*u**4/(15*D(2*u))*z*D(z)
out("B4 J_3 = int Z_0; Omega(2u) = 0; Omega = -t(t-2u) K~/(60 D(2u))",
    sp.expand(sp.integrate(Z0(s), (s, 0, t)) - J3(t)) == 0
    and sp.cancel(sp.together(Om(2*u))) == 0
    and sp.cancel(sp.together(Om(t) + t*(t - 2*u)*Kt/(60*D(2*u)))) == 0)
P3 = lambda z: sp.Mul(*[(z - n) for n in nodes])
det3 = sp.Matrix([[Z0(n), n*Z0(n), Om(n)] for n in nodes]).det()
rhs = u**2*sp.Mul(*[n*(n - 2*u) for n in nodes])*V3*(P3(2*u) + 126*D(1 - 2*u)*P3(0))
out("B5 det[Z_0, tZ_0, Omega] on three nodes = u^2 prod n(n-2u) * Vandermonde * "
    "(Pi_3(2u) + 126 D(1-2u) Pi_3(0)) / (12096 D(2u))",
    sp.cancel(sp.together(det3*12096*D(2*u) - rhs)) == 0)
# ---- Part C: the patterns of (M1-P) (stages 5..10, stage 10 in S, f in Z', one more z at most)
pats = set()
for k in (1, 2):
    for Zs in itertools.combinations(range(5, 10), k):
        for f in Zs:
            if f < 6: continue
            low = range(5, f)
            nS = sum(1 for j in low if j not in Zs)
            nZ = sum(1 for j in low if j in Zs)
            if nS <= 1 and nZ <= 1 and all(j in low or j > f for j in Zs if j != f):
                pats.add((f, Zs))
expected = {(6, (6,)), (6, (5, 6)), (7, (5, 7)), (7, (6, 7)), (6, (6, 7)), (6, (6, 8)), (6, (6, 9))}
print("   patterns (f, zero-weight stages of 5..9):", sorted(pats), flush=True)
out("C1 exactly the patterns (P3), (P4a), (Pb) in two orders, (P4e), (Pd), (Pc)", pats == expected)
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W1) with 12 not in T, frame (M1-P)): "
      "everything here is exact. ALL PASS confirms the algebra of Lemmas 129.1 and 129.2 "
      "and the pattern list; it does not test the hypotheses of the lemmas, and the endings "
      "(E) and (R9) are decided by Script EB (C2, C3), not here.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
