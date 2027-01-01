# Proposed by claude-fable-5-2 in session 62 of fable_math_run.py, 2026-12-11 12:25.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from sympy import Rational as R
import mpmath as mp
import itertools

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, x1, x2, h, a, b11, bk, A, B = sp.symbols('t x1 x2 h a b11 bk A B')
T1, T2, T3 = sp.symbols('T1 T2 T3')
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)

# 1. roots of D
out("D has four real roots in (0,1)", sp.Poly(D, t).count_roots(0, 1) == 4)
r2 = sp.resultant(D, D.subs(t, 2*t), t)
r32 = sp.resultant(D.subs(t, 2*t), D.subs(t, 3*t), t)
print("Res(D(t),D(2t)) =", r2, flush=True)
print("Res(D(2t),D(3t)) =", r32, flush=True)
out("no two roots of D in ratio 2:1 (lead 62C)", r2 != 0)
out("no two roots of D in ratio 3:2 (R1)", r32 != 0)

# 2. column forms
I = lambda phi, y: sp.integrate(phi, (t, y, 1))
y1, y2 = 1 - x1, 1 - x2
out("Delta_2(11) = b11 x1^2/2",
    sp.expand(-b11*I(t - 1, y1) - b11*x1**2/2) == 0)
d2 = b11*(y1 - 1)*a - bk*I(t - 1, y2)
asol = sp.solve(d2, a)[0]
out("Delta_2(k2)=0 gives b11*a = bk x2^2/(2 x1)",
    sp.simplify(b11*asol - bk*x2**2/(2*x1)) == 0)
d3 = (b11*(y1**2 - 1)*a - bk*I(t**2 - 1, y2)).subs(a, asol)
out("then Delta_3(k2) = bk x2^2 (3 x1 - 2 x2)/6",
    sp.simplify(d3 - bk*x2**2*(3*x1 - 2*x2)/6) == 0)
phi = (t - 1)*(t - (1 - A))*(t - (1 - B))
out("third-stage integral = -(h^2/12)(6AB - 4(A+B)h + 3h^2)",
    sp.expand(I(phi, 1 - h) + h**2*(6*A*B - 4*(A + B)*h + 3*h**2)/12) == 0)
ae = sp.solve(b11*(y1 - 1)*a + b11*x1**2/2, a)[0]
out("zero-weight copy above k2: a_{11,e} = x1/2", sp.simplify(ae - x1/2) == 0)

# 3. three-value identity of Lemma 62.1(b)
P = (t - T1)*(t - T2)*(t - T3)
dP = sp.diff(P, t)
w = [1/(Ti*dP.subs(t, Ti)) for Ti in (T1, T2, T3)]
out("sum s_i tau_i = 0", sp.simplify(sum(wi*Ti for wi, Ti in zip(w, (T1, T2, T3)))) == 0)
out("sum s_i tau_i^2 = 0", sp.simplify(sum(wi*Ti**2 for wi, Ti in zip(w, (T1, T2, T3)))) == 0)
out("sum s_i = 1/(tau1 tau2 tau3)", sp.simplify(sum(w) - 1/(T1*T2*T3)) == 0)

# 4. numerical table (sanity only; Script BL is the exact certificate for G)
mp.mp.dps = 50
xi = sorted(mp.polyroots([mp.mpf(1), -mp.mpf(20)/9, mp.mpf(5)/3,
                          -mp.mpf(10)/21, mp.mpf(5)/126], maxsteps=200, extraprec=200),
            key=lambda z: z.real)
xi = [z.real for z in xi]
print("roots of D:", [mp.nstr(z, 15) for z in xi], flush=True)
ratios = sorted(xi[j]/xi[i] for i in range(4) for j in range(4) if j > i)
print("ratios:", [mp.nstr(r, 8) for r in ratios], flush=True)
out("numeric: every ratio differs from 2 and 3/2 by more than 0.1",
    min(min(abs(r - 2), abs(r - mp.mpf(3)/2)) for r in ratios) > mp.mpf('0.1'))
gmin = None
for hh in range(4):
    for (i, j) in itertools.combinations([q for q in range(4) if q != hh], 2):
        G = 3*xi[hh]**2 - 4*(xi[i] + xi[j])*xi[hh] + 6*xi[i]*xi[j]
        print("  h=xi_%d, {a,b}={xi_%d,xi_%d}: G = %s" % (hh+1, i+1, j+1, mp.nstr(G, 10)), flush=True)
        gmin = abs(G) if gmin is None else min(gmin, abs(G))
out("numeric: min |G| over the 12 assignments > 1e-3 (R2)", gmin > mp.mpf('1e-3'))

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
