# Proposed by claude-fable-5-2 in session 106 of fable_math_run.py, 2026-12-17 00:33.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, random
from sympy import Rational as R
mp.mp.dps = 70
t, s, u, y = sp.symbols('t s u y')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
Kp = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
nu = 2*u**4/(15*D(2*u))
pi3 = s*(s - u)*(s - 2*u)
J3 = sp.integrate(sp.expand((t - s)*pi3), (s, 0, t))
J4 = sp.integrate(sp.expand((t - s)*pi3*(s - y)), (s, 0, t))
T3 = sp.integrate(sp.expand((t - s)**2*pi3/2), (s, 0, t))

# ---------------- Part A (exact) ----------------
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
out("A0 G = K3(y,2u)/60 and G(u,u) = sextic",
    Z(K3.subs({t: y, s: 2*u}, simultaneous=True) - 60*G) and Z(G.subs(y, u) - sext))
out("A1 J3(2u) = 4u^5/15 and J3 - nu t D = -t K(u,t)/(60 D(2u))  [106.3]",
    Z(J3.subs(t, 2*u) - R(4, 15)*u**5) and Z(J3 - nu*t*D(t) + t*Kp.subs(y, t)/(60*D(2*u))))
out("A2 J4(2u) = -4u^5 y/15 and triple integral of pi = t^4 (t^2 - 6ut + 10u^2)/120  [106A]",
    Z(J4.subs(t, 2*u) + R(4, 15)*u**5*y) and Z(T3 - t**4*(t**2 - 6*u*t + 10*u**2)/120))
random.seed(106)
sN, m = 9, 3
A = sp.zeros(sN, sN)
for i in range(1, sN):
    for j in range(i):
        A[i, j] = R(random.randint(-9, 9), random.randint(1, 9))
v = sp.Matrix([0]*m + [R(random.randint(1, 9), random.randint(1, 9)) for _ in range(sN - m)])
A2v = A*A*v; A3v = A*A2v
out("A3 shift: A^2 v = 0 on stages <= m+2 and A^3 v = 0 on stages <= m+3  [106.2]",
    all(A2v[i] == 0 for i in range(m + 2)) and all(A3v[i] == 0 for i in range(m + 3)))
qq, rr = sp.div(sp.Poly(Kp, y), sp.Poly(y - 2*u, y))
fl = sp.factor_list(sp.resultant(G, qq.as_expr(), y), u)
P12s = [f for f, mm in fl[1] if sp.Poly(f, u).degree() == 12]
out("A4 Res_y(G, K~) has exactly one factor of degree 12", rr.is_zero and len(P12s) == 1)

