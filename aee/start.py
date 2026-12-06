"""Where a student starts on a new idea: from how they've done on first tries so far.

Round 4 study (research/round4.py, 1,358 test students from five datasets): a
student's first-try accuracy on half their skills, used as the starting estimate
on the other half, improved predictions (AUC 0.729 -> 0.750, log loss 0.603 ->
0.586) with "Solid" just as reliable (83.8% right afterward). Students who
already know the material stop being drilled on it; students who are behind
aren't told they know things they don't. This is the per-student prior from
Pardos & Heffernan (2010).

Measuring the learning rate per student (aee/pace.py) did not help on the same
test, so this replaced it for the estimates. No AI calls.
"""
import time

from . import bkt
from .models import Attempt

MIN_SKILLS = 3     # first tries needed before the estimate is used (the study used 3+)
WEIGHT = 0.8       # blend toward the student's own rate; chosen on training students
_cache: dict = {}


def first_try_rate(user_id: str) -> tuple[float, int] | None:
    rows = (Attempt.query.filter(Attempt.user_id == user_id, Attempt.module.in_(("ap", "review", "olympiad")))
            .order_by(Attempt.created_at, Attempt.id).all())
    first = {}
    for a in rows:
        first.setdefault(a.skill_id, bool(a.correct))
    if len(first) < MIN_SKILLS:
        return None
    return sum(first.values()) / len(first), len(first)


def start_for(user_id: str | None, params: bkt.BKTParams) -> float:
    """Starting p_known for a skill this student hasn't practiced yet."""
    if not user_id:
        return params.init
    hit = _cache.get(user_id)
    if hit and time.time() - hit[1] < 300:
        rate = hit[0]
    else:
        got = first_try_rate(user_id)
        rate = got[0] if got else None
        _cache[user_id] = (rate, time.time())
    if rate is None:
        return params.init
    # first-try accuracy -> knowledge, through BKT's own link: p(right) = k(1 - slip) + (1 - k) guess
    k = (rate - params.guess) / max(1e-6, 1 - params.slip - params.guess)
    k = min(0.98, max(0.02, k))
    return min(0.98, max(0.02, (1 - WEIGHT) * params.init + WEIGHT * k))


def forget(user_id: str) -> None:
    _cache.pop(user_id, None)
