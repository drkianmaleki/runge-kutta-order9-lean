# Proposed by claude-fable-5-2 in session 105 of fable_math_run.py, 2026-12-17 00:18.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, random
from sympy import Rational as R
mp.mp.dps = 70
t, s, u, y, x, c = sp.symbols('t s u y x c')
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
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
G = sp.expand(K(y, 2*u)/60)
Kp = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
nu = 2*u**4/(15*D(2*u))
H = t**5/5 - R(3, 4)*u*t**4 + R(2, 3)*u**2*t**3 + nu*t*D(t)

# ---------------- Part A (exact) ----------------
out("A1 H(y) - y^3 (y-2u)^2/4 = y K(u,y)/(60 D(2u))  [rows 6,7: Theta(y)=0 with lambda(y)=uy/2 is 38C]",
    Z(H.subs(t, y) - y**3*(y - 2*u)**2/4 - y*Kp/(60*D(2*u))))
a2, a3, ss = sp.symbols('a2 a3 ss')
sol = sp.solve([x*a2 + u*a3 + 2*u*ss - c**2/2,
                x**2*a2 + u**2*a3 + 4*u**2*ss - c**3/3 - (x**2 - 2*x*u/3)*a2,
                x**3*a2 + u**3*a3 + 8*u**3*ss - c**4/4 - (x**3 - u**2*x + u*x*c/2)*a2],
               [a2, a3, ss], dict=True)
out("A2 a row with empty tail has x q = c^2 - c^3/(2u)  [constants of d_3, d_4]",
    len(sol) == 1 and Z(x*sol[0][a2] - (c**2 - c**3/(2*u))))
qq, rr = sp.div(sp.Poly(Kp, y), sp.Poly(y - 2*u, y))
Kt = qq.as_expr()
fl = sp.factor_list(sp.resultant(G, Kt, y), u)
print("  Res_y(G, K~): (degree, multiplicity) of factors:",
      sorted((sp.Poly(f, u).degree(), m) for f, m in fl[1]), flush=True)
P12s = [f for f, m in fl[1] if sp.Poly(f, u).degree() == 12]
out("A3 (y-2u) divides K, and Res_y(G, K~) has exactly one factor of degree 12", rr.is_zero and len(P12s) == 1)
gdeg = max(sp.gcd(sp.Poly(f, u), sp.Poly(sext, u)).degree() for f, m in fl[1])
for f, m in fl[1]:
    gg = sp.gcd(sp.Poly(f, u), sp.Poly(sext, u))
    if gg.degree() > 0:
        print("  common factor with the sextic:", gg.as_expr(), " real roots:", sp.Poly(gg, u).real_roots(), flush=True)
out("A4 K3(u,2u) = 60*sextic and gcd(sextic, Res_y(G, K~)) = 1: (Z12-R2) main with kappa = 0 is EMPTY (exact)",
    Z(K(u, 2*u) - 60*sext) and gdeg == 0)

# ---------------- Part B (70 digits): Xi_1 at the points of P_12 ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fKt = sp.lambdify((u, y), Kt, 'mpmath'); fK3 = sp.lambdify((t, s), K3, 'mpmath'); fC = sp.lambdify(u, C, 'mpmath')
Gy = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
refs = [(mp.mpf('0.232705638291241'), mp.mpf('3.32317006854381632529836417953')),
        (mp.mpf('0.441617116131536'), mp.mpf('-0.106801668982179199108534739223'))]
