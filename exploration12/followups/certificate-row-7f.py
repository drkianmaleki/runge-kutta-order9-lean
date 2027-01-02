#!/usr/bin/env python3
"""certificate-row-7f.py -- an exact form of the numerical last step of leaf 7f (L-W4, b_1 = 0, z = 6) of the
model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The step.  In the model's table of cases (session 168, section 3.3), leaf 7f ends on "70A + BU (60 digits)". The
program is compute-70-1.py (Script BU), part D. It takes the six nodes 0, 1, w1 = 1 - W, w2 = 1 - 2W and the two
roots of t^2 + e1 t + e0, and asks that their node polynomial is orthogonal to 1, t, t^2 on [0, 1]. Two of the
three conditions give e0 and e1 as functions of W; the third is the eliminant, which is the sextic
4704 W^6 - 10584 W^5 + 9212 W^4 - 3990 W^3 + 910 W^2 - 105 W + 5 up to sign. At each real root W of it (two
exist) the script takes, with 60 digits, the two further nodes as w4, w3 in both orders, the six weights, and
four test values T0, T1, T2, T3. A node set survives only if all four vanish. The script finds four admissible
node sets and no survivor.

These are the node sets of leaf 7d (Script BI) again, written in W = 1 - w1; the test is another one.

What this program shows, with no rounding in parts A to C.
  A.  The exact part of part D of Script BU again: e0, e1, the eliminant and its sextic, which is irreducible.
      Over K6 = Q[W]/(sextic) the denominators of e0 and e1 are not zero, and the node polynomial is orthogonal
      to 1, t and t^2.
  B.  Every quantity of the script's tests is defined at every root of the sextic, real or complex, for both
      orders of the two further nodes: the six nodes are distinct, no weight vanishes, and no denominator of the
      tests vanishes. The rule is exact to degree 8 (the script's D0), and the script's numerical identity for
      sigma_7 holds exactly (its D1).
  C.  T0 is not zero: it is R(w4) divided by a positive number, and R(w4), an element of
      K6[t]/(t^2 + e1 t + e0), has a norm that is not zero in K6. K6 is a field, so T0 is not zero for either
      order at any root of the sextic. No node set passes the four tests (the script's D2).
  D.  Independent arithmetic: at the two real roots, the tests in interval arithmetic with 120 digits, from roots
      isolated exactly. The enclosures of T0 exclude zero; for R(w4) and for the numerators of T1, T2, T3 the
      product over the two orders equals the norm of the exact value; and the numbers that Script BU printed
      are reproduced.

The formulas of the tests (lines 79 to 139 of the script) are written once, in the function bu_tests below, and
evaluated in two arithmetics: exactly in K6[t]/(t^2 + e1 t + e0), and in intervals.

Not tested: Theorem 70A and the lemmas that lead to these tests, that the tests are the right conditions for this
leaf, and parts A to C of Script BU, which are exact there.

Run:  python certificate-row-7f.py      (under a minute; needs sympy and mpmath)
"""
import time

import sympy as sp
from mpmath import iv

T0_ = time.time()
ok_all = True


def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)


R = sp.Rational
W = sp.Symbol('W')

# ---------------------------------------------------------------- from compute-70-1.py (Script BU), lines 62 to 67, 69, 70,
# ---------------------------------------------------------------- 73 and 74
t, e0, e1s = sp.symbols('t e0 e1')
Pi6 = t*(t - 1)*(t - (1 - W))*(t - (1 - 2*W))*(t**2 + e1s*t + e0)
I = [sp.integrate(sp.expand(Pi6*t**j), (t, 0, 1)) for j in range(3)]
s = sp.solve(I[:2], [e0, e1s], dict=True)[0]
elim = sp.factor(sp.together(I[2].subs(s)))
num = sp.numer(elim)
w = sp.symbols('w')
BI = 4704*w**6 - 17640*w**5 + 26852*w**4 - 21098*w**3 + 8932*w**2 - 1897*w + 152
den0 = sp.denom(sp.together(s[e0]))
den1 = sp.denom(sp.together(s[e1s]))
# ---------------------------------------------------------------- end of the lines of Script BU

