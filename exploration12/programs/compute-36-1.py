# Proposed by claude-fable-5-2 in session 36 of fable_math_run.py, 2026-12-10 15:11.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
from fractions import Fraction
import sympy as sp

t, T = sp.symbols('t T')
R = sp.Rational
ok = True
def check(name, cond):
    global ok
    cond = bool(cond)
    ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# reproducing kernel of the cubics in L2([0,1], t(1-t)dt)
w = t*(1 - t)
Gm = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*w, (t, 0, 1)))
Gi = Gm.inv()
def K(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
KtT = K(t, T)
z, s = 2*t - 1, 2*T - 1
pi3 = lambda y: y*(7*y**2 - 3)
pi4 = lambda y: 21*y**4 - 14*y**2 + 1

# Part 1
check('Christoffel-Darboux: (8/15)(t-T) K3 = pi4(z)pi3(s) - pi3(z)pi4(s)',
      sp.expand(R(8, 15)*(t - T)*KtT - (pi4(z)*pi3(s) - pi3(z)*pi4(s))) == 0)
lc = sp.Poly(KtT, t).coeff_monomial(t**3)
ratio = sp.cancel(lc/sp.expand(pi3(s)))
print('lc_t K3 / pi3(2T-1) =', ratio, flush=True)
check('leading coefficient of K3 in t = const * pi3(2T-1)',
      ratio.is_number and ratio != 0)

# Part 2
disc = sp.Poly(sp.discriminant(KtT, t), T)
print('disc_t K3(t,T): degree', disc.degree(), flush=True)
check('disc_t K3(t,T) has no real root (K3(.,T) squarefree for real T)',
      disc.count_roots() == 0)
check('disc_t K3(t,T) > 0 at T = 0', disc.eval(0) > 0)
KTT = sp.Poly(K(T, T), T)
check('K3(T,T) has no real root', KTT.count_roots() == 0)

# Part 3
K0, K1 = K(0, T), K(1, T)
res = sp.resultant(K0, K1, T)
print('resultant(K3(0,T), K3(1,T)) =', res, flush=True)
check('K3(0,T) and K3(1,T) have no common root', res != 0)

# Part 4: Lemma 6.1 (the six-node rule exists)
U3 = sp.expand(-T*KtT)
for k in range(3):
    val = sp.integrate(sp.expand(t*(t - T)*(t - 1)*U3*t**k), (t, 0, 1))
    check('int t(t-T)(t-1) U3 t^%d = 0' % k, sp.expand(val) == 0)

# Part 5: case (X2)
check('T = 1/2: K3(t,1/2) is a multiple of 7z^2 - 3',
      sp.rem(KtT.subs(T, R(1, 2)), sp.expand(7*z**2 - 3), t) == 0
      and sp.degree(KtT.subs(T, R(1, 2)), t) == 2)
for sgn in (1, -1):
    s0 = sgn*sp.sqrt(21)/7
    T0 = (1 + s0)/2
    Kx = sp.expand(KtT.subs(T, T0))
    c3 = sp.simplify(sp.Poly(Kx, t).coeff_monomial(t**3))
    v1 = sp.simplify(Kx.subs(t, R(1, 2)))
    v2 = sp.simplify(sp.expand(Kx.subs(t, (1 - s0)/2)))
    check('s = %+d*sqrt(3/7): deg_t K3 = 2 and roots t = 1/2, (1-s)/2' % sgn,
          c3 == 0 and v1 == 0 and v2 == 0)
for k in range(4):
    val = sp.integrate(sp.expand(t*(1 - t)*pi3(z)*t**k), (t, 0, 1))
    if k < 3:
        check('int t(1-t) pi3(2t-1) t^%d = 0' % k, val == 0)
    else:
        check('int t(1-t) pi3(2t-1) t^3 != 0 (no five-node rule of degree 8)',
              val != 0)
lob = lambda k: 2*R(49, 90)*R(3, 7)**(k//2) + 2*R(1, 10) + (R(32, 45) if k == 0 else 0)
for k in (0, 2, 4, 6):
    check('Lobatto(5) exact on z^%d' % k, lob(k) == R(2, k + 1))
check('Lobatto(5) not exact on z^8', lob(8) != R(2, 9))

# Part 6: X_a of session 35
D = T**4 - R(20, 9)*T**3 + R(5, 3)*T**2 - R(10, 21)*T + R(5, 126)
Xa = sp.expand(5*K1*D + R(5, 126)*T*K(T, T))
check('X_a divisible by (2T-1)(7T^2-7T+1)',
      sp.rem(Xa, sp.expand((2*T - 1)*(7*T**2 - 7*T + 1)), T) == 0)
print('X_a =', sp.factor(Xa), flush=True)

# Part 7: residue identity behind Lemma 36.2
def residue_test(m, seed):
    rnd = random.Random(seed)
    pts = set()
    while len(pts) < 8 + m:
        pts.add(Fraction(rnd.randint(-40, 40), rnd.randint(1, 9)))
    pts = sorted(pts)
    def dprod(r):
        out = Fraction(1)
        for q in pts:
            if q != r:
                out *= (r - q)
        return out
    res = []
    for deg in (m + 6, m + 7):
        co = [Fraction(rnd.randint(-9, 9)) for _ in range(deg)] + [Fraction(rnd.randint(1, 9))]
        f = lambda x: sum(c*x**k for k, c in enumerate(co))
        S = sum(f(r)/dprod(r) for r in pts)
        res.append((S, co[-1]))
    return res
allgood = True
for m in (4, 5):
    for seed in range(1, 6):
        (S0, _), (S1, lead) = residue_test(m, 100*m + seed)
        allgood = allgood and S0 == 0 and S1 == lead
check('sum of f/Pi*\' over 8+m points: 0 for deg f = m+6, lc(f) for deg f = m+7 (m = 4, 5)',
      allgood)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
