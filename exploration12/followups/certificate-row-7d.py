#!/usr/bin/env python3
"""certificate-row-7d.py -- an exact form of the numerical last step of leaf 7d (L-W4, z = 6, b_1 not 0, zero
weights off T; the sub-leaf |T| = 5 on five nodes) of the model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The step.  In the model's table of cases (session 168, section 3.3), leaf 7d ends on "57A + BI (60 digits)". The
program is compute-57-1.py (Script BI), part 4, "the closed test". It works with the quartics Pi_4 = A + s B that
are orthogonal to t (1 - t), t^2 (1 - t), t^3 (1 - t) on [0, 1], and asks that w1 and w2 = 2 w1 - 1 are both roots
of one of them. Its exact part gets the eliminant (w1 - 1) * sextic(w1)/588. At each real root w1 of the sextic
(two exist) it takes, with 60 digits, the other two roots of Pi_4 as w3, w4 in both orders, the six weights of
the rule on 0, w1, w2, w3, w4, 1, and four test values T0, T1, T2, T3 built from them. A node set survives only
if all four vanish. The script finds four admissible node sets and no survivor.

What this program shows, with no rounding in parts A to C.
  A.  The exact part of Script BI again: the family Pi_4, the eliminant and its sextic, which is irreducible.
      Over K6 = Q[w1]/(sextic): B(w1) is not zero, w1 and 2 w1 - 1 are roots of Pi_4, and the other two nodes
      are the roots n, n' of t^2 + c1 t + c2 with c1, c2 in K6.
  B.  Every quantity of the script's closed test is defined at every root of the sextic, real or complex, for
      both orders of the two further nodes: the six nodes are distinct, no weight vanishes, and no denominator
      of the test vanishes. The rule is exact to degree 8, and the script's numerical identity for K_7 holds
      exactly.
  C.  T0 is not zero: it is I_Q(w4) divided by a positive number, and I_Q(w4), an element of
      K6[t]/(t^2 + c1 t + c2), has a norm that is not zero in K6. K6 is a field, so T0 is not zero for either
      order at any root of the sextic. No node set passes the four tests.
  D.  Independent arithmetic: at the two real roots, the whole closed test in interval arithmetic with 120
      digits, from roots isolated exactly. The enclosures of T0 exclude zero; for I_Q(w4), T1, T2 and T3 the
      product over the two orders equals the norm of the exact value; and the numbers that Script BI printed
      are reproduced.

The formulas of the closed test (lines 94 to 96 and 138 to 175 of the script) are written once, in the function
closed_test below, and evaluated in two arithmetics: exactly in K6[t]/(t^2 + c1 t + c2), and in intervals.

Not tested: Theorem 57A and the lemmas of sessions 55 to 57 that lead to this test, that the test is the right
condition for this leaf, and parts 1 to 3 of Script BI, which are exact there.

Run:  python certificate-row-7d.py      (under a minute; needs sympy and mpmath)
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
t, w1, s = sp.symbols('t w1 s')

# ---------------------------------------------------------------- from compute-57-1.py (Script BI), lines 73 to 86
e2, e3, e4 = sp.symbols('e2 e3 e4')
Pi4 = t**4 - s*t**3 + e2*t**2 - e3*t + e4
sol = sp.solve([sp.integrate(sp.expand(t**(i + 1)*(1 - t)*Pi4), (t, 0, 1)) for i in range(3)],
               [e2, e3, e4], dict=True)[0]
Pi4s = sp.expand(Pi4.subs(sol))
Bp = sp.expand(sp.diff(Pi4s, s)); Ap = sp.expand(Pi4s - s*Bp)
Rw = sp.expand(Ap.subs(t, w1)*Bp.subs(t, 2*w1 - 1) - Ap.subs(t, 2*w1 - 1)*Bp.subs(t, w1))
Rred = sp.Poly(Rw, w1)
while Rred.degree() > 0 and Rred.eval(1) == 0:
    Rred = sp.div(Rred, sp.Poly(w1 - 1, w1))[0]
# ---------------------------------------------------------------- end of the lines of Script BI

# ================================================================ Part A: the points, and the field K6
print("== Part A: the eliminant of Script BI, and the field K6 = Q[w1]/(sextic)")
sextic = 4704*w1**6 - 17640*w1**5 + 26852*w1**4 - 21098*w1**3 + 8932*w1**2 - 1897*w1 + 152
P = sp.Poly(sextic, w1, domain='QQ')
out("A1 the quartics Pi_4 = A + s B are orthogonal to t (1 - t), t^2 (1 - t), t^3 (1 - t) for every s; the eliminant "
    "is (w1 - 1) * sextic/588 with sextic = 4704 w1^6 - 17640 w1^5 + 26852 w1^4 - 21098 w1^3 + 8932 w1^2 - 1897 w1 "
    "+ 152, which is irreducible over Q",
    all(sp.expand(sp.integrate(sp.expand(t**(i + 1)*(1 - t)*Pi4s), (t, 0, 1))) == 0 for i in range(3))
    and sp.expand(Rw - (w1 - 1)*sextic/588) == 0 and Rred.degree() == 6
    and sp.expand(Rred.as_expr() - sextic/588) == 0 and P.is_irreducible)


def Kel(e):
    """An expression in w1, as an element of K6."""
    return sp.Poly(sp.expand(e), w1, domain='QQ').rem(P)


def Kmul(p_, q_):
    return (p_*q_).rem(P)


ZERO, ONE = Kel(0), Kel(1)
x1K, x2K = Kel(w1), Kel(2*w1 - 1)
Ac = [Kel(c) for c in sp.Poly(Ap, t).all_coeffs()]
Bc = [Kel(c) for c in sp.Poly(Bp, t).all_coeffs()]
Bc = [ZERO]*(5 - len(Bc)) + Bc


def Khorner(cs, z):
    acc = ZERO
    for c in cs:
        acc = (Kmul(acc, z) + c).rem(P)
    return acc


Bw = Khorner(Bc, x1K)
s0 = Kmul(-Khorner(Ac, x1K), Bw.invert(P)) if not Bw.is_zero else ZERO      # line 106
co = [(a_ + Kmul(s0, b_)).rem(P) for a_, b_ in zip(Ac, Bc)]                  # line 108
rems = []
for rr in (x1K, x2K):                                                       # lines 109 to 115: synthetic division
    nc = [co[0]]
    for c in co[1:-1]:
        nc.append((c + Kmul(rr, nc[-1])).rem(P))
    rems.append((co[-1] + Kmul(rr, nc[-1])).rem(P))
    co = nc
out("A2 over K6: B(w1) is not zero; with s = -A(w1)/B(w1), both w1 and 2 w1 - 1 are roots of Pi_4; the other two "
    "nodes are the roots of t^2 + c1 t + c2 with c1, c2 in K6",
    not Bw.is_zero and all(x.is_zero for x in rems) and len(co) == 3 and (co[0] - ONE).is_zero)
c1, c2 = co[1], co[2]


class El:
    """An element A n + B of K6[t]/(t^2 + c1 t + c2), with n the class of t."""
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
        return El((Kmul(self.A, o.B) + Kmul(o.A, self.B) - Kmul(AA, c1)).rem(P), (Kmul(self.B, o.B) - Kmul(AA, c2)).rem(P))

    __rmul__ = __mul__

    def conj(self):
        """The same expression at the other root n' = -c1 - n."""
        return El(-self.A, (self.B - Kmul(self.A, c1)).rem(P))

    def norm(self):
        """The product over the two roots: an element of K6 (the model's Lemma 142.1, with K6 for K)."""
        return (Kmul(self.B, self.B) - Kmul(Kmul(self.A, self.B), c1) + Kmul(Kmul(self.A, self.A), c2)).rem(P)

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


