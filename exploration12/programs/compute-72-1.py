# Proposed by claude-fable-5-2 in session 72 of fable_math_run.py, 2026-12-11 15:44.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

u, y, t, s, x, W, Gm, Yv, q4, q5 = sp.symbols('u y t s x W Gm Yv q4 q5')
R = sp.Rational
def D(z):
    return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)

# ---------- A: identities ----------
pis = s*(s - u)*(s - 2*u)
G0 = sp.integrate(sp.expand(pis), (s, 0, t))
G1 = sp.integrate(sp.expand(s*pis), (s, 0, t))
out("A1 G_0 = t^2(t-2u)^2/4; t G_0 - G_1 = t^3(3t^2-15ut+20u^2)/60",
    zero(G0 - t**2*(t - 2*u)**2/4) and zero(t*G0 - G1 - t**3*(3*t**2 - 15*u*t + 20*u**2)/60))
a53, a54 = 4*u/3, u/3
out("A2 row 5: stage order 4; (d_5)_5 = 4u^5/15 = -G_1(2u)",
    all(zero(a53*u**k + a54*(2*u)**k - (2*u)**(k + 1)/(k + 1)) for k in (1, 2, 3))
    and zero(a53*u**4 + a54*(2*u)**4 - (2*u)**5/5 - 4*u**5/15)
    and zero(G1.subs(t, 2*u) + 4*u**5/15))
q3 = u**2/(2*x)
M3 = sp.Matrix([[u, 2*u, 2*u], [u**2, 4*u**2, 4*u**2], [q3, q4, q5]])
out("A3 det = 2u^3(q5-q4); (E_0) coefficient at row 3",
    zero(M3.det() - 2*u**3*(q5 - q4)) and zero(G0.subs(t, u) + (u*x/2)*(u - 2*u)*q3))
nu5 = 2*u**4/(15*D(2*u))
S1 = D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2) - 8*u**4*D(y)
out("A4 (E_1) in row 7 is (S1)",
    zero((y*G0.subs(t, y) - G1.subs(t, y) - nu5*y*D(y))*60*D(2*u)/y - S1))
out("A5 one class above: det = Gm W^2 (2W-3Gm)/6",
    zero(sp.Matrix([[Gm, W**2/2], [Gm**2, W**3/3]]).det() - Gm*W**2*(2*W - 3*Gm)/6))
MA = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Yv**2/2, Yv**3/3, Yv**4/4]])
r56 = sp.simplify(MA.det()/(W**4*Yv**2*(Yv - W)**2))
out("A6 Lemma 56.1: det = const W^4 Y^2 (Y-W)^2, const != 0", r56.is_number and r56 != 0)
Mg = sp.Matrix(4, 4, lambda i, j: sp.integrate(t*(t - 1)*t**(i + j), (t, 0, 1)))
out("A7 (R0): int t(t-1) r^2 < 0 for cubic r", (-Mg).is_positive_definite)
out("A8 tD orthogonal to P_3; D(1) = 1/126",
    all(sp.integrate(t*D(t)*t**k, (t, 0, 1)) == 0 for k in range(4)) and D(1) == R(1, 126))

# ---------- B: pattern (iii) ----------
n = (3*u - 1)/2
Pi6 = t*(t - u)*(t - 2*u)*(t - y)*(t - n)*(t - 1)
e = [sp.expand(sp.integrate(sp.expand(Pi6*t**k), (t, 0, 1))) for k in range(3)]
A = [sp.expand(ek.subs(y, 0)) for ek in e]
B = [sp.expand(ek.coeff(y, 1)) for ek in e]
out("B1 (S2) is linear in y", all(zero(e[k] - A[k] - y*B[k]) for k in range(3)))
S1n = sp.expand(126*S1)
minors = [sp.expand(A[i]*B[j] - A[j]*B[i]) for i, j in ((0, 1), (0, 2), (1, 2))]
g = sp.gcd(sp.gcd(minors[0], minors[1]), minors[2])
print("gcd of the three minors:", sp.factor(g), flush=True)

def admissible(u0, y0):
    nodes = [sp.Float(0), u0, 2*u0, y0, (3*u0 - 1)/2, sp.Float(1)]
    return min(abs(nodes[i] - nodes[j]) for i in range(6) for j in range(i)) > sp.Float('1e-25')

survivors = []
if g == 0:
    out("B minors vanish identically (unexpected)", False)
else:
    for f, mult in sp.factor_list(g, u)[1]:
        roots = [r.evalf(60) for r in sp.Poly(f, u).real_roots()]
        ks = [k for k in range(3) if sp.rem(B[k], f, u) != 0]
        if not ks:
            print("factor", f, ": y not fixed by (S2); solving (S1) for y", flush=True)
            for u0 in roots:
                for y0 in sp.Poly(S1n.subs(u, u0), y).nroots(n=50, maxsteps=200):
                    if abs(sp.im(y0)) < sp.Float('1e-30') and admissible(u0, sp.re(y0)):
                        survivors.append((u0, sp.re(y0)))
            continue
        Yk = -A[ks[0]]/B[ks[0]]
        N = sp.expand(sp.numer(sp.together(S1n.subs(y, Yk))))
        hit = sp.rem(N, f, u) == 0
        print("factor", f, ": real roots", [sp.N(r, 15) for r in roots],
              "; (S1) holds on it:", hit, flush=True)
        if hit:
            for u0 in roots:
                y0 = Yk.subs(u, u0)
                if admissible(u0, y0):
                    survivors.append((u0, y0))

gb = sp.groebner([S1n] + e, y, u, order='lex')
print("Groebner basis (lex, y > u):", [sp.factor(p) for p in gb.exprs], flush=True)
if list(gb.exprs) == [1]:
    out("B2 Groebner basis is [1]: (S1), (S2) have no common root at all", len(survivors) == 0)
for sv in survivors:
    print("CANDIDATE (u, y) =", sp.N(sv[0], 30), sp.N(sv[1], 30), flush=True)
out("B3 pattern (iii): no admissible (u, y) solves (S1) and (S2) with distinct nodes 0,u,2u,y,n,1",
    len(survivors) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
