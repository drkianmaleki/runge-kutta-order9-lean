# Proposed by claude-fable-5-2 in session 31 of fable_math_run.py, 2026-12-10 12:07.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

R = sp.Rational
u, a, w, Y, al, sg, Y5, r, x2, x3, x4 = sp.symbols('u a w Y alpha sigma Y5 r x2 x3 x4')
ok = []

def check(name, cond):
    cond = bool(cond)
    ok.append(cond)
    print('PASS' if cond else 'FAIL', name)

def zero(M):
    return all(sp.simplify(e) == 0 for e in M)

kap = -2 + 4*u/(3*a)
bet = -2*a + 2*u**2/a
gam = -u/a

def head(c5, row5, aval=None):
    """5-stage head: nodes (0, a, u, 2u, c5); rows 2-4 of (alpha3); row5 = (a52, a53, a54)."""
    c = [0, a, u, 2*u, c5]
    A = sp.zeros(5, 5)
    A[1, 0] = a
    A[2, 1] = u**2/(2*a); A[2, 0] = u - A[2, 1]
    A[3, 1] = -2*u**2/a;  A[3, 2] = 4*u; A[3, 0] = 2*u - A[3, 1] - A[3, 2]
    A[4, 1], A[4, 2], A[4, 3] = row5
    A[4, 0] = c5 - sum(row5)
    if aval is not None:
        A = A.subs(a, aval); c = [sp.sympify(ci).subs(a, aval) for ci in c]
    return A, c

def vecs(A, c, T):
    n = len(c)
    pw = lambda k: sp.Matrix([ci**k for ci in c])
    tau = A*pw(1) - pw(2)/2
    q = A*tau
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    cq = sp.Matrix([c[i]*q[i] for i in range(n)])
    g = A*cq
    oneT = sp.Matrix([1 if i in T else 0 for i in range(n)])
    return tau, q, d3, d4, cq, g, oneT

# ---- part 1: constants of (alpha3) on the twin head (stage 5 off T, node 2u)
row5 = (Y5/a, 4*(u**2 - Y5)/(3*u), (Y5 + 2*u**2)/(6*u))
A, c = head(2*u, row5)
tau, q, d3, d4, cq, g, oneT = vecs(A, c, {1})
check('twin head: tau = -(a^2/2) 1_T', zero(tau + a**2/2*oneT))
check('twin head: d3 = -(a^3/3) 1_T + kappa q', zero(d3 + a**3/3*oneT - kap*q))
check('twin head: d4 = -(a^4/4) 1_T + (beta + gamma c) q',
      zero(d4 + a**4/4*oneT - sp.Matrix([(bet + gam*c[i])*q[i] for i in range(5)])))
check('twin head: A q = (u - c) q',
      zero(A*q - sp.Matrix([(u - c[i])*q[i] for i in range(5)])))
Lam = sp.factor(q[4]*g[3] - q[3]*g[4])
print('Lambda(g) on the twin =', Lam)
check('Lambda(g) = -a^2 u^4 (Y5 + 2u^2)/6',
      sp.simplify(Lam + a**2*u**4*(Y5 + 2*u**2)/6) == 0)

# ---- part 2: three-node closure (Lemma 31.1)
e1 = Y + u*al + 2*u*sg - w**2/2
e2 = R(2, 3)*u*Y + u**2*al + 4*u**2*sg - w**3/3
e4 = u*(2*u - w)/2*Y + u**3*al + 8*u**3*sg - w**4/4
Mx = sp.Matrix([[1, u, 2*u], [R(2, 3)*u, u**2, 4*u**2], [u*(2*u - w)/2, u**3, 8*u**3]])
check('closure determinant = u^4 (2u - w)', sp.expand(Mx.det() - u**4*(2*u - w)) == 0)
sol = sp.solve([e1, e2, e4], [Y, al, sg], dict=True)[0]
P = -w**2*(w - 2*u)/(2*u)
check('Y = P(w)', sp.simplify(sol[Y] - P) == 0)
check('alpha = w^2 (w-u)/(3u^2)', sp.simplify(sol[al] - w**2*(w - u)/(3*u**2)) == 0)
check('sigma = w^2 (w-u)/(12u^2)', sp.simplify(sol[sg] - w**2*(w - u)/(12*u**2)) == 0)
res = sp.factor(sol[al]*u**2/2 + sol[sg]*(-2*u**2) - (u - w)*sol[Y])
print('stage 5 off T, node w != 2u: residual of (Aq)_5 =', res)
check('that residual is w^2 (w-u)(w-2u)/(2u) up to sign',
      sp.simplify(res**2 - (w**2*(w - u)*(w - 2*u)/(2*u))**2) == 0)

# ---- part 3: stage 5 in T (node a): homogeneous system, a = 2u forced
A, c = head(a, (x2, x3, x4))
tau, q, d3, d4, cq, g, oneT = vecs(A, c, {1, 4})
eqs = [tau[4] + a**2/2,
       d3[4] + a**3/3 - kap*q[4],
       d4[4] + a**4/4 - (bet + gam*a)*q[4]]
J = sp.Matrix(eqs).jacobian([x2, x3, x4])
check('system for a T-stage at position 5 is homogeneous',
      all(sp.simplify(e.subs({x2: 0, x3: 0, x4: 0})) == 0 for e in eqs))
dJ = sp.factor(J.det())
print('its determinant =', dJ)
check('determinant vanishes iff a = 2u (a, u != 0)',
      sp.simplify(dJ.subs(a, 2*u)) == 0 and sp.simplify(sp.cancel(dJ/(a - 2*u))).subs({a: 1, u: 1}) != 0)

A, c = head(a, (3*r, -8*r, r), aval=2*u)
tau, q, d3, d4, cq, g, oneT = vecs(A, c, {1, 4})
k2, b2, g2 = [e.subs(a, 2*u) for e in (kap, bet, gam)]
check('T-row: tau_5 = -a^2/2', sp.simplify(tau[4] + 2*u**2) == 0)
check('T-row: d3 = -(a^3/3) 1_T + kappa q', zero(d3 + (2*u)**3/3*oneT - k2*q))
check('T-row: d4 = -(a^4/4) 1_T + (beta + gamma c) q',
      zero(d4 + (2*u)**4/4*oneT - sp.Matrix([(b2 + g2*c[i])*q[i] for i in range(5)])))
check('T-row: A q = (u - c) q',
      zero(A*q - sp.Matrix([(u - c[i])*q[i] for i in range(5)])))
check('T-row: g_2 = q_2 = 0', sp.simplify(g[1]) == 0 and sp.simplify(q[1]) == 0)
f2u = sp.simplify(g[3]/q[3])                 # forced value of f(2u) from stage 4
resid = sp.factor(g[4] - f2u*q[4])           # stage 5, with alpha = 0 from stage 2
print('T-row: f(2u) =', f2u, '; residual at stage 5 =', resid)
check('T-row: residual = 2 r u^4 (nonzero)', sp.simplify(resid - 2*r*u**4) == 0)

print('ALL PASS' if all(ok) else 'SOME FAIL')
