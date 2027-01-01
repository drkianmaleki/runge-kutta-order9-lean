#!/usr/bin/env python3
"""diag_157.py -- why two lines of Script FB (compute-157-1.py, session 157 of the ninth run) say FAIL.

Written by Claude (Fable 5.2) on Monday 28 December 2026 at about 11:15 Central, after the run of the ninth run's 17
scripts that the author approved at 11:00.  It is the chat's own diagnostic, not one of the run's scripts.

Script FB ends in SOME FAIL on two lines:

  A6  "control at s = 2: twin polynomial vanishes, s recovered, t^2 - e1 t + e0 has the other two roots"
  D2  "EXACT DECISION: gcd(R12, R13) has no factor besides x, x-1 and the factors of C(x)"
      with the note "admissible common factors: [3]"

Part 1 prints the four numbers behind A6 one by one, each computed as the script does and again in mpmath arithmetic
at 60 digits.  Part 2 rebuilds the three polynomials of part D with the script's own lines (twin, (i), (ii)), factors
gcd(R12, R13), and for every factor that the script calls admissible decides exactly where the common zeros lie:
  - which of the excluded values y = 0, y = 1, y = x make all three polynomials vanish at the roots of the factor;
  - whether any common zero is left once those are removed (Groebner basis of the ideal with 1 - z y (y-1)(y-x);
    the unit ideal means: none, real or complex).
In frame A the nodes 0, x, y, 1 are distinct, so a common zero with y in {0, 1, x} is not a frame.

Nothing here tests the hand frame (157.1, 157.2, Theorem 157A, Proposition 157.3) or that twin, (i), (ii) are the
right equations.  The script's own definitions are copied unchanged (its lines 9-19, 29-31, 38-41, 54-57, 59-60, 63-65).
"""
import sympy as sp, mpmath as mp, time

mp.mp.dps = 60
t0 = time.time()
ok = []


def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)


# ---------------------------------------------------------------- the script's definitions, unchanged
R = sp.Rational
t, x, y, s, e1, e0 = sp.symbols('t x y s e1 e0')
cD = [(1, 1), (-20, 9), (5, 3), (-10, 21), (5, 126)]      # D
cN = [(1, 1), (0, 1), (-5, 3), (20, 21), (-5, 42)]        # m_s = Nn - s*Cc
cC = [(1, 1), (-3, 2), (9, 14), (-1, 14)]
def ev(cs, a, num=False):
    r = 0
    for p, q in cs: r = r*a + (mp.mpf(p)/q if num else R(p, q))
    return r
D, Nn, Cc = (lambda a: ev(cD, a)), (lambda a: ev(cN, a)), (lambda a: ev(cC, a))
Dn, Nm, Cm = (lambda a: ev(cD, a, True)), (lambda a: ev(cN, a, True)), (lambda a: ev(cC, a, True))
Q = t**2 - e1*t + e0
Z = lambda X: sp.integrate(t*Q, (t, 0, X)); Z1 = lambda X: sp.integrate(t**2*Q, (t, 0, X))
E_i = Z(x); E_ii = (x*Z(y) - Z1(y))*x*D(x) + Z1(x)*y*D(y)
sx = Nn(x)/Cc(x); sub = {e1: sx - x - y, e0: (3*sx - 5)/(42*x*y)}
P1 = sp.Poly(sp.cancel((Nn(x)*Cc(y) - Nn(y)*Cc(x))/(x - y)), x, y)
rts = [mp.re(z) for z in mp.polyroots([1, -2, mp.mpf(4)/3, -mp.mpf(1)/3, mp.mpf(1)/42], maxsteps=500, extraprec=400)]
xa, ya, ra, rb = rts; sv = Nm(xa)/Cm(xa); a1 = sv - xa - ya; a0 = (3*sv - 5)/(42*xa*ya)

# ---------------------------------------------------------------- Part 1: the control A6
print("Part 1: the control A6 (tolerance of the script: 1e-45)", flush=True)
print("  roots of m_2 as mpmath returns them:", [mp.nstr(r, 20) for r in rts], flush=True)
tol = mp.mpf('1e-45')
tomp = lambda v: v if isinstance(v, mp.mpf) else mp.mpf(str(sp.N(v, 40)))
c_script = tomp(abs(P1.eval({x: xa, y: ya})))                        # the script's first component
f1 = sp.lambdify((x, y), P1.as_expr(), 'mpmath')
c_mp = abs(f1(xa, ya))                                               # the same polynomial in mpmath arithmetic
c_def = abs((Nm(xa)*Cm(ya) - Nm(ya)*Cm(xa))/(xa - ya))               # the same number from its definition
comps = [("twin polynomial at (xa, ya), by Poly.eval as in the script", c_script),
         ("twin polynomial at (xa, ya), mpmath arithmetic at 60 digits", c_mp),
         ("twin polynomial at (xa, ya), from its definition, 60 digits", c_def),
         ("|s - 2|", abs(sv - 2)),
         ("|ra^2 - e1 ra + e0|", abs(ra**2 - a1*ra + a0)),
         ("|rb^2 - e1 rb + e0|", abs(rb**2 - a1*rb + a0))]
for name, v in comps:
    print("  %-62s %-12s %s" % (name, mp.nstr(v, 3), "below 1e-45" if v < tol else "NOT below 1e-45"), flush=True)
