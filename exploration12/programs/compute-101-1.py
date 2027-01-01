# Proposed by claude-fable-5-2 in session 101 of fable_math_run.py, 2026-12-16 13:05.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 60
t, u, v, s, y, c, Y = sp.symbols('t u v s y c Y')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.simplify(sp.together(sp.sympify(e))) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def pi_(z): return z*(z - u)*(z - 2*u)
def P(z): return z**2 - z**3/(2*u)
nu = 2*u**4/(15*D(2*u))

# ---------------- Part A: algebra of 101.1 and 101A (exact) ----------------
cols = [(u, u**2/2), (2*u, -2*u**2), (2*u, sp.Integer(0))]      # (c_j, Y_j), j = 3, 4, 5
def rowres(a, ci, Yi):
    S = lambda f: sum(sp.sympify(aj)*f(cj, Yj) for aj, (cj, Yj) in zip(a, cols))
    return [S(lambda cj, Yj: cj) - ci**2/2 + Yi,
            S(lambda cj, Yj: cj**2) - ci**3/3 + 2*u*Yi/3,
            S(lambda cj, Yj: cj**3) - ci**4/4 + (u**2 - u*ci/2)*Yi,
            S(lambda cj, Yj: Yj) - (u - ci)*Yi,
            S(lambda cj, Yj: cj*Yj + 5*cj**4/(2*u)) - ci**5/(2*u) - (ci**2 - 2*u**2)*Yi]
rows = {3: ([0, 0, 0], u, u**2/2),
        4: ([4*u, 0, 0], 2*u, -2*u**2),
        5: ([4*u/3, u/3, 0], 2*u, sp.Integer(0)),
        6: ([y**2*(y - u)/(3*u**2), y**2*(y - u)*(7*u - 3*y)/(12*u**3),
             y**2*(y - u)*(y - 2*u)/(4*u**3)], y, P(y))}
out("A1 rows 3,4,5,6 satisfy (R1),(R2),(R3),(RQ),(L5) with w = c^2 - 2u^2",
    all(Z(e) for k in rows for e in rowres(*rows[k])))

zeta = (u/2)*(c - 2*u)*(Y - P(c))
Psi = c*Y + 5*c**4/(2*u) - 2*u*Y - 8*c**3 + 6*u*c**2
rhs = (c**5/(2*u) + (c**2 - 2*u**2)*Y) - 2*u*(u - c)*Y \
      - 8*(c**4/4 - (u**2 - u*c/2)*Y) + 6*u*(c**3/3 - 2*u*Y/3)
e0 = (c**4/4 - (u**2 - u*c/2)*Y) - 3*u*(c**3/3 - 2*u*Y/3) + 2*u**2*(c**2/2 - Y) - zeta
out("A2 (E_0) from (R1)-(R3); (L5)-2u(RQ)-8(R3)+6u(R2) is (E2) times 2/u",
    Z(e0) and Z(Psi - (2/u)*(zeta + c*pi_(c))) and Z(rhs - (2/u)*c*zeta))

K = sp.expand(8*u**4*D(v) - D(2*u)*v**2*(3*v**2 - 15*u*v + 20*u**2))
Kq, Kr = sp.div(sp.Poly(K, v), sp.Poly(v - 2*u, v))
Kt = sp.expand(Kq.as_expr())
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
H = G1 + nu*t*D(t)
out("A3 K = (v-2u) K~; H - t^3 (t-2u)^2/4 = t K(u,t)/(60 D(2u)); H(2u) = 0; G1' = t pi",
    Kr.is_zero and Z(H - t**3*(t - 2*u)**2/4 - t*K.subs(v, t)/(60*D(2*u)))
    and Z(H.subs(t, 2*u)) and Z(sp.diff(G1, t) - t*pi_(t)))
lam_u = 7*u**2/30 + 2*nu*D(u)/u**2
out("A4 Theta(u) = 0 with lambda(u) = 7u^2/30 + 2 nu D(u)/u^2",
    Z(H.subs(t, u) + (u - 2*u)*lam_u*P(u)))

# ---------------- Part B: b_1 = 0, w_2 <= 8 (decision) ----------------
Dp = sp.Poly(126*D(s), s)
rts = Dp.nroots(n=55)
realD = all(abs(sp.im(r)) < 1e-45 for r in rts)
rts = [sp.re(r) for r in rts]
vals = []
for i, a in enumerate(rts):
    for j, b_ in enumerate(rts):
        if i != j:
            val = abs(Kt.subs({u: (1 - a)/2, v: 1 - b_}).evalf(50))
            vals.append(val)
            print("  pair (xi_%d, xi_%d): |K~| = %s" % (i + 1, j + 1, sp.N(val, 12)), flush=True)
