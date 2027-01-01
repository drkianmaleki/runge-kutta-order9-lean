# Proposed by claude-fable-5-2 in session 58 of fable_math_run.py, 2026-12-11 11:45.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t = sp.symbols('t')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
I01 = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))

# 1. Radau facts
check('int K = 1, K(0) = 25, K(1) = 5',
      I01(K) == 1 and K.subs(t, 0) == 25 and K.subs(t, 1) == 5)
check('t*D is orthogonal to P_3', all(I01(t*D*t**k) == 0 for k in range(4)))
check('t*D is not orthogonal to t^4', I01(t*D*t**4) != 0)
rts = sp.real_roots(sp.Poly(126*D, t))
check('D has four real roots, all in (0,1)',
      len(rts) == 4 and all(0 < sp.N(r, 30) < 1 for r in rts))

# 2. Lemma 8: integration by parts, and a toy case at order 3
ok = True
for r in range(1, 8):
    for n in range(0, 9 - r):
        lhs = I01(t**(r - 1)*t**(n + 1)/(n + 1))
        rhs = R(1, r)*(R(1, n + 1) - R(1, n + r + 1))
        ok = ok and (lhs == rhs)
check('int t^(r-1) int_0^t V = (1/r)(int V - int t^r V) on monomials', ok)

u, v = sp.symbols('u v')
b2 = (3*v - 2)/(6*u*(v - u)); b3 = (2 - 3*u)/(6*v*(v - u)); b1 = 1 - b2 - b3
a32 = v*(v - u)/(u*(2 - 3*u))
A = sp.Matrix([[0, 0, 0], [u, 0, 0], [v - a32, a32, 0]])
b = sp.Matrix([[b1, b2, b3]]); c = sp.Matrix([0, u, v]); one = sp.Matrix([1, 1, 1])
c2 = c.multiply_elementwise(c)
z0 = lambda e: sp.simplify(e) == 0
check('toy: three-stage family has order 3',
      z0((b*one)[0] - 1) and z0((b*c)[0] - R(1, 2)) and z0((b*c2)[0] - R(1, 3))
      and z0((b*A*c)[0] - R(1, 6)))
D1 = b*A - sp.Matrix([[b[i]*(1 - c[i]) for i in range(3)]])
D2 = sp.Matrix([[b[i]*c[i] for i in range(3)]])*A \
     - sp.Matrix([[b[i]*(1 - c[i]**2)/2 for i in range(3)]])
check('toy: Delta_1 kills 1 and c; Delta_2 kills 1',
      z0((D1*one)[0]) and z0((D1*c)[0]) and z0((D2*one)[0]))
check('toy: Delta_1 != 0 at (u, v) = (1/3, 2/3)',
      any(sp.simplify(e.subs({u: R(1, 3), v: R(2, 3)})) != 0 for e in D1))

# 3. polynomial defects: p in P_j, p(0) = 0, p orthogonal to P_(8-j)
dims = []
for j in range(4, 9):
    rows = [[R(1, i + k + 1) for i in range(1, j + 1)] for k in range(0, 9 - j)]
    dims.append(j - sp.Matrix(rows).rank())
print('bounds on pi_4..pi_8:', dims, flush=True)
check('pi_j <= 0, 1, 3, 5, 7 for j = 4..8', dims == [0, 1, 3, 5, 7])

# 4. Radau rule and the measure (t - rho) dt
mp.mp.dps = 50
nodes = [mp.mpf(0)] + [mp.mpf(str(sp.N(r, 60))) for r in rts]
V = mp.matrix(5, 5); rhs = mp.matrix(5, 1)
for k in range(5):
    rhs[k] = mp.mpf(1)/(k + 1)
    for j in range(5):
        V[k, j] = nodes[j]**k
om = mp.lu_solve(V, rhs)
tol = mp.mpf(10)**(-40)
check('Radau: weight at 0 is 1/25, all weights positive',
      abs(om[0] - mp.mpf(1)/25) < tol and all(om[j] > 0 for j in range(5)))
check('Radau: exact to degree 8',
      max(abs(sum(om[j]*nodes[j]**k for j in range(5)) - mp.mpf(1)/(k + 1))
          for k in range(9)) < tol)
ok = True
for a in range(1, 5):
    rho = nodes[a]
    for k in range(8):
        lhs = sum(om[j]*(nodes[j] - rho)*nodes[j]**k for j in range(5) if j != a)
        ok = ok and abs(lhs - (mp.mpf(1)/(k + 2) - rho/(k + 1))) < tol
check('(t - rho) dt on P_7 is carried by the other four Radau nodes, for each rho', ok)

# 5. session 57, stage 8
W, Y, Vv = sp.symbols('W Y V')
n1 = -4*Y**2 + 5*W*Y + 3*Vv*Y - 3*Vv*W
h = 3*Y*W + W*Vv - 2*Y*Vv
g = -3*Vv**2 + 4*(W + Y)*Vv - 6*W*Y
m = 2*Y**2 - W*Y - 3*W*Vv
check('n1*h - g*m = 9 W (W - V) (Y - V)^2',
      sp.expand(n1*h - g*m - 9*W*(W - Vv)*(Y - Vv)**2) == 0)
Vs = sp.solve(m, Vv)[0]
check('m = 0 gives n1 = Y (2Y - 3W)(Y - 2W)/W',
      sp.simplify(n1.subs(Vv, Vs) - Y*(2*Y - 3*W)*(Y - 2*W)/W) == 0)
check('at Y = 2W: V = Y', sp.simplify(Vs.subs(Y, 2*W) - 2*W) == 0)
check('at Y = 2W: g = -3 (V - 2W)^2 and n1 = 3 W (V - 2W)',
      sp.expand(g.subs(Y, 2*W) + 3*(Vv - 2*W)**2) == 0
      and sp.expand(n1.subs(Y, 2*W) - 3*W*(Vv - 2*W)) == 0)

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
