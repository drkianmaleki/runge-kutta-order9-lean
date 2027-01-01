# Proposed by claude-fable-5-2 in session 64 of fable_math_run.py, 2026-12-11 13:44.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t = sp.symbols('t')
W, Y, V = sp.symbols('W Y V')
r = sp.symbols('r1:4')
phi = sum(r[j]*(1 - t)**(j + 1) for j in range(3))   # general element of Q

def row(expr):
    e = sp.expand(expr)
    return sp.Matrix([[e.coeff(r[j]) for j in range(3)]])
def dl(X): return row(phi.subs(t, 1 - X))
def In(X): return row(sp.integrate(phi, (t, 1 - X, 1)))
ell = row(sp.Poly(sp.expand(phi), t).coeff_monomial(t**3))
def Z(M): return all(sp.simplify(x) == 0 for x in M)
def same(a, b): return sp.simplify(a - b) == 0

# ---- coordinates and Lemma 56.1 ----
out("delta_w = (X, X^2, X^3), I_w = (X^2/2, X^3/3, X^4/4), ell = (0, 0, -1)",
    Z(dl(W) - sp.Matrix([[W, W**2, W**3]])) and
    Z(In(W) - sp.Matrix([[W**2/2, W**3/3, W**4/4]])) and
    Z(ell - sp.Matrix([[0, 0, -1]])))
d1 = sp.Matrix.vstack(dl(W), In(W), ell).det()
out("det(delta_W, I_W, ell) = W^4/6", same(d1, W**4/6))
d2 = sp.factor(sp.Matrix.vstack(dl(W), In(W), In(Y)).det())
print("  det(delta_W, I_W, I_Y) =", d2, flush=True)
c2 = sp.simplify(d2/(W**4*Y**2*(Y - W)**2))
out("det(delta_W, I_W, I_Y) = const * W^4 Y^2 (Y-W)^2, const != 0", c2.is_number and c2 != 0)

# ---- Step 2: expansion of ell and the top constants ----
a, b, c = sp.symbols('a b c')
sol = sp.solve(list(a*dl(W) + b*In(W) + c*In(Y) - ell), [a, b, c], dict=True)[0]
out("ell = a delta_W + b I_W + c I_Y with the stated a, b, c",
    same(sol[a], 4/(W**2*(Y - W))) and
    same(sol[b], -4*(2*Y - 3*W)/(W**3*(Y - W)**2)) and
    same(sol[c], -4/(Y**2*(Y - W)**2)))
Th = -1/sol[c]                      # Theta/beta_2
p = sp.simplify(Th*sol[a])          # beta_1 a_{10,9}/beta_2
q = sp.simplify(Th*sol[b])          # ktilde_9/beta_2
al = sp.simplify(p/((W - Y)*q))     # alpha, from column 9 of kA
th = sp.simplify(Th/(q*(W - Y)))    # thetatilde
out("p = Y^2 (Y-W)/W^2", same(p, Y**2*(Y - W)/W**2))
out("q = -Y^2 (2Y-3W)/W^3", same(q, -Y**2*(2*Y - 3*W)/W**3))
out("alpha = W/(2Y-3W)", same(al, W/(2*Y - 3*W)))
out("thetatilde = (Y-W) W^3/(4(2Y-3W))", same(th, (Y - W)*W**3/(4*(2*Y - 3*W))))

# ---- Step 3: stage 8 off T ----
Rv = In(W) + (V - W)*th*ell
u1 = dl(Y) - q*dl(W)
u2 = Rv - al*(V - W)*dl(W)
Dt = sp.factor(sp.Matrix.vstack(u1, u2, In(V)).det())
print("  det(u1, u2, I_V) =", Dt, flush=True)
out("det(u1, u2, I_V) = W^2 Y (Y-W) V^2 (V-W) (Y-V)^2 / (4 (2Y-3W))",
    same(Dt, W**2*Y*(Y - W)*V**2*(V - W)*(Y - V)**2/(4*(2*Y - 3*W))))
ratio = sp.simplify(Dt*(2*Y - 3*W)/(W**2*Y*(Y - W)*V**2*(V - W)*(Y - V)**2))
out("that determinant is a nonzero constant times the stated product (sign-independent check)",
    ratio.is_number and ratio != 0)

# ---- Step 4: stage 8 in T ----
dV = sp.Matrix.vstack(dl(W), dl(Y), Rv).det()
Vs = sp.solve(sp.Eq(sp.together(dV), 0), V)
Vstar = W + (2*Y - W)*(2*Y - 3*W)/(3*(Y - W))
out("R in span(delta_W, delta_Y) has the single solution V = V*",
    len(Vs) == 1 and same(Vs[0], Vstar))
A_, B_ = sp.symbols('A_ B_')
Rs = Rv.subs(V, Vstar)
sAB = sp.solve([A_*W + B_*Y - Rs[0], A_*W**2 + B_*Y**2 - Rs[1]], [A_, B_], dict=True)[0]
out("A = W(3Y-2W)/(6(Y-W)), B = -W^3/(6Y(Y-W)), third coordinate consistent",
    same(sAB[A_], W*(3*Y - 2*W)/(6*(Y - W))) and
    same(sAB[B_], -W**3/(6*Y*(Y - W))) and
    same(sAB[A_]*W**3 + sAB[B_]*Y**3, Rs[2]))
E = sp.factor(sAB[A_] + q*sAB[B_] - al*(Vstar - W))
print("  A + qB - alpha (V* - W) =", E, flush=True)
out("eigen-row at a T-stage 8: A + qB - alpha(V*-W) = Y(Y-2W)/(3(Y-W))",
    same(E, Y*(Y - 2*W)/(3*(Y - W))))
sub = {Y: 2*W}
out("at Y = 2W: V* = 2W, alpha = 1, q = -4, thetatilde = W^3/4",
    same(Vstar.subs(sub), 2*W) and same(al.subs(sub), 1) and
    same(q.subs(sub), -4) and same(th.subs(sub), W**3/4))

# ---- Corollary 64B: no two roots of D in ratio 2:1 ----
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
res = sp.resultant(D(t), D(2*t), t)
print("  Res(D(t), D(2t)) =", res, flush=True)
out("Res(D(t), D(2t)) = 709375/26248933872 != 0", res == R(709375, 26248933872))
rts = sp.Poly(D(t), t).nroots(n=30)
out("D has four real roots in (0, 1)",
    len(rts) == 4 and all(abs(sp.im(z)) < 1e-25 and 0 < sp.re(z) < 1 for z in rts))
xs = [sp.re(z) for z in rts]
gap = min(abs(xs[i] - 2*xs[j]) for i in range(4) for j in range(4) if i != j)
print("  roots:", [sp.N(x, 12) for x in xs], "  min |xi_i - 2 xi_j| =", sp.N(gap, 8), flush=True)
out("no two roots of D are in ratio 2:1 (numerical margin > 1e-3)", gap > R(1, 1000))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
