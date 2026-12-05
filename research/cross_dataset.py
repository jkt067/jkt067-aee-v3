"""Do AEE's teaching findings hold across different students? Six studies on four datasets.

For each dataset (see datasets.py):
  1. Prediction accuracy on held-out students: AEE's default BKT, per-skill fitted BKT,
     and Performance Factors Analysis (PFA, Pavlik et al. 2009), a logistic model.
  2. Stuck: chance of eventually mastering after m misses without mastering yet.
  3. Learning curve: error rate on the nth question about one skill.
  4. How often students slip on things they know (fitted BKT slip/guess).
  5. Quit risk: chance a student abandons a skill (stops without mastering) right
     after a wrong streak, versus right after a correct answer.
  6. Prerequisites: does having mastered a skill that usually comes first predict
     success on a new skill, beyond the student's general ability?

"Mastered" = 3 right in a row on that skill (the ASSISTments completion rule).
Run: python research/cross_dataset.py  (writes cross_dataset_results.json)
"""
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

import numpy as np
from scipy import sparse
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).parent))
from bkt_experiment import AEE, predict, to_frame  # noqa: E402
from datasets import ALL  # noqa: E402

STREAK = 3


def runs_of(students):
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


# ---------- 1. prediction accuracy ----------
def fit_bkt(train):
    from pyBKT.models import Model
    m = Model(seed=7, num_fits=2)
    m.fit(data=to_frame(train))
    fitted = defaultdict(dict)
    for _, row in m.params().reset_index().iterrows():
        key = {"prior": "init", "learns": "learn", "guesses": "guess", "slips": "slip"}.get(row["param"])
        if key:
            try:
                fitted[int(row["skill"])][key] = float(row["value"])
            except ValueError:
                pass
    return {k: v for k, v in fitted.items() if len(v) == 4}


def pfa_rows(students, skill_index):
    rows, cols, vals, y = [], [], [], []
    K = len(skill_index)
    r = 0
    for seq in students:
        succ, fail = defaultdict(int), defaultdict(int)
        for s, c in seq:
            k = skill_index.get(s)
            if k is not None:
                rows += [r, r, r]
                cols += [k, K + k, 2 * K + k]
                vals += [1.0, np.log1p(succ[s]), np.log1p(fail[s])]
                y.append(c)
                r += 1
            if c:
                succ[s] += 1
            else:
                fail[s] += 1
    X = sparse.csr_matrix((vals, (rows, cols)), shape=(r, 3 * K))
    return X, np.array(y)


def study_accuracy(train, test):
    fitted = fit_bkt(train)
    out = {}
    p, y, _ = predict(test, lambda s: AEE)
    out["BKT, AEE defaults"] = round(roc_auc_score(y, p), 4)
    p, y, _ = predict(test, lambda s: fitted.get(s, AEE))
    out["BKT, fitted per skill"] = round(roc_auc_score(y, p), 4)
    skills = sorted({s for seq in train for s, _ in seq})
    idx = {s: i for i, s in enumerate(skills)}
    Xtr, ytr = pfa_rows(train, idx)
    Xte, yte = pfa_rows(test, idx)
    clf = LogisticRegression(max_iter=300, C=1.0).fit(Xtr, ytr)
    out["PFA (logistic)"] = round(roc_auc_score(yte, clf.predict_proba(Xte)[:, 1]), 4)
    slips = [v["slip"] for v in fitted.values()]
    guesses = [v["guess"] for v in fitted.values()]
    return out, {"median slip": round(median(slips), 3), "median guess": round(median(guesses), 3),
                 "skills fitted": len(fitted)}


# ---------- 2. stuck ----------
def study_stuck(runs):
    rows = []
    base = sum(first_streak(v) is not None for _, v in runs) / len(runs)
    for m in (1, 2, 3, 4, 5, 6, 8, 10):
        reach = mastered = 0
        extra = []
        for _, v in runs:
            done = first_streak(v)
            misses = 0
            for i, r in enumerate(v):
                if done is not None and i >= done:
                    break
                if not r:
                    misses += 1
                    if misses == m:
                        reach += 1
                        if done is not None:
                            mastered += 1
                            extra.append(done - i)
                        break
        if reach >= 30:
            rows.append({"misses": m, "runs": reach, "eventually mastered": round(mastered / reach, 3),
                         "more questions needed (median)": median(extra) if extra else None})
    return {"overall mastery rate": round(base, 3), "by misses": rows}


# ---------- 3. learning curve ----------
def study_curve(runs, min_len=8):
    long_runs = [v for _, v in runs if len(v) >= min_len]
    return {"runs": len(long_runs),
            "error rate by question": [round(1 - float(np.mean([v[n] for v in long_runs])), 3) for n in range(min_len)]}


