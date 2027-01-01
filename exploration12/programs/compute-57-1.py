# Proposed by claude-fable-5-2 in session 57 of fable_math_run.py, 2026-12-11 11:30.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp
from itertools import combinations

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

t, w1, w2, v, s = sp.symbols('t w1 w2 v s')
W, Y = 1 - w1, 1 - w2
basis = [t - 1, t*(t - 1), t**2*(t - 1)]
dl = lambda f, a: sp.expand(f).subs(t, a)
In = lambda f, a: sp.integrate(sp.expand(f), (t, a, 1))
lead = lambda f: sp.Poly(sp.expand(f), t).coeff_monomial(t**3)
q = -Y**2*(2*Y - 3*W)/W**3
p = Y**2*(Y - W)/W**2
r = Y**2*(Y - W)**2/4
al = W/(2*Y - 3*W)
th = (Y - W)*W**3/(4*(2*Y - 3*W))
Psi = lambda c, f: -In(f, w1) + (c - w1)*th*lead(f)
allowed = [w1 - 1, w2 - 1, v - 1, w1 - w2, 3*w1 - 2*w2 - 1]

def only_allowed(expr):
    expr = sp.factor(sp.together(expr))
    if expr == 0:
        return False
    num, den = sp.fraction(expr)
    for part in (num, den):
        for f, m_ in sp.factor_list(part)[1]:
            if not any(sp.expand(f - a) == 0 or sp.expand(f + a) == 0 for a in allowed):
                return False
    return True

# ---- 1. columns 10 and 9
check('(R_9): p*delta_w1 + q*I_w1 - I_w2 - r*lead = 0 on Q',
      all(sp.simplify(p*dl(f, w1) + q*In(f, w1) - In(f, w2) - r*lead(f)) == 0 for f in basis))
check('alpha = p/(q (w2-w1)) and theta = r/(q (w2-w1))',
      sp.simplify(al - p/(q*(w2 - w1))) == 0 and sp.simplify(th - r/(q*(w2 - w1))) == 0)

# ---- 2. stage 8 off T: unknowns (X1, X2, beta3, K)
M4 = sp.Matrix([[dl(f, w1), dl(f, w2), -In(f, v), -Psi(v, f)] for f in basis]
               + [[1, q, 0, -al*(v - w1)]])
d4 = sp.factor(sp.together(M4.det()))
print('det(stage 8 off T) =', d4, flush=True)
check('det = (v-w1)(v-w2)^2 * (factors nonzero for distinct nodes, 2Y != 3W)',
      only_allowed(d4/((v - w1)*(v - w2)**2)))

# ---- 3. stage 8 in T: unknowns (X1, X2, K)
M3 = sp.Matrix([[dl(f, w1), dl(f, w2), -Psi(v, f)] for f in basis])
D123 = sp.together(M3.det())
vs = sp.solve(sp.numer(D123), v)
check('the omega-equation fixes one node v*', len(vs) == 1)
vstar = vs[0]
check('v* - w1 = (W-2Y)(2Y-3W)/(3(Y-W))',
      sp.simplify(vstar - w1 - (W - 2*Y)*(2*Y - 3*W)/(3*(Y - W))) == 0)
MK = sp.Matrix.vstack(M3[0:2, :], sp.Matrix([[1, q, -al*(v - w1)]]))
dK = sp.factor(sp.together(MK.det().subs(v, vstar)))
print('K-minor at v* =', dK, flush=True)
check('K-minor = (2 w1 - w2 - 1) * nonvanishing factors, i.e. Y = 2W', only_allowed(dK/(2*w1 - w2 - 1)))
check('at Y = 2W: v* = w2', sp.simplify(vstar.subs(w2, 2*w1 - 1) - (2*w1 - 1)) == 0)
sub = {w2: 2*w1 - 1}
check('at Y = 2W: alpha = 1, q = -4, p = 4W, theta = W^3/4',
      sp.simplify(al.subs(sub) - 1) == 0 and sp.simplify(q.subs(sub) + 4) == 0
      and sp.simplify(p.subs(sub) - 4*(1 - w1)) == 0 and sp.simplify(th.subs(sub) - (1 - w1)**3/4) == 0)

