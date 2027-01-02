#!/usr/bin/env python3
"""certificate-row-7c.py -- an exact form of the numerical last step of leaf 7c (L-W4, z = 6, b_1 not 0, T = Z)
of the model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The step.  In the model's table of cases (session 168, section 3.3), leaf 7c ends on "52.1: BD(d2) exact,
BD(d1) numbers". The program is compute-52-1.py (Script BD), part B, the sub-case (d1). With y3 = (3g - 1)/2 and
the moments m_j of t^j (1 - t)(t - g)(t - y3) on [0, 1], its exact part gets a polynomial P(g) of degree 6, the
determinant of a 3 by 3 matrix of moments. At each real root g of P (two exist) it takes, with 50 digits, the
two nodes y1, y2 as the roots of t^2 - sig t + pi (sig, pi from the moments) in both orders, a further number h,
the six weights of the rule on 0, y1, y2, y3, g, 1, and two relative test values T1 and T2. A node set survives
only if both vanish. The script finds four node sets; at each T2 is zero to rounding and T1 is not (-0.90,
-0.95, 0.61, 1.00). No node set survives.

What this program shows, with no rounding in parts A to C.
  A.  The exact part of part B of Script BD again: P(g) and its sextic, which is irreducible. Over
      K6 = Q[g]/(sextic) the 2 by 2 system for sig and pi is not degenerate, so y1, y2 are the roots n, n' of
      t^2 - sig t + pi with sig, pi in K6.
  B.  Every quantity of the script's tests is defined at every root of the sextic, real or complex, for both
      orders of y1, y2: the six nodes are distinct, h exists, no weight vanishes, and no denominator of the tests
      vanishes. The rule is exact to degree 8, and the script's numerical identity "B-chk" holds exactly.
  C.  T1 is not zero: its numerator, an element of K6[t]/(t^2 - sig t + pi), has a norm that is not zero in K6.
      K6 is a field, so T1 is not zero for either order at any root of the sextic. No node set passes the two
      tests. The numerator of T2 is zero exactly, which is what the script's values of 1e-48 show.
  D.  Independent arithmetic: at the two real roots, the tests in interval arithmetic with 120 digits, from roots
      isolated exactly. The enclosures of T1 exclude zero; the product of its numerator over the two orders
      equals the norm of the exact value; and the numbers that Script BD printed are reproduced.

The formulas of the tests (lines 31 to 34 and 81 to 115 of the script) are written once, in the function bd_tests
below, and evaluated in two arithmetics: exactly in K6[t]/(t^2 - sig t + pi), and in intervals.

Not tested: the statements of session 52 (52.1) and of 48B that lead to these tests, that the tests are the right
conditions for this leaf, and parts A and C of Script BD, which are exact there (part C is the sub-case (d2)).

Run:  python certificate-row-7c.py      (under a minute; needs sympy and mpmath)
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
t, g = sp.symbols('t g')

# ---------------------------------------------------------------- from compute-52-1.py (Script BD), lines 26 and 60 to 63
y3 = (3*g - 1)/2
Kq = sp.expand((t - g)*(t - y3))
m = {j: sp.integrate(sp.expand(t**j*(1 - t)*Kq), (t, 0, 1)) for j in range(1, 6)}
Hm = sp.Matrix([[m[3], m[2], m[1]], [m[4], m[3], m[2]], [m[5], m[4], m[3]]])
Pg = sp.Poly(sp.numer(sp.together(sp.expand(Hm.det()))), g)
# ---------------------------------------------------------------- end of the lines of Script BD

# ================================================================ Part A: the points, and the field K6
print("== Part A: the polynomial P(g) of Script BD, and the field K6 = Q[g]/(sextic)")
sextic = 7938*g**6 - 27783*g**5 + 39438*g**4 - 28917*g**3 + 11473*g**2 - 2310*g + 181
P = sp.Poly(sextic, g, domain='QQ')
out("A1 P(g) is the sextic 7938 g^6 - 27783 g^5 + 39438 g^4 - 28917 g^3 + 11473 g^2 - 2310 g + 181 up to a constant, "
    "and the sextic is irreducible over Q",
    Pg.degree() == 6 and sp.rem(Pg, sp.Poly(sextic, g)).is_zero and P.is_irreducible)


def Kel(e):
    """An expression in g, as an element of K6."""
    return sp.Poly(sp.expand(e), g, domain='QQ').rem(P)


def Kmul(p_, q_):
    return (p_*q_).rem(P)


ZERO, ONE = Kel(0), Kel(1)
mK = {j: Kel(m[j]) for j in m}
detK = (Kmul(mK[1], mK[3]) - Kmul(mK[2], mK[2])).rem(P)                      # line 70
deti = detK.invert(P) if not detK.is_zero else ZERO
sigK = Kmul((Kmul(mK[1], mK[4]) - Kmul(mK[2], mK[3])).rem(P), deti)          # line 74
piK = Kmul((Kmul(mK[2], mK[4]) - Kmul(mK[3], mK[3])).rem(P), deti)           # line 75
c1K, c2K = (-sigK), piK
out("A2 over K6 the 2 by 2 system of the script is not degenerate (m1 m3 - m2^2 is not zero), so y1 and y2 are the "
    "roots of t^2 - sig t + pi with sig, pi in K6", not detK.is_zero)


class El:
    """An element A n + B of K6[t]/(t^2 - sig t + pi), with n the class of t."""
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
        return El((Kmul(self.A, o.B) + Kmul(o.A, self.B) - Kmul(AA, c1K)).rem(P), (Kmul(self.B, o.B) - Kmul(AA, c2K)).rem(P))

    __rmul__ = __mul__

    def conj(self):
        """The same expression at the other root n' = sig - n."""
        return El(-self.A, (self.B - Kmul(self.A, c1K)).rem(P))

    def norm(self):
        """The product over the two roots: an element of K6 (the model's Lemma 142.1, with K6 for K)."""
        return (Kmul(self.B, self.B) - Kmul(Kmul(self.A, self.B), c1K) + Kmul(Kmul(self.A, self.A), c2K)).rem(P)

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


