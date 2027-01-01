# Proposed by claude-fable-5-2 in session 70 of fable_math_run.py, 2026-12-11 15:13.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import mpmath as mp

mp.mp.dps = 60
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

W, V, Y = sp.symbols('W V Y')

# ---------- A: Lemma 56.1 in the basis (1-t)^j (used by 70A) ----------
MA = sp.Matrix([[W, W**2, W**3],
                [W**2/2, W**3/3, W**4/4],
                [Y**2/2, Y**3/3, Y**4/4]])
rA = sp.simplify(MA.det()/(W**4*Y**2*(Y - W)**2))
print("  det(delta_w, I_w, I_y) / (W^4 Y^2 (Y-W)^2) =", rA, flush=True)
out("A: det(delta_w, I_w, I_y) = const * W^4 Y^2 (Y-W)^2, const != 0", rA.is_number and rA != 0)

# ---------- B: Theorem 70B ----------
m = sp.symbols('m')
e1 = m*W - Y**2/2
e2 = m*W**2 - Y**3/3
out("B1: position 9 forces Y = 3W/2", zero(e2 - W*e1 - Y**2*(3*W - 2*Y)/6))
Yv = sp.Rational(3, 2)*W
mv = sp.Rational(9, 8)*W
out("B2: a_{10,9} = 9 beta_9 W/(8 beta_10)", zero(e1.subs({Y: Yv, m: mv})) and zero(e2.subs({Y: Yv, m: mv})))
th = sp.simplify((mv*W**3 - Yv**4/4)/mv)
out("B3: theta k_10/beta_10 = -W^3/8", zero(th + W**3/8))
M1 = sp.Matrix([[W, Yv, W**2/2],
                [W**2, Yv**2, W**3/3],
                [W**3 + W**3/8, Yv**3, W**4/4]])
d1 = sp.factor(M1.det())
print("  det(stage 8 in T_a) =", d1, flush=True)
out("B4: det(stage 8 in T_a) = 3 W^7/64", zero(d1 - 3*W**7/64))
M2 = sp.Matrix([[W, Yv, -V**2/2],
                [W**2, Yv**2, -V**3/3],
                [W**3 + W**3/8, Yv**3, -V**4/4]])
d2 = sp.factor(M2.det())
print("  det(stage 8 off T) =", d2, flush=True)
out("B5: det(stage 8 off T) = -3 V^2 W^3 (2V-3W)^2/64", zero(d2 + 3*V**2*W**3*(2*V - 3*W)**2/64))

# ---------- C: column 7 at Y = 2W (70C(b)) ----------
b7, b9, b10, a107, a97, s7 = sp.symbols('b7 b9 b10 a107 a97 s7')
eq = []
for j in (1, 2, 3):
    extra = W**3*(W - V)/4 if j == 3 else 0
    eq.append(b10*a107*W**j + b9*a97*(2*W)**j - b7*V**(j + 1)/(j + 1)
              + s7*b10*(W**(j + 1)/(j + 1) + extra))
sol = sp.solve(eq, [a107, a97, s7], dict=True)[0]
out("C1: sigma_7 = b7 V^2 (2W-V)/(b10 W^3)", zero(sol[s7] - b7*V**2*(2*W - V)/(b10*W**3)))
out("C2: a_{10,7} = b7 V^2 (V-W)/(3 b10 W^2)", zero(sol[a107] - b7*V**2*(V - W)/(3*b10*W**2)))
out("C3: a_{9,7} = b7 V^2 (V-W)/(12 b9 W^2)", zero(sol[a97] - b7*V**2*(V - W)/(12*b9*W**2)))

# ---------- D: node sets and tests T0..T3 ----------
t, e0, e1s = sp.symbols('t e0 e1')
Pi6 = t*(t - 1)*(t - (1 - W))*(t - (1 - 2*W))*(t**2 + e1s*t + e0)
I = [sp.integrate(sp.expand(Pi6*t**j), (t, 0, 1)) for j in range(3)]
s = sp.solve(I[:2], [e0, e1s], dict=True)[0]
elim = sp.factor(sp.together(I[2].subs(s)))
num = sp.numer(elim)
print("  eliminant in W:", sp.factor(num), flush=True)
w = sp.symbols('w')
BI = 4704*w**6 - 17640*w**5 + 26852*w**4 - 21098*w**3 + 8932*w**2 - 1897*w + 152
print("  INFO: BI's sextic at w = 1 - W divides the eliminant:",
      sp.rem(sp.Poly(num, W), sp.Poly(sp.expand(BI.subs(w, 1 - W)), W)).is_zero, flush=True)
den0 = sp.denom(sp.together(s[e0]))
den1 = sp.denom(sp.together(s[e1s]))

def mpf(x):
    return mp.mpf(str(sp.N(x, 70)))

