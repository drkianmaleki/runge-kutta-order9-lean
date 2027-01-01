# Proposed by claude-fable-5-2 in session 132 of fable_math_run.py, 2026-12-17 06:32.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys
import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, v, w, a = sp.symbols('t u y v w a')
R = sp.Rational
D = lambda x: x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
def G(U, Y):
    return (4704*U**3*Y**3 - 7056*U**3*Y**2 + 3024*U**3*Y - 336*U**3 - 3528*U**2*Y**3
            + 5432*U**2*Y**2 - 2408*U**2*Y + 280*U**2 + 756*U*Y**3 - 1204*U*Y**2
            + 560*U*Y - 70*U - 42*Y**3 + 70*Y**2 - 35*Y + 5)
K = sp.expand(8*u**4*D(v) - D(2*u)*v**2*(3*v**2 - 15*u*v + 20*u**2))
Kq = sp.cancel(K/(v - 2*u))
out("A1 (v - 2u) divides K(u,v)", Kq.is_polynomial(u, v) and sp.expand(Kq*(v - 2*u) - K) == 0)
Kt = sp.expand(126*Kq)                                   # 126 * K~(u,v)
Gy, Ky = sp.expand(G(u, y)), Kt.subs(v, y)
Rs = sp.resultant(Gy, Ky, y)
const, facs = sp.factor_list(Rs, u)
quart = sp.Poly(sp.expand(126*D(2*u)), u, domain='QQ')
print("   Res_y(G, K~): (degree, multiplicity) of factors:",
      [(sp.Poly(f, u).degree(), m) for f, m in facs], flush=True)
big = [f for f, m in facs if sp.Poly(f, u).degree() == 12 and m == 1]
rest_ok = all(sp.Poly(f, u).degree() == 12 or quart.rem(sp.Poly(f, u, domain='QQ')).is_zero for f, m in facs)
out("A2 Res_y(G, K~) = const * (126 D(2u))^k * P_12 with one irreducible degree-12 factor", len(big) == 1 and rest_ok)
if len(big) != 1:
    print("VERDICT: P_12 not found; nothing decided.\nSOME FAIL", flush=True); sys.exit()
P12 = sp.Poly(big[0], u, domain='QQ')
lin = [p for p in sp.subresultants(Gy, Ky, y) if sp.Poly(p, y).degree() == 1]
if not lin:
    print("FAIL no linear subresultant; split the case by hand.\nSOME FAIL", flush=True); sys.exit()
LP = sp.Poly(lin[0], y)
S1 = sp.Poly(LP.coeff_monomial(y), u, domain='QQ'); S0 = sp.Poly(LP.coeff_monomial(1), u, domain='QQ')
def at_root(F):          # s1^d * F(u, -s0/s1) modulo P12, d = deg_y F
    cs = sp.Poly(sp.expand(F), y).all_coeffs()
    acc, pw = sp.Poly(0, u, domain='QQ'), sp.Poly(1, u, domain='QQ')
    for cf in cs:
        acc = (acc*(-S0) + sp.Poly(cf, u, domain='QQ')*pw).rem(P12)
        pw = (pw*S1).rem(P12)
    return acc
out("B1 gcd(P12, s1) = 1 and y0 = -s0/s1 is a common root of G(u,.), K~(u,.) mod P12 (exact)",
    sp.gcd(P12, S1).degree() == 0 and at_root(Gy).is_zero and at_root(Ky).is_zero)
Gq = sp.cancel((G(u, t) - G(u, y))/(t - y))
Gq_ok = Gq.is_polynomial(t, u, y) and sp.expand(Gq*(t - y) - G(u, t) + G(u, y)) == 0
Gq = sp.expand(Gq)
Ty = sp.expand(Kt.subs(v, t) + 15*126*D(2*u)*t*(t - 2*u)*(t - y))      # 126 * T_y(t)
N = sp.resultant(Gq, Ty, t)
out("B2 ending (E), b_1 != 0: gcd(P12, s1^d N(u,y0)) = 1, so T_y(n) != 0 at both other twins, "
    "at every root of P12 (exact)", Gq_ok and sp.gcd(P12, at_root(N)).degree() == 0)
TMp = sp.integrate(sp.expand(t*(1 - t)**3*(t - u)*(t - 2*u)*(t - y)*(t + 1 - 2*w)), (t, 0, 1))
TMn = sp.expand(sp.numer(sp.together(TMp)))
NT = sp.resultant(Gq.subs(t, w), TMn, w)
out("B3 (TM) of 123B: nonzero for both third twins w at every root of P12 (exact)",
    sp.gcd(P12, at_root(NT)).degree() == 0)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("C1 G(u,u) = CD's sextic and gcd(P12, G(u,u)) = 1: ending (E2); (Z12-R2) main kappa = 0 (exact)",
    sp.expand(G(u, u) - sext) == 0 and sp.gcd(P12, sp.Poly(sext, u, domain='QQ')).degree() == 0)
