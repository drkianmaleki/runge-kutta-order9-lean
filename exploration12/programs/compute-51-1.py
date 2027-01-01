# Proposed by claude-fable-5-2 in session 51 of fable_math_run.py, 2026-12-10 18:35.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp
mp.mp.dps = 60
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, s, u, y, tau = sp.symbols('t s u y tau')
R = sp.Rational
G = sp.Matrix(4, 4, lambda i, j: R(1, (i + j + 2)*(i + j + 3)))
Gi = G.inv()
K = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
def D(x):
    return x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
C = 168*u**3 - 112*u**2 + 21*u - 1

# ---------- A: conventions
check('A1 K_3 reproduces cubics for the weight t(1-t)',
      all(sp.expand(sp.integrate(sp.expand(K*t**(k + 1)*(1 - t)), (t, 0, 1))
                    - s**k) == 0 for k in range(4)))
check('A2 K_3(1,2u) = 120 C(u)',
      sp.expand(K.subs({t: 1, s: 2*u}) - 120*C) == 0)
lhs = (K.subs({t: 0, s: tau})*sp.diff(tau*D(tau), tau)
       + D(0)*K.subs({t: tau, s: tau}, simultaneous=True)
       + 5*K.subs({t: 1, s: tau})*D(tau))
check('A3 kernel identity K(0,tau)(tD)\'(tau) + D(0)K(tau,tau) = -5 K(1,tau) D(tau)',
      sp.expand(lhs) == 0)

# ---------- B: the system of (X1-67)
e1 = sp.expand(K.subs({t: y, s: 2*u}, simultaneous=True))
e2 = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
n1 = sp.expand(sp.numer(sp.together(e1)))
n2 = sp.expand(sp.numer(sp.together(e2)))
res = sp.Poly(sp.resultant(n1, n2, y), u)
check('B1 resultant in y is not identically zero', not res.is_zero)
print('resultant degree in u:', res.degree(), flush=True)

def Dm(x):
    return (x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2
            - mp.mpf(10)/21*x + mp.mpf(5)/126)
def Cm(x):
    return 168*x**3 - 112*x**2 + 21*x - 1
c1 = [sp.lambdify(u, c, 'mpmath') for c in sp.Poly(n1, y).all_coeffs()]
f2 = sp.lambdify((u, y), n2, 'mpmath')
tiny = mp.mpf(10)**(-20)
admissible = []
if not res.is_zero:
    cont, facs = sp.factor_list(res.as_expr(), u)
    for f, e in facs:
        pf = sp.Poly(f, u)
        print('factor: degree', pf.degree(), 'multiplicity', e, ':',
              f if pf.degree() <= 6 else '(long)', flush=True)
        for r in pf.real_roots(radicals=False):
            u0 = mp.mpf(str(sp.N(r, 55)))
            cs = [c(u0) for c in c1]
            big = max(abs(c) for c in cs)
            while len(cs) > 1 and abs(cs[0]) < tiny*big:
                cs = cs[1:]
            if len(cs) < 2:
                print('  u = %s : equation 1 degenerate' % mp.nstr(u0, 15), flush=True)
                continue
            try:
                roots = mp.polyroots(cs, maxsteps=500, extraprec=300)
            except Exception as ex:
                print('  u = %s : polyroots failed (%s)' % (mp.nstr(u0, 15), ex), flush=True)
                continue
            found = False
            for yr in roots:
                if abs(mp.im(yr)) > mp.mpf(10)**(-25):
                    continue
                y0 = mp.re(yr)
                scale = max(1, abs(u0), abs(y0))**12
                if abs(f2(u0, y0)) > mp.mpf(10)**(-25)*scale:
                    continue
                found = True
                adm = (abs(u0) > tiny
                       and all(abs(y0 - v) > tiny for v in (0, u0, 2*u0, 1))
                       and abs(Dm(2*u0)) > tiny and abs(Cm(u0)) > tiny)
                line = '  u = %s  y = %s  D(2u) = %s  C(u) = %s' % (
                    mp.nstr(u0, 15), mp.nstr(y0, 15),
                    mp.nstr(Dm(2*u0), 6), mp.nstr(Cm(u0), 6))
                if adm and abs(1 - 2*u0) > tiny:
                    b12 = -21*Dm(2*u0)/(20*(1 - 2*u0)*Cm(u0))
                    line += '  b_12 = %s' % mp.nstr(b12, 10)
                print(line + ('  ADMISSIBLE' if adm else '  (excluded)'), flush=True)
                if adm:
                    admissible.append((u0, y0))
            if not found:
                print('  u = %s : no common real y' % mp.nstr(u0, 15), flush=True)
print('number of admissible real pairs (u, y):', len(admissible), flush=True)
if len(admissible) == 0:
    print('RESULT: no admissible pair; (X1-67) is empty given session 38', flush=True)
else:
    print('RESULT: candidate pairs remain; next test is the b-side', flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
