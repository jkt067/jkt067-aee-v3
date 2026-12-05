"""Find one better default parameter set (for skills with no data yet), fitted on training students only."""
import itertools, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from bkt_experiment import load, predict, metrics, calibration, MASTERY
from sklearn.metrics import log_loss

folder = Path(sys.argv[1])
train, test = load(folder / "assist2009_updated_train.csv"), load(folder / "assist2009_updated_test.csv")
rng = np.random.default_rng(0)
sub = [train[i] for i in rng.choice(len(train), 900, replace=False)]
best = None
for init, learn, guess, slip in itertools.product([0.2, 0.35, 0.5], [0.05, 0.1, 0.15], [0.15, 0.25, 0.3], [0.1, 0.15, 0.2, 0.25]):
    prm = {"init": init, "learn": learn, "guess": guess, "slip": slip}
    p, y, _ = predict(sub, lambda s: prm)
    ll = log_loss(y, np.clip(p, 1e-6, 1 - 1e-6))
    if best is None or ll < best[0]:
        best = (ll, prm)
prm = best[1]
p, y, k = predict(test, lambda s: prm)
res = {"params": prm, **metrics(p, y), "calibration": calibration(p, y)}
for thr in (0.95, 0.98):
    m = k >= thr
    res[f"after p_known>={thr}"] = {"answers": int(m.sum()), "right": round(float(y[m].mean()), 3)}
print(json.dumps(res, indent=2))
Path(__file__).with_name("global_fit_results.json").write_text(json.dumps(res, indent=2))
