# Proposed by claude-fable-5-2 in session 124 of fable_math_run.py, 2026-12-17 04:54.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, lam, w, s, Sg, b9, c9 = sp.symbols('u y t lam w s Sg b9 c9')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
Tl = sp.expand(Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam))
h9 = 1 - c9
d2 = (w - 1)*Sg + b9*h9 - b9*(1 - c9**2)/2
d3 = (w**2 - 1)*Sg + b9*h9 - b9*(1 - c9**3)/3
Ssol = sp.solve(d2, Sg)[0]
out("A1 second node: Delta_2(9) = 0 gives Delta_3(9) = b9 (1-c9)^2 (1+2c9-3w)/6",
    sp.simplify(d3.subs(Sg, Ssol) - b9*h9**2*(1 + 2*c9 - 3*w)/6) == 0)
out("A2 kernel Q(t) = -(1-t)^3 (1+t-2w)/12",
    sp.expand(sp.integrate(sp.expand((s - t)*(s - w)*(s - 1)), (s, t, 1))
              + (1 - t)**3*(1 + t - 2*w)/12) == 0)
CD = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
Guu = sp.Poly(sp.expand(G.subs(y, u)), u)
G32 = sp.Poly(sp.expand(G.subs(y, (3*u - 1)/2)), u)
gA = sp.gcd(Guu, G32)
print("   G(u,u)/CD =", sp.cancel(Guu.as_expr()/CD), "; gcd degree", gA.degree(), flush=True)
out("A3 exact: G(u,u) = CD's sextic and gcd(G(u,u), G(u,(3u-1)/2)) = 1 (last case of 124A)",
    sp.cancel(Guu.as_expr()/CD).is_number and gA.degree() == 0)
out("A4 T_lam(0) = -10u^3/63, T_lam(2u) = -126 D(1-2u) T_lam(0), lead = 8u^4 + 12 D(2u)",
    sp.expand(Tl.subs(t, 0) + 10*u**3/63) == 0 and
    sp.expand(Tl.subs(t, 2*u) + 126*D(1 - 2*u)*Tl.subs(t, 0)) == 0 and
    sp.expand(sp.Poly(Tl, t).LC() - 8*u**4 - 12*D(2*u)) == 0)
r32 = sp.resultant(D(t), D(R(3, 2)*t), t)
out("A5 Res(D(t), D(3t/2)) != 0 (124.3(i) for b_1 = 0): %s" % r32, r32 != 0)
q = lambda z: D(1 - z)
a = sp.Symbol('a')
ddq = sp.cancel((q(y) - q(a))/(y - a))
g0 = sp.gcd(sp.Poly(sp.resultant(ddq, sp.expand(Kt.subs({u: a/2, t: y})), y), a), sp.Poly(q(a), a))
out("B0 exact: no two distinct right-Radau nodes 2u, y with K~(u,y) = 0", g0.degree() == 0)
Kty = sp.expand(Kt.subs(t, y))
Res = sp.resultant(G, Kty, y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
sub1 = [p for p in sp.subresultants(G, Kty, y) if sp.degree(p, y) == 1]
ok1 = len(sub1) == 1
if ok1:
    lc1 = sp.Poly(sp.fraction(sp.together(sp.Poly(sub1[0], y).LC()))[0], u)
    ok1 = all(sp.gcd(pf, lc1).degree() == 0 for pf in keep)
out("B1 exact: on the kept factor, G(u,.) and K~(u,.) share one root only (Step 2, 124B)", ok1)
fK = sp.lambdify((u, t), Kt, 'mpmath')
fT = sp.lambdify((u, t, lam), Tl, 'mpmath')
fD = sp.lambdify(t, D(t), 'mpmath')
fG = sp.lambdify((u, y), G, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); tol = mp.mpf(10)**(-8)
def twins(uu):
    return mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
okK = okT = okH = True; pts = 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        rts = twins(uu)
        if abs(uu) < tiny or any(abs(mp.im(z)) > tiny for z in rts): continue
        rts = [mp.re(z) for z in rts]
        for yy in [z for z in rts if abs(fK(uu, z)) < tiny]:
            tw = [n for n in rts if abs(n - yy) > tiny]
            if len(tw) != 2: continue
            pts += 1
            print("   u = %s, y = %s" % (mp.nstr(uu, 12), mp.nstr(yy, 12)), flush=True)
            for n in tw:
                kv, tv = fK(uu, n), fT(uu, n, yy)
                okK = okK and abs(kv) > tol; okT = okT and abs(tv) > tol
                print("      twin %s: K~ = %s, T_y = %s" % (mp.nstr(n, 9), mp.nstr(kv, 8),
                      mp.nstr(tv, 8)), flush=True)
            hs = [1 - 2*uu, 1 - yy, 1 - tw[0], 1 - tw[1]]
            for i in range(4):
                for j in range(4):
                    if i != j: okH = okH and abs(2*hs[i] - 3*hs[j]) > tol
out("B2 node sets found; K~(u,n) != 0 at the other twins (expected 2.446e-4, -9.848e-4; "
    "-1.4693e-3, -8.5032e-3) and T_y(n) != 0", pts >= 1 and okK and okT)
out("B3 no two interior nodes of a node set have 1-c in ratio 3:2", okH)
okC = True
intg = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
base = t*(1 - t)**3*(t - u)*(t - 2*u)*(t + 1 - 2*u)
fL = sp.lambdify(u, intg(t*base)/intg(base), 'mpmath')
for r in sp.real_roots(sp.Poly(CD, u)):
    uu = mp.mpf(str(sp.N(r, 70)))
    rts = twins(uu)
    oth = [z for z in rts if abs(z - uu) > tiny]
    va = fG(uu, (3*uu - 1)/2)
    print("   CD root u = %s: G(u,(3u-1)/2) = %s; other twins %s" % (mp.nstr(uu, 12),
          mp.nstr(va, 8), [mp.nstr(z, 10) for z in oth]), flush=True)
    lsol = [z + fK(uu, z)/(15*fD(2*uu)*z*(z - 2*uu)) for z in oth]
    vb = [abs(lsol[0] - lsol[1]), abs(fK(uu, lsol[0]))]
    ltm = fL(uu)
    vc = [abs(ltm - lsol[0]), abs(fK(uu, ltm))]
    print("      lam from T_lam(c_8), T_lam(c_9): %s, %s; K~(u,lam) = %s; (TM) lam = %s, K~ = %s"
          % (mp.nstr(lsol[0], 10), mp.nstr(lsol[1], 10), mp.nstr(fK(uu, lsol[0]), 6),
             mp.nstr(ltm, 10), mp.nstr(fK(uu, ltm), 6)), flush=True)
    okC = okC and abs(va) > tol and max(vb) > tol and max(vc) > tol
out("C1 case w = u of 124A fails three independent tests (expected G = 0.237, -9.49)", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B, residual (BR2)): A, B0, B1 "
      "exact; B2, B3, C1 at 60 digits after exact elimination. With ALL PASS, shape {6,7} is "
      "empty (Theorem 124A) and shape {5,6} with c_7 = 2u is empty (Proposition 124B), given the "
      "hand proofs. Not decided here: shape {5,6} with c_7 != 2u; Frame C.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