# ---------------- Part B (70 digits) ----------------
def Dm(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
fJ4 = sp.lambdify((u, y, t), J4, 'mpmath'); fT3 = sp.lambdify((u, t), T3, 'mpmath')
Gy = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
def krel(u0, z):
    p1 = 8*u0**4*Dm(z); p2 = Dm(2*u0)*z**2*(3*z**2 - 15*u0*z + 20*u0**2)
    return abs(p1 - p2)/(abs(p1) + abs(p2))
def omega(Jf, u0, y0, z):
    a0 = 2*u0
    nA = -Jf(a0)/(a0*Dm(a0)); nB = -Jf(y0)/(y0*Dm(y0))
    p1 = Jf(z); p2 = (nA + (nB - nA)*(z - a0)/(y0 - a0))*z*Dm(z)
    return abs(p1 + p2)/(abs(p1) + abs(p2))
hand = [(mp.mpf('0.232705638291241'), [-0.26602, -0.06913, 0.16124, 0.63153], [5.5596, 4.1477, -0.6808, -11.889]),
        (mp.mpf('0.441617116131536'), [0.54914, 0.32443, -0.06922, -0.44286], [-81.079, -19.466, 0.8477, 64.919])]
tiny = mp.mpf(10)**(-40); thr = mp.mpf(10)**(-12)
found = 0; nadm = 0; bad7 = 0; bad89 = 0
for r in (sp.Poly(P12s[0], u).real_roots() if len(P12s) == 1 else []):
    u0 = mp.mpf(str(sp.N(r, 80))); a0 = 2*u0
    ys = mp.polyroots([f(u0) for f in Gy], maxsteps=2000, extraprec=800)
    for i in range(3):
        if abs(mp.im(ys[i])) > tiny or krel(u0, mp.re(ys[i])) > tiny:
            continue
        y0 = mp.re(ys[i]); oth = [ys[k] for k in range(3) if k != i]
        if (max(abs(mp.im(z)) for z in oth) > tiny or min(abs(y0), abs(y0 - u0), abs(y0 - a0), abs(Dm(a0)),
                abs(Dm(y0)), abs(oth[0] - oth[1]), abs(oth[0] - y0), abs(oth[1] - y0)) < tiny):
            print("  u = %s, y = %s: class not real or nodes not distinct (not admissible)"
                  % (mp.nstr(u0, 15), mp.nstr(y0, 15)), flush=True)
            continue
        nadm += 1
        ns = sorted([mp.re(z) for z in oth])
        J4f = lambda z: fJ4(u0, y0, z)
        T3f = lambda z: fT3(u0, z)
        nodes = [mp.mpf(0), a0, y0] + ns + [mp.mpf(1)]
        V = mp.matrix(6, 6); rh = mp.matrix(6, 1)
        for k in range(6):
            rh[k] = mp.mpf(1)/(k + 1)
            for q in range(6):
                V[k, q] = nodes[q]**k
        b = mp.lu_solve(V, rh)
        dfc = max(abs(sum(b[q]*nodes[q]**k for q in range(6)) - mp.mpf(1)/(k + 1)) for k in range(6, 9))
        pts = [a0, y0] + ns
        j4 = [J4f(z)/(z*Dm(z)) for z in pts]; m3 = [120*T3f(z)/(z*Dm(z)) for z in pts]
        r7 = [omega(J4f, u0, y0, z) for z in ns]; r89 = [omega(T3f, u0, y0, z) for z in ns]
        print("  u = %s, y = %s, class {%s, %s}; degree-8 defect of the six-node rule %s"
              % (mp.nstr(u0, 15), mp.nstr(y0, 15), mp.nstr(ns[0], 12), mp.nstr(ns[1], 12), mp.nstr(dfc, 3)), flush=True)
        print("    weights:", [mp.nstr(b[q], 8) for q in range(6)], flush=True)
        print("    j_4 at 2u, y, n1, n2:", [mp.nstr(z, 8) for z in j4], flush=True)
        print("    120 j_3 at 2u, y, n1, n2:", [mp.nstr(z, 8) for z in m3], flush=True)
        print("    relative |Omega_4(v_3)| (w_2 = 7):", [mp.nstr(z, 5) for z in r7],
              " relative |Omega^(3)(v_3)| (w_2 = 8, w_3 = 9):", [mp.nstr(z, 5) for z in r89], flush=True)
        out("B rule at u = %s is exact to degree 8" % mp.nstr(u0, 10), dfc < tiny)
        bad7 += sum(1 for z in r7 if z < thr); bad89 += sum(1 for z in r89 if z < thr)
        for ur, h4, h3 in hand:
            if abs(u0 - ur) < mp.mpf(10)**(-12):
                found += 1
                okh = all(abs(j4[k] - h4[k]) < 1e-3*(1 + abs(h4[k])) and abs(m3[k] - h3[k]) < 1e-3*(1 + abs(h3[k]))
                          for k in range(4))
                out("B hand values of session 106 reproduced at u = %s" % mp.nstr(u0, 10), okh)
print("  admissible real points of P_12 (real class, distinct nodes):", nadm, flush=True)
out("B both reference points (u = 0.232706, 0.441617) found", found == 2)
out("B7 (6-S), b_1 != 0, w_2 = 7: Omega_4(v_3) != 0 at every admissible point, both v_3: EMPTY (70 digits)",
    nadm > 0 and bad7 == 0)
out("B89 (6-S), b_1 != 0, w_2 = 8, w_3 = 9: Omega^(3)(v_3) != 0 at every admissible point, both v_3: EMPTY (70 digits)",
    nadm > 0 and bad89 == 0)

# ---------------- Part C (70 digits): cross-check of DE A4 ----------------
nk = 0; badk = 0
for r in sp.Poly(sext, u).real_roots():
    u0 = mp.mpf(str(sp.N(r, 80))); nk += 1
    ys = mp.polyroots([f(u0) for f in Gy], maxsteps=2000, extraprec=800)
    near = [z for z in ys if abs(z - u0) < tiny]; rest = [z for z in ys if abs(z - u0) >= tiny]
    vals = [krel(u0, z) for z in rest]
    print("  sextic root u = %s: other twins of 2u: %s; relative |K(u,y)|: %s"
          % (mp.nstr(u0, 15), [mp.nstr(z, 12) for z in rest], [mp.nstr(z, 5) for z in vals]), flush=True)
    if len(near) != 1 or min(vals) < thr:
        badk += 1
out("C (Z12-R2) main, kappa = 0: K(u,y) != 0 at both real roots of the sextic, for every twin y (70 digits)",
    nk == 2 and badk == 0)
print("VERDICT: Part A exact; Parts B and C at 70 digits. B7 and B89 decide (6-S) with b_1 != 0 for w_2 = 7 "
      "(w_3 = 8, 9, 10) and for w_2 = 8 with w_3 = 9, given Theorem 106A and the level-set rule (102A, 103). "
      "C is a numerical cross-check of DE A4, not an exact certificate. Not tested here: the frame 99.1, "
      "the order list 100.2, the D_6 basis used for w_3 = 10.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
