# Proposed by claude-fable-5-2 in session 15 of fable_math_run.py, 2026-12-09 14:04.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import sympy as sp

x, y, t = sp.symbols('x y t')
H = lambda r, z: (1 - z) - (1 - z**r)/sp.Integer(r)
h = lambda z: [sp.Rational(1, 2), (z + 2)/3, (z**2 + 2*z + 3)/4]
ut = lambda z: [sp.Integer(1), z + 1, z**2 + z + 1]

# Part 1
print('Part 1a (expect [0, 0, 0]):',
      [sp.expand(H(r, x) - (1 - x)**2*h(x)[r - 2]) for r in (2, 3, 4)])
print('Part 1b (expect [0, 0, 0]):',
      [sp.expand((x**(r - 1) - 1) - (x - 1)*ut(x)[r - 2]) for r in (2, 3, 4)])

# Part 2: determinant of Step 3
print('Part 2 (expect -(x - 1)*(x - y)**2/24):',
      sp.factor(sp.Matrix([ut(x), h(x), h(y)]).det()))

# Part 3: Fact U (u~(x) proportional to h(y) forces y = 1)
m1 = ut(x)[1]*h(y)[0] - ut(x)[0]*h(y)[1]
m2 = ut(x)[2]*h(y)[0] - ut(x)[0]*h(y)[2]
xs = sp.solve(m1, x)[0]
print('Part 3 (expect x = (2*y + 1)/3 and -(y - 1)**2/36):', xs, sp.factor(m2.subs(x, xs)))

# Part 4: the top-two system of Theorem 15A has no solution
b1, b2, a, R1, R2, w2, w3, w4, zz = sp.symbols('b1 b2 a R1 R2 w2 w3 w4 zz')
w = {2: w2, 3: w3, 4: w4}
eqs = []
for r in (2, 3, 4):
    eqs.append(sp.expand(12*(b1*H(r, x) - w[r]*R1)))                              # column j*
    eqs.append(sp.expand(12*(b1*a*(x**(r - 1) - 1) + b2*H(r, y) - w[r]*R2)))      # column j**
G = sp.groebner(eqs + [zz*b1*b2*(1 - x)*(1 - y)*(x - y) - 1],
                zz, w2, w3, w4, R1, R2, a, b1, b2, x, y, order='grevlex')
print('Part 4 (expect True):', G.exprs == [1])

# Part 5: the kernel K
K = sp.expand(sum((2*k + 1)*(-1)**k*sp.legendre(k, 2*t - 1) for k in range(5)))
D = t**4 - sp.Rational(20, 9)*t**3 + sp.Rational(5, 3)*t**2 - sp.Rational(10, 21)*t + sp.Rational(5, 126)
print('Part 5a (expect [1, 0, 0, 0, 0]):', [sp.integrate(K*t**m, (t, 0, 1)) for m in range(5)])
print('Part 5b (expect 25, 5, 0):', K.subs(t, 0), K.subs(t, 1), sp.expand(K - 630*D))

# Part 6: kappa_4 and the adjoint rows on a stored tableau
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    A = np.array(d['A'], float); b = np.array(d['b'], float); c = np.array(d['c'], float)
    n = len(c); tol = 1e-8

    def basis(Mx):
        U, sv, _ = np.linalg.svd(Mx, full_matrices=False)
        return U[:, sv > tol*max(1.0, sv[0])]

    E = [np.ones((n, 1))]
    for deg in range(1, 5):
        cols = [E[deg - 1], A @ E[deg - 1]]
        for q in range(1, deg):
            Ra = A @ E[q - 1]; Eb = E[deg - q]
            cols.append(np.einsum('ij,ik->ijk', Ra, Eb).reshape(n, -1))
        E.append(basis(np.hstack(cols)))
    E4 = E[4]
    Kf = sp.lambdify(t, K, 'numpy')
    kap = b*Kf(c); kap[0] -= 1.0
    print('stages:', n, ' dim E_4 =', E4.shape[1], ' dim N_4 =', n - E4.shape[1])
    print('D(1) residual:', np.abs(b @ A - b*(1 - c)).max(), ' c_s =', c[-1])
    print('kappa_4 on E_4 (expect ~0): %.2e' % np.abs(kap @ E4).max(),
          '  kappa_4(s)/b_s (expect 5 if c_s = 1): %.12f' % (kap[-1]/b[-1]))
    for r in (2, 3, 4):
        Dl = (b*c**(r - 1)) @ A - b*(1 - c**r)/r
        print('Delta_%d on E_4 (expect ~0): %.2e   at stage s: %.2e   max entry: %.2e'
              % (r, np.abs(Dl @ E4).max(), abs(Dl[-1]), np.abs(Dl).max()))
