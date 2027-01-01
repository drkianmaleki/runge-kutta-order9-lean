# Proposed by claude-fable-5-2 in session 131 of fable_math_run.py, 2026-12-17 06:25.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
mp.mp.dps = 70
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, u, y, v, z, c = sp.symbols('t u y v z c')
R = sp.Rational
D = lambda x: x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
def G(U, Y):
    return (4704*U**3*Y**3 - 7056*U**3*Y**2 + 3024*U**3*Y - 336*U**3 - 3528*U**2*Y**3
            + 5432*U**2*Y**2 - 2408*U**2*Y + 280*U**2 + 756*U*Y**3 - 1204*U*Y**2
            + 560*U*Y - 70*U - 42*Y**3 + 70*Y**2 - 35*Y + 5)
K = sp.expand(8*u**4*D(v) - D(2*u)*v**2*(3*v**2 - 15*u*v + 20*u**2))
Kt, rem = sp.div(sp.Poly(K, v), sp.Poly(v - 2*u, v))
out("A1 (v - 2u) divides K(u,v)", rem.is_zero)
Kt = Kt.as_expr()
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
Tz = Kt.subs(v, t) + 15*D(2*u)*t*(t - 2*u)*(t - z)
Om60 = 60*D(2*u)*J3 - 8*u**4*t*D(t)          # 60 D(2u) Omega
out("A2 60D(2u)Omega = -tK(u,t), Omega(2u) = 0, 60D(2u)((t-z)Z_0 - Omega) = t(t-2u)T_z(t)",
    sp.expand(Om60 + t*K.subs(v, t)) == 0 and sp.expand(Om60.subs(t, 2*u)) == 0
    and sp.expand(60*D(2*u)*(t - z)*Z0 - Om60 - t*(t - 2*u)*Tz) == 0)
out("A3 int_c^1 (t-z)(t-1) dt = -(1-c)^2 (1+2c-3z)/6",
    sp.expand(sp.integrate((t - z)*(t - 1), (t, c, 1)) + (1 - c)**2*(1 + 2*c - 3*z)/6) == 0)
q = sp.expand(D(1 - t))
r1 = sp.resultant(sp.Poly(126*D(t), t), sp.Poly(sp.expand(126*D(R(3, 2)*t)), t))
r2 = sp.resultant(sp.Poly(126*q, t), sp.Poly(sp.expand(126*q.subs(t, R(3, 2)*t)), t))
out("A4 Res(D(t), D(3t/2)) != 0 and Res(q(t), q(3t/2)) != 0 (no 3:2 ratios; exact)", r1 != 0 and r2 != 0)
sext = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
g_r2 = sp.gcd(sp.Poly(sext, u), sp.Poly(sp.expand(8*G(u, (3*u - 1)/2)), u))
out("A5 (r2): G(u,u) = CD's sextic and gcd(G(u,u), G(u,(3u-1)/2)) = 1 (exact)",
    sp.expand(G(u, u) - sext) == 0 and g_r2.degree() == 0)
# ---- Part B: residual (r1), b_1 != 0.  y = c_9, zeta = (1+2y)/3, c_8 = third root of G(u,.)
zeta = (1 + 2*y)/3
PG = sp.Poly(G(u, y), y)
g3, g2 = PG.coeff_monomial(y**3), PG.coeff_monomial(y**2)
c8 = sp.cancel(-g2/g3 - y - zeta)
E1 = sp.expand(G(u, y))
E2 = sp.expand(27*G(u, zeta))
E3 = sp.numer(sp.together(Tz.subs({t: c8, z: zeta}, simultaneous=True)))
E4 = sp.numer(sp.together(sp.integrate(
    sp.expand(((t - zeta)*Z0 - J3)*(t - y)*(t - zeta)*(t - 1)), (t, 0, 1))))
