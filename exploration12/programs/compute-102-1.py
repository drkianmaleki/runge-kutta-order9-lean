# Proposed by claude-fable-5-2 in session 102 of fable_math_run.py, 2026-12-16 13:12.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
from sympy import Rational as R
mp.mp.dps = 50
t, u, a, y, l0, l1 = sp.symbols('t u a y l0 l1')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def Z(e): return sp.expand(sp.together(sp.sympify(e)).as_numer_denom()[0]) == 0
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
I = lambda f: sp.integrate(sp.expand(f), (t, 0, 1))

# ---------------- Part A: Lemma 102.1, Theorem 102A (exact) ----------------
nu = 2*u**4/(15*D(2*u))
G1 = t**5/5 - 3*u*t**4/4 + 2*u**2*t**3/3
Th = G1 + nu*t*D(t) + (t - 2*u)*(l0 + l1*t)*(t**2 - t**3/(2*u))
dTh = sp.diff(Th, t)
out("A1 (tD)' = 5 D(1-t)", Z(sp.diff(t*D(t), t) - 5*D(1 - t)))
out("A2 Theta'(0) = 5 nu/126 and Theta'(2u) = 5 nu D(1-2u) for every linear lambda",
    Z(dTh.subs(t, 0) - 5*nu/126) and Z(dTh.subs(t, 2*u) - 5*nu*D(1 - 2*u)))
eps = 126*D(1 - 2*u)
zc = 2*u*(2*u - y)/(2*u - y + eps*y)
out("A3 z = 2u(2u-y)/(2u-y+eps y) solves (2u-y)(2u-z) = eps y z",
    Z((2*u - y)*(2*u - zc) - eps*y*zc))

# ---------------- Part B: Lemma 102.2 (exact) ----------------
Hinv = sp.Matrix(5, 5, lambda i, j: R(1, i + j + 1)).inv()
K4 = sp.expand(sum(Hinv[i, j]*t**i*a**j for i in range(5) for j in range(5)))
out("B1 K4(t,0) = 630 D(t) and K4(1,a) = 630 D(1-a)",
    Z(K4.subs(a, 0) - 630*D(t)) and Z(K4.subs(t, 1) - 630*D(1 - a)))
Uh = sp.expand(K4 - 79380*D(1 - a)*D(t))
out("B2 Uhat_a(1) = 0; int Uhat_a = 1 - 126 D(1-a); int Uhat_a t^k = a^k (k=1..4); t(t-a)Uhat_a orthogonal to P_2",
    Z(Uh.subs(t, 1)) and Z(I(Uh) - 1 + 126*D(1 - a))
    and all(Z(I(Uh*t**k) - a**k) for k in range(1, 5))
    and all(Z(I(t*(t - a)*Uh*t**k)) for k in range(3)))

# ---------------- Part C: the univariate eliminant E(u) and the list ----------------
Ua = sp.expand(Uh.subs(a, 2*u))
Q1, r1 = sp.div(sp.Poly(Ua, t), sp.Poly(t - 1, t))
K = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kt, r2 = sp.div(sp.Poly(K, t), sp.Poly(t - 2*u, t))
out("C0 exact divisions: (t-1) | Uhat_2u and (t-2u) | K", r1.is_zero and r2.is_zero)
Q1e, Kte = Q1.as_expr(), Kt.as_expr()
E = sp.Poly(sp.expand(sp.resultant(Q1e, Kte, t)), u)
found = 0
if E.is_zero:
    out("C1 E(u) is not identically zero", False)
else:
    out("C1 E(u) is not identically zero", True)
    fl = sp.factor_list(E.as_expr())[1]
    print("  E(u): degree", E.degree(), "; factor degrees",
          [(sp.Poly(f, u).degree(), m) for f, m in fl], flush=True)
    roots = []
    for f, m in fl:
        for r in sp.real_roots(sp.Poly(f, u)):
            roots.append(r.evalf(45))
    print("  real roots of E:", [sp.N(r, 15) for r in roots], flush=True)
    for u0 in roots:
        if abs(u0) < 1e-30 or abs(D(2*u0)) < 1e-30:
            print("  u = %s: excluded (u = 0 or D(2u) = 0)" % sp.N(u0, 15), flush=True)
            continue
        q = sp.Poly(Q1e.subs(u, u0), t)
        rts = q.nroots(n=45, maxsteps=2000)
        if q.degree() < 3 or any(abs(sp.im(r)) > 1e-30 for r in rts):
            print("  u = %s: Q1 has degree < 3 or non-real roots; not admissible" % sp.N(u0, 15), flush=True)
            continue
        rts = [sp.re(r) for r in rts]
        kv = [abs(Kte.subs({u: u0, t: r})) for r in rts]
        i2 = min(range(3), key=lambda i: kv[i])
        if kv[i2] > 1e-25:
            print("  u = %s: no root of Q1 with K~ = 0 (|K~| = %s)" % (sp.N(u0, 15), sp.N(kv[i2], 6)), flush=True)
            continue
        nodes = [mp.mpf(0), 2*mp.mpf(str(u0)), mp.mpf(str(rts[i2]))] + \
                [mp.mpf(str(rts[i])) for i in range(3) if i != i2] + [mp.mpf(1)]
        gap = min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i))
        if gap < mp.mpf(10)**(-15):
            print("  u = %s: coincident nodes; not admissible" % sp.N(u0, 15), flush=True)
            continue
        V = mp.matrix(6, 6); rh = mp.matrix(6, 1)
        for k in range(6):
            rh[k] = mp.mpf(1)/(k + 1)
            for j in range(6):
                V[k, j] = nodes[j]**k
        w = mp.lu_solve(V, rh)
        ex = max(abs(sum(w[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1)) for k in (6, 7, 8))
        e0 = 126*D(1 - 2*u0)
        adm = ex < mp.mpf(10)**(-30) and all(abs(w[j]) > mp.mpf(10)**(-20) for j in range(1, 6))
        print("  u = %s: v_2 = %s, {v_3, w} = {%s, %s}, eps = %s, weights %s, degree-8 defect %s: %s"
              % (sp.N(u0, 15), mp.nstr(nodes[2], 15), mp.nstr(nodes[3], 15), mp.nstr(nodes[4], 15),
                 sp.N(e0, 12), [mp.nstr(w[j], 10) for j in range(6)], mp.nstr(ex, 3),
                 ("ADMISSIBLE" + (" (b_1 = 0)" if abs(w[0]) < mp.mpf(10)**(-20) else " (b_1 != 0)")) if adm
                 else "not admissible"), flush=True)
        found += 1 if adm else 0
    print("LIST (Part C; exact eliminant and root isolation, 45-digit nodes): %d admissible weighted node "
          "set(s) for (6-S) with w_2 <= 8. A list, not a decision; compare with DA Part C." % found, flush=True)
print("VERDICT: Parts A, B exact (102.1, 102A's closed form, 102.2). Part C decides nothing: "
      "%d node set(s) to carry to rows 8-12." % found, flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
