#!/usr/bin/env python3
"""certificate-row-13.py -- an exact form of the numerical last step of row 13 (M = 0, m = 1, |Z'| = 4, W_4 = 0)
of the model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The step.  In the model's table of cases (session 168, section 3.3), row 13 ends on "gcd exact, CW 60 digits".
Script CW is the program of session 97. The model's reply was cut in two there; the joined program is
compute-97-1-joined.py in this folder, and this certificate takes its lines from that file. CW treats the system
(N4) in the unknowns a = 2u, y, r:

    E1(a, y) = 0,   E2(a, y, r) = 0,   A1(a, y, r) = 0,   A2(a, y, r) = 0.

Its exact part eliminates r and y and gets two polynomials in a of degree 78, one from A1 and one from A2. Their
gcd has degree 40 and two irreducible factors: f4 = 21a^4 - 56a^3 + 42a^2 - 12a + 1 (four times) and 126 D(a)
(six times). CW leaves out the roots of D(a). At the real roots of f4 it takes, with 60 digits, each real
solution (y, r) of E1 = E2 = 0 and computes a "scaled residual" of A1 and A2. It finds four such solutions, with
residuals between 4.8e-5 and 2.9e-4, and reports that (N4) has no admissible real solution.

What this program shows, with no rounding in parts A to C.
  A.  The exact part of Script CW again: the two eliminants, their gcd and its factors.
  B.  f4 is 21/5 times the coefficient of y^3 in E1. So at the roots of f4 the equation E1 = 0 has degree 2 in y,
      and over K4 = Q[a]/(f4) it reads q2 (y^2 + e1 y + e0) = 0 with q2 not zero. E2 has degree 2 in r there.
  C.  For A = A1 and for A = A2: the resultant of E2 and A in r is a polynomial R_A(a, y). At the class of y in
      K4[y]/(y^2 + e1 y + e0) it is an element A' y + B', whose norm B'^2 - A' B' e1 + A'^2 e0 is the product of
      R_A over the two y. The norm is not zero in K4. K4 is a field, so R_A is not zero at either y at any root
      of f4, and then E2 and A have no common root r. So A1 is not zero, and A2 is not zero, at every solution
      (y, r) of E1 = E2 = 0 at every root of f4, real or complex, admissible or not: the system (N4) has no
      solution with f4(a) = 0.
  D.  Independent arithmetic: at the real roots of f4, the solutions (y, r) of E1 = E2 = 0 and the values of A1
      and A2 there in interval arithmetic with 120 digits, from roots isolated exactly. The enclosures exclude
      zero; the products over the four solutions equal the norms of part C; and the numbers that Script CW
      printed are reproduced.

Not tested: the lemmas of sessions 96 and 97 that lead to (N4), that (N4) is the right system for this leaf, and
why the roots of D(a) (that is D(2u) = 0) need no test here. This program takes the four equations from Script
CW as they stand. Part A of Script CW (the algebra of Theorem 97A) is exact there and is not repeated.

Run:  python certificate-row-13.py      (under a minute; needs sympy and mpmath)
"""
import time

import sympy as sp
from mpmath import iv

T0 = time.time()
ok_all = True


def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)


R = sp.Rational
a, y, r, t = sp.symbols('a y r t')

# ---------------------------------------------------------------- from compute-97-1-joined.py (Script CW), lines 12, 33, 34,
# ---------------------------------------------------------------- 44, 46 to 48, 55 to 60 and 62 to 65
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Da = D(a)                                   # a = 2u
def Gd(z): return Da*(6*z**5 - 15*a*z**4 + 10*a**2*z**3) - a**4*z*D(z)   # 120 D(a) F_d
C3t, rem = sp.div(sp.expand(Gd(t)), sp.expand(t*(t - a)), t)
E1 = sp.expand(C3t.subs(t, y))
Q = sp.cancel((C3t.subs(t, r) - E1)/(r - y))
E2 = sp.expand(30*Da*r*(r - a) - Q)
M = t*(t - 1)*(t - a)*(t - y)*(t - r)
m = [sp.expand(sp.integrate(sp.expand(M*t**k), (t, 0, 1))) for k in range(4)]
A1 = sp.expand(m[1]**2 - m[0]*m[2]); A2 = sp.expand(m[1]*m[2] - m[0]*m[3])
def ip(e, *gens): return sp.Poly(sp.expand(e), *gens, domain='QQ').clear_denoms(convert=True)[1]
PE2 = ip(E2, r, a, y)
PA = [ip(A1, r, a, y), ip(A2, r, a, y)]
R1 = PE2.resultant(PA[0]); R2 = PE2.resultant(PA[1])
PE1 = ip(E1, y, a)
S1 = sp.Poly(R1.as_expr(), y, a).resultant(PE1)
S2 = sp.Poly(R2.as_expr(), y, a).resultant(PE1)
S1 = sp.Poly(S1.as_expr(), a); S2 = sp.Poly(S2.as_expr(), a)
# ---------------------------------------------------------------- end of the lines of Script CW

