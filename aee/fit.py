"""Learning BKT's four numbers from AEE's own students.

Out of the box every skill uses the same numbers (bkt.DEFAULT, fitted on 16,628
real students from five public datasets in research/round5.py). On
real student data (research/bkt_experiment.py, ASSISTments 2009) that made the
"mastered" label overconfident, and fitting the numbers per skill improved
prediction accuracy (AUC 0.68 -> 0.71) and made predictions honest.

So once a skill has enough answers, refit() finds the numbers that best explain
how students actually did on it, and the app starts using them. Skills without
enough data borrow from their family (all notes skills, all AP skills, all
olympiad skills), and fall back to the defaults.

Fitting is a bounded grid search on log loss: guess is capped at 0.35 and slip at 0.3
so a skill can't end up "learned by guessing", a known failure of unbounded fits.
"""
import itertools
import math
import time
from collections import defaultdict

from . import bkt
from .models import Attempt, SkillParams, db

MIN_ANSWERS = 150     # per skill or family before its fitted numbers are used
MIN_STUDENTS = 15
MAX_FIT_ANSWERS = 4000
GRID = {
    "init": [0.05, 0.1, 0.2, 0.3, 0.45, 0.55, 0.65, 0.75],
    "learn": [0.02, 0.035, 0.05, 0.1, 0.15, 0.2, 0.3, 0.45],
    "guess": [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35],
    "slip": [0.03, 0.06, 0.1, 0.15, 0.2, 0.25, 0.3],
}


def family(skill_id: str) -> str:
    if skill_id.startswith("tutor."):
        return "family:notes"
    if skill_id.startswith("ap_"):
        return "family:ap"
    return "family:olympiad"


def log_loss(sequences, p: bkt.BKTParams) -> float:
    total, n = 0.0, 0
    for seq in sequences:
        pk = p.init
        for right in seq:
            pred = min(max(pk * (1 - p.slip) + (1 - pk) * p.guess, 1e-6), 1 - 1e-6)
            total -= math.log(pred if right else 1 - pred)
            n += 1
            pk = bkt.update(pk, right, p)
    return total / max(n, 1)


def fit(sequences) -> tuple[bkt.BKTParams, float]:
    """Best parameters for these answer sequences (one list of right/wrong per student)."""
    best = (math.inf, bkt.DEFAULT)
    for init, learn, guess, slip in itertools.product(*GRID.values()):
        p = bkt.BKTParams(init, learn, guess, slip)
        ll = log_loss(sequences, p)
        if ll < best[0]:
            best = (ll, p)
    return best[1], best[0]


def sequences_by_skill(exclude_prefix="smoke-"):
    rows = (Attempt.query.filter(~Attempt.user_id.like(f"{exclude_prefix}%"))
            .order_by(Attempt.user_id, Attempt.created_at, Attempt.id).all())
    seqs = defaultdict(lambda: defaultdict(list))
    for a in rows:
        if a.module in ("tutor", "explain"):
            continue  # graded from chat, not a clean question: kept out of fitting
        for key in (a.skill_id, family(a.skill_id)):
            seqs[key][a.user_id].append(bool(a.correct))
    return seqs


def refit() -> list[dict]:
    """Refit every skill and family with enough data. Returns what changed, for the logs."""
    report = []
    import random
    for key, by_user in sequences_by_skill().items():
        seqs = list(by_user.values())
        answers = sum(map(len, seqs))
        if answers < MIN_ANSWERS or len(seqs) < MIN_STUDENTS:
            continue
        sample = seqs
        if answers > MAX_FIT_ANSWERS:  # keep the weekly fit fast: a random set of whole students
            sample = random.Random(0).sample(seqs, len(seqs))
            kept, total = [], 0
            for s in sample:
                if total >= MAX_FIT_ANSWERS:
                    break
                kept.append(s)
                total += len(s)
            sample = kept
        params, ll = fit(sample)
        ll = log_loss(seqs, params)
        before = log_loss(seqs, bkt.DEFAULT)
        row = db.session.get(SkillParams, key) or SkillParams(skill_id=key)
        row.init, row.learn, row.guess, row.slip = params.init, params.learn, params.guess, params.slip
        row.answers, row.students = answers, len(seqs)
        row.log_loss_default, row.log_loss_fitted = before, ll
        db.session.add(row)
        report.append({"skill": key, "answers": answers, "students": len(seqs), "params": params.__dict__,
                       "log loss default": round(before, 4), "fitted": round(ll, 4)})
    db.session.commit()
    _cache.clear()
    return report


_cache: dict = {}
_CACHE_SECONDS = 300


def params_for(skill_id: str) -> bkt.BKTParams:
    """Fitted numbers for this skill, else its family's, else the defaults."""
    now = time.time()
    if not _cache or now - _cache.get("_at", 0) > _CACHE_SECONDS:
        _cache.clear()
        try:
            for r in SkillParams.query.all():
                _cache[r.skill_id] = bkt.BKTParams(r.init, r.learn, r.guess, r.slip)
        except Exception:
            db.session.rollback()
        _cache["_at"] = now
    return _cache.get(skill_id) or _cache.get(family(skill_id)) or bkt.DEFAULT
