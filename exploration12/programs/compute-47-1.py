# Proposed by claude-fable-5-2 in session 47 of fable_math_run.py, 2026-12-10 17:50.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Zr = lambda e: sp.cancel(sp.together(e)) == 0
p, q, r, t, s = sp.symbols('p q r t s')
e0, e1, e2 = sp.symbols('e0 e1 e2')
pi3 = lambda x: 7*x**3 - 3*x
pi4 = lambda x: 21*x**4 - 14*x**2 + 1

# ---------- A: identities behind 46B, re-derived
v = 1 - p
Phi = (t - 1)**2*(e0 + e1*(t - v) + e2*(t - v)**2)
dPhi = sp.diff(Phi, t)
Av, Bv, Ev = Phi.subs(t, v), dPhi.subs(t, v), e2
dc = dPhi.subs(t, 1 - r)
check('A1 (delta\') Phi\'(c) in the basis A, B, E',
      Zr(dc - r*(6*(r - p)/p**3*Av + (3*r - 2*p)/p**2*Bv
                 + 2*(p - r)*(2*r - p)*Ev)))
check('A2 column 8 at r = 2p: (p/12)Phi\'(w) - (2p/3)Phi\'(v) = Phi(v) - p^4 Phi_4',
      Zr(p/12*dc.subs(r, 2*p) - sp.Rational(2, 3)*p*Bv - (Av - p**4*Ev)))
B7, B9, K7, a97, U10 = sp.symbols('B7 B9 K7 a97 U10')
e7 = sp.expand(B9*a97*dc.subs(r, 2*p) + U10*Bv + B7*Phi.subs(t, 1 - q)
               - K7*(Av + p**3*(p - q)*Ev))
sol = sp.solve([sp.diff(e7, x_) for x_ in (e0, e1, e2)], [K7, a97, U10], dict=True)
check('A3 column 7: k(7) b10/a = b7 q^2 (2p-q)/p^3, a_97 as stated',
      len(sol) == 1 and Zr(sol[0][K7] - B7*q**2*(2*p - q)/p**3)
      and Zr(sol[0][a97] - B7*q**2*(q - p)/(12*p**2*B9)))

# ---------- the sextic
Np = sp.expand(pi4(2*p - 1)*pi3(4*p - 1) - pi3(2*p - 1)*pi4(4*p - 1))
Q6 = sp.Poly(sp.cancel(Np/p), p)
Q6e = Q6.as_expr()
check('S1 the node condition is a sextic in p', Q6.degree() == 6)
print('   sextic:', sp.factor(Q6e), flush=True)

# ---------- B: numerical test (T1) from raw definitions
mp.mp.dps = 50
tol = mp.mpf(10)**(-30)
hand = [(0.29818, 0.91978, -0.0744), (0.29818, 0.13542, 0.2541),
        (0.80904, 0.83957, 0.2271), (0.80904, 0.52537, -0.6059)]
ncases = 0
for rt in mp.polyroots([mp.mpf(int(c_)) for c_ in Q6.all_coeffs()],
                       maxsteps=500, extraprec=400):
    if abs(mp.im(rt)) > tol:
        continue
    p0 = mp.re(rt)
    tag = 'p = ' + mp.nstr(p0, 12)
    if abs(pi3(2*p0 - 1)) < tol:
        print('   ' + tag + ': pi_3 vanishes, skipped', flush=True); continue
    a0 = -pi4(2*p0 - 1)/pi3(2*p0 - 1)
    try:
        zs = mp.polyroots([21, 7*a0, -14, -3*a0, 1], maxsteps=500, extraprec=400)
    except Exception:
        print('   ' + tag + ': multiple node, skipped', flush=True); continue
    if any(abs(mp.im(x)) > tol for x in zs):
        print('   ' + tag + ': complex companions, not admissible', flush=True); continue
    sn = [(mp.re(x) + 1)/2 for x in zs]
    sn.remove(min(sn, key=lambda x: abs(x - p0)))
    sn.remove(min(sn, key=lambda x: abs(x - 2*p0)))
    for qv, qpv in ((sn[0], sn[1]), (sn[1], sn[0])):
        # stages 1, f', 7, 9, 10, 12
        X = [mp.mpf(0), 1 - qpv, 1 - qv, 1 - 2*p0, 1 - p0, mp.mpf(1)]
        if min(abs(X[i] - X[j]) for i in range(6) for j in range(i)) < mp.mpf(10)**(-12):
            print('   ' + tag + ': coincident nodes, not admissible', flush=True); continue
        V = mp.matrix(6, 6)
        for m_ in range(6):
            for i in range(6):
                V[m_, i] = X[i]**m_ if m_ else mp.mpf(1)
        Bw = mp.lu_solve(V, mp.matrix([mp.mpf(1)/(m_ + 1) for m_ in range(6)]))
        res = max(abs(sum(Bw[i]*X[i]**m_ for i in range(6)) - mp.mpf(1)/(m_ + 1))
                  for m_ in (6, 7, 8))
        dPi = lambda i: mp.fprod([X[i] - X[l] for l in range(5) if l != i])
        K = {2: Bw[2]*qv**2*(2*p0 - qv)/p0**3, 3: -4*Bw[3], 4: Bw[4]}
        Qv = {i: 1/(K[i]*dPi(i)) for i in (2, 3, 4)}
        M3 = mp.matrix([[1, X[i], X[i]**2] for i in (2, 3, 4)])
        cf = mp.lu_solve(M3, mp.matrix([Qv[i] for i in (2, 3, 4)]))
        L = X[1]
        R = cf[0]*L**2/2 + cf[1]*L**3/3 + cf[2]*L**4/4
        scale = abs(cf[0])*L**2/2 + abs(cf[1]*L**3)/3 + abs(cf[2])*L**4/4
        Vn = {4: pi3(2*p0 - 1), 3: -pi3(4*p0 - 1)/2,
              2: p0**2*pi3(2*qv - 1)/(qv*(2*p0 - qv))}
        rat = [Qv[i]/Vn[i] for i in (2, 3, 4)]
        Rn = R/rat[2]
        ncases += 1
        lab = tag + ', c_7 = ' + mp.nstr(X[2], 8) + ', c_f\' = ' + mp.nstr(X[1], 8)
        print('   ' + lab + ': (T1) = ' + mp.nstr(Rn, 12) + '  relative '
              + mp.nstr(R/scale, 6) + '  quadrature residual ' + mp.nstr(res, 3), flush=True)
        check('B1 (T1) is not zero at ' + lab,
              res < mp.mpf(10)**(-25) and abs(R/scale) > mp.mpf(10)**(-8))
        check('B2 Lemma 47.3: raw Q-values proportional to the pi_3 formula',
              max(abs(x/rat[0] - 1) for x in rat) < mp.mpf(10)**(-25))
        for hp, h7, hv in hand:
            if abs(p0 - hp) < 1e-4 and abs(X[2] - h7) < 1e-4:
                check('B3 hand value %.4f reproduced' % hv, abs(Rn - hv) < 2e-3)
