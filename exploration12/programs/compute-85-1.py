# Proposed by claude-fable-5-2 in session 85 of fable_math_run.py, 2026-12-16 09:26.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf, sqrt as msqrt

mp.dps = 80
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, u = sp.symbols('t u')
R = sp.Rational
def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(x, y):
    return sum((2*k + 1)*sp.legendre(k, 2*x - 1)*sp.legendre(k, 2*y - 1) for k in range(5))
a = 2*u
eps = 126*D(1 - a)
Uh = sp.expand(K4(t, a) - eps*630*D(t))
Q1 = sp.expand(sp.cancel(Uh/(t - 1)))
out("S0 Q1 = Uhat/(t-1) is a cubic in t",
    sp.expand(Q1*(t - 1) - Uh) == 0 and sp.Poly(Q1, t).degree() <= 3)
Q1c = [sp.Poly(Q1, t).coeff_monomial(t**k) for k in range(4)]
sub = lambda v: sp.expand(Q1.subs(t, v))
E2 = sp.expand(sub(a) + 4*sub(u))
E3 = sp.expand(126*sp.diff(t*D(t), t).subs(t, a)*sub(0) + 5*sub(a))
e3 = sp.Poly(E3, u)
out("S1 E3 is a nonzero polynomial; E3(1/4) = -225/16",
    (not e3.is_zero) and E3.subs(u, R(1, 4)) == R(-225, 16))
print("E3 degree:", e3.degree(), flush=True)

def q2m(r):
    r = sp.Rational(r)
    return mpf(int(r.p))/mpf(int(r.q))
def ev(expr, uu):
    s = mpf(0)
    for c in sp.Poly(expr, u).all_coeffs():
        s = s*uu + q2m(c)
    return s
