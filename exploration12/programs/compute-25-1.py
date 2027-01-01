# Proposed by claude-fable-5-2 in session 25 of fable_math_run.py, 2026-12-10 10:50.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from itertools import combinations

p, s, u, v, w, x2, x3, x4, T, t, Dp = sp.symbols('p s u v w x2 x3 x4 T t Dp')
a_, c_ = sp.symbols('a c')
X = [x2, x3, x4]
R = sp.Rational
h = R(1, 2)
ok = []

def check(name, cond):
    ok.append(bool(cond))
    print('PASS' if cond else 'FAIL', name)

def num(e):
    return sp.expand(sp.fraction(sp.cancel(sp.together(e)))[0])

def zero(M):
    return all(sp.simplify(e) == 0 for e in M)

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
    assert sp.simplify(d3[3] - mu*tau[3] - lam*q[3]) == 0      # (R3) at stage 4
    th = (v_ - u_)*q[3]/Aq[3]
    y2 = (tau[2]**2 - tau[1]*tau[2])/q[2]
    y3 = (tau[3]**2 - tau[1]*tau[3] - y2*q[3])/Aq[3]
    z1 = d4[1]/tau[1]
    z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    return dict(
        tau=num(tau[4]), q=num(q[4]), Aq=num(Aq[4]), d3=num(d3[4]), d4=num(d4[4]),
        R3=num(d3[4] - mu*tau[4] - lam*q[4]),
        R4a=num((w_ - u_)*q[4] - th*Aq[4]),
        R4b=num(tau[4]**2 - tau[1]*tau[4] - y2*q[4] - y3*Aq[4]),
        R4bL=num(y2*q[4] + y3*Aq[4]),
        D4=num(d4[4] - z1*tau[4] - z2*q[4] - z3*Aq[4]))

def lin(F, keys):
    return sp.linear_eq_to_matrix([F[k] for k in keys], X)

def minors(M, k):
    return [num(M.extract(list(rr), list(cc)).det())
            for rr in combinations(range(M.rows), k)
            for cc in combinations(range(M.cols), k)]

def trivial(polys, nz, gens):
    # True iff the polys have no common zero where nz != 0
    polys = [e for e in polys if e != 0]
    if not polys:
        return False
    return sp.groebner(polys + [1 - T*nz], *gens, T, order='grevlex').exprs == [1]

# ---------- A: shape (alpha1): c_3 = 1, stage 3 in T, stage 4 off T at node v
r1 = v**2*(1 + p - v)/(2*p)
s1 = v**2*(v - 1)/(2*p)
nz1 = p*(2*p - 1)*v*(v - 1)*(2*v - 3)

F = setup(1, v, 1, p, r1, s1)                       # A(i): stage 5 at node 1
M, rhs = lin(F, ('R3', 'R4a', 'D4'))
check('A(i) homogeneous, x2 free', zero(rhs) and zero(M[:, 0]))
check('A(i) x3 = x4 = 0', trivial(minors(M[:, 1:], 2), nz1, [p, v]))
e = F['R4b'].subs({x3: 0, x4: 0})
check('A(i) then x2 in {0, p}',
      e != 0 and sp.simplify(sp.diff(sp.cancel(e/(x2*(x2 - p))), x2)) == 0)

F = setup(1, v, v, p, r1, s1)                       # A(ii): stage 5 off T at node v
M, rhs = lin(F, ('tau', 'R3', 'R4a', 'D4'))
check('A(ii) row 4 solves', zero(M*sp.Matrix([r1, s1, 0]) - rhs))
mins = minors(M, 3)
check('A(ii) rank 3 unless v = 2', trivial(mins, nz1*(v - 2), [p, v]))
check('A(ii) rank 2 at v = 2',
      zero([m.subs(v, 2) for m in mins]) and not zero(minors(M.subs(v, 2), 2)))
dl = sp.Matrix([1 - 2/p, 2/p, -h])
check('A(ii) kernel at v = 2', zero(M.subs(v, 2)*dl))

F = setup(1, 2, 2, p, 2 - 2/p, 2/p)                 # the one-parameter row 5
row5 = sp.Matrix([2 - 2/p, 2/p, 0]) + Dp*dl
sub = dict(zip(X, row5))
check('A family solves all relations',
      zero([F[k].subs(sub) for k in ('tau', 'R3', 'R4a', 'R4b', 'D4')]))
check('A family: D = -2/3 kills D_4 at stage 5',
      zero([F[k].subs(sub).subs(Dp, -R(2, 3)) for k in ('q', 'Aq', 'd3', 'd4')]))
check('A family: D_4 alive at stage 5 otherwise',
      sp.simplify(F['q'].subs(sub).subs(Dp, 1)) != 0)

F = setup(1, v, w, p, r1, s1)                       # A(iii): off T, any node w
M, rhs = lin(F, ('tau', 'R3', 'R4a', 'R4bL', 'D4'))
check('A(iii) no row for w not in {0, v}',
      trivial(minors(M.row_join(rhs), 4), nz1*w*(w - v), [w, p, v]))
