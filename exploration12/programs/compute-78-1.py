# Proposed by claude-fable-5-2 in session 78 of fable_math_run.py, 2026-12-11 17:10.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from fractions import Fraction as Fr
import random

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

R = sp.Rational
u, Y, Y4, Y5, Y6, a3, a4, a5 = sp.symbols('u Y Y4 Y5 Y6 a3 a4 a5')

# ---------- A: Lemma 78.2, row 6 at node 2u ----------
e1 = Y + u*a3 + 2*u*(a4 + a5) - 2*u**2                       # stage order 2
e2 = u**2*a3 + 4*u**2*(a4 + a5) - R(8, 3)*u**3 + R(2, 3)*u*Y  # A c^2
e3 = u**2*a3/2 - 2*u**2*a4 + a5*Y5 + u*Y                      # x*(Aq - (u-c)q)
e4 = u**3*a3 + 8*u**3*(a4 + a5) - 4*u**4                      # level 4
so = sp.solve([e2, e4], [a3, a4], dict=True)[0]
out("A1 stage order 2 is implied by the A c^2 and level-4 equations",
    sp.simplify(e1.subs(so)) == 0)
out("A2 the Aq equation reduces to a_65 (Y_5 + 2u^2) = 0",
    sp.simplify(e3.subs(so) - a5*(Y5 + 2*u**2)) == 0)
r3 = so[a3].subs(a5, 0); r4 = so[a4].subs(a5, 0)
out("A3 family: a_i3 = 4u/3 - 4Y/(3u), a_i4 = u/3 + Y/(6u)",
    sp.simplify(r3 - (4*u/3 - 4*Y/(3*u))) == 0 and
    sp.simplify(r4 - (u/3 + Y/(6*u))) == 0)
out("A4 row 4 is the member Y = -2u^2 (a_43 = 4u, a_44 = 0)",
    sp.simplify(r3.subs(Y, -2*u**2) - 4*u) == 0 and
    sp.simplify(r4.subs(Y, -2*u**2)) == 0)
lam = [Y5 - Y6, Y6 - Y4, Y4 - Y5]; Ys = [Y4, Y5, Y6]
out("A5 rho_0: zero sum, kills Y, and rho_0.(Y^2) = -(Y4-Y5)(Y5-Y6)(Y6-Y4)",
    sp.expand(sum(lam)) == 0 and
    sp.expand(sum(l*y for l, y in zip(lam, Ys))) == 0 and
    sp.expand(sum(l*y**2 for l, y in zip(lam, Ys))
              + (Y4 - Y5)*(Y5 - Y6)*(Y6 - Y4)) == 0)

# ---------- B: Lemma 78.1 on synthetic exact tableaux ----------
def matvec(A, v):
    return [sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(v))]
def had(p, q_):
    return [a*b for a, b in zip(p, q_)]
def dot(p, q_):
    return sum(a*b for a, b in zip(p, q_))

def synth(seed):
    rnd = random.Random(seed)
    def r():
        while True:
            val = Fr(rnd.randint(-9, 9), rnd.randint(1, 9))
            if val != 0:
                return val
    s = 8
    A = [[Fr(0)]*s for _ in range(s)]
    A[1][0] = r()
    for i in (2, 3):
        for j in range(i):
            A[i][j] = r()
    c = [sum(A[i]) for i in range(4)]
    n = r()
    for i in (4, 5):
        A[i][2] = r(); A[i][3] = r()
        A[i][1] = (n*n/2 - A[i][2]*c[2] - A[i][3]*c[3])/c[1]
        A[i][0] = n - A[i][1] - A[i][2] - A[i][3]
    while True:
        al = r()
        if al != 1:
            break
    be = 1 - al
    for j in range(4):
        A[6][j] = al*A[4][j] + be*A[5][j]
    for j in range(7):
        A[7][j] = r()
    rho = [Fr(0)]*s
    rho[4] = al; rho[5] = be; rho[6] = Fr(-1)
    return A, rho, n

for seed in (1, 2, 3):
    A, rho, n = synth(seed)
    s = len(A)
    one = [Fr(1)]*s
    c = matvec(A, one)
    tau = [x - y*y/2 for x, y in zip(matvec(A, c), c)]
    pre = (c[4] == c[5] == c[6] == n and tau[4] == tau[5] == tau[6] == 0
           and sum(rho) == 0
           and all(sum(rho[i]*A[i][j] for i in range(s)) == 0 for j in range(s))
           and A[4] != A[5])
    out("B%d.0 preconditions: one node, tau = 0, zero sum, rho A = 0" % seed, pre)
    M = {0: [one]}; Fd = {}
    for d in range(1, 7):
        Fd[d] = [matvec(A, w) for w in M[d - 1]]
        M[d] = [had(xv, yv) for f in range(1, d + 1)
                for xv in Fd[f] for yv in M[d - f]]
    cnt = sum(len(M[d]) for d in range(6))
    bad = sum(1 for d in range(6) for vec in M[d] if dot(rho, vec) != 0)
    print("  seed", seed, ": monomials of degree <= 5:", cnt,
          "; not killed:", bad, flush=True)
    out("B%d.1 rho kills every expression of degree <= 5" % seed, bad == 0)
    Ac2 = matvec(A, had(c, c))
    v6 = dot(rho, had(Ac2, Ac2))
    alive6 = sum(1 for vec in M[6] if dot(rho, vec) != 0)
    print("  degree 6: rho.(A c^2)^2 =", v6, "; monomials not killed:", alive6,
          "of", len(M[6]), flush=True)
    out("B%d.2 rho does not kill A(c^2)*A(c^2) (so rho is not in N_6)" % seed,
        v6 != 0)

# ---------- C: Proposition 78C(iv) ----------
n1, n2, n3, n4, t = sp.symbols('n1 n2 n3 n4 t')
Pi = (t - n1)*(t - n2)*(t - n3)*(t - n4)
dPi = sp.diff(Pi, t)
tot = sum(1/(nn*dPi.subs(t, nn)) for nn in (n1, n2, n3, n4)) + 1/Pi.subs(t, 0)
out("C1 sum_n 1/(n Pi'(n)) = -1/Pi(0)", sp.simplify(tot) == 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