# ---------------------------------------------------------------- the closed test of Script BI, for any arithmetic


def weights(nodes, one):
    """The weights of the interpolatory rule on [0, 1] with these nodes (lines 127 to 132 solve the same system)."""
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


def closed_test(x1, x2, x3, x4, one):
    """Lines 94 to 96 and 122 to 175 of Script BI."""
    xs = [x1, x2, x3, x4]
    nodes = [one*0] + xs + [one]
    bw = weights(nodes, one)
    defect = [sum((bw[j]*nodes[j]**k for j in range(6)), one*0) - one/(k + 1) for k in (6, 7, 8)]
    ph = lambda k, x: x**k*(x - 1)
    Iph = lambda k, x: (1 - x**(k + 2))/(k + 2) - (1 - x**(k + 1))/(k + 1)
    ld = lambda k: 1 if k == 2 else 0
    be = [bw[1], bw[2], bw[3], bw[4]]
    Wn, Yn, Vn = 1 - x1, 1 - x2, 1 - x3
    qn = -Yn**2*(2*Yn - 3*Wn)/Wn**3
    pn = Yn**2*(Yn - Wn)/Wn**2
    thn = (Yn - Wn)*Wn**3/(4*(2*Yn - 3*Wn))
    PsiN = lambda c, k: -Iph(k, x1) + (c - x1)*thn*ld(k)
    M7 = [[ph(k, x1), ph(k, x2), -PsiN(x3, k)] for k in range(3)]
    r7 = [be[2]*Iph(k, x3) for k in range(3)]
    X1, X2, K7 = solve3(M7, r7)
    K7closed = be[2]*Vn**2*(2*Wn - Vn)/Wn**3

    def dP(i):
        acc = one
        for j in range(4):
            if j != i:
                acc = acc*(xs[i] - xs[j])
        return acc

    kap = [be[0], qn*be[1], K7]
    Qv = [1/(kap[i]*xs[i]*dP(i)) for i in range(3)]
    MQ = [[xs[i]**j for j in range(3)] for i in range(3)]
    q0, q1, q2 = solve3(MQ, Qv)
    Qf = lambda x: q0 + q1*x + q2*x**2
    IQ = lambda x: q0*x**2/2 + q1*x**3/3 + q2*x**4/4
    Q4 = Qf(x4)
    kap4 = 1/(Q4*x4*dP(3))
    a109 = pn*be[1]/be[0]; a107 = X1/be[0]; a97 = X2/be[1]
    den = x4*Q4
    a7 = IQ(x3)/den
    a9 = (IQ(x2) - a97*x3*Qf(x3))/den
    a10 = (IQ(x1) - a107*x3*Qf(x3) - a109*x2*Qf(x2))/den
    T123 = [be[0]*a10*ph(k, x1) + be[1]*a9*ph(k, x2) + be[2]*a7*ph(k, x3)
            - be[3]*Iph(k, x4) - kap4*PsiN(x4, k) for k in range(3)]
    return dict(bw=bw, defect=defect, K7=K7, K7closed=K7closed, q=(q0, q1, q2), IQ4=IQ(x4), Q4=Q4, T123=T123)


