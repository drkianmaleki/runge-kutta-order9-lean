# Proposed by claude-fable-5-2 in session 50 of fable_math_run.py, 2026-12-10 18:29.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)
def zero(e):
    return sp.cancel(sp.together(e)) == 0

t, p0, p1, p2 = sp.symbols('t p0 p1 p2')
phi = (t - 1)*(p0 + p1*t + p2*t**2)          # generic element of Phi
def ev(x):
    return phi.subs(t, x)
def I(x):
    return sp.integrate(sp.expand(phi), (t, x, 1))

# ---------- A: tools
w, y, lam, g, x = sp.symbols('w y lam g x')
kc = (t - 1)*(t - w)*(t - (1 + w)/2)
check('A1 kernel cubic: I_w = 0 and I_y = -(1-y)^2 (y-w)^2/4',
      zero(sp.integrate(sp.expand(kc), (t, w, 1)))
      and zero(sp.integrate(sp.expand(kc), (t, y, 1)) + (1 - y)**2*(y - w)**2/4))
basis = [(t - 1)*t**i for i in range(3)]
M = sp.Matrix([[f.subs(t, w) for f in basis],
               [sp.integrate(sp.expand(f), (t, w, 1)) for f in basis],
               [sp.integrate(sp.expand(f), (t, y, 1)) for f in basis]])
d = sp.factor(M.det())
print('det(delta_w, I_w, I_y on Phi) =', d, flush=True)
allowed = [w - 1, y - 1, w - y]
fl = sp.factor_list(d)[1]
check('A2 det nonzero with factors only (w-1), (y-1), (w-y)',
      d != 0 and all(any(sp.expand(f - a) == 0 or sp.expand(f + a) == 0
                         for a in allowed) for f, e in fl))
mu = (1 + 2*lam)/3
check('A3 I_x((t-1)(t-mu)) = (1-x)^2 (lam-x)/3',
      zero(sp.integrate(sp.expand((t - 1)*(t - mu)), (t, x, 1))
           - (1 - x)**2*(lam - x)/3))
T1, T2, T3 = sp.symbols('T1 T2 T3')
Ts = [T1, T2, T3]
th = [1/(Ts[i]*sp.prod([Ts[i] - Ts[l] for l in range(3) if l != i]))
      for i in range(3)]
sm = [sp.cancel(sp.together(sum(th[i]*Ts[i]**n for i in range(3))))
      for n in range(4)]
check('A4 theta sums: 1/(T1 T2 T3), 0, 0, 1',
      zero(sm[0] - 1/(T1*T2*T3)) and sm[1] == 0 and sm[2] == 0 and sm[3] == 1)

# ---------- B: constants from (D2), (D*)
b8, b9, b10, b11, k10 = sp.symbols('b8 b9 b10 b11 k10')
be11 = b11*(lam - 1)
b10s = sp.solve(be11*k10 + b10*(1 - g)**2/2, b10)[0]          # (D2) at 10, case IV
beta3 = sp.cancel((be11*(lam - mu)*k10 - b10s*(1 - g)**2*(lam - g)/3)/k10)
check('B1 case IV: beta_3 = beta_11 (3 lam - 1 - 2 g)/3',
      zero(beta3 - be11*(3*lam - 1 - 2*g)/3))
check('B2 case IV, stage 9 zero weight: beta_3 - beta_11 (lam - g) = beta_11 (g-1)/3',
      zero(beta3 - be11*(lam - g) - be11*(g - 1)/3))
check('B3 case III: beta_11 (lam - mu) = b11 (1-lam)^2/3',
      zero(be11*(lam - mu) - b11*(1 - lam)**2/3))

# ---------- C: cubic identities
c8, c9, a1110, xx, a118, a108, a98, a109, k8, eps8 = sp.symbols(
    'c8 c9 a1110 xx a118 a108 a98 a109 k8 eps8')
# case III (10 = j', g = lam); xx = a_{10,9} = a_{11,9}
Bl = b10 + b11
alpha = -b11*I(lam)
beta = b11*ev(lam) - Bl/a1110*I(lam)
gamma = (Bl*ev(lam) - b9/xx*I(c9))/a1110
check('C1 case III column 10',
      zero(b11*ev(lam)*a1110 - b10*I(lam) - (-alpha + beta*a1110)))
check('C2 case III column 9',
      zero(Bl*ev(lam)*xx - b9*I(c9) - gamma*a1110*xx))
lhs = b11*ev(lam)*a118 + b10*ev(lam)*a108 + b9*ev(c9)*a98 - b8*I(c8)
rhs = beta*(a118 - a108) + gamma*a1110*a108
claim = (b9*a98*ev(c9) - b8*I(c8) + Bl*(a118 - a108)/a1110*I(lam)
         + b9*a108/xx*I(c9))
check('C3 case III column 8 residual', zero(lhs - rhs - claim))
# case IV (10 = i_g, g = c_10), stage 9 weighted and not j'
beta = b11*ev(lam) - b10/k10*I(g)
gamma = (b10*ev(g) - b9/a109*I(c9))/k10
check('C4 case IV column 10', zero(b11*ev(lam)*k10 - b10*I(g) - beta*k10))
check('C5 case IV, 9 other: column 9',
      zero(b10*ev(g)*a109 - b9*I(c9) - gamma*k10*a109))
lhs = b11*ev(lam)*a118 + b10*ev(g)*a108 + b9*ev(c9)*a98 - b8*I(c8)
rhs = -b11*I(lam)*eps8 + beta*k8 + gamma*k10*a108
claim = (b11*ev(lam)*(a118 - k8) + b9*a98*ev(c9) - b8*I(c8)
         + b11*eps8*I(lam) + b10*k8/k10*I(g) + b9*a108/a109*I(c9))
check('C6 case IV, 9 other: column 8 residual', zero(lhs - rhs - claim))
# case IV, 9 = j' (c_9 = lam, a_{11,9} = 0)
Bq = b9 + b11
gamma = (b10*ev(g) - Bq/a109*I(lam))/k10
check('C7 case IV, 9 = j\': column 9',
      zero(b10*ev(g)*a109 - b9*I(lam) - (b11*I(lam) + gamma*k10*a109)))
lhs = b11*ev(lam)*a118 + b10*ev(g)*a108 + b9*ev(lam)*a98 - b8*I(c8)
rhs = beta*(a118 - a98) + gamma*k10*a108
claim = (Bq*a98*ev(lam) - b8*I(c8) + b10*(a118 - a98)/k10*I(g)
         + Bq*a108/a109*I(lam))
check('C8 case IV, 9 = j\': column 8 residual', zero(lhs - rhs - claim))

print('ALL PASS' if ok else 'SOME FAIL', flush=True)
