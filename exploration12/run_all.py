#!/usr/bin/env python3
"""Run the programs of this folder again and compare each result with the one stored in December 2026.

    python run_all.py                     every program except the two that did not finish in December
    python run_all.py --run 7             the programs of one run (1 to 9)
    python run_all.py --only 103-1 104-1  single programs, by session and number
    python run_all.py --limit 600         seconds allowed for each program (default 600)
    python run_all.py --jobs 4            how many programs run at the same time (default 1)
    python run_all.py --slow              also the two programs that did not finish in December

It needs Python 3 with sympy, mpmath and numpy, and nothing else. In December 2026 the programs ran with
Python 3.10.12, sympy 1.14.0, mpmath 1.3.0 and numpy 2.2.6.

Each program runs as its own process in an empty scratch folder, as in December, and cannot change this folder.
Nothing is written here.

What is compared with the stored result (programs.json): how the program ended, the number of its PASS and
FAIL lines, and its last line.

    same            all of these agree
    same verdict    it ended the same way with the same numbers of PASS and FAIL lines; only the last line differs
    DIFFERENT       it ended in another way, or the numbers of PASS and FAIL lines differ
    other input     ten programs read a tableau. In December they were given a tableau that is not in this
                    repository. Here they get the method S1 of Part 1, so their results are shown, not compared.
    no stored result  the two programs that did not finish in December (only with --slow)

Some programs use random numbers or print times, so a second run need not print the same bytes.
The command ends with exit code 1 if a result is DIFFERENT, and with 0 otherwise.
"""
import argparse, concurrent.futures, json, os, platform, subprocess, sys, tempfile, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))


def read_result(stdout, exit_code, timed_out):
    lines = [l for l in stdout.split("\n") if l.strip()]
    r = {
        "exit": exit_code, "timed_out": timed_out,
        "pass_lines": sum(1 for l in lines if l.startswith("PASS")),
        "fail_lines": sum(1 for l in lines if l.startswith("FAIL")),
        "says_all_pass": any("ALL PASS" in l for l in lines),
        "says_some_fail": any("SOME FAIL" in l for l in lines),
        "last_line": lines[-1].strip() if lines else "",
    }
    if timed_out:
        r["verdict"] = "stopped at the time limit"
    elif exit_code != 0:
        r["verdict"] = "stopped with an error"
    elif r["says_some_fail"] or r["fail_lines"] > 0:
        r["verdict"] = "SOME FAIL"
    elif r["says_all_pass"]:
        r["verdict"] = "ALL PASS"
    else:
        r["verdict"] = "ran to the end"
    return r


