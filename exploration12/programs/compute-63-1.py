# Proposed by claude-fable-5-2 in session 63 of fable_math_run.py, 2026-12-11 13:32.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
import sympy as sp
import mpmath as mp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

# ---------- Part 1: exact facts ----------
t, s, tau, U, Y = sp.symbols('t s tau u y')
Dx = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, (i + j + 2)*(i + j + 3)))
Gi = Gm.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*tau**j for i in range(4) for j in range(4)))
C = 168*U**3 - 112*U**2 + 21*U - 1
out("K_3(1,2u) = 120 C(u) (K_3 = reproducing kernel, weight t(1-t))",
    sp.expand(K3.subs({t: 1, tau: 2*U}) - 120*C) == 0)
out("(t-tau) K_3(t,tau) is orthogonal to P_2 for the weight t(1-t)",
    all(sp.expand(sp.integrate(sp.expand(t*(1 - t)*(t - tau)*K3*t**j), (t, 0, 1))) == 0
        for j in range(3)))

J = lambda f: sp.integrate(f.subs(t, s), (s, 0, t))
out("interpretation of X(v) = A(Av + c v) - c Av is zero (monomials to degree 6)",
    all(sp.expand(J(J(t**n) + t*t**n) - t*J(t**n)) == 0 for n in range(7)))

random.seed(63)
n = 12
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = R(random.randint(-9, 9), random.randint(1, 9))
c = A*sp.ones(n, 1)
good = True
for m in (8, 5, 3):
    v = sp.zeros(n, 1)
    for i in range(m - 1, n):
        v[i] = R(random.randint(1, 9), random.randint(1, 9))
    Av = A*v
    X = A*(Av + sp.Matrix([c[i]*v[i] for i in range(n)])) - sp.Matrix([c[i]*Av[i] for i in range(n)])
    good = good and all(X[i] == 0 for i in range(m)) \
        and X[m] == (c[m - 1] - c[m])*A[m, m - 1]*v[m - 1]
out("Lemma 63.1(b) on a random explicit 12-stage tableau (m = 8, 5, 3)", good)

gs = (s - Y)*s*(s - U)*(s - 2*U)
Gsym = lambda z: sp.integrate(gs, (s, 0, z))
pe = 8*U**4*Dx(Y) - Dx(2*U)*Y**2*(3*Y**2 - 15*U*Y + 20*U**2)
out("pair equation: G(a) y D(y) - G(y) a D(a) = -(u y/30) * (38C's equation)",
    sp.expand(Gsym(2*U)*Y*Dx(Y) - Gsym(Y)*2*U*Dx(2*U) + U*Y*pe/30) == 0)

# ---------- Part 2: the two pairs, 100 digits ----------
mp.mp.dps = 110
TOL = mp.mpf(10)**(-80)
def q2m(r):
    r = sp.Rational(r)
    return mp.mpf(int(r.p))/mp.mpf(int(r.q))
def padd(p, q):
    m = max(len(p), len(q))
    return [(p[i] if i < len(p) else mp.mpf(0)) + (q[i] if i < len(q) else mp.mpf(0)) for i in range(m)]
