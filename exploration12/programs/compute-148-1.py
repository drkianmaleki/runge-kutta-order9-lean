# Proposed by claude-fable-5-2 in session 148 of fable_math_run.py, 2026-12-17 12:51.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

# Script EU (session 148). Row 21: exact test (Q)+(R) for leaf L-L2 and case (I) of leaf L-K.
# Independent of EK/EL: norm in Q[lam]/f; then 60-digit values against the hand values.
import sympy as sp
t, lam, eps, p, q, e1, e2, x, y, b, s, S1, S2, s_, t_ = sp.symbols(
    't lam eps p q e1 e2 x y b s S1 S2 s_ t_')
R = sp.Rational
ok = True
def chk(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS ' if cond else 'FAIL ') + name, flush=True)

D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dv = lambda z: D.subs(t, z)
Dt = lambda z: D.subs(t, 1 - z)

# ---- Part A: identities of 148.1-148.4 (exact)
chk('A1 tD orthogonal to P_3, not to t^4; D(1) = 1/126',
    all(sp.integrate(t*D*t**k, (t, 0, 1)) == 0 for k in range(4))
    and sp.integrate(t**5*D, (t, 0, 1)) != 0 and Dv(1) == R(1, 126))
chk('A2 no two roots of D in ratio 3:2 (148.4(d))',
    sp.resultant(D, D.subs(t, R(3, 2)*t), t) != 0)
d2 = (x - 1)*s + b*(1 - y)**2/2
d3 = (x**2 - 1)*s + b*(1 - y)**2*(2 + y)/3
chk('A3 second node: Delta_3 - (x+1) Delta_2 = b (1-y)^2 (1+2y-3x)/6',
    sp.expand(d3 - (x + 1)*d2 - b*(1 - y)**2*(1 + 2*y - 3*x)/6) == 0)
W = t**3 - S1*t**2 + S2*t
I0 = sp.integrate(W, (t, 0, x)); I1 = sp.integrate(t*W, (t, 0, x))
I00 = sp.integrate(I0.subs(x, t), (t, 0, x))
chk('A4 X(v) has interpretation 0: I00 + I1 - x I0 = 0', sp.expand(I00 + I1 - x*I0) == 0)
EaS = sp.cancel(I0.subs(x, p)/p**2)
EbS = p*Dv(p)*(p*I0.subs(x, q) - I1.subs(x, q)) + q*Dv(q)*I1.subs(x, p)
Ups = p**3*(3*p - 5*q)*Dv(q) - q**3*(3*q - 5*p)*Dv(p)
s138 = {S1: R(3, 4)*(p + q), S2: p*q/2}
chk('A5 adjacent rows (138.2): S1 = 3(p+q)/4, S2 = pq/2 solve I0(p) = I0(q) = 0, and (Rb) = pq Upsilon/240',
    sp.expand(I0.subs(x, p).subs(s138)) == 0 and sp.expand(I0.subs(x, q).subs(s138)) == 0
    and sp.expand(EbS.subs(s138) - p*q*Ups/240) == 0)

# ---- Part B: the six-node determinant Delta_L (exact)
yy = (3*lam - 1)/2
base = sp.expand(t*(t - 1)*(t - lam)*(t - yy))
M = [sp.expand(sp.integrate(sp.expand(base*t**j), (t, 0, 1))) for j in range(5)]
DL = sp.expand(sp.Matrix(3, 3, lambda k, j: M[k + 2 - j]).det())
print('Delta_L =', sp.factor(DL), flush=True)
chk('B1 Delta_L is not identically zero', DL != 0)
triv = lam*(lam - 1)*(3*lam - 1)
nontriv = [f for f, m in sp.factor_list(DL, lam)[1] if sp.rem(triv, f, lam) != 0]
PBD = 7938*lam**6 - 27783*lam**5 + 39438*lam**4 - 28917*lam**3 + 11473*lam**2 - 2310*lam + 181
chk('B2 exactly one non-trivial factor, proportional to the sextic of BD/BG',
    len(nontriv) == 1 and sp.degree(nontriv[0], lam) == 6 and sp.rem(PBD, nontriv[0], lam) == 0)
N = sp.cancel((Dv(s_)*Dt(t_) - Dt(s_)*Dv(t_))/(s_ - t_))
Nk = sp.numer(sp.together(N.subs({s_: lam, t_: yy})))
chk('B3 kernel form: every non-trivial factor divides K_3(lam, (3lam-1)/2)',
    all(sp.rem(Nk, f, lam) == 0 for f in nontriv))
det = sp.expand(M[0]*M[2] - M[1]**2)
n1 = sp.expand(M[0]*M[3] - M[1]*M[2]); n2 = sp.expand(M[1]*M[3] - M[2]**2)
chk('B4 e1 = n1/det, e2 = n2/det solve k = 0, 1; the k = 2 equation is -Delta_L/det',
    sp.expand(M[2]*det - n1*M[1] + n2*M[0]) == 0 and sp.expand(M[3]*det - n1*M[2] + n2*M[1]) == 0
    and sp.expand(M[4]*det - n1*M[3] + n2*M[2] + DL) == 0)

# ---- Part C: the test T_L and its norm over the two orders (exact)
lin = {S1: lam + eps, S2: lam*eps}
Ea = sp.expand(EaS.subs(lin)); Eb = sp.expand(EbS.subs(lin))
A0, A1 = Ea.coeff(eps, 0), Ea.coeff(eps, 1)
B0, B1 = Eb.coeff(eps, 0), Eb.coeff(eps, 1)
chk('C1 (Ra), (Rb) are linear in eps',
    sp.expand(Ea - A0 - A1*eps) == 0 and sp.expand(Eb - B0 - B1*eps) == 0)
T = sp.expand(A0*B1 - A1*B0)
r = sp.expand(sp.rem(sp.expand(T.subs(q, e1 - p)), p**2 - e1*p + e2, p))
r0, r1 = r.coeff(p, 0), r.coeff(p, 1)
print('T_L reduced modulo the quadratic; terms:', len(sp.Add.make_args(r0)), len(sp.Add.make_args(r1)), flush=True)
vals = []
for f in nontriv:
    red = lambda ex, f=f: sp.rem(sp.expand(ex), f, lam)
    unit = sp.degree(sp.gcd(det, f), lam) == 0
    chk('C2 det of the (e1, e2)-system is a unit modulo f (degree %d)' % sp.degree(f, lam), unit)
    if not unit:
        print('UNDECIDED for this factor: e1, e2 not defined modulo f', flush=True); continue
    inv = sp.invert(det, f, lam)
    E1, E2 = red(n1*inv), red(n2*inv)
    def toK(ex):
        if ex == 0: return sp.Integer(0)
        P = sp.Poly(ex, e1, e2); pw1 = [sp.Integer(1)]; pw2 = [sp.Integer(1)]
        for k in range(P.degree(e1)): pw1.append(red(pw1[-1]*E1))
        for k in range(P.degree(e2)): pw2.append(red(pw2[-1]*E2))
        acc = sp.Integer(0)
        for (i, j), c in P.terms(): acc += red(red(c*pw1[i])*pw2[j])
        return red(acc)
    r0K, r1K = toK(r0), toK(r1)
    NK = red(r0K**2 + r0K*r1K*E1 + r1K**2*E2)
    gN = f if NK == 0 else sp.gcd(NK, f)
    chk('C3 EXACT DECISION: T_L(lam,p,q) T_L(lam,q,p) is a unit modulo f: (Q)+(R) has no solution '
        'at any root of f, real or complex, in either order', sp.degree(gN, lam) == 0)
    # ---- Part D: 60-digit values at the real roots (numbers)
    try:
        rts = sp.Poly(f, lam).nroots(n=60, maxsteps=500)
    except Exception as ex:
        chk('D0 nroots converged', False); continue
    for L in sorted([sp.re(z) for z in rts if abs(sp.im(z)) < sp.Float('1e-40')]):
        v1 = sp.N((n1/det).subs(lam, L), 60); v2 = sp.N((n2/det).subs(lam, L), 60)
        sq = sp.sqrt(v1**2 - 4*v2); pq = [(v1 - sq)/2, (v1 + sq)/2]
        print('lam =', sp.N(L, 15), ' y =', sp.N((3*L - 1)/2, 15), ' p, q =', [sp.N(z, 15) for z in pq], flush=True)
        for pp, qq in (pq, pq[::-1]):
            sb = {lam: L, p: pp, q: qq}
            a0, a1, b0, b1 = [sp.N(z.subs(sb), 50) for z in (A0, A1, B0, B1)]
            ev = -a0/a1; res = b0 + b1*ev; vals.append(res)
            print('   first row at p =', sp.N(pp, 12), ' eps =', sp.N(ev, 12), ' residual of (Rb) =',
                  sp.N(res, 8), ' scale =', sp.N(abs(b0) + abs(b1*ev), 8), flush=True)
hand = [-1.04e-5, 8.7e-6, -2.25e-5, 2.20e-5]
chk('D1 the four hand values of session 148 are reproduced within 10 per cent (numbers)',
    len(vals) == 4 and all(abs(sp.im(v)) < 1e-30 and abs(sp.re(v) - h) < 0.1*abs(h) for v, h in zip(vals, hand)))
print('VERDICT: A, B, C exact (C3 is the decision for row 21: leaf L-L2 and case (I) of leaf L-K, '
      'given 23C, the frame of 138A and 139A, which are NOT tested here); D is 60-digit numbers.', flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
