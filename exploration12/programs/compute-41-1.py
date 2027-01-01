# Proposed by claude-fable-5-2 in session 41 of fable_math_run.py, 2026-12-10 16:17.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, s, u, w, x, c, Y5, rho, kap = sp.symbols('t s u w x c Y5 rho kappa')
a2, a3, a4, a5, a6 = sp.symbols('a2 a3 a4 a5 a6')
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def P(z): return -z**2*(z - 2*u)/(2*u)
def Gam(z): return z**2*(z - u)*(z - R(13, 6)*u)
def pi(z): return z*(z - u)*(z - 2*u)
Z = lambda e: sp.cancel(sp.together(e)) == 0

# ---- Part 1: kernel
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
def K3(a, b):
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
def KJ(a, b):
    z, zp = 2*a - 1, 2*b - 1
    return 6 + 30*z*zp + R(21, 4)*(5*z**2 - 1)*(5*zp**2 - 1) \
        + R(45, 4)*(7*z**3 - 3*z)*(7*zp**3 - 3*zp)
check('Jacobi form of K3', sp.expand(K3(t, s) - KJ(t, s)) == 0)
I01 = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))
check('(K2)', sp.expand(I01(t*(t - s)*K3(t, s)) + 126*D(s)) == 0)
tDp = sp.diff(s*D(s), s)
check('(K4)', sp.expand(K3(0, s)*tDp + D(0)*K3(s, s) + 5*K3(1, s)*D(s)) == 0)

# ---- Part 2: rows
q3, q4, q5 = u**2/(2*x), -2*u**2/x, Y5/x
def rels(row, cn, cs, qs):
    q = row.get(2, 0)
    A = lambda k: sum(v*cs[j]**k for j, v in row.items())
    g = sum(v*cs[j]*qs[j] for j, v in row.items())
    Aq = sum(v*qs[j] for j, v in row.items())
    return [A(1) - cn**2/2,
            A(2) - cn**3/3 - (x**2 - 2*x*u/3)*q,
            A(3) - cn**4/4 - (x**3 - x*u**2 + x*u*cn/2)*q,
            Aq - (u - cn)*q,
            A(4) - cn**5/5 - (x**4 + 2*x*u*(cn**2 - 2*u**2)/5)*q + 2*x*u*g/5], g
cs = {2: x, 3: u, 4: 2*u, 5: 2*u, 6: w}
qs = {2: 0, 3: q3, 4: q4, 5: q5, 6: P(w)/x}
row3 = {2: q3}
row4 = {2: q4, 3: 4*u}
row5 = {2: q5, 3: 4*(u**2 - Y5)/(3*u), 4: (Y5 + 2*u**2)/(6*u)}
for nm, rw, cn in (('3', row3, u), ('4', row4, 2*u), ('5', row5, 2*u)):
    check('row %s satisfies (R1)-(R5)' % nm, all(Z(e) for e in rels(rw, cn, cs, qs)[0]))
g4, g5 = rels(row4, 2*u, cs, qs)[1], rels(row5, 2*u, cs, qs)[1]

row = {2: a2, 3: a3, 4: a4, 5: a5, 6: a6}
r, g7 = rels(row, c, cs, qs)
sol = sp.solve([r[0], r[1], r[3]], [a3, a4, a5], dict=True)[0]
e3 = sp.cancel(sp.together(r[2].subs(sol)))
E1 = (u/2)*(c - 2*u)*(x*a2 - P(c)) - a6*pi(w)
k1 = sp.cancel(e3/E1)
print('INFO  (R3)/(E1) =', k1, flush=True)
check('(E1): (R3) is a nonzero constant times (E1)', k1.free_symbols == set() and k1 != 0)
a2s = sp.solve(E1, a2)[0]
e5 = sp.cancel(sp.together(r[4].subs(sol).subs(a2, a2s)))
k2 = sp.cancel(e5/(a6*pi(w)*(w - c)))
print('INFO  (R5)/(a6 pi(w)(w-c)) =', k2, flush=True)
check('(E2): (R5) is a nonzero constant times a6*pi(w)*(w-c)',
      k2.free_symbols == set() and k2 != 0)
gp = sp.cancel(sp.together((x*g7).subs(sol).subs(a6, 0).subs(a2, P(c)/x)))
check('unique-type row: x g = Gamma(c)', Z(gp - Gam(c)))
for nm, cn in (('u', u), ('0', sp.Integer(0))):
    rr = [e.subs(a6, 0).subs(c, cn) for e in r[:4]]
    so = sp.solve(rr, [a2, a3, a4, a5], dict=True)[0]
    target = {a2: q3 if nm == 'u' else 0, a3: 0, a4: 0, a5: 0}
    check('Lemma 41.1: row at node %s' % nm, all(Z(so[k] - target[k]) for k in target))

