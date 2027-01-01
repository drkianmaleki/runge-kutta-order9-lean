# Proposed by claude-fable-5-2 in session 53 of fable_math_run.py, 2026-12-10 18:56.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp
mp.mp.dps = 50
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, x, u, tau, c6, c7, dl = sp.symbols('t xi u tau c6 c7 dl')
R = sp.Rational
def D(s):
    return s**4 - R(20, 9)*s**3 + R(5, 3)*s**2 - R(10, 21)*s + R(5, 126)
def Dp(s):
    return 4*s**3 - R(20, 3)*s**2 + R(10, 3)*s - R(10, 21)

# E1, E2: Eisenstein at 5 and irreducibility
N = sp.Poly(sp.expand(126*D(t)), t)
co = [int(c) for c in N.all_coeffs()]
print('126 D =', N.as_expr(), flush=True)
check('E1 Eisenstein at p = 5',
      co[0] % 5 != 0 and all(c % 5 == 0 for c in co[1:]) and co[-1] % 25 != 0)
check('E2 sympy: 126 D irreducible over Q', N.is_irreducible)

# E3: Legendre identities
def L(k):
    return sp.expand(sp.legendre(k, 2*t - 1))
check('E3a L5 + L4 = 252 t D(t)', sp.expand(L(5) + L(4) - 252*t*D(t)) == 0)
check('E3b L5 - L4 = 252 (t-1) D(1-t)',
      sp.expand(L(5) - L(4) - 252*(t - 1)*D(1 - t)) == 0)

# E4: system (*)  int (1-t) V t^j = dl (2u)^j, j = 0..4, unknowns V (cubic), dl
v = sp.symbols('v0:4')
V = sum(v[i]*t**i for i in range(4))
eqs = [sp.expand(sp.integrate(sp.expand((1 - t)*V*t**j), (t, 0, 1)) - dl*(2*u)**j)
       for j in range(5)]
unk = list(v) + [dl]
M4 = sp.Matrix([[sp.diff(e, w) for w in unk] for e in eqs])
det4 = sp.expand(M4.det())
rat4 = sp.cancel(det4/sp.expand(D(1 - 2*u)))
print('E4 determinant / D(1-2u) =', rat4, flush=True)
check('E4 determinant of (*) is a nonzero constant times D(1-2u)',
      det4 != 0 and rat4.is_number)

# E5: lock  (t-2u)(t-1) Q  orthogonal to P_3, Q cubic
qq = sp.symbols('q0:4')
Q = sum(qq[i]*t**i for i in range(4))
eq5 = [sp.expand(sp.integrate(sp.expand((t - 2*u)*(t - 1)*Q*t**j), (t, 0, 1)))
       for j in range(4)]
M5 = sp.Matrix([[sp.diff(e, w) for w in qq] for e in eq5])
det5 = sp.expand(M5.det())
rat5 = sp.cancel(det5/sp.expand(D(1 - 2*u)))
print('E5 determinant / D(1-2u) =', rat5, flush=True)
check('E5 lock determinant is a nonzero constant times D(1-2u)',
      det5 != 0 and rat5.is_number)

# E6: Phi
Phi = sp.expand(D(1 - x) + (1 - x)*Dp(1 - x) + 5*(1 - x)*Dp(x))
PhiP = sp.Poly(Phi, x)
print('Phi =', Phi, flush=True)
check('E6a leading coefficient of Phi is -15', PhiP.LC() == -15)
check('E6b Phi(1) = 5/126', Phi.subs(x, 1) == R(5, 126))
res6 = sp.resultant(sp.expand(D(x)), Phi, x)
print('resultant(D, Phi) =', res6, flush=True)
check('E6c D and Phi coprime', res6 != 0)

# E7: D(xi) and D(2 xi - 1)
res7 = sp.resultant(sp.expand(D(x)), sp.expand(D(2*x - 1)), x)
print('resultant(D(xi), D(2xi-1)) =', res7, flush=True)
check('E7 D(xi) and D(2xi-1) coprime', res7 != 0)

