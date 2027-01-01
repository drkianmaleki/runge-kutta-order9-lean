# COPY of compute-153-1.py (Script EX, session 153) with ONE line changed; made by fix_153.py on 28 December 2026.
# The original stops in part B with "AttributeError: 'int' object has no attribute 'subs'": for the last column
# the sum over later stages is empty, Python's sum() returns the plain integer 0, and the script calls .subs on it.
# The changed line wraps that entry in sp.sympify(). The entry is the equation 0 = 0 and is dropped on the next
# line, so no test changes. Everything below this header is the original text.
# Proposed by claude-fable-5-2 in session 153 of fable_math_run.py, 2026-12-27 21:04.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

# Script EX (session 153). Parts A-C and D0 exact (sympy); D1, D2 at 60 digits (mpmath).
import sympy as sp, mpmath as mp, itertools, time
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name, flush=True)
Rq = sp.Rational
def tab(s):
    return [[sp.Symbol('a%d_%d' % (l+1, j+1)) if j < l else sp.Integer(0)
             for j in range(s)] for l in range(s)]
def d12(s, b, c, a):
    D1 = [sum(b[l]*a[l][j] for l in range(j+1, s)) - b[j]*(1 - c[j]) for j in range(s)]
    D2 = [sum(b[l]*c[l]*a[l][j] for l in range(j+1, s)) - b[j]*(1 - c[j]**2)/2 for j in range(s)]
    return D1, D2

# A: identity (T)
s = 5; b = sp.symbols('b1:6'); c = sp.symbols('c1:6'); a = tab(s)
D1, D2 = d12(s, b, c, a)
Tid = [sum(b[l]*(c[l]-1)*a[l][j] for l in range(j+1, s)) + b[j]*(1-c[j])**2/2 for j in range(s)]
check("A1 identity (T): Delta_2 - Delta_1 = sum b_l(c_l-1)a_lj + b_j(1-c_j)^2/2 (s = 5)",
      all(sp.expand(D2[j] - D1[j] - Tid[j]) == 0 for j in range(s)))

# B: Lemma 42.1 on node patterns (unit ideal after b_k = 1)
def lemma_pattern(s, nodes, lam):
    b = sp.symbols('b1:%d' % (s+1)); a = tab(s)
    D1, D2 = d12(s, b, nodes, a)
    eqs = list(D1) + [D2[j] for j in range(s) if nodes[j] != lam]
    eqs += [sum(D2[l]*a[l][j] for l in range(j+1, s)) for j in range(s)]
    ga = [a[l][j] for l in range(s) for j in range(l)]
    for k in range(s):
        if nodes[k] == lam or nodes[k] == 1:
            continue
        sub = [sp.expand(sp.sympify(e).subs(b[k], 1)) for e in eqs]
        sub = [e for e in sub if e != 0]
        if any(e.is_number for e in sub):
            continue                      # a nonzero constant: unit ideal
        if not sub:
            return False
        G = sp.groebner(sub, *(ga + [b[i] for i in range(s) if i != k]), order='grevlex')
        if list(G.exprs) != [sp.Integer(1)]:
            return False
    return True
def run(name, s, alphabet, lam, budget):
    pats = [p for p in itertools.product(alphabet, repeat=s) if any(x != lam and x != 1 for x in p)]
    bad = []; n = 0; t1 = time.time()
    for p in pats:
        if time.time() - t1 > budget:
            break
        n += 1
        if not lemma_pattern(s, list(p), lam):
            bad.append(p)
    print("   %s: covered %d of %d patterns, bad patterns: %s" % (name, n, len(pats), bad), flush=True)
    check(name, (not bad) and n == len(pats))
