# Proposed by claude-fable-5-2 in session 71 of fable_math_run.py, 2026-12-11 15:26.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
import random

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)
def zero(e):
    return sp.simplify(sp.together(e)) == 0

x, u, t, q5 = sp.symbols('x u t q5')
q3, q4 = u**2/(2*x), -2*u**2/x
kap = x**2 - 2*x*u/3

# ---------- A: rows ----------
out("A1 row 3: d_3 gives kappa = x^2 - 2xu/3", zero(x**2*q3 - u**3/3 - kap*q3))
a43 = 4*u
out("A2 row 4: stage order, d_3, Aq with a_43 = 4u",
    zero(x*q4 + u*a43 - 2*u**2) and zero(x**2*q4 + u**2*a43 - sp.Rational(8, 3)*u**3 - kap*q4)
    and zero(a43*q3 + u*q4))
a3, a4, a5 = sp.symbols('a3 a4 a5')
def row_eqs(ci, qi, q5v, with5=True):
    s5 = a5 if with5 else 0
    return [x*qi + u*a3 + 2*u*(a4 + s5) - ci**2/2,
            x**2*qi + u**2*a3 + 4*u**2*(a4 + s5) - ci**3/3 - kap*qi,
            a3*q3 + a4*q4 + s5*q5v - (u - ci)*qi]
e5 = row_eqs(2*u, 0, 0, with5=False)
s5 = sp.solve([e5[0], e5[2]], [a3, a4], dict=True)[0]
out("A3 row 5 (q_5 = 0): a_53 = 4u/3, a_54 = u/3, d_3 holds",
    zero(s5[a3] - 4*u/3) and zero(s5[a4] - u/3) and zero(e5[1].subs(s5)))
M = sp.Matrix([[u, 2*u, 2*u], [u**2, 4*u**2, 4*u**2], [q3, q4, q5]])
out("A4 det of the row-6 system = 2u^3 (q_5 - q_4)", zero(M.det() - 2*u**3*(q5 - q4)))
s = sp.solve(row_eqs(2*u, 0, 0), [a3, a4, a5], dict=True)[0]
out("A5 row 6 at node 2u, q_6 = q_5 = 0: equals row 5",
    zero(s[a3] - 4*u/3) and zero(s[a4] - u/3) and zero(s[a5]))
s = sp.solve(row_eqs(0, 0, q5), [a3, a4, a5], dict=True)[0]
out("A6 row 6 at node 0, q_6 = 0: zero row", all(zero(s[v]) for v in (a3, a4, a5)))
s = sp.solve(row_eqs(u, q3, 0), [a3, a4, a5], dict=True)[0]
out("A7 row 6 at node u, q_6 = q_3, q_5 = 0: equals row 3", all(zero(s[v]) for v in (a3, a4, a5)))
pi = t*(t - u)*(t - 2*u)
G0 = sp.integrate(sp.expand(pi), (t, 0, t))
P = -t**2*(t - 2*u)/(2*u)
out("A8 G_0 = t^2 (t-2u)^2/4 = -(u/2)(t-2u) P", zero(G0 - t**2*(t - 2*u)**2/4) and zero(G0 + (u/2)*(t - 2*u)*P))
L = (x*u/2)*(t - 2*u)
out("A9 row 3 fixes the q-coefficient; P(u) = u^2/2 = Y_3",
    zero(G0.subs(t, u) + L.subs(t, u)*q3) and zero(P.subs(t, u) - u**2/2))

# ---------- B: dimension counts on U (8 stages) ----------
random.seed(71)
def dimR(nodes, deg):
    V = sp.Matrix([[sp.Rational(c)**j for c in nodes] for j in range(deg + 1)])
    return len(nodes) - V.rank()
okB = True
for trial in range(3):
    base = random.sample(range(1, 40), 8)
    base = [sp.Rational(b, 41) for b in base]
    pats = {8: base,
            7: base[:7] + [base[0]],
            6: base[:6] + [base[0], base[1]],
            5: base[:5] + [base[0], base[0], base[1]],
            4: base[:4] + [base[0], base[0], base[1], base[2]]}
    want4 = {8: 3, 7: 3, 6: 3, 5: 3, 4: 4}
    want5 = {8: 2, 7: 2, 6: 2, 5: 3, 4: 4}
    for nu, nodes in pats.items():
        okB = okB and dimR(nodes, 4) == want4[nu] and dimR(nodes, 5) == want5[nu]
    six = base[:6]
    mom = []
    for j in range(6):
        tot = 0
        for i in range(6):
            d = 1
            for l in range(6):
                if l != i:
                    d *= (six[i] - six[l])
            tot += six[i]**j/d
        mom.append(tot)
    okB = okB and mom[:5] == [0]*5 and mom[5] == 1
out("B1 dim of rows on U killing P_4 / P_5: (3,3,3,3,4) / (2,2,2,3,4) for nu_U = 8..4; "
    "six-node measure kills P_4 and has c^5-moment 1", okB)

# ---------- C: small linear algebra ----------
p1, p2, p3 = sp.symbols('p1 p2 p3')
theta = [p2 - p3, p3 - p1, p1 - p2]
qs = [p1, p2, p3]
out("C1 theta kills 1 and q; theta.q^2 = (p1-p2)(p1-p3)(p2-p3)",
    zero(sum(theta)) and zero(sum(a*b for a, b in zip(theta, qs)))
    and zero(sum(a*b**2 for a, b in zip(theta, qs)) - (p1 - p2)*(p1 - p3)*(p2 - p3)))
Mw = sp.Matrix([[p1, p2], [p1**2, p2**2]])
out("C2 weight lemma: det = p1 p2 (p2 - p1)", zero(Mw.det() - p1*p2*(p2 - p1)))
sig = [p2/(p2 - p1), -p1/(p2 - p1)]
out("C3 virtual row: sum sigma = 1, sigma.q = 0", zero(sum(sig) - 1) and zero(sig[0]*p1 + sig[1]*p2))
W, Y = sp.symbols('W Y')
MA = sp.Matrix([[W, W**2, W**3], [W**2/2, W**3/3, W**4/4], [Y**2/2, Y**3/3, Y**4/4]])
r = sp.simplify(MA.det()/(W**4*Y**2*(Y - W)**2))
out("C4 Lemma 56.1: det(delta_w, I_w, I_y) = const * W^4 Y^2 (Y-W)^2, const != 0", r.is_number and r != 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