# ---------- 5. quit risk ----------
def study_quit(runs):
    """P(this is the last answer on the skill, without having mastered it) by the recent pattern."""
    counts = defaultdict(lambda: [0, 0])  # pattern -> [quit, total]
    for _, v in runs:
        done = first_streak(v)
        end = len(v) if done is None else done + 1
        for i in range(end):
            if done is not None and i == done:
                break  # mastering isn't quitting
            last2 = v[max(0, i - 1):i + 1]
            if v[i]:
                key = "after a right answer"
            elif len(last2) == 2 and last2 == [0, 0]:
                key = "after 2 wrong in a row"
            else:
                key = "after 1 wrong"
            quit_now = done is None and i == len(v) - 1
            counts[key][0] += quit_now
            counts[key][1] += 1
    return {k: {"quit rate": round(q / t, 4), "answers": t} for k, (q, t) in counts.items() if t}


# ---------- 6. prerequisites ----------
def first_encounters(students):
    """For each student's first answer on a skill: (skill, correct, mastered-so-far set, attempted set, acc so far)."""
    out = []
    for seq in students:
        streak, mastered, seen, right, n = defaultdict(int), set(), set(), 0, 0
        for s, c in seq:
            if s not in seen:
                out.append((s, c, frozenset(mastered), frozenset(seen), right / n if n else None))
                seen.add(s)
            streak[s] = streak[s] + 1 if c else 0
            if streak[s] >= STREAK:
                mastered.add(s)
            right += c
            n += 1
    return out


def study_prereq(train, test, min_support=40, top=1):
    tr = first_encounters(train)
    # learn, for each skill B, the earlier skill A whose mastery best predicts first-try success on B
    by_b = defaultdict(list)
    for s, c, mastered, seen, acc in tr:
        by_b[s].append((c, mastered, seen))
    prereq = {}
    lifts = []
    for b, items in by_b.items():
        cands = defaultdict(lambda: [0, 0, 0, 0])  # A -> [right|mastered, n|mastered, right|seen-not-mastered, n]
        for c, mastered, seen in items:
            for a in seen:
                k = cands[a]
                if a in mastered:
                    k[0] += c
                    k[1] += 1
                else:
                    k[2] += c
                    k[3] += 1
        best = None
        for a, (rm, nm, rn, nn) in cands.items():
            if nm >= min_support and nn >= min_support:
                lift = rm / nm - rn / nn
                if best is None or lift > best[0]:
                    best = (lift, a, rm / nm, rn / nn)
        if best and best[0] > 0:
            prereq[b] = best[1]
            lifts.append(best[0])
    # held-out test: does the learned prerequisite add information beyond general ability?
    X1, X2, y = [], [], []
    for s, c, mastered, seen, acc in first_encounters(test):
        if acc is None or s not in prereq or prereq[s] not in seen:
            continue
        has = 1.0 if prereq[s] in mastered else 0.0
        X1.append([acc])
        X2.append([acc, has])
        y.append(c)
    res = {"skills with a learned prerequisite": len(prereq), "median lift on train": round(median(lifts), 3) if lifts else None}
    if len(set(y)) == 2 and len(y) >= 200:
        y = np.array(y)
        half = len(y) // 2
        a1 = LogisticRegression().fit(X1[:half], y[:half])
        a2 = LogisticRegression().fit(X2[:half], y[:half])
        res["test first-tries"] = len(y)
        res["AUC, general ability only"] = round(roc_auc_score(y[half:], a1.predict_proba(X1[half:])[:, 1]), 4)
        res["AUC, plus prerequisite mastered"] = round(roc_auc_score(y[half:], a2.predict_proba(X2[half:])[:, 1]), 4)
        hm = [c for x, c in zip(X2, y) if x[1] == 1.0]
        hn = [c for x, c in zip(X2, y) if x[1] == 0.0]
        res["first-try right if prerequisite mastered"] = round(float(np.mean(hm)), 3) if hm else None
        res["first-try right if prerequisite tried, not mastered"] = round(float(np.mean(hn)), 3) if hn else None
    return res


def main(only=None):
    out_path = Path(__file__).with_name("cross_dataset_results.json")
    results = json.loads(out_path.read_text()) if out_path.exists() else {}
    for name, loader in ALL.items():
        if only and only not in name:
            continue
        train, test = loader()
        runs = runs_of(train + test)
        print(f"== {name}: {len(train) + len(test)} students", flush=True)
        acc, params = study_accuracy(train, test)
        results[name] = {"students": len(train) + len(test), "answers": sum(map(len, train + test)),
                         "prediction AUC": acc, "fitted BKT": params,
                         "stuck": study_stuck(runs), "learning curve": study_curve(runs),
                         "quit risk": study_quit(runs), "prerequisites": study_prereq(train, test)}
        print(json.dumps(results[name], indent=1), flush=True)
        out_path.write_text(json.dumps(results, indent=2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