check('A(iii) w = 0 gives the zero row',
      zero(rhs.subs(w, 0)) and trivial(minors(M.subs(w, 0), 3), nz1, [p, v]))

# ---------- B: shape (alpha2): stage 3 off T at node u, stage 4 in T (c_4 = 1)
p2 = u**2/2
r2 = -s*u*(3*u - 2)/(2*(u - 1))
nz2 = s*u*(u - 1)*(s*u**2 + u - 1)                  # last factor: tau_4 != 0

F = setup(u, 1, 1, p2, r2, s)                       # B(i): stage 5 at node 1
M, rhs = lin(F, ('R3', 'R4a', 'D4'))
check('B(i) homogeneous, row 4 in kernel', zero(rhs) and zero(M*sp.Matrix([r2, s, 0])))
check('B(i) rank 2 unless u = 1/2', trivial(minors(M, 2), nz2*(2*u - 1), [s, u]))
e = sp.expand(sp.cancel(F['R4b'].subs({x2: t*r2, x3: t*s, x4: 0})))
check('B(i) on the kernel line: t(t - 1)',
      e != 0 and sp.simplify(sp.diff(sp.cancel(e/(t*(t - 1))), t)) == 0)

F = setup(h, 1, 1, R(1, 8), -s/4, s)                # B(i) at u = 1/2
M, rhs = lin(F, ('R3', 'R4a', 'D4'))
check('B(i) u = 1/2: rank 1', zero(rhs) and zero(minors(M, 2)) and not zero(M))
rel = {x2: -x3/4 + (s - 1)*x4}
check('B(i) u = 1/2: the linear relation',
      zero([F[k].subs(rel) for k in ('R3', 'R4a', 'D4')]))
P, Q = x3/4, s*x4
conic = (P + Q - h)*(P + Q) - (2 - s)*(Q - 2*P)/8
ratio = sp.cancel(F['R4b'].subs(rel)/conic)
check('B(i) u = 1/2: the conic', ratio != 0 and not (ratio.free_symbols & {x3, x4}))
row = {x2: R(1, 6) - 1/(3*s), x3: R(2, 3), x4: 1/(3*s)}
check('B(iii) the row with D_4 = 0 at u = 1/2, w = 1',
      zero([F[k].subs(row) for k in ('tau', 'q', 'Aq', 'd3', 'd4')]))

F = setup(u, 1, u, p2, r2, s)                       # B(ii): stage 5 off T at node u
M, rhs = lin(F, ('tau', 'R3', 'Aq', 'D4'))
check('B(ii) row 3 solves', zero(M*sp.Matrix([p2, 0, 0]) - rhs))
check('B(ii) rank 3: row 5 = row 3', trivial(minors(M, 3), nz2, [s, u]))

F = setup(u, 1, w, p2, r2, s)                       # B(iii): off T, any node w
M, rhs = lin(F, ('tau', 'R3', 'R4a', 'R4bL', 'D4'))
mins = minors(M.row_join(rhs), 4)
check('B(iii) a row needs u = 1/2', trivial(mins, nz2*w*(w - u)*(2*u - 1), [w, s, u]))
check('B(iii) a row needs w = 1', trivial(mins, nz2*w*(w - u)*(w - 1), [w, s, u]))
check('B(iii) w = 0 gives the zero row',
      zero(rhs.subs(w, 0)) and trivial(minors(M.subs(w, 0), 3), nz2, [s, u]))

# ---------- C: Lemma 25.1 and the quartic of Lemma 25.2
det = sp.Matrix([[a_, c_, w**2/2], [a_**2, c_**2, w**3/3], [a_**3, c_**3, w**4/4]]).det()
quad = 3*w**2 - 4*(a_ + c_)*w + 6*a_*c_
check('C determinant of Lemma 25.1', sp.expand(det - a_*c_*(c_ - a_)*w**2*quad/12) == 0)
check('C quadratic is a square for c = 2a',
      sp.expand(quad.subs(c_, 2*a_) - 3*(w - 2*a_)**2) == 0)
K = sum((2*k + 1)*(-1)**k*sp.legendre(k, 2*t - 1) for k in range(5))
check('C kernel property of K',
      all(sp.integrate(K*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5)))
Dq = sp.Poly(sp.expand(K/630), t)
check('C quartic D: monic, K(0) = 25, K(1) = 5, D(1/2) = 1/336, D(2) != 0, 4 roots in (0,1)',
      Dq.LC() == 1 and Dq.eval(0) == R(25, 630) and Dq.eval(1) == R(5, 630)
      and Dq.eval(h) == R(1, 336) and Dq.eval(2) != 0 and Dq.count_roots(0, 1) == 4)

print('ALL PASS' if all(ok) else 'SOME FAIL')
