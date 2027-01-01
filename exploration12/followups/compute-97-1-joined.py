# Joined by join_97.py from the two parts of session 97's reply (texts-97.json): the first part's code without its
# cut last line, then the continuation block, unchanged.  Nothing else differs from what the model wrote.
import sympy as sp, mpmath as mp, time
T0 = time.time()
R = sp.Rational
a, y, r, t, s, u, v, x, gm = sp.symbols('a y r t s u v x gm')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------------- Part A: algebra of Theorem 97A ----------------
p3, p4, a43, Y4, be, g0, d0, a53, a54, Y5 = sp.symbols('p3 p4 a43 Y4 be g0 d0 a53 a54 Y5')
so = sp.solve([p3*u + 2*u*p4 - gm**2*u**2/2, p3*u**2 + 4*u**2*p4 - gm**3*u**3/3], [p3, p4], dict=True)[0]
out("A1 weighted row on columns 1,3,4 at node gm*u: third moment leaves -gm^2 (gm-2)^2 u^4/4",
    sp.simplify(so[p3]*u**3 + 8*u**3*so[p4] - gm**4*u**4/4 + gm**2*(gm - 2)**2*u**4/4) == 0)
Y3 = u**2/2
s4 = sp.solve([Y4 + a43*u - 2*u**2, R(2, 3)*u*Y4 + a43*u**2 - R(8, 3)*u**3], [a43, Y4], dict=True)[0]
bev = sp.solve(s4[a43]*Y3 - be*u*s4[Y4], be)[0]
gd = sp.solve([x**2*Y3 - u**4/4 - (g0 + d0*u)*Y3,
               x**2*s4[Y4] + s4[a43]*u**3 - 4*u**4 - (g0 + 2*u*d0)*s4[Y4]], [g0, d0], dict=True)[0]
out("A2 stage 4: a43 = 4u, Y4 = -2u^2, Aq = (u-c)q, d4 = (x^2 - u^2 + u c/2) Y",
    sp.simplify(s4[a43] - 4*u) == 0 and sp.simplify(s4[Y4] + 2*u**2) == 0 and bev == -1
    and sp.simplify(gd[g0] - x**2 + u**2) == 0 and sp.simplify(gd[d0] - u/2) == 0)
s5 = sp.solve([Y5 + a53*u + 2*u*a54 - v**2/2,
               R(2, 3)*u*Y5 + a53*u**2 + 4*u**2*a54 - v**3/3,
               a53*Y3 + a54*s4[Y4] - bev*(v - u)*Y5], [a53, a54, Y5], dict=True)[0]
res5 = x**2*s5[Y5] + s5[a53]*u**3 + 8*u**3*s5[a54] - v**4/4 - (gd[g0] + gd[d0]*v)*s5[Y5]
out("A3 stage 5 off T at node v: Y5 = v^2/2 and the d4 residual is -v^2 (v-u)(v-2u)/4",
    sp.simplify(s5[Y5] - v**2/2) == 0 and sp.simplify(res5 + v**2*(v - u)*(v - 2*u)/4) == 0)
Da = D(a)                                   # a = 2u
def Gd(z): return Da*(6*z**5 - 15*a*z**4 + 10*a**2*z**3) - a**4*z*D(z)   # 120 D(a) F_d
pis = s*(s - a/2)*(s - a)
Fa = sp.integrate(pis, (s, 0, t))
IFa = sp.integrate(Fa.subs(t, s), (s, 0, t))
out("A4 F_a = t^2 (t-a)^2/4; 120 D(a) F_d = G_d; the three stage-5 values are a^5/120, -a^5/120, a^5/120",
    sp.expand(Fa - t**2*(t - a)**2/4) == 0
    and sp.expand(120*Da*IFa - a**4*t*D(t) - Gd(t)) == 0
    and sp.expand(IFa.subs(t, a) - a**5/120) == 0
    and sp.expand(sp.integrate(s*pis, (s, 0, a)) + a**5/120) == 0
    and sp.expand(R(4, 3)*(a/2)**5 + R(1, 3)*(a/2)*a**4 - a**5/5 - a**5/120) == 0)
