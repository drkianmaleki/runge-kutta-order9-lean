# Proposed by claude-fable-5-2 in session 2 of fable_math_run.py, 2026-12-09 10:55.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp, random
x = sp.Symbol('x'); R = sp.Rational
cs = sp.symbols('c2:9')                                  # c2,...,c8
c2 = cs[0]; node = {i: cs[i-2] for i in range(3, 9)}; c3 = node[3]
consts = sp.symbols('t0 t1 t2 ga ep be s0 s1 d0 d1 d2')
t0, t1, t2, ga, ep, be, s0, s1, d0, d1, d2 = consts
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
t = t0 + t1*x + t2*x**2
kap = c2**2 - 2*c2*c3/3
def Theta(a, b):
    Ahat = sum(a[k]*x**(k+2)/(k+2) for k in range(4))
    G = a[1]*kap + a[2]*(ga + ep*x) + a[3]*(d0 + d1*x + d2*x**2) + (x - c3)*(b[0]*be + b[1]*(s0 + s1*x))
    return t*Ahat + x*D*(G - c2*sum(a[k]*c2**k for k in range(4)))
basis = [([1,0,0,0],[0,0]), ([0,1,0,0],[0,0]), ([0,0,1,0],[0,0]),
         ([0,0,0,1],[0,0]), ([0,0,0,0],[1,0]), ([0,0,0,0],[0,1])]
N  = [sum(a[k]*x**k for k in range(4))*t + (b[0] + b[1]*x)*D for a, b in basis]
Th = [Theta(a, b) for a, b in basis]
m = {(i, j): sp.Symbol('m_%d_%d' % (i, j)) for i in range(4, 9) for j in range(3, i)}
eqs = [Th[k].subs(x, node[i]) - sum(m[i, j]*N[k].subs(x, node[j]) for j in range(3, i))
       for i in range(3, 9) for k in range(6)]
unk = list(cs) + list(consts) + list(m.values())
print(len(eqs), "equations,", len(unk), "unknowns")
print("identically zero:", [n for n, e in enumerate(eqs) if sp.expand(e) == 0], "(expected [4, 5])")
print("eq1 - (2 c3/3) eq0 == 0:", sp.expand(eqs[1] - 2*c3/3*eqs[0]) == 0)
J = sp.Matrix(eqs).jacobian(unk)
random.seed(7)
for trial in range(3):
    pt = {u: R(random.randint(-40, 40), random.randint(7, 23)) + R(1, 29) for u in unk}
    print("trial", trial, "Jacobian rank:", J.subs(pt).rank(), "(expected 33)")
