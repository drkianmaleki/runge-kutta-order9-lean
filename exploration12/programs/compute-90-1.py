# Proposed by claude-fable-5-2 in session 90 of fable_math_run.py, 2026-12-16 10:40.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 40
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
Q1u = sp.expand(Q1.subs(t, u))
G7 = sp.expand(sp.cancel(sp.expand(u**3*Q1 - Q1u*t**2*(2*u - t))/(t - u)))
co = lambda e: [sp.Poly(e, t).coeff_monomial(t**k) for k in (2, 1, 0)]
F0 = sp.expand(sp.Matrix([co(Om), [1, -a, 0], co(G7)]).det())
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
out("A0 Uhat(1) = 0; Theta_0 = t(t-u)(t-2u)*Omega_0; (t-u) divides u^3*Q1 - Q1(u)*t^2*(2u-t)",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0
    and sp.expand(G7*(t - u) - u**3*Q1 + Q1u*t**2*(2*u - t)) == 0)
out("A1 Q1 orthogonal to t(t-1)(t-a)P_2; int (t-a)(t-1)Q1 = a*eps; int t(t-1)Q1 = a",
    all(sp.expand(I01(Q1*t*(t - 1)*(t - a)*t**k)) == 0 for k in range(3))
    and sp.expand(I01((t - a)*(t - 1)*Q1) - a*eps) == 0 and sp.expand(I01(t*(t - 1)*Q1) - a) == 0)
L4, L5 = sp.legendre(4, 2*t - 1), sp.legendre(5, 2*t - 1)
out("A2 no quintic orthogonal to P_3 vanishes at 0 and 1 (the complement in 90A Step 2 is one-dimensional)",
    L4.subs(t, 0)*L5.subs(t, 1) - L4.subs(t, 1)*L5.subs(t, 0) != 0)

fU = sp.lambdify(u, sp.Poly(Uh, t).all_coeffs(), 'mpmath')
fOm = sp.lambdify(u, co(Om), 'mpmath')
pv = mp.polyval
def pdl(c, r):
    q = [c[0]]
    for x in c[1:]: q.append(x + r*q[-1])
    return q[:-1]
def pm(p, q):
    o = [mp.mpf(0)]*(len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q): o[i + j] = o[i + j] + x*y
    return o
def pint(c):
    n = len(c)
    return sum(x/(n - i) for i, x in enumerate(c))
cl = lambda z: mp.re(z) if abs(mp.im(z)) < mp.mpf('1e-28') else z

