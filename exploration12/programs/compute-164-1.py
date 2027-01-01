# Proposed by claude-fable-5-2 in session 164 of fable_math_run.py, 2026-12-28 00:02.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, w, y, p, q = sp.symbols('t w y p q')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
C = sp.expand((t - R(1, 2))*(t**2 - t + R(1, 7)))
N = sp.expand(D + R(20, 9)*C)
Cf = lambda x: C.subs(t, x); Nf = lambda x: N.subs(t, x); Df = lambda x: D.subs(t, x)
S = sp.Poly(294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1, w)
yw = (1 + w)/2
# ---------- Part A: identities ----------
tw = sp.Poly(sp.expand(Nf(w)*Cf(yw) - Nf(yw)*Cf(w)), w)
qt, rm = sp.div(tw, sp.Poly(w - 1, w)*S)
rep("A1 twin condition of w and (1+w)/2 equals const*(w-1)*S(w)", rm.is_zero and qt.degree() == 0, "const = %s" % qt.as_expr())
rep("A2 S has exactly two real roots, one in (-1,0) and one in (0,1)",
    S.count_roots() == 2 and S.count_roots(-1, 0) == 1 and S.count_roots(0, 1) == 1,
    "degrees of the factors of S: %s" % [f.degree() for f, k in S.factor_list()[1]])
kk = sp.expand((t - 1)*(t - y)*(t - w))
I = lambda x: sp.integrate(kk, (t, x, 1))
Y, W, X = 1 - y, 1 - w, 1 - q
xi10 = Y**2/2; xi9 = W**2*(3*Y - 2*W)/(2*Y)
Bq = (W - X)*(2*W - Y)*(3*Y - 2*W) + (X - Y)*W*(2*Y - W)
xi7 = X**2*(W - Y)*(3*Y - 2*W)*(3*X**2 - 4*(Y + W)*X + 6*Y*W)/(2*Y*Bq)
rhs = xi7*((q - w)/(y - w)*I(y)/xi10 + (y - q)/(y - w)*I(w)/xi9)
rep("A3 (L5g): I_q(k) = xi7*[(q-w)I_y(k)/xi10 + (y-q)I_w(k)/xi9]/(y-w)", sp.simplify(I(q) - rhs) == 0)
rep("A4 xi7 = xi10 at q = y, xi7 = xi9 at q = w; at y = (1+w)/2: xi7 = (1-q)^2(q-w)/(1-w), xi9 = -(1-w)^2/2",
    sp.simplify(xi7.subs(q, y) - xi10) == 0 and sp.simplify(xi7.subs(q, w) - xi9) == 0
    and sp.simplify(xi7.subs(y, yw) - (1 - q)**2*(q - w)/(1 - w)) == 0 and sp.simplify(xi9.subs(y, yw) + (1 - w)**2/2) == 0)
F = lambda a, b: 3*p**2 - 4*(a + b)*p + 6*a*b
def terms(vw, vy, vq):
    return [vw*F(y, q)/((w - y)*(w - q)), vy*F(w, q)/((y - w)*(y - q)), vq*F(w, y)/((q - w)*(q - y))]
va, vb, vc = sp.symbols('va vb vc')
Qs = va*(t - y)*(t - q)/((w - y)*(w - q)) + vb*(t - w)*(t - q)/((y - w)*(y - q)) + vc*(t - w)*(t - y)/((q - w)*(q - y))
rep("A5 int_0^p s Q*(s) ds = (p^2/12)*Theta for the interpolant Q* through (w,va),(y,vb),(q,vc)",
    sp.simplify(sp.integrate(sp.expand(t*Qs), (t, 0, p)) - p**2/12*sum(terms(va, vb, vc))) == 0)
hand = terms(Cf(w), -2*Cf(y), -(1 - w)**2*Cf(q)/(2*(1 - q)*(q - w)))      # Theta_hat of 164A (uses y = (1+w)/2)
gen = terms((w - 1)*Df(w)/xi9, (y - 1)*Df(y)/xi10, (q - 1)*Df(q)/xi7)     # pattern-free Theta_g
handD = terms(Df(w), -2*Df(y), -(1 - w)**2*Df(q)/(2*(1 - q)*(q - w)))
rep("A6 Theta_g at y = (1+w)/2 equals (2/(1-w)) * Theta_hat with D in place of C",
    sp.simplify((sum(gen) - 2/(1 - w)*sum(handD)).subs(y, yw)) == 0)
# ---------- Part B: exact decision at every root of S ----------
H = (-2*Cf(w)*F(y, q)*(q - w)*(q - y)*(1 - q) - 4*Cf(y)*F(w, q)*(q - w)**2*(1 - q)
     - (1 - w)**2*Cf(q)*F(w, y)*(w - y))
common = 2*(w - y)*(q - w)**2*(q - y)*(1 - q)
rep("B0 H = Theta_hat * 2(w-y)(q-w)^2(q-y)(1-q)", sp.simplify(H - sum(hand)*common) == 0)
sN = Nf(w)/Cf(w); e1 = sp.cancel(sN - w - yw); e2 = sp.cancel((3*sN - 5)/(42*w*yw))
rep("B1 gcd(S, w(1+w)C(w)) = 1", sp.gcd(S, sp.Poly(sp.expand(w*(1 + w)*Cf(w)), w)).degree() == 0)
c2 = sp.numer(sp.cancel(w*yw + (w + yw)*e1 + e2 - (R(3, 2)*sN - R(5, 3))))
c3 = sp.numer(sp.cancel(w*yw*e1 + (w + yw)*e2 - (R(9, 14)*sN - R(20, 21))))
rep("B2 modulo S the numbers w, y, p, q are the four roots of N - sC (coefficients of t^2 and t)",
    sp.rem(sp.Poly(c2, w), S).is_zero and sp.rem(sp.Poly(c3, w), S).is_zero)
