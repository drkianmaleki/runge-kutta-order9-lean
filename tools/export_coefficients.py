"""
The coefficients of the 19 entries as plain JSON, taken from the Lean data files.

    python tools/export_coefficients.py            writes coefficients/<name>.json
    python tools/export_coefficients.py --check    compares the files that are there with the Lean files

It reads rk13/RK/Data/<name>.lean as text. Every number there is an integer or a fraction of two
integers, and it is written to the JSON file as a string ("3/8", "-524/945", "0"), so that nothing
is rounded. It needs Python 3.8 or later and nothing else. It does not run Lean.
"""
import json
import pathlib
import re
import sys
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "rk13" / "RK" / "Data"
OUT = ROOT / "coefficients"
NAMES = ["S1", "S1cert", "EQ1", "W2", "S6", "N1", "T1", "T2", "T3", "H1", "H2", "H2eq", "DT1", "R4",
         "X4", "C4", "E5", "R5", "X5"]
DEFINITION = re.compile(r"^def ([\w.]+) : (?:List \(List Rat\)|List Rat|Rat) := (.*?)(?=\n\s*\n|\Z)", re.S | re.M)
NUMBER = re.compile(r"-?\d+(?:/\d+)?")


def numbers(text):
    """The value of one Lean definition: a number, a list of numbers or a list of such lists."""
    if re.sub(r"[\s\[\],]", "", NUMBER.sub("", text)):
        raise ValueError("not a plain list of numbers: " + text[:80])
    value = json.loads(NUMBER.sub(lambda m: '"' + m.group(0) + '"', text))

    def exact(x):
        return [exact(y) for y in x] if isinstance(x, list) else str(Fraction(x))
    return exact(value)


def entry(name):
    text = (DATA / (name + ".lean")).read_text(encoding="utf-8")
    d = {key: numbers(value) for key, value in DEFINITION.findall(text)}
    for part in ("A", "b", "c"):  # the 9(7) pair lives on the stages of the method itself
        if d["pair97." + part] != d["member." + part]:
            raise ValueError(name + ": pair97." + part + " differs from member." + part)
    return {
        "name": name,
        "what": "Explicit Runge-Kutta method of order 9 with 13 stages, its 9(7) pair on the same stages "
                "and its 9(8) pair on 14 stages. Exact rational numbers, written as strings.",
        "lean_data": "rk13/RK/Data/" + name + ".lean",
        "lean_statement": "Spec13.Member_" + name,
        "lean_theorem": "Closed13.T13_" + name,
        "method": {"stages": 13, "order": 9, "A": d["member.A"], "b": d["member.b"], "c": d["member.c"]},
        "pair_9_7": {"stages": 13, "order_of_b_hat": 7, "b_hat": d["pair97.bhat"]},
        "pair_9_8": {"stages": 14, "order_of_b_hat": 8, "A": d["pair98.A"], "b": d["pair98.b"],
                     "c": d["pair98.c"], "b_hat": d["pair98.bhat"]},
        "parameters": {key: d["param." + key] for key in ("t", "xi", "alpha", "lam")},
    }


def as_text(e):
    """JSON with one row of a matrix per line."""
    def block(value, indent):
        pad = " " * indent
        if isinstance(value, dict):
            inner = [pad + "  " + json.dumps(k) + ": " + block(v, indent + 2) for k, v in value.items()]
            return "{\n" + ",\n".join(inner) + "\n" + pad + "}"
        if isinstance(value, list) and value and isinstance(value[0], list):
            return "[\n" + ",\n".join(pad + "  " + json.dumps(row) for row in value) + "\n" + pad + "]"
        return json.dumps(value)
    return block(e, 0) + "\n"


def main():
    check = "--check" in sys.argv[1:]
    different = 0
    for name in NAMES:
        e = entry(name)
        target = OUT / (name + ".json")
        if check:
            same = target.is_file() and json.loads(target.read_text(encoding="utf-8")) == e
            different += not same
            print(("same       " if same else "DIFFERENT  ") + "coefficients/" + name + ".json")
        else:
            OUT.mkdir(exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="\n") as f:
                f.write(as_text(e))
            print("written    coefficients/" + name + ".json")
    if check:
        print("RESULT: " + ("all %d files hold the numbers of the Lean files" % len(NAMES) if not different
                            else "%d of %d files differ from the Lean files" % (different, len(NAMES))))
        return 1 if different else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
