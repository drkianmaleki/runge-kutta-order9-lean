# Proposed by claude-fable-5-2 in session 121 of fable_math_run.py, 2026-12-17 04:20.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools, sympy as sp, mpmath as mp
mp.mp.dps = 60
u, y, t = sp.symbols('u y t')
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))[0].as_expr()
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("A1 G(u,u) = CD's sextic", sp.expand(G.subs(y, u) - sext) == 0)
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep, okA2 = [], sp.expand(Res) != 0
for fct, m in sp.factor_list(Res)[1]:
    pf = sp.Poly(fct, u)
    excl = sp.rem(Dq, pf).is_zero
    gd = sp.gcd(pf, sp.Poly(sext, u)).degree()
    print("   factor of degree %d (mult %d): divides D(2u): %s; gcd with sextic has degree %d"
          % (pf.degree(), m, excl, gd), flush=True)
    if not excl:
        keep.append(pf); okA2 = okA2 and gd == 0
out("A2 ending (E2), b_1 != 0, exact: gcd(P_12, G(u,u)) = 1 (also 105B's gcd)", okA2 and len(keep) >= 1)
fK = sp.lambdify((u, t), Kt, 'mpmath')
cG = [sp.lambdify(u, cf, 'mpmath') for cf in sp.Poly(G, y).all_coeffs()]
tiny = mp.mpf(10)**(-30); okA3, pts = True, 0
for pf in keep:
    for r in sp.real_roots(pf):
        uu = mp.mpf(str(sp.N(r, 70)))
        cs = [cf(uu) for cf in cG]
        if abs(cs[0]) < tiny:
            print("   u = %s: G(u,.) drops degree (inspect)" % mp.nstr(uu, 12), flush=True)
            okA3 = False; continue
        rts = [mp.re(z) for z in mp.polyroots(cs, maxsteps=500, extraprec=400) if abs(mp.im(z)) < tiny]
        if not any(abs(fK(uu, z)) < tiny for z in rts):
            continue
        pts += 1; dmin = min(abs(z - uu) for z in rts)
        print("   u = %s: real twins of 2u: %s; min |twin - u| = %s"
              % (mp.nstr(uu, 15), [mp.nstr(z, 12) for z in rts], mp.nstr(dmin, 8)), flush=True)
        okA3 = okA3 and dmin > mp.mpf(10)**(-8)
out("A3 ending (E2), b_1 != 0, 60 digits: u is not a twin of 2u (expected 2 points, 0.0760 and 0.0827)",
    okA3 and pts >= 1)
ANY = {'u', '2u', 'lam', 'o'}
def decide(S, f, H):
    P = [i for i in range(5, 10) if i not in S]
    zmax = max([2] + [i for i in [3, 4] + P if i not in H])
    nb = sum(s < f for s in S)
    if nb == 2: return 'dead: two S-stages below f (chain)'
    lab = set(ANY)
    for h in H:
        lab &= ({'u'} if h == 3 else {'2u'} if h in (4, 5) else {'u', '2u'} if h < f
                else {'lam'} if h == f else ANY)
    if nb == 1: lab -= {'2u'}
    if sum(h <= f for h in H) >= 2: lab &= {'2u'}
    if not lab: return 'dead: node of H, or (K2)'
    g = f + 1
    if nb == 1:
        if S[1] == g:                                   # alpha1
            if f in H: return 'dead: c_f is an S-node'
            return '(E)' if zmax <= f + 2 else ('(E2)' if 3 in H else None)
        if not (sum(h <= g for h in H) >= 2 or zmax <= g): return None   # branch (ii) must die
        if g in H and 'lam' not in lab: return 'dead: branch (i) needs zeta = lam'
        if f in H or g in H:
            return '(E)' if (S[1] == g + 1 or zmax <= g + 1) else None
        return '(E2)' if (zmax <= g and 3 in H) else None
    if f == 7: return 'dead: w = 2u, then (K2)' if zmax <= 7 else None      # beta4
    if f != 6: return None
    if S == (8, 9):                                     # beta3
        if 7 in H: return '(E)' if 6 in H else 'dead: zeta = w, or zeta != lam'
        return '(E)' if H == {4, 5} else None
    z = max(P)                                          # beta1, beta2
    if z in H: return '(E2)' if 3 in H else 'dead: zeta = w, or sigma_1 = zeta'
    return '(E)' if H == {4, 5} else None
tally, bad, npat = {}, [], 0
for S in itertools.combinations(range(5, 10), 2):
    P = [i for i in range(5, 10) if i not in S]
    for Hh in itertools.combinations([3, 4] + P, 2):
        for f in [p for p in P if p >= 6]:
            npat += 1
            r = decide(S, f, set(Hh))
            if r is None: bad.append((S, f, Hh))
            else:
                key = r.split(':')[0]; tally[key] = tally.get(key, 0) + 1
print("   patterns: %d; endings: %s; unassigned: %s" % (npat, tally, bad), flush=True)
out("B every pattern (S-positions, low H-stages, f) is assigned to dead, (E) or (E2)", not bad)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame A with |H| = 3): A1, A2 exact; "
      "A3 at 60 digits after exact elimination; B is an exact enumeration that tests only the "
      "coverage of the case tree of Theorem 121A, not its rules. The ending (E) (T_y(n) != 0) is "
      "tested by Script DT, not here. With ALL PASS here and in DT, Corollary 121B holds given "
      "Theorem 121A.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
