# Proposed by claude-fable-5-2 in session 35 of fable_math_run.py, 2026-12-10 14:57.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

t, T, u, S, Pi, c6, c7 = sp.symbols('t T u S Pi c6 c7')
R = sp.Rational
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
def K(a, b):
    a, b = sp.sympify(a), sp.sympify(b)
    return sp.expand(sum(Gi[i, j]*a**i*b**j for i in range(4) for j in range(4)))
for k in range(4):
    val = sp.integrate(sp.expand(w*K(t, T)*t**k), (t, 0, 1))
    check('reproducing property, k=%d' % k, sp.expand(val - T**k) == 0)

D = T**4 - R(20, 9)*T**3 + R(5, 3)*T**2 - R(10, 21)*T + R(5, 126)
D0 = R(5, 126)
tDp = sp.expand(sp.diff(T*D, T))
C = 168*u**3 - 112*u**2 + 21*u - 1
K0, K1, KTT = K(0, T), K(1, T), K(T, T)
nu = T*(T - 1)

# Part 2: Lemma 35.1
check('(K0) K3(0,T) = -60(42T^3-70T^2+35T-5)',
      sp.expand(K0 + 60*(42*T**3 - 70*T**2 + 35*T - 5)) == 0)
check('(K0) T*K3(0,T) = 630 D(T) - 3150 D(1-T)',
      sp.expand(T*K0 - 630*D + 3150*D.subs(T, 1 - T)) == 0)
check('(K1) K3(1,T) = 60(42T^3-56T^2+21T-2)',
      sp.expand(K1 - 60*(42*T**3 - 56*T**2 + 21*T - 2)) == 0)
check('(K1) K3(1,2u) = 120 C(u)', sp.expand(K1.subs(T, 2*u) - 120*C) == 0)
check('K3(T,T) = 60(5+70nu+350nu^2+588nu^3)',
      sp.expand(KTT - 60*(5 + 70*nu + 350*nu**2 + 588*nu**3)) == 0)
G3 = sp.integrate(sp.expand(t*K(t, T)), (t, 0, 1))
check('(KR) (1-T) int t K3 - 1 = -126 D(T)',
      sp.expand((1 - T)*G3 - 1 + 126*D) == 0)
I2 = sp.integrate(sp.expand(K(t, T)*t*(t - T)), (t, 0, 1))
check('(KR) int K3 t (t-T) = -126 D(T)', sp.expand(I2 + 126*D) == 0)
KZ = sp.expand(K0*tDp + D0*KTT + 5*K1*D)
check('(KZ) K3(0,T)(tD)\'(T) + D(0)K3(T,T) = -5 K3(1,T) D(T)', KZ == 0)
check('(KZ) in u: left side = -600 C(u) D(2u)',
      sp.expand((K0*tDp + D0*KTT).subs(T, 2*u) + 600*C*D.subs(T, 2*u)) == 0)

# Part 3: (T6) in its two forms
m = 63*T**3 - 112*T**2 + 63*T - 12
lhs = D0*(T - c6)*(T - c7) - c6*c7*tDp
rhs = D0*T*(T - c6 - c7 - 2*c6*c7*m)
check('(T6): D(0)(T-c6)(T-c7) - c6c7 (tD)\' = (5T/126)(T-c6-c7-2c6c7 m)',
      sp.expand(lhs - rhs) == 0)

# Part 4: the 2x2 system of session 34, Proposition 34.4(a)
U30, U3T = -T*K0, -T*KTT              # U_3 = -T*K3(., T), T = 2u
eqZ0 = U30*(T**2 - T*S + Pi) + U3T*Pi
eqT6 = T - S - 2*Pi*m
J = sp.Matrix([[sp.diff(eqZ0, S), sp.diff(eqZ0, Pi)],
               [sp.diff(eqT6, S), sp.diff(eqT6, Pi)]])
ratio = sp.cancel(J.det()/(T*K1*D))
print('det of the (S,Pi) system / (T*K3(1,T)*D(T)) =', ratio, flush=True)
check('34.4(a): determinant = const * T * K3(1,T) * D(T)',
      ratio.is_number and ratio != 0)
sol = sp.solve([eqZ0, eqT6], [S, Pi], dict=True)
print('34.4(a) system, generic solution:', sol, flush=True)
check('34.4(a) system: unique generic solution is S = T, Pi = 0',
      len(sol) == 1 and sp.simplify(sol[0][S] - T) == 0
      and sp.simplify(sol[0][Pi]) == 0)

# Part 5: coprimality, and the identities behind Lemma 35.2(a)
g = sp.gcd(sp.Poly(C, u), sp.Poly(sp.expand(126*D.subs(T, 2*u)), u))
check('gcd(C(u), D(2u)) = 1', g.degree() == 0)
check('C irreducible over Q', sp.Poly(C, u, domain='QQ').is_irreducible)
U3 = sp.expand(-T*K(t, T))
for k in range(1, 5):
    val = sp.integrate(sp.expand(U3*(t**(k + 1) - t**k)), (t, 0, 1))
    check('int U3 (t^%d - t^%d) = T^%d' % (k + 1, k, k),
          sp.expand(val - T**k) == 0)
b12 = sp.cancel(-126*D/((1 - T)*K1))
print('b_12 as a function of T = 2u:', sp.factor(b12), flush=True)
check('b_12 = -21 D(2u)/(20 (1-2u) C(u))',
      sp.cancel(b12.subs(T, 2*u) + 21*D.subs(T, 2*u)/(20*(1 - 2*u)*C)) == 0)

# Part 6: (X2), sub-case (a)
Xa = sp.expand(5*K1*D + D0*T*KTT)
print('X_a(T) =', sp.factor(Xa), flush=True)
check('X_a(1/2) = 0  (u = 1/4 passes)', Xa.subs(T, R(1, 2)) == 0)
g2 = sp.gcd(sp.Poly(Xa, T), sp.Poly(7*T**2 - 7*T + 1, T))
print('gcd(X_a, 7T^2-7T+1) has degree', g2.degree(),
      ' (0: the other two (X2) values fail in sub-case (a))', flush=True)

# Part 7 (information only): the univariate polynomial of the L-P1 lead
num_r = sp.expand(T*(5*K1*D + D0*KTT))
den_r = sp.expand(5*K1*D + D0*T*KTT)
check('r - 1 = 5 (T-1) K3(1,T) D(T) / den',
      sp.expand(num_r - den_r - 5*(T - 1)*K1*D) == 0)
ZP = sp.expand(sum(Gi[i, j]*num_r**i*den_r**(3 - i)*T**j
                   for i in range(4) for j in range(4)))
ZPp = sp.Poly(ZP, T)
print('Z_P: degree', ZPp.degree(), flush=True)
try:
    cont, facs = sp.factor_list(ZP, T)
    for f, mult in facs:
        fp = sp.Poly(f, T)
        rts = [sp.N(r, 15) for r in fp.real_roots()]
        print('  factor of degree %d, multiplicity %d, real roots T = 2u: %s'
              % (fp.degree(), mult, rts), flush=True)
        for r0 in rts:
            dv = den_r.subs(T, r0)
            if abs(dv) > 1e-12:
                print('     T = %s  u = %s  r = %s'
                      % (r0, r0/2, sp.N(num_r.subs(T, r0)/dv, 12)), flush=True)
except Exception as e:
    print('  factorisation of Z_P skipped:', e, flush=True)

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
