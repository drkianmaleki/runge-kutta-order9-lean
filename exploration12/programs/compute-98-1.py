# Proposed by claude-fable-5-2 in session 98 of fable_math_run.py, 2026-12-16 12:39.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
R = sp.Rational
t, v, w, c, b11, a = sp.symbols('t v w c b11 a')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

phis = (t - 1)*(t - w)*(t - (1 + w)/2)
out("X1 int_v^1 phi* = -(v-1)^2 (v-w)^2/4; phi*(w) = phi*(1) = 0",
    sp.expand(sp.integrate(phis, (t, v, 1)) + (v - 1)**2*(v - w)**2/4) == 0
    and sp.expand(phis.subs(t, w)) == 0 and sp.expand(phis.subs(t, 1)) == 0)

phi1 = (t - 1)*(t - (1 + 2*w)/3)
out("X2 phi_1: int_w^1 phi_1 = 0, phi_1(1) = 0, phi_1(w) = (1-w)^2/3, phi_1 = t^2 - (2(2+w)/3) t + const",
    sp.expand(sp.integrate(phi1, (t, w, 1))) == 0 and phi1.subs(t, 1) == 0
    and sp.expand(phi1.subs(t, w) - (1 - w)**2/3) == 0
    and sp.expand(phi1 - (t**2 - R(2, 3)*(2 + w)*t + (1 + 2*w)/3)) == 0)

D2_11 = b11*(1 - w) - b11*(1 - w**2)/2          # uses b12 a_{12,11} = b11 (1-w)
D3_11 = b11*(1 - w) - b11*(1 - w**3)/3
D2_j = b11*a*(w - 1); D3_j = b11*a*(w**2 - 1)    # zero-weight stage j above w_3, a = a_{11,j}
nu1_j = D3_j - R(2, 3)*(2 + w)*D2_j
thp = 3*(w - c)/(1 - w)                          # c = c_10
out("X3 Delta_2(11) = b11 (1-w)^2/2; nu_1(11) = 0; nu_1(j) = b11 a (1-w)^2/3; "
    "Delta_2(11) a = (3/2) nu_1(j); (c_10 - w) Delta_2(10) = theta' nu_1(10)",
    sp.expand(D2_11 - b11*(1 - w)**2/2) == 0
    and sp.expand(D3_11 - R(2, 3)*(2 + w)*D2_11) == 0
    and sp.expand(nu1_j - b11*a*(1 - w)**2/3) == 0
    and sp.expand(D2_11*a - R(3, 2)*nu1_j) == 0
    and sp.simplify((c - w)*D2_j - thp*nu1_j) == 0)

I0 = sp.integrate((t - 1)*(t - w), (t, c, 1))
I1 = sp.integrate((t - 1)**2*(t - w), (t, c, 1))
out("X4 97B(c): int_c^1 (t-1)(t-w) = 0 iff w = (1+2c)/3; int_c^1 (t-1)^2 (t-w) = 0 iff w = (1+3c)/4 (for c != 1)",
    sp.expand(I0.subs(w, (1 + 2*c)/3)) == 0 and sp.expand(I1.subs(w, (1 + 3*c)/4)) == 0
    and sp.simplify(I1.subs(w, (1 + c)/2)) != 0
    and sp.factor(sp.resultant(sp.cancel(I0/(1 - c)**2), sp.cancel(I1/(1 - c)**3), w)).subs(c, R(1, 3)) != 0)

random.seed(98)
def rq():
    while True:
        z = R(random.randint(-9, 9), random.randint(1, 7))
        if z != 0:
            return z
good = True
for trial in range(8):
    u = rq()
    for variant in (0, 1):                       # 0: T = {2}; 1: T = {2, t}, t the last stage of Z'
        nodes = [rq(), u, 2*u, rq(), rq(), rq()] # stages 2, 3, 4, f, g, g'
        ind = [1, 0, 0, 0, 0, 0]
        if variant == 1:
            ind = [1, 0, 0, 0, 0, 1]; nodes[5] = nodes[0]
        eta = [0] + [rq() for _ in range(5)]     # eta_2 = 0, eta_3 eta_4 != 0
        V = sp.Matrix([ind, eta, [nodes[i]*eta[i] for i in range(6)]])
        ns = V.nullspace()
        Nm = sp.Matrix.hstack(*ns).T             # rows: Ann_{Z'}(D_4)
        good = good and V.rank() == 3 and len(ns) == 3 \
            and Nm[:, 3:6].rank() == 3 and Nm[:, 4:6].rank() == 2 and Nm[:, 5:6].rank() == 1
out("X5 98.1(b): Ann_{Z'}(D_4) restricted to X_0 = {f, g, g'} has rank 3, to two of them rank 2 "
    "(8 random rational cases, T = {2} and T = {2,t})", good)

print("VERDICT: all checks exact; this script checks algebra only and decides no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
