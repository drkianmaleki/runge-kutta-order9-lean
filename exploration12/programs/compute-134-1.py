# Proposed by claude-fable-5-2 in session 134 of fable_math_run.py, 2026-12-17 06:54.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, u, y, th, c, b, P, Q = sp.symbols('t u y th c b P Q')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
out("A1 tD is orthogonal to P_3 on [0,1] and D(1) = 1/126",
    all(sp.integrate(t**(k + 1)*D(t), (t, 0, 1)) == 0 for k in range(4)) and D(1) == R(1, 126))
out("A2 top column: Delta_2(k_1) = b (1-c)^2/2",
    sp.expand(b*(1 - c) - b*(1 - c**2)/2 - b*(1 - c)**2/2) == 0)
so = sp.solve([P + Q - b*(1 - c), P + th*Q - b*(1 - c**2)/2], [P, Q], dict=True)[0]
d3 = so[P] + th**2*so[Q] - b*(1 - c**3)/3
out("A3 column k_2: Q (1-th) = b (1-c)^2/2 and Delta_3(k_2) = b (1-c)^2 (1 + 2c - 3 th)/6",
    sp.simplify(so[Q]*(1 - th) - b*(1 - c)**2/2) == 0 and
    sp.simplify(d3 - b*(1 - c)**2*(1 + 2*c - 3*th)/6) == 0)
D126 = sp.expand(126*D(t))
r1 = sp.resultant(D126, sp.expand(126*81*D((1 + 2*t)/3)), t)
print("    Res_t(126 D(t), 126*81 D((1+2t)/3)) =", r1, flush=True)
out("A4 exact: no root xi of D has (1 + 2 xi)/3 a root of D", r1 != 0)
rts = [z.evalf(30) for z in sp.real_roots(sp.Poly(D126, t))]
gap = min(abs((1 + 2*a)/3 - a2) for a in rts for a2 in rts)
print("    roots of D:", [sp.N(z, 12) for z in rts], " smallest |(1+2 xi)/3 - xi'| =", sp.N(gap, 8), flush=True)
out("A5 D has four real roots and the smallest distance is 0.0101 (hand value of 134A)",
    len(rts) == 4 and abs(gap - R(101, 10000)) < R(1, 10000))
# C: row 12 and ending (E2)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
K = sp.expand(126*(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)))
Kq = sp.cancel(K/(y - 2*u))
out("C0 (y - 2u) divides K, quotient K~ is a polynomial",
    Kq.is_polynomial(u, y) and sp.expand(Kq*(y - 2*u) - K) == 0)
fl = sp.factor_list(sp.resultant(G, Kq, y))[1]
print("    Res_y(G, K~): (degree, multiplicity) of the factors:", [(sp.degree(f, u), m) for f, m in fl], flush=True)
cand = [f for f, m in fl if sp.degree(f, u) == 12]
out("C1 Res_y(G, K~) has exactly one factor of degree 12 (P_12)", len(cand) == 1)
P12 = cand[0]
S6 = sp.expand(G.subs(y, u))
out("C2 G(u,u) = 4704u^6 - 10584u^5 + 9212u^4 - 3990u^3 + 910u^2 - 105u + 5 (CD's sextic)",
    sp.expand(S6 - (4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5)) == 0)
g = sp.gcd(sp.Poly(P12, u), sp.Poly(S6, u))
out("C3 EXACT: gcd(P_12, G(u,u)) = 1, so u is a twin of 2u at no root of P_12, real or complex",
    g.degree() == 0)
hits = {}
for (lo, hi), mult in sp.Poly(P12, u).intervals(eps=R(1, 10**40)):
    um = (lo + hi)/2
    u0 = mp.mpf(str(sp.N(um, 50)))
    cf = [mp.mpf(str(sp.N(cc.subs(u, um), 50))) for cc in sp.Poly(G, y).all_coeffs()]
    d = min(abs(r - u0) for r in mp.polyroots(cf, maxsteps=500, extraprec=300))
    print("    real root u =", mp.nstr(u0, 15), "  distance from u to the nearest root of G(u,.):",
          mp.nstr(d, 8), flush=True)
    for key in ('0.232706', '0.441617'):
        if abs(um - R(key)) < R(1, 10**5): hits[key] = d
out("C4 at the two node sets the distance is 0.0760 and 0.0827 (session 121's hand values, from DA's table)",
    len(hits) == 2 and abs(hits['0.232706'] - mp.mpf('0.0760')) < mp.mpf('0.0001')
    and abs(hits['0.441617'] - mp.mpf('0.0827')) < mp.mpf('0.0001'))
print("VERDICT: A1-A4 and C0-C3 are exact; A5 and C4 are numbers (30 and 50 digits). "
      "C3 decides ending (E2) and, by 105B as quoted in sessions 121 and 132, (Z12-R2) main with kappa = 0. "
      "Not tested: the hand proof of 134A (frame, count, identical rows) and the cited 130.3, 131.1(b).",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
