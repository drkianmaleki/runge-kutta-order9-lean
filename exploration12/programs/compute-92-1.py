# Proposed by claude-fable-5-2 in session 92 of fable_math_run.py, 2026-12-16 11:09.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, y, t, s, l1, Yv = sp.symbols('u y t s l1 Y'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return K4(z, n) - 79380*D(1 - n)*D(z)      # twin quartic of node n, evaluated at z
a = 2*u
z0 = lambda e: sp.cancel(sp.together(e)) == 0
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))

# ---- Part A: identities
out("A1 Uh_s(1) = 0, Uh_0 = 0, int t^(k+1) Uh_s = s^(k+1) for k = 0..3",
    sp.expand(Uh(1, s)) == 0 and sp.expand(Uh(t, 0)) == 0
    and all(sp.expand(I01(t**(k + 1)*Uh(t, s)) - s**(k + 1)) == 0 for k in range(4)))
nu = 2*u**4/(15*D(a)); lam_u = R(7, 30)*u**2 + 2*nu*D(u)/u**2
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3; P = t**2 - t**3/(2*u)
Th0 = G1 + nu*t*D(t) + (t - a)*lam_u*P
out("A2 Theta_0 vanishes at 0, u, 2u", all(z0(Th0.subs(t, v)) for v in (0, u, a)))
H = sp.cancel(sp.together(Th0/(t*(t - u)*(t - a)))); Hn, Hd = sp.fraction(H); HP = sp.Poly(Hn, t)
out("A3 H = Theta_0/(t(t-u)(t-2u)) is a quadratic in t", HP.degree() == 2 and not Hd.has(t))
lam_t = lam_u + l1*(t - u)
eta = (t - a)*lam_t + R(3, 2)*u**2*t - R(5, 3)*u**3
row3 = u**5/5 + nu*u*D(u) + eta.subs(t, u)*u**2/2
row45 = R(4, 3)*u*(1 - Yv/u**2)*u**4 + (2*u**2 + Yv)/(6*u)*a**4 - (a**5/5 + nu*a*D(a) + eta.subs(t, a)*Yv)
out("A4 (6) holds at stage 3 and on stages 4, 5 for every Y and every lambda_1", z0(row3) and z0(row45))
rhs = (t**5/5 + nu*t*D(t) + eta*Yv) - 3*u*(t**4/4 + (u*t/2 - u**2)*Yv) + 2*u**2*(t**3/3 - 2*u*Yv/3)
out("A5 (6) - 3u(4) + 2u^2(2) has right side G_1 + nu t D + (t-2u) lambda Y", z0(rhs - (G1 + nu*t*D(t) + (t - a)*lam_t*Yv)))
th, lt, r_, rho = sp.symbols('th lt r rho')
Hg = th*(t - rho)*(t - r_) + lt*t*(t - a)
out("A6 N(t) = rho(rho-2u)H(t) - H(rho)t(t-2u) = rho(rho-2u) theta (t-rho)(t-r)",
    sp.expand(rho*(rho - a)*Hg - Hg.subs(t, rho)*t*(t - a) - rho*(rho - a)*th*(t - rho)*(t - r_)) == 0)

# ---- Part B: the decision
S1 = sp.expand(Uh(y, a)); S1b = sp.expand(Uh(a, y))
S1r = sp.cancel(S1/(u*(y - 1))); Sd = sp.cancel((S1b - S1)/(79380*(y - a)))
out("B0 trivial factors u, (y-1) of (S1) and (y-2u) of (Sd) removed exactly",
    sp.expand(S1r*u*(y - 1) - S1) == 0 and sp.expand(Sd*79380*(y - a) - (S1b - S1)) == 0)
def ZZ(e, *g): return sp.Poly(sp.expand(e), *g).clear_denoms(convert=True)[1]
P1, Pd = ZZ(S1r, y, u), ZZ(Sd, y, u)
g1 = sp.Poly(sp.resultant(P1.as_expr(), Pd.as_expr(), y), u)
print("    degree in u of Res_y(S1, Sd):", g1.degree(), flush=True)
def lam(v, e): return sp.lambdify(v, e, 'mpmath')
def ycoef(Pp): return [lam(u, c) for c in sp.Poly(Pp.as_expr(), y).all_coeffs()]
def tco(e, v, n):
    cs = sp.Poly(sp.expand(e), t).all_coeffs(); cs = [sp.Integer(0)]*(n - len(cs)) + cs
    return [lam(v, c) for c in cs]
C1c, Cdc = ycoef(P1), ycoef(Pd)
UA, UR = tco(Uh(t, a), u, 5), tco(Uh(t, y), y, 5)
HC = [lam(u, sp.cancel(c/Hd)) for c in ([sp.Integer(0)]*(3 - len(HP.all_coeffs())) + HP.all_coeffs())]
def at(fl, v): return [mp.mpf(f(v)) for f in fl]
def pv(c, z):
    v = mp.mpf(0)
    for k in c: v = v*z + k
    return v
def pabs(c, z):
    v = mp.mpf(0)
    for k in c: v = v*abs(z) + abs(k)
    return v