lam0, y1, y2, one = Rq(1, 3), Rq(1, 5), Rq(3, 4), sp.Integer(1)
run("B1 Lemma 42.1, s = 3, lambda = 1/3, nodes in {1/3, 1, 1/5, 3/4}", 3, [lam0, one, y1, y2], lam0, 120)
run("B2 Lemma 42.1, s = 3, lambda = 1, nodes in {1, 1/5, 3/4}", 3, [one, y1, y2], one, 60)
run("B3 Lemma 42.1, s = 4, lambda = 1/3, nodes in {1/3, 1, 1/5}", 4, [lam0, one, y1], lam0, 240)
run("B4 Lemma 42.1, s = 4, lambda = 1, nodes in {1, 1/5}", 4, [one, y1], one, 60)

# C: 42B(a) on order-4 methods with D(1)
def method_test(A, b, c):
    s = 4; C = sp.diag(*c); e = sp.ones(s, 1); I = sp.eye(s)
    D1 = b*A - b*(I - C); D2 = b*C*A - b*(I - C*C)/2
    oc = [(b*e)[0] - 1, (b*c)[0] - Rq(1, 2), (b*C*c)[0] - Rq(1, 3), (b*A*c)[0] - Rq(1, 6),
          (b*C*C*c)[0] - Rq(1, 4), (b*C*A*c)[0] - Rq(1, 8), (b*A*C*c)[0] - Rq(1, 12),
          (b*A*A*c)[0] - Rq(1, 24)]
    rk = sp.Matrix.vstack(D2, D2*C, D2*A).rank()
    return all(x == 0 for x in D1) and all(x == 0 for x in oc) and A*e == c, rk, D2*A
A4 = sp.Matrix([[0, 0, 0, 0], [Rq(1, 2), 0, 0, 0], [0, Rq(1, 2), 0, 0], [0, 0, 1, 0]])
good, rk, d2a = method_test(A4, sp.Matrix([[Rq(1, 6), Rq(1, 3), Rq(1, 3), Rq(1, 6)]]), sp.Matrix([0, Rq(1, 2), Rq(1, 2), 1]))
check("C1 RK4: order 4, D(1), rank(Delta_2, c Delta_2, Delta_2 A) = 2, Delta_2 A = (-1/48, 1/48, 0, 0)",
      good and rk == 2 and list(d2a) == [-Rq(1, 48), Rq(1, 48), 0, 0])
def order4(u, v):
    c = [sp.Integer(0), u, v, sp.Integer(1)]; B = sp.symbols('B1:5')
    sol = sp.solve([sum(B[i]*c[i]**k for i in range(4)) - Rq(1, k+1) for k in range(4)], B, dict=True)[0]
    b = [sol[x] for x in B]; a43 = b[2]*(1 - v)/b[3]
    x32, x42 = sp.symbols('x32 x42')
    so = sp.solve([b[2]*x32 + b[3]*x42 - b[1]*(1 - u),
                   b[2]*v*u*x32 + b[3]*(u*x42 + v*a43) - Rq(1, 8)], [x32, x42], dict=True)[0]
    a32, a42 = so[x32], so[x42]
    A = sp.Matrix([[0, 0, 0, 0], [u, 0, 0, 0], [v - a32, a32, 0, 0], [1 - a42 - a43, a42, a43, 0]])
    return A, sp.Matrix([b]), sp.Matrix(c)
res = [method_test(*order4(u, v))[:2] for (u, v) in
       [(Rq(1, 3), Rq(2, 3)), (Rq(1, 4), Rq(3, 5)), (Rq(2, 5), Rq(7, 9)), (Rq(1, 5), Rq(4, 7))]]
print("   C2 (order 4 and D(1) hold, rank):", res, flush=True)
check("C2 four order-4 methods with distinct nodes: D(1) holds and the rank is >= 2",
      all(g and r >= 2 for g, r in res))

# D: Proposition 153C(a)
x, yv, sv, t = sp.symbols('x y s t')
Mx = sp.integrate((sv - 1)*(sv - yv), (sv, x, 1))
check("D0 M(x) = int_x^1 (s-1)(s-y) ds = (1-x)^2 (3y-2x-1)/6",
      sp.expand(Mx - (1 - x)**2*(3*yv - 2*x - 1)/6) == 0)
