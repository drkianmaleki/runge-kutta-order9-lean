# Proposed by claude-fable-5-2 in session 54 of fable_math_run.py, 2026-12-11 10:43.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import mpmath as mp

OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# polynomials: coefficient lists, highest degree first
def padd(p, q):
    n = max(len(p), len(q))
    p = [mp.mpf(0)]*(n-len(p)) + list(p)
    q = [mp.mpf(0)]*(n-len(q)) + list(q)
    return [x+z for x, z in zip(p, q)]
def psc(c, p): return [c*x for x in p]
def psub(p, q): return padd(p, psc(-1, q))
def pmul(p, q):
    r = [mp.mpf(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, z in enumerate(q): r[i+j] += x*z
    return r
def pv(p, x):
    r = mp.mpf(0)
    for c in p: r = r*x + c
    return r
def defl(p, r):
    out = [p[0]]
    for c in p[1:]: out.append(c + out[-1]*r)
    return out[:-1], out[-1]
def strip(p, roots):
    res = mp.mpf(0)
    for r in roots:
        p, rem = defl(p, r); res += abs(rem)
    return p, res
def lag(xs, ys):
    tot = [mp.mpf(0)]
    for i, xi in enumerate(xs):
        num = [mp.mpf(1)]; den = mp.mpf(1)
        for j, xj in enumerate(xs):
            if j != i: num = pmul(num, [1, -xj]); den *= (xi - xj)
        tot = padd(tot, psc(ys[i]/den, num))
    return tot
def size(p): return sum(abs(c) for c in p)

def pipeline(u0, y0, b12_tab, n_tab, dps, tag):
    mp.mp.dps = dps
    q = mp.mpf
    tol = q(10)**(-(dps-20))
    Dc = [q(1), -q(20)/9, q(5)/3, -q(10)/21, q(5)/126]
    D = lambda t: pv(Dc, t)
    G = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4):
            G[i, j] = q(1)/(i+j+2) - q(1)/(i+j+3)
    Gi = mp.inverse(G)
    K3 = lambda s, t: sum(Gi[i, j]*s**i*t**j for i in range(4) for j in range(4))
    F2 = lambda u, y: 8*u**4*D(y) - D(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)
    sol = mp.findroot(lambda u, y: (K3(y, 2*u), F2(u, y)), (q(u0), q(y0)), tol=tol)
    u, y = sol[0], sol[1]; a = 2*u
    check(tag+' (u,y) agree with Appendix 4',
          abs(u-q(u0)) < 1e-12 and abs(y-q(y0)) < 1e-12)
    C = 168*u**3 - 112*u**2 + 21*u - 1
    check(tag+' K3(1,2u) = 120 C(u)', abs(K3(1, a) - 120*C) < tol)
    check(tag+' b12 agrees with Appendix 4',
          abs(-21*D(a)/(20*(1-a)*C) - q(b12_tab)) < 1e-9)
    cub = [sum(Gi[i, j]*a**j for j in range(4)) for i in (3, 2, 1, 0)]
    quo, rem = defl(cub, y)
    check(tag+' (t-y) divides K3(t,2u)', abs(rem) < tol*size(cub))
    k = psc(1/quo[0], quo)                       # monic quadratic
    t1 = [q(1), q(0)]
    Yh = psc(u/(2*pv(k, u)), pmul(k, t1))        # Lemma 54.1
    P = [-1/(2*u), q(1), q(0), q(0)]
    rho = psub(Yh, P)
    lin, res = strip(rho, [0, u])
    check(tag+' rho = e t (t-u)(t-n)', res < tol*size(rho))
    check(tag+' n agrees with Appendix 4', abs(-lin[1]/lin[0] - q(n_tab)) < 1e-9)
    zeta = psc(u/2, pmul([1, -a], rho))
    # Remark 54.3
    W = pmul(pmul([1, -a], [1, -y]), k)
    sq = mp.sqrt(k[1]**2 - 4*k[2])
    vals = []
    for r in [a, y, (-k[1]+sq)/2, (-k[1]-sq)/2]:
        cq, _ = defl(W, r)
        J = sum(cq[i]*(q(1)/(5-i) - q(1)/(6-i)) for i in range(4))
        vals.append(pv(Dc, r)*J)
    check(tag+' Remark 54.3: D(r)J(r) equal on the four roots of W',
          max(abs(v-vals[0]) for v in vals) < tol)
    # level 5: row 8
    Gm = lambda m: [q(1)/(m+4), -3*u/(m+3), 2*u**2/(m+2)] + [q(0)]*(m+2)
    tD = pmul(Dc, t1)
    G1, G2 = Gm(1), Gm(2)
    nu5 = -pv(G1, a)/(a*D(a))
    Lu = -2*(pv(G1, u) + nu5*u*D(u))/(u**2*(u-a))
    Ly = u*y/2
    lam1 = (Ly-Lu)/(y-u); lam0 = Lu - lam1*u
    H = padd(padd(G1, pmul(pmul([1, -a], [lam1, lam0]), Yh)), psc(nu5, tD))
    Xi1 = psub(H, psc(y, zeta))
    lin, res = strip(Xi1, [0, u, a, y])
    check(tag+' Xi1 vanishes at 0,u,a,y', res < tol*size(Xi1))
    check(tag+' Xi1 has degree 5', abs(lin[0]) > 1e-12)
    c8 = -lin[1]/lin[0]
    Y8, z8, pi8 = pv(Yh, c8), pv(zeta, c8), c8*(c8-u)*(c8-a)
    check(tag+' Yhat(c*) and pi(c*) nonzero', abs(Y8) > 1e-12 and abs(pi8) > 1e-12)
    # level 6, (E_2)
    h2a = -pv(G2, a)/(a*D(a))
    w2y = u*y**2*(y-a)/2
    h2y = -(pv(G2, y) + w2y*pv(P, y))/(y*D(y))
    h2 = lag([a, y], [h2a, h2y])
    w2u = -2*(pv(G2, u) + pv(h2, u)*u*D(u))/u**2
    w2c = (y**2*z8 - pv(G2, c8) - pv(h2, c8)*c8*D(c8))/Y8
    w2 = lag([a, y, u, c8], [0, w2y, w2u, w2c])
    Xi2 = padd(padd(G2, pmul(w2, Yh)), pmul(h2, tD))
    Xi2 = padd(Xi2, padd(psc(-(y+c8), H), psc(y*c8, zeta)))
    lin, res = strip(Xi2, [0, u, a, y, c8])
    check(tag+' Xi2 vanishes at 0,u,a,y,c*', res < tol*size(Xi2))
    check(tag+' Xi2 has degree 6', abs(lin[0]) > 1e-12)
    c2 = -lin[1]/lin[0]
    # level 6, (F_1)
    eta = -y**2*(y-a)**2/(8*u*D(y))
    wby = -y*(y-a)**2/4
    wbu = 2*eta*D(u)
    L8 = z8/(2*u)*(-y*(y-a) + 4*(c8-y)*(y-u))
    wbc = (L8 - eta*(c8-a)*c8*D(c8))/Y8
    wb = lag([a, y, u, c8], [0, wby, wbu, wbc])
    Ap = psc(1/(c8-y), psub(H, psc(y, zeta)))
    Sp = psc(1/(c8-y), psub(psc(c8, zeta), H))
    T1 = psc(-y*(y-a)/(2*u), Sp)
    T2 = psc(2*(y-u)/u, psub(psub(pmul(zeta, t1), H), psc(z8/pi8, Ap)))
    T3 = psc((c8-u)*(c8-a)*Y8/pi8, Ap)
    Psi = psub(padd(padd(T1, T2), T3),
               padd(pmul(wb, Yh), psc(eta, pmul([1, -a], tD))))
    lin, res = strip(Psi, [0, u, a, y, c8])
    check(tag+' Psi vanishes at 0,u,a,y,c*', res < tol*size(Psi))
    check(tag+' Psi has degree 6', abs(lin[0]) > 1e-12)
    c3 = -lin[1]/lin[0]
    return c8, c2, c3, u, y, pv(k, c8), pv(k, c2)

PAIRS = [('0.232705638291241', '1.33618959076265', '0.06307800709', '2.63332220506'),
         ('0.441617116131536', '0.358927336423818', '0.03310541792', '0.259557357653')]
for idx, pr in enumerate(PAIRS, 1):
    lo = pipeline(*pr, 60, 'pair %d dps 60:' % idx)
    hi = pipeline(*pr, 100, 'pair %d dps 100:' % idx)
    mp.mp.dps = 100
    check('pair %d: roots stable between dps 60 and dps 100' % idx,
          max(abs(lo[j]-hi[j]) for j in range(3)) < mp.mpf(10)**(-30))
    c8, c2, c3, u, y, k8, k2 = hi
    print('pair %d: c*   =' % idx, mp.nstr(c8, 30), flush=True)
    print('pair %d: c**  =' % idx, mp.nstr(c2, 30), flush=True)
    print("pair %d: c''' =" % idx, mp.nstr(c3, 30), flush=True)
    print('pair %d: k(c*), k(c**) =' % idx, mp.nstr(k8, 12), mp.nstr(k2, 12), flush=True)
    nodes = [mp.mpf(0), u, 2*u, y, mp.mpf(1), c8, c2]
    sep = min(abs(nodes[i]-nodes[j]) for i in range(7) for j in range(i))
    print('pair %d: min node distance in {0,u,2u,y,1,c*,c**} =' % idx,
          mp.nstr(sep, 12), flush=True)
    diff = abs(c2 - c3)
    verdict = 'EMPTY (row 9 inconsistent)' if diff > mp.mpf(10)**(-20) else \
              'SURVIVES row 9 (go to row 10)'
    print("RESULT pair %d: |c** - c'''| = %s ; %s" % (idx, mp.nstr(diff, 12), verdict),
          flush=True)
print('ALL PASS' if OK else 'SOME FAIL', flush=True)