# ---- 4. the closed test
mp.mp.dps = 60
e2, e3, e4 = sp.symbols('e2 e3 e4')
Pi4 = t**4 - s*t**3 + e2*t**2 - e3*t + e4
sol = sp.solve([sp.integrate(sp.expand(t**(i + 1)*(1 - t)*Pi4), (t, 0, 1)) for i in range(3)],
               [e2, e3, e4], dict=True)[0]
Pi4s = sp.expand(Pi4.subs(sol))
P2 = Pi4s.subs(s, 2)
check('(Qd) family: the member s = 2 is symmetric (Lobatto)', sp.expand(P2 - P2.subs(t, 1 - t)) == 0)
Bp = sp.expand(sp.diff(Pi4s, s)); Ap = sp.expand(Pi4s - s*Bp)
Rw = sp.expand(Ap.subs(t, w1)*Bp.subs(t, 2*w1 - 1) - Ap.subs(t, 2*w1 - 1)*Bp.subs(t, w1))
print('eliminant in w1:', sp.factor(Rw), flush=True)
check('eliminant is not identically zero', Rw != 0)
Rred = sp.Poly(Rw, w1)
while Rred.degree() > 0 and Rred.eval(1) == 0:
    Rred = sp.div(Rred, sp.Poly(w1 - 1, w1))[0]
roots = sorted(set(sp.real_roots(Rred)), key=lambda z: sp.N(z))
print('real roots w1 (other than 1):', [sp.N(z, 15) for z in roots], flush=True)

mq = lambda x: mp.mpf(sp.Rational(x).p)/mp.mpf(sp.Rational(x).q)
Ac = [mq(c) for c in sp.Poly(Ap, t).all_coeffs()]
Bc = [mq(c) for c in sp.Poly(Bp, t).all_coeffs()]
Bc = [mp.mpf(0)]*(5 - len(Bc)) + Bc
ph = lambda k, x: x**k*(x - 1)
Iph = lambda k, x: (1 - x**(k + 2))/(k + 2) - (1 - x**(k + 1))/(k + 1)
ld = lambda k: 1 if k == 2 else 0
tiny = mp.mpf(10)**(-25)
nadm, nsurv = 0, 0

