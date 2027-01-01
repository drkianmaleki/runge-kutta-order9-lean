# Proposed by claude-fable-5-2 in session 39 of fable_math_run.py, 2026-12-10 15:46.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, tau, u, Y, lam, ci, S, bb = sp.symbols('t tau u Y lam ci S bb')

# ---- Part 1: (F1) K = 630 D reproduces evaluation at 0 on quartics
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
check('int_0^1 K t^k = delta_{k0} for k <= 4',
      all(sp.integrate(sp.expand(K*t**k), (t, 0, 1)) == (1 if k == 0 else 0)
          for k in range(5)))
check('K(0) = 25 and K(1) = 5', K.subs(t, 0) == 25 and K.subs(t, 1) == 5)

# ---- Part 2: (F6) U = tau (1-t) K3(t,tau)
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
def K3(a_, b_):
    return sp.expand(sum(Gi[i, j]*a_**i*b_**j for i in range(4) for j in range(4)))
U = sp.expand(tau*(1 - t)*K3(t, tau))
check('int_0^1 t U t^k = tau^(k+1) for k <= 3',
      all(sp.expand(sp.integrate(sp.expand(t*U*t**k), (t, 0, 1)) - tau**(k + 1)) == 0
          for k in range(4)))
check('U(1) = 0 and deg_t U <= 4',
      sp.expand(U.subs(t, 1)) == 0 and sp.Poly(U, t).degree() <= 4)
Kd = sp.Poly(K3(tau, tau), tau)
print('K3(tau,tau) =', Kd.as_expr(), flush=True)
check('K3(tau,tau) has no real root (so U(tau) != 0 for tau not in {0,1})',
      Kd.count_roots() == 0)

# ---- Part 3: (F3) rows 4 and 5
a43, Y4 = sp.symbols('a43 Y4')
sol = sp.solve([a43*u - ((2*u)**2/2 - Y4),
                a43*u**2 - ((2*u)**3/3 - R(2, 3)*u*Y4)], [a43, Y4], dict=True)[0]
check('row 4: Y4 = -2u^2 and a43 = 4u',
      sp.simplify(sol[Y4] + 2*u**2) == 0 and sp.simplify(sol[a43] - 4*u) == 0)
a53 = 4*(u**2 - Y)/(3*u)
a54 = (Y + 2*u**2)/(6*u)
check('row 5 equals row 4 exactly at Y = -2u^2',
      sp.solve(sp.Eq(a54, 0), Y) == [-2*u**2]
      and sp.simplify(a53.subs(Y, -2*u**2) - 4*u) == 0)

# ---- Part 4: moments 0..3 on five nodes
ys = sp.symbols('y0:5')
V = sp.Matrix(4, 5, lambda k, j: ys[j]**k)
nv = sp.Matrix([1/sp.prod([ys[j] - ys[l] for l in range(5) if l != j])
                for j in range(5)])
check("moments 0..3 on five nodes: 1/Pi' is a null vector (all entries nonzero)",
      all(sp.cancel(sp.together(e)) == 0 for e in (V*nv)))
good = True
for j in range(5):
    cols = [l for l in range(5) if l != j]
    dj = sp.expand(V[:, cols].det())
    vd = sp.expand(sp.prod([ys[cols[b_]] - ys[cols[a_]]
                            for a_ in range(4) for b_ in range(a_ + 1, 4)]))
    good = good and sp.expand(dj - vd) == 0
check('every 4x4 minor is a Vandermonde determinant (rank 4 on distinct nodes)', good)

# ---- Part 5: top identity and the second node of 39B(d)
n = 4
A = sp.zeros(n, n)
for i in range(n):
    for j in range(i):
        A[i, j] = sp.Symbol('a%d%d' % (i + 1, j + 1))
c = A*sp.ones(n, 1)
b = sp.Matrix(1, n, sp.symbols('b1:%d' % (n + 1)))
good = True
for i in range(n):
    d1 = sum(b[l]*A[l, i] for l in range(n)) - b[i]*(1 - c[i])
    d2 = sum(b[l]*c[l]*A[l, i] for l in range(n)) - b[i]*(1 - c[i]**2)/2
    top = sum(b[l]*(c[l] - 1)*A[l, i] for l in range(n)) + b[i]*(1 - c[i])**2/2
    good = good and sp.expand(d2 - top - d1) == 0
check('Delta_2 = sum b_l (c_l - 1) a_li + b_i (1 - c_i)^2/2 + Delta_1 (generic s = 4)',
      good)
e2 = (lam - 1)*S + bb*(1 - ci)**2/2
e3 = (lam**2 - 1)*S + bb*(1 - ci)**2*(2 + ci)/3
S0 = sp.solve(e2, S)[0]
res = sp.cancel(sp.together(e3.subs(S, S0)))
check('second node: residual = bb (1-ci)^2 (2 ci - 3 lam + 1)/6',
      sp.expand(res - bb*(1 - ci)**2*(2*ci - 3*lam + 1)/6) == 0)

# ---- Part 6: P vanishes only at 0 and 2u
Pp = sp.Poly(sp.expand(-t**2*(t - 2*u)), t)
check('P(t) = -t^2 (t - 2u)/(2u) vanishes only at 0 and 2u',
      set(sp.roots(Pp).keys()) == {sp.Integer(0), 2*u})

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
