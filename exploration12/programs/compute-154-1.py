# Proposed by claude-fable-5-2 in session 154 of fable_math_run.py, 2026-12-27 21:38.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, time
t0 = time.time(); ok = []
def rep(name, cond, note=""):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name, note, flush=True)
Rq = sp.Rational
w, y, th, ga, b9, b10, b11 = sp.symbols('w y theta gamma b9 b10 b11')
R9, R10, a109, X, Y, rho, be3, be4, be4p, be = sp.symbols('R9 R10 a109 X Y rho be3 be4 be4p be')
G = {2: lambda x: (1-x)**2/2, 3: lambda x: (1-x)**2*(2+x)/3,
     4: lambda x: (1-x)**2*(3+2*x+x**2)/4}
Z = lambda e: sp.simplify(e) == 0
# ---------- Part A: columns 10, 9, 8 from identity (T) ----------
c10 = {r: b11*(ga**(r-1)-1)*R10 + b10*G[r](y) for r in (2, 3, 4)}
R10s = sp.solve(c10[2], R10)[0]
be3s = sp.solve((c10[3] - be3*R10).subs(R10, R10s), be3)[0]
rep("A1 beta3", Z(be3s - b11*(1-ga)*(1+2*y-3*ga)/3))
c9 = {r: b10*(y**(r-1)-1)*a109 + b11*(ga**(r-1)-1)*R9 + b9*G[r](w) for r in (2, 3, 4)}
s9 = sp.solve([c9[2], c9[3] - be3s*R9], [a109, R9], dict=True)[0]
rep("A2 141.1", Z(s9[a109] - b9*(1-w)**2*(y-w)/(b10*(1-y)**2)))
rep("A3 140.4(b)", Z(s9[R9] - b9*(1-w)**2*(1+2*w-3*y)/(2*(1-y)*b11*(1-ga))))
s4 = sp.solve([(c10[4] - (be4+be4p*y)*R10).subs(R10, R10s),
               (c9[4] - (be4+be4p*w)*R9).subs(s9)], [be4, be4p], dict=True)[0]
bes = sp.solve((R10*a109 - be*(w-y)*R9).subs(s9).subs(R10, R10s), be)[0]
rep("A4 beta", Z(bes + (1-y)/(1+2*w-3*y)))
c8 = {r: b9*(w**(r-1)-1)*X + b10*(y**(r-1)-1)*Y + b11*(ga**(r-1)-1)*rho for r in (2, 3, 4)}
s8 = sp.solve([c8[2], c8[3] - be3s*rho], [X, Y], dict=True)[0]
ths = sp.solve((c8[4] - (be4+be4p*th)*rho).subs(s8).subs(s4), th)[0]
rep("A5 theta", Z(ths - (4*w**2 - 5*w*y + 2*y - 1)/(3*(w-y))), "theta free of gamma, b's")
res = (R9*X + R10*Y - be*(th-y)*rho).subs(s8).subs(s9).subs({R10: R10s, be: bes, th: ths})
rep("A6 154B residual", Z(res + rho*(1-w)*(1+w-2*y)/(3*(w-y))),
    "RA at column 8 <=> (1-w)(1+w-2y)=0")
e2 = b10*(y-1)*Y + b11*(ga-1)*rho
e3 = (b10*(y**2-1)*Y + b11*(ga**2-1)*rho - be3s*rho).subs(Y, sp.solve(e2, Y)[0])
rep("A7 154C residual", Z(e3 - b11*(1-ga)*rho*(y-1)/3), "forces y=1")
# ---------- Part B: EN's 18 survivors (12-digit numbers) ----------
WY = [(0.213599683381, 0.545490770426), (0.296429645166, 0.595265328373),
      (-0.72927807977, 0.838571722578), (0.847664345492, 0.546541017263),
      (0.548866991043, 0.848489351981), (0.0561095774825, 0.583154805369),
      (-0.754207855115, 0.838370226289), (0.207738966791, 0.845656591124),
      (0.261448729648, 0.857318295785), (0.264554955411, 0.857902430745),
      (0.86979269768, 0.320096121912), (0.129452776948, 0.386891681492),
      (0.538556265188, 0.204762450137), (0.565817188501, -0.00154724832922),
      (0.610179747507, 0.096357995422), (0.33161611525, 0.619746535769),
      (0.11464606696, 0.636696371566), (0.130099447487, 0.388648148019)]
