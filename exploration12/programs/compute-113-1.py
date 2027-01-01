# Proposed by claude-fable-5-2 in session 113 of fable_math_run.py, 2026-12-17 02:27.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
from sympy import Rational as R
t, u, y, c6, a, b, c, d, k1, k2 = sp.symbols('t u y c6 a b c d k1 k2')
w, b10, b11, b12, c10, a1110 = sp.symbols('w b10 b11 b12 c10 a1110')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
J3 = sp.integrate(sp.expand(Z0), t)
Kp = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.expand(sp.cancel(Kp/(t - 2*u)))
j2 = J3.subs(t, 2*u)/(2*u*D(2*u)); Om = J3 - j2*t*D(t)
quad = 3*t**2 - 15*u*t + 20*u**2
out("A1 J3 = t^3 (3t^2-15ut+20u^2)/60, quadratic has discriminant -15u^2, J3(2u) = 4u^5/15",
    Z(J3 - t**3*quad/60) and Z(sp.discriminant(quad, t) + 15*u**2) and Z(J3.subs(t, 2*u) - R(4, 15)*u**5))
out("A2 K = (t-2u) K~, K~ cubic in t, K~(u,0) = -10u^3/63, Omega = -t K/(60 D(2u))",
    Z(Kt*(t - 2*u) - Kp) and sp.degree(Kt, t) == 3 and Z(Kt.subs(t, 0) + R(10, 63)*u**3)
    and Z(Om + t*Kp/(60*D(2*u))))
f = lambda z: (Z0/pi).subs(t, z)
def dd(nodes):
    return sum(f(n)/sp.prod([n - m for m in nodes if m != n]) for n in nodes)
out("A3 divided differences of Z0/pi: -u^2/(4 prod) on three nodes, +u^2/(4 prod) on four",
    Z(dd([a, b, c]) + u**2/(4*(a - u)*(b - u)*(c - u)))
    and Z(dd([a, b, c, d]) - u**2/(4*(a - u)*(b - u)*(c - u)*(d - u))))
q1 = t*(t - 2*u); q2 = (t - u)*(t - c6)
res = sp.resultant(q1, q2, t)
def cmat(polys, n):
    return sp.Matrix([[sp.expand(p).coeff(t, k) for k in range(n)] for p in polys])
M3 = cmat([q1, t*q1, q2, t*q2], 4)
M5 = cmat([q1, t*q1, t**2*q1, q2, t*q2, t**2*q2], 5).subs({u: R(3, 11), c6: R(5, 7)})
out("A4 Res(q1,q2) = +-u^2 c6 (2u-c6); q1 P_1 + q2 P_1 = P_3 (det^2 = Res^2); q1 P_2 + q2 P_2 = P_4",
    Z(res**2 - (u**2*c6*(2*u - c6))**2) and Z(M3.det()**2 - res**2) and M5.rank() == 5)
okA5 = True
for nodes in ([R(1, 3), R(3, 5), R(4, 7), R(8, 9)], [R(-1, 4), R(2, 9), R(5, 6), R(7, 5)]):
    P4 = sp.prod([t - n for n in nodes]); dP = sp.diff(P4, t)
    r = Kt/(t*(t - 2*u))
    S = [sum((r*t**j/dP).subs(t, n) for n in nodes) for j in (0, 1)]
    okA5 = okA5 and Z(S[1] + Kt.subs(t, 2*u)/P4.subs(t, 2*u)) \
        and Z(S[0] - Kt.subs(t, 0)/(2*u*P4.subs(t, 0)) + Kt.subs(t, 2*u)/(2*u*P4.subs(t, 2*u)))
out("A5 P2(a): the two moment sums equal minus the residues at 0 and 2u (two rational node sets)", okA5)
F = k1*Kt + 15*D(2*u)*k2*t*(t - 2*u)*(t - y)
out("A6 P3: k1 Omega - k2 (t-y) Z0 = -t (t-2u) F/(60 D(2u)), F(0) = k1 K~(u,0)",
    Z(k1*Om - k2*(t - y)*Z0 + t*(t - 2*u)*F/(60*D(2*u))) and Z(F.subs(t, 0) - k1*Kt.subs(t, 0)))
