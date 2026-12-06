"""Build AEE's hand-written question bank (aee/data/ap_problems.json) from the source files here.

Every question is checked before it goes in:
- 4 different choices, a valid key, a why_wrong note for each of the 3 wrong choices,
  an explanation, a difficulty, and a unit name that matches the course;
- computational questions carry `check`, a sympy expression solved independently of the
  written key. The value must match the keyed choice and must NOT match any other choice.

Questions without `check` are conceptual; they are listed so they can be read by a person.
Run: python3 research/bank/build.py   (exits 1 and writes nothing if any check fails)
"""
import importlib
import subprocess
import tempfile
import random
import json
import re
import sys
from pathlib import Path

import sympy as sp

HERE = Path(__file__).parent
OUT = HERE.parents[1] / "aee" / "data" / "ap_problems.json"
SOURCES = ["calc_ab", "calc_bc", "phys_mech", "phys_em", "chem", "stats", "physics1", "macro", "micro", "biology",
           "apes", "psych", "usgov", "ush", "world", "humgeo", "csa",
           "stats_more", "physics1_more", "econ_more", "micro_more", "biology_more", "apes_more", "history_more",
           "world_more", "geo_gov_more", "usgov_more", "english_lang", "english_lit"]
LETTERS = "ABCD"
x, y, t, k, n = sp.symbols("x y t k n")
NS = {"x": x, "y": y, "t": t, "k": k, "n": n, "idiff": sp.idiff, "Max": sp.Max, "pi": sp.pi, "e": sp.E, "sqrt": sp.sqrt, "ln": sp.log, "log": sp.log,
      "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "sec": sp.sec, "csc": sp.csc, "cot": sp.cot,
      "exp": sp.exp, "atan": sp.atan, "asin": sp.asin, "acos": sp.acos, "oo": sp.oo,
      "Integral": sp.Integral, "integrate": sp.integrate, "diff": sp.diff, "limit": sp.limit,
      "Sum": sp.Sum, "summation": sp.summation, "Rational": sp.Rational, "S": sp.S, "Abs": sp.Abs,
      "nsolve": sp.nsolve, "erf": sp.erf, "ceiling": sp.ceiling, "binomial": sp.binomial, "Float": sp.Float,
      "normcdf": lambda z: (1 + sp.erf(sp.sympify(z) / sp.sqrt(2))) / 2, "solve": sp.solve, "series": sp.series, "factorial": sp.factorial}

SUPER = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻ˣ", "0123456789-x")


def to_sympy(text: str):
    """Best-effort: read the math in a choice like '3π/4', '6x·cos(3x² + 1)', '2.5 m/s'."""
    s = text.strip()
    s = re.sub(r"^[yY]\s*=\s*", "", s)
    s = re.sub(r"\s*\+\s*C\s*$", "", s)
    s = re.sub(r"\s*%$", "", s)
    s = re.sub(r"^\+(?=\d)", "", s)
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)  # 1,000 -> 1000
    s = re.sub(r"^(-|−)?\$", r"\1", s).replace(",", "") if re.match(r"^(-|−)?\$", s) else s
    s = re.sub(r"\s*(m/s²|m/s\^2|m/s|kg·m/s|N·m|N|J|W|kg|m|s|rad/s²|rad/s|Hz|C|V|A|Ω|F|T|Wb|μF|μC|mA|kJ/mol|kJ|J/mol·K|J/K|mol/L|M|g/mol|g|mol|L|atm|K|°C|nm|eV|cm/s|cm³/s|cm²|cm|units|square units|ft/s|ft)\s*$", "", s)
    s = re.sub(r"(?<=[\d)⁰¹²³⁴⁵⁶⁷⁸⁹])\s+[a-zA-Zμ°Ω][a-zA-Zμ°Ω/·²³⁻¹\^]{0,9}$", "", s)  # any other unit, e.g. m/min
    s = s.replace("−", "-").replace("·", "*").replace("×", "*").replace("π", "pi").replace("√", "sqrt")
    s = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹⁻ˣ]+)", lambda m: "**(" + m.group(1).translate(SUPER) + ")", s)
    s = re.sub(r"sqrt(\d+|[a-z])", r"sqrt(\1)", s)
    s = s.replace("^", "**").replace("ln", "log")
    s = re.sub(r"(\d)\s*(pi|sqrt|sin|cos|tan|log|atan|exp|x|y|t|e\b|e\*|\()", r"\1*\2", s)
    s = re.sub(r"\)\s*(\(|x|y|t|pi|sqrt|sin|cos|tan|log|e\b|e\*)", r")*\1", s)
    s = re.sub(r"x\s*(\(|sin|cos|tan|e|ln|log|sqrt)", r"x*\1", s)
    s = re.sub(r"(\d)\s*\*\s*10\*\*", r"\1*10**", s)
    return sp.sympify(s, locals=NS)


