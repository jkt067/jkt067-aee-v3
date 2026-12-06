"""Personal pace: how many questions this student usually needs before an idea is solid.

Round 3 study (research/round3.py): a student's pace on one half of their skills
predicted their pace on the other half in all five datasets (Spearman 0.28 to
0.62), and the slowest quarter stayed 13-74% slower on new skills. So once a
student has a few solid ideas, AEE adjusts to them:

- the learning rate in their BKT updates is scaled, so a fast learner's bars rise
  faster and a slower learner isn't told "solid" before they've shown it
  (individualized BKT, as in Yudelson, Koedinger & Gordon 2013);
- AP practice bursts on one unit are longer for slower learners, shorter for fast ones.

No AI calls.
"""
import math
import time
from statistics import median

from . import bkt
from .models import Attempt, db

TYPICAL = 3          # questions to "solid" for a typical student (2-4 in the studies)
MIN_IDEAS = 3        # solid ideas needed before pace is used
LO, HI = 0.7, 1.5    # cautious limits
_cache: dict = {}


def pace(user_id: str) -> float | None:
    """>1 means they usually need more questions than typical; None until there's enough evidence."""
    hit = _cache.get(user_id)
    if hit and time.time() - hit[1] < 600:
        return hit[0]
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.module.in_(("ap", "review", "olympiad")))
            .order_by(Attempt.created_at, Attempt.id).all())
    seen, tries, done = {}, [], set()
    for a in rows:
        n = seen.get(a.skill_id, 0) + 1
        seen[a.skill_id] = n
        if a.skill_id in done or a.p_before is None or not a.correct:
            continue
        if bkt.update(a.p_before, True, bkt.DEFAULT) >= bkt.MASTERY_THRESHOLD > a.p_before:
            tries.append(n)  # first time this idea became solid
            done.add(a.skill_id)
    value = None
    if len(tries) >= MIN_IDEAS:
        value = max(LO, min(HI, median(tries) / TYPICAL))
    _cache[user_id] = (value, time.time())
    return value


def personalize(params: bkt.BKTParams, user_pace: float | None) -> bkt.BKTParams:
    """Scale the chance of learning per question to the student's pace."""
    if not user_pace or abs(user_pace - 1) < 0.05:
        return params
    learn = 1 - (1 - params.learn) ** (1 / user_pace)
    return bkt.BKTParams(params.init, learn, params.guess, params.slip)


def burst(user_id: str, base: int = 4) -> int:
    p = pace(user_id)
    return base if p is None else max(3, min(6, round(base * p)))
