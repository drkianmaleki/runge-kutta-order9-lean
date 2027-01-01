# Proposed by claude-fable-5-2 in session 84 of fable_math_run.py, 2026-12-16 09:14.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from functools import reduce
from mpmath import mp, mpf, sqrt as msqrt

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))
def I01(f): return sp.integrate(sp.expand(f), (t, 0, 1))

a = 2*u
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))

# ---- Part A
out("A1 Uhat(1) = 0; int Uhat t^k = (2u)^k - eps [k=0], k = 0..4",
    sp.expand(Uh.subs(t, 1)) == 0
    and all(sp.expand(I01(Uh*t**k) - a**k + (eps if k == 0 else 0)) == 0 for k in range(5)))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("A2 Q1 = Uhat/(t-1) is a polynomial of degree <= 3 in t",
    Q1.is_polynomial(t, u) and sp.expand(Q1*(t - 1) - Uh) == 0 and sp.Poly(Q1, t).degree() <= 3)
out("A3 Q1 is orthogonal to t(t-1)(t-2u) t^k, k = 0,1,2",
    all(sp.expand(I01(Q1*t*(t - 1)*(t - a)*t**k)) == 0 for k in range(3)))
M = sp.Matrix(3, 4, lambda k, j: I01(t*(t - 1)*(t - a)*t**(k + j)))
minors = [sp.Poly(sp.expand(M.extract([0, 1, 2], [j for j in range(4) if j != jj]).det()), u)
          for jj in range(4)]
gm = reduce(sp.gcd, minors)
print("gcd of the four 3x3 minors:", gm.as_expr(), flush=True)
out("A4 the moment matrix has rank 3 for every u (constant gcd)", gm.degree() == 0)
I0 = I01(Q1)
out("A5 int Q1 t^k = eps[k=0] + (2u)^k/(2u-1) + (int Q1 - 1/(2u-1) - eps), k = 0..5",
    all(sp.cancel(I01(Q1*t**k) - ((eps if k == 0 else 0) + a**k/(a - 1) + I0 - 1/(a - 1) - eps)) == 0
        for k in range(6)))

Q10, Q1u, Q12 = [sp.expand(Q1.subs(t, v)) for v in (0, u, a)]
Q1p0 = sp.expand(sp.diff(Q1, t).subs(t, 0))
tDp = sp.expand(sp.diff(t*D(t), t).subs(t, a))
E2 = sp.expand(Q12 + 4*Q1u)
E3 = sp.expand(126*tDp*Q10 + 5*Q12)
E4 = sp.expand((1 - 24*u)*Q10 - 2*u*Q1p0)
print("E2(1/4) =", E2.subs(u, R(1, 4)), "  E3(1/4) =", E3.subs(u, R(1, 4)), flush=True)
out("A0 hand values E2(1/4) = -15, E3(1/4) = -225/16",
    E2.subs(u, R(1, 4)) == -15 and E3.subs(u, R(1, 4)) == R(-225, 16))

G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
nu = 2*u**4/(15*D(a))
W0 = sp.cancel((G1 + nu*t*D(t))/(t*(t - a)))
W00, W0p0 = W0.subs(t, 0), sp.diff(W0, t).subs(t, 0)
out("A6 W0(0) = -5nu/(252u); W0'(0)Q1(0) - W0(0)Q1'(0) = -(5nu/(504u^2)) E4",
    sp.simplify(W00 + 5*nu/(252*u)) == 0
    and sp.simplify(W0p0*Q10 - W00*Q1p0 + 5*nu/(504*u**2)*E4) == 0)

# ---- Part B
def strip(p):
    P = sp.Poly(p, u)
    if P.is_zero:
        return P
    return P.terms_gcd()[1]
e2, e3, e4 = strip(E2), strip(E3), strip(E4)
out("B0 E2, E3, E4 are nonzero polynomials", not e2.is_zero and not e3.is_zero and not e4.is_zero)
for nm, p in (("E2", e2), ("E3", e3), ("E4", e4)):
    print(nm, "(powers of u removed): degree", p.degree(), ":", sp.factor(p.as_expr()), flush=True)