# ================================================================ Part A: the points, and the field K6
print("== Part A: the eliminant of Script BU, and the field K6 = Q[W]/(sextic)")
sextic = 4704*W**6 - 10584*W**5 + 9212*W**4 - 3990*W**3 + 910*W**2 - 105*W + 5
P = sp.Poly(sextic, W, domain='QQ')
out("A1 the eliminant of Script BU is the sextic 4704 W^6 - 10584 W^5 + 9212 W^4 - 3990 W^3 + 910 W^2 - 105 W + 5 up "
    "to a constant; the sextic is irreducible over Q, and it is the sextic of Script BI at w = 1 - W",
    sp.Poly(num, W).degree() == 6 and sp.rem(sp.Poly(num, W), sp.Poly(sextic, W)).is_zero and P.is_irreducible
    and sp.expand(BI.subs(w, 1 - W) - sextic) == 0)


def Kel(e):
    """An expression in W, as an element of K6."""
    return sp.Poly(sp.expand(e), W, domain='QQ').rem(P)


def Kmul(p_, q_):
    return (p_*q_).rem(P)


def Kfrac(e):
    """A rational function of W, as an element of K6 (its denominator must not be zero there)."""
    nu_, de_ = sp.fraction(sp.together(e))
    return Kmul(Kel(nu_), Kel(de_).invert(P))


ZERO, ONE = Kel(0), Kel(1)
dens_ok = not Kel(den0).is_zero and not Kel(den1).is_zero
e0K, e1K = (Kfrac(s[e0]), Kfrac(s[e1s])) if dens_ok else (ZERO, ZERO)
orth = [sp.fraction(sp.together(I[j].subs(s))) for j in range(3)]
out("A2 over K6: the denominators of e0 and e1 are not zero, and the node polynomial of 0, 1, 1 - W, 1 - 2W and the "
    "two roots of t^2 + e1 t + e0 is orthogonal to 1, t and t^2 on [0, 1]",
    dens_ok and all(Kel(nu_).is_zero and not Kel(de_).is_zero for nu_, de_ in orth))


class El:
    """An element A n + B of K6[t]/(t^2 + e1 t + e0), with n the class of t."""
    __slots__ = ('A', 'B')

    def __init__(self, A, B):
        self.A, self.B = A, B

    def __add__(self, o):
        o = lift(o)
        return El(self.A + o.A, self.B + o.B)

    __radd__ = __add__

    def __neg__(self):
        return El(-self.A, -self.B)

    def __sub__(self, o):
        o = lift(o)
        return El(self.A - o.A, self.B - o.B)

    def __rsub__(self, o):
        return lift(o) - self

    def __mul__(self, o):
        o = lift(o)
        AA = Kmul(self.A, o.A)
        return El((Kmul(self.A, o.B) + Kmul(o.A, self.B) - Kmul(AA, e1K)).rem(P), (Kmul(self.B, o.B) - Kmul(AA, e0K)).rem(P))

    __rmul__ = __mul__

    def conj(self):
        """The same expression at the other root n' = -e1 - n."""
        return El(-self.A, (self.B - Kmul(self.A, e1K)).rem(P))

    def norm(self):
        """The product over the two roots: an element of K6 (the model's Lemma 142.1, with K6 for K)."""
        return (Kmul(self.B, self.B) - Kmul(Kmul(self.A, self.B), e1K) + Kmul(Kmul(self.A, self.A), e0K)).rem(P)

    def inv(self):
        ni = self.norm().invert(P)              # raises an error if the norm is zero in K6
        cj = self.conj()
        return El(Kmul(cj.A, ni), Kmul(cj.B, ni))

    def __truediv__(self, o):
        return self*lift(o).inv()

    def __rtruediv__(self, o):
        return lift(o)*self.inv()

    def __pow__(self, k):
        acc = El(ZERO, ONE)
        for _ in range(k):
            acc = acc*self
        return acc

    def is_zero(self):
        return self.A.is_zero and self.B.is_zero


