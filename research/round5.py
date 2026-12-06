"""Round 5: fit AEE's starting numbers on EVERY training student, not a sample.

Round 4 used 600 training students per dataset (2,468 total, 286,411 answers).
This uses all 18,899 training students and every one of their answers
(1,970,262), and checks on all 7,693 test students. Same model, same bounds.

No AI calls. Run: python3 research/round5.py
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

sys.path.insert(0, str(Path(__file__).parent))
import datasets as D  # noqa: E402

NAMES = ["assist2009", "assist2015", "assist2017", "statics", "kdd"]
ROUND4 = (0.551, 0.036, 0.311, 0.149)
OLD = (0.2, 0.15, 0.25, 0.1)
THRESHOLD = 0.95
BLOCK = 20000   # chains per block, so memory stays small


def chains(students):
    out = []
    for seq in students:
        by = {}
        for s, r in seq:
            by.setdefault(s, []).append(r)
        out += list(by.values())
    out.sort(key=len)  # similar lengths together: less padding
    blocks = []
    for i in range(0, len(out), BLOCK):
        part = out[i:i + BLOCK]
        L = len(part[-1])
        Y = np.zeros((len(part), L), dtype=np.int8)
        M = np.zeros((len(part), L), dtype=bool)
        for j, rs in enumerate(part):
            Y[j, :len(rs)] = rs
            M[j, :len(rs)] = True
        blocks.append((Y, M))
    return blocks


def stats(blocks, init, learn, guess, slip, keep=False):
    """Total log loss and count; optionally predictions for AUC/calibration."""
    tot, n, P_all, Y_all, K_all = 0.0, 0, [], [], []
    for Y, M in blocks:
        k = np.full(Y.shape[0], init)
        for t in range(Y.shape[1]):
            m = M[:, t]
            if not m.any():
                continue
            p = k * (1 - slip) + (1 - k) * guess
            y = Y[:, t] == 1
            pc = np.clip(p, 1e-6, 1 - 1e-6)
            tot -= float(np.sum(np.where(y, np.log(pc), np.log(1 - pc))[m]))
            n += int(m.sum())
            if keep:
                P_all.append(p[m].astype(np.float32)); Y_all.append(y[m]); K_all.append(k[m].astype(np.float32))
            post = np.where(y, k * (1 - slip) / p, k * slip / (1 - p))
            k = np.where(m, post + (1 - post) * learn, k)
    if keep:
        return tot / n, n, np.concatenate(P_all), np.concatenate(Y_all), np.concatenate(K_all)
    return tot / n, n


def fit(blocks):
    def f(xv):
        init, learn, g, s = 1 / (1 + np.exp(-xv))
        return stats(blocks, init, learn, 0.05 + 0.35 * g, 0.05 + 0.25 * s)[0]
    x0 = np.array([0.2, -3.3, 0.2, 0.0])  # near round 4's answer
    simplex = np.vstack([x0] + [x0 + 1.0 * np.eye(4)[i] for i in range(4)])
    best = minimize(f, x0, method="Nelder-Mead", options={"maxiter": 250, "xatol": 1e-3, "fatol": 1e-6, "initial_simplex": simplex})
    init, learn, g, s = 1 / (1 + np.exp(-best.x))
    return tuple(round(float(v), 3) for v in (init, learn, 0.05 + 0.35 * g, 0.05 + 0.25 * s))


def report(blocks, params):
    from sklearn.metrics import roc_auc_score
    ll, n, P, Y, K = stats(blocks, *params, keep=True)
    cal = []
    for lo, hi in ((0, .5), (.5, .7), (.7, .85), (.85, 1.01)):
        m = (P >= lo) & (P < hi)
        if m.any():
            cal.append(f"said {lo:.0%}-{min(hi, 1):.0%}: n={int(m.sum())}, predicted {P[m].mean():.1%}, right {Y[m].mean():.1%}")
    solid = K >= THRESHOLD
    return {"answers": n, "log loss": round(ll, 4), "AUC": round(float(roc_auc_score(Y, P)), 4),
            "right when Solid": round(float(Y[solid].mean()), 4), "calibration": cal}


train, test = [], []
for name in NAMES:
    tr, te = getattr(D, name)()
    train += [s for s in tr if len(s) >= 5]
    test += [s for s in te if len(s) >= 5]
tb, sb = chains(train), chains(test)
res = {"training students": len(train), "training answers": sum(map(len, train)),
       "test students": len(test), "test answers": sum(map(len, test))}
print(res, flush=True)
fitted = fit(tb)
res["fitted on all (init, learn, guess, slip)"] = fitted
print("fitted", fitted, flush=True)
aee = (fitted[0], fitted[1], max(fitted[2], 0.25), fitted[3])
res["AEE numbers (guess at least 0.25)"] = aee
for label, p in (("old textbook", OLD), ("round 4 (2,468 students)", ROUND4), ("round 5 (all students)", aee)):
    res[f"test: {label}"] = report(sb, p)
    print(label, res[f"test: {label}"], flush=True)
Path(__file__).with_name("round5_results.json").write_text(json.dumps(res, indent=1))
