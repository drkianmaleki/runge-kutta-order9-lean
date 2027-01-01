# Proposed by claude-fable-5-2 in session 100 of fable_math_run.py, 2026-12-16 12:55.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
x, u, y, Y, a53, a54 = sp.symbols('x u y Y a53 a54')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(e) == 0

q3 = u**2/(2*x); q4 = -2*u**2/x
beta = x**2 - 2*x*u/3
d1 = x**3 - x*u**2; d2 = x*u/2

def build(c5, a52, r53, r54):
    A = sp.zeros(5, 5)
    A[1, 0] = x
    A[2, 1] = q3; A[2, 0] = u - q3
    A[3, 1] = q4; A[3, 2] = 4*u; A[3, 0] = 2*u - q4 - 4*u
    A[4, 1] = a52; A[4, 2] = r53; A[4, 3] = r54; A[4, 0] = c5 - a52 - r53 - r54
    c = sp.Matrix([0, x, u, 2*u, c5])
    return A, c

def residuals(A, c):
    one = sp.ones(5, 1); e2 = sp.Matrix([0, 1, 0, 0, 0])
    pw = lambda k: c.applyfunc(lambda t: t**k)
    q = A*e2
    r = [A*one - c,
         A*c - pw(2)/2 + (x**2/2)*e2,
         A*pw(2) - pw(3)/3 + (x**3/3)*e2 - beta*q,
         A*q - (u*one - c).multiply_elementwise(q),
         A*pw(3) - pw(4)/4 + (x**4/4)*e2 - (d1*one + d2*c).multiply_elementwise(q)]
    return all(zero(v[i]) for v in r for i in range(5))

# Z1: rows 1..5 with c5 = 2u and the one-parameter row 5
A, c = build(2*u, Y/x, 4*u/3 - 4*Y/(3*u), u/3 + Y/(6*u))
out("Z1 rows 1-5 (c5 = 2u, Y free): tau = -(x^2/2)e2, d3 = alpha e2 + beta q, Aq = (u-c)q, d4 = -(x^4/4)e2 + (d1 + d2 c)q",
    residuals(A, c))

# Z2: general node y at stage 5
e1 = Y + u*a53 + 2*u*a54 - y**2/2
e2_ = x*Y + u**2*a53 + 4*u**2*a54 - y**3/3 - beta*Y/x
sol = sp.solve([e1, e2_], [a53, a54], dict=True)[0]
e3 = (a53*q3 + a54*q4 - (u - y)*Y/x).subs(sol)
e4 = (x**2*Y + u**3*a53 + 8*u**3*a54 - y**4/4 - (d1 + d2*y)*Y/x).subs(sol)
out("Z2 (3) = (2u-y)(y^2-2Y)/(2x); (4) = -(2u-y)(y^2(2u-y)-2uY)/4",
    zero(e3 - (2*u - y)*(y**2 - 2*Y)/(2*x))
    and zero(e4 + (2*u - y)*(y**2*(2*u - y) - 2*u*Y)/4)
    and zero(sol[a53] - (y**2/u - y**3/(3*u**2) - 4*Y/(3*u)))
    and zero(sol[a54] - (y**3/(6*u**2) - y**2/(4*u) + Y/(6*u))))

# Z3: off 2u, Y = y^2/2 and (4) leave y in {0, u}; both give a repeated row
e4s = sp.factor(e4.subs(Y, y**2/2))
ok3 = zero(e4s + (2*u - y)*y**2*(u - y)/4)
r0 = [sol[a53].subs({Y: 0, y: 0}), sol[a54].subs({Y: 0, y: 0})]
ru = [sol[a53].subs({Y: u**2/2, y: u}), sol[a54].subs({Y: u**2/2, y: u})]
ok3 = ok3 and all(zero(v) for v in r0 + ru) and zero((u**2/2)/x - q3)
out("Z3 y != 2u forces y^2 (u - y) = 0; y = 0 is the zero row (row 1), y = u is row 3", ok3)

# Z4: the family at y = 2u contains Simpson (Y = 0) and row 4 (Y = -2u^2)
s53 = sol[a53].subs(y, 2*u); s54 = sol[a54].subs(y, 2*u)
ok4 = zero(s53 - (4*u/3 - 4*Y/(3*u))) and zero(s54 - (u/3 + Y/(6*u)))
ok4 = ok4 and zero(s53.subs(Y, 0) - 4*u/3) and zero(s54.subs(Y, 0) - u/3) \
      and zero(2*u - 4*u/3 - u/3 - u/3)
ok4 = ok4 and zero(s53.subs(Y, -2*u**2) - 4*u) and zero(s54.subs(Y, -2*u**2))
out("Z4 at y = 2u: a53 = 4u/3 - 4Y/(3u), a54 = u/3 + Y/(6u); Y = 0 Simpson (u/3, 0, 4u/3, u/3); Y = -2u^2 is row 4", ok4)

# Z5: stage 6 (a54 plays the role of s = a64 + a65): Y = P(y) off 2u; weighted (Y = 0) forces y in {0, 2u}
P = y**2 - y**3/(2*u)
ok5 = zero(e4.subs(Y, P)) and zero(e4.subs(Y, 0) + y**2*(2*u - y)**2/4) \
      and zero(P - y**2*(2*u - y)/(2*u))
out("Z5 stage 6: (4) vanishes at Y = P(y) = y^2 - y^3/(2u); with Y = 0 it is -y^2 (2u-y)^2/4", ok5)

print("VERDICT: all checks exact (symbolic); this script checks algebra only and decides no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