gq = sp.expand(sp.numer(sp.together(p**2 - e1*p + e2)))
H2 = sp.expand(sp.numer(sp.together(H.subs(y, yw).subs(q, e1 - p))))
Rw = sp.Poly(sp.resultant(gq, H2, p), w)
exact = (not Rw.is_zero) and sp.gcd(Rw, S).degree() == 0
rep("B3 the resultant in p of the node quadratic and H is nonzero and coprime to S", exact,
    "degree of the resultant: %s" % (Rw.degree() if not Rw.is_zero else "zero polynomial"))
# ---------- Part C: the table of 3.4 ----------
mp.mp.dps = 50
Nn = sp.lambdify(t, N, 'mpmath'); Cn = sp.lambdify(t, C, 'mpmath')
hn = sp.lambdify((p, q, w, y), sum(hand), 'mpmath')
want = {True: (-1.738, 0.129), False: (0.353, -0.368)}
good = True; small = mp.mpf(10)
for w0 in S.real_roots():
    wv = mp.mpf(sp.N(w0, 50)); yv = (1 + wv)/2; sv = Nn(wv)/Cn(wv)
    a1 = sv - wv - yv; a2 = (3*sv - 5)/(42*wv*yv); rt = mp.sqrt(a1*a1 - 4*a2)
    p1, p2 = (a1 - rt)/2, (a1 + rt)/2
    v = (hn(p1, p2, wv, yv), hn(p2, p1, wv, yv))
    print("   w = %s  y = %s  s = %s  nodes p, q = %s, %s  Theta_hat = %s, %s" % tuple(mp.nstr(z, 10) for z in (wv, yv, sv, p1, p2) + v), flush=True)
    good = good and all(abs(a - b) < 2e-3 for a, b in zip(v, want[wv > 0])); small = min(small, abs(v[0]), abs(v[1]))
rep("C1 hand table of 164A reproduced within 2e-3; smallest |Theta_hat| >= 0.12", good and small >= 0.12, "smallest = %s" % mp.nstr(small, 8))
# ---------- Part E (information only): the pattern-free test at EN's 18 points (p, q, w, y) ----------
EN = [(-0.157768708414, 0.847288759973, 0.213599683381, 0.545490770426), (0.0786243764241, 0.864201652476, 0.296429645166, 0.595265328373),
      (0.18883948778, 0.522981344037, -0.72927807977, 0.838571722578), (0.215038367969, -0.145473337264, 0.847664345492, 0.546541017263),
      (0.218317403308, -0.12043400918, 0.548866991043, 0.848489351981), (0.276085740854, 0.860093967304, 0.0561095774825, 0.583154805369),
      (0.522508389228, 0.188430707778, -0.754207855115, 0.838370226289), (0.540994580735, -0.21865179657, 0.207738966791, 0.845656591124),
      (0.574850694483, 0.0335255075726, 0.261448729648, 0.857318295785), (0.576601327188, 0.0389264319891, 0.264554955411, 0.857902430745),
      (0.611057403971, 0.097176916935, 0.86979269768, 0.320096121912), (0.677090377045, 0.90098456057, 0.129452776948, 0.386891681492),
      (0.844753066891, -0.258378536396, 0.538556265188, 0.204762450137), (0.854298223527, 0.245527668362, 0.565817188501, -0.00154724832922),
      (0.869472128709, 0.318873951411, 0.610179747507, 0.096357995422), (0.873046292833, 0.104328735411, 0.33161611525, 0.619746535769),
      (0.879918966575, 0.351285620096, 0.11464606696, 0.636696371566), (0.902552759711, 0.679496295443, 0.130099447487, 0.388648148019)]
gn = [sp.lambdify((p, q, w, y), g_, 'mpmath') for g_ in gen]
surv = 0
for pt in EN:
    tv = [g_(*[mp.mpf(z) for z in pt]) for g_ in gn]; rel = sum(tv)/sum(abs(z) for z in tv)
    surv += abs(rel) < 1e-6
    print("   INFO EN point p = %.6f q = %.6f w = %.6f y = %.6f: Theta_g / sum|terms| = %s, 2y - 1 - w = %s"
          % (pt + (mp.nstr(rel, 8), mp.nstr(2*mp.mpf(pt[3]) - 1 - mp.mpf(pt[2]), 6))), flush=True)
print("   INFO: %d of the 18 EN points pass the pattern-free test (L1),(L3),(L5g) to 1e-6 (inputs have 12 digits)" % surv, flush=True)
if exact:
    print("VERDICT: EXACT: at no root w of S, real or complex, and in neither ordering of (p, q), does Theta_hat vanish: "
          "piece t = 8 of leaf (I5) is empty, given 154B (y = (1+w)/2) and the frame of (I5).")
elif good and small >= 0.12:
    print("VERDICT: NUMBERS (50 digits) at the real roots of S only; the exact step B3 did not confirm.")
else:
    print("VERDICT: NOT DECIDED or CANDIDATE: see B3 and C1.")
print("NOT tested: 154B, the frame of (I5) (139.2, 140.1-140.4), and the functional identity behind 164.1 (only its algebra, A3-A4).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
