"""Three studies on how students learn, to decide how AEE should teach.

Same data as bkt_experiment.py (ASSISTments 2009, real middle-school math students).
Each student's answers are split by skill into "practice runs" (one student, one skill).

1. Stuck detection ("wheel-spinning", Beck & Gong 2013): once a student has missed
   m questions on a skill without mastering it, how likely are they to master it
   by practicing more? If the chance collapses, more questions are wasted and the
   app should switch to teaching.
2. Mastery rules: which rule for "mastered" best predicts the student keeps getting
   it right, and how many questions does each rule ask for?
3. Learning curve: how fast does the error rate fall with each extra question?
   Sets how long a focused practice burst on one idea should be.

Run: python research/teaching_studies.py /path/to/assist2009_updated
"""
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from bkt_experiment import AEE, load, to_frame  # noqa: E402

STREAK = 3  # ASSISTments' own completion rule: 3 right in a row


def runs(students):
    out = []
    for seq in students:
        per = defaultdict(list)
        for s, r in seq:
            per[s].append(r)
        out += [(s, v) for s, v in per.items()]
    return out


def first_streak(v, n=STREAK):
    c = 0
    for i, r in enumerate(v):
        c = c + 1 if r else 0
        if c >= n:
            return i
    return None


def bkt_trace(v, p):
    pk, out = p["init"], []
    for r in v:
        if r:
            post = pk * (1 - p["slip"]) / (pk * (1 - p["slip"]) + (1 - pk) * p["guess"])
        else:
            post = pk * p["slip"] / (pk * p["slip"] + (1 - pk) * (1 - p["guess"]))
        pk = post + (1 - post) * p["learn"]
        out.append(pk)
    return out


def study_stuck(all_runs):
    """P(eventually master | m misses so far and not mastered yet)."""
    rows = []
    for m in range(0, 11):
        reach = mastered = 0
        extra = []
        for _, v in all_runs:
            done = first_streak(v)
            if m == 0:
                reach += 1
                mastered += done is not None
                continue
            misses = 0
            for i, r in enumerate(v):
                if done is not None and i >= done:
                    break  # mastered before reaching m misses
                if not r:
                    misses += 1
                    if misses == m:
                        reach += 1
                        mastered += done is not None
                        if done is not None:
                            extra.append(done - i)
                        break
        if reach >= 50:
            rows.append({"misses so far": m, "runs": reach, "eventually mastered": round(mastered / reach, 3),
                         "more questions needed by those who do (median)": median(extra) if extra else None})
    return rows


def study_mastery_rules(test_runs, fitted):
    rules = {
        "2 right in a row": lambda s, v: first_streak(v, 2),
        "3 right in a row": lambda s, v: first_streak(v, 3),
        "4 right in a row": lambda s, v: first_streak(v, 4),
        "AEE defaults, p >= 0.95": lambda s, v: next((i for i, p in enumerate(bkt_trace(v, AEE)) if p >= .95), None),
        "Fitted per skill, p >= 0.95": lambda s, v: next(
            (i for i, p in enumerate(bkt_trace(v, fitted.get(s, AEE))) if p >= .95), None),
    }
    out = []
    for name, rule in rules.items():
        declared, to_declare, after_right, after_n = 0, [], 0, 0
        for s, v in test_runs:
            i = rule(s, v)
            if i is None:
                continue
            declared += 1
            to_declare.append(i + 1)
            rest = v[i + 1:i + 4]  # the next up to 3 answers on that skill
            after_right += sum(rest)
            after_n += len(rest)
        out.append({"rule": name, "runs declared mastered": round(declared / len(test_runs), 3),
                    "median questions to get there": median(to_declare) if to_declare else None,
                    "next answers checked": after_n,
                    "right afterwards": round(after_right / after_n, 3) if after_n else None})
    return out


def study_curve(all_runs, min_len=8, max_n=12):
    """Error rate on the nth question, among runs with at least min_len questions (same students throughout)."""
    long_runs = [v for _, v in all_runs if len(v) >= min_len]
    curve = []
    for n in range(1, max_n + 1):
        vals = [1 - v[n - 1] for v in long_runs if len(v) >= n]
        if len(vals) >= 100:
            curve.append({"question": n, "runs": len(vals), "error rate": round(float(np.mean(vals)), 3)})
    return {"runs with 8+ questions": len(long_runs), "curve": curve}


def main(folder):
    folder = Path(folder)
    train, test = load(folder / "assist2009_updated_train.csv"), load(folder / "assist2009_updated_test.csv")
    all_runs, test_runs = runs(train + test), runs(test)

    from pyBKT.models import Model
    model = Model(seed=42, num_fits=5)
    model.fit(data=to_frame(train))
    fitted = defaultdict(dict)
    for _, row in model.params().reset_index().iterrows():
        key = {"prior": "init", "learns": "learn", "guesses": "guess", "slips": "slip"}.get(row["param"])
        if key:
            fitted[int(row["skill"])][key] = float(row["value"])

    res = {"practice runs": len(all_runs), "stuck": study_stuck(all_runs),
           "mastery rules (test students)": study_mastery_rules(test_runs, fitted), "curve": study_curve(all_runs)}
    print(json.dumps(res, indent=2))
    Path(__file__).with_name("teaching_results.json").write_text(json.dumps(res, indent=2))


if __name__ == "__main__":
    main(sys.argv[1])
