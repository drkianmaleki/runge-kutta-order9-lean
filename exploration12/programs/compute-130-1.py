# Proposed by claude-fable-5-2 in session 130 of fable_math_run.py, 2026-12-17 06:10.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, s, u, y, c, b, X, c6, e1, e2 = sp.symbols('t s u y c b X c6 e1 e2')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
# ---- Part A: Lemma 130.2
q = sp.expand(D(1 - t))
out("A1 q(t) = D(1-t) = t^4 - 16t^3/9 + t^2 - 4t/21 + 1/126; D has four roots in (0,1)",
    sp.expand(q - (t**4 - R(16, 9)*t**3 + t**2 - R(4, 21)*t + R(1, 126))) == 0
    and sp.Poly(126*D(t), t).count_roots(0, 1) == 4)
res = sp.resultant(sp.Poly(126*q, t), sp.Poly(sp.expand(126*q.subs(t, R(3, 2)*t)), t))
print("   Res(126 q(t), 126 q(3t/2)) =", res, flush=True)
out("A2 no two roots of q in ratio 3:2 (resultant != 0); D(1/3) = -13/3402; D(-1/2) != 0",
    res != 0 and D(R(1, 3)) == R(-13, 3402) and D(R(-1, 2)) != 0)
d2 = b*(1 - c)**2/2 - (1 - y)*X
d3 = b*(1 - c)**2*(2 + c)/3 - (1 - y**2)*X
out("A3 Delta_3(k2) - (1+y) Delta_2(k2) = b(1-c)^2 (1+2c-3y)/6; Delta_3(k1) = (2(2+y)/3) Delta_2(k1)",
    sp.expand(d3 - (1 + y)*d2 - b*(1 - c)**2*(1 + 2*c - 3*y)/6) == 0
    and sp.expand(b*(1 - y) - b*(1 - y**3)/3 - R(2, 3)*(2 + y)*b*(1 - y)**2/2) == 0)
out("A4 carrier determinant det[[e1,e2],[e1^2,e2^2]] = e1 e2 (e2 - e1)",
    sp.expand(sp.Matrix([[e1, e2], [e1**2, e2**2]]).det() - e1*e2*(e2 - e1)) == 0)
def tableau(seed):
    random.seed(seed)
    n = 7
    A = sp.zeros(n, n)
    for i in range(1, n):
        for j in range(i):
            A[i, j] = R(random.randint(1, 9), random.randint(2, 9))
    A[6, 5] = 0
    for i in (5, 6):
        tot = sum(A[i, j] for j in range(i))
        for j in range(i):
            A[i, j] = A[i, j]/tot
    cc = [sum(A[i, j] for j in range(n)) for i in range(n)]
    if any(cc[j] == 1 for j in range(5)):
        return None
    bb = [sp.Integer(0)]*n
    bb[6], bb[5] = R(1, 3), R(2, 7)
    for j in range(4, -1, -1):
        bb[j] = sum(bb[i]*A[i, j] for i in range(j + 1, n))/(1 - cc[j])
    return A, bb, cc
okA5, done, seed = True, 0, 130
while done < 3:
    seed += 1
    T = tableau(seed)
    if T is None:
        continue
    A, bb, cc = T
    n = 7
    Dl = lambda r, i: sum(bb[j]*cc[j]**(r - 1)*A[j, i] for j in range(n)) - bb[i]*(1 - cc[i]**r)/r
    Xv, yv = bb[4]*A[4, 3], cc[4]
    okA5 = okA5 and all(Dl(1, i) == 0 for i in range(n))
    okA5 = okA5 and Dl(2, 6) == 0 and Dl(2, 5) == 0 and Dl(3, 6) == 0
    okA5 = okA5 and Dl(2, 4) == bb[4]*(1 - cc[4])**2/2
    okA5 = okA5 and Dl(3, 4) == bb[4]*(1 - cc[4])**2*(2 + cc[4])/3
    okA5 = okA5 and Dl(2, 3) == bb[3]*(1 - cc[3])**2/2 - (1 - yv)*Xv
    okA5 = okA5 and Dl(3, 3) == bb[3]*(1 - cc[3])**2*(2 + cc[3])/3 - (1 - yv**2)*Xv
    done += 1
out("A5 column formulas of 130.2(b),(c) on three exact random 7-stage D(1) tableaux "
    "(two top stages at node 1)", okA5)
# ---- Part B: Theorem 130B
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = sp.expand(sp.integrate(pi(s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
I4 = sp.expand(sp.integrate((s - c6)*pi(s), (s, 0, t)))
out("B1 Z_0 = t^2(t-2u)^2/4; J_3 = t^3(3t^2-15ut+20u^2)/60; int (s-c6) pi = (t-c6) Z_0 - J_3",
    sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0
    and sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0
    and sp.expand(I4 - (t - c6)*Z0 + J3) == 0)
out("B2 disc(3t^2 - 15ut + 20u^2) = -15u^2 (J_3 has no nonzero real root)",
    sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) == -15*u**2)
fam = [sp.expand(sp.cancel(f/t**2)) for f in (J3, t*J3, Z0, t*Z0, t**2*Z0)]
M5 = sp.Matrix([[sp.Poly(f, t).coeff_monomial(t**k) for k in range(5)] for f in fam])
d5 = sp.factor(M5.det())
print("   det of (J_3, tJ_3, Z_0, tZ_0, t^2 Z_0)/t^2 on P_4 =", d5, flush=True)
out("B3 span(J_3, tJ_3, Z_0, tZ_0, t^2 Z_0) = t^2 P_4 for u != 0 (det = nonzero const * u^6)",
    d5 != 0 and sp.simplify(d5/u**6).is_number)
rem = [sp.Poly(sp.rem(t**(2 + k), D(t), t), t) for k in range(5)]
M4 = sp.Matrix([[r.coeff_monomial(t**j) for j in range(4)] for r in rem])
out("B4 t^2 P_4 restricted to the four roots of D has rank 4", M4.rank() == 4)
g4 = [t - u, t*(t - u), t**2*(t - u), t*(t - 2*u)]
G4 = sp.Matrix([[sp.Poly(sp.expand(f), t).coeff_monomial(t**k) for k in range(4)] for f in g4])
out("B5 (t-u)P_2 + t(t-2u)P_1 = P_3 for u != 0 (det = u^2)", sp.expand(G4.det() - u**2) == 0)
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W1) with 12 in T): everything here is exact. "
      "ALL PASS confirms the resultant and D(1/3) used in Lemma 130.2(d), the column formulas of "
      "130.2(b),(c), and the span claims of Theorem 130B. It does not test the arguments of "
      "130.1, 130A, 130B themselves (dichotomy, twins, carrier count, position of the Radau stages).",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