def lift(o):
    if isinstance(o, El):
        return o
    return El(ZERO, o if isinstance(o, sp.Poly) else Kel(o))


# ---------------------------------------------------------------- the tests of Script BU, for any arithmetic


def weights(nodes, one):
    """The weights of the interpolatory rule on [0, 1] with these nodes (lines 82 to 88 solve the same system)."""
    ws = []
    for j in range(len(nodes)):
        others = [nodes[k] for k in range(len(nodes)) if k != j]
        cs = [one]
        for nd in others:
            new = cs + [one*0]
            for i in range(1, len(new)):
                new[i] = new[i] - nd*cs[i - 1]
            cs = new
        num, den = one*0, one
        for i, c in enumerate(cs):
            num = num + c/(len(cs) - i)
        for o in others:
            den = den*(nodes[j] - o)
        ws.append(num/den)
    return ws


def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2] - M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2] - M[1][2]*M[2][0])
            + M[0][2]*(M[1][0]*M[2][1] - M[1][1]*M[2][0]))


def solve3(M, rhs):
    """Cramer's rule for a 3 by 3 system (the script uses LU)."""
    d = det3(M)
    return [det3([[rhs[i] if k == j else M[i][k] for k in range(3)] for i in range(3)])/d for j in range(3)]


def bu_tests(Wv, w4, w3, one):
    """Lines 79 to 139 of Script BU. The scales that need absolute values (sc0, and the sums of |terms|) are left
    to the caller."""
    w2, w1 = 1 - 2*Wv, 1 - Wv
    nodes = [one*0, w4, w3, w2, w1, one]
    be = weights(nodes, one)
    defect = [sum((be[i]*nodes[i]**j for i in range(6)), one*0) - one/(j + 1) for j in (6, 7, 8)]
    b1, bp, b7v, b9v, b10v, b12 = be
    five = nodes[:5]

    def P5p(i):
        acc = one
        for j in range(5):
            if j != i:
                acc = acc*(five[i] - five[j])
        return acc

    Vv, Pv = 1 - w3, 1 - w4
    Mm, rr = [], []
    for j in (1, 2, 3):
        extra = Wv**3*(Wv - Vv)/4 if j == 3 else one*0
        Mm.append([b10v*Wv**j, b9v*(2*Wv)**j, b10v*(Wv**(j + 1)/(j + 1) + extra)])
        rr.append(b7v*Vv**(j + 1)/(j + 1))
    a107v, a97v, s7v = solve3(Mm, rr)
    s7closed = b7v*Vv**2*(2*Wv - Vv)/(b10v*Wv**3)
    s9v = -4*b9v/b10v
    a109v = 4*Wv*b9v/b10v
    Qv = [one, P5p(4)/(s9v*P5p(3)), P5p(4)/(s7v*P5p(2))]
    pts = [w1, w2, w3]
    q = solve3([[pts[i]**j for j in range(3)] for i in range(3)], Qv)
    Q = lambda z: q[0] + q[1]*z + q[2]*z**2
    Rint = lambda z: q[0]*z**2/2 + q[1]*z**3/3 + q[2]*z**4/4
    Q4 = Q(w4)
    sp4 = P5p(4)/(Q4*P5p(1))
    a7p = Rint(w3)/(w4*Q4)
    a9p = (Rint(w2) - a97v*w3*Q(w3))/(w4*Q4)
    a10p = (Rint(w1) - a107v*w3*Q(w3) - a109v*w2*Q(w2))/(w4*Q4)
    terms = []
    for j in (1, 2, 3):
        extra = Wv**3*(Wv - Pv)/4 if j == 3 else one*0
        terms.append([b10v*a10p*Wv**j, b9v*a9p*(2*Wv)**j, b7v*a7p*Vv**j,
                      -bp*Pv**(j + 1)/(j + 1), sp4*b10v*(Wv**(j + 1)/(j + 1) + extra)])
    return dict(be=be, defect=defect, s7=s7v, s7closed=s7closed, q=q, R4=Rint(w4), Q4=Q4, terms=terms)


