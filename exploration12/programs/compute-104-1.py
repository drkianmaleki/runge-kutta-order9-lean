# Proposed by claude-fable-5-2 in session 104 of fable_math_run.py, 2026-12-17 00:02.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 50
t, s, a, u, sl = sp.symbols('t s a u sl')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def K(p, q): return K3.subs({t: p, s: q}, simultaneous=True)
C = 168*u**3 - 112*u**2 + 21*u - 1

# ---------------- Part A (exact) ----------------
out("A1 126 D(1-a) K3(0,a) + K3(a,a) = -15120 D(a) C(a/2)  [Lemma 104.2]",
    Z(126*D(1 - a)*K(0, a) + K(a, a) + 15120*D(a)*C.subs(u, a/2)))
mo = lambda n: R(1, n + 2) - R(1, n + 3)
M = sp.Matrix(3, 5, lambda j, k: mo(j + k))
cD = sp.Matrix([sp.Poly(D(t), t).coeff_monomial(t**k) for k in range(5)])
cDt = sp.Matrix([sp.Poly(sp.expand(D(1 - t)), t).coeff_monomial(t**k) for k in range(5)])
out("A2 quartics orthogonal to P_2 for t(1-t): exactly span(D(t), D(1-t))",
    M.rank() == 3 and M*cD == sp.zeros(3, 1) and M*cDt == sp.zeros(3, 1) and sp.Matrix.hstack(cD, cDt).rank() == 2)
N3 = sp.Matrix(3, 4, lambda j, k: mo(j + k + 1) - a*mo(j + k))
kv = sp.Matrix([sp.Poly(K3.subs(s, a), t).coeff_monomial(t**k) for k in range(4)])
mins = [sp.Poly(sp.expand(N3.extract([0, 1, 2], [c for c in range(4) if c != k]).det()), a) for k in range(4)]
g = mins[0]
for p in mins[1:]:
    g = sp.gcd(g, p)
out("A3 cubics orthogonal to P_2 for t(1-t)(t-a): K3(t,a) is one, and the rank is 3 for every a (gcd of minors = 1)",
    all(Z(e) for e in (N3*kv)) and g.degree() == 0)
nu = 2*u**4/(15*D(2*u))
H = t**5/5 - R(3, 4)*u*t**4 + R(2, 3)*u**2*t**3 + nu*t*D(t)
lam = 2*H.subs(t, u)/u**3 + sl*(t - u)
Th = H + (t - 2*u)*lam*(t**2 - t**3/(2*u))
dTh = sp.diff(Th, t)
out("A4 Theta(0) = Theta(u) = Theta(2u) = 0, Theta'(0) = 5 nu/126, Theta'(2u) = 126 D(1-2u) Theta'(0), any slope",
    Z(Th.subs(t, 0)) and Z(Th.subs(t, u)) and Z(Th.subs(t, 2*u)) and Z(dTh.subs(t, 0) - 5*nu/126)
    and Z(dTh.subs(t, 2*u) - 126*D(1 - 2*u)*dTh.subs(t, 0)))
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("A5 CD's sextic = K3(u,2u)/60, and gcd(sextic, C) = 1",
    Z(K(u, 2*u) - 60*sext) and sp.gcd(sp.Poly(sext, u), sp.Poly(C, u)).degree() == 0)
F0 = 400*u**5*C*(2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5)/21
out("A6 CP's F_0 = (5u^4/63)(eps Q1(0) + Q1(2u)) with Q1 = -2u K3(t,2u), eps = 126 D(1-2u)",
    Z(F0 - R(5, 63)*u**4*(-2*u)*(126*D(1 - 2*u)*K(0, 2*u) + K(2*u, 2*u))))

# ---------------- Part B (50 digits): Lemma 104.1(i) on synthetic rules ----------------
def q(x):
    r = sp.Rational(x); return mp.mpf(int(r.p))/int(r.q)