mB = min(vals)
Rs = sp.resultant(sp.expand(Kt.subs({u: (1 - s)/2, v: 1 - t})), sp.expand(126*D(t)), t)
gB = sp.gcd(sp.Poly(Rs, s), Dp)
print("  exact: degree of gcd(Res_t(K~, D(t)), D(s)) =", gB.degree(), flush=True)
print("  smallest |K~| over the 12 pairs (50 digits):", sp.N(mB, 15), flush=True)
out("B  no pair of distinct right-Radau nodes (2u, v_2) satisfies K~ = 0", realD and mB > 1e-20)
print("  B exact certificate (gcd of degree 0):", "yes" if gB.degree() == 0 else
      "no: gcd nontrivial, rely on the 50-digit values above", flush=True)

# ---------------- Part C: b_1 != 0, w_2 <= 8 (list) ----------------
M = t*(t - 1)*(t - 2*u)*(t - v)
I = [sp.integrate(sp.expand(M*t**k), (t, 0, 1)) for k in range(5)]
F = sp.expand(sp.Matrix([[I[k + 2], -I[k + 1], I[k]] for k in range(3)]).det())
res = sp.Poly(sp.resultant(F, Kt, v), u)
found = []
if res.is_zero:
    out("C0 F and K~ have no common component", False)
else:
    out("C0 F and K~ have no common component (finitely many (u, v_2))", True)
    sq = res.sqf_part()
    print("  eliminant in u: degree", sq.degree(), "; factor degrees",
          [f.degree() for f, _ in sq.factor_list()[1]], flush=True)
    ur = [sp.re(r) for r in sq.nroots(n=50, maxsteps=2000) if abs(sp.im(r)) < 1e-35]
    for u0 in ur:
        if abs(u0) < 1e-25 or abs(D(2*u0)) < 1e-25:
            continue
        for v0 in sp.Poly(Kt.subs(u, u0), v).nroots(n=50, maxsteps=2000):
            if abs(sp.im(v0)) > 1e-30:
                continue
            v0 = sp.re(v0)
            if abs(F.subs({u: u0, v: v0})) > 1e-25:
                continue
            Iv = [mp.mpf(str(sp.N(Ik.subs({u: u0, v: v0}), 50))) for Ik in I]
            d = Iv[0]*Iv[2] - Iv[1]**2
            if abs(d) < mp.mpf(10)**(-30):
                print("  u = %s, v_2 = %s: degenerate 2x2 system, treat by hand"
                      % (sp.N(u0, 15), sp.N(v0, 15)), flush=True)
                continue
            s1 = (Iv[0]*Iv[3] - Iv[1]*Iv[2])/d
            s2 = (Iv[1]*Iv[3] - Iv[2]**2)/d
            disc = s1**2 - 4*s2
            if disc <= 0:
                print("  u = %s, v_2 = %s: v_3, w not real and distinct"
                      % (sp.N(u0, 15), sp.N(v0, 15)), flush=True)
                continue
            n1 = (s1 - mp.sqrt(disc))/2; n2 = (s1 + mp.sqrt(disc))/2
            nodes = [mp.mpf(0), 2*mp.mpf(str(u0)), mp.mpf(str(v0)), n1, n2, mp.mpf(1)]
            gap = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
            V = mp.matrix(6, 6); rh = mp.matrix(6, 1)
            for k in range(6):
                rh[k] = mp.mpf(1)/(k + 1)
                for j in range(6):
                    V[k, j] = nodes[j]**k
            w = mp.lu_solve(V, rh) if gap > mp.mpf(10)**(-12) else None
            adm = w is not None
            if adm:
                ex = max(abs(sum(w[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1))
                         for k in (6, 7, 8))
                adm = ex < mp.mpf(10)**(-30) and all(abs(w[j]) > mp.mpf(10)**(-20) for j in range(1, 6))
            print("  u = %s, v_2 = %s, {v_3, w} = {%s, %s}: %s"
                  % (mp.nstr(nodes[1]/2, 15), mp.nstr(nodes[2], 15), mp.nstr(n1, 15), mp.nstr(n2, 15),
                     "ADMISSIBLE, weights " + str([mp.nstr(w[j], 10) for j in range(6)]) if adm
                     else "not admissible (coincident nodes, a zero weight, or not degree 8)"), flush=True)
            if adm:
                found.append(nodes)
    print("LIST (Part C, 50-digit numbers from an exact eliminant): %d admissible weighted node set(s) "
          "0, 2u, v_2, v_3, w, 1 for (6-S) with w_2 <= 8 and b_1 != 0. This is a list, not a decision."
          % len(found), flush=True)

print("VERDICT: Part A exact (algebra of 101.1, 101A). Part B decides (6-S), w_2 <= 8, b_1 = 0: "
      + ("EMPTY" if (realD and mB > 1e-20) else "A PAIR SURVIVES")
      + " (gcd exact, values at 50 digits). Part C lists node sets and decides nothing.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