def same(a, b) -> bool:
    try:
        if not (a.free_symbols or b.free_symbols):  # numbers: compare as floats (nsimplify hangs on 6.022e23)
            fa, fb = float(sp.N(a)), float(sp.N(b))
            return abs(fa - fb) <= (0.006 * abs(fb) if fb != 0 else 1e-9)
        d = sp.simplify(a - b)
        if d == 0:
            return True
        syms = sorted(d.free_symbols, key=str)  # a different value for each symbol (x = y would hide −x/y vs −y/x)
        pts = [[0.37 + 0.71 * i for i in range(len(syms))], [1.3 + 0.53 * i for i in range(len(syms))],
               [2.1 + 1.17 * i for i in range(len(syms))]]
        return all(abs(complex(d.subs(dict(zip(syms, p))))) < 1e-6 for p in pts)
    except Exception:
        return False


def run_java(body: str, extra: str = "") -> str | None:
    src = "import java.util.*;\npublic class Main {\n" + extra + "\npublic static void main(String[] args) {\n" + body + "\n}\n}\n"
    with tempfile.TemporaryDirectory() as d:
        Path(d, "Main.java").write_text(src)
        c = subprocess.run(["javac", "Main.java"], cwd=d, capture_output=True, text=True)
        if c.returncode:
            print(c.stderr[:400])
            return None
        r = subprocess.run(["java", "-cp", d, "Main"], cwd=d, capture_output=True, text=True, timeout=20)
        return r.stdout.strip() if r.returncode == 0 else None


