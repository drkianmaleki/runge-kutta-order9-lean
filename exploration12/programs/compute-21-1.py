# Proposed by claude-fable-5-2 in session 21 of fable_math_run.py, 2026-12-10 09:41.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

a, b, a32, d, d5, a54 = sp.symbols('a b a32 d d5 a54')

# Part 1: Lemma 21.2 (stages 4, 5 outside supp tau)
c4, c5, W, q = sp.symbols('c4 c5 W q')
s = sp.solve([W*c4**2/2 + q*c4 - c5**2/2,
              W*c4**3/3 + q*c4**2 - c5**3/3], [W, q], dict=True)[0]
res = sp.factor((W*c4**4/4 + q*c4**3 - c5**4/4).subs(s))
print('Part 1 residual:', res)
assert sp.simplify(res + c5**2*(c5 - c4)**2/4) == 0
assert sp.simplify(s[W].subs(c5, c4) - 1) == 0
assert sp.simplify(s[q].subs(c5, c4)) == 0
assert sp.simplify(s[W].subs(c5, 0)) == 0 and sp.simplify(s[q].subs(c5, 0)) == 0
print('Part 1 OK')

# Part 2: Lemma 21.3, relations (R1)-(R4)
tau2 = -a**2/2
tau3 = a*a32 - b**2/2
kap_a = sp.Rational(2, 3)*a
kap_b = (a**2*a32 - b**3/3)/tau3
alpha = a32*tau2/tau3

def masses(X, tau, kap):
    A_, B_ = sp.symbols('A_ B_')
    sol = sp.solve([a*A_ + b*B_ - X**2/2 - tau,
                    a**2*A_ + b**2*B_ - X**3/3 - kap*tau], [A_, B_], dict=True)[0]
    return sp.cancel(sol[A_]), sp.cancel(sol[B_])

A2, B2 = masses(a, tau2, kap_a)
A3, B3 = masses(b, tau3, kap_b)
assert A2 == 0 and B2 == 0
assert sp.simplify(A3 - a32) == 0 and sp.simplify(B3) == 0

# pattern (a, b, b, b)
A4, B4 = masses(b, tau3 + d, kap_b)
tau4 = tau3 + d
k = sp.cancel(B4/d)
kp = sp.cancel((A4 - a32)/d)
assert d not in k.free_symbols and d not in kp.free_symbols
E4 = sp.cancel((A4*tau2 + B4*tau3 - alpha*tau4)/d)
assert sp.simplify(E4 - (kp*tau2 + k*tau3 - alpha)) == 0
zb = B4*tau3/(tau4*d)
A5, B5 = masses(b, tau3 + d5, kap_b)
tau5 = tau3 + d5
a52, a53 = A5, B5 - a54
R3 = a52*tau2 + a53*tau3 + a54*tau4 - alpha*tau5
assert sp.simplify(R3 - (d5*E4 + a54*d)) == 0
R4 = (a53*tau3 + a54*tau4 - zb*tau5*d5).subs(a54, 0)
assert sp.simplify(R4 - k*tau3*d5*(tau4 - tau5)/tau4) == 0
assert sp.simplify(k*b*(b - a)*tau3 - b**2*(3*a - 2*b)/6) == 0
E4deg = sp.simplify(E4.subs(b, 3*a/2) - (a*b**2/(4*tau3)).subs(b, 3*a/2))
assert E4deg == 0
print('Part 2a OK: pattern (a,b,b,b) forces row 5 = row 3 or row 4')

# pattern (a, b, a, a)
A4, B4 = masses(a, tau2 + d, kap_a)
tau4 = tau2 + d
E4p = sp.cancel((A4*tau2 + B4*tau3)/d)
assert d not in E4p.free_symbols
sol32 = sp.solve(sp.numer(sp.together(E4p)), a32)
print('row 3 in pattern (a,b,a,.): a32 =', sol32)
assert len(sol32) == 1 and sp.simplify(sol32[0] - b*(a - b)/a) == 0
K = sp.cancel(B4*tau3/d)
assert sp.simplify(K + a*tau3/(3*b*(b - a))) == 0
zb = K/tau4
A5, B5 = masses(a, tau2 + d5, kap_a)
tau5 = tau2 + d5
a53, a52 = B5, A5 - a54
R3 = a52*tau2 + a54*tau4 + a53*tau3
assert sp.simplify(R3 - (d5*E4p + a54*d)) == 0
R4 = a53*tau3 - zb*tau5*d5
assert sp.simplify(R4 - K*d5*(tau4 - tau5)/tau4) == 0
print('Part 2b OK: pattern (a,b,a,a) forces row 5 = row 2 or row 4')

# Part 3: Lemma 21.4, one nonzero node below a stage of order 4
c = sp.symbols('c')
assert sp.simplify((c**2/2)*(c**4/4) - (c**3/3)**2 - c**6/72) == 0
print('Part 3 OK')

# Part 4: Step 5, det(ev_0, ev_y, I_y, I_w) on cubics
y, w = sp.symbols('y w')
ev = lambda z: sp.Matrix([sp.Integer(1) if n == 0 else z**n for n in range(4)])
I = lambda z: sp.Matrix([(1 - z**(n + 1))/sp.Integer(n + 1) for n in range(4)])
det = sp.Matrix.hstack(ev(sp.Integer(0)), ev(y), I(y), I(w)).det()
quo = sp.cancel(det/(y*(w - y)**2*(1 - y)**2*(1 - w)*(y + y*w + 2*w)))
print('Part 4 quotient:', quo)
assert quo.is_number and quo != 0
print('Part 4 OK')