# ================================================================ Part B: the tests are defined everywhere
print("== Part B: the tests of Script BU over K6, for the order (w4, w3) = (n, n')")
nL = El(ONE, ZERO)
npL = nL.conj()
oneL = El(ZERO, ONE)
out("B0 self-test of the arithmetic: n + n' = -e1, n n' = e0, n/n = 1",
    (nL + npL + El(ZERO, e1K)).is_zero() and (nL*npL - El(ZERO, e0K)).is_zero() and (nL/nL - 1).is_zero())
try:
    ex = bu_tests(El(ZERO, Kel(W)), nL, npL, oneL)
    defined = True
except Exception as err:                        # a denominator whose norm is zero in K6
    ex, defined = None, False
    print("   a quantity of the tests is not defined: %s" % type(err).__name__, flush=True)
out("B1 every quantity of the tests is defined at every root of the sextic and for both orders of the two further "
    "nodes: the six nodes are distinct and no denominator vanishes (every division was by an element whose norm "
    "is not zero in K6)", defined)
out("B2 (the script's D0) no weight of the six-node rule vanishes, and the rule is exact to degree 8 (the moments of "
    "degree 6, 7, 8 hold exactly)",
    defined and all(not b.norm().is_zero for b in ex['be']) and all(d.is_zero() for d in ex['defect']))
out("B3 (the script's D1) the identity that the script tests on numbers holds exactly: "
    "sigma_7 = b_7 V^2 (2W - V)/(b_10 W^3)", defined and (ex['s7'] - ex['s7closed']).is_zero())

# ================================================================ Part C: T0 is not zero
print("== Part C: the test value T0 = R(w4)/sc0")
sumsL = [sum(tj, oneL*0) for tj in ex['terms']] if defined else []
nu_T0 = ex['R4'].norm() if defined else ZERO
nu_T = [x.norm() for x in sumsL] if defined else [ZERO]*3
out("C1 (the script's D2) T0 is not zero for either order of the two further nodes at any root of the sextic, real "
    "or complex: R(w4) has a norm that is not zero in K6, and K6 is a field. So no node set passes the tests T0 "
    "to T3", defined and not nu_T0.is_zero)
if defined:
    print("   for information: the norms of the numerators of T1, T2, T3 are zero in K6: %s"
          % [x.is_zero for x in nu_T], flush=True)

# ================================================================ Part D: certified intervals at the real roots
print("== Part D: the tests at the real roots of the sextic, in interval arithmetic with 120 digits")
DPS = 120
iv.dps = DPS
Q_ = lambda q: iv.mpf(int(sp.Rational(q).p))/iv.mpf(int(sp.Rational(q).q))


def ev(p_, X):
    """A polynomial in W with rational coefficients, at the interval X."""
    v = iv.mpf(0)
    for c in sp.Poly(p_, W).all_coeffs():
        v = v*X + Q_(c)
    return v


sure = lambda v: bool(v.a > 0) or bool(v.b < 0)


def near(v, s_, digits):
    """The enclosure v rounds to the printed number s_, which was printed with this many significant digits:
    v lies within half a unit of the last of these digits."""
    S = R(s_)
    e = 0
    while abs(S) >= R(10)**(e + 1):
        e += 1
    while abs(S) < R(10)**e:
        e -= 1
    return bool(abs(v - Q_(S)).b <= Q_(R(1, 2)*R(10)**(e - digits + 1)).a)


def close(p_, q_):
    """Two enclosures agree to 40 digits."""
    return bool(abs(p_ - q_).b < abs(p_).a*Q_(R(1, 10**40)))


def largest(vs):
    """The largest of several enclosures, if that is certain."""
    for v in vs:
        if all(v is o or bool(v.a > o.b) for o in vs):
            return v
    return None


