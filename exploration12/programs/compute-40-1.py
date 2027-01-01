# Proposed by claude-fable-5-2 in session 40 of fable_math_run.py, 2026-12-10 16:02.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, s, u, c6, c7 = sp.symbols('t s u c6 c7')
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def C(z): return 168*z**3 - 112*z**2 + 21*z - 1
Gm = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3))
Gi = Gm.inv()
def K3(a, b):
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
def I01(f): return sp.integrate(sp.expand(f), (t, 0, 1))
K = K3(t, s)

# ---- (K1)
check('reproducing: int t(1-t) K3(t,s) t^k = s^k, k <= 3',
      all(sp.expand(I01(t*(1 - t)*K*t**k) - s**k) == 0 for k in range(4)))
Mq = sp.Matrix(3, 4, lambda k, j: I01(t*(1 - t)*(t - s)*t**(j + k)))
kv = sp.Matrix([K.coeff(t, j) for j in range(4)])
check('(K1) K3(.,s) is orthogonal to quadratics for t(1-t)(t-s)',
      all(sp.expand(e) == 0 for e in Mq*kv))
minors = [sp.expand(Mq[:, [l for l in range(4) if l != j]].det()) for j in range(4)]
g = sp.gcd_list(minors)
check('(K1) the four 3x3 minors have constant gcd (rank 3 for every s)',
      sp.Poly(g, s).degree() == 0 and g != 0)

# ---- (K2)
m1 = I01(t*K)
check('(1-s) int t K3 = 1 - 126 D(s)', sp.expand((1 - s)*m1 - 1 + 126*D(s)) == 0)
check('(K2) int t(t-s) K3(t,s) dt = -126 D(s)',
      sp.expand(I01(t*(t - s)*K) + 126*D(s)) == 0)

# ---- (K3), Step 1, (K4)
check('(K3) K3(1,s) = 120 C(s/2)', sp.expand(K3(1, s) - 120*C(s/2)) == 0)
check("Step 1: d/ds [s^2 K3(s,0)] = -5 s K3(s,1)",
      sp.expand(sp.diff(s**2*K3(s, 0), s) + 5*s*K3(s, 1)) == 0)
tDp = sp.diff(s*D(s), s)
check("(K4) K3(0,s)(tD)'(s) + D(0)K3(s,s) + 5 K3(1,s)D(s) = 0",
      sp.expand(K3(0, s)*tDp + D(0)*K3(s, s) + 5*K3(1, s)*D(s)) == 0)
check('K3(s,s) has no real root', sp.Poly(K3(s, s), s).count_roots() == 0)

# ---- (K5)
res = sp.resultant(C(u), sp.expand(126*D(2*u)), u)
print('resultant(C(u), 126 D(2u)) =', res, flush=True)
check('(K5) C(u) and D(2u) are coprime', res != 0)
check('D(1) = 1/126 and D(0) = 5/126', D(1) == R(1, 126) and D(0) == R(5, 126))

# ---- (T6): two forms
th = 2*u
T6a = (th - c6 - c7) - 2*c6*c7*(63*th**3 - 112*th**2 + 63*th - 12)
T6b = D(0)*(c6 - th)*(c7 - th) - c6*c7*tDp.subs(s, th)
check('(T6): the two forms agree up to the factor 5*theta/126',
      sp.expand(R(5, 126)*th*T6a - T6b) == 0)

# ---- end-to-end: rows 3, 6, 7 with Q = const*K3 and (T6)
P = -t**2*(t - th)/(2*u)
Gc = sp.expand(sp.together(P.subs(t, u)*K3(t, th) - K3(u, th)*P))
q2, rem = sp.div(sp.Poly(Gc, t), sp.Poly(t - u, t))
check('the cubic P(u)K3(t,2u) - K3(u,2u)P(t) vanishes at t = u', rem.is_zero)
T = D(0)*q2.eval(th) - q2.eval(0)*tDp.subs(s, th)
check('end-to-end: (T6) on its roots c6, c7 equals -300 u C(u) D(2u)',
      sp.cancel(sp.together(T + 300*u*C(u)*D(th))) == 0)

# ---- divided differences on seven nodes (steps 1-3 of Lemma 40.1)
random.seed(40)
done = 0
good = True
while done < 5:
    ys = [R(random.randint(-30, 30), random.randint(1, 9)) for _ in range(7)]
    if len(set(ys)) < 7:
        continue
    Qc = [R(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)]
    Qf = lambda z: sum(Qc[k]*z**k for k in range(4))
    if any(Qf(y) == 0 for y in ys):
        continue
    dP = [sp.prod([ys[j] - ys[l] for l in range(7) if l != j]) for j in range(7)]
    good = good and all(sum(ys[j]**k/dP[j] for j in range(7)) == 0 for k in range(6))
    good = good and all(sum(Qf(ys[j])*ys[j]**k/dP[j] for j in range(7)) == 0
                        for k in range(3))
    V = sp.Matrix(3, 7, lambda k, j: ys[j]**k/dP[j])
    good = good and V.rank() == 3
    rc = [R(random.randint(-9, 9)) for _ in range(6)]
    rf = lambda z: sum(rc[k]*z**k for k in range(6))
    lockv = sum((1/(Qf(ys[j])*dP[j]))*Qf(ys[j])*rf(ys[j]) for j in range(1, 7)) \
            + rf(ys[0])/dP[0]
    good = good and lockv == 0
    done += 1
check('seven nodes: moments 0..5 of 1/Pi vanish; cubic values fill the kernel '
      '(dim 4 = 7 - 3); lock sum', good)

# ---- INFO for session 41 (not tests)
K6 = sp.factor(K3(u, 2*u))
print('INFO  K3(u,2u) =', K6, flush=True)
print('INFO  real roots of K3(u,2u):',
      [sp.N(r_, 12) for r_ in sp.Poly(K3(u, 2*u), u).real_roots()], flush=True)
print('INFO  resultant(K3(u,2u), 189u^3-196u^2+63u-6) =',
      sp.resultant(K3(u, 2*u), 189*u**3 - 196*u**2 + 63*u - 6, u), flush=True)
print('INFO  resultant(K3(u,2u), 126 D(2u)) =',
      sp.resultant(K3(u, 2*u), sp.expand(126*D(2*u)), u), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
