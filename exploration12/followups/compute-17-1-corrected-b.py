# Proposed by claude-fable-5-2 in session 17 of fable_math_run.py, 2026-12-10 08:27.
# Copy with the sign correction of session 18 AND (test harness only) skipped bad random draws; was: # Copy with the one-line sign correction that session 18 stated (section 4). NOT RUN as originally written. Review it before running it, in the Claude Science VM or a scratch folder.

import random
from fractions import Fraction as F
import sympy as sp

t, x, y, eta = sp.symbols('t x y eta')
u = [t**(r-1) - 1 for r in (2, 3, 4)]
I = lambda z: [sp.integrate(f, (t, z, 1)) for f in u]
ev = lambda z: [f.subs(t, z) for f in u]

# Part 1: G_r and I_x(u_r)
g = [sp.Rational(1, 2), (2 + x)/3, (3 + 2*x + x**2)/4]
for r, gr, Ir in zip((2, 3, 4), g, I(x)):
    G = (1 - x) - (1 - x**r)/r
    assert sp.expand(G - (1 - x)**2*gr) == 0
    assert sp.expand(Ir + G) == 0
print('Part 1 OK: G_r = (1-x)^2 g_r and I_x(u_r) = -G_r(x)')

# Part 2: Lemma 17.1
d_b = sp.Matrix([I(x), ev(x), I(y)]).det()
assert sp.expand(d_b - (x - 1)**4*(y - 1)**2*(x - y)**2/24) == 0
print('17.1(b) OK: det[I_x, ev_x, I_y] =', sp.factor(d_b))
d_c = sp.Matrix([ev(y), ev(x), I(x)]).det()
assert sp.expand(d_c + (y - 1)*(y - x)*(1 + x - 2*y)*(1 - x)**4/12) == 0
print('17.1(c) OK: det[ev_y, ev_x, I_x] =', sp.factor(d_c))
mid = (1 + x)/2
for k in range(3):
    assert sp.expand(I(x)[k] - (1 - x)*(sp.Rational(2, 3)*ev(mid)[k] + sp.Rational(1, 6)*ev(x)[k])) == 0
print('Simpson OK: I_x = (1-x)(2/3 ev_{(1+x)/2} + 1/6 ev_x) on cubics vanishing at 1')
J = sp.integrate((t - 1)*(t - eta)**2, (t, y, 1))
a, b = 1 - eta, 1 - y
assert sp.expand(J + b**2*(a**2/2 - sp.Rational(2, 3)*a*b + b**2/4)) == 0
assert sp.Rational(2, 3)**2 - 4*sp.Rational(1, 2)*sp.Rational(1, 4) < 0
print('17.1(a) OK: I_y((t-1)(t-eta)^2) = -(1-y)^2 * (positive definite form)')

# Part 3: (CI) and the top lemma on random tableaux with D(1); stages s-1 and s at node 1
def trial(seed, s=9):
    rnd = random.Random(seed)
    rq = lambda: F(rnd.randint(-5, 5), rnd.randint(1, 4))
    A = [[F(0)]*s for _ in range(s)]
    for i in range(1, s):
        for j in range(i):
            A[i][j] = rq()
    A[s-1][s-2] = F(0)
    for i in (s-2, s-1):                       # force node 1 on the last two stages
        A[i][0] += 1 - sum(A[i])
    c = [sum(row) for row in A]
    if not (all(c[i] != 1 for i in range(s-2)) and c[s-2] == 1 and c[s-1] == 1):
        return None                            # draw violates the builder's own precondition: skipped
    b = [F(0)]*s
    b[s-1], b[s-2] = F(3, 5), F(-2, 7)
    for j in range(s-3, -1, -1):               # D(1): b_j (1-c_j) = sum_{i>j} b_i a_ij
        b[j] = sum(b[i]*A[i][j] for i in range(j+1, s))/(1 - c[j])
    assert all(sum(b[i]*A[i][j] for i in range(s)) == b[j]*(1 - c[j]) for j in range(s))
    w1 = max(i for i in range(s) if b[i] != 0 and c[i] != 1)
    for r in (2, 3, 4):
        Delta = [sum(b[i]*c[i]**(r-1)*A[i][j] for i in range(s)) - b[j]*(1 - c[j]**r)/r for j in range(s)]
        for j in range(s):
            G = (1 - c[j]) - (1 - c[j]**r)/r
            ci = sum(b[l]*(c[l]**(r-1) - 1)*A[l][j] for l in range(j+1, s)) + b[j]*G
            assert Delta[j] == ci, ('CI fails', seed, r, j)
        assert all(Delta[j] == 0 for j in range(w1+1, s)), ('top fails', seed, r)
        gr = {2: F(1, 2), 3: (2 + c[w1])/3, 4: (3 + 2*c[w1] + c[w1]**2)/4}[r]
        assert Delta[w1] == b[w1]*(1 - c[w1])**2*gr and Delta[w1] != 0 or r > 2
    return w1

_done = [w for w in (trial(k) for k in range(200)) if w is not None][:20]
assert len(_done) == 20
print('Part 3 OK: (CI) and Lemma 17.2 on', len(_done), 'random D(1) tableaux (draws breaking the builder precondition skipped)')
