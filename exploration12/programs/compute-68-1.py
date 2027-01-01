# Proposed by claude-fable-5-2 in session 68 of fable_math_run.py, 2026-12-11 14:45.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

# ---------- A: Lemma 56.1 in the basis (1-t)^j of Q ----------
W, Y = sp.symbols('W Y')
M = sp.Matrix([[W, W**2, W**3],
               [W**2/2, W**3/3, W**4/4],
               [Y**2/2, Y**3/3, Y**4/4]])
d = sp.factor(M.det())
print("  det(delta_w, I_w, I_y) =", d, flush=True)
out("A: det = -W^4 Y^2 (Y-W)^2/24", zero(d + W**4*Y**2*(Y - W)**2/24))

# ---------- B: top values under D(1) ----------
c = sp.symbols('c')
out("B1: Delta_2(top) = b (1-c)^2/2", zero((1 - c) - (1 - c**2)/2 - (1 - c)**2/2))
out("B2: Delta_3(top) = b (1-c)^2 (2+c)/3", zero((1 - c) - (1 - c**3)/3 - (1 - c)**2*(2 + c)/3))
b10, b11, b12, a1110, a1210, c10, c11 = sp.symbols('b10 b11 b12 a1110 a1210 c10 c11')
s = sp.solve(b11*a1110 + b12*a1210 - b10*(1 - c10), a1210)[0]
D2 = b11*c11*a1110 + b12*s - b10*(1 - c10**2)/2
out("B3: Delta_2(10) = b10 (1-c10)^2/2 - b11 (1-c11) a_{11,10}",
    zero(D2 - (b10*(1 - c10)**2/2 - b11*(1 - c11)*a1110)))

# ---------- C: no 5-node degree-8 rule through 0 and 1 ----------
t = sp.symbols('t')
G = sp.Matrix(4, 4, lambda i, j: sp.integrate(t*(1 - t)*t**(i + j), (t, 0, 1)))
out("C: Gram matrix of t(1-t) on cubics is nonsingular", G.det() != 0)

# ---------- D: m = 2 separation ----------
t1, t2 = sp.symbols('t1 t2')
out("D: det[[t1,t1^2],[t2,t2^2]] = t1 t2 (t2-t1)",
    zero(sp.Matrix([[t1, t1**2], [t2, t2**2]]).det() - t1*t2*(t2 - t1)))

# ---------- E: R on seven stages, four node patterns ----------
def pattern_test(groups, seed):
    random.seed(seed)
    vals = set()
    while len(vals) < len(groups):
        vals.add(R(random.randint(-9, 9), random.randint(1, 7)))
    vals = list(vals)
    cs = [None]*7
    for g, v in zip(groups, vals):
        for i in g:
            cs[i] = v
    nu = len(groups)
    V = sp.Matrix(5, 7, lambda k, i: cs[i]**k)
    ns = V.nullspace()
    okk = len(ns) == 7 - min(nu, 5)
    inv = all(sum(r[i]*cs[i]**5 for i in range(7)) == 0 for r in ns)
    zs = all(all(sum(r[i] for i in g) == 0 for g in groups) for r in ns)
    if nu == 5:
        okk = okk and inv and zs
    else:
        okk = okk and (not inv)
    return okk
pats = [[[0], [1], [2], [3], [4], [5], [6]],
        [[0], [1, 4], [2], [3], [5], [6]],
        [[0], [1, 4], [2, 6], [3], [5]],
        [[0], [1, 4, 6], [2], [3], [5]]]
out("E: dim R = 7 - min(nu,5); C-invariant iff nu = 5, then zero node sums",
    all(pattern_test(p, sd) for p in pats for sd in (1, 2)))

# ---------- F: fold bookkeeping of Lemma 68.2 on synthetic data ----------
def fold_test(seed):
    random.seed(seed)
    def rnd():
        return R(random.randint(-9, 9), random.randint(1, 7))
    n = 11
    T = [1, 2, 3, 4]
    classes = [[0], [5, 8], [6], [7, 10], [9]]
    vals = set()
    while len(vals) < 5:
        v = rnd()
        if v != 1:
            vals.add(v)
    vals = list(vals)
    cs = [rnd() for _ in range(n)]
    for K, v in zip(classes, vals):
        for i in K:
            cs[i] = v
    b = [R(0)]*n
    for K in classes:
        for i in K:
            x = rnd()
            b[i] = x if x != 0 else R(1)
    A = [[rnd() if j < i else R(0) for j in range(n)] for i in range(n)]
    g = [rnd() if j < 7 else R(0) for j in range(n)]
    lam = {i: R(0) for i in range(n)}
    for (mu, tt) in ((5, 8), (7, 10)):
        lam[tt] = rnd()
        row = [A[mu][j] + lam[tt]*g[j] for j in range(n)]
        for j in T:
            row[j] += rnd()
        if tt == 10:
            x = rnd()
            row[5] += x
            row[8] -= x
        A[tt] = row
    ok = True
    for j in (1, 2, 3):
        phi = lambda y: (1 - y)**j
        I = lambda y: (1 - y)**(j + 1)/R(j + 1)
        Psi = sum(b[tt]*lam[tt]*phi(cs[tt]) for tt in range(n))
        for K in classes:
            lhs = sum(sum(b[tt]*phi(cs[tt])*A[tt][i] for tt in range(n)) - b[i]*I(cs[i]) for i in K)
            rhs = -sum(b[i] for i in K)*I(cs[K[0]]) + sum(g[i] for i in K)*Psi
            for L in classes:
                rhs += sum(b[tt] for tt in L)*phi(cs[L[0]])*sum(A[L[0]][i] for i in K)
            ok = ok and (lhs == rhs)
    return ok
out("F: class sums G_K = ghat(K) Psi + class-min terms (seeds 1..4)",
    all(fold_test(sd) for sd in (1, 2, 3, 4)))

# ---------- G: dead relation on the triple {g, 10, 11} ----------
bg, x11, x10, xg, Wn = sp.symbols('bg x11 x10 xg Wn')
dead = (b11*x11 + b10*x10 - (b10 + b11)*xg)*Wn**2/2
out("G: sum Delta_2(i) a_i = 0  <=>  sum_{t in G} b_t (a_t - a_g) = 0",
    zero(dead*2/Wn**2 - (b11*(x11 - xg) + b10*(x10 - xg) + bg*(xg - xg))))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
