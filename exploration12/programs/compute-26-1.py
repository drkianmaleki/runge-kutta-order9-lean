# Proposed by claude-fable-5-2 in session 26 of fable_math_run.py, 2026-12-10 11:03.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

p, s, u, v, w, x2, x3, x4, T, mm = sp.symbols('p s u v w x2 x3 x4 T mm')
a_, c_ = sp.symbols('a c')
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

def setup(u_, v_, w_, p_, r_, s_):
    # c_2 = 1; stage i has index i-1; row 5 = (w - x2 - x3 - x4, x2, x3, x4)
    c = sp.Matrix([0, 1, u_, v_, w_])
    A = sp.zeros(5, 5)
    A[1, 0] = 1
    A[2, 0], A[2, 1] = u_ - p_, p_
    A[3, 0], A[3, 1], A[3, 2] = v_ - r_ - s_, r_, s_
    A[4, 0], A[4, 1], A[4, 2], A[4, 3] = w_ - x2 - x3 - x4, x2, x3, x4
    pw = lambda k: c.applyfunc(lambda z: z**k)
    tau = A*c - pw(2)/2
    q = A*tau
    Aq = A*q
    d3 = A*pw(2) - pw(3)/3
    d4 = A*pw(3) - pw(4)/4
    mu = d3[1]/tau[1]
    lam = (d3[2] - mu*tau[2])/q[2]
    th = (v_ - u_)*q[3]/Aq[3]
    y2 = (tau[2]**2 - tau[1]*tau[2])/q[2]
    y3 = (tau[3]**2 - tau[1]*tau[3] - y2*q[3])/Aq[3]
    z1 = d4[1]/tau[1]
    z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    F = dict(tau=tau[4], q=q[4], Aq=Aq[4], d3=d3[4], d4=d4[4],
             R3=d3[4] - mu*tau[4] - lam*q[4],
             R4a=(w_ - u_)*q[4] - th*Aq[4],
             R4b=tau[4]**2 - tau[1]*tau[4] - y2*q[4] - y3*Aq[4],
             D4=d4[4] - z1*tau[4] - z2*q[4] - z3*Aq[4])
    G = dict(tau3=tau[2], tau4=tau[3], R3at4=d3[3] - mu*tau[3] - lam*q[3],
             th=th, y2=y2, y3=y3, z3=z3, lam=lam)
    return F, G

# ---------- Lemma 26.1
det = sp.Matrix([[a_, c_, w**2/2], [a_**2, c_**2, w**3/3], [a_**3, c_**3, w**4/4]]).det()
quad = 3*w**2 - 4*(a_ + c_)*w + 6*a_*c_
check('L26.1 determinant', sp.expand(det - a_*c_*(c_ - a_)*w**2*quad/12) == 0)
check('L26.1 discriminant', sp.expand(sp.discriminant(quad, w) - 8*(2*a_ - c_)*(a_ - 2*c_)) == 0)
check('L26.1 double roots', sp.expand(quad.subs(c_, 2*a_) - 3*(w - 2*a_)**2) == 0
      and sp.expand(quad.subs(c_, a_/2) - 3*(w - a_)**2) == 0)
check('L26.1 one node: w = 0',
      empty([mm*a_ - w**2/2, mm*a_**2 - w**3/3, mm*a_**3 - w**4/4], a_*w, [mm, a_, w]))

# ---------- shape (alpha1): c_3 = 1, stage 4 off T at node v
r1 = v**2*(1 + p - v)/(2*p)
s1 = v**2*(v - 1)/(2*p)
n1 = p*v*(v - 1)
g = [x2, x3, x4, p, v]

F, G = setup(1, v, 1, p, r1, s1)                      # stage 5 at node a = 1
check('a1 data: tau_4 = 0, R3 at stage 4', num(G['tau4']) == 0 and num(G['R3at4']) == 0)
check('a1 constants theta, y2, z3',
      sp.simplify(G['th'] + (2*v - 3)) == 0 and sp.simplify(G['y2'] - (1 - 2*p)) == 0
      and sp.simplify(G['z3'] - (v - 1)) == 0)
check('a1 support factor',
      sp.simplify(G['y2']*G['th'] + G['y3']*(c_ - 1) - (1 - 2*p)*(2*v - 3)*(c_ - v)/(v - 1)) == 0)
