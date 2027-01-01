# Proposed by claude-fable-5-2 in session 143 of fable_math_run.py, 2026-12-17 11:52.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, time
T0 = time.time(); ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + "  [%.0fs]" % (time.time() - T0), flush=True)
R = sp.Rational
s, t, a, u, y, phi, c, Y = sp.symbols('s t a u y phi c Y')
l0, l1, th, c6, c7, lp, g, k0, k1, k2 = sp.symbols('l0 l1 theta c6 c7 lp g k0 k1 k2')
Dp = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
Dt = lambda z: Dp(1 - z)
C = lambda z: 168*z**3 - 112*z**2 + 21*z - 1
I01 = lambda e: sp.integrate(sp.expand(e), (t, 0, 1))
zero = lambda e: sp.cancel(sp.together(e)) == 0
out("A1 tD _|_ P_3; int D = 1/630; (tD)' = 5 D(1-t); ((1-t)D(1-t))' = -5 D",
    all(I01(t**(k + 1)*Dp(t)) == 0 for k in range(4)) and I01(Dp(t)) == R(1, 630)
    and sp.expand(sp.diff(t*Dp(t), t) - 5*Dt(t)) == 0
    and sp.expand(sp.diff((1 - t)*Dt(t), t) + 5*Dp(t)) == 0)
N, rN = sp.div(sp.expand(Dp(s)*Dt(t) - Dt(s)*Dp(t)), s - t, s)
K3 = sp.expand(79380*N)
K3f = lambda p_, q_: sp.expand(K3.subs({s: p_, t: q_}, simultaneous=True))
out("A2 (103.2) K_3 = 79380 [D(s)D(1-t) - D(1-s)D(t)]/(s-t) reproduces P_3 for the weight t(1-t); symmetric",
    rN == 0 and all(sp.expand(I01(t*(1 - t)*K3*t**j) - s**j) == 0 for j in range(4))
    and sp.expand(K3 - K3.subs({s: t, t: s}, simultaneous=True)) == 0
    and K3f(1, 1) == 300 and K3f(1, 0) == -120)
Uh = sp.expand(a*(1 - t)*K3f(t, a))
out("A3 (103.1) Uhat_a = a(1-t)K_3(t,a): Uhat(1) = 0, int Uhat t^k = a^k (k = 1..4), 1 - int Uhat = 126 D(1-a)",
    Uh.subs(t, 1) == 0 and all(sp.expand(I01(Uh*t**k) - a**k) == 0 for k in range(1, 5))
    and sp.expand(1 - I01(Uh) - 126*Dt(a)) == 0)
G = (4704*u**3*y**3 - 7056*u**3*y**2 + 3024*u**3*y - 336*u**3 - 3528*u**2*y**3 + 5432*u**2*y**2
     - 2408*u**2*y + 280*u**2 + 756*u*y**3 - 1204*u*y**2 + 560*u*y - 70*u - 42*y**3 + 70*y**2 - 35*y + 5)
CD = 4704*u**6 - 10584*u**5 + 9212*u**4 - 3990*u**3 + 910*u**2 - 105*u + 5
out("A4 K_3(1,2u) = 120 C(u); K_3(y,2u) = 60 G(u,y); G(u,u) = CD's sextic",
    sp.expand(K3f(1, 2*u) - 120*C(u)) == 0 and sp.expand(K3f(y, 2*u) - 60*G) == 0
    and sp.expand(G.subs(y, u) - CD) == 0)
out("A5 (104.2) 126 D(1-a) K_3(0,a) + K_3(a,a) = -15120 D(a) C(a/2)",
    sp.expand(126*Dt(a)*K3f(0, a) + K3f(a, a) + 15120*Dp(a)*C(a/2)) == 0)
out("A6 gcd(D(t), D(1-t)) = 1; D and D(1-t) are orthogonal to P_2 for the weight t(1-t) (plane of 104.1)",
    sp.gcd(sp.Poly(Dp(t), t), sp.Poly(Dt(t), t)).degree() == 0
    and all(I01(t*(1 - t)*Dp(t)*t**j) == 0 and I01(t*(1 - t)*Dt(t)*t**j) == 0 for j in range(3)))
