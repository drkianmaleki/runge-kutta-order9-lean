# Proposed by claude-fable-5-2 in session 161 of fable_math_run.py, 2026-12-27 23:24.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, y, k0, k1, k2, a0, a1, a2, a3 = sp.symbols('t x y k0 k1 k2 a0 a1 a2 a3')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dt = sp.expand(D.subs(t, 1 - t))
C = t**3 - R(3, 2)*t**2 + R(9, 14)*t - R(1, 14)
N = t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42)
I = lambda f, lo, hi: sp.expand(sp.integrate(sp.expand(f), (t, lo, hi)))
# ---------- Part A: Step 7 of Theorem 161A ----------
p2 = t**2 - R(6, 5)*x*t + R(3, 10)*x**2
rep("A1 int_0^x t p2 = 0 and int_0^x t^2 p2 = 0", I(t*p2, 0, x) == 0 and I(t**2*p2, 0, x) == 0)
Qg = k2*t**2 + k1*t + k0
conds = [I(t*Qg, 0, x), I(t**2*Qg, 0, x)]
M = sp.Matrix([[sp.expand(e).coeff(k, 1) for k in (k2, k1, k0)] for e in conds])
mn = sp.factor(M[:, [1, 2]].det())
rep("A2 the two conditions on Q have rank 2 for x != 0 (a 2x2 minor is a monomial in x)",
    mn != 0 and len(sp.Poly(mn, x).terms()) == 1, "minor = %s" % mn)
lhs = I(t*(t - x)*p2, 0, y)
rep("A3 int_0^y t (t-x) p2 = y^2 (y-x)^2 (4y-3x)/20", sp.expand(lhs - y**2*(y - x)**2*(4*y - 3*x)/20) == 0)
res = sp.resultant(D, sp.expand(D.subs(t, R(3, 4)*t)), t)
rep("A4 no roots xi, xi' of D (real or complex) with xi' = 3 xi/4: resultant nonzero", res != 0, "Res = %s" % res)
PD = sp.Poly(D, t)
rep("A5 D has four real roots, all in (0,1)", PD.count_roots(0, 1) == 4)
rts = [sp.re(r) for r in PD.nroots(n=30)]
for r in sorted(rts):
    dist = min(abs(3*r/4 - s) for s in rts)
    print("   xi = %s   3xi/4 = %s   distance to the nearest root of D: %s"
          % (sp.N(r, 15), sp.N(3*r/4, 15), sp.N(dist, 6)), flush=True)
# ---------- Part B: Lemma 20.2 (Step 2) ----------
u = lambda z: [z**(r - 1) - 1 for r in (2, 3, 4)]
G = lambda z: [sp.integrate(1 - t**(r - 1), (t, z, 1)) for r in (2, 3, 4)]
det = sp.expand(sp.Matrix([u(x), G(x), G(y)]).det())
tgt = sp.expand((1 - x)**4*(y - x)**2*(1 - y)**2/24)
rep("B1 det[u(x), G(x), G(y)] = +-(1-x)^4 (y-x)^2 (1-y)^2/24",
    sp.expand(det - tgt) == 0 or sp.expand(det + tgt) == 0, "det = %s" % sp.factor(det))
# ---------- Part C: Step 5 and Remark 161.0 ----------
h = t**4 + a3*t**3 + a2*t**2 + a1*t + a0
sol = sp.solve([I(t*h*t**k, 0, 1) for k in range(4)], [a0, a1, a2, a3], dict=True)
rep("C1 the monic quartic h with t*h orthogonal to P_3 on [0,1] is D",
    len(sol) == 1 and sp.expand(h.subs(sol[0]) - D) == 0)
rep("C2 int_0^1 D = 1/630 and D(1) = 1/126", I(D, 0, 1) == R(1, 630) and D.subs(t, 1) == R(1, 126))
rep("C3 D - D(1-t) = -(4/9) C, N = D + (20/9) C, C = (t - 1/2)(t^2 - t + 1/7)",
    sp.expand(D - Dt + R(4, 9)*C) == 0 and sp.expand(N - D - R(20, 9)*C) == 0
    and sp.expand(C - (t - R(1, 2))*(t**2 - t + R(1, 7))) == 0)
rep("C4 gcd(D, C) = 1 and gcd(D, D(1-t)) = 1",
    sp.gcd(PD, sp.Poly(C, t)).degree() == 0 and sp.gcd(PD, sp.Poly(Dt, t)).degree() == 0)
if all(ok):
    print("VERDICT: every computation in Theorem 161A (Steps 2, 5, 7) and Remark 161.0 is confirmed, EXACT; "
          "A4 and C4 hold at every root, real or complex. The printed distances are numbers, for illustration only.")
else:
    print("VERDICT: a computation in 161A or 161.0 FAILED; see the FAIL line.")
print("NOT tested: the hand arguments of Steps 1 to 7 and the cited inputs 13A, 20.1, 42B, 8E, 69A'.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