out("A7 K_4(t,0) = 630 D(t): reproduces p(0) on P_4, and 630 D(0) = 25",
    all(sp.integrate(630*D(t)*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5))
    and 630*D(0) == 25)
a1211 = b11*(1 - w)/b12
a1210 = (b10*(1 - c10) - b11*a1110)/b12
out("A8 Delta_2(11) = b11 (1-w)^2/2; Delta_2(10) = -b11 (1-w) a_{11,10} + b10 (1-c10)^2/2",
    Z(b12*a1211 - b11*(1 - w**2)/2 - b11*(1 - w)**2/2)
    and Z(b11*w*a1110 + b12*a1210 - b10*(1 - c10**2)/2 + b11*(1 - w)*a1110 - b10*(1 - c10)**2/2))
u0, c60 = R(3, 11), R(5, 7); sub = {u: u0, c6: c60}
g6 = (t - c6)*pi
def vals(fs, nodes): return sp.Matrix([[g.subs(sub).subs(t, n) for n in nodes] for g in fs])
fs5 = [Z0*t**j for j in range(3)] + [g6*t**j for j in range(3)]
fs4 = [Z0*t**j for j in range(2)] + [g6*t**j for j in range(2)]
n5 = [R(1, 3), R(2, 5), R(4, 7), R(3, 4), R(8, 9)]; n5b = [R(1, 3), R(2, 5), R(4, 7), R(3, 4), 2*u0]
ns = vals(fs5, n5b).nullspace()
out("A9 P4: delta = 0 on five nodes off {0,2u}; with a node 2u delta sits there; nu = 0 on four nodes",
    vals(fs5, n5).rank() == 5 and len(ns) == 1 and all(ns[0][k] == 0 for k in range(4))
    and ns[0][4] != 0 and vals(fs4, n5[:4]).rank() == 4)
random.seed(113); okL = True
for trial in range(3):
    n = 8; A = sp.zeros(n, n)
    for i in range(n):
        for j in range(i): A[i, j] = R(random.randint(-9, 9), random.randint(1, 7))
    cv = A*sp.ones(n, 1); m = 3
    v = sp.Matrix([0]*m + [R(random.randint(1, 9), random.randint(1, 5)) for _ in range(n - m)])
    had = lambda p, q: sp.Matrix([p[i]*q[i] for i in range(n)])
    X = A*(A*v + had(cv, v)) - had(cv, A*v)
    okL = okL and all(X[i] == 0 for i in range(m + 1)) \
        and X[m + 1] == A[m + 1, m]*v[m]*(cv[m] - cv[m + 1])
out("A10 ladder (L): X(v) vanishes on stages <= m+1, X(v)_{m+2} = a_{m+2,m+1} v_{m+1} (c_{m+1}-c_{m+2})", okL)
lam0 = R(2, 3); okE = True
for nodes in ([R(1, 3), R(4, 7), R(8, 9)], [u0, R(4, 7), R(8, 9)]):
    fsE = [(t - lam0)*pi, t*(t - lam0)*pi, (t - lam0)*Z0]
    okE = okE and sp.Matrix([[g.subs(u, u0).subs(t, n) for n in nodes] for g in fsE]).rank() == 3
out("A11 Lemma 113.4 on synthetic nodes (without and with a node at u): only psi = 0", okE)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-0) with distinct nonzero weighted nodes): "
      "everything here is exact. A1-A11 PASS confirms the identities, spans, residues and divided "
      "differences used in Lemmas 113.1-113.4 and Theorem 113A (patterns P1-P4 empty). Not tested: the "
      "arguments on paper, the inputs 13A, 31.1, 49A, 49C, 58.1 and the (alpha3) data, and the open "
      "pieces (5-N) and (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
