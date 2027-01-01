# Proposed by claude-fable-5-2 in session 157 of fable_math_run.py, 2026-12-27 22:31.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, time
mp.mp.dps = 60
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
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
# ---------- Part A: identities ----------
rep("A1 D and D(1-t) are orthogonal to P_2 for the weight t(1-t)",
    all(sp.integrate(sp.expand(t*(1 - t)*f*t**k), (t, 0, 1)) == 0 for f in (D(t), D(1 - t)) for k in range(3)))
lam = 5 - R(9, 4)*s
rep("A2 (1-lam)D + lam D(1-t) = Nn - s Cc with lam = 5 - 9s/4; 14 Cc = (2t-1)(7t^2-7t+1); D - D(1-t) = -(4/9)Cc",
    sp.expand((1 - lam)*D(t) + lam*D(1 - t) - Nn(t) + s*Cc(t)) == 0
    and sp.expand(14*Cc(t) - (2*t - 1)*(7*t**2 - 7*t + 1)) == 0 and sp.expand(D(t) - D(1 - t) + R(4, 9)*Cc(t)) == 0)
p2 = t**2 - R(6, 5)*x*t + R(3, 10)*x**2
rep("A3 t p_2 is orthogonal to P_1 on [0,x]", all(sp.expand(sp.integrate(t**k*p2, (t, 0, x))) == 0 for k in (1, 2)))
Q = t**2 - e1*t + e0
Z = lambda X: sp.integrate(t*Q, (t, 0, X)); Z1 = lambda X: sp.integrate(t**2*Q, (t, 0, X))
E_i = Z(x); E_ii = (x*Z(y) - Z1(y))*x*D(x) + Z1(x)*y*D(y)
rep("A4 Q = p_2: x Z(y) - Z_1(y) = -y^2 (y-x)^2 (4y-3x)/20",
    sp.expand((x*Z(y) - Z1(y)).subs({e1: R(6, 5)*x, e0: R(3, 10)*x**2}) + y**2*(y - x)**2*(4*y - 3*x)/20) == 0)
q4 = sp.Poly(sp.expand(p2*(t - x)*(t - R(3, 4)*x)), t).all_coeffs()
quad = sp.expand(120*(q4[2] + R(3, 2)*q4[1] + R(5, 3)))
rep("A5 n_1 = 0: sigma_2 = 3s/2 - 5/3 reads 378x^2 - 531x + 200 = 0, which has no real root",
    sp.expand(quad - (378*x**2 - 531*x + 200)) == 0 and sp.Poly(quad, x).count_roots() == 0)
sx = Nn(x)/Cc(x); sub = {e1: sx - x - y, e0: (3*sx - 5)/(42*x*y)}
P1 = sp.Poly(sp.cancel((Nn(x)*Cc(y) - Nn(y)*Cc(x))/(x - y)), x, y)
rts = [mp.re(z) for z in mp.polyroots([1, -2, mp.mpf(4)/3, -mp.mpf(1)/3, mp.mpf(1)/42], maxsteps=500, extraprec=400)]
xa, ya, ra, rb = rts; sv = Nm(xa)/Cm(xa); a1 = sv - xa - ya; a0 = (3*sv - 5)/(42*xa*ya)
rep("A6 control at s = 2: twin polynomial vanishes, s recovered, t^2 - e1 t + e0 has the other two roots",
    max(abs(P1.eval({x: xa, y: ya})), abs(sv - 2), abs(ra**2 - a1*ra + a0), abs(rb**2 - a1*rb + a0)) < mp.mpf('1e-45'))
# ---------- Part B: 12 in T (Theorem 157A, step 5) ----------
rr = sp.Poly(sp.rem(sp.expand(D(t)), p2, t), t).all_coeffs()
gB = sp.gcd(sp.Poly(rr[0], x), sp.Poly(rr[-1], x)) if len(rr) == 2 else sp.Poly(x, x)
rep("B1 p_2(t;x) divides D(t) for no x, real or complex (exact gcd of the remainder's coefficients)",
    len(rr) == 2 and gB.degree() == 0)
# ---------- Part C: frame A with deg Q = 1 ----------
c3 = 14*x**3 - 21*x**2 + 9*x - 1
rep("C1 no root x of 14x^3-21x^2+9x-1 has 2x/3 as a root (exact resultant)",
    sp.resultant(c3, sp.expand(c3.subs(x, 2*x/3)), x) != 0)
# ---------- Part D: frame A with deg Q = 2 ----------
def num(e):
    p = sp.Poly(sp.fraction(sp.cancel(e.subs(sub)))[0], x, y)
    return p.terms_gcd()[1].primitive()[1]
