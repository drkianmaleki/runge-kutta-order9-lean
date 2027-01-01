# Proposed by claude-fable-5-2 in session 79 of fable_math_run.py, 2026-12-11 17:16.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve, sqrt as msqrt

mp.dps = 40
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# ---------- A: Proposition 79.1 ----------
res = sp.resultant(D, sp.expand(D.subs(t, 2*t - 1)), t)
print("Res(D(t), D(2t-1)) =", res, flush=True)
out("A1 Res(D(t), D(2t-1)) != 0 (no root xi of D with 2 xi - 1 a root)", res != 0)
a = sp.symbols('a0:4')
p = t**4 + a[3]*t**3 + a[2]*t**2 + a[1]*t + a[0]
eqs = [sp.integrate(sp.expand((t - 1)*p*t**k), (t, 0, 1)) for k in range(4)]
sol = sp.solve(eqs, list(a), dict=True)
out("A2 the monic quartic p with (t-1)p orthogonal to P_3 is unique and equals D(1-t)",
    len(sol) == 1 and sp.expand(p.subs(sol[0]) - D.subs(t, 1 - t)) == 0)
xis = [r.evalf(30) for r in sp.real_roots(sp.Poly(126*D, t))]
out("A3 D has four real roots", len(xis) == 4)
vals = []
for xi in xis:
    v = D.subs(t, 2*xi - 1).evalf(20)
    vals.append(v)
    print("  xi =", xi, "  2xi-1 =", (2*xi - 1).evalf(12), "  D(2xi-1) =", v, flush=True)
out("A4 |D(2 xi - 1)| > 1e-4 at every root xi", all(abs(v) > 1e-4 for v in vals))

# ---------- B: Proposition 79.2, node sets of (Xak4) with b_1 != 0 ----------
g = t*(t - 1)*(t - u)*(t - 2*u)
m = [sp.expand(sp.integrate(sp.expand(g*t**j), (t, 0, 1))) for j in range(5)]
H = sp.Matrix([[m[2], m[1], m[0]], [m[3], m[2], m[1]], [m[4], m[3], m[2]]])
detH = sp.factor(sp.expand(H.det()))
print("determinant in u:", detH, flush=True)
num = sp.expand(sp.numer(sp.together(detH)))
nonzero = (num != 0)
out("B1 the determinant is not identically zero", nonzero)
sets = 0
resid_ok = True
if nonzero:
    pol = sp.Poly(num, u)
    print("  degree in u:", pol.degree(), flush=True)
    sq = sp.Poly(sp.sqf_part(num), u)
    roots = [r.evalf(40) for r in sp.real_roots(sq)]
    print("  real roots u:", [sp.N(r, 15) for r in roots], flush=True)
    print("  for comparison, AX (session 46): 0.298178850128, 0.809039266804",
          flush=True)
    for u0s in roots:
        u0 = mpf(str(u0s))
        if abs(u0) < mpf(10)**(-30):
            print("  u = 0: excluded (c_3 = 0)", flush=True)
            continue
        mm = [mpf(str(sp.N(mj.subs(u, u0s), 40))) for mj in m]
        d2 = mm[0]*mm[2] - mm[1]**2
        if abs(d2) < mpf(10)**(-25):
            print("  u =", mp.nstr(u0, 15),
                  ": 2x2 minor vanishes, e1, e2 not unique: INSPECT", flush=True)
            resid_ok = False
            continue
        e1 = (mm[0]*mm[3] - mm[1]*mm[2])/d2
        e2 = (mm[1]*mm[3] - mm[2]**2)/d2
        r3 = mm[4] - e1*mm[3] + e2*mm[2]
        disc = e1**2 - 4*e2
        print("  u =", mp.nstr(u0, 15), " e1 =", mp.nstr(e1, 15), " e2 =",
              mp.nstr(e2, 15), " third equation:", mp.nstr(r3, 3),
              " disc =", mp.nstr(disc, 6), flush=True)
        if abs(r3) > mpf(10)**(-25):
            resid_ok = False
        if disc < 0:
            print("    N, n_4 complex: not admissible", flush=True)
            continue
        N1 = (e1 + msqrt(disc))/2
        N2 = (e1 - msqrt(disc))/2
        nodes = [mpf(0), u0, 2*u0, N1, N2, mpf(1)]
        dmin = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
        if dmin < mpf(10)**(-20):
            print("    two nodes coincide: not admissible; nodes:",
                  [mp.nstr(nn, 12) for nn in nodes], flush=True)
            continue
        V = matrix(6, 6)
        rhs = matrix(6, 1)
        for k in range(6):
            rhs[k] = mpf(1)/(k + 1)
            for i in range(6):
                V[k, i] = nodes[i]**k
        w = lu_solve(V, rhs)
        rmax = max(abs(sum(w[i]*nodes[i]**k for i in range(6)) - mpf(1)/(k + 1))
                   for k in range(6, 9))
        if rmax > mpf(10)**(-25):
            resid_ok = False
        sets += 1
        print("    NODE SET", sets, ": nodes 0, u, 2u, N, n_4, 1 =",
              [mp.nstr(nn, 15) for nn in nodes], flush=True)
        print("      weights =", [mp.nstr(w[i], 12) for i in range(6)],
              "; degree 6..8 residual:", mp.nstr(rmax, 3), flush=True)
        print("      (either of the last two interior nodes may be c_6)",
              flush=True)
    out("B2 every listed root satisfies the third equation and every node set "
        "is exact to degree 8", resid_ok)
print("number of real admissible node sets for (Xak4), b_1 != 0:", sets, flush=True)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
