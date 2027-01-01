# Proposed by claude-fable-5-2 in session 46 of fable_math_run.py, 2026-12-10 17:36.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, mpmath as mp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
Z = lambda e: sp.cancel(sp.together(e)) == 0
t, p, r, q, Zs, z = sp.symbols('t p r q Zs z')
q0, q1, q2 = sp.symbols('q0 q1 q2')
B7, B8, B9, B10, a = sp.symbols('B7 B8 B9 B10 a')
k7, k8, a97, a107, a98, a108 = sp.symbols('k7 k8 a97 a107 a98 a108')
v, w, y = 1 - p, 1 - r, 1 - q
h, D = p - r, 3*p - 2*r
Phi = (t - 1)**2*(q0 + q1*t + q2*t**2)
F = lambda x: Phi.subs(t, x)
dF = lambda x: sp.diff(Phi, t).subs(t, x)
co = lambda e: [sp.cancel(sp.diff(e, s)) for s in (q0, q1, q2)]
lam = r**2*D/p**3

# ---------- A: the basis (A, B, E), (Tay), column 9
Mabe = sp.Matrix([co(F(v)), co(dF(v)), co(q2)])
check('A1 A, B, E form a basis: det^2 = p^8', Z(Mabe.det()**2 - p**8))
Minv = Mabe.inv()
abe = lambda f: [sp.cancel(x) for x in (sp.Matrix([co(f)])*Minv)]
eq3 = lambda c1, c2: all(Z(x1 - x2) for x1, x2 in zip(c1, c2))
tay = lambda c: [(1 - c)**2*(3*p - 2*(1 - c))/p**3,
                 (c - v)*(1 - c)**2/p**2, (c - v)**2*(1 - c)**2]
check('A2 (Tay) at a general node', eq3(abe(F(y)), tay(y)))
st0 = -p/D
k90 = lam*a*B9/B10
w40 = h*p**3*B10/(4*a*D)
a1090 = st0*h*k90/a
e9 = B10*a1090*dF(v) + B9*F(w) - k90*(B10/a*F(v) + 4*w40*h*q2)
check('A3 column 9 is solved by the stated s, k(9), w_4, a_{10,9}',
      all(Z(c_) for c_ in co(e9)))

# ---------- B: column 8
Mt = lambda c: F(v) + (c - v)*p/D*(dF(v) + h*p**2*q2)
L = dF(w) - lam*dF(v)
Ltar = [-2*h*r/p**3*x for x in (3, p + r, -p**3*(2*r - p))]
check('B1 L in the basis (A, B, E)', eq3(abe(L), Ltar))
e8 = (B9*a98*dF(w) + B10*a108*dF(v) + B8*F(y)
      - k8*(B10/a*F(v) + 4*w40*(y - v)*q2))
K8 = k90*a98 + a*a108 - st0*(y - v)*k8
a108s = sp.solve(K8, a108)[0]
check('B2 reduced form (*) of column 8',
      Z(e8.subs(a108, a108s) - (a98*B9*L + B8*F(y) - k8*B10/a*Mt(y))))
check('B3 M~_w = Phi(w)/lambda', Z(Mt(w) - F(w)/lam))
sub0 = {q2: 1, q1: -(y + v - p/2), q0: y*(v - p/2)}
check('B4 Phi_0 kills Phi(y) and M~_y',
      Z(F(y).subs(sub0)) and Z(Mt(y).subs(sub0)))
check('B5 L(Phi_0) = -3 r (q - r)(p - r)',
      Z(L.subs(sub0) + 3*r*(q - r)*(p - r)))
rows = co(e8) + [K8]
unk = [a98, a108, k8, B8]
M8 = sp.Matrix([[sp.diff(e_, u) for u in unk] for e_ in rows])
num = sp.numer(sp.together(sp.cancel(M8.det())))
fl = sp.factor_list(num)[1]
allowed = [p, r, q, p - r, p - q, D, B9, B10, a]
good, mult = (num != 0), 0
for f, m_ in fl:
    if Z(f - (q - r)) or Z(f + (q - r)):
        mult = m_
    elif not any(Z(f - g) or Z(f + g) for g in allowed):
        good = False
        print('   unexpected factor:', f, flush=True)
check('B6 column-8 determinant: factors p, r, q, p-r, p-q, D, weights, '
      'and (q - r) with multiplicity %d' % mult, good and mult >= 1)

def minors(c1, c2):
    ms = [sp.expand(sp.numer(sp.together(c1[i]*c2[j] - c1[j]*c2[i])))
          for i, j in ((0, 1), (0, 2), (1, 2))]
    return [m_ for m_ in ms if m_ != 0]

G0 = sp.groebner(minors(abe(Mt(y)), abe(F(y)))
                 + [1 - Zs*p*q*D*(p - q)*(q - r)],
                 Zs, q, r, p, order='grevlex')
check('B7 M~_c prop. to Phi(c) only for c in {v, w}', G0.exprs == [1])

# ---------- C: the T-case, r = 2p
sat = 1 - Zs*p*r*(p - r)*D
G1 = sp.groebner(minors(abe(L), abe(Mt(y))) + [sat],
                 Zs, q, r, p, order='grevlex')
check('C1 L prop. to M~_y forces r = 2p and q = r',
      G1.contains(r - 2*p) and G1.contains(q - r))
G2 = sp.groebner(minors(abe(L), abe(F(w))) + [sat],
                 Zs, r, p, order='grevlex')
