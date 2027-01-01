# Proposed by claude-fable-5-2 in session 5 of fable_math_run.py, 2026-12-09 11:38.
# NOT RUN. Review it before running it, in the Claude Science VM or a scratch folder.

import numpy as np
def calib(A, b, c):
    # A: 13x13 strictly lower triangular, b, c: length 13; zero weight at index 1 (stage 2)
    D2 = (b*c) @ A - b*(1 - c**2)/2
    mu = b*A[:, 1]
    X = np.vstack([D2[1:], c[1:]*D2[1:]]).T
    coef, *_ = np.linalg.lstsq(X, mu[1:], rcond=None)
    return coef, np.abs(X @ coef - mu[1:]).max(), np.abs(mu).max()