# the numbers in the stored output of compute-70-1: W, w4 and w3 with 15 digits, the tests with 8; the four node
# sets in the order of the script
BU = [
    dict(W='0.298178850127546', w4='0.919775405975915', w3='0.135421855901024',
         T=['0.36376929', '-0.45024249', '-0.099239659', '-0.014604519']),
    dict(W='0.298178850127546', w4='0.135421855901024', w3='0.919775405975915',
         T=['-0.48999724', '-0.10728418', '-0.17373371', '-0.24889906']),
    dict(W='0.80903926680402', w4='0.839573123224501', w3='0.525365383883211',
         T=['0.052039666', '-0.68387939', '-0.32910992', '-0.081188454']),
    dict(W='0.80903926680402', w4='0.525365383883211', w3='0.839573123224501',
         T=['-0.082037958', '-0.39715902', '-0.57501706', '-0.58059484']),
]
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep_n, rep_t, sets = True, True, True, True, 0
for (lo, hi), _ in roots:
    Wv = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    E0, E1 = ev(e0K.as_expr(), Wv), ev(e1K.as_expr(), Wv)
    disc = E1**2 - 4*E0                                                     # line 149
    if not bool(disc.a > 0):
        good = False
        print("   W ~ %s: the two further nodes are not real and distinct for certain" % sp.N(lo, 12), flush=True)
        continue
    x1, x2 = (-E1 + iv.sqrt(disc))/2, (-E1 - iv.sqrt(disc))/2               # line 153
    pair = []
    for (w4, w3) in ((x1, x2), (x2, x1)):                                   # line 159
        res = bu_tests(Wv, w4, w3, iv.mpf(1))
        q = res['q']
        sc0 = abs(q[0])*w4**2/2 + abs(q[1])*abs(w4)**3/3 + abs(q[2])*w4**4/4    # line 124
        sums = [sum(tj, iv.mpf(0)) for tj in res['terms']]
        Ts = [res['R4']/sc0] + [sums[j]/sum((abs(z) for z in res['terms'][j]), iv.mpf(0)) for j in range(3)]
        good = good and sure(Ts[0])
        pair.append((res, sums))
        if sets < len(BU):
            rep_n = (rep_n and near(Wv, BU[sets]['W'], 15) and near(w4, BU[sets]['w4'], 15)
                     and near(w3, BU[sets]['w3'], 15))
            rep_t = rep_t and all(near(Ts[i], BU[sets]['T'][i], 8) for i in range(4))
        sets += 1
        iv.dps = 12
        print("   W in %s, w4 in %s, w3 in %s: T0 in %s" % (Wv, w4, w3, Ts[0]), flush=True)
        print("      T1 in %s, T2 in %s, T3 in %s" % tuple(Ts[1:]), flush=True)
        iv.dps = DPS
    # parts C and D meet: the product over the two orders is the norm of the exact value
    if len(pair) == 2:
        tied = (tied and close(pair[0][0]['R4']*pair[1][0]['R4'], ev(nu_T0.as_expr(), Wv))
                and all(close(pair[0][1][i]*pair[1][1][i], ev(nu_T[i].as_expr(), Wv)) for i in range(3)))
    else:
        tied = False
out("D1 the sextic has exactly %d real roots; at both, the two further nodes are real, and the enclosures of T0 for "
    "the %d node sets exclude zero" % (len(roots), sets),
    good and P.count_roots() == len(roots) == 2 and sets == 4)
out("D2 parts C and D agree, to 40 digits: at each real root, the products over the two orders of R(w4) and of the "
    "numerators of T1, T2 and T3 equal the norms of the exact values", tied and sets == 4)
out("D3 the points that Script BU printed are reproduced to the 15 digits printed: W, w4 and w3 of the four node "
    "sets", rep_n and sets == 4)
out("D4 the tests T0 to T3 of each of the four node sets that Script BU printed are reproduced to 8 digits",
    rep_t and sets == 4)

print("Exact: parts A, B and C (rational numbers and polynomials; B1 to B3 and C1 hold at all six roots of the "
      "sextic). Part D: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: Theorem 70A and the lemmas that lead to these tests, and that the tests are the right conditions "
      "for this leaf.")
print("run time %.1f s" % (time.time() - T0_))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
