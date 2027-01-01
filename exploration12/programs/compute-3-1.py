# Proposed by claude-fable-5-2 in session 3 of fable_math_run.py, 2026-12-09 11:14.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
x, u, v, w = sp.symbols('x u v w')
a32, a42, a43, a52, a53, a54 = sp.symbols('a32 a42 a43 a52 a53 a54')
kap, ga, ep, b0, b1 = sp.symbols('kap ga ep b0 b1')
c = {2: x, 3: u, 4: v, 5: w}
row = {3: {2: a32}, 4: {2: a42, 3: a43}, 5: {2: a52, 3: a53, 4: a54}}
q = {2: sp.Integer(0), 3: a32, 4: a42, 5: a52}          # q_i = a_i2, q_2 = 0
def conds(i):
    r, ci = row[i], c[i]
    S = lambda f: sum(r[j]*f(j) for j in r)
    return [S(lambda j: c[j]) - ci**2/2,                            # (R1)
            S(lambda j: c[j]**2) - ci**3/3 - kap*q[i],              # (R2)
            S(lambda j: c[j]**3) - ci**4/4 - (ga + ep*ci)*q[i],     # (R3)
            S(lambda j: q[j]) - (b0 + b1*ci)*q[i]]                  # (R4)
sol = {}
sol[a32] = sp.solve(conds(3)[0], a32)[0]
sol[kap] = sp.solve(conds(3)[1].subs(sol), kap)[0]
sol.update(sp.solve([e.subs(sol) for e in conds(4)[:2]], [a42, a43], dict=True)[0])
sol.update(sp.solve([conds(3)[2].subs(sol), conds(4)[2].subs(sol)], [ga, ep], dict=True)[0])
sol.update(sp.solve([conds(3)[3].subs(sol), conds(4)[3].subs(sol)], [b0, b1], dict=True)[0])
print("a43 =", sp.factor(sol[a43]))
print("a42 =", sp.factor(sol[a42]))
print("b1  =", sp.factor(sol[b1]), "  b0 + b1*u =", sp.simplify(sol[b0] + sol[b1]*u))
E5 = [sp.together(e.subs(sol)) for e in conds(5)]
unk = [a52, a53, a54]
M = sp.Matrix([[sp.diff(e, t) for t in unk] + [e.subs({t: 0 for t in unk})] for e in E5])
print("row 5 linear in its entries:",
      all(sp.simplify(sp.diff(e, s, t)) == 0 for e in E5 for s in unk for t in unk))
print("det of augmented 4x4 matrix =", sp.factor(M.det()))
random.seed(3)
done = 0
while done < 6:
    vals = {s: sp.Rational(random.randint(-40, 40), random.randint(1, 9)) for s in (x, u, v, w)}
    xs, us, vs, ws = (vals[s] for s in (x, u, v, w))
    if 0 in (xs, us, vs, ws) or len({us, vs, ws}) < 3 or 3*us == 2*vs:
        continue
    Mn = M.subs(vals)
    print("ranks (coefficients, augmented):", Mn[:, :3].rank(), Mn.rank(), "(expected 3 4)")
    done += 1
