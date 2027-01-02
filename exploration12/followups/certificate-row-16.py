#!/usr/bin/env python3
"""certificate-row-16.py -- an exact form of the numerical last steps of row 16 (M = 0, m = 1, |Z'| = 6) of the
model's table.

A follow-up of the project, written by Claude (Fable 5.2) on 1 January 2027 in the project's chat. It is not a
program of the runs, and nobody else has read it.

The steps.  In the model's table of cases (session 168, section 3.3), row 16 ends on "DF 70 digits, DG to DL 50
to 60 digits". The programs are compute-106-1.py to compute-112-1.py (Scripts DF, DG, DH, DI, DJ, DK, DL). Their
numerical statements are made at the same points as in rows 14, 15 and 18: u is a real root of a polynomial P12
of degree 12, y is the common root of G(u, .) and K~(u, .), and n1 < n2 are the two other roots of G(u, .)
("the other twins"). With 50 to 70 digits, at the two real points that exist, they report:

  (Q)    the rule on the six nodes 0, 2u, y, n1, n2, 1 is exact to degree 8                        DF B
  (K)    K~(u, n) is not zero at the other twins                                                   DH B, DI B
  (E)    T_y(n) = K~(u, n) + 15 D(2u) n (n - 2u)(n - y) is not zero at the other twins             DI B, DJ B, DK B, DL B
  (D)    D is not zero at 2u, at y and at the other twins                                          DI B
  (j4)   the second divided difference of j_4 at 2u, y, n is not zero for both other twins n;
         the same thing as "Omega_4(v_3) is not zero"                                             DF B7, DH B, DI B
  (j3)   the second divided difference of j_3 at 2u, y, n is not zero for both other twins n;
         the same thing as "Omega^(3)(v_3) is not zero"                                           DF B89, DH B
  (107)  C(u) is not zero, and the second divided differences of K~/(t (t - 2u)) and of 1/(t (t - 2u)) at
         y, n1, n2 are not zero ("the linearity of 107A is violated")                              DG B2
  (rat)  the two ratios 120 j_3[2u, y, n]/j_4[2u, y, n], n = n1 and n = n2, differ ("the test of Remark 107.3
         fails")                                                                                   DG B2
  (z8)   (n1 - u)(n1 - 2u)(n1 - y) T_y(n2) and (n2 - u)(n2 - 2u)(n2 - y) T_y(n1) differ ("the z = 8 test
         fails")                                                                                   DK B

Here D is the quartic of the scripts, C(u) = 168 u^3 - 112 u^2 + 21 u - 1,
j_3(z) = z^3 (z^2 - 6uz + 10u^2)/(120 D(z)) and j_4(z) = (z^5/30 - e1 z^4/20 + e2 z^3/12 - e3 z^2/6)/D(z) with
e1 = 3u + y, e2 = 2u^2 + 3uy, e3 = 2u^2 y.

What this program shows, with no rounding in parts A to C.
  A.  The points are those of the scripts: the resultant of G and K~ is a constant times the cube of a quartic
      times an irreducible polynomial P12 of degree 12, and over K = Q[u]/(P12) the common root is y0 in K, with
      G = g3 (t - y0)(t^2 + e1 t + e0). This is the setting of the model's Lemma 142.1 and Script EP. The
      integrals J_4 and T_3 of Script DF are t D(t) j_4(t) and t D(t) j_3(t).
  B.  Every quantity of the scripts' numerical parts is defined at every root of P12, real or complex: the six
      nodes are distinct and no denominator vanishes. No weight of the rule vanishes, and the rule is exact to
      degree 8 (Q). The conditions of Script DF for an admissible point hold at every root of P12.
  C.  (K), (E), (D), (j4), (j3), (107), (rat) and (z8) at every root of P12, real or complex. A quantity that
      depends on the twin n is an element A n + B of K[t]/(t^2 + e1 t + e0); its norm is the product over the
      two twins, and it is not zero in K. K is a field, so the quantity is not zero at either twin at any root
      of P12 (Lemma 142.1). A quantity that is the same for both twins is an element of K and is not zero.
  D.  A second arithmetic: at the two real roots, the same formulas in interval arithmetic with 120 digits, from
      roots isolated exactly. Every enclosure excludes zero; each product over the two twins equals the norm of
      parts B and C; and the numbers that the seven scripts printed at these points are reproduced.

The formulas of the scripts are written once, in the function row16 below, and evaluated in two arithmetics:
exactly in K[t]/(t^2 + e1 t + e0), and in intervals. The reproduction of the printed numbers is what ties these
formulas to those of the scripts.

Not tested: the theorems of sessions 98 to 112 that lead to these tests, that they are the right conditions for
this leaf, and why the points with D(2u) = 0 (the quartic factor of the resultant) need no test here. The exact
parts of the seven scripts are not repeated, except the resultant and the identities of A1 and A4. Three
numerical parts are not statements at
the points of this row and are not treated: part C of Script DF, a cross-check for another row (row 12, which the
table puts in class X); part B1 of Script DG, which tries the identity of Theorem 107A at eight rational values of
u (C6 below shows that identity exactly at the points of this row); and the comparisons with the values worked
out by hand in sessions 106, 107 and 109. Script DG takes u with 15 digits; its printed numbers are compared here
with the values at the exact roots, to the 8 digits printed.

Run:  python certificate-row-16.py      (a few seconds; needs sympy and mpmath)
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
u, y, t, s = sp.symbols('u y t s')

# ---------------------------------------------------------------- from compute-106-1.py (Script DF), lines 14 to 16, 18,
# ---------------------------------------------------------------- 20, 22, 23 and 44 to 46
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
Kp = sp.expand(8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2))
pi3 = s*(s - u)*(s - 2*u)
J4 = sp.integrate(sp.expand((t - s)*pi3*(s - y)), (s, 0, t))
T3 = sp.integrate(sp.expand((t - s)**2*pi3/2), (s, 0, t))
qq, rr = sp.div(sp.Poly(Kp, y), sp.Poly(y - 2*u, y))
fl = sp.factor_list(sp.resultant(G, qq.as_expr(), y), u)
P12s = [f for f, mm in fl[1] if sp.Poly(f, u).degree() == 12]
# ---------------------------------------------------------------- from compute-107-1.py (Script DG), lines 15 to 17
C = 168*u**3 - 112*u**2 + 21*u - 1
Gi = sp.Matrix(4, 4, lambda i, j: R(1, i + j + 2) - R(1, i + j + 3)).inv()
K3 = sp.expand(sum(Gi[i, j]*t**i*s**j for i in range(4) for j in range(4)))
# ---------------------------------------------------------------- end of the lines of the scripts
Kt = qq.as_expr()                                                       # K~(u, y), in the variable y

# ================================================================ Part A: the points, and the field K
print("== Part A: the points of the scripts, and the field K = Q[u]/(P12)")
Dq = sp.Poly(sp.numer(sp.together(D(2*u))), u)
quartics = [sp.Poly(f, u) for f, mm in fl[1] if sp.Poly(f, u).degree() == 4]
out("A1 (y - 2u) divides K; Res_y(G, K~) = const * quartic^3 * P12: the factor degrees are [(4, 3), (12, 1)]; the "
    "quartic is the numerator of D(2u), which the scripts leave out; P12 is irreducible over Q; and K_3 is "
    "symmetric with G = K_3(y, 2u)/60, the polynomial whose roots Scripts DG, DJ, DK and DL take",
    rr.is_zero and sorted((sp.Poly(f, u).degree(), mm) for f, mm in fl[1]) == [(4, 3), (12, 1)]
    and len(P12s) == 1 and len(quartics) == 1 and Dq.degree() == 4 and sp.rem(Dq, quartics[0]).is_zero
    and sp.Poly(P12s[0], u, domain='QQ').is_irreducible
    and sp.expand(K3 - K3.subs({t: s, s: t}, simultaneous=True)) == 0
    and sp.expand(K3.subs({t: y, s: 2*u}, simultaneous=True) - 60*G) == 0)
P = sp.Poly(P12s[0], u, domain='QQ')
lcG, lcK = sp.Poly(G, y).LC(), sp.numer(sp.together(sp.Poly(Kt, y).LC()))
out("A2 nothing is lost in the elimination: the leading coefficients of G and of K~ in y have no common root, so "
    "the u of every common point is a root of the resultant",
    sp.gcd(sp.Poly(lcG, u), sp.Poly(lcK, u)).degree() == 0)


def Kel(e):
    """An expression in u, as an element of K."""
    return sp.Poly(sp.expand(e), u, domain='QQ').rem(P)


def Kmul(p_, q_):
    return (p_*q_).rem(P)


ZERO, ONE = Kel(0), Kel(1)
lin = [h for h in sp.subresultants(G, Kt, y) if sp.degree(h, y) == 1][0]
s1, s0 = [Kel(c) for c in sp.Poly(lin, y).all_coeffs()]
y0K = Kmul(-s0, s1.invert(P))
g3, g2, g1, g0 = [Kel(c) for c in sp.Poly(G, y).all_coeffs()]
g3i = g3.invert(P)
e1K = (Kmul(g2, g3i) + y0K).rem(P)
e0K = (Kmul(g1, g3i) + Kmul(e1K, y0K)).rem(P)


def Kpoly_at(expr, var, z):
    """A polynomial in var with coefficients in Q[u], at the element z of K."""
    acc = ZERO
    for c in sp.Poly(expr, var).all_coeffs():
        acc = (Kmul(acc, z) + Kel(c)).rem(P)
    return acc


out("A3 y0 in K is a common root of G(u, .) and K~(u, .), and G = g3 (t - y0)(t^2 + e1 t + e0) over K",
    Kpoly_at(G, y, y0K).is_zero and Kpoly_at(Kt, y, y0K).is_zero and (g0 + Kmul(g3, Kmul(e0K, y0K))).rem(P).is_zero)
E1s, E2s, E3s = 3*u + y, 2*u**2 + 3*u*y, 2*u**2*y
out("A4 the integrals J_4 and T_3 of Script DF are t D(t) j_4(t) and t D(t) j_3(t) with the j_4 and j_3 of Scripts DG "
    "and DH: J_4 = t^6/30 - e1 t^5/20 + e2 t^4/12 - e3 t^3/6 and T_3 = t^4 (t^2 - 6ut + 10u^2)/120",
    sp.expand(J4 - (t**6/30 - E1s*t**5/20 + E2s*t**4/12 - E3s*t**3/6)) == 0
    and sp.expand(T3 - t**4*(t**2 - 6*u*t + 10*u**2)/120) == 0)


class El:
    """An element A n + B of K[t]/(t^2 + e1 t + e0), with n the class of t."""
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
        """The product over the two roots: an element of K (the model's Lemma 142.1)."""
        return (Kmul(self.B, self.B) - Kmul(Kmul(self.A, self.B), e1K) + Kmul(Kmul(self.A, self.A), e0K)).rem(P)

    def inv(self):
        ni = self.norm().invert(P)              # raises an error if the norm is zero in K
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


# ---------------------------------------------------------------- the formulas of the scripts, for any arithmetic


def weights(nodes, one):
    """The weights of the interpolatory rule on [0, 1] with these nodes (lines 82 to 87 of Script DF solve the same system)."""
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


def terms_of(expr, *gens):
    return [(mon, sp.Rational(cf)) for mon, cf in sp.Poly(expr, *gens, domain='QQ').terms()]


KT_TERMS, K3_TERMS = terms_of(Kt, u, y), terms_of(K3, t, s)


def at(terms, vals, one):
    """A polynomial with rational coefficients, given by its terms, at elements of the arithmetic."""
    acc = one*0
    for mon, cf in terms:
        term = one*int(cf.p)/int(cf.q)
        for v, e in zip(vals, mon):
            if e:
                term = term*v**e
        acc = acc + term
    return acc


def row16(uu, y0, n1, n2, one):
    """The quantities of the numerical parts of Scripts DF to DL at one point, for the other twins in the order
    (n1, n2). Absolute values and relative sizes are left to the caller."""
    q = lambda a_, b_: one*a_/b_
    a0 = 2*uu
    Dv = lambda z: z**4 - q(20, 9)*z**3 + q(5, 3)*z**2 - q(10, 21)*z + q(5, 126)
    Ktv = lambda z: at(KT_TERMS, (uu, z), one)
    D2 = Dv(a0)
    sec = lambda z: 15*D2*z*(z - a0)*(z - y0)                                # DI line 74
    T = lambda z: Ktv(z) + sec(z)                                            # DI 74, DJ 78, DK 75, DL 104
    e1_, e2_, e3_ = 3*uu + y0, 2*uu**2 + 3*uu*y0, 2*uu**2*y0                 # DH line 69
    j3 = lambda z: z**3*(z**2 - 6*uu*z + 10*uu**2)/(120*Dv(z))               # DH line 70; DG line 71; DF: T3/(z D)
    j4 = lambda z: (z**5/30 - e1_*z**4/20 + e2_*z**3/12 - e3_*z**2/6)/Dv(z)  # DH line 71; DG line 70; DF: J4/(z D)
    slopes = lambda f, z: ((f(y0) - f(a0))/(y0 - a0), (f(z) - f(y0))/(z - y0))      # d1, d2 of DH 57 and DI 56
    dd = lambda f, p: ((f(p[2]) - f(p[1]))/(p[2] - p[1]) - (f(p[1]) - f(p[0]))/(p[1] - p[0]))/(p[2] - p[0])  # DG 47

    def om(j, z):
        """p1 and p2 of DF lines 56 to 60, with J = z D(z) j(z)."""
        nA, nB = -j(a0), -j(y0)
        return (z*Dv(z)*j(z), (nA + (nB - nA)*(z - a0)/(y0 - a0))*z*Dv(z))

    tw = [n1, n2]
    nodes = [one*0, a0, y0, n1, n2, one]
    bw = weights(nodes, one)
    defect = [sum((bw[i]*nodes[i]**k for i in range(6)), one*0) - one/(k + 1) for k in (6, 7, 8)]
    Cu = 168*uu**3 - 112*uu**2 + 21*uu - 1
    g_ = lambda z: Ktv(z)/(z*(z - a0))                                       # DG lines 56 and 73
    h_ = lambda z: 1/(z*(z - a0))                                            # DG lines 57 and 74
    gam = 2400*uu**3*D2*Cu/(at(K3_TERMS, (a0, a0), one) - at(K3_TERMS, (one*0, a0), one))   # DG line 49
    return dict(
        bw=bw, defect=defect, D2=D2, Dy=Dv(y0), Cu=Cu,
        K=[Ktv(z) for z in tw], sec=[sec(z) for z in tw], T=[T(z) for z in tw], Dn=[Dv(z) for z in tw],
        s3=[slopes(j3, z) for z in tw], s4=[slopes(j4, z) for z in tw],
        j4pts=[j4(z) for z in (a0, y0, n1, n2)], j3pts=[120*j3(z) for z in (a0, y0, n1, n2)],
        om4=[om(j4, z) for z in tw], om3=[om(j3, z) for z in tw],
        ddg=dd(g_, [y0, n1, n2]), ddh=dd(h_, [y0, n1, n2]), gam=gam,
        rat=[120*dd(j3, [a0, y0, z])/dd(j4, [a0, y0, z]) for z in tw],       # DG line 72
        zL=(n1 - uu)*(n1 - a0)*(n1 - y0)*T(n2), zR=(n2 - uu)*(n2 - a0)*(n2 - y0)*T(n1))   # DK line 84


# ================================================================ Part B: everything is defined; the rule
print("== Part B: the quantities of the scripts over K, for the twins in the order (n, n')")
nL = El(ONE, ZERO)
npL = nL.conj()
oneL = El(ZERO, ONE)
xL = El(Kel(u), y0K)                            # a test element u n + y0, with both parts not zero
out("B0 self-test of the arithmetic: n + n' = -e1, n n' = e0, G(u, n) = 0, and for x = u n + y0: x/x = 1 and x times "
    "its conjugate is its norm",
    (nL + npL + El(ZERO, e1K)).is_zero() and (nL*npL - El(ZERO, e0K)).is_zero() and (nL/nL - 1).is_zero()
    and (El(ZERO, g3)*nL**3 + El(ZERO, g2)*nL**2 + El(ZERO, g1)*nL + El(ZERO, g0)).is_zero()
    and (xL/xL - 1).is_zero() and (xL*xL.conj() - El(ZERO, xL.norm())).is_zero()
    and not xL.A.is_zero and not xL.B.is_zero)
try:
    ex = row16(El(ZERO, Kel(u)), El(ZERO, y0K), nL, npL, oneL)
    defined = True
except Exception as err:                        # a denominator whose norm is zero in K
    ex, defined = None, False
    print("   a quantity is not defined: %s" % type(err).__name__, flush=True)
out("B1 every quantity of the numerical parts is defined at every root of P12, real or complex: the six nodes are "
    "distinct and no denominator vanishes (every division was by an element whose norm is not zero in K)",
    defined)
NUW = ex['bw'][3].norm() if defined else ZERO    # the weight at the twin n, times the weight at the twin n'
out("B2 (Q) the rule on the six nodes is exact to degree 8 (the moments of degree 6, 7, 8 hold exactly); its weights "
    "at 0, 2u, y0 and 1 are elements of K, and no weight vanishes at any root of P12",
    defined and all(d.is_zero() for d in ex['defect']) and all(ex['bw'][j].A.is_zero for j in (0, 1, 2, 5))
    and all(not ex['bw'][j].B.is_zero for j in (0, 1, 2, 5)) and not NUW.is_zero
    and (ex['bw'][4] - ex['bw'][3].conj()).is_zero())
# the conditions of Script DF for an admissible point (its lines 71 to 75), apart from "real"
adm = [y0K, (y0K - Kel(u)).rem(P), (y0K - Kel(2*u)).rem(P)]
discK = (Kmul(e1K, e1K) - 4*e0K).rem(P)
out("B3 the conditions of Script DF for an admissible point hold at every root of P12: y0 is not 0, u or 2u; the "
    "three roots of G(u, .) are distinct (the discriminant of t^2 + e1 t + e0 is not zero in K, and n - y0 has a norm "
    "that is not zero in K); D(2u) and D(y0) are not zero in K",
    all(not a_.is_zero for a_ in adm) and not discK.is_zero and not (nL - El(ZERO, y0K)).norm().is_zero
    and defined and not ex['D2'].B.is_zero and not ex['Dy'].B.is_zero)

# ================================================================ Part C: the statements, exactly
print("== Part C: the statements (K), (E), (D), (j4), (j3), (107), (rat) and (z8), exactly")
inK = lambda x: x.A.is_zero                      # the element does not depend on the twin
if defined:
    d4 = ex['s4'][0][1] - ex['s4'][0][0]         # d2 - d1 of DH and DI, for j_4 at the twin n
    d3 = ex['s3'][0][1] - ex['s3'][0][0]
    o4 = ex['om4'][0][0] + ex['om4'][0][1]       # p1 + p2 of DF, for J_4 at the twin n
    o3 = ex['om3'][0][0] + ex['om3'][0][1]
    ratd = ex['rat'][0] - ex['rat'][1]
    z8 = ex['zL'] - ex['zR']
    NU = dict(K=ex['K'][0].norm(), T=ex['T'][0].norm(), Dn=ex['Dn'][0].norm(), d4=d4.norm(), d3=d3.norm(),
              o4=o4.norm(), o3=o3.norm(), rat=ratd.norm(), z8=z8.norm())
else:
    NU = dict.fromkeys(('K', 'T', 'Dn', 'd4', 'd3', 'o4', 'o3', 'rat', 'z8'), ZERO)
out("C1 (K) K~(u, n) is not zero at either other twin at any root of P12 (the norm is not zero in K); with A3, "
    "exactly one root of G(u, .) is a root of K~(u, .)", defined and not NU['K'].is_zero)
out("C2 (E) T_y(n) is not zero at either other twin at any root of P12 (the norm is not zero in K)",
    defined and not NU['T'].is_zero)
out("C3 (D) D(2u) and D(y0) are not zero in K, and D(n) is not zero at either other twin (the norm is not zero in K)",
    defined and inK(ex['D2']) and not ex['D2'].B.is_zero and inK(ex['Dy']) and not ex['Dy'].B.is_zero
    and not NU['Dn'].is_zero)
out("C4 (j4) the second divided difference of j_4 at 2u, y0, n is not zero at either other twin: the difference of "
    "the two slopes of Scripts DH and DI, and p1 + p2 of Script DF (Omega_4), each have a norm that is not zero in K",
    defined and not NU['d4'].is_zero and not NU['o4'].is_zero)
out("C5 (j3) the second divided difference of j_3 at 2u, y0, n is not zero at either other twin: the difference of "
    "the two slopes of Script DH, and p1 + p2 of Script DF (Omega^(3)), each have a norm that is not zero in K",
    defined and not NU['d3'].is_zero and not NU['o3'].is_zero)
out("C6 (107) C(u) is not zero in K; the second divided differences of K~/(t (t - 2u)) and of 1/(t (t - 2u)) at "
    "y0, n, n' are elements of K and are not zero; and the first is gamma times the second, exactly",
    defined and inK(ex['Cu']) and not ex['Cu'].B.is_zero and inK(ex['ddg']) and not ex['ddg'].B.is_zero
    and inK(ex['ddh']) and not ex['ddh'].B.is_zero and (ex['ddg'] - ex['gam']*ex['ddh']).is_zero())
out("C7 (rat) the two ratios 120 j_3[2u, y0, n]/j_4[2u, y0, n] for the two other twins differ at every root of P12: "
    "their difference has a norm that is not zero in K", defined and not NU['rat'].is_zero)
out("C8 (z8) the two sides of the z = 8 test of Script DK differ at every root of P12: their difference has a norm "
    "that is not zero in K", defined and not NU['z8'].is_zero)

# ================================================================ Part D: certified intervals at the real roots
print("== Part D: the same quantities at the real roots of P12, in interval arithmetic with 120 digits")
DPS = 120
iv.dps = DPS
Q_ = lambda q: iv.mpf(int(sp.Rational(q).p))/iv.mpf(int(sp.Rational(q).q))


def ev(p_, X):
    """A polynomial in u with rational coefficients, at the interval X."""
    v = iv.mpf(0)
    for c in sp.Poly(p_, u).all_coeffs():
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


rel2 = lambda a_, b_: abs(a_ + b_)/(abs(a_) + abs(b_))          # |p1 + p2|/(|p1| + |p2|): DF 60, DI 75, DJ 78, DL 105
gap2 = lambda a_, b_: abs(a_ - b_)/(abs(a_) + abs(b_))          # |d2 - d1|/(|d1| + |d2|): DH 58, DI 57, DK 85

# the numbers in the stored outputs of the seven scripts at the two real points, in the order of u. The number
# after a name is the number of digits printed.
PRINTED = [
    dict(u15='0.232705638291241', y15='1.33618959076265', n15=('0.156749024013581', '0.799784829169011'),
         n12=('0.156749024014', '0.799784829169'),
         w8=['0.044910015', '0.34591598', '-0.00023134752', '0.24991828', '0.29640906', '0.063078007'],
         j4_8=['-0.26602319', '-0.069127993', '0.16123616', '0.63152645'],
         j3_8=['5.5595491', '4.1476796', '-0.68080433', '-11.8893'],
         om4_5=('1.0', '1.0'), om3_5=('1.0', '1.0'),
         C8='-0.061151411', ddg8='0.0040095692', ddh8='-36.734585', rat8=('-13.561583', '-20.569186'),
         absK3=('0.000245', '0.000985'), rel3_6=('1.0', '1.0'), rel4_6=('1.0', '1.0'),
         D2_8='0.00196388', Dn6=('-0.00196431', '-0.00277488'), K6=('0.000244594', '-0.000984718'),
         sec6=('0.00168101', '-0.00422575'), T8=('0.0019256052', '-0.005210469'), relT4=('1.0', '1.0'),
         zL8='0.00014407944', zR8='-0.00019585538', gap4='1.0'),
    dict(u15='0.441617116131536', y15='0.358927336423818', n15=('0.118164472981991', '0.644170773029414'),
         n12=('0.118164472982', '0.644170773029'),
         w8=['0.033555181', '0.18825443', '0.27797235', '0.19020751', '0.27690511', '0.033105418'],
         j4_8=['0.54914214', '0.32442661', '-0.069215982', '-0.44286168'],
         j3_8=['-81.07844', '-19.465597', '0.84770009', '64.91931'],
         om4_5=('1.0', '1.0'), om3_5=('0.82476', '1.0'),
         C8='0.90036535', ddg8='0.49633862', ddh8='-53.247528', rat8=('27.472469', '-132.54535'),
         absK3=('0.00147', '0.0085'), rel3_6=('0.164166', '1.0'), rel4_6=('0.584609', '1.0'),
         D2_8='-0.0033146989', Dn6=('0.00321364', '0.00271074'), K6=('-0.00146926', '-0.00850313'),
         sec6=('-0.00108221', '0.00218406'), T8=('-0.0025514686', '-0.0063190618'), relT4=('1.0', '0.5913'),
         zL8='0.00037649035', zR8='3.5241888e-5', gap4='0.8288'),
]
roots = P.intervals(eps=R(1, 10**100))
good, tied, rep_pts, rep_DF, rep_DG, rep_DH, rep_DI, rep_DK = (True,)*8
real_sets, values = 0, 0
for (lo, hi), _ in roots:
    U = Q_(lo) + (Q_(hi) - Q_(lo))*iv.mpf([0, 1])
    E1, E0, Y0 = ev(e1K.as_expr(), U), ev(e0K.as_expr(), U), ev(y0K.as_expr(), U)
    disc = E1**2 - 4*E0
    if bool(disc.b < 0):
        print("   u ~ %s: the other twins are not real" % sp.N(lo, 12), flush=True)
        continue
    if not bool(disc.a > 0):
        good = False
        print("   u ~ %s: the discriminant is not decided" % sp.N(lo, 12), flush=True)
        continue
    n1, n2 = (-E1 - iv.sqrt(disc))/2, (-E1 + iv.sqrt(disc))/2               # n1 < n2
    r = row16(U, Y0, n1, n2, iv.mpf(1))
    d4v = [r['s4'][i][1] - r['s4'][i][0] for i in range(2)]
    d3v = [r['s3'][i][1] - r['s3'][i][0] for i in range(2)]
    o4v = [r['om4'][i][0] + r['om4'][i][1] for i in range(2)]
    o3v = [r['om3'][i][0] + r['om3'][i][1] for i in range(2)]
    ratd, z8v = r['rat'][0] - r['rat'][1], r['zL'] - r['zR']
    checked = (r['K'] + r['T'] + r['Dn'] + d4v + d3v + o4v + o3v + [r['D2'], r['Dy'], r['Cu'], r['ddg'], r['ddh'], ratd, z8v]
               + r['bw'])
    good = good and all(sure(v) for v in checked)
    values += len(checked)
    # parts C and D meet: each product over the two twins is the norm computed in K
    evK = lambda name: ev(NU[name].as_expr(), U)
    tied = (tied and close(r['K'][0]*r['K'][1], evK('K')) and close(r['T'][0]*r['T'][1], evK('T'))
            and close(r['Dn'][0]*r['Dn'][1], evK('Dn')) and close(d4v[0]*d4v[1], evK('d4'))
            and close(d3v[0]*d3v[1], evK('d3')) and close(o4v[0]*o4v[1], evK('o4')) and close(o3v[0]*o3v[1], evK('o3'))
            and close(ratd*(r['rat'][1] - r['rat'][0]), evK('rat')) and close(z8v*(r['zR'] - r['zL']), evK('z8'))
            and close(r['D2'], ev(ex['D2'].B.as_expr(), U)) and close(r['Dy'], ev(ex['Dy'].B.as_expr(), U))
            and close(r['Cu'], ev(ex['Cu'].B.as_expr(), U)) and close(r['ddg'], ev(ex['ddg'].B.as_expr(), U))
            and close(r['ddh'], ev(ex['ddh'].B.as_expr(), U))
            and close(r['bw'][3]*r['bw'][4], ev(NUW.as_expr(), U))
            and all(close(r['bw'][j], ev(ex['bw'][j].B.as_expr(), U)) for j in (0, 1, 2, 5))) if defined else False
    if real_sets < len(PRINTED):
        pr = PRINTED[real_sets]
        tw = (n1, n2)
        rep_pts = (rep_pts and near(U, pr['u15'], 15) and near(Y0, pr['y15'], 15)
                   and all(near(tw[i], pr['n15'][i], 15) and near(tw[i], pr['n12'][i], 12) for i in range(2))
                   and bool(abs(r['K'][0]).b < abs(r['K'][1]).a))           # the order by |K~| is the order by size
        rep_DF = (rep_DF and all(near(r['bw'][j], pr['w8'][j], 8) for j in range(6))
                  and all(near(r['j4pts'][j], pr['j4_8'][j], 8) and near(r['j3pts'][j], pr['j3_8'][j], 8) for j in range(4))
                  and all(near(rel2(*r['om4'][i]), pr['om4_5'][i], 5) and near(rel2(*r['om3'][i]), pr['om3_5'][i], 5)
                          for i in range(2)))
        rep_DG = (rep_DG and near(r['Cu'], pr['C8'], 8) and near(r['ddg'], pr['ddg8'], 8) and near(r['ddh'], pr['ddh8'], 8)
                  and all(near(r['rat'][i], pr['rat8'][i], 8) for i in range(2)))
        rep_DH = (rep_DH and all(near(abs(r['K'][i]), pr['absK3'][i], 3) and near(gap2(*r['s3'][i]), pr['rel3_6'][i], 6)
                                 and near(gap2(*r['s4'][i]), pr['rel4_6'][i], 6) for i in range(2)))
        rep_DI = (rep_DI and near(r['D2'], pr['D2_8'], 8)
                  and all(near(r['Dn'][i], pr['Dn6'][i], 6) and near(r['K'][i], pr['K6'][i], 6)
                          and near(r['sec'][i], pr['sec6'][i], 6) and near(r['T'][i], pr['T8'][i], 8)
                          and near(rel2(r['K'][i], r['sec'][i]), pr['relT4'][i], 4) for i in range(2)))
        rep_DK = (rep_DK and near(r['zL'], pr['zL8'], 8) and near(r['zR'], pr['zR8'], 8)
                  and near(gap2(r['zL'], r['zR']), pr['gap4'], 4))
    real_sets += 1
    iv.dps = 12
    print("   u in %s: y0 in %s, n1 in %s, n2 in %s" % (U, Y0, n1, n2), flush=True)
    print("      T_y(n1) in %s, T_y(n2) in %s" % (r['T'][0], r['T'][1]), flush=True)
    print("      slopes of j_4, d2 - d1: %s, %s; of j_3: %s, %s" % (d4v[0], d4v[1], d3v[0], d3v[1]), flush=True)
    print("      C(u) in %s; dd g in %s; dd h in %s; ratios in %s, %s"
          % (r['Cu'], r['ddg'], r['ddh'], r['rat'][0], r['rat'][1]), flush=True)
    print("      z = 8 test: left in %s, right in %s" % (r['zL'], r['zR']), flush=True)
    iv.dps = DPS
out("D1 P12 has exactly %d real roots, and at %d of them the other twins are real; there every enclosure of the "
    "quantities of part C and of the six weights excludes zero (%d values)" % (len(roots), real_sets, values),
    good and P.count_roots() == len(roots) and real_sets == 2 and values == 54)
out("D2 parts B, C and D agree, to 40 digits: at each of these roots the products over the two twins equal the nine "
    "norms of part C and the norm of the weight at a twin, and the nine quantities that are elements of K (five of "
    "part C, four weights) have the same values", tied and real_sets == 2)
out("D3 the points that the scripts printed are reproduced: u and y (15 digits), the other twins (15 and 12 digits); "
    "and at both points the order of the other twins by |K~|, which Scripts DH to DL use, is their order by size, "
    "which Scripts DF and DG use", rep_pts and real_sets == 2)
out("D4 Script DF: the six weights, j_4 and 120 j_3 at 2u, y, n1, n2 (8 digits) and the four relative sizes of "
    "Omega_4 and Omega^(3) (5 digits) are reproduced", rep_DF and real_sets == 2)
out("D5 Script DG: C(u), the two second divided differences and the two ratios (8 digits) are reproduced",
    rep_DG and real_sets == 2)
out("D6 Script DH: |K~| at the other twins (3 digits) and the relative second divided differences of j_3 and j_4 "
    "(6 digits; Script DI prints those of j_4 too) are reproduced", rep_DH and real_sets == 2)
out("D7 Scripts DI, DJ, DK and DL: D(2u) and T_y(n) (8 digits), D(n), K~(u, n) and the second term (6 digits) and the "
    "relative sizes of T_y(n) (4 digits) are reproduced", rep_DI and real_sets == 2)
out("D8 Script DK: the two sides of the z = 8 test (8 digits) and their relative gap (4 digits) are reproduced",
    rep_DK and real_sets == 2)

print("Exact: parts A, B and C (rational numbers and polynomials; B1 to B3 and C1 to C8 hold at all twelve roots of "
      "P12). Part D: interval arithmetic with outward rounding, on roots isolated exactly.")
print("Not tested: the theorems of sessions 98 to 112 that lead to these tests, that they are the right conditions "
      "for this leaf, and why the points with D(2u) = 0 need no test here. Part C of Script DF, part B1 of Script DG "
      "and the comparisons with hand values are not statements at the points of this row and are not treated.")
print("run time %.1f s" % (time.time() - T0_))
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
