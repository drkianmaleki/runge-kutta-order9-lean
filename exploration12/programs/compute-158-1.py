# Proposed by claude-fable-5-2 in session 158 of fable_math_run.py, 2026-12-27 22:50.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, x, y = sp.symbols('t x y')
D = lambda a: a**4 - R(20, 9)*a**3 + R(5, 3)*a**2 - R(10, 21)*a + R(5, 126)
# ---------- Part A: identities ----------
basis = [t - 1, (t - 1)*t, (t - 1)*t**2]
I = lambda f, a: sp.integrate(f, (t, a, 1))
Mx = sp.Matrix([[f.subs(t, x) for f in basis], [I(f, x) for f in basis], [I(f, y) for f in basis]])
d = sp.factor(Mx.det())
rep("A1 Fact F on cubics vanishing at 1: det(ev_x, I_x, I_y) = +-(1-x)^4 (y-x)^2 (1-y)^2/24",
    sp.expand(d**2 - ((1 - x)**4*(y - x)**2*(1 - y)**2/24)**2) == 0, str(d))
ts = sp.symbols('t1:5'); Pi = sp.Mul(*[t - a for a in ts]); dPi = sp.diff(Pi, t)
g = [1/dPi.subs(t, a) for a in ts]
mom = [sp.simplify(sum(g[j]*ts[j]**k for j in range(4))) for k in range(4)]
sig = sp.simplify(sum(g[j]/ts[j] for j in range(4)) + 1/sp.Mul(*ts))
rep("A2 four levels: beta_j = kappa/(t_j Pi'(t_j)) has moments 0,0,0 (k=1,2,3), kappa (k=4), sum -kappa/(t1 t2 t3 t4)",
    mom == [0, 0, 0, 1] and sig == 0)
G2 = (1 - y)**2/2; G3 = (1 - y)**2*(2 + y)/3
rep("A3a G_3(y) - (1+x) G_2(y) = (1-y)^2 (1+2y-3x)/6", sp.expand(G3 - (1 + x)*G2 - (1 - y)**2*(1 + 2*y - 3*x)/6) == 0)
res = sp.resultant(sp.expand(126*D(y)), sp.expand(126*81*D((2*y + 1)/3)), y)
rep("A3b EXACT: no roots g, y of D with 3g = 2y + 1 (resultant nonzero; EW B2 again)", res != 0)
K = 630*D(t)
rep("A4 K = 630 D: int K t^k = delta_k0 for k <= 4, K(0) = 25, K(1) = 5",
    [sp.integrate(K*t**k, (t, 0, 1)) for k in range(5)] == [1, 0, 0, 0, 0] and K.subs(t, 0) == 25 and K.subs(t, 1) == 5)
# ---------- Part B: enumeration of the count of Theorem 158A ----------
def types(s):   # (number of tau-levels v, sigma != 0, mu4 != 0) allowed for a group of s weighted stages (158.1(b))
    out = []
    if s >= 2: out.append((1, 0, 0))
    if s >= 4: out += [(2, 0, 0), (4, 1, 1)]
    if s >= 6: out.append((3, 0, 0))
    if s >= 8: out.append((4, 0, 0))
    if s >= 5: out += [(5, a, b) for a in (0, 1) for b in (0, 1)]   # v >= 5: no restriction used
    return out
def label(zp, G, X, nB, b1):   # G sorted list of (size, v, sigma != 0); X = index of the group of stage 12, or None
    szv = [(a[0], a[1]) for a in G]
    if szv == [(2, 1), (2, 1)] and zp in (2, 3): return "(P)"
    if szv == [(2, 1), (3, 1)] and (zp, nB, b1) == (2, 4, 'R') and X is not None: return "(Tr)"
    if szv == [(2, 1), (4, 2)] and (zp, nB, b1) == (1, 4, 'R') and X is not None: return "(Ex)"
    if G == [(4, 4, 1), (4, 4, 1)] and (zp, nB) == (0, 3): return "(R-I)"
    if G == [(2, 1, 0), (5, 5, 1)] and (zp, nB, b1) == (1, 3, 'R') and X == 0: return "(R-II)"
    return "OTHER"
found = {}
for b1 in ('0', 'R', 'g'):               # b_1 = 0, b_1 = 1/25, other nonzero
    for zp in range(0, 8):               # |Z'|
        for sg in range(2, 10):
            for sd in range(2, 10):
                nB = 11 - zp - sg - sd   # |B'|
                if nB < 0: continue
                for tg in types(sg):
                    for td in types(sd):
                        if tg[2] != td[2]: continue                          # mu4_gamma + mu4_delta = 0
                        if zp < (tg[0] == 1) + (td[0] == 1): continue        # couples, 158.1(d)
                        dimW = 2 if tg[0] == td[0] == 1 else 3
                        for loc in ('B', 'g', 'd'):                          # where stage 12 is
                            if loc == 'B' and nB < 1: continue
                            tX, tY = (tg, td) if loc == 'g' else (td, tg)
                            good = False
                            if zp + 2*dimW <= 6:                             # Z'-count without the exception
                                nmax = nB + (b1 != '0') + tg[1] + td[1]      # largest possible number of live nodes
                                good = nmax >= 6 or (nmax == 5 and (b1 == '0' or
                                       (b1 == 'R' and loc != 'B' and tX[1] == 0)))   # (Q): five nodes with 0 exclude 1
                            elif (zp + 2*dimW == 7 and b1 == 'R' and loc != 'B'      # the exception
                                  and tX[0] <= 2 and (tY[0] <= 2 or tX[0] == 1)):
                                good = min(4, nB + (1 if (tY[0] >= 3 and tY[1]) else 0)) >= 4   # four roots of D live
                            if not good: continue
                            Gl = sorted([(sg, tg[0], tg[1]), (sd, td[0], td[1])])
                            X = None if loc == 'B' else Gl.index((sg, tg[0], tg[1]) if loc == 'g' else (sd, td[0], td[1]))
                            lab = label(zp, Gl, X, nB, b1)
                            found.setdefault(lab, set()).add((b1, zp, tuple(Gl), nB, loc != 'B'))
for lab in sorted(found):
    print("  %-7s %d configurations, e.g. %s" % (lab, len(found[lab]), sorted(found[lab])[0]), flush=True)
rep("B1 count of 158A (coverage only): the survivors are exactly (P), (Tr), (Ex), (R-I), (R-II)",
    set(found) == {"(P)", "(Tr)", "(Ex)", "(R-I)", "(R-II)"}, "labels found: %s" % sorted(found))
print("Exact: A1-A4. Enumeration (tests coverage of the count only): B1. NOT tested: Lemmas 158.2, 158.3, "
      "Theorem 158B, the frame of (R-I), and the cited m = 2 frame and 13A. (Rp) is a node coincidence inside (P).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
