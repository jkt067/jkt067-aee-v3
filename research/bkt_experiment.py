"""How accurate is AEE's mastery model? A test on real student data.

Data: ASSISTments 2009-2010 skill-builder (the "assist2009_updated" split used in
knowledge-tracing papers), from https://github.com/jennyzhang0215/DKVMN.
Real middle-school math students answering questions tagged with 110 skills.

Question: when AEE predicts whether a student will get the next question on a
skill right, how good is that prediction? We compare:

  A. AEE today: the same four numbers for every skill
     (start 0.20, learn 0.15, guess 0.25, slip 0.10)
  B. Per-skill numbers fitted from training students (pyBKT, EM)
  C. Per-skill fitted, with guess/slip capped at AEE's sanity limits
  D. Baseline with no learning at all: each skill's average correct rate

Each condition predicts every test-student answer BEFORE seeing it, using the
same update rule as aee/bkt.py. Test students are never used for fitting.

Run: python research/bkt_experiment.py /path/to/assist2009_updated
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import log_loss, mean_squared_error, roc_auc_score

AEE = {"init": 0.20, "learn": 0.15, "guess": 0.25, "slip": 0.10}
MASTERY = 0.95


def load(path: Path):
    """Triplet format: count line, skill ids line, correctness line, per student."""
    lines = [l.strip().rstrip(",") for l in path.read_text().splitlines() if l.strip()]
    students = []
    for i in range(0, len(lines) - 2, 3):
        skills = [int(x) for x in lines[i + 1].split(",") if x]
        right = [int(x) for x in lines[i + 2].split(",") if x]
        students.append(list(zip(skills, right)))
    return students


def to_frame(students, offset=0):
    rows = []
    for u, seq in enumerate(students):
        for t, (s, r) in enumerate(seq):
            rows.append((u + offset, t, str(s), r))
    return pd.DataFrame(rows, columns=["user_id", "order_id", "skill_name", "correct"])


def predict(students, params_for):
    """Replay each student; return (prediction before answer, actual, p_known before answer)."""
    preds, actual, known = [], [], []
    for seq in students:
        p = {}
        for s, r in seq:
            prm = params_for(s)
            pk = p.get(s, prm["init"])
            preds.append(pk * (1 - prm["slip"]) + (1 - pk) * prm["guess"])
            actual.append(r)
            known.append(pk)
            # same update as aee/bkt.py: Bayes on the evidence, then a chance to learn
            if r:
                post = pk * (1 - prm["slip"]) / (pk * (1 - prm["slip"]) + (1 - pk) * prm["guess"])
            else:
                post = pk * prm["slip"] / (pk * prm["slip"] + (1 - pk) * (1 - prm["guess"]))
            p[s] = post + (1 - post) * prm["learn"]
    return np.array(preds), np.array(actual), np.array(known)


def metrics(pred, y):
    pred = np.clip(pred, 1e-6, 1 - 1e-6)
    return {"AUC": round(roc_auc_score(y, pred), 4), "RMSE": round(float(np.sqrt(mean_squared_error(y, pred))), 4),
            "log loss": round(log_loss(y, pred), 4)}


def calibration(pred, y):
    bins = [0, .3, .5, .7, .85, .95, 1.01]
    out = []
    for lo, hi in zip(bins, bins[1:]):
        m = (pred >= lo) & (pred < hi)
        if m.sum():
            out.append({"predicted": f"{lo:.2f}-{min(hi, 1):.2f}", "n": int(m.sum()),
                        "mean predicted": round(float(pred[m].mean()), 3), "actually right": round(float(y[m].mean()), 3)})
    return out


def main(folder):
    folder = Path(folder)
    train = load(folder / "assist2009_updated_train.csv")
    test = load(folder / "assist2009_updated_test.csv")
    n_train, n_test = sum(map(len, train)), sum(map(len, test))
    print(f"train: {len(train)} students, {n_train} answers | test: {len(test)} students, {n_test} answers")

    from pyBKT.models import Model
    model = Model(seed=42, num_fits=5)
    model.fit(data=to_frame(train))
    prm = model.params().reset_index()
    fitted = defaultdict(dict)
    for _, row in prm.iterrows():
        if row["param"] in ("prior", "learns", "guesses", "slips"):
            key = {"prior": "init", "learns": "learn", "guesses": "guess", "slips": "slip"}[row["param"]]
            fitted[int(row["skill"])][key] = float(row["value"])

    def capped(p):
        return {**p, "guess": min(p["guess"], 0.30), "slip": min(p["slip"], 0.10)}

    skill_rate = defaultdict(list)
    for seq in train:
        for s, r in seq:
            skill_rate[s].append(r)
    rate = {s: float(np.mean(v)) for s, v in skill_rate.items()}
    overall = float(np.mean([r for seq in train for _, r in seq]))

    results = {}
    conditions = {
        "A. AEE defaults (today)": lambda s: AEE,
        "B. Per-skill fitted": lambda s: fitted.get(s, AEE),
        "C. Per-skill fitted, capped": lambda s: capped(fitted[s]) if s in fitted else AEE,
    }
    known_by = {}
    for name, fn in conditions.items():
        pred, y, known = predict(test, fn)
        results[name] = metrics(pred, y)
        results[name]["calibration"] = calibration(pred, y)
        known_by[name] = (known, y)
    # D. no learning
    pred = np.array([rate.get(s, overall) for seq in test for s, _ in seq])
    y = np.array([r for seq in test for _, r in seq])
    results["D. No learning (skill average)"] = metrics(pred, y)

    # When AEE says "mastered" (p_known >= 0.95), how often is the next answer right?
    for name in ("A. AEE defaults (today)", "C. Per-skill fitted, capped"):
        known, y = known_by[name]
        m = known >= MASTERY
        results[name]["after 'mastered'"] = {"answers": int(m.sum()),
                                             "right": round(float(y[m].mean()), 3) if m.sum() else None}

    # How different are real skills from AEE's one-size defaults?
    df = pd.DataFrame(fitted).T
    results["fitted parameter spread"] = {
        k: {"min": round(df[k].min(), 3), "median": round(df[k].median(), 3), "max": round(df[k].max(), 3)}
        for k in ("init", "learn", "guess", "slip")}
    results["skills"] = len(fitted)

    print(json.dumps(results, indent=2))
    out = Path(__file__).with_name("bkt_results.json")
    out.write_text(json.dumps(results, indent=2))
    print("saved", out)


if __name__ == "__main__":
    main(sys.argv[1])
