"""Does the app's own fitting (aee/fit.py: bounded grid search) match the research result?"""
import json, random, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); sys.path.insert(0, str(Path(__file__).parent))
from bkt_experiment import load, predict, metrics, calibration
from aee import fit
from aee.bkt import BKTParams

folder = Path(sys.argv[1])
train, test = load(folder / "assist2009_updated_train.csv"), load(folder / "assist2009_updated_test.csv")
by_skill = defaultdict(list)
for seq in train:
    per = defaultdict(list)
    for s, r in seq:
        per[s].append(bool(r))
    for s, v in per.items():
        by_skill[s].append(v)
params = {}
for s, seqs in by_skill.items():
    if sum(map(len, seqs)) < fit.MIN_ANSWERS or len(seqs) < fit.MIN_STUDENTS:
        continue
    rnd = random.Random(0); sample = rnd.sample(seqs, len(seqs)); kept, tot = [], 0
    for q in sample:
        if tot >= fit.MAX_FIT_ANSWERS: break
        kept.append(q); tot += len(q)
    params[s] = fit.fit(kept)[0].__dict__
default = BKTParams().__dict__
pred, y, known = predict(test, lambda s: params.get(s, default))
res = {"skills fitted": len(params), "of": len(by_skill), **metrics(pred, y), "calibration": calibration(pred, y)}
m = known >= 0.95
res["after 'mastered'"] = {"answers": int(m.sum()), "right": round(float(y[m].mean()), 3)}
print(json.dumps(res, indent=2))
Path(__file__).with_name("app_fit_results.json").write_text(json.dumps(res, indent=2))
