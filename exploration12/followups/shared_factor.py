#!/usr/bin/env python3
"""shared_factor.py -- why Scripts CQ (session 91) and CR (session 92) could not decide their cases, and what
follows once the reason is known.

Written by Claude (Opus 5.5) on 16 December 2026, about 22:15 Central, at the author's word of 22:08 ("sure, go ahead and do
it").  In both scripts the resultant in y of S1 = Uh(y, 2u) (with its trivial factors removed) and
Sd = (Uh(2u, y) - Uh(y, 2u)) / (79380 (y - 2u)) vanishes identically, so the two polynomials share a factor.

  Part 1 rebuilds S1 and Sd exactly as the two scripts define them (D, K4 and Uh copied unchanged) and finds the
         shared factor by an exact gcd in Q[u, y].
  Part 2 CQ's main case of (Z12-R2): S1 = Sd = S2 = 0.  With Sd a constant multiple of S1/(u(y-1)), the system is
         G = 0 and S2 = 0, two equations in two unknowns.  The candidates come from the exact resultant in y; each is
         then treated by CQ's own code (its pairs(), admissibility and 70-digit residuals), loaded from CQ's file.
  Part 3 CQ's case D(1-2u) = D(1-y) = 0 (38C's equation at the 12 ordered pairs of distinct roots): an exact
         certificate with the divided difference (q(y) - q(a))/(y - a), q(x) = D(1-x), which leaves out the pairs
         y = 2u that made CQ's own gcd nontrivial.
  Part 4 CR's (Z12-7) with rho = c_6 or c_7: the pairs (u, rho) now fill the curve G = 0.  Condition (S4) says that
         R_a = Uh_a/((t-1)(t-rho)) and R_rho = Uh_rho/((t-1)(t-2u)) are proportional; its three 2 x 2 minors are
         eliminated against G exactly.  At the real candidates CR's own test() (S3 and S4 at 70 digits) is applied,
         with CR's own admissibility rules, loaded from CR's file.

The two scripts' files are read, not changed; the part of each before its decision loop is executed in a namespace
of its own, so its PASS lines of Part A are printed again.  Run from this folder:
    ..\\..\\.venv\\Scripts\\python.exe shared_factor.py
"""
import io, os, sys, time, contextlib
import sympy as sp
import mpmath as mp

T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
SESS = os.path.join(os.path.dirname(HERE), "fable-12stage-2026-12-16", "sessions")
ok_all = True


def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)


def load_prefix(fname, marker):
    """Execute the part of a session script before `marker` in a fresh namespace; return the namespace."""
    src = open(os.path.join(SESS, fname), encoding="utf-8").read()
    i = src.index(marker)
    ns = {"__name__": "prefix_of_" + fname}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(src[:i], fname + " (part before its decision loop)", "exec"), ns)
    lines = [l for l in buf.getvalue().splitlines() if l.startswith(("PASS", "FAIL"))]
    print("  %s, part before the loop: %d check lines, %s" % (fname, len(lines),
          "all PASS" if all(l.startswith("PASS") for l in lines) else "SOME FAIL"), flush=True)
    return ns


# ---------------------------------------------------------------- part 1: the shared factor
print("== Part 1: the shared factor", flush=True)
u, y, t = sp.symbols('u y t')
R = sp.Rational


def D(z): return z**4 - R(20, 9)*z**3 + R(5, 3)*z**2 - R(10, 21)*z + R(5, 126)
def K4(p, q): return sum((2*k + 1)*sp.legendre(k, 2*p - 1)*sp.legendre(k, 2*q - 1) for k in range(5))
def Uh(z, n): return K4(z, n) - 79380*D(1 - n)*D(z)       # twin quartic of node n, evaluated at z (as in CQ, CR)


