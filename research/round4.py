"""Round 4: fit AEE's starting numbers on every student we have, and set pace limits from data.

Uses all five datasets (ASSISTments 2009, 2015, 2017, STATICS, KDD Cup 2010).
Training students fit the numbers; test students (never seen in fitting) check them.

1. Starting BKT numbers. Every skill with no data of its own in AEE uses these.
   The old defaults (0.2 / 0.15 / 0.25 / 0.1) were textbook guesses.
2. Pace. How many questions a student needs before an idea is solid, how much that
   varies, and whether scaling the learning rate to a student's pace (measured on
   half their skills) predicts the other half better. Sets TYPICAL, LO, HI in aee/pace.py.

No AI calls. Run: python3 research/round4.py
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).parent))
import datasets as D  # noqa: E402

rng = np.random.default_rng(4)
NAMES = ["assist2009", "assist2015", "assist2017", "statics", "kdd"]
OLD = (0.2, 0.15, 0.25, 0.1)
THRESHOLD = 0.95
CAP = 200          # answers per student used (keeps chains short and the fit fast)


def chains(students):
    """Split each student's answers into one chain per skill (BKT treats skills separately).
    Returns (matrix of answers, mask, student index of each chain, skill order index)."""
    out, owner = [], []
    for si, seq in enumerate(students):
        by = {}
        for s, r in seq[:CAP]:
            by.setdefault(s, []).append(r)
        for rs in by.values():
            out.append(rs)
            owner.append(si)
    L = max(map(len, out))
    Y = np.zeros((len(out), L), dtype=np.int8)
    M = np.zeros((len(out), L), dtype=bool)
    for i, rs in enumerate(out):
        Y[i, :len(rs)] = rs
        M[i, :len(rs)] = True
    return Y, M, np.array(owner)


def run(Y, M, init, learn, guess, slip):
    """Probability of a right answer before each answer, and p_known before each answer."""
    learn = np.broadcast_to(np.asarray(learn, float), (Y.shape[0],))
    P = np.zeros(Y.shape)
    K = np.zeros(Y.shape)
    k = np.broadcast_to(np.asarray(init, float), (Y.shape[0],)).copy()
    for t in range(Y.shape[1]):
        K[:, t] = k
        p = k * (1 - slip) + (1 - k) * guess
        P[:, t] = p
        y = Y[:, t] == 1
        post = np.where(y, k * (1 - slip) / p, k * slip / (1 - p))
        nk = post + (1 - post) * learn
        k = np.where(M[:, t], nk, k)
    return P, K


def logloss(P, Y, M):
    p = np.clip(P[M], 1e-6, 1 - 1e-6)
    y = Y[M]
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def fit(Y, M):
    def f(x):
        init, learn, guess, slip = 1 / (1 + np.exp(-x))
        guess, slip = 0.05 + 0.35 * guess, 0.05 + 0.25 * slip   # keep guess<0.4, slip<0.3 (identifiable BKT)
        return logloss(run(Y, M, init, learn, guess, slip)[0], Y, M)
    # A real starting simplex: from x0 = 0 Nelder-Mead uses tiny 0.00025 steps and stops where it started
    # (the first run of this study returned the starting point for three datasets because of that).
    x0 = np.zeros(4)
    simplex = np.vstack([x0] + [x0 + 1.5 * np.eye(4)[i] for i in range(4)])
    best = minimize(f, x0=x0, method="Nelder-Mead",
                    options={"maxiter": 600, "xatol": 1e-3, "fatol": 1e-6, "initial_simplex": simplex})
    init, learn, guess, slip = 1 / (1 + np.exp(-best.x))
    return tuple(round(float(v), 3) for v in (init, learn, 0.05 + 0.35 * guess, 0.05 + 0.25 * slip))


def report(P, K, Y, M):
    p, y, k = P[M], Y[M], K[M]
    cal = []
    for lo, hi in ((0, .5), (.5, .7), (.7, .85), (.85, 1.01)):
        m = (p >= lo) & (p < hi)
        if m.sum():
            cal.append({"said": f"{lo:.0%}-{min(hi,1):.0%}", "n": int(m.sum()),
                        "predicted": round(float(p[m].mean()), 3), "actually right": round(float(y[m].mean()), 3)})
    solid = k >= THRESHOLD
    return {"answers": int(M.sum()), "AUC": round(roc_auc_score(y, p), 4), "log loss": round(logloss(P, Y, M), 4),
            "calibration": cal, "right when Solid": round(float(y[solid].mean()), 3) if solid.any() else None,
            "share of answers given while Solid": round(float(solid.mean()), 3)}


def to_solid(K, M):
    """Answer number (1-based) at which each chain first reaches Solid, or None."""
    out = []
    for i in range(K.shape[0]):
        n = int(M[i].sum())
        hit = np.nonzero(K[i, 1:n + 1] >= THRESHOLD)[0] if n else []
        out.append(int(hit[0]) + 1 if len(hit) else None)
    return out


# ---------- load ----------
train_all, test_all, per = [], [], {}
for name in NAMES:
    tr, te = getattr(D, name)()
    tr = [s for s in tr if len(s) >= 5]
    te = [s for s in te if len(s) >= 5]
    tr_s = [tr[i] for i in rng.choice(len(tr), min(600, len(tr)), replace=False)]
    te_s = [te[i] for i in rng.choice(len(te), min(400, len(te)), replace=False)]
    per[name] = (tr_s, te_s)
    train_all += tr_s
    test_all += te_s
print(f"training students {len(train_all)}, test students {len(test_all)}")

res = {"training students": len(train_all), "test students": len(test_all), "per dataset fit": {}}
for name, (tr, _) in per.items():
    Y, M, _ = chains(tr)
    res["per dataset fit"][name] = fit(Y, M)
    print(name, res["per dataset fit"][name])

Ytr, Mtr, _ = chains(train_all)
res["training answers"] = int(Mtr.sum())
pooled = fit(Ytr, Mtr)
res["pooled fit (init, learn, guess, slip)"] = pooled
print("pooled", pooled)

Yte, Mte, own_te = chains(test_all)
res["test: old defaults"] = report(*run(Yte, Mte, *OLD), Yte, Mte)
P, K = run(Yte, Mte, *pooled)
res["test: fitted"] = report(P, K, Yte, Mte)

# AEE serves multiple choice (4 options), where a blind guess is right 25% of the time.
# Most dataset questions were typed answers, so their fitted guess can be lower. Use the
# fitted value but never below 0.25 for AEE; check that costs little on test students.
mc = (pooled[0], pooled[1], max(pooled[2], 0.25), pooled[3])
res["AEE numbers (guess at least 0.25)"] = mc
res["test: AEE numbers"] = report(*run(Yte, Mte, *mc), Yte, Mte)

# ---------- pace ----------
_, K = run(Yte, Mte, *mc)
need = to_solid(K, Mte)
by_student = {}
for owner, n in zip(own_te, need):
    if n is not None:
        by_student.setdefault(owner, []).append(n)
all_need = [n for n in need if n is not None]
res["questions to Solid (all ideas): median, 25th, 75th"] = [float(np.median(all_need)), float(np.percentile(all_need, 25)),
                                                               float(np.percentile(all_need, 75))]
typical = float(np.median(all_need))
paces = [np.median(v) / typical for v in by_student.values() if len(v) >= 3]
res["student pace spread (10th, 25th, 50th, 75th, 90th)"] = [round(float(np.percentile(paces, q)), 2) for q in (10, 25, 50, 75, 90)]

# Does pace measured on half a student's skills help predict the other half?
half_gain = {}
for lo, hi in ((0.75, 1.5), (0.5, 2.5), (0.4, 3.0)):
    Ya, Ma, Yb, Mb, scale = [], [], [], [], []
    rows_a, rows_b = [], []
    order = {}
    for i, o in enumerate(own_te):
        order.setdefault(o, []).append(i)
    for o, idx in order.items():
        if len(idx) < 6:
            continue
        a, b = idx[::2], idx[1::2]
        na = [need[i] for i in a if need[i] is not None]
        if len(na) < 3:
            continue
        pace = min(hi, max(lo, np.median(na) / typical))
        rows_b += b
        scale += [pace] * len(b)
    if not rows_b:
        continue
    Yb, Mb, scale = Yte[rows_b], Mte[rows_b], np.array(scale)
    learn_p = 1 - (1 - mc[1]) ** (1 / scale)
    base = logloss(run(Yb, Mb, *mc)[0], Yb, Mb)
    pers = logloss(run(Yb, Mb, mc[0], learn_p, mc[2], mc[3])[0], Yb, Mb)
    pb = run(Yb, Mb, *mc)[0][Mb]
    pp = run(Yb, Mb, mc[0], learn_p, mc[2], mc[3])[0][Mb]
    half_gain[f"limits {lo}-{hi}"] = {"chains": len(rows_b), "log loss without pace": round(base, 4),
                                      "with pace": round(pers, 4),
                                      "AUC without": round(roc_auc_score(Yb[Mb], pb), 4),
                                      "AUC with": round(roc_auc_score(Yb[Mb], pp), 4)}
res["pace on held-out skills"] = half_gain
res["typical questions to Solid"] = typical

# ---------- what the student already knows ----------
# Pace (above) barely moves predictions. The other student-level signal in the literature is
# prior knowledge (Pardos & Heffernan 2010: a per-student starting point). Measure it as how
# often the student is right on their FIRST try at a new skill, on half their skills, and use it
# as the starting p_known on the other half. The blend weight is chosen on training students.
def first_try_split(Y, M, own):
    order = {}
    for i, o in enumerate(own):
        order.setdefault(o, []).append(i)
    rows, start_rate = [], []
    for o, idx in order.items():
        if len(idx) < 6:
            continue
        a, b = idx[::2], idx[1::2]
        rows += b
        start_rate += [float(Y[a, 0].mean())] * len(b)
    return np.array(rows), np.array(start_rate)


def personal_init(rate, w, base):
    # rate is a first-try accuracy; turn it into a p_known using the BKT link p(right) = k(1-s) + (1-k)g
    k = (rate - base[2]) / (1 - base[3] - base[2])
    return np.clip((1 - w) * base[0] + w * np.clip(k, 0.02, 0.98), 0.02, 0.98)


Ytr2, Mtr2, own_tr = chains(train_all)
rows_tr, rate_tr = first_try_split(Ytr2, Mtr2, own_tr)
scores = {}
for w in (0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0):
    Yb, Mb = Ytr2[rows_tr], Mtr2[rows_tr]
    scores[w] = logloss(run(Yb, Mb, personal_init(rate_tr, w, mc), *mc[1:])[0], Yb, Mb)
best_w = min(scores, key=scores.get)
rows_te, rate_te = first_try_split(Yte, Mte, own_te)
Yb, Mb = Yte[rows_te], Mte[rows_te]
Pb0, Kb0 = run(Yb, Mb, *mc)
Pb1, Kb1 = run(Yb, Mb, personal_init(rate_te, best_w, mc), *mc[1:])
res["starting point from first tries"] = {
    "blend weight chosen on training students": best_w, "training log loss by weight": {str(k): round(v, 4) for k, v in scores.items()},
    "test (other half of skills)": {"without": report(Pb0, Kb0, Yb, Mb), "with": report(Pb1, Kb1, Yb, Mb)}}

print(json.dumps(res, indent=1))
Path(__file__).with_name("round4_results.json").write_text(json.dumps(res, indent=1))
