#!/usr/bin/env python3
"""Run the programs of this folder again and compare each result with the stored one.

    python run_all.py                     169 of the 171 programs, then the follow-up programs
    python run_all.py --run 7             the programs of one run (1 to 9)
    python run_all.py --only 103-1 104-1  single programs, by session and number
    python run_all.py --followups         only the follow-up programs of the folder followups/
    python run_all.py --slow              also compute-6-2, which takes about half an hour
    python run_all.py --limit 600         seconds allowed for each program (default 600; 3600 for compute-6-2)
    python run_all.py --jobs 4            how many programs run at the same time (default 1)
    python run_all.py --save-outputs DIR  also write the whole output of each program into the folder DIR

It needs Python 3 with sympy, mpmath and numpy, and nothing else. In December 2026 the programs ran with
Python 3.10.12, sympy 1.14.0, mpmath 1.3.0 and numpy 2.2.6.

Each program runs as its own process in an empty scratch folder, as in December, and cannot change this folder.
Nothing is written here unless --save-outputs names a folder.

What is compared with the stored result (programs.json): how the program ended, the number of its PASS and
FAIL lines, and its last line.

    same              all of these agree
    same verdict      it ended the same way with the same numbers of PASS and FAIL lines; only the last line
                      differs (for example a time, or the last digits of a floating-point number)
    DIFFERENT         it ended in another way, or the numbers of PASS and FAIL lines differ
    no stored result  there is no complete stored result to compare with

Where the stored results are from.
  - The programs that read no file: from December 2026 (outputs/).
  - Ten programs read a tableau. In December they were given tableaux of the project that are not in this
    repository. Here they get the methods of Part 1 (the folder coefficients/ of this repository): the method S1,
    and compute-49-1, which reads a folder of tableaux, all 19 entries. Their stored results are from
    1 January 2027 (outputs-public-input/).
  - The follow-up programs: from the day each was written, in December 2026 or on 1 January 2027 (followups/).
  - compute-6-2 did not finish within an hour in December. Its stored result is from 1 January 2027.
  - compute-2-2 is left out: it does not finish. followups/compute-2-2-rank.py says why and gives its three
    ranks. "--only 2-2" runs it all the same, up to the limit.

The command ends with exit code 1 if a result is DIFFERENT, and with 0 otherwise.
"""
import argparse, concurrent.futures, glob, json, os, platform, shutil, subprocess, sys, tempfile, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
UNFINISHED = ("not finished", "stopped by the project", "stopped at the time limit")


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


