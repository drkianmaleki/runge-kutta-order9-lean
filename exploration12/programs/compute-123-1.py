# Proposed by claude-fable-5-2 in session 123 of fable_math_run.py, 2026-12-17 04:42.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, lam, a, w, c9, c10 = sp.symbols('u y t lam a w c9 c10')
n1, n2, n3, k0, k1, k2, k3 = sp.symbols('n1 n2 n3 k0 k1 k2 k3')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
C = lambda z: 168*z**3 - 112*z**2 + 21*z - 1
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = lambda z: z**2*(z - 2*u)**2/4
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
out("A1 K~(u,0) = -10u^3/63, K~(u,2u) = 20u^3 D(1-2u)",
    sp.expand(Kt.subs(t, 0) + 10*u**3/63) == 0
    and sp.expand(Kt.subs(t, 2*u) - 20*u**3*D(1 - 2*u)) == 0)
ps = [t*(t - 2*u), t**2*(t - 2*u), (t - u)*(t - lam), t*(t - u)*(t - lam)]
M4 = sp.Matrix([[sp.Poly(p, t).coeff_monomial(t**j) for j in range(4)] for p in ps])
ratio = sp.cancel(M4.det()/(u**2*lam*(lam - 2*u)))
out("A2 t(t-2u)P_1 + (t-u)(t-lam)P_1 = P_3: det = const u^2 lam (lam-2u), const = %s" % ratio,
    ratio.is_number and ratio != 0)
N = lambda z: k0 + k1*z + k2*z**2 + k3*z**3
Pi = lambda z: (z - n1)*(z - n2)*(z - n3)
dPi = {n1: (n1 - n2)*(n1 - n3), n2: (n2 - n1)*(n2 - n3), n3: (n3 - n1)*(n3 - n2)}
lhs = sum(N(n)/(n*(n - 2*u)*dPi[n]) for n in (n1, n2, n3))
out("A3 residues: sum N(n_i)/(n_i(n_i-2u)Pi'(n_i)) = (N(0)/Pi(0) - N(2u)/Pi(2u))/(2u)",
    sp.cancel(lhs - (N(0)/Pi(0) - N(2*u)/Pi(2*u))/(2*u)) == 0)
dd = sum(Z0(n)/(pi(n)*dPi[n]) for n in (n1, n2, n3))
out("A4 second divided difference of Z_0/pi = -u^2/(4 prod(n_i-u))",
    sp.cancel(dd + u**2/(4*(n1 - u)*(n2 - u)*(n3 - u))) == 0)
phi2 = (t - c10)*(t - 1)
out("A5 integrals of Lemma 123.1",
    sp.expand(sp.integrate(phi2, (t, c10, 1)) + (1 - c10)**3/6) == 0 and
    sp.expand(sp.integrate(phi2, (t, c9, 1)) + (1 - c9)**2*(3*(1 - c10) - 2*(1 - c9))/6) == 0)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = lambda p, q: sp.expand((sp.Matrix([[p**i for i in range(4)]])*Gm
                             * sp.Matrix([q**j for j in range(4)]))[0])
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
out("A6 K_3(y,2u) = 60 G; K_3(1,2u) = 120 C(u); 104.2",
    sp.expand(K3(y, 2*u) - 60*G) == 0 and sp.expand(K3(1, 2*u) - 120*C(u)) == 0 and
    sp.expand(126*D(1 - a)*K3(0, a) + K3(a, a) + 15120*D(a)*C(a/2)) == 0)
P4 = sp.integrate(sp.integrate(sp.expand((t - y)*pi(t)), (t, 0, t)), (t, 0, t))
TM = sp.integrate(sp.expand(t*(1 - t)**3*(t - u)*(t - 2*u)*(t - y)*(t + 1 - 2*w)), (t, 0, 1))
out("A7 int P_4 (t-w)(t-1) = -(1/12) int t(1-t)^3 (t-u)(t-2u)(t-y)(t+1-2w)",
    sp.expand(sp.integrate(sp.expand(P4*(t - w)*(t - 1)), (t, 0, 1)) + TM/12) == 0)