R12 = sp.Poly(sp.resultant(E1, E2, y), u)
R13 = sp.Poly(sp.resultant(E1, sp.expand(E3), y), u)
R14 = sp.Poly(sp.resultant(E1, sp.expand(E4), y), u)
print("   deg R12, R13, R14 =", R12.degree(), R13.degree(), R14.degree(), flush=True)
out("B1 R12 = Res_y(G(u,y), G(u,(1+2y)/3)) is not identically zero", not R12.is_zero)
gg = sp.gcd(sp.gcd(R12, R13), R14)
print("   exact gcd(R12, R13, R14) =", sp.factor(gg.as_expr()), flush=True)
Gc = [sp.lambdify(u, PG.coeff_monomial(y**k), 'mpmath') for k in (3, 2, 1, 0)]
Ktf = sp.lambdify((u, v), Kt, 'mpmath')
E4f = sp.lambdify((u, y), E4, 'mpmath')
Dm = lambda x: x**4 - mp.mpf(20)/9*x**3 + mp.mpf(5)/3*x**2 - mp.mpf(10)/21*x + mp.mpf(5)/126
surv, cand, tol = 0, 0, mp.mpf(10)**(-25)
roots_u = sorted(set(sp.Poly(R12.as_expr(), u).real_roots()), key=lambda r: sp.N(r, 30)) if not R12.is_zero else []
for ru in roots_u:
    u0 = mp.mpf(str(sp.N(ru, 65)))
    try:
        ys = mp.polyroots([f(u0) for f in Gc], maxsteps=500, extraprec=400)
    except Exception as e:
        print("   u =", mp.nstr(u0, 15), "cubic not solved:", e, flush=True)
        continue
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            y0, z0, c80 = ys[i], ys[j], ys[3 - i - j]
            if abs(z0 - (1 + 2*y0)/3) > mp.mpf(10)**(-30):
                continue
            pts = [y0, z0, c80]
            real = all(abs(mp.im(p)) < mp.mpf(10)**(-30) for p in pts)
            pts = [mp.re(p) for p in pts]
            nodes = pts + [mp.mpf(0), mp.mpf(1), 2*u0]
            dist = min(abs(a - b) for k1, a in enumerate(nodes) for b in nodes[k1 + 1:])
            adm = real and dist > mp.mpf(10)**(-20) and abs(Dm(2*u0)) > mp.mpf(10)**(-20)
            if not adm:
                print("   u =", mp.nstr(u0, 15), "link holds but not admissible (complex, repeated node, "
                      "node at 0, 1 or 2u, or D(2u) = 0)", flush=True)
                continue
            cand += 1
            y0, z0, c80 = pts
            T = Ktf(u0, c80) + 15*Dm(2*u0)*c80*(c80 - 2*u0)*(c80 - z0)
            M = E4f(u0, y0)
            print("   candidate u =", mp.nstr(u0, 20), " c_9 =", mp.nstr(y0, 15), " zeta =", mp.nstr(z0, 15),
                  " c_8 =", mp.nstr(c80, 15), " T_zeta(c_8) =", mp.nstr(T, 8), " (TM1) =", mp.nstr(M, 8), flush=True)
            if abs(T) < tol and abs(M) < tol:
                surv += 1
print("   admissible points of the link 3 zeta = 1 + 2 c_9 on twins:", cand, " survivors:", surv, flush=True)
out("B2 (r1), b_1 != 0: no admissible point has T_zeta(c_8) = 0 and (TM1) = 0", surv == 0)
print("VERDICT (row M = 1, m = 1, z >= 2, sub-leaf (W2), generic, zeta != x): A1-A5 exact; B1 and the "
      "gcd exact; B2 = exact root isolation of R12, then 60-digit values of T_zeta(c_8) and (TM1). "
      "ALL PASS: (r2) empty exactly (A4, A5), (r1) empty (b_1 = 0 exact by A4; b_1 != 0 on numbers unless "
      "the list is empty). A survivor in B2 is a CANDIDATE for (r1), not a method: follow item 10. "
      "Not tested: Lemmas 131.1, 131.2 and the pattern list of 131B.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
