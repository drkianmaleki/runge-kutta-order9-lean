#!/usr/bin/env python3
"""certificate-row-14.py -- an exact form of the numerical last steps of row 14 (M = 0, m = 1, |Z'| = 4,
dim W_4 = 1; Frames A and B) of the model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The steps.  In the model's table of cases (session 168, section 3.3), row 14 is of class N for Frames A and B:
it ends on "(R9) of 123A and the values of DU to DY, 60 digits". The programs of Frames A and B are
compute-120-1.py to compute-125-1.py and compute-127-1.py (Scripts DT, DU, DV, DW, DX, DY, EA). Their numerical
statements are made at the same points as in rows 15 and 18: u is a real root of a polynomial P12 of degree 12,
y is the common root of G(u, .) and K~(u, .), and n1 < n2 are the two other roots of G(u, .) ("the other
twins"). With 60 digits, at the two real points that exist, they report:

  (E)    T_y(n1) and T_y(n2) are not zero, T_y(z) = K~(u, z) + 15 D(2u) z (z - 2u)(z - y)
                                                                   DT B, DV B, DW B2, DX B2, DY B2, EA C2
  (K)    K~(u, n1) and K~(u, n2) are not zero                                                      DX B2
  (E2)   u is not a root of G(u, .)  ("u is not a twin of 2u")                                     DU A3
  (Q)    the quadrature rule on the six nodes 0, 2u, y, n1, n2, 1 is exact to degree 8             DW B1
  (R9)   B_9 h_9^2 (3 h_10 - 2 h_9) g(c_9) + B_10 h_10^3 g(c_10) is not zero for (c_9, c_10) = (n1, n2) and
         (n2, n1), with h = 1 - c, g(z) = z (z - 2u) T_y(z) and B the weights of that rule                DW B3
  (TM)   int_0^1 t (1 - t)^3 (t - u)(t - 2u)(t - y)(t + 1 - 2w) dt is not zero for w = n1 and for w = n2  DW B4
  (3:2)  no two of the interior nodes 2u, y, n1, n2 have 1 - c in the ratio 3 : 2                   DX B3

Two more numerical statements are made at other points, and each has an exact form in its own script:
  DX C1  at the roots of G(u, u): G(u, (3u - 1)/2) is not zero                  exact in DX, check A3
  DY C1  at the roots of G(u, 0): (3u - 1)/2 is no twin of u                     exact in DY, check A5

What this program shows, with no rounding in parts A to D and in F1, F2.
  A.  The points are those of the scripts: the resultant of G and K~ is a constant times the cube of a quartic
      times an irreducible polynomial P12 of degree 12, and over K = Q[u]/(P12) the common root is y0 in K, with
      G = g3 (t - y0)(t^2 + e1 t + e0). This is the setting of the model's Lemma 142.1 and Script EP.
  B.  At every root of P12, real or complex, the six nodes 0, 2u, y0, n, n', 1 are distinct (n, n' are the roots
      of t^2 + e1 t + e0).
  C.  (K), (E), (E2), (TM) and (3:2) at every root of P12, real or complex. A condition Phi on the twin n is
      computed as an element A t + B of K[t]/(t^2 + e1 t + e0); its norm B^2 - A B e1 + A^2 e0 is the product of
      Phi over the two twins, and it is not zero in K. K is a field, so Phi is not zero at either twin at any
      root of P12 (Lemma 142.1).
  D.  (Q) and (R9), in the same way.
  E.  Independent arithmetic: at the real roots of P12, the same quantities in interval arithmetic with 120
      digits, from roots isolated exactly. Every enclosure excludes zero; each product over the two twins equals
      the norm of parts C and D, so the exact parts and the interval part speak of the same quantities; and the
      numbers that the seven scripts printed at these points are reproduced.
  F.  The two statements at other points: the exact facts of Scripts DX and DY are computed again (F1, F2), and
      the numbers that the two scripts printed there are reproduced in interval arithmetic (F3, F4).

The sum (R9) of Script DW is the sum of Script DR (row 15) and of Script EB (row 18) at the same points.

Not tested: the theorems of sessions 119 to 127 that lead to these tests, that they are the right conditions for
this leaf, and why the points with D(2u) = 0 (the quartic factor of the resultant) need no test here. This
program takes the formulas and the sets of points from the scripts as they stand. The exact parts of the scripts
are not repeated, except the resultant and the two facts of part F. The two further tests that Script DX prints
under C1 are not part of its decision (the account, Theorem 124A) and are not treated here. The two enumerations
of case patterns (DU B, DV C, EA B1 and B2) are exact in the scripts and are not repeated. Frame C of this row
is closed in the model's account without numbers (126A, 126B; Script DZ) and is not part of this program.

Run:  python certificate-row-14.py      (under a minute; needs sympy and mpmath)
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
u, y, t, w = sp.symbols('u y t w')

# ---------------------------------------------------------------- from compute-123-1.py (Script DW), lines 14, 18, 19,
# ---------------------------------------------------------------- 44 to 46, 51 and 58 to 61 (line 19 keeps the remainder here)
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()                                                       # K~(u, t)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
TM = sp.integrate(sp.expand(t*(1 - t)**3*(t - u)*(t - 2*u)*(t - y)*(t + 1 - 2*w)), (t, 0, 1))
Res = sp.resultant(G, sp.expand(Kt.subs(t, y)), y)
Dq = sp.Poly(sp.fraction(sp.together(D(2*u)))[0], u)
keep = [sp.Poly(f, u) for f, mlt in sp.factor_list(Res)[1]
        if sp.Poly(f, u).degree() > 0 and not sp.rem(Dq, sp.Poly(f, u)).is_zero]
# ---------------------------------------------------------------- from compute-124-1.py (Script DX), lines 29 to 32
CD = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
Guu = sp.Poly(sp.expand(G.subs(y, u)), u)
G32 = sp.Poly(sp.expand(G.subs(y, (3*u - 1)/2)), u)
gA = sp.gcd(Guu, G32)
# ---------------------------------------------------------------- from compute-125-1.py (Script DY), lines 40 to 42
G0 = sp.Poly(sp.expand(G.subs(y, 0)), u)
Gh = sp.Poly(sp.fraction(sp.together(G.subs({u: u/2, y: (3*u - 1)/2}, simultaneous=True)))[0], u)
g5 = sp.gcd(G0, Gh)
# ---------------------------------------------------------------- end of the lines of the scripts

# ================================================================ Part A: the points, and the field K
print("== Part A: the points of the scripts, and the field K = Q[u]/(P12)")
fl = sp.factor_list(Res)[1]
quartics = [sp.Poly(f, u) for f, m in fl if sp.Poly(f, u).degree() == 4]
out("A1 (t - 2u) divides K; Res_y(G, K~) = const * quartic^3 * P12: the factor degrees are [(4, 3), (12, 1)]; the "
    "quartic is the numerator of D(2u), which the scripts leave out; P12 is kept and is irreducible over Q",
    Kr.is_zero and sorted((sp.Poly(f, u).degree(), m) for f, m in fl) == [(4, 3), (12, 1)]
    and len(keep) == 1 and keep[0].degree() == 12 and len(quartics) == 1 and Dq.degree() == 4
    and sp.rem(Dq, quartics[0]).is_zero and sp.Poly(keep[0].as_expr(), u, domain='QQ').is_irreducible)
P = sp.Poly(keep[0].as_expr(), u, domain='QQ')
lcG, lcK = sp.Poly(G, y).LC(), sp.numer(sp.together(sp.Poly(Kt, t).LC()))
out("A2 nothing is lost in the elimination: the leading coefficients of G in y and of K~ in t have no common root, "
    "so the u of every common point is a root of the resultant",
    sp.gcd(sp.Poly(lcG, u), sp.Poly(lcK, u)).degree() == 0)


def Kel(e):
    """An expression in u, as an element of K."""
    return sp.Poly(sp.expand(e), u, domain='QQ').rem(P)


def Kmul(a, b):
    return (a*b).rem(P)


def Kprod(xs):
    acc = Kel(1)
    for x in xs:
        acc = Kmul(acc, x)
    return acc


ZERO, ONE = Kel(0), Kel(1)
lin = [h for h in sp.subresultants(G, Kt.subs(t, y), y) if sp.degree(h, y) == 1][0]
s1, s0 = [Kel(c) for c in sp.Poly(lin, y).all_coeffs()]
y0 = Kmul(-s0, s1.invert(P))
g3, g2, g1, g0 = [Kel(c) for c in sp.Poly(G, y).all_coeffs()]
g3i = g3.invert(P)
e1 = (Kmul(g2, g3i) + y0).rem(P)
e0 = (Kmul(g1, g3i) + Kmul(e1, y0)).rem(P)


def Kpoly_at(expr, var, z):
    """A polynomial in var with coefficients in Q[u], at the element z of K."""
    acc = ZERO
    for c in sp.Poly(expr, var).all_coeffs():
        acc = (Kmul(acc, z) + Kel(c)).rem(P)
    return acc


out("A3 y0 in K is a common root of G(u, .) and K~(u, .), and G = g3 (t - y0)(t^2 + e1 t + e0) over K",
    Kpoly_at(G, y, y0).is_zero and Kpoly_at(Kt, t, y0).is_zero and (g0 + Kmul(g3, Kmul(e0, y0))).rem(P).is_zero)

# ---------------------------------------------------------------- L = K[t]/(t^2 + e1 t + e0); (A, B) means A t + B


def Lmul(x, z):
    A1, B1 = x
    A2, B2 = z
    AA = Kmul(A1, A2)
    return ((Kmul(A1, B2) + Kmul(A2, B1) - Kmul(AA, e1)).rem(P), (Kmul(B1, B2) - Kmul(AA, e0)).rem(P))


def Ladd(x, z):
    return (x[0] + z[0], x[1] + z[1])


def Lsub(x, z):
    return (x[0] - z[0], x[1] - z[1])


def Lq(q, x):
    """A rational number times an element of L."""
    return (x[0]*sp.Rational(q), x[1]*sp.Rational(q))


def Lk(a):
    """An element of K, in L."""
    return (ZERO, a)


def Lprod(xs):
    acc = Lk(ONE)
    for x in xs:
        acc = Lmul(acc, x)
    return acc


def norm(x):
    """The product of A n + B over the two roots n of t^2 + e1 t + e0: an element of K (Lemma 142.1)."""
    A, B = x
    return (Kmul(B, B) - Kmul(Kmul(A, B), e1) + Kmul(Kmul(A, A), e0)).rem(P)


def Lzero(x):
    return x[0].is_zero and x[1].is_zero


tL = (ONE, ZERO)                                # the twin n
tpL = (-ONE, (-e1).rem(P))                      # the other twin n' = -e1 - n
uK, twou = Kel(u), Kel(2*u)
X = [Lk(ZERO), Lk(twou), Lk(y0), tL, tpL, Lk(ONE)]      # the six nodes, in the order of Script DW (line 80)
out("A4 self-test of the arithmetic: n + n' = -e1 and n n' = e0; norm(n - 2) g3 (2 - y0) = G(u, 2); G(u, n) = 0",
    Lzero(Lsub(Ladd(tL, tpL), Lk((-e1).rem(P)))) and Lzero(Lsub(Lmul(tL, tpL), Lk(e0)))
    and (Kmul(Kmul(norm(Lsub(tL, Lk(Kel(2)))), g3), (Kel(2) - y0).rem(P)) - Kel(G.subs(y, 2))).rem(P).is_zero
    and Lzero(Ladd(Ladd(Ladd(Lmul(Lk(g3), Lprod([tL, tL, tL])), Lmul(Lk(g2), Lprod([tL, tL]))), Lmul(Lk(g1), tL)), Lk(g0))))

# ================================================================ Part B: the six nodes
print("== Part B: the six nodes 0, 2u, y0, n, n', 1 at every root of P12")


def node_poly(nodes):
    """Coefficients c_0, ..., c_m in L of prod (x - node) = sum c_i x^(m - i)."""
    cs = [Lk(ONE)]
    for nd in nodes:
        new = cs + [Lk(ZERO)]
        for i in range(1, len(new)):
            new[i] = Lsub(new[i], Lmul(nd, cs[i - 1]))
        cs = new
    return cs


def integral(cs, shift=0):
    """int_0^1 x^shift * sum c_i x^(m - i) dx."""
    m = len(cs) - 1
    acc = Lk(ZERO)
    for i, c in enumerate(cs):
        acc = Ladd(acc, Lq(R(1, m - i + shift + 1), c))
    return acc


def weight_parts(j):
    """Numerator and denominator of the weight of node j: B_j = int_0^1 prod_{k != j} (x - x_k) dx / prod_{k != j} (x_j - x_k)."""
    others = [X[k] for k in range(6) if k != j]
    return integral(node_poly(others)), Lprod([Lsub(X[j], o) for o in others])


N3, D3 = weight_parts(3)
N4, D4 = weight_parts(4)
out("B1 the six nodes are distinct at every root of P12: 2u, 2u - 1, y0, y0 - 1 and y0 - 2u are not zero in K, and "
    "the norm of the product of the differences of n from 0, 2u, y0, n', 1 is not zero in K",
    not twou.is_zero and not (twou - ONE).rem(P).is_zero and not y0.is_zero and not (y0 - ONE).rem(P).is_zero
    and not (y0 - twou).rem(P).is_zero and not norm(D3).is_zero and not norm(D4).is_zero)

# ================================================================ Part C: (K), (E), (E2), (TM), (3:2), exactly
print("== Part C: the statements (K), (E), (E2), (TM) and (3:2) of the scripts, exactly")
D2u = Kel(D(2*u))
Kt_coeffs = [Kel(c) for c in sp.Poly(Kt, t).all_coeffs()]


def Kt_at(z):
    """K~(u, z) for z in L."""
    acc = Lk(ZERO)
    for c in Kt_coeffs:
        acc = Ladd(Lmul(acc, z), Lk(c))
    return acc


def Ty(z):
    """T_y(z) = K~(u, z) + 15 D(2u) z (z - 2u)(z - y0): line 64 of Script DW with lam = y, and the same line in
    Scripts DT (27), DV (24), DX (19), DY (21) and EA (20)."""
    return Ladd(Kt_at(z), Lmul(Lk((15*D2u).rem(P)), Lprod([z, Lsub(z, Lk(twou)), Lsub(z, Lk(y0))])))


nu_K = norm(Kt_at(tL))
out("C1 (K) at every root of P12, K~(u, n) is not zero at either other twin (the norm is not zero in K); with A3, "
    "exactly one root of G(u, .) is a root of K~(u, .)", not nu_K.is_zero)
nu_T = norm(Ty(tL))
out("C2 (E) T_y(n) is not zero at either other twin at any root of P12 (the norm is not zero in K)",
    not nu_T.is_zero)
GuuK = Kpoly_at(G, y, uK)                                                   # G(u, u) as an element of K
out("C3 (E2) u is not a root of G(u, .) at any root of P12: G(u, u) is not zero in K, and it equals "
    "g3 (u - y0)(u^2 + e1 u + e0) there",
    not GuuK.is_zero and (GuuK - Kel(Guu.as_expr())).rem(P).is_zero
    and (GuuK - Kprod([g3, (uK - y0).rem(P), (Kmul(uK, uK) + Kmul(e1, uK) + e0).rem(P)])).rem(P).is_zero)
tm1, tm0 = [Kpoly_at(c, y, y0) for c in sp.Poly(sp.expand(TM), w).all_coeffs()]    # TM(u, y0, w) = tm1 w + tm0
nu_TM = norm((tm1, tm0))
out("C4 (TM) the integral of Script DW (line 51) at y = y0 is tm1 w + tm0 with tm1, tm0 in K; at w = n it is not "
    "zero at either twin at any root of P12 (the norm is not zero in K)",
    sp.Poly(sp.expand(TM), w).degree() == 1 and not nu_TM.is_zero)


def ratio(a, b):
    """2 (1 - a) - 3 (1 - b): zero exactly when 1 - a and 1 - b are in the ratio 3 : 2 (line 87 of Script DX)."""
    return Lsub(Lq(2, Lsub(Lk(ONE), a)), Lq(3, Lsub(Lk(ONE), b)))


r_K = [ratio(Lk(twou), Lk(y0)), ratio(Lk(y0), Lk(twou))]                    # the pairs without a twin: in K
r_L = [ratio(Lk(twou), tL), ratio(tL, Lk(twou)), ratio(Lk(y0), tL), ratio(tL, Lk(y0)), ratio(tL, tpL)]
nu_32 = [norm(x) for x in r_L]                                              # the pairs with a twin: norms
out("C5 (3:2) no two of the interior nodes 2u, y0, n, n' have 1 - c in the ratio 3 : 2 at any root of P12: for the "
    "twelve ordered pairs, two elements of K and five norms are not zero",
    all(x[0].is_zero and not x[1].rem(P).is_zero for x in r_K) and all(not v.is_zero for v in nu_32))
prod_32 = Kprod([r_K[0][1].rem(P), r_K[1][1].rem(P)] + nu_32)

# ================================================================ Part D: (Q) and (R9), exactly
print("== Part D: the statements (Q) and (R9) of Script DW (lines 80 to 104), exactly")
omega = node_poly(X)
out("D1 (Q) the six-node rule is exact to degree 8 at every root of P12: the nodes are distinct (B1) and "
    "int_0^1 omega(x) x^i dx = 0 for i = 0, 1, 2, as elements of K[t]/(t^2 + e1 t + e0)",
    all(Lzero(integral(omega, i)) for i in range(3)))


def g_(z):
    """g(z) = z (z - 2u) T_y(z), line 92 of Script DW."""
    return Lprod([z, Lsub(z, Lk(twou)), Ty(z)])


x9, x10 = X[3], X[4]
h9, h10 = Lsub(Lk(ONE), x9), Lsub(Lk(ONE), x10)
# line 101:  t1 = B_9 h9^2 (3 h10 - 2 h9) g(c9),  t2 = B_10 h10^3 g(c10);  with B_9 = N3/D3 and B_10 = N4/D4,
# (t1 + t2) D3 D4 = N3 D4 h9^2 (3 h10 - 2 h9) g(c9) + N4 D3 h10^3 g(c10)
S_num = Ladd(Lprod([N3, D4, h9, h9, Lsub(Lq(3, h10), Lq(2, h9)), g_(x9)]),
             Lprod([N4, D3, h10, h10, h10, g_(x10)]))
nu = norm(S_num)
out("D2 (R9) is not zero in either order at any root of P12, real or complex: the norm of its numerator is not "
    "zero in K, and K is a field", not nu.is_zero)

# ================================================================ Part E: certified intervals at the real roots
print("== Part E: the same quantities at the real roots of P12, in interval arithmetic with 120 digits")
DPS = 120
iv.dps = DPS
Q_ = lambda r: iv.mpf(int(sp.Rational(r).p))/iv.mpf(int(sp.Rational(r).q))


def ev(p_, U):
    """A polynomial in u with rational coefficients, at the interval U."""
    v = iv.mpf(0)
    for c in sp.Poly(p_, u).all_coeffs():
        v = v*U + Q_(c)
    return v


def ev2(expr, var, U, Z):
    """A polynomial in u and var, at the intervals U and Z."""
    v = iv.mpf(0)
    for c in sp.Poly(expr, var).all_coeffs():
        v = v*Z + ev(c, U)
    return v


def iv_weight(nodes, j):
    others = [nodes[k] for k in range(6) if k != j]
    cs = [iv.mpf(1)]
    for nd in others:
        new = cs + [iv.mpf(0)]
        for i in range(1, len(new)):
            new[i] = new[i] - nd*cs[i - 1]
        cs = new
    num = sum((c/(len(cs) - i) for i, c in enumerate(cs)), iv.mpf(0))
    den = iv.mpf(1)
    for o in others:
        den = den*(nodes[j] - o)
    return num/den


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


def close(a, b):
    """Two enclosures agree to 40 digits."""
    return bool(abs(a - b).b < abs(a).a*Q_(R(1, 10**40)))


# the numbers in the stored outputs of the seven scripts at the two real points, in the order of u. The number
# after a name is the number of digits printed: u15, y15 from DT and DU; u12, y12 from DV to EA; n12 from DT, DU
# and EA; n9 from DW, DX and DY; T12 from DT; T8 from DV to EA; K8 from DX; dmin8 from DU; w6, R9 (5 digits) and
# TM6 from DW.
PRINTED = [
    dict(u15='0.232705638291241', y15='1.33618959076265', u12='0.232705638291', y12='1.33618959076',
         n12=('0.156749024014', '0.799784829169'), n9=('0.156749024', '0.799784829'),
         T12=('0.00192560518864', '-0.00521046902732'), T8=('0.0019256052', '-0.005210469'),
         K8=('0.00024459391', '-0.000984718'), dmin8='0.075956614',
         w6=('0.04491', '0.345916', '-0.000231348', '0.249918', '0.296409', '0.063078'),
         R9=(('1.7978e-5', '-3.3149e-6', '1.4663e-5'), ('-3.5254e-5', '-1.3961e-5', '-4.9215e-5')),
         TM6=('-0.000835341', '0.000248879')),
    dict(u15='0.441617116131536', y15='0.358927336423818', u12='0.441617116132', y12='0.358927336424',
         n12=('0.118164472982', '0.644170773029'), n9=('0.118164473', '0.644170773'),
         T12=('-0.00255146855151', '-0.00631906181475'), T8=('-0.0025514686', '-0.0063190618'),
         K8=('-0.0014692554', '-0.0085031251'), dmin8='0.08268978',
         w6=('0.0335552', '0.188254', '0.277972', '0.190208', '0.276905', '0.0331054'),
         R9=(('-2.3752e-5', '1.214e-5', '-1.1612e-5'), ('6.5979e-5', '3.0086e-5', '9.6065e-5')),
         TM6=('-0.00096605', '0.000116774')),
]

nuD = Kmul(norm(D3), norm(D4))                # the norm of the two denominators of the weights together
TM1e, TM0e = sp.Poly(sp.expand(TM), w).all_coeffs()
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep_pts, rep_E, rep_K, rep_E2, rep_W, rep_R9, rep_TM = (True,)*9
real_sets, values = 0, 0
for (lo, hi), _ in roots:
    U = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    E1, E0, Y0 = ev(e1.as_expr(), U), ev(e0.as_expr(), U), ev(y0.as_expr(), U)
    disc = E1**2 - 4*E0
    if bool(disc.b < 0):
        print("   u ~ %s: the other twins are not real" % sp.N(lo, 12), flush=True)
        continue
    if not bool(disc.a > 0):
        good = False
        print("   u ~ %s: the discriminant is not decided" % sp.N(lo, 12), flush=True)
        continue
    n1, n2 = (-E1 - iv.sqrt(disc))/2, (-E1 + iv.sqrt(disc))/2               # n1 < n2
    tw = (n1, n2)
    D2v = ev(sp.expand(D(2*u)), U)
    Ktv = lambda z: ev2(Kt, t, U, z)
    Tyv = lambda z: Ktv(z) + 15*D2v*z*(z - 2*U)*(z - Y0)                    # T_y
    gv = lambda z: z*(z - 2*U)*Tyv(z)                                       # line 92 of DW
    tm1v, tm0v = ev2(TM1e, y, U, Y0), ev2(TM0e, y, U, Y0)                   # line 51 of DW, as tm1 w + tm0
    kv, tv, tmv = [Ktv(n) for n in tw], [Tyv(n) for n in tw], [tm1v*n + tm0v for n in tw]
    guu = ev(Guu.as_expr(), U)                                              # G(u, u)
    dists = [abs(z - U) for z in (Y0, n1, n2)]                              # line 46 of DU
    dmin = [d for d in dists if all(d is o or bool(d.b < o.a) for o in dists)]
    nodes = [iv.mpf(0), 2*U, Y0, n1, n2, iv.mpf(1)]                         # line 80 of DW
    B = [iv_weight(nodes, j) for j in range(6)]
    r9 = []
    for i9, i10 in ((3, 4), (4, 3)):                                        # lines 99 to 101 of DW
        H9, H10 = 1 - nodes[i9], 1 - nodes[i10]
        first, second = B[i9]*H9**2*(3*H10 - 2*H9)*gv(nodes[i9]), B[i10]*H10**3*gv(nodes[i10])
        r9.append((first, second, first + second))
    hs = [1 - 2*U, 1 - Y0, 1 - n1, 1 - n2]                                  # line 84 of DX
    r32 = [2*hs[i] - 3*hs[j] for i in range(4) for j in range(4) if i != j]
    checked = kv + tv + tmv + [guu, r9[0][2], r9[1][2]] + r32
    good = good and all(sure(v) for v in checked) and len(dmin) == 1
    values += len(checked)
    # parts C, D and E meet: each product over the two twins is the norm computed in K
    p32 = iv.mpf(1)
    for v in r32:
        p32 = p32*v
    tied = (tied and close(kv[0]*kv[1], ev(nu_K.as_expr(), U)) and close(tv[0]*tv[1], ev(nu_T.as_expr(), U))
            and close(tmv[0]*tmv[1], ev(nu_TM.as_expr(), U))
            and close(r9[0][2]*r9[1][2], ev(nu.as_expr(), U)/ev(nuD.as_expr(), U))
            and close(ev(g3.as_expr(), U)*(U - Y0)*(U - n1)*(U - n2), guu) and close(guu, ev(GuuK.as_expr(), U))
            and close(p32, ev(prod_32.as_expr(), U)))
    if real_sets < len(PRINTED) and len(dmin) == 1:
        pr = PRINTED[real_sets]
        rep_pts = (rep_pts and near(U, pr['u15'], 15) and near(Y0, pr['y15'], 15) and near(U, pr['u12'], 12)
                   and near(Y0, pr['y12'], 12) and all(near(tw[i], pr['n12'][i], 12) for i in range(2))
                   and all(near(tw[i], pr['n9'][i], 9) for i in range(2)))
        rep_E = (rep_E and all(near(tv[i], pr['T12'][i], 12) for i in range(2))
                 and all(near(tv[i], pr['T8'][i], 8) for i in range(2)))
        rep_K = rep_K and all(near(kv[i], pr['K8'][i], 8) for i in range(2))
        rep_E2 = rep_E2 and near(dmin[0], pr['dmin8'], 8)
        rep_W = rep_W and all(near(B[j], pr['w6'][j], 6) for j in range(6))
        rep_R9 = rep_R9 and all(near(r9[i][j], pr['R9'][i][j], 5) for i in range(2) for j in range(3))
        rep_TM = rep_TM and all(near(tmv[i], pr['TM6'][i], 6) for i in range(2))
    real_sets += 1
    iv.dps = 12
    print("   u in %s: y0 in %s, n1 in %s, n2 in %s" % (U, Y0, n1, n2), flush=True)
    print("      K~(u, n1) in %s, K~(u, n2) in %s" % (kv[0], kv[1]), flush=True)
    print("      T_y(n1) in %s, T_y(n2) in %s" % (tv[0], tv[1]), flush=True)
    print("      G(u, u) in %s; the smallest distance of u from a root of G(u, .) in %s" % (guu, dmin[0] if dmin else "?"), flush=True)
    print("      (R9) for (c9, c10) = (n1, n2) in %s, for (n2, n1) in %s" % (r9[0][2], r9[1][2]), flush=True)
    print("      (TM) for w = n1 in %s, for w = n2 in %s" % (tmv[0], tmv[1]), flush=True)
    iv.dps = DPS
out("E1 P12 has exactly %d real roots, and at %d of them the other twins are real; there every enclosure of "
    "K~(u, n), T_y(n), (TM), G(u, u), (R9) in both orders and 2 (1 - a) - 3 (1 - b) for the twelve ordered pairs of "
    "interior nodes excludes zero (%d values)" % (len(roots), real_sets, values),
    good and P.count_roots() == len(roots) and real_sets == 2 and values == 42)
out("E2 parts C, D and E agree, to 40 digits: at each of these roots the products over the two twins of K~(u, n), "
    "T_y(n), (TM) and (R9) equal the norms of parts C and D; G(u, u) equals g3 (u - y0)(u - n1)(u - n2) and the "
    "element of C3; the product of the twelve values of (3:2) equals the product of the seven elements of C5",
    tied and real_sets == 2)
out("E3 the points that the seven scripts printed are reproduced to the digits printed: u and y (15 and 12 "
    "digits), the other twins (12 and 9 digits)", rep_pts and real_sets == 2)
out("E4 (E): the values of T_y(n) that Scripts DT (12 digits), DV, DW, DX, DY and EA (8 digits) printed are "
    "reproduced", rep_E and real_sets == 2)
out("E5 (K): the values of K~(u, n) that Script DX printed are reproduced to 8 digits", rep_K and real_sets == 2)
out("E6 (E2): the smallest distance of u from a root of G(u, .) that Script DU printed is reproduced to 8 digits",
    rep_E2 and real_sets == 2)
out("E7 (Q): the six weights that Script DW printed are reproduced to 6 digits", rep_W and real_sets == 2)
out("E8 (R9): the two terms and the sum, in both orders, that Script DW printed are reproduced to 5 digits",
    rep_R9 and real_sets == 2)
out("E9 (TM): the values that Script DW printed are reproduced to 6 digits", rep_TM and real_sets == 2)

# ================================================================ Part F: the two statements at other points
print("== Part F: the statements of Scripts DX (C1) and DY (C1) at other points")
out("F1 (DX A3, exact) G(u, u) is the sextic of Script DX, and gcd(G(u, u), G(u, (3u - 1)/2)) = 1: at every root of "
    "G(u, u), G(u, (3u - 1)/2) is not zero", sp.expand(Guu.as_expr() - CD) == 0 and gA.degree() == 0)
Dm = lambda z: sp.Poly(sp.numer(sp.together(D(z))), u)
out("F2 (DY A5, exact) gcd(G(u, 0), G(u/2, (3u - 1)/2)) = 1: at every root of G(u, 0), (3u - 1)/2 is not a root of "
    "G(u/2, .), that is no twin of u; and there u is not 1, and D(1 - u) and D(1 - (3u - 1)/2) are not zero, so the "
    "two values phi(u), phi((3u - 1)/2) of Script DY (phi(z) = D(z)/D(1 - z)) are defined",
    g5.degree() == 0 and G0.eval(1) != 0 and sp.gcd(G0, Dm(1 - u)).degree() == 0
    and sp.gcd(G0, Dm(1 - (3*u - 1)/2)).degree() == 0)
# the numbers in the stored outputs of compute-124-1 (u 12 digits, G 8 digits) and compute-125-1 (u 12, phi 8)
DX_C1 = [('0.298178850128', '0.2372913'), ('0.809039266804', '-9.4816213')]
DY_C1 = [('0.12305309261', '-0.70027279', '1.8668334'), ('0.283075205194', '-22.716117', '2.9902032'),
         ('0.427205035529', '0.1256694', '0.037183018')]
Dv = lambda Z: (((Z - Q_(R(20, 9)))*Z + Q_(R(5, 3)))*Z - Q_(R(10, 21)))*Z + Q_(R(5, 126))
okF3, cd_roots = True, Guu.intervals(eps=R(1, 10**100))
for k, ((lo, hi), _) in enumerate(cd_roots):
    U = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    v = ev(G32.as_expr(), U)
    okF3 = okF3 and sure(v) and k < len(DX_C1) and near(U, DX_C1[k][0], 12) and near(v, DX_C1[k][1], 8)
    iv.dps = 12
    print("   root of G(u, u), u in %s: G(u, (3u - 1)/2) in %s" % (U, v), flush=True)
    iv.dps = DPS
out("F3 G(u, u) has exactly 2 real roots; there the enclosure of G(u, (3u - 1)/2) excludes zero, and the numbers "
    "that Script DX printed (0.2372913, -9.4816213) are reproduced to 8 digits",
    okF3 and len(cd_roots) == 2 and Guu.count_roots() == 2)
okF4, g0_roots = True, G0.intervals(eps=R(1, 10**100))
for k, ((lo, hi), _) in enumerate(g0_roots):
    U = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    Yv = (3*U - 1)/2
    p1, p2 = Dv(U)/Dv(1 - U), Dv(Yv)/Dv(1 - Yv)                              # line 65 and line 89 of DY
    okF4 = (okF4 and sure(p1 - p2) and k < len(DY_C1) and near(U, DY_C1[k][0], 12) and near(p1, DY_C1[k][1], 8)
            and near(p2, DY_C1[k][2], 8))
    iv.dps = 12
    print("   root of G(u, 0), u in %s: phi(u) in %s, phi((3u - 1)/2) in %s" % (U, p1, p2), flush=True)
    iv.dps = DPS
out("F4 G(u, 0) has exactly 3 real roots; there the enclosure of phi(u) - phi((3u - 1)/2) excludes zero, and the "
    "numbers that Script DY printed are reproduced to 8 digits",
    okF4 and len(g0_roots) == 3 and G0.count_roots() == 3)

print("Exact: parts A to D, F1 and F2 (rational numbers and polynomials; C1 to C5, D1 and D2 hold at all twelve "
      "roots of P12). Parts E, F3 and F4: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: the theorems of sessions 119 to 127 that lead to these tests, that they are the right "
      "conditions for this leaf, and why the points with D(2u) = 0 need no test here. The two further tests that "
      "Script DX prints under C1 are not part of its decision and are not treated. Frame C of this row is closed "
      "in the model's account without numbers and is not part of this program.")
print("run time %.1f s" % (time.time() - T0))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
