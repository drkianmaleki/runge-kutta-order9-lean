# Proposed by claude-fable-5-2 in session 73 of fable_math_run.py, 2026-12-11 15:56.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

t, s, W, Y, Gm, u = sp.symbols('t s W Y Gm u')
R = sp.Rational

# ---------- A: identities ----------
a = sp.symbols('a0:6'); f = sp.symbols('f0:3')
def lhs(pdeg, phideg):
    p = sum(a[i]*s**i for i in range(pdeg + 1))
    phi = (s - 1)*sum(f[i]*s**i for i in range(phideg))
    P = sp.integrate(p, (s, 0, t))
    Phi = sp.integrate(phi, (s, t, 1))
    return sp.expand(sp.integrate(sp.expand(phi.subs(s, t)*P - Phi*p.subs(s, t)), (t, 0, 1)))
out("A1 l-lemma: int phi P = int Phi p (deg phi <= 2, deg p <= 5; cubic phi, deg p <= 4)",
    lhs(5, 2) == 0 and lhs(4, 3) == 0)

d2 = sp.Matrix([[Gm, Gm**2/2], [Gm**2, Gm**3/3]]).det()
out("A2 delta_g, I_g independent on (t-1)P_1: det = -Gm^4/6", sp.simplify(d2 + Gm**4/6) == 0)

M3 = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Y**2/2, Y**3/3, Y**4/4]])
r = sp.simplify(M3.det()/(W**4*Y**2*(Y - W)**2))
out("A3 Lemma 56.1: det(delta_w, I_w, I_y) = const W^4 Y^2 (Y-W)^2, const != 0",
    r.is_number and r != 0)

out("A4 rows 4/5 at equal q: det [[u,2u],[u^2,4u^2]] = 2u^3",
    sp.expand(sp.Matrix([[u, 2*u], [u**2, 4*u**2]]).det() - 2*u**3) == 0)

q1, q2, q3 = sp.symbols('q1 q2 q3')
w = sp.Matrix([q2 - q3, q3 - q1, q1 - q2])
ortho = sp.expand(sum(w)) == 0 and sp.expand(w[0]*q1 + w[1]*q2 + w[2]*q3) == 0
val = sp.factor(w[0]*q1**2 + w[1]*q2**2 + w[2]*q3**2)
out("A5 triple: w orthogonal to (1,q) has w.q^2 = +-(q1-q2)(q2-q3)(q3-q1)",
    ortho and sp.expand(val**2 - ((q1 - q2)*(q2 - q3)*(q3 - q1))**2) == 0)

bh, ch = sp.symbols('bh ch')
out("A6 Delta_2(h) = b_h (1-c_h)^2/2 under D(1)",
    sp.expand(bh*(1 - ch) - bh*(1 - ch**2)/2 - bh*(1 - ch)**2/2) == 0)

b1, b2, b3 = sp.symbols('b1 b2 b3')
coef = [b1 - b1*q1/q3, b2 - b2*q2/q3, b3 - b3*q3/q3]
out("A7 virtual row: top coefficient 0, lower ones b_t(1 - q_t/q_3)",
    sp.simplify(coef[2]) == 0 and sp.simplify(coef[0] - b1*(1 - q1/q3)) == 0
    and sp.simplify(coef[1] - b2*(1 - q2/q3)) == 0)

bg, bhh, qg, qh = sp.symbols('bg bhh qg qh')
sol = sp.solve([bg*qg + bhh*qh, bg*qg**2 + bhh*qh**2], [bhh, qh], dict=True)
good = [S for S in sol if sp.simplify(S[qh]) != 0]
out("A8 pair: b q orthogonal to (1,q) with q != 0 forces q_h = q_g, b_h = -b_g",
    len(good) == 1 and sp.simplify(good[0][qh] - qg) == 0 and sp.simplify(good[0][bhh] + bg) == 0)

# ---------- B: counting of Lemma 73.2 on random rational data ----------
def rnd(rng, used):
    while True:
        v = R(rng.randint(-40, 40), rng.randint(1, 9))
        if v not in used and v != 0:
            used.add(v)
            return v

def build(n0, groups, rng, repeat_u0=False, bad_pair=False):
    used = set()
    stages = [(R(0), R(0))]                      # stage 1: node 0, q = 0
    for i in range(n0 - 1):
        stages.append((rnd(rng, used), R(0)))
    if repeat_u0:
        stages[-1] = (stages[-2][0], R(0))
    first_pair = True
    for n in groups:
        g = rnd(rng, used)
        if n == 2:
            qq = rnd(rng, set())
            q_second = qq + 1 if (bad_pair and first_pair) else qq
            stages += [(g, qq), (g, q_second)]
            first_pair = False
        else:
            qs = set()
            stages += [(g, rnd(rng, qs)) for _ in range(n)]
    return stages

def nullinfo(stages, n0):
    cols = len(stages)
    rows = [[st[0]**j for st in stages] for j in range(5)]
    rows.append([st[1] for st in stages])
    rows.append([st[0]*st[1] for st in stages])
    ns = sp.Matrix(rows).nullspace()
    on_groups = all(all(v[i] == 0 for i in range(n0)) for v in ns)
    return len(ns), on_groups, cols

for pat in [(5, (2, 2)), (4, (2, 3)), (4, (3, 2)), (3, (3, 3))]:
    res = []
    for seed in (1, 2, 3):
        rng = random.Random(1000*seed + 7*pat[0] + sum(pat[1]))
        dim, og, cols = nullinfo(build(pat[0], pat[1], rng), pat[0])
        res.append(cols == 9 and dim == 2 and og)
    out("B1 pattern %s: rows on U killing P_4(c), q, cq are 2-dim and live on the q-groups" % (pat,),
        all(res))

rng = random.Random(11)
dim, og, cols = nullinfo(build(5, (2, 2), rng, repeat_u0=True), 5)
out("B2 control: two U_0 stages at one node give a row alive on U_0", cols == 9 and not og)
rng = random.Random(12)
dim, og, cols = nullinfo(build(3, (4, 2), rng), 3)
out("B3 control: a group of four q-values gives dimension 3", cols == 9 and dim == 3)
rng = random.Random(13)
dim, og, cols = nullinfo(build(5, (2, 2), rng, bad_pair=True), 5)
out("B4 control: a pair with unequal q gives a row alive on U_0", cols == 9 and not og)
rng = random.Random(14)
dim, og, cols = nullinfo(build(6, (2, 1), rng), 6)
out("B5 control: six stages with q = 0 give a row alive on U_0", cols == 9 and not og)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
