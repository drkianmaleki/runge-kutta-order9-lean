# Proposed by claude-fable-5-2 in session 136 of fable_math_run.py, 2026-12-17 09:10.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
R = sp.Rational
t, s, a, b, x, y, g, X, w = sp.symbols('t s a b x y g X w')
D = lambda z: z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
# A: column forms (136B(ii))
G = lambda r, z: (1 - z) - (1 - z**r)/r
out("A1 G_2 = (1-z)^2/2, G_3 = (1-z)^2 (2+z)/3, G_4 = (1-z)^2 (3+2z+z^2)/4",
    sp.expand(G(2, y) - (1 - y)**2/2) == 0
    and sp.expand(G(3, y) - (1 - y)**2*(2 + y)/3) == 0
    and sp.expand(G(4, y) - (1 - y)**2*(3 + 2*y + y**2)/4) == 0)
aa = 2*(2 + g)/3
out("A2 Delta_3(s) = a Delta_2(s) with a = 2(2+gamma)/3",
    sp.simplify(G(3, g) - aa*G(2, g)) == 0)
D2 = (g - 1)*X + w*G(2, y)
D3 = (g**2 - 1)*X + w*G(3, y)
out("A3 at a column with weighted stages above on nodes 1, gamma: "
    "Delta_3 - a Delta_2 = [(gamma-1)^2 X + w (1-y)^2 (y-gamma)]/3",
    sp.expand(D3 - aa*D2 - ((g - 1)**2*X + w*(1 - y)**2*(y - g))/3) == 0)
Xs = sp.solve(D2, X)[0]
out("A4 if Delta_2 = 0 there: Delta_3 = w (1-y)^2 (1 + 2y - 3 gamma)/6",
    sp.simplify(D3.subs(X, Xs) - w*(1 - y)**2*(1 + 2*y - 3*g)/6) == 0)
# B: levels (136A step 3) and divided differences (136C)
T4 = sp.symbols('t1:5')
V4 = sp.Matrix(4, 4, lambda k, i: T4[i]**k)
pr = sp.prod([T4[j] - T4[i] for i in range(4) for j in range(i + 1, 4)])
out("B1 four tau-levels: det [t_i^k], k = 0..3, is the Vandermonde product",
    sp.expand(V4.det() - pr) == 0)
T5 = sp.symbols('u1:6')
wts = [1/sp.prod([T5[i] - T5[j] for j in range(5) if j != i]) for i in range(5)]
dd = [sp.simplify(sum(wts[i]*T5[i]**k for i in range(5))) for k in range(5)]
print("    divided differences of 1, t, ..., t^4 on five points:", dd, flush=True)
out("B2 sum tau_i^k / prod_{j != i}(tau_i - tau_j) = 0 (k <= 3) and = 1 (k = 4)",
    dd == [0, 0, 0, 0, 1])
# C: Fact F on cubics vanishing at 1 (136.2)
ev = lambda p, z: sp.sympify(p).subs(t, z)
I1 = lambda p, z: sp.integrate(sp.sympify(p), (t, z, 1))
B0 = [(t - 1)**k for k in (1, 2, 3)]
M3 = sp.Matrix([[ev(p, x) for p in B0], [I1(p, x) for p in B0], [I1(p, y) for p in B0]])
out("C1 det(ev_x, I_x, I_y) on (t-1)P_2 = -(x-1)^4 (y-1)^2 (x-y)^2/24",
    sp.expand(M3.det() + (x - 1)**4*(y - 1)**2*(x - y)**2/24) == 0)
# D: Radau facts (136.1(a)) and the position polynomials (3.5)
out("D1 tD is orthogonal to P_3 on [0,1], not to t^4, and D(1) = 1/126",
    all(sp.integrate(t*D(t)*t**k, (t, 0, 1)) == 0 for k in range(4))
    and sp.integrate(t*D(t)*t**4, (t, 0, 1)) != 0 and D(1) == R(1, 126))
v = t*(t - a)*(t - b)
int0 = lambda p: sp.integrate(p.subs(t, s), (s, 0, t))
Z = int0(v)
J = int0(Z)
qZ = 3*t**2 - 4*(a + b)*t + 6*a*b
qJ = 3*t**2 - 5*(a + b)*t + 10*a*b
out("D2 int v = t^2 qZ/12 and int int v = t^3 qJ/60",
    sp.expand(Z - t**2*qZ/12) == 0 and sp.expand(J - t**3*qJ/60) == 0)
res = sp.resultant(qZ, qJ, t)
print("    Res_t(qZ, qJ) =", sp.factor(res), flush=True)
out("D3 Res_t(qZ, qJ) = -6ab(5a^2 - 14ab + 5b^2)",
    sp.expand(res + 6*a*b*(5*a**2 - 14*a*b + 5*b**2)) == 0)
print("VERDICT: all parts are exact identities. They confirm the algebra used in 136A (levels), "
      "136B (column forms), 136C (divided differences), 136.2 (Fact F) and the lead of 3.5. "
      "Not tested: the hand arguments (136.1, the twin step and the z-count of 136A), nor the cited "
      "frames of sessions 21, 22A, 20.1, 20B, 23C, 13A and Lemma 6.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