mp.mp.dps = 60
Ds = t**4 - Rq(20, 9)*t**3 + Rq(5, 3)*t**2 - Rq(10, 21)*t + Rq(5, 126)
Df = lambda z: mp.polyval([mp.mpf(1), -mp.mpf(20)/9, mp.mpf(5)/3, -mp.mpf(10)/21, mp.mpf(5)/126], z)
Jf = lambda z: mp.polyval([mp.mpf(1), -mp.mpf(12)/7, mp.mpf(6)/7, -mp.mpf(4)/35], z)
def zint(e, X, p, q):                      # int_0^X s (s-p)(s-q) s^e ds
    return X**(e+4)/(e+4) - (p + q)*X**(e+3)/(e+3) + p*q*X**(e+2)/(e+2)
def dep(p, q, w, y):
    L3 = [y**e*(1 - y)**2*Df(w) - w**e*(1 - w)*(1 + 2*w - 3*y)*Df(y) for e in range(3)]
    L4 = [mp.det(mp.matrix([[zint(e, X, p, q), X*Df(X), X*Jf(X)] for X in (p, q, w)])) for e in range(3)]
    cr = [L3[1]*L4[2] - L3[2]*L4[1], L3[2]*L4[0] - L3[0]*L4[2], L3[0]*L4[1] - L3[1]*L4[0]]
    n3 = mp.sqrt(mp.fsum(z*z for z in L3)); n4 = mp.sqrt(mp.fsum(z*z for z in L4))
    if n3 == 0 or n4 == 0:
        return mp.inf
    return mp.sqrt(mp.fsum(z*z for z in cr))/(n3*n4)
used = 0; worst = mp.mpf(0)
for lm in [Rq(1), Rq(1, 2), Rq(3, 10), Rq(7, 10), Rq(9, 10), Rq(6, 5), Rq(7, 4), Rq(2), Rq(3), Rq(1, 5)]:
    m = sp.Poly(sp.expand((1 - lm)*Ds + lm*Ds.subs(t, 1 - t)), t)
    if m.degree() != 4 or m.count_roots() != 4:
        print("   lambda = %s: not four distinct real roots, skipped" % lm, flush=True); continue
    rts = mp.polyroots([mp.mpf(cf.p)/mp.mpf(cf.q) for cf in m.all_coeffs()], maxsteps=500, extraprec=400)
    rts = [mp.re(r) for r in rts]
    wl = max(dep(*perm) for perm in itertools.permutations(rts))
    used += 1; worst = max(worst, wl)
    print("   lambda = %s: largest |L3 x L4|/(|L3||L4|) over 24 orderings = %s" % (lm, mp.nstr(wl, 5)), flush=True)
check("D1 L3 is proportional to L4 on root quadruples of m_lambda (at least 3 values of lambda, 60 digits)",
      used >= 3 and worst < mp.mpf(10)**(-40))
ctl = dep(mp.mpf(1)/5, mp.mpf(2)/5, mp.mpf(3)/5, mp.mpf(4)/5)
print("   control (1/5, 2/5, 3/5, 4/5):", mp.nstr(ctl, 5), flush=True)
check("D2 control: off the twin set L3 and L4 are not proportional (the test has power)", ctl > mp.mpf(10)**(-6))

print("ALL PASS" if ok else "SOME FAIL", flush=True)
print("Verdict: A, B, C, D0 exact; B is exhaustive only for s = 3, 4 on the alphabets named (a test of", flush=True)
print("Lemma 42.1, not a proof for general s); D1, D2 are 60-digit numbers, not a certificate.", flush=True)
print("Not tested: Theorem 153A (no 12-stage data), Proposition 153C(b), (c).", flush=True)
