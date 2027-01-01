# Proposed by claude-fable-5-2 in session 156 of fable_math_run.py, 2026-12-27 22:12.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp, itertools, time
mp.mp.dps = 60
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
Rq = sp.Rational
x, yv, w, t, p_, q_ = sp.symbols('x y w t p q')
Dx = lambda a: a**4 - Rq(20, 9)*a**3 + Rq(5, 3)*a**2 - Rq(10, 21)*a + Rq(5, 126)
Fr = Rq                                   # constants: exact here, numeric in parts C, D
def pw(a, n):
    r = a*0 + 1
    for _ in range(n): r = r*a
    return r
def Dg(a): return pw(a, 4) - pw(a, 3)*Fr(20, 9) + pw(a, 2)*Fr(5, 3) - a*Fr(10, 21) + Fr(5, 126)
def Jg(a): return pw(a, 3) - pw(a, 2)*Fr(12, 7) + a*Fr(6, 7) - Fr(4, 35)
def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
def rows(p, q, w_, y_):                   # linear forms in (k2, k1, k0), Q = k2 t^2 + k1 t + k0
    s1, s0 = p + q, p*q
    Z  = lambda a, m: pw(a, m+2)*Fr(1, m+2)
    Z1 = lambda a, m: pw(a, m+3)*Fr(1, m+3)
    Z2 = lambda a, m: pw(a, m+4)*Fr(1, m+4) - s1*pw(a, m+3)*Fr(1, m+3) + s0*pw(a, m+2)*Fr(1, m+2)
    ms = (2, 1, 0)
    L1 = [Z(p, m) for m in ms]
    L2 = [(p*Z(q, m) - Z1(q, m))*p*Dg(p) + Z1(p, m)*q*Dg(q) for m in ms]
    L3 = [pw(y_, m)*pw(1 - y_, 2)*Dg(w_) - pw(w_, m)*(1 - w_)*(1 + 2*w_ - 3*y_)*Dg(y_) for m in ms]
    L4 = [det3([[Z2(a, m), a*Dg(a), a*Jg(a)] for a in (p, q, w_)]) for m in ms]
    L5 = [pw(q, m)*(1 - q)*(q - w_)*Dg(y_) - pw(y_, m)*pw(1 - y_, 2)*Dg(q) for m in ms]  # t = 8 only
    return [L1, L2, L3, L4, L5]
M4 = list(itertools.combinations(range(4), 3))          # (0,1,2) = Det_A, (0,1,3) = Det_B
M5 = [c for c in itertools.combinations(range(5), 3) if 4 in c]
# ---------- Part A: identities ----------
Gam = (588*x**3*yv**3 - 882*(x**3*yv**2 + x**2*yv**3) + 378*(x**3*yv + x*yv**3) - 42*(x**3 + yv**3)
       + 1358*x**2*yv**2 - 602*(x**2*yv + x*yv**2) + 70*(x**2 + yv**2) + 280*x*yv - 35*(x + yv) + 5)
rep("A1 (x-y)*Gamma = 1323 [D(x)D(1-y) - D(1-x)D(y)]",
    sp.expand((x - yv)*Gam - 1323*(Dx(x)*Dx(1 - yv) - Dx(1 - x)*Dx(yv))) == 0)
S = 294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1
rep("A2 4*Gamma(w,(1+w)/2) = S(w)", sp.expand(4*Gam.subs({x: w, yv: (1 + w)/2}) - S) == 0)
Ls = rows(p_, q_, w, yv); kk = [1, -Rq(6, 5)*p_, Rq(3, 10)*p_**2]
dot = lambda L: sp.expand(sum(a*b for a, b in zip(L, kk)))
rep("A3 (L1),(L2) reproduce 137A: Q = t^2-6pt/5+3p^2/10 gives -q^2(q-p)^2(4q-3p)/20 * pD(p)",
    dot(Ls[0]) == 0 and sp.expand(dot(Ls[1]) + q_**2*(q_ - p_)**2*(4*q_ - 3*p_)/20*p_*Dx(p_)) == 0)
rep("A4 tJ orthogonal to P_2", all(sp.integrate(t**(k + 1)*Jg(t), (t, 0, 1)) == 0 for k in range(3)))
rep("A5 S has exactly two real roots (Sturm)", sp.Poly(S, w).count_roots() == 2,
    "count = %d" % sp.Poly(S, w).count_roots())
# ---------- Part B: exact decision in K = Q[w]/f, with p adjoined ----------
class El:                                 # a*P + b in K[P]/(P^2 - S1 P + S0)
    def __init__(s, a, b): s.a, s.b = a, b
    def __add__(s, o): o = lift(o); return El(s.a + o.a, s.b + o.b)
    __radd__ = __add__
    def __neg__(s): return El(-s.a, -s.b)
    def __sub__(s, o): return s + (-lift(o))
    def __rsub__(s, o): return lift(o) + (-s)
    def __mul__(s, o):
        o = lift(o); ac = (s.a*o.a).rem(F)
        return El((s.a*o.b + s.b*o.a + ac*S1).rem(F), (s.b*o.b - ac*S0).rem(F))
    __rmul__ = __mul__
    def iszero(s): return s.a.is_zero and s.b.is_zero
    def norm(s): return (s.b*s.b + s.a*s.b*S1 + s.a*s.a*S0).rem(F)
