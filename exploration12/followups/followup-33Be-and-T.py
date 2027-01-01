# Follow-up by Claude Opus 5.5, 10 December 2026 (not a script of the Fable runs).
# Session 33's agenda: "I: the univariate T(u) of L-alpha; then test each root against 33B(e)".
# U(t; tau) is built exactly as in Scripts F (session 6) and I (session 8); in (S1) tau = 2u and b_1 = (int U - 1)/U(0) (Corollary 6B).
import sympy as sp
t, T, u = sp.symbols('t tau u')
k = sp.symbols('k0:5')
U = sum(k[j]*t**j for j in range(5))
U = sp.expand(U.subs(sp.solve([sp.integrate(U*t**j, (t, 0, 1)) - T**j for j in range(1, 5)] + [U.subs(t, 1)], k, dict=True)[0]))
intU1, U0 = sp.integrate(U, (t, 0, 1)) - 1, U.subs(t, 0)
Dm = lambda x: x**4 - sp.Rational(20, 9)*x**3 + sp.Rational(5, 3)*x**2 - sp.Rational(10, 21)*x + sp.Rational(5, 126)   # monic Radau quartic
assert (Dm(0), Dm(1), sp.integrate(Dm(t), (t, 0, 1))) == (sp.Rational(5, 126), sp.Rational(1, 126), sp.Rational(1, 630))
C = sp.Poly(168*u**3 - 112*u**2 + 21*u - 1, u)
T_printed = -u*(168*u**3 - 112*u**2 + 21*u - 1)*(2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5)   # Script I, Part B
assert sp.expand(T_printed + 126*u*C.as_expr()*Dm(2*u)) == 0
print('PASS T(u) = -126 u C(u) D(2u), C = 168u^3 - 112u^2 + 21u - 1')
assert C.is_irreducible and sp.discriminant(C.as_expr(), u) == 39200
print('PASS C irreducible over Q, discriminant 39200, real roots', [sp.N(r, 15) for r in sp.real_roots(C)])
e = sp.expand((25*intU1 - U0).subs(T, 2*u))
assert sp.expand(e + 630*Dm(2*u)) == 0
print('PASS 25(int U - 1) - U(0) = -630 D(2u) at tau = 2u: b_1 = 1/25 exactly where D(2u) = 0, and nowhere else')
b1 = sp.cancel((intU1/U0).subs(T, 2*u))
assert sp.Poly(sp.numer(sp.together(b1 - sp.Rational(1, 24))), u).rem(C).is_zero
print('PASS b_1 = 1/24 on every root of C, so 33B(e) (b_1 != 1/25) holds there')
print('ALL PASS')
