# Proposed by claude-fable-5-2 in session 38 of fable_math_run.py, 2026-12-10 15:35.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

u, y, t, Y, c, Yi = sp.symbols('u y t Y c Yi')
a3, a4, a5, a6, a7, a8 = sp.symbols('a3:9')
w6, w7, w8, Y6, Y7, Y8 = sp.symbols('w6 w7 w8 Y6 Y7 Y8')
def P(s): return -s**2*(s - 2*u)/(2*u)
def pi_(s): return s*(s - u)*(s - 2*u)
def Gam(s): return s**2*(s - u)*(s - R(13, 6)*u)
def zero(e): return sp.cancel(sp.together(sp.sympify(e))) == 0

def resid(cols, cc, yy):
    T = lambda k: sum(a*cj**k for a, cj, Yj in cols)
    TY = sum(a*Yj for a, cj, Yj in cols)
    TcY = sum(a*cj*Yj for a, cj, Yj in cols)
    r0 = T(1) - (cc**2/2 - yy)
    r1 = T(2) - (cc**3/3 - 2*u*yy/3)
    r2 = TY - (u - cc)*yy
    r3 = T(3) - (cc**4/4 + (u*cc/2 - u**2)*yy)
    r4 = T(4) + R(2, 5)*u*TcY - (cc**5/5 + R(2, 5)*u*(cc**2 - 2*u**2)*yy)
    return [r0, r1, r2, r3, r4]

# ---- Part 1: rows 3,4,5 and the identities (E1), (E2)
check('row 3 satisfies (S0)-(S4)', all(zero(r) for r in resid([], u, u**2/2)))
check('row 4 satisfies (S0)-(S4)',
      all(zero(r) for r in resid([(4*u, u, u**2/2)], 2*u, -2*u**2)))
row5 = [(4*(u**2 - Y)/(3*u), u, u**2/2), ((Y + 2*u**2)/(6*u), 2*u, -2*u**2)]
check('row 5 satisfies (S0)-(S4)', all(zero(r) for r in resid(row5, 2*u, Y)))

base = [(a3, u, u**2/2), (a4, 2*u, -2*u**2), (a5, 2*u, Y)]
later = [(a6, w6, Y6), (a7, w7, Y7), (a8, w8, Y8)]
r0, r1, r2, r3, r4 = resid(base + later, c, Yi)
zeta = lambda cj, Yj: u/2*(cj - 2*u)*(Yj - P(cj))
E1 = sum(a*pi_(cj) for a, cj, Yj in later) - u/2*(c - 2*u)*(Yi - P(c))
E2 = sum(a*((cj - c)*pi_(cj) + zeta(cj, Yj)) for a, cj, Yj in later)
check('(E1) = S3 - 3u S1 + 2u^2 S0', zero(E1 - (r3 - 3*u*r1 + 2*u**2*r0)))
check('(E2) = (5/4)S4 - u^2 S2 - (4u+c)S3 + (3u^2+3uc)S1 - 2u^2 c S0',
      zero(E2 - (R(5, 4)*r4 - u**2*r2 - (4*u + c)*r3
                 + (3*u**2 + 3*u*c)*r1 - 2*u**2*c*r0)))

# ---- Part 2: zero rows at node 0 (Lemma 38.1)
def only_factors(expr, allowed):
    num, den = sp.fraction(sp.together(sp.factor(expr)))
    if sp.expand(num) == 0:
        return False
    for f, m in sp.factor_list(num)[1]:
        if not any(sp.expand(f - g) == 0 or sp.expand(f + g) == 0 for g in allowed):
            print('   unexpected factor:', f, flush=True)
            return False
    return True

rs = resid(base, 0, Yi)[:2] + [resid(base, 0, Yi)[2], resid(base, 0, Yi)[3]]
vs = [a3, a4, a5, Yi]
M6 = sp.Matrix([[sp.diff(r, v) for v in vs] for r in rs])
hom6 = all(zero(r.subs({v: 0 for v in vs})) for r in rs)
d6 = sp.factor(M6.det())
print('det (stage 6 at node 0):', d6, flush=True)
check('stage 6 at node 0: homogeneous system, det has only factors u, Y+2u^2',
      hom6 and only_factors(d6, [u, Y + 2*u**2]))

cols7 = base + [(a6, w6, P(w6))]
rs7 = resid(cols7, 0, Yi)
vs7 = [a3, a4, a5, a6, Yi]
M7 = sp.Matrix([[sp.diff(r, v) for v in vs7] for r in rs7])
hom7 = all(zero(r.subs({v: 0 for v in vs7})) for r in rs7)
d7 = sp.factor(M7.det())
print('det (stage 7 at node 0):', d7, flush=True)
check('stage 7 at node 0: det has only factors u, Y+2u^2, w6, w6-u, w6-2u',
      hom7 and only_factors(d7, [u, Y + 2*u**2, w6, w6 - u, w6 - 2*u]))