# ================================================================ Part A: the exact part of Script CW again
print("== Part A: the two eliminants of Script CW, and their gcd")
g = sp.gcd(S1, S2)
facs = sp.factor_list(g.as_expr())[1]
Dq = sp.Poly(sp.numer(sp.together(D(a))), a)
other = [(sp.Poly(f, a, domain='QQ'), mlt) for f, mlt in facs if not sp.rem(Dq, sp.Poly(f, a)).is_zero]
out("A1 t (t - a) divides G_d; the two eliminants in a are not zero and have degrees 78 and 78; their gcd has degree "
    "40 and is f4^4 (126 D(a))^6 up to a constant, with f4 = 21a^4 - 56a^3 + 42a^2 - 12a + 1 irreducible over Q",
    sp.expand(rem) == 0 and S1.degree() == 78 and S2.degree() == 78 and g.degree() == 40
    and sorted((sp.Poly(f, a).degree(), mlt) for f, mlt in facs) == [(4, 4), (4, 6)]
    and len(other) == 1 and other[0][1] == 4 and Dq.degree() == 4
    and sp.expand(other[0][0].as_expr() - (21*a**4 - 56*a**3 + 42*a**2 - 12*a + 1)) == 0
    and other[0][0].is_irreducible)
P = other[0][0]
out("A2 Script CW leaves out a = 0, a = 1 and the roots of D(a); none of them is a root of f4",
    P.eval(0) != 0 and P.eval(1) != 0 and sp.gcd(P, sp.Poly(Dq.as_expr(), a, domain='QQ')).degree() == 0)

# ================================================================ Part B: the field K4, and the two y
print("== Part B: the field K4 = Q[a]/(f4), and the equations E1 = 0 and E2 = 0 over it")


def Kel(e):
    """An expression in a, as an element of K4."""
    return sp.Poly(sp.expand(e), a, domain='QQ').rem(P)


def Kmul(p_, q_):
    return (p_*q_).rem(P)


ZERO, ONE = Kel(0), Kel(1)
cE1 = [Kel(c) for c in sp.Poly(PE1.as_expr(), y).all_coeffs()]              # the coefficients of y^3, y^2, y, 1
out("B1 f4 is 21/5 times the coefficient of y^3 in E1, so at the roots of f4 the equation E1 = 0 has degree 2 in y: "
    "over K4 it is q2 (y^2 + e1 y + e0) = 0, with q2 not zero",
    sp.expand(R(21, 5)*sp.Poly(E1, y).LC() - P.as_expr()) == 0 and len(cE1) == 4 and cE1[0].is_zero
    and not cE1[1].is_zero)
q2i = cE1[1].invert(P)
e1, e0 = Kmul(cE1[2], q2i), Kmul(cE1[3], q2i)
lcE2e = sp.Poly(PE2.as_expr(), r).LC()
lcE2 = Kel(lcE2e) if not lcE2e.has(y) else ZERO
out("B2 E2 has degree 2 in r: its coefficient of r^2 does not depend on y and is not zero in K4; so at every root "
    "of f4 the equations E1 = E2 = 0 have four solutions (y, r), counted with multiplicity",
    sp.Poly(PE2.as_expr(), r).degree() == 2 and not lcE2e.has(y) and not lcE2.is_zero
    and all(sp.Poly(p_.as_expr(), r).degree() == 2 for p_ in PA))

# ---------------------------------------------------------------- L = K4[y]/(y^2 + e1 y + e0); (A, B) means A y + B


