# Proposed by claude-fable-5-2 in session 45 of fable_math_run.py, 2026-12-10 17:10.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(sp.expand(e))) == 0
t, x, y, w, v = sp.symbols('t x y w v')
q = sp.symbols('q1:5')
phi = lambda z: sum(q[k]*z**k for k in range(4))
I = lambda z: sp.integrate(phi(t), (t, z, 1))
al, be, nu = sp.symbols('alpha beta nu')
b = {i: sp.Symbol('b%d' % i) for i in range(8, 13)}
a = {(i, l): sp.Symbol('a%d_%d' % (i, l)) for l in range(8, 12) for i in range(l + 1, 13)}

def run(K9, S8):
    K8 = [8] + S8
    c = {8: y, 9: w, 12: sp.Integer(1)}
    c[10] = w if 10 in K9 else (y if 10 in K8 else v)
    c[11] = w if 11 in K9 else (y if 11 in K8 else x)
    X = c[11]
    r9 = (10 in K9)                      # r = 9 exactly when 10 is in K9
    d2 = {11: al, 10: be}
    d2[9] = -sum((d2[i] for i in K9 if i > 9), sp.Integer(0))
    As = lambda i, KK: sum((a[(i, l)] for l in KK if l < i), sp.Integer(0))
    B = lambda KK: sum(b[i] for i in KK)
    rho = lambda KK: As(10, KK) - (As(9, KK) if r9 else 0)
    S = lambda KK, nd: (sum(b[i]*phi(c[i])*As(i, KK) for i in range(9, 13))
                        - B(KK)*I(nd) - q[3]*nu*rho(KK))
    Zs = lambda KK: sum(d2[i]*As(i, KK) for i in (9, 10, 11))
    Lam = b[10]*phi(c[10]) - b[11]*be/al*phi(X) - nu*q[3]
    p9 = As(10, K9)*Lam + b[12]*As(12, K9)*phi(1) - B(K9)*I(w)
    d = As(10, K8) - (a[(9, 8)] if 10 in K9 else 0)
    p8 = (B(K9)*a[(9, 8)]*phi(w) + d*Lam
          + b[12]*As(12, K8)*phi(1) - B(K8)*I(y))
    tag = 'K9=%s, K8=%s' % (K9, K8)
    check(tag + ': form (K9)', Z(S(K9, w) - p9 - b[11]*phi(X)/al*Zs(K9)))
    check(tag + ': form (K8)', Z(S(K8, y) - p8 - b[11]*phi(X)/al*Zs(K8)))

combos = [([9], []), ([9], [10]), ([9], [11]), ([9], [10, 11]),
          ([9, 10], []), ([9, 10], [11]),
          ([9, 11], []), ([9, 11], [10])]
for K9, S8 in combos:
    run(K9, S8)

# Lemma 44.1 determinant and the top-block determinant
basis = [sp.Integer(1), t, t**2, t**3]
ev = lambda z: [sp.sympify(p).subs(t, z) for p in basis]
In = lambda z: [sp.integrate(p, (t, z, 1)) for p in basis]
M = sp.Matrix([ev(w), ev(1), In(w), In(y)])
check('det(delta_w, delta_1, I_w, I_y) = (1-w)^4 (1-y)^2 (y-w)^2/24',
      Z(M.det() - (1 - w)**4*(1 - y)**2*(y - w)**2/24))
G = lambda r: (1 - x) - (1 - x**r)/r
TB = sp.Matrix([[x - 1, G(2)], [x**2 - 1, G(3)]])
check('top-block determinant = -(x-1)^4/6', Z(TB.det() + (x - 1)**4/6))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