# ================================================================ Part B: the closed test is defined everywhere
print("== Part B: the closed test of Script BI over K6, for the order (w3, w4) = (n', n)")
nL = El(ONE, ZERO)
npL = nL.conj()
oneL = El(ZERO, ONE)
out("B0 self-test of the arithmetic: n + n' = -c1, n n' = c2, n/n = 1, Pi_4(n) = 0",
    (nL + npL + El(ZERO, c1)).is_zero() and (nL*npL - El(ZERO, c2)).is_zero() and (nL/nL - 1).is_zero()
    and (nL**2 + El(ZERO, c1)*nL + El(ZERO, c2)).is_zero())
try:
    ex = closed_test(El(ZERO, x1K), El(ZERO, x2K), npL, nL, oneL)
    defined = True
except Exception as err:                        # a denominator whose norm is zero in K6
    ex, defined = None, False
    print("   a quantity of the test is not defined: %s" % type(err).__name__, flush=True)
out("B1 every quantity of the closed test is defined at every root of the sextic and for both orders of the two "
    "further nodes: the six nodes are distinct and no denominator vanishes (every division was by an element "
    "whose norm is not zero in K6)", defined)
out("B2 no weight of the six-node rule vanishes, and the rule is exact to degree 8 (the moments of degree 6, 7, 8 "
    "hold exactly)",
    defined and all(not b.norm().is_zero for b in ex['bw']) and all(d.is_zero() for d in ex['defect']))
out("B3 the identity that the script tests on numbers holds exactly: K_7 = beta_3 V^2 (2W - V)/W^3",
    defined and (ex['K7'] - ex['K7closed']).is_zero())

# ================================================================ Part C: T0 is not zero
print("== Part C: the test value T0 = I_Q(w4)/max|q_i|")
nu_T0 = ex['IQ4'].norm() if defined else ZERO
nu_T = [x.norm() for x in ex['T123']] if defined else [ZERO]*3
out("C1 T0 is not zero for either order of the two further nodes at any root of the sextic, real or complex: "
    "I_Q(w4) has a norm that is not zero in K6, and K6 is a field. So no node set passes the tests T0 to T3",
    defined and not nu_T0.is_zero)
if defined:
    print("   for information: the norms of T1, T2, T3 are zero in K6: %s" % [x.is_zero for x in nu_T], flush=True)

# ================================================================ Part D: certified intervals at the real roots
print("== Part D: the closed test at the real roots of the sextic, in interval arithmetic with 120 digits")
DPS = 120
iv.dps = DPS
Q_ = lambda q: iv.mpf(int(sp.Rational(q).p))/iv.mpf(int(sp.Rational(q).q))


def ev(p_, X):
    """A polynomial in w1 with rational coefficients, at the interval X."""
    v = iv.mpf(0)
    for c in sp.Poly(p_, w1).all_coeffs():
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


