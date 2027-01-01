# Proposed by claude-fable-5-2 in session 125 of fable_math_run.py, 2026-12-17 05:04.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, lam, s, a = sp.symbols('u y t lam s a')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.expand(sp.fraction(sp.together(e))[0]) == 0
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
Tl = sp.expand(Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam))
Z0 = sp.integrate(sp.expand(s*(s - u)*(s - 2*u)), (s, 0, t))
J3 = sp.integrate(sp.expand(Z0.subs(t, s)), (s, 0, t))
Om = J3 - 2*u**4/(15*D(2*u))*t*D(t)
out("A1 Z_0, J_3(2u) = 4u^5/15, Omega = -tK/(60D(2u)), (t-lam)Z_0 - Omega = t(t-2u)T_lam/(60D(2u))",
    zero(Z0 - t**2*(t - 2*u)**2/4) and zero(J3.subs(t, 2*u) - 4*u**5/15)
    and zero(Om + t*K/(60*D(2*u)))
    and zero((t - lam)*Z0 - Om - t*(t - 2*u)*Tl/(60*D(2*u))))
out("A2 T_lam(0) = -10u^3/63 and T_lam(2u) = -126 D(1-2u) T_lam(0)",
    sp.expand(Tl.subs(t, 0) + 10*u**3/63) == 0 and
    sp.expand(Tl.subs(t, 2*u) + 126*D(1 - 2*u)*Tl.subs(t, 0)) == 0)
def K3(p, q_):
    return sp.cancel(79380*(D(p)*D(1 - q_) - D(1 - p)*D(q_))/(p - q_))
out("A3 K_3(y,2u) = 60 G(u,y)", zero(K3(y, 2*u) - 60*G))
lhs = K3(2*u, u) + 126*D(1 - 2*u)*K3(sp.Integer(0), u)
out("A4 K_3(2u,u) + 126 D(1-2u) K_3(0,u) = (79380/u) D(1-u) (D(2u) - 5D(1-2u)), "
    "and D(2u) - 5D(1-2u) = (4u/21) G(u,0)",
    zero(lhs - 79380*D(1 - u)*(D(2*u) - 5*D(1 - 2*u))/u) and
    zero(D(2*u) - 5*D(1 - 2*u) - R(4, 21)*u*G.subs(y, 0)))
G0 = sp.Poly(sp.expand(G.subs(y, 0)), u)
Gh = sp.Poly(sp.fraction(sp.together(G.subs({u: u/2, y: (3*u - 1)/2}, simultaneous=True)))[0], u)
g5 = sp.gcd(G0, Gh)
print("   G(u,0) =", G0.as_expr(), "; deg G(u/2,(3u-1)/2) =", Gh.degree(),
      "; gcd degree", g5.degree(), flush=True)
out("A5 exact: gcd(G(u,0), G(u/2,(3u-1)/2)) = 1 (125A, case w = u, b_1 != 0)", g5.degree() == 0)
r32 = sp.resultant(D(t), D(R(3, 2)*t), t); r11 = sp.resultant(D(t), D(1 - t), t)
out("A6 Res(D(t), D(3t/2)) != 0 and Res(D(t), D(1-t)) != 0", r32 != 0 and r11 != 0)
q = lambda z: D(1 - z)
ddq = sp.cancel((q(y) - q(a))/(y - a))
g0 = sp.gcd(sp.Poly(sp.resultant(ddq, sp.expand(Kt.subs({u: a/2, t: y})), y), a), sp.Poly(q(a), a))
out("B0 exact: no two distinct right-Radau nodes 2u, y with K~(u,y) = 0 ((E), (E2) for b_1 = 0)",
    g0.degree() == 0)
Kty = sp.expand(Kt.subs(t, y))
Res = sp.resultant(G, Kty, y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
Guu = sp.Poly(sp.expand(G.subs(y, u)), u)
out("B1 exact: gcd(kept factor, G(u,u)) = 1 (ending (E2) for b_1 != 0)",
    len(keep) >= 1 and all(sp.gcd(pf, Guu).degree() == 0 for pf in keep))
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), Tl, 'mpmath')
fD = sp.lambdify(t, D(t), 'mpmath')
phi = lambda z: fD(z)/fD(1 - z)
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
cGh = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(sp.expand(G.subs(u, u/2)), y).all_coeffs()]
tiny = mp.mpf(10)**(-30); tol = mp.mpf(10)**(-8)
okT = True; pts = 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        rts = mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
        if abs(uu) < tiny or any(abs(mp.im(z)) > tiny for z in rts): continue
        rts = [mp.re(z) for z in rts]
        for yy in [z for z in rts if abs(fK(uu, z)) < tiny]:
            tw = [n for n in rts if abs(n - yy) > tiny]
            if len(tw) != 2: continue
            pts += 1
            for n in tw:
                tv = fT(uu, n, yy); okT = okT and abs(tv) > tol
                print("   (E) u = %s, y = %s, twin %s: T_y = %s" % (mp.nstr(uu, 12),
                      mp.nstr(yy, 12), mp.nstr(n, 9), mp.nstr(tv, 8)), flush=True)
out("B2 ending (E) fails at every node set (expected T_y = 0.0019256, -0.0052105, -0.0025515, "
    "-0.0063191)", pts >= 1 and okT)
okC = True; nC = 0
for r in sp.real_roots(G0):
    uu = mp.mpf(str(sp.N(r, 70))); Y = (3*uu - 1)/2; nC += 1
    p1, p2 = phi(uu), phi(Y)
    tw = mp.polyroots([cf(uu) for cf in cGh], maxsteps=500, extraprec=400)
    kv = [abs(fK(uu, z)) for z in tw]
    i0 = kv.index(min(kv)); oth = [tw[i] for i in range(3) if i != i0]
    tv = [abs(fT(uu, z, tw[i0])) for z in oth]
    print("   G(u,0) root u = %s: phi(u) = %s, phi((3u-1)/2) = %s" % (mp.nstr(uu, 12),
          mp.nstr(p1, 8), mp.nstr(p2, 8)), flush=True)
    print("      twins of u: %s; min |K~(u,y)| over twins = %s; |T_y| at the other two: %s, %s"
          % ([mp.nstr(z, 8) for z in tw], mp.nstr(min(kv), 6), mp.nstr(tv[0], 6),
             mp.nstr(tv[1], 6)), flush=True)
    okC = okC and abs(p1 - p2) > tol
out("C1 case w = u, b_1 != 0: (3u-1)/2 is no twin of u at the three roots of G(u,0) "
    "(expected phi pairs (-0.700, 1.867), (-22.8, 2.99), (0.126, 0.038))", nC == 3 and okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B, residual (BR2), shape "
      "{5,6}): A1-A6, B0, B1 exact; B2, C1 at 60 digits after exact elimination. With ALL PASS, "
      "shape {5,6} is empty (Theorem 125A), given the hand proofs and 124B. The K~ and T_y lines "
      "under C1 are extra information, not part of the decision. Not decided here: Frame C; the "
      "|H| = 3 transfer of 122A(b).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
