# Proposed by claude-fable-5-2 in session 8 of fable_math_run.py, 2026-12-09 12:19.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

u, Y, w6, w7, s, t, rho = sp.symbols('u Y w6 w7 s t rho')
R = sp.Rational
D = lambda v: v**4 - R(20, 9)*v**3 + R(5, 3)*v**2 - R(10, 21)*v + R(5, 126)
P = lambda v: -v**2*(v - 2*u)/(2*u)
pi = lambda v: v*(v - u)*(v - 2*u)
Gam = lambda v: v**2*(v - u)*(v - R(13, 6)*u)

# ---------------- Part A: rows 3..8, column 2 eliminated ----------------
nodes, Ys, Gs = [u], [u**2/2], [sp.Integer(0)]          # stage 3

def add_row(name, si, Yi, extra, use):
    n = len(nodes)
    coef = list(sp.symbols('a%s_3:%d' % (name, n + 3)))
    S = lambda f: sum(coef[k]*f(nodes[k], Ys[k]) for k in range(n))
    res = [S(lambda c, y: c) - (si**2/2 - Yi),
           S(lambda c, y: c**2) - (si**3/3 - 2*u*Yi/3),
           S(lambda c, y: c**3) - (si**4/4 + (u*si/2 - u**2)*Yi),
           S(lambda c, y: y) - (u - si)*Yi,
           S(lambda c, y: c**4 + R(2, 5)*u*c*y) - (si**5/5 + R(2, 5)*u*(si**2 - 2*u**2)*Yi)]
    sol = sp.solve([res[k] for k in use], coef + extra, dict=True)[0]
    cv = [sp.factor(sp.sympify(cf).subs(sol)) for cf in coef]
    Yv = sp.factor(sp.sympify(Yi).subs(sol))
    print('row', name, 'residuals:', [sp.simplify(r.subs(sol)) for r in res])
    G = sp.factor(sum(cv[k]*nodes[k]*Ys[k] for k in range(n)))
    nodes.append(si); Ys.append(Yv); Gs.append(G)
    return cv, Yv, G

Y4, Y6, Y7 = sp.symbols('Y4 Y6 Y7')
a4, y4, G4 = add_row('4', 2*u, Y4, [Y4], [0, 3])
a5, y5, G5 = add_row('5', 2*u, Y, [], [0, 1])
a6, y6, G6 = add_row('6', w6, Y6, [Y6], [0, 1, 2, 3])
a7, y7, G7 = add_row('7', w7, Y7, [Y7], [0, 1, 2, 3, 4])
a8, y8, G8 = add_row('8', s, P(s) + rho, [], [0, 1, 2, 3, 4])
print('Y4, x g4, x g5:', y4, G4, sp.factor(G5))
print('Y6-P, Y7-P, a76:', sp.simplify(y6 - P(w6)), sp.simplify(y7 - P(w7)), a7[3])
print('G6-Gam, G7-Gam:', sp.simplify(G6 - Gam(w6)), sp.simplify(G7 - Gam(w7)))
M8 = a8[3]*w6*pi(w6) + a8[4]*w7*pi(w7)
print('M8 check:', sp.simplify(M8 - s*(u/2)*(s - 2*u)*rho))
print('x g8 formula check:', sp.simplify(
    G8 - (Gam(s) + (s**2 - R(15, 4)*u*s + R(13, 6)*u**2)*rho - R(5, 2)*M8/u)))