print("  type of the value Poly.eval returns: %s" % type(P1.eval({x: xa, y: ya})).__name__, flush=True)
rep("1a the script's first component is the only one above the tolerance",
    c_script >= tol and all(v < tol for _, v in comps[3:]))
rep("1b the same polynomial at the same point vanishes to 1e-45 in 60-digit arithmetic (two ways)",
    c_mp < tol and c_def < tol)

# ---------------------------------------------------------------- Part 2: the exact test D2
print("Part 2: the exact test D2", flush=True)
def num(e):
    p = sp.Poly(sp.fraction(sp.cancel(e.subs(sub)))[0], x, y)
    return p.terms_gcd()[1].primitive()[1]
P2, P3 = num(E_i), num(E_ii)
R12 = sp.Poly(sp.resultant(P1.as_expr(), P2.as_expr(), y), x)
R13 = sp.Poly(sp.resultant(P1.as_expr(), P3.as_expr(), y), x)
bad = [sp.Poly(b, x).monic() for b in (x, x - 1, 2*x - 1, 7*x**2 - 7*x + 1)]   # x = 0, x = 1, C(x) = 0
g = sp.gcd(R12, R13)
fl = sp.factor_list(g.as_expr(), x)[1]
print("  degrees (x,y): twin %s, (i) %s, (ii) %s; deg R12 = %s, deg R13 = %s, deg gcd = %s"
      % (P1.degree_list(), P2.degree_list(), P3.degree_list(), R12.degree(), R13.degree(), g.degree()), flush=True)
for f, m in fl:
    print("  factor of the gcd (multiplicity %d, %s): %s"
          % (m, "excluded by the script" if sp.Poly(f, x).monic() in bad else "ADMISSIBLE for the script", f), flush=True)
adm = [f for f, m in fl if sp.Poly(f, x).monic() not in bad]
rep("2a the script's count is reproduced: one admissible common factor, of degree 3",
    [sp.Poly(f, x).degree() for f in adm] == [3])

z = sp.Symbol('z')
E1, E2, E3 = P1.as_expr(), P2.as_expr(), P3.as_expr()
y0cubic = sp.Poly(sp.cancel(sp.expand(42*(3*Nn(x) - 5*Cc(x)))/x), x)        # x != 0 with 0 a root of the same m_s
y1cubic = sp.Poly(sp.cancel(sp.expand(42*(3*Nn(x) - 7*Cc(x)))/(x - 1)), x)  # x != 1 with 1 a root of the same m_s
print("  x for which y = 0 is a twin of x (s = 5/3): %s = 0" % y0cubic.as_expr(), flush=True)
print("  x for which y = 1 is a twin of x (s = 7/3): %s = 0" % y1cubic.as_expr(), flush=True)
all_excluded = True
for f in adm:
    fp = sp.Poly(f, x)
    print("  admissible factor f = %s; irreducible over Q: %s; real roots: %s"
          % (f, fp.is_irreducible, [sp.N(r, 15) for r in sp.real_roots(fp)]), flush=True)
    red = [sp.rem(e, f, x) for e in (E1, E2, E3)]                     # the same ideal, lower degrees in x
    for name, y0 in (("y = 0", sp.Integer(0)), ("y = 1", sp.Integer(1)), ("y = x", x)):
        van = [sp.rem(sp.expand(e.subs(y, y0)), f, x) == 0 for e in (E1, E2, E3)]
        print("    at %s: twin, (i), (ii) vanish at every root of f: %s" % (name, van), flush=True)
    G = sp.groebner([f] + red, y, x, order='lex')
    print("    Groebner basis of (f, twin, (i), (ii)), lex with y > x: %s" % [str(e) for e in G.exprs], flush=True)
    Gs = sp.groebner([f] + red + [1 - z*y*(y - 1)*(y - x)], z, y, x, order='lex')
    unit = list(Gs.exprs) == [sp.Integer(1)]
    print("    with 1 - z y (y-1)(y-x) added: %s" % ("the unit ideal" if unit else [str(e) for e in Gs.exprs]), flush=True)
    all_excluded = all_excluded and unit
    print("    f is a constant multiple of the cubic for y = 0: %s; for y = 1: %s"
          % (sp.rem(y0cubic, fp).is_zero and y0cubic.degree() == fp.degree(),
             sp.rem(y1cubic, fp).is_zero and y1cubic.degree() == fp.degree()), flush=True)
rep("2b EXACT: at the roots of every admissible factor, each common zero of twin, (i), (ii) has y in {0, 1, x}",
    bool(adm) and all_excluded)
rep("2c EXACT, with 2b: twin, (i), (ii) have no common zero, real or complex, with x, y outside {0, 1}, y != x, C(x) != 0",
    (not R12.is_zero) and (not R13.is_zero) and all_excluded)

print("Exact: 2a, 2b, 2c (resultants, factorisation, Groebner bases over Q). Numbers: part 1 (60 digits).", flush=True)
print("NOT tested: the hand frame of session 157 and that twin, (i), (ii) are the equations of frame A.", flush=True)
print("ALL PASS" if all(ok) else "SOME FAIL", "t=%.0fs" % (time.time() - t0), flush=True)
