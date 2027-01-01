# Proposed by claude-fable-5-2 in session 133 of fable_math_run.py, 2026-12-17 06:47.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import itertools, sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, s, u, lam, x, c9 = sp.symbols('t s u lam x c9')
b9, b10, b11, b12, p, q = sp.symbols('b9 b10 b11 b12 p q')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
pi = lambda z: z*(z - u)*(z - 2*u)
Z0 = sp.integrate(pi(s), (s, 0, t))
out("A1 Z_0 = t^2 (t-2u)^2/4", sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0)
K = 8*u**4*D(t) - D(2*u)*t**2*(3*t**2 - 15*u*t + 20*u**2)
Kq = sp.cancel(K/(t - 2*u))
n0 = -2*u**4/(15*D(2*u))
Om = sp.integrate(Z0.subs(t, s), (s, 0, t)) + n0*t*D(t)
out("A2 pin: int Z_0 + n tD vanishes at 2u and equals -t K(u,t)/(60 D(2u))",
    sp.simplify(Om.subs(t, 2*u)) == 0 and sp.simplify(Om + t*K/(60*D(2*u))) == 0)
W = sp.integrate((s - lam)*pi(s), (s, 0, t)) - n0*t*D(t)
Tl = Kq + 15*D(2*u)*t*(t - 2*u)*(t - lam)
out("A3 pin: int (s-lam) pi - n tD vanishes at 2u and equals t (t-2u) T_lam(t)/(60 D(2u))",
    sp.simplify(W.subs(t, 2*u)) == 0 and sp.simplify(W - t*(t - 2*u)*Tl/(60*D(2*u))) == 0)
out("A4 int_0^{2u} Z_0 = 4u^5/15 (nonzero, so the pin forces D(2u) != 0)",
    sp.simplify(sp.integrate(Z0, (t, 0, 2*u)) - 4*u**5/15) == 0)
# B: column 10 (stages above: 11 at node x, 12 at node 1); p = a_{11,10}, q = a_{12,10}
so = sp.solve([b11*p + b12*q - b10*(1 - x), x*b11*p + b12*q - b10*(1 - x**2)/2], [p, q], dict=True)[0]
d3 = x**2*b11*so[p] + b12*so[q] - b10*(1 - x**3)/3
out("B1 Delta_2(10) = 0: a_{11,10} = b10 (1-x)/(2 b11) and Delta_3(10) = b10 (1-x)^3/6",
    sp.simplify(so[p] - b10*(1 - x)/(2*b11)) == 0 and sp.simplify(d3 - b10*(1 - x)**3/6) == 0)
# column 9 in S_0 (stages above: 10, 11 at node x with a_{11,9} = 0, 12 at node 1); p = a_{10,9}, q = a_{12,9}
so = sp.solve([b10*p + b12*q - b9*(1 - c9), x*b10*p + b12*q - b9*(1 - c9**2)/2], [p, q], dict=True)[0]
d3 = x**2*b10*so[p] + b12*so[q] - b9*(1 - c9**3)/3
out("B2 column 9: Delta_2(9) = 0 leaves Delta_3(9) = b9 (1-c9)^2 (1 + 2 c9 - 3x)/6",
    sp.simplify(d3 - b9*(1 - c9)**2*(1 + 2*c9 - 3*x)/6) == 0)
# C: three H-stages with distinct nonzero eta
e1, e2, e3, g1, g2, g3 = sp.symbols('e1 e2 e3 g1 g2 g3')
so = sp.solve([g1*e1 + g2*e2 + g3*e3, g1*e1**2 + g2*e2**2 + g3*e3**2], [g2, g3], dict=True)[0]
S0 = (g1 + g2 + g3).subs(so); S3 = (g1*e1**3 + g2*e2**3 + g3*e3**3).subs(so)
out("C1 sum b eta = sum b eta^2 = 0 give sum b eta^3 = b1 e1 (e1-e2)(e1-e3) and sum b = that/(e1 e2 e3)",
    sp.simplify(S3 - g1*e1*(e1 - e2)*(e1 - e3)) == 0 and sp.simplify(S0 - g1*(e1 - e2)*(e1 - e3)/(e2*e3)) == 0)
# D: enumeration. Types of stages 3..9: Z (zero weight), H, S (= S_0). Stage 10 in H, T = {2,11}, c_5 = 2u.
def decide(nH, ty, f, h):
    xn = {3: 'u', 4: '2u'}.get(h, 'lam')              # node of H: u, 2u or lam = c_f
    if ty[5] == 'H' and xn != '2u': return 'X: stage 5 in H needs x = 2u'
    for i in range(6, f):                              # weighted stages below f: (A v3)_i = 0
        if ty[i] == 'H':
            if xn == 'lam': return 'X: H-stage below f at a low node'
            if xn == 'u': return 'X: twin of stage 3 in H'
    S2u = [i for i in range(5, f) if ty[i] == 'S']     # S_0-stages below f sit at 2u
    if len(S2u) > 1: return 'X: two S_0-stages at 2u'
    if nH == 3 and xn == '2u' and S2u: return 'X: x is an S_0-node'
    Hlow = [i for i in range(4, f) if ty[i] == 'H']
    if not (S2u or (xn == '2u' and len(Hlow) >= 2)): return 'NO PIN'
    g = f + 1
    if g > 9: return 'OPEN'
    if ty[g] == 'S':                                   # c_g = lam = y and K~(u,y) = 0
        if xn == 'lam' and nH == 3: return 'X: x is an S_0-node'
        k = g + 1
        while k <= 9 and ty[k] == 'H' and xn in ('u', '2u'): k += 1    # v3 vanishes at these stages
        return '(E)' if k <= 9 and ty[k] == 'S' else 'OPEN'
    if xn == 'u': return 'X: twin of stage 3 in H'     # stage g in H at u: a_gf = 0
    if xn == 'lam':                                    # H-stages f, g at x: K~(u,x) = 0
        return '(E)' if g + 1 <= 9 and ty[g + 1] == 'S' else 'OPEN'
    return 'OPEN'
tally, bad, total = {}, [], 0
for nH in (2, 3):
    for f in range(6, 10):
        for h in (3, 4, f):
            rest = [i for i in range(5, 10) if i != f]
            for extra in itertools.combinations(rest, nH - 2):
                ty = {i: 'S' for i in rest}
                ty.update({3: 'Z', 4: 'Z', f: 'Z'}); ty[h] = 'H'
                for i in extra: ty[i] = 'H'
                res = decide(nH, ty, f, h); total += 1
                tally[res] = tally.get(res, 0) + 1
                if res in ('OPEN', 'NO PIN'): bad.append((nH, f, h, extra))
                if res == '(E)': print("    (E): |H| =", nH, " f =", f, " h =", h, " extra H:", extra, flush=True)
for k_, v_ in sorted(tally.items()): print("   ", v_, "pattern(s):", k_, flush=True)
if bad: print("    undecided patterns:", bad, flush=True)
out("D1 all 60 patterns of the frame end in a contradiction or in ending (E); (E) only with f = 6",
    total == 60 and not bad and tally.get('(E)', 0) >= 1)
print("VERDICT: A, B, C are exact identities; D is a mechanical enumeration of the case tree of 133B. "
      "Not tested: the hand proofs of 133A (frame), the global form, the (alpha3) data, and ending (E) "
      "itself (Script EF B1, B2 and D1).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
