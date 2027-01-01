# Proposed by claude-fable-5-2 in session 74 of fable_math_run.py, 2026-12-11 16:09.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

R = sp.Rational
G, W, H, rho, b2, b3, bP, th3, lam = sp.symbols('G W H rho b2 b3 bP th3 lam', nonzero=True)
A3, AP, sg, al = sp.symbols('A3 AP sg al')

# ---------- C: Lemma 74.1 ----------
a1 = -G**2/(2*th3)          # column t3, psi = s
a2 = -G**3/(3*th3)          # column t3, psi = s^2

# case I
e1 = A3*G - b2*G**2/2 - a1*b2*rho*th3
e2 = A3*G**2 - b2*G**3/3 - a2*b2*rho*th3
A3I = sp.solve(e1, A3)[0]
out("C1 case I: remaining equation is (1-rho) b2 G^3/6 = 0",
    sp.simplify(e2.subs(A3, A3I) - (1 - rho)*b2*G**3/6) == 0)

# case II, column P
sgv = bP*W**2/(2*G)
r = sp.expand((sg*G**2 - bP*W**3/3).subs(sg, sgv))
out("C2 column P: residual = bP W^2 (3G - 2W)/6, hence G = 2W/3",
    sp.simplify(r - bP*W**2*(3*G - 2*W)/6) == 0)
Wv = 3*G/2
sgv = sp.simplify(sgv.subs(W, Wv))
out("C3 sigma = 3 bP W/4", sp.simplify(sgv - 3*bP*Wv/4) == 0)

# case II, column t2
f1 = A3*G + AP*Wv - b2*G**2/2 - a1*b2*rho*th3
f2 = A3*G**2 + AP*Wv**2 - b2*G**3/3 - a2*b2*rho*th3
s2 = sp.solve([f1, f2], [A3, AP], dict=True)[0]
out("C4 A3 = (5/6)(1-rho) b2 G and AP = -(2/9)(1-rho) b2 G",
    sp.simplify(s2[A3] - R(5, 6)*(1 - rho)*b2*G) == 0
    and sp.simplify(s2[AP] + R(2, 9)*(1 - rho)*b2*G) == 0)

# third level; lam = freedom N' -> N' + lam*mu
NP = sgv*G**3 - bP*Wv**4/4
N3 = -b3*G**4/4 + lam*b3*th3
N2 = s2[A3]*G**3 + s2[AP]*Wv**3 - b2*G**4/4 + lam*b2*rho*th3
out("C5 N'_P = -(3/32) bP W G^3 (nonzero)", sp.simplify(NP + R(3, 32)*bP*Wv*G**3) == 0)
om = sp.simplify(th3*sgv/NP)
out("C6 omega = -8 theta_3 / G^3", sp.simplify(om + 8*th3/G**3) == 0)
alv = sp.solve(al*b3*th3 + om*N3, al)[0]
out("C7 alpha' = -2G at lam = 0", sp.simplify(alv.subs(lam, 0) + 2*G) == 0)
rhs = sp.simplify(alv*b2*rho*th3 + om*N2)
out("C8 eigen relation at t2: right side = (4/3)(1-rho) b2 G theta_3, independent of lam",
    sp.simplify(rhs - R(4, 3)*(1 - rho)*b2*G*th3) == 0)
gap = sp.simplify(th3*s2[A3] - rhs)
out("C9 case II: gap = -(1/2)(1-rho) b2 G theta_3 (5/6 against 4/3)",
    sp.simplify(gap + (1 - rho)*b2*G*th3/2) == 0)

# ---------- P: Theorem 74A, the pair is transparent ----------
bh, x, q3, xi = sp.symbols('bh x q3 xi', nonzero=True)
xv = sp.solve(bh*x*b3*q3*H - b3*G**2/2, x)[0]            # column t3 of G(s) = (bh H^2/2) eps
xiv = sp.solve(bh*x*b3*q3*H**2 - b3*G**3/3 - xi*x*b3*q3, xi)[0].subs(x, xv)
out("P1 G~(s) = G(s) - bh H k has mu-coefficient a1 with a1 q3 = -G^2/2",
    sp.simplify(-bh*H*xv*q3 + G**2/2) == 0)
out("P2 G~(s^2) = G(s^2) - bh H^2 k has mu-coefficient a2 with a2 q3 = -G^3/3",
    sp.simplify((xiv - bh*H**2)*xv*q3 + G**3/3) == 0)
out("P3 x is nonzero exactly when G is nonzero: x = G^2/(2 bh q3 H)",
    sp.simplify(xv - G**2/(2*bh*q3*H)) == 0)

# ---------- T: Theorem 74B, step (2d) ----------
DB, DC, thh = sp.symbols('DB DC thh')
W1 = 3*H/2
omT = -8*thh/H**3
r1 = DB*H + DC*W1 - (1 - rho)*G**2/2
r2 = DB*H**2 + DC*W1**2 - (1 - rho)*G**3/3
r3 = thh*DB - omT*(DB*H**3 + DC*W1**3 - (1 - rho)*G**4/4)
sT = sp.solve([r1, r2], [DB, DC], dict=True)[0]
res = sp.factor(sp.simplify(r3.subs(sT)))
target = (1 - rho)*G**2*(2*G - 3*H)**2
ratio = sp.simplify(res/target)
out("T1 difference system: residual = const * thh (1-rho) G^2 (2G-3H)^2 / H^3, const != 0",
    sp.simplify(ratio*H**3/thh).is_number and sp.simplify(ratio*H**3/thh) != 0)
g = sp.symbols('g')
M = sp.Matrix([[1, R(3, 2), g**2/2], [1, R(9, 4), g**3/3], [1, 3, 2*g**4/9]])
d = sp.factor(M.det())
c = sp.simplify(d/(g**2*(2*g - 3)**2))
out("T2 collinearity determinant = const * g^2 (2g-3)^2, const != 0", c.is_number and c != 0)
sgT = sp.symbols('sgT')
NpT = (R(3, 4)*bP*W1)*H**3 - bP*W1**4/4
out("T3 (2a): N'_{p1} = -(3/32) b W1 H^3 and omega = -8 thh/H^3",
    sp.simplify(NpT + R(3, 32)*bP*W1*H**3) == 0
    and sp.simplify(thh*R(3, 4)*bP*W1/NpT - omT) == 0)

# ---------- I: independence used through 73A item 4 (variable s) ----------
Y = sp.symbols('Y', nonzero=True)
M3 = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Y**2/2, Y**3/3, Y**4/4]])
c3 = sp.simplify(M3.det()/(W**4*Y**2*(Y - W)**2))
out("I1 delta_W, J_W, J_Y independent on s*P_2: det = const W^4 Y^2 (Y-W)^2, const != 0",
    c3.is_number and c3 != 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
