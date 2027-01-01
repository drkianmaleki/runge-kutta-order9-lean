# Proposed by claude-fable-5-2 in session 75 of fable_math_run.py, 2026-12-11 16:23.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

R = sp.Rational
def dl(W):                      # delta_W on the basis s, s^2, s^3
    return sp.Matrix([[W, W**2, W**3]])
def J(W):                       # J_W = int_0^W
    return sp.Matrix([[W**2/2, W**3/3, W**4/4]])

H, Gm, W, Y, Wp = sp.symbols('H Gm W Y Wp', nonzero=True)

# ---------- A: independence ----------
d = sp.Matrix.vstack(dl(W), J(W), J(Y)).det()
out("A1 det(delta_W, J_W, J_Y) = -W^4 Y^2 (Y-W)^2/24",
    sp.simplify(d + W**4*Y**2*(Y - W)**2/24) == 0)
m2 = sp.Matrix([[H, H**2], [H**2/2, H**3/3]]).det()
out("A2 delta_H, J_H independent (minor = -H^4/6)", sp.simplify(m2 + H**4/6) == 0)

# ---------- B: the reduced identity (I') ----------
qh, q3, b3, B, w1, w2, N, L1, L2, L3 = sp.symbols('qh q3 b3 B w1 w2 N L1 L2 L3')
mh, ma, m3, mt, mp, qa, qt, bj, qj = sp.symbols('mh ma m3 mt mp qa qt bj qj')
lam1 = -J(H)/qh
lam2 = (B*dl(H) - b3*J(Gm))/(b3*q3)
Lam = sp.Matrix([[L1, L2, L3]])
e = qh*B/(b3*q3)
Phi = (w1/qh)*dl(H) + (w2/q3)*dl(Gm) - Lam
out("B0 column t3 fixes lambda_2",
    (B*dl(H) - b3*J(Gm) - lam2*b3*q3).applyfunc(sp.simplify) == sp.zeros(1, 3))
for typ in ('U0', 'G1', 'G2'):
    if typ == 'U0':
        mu1, mu2, Wj, bt = 0, 0, W, bj
    elif typ == 'G1':
        mu1, mu2, Wj, bt = bj*qj, 0, H, bj*(1 - qj/qh)
    else:
        mu1, mu2, Wj, bt = 0, bj*qj, Gm, bj*(1 - qj/q3)
    sol = sp.solve([qh*mh + qa*ma - e*mu2 - w1*N, q3*m3 + qt*mt - w2*N], [mh, m3], dict=True)[0]
    I = (mh + ma)*dl(H) + (m3 + mt)*dl(Gm) + mp*dl(Wp) - bj*J(Wj) - (mu1*lam1 + mu2*lam2 + N*Lam)
    Ip = N*Phi + (1 - qa/qh)*ma*dl(H) + (1 - qt/q3)*mt*dl(Gm) + mp*dl(Wp) - bt*J(Wj)
    diff = (I.subs(sol) - Ip).applyfunc(sp.simplify)
    out("B reduced identity (I'), column of type " + typ, diff == sp.zeros(1, 3))

# ---------- C: the linear steps of Theorem 75A ----------
x1, x2, x3 = sp.symbols('x1 x2 x3')
s1 = sp.solve(list(x1*J(W) + x2*dl(W) - x3*J(Y)), [x1, x2, x3], dict=True)
out("C1 other node: x1 J_W + x2 delta_W = x3 J_Y forces x3 = 0",
    len(s1) == 1 and all(sp.simplify(s1[0].get(v, v)) == 0 for v in (x1, x2, x3)))
s2 = sp.solve(list(x1*J(H) + x2*dl(H) - x3*J(H)), [x1, x2], dict=True)
out("C2 same node: forces x2 = 0, x1 = x3 (no contradiction)",
    len(s2) == 1 and sp.simplify(s2[0][x2]) == 0 and sp.simplify(s2[0][x1] - x3) == 0)

# ---------- D: raw column systems at sample data ----------
Hn, Gn, W1n, W2n = R(1, 3), R(1, 2), R(3, 5), R(4, 5)
qhn, q3n, b3n, Bn = sp.Integer(1), sp.Integer(1), R(1, 5), R(2, 3)
lam1n = -J(Hn)/qhn
lam2n = (Bn*dl(Hn) - b3n*J(Gn))/(b3n*q3n)
en = qhn*Bn/(b3n*q3n)
# name: (group, q, W, b)
spec = {'h': (1, qhn, Hn, None), 't3': (2, q3n, Gn, None),
        'p1': (0, 0, W1n, R(1, 7)), 'p2': (0, 0, W2n, R(1, 9)),
        'a2': (1, 2, Hn, R(1, 11)), 'a1': (1, 3, Hn, R(1, 13)),
        't2': (2, R(5, 2), Gn, R(1, 6)), 't1': (2, R(-1, 2), Gn, R(1, 8))}

def system(order, N0):
    L = sp.symbols('L1:4'); w = sp.symbols('w1:3')
    LamN = sp.Matrix([list(L)])
    eqs, unk, first = [], list(L) + list(w), []
    for k, name in enumerate(order):
        g, qj_, Wj, bj_ = spec[name]
        Nj = N0 if k == 0 else sp.Symbol('n%d' % k)
        if k > 0:
            unk.append(Nj)
        mu1 = bj_*qj_ if g == 1 else 0
        mu2 = bj_*qj_ if g == 2 else 0
        row = -bj_*J(Wj) - mu1*lam1n - mu2*lam2n - Nj*LamN
        e1 = -en*mu2 - w[0]*Nj
        e2 = -w[1]*Nj
        for i, t in enumerate(['h', 't3'] + order[:k]):
            gt, qt_, Wt, _ = spec[t]
            m = sp.Symbol('m%d_%d' % (k, i))
            unk.append(m)
            if k == 0:
                first.append(m)
            row = row + m*dl(Wt)
            if gt == 1:
                e1 += qt_*m
            if gt == 2:
                e2 += qt_*m
        eqs += [sp.expand(z) for z in list(row) + [e1, e2]]
    return eqs, unk, first

def empty(order):
    eq0, _, first = system(order, sp.Integer(0))
    z = sp.linsolve(eq0[:5], first) == sp.S.EmptySet       # N'_v = 0 is impossible
    eq1, unk, _ = system(order, sp.Integer(1))             # scale N'_v = 1
    Gb = sp.groebner(eq1, *unk, order='grevlex')
    return z, list(Gb.exprs) == [sp.Integer(1)]

z, g = empty(['a2', 'a1'])
out("D0 control: order (a2, a1) alone is consistent", z and not g)
for order in (['p1', 'p2'], ['p1', 'a2'], ['p1', 't2'],
              ['a2', 't2'], ['a2', 'p1'], ['t2', 'a2'], ['t2', 'p1'],
              ['a2', 'a1', 't2'], ['a2', 'a1', 'p1'],
              ['t2', 't1', 'a2'], ['t2', 't1', 'p1']):
    z, g = empty(order)
    out("D raw system empty for the order h, t3, " + ", ".join(order), z and g)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
