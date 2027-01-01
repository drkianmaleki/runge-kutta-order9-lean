# Proposed by claude-fable-5-2 in session 83 of fable_math_run.py, 2026-12-16 09:01.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s = sp.symbols('t u s')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))

# ---- Part A
a = 2*u
Uh = sp.expand(K4(t, a) - 126*D(1 - a)*630*D(t))
out("A1 Uhat(1) = 0 and Uhat = 0 at u = 0",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Uh.subs(u, 0)) == 0)
out("A2 int Uhat t^k = (2u)^k - 126 D(1-2u) [k=0], k = 0..4",
    all(sp.expand(sp.integrate(Uh*t**k, (t, 0, 1)) - a**k
                  + (126*D(1 - a) if k == 0 else 0)) == 0 for k in range(5)))
Ut = sp.expand(sp.cancel(Uh/u))
out("A2b Uhat/u is a polynomial", sp.Poly(Ut, t, u) is not None)

G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
nu = 2*u**4/(15*D(2*u))
N = G1 + nu*t*D(t)
tDp = sp.expand(sp.diff(t*D(t), t).subs(t, 2*u))
W0 = sp.cancel(N/(t*(t - 2*u)))
out("A3 N(2u) = 0, W0(0) = -5nu/(252u), W0(2u) = nu (tD)'(2u)/(2u)",
    sp.simplify(N.subs(t, 2*u)) == 0
    and sp.simplify(W0.subs(t, 0) + 5*nu/(252*u)) == 0
    and sp.simplify(W0.subs(t, 2*u) - nu*tDp/(2*u)) == 0)

# synthetic example: u = 1/3, a cubic xQ with xQ(u) = u^2/2 and (S3)
u0 = R(1, 3)
q0, q1 = sp.symbols('q0 q1')
xQ = q0 + q1*t + R(1, 2)*t**2 + t**3
W0n = sp.cancel(W0.subs(u, u0))
sol = sp.solve([xQ.subs(t, u0) - u0**2/2,
                W0n.subs(t, 0)*xQ.subs(t, 2*u0) - W0n.subs(t, 2*u0)*q0], [q0, q1], dict=True)[0]
xQn = xQ.subs(sol)
Pn = t**2*(2*u0 - t)/(2*u0)
Xi = sp.expand(xQn - Pn)
th = W0n.subs(t, 2*u0)/xQn.subs(t, 2*u0)
lam = sp.cancel(2*u0*(W0n - th*Xi)/(t*(t - 2*u0)))
Theta = sp.expand(N.subs(u, u0) + (t - 2*u0)*lam*Pn)
out("A4 (S3) => lambda linear, Theta = theta' t (t-2u) Xi, Xi(u) = 0",
    sp.Poly(lam, t).degree() <= 1
    and sp.expand(Theta - th*t*(t - 2*u0)*Xi) == 0 and Xi.subs(t, u0) == 0)

# ---- Part C: the system (S1), (S2), (S3)
E1 = sp.expand(Ut.subs(t, s))
Q = sp.expand(sp.cancel((Ut - E1)/(t - s)))
Q0, Qu, Q2 = [sp.expand(Q.subs(t, v)) for v in (0, u, 2*u)]
E2 = sp.expand(Q2 + 4*Qu)
E3 = sp.expand(126*tDp*Q0 + 5*Q2)
r12 = sp.Poly(sp.resultant(E1, E2, s), u)
r13 = sp.Poly(sp.resultant(E1, E3, s), u)
out("C0 the resultants in sigma are not identically zero", not r12.is_zero and not r13.is_zero)
g = sp.gcd(r12, r13)
print("degrees of r12, r13, gcd:", r12.degree(), r13.degree(), g.degree(), flush=True)
print("gcd (factored):", sp.factor(g.as_expr()), flush=True)

fE2 = sp.lambdify((s, u), E2, 'mpmath')
fE3 = sp.lambdify((s, u), E3, 'mpmath')
fQu = sp.lambdify((s, u), Qu, 'mpmath')
fU2 = sp.lambdify(u, sp.expand(Ut.subs(t, 2*u)), 'mpmath')
fD2 = sp.lambdify(u, D(2*u), 'mpmath')
ftD = sp.lambdify(u, tDp, 'mpmath')
tol, small = mpf('1e-25'), mpf('1e-18')
roots = []
if g.degree() > 0:
    for f, _ in sp.factor_list(g.as_expr(), u)[1]:
        for r in sp.Poly(f, u).real_roots():
            roots.append(mpf(str(sp.N(r, 55))))
cands = []
for uu in roots:
    adm_u = min(abs(uu), abs(fD2(uu)), abs(fU2(uu)), abs(ftD(uu))) > small
    uf = sp.Float(mp.nstr(uu, 55), 55)
    p1 = sp.Poly(E1.subs(u, uf), s)
    for sr in p1.nroots(n=45, maxsteps=500):
        if abs(sp.im(sr)) > sp.Float('1e-30'):
            continue
        ss = mpf(str(sp.re(sr)))
        v2, v3 = abs(fE2(ss, uu)), abs(fE3(ss, uu))
        adm = adm_u and abs(fQu(ss, uu)) > small
        print("u =", mp.nstr(uu, 20), " sigma =", mp.nstr(ss, 20), " |E2| =", mp.nstr(v2, 5),
              " |E3| =", mp.nstr(v3, 5), " admissible:", adm, flush=True)
        if max(v2, v3) < tol and adm:
            cands.append((uu, ss))
            sf = sp.Float(mp.nstr(ss, 50), 50)
            Qn = Q.subs({u: uf, s: sf})
            kh = uf**2/(2*Qn.subs(t, uf))
            Xin = sp.Poly(sp.expand(kh*Qn - t**2*(2*uf - t)/(2*uf)), t)
            print("   SURVIVOR: roots of Xi (u, c_6, c_7):", Xin.nroots(n=30), flush=True)

U4 = sp.Poly(Ut, t).coeff_monomial(t**4)
Ei2 = sp.expand(Ut.subs(t, 2*u) + 4*Ut.subs(t, u))
Ei3 = sp.expand(126*tDp*Ut.subs(t, 0) + 5*Ut.subs(t, 2*u))
ginf = sp.gcd(sp.gcd(sp.Poly(U4, u), sp.Poly(Ei2, u)), sp.Poly(Ei3, u))
print("sigma = infinity: gcd(U4, S2, S3) =", ginf.as_expr(), flush=True)
out("C1 sigma = infinity: the three polynomials in u have constant gcd (exact)", ginf.degree() == 0)
print("RESULT: real roots of the gcd:", len(roots), "; admissible (u, sigma) passing S1, S2, S3:",
      len(cands), " [gcd exact; root tests at 45-55 digits]", flush=True)
out("C2 no admissible real (u, sigma) with finite sigma satisfies (S1), (S2), (S3)", len(cands) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
