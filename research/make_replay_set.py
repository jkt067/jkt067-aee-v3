"""Pick real students' answer records to replay through AEE (aee/replay.py).

Takes test-split students (never used for fitting) with 30+ answers from all five
datasets and keeps their first 80 answers, in order. Saves a small JSON so the
replay can also run on Railway, where the full datasets aren't available.
Each record: {"source", "student", "answers": [[skill, correct], ...]}.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from datasets import assist2009, assist2015, assist2017, kdd, statics  # noqa: E402

PER_SOURCE, MIN_LEN, KEEP = 100, 30, 80
out = []
for name, loader in (("ASSISTments 2009", assist2009), ("ASSISTments 2015", assist2015),
                     ("ASSISTments 2017", assist2017), ("STATICS", statics), ("KDD Cup 2010", kdd)):
    _, test = loader()
    picked = [s for s in test if len(s) >= MIN_LEN][:PER_SOURCE]
    for i, seq in enumerate(picked):
        out.append({"source": name, "student": i, "answers": [[int(s), int(r)] for s, r in seq[:KEEP]]})
path = Path(__file__).resolve().parents[1] / "aee" / "data" / "replay_students.json"
path.write_text(json.dumps(out))
print(f"{len(out)} students, {sum(len(s['answers']) for s in out)} answers -> {path}")