f0, f1, f2, lam = sp.symbols('f0 f1 f2 lam')
eq = lambda i: nodes[i]*D(nodes[i]) - (f0 + f1*nodes[i] + f2*nodes[i]**2)*Ys[i] - lam*Gs[i]
sol = sp.solve([eq(0), eq(1), eq(2), eq(3)], [f0, f1, f2, lam], dict=True)[0]
print('lambda + 3 D(2u)/u^3:', sp.simplify(sol[lam] + 3*D(2*u)/u**3))
tau = 2*u
Kc = 63*tau**3 - 112*tau**2 + 63*tau - 12
T6 = tau - w6 - w7 - 2*w6*w7*Kc
print('stage-7 residual / T6:', sp.factor(sp.cancel(sp.together(eq(4).subs(sol))/T6)))
w7s = sp.solve(T6, w7)[0]
rho8 = sp.solve(sp.together(eq(5).subs(sol)), rho)[0]
H = R(5, 126)*(t - u)*(t - 2*u)*(t - w6)*(t - w7)/(2*u**2*w6*w7)
Psi = 2*u*(H - D(t)) + 3*D(2*u)/(4*u**3)*t**2*(t**2 - 5*u*t + R(20, 3)*u**2)
form = s**2*(s - 2*u)*H.subs(t, s)/Psi.subs(t, s)
print('rho_8 formula check (on T6):', sp.simplify((rho8 - form).subs(w7, w7s)))
print('Psi(0), Psi(2u):', sp.simplify(Psi.subs(t, 0)), sp.simplify(Psi.subs(t, 2*u)))
print("Psi'(2u) / T6:", sp.factor(sp.cancel(sp.together(sp.diff(Psi, t).subs(t, 2*u))/T6)))

# ---------------- Part B: generic (S1) ----------------
TT = sp.Symbol('TT')
kk = sp.symbols('k0:5')
Ug = sum(kk[j]*t**j for j in range(5))
eqs = [sp.integrate(Ug*t**j, (t, 0, 1)) - TT**j for j in range(1, 5)] + [Ug.subs(t, 1)]
Uq = sp.expand(Ug.subs(sp.solve(eqs, kk, dict=True)[0]))
U3 = sp.expand(sp.cancel(Uq/(t - 1)).subs(TT, 2*u))
F1 = sp.expand(2*u*(U3.subs(t, u)*P(t) - P(u)*U3))
Q, rem = sp.div(sp.Poly(F1, t), sp.Poly(t - u, t))
print('remainder (expect 0):', rem.as_expr())
q2, q1, q0 = [sp.factor(cf) for cf in Q.all_coeffs()]
print('quadratic for c6, c7: q2, q1, q0 =', q2, '|', q1, '|', q0)
e1, e2 = sp.cancel(-q1/q2), sp.cancel(q0/q2)
Tu = sp.numer(sp.together(tau - e1 - 2*e2*Kc))
print('T(u) =', sp.factor(Tu))
kS1 = sp.cancel(P(u)*sp.Poly(U3, t).LC()/U3.subs(t, u) + 1/(2*u))
h4 = R(5, 126)/(2*u**2*e2)
HS = h4*(t - u)*(t - 2*u)*(t**2 - e1*t + e2)
PsiS = 2*u*(HS - D(t)) + 3*D(2*u)/(4*u**3)*t**2*(t**2 - 5*u*t + R(20, 3)*u**2)
Kq = sp.Poly(sp.together(kS1*PsiS - h4*t**2*(t - 2*u)**2), t)
c8 = sp.cancel(-Kq.coeff_monomial(t)/(4*u**2*Kq.coeff_monomial(t**4)))
if sp.Poly(Tu, u).is_zero:
    print('T is identically zero: (T6) gives no condition in (S1)')
else:
    for r0 in sp.Poly(Tu, u).sqf_part().nroots(n=30, maxsteps=500):
        if abs(sp.im(r0)) > sp.Float(10)**(-20):
            continue
        u0 = sp.re(r0)
        if abs(u0) < sp.Float(10)**(-20):
            continue
        ev = lambda ex: sp.N(sp.sympify(ex).subs(u, u0), 25)
        E1, E2 = ev(e1), ev(e2)
        disc = E1**2 - 4*E2
        print('u =', u0, '| 2u =', 2*u0, '| disc =', disc)
        if disc > 0:
            print('   c6, c7 =', (E1 - sp.sqrt(disc))/2, (E1 + sp.sqrt(disc))/2)
        print('   D(2u) =', ev(D(2*u)), '| k =', ev(kS1), '| c8 =', ev(c8))
