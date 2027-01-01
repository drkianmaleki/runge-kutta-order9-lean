# Proposed by claude-fable-5-2 in session 65 of fable_math_run.py, 2026-12-11 13:56.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from sympy import Rational as R

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t = sp.symbols('t')
X, W, Y, V = sp.symbols('X W Y V')
r = sp.symbols('r1:4')
phi = sum(r[j]*(1 - t)**(j + 1) for j in range(3))      # general element of Q

def row(expr):
    e = sp.expand(expr)
    return sp.Matrix([[e.coeff(r[j]) for j in range(3)]])
def dl(x): return row(phi.subs(t, 1 - x))
def In(x): return row(sp.integrate(phi, (t, 1 - x, 1)))
ell = row(sp.Poly(sp.expand(phi), t).coeff_monomial(t**3))
def same(a, b): return sp.simplify(a - b) == 0
def det3(a, b, c): return sp.factor(sp.Matrix.vstack(a, b, c).det())

out("coordinates: delta = (x,x^2,x^3), I = (x^2/2,x^3/3,x^4/4), ell = (0,0,-1)",
    list(dl(X)) == [X, X**2, X**3] and
    all(same(u, v) for u, v in zip(In(X), [X**2/2, X**3/3, X**4/4])) and
    list(ell) == [0, 0, -1])

# (I1) delta_x and I_w never proportional
M = sp.Matrix.vstack(dl(X), In(W))
m12 = sp.factor(M[0, 0]*M[1, 1] - M[0, 1]*M[1, 0])
m23 = sp.factor(M[0, 1]*M[1, 2] - M[0, 2]*M[1, 1])
out("(I1) minors: X W^2 (2W-3X)/6 and X^2 W^3 (3W-4X)/12",
    same(m12, X*W**2*(2*W - 3*X)/6) and same(m23, X**2*W**3*(3*W - 4*X)/12))
out("(I1) 2W = 3X and 3W = 4X only at X = W = 0",
    sp.solve([2*W - 3*X, 3*W - 4*X], [X, W], dict=True) == [{X: 0, W: 0}])

# (I2), (I3), (I4)
out("(I2) det(delta_X, delta_Y, ell) = -X Y (Y - X)",
    same(det3(dl(X), dl(Y), ell), -X*Y*(Y - X)))
out("(I3) det(delta_X, I_W, ell) = -X W^2 (2W - 3X)/6",
    same(det3(dl(X), In(W), ell), -X*W**2*(2*W - 3*X)/6))
out("(I3) det(delta_X, I_X, ell) = X^4/6", same(det3(dl(X), In(X), ell), X**4/6))
d4 = det3(dl(W), In(W), In(Y))
c4 = sp.simplify(d4/(W**4*Y**2*(Y - W)**2))
print("  det(delta_W, I_W, I_Y) =", d4, flush=True)
out("(I4) det(delta_W, I_W, I_Y) = const * W^4 Y^2 (Y-W)^2, const != 0",
    c4.is_number and c4 != 0)

# 65A Step 4: X*Delta_s - Delta_{s^2} has eps-coefficient b11 X^3/6 and no pi_T part
out("65A Step 4: X I_X(s) - I_X(s^2) = X^3/6 and X delta_X(s) - delta_X(s^2) = 0",
    same(X*In(X)[0] - In(X)[1], X**3/6) and same(X*dl(X)[0] - dl(X)[1], 0))

# 65A Step 5: b11 k = (2 sigma/X) h - sigma pi_T from (*) with y = -beta sigma/b11
b11, sig = sp.symbols('b11 sigma')
beta = b11*X**2/2
out("65A Step 5: b11*s/beta = 2 sigma/X with s = sigma X", same(b11*(sig*X)/beta, 2*sig/X))

