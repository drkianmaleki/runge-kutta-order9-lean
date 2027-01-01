# Proposed by claude-fable-5-2 in session 34 of fable_math_run.py, 2026-12-10 14:43.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

t, s, u, z = sp.symbols('t s u z')
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# Part 1: reproducing kernel of the cubics in L2([0,1], t(1-t)dt)
w = t*(1 - t)
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*w, (t, 0, 1)))
Gi = G.inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
for k in range(4):
    val = sp.integrate(sp.expand(w*K3*t**k), (t, 0, 1))
    check('reproducing property, k=%d' % k, sp.expand(val - s**k) == 0)

def p3(y):
    return 7*(2*y - 1)**3 - 3*(2*y - 1)
def p4(y):
    return 21*(2*y - 1)**4 - 14*(2*y - 1)**2 + 1
kap = sp.cancel(K3*(t - s)/sp.expand(p4(t)*p3(s) - p3(t)*p4(s)))
check('Christoffel-Darboux form, constant %s' % kap, kap.is_number and kap != 0)

# Part 2: Proposition 34.3
C = 168*u**3 - 112*u**2 + 21*u - 1
D4 = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5      # 126*D(2u)
N = 21*z**3 + 7*z**2 - 7*z - 1
check('pi4 - 2 pi3 = (z-1) N',
      sp.expand(21*z**4 - 14*z**2 + 1 - 2*(7*z**3 - 3*z) - (z - 1)*N) == 0)
check('N(4u-1) = 8 C(u)', sp.expand(N.subs(z, 4*u - 1) - 8*C) == 0)
r = sp.cancel(sp.expand(K3.subs({t: 1, s: 2*u}))/C)
check('K3(1,2u) = const*C(u), const %s' % r, r.is_number and r != 0)
check('C irreducible over Q', sp.Poly(C, u, domain='QQ').is_irreducible)

# Part 3: rebuild T(u) of generic (S1) (Theorem 7C and relation (T6))
K = sp.expand(K3.subs(s, 2*u))            # K3(t, 2u)
U3 = sp.expand(-2*u*K)
P = -t**2*(t - 2*u)/(2*u)
F1 = sp.expand(2*u*(U3.subs(t, u)*P - P.subs(t, u)*U3))
qq, rr = sp.div(sp.Poly(F1, t), sp.Poly(t - u, t))
check('F1 vanishes at t = u', rr.is_zero)
co = qq.all_coeffs()
check('F1/(t-u) is a quadratic in t', len(co) == 3)
q2, q1, q0 = co
S, Pr, tau = -q1/q2, q0/q2, 2*u
T6 = sp.together(tau - S - 2*Pr*(63*tau**3 - 112*tau**2 + 63*tau - 12))
Tnum = sp.expand(sp.numer(T6))
print('T numerator =', sp.factor(Tnum), flush=True)
check('C divides T', sp.rem(Tnum, C, u) == 0)
num, den = sp.fraction(sp.cancel(Tnum/(C*D4)))
check('T = const * u^k * C(u) * D(2u)',
      den.is_number and len(sp.Poly(num, u).terms()) == 1)

# Part 4: the new condition (V): U3(2u) + 4 U3(u) = 0
V = sp.expand(K.subs(t, 2*u) + 4*K.subs(t, u))
print('V(u) =', sp.factor(V), flush=True)
g = sp.gcd(sp.Poly(V, u), sp.Poly(C, u))
check('gcd(V, C) = 1  (generic (S1) empty)', g.degree() == 0)
res = sp.resultant(V, C, u)
check('resultant(V, C) = %s is nonzero' % res, res != 0)
print('gcd(V, T) =', sp.factor(sp.gcd(V, Tnum)), ' (information only)', flush=True)

# Part 5: the hand reduction of section 3.4
W2 = sp.expand(2*(u - 1)*N.subs(z, 2*u - 1)
               - u*(2*u - 1)*sp.diff(N, z).subs(z, 4*u - 1))
check('W2 = -2(840u^4-560u^3-42u^2+71u-8)',
      sp.expand(W2 + 2*(840*u**4 - 560*u**3 - 42*u**2 + 71*u - 8)) == 0)
check('W2 mod C = 294u^2 - 152u + 16',
      sp.expand(sp.rem(W2, C, u) - (294*u**2 - 152*u + 16)) == 0)
check('u*V + 4*kap*pi3(4u-1)*W2 = 0 mod C',
      sp.rem(sp.expand(u*V + 4*kap*p3(2*u)*W2), C, u) == 0)

# Part 6: numerics at the roots of C
for rt in sp.Poly(C, u).nroots(n=30):
    rt = sp.re(rt)
    ratio = (U3.subs({t: 2*rt, u: rt})/U3.subs({t: rt, u: rt})).evalf(15)
    print('u = %s   U3(2u)/U3(u) = %s   (needed: -4)' % (sp.N(rt, 12), ratio), flush=True)
    check('ratio differs from -4 at u = %s' % sp.N(rt, 8), abs(ratio + 4) > 1e-3)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