def Dm(z): return z**4 - mpf(20)/9*z**3 + mpf(5)/3*z**2 - mpf(10)/21*z + mpf(5)/126
def pmul(p, q):
    r = [mpf(0)]*(len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x*y
    return r
def pval(p, z):
    s = mpf(0)
    for c in reversed(p):
        s = s*z + c
    return s
def pint(p): return sum(c/(k + 1) for k, c in enumerate(p))
def from_roots(rs):
    p = [mpf(1)]
    for r_ in rs:
        p = pmul(p, [-r_, mpf(1)])
    return p
def lag_weights(xs):
    ws = []
    for i in range(len(xs)):
        num = from_roots(xs[:i] + xs[i + 1:])
        ws.append(pint(num)/pval(num, xs[i]))
    return ws
def consistent(M, r):
    m, n = len(M), len(M[0])
    Aug = []
    for i in range(m):
        sc = max(abs(v) for v in M[i])
        if sc == 0:
            sc = mpf(1)
        Aug.append([v/sc for v in M[i]] + [r[i]/sc])
    rk = 0
    for k in range(min(m, n)):
        best, bi, bj = mpf(0), -1, -1
        for i in range(k, m):
            for j in range(k, n):
                if abs(Aug[i][j]) > best:
                    best, bi, bj = abs(Aug[i][j]), i, j
        if best < mpf('1e-45'):
            break
        Aug[k], Aug[bi] = Aug[bi], Aug[k]
        for row in Aug:
            row[k], row[bj] = row[bj], row[k]
        for i in range(k + 1, m):
            f = Aug[i][k]/Aug[k][k]
            if f != 0:
                for j in range(k, n + 1):
                    Aug[i][j] -= f*Aug[k][j]
        rk += 1
    res = max([abs(Aug[i][n]) for i in range(rk, m)] + [mpf(0)])
    return rk, res

small = mpf('1e-25'); tiny = mpf('1e-40')
sane1 = True; sane2 = True
surv = 0; inconcl = 0; survN1 = 0; tested = 0

roots = []
for f, _ in sp.factor_list(e3.as_expr(), u)[1]:
    pf = sp.Poly(f, u)
    if pf.degree() > 0:
        for r_ in pf.real_roots():
            roots.append(mpf(str(sp.N(r_, 75))))
print("real roots of E3:", [mp.nstr(v, 20) for v in roots], flush=True)

for uu in roots:
    print("u =", mp.nstr(uu, 30), flush=True)
    aa = 2*uu
    q = [ev(c, uu) for c in Q1c]
    Qv = lambda z: pval(q, z)
    if min(abs(uu), abs(aa - 1), abs(Dm(aa)), abs(Qv(0)), abs(Qv(uu))) < small:
        print("   inadmissible (u = 0, 2u = 1, D(2u) = 0, or Q1 vanishes at 0 or u)", flush=True)
        continue
    if abs(ev(E2, uu)) < small:
        print("   E2(u) = 0: this is the case q_5 = 0, decided by Script CI", flush=True)
        continue
    if abs(Qv(1)) < small:
        print("   Q1(1) = 0: b_12 not fixed; NOT DECIDED here", flush=True)
        inconcl += 1
        continue
    epsv = 126*Dm(1 - aa)
    B = epsv/Qv(0)
    kh = uu**2/(2*Qv(uu))
    Yh = [kh*c for c in q]
    P = [mpf(0), mpf(0), mpf(1), -1/(2*uu)]
    Yv = lambda z: pval(Yh, z)
    Pv = lambda z: pval(P, z)
    piv = lambda z: z*(z - uu)*(z - aa)
    x0, x1, x2, x3 = [Yh[k] - P[k] for k in range(4)]
    qa = x3; qb = x2 + x3*uu; qc = x1 + uu*qb
    disc = qb**2 - 4*qa*qc
    if abs(qa) < small or disc < small:
        print("   c_6, c_7 not real and distinct: dead", flush=True)
        continue
    c6 = (-qb - msqrt(disc))/(2*qa); c7 = (-qb + msqrt(disc))/(2*qa)
    nu = 2*uu**4/(15*Dm(aa))
    G1 = [0, 0, 0, 2*uu**2/3, -3*uu/4, mpf(1)/5]
    tD = [0, mpf(5)/126, -mpf(10)/21, mpf(5)/3, -mpf(20)/9, 1]
    Nn = [mpf(G1[k]) + nu*tD[k] for k in range(6)]
    w3 = Nn[5]; w2 = Nn[4] + aa*w3; w1 = Nn[3] + aa*w2; w0 = Nn[2] + aa*w1
    th = w0/x0
    f3, f2, f1 = w3 - th*x3, w2 - th*x2, w1 - th*x1
    l1 = f3; l0 = f2 + aa*f3
    lam = lambda z: aa*(l1*z + l0)
    Theta = lambda z: pval(Nn, z) + (z - aa)*lam(z)*Pv(z)
    den = uu/2 - th - aa*l1
    if abs(den) < small:
        print("   no c_8: dead", flush=True)
        continue
    c8 = aa*l0/den
    base = [mpf(0), uu, aa, c6, c7, c8]
    if min(abs(base[i] - base[j]) for i in range(6) for j in range(i)) < small or abs(c8 - 1) < small:
        print("   node clash among 0, u, 2u, c_6, c_7, c_8 (or c_8 = 1): dead", flush=True)
        continue
    z8 = (uu/2)*(c8 - aa)*(Yv(c8) - Pv(c8))
    s1 = max(abs(Theta(uu)), abs(Theta(c6)), abs(Theta(c7)),
             abs(pval(Nn, c8) + (c8 - aa)*lam(c8)*Yv(c8) - c8*z8))
    sane1 = sane1 and s1 < tiny
    print("   c_6, c_7, c_8 =", mp.nstr(c6, 20), mp.nstr(c7, 20), mp.nstr(c8, 20),
          " sanity J1:", mp.nstr(s1, 3), flush=True)
    w1T = (pint(q) - 1/(aa - 1) - epsv)/Qv(1)
    Pi5 = from_roots([uu, aa, c6, c7, c8])
    J = [pint(pmul(pmul([mpf(-1), mpf(1)], Pi5), [mpf(0)]*k + [mpf(1)])) for k in range(3)]
    L = [pint(pmul(pmul([mpf(0), mpf(1)], Pi5), [mpf(0)]*k + [mpf(1)])) for k in range(3)]
    P0, P1 = pval(Pi5, 0), pval(Pi5, 1)
    # variant (N1)
    nN = J[2 - 0] if False else None
    I1 = pint(pmul([mpf(0), mpf(-1), mpf(1)], Pi5))
    I2 = pint(pmul([mpf(0), mpf(0), mpf(-1), mpf(1)], Pi5))
    if abs(I1) > small:
        nn = I2/I1
        xs8 = [mpf(0), uu, aa, c6, c7, c8, nn, mpf(1)]
        if min(abs(xs8[i] - xs8[j]) for i in range(8) for j in range(i)) > small:
            gap = lag_weights(xs8)[0] - B
            print("   (N1): n =", mp.nstr(nn, 20), " w_0 - B(u) =", mp.nstr(gap, 10), flush=True)
            if abs(gap) < mpf('1e-20'):
                survN1 += 1
        else:
            print("   (N1): node clash: dead", flush=True)
    else:
        print("   (N1): no node n: dead", flush=True)
    # main case
    m11, m12, r1 = J[1], -(J[0] + B*P0), J[2]
    m21, m22, r2 = L[1] - w1T*P1, w1T*P1 - L[0], L[2] - w1T*P1
    det = m11*m22 - m12*m21
    if abs(det) < small:
        print("   (W0),(W1) singular: NOT DECIDED here", flush=True)
        inconcl += 1
        continue
    s_ = (r1*m22 - m12*r2)/det; p_ = (m11*r2 - r1*m21)/det
    d2 = s_**2 - 4*p_
    if d2 < small:
        print("   n_1, n_2 not real and distinct (disc =", mp.nstr(d2, 8), "): dead", flush=True)
        continue
    n1 = (s_ - msqrt(d2))/2; n2 = (s_ + msqrt(d2))/2
    xs = [mpf(0), uu, aa, c6, c7, c8, n1, n2, mpf(1)]
    if min(abs(xs[i] - xs[j]) for i in range(9) for j in range(i)) < small:
        print("   n_1, n_2 =", mp.nstr(n1, 20), mp.nstr(n2, 20), ": node clash: dead", flush=True)
        continue
    ws = lag_weights(xs)
    Y4 = -2*uu**2; Ya = Yv(aa)
    cw = ws[2]*(aa - 1)*(Y4 - Ya)/kh
    if abs(1 + cw) < small:
        print("   no Y_5: dead", flush=True)
        continue
    Y5 = (Ya - Y4 + cw*Ya)/(1 + cw)
    if min(abs(Y5), abs(Y5 - Y4), abs(Y5 - Ya)) < small or min(abs(w) for w in ws) < small:
        print("   degenerate (Y_5 in {0, Y_4, Yhat(2u)} or a zero rule weight): dead", flush=True)
        continue
    b4 = kh*Y5/((Y4 - Y5)*(aa - 1)*(Y4 - Ya))
    b5 = -kh*Y4/((Y4 - Y5)*(aa - 1)*(Y5 - Ya))
    s2 = max(abs(ws[0] - B), abs(ws[8] - w1T), abs(b4 + b5 - ws[2]))
    sane2 = sane2 and s2 < tiny
    print("   n_1, n_2 =", mp.nstr(n1, 20), mp.nstr(n2, 20), " Y_5 =", mp.nstr(Y5, 15),
          " weights:", [mp.nstr(w, 8) for w in ws], " sanity J2:", mp.nstr(s2, 3), flush=True)
    for e in (9, 10):
        tops = [s for s in (9, 10, 11) if s != e]
        for (i0, i1) in ((6, 7), (7, 6)):
            tested += 1
            c = {1: mpf(0), 3: uu, 4: aa, 5: aa, 6: c6, 7: c7, 8: c8, e: mpf(0),
                 tops[0]: xs[i0], tops[1]: xs[i1], 12: mpf(1)}
            b = {1: ws[0], 3: ws[1], 4: b4, 5: b5, 6: ws[3], 7: ws[4], 8: ws[5], e: mpf(0),
                 tops[0]: ws[i0], tops[1]: ws[i1], 12: ws[8]}
            simple = [3, 6, 7, 8] + tops
            Y = {i: Yv(c[i]) for i in simple}
            Y[4] = Y4; Y[5] = Y5; Y[12] = mpf(0)
            S = [sum(b[i]*Y[i]**k/c[i] for i in simple + [4, 5]) for k in (1, 2, 3)]
            tag = "   e = %d, c_%d = n_%d:" % (e, tops[0], i0 - 5)
            if abs(S[1]) < small or abs(S[2]) < small or abs(Y[11]) < small:
                print(tag, "S_2 S_3 = 0 or Y_11 = 0: dead", flush=True)
                continue
            Y[e] = S[2]/S[1]
            kap = c[11]*(1 - c[11])**2/(2*Y[11])
            D2 = {j: kap*b[j]*Y[j]/c[j] for j in range(6, 12) if j != e}
            D2[e] = -kap*S[1]/Y[e]
            D21 = -D2[e] - kap*S[0]
            zeta = {j: (uu/2)*(c[j] - aa)*(Y[j] - Pv(c[j])) for j in range(6, 13)}
            known = {(7, 6): mpf(0),
                     (8, 6): zeta[8]*(c7 - c8)/((c7 - c6)*piv(c6)),
                     (8, 7): zeta[8]*(c8 - c6)/((c7 - c6)*piv(c7))}
            idx = {}
            for i in range(9, 13):
                for j in range(6, i):
                    idx[(i, j)] = len(idx)
            M = []; rr = []
            for i in range(9, 13):
                rhs3 = (zeta[i], c[i]*zeta[i], pval(Nn, c[i]) + (c[i] - aa)*lam(c[i])*Y[i])
                for kind in range(3):
                    row = [mpf(0)]*18
                    for j in range(6, i):
                        pj = piv(c[j])
                        row[idx[(i, j)]] = (pj, zeta[j] + c[j]*pj, c[j]*pj)[kind]
                    M.append(row); rr.append(rhs3[kind])
            for j in range(6, 12):
                for kind in range(2):
                    row = [mpf(0)]*18
                    rhs = b[j]*(1 - c[j]) if kind == 0 else b[j]*(1 - c[j]**2)/2 + D2[j]
                    for i in range(j + 1, 13):
                        coef = b[i] if kind == 0 else b[i]*c[i]
                        if (i, j) in known:
                            rhs -= coef*known[(i, j)]
                        else:
                            row[idx[(i, j)]] = coef
                    M.append(row); rr.append(rhs)
            rk, res = consistent(M, rr)
            verdict = "dead" if res > mpf('1e-20') else ("SURVIVOR" if res < tiny else "INCONCLUSIVE")
            if verdict == "SURVIVOR":
                surv += 1
            if verdict == "INCONCLUSIVE":
                inconcl += 1
            print(tag, "Y_e =", mp.nstr(Y[e], 12), " Delta_2(1)/kappa^ =", mp.nstr(D21/kap, 12),
                  " rank", rk, " residual", mp.nstr(res, 6), "->", verdict, flush=True)

out("J1 row equations of 85.1 reproduce Theta(u) = Theta(c_6) = Theta(c_7) = 0 and row 8 [80 digits]", sane1)
out("J2 scalars of 85.2: w_0 = B(u), w_1 = w_1*, b_4 + b_5 = w_a [80 digits]", sane2)
out("J3 no (u, e, assignment) has a consistent 24x18 system [roots exact, test at 80 digits]",
    surv == 0 and inconcl == 0)
out("J4 variant (N1): w_0 = B(u) fails at every root [80 digits]", survN1 == 0)
print("RESULT: assignments tested:", tested, " survivors:", surv, " inconclusive:", inconcl,
      " (N1) survivors:", survN1, flush=True)
print("VERDICT: (Xak7-0B) is empty" if (ok_all and surv == 0 and inconcl == 0 and survN1 == 0)
      else "VERDICT: (Xak7-0B) NOT closed by this script", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