# ---------------------------------------------------------------- the tests of Script BD, for any arithmetic


def weights(nodes, one):
    """The weights of the interpolatory rule on [0, 1] with these nodes (lines 35 to 42 solve the same system)."""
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


def bd_tests(g0, a1, a2, one):
    """Lines 31 to 34 and 81 to 115 of Script BD. The relative sizes that need absolute values are left to the
    caller: T1 is the sum of the two parts of 'T1' over the sum of their absolute values, and T2 is the difference
    of the two parts of 'T2' over the sum of their absolute values."""
    Rr = lambda x, gg, hh: x**2*(3*x**2 - 4*(gg + hh)*x + 6*gg*hh)/12
    Ss = lambda x, s_, p_: -(1 - x)**2*((1 + 2*x + 3*x**2) - 2*s_*(1 + 2*x) + 6*p_)/12
    y3n = (3*g0 - 1)/2
    x = [one*0, a1, a2, y3n, g0, one]
    h0 = a1*(4*g0 - 3*a1)/(6*g0 - 4*a1)
    b = weights(x, one)
    defect = [sum((b[i]*x[i]**k for i in range(6)), one*0) - one/(k + 1) for k in (6, 7, 8)]
    B1, B2, B3 = b[1], b[2], b[3]
    Q = lambda v: (v - g0)*(v - h0)
    z = [one*0, a1, a2, y3n]

    def dP(i):
        acc = one
        for j in range(4):
            if j != i:
                acc = acc*(z[i] - z[j])
        return acc

    kap = B3*(1 - y3n)**2*(1 - g0)**2/16*Q(y3n)*dP(3)
    D4 = lambda i: kap/(Q(z[i])*dP(i))
    sQ, pQ = g0 + h0, g0*h0
    chk = D4(3) + B3*Ss(y3n, sQ, pQ)
    I2 = Ss(a2, y3n + g0, y3n*g0)
    T1 = (D4(2), B2*I2)
    a32 = (D4(2) + B2*Ss(a2, sQ, pQ))/(B3*(y3n - 1)*Q(y3n))
    a21 = Rr(a2, g0, h0)/(a1*Q(a1))
    a31 = (Rr(y3n, g0, h0) - a32*a2*Q(a2))/(a1*Q(a1))
    rhs = (B2*a21*(a2 - 1)*Q(a2) + B3*a31*(y3n - 1)*Q(y3n)
           - B1*Ss(a1, sQ, pQ))
    T2 = (D4(1), rhs)
    return dict(b=b, defect=defect, y3=y3n, h=h0, chk=chk, T1=T1, T2=T2)


