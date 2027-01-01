# Proposed by claude-fable-5-2 in session 52 of fable_math_run.py, 2026-12-10 18:44.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp
mp.mp.dps = 50
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
tiny = mp.mpf(10)**(-20)
t, g, h, y, y1, y2, s, p, e, sd = sp.symbols('t g h y y1 y2 s p e sd')
Rat = sp.Rational

# ---------- A: identities of 3.1
M = sp.Matrix([[g, h, y**2/2], [g**2, h**2, y**3/3], [g**3, h**3, y**4/4]])
check('A1 first-row determinant',
      sp.expand(M.det() - g*h*(h - g)*y**2*(3*y**2 - 4*(g + h)*y + 6*g*h)/12) == 0)
check('A2 R(y) closed form',
      sp.expand(sp.integrate(sp.expand(t*(t - g)*(t - h)), (t, 0, y))
                - y**2*(3*y**2 - 4*(g + h)*y + 6*g*h)/12) == 0)
check('A3 S(y) closed form',
      sp.expand(sp.integrate(sp.expand((t - 1)*(t**2 - s*t + p)), (t, y, 1))
                + (1 - y)**2*((1 + 2*y + 3*y**2) - 2*s*(1 + 2*y) + 6*p)/12) == 0)
y3 = (3*g - 1)/2
check('A4 int_{y3}^1 (t-1)(t-g)(t-e) = -(1-y3)^2 (1-g)^2/16 for every e',
      sp.expand(sp.integrate(sp.expand((t - 1)*(t - g)*(t - e)), (t, y3, 1))
                + (1 - y3)**2*(1 - g)**2/16) == 0)

def Rr(x, gg, hh):
    return x**2*(3*x**2 - 4*(gg + hh)*x + 6*gg*hh)/12
def Ss(x, s_, p_):
    return -(1 - x)**2*((1 + 2*x + 3*x**2) - 2*s_*(1 + 2*x) + 6*p_)/12
def weights(x):
    n = len(x)
    V = mp.matrix(n, n); rhs = mp.matrix(n, 1)
    for k in range(n):
        rhs[k] = mp.mpf(1)/(k + 1)
        for i in range(n):
            V[k, i] = mp.mpf(1) if k == 0 else x[i]**k
    return mp.lu_solve(V, rhs)
def distinct(x):
    return all(abs(x[i] - x[j]) > tiny for i in range(len(x)) for j in range(i))
def quad_res(x, b):
    return max(abs(sum(b[i]*x[i]**k for i in range(len(x))) - mp.mpf(1)/(k + 1))
               for k in (6, 7, 8))
def realroots(poly_expr, var):
    out = []
    for f, mult in sp.factor_list(poly_expr, var)[1]:
        pf = sp.Poly(f, var)
        print('  factor of degree', pf.degree(), 'multiplicity', mult, ':',
              f if pf.degree() <= 6 else '(long)', flush=True)
        for r in set(sp.real_roots(pf)):
            out.append(mp.mpf(str(sp.N(r, 45))))
    return sorted(out)

