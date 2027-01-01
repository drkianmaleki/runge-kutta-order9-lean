# Proposed by claude-fable-5-2 in session 168 of fable_math_run.py, 2026-12-28 00:39.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
R = sp.Rational; t = sp.symbols('t')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
rep("A1 K = 630 D: K(0) = 25, K(1) = 5, int K t^k = delta_k0 for k <= 4",
    K.subs(t, 0) == 25 and K.subs(t, 1) == 5
    and all(sp.integrate(K*t**k, (t, 0, 1)) == (1 if k == 0 else 0) for k in range(5)))
mom = lambda k: sp.integrate(t*(1 - t)*t**k, (t, 0, 1))
G = sp.Matrix(5, 5, lambda i, j: mom(i + j))
minors = [G[:k, :k].det() for k in range(1, 6)]
rep("A2 Gram matrix of the weight t(1-t) on P_4 is positive definite (all leading minors > 0)",
    all(m > 0 for m in minors), "minors = %s" % minors)
dims = []
for n in range(3):
    Mm = sp.Matrix(5 - n, 3 + n, lambda i, j: mom(i + j))
    dims.append(len(Mm.nullspace()))
rep("A3 polynomials of degree <= 2+n orthogonal to P_(4-n) for t(1-t): dimension 0, 0, 2 for n = 0, 1, 2",
    dims == [0, 0, 2], "dims = %s" % dims)
Dt = sp.expand(D.subs(t, 1 - t))
rep("A4 for n = 2 the plane is span(D, D(1-t))",
    all(sp.integrate(t*(1 - t)*P*t**k, (t, 0, 1)) == 0 for P in (D, Dt) for k in range(3))
    and sp.Poly(D - Dt, t).degree() == 3)
s, dimW4 = 12, 3
rep("A5 Z'-count off the exception: |Z'| <= s - 6 - 2 dim W_4 = 0", s - 6 - 2*dimW4 == 0)
allok = all(ok)
print("VERDICT: all five checks are exact. "
      + ("The facts used in Proposition 168.1 are confirmed."
         if allok else "At least one check failed: see the FAIL lines.")
      + " NOT tested: the arguments of 168.1 (dim W_4 = 3, the B-lock) and the definition of leaf (R-I) from 158A.")
print("ALL PASS" if allok else "SOME FAIL", flush=True)