def example(tag, a_s, alone_s, solve_last):
    a0 = q(a_s)
    kc = [q(cf) for cf in sp.Poly(K3.subs(s, sp.Rational(a_s)), t).all_coeffs()]
    dk = [kc[i]*(3 - i) for i in range(3)]
    Kt = lambda z: mp.polyval(kc, z)
    rt = mp.polyroots(kc, maxsteps=500, extraprec=400)
    rs = [mp.re(r) for r in rt]
    nd = [mp.mpf(0), a0, mp.mpf(1)] + rs
    V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
    for k in range(6):
        rhs[k] = mp.mpf(1)/(k + 1)
        for j in range(6):
            V[k, j] = nd[j]**k
    be = mp.lu_solve(V, rhs)
    al = [q(x) for x in alone_s]
    P0 = lambda z: z*(z - a0)*mp.fprod([z - c for c in al])
    B = [-be[3 + j]*mp.polyval(dk, rs[j])*P0(rs[j]) for j in range(3)]
    M3 = mp.matrix(3, 3); r3 = mp.matrix(3, 1)
    for j in range(3):
        M3[j, 0] = 1; M3[j, 1] = rs[j]
        M3[j, 2] = B[j] if solve_last else rs[j]**2
        r3[j] = B[j]*rs[j] if solve_last else B[j]
    gg = mp.lu_solve(M3, r3)
    if solve_last:
        al.append(gg[2]); gc = [gg[0], gg[1]]
    else:
        gc = [gg[0], gg[1], gg[2]]
    G = lambda z: sum(gc[k]*z**k for k in range(len(gc)))
    m = len(al); allp = [mp.mpf(0), a0] + al
    dP = lambda i: mp.fprod([allp[i] - allp[j] for j in range(m + 2) if j != i])
    b = [G(al[i])/(Kt(al[i])*dP(i + 2)) for i in range(m)]
    w0 = be[0] + G(mp.mpf(0))/(Kt(mp.mpf(0))*dP(0)); wa = be[1] + G(a0)/(Kt(a0)*dP(1)); w1 = be[2]
    err = max(abs(sum(b[i]*al[i]**k for i in range(m)) + (w0 if k == 0 else 0) + wa*a0**k + w1
                  - mp.mpf(1)/(k + 1)) for k in range(9))
    A = mp.matrix(m, m)
    for i in range(m):
        for k in range(4):
            A[i, k] = b[i]*dP(i + 2)*al[i]**k
        for k in range(m - 4):
            A[i, 4 + k] = -al[i]**k
    S = mp.svd_r(A, compute_uv=False)
    sv = sorted([abs(S[i]) for i in range(m)])
    print("  %s: m = %d, class of a: %s, quadrature defect %s, two smallest singular values / largest: %s, %s"
          % (tag, m, [mp.nstr(r, 8) for r in rs], mp.nstr(err, 3), mp.nstr(sv[0]/sv[-1], 3),
             mp.nstr(sv[1]/sv[-1], 3)), flush=True)
    out("B %s: class real, rule exact to degree 8, and (Lambda, G) has nullity exactly 1 (Lambda ~ K3(.,a))" % tag,
        max(abs(mp.im(r)) for r in rt) < mp.mpf(10)**(-40) and err < mp.mpf(10)**(-30)
        and sv[0]/sv[-1] < mp.mpf(10)**(-30) and sv[1]/sv[-1] > mp.mpf(10)**(-20))
example("m=7, deg G=2", '3/10', ['1/7', '2/9', '3/8', '4/7', '5/8', '7/9', '8/9'], False)
example("m=6, deg G=1", '2/5', ['1/7', '2/9', '4/7', '5/8', '7/9'], True)
print("VERDICT: Part A exact, Part B at 50 digits. A1, A4, A6 are the identities behind Lemmas 104.2 and 104.3; "
      "A2, A3 and B support Lemma 104.1(i); A5 is the independent certificate for (Z12-7) with rho = u. "
      "The script decides no leaf: Theorem 104A is a hand proof resting on the frames 86B, 90A, 92A, 84A, 92.1, "
      "102.1, 80.1. Not tested here: the conjecture F_1 = -F_0/u for session 88's F (needs CM's F_1).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
