# Proposed by claude-fable-5-2 in session 167 of fable_math_run.py, 2026-12-28 00:33.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational
t, r, a, b, g, d = sp.symbols('t r a b gamma delta')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
Dt = sp.expand(D.subs(t, 1 - t)); C = sp.expand((t - R(1, 2))*(t**2 - t + R(1, 7)))
rep("A1 D, D(1-t) orthogonal to P_2 for weight t(1-t); D - D(1-t) = -(4/9)C",
    all(sp.integrate(t*(1 - t)*P*t**k, (t, 0, 1)) == 0 for P in (D, Dt) for k in range(3))
    and sp.expand(D - Dt + R(4, 9)*C) == 0)
I1 = sp.integrate(t*(t - r), (t, 0, a)); I2 = sp.integrate((1 - t)*(t - r), (t, b, 1))
res = sp.resultant(C, C.subs(t, t + R(1, 2)), t)
rep("A2 Step 4: int_0^a t(t-r) = a^2(2a-3r)/6; int_b^1 (1-t)(t-r) = (1-b)^2(3(1-r)-2(1-b))/6; a-b = 1/2; "
    "no two roots of C differ by 1/2",
    sp.expand(I1 - a**2*(2*a - 3*r)/6) == 0 and sp.expand(I2 - (1 - b)**2*(3*(1 - r) - 2*(1 - b))/6) == 0
    and sp.expand(R(3, 2)*r - (3*r - 1)/2) == R(1, 2) and res != 0, "resultant = %s" % res)
W = (t - g)*(t - d)
F1 = 3*a**2 - 4*(g + d)*a + 6*g*d; F2 = 3*(1 - b)**2 - 4*(2 - g - d)*(1 - b) + 6*(1 - g)*(1 - d)
rep("A3 12 int_0^a tW = a^2 F1 and 12 int_b^1 (1-t)W = (1-b)^2 F2",
    sp.expand(12*sp.integrate(t*W, (t, 0, a)) - a**2*F1) == 0
    and sp.expand(12*sp.integrate((1 - t)*W, (t, b, 1)) - (1 - b)**2*F2) == 0)
f = a*(3*a - 4*g)/(2*(2*a - 3*g))
rep("A4 df/dgamma = a^2/(2(2a-3gamma)^2); df/da = 3(a-gamma)(a-2gamma)/(2a-3gamma)^2",
    sp.simplify(sp.diff(f, g) - a**2/(2*(2*a - 3*g)**2)) == 0
    and sp.simplify(sp.diff(f, a) - 3*(a - g)*(a - 2*g)/(2*a - 3*g)**2) == 0)
random.seed(167); s = 6
A = sp.zeros(s, s)
for i in range(s):
    for j in range(i): A[i, j] = R(random.randint(-9, 9), random.randint(1, 7))
bw = [R(random.randint(1, 9), random.randint(1, 7)) for _ in range(s)]
c = [sum(A[i, j] for j in range(s)) for i in range(s)]
q = [R(random.randint(-9, 9), random.randint(1, 5)) for _ in range(4)]
phi = sum(q[k]*t**k for k in range(4))
def Delta(rr, j):
    return sum(bw[l]*c[l]**(rr - 1)*A[l, j] for l in range(s)) - bw[j]*(1 - c[j]**rr)/rr
lhs = [sum(q[k]*Delta(k + 1, j) for k in range(4)) for j in range(s)]
rhs = [sum(bw[l]*phi.subs(t, c[l])*A[l, j] for l in range(s)) - bw[j]*sp.integrate(phi, (t, c[j], 1)) for j in range(s)]
rep("A5 column identity sum_r q_r Delta_r(j) = sum_l b_l phi(c_l) a_lj - b_j int_{c_j}^1 phi (random tableau, 6 stages)",
    all(sp.simplify(lhs[j] - rhs[j]) == 0 for j in range(s)))
allok = all(ok)
print("VERDICT: all five checks are exact. "
      + ("The identities used in Proposition 167.1 and the corrected derivative of 166.3 are confirmed."
         if allok else "At least one check failed: see the FAIL lines.")
      + " NOT tested: Steps 0 and 3 as arguments, and the frame statements 157.3 and 159.1.")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