E = [F[k] for k in ('R3', 'R4a', 'D4', 'R4b')]
check('a1 step 1: x3 = 0', empty(E, n1*x3, g))
check('a1 step 1: x4 = 0', empty(E, n1*x4, g))
check('a1 step 1: x2 in {0, p}', empty(E, n1*x2*(x2 - p), g))

F, G = setup(1, v, v, p, r1, s1)                      # stage 5 at node v
E = [F[k] for k in ('tau', 'R3', 'R4a', 'D4')]
check('a1 step 2: x4 = 0 unless v = 2', empty(E, n1*(v - 2)*x4, g))
check('a1 step 2: x4 = 0 gives row 4',
      empty(E + [x4], n1*num(x3 - s1), g) and empty(E + [x4], n1*num(x2 - r1), g))

F, G = setup(1, v, w, p, r1, s1)                      # dead stage 5 at node w
E = [F[k] for k in ('tau', 'd3', 'd4', 'q', 'Aq')]
check('a1 step 3: no dead stage at w not in {0, v}', empty(E, n1*w*(w - v), g + [w]))
E0 = [e.subs(w, 0) for e in E]
check('a1 step 3: dead at node 0 is the zero row', all(empty(E0, n1*xx, g) for xx in (x2, x3, x4)))

v0 = R(3, 2)                                          # sub-case v = 3a/2
F, G = setup(1, v0, w, p, r1.subs(v, v0), s1.subs(v, v0))
check('a1 step 4: theta = y3 = 0 at v = 3/2', sp.simplify(G['th']) == 0 and sp.simplify(G['y3']) == 0)
E = [F[k] for k in ('tau', 'q', 'R3', 'D4')]
check('a1 step 4: no stage 5 at w not in {0, 3/2}', empty(E, p*w*(2*w - 3), [x2, x3, x4, p, w]))

# ---------- shape (alpha2): stage 3 off T at node u, stage 4 in T (c_4 = 1)
p2 = u**2/2
r2 = -s*u*(3*u - 2)/(2*(u - 1))
n2 = s*u*(u - 1)
g = [x2, x3, x4, s, u]

F, G = setup(u, 1, u, p2, r2, s)                      # stage 5 at node u
check('a2 data', num(G['tau3']) == 0 and num(G['R3at4']) == 0 and sp.simplify(G['y2']) == 0
      and sp.simplify(G['th'] - (3*u - 2)/u) == 0
      and sp.simplify(G['lam'] - (4*u - 6)/3) == 0
      and sp.simplify(G['y3'] - 2*G['tau4']/(u - 1)) == 0
      and sp.simplify(G['z3'] + (u - 1)) == 0)
E = [F[k] for k in ('tau', 'Aq', 'R3', 'D4')]
check('a2 step 1: row 5 = row 3',
      empty(E, n2*x3, g) and empty(E, n2*x4, g) and empty(E, n2*(2*x2 - u**2), g))

F, G = setup(u, 1, w, p2, r2, s)                      # dead stage 5 at node w
E = [F[k] for k in ('tau', 'd3', 'd4', 'q', 'Aq')]
check('a2 step 2: no dead stage at w not in {0, u, 1}', empty(E, n2*w*(w - u)*(w - 1), g + [w]))
E0 = [e.subs(w, 0) for e in E]
check('a2 step 2: dead at node 0 is the zero row', all(empty(E0, n2*xx, g) for xx in (x2, x3, x4)))

F, G = setup(u, 1, 1, p2, r2, s)                      # stage 5 at node a = 1
E = [F[k] for k in ('R3', 'R4a', 'D4', 'R4b')]
comb = sp.cancel(R(3, 4)*F['R3'] - F['R4a'])
check('a2 step 3: (3a/4) F1 - F2 = s (2u - 1) x4', sp.simplify(comb - s*(2*u - 1)*x4) == 0)
check('a2 step 3: x4 = 0 unless u = 1/2', empty(E, n2*(2*u - 1)*x4, g))
check('a2 step 3: then row 2 or row 4',
      empty(E + [x4], n2*x3*(x3 - s), g)
      and empty(E + [x4, x3], n2*x2, g)
      and empty(E + [x4, x3 - s], n2*num(x2 - r2), g))

print('ALL PASS' if all(ok) else 'SOME FAIL')