def cand(u0):
    a0 = 2*u0; Uc = fU(u0); Q = pdl(Uc, 1)
    Qu, Qa, Qone, Q0 = pv(Q, u0), pv(Q, a0), pv(Q, 1), pv(Q, 0)
    eh, d2 = 126*Dn(1 - a0), Dn(a0)
    kap = u0**2/(2*Qu)
    G = [kap*Q[0] + 1/(2*u0), kap*Q[1] - 1, kap*Q[2], kap*Q[3]]
    g3 = G[0]; g = pdl(G, u0)
    rt = mp.sqrt(g[1]**2 - 4*g[0]*g[2])
    c6, c7 = cl((-g[1] - rt)/(2*g[0])), cl((-g[1] + rt)/(2*g[0]))
    O = [w/(60*u0*d2) for w in fOm(u0)]
    th = O[2]/(c6*c7); l1 = 2*u0*(O[0] - th); lu = u0**2*(7*d2 + 8*Dn(u0))/(30*d2)
    den8 = g3*(u0/2 - l1) - th
    c8 = cl(g3*(lu - l1*u0)/den8)
    P4 = pm(pm([1, -u0], [1, -c6]), pm([1, -c7], [1, -c8]))
    om = pm([1, -a0, 0], Uc)
    rs = mp.polyroots(Q, maxsteps=500, extraprec=400)
    Mx = mp.matrix(3, 3); rhs = mp.matrix(3, 1)
    for i, r in enumerate(rs):
        w = pv(P4, r)*pint(pdl(om, r))
        Mx[i, 0] = w*r; Mx[i, 1] = w; Mx[i, 2] = r*(r - 1); rhs[i] = -w*r**2
    p = mp.lu_solve(Mx, rhs)
    e1, e0, Mm = cl(p[0]), cl(p[1]), cl(p[2])
    PS = pm(P4, [1, e1, e0])
    nd = [u0, c6, c7, c8] + [cl(z) for z in mp.polyroots([1, e1, e0], maxsteps=500, extraprec=400)]
    dPS = [x*(len(PS) - 1 - i) for i, x in enumerate(PS[:-1])]
    bs = [Mm/(pv(Q, c)*(c - a0)*pv(dPS, c)) for c in nd]
    b11 = eh/Q0
    b12 = pint(pm(Q, [1, -a0, 0]))/((1 - a0)*Qone)
    Ba = (1/(a0 - 1) + Mm/pv(PS, a0))/Qa
    Y4 = -2*u0**2; A_ = kap*Qa
    Y5 = Mm*(a0 - 1)*(Y4 - A_)*A_/(Y4*pv(PS, a0) + Mm*(a0 - 1)*(Y4 - A_))
    mom = max(abs(sum(b*c**k for b, c in zip(bs, nd)) + Ba*a0**k + (b11 if k == 0 else 0) + b12
                  - mp.mpf(1)/(k + 1)) for k in range(9))
    allp = [a0] + nd
    real = max(abs(mp.im(c)) for c in nd) < mp.mpf('1e-25')
    sep = min(abs(x - y) for i, x in enumerate(allp) for y in allp[i + 1:])
    wts = bs + [b11, b12, Ba]
    adm = bool(real and sep > mp.mpf('1e-12') and min(abs(c6), abs(c7)) > mp.mpf('1e-12')
               and all(mp.mpf('1e-25') < abs(w) < mp.mpf('1e25') for w in wts))
    dg = min(abs(Qa), abs(Qone), abs(den8), abs(g3),
             min(abs(x - y) for i, x in enumerate(rs) for y in rs[i + 1:]))
    return dict(nd=nd, bs=bs, b11=b11, b12=b12, kap=kap, Q=Q, th=th, l1=l1, lu=lu, Y5=Y5, Y4=Y4,
                mom=mom, adm=adm, degen=bool(dg < mp.mpf('1e-18')), zero=min(abs(c) for c in nd[3:]))

