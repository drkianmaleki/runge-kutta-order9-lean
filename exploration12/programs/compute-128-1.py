# Proposed by claude-fable-5-2 in session 128 of fable_math_run.py, 2026-12-17 05:49.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, s, lam, a = sp.symbols('t u y s lam a')
R = sp.Rational
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = t*(t - u)*(t - 2*u)
Z0 = sp.expand(sp.integrate(pi.subs(t, s), (s, 0, t)))
J3 = sp.expand(sp.integrate(Z0.subs(t, s), (s, 0, t)))
Kfull = sp.expand(8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2))
Kq, Kr = sp.div(sp.Poly(Kfull, t), sp.Poly(t - 2*u, t))
Kt = Kq.as_expr()
Om = J3 - 2*u**4/(15*D(2*u))*t*D(t)
T = Kt + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A1 Omega(2u) = 0; Omega = -t(t-2u)K~/(60 D(2u)); J_3(2u) = 4u^5/15",
    Kr.is_zero and sp.cancel(sp.together(Om.subs(t, 2*u))) == 0
    and sp.cancel(sp.together(Om + t*(t - 2*u)*Kt/(60*D(2*u)))) == 0
    and sp.expand(J3.subs(t, 2*u) - 4*u**5/15) == 0)
I4 = sp.expand(sp.integrate(((s - lam)*pi.subs(t, s)), (s, 0, t)))
out("A2 interpretation of A((c-lam)v3) = (t-lam)Z_0 - J_3; pinned form t(t-2u)T_lam/(60 D(2u))",
    sp.expand(I4 - ((t - lam)*Z0 - J3)) == 0
    and sp.cancel(sp.together((t - lam)*Z0 - Om - t*(t - 2*u)*T/(60*D(2*u)))) == 0
    and sp.expand(T.subs(t, lam) - Kt.subs(t, lam)) == 0)
out("A3 X(v3) has interpretation 0",
    sp.expand(sp.integrate((Z0 + t*pi).subs(t, s), (s, 0, t)) - t*Z0) == 0)
b9, b10, b11, b12, w, c9, c10 = sp.symbols('b9 b10 b11 b12 w c9 c10')
a109, a119, a129, a1110, a1210 = sp.symbols('a109 a119 a129 a1110 a1210')
h9, h10 = 1 - c9, 1 - c10
s10 = sp.solve([b11*a1110 + b12*a1210 - b10*h10,
                b11*w*a1110 + b12*a1210 - b10*(1 - c10**2)/2], [a1110, a1210], dict=True)[0]
lamc = sp.simplify((b11*w**2*s10[a1110] + b12*s10[a1210] - b10*(1 - c10**3)/3)/s10[a1110])
out("A4 column 10: a_{11,10} = b_10 h_10^2/(2 b_11 (1-w)); lambda = b_11(1-w)(1+2c_10-3w)/3",
    sp.simplify(s10[a1110] - b10*h10**2/(2*b11*(1 - w))) == 0
    and sp.simplify(lamc - b11*(1 - w)*(1 + 2*c10 - 3*w)/3) == 0)
s9 = sp.solve([b10*a109 + b11*a119 + b12*a129 - b9*h9,
               b10*c10*a109 + b11*w*a119 + b12*a129 - b9*(1 - c9**2)/2,
               b10*c10**2*a109 + b11*w**2*a119 + b12*a129 - b9*(1 - c9**3)/3 - lamc*a119],
              [a109, a119, a129], dict=True)[0]
out("A5 column 9: a_{11,9} = b_9 h_9^2 (3h_10 - 2h_9)/(2 b_11 (1-w) h_10)",
    sp.simplify(s9[a119] - b9*h9**2*(3*h10 - 2*h9)/(2*b11*(1 - w)*h10)) == 0)
out("A6 Delta_3(11) = b_11 (1-w)^2 (2+w)/3",
    sp.simplify(b11*(1 - w) - b11*(1 - w**3)/3 - b11*(1 - w)**2*(2 + w)/3) == 0)
# ---- Part B: right-Radau certificate (b_1 = 0)
q = lambda z: sp.expand(D(1 - z))
dd = sp.cancel((q(y) - q(a))/(y - a))
resB = sp.resultant(sp.expand(dd), sp.expand(Kt.subs({u: a/2, t: y})), y)
gB = sp.gcd(sp.Poly(sp.numer(sp.together(resB)), a), sp.Poly(sp.expand(126*q(a)), a))
out("B1 (exact) no two distinct right-Radau nodes 2u, y satisfy K~(u,y) = 0", gB.degree() == 0)
# ---- Part C: T_y(n) and (R9) at the real common points of G and K~
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2
     - 35*y + 5)
