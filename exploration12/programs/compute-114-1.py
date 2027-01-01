# Proposed by claude-fable-5-2 in session 114 of fable_math_run.py, 2026-12-17 02:37.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
from sympy import Rational as R
t, u, lam, c8, a, b, k, k1, k2 = sp.symbols('t u lam c8 a b k k1 k2')
w, b10, b11, b12, c10, a1110 = sp.symbols('w b10 b11 b12 c10 a1110')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u); Z0 = t**2*(t - 2*u)**2/4
quad = 3*t**2 - 15*u*t + 20*u**2; J3 = t**3*quad/60
out("B1 Z0' = pi, J3' = Z0, (t Z0)' = Z0 + t pi, J3(2u) = 4u^5/15, disc(quad) = -15u^2",
    Z(sp.diff(Z0, t) - pi) and Z(sp.diff(J3, t) - Z0) and Z(sp.diff(t*Z0, t) - Z0 - t*pi)
    and Z(J3.subs(t, 2*u) - R(4, 15)*u**5) and Z(sp.discriminant(quad, t) + 15*u**2))
out("B2 kappa_4: int 630 D t^k = [k=0] (k<=4), 630 D(0) = 25, 630 D(1) = 5, D has 4 roots in (0,1)",
    all(sp.integrate(630*D(t)*t**j, (t, 0, 1)) == (1 if j == 0 else 0) for j in range(5))
    and 630*D(0) == 25 and 630*D(1) == 5
    and sp.Poly(126*D(t), t).count_roots(0, 1) == 4)
def crow(p): return [sp.expand(p).coeff(t, j) for j in range(1, 6)]
M = sp.Matrix([crow(t*D(t)), crow(Z0), crow(t*Z0), crow(J3)])
out("B3 J3 not in span(tD, Z0, tZ0): 4x4 minor on t^1..t^4 equals 5u^5/1512",
    Z(M[:, :4].det() - 5*u**5/1512))
j3 = J3.subs(t, c8)/(c8*D(c8)); z0 = Z0.subs(t, c8)/(c8*D(c8))
Om8 = J3 - j3*t*D(t)
G = k*Om8 - k1*(t - c8)*Z0
H = k*z0*t*D(t) - k*Z0 - k2*(t - c8)*Z0
out("B4 G, H vanish at 0 and c8; t-coefficients -k j3(c8) D(0) and k z0(c8) D(0)",
    Z(G.subs(t, 0)) and Z(G.subs(t, c8)) and Z(H.subs(t, 0)) and Z(H.subs(t, c8))
    and Z(sp.diff(G, t).subs(t, 0) + k*j3*R(5, 126))
    and Z(sp.diff(H, t).subs(t, 0) - k*z0*R(5, 126)))
m = (t - lam)*pi; f3 = (t - lam)*Z0
min12 = m.subs(t, a)*(b*m.subs(t, b)) - m.subs(t, b)*(a*m.subs(t, a))
min13u = m.subs(t, u)*f3.subs(t, b) - m.subs(t, b)*f3.subs(t, u)
out("B5 two-node ending: minor(m, t m) = m(a) m(b) (b-a); at a = u: m(u) = 0, minor(m, f3) = -m(b)(u-lam)u^4/4",
    Z(min12 - m.subs(t, a)*m.subs(t, b)*(b - a)) and Z(m.subs(t, u))
    and Z(min13u + m.subs(t, b)*(u - lam)*u**4/4))
a1211 = b11*(1 - w)/b12
a1210 = (b10*(1 - c10) - b11*a1110)/b12
out("B6 Delta_2(11) = b11 (1-w)^2/2; Delta_2(10) = -b11 (1-w) a_{11,10} + b10 (1-c10)^2/2",
    Z(b12*a1211 - b11*(1 - w**2)/2 - b11*(1 - w)**2/2)
    and Z(b11*w*a1110 + b12*a1210 - b10*(1 - c10**2)/2 + b11*(1 - w)*a1110 - b10*(1 - c10)**2/2))
random.seed(114); okL = True
for trial in range(3):
    n = 10; A = sp.zeros(n, n)
    for i in range(n):
        for j in range(i): A[i, j] = R(random.randint(-9, 9), random.randint(1, 7))
    cv = A*sp.ones(n, 1); mm = 6
    v = sp.Matrix([0]*mm + [R(random.randint(1, 9), random.randint(1, 5)) for _ in range(n - mm)])
    had = lambda p, q: sp.Matrix([p[i]*q[i] for i in range(n)])
    Av = A*v; X = A*(Av + had(cv, v)) - had(cv, Av)
    okL = okL and all(Av[i] == 0 for i in range(mm + 1)) and all(X[i] == 0 for i in range(mm + 1)) \
        and X[mm + 1] == A[mm + 1, mm]*v[mm]*(cv[mm] - cv[mm + 1]) and Av[mm + 1] == A[mm + 1, mm]*v[mm]
out("B7 ladder with m = 6: Av, X(v) vanish on stages <= 7; X_8 = a_87 v_7 (c_7 - c_8); (Av)_8 = a_87 v_7", okL)
u0 = R(3, 11); nodes = [R(1, 3), R(4, 7), R(8, 9)]
V3 = sp.Matrix([[(Z0*t**j).subs(u, u0).subs(t, nn) for nn in nodes] for j in range(3)])
out("B8 Z0, t Z0, t^2 Z0 have rank 3 on three distinct nodes off {0, 2u}", V3.rank() == 3)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N): orders Q1, Q2 and P3 with c_6 = 0): "
      "everything here is exact. B1-B8 PASS confirms the identities used in Lemmas 114.1, 114.3 and "
      "Theorems 114A, 114B. Not tested: the case logic on paper, Lemma 114.4 (linear algebra on the "
      "tops of three rows), the inputs 13A, 49A, 31.1, 49C, 58.1 and the (alpha3) data, and the open "
      "pieces (5-N') and (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
