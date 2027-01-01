# Proposed by claude-fable-5-2 in session 126 of fable_math_run.py, 2026-12-17 05:18.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
t, u, y, c, s, lam = sp.symbols('t u y c s lam')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u)
Z0 = sp.expand(sp.integrate(pi.subs(t, s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
out("A1 Z_0 = t^2(t-2u)^2/4, J_3 = t^3(3t^2-15ut+20u^2)/60, disc = -15u^2, j(2u) = u^3/15",
    sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0
    and sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0
    and sp.expand(sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) + 15*u**2) == 0
    and sp.expand(sp.cancel(J3/t**2).subs(t, 2*u) - u**3/15) == 0)
out("A2 int_0^1 D = 1/630, D(0) = 5/126, D(1) = 1/126, tD orthogonal to P_3",
    sp.integrate(D(t), (t, 0, 1)) == R(1, 630) and D(0) == R(5, 126) and D(1) == R(1, 126)
    and all(sp.integrate(t**(k + 1)*D(t), (t, 0, 1)) == 0 for k in range(4)))
def cmat(polys, deg):
    return sp.Matrix([[sp.Poly(sp.expand(p), t).coeff_monomial(t**k) for k in range(deg + 1)]
                      for p in polys])
j = sp.cancel(60*J3/t**2)
d5 = sp.factor(cmat([(t - 2*u)**2, t*(t - 2*u)**2, t**2*(t - 2*u)**2, j, t*j], 4).det())
print("   det[(t-2u)^2 P_2 + j P_1] =", d5, flush=True)
out("A3 (t-2u)^2 P_2 + j P_1 = P_4 for u != 0 (det is a nonzero monomial in u)",
    d5 != 0 and len(sp.Poly(d5, u).terms()) == 1)
d4 = sp.factor(cmat([(t - u), t*(t - u), t**2*(t - u), t*(t - 2*u)], 3).det())
print("   det[(t-u) P_2 + t(t-2u)] =", d4, flush=True)
out("A4 (t-u) P_2 + t(t-2u) P_1 = P_3 for u != 0, hence "
    "(t-lam) pi P_2 + (t-lam) Z_0 P_1 = t(t-lam)(t-2u) P_3",
    d4 != 0 and len(sp.Poly(d4, u).terms()) == 1
    and sp.expand(pi - t*(t - 2*u)*(t - u)) == 0
    and sp.expand(4*Z0 - t*(t - 2*u)*t*(t - 2*u)) == 0)
top2 = (1 - y) - (1 - y**2)/2
top3 = (1 - y) - (1 - y**3)/3
out("A5 top values: Delta_2(k_1)/b = (1-y)^2/2, Delta_3(k_1)/Delta_2(k_1) = 2(2+y)/3",
    sp.expand(top2 - (1 - y)**2/2) == 0 and sp.cancel(top3/top2 - 2*(2 + y)/3) == 0)
M = sp.Matrix([[1, 1, 1 - c], [1, y, (1 - c**2)/2], [1, y**2, (1 - c**3)/3]])
dM = sp.factor(M.det())
print("   3:2 determinant =", dM, flush=True)
tgt = (y - 1)*(1 - c)**2*(1 + 2*c - 3*y)
out("A6 3:2 rule: D(1), Delta_2 = 0, Delta_3 = 0 at column k_2 are consistent iff 1 + 2c = 3y "
    "(given y != 1, c != 1)",
    sp.expand(6*dM - tgt) == 0 or sp.expand(6*dM + tgt) == 0)
q = sp.expand(D(1 - y))
res = sp.resultant(q, sp.expand(q.subs(y, R(3, 2)*y)), y)
print("   Res(q(y), q(3y/2)) =", res, "; D(1/3) =", D(R(1, 3)), "; D(-1/2) =", D(R(-1, 2)),
      flush=True)
out("A7 exact: no two roots of q(y) = D(1-y) in ratio 3:2; D(1/3) = -13/3402; D(-1/2) != 0",
    res != 0 and D(R(1, 3)) == R(-13, 3402) and D(R(-1, 2)) != 0)
out("A8 q(y) = y^4 - 16y^3/9 + y^2 - 4y/21 + 1/126",
    sp.expand(q - (y**4 - R(16, 9)*y**3 + y**2 - R(4, 21)*y + R(1, 126))) == 0)
rts = sp.real_roots(sp.Poly(126*q, y))
okC = len(rts) == 4
for r in rts:
    rv = sp.N(r, 40); val = sp.N(q.subs(y, R(3, 2)*r), 40)
    print("   root y = %s : q(3y/2) = %s" % (sp.N(rv, 12), sp.N(val, 10)), flush=True)
    okC = okC and abs(val) > R(1, 10**6)
out("C1 q(3y/2) != 0 at the four roots of q (expected -0.0021054, +0.0037134, +0.0021644 at "
    "the three smaller roots)", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame C): A1-A8 exact, C1 at 40 "
      "digits. With ALL PASS the algebra of Lemma 126.2 and Theorem 126B holds, and the case "
      "dim E_5 = 10 of (C-Rad) is closed exactly (A7). Theorem 126A ((C-gen)) is a hand proof "
      "with no computation; this script does not test its argument. Not decided here: the "
      "|H| = 3 transfer of 122A(b) in Frame B.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
