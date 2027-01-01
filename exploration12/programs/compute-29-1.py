# Proposed by claude-fable-5-2 in session 29 of fable_math_run.py, 2026-12-10 11:44.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

R = sp.Rational
u, x, t, s, psi, w, a76 = sp.symbols('u x t s psi w a76')
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def zero(e):
    return sp.cancel(sp.together(e)) == 0

def D(z):
    return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

def P(z):
    return -z**2*(z - 2*u)/(2*u)

def Gam(z):
    return z**2*(z - u)*(z - R(13, 6)*u)

def E(z):
    return 8*u**4*D(z) - D(2*u)*z**2*(3*z**2 - 15*u*z + 20*u**2)

# ---------- 1. rows 3..7 (columns off T only; stage data = (node, Y, G))
def row(cn, Y, xs, prev):
    S = lambda f: sum(xj*f(cj, Yj) for xj, (cj, Yj, Gj) in zip(xs, prev))
    U1 = Y + S(lambda c, y: c) - cn**2/2
    U2 = 2*u/3*Y + S(lambda c, y: c**2) - cn**3/3
    U4 = u*(2*u - cn)/2*Y + S(lambda c, y: c**3) - cn**4/4
    U3 = S(lambda c, y: y) - (u - cn)*Y
    G = S(lambda c, y: c*y)
    R5 = S(lambda c, y: c**4) + 2*u/5*G - 2*u/5*(cn**2 - 2*u**2)*Y - cn**5/5
    return [U1, U2, U4, U3], R5, G

st3 = (u, u**2/2, sp.Integer(0))

Y4, x43 = sp.symbols('Y4 x43')
eqs, R5, G = row(2*u, Y4, [x43], [st3])
sol = sp.solve(eqs[:2], [Y4, x43], dict=True)[0]
check('row 4: Y4 = -2u^2, a43 = 4u', zero(sol[Y4] + 2*u**2) and zero(sol[x43] - 4*u))
check('row 4: U4, U3, R5', all(zero(e.subs(sol)) for e in eqs[2:] + [R5]))
st4 = (2*u, sol[Y4], sp.cancel(G.subs(sol)))

x53, x54 = sp.symbols('x53 x54')
Y5 = psi*u**2
eqs, R5, G = row(2*u, Y5, [x53, x54], [st3, st4])
sol = sp.solve(eqs[:2], [x53, x54], dict=True)[0]
check('row 5 (twin): U4, U3, R5', all(zero(e.subs(sol)) for e in eqs[2:] + [R5]))
st5 = (2*u, Y5, sp.cancel(G.subs(sol)))

Y6, x63, x64, x65 = sp.symbols('Y6 x63 x64 x65')
eqs, R5, G = row(w, Y6, [x63, x64, x65], [st3, st4, st5])
sol = sp.solve(eqs, [Y6, x63, x64, x65], dict=True)[0]
G6 = sp.cancel(G.subs(sol))
check('row 6: Y6 = P(w), G6 = Gamma(w), R5',
      zero(sol[Y6] - P(w)) and zero(G6 - Gam(w)) and zero(R5.subs(sol)))
st6 = (w, sol[Y6], G6)

Y7, x73, x74, x75 = sp.symbols('Y7 x73 x74 x75')
eqs, R5, G = row(w, Y7, [x73, x74, x75, a76], [st3, st4, st5, st6])
sol = sp.solve(eqs, [Y7, x73, x74, x75], dict=True)[0]
Y7v = sp.cancel(sol[Y7]); G7 = sp.cancel(G.subs(sol)); rho7 = sp.cancel(Y7v - P(w))
check('row 7 with c7 = c6: R5 holds for every a76', zero(R5.subs(sol)))
check('row 7: (E1) a76 pi(w) = (u/2)(w-2u) rho7',
      zero(a76*w*(w - u)*(w - 2*u) - u/2*(w - 2*u)*rho7))
check('29B(b): G7 - G6 = -(w^2/4 + 5uw/4 - 13u^2/6) rho7',
      zero(G7 - G6 + (w**2/4 + 5*u*w/4 - R(13, 6)*u**2)*rho7))

F2, kap = sp.symbols('F2 kap')
sol6 = sp.solve([2*u*D(2*u) - F2*st4[1] - kap*st4[2],
                 2*u*D(2*u) - F2*st5[1] - kap*st5[2]], [F2, kap], dict=True)[0]
kv = sp.cancel(sol6[kap])
check('kappa = -3 D(2u)/u^3 and F(2u) = 4u^2 kappa/3',
      zero(kv + 3*D(2*u)/u**3) and zero(sol6[F2] - 4*u**2*kv/3))