def tests(Wv, w4, w3):
    w2, w1 = 1 - 2*Wv, 1 - Wv
    nodes = [mp.mpf(0), w4, w3, w2, w1, mp.mpf(1)]
    A = mp.matrix(6, 6)
    rhs = mp.matrix(6, 1)
    for j in range(6):
        rhs[j] = mp.mpf(1)/(j + 1)
        for i in range(6):
            A[j, i] = nodes[i]**j
    be = mp.lu_solve(A, rhs)
    ex = max(abs(sum(be[i]*nodes[i]**j for i in range(6)) - mp.mpf(1)/(j + 1)) for j in (6, 7, 8))
    b1, bp, b7v, b9v, b10v, b12 = [be[i] for i in range(6)]
    heavy = min(abs(be[i]) for i in range(6)) > mp.mpf(10)**(-30)
    five = nodes[:5]
    def P5p(i):
        p = mp.mpf(1)
        for j in range(5):
            if j != i:
                p *= (five[i] - five[j])
        return p
    Vv, Pv = 1 - w3, 1 - w4
    Mm = mp.matrix(3, 3)
    rr = mp.matrix(3, 1)
    for j in (1, 2, 3):
        extra = Wv**3*(Wv - Vv)/4 if j == 3 else 0
        Mm[j - 1, 0] = b10v*Wv**j
        Mm[j - 1, 1] = b9v*(2*Wv)**j
        Mm[j - 1, 2] = b10v*(Wv**(j + 1)/(j + 1) + extra)
        rr[j - 1] = b7v*Vv**(j + 1)/(j + 1)
    x = mp.lu_solve(Mm, rr)
    a107v, a97v, s7v = x[0], x[1], x[2]
    hand = abs(s7v - b7v*Vv**2*(2*Wv - Vv)/(b10v*Wv**3)) < mp.mpf(10)**(-40)
    s9v = -4*b9v/b10v
    a109v = 4*Wv*b9v/b10v
    Qv = [mp.mpf(1), P5p(4)/(s9v*P5p(3)), P5p(4)/(s7v*P5p(2))]
    pts = [w1, w2, w3]
    Mq = mp.matrix(3, 3)
    rq = mp.matrix(3, 1)
    for i in range(3):
        rq[i] = Qv[i]
        for j in range(3):
            Mq[i, j] = pts[i]**j
    q = mp.lu_solve(Mq, rq)
    Q = lambda z: q[0] + q[1]*z + q[2]*z**2
    Rint = lambda z: q[0]*z**2/2 + q[1]*z**3/3 + q[2]*z**4/4
    sc0 = abs(q[0])*w4**2/2 + abs(q[1])*abs(w4)**3/3 + abs(q[2])*w4**4/4
    T = [Rint(w4)/sc0]
    Q4 = Q(w4)
    if abs(Q4) < mp.mpf(10)**(-30):
        T += [mp.mpf(1)]*3          # Q(w_4) = 0 contradicts mu != 0
    else:
        sp4 = P5p(4)/(Q4*P5p(1))
        a7p = Rint(w3)/(w4*Q4)
        a9p = (Rint(w2) - a97v*w3*Q(w3))/(w4*Q4)
        a10p = (Rint(w1) - a107v*w3*Q(w3) - a109v*w2*Q(w2))/(w4*Q4)
        for j in (1, 2, 3):
            extra = Wv**3*(Wv - Pv)/4 if j == 3 else 0
            terms = [b10v*a10p*Wv**j, b9v*a9p*(2*Wv)**j, b7v*a7p*Vv**j,
                     -bp*Pv**(j + 1)/(j + 1), sp4*b10v*(Wv**(j + 1)/(j + 1) + extra)]
            T.append(sum(terms)/sum(abs(z) for z in terms))
    return ex, heavy, hand, T

roots = list(dict.fromkeys(sp.Poly(num, W).real_roots()))
n_sets, survivors, all_exact, all_hand = 0, 0, True, True
tiny = mp.mpf(10)**(-25)
for r in roots:
    if abs(sp.N(den0.subs(W, r), 30)) < 1e-20 or abs(sp.N(den1.subs(W, r), 30)) < 1e-20:
        continue
    Wv = mpf(r)
    e0v, e1v = mpf(s[e0].subs(W, r)), mpf(s[e1s].subs(W, r))
    disc = e1v**2 - 4*e0v
    if disc <= mp.mpf(10)**(-30):
        print("  W =", mp.nstr(Wv, 15), ": companion nodes not real and distinct", flush=True)
        continue
    x1, x2 = (-e1v + mp.sqrt(disc))/2, (-e1v - mp.sqrt(disc))/2
    allnodes = [mp.mpf(0), x1, x2, 1 - 2*Wv, 1 - Wv, mp.mpf(1)]
    dmin = min(abs(allnodes[i] - allnodes[j]) for i in range(6) for j in range(i))
    if dmin < mp.mpf(10)**(-20):
        print("  W =", mp.nstr(Wv, 15), ": two nodes coincide", flush=True)
        continue
    for (w4, w3) in ((x1, x2), (x2, x1)):
        ex, heavy, hand, T = tests(Wv, w4, w3)
        n_sets += 1
        all_exact = all_exact and ex < mp.mpf(10)**(-40) and heavy
        all_hand = all_hand and hand
        dead = any(abs(z) > tiny for z in T)
        survivors += 0 if dead else 1
        print("  W =", mp.nstr(Wv, 15), " w4 =", mp.nstr(w4, 15), " w3 =", mp.nstr(w3, 15),
              " T0..T3 =", [mp.nstr(z, 8) for z in T], " ->", "dead" if dead else "SURVIVES", flush=True)

print("  admissible node sets (with assignment):", n_sets, flush=True)
out("D0: every node set is a degree-8 rule with six nonzero weights", all_exact and n_sets > 0)
out("D1: numerical column 7 agrees with the hand formula for sigma_7", all_hand)
out("D2: no admissible node set has T0 = T1 = T2 = T3 = 0 ((X5-0) and every five-node leaf empty)",
    survivors == 0)
print("ALL PASS" if ok_all else "SOME FAIL (a survivor in D2 is a candidate structure)", flush=True)
