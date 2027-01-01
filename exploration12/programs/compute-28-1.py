# Proposed by claude-fable-5-2 in session 28 of fable_math_run.py, 2026-12-10 11:32.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

R = sp.Rational
t, s, tau, c6, c7, x, c = sp.symbols('t s tau c6 c7 x c')
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

# ---- 1. hand identities of section 3.5 (u = 1)
pi = c*(c - 1)*(c - 2)
check('E2 bracket', sp.expand(c**4 - R(36, 5)*c**2 + R(32, 5)*c
                              - R(1, 5)*c**2*(c - 2)**2 - R(4, 5)*(c + 4)*pi) == 0)
check('E2 rho coefficient', sp.expand(-R(16, 15) + R(8, 3) - R(2, 5)*(x**2 + 2*x - 4)
                                      + R(2, 5)*(x + 4)*(x - 2)) == 0)
P = -x**2*(x - 2)/2
Gam = x**2*(x - 1)*(x - R(13, 6))
check('R5 on the polynomial row', sp.expand(5*x**2*(x - 1)/3 - x**5/5
                                            - R(2, 5)*(x**2 - 2)*P + R(2, 5)*Gam) == 0)
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
g = 63*tau**3 - 112*tau**2 + 63*tau - 12
T6 = tau - c6 - c7 - 2*c6*c7*g
tDp = sp.diff(t*D, t).subs(t, tau)
check('T6 two forms', sp.expand(126*(D.subs(t, 0)*(c6 - tau)*(c7 - tau) - tDp*c6*c7)
                                - 5*tau*T6) == 0)

# ---- 2. Fact Rd
res = sp.resultant(D, D.subs(t, 2*t), t)
print('resultant of D(t), D(2t):', res)
check('Fact Rd: no two Radau nodes in ratio 2:1', res != 0)

# ---- 3. reproducing kernel of cubics for the weight t(1-t)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
check('K3 reproduces cubics',
      all(sp.expand(sp.integrate(sp.expand(t*(1 - t)*K3*t**n), (t, 0, 1)) - s**n) == 0
          for n in range(4)))

def V(z):
    return sp.expand(K3.subs({t: z, s: tau}, simultaneous=True))

# ---- 4. candidate values of u in (P2): K3(u, 2u) = 0
kA = num(V(tau/2))
print('K3(tau/2, tau) numerator:', sp.factor(kA))
realA = sp.Poly(kA, tau).real_roots()
print('real roots tau = 2u:', [sp.N(r, 12) for r in realA])

# ---- 5. cases of Corollary 28D
def report(name, gcdpoly, cand):
    d = sp.Poly(gcdpoly, tau).degree()
    print(name, ': gcd =', sp.factor(gcdpoly))
    if d <= 0:
        check(name + ' has no solution', True)
        return
    adm = []
    for r in sp.Poly(gcdpoly, tau).real_roots():
        vals = [sp.N(e.subs(tau, r), 30) for e in cand]
        print('   tau =', sp.N(r, 15), ' u, c6+c7 / c6, c6*c7 / c7 :', vals)
        adm.append(r)
    check(name + ' has no real solution (inspect printed candidates if FAIL)', len(adm) == 0)

# case (A): tau/2, c6, c7 are the three roots of V
Kt = sp.Poly(V(t), t)
k3, k2, k1, k0 = [Kt.coeff_monomial(t**n) for n in (3, 2, 1, 0)]
s6 = -k2/k3 - tau/2
p6 = -2*k0/(tau*k3)
EA = num(tau - s6 - 2*p6*g)
report('case (A)', sp.gcd(kA, EA), [tau/2, s6, p6])

# case (B2): one of c6, c7 equals 1; the other is c' = (tau-1)/(1+2g)
cp = (tau - 1)/(1 + 2*g)
EB = num(V(cp))
report('case (B2)', sp.gcd(kA, EB), [tau/2, cp, sp.Integer(1)])

# case (B1): u = 1, tau = 2; c6, c7 two distinct roots of K3(., 2)
Kb = lambda z: sp.expand(K3.subs({t: z, s: 2}, simultaneous=True))
quot = sp.cancel((Kb(c6) - Kb(c7))/(c6 - c7))
GB = sp.groebner([Kb(c6), sp.expand(quot), sp.expand(T6.subs(tau, 2))], c6, c7, order='lex')
print('case (B1) Groebner basis:', GB.exprs)
check('case (B1) has no solution', GB.exprs == [1])

print('ALL PASS' if all(ok) else 'SOME FAIL')
