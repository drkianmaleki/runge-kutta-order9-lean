# The 171 programs and what each gave

Written by a program from the files in `programs/`, `outputs/` and `outputs-public-input/`. Nothing in this file was written by hand, and nothing was run to make it: the results are the stored ones.

The first table holds the results of December 2026. Two shorter tables after it hold what was run on 1 January 2027: the ten programs that read a tableau, and the two programs that had not finished in December.

## How to read the tables

- **Result** is read off the stored output. `ALL PASS` and `SOME FAIL` are the program's own words, usually its last line; a program with a FAIL line counts as `SOME FAIL`. "ran to the end" means that the program ended without an error and printed values but no such line; whether the values confirm the session's claim is then a matter of reading the output beside the session's text. "stopped with an error" means that Python ended with an exception, which the last column names.
- **"not finished"** means that the program did not end within 10 minutes in December, and that a second try, with a limit of 60 minutes, was still running when its output so far was copied. That partial output is `outputs/<program>-partial.log`. Both programs were started again on 1 January 2027, and the last table of this file says what that gave.
- **PASS / FAIL** count the lines of the output that begin with these words. Each such line names the check that it reports.
- **Input** says whether the program reads a file. Ten programs read a tableau. In December they were given tableaux of the project that are not in this repository, and the first table shows what they gave then. On 1 January 2027 they were run on the methods of Part 1, which are in this repository; the second table shows that.
- **Libraries** are those of sympy, mpmath and numpy that the program imports. sympy computes exactly, with rational and algebraic numbers and with polynomials, and it can also evaluate a number to a chosen number of digits (`N`, `evalf`, `nroots`). mpmath and numpy compute with numbers of many digits and with floating-point numbers. The column therefore does not say which steps of a program are exact: that is a matter of reading the program, and many programs state it in their last lines.

## The results of December 2026 in short

- ALL PASS: 129
- ran to the end: 27
- SOME FAIL: 8
- stopped with an error: 5
- not finished: 2

By run:

| Run | Programs | ALL PASS | ran to the end | SOME FAIL | stopped with an error | not finished |
|---|---|---|---|---|---|---|
| 1 | 21 | 0 | 19 | 0 | 0 | 2 |
| 2 | 17 | 8 | 8 | 0 | 1 | 0 |
| 3 | 20 | 20 | 0 | 0 | 0 | 0 |
| 4 | 8 | 8 | 0 | 0 | 0 | 0 |
| 5 | 20 | 20 | 0 | 0 | 0 | 0 |
| 6 | 21 | 13 | 0 | 5 | 3 | 0 |
| 7 | 32 | 32 | 0 | 0 | 0 | 0 |
| 8 | 15 | 13 | 0 | 2 | 0 | 0 |
| 9 | 17 | 15 | 0 | 1 | 1 | 0 |

## The programs, as they ran in December 2026

