# Proposed by claude-fable-5-2 in session 76 of fable_math_run.py, 2026-12-11 16:39.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sympy as sp

ok_all = True
def out(name, ok):
    global ok_all
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name, flush=True)

W, Y, V, U, p, b2 = sp.symbols('W Y V U p b2', nonzero=True)
be, K = sp.symbols('be K')
def dl(w): return sp.Matrix([[w, w**2, w**3]])
def J(w):  return sp.Matrix([[w**2/2, w**3/3, w**4/4]])
ell = sp.Matrix([[0, 0, 1]])
D = 2*Y - 3*W

# ---------- A: column j2 ----------
M  = b2*Y**2*(Y - W)/W**2
k2 = -b2*Y**2*D/(p*W**3)
th = -p*(Y - W)*W**3/(4*D)
zp = W/D
r = (M*dl(W) - b2*J(Y) - k2*(-p*J(W) + (W - Y)*th*ell)).applyfunc(sp.simplify)
out("A1 column j2: (F) holds with M, k2, theta as stated", r == sp.zeros(1, 3))
out("A2 column j2: (E) gives z' = W/(2Y-3W)", sp.simplify(M/p - zp*(W - Y)*k2) == 0)
out("A3 uniqueness: det(delta_W, J_W, ell) = -W^4/6",
    sp.simplify(sp.Matrix.vstack(dl(W), J(W), ell).det() + W**4/6) == 0)
out("A4 Y = 0 or Y = W: minor of (delta_W, J_W) on s, s^2 is -W^4/6",
    sp.simplify(sp.Matrix([[W, W**2], [W**2/2, W**3/3]]).det() + W**4/6) == 0)

# ---------- B: column j3, unknowns (a, b, beta, K) ----------
def S(Vv, Yv=Y):
    Dv = 2*Yv - 3*W
    thp = -(Yv - W)*W**3/(4*Dv)                     # theta / p
    rows = [[dl(W)[i], dl(Yv)[i], -J(Vv)[i], J(W)[i] - (W - Vv)*thp*ell[i]] for i in range(3)]
    rows.append([1, -Yv**2*Dv/W**3, 0, -W*(W - Vv)/Dv])
    return sp.Matrix(rows)

det = sp.factor(S(V).det())
cof = sp.simplify(det/(V**2*(W - V)*(Y - V)**2))
print("   det =", det, flush=True)
out("B1 det = (V-free, nonzero) * V^2 (W-V)(Y-V)^2",
    sp.simplify(sp.diff(cof, V)) == 0 and cof != 0)
S0 = S(sp.Integer(0)).extract([0, 1, 2, 3], [0, 1, 3])
out("B2 V = 0: the system in (a, b, K) has rank 3, so K = 0", S0.rank() == 3)
ns = S(W).nullspace()
out("B3 V = W: one solution line, with K = beta",
    len(ns) == 1 and sp.simplify(ns[0][3] - ns[0][2]) == 0)
ns = S(Y).nullspace()
out("B4 V = Y (Y != 2W): one solution line, K/beta = -Y^2(2Y-3W)/W^3",
    len(ns) == 1 and sp.simplify(ns[0][3]/ns[0][2] + Y**2*D/W**3) == 0)
out("B5 Y = V = 2W: rank 2", S(2*W, 2*W).rank() == 2)
vals = [(k2*p/b2).subs(Y, 2*W) + 4, M.subs(Y, 2*W) - 4*W*b2,
        zp.subs(Y, 2*W) - 1, (th/p).subs(Y, 2*W) + W**3/4]
out("B6 constants at Y = 2W: p*k2 = -4*b2, M = 4*W*b2, z' = 1, theta = -p*W^3/4",
    all(sp.simplify(v) == 0 for v in vals))
x1, x2 = sp.symbols('x1 x2')
e3 = sp.expand(sp.Matrix([[x1, x2]]).dot(sp.Matrix([
    -(3*V**2 - 4*(W + Y)*V + 6*W*Y), 4*Y**2 - 5*Y*W - 3*V*Y + 3*V*W])))
e4 = sp.expand(sp.Matrix([[x1, x2]]).dot(sp.Matrix([
    3*W*Y - V*(2*Y - W), -(2*Y**2 - Y*W - 3*W*V)])))
d2 = sp.Matrix([[e3.coeff(x1), e3.coeff(x2)], [e4.coeff(x1), e4.coeff(x2)]]).det()
out("B7 determinant of (3'), (4') = +-9 W (W-V)(Y-V)^2",
    sp.simplify(d2**2 - (9*W*(W - V)*(Y - V)**2)**2) == 0)

# ---------- C: fourth class at Y = V = 2W ----------
c4 = sp.Matrix.vstack(dl(W), dl(2*W),
                      be*J(U) - K*J(W) - K*(W - U)*W**3/4*ell).det()
q4 = sp.simplify(c4/((U - 2*W)*(be*U**2*(U - 2*W) + K*W**3)))
out("C1 solvability: (U-2W)(beta U^2 (U-2W) + K W^3) = 0",
    q4.free_symbols <= {W} and q4 != 0)

print("ALL PASS" if ok_all else "SOME FAIL", flush=True)
