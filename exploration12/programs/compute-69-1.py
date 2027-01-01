# Proposed by claude-fable-5-2 in session 69 of fable_math_run.py, 2026-12-11 14:58.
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
def rnd(nz=False):
    while True:
        v = R(random.randint(-9, 9), random.randint(1, 7))
        if v != 0 or not nz:
            return v

# ---------- A: Theorem 69A(c) ----------
def E3(cs, tau):
    return sp.Matrix(len(cs), 6, lambda i, j: [1, cs[i], cs[i]**2, cs[i]**3, tau[i], cs[i]*tau[i]][j])

def test_r5(seed, zero_node):
    random.seed(seed)
    while True:
        c = [rnd(True), rnd(), rnd()]
        if zero_node:
            c[1] = R(0)
        if len(set(c)) == 3 and (zero_node or 0 not in c):
            break
    tau = [R(0)] + [rnd(True) for _ in range(3)]
    return E3([R(0)] + c, tau).rank() == 4

def test_r6(seed, control):
    random.seed(seed)
    while True:
        c = [rnd(True), rnd(True), rnd(True)]
        x, g = rnd(True), rnd(True)
        if len(set(c)) < 3:
            continue
        Mv = sp.Matrix(3, 3, lambda k, j: c[j]**(k + 1))
        if control:
            rhs = sp.Matrix([x**(k + 1) for k in range(3)])
        else:
            rhs = sp.Matrix([x**(k + 2)/((k + 2)*g) for k in range(3)])
        u = Mv.solve(rhs)
        if all(ui != 0 for ui in u):
            break
    def Pi(j):
        p = R(1)
        for i in range(3):
            if i != j:
                p *= (c[j] - c[i])
        return p
    tau = [R(0)] + [1/(u[j]*Pi(j)) for j in range(3)] + [R(0)]
    return E3([R(0)] + c + [x], tau).rank() == (4 if control else 5)

out("A1: r = 5, E_3 has rank 4 on stages 1..4 (also with a T-node at 0)",
    all(test_r5(sd, zn) for sd in range(1, 6) for zn in (False, True)))
out("A2: r = 6, E_3 has rank 5 on stages 1..5 when row 5 has stage order 4",
    all(test_r6(sd, False) for sd in range(1, 9)))
out("A3: control, rank 4 when S is proportional to (x, x^2, x^3)",
    all(test_r6(sd, True) for sd in range(1, 5)))

# ---------- B: position 9 ----------
W, Y, V = sp.symbols('W Y V')
be1, be2, a12, rho = sp.symbols('beta1 beta2 a12 rho')
e = [be1*a12*W**j - be2*Y**(j + 1)/(j + 1) + rho*be1*W**(j + 1)/(j + 1) for j in (1, 2, 3)]
sol = sp.solve(e[:2], [a12, rho], dict=True)[0]
out("B1: q = beta2 Y^2 (3W-2Y)/W^3", zero(be1*sol[rho] - be2*Y**2*(3*W - 2*Y)/W**3))
out("B2: beta1 a12 = beta2 Y^2 (Y-W)/W^2", zero(be1*sol[a12] - be2*Y**2*(Y - W)/W**2))
thn = sp.simplify(e[2].subs(sol)/(sol[rho]*(W - Y)*be1))
out("B3: khat1*theta/beta1 = (Y-W) W^3/(4(3W-2Y))", zero(thn - (Y - W)*W**3/(4*(3*W - 2*Y))))
alpha = sp.simplify(sol[a12]/((W - Y)*sol[rho]))
out("B4: alpha = W/(2Y-3W)", zero(alpha - W/(2*Y - 3*W)))

# ---------- C: position 8 in T ----------
thn = (Y - W)*W**3/(4*(3*W - 2*Y))
alpha = W/(2*Y - 3*W)
qb = Y**2*(3*W - 2*Y)/W**3
M3 = sp.Matrix([[W, Y, W**2/2],
                [W**2, Y**2, W**3/3],
                [W**3, Y**3, W**4/4 - (W - V)*thn],
                [1, qb, -alpha*(W - V)]])
