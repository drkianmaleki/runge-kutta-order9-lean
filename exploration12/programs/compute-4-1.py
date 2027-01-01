# Proposed by claude-fable-5-2 in session 4 of fable_math_run.py, 2026-12-09 11:24.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
R = sp.Rational
x, u, v, w, Y = sp.symbols('x u v w Y')
a32, a42, a43, a52, a53, a54, a62, a63, a64, a65 = sp.symbols('a32 a42 a43 a52 a53 a54 a62 a63 a64 a65')
kap, ga, ep, b0, b1 = sp.symbols('kap ga ep b0 b1')

def conds(ci, r, c, q, qi):
    S = lambda f: sum(r[j]*f(j) for j in r)
    return [S(lambda j: c[j]) - ci**2/2,                         # (R1)
            S(lambda j: c[j]**2) - ci**3/3 - kap*qi,             # (R2)
            S(lambda j: c[j]**3) - ci**4/4 - (ga + ep*ci)*qi,    # (R3)
            S(lambda j: q[j]) - (b0 + b1*ci)*qi]                 # (R4)

c = {2: x, 3: u, 4: v}
q = {2: sp.Integer(0), 3: a32, 4: a42}
e3 = conds(u, {2: a32}, c, q, a32)
e4 = conds(v, {2: a42, 3: a43}, c, q, a42)
sol = {a32: sp.solve(e3[0], a32)[0]}
sol[kap] = sp.solve(e3[1].subs(sol), kap)[0]
sol.update(sp.solve([e.subs(sol) for e in e4[:2]], [a42, a43], dict=True)[0])
sol.update(sp.solve([e3[2].subs(sol), e4[2].subs(sol)], [ga, ep], dict=True)[0])
sol.update(sp.solve([e3[3].subs(sol), e4[3].subs(sol)], [b0, b1], dict=True)[0])

def row5(c5, extra=None):
    E = conds(c5, {2: a52, 3: a53, 4: a54}, c, q, a52)
    return [sp.together(e.subs(sol).subs(extra or {})) for e in E]

print("== 3.2: degenerate values of c5 ==")
for name, c5 in (("c5=0", sp.Integer(0)), ("c5=u", u), ("c5=v", v)):
    E = row5(c5)
    s12 = sp.solve(E[:2], [a53, a54], dict=True)[0]
    r3, r4 = [sp.factor(sp.together(e.subs(s12))) for e in E[2:]]
    print(name, "\n  (R3) residual:", r3, "\n  (R4) residual:", r4)
    print("  a52 from (R3):", [sp.factor(t) for t in sp.solve(r3, a52)],
          " from (R4):", [sp.factor(t) for t in sp.solve(r4, a52)])
print("  reference: a32 =", sol[a32], " a42 =", sp.factor(sol[a42]), " a43 =", sp.factor(sol[a43]))

al = {v: 2*u}
E = row5(v, al)
s12 = sp.solve(E[:2], [a53, a54], dict=True)[0]
print("alpha: residuals of (R3),(R4):", [sp.simplify(e.subs(s12)) for e in E[2:]], "(expected [0, 0])")
r5 = {k: sp.factor(val.subs(a52, Y/x)) for k, val in s12.items()}
print("alpha row 5:", r5, " a42 =", sp.factor(sol[a42].subs(al)), " a43 =", sp.factor(sol[a43].subs(al)),
      " b1 =", sp.factor(sol[b1].subs(al)), " b0 =", sp.factor(sol[b0].subs(al)))

print("== 3.3: branch beta ==")
be = {v: R(3, 2)*u}
q3, A43, vb = sol[a32], sp.factor(sol[a43].subs(be)), R(3, 2)*u
print("a42 =", sp.simplify(sol[a42].subs(be)), " a43 =", A43)
g2, e2 = sp.symbols('g2 e2')
G2 = sp.solve(x**3*q3 - u**4/4 - g2*q3, g2)[0]
E2 = sp.solve(u**3*A43 - vb**4/4 - e2*A43*q3, e2)[0]
print("gamma =", sp.factor(G2), " epsilon =", sp.factor(E2))
eqs = [x*a52 + u*a53 + vb*a54 - w**2/2,
       x**2*a52 + u**2*a53 + vb**2*a54 - w**3/3 - sol[kap]*a52,
       x**3*a52 + u**3*a53 + vb**3*a54 - w**4/4 - G2*a52 - E2*a53*q3]
sb = sp.solve(eqs, [a52, a53, a54], dict=True)
print("number of solutions:", len(sb), "  x*a52 =", sp.factor(x*sb[0][a52]))
for w0 in (sp.Integer(0), u, vb):
    print("  c5 =", w0, "->", [sp.simplify(sb[0][t].subs(w, w0)) for t in (a52, a53, a54)])

print("== 3.5: level 5 in alpha ==")
Am = {(3, 2): sol[a32], (4, 2): sol[a42].subs(al), (4, 3): sol[a43].subs(al),
      (5, 2): Y/x, (5, 3): r5[a53], (5, 4): r5[a54]}
cc = {2: x, 3: u, 4: 2*u, 5: 2*u}
qq = {2: sp.Integer(0), 3: Am[(3, 2)], 4: Am[(4, 2)], 5: Am[(5, 2)]}
rw = lambda i, f: sum(Am[(i, j)]*f(j) for j in range(2, i))
g = {i: rw(i, lambda j: cc[j]*qq[j]) for i in (4, 5)}
d5 = {i: rw(i, lambda j: cc[j]**4) - cc[i]**5/5 for i in (4, 5)}
Lam = lambda t: sp.factor(t[4]*qq[5] - t[5]*qq[4])
print("Lambda(g)  =", Lam(g))
print("Lambda(d5) =", Lam(d5))
print("Lambda(d5 + (2xu/5) g) =", sp.simplify(Lam(d5) + R(2, 5)*x*u*Lam(g)))

print("== 3.6: row 6 in alpha ==")
E6 = conds(w, {2: a62, 3: a63, 4: a64, 5: a65}, {2: x, 3: u, 4: v, 5: v},
           {2: sp.Integer(0), 3: a32, 4: a42, 5: Y/x}, a62)
E6 = [sp.together(e.subs(sol).subs(al)) for e in E6]
s6 = sp.solve(E6, [a62, a63, a64, a65], dict=True)
print("generic c6: solutions", len(s6), {k: sp.factor(val) for k, val in s6[0].items()})
E6t = [sp.together(e.subs(w, 2*u)) for e in E6]
s6t = sp.solve(E6t, [a63, a64, a65], dict=True)
print("c6 = 2u:", {k: sp.factor(val) for k, val in s6t[0].items()} if s6t else "no solution")
