# Proposed by claude-fable-5-2 in session 162 of fable_math_run.py, 2026-12-27 23:33.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, s, y, g, x = sp.symbols('t s y g x')
# ---------- Part A: the commutator defect X(v) = A(Av + c*v) - c*Av (u = 1) ----------
pi = t*(t - 1)*(t - 2)
Z0 = sp.integrate(pi.subs(t, s), (s, 0, t))
H0 = sp.integrate(s*pi.subs(t, s), (s, 0, t))
J3 = sp.integrate(Z0.subs(t, s), (s, 0, t))
rep("A1 int Z0 + H0 = t Z0 and H0(2) = -4/15", sp.expand(J3 + H0 - t*Z0) == 0 and H0.subs(t, 2) == R(-4, 15))
n = 7
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = sp.Symbol('a%d%d' % (i + 1, j + 1))
c = sp.Matrix(sp.symbols('c1:8'))
v = sp.Matrix([0]*5 + list(sp.symbols('v6 v7')))
had = lambda p, q: sp.Matrix([p[i]*q[i] for i in range(n)])
X = (A*(A*v + had(c, v)) - had(c, A*v)).applyfunc(sp.expand)
rep("A2 v = 0 on stages <= 5: X(v) = 0 on stages <= 6 and X(v)_7 = a76 (c6 - c7) v6",
    all(X[i] == 0 for i in range(6)) and sp.expand(X[6] - A[6, 5]*(c[5] - c[6])*v[5]) == 0)
# ---------- Part B: rows at u = 1, T = {2}, psi = Y_5 = 0 ----------
Y, x3, x4, x5, x6 = sp.symbols('Y x3 x4 x5 x6')
P = lambda w: -w**2*(w - 2)/2
def rowsys(w, node6):      # (U1), (U2), (U4), (U3); columns 3 (node 1), 4, 5 (node 2), 6 (node6)
    m = x4 + x5
    return [Y + x3 + 2*m + node6*x6 - w**2/2,
            R(2, 3)*Y + x3 + 4*m + node6**2*x6 - w**3/3,
            (2 - w)/2*Y + x3 + 8*m + node6**3*x6 - w**4/4,
            (w - 1)*Y + (x3/2 - 2*x4 + 0*x5 + P(node6)*x6)]
sol = sp.solve([e.subs({Y: 0, x6: 0}) for e in rowsys(sp.Integer(2), g)], [x3, x4, x5], dict=True)
rep("B1 a row on columns 2..5 at node 2 with Y = 0 is row 5 = (0, 4/3, 1/3, 0)",
    len(sol) == 1 and sol[0] == {x3: R(4, 3), x4: R(1, 3), x5: 0}, str(sol))
V = sp.Matrix([[1, 2, g], [1, 4, g**2], [1, 8, g**3]])
rep("B2 det[(1,1,1),(2,4,8),(g,g^2,g^3)] = 2 g (g-1)(g-2)", sp.expand(V.det() - 2*g*(g - 1)*(g - 2)) == 0)
sol7 = sp.solve([e.subs(Y, 0) for e in rowsys(y, y)], [x3, x4, x5, x6], dict=True)
good = len(sol7) == 1
r7 = sol7[0] if good else {}
rep("B3 pattern (iii): row 7 (node y, Y_7 = 0) is unique, a76 = y(y-2)/(4(y-1))",
    good and sp.simplify(r7[x6] - y*(y - 2)/(4*(y - 1))) == 0)
if good:
    d7 = r7[x6]*y*pi.subs(t, y) - H0.subs(t, y)          # d at stage 7
    n5 = (R(4, 3) + 16*R(1, 3) - R(32, 5))/(-H0.subs(t, 2))   # d-coefficient of d_5, from stage 5
    e1 = r7[x3] + 16*(r7[x4] + r7[x5]) + y**4*r7[x6] - y**5/5 - n5*d7
    nq = (R(4, 3)*R(1, 2) + R(1, 3)*2*(-2))/(-H0.subs(t, 2))  # d-coefficient of A(cY), from stage 5
    e2 = r7[x3]/2 - 4*r7[x4] + y*P(y)*r7[x6] - nq*d7
    rep("B4 the level-5 conditions on row 7 from d_5 and A(cY) are identities (n = 1, n' = -5/2)",
        n5 == 1 and nq == R(-5, 2) and sp.simplify(e1) == 0 and sp.simplify(e2) == 0)
else:
    rep("B4 not applicable (B3 failed)", False)
# ---------- Part C: (TT) and the frame ----------
basis = [(t - 1)*t**k for k in range(3)]
ev = lambda z: [b.subs(t, z) for b in basis]
In = lambda z: [sp.integrate(b, (t, z, 1)) for b in basis]
det = sp.factor(sp.Matrix([ev(x), In(x), In(y)]).det())
tgt = (1 - x)**4*(y - x)**2*(1 - y)**2/24
rep("C1 on cubics vanishing at 1: det(ev_x, I_x, I_y) = +-(1-x)^4 (y-x)^2 (1-y)^2/24",
    sp.expand(det - tgt) == 0 or sp.expand(det + tgt) == 0, "det = %s" % det)
nodes = [R(0), R(1, 7), R(2, 5), R(3, 4), R(-1, 3), R(5, 9)]
w6 = [1/sp.prod([xi - xj for xj in nodes if xj != xi]) for xi in nodes]
mom = [sum(wi*xi**k for wi, xi in zip(w6, nodes)) for k in range(6)]
rep("C2 six-point measure 1/Pi': moments 0 for k <= 4 and 1 for k = 5 (one exact example)",
    mom[:5] == [0]*5 and mom[5] == 1)
if all(ok):
    print("VERDICT: the identities of Lemma 162.1, Remark 162.2 and part W-R8 are confirmed, EXACT "
          "(A2, B1-B4, C1 symbolic; C2 on one rational example).")
else:
    print("VERDICT: an identity FAILED; see the FAIL line.")
print("NOT tested: the hand arguments, and the inputs 13A, 26A, 27A, 152.1, 153A, (S1), (star), BW.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