# the numbers in the stored output of compute-57-1: the nodes with 15 digits, the weights with 10, the tests with
# 12; the four node sets in the order of the script. The two real roots are printed there by sympy's N(z, 15),
# which works with 15 digits and does not always print the rounded last digit (0.701821149872453 for
# 0.70182114987245351...); they are compared to 14 digits.
BI_ROOTS = ['0.190960733195980', '0.701821149872453']
BI = [
    dict(nodes=['0.19096073319598', '-0.61807853360804', '0.839573123224501', '0.525365383883211'],
         weights=['0.05762240015', '0.2907059562', '-1.644704348e-5', '0.255435606', '0.3502334988', '0.04601898582'],
         T=['-0.00732934975002', '0.0250007960754', '0.0131345528275', '0.00690043938838']),
    dict(nodes=['0.19096073319598', '-0.61807853360804', '0.525365383883211', '0.839573123224501'],
         weights=['0.05762240015', '0.2907059562', '-1.644704348e-5', '0.3502334988', '0.255435606', '0.04601898582'],
         T=['0.0161782737595', '0.00417140973631', '0.00350220350057', '0.00294035593114']),
    dict(nodes=['0.701821149872454', '0.403642299744907', '0.919775405975915', '0.135421855901024'],
         weights=['0.03875380055', '0.2745339254', '0.3025202872', '0.1501571217', '0.2162087876', '0.01782607748'],
         T=['0.00159072878236', '0.0161045194903', '0.00218090391777', '0.000295342056086']),
    dict(nodes=['0.701821149872454', '0.403642299744907', '0.135421855901024', '0.919775405975915'],
         weights=['0.03875380055', '0.2745339254', '0.3025202872', '0.2162087876', '0.1501571217', '0.01782607748'],
         T=['-0.138369140083', '0.00306588764018', '0.00281992804893', '0.00259370046602']),
]
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep_n, rep_w, rep_t, sets = True, True, True, True, True, 0
for k, ((lo, hi), _) in enumerate(roots):
    X1 = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    C1, C2 = ev(c1.as_expr(), X1), ev(c2.as_expr(), X1)
    disc = C1**2 - 4*C2
    if not bool(disc.a > 0):
        good = False
        print("   w1 ~ %s: the two further nodes are not real and distinct for certain" % sp.N(lo, 12), flush=True)
        continue
    ra, rb = (-C1 + iv.sqrt(disc))/2, (-C1 - iv.sqrt(disc))/2               # line 120
    rep_n = rep_n and k < len(BI_ROOTS) and near(X1, BI_ROOTS[k], 14)
    pair = []
    for (x3, x4) in ((ra, rb), (rb, ra)):                                   # line 121
        res = closed_test(X1, 2*X1 - 1, x3, x4, iv.mpf(1))
        qs = largest([abs(z) for z in res['q']])                            # line 162
        if qs is None:
            good = False
            continue
        Ts = [res['IQ4']/qs] + res['T123']                                  # lines 163 and 174
        good = good and sure(Ts[0])
        pair.append(res)
        if sets < len(BI):
            xs = [X1, 2*X1 - 1, x3, x4]
            rep_n = rep_n and all(near(xs[i], BI[sets]['nodes'][i], 15) for i in range(4))
            rep_w = rep_w and all(near(res['bw'][j], BI[sets]['weights'][j], 10) for j in range(6))
            rep_t = rep_t and all(near(Ts[i], BI[sets]['T'][i], 12) for i in range(4))
        sets += 1
        iv.dps = 12
        print("   w1 in %s, w3 in %s, w4 in %s: T0 in %s" % (X1, x3, x4, Ts[0]), flush=True)
        print("      T1 in %s, T2 in %s, T3 in %s" % tuple(Ts[1:]), flush=True)
        iv.dps = DPS
    # parts C and D meet: the product over the two orders is the norm of the exact value
    if len(pair) == 2:
        tied = (tied and close(pair[0]['IQ4']*pair[1]['IQ4'], ev(nu_T0.as_expr(), X1))
                and all(close(pair[0]['T123'][i]*pair[1]['T123'][i], ev(nu_T[i].as_expr(), X1)) for i in range(3)))
    else:
        tied = False
out("D1 the sextic has exactly %d real roots; at both, the two further nodes are real, and the enclosures of T0 for "
    "the %d node sets exclude zero" % (len(roots), sets),
    good and P.count_roots() == len(roots) == 2 and sets == 4)
out("D2 parts C and D agree, to 40 digits: at each real root, the products over the two orders of I_Q(w4), T1, T2 "
    "and T3 equal the norms of the exact values", tied and sets == 4)
out("D3 the points that Script BI printed are reproduced: the two real roots (to 14 of the 15 digits printed) and "
    "the nodes of the four node sets (15 digits)", rep_n and sets == 4)
out("D4 the six weights of each of the four node sets that Script BI printed are reproduced to 10 digits",
    rep_w and sets == 4)
out("D5 the tests T0 to T3 of each of the four node sets that Script BI printed are reproduced to 12 digits",
    rep_t and sets == 4)

print("Exact: parts A, B and C (rational numbers and polynomials; B1 to B3 and C1 hold at all six roots of the "
      "sextic). Part D: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: Theorem 57A and the lemmas of sessions 55 to 57 that lead to this test, and that the test is "
      "the right condition for this leaf.")
print("run time %.1f s" % (time.time() - T0_))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