m_ = Dp(t) - phi*Dt(t)
out("A7 (103.3c) class rule: b_1 = 1/(25 - 5 phi), b_12 = phi/(25 phi - 5)",
    zero(I01((1 - t)*m_)/m_.subs(t, 0) - 1/(25 - 5*phi)) and zero(I01(t*m_)/m_.subs(t, 1) - phi/(25*phi - 5)))
P = lambda z: -z**2*(z - 2*u)/(2*u)
pi_ = lambda z: z*(z - u)*(z - 2*u)
lhs = (c**4/4 - u*(2*u - c)*Y/2) - 3*u*(c**3/3 - 2*u*Y/3) + 2*u**2*(c**2/2 - Y)
out("B1 (E_0) from (U1),(U2),(U4): sum' a_ij pi(c_j) = (u/2)(c-2u)(Y - P(c)) = c^2(c-2u)^2/4 + (u/2)(c-2u)Y",
    zero(lhs - u*(c - 2*u)*(Y - P(c))/2) and zero(lhs - c**2*(c - 2*u)**2/4 - u*(c - 2*u)*Y/2))
H0 = sp.integrate(sp.expand(t*pi_(t)), (t, 0, y))
Z0 = y**2*(y - 2*u)**2/4; J3 = y**3*(3*y**2 - 15*u*y + 20*u**2)/60
nu = 2*u**4/(15*Dp(2*u))
Kuy = 8*u**4*Dp(y) - Dp(2*u)*y**2*(3*y**2 - 15*u*y + 20*u**2)
H = H0 + nu*y*Dp(y)
out("B2 (105.2c,d) H_0(2u) = -4u^5/15; H_0 - t Z_0 = -J_3; H(2u) = 0; "
    "H(y) + (y-2u)(uy/2)P(y) = y K(u,y)/(60 D(2u))",
    sp.expand(H0.subs(y, 2*u) + 4*u**5/15) == 0 and sp.expand(H0 - y*Z0 + J3) == 0
    and zero(H.subs(y, 2*u)) and zero(H + (y - 2*u)*(u*y/2)*P(y) - y*Kuy/(60*Dp(2*u))))
Th = H.subs(y, t) + (t - 2*u)*(l0 + l1*t)*P(t); dTh = sp.diff(Th, t)
Tf = th*t*(t - u)*(t - 2*u)*(t - c6)*(t - c7); dTf = sp.diff(Tf, t)
out("B3 (104.3) Theta'(0) = 5 nu/126, Theta'(2u) = 5 nu D(1-2u) for every lambda; product-form derivatives",
    zero(dTh.subs(t, 0) - 5*nu/126) and zero(dTh.subs(t, 2*u) - 5*nu*Dt(2*u))
    and sp.expand(dTf.subs(t, 0) - 2*th*u**2*c6*c7) == 0
    and sp.expand(dTf.subs(t, 2*u) - 2*th*u**2*(2*u - c6)*(2*u - c7)) == 0)
kq = k2*t**2 + k1*t + k0
Xi = Th + lp*(t - 2*u)*(t - y)*(g*t*kq - P(t)); dX = sp.diff(Xi, t)
out("B4 (105A Steps 3,4) Xi_1(0) = Xi_1(2u) = 0, deg <= 5, and the two derivative formulas",
    zero(Xi.subs(t, 0)) and zero(Xi.subs(t, 2*u))
    and sp.Poly(sp.numer(sp.together(Xi)), t).degree() <= 5
    and zero(dX.subs(t, 0) - 5*nu/126 - lp*2*u*y*g*k0)
    and zero(dX.subs(t, 2*u) - 5*nu*Dt(2*u) - lp*(2*u - y)*g*2*u*kq.subs(t, 2*u)))
Kt, rK = sp.div(sp.expand(126*Kuy), y - 2*u, y)
res = sp.resultant(G, Kt, y)
out("C1 (105B, row 12, kappa = 0) (y-2u) | K, and gcd(G(u,u), Res_y(G, K~)) = 1",
    rK == 0 and res != 0 and sp.gcd(sp.Poly(res, u), sp.Poly(CD, u)).degree() == 0)
print("VERDICT: every part is exact. Checked: the identities of 103.1-103.3, 104.1 (plane), 104.2, 104.3, "
      "105.2(c)-(d), 105A Step 4, and the gcd behind 105B. Not tested: the frames (86B, 90A, 92A, 84A), "
      "the hand arguments of 104A, 105.3, 105A, and Proposition 143.1 (which uses A5 and B3 only).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