def tableau_of_S1(folder):
    """The method S1 of Part 1 as floating-point numbers, in the form that the tableau programs read."""
    with open(os.path.join(HERE, "..", "coefficients", "S1.json"), encoding="utf-8") as fh:
        m = json.load(fh)["method"]
    num = lambda x: float(Fraction(x))
    d = {"name": "S1", "source": "coefficients/S1.json",
         "A": [[num(x) for x in row] for row in m["A"]], "b": [num(x) for x in m["b"]], "c": [num(x) for x in m["c"]]}
    path = os.path.join(folder, "S1.float.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(d, fh)
    return path


def run_one(p, limit, flags):
    with tempfile.TemporaryDirectory() as wd:
        args = []
        if p["input"] == "tableau-file":
            args = [tableau_of_S1(wd)]
        elif p["input"] == "tableau-folder":
            sub = os.path.join(wd, "tableaux")
            os.mkdir(sub)
            tableau_of_S1(sub)
            args = [sub]
        cmd = [sys.executable] + flags + [os.path.join(HERE, "programs", p["program"] + ".py")] + args
        t0 = time.time()
        try:
            c = subprocess.run(cmd, cwd=wd, capture_output=True, timeout=limit)
            out, err, code, timed_out = c.stdout, c.stderr, c.returncode, False
        except subprocess.TimeoutExpired as e:
            out, err, code, timed_out = e.stdout or b"", e.stderr or b"", None, True
        seconds = time.time() - t0
    r = read_result(out.decode("utf-8", "replace"), code, timed_out)
    r["seconds"] = round(seconds, 1)
    err = err.decode("utf-8", "replace").strip()
    r["error"] = err.split("\n")[-1].strip() if err else ""
    return r


def compare(p, r):
    d = p["december"]
    if p["input"] != "none":
        return "other input"
    if d["verdict"] == "not finished":
        return "no stored result"
    if r["verdict"] != d["verdict"] or r["pass_lines"] != d["pass_lines"] or r["fail_lines"] != d["fail_lines"]:
        return "DIFFERENT"
    return "same" if r["last_line"] == d["last_line"] else "same verdict"


def main():
    ap = argparse.ArgumentParser(description="Run the programs again and compare with the stored results.")
    ap.add_argument("--run", type=int, choices=range(1, 10), help="only the programs of this run")
    ap.add_argument("--only", nargs="+", metavar="SESSION-NUMBER", help="only these programs, for example 103-1")
    ap.add_argument("--limit", type=float, default=600, help="seconds allowed for each program (default 600)")
    ap.add_argument("--jobs", type=int, default=1, help="programs that run at the same time (default 1)")
    ap.add_argument("--slow", action="store_true", help="also the two programs that did not finish in December")
    a = ap.parse_args()

    with open(os.path.join(HERE, "programs.json"), encoding="utf-8") as fh:
        programs = json.load(fh)["programs"]
    chosen = programs
    if a.run:
        chosen = [p for p in chosen if p["run"] == a.run]
    if a.only:
        want = {"compute-" + x.replace("compute-", "") for x in a.only}
        chosen = [p for p in chosen if p["program"] in want]
        missing = want - {p["program"] for p in chosen}
        if missing:
            sys.exit("no such program: " + ", ".join(sorted(missing)))
    elif not a.slow:
        chosen = [p for p in chosen if p["december"]["verdict"] != "not finished"]

    # as in December the programs run isolated (-I); without the libraries in that mode, they run plainly
    probe = "import sympy, mpmath, numpy; print(sympy.__version__, mpmath.__version__, numpy.__version__)"
    flags = ["-I", "-u"]
    c = subprocess.run([sys.executable, "-I", "-c", probe], capture_output=True)
    if c.returncode != 0:
        flags = ["-u"]
        c = subprocess.run([sys.executable, "-c", probe], capture_output=True)
        if c.returncode != 0:
            sys.exit("This needs sympy, mpmath and numpy:  python -m pip install sympy mpmath numpy")
    v = c.stdout.decode().split()
    print(f"Python {platform.python_version()}, sympy {v[0]}, mpmath {v[1]}, numpy {v[2]}, {platform.system()} {platform.machine()}; "
          f"python {' '.join(flags)}; limit {a.limit:g} s; {len(chosen)} programs")
    print()
    print(f"{'program':16} {'stored in December':24} {'now':24} {'PASS':>9} {'FAIL':>7} {'seconds':>8}  comparison")

    tally, different = {}, []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, a.jobs)) as pool:
        for p, r in zip(chosen, pool.map(lambda q: run_one(q, a.limit, flags), chosen)):
            d, what = p["december"], compare(p, r)
            tally[what] = tally.get(what, 0) + 1
            if what == "DIFFERENT":
                different.append(p["program"])
            print(f"{p['program']:16} {d['verdict']:24} {r['verdict']:24} {str(d['pass_lines']) + '/' + str(r['pass_lines']):>9} "
                  f"{str(d['fail_lines']) + '/' + str(r['fail_lines']):>7} {r['seconds']:>8}  {what}"
                  + (f"   [{r['error'][:70]}]" if r["verdict"].startswith("stopped") and r["error"] else ""), flush=True)
    print()
    print("PASS and FAIL: stored in December / now.")
    print("Result: " + ", ".join(f"{n} {k}" for k, n in sorted(tally.items())) + ".")
    if different:
        print("DIFFERENT: " + ", ".join(different))
    sys.exit(1 if different else 0)


if __name__ == "__main__":
    main()