h = -w**2/4 - 5*u*w/4 + R(13, 6)*u**2
sub = {c: w, a2: (P(w) + rho)/x, a6: (u/2)*(w - 2*u)*rho/pi(w)}
rp = [e.subs(sub) for e in r]
gpair = g7.subs(sub)
solp = sp.solve([rp[0], rp[1], rp[3]], [a3, a4, a5], dict=True)[0]
check('pair row: (R3) and (R5) hold', Z(rp[2].subs(solp)) and Z(rp[4].subs(solp)))
check('pair row: x g = Gamma(w) + rho h(w)', Z((x*gpair).subs(solp) - Gam(w) - rho*h))
check('(Q): 3(hP - Gamma)/u^3 = w^3(3w^2-15uw+20u^2)/(8u^4)',
      Z(3*(h*P(w) - Gam(w))/u**3 - w**3*(3*w**2 - 15*u*w + 20*u**2)/(8*u**4)))

F, lam = sp.symbols('F lam')
tw = sp.solve([2*u*D(2*u) - F*(x*q4) - lam*x*g4,
               2*u*D(2*u) - F*(x*q5) - lam*x*g5], [F, lam], dict=True)[0]
check('twin: lambda_8 = -3D(2u)/u^3, f(2u) = -4D(2u)/u',
      Z(tw[lam] + 3*D(2*u)/u**3) and Z(tw[F] + 4*D(2*u)/u))
F0 = -4*D(2*u)/u
ft = F0 + (t - 2*u)*((F0 - 2*D(u)/u)/u + kap*(t - u))
Phi = t*D(t) - ft*P(t) + (3*D(2*u)/u**3)*Gam(t)
check('Phi vanishes at 0, u, 2u',
      Z(Phi.subs(t, 0)) and Z(Phi.subs(t, u)) and Z(Phi.subs(t, 2*u)))
L = sp.cancel(sp.together(Phi/(t*(t - u)*(t - 2*u))))
num, den = sp.fraction(L)
check('L is a polynomial in t of degree <= 2',
      t not in den.free_symbols and sp.Poly(num, t).degree() <= 2)
check("L(0) = D(0)/(2u^2), L(2u) = (tD)'(2u)/(2u^2)",
      Z(L.subs(t, 0) - D(0)/(2*u**2)) and
      Z(L.subs(t, 2*u) - tDp.subs(s, 2*u)/(2*u**2)))

# ---- Part 3: Case B
F6 = sp.Poly(K3(u, 2*u), u)
print('INFO  K3(u,2u) =', sp.factor(F6.as_expr()), flush=True)
rts = F6.real_roots()
print('INFO  real roots:', [sp.N(z_, 12) for z_ in rts], flush=True)
check('K3(u,2u) has exactly two distinct real roots, both in (0,1)',
      len(set(rts)) == 2 and all(0 < sp.N(z_) < 1 for z_ in rts))
G = sp.cancel((K3(w, 2*u) - K3(u, 2*u))/(w - u))
check('G = (K3(w,2u)-K3(u,2u))/(w-u) is a polynomial', sp.fraction(G)[1] == 1)
Q = sp.expand(8*u**4*D(w) - D(2*u)*w**2*(3*w**2 - 15*u*w + 20*u**2))
Q1 = sp.cancel(Q/(w - 2*u))
check('Q vanishes at the spurious root w = 2u', sp.fraction(Q1)[1] == 1)
S = sp.resultant(sp.expand(G), sp.expand(Q1), w)
gg = sp.gcd(F6, sp.Poly(S, u))
print('INFO  degree in u of Res_w(G,Q1):', sp.Poly(S, u).degree(), flush=True)
print('INFO  gcd(K3(u,2u), Res_w) =', gg.as_expr(), flush=True)
check('Case B: gcd is constant (no common solution of K3(u,2u), G, Q)',
      gg.degree() == 0 and S != 0)
gx = sp.gcd(F6, sp.Poly(189*u**3 - 196*u**2 + 63*u - 6, u))
check('gcd(K3(u,2u), 189u^3-196u^2+63u-6) is constant', gx.degree() == 0)
for z_ in sorted(set(rts), key=lambda v: sp.N(v)):
    un = sp.N(z_, 30)
    for wr in sp.Poly(sp.expand(G).subs(u, un), w).nroots(n=20):
        print('INFO  u = %s  w = %s  E = %s' %
              (sp.N(un, 8), sp.N(wr, 8), sp.N(Q.subs({u: un, w: wr}), 6)), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
