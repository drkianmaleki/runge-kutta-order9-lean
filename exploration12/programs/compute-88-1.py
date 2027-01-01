# Proposed by claude-fable-5-2 in session 88 of fable_math_run.py, 2026-12-16 10:13.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 50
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
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("A1 Uhat(1) = 0, Q1 = Uhat/(t-1)", sp.expand(Uh.subs(t, 1)) == 0 and sp.expand(Q1*(t - 1) - Uh) == 0)
out("A2 int t*Uhat*t^k = (2u)^(k+1) for k <= 3; int (t-2u)*Uhat = 2u*eps",
    all(sp.expand(sp.integrate(Uh*t**(k + 1), (t, 0, 1)) - a**(k + 1)) == 0 for k in range(4))
    and sp.expand(sp.integrate((t - a)*Uh, (t, 0, 1)) - a*eps) == 0)
D2 = D(a)
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th0 = sp.expand(60*u*D2*G1 + 8*u**5*t*D(t) + (t - a)*(2*u*t**2 - t**3)*(7*u**2*D2 + 8*u**2*D(u)))
Om = sp.expand(sp.cancel(Th0/(t*(t - u)*(t - a))))
out("A3 Theta_0 = t(t-u)(t-2u)*Omega_0, Omega_0 a quadratic in t",
    sp.expand(Om*t*(t - u)*(t - a) - Th0) == 0 and Om.is_polynomial(t, u) and sp.degree(Om, t) <= 2)
Q1u = sp.expand(Q1.subs(t, u))
Gn = sp.expand(u**2*(u - s)*Q1 - Q1u*t*(2*u - t)*(t - s))
Gq = sp.expand(sp.cancel(Gn/(t - u)))
co = lambda e: [sp.Poly(e, t).coeff_monomial(t**k) for k in (2, 1, 0)]
Fd = sp.Poly(sp.expand(sp.Matrix([co(Om), [1, -a, 0], co(Gq)]).det()), s)
out("A4 F(u,sigma) has degree <= 1 in sigma", Fd.degree() <= 1)
F1 = sp.expand(Fd.coeff_monomial(s)); F0 = sp.expand(Fd.coeff_monomial(1))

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

def cand(u0, sg):                      # sg = None means sigma = infinity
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
    resF = O[1] + l1 + th*(c6 + c7)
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
    T1 = (b4*Y4 + b5*Y5)/a0 - Kc*kap*f/dPa
    nd = [u0, c6, c7, c8] + list(mp.polyroots(E, maxsteps=500, extraprec=300))
    dPS = [x*(len(PS) - 1 - i) for i, x in enumerate(PS[:-1])]
    bs = [Kc*(1 if inf else (c - sg)**2)/(pv(Q, c)*c*(c - a0)*pv(dPS, c)) for c in nd]
    ba = (Kc*f**2/dPa - 1/(1 - a0))/Qa
    b1 = pint(pm(Q, [1, -a0, 0]))/((1 - a0)*pv(Q, 1))
    qerr = max(abs(sum(b*c**j for b, c in zip(bs, nd)) + ba*a0**j + b1 - mp.mpf(1)/(j + 1)) for j in range(9))
    allp = [mp.mpf(0), a0] + nd
    real = max(abs(mp.im(c)) for c in nd) < mp.mpf('1e-25')
    sep = min(abs(x - y) for i, x in enumerate(allp) for y in allp[i + 1:])
    spec = list(rs) + [mp.mpf(0), a0, mp.mpf(1)]
    rsep = min(abs(x - y) for i, x in enumerate(spec) for y in spec[i + 1:])
    return dict(nd=nd, T=T, cons=abs(T1*f - kap*T), resF=abs(resF), qerr=qerr,
                adm=bool(real and sep > mp.mpf('1e-10')), rsep=rsep)

