# Proposed by claude-fable-5-2 in session 119 of fable_math_run.py, 2026-12-17 03:47.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
R = sp.Rational
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
u, x, t, s, e = sp.symbols('u x t s e')
pi3 = t*(t - u)*(t - 2*u)
Z0 = sp.integrate(pi3.subs(t, s), (s, 0, t))
eta3 = u**2/(2*x); al1 = u**3/(4*eta3)
out("A1 Z_0 = t^2 (t-2u)^2/4; stage 3 gives alpha_1 = u^3/(4 eta_3); Z_0(2u) = 0",
    sp.expand(Z0 - t**2*(t - 2*u)**2/4) == 0 and sp.simplify(Z0.subs(t, u) - al1*u*eta3) == 0
    and Z0.subs(t, 2*u) == 0)
sol = sp.solve(Z0 + al1*(t - 2*u)*e, e)[0]
out("A2 (A v3)_i = 0 off T gives x*eta_i = c^2 - c^3/(2u) (T = {2})",
    sp.simplify(x*sol - (t**2 - t**3/(2*u))) == 0)
b10, b11, w, z, be, ga, h = sp.symbols('b10 b11 w zeta beta gamma eta10')
a1110 = be*b10*h/(b11*(1 - w)**2/2)
d2_10 = b10*(1 - z)**2/2 - b11*(1 - w)*a1110
out("A3 nu(10) = beta mu(10) and Delta_2(10) = gamma mu(10) give (1-zeta)^2 = 2 eta_10 (gamma + 2 beta/(1-w))",
    sp.simplify((d2_10 - ga*b10*h)*2/b10 - ((1 - z)**2 - 2*h*(ga + 2*be/(1 - w)))) == 0)
h1, h2, h3, k = sp.symbols('h1 h2 h3 k')
hs = [h1, h2, h3]
m = [k/sp.prod([hs[i] - hs[j] for j in range(3) if j != i]) for i in range(3)]
out("A4 three distinct eta-values: sum b eta = sum b eta^2 = 0 force sum b eta^3 = k",
    sp.simplify(sum(m)) == 0 and sp.simplify(sum(m[i]*hs[i] for i in range(3))) == 0
    and sp.simplify(sum(m[i]*hs[i]**2 for i in range(3)) - k) == 0)
def d1tab(n, seed):
    rng = random.Random(seed)
    rnd = lambda: R(rng.randint(-9, 9), rng.randint(1, 7))
    while True:
        A = sp.zeros(n, n)
        for i in range(1, n - 1):
            for j in range(i): A[i, j] = rnd()
        c = [sum(A[i, j] for j in range(n)) for i in range(n)]
        b = [rnd() for _ in range(n)]
        if 0 in b[1:]: continue
        b[0] = b[-1] - sum(b[j]*(1 - 2*c[j]) for j in range(1, n - 1))
        for j in range(n - 1):
            A[n-1, j] = (b[j]*(1 - c[j]) - sum(b[i]*A[i, j] for i in range(j + 1, n - 1)))/b[-1]
        c[-1] = sum(A[n-1, j] for j in range(n))
        return A, b, c
okB = True
for seed in (1, 2, 3, 4):
    n = 7; A, b, c = d1tab(n, seed)
    Dl = lambda r: [sum(b[i]*c[i]**(r-1)*A[i, j] for i in range(n)) - b[j]*(1 - c[j]**r)/r for j in range(n)]
    d1, d2 = Dl(1), Dl(2)
    nu = [sum(d2[i]*A[i, j] for i in range(n)) for j in range(n)]
    p, q, r_ = n - 2, n - 3, n - 4          # "stage 11", "stage 10", "stage 9"
    good = (c[-1] == 1 and all(v == 0 for v in d1) and d2[n-1] == 0
            and d2[p] == b[p]*(1 - c[p])**2/2
            and d2[q] == b[q]*(1 - c[q])**2/2 - b[p]*(1 - c[p])*A[p, q]
            and d2[r_] == b[q]*(c[q] - 1)*A[q, r_] + b[p]*(c[p] - 1)*A[p, r_] + b[r_]*(1 - c[r_])**2/2
            and nu[q] == d2[p]*A[p, q])
    print("   seed %d: D(1) tableau with c_s = 1, column formulas %s" % (seed, good), flush=True)
    okB = okB and good
out("B D(1): Delta_2 at the last three columns below s, and nu(s-2) = Delta_2(s-1) a_{s-1,s-2} (4 seeds)", okB)
okC = True
for seed in (11, 12, 13):
    rng = random.Random(seed)
    while True:
        v = [R(rng.randint(1, 40), rng.randint(41, 60)) for _ in range(6)]
        xx, uu, s1, s2, zz, ww = v
        if len({0, xx, uu, 2*uu, s1, s2, zz, ww, 1}) == 9: break
    c = [0, xx, uu, 2*uu, 2*uu, s1, zz, ww, s2, zz, ww, 1]   # H = {7,10}, Z' = {2,3,4,8}, e = 8
    hv = R(rng.randint(1, 9), 7)
    eta = [0, 0, R(rng.randint(1, 9), 5), R(rng.randint(1, 9), 3), 0, 0, hv, 0, 0, hv, 0, 0]
    oneT = [1 if i == 1 else 0 for i in range(12)]
    col = lambda f: [f(i) for i in range(12)]
    E4 = sp.Matrix([col(lambda i, kk=kk: c[i]**kk) for kk in range(5)]
                   + [oneT, eta, col(lambda i: c[i]*eta[i])]).T
    F = sp.Matrix([col(lambda i, kk=kk: c[i]**kk) for kk in range(6)]
                  + [oneT] + [col(lambda i, kk=kk: c[i]**kk*eta[i]) for kk in range(3)]).T
    N4 = E4.T.nullspace(); N5 = F.T.nullspace()
    rkZ = sp.Matrix([[r[i] for i in (1, 2, 3, 7)] for r in N4]).rank()
    tw = sp.zeros(12, 1); tw[7] = 1; tw[10] = -1
    pr = sp.zeros(12, 1); pr[9] = 1; pr[6] = -1
    good = (E4.rank() == 8 and len(N4) == 4 and rkZ == 2 and F.rank() == 10 and len(N5) == 2
            and (F.T*tw).is_zero_matrix and (F.T*pr).is_zero_matrix)
    print("   seed %d: dim N_4 = %d, rank on Z' = %d, dim F = %d, dim N_5 = %d, twin and pair rows in N_5: %s"
          % (seed, len(N4), rkZ, F.rank(), len(N5), good), flush=True)
    okC = okC and good
out("C synthetic Frame-A model: dim N_4 = 4 with rank 2 on Z', dim F = 10, N_5 = Ann(F) of dimension 2", okC)
print("VERDICT (leaf L-alpha3Z, M = 0, |Z'| = 4, dim W_4 = 1): all checks are exact. They cover the "
      "identities of Lemma 119.1(c), the relation of 119A(viii), the D(1) column formulas of 119A(v), "
      "and the dimension counts of 119.1(b),(d) on a synthetic node/eta pattern (not on a method). "
      "Not tested: the frame arguments of 119A and 119.3, the merge lemma 116.2 (Script DP) and the "
      "node counts, which are on paper. This script closes no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