a = 2*u
S1 = sp.expand(Uh(y, a)); S3 = sp.expand(Uh(a, y))
S1r = sp.cancel(S1/(u*(y - 1)))
Sd = sp.cancel((S3 - S1)/(79380*(y - a)))
ratio = sp.cancel(S1r/Sd)
print("  S1/(u(y-1)) divided by Sd =", ratio, flush=True)
out("1a S1/(u(y-1)) is a constant multiple of Sd: the two equations of CQ and CR are one", ratio.is_number)
G = sp.Poly(sp.expand(Sd), u, y).clear_denoms(convert=True)[1]
G = G.primitive()[1]
print("  G(u, y) =", sp.factor(G.as_expr()), flush=True)
Ga = sp.expand(G.as_expr().subs(u, t/2))                                # in a = 2u, written with t for a
out("1b G is symmetric in (2u, y), up to a constant", sp.cancel(Ga / Ga.subs({t: y, y: t}, simultaneous=True)).is_number)
print("  irreducible over Q:", len(sp.factor_list(G.as_expr())[1]) == 1 and sp.factor_list(G.as_expr())[1][0][1] == 1,
      flush=True)
print("  so Uh(2u, y) = 0 and Uh(y, 2u) = 0 are the same condition away from u = 0, y = 1, y = 2u:", flush=True)
print("  y is a node of the twin quartic of 2u exactly when 2u is a node of the twin quartic of y.", flush=True)

# ---------------------------------------------------------------- part 2: CQ's main case
print("== Part 2: CQ (session 91), (Z12-R2) main case: G = 0 and S2 = 0", flush=True)
q = load_prefix("compute-91-1.py", "surv = und = 0\n")
P1q, Pdq, P2q = q["P1"], q["Pd"], q["P2"]
Gq = sp.gcd(P1q, Pdq)
out("2a CQ's own S1/u and Sd share the factor G (cofactor of Sd constant)",
    sp.Poly(sp.div(Pdq, Gq)[0], y, u).is_ground)
Rg = q["res"](Gq, P2q)
print("  Res_y(G, S2/(y-2u)): degree in u", Rg.degree(), "; factored:", sp.factor(Rg.as_expr()), flush=True)
surv2 = und2 = 0
if Rg.is_zero:
    und2 = 1
    print("  the resultant vanishes identically: S2 shares a factor with G too (NOT decided here)", flush=True)
else:
    for u0 in q["realroots"](Rg):
        if abs(u0) < q["tiny"] or abs(q["Dn"](2*u0)) < q["tiny"]:
            print("    u =", mp.nstr(u0, 20), ": excluded (u = 0 or D(2u) = 0)", flush=True); continue
        prs = q["pairs"](u0)
        if not prs:
            print("    u =", mp.nstr(u0, 20), ": no real y on G = 0 with S2 = 0", flush=True)
        for y0, r2 in prs:
            adm = min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0)) > q["tiny"]
            hit = adm and r2 < q["tiny"]; surv2 += 1 if hit else 0
            print("    u =", mp.nstr(u0, 20), " y =", mp.nstr(y0, 20), " |S2| normalised:", mp.nstr(r2, 5),
                  " SURVIVES" if hit else (" dead" if adm else " not admissible"), flush=True)
out("2b (Z12-R2), main case: G = S2 = 0 has no admissible real solution", surv2 == 0 and und2 == 0)
print("RESULT 2: (Z12-R2) main case %s [resultant and root isolation exact; pairs at 70 digits, by CQ's own code]"
      % ("EMPTY" if surv2 == 0 and und2 == 0 else "NOT decided: %d survivor(s)" % surv2), flush=True)

# ---------------------------------------------------------------- part 3: CQ's double-Radau case, exactly
print("== Part 3: CQ, case D(1-2u) = D(1-y) = 0, exact certificate", flush=True)
A_, Y_ = sp.symbols('A Y')
qx = sp.Poly(sp.expand(126*D(1 - A_)), A_)                                     # q(x) = 126 D(1-x)
F = sp.Poly(sp.cancel(sp.expand(q["S2r"]).subs({q["u"]: A_/2, q["y"]: Y_})), A_, Y_).clear_denoms(convert=True)[1]
Qdd = sp.Poly(sp.cancel((qx.as_expr().subs(A_, Y_) - qx.as_expr())/(Y_ - A_)), A_, Y_)   # pairs of distinct roots
Rdd = sp.Poly(sp.resultant(Qdd.as_expr(), F.as_expr(), Y_), A_)
g3 = sp.gcd(Rdd, qx)
print("  q(x) = 126 D(1-x) squarefree:", sp.gcd(qx, qx.diff(A_)).degree() == 0, "; 4 real roots:",
      len(qx.real_roots()) == 4, flush=True)