def write_tableau(source, folder):
    """A method of Part 1 as floating-point numbers, in the form that the tableau programs read."""
    with open(source, encoding="utf-8") as fh:
        m = json.load(fh)["method"]
    num = lambda x: float(Fraction(x))
    name = os.path.basename(source)[:-len(".json")]
    d = {"name": name, "source": "coefficients/" + name + ".json",
         "A": [[num(x) for x in row] for row in m["A"]], "b": [num(x) for x in m["b"]], "c": [num(x) for x in m["c"]]}
    path = os.path.join(folder, name + ".float.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(d, fh)
    return path


def command_for(p, wd):
    """The arguments of one program, what to show for them, and the folder it runs in."""
    coefficients = os.path.join(HERE, "..", "coefficients")
    if p.get("followup"):
        if not p["reads"]:
            return [os.path.join(HERE, p["file"])], "none", wd
        # shared_factor.py reads programs of run 6 from a folder beside its own, as the folders of the project
        # lay in December. The scratch folder gets a copy of the program and of these programs, laid out that way.
        own, sessions = os.path.join(wd, "checks"), os.path.join(wd, "fable-12stage-2026-12-16", "sessions")
        os.makedirs(own)
        os.makedirs(sessions)
        shutil.copyfile(os.path.join(HERE, p["file"]), os.path.join(own, os.path.basename(p["file"])))
        for name in p["reads"]:
            shutil.copyfile(os.path.join(HERE, "programs", name + ".py"), os.path.join(sessions, name + ".py"))
        return [os.path.join(own, os.path.basename(p["file"]))], "none (it reads " + ", ".join(p["reads"]) + ")", own
    script = os.path.join(HERE, "programs", p["program"] + ".py")
    if p["input"] == "tableau-file":
        return [script, write_tableau(os.path.join(coefficients, "S1.json"), wd)], "S1.float.json", wd
    if p["input"] == "tableau-folder":
        sub = os.path.join(wd, "tableaux")
        os.mkdir(sub)
        sources = sorted(glob.glob(os.path.join(coefficients, "*.json")))
        for s in sources:
            write_tableau(s, sub)
        return [script, sub], "a folder with the %d entries of coefficients/ as floating-point numbers" % len(sources), wd
    return [script], "none", wd


def run_one(p, limit, flags):
    with tempfile.TemporaryDirectory() as wd:
        args, shown, cwd = command_for(p, wd)
        t0 = time.time()
        try:
            c = subprocess.run([sys.executable] + flags + args, cwd=cwd, capture_output=True, timeout=limit)
            out, err, code, timed_out = c.stdout, c.stderr, c.returncode, False
        except subprocess.TimeoutExpired as e:
            out, err, code, timed_out = e.stdout or b"", e.stderr or b"", None, True
        seconds = time.time() - t0
        out, err = out.decode("utf-8", "replace"), err.decode("utf-8", "replace")
        # a path of the scratch folder or of this folder in a message would differ from run to run
        out = out.replace(wd, "<scratch>").replace(HERE, "<this folder>")
        err = err.replace(wd, "<scratch>").replace(HERE, "<this folder>")
    r = read_result(out, code, timed_out)
    r["seconds"] = round(seconds, 1)
    r["error"] = err.strip().split("\n")[-1].strip() if err.strip() else ""
    r["args"], r["stdout"], r["stderr"], r["limit"] = shown, out, err, limit
    return r


def stored_result(p):
    """The stored result that a new run is compared with."""
    if p.get("followup"):
        return p["stored"]
    if p["input"] != "none":
        return p.get("public_input")
    if p["december"]["verdict"] in UNFINISHED:
        d = p.get("january")
        return d if d and d["verdict"] not in UNFINISHED else None
    return p["december"]


def compare(p, r):
    d = stored_result(p)
    if d is None:
        return "no stored result"
    if r["verdict"] != d["verdict"] or r["pass_lines"] != d["pass_lines"] or r["fail_lines"] != d["fail_lines"]:
        return "DIFFERENT"
    return "same" if r["last_line"] == d["last_line"] else "same verdict"


def main():
    ap = argparse.ArgumentParser(description="Run the programs again and compare with the stored results.")
    ap.add_argument("--run", type=int, choices=range(1, 10), help="only the programs of this run")
    ap.add_argument("--only", nargs="+", metavar="SESSION-NUMBER", help="only these programs, for example 103-1")
    ap.add_argument("--followups", action="store_true", help="only the follow-up programs")
    ap.add_argument("--slow", action="store_true", help="also compute-6-2, which takes about half an hour")
    ap.add_argument("--limit", type=float, help="seconds allowed for each program (default 600; 3600 for compute-6-2)")
    ap.add_argument("--jobs", type=int, default=1, help="programs that run at the same time (default 1)")
    ap.add_argument("--save-outputs", metavar="DIR", help="also write the whole output of each program into this folder")
    a = ap.parse_args()

    with open(os.path.join(HERE, "programs.json"), encoding="utf-8") as fh:
        data = json.load(fh)
    programs = data["programs"]
    followups = [dict(f, followup=True) for f in data.get("followups", []) if f["runs"]]
    finished = lambda p: p["december"]["verdict"] not in UNFINISHED
    # of the two programs that did not finish in December, --slow adds the one with a complete stored result
    slow = lambda p: not finished(p) and stored_result(p) is not None
    if a.followups:
        chosen = followups
    elif a.only:
        want = {"compute-" + x.replace("compute-", "") for x in a.only}
        chosen = [p for p in programs if p["program"] in want]
        missing = want - {p["program"] for p in chosen}
        if missing:
            sys.exit("no such program: " + ", ".join(sorted(missing)))
    else:
        chosen = [p for p in programs if (not a.run or p["run"] == a.run) and (finished(p) or (a.slow and slow(p)))]
        if not a.run:
            chosen += followups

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
    where = f"{platform.system()} {platform.release()}, python {platform.python_version()}, sympy {v[0]}, mpmath {v[1]}, numpy {v[2]}"
    n_f = sum(1 for p in chosen if p.get("followup"))
    print(f"{where}; python {' '.join(flags)}; {len(chosen) - n_f} programs and {n_f} follow-up programs")
    print()
    print(f"{'program':26} {'stored':24} {'now':24} {'PASS':>9} {'FAIL':>7} {'seconds':>8}  comparison")
    if a.save_outputs:
        os.makedirs(a.save_outputs, exist_ok=True)

    def limit_of(p):
        if a.limit:
            return a.limit
        return 3600 if not p.get("followup") and slow(p) else 600

    tally, different = {"programs": {}, "follow-up programs": {}}, []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, a.jobs)) as pool:
        for p, r in zip(chosen, pool.map(lambda q: run_one(q, limit_of(q), flags), chosen)):
            d = stored_result(p)
            what = compare(p, r)
            group = "follow-up programs" if p.get("followup") else "programs"
            tally[group][what] = tally[group].get(what, 0) + 1
            if what == "DIFFERENT":
                different.append(p["program"])
            if a.save_outputs:
                with open(os.path.join(a.save_outputs, p["program"] + ".log"), "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(f"# {p['program']}.py  args={r['args']}  exit={r['exit']}  timed_out={r['timed_out']}  seconds={r['seconds']}  "
                             f"limit={r['limit']:g}  ({where}; run_all.py of {time.strftime('%Y-%m-%d', time.gmtime())})\n"
                             f"# ---- stdout\n{r['stdout']}\n# ---- stderr\n{r['stderr']}")
            sv = d["verdict"] if d else (p["december"]["verdict"] if not p.get("followup") else "")
            sp, sf = (d["pass_lines"], d["fail_lines"]) if d else ("-", "-")
            print(f"{p['program']:26} {sv:24} {r['verdict']:24} {str(sp) + '/' + str(r['pass_lines']):>9} "
                  f"{str(sf) + '/' + str(r['fail_lines']):>7} {r['seconds']:>8}  {what}"
                  + (f"   [{r['error'][:70]}]" if r["verdict"].startswith("stopped") and r["error"] else ""), flush=True)
    print()
    print("PASS and FAIL: stored / now.")
    for group in ("programs", "follow-up programs"):
        if tally[group]:
            print(f"Result for the {sum(tally[group].values())} {group}: "
                  + ", ".join(f"{n} {k}" for k, n in sorted(tally[group].items())) + ".")
    if different:
        print("DIFFERENT: " + ", ".join(different))
    sys.exit(1 if different else 0)


if __name__ == "__main__":
    main()