def KK(e): return sp.Poly(sp.sympify(e), w, domain='QQ').rem(F)
def lift(o): return o if isinstance(o, El) else El(KK(0), KK(o))
def exact_factor(fx):
    global F, S1, S0
    F = sp.Poly(fx, w, domain='QQ')
    inv = lambda P_: sp.Poly(sp.invert(P_.as_expr(), F.as_expr(), w), w, domain='QQ')
    wy, dd, dw = KK(w*(1 + w)/2), KK(Dx(w) - Dx(1 - w)), KK(Dx(w))
    if wy.is_zero or KK(w - 1).is_zero: return "inadmissible (a node at 0 or 1)", True, [], []
    if dd.is_zero or dw.is_zero: return "inadmissible (D(w) = 0, Lemma 140.2)", True, [], []
    lam = (dw*inv(dd)).rem(F)
    S1 = KK((20 - 4*lam.as_expr())/9 - w - (1 + w)/2)
    S0 = (KK(5 - 4*lam.as_expr())*inv(KK(126)*wy)).rem(F)
    P = El(KK(1), KK(0)); Q = El(KK(0), S1) - P
    We, Ye, Lm = El(KK(0), KK(w)), El(KK(0), KK((1 + w)/2)), El(KK(0), lam)
    chk = all((Dg(a) + Lm*(Dg(1 - a) - Dg(a))).iszero() for a in (P, Q, We, Ye))
    L = rows(P, Q, We, Ye)
    nz = lambda cs: [c for c in cs if not det3([L[i] for i in c]).norm().is_zero]
    n4, n5 = nz(M4), nz(M5)
    return ("excluded" if n4 else "UNDECIDED"), chk, n4, n5
facs = [f for f, m in sp.factor_list(S)[1]]
res = [exact_factor(f) for f in facs]
for f, r in zip(facs, res):
    print("  factor of degree %d: %s | minors of (L1..L4) with nonzero norm: %s | with (L5): %s"
          % (sp.degree(f, w), r[0], r[2], r[3]), flush=True)
rep("B1 p, q, w, y are roots of m_lambda in the field (exact)", all(r[1] for r in res))
decided = all(r[0] != "UNDECIDED" for r in res)
rep("B2 DECISION t = 8: every irreducible factor of S is inadmissible or has a 3x3 minor of "
    "(L1..L4) with nonzero norm (both orders of p, q; every root, real or complex)", decided,
    "t=%.0fs" % (time.time() - t0))
# ---------- Part C: positive control at two of EN's points ----------
Fr = lambda a, b: mp.mpf(a)/b
def nrm(L, cs):                           # rows scaled to max-norm 1, then |minors|
    Ls_ = [[e/max(abs(u) for u in r) for e in r] for r in L]
    return {c: abs(det3([Ls_[i] for i in c])) for c in cs}
EN = {"2": ('0.0786243764241', '0.864201652476', '0.296429645166', '0.595265328373'),
      "12": ('0.677090377045', '0.90098456057', '0.129452776948', '0.386891681492')}
for name, cs in EN.items():
    nd = [mp.mpf(s) for s in cs]; tab = []
    for pm in itertools.permutations(range(4)):
        v = nrm(rows(*[nd[i] for i in pm]), M4[:2]); tab.append((max(v.values()), pm))
    tab.sort()
    rep("C control, EN point %s: Det_A and Det_B vanish in the listed ordering and in no other" % name,
        tab[0][1] == (0, 1, 2, 3) and tab[0][0] < tab[1][0]*mp.mpf('1e-4'),
        "smallest %s at %s, next %s" % (mp.nstr(tab[0][0], 5), tab[0][1], mp.nstr(tab[1][0], 5)))
# ---------- Part D: numbers at the real roots of S ----------
marg = []
for r in sp.real_roots(sp.Poly(S, w)):
    w0 = mp.mpf(str(sp.N(r, 60))); y0 = (1 + w0)/2
    l0 = Dg(w0)/(Dg(w0) - Dg(1 - w0)); s1 = (20 - 4*l0)/9 - w0 - y0; s0 = (5 - 4*l0)/(126*w0*y0)
    sq = mp.sqrt(s1*s1 - 4*s0)
    for p0, q0 in (((s1 + sq)/2, (s1 - sq)/2), ((s1 - sq)/2, (s1 + sq)/2)):
        v = nrm(rows(p0, q0, w0, y0), M4 + M5); marg.append(max(v[c] for c in M4))
        print("  w=%s y=%s p=%s q=%s lambda=%s" % tuple(mp.nstr(z, 12) for z in (w0, y0, p0, q0, l0)))
        print("    scaled |minors|:", {c: mp.nstr(v[c], 6) for c in M4 + M5}, flush=True)
rep("D1 numbers (60 digits): at every real root and order some minor of (L1..L4) is nonzero",
    len(marg) > 0 and min(marg) > mp.mpf('1e-30'), "smallest largest-minor = %s" % mp.nstr(min(marg), 6))
# ---------- verdict ----------
print("DECISION (exact, from B1, B2):", "t = 8 EMPTY at every root of S" if decided and all(r[1] for r in res)
      else "NOT decided", flush=True)
if all(ok):
    print("VERDICT: row 22, leaf (I5), t = 8 is empty. Exact: A1-A5, B1, B2 (norms in Q[w]/f, every "
          "root, both orders). Numbers: C (control against EN, 12-digit inputs), D1 (60 digits). "
          "NOT tested: the hand frame (140A, 154B, 156.1) and Lemma 156.2.")
else:
    print("VERDICT: not confirmed; see FAIL lines. B2 is exact; C is the validity test of the formulas.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