def Lmul(x, z):
    AA = Kmul(x[0], z[0])
    return ((Kmul(x[0], z[1]) + Kmul(z[0], x[1]) - Kmul(AA, e1)).rem(P), (Kmul(x[1], z[1]) - Kmul(AA, e0)).rem(P))


def norm(x):
    """The product of A y + B over the two roots y of y^2 + e1 y + e0: an element of K4."""
    return (Kmul(x[1], x[1]) - Kmul(Kmul(x[0], x[1]), e1) + Kmul(Kmul(x[0], x[0]), e0)).rem(P)


yL = (ONE, ZERO)                                                            # the class of y


def at_y(expr):
    """A polynomial in y with coefficients in Q[a], at the class of y."""
    acc = (ZERO, ZERO)
    for c in sp.Poly(expr, y).all_coeffs():
        acc = Lmul(acc, yL)
        acc = (acc[0], (acc[1] + Kel(c)).rem(P))
    return acc


E1L, two = at_y(PE1.as_expr()), (ZERO, Kel(2))
out("B3 self-test of the arithmetic: E1 is zero at the class of y; norm(y - 2) q2 = E1(a, 2) in K4",
    E1L[0].is_zero and E1L[1].is_zero
    and (Kmul(norm((yL[0] - two[0], yL[1] - two[1])), cE1[1]) - Kel(PE1.as_expr().subs(y, 2))).rem(P).is_zero)

# ================================================================ Part C: A1 and A2 at the solutions of E1 = E2 = 0
print("== Part C: A1 and A2 at the solutions (y, r) of E1 = E2 = 0, at every root of f4")
nus = [norm(at_y(Rk.as_expr())) for Rk in (R1, R2)]
out("C1 A1 is not zero at any solution (y, r) of E1 = E2 = 0 at any root of f4, real or complex: the resultant of E2 "
    "and A1 in r, taken at the class of y, has a norm that is not zero in K4, and K4 is a field", not nus[0].is_zero)
out("C2 A2 is not zero at any solution (y, r) of E1 = E2 = 0 at any root of f4, real or complex, in the same way",
    not nus[1].is_zero)
print("   so the system (N4) has no solution with f4(a) = 0, real or complex, admissible or not", flush=True)

# ================================================================ Part D: certified intervals at the real roots
print("== Part D: the same at the real roots of f4, in interval arithmetic with 120 digits")
DPS = 120
iv.dps = DPS
Q_ = lambda q: iv.mpf(int(sp.Rational(q).p))/iv.mpf(int(sp.Rational(q).q))


def ev(p_, Av):
    """A polynomial in a with rational coefficients, at the interval Av."""
    v = iv.mpf(0)
    for c in sp.Poly(p_, a).all_coeffs():
        v = v*Av + Q_(c)
    return v


def evp(poly, vals):
    """A polynomial with rational coefficients in several variables, at intervals."""
    v = iv.mpf(0)
    for mon, cf in poly.terms():
        term = Q_(cf)
        for gen, e in zip(poly.gens, mon):
            if e:
                term = term*vals[gen]**e
        v = v + term
    return v


sure = lambda v: bool(v.a > 0) or bool(v.b < 0)


def near(v, s, digits):
    """The enclosure v rounds to the printed number s, which was printed with this many significant digits:
    v lies within half a unit of the last of these digits."""
    S = R(s)
    e = 0
    while abs(S) >= R(10)**(e + 1):
        e += 1
    while abs(S) < R(10)**e:
        e -= 1
    return bool(abs(v - Q_(S)).b <= Q_(R(1, 2)*R(10)**(e - digits + 1)).a)


def close(p_, q_):
    """Two enclosures agree to 40 digits."""
    return bool(abs(p_ - q_).b < abs(p_).a*Q_(R(1, 10**40)))


def real_roots2(c2, c1, c0):
    """The two real roots of c2 x^2 + c1 x + c0 in ascending order, or None if they are not both real and
    distinct for certain."""
    d = c1**2 - 4*c2*c0
    if not bool(d.a > 0) or not sure(c2):
        return None
    x1, x2 = (-c1 - iv.sqrt(d))/(2*c2), (-c1 + iv.sqrt(d))/(2*c2)
    return (x1, x2) if bool(x1.b < x2.a) else (x2, x1) if bool(x2.b < x1.a) else None


