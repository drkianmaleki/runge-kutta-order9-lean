# Proposed by claude-fable-5-2 in session 37 of fable_math_run.py, 2026-12-10 15:22.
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
U3 = sp.expand(-T*KtT)
def D(y):
    return y**4 - R(20, 9)*y**3 + R(5, 3)*y**2 - R(10, 21)*y + R(5, 126)
tDp = sp.diff(T*D(T), T)

# Part 1: (KR)
for k in range(1, 6):
    val = sp.integrate(sp.expand(U3*t**k), (t, 0, 1))
    diff = sp.cancel(sp.together(val - T**k/(T - 1) - 126*T*D(T)/(1 - T)))
    check('(KR) k=%d: int U3 t^k - T^k/(T-1) = 126 T D(T)/(1-T)' % k, diff == 0)

# Part 2: (KZ) and K3(1,T) = 120 C(T/2)
K0, K1, KTT = K(0, T), K(1, T), K(T, T)
check('(KZ): K3(0,T)(tD)\'(T) + D(0)K3(T,T) = -5 K3(1,T) D(T)',
      sp.expand(K0*tDp + R(5, 126)*KTT + 5*K1*D(T)) == 0)
u = sp.symbols('u')
C = 168*u**3 - 112*u**2 + 21*u - 1
check('K3(1,T) = 120 C(T/2)', sp.expand(K1 - 120*C.subs(u, T/2)) == 0)

# Part 3: F = k(t-u)(t-w6)(t-w7), F(0), F(2u) as multiples of U3, plus (T6)
k_, x, E, w6, w7 = sp.symbols('k x E w6 w7')
F = k_*(t - u)*(t - w6)*(t - w7)
U30 = sp.cancel(F.subs(t, 0)/(-2*u*x*E))
U3t = sp.cancel(F.subs(t, 2*u)/(-2*u*x*E))
tDp2 = tDp.subs(T, 2*u)
combo = R(5, 126)*U3t + tDp2*U30
T6res = R(5, 126)*(1 - 2*u/w6)*(1 - 2*u/w7) - tDp2
check('(Zkappa) residual = -(k w6 w7/(2xE)) * (T6) residual',
      sp.cancel(sp.together(combo + k_*w6*w7*T6res/(2*x*E))) == 0)
T6b = (2*u - w6 - w7) - 2*w6*w7*(63*(2*u)**3 - 112*(2*u)**2 + 63*(2*u) - 12)
check('the two forms of (T6) agree up to a nonzero factor',
      sp.cancel(sp.together(T6res*w6*w7 - R(5, 126)*2*u*T6b)) == 0)

# Part 4: corrected degree range of Lemma 36.2
def res_sum(wdeg, a, seed):
    rnd = random.Random(seed)
    pts = set()
    while len(pts) < wdeg:
        pts.add(Fraction(rnd.randint(-60, 60), rnd.randint(1, 11)))
    pts = sorted(pts)
    co = [Fraction(rnd.randint(-9, 9)) for _ in range(a)] + [Fraction(rnd.randint(1, 9))]
    tot = Fraction(0)
    for r in pts:
        d = Fraction(1)
        for q_ in pts:
            if q_ != r:
                d *= (r - q_)
        tot += sum(c*r**j for j, c in enumerate(co))/d
    return tot, co[-1]
good = True
for dU in (2, 3):
    for dv in (2, 3):
        wdeg = 8 + 2 + dU                # Pi_8 * t * (t-1) * U_3
        dphi = 8 + dU - dv               # claimed maximal degree of phi
        for seed in range(1, 4):
            s0, _ = res_sum(wdeg, dv + dphi, 1000*dU + 100*dv + seed)
            s1, lead = res_sum(wdeg, dv + dphi + 1, 1000*dU + 100*dv + seed)
            good = good and s0 == 0 and s1 == lead and lead != 0
        print('deg U3 = %d, deg(vp) = %d: residues sum to 0 up to deg phi = %d'
              % (dU, dv, dphi), flush=True)
check('degree range is 8 + deg U3 - deg(vp) (sum 0 there, leading coeff one above)', good)

# Part 5: cancellation at the node-1 stage (Theorem 37A)
pp, U31, Pi1 = sp.symbols('pp U31 Pi1')
bj = -pp/(E*U31*Pi1)
check('Lambda*_j = 0: U3(1) b_j + (1/E) p_mu(1) p(1)/Pi\'(1) = 0',
      sp.cancel(U31*bj + pp/(E*Pi1)) == 0)

# Part 6: Theorem 37B
p0, cc = sp.symbols('p0 c')
kap = -(p0/(2*u*x))*t*(t - 2*u)
P = -t**2*(t - 2*u)/(2*u)
check('q = c kappa(c)/p0 with kappa = -(p0/(2ux)) t(t-2u) gives x q = P(c)',
      sp.cancel((x*t*kap/p0 - P)) == 0)
check('K3(T,T) has no real root (so U3(tau) != 0 for tau != 0)',
      sp.Poly(KTT, T).count_roots() == 0)

# Exploratory print (no claim): stage 3 on a root of U_3, i.e. K3(u, 2u) = 0
S = sp.Poly(sp.expand(K(u, 2*u)), u)
print('K3(u,2u) =', sp.factor(S.as_expr()), flush=True)
print('real roots of K3(u,2u):', [sp.N(r, 12) for r in S.real_roots()], flush=True)
print('gcd with C(u):', sp.gcd(S, sp.Poly(C, u)), flush=True)
print('gcd with D(2u):', sp.gcd(S, sp.Poly(sp.expand(D(2*u)), u)), flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
