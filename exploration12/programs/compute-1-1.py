# Proposed by claude-fable-5-2 in session 1 of fable_math_run.py, 2026-12-09 10:41.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

from sympy import symbols, Rational as R, integrate, Matrix
x = symbols('x')
D = x**4 - R(20,9)*x**3 + R(5,3)*x**2 - R(10,21)*x + R(5,126)
assert all(integrate(x*D*x**m, (x,0,1)) == 0 for m in range(4))
assert integrate(D, (x,0,1)) == R(1,630)
assert D.subs(x,0) == R(5,126) and D.subs(x,1) == R(1,126)
# I(x) = int_0^x s D(s) ds : check I(1)=0 and int_0^1 I r = 0 for deg r <= 2
s = symbols('s')
I = integrate((s*D.subs(x,s)), (s,0,x))
assert I.subs(x,1) == 0
assert all(integrate(I*x**m, (x,0,1)) == 0 for m in range(3))
for j in range(4,9):
    # rows: r = x^m (m<=8-j); columns: x*u, u = x^k (k<=j-1); entry = int x^(k+1+m)
    M = Matrix(9-j, j, lambda m,k: R(1, k+m+2))
    nullity = j - M.rank()
    print(j, nullity, max(0, 2*j-9))
    assert nullity == max(0, 2*j-9)
print("all exact checks passed")
