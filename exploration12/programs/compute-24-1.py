# Proposed by claude-fable-5-2 in session 24 of fable_math_run.py, 2026-12-10 10:23.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from itertools import combinations

a, u, v, w, p, r, s, x2, x3, x4, X, Y = sp.symbols('a u v w p r s x2 x3 x4 X Y')
R = sp.Rational
z = lambda e: sp.simplify(e) == 0

def rows(a_, u_, v_, w_, p_, r_, s_):
    c = sp.Matrix([0, a_, u_, v_, w_])
    A = sp.zeros(5, 5)
    A[1, 0] = a_
    A[2, 0], A[2, 1] = u_ - p_, p_
    A[3, 0], A[3, 1], A[3, 2] = v_ - r_ - s_, r_, s_
    A[4, 0], A[4, 1], A[4, 2], A[4, 3] = w_ - x2 - x3 - x4, x2, x3, x4
    pw = lambda k: c.applyfunc(lambda t: t**k)
    tau = A*c - pw(2)/2
    q = A*tau
    return tau, q, A*q, A*pw(2) - pw(3)/3, A*pw(3) - pw(4)/4   # index i = stage i+1

# ---------- Part 1: Theorem 24A ----------
tau, q, Aq, d3, d4 = rows(a, u, v, w, p, r, s)
mu = sp.cancel(d3[1]/tau[1]); assert z(mu - 2*a/3)
lam = sp.cancel((d3[2] - mu*tau[2])/q[2])
assert z(lam - (-R(2, 3) + 2*u**2*(u - a)/(3*p*a**2)))
E4 = sp.cancel(d3[3] - mu*tau[3] - lam*q[3])
inT, outT = {u: a}, {p: u**2/(2*a)}
assert z(E4.subs(inT) - (2*s*a*p - v**2*(v - a))/3)
assert z(E4.subs(outT) - (2*a*r*(u - a) + s*u*(3*u - 2*a) - v**2*(v - a))/3)
assert z(E4.subs(outT).subs({s: 0, r: v**2/(2*a)}) - v**2*(u - v)/3)       # beta, 4 not in T
sub = {u: a, v: a, s: 0}
M3 = sp.Matrix([[tau[i].subs(sub) for i in (1, 2, 3)],
                [q[i].subs(sub) for i in (1, 2, 3)],
                [(tau[i]**2).subs(sub) for i in (1, 2, 3)]])
ratio = sp.cancel(M3.det()/(a**6*p*r*(r - p)))
print('beta determinant / (a^6 p r (r-p)) =', ratio); assert ratio.is_number and ratio != 0
s1 = sp.solve([E4.subs(inT), tau[3].subs(inT)], [r, s], dict=True)[0]      # alpha1
assert z(s1[s] - v**2*(v - a)/(2*a*p)) and z(s1[r] - v**2*(a + p - v)/(2*a*p))
assert z(q[3].subs(inT).subs(s1) - v**2*(2*v - 3*a)/4)
e2 = E4.subs(outT).subs(v, a)                                               # alpha2
r2 = sp.solve(e2, r)[0]
assert z((tau[3] - tau[1]).subs(outT).subs(v, a).subs(r, r2) + s*u**2/(2*(u - a)))
s3 = sp.solve([E4.subs(outT), tau[3]], [r, s], dict=True)[0]                # alpha3
assert z(s3[s] - v**2*(v - u)/u**2) and z(s3[r] - v**2*(3*u - 2*v)/(2*a*u))
print('Part 1 OK')

# ---------- Part 2: Theorem 24B ----------
ut = lambda t: sp.Matrix([[1, t + 1, t**2 + t + 1]])
g = lambda t: sp.Matrix([[R(1, 2), (2 + t)/3, (3 + 2*t + t**2)/4]])
assert z(sp.Matrix.vstack(ut(X), g(X), g(Y)).det() + (X - 1)*(X - Y)**2/24)
m = sp.Matrix.vstack(ut(X), g(Y))
m01 = m.extract([0, 1], [0, 1]).det(); m02 = m.extract([0, 1], [0, 2]).det()
Xs = sp.solve(m01, X)[0]
assert z(Xs - (2*Y + 1)/3) and z(m02.subs(X, Xs) - (1 - Y)**2/36)
print('Part 2 OK')

