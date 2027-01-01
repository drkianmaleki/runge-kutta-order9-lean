# Proposed by claude-fable-5-2 in session 139 of fable_math_run.py, 2026-12-17 11:02.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, x, y, p, q, w = sp.symbols('t x y p q w')
mon = [sp.Integer(1), t, t**2, t**3]
ev = lambda a: sp.Matrix([[m.subs(t, a) for m in mon]])
I = lambda a: sp.Matrix([[sp.integrate(m, (t, a, 1)) for m in mon]])
# A1: Fact F
M = sp.Matrix.vstack(ev(1), ev(x), I(x), I(y))
ratio = sp.cancel(M.det()/((1 - x)**4*(1 - y)**2*(x - y)**2))
print("    det[ev_1; ev_x; I_x; I_y] / ((1-x)^4 (1-y)^2 (x-y)^2) =", ratio, flush=True)
out("A1 Fact F: ev_1, ev_x, I_x, I_y independent on cubics for x,y != 1, x != y",
    ratio.is_number and ratio != 0)
# A2: column identity (E'') on a random rational explicit tableau
random.seed(139); s = 6
A = sp.zeros(s, s)
for i_ in range(s):
    for j_ in range(i_):
        A[i_, j_] = R(random.randint(-5, 5), random.randint(1, 7))
c = [sum(A[i_, :]) for i_ in range(s)]
b = [R(random.randint(-5, 5), random.randint(1, 7)) for _ in range(s)]
qs = [R(random.randint(-5, 5), random.randint(1, 7)) for _ in range(4)]
phi = sum(qs[k]*t**k for k in range(4))
good = True
for j_ in range(s):
    lhs = sum(qs[r_ - 1]*(sum(b[l]*c[l]**(r_ - 1)*A[l, j_] for l in range(s))
              - b[j_]*(1 - c[j_]**r_)/r_) for r_ in range(1, 5))
    rhs = sum(b[l]*phi.subs(t, c[l])*A[l, j_] for l in range(s)) - b[j_]*sp.integrate(phi, (t, c[j_], 1))
    good = good and sp.simplify(lhs - rhs) == 0
out("A2 sum_r q_r Delta_r(j) = sum_l b_l phi(c_l) a_lj - b_j int_{c_j}^1 phi (Delta_1 included)", good)
# A3-A5: the three cases of Theorem 139A
b8, b9, b10, b12, c8, c9, y1 = sp.symbols('b8 b9 b10 b12 c8 c9 y1')
a128, a129, a1210, a108, a109, a98 = sp.symbols('a128 a129 a1210 a108 a109 a98')
def coords(E, rows):          # E as a combination of the four rows
    return sp.simplify(sp.Matrix.vstack(*rows).T.LUsolve(E.T))
G9 = b12*a129*ev(1) + b10*a109*ev(y1) - b9*I(c9)
G8 = b12*a128*ev(1) + b10*a108*ev(y1) + b9*a98*ev(c9) - b8*I(c8)
lam = a108/a109
E7 = G8 - lam*G9             # case i <= 7
k7 = coords(E7, [ev(1), ev(c9), I(c9), I(c8)])
out("A3 case i<=7: G8 - lam G9 has no ev_{y1} term; coefficient of I_{c8} is -b8",
    sp.simplify(k7[3] + b8) == 0 and sp.simplify(k7[1] - b9*a98) == 0
    and sp.simplify(k7[2] - lam*b9) == 0)
Psi8 = b12*a128*ev(1) + b10*a108*ev(y1) + b9*a98*ev(c9) - b8*I(y1)
Psi10 = b12*a1210*ev(1) - b10*I(y1)
E8 = Psi8 + Psi10 - lam*G9   # case i = 8
k8 = coords(E8, [ev(1), ev(c9), I(c9), I(y1)])
out("A4 case i=8: folded column has no ev_{y1} term; coefficients b9 a98, lam b9, -(b8+b10)",
    sp.simplify(k8[1] - b9*a98) == 0 and sp.simplify(k8[2] - lam*b9) == 0
    and sp.simplify(k8[3] + b8 + b10) == 0)
G8n = b12*a128*ev(1) + (b10*a108 + b9*a98)*ev(y1) - b8*I(c8)
Psi9 = b12*a129*ev(1) + b10*a109*ev(y1) - b9*I(y1)
mu = a109/(a108 - a98)
E9 = Psi9 + Psi10 - mu*G8n   # case i = 9
k9 = coords(E9, [ev(1), ev(y1), I(y1), I(c8)])
out("A5 case i=9: coefficient of I_{c8} is mu b8, of I_{y1} is -(b9+b10)",
    sp.simplify(k9[3] - mu*b8) == 0 and sp.simplify(k9[2] + b9 + b10) == 0)
# B1: kernel cubic of ev_1, ev_x, ev_y
kc = (t - 1)*(t - x)*(t - y)
out("B1 I_x(k) = -(1-x)^3 (2(1-y)-(1-x))/12 and I_y(k) = -(1-y)^3 (2(1-x)-(1-y))/12",
    sp.expand(sp.integrate(sp.expand(kc), (t, x, 1)) + (1 - x)**3*(2*(1 - y) - (1 - x))/12) == 0
    and sp.expand(sp.integrate(sp.expand(kc), (t, y, 1)) + (1 - y)**3*(2*(1 - x) - (1 - y))/12) == 0)
# C1: the function F of 139.4
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
sg, pp = 3*(p + q)/4, p*q/2
Z1 = lambda u: u**5/5 - sg*u**4/4 + pp*u**3/3
ZZ = lambda u: u**5/20 - sg*u**4/12 + pp*u**3/6
F = lambda u: ZZ(u)*p*D(p) + Z1(p)*u*D(u)
Ups = p**3*(3*p - 5*q)*D(q) - q**3*(3*q - 5*p)*D(p)
out("C1 F(0) = F(p) = 0 and F(q) = p q Upsilon(p,q)/240; Z1(p) = p^4 (3p-5q)/240",
    sp.expand(F(0)) == 0 and sp.expand(F(p)) == 0 and sp.expand(F(q) - p*q*Ups/240) == 0
    and sp.expand(Z1(p) - p**4*(3*p - 5*q)/240) == 0)
print("VERDICT: all parts are exact symbolic identities. Not tested: the frames used by Theorem 139A "
      "(13A, 138.1, 138A(II), 23.0(a)), Proposition 139B (20.1), Lemmas 139.2, 139.3, and the "
      "sketch 139.4 beyond the identity C1.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
