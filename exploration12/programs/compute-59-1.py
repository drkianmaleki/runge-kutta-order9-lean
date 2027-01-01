# Proposed by claude-fable-5-2 in session 59 of fable_math_run.py, 2026-12-11 11:59.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import random
import sympy as sp

R = sp.Rational
OK = True
def check(name, cond):
    global OK
    cond = bool(cond); OK = OK and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# rooted trees as nested tuples of children, in a canonical order
TR = {1: [()]}
def forests(m, mk):
    if m == 0:
        yield ()
        return
    for size in range(min(m, mk[0]), 0, -1):
        lst = TR[size]
        top = len(lst) - 1 if size < mk[0] else min(mk[1], len(lst) - 1)
        for idx in range(top, -1, -1):
            for rest in forests(m - size, (size, idx)):
                yield (lst[idx],) + rest
for n in range(2, 7):
    TR[n] = list(forests(n - 1, (n - 1, 10**9)))
check('tree counts 1, 1, 2, 4, 9, 20',
      [len(TR[n]) for n in range(1, 7)] == [1, 1, 2, 4, 9, 20])

def tsize(t):
    return 1 + sum(tsize(ch) for ch in t)
def tgamma(t):
    g = tsize(t)
    for ch in t:
        g *= tgamma(ch)
    return g
def matvec(A, v):
    return [sum((A[i][j]*v[j] for j in range(i)), R(0)) for i in range(len(A))]
def gvec(t, A):
    v = [R(1)]*len(A)
    for ch in t:
        w = matvec(A, gvec(ch, A))
        v = [v[i]*w[i] for i in range(len(A))]
    return v
def dot(x, y):
    return sum((x[i]*y[i] for i in range(len(x))), R(0))
def delta1(A, b, c):
    s = len(A)
    return [sum((b[i]*A[i][j] for i in range(s)), R(0)) - b[j]*(1 - c[j])
            for j in range(s)]
def has_order(A, b, p):
    return all(dot(b, gvec(t, A)) == R(1, tgamma(t))
               for n in range(1, p + 1) for t in TR[n])

def trial(p, seed):
    rnd = random.Random(seed)
    trees = [t for n in range(1, p + 1) for t in TR[n]]
    s = len(trees) + 1
    found = False
    for attempt in range(50):
        A = [[R(0)]*s for _ in range(s)]
        for i in range(1, s):
            for j in range(i):
                A[i][j] = R(rnd.randint(-4, 4), rnd.randint(1, 4))
        A[s-1][0] += 1 - sum(A[s-1])
        c = [sum(A[i]) for i in range(s)]
        G = [gvec(t, A) for t in trees]
        M = sp.Matrix(G + [[R(0)]*(s - 1) + [R(1)]])
        rhs = sp.Matrix([R(1, tgamma(t)) for t in trees] + [R(1, 7)])
        if M.rank() < s:
            continue
        b = list(M.LUsolve(rhs))
        d = delta1(A, b, c)
        if any(x != 0 for x in d):
            found = True
            break
    tag = 'p=%d, s=%d, seed=%d: ' % (p, s, seed)
    check(tag + 'a tableau with Delta_1 != 0 was drawn', found)
    if not found:
        return
    check(tag + 'c_s = 1, b_s != 0, order p',
          c[-1] == 1 and b[-1] != 0 and has_order(A, b, p))
    check(tag + 'Delta_1(s) = 0', d[-1] == 0)
    low = [t for n in range(1, p) for t in TR[n]]
    check(tag + 'Delta_1 kills g(t) for |t| <= p-1 (Lemma 8)',
          all(dot(d, gvec(t, A)) == 0 for t in low))
    A2 = [row[:] for row in A]
    for j in range(s):
        A2[s-1][j] = A[s-1][j] - d[j]/b[-1]
    check(tag + 'normalized tableau is explicit with the same c',
          A2[s-1][s-1] == 0 and [sum(r) for r in A2] == c)
    check(tag + 'g(t) unchanged for |t| <= p',
          all(gvec(t, A2) == gvec(t, A) for t in trees))
    check(tag + 'normalized tableau has order p', has_order(A2, b, p))
    check(tag + 'normalized tableau has D(1)',
          all(x == 0 for x in delta1(A2, b, c)))
    if p + 1 <= 6:
        ch = sum(1 for t in TR[p + 1] if gvec(t, A2) != gvec(t, A))
        print('INFO  ' + tag + 'trees of order p+1 whose g changes: %d of %d'
              % (ch, len(TR[p + 1])), flush=True)

for p in (3, 4, 5):
    for seed in (1, 2):
        trial(p, seed)

# part 2 (information only): Nystrom's 6-stage method of order 5, as remembered
A = [[R(0)]*6 for _ in range(6)]
A[1][0] = R(1, 3)
A[2][0], A[2][1] = R(4, 25), R(6, 25)
A[3][0], A[3][1], A[3][2] = R(1, 4), R(-3), R(15, 4)
A[4][0], A[4][1], A[4][2], A[4][3] = R(2, 27), R(10, 9), R(-50, 81), R(8, 81)
A[5][0], A[5][1], A[5][2], A[5][3] = R(2, 25), R(12, 25), R(2, 15), R(8, 75)
b = [R(23, 192), R(0), R(125, 192), R(0), R(-27, 64), R(125, 192)]
c = [sum(r) for r in A]
if has_order(A, b, 5):
    d = delta1(A, b, c)
    print('INFO  Nystrom: order 5 confirmed, c =', c, flush=True)
    print('INFO  Nystrom: Delta_1 =', d, flush=True)
    print('INFO  Nystrom: c_6 != 1 and Delta_1(6) != 0:',
          c[-1] != 1 and d[-1] != 0, flush=True)
else:
    print('INFO  Nystrom: remembered coefficients do not give order 5; part skipped',
          flush=True)

print('ALL PASS' if OK else 'SOME FAIL', flush=True)