vals = [1 + a - 2*b for a, b in WY]
for i, v in enumerate(vals): print("  point %2d: 1+w-2y = % .9f" % (i+1, v), flush=True)
mB = min(abs(v) for v in vals)
rep("B1 1+w-2y != 0 at 18 points (numbers)", mB > 1e-6, "min |.| = %.6f" % mB)
# ---------- Part C: exact certificate on y=(1+w)/2 ----------
p, q, tt = sp.symbols('p q t')
D = lambda x: x**4 - Rq(20, 9)*x**3 + Rq(5, 3)*x**2 - Rq(10, 21)*x + Rq(5, 126)
Dt = lambda x: D(1 - x)
yy = (1 + w)/2
k = sp.numer(sp.together(D(w)*Dt(yy) - Dt(w)*D(yy)))
rep("C0 k(w) nonzero", sp.expand(k) != 0, "degree %d" % sp.degree(k, w))
L1 = [p**(e+2)/Rq(e+2) for e in range(3)]
L2 = [(p*q**(e+2)/Rq(e+2) - q**(e+3)/Rq(e+3))*p*D(p) + p**(e+3)/Rq(e+3)*q*D(q)
      for e in range(3)]
L3 = [yy**e*(1-yy)**2*D(w) - w**e*(1-w)*(1+2*w-3*yy)*D(yy) for e in range(3)]
decided, nfac = True, 0
for f, mult in sp.factor_list(k, w)[1]:
    red = lambda e: sp.rem(sp.expand(e), f, w)
    name = "factor deg %d" % sp.degree(f, w)
    if red(w*(w-1)*(w+1)) == 0:
        print("  excluded (w or y in {0,1}):", f, flush=True); continue
    den = red(D(w) - Dt(w))
    if den == 0 or red(D(w)) == 0:
        print("  excluded (no lambda, or lambda = 0):", f, flush=True); continue
    nfac += 1
    lam = red(D(w)*sp.invert(den, f, w))
    s1 = red((20 - 4*lam)/9 - w - yy)
    s2 = red(((1-lam)*Rq(5, 126) + lam*Rq(1, 126))*sp.invert(red(w*yy), f, w))
    diff = sp.Poly(sp.expand((1-lam)*D(tt) + lam*Dt(tt)
                             - (tt-w)*(tt-yy)*(tt**2 - s1*tt + s2)), tt)
    rep("C1 " + name + ": m_lambda = (t-w)(t-y)(t^2-s1 t+s2) mod f",
        all(red(c) == 0 for c in diff.all_coeffs()))
    disc = red(s1**2 - 4*s2)
    print("  disc(p,q) mod f is", "ZERO (p=q, excluded)" if disc == 0 else "nonzero", flush=True)
    M = sp.Matrix([L1, L2, [red(e) for e in L3]])
    detA = sp.expand(M.det().subs(q, s1 - p))
    r = sp.rem(detA, p**2 - s1*p + s2, p)
    a1, a0 = red(sp.expand(r).coeff(p, 1)), red(sp.expand(r).coeff(p, 0))
    nrm = red(a0**2 + a0*a1*s1 + a1**2*s2)
    good = (nrm != 0) or (disc == 0)
    decided = decided and good
    rep("C2 " + name + ": norm of Det_A nonzero mod f (exact)", good,
        "t=%.0fs" % (time.time() - t0))
rep("C3 at least one admissible factor examined", nfac > 0, "count %d" % nfac)
# ---------- verdict ----------
allA = all(ok)
if allA and decided and nfac > 0:
    print("VERDICT: 154B and 154C algebra exact (part A); y=(1+w)/2 admits no U-block "
          "solution, exact by reduction modulo each irreducible factor (part C); part B "
          "is 12-digit numbers only. Patterns (5,8),(6,8),(5,9),(6,9) of (I5) are empty.")
else:
    print("VERDICT: not decided; see FAIL lines (part A exact algebra, part C exact, "
          "part B numbers).")
print("ALL PASS" if all(ok) else "SOME FAIL", flush=True)
