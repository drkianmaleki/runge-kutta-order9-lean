# Proposed by claude-fable-5-2 in session 103 of fable_math_run.py, 2026-12-16 23:47.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 70
t, s, a, u, y, al, Y5, phi = sp.symbols('t s a u y al Y5 phi')
d3, d4, d5, dY = sp.symbols('d3 d4 d5 dY')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def P(z): return z**2 - z**3/(2*u)

# ---------------- Part A (exact) ----------------
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
Hi = sp.Matrix(5, 5, lambda i, j: R(1, i + j + 1)).inv()
K4 = sp.expand(sum(Hi[i, j]*t**i*a**j for i in range(5) for j in range(5)))
Uh = sp.expand(K4 - 79380*D(1 - a)*D(t))
C = 168*u**3 - 112*u**2 + 21*u - 1
K3yu = sp.expand(K3.subs({t: y, s: 2*u}, simultaneous=True))
Gp = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
      - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
out("A1 K3 (weight t(1-t)) has K3(1,2u) = 120 C(u)", Z(K3.subs({t: 1, s: 2*u}, simultaneous=True) - 120*C))
out("A2 (s-t)K3(s,t) = 79380 (D(s)D(1-t) - D(1-s)D(t))  [Lemma 103.2]",
    Z((s - t)*K3 - 79380*(D(s)*D(1 - t) - D(1 - s)*D(t))))
out("A3 Uhat_a(t) = a(1-t)K3(t,a)  [Lemma 103.1]", Z(Uh - a*(1 - t)*K3.subs(s, a)))
out("A4 G(u,y) of Appendix 4 = K3(y,2u)/60", Z(60*Gp - K3yu))
out("A5 gcd(D(t),D(1-t)) = 1 and D(1-t)-5D(t) = -(2/21)(t-1)(42t^3-56t^2+21t-2)",
    sp.gcd(sp.Poly(D(t), t), sp.Poly(sp.expand(D(1 - t)), t)).degree() == 0
    and Z(D(1 - t) - 5*D(t) + R(2, 21)*(t - 1)*(42*t**3 - 56*t**2 + 21*t - 2)))
b1s = sp.integrate(sp.expand((1 - t)*(D(t) - phi*D(1 - t))), (t, 0, 1))/(D(0) - phi*D(1))
out("A6 six-node rule on 0, 1, {D(t) = phi D(1-t)}: weight at 0 is 1/(25-5phi)", Z(b1s - 1/(25 - 5*phi)))

# ---------------- Part B (exact): twin row 7 - row 6 ----------------
eqs = [u*d3 + 2*u*(d4 + d5) + al*y + dY,
       u**2*d3 + 4*u**2*(d4 + d5) + al*y**2 + R(2, 3)*u*dY,
       u**3*d3 + 8*u**3*(d4 + d5) + al*y**3 + (u**2 - u*y/2)*dY,
       u**2*d3/2 - 2*u**2*d4 + Y5*d5 + al*P(y) - (u - y)*dY]
sol = sp.solve(eqs, [d3, d4, d5, dY], dict=True)
L5 = (u**3*d3/2 - 4*u**3*d4 + 2*u*Y5*d5 + al*y*P(y)
      + 5/(2*u)*(u**4*d3 + 16*u**4*(d4 + d5) + al*y**4) - (y**2 - 2*u**2)*dY)
out("B1 twin row: (R1),(R2),(R3),(RQ) solvable for every a_76, Y7-Y6 = 2 a_76 y(y-u)/u, (L5) automatic",
    len(sol) == 1 and Z(sol[0][dY] - 2*al*y*(y - u)/u) and Z(L5.subs(sol[0])))

# ---------------- Part C (exact): eliminant and P_12 ----------------
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Ktq, rr = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Ktq.as_expr()
E = sp.Poly(sp.expand(sp.resultant(K3yu, Kt.subs(t, y), y)), u)
fl = [] if E.is_zero else sp.factor_list(E.as_expr())[1]
P12 = [f for f, m in fl if sp.Poly(f, u).degree() == 12]
out("C1 (t-2u) | K, eliminant nonzero, exactly one factor of degree 12",
    rr.is_zero and (not E.is_zero) and len(P12) == 1)
print("  factor degrees:", [(sp.Poly(f, u).degree(), m) for f, m in fl], flush=True)
Dm = lambda z: z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
K3n = lambda p, q: 79380*(Dm(p)*Dm(1 - q) - Dm(1 - p)*Dm(q))/(p - q)
known = [('0.232705638291241', '1.33618959076265', '3.32317006854381632529836417953', 0.04491, 0.06308, 0.452664),
         ('0.441617116131536', '0.358927336423818', '-0.106801668982179199108534739223', 0.03356, 0.03311, 0.434904)]
rts = []
if len(P12) == 1:
    print("  P_12(u) =", P12[0], flush=True)
    rts = [mp.mpf(str(r.evalf(65))) for r in sp.real_roots(sp.Poly(P12[0], u))]
    print("  real roots of P_12:", [mp.nstr(r, 18) for r in rts], flush=True)

