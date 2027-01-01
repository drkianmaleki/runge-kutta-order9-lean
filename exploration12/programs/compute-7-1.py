# Proposed by claude-fable-5-2 in session 7 of fable_math_run.py, 2026-12-09 12:05.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

x, u, Y, w, s, t = sp.symbols('x u Y w s t')
R = sp.Rational
P = lambda v: -v**2*(v - 2*u)/(2*u)
pi = lambda v: v*(v - u)*(v - 2*u)

# ---------- part 1: rows 3..7 from first principles ----------
kap = x**2 - 2*x*u/3
gam = x**3 - x*u**2
eps = x*u/2
c = {1: sp.Integer(0), 2: x, 3: u, 4: 2*u, 5: 2*u, 6: w, 7: s}
a = {}                                   # a[i][j], 2 <= j < i (column 1 never enters)
q = {1: sp.Integer(0), 2: sp.Integer(0)}

def req(i, row):
    S = lambda f: sum(row[j]*f(j) for j in range(2, i))
    qi = row[2]
    return [S(lambda j: c[j]) - c[i]**2/2,
            S(lambda j: c[j]**2) - c[i]**3/3 - kap*qi,
            S(lambda j: c[j]**3) - c[i]**4/4 - (gam + eps*c[i])*qi,
            S(lambda j: q[j]) - (u - c[i])*qi]

def settle(i, row, unknowns, use):
    E = req(i, row)
    sol = sp.solve([E[k] for k in use], unknowns, dict=True)[0]
    row = {j: sp.simplify(sp.sympify(row[j]).subs(sol)) for j in row}
    print("row", i, "residuals:", [sp.simplify(e) for e in req(i, row)])
    a[i] = row
    q[i] = row[2]

A = lambda i, j: sp.Symbol('a%d_%d' % (i, j))
settle(3, {2: A(3, 2)}, [A(3, 2)], [0])
settle(4, {2: A(4, 2), 3: A(4, 3)}, [A(4, 2), A(4, 3)], [0, 1])
settle(5, {2: Y/x, 3: A(5, 3), 4: A(5, 4)}, [A(5, 3), A(5, 4)], [0, 1])
settle(6, {j: A(6, j) for j in range(2, 6)}, [A(6, j) for j in range(2, 6)], [0, 1, 2, 3])
print("x*q_4, x*q_6 - P(w):", sp.simplify(x*q[4]), sp.simplify(x*q[6] - P(w)))

d5 = lambda i, row: sum(row[j]*c[j]**4 for j in range(2, i)) - c[i]**5/5
g = lambda i, row: sum(row[j]*c[j]*q[j] for j in range(2, i))
lam = sp.simplify(-(q[5]*d5(4, a[4]) - q[4]*d5(5, a[5])) / (q[5]*g(4, a[4]) - q[4]*g(5, a[5])))
print("lambda =", lam, "(expected 2*u*x/5)")
G = lambda i, row: d5(i, row) + lam*g(i, row)
fexp = lambda v: x**4 + R(2, 5)*x*u*(v**2 - 2*u**2)
print("f checks (stages 3,4,5,6):",
      [sp.simplify(G(i, a[i])/q[i] - fexp(c[i])) for i in (3, 4, 5, 6)])

row7 = {j: A(7, j) for j in range(2, 7)}
E7 = req(7, row7)
sol7 = sp.solve(E7, [A(7, j) for j in range(2, 6)], dict=True)[0]
r7 = {j: sp.simplify(row7[j].subs(sol7)) for j in row7}
res5 = sp.factor(sp.simplify(G(7, r7) - fexp(s)*r7[2]))
print("row 7, (R5) residual:", res5)
print("row 7, Y_7 - P(s):", sp.factor(sp.simplify(x*r7[2] - P(s))))
print("row 7 at a_76 = 0:", {j: sp.factor(r7[j].subs(A(7, 6), 0)) for j in r7})

# ---------- part 2: the elimination (E1)/(E2), general u ----------
n = 3
r = sp.symbols('r1:%d' % (n + 1)); wj = sp.symbols('w1:%d' % (n + 1)); rho = sp.symbols('rho1:%d' % (n + 1))
a3, a4, a5, Yi = sp.symbols('a3 a4 a5 Yi')
nodes = [u, 2*u, 2*u] + list(wj)
Ys = [u**2/2, -2*u**2, Y] + [P(wj[k]) + rho[k] for k in range(n)]
co = [a3, a4, a5] + list(r)
S = lambda vec: sum(co[k]*vec[k] for k in range(len(co)))
Q1 = S(nodes) - (s**2/2 - Yi)
Q2 = S([v**2 for v in nodes]) - (s**3/3 - 2*u*Yi/3)
Q3 = S([v**3 for v in nodes]) - (s**4/4 + (u*s/2 - u**2)*Yi)
Q4 = S(Ys) - (u - s)*Yi
Q5 = S([nodes[k]**4 + R(2, 5)*u*nodes[k]*Ys[k] for k in range(len(co))]) \
     - (s**5/5 + R(2, 5)*u*(s**2 - 2*u**2)*Yi)
sol = sp.solve([Q1, Q2, Q4], [a3, a4, a5], dict=True)[0]
zeta = sum(r[k]*pi(wj[k]) for k in range(n))
print("E1 check:", sp.simplify(Q3.subs(sol) - (zeta - u*(s - 2*u)*(Yi - P(s))/2)))
E2 = sum(r[k]*(2*pi(wj[k])*(wj[k] - s) + u*(wj[k] - 2*u)*rho[k]) for k in range(n))
Ysol = P(s) + 2*zeta/(u*(s - 2*u))
print("E2 check, ratio (R5 residual)/E2:", sp.factor(sp.simplify(Q5.subs(sol).subs(Yi, Ysol)/E2)))

# ---------- part 3: U_3 and the nodes c_6, c_7 in (S1) ----------
T = sp.Symbol('tau')
k = sp.symbols('k0:5')
Ug = sum(k[j]*t**j for j in range(5))
eqs = [sp.integrate(Ug*t**j, (t, 0, 1)) - T**j for j in range(1, 5)] + [Ug.subs(t, 1)]
U = sp.expand(Ug.subs(sp.solve(eqs, k, dict=True)[0]))
U3 = sp.cancel(U/(t - 1)).subs(T, 2*u)
z = lambda v: 2*v - 1
p3 = lambda v: z(v)*(7*z(v)**2 - 3)
p4 = lambda v: 21*z(v)**4 - 14*z(v)**2 + 1
CD = sp.cancel((p4(t)*p3(2*u) - p3(t)*p4(2*u))/(t - 2*u))
print("U_3 / Christoffel-Darboux form:", sp.factor(sp.cancel(U3/CD)))
F1 = sp.expand(U3.subs(t, u)*P(t) - P(u)*U3)
Qd = sp.Poly(sp.numer(sp.together(sp.cancel(F1/(t - u)))), t)
print("quadratic for c_6, c_7:", sp.factor(Qd.as_expr()))
print("leading coefficient:", sp.factor(Qd.LC()), "| discriminant:", sp.factor(Qd.discriminant()))
print("values at t = 0, 2u, 1:", [sp.factor(Qd.as_expr().subs(t, v)) for v in (0, 2*u, 1)])
for u0 in [R(1, 20), R(1, 10), R(1, 8), R(1, 6), R(1, 5), R(3, 10), R(1, 3), R(2, 5), R(9, 20), R(3, 5)]:
    print("u =", u0, "roots:", [sp.N(z0, 12) for z0 in sp.Poly(Qd.as_expr().subs(u, u0), t).nroots()])
