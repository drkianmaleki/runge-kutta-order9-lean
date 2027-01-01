# Proposed by claude-fable-5-2 in session 169 of fable_math_run.py, 2026-12-28 00:46.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, w, p, q, s, W, Y, X = sp.symbols('t w p q s W Y X')
D = lambda x: x**4 - R(20, 9)*x**3 + R(5, 3)*x**2 - R(10, 21)*x + R(5, 126)
Dt = lambda x: D(1 - x)
S = 294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1
y = (1 + w)/2
# A: column u_2 (Lemma 169.1); W = 1-w, Y = 1-y, X = 1-q
I = lambda Z: sp.integrate(sp.expand(-s*(Y - s)*(W - s)), (s, 0, Z))
xi10, xi3 = Y**2/2, W**2*(3*Y - 2*W)/(2*Y)
den = (W - X)/(W - Y)*I(Y)/xi10 + (X - Y)/(W - Y)*I(W)/xi3
Bp = 3*X*(W - Y) - W*(4*W - 5*Y)
xi2 = X**2*(3*Y - 2*W)*(6*Y*W - 4*(Y + W)*X + 3*X**2)/(2*Y*Bp)
rep("A1 (L5g): xi_2 * [interpolated bracket] = I_q(k)", sp.cancel(xi2*den - I(X)) == 0)
h = lambda e: sp.cancel(e.subs(Y, W/2))
rep("A2 at Y = W/2: xi_10, xi_3, xi_2 = W^2/8, -W^2/2, X^2 (W-X)/W",
    h(xi10 - W**2/8) == 0 and h(xi3 + W**2/2) == 0 and sp.cancel(h(xi2) - X**2*(W - X)/W) == 0)
rep("A3 at Y = W/2 a T-column between u_2 and u_3 has node w (B' = 0 gives X = W)",
    sp.solve(h(Bp), X) == [W])
f = [h(-W/xi3), h(-Y/xi10), h(-X/xi2)]
rep("A4 Q(w):Q(y):Q(q) = D(w) : -2 D(y) : -W^2 D(q)/(2 X (W-X))",
    sp.cancel(f[1]/f[0] + 2) == 0 and sp.cancel(f[2]/f[0] + W**2/(2*X*(W - X))) == 0)
# B: the twin condition and the quadratic for (p, q)
PS = sp.Poly(S, w)
cst = sp.cancel(sp.expand(D(w)*Dt(y) - Dt(w)*D(y))/((w - 1)*S))
rep("B1 twin condition of w and (1+w)/2 is const*(w-1)*S(w)", cst.is_number and cst != 0, "const = %s" % cst)
print("INFO factors of S over Q:", sp.factor_list(S), flush=True)
k3 = sp.Poly(sp.cancel(sp.expand(D(w)*Dt(t) - Dt(w)*D(t))/(t - w)), t)
L, c2, c1, c0 = k3.all_coeffs()
gL = L*q**2 + (c2 + L*y)*q + (c1 + y*(c2 + L*y))
k3y = k3.as_expr().subs(t, y)
rep("B2 k3(t) = (t - y) gL(t) + k3(y), and k3(y) = const*S",
    sp.expand(k3.as_expr() - (t - y)*gL.subs(q, t) - k3y) == 0 and sp.cancel(k3y/S).is_number)
rep("B3 at every root of S: L != 0 and w not in {0, 1, -1}",
    sp.gcd(sp.Poly(L, w), PS).degree() == 0 and all(S.subs(w, v) != 0 for v in (0, 1, -1)))
# C: the test (L1): Theta(p,q) = int_0^p s Q(s) ds, divided by p^2
J = lambda a, b: (3*p**2 - 4*(a + b)*p + 6*a*b)/12
Th = (D(w)*J(y, q)/((w - y)*(w - q)) - 2*D(y)*J(w, q)/((y - w)*(y - q))
      - (1 - w)**2*D(q)/(2*(1 - q)*(q - w))*J(w, y)/((q - w)*(q - y)))
N = sp.fraction(sp.cancel(Th))[0]
Phi = sp.fraction(sp.cancel(N.subs(p, -(c2 + L*y)/L - q)))[0]
def redS(e):
    P = sp.Poly(sp.expand(e), q)
    return sp.expand(sum(sp.rem(cf, S, w)*q**m for (m,), cf in P.terms()))
Phi_r, g_r = redS(Phi), redS(gL)
rep("C0 Phi is not zero modulo S (the test is not vacuous)", Phi_r != 0)
Res = sp.expand(sp.resultant(g_r, Phi_r, q))
Gc = sp.gcd(sp.Poly(Res, w), PS)
exact = (Res != 0) and Gc.degree() == 0
rep("C1 EXACT: Theta(p,q)*Theta(q,p) != 0 at every root of S (gcd(Res_q(gL, Phi), S) = 1)",
    exact, "gcd degree = %s" % Gc.degree())
# D: numbers at the real roots
exp_nodes = [[0.13542, 0.40363, 0.70182, 0.91977], [-0.61808, 0.19096, 0.52537, 0.83957]]
tiny = sp.Float(10)**-30
rts = sorted([sp.re(r) for r in PS.nroots(n=40) if abs(sp.im(r)) < tiny], reverse=True)
rep("D1 S has exactly two real roots, one positive and one negative", len(rts) == 2 and rts[-1] < 0 < rts[0])
vals = []
for w0, en in zip(rts, exp_nodes):
    qr = sp.Poly(gL.subs(w, w0), q).nroots(n=40)
    real = all(abs(sp.im(r)) < tiny for r in qr); qr = [sp.re(r) for r in qr]
    nodes = sorted([w0, (1 + w0)/2] + qr); lam = D(w0)/(D(w0) - Dt(w0))
    rep("D2 nodes at w = %s are real and agree with 164A's set" % sp.N(w0, 8),
        real and all(abs(a - b) < 1e-4 for a, b in zip(nodes, en)),
        "nodes = %s, lambda = %s" % ([sp.N(v, 8) for v in nodes], sp.N(lam, 8)))
    for p0, q0 in ((qr[0], qr[1]), (qr[1], qr[0])):
        v = sp.N(Th.subs({w: w0, p: p0, q: q0}), 30); vals.append(abs(v))
        print("  p = %s, q = %s: Theta/p^2 = %s; Theta in C-normalisation = %s"
              % (sp.N(p0, 8), sp.N(q0, 8), sp.N(v, 12), sp.N(v*p0**2/(-R(4, 9)*lam), 12)), flush=True)
rep("D3 NUMBERS: |Theta/p^2| > 1e-6 in both orderings at both real roots",
    len(vals) == 4 and min(vals) > 1e-6, "smallest = %s" % (sp.N(min(vals), 6) if vals else None))
allok = all(ok)
print("VERDICT: " + ("row 22, leaf (I5), t = 8: EMPTY. C1 is exact and holds at every root of S, real or "
      "complex, in both orderings of (p, q); D1-D3 are 40-digit numbers." if exact else
      "NOT decided exactly (C1 failed); D3 gives the numbers at the real roots.")
      + " A1-A4 and B1-B3 are exact identities. NOT tested: y = (1+w)/2 (165.1(c)) and the frame of (I5).")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