def main():
    from notes import NOTES
    problems = json.loads(OUT.read_text()) if "--fresh" not in sys.argv else {}
    keep = {s: [p for p in items if "AEE bank" not in p.get("provenance", "")]  # rebuilt below
            for s, items in problems.items()}
    units = {s: {p["unit_number"]: p["unit"] for p in items} for s, items in keep.items()}
    errors, conceptual, checked, ids = [], [], 0, set(p["id"] for items in keep.values() for p in items)
    added = {}
    for name in SOURCES:
        if not (HERE / f"{name}.py").exists():
            continue
        mod = importlib.import_module(name)
        subject = mod.SUBJECT
        units.setdefault(subject, {}).update(getattr(mod, "UNITS", {}))
        for i, q in enumerate(mod.QUESTIONS):
            qid = q["id"]
            if qid in NOTES:
                q = {**q, "why_wrong": {**q["why_wrong"], **NOTES[qid]}}
            where = f"{name}:{qid}"
            if qid in ids:
                errors.append(f"{where}: duplicate id")
            ids.add(qid)
            ch = q["choices"]
            if len(ch) != 4 or len({c.strip() for c in ch}) != 4:
                errors.append(f"{where}: needs 4 different choices")
            key = q["answer"]
            if key not in LETTERS:
                errors.append(f"{where}: bad key {key}")
            wrong = [L for L in LETTERS if L != key]
            if sorted(q.get("why_wrong", {})) != wrong or not all(q["why_wrong"].values()):
                errors.append(f"{where}: why_wrong must cover exactly {wrong}")
            short = [L for L, note in q.get("why_wrong", {}).items() if len(note.split()) < 3]
            if short:  # a note like "No." teaches a student nothing about why their pick was wrong
                errors.append(f"{where}: why_wrong too short for {short}")
            if not q.get("explanation") or q.get("difficulty") not in ("easy", "medium", "hard"):
                errors.append(f"{where}: explanation/difficulty missing")
            if q["unit"] not in units[subject]:
                errors.append(f"{where}: unit {q['unit']} has no name")
            if q.get("java"):
                # CS questions: run the code; its printed output must be the keyed choice and no other choice.
                out = run_java(q["java"], q.get("java_extra", ""))
                keyed = ch[LETTERS.index(key)].strip()
                if out is None:
                    errors.append(f"{where}: Java did not compile/run")
                elif out != keyed:
                    errors.append(f"{where}: Java prints {out!r}, key {key} says {keyed!r}")
                elif any(ch[LETTERS.index(L)].strip() == out for L in wrong):
                    errors.append(f"{where}: a wrong choice equals the output")
                checked += 1
            elif q.get("check"):
                try:
                    want = sp.sympify(q["check"], locals=NS)
                    want = want.doit() if hasattr(want, "doit") else want
                    anti = q.get("antideriv")  # check is the integrand: compare each choice's derivative to it
                    vals = {}
                    for L, c in zip(LETTERS, ch):
                        try:
                            vals[L] = to_sympy(c)
                            if anti and vals[L] is not None:
                                vals[L] = sp.diff(vals[L], x)
                        except Exception:
                            vals[L] = None
                    if vals[key] is None:
                        errors.append(f"{where}: could not read the keyed choice {ch[LETTERS.index(key)]!r}")
                    elif not same(want, vals[key]):
                        errors.append(f"{where}: check gives {want} = {sp.N(want, 6)}, key {key} says {ch[LETTERS.index(key)]!r}")
                    for L in wrong:
                        if vals[L] is not None and same(want, vals[L]):
                            errors.append(f"{where}: wrong choice {L} {ch[LETTERS.index(L)]!r} also equals the answer")
                    checked += 1
                except Exception as e:
                    errors.append(f"{where}: check failed to run: {e}")
            else:
                conceptual.append(f"{where}: {q['prompt'][:70]}... -> {key}) {ch[LETTERS.index(key)]}")
            # Authors write the right answer first; shuffle so the key isn't always A (seeded by id: stable).
            order = list(range(4))
            random.Random(qid).shuffle(order)
            new_ch = [ch[i] for i in order]
            new_key = LETTERS[order.index(LETTERS.index(key))]
            new_why = {LETTERS[order.index(LETTERS.index(L))]: note for L, note in q["why_wrong"].items()}
            ch, key = new_ch, new_key
            q = {**q, "why_wrong": dict(sorted(new_why.items()))}
            added.setdefault(subject, []).append({
                "id": qid, "subject": subject, "unit": units[subject][q["unit"]], "unit_number": q["unit"],
                "question_type": "multiple_choice", "difficulty": q["difficulty"], "prompt": q["prompt"],
                "choices": [f"{L}) {c}" for L, c in zip(LETTERS, ch)], "correct_answer": key,
                "explanation": q["explanation"], "why_wrong": q["why_wrong"],
                "provenance": "AP-style practice problem (AEE bank, checked by research/bank/build.py)"})
    print(f"computational questions re-solved: {checked}; conceptual (read by hand): {len(conceptual)}")
    if "--list" in sys.argv:
        print("\n".join(conceptual))
    if errors:
        print(f"\n{len(errors)} PROBLEMS:")
        print("\n".join(errors))
        sys.exit(1)
    for s, items in added.items():
        keep.setdefault(s, []).extend(items)
    OUT.write_text(json.dumps(keep, indent=2, ensure_ascii=False) + "\n")
    for s, items in keep.items():
        mc = [p for p in items if p["question_type"] == "multiple_choice"]
        per = {}
        for p in mc:
            per[p["unit_number"]] = per.get(p["unit_number"], 0) + 1
        print(s, f"{len(mc)} multiple choice", dict(sorted(per.items())))


if __name__ == "__main__":
    sys.path.insert(0, str(HERE))
    main()
