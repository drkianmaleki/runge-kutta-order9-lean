# Proposed by claude-fable-5-2 in session 127 of fable_math_run.py, 2026-12-17 05:31.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools, sympy as sp, mpmath as mp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, s, lam, x = sp.symbols('t u y s lam x')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u)
Z0 = sp.expand(sp.integrate(pi.subs(t, s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
Om = J3 - 2*u**4/(15*D(2*u))*t*D(t)
T = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A1 (t-2u) | K; Omega = J_3 - nu tD = -t(t-2u)K~/(60 D(2u)); J_3(2u) = 4u^5/15",
    Kr.is_zero and sp.cancel(sp.together(Om + t*(t - 2*u)*Kt/(60*D(2*u)))) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
out("A2 (t-lam) Z_0 - Omega = t(t-2u) T_lam/(60 D(2u)); T_lam(lam) = K~(u,lam)",
    sp.cancel(sp.together((t - lam)*Z0 - Om - t*(t - 2*u)*T/(60*D(2*u)))) == 0
    and sp.expand(T.subs(t, lam) - Kt.subs(t, lam)) == 0)
out("A3 X(v3) has interpretation 0; Z_0 = t^2 (t-2u)^2/4",
    sp.expand(sp.integrate((Z0 + t*pi).subs(t, s), (s, 0, t)) - t*Z0) == 0
    and sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
a32, a42, a43 = u**2/(2*x), -2*u**2/x, 4*u
out("A4 rows 3, 4: stage order, d_3 with kappa_3 = x^2 - 2ux/3, A eta = (u-c) eta, alpha_1 = ux/2",
    sp.simplify(a42*x + a43*u - 2*u**2) == 0
    and sp.simplify(a42*x**2 + a43*u**2 - 8*u**3/3 - (x**2 - 2*u*x/3)*a42) == 0
    and sp.simplify(a43*a32 + u*a42) == 0 and sp.simplify(u**3/(4*a32) - u*x/2) == 0)
# ---- Part B: enumeration
L = ['u', '2u', 'lam', 'a', 'b', 'c']
def canon(nd):
    first = []
    for z in nd:
        if z in ('a', 'b', 'c') and z not in first: first.append(z)
    return first == ['a', 'b', 'c'][:len(first)]
nds = [nd for nd in itertools.product(L, repeat=5) if canon(nd)]
def outcome(ty, node, w, Ss, f):
    if f != 6: return 'UNDECIDED'
    wn = {w} | {node[i] for i in Ss}
    n7, t7 = node[7], ty[7]
    if n7 == 'lam':
        if not ('lam' in wn and '2u' in wn): return 'UNDECIDED'
        n8, t8 = node[8], ty[8]
        if n8 in ('lam', '2u') or n8 not in wn: return 'UNDECIDED'
        if t8 == 'S' or any(node[i] == n8 for i in range(3, 8)): return 'E'
        return 'UNDECIDED'
    if t7 == 'S': return 'CONTRA' if n7 != '2u' else 'UNDECIDED'
    return 'CONTRA' if n7 == 'u' else 'UNDECIDED'
sigs, cnt, und = set(), {'CONTRA': 0, 'E': 0, 'UNDECIDED': 0}, []
for tp in sorted(set(itertools.permutations('ZZZHHSS'))):
    ty = dict(zip(range(3, 10), tp)); ty[10] = 'S'
    if ty[3] == 'S' or ty[4] == 'S': continue
    Hs = [i for i in range(3, 10) if ty[i] == 'H']
    Ss = [i for i in range(3, 11) if ty[i] == 'S']
    for nd in nds:
        node = {3: 'u', 4: '2u', 5: '2u'}; node.update(zip(range(6, 11), nd))
        if node[Hs[0]] != node[Hs[1]]: continue
        w = node[Hs[0]]; sn = [node[i] for i in Ss]
        if len(set(sn)) < 3 or w in sn: continue
        fs = [i for i in range(6, 10) if node[i] not in ('u', '2u')]
        if not fs: continue
        f = fs[0]
        if node[f] != 'lam' or ty[f] == 'S': continue
        if any(node[i] == 'u' for i in range(6, f)): continue
        O = [i for i in range(3, 10) if ty[i] == 'Z' and node[i] == node[10]]
        if len(O) < 2: continue
        sigs.add((f, ''.join(ty[i] for i in range(3, 7)), w, node[10]))
        o = outcome(ty, node, w, Ss, f); cnt[o] += 1
        if o == 'UNDECIDED': und.append((tp, nd))
expected = {(6, 'ZZZH', 'lam', '2u'), (6, 'HZZZ', 'u', '2u'), (6, 'ZHHZ', '2u', 'u'),
            (6, 'ZZSH', 'lam', 'u'), (6, 'ZHHZ', '2u', 'lam'), (6, 'HZSZ', 'u', 'lam')}
print("   configurations found:", sorted(sigs), flush=True)
print("   outcomes:", cnt, "; first undecided:", und[:5], flush=True)
out("B1 the surviving patterns are exactly the six configurations of Lemma 127.3 (all f = 6)",
    sigs == expected)
out("B2 every surviving pattern ends in a contradiction or in (E)",
    cnt['UNDECIDED'] == 0 and cnt['E'] > 0)
# ---- Part C: ending (E)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
quart = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5
res = sp.resultant(G, Kt.subs(t, y), y)
fl = sp.factor_list(res)[1]
print("   Res_y(G, K~): factor degrees", [(sp.degree(fc, u), m) for fc, m in fl], flush=True)
out("C0 126 D(2u) = quartic, and the eliminant is not identically zero",
    sp.expand(126*D(2*u) - quart) == 0 and res != 0)
mp.mp.dps = 60
Gp = sp.Poly(G, y); Ktf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(t, D(t), 'mpmath')
pairs, minT, us = 0, None, []
for fc, m in fl:
    if sp.degree(fc, u) < 1 or sp.rem(quart, fc, u) == 0: continue
    for r in sp.Poly(fc, u).real_roots():
        ur = mp.mpf(str(sp.N(r, 70)))
        ys = mp.polyroots([mp.mpf(str(sp.N(cf.subs(u, r), 70))) for cf in Gp.all_coeffs()],
                          maxsteps=500, extraprec=300)
        for i, yy in enumerate(ys):
            if abs(mp.im(yy)) > mp.mpf(10)**(-40): continue
            yy = mp.re(yy)
            if abs(Ktf(ur, yy)) > mp.mpf(10)**(-30): continue
            pairs += 1; us.append(ur)
            for j, n in enumerate(ys):
                if j == i: continue
                Tv = Ktf(ur, n) + 15*Df(2*ur)*n*(n - 2*ur)*(n - yy)
                print("   u = %s, y = %s, n = %s : T_y(n) = %s" % (mp.nstr(ur, 12),
                      mp.nstr(yy, 12), mp.nstr(n, 12), mp.nstr(Tv, 8)), flush=True)
                minT = abs(Tv) if minT is None else min(minT, abs(Tv))
known = all(any(abs(v - mp.mpf(k)) < mp.mpf(10)**(-10) for v in us)
            for k in ('0.232705638291241', '0.441617116131536'))
out("C1 (60 digits) both known node sets appear among the real common points of G and K~", known)
out("C2 (60 digits) T_y(n) != 0 at every other twin n, at every real common point "
    "(expected +0.0019256, -0.0052105; -0.0025515, -0.0063191)",
    pairs >= 2 and minT is not None and minT > mp.mpf(10)**(-6))
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1, Frame B, branch (B-II), |H| = 3, "
      "10 in S): Part A exact; Part B a mechanical enumeration of the combinatorial rules of "
      "Lemmas 127.1-127.3 and of rules (i)-(iii) of Theorem 127A (it checks the case tree, not "
      "the lemmas); Part C exact elimination, then 60-digit numbers. With ALL PASS the sub-case "
      "is empty for b_1 != 0 on numbers (C2); for b_1 = 0 it rests on the exact gcd of "
      "Appendix 4 section 6, not recomputed here.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