| Program | Session | Run | Written | Lines | Libraries | Input | Result | PASS | FAIL | Seconds | Last line of the output, or the error |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `compute-1-1` | 1 | 1 | 2026-12-09 10:41 | 20 | sympy |  | ran to the end | 0 | 0 | 0.8 | all exact checks passed |
| `compute-1-2` | 1 | 1 | 2026-12-09 10:41 | 25 | numpy | tableau | ran to the end | 0 | 0 | 0.2 | K5 Aq in span(q,cq) on J rel.resid 0.30349027658561256 (expected NOT small at 13 stages) |
| `compute-2-1` | 2 | 1 | 2026-12-09 10:55 | 60 | mpmath |  | ran to the end | 0 | 0 | 0.1 | d2 scale 2.17e+11 ['9.2e-46', '1.4e-48', '2.6e-45', '6.0e-48', '8.9e-46', '9.1e-42', '1.5e-40'] |
| `compute-2-2` | 2 | 1 | 2026-12-09 10:55 | 31 | sympy |  | not finished | 0 | 0 |  | eq1 - (2 c3/3) eq0 == 0: True |
| `compute-3-1` | 3 | 1 | 2026-12-09 11:14 | 41 | sympy |  | ran to the end | 0 | 0 | 1.0 | ranks (coefficients, augmented): 3 4 (expected 3 4) |
| `compute-3-2` | 3 | 1 | 2026-12-09 11:14 | 13 | sympy |  | ran to the end | 0 | 0 | 0.9 | (b) remainder mod D(xi): 0 |
| `compute-4-1` | 4 | 1 | 2026-12-09 11:24 | 77 | sympy |  | ran to the end | 0 | 0 | 1.4 | c6 = 2u: {a63: -4*(a62*x - u**2)/(3*u), a64: (a62*x + 2*u**2)/(6*u), a65: 0} |
| `compute-5-1` | 5 | 1 | 2026-12-09 11:38 | 70 | sympy |  | ran to the end | 0 | 0 | 2.2 | U(t; al) = -60*al*(t - 1)*(588*al**3*t**3 - 882*al**3*t**2 + 378*al**3*t - 42*al**3 - 882*al**2*t**3 + 1358... |
| `compute-5-2` | 5 | 1 | 2026-12-09 11:38 | 10 | numpy |  | ran to the end | 0 | 0 | 0.1 |  |
| `compute-6-1` | 6 | 1 | 2026-12-09 11:54 | 26 | sympy |  | ran to the end | 0 | 0 | 1.8 | U(0) = -60*tau*(42*tau**3 - 70*tau**2 + 35*tau - 5) \| U(tau) = -60*tau*(tau - 1)*(588*tau**6 - 1764*tau**5 ... |
| `compute-6-2` | 6 | 1 | 2026-12-09 11:54 | 69 | mpmath |  | not finished | 0 | 0 |  | S0 seed 3 : no root found in 300 tries |
| `compute-7-1` | 7 | 1 | 2026-12-09 12:05 | 89 | sympy |  | ran to the end | 0 | 0 | 4.8 | u = 3/5 roots: [0.147455101827, 0.666823100431] |
| `compute-8-1` | 8 | 1 | 2026-12-09 12:19 | 93 | sympy |  | ran to the end | 0 | 0 | 12.6 | D(2u) = 1.972152263052529513529321e-31 \| k = -23.12428966773303007912466 \| c8 = 0.1606059832825741624725126 |
| `compute-9-1` | 9 | 1 | 2026-12-09 12:33 | 53 | numpy, sympy | tableau | ran to the end | 0 | 0 | 1.0 | j=8 dimE=13 dimD=11 pi=7 n=0 |
| `compute-10-1` | 10 | 1 | 2026-12-09 12:45 | 61 | numpy, sympy | tableau | ran to the end | 0 | 0 | 0.7 | stages 9,10 share node 0.250000: level(e_i-e_j) = 3, level((e_i-e_j)A) = 2 |
| `compute-11-1` | 11 | 1 | 2026-12-09 13:02 | 50 | numpy, sympy | tableau | ran to the end | 0 | 0 | 0.9 | [(np.float64(0.0), np.float64(-0.004882710540504043)), (np.float64(0.7), np.float64(-0.10151311998761314)),... |
| `compute-12-1` | 12 | 1 | 2026-12-09 13:17 | 61 | numpy, sympy | tableau | ran to the end | 0 | 0 | 0.6 | top identity r=4 (expect 0): -1.39e-17 |
| `compute-13-1` | 13 | 1 | 2026-12-09 13:30 | 75 | numpy, sympy | tableau | ran to the end | 0 | 0 | 0.7 | support of Delta_2: [1, 5, 6, 7, 8, 9, 10, 11, 12] node values there: [0.0, 0.167446592, 0.25, 0.286585366... |
| `compute-14-1` | 14 | 1 | 2026-12-09 13:49 | 79 | numpy, sympy | tableau | ran to the end | 0 | 0 | 8.0 | supp tau: [2, 3, 4] node values there: [0.360761243, 0.4, 0.666666667] |
| `compute-15-1` | 15 | 1 | 2026-12-09 14:04 | 63 | numpy, sympy | tableau | ran to the end | 0 | 0 | 17.0 | Delta_4 on E_4 (expect ~0): 2.19e-16 at stage s: 0.00e+00 max entry: 9.94e-02 |
| `compute-16-1` | 16 | 1 | 2026-12-09 14:18 | 71 | sympy |  | ran to the end | 0 | 0 | 4.0 | k=4 vertices=10 trees= 719 changed weights=40 |
| `compute-17-1` | 17 | 2 | 2026-12-10 08:27 | 62 | sympy |  | stopped with an error | 0 | 0 | 0.6 | AssertionError |
| `compute-18-1` | 18 | 2 | 2026-12-10 08:50 | 50 | mpmath, sympy |  | ran to the end | 0 | 0 | 1.2 | Part 4 OK: h != 0 at all 24 ordered triples of distinct Radau nodes |
| `compute-19-1` | 19 | 2 | 2026-12-10 09:05 | 79 | mpmath, sympy |  | ran to the end | 0 | 0 | 13.5 | Part 4: number of real candidate triples = 18 |
| `compute-20-1` | 20 | 2 | 2026-12-10 09:23 | 65 | sympy |  | ran to the end | 0 | 0 | 1.3 | Part 5 OK: with c3 = 0 the kernel is e_3, and a_53*tau_3 = 0 then kills it |
| `compute-21-1` | 21 | 2 | 2026-12-10 09:41 | 82 | sympy |  | ran to the end | 0 | 0 | 1.6 | Part 4 OK |
| `compute-22-1` | 22 | 2 | 2026-12-10 09:56 | 59 | sympy |  | ran to the end | 0 | 0 | 1.8 | Part 5 OK |
| `compute-23-1` | 23 | 2 | 2026-12-10 10:08 | 46 | sympy |  | ran to the end | 0 | 0 | 0.9 | Part 3 OK |
| `compute-24-1` | 24 | 2 | 2026-12-10 10:23 | 105 | sympy |  | ran to the end | 0 | 0 | 6.3 | Part 3 done |
| `compute-25-1` | 25 | 2 | 2026-12-10 10:50 | 143 | sympy |  | ALL PASS | 28 | 0 | 7.1 | ALL PASS |
| `compute-26-1` | 26 | 2 | 2026-12-10 11:03 | 116 | sympy |  | ALL PASS | 23 | 0 | 3.1 | ALL PASS |
| `compute-27-1` | 27 | 2 | 2026-12-10 11:18 | 104 | sympy |  | ALL PASS | 20 | 0 | 2.1 | ALL PASS |
| `compute-28-1` | 28 | 2 | 2026-12-10 11:32 | 76 | sympy |  | ALL PASS | 9 | 0 | 1.3 | ALL PASS |
| `compute-29-1` | 29 | 2 | 2026-12-10 11:44 | 126 | sympy |  | ALL PASS | 16 | 0 | 1.5 | ALL PASS |
| `compute-30-1` | 30 | 2 | 2026-12-10 11:53 | 49 | sympy |  | ALL PASS | 8 | 0 | 0.6 | ALL PASS |
| `compute-31-1` | 31 | 2 | 2026-12-10 12:07 | 95 | sympy |  | ALL PASS | 18 | 0 | 0.7 | ALL PASS |
| `compute-32-1` | 32 | 2 | 2026-12-10 12:15 | 35 | sympy |  | ALL PASS | 7 | 0 | 1.2 | ALL PASS |
| `compute-33-1` | 33 | 2 | 2026-12-10 12:24 | 91 | numpy | tableau | ran to the end | 1 | 0 | 0.1 | PASS |
| `compute-34-1` | 34 | 3 | 2026-12-10 14:43 | 76 | sympy |  | ALL PASS | 21 | 0 | 0.8 | ALL PASS |
| `compute-35-1` | 35 | 3 | 2026-12-10 14:57 | 111 | sympy |  | ALL PASS | 25 | 0 | 1.2 | ALL PASS |
| `compute-36-1` | 36 | 3 | 2026-12-10 15:11 | 108 | sympy |  | ALL PASS | 23 | 0 | 0.8 | ALL PASS |
| `compute-37-1` | 37 | 3 | 2026-12-10 15:22 | 98 | sympy |  | ALL PASS | 13 | 0 | 0.8 | ALL PASS |
| `compute-38-1` | 38 | 3 | 2026-12-10 15:35 | 137 | sympy |  | ALL PASS | 14 | 0 | 0.7 | ALL PASS |
| `compute-39-1` | 39 | 3 | 2026-12-10 15:46 | 86 | sympy |  | ALL PASS | 12 | 0 | 1.1 | ALL PASS |
| `compute-40-1` | 40 | 3 | 2026-12-10 16:02 | 97 | sympy |  | ALL PASS | 15 | 0 | 0.7 | ALL PASS |
| `compute-41-1` | 41 | 3 | 2026-12-10 16:17 | 122 | sympy |  | ALL PASS | 23 | 0 | 1.0 | ALL PASS |
| `compute-42-1` | 42 | 3 | 2026-12-10 16:29 | 117 | sympy |  | ALL PASS | 34 | 0 | 0.6 | ALL PASS |
| `compute-43-1` | 43 | 3 | 2026-12-10 16:43 | 107 | sympy |  | ALL PASS | 20 | 0 | 0.4 | ALL PASS |
| `compute-44-1` | 44 | 3 | 2026-12-10 17:00 | 81 | sympy |  | ALL PASS | 25 | 0 | 0.4 | ALL PASS |
| `compute-45-1` | 45 | 3 | 2026-12-10 17:10 | 55 | sympy |  | ALL PASS | 18 | 0 | 0.4 | ALL PASS |
| `compute-46-1` | 46 | 3 | 2026-12-10 17:36 | 168 | mpmath, sympy |  | ALL PASS | 21 | 0 | 1.5 | ALL PASS |
| `compute-47-1` | 47 | 3 | 2026-12-10 17:50 | 134 | mpmath, sympy |  | ALL PASS | 21 | 0 | 1.4 | ALL PASS |
| `compute-48-1` | 48 | 3 | 2026-12-10 18:03 | 128 | sympy |  | ALL PASS | 12 | 0 | 0.6 | ALL PASS |
| `compute-49-1` | 49 | 3 | 2026-12-10 18:16 | 97 | numpy, sympy | tableau | ALL PASS | 146 | 0 | 0.8 | ALL PASS |
| `compute-50-1` | 50 | 3 | 2026-12-10 18:29 | 95 | sympy |  | ALL PASS | 15 | 0 | 0.7 | ALL PASS |
| `compute-51-1` | 51 | 3 | 2026-12-10 18:35 | 95 | mpmath, sympy |  | ALL PASS | 4 | 0 | 0.5 | ALL PASS |
| `compute-52-1` | 52 | 3 | 2026-12-10 18:44 | 209 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.6 | ALL PASS |
| `compute-53-1` | 53 | 3 | 2026-12-10 18:56 | 116 | mpmath, sympy |  | ALL PASS | 28 | 0 | 0.6 | ALL PASS |
| `compute-54-1` | 54 | 4 | 2026-12-11 10:43 | 158 | mpmath |  | ALL PASS | 58 | 0 | 0.1 | ALL PASS |
| `compute-55-1` | 55 | 4 | 2026-12-11 10:58 | 90 | mpmath, sympy |  | ALL PASS | 13 | 0 | 0.6 | ALL PASS |
| `compute-56-1` | 56 | 4 | 2026-12-11 11:14 | 108 | sympy |  | ALL PASS | 35 | 0 | 0.6 | ALL PASS |
| `compute-57-1` | 57 | 4 | 2026-12-11 11:30 | 174 | mpmath, sympy |  | ALL PASS | 23 | 0 | 4.0 | ALL PASS |
| `compute-58-1` | 58 | 4 | 2026-12-11 11:45 | 92 | mpmath, sympy |  | ALL PASS | 16 | 0 | 0.7 | ALL PASS |
| `compute-59-1` | 59 | 4 | 2026-12-11 11:59 | 118 | sympy |  | ALL PASS | 49 | 0 | 0.8 | ALL PASS |
| `compute-60-1` | 60 | 4 | 2026-12-11 12:11 | 80 | mpmath, sympy |  | ALL PASS | 11 | 0 | 0.5 | ALL PASS |
| `compute-62-1` | 62 | 4 | 2026-12-11 12:25 | 65 | mpmath, sympy |  | ALL PASS | 13 | 0 | 0.5 | ALL PASS |
| `compute-63-1` | 63 | 5 | 2026-12-11 13:32 | 167 | mpmath, sympy |  | ALL PASS | 27 | 0 | 0.9 | ALL PASS |
| `compute-64-1` | 64 | 5 | 2026-12-11 13:44 | 93 | sympy |  | ALL PASS | 17 | 0 | 1.1 | ALL PASS |
| `compute-65-1` | 65 | 5 | 2026-12-11 13:56 | 102 | sympy |  | ALL PASS | 21 | 0 | 0.9 | ALL PASS |
| `compute-66-1` | 66 | 5 | 2026-12-11 14:13 | 111 | sympy |  | ALL PASS | 9 | 0 | 0.8 | ALL PASS |
| `compute-67-1` | 67 | 5 | 2026-12-11 14:29 | 111 | sympy |  | ALL PASS | 16 | 0 | 0.9 | ALL PASS |
| `compute-68-1` | 68 | 5 | 2026-12-11 14:45 | 121 | sympy |  | ALL PASS | 9 | 0 | 0.5 | ALL PASS |
| `compute-69-1` | 69 | 5 | 2026-12-11 14:58 | 136 | sympy |  | ALL PASS | 15 | 0 | 0.8 | ALL PASS |
| `compute-70-1` | 70 | 5 | 2026-12-11 15:13 | 163 | mpmath, sympy |  | ALL PASS | 12 | 0 | 0.7 | ALL PASS |
| `compute-71-1` | 71 | 5 | 2026-12-11 15:26 | 94 | sympy |  | ALL PASS | 14 | 0 | 0.5 | ALL PASS |
| `compute-72-1` | 72 | 5 | 2026-12-11 15:44 | 89 | sympy |  | ALL PASS | 11 | 0 | 0.8 | ALL PASS |
| `compute-73-1` | 73 | 5 | 2026-12-11 15:56 | 102 | sympy |  | ALL PASS | 16 | 0 | 0.6 | ALL PASS |
| `compute-74-1` | 74 | 5 | 2026-12-11 16:09 | 90 | sympy |  | ALL PASS | 16 | 0 | 0.6 | ALL PASS |
| `compute-75-1` | 75 | 5 | 2026-12-11 16:23 | 103 | sympy |  | ALL PASS | 20 | 0 | 0.9 | ALL PASS |
| `compute-76-1` | 76 | 5 | 2026-12-11 16:39 | 66 | sympy |  | ALL PASS | 12 | 0 | 1.4 | ALL PASS |
| `compute-77-1` | 77 | 5 | 2026-12-11 16:53 | 112 | mpmath, sympy |  | ALL PASS | 9 | 0 | 0.7 | ALL PASS |
| `compute-78-1` | 78 | 5 | 2026-12-11 17:10 | 108 | sympy |  | ALL PASS | 15 | 0 | 0.4 | ALL PASS |
| `compute-79-1` | 79 | 5 | 2026-12-11 17:16 | 104 | mpmath, sympy |  | ALL PASS | 6 | 0 | 0.5 | ALL PASS |
| `compute-80-1` | 80 | 5 | 2026-12-11 17:27 | 120 | mpmath, sympy |  | ALL PASS | 9 | 0 | 0.7 | ALL PASS |
| `compute-81-1` | 81 | 5 | 2026-12-11 17:33 | 47 | sympy |  | ALL PASS | 8 | 0 | 1.2 | ALL PASS |
| `compute-82-1` | 82 | 5 | 2026-12-11 17:47 | 129 | mpmath, sympy |  | ALL PASS | 11 | 0 | 0.9 | ALL PASS |
| `compute-83-1` | 83 | 6 | 2026-12-16 09:01 | 104 | mpmath, sympy |  | stopped with an error | 6 | 0 | 1.2 | mpmath.libmp.libhyper.NoConvergence: convergence to root failed; try n < 45 or maxsteps > 500 |
| `compute-84-1` | 84 | 6 | 2026-12-16 09:14 | 143 | mpmath, sympy |  | ALL PASS | 10 | 0 | 1.5 | ALL PASS |
| `compute-85-1` | 85 | 6 | 2026-12-16 09:26 | 276 | mpmath, sympy |  | SOME FAIL | 5 | 1 | 0.4 | SOME FAIL |
| `compute-86-1` | 86 | 6 | 2026-12-16 09:42 | 104 | mpmath, sympy |  | ALL PASS | 15 | 0 | 1.1 | ALL PASS |
| `compute-87-1` | 87 | 6 | 2026-12-16 09:58 | 106 | sympy |  | ALL PASS | 6 | 0 | 1.0 | ALL PASS |
| `compute-88-1` | 88 | 6 | 2026-12-16 10:13 | 163 | mpmath, sympy |  | ALL PASS | 5 | 0 | 8.2 | ALL PASS |
| `compute-89-1` | 89 | 6 | 2026-12-16 10:29 | 55 | sympy |  | ALL PASS | 4 | 0 | 0.6 | ALL PASS |
| `compute-89-2` | 89 | 6 | 2026-12-16 10:29 | 216 | mpmath, sympy |  | SOME FAIL | 2 | 1 | 9.0 | SOME FAIL |
| `compute-90-1` | 90 | 6 | 2026-12-16 10:40 | 221 | mpmath, sympy |  | SOME FAIL | 5 | 1 | 0.7 | SOME FAIL |
| `compute-91-1` | 91 | 6 | 2026-12-16 10:56 | 122 | mpmath, sympy |  | SOME FAIL | 7 | 3 | 0.7 | SOME FAIL |
| `compute-92-1` | 92 | 6 | 2026-12-16 11:09 | 134 | mpmath, sympy |  | SOME FAIL | 7 | 1 | 0.8 | SOME FAIL |
| `compute-93-1` | 93 | 6 | 2026-12-16 11:23 | 112 | sympy |  | ALL PASS | 8 | 0 | 1.3 | ALL PASS |
| `compute-94-1` | 94 | 6 | 2026-12-16 11:35 | 119 | sympy |  | stopped with an error | 8 | 0 | 1.8 | TypeError: int() argument must be a string, a bytes-like object or a real number, not 'BooleanFalse' |
| `compute-95-1` | 95 | 6 | 2026-12-16 11:49 | 107 | sympy |  | ALL PASS | 29 | 0 | 1.3 | ALL PASS |
| `compute-96-1` | 96 | 6 | 2026-12-16 12:05 | 101 | sympy |  | ALL PASS | 30 | 0 | 0.5 | ALL PASS |
| `compute-97-1` | 97 | 6 | 2026-12-16 12:27 | 95 | mpmath, sympy |  | stopped with an error | 0 | 0 | 0.0 | SyntaxError: '(' was never closed |
| `compute-98-1` | 98 | 6 | 2026-12-16 12:39 | 61 | sympy |  | ALL PASS | 5 | 0 | 0.4 | ALL PASS |
| `compute-99-1` | 99 | 6 | 2026-12-16 12:48 | 58 | sympy |  | ALL PASS | 6 | 0 | 0.4 | ALL PASS |
| `compute-100-1` | 100 | 6 | 2026-12-16 12:55 | 68 | sympy |  | ALL PASS | 5 | 0 | 0.6 | ALL PASS |
| `compute-101-1` | 101 | 6 | 2026-12-16 13:05 | 133 | mpmath, sympy |  | ALL PASS | 6 | 0 | 1.0 | ALL PASS |
| `compute-102-1` | 102 | 6 | 2026-12-16 13:12 | 98 | mpmath, sympy |  | ALL PASS | 7 | 0 | 0.8 | ALL PASS |
| `compute-103-1` | 103 | 7 | 2026-12-16 23:47 | 115 | mpmath, sympy |  | ALL PASS | 19 | 0 | 0.8 | ALL PASS |
| `compute-104-1` | 104 | 7 | 2026-12-17 00:02 | 106 | mpmath, sympy |  | ALL PASS | 8 | 0 | 0.6 | ALL PASS |
| `compute-105-1` | 105 | 7 | 2026-12-17 00:18 | 112 | mpmath, sympy |  | ALL PASS | 8 | 0 | 0.6 | ALL PASS |
| `compute-106-1` | 106 | 7 | 2026-12-17 00:33 | 127 | mpmath, sympy |  | ALL PASS | 13 | 0 | 0.7 | ALL PASS |
| `compute-107-1` | 107 | 7 | 2026-12-17 00:51 | 86 | mpmath, sympy |  | ALL PASS | 12 | 0 | 0.5 | ALL PASS |
| `compute-108-1` | 108 | 7 | 2026-12-17 01:16 | 94 | mpmath, sympy |  | ALL PASS | 6 | 0 | 0.5 | ALL PASS |
| `compute-109-1` | 109 | 7 | 2026-12-17 01:27 | 99 | mpmath, sympy |  | ALL PASS | 7 | 0 | 0.4 | ALL PASS |
| `compute-110-1` | 110 | 7 | 2026-12-17 01:38 | 89 | mpmath, sympy |  | ALL PASS | 9 | 0 | 0.6 | ALL PASS |
| `compute-111-1` | 111 | 7 | 2026-12-17 01:54 | 98 | mpmath, sympy |  | ALL PASS | 8 | 0 | 0.6 | ALL PASS |
| `compute-112-1` | 112 | 7 | 2026-12-17 02:08 | 116 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.8 | ALL PASS |
| `compute-113-1` | 113 | 7 | 2026-12-17 02:27 | 90 | sympy |  | ALL PASS | 11 | 0 | 1.5 | ALL PASS |
| `compute-114-1` | 114 | 7 | 2026-12-17 02:37 | 66 | sympy |  | ALL PASS | 8 | 0 | 0.5 | ALL PASS |
| `compute-115-1` | 115 | 7 | 2026-12-17 02:49 | 109 | sympy |  | ALL PASS | 6 | 0 | 0.6 | ALL PASS |
| `compute-116-1` | 116 | 7 | 2026-12-17 03:03 | 126 | sympy |  | ALL PASS | 10 | 0 | 1.4 | ALL PASS |
| `compute-117-1` | 117 | 7 | 2026-12-17 03:19 | 97 | mpmath, sympy |  | ALL PASS | 11 | 0 | 0.7 | ALL PASS |
| `compute-118-1` | 118 | 7 | 2026-12-17 03:32 | 102 | mpmath, sympy |  | ALL PASS | 9 | 0 | 2.9 | ALL PASS |
| `compute-119-1` | 119 | 7 | 2026-12-17 03:47 | 92 | sympy |  | ALL PASS | 6 | 0 | 0.6 | ALL PASS |
| `compute-120-1` | 120 | 7 | 2026-12-17 04:03 | 85 | mpmath, sympy |  | ALL PASS | 6 | 0 | 0.9 | ALL PASS |
| `compute-121-1` | 121 | 7 | 2026-12-17 04:20 | 99 | mpmath, sympy |  | ALL PASS | 4 | 0 | 0.4 | ALL PASS |
| `compute-122-1` | 122 | 7 | 2026-12-17 04:33 | 90 | mpmath, sympy |  | ALL PASS | 7 | 0 | 0.5 | ALL PASS |
| `compute-123-1` | 123 | 7 | 2026-12-17 04:42 | 115 | mpmath, sympy |  | ALL PASS | 12 | 0 | 1.2 | ALL PASS |
| `compute-124-1` | 124 | 7 | 2026-12-17 04:54 | 114 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.8 | ALL PASS |
| `compute-125-1` | 125 | 7 | 2026-12-17 05:04 | 106 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.7 | ALL PASS |
| `compute-126-1` | 126 | 7 | 2026-12-17 05:18 | 70 | sympy |  | ALL PASS | 9 | 0 | 0.5 | ALL PASS |
| `compute-127-1` | 127 | 7 | 2026-12-17 05:31 | 125 | mpmath, sympy |  | ALL PASS | 9 | 0 | 0.7 | ALL PASS |
| `compute-128-1` | 128 | 7 | 2026-12-17 05:49 | 112 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.9 | ALL PASS |
| `compute-129-1` | 129 | 7 | 2026-12-17 06:00 | 96 | sympy |  | ALL PASS | 10 | 0 | 4.7 | ALL PASS |
| `compute-130-1` | 130 | 7 | 2026-12-17 06:10 | 95 | sympy |  | ALL PASS | 10 | 0 | 0.4 | ALL PASS |
| `compute-131-1` | 131 | 7 | 2026-12-17 06:25 | 100 | mpmath, sympy |  | ALL PASS | 7 | 0 | 0.9 | ALL PASS |
| `compute-132-1` | 132 | 7 | 2026-12-17 06:32 | 112 | mpmath, sympy |  | ALL PASS | 9 | 0 | 0.8 | ALL PASS |
| `compute-133-1` | 133 | 7 | 2026-12-17 06:47 | 88 | sympy |  | ALL PASS | 8 | 0 | 0.8 | ALL PASS |
| `compute-134-1` | 134 | 7 | 2026-12-17 06:54 | 66 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.6 | ALL PASS |
| `compute-135-1` | 135 | 8 | 2026-12-17 08:56 | 67 | sympy |  | ALL PASS | 11 | 0 | 0.8 | ALL PASS |
| `compute-136-1` | 136 | 8 | 2026-12-17 09:10 | 68 | sympy |  | ALL PASS | 10 | 0 | 1.5 | ALL PASS |
| `compute-137-1` | 137 | 8 | 2026-12-17 09:25 | 107 | mpmath, sympy |  | ALL PASS | 12 | 0 | 2.6 | ALL PASS |
| `compute-138-1` | 138 | 8 | 2026-12-17 10:47 | 105 | sympy |  | ALL PASS | 10 | 0 | 9.4 | ALL PASS |
| `compute-139-1` | 139 | 8 | 2026-12-17 11:02 | 82 | sympy |  | ALL PASS | 7 | 0 | 77.4 | ALL PASS |
| `compute-140-1` | 140 | 8 | 2026-12-17 11:20 | 126 | mpmath, sympy |  | SOME FAIL | 6 | 1 | 18.1 | SOME FAIL |
| `compute-141-1` | 141 | 8 | 2026-12-17 11:31 | 134 | mpmath, sympy |  | SOME FAIL | 5 | 1 | 15.0 | SOME FAIL |
| `compute-142-1` | 142 | 8 | 2026-12-17 11:43 | 91 | mpmath, sympy |  | ALL PASS | 8 | 0 | 0.8 | ALL PASS |
| `compute-143-1` | 143 | 8 | 2026-12-17 11:52 | 80 | sympy |  | ALL PASS | 12 | 0 | 1.3 | ALL PASS |
| `compute-144-1` | 144 | 8 | 2026-12-17 12:02 | 68 | sympy |  | ALL PASS | 7 | 0 | 0.7 | ALL PASS |
| `compute-145-1` | 145 | 8 | 2026-12-17 12:15 | 116 | none |  | ALL PASS | 5 | 0 | 1.4 | ALL PASS |
| `compute-146-1` | 146 | 8 | 2026-12-17 12:35 | 63 | sympy |  | ALL PASS | 5 | 0 | 0.4 | ALL PASS |
| `compute-148-1` | 148 | 8 | 2026-12-17 12:51 | 112 | sympy |  | ALL PASS | 13 | 0 | 1.3 | ALL PASS |
| `compute-151-1` | 151 | 8 | 2026-12-17 13:14 | 56 | sympy |  | ALL PASS | 13 | 0 | 0.9 | Verdict: identities only (exact). Theorem 151A is a hand proof and is not tested here. |
| `compute-152-1` | 152 | 8 | 2026-12-17 13:27 | 67 | sympy |  | ALL PASS | 17 | 0 | 0.8 | Not tested: the hand arguments of 152A and 152B and the (alpha3) data. |
| `compute-153-1` | 153 | 9 | 2026-12-27 21:04 | 125 | mpmath, sympy |  | stopped with an error | 1 | 0 | 0.3 | AttributeError: 'int' object has no attribute 'subs' |
| `compute-154-1` | 154 | 9 | 2026-12-27 21:38 | 99 | sympy |  | ALL PASS | 12 | 0 | 3.1 | ALL PASS |
| `compute-155-1` | 155 | 9 | 2026-12-27 21:58 | 96 | sympy |  | ALL PASS | 16 | 0 | 14.8 | ALL PASS |
| `compute-156-1` | 156 | 9 | 2026-12-27 22:12 | 128 | mpmath, sympy |  | ALL PASS | 10 | 0 | 0.7 | ALL PASS |
| `compute-157-1` | 157 | 9 | 2026-12-27 22:31 | 102 | mpmath, sympy |  | SOME FAIL | 9 | 2 | 1.2 | SOME FAIL t=1s |
| `compute-158-1` | 158 | 9 | 2026-12-27 22:50 | 81 | sympy |  | ALL PASS | 6 | 0 | 0.8 | ALL PASS |
| `compute-159-1` | 159 | 9 | 2026-12-27 23:01 | 120 | mpmath, sympy |  | ALL PASS | 8 | 0 | 1.2 | ALL PASS |
| `compute-160-1` | 160 | 9 | 2026-12-27 23:14 | 121 | mpmath, sympy |  | ALL PASS | 6 | 0 | 0.7 | ALL PASS |
| `compute-161-1` | 161 | 9 | 2026-12-27 23:24 | 58 | sympy |  | ALL PASS | 10 | 0 | 0.5 | ALL PASS |
| `compute-162-1` | 162 | 9 | 2026-12-27 23:33 | 74 | sympy |  | ALL PASS | 8 | 0 | 0.5 | ALL PASS |
| `compute-163-1` | 163 | 9 | 2026-12-27 23:48 | 116 | mpmath, numpy, sympy |  | ALL PASS | 11 | 0 | 0.6 | ALL PASS |
| `compute-164-1` | 164 | 9 | 2026-12-28 00:02 | 102 | mpmath, sympy |  | ALL PASS | 11 | 0 | 2.3 | ALL PASS |
| `compute-165-1` | 165 | 9 | 2026-12-28 00:12 | 55 | sympy |  | ALL PASS | 11 | 0 | 0.9 | ALL PASS |
| `compute-166-1` | 166 | 9 | 2026-12-28 00:26 | 78 | numpy, sympy |  | ALL PASS | 13 | 0 | 1.0 | ALL PASS |
| `compute-167-1` | 167 | 9 | 2026-12-28 00:33 | 48 | sympy |  | ALL PASS | 5 | 0 | 0.8 | ALL PASS |
| `compute-168-1` | 168 | 9 | 2026-12-28 00:39 | 35 | sympy |  | ALL PASS | 5 | 0 | 1.2 | ALL PASS |
| `compute-169-1` | 169 | 9 | 2026-12-28 00:46 | 81 | sympy |  | ALL PASS | 13 | 0 | 1.3 | ALL PASS |

## The ten programs that read a tableau, on the methods of Part 1 (1 January 2027)

In December these programs were given tableaux of the project that are not in this repository. On 1 January 2027 `run_all.py` ran them on the methods of Part 1, whose coefficients are in the folder `coefficients/` of this repository. A program that reads one tableau was given the method `S1`, as floating-point numbers. `compute-49-1` reads a folder of tableaux and was given all 19 entries of `coefficients/`. The outputs are in `outputs-public-input/`, and `run_all.py` compares a new run with them.

| Program | Given | Result | PASS | FAIL | Seconds | Last line of the output, or the error |
|---|---|---|---|---|---|---|
| `compute-1-2` | S1.float.json | ran to the end | 0 | 0 | 0.1 | K5 Aq in span(q,cq) on J rel.resid 0.1829668384726591 (expected NOT small at 13 stages) |
| `compute-9-1` | S1.float.json | ran to the end | 0 | 0 | 0.6 | j=8 dimE=13 dimD=11 pi=7 n=0 |
| `compute-10-1` | S1.float.json | ran to the end | 0 | 0 | 0.4 | stages 9,10 share node 0.333333: level(e_i-e_j) = 3, level((e_i-e_j)A) = 2 |
| `compute-11-1` | S1.float.json | ran to the end | 0 | 0 | 0.6 | [(np.float64(0.0), np.float64(-0.8022959183673469)), (np.float64(0.5), np.float64(-1.0396825396825458)), (n... |
| `compute-12-1` | S1.float.json | ran to the end | 0 | 0 | 0.4 | top identity r=4 (expect 0): 5.55e-17 |
| `compute-13-1` | S1.float.json | ran to the end | 0 | 0 | 0.5 | support of Delta_2: [1, 5, 6, 7, 8, 9, 10, 11, 12] node values there: [0.0, 0.071428571, 0.333333333, 0.5,... |
| `compute-14-1` | S1.float.json | ran to the end | 0 | 0 | 5.2 | supp tau: [2, 3, 4] node values there: [0.215439856, 0.375, 0.5] |
| `compute-15-1` | S1.float.json | ran to the end | 0 | 0 | 10.4 | Delta_4 on E_4 (expect ~0): 6.64e-16 at stage s: 0.00e+00 max entry: 1.78e-01 |
| `compute-33-1` | S1.float.json | ran to the end | 1 | 0 | 0.1 | PASS |
| `compute-49-1` | a folder with the 19 entries of coefficients/ as floating-point numbers | ALL PASS | 59 | 0 | 0.5 | ALL PASS |

## The two programs that had not finished in December, on 1 January 2027

Both were started again on 1 January 2027, in the environment of December, with a limit of 12 hours each.

| Program | Result | PASS | FAIL | Minutes | Output | Last line of the output |
|---|---|---|---|---|---|---|
| `compute-2-2` | stopped by the project | 0 | 0 | 33 | `outputs/compute-2-2-partial-2027-01-01.log` | eq1 - (2 c3/3) eq0 == 0: True |
| `compute-6-2` | ran to the end | 0 | 0 | 33 | `outputs/compute-6-2.log` | S0 seed 5 : no root found in 300 tries |

"stopped by the project" means that the program was still running when the project ended it. For `compute-2-2` the reason is in `FOLLOWUPS.md`: the follow-up program `followups/compute-2-2-rank.py` measures why it does not finish, and computes its three ranks in another way.
