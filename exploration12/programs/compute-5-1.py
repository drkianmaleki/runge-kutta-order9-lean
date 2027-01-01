# Proposed by claude-fable-5-2 in session 5 of fable_math_run.py, 2026-12-09 11:38.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
R = sp.Rational
x, u, v, w, Y, s = sp.symbols('x u v w Y s')

print("== Part 1: Lemma R by formulas (III), (IV) ==")
T3 = 3*(v-u)*w + v*(5*u-4*v); S3 = 3*w**2 - 4*w*(u+v) + 6*u*v
T4 = 3*u*w + v*(u-2*v);       S4 = 3*u*v - w*(2*v-u)
print("S3*T4 - S4*T3 =", sp.factor(S3*T4 - S4*T3))
a, b, Z = sp.symbols('a b Z')                 # a53, a54, Z = x*a52
q3 = u**2/(2*x); a43 = v**2*(v-u)/u**2; q4 = v**2*(3*u-2*v)/(2*x*u)
kap = x**2 - 2*x*u/3
ga, ep, b0, b1 = sp.symbols('ga ep b0 b1')
cst = sp.solve([x**3*q3 - u**4/4 - (ga+ep*u)*q3,
                x**3*q4 + u**3*a43 - v**4/4 - (ga+ep*v)*q4,
                b0 + b1*u,
                a43*q3 - (b0+b1*v)*q4], [ga, ep, b0, b1], dict=True)[0]
q5 = Z/x
e = [x*q5 + u*a + v*b - w**2/2,
     x**2*q5 + u**2*a + v**2*b - w**3/3 - kap*q5,
     x**3*q5 + u**3*a + v**3*b - w**4/4 - (ga+ep*w)*q5,
     a*q3 + b*q4 - (b0+b1*w)*q5]
ab = sp.solve(e[:2], [a, b], dict=True)[0]
r3 = sp.together(e[2].subs(cst).subs(ab)); r4 = sp.together(e[3].subs(cst).subs(ab))
III = Z*u*T3 - w**2*(3*u-2*v)*S3/2
IV = 2*u*Z*T4 - w**2*(3*u-2*v)*S4
print("(R3)/(III) =", sp.factor(sp.cancel(r3/III)))
print("(R4)/(IV)  =", sp.factor(sp.cancel(r4/IV)))

print("== Part 2: rows 3-6 of (alpha) and (R5) ==")
c = {1: sp.Integer(0), 2: x, 3: u, 4: 2*u, 5: 2*u, 6: w}
A = {3: {2: u**2/(2*x)},
     4: {2: -2*u**2/x, 3: 4*u},
     5: {2: Y/x, 3: 4*(u**2-Y)/(3*u), 4: (2*u**2+Y)/(6*u)}}
a65 = w**2*(w-u)*(w-2*u)/(2*u*(2*u**2+Y))
A[6] = {2: -w**2*(w-2*u)/(2*u*x), 3: w**2*(w-u)/(3*u**2),
        4: w**2*(w-u)/(12*u**2) - a65, 5: a65}
q = {2: sp.Integer(0)}
for i in (3, 4, 5, 6):
    q[i] = A[i][2]

def resid(i, row, qi):
    S = lambda f: sum(row[j]*f(j) for j in row)
    ci = c[i]
    return [S(lambda j: c[j]) - ci**2/2,
            S(lambda j: c[j]**2) - ci**3/3 - kap*qi,
            S(lambda j: c[j]**3) - ci**4/4 - (x**3 - x*u*(2*u-ci)/2)*qi,
            S(lambda j: q[j]) - (u-ci)*qi,
            S(lambda j: c[j]**4) - ci**5/5 - (x**4 + R(2, 5)*x*u*(ci**2-2*u**2))*qi
            + R(2, 5)*x*u*S(lambda j: c[j]*q[j])]

for i in (3, 4, 5, 6):
    print("stage", i, [sp.simplify(t) for t in resid(i, A[i], q[i])])

print("== Part 3: row 7 from (R1)-(R5), at x = u = 1 ==")
c[7] = s
un = sp.symbols('a72 a73 a74 a75 a76')
row7 = dict(zip(range(2, 7), un))
eq7 = [sp.together(t.subs({x: 1, u: 1})) for t in resid(7, row7, un[0])]
M = sp.Matrix([[sp.diff(t, z) for z in un] for t in eq7])
print("det =", sp.factor(M.det()))
sol7 = sp.solve(eq7, un, dict=True)
print("number of solutions:", len(sol7))
if sol7:
    for z in un:
        print(z, "=", sp.factor(sol7[0][z]))

print("== Part 4: the quartic U ==")
t, al = sp.symbols('t al')
k = sp.symbols('k0:5')
U = sum(k[i]*t**i for i in range(5))
eqU = [sp.integrate(U*t**j, (t, 0, 1)) - al**j for j in range(1, 5)] + [U.subs(t, 1)]
solU = sp.solve(eqU, k, dict=True)
print("solutions:", len(solU))
print("U(t; al) =", sp.factor(U.subs(solU[0])))