def psc(a, p): return [a*z for z in p]
def pmul(p, q):
    r = [mp.mpf(0)]*(len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a*b
    return r
def pev(p, z):
    v = mp.mpf(0)
    for cf in reversed(p):
        v = v*z + cf
    return v
def pint01(p): return sum(cf/(i + 1) for i, cf in enumerate(p))
def pdivlin(p, r):
    m = len(p) - 1
    b = [mp.mpf(0)]*m
    b[m - 1] = p[m]
    for k in range(m - 1, 0, -1):
        b[k - 1] = p[k] + r*b[k]
    return b, p[0] + r*b[0]
def lagr(xs, ys):
    res = [mp.mpf(0)]
    for i, xi in enumerate(xs):
        num, den = [mp.mpf(1)], mp.mpf(1)
        for j, xj in enumerate(xs):
            if j != i:
                num = pmul(num, [-xj, mp.mpf(1)])
                den *= (xi - xj)
        res = padd(res, psc(ys[i]/den, num))
    return res
def pmax(p): return max(abs(z) for z in p)

Kc = [sp.Poly(K3, t).coeff_monomial(t**i) for i in range(4)]
def evtau(expr, val):
    v = mp.mpf(0)
    for cc in sp.Poly(expr, tau).all_coeffs():
        v = v*val + q2m(cc)
    return v
Dm = [q2m(R(5, 126)), q2m(R(-10, 21)), q2m(R(5, 3)), q2m(R(-20, 9)), mp.mpf(1)]
Dn = lambda z: pev(Dm, z)
f1 = lambda u, y: sum(evtau(Kc[i], 2*u)*y**i for i in range(4))
f2 = lambda u, y: 8*u**4*Dn(y) - Dn(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)

pairs = [("1", '0.232705638291241', '1.33618959076265', '3.32317006854381632529836417953'),
         ("2", '0.441617116131536', '0.358927336423818', '-0.106801668982179199108534739223')]
for name, u0, y0, cBF in pairs:
    print("--- pair", name, "---", flush=True)
    sol = mp.findroot(lambda uu, yy: [f1(uu, yy), f2(uu, yy)], (mp.mpf(u0), mp.mpf(y0)),
                      tol=mp.mpf(10)**(-95), maxsteps=80)
    u, y = sol[0], sol[1]
    a = 2*u
    out("pair %s: (u, y) reproduces Appendix 4 to 1e-12" % name,
        abs(u - mp.mpf(u0)) < 1e-12 and abs(y - mp.mpf(y0)) < 1e-12)
    out("pair %s: D(2u) != 0 and D(y) != 0" % name, abs(Dn(a)) > 1e-6 and abs(Dn(y)) > 1e-6)
    Kp = [evtau(Kc[i], a) for i in range(4)]
    kq, rem = pdivlin(Kp, y)
    k = psc(1/kq[2], kq)
    out("pair %s: (t - y) divides K_3(t, 2u)" % name, abs(rem) < TOL*pmax(Kp))
    W = pmul(pmul([-a, mp.mpf(1)], [-y, mp.mpf(1)]), k)
    out("pair %s: t(1-t)W orthogonal to P_2" % name,
        all(abs(pint01(pmul([mp.mpf(0)]*(j + 1) + [mp.mpf(1)], pmul([mp.mpf(1), -1], W)))) < TOL
            for j in range(3)))
    Yh = psc(u/(2*pev(k, u)), [mp.mpf(0)] + k)
    P = [mp.mpf(0), mp.mpf(0), mp.mpf(1), -1/(2*u)]
    zeta = psc(u/2, pmul([-a, mp.mpf(1)], padd(Yh, psc(-1, P))))
    def Gpoly(m):
        p = [mp.mpf(0)]*(m + 5)
        p[m + 2] = 2*u**2/(m + 2); p[m + 3] = -3*u/(m + 3); p[m + 4] = mp.mpf(1)/(m + 4)
        return p
    tD = [mp.mpf(0)] + Dm
    nu5 = 2*u**4/(15*Dn(a))
    r3 = 7*u**2/30 + 2*nu5*Dn(u)/u**2
    ry = u*y/2
    l1 = (ry - r3)/(y - u); l0 = ry - l1*y
    H = padd(padd(Gpoly(1), pmul(pmul([-a, mp.mpf(1)], [l0, l1]), Yh)), psc(nu5, tD))
    Xi1 = padd(H, psc(-y, zeta))
    out("pair %s: Xi_1 has degree <= 5 and vanishes at 0, u, a, y" % name,
        len(Xi1) <= 6 and all(abs(pev(Xi1, z)) < TOL for z in (mp.mpf(0), u, a, y)))
    e1 = Xi1[5]
    cst = -Xi1[4]/e1 - (u + a + y)
    print("  e_1 =", mp.nstr(e1, 20), "  c* =", mp.nstr(cst, 30), flush=True)
    out("pair %s: e_1 != 0 (Xi_1 is not identically zero)" % name, abs(e1) > 1e-6)
    out("pair %s: c* agrees with Script BF to 1e-25" % name, abs(cst - mp.mpf(cBF)) < mp.mpf(10)**(-25))
    I0 = mp.mpf(1)/120 - u/20 + u**2/12
    I1 = mp.mpf(1)/210 - u/40 + u**2/30
    lhs = pint01(pmul([mp.mpf(1), -1], Xi1))
    print("  y - I_1/I_0 =", mp.nstr(y - I1/I0, 15), flush=True)
    out("pair %s: int_0^1 (1-t) Xi_1 = I_1 - y I_0" % name, abs(lhs - (I1 - y*I0)) < TOL)
    out("pair %s: hand certificate, y != I_1/I_0" % name, abs(y - I1/I0) > 1e-3)
    # session 54's recipe for Xi_2
    c8 = cst
    G2 = Gpoly(2)
    w2y = (u/2)*y**2*(y - a)
    h2a = -pev(G2, a)/(a*Dn(a))
    h2y = -(pev(G2, y) + w2y*pev(P, y))/(y*Dn(y))
    sl = (h2y - h2a)/(y - a)
    h2 = [h2a - sl*a, sl]
    w2u = -2*(pev(G2, u) + pev(h2, u)*u*Dn(u))/u**2
    w2c = (y**2*pev(zeta, c8) - pev(G2, c8) - pev(h2, c8)*c8*Dn(c8))/pev(Yh, c8)
    w2 = lagr([a, y, u, c8], [mp.mpf(0), w2y, w2u, w2c])
    Xi2 = padd(padd(padd(G2, pmul(w2, Yh)), pmul(h2, tD)),
               padd(psc(-(y + c8), H), psc(y*c8, zeta)))
    out("pair %s: Xi_2 has degree <= 6 and vanishes at 0, u, a, y, c*" % name,
        len(Xi2) <= 7 and all(abs(pev(Xi2, z)) < TOL for z in (mp.mpf(0), u, a, y, c8)))
    r = Xi2[6]/e1
    diff = padd(Xi2, psc(-r, pmul([-c8, mp.mpf(1)], Xi1)))
    out("pair %s: Xi_2 = r (t - c*) Xi_1, so c** = c* (BF's double root)" % name,
        abs(Xi2[6]) > 1e-12 and pmax(diff) < TOL)
    print("  r =", mp.nstr(r, 20), "  r (1 + e_1) =", mp.nstr(r*(1 + e1), 20), flush=True)
    print("  INFO pair %s: frame constant r = 1/(1+e_1) %s" %
          (name, "HOLDS" if abs(r*(1 + e1) - 1) < TOL else "DOES NOT HOLD"), flush=True)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