# ---------- B: sub-case (d1)
print('--- Part B: (d1)', flush=True)
Kq = sp.expand((t - g)*(t - y3))
m = {j: sp.integrate(sp.expand(t**j*(1 - t)*Kq), (t, 0, 1)) for j in range(1, 6)}
Hm = sp.Matrix([[m[3], m[2], m[1]], [m[4], m[3], m[2]], [m[5], m[4], m[3]]])
Pg = sp.Poly(sp.numer(sp.together(sp.expand(Hm.det()))), g)
check('B0 P(g) is not identically zero', not Pg.is_zero)
print('P(g) has degree', Pg.degree(), flush=True)
mf = {j: sp.lambdify(g, m[j], 'mpmath') for j in m}
surv1 = 0
for g0 in (realroots(Pg.as_expr(), g) if not Pg.is_zero else []):
    mm = {j: mf[j](g0) for j in mf}
    det = mm[1]*mm[3] - mm[2]**2
    if abs(det) < tiny:
        print('g = %s : degenerate 2x2 system, look by hand' % mp.nstr(g0, 15), flush=True)
        continue
    sig = (mm[1]*mm[4] - mm[2]*mm[3])/det
    pi_ = (mm[2]*mm[4] - mm[3]**2)/det
    disc = sig**2 - 4*pi_
    if disc < tiny:
        print('g = %s : y1, y2 not real and distinct' % mp.nstr(g0, 15), flush=True)
        continue
    r1 = (sig + mp.sqrt(disc))/2; r2 = (sig - mp.sqrt(disc))/2
    y3n = (3*g0 - 1)/2
    for (a1, a2) in ((r1, r2), (r2, r1)):
        tag = 'g = %s  y1 = %s  y2 = %s  y3 = %s' % (
            mp.nstr(g0, 12), mp.nstr(a1, 12), mp.nstr(a2, 12), mp.nstr(y3n, 12))
        x = [mp.mpf(0), a1, a2, y3n, g0, mp.mpf(1)]
        if not distinct(x):
            print(tag + '  (excluded: nodes coincide)', flush=True); continue
        if abs(6*g0 - 4*a1) < tiny:
            print(tag + '  (excluded: no h)', flush=True); continue
        h0 = a1*(4*g0 - 3*a1)/(6*g0 - 4*a1)
        if min(abs(h0 - v) for v in (0, a1, a2, y3n, g0)) < tiny:
            print(tag + '  h = %s (excluded: h is a lower weighted node or g)'
                  % mp.nstr(h0, 12), flush=True); continue
        b = weights(x)
        if min(abs(b[i]) for i in range(6)) < tiny:
            print(tag + '  (excluded: a zero weight)', flush=True); continue
        B1, B2, B3 = b[1], b[2], b[3]
        Q = lambda v: (v - g0)*(v - h0)
        z = [mp.mpf(0), a1, a2, y3n]
        dP = lambda i: mp.fprod(z[i] - z[j] for j in range(4) if j != i)
        kap = B3*(1 - y3n)**2*(1 - g0)**2/16*Q(y3n)*dP(3)
        D4 = lambda i: kap/(Q(z[i])*dP(i))
        sQ, pQ = g0 + h0, g0*h0
        chk = D4(3) + B3*Ss(y3n, sQ, pQ)
        check('B-chk Delta_4(w_3) = -B_3 S(y_3) at ' + tag,
              abs(chk) < mp.mpf(10)**(-30)*(abs(D4(3)) + 1))
        I2 = Ss(a2, y3n + g0, y3n*g0)
        T1 = D4(2) + B2*I2
        T1rel = T1/(abs(D4(2)) + abs(B2*I2))
        a32 = (D4(2) + B2*Ss(a2, sQ, pQ))/(B3*(y3n - 1)*Q(y3n))
        a21 = Rr(a2, g0, h0)/(a1*Q(a1))
        a31 = (Rr(y3n, g0, h0) - a32*a2*Q(a2))/(a1*Q(a1))
        rhs = (B2*a21*(a2 - 1)*Q(a2) + B3*a31*(y3n - 1)*Q(y3n)
               - B1*Ss(a1, sQ, pQ))
        T2rel = (D4(1) - rhs)/(abs(D4(1)) + abs(rhs))
        s_ok = abs(T1rel) < mp.mpf(10)**(-25) and abs(T2rel) < mp.mpf(10)**(-25)
        surv1 += int(s_ok)
        print(tag + '  h = %s  quad.res = %s  T1 = %s  T2 = %s  weights = %s  %s' % (
            mp.nstr(h0, 12), mp.nstr(quad_res(x, b), 3), mp.nstr(T1rel, 8),
            mp.nstr(T2rel, 8), [mp.nstr(b[i], 6) for i in range(6)],
            'SURVIVES' if s_ok else 'fails'), flush=True)
print('RESULT (d1): %d survivors' % surv1, flush=True)

# ---------- C: sub-case (d2)
print('--- Part C: (d2)', flush=True)
Osym = [sp.expand(sp.integrate(sp.expand(t**(k + 1)*(1 - t)*(t - y1)*(t - y2)
                                         *(t**2 - s*t + p)), (t, 0, 1)))
        for k in range(3)]
den = 2*(1 + 2*y2 - 2*y1)
sC = (1 + 2*y2 + 3*y2**2 - 3*y1**2)/den
pC = (4*sC*y1 - 3*y1**2)/6
N = [sp.expand(sp.numer(sp.together(o.subs({s: sC, p: pC})))) for o in Osym]
r01 = sp.Poly(sp.resultant(N[0], N[1], y2), y1)
r02 = sp.Poly(sp.resultant(N[0], N[2], y2), y1)
surv2 = 0
if r01.is_zero or r02.is_zero:
    print('a resultant vanishes identically; gcd(N0,N1,N2) =',
          sp.factor(sp.gcd(sp.gcd(N[0], N[1]), N[2])), flush=True)
    check('C0 resultants not identically zero', False)
