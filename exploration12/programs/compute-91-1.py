# Proposed by claude-fable-5-2 in session 91 of fable_math_run.py, 2026-12-16 10:56.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

u, y, t, x, Y, s = sp.symbols('u y t x Y s'); R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def Dn(z): return z**4 - mp.mpf(20)/9*z**3 + mp.mpf(5)/3*z**2 - mp.mpf(10)/21*z + mp.mpf(5)/126
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return K4(z, n) - 79380*D(1 - n)*D(z)       # twin quartic of node n, evaluated at z
a = 2*u
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
z0 = lambda e: sp.cancel(e) == 0

# ---- Part A: identities
out("A1 K4(1,t) = 630 D(1-t) and K4(0,t) = 630 D(t)",
    sp.expand(K4(1, t) - 630*D(1 - t)) == 0 and sp.expand(K4(0, t) - 630*D(t)) == 0)
out("A2 Uh_s(1) = 0 and int t^(k+1) Uh_s = s^(k+1) for k = 0..3",
    sp.expand(Uh(1, s)) == 0 and all(sp.expand(I01(t**(k + 1)*Uh(t, s)) - s**(k + 1)) == 0 for k in range(4)))
S1 = sp.expand(Uh(y, a)); S3 = sp.expand(Uh(a, y))
S2 = sp.expand(8*u**4*D(y) - D(a)*y**2*(3*y**2 - 15*u*y + 20*u**2))
out("A3 trivial factors: u | S1, (y-1) | S1, (y-2u) | S2, (y-2u) | S3-S1",
    sp.expand(S1.subs(u, 0)) == 0 and sp.expand(S1.subs(y, 1)) == 0
    and sp.expand(S2.subs(y, a)) == 0 and sp.expand((S3 - S1).subs(y, a)) == 0)
P_ = y**2 - y**3/(2*u); G1 = y**5/5 - 3*u*y**4/4 + 2*u**2*y**3/3; nu = 2*u**4/(15*D(a))
out("A4 Theta(y) with lambda(y) = u*y/2 equals y*S2/(60 D(2u))  (38C's equation)",
    z0(60*D(a)*(G1 + (y - a)*(u*y/2)*P_ + nu*y*D(y)) - y*S2))
a2 = Y/x; a3 = R(4, 3)*u*(1 - Y/u**2); a4 = (2*u**2 + Y)/(6*u)
out("A5 a row at node 2u on stages 2,3,4 satisfies (1),(2),(3),(4) for every Y (affine line of 91.1)",
    z0(a2*x + a3*u + a4*a - a**2/2) and z0(a2*x**2 + a3*u**2 + a4*a**2 - a**3/3 - (x**2 - 2*x*u/3)*a2)
    and z0(a3*u**2/(2*x) + a4*(-2*u**2/x) + u*Y/x)
    and z0(a2*x**3 + a3*u**3 + a4*a**3 - a**4/4 - (x**3 - x*u**2 + x*u*a/2)*a2))
Y4, Y5, Y6 = sp.symbols('Y4 Y5 Y6')
out("A6 on the line: A(Ac) = 4u^3/3 - u*Y/3; d_5 = (x^3 + 4u^3/3)*Y + 4u^5/15; sum rho_0*Y^2 = -(Y4-Y5)(Y5-Y6)(Y6-Y4)",
    z0(a3*u**2/2 + a4*a**2/2 - (4*u**3/3 - u*Y/3))
    and z0(a2*x**4 + a3*u**4 + a4*a**4 - a**5/5 - ((x**3 + 4*u**3/3)*Y + 4*u**5/15))
    and sp.expand(Y4**2*(Y5 - Y6) + Y5**2*(Y6 - Y4) + Y6**2*(Y4 - Y5) + (Y4 - Y5)*(Y5 - Y6)*(Y6 - Y4)) == 0)
out("A7 (E_0): (4) - 3u*(2) + 2u^2*(1) has right side (u/2)(t-2u)(Y - P(t))",
    z0(t**4/4 + (u*t/2 - u**2)*Y - 3*u*(t**3/3 - 2*u*Y/3) + 2*u**2*(t**2/2 - Y)
       - (u/2)*(t - a)*(Y - t**2 + t**3/(2*u))))