check('B4 at least one admissible case was tested', ncases >= 1)

# ---------- C: exact decision by a gcd with the sextic
zp, z2, zq = 2*p - 1, 4*p - 1, 2*q - 1
Ppq = sp.expand(pi4(zq)*pi3(zp) - pi3(zq)*pi4(zp))
m3, r3 = sp.div(Ppq, q - p, q)
m2, r2 = sp.div(sp.expand(m3), q - 2*p, q)
m2 = sp.expand(m2)
check('C1 companions: quartic = (q-p)(q-2p) m2 modulo the sextic',
      sp.expand(r3) == 0 and sp.rem(sp.expand(r2), Q6e, p) == 0
      and sp.Poly(m2, q).degree() == 2)
cop = lambda e: sp.gcd(sp.Poly(sp.expand(e), p), Q6).degree() == 0
check('C2 nondegenerate at every root: pi_3 != 0, companions not in {0, 1, p, 2p}',
      cop(sp.Poly(m2, q).LC()) and cop(pi3(zp)) and cop(pi3(z2)) and cop(p)
      and all(cop(m2.subs(q, x_)) for x_ in (0, 1, p, 2*p)))
a0s = -pi4(zp)/pi3(zp)
qq = 2 - a0s/6 - 3*p - q
xs = [p, 2*p, q]
Vs = [pi3(zp), -pi3(z2)/2, p**2*pi3(zq)/(q*(2*p - q))]
Qt = sum(Vs[i]*sp.prod([(s - xs[l])/(xs[i] - xs[l]) for l in range(3) if l != i])
         for i in range(3))
L2 = sp.cancel(sp.diff(Qt, s, 2)/2)
L1 = sp.cancel(sp.diff(Qt, s).subs(s, 0))
L0 = sp.cancel(Qt.subs(s, 0))
F = lambda x_: L0*x_ + (L1 - L0)*x_**2/2 + (L2 - L1)*x_**3/3 - L2*x_**4/4
num, den = sp.fraction(sp.cancel(sp.together(F(1) - F(qq))))
num = sp.expand(num)
print('   numerator of (T1): degree', sp.Poly(num, q).degree(), 'in q,',
      sp.Poly(num, p).degree(), 'in p', flush=True)
R1 = sp.prem(num, m2, q)
cfs = [sp.rem(sp.expand(c_), Q6e, p) for c_ in sp.Poly(R1, q).all_coeffs()]
R1r = sp.expand(sum(c_*q**(len(cfs) - 1 - i) for i, c_ in enumerate(cfs)))
check('C3 (T1) is not identically zero on the node variety', R1r != 0)
G = sp.rem(sp.expand(sp.resultant(m2, R1r, q)), Q6e, p)
g = sp.gcd(sp.Poly(G, p), Q6)
print('   gcd with the sextic:', g.as_expr(), flush=True)
check('C4 (T1) fails at every root of the sextic, both assignments: gcd has degree 0',
      G != 0 and g.degree() == 0)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