Fw = (w*D(w) - kv*Gam(w))/P(w)
res7 = w*D(w) - Fw*Y7v - kv*G7
check('29B(d): sixth equation at stage 7 = -rho7 w E(u,w)/(8u^4 P(w))',
      zero(res7 + rho7*w*E(w)/(8*u**4*P(w))))
check('E(u,2u) = 0 and E(u,u) = 8u^4 (D(u) - D(2u))',
      zero(E(2*u)) and zero(E(u) - 8*u**4*(D(u) - D(2*u))))

# ---------- 2. the quasi-orthogonal quartic
def Pi0(z):
    return z**4 - 2*z**3 + R(4, 3)*z**2 - z/3 + R(1, 42)

def Rq(z):
    return (2*z - 1)*(7*z**2 - 7*z + 1)/4

I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
check('Pi0 orthogonal to cubics, R to quadratics, weight t(1-t)',
      all(I01(t*(1 - t)*t**n*Pi0(t)) == 0 for n in range(4)) and
      all(I01(t*(1 - t)*t**n*Rq(t)) == 0 for n in range(3)))
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
ratio = sp.cancel(K3*(t - s)/(Pi0(t)*Rq(s) - Pi0(s)*Rq(t)))
check('Christoffel-Darboux: K3(t,s)(t-s) = const*(Pi0(t)R(s) - Pi0(s)R(t))',
      ratio.free_symbols == set() and ratio != 0)
check('Pi0 and R coprime',
      sp.gcd(sp.Poly(num(Pi0(t)), t), sp.Poly(num(Rq(t)), t)).degree() == 0)

# ---------- 3. the decision for (P2)
Eu = sp.Poly(num(Pi0(u)*Rq(2*u) - Pi0(2*u)*Rq(u)), u)
while Eu.eval(0) == 0:
    Eu = sp.Poly(sp.cancel(Eu.as_expr()/u), u)
print('E_u =', sp.factor(Eu.as_expr()))
print('real roots of E_u:', [sp.N(r, 15) for r in Eu.real_roots()])

gam = -Pi0(u)/Rq(u)
Pig = lambda z: Pi0(z) + gam*Rq(z)

def roots01(g):
    return [] if g.degree() <= 0 else [r for r in g.real_roots() if 0 < sp.N(r, 30) < 1]

# case x = u (stage 8 at node u in (P2a))
g1 = sp.gcd(Eu, sp.Poly(num(D(u) - D(2*u)), u))
print('gcd, case x = u :', sp.factor(g1.as_expr()))
check('(P2), repeated node x = u: no real u in (0,1)', len(roots01(g1)) == 0)

# case x != u: x a root of Pi_gamma(x)/(x-u) and of E(u,x)/(x-2u)
q1, r1 = sp.div(num(Pi0(x)*Rq(u) - Pi0(u)*Rq(x)), x - u, x)
q2, r2 = sp.div(num(E(x)), x - 2*u, x)
check('exact divisions', sp.expand(r1) == 0 and sp.expand(r2) == 0)
Res = sp.Poly(sp.resultant(sp.expand(q1), sp.expand(q2), x), u)
g2 = sp.gcd(Eu, Res)
print('gcd, case x != u:', sp.factor(g2.as_expr()))
cand = roots01(g2)
for r in cand:
    r40 = sp.N(r, 40)
    for xr in sp.Poly(sp.expand(q1).subs(u, r40), x).nroots(n=30):
        print('   u =', sp.N(r40, 15), ' x =', sp.N(xr, 15), ' 2u =', sp.N(2*r40, 15),
              ' |E/(x-2u)| =', sp.N(abs(sp.expand(q2).subs({u: r40, x: xr})), 8))
check('(P2), repeated node x != u: no real u in (0,1) (if FAIL inspect the lines above)',
      len(cand) == 0)

# information for (P2a): relation (T6) in terms of Pi_gamma (same test as Script AD, case (A))
T6n = num(2*u*D(0)*sp.diff(Pig(t), t).subs(t, 2*u)
          - Pig(0)*sp.diff(t*D(t), t).subs(t, 2*u))
g3 = sp.gcd(Eu, sp.Poly(T6n, u))
print('gcd with (T6):', sp.factor(g3.as_expr()),
      ' real roots in (0,1):', [sp.N(r, 15) for r in roots01(g3)])

print('ALL PASS' if all(ok) else 'SOME FAIL')