def elim(rows, n):
    Mx = []
    for r in rows:
        sc = max(abs(x) for x in r[:n])
        Mx.append([x/sc for x in r] if sc > 0 else list(r))
    rk = 0; tol = mp.mpf('1e-15')
    for col in range(n):
        if rk >= len(Mx): break
        p = max(range(rk, len(Mx)), key=lambda i: abs(Mx[i][col]))
        if abs(Mx[p][col]) < tol: continue
        Mx[rk], Mx[p] = Mx[p], Mx[rk]
        for i in range(rk + 1, len(Mx)):
            f = Mx[i][col]/Mx[rk][col]
            Mx[i] = [x - f*y for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk, max([abs(r[n]) for r in Mx[rk:]] + [mp.mpf(0)])

def lintest(c, u0, perm):               # Proposition 90.3: 34 equations, 19 unknowns
    a0 = 2*u0; nd, bs, kap, Q = c['nd'], c['bs'], c['kap'], c['Q']
    idx = {6: 1, 7: 2, 8: 3, 9: 4 + perm[0], 10: 4 + perm[1]}
    cs = {j: nd[idx[j]] for j in idx}; cs[11] = mp.mpf(0); cs[12] = mp.mpf(1)
    bw = {j: bs[idx[j]] for j in idx}; bw[11] = c['b11']; bw[12] = c['b12']
    Yv = {j: kap*pv(Q, cs[j]) for j in idx}; Yv[11] = mp.mpf(0); Yv[12] = mp.mpf(0)
    P = lambda z: z**2 - z**3/(2*u0)
    pi = lambda z: z*(z - u0)*(z - a0)
    rho = {j: Yv[j] - P(cs[j]) for j in range(6, 13)}; rho[6] = mp.mpf(0); rho[7] = mp.mpf(0)
    zeta = {j: u0/2*(cs[j] - a0)*rho[j] for j in range(6, 13)}
    Th = lambda z: c['th']*z*(z - u0)*(z - a0)*(z - cs[6])*(z - cs[7])
    lam = lambda z: c['lu'] + c['l1']*(z - u0)
    known = {(7, 6): mp.mpf(0),
             (8, 6): zeta[8]*(cs[7] - cs[8])/((cs[7] - cs[6])*pi(cs[6])),
             (8, 7): zeta[8]*(cs[8] - cs[6])/((cs[7] - cs[6])*pi(cs[7]))}
    r8 = abs(known[(8, 6)]*cs[6]*pi(cs[6]) + known[(8, 7)]*cs[7]*pi(cs[7])
             - Th(cs[8]) - (cs[8] - a0)*lam(cs[8])*rho[8])
    var = {}
    for i in (9, 10, 12):
        for j in range(6, i): var[(i, j)] = len(var)
    iA = len(var); n = iA + 6           # iA: alpha'; iA+1..iA+4: Delta_3, Delta_4 constants; iA+5: omega
    rows = []
    for i in (9, 10, 12):
        js = list(range(6, i))
        for wl, rh in (([pi(cs[j]) for j in js], zeta[i]),
                       ([cs[j]*pi(cs[j]) for j in js], Th(cs[i]) + (cs[i] - a0)*lam(cs[i])*rho[i]),
                       ([zeta[j] + cs[j]*pi(cs[j]) for j in js], cs[i]*zeta[i])):
            r = [mp.mpf(0)]*(n + 1)
            for k, j in enumerate(js): r[var[(i, j)]] = wl[k]
            r[n] = rh; rows.append(r)
    def col(j, wf, rhs, extra=()):
        r = [mp.mpf(0)]*(n + 1); r[n] = rhs
        for i in range(j + 1, 13):
            w = wf(i)
            if (i, j) in known: r[n] = r[n] - w*known[(i, j)]
            elif i == 11: r[iA] = r[iA] + w*bw[j]*Yv[j]
            else: r[var[(i, j)]] = r[var[(i, j)]] + w
        for k, val in extra: r[k] = r[k] + val
        rows.append(r)
    for j in range(6, 12): col(j, lambda i: bw[i], bw[j]*(1 - cs[j]))
    for j in range(6, 11):
        mj = bw[j]*Yv[j]
        col(j, lambda i: bw[i]*cs[i], bw[j]*(1 - cs[j]**2)/2)
        col(j, lambda i: bw[i]*cs[i]**2, bw[j]*(1 - cs[j]**3)/3, ((iA + 1, -mj), (iA + 2, -mj*cs[j])))
        col(j, lambda i: bw[i]*cs[i]**3, bw[j]*(1 - cs[j]**4)/4, ((iA + 3, -mj), (iA + 4, -mj*cs[j])))
    for j in range(6, 10):
        col(j, lambda i: bw[i]*Yv[i], mp.mpf(0), ((iA + 5, -(cs[j] - cs[10])*bw[j]*Yv[j]),))
    rk, inc = elim(rows, n)
    return rk, inc, r8, len(rows), n

# ---- Part A (numerical self-tests)
Am = [[mp.sin(19*i + 7*j + 1) for j in range(19)] for i in range(34)]
z0 = [mp.cos(3*j + 2) for j in range(19)]
good = [row + [sum(x*y for x, y in zip(row, z0))] for row in Am]
bad = [list(r) for r in good]; bad[5][19] = bad[5][19] + 1
rg, ig = elim(good, 19); rb, ib = elim(bad, 19)
out("A3 elimination: consistent 34x19 system has rank 19, inconsistency ~ 0; a perturbed one is detected",
    rg == 19 and ig < mp.mpf('1e-25') and ib > mp.mpf('1e-6'))
ct = cand(mp.mpf('0.3'))
rk, inc, r8, nr, nn = lintest(ct, mp.mpf('0.3'), (0, 1))
print("    test point u = 0.3: moment residual", mp.nstr(ct['mom'], 5), " row-8 residual", mp.nstr(r8, 5),
      " system", nr, "x", nn, flush=True)
out("A4 at u = 0.3 the constructed weights give a rule exact to degree 8 (Lemma 90.2)", ct['mom'] < mp.mpf('1e-25'))
out("A5 row 8 with the explicit a_86, a_87 satisfies (E_1); the system is 34 x 19",
    r8 < mp.mpf('1e-25') and nr == 34 and nn == 19)

# ---- Part B
surv = und = tested = 0
F0p = sp.Poly(F0, u)
if F0p.is_zero:
    und = 1
    print("    F_0 vanishes identically: no scalar equation (inspect by hand)", flush=True)
else:
    print("    F_0: degree", F0p.degree(), " factors:", sp.factor(F0), flush=True)
    roots = []
    for f, _ in sp.factor_list(F0)[1]:
        fp = sp.Poly(f, u)
        if fp.degree() > 0: roots += fp.real_roots()
    for r in sorted(set(roots), key=lambda z: sp.N(z)):
        u0 = mp.mpf(str(sp.N(r, 60)))
        if abs(u0) < mp.mpf('1e-30'):
            print("    u = 0: excluded", flush=True); continue
        q1u = pv(pdl(fU(u0), 1), u0)
        if min(abs(2*u0 - 1), abs(Dn(2*u0)), abs(Dn(1 - 2*u0)), abs(q1u)) < mp.mpf('1e-25'):
            print("    u =", mp.nstr(u0, 20), ": excluded (2u = 1, D(2u) = 0, D(1-2u) = 0 or Q1(u) = 0)", flush=True)
            continue
        try: c = cand(u0)
        except Exception as ex:
            und += 1
            print("    u =", mp.nstr(u0, 20), ": DEGENERATE, evaluation failed (", repr(ex), ")", flush=True); continue
        if c['degen']:
            und += 1
            print("    u =", mp.nstr(u0, 20), ": DEGENERATE (Q1 root at 2u or 1, multiple root, or row 8 singular)", flush=True)
            continue
        info = [mp.nstr(mp.re(w), 12) for w in c['nd'][1:]]
        if not c['adm']:
            print("    u =", mp.nstr(u0, 20), " nodes c_6..c_10:", info, ": not admissible (complex or repeated node, or zero weight)", flush=True)
            continue
        tested += 1
        res = [lintest(c, u0, p) + (p,) for p in ((0, 1), (1, 0))]
        rk, inc, r8, nr, nn, p = min(res, key=lambda z: z[1])
        hit = inc < mp.mpf('1e-10'); surv += 1 if hit else 0
        print("    u =", mp.nstr(u0, 20), " nodes c_6..c_10:", info, " Y_5 =", mp.nstr(c['Y5'], 12),
              " moment residual:", mp.nstr(c['mom'], 3), " node 0 among stages 8-10:", bool(c['zero'] < mp.mpf('1e-15')),
              " best order of 9,10:", p, " rank:", rk, " inconsistency:", mp.nstr(inc, 6),
              " SURVIVES" if hit else " dead", flush=True)
if surv == 0 and und == 0:
    print("RESULT: (Z12-k0-7) EMPTY (including |G| = 2): admissible roots of F_0 tested:", tested,
          "; none passes the 34 x 19 test [F_0 and its real roots exact; scalars and test at 40 digits]", flush=True)
else:
    print("RESULT: (Z12-k0-7) NOT decided: survivors", surv, "; degenerate or undecided roots", und,
          "[F_0 and its real roots exact; scalars and test at 40 digits]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