check('C2 L prop. to Phi(w) forces r = 2p', G2.contains(r - 2*p))
check('C3 at r = 2p: L = (12/p) M~_w = -(3/p) Phi(w), lambda = -4, s = 1',
      Z((L - 12/p*Mt(w)).subs(r, 2*p)) and Z((L + 3/p*F(w)).subs(r, 2*p))
      and Z(lam.subs(r, 2*p) + 4) and Z(st0.subs(r, 2*p) - 1))
G3 = sp.groebner(minors(abe(L), abe(F(v))) + [sat],
                 Zs, r, p, order='grevlex')
check('C4 L is never prop. to Phi(v)', G3.exprs == [1])
s2 = {r: 2*p, q: 2*p}
s8 = {a98: p*B10*k8/(12*a*B9), a108: -2*p*k8/(3*a), B8: 0}
check('C5 T-case solution of column 8, and a_{10,9}, w_4 at r = 2p',
      all(Z(c_.subs(s8).subs(s2)) for c_ in co(e8))
      and Z(K8.subs(s8).subs(s2))
      and Z(a1090.subs(s2) - 4*p*B9/B10)
      and Z(w40.subs(s2) - p**3*B10/(4*a)))
# column 7 (b^_8 = 0, so a_87 drops out; q is now 1 - c_7)
e7 = (B9*a97*dF(w) + B10*a107*dF(v) + B7*F(y)
      - k7*(B10/a*F(v) + 4*w40*(y - v)*q2)).subs(r, 2*p)
sol7 = sp.solve(co(e7), [a97, a107, k7], dict=True)
check('C6 column 7: one solution, with the stated k(7) and a_97',
      len(sol7) == 1
      and Z(sol7[0][k7]*B10/a - B7*q**2*(2*p - q)/p**3)
      and Z(sol7[0][a97] - B7*q**2*(q - p)/(12*p**2*B9)))

# ---------- D: the candidate node systems of Corollary 46C
mp.mp.dps = 40
pi3 = 7*z**3 - 3*z
pi4 = 21*z**4 - 14*z**2 + 1
wt = lambda f: sp.integrate(sp.expand((1 - z**2)*f), (z, -1, 1))
check('D1 pi_3, pi_4 orthogonal to lower degrees for the weight t(1-t)',
      all(wt(pi3*z**i) == 0 for i in range(3))
      and all(wt(pi4*z**i) == 0 for i in range(4)))
Np = sp.expand(pi4.subs(z, 2*p - 1)*pi3.subs(z, 4*p - 1)
               - pi3.subs(z, 2*p - 1)*pi4.subs(z, 4*p - 1))
Qp = sp.Poly(sp.cancel(Np/p), p)
check('D2 Q is a sextic in p', Np.subs(p, 0) == 0 and Qp.degree() == 6)
print('   Q(p) =', sp.factor(Qp.as_expr()), flush=True)

tol = mp.mpf(10)**(-25)
P3 = lambda x: 7*x**3 - 3*x
P4 = lambda x: 21*x**4 - 14*x**2 + 1
found = []
proots = mp.polyroots([mp.mpf(int(c_)) for c_ in Qp.all_coeffs()],
                      maxsteps=500, extraprec=400)
for rt in proots:
    if abs(mp.im(rt)) > tol:
        continue
    p0 = mp.re(rt)
    tag = '   p = ' + mp.nstr(p0, 12)
    if abs(P3(2*p0 - 1)) < tol:
        print(tag, ': pi_3 vanishes at the node, skipped', flush=True)
        continue
    a0 = -P4(2*p0 - 1)/P3(2*p0 - 1)
    try:
        zs = mp.polyroots([21, 7*a0, -14, -3*a0, 1],
                          maxsteps=500, extraprec=400)
    except Exception:
        print(tag, ': node polynomial has a multiple root, skipped', flush=True)
        continue
    if any(abs(mp.im(x)) > tol for x in zs):
        print(tag, ': complex companion nodes, not admissible', flush=True)
        continue
    sn = sorted((mp.re(x) + 1)/2 for x in zs)
    X = [mp.mpf(0)] + [1 - s_ for s_ in sn] + [mp.mpf(1)]
    if min(abs(X[i] - X[j]) for i in range(6) for j in range(i)) < mp.mpf(10)**(-10):
        print(tag, ': coincident nodes, not admissible', flush=True)
        continue
    V = mp.matrix(6, 6)
    for m_ in range(6):
        for i in range(6):
            V[m_, i] = X[i]**m_ if m_ else mp.mpf(1)
    Bw = mp.lu_solve(V, mp.matrix([mp.mpf(1)/(m_ + 1) for m_ in range(6)]))
    res = max(abs(sum(Bw[i]*X[i]**m_ for i in range(6)) - mp.mpf(1)/(m_ + 1))
              for m_ in (6, 7, 8))
    hit = (min(abs(s_ - p0) for s_ in sn) < mp.mpf(10)**(-15)
           and min(abs(s_ - 2*p0) for s_ in sn) < mp.mpf(10)**(-15))
    check('D3 p = %s: nodes contain p and 2p, quadrature exact to degree 8'
          % mp.nstr(p0, 12), hit and res < mp.mpf(10)**(-20))
    print('     s-nodes         :', [mp.nstr(s_, 12) for s_ in sn], flush=True)
    print('     t-nodes 0,..,1  :', [mp.nstr(x, 12) for x in X], flush=True)
    print('     weights         :', [mp.nstr(Bw[i], 12) for i in range(6)], flush=True)
    found.append(p0)
check('D4 the two candidates expected from the AF table occur (p = 0.29818, 0.80904)',
      all(any(abs(x - e_) < 1e-4 for x in found) for e_ in (0.29818, 0.80904)))
print('   real roots p with four real distinct nodes:',
      [mp.nstr(x, 15) for x in found], flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
