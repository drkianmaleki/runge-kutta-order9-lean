# Proposed by claude-fable-5-2 in session 117 of fable_math_run.py, 2026-12-17 03:19.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mpm
mpm.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
u, y, t, s, c6, lam, a, x1, x2, x3 = sp.symbols('u y t s c6 lam a x1 x2 x3')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi3 = t*(t - u)*(t - 2*u)
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
D2 = D(2*u)
K = sp.expand(8*u**4*D(t) - D2*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
out("I1 Z_0' = pi, J_3' = Z_0, (t - 2u) divides K(u,t)",
    sp.expand(sp.diff(Z0, t) - pi3) == 0 and sp.expand(sp.diff(J3, t) - Z0) == 0 and Kr.is_zero)
Om60 = sp.expand(60*D2*J3 - 60*sp.cancel(J3.subs(t, 2*u)/(2*u))*t*D(t))
out("I2 Omega = J_3 - j_3(2u) t D = -t K(u,t)/(60 D(2u))", sp.expand(Om60 + t*K) == 0)
out("I3 (t-lam) Z_0 - Omega = t (t-2u) T_lam(t)/(60 D(2u))",
    sp.expand(60*D2*(t - lam)*Z0 - Om60 - t*(t - 2*u)*(Kt + 15*D2*t*(t - 2*u)*(t - lam))) == 0)
ps = [t*(t - 2*u)/4, t**2*(t - 2*u)/4, (t - u)*(t - c6), t*(t - u)*(t - c6)]
M = sp.Matrix([[sp.Poly(sp.expand(p), t).coeff_monomial(t**k) for k in range(4)] for p in ps])
rat = sp.cancel(M.det()/(u**2*c6*(c6 - 2*u)))
print("   det/(u^2 c6 (c6-2u)) =", rat, flush=True)
out("I4 Z_0, tZ_0, (t-c6)pi, t(t-c6)pi span t(t-2u)P_3 exactly when c6 is not 0 or 2u",
    rat.is_number and rat != 0)
xs = [x1, x2, x3]
def dd(f):
    return sum(f.subs(t, xs[k])/sp.prod([xs[k] - xs[j] for j in range(3) if j != k]) for k in range(3))
r1 = sp.cancel(dd((t - c6)*(t - u)/(t - 2*u))*sp.prod([xk - 2*u for xk in xs])/(u*(2*u - c6)))
r2 = sp.cancel(dd(t*(t - 2*u)/(4*(t - u)))*sp.prod([xk - u for xk in xs])/u**2)
print("   normalised divided differences:", r1, r2, flush=True)
out("I5 dd[(t-c6)(t-u)/(t-2u)] = u(2u-c6)/prod(x_k-2u) and dd[Z_0/pi] = -u^2/(4 prod(x_k-u))",
    r1 == 1 and r2 == -R(1, 4))
q = sp.expand(D(1 - y)); qa = sp.expand(D(1 - a))
dq = sp.expand(sp.cancel((q - qa)/(y - a)))
Ka = sp.expand(Kt.subs({u: a/2, t: y}, simultaneous=True))
re1 = sp.numer(sp.together(sp.resultant(dq, Ka, y)))
g1 = sp.gcd(sp.Poly(re1, a), sp.Poly(126*qa, a))
out("E1 exact: no two distinct right-Radau nodes 2u, y (D(1-2u) = D(1-y) = 0) satisfy K~(u,y) = 0",
    g1.degree() == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
K3 = sp.cancel(79380*(D(s)*D(1 - t) - D(1 - s)*D(t))/(s - t))
rg = sp.cancel(K3.subs({s: y, t: 2*u}, simultaneous=True)/G)
print("   K_3(y,2u)/G =", rg, flush=True)
out("E2 the twin equation K_3(y,2u) = 0 is G(u,y) = 0", rg.is_number and rg != 0)
fl = sp.factor_list(sp.numer(sp.together(sp.resultant(G, sp.expand(Kt.subs(t, y)), y))))
D2n = sp.Poly(126*D2, u); cands = []
for f, m in fl[1]:
    fp = sp.Poly(f, u)
    excl = D2n.rem(fp).is_zero or (fp.degree() == 1 and fp.eval(0) == 0)
    print("   factor of degree %d, multiplicity %d%s" % (fp.degree(), m,
          " (D(2u) = 0 or u = 0: excluded)" if excl else ""), flush=True)
    if not excl: cands.append(fp)
out("E3 Res_y(G, K~) has exactly one non-excluded factor, of degree 12 (P_12)",
    len(cands) == 1 and cands[0].degree() == 12)
Gc = [sp.lambdify(u, sp.Poly(G, y).coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Kf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(u, D2, 'mpmath')
tiny = mpm.mpf(10)**(-40); nconf = 0; okC = okT = okN = True
ns = lambda z: mpm.nstr(z, 12)
for fp in cands:
    for r in sp.real_roots(fp):
        u0 = mpm.mpf(str(sp.N(r, 68)))
        ys = mpm.polyroots([g(u0) for g in Gc], maxsteps=2000, extraprec=600)
        ys = sorted(ys, key=lambda z: abs(Kf(u0, z)))
        okC = okC and abs(Kf(u0, ys[0])) < tiny and abs(Kf(u0, ys[1])) > mpm.mpf(10)**(-20)
        print(" u = %s: common root y = %s, |K~| at the three roots of G: %s" % (ns(u0), ns(ys[0]),
              [mpm.nstr(abs(Kf(u0, z)), 5) for z in ys]), flush=True)
        if any(abs(mpm.im(z)) > tiny for z in ys):
            print("   a twin is not real: no real configuration at this root", flush=True); continue
        y0 = mpm.re(ys[0]); n1, n2 = sorted(mpm.re(z) for z in ys[1:]); nconf += 1
        T = lambda n: Kf(u0, n) + 15*Df(u0)*n*(n - 2*u0)*(n - y0)
        L = T(n1)*(n2 - y0)/(n1*(n1 - 2*u0)); Rr = T(n2)*(n1 - y0)/(n2*(n2 - 2*u0))
        print("   twins n1 = %s, n2 = %s, D(2u) = %s" % (ns(n1), ns(n2), ns(Df(u0))), flush=True)
        print("   T_y(n1) = %s, T_y(n2) = %s; (N1) left = %s, right = %s" % (ns(T(n1)), ns(T(n2)),
              ns(L), ns(Rr)), flush=True)
        okT = okT and min(abs(T(n1)), abs(T(n2))) > mpm.mpf(10)**(-12)
        okN = okN and abs(L - Rr) > mpm.mpf(10)**(-12)
out("N0 at each real root of P_12 exactly one root of G(u,.) is a root of K~(u,.) (60 digits)", okC)
out("N1 T_y(n) != 0 at both other twins, at every real configuration (%d found; 60 digits)" % nconf, okT)
out("N2 test (N1) fails at every real configuration (60 digits)", okN)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 5, piece (5-N), pair top 10 or 11): I1-I5 and E1-E3 are "
      "exact; N0-N2 are 60-digit numbers at every real root of P_12. With all PASS: orders P4, P2 and "
      "P1 with g = 9, 10 are empty in every frame of 116.3, and P1 with g = 8 is empty off frame (b0); "
      "E1 covers class weight zero at node 0, N1 and N2 cover the two node sets. Hand values to "
      "compare: T = +0.0019256, -0.0052105 and (N1) 0.02135 vs 0.02298 at u = 0.232706; T = -0.0025515, "
      "-0.0063191 and (N1) 0.00805 vs -0.00988 at u = 0.441617. Not tested: order P3 (proof only), "
      "the frames of 116.3, (W'), the stage orders of 114.2, the residual (5N-r) (P1, g = 8, frame "
      "(b0)), which stays open, and the piece (5-R).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
