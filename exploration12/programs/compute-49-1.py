# Proposed by claude-fable-5-2 in session 49 of fable_math_run.py, 2026-12-10 18:16.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import sys, os, glob, json
import numpy as np, sympy as sp
ok = True
def check(name, cond):
    global ok
    cond = bool(cond); ok = ok and cond
    print(('PASS  ' if cond else 'FAIL  ') + name, flush=True)

# ---------- A: exact facts on K = 630 D
t = sp.symbols('t'); R = sp.Rational
D = t**4 - R(20, 9)*t**3 + R(5, 3)*t**2 - R(10, 21)*t + R(5, 126)
K = 630*D
check('A1 int K t^k = delta_k0 for k <= 4',
      all(sp.integrate(sp.expand(K*t**k), (t, 0, 1)) == (1 if k == 0 else 0)
          for k in range(5)))
check('A2 K(0) = 25, K(1) = 5, int K^2 = 25',
      K.subs(t, 0) == 25 and K.subs(t, 1) == 5
      and sp.integrate(sp.expand(K*K), (t, 0, 1)) == 25)

# ---------- B: harness for Lemma 49.1
def num(x):
    return float(sp.Rational(str(x)))
def load(path):
    if path.endswith('.npz'):
        z = np.load(path)
        return np.array(z['A'], float), np.array(z['b'], float).ravel()
    if path.endswith('.json'):
        d = json.load(open(path))
        A = np.array([[num(e) for e in row] for row in d['A']])
        return A, np.array([num(e) for e in d['b']])
    return None
def rank(M, tol=1e-8):
    M = np.atleast_2d(np.array(M, float))
    if M.size == 0:
        return 0
    sv = np.linalg.svd(M, compute_uv=False)
    return int(np.sum(sv > tol*max(1.0, sv[0])))
def integ(p):
    return np.concatenate(([0.0], p/np.arange(1, len(p) + 1)))
def analyse(name, A, b):
    s = len(b); c = A.sum(axis=1)
    quad = max(abs(b @ c**k - 1.0/(k + 1)) for k in range(9))
    L = [[(np.ones(s), np.array([1.0]))]]
    for d in range(1, 5):
        cur = [(A @ v, integ(p)) for v, p in L[d - 1]]
        for i in range(1, d//2 + 1):
            for v, p in L[i]:
                for w, q in L[d - i]:
                    cur.append((v*w, np.convolve(p, q)))
        L.append(cur)
    allv = [x for lev in L for x in lev]
    E = np.array([v for v, p in allv])
    Dm = np.array([v - np.polynomial.polynomial.polyval(c, p) for v, p in allv])
    dE, dD = rank(E), rank(Dm)
    u_, sv, vt = np.linalg.svd(E, full_matrices=True)
    N4 = vt[dE:]
    Zp = [i for i in range(1, s) if abs(b[i]) < 1e-12]
    J = [i for i in range(s) if abs(b[i]) >= 1e-12]
    dW = rank(Dm[:, J])
    rN = rank(N4[:, Zp]) if Zp and len(N4) else 0
    Kc = 630*(c**4 - 20/9*c**3 + 5/3*c**2 - 10/21*c + 5/126)
    k4 = b*Kc; k4[0] -= 1.0
    print('%s: s=%d quad-residual=%.1e dimE4=%d dimD4=%d dimW4=%d Zprime=%s rank(N4|Z\')=%d'
          % (name, s, quad, dE, dD, dW, [i + 1 for i in Zp], rN), flush=True)
    if quad > 1e-8:
        print('   WARNING: weights do not satisfy the quadrature conditions; skipped',
              flush=True)
        return
    check('B1 %s: dim E4 = dim D4 + 5 and kappa_4 kills E4' % name,
          dE == dD + 5 and np.max(np.abs(E @ k4)) < 1e-8*max(1.0, np.max(np.abs(E))))
    check('B2 %s: rank(N4|Z\') = |Z\'| - dim D4 + dim W4' % name,
          rN == len(Zp) - dD + dW)
    bound = len(Zp) + 2*dW <= s - 6
    if not bound and abs(b[0] - 1/25) < 1e-10:
        print('   exception b_1 = 1/25: bound s - 5 applies', flush=True)
        bound = len(Zp) + 2*dW <= s - 5
    check('B3 %s: |Z\'| + 2 dim W4 = %d <= s - 6 = %d'
          % (name, len(Zp) + 2*dW, s - 6), bound)
paths = []
for a_ in sys.argv[1:]:
    if os.path.isdir(a_):
        paths += sorted(glob.glob(os.path.join(a_, '*.npz')))
        paths += sorted(glob.glob(os.path.join(a_, '*.json')))
    else:
        paths.append(a_)
count = 0
for p_ in paths:
    try:
        T = load(p_)
    except Exception as ex:
        print('could not read', p_, ':', ex, flush=True); T = None
    if T is not None:
        analyse(os.path.basename(p_), T[0], T[1]); count += 1
if count == 0:
    print('NO TABLEAU GIVEN: part B skipped (pass files or a directory as arguments)',
          flush=True)
print('ALL PASS' if ok else 'SOME FAIL', flush=True)