print("  degree of gcd(Res_y((q(y)-q(a))/(y-a), S2/(y-2u) at u = a/2), q(a)):", g3.degree(), flush=True)
out("3a no ordered pair of distinct roots (2u, y) of D(1-x) satisfies 38C's equation [exact]",
    g3.degree() == 0 and len(qx.real_roots()) == 4 and not Rdd.is_zero)

# ---------------------------------------------------------------- part 4: CR on the curve
print("== Part 4: CR (session 92), (Z12-7) with rho = c_6 or c_7, on the curve G = 0", flush=True)
r = load_prefix("compute-92-1.py", "surv = und = cnt = 0\n")
ur, yr, tr = r["u"], r["y"], r["t"]
Gr = sp.gcd(r["P1"], r["Pd"])
out("4a CR's own S1/(u(y-1)) and Sd are constant multiples of one polynomial G",
    sp.Poly(sp.div(r["P1"], Gr)[0], yr, ur).is_ground and sp.Poly(sp.div(r["Pd"], Gr)[0], yr, ur).is_ground)
ar = 2*ur
Qa, rema = sp.div(sp.Poly(sp.expand(r["Uh"](tr, ar)), tr), sp.Poly((tr - 1)*(tr - yr), tr))
Qr, remr = sp.div(sp.Poly(sp.expand(r["Uh"](tr, yr)), tr), sp.Poly((tr - 1)*(tr - ar), tr))
Gex = Gr.as_expr()
on_curve = lambda e: sp.rem(sp.Poly(sp.numer(sp.together(e)), yr, ur), sp.Poly(Gex, yr, ur)).is_zero \
    if not sp.Poly(sp.numer(sp.together(e)), yr, ur).is_zero else True
out("4b the remainders of R_a and R_rho vanish on G = 0 (the divisions are exact there)",
    all(on_curve(c) for c in rema.all_coeffs()) and all(on_curve(c) for c in remr.all_coeffs()))
ca = [sp.expand(c) for c in Qa.all_coeffs()]; cr = [sp.expand(c) for c in Qr.all_coeffs()]
ca = [sp.Integer(0)]*(3 - len(ca)) + ca; cr = [sp.Integer(0)]*(3 - len(cr)) + cr
minors = [sp.expand(ca[i]*cr[j] - ca[j]*cr[i]) for i, j in ((0, 1), (0, 2), (1, 2))]
res4 = []
for m in minors:
    mn = sp.numer(sp.together(m))
    rr = sp.Poly(sp.resultant(Gex, mn, yr), ur) if mn != 0 else sp.Poly(0, ur)
    res4.append(rr)
print("  degrees in u of Res_y(G, minor):", [("0 (identically)" if p.is_zero else p.degree()) for p in res4], flush=True)
nz = [p for p in res4 if not p.is_zero]
surv4 = und4 = cnt4 = 0
if not nz:
    print("  (S4) holds on the whole curve: it adds nothing there, so (S3) is eliminated along the curve in Part 5", flush=True)
else:
    g4 = nz[0]
    for p in nz[1:]:
        g4 = sp.gcd(g4, p)
    print("  gcd of the resultants (candidate u for (S4) on the curve):", sp.factor(g4.as_expr()), flush=True)
    for u0 in r["realroots"](g4):
        if abs(u0) < r["tiny"]:
            continue
        for y0 in r["pairs"](u0):
            if min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0), abs(y0 - 1)) < r["tiny"]:
                continue
            cnt4 += 1; tag = "u = " + mp.nstr(u0, 18) + "  rho = " + mp.nstr(y0, 18)
            if abs(r["Dn"](2*u0)) < r["tiny"]:
                und4 += 1; print("    " + tag + " : D(2u) = 0, excluded only by 80.1 (UNDECIDED here)", flush=True); continue
            if abs(r["Dn"](1 - 2*u0)) < r["tiny"] or abs(2*u0 - 1) < r["tiny"]:
                print("    " + tag + " : not admissible (D(1-2u) = 0 or 2u = 1)", flush=True); continue
            res = r["test"](u0, y0)
            if res is None:
                print("    " + tag + " : dead (no fifth root of Theta)", flush=True); continue
            rr0, s3, s4, rau = res
            adm = min(abs(rr0), abs(rr0 - u0), abs(rr0 - 2*u0), abs(rr0 - y0)) > r["tiny"] and rau > r["tiny"]
            hit = adm and s3 < r["tiny"] and s4 < r["tiny"]; surv4 += 1 if hit else 0
            print("    " + tag + "  r = " + mp.nstr(rr0, 18) + "  |S3| = " + mp.nstr(s3, 5) + "  |S4| = " + mp.nstr(s4, 5)
                  + ("  SURVIVES" if hit else ("  dead" if adm else "  not admissible")), flush=True)
