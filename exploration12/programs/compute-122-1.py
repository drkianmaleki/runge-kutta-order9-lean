# Proposed by claude-fable-5-2 in session 122 of fable_math_run.py, 2026-12-17 04:33.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools, sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t, s, lam, a = sp.symbols('u y t s lam a')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = s*(s - u)*(s - 2*u)
Z0 = sp.integrate(pi, (s, 0, t)); J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
out("A1 Z_0 = t^2 (t-2u)^2/4", sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
out("A2 J_3 = t^3(3t^2-15ut+20u^2)/60, J_3(2u) = 4u^5/15",
    sp.expand(J3 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
Om60 = sp.expand(60*D(2*u)*J3 - 60*J3.subs(t, 2*u)/(2*u)*t*D(t))      # 60 D(2u) Omega
out("A3 60 D(2u) Omega = -t K(u,t)", sp.expand(Om60 + t*K) == 0)
Tl = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A4 (t-lam) Z_0 - Omega = t (t-2u) T_lam/(60 D(2u))",
    sp.expand(60*D(2*u)*(t - lam)*Z0 - Om60 - t*(t - 2*u)*Tl) == 0)
q = lambda z: D(1 - z)
dd = sp.cancel((q(y) - q(a))/(y - a))
S2 = sp.expand(Kt.subs({u: a/2, t: y}))
g0 = sp.gcd(sp.Poly(sp.resultant(dd, S2, y), a), sp.Poly(q(a), a))
out("B0 ending (E), b_1 = 0, exact: no two distinct right-Radau nodes 2u, y have K~(u,y) = 0",
    g0.degree() == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, m in sp.factor_list(Res)[1] if not sp.rem(Dq, sp.Poly(f, u)).is_zero]
print("   kept factor degrees:", [p.degree() for p in keep], flush=True)
fK = sp.lambdify((u, t), Kt, 'mpmath'); fT = sp.lambdify((u, t, lam), Tl, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); okB, pts = True, 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        rts = [mp.re(z) for z in mp.polyroots([cf(uu) for cf in cG], maxsteps=500, extraprec=400)
               if abs(mp.im(z)) < tiny]
        for yy in [z for z in rts if abs(fK(uu, z)) < tiny]:
            pts += 1
            vals = [fT(uu, n, yy) for n in rts if abs(n - yy) > tiny]
            print("   u = %s, y = %s: T_y(n) = %s" % (mp.nstr(uu, 12), mp.nstr(yy, 12),
                  [mp.nstr(v, 8) for v in vals]), flush=True)
            okB = okB and all(abs(v) > mp.mpf(10)**(-6) for v in vals)
out("B ending (E), b_1 != 0, 60 digits: T_y(n) != 0 (expected +0.0019256, -0.0052105; "
    "-0.0025515, -0.0063191)", okB and pts >= 1)
def classify(hs, lowH, Zp, br):
    P = set(Zp) | set(lowH)
    S = [i for i in range(5, 11) if i not in P]
    t10 = 'Z' if 10 in Zp else ('H' if 10 in lowH else 'S')
    if (hs == 3 and br == 'I') or (br == 'I' and t10 == 'Z'): return t10, []
    opened = []
    for f in [p for p in sorted(P) if 6 <= p <= 9]:
        nb = sum(1 for z in S if z < f)
        if nb >= 2: continue                               # two S-stages at 2u
        if nb == 1 and f + 1 in S and f + 2 in S: continue  # S-run: (E)
        if br == 'II' and t10 == 'S': continue              # principle: 122A(b)
        opened.append((tuple(p for p in sorted(P) if 5 <= p <= 9), f))
    return t10, opened
found, npat = set(), 0
for hs in (2, 3):
    for lowH in itertools.combinations(range(3, 11), hs - 1):
        if 3 in lowH and 4 in lowH: continue
        base = {2} | ({3, 4} - set(lowH))
        pool = [i for i in range(5, 11) if i not in lowH]
        for extra in itertools.combinations(pool, 4 - len(base)):
            for br in ('I', 'II'):
                npat += 1
                t10, op = classify(hs, lowH, base | set(extra), br)
                for PP, f in op: found.add((hs, br, t10, PP, f))
shapes = [((5, 6), 6), ((6, 7), 6), ((6, 8), 6)]
expect = {(2, 'I', 'S', PP, f) for PP, f in shapes} | {(3, 'II', x, PP, f) for PP, f in shapes
                                                       for x in ('Z', 'H')}
print("   patterns: %d; open (|H|, branch, type of stage 10, P in 5..9, f): %s"
      % (npat, sorted(found)), flush=True)
out("C open Frame B patterns are exactly (BR1), (BR2) in the three shapes", found == expect)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B): A and B0 exact; B at 60 "
      "digits after exact elimination; C is an exact enumeration that tests only the coverage of "
      "the case tree of Theorem 122A, not its rules ((E2) for |H| = 3 is Script DU A2/A3). With "
      "ALL PASS, Frame B with w != 1 is empty off (BR1), (BR2), given Theorem 122A and 121A.",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
