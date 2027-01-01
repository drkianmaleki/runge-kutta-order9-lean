# Proposed by claude-fable-5-2 in session 166 of fable_math_run.py, 2026-12-28 00:26.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, numpy as np
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, s, a, b, g, d, m, v, A, B, k = sp.symbols('t x s a b gamma delta m v A B kappa')
N = t**4 - R(5, 3)*t**2 + R(20, 21)*t - R(5, 42); C = (t - R(1, 2))*(t**2 - t + R(1, 7))
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
E = x**4 - x**2/6 + R(1, 336); Ch = x**3 - R(3, 28)*x
rep("A1 N - sC = E - (s-2)Chat and D = E - (2/9)Chat at t = 1/2 + x",
    sp.expand((N - s*C).subs(t, R(1, 2) + x) - (E - (s - 2)*Ch)) == 0 and sp.expand(D.subs(t, R(1, 2) + x) - (E - R(2, 9)*Ch)) == 0)
Wr = sp.expand(sp.diff(E, x)*Ch - E*sp.diff(Ch, x))
rep("A2 E'Chat - E Chat' = x^6 - 13/84 x^4 + x^2/112 + 1/3136, no real root",
    sp.expand(Wr - (x**6 - R(13, 84)*x**4 + x**2/112 + R(1, 3136))) == 0 and sp.Poly(Wr, x).count_roots() == 0)
F1 = 3*a**2 - 4*(g + d)*a + 6*g*d; F2 = 3*(1 - b)**2 - 4*(2 - g - d)*(1 - b) + 6*(1 - g)*(1 - d)
W = (t - g)*(t - d)
e1 = (2*a - 3*g)*(3*d - 2*a) - a**2/2; e2 = (3*d - 2*b - 1)*(1 + 2*b - 3*g) - (1 - b)**2/2
rep("A3 12 int_0^a tW = a^2 F1; 12 int_b^1 (1-t)W = (1-b)^2 F2; e1 = -(3/2)F1; e2 = -(3/2)F2",
    sp.expand(12*sp.integrate(t*W, (t, 0, a)) - a**2*F1) == 0 and sp.expand(12*sp.integrate((1 - t)*W, (t, b, 1)) - (1 - b)**2*F2) == 0
    and sp.expand(e1 + R(3, 2)*F1) == 0 and sp.expand(e2 + R(3, 2)*F2) == 0)
Gs = 7*(a**2 - b**2) - 6*a + 1 + 2*(s - 1)*(1 - 2*(a - b))
rep("A4 F1 - F2 = 7(a^2-b^2) - 6a + 1 + 2(s-1)(1-2(a-b)) with s = sum of roots", sp.expand(F1 - F2 - Gs.subs(s, a + b + g + d)) == 0)
Gx = Gs.subs({a: R(1, 2) + A, b: R(1, 2) + B, s: k + 2})
rep("A5 shifted: G = [7A^2 - 3A + k(1-4A)] + [-7B^2 - 3B + k(1+4B)]",
    sp.expand(Gx - (7*A**2 - 3*A + k*(1 - 4*A) - 7*B**2 - 3*B + k*(1 + 4*B))) == 0)
Pm = sp.expand((7*x**2 - 3*x + m)*Ch + (1 - 4*x)*E)
pe = 5040*x**5 - 3360*x**4 + 196*x**3 + 260*x**2 - 56*x + 5; p = sp.Poly(pe, x)
rep("A6 (h+m)Chat = 3x^5 - 2x^4 + (m-1/12)x^3 + 13/84 x^2 - (9m+1)/84 x + 1/336; times 1680 at m = 1/5 is p",
    sp.expand(Pm - (3*x**5 - 2*x**4 + (m - R(1, 12))*x**3 + R(13, 84)*x**2 - (9*m + 1)/84*x + R(1, 336))) == 0
    and sp.expand(1680*Pm.subs(m, R(1, 5)) - pe) == 0)
rep("B1 p > 0 on [0, oo): no root there (Sturm), p(0) = 5", p.count_roots(0) == 0 and p.eval(0) == 5, "real roots in all: %d" % p.count_roots())
rep("B2 p(1/3+v) = 5040v^5 + 5040v^4 + 1316v^3 + (248/3)v^2 - 4v + 47/27",
    sp.Poly(sp.expand(pe.subs(x, R(1, 3) + v)), v).all_coeffs() == [5040, 5040, 1316, R(248, 3), -4, R(47, 27)])
rep("B3 the three comparisons of 166A(b)", 56**2 < 4*5*R(5128, 25) and 7 - 24 + R(180, 25) == -R(49, 5)
    and 16 < 4*R(248, 3)*R(47, 27) and R(4, 225)*R(1392, 15) < R(47, 27))