# the numbers in the stored output of compute-97-1-joined.py: a, y and r with 15 digits, the scaled residual
# with 5 digits; the four solutions in the order of y, then r
CW_A = '1.657636487326'
CW = [('-0.20324651255812', '-0.0182398718782603', '0.00015501'), ('-0.20324651255812', '1.2915025599857', '0.00028849'),
      ('0.0612862824481698', '0.0646376080550117', '4.8493e-5'), ('0.0612862824481698', '1.20862508005243', '7.1926e-5')]
Pm = [sp.Poly(mk, a, y, r, domain='QQ') for mk in m]
PAq = [sp.Poly(p_.as_expr(), a, y, r, domain='QQ') for p_ in PA]
cE2 = [sp.Poly(c, a, y, domain='QQ') for c in sp.Poly(PE2.as_expr(), r).all_coeffs()]
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep, not_real, real_sols, values = True, True, True, 0, 0, 0
for (lo, hi), _ in roots:
    Av = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    E1v, E0v = ev(e1.as_expr(), Av), ev(e0.as_expr(), Av)
    dy = E1v**2 - 4*E0v
    if bool(dy.b < 0):
        not_real += 1
        iv.dps = 12
        print("   a in %s: the two y are not real" % Av, flush=True)
        iv.dps = DPS
        continue
    ys = real_roots2(iv.mpf(1), E1v, E0v)
    if ys is None:
        good = False
        continue
    prods, k = [iv.mpf(1), iv.mpf(1)], 0
    for yv in ys:
        rs = real_roots2(*[evp(c, {a: Av, y: yv}) for c in cE2])
        if rs is None:
            good = False
            continue
        for rv in rs:
            at = {a: Av, y: yv, r: rv}
            mm = [evp(pm, at) for pm in Pm]
            A1v, A2v = mm[1]**2 - mm[0]*mm[2], mm[1]*mm[2] - mm[0]*mm[3]     # line 57 of Script CW
            den = (1 + sum((abs(z) for z in mm), iv.mpf(0)))**2              # lines 114, 115
            s1, s2 = abs(A1v)/den, abs(A2v)/den
            sc = s1 if bool(s1.a > s2.b) else s2 if bool(s2.a > s1.b) else None
            good = good and sure(A1v) and sure(A2v) and sc is not None
            values += 2
            for j in range(2):
                prods[j] = prods[j]*evp(PAq[j], at)
            if real_sols < len(CW) and sc is not None:
                rep = (rep and near(Av, CW_A, 15) and near(yv, CW[real_sols][0], 15)
                       and near(rv, CW[real_sols][1], 15) and near(sc, CW[real_sols][2], 5))
            real_sols += 1
            k += 1
            iv.dps = 12
            print("   a in %s, y in %s, r in %s: A1 in %s, A2 in %s, scaled residual in %s"
                  % (Av, yv, rv, A1v, A2v, sc), flush=True)
            iv.dps = DPS
    # parts C and D meet: the product of A over the four solutions is the norm divided by lc(E2)^4
    lc4 = ev(lcE2.as_expr(), Av)**4
    tied = tied and k == 4 and all(close(prods[j], ev(nus[j].as_expr(), Av)/lc4) for j in range(2))
out("D1 f4 has exactly %d real roots; at %d of them the two y are not real; at the other, the four solutions (y, r) "
    "of E1 = E2 = 0 are real and distinct, and the enclosures of A1 and A2 at them exclude zero (%d values)"
    % (len(roots), not_real, values),
    good and P.count_roots() == len(roots) == 2 and not_real == 1 and real_sols == 4 and values == 8)
out("D2 parts C and D agree, to 40 digits: for A1 and for A2 (with the integer factors of Script CW), the product "
    "over the four real solutions equals the norm of part C divided by the fourth power of the coefficient of r^2 "
    "in E2", tied and real_sols == 4)
out("D3 the numbers that Script CW printed are reproduced to the digits printed: a, y and r of its four tested "
    "triples (15 digits) and the four scaled residuals (5 digits)", rep and real_sols == 4)

print("Exact: parts A, B and C (rational numbers and polynomials; C1 and C2 hold at all four roots of f4). "
      "Part D: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: the lemmas of sessions 96 and 97 that lead to the system (N4), that it is the right system for "
      "this leaf, and why the roots of D(a) need no test here.")
print("run time %.1f s" % (time.time() - T0))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
