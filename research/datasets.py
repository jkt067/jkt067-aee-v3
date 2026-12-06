"""Loaders for the public student datasets used in AEE's studies.

Each loader returns (train, test): lists of students, each a list of
(skill_id, correct) pairs in the order the student answered. Test students
are never used for fitting.

  assist2009  ASSISTments 2009-10 skill builders, middle-school math, 110 skills
  assist2015  ASSISTments 2014-15 skill builders, middle-school math, 100 skills
  assist2017  ASSISTments longitudinal data (students followed for years), 102 skills
  statics     CMU OLI Engineering Statics 2011, college engineering, 98 skills
  kdd         KDD Cup 2010 (Carnegie Learning Cognitive Tutor, high-school algebra)

with_items() loaders keep question ids too: (skill_id, question_id, correct),
for ASSISTments 2009 and 2017.

Copies come from github.com/jennyzhang0215/DKVMN (2009, 2015, STATICS) and
github.com/arghosh/AKT (2017 and the 2009 split with question ids) and
github.com/Ticus0228/Knowledge-Tracing-Datasets (KDD), the standard knowledge-tracing splits.
Set KT_DATA to the folder holding both repos (default /tmp/kt).
"""
import os
from pathlib import Path

ROOT = Path(os.environ.get("KT_DATA", "/tmp/kt"))
ROOT2 = Path(os.environ.get("KT_DATA2", "/tmp/kt2"))


def _triplets(path, qid_to_skill=None):
    lines = [l.strip().rstrip(",") for l in Path(path).read_text().splitlines() if l.strip()]
    out = []
    for i in range(0, len(lines) - 2, 3):
        ids = [int(x) for x in lines[i + 1].split(",") if x]
        right = [int(x) for x in lines[i + 2].split(",") if x]
        if qid_to_skill:
            ids = [qid_to_skill.get(q, q) for q in ids]
        out.append(list(zip(ids, right)))
    return out


def _quads(path):
    """AKT format: length line, problem ids, skill ids, correctness."""
    lines = [l.strip().rstrip(",") for l in Path(path).read_text().splitlines() if l.strip()]
    out = []
    for i in range(0, len(lines) - 3, 4):
        skills = [int(x) for x in lines[i + 2].split(",") if x]
        right = [int(x) for x in lines[i + 3].split(",") if x]
        out.append(list(zip(skills, right)))
    return out


def assist2009():
    d = ROOT / "DKVMN/data/assist2009_updated"
    return _triplets(d / "assist2009_updated_train.csv"), _triplets(d / "assist2009_updated_test.csv")


def assist2015():
    d = ROOT / "DKVMN/data/assist2015"
    return _triplets(d / "assist2015_train.csv"), _triplets(d / "assist2015_test.csv")


def assist2017():
    d = ROOT / "AKT/data/assist2017_pid"
    return (_quads(d / "assist2017_pid_train1.csv") + _quads(d / "assist2017_pid_valid1.csv"),
            _quads(d / "assist2017_pid_test1.csv"))


def statics():
    d = ROOT / "DKVMN/data/STATICS"
    mapping = {}
    for line in (d / "STATICS_qid_sid_sname").read_text().splitlines()[1:]:
        parts = line.split("\t")
        if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
            mapping[int(parts[0])] = int(parts[1])
    return _triplets(d / "STATICS_train.csv", mapping), _triplets(d / "STATICS_test.csv", mapping)


def kdd():
    d = ROOT2 / "Knowledge-Tracing-Datasets/KDD"
    return _triplets(d / "train.csv"), _triplets(d / "test.csv")


def _quads_items(path):
    lines = [l.strip().rstrip(",") for l in Path(path).read_text().splitlines() if l.strip()]
    out = []
    for i in range(0, len(lines) - 3, 4):
        items = [int(x) for x in lines[i + 1].split(",") if x]
        skills = [int(x) for x in lines[i + 2].split(",") if x]
        right = [int(x) for x in lines[i + 3].split(",") if x]
        out.append(list(zip(skills, items, right)))
    return out


def assist2009_items():
    d = ROOT / "AKT/data/assist2009_pid"
    return (_quads_items(d / "assist2009_pid_train1.csv") + _quads_items(d / "assist2009_pid_valid1.csv")
            if (d / "assist2009_pid_valid1.csv").exists() else _quads_items(d / "assist2009_pid_train1.csv"),
            _quads_items(d / "assist2009_pid_test1.csv"))


def assist2017_items():
    d = ROOT / "AKT/data/assist2017_pid"
    return (_quads_items(d / "assist2017_pid_train1.csv") + _quads_items(d / "assist2017_pid_valid1.csv"),
            _quads_items(d / "assist2017_pid_test1.csv"))


ALL = {"ASSISTments 2009": assist2009, "ASSISTments 2015": assist2015,
       "ASSISTments 2017": assist2017, "STATICS 2011 (college)": statics,
       "KDD Cup 2010 (algebra tutor)": kdd}

if __name__ == "__main__":
    for name, fn in ALL.items():
        tr, te = fn()
        n = sum(map(len, tr)) + sum(map(len, te))
        skills = {s for seq in tr + te for s, _ in seq}
        print(f"{name}: {len(tr)} train + {len(te)} test students, {n} answers, {len(skills)} skills")