if nz:
    print("  real candidate pairs on the curve tested:", cnt4, flush=True)
    out("4c (Z12-7) with rho = c_6 or c_7: no admissible point of G = 0 satisfies (S3) and (S4)", surv4 == 0 and und4 == 0)

# ---------------------------------------------------------------- part 5: (S3) along the curve
if not nz:
    print("== Part 5: CR, (S4) holds on all of G = 0, so (S3) is eliminated along the curve", flush=True)
    HPc = r["HP"].all_coeffs(); HPc = [sp.Integer(0)]*(3 - len(HPc)) + HPc
    h2, h1, h0 = [sp.cancel(c/r["Hd"]) for c in HPc]
    w_ = yr*(yr - ar); Hr_ = (h2*yr + h1)*yr + h0; n2_ = sp.cancel(w_*h2 - Hr_)
    rex = sp.cancel(w_*h0/(n2_*yr))                                    # CR's fifth root r of Theta
    QaE = Qa.as_expr()
    S3e = ur**2*QaE.subs(tr, rex) - rex*(ar - rex)*QaE.subs(tr, ur)     # CR's (S3): u^2 R_a(r) - r(2u - r) R_a(u)
    N3 = sp.Poly(sp.expand(sp.numer(sp.together(S3e))), yr, ur)
    print("  numerator of (S3): degree in rho", N3.degree(yr), ", in u", N3.degree(ur), flush=True)
    Gp = sp.Poly(Gex, yr, ur)
    print("  G divides the numerator of (S3):", sp.rem(N3, Gp).is_zero, flush=True)
    N3m = sp.prem(N3, Gp)                                               # same zeros on G = 0 where lc_rho(G) != 0
    R5 = sp.Poly(sp.resultant(Gex, N3m.as_expr(), yr), ur) if not N3m.is_zero else sp.Poly(0, ur)
    lcG = sp.Poly(Gp.as_expr(), yr).LC()
    print("  leading coefficient of G in rho:", sp.factor(lcG), flush=True)
    if R5.is_zero:
        und4 += 1
        print("  (S3) also vanishes on the whole curve: a one-parameter family at this stage (NOT decided here)", flush=True)
    else:
        R5f = sp.factor_list(R5.as_expr())[1]
        print("  Res_rho(G, (S3)): degree in u", R5.degree(), "; factor degrees", [(sp.Poly(f, ur).degree(), m) for f, m in R5f],
              flush=True)
        cand = r["realroots"](R5) + r["realroots"](sp.Poly(lcG, ur))
        for u0 in sorted(set(cand)):
            if abs(u0) < r["tiny"]:
                continue
            for y0 in r["pairs"](u0):
                if min(abs(y0), abs(y0 - u0), abs(y0 - 2*u0), abs(y0 - 1)) < r["tiny"]:
                    continue
                cnt4 += 1; tag = "u = " + mp.nstr(u0, 18) + "  rho = " + mp.nstr(y0, 18)
                if abs(r["Dn"](2*u0)) < r["tiny"]:
                    und4 += 1; print("    " + tag + " : D(2u) = 0, excluded only by 80.1 (UNDECIDED here)", flush=True); continue
                if abs(r["Dn"](1 - 2*u0)) < r["tiny"] or abs(2*u0 - 1) < r["tiny"]:
                    print("    " + tag + " : not admissible (D(1-2u) = 0 or 2u = 1)", flush=True); continue
                res = r["test"](u0, y0)
                if res is None:
                    print("    " + tag + " : dead (no fifth root of Theta)", flush=True); continue
                rr0, s3, s4, rau = res
                if s3 > mp.mpf(10)**(-12):
                    continue                                            # a root of R5 that belongs to another branch
                adm = min(abs(rr0), abs(rr0 - u0), abs(rr0 - 2*u0), abs(rr0 - y0)) > r["tiny"] and rau > r["tiny"]
                hit = adm and s3 < r["tiny"] and s4 < r["tiny"]; surv4 += 1 if hit else 0
                print("    " + tag + "  r = " + mp.nstr(rr0, 18) + "  |S3| = " + mp.nstr(s3, 5) + "  |S4| = " + mp.nstr(s4, 5)
                      + ("  SURVIVES" if hit else ("  dead" if adm else "  not admissible")), flush=True)
        print("  real points of G = 0 tested where (S3) vanishes:", cnt4, flush=True)
    out("5a (Z12-7) with rho = c_6 or c_7: no admissible point of G = 0 satisfies (S3) and (S4)", surv4 == 0 and und4 == 0)