for rt in roots:
    x1 = mp.mpf(str(sp.N(rt, 80)))
    Bv = mp.polyval(Bc, x1)
    if abs(Bv) < tiny:
        print('w1 = %s: B(w1) = 0, treat by hand' % mp.nstr(x1, 15), flush=True)
        check('no degenerate root', False); continue
    s0 = -mp.polyval(Ac, x1)/Bv
    x2 = 2*x1 - 1
    co = [a + s0*b for a, b in zip(Ac, Bc)]
    for rr in (x1, x2):                       # synthetic division
        nc = [co[0]]
        for c in co[1:-1]:
            nc.append(c + rr*nc[-1])
        rem = co[-1] + rr*nc[-1]
        check('w1 = %s: %s is a root of Pi_4' % (mp.nstr(x1, 12), mp.nstr(rr, 12)), abs(rem) < mp.mpf(10)**(-40))
        co = nc
    disc = co[1]**2 - 4*co[0]*co[2]
    if disc < 0:
        print('w1 = %s: the other two nodes are complex, not admissible' % mp.nstr(x1, 15), flush=True)
        continue
    ra = (-co[1] + mp.sqrt(disc))/(2*co[0]); rb = (-co[1] - mp.sqrt(disc))/(2*co[0])
    for (x3, x4) in ((ra, rb), (rb, ra)):
        xs = [x1, x2, x3, x4]
        nodes = [mp.mpf(0)] + xs + [mp.mpf(1)]
        if min(abs(a - b) for a, b in combinations(nodes, 2)) < tiny:
            print('nodes', [mp.nstr(x, 12) for x in xs], ': coincident nodes, not admissible', flush=True)
            continue
        Vm = mp.matrix(6, 6); rhs = mp.matrix(6, 1)
        for k in range(6):
            rhs[k] = mp.mpf(1)/(k + 1)
            for j in range(6):
                Vm[k, j] = nodes[j]**k
        bw = mp.lu_solve(Vm, rhs)
        res8 = max(abs(sum(bw[j]*nodes[j]**k for j in range(6)) - mp.mpf(1)/(k + 1)) for k in (6, 7, 8))
        check('nodes %s: rule exact to degree 8' % [mp.nstr(x, 10) for x in xs], res8 < mp.mpf(10)**(-40))
        if min(abs(bw[j]) for j in range(6)) < tiny:
            print('   a weight vanishes, not admissible', flush=True); continue
        nadm += 1
        be = [bw[1], bw[2], bw[3], bw[4]]
        Wn, Yn, Vn = 1 - x1, 1 - x2, 1 - x3
        qn = -Yn**2*(2*Yn - 3*Wn)/Wn**3
        pn = Yn**2*(Yn - Wn)/Wn**2
        thn = (Yn - Wn)*Wn**3/(4*(2*Yn - 3*Wn))
        PsiN = lambda c, k: -Iph(k, x1) + (c - x1)*thn*ld(k)
        M7 = mp.matrix(3, 3); r7 = mp.matrix(3, 1)
        for k in range(3):
            M7[k, 0] = ph(k, x1); M7[k, 1] = ph(k, x2); M7[k, 2] = -PsiN(x3, k)
            r7[k] = be[2]*Iph(k, x3)
        X1, X2, K7 = mp.lu_solve(M7, r7)
        check('   sigma*k_7 = beta_3 V^2 (2W - V)/W^3',
              abs(K7 - be[2]*Vn**2*(2*Wn - Vn)/Wn**3) < mp.mpf(10)**(-35)*(1 + abs(K7)))
        dP = lambda i: mp.fprod(xs[i] - xs[j] for j in range(4) if j != i)
        kap = [be[0], qn*be[1], K7]
        Qv = [1/(kap[i]*xs[i]*dP(i)) for i in range(3)]
        MQ = mp.matrix(3, 3); rQ = mp.matrix(3, 1)
        for i in range(3):
            rQ[i] = Qv[i]
            for j in range(3):
                MQ[i, j] = xs[i]**j
        c0, c1, c2 = mp.lu_solve(MQ, rQ)
        Qf = lambda x: c0 + c1*x + c2*x**2
        IQ = lambda x: c0*x**2/2 + c1*x**3/3 + c2*x**4/4
        qs = max(abs(c0), abs(c1), abs(c2))
        T0 = IQ(x4)/qs
        Q4 = Qf(x4)
        if abs(Q4)/qs < tiny:
            print('   Q(w4) = 0: contradicts Lemma 57.2, node set dead; T0 =', mp.nstr(T0, 12), flush=True)
            continue
        kap4 = 1/(Q4*x4*dP(3))
        a109 = pn*be[1]/be[0]; a107 = X1/be[0]; a97 = X2/be[1]
        den = x4*Q4
        a7 = IQ(x3)/den
        a9 = (IQ(x2) - a97*x3*Qf(x3))/den
        a10 = (IQ(x1) - a107*x3*Qf(x3) - a109*x2*Qf(x2))/den
        Ts = [T0] + [be[0]*a10*ph(k, x1) + be[1]*a9*ph(k, x2) + be[2]*a7*ph(k, x3)
                     - be[3]*Iph(k, x4) - kap4*PsiN(x4, k) for k in range(3)]
        print('   nodes w1..w4 =', [mp.nstr(x, 15) for x in xs], flush=True)
        print('   weights b1, beta1..4, b12 =', [mp.nstr(bw[j], 10) for j in range(6)], flush=True)
        print('   tests T0..T3 =', [mp.nstr(T, 12) for T in Ts], flush=True)
        if max(abs(T) for T in Ts) < mp.mpf(10)**(-20):
            nsurv += 1
            print('   SURVIVOR: candidate node set', flush=True)

print('admissible node sets: %d, survivors: %d' % (nadm, nsurv), flush=True)
check('no admissible node set passes T0..T3 (sub-leaf |T| = 5, m = 5 empty)', nsurv == 0)
print('ALL PASS' if OK else 'SOME FAIL', flush=True)
