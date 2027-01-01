# Proposed by claude-fable-5-2 in session 135 of fable_math_run.py, 2026-12-17 08:56.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, s, u, x, y, th, c, b, P, Q, t1, t2 = sp.symbols('t s u x y th c b P Q t1 t2')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
ev = lambda p, a: sp.sympify(p).subs(t, a)
I1 = lambda p, a: sp.integrate(sp.sympify(p), (t, a, 1))
mono = lambda e: sp.expand(e) != 0 and len(sp.Poly(sp.expand(e), u).terms()) == 1
# Part A: Lemma 135.2, the column link, facts on D
B0 = [(t - 1)**k for k in (1, 2, 3)]
M3 = sp.Matrix([[ev(p, x) for p in B0], [I1(p, x) for p in B0], [I1(p, y) for p in B0]])
out("A1 Fact F: det(ev_x, I_x, I_y) on (t-1)P_2 = -(x-1)^4 (y-1)^2 (x-y)^2/24",
    sp.expand(M3.det() + (x - 1)**4*(y - 1)**2*(x - y)**2/24) == 0)
B1 = [t**k for k in range(4)]
M4 = sp.Matrix([[ev(p, 1) for p in B1], [ev(p, x) for p in B1],
                [I1(p, x) for p in B1], [I1(p, y) for p in B1]])
q4 = sp.cancel(M4.det()/((x - 1)**4*(y - 1)**2*(x - y)**2))
print("    det(ev_1, ev_x, I_x, I_y) on P_3 = (", q4, ") (x-1)^4 (y-1)^2 (x-y)^2", flush=True)
out("A2 on cubics I_y is outside span(ev_1, ev_x, I_x) unless x = 1, y = 1 or x = y",
    q4.is_number and q4 != 0)
so = sp.solve([P + Q - b*(1 - c), P + th*Q - b*(1 - c**2)/2], [P, Q], dict=True)[0]
d3 = so[P] + th**2*so[Q] - b*(1 - c**3)/3
out("A3 column k_2: Delta_3(k_2) = b (1-c)^2 (1 + 2c - 3 th)/6",
    sp.simplify(d3 - b*(1 - c)**2*(1 + 2*c - 3*th)/6) == 0)
D126 = sp.expand(126*D(t))
r1 = sp.resultant(D126, sp.expand(126*81*D((1 + 2*t)/3)), t)
out("A4 D(1/3) = -13/3402, and no root xi of D has (1 + 2 xi)/3 a root of D (resultant != 0)",
    D(R(1, 3)) == R(-13, 3402) and r1 != 0)
out("A5 D is squarefree and D(0) != 0 (four distinct nonzero nodes)",
    sp.discriminant(D126, t) != 0 and D(0) != 0)
# Part B: Theorem 135B
pi_ = t*(t - u)*(t - 2*u)
Z0 = t**2*(t - 2*u)**2/4
J3 = t**3*(3*t**2 - 15*u*t + 20*u**2)/60
int0 = lambda p: sp.integrate(p.subs(t, s), (s, 0, t))
out("B1 int pi = Z_0, int Z_0 = J_3, int s pi = t Z_0 - J_3",
    sp.expand(int0(pi_) - Z0) == 0 and sp.expand(int0(Z0) - J3) == 0
    and sp.expand(int0(t*pi_) - (t*Z0 - J3)) == 0)
out("B2 discriminant of 3t^2 - 15ut + 20u^2 is -15u^2 (J_3 != 0 off node 0)",
    sp.expand(sp.discriminant(3*t**2 - 15*u*t + 20*u**2, t) + 15*u**2) == 0)
W = [J3, t*J3, Z0, t*Z0, t**2*Z0]
MW = sp.Matrix([[sp.expand(p).coeff(t, k) for k in range(2, 7)] for p in W])
print("    det of (J_3, tJ_3, Z_0, tZ_0, t^2 Z_0) in t^2..t^6:", sp.factor(MW.det()), flush=True)
out("B3 span(J_3, tJ_3, Z_0, tZ_0, t^2 Z_0) = t^2 P_4 for u != 0", mono(MW.det()))
V = [t - u, t*(t - u), t**2*(t - u), t*(t - 2*u)]
MV = sp.Matrix([[sp.expand(p).coeff(t, k) for k in range(4)] for p in V])
print("    det of ((t-u)P_2, t(t-2u)) in 1..t^3:", sp.factor(MV.det()), flush=True)
out("B4 (t-u)P_2 + t(t-2u)P_1 = P_3 for u != 0", mono(MV.det()))
# Part C: levels and the count of 135A
out("C1 two eta-levels: det [[t1,t2],[t1^2,t2^2]] = t1 t2 (t2 - t1)",
    sp.expand(sp.Matrix([[t1, t2], [t1**2, t2**2]]).det() - t1*t2*(t2 - t1)) == 0)
sol = sorted((a, h, n) for a in range(2, 10) for h in range(2, 10) for n in range(4, 10)
             if (a - 1) + (h - 1) + (n - 4) <= 3)
print("    (|T_w|, |H|, |S_0|) allowed by the twin count:", sol, flush=True)
out("C2 the count leaves (2,2,4), (2,2,5), (2,3,4), (3,2,4): a class of three forces |S_0| = 4",
    sol == [(2, 2, 4), (2, 2, 5), (2, 3, 4), (3, 2, 4)])
print("VERDICT: all parts are exact identities or exact resultants. They confirm the algebra used in "
      "Lemma 135.2 and Theorems 135A, 135B. Not tested: the hand arguments themselves (the frame 135.1, "
      "the supports, the twin count's hypothesis dim X = 9, the position argument), nor the cited "
      "130.3, 27A, 13A.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