print("RESULT 4: (Z12-7) with rho = c_6 or c_7 %s [G, the minors, (S3) and the resultants exact; (S3), (S4) at the "
      "points found checked at 70 digits by CR's own test()]"
      % ("EMPTY" if surv4 == 0 and und4 == 0 else "NOT decided: survivors %d, undecided %d" % (surv4, und4)), flush=True)

# ---------------------------------------------------------------- part 6: the same equation as DB's E(u)
print("== Part 6: CQ's main case and DB's E(u) (session 102)", flush=True)
b = load_prefix("compute-102-1.py", "found = 0\n")
Eb = sp.Poly(b["E"].as_expr(), u)
Rgu = sp.Poly(Rg.as_expr(), u)
P12 = [sp.Poly(f, u) for f, m in sp.factor_list(Rgu.as_expr())[1] if sp.Poly(f, u).degree() == 12]
gEb = sp.gcd(Eb, Rgu)
print("  degree of gcd(DB's E(u), CQ's Res_y(G, S2)):", gEb.degree(), flush=True)
out("6a the degree-12 factor of CQ's main case divides DB's E(u) exactly",
    len(P12) == 1 and sp.rem(Eb, P12[0]).is_zero)
print("  DB's E(u) is Res_t(Uh_2u/(t-1), K/(t-2u)) with K = CQ's S2 at y = t, and Uh_2u(t)/(t-1) = u G(u, t) times",
      "a constant (Part 1),", flush=True)
print("  so the two scripts eliminate the same pair of equations; their two admissible points are the same.", flush=True)

# ---------------------------------------------------------------- part 7: the three special values of u
print("== Part 7: the three values of u where Q1(1) = 0", flush=True)
x = sp.symbols('x')
Cx = sp.Poly(42*x**3 - 56*x**2 + 21*x - 2, x)                          # 2 (168u^3 - 112u^2 + 21u - 1) at x = 2u
q1at1 = sp.factor(sp.diff(Uh(t, 2*u), t).subs(t, 1))
print("  Q1(1) = d/dt Uh(t, 2u) at t = 1, factored:", q1at1, flush=True)
out("7a Q1(1) vanishes exactly at the roots of 168u^3 - 112u^2 + 21u - 1 (with u = 0 aside)",
    sp.rem(sp.Poly(sp.numer(sp.together(q1at1)), u), sp.Poly(168*u**3 - 112*u**2 + 21*u - 1, u)).is_zero)
Nx = sp.Poly(sp.expand(Uh(t, x)*(t - x)), t)                            # Uh_x(t) (t - x)
Mx = sp.Poly(sp.expand((t - 1)**2*Cx.as_expr().subs(x, t)), t)        # (t - 1)^2 C(t)
lhs = sp.Poly(sp.expand(Mx.LC()*Nx.as_expr() - Nx.LC()*Mx.as_expr()), t)
okp = all(sp.rem(sp.Poly(c, x), Cx).is_zero for c in lhs.all_coeffs())
out("7b at each root x of 42x^3 - 56x^2 + 21x - 2 the twin quartic Uh_x has the roots 1 (double) and the other two "
    "roots of that cubic [exact, modulo the cubic]", okp)
print("  the three values of 2u are the roots of 42x^3 - 56x^2 + 21x - 2 (x ~", [mp.nstr(z, 12) for z in
      sorted(mp.polyroots([42, -56, 21, -2], extraprec=200))], ")", flush=True)

print("run time %.1f s" % (time.time() - T0), flush=True)
print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
