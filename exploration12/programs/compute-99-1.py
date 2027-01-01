# Proposed by claude-fable-5-2 in session 99 of fable_math_run.py, 2026-12-16 12:48.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
R = sp.Rational
t, v, w, c, b9, b11, a119, a1110, a109 = sp.symbols('t v w c b9 b11 a119 a1110 a109')
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

phi1 = (t - 1)*(t - (1 + 2*w)/3)
I1 = sp.integrate(phi1, (t, v, 1))
out("Y1 int_v^1 phi_1 = (1-v)^2 (w-v)/3", sp.expand(I1 - (1 - v)**2*(w - v)/3) == 0)

b12a129 = b9*(1 - v) - b11*a119                       # D(1) at column 9, b_10 = 0
D2_9 = b11*a119*w + b12a129 - b9*(1 - v**2)/2
nu1_9 = b11*a119*phi1.subs(t, w) + b12a129*phi1.subs(t, 1) - b9*I1
out("Y2 Delta_2(9) = b11 a119 (w-1) + b9 (1-v)^2/2; nu_1(9) = b11 a119 (1-w)^2/3 - b9 (1-v)^2 (w-v)/3",
    sp.expand(D2_9 - (b11*a119*(w - 1) + b9*(1 - v)**2/2)) == 0
    and sp.expand(nu1_9 - (b11*a119*(1 - w)**2/3 - b9*(1 - v)**2*(w - v)/3)) == 0)

thp = 3*(w - c)/(1 - w)                               # c = c_10
r9 = sp.together(2*(1 - w)*((v - w)*D2_9 - thp*nu1_9)
                 + 2*b11*a119*(1 - w)**2*(v - c) - b9*(1 - v)**2*(v - w)*(1 + 2*c - 3*w))
D2_10 = b11*a1110*(w - 1); D2_11 = b11*(1 - w)**2/2
r9p = D2_10*a109 + D2_11*a119 - R(3, 2)*nu1_9 \
      - (-b11*a1110*a109*(1 - w) + b9*(1 - v)**2*(w - v)/2)
out("Y3 (R9) and (R9') are the stage-9 entries of (c-w)Delta_2 = theta' nu_1 and Delta_2 A = (3/2) nu_1",
    sp.simplify(r9) == 0 and sp.expand(r9p) == 0)

sol = sp.solve(sp.Eq(D2_9, 0), a119)[0]
out("Y4 Delta_2(9) = 0 and nu_1(9) = 0 force b9 (1-v)^2 (1+2v-3w)/6 = 0",
    sp.simplify(nu1_9.subs(a119, sol) - b9*(1 - v)**2*(1 + 2*v - 3*w)/6) == 0)

random.seed(99)
def distinct(n):
    s = set()
    while len(s) < n:
        s.add(R(random.randint(-12, 12), random.randint(1, 7)))
    return list(s)
good5, good6 = True, True
for trial in range(6):
    nd = distinct(5)
    V = sp.Matrix(4, 5, lambda k, i: nd[i]**k)
    ns = V.nullspace()
    piprime = [sp.prod([nd[i] - nd[j] for j in range(5) if j != i]) for i in range(5)]
    lam = sp.Matrix([1/p for p in piprime])
    co = [R(random.randint(-5, 5)) for _ in range(4)]
    Q = lambda z: co[0] + co[1]*z + co[2]*z**2 + co[3]*z**3
    good5 = good5 and len(ns) == 1 and V*lam == sp.zeros(4, 1) \
        and sum(Q(nd[i])/piprime[i] for i in range(5)) == 0 \
        and sum(nd[i]**4/piprime[i] for i in range(5)) == 1
    nd4 = distinct(4); nodes = nd4 + [nd4[random.randint(0, 3)]]
    j = nd4.index(nodes[4])
    V2 = sp.Matrix(4, 5, lambda k, i: nodes[i]**k)
    ns2 = V2.nullspace()
    pair = sp.zeros(5, 1); pair[j] = 1; pair[4] = -1
    good6 = good6 and len(ns2) == 1 and V2*pair == sp.zeros(4, 1)
out("Y5 five distinct nodes: rows killing P_3 are the line 1/Pi'; sum Q/Pi' = 0 for cubics, = 1 for t^4", good5)
out("Y6 five stages on four node values: rows killing P_3 are the pair difference (all node sums zero)", good6)

print("VERDICT: all checks exact; this script checks algebra only and decides no leaf.", flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