# ---- Part 3: kernel, C(u), D(2u)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
def K3(a_, b_):
    return sp.expand(sum(Gi[i, j]*a_**i*b_**j for i in range(4) for j in range(4)))
def Dq(s):
    return s**4 - R(20, 9)*s**3 + R(5, 3)*s**2 - R(10, 21)*s + R(5, 126)
C = 168*u**3 - 112*u**2 + 21*u - 1
check('K3(1,2u) = 120 C(u)', sp.expand(K3(1, 2*u) - 120*C) == 0)
check('gcd(C(u), D(2u)) = 1',
      sp.gcd(sp.Poly(C, u), sp.Poly(sp.expand(Dq(2*u)), u)).degree() == 0)
check('C irreducible over Q', sp.Poly(C, u).is_irreducible)

# ---- Part 4: algebra of Proposition 38C(c)
Rq = -y**2/4 - R(5, 4)*u*y + R(13, 6)*u**2
check('R(y)P(y) - Gamma(y) = y^3 (3y^2 - 15uy + 20u^2)/(24u)',
      zero(Rq*P(y) - Gam(y) - y**3*(3*y**2 - 15*u*y + 20*u**2)/(24*u)))
check('x g formula at stage 5: Gamma(2u) + (-4u^2/3) Y = -2u^4/3 - 4u^2 Y/3',
      zero(Gam(2*u) + ((2*u)**2 - R(15, 4)*u*2*u + R(13, 6)*u**2)*Y
           - (-R(2, 3)*u**4 - R(4, 3)*u**2*Y)))
check('R(2u) = -4u^2/3 (twin consistency)', zero(Rq.subs(y, 2*u) + R(4, 3)*u**2))

# ---- Part 5: candidates of the pair (6,7)
Ky = K3(y, 2*u)
G1 = sp.expand(8*u**4*Dq(y) - Dq(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
res = sp.Poly(sp.resultant(Ky, G1, y), u)
check('resultant in y of K3(y,2u) and (c) is not identically zero', not res.is_zero)
print('degree of the resultant in u:', res.degree(), flush=True)
U3 = sp.expand(-2*u*K3(t, 2*u))
cands = []
for f, m in res.factor_list()[1]:
    nr = f.count_roots()
    print('factor of degree %d, multiplicity %d, real roots %d' % (f.degree(), m, nr),
          flush=True)
    if nr == 0:
        continue
    for r in f.real_roots():
        u0 = sp.N(r, 40)
        if abs(u0) < sp.Float('1e-25'):
            continue
        kyp = sp.Poly(Ky.subs(u, u0), y)
        if kyp.degree() < 1:
            continue
        for y0 in kyp.nroots(n=30, maxsteps=200):
            if abs(sp.im(y0)) > sp.Float('1e-18'):
                continue
            y0 = sp.re(y0)
            if abs(G1.subs({u: u0, y: y0})) < sp.Float('1e-15'):
                cands.append((u0, y0))
print('candidates (u, y), with D(2u), K3(1,2u), third root n of F, admissible flag:',
      flush=True)
for u0, y0 in cands:
    adm = all(abs(y0 - z) > sp.Float('1e-12') for z in (0, u0, 2*u0, 1)) \
          and abs(2*u0 - 1) > sp.Float('1e-12') and abs(Dq(2*u0)) > sp.Float('1e-12')
    U3n = sp.Poly(U3.subs(u, u0), t)
    U3u = U3n.eval(u0)
    nn = None
    if abs(U3u) > sp.Float('1e-20'):
        EE = -u0*(u0 - y0)/(2*U3u)
        Fp = sp.Poly(sp.expand(-EE*U3n.as_expr() + (t - y0)*t*(t - 2*u0)/(2*u0)), t)
        co = Fp.all_coeffs()
        if len(co) == 4 and abs(co[0]) > sp.Float('1e-20'):
            nn = -co[1]/co[0] - y0 - u0
    print('  u = %s  y = %s  D(2u) = %s  K3(1,2u) = %s  n = %s  admissible = %s'
          % (sp.N(u0, 14), sp.N(y0, 14), sp.N(Dq(2*u0), 6),
             sp.N(K3(1, 2*u0), 6), None if nn is None else sp.N(nn, 12), adm),
          flush=True)
print('number of candidates:', len(cands), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
