# Proposed by claude-fable-5-2 in session 80 of fable_math_run.py, 2026-12-11 17:27.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve, sqrt as msqrt

mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, s, x, Y, W, V1, V2, v = sp.symbols('t u s x Y W V1 V2 v')
R = sp.Rational
def Dq(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def pi_(z): return z*(z - u)*(z - 2*u)
def P(z): return -z**2*(z - 2*u)/(2*u)
G0 = sp.integrate(sp.expand(pi_(t)), (t, 0, s))
G1 = sp.integrate(sp.expand(t*pi_(t)), (t, 0, s))

# ---------- A: algebra of 80.1, 80A, 80.2 ----------
q3, q4, a43 = u**2/(2*x), -2*u**2/x, 4*u
k2 = x*(x - 2*u/3)
def xi(z): return x**3 - u**2*x + u*x*z/2
chk = [q3*x - u**2/2, q4*x + a43*u - 2*u**2,
       q3*x**2 - u**3/3 - k2*q3, q4*x**2 + a43*u**2 - (2*u)**3/3 - k2*q4,
       q3*x**3 - u**4/4 - xi(u)*q3, q4*x**3 + a43*u**3 - (2*u)**4/4 - xi(2*u)*q4]
out("A1 rows 3,4: A c^2 - c^3/3 = x(x-2u/3) q, A c^3 - c^4/4 = (x^3-u^2 x+uxc/2) q",
    all(sp.simplify(e) == 0 for e in chk))
lhs = G0 + (xi(s) - 3*u*k2 - pi_(x))*Y/x
rhs = (u/2)*(s - 2*u)*(Y - P(s))
out("A2 (E_0): sum_{j>=6} a_ij pi(c_j) = (u/2)(c-2u)(Y-P(c))", sp.simplify(lhs - rhs) == 0)
out("A3 G_1(2u) = -4u^5/15 and P(u) = u^2/2",
    sp.simplify(G1.subs(s, 2*u) + 4*u**5/15) == 0 and sp.simplify(P(u) - u**2/2) == 0)
nu = 2*u**4/(15*Dq(2*u))
FI = 8*u**4*Dq(s) - Dq(2*u)*s**2*(3*s**2 - 15*u*s + 20*u**2)
caseI = G1 + (u/2)*s*(s - 2*u)*P(s) + nu*s*Dq(s)
out("A4 case (I): row 6 of (E_1) with lambda(N) = uN/2 equals N*F_I/(60 D(2u))",
    sp.simplify(caseI - s*FI/(60*Dq(2*u))) == 0)
Theta0 = sp.simplify((G1 + nu*s*Dq(s)).subs(s, 2*u))
out("A5 Theta(2u) = 0 by the choice of nu", Theta0 == 0)
I2 = sp.integrate(sp.expand(-v*(W - v)), (v, 0, W))
I3 = sp.integrate(sp.expand(-v*(V1 - v)*(V2 - v)), (v, 0, W))
out("A6 I_y((t-1)(t-y)) = -W^3/6; I_y((t-1)(t-n1)(t-n2)) = -(W^2/12)(6V1V2-4(V1+V2)W+3W^2)",
    sp.simplify(I2 + W**3/6) == 0 and
    sp.simplify(I3 + W**2*(6*V1*V2 - 4*(V1 + V2)*W + 3*W**2)/12) == 0)

# ---------- B: node sets (79.2) and the tests of Theorem 80A ----------
g = t*(t - 1)*(t - u)*(t - 2*u)
m = [sp.expand(sp.integrate(sp.expand(g*t**j), (t, 0, 1))) for j in range(5)]
H = sp.Matrix([[m[2], m[1], m[0]], [m[3], m[2], m[1]], [m[4], m[3], m[2]]])
num = sp.expand(sp.numer(sp.together(sp.expand(H.det()))))
out("B1 the quadrature determinant in u is not identically zero", num != 0)
print("determinant:", sp.factor(num), flush=True)
d2 = sp.expand(m[0]*m[2] - m[1]**2)
q2 = sp.expand(d2*s**2 - (m[0]*m[3] - m[1]*m[2])*s + (m[1]*m[3] - m[2]**2))
resI = sp.resultant(sp.expand(FI), q2, s)
gI = sp.gcd(sp.Poly(resI, u), sp.Poly(num, u))
print("exact: gcd(Res_s(F_I, node quadratic), determinant) =", sp.factor(gI.as_expr()),
      " (roots of this gcd are the only possible case-(I) survivors)", flush=True)

def Dn(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
def G1n(z, a): return z**5/5 - 3*a*z**4/4 + 2*a**2*z**3/3
def TI(a, Nn): return 8*a**4*Dn(Nn) - Dn(2*a)*Nn**2*(3*Nn**2 - 15*a*Nn + 20*a**2)
def Rf(z, a):
    nun = 2*a**4/(15*Dn(2*a))
    return 2*a*(G1n(z, a) + nun*z*Dn(z))/(z**2*(z - 2*a)**2)
def TII(a, n1, n2):
    return (n1 - a)*(Rf(n2, a) - Rf(a, a)) - (n2 - a)*(Rf(n1, a) - Rf(a, a))

tol = mpf(10)**(-25)
sets, survivors, clean = 0, 0, True
if num != 0:
    roots = sp.real_roots(sp.Poly(sp.sqf_part(num), u))
    print("real roots u:", [sp.N(r, 15) for r in roots], flush=True)
    for r in roots:
        u0 = mpf(str(sp.N(r, 60)))
        if abs(u0) < tol or abs(2*u0 - 1) < tol or abs(u0 - 1) < tol:
            print("  u =", mp.nstr(u0, 12), ": u, 2u collide with 0 or 1, excluded", flush=True)
            continue
        mm = [mpf(str(sp.N(mj.subs(u, r), 60))) for mj in m]
        dd = mm[0]*mm[2] - mm[1]**2
        if abs(dd) < tol:
            print("  u =", mp.nstr(u0, 15), ": 2x2 minor vanishes: INSPECT", flush=True)
            clean = False
            continue
        e1 = (mm[0]*mm[3] - mm[1]*mm[2])/dd
        e2 = (mm[1]*mm[3] - mm[2]**2)/dd
        disc = e1**2 - 4*e2
        if disc < 0:
            print("  u =", mp.nstr(u0, 15), ": N, n_4 complex, not admissible", flush=True)
            continue
        n1, n2 = (e1 + msqrt(disc))/2, (e1 - msqrt(disc))/2
        nodes = [mpf(0), u0, 2*u0, n1, n2, mpf(1)]
        if min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) < tol:
            print("  u =", mp.nstr(u0, 15), ": two nodes coincide, not admissible:",
                  [mp.nstr(z, 12) for z in nodes], flush=True)
            continue
        V = matrix(6, 6); rhsv = matrix(6, 1)
        for k in range(6):
            rhsv[k] = mpf(1)/(k + 1)
            for i in range(6):
                V[k, i] = nodes[i]**k
        w = lu_solve(V, rhsv)
        rmax = max(abs(sum(w[i]*nodes[i]**k for i in range(6)) - mpf(1)/(k + 1))
                   for k in range(6, 9))
        sets += 1
        print("  NODE SET", sets, ": 0, u, 2u, n1, n2, 1 =", [mp.nstr(z, 15) for z in nodes],
              flush=True)
        print("    weights:", [mp.nstr(w[i], 10) for i in range(6)], " degree-8 residual:",
              mp.nstr(rmax, 3), " D(2u) =", mp.nstr(Dn(2*u0), 10), flush=True)
        if rmax > tol or abs(Dn(2*u0)) < tol or min(abs(w[i]) for i in range(6)) < tol:
            print("    rule residual, D(2u) or a weight is zero: INSPECT", flush=True)
            clean = False
        tests = [("(I) with N = n1", TI(u0, n1)), ("(I) with N = n2", TI(u0, n2)),
                 ("(II)", TII(u0, n1, n2))]
        for name, val in tests:
            hit = abs(val) < tol
            print("    test", name, "=", mp.nstr(val, 12), " SURVIVOR" if hit else "", flush=True)
            if hit:
                survivors += 1
out("B2 no degenerate root or node set needs inspection", clean)
print("admissible real node sets:", sets, "; surviving (set, case) combinations:", survivors,
      flush=True)
out("B3 no node set passes test (I) or test (II): (Xak4) with b_1 != 0 is empty", survivors == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
