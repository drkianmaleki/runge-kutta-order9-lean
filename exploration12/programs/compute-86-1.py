# Proposed by claude-fable-5-2 in session 86 of fable_math_run.py, 2026-12-16 09:42.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf, sqrt as msqrt

mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u, y, l0, l1, Yi, Y5 = sp.symbols('t u y l0 l1 Yi Y5')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
a = 2*u

out("K1 (tD)' = 5 D(1-t)  [86.1]", sp.expand(sp.diff(t*D(t), t) - 5*D(1 - t)) == 0)

def K4(p, q):
    return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("K2 Q1 = Uhat/(t-1) is a polynomial", sp.expand(Q1*(t - 1) - Uh) == 0)
E3 = sp.expand(126*sp.diff(t*D(t), t).subs(t, a)*Q1.subs(t, 0) + 5*Q1.subs(t, a))
out("K3 E3 = 5(eps*Q1(0) + Q1(2u))  [86.1(ii)]",
    sp.expand(E3 - 5*(eps*Q1.subs(t, 0) + Q1.subs(t, a))) == 0)
pR = sp.Poly(sp.expand(D(1 - a)), u)
out("K4 gcd(E3, D(1-2u)) = 1  [exact]", sp.gcd(sp.Poly(E3, u), pR).degree() == 0)
out("K5 (2u-1)E3 = 5 K4(2u,2u) mod D(1-2u)",
    sp.rem(sp.Poly(sp.expand(E3*(a - 1) - 5*K4(a, a)), u), pR).is_zero)

nu = 2*u**4/(15*D(a))
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
P = t**2 - t**3/(2*u)
Th = G1 + nu*t*D(t) + (t - a)*(l0 + l1*t)*P
out("K6 Theta(0) = Theta(2u) = 0, Theta'(0) = 5nu/126, Theta'(2u) = 5 nu D(1-2u)",
    sp.simplify(Th.subs(t, 0)) == 0 and sp.simplify(Th.subs(t, a)) == 0
    and sp.simplify(sp.diff(Th, t).subs(t, 0) - 5*nu/126) == 0
    and sp.simplify(sp.diff(Th, t).subs(t, a) - 5*nu*D(1 - a)) == 0)
lam_u = 7*u**2/30 + 2*nu*D(u)/u**2
out("K7 Theta(u) = 0 when lambda(u) = 7u^2/30 + 2 nu D(u)/u^2",
    sp.simplify(Th.subs(t, u).subs(l0, lam_u - l1*u)) == 0)

Y4 = -2*u**2
M = sp.Matrix([[u, a, a], [u**2, 4*u**2, 4*u**2], [u**2/2, Y4, Y5]])
out("K8 determinant of the row system = 2u^3 (Y5 - Y4)", sp.expand(M.det() - 2*u**3*(Y5 - Y4)) == 0)
def row(c, Yv):
    rhs = sp.Matrix([c**2/2 - Yv, c**3/3 - 2*u*Yv/3, (u - c)*Yv])
    return [sp.simplify(v) for v in M.LUsolve(rhs)]
r2 = row(a, Yi)
out("K9 node 2u: a_i5 = 0, a_i4 = (Y_i + 2u^2)/(6u), a_i3 = 4u/3 - 4Y_i/(3u)",
    sp.simplify(r2[2]) == 0 and sp.simplify(r2[1] - (Yi + 2*u**2)/(6*u)) == 0
    and sp.simplify(r2[0] - (4*u/3 - 4*Yi/(3*u))) == 0)
out("K10 (c,Y) = (u, u^2/2) gives row 3 and (0,0) gives the zero row",
    all(sp.simplify(v) == 0 for v in row(u, u**2/2))
    and all(sp.simplify(v) == 0 for v in row(sp.Integer(0), sp.Integer(0))))

H1 = sp.expand(8*u**4*D(y) - D(a)*y**2*(3*y**2 - 15*u*y + 20*u**2))
Thy = G1.subs(t, y) + nu*y*D(y) + (y - a)*(u*y/2)*P.subs(t, y)
out("K11 Theta(y) with lambda(y) = u y/2 equals y*H1/(60 D(2u))  [(H1) = 38C's equation]",
    sp.simplify(Thy*60*D(a)/y - H1) == 0)
out("K12 H1(2u) = 0 and dH1/dy(2u) = 20 u^3 D(1-2u)",
    sp.expand(H1.subs(y, a)) == 0
    and sp.expand(sp.diff(H1, y).subs(y, a) - 20*u**3*D(1 - a)) == 0)

s = sp.symbols('s')
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t**(i + j)*(t - 1)*(t - s), (t, 0, 1)))
ratio = sp.cancel(G.det()/D(1 - s))
out("K13 det of the form (Q,h) -> int Q h (t-1)(t-s) on cubics is a nonzero constant times D(1-s)  [86.4]",
    ratio.is_number and ratio != 0)

def q2m(r):
    r = sp.Rational(r)
    return mpf(int(r.p))/mpf(int(r.q))
def ev(expr, uu):
    v = mpf(0)
    for c in sp.Poly(expr, u).all_coeffs():
        v = v*uu + q2m(c)
    return v
rts = pR.real_roots()
out("K14 D(1-2u) has four real roots", len(rts) == 4)
hc = sp.Poly(H1, y).all_coeffs()
dbl = (len(hc) == 5)
cand = 0
for r_ in rts:
    uu = mpf(str(sp.N(r_, 58)))
    aa = 2*uu
    h4, h3, h2, h1, h0 = [ev(c, uu) for c in hc]
    q2 = h4
    q1 = h3 + 2*aa*q2
    q0 = h2 + 2*aa*q1 - aa**2*q2
    rem = max(abs(h1 - (-2*aa*q0 + aa**2*q1)), abs(h0 - aa**2*q0))
    dbl = dbl and rem < mpf('1e-45')
    disc = q1**2 - 4*q2*q0
    line = "u = " + mp.nstr(uu, 25) + "  (2u = " + mp.nstr(aa, 15) + ", D(2u) = " + mp.nstr(ev(D(a), uu), 10) + ")"
    if abs(q2) < mpf('1e-40'):
        print(line, " quadratic degenerates: inspect by hand", flush=True)
        continue
    if disc < 0:
        print(line, " no real y (disc = " + mp.nstr(disc, 8) + ")", flush=True)
        continue
    for yy in ((-q1 - msqrt(disc))/(2*q2), (-q1 + msqrt(disc))/(2*q2)):
        adm = min(abs(yy), abs(yy - uu), abs(yy - aa)) > mpf('1e-30')
        cand += 1 if adm else 0
        print(line, " y = " + mp.nstr(yy, 25), " admissible (y not in {0,u,2u}):", adm, flush=True)
out("K15 at every root of D(1-2u), y = 2u is a double root of H1  [60 digits]", dbl)
print("RESULT: (Z12-R2) with D(1-2u) = 0 has", cand,
      "candidate pairs (u, y) [roots exact, values at 60 digits]; this is a list, not a decision", flush=True)
print("VERDICT: algebra of 86.1, 86.2, 86.4 confirmed; no leaf is decided by this script" if ok_all
      else "VERDICT: an identity failed; see the FAIL lines", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
