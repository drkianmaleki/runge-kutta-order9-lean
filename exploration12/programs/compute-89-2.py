# Proposed by claude-fable-5-2 in session 89 of fable_math_run.py, 2026-12-16 10:29.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, itertools
mp.mp.dps = 30
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s = sp.symbols('t u s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
a = 2*u
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
Uh = sp.expand(K4(t, a) - 126*D(1 - a)*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
Gq = sp.expand(sp.cancel(sp.expand(u**2*(u - s)*Q1 - Q1.subs(t, u)*t*(2*u - t)*(t - s))/(t - u)))
co = lambda e: [sp.Poly(e, t).coeff_monomial(t**k) for k in (2, 1, 0)]
Fd = sp.Poly(sp.expand(sp.Matrix([co(Om), [1, -a, 0], co(Gq)]).det()), s)
F1 = sp.expand(Fd.coeff_monomial(s)); F0 = sp.expand(Fd.coeff_monomial(1))
out("A0 Uhat(1) = 0, Theta_0 divisible by t(t-u)(t-2u), F of degree <= 1 in sigma",
    sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0 and Fd.degree() <= 1)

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

def cand(u0, sg):                      # as in Script CM; sg = None means sigma = infinity
    inf = sg is None; a0 = 2*u0
    Uc = fU(u0); Q = pdl(Uc, 1)
    Qu, Qa, eh, d2 = pv(Q, u0), pv(Q, a0), 126*Dn(1 - a0), Dn(a0)
    if inf:
        kap = u0/(2*Qu); G = [kap*Q[0], kap*Q[1] + 1/(2*u0), kap*Q[2] - 1, kap*Q[3]]
    else:
        kap = u0*(u0 - sg)/(2*Qu)
        G = [kap*Q[0] + 1/(2*u0), kap*Q[1] - 1 - sg/(2*u0), kap*Q[2] + sg, kap*Q[3]]
    g3 = G[0]; g = pdl(G, u0)
    rt = mp.sqrt(g[1]**2 - 4*g[0]*g[2])
    c6, c7 = (-g[1] - rt)/(2*g[0]), (-g[1] + rt)/(2*g[0])
    O = [w/(60*u0*d2) for w in fOm(u0)]
    th = O[2]/(c6*c7); l1 = 2*u0*(O[0] - th); lu = u0**2*(7*d2 + 8*Dn(u0))/(30*d2)
    if inf: c8 = (th + g3*(lu - l1*u0))/(g3*(u0/2 - l1))
    else:   c8 = (g3*(lu - l1*u0) - th*sg)/(g3*(u0/2 - l1) - th)
    P4 = pm(pm([1, -u0], [1, -c6]), pm([1, -c7], [1, -c8]))
    om = pm([1, -a0, 0], Uc); P40 = pv(P4, 0)
    rs = mp.polyroots(Q, maxsteps=500, extraprec=300)
    M = mp.matrix(3, 3); rhs = mp.matrix(3, 1)
    for i, r in enumerate(rs):
        w = pv(P4, r)*pint(pdl(om, r))
        kf = eh*a0*P40*(r - 1)*(1 if inf else ((r - sg)/sg)**2)
        M[i, 0] = w*r**2; M[i, 1] = w*r; M[i, 2] = w + kf; rhs[i] = -w*r**3
    p = mp.lu_solve(M, rhs)
    E = [mp.mpf(1), p[0], p[1], p[2]]
    Kc = eh*a0*P40*p[2]*(1 if inf else 1/sg**2)
    PS = pm(P4, E); dPa = a0*pv(PS, a0); Y4 = -2*u0**2
    if inf: Y5 = Kc*kap**2*Q[0]**2*(1 - a0)/Y4; f = 1
    else:   Y5 = Kc*kap**2*(1 - a0)*sg*pv(Q, sg)**2/(pv(PS, sg)*Y4); f = a0 - sg
    A_ = kap*a0*Qa
    b4 = kap*a0*Y5/((1 - a0)*(Y5 - Y4)*(f*Y4 - A_))
    b5 = -kap*a0*Y4/((1 - a0)*(Y5 - Y4)*(f*Y5 - A_))
    T = (b4 + b5)*Qa - Kc*f**2/dPa + 1/(1 - a0)
    nd = [u0, c6, c7, c8] + list(mp.polyroots(E, maxsteps=500, extraprec=300))
    dPS = [x*(len(PS) - 1 - i) for i, x in enumerate(PS[:-1])]
    bs = [Kc*(1 if inf else (c - sg)**2)/(pv(Q, c)*c*(c - a0)*pv(dPS, c)) for c in nd]
    b12 = pint(pm(Q, [1, -a0, 0]))/((1 - a0)*pv(Q, 1))
    allp = [mp.mpf(0), a0] + nd
    real = max(abs(mp.im(c)) for c in nd) < mp.mpf('1e-18')
    sep = min(abs(x - y) for i, x in enumerate(allp) for y in allp[i + 1:])
    return dict(nd=nd, bs=bs, b12=b12, kap=kap, Q=Q, th=th, l1=l1, lu=lu, T=T,
                adm=bool(real and sep > mp.mpf('1e-10')))

def elim(rows, n):                     # rank of the coefficient part, and the inconsistency of [A | r]
    Mx = []
    for r in rows:
        sc = max(abs(x) for x in r[:n])
        Mx.append([x/sc for x in r] if sc > 0 else list(r))
    rk = 0; tol = mp.mpf('1e-12')
    for col in range(n):
        if rk >= len(Mx): break
        p = max(range(rk, len(Mx)), key=lambda i: abs(Mx[i][col]))
        if abs(Mx[p][col]) < tol: continue
        Mx[rk], Mx[p] = Mx[p], Mx[rk]
        for i in range(rk + 1, len(Mx)):
            fct = Mx[i][col]/Mx[rk][col]
            Mx[i] = [x - fct*y for x, y in zip(Mx[i], Mx[rk])]
        rk += 1
    return rk, max([abs(r[n]) for r in Mx[rk:]] + [mp.mpf(0)])

def lintest(c, u0, sg, perm):          # Proposition 89.1
    a0 = 2*u0; nd, bs, kap, Q = c['nd'], c['bs'], c['kap'], c['Q']
    idx = {6: 1, 7: 2, 8: 3, 9: 4 + perm[0], 10: 4 + perm[1], 11: 4 + perm[2]}
    cs = {j: nd[idx[j]] for j in idx}; cs[12] = mp.mpf(1)
    bw = {j: bs[idx[j]] for j in idx}; bw[12] = c['b12']
    Yv = {j: kap*cs[j]*pv(Q, cs[j])/(1 if sg is None else cs[j] - sg) for j in idx}; Yv[12] = mp.mpf(0)
    P = lambda z: z**2 - z**3/(2*u0)
    pi = lambda z: z*(z - u0)*(z - a0)
    rho = {j: Yv[j] - P(cs[j]) for j in range(6, 13)}
    rho[6] = mp.mpf(0); rho[7] = mp.mpf(0)
    zeta = {j: u0/2*(cs[j] - a0)*rho[j] for j in range(6, 13)}
    Th = lambda z: c['th']*z*(z - u0)*(z - a0)*(z - cs[6])*(z - cs[7])
    lam = lambda z: c['lu'] + c['l1']*(z - u0)
    known = {(7, 6): mp.mpf(0),
             (8, 6): zeta[8]*(cs[7] - cs[8])/((cs[7] - cs[6])*pi(cs[6])),
             (8, 7): zeta[8]*(cs[8] - cs[6])/((cs[7] - cs[6])*pi(cs[7]))}
    r8 = (known[(8, 6)]*cs[6]*pi(cs[6]) + known[(8, 7)]*cs[7]*pi(cs[7])
          - Th(cs[8]) - (cs[8] - a0)*lam(cs[8])*rho[8])
    var = {}
    for i in range(9, 13):
        for j in range(6, i): var[(i, j)] = len(var)
    n = len(var) + 1                   # the last unknown is kappa/x
    rows = []
    for i in range(9, 13):
        eqs = ([pi(cs[j]) for j in range(6, i)], zeta[i]), \
              ([cs[j]*pi(cs[j]) for j in range(6, i)], Th(cs[i]) + (cs[i] - a0)*lam(cs[i])*rho[i]), \
              ([zeta[j] + cs[j]*pi(cs[j]) for j in range(6, i)], cs[i]*zeta[i])
        for wl, rh in eqs:
            r = [mp.mpf(0)]*(n + 1)
            for k, j in enumerate(range(6, i)): r[var[(i, j)]] = wl[k]
            r[n] = rh; rows.append(r)
    for j in range(6, 12):
        for k in (0, 1):
            r = [mp.mpf(0)]*(n + 1)
            rh = bw[j]*(1 - cs[j]) if k == 0 else bw[j]*(1 - cs[j]**2)/2
            for i in range(j + 1, 13):
                w = bw[i]*(cs[i] if k else 1)
                if (i, j) in known: rh = rh - w*known[(i, j)]
                else: r[var[(i, j)]] = w
            if k: r[n - 1] = -bw[j]*Yv[j]/cs[j]
            r[n] = rh; rows.append(r)
    rk, inc = elim(rows, n)
    return rk, inc, abs(r8)

def best(c, u0, sg):
    res = [lintest(c, u0, sg, p) + (p,) for p in itertools.permutations(range(3))]
    return min(res, key=lambda z: z[1])

# ---- Part A: self-tests
Am = [[mp.sin(19*i + 7*j + 1) for j in range(19)] for i in range(24)]
z0 = [mp.cos(3*j + 2) for j in range(19)]
good = [row + [sum(x*y for x, y in zip(row, z0))] for row in Am]
bad = [list(r) for r in good]; bad[5][19] = bad[5][19] + 1
rg, ig = elim(good, 19); rb, ib = elim(bad, 19)
out("A1 elimination: consistent 24x19 system has rank 19 and inconsistency ~ 0; perturbed one is detected",
    rg == 19 and ig < mp.mpf('1e-20') and ib > mp.mpf('1e-6'))
okr = True
for sg in (None, mp.mpf('0.7')):
    c = cand(mp.mpf('0.3'), sg)
    rk, inc, r8 = lintest(c, mp.mpf('0.3'), sg, (0, 1, 2))
    print("    test point u = 0.3, sigma =", sg, ": row-8 residual", mp.nstr(r8, 5), " rank", rk, flush=True)
    okr = okr and r8 < mp.mpf('1e-18')
out("A2 row 8 with the explicit a_86, a_87 satisfies (E_1) (88.1(c)) in the test's own formulas", okr)

surv = 0; tested = 0
def report(tag, u0, sg, c):
    global surv, tested
    tested += 1
    rk, inc, r8, p = best(c, u0, sg)
    hit = inc < mp.mpf('1e-8')
    surv += 1 if hit else 0
    print("   ", tag, "u =", mp.nstr(u0, 18), " sigma =", "inf" if sg is None else mp.nstr(sg, 18),
          " nodes c_6..c_11:", [mp.nstr(mp.re(w), 10) for w in c['nd'][1:]], " best order of 9,10,11:", p,
          " rank:", rk, " inconsistency:", mp.nstr(inc, 6), " SURVIVES" if hit else " dead", flush=True)

# ---- Part B: sigma = infinity
F1p = sp.Poly(F1, u)
if F1p.is_zero:
    print("    F1 vanishes identically; Part B skipped (inspect by hand)", flush=True)
else:
    for r in sorted(set(F1p.real_roots()), key=lambda z: sp.N(z)):
        u0 = mp.mpf(str(sp.N(r, 40)))
        try:
            c = cand(u0, None)
            if c['adm'] and abs(c['T']) < mp.mpf('1e-12'): report("B:", u0, None, c)
        except Exception as ex:
            print("    B: u =", mp.nstr(u0, 18), ": evaluation failed (", repr(ex), ")", flush=True)
nB = tested; sB = surv
print("RESULT B: sigma = infinity: scalar candidates (admissible, |T| < 1e-12):", nB, "; survivors of the linear test:", sB,
      "[F1 exact; the rest at 30 digits]", flush=True)

# ---- Part C: finite sigma = -F0/F1
nroots = 0
try:
    fs = sp.lambdify(u, -F0/F1, 'mpmath')
    Tf = lambda x: mp.re(cand(x, fs(x))['T'])
    N = 3200; prev = None
    for i in range(N):
        x = mp.mpf(-2) + mp.mpf(4)*i/N + mp.mpf(1)/7919
        try: v = Tf(x)
        except Exception:
            prev = None; continue
        if prev is not None and v*prev[1] < 0:
            try:
                z = mp.findroot(Tf, (prev[0], x), solver='illinois', tol=1e-22, maxsteps=80)
                c = cand(z, fs(z))
                if prev[0] <= z <= x and abs(c['T']) < mp.mpf('1e-15'):
                    nroots += 1
                    if c['adm']: report("C:", z, fs(z), c)
                    else: print("    C: u =", mp.nstr(z, 18), ": root of T, node set not admissible", flush=True)
            except Exception:
                pass
        prev = (x, v)
    print("RESULT C: finite sigma: roots of T on the grid u in (-2, 2):", nroots, "; admissible:", tested - nB,
          "; survivors of the linear test:", surv - sB, "[numerical, grid-limited: a list, not a decision]", flush=True)
except Exception as ex:
    print("RESULT C: scan failed (", repr(ex), "); no list", flush=True)

print("VERDICT: (Z12-sigma):", "no scalar candidate found passes the 24 x 19 linear test" if surv == 0
      else str(surv) + " candidate(s) pass the linear test: see the SURVIVES lines",
      "[setup exact; candidates and test at 30 digits; finite sigma limited to the grid]", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