m123 = sp.together(M3.extract([0, 1, 2], [0, 1, 2]).det())
m124 = sp.together(M3.extract([0, 1, 3], [0, 1, 2]).det())
Vs = sp.solve(sp.numer(m124), V)
print("  V from minor(1,2,4):", Vs, flush=True)
out("C1: minor(1,2,4) fixes V uniquely", len(Vs) == 1)
ex = sp.factor(sp.together(m123.subs(V, Vs[0])))
print("  minor(1,2,3) at that V:", ex, flush=True)
def only_factors(expr, allowed):
    cst, facs = sp.factor_list(sp.expand(sp.numer(sp.together(expr))))
    good = cst != 0
    for f, _ in facs:
        good = good and any(sp.simplify(f/a).is_number for a in allowed)
    return good
out("C2: its numerator has only the factors W, Y, Y-W, 3W-2Y, Y-2W",
    only_factors(ex, [W, Y, Y - W, 3*W - 2*Y, Y - 2*W]))
out("C3: it vanishes at Y = 2W, and there V = 2W",
    zero(ex.subs(Y, 2*W)) and zero(Vs[0].subs(Y, 2*W) - 2*W))
brace = ((2*Y - W)*(3*W - 2*Y) - 3*(W - V)*(Y - W))*(V*(W - 2*Y) + 3*W*Y) \
        - (4*V*(Y + W) - 6*W*Y - 3*V**2)*(3*W*(W - V) - (Y + W)*(3*W - 2*Y))
out("C4: brace = 9 W (W-V)(Y-V)^2", sp.expand(brace - 9*W*(W - V)*(Y - V)**2) == 0)

# ---------- D: position 8 off T ----------
M4 = M3.row_join(sp.Matrix([-V**2/2, -V**3/3, -V**4/4, 0]))
d4 = sp.factor(sp.together(M4.det()))
print("  det(position 8 off T) =", d4, flush=True)
exp4 = W**2*Y*V**2*(Y - W)*(W - V)*(Y - V)**2/(4*(3*W - 2*Y))
out("D: det = +-W^2 Y V^2 (Y-W)(W-V)(Y-V)^2/(4(3W-2Y))", zero(d4**2 - exp4**2))

# ---------- E: Radau facts ----------
t = sp.symbols('t')
Dq = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
res = sp.resultant(Dq, Dq.subs(t, 2*t), t)
print("  Res(D(t), D(2t)) =", res, flush=True)
out("E1: Res(D(t), D(2t)) != 0", res != 0)
out("E2: (t-1) D(1-t) is orthogonal to P_3",
    all(sp.integrate(sp.expand((t - 1)*Dq.subs(t, 1 - t)*t**j), (t, 0, 1)) == 0 for j in range(4)))
out("E3: D has four roots in (0,1)", sp.Poly(Dq, t).count_roots(0, 1) == 4)

# ---------- INFO: node sets for (X5-0) ----------
a0, a1, a2, a3 = sp.symbols('a0:4')
qq = t**4 + a3*t**3 + a2*t**2 + a1*t + a0
s = sp.solve([sp.integrate(sp.expand(t*(1 - t)*qq*t**j), (t, 0, 1)) for j in range(3)],
             [a0, a1, a2], dict=True)[0]
qq = sp.expand(qq.subs(s))
e1 = sp.expand(qq.subs(t, 1 - W))
e2 = sp.expand(qq.subs(t, 1 - 2*W))
el = sp.factor(sp.resultant(e1, e2, a3))
print("  INFO eliminant in W:", el, flush=True)
w = sp.symbols('w')
BI = 4704*w**6 - 17640*w**5 + 26852*w**4 - 21098*w**3 + 8932*w**2 - 1897*w + 152
BIW = sp.expand(BI.subs(w, 1 - W))
print("  INFO BI's sextic (w = 1 - W) divides it:",
      sp.rem(sp.expand(sp.numer(sp.together(el))), BIW, W) == 0, flush=True)
for r0 in sp.Poly(BIW, W).nroots(n=30):
    if abs(sp.im(r0)) < 1e-20:
        Wv = sp.re(r0)
        a3v = sp.solve(e1.subs(W, Wv), a3)[0]
        nodes = sp.Poly(qq.subs(a3, a3v), t).nroots(n=20)
        print("  INFO W =", sp.N(Wv, 15), " roots of the quartic:",
              [sp.N(zz, 12) for zz in nodes], flush=True)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