quart = 2016*u**4 - 2240*u**3 + 840*u**2 - 120*u + 5
res = sp.resultant(G, Kt.subs(t, y), y)
fl = sp.factor_list(res)[1]
print("   Res_y(G, K~): factor degrees", [(sp.degree(fc, u), m) for fc, m in fl], flush=True)
mp.mp.dps = 60
Gp = sp.Poly(G, y); Ktf = sp.lambdify((u, t), Kt, 'mpmath'); Df = sp.lambdify(t, D(t), 'mpmath')
pts, minT, minR, exact8, us = 0, None, None, True, []
for fc, m in fl:
    if sp.degree(fc, u) < 1 or sp.rem(quart, fc, u) == 0: continue
    for r in sp.Poly(fc, u).real_roots():
        ur = mp.mpf(str(sp.N(r, 70)))
        ys = mp.polyroots([mp.mpf(str(sp.N(cf.subs(u, r), 70))) for cf in Gp.all_coeffs()],
                          maxsteps=500, extraprec=300)
        if any(abs(mp.im(z)) > mp.mpf(10)**(-40) for z in ys): continue
        ys = [mp.re(z) for z in ys]
        for i, yy in enumerate(ys):
            if abs(Ktf(ur, yy)) > mp.mpf(10)**(-30): continue
            pts += 1; us.append(ur)
            n1, n2 = [ys[j] for j in range(3) if j != i]
            nodes = [mp.mpf(0), 2*ur, yy, n1, n2, mp.mpf(1)]
            V = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
            for k in range(6):
                rhs[k] = mp.mpf(1)/(k + 1)
                for j in range(6): V[k, j] = nodes[j]**k
            wt = mp.lu_solve(V, rhs)
            for k in (6, 7, 8):
                if abs(sum(wt[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1)) > mp.mpf(10)**(-40):
                    exact8 = False
            Ty = lambda z: Ktf(ur, z) + 15*Df(2*ur)*z*(z - 2*ur)*(z - yy)
            g = lambda z: z*(z - 2*ur)*Ty(z)
            for n in (n1, n2):
                print("   u = %s, y = %s, n = %s : T_y(n) = %s" % (mp.nstr(ur, 12), mp.nstr(yy, 12),
                      mp.nstr(n, 12), mp.nstr(Ty(n), 8)), flush=True)
                minT = abs(Ty(n)) if minT is None else min(minT, abs(Ty(n)))
            for (i9, i10) in ((3, 4), (4, 3)):
                x9, x10 = nodes[i9], nodes[i10]; k9, k10 = 1 - x9, 1 - x10
                t1 = wt[i9]*k9**2*(3*k10 - 2*k9)*g(x9); t2 = wt[i10]*k10**3*g(x10)
                print("   (R9) c_9 = %s, c_10 = %s : terms %s, %s, sum %s" % (mp.nstr(x9, 8),
                      mp.nstr(x10, 8), mp.nstr(t1, 6), mp.nstr(t2, 6), mp.nstr(t1 + t2, 6)), flush=True)
                minR = abs(t1 + t2) if minR is None else min(minR, abs(t1 + t2))
known = all(any(abs(v - mp.mpf(k)) < mp.mpf(10)**(-10) for v in us)
            for k in ('0.232705638291241', '0.441617116131536'))
out("C1 (60 digits) both known node sets appear; each is a six-node rule exact to degree 8",
    known and exact8)
out("C2 (60 digits) T_y(n) != 0 at every other twin (expected +0.0019256, -0.0052105; "
    "-0.0025515, -0.0063191)", pts >= 2 and minT is not None and minT > mp.mpf(10)**(-6))
out("C3 (60 digits) (R9) fails in both orders at every point (expected sums about 1.47e-5, "
    "-4.92e-5, -1.16e-5, 9.61e-5)", minR is not None and minR > mp.mpf(10)**(-8))
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W1) with 12 not in T): Part A exact "
      "(identities of 128.3 and of the columns in 128B); Part B exact (ending (E) with b_1 = 0); "
      "Part C exact elimination, then 60-digit numbers (ending (E) and test (R9) with b_1 != 0). "
      "ALL PASS confirms the endings of 128A and of patterns (Pb), (Pc), (Pd) of 128B; it does "
      "not test the lemmas, and patterns (P3), (P4a), (P4e) are NOT decided by this script.",
      flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