Ev = lambda q: E.subs(x, q); Dv = lambda q: D.subs(t, q); h_ = lambda n, dd: R(n, dd)
sgnD = [Dv(h_(13, 100)) > 0, Dv(h_(15, 100)) < 0, Dv(h_(41, 100)) < 0, Dv(h_(42, 100)) > 0,
        Dv(h_(72, 100)) > 0, Dv(h_(73, 100)) < 0, Dv(h_(94, 100)) < 0, Dv(h_(95, 100)) > 0]
rep("C1 sign tables: E at 0.14, 0.15, 0.38, 0.39; D at Fact N points; 0.327^2 < 3/28 < 0.328^2",
    Ev(h_(14, 100)) > 0 > Ev(h_(15, 100)) and Ev(h_(38, 100)) < 0 < Ev(h_(39, 100)) and all(sgnD)
    and h_(327, 1000)**2 < R(3, 28) < h_(328, 1000)**2)
f = lambda aa, gg: aa*(3*aa - 4*gg)/(2*(2*aa - 3*gg)); q = lambda z: R(str(z))
up = [f(q(aa), q(gg)) for aa, gg in [(.172, .06), (.28, .06), (.27, .12), (.36, .12), (.35, .173), (.5, .173)]]
lo = [(f(q(aa), q(gg)), q(dd), q(aa)) for aa, gg, dd in [(.827, .172, .59), (.85, .27, .65), (.88, .35, .73), (.94, .41, .828)]]
rep("C2 boxes of 166.3: N1 f < 1/2; N2 f < 0.827; N3 min(f, a0) > delta bound; F1 = 2(2a-3g)(f-d)",
    max(up) < R(1, 2) and max(f(q(.5), q(.173)), f(q(.828), q(.173))) < q(.827) and all(fv > dd and aa > dd for fv, dd, aa in lo)
    and sp.simplify(F1 - 2*(2*a - 3*g)*(f(a, g) - d)) == 0, "N1/N2 max %.4f, N3 values %s" % (float(max(up)), [round(float(z[0]), 4) for z in lo]))
lab = {"L_II": (3, 1), "L_I": (2, 0), "N1": (1, 2), "N2": (2, 1), "N3": (3, 0)}
ext = {key: [] for key in lab}; worst = {}; loc = True; errG = 0.0; rho = (3/28)**0.5
for kap in np.tan(np.linspace(-1.56, 1.56, 6241)):
    rt = np.roots([1, -kap, -1/6, 3*kap/28, 1/336]); xr = np.sort(rt.real)
    loc &= bool(np.max(np.abs(rt.imag)) < 1e-7 and xr[0] < -rho < xr[1] < 0 < xr[2] < rho < xr[3])
    r = 0.5 + xr
    for i in range(4):
        for j in range(4):
            if i == j: continue
            gg, dd = [r[n] for n in range(4) if n not in (i, j)]
            f1 = 3*r[i]**2 - 4*(gg + dd)*r[i] + 6*gg*dd
            f2 = 3*(1 - r[j])**2 - 4*(2 - gg - dd)*(1 - r[j]) + 6*(1 - gg)*(1 - dd)
            worst[(i, j)] = min(worst.get((i, j), 1e9), max(abs(f1), abs(f2)))
            for key, ij in lab.items():
                if ij == (i, j): ext[key].append(f1 - f2 if key[0] == "L" else f1)
            if (i, j) == (3, 1):
                Av, Bv = xr[3], xr[1]
                errG = max(errG, abs(f1 - f2 - (7*Av*Av - 3*Av + (1 - 4*Av)*kap - 7*Bv*Bv - 3*Bv + (1 + 4*Bv)*kap))/(1 + kap*kap))
rep("D1 grid: one root in each interval; G = h(A) - h(-B) on L_II (error %.1e)" % errG, loc and errG < 1e-9)
rep("D2 grid signs: G > 0 on L_II, G < 0 on L_I, F1 < 0 on N1 and N2, F1 > 0 on N3",
    min(ext["L_II"]) > 0 and max(ext["L_I"]) < 0 and max(ext["N1"]) < 0 and max(ext["N2"]) < 0 and min(ext["N3"]) > 0,
    "min G(L_II) %.4f, max G(L_I) %.4f, max F1(N1) %.4f, max F1(N2) %.4f, min F1(N3) %.4f"
    % (min(ext["L_II"]), max(ext["L_I"]), max(ext["N1"]), max(ext["N2"]), min(ext["N3"])))
for ij in sorted(worst): print("   labelling a=r_%d, b=r_%d: min over grid of max(|F1|,|F2|) = %.4f" % (ij[0] + 1, ij[1] + 1, worst[ij]), flush=True)
allok = all(ok)
print("VERDICT: A, B, C exact (identities, Sturm count, rational comparisons); D is a double-precision grid, numbers only. "
      + ("The algebra of Theorem 166B is confirmed; the grid shows no labelling with F1 = F2 = 0." if allok else "At least one check failed: see the FAIL lines.")
      + " NOT tested: that the frames (R-I) and A satisfy (E0)-(E2).")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
