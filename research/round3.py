"""Round 3: forgetting, question difficulty, and personal pace.

A. Forgetting. Does BKT with a forgetting term predict held-out students better?
   And directly: the more other questions a student answers between two tries
   at the same skill, does their next try do worse than the model expects?
B. Question difficulty. Within one skill, how different are the questions?
   Does knowing a question's difficulty improve predictions (PFA with and
   without question difficulty)?
C. Personal pace. Is a student who needs many tries to master some skills also
   slow on other skills? (Split each student's skills in two halves and
   correlate their pace in each half.)

"Mastered" = 3 right in a row on a skill. Run: python research/round3.py
Writes round3_results.json.
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

import numpy as np
from scipy import sparse
from scipy.stats import spearmanr
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).parent))
from bkt_experiment import AEE, to_frame  # noqa: E402
from datasets import ALL, assist2009_items, assist2017_items  # noqa: E402


def bkt_predict(students, params_for, with_gap=False):
    preds, ys, gaps = [], [], []
    for seq in students:
        p, last = {}, {}
        for t, (s, r) in enumerate(seq):
            prm = params_for(s)
            pk = p.get(s, prm["init"])
            preds.append(pk * (1 - prm["slip"]) + (1 - pk) * prm["guess"])
            ys.append(r)
            gaps.append(t - last[s] - 1 if s in last else None)
            last[s] = t
            if r:
                post = pk * (1 - prm["slip"]) / (pk * (1 - prm["slip"]) + (1 - pk) * prm["guess"])
            else:
                post = pk * prm["slip"] / (pk * prm["slip"] + (1 - pk) * (1 - prm["guess"]))
            pk = post + (1 - post) * prm["learn"]
            p[s] = pk * (1 - prm.get("forget", 0.0))
    return np.array(preds), np.array(ys), gaps


def fit(train, forgets=False):
    from pyBKT.models import Model
    m = Model(seed=11, num_fits=2)
    m.fit(data=to_frame(train), forgets=forgets)
    out = defaultdict(dict)
    for _, row in m.params().reset_index().iterrows():
        key = {"prior": "init", "learns": "learn", "guesses": "guess", "slips": "slip", "forgets": "forget"}.get(row["param"])
        if key:
            try:
                out[int(row["skill"])][key] = float(row["value"])
            except ValueError:
                pass
    return {k: v for k, v in out.items() if {"init", "learn", "guess", "slip"} <= set(v)}


def study_forgetting(train, test):
    plain = fit(train)
    forget = fit(train, forgets=True)
    p0, y, gaps = bkt_predict(test, lambda s: plain.get(s, AEE))
    p1, _, _ = bkt_predict(test, lambda s: forget.get(s, AEE))
    res = {"AUC without forgetting": round(roc_auc_score(y, p0), 4),
           "AUC with forgetting": round(roc_auc_score(y, p1), 4),
           "median forget rate per try": round(median(v.get("forget", 0) for v in forget.values()), 4)}
    # direct check: residual (actual - expected) by how many other questions came in between
    bins = [(0, 0, "next question"), (1, 5, "1-5 others between"), (6, 20, "6-20 between"), (21, 10**9, "21+ between")]
    by = []
    for lo, hi, label in bins:
        idx = [i for i, g in enumerate(gaps) if g is not None and lo <= g <= hi]
        if len(idx) >= 200:
            by.append({"gap": label, "answers": len(idx),
                       "right": round(float(y[idx].mean()), 3),
                       "expected by model": round(float(p0[idx].mean()), 3),
                       "actual minus expected": round(float((y[idx] - p0[idx]).mean()), 3)})
    res["by gap"] = by
    return res


def study_items(train, test, min_n=30):
    # difficulty of each question = share right on train
    stat = defaultdict(lambda: [0, 0])
    for seq in train:
        for s, q, r in seq:
            stat[q][0] += r
            stat[q][1] += 1
    rate = {q: a / n for q, (a, n) in stat.items() if n >= min_n}
    by_skill = defaultdict(list)
    item_skill = {}
    for seq in train:
        for s, q, r in seq:
            item_skill[q] = s
    for q, v in rate.items():
        by_skill[item_skill[q]].append(v)
    spreads = [max(v) - min(v) for v in by_skill.values() if len(v) >= 5]
    iqrs = [float(np.percentile(v, 75) - np.percentile(v, 25)) for v in by_skill.values() if len(v) >= 5]

    def rows(students, skill_idx, use_item):
        R, C, V, Y = [], [], [], []
        K = len(skill_idx)
        r = 0
        for seq in students:
            succ, fail = defaultdict(int), defaultdict(int)
            for s, q, c in seq:
                k = skill_idx.get(s)
                if k is None:
                    continue
                R += [r, r, r]
                C += [k, K + k, 2 * K + k]
                V += [1.0, np.log1p(succ[s]), np.log1p(fail[s])]
                if use_item:
                    d = rate.get(q)
                    lo = np.log(min(max(d, 0.02), 0.98) / (1 - min(max(d, 0.02), 0.98))) if d is not None else 0.0
                    R += [r, r]
                    C += [3 * K, 3 * K + 1]
                    V += [lo, 1.0 if d is None else 0.0]
                Y.append(c)
                r += 1
                (succ if c else fail)[s] += 1
        return sparse.csr_matrix((V, (R, C)), shape=(r, 3 * K + 2)), np.array(Y)

    skills = sorted({s for seq in train for s, _, _ in seq})
    idx = {s: i for i, s in enumerate(skills)}
    out = {"questions with 30+ answers": len(rate), "skills with 5+ such questions": len(spreads),
           "median spread (easiest minus hardest question in a skill)": round(median(spreads), 3) if spreads else None,
           "median middle-half spread (IQR)": round(median(iqrs), 3) if iqrs else None}
    for use in (False, True):
        Xtr, ytr = rows(train, idx, use)
        Xte, yte = rows(test, idx, use)
        clf = LogisticRegression(max_iter=400).fit(Xtr, ytr)
        out["AUC, PFA" + (" + question difficulty" if use else "")] = round(roc_auc_score(yte, clf.predict_proba(Xte)[:, 1]), 4)
    return out


def study_pace(students, min_skills=4, seed=3):
    """Correlation of a student's pace (tries to master, relative to the skill's median) across two halves of their skills."""
    tries = defaultdict(dict)  # student -> skill -> tries to master
    for u, seq in enumerate(students):
        per = defaultdict(list)
        for s, r in seq:
            per[s].append(r)
        for s, v in per.items():
            c = 0
            for i, r in enumerate(v):
                c = c + 1 if r else 0
                if c >= 3:
                    tries[u][s] = i + 1
                    break
    skill_med = defaultdict(list)
    for u, d in tries.items():
        for s, n in d.items():
            skill_med[s].append(n)
    med = {s: median(v) for s, v in skill_med.items()}
    rnd = random.Random(seed)
    a, b = [], []
    for u, d in tries.items():
        ks = list(d)
        if len(ks) < 2 * min_skills:
            continue
        rnd.shuffle(ks)
        h1, h2 = ks[:len(ks) // 2], ks[len(ks) // 2:]
        a.append(np.mean([np.log(d[s] / med[s]) for s in h1]))
        b.append(np.mean([np.log(d[s] / med[s]) for s in h2]))
    if len(a) < 30:
        return {"students": len(a)}
    rho, pval = spearmanr(a, b)
    a, b = np.array(a), np.array(b)
    fast = a < np.percentile(a, 25)
    slow = a > np.percentile(a, 75)
    return {"students with 8+ mastered skills": len(a), "pace correlation between halves (Spearman)": round(float(rho), 3),
            "p value": float(f"{pval:.2g}"),
            "fastest quarter in half 1: pace in half 2 vs typical": round(float(np.exp(b[fast].mean())), 2),
            "slowest quarter in half 1: pace in half 2 vs typical": round(float(np.exp(b[slow].mean())), 2)}


def main():
    out_path = Path(__file__).with_name("round3_results.json")
    res = json.loads(out_path.read_text()) if out_path.exists() else {}
    for name, loader in ALL.items():
        if name in res and "forgetting" in res[name]:
            continue
        train, test = loader()
        print("==", name, flush=True)
        res[name] = {"forgetting": study_forgetting(train, test), "pace": study_pace(train + test)}
        print(json.dumps(res[name], indent=1), flush=True)
        out_path.write_text(json.dumps(res, indent=2))
    for name, loader in (("ASSISTments 2009 (question ids)", assist2009_items), ("ASSISTments 2017 (question ids)", assist2017_items)):
        if name in res:
            continue
        train, test = loader()
        print("==", name, flush=True)
        res[name] = {"question difficulty": study_items(train, test)}
        print(json.dumps(res[name], indent=1), flush=True)
        out_path.write_text(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
