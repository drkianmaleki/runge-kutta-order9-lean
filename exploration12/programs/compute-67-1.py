# Proposed by claude-fable-5-2 in session 67 of fable_math_run.py, 2026-12-11 14:29.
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

# ---------------- Part A: rows 5 and 6 (Theorem 67A) ----------------
x, y, a, rho, t = sp.symbols('x y a rho t')
E = [a*x**k + rho*x**(k+1)/(k+1) - y**(k+1)/(k+1) for k in (1, 2, 3)]
s = sp.solve(E[:2], [a, rho], dict=True)[0]
out("A1: a_65 = y^2 (y-x)/x^2", zero(s[a] - y**2*(y - x)/x**2))
out("A2: g_6/g_5 = y^2 (3x-2y)/x^3", zero(s[rho] - y**2*(3*x - 2*y)/x**3))
r3 = sp.factor(sp.simplify(E[2].subs(s)))
print("  k = 3 residual:", r3, flush=True)
out("A3: k = 3 residual = -y^2 (y-x)^2/4", zero(r3 + y**2*(y - x)**2/4))
M = sp.Matrix([[x**k, x**(k+1)/(k+1), y**(k+1)/(k+1)] for k in (1, 2, 3)])
d = sp.factor(M.det())
print("  det(delta_x, I^x, I^y) on t*P_2 =", d, flush=True)
out("A4: det = -x^4 y^2 (y-x)^2/24", zero(d + x**4*y**2*(y - x)**2/24))
phi = t*(t - x)*(t - x/2)
out("A5: kernel cubic: I^x = 0 and I^y = y^2 (y-x)^2/4",
    zero(sp.integrate(phi, (t, 0, x))) and zero(sp.integrate(phi, (t, 0, y)) - y**2*(y - x)**2/4))
out("A6: delta_x, I^x independent on t*P_2 (minor -x^4/6)",
    zero(M[0, 0]*M[1, 1] - M[1, 0]*M[0, 1] + x**4/6))

# ---------------- Part B: exact random instances ----------------
def instance(seed):
    random.seed(seed)
    def rnd():
        while True:
            v = R(random.randint(-9, 9), random.randint(1, 7))
            if v != 0:
                return v
    while True:
        c = [rnd(), rnd(), rnd()]
        if len(set(c)) < 3:
            continue
        x0, g5 = rnd(), rnd()
        Vm = sp.Matrix(3, 3, lambda k, j: c[j]**(k + 1))
        rhs = sp.Matrix([x0**(k + 2)/((k + 2)*g5) for k in range(3)])
        chi = list(Vm.LUsolve(rhs))
        if all(v != 0 for v in chi):
            break
    Pp = [sp.prod([c[j] - c[l] for l in range(3) if l != j]) for j in range(3)]
    tau = [1/(chi[j]*Pp[j]) for j in range(3)]
    a5 = [g5*v for v in chi]
    ok = sum(a5[j]*tau[j] for j in range(3)) == 0
    ok = ok and sum(a5[j]*c[j]*tau[j] for j in range(3)) == 0
    ok = ok and all(sum(a5[j]*c[j]**k for j in range(3)) == x0**(k + 1)/R(k + 1) for k in (1, 2, 3))
    yy = sp.symbols('yy')
    rows = [[tau[0], tau[1], tau[2], 0, 0],
            [c[0]*tau[0], c[1]*tau[1], c[2]*tau[2], 0, 0]]
    for k in (1, 2, 3):
        rows.append([c[0]**k, c[1]**k, c[2]**k, x0**k, yy**(k + 1)/R(k + 1)])
    Aug = sp.Matrix(rows)
    det = sp.Poly(sp.expand(Aug.det()), yy)
    if det.is_zero:
        return False
    target = sp.Poly(sp.expand(det.LC()*yy**2*(yy - x0)**2), yy)
    ok = ok and det == target
    ok = ok and Aug[:, :4].rank() == 4
    u = sp.symbols('u0:4')
    for yv in (x0, R(0)):
        eqs = [sum(Aug[i, j]*u[j] for j in range(4)) - Aug[i, 4].subs(yy, yv) for i in range(5)]
        sol = sp.solve(eqs, u, dict=True)
        if len(sol) != 1 or any(v not in sol[0] for v in u):
            return False
        got = [sol[0][v] for v in u]
        want = (a5 + [R(0)]) if yv == x0 else [R(0)]*4
        ok = ok and all(sp.simplify(got[j] - want[j]) == 0 for j in range(4))
    return ok
out("B: row 6 solvable only for c_6 in {0, c_5}; then row 6 = row 5 or the zero row (seeds 1..4)",
    all(instance(sd) for sd in (1, 2, 3, 4)))

# ---------------- Part C: Lemma 67.2 ----------------
W, Y, V, b2, a12, q = sp.symbols('W Y V b2 a12 q')
s2 = sp.solve([a12*W - b2*Y**2/2 + q*W**2/2,
               a12*W**2 - b2*Y**3/3 + q*W**3/3], [a12, q], dict=True)[0]
out("C1: q = b2 Y^2 (3W-2Y)/W^3", zero(s2[q] - b2*Y**2*(3*W - 2*Y)/W**3))
out("C2: a12 = b2 Y^2 (Y-W)/W^2", zero(s2[a12] - b2*Y**2*(Y - W)/W**2))
al = sp.simplify(s2[a12]/((W - Y)*s2[q]))
out("C3: alpha = W/(2Y-3W)", zero(al - W/(2*Y - 3*W)))
th = sp.simplify((s2[a12]*W**3 - b2*Y**4/4 + s2[q]*W**4/4)/(s2[q]*(Y - W)))
out("C4: theta~ = (Y-W) W^3/(4(2Y-3W))", zero(th - (Y - W)*W**3/(4*(2*Y - 3*W))))
qt = sp.simplify(s2[q]/b2)
M4 = sp.Matrix([[W, Y, -V**2/2, W**2/2],
                [W**2, Y**2, -V**3/3, W**3/3],
                [W**3, Y**3, -V**4/4, W**4/4 + (W - V)*th],
                [1, qt, 0, -al*(W - V)]])
d4 = sp.factor(sp.simplify(M4.det()))
print("  det (K_3 weighted) =", d4, flush=True)
out("C5: det = W^2 Y V^2 (Y-W)(W-V)(Y-V)^2/(4(2Y-3W))",
    zero(d4 - W**2*Y*V**2*(Y - W)*(W - V)*(Y - V)**2/(4*(2*Y - 3*W))))
out("C5': det = -9 at (W,Y,V) = (1,2,3)", d4.subs({W: 1, Y: 2, V: 3}) == -9)
M3 = M4[:, [0, 1, 3]]
m124 = sp.simplify(M3[[0, 1, 3], :].det())
m123 = sp.simplify(M3[[0, 1, 2], :].det())
Vs = sp.solve(sp.numer(sp.together(m124)), V)
Vstar = Y*(2*Y - W)/(3*W)
out("C6: K_3 zero-weight: eigen relation gives V = Y(2Y-W)/(3W)",
    len(Vs) == 1 and zero(Vs[0] - Vstar))
res = sp.factor(sp.simplify(m123.subs(V, Vstar)))
print("  minor(1,2,3) at V*:", res, flush=True)
out("C7: minor = W^3 Y^2 (Y-W)(2W-Y)/12, so Y = 2W",
    zero(res - W**3*Y**2*(Y - W)*(2*W - Y)/12))
out("C8: at Y = 2W, V* = Y", zero(Vstar.subs(Y, 2*W) - 2*W))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
