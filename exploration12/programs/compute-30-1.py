# Proposed by claude-fable-5-2 in session 30 of fable_math_run.py, 2026-12-10 11:53.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

R = sp.Rational
u, x = sp.symbols('u x')
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

D   = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Pi0 = lambda z: z**4 - 2*z**3 + R(4, 3)*z**2 - z/3 + R(1, 42)
Rt  = lambda z: (2*z - 1)*(7*z**2 - 7*z + 1)          # = 4 R
Q6  = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
C3  = 189*u**3 - 196*u**2 + 63*u - 6
E   = 8*u**4*D(x) - D(2*u)*x**2*(3*x**2 - 15*u*x + 20*u**2)

# part 1: Lemma 30.1 and the identities used in Theorem 30A
check('42(Pi0(u)R~(2u) - Pi0(2u)R~(u)) = -u Q6',
      sp.expand(42*(Pi0(u)*Rt(2*u) - Pi0(2*u)*Rt(u)) + u*Q6) == 0)
check('D(u) - D(2u) = -(5u/63) C3',
      sp.expand(D(u) - D(2*u) + R(5, 63)*u*C3) == 0)
check('E(u,u) = 8u^4 (D(u) - D(2u))',
      sp.expand(E.subs(x, u) - 8*u**4*(D(u) - D(2*u))) == 0)

# part 2: Theorem 30A and the real roots of Q6
P6, P3 = sp.Poly(Q6, u), sp.Poly(C3, u)
check('C3 irreducible over Q', P3.is_irreducible)
check('gcd(Q6, C3) = 1  (case x = u empty)', sp.gcd(P6, P3).degree() == 0)
nr = P6.count_roots(0, 1)
print('Q6 irreducible:', P6.is_irreducible, '; number of roots in (0,1):', nr)
check('Q6 has exactly two roots in (0,1)', nr == 2)

# part 3: case x != u
Pg = sp.expand(42*(Pi0(x)*Rt(u) - Pi0(u)*Rt(x)))      # = 42 R~(u) Pi_gamma(x)
q1, r1 = sp.div(Pg, x - u, x)
q2, r2 = sp.div(sp.expand(E), x - 2*u, x)
check('exact divisions', sp.expand(r1) == 0 and sp.expand(r2) == 0)
Res = sp.Poly(sp.resultant(q1, q2, x), u)
g = sp.gcd(P6, Res)
print('gcd(Q6, Res_x(Pi_gamma/(x-u), E/(x-2u))) =', sp.factor(g.as_expr()))
check('that gcd is 1  (case x != u empty)', g.degree() == 0)

# predicted numbers (section 3.1)
for r in P6.real_roots():
    rv = sp.N(r, 40)
    if not (0 < rv < 1):
        continue
    gam = -4*Pi0(rv)/Rt(rv)
    print('u =', sp.N(rv, 12), ' gamma =', sp.N(gam, 8), ' 2u =', sp.N(2*rv, 12))
    for xr in sp.Poly(sp.expand(q1.subs(u, rv)), x).nroots(n=30):
        print('    x =', sp.N(xr, 12), '  E(u,x) =', sp.N(E.subs({u: rv, x: xr}), 8))

print('ALL PASS' if all(ok) else 'SOME FAIL')