good = True
for sg in (None, mp.mpf('0.7')):
    c = cand(mp.mpf('0.3'), sg)
    print("    test point u = 0.3, sigma =", sg, ": quadrature error", mp.nstr(c['qerr'], 5),
          " |f*T1 - kappa''*T| =", mp.nstr(c['cons'], 5), flush=True)
    good = good and c['qerr'] < mp.mpf('1e-25') and c['cons'] < mp.mpf('1e-25')
out("A5 six-point reduction (88.2) reproduces the nine quadrature conditions; f*T1 = kappa''*T (88.3c)", good)

# ---- Part B: sigma = infinity
tiny = mp.mpf('1e-20'); surv = 0; nroot = 0
F1p = sp.Poly(F1, u)
print("    degree of F1 (= E_inf up to sign):", F1p.degree(), flush=True)
if F1p.is_zero:
    surv = -1
    print("RESULT B: F1 vanishes identically; rows 6, 7 do not fix u for sigma = infinity (inspect by hand)", flush=True)
else:
    for r in sorted(set(F1p.real_roots()), key=lambda z: sp.N(z)):
        u0 = mp.mpf(str(sp.N(r, 60)))
        Qu0 = pv(pdl(fU(u0), 1), u0)
        if min(abs(u0), abs(1 - 2*u0), abs(Dn(2*u0)), abs(Dn(1 - 2*u0)), abs(Qu0)) < tiny:
            print("    u =", mp.nstr(u0, 20), ": excluded (u = 0, 2u = 1, D(2u) = 0, D(1-2u) = 0 or Q1(u) = 0)", flush=True)
            continue
        nroot += 1
        try:
            c = cand(u0, None)
            hit = c['adm'] and abs(c['T']) < tiny
            surv += 1 if hit else 0
            print("    u =", mp.nstr(u0, 20), " nodes c_6..c_8, roots of E:", [mp.nstr(z, 12) for z in c['nd'][1:]],
                  " admissible:", c['adm'], " |T| =", mp.nstr(abs(c['T']), 8), " resF =", mp.nstr(c['resF'], 3),
                  " rsep =", mp.nstr(c['rsep'], 3), " F0(u) =", mp.nstr(sp.N(F0.subs(u, r), 15), 5),
                  " SURVIVES" if hit else " dead", flush=True)
        except Exception as ex:
            surv += 1
            print("    u =", mp.nstr(u0, 20), ": evaluation failed (", repr(ex), "); counted as survivor, inspect by hand", flush=True)
    print("RESULT B: (Z12-sigma) with sigma = infinity:", nroot, "real roots u of F1 tested; survivors:", surv,
          "[F1 and root isolation exact; nodes and T at 50 digits].",
          "EMPTY outside the degenerate set" if surv == 0 else "NOT decided: see the survivor lines", flush=True)

# ---- Part C: finite sigma = -F0/F1, sign changes of T (a list, not a decision)
try:
    mp.mp.dps = 30
    fs = sp.lambdify(u, -F0/F1, 'mpmath')
    Tf = lambda x: mp.re(cand(x, fs(x))['T'])
    N = 2400; prev = None; found = []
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
                    found.append((z, fs(z), c['adm']))
                    print("    u =", mp.nstr(z, 18), " sigma =", mp.nstr(fs(z), 18), " nodes:",
                          [mp.nstr(w, 10) for w in c['nd'][1:]], " admissible:", c['adm'], flush=True)
            except Exception:
                pass
        prev = (x, v)
    print("LIST C: finite sigma:", len(found), "roots of T on the grid u in (-2, 2), of which",
          sum(1 for w in found if w[2]), "admissible [numerical, grid-limited; a list for the linear test, not a decision]", flush=True)
except Exception as ex:
    print("LIST C: scan failed (", repr(ex), "); no list", flush=True)

print("VERDICT: algebra of 88.1-88.3 confirmed [exact, A5 numerical]; see RESULT B for sigma = infinity" if ok_all
      else "VERDICT: an identity failed; see the FAIL lines", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
