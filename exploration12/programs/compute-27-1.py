# Proposed by claude-fable-5-2 in session 27 of fable_math_run.py, 2026-12-10 11:18.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

a, v, w, T, psi, xi = sp.symbols('a v w T psi xi')
x2, x3, x4, y2, y3, y4, y5 = sp.symbols('x2 x3 x4 y2 y3 y4 y5')
R = sp.Rational
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def empty(polys, nz, gens):
    polys = [num(e) for e in polys]
    polys = [e for e in polys if e != 0]
    G = sp.groebner(polys + [num(1 - T*nz)], *gens, T, order='grevlex')
    return G.exprs == [1]

def build(nodes, rows):
    # rows[i-1] = entries of stage i+1 in columns 2, 3, ...; column 1 from the row sum
    n = len(nodes)
    c = sp.Matrix(nodes)
    A = sp.zeros(n, n)
    for i in range(1, n):
        r = rows[i - 1]
        for j, e in enumerate(r):
            A[i, j + 1] = e
        A[i, 0] = nodes[i] - sum(r)
    pw = lambda k: c.applyfunc(lambda z: z**k)
    tau = A*c - pw(2)/2
    q = A*tau
    Aq = A*q
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    g = A*sp.Matrix([c[i]*q[i] for i in range(n)])
    mu = d3[1]/tau[1]
    lam = (d3[2] - mu*tau[2])/q[2]
    th = (c[3] - c[2])*q[3]/Aq[3]
    z1 = d4[1]/tau[1]
    z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    def rel(i, inT):
        t = tau[i] - tau[1] if inT else tau[i]
        return [t, d3[i] - mu*tau[i] - lam*q[i],
                (c[i] - c[2])*q[i] - th*Aq[i],
                d4[i] - z1*tau[i] - z2*q[i] - z3*Aq[i]]
    return dict(tau=tau, q=q, g=g, th=th, z3=z3, rel=rel)

# ---------- part 1: general v, stage 5
p3 = 1/(2*a)
r4 = v**2*(3 - 2*v)/(2*a)
s4 = v**2*(v - 1)
nz = a*v*(v - 1)
g5 = [x2, x3, x4, a, v, w]

B = build([0, a, 1, v, w], [[], [p3], [r4, s4], [x2, x3, x4]])
check('data: tau_3 = tau_4 = 0, R3 at stage 4, theta, z3',
      num(B['tau'][2]) == 0 and num(B['tau'][3]) == 0
      and all(num(e) == 0 for e in B['rel'](3, False))
      and sp.simplify(B['th'] - (3 - 2*v)) == 0
      and sp.simplify(B['z3'] - (v - 1)/a) == 0)
E = B['rel'](4, False)
check('5 off T: x4 (w - v) = 0', empty(E, nz*x4*(w - v), g5))
check('5 off T: x4 != 0 forces v = 2', empty(E, nz*x4*(v - 2), g5))
check('5 off T: x4 = 0 forces w in {0, 1, v}', empty(E + [x4], nz*w*(w - 1)*(w - v), g5))
for wv, t2, t3, nm in ((0, 0, 0, 'row 1'), (1, p3, 0, 'row 3'), (v, r4, s4, 'row 4')):
    E0 = [e.subs(w, wv) for e in E] + [x4]
    check('5 off T: x4 = 0 gives ' + nm,
          empty(E0, nz*num(x2 - t2), g5[:5]) and empty(E0, nz*num(x3 - t3), g5[:5]))

B = build([0, a, 1, v, a], [[], [p3], [r4, s4], [x2, x3, x4]])
E = B['rel'](4, True)
gT = [x2, x3, x4, a, v]
check('5 in T: x4 != 0 forces v = 2', empty(E, nz*x4*(v - 2), gT))
check('5 in T: x4 != 0 forces a = 2', empty(E, nz*x4*(a - 2), gT))
check('5 in T: x4 = 0 is row 2', empty(E + [x4], nz*x2, gT) and empty(E + [x4], nz*x3, gT))

# ---------- part 2: v = 2, configuration (a) (twin), stage 6
row5 = [psi/a, 4*(1 - psi)/3, (psi + 2)/6]
head = [[], [p3], [-2/a, 4], row5]
g6 = [y2, y3, y4, y5, a, psi]
n6 = a*(psi + 2)

B = build([0, a, 1, 2, 2, a], head + [[y2, y3, y4, y5]])
check('(a) row 5 satisfies the relations', all(num(e) == 0 for e in B['rel'](4, False)))
check('(a) Lambda(g) = -a^2 (psi + 2)/6',
      sp.simplify(B['g'][3]*B['q'][4] - B['g'][4]*B['q'][3] + a**2*(psi + 2)/6) == 0)
E = B['rel'](5, True)
check('(a) 6 in T forces a = 2', all(empty(E, n6*(a - 2)*yy, g6) for yy in (y2, y3, y4, y5)))
E2 = [e.subs(a, 2) for e in E]
check('(a) 6 in T, a = 2: row (3 eta, -8 eta, eta, 0)',
      all(empty(E2, (psi + 2)*f, [y2, y3, y4, y5, psi]) for f in (y5, y2 - 3*y4, y3 + 8*y4)))

B = build([0, a, 1, 2, 2, w], head + [[y2, y3, y4, y5]])
E = B['rel'](5, False)
check('(a) 6 off T, w != 2: Y_6 = P(w)',
      empty(E, n6*(w - 2)*(2*a*y2 + w**2*(w - 2)), g6 + [w]))
check('(a) 6 off T, w = 2: a_65 = 0', empty([e.subs(w, 2) for e in E], n6*y5, g6))

# ---------- part 3: configuration (b) (locked, a = 2, stage 5 in T), stage 6
headb = [[], [R(1, 4)], [-1, 4], [3*xi, -8*xi, xi]]
gb = [y2, y3, y4, y5, xi]
B = build([0, 2, 1, 2, 2, 2], headb + [[y2, y3, y4, y5]])
check('(b) row 5 satisfies the relations', all(num(e) == 0 for e in B['rel'](4, True)))
check('(b) 6 in T: a_65 = 0', empty(B['rel'](5, True), xi*y5, gb))
check('(b) 6 off T at node 2: a_65 = 0', empty(B['rel'](5, False), xi*y5, gb))
B = build([0, 2, 1, 2, 2, w], headb + [[y2, y3, y4, y5]])
E = B['rel'](5, False)
check('(b) 6 off T, w != 2: unique row',
      empty(E, xi*(w - 2)*(4*(y2 + y5) + w**2*(w - 2)), gb + [w])
      and empty(E, xi*(w - 2)*(12*xi*y5 - w**2*(w - 1)*(w - 2)), gb + [w]))

print('ALL PASS' if all(ok) else 'SOME FAIL')