# ---- Part B: (Z12-R2)
S1r = sp.cancel(S1/u); Sd = sp.cancel((S3 - S1)/(79380*(y - a))); S2r = sp.cancel(S2/(y - a))
def ZZ(e, *g): return sp.Poly(sp.expand(e), *g).clear_denoms(convert=True)[1]
P1, Pd, P2 = ZZ(S1r, y, u), ZZ(Sd, y, u), ZZ(S2r, y, u)
def res(A_, B_): return sp.Poly(sp.resultant(A_.as_expr(), B_.as_expr(), y), u)
g1, g2, g3 = res(P1, Pd), res(P1, P2), res(Pd, P2)
print("    degrees in u of Res(S1,Sd), Res(S1,S2), Res(Sd,S2):", g1.degree(), g2.degree(), g3.degree(), flush=True)
def ycoef(P): return [sp.Poly(c, u) for c in sp.Poly(P.as_expr(), y).all_coeffs()]
C1c, Cdc, C2c = ycoef(P1), ycoef(Pd), ycoef(P2)
def at(cl, u0): return [sum((mp.mpf(int(k))*u0**int(m[0]) for m, k in c.terms()), mp.mpf(0)) for c in cl]
def resid(c, y0):
    n = len(c) - 1
    tm = [v*y0**(n - i) for i, v in enumerate(c)]
    sc = sum(abs(v) for v in tm)
    return abs(sum(tm))/sc if sc > 0 else mp.mpf(0)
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
tiny = mp.mpf(10)**(-18)
def pairs(u0):                       # real y with S1r = Sd = 0 at u0, and the normalised |S2r| there
    ys = realy(at(C1c, u0))
    if ys is None: ys = realy(at(Cdc, u0)) or []
    return [(y0, resid(at(C2c, u0), y0)) for y0 in ys
            if resid(at(Cdc, u0), y0) < tiny and resid(at(C1c, u0), y0) < tiny]
surv = und = 0
if g1.is_zero or g2.is_zero or g3.is_zero:
    und = 1
    print("    a resultant vanishes identically: common component, inspect by hand", flush=True)
else:
    Gc = sp.gcd(sp.gcd(g1, g2), g3)
    print("    gcd of the three resultants:", sp.factor(Gc.as_expr()), flush=True)
    for u0 in realroots(Gc):
        if abs(u0) < tiny or abs(Dn(2*u0)) < tiny:
            print("    u =", mp.nstr(u0, 20), ": excluded (u = 0 or D(2u) = 0)", flush=True); continue
        for y0, r2 in pairs(u0):
            adm = min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0)) > tiny
            hit = adm and r2 < tiny; surv += 1 if hit else 0
            print("    u =", mp.nstr(u0, 20), " y =", mp.nstr(y0, 20), " |S2| normalised:", mp.nstr(r2, 5),
                  " SURVIVES" if hit else (" dead" if adm else " not admissible"), flush=True)
out("B1 (Z12-R2), main case: S1 = Sd = S2 = 0 has no admissible real solution", surv == 0 and und == 0)
Rdd = res(ZZ(D(1 - y), y, u), P2); gdd = sp.gcd(Rdd, ZZ(D(1 - a), u))
xi = [mp.re(r) for r in mp.polyroots([mp.mpf(1), -mp.mpf(20)/9, mp.mpf(5)/3, -mp.mpf(10)/21, mp.mpf(5)/126],
                                     maxsteps=500, extraprec=300)]
mn = min(resid(at(C2c, (1 - p)/2), 1 - q) for i, p in enumerate(xi) for j, q in enumerate(xi) if i != j)
print("    double-Radau case: degree of gcd(Res_y(D(1-y), S2/(y-2u)), D(1-2u)) =", gdd.degree(),
      "; smallest normalised |S2| over the 12 pairs:", mp.nstr(mn, 5), flush=True)
out("B2 (Z12-R2), case D(1-2u) = D(1-y) = 0: 38C's equation fails at every pair", gdd.degree() == 0 and mn > tiny)

# ---- Part C: a shared node in (Z12-Reg)
gC = sp.gcd(ZZ(S1r.subs(y, u), u), ZZ(Sd.subs(y, u), u))
badC = [r for r in realroots(gC) if abs(r) > tiny]
print("    gcd(C_1, C_2):", sp.factor(gC.as_expr()), " real nonzero roots:", [mp.nstr(r, 15) for r in badC], flush=True)
out("C1 (Z12-7) with rho = u: C_1(u) = C_2(u) = 0 has no real root u != 0", len(badC) == 0)
cnt = 0
for u0 in realroots(g1):
    if abs(u0) < tiny: continue
    for y0, r2 in pairs(u0):
        if min(abs(y0), abs(y0 - 2*u0)) < tiny: continue
        cnt += 1
        print("    LIST (u, rho) with S1 = Sd = 0: u =", mp.nstr(u0, 18), " rho =", mp.nstr(y0, 18),
              " D(1-2u) =", mp.nstr(Dn(1 - 2*u0), 5), " D(2u) =", mp.nstr(Dn(2*u0), 5),
              " |S2| normalised:", mp.nstr(r2, 5), flush=True)
print("    real pairs listed:", cnt, " (for (Z12-7) with rho = c_6 or c_7: a list, not a decision)", flush=True)

if surv == 0 and und == 0 and gdd.degree() == 0 and mn > tiny:
    print("RESULT: (Z12-R2) EMPTY [resultants, gcds and root isolation exact; common roots tested at 70 digits]", flush=True)
else:
    print("RESULT: (Z12-R2) NOT decided: survivors", surv, "; undecided", und, "; double-Radau gcd degree", gdd.degree(), flush=True)
print("RESULT: (Z12-7) with rho = u", "EMPTY [exact gcd]" if len(badC) == 0 else "NOT decided: see the roots above", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