# ================================================================ Part B: the tests are defined everywhere
print("== Part B: the tests of Script BD over K6, for the order (y1, y2) = (n, n')")
nL = El(ONE, ZERO)
npL = nL.conj()
oneL = El(ZERO, ONE)
out("B0 self-test of the arithmetic: n + n' = sig, n n' = pi, n/n = 1",
    (nL + npL - El(ZERO, sigK)).is_zero() and (nL*npL - El(ZERO, piK)).is_zero() and (nL/nL - 1).is_zero())
try:
    ex = bd_tests(El(ZERO, Kel(g)), nL, npL, oneL)
    defined = True
except Exception as err:                        # a denominator whose norm is zero in K6
    ex, defined = None, False
    print("   a quantity of the tests is not defined: %s" % type(err).__name__, flush=True)
out("B1 every quantity of the tests is defined at every root of the sextic and for both orders of y1, y2: the six "
    "nodes are distinct, h exists (6g - 4 y1 is not zero), and no denominator vanishes (every division was by an "
    "element whose norm is not zero in K6)", defined)
out("B2 no weight of the six-node rule vanishes, and the rule is exact to degree 8 (the moments of degree 6, 7, 8 "
    "hold exactly)",
    defined and all(not b_.norm().is_zero for b_ in ex['b']) and all(d.is_zero() for d in ex['defect']))
out("B3 the identity that the script tests on numbers (B-chk) holds exactly: Delta_4(w_3) = -B_3 S(y_3)",
    defined and ex['chk'].is_zero())

# ================================================================ Part C: T1 is not zero
print("== Part C: the two tests T1 and T2")
T1L = (ex['T1'][0] + ex['T1'][1]) if defined else oneL*0
T2L = (ex['T2'][0] - ex['T2'][1]) if defined else oneL
nu_T1 = T1L.norm()
out("C1 T1 is not zero for either order of y1, y2 at any root of the sextic, real or complex: its numerator has a "
    "norm that is not zero in K6, and K6 is a field. So no node set passes the two tests",
    defined and not nu_T1.is_zero)
out("C2 the numerator of T2 is zero exactly, at every root of the sextic and for both orders (the script prints "
    "values of the size 1e-48 for T2)", defined and T2L.is_zero())

# ================================================================ Part D: certified intervals at the real roots
print("== Part D: the tests at the real roots of the sextic, in interval arithmetic with 120 digits")
DPS = 120
iv.dps = DPS
Q_ = lambda q: iv.mpf(int(sp.Rational(q).p))/iv.mpf(int(sp.Rational(q).q))


def ev(p_, X):
    """A polynomial in g with rational coefficients, at the interval X."""
    v = iv.mpf(0)
    for c in sp.Poly(p_, g).all_coeffs():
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


