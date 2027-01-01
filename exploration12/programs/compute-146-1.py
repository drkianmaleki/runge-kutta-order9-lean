# Proposed by claude-fable-5-2 in session 146 of fable_math_run.py, 2026-12-17 12:35.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
from fractions import Fraction as Fr
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
t, x, y, al, be = sp.symbols('t x y al be')
bas = [(t - 1)**k for k in (1, 2, 3)]
ev = lambda f, z: f.subs(t, z)
I = lambda f, z: sp.integrate(f, (t, z, 1))
rows = {'ev': [ev(f, x) for f in bas], 'Ix': [I(f, x) for f in bas], 'Iy': [I(f, y) for f in bas]}
M = sp.Matrix([rows['ev'], rows['Ix'], rows['Iy']])
d = sp.expand(M.det())
out("A1 Fact F: det(ev_x, I_x, I_y) on cubics vanishing at 1 = -(x-1)^4 (y-1)^2 (x-y)^2/24",
    sp.expand(d + (x - 1)**4*(y - 1)**2*(x - y)**2/24) == 0)
F2 = [al*a - be*b for a, b in zip(rows['ev'], rows['Iy'])]
d2 = sp.expand(sp.Matrix([rows['ev'], rows['Ix'], F2]).det())
out("A2 Lemma 146.1: det(ev_x, I_x, al*ev_x - be*I_y) = -be*det(Fact F), so I_x and the second "
    "functional are independent when be != 0, x != 1, y != 1, x != y", sp.expand(d2 + be*d) == 0)
G = lambda r: (1 - x) - (1 - x**r)/sp.Integer(r)
out("A3 G_2 = (1-x)^2/2, G_3 = (1-x)^2(2+x)/3, G_4 = (1-x)^2(3+2x+x^2)/4",
    sp.expand(G(2) - (1 - x)**2/2) == 0 and sp.expand(G(3) - (1 - x)**2*(2 + x)/3) == 0
    and sp.expand(G(4) - (1 - x)**2*(3 + 2*x + x**2)/4) == 0)
rng = random.Random(146); okc = True
for _ in range(20):
    s = 7
    A = [[Fr(rng.randint(-3, 3), rng.randint(1, 4)) if j < i else Fr(0) for j in range(s)] for i in range(s)]
    c = [sum(A[i]) for i in range(s)]
    b = [Fr(rng.randint(-4, 4), rng.randint(1, 3)) for _ in range(s)]
    q = [Fr(rng.randint(-3, 3)) for _ in range(4)]
    phi = lambda z: sum(q[r]*z**r for r in range(4))
    Phi = lambda z: sum(q[r]*z**(r + 1)/(r + 1) for r in range(4))
    for j in range(s):
        Dl = [sum(b[i]*c[i]**(r - 1)*A[i][j] for i in range(s)) - b[j]*(1 - c[j]**r)/r for r in (1, 2, 3, 4)]
        lhs = sum(q[r]*Dl[r] for r in range(4))
        rhs = sum(b[i]*phi(c[i])*A[i][j] for i in range(s)) - b[j]*(Phi(Fr(1)) - Phi(c[j]))
        okc = okc and lhs == rhs
out("A4 column identity (E''): sum_r q_r Delta_r(j) = sum_i b_i phi(c_i) a_ij - b_j int_{c_j}^1 phi "
    "(20 random exact tableaux, Delta_1 term kept)", okc)
surv = {}
for Mn in range(2, 8):
    for b1 in (True, False):
        for Zp in range(0, 12):
            for S in range(0, 12):
                Bp = 11 - Zp - S
                z = Zp + (0 if b1 else 1)
                if Bp < 0 or S < 2*Mn: continue                 # zero class weights: classes of >= 2 stages
                if Bp < (4 if b1 else 5): continue              # B carries a rule of degree 8
                if Zp < max(0, 4 - Mn): continue                # m >= 4 (69A')
                if z > (3 if Mn == 2 else 1): continue          # isotropy, 22.3(c)
                surv.setdefault(Mn, set()).add((b1, Zp, S, Bp))
exp = {2: {(False, 2, 4, 5), (True, 3, 4, 4), (True, 2, 4, 5), (True, 2, 5, 4)}, 3: {(True, 1, 6, 4)}}
print("   survivors (b_1 != 0, |Z'|, |S|, |B'|):", {k: sorted(v) for k, v in surv.items()}, flush=True)
out("A5 count of 146A Step 2 and 146B(c): M = 3 leaves (b_1 != 0, 1, 6, 4) only; M = 4..7 nothing; "
    "M = 2 leaves four patterns", surv == exp)
print("VERDICT: A1-A3 exact identities (sympy); A4 exact rational arithmetic on random tableaux; "
      "A5 an enumeration that tests only the arithmetic of the count, not the constraints fed to it. "
      "Not tested: Lemma 146.1 as a whole, Steps 3-5 of Theorem 146A, the inputs 13A, 20.1, 69A', 23.0(b), "
      "and nothing about M >= 8, m = 2 or (E1).", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
