# Proposed by claude-fable-5-2 in session 77 of fable_math_run.py, 2026-12-11 16:53.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp
from mpmath import mp, mpf, matrix, lu_solve

mp.dps = 50
ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

x, u, v, w, y, Y, a3, a4, s, t = sp.symbols('x u v w y Y a3 a4 s t')
R = sp.Rational

# ---------- A: Lemma 77.1, rows 5 and 6 ----------
e1 = Y + u*a3 + 2*u*a4 - w**2/2
e2 = u**2*a3 + 4*u**2*a4 - w**3/3 + R(2, 3)*u*Y
e3 = u**2*a3 - 4*u**2*a4 - 2*(u - w)*Y
so = sp.solve([e2, e3], [a3, a4], dict=True)[0]
out("A1 row 5: (2u-w)(2Y-w^2) = 0",
    sp.simplify(4*u*e1.subs(so) - (2*u - w)*(2*Y - w**2)) == 0)
e4 = (u**3*a3 + 8*u**3*a4 - w**4/4 - u*(w - 2*u)*Y/2).subs(so)
out("A2 branch Y = w^2/2: level 4 gives -(w^2/4)(w-u)(w-2u)",
    sp.simplify(e4.subs(Y, w**2/2) + w**2*(w - u)*(w - 2*u)/4) == 0)
out("A3 at w = 2u level 4 holds for every Y; a_54 = u/3 + Y/(6u)",
    sp.simplify(e4.subs(w, 2*u)) == 0 and
    sp.simplify(so[a4].subs(w, 2*u) - u/3 - Y/(6*u)) == 0)
f1 = Y + u*a3 + 2*u*s - y**2/2
f2 = u**2*a3 + 4*u**2*s - y**3/3 + R(2, 3)*u*Y
f4 = u**3*a3 + 8*u**3*s - y**4/4 - u*(y - 2*u)*Y/2
s6 = sp.solve([f1, f2, f4], [Y, a3, s], dict=True)[0]
out("A4 row 6: Y_6 = P(y) = -y^2(y-2u)/(2u)",
    sp.simplify(s6[Y] + y**2*(y - 2*u)/(2*u)) == 0)
out("A5 c_6 = u copies row 3; c_6 = 0 is a zero row",
    all(sp.simplify(z) == 0 for z in
        [s6[Y].subs(y, u) - u**2/2, s6[a3].subs(y, u), s6[s].subs(y, u),
         s6[Y].subs(y, 0), s6[a3].subs(y, 0), s6[s].subs(y, 0)]))

# ---------- B: weight-free reductions ----------
wf1 = v**2 - 4*u*v + u**2 + 2*v - 1          # case 1, v = N
wf2 = 2*v**2 - 4*u*v + 2*u - 1               # case 2, v = y
P1 = (t - u)*(t - 2*u)*(t - v)*(t - 2*v + 1)
d1u, d1v = sp.diff(P1, t).subs(t, u), sp.diff(P1, t).subs(t, v)
out("B1 case 1: UW Pi'(u) - uN Pi'(N) = -u(1-N)(N-u) * wf1",
    sp.expand((1 - u)*(1 - v)*d1u - u*v*d1v + u*(1 - v)*(v - u)*wf1) == 0)
U2, W2 = 1 - v, 1 - u
out("B2 case 2: y(y-2u)(U-W) - U(U-2W)(y-u) = -(y-u) * wf2",
    sp.expand(v*(v - 2*u)*(U2 - W2) - U2*(U2 - 2*W2)*(v - u) + (v - u)*wf2) == 0)

# ---------- C: the two node systems ----------
def mom(n4):
    om = sp.expand(t*(t - 1)*sp.prod([t - n for n in n4]))
    return [sp.expand(sp.integrate(om*t**k, (t, 0, 1))) for k in range(3)]

def weights(nd):
    V = matrix(6, 6); r = matrix(6, 1)
    for k in range(6):
        r[k] = mpf(1)/(k + 1)
        for i in range(6):
            V[k, i] = nd[i]**k
    return lu_solve(V, r)

def wt1(nd, B):                               # (T2) of case 1
    uu, N = nd[1], nd[3]
    return (B[3]*(1 - N)**4*N*(N - uu)*(N - 2*uu),
            B[1]*uu**4*(1 - uu)*(N - uu)*(2*N - 1 - uu))

def wt2(nd, B):                               # (T1) of case 2
    uu, yy = nd[1], nd[3]
    f = -(1 - yy)**2*(2*uu - 1 - yy)/(1 - uu)**3
    g = -yy**2*(yy - 2*uu)/uu**3
    return (B[3]*f*g*(yy - uu)*(yy - 2*uu)*(yy - 2*uu + 1),
            B[1]*(-uu)*(uu - yy)*(1 - uu))

def case(name, n4, wf, wtest):
    ms = mom(n4)
    rs = [sp.Poly(sp.resultant(m, wf, u), v, domain='QQ') for m in ms]
    g = sp.gcd(sp.gcd(rs[0], rs[1]), rs[2])
    print("  " + name + ": degrees of the resultants", [r.degree() for r in rs],
          "; degree of their gcd", g.degree(), flush=True)
    if g.is_zero:
        out(name + ": elimination degenerate (treat by hand)", False); return
    adm = surv = 0
    if g.degree() > 0:
        print("  gcd =", sp.factor(g.as_expr()), flush=True)
        for vr in sp.Poly(g.sqf_part(), v).nroots(n=40, maxsteps=500):
            if abs(sp.im(vr)) > 1e-25: continue
            vv = sp.re(vr)
            for ur in sp.Poly(wf.subs(v, vv), u).nroots(n=40, maxsteps=500):
                if abs(sp.im(ur)) > 1e-25: continue
                uu = sp.re(ur)
                if max(abs(sp.N(m.subs({u: uu, v: vv}), 40)) for m in ms) > 1e-20:
                    continue
                nd = [mpf(0)] + [mpf(str(sp.N(n.subs({u: uu, v: vv}), 45)))
                                 for n in n4] + [mpf(1)]
                gap = min(abs(nd[i] - nd[j]) for i in range(6) for j in range(i))
                if gap < 1e-12:
                    print("  solution with coinciding nodes dropped:", nd, flush=True)
                    continue
                B = weights(nd)
                if min(abs(B[i]) for i in range(6)) < 1e-12:
                    print("  solution with a zero node sum dropped:", nd, flush=True)
                    continue
                adm += 1
                l, r_ = wtest(nd, B)
                rel = abs(l - r_)/(abs(l) + abs(r_))
                print("  admissible node set", [mp.nstr(z, 15) for z in nd],
                      "weighted test: relative gap", mp.nstr(rel, 8), flush=True)
                if rel < mpf(10)**(-15):
                    surv += 1
                    print("  SURVIVOR (candidate structure)", flush=True)
    print("  " + name + ": admissible solutions of (Qd) + weight-free test:", adm,
          "; survivors of the weighted test:", surv, flush=True)
    out(name + ": no admissible node set satisfies (Qd), the weight-free test"
        " and the weighted test", surv == 0)

case("C1 case 1 (u{3,7}, 2u{4,5}, N{6,10}, 2N-1{8,9})",
     [u, 2*u, v, 2*v - 1], wf1, wt1)
case("C2 case 2 (u{3,10}, 2u{4,5}, y{6,7}, 2u-1{8,9})",
     [u, 2*u, v, 2*u - 1], wf2, wt2)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