# 65C Step 3: I_Y = lam (delta_W - mu ell)
lam, mu = sp.symbols('lam mu')
eqs = list(In(Y) - lam*(dl(W) - mu*ell))
lam0 = sp.solve(eqs[0], lam)[0]
e2 = sp.factor(eqs[1].subs(lam, lam0))
print("  second coordinate after eliminating lam:", e2, flush=True)
out("65C: second coordinate forces Y = 3W/2 (factor 2Y - 3W)",
    same(e2, Y**2*(2*Y - 3*W)/6) or same(e2, -Y**2*(2*Y - 3*W)/6) or
    sp.simplify(e2/(Y**2*(2*Y - 3*W))).is_number)
Y0 = 3*W/2
lam1 = sp.simplify(lam0.subs(Y, Y0))
mu1 = sp.solve(eqs[2].subs({Y: Y0, lam: lam1}), mu)[0]
out("65C: lam = 9W/8 and mu = W^3/8", same(lam1, 9*W/8) and same(mu1, W**3/8))

# 65C Step 4
u = dl(W) - (W**3/8)*ell
v = dl(Y0)
out("65C: u = (W, W^2, 9W^3/8)", all(same(a, b) for a, b in zip(u, [W, W**2, 9*W**3/8])))
out("65C: u and v independent", sp.Matrix.vstack(u, v).rank() == 2)
dA = det3(In(W), u, v)
dB = det3(In(V), u, v)
print("  det(I_W, u, v) =", dA, "   det(I_V, u, v) =", dB, flush=True)
out("65C: det(I_W, u, v) = 3 W^7/64", same(dA, 3*W**7/64))
out("65C: det(I_V, u, v) = 3 V^2 W^3 (2V - 3W)^2/64",
    same(dB, 3*V**2*W**3*(2*V - 3*W)**2/64))

# 3.4: annihilator for m = 2 with a folded tau-class
tp, tr, t4, t5 = sp.symbols('tau_p tau_r tau_4 tau_5')
M2 = sp.Matrix([[tp, tr, 0, 0], [0, 0, t4, t5], [tp**2, tr**2, t4**2, t5**2]])
ns = M2.nullspace()
out("3.4: folded annihilator is one-dimensional", len(ns) == 1)
th = ns[0]
out("3.4: all four folded entries of theta are nonzero rational functions",
    all(sp.simplify(z) != 0 for z in th))
S = sp.simplify(th[0]*tp**2 + th[1]*tr**2)
out("3.4: triple sum of theta*tau^2 = theta_p * tau_p * (tau_p - tau_r)",
    same(S, th[0]*tp*(tp - tr)))

# 65.1: three tau-classes, moments j = 1, 2, 3
t1, t2, t3 = sp.symbols('tau_1 tau_2 tau_3')
Vd = sp.factor(sp.Matrix([[t1, t2, t3], [t1**2, t2**2, t3**2], [t1**3, t2**3, t3**3]]).det())
cV = sp.simplify(Vd/(t1*t2*t3*(t1 - t2)*(t1 - t3)*(t2 - t3)))
out("65.1: det[tau_i^j], j = 1..3, = const * tau1 tau2 tau3 * prod(differences)",
    cV.is_number and cV != 0)
# two classes, moments j = 1, 2
V2 = sp.factor(sp.Matrix([[t1, t2], [t1**2, t2**2]]).det())
out("65.1: two classes: det = tau1 tau2 (tau2 - tau1)", same(V2, t1*t2*(t2 - t1)))

# Delta_2 at a zero-weight copy and at a weighted stage directly below stage 11
a, b10 = sp.symbols('a b10')
sol_e = sp.solve(sp.Eq(-b11*X*a, -beta), a)[0]
sol_w = sp.solve(sp.Eq(-b11*X*a + b10*W**2/2, 0), a)[0]
out("Delta_2(e) = -beta gives a_{11,e} = X/2; Delta_2(10) = 0 gives a_{11,10} = b10 W^2/(2 b11 X)",
    same(sol_e, X/2) and same(sol_w, b10*W**2/(2*b11*X)))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