# ---------------- Part D (60 digits): the two points ----------------
for n, (us, ys, cs, b1k, b12k, epsk) in enumerate(known, 1):
    if not rts:
        out("D%d skipped (no P_12)" % n, False); continue
    u0 = min(rts, key=lambda r: abs(r - mp.mpf(us))); a0 = 2*u0
    y0 = mp.findroot(lambda z: K3n(z, a0), (mp.mpf(ys), mp.mpf(ys) + mp.mpf('1e-8')))
    Kn = (8*u0**4*Dm(y0) - Dm(a0)*y0**2*(3*y0**2 - 15*u0*y0 + 20*u0**2))/(y0 - a0)
    out("C2.%d tabulated (u,y) is a common zero of K3(y,2u), K~ and u is a root of P_12" % n,
        abs(u0 - mp.mpf(us)) < mp.mpf(10)**(-13) and abs(y0 - mp.mpf(ys)) < mp.mpf(10)**(-12)
        and abs(Kn) < mp.mpf(10)**(-45))
    k = lambda z: K3n(z, a0)/(z - y0)
    Pm = lambda z: z**2 - z**3/(2*u0)
    Yh = lambda z: u0*z*k(z)/(2*k(u0))
    nu = 2*u0**4/(15*Dm(a0))
    H = lambda z: z**5/5 - 3*u0*z**4/4 + 2*u0**2*z**3/3 + nu*z*Dm(z)
    lu, ly = 2*H(u0)/u0**3, u0*y0/2
    lam = lambda z: lu + (ly - lu)*(z - u0)/(y0 - u0)
    Th = lambda z: H(z) + (z - a0)*lam(z)*Pm(z)
    Xi = lambda z: Th(z) - (y0 - 2*lam(z)/u0)*(u0/2)*(z - a0)*(Yh(z) - Pm(z))
    g = lambda z: Xi(z)/(z*(z - u0)*(z - a0)*(z - y0))
    g5, g7, g11 = g(mp.mpf(5)), g(mp.mpf(7)), g(mp.mpf(11))
    cst = 5 - 2*g5/(g7 - g5)
    out("D1.%d Theta(y) = 0 (lambda(y) = uy/2 with K = 0) and Xi_1 = (linear) t(t-u)(t-2u)(t-y)" % n,
        abs(Th(y0)) < mp.mpf(10)**(-45)
        and abs((g11 - g5) - 3*(g7 - g5)) < mp.mpf(10)**(-45)*(abs(g5) + abs(g7)))
    print("  fifth root of Xi_1: c* =", mp.nstr(cst, 32), " (BF:", cs, ")", flush=True)
    out("D2.%d c* agrees with Script BF to 1e-25: rows 3-8 of (Z12-R2) are those of (X1-67)" % n,
        abs(cst - mp.mpf(cs)) < mp.mpf(10)**(-25))
    m = lambda j: (-mp.mpf(1)/(j + 5) + (1 + a0 + y0)/(j + 4) - (a0 + y0 + a0*y0)/(j + 3) + a0*y0/(j + 2))
    c0 = k(mp.mpf(0)); k1, km = k(mp.mpf(1)), k(mp.mpf(-1))
    cf = [c0, (k1 - km)/2, (k1 + km)/2 - c0]
    res = max(abs(sum(m(i + j)*cf[j] for j in range(3))) for i in range(3))/max(abs(z) for z in cf)
    out("D3.%d k = K3(t,2u)/(t-y) spans the kernel of the Gram matrix of t(1-t)(t-2u)(t-y) on P_2 (rank 2)" % n,
        res < mp.mpf(10)**(-45) and abs(m(0)*m(2) - m(1)**2) > mp.mpf(10)**(-12))
    ph = Dm(a0)/Dm(1 - a0)
    print("  phi_0 = %s, b_1 = %s, b_12 = %s, eps = %s" % (mp.nstr(ph, 12), mp.nstr(1/(25 - 5*ph), 12),
          mp.nstr(ph/(25*ph - 5), 12), mp.nstr(126*Dm(1 - a0), 12)), flush=True)
    out("D4.%d b_1 = 1/(25-5phi), b_12 = phi/(25phi-5), eps agree with DA and DB" % n,
        abs(1/(25 - 5*ph) - b1k) < 2e-5 and abs(ph/(25*ph - 5) - b12k) < 2e-5 and abs(126*Dm(1 - a0) - epsk) < 2e-6)

# ---------------- Part F (exact): (6-S), b_1 = 0, w_2 = 7 ----------------
qy, qa = sp.expand(D(1 - y)), sp.expand(D(1 - a))
dd = sp.cancel((qy - qa)/(y - a))
Kta = sp.cancel(K.subs({u: a/2, t: y}, simultaneous=True)/(y - a))
Rr = sp.Poly(sp.expand(sp.resultant(dd, Kta, y)), a)
out("F no two distinct right-Radau nodes (2u, v_2) satisfy K~ = 0: gcd with D(1-a) is 1 (exact)",
    (not Rr.is_zero) and sp.gcd(Rr, sp.Poly(qa, a)).degree() == 0)
print("VERDICT: Parts A, B, C, F exact; Part D at 60 digits. A: Lemmas 103.1, 103.2 and G = K3(y,2u)/60. "
      "F PASS means (6-S) with b_1 = 0, w_2 = 7 is empty with an exact certificate. D2 PASS means the row "
      "system reconstructed in session 103 reproduces BF's c*; it decides nothing about rows 9-12. "
      "The two node sets remain candidates in (Z12-R2) and in (6-S) with b_1 != 0.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
