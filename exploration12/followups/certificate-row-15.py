#!/usr/bin/env python3
"""certificate-row-15.py -- an exact form of the numerical last steps of row 15 (M = 0, m = 1, |Z'| = 5) of the
model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The steps.  In the model's table of cases (session 168, section 3.3), row 15 ends on "(R9) of 118A, DQ, DR 60
digits". The programs are compute-117-1.py (Script DQ) and compute-118-1.py (Script DR). Both work at the real
common points of G(u, y) = 0 and K~(u, y) = 0: u is a real root of a polynomial P12 of degree 12, y is the common
root, and n1 < n2 are the two other roots of G(u, .) ("the other twins"). With 60 digits, at the two real points
that exist, they report:

  DQ N0   exactly one root of G(u, .) is a root of K~(u, .);
  DQ N1   T_y(n1) and T_y(n2) are not zero, where T_y(z) = K~(u, z) + 15 D(2u) z (z - 2u)(z - y);
  DQ N2   the test (N1) fails: its two sides, T_y(n1)(n2 - y)/(n1 (n1 - 2u)) and T_y(n2)(n1 - y)/(n2 (n2 - 2u)),
          differ;
  DR N0   the quadrature rule on the six nodes 0, 2u, y, n1, n2, 1 is exact to degree 8;
  DR N1   the test (R9) fails in both orders: the sum B_9 h_9^2 (3 h_10 - 2 h_9) g(c_9) + B_10 h_10^3 g(c_10),
          with h = 1 - c, g(z) = z (z - 2u) T_y(z) and B the weights of that rule, is not zero for
          (c_9, c_10) = (n1, n2) and for (n2, n1).

What this program shows, with no rounding in parts A to D.
  A.  The points are those of the two scripts: the resultant of G and K~ is a constant times the cube of a
      quartic times an irreducible polynomial P12 of degree 12, and over K = Q[u]/(P12) the common root is y0 in
      K, with G = g3 (t - y0)(t^2 + e1 t + e0). This is the setting of the model's Lemma 142.1 and Script EP.
  B.  At every root of P12, real or complex, the six nodes 0, 2u, y0, n, n', 1 are distinct (n, n' are the roots
      of t^2 + e1 t + e0).
  C.  The three statements of Script DQ, at every root of P12, real or complex. Each is a condition Phi on the
      twin n. Phi is computed as an element A t + B of K[t]/(t^2 + e1 t + e0); its norm B^2 - A B e1 + A^2 e0
      is the product of Phi over the two twins, and it is not zero in K. K is a field, so Phi is not zero at
      either twin at any root of P12 (Lemma 142.1).
  D.  The two statements of Script DR, in the same way.
  E.  Independent arithmetic: at the real roots of P12, the same quantities in interval arithmetic with 120
      digits, from roots isolated exactly. Every enclosure excludes zero; each product over the two twins equals
      the norm of parts C and D, so the exact parts and the interval part speak of the same quantities; and the
      numbers that the two scripts printed are reproduced.

The sum (R9) of Script DR is the sum that Script EB (compute-128-1.py, row 18 of the table) tests at the same
points. certificate-row-18.py is the exact form of that step; part D here repeats it from the lines of Script DR.

Not tested: the lemmas of sessions 113 to 118 that lead to these tests, that they are the right conditions for
this leaf, and why the points with D(2u) = 0 (the quartic factor of the resultant) need no test here. This
program takes the formulas and the set of points from the two scripts as they stand. The exact parts of the two
scripts (I1 to I5, E1 to E3 of DQ; A1, A2, B1 to B4, E1 of DR) are not repeated, except the resultant. The piece
(5-R) of this row is closed in the model's account by proof (118B, 168.2), not by numbers, and is not part of
this program.

Run:  python certificate-row-15.py      (under a minute; needs sympy and mpmath)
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
u, y, t = sp.symbols('u y t')

# ---------------------------------------------------------------- from compute-117-1.py (Script DQ), lines 14, 18 to 21,
# ---------------------------------------------------------------- 49, 50 and 55 to 62 (the list left_out is added here)
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
D2 = D(2*u)
K = sp.expand(8*u**4*D(t) - D2*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()                                                       # K~(u, t)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
fl = sp.factor_list(sp.numer(sp.together(sp.resultant(G, sp.expand(Kt.subs(t, y)), y))))
D2n = sp.Poly(126*D2, u); cands = []; left_out = []
for f, m in fl[1]:
    fp = sp.Poly(f, u)
    excl = D2n.rem(fp).is_zero or (fp.degree() == 1 and fp.eval(0) == 0)
    if not excl: cands.append(fp)
    else: left_out.append(fp)
# ---------------------------------------------------------------- from compute-118-1.py (Script DR), lines 19, 20, 50, 51
K_dr = sp.expand(8*u**4*D(t) - D2*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt_dr = sp.div(sp.Poly(K_dr, t), sp.Poly(t - 2*u, t))[0].as_expr()
G_dr = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
        - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
# ---------------------------------------------------------------- end of the lines of the two scripts

# ================================================================ Part A: the points, and the field K
print("== Part A: the points of Scripts DQ and DR, and the field K = Q[u]/(P12)")
out("A1 the two scripts use the same G and K~, and (t - 2u) divides K; Res_y(G, K~) = const * quartic^3 * P12: the "
    "factor degrees are [(4, 3), (12, 1)]; the scripts leave out the quartic, which divides 126 D(2u), and keep P12 "
    "only; P12 is irreducible over Q",
    sp.expand(G - G_dr) == 0 and sp.expand(Kt - Kt_dr) == 0 and Kr.is_zero
    and sorted((sp.Poly(f, u).degree(), m) for f, m in fl[1]) == [(4, 3), (12, 1)]
    and len(cands) == 1 and cands[0].degree() == 12 and len(left_out) == 1 and left_out[0].degree() == 4
    and D2n.rem(left_out[0]).is_zero and sp.Poly(cands[0].as_expr(), u, domain='QQ').is_irreducible)
P = sp.Poly(cands[0].as_expr(), u, domain='QQ')
lcG, lcK = sp.Poly(G, y).LC(), sp.numer(sp.together(sp.Poly(Kt, t).LC()))
out("A2 nothing is lost in the elimination: the leading coefficients of G in y and of K~ in t have no common root, "
    "so the u of every common point is a root of the resultant",
    sp.gcd(sp.Poly(lcG, u), sp.Poly(lcK, u)).degree() == 0)


def Kel(e):
    """An expression in u, as an element of K."""
    return sp.Poly(sp.expand(e), u, domain='QQ').rem(P)


def Kmul(a, b):
    return (a*b).rem(P)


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
twou = Kel(2*u)
X = [Lk(ZERO), Lk(twou), Lk(y0), tL, tpL, Lk(ONE)]      # the six nodes, in the order of Script DR (line 75)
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

# ================================================================ Part C: Script DQ, exactly
print("== Part C: the three numerical statements of Script DQ (lines 65 to 89), exactly")
D2u = Kel(D2)
Kt_coeffs = [Kel(c) for c in sp.Poly(Kt, t).all_coeffs()]


def Kt_at(z):
    """K~(u, z) for z in L."""
    acc = Lk(ZERO)
    for c in Kt_coeffs:
        acc = Ladd(Lmul(acc, z), Lk(c))
    return acc


def Ty(z):
    """T_y(z) = K~(u, z) + 15 D(2u) z (z - 2u)(z - y0): line 80 of Script DQ, line 85 of Script DR."""
    return Ladd(Kt_at(z), Lmul(Lk((15*D2u).rem(P)), Lprod([z, Lsub(z, Lk(twou)), Lsub(z, Lk(y0))])))


nu_K = norm(Kt_at(tL))
out("C1 (DQ N0) at every root of P12 exactly one root of G(u, .) is a root of K~(u, .): y0 is one (A3), and K~(u, n) "
    "is not zero at either other twin (the norm is not zero in K)", not nu_K.is_zero)
nu_T = norm(Ty(tL))
out("C2 (DQ N1) T_y(n) is not zero at either other twin at any root of P12 (the norm is not zero in K)",
    not nu_T.is_zero)


def side(a, b):
    """T_y(a)(b - y0) * b (b - 2u): the side of (N1) that carries T_y(a) (line 81 of Script DQ), times the common
    denominator a (a - 2u) b (b - 2u)."""
    return Lprod([Ty(a), Lsub(b, Lk(y0)), b, Lsub(b, Lk(twou))])


Phi = Lsub(side(tL, tpL), side(tpL, tL))                                    # (left - right) * Delta
Delta = Lprod([tL, Lsub(tL, Lk(twou)), tpL, Lsub(tpL, Lk(twou))])           # n (n - 2u) n' (n' - 2u), an element of K
nu_Phi = norm(Phi)
out("C3 (DQ N2) the test (N1) fails at every root of P12: the denominator n (n - 2u) n' (n' - 2u) = e0 (4u^2 + 2u e1 + e0) "
    "is not zero in K, and the numerator of left - right has a norm that is not zero in K",
    Delta[0].is_zero and not Delta[1].is_zero
    and (Delta[1] - Kmul(e0, (Kmul(twou, twou) + Kmul(twou, e1) + e0).rem(P))).rem(P).is_zero
    and not nu_Phi.is_zero)

# ================================================================ Part D: Script DR, exactly
print("== Part D: the two numerical statements of Script DR (lines 75 to 92), exactly")
omega = node_poly(X)
out("D1 (DR N0) the six-node rule is exact to degree 8 at every root of P12: the nodes are distinct (B1) and "
    "int_0^1 omega(x) x^i dx = 0 for i = 0, 1, 2, as elements of K[t]/(t^2 + e1 t + e0)",
    all(Lzero(integral(omega, i)) for i in range(3)))


def g_(z):
    """g(z) = z (z - 2u) T_y(z), line 86 of Script DR."""
    return Lprod([z, Lsub(z, Lk(twou)), Ty(z)])


x9, x10 = X[3], X[4]
h9, h10 = Lsub(Lk(ONE), x9), Lsub(Lk(ONE), x10)
# line 89:  L = B_9 h9^2 (3 h10 - 2 h9) g(c9),  Rr = B_10 h10^3 g(c10);  with B_9 = N3/D3 and B_10 = N4/D4,
# (L + Rr) D3 D4 = N3 D4 h9^2 (3 h10 - 2 h9) g(c9) + N4 D3 h10^3 g(c10)
S_num = Ladd(Lprod([N3, D4, h9, h9, Lsub(Lq(3, h10), Lq(2, h9)), g_(x9)]),
             Lprod([N4, D3, h10, h10, h10, g_(x10)]))
nu = norm(S_num)
out("D2 (DR N1) (R9) is not zero in either order at any root of P12, real or complex: the norm of its numerator is "
    "not zero in K, and K is a field", not nu.is_zero)
if not nu.is_zero:
    print("   the norm as an element of K: degree %d in u, leading coefficient a rational number with %d digits in its "
          "numerator" % (nu.degree(), len(str(abs(sp.Rational(nu.LC()).p)))), flush=True)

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


def ev_ut(expr, U, Z):
    """A polynomial in u and t, at the intervals U and Z."""
    v = iv.mpf(0)
    for c in sp.Poly(expr, t).all_coeffs():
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


# the numbers in the stored outputs of compute-117-1 (12 digits; |K~| 5 digits) and compute-118-1 (10 digits),
# at the two real points, in the order of u
PRINTED = [
    dict(u='0.232705638291', y='1.33618959076', n1='0.156749024014', n2='0.799784829169', D2='0.001963879969',
         T1='0.00192560518864', T2='-0.00521046902732', left='0.0213487034797', right='0.0229798822255',
         absK=('0.00024459', '0.00098472'), B=('0.24991828', '0.296409063'),
         R9=(('1.797793284e-5', '-3.314853385e-6', '1.466307945e-5'),
             ('-3.525403272e-5', '-1.39612465e-5', '-4.921527922e-5'))),
    dict(u='0.441617116132', y='0.358927336424', n1='0.118164472982', n2='0.644170773029', D2='-0.00331469892505',
         T1='-0.00255146855151', T2='-0.00631906181475', left='0.00805040856106', right='-0.00987933899405',
         absK=('0.0014693', '0.0085031'), B=('0.190207509', '0.2769051068'),
         R9=(('-2.375224509e-5', '1.21401104e-5', '-1.161213469e-5'),
             ('6.597864365e-5', '3.008628815e-5', '9.60649318e-5'))),
]

nuD = Kmul(norm(D3), norm(D4))                # the norm of the two denominators of the weights together
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep_dq, rep_dr, real_sets, values = True, True, True, True, 0, 0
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
    n1, n2 = (-E1 - iv.sqrt(disc))/2, (-E1 + iv.sqrt(disc))/2               # n1 < n2, as the two scripts sort them
    D2v = ev(sp.expand(D2), U)
    Ktv = lambda z: ev_ut(Kt, U, z)
    Tyv = lambda z: Ktv(z) + 15*D2v*z*(z - 2*U)*(z - Y0)                    # line 80 of DQ, line 85 of DR
    gv = lambda z: z*(z - 2*U)*Tyv(z)                                       # line 86 of DR
    sidev = lambda a, b: Tyv(a)*(b - Y0)/(a*(a - 2*U))                      # line 81 of DQ
    k1, k2, t1, t2 = Ktv(n1), Ktv(n2), Tyv(n1), Tyv(n2)
    left, right = sidev(n1, n2), sidev(n2, n1)
    gap = left - right
    nodes = [iv.mpf(0), 2*U, Y0, n1, n2, iv.mpf(1)]                         # line 75 of DR
    B = {3: iv_weight(nodes, 3), 4: iv_weight(nodes, 4)}
    r9 = []
    for i9, i10 in ((3, 4), (4, 3)):                                        # lines 87 to 89 of DR
        H9, H10 = 1 - nodes[i9], 1 - nodes[i10]
        first, second = B[i9]*H9**2*(3*H10 - 2*H9)*gv(nodes[i9]), B[i10]*H10**3*gv(nodes[i10])
        r9.append((first, second, first + second))
    checked = (k1, k2, t1, t2, gap, r9[0][2], r9[1][2])
    good = good and all(sure(v) for v in checked)
    values += len(checked)
    # parts C, D and E meet: each product over the two twins is the norm computed in K
    tied = (tied and close(k1*k2, ev(nu_K.as_expr(), U)) and close(t1*t2, ev(nu_T.as_expr(), U))
            and close(gap*(right - left), ev(nu_Phi.as_expr(), U)/ev(Delta[1].as_expr(), U)**2)
            and close(r9[0][2]*r9[1][2], ev(nu.as_expr(), U)/ev(nuD.as_expr(), U)))
    if real_sets < len(PRINTED):
        pr = PRINTED[real_sets]
        e12, e10, e5 = 12, 10, 5                                            # the digits that the scripts print
        rep_dq = (rep_dq and near(U, pr['u'], e12) and near(Y0, pr['y'], e12) and near(n1, pr['n1'], e12)
                  and near(n2, pr['n2'], e12) and near(D2v, pr['D2'], e12) and near(t1, pr['T1'], e12)
                  and near(t2, pr['T2'], e12) and near(left, pr['left'], e12) and near(right, pr['right'], e12)
                  and ((near(abs(k1), pr['absK'][0], e5) and near(abs(k2), pr['absK'][1], e5))
                       or (near(abs(k1), pr['absK'][1], e5) and near(abs(k2), pr['absK'][0], e5))))
        rep_dr = (rep_dr and near(B[3], pr['B'][0], e10) and near(B[4], pr['B'][1], e10)
                  and all(near(r9[i][j], pr['R9'][i][j], e10) for i in range(2) for j in range(3)))
    real_sets += 1
    iv.dps = 12
    print("   u in %s: y0 in %s, n1 in %s, n2 in %s" % (U, Y0, n1, n2), flush=True)
    print("      K~(u, n1) in %s, K~(u, n2) in %s" % (k1, k2), flush=True)
    print("      T_y(n1) in %s, T_y(n2) in %s" % (t1, t2), flush=True)
    print("      (N1): left in %s, right in %s, left - right in %s" % (left, right, gap), flush=True)
    print("      (R9) for (c9, c10) = (n1, n2) in %s, for (n2, n1) in %s" % (r9[0][2], r9[1][2]), flush=True)
    iv.dps = DPS
out("E1 P12 has exactly %d real roots, and at %d of them the other twins are real; there every enclosure of K~(u, n), "
    "of T_y(n), of left - right in (N1) and of (R9) in both orders excludes zero (%d values)"
    % (len(roots), real_sets, values), good and P.count_roots() == len(roots) and real_sets == 2 and values == 14)
out("E2 parts C, D and E agree: at each of these roots the products over the two twins of K~(u, n), of T_y(n), of "
    "left - right and of (R9) equal the norms of parts C and D (divided by the norms of the denominators), to 40 "
    "digits", tied and real_sets == 2)
out("E3 the numbers that Script DQ printed are reproduced to the digits printed: u, y, the twins, D(2u), T_y(n1), "
    "T_y(n2) and both sides of (N1) to 12 digits, and |K~| at the twins to 5 digits", rep_dq and real_sets == 2)
out("E4 the numbers that Script DR printed are reproduced to the 10 digits printed: the two weights, and the two "
    "terms and the sum of (R9) in both orders", rep_dr and real_sets == 2)

print("Exact: parts A to D (rational numbers and polynomials; C1 to C3, D1 and D2 hold at all twelve roots of P12). "
      "Part E: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: the lemmas of sessions 113 to 118 that lead to these tests, that they are the right conditions "
      "for this leaf, and why the points with D(2u) = 0 need no test here. The piece (5-R) of this row is closed in "
      "the model's account by proof, not by numbers, and is not part of this program.")
print("run time %.1f s" % (time.time() - T0))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