# E8: two forms of (T6)
tD1 = sp.diff(sp.expand(tau*D(tau)), tau)
formA = D(0)*(1 - tau/c6)*(1 - tau/c7) - tD1
formB = (tau - c6 - c7) - 2*c6*c7*(63*tau**3 - 112*tau**2 + 63*tau - 12)
check('E8 (T6): formA * 126 c6 c7 / (5 tau) = formB',
      sp.simplify(sp.expand(formA*126*c6*c7/(5*tau)) - sp.expand(formB)) == 0)

# E9: numerical construction at the four roots
def Dm(s):
    return s**4 - mp.mpf(20)/9*s**3 + mp.mpf(5)/3*s**2 - mp.mpf(10)/21*s + mp.mpf(5)/126
def Dpm(s):
    return 4*s**3 - mp.mpf(20)/3*s**2 + mp.mpf(10)/3*s - mp.mpf(10)/21
def synth(co_, r):
    out = [co_[0]]
    for c in co_[1:]:
        out.append(c + out[-1]*r)
    return out[:-1], out[-1]
p = [mp.mpf(sp.Integer(c.p))/mp.mpf(sp.Integer(c.q))
     for c in sp.Poly(sp.expand(126*D(1 - t)), t).all_coeffs()]
roots = sorted(set(sp.real_roots(sp.Poly(sp.expand(126*D(x)), x))),
               key=lambda r: sp.N(r))
check('E9-0 D has four real roots', len(roots) == 4)
for r0 in roots:
    xi0 = mp.mpf(str(sp.N(r0, 60)))
    ta = 1 - xi0; u0 = ta/2
    eps = 126*Dm(1 - u0)/u0**4
    H = [p[0] - eps, p[1] + 2*eps*ta, p[2] - eps*ta**2, p[3], p[4]]
    q1, rem1 = synth(H, u0)
    q2, rem2 = synth(q1, ta)
    tag = 'xi = %s  2u = %s' % (mp.nstr(xi0, 12), mp.nstr(ta, 12))
    check('E9 divisibility by (t-u)(t-2u) at ' + tag,
          abs(rem1) < mp.mpf(10)**(-30) and abs(rem2) < mp.mpf(10)**(-30))
    check('E9 H(0) = 1, G2(0) = 1/(2u^2) at ' + tag,
          abs(H[4] - 1) < mp.mpf(10)**(-40)
          and abs(q2[2]*2*u0**2 - 1) < mp.mpf(10)**(-30))
    phi = Dm(1 - xi0) + (1 - xi0)*Dpm(1 - xi0) + 5*(1 - xi0)*Dpm(xi0)
    if abs(q2[0]) < mp.mpf(10)**(-30):
        print('   degenerate: leading coefficient 126 - eps = 0; Phi =',
              mp.nstr(phi, 15), flush=True)
        check('E9 Phi nonzero at ' + tag, abs(phi) > mp.mpf(10)**(-10))
        continue
    prod = q2[2]/q2[0]; summ = -q2[1]/q2[0]
    formA_n = (mp.mpf(5)/126)*(1 - ta*summ/prod + ta**2/prod) - (Dm(ta) + ta*Dpm(ta))
    formB_n = (ta - summ) - 2*prod*(63*ta**3 - 112*ta**2 + 63*ta - 12)
    print('   c6+c7 = %s  c6*c7 = %s  disc = %s' % (
        mp.nstr(summ, 15), mp.nstr(prod, 15), mp.nstr(summ**2 - 4*prod, 8)), flush=True)
    print('   (T6) residual, form A = %s ; form B = %s ; -Phi(xi) = %s' % (
        mp.nstr(formA_n, 15), mp.nstr(formB_n, 15), mp.nstr(-phi, 15)), flush=True)
    check('E9 residual equals -Phi(xi) at ' + tag,
          abs(formA_n + phi) < mp.mpf(10)**(-30))
    check('E9 residual is nonzero at ' + tag, abs(phi) > mp.mpf(10)**(-10))
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
