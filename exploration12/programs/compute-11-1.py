# Proposed by claude-fable-5-2 in session 11 of fable_math_run.py, 2026-12-09 13:02.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, json
import sympy as sp

R = sp.Rational
x, sg, U, xi, g1, g2, t, S, Xi, z = sp.symbols('x sigma U xi gamma1 gamma2 t S Xi z')

# --- Lemma 11.2: U + sigma/(k+1) = x^(k+1)/(k+1), k = 1, 2, 3 ---
sol = sp.solve([U + sg/2 - x**2/2, U + sg/3 - x**3/3], [U, sg], dict=True)[0]
print('L11.2 third equation after elimination:',
      sp.factor((U + sg/4 - x**4/4).subs(sol)))
for x0 in (0, 1):
    print('   x = %d: U = %s, sigma = %s' % (x0, sol[U].subs(x, x0), sol[sg].subs(x, x0)))

# --- Lemma 11.3: two nodes {xi, 1} cannot reproduce the integral over [x, 1] on cubics ---
I1 = sp.integrate(sp.expand((t - xi)*(t - 1)), (t, x, 1))
I2 = sp.integrate(sp.expand(t*(t - xi)*(t - 1)), (t, x, 1))
print('L11.3 resultant in xi:', sp.factor(sp.resultant(I1, I2, xi)))
print('L11.3 coefficient of xi in I1:', sp.factor(sp.Poly(I1, xi).LC()))
print('L11.3 one node:', sp.factor(sp.integrate(t - 1, (t, x, 1))))

# --- Lemma 11.5: S (g1^(r-1) - 1) = Xi g_r(g2), r = 2, 3, 4 ---
gr = {r: sp.cancel(((1 - g2) - (1 - g2**r)/R(r))/(1 - g2)**2) for r in (2, 3, 4)}
print('L11.5 g_r:', gr)
eqs = [S*(g1**(r - 1) - 1) - Xi*gr[r] for r in (2, 3, 4)]
G = sp.groebner(eqs + [Xi*(g2 - 1)*z - 1], z, S, g1, Xi, g2, order='lex')
print('L11.5 Groebner basis with Xi != 0 and gamma2 != 1:', G.exprs)

# --- Lemma 11.6: facts about K = 630 D ---
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
print('L11.6 K(0), K(1), int K, int K^2:', K.subs(t, 0), K.subs(t, 1),
      sp.integrate(K, (t, 0, 1)), sp.integrate(sp.expand(K**2), (t, 0, 1)))
print('L11.6 int K t^m, m = 1..4:', [sp.integrate(sp.expand(K*t**m), (t, 0, 1)) for m in range(1, 5)])

# --- optional: the measure nu on a stored tableau ---
if len(sys.argv) > 1:
    import numpy as np
    d = json.load(open(sys.argv[1]))
    b = np.array(d['b'], float); c = np.array(d['c'], float)
    Kc = 630*(c**4 - 20/9*c**3 + 5/3*c**2 - 10/21*c + 5/126)
    print('nu moments m = 0..4 (expect 0):',
          [float((b*Kc*c**m).sum() - (1.0 if m == 0 else 0.0)) for m in range(5)])
    nodes = []
    for i in range(len(c)):
        for nd in nodes:
            if abs(nd[0] - c[i]) < 1e-9:
                nd[1] += b[i]*Kc[i]; break
        else:
            nodes.append([c[i], b[i]*Kc[i]])
    for nd in nodes:
        if abs(nd[0]) < 1e-12:
            nd[1] -= 1.0
    supp = [(round(n0, 6), m0) for n0, m0 in nodes if abs(m0) > 1e-9]
    print('support points of nu: %d' % len(supp)); print(supp)