matched = 0
tiny = mp.mpf(10)**(-40)
for r in (sp.Poly(P12s[0], u).real_roots() if len(P12s) == 1 else []):
    u0 = mp.mpf(str(sp.N(r, 80))); a0 = 2*u0
    ys = mp.polyroots([f(u0) for f in Gy], maxsteps=1000, extraprec=600)
    hit = [i for i in range(3) if abs(mp.im(ys[i])) < tiny and abs(fKt(u0, mp.re(ys[i]))) < tiny]
    if len(hit) != 1 or max(abs(mp.im(z)) for z in ys) > tiny:
        print("  u = %s: no real pair with a real class (skipped)" % mp.nstr(u0, 15), flush=True); continue
    y0 = mp.re(ys[hit[0]]); n1, n2 = [mp.re(ys[i]) for i in range(3) if i != hit[0]]
    nu0 = 2*u0**4/(15*Dm(a0))
    Hm = lambda z: z**5/5 - 3*u0*z**4/4 + 2*u0**2*z**3/3 + nu0*z*Dm(z)
    Pm = lambda z: z**2 - z**3/(2*u0)
    km = lambda z: (z - n1)*(z - n2)
    Ym = lambda z: u0*z*km(z)/(2*km(u0))
    sl = (u0*y0/2 - 2*Hm(u0)/u0**3)/(y0 - u0)
    Th = lambda z: Hm(z) + (z - a0)*(u0*y0/2 + sl*(z - y0))*Pm(z)
    Xi = lambda z: Th(z) + sl*(z - a0)*(z - y0)*(Ym(z) - Pm(z))
    Q2 = lambda z: Xi(z)/(z*(z - a0)*(z - y0))
    pts = [mp.mpf(-2), mp.mpf(-1), mp.mpf(3)]
    V = mp.matrix(3, 3); rh = mp.matrix(3, 1)
    for i, p in enumerate(pts):
        V[i, 0] = 1; V[i, 1] = p; V[i, 2] = p*p; rh[i] = Q2(p)
    q = mp.lu_solve(V, rh)
    qf = lambda z: q[0] + q[1]*z + q[2]*z*z
    e1 = max(abs(Xi(z)) for z in (mp.mpf(0), u0, a0, y0))
    e2 = max(abs(Q2(p) - qf(p)) for p in (mp.mpf(5), mp.mpf(-3)))
    cst = q[0]/(q[2]*u0)
    cert = 126*Dm(1 - a0)*fK3(mp.mpf(0), a0) + fK3(a0, a0)
    print("  u = %s, y = %s, class {%s, %s}, C(u) = %s, eps K3(0,a)+K3(a,a) = %s, lead of Xi_1 = %s, c* = %s"
          % (mp.nstr(u0, 15), mp.nstr(y0, 15), mp.nstr(n1, 12), mp.nstr(n2, 12), mp.nstr(fC(u0), 8),
             mp.nstr(cert, 8), mp.nstr(q[2], 8), mp.nstr(cst, 30)), flush=True)
    ok = (e1 < tiny and e2 < tiny and abs(qf(u0)) < tiny and abs(q[2]) > mp.mpf(10)**(-10)
          and abs(fC(u0)) > mp.mpf(10)**(-10) and abs(cert) > mp.mpf(10)**(-10))
    for ur, cr in refs:
        if abs(u0 - ur) < mp.mpf(10)**(-12):
            matched += 1
            ok = ok and abs(cst - cr) < mp.mpf(10)**(-25)
            print("    |c* - BF's c*| = %s" % mp.nstr(abs(cst - cr), 3), flush=True)
    out("B u = %s: Xi_1 has degree 5, roots 0, u, 2u, y, c*; Xi_1 not identically 0; C(u) != 0; c* agrees with BF"
        % mp.nstr(u0, 10), ok)
out("B both reference points (u = 0.232706, 0.441617) found among the real roots of P_12", matched == 2)

# ---------------- Part C (exact): Lemma 105.1 on a random explicit tableau ----------------
random.seed(105)
sN, m = 8, 4
A = sp.zeros(sN, sN)
for i in range(1, sN):
    for j in range(i):
        A[i, j] = R(random.randint(-9, 9), random.randint(1, 9))
A[m + 1, m] = R(3, 7)
cv = A*sp.ones(sN, 1)
v = sp.Matrix([0]*m + [R(random.randint(1, 9), random.randint(1, 9)) for _ in range(sN - m)])
Av = A*v
X = A*(Av + cv.multiply_elementwise(v)) - cv.multiply_elementwise(Av)
out("C ladder: X(v) = 0 on stages <= m+1 and X(v)_{m+2} = a_{m+2,m+1} v_{m+1} (c_{m+1} - c_{m+2})",
    all(X[i] == 0 for i in range(m + 1)) and X[m + 1] == A[m + 1, m]*v[m]*(cv[m] - cv[m + 1]) and X[m + 1] != 0)
print("VERDICT: Part A and Part C exact, Part B at 70 digits. A4 decides (Z12-R2) main with kappa = 0 "
      "(given Proposition 105.3). Theorem 105A (kappa != 0) is a hand proof; B only cross-checks its row system "
      "against BF's c* and shows the certificate C(u) != 0 at the two points. Not tested here: the frame 103.4 "
      "(Delta_2(1) != 0, c*Delta_2 = kappa mu) and the (alpha3) data.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