q = lambda z: D(1 - z)
ddq = sp.cancel((q(y) - q(a))/(y - a))
g0 = sp.gcd(sp.Poly(sp.resultant(ddq, sp.expand(Kt.subs({u: a/2, t: y})), y), a), sp.Poly(q(a), a))
out("B0 exact: no two distinct right-Radau nodes 2u, y with K~(u,y) = 0", g0.degree() == 0)
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam), 'mpmath')
fTM = sp.lambdify((u, y, w), TM, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); okT = okR = okM = okQ = True; pts = 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        if abs(uu) < tiny: continue
        rts = [mp.re(z) for z in mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
               if abs(mp.im(z)) < tiny]
        ys = [z for z in rts if abs(fK(uu, z)) < tiny]
        if len(rts) < 3 or not ys:
            print("   u = %s: not admissible (complex twins or no y)" % mp.nstr(uu, 12), flush=True)
            continue
        for yy in ys:
            tw = [n for n in rts if abs(n - yy) > tiny]
            nodes = [mp.mpf(0), 2*uu, yy, tw[0], tw[1], mp.mpf(1)]
            if min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) < tiny:
                print("   u = %s: repeated node, skipped" % mp.nstr(uu, 12), flush=True); continue
            pts += 1
            V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
            for j in range(6):
                rhs[j] = mp.mpf(1)/(j + 1)
                for i in range(6): V[j, i] = nodes[i]**j
            bw = mp.lu_solve(V, rhs)
            dfc = max(abs(sum(bw[i]*nodes[i]**j for i in range(6)) - mp.mpf(1)/(j + 1))
                      for j in (6, 7, 8))
            okQ = okQ and dfc < mp.mpf(10)**(-40)
            g = lambda n: n*(n - 2*uu)*fT(uu, n, yy)
            print("   u = %s, y = %s, twins %s, weights %s, degree-8 defect %s" % (mp.nstr(uu, 12),
                  mp.nstr(yy, 12), [mp.nstr(n, 9) for n in tw], [mp.nstr(bw[i], 6) for i in range(6)],
                  mp.nstr(dfc, 3)), flush=True)
            for n in tw:
                v = fT(uu, n, yy); okT = okT and abs(v) > mp.mpf(10)**(-6)
                print("      T_y(%s) = %s" % (mp.nstr(n, 9), mp.nstr(v, 8)), flush=True)
            for i9, i10 in ((3, 4), (4, 3)):
                h9, h10 = 1 - nodes[i9], 1 - nodes[i10]
                t1 = bw[i9]*h9**2*(3*h10 - 2*h9)*g(nodes[i9]); t2 = bw[i10]*h10**3*g(nodes[i10])
                okR = okR and abs(t1 + t2) > mp.mpf(10)**(-8)
                print("      (R9) c_9 = %s: terms %s, %s, sum %s" % (mp.nstr(nodes[i9], 9),
                      mp.nstr(t1, 5), mp.nstr(t2, 5), mp.nstr(t1 + t2, 5)), flush=True)
            for ww in tw:
                v = fTM(uu, yy, ww); okM = okM and abs(v) > mp.mpf(10)**(-8)
                print("      (TM) w = %s: %s" % (mp.nstr(ww, 9), mp.nstr(v, 6)), flush=True)
out("B1 node sets found, each a six-node rule exact to degree 8", pts >= 1 and okQ)
out("B2 ending (E): T_y(n) != 0 (expected +0.0019256, -0.0052105; -0.0025515, -0.0063191)", okT)
out("B3 (R9) fails in both orders (expected sums 1.47e-5, -4.92e-5; -1.16e-5, 9.61e-5)", okR)
out("B4 (TM) fails (expected -8.35e-4, 2.49e-4; -9.66e-4, 1.17e-4)", okM)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B): A and B0 exact; B1-B4 at "
      "60 digits after an exact elimination. With ALL PASS, residual (BR1) is empty (Theorem 123A) "
      "and residual (BR2) is empty in shape {6,8} (Proposition 123B), given the hand proofs. "
      "Not decided here: (BR2) in shapes {5,6}, {6,7}; Frame C.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
