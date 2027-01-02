#!/usr/bin/env python3
"""certificate-row-18.py -- an exact form of the last step of row 18 (the leaf "12 not in T") of the model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it. This is its second version, of the same day: check B1 now says
that all six nodes are distinct, and check D3 compares with the printed numbers to half a unit of the last
printed digit. No other statement changed.

The step.  In the model's table of cases (session 168, section 3.3), row 18 with 12 not in T ends on
"(R9) of 128B, 60 digits". The program of that step is compute-128-1.py (Script EB), part C. It takes the real
common points of G(u, y) = 0 and K~(u, y) = 0, forms the six nodes 0, 2u, y, n, n', 1 (n, n' are the two other
roots of G(u, .)), computes the weights of the quadrature rule on these nodes, and evaluates the sum

    (R9)   w_9 k_9^2 (3 k_10 - 2 k_9) g(c_9) + w_10 k_10^3 g(c_10),   k = 1 - c,   g(z) = z (z - 2u) T_y(z),

for (c_9, c_10) = (n, n') and (n', n), with 60 digits. It reports that the sum is not zero in both orders at both
points: about 1.47e-5, -4.92e-5, -1.16e-5 and 9.61e-5.

What this program shows, with no rounding in parts A to C.
  A.  The points are those of Script EB: the resultant of G and K~ is a constant times the cube of a quartic
      times an irreducible polynomial P12 of degree 12, and over K = Q[u]/(P12) the common root is y0 in K, with
      G = g3 (t - y0)(t^2 + e1 t + e0). This is the setting of the model's Lemma 142.1 and of its Script EP.
  B.  At every root of P12, real or complex: the six nodes 0, 2u, y0, n, n', 1 are distinct (n, n' are the roots
      of t^2 + e1 t + e0), and they carry a rule that is exact to degree 8.
  C.  The numerator of (R9), as an element A t + B of K[t]/(t^2 + e1 t + e0). Its norm B^2 - A B e1 + A^2 e0 is
      the product of the two orders. The norm is not zero in K. K is a field, so (R9) is not zero in either
      order at any root of P12, real or complex (Lemma 142.1).
  D.  Independent arithmetic: at the real roots of P12 with real twins, the sum itself in interval arithmetic
      with 120 digits, from roots isolated exactly. Every enclosure excludes zero. The product of the two sums
      equals the norm of part C divided by the norm of the denominators, so parts C and D speak of the same
      quantity. The four numbers of Script EB are reproduced.

Not tested: the lemmas of session 128 that lead to (R9), that (R9) is the right condition for this leaf, and
why the points with D(2u) = 0 (the quartic factor of the resultant) need no test here.
This program takes the formula and the set of points from Script EB as they stand. Patterns (P3), (P4a), (P4e) of 128B are not decided
by Script EB and not by this program.

Run:  python certificate-row-18.py      (under a minute; needs sympy and mpmath)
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
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------------------------------------------------------- from compute-128-1.py, lines 16 to 18 and 56 to 61
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()                                                       # K~(u, t)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
quart = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5
res = sp.resultant(G, Kt.subs(t, y), y)
fl = sp.factor_list(res)[1]
# ---------------------------------------------------------------- end of the lines of Script EB

# ================================================================ Part A: the points, and the field K
print("== Part A: the points of Script EB, and the field K = Q[u]/(P12)")
kept = [fc for fc, m in fl if sp.degree(fc, u) >= 1 and sp.rem(quart, fc, u) != 0]     # the factors that EB keeps
out("A1 Res_y(G, K~) = const * quartic^3 * P12: the factor degrees are [(4, 3), (12, 1)], Script EB keeps P12 only, "
    "and P12 is irreducible over Q",
    Kr.is_zero and sorted((sp.degree(fc, u), m) for fc, m in fl) == [(4, 3), (12, 1)]
    and len(kept) == 1 and sp.degree(kept[0], u) == 12 and sp.Poly(kept[0], u, domain='QQ').is_irreducible)
P = sp.Poly(kept[0], u, domain='QQ')
lcG, lcK = sp.Poly(G, y).LC(), sp.numer(sp.together(sp.Poly(Kt, t).LC()))
out("A4 nothing is lost in the elimination: the leading coefficients of G in y and of K~ in t have no common root, "
    "so the u of every common point is a root of the resultant; and the quartic that Script EB leaves out is 126 D(2u)",
    sp.gcd(sp.Poly(lcG, u), sp.Poly(lcK, u)).degree() == 0 and sp.expand(quart - 126*D(2*u)) == 0)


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


out("A2 y0 in K is a common root of G(u, .) and K~(u, .), and G = g3 (t - y0)(t^2 + e1 t + e0) over K",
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
X = [Lk(ZERO), Lk(twou), Lk(y0), tL, tpL, Lk(ONE)]      # the six nodes, in the order of Script EB (line 78)
out("A3 self-test of the arithmetic: n + n' = -e1 and n n' = e0; norm(n - 2) g3 (2 - y0) = G(u, 2); G(u, n) = 0",
    Lzero(Lsub(Ladd(tL, tpL), Lk((-e1).rem(P)))) and Lzero(Lsub(Lmul(tL, tpL), Lk(e0)))
    and (Kmul(Kmul(norm(Lsub(tL, Lk(Kel(2)))), g3), (Kel(2) - y0).rem(P)) - Kel(G.subs(y, 2))).rem(P).is_zero
    and Lzero(Ladd(Ladd(Ladd(Lmul(Lk(g3), Lprod([tL, tL, tL])), Lmul(Lk(g2), Lprod([tL, tL]))), Lmul(Lk(g1), tL)), Lk(g0))))

# ================================================================ Part B: the weights are defined, and the rule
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
    """Numerator and denominator of the weight of node j: w_j = int_0^1 prod_{k != j} (x - x_k) dx / prod_{k != j} (x_j - x_k)."""
    others = [X[k] for k in range(6) if k != j]
    return integral(node_poly(others)), Lprod([Lsub(X[j], o) for o in others])


N3, D3 = weight_parts(3)
N4, D4 = weight_parts(4)
out("B1 the six nodes are distinct at every root of P12: 2u, 2u - 1, y0, y0 - 1 and y0 - 2u are not zero in K, and "
    "the norm of the product of the differences of n from 0, 2u, y0, n', 1 is not zero in K; so the rule and its "
    "weights are defined",
    not twou.is_zero and not (twou - ONE).rem(P).is_zero and not y0.is_zero and not (y0 - ONE).rem(P).is_zero
    and not (y0 - twou).rem(P).is_zero and not norm(D3).is_zero and not norm(D4).is_zero)
omega = node_poly(X)
out("B2 the six-node rule is exact to degree 8 at every root of P12: the nodes are distinct (B1) and "
    "int_0^1 omega(x) x^i dx = 0 for i = 0, 1, 2, as elements of K[t]/(t^2 + e1 t + e0)",
    all(Lzero(integral(omega, i)) for i in range(3)))

# ================================================================ Part C: (R9), exactly
print("== Part C: the condition (R9) of Script EB (lines 87 to 98), exactly")
D2u = Kel(D(2*u))
Kt_coeffs = [Kel(c) for c in sp.Poly(Kt, t).all_coeffs()]


def Ty(z):
    """T_y(z) = K~(u, z) + 15 D(2u) z (z - 2u)(z - y0), line 87 of Script EB."""
    acc = Lk(ZERO)
    for c in Kt_coeffs:
        acc = Ladd(Lmul(acc, z), Lk(c))
    return Ladd(acc, Lmul(Lk((15*D2u).rem(P)), Lprod([z, Lsub(z, Lk(twou)), Lsub(z, Lk(y0))])))


def g_(z):
    """g(z) = z (z - 2u) T_y(z), line 88."""
    return Lprod([z, Lsub(z, Lk(twou)), Ty(z)])


x9, x10 = X[3], X[4]
k9, k10 = Lsub(Lk(ONE), x9), Lsub(Lk(ONE), x10)
# line 95:  t1 = w_9 k9^2 (3 k10 - 2 k9) g(x9),  t2 = w_10 k10^3 g(x10);  with w_9 = N3/D3 and w_10 = N4/D4,
# (t1 + t2) D3 D4 = N3 D4 k9^2 (3 k10 - 2 k9) g(x9) + N4 D3 k10^3 g(x10)
S_num = Ladd(Lprod([N3, D4, k9, k9, Lsub(Lq(3, k10), Lq(2, k9)), g_(x9)]),
             Lprod([N4, D3, k10, k10, k10, g_(x10)]))
nu_T = norm(Ty(tL))
out("C0 T_y(n) is not zero at either twin at every root of P12 (the norm is not zero in K); this is the ending (E) "
    "of Script EB, part C2, and B1 of Script EP", not nu_T.is_zero)
nu = norm(S_num)
out("C1 (R9) is not zero in either order at any root of P12, real or complex: the norm of its numerator is not "
    "zero in K, and K is a field", not nu.is_zero)
if not nu.is_zero:
    print("   the norm as an element of K: degree %d in u, leading coefficient a rational number with %d digits in its "
          "numerator" % (nu.degree(), len(str(abs(sp.Rational(nu.LC()).p)))), flush=True)

# ================================================================ Part D: certified intervals at the real roots
print("== Part D: the sum (R9) itself at the real roots of P12, in interval arithmetic with 120 digits")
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



nuD = Kmul(norm(D3), norm(D4))                # the norm of the two denominators together
sums, good, real_sets, tied = [], True, 0, True
for (lo, hi), _ in P.intervals(eps=R(1, 10**100)):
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
    real_sets += 1
    n1, n2 = (-E1 + iv.sqrt(disc))/2, (-E1 - iv.sqrt(disc))/2
    for c9, c10 in ((n1, n2), (n2, n1)):
        nodes = [iv.mpf(0), 2*U, Y0, c9, c10, iv.mpf(1)]
        Tyv = lambda z: ev_ut(Kt, U, z) + 15*ev(sp.expand(D(2*u)), U)*z*(z - 2*U)*(z - Y0)
        gv = lambda z: z*(z - 2*U)*Tyv(z)
        h9, h10 = 1 - c9, 1 - c10
        v = iv_weight(nodes, 3)*h9**2*(3*h10 - 2*h9)*gv(c9) + iv_weight(nodes, 4)*h10**3*gv(c10)
        sums.append(v)
        good = good and sure(v)
        iv.dps = 12
        print("   u ~ %s, y0 in %s, (c_9, c_10) in (%s, %s): (R9) in %s" % (sp.N(lo, 12), Y0, c9, c10, v), flush=True)
        iv.dps = DPS
    # parts C and D meet: the product of the two sums is the norm of part C divided by the norm of the denominators
    prod, quot = sums[-1]*sums[-2], ev(nu.as_expr(), U)/ev(nuD.as_expr(), U)
    tied = tied and bool(abs(prod - quot).b < abs(prod).a*Q_(R(1, 10**40)))
out("D1 at the %d real roots of P12 with real twins, every enclosure of (R9) excludes zero (%d values)"
    % (real_sets, len(sums)), good and len(sums) >= 4)
out("D2 parts C and D agree: at each of these roots the product of the two sums equals the norm of part C divided "
    "by the norm of the denominators, to 40 digits", tied and real_sets >= 2)
eb = ('1.46631e-5', '-4.92153e-5', '-1.16121e-5', '9.60649e-5')              # lines 13, 14, 17, 18 of its stored output
out("D3 the four sums that Script EB printed (1.46631e-5, -4.92153e-5, -1.16121e-5, 9.60649e-5) are reproduced "
    "to the 6 digits printed", len(sums) == 4 and all(sum(near(v, s, 6) for v in sums) == 1 for s in eb))

print("Exact: parts A, B and C (rational numbers and polynomials; C1 holds at all twelve roots of P12). "
      "Part D: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: the lemmas of session 128 that lead to (R9), that (R9) is the right condition for this leaf, "
      "and why the points with D(2u) = 0 need no test here.")
print("run time %.1f s" % (time.time() - T0))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