C3t, rem = sp.div(sp.expand(Gd(t)), sp.expand(t*(t - a)), t)
c38 = 8*(a/2)**4*D(y) - Da*y**2*(3*y**2 - 15*(a/2)*y + 20*(a/2)**2)
E1 = sp.expand(C3t.subs(t, y))
Q = sp.cancel((C3t.subs(t, r) - E1)/(r - y))
E2 = sp.expand(30*Da*r*(r - a) - Q)
H = 30*Da*(r - y)*r**2*(r - a)**2 - Gd(r)
out("A5 G_d divisible by t(t-a); G_d(y) = -2y*(38C); row-8 equation = r(r-a)((r-y)E2 - E1)",
    sp.expand(rem) == 0 and sp.expand(Gd(y) + 2*y*c38) == 0
    and sp.expand(H - r*(r - a)*((r - y)*E2 - E1)) == 0)

# ---------------- Part B: the system (N4) ----------------
M = t*(t - 1)*(t - a)*(t - y)*(t - r)
m = [sp.expand(sp.integrate(sp.expand(M*t**k), (t, 0, 1))) for k in range(4)]
A1 = sp.expand(m[1]**2 - m[0]*m[2]); A2 = sp.expand(m[1]*m[2] - m[0]*m[3])
def ip(e, *gens): return sp.Poly(sp.expand(e), *gens, domain='QQ').clear_denoms(convert=True)[1]
PE2 = ip(E2, r, a, y)
R1 = PE2.resultant(ip(A1, r, a, y)); R2 = PE2.resultant(ip(A2, r, a, y))
print("INFO r eliminated after %.1f s" % (time.time() - T0), flush=True)
PE1 = ip(E1, y, a)
S1 = sp.Poly(R1.as_expr(), y, a).resultant(PE1)
S2 = sp.Poly(R2.as_expr(), y, a).resultant(PE1)
S1 = sp.Poly(S1.as_expr(), a); S2 = sp.Poly(S2.as_expr(), a)
print("INFO y eliminated after %.1f s" % (time.time() - T0), flush=True)
nondeg = (not S1.is_zero) and (not S2.is_zero)
out("B1 both eliminants in a are nonzero polynomials (degrees %s, %s)" % (S1.degree(), S2.degree()), nondeg)
surv = []; tested = 0; best = None; trouble = False
if nondeg:
    g = sp.gcd(S1, S2)
    print("INFO degree of the exact gcd of the two eliminants:", g.degree(), flush=True)
    facs = sp.factor_list(g.as_expr())[1] if g.degree() > 0 else []
    mp.mp.dps = 60
    tol = mp.mpf(10)**(-20); eps = mp.mpf(10)**(-25)
    tom = lambda z: mp.mpf(str(sp.N(z, 70)))
    Dm = sp.lambdify(a, Da, 'mpmath')
    E1c = [sp.lambdify(a, c, 'mpmath') for c in sp.Poly(E1, y).all_coeffs()]
    E2c = [sp.lambdify((a, y), c, 'mpmath') for c in sp.Poly(E2, r).all_coeffs()]
    mf = [sp.lambdify((a, y, r), e, 'mpmath') for e in m]
    def rroots(cs):
        global trouble
        cs = [mp.mpf(c) for c in cs]
        big = max(abs(c) for c in cs)
        if big == 0:
            trouble = True; print("   WARN identically zero polynomial", flush=True); return []
        while cs and abs(cs[0]) <= big*mp.mpf(10)**(-40): cs = cs[1:]
        if len(cs) < 2: return []
        try:
            zs = mp.polyroots(cs, maxsteps=2000, extraprec=600)
        except Exception as ex:
            trouble = True; print("   WARN polyroots failed:", ex, flush=True); return []
        return [z.real for z in zs if abs(z.imag) < eps*(1 + abs(z))]
    for f, mult in facs:
        pf = sp.Poly(f, a)
        if pf.degree() < 1: continue
        # (continuation: this line replaces the cut line "rts = list(set(sp"; same indentation)
        rts = list(set(sp.real_roots(pf, multiple=True)))
        print("INFO gcd factor of degree %d, multiplicity %d, %d real roots"
              % (pf.degree(), mult, len(rts)), flush=True)
        for rt in rts:
            a0 = tom(rt)
            if abs(a0) < tol or abs(a0 - 1) < tol or abs(Dm(a0)) < tol:
                print("   skip a = %s (u = 0, or 2u = 1, or D(2u) = 0)" % mp.nstr(a0, 20), flush=True)
                continue
            for y0 in rroots([c(a0) for c in E1c]):
                if min(abs(y0), abs(y0 - a0/2), abs(y0 - a0), abs(y0 - 1)) < tol:
                    continue
                for r0 in rroots([c(a0, y0) for c in E2c]):
                    if min(abs(r0), abs(r0 - a0), abs(r0 - y0), abs(r0 - 1)) < tol:
                        continue
                    mm = [mp.mpf(h(a0, y0, r0)) for h in mf]
                    tested += 1
                    sc = max(abs(mm[1]**2 - mm[0]*mm[2]), abs(mm[1]*mm[2] - mm[0]*mm[3])) \
                         / (1 + sum(abs(z) for z in mm))**2
                    best = sc if best is None else min(best, sc)
                    print("   tested a = %s, y = %s, r = %s: scaled residual %s"
                          % (mp.nstr(a0, 15), mp.nstr(y0, 15), mp.nstr(r0, 15), mp.nstr(sc, 5)), flush=True)
                    if sc >= mp.mpf(10)**(-25):
                        if sc < mp.mpf(10)**(-12):
                            trouble = True
                            print("   WARN near miss: neither clearly zero nor clearly nonzero", flush=True)
                        continue
                    if abs(mm[0]) < tol:
                        # m0 = 0 forces m1 = m2 = m3 = 0: M orthogonal to P_3, n would be free
                        print("   DEGENERATE m0 = 0 (moments %s)" % [mp.nstr(z, 5) for z in mm], flush=True)
                        surv.append((a0, y0, r0, None))
                        continue
                    n0 = mm[1]/mm[0]
                    if min(abs(n0), abs(n0 - a0), abs(n0 - y0), abs(n0 - r0), abs(n0 - 1)) < tol:
                        print("   rejected: n = %s coincides with another node" % mp.nstr(n0, 15), flush=True)
                        continue
                    surv.append((a0, y0, r0, n0))
