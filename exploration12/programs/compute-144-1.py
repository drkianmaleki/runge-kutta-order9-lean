# Proposed by claude-fable-5-2 in session 144 of fable_math_run.py, 2026-12-17 12:02.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, time
T0 = time.time(); ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + "  [%.0fs]" % (time.time() - T0), flush=True)
R = sp.Rational
u, y, n, t, lam, x, c, eta, a = sp.symbols('u y n t lam x c eta a')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
zero = lambda e: sp.cancel(sp.together(e)) == 0
Z0 = lambda z: z**2*(z - 2*u)**2/4
J3 = lambda z: z**3*(3*z**2 - 15*u*z + 20*u**2)/60
H0 = lambda z: z**5/5 - 3*u*z**4/4 + 2*u**2*z**3/3
Kf = lambda z: 8*u**4*D(z) - D(2*u)*z**2*(3*z**2 - 15*u*z + 20*u**2)
K126, rK = sp.div(sp.expand(126*Kf(t)), t - 2*u, t)          # 126*K~(u,t)
out("A1 H_0 = int s pi; H_0 - t Z_0 = -J_3; H_0(2u) = -4u^5/15; J_3(2u) = 4u^5/15; (t-2u) | K",
    sp.expand(sp.integrate(sp.expand(t*t*(t - u)*(t - 2*u)), (t, 0, y)) - H0(y)) == 0
    and sp.expand(H0(y) - y*Z0(y) + J3(y)) == 0 and sp.expand(H0(2*u) + 4*u**5/15) == 0
    and sp.expand(J3(2*u) - 4*u**5/15) == 0 and rK == 0)
nu = 2*u**4/(15*D(2*u)); Om = J3(t) - nu*t*D(t)
Tl = 15*D(2*u)*t*(t - 2*u)*(t - lam) + K126/126
out("A2 (144.2c) 60 D(2u) Omega = -t K;  (t-lam) Z_0 - Omega = t (t-2u) T_lam(t)/(60 D(2u))",
    zero(60*D(2*u)*Om + t*Kf(t)) and zero((t - lam)*Z0(t) - Om - t*(t - 2*u)*Tl/(60*D(2*u))))
Yv = x*eta
Av3 = (c**4/4 - u*(2*u - c)*Yv/2) - 3*u*(c**3/3 - 2*u*Yv/3) + 2*u**2*(c**2/2 - Yv)
eta3 = u**2/(2*x); al1 = u**3/(4*eta3)
out("A3 off T: A v3 = Z_0(c) + alpha_1 (c-2u) eta, alpha_1 = ux/2; (G1): Z_0(u)/(alpha_1 u) = eta_3",
    zero(Av3 - Z0(c) - al1*(c - 2*u)*eta) and zero(al1 - u*x/2) and zero(Z0(u)/(al1*u) - eta3))
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
KY = sp.expand(K126.subs(t, y))
r1 = sp.resultant(G, KY, y)
q4 = sp.Poly(2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5, u)
P12 = None; rest_ok = True
for f_, m_ in sp.factor_list(r1, u)[1]:
    pf = sp.Poly(f_, u)
    if pf.degree() == 12 and P12 is None: P12 = pf
    elif not sp.rem(pf, q4).is_zero: rest_ok = False
out("B1 Res_y(G, K~) = const * (126 D(2u))^k * P_12, P_12 irreducible of degree 12",
    r1 != 0 and P12 is not None and rest_ok and sp.expand(126*D(2*u) - q4.as_expr()) == 0)
Gq, rq = sp.div(sp.expand(G.subs(y, n) - G), n - y, n)        # the two other twins n of the class of y
TT = sp.expand(126*15*D(2*u)*n*(n - 2*u)*(n - y)) + sp.expand(K126.subs(t, n))   # 126*T_y(n)
E = sp.resultant(Gq, TT, n)
def clear(F):      # True: no root u of P_12 has a y with F(u,y) = 0 and E(u,y) = 0
    r = sp.resultant(F, sp.prem(E, F, y), y)
    return not sp.rem(sp.Poly(r, u), P12).is_zero
okE = False
if P12 is not None and rq == 0 and E != 0:
    okE = clear(G) or clear(KY)
out("B2 ending (E), b_1 != 0: at no root of P_12 (real or complex) is there y, n with "
    "G(u,y) = 0, K~(u,y) = 0, n another twin, T_y(n) = 0", okE)
qR = lambda z: D(1 - z)
dq, rd = sp.div(sp.expand(126*(qR(y) - qR(a))), y - a, y)
res0 = sp.resultant(dq, sp.expand(KY.subs(u, a/2)), y)
out("B3 ending (E), b_1 = 0: no two distinct right-Radau nodes 2u, y have K~(u,y) = 0",
    rd == 0 and sp.gcd(sp.Poly(res0, a), sp.Poly(sp.expand(126*qR(a)), a)).degree() == 0)
g1 = sp.Poly(sp.expand(G.subs(y, u)), u); g2 = sp.Poly(sp.expand(8*G.subs(y, (3*u - 1)/2)), u)
out("B4 (r2): gcd(G(u,u), G(u,(3u-1)/2)) = 1; Res(D(t), D(3t/2)) != 0",
    sp.gcd(g1, g2).degree() == 0
    and sp.resultant(sp.expand(126*D(t)), sp.expand(126*D(3*t/2)), t) != 0)
print("VERDICT: every part is exact. A1-A3: identities of Lemma 144.2 and of pattern (G1). "
      "B1-B3: ending (E) at every root of P_12 (b_1 != 0) and on right-Radau nodes (b_1 = 0); "
      "B2 tests a stronger statement than EF B2, so a FAIL of B2 alone is inconclusive and EF B1, B2 "
      "remain the certificate. B4: (r2). Not tested: the frame (Fr) (Theorem 131A), Lemma 144.1, "
      "the hand arguments of 144.2, 144.3 and the pattern list of 131B.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
