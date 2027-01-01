# Proposed by claude-fable-5-2 in session 6 of fable_math_run.py, 2026-12-09 11:54.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
t, T = sp.symbols('t tau')
k = sp.symbols('k0:5')
U = sum(k[j]*t**j for j in range(5))
eqs = [sp.integrate(U*t**j, (t, 0, 1)) - T**j for j in range(1, 5)] + [U.subs(t, 1)]
U = sp.expand(U.subs(sp.solve(eqs, k, dict=True)[0]))
w = t*(1 - t)
ip = lambda f, g: sp.integrate(sp.expand(w*f*g), (t, 0, 1))
P = []
for n in range(4):
    f = t**n
    for g in P:
        f -= ip(t**n, g)/ip(g, g)*g
    P.append(sp.expand(f))
K3 = sum(P[n]*P[n].subs(t, T)/ip(P[n], P[n]) for n in range(4))
print("U - tau(1-t)K3 =", sp.simplify(U - T*(1 - t)*K3))
print("leading coeff of U:", sp.factor(sp.Poly(U, t).LC()), "| pi_3:", sp.factor(P[3]))
U3 = sp.cancel(U/(t - 1))
phi = t*(t - T)*(t - 1)
print("orthogonality:", [sp.simplify(sp.integrate(sp.expand(phi*U3*t**j), (t, 0, 1))) for j in range(3)])
H = sp.Matrix(3, 3, lambda i, j: sp.integrate(sp.expand(phi*t**(i + j)), (t, 0, 1)))
print("det H =", sp.factor(H.det()))
print("int U - 1 =", sp.factor(sp.integrate(U, (t, 0, 1)) - 1))
print("U(0) =", sp.factor(U.subs(t, 0)), "| U(tau) =", sp.factor(U.subs(t, T)))
