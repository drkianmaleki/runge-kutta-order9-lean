# Proposed by claude-fable-5-2 in session 82 of fable_math_run.py, 2026-12-11 17:47.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve, sqrt as msqrt

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, a, u = sp.symbols('t a u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K(z): return 630*D(z)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))

# ---- Part A: Lemma 82.1
out("A1 K4(t,0) = 630 D(t), K(0) = 25, K(1) = 5",
    sp.expand(K4(t, 0) - K(t)) == 0 and K(0) == 25 and K(1) == 5)
out("A2 K4(1,a) = K(1-a)", sp.expand(K4(1, a) - K(1 - a)) == 0)
eps = sp.expand(K(1 - a)/5)
U = sp.expand(K4(t, a) - eps*K(t))
out("A3 U(1) = 0", sp.expand(U.subs(t, 1)) == 0)
out("A4 int U t^k = a^k - eps[k=0], k = 0..4",
    all(sp.expand(sp.integrate(U*t**k, (t, 0, 1)) - a**k + (eps if k == 0 else 0)) == 0
        for k in range(5)))
U0 = sp.expand(U.subs(t, 0))
B = D(1 - a)/(5*(5*D(1 - a) - D(a)))
out("A5 U(0) = K(a) - 5K(1-a) and B*U(0) = -eps",
    sp.expand(U0 - K(a) + 5*K(1 - a)) == 0 and sp.simplify(B*U0 + eps) == 0)
g = sp.gcd(sp.Poly(D(t), t), sp.Poly(sp.expand(D(1 - t)), t))
out("A6 gcd(D(t), D(1-t)) = 1", g.degree() == 0)

# ---- Part B: synthetic node set, exact
a0 = R(2, 5)
seven = [a0, R(1, 7), R(3, 11), R(5, 9), R(7, 10), R(9, 13), R(11, 12)]
nine = [sp.Integer(0)] + seven + [sp.Integer(1)]
def lagw(n):
    L = sp.Integer(1)
    for m in nine:
        if m != n:
            L = L*(t - m)/(n - m)
    return sp.integrate(sp.expand(L), (t, 0, 1))
beta = {n: lagw(n) for n in nine}
Ua, epsa = U.subs(a, a0), eps.subs(a, a0)
Pi7 = sp.Integer(1)
for n in seven:
    Pi7 = Pi7*(t - n)
dPi7 = sp.diff(sp.expand(Pi7), t)
pv = [(n, n*dPi7.subs(t, n)*(beta[n]*Ua.subs(t, n) - (1 if n == a0 else 0))) for n in seven]
p = sp.expand(sp.interpolate(pv[:3], t))
out("B1 the seven values n*Pi7'(n)*mass_n lie on one quadratic p",
    all(sp.simplify(p.subs(t, n) - val) == 0 for n, val in pv))
out("B2 p(0) = Pi7(0)*(eps + beta_0 U(0))",
    sp.simplify(p.subs(t, 0) - Pi7.subs(t, 0)*(epsa + beta[sp.Integer(0)]*Ua.subs(t, 0))) == 0)

# ---- Part C: (Xak4) with b_1 != 0
base = t*(t - 1)*(t - u)*(t - 2*u)
Mat = sp.Matrix(3, 3, lambda k, j: sp.integrate(sp.expand(base*t**(k + 2 - j)), (t, 0, 1)))
pol = sp.Poly(sp.numer(sp.together(Mat.det())), u)
out("C0 eliminant in u is not identically zero", not pol.is_zero)
print("eliminant:", sp.factor(pol.as_expr()), flush=True)
sq = sp.Poly(sp.sqf_part(pol.as_expr()), u)
fM = sp.lambdify(u, Mat, 'mpmath')
def Dn(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
def Bn(uu): return Dn(1 - 2*uu)/(5*(5*Dn(1 - 2*uu) - Dn(2*uu)))
def Rn(z, uu):
    nu = 2*uu**4/(15*Dn(2*uu))
    G1 = z**5/5 - 3*uu*z**4/4 + 2*uu**2*z**3/3
    return 2*uu*(G1 + nu*z*Dn(z))/(z**2*(z - 2*uu)**2)
tol = mpf('1e-25')
nsets = surv_rows = surv_all = 0
exact_ok = True
for r in sq.nroots(n=50, maxsteps=500):
    if abs(sp.im(r)) > sp.Float('1e-30'):
        continue
    u0 = mpf(str(sp.re(r)))
    if min(abs(u0), abs(2*u0 - 1), abs(u0 - 1)) < mpf('1e-15'):
        continue
    M = fM(u0)
    e1 = e2 = None
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d2 = M[i, 2]*M[j, 1] - M[i, 1]*M[j, 2]
        if abs(d2) > tol:
            e1 = (M[i, 2]*M[j, 0] - M[i, 0]*M[j, 2])/d2
            e2 = (M[i, 1]*M[j, 0] - M[i, 0]*M[j, 1])/d2
            break
    if e1 is None:
        print("u =", mp.nstr(u0, 20), ": degenerate linear system, inspect by hand", flush=True)
        exact_ok = False
        continue
    disc = e1*e1 - 4*e2
    if disc <= tol:
        print("u =", mp.nstr(u0, 20), ": N, n_4 not real and distinct (disc =", mp.nstr(disc, 8), ")", flush=True)
        continue
    N1, N2 = (e1 + msqrt(disc))/2, (e1 - msqrt(disc))/2
    nodes = [mpf(0), u0, 2*u0, N1, N2, mpf(1)]
    if min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) < mpf('1e-15'):
        print("u =", mp.nstr(u0, 20), ": two nodes coincide", flush=True)
        continue
    if abs(Dn(2*u0)) < tol:
        print("u =", mp.nstr(u0, 20), ": D(2u) = 0, excluded by 80.1", flush=True)
        continue
    V, rhs = matrix(6, 6), matrix(6, 1)
    for k in range(6):
        rhs[k] = mpf(1)/(k + 1)
        for i in range(6):
            V[k, i] = nodes[i]**k
    w = lu_solve(V, rhs)
    res = max(abs(sum(w[i]*nodes[i]**k for i in range(6)) - mpf(1)/(k + 1)) for k in (6, 7, 8))
    exact_ok = exact_ok and res < mpf('1e-40')
    nsets += 1
    def tI(N): return 8*u0**4*Dn(N) - Dn(2*u0)*N**2*(3*N**2 - 15*u0*N + 20*u0**2)
    tII = (N1 - u0)*(Rn(N2, u0) - Rn(u0, u0)) - (N2 - u0)*(Rn(N1, u0) - Rn(u0, u0))
    tB = w[0] - Bn(u0)
    rows = min(abs(tI(N1)), abs(tI(N2)), abs(tII)) < tol
    wnz = min(abs(w[i]) for i in range(6)) > tol
    print("node set: u =", mp.nstr(u0, 25), " N, n_4 =", mp.nstr(N1, 25), mp.nstr(N2, 25), flush=True)
    print("   weights:", [mp.nstr(w[i], 12) for i in range(6)], " exactness residual:", mp.nstr(res, 5), flush=True)
    print("   (I) N=N1:", mp.nstr(tI(N1), 12), " (I) N=N2:", mp.nstr(tI(N2), 12),
          " (II):", mp.nstr(tII, 12), " (B1) beta_0 - B(u):", mp.nstr(tB, 12), flush=True)
    if rows and wnz:
        surv_rows += 1
    if rows and wnz and abs(tB) < tol:
        surv_all += 1
        print("   SURVIVOR: passes (I) or (II) and (B1)", flush=True)
print("RESULT: admissible node sets:", nsets, "; passing (I) or (II) alone:", surv_rows,
      "; passing (I) or (II) and (B1):", surv_all, flush=True)
out("C1 every listed node set is a rule exact to degree 8 (no degenerate case)", exact_ok and nsets > 0)
out("C2 no admissible node set passes [(I) or (II)] together with (B1)", surv_all == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