else:
    check('C0 resultants not identically zero', True)
    Gc = sp.gcd(r01, r02)
    print('degrees of the resultants:', r01.degree(), r02.degree(),
          ' degree of their gcd:', Gc.degree(), flush=True)
    Nf = [sp.lambdify((y1, y2), n, 'mpmath') for n in N]
    c0 = [sp.lambdify(y1, c, 'mpmath') for c in sp.Poly(N[0], y2).all_coeffs()]
    roots1 = realroots(Gc.as_expr(), y1) if Gc.degree() > 0 else []
    for u0 in roots1:
        cs = [c(u0) for c in c0]
        big = max(abs(c) for c in cs)
        if big < tiny:
            print('y1 = %s : N0 vanishes identically in y2, look by hand'
                  % mp.nstr(u0, 15), flush=True)
            continue
        while len(cs) > 1 and abs(cs[0]) < tiny*big:
            cs = cs[1:]
        if len(cs) < 2:
            continue
        try:
            rts = mp.polyroots(cs, maxsteps=500, extraprec=300)
        except Exception as ex:
            print('y1 = %s : polyroots failed (%s)' % (mp.nstr(u0, 15), ex), flush=True)
            continue
        for yr in rts:
            if abs(mp.im(yr)) > mp.mpf(10)**(-25):
                continue
            v0 = mp.re(yr)
            scale = (1 + abs(u0) + abs(v0))**12
            if max(abs(Nf[1](u0, v0)), abs(Nf[2](u0, v0))) > mp.mpf(10)**(-20)*scale:
                continue
            dn = 2*(1 + 2*v0 - 2*u0)
            tag = 'y1 = %s  y2 = %s' % (mp.nstr(u0, 12), mp.nstr(v0, 12))
            if abs(dn) < tiny:
                print(tag + '  (degenerate denominator; see the last check)', flush=True)
                continue
            s0 = (1 + 2*v0 + 3*v0**2 - 3*u0**2)/dn
            p0 = (4*s0*u0 - 3*u0**2)/6
            dq = s0**2 - 4*p0
            if dq < tiny:
                print(tag + '  (excluded: g, h not real and distinct)', flush=True)
                continue
            g0 = (s0 + mp.sqrt(dq))/2; h0 = (s0 - mp.sqrt(dq))/2
            x = [mp.mpf(0), u0, v0, h0, g0, mp.mpf(1)]
            if not distinct(x):
                print(tag + '  g, h = %s, %s (excluded: nodes coincide)'
                      % (mp.nstr(g0, 12), mp.nstr(h0, 12)), flush=True)
                continue
            b = weights(x)
            Q = lambda w: (w - g0)*(w - h0)
            lhs = b[1]*u0*Q(u0)*Ss(u0, s0, p0)
            rhs = b[2]*(v0 - 1)*Q(v0)*Rr(v0, g0, h0)
            T3rel = (lhs - rhs)/(abs(lhs) + abs(rhs))
            s_ok = (abs(T3rel) < mp.mpf(10)**(-25)
                    and min(abs(b[i]) for i in range(6)) > tiny)
            surv2 += int(s_ok)
            print(tag + '  g, h = %s, %s  quad.res = %s  T3 = %s  weights = %s  %s' % (
                mp.nstr(g0, 12), mp.nstr(h0, 12), mp.nstr(quad_res(x, b), 3),
                mp.nstr(T3rel, 8), [mp.nstr(b[i], 6) for i in range(6)],
                'SURVIVES' if s_ok else 'fails'), flush=True)
# the degenerate point (y1, y2) = (3/4, 1/4), where p = s/2 - 9/32
Od = [sp.expand(o.subs({y1: Rat(3, 4), y2: Rat(1, 4)}).subs({p: sd/2 - Rat(9, 32), s: sd}))
      for o in Osym]
sol = sp.solve(Od[0], sd)
deg_sol = [v for v in sol if all(sp.simplify(o.subs(sd, v)) == 0 for o in Od[1:])]
if all(o == 0 for o in Od):
    print('degenerate point: all three conditions vanish identically, look by hand', flush=True)
    surv2 += 1
elif deg_sol:
    print('degenerate point (3/4, 1/4): solvable with s =', deg_sol, ' look by hand', flush=True)
    surv2 += 1
else:
    print('degenerate point (3/4, 1/4): no solution', flush=True)
print('RESULT (d2): %d survivors' % surv2, flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
