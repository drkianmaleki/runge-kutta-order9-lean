# Proposed by claude-fable-5-2 in session 20 of fable_math_run.py, 2026-12-10 09:23.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

x, y, w, t, s, p, q = sp.symbols('x y w t s p q')

def u(z):
    return sp.Matrix([z**k - 1 for k in (1, 2, 3)])

def G(z):
    return sp.Matrix([(1 - z) - (1 - z**r) / sp.Integer(r) for r in (2, 3, 4)])

def ev(z, n):
    return sp.Matrix([z**k for k in range(n)])

def I(z, n):
    return sp.Matrix([(1 - z**(k + 1)) / sp.Integer(k + 1) for k in range(n)])

# Part 1: Lemma 20.2
d1 = sp.Matrix.hstack(u(x), G(x), G(y)).det()
q1 = sp.cancel(d1 / ((1 - x)**4 * (y - x)**2 * (1 - y)**2))
print('det[u(x),G(x),G(y)] / ((1-x)^4 (y-x)^2 (1-y)^2) =', q1)
assert q1.is_number and q1 != 0
M = sp.Matrix.hstack(u(y), G(x))
m01 = sp.factor(M.extract([0, 1], [0, 1]).det())
m02 = sp.factor(M.extract([0, 2], [0, 1]).det())
print('minors:', m01, '|', m02)
lin = sp.cancel(m01 / ((y - 1) * (x - 1)**2))
ysol = sp.solve(lin, y)
assert len(ysol) == 1 and sp.simplify(ysol[0] - (1 + 2 * x) / 3) == 0
r02 = sp.factor(sp.cancel(m02.subs(y, ysol[0])))
print('second minor on y=(1+2x)/3:', r02)
assert sp.cancel(r02 / (x - 1)**5).is_number and r02 != 0
print('Part 1 OK')

# Part 2: Lemma 18.1 (a), (b) and h(0, y, w)
da = sp.Matrix.hstack(ev(x, 3), I(x, 3), I(y, 3)).det()
qa = sp.cancel(da / ((1 - x)**2 * (1 - y) * (y - x)**2))
print('18.1(a) quotient:', qa)
assert qa.is_number and qa != 0
h = 4 * (x - y)**2 - 3 * (x - y) * (1 + w - 2 * y) + 2 * (1 - y) * (w - y)
db = sp.Matrix.hstack(ev(x, 4), ev(y, 4), I(y, 4), I(w, 4)).det()
qb = sp.cancel(db / ((x - y) * (w - y)**2 * (1 - y)**2 * (1 - w) * h))
print('18.1(b) quotient:', qb)
assert qb.is_number and qb != 0
assert sp.expand(h.subs(x, 0) - (y + y * w + 2 * w)) == 0
print('Part 2 OK')

# Part 3: five B-nodes with one node at 0 are the left Radau nodes
D = t**4 - sp.Rational(20, 9) * t**3 + sp.Rational(5, 3) * t**2 \
    - sp.Rational(10, 21) * t + sp.Rational(5, 126)
N = sp.expand(sp.legendre(5, 2 * t - 1) + sp.legendre(4, 2 * t - 1))
q3 = sp.cancel(N / (t * D))
print('(P5~ + P4~) / (t D) =', q3)
assert q3.is_number and q3 != 0
assert sp.Poly(D, t).count_roots(0, 1) == 4
print('Part 3 OK')

# Part 4: two consecutive U-rows after {2,3,4} (Theorem 14B's elimination)
sol = sp.solve([p / 2 + q - s**2 / 2, p / 3 + q - s**3 / 3], [p, q], dict=True)[0]
res = sp.factor((p / 4 + q - s**4 / 4).subs(sol))
print('residual:', res)
assert sp.cancel(res / (s**2 * (s - 1)**2)).is_number
print('Part 4 OK')

# Part 5: Theorem 20B(d), stage 5 with c_5 = 0
c2, c3, c4, a2, a3, a4, t2, t3, t4 = sp.symbols('c2 c3 c4 a2 a3 a4 t2 t3 t4')
V = sp.Matrix([[c2, c3, c4], [c2**2, c3**2, c4**2], [c2**3, c3**3, c4**3]])
dV = sp.factor(V.det())
print('moment determinant:', dV)
assert sp.cancel(dV / (c2 * c3 * c4 * (c2 - c3) * (c2 - c4) * (c3 - c4))).is_number
V0 = V.subs(c3, 0)
ns = V0.nullspace()
assert len(ns) == 1 and ns[0][0] == 0 and ns[0][2] == 0
print('Part 5 OK: with c3 = 0 the kernel is e_3, and a_53*tau_3 = 0 then kills it')