fQ1 = sp.lambdify((t, u), Q1, 'mpmath')
def Dm(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
small = mpf('1e-20')
def adm_base(uu):
    return min(abs(uu), abs(2*uu - 1), abs(Dm(2*uu)), abs(fQ1(0, uu)), abs(fQ1(uu, uu))) > small
def real_roots(P):
    rs = []
    if P.degree() > 0:
        for f, _ in sp.factor_list(P.as_expr(), u)[1]:
            if sp.Poly(f, u).degree() > 0:
                for r in sp.Poly(f, u).real_roots():
                    rs.append(mpf(str(sp.N(r, 55))))
    return rs

G23 = sp.gcd(e2, e3)
print("gcd(E2, E3):", G23.as_expr(), flush=True)
surv = [uu for uu in real_roots(G23) if adm_base(uu) and abs(fQ1(2*uu, uu)) > small]
for uu in surv:
    print("   SURVIVOR (c_e != 0, or c_e = 0 with q_5 = 0): u =", mp.nstr(uu, 30), flush=True)
out("B1 no admissible real u with E2 = E3 = 0 [gcd exact; admissibility at 55 digits]", len(surv) == 0)

# ---- Part C
gb = sp.gcd(e3, sp.Poly(sp.expand(126*D(1 - a)), u))
print("INFO: b_1 = 0 compatible with E3 = 0:", gb.degree() > 0, flush=True)
G34 = sp.gcd(e3, e4)
print("gcd(E3, E4):", G34.as_expr(), flush=True)
surv8 = [uu for uu in real_roots(G34) if adm_base(uu)]
for uu in surv8:
    print("   SURVIVOR (c_e = 0, e = 8): u =", mp.nstr(uu, 30), flush=True)
out("C2 no admissible real u with E3 = E4 = 0 [gcd exact; admissibility at 55 digits]", len(surv8) == 0)

cs = sp.Poly(Q1, t).all_coeffs()
cs = [sp.Integer(0)]*(4 - len(cs)) + cs
qc = [sp.lambdify(u, c, 'mpmath') for c in cs]
fE2 = sp.lambdify(u, e2.as_expr(), 'mpmath')
live = []
for uu in real_roots(e3):
    adm = adm_base(uu)
    print("root of E3: u =", mp.nstr(uu, 25), " admissible:", adm,
          " |E2| =", mp.nstr(abs(fE2(uu)), 5), flush=True)
    if not adm:
        continue
    q3, q2, q1, q0 = [mpf(f(uu)) for f in qc]
    b1 = 126*Dm(1 - 2*uu)/fQ1(0, uu)
    kh = uu**2/(2*fQ1(uu, uu))
    x3, x2, x1, x0 = kh*q3 + 1/(2*uu), kh*q2 - 1, kh*q1, kh*q0
    qa, qb = x3, x2 + x3*uu
    qcc = x1 + uu*qb
    rem1 = x0 + uu*qcc
    disc = qb**2 - 4*qa*qcc
    nuv = 2*uu**4/(15*Dm(2*uu))
    n = [mpf(1)/5 + nuv, -3*uu/4 - 20*nuv/9, 2*uu**2/3 + 5*nuv/3, -10*nuv/21, 5*nuv/126]
    w3 = n[0]; w2 = n[1] + 2*uu*w3; w1 = n[2] + 2*uu*w2; w0 = n[3] + 2*uu*w1
    rem2 = n[4] + 2*uu*w0
    th = w0/x0
    f3, f2, f1 = w3 - th*x3, w2 - th*x2, w1 - th*x1
    l1 = f3; l0 = f2 + 2*uu*f3; rem3 = f1 + 2*uu*l0
    lam1, lam0 = 2*uu*l1, 2*uu*l0
    den = uu/2 - th - lam1
    print("   b_1 = B(u) =", mp.nstr(b1, 20), " remainders (expect ~0):",
          mp.nstr(abs(rem1), 3), mp.nstr(abs(rem2), 3), mp.nstr(abs(rem3), 3),
          " lambda(0) =", mp.nstr(lam0, 12), flush=True)
    if disc <= small or abs(qa) <= small:
        print("   c_6, c_7 not real and distinct (disc =", mp.nstr(disc, 8), "): dead", flush=True)
        continue
    c6, c7 = (-qb - msqrt(disc))/(2*qa), (-qb + msqrt(disc))/(2*qa)
    bad67 = any(abs(cc - v) < mpf('1e-15') for cc in (c6, c7) for v in (0, uu, 2*uu))
    if abs(den) <= small:
        print("   c_6, c_7 =", mp.nstr(c6, 20), mp.nstr(c7, 20), "; no c_8: dead for e in {9,10}", flush=True)
        continue
    c8 = lam0/den
    bad8 = any(abs(c8 - v) < mpf('1e-15') for v in (0, uu, 2*uu, c6, c7))
    print("   c_6, c_7 =", mp.nstr(c6, 20), mp.nstr(c7, 20), " c_8 =", mp.nstr(c8, 20),
          " node clash:", bad67 or bad8, flush=True)
    if not (bad67 or bad8):
        live.append(uu)

print("RESULT B: admissible u for (c_e != 0) or (c_e = 0, q_5 = 0):", len(surv), flush=True)
print("RESULT C: admissible u for (c_e = 0, e = 8):", len(surv8), flush=True)
print("RESULT (Xak7-0B), e in {9,10}: live real roots of E3:", len(live),
      [mp.nstr(v, 20) for v in live], " [numbers at 55 digits; not a PASS/FAIL item]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