# the numbers in the stored output of compute-52-1: g, y1, y2, y3 and h with 12 digits, T1 with 8, the weights with
# 6; the four node sets in the order of the script
BD = [
    dict(g='0.210873912008', y1='0.84655147632', y2='0.5434457214', y3='-0.183689131987', h='0.676997243125',
         T1='-0.895472', weights=['0.0722681', '0.244838', '0.340829', '-0.00179049', '0.299919', '0.043936']),
    dict(g='0.210873912008', y1='0.5434457214', y2='0.84655147632', y3='-0.183689131987', h='0.470651739488',
         T1='-0.95006962', weights=['0.0722681', '0.340829', '0.244838', '-0.00179049', '0.299919', '0.043936']),
    dict(g='0.429400422121', y1='0.981327497527', y2='0.746088166138', y3='0.144100633181', h='0.89218960049',
         T1='0.61180981', weights=['0.0412407', '0.237407', '0.291036', '0.230044', '0.321652', '-0.12138']),
    dict(g='0.429400422121', y1='0.746088166138', y2='0.981327497527', y3='0.144100633181', h='0.952225114618',
         T1='0.99789538', weights=['0.0412407', '0.291036', '0.237407', '0.230044', '0.321652', '-0.12138']),
]
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep_n, rep_t, t2_zero, sets = True, True, True, True, True, 0
for (lo, hi), _ in roots:
    G0 = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    SIG, PI = ev(sigK.as_expr(), G0), ev(piK.as_expr(), G0)
    disc = SIG**2 - 4*PI                                                    # line 76
    if not bool(disc.a > 0):
        good = False
        print("   g ~ %s: y1, y2 are not real and distinct for certain" % sp.N(lo, 12), flush=True)
        continue
    r1, r2 = (SIG + iv.sqrt(disc))/2, (SIG - iv.sqrt(disc))/2               # line 80
    pair = []
    for (a1, a2) in ((r1, r2), (r2, r1)):                                   # line 82
        res = bd_tests(G0, a1, a2, iv.mpf(1))
        T1n = res['T1'][0] + res['T1'][1]
        T1 = T1n/(abs(res['T1'][0]) + abs(res['T1'][1]))                    # lines 108 and 109
        T2 = (res['T2'][0] - res['T2'][1])/(abs(res['T2'][0]) + abs(res['T2'][1]))   # line 115
        good = good and sure(T1)
        t2_zero = t2_zero and bool(T2.a <= 0) and bool(T2.b >= 0) and bool(abs(T2).b < Q_(R(1, 10**90)))
        pair.append(T1n)
        if sets < len(BD):
            d = BD[sets]
            rep_n = (rep_n and near(G0, d['g'], 12) and near(a1, d['y1'], 12) and near(a2, d['y2'], 12)
                     and near(res['y3'], d['y3'], 12) and near(res['h'], d['h'], 12))
            rep_t = (rep_t and near(T1, d['T1'], 8)
                     and all(near(res['b'][i], d['weights'][i], 6) for i in range(6)))
        sets += 1
        iv.dps = 12
        print("   g in %s, y1 in %s, y2 in %s, h in %s: T1 in %s" % (G0, a1, a2, res['h'], T1), flush=True)
        iv.dps = DPS
    # parts C and D meet: the product over the two orders is the norm of the exact value
    tied = tied and len(pair) == 2 and close(pair[0]*pair[1], ev(nu_T1.as_expr(), G0))
out("D1 the sextic has exactly %d real roots; at both, y1 and y2 are real, and the enclosures of T1 for the %d node "
    "sets exclude zero; the enclosures of T2 contain zero and are narrower than 1e-90" % (len(roots), sets),
    good and t2_zero and P.count_roots() == len(roots) == 2 and sets == 4)
out("D2 parts C and D agree, to 40 digits: at each real root, the product over the two orders of the numerator of "
    "T1 equals the norm of the exact value", tied and sets == 4)
out("D3 the points that Script BD printed are reproduced to the 12 digits printed: g, y1, y2, y3 and h of the four "
    "node sets", rep_n and sets == 4)
out("D4 the values of T1 (8 digits) and the six weights (6 digits) of each of the four node sets that Script BD "
    "printed are reproduced", rep_t and sets == 4)

print("Exact: parts A, B and C (rational numbers and polynomials; B1 to B3, C1 and C2 hold at all six roots of the "
      "sextic). Part D: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: the statements of sessions 48 and 52 that lead to these tests, and that the tests are the right "
      "conditions for this leaf.")
print("run time %.1f s" % (time.time() - T0_))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