P2, P3 = num(E_i), num(E_ii)
print("  degrees (x,y): twin %s, (i) %s, (ii) %s" % (P1.degree_list(), P2.degree_list(), P3.degree_list()), flush=True)
R12 = sp.Poly(sp.resultant(P1.as_expr(), P2.as_expr(), y), x)
R13 = sp.Poly(sp.resultant(P1.as_expr(), P3.as_expr(), y), x)
rep("D1 the twin curve meets (i), and meets (ii), in finitely many points (both eliminants nonzero)",
    not R12.is_zero and not R13.is_zero, "deg R12 = %s, deg R13 = %s, t=%.0fs" % (R12.degree(), R13.degree(), time.time() - t0))
bad = [sp.Poly(b, x).monic() for b in (x, x - 1, 2*x - 1, 7*x**2 - 7*x + 1)]   # x = 0, x = 1, C(x) = 0
g = sp.gcd(R12, R13)
adm = [f for f, m in sp.factor_list(g.as_expr(), x)[1] if sp.Poly(f, x).monic() not in bad]
exact = (not R12.is_zero) and (not R13.is_zero) and not adm
rep("D2 EXACT DECISION: gcd(R12, R13) has no factor besides x, x-1 and the factors of C(x)", exact,
    "admissible common factors: %s" % [sp.Poly(f, x).degree() for f in adm])
# ---------- D3: numbers at the real points of {twin, (i)} ----------
def vals(x0, y0):
    sv = Nm(x0)/Cm(x0); a1 = sv - x0 - y0; a0 = (3*sv - 5)/(42*x0*y0)
    Zf = lambda X: (X**4/4, -a1*X**3/3, a0*X**2/2); Zg = lambda X: (X**5/5, -a1*X**4/4, a0*X**3/3)
    irel = abs(sum(Zf(x0)))/sum(abs(v) for v in Zf(x0))
    T1 = (x0*sum(Zf(y0)) - sum(Zg(y0)))*x0*Dn(x0); T2 = sum(Zg(x0))*y0*Dn(y0)
    return sv, irel, abs(T1 + T2)/(abs(T1) + abs(T2))
cy = [sp.lambdify(x, c, 'mpmath') for c in sp.Poly(P1.as_expr(), y).all_coeffs()]
pts = []
for f, m in sp.factor_list(R12.as_expr(), x)[1]:
    if sp.Poly(f, x).monic() in bad: continue
    for r in sp.real_roots(sp.Poly(f, x)):
        x0 = mp.mpf(str(sp.N(r, 60))); cf = [c(x0) for c in cy]
        while cf and abs(cf[0]) < mp.mpf('1e-45'): cf = cf[1:]
        for y0 in (mp.polyroots(cf, maxsteps=500, extraprec=400) if len(cf) > 1 else []):
            if abs(mp.im(y0)) > mp.mpf('1e-40'): continue
            y0 = mp.re(y0)
            if min(abs(y0), abs(y0 - 1), abs(y0 - x0)) < mp.mpf('1e-30'): continue
            sv, irel, iirel = vals(x0, y0)
            if irel < mp.mpf('1e-30'):
                pts.append(iirel)
                print("  point: x=%s y=%s s=%s lambda=%s  relative size of (ii) = %s"
                      % tuple(mp.nstr(z, 12) for z in (x0, y0, sv, 5 - mp.mpf(9)/4*sv, iirel)), flush=True)
print("  real points of {twin, (i)} with x != y, both outside {0,1}: %d" % len(pts), flush=True)
numbers = (not R12.is_zero) and all(v > mp.mpf('1e-10') for v in pts)
rep("D3 numbers (60 digits): (ii) is nonzero at every real point of {twin, (i)}"
    + (" [no such point: (i) alone excludes frame A]" if not pts else ""), numbers,
    "smallest relative |(ii)| = %s" % (mp.nstr(min(pts), 6) if pts else "n/a"))
# ---------- verdict ----------
if exact: print("DECISION: frame A (M = 8, 12 not in T) is EMPTY, exact (every root, real or complex).")
elif numbers: print("DECISION: frame A is empty ON NUMBERS only (D3); the exact gcd test D2 did not decide.")
else: print("DECISION: NOT decided; see D1-D3. A real point with (i) and (ii) is a candidate frame, not a method.")
print("Exact: A1-A5, B1, C1, D1, D2. Numbers: A6 (control), D3. NOT tested: the hand frame "
      "(157.1, 157.2, 157A steps 1-4, 157.3) and the cited 13A, 20.1, 49.1, 42B.")
print("ALL PASS" if all(ok) else "SOME FAIL", "t=%.0fs" % (time.time() - t0), flush=True)