def resid(c, z):
    sc = pabs(c, z)
    return abs(pv(c, z))/sc if sc > 0 else mp.mpf(0)
def deflate(c, r):
    q = [c[0]]
    for v in c[1:]: q.append(v + r*q[-1])
    return q[:-1], q[-1]
tiny = mp.mpf(10)**(-18)
def realy(c):
    m = max(abs(v) for v in c)
    if m == 0: return None
    while len(c) > 1 and abs(c[0]) < m*mp.mpf(10)**(-50): c = c[1:]
    if len(c) < 2: return []
    rts = mp.polyroots(c, maxsteps=2000, extraprec=800)
    return [mp.re(r) for r in rts if abs(mp.im(r)) < mp.mpf(10)**(-25)*(1 + abs(r))]
def realroots(g):
    rs = []
    if g.is_zero or g.degree() < 1: return rs
    for f, _ in sp.factor_list(g.as_expr())[1]:
        fp = sp.Poly(f, u)
        if fp.degree() > 0: rs += [mp.mpf(str(sp.N(r, 80))) for r in fp.real_roots()]
    return sorted(set(rs))
def pairs(u0):
    ys = realy(at(C1c, u0))
    if ys is None: ys = realy(at(Cdc, u0)) or []
    return [y0 for y0 in ys if resid(at(Cdc, u0), y0) < tiny and resid(at(C1c, u0), y0) < tiny]
def test(u0, y0):
    a0 = 2*u0
    q1, _ = deflate(at(UA, u0), mp.mpf(1)); Ra, _ = deflate(q1, y0)       # R_a = Uh_a/((t-1)(t-rho))
    q2, _ = deflate(at(UR, y0), mp.mpf(1)); Rr, _ = deflate(q2, a0)       # R_rho = Uh_rho/((t-1)(t-2u))
    h2, h1, h0 = at(HC, u0)
    Hr = (h2*y0 + h1)*y0 + h0; w = y0*(y0 - a0)
    n2 = w*h2 - Hr
    if abs(n2) < tiny*(abs(w*h2) + abs(Hr)): return None                  # Theta has no fifth root
    r = w*h0/(n2*y0)
    A_, B_ = u0**2*pv(Ra, r), r*(a0 - r)*pv(Ra, u0)
    sc = u0**2*pabs(Ra, r) + abs(r*(a0 - r))*pabs(Ra, u0)
    s3 = abs(A_ - B_)/sc if sc > 0 else mp.mpf(0)
    cr = max(abs(Ra[i]*Rr[j] - Ra[j]*Rr[i]) for i in range(3) for j in range(i + 1, 3))
    nr = sum(abs(v) for v in Ra)*sum(abs(v) for v in Rr)
    s4 = cr/nr if nr > 0 else mp.mpf(0)
    return r, s3, s4, resid(Ra, u0)
surv = und = cnt = 0
if g1.is_zero:
    und = 1; print("    Res_y(S1, Sd) vanishes identically: common component, inspect by hand", flush=True)
else:
    for u0 in realroots(g1):
        if abs(u0) < tiny: continue
        for y0 in pairs(u0):
            if min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0), abs(y0 - 1)) < tiny: continue
            cnt += 1; tag = "u = " + mp.nstr(u0, 18) + "  rho = " + mp.nstr(y0, 18)
            if abs(Dn(2*u0)) < tiny:
                und += 1; print("    " + tag + " : D(2u) = 0, excluded only by 80.1 (UNDECIDED here)", flush=True); continue
            if abs(Dn(1 - 2*u0)) < tiny or abs(2*u0 - 1) < tiny:
                print("    " + tag + " : not admissible (D(1-2u) = 0 or 2u = 1)", flush=True); continue
            res = test(u0, y0)
            if res is None:
                print("    " + tag + " : dead (no fifth root of Theta)", flush=True); continue
            r, s3, s4, rau = res
            adm = min(abs(r), abs(r - u0), abs(r - 2*u0), abs(r - y0)) > tiny and rau > tiny
            hit = adm and s3 < tiny and s4 < tiny; surv += 1 if hit else 0
            print("    " + tag + "  r = " + mp.nstr(r, 18) + "  |S3| = " + mp.nstr(s3, 5) + "  |S4| = " + mp.nstr(s4, 5)
                  + ("  SURVIVES" if hit else ("  dead" if adm else "  not admissible (r at a forbidden node or R_a(u) = 0)")), flush=True)
print("    real pairs (u, rho) with S1 = Sd = 0, rho not in {0, u, 2u, 1}:", cnt, flush=True)
out("B1 (Z12-7) with rho = c_6 or c_7: no admissible real pair satisfies (S3) and (S4)", surv == 0 and und == 0)
if surv == 0 and und == 0:
    print("RESULT: (Z12-7) with rho = c_6 or c_7 EMPTY [resultant and root isolation exact; (S3), (S4) tested at 70 digits]", flush=True)
else:
    print("RESULT: (Z12-7) with rho = c_6 or c_7 NOT decided: survivors", surv, "; undecided", und, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