print("INFO triples (a, y, r) tested: %d; smallest scaled residual: %s"
      % (tested, "none" if best is None else mp.nstr(best, 5)), flush=True)
for (a0, y0, r0, n0) in surv:
    if n0 is None:
        print("SURVIVOR (degenerate, n free) u = %s, y = %s, r = %s"
              % (mp.nstr(a0/2, 30), mp.nstr(y0, 30), mp.nstr(r0, 30)), flush=True)
    else:
        print("SURVIVOR u = %s, y = %s, r = %s, n = %s"
              % (mp.nstr(a0/2, 30), mp.nstr(y0, 30), mp.nstr(r0, 30), mp.nstr(n0, 30)), flush=True)
        print("   shape (T) test, 3w - 1 - 2n for w in (0, 2u, y, r):",
              [mp.nstr(3*w - 1 - 2*n0, 10) for w in (mp.mpf(0), a0, y0, r0)], flush=True)
out("B2 no admissible real solution of (N4): leaf (B4) is empty", nondeg and len(surv) == 0 and not trouble)
print("VERDICT: the eliminants and their gcd are exact; the tests at the real roots of the gcd "
      "are 60-digit numerics. A FAIL on B1 means a possible one-parameter family, not emptiness. "
      "A SURVIVOR is a candidate node set only, not a method.", flush=True)
print("run time %.1f s" % (time.time() - T0), flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
