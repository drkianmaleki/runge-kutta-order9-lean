# Proposed by claude-fable-5-2 in session 22 of fable_math_run.py, 2026-12-10 09:56.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

a, b, e, p, r, W, a54, c4, x, y, t = sp.symbols('a b e p r W a54 c4 x y t')

# rows 2 and 3:  a = c_2, b = c_3, e = a_32
tau2 = -a**2/2
tau3 = a*e - b**2/2
d3_2 = -a**3/3
d3_3 = a**2*e - b**3/3

# Part 1: Lemma 22.1.  Stage 4 with the node and the tau of stage r.
# r = 3
s = sp.solve([p*a + r*b - b**2/2 - tau3,
              p*a**2 + r*b**2 - b**3/3 - d3_3], [p, r], dict=True)
assert len(s) == 1
assert sp.simplify(s[0][p] - e) == 0 and sp.simplify(s[0][r]) == 0
# r = 2
s = sp.solve([p*a + r*b - a**2/2 - tau2,
              p*a**2 + r*b**2 - a**3/3 - d3_2], [p, r], dict=True)
assert len(s) == 1
assert sp.simplify(s[0][p]) == 0 and sp.simplify(s[0][r]) == 0
print('Part 1 OK: tau_4 = tau_r forces row 4 = row r')

# Part 2: Lemma 22.2.  Stage 4 outside T (p = a_42, r = a_43), stage 5 in T.
s4 = sp.solve([p*a + r*b - c4**2/2,
               p*a**2 + r*b**2 - c4**3/3], [p, r], dict=True)[0]
for theta in (1, 0):          # theta = 1: c_5 = c_3 ; theta = 0: c_5 = c_2
    a52 = theta*e + p*W
    a53 = r*W
    eq1 = (a52*a + a53*b + a54*c4 - theta*e*a).subs(s4)
    eq2 = (a52*a**2 + a53*b**2 + a54*c4**2 - theta*e*a**2).subs(s4)
    assert sp.simplify(eq1 - (W*c4**2/2 + a54*c4)) == 0
    assert sp.simplify(eq2 - (W*c4**3/3 + a54*c4**2)) == 0
    s5 = sp.solve([eq1, eq2], [W, a54], dict=True)
    assert len(s5) == 1
    assert sp.simplify(s5[0][W]) == 0 and sp.simplify(s5[0][a54]) == 0
print('Part 2 OK: 4 outside T and 5 in T force row 5 = row r')

# Part 3: Fact F.  det(ev_x, I_x, I_y) on cubics vanishing at 1.
basis = [(t - 1), (t - 1)**2, (t - 1)**3]
ev = lambda z: [f.subs(t, z) for f in basis]
I = lambda z: [sp.integrate(f, (t, z, 1)) for f in basis]
det = sp.Matrix([ev(x), I(x), I(y)]).det()
quo = sp.cancel(det/((x - 1)**4*(y - 1)**2*(x - y)**2))
print('Part 3 quotient:', quo)
assert quo.is_number and quo != 0
print('Part 3 OK')

# Part 4: top identity, G_2 and G_3
G2 = (1 - x) - (1 - x**2)/2
G3 = (1 - x) - (1 - x**3)/3
assert sp.simplify(G2 - (1 - x)**2/2) == 0
assert sp.simplify(G3 - (1 - x)**2*(2 + x)/3) == 0
print('Part 4 OK')

# Part 5: leaf (L2).  Five distinct tau-values: the weight sum on S is not zero.
ts = sp.symbols('t1:6')
bs = [1/(ti*sp.prod([ti - tj for tj in ts if tj != ti])) for ti in ts]
for k in range(1, 5):
    assert sp.simplify(sum(bi*ti**k for bi, ti in zip(bs, ts))) == 0
tot = sp.simplify(sum(bs)*sp.prod(ts))
print('Part 5: (sum of weights) * (product of tau) =', tot)
assert tot.is_number and tot != 0
print('Part 5 OK')