# ---------- Part 3: three-row test at stage 5 (a = 1) ----------
one = sp.Integer(1)
shapes = {
 'alpha1': dict(u=one, p=p, v=v, r=v**2*(1 + p - v)/(2*p), s=v**2*(v - 1)/(2*p)),
 'alpha2': dict(u=u, p=u**2/2, v=one, r=-s*u*(3*u - 2)/(2*(u - 1)), s=s),
 'alpha3': dict(u=u, p=u**2/2, v=v, r=v**2*(3*u - 2*v)/(2*u), s=v**2*(v - u)/u**2),
}
def test(name, d, member, extra=None):
    ww = one if member == 'in' else w
    tau, q, Aq, d3, d4 = rows(one, d['u'], d['v'], ww, d['p'], d['r'], d['s'])
    mu = d3[1]/tau[1]; lam = (d3[2] - mu*tau[2])/q[2]
    assert z(d3[3] - mu*tau[3] - lam*q[3])
    th = (d['v'] - d['u'])*q[3]/Aq[3]
    y2 = (tau[2]**2 - tau[1]*tau[2])/q[2]
    y3 = (tau[3]**2 - tau[1]*tau[3] - y2*q[3])/Aq[3]
    z1 = d4[1]/tau[1]; z2 = (d4[2] - z1*tau[2])/q[2]
    z3 = (d4[3] - z1*tau[3] - z2*q[3])/Aq[3]
    F1 = d3[4] - mu*tau[4] - lam*q[4]
    F2 = (ww - d['u'])*q[4] - th*Aq[4]
    F4 = d4[4] - z1*tau[4] - z2*q[4] - z3*Aq[4]
    num = lambda F: sp.expand(sp.numer(sp.together(F if extra is None else F.subs(extra))))
    print('---', name, 'stage 5', member, '' if extra is None else extra)
    if member == 'out':
        F3 = -y2*q[4] - y3*Aq[4]                       # tau_5 = 0 used
        L = []
        for F in (tau[4], F1, F2, F3, F4):
            n = num(F)
            if n == 0: continue
            P = sp.Poly(n, x2, x3, x4)
            assert P.total_degree() <= 1
            L.append([P.coeff_monomial(x2), P.coeff_monomial(x3), P.coeff_monomial(x4),
                      P.coeff_monomial(1)])
        Mx = sp.Matrix(L); print('equations:', Mx.rows)
        mins = [sp.factor(Mx.extract(list(cmb), [0, 1, 2, 3]).det())
                for cmb in combinations(range(Mx.rows), 4)]
        for mm in mins: print('  minor:', mm)
        if len(mins) > 1: print('  gcd of minors:', sp.factor(sp.gcd_list(mins)))
    else:
        F3 = tau[4]**2 - tau[1]*tau[4] - y2*q[4] - y3*Aq[4]
        Mx, rhs = sp.linear_eq_to_matrix([num(F1), num(F2), num(F4)], [x2, x3, x4])
        dd = sp.factor(Mx.det()); print('  det of linear part:', dd)
        if dd != 0:
            sol = Mx.LUsolve(rhs)
            F3s = F3 if extra is None else F3.subs(extra)
            res = sp.factor(sp.together(F3s.subs({x2: sol[0], x3: sol[1], x4: sol[2]})))
            print('  remaining condition (R4b):', res)
        else:
            print('  singular; rref:', sp.Matrix.hstack(Mx, rhs).applyfunc(sp.factor).rref())
for name, d in shapes.items():
    for member in ('out', 'in'):
        test(name, d, member)
test('alpha3', shapes['alpha3'], 'out', extra={v: 3*u/2})
print('Part 3 done')
