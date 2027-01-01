# Proposed by claude-fable-5-2 in session 165 of fable_math_run.py, 2026-12-28 00:12.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
X, Y, W, xi, A9, A10, g, Xt, t, v, w, r, a = sp.symbols('X Y W xi A9 A10 gamma Xt t v w r a')
y_, w_ = 1 - Y, 1 - W
xi10 = Y**2/2; xi9 = W**2*(3*Y - 2*W)/(2*Y); beta = Y/(2*W - 3*Y)
rep("A0 beta = -xi10 W^2/(xi9 Y^2) (RA at column 9 with 141.1)", sp.simplify(beta + xi10*W**2/(xi9*Y**2)) == 0)
# (a) t = 9: r = b11(1-gamma)R(9), a = b10 a_{10,9}; Delta_2 gives a = -r/Y
e3 = -(1 + y_)*Y*a - (1 + g)*r - r*(1 + 2*y_ - 3*g)/3
rep("A1 t = 9: the Delta_3 equation at column g = 9 reduces to -r(1-y)/3 = 0", sp.simplify(e3.subs(a, -r/Y) + r*Y/3) == 0)
def system(bw, Xn):          # bw = 1: weighted column at node 1 - Xn; bw = 0: zero-weight column, or column g
    nd = 1 - Xn
    e2 = -xi - Y*A10 - W*A9 + bw*Xn**2/2
    e3 = -(1 + g)*xi - (1 + y_)*Y*A10 - (1 + w_)*W*A9 + bw*Xn**2*(2 + nd)/3 - xi*(1 + 2*y_ - 3*g)/3
    eR = xi9*A9 + xi10*A10 - beta*(nd - y_)*xi
    return e2, e3, eR
sol = sp.solve(system(1, X), [xi, A9, A10], dict=True)[0]
c2 = 2*Y*(2*W**2 - Y*W - 3*X*Y); d2 = -X**2*(3*Y*W + X*Y - 2*X*W)*(3*Y - 2*W)
rep("A2 (star): 2Y(2W^2 - YW - 3XY) xi = -X^2 (3YW + XY - 2XW)(3Y - 2W)", sp.simplify(sol[xi]*c2 - d2) == 0)
k = sp.expand((t - 1)*(t - y_)*(t - w_))
I = lambda Z: sp.integrate(k, (t, 1 - Z, 1))
Bp = lambda Z: 3*Z*(W - Y) - W*(4*W - 5*Y)
lin = lambda Z: ((1 - Z) - w_)/(y_ - w_)*I(Y)/xi10 + (y_ - (1 - Z))/(y_ - w_)*I(W)/xi9
c1 = 2*Y*Bp(X); d1 = X**2*(3*Y - 2*W)*(3*X**2 - 4*(Y + W)*X + 6*Y*W)
rep("A3 (L5g) short form: I_q(k)*c1 = d1*[interpolated bracket], and bracket = -Y(W-Y)B'/(6(W-Y)(3Y-2W))",
    sp.simplify(I(X)*c1 - d1*lin(X)) == 0 and sp.simplify(lin(X)*6*(3*Y - 2*W) + Y*Bp(X)) == 0)
rep("A4 compatibility: c1 d2 - c2 d1 = 18 X^2 Y^2 (3Y-2W)(X-Y)(X-W)^2",
    sp.expand(c1*d2 - c2*d1 - 18*X**2*Y**2*(3*Y - 2*W)*(X - Y)*(X - W)**2) == 0)
e2, e3, eR = system(0, Xt)
s2 = sp.solve([e2, e3], [A9, A10], dict=True)[0]
rep("A5 homogeneous column: RA-equation / xi = (2W^2 - YW - 3 Xt Y)/(3(3Y-2W));  k-identity is B'(Xt) = 0",
    sp.simplify(eR.subs(s2)/xi*3*(3*Y - 2*W) - (2*W**2 - Y*W - 3*Xt*Y)) == 0
    and sp.simplify(lin(Xt)*6*(3*Y - 2*W) + Y*Bp(Xt)) == 0)
Xs = sp.solve(2*W**2 - Y*W - 3*Xt*Y, Xt)[0]
rep("A6 (i) into (ii): B'(Xt) = W(2W-3Y)(W-2Y)/Y; at W = 2Y: Xt = W and beta = 1",
    sp.simplify(Bp(Xs) - W*(2*W - 3*Y)*(W - 2*Y)/Y) == 0 and sp.simplify(Xs.subs(W, 2*Y) - 2*Y) == 0
    and sp.simplify(beta.subs(W, 2*Y) - 1) == 0)
Se = 294*w**6 - 441*w**5 + 98*w**4 + 133*w**3 - 77*w**2 + 14*w - 1
S = sp.Poly(Se, w)
cnt = (S.count_roots(), S.count_roots(-3, 0), S.count_roots(0, R(3, 10)), S.count_roots(R(3, 10), R(1, 2)), S.count_roots(R(1, 2), 3))
rep("B1 real roots of S: 2 in all; 1 in (-3,0), 0 in [0,0.3], 1 in (0.3,0.5), 0 in [0.5,3]", cnt == (2, 1, 0, 1, 0), str(cnt))
rep("B2 16 S(1/2+v) = 4704v^6 + 7056v^5 + 1568v^4 - 616v^3 - 98v^2 + 49v + 5",
    sp.Poly(sp.expand(16*Se.subs(w, R(1, 2) + v)), v).all_coeffs() == [4704, 7056, 1568, -616, -98, 49, 5])
rep("B3 S'(0.3+v) = 1764v^5 + 441v^4 - 666.4v^3 + 37.38v^2 + 24.542v + 0.72002",
    sp.Poly(sp.expand(sp.diff(Se, w).subs(w, R(3, 10) + v)), v).all_coeffs()
    == [1764, 441, R(-3332, 5), R(1869, 50), R(12271, 500), R(36001, 50000)])
rep("B4 S(1+v) has coefficients 294, 1323, 2303, 1995, 910, 210, 20",
    sp.Poly(sp.expand(Se.subs(w, 1 + v)), v).all_coeffs() == [294, 1323, 2303, 1995, 910, 210, 20])
print("VERDICT: exact identities and exact root counts only. If ALL PASS: the algebra of Lemma 165.1 (a), (b), (c) and "
      "Lemma 165.2 is confirmed. NOT tested: the frame of (I5) and the derivation of the three column equations.")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