q = lambda x: sp.expand(D(1 - x))
dq = sp.cancel((q(y) - q(a))/(y - a))
RD = sp.resultant(sp.expand(dq), sp.expand(Ky.subs(u, a/2)), y)
gD = sp.gcd(sp.Poly(RD, a, domain='QQ'), sp.Poly(sp.expand(126*q(a)), a, domain='QQ'))
out("D1 b_1 = 0: no two distinct right-Radau nodes 2u, y have K~(u,y) = 0 (exact gcd = 1)",
    dq.is_polynomial(y, a) and gD.degree() == 0)
# ---- Part E: numbers at the admissible real roots of P12
Gc = [sp.lambdify(u, sp.Poly(Gy, y).coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Kf = sp.lambdify((u, v), Kt/126, 'mpmath')
TMf = sp.lambdify((u, y, w), TMp, 'mpmath')
Dm = lambda x: x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2 - mp.mpf(10)/21*x + mp.mpf(5)/126
hand = [mp.mpf('0.0019256'), mp.mpf('-0.0052105'), mp.mpf('-0.0025515'), mp.mpf('-0.0063191')]
Tv, adm, minR9, minTM, maxdef = [], 0, mp.inf, mp.inf, mp.mpf(0)
for ru in P12.real_roots():
    u0 = mp.mpf(str(sp.N(ru, 65)))
    ys = sorted(mp.polyroots([f(u0) for f in Gc], maxsteps=500, extraprec=400), key=lambda z_: abs(Kf(u0, z_)))
    X = [mp.mpf(0), 2*u0] + ys + [mp.mpf(1)]
    real = all(abs(mp.im(z_)) < mp.mpf(10)**(-40) for z_ in ys)
    dist = min(abs(p - r_) for i, p in enumerate(X) for r_ in X[i + 1:])
    if not real or dist < mp.mpf(10)**(-20):
        print("   u =", mp.nstr(u0, 15), ": not admissible (complex or repeated node)", flush=True); continue
    adm += 1
    X = [mp.re(x_) for x_ in X]; y0, ns = X[2], X[3:5]
    B = mp.lu_solve(mp.matrix([[x_**k for x_ in X] for k in range(6)]),
                    mp.matrix([mp.mpf(1)/(k + 1) for k in range(6)]))
    maxdef = max([maxdef] + [abs(sum(B[i]*X[i]**k for i in range(6)) - mp.mpf(1)/(k + 1)) for k in (6, 7, 8)])
    T = lambda n: Kf(u0, n) + 15*Dm(2*u0)*n*(n - 2*u0)*(n - y0)
    g = lambda n: n*(n - 2*u0)*T(n)
    Tv += [T(n) for n in ns]
    print("   u =", mp.nstr(u0, 18), " y =", mp.nstr(y0, 15), " twins n =", [mp.nstr(n, 12) for n in ns],
          " T_y(n) =", [mp.nstr(T(n), 8) for n in ns], flush=True)
    for i9, i10 in ((3, 4), (4, 3)):
        h9, h10 = 1 - X[i9], 1 - X[i10]
        t1, t2 = B[i9]*h9**2*(3*h10 - 2*h9)*g(X[i9]), B[i10]*h10**3*g(X[i10])
        minR9 = min(minR9, abs(t1 + t2))
        print("      (R9) c_9 =", mp.nstr(X[i9], 8), ": terms", mp.nstr(t1, 5), mp.nstr(t2, 5),
              " sum", mp.nstr(t1 + t2, 5), flush=True)
    for n in ns:
        minTM = min(minTM, abs(TMf(u0, y0, n)))
        print("      (TM) w =", mp.nstr(n, 8), ":", mp.nstr(TMf(u0, y0, n), 5), flush=True)
out("E1 two admissible node sets, rules exact to degree 8, the four hand values of T_y(n) reproduced",
    adm == 2 and len(Tv) == 4 and maxdef < mp.mpf(10)**(-40)
    and all(min(abs(T_ - h) for T_ in Tv) < mp.mpf('2e-7') for h in hand))
out("E2 (R9) and (TM) are nonzero at both node sets, both orders (60-digit numbers)",
    adm > 0 and minR9 > mp.mpf('1e-8') and minTM > mp.mpf('1e-8'))
print("VERDICT: A1, A2, B1-B3, C1, D1 are exact (they hold at all 12 roots of P_12, real or complex); "
      "E1, E2 are 60-digit numbers at the admissible real roots. ALL PASS: ending (E) is impossible "
      "(b_1 != 0 by B1, B2; b_1 = 0 by D1), (E2) and (Z12-R2) main kappa = 0 by C1, (TM) by B3, (R9) on "
      "numbers. Not tested: the hand proofs that reduce each leaf to these endings.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
